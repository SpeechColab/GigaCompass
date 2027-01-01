"""Run storage, checkpoint bindings and scoped credentials shared by S2S tasks."""
from contextlib import contextmanager
import os

from . import runstore
from .benchmarks.speech_fc import lines
from .collection import require
from .datasets import fingerprint
from .manifests import read


def credential_keys(service, needs_openai):
    keys = {service["auth"]["api_key_env"]}
    if needs_openai:
        keys.add("OPENAI_API_KEY")
    if service["id"] in ("qwen-live", "qwen-realtime"):
        keys.add("BAILIAN_WORKSPACE_ID")
    return sorted(keys)


def credential_values(keys, env_file):
    """Resolve only the requested names. Previewing a file never changes the environment."""
    values = {key: os.environ[key].strip() for key in keys if key in os.environ}
    if env_file:
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            key, _, value = line.strip().partition("=")
            if key in keys:
                values.setdefault(key, value.strip())
    return {key: values.get(key, "") for key in keys}


def missing_keys(values):
    return [key for key, value in values.items() if value in ("", "****")]


@contextmanager
def credentials(service, env_file, needs_openai):
    values = credential_values(credential_keys(service, needs_openai), env_file)
    missing = missing_keys(values)
    require(not missing, "Missing " + ", ".join(missing))
    import aiohttp  # noqa: F401 - fail before opening any session
    added = {key: value for key, value in values.items() if key not in os.environ}
    try:
        os.environ.update(added)
        yield
    finally:
        for key in added:
            os.environ.pop(key, None)


def failure_category(exc):
    """Retain actionable service failures without persisting arbitrary error text."""
    from .qwen_live import LiveError

    if isinstance(exc, LiveError) and str(exc) in (
        "authentication", "rate_limited", "connection_error", "timeout", "service_error",
        "response_failed", "malformed_call", "malformed_event", "model_mismatch", "backend_mismatch", "reasoning_mismatch",
        "incomplete_response", "disconnected", "judge_parse_error", "judge_connection_error",
        "missing_audio", "empty_transcript", "episode_wait_timeout", "missing_pcm",
    ):
        return str(exc)
    return type(exc).__name__


def checkpoint(path, binding, compute):
    if path.exists():
        item = read(path)
        require(item["binding"] == binding and item["sha256"] == fingerprint(item["value"]),
                f"Checkpoint mismatch in {path.name}")
        return item["value"]
    if compute is None:
        return None
    value = compute()
    runstore.put(path, dict(binding=binding, value=value, sha256=fingerprint(value)))
    return value


def load_samples(folder):
    return list(lines(folder / "samples.jsonl"))


def check_resume(folder, config):
    saved = read(folder / "config.json")
    if saved.get("profile") != config.get("profile"):
        raise ValueError("Resume configuration or data changed: inference profile differs. Use a new run ID.")
    require(saved == config, "Resume configuration or data changed")
    require(read(folder / "run.json")["config_sha256"] == fingerprint(config), "Saved configuration changed")
    require(fingerprint(load_samples(folder)) == config["samples_sha256"], "Saved inputs changed")


def prepare(folder, config, selected, resume):
    if resume:
        check_resume(folder, config)
    else:
        folder.mkdir(mode=0o700, parents=True)
        runstore.put(folder / "run.json", dict(created=runstore.now(), config_sha256=fingerprint(config)))
        (folder / "audio").mkdir()
        (folder / "evidence").mkdir()
        runstore.put(folder / "config.json", config)
        runstore.jsonl(folder / "samples.jsonl", selected)
