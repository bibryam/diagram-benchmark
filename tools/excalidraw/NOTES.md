# Excalidraw: verified facts and limits (2026-12-05)

| Question | Answer | Source |
|---|---|---|
| Edition | Open source excalidraw-mcp v0.3.2, MIT | package.json, README |
| Live server | `initialize` ok, server name Excalidraw 1.0.0, protocol 2025-06-18, no auth | own call |
| Tools (tools/list) | read_me, create_view, export_to_excalidraw, save_checkpoint, read_checkpoint | own call |
| Visible to the model | read_me, create_view. The other three have `visibility: ["app"]` (widget only) | tools/list, src/server.ts |
| create_view | Takes a JSON string of elements, stores a checkpoint, returns text and checkpoint id. No image. | own call, src/server.ts |
| Create | Yes | |
| Export .excalidraw / PNG / SVG | **No tool does this.** The widget draws SVG in the host. export_to_excalidraw uploads to json.excalidraw.com and returns a share URL. Not used (public upload). | src/server.ts, src/mcp-app.tsx |
| Needs UI host | Yes, to see anything. Kiro has no MCP Apps host. | README |

## Result
Generation worked. File export through the MCP failed by design (no such tool). Export status is `failed`, with no PNG/SVG from the MCP.

`results/excalidraw/agent-20261205-01/preview.png` was made by running the repo's own widget code in a mock host built from its dev entry. It is not an MCP output, and a real host was not tested. The mock host's three dev buttons show at bottom right. `widget-render.svg` is the widget's SVG taken from the page DOM; it was not opened separately.

`source.elements.json` is the exact input sent to create_view. It uses the label shortcut, so it is NOT a loadable .excalidraw file. No real .excalidraw file was produced.

Not measured: time, cost (free server), model id, Kiro version. Not tested: local stdio server, any real MCP Apps host, the share-link upload.

## Run agent-claude-20261205-01 (Claude Code, 2026-12-05)
Claude Code 2.1.337 with claude-fable-5-2 drew through the same remote MCP (one create_view, first drawing kept). It then exported through a stand-in page: Excalidraw's own library (@excalidraw/excalidraw 0.18.0 from esm.sh) in Playwright WebKit, calling exportToSvg and exportToBlob. This is not the MCP widget. The first two export tries failed (Chromium not installed, then Chrome for Testing crashed). The appended system prompt and both export prompts were written by the Kiro worker and are saved in the run folder. Cost $3.32 at list price (cumulative total_cost_usd of the resumed session), 374 s wall time. Details: `results/excalidraw/agent-claude-20261205-01/run.json`.
