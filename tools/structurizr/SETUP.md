# Structurizr: setup to repeat or vary this test

Recorded run: [results/structurizr/agent-20261205-01](../../results/structurizr/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record, its logs and the [export docs](https://docs.structurizr.com/export). The exact command line of the run was not saved, so the export command below is rebuilt from the docs. Not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Java 21 runtime | Temurin JRE 21.0.13.1 | download from the [Adoptium releases](https://adoptium.net/temurin/releases/?version=21) and unpack into `tools/structurizr/bin/` (git-ignored) | anyone |
| Structurizr `-playwright.war` | `structurizr-2026.09.19-playwright.war` (prints `structurizr-*: 6.2.3`) | download from [download.structurizr.com](https://download.structurizr.com) into `tools/structurizr/bin/` | anyone |
| Playwright browsers | downloaded on first export (about 300 MB, user cache) | automatic | |

The macOS `java` stub is not a runtime; point at the unpacked JRE (`tools/structurizr/bin/<jre folder>/Contents/Home/bin/java`). The plain Docker image has no PNG/SVG export.

## Keys

None. The `export` command is free.

## Reproduce the run from a clean checkout

No `adapter.py`; these steps are manual.

1. Host step (agent): fresh session, `PROMPT.md` once, agent writes Structurizr DSL to `work/source.dsl`.
2. Export (rebuilt from the docs, not re-run):

       JAVA=tools/structurizr/bin/<jre folder>/Contents/Home/bin/java
       $JAVA -jar tools/structurizr/bin/structurizr-2026.09.19-playwright.war export -workspace work/source.dsl -format png -output work/out
       $JAVA -jar tools/structurizr/bin/structurizr-2026.09.19-playwright.war export -workspace work/source.dsl -format svg -output work/out

   One file per view, plus a `-key` legend image.
3. Record:

       python3 scripts/bench.py import structurizr --config agent \
         --edition "Structurizr 2026.09.19 playwright .war, free export command" --workflow "agent via CLI" \
         --source work/source.dsl --export work/out/<view>.png --export work/out/<view>.svg \
         --tool-version "structurizr-2026.09.19-playwright.war (structurizr-* 6.2.3)" \
         --route "java -jar structurizr-playwright.war export; MCP not used" \
         --settings "autoLayout tb; light mode" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

4. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session. The official Structurizr MCP (`https://mcp.structurizr.com/mcp`) only validates DSL and exports text formats, so it was not used.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** install it in the host, then import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
