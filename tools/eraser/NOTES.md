# Eraser: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in, no key used.

## Verified from official docs (read 2026-12-05)

Sources: https://docs.eraser.io/mcp, https://www.eraser.io/pricing

| Question | Answer |
|---|---|
| Edition | Eraser hosted. Remote MCP, plus a local npm MCP `@eraserlabs/eraser-mcp` with a smaller tool set. |
| MCP address | `https://app.eraser.io/api/mcp`, HTTP transport |
| Auth | OAuth browser sign-in (default), or API key as `Authorization: Bearer <key>`. Local server reads env `ERASER_API_KEY`. |
| Create | `create_diagram` (AI, from a prompt) or `manually_create_diagram` (your own Eraser diagram code, no AI) |
| Export | `export_diagram`: PNG, JPEG, SVG, PDF, draw.io, Visio, PowerPoint, BPMN |
| Cost | MCP is free, with the same limits as in-app use. Free plan: 3 files, 3 AI credits. AI calls use credits. API key calls use team credits. |

## Verified by probing (no credentials)

- `POST https://app.eraser.io/api/mcp` `initialize` with no auth: HTTP 401. No account-free route.

## Owner must do one of

1. OAuth: connect the MCP and sign in once in the browser.
2. API key: create it in Eraser account settings, then add `ERASER_API_KEY=` to `.env.local` (git-ignored, chmod 600). Never paste it in chat.

## How to run later

- Kiro, `~/.kiro/settings/mcp.json` (from Eraser docs):

      { "mcpServers": { "eraser": { "url": "https://app.eraser.io/api/mcp", "type": "http" } } }

  With a key, add `"headers": { "Authorization": "Bearer ${ERASER_API_KEY}" }`. Not tested.
- Run: `create_diagram` with the exact `PROMPT.md` text, once. Then `export_diagram` as PNG (and SVG).
- Free plan has 3 AI credits. One `create_diagram` call should fit; credits per call are not stated.

## Not checked

- How many credits one `create_diagram` costs.
- Whether `manually_create_diagram` is free of AI credits (docs say it uses no AI; credit use not stated).
