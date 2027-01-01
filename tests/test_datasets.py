"""Offline integrity, ingestion, archive and provider-boundary regressions."""
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from gigacompass.benchmarks import run_benchmark
from gigacompass.datasets import prepare
from gigacompass.demo import silence
from gigacompass.manifests import discover
from gigacompass.provider import Response


class Datasets(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name)
        self.root = self.source / "cache"
        self.manifest = self.source / "records.jsonl"
        self.wav = self.source / "one.wav"
        self.wav.write_bytes(silence(24000))
        self.row = dict(id="one", fields={"tools": [{"name": "ping"}]},
                        target={"calls": [{"name": "ping", "arguments": {}}]},
                        groups={"subset": "demo"}, media=[{"path": "one.wav", "type": "audio"}])
        self.manifest.write_text(json.dumps(self.row))
        self.spec = discover().resolve("benchmark", "speech-fc", "s2s")

    def prepare(self, **opts):
        return prepare(self.spec, root=self.root, **opts)

    def test_round_trip_and_isolation(self):
        result = self.prepare(source_dir=self.source, sample_rate=16000)
        with patch.dict(os.environ, {"GIGACOMPASS_DATA_ROOT": str(self.root)}):
            cached = prepare(self.spec, offline=True, sample_rate=16000)
        self.assertTrue(cached["reused"])
        self.assertEqual(result["sha256"], cached["sha256"])
        data = Path(cached["records"])
        change = json.loads((data.parent / "transformations.jsonl").read_text())
        self.assertEqual((change["source"]["rate"], change["sent"]["rate"]), (24000, 16000))
        self.assertEqual(change["source"]["sha256"], hashlib.sha256(self.wav.read_bytes()).hexdigest())
        calls = []

        class Local:
            def generate(self, req):
                calls.append(req)
                return Response(calls=({"name": "ping", "arguments": {}},))

        report = run_benchmark(self.spec, data, provider=Local())
        self.assertEqual(report["overall"]["correct"], 1)
        self.assertFalse(hasattr(calls[0], "target"))
        self.assertEqual(hashlib.sha256(calls[0].audio_wav).hexdigest(), change["sent"]["wav_sha256"])
        self.assertEqual(calls[0].sample_id, "demo###one")
        self.wav.unlink()
        self.assertNotEqual(result["sha256"], self.prepare()["sha256"])
        self.assertTrue(self.prepare(sample_rate=16000, offline=True)["reused"])

    def test_cache_paths_stay_compatible_in_either_preparation_order(self):
        registry = discover()
        first = registry.resolve("benchmark", "silence", "asr")
        second = dict(first, task="other")
        for i, order in enumerate(((first, second), (second, first))):
            root = self.root / str(i)
            prepare(order[0], root=root, example=True)
            with self.assertRaisesRegex(ValueError, "Cache missing"):
                prepare(order[1], root=root, offline=True)
            prepare(order[1], root=root, example=True)
            for spec, prefix in ((first, "silence"), (second, ".cache/other/silence")):
                cached = prepare(spec, root=root, offline=True)
                self.assertEqual(Path(cached["records"]), root / prefix / "local/prepared/v1-native/records.jsonl")

    def test_existing_external_cache_belongs_to_its_original_task(self):
        spec = dict(discover().resolve("benchmark", "silence", "asr"), id="example", task="external")
        cached = prepare(spec, root=self.root, example=True)
        (self.root / ".cache/external/example").rename(self.root / "example")
        self.assertEqual(prepare(spec, root=self.root, offline=True)["sha256"], cached["sha256"])
        with self.assertRaisesRegex(ValueError, "Cache missing"):
            prepare(dict(spec, task="other"), root=self.root, offline=True)

    def test_corruption_and_revision_conflict(self):
        result = self.prepare(data=self.manifest)
        self.manifest.write_text(json.dumps(dict(self.row, id="two")))
        with self.assertRaisesRegex(ValueError, "revision"):
            self.prepare(source_dir=self.source)
        other = self.prepare(source_dir=self.source, revision="v2")
        self.assertNotEqual(result["sha256"], other["sha256"])
        (Path(result["records"]).parent / "audio/00000000.wav").write_bytes(b"bad")
        with self.assertRaisesRegex(ValueError, "SHA256"):
            self.prepare(offline=True)
        Path(other["records"]).write_bytes(b"")
        with self.assertRaisesRegex(ValueError, "SHA256"):
            self.prepare(offline=True, revision="v2")

    def test_source_metadata_tampering(self):
        self.prepare(source_dir=self.source)
        source = self.root / "speech-fc/local/source.json"
        source.write_text(json.dumps(dict(json.loads(source.read_text()), origin="altered")))
        with self.assertRaisesRegex(ValueError, "SHA256"):
            self.prepare(sample_rate=16000)

    def test_duplicate_missing_digest_and_escape(self):
        for media, repeat, message in [
            ({"path": "one.wav"}, 2, "Duplicate"),
            ({"path": "missing.wav"}, 1, "Missing WAV"),
            ({"path": "one.wav", "sha256": "0" * 64}, 1, "SHA256"),
            ({"path": "../one.wav"}, 1, "traversal"),
        ]:
            self.manifest.write_text((json.dumps(dict(self.row, media=[media])) + "\n") * repeat)
            with self.assertRaisesRegex(ValueError, message):
                self.prepare(data=self.manifest)
            self.assertFalse((self.root / "speech-fc/local").exists())

    def test_offline_miss_and_invalid_revision(self):
        with self.assertRaisesRegex(ValueError, "Cache missing"):
            self.prepare(offline=True)
        self.assertFalse(self.root.exists())
        for revision in ("../outside", "/file", ""):
            with self.assertRaises(ValueError):
                self.prepare(source_dir=self.source, revision=revision)

    def make_zip(self, extra=False):
        buf = io.BytesIO()
        with ZipFile(buf, "w") as archive:
            archive.writestr("records.jsonl", self.manifest.read_bytes())
            archive.writestr("one.wav", self.wav.read_bytes())
            if extra:
                archive.writestr("../escape.wav", b"x")
        return buf.getvalue()

    @patch("gigacompass.download.build_opener")
    def test_download_resumes_and_reuses_without_network(self, opener):
        archive = self.make_zip()
        checksum = hashlib.sha256(archive).hexdigest()
        kwargs = dict(url="https://example.org/sample.zip", sha256=checksum)
        fetch = opener.return_value.open
        first, second = io.BytesIO(archive[:20]), io.BytesIO(archive[20:])
        first.status, first.headers = 200, {"Content-Length": str(len(archive))}
        second.status, second.headers = 206, {"Content-Range": f"bytes 20-{len(archive)-1}/{len(archive)}"}
        fetch.side_effect = [first, second]
        with self.assertRaisesRegex(ValueError, "Interrupted"):
            self.prepare(**kwargs)
        result = self.prepare(**kwargs)
        self.assertEqual(fetch.call_args.args[0].get_header("Range"), "bytes=20-")
        self.assertTrue(self.prepare(**kwargs)["reused"])
        self.assertEqual(result["sha256"], self.prepare(offline=True)["sha256"])
        self.assertEqual(fetch.call_count, 2)

    @patch("gigacompass.download.build_opener")
    def test_invalid_zip(self, opener):
        archive = self.make_zip(extra=True)
        for checksum, message in (("1" * 64, "SHA256"), (hashlib.sha256(archive).hexdigest(), "relative")):
            response = io.BytesIO(archive)
            response.status, response.headers = 200, {}
            opener.return_value.open.return_value = response
            with self.assertRaisesRegex(ValueError, message):
                self.prepare(url="https://example.org/sample.zip", sha256=checksum)
        self.assertFalse((self.root / "speech-fc/local").exists())
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            self.prepare(url="http://example.org/file.zip", sha256=checksum)

    def test_native_speech_fc_replay(self):
        examples = Path(__file__).resolve().parents[1] / "examples/speech-fc"
        for name in ("two.wav", "three.wav"):
            (self.source / name).write_bytes(self.wav.read_bytes())
        data = examples / "manifest.jsonl"
        replay = examples / "predictions.jsonl"
        cached = self.prepare(data=data, audio_root=self.source)
        scores = [run_benchmark(self.spec, path, replay=replay)["overall"]
                  for path in (data, Path(cached["records"]))]
        self.assertEqual(scores[0], scores[1])
