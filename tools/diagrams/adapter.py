"""Diagrams (mingrammer) adapter: runs a host-written Python diagram file with the library in tools/diagrams/.venv.

Diagrams has no official MCP. It builds a Graphviz graph and calls the Graphviz `dot` CLI to render it,
so Graphviz must be installed. The host agent writes the Python source from PROMPT.md; this adapter
only copies it into the run folder and runs it there. MIT licensed.
"""
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = HERE / ".venv" / "bin" / "python"


def versions():
    if not PY.exists():
        raise RuntimeError("venv missing: python3 -m venv tools/diagrams/.venv && tools/diagrams/.venv/bin/pip install diagrams")
    v = subprocess.run([str(PY), "-c", "import importlib.metadata as m; print(m.version('diagrams'))"],
                       capture_output=True, text=True, check=True).stdout.strip()
    d = subprocess.run(["dot", "-V"], capture_output=True, text=True)
    return "diagrams %s (PyPI, venv); renders via %s" % (v, (d.stderr or d.stdout).strip())


def export(run_dir):
    run_dir = Path(run_dir)
    out = subprocess.run([str(PY), "source.py"], cwd=run_dir, capture_output=True, text=True)
    if out.returncode or not (run_dir / "export.png").exists():
        return {"export": "failed", "detail": (out.stderr or "no export.png written")[-400:], "artifacts": {}}
    arts = {"export": ["export.png"], "preview": "export.png"}
    if (run_dir / "export.dot").exists():
        arts["graphviz_dot"] = "export.dot"
    return {"export": "success", "detail": "", "artifacts": arts}


def generate(run_dir, source):
    run_dir = Path(run_dir)
    (run_dir / "source.py").write_text(Path(source).read_text())
    tv = versions()
    res = export(run_dir)
    res["artifacts"]["source"] = "source.py"
    return {"generation": "success", "export": res["export"], "detail": res["detail"],
            "artifacts": res["artifacts"], "workflow": "agent via CLI", "tool_version": tv,
            "integration_route": "Python library (no official MCP). Host agent writes Python; the library builds a Graphviz graph and Graphviz dot renders the PNG.",
            "settings": "direction LR; outformat png and dot; built-in k8s and onprem icons; no custom icons",
            "reproduction": "See tools/diagrams/NOTES.md. python3 scripts/bench.py run diagrams --source <your .py file>",
            "provenance": "Rendered by the Diagrams library, which uses Graphviz dot as its layout and render engine; Python source written by the host agent.",
            "reuse_terms": "unknown (Diagrams is MIT; bundled icons come from vendor icon sets with their own terms)"}
