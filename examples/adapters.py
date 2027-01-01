"""Two deterministic examples of translating provider output. No external calls."""
import json

from gigacompass.provider import Request, Response


class Structured:
    def generate(self, request: Request) -> Response:
        # Replace this canned response with a call to your provider.
        answer = {"tool_calls": [{"name": "clock", "arguments": {"city": "Tokyo"}}]}
        return Response(calls=tuple(answer["tool_calls"]))


class Serialized:
    def generate(self, request: Request) -> Response:
        # This example provider serializes arguments as JSON text.
        answer = {"function": "clock", "params": '{"city":"Tokyo"}'}
        call = {"name": answer["function"], "arguments": json.loads(answer["params"])}
        return Response(calls=(call,))
