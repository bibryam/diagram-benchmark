# Whimsical: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://github.com/WhimsicalCode/mcp-server-guide, https://whimsical.com/learn/integrations/mcp

| Question | Answer |
|---|---|
| Edition | Whimsical hosted, remote MCP (official, registry name `com.whimsical/mcp`). |
| MCP address | `https://mcp.whimsical.com/mcp`, Streamable HTTP |
| Auth | OAuth 2.1 with PKCE. No API key. Must be editor or admin in the workspace to create. |
| Create | `create_file`, then `add_board_content` (flowchart, mind map, sequence, sticky notes, table, wireframe); `edit`, `auto_layout`. `how_to` gives syntax guides. |
| Export | `fetch` can return a PNG snapshot of a board. No SVG export listed. |
| Cost | Every tool works on Free: up to 50 board objects a month. Paid: no limit. 300 requests/min, 3,600/hour. |

## Verified by probing (no credentials)

- `POST https://mcp.whimsical.com/mcp` `initialize` with no auth: HTTP 401 "Missing Bearer token". No account-free route.

## Owner must do

- Sign in once via OAuth when the MCP connects (free account).

## How to run later

1. Kiro `mcp.json`: `{ "mcpServers": { "whimsical": { "url": "https://mcp.whimsical.com/mcp" } } }`. Not tested.
2. Host agent: `how_to`, `create_file`, `add_board_content` with the exact `PROMPT.md`.
3. `fetch` the board as PNG; save as `export.png`.

## Risk

- The free cap is 50 board objects a month. This diagram has about 30-45 objects (nodes, groups, arrows). One run may fit; a retry may not. How Whimsical counts objects was not checked.
