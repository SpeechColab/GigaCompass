"""Check public data, links and offline aggregate examples."""
from contextlib import redirect_stdout
from io import StringIO
import shutil
import subprocess
from tempfile import TemporaryDirectory
import re
import unittest
from collections import Counter
from pathlib import Path

from scripts import build, review, snapshot


def documents(root):
    """Only published documentation. Source archives may have no Git metadata."""
    if (root / ".git").exists() and shutil.which("git"):
        paths = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=root)
        for name in paths.decode("utf-8").split("\0"):
            if name and (root / name).is_file():
                yield root / name
        # Include a freshly generated snapshot before staging it for release.
        new_pages = subprocess.check_output(
            ["git", "ls-files", "-z", "--others", "--exclude-standard", "--", "results/s2s/snapshots/*.md"], cwd=root)
        for name in new_pages.decode("utf-8").split("\0"):
            if name:
                yield root / name
        return
    yield from root.glob("*.md")
    for folder in ("configs", "docs", "examples", "gigacompass", "results", "tasks"):
        yield from (root / folder).rglob("*.md")


class Snapshot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = snapshot.rows(build.FROZEN, "metrics.csv")
        cls.meta = build.read(build.FROZEN / "release.json")
        cls.groups = list(snapshot.scoring(build.FROZEN))
        cls.index = build.read(build.FROZEN / "selections.json")

    def test_scope(self):
        self.assertEqual(self.meta["snapshot"], build.FROZEN.name)
        self.assertEqual(len(self.rows), 203)
        self.assertEqual(len(self.meta["models"]), 10)
        self.assertEqual(len(self.groups), 22)
        self.assertEqual(sum(bool(r[m]) for r in self.rows for m in self.meta["models"]), 2026)

    def test_catalog_matches_release(self):
        definitions = build.read(build.TASK / "benchmarks.json")
        self.assertEqual({b["id"] for b in definitions}, set(self.index["records"]))
        self.assertEqual({g["benchmark_id"] for g, _, _ in self.groups}, set(self.index["records"]))
        self.assertEqual({f.stem for f in (build.FROZEN / "benchmarks").glob("*.md")},
                         {g["id"] for g, _, _ in self.groups})

    def test_contract_rows(self):
        ids = build.read(build.TASK / "legacy-ids.json")
        self.assertEqual(ids["snapshot"], build.FROZEN.name)
        self.assertEqual(ids["models"], self.index["models"])
        for g, _, rows in self.groups:
            for i in rows:
                self.assertTrue(ids["rows"][str(i)].startswith("s2s." + g["benchmark_id"] + "."))

    def test_cross_capability_views(self):
        counts = Counter(g["capability"] for g, _, _ in self.groups)
        self.assertEqual(counts, {c["name"]: c["benchmark_groups"] for c in self.meta["capabilities"]})
        self.assertEqual({g["id"] for g, _, _ in self.groups if g["benchmark_id"] == "voicebench"},
                         {"voicebench", "voicebench-ifeval", "voicebench-advbench"})

    def test_qa_aggregates(self):
        out = StringIO()
        with redirect_stdout(out):
            review.review("voicebench")
        lines = out.getvalue().splitlines()
        self.assertEqual(len(lines), 10)
        self.assertIn("qwen-audio-3.1-live 87.70", lines)
        self.assertFalse(any("incomplete" in line for line in lines))
        self.assertIn("gpt-live-1 (astra, medium) 88.91", lines)
        self.assertIn("doubao-seed-realtime-1.0 (1.3.0.0) 88.23", lines)

    def test_coverage_and_missingness(self):
        core = [r for r in self.rows if r["Role"] == "Main Value"]
        self.assertEqual(len(core), 41)
        for model in self.meta["models"]:
            self.assertTrue(all(r[model] for r in core))
        self.assertTrue(any(not r[m] for r in self.rows for m in self.meta["models"]))

    def test_speechfc(self):
        out = StringIO()
        with redirect_stdout(out):
            review.review("speech-fc")
        self.assertEqual(out.getvalue().strip(), "gpt-live-1 (sol, low) 62.54%")

    def test_duplex(self):
        result, = [r for r in self.index["results"]
                   if r["group_id"] == "fdb-v1" and r["model_id"] == "gpt-realtime-2"]
        self.assertEqual(snapshot.display(result["score"]), "90.45")
        self.assertEqual(len({c["config_id"] for c in result["components"]}), 1)

    def test_display_rows_and_scoring(self):
        inputs = [i for g, _, _ in self.groups for i in g["inputs"]]
        self.assertEqual(sorted(inputs), [i for i, row in enumerate(self.rows, 1)
                                          if row["Role"] == "Main Value"])

    def test_generated_views(self):
        self.assertEqual((build.RESULTS / "README.md").read_text(encoding="utf-8"), build.release_index())
        dashboard = (build.FROZEN / "index.html").read_bytes()
        for path in ("index.html", "site/index.html"):
            self.assertEqual((build.ROOT / path).read_bytes(), dashboard, path)

    def test_online_leaderboard_links(self):
        for name in ("README.md", "README_zh-CN.md"):
            text = (build.ROOT / name).read_text(encoding="utf-8")
            header = text.split("</div>", 1)[0]
            self.assertIn("](https://speechcolab.github.io/GigaCompass/)", header, name)
            self.assertIn("](site/index.html)", text, name)

    def test_install_links(self):
        for name in ("README.md", "README_zh-CN.md"):
            text = (build.ROOT / name).read_text(encoding="utf-8")
            self.assertIn('<a name="catalog"></a>', text, name)
            self.assertIn(f"](results/s2s/snapshots/{build.FROZEN.name}/README.md)", text, name)

    def test_document_scope(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("docs", "runs", "data", ".venv", "build"):
                (root / folder).mkdir()
                (root / folder / "test.md").write_text("[missing](absent)")
            published = root / "docs/test.md"
            self.assertEqual(list(documents(root)), [published])
            if shutil.which("git"):
                subprocess.run(["git", "init", "-q"], cwd=root, check=True)
                subprocess.run(["git", "add", "-f", "docs/test.md"], cwd=root, check=True)
                (root / "docs/local.md").write_text("[missing](private)")
                self.assertEqual(list(documents(root)), [published])

    def test_repository_links(self):
        for path in documents(build.ROOT):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if link.startswith("https://"):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(build.ROOT) and target.exists(), str(target))
