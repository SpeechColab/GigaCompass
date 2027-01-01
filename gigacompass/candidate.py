"""Create a local review directory. No network, mutation of an archive or publishing."""
import argparse
import csv
from html import escape
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .datasets import fingerprint
from .manifests import read
from .release import SNAPSHOT, archive, changes, check, checksum, reviewed, template

STYLE = """
*{box-sizing:border-box} body{font:16px/1.55 system-ui;margin:2rem auto;padding:0 3%;max-width:1480px;
background:#f4f7f8;color:#16364a} small{color:#335970}h1,h2{line-height:1.15}
input{position:absolute;opacity:0}label{display:inline-block;cursor:pointer;padding:.7em 1em;
border-bottom:3px solid transparent}input:focus-visible+label{outline:3px solid #df8300}
input:checked+label{border-color:#087767;color:#087767;font-weight:bold}
section{display:none}#standard:checked~.standard,#all:checked~.all,#history:checked~.history{display:block}
div{overflow:auto;background:white;border-radius:.45em;border:1px solid #dae4ea}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:.92rem}
th,td{padding:.7em .9em;text-align:right;border-bottom:1px solid #dae4ea}
th:first-child,td:first-child{text-align:left;min-width:13em}
th{background:#e5eff2}td:nth-child(2){color:#076857;font-weight:bold}tr:hover{background:#edf8f4}
details{background:white;border-bottom:1px solid #dee7eb;padding:.7em 1em}
summary{cursor:pointer}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.86em}
a{color:#076857}@media print{section{display:block}input,label{display:none}}
"""


def pretty(value):
    return json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False)


def score(x):
    return "—" if x is None else f"{x:.2f}"


def write_table(path, rows, fields):
    with path.open("x", encoding="utf-8-sig", newline="") as f:
        out = csv.DictWriter(f, fieldnames=fields)
        out.writeheader()
        for row in rows:
            out.writerow({k: pretty(row[k]) if isinstance(row[k], (dict, list)) else row[k] for k in fields})


def summary(folder, name, data, weights):
    fields = ["Model", "Overall", "Overall rank", *weights, *(k + " rank" for k in weights)]
    write_table(folder / (name + ".csv"), data, fields)
    rows = []
    for row in data:
        cells = [escape(row["Model"])]
        for key in ["Overall", *weights]:
            rank = row[key + " rank"]
            cells.append(score(row[key]) + (" <small>#" + str(rank) + "</small>" if rank else ""))
        rows.append("<tr>" + "".join("<td>" + v + "</td>" for v in cells) + "</tr>")
    header = "".join("<th>" + escape(v) + "</th>" for v in ["Model", "Overall", *weights])
    return (f'<p><a href="{name}.csv">Download CSV</a></p><div><table><thead><tr>{header}'
            f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')


def cards(records, standard=False):
    out = []
    for row in records:
        value = row["ranked" if standard else "observed"]
        tags = " ".join("[" + f + "]" for f in row["flags"])
        heading = f'{row["group"]} · {row["model"]}　{score(value)} {tags}'
        out.append(f'<details><summary>{escape(heading)}</summary><p>{escape(row["reason"])}</p>'
                   f'<pre>{escape(pretty(row))}</pre></details>')
    return "".join(out)


def export(folder, history, policy, records):
    candidate = reviewed(policy, records)
    diff = changes(history, policy)
    check(not folder.exists(), "Use a new output directory")
    folder.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=folder.parent) as tmp:
        staging = Path(tmp) / "review"
        staging.mkdir()
        outputs = {"historical": history, "candidate": candidate, "policy": policy, "changes": diff}
        for key, value in outputs.items():
            (staging / (key + ".json")).write_text(pretty(value) + "\n", encoding="utf-8")
        timeline = summary(staging, "historical", history["overall"], history["weights"])
        current = summary(staging, "standard", candidate["overall"], policy["weights"])
        mapping = {(d["model"], d["group"]): d for d in candidate["details"] if d["ranked"] is not None}
        by_key = {}
        for record in candidate["details"]:
            key = record["model"], record["group"]
            by_key.setdefault(key, []).append(record["reason"])
        standard = []
        for group in policy["groups"]:
            for model in policy["models"]:
                key = model, group
                standard.append(mapping.get(key, dict(model=model, group=group, ranked=None, flags=[],
                                                      reason=". ".join(by_key.get(key, ["No reviewed primary."])))))
        gaps = history["gaps"]
        write_table(staging / "missing-inputs.csv", gaps,
                    ["model", "group", "capability", "metric", "subset", "row", "status"])
        pending = sum(g["status"] == "pending_score" for g in gaps)
        gap_note = (f'{len(gaps)} missing core inputs. {pending} pending scores, '
                    f'{len(gaps) - pending} with unconfirmed reasons. No imputation.')
        if not gaps:
            gap_note = "0 missing core inputs. Sample coverage varies by group and profile."
        write_table(staging / "details.csv", history["details"], list(history["details"][0]))
        write_table(staging / "eligibility.csv", standard, ["model", "group", "ranked", "flags", "reason"])
        ranked = sum(r["Overall"] is not None for r in candidate["overall"])
        title = f'GigaCompass · {history["version"]}'
        note = f'{ranked} complete candidate scores. {len(mapping)} eligible groups. {len(diff)} policy changes.'
        disclosure = ("No new scores have been released. Missing required inputs leave the parent score empty. "
                      "The historical order follows the frozen policy.")
        markup = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline'">
<title>{escape(title)}</title><style>{STYLE}</style><body>
<h1>{escape(title)}</h1>
<input id="history" type="radio" name="view" checked><label for="history">Published scores</label>
<input id="all" type="radio" name="view"><label for="all">Score details</label>
<input id="standard" type="radio" name="view"><label for="standard">Candidate review</label>
<section class="standard"><h2>Eligible results · {escape(policy["version"])}</h2>
<p>{escape(policy["mode"])} · {escape(policy["comparison"])}</p>
<p>{escape(note)} {disclosure}</p>{current}
<p><a href="eligibility.csv">Eligibility and gaps</a> · <a href="changes.json">Policy changes</a></p>
{cards(standard, True)}</section>
<section class="all"><h2>Reviewed observations</h2>
{cards(candidate["details"]) or '<p>No additional reviewed observations.</p>'}
<h2>Archived observations</h2><p>Expand an entry to inspect source rows, directions and coverage.</p>
<p><a href="details.csv">Archive details</a></p>{cards(history["details"])}</section>
<section class="history"><h2>As published · {history["frozen_at"]}</h2>{timeline}
<p>Scores and ranks recalculated from the published metrics match this release.
This check does not rerun any model.</p><p>{escape(gap_note)}</p>
<p><a href="missing-inputs.csv">Missing inputs and source rows</a> ·
<a href="historical.json">Full historical record</a></p></section></body></html>"""
        (staging / "index.html").write_text(markup, encoding="utf-8")
        lines = [f"# {title}", "", "Scores and ranks match the published metrics.", "",
                 gap_note, "", "[Missing core inputs](missing-inputs.csv)", "",
                 "[Review views](index.html) · [Eligibility](eligibility.csv) · [Changes](changes.json)", ""]
        for header, data in (("Published scores", history), ("Candidate review", candidate)):
            lines.extend([f"## {header}", ""])
            if data is candidate:
                lines.extend([note, "", disclosure, "", f"Policy digest `{candidate['policy_sha256']}`", ""])
                if not mapping:
                    continue
            lines.extend(["| Model | Overall | Rank |", "| --- | ---: | ---: |"])
            lines.extend(f"| {r['Model']} | {score(r['Overall'])} | {r['Overall rank'] or '—'} |"
                         for r in data["overall"])
            lines.append("")
        (staging / "README.md").write_text("\n".join(lines), encoding="utf-8")
        sums = "".join(checksum(p) + "  " + p.name + "\n" for p in sorted(staging.iterdir()))
        (staging / "SHA256SUMS").write_text(sums, encoding="utf-8")
        staging.rename(folder)
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=SNAPSHOT)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--policy", type=Path)
    parser.add_argument("--review", type=Path)
    parser.add_argument("--approved-digest")
    args = parser.parse_args()
    try:
        history = archive(args.snapshot)
        policy, records = template(history), []
        if args.policy or args.review or args.approved_digest:
            check(args.policy and args.review, "Supply a policy and review file")
            policy, review = read(args.policy), read(args.review)
            check(set(review) == {"records"} and isinstance(review["records"], list))
            records = review["records"]
            pin = fingerprint({"policy": policy, "records": records})
            check(args.approved_digest == pin, "Expected independent review of digest " + pin)
        dest = args.output.resolve()
        check(not any(dest.is_relative_to(p.resolve()) for p in [args.snapshot, Path("results"), Path("site")]),
              "Use a separate review directory")
        result = export(dest, history, policy, records)
        print(result["policy_sha256"])
    except (KeyError, ValueError, OSError, TypeError, AttributeError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
