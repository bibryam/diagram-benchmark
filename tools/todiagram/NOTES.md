# ToDiagram: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in, no key used.

## Verified from official docs (read 2026-12-05)

Sources: https://todiagram.com/mcp, https://todiagram.com/docs/api

| Question | Answer |
|---|---|
| Edition | ToDiagram hosted. Plans Free and Pro. |
| MCP address | `https://mcp.todiagram.com/mcp` |
| MCP auth | OAuth browser sign-in with a ToDiagram account. "No API key". The client must support CIMD. |
| Create | `generateSystemDiagram` (architecture, an icon on each service), also Code, Data and Mermaid generators. `searchIcons` finds icons. |
| Save | `saveDiagram` makes a private document with an editor link. |
| Export | Docs name export only in the editor (PNG, JPEG, SVG). No MCP or REST export call is documented. |
| REST API | `/api/documents` creates and reads documents. `Authorization: Bearer <key>`. |
| Cost | Drawing in chat is free on every plan. Saved documents: Free 3, Pro 200. 60 requests/min. |

## Verified by probing (no credentials)

- `POST https://mcp.todiagram.com/mcp` `initialize` with no auth: HTTP 401 "Missing Authorization header". No account-free route.

## Owner must do

- Sign in once via OAuth when the MCP connects (free account).
- Optional, REST route: Account > API Keys > Create API Key, then add `TODIAGRAM_API_KEY=` to `.env.local` (chmod 600). One key per account.

## How to run later

1. Connect the MCP, sign in.
2. Ask with the exact `PROMPT.md`; the host should pick `generateSystemDiagram`.
3. `saveDiagram` (uses 1 of 3 free documents), open the editor link, export PNG/SVG.
4. Check first whether the MCP reply already carries an image. If yes, use it as the export.

## Not checked

- Whether Kiro supports CIMD sign-in for this server.
- Whether the MCP reply includes an image.
