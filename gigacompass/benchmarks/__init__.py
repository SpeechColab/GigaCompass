"""Built-in evaluators and explicitly trusted benchmark-local implementations."""
from runpy import run_path

from . import exact_text, speech_fc


def run_benchmark(spec, data, *, runner_path=None, **options):
    runner = spec.get("runner")
    if runner == "local":
        if not runner_path:
            raise ValueError("A trusted runner path is required")
        evaluate = run_path(str(runner_path)).get("evaluate")
        if not callable(evaluate):
            raise ValueError("runner.py must define evaluate(spec, data, **options)")
        report = evaluate(spec, data, **options)
        if not isinstance(report, dict) or not isinstance(report.get("overall"), dict):
            raise ValueError("Local runner must return a report with an overall summary")
        for key in ("errors", "missing"):
            value = report["overall"].get(key)
            if type(value) is not int or value < 0:
                raise ValueError(f"Expected a nonnegative count for overall.{key}")
        report.setdefault("cases", [])
        report.update(task=spec["task"], benchmark=spec["id"], protocol=spec["protocol"],
                      eligible_for_leaderboard=False)
        return report
    if runner == "fdb-v3-probe":
        from . import fdb_probe
        return fdb_probe.evaluate(data, **options)
    if runner == "speech-fc":
        return speech_fc.evaluate(data, **options)
    if runner == "exact-text":
        return exact_text.evaluate(spec, data, **options)
    raise ValueError(f"{spec['id']} is catalog-only. No evaluation runner has been registered.")
