"""Versioned results must agree with the frozen files, including cross-task links."""
import json
import re
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile

from scripts import build, snapshot


class ResultPages(unittest.TestCase):
    def test_benchmark_guides_link_to_the_selected_record_version(self):
        index = snapshot.read(build.FROZEN / "selections.json")
        for bid, ref in index["records"].items():
            for guide in (build.TASK / "benchmarks" / bid).glob("README*.md"):
                with self.subTest(guide=guide):
                    refs = re.findall(r"records/(" + re.escape(bid) + r"/v\d+\.json)", guide.read_text(encoding="utf-8"))
                    if refs:
                        self.assertIn(ref["file"], refs)

    def test_versioned_catalog(self):
        self.assertEqual(build.FROZEN.name, "2027-01-01")
        self.assertEqual({p.name for p in build.FROZEN.parent.iterdir()}, {build.FROZEN.name})
        self.assertEqual({p.name for p in (build.ROOT / "site").glob("*.html")}, {"index.html"})
        self.assertEqual(sorted(p.name for p in build.RESULTS.glob("*.md")), ["README.md"])
        self.assertFalse(list(build.RESULTS.glob("*.csv")))
        catalog = (build.TASK / "README.md").read_text(encoding="utf-8")
        self.assertEqual(catalog, build.catalog_page())
        index = build.release_index()
        pages = [(p, s) for p, s in snapshot.pages(build.FROZEN, build.table) if p.parent.name == "benchmarks"]
        self.assertEqual(len(pages), 22)
        for path, content in pages:
            self.assertIn(path.name + ")", catalog)
            self.assertIn(path.name + ")", index)
            self.assertEqual(path.read_text(encoding="utf-8"), content)
        self.assertEqual({p.stem for p, _ in pages if p.stem.startswith("voicebench")},
                         {"voicebench", "voicebench-ifeval", "voicebench-advbench"})

    def test_catalog_descriptions(self):
        catalog = (build.TASK / "README.md").read_text(encoding="utf-8")
        self.assertIn("| Benchmark | What it tests |", catalog)
        for entry in build.read(build.TASK / "benchmarks.json"):
            with self.subTest(benchmark=entry["id"]):
                description = entry["description"].strip()
                self.assertTrue(description)
                self.assertIn(f"| {entry['name']} | {description} |", catalog)

    def test_wrong_metric_rejected(self):
        with TemporaryDirectory() as tmp:
            directory = Path(tmp) / build.FROZEN.name
            directory.mkdir()
            for name in ("release.json", "metrics.csv", "benchmarks.csv"):
                copyfile(build.FROZEN / name, directory / name)
            spec = snapshot.read(build.FROZEN / "scoring.json")
            spec["groups"][0]["inputs"] = [2]
            (directory / "scoring.json").write_text(json.dumps(spec), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Changed scoring inputs"):
                list(snapshot.scoring(directory))
