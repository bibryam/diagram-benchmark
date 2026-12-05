# Miro: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://developers.miro.com/docs/miro-mcp, https://developers.miro.com/docs/miro-mcp-tools, https://developers.miro.com/docs/mcp-usage-and-daily-limits, https://developers.miro.com/docs/connecting-miro-mcp-to-ai-coding-tools

| Question | Answer |
|---|---|
| Edition | Miro MCP Server (official, remote). "Works for all Miro plans, even free teams." |
| MCP address | `https://mcp.miro.com/`, HTTP |
| Auth | OAuth 2.1 with dynamic client registration. Browser sign-in, then pick a team. |
| Create | `board_create`, `board_create_format` (diagram and more), `canvas_create_from_svg` (items from Miro's canvas-composer SVG DSL; get the spec with `canvas_get_canvas_composer_skill`). Old `diagram_*` tools were removed. |
| Export | No board image export tool listed. `canvas_read_as_svg` returns Miro's SVG DSL, not a rendered picture. `board_show` is an interactive preview. |
| Cost | Free: 100 MCP tool calls per day. Starter 500, Business 2,000, Enterprise 10,000. |
| Kiro | Kiro Power `miro-codegen`, or manual `mcp.json` with `"url": "https://mcp.miro.com/"`. |

## Verified by probing (no credentials)

- `POST https://mcp.miro.com/` `initialize` with no auth: HTTP 401. No account-free route.

## Owner must do

- Sign in once via OAuth when the MCP connects and pick a team (free works).
- Export the board image by hand in the Miro UI after the run, unless a tool export is found.

## How to run later

1. Connect, call `canvas_get_canvas_composer_skill` once.
2. `board_create`, then `canvas_create_from_svg` (or `board_create_format` diagram) with the exact `PROMPT.md`.
3. Export PNG from the board in the Miro UI. Record it as a manual export.

## Not checked

- Whether `canvas_read_as_svg` output renders as a fair image by itself.
- Miro REST API board export (not read).
