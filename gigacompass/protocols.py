"""Wire formats for one duplex tool diagnostic. No credentials or I/O here."""
import base64
from copy import deepcopy
from hashlib import sha256
import json
import re

from .provider import wire_tools
from .profiles import DEFAULTS
from .qwen_live import LiveError

QWEN = "qwen-realtime"
LIVE = "openai-live"
REALTIME = "openai-realtime"
SEED = "seed-duplex"
DOUBAO = "doubao-seed-realtime"
SEED_PROTOCOLS = (SEED, DOUBAO)
MOSS = "moss-live"
BACKEND_TOOL = "ask_reasoning_backend"
ACK = json.dumps({"status": "simulated", "executed": False})


def address(protocol, model, workspace=None):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", model):
        raise ValueError("Invalid service model ID")
    if protocol == QWEN:
        if not re.fullmatch("[a-z0-9][a-z0-9-]{0,62}", workspace or ""):
            raise ValueError("Invalid BAILIAN_WORKSPACE_ID")
        return f"wss://{workspace}.cn-beijing.maas.aliyuncs.com/api-ws/v1/realtime?model={model}"
    return {
        REALTIME: f"wss://api.openai.com/v1/realtime?model={model}",
        LIVE: "wss://api.openai.com/v1/live/sessions",
        SEED: "wss://openspeech.bytedance.com/api/v3/duplex/realtime/dialogue",
        DOUBAO: "wss://openspeech.bytedance.com/api/v3/realtime",
        MOSS: f"wss://api.mosi.cn/v1/realtime?model={model}",
    }[protocol]


def tools_for(request):
    return [dict(tool, type="function") for tool in request.tools]


def _moss_schema(schema):
    """Convert Python-style SpeechFC types only at schema nodes in a private copy."""
    if not isinstance(schema, dict):
        return
    typ = schema.get("type")
    if typ == "any":
        schema["type"] = ["string", "number", "boolean", "array", "object", "null"]
    elif isinstance(typ, str):
        schema["type"] = {"float": "number", "bool": "boolean", "tuple": "array"}.get(typ, typ)
    items = schema.get("items")
    if (typ == "array" and isinstance(items, dict) and items.get("type") == "object"
            and isinstance(schema.get("required"), list) and "required" not in items):
        items["required"] = schema.pop("required")
    for key in ("properties", "patternProperties"):
        for child in schema.get(key, {}).values():
            _moss_schema(child)
    _moss_schema(items)


def _moss_name(name):
    if not name.isascii():
        return "fn_" + sha256(name.encode()).hexdigest()[:12]
    return re.sub(r"[^A-Za-z0-9_-]", "_", name)[:64]


def session_tools(protocol, request):
    if protocol in (LIVE, REALTIME):
        return wire_tools(request)
    if protocol != MOSS:
        return tools_for(request), {}
    tools, aliases = wire_tools(request, alias_base=_moss_name)
    for tool in tools:
        original = aliases.get(tool["name"])
        if original and not original.isascii():
            tool["description"] = original + " - " + tool.get("description", "")
        if "parameters" in tool:
            tool["parameters"] = deepcopy(tool["parameters"])
            _moss_schema(tool["parameters"])
    return tools, aliases


def handshake(protocol, model, backend, request, *, tools=None, parameters=None):
    """Ordered (outgoing JSON, expected acknowledgment) pairs."""
    if tools is None:
        tools, _ = session_tools(protocol, request)
    params = DEFAULTS[protocol] if parameters is None else parameters
    session = dict(instructions=request.prompt, tools=tools)
    pcm = dict(type="audio/pcm", rate=24000)
    if protocol == MOSS:
        return [
            (dict(action="attach_session", session_id=None, memory_scope="session",
                  delegation={"type": "server"}), "session_attached"),
            (dict(action="session.update", session=session), "session.updated"),
        ]
    if protocol == LIVE:
        responses = dict(model=backend, instructions=request.prompt, tools=tools,
                         reasoning={"effort": params["delegation"]["reasoning_effort"]}, tool_choice="auto",
                         max_output_tokens=1024, parallel_tool_calls=False)
        session = dict(model=model, instructions=request.prompt + "\nDelegate tool requests to the backend.",
                       audio=dict(format=pcm, output=dict(voice=params["voice"])),
                       delegation=dict(type="responses", responses=responses))
        return [(dict(type="session.start", session=session), "session.started")]
    if protocol in SEED_PROTOCOLS:
        if protocol == DOUBAO and not tools:
            session.pop("tools")
        session.update(model=model, audio={
            "input": {"format": {"type": "pcm", "rate": 16000}},
            "output": {"format": {"type": "pcm_s16le", "rate": 24000},
                       "voice": params["voice"]}})
        if backend:
            session["instructions"] += "\nCall ask_reasoning_backend with the complete spoken request."
            session["tools"] = [dict(type="function", name=BACKEND_TOOL,
                                     description="Ask the configured reasoning assistant.",
                                     parameters=dict(type="object", required=["question"],
                                                     properties={"question": {"type": "string"}}))]
        return [(dict(type="session.create", session=session), "session.created")]
    if protocol == QWEN:
        session.update(modalities=["text", "audio"], voice=params["voice"],
                       input_audio_format="pcm", output_audio_format="pcm",
                       turn_detection={"type": "server_vad"})
    elif protocol == REALTIME:
        if "reasoning_effort" in params:
            session["reasoning"] = {"effort": params["reasoning_effort"]}
        session.update(type="realtime", model=model, output_modalities=["audio"],
                       audio=dict(input=dict(format=pcm, turn_detection=dict(type="server_vad")),
                                  output=dict(format=pcm, voice=params["voice"])))
    else:
        raise ValueError("Unknown protocol")
    return [(dict(type="session.update", session=session), "session.updated")]


def packet(protocol, kind, **values):
    return {("action" if protocol == MOSS else "type"): kind, **values}


def audio_packet(protocol, pcm):
    if protocol == MOSS:
        return pcm
    kind = "session.input_audio.append" if protocol == LIVE else "input_audio_buffer.append"
    return packet(protocol, kind, audio=base64.b64encode(pcm).decode("ascii"))


def tool_output(protocol, cid, output=ACK):
    if protocol in SEED_PROTOCOLS:
        return dict(type="conversation.item.create",
                    items=[dict(type="message", role="tool", call_id=cid,
                                content=[dict(type="input_text", text=output)])])
    return packet(protocol, "response.item.create" if protocol == LIVE else "conversation.item.create",
                  item=dict(type="function_call_output", call_id=cid, output=output))


def unpack(protocol, raw):
    if isinstance(raw, bytes):
        if protocol != MOSS:
            raise LiveError("unexpected_binary")
        return "pcm", raw
    if protocol == MOSS:
        kind, data = raw["action"], raw.get("data") or {}
    else:
        kind, data = raw["type"], raw
    if protocol == LIVE and kind == "response.event":
        data = raw["event"]
        kind = data["type"]
    if kind in {"error", "session.error", "session.failed", "response.failed",
                "response.incomplete"} or data.get("error"):
        error = data.get("error") or data
        code = str(error.get("code", "") if isinstance(error, dict) else "").lower()
        if "rate" in code or "quota" in code or code == "429":
            raise LiveError("rate_limited")
        if "auth" in code or "key" in code or code in ("401", "403"):
            raise LiveError("authentication")
        raise LiveError("service_error")
    return kind, data


def calls_in(kind, data, protocol):
    if protocol == DOUBAO and kind == "response.function_call_arguments.done":
        items = data.get("items", [data])
        if not isinstance(items, list) or not items or not all(isinstance(i, dict) for i in items):
            raise ProtocolError("malformed_call", kind)
        return items
    # Some Realtime servers omit the function name until output_item.done.
    if kind == "response.function_call_arguments.done" and protocol != LIVE and data.get("name"):
        return [data]
    if kind == "response.output_item.done" and data["item"]["type"] == "function_call":
        return [data["item"]]
    if kind in ("response.done", "response.completed"):
        # Doubao may send only usage on a natural turn end.
        response = (data.get("response") or data) if protocol == DOUBAO else data["response"]
        if response.get("status") in ("failed", "incomplete"):
            raise LiveError("response_failed")
        return [item for item in response.get("output", []) if item.get("type") == "function_call"]
    return []


class ProtocolError(LiveError):
    """Only known event names and numeric offsets may accompany an error in run logs."""
    def __init__(self, code, event, *, argument_chars=None, json_offset=None):
        super().__init__(code)
        self.diagnostic = {}
        if event in ("session.update", "response.function_call_arguments.done",
                     "response.output_item.done", "response.done", "response.completed"):
            self.diagnostic["event"] = event
        if type(argument_chars) is int and type(json_offset) is int:
            self.diagnostic.update(argument_chars=argument_chars, json_offset=json_offset)


def parse_call(item, event=None):
    cid, name, args = item.get("call_id"), item.get("name"), item.get("arguments")
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except json.JSONDecodeError as exc:
            raise ProtocolError("malformed_call", event, argument_chars=len(args),
                                json_offset=exc.pos) from None
    if not all(isinstance(x, str) and x for x in (cid, name)) or not isinstance(args, dict):
        raise ProtocolError("malformed_call", event)
    return cid, dict(function=name, args=args)
