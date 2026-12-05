# Archify (agent skill): setup to repeat or vary this test

Recorded run: [results/archify/agent-20261205-01](../../results/archify/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent+skill`, skill archify 3.3.4 at commit `a6bc02e`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record and NOTES.md. Not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Node | 18+ (v26.12.0 here); no `npm install` needed for rendering | system | owner |
| Google Chrome | 158.0.8127.108 (used headless by `finalize` and `export-svg`) | normal Chrome install | **owner** |
| Archify skill | 3.3.4, commit `a6bc02e150bc12c9394433d16fb063d03a046769` | git clone, below | anyone |

    git clone https://github.com/tt-a1i/archify tools/archify/work/archify
    git -C tools/archify/work/archify checkout a6bc02e150bc12c9394433d16fb063d03a046769

`tools/*/work/` is git-ignored. `finalize` may contact archify.si for an update check.

## Keys

None.

## Reproduce the run from a clean checkout

No `adapter.py`; these steps are manual. Paths below are inside the clone (`A=tools/archify/work/archify/archify`).

1. Host step (agent with the skill): fresh session, `PROMPT.md` once. The agent read `$A/SKILL.md`, `$A/references/authoring-defaults.md`, one example and the architecture schema, then wrote one `work/archify/candidate.json` (type `architecture`). The skill was read from the clone, not installed into the harness.
2. Render and gate (set `ARCHIFY_CHROME_NO_SANDBOX=1` only if Chrome's GPU process crashes, as it did inside the agent sandbox):

       node $A/bin/archify.mjs finalize architecture work/archify/candidate.json work/archify/export.html --quality showcase --json
       node $A/bin/export-svg.mjs work/archify/export.html work/archify/export.svg light

   The native output is one interactive HTML file. The SVG still holds CSS animation. There is no PNG exporter; the run's `preview.png` is a headless Chrome screenshot of the SVG (manual).
3. Record:

       python3 scripts/bench.py import archify --config agent+skill \
         --skill archify --skill-source https://github.com/tt-a1i/archify --skill-revision a6bc02e150bc12c9394433d16fb063d03a046769 \
         --edition "Archify skill v3.3.4" --workflow "agent with skill; finalize + export-svg" \
         --source work/archify/candidate.json --export work/archify/export.html --export work/archify/export.svg \
         --preview work/archify/preview.png \
         --tool-version "archify 3.3.4; Chrome <version>" --route "Agent skill + local Node CLI, no MCP" \
         --settings "layout auto; quality showcase; light SVG" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

4. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session, reading the skill files from the clone.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** Archify says it works with Codex, Claude Code, Cursor and OpenCode. Install the skill there (for Claude Code, put the `archify/` skill folder under `.claude/skills/` of the work folder; not re-run), do the host step, and set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** a newer Archify is a different skill revision: check out the new commit and pass it in `--skill-revision`. Old runs keep their revision.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
