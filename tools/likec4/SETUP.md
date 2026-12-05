# LikeC4: setup to repeat or vary this test

Recorded run: [results/likec4/agent-20261205-01](../../results/likec4/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [README.md](README.md), [NOTES.md](NOTES.md).

Status of this guide: install, validate and export were re-run on 2026-12-05 in a scratch copy of the repo (`npm ci`, then the two commands below on the saved run folder, success: `index.png`). The host step and the `import` command were not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Node and npm | Node v26.12.0 | system | owner |
| likec4 CLI | 1.61.1 (locked in `package-lock.json`) | `cd tools/likec4 && npm ci` | anyone |

The CLI starts its own Playwright Chromium for `export png`.

## Keys

None. LikeC4 Cloud was not used.

## Reproduce the run from a clean checkout

There is no `adapter.py`; these steps are manual.

1. Host step (agent): fresh session, `PROMPT.md` once, agent writes LikeC4 DSL to `work/likec4/source.c4` (a folder of its own: the CLI reads every `.c4` file in it).
2. Check and render:

       tools/likec4/node_modules/.bin/likec4 validate work/likec4
       tools/likec4/node_modules/.bin/likec4 export png -o work/likec4/out work/likec4

   It writes one PNG per view, named after the view id (`index.png` here). No SVG export.
3. Record:

       python3 scripts/bench.py import likec4 --config agent \
         --edition "LikeC4 CLI 1.61.1 (npm likec4)" --workflow "agent via CLI" \
         --source work/likec4/source.c4 --export work/likec4/out/index.png \
         --tool-version "likec4 1.61.1" --route "Local CLI likec4 export png; MCP not used" \
         --settings "light theme; default layout; default PNG size" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

   The original run also kept a 2400 px wide `preview.png` (scaled with `sips`); pass one with `--preview` if the export is very wide.
4. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session. The LikeC4 MCP server (`likec4 mcp`) only queries an existing model, so it was not used.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** the official `likec4-dsl` skill was not used. To try it (not re-run): `npx skills add https://likec4.dev/` in the host, then import with `--config agent+skill --skill likec4-dsl --skill-source https://likec4.dev/ --skill-revision <version or commit>`.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
