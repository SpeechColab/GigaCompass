"""Data-only S2S extensions in an empty consumer project, in source and wheel."""
import asyncio
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from uuid import uuid4

from gigacompass.__main__ import main
from gigacompass import collection, profiles
from gigacompass.contributions import check_files
from gigacompass.datasets import fingerprint
from gigacompass.demo import silence
from gigacompass.duplex import DuplexProvider
from gigacompass.manifests import discover, read
from gigacompass.provider import Request
from gigacompass.qwen_live import LiveError
from gigacompass.runner import RUNNERS
from gigacompass.sessions import Session
from gigacompass.simulation import Service, tick
from gigacompass.submissions import validate


def spec(name):
    return dict(id=name, schema_version=2, provider="openai-live", provider_version="1",
                model="gpt-live-1", parameters=dict(delegation=dict(
                    type="responses", backend="gpt-6-astra", reasoning_effort="medium")))


class Profiles(unittest.TestCase):
    def setUp(self):
        project = TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(project.name)
        for guard in (patch.dict(os.environ, {}, clear=True),
                      patch("socket.socket.connect", side_effect=AssertionError("No sockets")),
                      patch("socket.getaddrinfo", side_effect=AssertionError("No DNS"))):
            guard.start()
            self.addCleanup(guard.stop)
        self.root = Path(project.name)
        self.name = "experiment-" + uuid4().hex[:10]
        self.path = Path("configs/models", self.name + ".yaml")
        self.path.parent.mkdir(parents=True)
        self.spec = spec(self.name)

    def write(self, data):
        self.path.write_text(json.dumps(data), encoding="utf-8")

    def cli(self, *args, reject=False):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            try:
                code = main(list(map(str, args)))
            except SystemExit as exc:
                if reject and exc.code == 2:
                    return err.getvalue()
                self.fail(err.getvalue())
        self.assertFalse(reject)
        self.assertEqual(code, 0, err.getvalue())
        return out.getvalue().strip()

    def test_one_new_file_all_benchmarks(self):
        self.assertNotIn(self.name, self.cli("list", "models"))
        self.write(self.spec)
        check_files([(self.path.as_posix(), self.path.read_bytes())])
        self.assertIn(self.name, self.cli("list", "models"))
        self.cli("validate", "model", self.name)
        for name in RUNNERS:
            with self.subTest(benchmark=name):
                data = Path("data", name)
                self.cli("template", name, "--output", data)
                self.cli("validate-data", name, "--data", data)
                opts = ("--model", self.name)
                info = json.loads(self.cli("inspect", name, *opts))["runner"]
                self.assertTrue(info["supported"])
                command = ("run", name, *opts, "--simulate", "--all", "--data", data, "--run-id", "same")
                preview = json.loads(self.cli(*command, "--dry-run"))
                self.assertEqual(preview["inference"], info["inference"])
                self.cli(*command)
                folder = Path("runs/s2s", name, self.name, "same")
                config = read(folder / "config.json")
                self.assertEqual(config["profile"]["profile_sha256"], preview["inference"]["profile_sha256"])
                self.assertTrue(json.loads(self.cli("aggregate", "--run", folder))["complete"])
                ident = self.cli("export", "--run", folder)
                path = Path("runs/exports", ident + ".json")
                package = read(path)
                self.assertEqual(package["schema"], "s2s-run-2")
                self.assertEqual(package["settings"]["profile"], profiles.public(config["profile"]))
                self.assertEqual(self.cli("check", path), ident)
                self.assertEqual(read(Path(self.cli("import", path))), package)
                self.assertIn("local only", self.cli("check", path, "--for-pr", reject=True))
        self.path.unlink()
        self.assertNotIn(self.name, self.cli("list", "models"))
        self.assertTrue(json.loads(self.cli("aggregate", "--run", folder))["complete"])

    def test_wire_requests_and_acknowledgments(self):
        def run(config, wire):
            return asyncio.run(DuplexProvider.from_model(config).run(
                Request("one", silence(16000), "test"), connect=wire.connect, scheduler=Session(sleep=tick)))

        for backend, effort in (("gpt-6.3-astra", "high"), ("gpt-6-astra", "medium"), ("gpt-6-astra", "low"),
                                ("gpt-6-sol", "low"), ("gpt-6-sol", "medium")):
            self.spec["parameters"]["delegation"].update(backend=backend, reasoning_effort=effort)
            self.write(self.spec)
            config = discover().resolve("model", self.name)
            wire = Service(config)
            run(config, wire)
            session = wire.sent("session.start")[0]["session"]
            self.assertEqual(session["model"], "gpt-live-1")
            self.assertEqual(session["audio"]["output"]["voice"], "marin")
            responses = session["delegation"]["responses"]
            self.assertEqual(responses["model"], backend)
            self.assertEqual(responses["reasoning"], {"effort": effort})
        with self.assertRaisesRegex(LiveError, "reasoning_mismatch"):
            run(config, Service(config, error="effort"))
        with self.assertRaisesRegex(LiveError, "backend_mismatch"):
            run(config, Service(config, error="backend"))

        config = discover().resolve("model", "gpt-live-1.2-astra-high")
        wire = Service(config)
        run(config, wire)
        session = wire.sent("session.start")[0]["session"]
        self.assertEqual(session["model"], "gpt-live-1.2")
        self.assertEqual(session["audio"]["output"]["voice"], "marin")
        responses = session["delegation"]["responses"]
        self.assertEqual(responses["model"], "gpt-6.3-astra")
        self.assertEqual(responses["reasoning"], {"effort": "high"})

    def test_custom_qwen_handshake_and_frozen_model(self):
        self.write(dict(self.spec, provider="qwen-live", model="qwen-audio-3.1-live",
                        parameters=dict(voice="test-voice", frontend="test-session")))
        model = discover().resolve("model", self.name)
        from gigacompass.simulation import LiveService, simulate
        actual = []
        send = LiveService.send_json

        async def capture(socket, packet):
            if packet["type"] == "session.update":
                actual.append(packet["session"])
            await send(socket, packet)

        with patch.object(LiveService, "send_json", capture):
            simulate(model, Request("one", silence(16000), "test"))
        self.assertEqual((actual[0]["model"], actual[0]["voice"]), ("test-session", "test-voice"))
        self.write(dict(self.spec, provider="qwen-live", parameters={}))
        with self.assertRaisesRegex(ValueError, "pinned"):
            discover()

    def test_default_and_astra_stay_separate(self):
        self.cli("template", "fdb-v3", "--output", "data/fdb")
        command = ("run", "fdb-v3", "--data", "data/fdb", "--simulate", "--all", "--model")
        digests = set()
        for name, backend, effort in (("gpt-live-1", "gpt-6.1-sol", "low"),
                                      ("gpt-live-astra-medium", "gpt-6-astra", "medium"),
                                      ("gpt-live-1.2-astra-high", "gpt-6.3-astra", "high")):
            self.cli(*command, name, "--run-id", "common")
            folder = Path("runs/s2s/fdb-v3", name, "common")
            config = read(folder / "config.json")
            digests.add(config["profile"]["profile_sha256"])
            obs = json.loads((folder / "observations.jsonl").read_text().splitlines()[0])
            for field in ("", "reported_"):
                self.assertEqual(obs["transport"][field + "backend"], backend)
                self.assertEqual(obs["transport"][field + "reasoning_effort"], effort)
            self.assertIn(backend, (folder / "aggregation/report.md").read_text())
        self.assertEqual(len(digests), 3)

    def test_validation_and_capability_boundaries(self):
        for update in ({"endpoint": "not-allowed"}, {"revision": "custom"}, {"schema_version": 3},
                       {"backend": "conflict"}, {"parameters": {"voice": ""}},
                       {"parameters": {"delegation": {"backend": "model", "reasoning_effort": "medum"}}},
                       {"parameters": {"delegation": {"backend": "model", "effrot": "low"}}},
                       {"parameters": {"delegation": {"backend": "model", "type": "ark"}}},
                       {"parameters": {"delegation": {}}}, {"parameters": {"temperature": 0}},
                       {"parameters": None}, {"parameters": {"api_key": "never"}},
                       {"capabilities": {"duplex": True}}, {"provider": "moss-live"},
                       {"provider": "doubao-seed-realtime", "parameters": {}}):
            self.write(dict(self.spec, **update))
            with self.subTest(update=update), self.assertRaises(ValueError):
                discover()
        self.write(self.spec)
        with self.assertRaisesRegex(ValueError, "delegation"):
            profiles.resolve(dict(discover().resolve("model", self.name), delegate=True))

    def test_digest_resume_and_tamper(self):
        self.write(self.spec)
        def current():
            return profiles.resolve(discover().resolve("model", self.name))
        initial = current()
        self.spec.update(display_name="Friendly title")
        self.spec["parameters"]["voice"] = "marin"
        self.write(self.spec)
        self.assertEqual(initial["profile_sha256"], current()["profile_sha256"])
        self.assertNotEqual(initial["sources"], current()["sources"])
        self.cli("template", "fdb-v3", "--output", "data/fdb")
        args = ("run", "fdb-v3", "--data", "data/fdb", "--all", "--model", self.name, "--simulate")
        self.cli(*args, "--run-id", "test")
        folder = Path("runs/s2s/fdb-v3", self.name, "test")
        original = (folder / "config.json").read_bytes()
        self.cli(*args, "--resume", "test")
        ident = self.cli("export", "--run", folder)
        package = read(Path("runs/exports", ident + ".json"))
        forged = deepcopy(package)
        copy = forged["settings"]["profile"]
        copy["effective"]["parameters"]["delegation"]["reasoning_effort"] = "low"
        copy["profile_sha256"] = fingerprint(copy["effective"])
        del forged["package_id"]
        forged["package_id"] = fingerprint(forged)
        with self.assertRaises(ValueError):
            validate(forged, discover())
        self.spec["parameters"]["delegation"]["reasoning_effort"] = "low"
        self.write(self.spec)
        self.assertNotEqual(initial["profile_sha256"], current()["profile_sha256"])
        self.assertIn("profile differs", self.cli(*args, "--resume", "test", reject=True))
        self.assertEqual((folder / "config.json").read_bytes(), original)
        self.assertTrue(json.loads(self.cli("aggregate", "--run", folder))["complete"])
        with self.assertRaises(ValueError):
            validate(package, discover())

    def test_collection_replay_keeps_original_parameters(self):
        self.write(self.spec)
        data, dest = Path("input"), Path("source")
        collection.fixture("speech-fc", data)
        manifest = data / "manifest.jsonl"
        collection.run("speech-fc", manifest, dest, self.name, 1, simulated=True)
        saved = read(dest / "settings.json")["profile"]
        self.spec["parameters"]["delegation"]["reasoning_effort"] = "low"
        self.write(self.spec)
        self.cli("run", "speech-fc", "--model", self.name, "--data", manifest, "--all",
                 "--replay-from", dest, "--run-id", "copy")
        folder = Path("runs/s2s/speech-fc", self.name, "copy")
        self.assertEqual(read(folder / "config.json")["profile"], saved)
        self.assertIn("differs from registration", self.cli("export", "--run", folder, reject=True))
