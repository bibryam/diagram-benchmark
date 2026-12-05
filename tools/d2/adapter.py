"""D2 adapter: calls the official `d2 mcp` server (stdio) to check and render a D2 source file.

The host agent writes the D2 source from PROMPT.md. This adapter only runs the tool's own MCP tools
(`check`, `render`) and saves what they return. MIT licensed.
"""
import base64, json, os, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def d2_bin():
    for c in (os.environ.get("D2_BIN"), str(HERE / "bin" / "d2"), shutil.which("d2")):
        if c and Path(c).exists():
            return c
    raise RuntimeError("d2 not found. See tools/d2/README.md (install v0.10.0 or later, or set D2_BIN)")


class Mcp:
    def __init__(self):
        self.p = subprocess.Popen([d2_bin(), "mcp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True)
        self.n = 0
        self.log = []
        self.info = self.call_raw("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                                 "clientInfo": {"name": "diagram-benchmark", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        self.p.stdin.flush()

    def call_raw(self, method, params):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n")
        self.p.stdin.flush()
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("d2 mcp closed the connection")
            m = json.loads(line)
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(json.dumps(m["error"]))
                return m["result"]

    def tool(self, name, args):
        res = self.call_raw("tools/call", {"name": name, "arguments": args})
        self.log.append({"tool": name, "arguments": {k: v for k, v in args.items() if k != "source"},
                         "isError": bool(res.get("isError"))})
        return res

    def close(self):
        self.p.kill()


def render_to(mcp, source, run_dir, fmt, name, **extra):
    res = mcp.tool("render", dict(source=source, format=fmt, **extra))
    if res.get("isError"):
        raise RuntimeError("render %s failed: %s" % (fmt, json.dumps(res["content"])[:400]))
    for c in res["content"]:
        if c["type"] == "image":
            (run_dir / name).write_bytes(base64.b64decode(c["data"]))
            return name
        if c["type"] == "text" and fmt == "svg":
            (run_dir / name).write_text(c["text"], encoding="utf-8")
            return name
    raise RuntimeError("render %s returned no file content" % fmt)


def export(run_dir):
    """Export (again) from the drawing already stored in run_dir/source.d2."""
    src = (run_dir / "source.d2").read_text(encoding="utf-8")
    m = Mcp()
    try:
        files = [render_to(m, src, run_dir, "svg", "export.svg"),
                 render_to(m, src, run_dir, "png", "export.png", max_dimension=2400)]
    except Exception as e:
        return {"export": "failed", "detail": str(e), "artifacts": {}}
    finally:
        m.close()
    return {"export": "success", "detail": "", "artifacts": {"export": files, "preview": "export.png"}}


def generate(run_dir, source_file):
    src = Path(source_file).read_text(encoding="utf-8")
    (run_dir / "source.d2").write_text(src, encoding="utf-8")
    base = {"workflow": "Host agent wrote D2 source from the prompt; adapter called the d2 MCP tools check and render, "
                        "and saved their output (SVG, PNG).",
            "reproduction": "See tools/d2/README.md. python3 scripts/bench.py run d2 --source <your .d2 file>",
            "provenance": "Rendered by the D2 MCP server (d2 mcp) of the D2 CLI; source written by the host agent.",
            "reuse_terms": "unknown (no output licence statement found in D2 docs; D2 itself is MPL-2.0)",
            "artifacts": {"source": "source.d2"}}
    try:
        v = subprocess.run([d2_bin(), "--version"], capture_output=True, text=True).stdout.strip()
        base["tool_version"] = "d2 %s (local)" % (v or "unknown")
    except Exception:
        pass
    base["integration_route"] = "Official MCP server built into the D2 CLI (d2 mcp) over stdio, called by tools/d2/adapter.py"
    base["settings"] = "elk layout; PNG longest side 2400 px; no skill"
    m = Mcp()
    try:
        chk = m.tool("check", {"source": src})
        sc = chk.get("structuredContent") or {}
        (run_dir / "mcp-calls.json").write_text(json.dumps(
            {"server": m.info.get("serverInfo"), "calls": m.log}, indent=2) + "\n", encoding="utf-8")
        if not sc.get("ok", False):
            return dict(base, generation="failed", export="not-attempted",
                        detail="D2 check reported errors: " + json.dumps(sc.get("diagnostics"))[:500])
    finally:
        m.close()
    res = export(run_dir)
    out = dict(base, generation="success", export=res["export"], detail=res["detail"])
    out["artifacts"] = dict(base["artifacts"], **res["artifacts"], mcp_log="mcp-calls.json")
    return out
