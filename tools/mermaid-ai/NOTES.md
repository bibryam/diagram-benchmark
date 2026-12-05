# Mermaid AI: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in, no key used.

Mermaid AI (Mermaid Chart, commercial, hosted) is a different product from open-source Mermaid. Open-source Mermaid is already tested as `mermaid` (local CLI). This entry is only the hosted product.

## Verified from official docs (read 2026-12-05)

Sources: https://mermaid.ai/docs/ai/mcp-server, https://mermaid.ai/docs/guides/mermaid-api-skill, https://mermaid.ai/pricing

| Question | Answer |
|---|---|
| Edition | Mermaid AI / Mermaid Chart hosted. Plans: Basic (free), Plus, Premium, Enterprise. |
| MCP address | `https://mcp.mermaid.ai/mcp` (`"type": "http"`), or `https://mcp.mermaid.ai/sse` |
| MCP auth | Every call needs a login. OAuth 2.1 with DCR in the browser, or a Mermaid token in the `Authorization` header. Free Basic account works. |
| MCP create/export | Host agent writes Mermaid. `validate_and_render_mermaid_diagram` returns PNG and SVG plus a playground link. `create_mermaid_chart_diagram` stores it. |
| API | `https://api.mermaid.ai` (beta). `Authorization: Bearer <key>` or env `MERMAID_API_KEY`. `/v2/generate` = AI prompt to diagram; `/v1/render` = SVG/PNG/PDF. |
| API cost | validate 1 credit, render 5, generate 25 per diagram (30 with render). Plus 300 AI credits, Premium 2,000. Basic allowance not stated. |

## Verified by probing (no credentials)

- `POST https://mcp.mermaid.ai/mcp` `initialize` with no auth: HTTP 401 "Authentication required". No account-free route.

## Two ways to test, and what each measures

- **MCP route:** the host agent writes the Mermaid; Mermaid AI only renders. This is close to the existing `mermaid` run, but rendered by the hosted service.
- **API generate route:** Mermaid AI's own model writes the diagram (`/v2/generate`). This is the real "Mermaid AI" test. Needs 25-30 credits.

## Owner must do

- MCP: sign in once via OAuth when it connects (free Basic account).
- API: create a key in the Mermaid API console, add `MERMAID_API_KEY=` to `.env.local` (chmod 600). Docs say to type it in your own terminal, not through the agent.

## Not checked

- Basic plan AI credit allowance, so whether `/v2/generate` works free.
