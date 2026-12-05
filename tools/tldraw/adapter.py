"""tldraw adapter: runs a host-written drawing (source.js, calls to the tldraw editor API) inside the stock
open-source tldraw SDK editor in headless Chromium on 127.0.0.1, and exports with tldraw's own
editor.getSvgString() and editor.toImage(). No key: the SDK runs in development mode on loopback.

Needs `npm install` in tools/tldraw (tldraw 5.7.0, react, esbuild, playwright-core) and a Playwright
Chromium build. See NOTES.md. MIT licensed.
"""
import json, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def version():
    v = json.loads((HERE / "node_modules" / "tldraw" / "package.json").read_text())["version"]
    return "tldraw SDK " + v + " (npm, open source under the tldraw license, development mode)"


def export(run_dir):
    run_dir = Path(run_dir)
    out = subprocess.run(["node", str(HERE / "drive.mjs"), str(run_dir / "source.js"), str(run_dir)],
                         capture_output=True, text=True, timeout=240)
    if out.returncode != 0 or not (run_dir / "export.png").exists():
        return {"export": "failed", "detail": (out.stdout + out.stderr)[-400:], "artifacts": {}}
    return {"export": "success", "detail": "",
            "artifacts": {"export": ["export.svg", "export.png"], "preview": "export.png"}}


def generate(run_dir, source):
    run_dir = Path(run_dir)
    shutil.copyfile(source, run_dir / "source.js")
    res = export(run_dir)
    res["artifacts"]["source"] = "source.js"
    return {"generation": "success", "export": res["export"], "detail": res["detail"],
            "artifacts": res["artifacts"], "workflow": "agent via SDK",
            "tool_version": version(),
            "integration_route": "Host agent writes tldraw editor API calls; stock <Tldraw /> in headless Chromium "
                                 "renders; tldraw's editor.getSvgString() and editor.toImage() export SVG and PNG.",
            "settings": "Default theme (light), sans font, size s; export background on, padding 32, PNG pixelRatio 2",
            "reproduction": "See tools/tldraw/NOTES.md. python3 scripts/bench.py run tldraw --source <your source.js>",
            "provenance": "Rendered and exported by the tldraw SDK's own export code; drawing code written by the host agent.",
            "reuse_terms": "unknown (tldraw license; no output licence statement found)"}
