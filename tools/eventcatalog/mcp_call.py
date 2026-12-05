#!/usr/bin/env python3
"""Call one EventCatalog MCP tool over streamable HTTP (stateless server).

Usage: mcp_call.py <tool> <args.json> [url]
Prints the JSON-RPC result. Used by the host agent (Kiro) to operate the canvas tools.
"""
import json
import sys
import urllib.request

tool, args_path = sys.argv[1], sys.argv[2]
url = sys.argv[3] if len(sys.argv) > 3 else "http://localhost:3001/docs/mcp"
args = json.load(open(args_path))
body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                   "params": {"name": tool, "arguments": args}}).encode()
req = urllib.request.Request(url, data=body, headers={
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
})
with urllib.request.urlopen(req, timeout=300) as resp:
    text = resp.read().decode()
for line in text.splitlines():
    if line.startswith("data: "):
        print(json.dumps(json.loads(line[6:]), indent=1))
        break
else:
    print(text)
