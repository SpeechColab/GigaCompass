"""Live transports. Offline tests inject a socket and never construct this client."""
from contextlib import asynccontextmanager
import json
import os

from .protocols import SEED_PROTOCOLS, QWEN, address, tools_for
from .qwen_live import LiveError


def credential(name):
    value = os.environ.get(name, "").strip()
    if value in ("", "****"):
        raise LiveError("missing_" + name)
    return value


def status_error(status):
    if status in (401, 403):
        return LiveError("authentication")
    return LiveError("rate_limited" if status == 429 else "service_error")


class Socket:
    def __init__(self, client, ws):
        self.client = client
        self.ws = ws

    async def send(self, frame):
        if isinstance(frame, bytes):
            await self.ws.send_bytes(frame)
        else:
            await self.ws.send_json(frame)

    async def read(self):
        import aiohttp
        message = await self.ws.receive()
        if message.type == aiohttp.WSMsgType.BINARY:
            return message.data
        if message.type == aiohttp.WSMsgType.TEXT:
            try:
                return json.loads(message.data)
            except json.JSONDecodeError:
                raise LiveError("malformed_event") from None
        raise LiveError("disconnected")

    async def close(self):
        await self.ws.close()

    async def ark(self, model, question, request):
        """The selected Seed branch alone can use this secondary credential."""
        body = dict(model=model, instructions=request.prompt, input=question,
                    reasoning={"effort": "low"}, max_output_tokens=4096,
                    tools=tools_for(request), stream=False)
        headers = {"Authorization": "Bearer " + credential("ARK_API_KEY")}
        async with self.client.post("https://ark.cn-beijing.volces.com/api/v3/responses",
                                    json=body, headers=headers, allow_redirects=False,
                                    timeout=30) as response:
            if response.status != 200:
                raise status_error(response.status)
            return await response.json()


@asynccontextmanager
async def open_socket(provider, model):
    import aiohttp
    protocol = provider["id"]
    key = credential(provider["auth"]["api_key_env"])
    workspace = credential("BAILIAN_WORKSPACE_ID") if protocol == QWEN else None
    url = address(protocol, model, workspace)
    headers = {"X-Api-Key": key} if protocol in SEED_PROTOCOLS else {"Authorization": "Bearer " + key}
    async with aiohttp.ClientSession(trust_env=False, timeout=aiohttp.ClientTimeout(
            total=None, sock_connect=12, connect=15)) as client:
        try:
            async with client.ws_connect(url, headers=headers, max_msg_size=8 * 1024 * 1024) as ws:
                yield Socket(client, ws)
        except aiohttp.WSServerHandshakeError as exc:
            raise status_error(exc.status) from None
        except aiohttp.ClientError:
            raise LiveError("connection_error") from None
