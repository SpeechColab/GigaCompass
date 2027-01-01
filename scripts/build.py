"""Verify the selected S2S snapshot and build its public pages offline."""
import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from . import leaderboard, snapshot
else:
    import leaderboard, snapshot

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results/s2s"
LATEST = json.loads((RESULTS / "latest.json").read_text(encoding="utf-8"))
FROZEN = RESULTS / "snapshots" / LATEST["snapshot"]
TASK = ROOT / "tasks/s2s"


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def table(head, lines, left=1):
    def row(items):
        return "| " + " | ".join(str(x).replace("|", "\\|") for x in items) + " |"
    return "\n".join([row(head), row([":---"] * left + ["---:"] * (len(head) - left)),
                      *(row(items) for items in lines)]) + "\n"


def input_example(slug):
    # The flat SpeechFC replay fixture predates the six-field runner.
    folder = ROOT / "examples" / slug
    if slug == "speech-fc":
        folder /= "standard"
    return folder / "manifest.jsonl"


def domain(url):
    host = url.split("/")[2]
    return {"github.com": "GitHub", "huggingface.co": "Hugging Face", "drive.google.com": "Drive"}.get(host, host)


def catalog_page():
    published = {}
    for g, _, _ in snapshot.scoring(FROZEN):
        link = f'[{g["name"]}](../../results/s2s/snapshots/{FROZEN.name}/benchmarks/{g["id"]}.md)'
        published.setdefault(g["benchmark_id"], []).append(link)
    catalog = []
    for entry in read(TASK / "benchmarks.json"):
        slug = entry["id"]
        sources = " · ".join(f"[{domain(u)}]({u})" for u in entry["sources"])
        report = " · ".join(published.pop(slug, [])) or "—"
        manifest = input_example(slug)
        count = len(manifest.read_text(encoding="utf-8").splitlines())
        require(count > 0, f"Empty example for {slug}")
        example = (f"[JSONL ({count})](../../{manifest.relative_to(ROOT).as_posix()}) · "
                   f"[EN](benchmarks/{slug}/README.md#standard-input) · "
                   f"[中文](benchmarks/{slug}/README_zh-CN.md#standard-input)")
        output = (f"[Cases](../../examples/{slug}/output/README.md) · "
                  f"[汇总](../../examples/{slug}/output/README.md#zh-cn) · "
                  f"[Package](../../examples/{slug}/output/package.json)")
        catalog.append([entry["name"], entry["description"], example, output, entry["mode"],
                        entry["size"], entry["access"], sources, report])
    require(not published, "Missing benchmark definition")
    catalog_text = f"""# S2S benchmark catalog

[Project](../../README.md) · [Current Results](../../results/s2s/README.md) · [Current scoring rules](../../results/s2s/snapshots/{FROZEN.name}/README.md#how-the-scores-were-calculated) · [Methodology](../../docs/methodology.md)

**Simulated output** links to case records, aggregation and a reduced package for offline checks. These examples never count towards results.
**Input example** links to the six-field manifest and the corresponding English and Chinese instructions.
The number in parentheses counts synthetic cases. Use [`gigacompass template`](../../docs/s2s-runner.md) to generate the matching audio locally.

The last column links to the [current release](../../results/s2s/README.md) for {FROZEN.name}.
VoiceBench supplies three scored groups. Each other benchmark supplies one.
Inventory counts can differ from valid examples in a run.

[Provider contract](../../docs/providers.md) · [How to contribute](../../CONTRIBUTING.md) · [Release checklist](../../docs/release.md)

"""
    headers = ["Benchmark", "What it tests", "Input example", "Simulated output", "Input / task",
               "Scope", "Access", "Upstream", "Current results"]
    catalog_text += table(headers, catalog, len(headers))
    catalog_text += """
## Interpreting the catalog

- **Public** identifies an upstream release. Consult the publisher for use and redistribution terms. Data and model weights are not bundled.
- **Audio adaptation** identifies audio rendered from another source format. Upstream material may differ from the inputs used here.
- **Mixed access** includes a restricted subset.
- **Public upstream** links to a task family. Verify the specific protocol and trial count before comparing Tau2Bench or τ-Voice results.

Use `gigacompass inspect fdb-v3 --model gpt-live-1` to see current one-command support and service requirements. The [catalog](benchmarks.json) describes the benchmarks. Empty historical protocol fields do not indicate whether the current runner is available. See [published results](../../results/s2s/README.md) for versioned metrics and scoring rules.
"""
    return catalog_text


def release_index():
    """The frozen assets are inputs. Never rewrite a release to update navigation."""
    version = LATEST["snapshot"]
    require(FROZEN.resolve().parent == (RESULTS / "snapshots").resolve(), "Invalid release path")
    manifest = (FROZEN / "SHA256SUMS").read_bytes()
    require(hashlib.sha256(manifest).hexdigest() == LATEST["manifest_sha256"], "Release lock changed")
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        require(hashlib.sha256((FROZEN / name).read_bytes()).hexdigest() == digest, name)
    meta = read(FROZEN / "release.json")
    require(version == meta["snapshot"], "Release version mismatch")
    weights = " · ".join(f'{c["name"]} **{c["weight"]:.0%}**' for c in meta["capabilities"])
    path = f"snapshots/{version}"
    return f"""# Speech-to-speech results

## Current release · [{version}]({path}/README.md)

{len(meta["models"])} model profiles · {len(meta["capabilities"])} capabilities · {meta["scores_available"]["benchmark_groups"] // len(meta["models"])} scored groups

**Overall weights**　{weights}

[Overall ranking]({path}/overall.csv) · [Benchmark scores]({path}/benchmarks.csv) · [Raw metrics]({path}/metrics.csv) · [Offline leaderboard]({path}/index.html)

## Find settings for a score

Open any group below and select **View config** or click a metric value. Use **Page** or **JSON** in the matrix to open configuration details relative to the snapshot directory.
For example, [qwen-audio-3.1-live on AlpacaEval]({path}/configurations/voicebench/qwen-audio-3.1-live.md#alpacaeval-full) shows which answers were scored and how the judge rated them.
The [configuration matrix]({path}/configuration-matrix.csv) has 33 columns. Filter by **Group** and **Runner ID**. Sample coverage uses scored / planned samples within the ranked population. Diagnostic subsets are separate and may overlap. Check the comparison notes before comparing scores across models.

[Configuration matrix]({path}/configuration-matrix.csv) · [Scoring inputs]({path}/selections.json) · [Configuration guide](records/README.md)

## Results by group

[Scoring rules]({path}/scoring.json) · [Benchmark catalog](../../tasks/s2s/README.md)

{snapshot.links(FROZEN, table)}
[Scoring protocols and comparison limits]({path}/protocols/README.md) · Complete core inputs allow score reconstruction. Sample coverage and independent reproduction are separate questions.

[Release pointer](latest.json) · [Project](../../README.md)
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check generated files without writing")
    args = parser.parse_args()
    dashboard = leaderboard.render(FROZEN, ROOT / "web")
    require(dashboard.encode() == (FROZEN / "index.html").read_bytes(),
            "Offline leaderboard is stale. Preview with python3 scripts/leaderboard.py before sealing the snapshot.")
    outputs = [
        (TASK / "README.md", catalog_page()),
        *snapshot.pages(FROZEN, table),
        (RESULTS / "README.md", release_index()),
        (ROOT / "index.html", dashboard),
        (ROOT / "site/index.html", dashboard),
    ]
    for path, body in outputs:
        if args.check:
            require(path.read_bytes() == body.encode(), f"Stale file {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.is_file() or path.read_bytes() != body.encode():
                path.write_bytes(body.encode())
    print("Verified" if args.check else "Built", len(outputs), "files for", FROZEN.name, "including the frozen dashboard")


if __name__ == "__main__":
    main()
