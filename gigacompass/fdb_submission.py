"""Settings and Pass@1 labels specific to the original FDB v3 package format."""
from . import batch_run, fdb_run
from .benchmarks import fdb_judge, fdb_tools
from .collection import require
from .datasets import encode, fingerprint
from .trials import runners


def public_metrics(metrics, origin):
    """Keep simulated Pass@1 out of the semantic score field."""
    result = dict(metrics, simulated_pass_at_1=None)
    if origin == "simulation":
        result["simulated_pass_at_1"] = result["semantic_pass_at_1"]
        result["semantic_pass_at_1"] = None
    return result


def judge_settings(profile):
    return dict(judge=profile["model"], judge_version=profile["version"], rubric_sha256=fingerprint(profile),
                judge_temperature=profile["temperature"], judge_max_tokens=profile["max_tokens"],
                scorer=fdb_judge.SCORER, tools=fdb_tools.VERSION, delegate=False)


def check_settings(data, rows, expected):
    settings = data["settings"]
    require(all(row["semantic"] for row in rows), "Incomplete FDB scoring")
    if data["protocol"] == batch_run.PROTOCOL:
        require(data["origin"] in ("simulation", "replay"), "Replay cannot claim live inference")
        expected.update(scorer=runners()[fdb_run.NAME].protocol(fdb_run.NAME))
    else:
        require(data["protocol"] == fdb_run.PROTOCOL and data["origin"] in ("simulation", "provider"),
                "Invalid FDB run protocol or origin")
        simulated = data["origin"] == "simulation"
        judge = settings["judge"]
        require(judge in (("offline-exact",) if simulated else fdb_judge.MODELS), "Invalid judge for origin")
        profile = fdb_judge.profile(judge, simulated)
        expected.update(judge_settings(profile))
        for row in rows:
            sem = row["semantic"]
            require(sem["judge"] == fingerprint(judge) and sem["version"] == fingerprint(profile["version"])
                    and sem["rubric"] == fingerprint(expected["rubric_sha256"]), "Inconsistent judgment metadata")


def verify_profile(config):
    judge = config["judge"]
    require(encode(judge) == encode(fdb_judge.profile(judge["model"], config["simulated"])),
            "Unexpected judge profile")
    require(config["tools"] == fdb_tools.VERSION, "Unexpected tool version")
    return judge_settings(judge)


def export_run(directory, registry, mode="native", adjustments=None):
    """Keep the original Python entry point available."""
    from .run_submission import export_run as export
    return export(directory, registry, mode, adjustments)
