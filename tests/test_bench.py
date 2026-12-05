"""Tests use a temporary copy of the repo with fixture results, never the committed gallery."""
import json, shutil, struct, subprocess, sys, tempfile, unittest, zlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BENCH = REPO / "scripts" / "bench.py"


def png(w, h):
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    raw = b"".join(b"\x00" + b"\xff\xff\xff" * w for _ in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


PNG = png(120, 80)  # big enough to count as a real picture in check
TINY = png(1, 1)


class Bench(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for f in ("PROMPT.md", "README.md", "tools.json", "RUBRIC.md", "LICENSE.md", "CONTRIBUTING.md"):
            shutil.copy(REPO / f, self.tmp / f)
        shutil.copytree(REPO / "prompts", self.tmp / "prompts")
        (self.tmp / "tools/d2").mkdir(parents=True)
        shutil.copy(REPO / "tools/d2/adapter.py", self.tmp / "tools/d2/adapter.py")
        (self.tmp / "tools/drawago").mkdir()
        shutil.copy(REPO / "tools/drawago/NOTES.md", self.tmp / "tools/drawago/NOTES.md")
        shutil.copy(REPO / "tools/OWNER-KEYS.md", self.tmp / "tools/OWNER-KEYS.md")
        (self.tmp / "fixture.png").write_bytes(PNG)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(BENCH), "--root", str(self.tmp), *args], capture_output=True, text=True)

    def runs(self, slug="d2"):
        return sorted(p for p in (self.tmp / "results" / slug).iterdir() if p.is_dir())

    def do_import(self):
        return self.run_cli("import", "d2", "--config", "native", "--edition", "e", "--workflow", "w",
                            "--provenance", "test data", "--export", str(self.tmp / "fixture.png"))

    def test_prompt_block_matches_and_drift_fails(self):
        self.assertEqual(self.run_cli("build").returncode, 0)
        self.assertIn((self.tmp / "PROMPT.md").read_text(), (self.tmp / "README.md").read_text())
        self.assertEqual(self.run_cli("check").returncode, 0)
        r = self.tmp / "README.md"
        r.write_text(r.read_text().replace("Draw a Kubernetes", "Draw a Kubernates", 1))
        self.assertEqual(self.run_cli("check").returncode, 1)

    def test_build_twice_identical_and_exports_indexed(self):
        self.assertEqual(self.do_import().returncode, 0, self.do_import().stderr)
        self.run_cli("build")
        files = ("README.md", "results/README.md", "results/d2/README.md")
        a = tuple((self.tmp / f).read_text() for f in files)
        self.run_cli("build")
        b = tuple((self.tmp / f).read_text() for f in files)
        self.assertEqual(a, b)
        self.assertIn("export.png", a[1])
        self.assertIn("<img", a[0])
        self.assertIn("<img", a[2])
        self.assertEqual(self.run_cli("check").returncode, 0, self.run_cli("check").stdout)

    def test_invalid_review_rejected(self):
        self.do_import()
        rid = self.runs()[0].name
        for bad in ("0", "6"):
            self.assertNotEqual(self.run_cli("review", "d2", rid, "--reviewer", "t", "--clarity", bad, "--clarity-why", "x").returncode, 0)
        self.assertNotEqual(self.run_cli("review", "d2", rid, "--reviewer", "t", "--clarity", "3").returncode, 0)  # no rationale
        self.assertEqual(self.run_cli("review", "d2", rid, "--reviewer", "t", "--clarity", "2", "--clarity-why", "ok").returncode, 0)
        rv = next((self.tmp / "results/d2" / rid / "reviews").iterdir())
        rv.write_text(json.dumps({"reviewer": "t", "scores": {"clarity": 9}, "rationale": {"clarity": "x"}}))
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 1)

    def test_repeat_preserves_earlier_artifacts(self):
        self.do_import()
        first = self.runs()[0]
        before = (first / "export.png").read_bytes()
        self.do_import()
        self.assertEqual(len(self.runs()), 2)
        self.assertEqual((first / "export.png").read_bytes(), before)
        # default run skips when a successful run exists
        r = self.run_cli("run", "d2", "--config", "native", "--source", str(self.tmp / "fixture.png"))
        self.assertIn("skip d2", r.stdout)
        self.assertEqual(len(self.runs()), 2)

    def test_missing_run_fields_flagged_unknown_allowed(self):
        self.do_import()
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 0)  # imported runs default every field to "unknown"
        f = self.runs()[0] / "run.json"
        d = json.loads(f.read_text())
        self.assertEqual(d["tool_version"], "unknown")
        for bad in ("", "   "):
            d["model"] = bad
            f.write_text(json.dumps(d))
            r = self.run_cli("check")
            self.assertEqual(r.returncode, 1)
            self.assertIn("model is missing or blank", r.stdout)
        del d["settings"], d["harness_version"]
        d["model"] = "unknown"
        f.write_text(json.dumps(d))
        out = self.run_cli("check").stdout
        self.assertIn("settings is missing", out)
        self.assertIn("harness_version is missing", out)

    def test_gallery_shows_fields_and_links_to_run_folder(self):
        self.run_cli("import", "d2", "--config", "native", "--edition", "e", "--workflow", "w", "--provenance", "p",
                     "--export", str(self.tmp / "fixture.png"), "--tool-version", "d2 v9", "--model", "m-1",
                     "--harness", "H", "--harness-version", "2.0", "--route", "R", "--settings", "S")
        self.run_cli("build")
        rid = self.runs()[0].name
        readme = (self.tmp / "README.md").read_text()
        self.assertIn('<a href="results/d2/README.md"><img src="results/d2/%s/export.png" width="280"' % rid, readme)
        self.assertIn("<br>native, H</td>", readme)  # config label names a harness that is not Kiro
        page = (self.tmp / "results/d2/README.md").read_text()
        self.assertIn('<a href="%s/"><img src="%s/export.png"' % (rid, rid), page)
        self.assertIn("[run.json](%s/run.json)" % rid, page)
        for v in ("| Tool version | d2 v9 |", "| Harness | H |", "| Harness version | 2.0 |", "| Model | m-1 |",
                  "| Route | R |", "| Settings | S |", "| Workflow | w |", "| Provenance | p |", "| Cost | unknown |"):
            self.assertIn(v, page)
        self.assertIn("(../../tools/d2/)", page)
        self.assertIn("| d2 v9 | H | 2.0 | m-1 | R | S |", (self.tmp / "results/README.md").read_text())

    def test_skill_needs_name_source_revision(self):
        self.run_cli("import", "d2", "--config", "agent+skill", "--skill", "s", "--skill-source", "https://x",
                     "--skill-revision", "abc", "--edition", "e", "--workflow", "w", "--provenance", "p",
                     "--export", str(self.tmp / "fixture.png"))
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 0)
        f = self.runs()[0] / "run.json"
        d = json.loads(f.read_text())
        del d["skill"]["source"]
        f.write_text(json.dumps(d))
        r = self.run_cli("check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("skill needs name, source and revision", r.stdout)

    def test_tracked_env_local_fails_check(self):
        self.run_cli("build")
        git = lambda *a: subprocess.run(["git", "-C", str(self.tmp), *a], capture_output=True, text=True)
        git("init", "-q")
        (self.tmp / ".env.local").write_text("DRAWAGO_API_KEY=\n")
        self.assertEqual(self.run_cli("check").returncode, 0)  # present but untracked is fine
        git("add", "-f", ".env.local")
        r = self.run_cli("check")
        self.assertEqual(r.returncode, 1)
        self.assertIn(".env.local is tracked by git", r.stdout)
        self.assertNotIn("DRAWAGO_API_KEY=", r.stdout)


    def test_tool_pages_generated_and_checked(self):
        self.do_import()
        self.do_import()  # second run of the same configuration: listed, not featured
        self.run_cli("build")
        page = self.tmp / "results/d2/README.md"
        rids = sorted(p.name for p in (self.tmp / "results/d2").iterdir() if p.is_dir())
        text = page.read_text()
        for rid in rids:
            self.assertIn("(%s/run.json)" % rid, text)
        self.assertEqual(text.count("<img"), 1)
        self.assertFalse((self.tmp / "results/drawago/README.md").exists())  # no run, no page
        self.assertIn("(tools/drawago/NOTES.md)", (self.tmp / "README.md").read_text())
        self.assertEqual(self.run_cli("check").returncode, 0)
        page.write_text(text.replace("(%s/run.json)" % rids[1], "(gone/run.json)"))
        out = self.run_cli("check").stdout
        self.assertIn("results/d2/README.md is out of date", out)
        self.assertIn("does not list run " + rids[1], out)
        self.assertIn("links to missing file gone/run.json", out)
        page.unlink()
        self.assertIn("results/d2/README.md is out of date or missing", self.run_cli("check").stdout)

    def test_fixture_in_gallery_fails_check(self):
        (self.tmp / "tiny.png").write_bytes(TINY)
        self.run_cli("import", "d2", "--config", "native", "--edition", "e", "--workflow", "w", "--provenance", "p",
                     "--export", str(self.tmp / "tiny.png"))
        self.run_cli("build")
        r = self.run_cli("check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("gallery shows a test fixture", r.stdout)
        shutil.rmtree(self.tmp / "results/d2")
        self.run_cli("import", "d2", "--config", "native", "--edition", "e", "--workflow", "w",
                     "--provenance", "unit test fixture", "--export", str(self.tmp / "fixture.png"))
        self.run_cli("build")
        self.assertIn("gallery shows a test fixture", self.run_cli("check").stdout)


if __name__ == "__main__":
    unittest.main()
