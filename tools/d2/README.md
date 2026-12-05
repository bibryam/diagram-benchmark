# D2

Edition tested: D2 CLI v0.10.1 (open source), built-in MCP server started with `d2 mcp`.
Docs: https://d2lang.com/tour/mcp/ (checked 2026-12-05). The server exposes `guide`, `check`, `render` (png, svg, txt), `storyboard`, `lint_motion`.
No account, no cost.

## Setup

Install D2 v0.10.0 or later, for example:

    curl -L -o d2.tgz https://github.com/terrastruct/d2/releases/download/v0.10.1/d2-v0.10.1-macos-arm64.tar.gz
    tar xzf d2.tgz && mkdir -p tools/d2/bin && cp d2-v0.10.1/bin/d2 tools/d2/bin/d2

(`tools/d2/bin/` is git-ignored.) Other installs work if `d2` is on PATH, or set `D2_BIN`.

## Run

Your agent reads `PROMPT.md` once, in a fresh session, and writes D2 source to a file. Then:

    python3 scripts/bench.py run d2 --config agent --source my.d2 --model "<model>" --harness "<harness>"

Or let a command write the source: `--host-cmd 'your-llm-command'` (prompt on stdin, D2 source on stdout).

## What the adapter does

`adapter.py` starts `d2 mcp` over stdio, calls `check` on the source, then `render` as SVG and as PNG (longest side 2400 px). It saves `source.d2`, `export.svg`, `export.png` and `mcp-calls.json`. It never edits the source. If export fails, rerunning the same command retries the export from the stored drawing.

The host agent is the only part that draws. The D2 MCP server has no AI of its own.
