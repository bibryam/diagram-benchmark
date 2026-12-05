# Lucidchart: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://github.com/lucidsoftware/lucid-mcp-server, https://help.lucid.co/hc/en-us/articles/42578801807508-Integrate-Lucid-with-AI-tools-using-the-Lucid-MCP-server

| Question | Answer |
|---|---|
| Edition | Lucid MCP server for Lucidchart. Plans Free, Individual, Team, Enterprise. Not FedRAMP. |
| MCP address | `https://mcp.lucid.app/mcp`, Streamable HTTP. Also `/mcp/readonly` and `/mcp/repositories`. |
| Auth | Interactive OAuth 2.0 (DCR or CIMD) in the browser. API key auth only on Team and Enterprise (key from the Lucid developer portal). |
| Create | "Create diagrams from a natural-language prompt"; edit shapes; PlantUML sequence diagrams. |
| Export | "Export documents as PNG". No SVG listed. |
| Admin | On Team/Enterprise an admin must enable MCP access first. |
| Plugins | Claude `lucid@claude-plugins-official`; Cursor `/add-plugin lucid`; skills in the repo `/skills`. |

## Verified by probing (no credentials)

- `POST https://mcp.lucid.app/mcp` `initialize` with no auth: HTTP 401. No account-free route.

## Owner must do

- Sign in once via OAuth when the MCP connects (a free account works).

## How to run later

1. Kiro `mcp.json`: `"lucid": { "type": "http", "url": "https://mcp.lucid.app/mcp" }`. Not tested.
2. Ask with the exact `PROMPT.md`: "Create a diagram in Lucid ...". Lucid's own AI draws it (prompt-to-diagram), not the host with primitives.
3. Export as PNG through the MCP.

## Not checked

- Free plan document and AI limits.
- Exact tool names (the docs list actions, not tool names).
