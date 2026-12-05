"""Ilograph adapter: opens a host-written Ilograph YAML in Ilograph Desktop and calls the app's own
File > "Export to Image..." (PNG). Ilograph has no MCP or CLI renderer for Desktop.

Needs tools/ilograph/bin/Ilograph Desktop.app (copied from the vendor DMG) and
`npm install` in tools/ilograph (playwright-core drives the Electron app). See NOTES.md.
MIT licensed.
"""
import shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE / "bin" / "Ilograph Desktop.app"


def version():
    plist = APP / "Contents" / "Info.plist"
    out = subprocess.run(["/usr/bin/defaults", "read", str(plist), "CFBundleShortVersionString"],
                         capture_output=True, text=True)
    return "Ilograph Desktop " + (out.stdout.strip() or "unknown")


def export(run_dir):
    run_dir = Path(run_dir)
    png = run_dir / "export.png"
    png.unlink(missing_ok=True)
    out = subprocess.run(["node", str(HERE / "drive.mjs"), str(run_dir / "source.ilograph"), str(run_dir)],
                         capture_output=True, text=True, timeout=180)
    if not png.exists():
        return {"export": "failed", "detail": (out.stdout + out.stderr)[-400:], "artifacts": {}}
    return {"export": "success", "detail": "", "artifacts": {"export": ["export.png"], "preview": "export.png"}}


def generate(run_dir, source):
    run_dir = Path(run_dir)
    shutil.copyfile(source, run_dir / "source.ilograph")
    res = export(run_dir)
    res["artifacts"]["source"] = "source.ilograph"
    return {"generation": "success", "export": res["export"], "detail": res["detail"],
            "artifacts": res["artifacts"], "workflow": "agent via desktop app automation",
            "tool_version": version() + " (macOS arm64 DMG, 14-day trial, no registration)",
            "integration_route": "Host agent writes Ilograph YAML; Ilograph Desktop opens it and its own "
                                 "File > Export to Image... writes PNG (driven by Playwright Electron).",
            "settings": "Default view; first perspective; app window 1600x1000 default; --no-sandbox",
            "reproduction": "See tools/ilograph/NOTES.md. python3 scripts/bench.py run ilograph --source <file.ilograph>",
            "provenance": "Rendered and exported by Ilograph Desktop; YAML written by the host agent.",
            "reuse_terms": "unknown (Ilograph Desktop EULA; no output licence statement found)"}
