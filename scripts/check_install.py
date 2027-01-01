"""Build locally and check a wheel without fetching packages or using model services."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import venv
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ("list", "68ba12a22444d1be497b3a8b5dd77aae08f5582182a084164a69a8b6ca5c171e"),
    ("inspect speech-fc --legacy", "8d685f249d2f4369ab1cdbdab6a8f9a524f3aad60bcacac5de5e97d07ef392b9"),
    ("demo --provider examples.adapters:Structured", "26ac9908b910b003271a5afed3284a8b7a415076239720afba681d827993fa7c"),
    ("demo --provider examples.adapters:Serialized", "087250e1a78bbffa13b6e8ad8cb9f1e19b46637d8dc76376a9386a3dcead5def"),
    ("evaluate speech-fc --data examples/speech-fc/manifest.jsonl --predictions examples/speech-fc/predictions.jsonl",
     "205691888cdb4193e51d195e667bfec276d0abc8cab2e078b4510bc6f5963bd1"),
]


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def verify(tmp):
    env = {**os.environ, "PIP_NO_INDEX": "1", "PIP_DISABLE_PIP_VERSION_CHECK": "1",
           "PYTHONNOUSERSITE": "1", "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    env.pop("PYTHONPATH", None)
    env.pop("GIGACOMPASS_DATA_ROOT", None)
    project = tmp / "consumer"
    project.mkdir()
    venv.create(tmp / "env", with_pip=True)
    scripts = tmp / "env" / ("Scripts" if os.name == "nt" else "bin")
    python = str(scripts / "python")
    command = str(scripts / "gigacompass")

    def run(*argv, cwd=project, success=True):
        p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8")
        check((p.returncode == 0) == success, f"Unexpected exit {p.returncode} for {argv}\n{p.stderr}")
        return p.stdout

    run(sys.executable, "-m", "pip", "wheel", "--no-build-isolation", "--no-deps",
        "--wheel-dir", str(tmp), str(ROOT))
    wheel, = tmp.glob("*.whl")
    with ZipFile(wheel) as archive:
        for entry in json.loads((ROOT / "tasks/s2s/benchmarks.json").read_text(encoding="utf-8")):
            name = entry["id"]
            folder = "speech-fc/standard" if name == "speech-fc" else name
            member = f"examples/{folder}/manifest.jsonl"
            check(archive.read("gigacompass/" + member) == (ROOT / member).read_bytes(),
                  "Wheel differs from " + member)
        for runner in (ROOT / "tasks").glob("*/benchmarks/*/runner.py"):
            member = runner.relative_to(ROOT).as_posix()
            check(archive.read("gigacompass/" + member) == runner.read_bytes(),
                  "Wheel differs from " + member)
    print("Installed test wheel SHA256", hashlib.sha256(wheel.read_bytes()).hexdigest())
    run(python, "-m", "pip", "install", "--no-deps", str(wheel))
    for args, expected in CASES:
        src = run(sys.executable, "-m", "gigacompass", *args.split(), cwd=ROOT)
        check(hashlib.sha256(src.encode()).hexdigest() == expected, f"Baseline mismatch for {args}")
        installed = args.split() if "--predictions" not in args else ["evaluate", "speech-fc", "--example"]
        check(src == run(command, *installed), f"Wheel mismatch for {args}")
    print("Verified all five legacy command outputs in source and wheel")

    args = ["inspect", "fdb-v3", "--model", "gpt-live-1"]
    info = json.loads(run(command, *args))
    check(info == json.loads(run(sys.executable, "-m", "gigacompass", *args, cwd=ROOT)),
          "Installed inspection differs from source")
    for name in ("fdb-v3", "speech-fc", "audio-mc", "async-voice-bench"):
        path = "examples-" + name
        run(command, "template", name, "--output", path)
        run(command, "validate-data", name, "--data", path)
        preview = json.loads(run(command, "run", name, "--data", path, "--model", "gpt-live-1",
                                 "--all", "--simulate", "--dry-run"))
        check(preview["ready"] and not Path(preview["output"]).exists(), "Installed offline preflight")
        run(command, "run", name, "--data", path, "--model", "gpt-live-1",
            "--all", "--simulate", "--run-id", "package-check")
        output = "runs/s2s/" + name + "/gpt-live-1/package-check"
        summary = json.loads(run(command, "aggregate", "--run", output))
        check(summary["simulated"] and summary["complete"], "Installed S2S runner")
        ident = run(command, "export", "--run", output).strip()
        package = "runs/exports/" + ident + ".json"
        check(run(command, "check", package).strip() == ident, "Installed export and check")
        inbox = run(command, "import", package).strip()
        check((project / inbox).read_bytes() == (project / package).read_bytes(), "Installed import")
        run(command, "prepare-pr", ident, success=False)
        check(not (project / "submissions").exists(), "Simulated PR rejected")
    run(command, "run", "fdb-v3", "--data", "examples-fdb-v3", "--model", "doubao-seed-realtime-1.0",
        "--all", "--simulate", "--run-id", "doubao-check")
    summary = json.loads(run(command, "aggregate", "--run",
                             "runs/s2s/fdb-v3/doubao-seed-realtime-1.0/doubao-check"))
    check(summary["simulated"] and summary["complete"], "Installed Doubao Seed Realtime runner")
    print("Verified installed S2S tool, dialogue and asynchronous workflows with local package checks")

    run(python, "-c", "from gigacompass.contracts import examples; assert len(examples()) == 4")
    shutil.copyfile(ROOT / "tests/test_profiles.py", project / "test_profiles.py")
    run(python, "-m", "unittest", "test_profiles")
    print("Verified installed single-file profiles with random IDs on all S2S runners")
    shutil.copyfile(ROOT / "tests/test_duplex.py", project / "test_duplex.py")
    run(python, "-m", "unittest", "test_duplex")
    shutil.copyfile(ROOT / "tests/test_workflow.py", project / "test_workflow.py")
    run(python, "-m", "unittest", "test_workflow")
    print("Verified installed model simulations, recovery and immutable rescoring")
    print("Verified installed duplex models and optional Seed delegation offline")
    for task, name in (("asr", "silence"), ("text", "greeting")):
        report = json.loads(run(command, "evaluate", name, "--task", task, "--example", "--save", name))
        check(report["overall"]["correct"] == 1 and not report["eligible_for_leaderboard"], task)
        check((project / "runs" / (name + ".json")).is_file(), "Run file outside caller's directory")
    args = ["--task", "asr", "--benchmark", "silence", "--revision", "v1", "--sample-rate", "24000"]
    run(command, "plan", *args, "--model", "offline")
    source = json.loads(run(command, "prepare", *args, "--example"))
    cached = json.loads(run(command, "evaluate", *args, "--model", "offline", "--offline"))
    check(cached["overall"]["correct"] == 1 and source["sha256"] == cached["dataset"]["sha256"],
          "Installed dataset import and playback disagree")
    run(command, "plan", "--benchmark", "speech-fc", "--model", "offline", success=False)
    run(command, "evaluate", "speech-fc", "--data", "unused", "--provider", "offline", success=False)
    run(command, "create", "benchmark", "../outside", success=False)
    for kind, name, folder in (("benchmark", "sample", "tasks/asr/benchmarks/sample"),
                               ("provider", "sample-provider", "configs/providers/sample-provider")):
        flags = ["--task", "asr"] if kind == "benchmark" else []
        run(command, "create", kind, name, *flags)
        run(command, "validate", kind, name, *flags)
        target = project / folder
        readme = target / "README.md"
        readme.write_text("preserve this file")
        run(command, "create", kind, name, *flags, success=False)
        check(readme.read_text() == "preserve this file", "Scaffold overwrote an existing file")
        run(python, "-m", "unittest", "discover", "-s", str(target / "tests"))
    model = project / "configs/models/sample-provider.yaml"
    model.parent.mkdir(parents=True)
    shutil.copyfile(project / "configs/providers/sample-provider/model.example.yaml", model)
    run(command, "validate", "model", "sample-provider")
    check("sample" in run(command, "list", "--task", "asr"), "New benchmark missing")
    env["PYTHONPATH"] = str(project / "configs/providers/sample-provider")
    model_args = ["--task", "text", "--benchmark", "greeting", "--model", "sample-provider"]
    run(command, "plan", *model_args)
    outcome = json.loads(run(command, "evaluate", *model_args, "--example"))
    check(outcome["overall"]["correct"] == 1, "External registered model")
    extra = ROOT / "examples" / "external"
    external = [command, "--plugin-root", str(extra)]
    run(*external, "validate", "model", "local-asr")
    checks = json.loads(run(*external, "plan", "--model", "hello-local", "--all-tasks"))
    check(checks["counts"]["compatible"] >= 1, "Single manifest model")
    test = ["evaluate", "--task", "asr", "--benchmark", "silence", "--model", "local-asr", "--example"]
    env["PYTHONPATH"] = str(extra)
    check(json.loads(run(*external, *test))["overall"]["correct"] == 1, "Standalone ASR plugin")
    env.pop("PYTHONPATH", None)
    batch = [python, "-m", "gigacompass.collection"]
    run(*batch, "fixture", "speech-fc", "generated")
    staged = json.loads(run(python, "-m", "gigacompass.staging", "speech-fc", "--revision", "demo",
                            "--source", "sample", "generated/manifest.jsonl", "generated"))
    check(staged["selected"] == 1 and staged["unique_media"] == 1, "Local staging")
    run(*batch, "run", "speech-fc", "--model", "qwen-audio-3.1-live", "--data",
        "data/speech-fc/demo/trial/manifest.jsonl", "--limit", "1", "--simulate", "--run", "responses")
    result = json.loads(run(*batch, "grade", "--data", "data/speech-fc/demo/trial/manifest.jsonl",
                            "--run", "responses", "--output", "graded.json"))
    check(result["coverage"]["valid"] == 1 and result["metrics"]["mean"] == 0, "Collection mismatch")
    run(*batch, "fixture", "audio-mc", "dialogue")
    run(*batch, "run", "audio-mc", "--model", "gpt-live-1", "--data",
        "dialogue/manifest.jsonl", "--limit", "1", "--simulate", "--run", "turns")
    observation = json.loads((project / "turns/observations.jsonl").read_text())
    check([t["history_size"] for t in observation["tracks"]] == [0, 1], "Dialogue history")
    name = "async-voice-bench"
    run(*batch, "fixture", name, name)
    run(*batch, "run", name, "--model", "qwen-audio-3.1-live", "--data",
        name + "/manifest.jsonl", "--limit", "1", "--simulate", "--run", name + "-run")
    first = json.loads((project / (name + "-run/observations.jsonl")).read_text())["tracks"][0]
    check(first["calls"] and "effects" in first, "Tool callback mismatch")
    for name, options in (("duplex-ledger", ["--model", "moss-live"]),
                          ("async-voice-bench", ["--model", "qwen-audio-3.1-live"])):
        if not (project / name).exists():
            run(*batch, "fixture", name, name)
        run(*batch, "run", name, *options, "--data", name + "/manifest.jsonl",
            "--limit", "1", "--rehearse", "--run", name + "-rehearsal")
        settings = json.loads((project / (name + "-rehearsal/settings.json")).read_text())
        check(settings["execution"] and settings["simulated"] and settings["rehearsal"], "Rehearsal transport")
    print("Verified installed dialogue scheduling and tool callbacks")
    private = str(project / "trial.json")
    package = str(project / "package.json")
    run(command, "trial", "voicebench", "--example", "--output", private)
    export = [python, "-m", "gigacompass.submissions"]
    digest = run(*export, "export", private, "--model", "offline", "--config",
                 str(ROOT / "configs/models/offline.yaml"), "--mode", "native", "--output", package)
    check(run(*export, "check", package) == digest, "Installed result package verification")
    first = run(*export, "import", package)
    check(first == run(*export, "import", package), "Repeated import")
    preview = project / "preview"
    run(python, "-m", "gigacompass.candidate", "--snapshot", str(ROOT / "results/s2s/snapshots/2027-01-01"),
        "--output", str(preview))
    check((preview / "index.html").is_file() and "90.45" in (preview / "index.html").read_text(encoding="utf-8"),
          "Installed score review")
    print("Verified installed trial, reduced export, idempotent import and snapshot preview")
    print("Verified ASR, text, templates, external model, local save, preflight and offline cache")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        verify(Path(tmp))
