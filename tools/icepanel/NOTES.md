# IcePanel: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://docs.icepanel.io/integrations/mcp-server, https://icepanel.io/pricing

| Question | Answer |
|---|---|
| Edition | IcePanel hosted. "MCP server is only available on paid plans." Growth $40/editor/month (annual), Scale $80. |
| MCP address | `https://mcp.icepanel.io/mcp`, streamable HTTP |
| Auth | OAuth browser sign-in, pick a landscape, Allow. Unauthenticated call wants `Bearer <token>`. |
| Create | Write tools: model objects, connections, diagram contents, ADRs. Write is off by default: turn on "OAuth write access" in AI settings. |
| Export | No export tool listed for the MCP. Pricing lists an Export API by plan. |
| Not supported | Drafts, versions, comments tools. |

## Verified by probing (no credentials)

- `POST https://mcp.icepanel.io/mcp` `initialize` with no auth: HTTP 401. No account-free route.

## Owner must do

1. Decide on spend: a paid plan is needed (Growth, $40/editor/month annual).
2. In IcePanel AI settings, turn on OAuth write access.
3. Sign in once via OAuth when the MCP connects and pick a landscape.

## How to run later

- Host agent creates C4 model objects (systems, apps) and connections, then diagram contents, from `PROMPT.md`.
- Export by hand from IcePanel, or via the Export API (not read).

## Fit note

- IcePanel is C4-model based. Kubernetes parts become model objects; there are no Kubernetes shapes known from docs.
