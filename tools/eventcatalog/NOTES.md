# EventCatalog notes (checked 2026-12-05)

## Official route used
| Part | What | Account |
|---|---|---|
| Catalog | `npx @eventcatalog/create-eventcatalog@latest catalog --empty ...` (create-eventcatalog 4.6.3, @eventcatalog/core 5.21.1, npm latest on 2026-12-05) | none |
| Server | `npm run dev` (`eventcatalog dev`), Studio on by default in dev; `output: 'server'` set in eventcatalog.config.js (MCP needs server output) | none |
| MCP | Built-in server at `http://localhost:3001/docs/mcp`, Streamable HTTP, no auth, serverInfo "EventCatalog MCP Server" 1.3.0 | none |
| Draw | Host agent (Kiro) calls createCanvas, addToCanvas, layoutCanvas via `tools/eventcatalog/mcp_call.py` | none |
| Export | Studio canvas menu "Export image…" (PNG) and "Save to file…" (.eventcatalog), clicked in headless Chromium by `tools/eventcatalog/export_ui.mjs` (Playwright 1.65.2) | none |

Docs: https://www.eventcatalog.dev/docs/development/studio/reference , https://www.eventcatalog.dev/docs/development/studio/connect-your-agent , https://www.eventcatalog.dev/docs/development/getting-started/installation

## Verified by running
- tools/list (39 tools) includes canvas tools: openCanvas, getCanvasView, getCanvasCatalog, syncCanvas, listCanvases, createCanvas, getCanvas, setCanvasStatus, addToCanvas, updateCanvasNode, connectCanvasNodes, removeFromCanvas, layoutCanvas, commentOnCanvas, replyToCanvasComment, resolveCanvasComment.
- addToCanvas accepts new components (domain, system, service, data, entity, actor), nested groups (parent), and edges with own labels in one call.
- No MCP tool exports an image. Export is UI only. "Export image…" downloads a PNG at once (no dialog). No SVG export in the menu.
- Export PNG carries a "Made with EventCatalog · eventcatalog.dev" badge and uses the dark theme.
- Canvas storage in dev is in memory; the canvas is gone when the dev server stops. The .eventcatalog file from "Save to file…" is the kept source.

## Limits seen
- Only EventCatalog shapes. Kubernetes parts are mapped to Actor/Domain/System/Service/Data/Entity. Each box shows a `v0.0.1` tag and a type badge.
- Entity nodes get placeholder fields (`id`, `createdAt string`) the agent did not ask for.
- The dev server prints a Business Source License / 60-day trial notice. No account or key was asked for.

## Not verified
- Licence terms for exported images (no statement found).
- Whether Studio works the same in a production build (`eventcatalog start`).
- Studio "Draw with AI" (not used; it is a separate in-product AI route).
- Cost: local, nothing paid; time of export step not measured.

## Reproduce
1. Scaffold into `tools/eventcatalog/work/catalog` (gitignored) with the command above; set `output: 'server'`.
2. `npm run dev` in the catalog folder (port 3001).
3. `python3 tools/eventcatalog/mcp_call.py <tool> <args.json>` for each call in `results/eventcatalog/agent-20261205-01/mcp-calls.json`.
4. Edit the canvas URL in `export_ui.mjs`, `npm install playwright` next to it, then `node export_ui.mjs save`.
