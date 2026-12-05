# Drawago: setup, verified facts and first run

Status on 2026-12-05: **first run done.** Run folder: [results/drawago/agent-20261205-01/](../../results/drawago/agent-20261205-01/). Generation: success. Export: success on the first try (no retry needed). The image was opened and looked at.

## Verified from official docs (public, read 2026-12-05)

Sources: https://drawago.com/llms.txt, https://drawago.com/en/agents/, https://drawago.com/en/legal/terms/

| Question | Answer |
|---|---|
| Edition and plan | Hosted web whiteboard. Docs: "Drawago is free", agents included. Plans for large teams "may appear in the future". |
| Cost per run | Docs and terms mention no credits. Terms 3.2: "free of charge". No charge was seen. Not measured. |
| MCP address | `https://mcp.drawago.com/mcp`, Streamable HTTP |
| Key header | `X-Api-Key: <key>`, the raw key. Confirmed by use: it works. `Bearer` is not used. |
| Key creation | Drawago app, "AI Agents", "CLI and editors" tab, "CREATE KEY". Shown once. |

## Verified by running

- `tools/list` returns 48 tools (names in the run folder: `tools-list.json`).
- There is **no prompt-to-diagram tool**. The host agent draws with primitives. So the workflow is "host agent operates primitives", and it is recorded that way.
- Create: `get_agent_context`, `canvas_write` (action `create`), `draw_skeleton` (shapes, text, bound arrows in one call).
- Export: `get_canvas_screenshot` renders a PNG. With `output=url` it returns a link that expires in 10 minutes. With scale 2 the server clamped the long edge to about 1600 px (got 1601 x 1037). There is no SVG export in the tool list.
- Rate limit header on the endpoint: 300.
- Cloudflare blocked the default Python user agent (HTTP 403, error 1010). The client now sends the user agent `diagram-benchmark/1`. After that, calls worked.

## The run

- Fresh drawing on a new canvas in the owner's existing project "My first project". The canvas stays in the owner's Drawago account (id in `run.json` notes). Delete it there if not wanted.
- Prompt: exact `PROMPT.md` (`kubernetes-v1`), once. One `draw_skeleton` call with 42 elements. Exact input: `source.json`. No correction, no second draw.
- Export: `export.png`, downloaded from the link Drawago returned. It is Drawago's own image, unedited.
- Host: Kiro (KiroCrew 0.15.0-rc.3), model unknown (Auto). The host session had read the benchmark brief before drawing.
- Faults seen in the image (host observations, not scores): the "starts containers" label hides its arrow; "watches Pods" arrows cross the Worker node titles; arrow labels are small; the scheduler arrow says only "assigns node".
- Time and cost: not measured.

## Not complete, said plainly

- **The per-call log is empty.** A bug in my run script dropped the entries. `mcp-calls.json` says so and lists the calls made. They were not repeated just to rebuild the log. The key header was never saved anywhere.
- Checked that the key value appears only in `.env.local`: not in any repo file, git history, or temporary working files.
- No human review or scores exist.
- Hosted Drawago has no shown version or build, so the run says "hosted (no version or build shown)".
- No `adapter.py` for `bench.py run`. The run was recorded by hand. Fine for a hosted tool with no one-step route.

## How to repeat

1. Put the key in `.env.local` as `DRAWAGO_API_KEY=` (git-ignored, chmod 600). Order read: environment variable, `.env.local`, then `~/.config/diagram-benchmark/drawago.key`. Never paste a key in chat.
2. List tools: `python3 tools/drawago/mcp_client.py list --log <dir>`
3. Call one tool: `python3 tools/drawago/mcp_client.py call <name> '<json>' --log <dir>`
   The client scrubs the key and account email from saved logs. Output is cut at 20000 characters, so read big replies from the saved log. A second call with the same `--log` replaces the log, so keep one log per call or merge them.

## The Kiro way (user level, not in the repo)

`~/.kiro/settings/mcp.json`:

    {
      "mcpServers": {
        "drawago": {
          "url": "https://mcp.drawago.com/mcp",
          "headers": { "X-Api-Key": "${DRAWAGO_API_KEY}" }
        }
      }
    }

Add `DRAWAGO_API_KEY` to Settings, "Mcp Approved Env Vars". Not tested here. The header is `X-Api-Key` with the raw key, not `Bearer`.
