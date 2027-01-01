import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from gigacompass.benchmarks.speech_fc import lines
from gigacompass.collection import fixture, inputs
from gigacompass.demo import silence
from gigacompass.staging import prepare


class StagingTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.dest = self.folder / "cache"
        (self.folder / "question.wav").write_bytes(silence(16000))

    def source(self, key, row):
        path = self.folder / (key + ".jsonl")
        path.write_text(json.dumps(row) + "\n")
        return key, path, self.folder

    def test_optional_float_wav(self):
        try:
            import soundfile
            import numpy as np
        except ImportError:
            self.skipTest("Optional codecs unavailable")
        from gigacompass.collection import audio_bytes
        from gigacompass.audio import convert_wav
        from gigacompass.download import digest
        path = self.folder / "source.wav"
        soundfile.write(path, np.array([0., .5, -.5]), 16000, subtype="FLOAT")
        decoded = audio_bytes(path, dict(sha256=digest(path)))
        self.assertEqual(convert_wav(decoded).pcm, bytes((0, 0, 0, 64, 0, 192)))

    def test_subsets_keep_original_id(self):
        raw = self.source("advbench", dict(index=0, question="private", audio_path="question.wav"))
        qa = self.source("mmsu", dict(id="0", fields={}, media=[dict(path="question.wav")],
                                     groups=dict(testset="mmsu")))
        with self.assertRaises(ValueError):
            prepare("voicebench", [raw], "sample", self.dest)
        meta = prepare("voicebench", [raw, qa], "sample", self.dest, prompt="")
        self.assertEqual((meta["selected"], meta["unique_media"]), (2, 1))
        rows, _ = inputs("voicebench", self.dest / "manifest.jsonl", 2)
        self.assertEqual([r["id"] for r in rows], ["advbench/0", "mmsu/0"])
        self.assertNotIn("private", json.dumps(rows[0]["fields"]))
        self.assertEqual([r["source_provided_hash"] for r in lines(self.dest / "selection.jsonl")],
                         [[False], [False]])
        with self.assertRaises(FileExistsError):
            prepare("voicebench", [raw], "sample", self.dest)

    def test_invalid_inputs_do_not_create_cache(self):
        for item in (dict(path="question.wav", sha256="wrong"), dict(path="../question.wav")):
            source = self.source("raw", dict(id="a", fields={}, media=[item]))
            with self.assertRaises(ValueError):
                prepare("bba", [source], "invalid", self.dest, prompt="")
            self.assertFalse(self.dest.exists())

    def test_paired_media_and_immutable_source(self):
        src = self.folder / "raw"
        fixture("fdb-v1-5", src)
        path = src / "manifest.jsonl"
        original = path.read_bytes()
        meta = prepare("fdb-v1-5", [("pair", path, src)], "v1", self.dest, limit=1)
        self.assertEqual(meta["selected"], 1)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(len(inputs("fdb-v1-5", self.dest / "manifest.jsonl", 1)[1][0]), 2)
