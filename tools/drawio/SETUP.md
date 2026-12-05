# draw.io: setup to repeat or vary this test

Recorded run: [results/drawio/agent-20261205-01](../../results/drawio/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [README.md](README.md), [NOTES.md](NOTES.md).

Status of this guide: install, save and export were re-run on 2026-12-05 in a scratch copy of the repo (`npm i @drawio/mcp@1.14.0`, `create_drawio_file` through `mcp_client.run` with the saved `source.drawio` XML, then the Desktop PNG export below: 2985x1905, same size as the run). The host step and the `import` command were not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Node and npm | Node v26.12.0 | system | owner |
| @drawio/mcp (official local MCP tool server) | 1.14.0 | into `tools/drawio/work/` (git-ignored), below | anyone |
| draw.io Desktop (only for its export CLI) | 32.8.0, macOS arm64 | zip from GitHub into `tools/drawio/work/app/`, below | anyone |

    mkdir -p tools/drawio/work && cd tools/drawio/work
    npm i @drawio/mcp@1.14.0
    curl -L -o dio.zip https://github.com/jgraph/drawio-desktop/releases/download/v32.8.0/draw.io-arm64-32.8.0.zip
    unzip -q dio.zip -d app

`tools/drawio/mcp_client.py` starts `node tools/drawio/work/node_modules/@drawio/mcp/src/index.js` over stdio. Set `DRAWIO_WORK` to use another folder. Run it from the repo root.

## Keys

None. The hosted `https://mcp.draw.io/mcp` was not used (it sends the drawing to draw.io's servers).

## Reproduce the run from a clean checkout

No `adapter.py`; these steps are manual, from the repo root.

1. Host step (agent): fresh session, `PROMPT.md` once. The agent may read the format first: `python3 tools/drawio/mcp_client.py` (calls `get_drawio_reference`, writes `tools/drawio/work/ref.md`). It then writes draw.io XML and saves it with the `create_drawio_file` tool. The original host did this in one script, kept as [host-build-script.py](../../results/drawio/agent-20261205-01/host-build-script.py); its paths point at a temp folder that no longer exists. The call looks like:

       python3 -c 'import sys,os; sys.path.insert(0,"tools/drawio"); from mcp_client import run; run([("create_drawio_file",{"path":os.path.abspath("tools/drawio/work/source.drawio"),"content":open("work/k8s.xml").read()})],"tools/drawio/work/mcp-calls.json")'

2. Export with the Desktop CLI (`--no-sandbox` was needed inside the agent sandbox; drop it on a normal machine):

       D=tools/drawio/work/app/draw.io.app/Contents/MacOS/draw.io
       $D --no-sandbox -x -f png -s 2 -b 20 -e -o tools/drawio/work/export.png tools/drawio/work/source.drawio
       $D --no-sandbox -x -f svg -b 20 -o tools/drawio/work/export.svg tools/drawio/work/source.drawio

3. Record:

       python3 scripts/bench.py import drawio --config agent \
         --edition "@drawio/mcp 1.14.0 (local) + draw.io Desktop 32.8.0 CLI export" --workflow "agent via MCP; Desktop CLI export" \
         --source tools/drawio/work/source.drawio --export tools/drawio/work/export.png --export tools/drawio/work/export.svg \
         --tool-version "@drawio/mcp 1.14.0; draw.io Desktop 32.8.0" --route "Official local MCP @drawio/mcp over stdio, Desktop CLI export" \
         --settings "png scale 2, border 20, embedded XML; svg border 20" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

4. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session, calling the MCP through `mcp_client.py` (not through Kiro's MCP config). To let a host call it directly (not tested): `{ "mcpServers": { "drawio": { "command": "npx", "args": ["-y", "@drawio/mcp@1.14.0"] } } }`.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; set `--model`, `--harness`, `--harness-version` on `import`. draw.io also ships assistant plugins for Claude Code, Codex, Copilot and Cursor (see [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp)); not tested.
- **Add or swap a skill:** import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
