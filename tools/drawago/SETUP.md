# Drawago: setup to repeat or vary this test

Recorded run: [results/drawago/agent-20261205-01](../../results/drawago/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record, NOTES.md and `mcp_client.py`. Not re-run (a rerun draws on the owner's hosted account).

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ (standard library only) | system | owner |
| Drawago account | hosted, free; no version shown | sign up at [drawago.com](https://drawago.com) | **owner** |

## Keys

`DRAWAGO_API_KEY` in `.env.local` (copy `.env.example`, git-ignored, `chmod 600`). Create it in the Drawago app: "AI Agents", "CLI and editors", "CREATE KEY" (shown once). The client reads, in order: the environment variable, `.env.local`, then `~/.config/diagram-benchmark/drawago.key`. Header: `X-Api-Key` with the raw key. Never paste the key in chat.

## Reproduce the run from a clean checkout

No `adapter.py`; the host agent drives the remote MCP step by step. Manual.

1. List the tools (48 in the run): `python3 tools/drawago/mcp_client.py list --log work/drawago`
2. Host step (agent): fresh session, `PROMPT.md` once. The agent calls, one per command, with a separate `--log` folder each time (a second call to the same folder replaces its log):

       python3 tools/drawago/mcp_client.py call get_agent_context '{}' --log work/drawago/1
       python3 tools/drawago/mcp_client.py call canvas_write '{"action": "create", ...}' --log work/drawago/2
       python3 tools/drawago/mcp_client.py call draw_skeleton "$(cat work/drawago/skeleton.json)" --log work/drawago/3
       python3 tools/drawago/mcp_client.py call get_canvas_screenshot '{"output": "url", "scale": 2, ...}' --log work/drawago/4

   The exact `draw_skeleton` input of the run (42 elements, one call) is [source.json](../../results/drawago/agent-20261205-01/source.json). Fill the `...` from the `tools-list.json` schemas. The screenshot link expires in 10 minutes; download it to `work/drawago/export.png` at once. The server caps the long side at about 1600 px. No SVG export.
3. Record:

       python3 scripts/bench.py import drawago --config agent \
         --edition "Drawago hosted, free plan" --workflow "Primitives operated by the host agent (draw_skeleton)" \
         --source work/drawago/skeleton.json --export work/drawago/export.png \
         --tool-version "hosted (no version shown)" --route "Official remote MCP https://mcp.drawago.com/mcp, X-Api-Key" \
         --settings "get_canvas_screenshot output=url, scale 2" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who ran it, when, how>"

4. `python3 scripts/bench.py build && python3 scripts/bench.py check`. The canvas stays in your Drawago account; delete it there if not wanted.

## Harness used

Kiro, KiroCrew worker session, through `mcp_client.py`. User-level Kiro config (not tested), in `~/.kiro/settings/mcp.json`:

    { "mcpServers": { "drawago": { "url": "https://mcp.drawago.com/mcp", "headers": { "X-Api-Key": "${DRAWAGO_API_KEY}" } } } }

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** connect the same remote MCP in Claude Code, Codex or Kiro with the header above, do the host step there, and set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** import with `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. Drawago has no official skill; none used.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
