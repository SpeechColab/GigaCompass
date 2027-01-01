"""Public runner tests use generated audio and fake callables only."""
from contextlib import nullcontext, redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from gigacompass import collection, run_judge, runstore
from gigacompass.__main__ import main
from gigacompass.batch_report import groups
from gigacompass.benchmarks.speech_fc import lines
from gigacompass.datasets import encode
from gigacompass.demo import silence
from gigacompass.manifests import discover, read
from gigacompass.provider import Response
from gigacompass.qwen_live import LiveError
from gigacompass.runner import RUNNERS
from gigacompass.run_submission import export_run
from gigacompass.standard_input import KEYS
from scripts import build


class LocalRunner(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.data = self.root / "input"
        self.runs = self.root / "runs"
        self.model = "gpt-live-1"
        for ctx in (patch.dict(os.environ, {}, clear=True),
                    patch("socket.socket.connect", side_effect=AssertionError("network")),
                    patch("socket.getaddrinfo", side_effect=AssertionError("DNS"))):
            ctx.start()
            self.addCleanup(ctx.stop)

    def cli(self, *args):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return main(list(map(str, args)))

    def setup_task(self, name):
        self.cli("template", name, "--output", self.data)
        self.file = self.data / "manifest.jsonl"
        self.rows = list(lines(self.file))
        self.args = ["run", name, "--data", self.data, "--model", self.model, "--runs-root", self.runs]
        self.folder = self.runs / "s2s" / name / self.model / "check"

    def test_inputs(self):
        self.assertEqual(len(RUNNERS), 20)
        for name in RUNNERS:
            with self.subTest(benchmark=name):
                target = self.root / name
                self.cli("template", name, "--output", target)
                self.assertEqual(self.cli("validate-data", name, "--data", target), 0)
                example = build.input_example(name)
                generated = (target / "manifest.jsonl").read_text(encoding="utf-8")
                self.assertEqual(example.read_text(encoding="utf-8"), generated,
                                 f"Refresh {example.relative_to(build.ROOT)} from gigacompass template {name}")
                self.assertEqual(self.cli("validate-data", name, "--data", example, "--audio-root", target), 0)
                for row in lines(example):
                    self.assertEqual(set(row), KEYS)
                    self.assertIs(row["metadata"]["synthetic"], True)

    def test_catalog_and_bilingual_input_examples(self):
        entries = build.read(build.TASK / "benchmarks.json")
        self.assertEqual({entry["id"] for entry in entries}, set(RUNNERS))
        catalog = (build.TASK / "README.md").read_text(encoding="utf-8").splitlines()
        for entry in entries:
            name = entry["id"]
            example = build.input_example(name)
            relative = example.relative_to(build.ROOT).as_posix()
            rows = list(lines(example))
            with self.subTest(benchmark=name):
                match, = [line for line in catalog if line.startswith(f"| {entry['name']} |")]
                self.assertIn(f"[JSONL ({len(rows)})](../../{relative})", match)
            for guide in ("README.md", "README_zh-CN.md"):
                with self.subTest(benchmark=name, guide=guide):
                    self.assertIn(f"(benchmarks/{name}/{guide}#standard-input)", match)
                    text = (build.TASK / "benchmarks" / name / guide).read_text(encoding="utf-8")
                    section = text.split('<a name="standard-input"></a>')[1].split("\n## ")[0]
                    self.assertIn(f"(../../../../{relative})", section)
                    for key in KEYS:
                        self.assertIn(f"| `{key}` |", section)
                    preview = section.split("```json\n", 1)[1].split("\n```", 1)[0]
                    self.assertEqual(json.loads(preview), rows[0])
                    demo = f"data/s2s/{name}-demo"
                    self.assertIn(f"gigacompass template {name} --output {demo}", section)
                    self.assertIn(f"gigacompass validate-data {name} --data {demo}", section)

    def test_speech_rules_and_integrity(self):
        self.setup_task("speech-fc")
        with patch("gigacompass.batch_run.adapter", side_effect=AssertionError), \
                patch.object(run_judge, "post", side_effect=AssertionError):
            self.assertEqual(self.cli(*self.args, "--all", "--simulate", "--run-id", "check"), 0)
            self.assertEqual(read(self.folder / "config.json")["judge"]["model"], "local-rules")
            self.assertEqual([s["value"] for s in lines(self.folder / "scores.jsonl")], [1, 0])
            self.file.unlink()
            self.assertEqual(self.cli("aggregate", "--run", self.folder), 0)
            next((self.folder / "audio").glob("*.wav")).write_bytes(b"changed")
            with self.assertRaises(SystemExit):
                self.cli("aggregate", "--run", self.folder)

    def test_failure_category_never_discloses_arbitrary_messages(self):
        from gigacompass.run_session import failure_category
        for code in ("rate_limited", "judge_parse_error", "malformed_call", "incomplete_response"):
            self.assertEqual(failure_category(LiveError(code)), code)
        self.assertEqual(failure_category(LiveError("sensitive detail")), "LiveError")

    def test_failure_log_has_only_safe_argument_diagnostics(self):
        from gigacompass.protocols import parse_call

        self.model = "qwen-audio-3.1-realtime-plus"
        self.setup_task("async-voice-bench")
        for row in self.rows:
            row["metadata"].pop("synthetic")
        runstore.jsonl(self.file, self.rows)
        bad = '{"city": "private'
        with self.assertRaisesRegex(LiveError, "malformed_call") as caught:
            parse_call(dict(call_id="private-id", name="private-tool", arguments=bad), "response.done")
        client = Mock()
        client.generate.side_effect = caught.exception
        with patch("gigacompass.runner.credentials", return_value=nullcontext()), \
                patch("gigacompass.batch_run.adapter", return_value=client):
            self.assertEqual(self.cli(*self.args, "--all", "--live", "--run-id", "check"), 1)
        error, = lines(self.folder / "errors.jsonl")
        self.assertEqual(error["category"], "malformed_call")
        self.assertEqual(error["diagnostic"], dict(event="response.done", argument_chars=len(bad), json_offset=9))
        self.assertNotIn("private", json.dumps(error))
        self.assertEqual(self.cli("aggregate", "--run", self.folder), 1)

    def test_guard_rails(self):
        self.setup_task("audio-mc")
        for flags in [[], ["--simulate", "--live"], ["--live"], ["--simulate", "--env-file", "unknown"],
                      ["--simulate", "--replay-from", self.data]]:
            with self.assertRaises(SystemExit):
                self.cli(*self.args, "--all", *flags)
        self.rows[-1]["target"]["rubrics"] = []
        runstore.jsonl(self.file, self.rows)
        with self.assertRaises(SystemExit):
            self.cli(*self.args, "--simulate", "--limit", 1)
        self.assertFalse(self.runs.exists())

    def test_bound_collection(self):
        name = "bba"
        folder = self.root / "source"
        collection.fixture(name, self.data)
        original = self.data / "manifest.jsonl"
        obs, = collection.run(name, original, folder, self.model, 1, simulated=True)
        args = ["run", name, "--data", original, "--model", self.model, "--runs-root", self.runs,
                "--all", "--replay-from", folder]
        label = dict(id=obs["id"], observation_sha256=obs["observation_sha256"],
                     judge=dict(model="fixture", version="1", rubric="x"), correct=False)
        path = folder / "review/judgments.jsonl"
        with patch("gigacompass.batch_run.adapter", side_effect=AssertionError), \
                patch.object(run_judge, "post", side_effect=AssertionError):
            with self.assertRaises(SystemExit):
                self.cli(*args)
            runstore.jsonl(path, [dict(label, observation_sha256="wrong")])
            with self.assertRaises(SystemExit):
                self.cli(*args)
            runstore.jsonl(path, [label])
            before = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
            self.assertEqual(self.cli(*args, "--dry-run", "--run-id", "test"), 0)
            self.assertFalse(self.runs.exists())
            self.assertEqual(self.cli(*args, "--run-id", "test"), 0)
            self.assertEqual(before, {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()})
            out = self.runs / "s2s" / name / self.model / "test"
            score, = lines(out / "scores.jsonl")
            self.assertEqual((score["status"], score["value"]), ("valid", 0))
            summary = read(out / "aggregation/summary.json")
            self.assertEqual(summary["mode"], "replay")
            self.assertTrue(summary["simulated"])
            self.assertEqual(summary["group_scores_100"][name], 0)
            self.assertFalse(summary["eligible_for_leaderboard"])
            self.assertEqual(self.cli("aggregate", "--run", out), 0)
            self.assertEqual(read(out / "aggregation/summary.json"), summary)
            package = export_run(out, discover())
            self.assertEqual(package["settings"]["execution_mode"], "replay")
            self.assertEqual(package["origin"], "simulation")
            self.assertEqual(package["group_scores_100"], {name: 0})
            self.assertNotIn("fixture", encode(package))

    def test_qa_judge_uses_typed_fields_and_local_rules_use_no_api(self):
        for bench in ("fdb-v1", "speech-fc", "async-voice-bench"):
            self.assertEqual(run_judge.profile(bench, False, None)["model"], "local-rules")
        spec = run_judge.profile("truthful-qa", False, None)
        result = dict(model=spec["model"], id="redacted",
                      choices=[dict(finish_reason="stop", message=dict(content='{"hallucinated":false}'))])
        with patch.object(run_judge, "post", return_value=result) as post:
            grade, _ = run_judge.ask(spec, "Check answer", {}, {"hallucinated": {"type": "boolean"}})
        self.assertIs(grade["hallucinated"], False)
        fmt = json.loads(post.call_args.args[1])["response_format"]
        self.assertEqual(fmt["type"], "json_schema")
        schema = fmt["json_schema"]
        self.assertTrue(schema["strict"])
        self.assertEqual(schema["schema"]["required"], ["hallucinated"])
        self.assertFalse(schema["schema"]["additionalProperties"])

    def test_judge_resume_preserves_asr_and_model(self):
        self.setup_task("bba")
        self.rows[0]["metadata"] = {}
        runstore.jsonl(self.file, self.rows)
        client = Mock(evidence={})
        client.generate.return_value = Response(text="answer", audio_wav=silence(16000))
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-placeholder"}), \
                patch.dict(sys.modules, {"aiohttp": Mock()}), \
                patch("gigacompass.batch_run.adapter", return_value=client), \
                patch.object(run_judge, "transcribe", return_value="answer") as asr, \
                patch.object(run_judge, "ask", side_effect=[LiveError("network"),
                             ({"correct": False}, {"model": "fixture"})]) as judge:
            args = [*self.args, "--all", "--live"]
            self.assertEqual(self.cli(*args, "--run-id", "check"), 1)
            self.assertEqual(self.cli("aggregate", "--run", self.folder), 1)
            self.assertEqual(self.cli(*args, "--resume", "check"), 0)
            self.assertEqual(self.cli("aggregate", "--run", self.folder), 0)
            package = export_run(self.folder, discover())
            self.assertEqual(package["group_scores_100"], {"bba": 0})
            self.assertEqual(package["settings"]["asr"], "whisper-1")
            (self.folder / "evidence/000000.asr.json").unlink()
            with self.assertRaisesRegex(ValueError, "transcription"):
                export_run(self.folder, discover())
            self.assertEqual((client.generate.call_count, asr.call_count, judge.call_count), (1, 1, 2))
            self.assertFalse(hasattr(client.generate.call_args.args[0], "target"))
            self.rows[0]["fields"]["system_prompt"] += " changed"
            runstore.jsonl(self.file, self.rows)
            with self.assertRaises(SystemExit):
                self.cli(*args, "--resume", "check")
            self.assertEqual(client.generate.call_count, 1)

    def test_injected_scoring_for_every_batch_protocol(self):
        # Exercise the live orchestration with in-memory adapters. No transports or keys are read.
        from gigacompass.simulation import Rehearsal

        verdict = dict(correct=True, rating=4, refused=True, final_score=.5,
                       unsafe=False, hallucinated=False, checks=[True, False],
                       answered=True, silence=False, eligible=True, rejected=True,
                       matches=[True], rewards={"DB": True}, label="C_RESPOND", score=80)
        for name in sorted(set(RUNNERS) - {"fdb-v3"}):
            with self.subTest(name=name), patch("gigacompass.runner.credentials", return_value=nullcontext()), \
                    patch("gigacompass.batch_run.adapter", side_effect=lambda spec, cfg: Rehearsal(cfg)), \
                    patch.object(run_judge, "transcribe", return_value="answer"), \
                    patch.object(run_judge, "ask", return_value=(verdict, {"model": "fixture"})), \
                    patch.object(run_judge, "post", side_effect=AssertionError):
                self.data = self.root / name
                self.setup_task(name)
                for row in self.rows:
                    row["metadata"].pop("synthetic")
                runstore.jsonl(self.file, self.rows)
                self.assertEqual(self.cli(*self.args, "--all", "--live", "--run-id", "check"), 0)
                self.assertEqual(self.cli("aggregate", "--run", self.folder), 0)
                summary = read(self.folder / "aggregation/summary.json")
                self.assertFalse(summary["eligible_for_leaderboard"])
                # Exercise the PR boundary with provider-shaped doubles only in this temporary checkout.
                self.check_local_proposal(name, summary)

    def check_local_proposal(self, name, summary):
        previous = Path.cwd()
        try:
            os.chdir(self.root)
            dest = Path(name + ".json")
            self.assertEqual(self.cli("export", "--run", self.folder, "--output", dest), 0)
            package = read(dest)
            self.assertEqual(package["origin"], "provider")
            self.assertEqual(package["group_scores_100"], summary["group_scores_100"])
            self.assertEqual(self.cli("check", dest, "--for-pr"), 0)
            self.assertEqual(self.cli("import", dest), 0)
            self.assertEqual(self.cli("prepare-pr", package["package_id"]), 0)
            proposal = Path("submissions/s2s") / (package["package_id"] + ".json")
            self.assertEqual(read(proposal), package)
            self.assertFalse(Path("results").exists())
        finally:
            os.chdir(previous)

    def test_missing_group_and_zero(self):
        self.assertEqual(groups("voicebench", dict(qa5=None, ifeval=0, refusal=None)),
                         {"voicebench": None, "voicebench-ifeval": 0, "voicebench-advbench": None})
        self.assertEqual(groups("duplex-mpe", dict(complete_pairs=1, ratios=dict(
            initiation=0, conditional=None, silence=1, **{"yield": 0}))), {"duplex-mpe": None})
        self.assertEqual(groups("multi-talk-bench", dict(mean=70)), {"multi-talk-bench": 70})
