# Mermaid (open source): setup to repeat or vary this test

Recorded run: [results/mermaid/agent-20261205-01](../../results/mermaid/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [README.md](README.md), [NOTES.md](NOTES.md). This is open-source Mermaid with `mmdc`, not Mermaid AI.

Status of this guide: install and render were re-run on 2026-12-05 in a scratch copy of the repo (`npm ci`, then the `mmdc` PNG command below on the saved `source.mmd`, success). The host step and the `import` command were not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Node and npm | Node v26.12.0 | system | owner |
| @mermaid-js/mermaid-cli (`mmdc`) | 12.2.0, with mermaid 12.4.1 (locked in `package-lock.json`) | `cd tools/mermaid && npm ci` (downloads headless Chrome, about 2 minutes) | anyone |

`tools/mermaid/puppeteer-config.json` passes `--no-sandbox` to Chrome. Without it the first export failed inside the agent sandbox; on a normal machine you may drop `-p ...`.

## Keys

None.

## Reproduce the run from a clean checkout

There is no `adapter.py`; the run was recorded by hand, so these steps are manual.

1. Host step (agent): fresh session, `PROMPT.md` once, agent writes Mermaid flowchart text to `work/source.mmd`.
2. Render:

       tools/mermaid/node_modules/.bin/mmdc -p tools/mermaid/puppeteer-config.json -i work/source.mmd -o work/export.svg
       tools/mermaid/node_modules/.bin/mmdc -p tools/mermaid/puppeteer-config.json -i work/source.mmd -o work/export.png -s 2 -b white

3. Record (makes `results/mermaid/<new run id>/run.json`):

       python3 scripts/bench.py import mermaid --config agent \
         --edition "Mermaid open source with @mermaid-js/mermaid-cli 12.2.0" --workflow "agent via CLI" \
         --source work/source.mmd --export work/export.png --export work/export.svg \
         --tool-version "mmdc 12.2.0, mermaid 12.4.1" --route "Local CLI mmdc, no MCP" \
         --settings "puppeteer --no-sandbox; PNG scale 2, white background; default theme" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

4. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session. No MCP: none exists for open-source Mermaid.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` instead of `PROMPT.md`, and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** do the host step in Claude Code, Codex or Kiro and set `--model`, `--harness`, `--harness-version` on `import`. Example host step (not re-run): `claude -p --append-system-prompt "Reply with only Mermaid flowchart text in one code block." < PROMPT.md`.
- **Add or swap a skill:** install the skill in the host, then import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** run `import` again. Each import makes a new run id and keeps the old runs. `import` never skips.
