# Graphviz notes

- Edition: Graphviz 16.1.2 (`dot -V`: "dot - graphviz version 16.1.2 (20261121.0218)"), Homebrew bottle on macOS arm64. 16.1.2 is also the newest release on graphviz.org/download (read 2026-12-05).
- MCP: none official. Route: host agent writes DOT, `dot` renders. Workflow "agent via CLI".
- Install: `brew install graphviz` (the owner ran it in their own Terminal; inside the agent sandbox Homebrew failed with "sandbox-exec: sandbox_apply: Operation not permitted").
- Adapter: `tools/graphviz/adapter.py` copies the source to `source.dot` and runs `dot -Tsvg` and `dot -Tpng`. Set `DOT_BIN` to use another binary.
- Run: `python3 scripts/bench.py run graphviz --source FILE.dot`
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG 1154x1203. See run.json notes.
- Not measured: time, cost. Model id unknown. Harness version copied from the D2 run record.
