"""PlantUML adapter: calls the official @plantuml/mcp-js server (stdio) to check and render a PlantUML source.

The host agent writes the PlantUML source from PROMPT.md. This script only runs the server's own tools
(plantuml_version, check_syntax, render_diagram) and saves what they return. The server renders SVG only.
Usage: python3 tools/plantuml/adapter.py SOURCE.puml RUN_DIR
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVER = HERE / "node_modules" / "@plantuml" / "mcp-js" / "server.js"


class Mcp:
    def __init__(self):
        self.p = subprocess.Popen(["node", str(SERVER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True)
        self.n = 0
        self.log = []
        self.info = self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                            "clientInfo": {"name": "diagram-benchmark", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        self.p.stdin.flush()

    def rpc(self, method, params):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n")
        self.p.stdin.flush()
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("server closed the connection")
            m = json.loads(line)
            if m.get("id") == self.n:
                if "error" in m:
                    raise RuntimeError(json.dumps(m["error"]))
                return m["result"]

    def tool(self, name, args):
        res = self.rpc("tools/call", {"name": name, "arguments": args})
        self.log.append({"tool": name, "arguments": {k: v for k, v in args.items() if k != "source"},
                         "isError": bool(res.get("isError"))})
        return res

    def close(self):
        self.p.kill()


def text_of(res):
    return "".join(c.get("text", "") for c in res.get("content", []) if c.get("type") == "text")


def main(src_file, run_dir):
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    src = Path(src_file).read_text(encoding="utf-8")
    (run_dir / "source.puml").write_text(src, encoding="utf-8")
    m = Mcp()
    out = {"generation": "success", "export": "success", "detail": ""}
    try:
        tools = m.rpc("tools/list", {})
        ver = text_of(m.tool("plantuml_version", {}))
        chk = json.loads(text_of(m.tool("check_syntax", {"source": src})))
        (run_dir / "check.json").write_text(json.dumps(chk, indent=2) + "\n")
        out["plantuml_version"] = ver
        if not chk.get("valid"):
            out.update(generation="failed", export="not-attempted", detail=json.dumps(chk)[:500])
        else:
            r = m.tool("render_diagram", {"source": src})
            body = json.loads(text_of(r))
            if r.get("isError") or not body.get("svg"):
                out.update(export="failed", detail=json.dumps({k: v for k, v in body.items() if k != "svg"})[:500])
            else:
                (run_dir / "export.svg").write_text(body["svg"], encoding="utf-8")
        (run_dir / "mcp-calls.json").write_text(json.dumps(
            {"server": m.info.get("serverInfo"), "tools": [t["name"] for t in tools["tools"]], "calls": m.log},
            indent=2) + "\n")
    finally:
        m.close()
    print(json.dumps(out))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
