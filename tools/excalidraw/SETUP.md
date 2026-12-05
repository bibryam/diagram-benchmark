# Excalidraw: setup to repeat or vary this test

Two recorded runs, both prompt `kubernetes-v1`, configuration `agent`, same remote MCP (`https://mcp.excalidraw.com/mcp`, excalidraw-mcp v0.3.2, no auth). More detail: [README.md](README.md), [NOTES.md](NOTES.md).

| Run | Harness | Model | Export |
|---|---|---|---|
| [agent-claude-20261205-01](../../results/excalidraw/agent-claude-20261205-01/) | Claude Code 2.1.337, `claude -p`, driven by a Kiro worker | claude-fable-5-2 | PNG and SVG by Excalidraw's library on a stand-in page (Playwright WebKit) |
| [agent-20261205-01](../../results/excalidraw/agent-20261205-01/) | Kiro worker session, direct HTTP calls | unknown | failed by design (the MCP has no export tool); preview from a mock host |

Status of this guide: written from both run records, the saved prompts, MCP configs and logs. Not re-run (a rerun spends Claude credits: the first run cost $3.32 at list price).

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Claude Code (run A) | 2.1.337 | [Claude Code docs](https://docs.claude.com/en/docs/claude-code) | **owner, signed in** |
| Node and npx | Node v26.12.0 | system | owner |
| Playwright MCP (run A, export) | @playwright/mcp 0.0.86, fetched by `npx -y` from `mcp.json` | automatic | |
| Playwright WebKit (run A, export) | WebKit 27.2 (playwright webkit v2395) | for example `npx playwright install webkit` (the exact command was not saved) | anyone |
| Python (run B) | 3.9+ | system | owner |

Chrome for Testing crashed in run A, so the second export retry switched Playwright MCP to WebKit (`mcp-webkit.json`).

## Keys

None for Excalidraw. Claude Code uses the owner's own sign-in.

## Reproduce run A (Claude Code) from a clean checkout

Manual steps; the Kiro worker typed these. The original run worked one folder below the repo root and read `../PROMPT.md`. Here the folder is `work/excalidraw-claude/`, two levels down, so the prompt is `../../PROMPT.md`.

1. Copy the saved inputs:

       mkdir -p work/excalidraw-claude/out && cd work/excalidraw-claude
       R=../../results/excalidraw/agent-claude-20261205-01
       cp $R/mcp.json $R/mcp-webkit.json $R/sysappend.txt $R/export-prompt-1.txt $R/export-prompt-2.txt .

   Then edit `--output-dir` in both `mcp.json` files to `./pw` (the saved value points at a temp folder of the original run).
2. Draw (the command as logged in `logs/time-draw.txt`; the last three flags are inferred, the log cut them off):

       claude -p "$(cat ../../PROMPT.md)" --mcp-config mcp.json --strict-mcp-config \
         --append-system-prompt "$(cat sysappend.txt)" --output-format stream-json --verbose > transcript-draw.jsonl

   Claude calls `read_me` and one `create_view`, then tries the export. The session id is in the first `init` line of the transcript.
3. Export-only retries, resuming the same session (logged as `claude -p "$(cat resume-prompt.txt)" --resume ...`):

       claude -p "$(cat export-prompt-1.txt)" --resume <session id> --mcp-config mcp.json --strict-mcp-config --output-format stream-json --verbose > transcript-export-1.jsonl
       claude -p "$(cat export-prompt-2.txt)" --resume <session id> --mcp-config mcp-webkit.json --strict-mcp-config --output-format stream-json --verbose > transcript-export-2.jsonl

   Only run the second one if the first export fails. Files land in `out/` (`diagram.png`, `diagram.svg`, `diagram.excalidraw`, `source.elements.json`).
4. Record (from the repo root):

       python3 scripts/bench.py import excalidraw --config agent \
         --edition "Excalidraw open source MCP App, remote https://mcp.excalidraw.com/mcp" \
         --workflow "Claude Code drew with the Excalidraw MCP; export by Excalidraw's library on a stand-in page" \
         --source work/excalidraw-claude/out/diagram.excalidraw --export work/excalidraw-claude/out/diagram.png --export work/excalidraw-claude/out/diagram.svg \
         --model "<model id from the init line>" --harness "Claude Code" --harness-version "$(claude --version)" \
         --tool-version "unknown" --route "Remote MCP via --mcp-config, plus Playwright MCP for export" \
         --settings "claude -p, appended system prompt sysappend.txt, permissionMode default" \
         --provenance "<who ran it, when, how>"

   Copy the prompts and MCP configs into the new run folder by hand, as run A did. Check them for secrets first. Do not commit the transcripts: they show your local setup. Copy the model, Claude Code version, cost, time and turns from their `init` and `result` lines into `run.json`, as run A did. Note: the owner's user-level Claude Code plugins and hooks were active in run A; turn them off for a cleaner run and say so in `--settings`.
5. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Reproduce run B (Kiro, direct HTTP)

From `tools/excalidraw/` (`mcp.py` is a 20-line JSON-RPC client):

    python3 mcp.py read_me
    python3 make_elements.py                       # the host agent's layout, writes create_view.args.json
    python3 mcp.py create_view create_view.args.json create_view.out.json
    python3 mcp.py read_checkpoint rc.json

No image comes back. The preview needs a clone of excalidraw-mcp and the mock host in `render-harness/` (see [README.md](README.md)); it is not an MCP export.

## Change it

- **Different prompt:** pass `prompts/<version>.md` instead of `PROMPT.md` in step 2 (`claude -p "$(cat ../../prompts/<version>.md)" ...`) and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model:** add `--model <id>` to the `claude -p` commands and record the id from the transcript's `init` line.
- **Different harness:** any MCP host can use `https://mcp.excalidraw.com/mcp` (type http). Codex and Kiro need the same server in their MCP settings and a way to export (the MCP has none). Record `--harness`, `--harness-version` and the export route.
- **Add or swap a skill:** put the skill where the harness loads it (Claude Code: `.claude/skills/<name>/SKILL.md` in the work folder; not re-run), then import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`.
- **Repeat:** run the steps again and `import` again; each import makes a new run id and keeps old runs.
