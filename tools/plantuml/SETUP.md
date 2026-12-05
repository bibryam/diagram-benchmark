# PlantUML: setup to repeat or vary this test

Recorded run: [results/plantuml/agent-20261205-01](../../results/plantuml/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: install and render were re-run on 2026-12-05 in a scratch copy of the repo (`npm ci`, then `adapter.py` on the saved `source.puml`, success: `export.svg`, `check.json`, `mcp-calls.json`). The host step, the preview screenshot and the `import` command were not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Node and npm | Node v26.12.0 | system | owner |
| @plantuml/mcp-js (official MCP, PlantUML compiled to JS, no Java) | 0.2.4 (locked) | `cd tools/plantuml && npm ci` | anyone |
| Headless Chrome, only for `preview.png` | any | already on most machines | owner |

## Keys

None.

## Reproduce the run from a clean checkout

`tools/plantuml/adapter.py` is a standalone script, not a `bench.py run` adapter: call it directly. Do not use `bench.py run plantuml`.

1. Host step (agent): fresh session, `PROMPT.md` once, agent writes PlantUML to `work/source.puml`.
2. Check and render through the MCP server (stdio):

       python3 tools/plantuml/adapter.py work/source.puml work/plantuml-out

   It calls `plantuml_version`, `check_syntax`, `render_diagram` once each and writes `source.puml`, `check.json`, `export.svg`, `mcp-calls.json`. The server exports SVG only.
3. Preview PNG (optional, manual): a headless Chrome screenshot of `export.svg` at 2x, saved as `work/plantuml-out/preview.png`.
4. Record:

       python3 scripts/bench.py import plantuml --config agent \
         --edition "@plantuml/mcp-js 0.2.4, local stdio MCP" --workflow "agent via MCP" \
         --source work/plantuml-out/source.puml --export work/plantuml-out/export.svg --preview work/plantuml-out/preview.png \
         --tool-version "@plantuml/mcp-js 0.2.4" --route "Official local MCP @plantuml/mcp-js over stdio" \
         --settings "defaults; SVG only" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

   Copy `check.json` and `mcp-calls.json` into the new run folder by hand if you want them kept.
5. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session. The adapter spoke stdio to the server; the server was not added to Kiro's MCP config. To let a host call it directly (not tested): `{ "mcpServers": { "plantuml-js": { "command": "npx", "args": ["-y", "@plantuml/mcp-js@0.2.4"] } } }`.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent (or let it call the MCP server with the config above); set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** install it in the host, then import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
