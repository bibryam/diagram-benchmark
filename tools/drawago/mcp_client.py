"""Minimal Drawago MCP client (Streamable HTTP, header X-Api-Key). Standard library only. MIT licensed.

The key is read at run time only: env var DRAWAGO_API_KEY first, then .env.local in the repo
root, then the file ~/.config/diagram-benchmark/drawago.key. It is never printed, never written to a log, and the header is
never saved. Every saved transcript is scrubbed of the key value.

    python3 tools/drawago/mcp_client.py list   [--log DIR]
    python3 tools/drawago/mcp_client.py call NAME '{"arg": 1}' [--log DIR]
"""
import json, os, re, sys, urllib.error, urllib.request
from pathlib import Path

URL = "https://mcp.drawago.com/mcp"
KEY_FILE = Path("~/.config/diagram-benchmark/drawago.key").expanduser()
HEADER = "X-Api-Key"  # per https://drawago.com/en/agents/ (raw key, no "Bearer")


ENV_FILE = Path(__file__).resolve().parent.parent.parent / ".env.local"


def env_local_key():
    """Read DRAWAGO_API_KEY from .env.local (dotenv style KEY=value). Empty placeholder counts as not set."""
    if ENV_FILE.is_file():
        for line in ENV_FILE.read_text().splitlines():
            name, _, val = line.partition("=")
            if name.strip() == "DRAWAGO_API_KEY":
                return val.strip().strip("\"'")
    return ""


def load_key():
    k = os.environ.get("DRAWAGO_API_KEY", "").strip() or env_local_key()
    if not k and KEY_FILE.is_file():
        k = KEY_FILE.read_text().strip()
    if not k:
        raise SystemExit("No Drawago key. Set DRAWAGO_API_KEY, fill .env.local, or create %s (chmod 600). See tools/drawago/NOTES.md." % KEY_FILE)
    return k


def scrub(obj, key):
    """Return obj as JSON-safe data with every occurrence of the key replaced."""
    text = json.dumps(obj)
    text = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[email-redacted]", text)  # account email
    return json.loads(text.replace(key, "[REDACTED]") if key else text)


class Client:
    def __init__(self, log_dir=None):
        self.key, self.n, self.session, self.log = load_key(), 0, None, []
        self.log_dir = Path(log_dir) if log_dir else None
        self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                "clientInfo": {"name": "diagram-benchmark", "version": "1"}})
        self.rpc("notifications/initialized", None, notify=True)

    def rpc(self, method, params, notify=False):
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        if not notify:
            self.n += 1
            msg["id"] = self.n
        h = {"user-agent": "diagram-benchmark/1 (+local MCP client)", "content-type": "application/json", "accept": "application/json, text/event-stream", HEADER: self.key}
        if self.session:
            h["mcp-session-id"] = self.session
        req = urllib.request.Request(URL, json.dumps(msg).encode(), h, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                self.session = r.headers.get("mcp-session-id") or self.session
                body, ctype = r.read().decode("utf-8", "replace"), r.headers.get("content-type", "")
        except urllib.error.HTTPError as e:
            body, ctype = e.read().decode("utf-8", "replace"), "error %s" % e.code
            self.record(msg, {"http_error": e.code, "body": body[:500]})
            raise SystemExit("HTTP %s from Drawago: %s" % (e.code, body[:300].replace(self.key, "[REDACTED]")))
        if notify or not body.strip():
            return None
        data = None
        if "text/event-stream" in ctype:
            for line in body.splitlines():
                if line.startswith("data:") and '"id"' in line:
                    data = json.loads(line[5:])
        else:
            data = json.loads(body)
        self.record(msg, data)
        if data and "error" in data:
            raise SystemExit("MCP error: " + json.dumps(scrub(data["error"], self.key))[:500])
        return data["result"] if data else None

    def record(self, req, res):
        self.log.append(scrub({"request": req, "response": res}, self.key))

    def save(self):
        if self.log_dir:
            self.log_dir.mkdir(parents=True, exist_ok=True)
            (self.log_dir / "mcp-calls.json").write_text(json.dumps(
                {"server": URL, "auth": "%s header sent, value redacted and never stored" % HEADER, "calls": self.log},
                indent=2) + "\n")


def main(argv):
    log = argv[argv.index("--log") + 1] if "--log" in argv else None
    args = [a for i, a in enumerate(argv) if a != "--log" and (i == 0 or argv[i - 1] != "--log")]
    c = Client(log)
    if args[0] == "list":
        out = c.rpc("tools/list", {})
    elif args[0] == "call":
        out = c.rpc("tools/call", {"name": args[1], "arguments": json.loads(args[2]) if len(args) > 2 else {}})
    else:
        raise SystemExit(__doc__)
    c.save()
    print(json.dumps(scrub(out, c.key), indent=2)[:20000])


if __name__ == "__main__":
    main(sys.argv[1:])
