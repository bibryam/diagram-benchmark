# EventCatalog: setup to repeat or vary this test

Recorded run: [results/eventcatalog/agent-20261205-01](../../results/eventcatalog/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model recorded as claude-opus-5.5 from session settings). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record, NOTES.md, `mcp_call.py` and `export_ui.mjs`. Not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Node and npm | Node v26.12.0 | system | owner |
| EventCatalog | @eventcatalog/core 5.21.1, scaffolded with @eventcatalog/create-eventcatalog 4.6.3 | scaffold into `tools/eventcatalog/work/` (git-ignored), below | anyone |
| Playwright (export clicks only) | 1.65.2, Chromium headless | `npm install playwright@1.65.2 && npx playwright install chromium` in `tools/eventcatalog/work/export/` | anyone |

    mkdir -p tools/eventcatalog/work && cd tools/eventcatalog/work
    npx @eventcatalog/create-eventcatalog@4.6.3 catalog --empty --organization-name "Diagram Benchmark" --use-npm --no-github-actions

Answer "no" to the skills question. Then in `catalog/eventcatalog.config.js` change `output: 'static'` to `output: 'server'` (the MCP needs server output). That was the only change.

## Keys

None. The dev server prints a Business Source License / 60-day trial notice; no account or key was asked for.

## Reproduce the run from a clean checkout

No `adapter.py`; these steps are manual.

1. Start the catalog: `cd tools/eventcatalog/work/catalog && npm run dev` (port 3001, Studio is on in dev). MCP endpoint: `http://localhost:3001/docs/mcp`, no auth.
2. Host step (agent): fresh session, `PROMPT.md` once. The agent calls the Studio canvas tools, one JSON file of arguments per call:

       python3 tools/eventcatalog/mcp_call.py createCanvas work/ec/1-create.json
       python3 tools/eventcatalog/mcp_call.py addToCanvas work/ec/2-add.json
       python3 tools/eventcatalog/mcp_call.py layoutCanvas work/ec/3-layout.json

   The run made exactly these three calls (one `addToCanvas` with 24 nodes and 19 edges); their arguments are in [mcp-calls.json](../../results/eventcatalog/agent-20261205-01/mcp-calls.json). `createCanvas` returns the canvas URL. The canvas lives in memory and is gone when the dev server stops.
3. Export through the Studio menu: copy `tools/eventcatalog/export_ui.mjs` into `tools/eventcatalog/work/export/`, set `url` in it to the canvas URL from step 2, then `node export_ui.mjs save` in that folder. It clicks "Export image…" and "Save to file…" and writes `export.png` and `canvas.eventcatalog` one folder up (`tools/eventcatalog/work/`). The PNG is dark theme and carries a "Made with EventCatalog" badge. No SVG.
4. Record:

       python3 scripts/bench.py import eventcatalog --config agent \
         --edition "EventCatalog 5.21.1 open source, local eventcatalog dev with Studio" \
         --workflow "Primitives operated by the host agent (Studio canvas MCP tools); export via Studio menu" \
         --source tools/eventcatalog/work/canvas.eventcatalog --export tools/eventcatalog/work/export.png \
         --tool-version "@eventcatalog/core 5.21.1; MCP server 1.3.0" --route "Built-in MCP http://localhost:3001/docs/mcp; Studio UI export" \
         --settings "scaffold --empty; output server; viewport 1600x1000" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

5. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session, calling the MCP with `mcp_call.py`. To let a host call it directly (not tested): add an HTTP MCP server with URL `http://localhost:3001/docs/mcp`.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** connect `http://localhost:3001/docs/mcp` in Claude Code, Codex or Kiro, do the host step there, and set `--model`, `--harness`, `--harness-version` on `import`. Studio's own "Draw with AI" would be a `native` run; not tried.
- **Add or swap a skill:** the scaffold offers EventCatalog skills (answered "no" here). To try one, install it in the host and import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <version>`.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
