# tldraw notes

- Edition used: tldraw SDK 5.7.0, the open-source npm package `tldraw` (newest on npm, read 2026-12-05), run locally in headless Chromium.
- Licence and cost: "Without a valid key, the SDK runs in development mode only." Development means not HTTPS, or a localhost/loopback host, or NODE_ENV not production (https://tldraw.dev/sdk-features/license-key, https://tldraw.dev/community/license). This run serves the page on http://127.0.0.1 with NODE_ENV development, so no key, account or payment is needed. No watermark appeared in the export.
- Export API: `editor.getSvgString(ids, opts)` and `editor.toImage(ids, { format: 'png' })` (https://tldraw.dev/sdk-features/image-export). The SVG and PNG come from tldraw's own export pipeline in the browser. This is tldraw's own renderer, not another one.
- Official MCP (https://mcp.tldraw.com/): connects to "the files you can access on tldraw.com" and needs sign-in. A probe returned `401` with `www-authenticate: Bearer ... scope="openid profile email offline_access"`. Not used. To use it the owner must sign in to tldraw.com via OAuth in a browser and give the MCP a file link. The older "MCP App" (https://tldraw.dev/blog/tldraw-mcp-app) shows its canvas inside a host chat UI (Cursor first); Kiro has no such view.
- Route used: host agent writes `source.js` with tldraw editor API calls (`createShape` for geo, text and arrow shapes; `createBinding` to bind arrows to boxes). `drive.mjs` bundles the stock `<Tldraw />` with esbuild, serves it on 127.0.0.1, opens it in Playwright Chromium, runs the source once in `onMount`, then exports. Workflow: "agent via SDK".
- Setup (inside `tools/tldraw/`, `node_modules/` is gitignored): `npm install` (tldraw 5.7.0, react 19, esbuild, playwright-core 1.65.2). Playwright Chromium 1255 must be in Playwright's browser cache (`npx playwright-core install chromium`). esbuild's postinstall script was skipped by npm; the binary from `@esbuild/darwin-arm64` worked anyway.
- Run: `python3 scripts/bench.py run tldraw --source FILE.js` (adapter calls `node drive.mjs`).
- Sandbox note: Chromium starts with `--no-sandbox` (its own sandbox cannot start inside the agent's macOS sandbox). The agent sandbox was not changed.
- Fonts: tldraw fetches its default fonts and icons from its CDN at runtime, so the run needs network access.
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG 3068x2368, SVG 1534x1184. `snapshot.json` is `editor.getSnapshot()` of the same canvas. See run.json notes.
- Not measured: time, cost. Model id unknown.
