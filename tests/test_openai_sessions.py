"""Offline regressions from the two-case OpenAI audio pilot."""
import asyncio
import unittest

from gigacompass.duplex import Exchange
from gigacompass.protocols import LIVE, REALTIME, handshake
from gigacompass.provider import Request


class Wire:
    def __init__(self):
        self.sent = []
        self.messages = asyncio.Queue()

    async def send(self, message):
        self.sent.append(message)
        if message["type"] == "session.close":
            self.messages.put_nowait({"type": "session.closed"})

    async def read(self):
        return await self.messages.get()


class OpenAISessions(unittest.IsolatedAsyncioTestCase):
    async def test_public_function_names_round_trip_without_collisions(self):
        names = ["math.area", "math_area", "math_area_0", "x" * 75]
        request = Request("one", None, "", tuple({"name": n} for n in names))
        for protocol in (LIVE, REALTIME):
            start, = handshake(protocol, "model", "backend", request)
            session = start[0]["session"]
            tools = (session["delegation"]["responses"] if protocol == LIVE else session)["tools"]
            aliases = [t["name"] for t in tools]
            self.assertEqual(len(set(aliases)), len(names))
            self.assertEqual(aliases[1:3], names[1:3])
            wire = Wire()
            exchange = Exchange(wire, protocol, "model", None, request,
                                {"mock_replies": 0, "backend_tool_calls": 0}, None)
            for i, alias in enumerate(aliases):
                self.assertRegex(alias, r"^[A-Za-z0-9_-]{1,64}$")
                await exchange.handle_call(dict(call_id=str(i), name=alias, arguments="{}"), "r")
                self.assertEqual(exchange.calls[str(i)]["function"], names[i])
            self.assertEqual([t["name"] for t in request.tools], names)

    async def test_live_drain_and_spoken_transcript(self):
        wire = Wire()
        exchange = Exchange(wire, LIVE, "model", "backend", Request("id", None, ""),
                            {"backend_replies": 0}, None)

        async def receive():
            return [e.payload async for e in exchange.events() if e.kind == "transcript"]

        reader = asyncio.create_task(receive())
        wire.messages.put_nowait(dict(type="response.created", response={"id": "r"}))
        wire.messages.put_nowait(dict(type="response.event", event=dict(
            type="response.output_text.delta", delta="backend only")))
        wire.messages.put_nowait(dict(type="session.output_transcript.delta", delta="spoken"))
        await asyncio.sleep(0)
        self.assertEqual(exchange.active, {"r"})
        sender = asyncio.create_task(exchange.finish_input())
        await asyncio.sleep(0)
        self.assertFalse(wire.sent)
        wire.messages.put_nowait(dict(type="response.completed", response={"id": "r", "output": []}))
        await asyncio.wait_for(sender, 2)
        self.assertEqual(await asyncio.wait_for(reader, 2), ["spoken"])
        self.assertEqual(wire.sent, [{"type": "session.close"}])
