"""Archi adapter: imports an Open Exchange XML model with the Archi CLI and exports the view image.

Archi has no official MCP server and no direct "export view as image" CLI option. The host agent writes
an ArchiMate Open Exchange XML file (elements, relationships, one view with coordinates) from PROMPT.md.
This adapter runs the Archi Command Line Interface (headless, no GUI):
  --xmlexchange.import source.xml --saveModel model.archimate --html.createReport <tmp>
and copies the view PNG that Archi's own HTML report renders to export.png.
MIT licensed.
"""
import os, plistlib, shutil, subprocess, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLI = ["-application", "com.archimatetool.commandline.app", "-consoleLog", "-nosplash"]


def archi_app():
    app = Path(os.environ.get("ARCHI_APP") or HERE / "bin" / "Archi.app")
    if not (app / "Contents" / "MacOS" / "Archi").exists():
        raise RuntimeError("Archi.app not found at %s. Download Archi from https://www.archimatetool.com/download/ "
                           "and copy Archi.app to tools/archi/bin/ or set ARCHI_APP" % app)
    return app


def version():
    with open(archi_app() / "Contents" / "Info.plist", "rb") as f:
        return "Archi " + plistlib.load(f)["CFBundleShortVersionString"]


def run_cli(args):
    out = subprocess.run([str(archi_app() / "Contents" / "MacOS" / "Archi")] + CLI + args,
                         capture_output=True, text=True, timeout=600)
    log = (out.stdout or "") + (out.stderr or "")
    if out.returncode:
        raise RuntimeError("Archi CLI exit %d: %s" % (out.returncode, log[-400:]))
    return log


def export(run_dir):
    run_dir = Path(run_dir)
    model = run_dir / "model.archimate"
    with tempfile.TemporaryDirectory() as tmp:
        try:
            log = run_cli(["--loadModel", str(model), "--html.createReport", tmp])
            pngs = sorted(Path(tmp).rglob("images/*.png"))
            if len(pngs) != 1:
                raise RuntimeError("expected one view image in the HTML report, found %d. Log: %s" % (len(pngs), log[-300:]))
            shutil.copyfile(pngs[0], run_dir / "export.png")
        except Exception as e:
            return {"export": "failed", "detail": "%s: %s" % (type(e).__name__, e), "artifacts": {}}
    return {"export": "success", "detail": "",
            "artifacts": {"export": ["export.png"], "preview": "export.png"}}


def generate(run_dir, source):
    run_dir = Path(run_dir)
    shutil.copyfile(source, run_dir / "source.xml")
    run_cli(["--xmlexchange.import", str(run_dir / "source.xml"), "--saveModel", str(run_dir / "model.archimate")])
    if not (run_dir / "model.archimate").exists():
        raise RuntimeError("Archi did not save model.archimate")
    res = export(run_dir)
    res["artifacts"]["source"] = "source.xml"
    res["artifacts"]["native"] = "model.archimate"
    return {"generation": "success", "export": res["export"], "detail": res["detail"],
            "artifacts": res["artifacts"], "workflow": "agent via CLI",
            "tool_version": version() + " (official macOS Apple Silicon build, local)",
            "integration_route": "Archi CLI (no official MCP). Host agent writes Open Exchange XML; "
                                 "--xmlexchange.import, --saveModel, then the view PNG from --html.createReport.",
            "settings": "Archi CLI defaults; HTML report view image (PNG); no jArchi or other plugins",
            "reproduction": "See tools/archi/NOTES.md. python3 scripts/bench.py run archi --source <your Exchange XML file>",
            "provenance": "Imported, saved and rendered by Archi; Exchange XML written by the host agent.",
            "reuse_terms": "unknown (Archi is MIT licensed; no output licence statement found)"}
