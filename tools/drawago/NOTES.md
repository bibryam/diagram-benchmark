# Drawago: setup, verified facts and status

Status on 2026-12-05: **no run yet. Blocked on the API key.** No key was available to this session, so no drawing was made. No result is shown and none is invented.

## Verified from official docs (public, read 2026-12-05)

Sources: https://drawago.com/llms.txt, https://drawago.com/en/agents/, https://drawago.com/en/legal/terms/

| Question | Answer |
|---|---|
| Edition and plan | Hosted web whiteboard. Docs say "Drawago is free", connecting agents included. "Separate plans for large teams may appear in the future." |
| Cost per run | No credits or paid tier are mentioned. Terms 3.2: "provided free of charge". A run should cost nothing. Not tested. |
| MCP address | `https://mcp.drawago.com/mcp`, Streamable HTTP, no trailing slash |
| Key header | `X-Api-Key: <key>`. The raw key. **Not** `Authorization: Bearer`. |
| Where the owner makes a key | Drawago app, "AI Agents" (top bar), "CLI and editors" tab, enter a label, "CREATE KEY". It is shown once. |
| Other sign-in | OAuth, for apps like Claude and ChatGPT. Not used here. |
| What the agent can do (docs, in words) | Create canvases. Draw "a whole diagram in one call: shapes, text, arrows bound to shapes". Read the canvas, including "take a screenshot of the canvas" and "check the layout". Edit, save versions. |
| Can it create AND export? | Create: yes, per docs. Export: the docs only name a canvas screenshot and share links. Whether that gives a downloadable image is **not verified**. Exact tool names are **not verified**. |
| Rate limit | Response header on the endpoint: `x-ratelimit-limit: 300`. |

Checked live without a key: `POST https://mcp.drawago.com/mcp` returns HTTP 401, body `{"error":"missing API key"}`, and `www-authenticate: Bearer resource_metadata=...`. That is the OAuth hint. The key route uses `X-Api-Key` per the docs. This 401 confirms the endpoint is up and a key is needed.

Note: the owner's request suggested `Bearer ${DRAWAGO_API_KEY}`. Drawago's own config snippets use `X-Api-Key` with no `Bearer`, so that is what is documented below. Not yet tested with a real key.

## What the owner does (about 3 minutes)

1. In Drawago, create an API key (steps above). Copy it once.
2. Put it in one of these. Do not paste it in chat.
   - `.env.local`: set the line `DRAWAGO_API_KEY=<key>`. The file exists with an empty value, is git-ignored and is `chmod 600`.
   - Or the environment variable `DRAWAGO_API_KEY`.
   - Or the file `~/.config/diagram-benchmark/drawago.key` (`mkdir -p ~/.config/diagram-benchmark`, write the key, `chmod 600`).
3. Tell the agent the key is ready.

The runner reads in this order: environment variable, `.env.local`, then the key file. It never prints or saves the value.

## The Kiro way (user level, not in the repo)

Edit `~/.kiro/settings/mcp.json`:

    {
      "mcpServers": {
        "drawago": {
          "url": "https://mcp.drawago.com/mcp",
          "headers": { "X-Api-Key": "${DRAWAGO_API_KEY}" }
        }
      }
    }

Then add `DRAWAGO_API_KEY` to Settings, "Mcp Approved Env Vars". Kiro expands only approved variables. The variable must exist in the environment Kiro starts from. Not tested here. Use `X-Api-Key`, not `Bearer`, as Drawago documents.

## Run rules for this tool

- Fresh session. Exact `PROMPT.md` prompt, once. Keep the first completed drawing. No corrections or rerolls.
- Workflow to record: the host agent calls Drawago tools directly (primitives, "draw a whole diagram in one call"). Drawago has no documented prompt-to-diagram tool of its own. Confirm from `tools/list`.
- If export fails, retry the export from the same canvas. Look at the real exported image. Never show another renderer's image as Drawago's.
- Record failures as they happened. No invented scores.

Helper, ready now: `tools/drawago/mcp_client.py`

    python3 tools/drawago/mcp_client.py list --log results/drawago/<run-id>
    python3 tools/drawago/mcp_client.py call <tool-name> '<json arguments>' --log results/drawago/<run-id>

It sends `X-Api-Key`, scrubs the key value from the saved `mcp-calls.json`, and never stores the header. Checked offline only: key order (env var wins over `.env.local`), the empty placeholder, scrubbing with a fake key, and a clean failure with no key. Not checked against the live server with a key.

After `list`, a `tools/drawago/adapter.py` is still to write, once the real tool names are known. Then record the run with `python3 scripts/bench.py import drawago ... --tool-version "hosted (build unknown)" --harness Kiro --harness-version ... --model ... --route ... --settings ...`, then `build` and `check`.

## Not checked

Tool names, export format, real cost, and whether the key header works. All need the key.
