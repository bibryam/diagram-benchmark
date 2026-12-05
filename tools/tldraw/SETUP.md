# tldraw: setup to repeat or vary this test

Recorded run: [results/tldraw/agent-20261205-01](../../results/tldraw/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: install and render were re-run on 2026-12-05 in a scratch copy of the repo (`npm ci`, `npx playwright-core install chromium`, then `bench.py run tldraw --source results/tldraw/agent-20261205-01/source.js --repeat`, success). The host step was not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Node and npm | Node v26.12.0 | system | owner |
| tldraw SDK, react, esbuild, playwright-core | tldraw 5.7.0, react 19.3.1, esbuild ^0.28.2, playwright-core ^1.65.2 (locked in `package-lock.json`) | `cd tools/tldraw && npm ci` | anyone |
| Playwright Chromium | build 1255 | `cd tools/tldraw && npx playwright-core install chromium` (goes to the Playwright cache in your user folder) | anyone |
| Network | tldraw loads its fonts and icons from its CDN | | |

## Keys

None. Without a licence key the SDK runs in development mode, which covers `http://127.0.0.1`. No watermark appeared. The hosted tldraw MCP needs a tldraw.com sign-in and was not used.

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): fresh session, `PROMPT.md` once, agent writes `source.js`: calls to the tldraw editor API (`editor.createShape` for geo, text and arrow shapes, `editor.createBinding` to bind arrows), for example `work/k8s.js`. See the saved source for the shape it takes.
2. Render, export and record:

       python3 scripts/bench.py run tldraw --source work/k8s.js \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   The adapter runs `node drive.mjs`: esbuild bundles the stock `<Tldraw />` (`app/`), serves it on 127.0.0.1, opens it in headless Chromium (`--no-sandbox`), runs the source once in `onMount`, then saves `editor.getSvgString()` and `editor.toImage()` (PNG, pixel ratio 2, padding 32) and `editor.getSnapshot()`.
3. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

Re-render the saved drawing only: `--source results/tldraw/agent-20261205-01/source.js --repeat`.

## Harness used

Kiro, KiroCrew worker session. Not the tldraw MCP App (Kiro cannot show MCP App canvases).

## Change it

- **Different prompt:** `--prompt <version>`; give the host `prompts/<version>.md`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; pass `--model`, `--harness`, `--harness-version`, or `--host-cmd 'claude -p --append-system-prompt "Reply with only a JavaScript module whose default export is function draw(editor, tl) that draws with the tldraw editor API; tl has createShapeId and toRichText. One code block."'` (not re-run). That contract comes from `app/main.jsx`.
- **Add or swap a skill:** `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** `--repeat` makes a new run id and keeps old runs; without it, a run with the same prompt, configuration, skill, model and harness is skipped.
