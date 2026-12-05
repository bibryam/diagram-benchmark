# FigJam: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://help.figma.com/hc/en-us/articles/32132100833559, https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/, https://www.figma.com/pricing/

| Question | Answer |
|---|---|
| Edition | Figma remote MCP server, used with FigJam files. Plans Starter (free), Professional, Organization, Enterprise. |
| MCP address | `https://mcp.figma.com/mcp`, HTTP |
| Auth | Sign in with Figma in the browser, then Allow access. No API key route found. |
| Create | `generate_diagram` (remote only): a FigJam diagram from a description or Mermaid. Types: flowchart, Gantt, state, sequence, architecture, ERD. `create_new_file` makes a blank FigJam. `use_figma` + skill `figma-use-figjam` edit boards. |
| Export | `download_assets` (supports FigJam): PNG, JPG, SVG or PDF, up to 20 nodes per call. `get_screenshot`: PNG only. |
| Cost | Starter: 20 MCP tool calls per month, 500 AI credits/month. Professional: 200 calls/day. |

## Verified by probing (no credentials)

- `POST https://mcp.figma.com/mcp` `initialize` with no auth: HTTP 401. No account-free route.

## Owner must do

- Sign in once via OAuth when the Figma MCP connects. A free Starter account works, but only 20 tool calls a month.

## How to run later

1. Connect the remote server (not the desktop one: `generate_diagram` is remote only).
2. Ask: "Create the diagram below using the Figma MCP generate_diagram tool" + exact `PROMPT.md`.
3. `download_assets` the result as PNG and SVG.
4. Budget: about 3-5 tool calls per run on Starter's 20 a month.

## Not checked

- Whether `generate_diagram` uses AI credits.
- How `generate_diagram` chooses a layout (it may go through Mermaid).
