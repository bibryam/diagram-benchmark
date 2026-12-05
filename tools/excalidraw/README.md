# Excalidraw (open source MCP App)

Edition: excalidraw/excalidraw-mcp v0.3.2 (MIT), remote server https://mcp.excalidraw.com/mcp. No account, no cost. Plus not used.
Docs: https://github.com/excalidraw/excalidraw-mcp (read 2026-12-05).

## Setup
Remote: add `https://mcp.excalidraw.com` as a custom MCP connector in an MCP Apps host.
Local: clone the repo, run `pnpm install && pnpm run build`, then `node dist/index.js --stdio`.

## What this run did
1. `python3 mcp.py read_me` (tools/call over HTTP) read the element format.
2. `python3 make_elements.py` wrote the elements (host agent's layout), then `python3 mcp.py create_view create_view.args.json create_view.out.json`.
3. `python3 mcp.py read_checkpoint rc.json` read the stored drawing back.
4. Preview: `render-harness/dev2.tsx` goes in `src/` and `index-dev2.html` in the root of the cloned repo, with elements.json in the root. Run `npx vite --config vite.config.dev.ts --port 5199`, then take a headless Chrome screenshot of /index-dev2.html at 1600x1200. This uses the repo's own dev mock host. It is not an MCP export.

`mcp.py` is a 20-line JSON-RPC client. It needs only python3.
