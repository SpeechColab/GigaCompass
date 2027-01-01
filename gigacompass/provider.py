"""Draft interfaces. A provider sees model inputs only, never labels or scores."""
from dataclasses import dataclass
import re
from typing import Iterable, Protocol


@dataclass(frozen=True)
class Request:
    sample_id: str
    audio_wav: bytes | None
    prompt: str
    tools: tuple[dict, ...] = ()
    history: tuple[dict, ...] = ()


@dataclass(frozen=True)
class Response:
    calls: tuple[dict, ...] = ()
    text: str | None = None
    audio_wav: bytes | None = None
    refused: bool = False


def wire_tools(request, *, alias_base=None):
    """Map dataset names to distinct wire names, preserving already valid names."""
    tools = [dict(tool, type="function") for tool in request.tools]
    reserved = {tool["name"] for tool in tools}
    aliases = {}
    for i, tool in enumerate(tools):
        original = tool["name"]
        if re.fullmatch(r"[A-Za-z0-9_-]{1,64}", original):
            continue
        base = (alias_base(original) if alias_base else re.sub(r"[^A-Za-z0-9_-]", "_", original)[:48]) or "tool"
        name = base
        suffix = i
        while name in reserved:
            name = f"{base[:48]}_{suffix}"
            suffix += 1
        reserved.add(name)
        aliases[name] = original
        tool["name"] = name
    return tools, aliases


class Provider(Protocol):
    def generate(self, request: Request) -> Response:
        """Return one normalized response or raise an exception for a failed turn."""
        ...


@dataclass(frozen=True)
class Event:
    elapsed_ms: int
    kind: str
    payload: bytes | str | dict


class StreamingProvider(Protocol):
    """Synchronous event adapter. Use sessions.Connection for concurrent playback."""

    def stream(self, events: Iterable[Event]) -> Iterable[Event]:
        """Use the same monotonic clock for user and model events."""
        ...
