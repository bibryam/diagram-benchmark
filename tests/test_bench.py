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


if __name__ == "__main__":
    unittest.main()
