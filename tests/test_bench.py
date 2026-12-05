"""Tests use a temporary copy of the repo with fixture results, never the committed gallery."""
import json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BENCH = REPO / "scripts" / "bench.py"
PNG = bytes.fromhex("89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082")


class Bench(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for f in ("PROMPT.md", "README.md", "tools.json", "RUBRIC.md", "LICENSE.md"):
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

    def do_import(self):
        return self.run_cli("import", "d2", "--config", "native", "--edition", "fixture", "--workflow", "fixture",
                            "--provenance", "test fixture", "--export", str(self.tmp / "fixture.png"))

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
        a = ((self.tmp / "README.md").read_text(), (self.tmp / "results/README.md").read_text())
        self.run_cli("build")
        b = ((self.tmp / "README.md").read_text(), (self.tmp / "results/README.md").read_text())
        self.assertEqual(a, b)
        self.assertIn("export.png", a[1])
        self.assertIn("<img", a[0])
        self.assertEqual(self.run_cli("check").returncode, 0, self.run_cli("check").stdout)

    def test_invalid_review_rejected(self):
        self.do_import()
        rid = next((self.tmp / "results/d2").iterdir()).name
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
        first = next((self.tmp / "results/d2").iterdir())
        before = (first / "export.png").read_bytes()
        self.do_import()
        self.assertEqual(len(list((self.tmp / "results/d2").iterdir())), 2)
        self.assertEqual((first / "export.png").read_bytes(), before)
        # default run skips when a successful run exists
        r = self.run_cli("run", "d2", "--config", "native", "--source", str(self.tmp / "fixture.png"))
        self.assertIn("skip d2", r.stdout)
        self.assertEqual(len(list((self.tmp / "results/d2").iterdir())), 2)

    def test_missing_run_fields_flagged_unknown_allowed(self):
        self.do_import()
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 0)  # imported runs default every field to "unknown"
        f = next((self.tmp / "results/d2").iterdir()) / "run.json"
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
        rid = next((self.tmp / "results/d2").iterdir()).name
        readme = (self.tmp / "README.md").read_text()
        self.assertIn('<a href="results/d2/%s/"><img src="results/d2/%s/export.png" width="700"' % (rid, rid), readme)
        for v in ("Tool version: d2 v9", "Harness: H", "Harness version: 2.0", "Model: m-1", "Route: R", "Settings: S"):
            self.assertIn(v, readme)
        self.assertIn("| d2 v9 | H | 2.0 | m-1 | R | S |", (self.tmp / "results/README.md").read_text())

    def test_skill_needs_name_source_revision(self):
        self.run_cli("import", "d2", "--config", "agent+skill", "--skill", "s", "--skill-source", "https://x",
                     "--skill-revision", "abc", "--edition", "e", "--workflow", "w", "--provenance", "p",
                     "--export", str(self.tmp / "fixture.png"))
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 0)
        f = next((self.tmp / "results/d2").iterdir()) / "run.json"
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


if __name__ == "__main__":
    unittest.main()
