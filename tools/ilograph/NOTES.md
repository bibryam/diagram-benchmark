# Ilograph notes

- Edition: Ilograph Desktop 2.4.8, macOS arm64 DMG from https://www.ilograph.com/desktop/ (read 2026-12-05).
- Cost and account: Desktop has a "14-day free trial. No registration required." (text in the app's own license window, `license.html`). After the trial it is $11.99/month billed yearly or $14.99 monthly (https://www.ilograph.com/pricing.html). The license window showed "Free trial in progress, 14 days left" on first launch. No account, email or key was entered.
- Export: Desktop has File > "Export to Image..." (PNG or JPEG, the app captures its own window) and File > "Export..." (self-contained HTML). On the web app, HTML export needs Ilograph Pro (paid), and saving needs an account (https://www.ilograph.com/docs/editing/tutorial/). The Export API (https://www.ilograph.com/export-api/) needs a vendor-issued trial on request.
- MCP: none official. Agent skill: https://github.com/ilograph/skills (`/generate-ilograph`, `/update-ilograph`). It writes `ilograph.yaml` sequence diagrams of a codebase and does not render or export. It was not used here because it does not fit this task.
- Route used: host agent writes Ilograph YAML (spec: https://www.ilograph.com/docs/spec/). `drive.mjs` starts Ilograph Desktop with Playwright's Electron driver (`playwright-core`), opens the file with File > Open, then calls File > Export to Image... with the save dialog answered by a path. Workflow: "agent via desktop app automation".
- Setup (all inside `tools/ilograph/`, gitignored folders):
  1. `curl -L -o bin/ilograph.dmg "https://www.ilograph.com/desktop/release/Ilograph%20Desktop-2.4.8-arm64.dmg"`
  2. `hdiutil attach -nobrowse -readonly -mountpoint bin/mnt bin/ilograph.dmg && cp -R "bin/mnt/Ilograph Desktop.app" bin/ && hdiutil detach bin/mnt` (no install into /Applications)
  3. `npm install` (installs playwright-core into `node_modules/`)
- Run: `python3 scripts/bench.py run ilograph --source FILE.ilograph`
- Sandbox note: inside the agent's macOS sandbox, Electron failed with "sandbox initialization failed: Operation not permitted". `drive.mjs` passes `--no-sandbox` to the app (Chromium's own renderer sandbox). The agent sandbox was not changed. Same flag the Mermaid run used for headless Chrome.
- Quirk: a file path given on the command line is ignored; the app opens its demo diagram. The first export attempt therefore exported the demo and was discarded. Open the file through File > Open (as `drive.mjs` now does).
- The PNG includes the app's YAML editor pane and notes pane. That is the app's own export.
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG 3024x1832. See run.json notes.
- Not measured: time, cost. Model id unknown. HTML export not tried. The trial ends 14 days after first launch on this machine.
