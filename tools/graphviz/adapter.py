"""Graphviz adapter: renders a DOT source with the `dot` CLI (Graphviz has no official MCP server).

The host agent writes the DOT source from PROMPT.md. This adapter only copies it and runs `dot`.
MIT licensed.
"""
import os, shutil, subprocess
from pathlib import Path


def dot_bin():
    c = os.environ.get("DOT_BIN") or shutil.which("dot")
    if not c:
        raise RuntimeError("dot not found. Install Graphviz (macOS: brew install graphviz) or set DOT_BIN")
    return c


def version():
    out = subprocess.run([dot_bin(), "-V"], capture_output=True, text=True)
    return (out.stderr or out.stdout).strip()


def export(run_dir):
    run_dir = Path(run_dir)
    src = run_dir / "source.dot"
    try:
        for fmt in ("svg", "png"):
            subprocess.run([dot_bin(), "-T" + fmt, str(src), "-o", str(run_dir / ("export." + fmt))],
                           check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        return {"export": "failed", "detail": e.stderr[-400:], "artifacts": {}}
    return {"export": "success", "detail": "",
            "artifacts": {"export": ["export.svg", "export.png"], "preview": "export.png"}}


def generate(run_dir, source):
    run_dir = Path(run_dir)
    shutil.copyfile(source, run_dir / "source.dot")
    res = export(run_dir)
    res["artifacts"]["source"] = "source.dot"
    return {"generation": "success", "export": res["export"], "detail": res["detail"],
            "artifacts": res["artifacts"], "workflow": "agent via CLI",
            "tool_version": version() + " (Homebrew graphviz 16.1.2, local)",
            "integration_route": "`dot` CLI (no official MCP). Host agent writes DOT; dot renders SVG and PNG.",
            "settings": "dot layout engine; default DPI; no plugins",
            "reproduction": "See tools/graphviz/NOTES.md. python3 scripts/bench.py run graphviz --source <your .dot file>",
            "provenance": "Rendered by Graphviz dot; DOT source written by the host agent.",
            "reuse_terms": "unknown (Graphviz is EPL-1.0; no output licence statement found)"}
