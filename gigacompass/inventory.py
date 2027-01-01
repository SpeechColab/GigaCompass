"""Check single-turn input coverage without opening a service or reading any credentials."""
import argparse
from collections import Counter
from pathlib import Path

from .benchmarks import speech_fc
from .benchmarks.measurements import QA, VOICE, subset, validate
from .datasets import encode, fingerprint

VOICE_COUNTS = dict(alpacaeval_full=636, commoneval=200, mmsu=3074, openbookqa=455,
                    **{"sd-qa": 553}, ifeval=345, advbench=520)
COUNTS = {"speech-fc": speech_fc.INVENTORY, "voicebench": VOICE_COUNTS}


def audit(name, rows):
    counts, sizes = Counter(), Counter()
    ids = set()
    digests = []
    parallel = repeated = 0
    for row in rows:
        if name == "speech-fc":
            case = speech_fc.read_case(row)
            uid, group = case.uid, case.category
            if group not in speech_fc.INVENTORY:
                raise ValueError("Unexpected SpeechFC subset")
            sizes[len(case.expected)] += 1
            parallel += int(len(case.expected) > 1)
            repeated += int(len({fn for fn, _ in case.expected}) < len(case.expected))
        else:
            validate(name, row)
            uid = row["id"]
            group = subset(row) or row.get("groups", {}).get("category", "all")
        if not isinstance(uid, str) or not uid.strip() or uid in ids:
            raise ValueError("Missing or repeated sample ID")
        ids.add(uid)
        counts[group] += 1
        digests.append(fingerprint(row))
    if not ids:
        raise ValueError("Empty inventory")
    reference = COUNTS.get(name)
    report = dict(benchmark=name, rows=len(ids), groups=dict(counts), selection_sha256=fingerprint(digests),
                  reference=reference, matches_counts=counts == reference if reference else None,
                  media_verified=False)
    if name == "speech-fc":
        report.update(expected_calls={str(k): v for k, v in sizes.items()},
                      multi_call_rows=parallel, repeated_tool_rows=repeated)
    elif name == "voicebench":
        report.update(qa5=list(VOICE), missing_qa5=sorted(set(VOICE) - counts.keys()),
                      separate=["ifeval", "advbench"])
    return report


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("benchmark", choices=(*QA, "speech-fc"))
    cli.add_argument("--data", type=Path, required=True)
    cli.add_argument("--reference-counts", action="store_true")
    args = cli.parse_args()
    if args.reference_counts and args.benchmark not in COUNTS:
        cli.error("Reference counts are pinned for SpeechFC and VoiceBench")
    try:
        result = audit(args.benchmark, speech_fc.lines(args.data))
    except (ValueError, TypeError, KeyError, OSError, IndexError) as exc:
        cli.error(str(exc))
    print(encode(result))
    return int(args.reference_counts and not result["matches_counts"])


if __name__ == "__main__":
    raise SystemExit(main())
