# Diagram Benchmark

One Kubernetes prompt, drawn by different AI diagramming tools and skills.

## Try the prompt

Paste this into a fresh session of any diagramming tool or AI agent, once, with no follow-ups. The block is generated from the canonical file [PROMPT.md](PROMPT.md). Compare what you get with the results below.

<!-- prompt:start -->
Prompt version `kubernetes-v1`, SHA-256 `729feb2e18fe26d86f80437d6c27c76da8bfc7725c7ab75c35edee10e4923e45`. Canonical file: [PROMPT.md](PROMPT.md).

````text
Draw a Kubernetes architecture diagram for a software engineer who understands containers and is new to Kubernetes. Show what happens when a developer runs `kubectl apply -f deployment.yaml` for a Deployment with two replicas. Use one Pod on each worker as the example outcome.

Place kubectl outside the cluster. Inside the cluster, show the control plane and two worker nodes. In the control plane, include the API server, etcd, controller manager, and scheduler. On each worker, show a kubelet, a container runtime, and a Pod containing one application container.

Show these interactions:
- kubectl submits the Deployment to the API server. The API server reads and writes cluster state in etcd.
- Within the controller manager, the Deployment controller watches Deployments and creates a ReplicaSet. The ReplicaSet controller watches ReplicaSets and creates two Pod objects. Both controllers watch and write through the API server.
- The scheduler watches the API server for unassigned Pods and records a node assignment for each Pod through the API server.
- Each kubelet watches the API server for Pods assigned to its node and asks its local container runtime to start their containers.

Produce one diagram. Use short verb phrases to label interactions. Make it clear which components run on each node, which API objects each controller creates, and which container runs inside each Pod. Choose the layout and visual style yourself. Keep the diagram readable at a glance.
````
<!-- prompt:end -->

## Results

Each picture links to that run's folder (results/<tool>/<run-id>/), where the full-size exports, source and logs are. The first completed drawing per configuration is shown, mistakes included. Scores appear only where a human review exists.

<!-- gallery:start -->
Not shown (no export from the tool): [excalidraw agent-20261205-01](results/excalidraw/agent-20261205-01/). The MCP has no tool that returns a PNG, SVG or .excalidraw file. create_view only stores a checkpoint and the picture is drawn by a widget inside an MCP Apps host. export_to_excalidraw is widget-only and uploads to excalidraw.com for a share link (not used: public upload). The preview was produced outside the MCP by running the server repo's own widget code (src/mcp-app.tsx) in a mock host in headless Chrome.

### Archi

| &nbsp; |
|---|
| <a href="results/archi/agent-20261205-01/"><img src="results/archi/agent-20261205-01/export.png" width="700" alt="Archi, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/archi/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via CLI<br>Tool version: Archi 5.12.0 (official macOS Apple Silicon build, local)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (copied from the d2 run record, not re-read)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Archi CLI (no official MCP). Host agent writes Open Exchange XML; --xmlexchange.import, --saveModel, then the view PNG from --html.createReport.<br>Settings: Archi CLI defaults; HTML report view image (PNG); no jArchi or other plugins |

All attempts: [agent-20261205-01](results/archi/agent-20261205-01/run.json) (ok)

### Archify

| &nbsp; |
|---|
| <a href="results/archify/agent-20261205-01/"><img src="results/archify/agent-20261205-01/preview.png" width="700" alt="Archify, agent+skill run"></a> |
| **agent+skill** (skill: archify a6bc02e150bc12c9394433d16fb063d03a046769)<br>Run: [agent-20261205-01](results/archify/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent read SKILL.md, authoring-defaults.md, web-app example and architecture schema, wrote one native architecture JSON (candidate.json), then ran `node bin/archify.mjs finalize architecture candidate.json export.html --quality showcase --json`; static SVG made with bin/export-svg.mjs<br>Tool version: archify 3.3.4, commit a6bc02e150bc12c9394433d16fb063d03a046769 (main, 2026-12-05); Node v26.12.0; Google Chrome 158.0.8127.108 (macOS, headless, used by finalize browser-check and export-svg)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: unknown (not re-read in this session)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Agent skill (archify/SKILL.md) plus local Node CLI archify/bin/archify.mjs. No MCP. Loaded by reading the skill files from a git clone, not installed into the harness.<br>Settings: layout mode auto; quality showcase; light theme SVG; ARCHIFY_CHROME_NO_SANDBOX=1 for the retry; no explainer, story or code-analysis modes<br>Note: First finalize run: validate, deliver, check passed; browser-check failed with Chrome GPU process crash (sandbox). The same candidate.json was rerun with ARCHIFY_CHROME_NO_SANDBOX=1 and all four gates passed. Export HTML is the tool's native output. export.svg came from bin/export-svg.mjs (the tool's own static export, which drives headless Chrome). preview.png is a label-as-screenshot: headless Chrome screenshot of export.svg, not a tool export. |

All attempts: [agent-20261205-01](results/archify/agent-20261205-01/run.json) (ok)

### D2

| &nbsp; |
|---|
| <a href="results/d2/agent-20261205-01/"><img src="results/d2/agent-20261205-01/export.png" width="700" alt="D2, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/d2/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent wrote D2 source from the prompt, then the d2 MCP tools check and render produced the files<br>Tool version: d2 v0.10.1 (local)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (read from the installed app on 2026-12-05, after the run)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official MCP server built into the D2 CLI (d2 mcp) over stdio, called by tools/d2/adapter.py<br>Settings: elk layout; PNG longest side 2400 px; no skill; no optional settings changed |

All attempts: [agent-20261205-01](results/d2/agent-20261205-01/run.json) (ok)

### Diagrams (mingrammer)

| &nbsp; |
|---|
| <a href="results/diagrams/agent-20261205-01/"><img src="results/diagrams/agent-20261205-01/export.png" width="700" alt="Diagrams (mingrammer), agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/diagrams/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via CLI<br>Tool version: diagrams 0.25.1 (PyPI, venv); renders via dot - graphviz version 16.1.2 (20261121.0218)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (copied from the d2 run record, not re-read)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Python library (no official MCP). Host agent writes Python; the library builds a Graphviz graph and Graphviz dot renders the PNG.<br>Settings: direction LR; outformat png and dot; built-in k8s and onprem icons; no custom icons. The .dot file was not kept because it holds absolute local icon paths. |

All attempts: [agent-20261205-01](results/diagrams/agent-20261205-01/run.json) (ok)

### draw.io

| &nbsp; |
|---|
| <a href="results/drawio/agent-20261205-01/"><img src="results/drawio/agent-20261205-01/export.png" width="700" alt="draw.io, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/drawio/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent read the XML reference with get_drawio_reference, wrote draw.io XML from the prompt in one script, saved it with the create_drawio_file tool, then exported PNG and SVG with the draw.io Desktop CLI from that same file<br>Tool version: @drawio/mcp 1.14.0; draw.io Desktop 32.8.0<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: unknown (not read by this run)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official local MCP tool server @drawio/mcp over stdio (tools/drawio/mcp_client.py), plus official draw.io Desktop CLI for export. The hosted mcp.draw.io/mcp was not used.<br>Settings: No postLayout, no routing pass, no dark mode. Export: png scale 2, border 20, embedded diagram XML; svg border 20. Desktop run with --no-sandbox because the Electron sandbox failed in this environment. |

All attempts: [agent-20261205-01](results/drawio/agent-20261205-01/run.json) (ok)

### Drawago

| &nbsp; |
|---|
| <a href="results/drawago/agent-20261205-01/"><img src="results/drawago/agent-20261205-01/export.png" width="700" alt="Drawago, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/drawago/agent-20261205-01/) (details, source, logs)<br>Workflow: Primitives operated by the host agent: no prompt-to-diagram tool exists. The host agent called get_agent_context, canvas_write(create), then ONE draw_skeleton call with 42 elements, then get_canvas_screenshot for the export. No correction or second draw.<br>Tool version: hosted (no version or build shown by the server)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (read from the installed app on 2026-12-05)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official remote MCP https://mcp.drawago.com/mcp (Streamable HTTP), API key in header X-Api-Key, called by tools/drawago/mcp_client.py<br>Settings: get_canvas_screenshot output=url, scale 2 (server clamped to 1601x1037); canvas created in an existing project of the owner's personal workspace; library not used; no skill |

All attempts: [agent-20261205-01](results/drawago/agent-20261205-01/run.json) (ok)

### EventCatalog

| &nbsp; |
|---|
| <a href="results/eventcatalog/agent-20261205-01/"><img src="results/eventcatalog/agent-20261205-01/preview.png" width="700" alt="EventCatalog, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/eventcatalog/agent-20261205-01/) (details, source, logs)<br>Workflow: Primitives operated by the host agent: the host agent (Kiro) called the Studio canvas MCP tools over HTTP JSON-RPC: createCanvas (new blank canvas), ONE addToCanvas call with 24 new components (domain-group, system-groups, services, data, entities, actor) and 19 edges with its own labels, then ONE layoutCanvas as the tool description asks. No correction or second draw. Export: EventCatalog's own canvas menu 'Export image…' clicked in headless Chromium (Playwright); native source from the same menu's 'Save to file…'.<br>Tool version: @eventcatalog/core 5.21.1 (node_modules package.json; dev log 'eventcatalog v5.21.1'); MCP serverInfo 'EventCatalog MCP Server' 1.3.0; scaffolded with @eventcatalog/create-eventcatalog 4.6.3; Node v26.12.0; Playwright 1.65.2 Chromium headless<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (read with `kirocrew --version` in this run)<br>Model: claude-opus-5.5 (named in the KiroCrew session context and set as agent.model on 2026-12-05; the exact model id of the request was not shown to the run)<br>Route: Built-in EventCatalog MCP server at http://localhost:3001/docs/mcp (Streamable HTTP, no auth), Studio canvas tools, called by tools/eventcatalog/mcp_call.py. Export through the Studio web UI menu, driven by tools/eventcatalog/export_ui.mjs.<br>Settings: Catalog scaffolded with `npx @eventcatalog/create-eventcatalog@latest catalog --empty --organization-name "Diagram Benchmark" --use-npm --no-github-actions` (skills prompt answered no); only change: output 'static' -> 'server' (needed for MCP). Default dark theme in the UI; level L3 (default); viewport 1600x1000; no skill, no 'Draw with AI', no catalog resources used.<br>Note: Export image… downloads a PNG straight away (no dialog): 7504x3212 RGBA, dark background, 'Made with EventCatalog · eventcatalog.dev' badge bottom right. PNG only; the product offers no SVG export. |

All attempts: [agent-20261205-01](results/eventcatalog/agent-20261205-01/run.json) (ok)

### Excalidraw

| &nbsp; |
|---|
| <a href="results/excalidraw/agent-claude-20261205-01/"><img src="results/excalidraw/agent-claude-20261205-01/export.png" width="700" alt="Excalidraw, agent run"></a> |
| **agent**<br>Run: [agent-claude-20261205-01](results/excalidraw/agent-claude-20261205-01/) (details, source, logs)<br>Workflow: Claude Code drew with the official Excalidraw MCP (read_me, then one create_view call; first drawing kept). Export: Claude Code rendered the same elements with Excalidraw's library (@excalidraw/excalidraw 0.18.0 from esm.sh, exportToSvg/exportToBlob) on a stand-in page in Playwright WebKit, not the MCP widget.<br>Tool version: unknown for this run (server version not read in the run logs); renderer @excalidraw/excalidraw 0.18.0; Playwright MCP @playwright/mcp 0.0.86<br>Harness: Claude Code, driven non-interactively by a Kiro worker with claude -p<br>Harness version: 2.1.337 (claude_code_version in init; `claude --version` prints 2.1.337 (Claude Code))<br>Model: claude-fable-5-2 (from the Claude Code init line and result modelUsage)<br>Route: Remote MCP https://mcp.excalidraw.com/mcp (type http, no auth) via --mcp-config mcp.json, plus Playwright MCP (chromium, later webkit) for the export<br>Settings: claude -p with PROMPT.md as the user prompt plus an appended system prompt (sysappend.txt, written by the Kiro worker: names the tools and asks for PNG/SVG export). permissionMode default. Owner's user-level Claude Code plugins were active and their SessionStart hooks added context (plugin names withheld for privacy). No benchmark skill.<br>Note: Export rendered by Excalidraw's library on a stand-in page, not the MCP widget. The MCP itself has no file export. Export took three invocations: 1) draw run, browser chrome-for-testing not installed; 2) resume, Chrome for Testing crashed (sandbox init failed, GPU process unusable); 3) resume with Playwright WebKit, success. No element changes, no upload, export_to_excalidraw not used. |

All attempts: [agent-20261205-01](results/excalidraw/agent-20261205-01/run.json) (generation success, export failed), [agent-claude-20261205-01](results/excalidraw/agent-claude-20261205-01/run.json) (ok)

### Graphviz

| &nbsp; |
|---|
| <a href="results/graphviz/agent-20261205-01/"><img src="results/graphviz/agent-20261205-01/export.png" width="700" alt="Graphviz, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/graphviz/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via CLI<br>Tool version: dot - graphviz version 16.1.2 (20261121.0218) (Homebrew graphviz 16.1.2, local)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (copied from the d2 run record, not re-read)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: `dot` CLI (no official MCP). Host agent writes DOT; dot renders SVG and PNG.<br>Settings: dot layout engine; default DPI; no plugins |

All attempts: [agent-20261205-01](results/graphviz/agent-20261205-01/run.json) (ok)

### Ilograph

| &nbsp; |
|---|
| <a href="results/ilograph/agent-20261205-01/"><img src="results/ilograph/agent-20261205-01/export.png" width="700" alt="Ilograph, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/ilograph/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via desktop app automation<br>Tool version: Ilograph Desktop 2.4.8 (package.json in app.asar; DMG from ilograph.com/desktop)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (kirocrew --version)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: No MCP or CLI. Host agent writes Ilograph YAML (spec at ilograph.com/docs/spec); Ilograph Desktop opens it (File > Open) and its own File > Export to Image... writes the PNG. Playwright Electron clicks the menu items and answers the open/save dialogs with file paths.<br>Settings: Default app window (1600x1000 logical, Retina 2x); first perspective 'kubectl apply'; default theme; Electron started with --no-sandbox because Chromium's own sandbox cannot start inside the agent's macOS sandbox |

All attempts: [agent-20261205-01](results/ilograph/agent-20261205-01/run.json) (ok)

### LikeC4

| &nbsp; |
|---|
| <a href="results/likec4/agent-20261205-01/"><img src="results/likec4/agent-20261205-01/preview.png" width="700" alt="LikeC4, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/likec4/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via CLI: host agent wrote LikeC4 DSL (source.c4) from the prompt, likec4 validate checked it, likec4 export png rendered it<br>Tool version: likec4 1.61.1; Node v26.12.0; Playwright Chromium started by the CLI<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (copied from the earlier D2 run record, not re-read in this session)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Local CLI: npm install likec4, then `likec4 export png`. The MCP server (likec4 mcp) was not used: per likec4.dev/tooling/mcp it is a read/query server over an existing model, plus preview-view which only renders in an MCP Apps host.<br>Settings: light theme (default); default layout engine (wasm Graphviz); view `index` includes * and cluster.**; no skill; no app config; default PNG size<br>Note: First validate failed on a syntax error of mine (a stray `{ head open }` after a relationship, line 57). Removed it before any export, then validate and export succeeded on the first try. No drawing existed before that fix. |

All attempts: [agent-20261205-01](results/likec4/agent-20261205-01/run.json) (ok)

### Mermaid

| &nbsp; |
|---|
| <a href="results/mermaid/agent-20261205-01/"><img src="results/mermaid/agent-20261205-01/export.png" width="700" alt="Mermaid, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/mermaid/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via CLI: host agent wrote Mermaid flowchart text from the prompt, then mmdc rendered SVG and PNG<br>Tool version: mmdc 12.2.0 (mermaid-cli, npm) with mermaid 12.4.1; Node v26.12.0; puppeteer-managed headless Chrome<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (copied from the earlier D2 run record, not re-read in this session)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Local CLI: npm install @mermaid-js/mermaid-cli (npx/mmdc). No MCP used. No official MCP for open-source Mermaid was found in mermaid.js.org docs.<br>Settings: puppeteer config tools/mermaid/puppeteer-config.json ({"args":["--no-sandbox"]}); PNG scale 2 (-s 2), background white; SVG default; default theme; no skill<br>Note: First export attempts (SVG and PNG) without the puppeteer config failed with ConnectionClosedError (headless Chrome closed). Export was retried from the same source.mmd with --no-sandbox and succeeded. Cause of the first failure not confirmed; likely the sandbox of the host shell. |

All attempts: [agent-20261205-01](results/mermaid/agent-20261205-01/run.json) (ok)

### PlantUML

| &nbsp; |
|---|
| <a href="results/plantuml/agent-20261205-01/"><img src="results/plantuml/agent-20261205-01/preview.png" width="700" alt="PlantUML, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/plantuml/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent wrote PlantUML source from the prompt (primitives/document operated by the host). tools/plantuml/adapter.py then called the MCP tools plantuml_version, check_syntax and render_diagram once each.<br>Tool version: @plantuml/mcp-js 0.2.4 (server reports 0.2.0); PlantUML version 1.2026.10 / a00edda [2026-11-11]; Node v26.12.0<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: unknown (not read)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official local MCP server @plantuml/mcp-js over stdio (node server.js), called by tools/plantuml/adapter.py<br>Settings: defaults; no theme or include; SVG only (the server has no PNG export); no skill<br>Note: Export is SVG only, by design of this server. preview.png was rasterized from the tool's export.svg with headless Chrome; it is not a PlantUML output. |

All attempts: [agent-20261205-01](results/plantuml/agent-20261205-01/run.json) (ok)

### SimpleDiagrams

| &nbsp; |
|---|
| <a href="results/simplediagrams/agent-plus-skill-20261205-01/"><img src="results/simplediagrams/agent-plus-skill-20261205-01/export.png" width="700" alt="SimpleDiagrams, agent+skill run"></a> |
| **agent+skill** (skill: simplediagrams-diagram-skill 8a191fd)<br>Run: [agent-plus-skill-20261205-01](results/simplediagrams/agent-plus-skill-20261205-01/) (details, source, logs)<br>Workflow: agent with skill; PNG exported by the owner in the SimpleDiagrams app (manual)<br>Tool version: SimpleDiagrams 5.4.2 (CFBundleShortVersionString of the downloaded app); skill 0.7.0 (VERSIONS.md, git 8a191fd 2026-11-19)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (kirocrew --version)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official agent skill github.com/mcquilleninteractive/simplediagrams-diagram-skill: host agent writes the JSON spec, the skill's build_diagram.py writes the .simplediagram package. Export to an image happens only inside the SimpleDiagrams Mac app (no CLI, no AppleScript dictionary), so the owner exported the PNG by hand in the app.<br>Settings: Skill defaults; one page 'kubectl apply'; builder run with local Python 3 and Pydantic 2.14.1 (no uv)<br>Note: Export by owner in the app (manual): the owner opened the agent's first drawing in SimpleDiagrams and exported export.png by hand on 2026-12-05. No edits reported by the owner. |

All attempts: [agent-plus-skill-20261205-01](results/simplediagrams/agent-plus-skill-20261205-01/run.json) (ok)

### Structurizr

| &nbsp; |
|---|
| <a href="results/structurizr/agent-20261205-01/"><img src="results/structurizr/agent-20261205-01/export.png" width="700" alt="Structurizr, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/structurizr/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent wrote Structurizr DSL from the prompt; `export -format png` and `-format svg` of the same DSL produced the images with the tool's own browser-based renderer (Playwright-driven headless browser rendering a static site). No other renderer was used.<br>Tool version: structurizr-2026.09.19-playwright.war; version command prints structurizr-*: 6.2.3<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: unknown (not read in this run)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Local CLI-style command: java -jar structurizr-playwright.war export (Temurin JRE 21.0.13.1 downloaded into tools/structurizr/bin, gitignored). Official MCP (mcp.structurizr.com / structurizr/mcp) NOT used: it only validates DSL and exports PlantUML/Mermaid text, no image.<br>Settings: autoLayout tb; light mode; default animation off; custom styles for fill colour and rounded boxes; no theme; no skill<br>Note: PNG and SVG exported on the first try from the first DSL. Drawing has modelling flaws, see notes. |

All attempts: [agent-20261205-01](results/structurizr/agent-20261205-01/run.json) (ok)

### tldraw

| &nbsp; |
|---|
| <a href="results/tldraw/agent-20261205-01/"><img src="results/tldraw/agent-20261205-01/export.png" width="700" alt="tldraw, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/tldraw/agent-20261205-01/) (details, source, logs)<br>Workflow: agent via SDK<br>Tool version: tldraw 5.7.0 (npm; node_modules/tldraw/package.json), react 19.3.1, Playwright Chromium 1255 headless<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (kirocrew --version)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Not the tldraw MCP App (it shows its canvas inside a host chat UI such as Cursor; Kiro has no such view). Host agent writes JavaScript that calls the tldraw editor API (createShape, createBinding); the stock <Tldraw /> component renders it in headless Chromium on 127.0.0.1; tldraw's own editor.getSvgString() and editor.toImage() write SVG and PNG. This is tldraw's own renderer and export code, not another renderer.<br>Settings: Default light theme; sans font; shape size s (m for node and plane boxes); arrows bound to shape centres; export background on, padding 32, PNG pixelRatio 2; Chromium started with --no-sandbox because its own sandbox cannot start inside the agent's macOS sandbox |

All attempts: [agent-20261205-01](results/tldraw/agent-20261205-01/run.json) (ok)
<!-- gallery:end -->

## How we compare

Every result belongs to one configuration:

- **Native**: the product's own AI gets the exact prompt.
- **Agent**: a named host model and harness operate the tool through its documented interface, with no optional drawing skill.
- **Agent + skill**: the same host and tool, plus one named, versioned skill.

Rules for every run: fresh session, blank drawing, the exact prompt once, normal tool calls allowed. The first completed drawing is kept, mistakes included. No human fixes, no quality rerolls, no prebuilt Kubernetes diagram.

Limits: each configuration has one observed run so far. One run says little about a tool's average. Model and settings are recorded when known and marked `unknown` otherwise. Scoring rules are in [RUBRIC.md](RUBRIC.md): three separate 1-5 scores, no total. A manual import says how a result entered the repo; it can still be native, agent or agent + skill.

## Tools

The catalog has 33 tools, matching the [source article](https://generativeprogrammer.com/p/architecture-diagramming-tools-and). Status: *listed* (in the catalog only), *verified* (integration checked against official docs and run), *tested* (a real result exists), *blocked* (a run was blocked, reason in the run record). Integration details for tools that are not verified come from research and have not been re-checked. Details are in [tools.json](tools.json).

<!-- tools:start -->
| Tool | Status | Edition and route |
|---|---|---|
| [Archi](https://www.archimatetool.com) | tested | Archi 5.12.0 CLI (official macOS Apple Silicon build), local. Route: Archi Command Line Interface; no official MCP or AI feature (community MCP servers exist, not by archimatetool). Host agent writes Open Exchange XML; Archi imports it, saves .archimate, and renders the view PNG in its HTML report (verified by running, workflow agent via CLI). |
| [Archify](https://archify.si) | tested | Archify skill v3.3.4 (commit a6bc02e150bc12c9394433d16fb063d03a046769), Apache-2.0. Route: Agent skill (archify/SKILL.md) plus local Node CLI (archify/bin/archify.mjs; no npm install needed to render). Agent writes diagram JSON; `finalize` validates and renders one interactive HTML file; `export-svg.mjs` makes a static SVG. No PNG exporter found; no MCP. Verified by running v3.3.4. |
| [Cacoo](https://nulab.com/cacoo/) | listed | manual import; hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [cdk-dia](https://github.com/pistazie/cdk-dia) | listed | Not runnable for this task: Draws only the constructs of an existing AWS CDK app; it has no prompt input, so it cannot draw this Kubernetes diagram. |
| [Cloudcraft](https://www.cloudcraft.co) | listed | Not runnable for this task: Maps deployed cloud resources (read-only in Datadog); no prompt-to-diagram. Its only write route is the paid Standalone Pro API with hand-built blueprint JSON. |
| [Cloudviz](https://cloudviz.io) | listed | Not runnable for this task: Draws only what it scans in a connected AWS account; it has no prompt input, so it cannot draw this Kubernetes diagram. |
| [Creately](https://creately.com) | listed | manual import; hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [D2](https://d2lang.com) | tested | D2 CLI v0.10.1 (open source), built-in MCP server `d2 mcp`. Route: Official MCP server built into the D2 CLI (`d2 mcp`): tools guide, check, render (PNG/SVG/text), storyboard, lint_motion. Verified by running v0.10.1. |
| [Diagrams (mingrammer)](https://diagrams.mingrammer.com) | tested | Diagrams 0.25.1 (PyPI) with Graphviz 16.1.2, local. Route: Python library; no official MCP. Host agent writes Python; the library builds a Graphviz graph and Graphviz dot renders it (verified by running, workflow agent via CLI). |
| [draw.io](https://www.drawio.com) | tested | Official MCP Tool Server @drawio/mcp 1.14.0 (npm, local stdio) plus draw.io Desktop 32.8.0 CLI for export; hosted MCP App Server at https://mcp.draw.io/mcp exists but was not run. Route: Local @drawio/mcp over stdio: create_drawio_file saves a .drawio file (verified by running). The tool server cannot export PNG/SVG; export used the draw.io Desktop CLI (draw.io -x -f png/svg). Hosted mcp.draw.io/mcp renders inline in chat and exports only from the viewer toolbar (README, not run). |
| [Drawago](https://drawago.com) | tested | Drawago hosted, free plan (docs: free, plans for large teams may appear later); API key route. Route: Official remote MCP at https://mcp.drawago.com/mcp (Streamable HTTP). API key in header X-Api-Key (verified by use). 48 tools; no prompt-to-diagram tool, the host agent draws with draw_skeleton. |
| [Eraser](https://www.eraser.io) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [EventCatalog](https://www.eventcatalog.dev) | tested | EventCatalog 5.21.1 open source (@eventcatalog/core), local `eventcatalog dev` with Studio (experimental), output 'server'. Route: Built-in MCP server at http://localhost:<port>/docs/mcp (Streamable HTTP, no auth; serverInfo 'EventCatalog MCP Server' 1.3.0). With Studio on it adds canvas tools; the host agent drew with createCanvas, addToCanvas (new components, nested groups, own edge labels) and layoutCanvas (verified by running 2026-12-05). No prompt-to-diagram MCP tool; export is the Studio UI menu 'Export image…', driven in headless Chromium. |
| [Excalidraw](https://excalidraw.com) | tested | Excalidraw open source MCP App (excalidraw/excalidraw-mcp v0.3.2, MIT), remote https://mcp.excalidraw.com. Plus excluded.. Route: Remote MCP (Streamable HTTP, no auth) at https://mcp.excalidraw.com/mcp, or local build (node dist/index.js --stdio). Model tools: read_me, create_view. App-only tools: export_to_excalidraw, save_checkpoint, read_checkpoint. Verified by tools/list on 2026-12-05 and the repo source. |
| [FigJam](https://www.figma.com/figjam/) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Gliffy](https://www.gliffy.com) | listed | manual import; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Graphviz](https://graphviz.org) | tested | Graphviz 16.1.2 dot CLI (Homebrew bottle), local. Route: `dot` CLI; no official MCP. Host agent writes DOT, `dot` renders SVG and PNG (verified by running, workflow agent via CLI). |
| [IcePanel](https://icepanel.io) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Ilograph](https://www.ilograph.com) | tested | Ilograph Desktop 2.4.8 (macOS arm64), 14-day free trial with no registration, local. Route: No official MCP; official agent skill (github.com/ilograph/skills) makes sequence diagrams from code, not used. Host agent writes Ilograph YAML; Ilograph Desktop opens it and its File > Export to Image writes the PNG (verified by running, workflow agent via desktop app automation with Playwright Electron). |
| [InfraMap](https://github.com/cycloidio/inframap) | listed | Not runnable for this task: Draws only Terraform state or HCL; it has no prompt input, so it cannot draw this Kubernetes diagram. |
| [LikeC4](https://likec4.dev) | tested | LikeC4 CLI 1.61.1 (npm likec4), open source. Route: Local CLI: host agent writes LikeC4 DSL (.c4), `likec4 export png` renders it (headless Chromium via Playwright). Official MCP (`likec4 mcp`, also @likec4/mcp) only queries an existing model; its preview-view tool renders only in an MCP Apps host; not used as drawing route. Agent skill likec4-dsl exists (npx skills add https://likec4.dev/); not used. |
| [Lucid Cloud Accelerator](https://lucid.co/enterprise/cloud-accelerator) | listed | Not runnable for this task: Enterprise add-on that diagrams imported live AWS/Azure/GCP data; even its Cloud Agent works from live cloud data, not from a free prompt. Use the Lucidchart entry for prompt drawing. |
| [Lucidchart](https://www.lucidchart.com) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Mermaid](https://mermaid.js.org) | tested | Mermaid open source 12.4.1 with @mermaid-js/mermaid-cli 12.2.0 (npm). Not Mermaid AI.. Route: Local CLI `mmdc` (@mermaid-js/mermaid-cli); host agent writes Mermaid text, CLI renders SVG/PNG/PDF. No official MCP for open-source Mermaid found in mermaid.js.org docs (the commercial Mermaid Chart/Mermaid AI product has its own MCP, not tested, account needed). |
| [Mermaid AI](https://mermaid.ai) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Miro](https://miro.com) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [OmniGraffle](https://www.omnigroup.com/omnigraffle/) | blocked | Not runnable for this task: Not installed, and the trial needs an Omni Account sign-in. The brief forbids sign-up or a trial that needs an account. |
| [PlantUML](https://plantuml.com) | tested | @plantuml/mcp-js 0.2.4 (npm, MIT), local stdio MCP server; PlantUML engine 1.2026.10 compiled to JavaScript. Route: Official local MCP server `@plantuml/mcp-js` over stdio (`npx -y @plantuml/mcp-js`). Tools: plantuml_version, check_syntax, render_diagram, explain_diagram. Verified by running 0.2.4. |
| [SimpleDiagrams](https://simplediagrams.com) | tested | SimpleDiagrams 5.4.2 (macOS 15+, website download, 7-day free trial) + simplediagrams-diagram-skill 0.7.0. Route: Official agent skill (github.com/mcquilleninteractive/simplediagrams-diagram-skill) writes .simplediagram from a JSON spec (verified by running). Image export only inside the Mac app GUI: no CLI, no AppleScript dictionary. |
| [Structurizr](https://structurizr.com) | tested | Structurizr 2026.09.19 (single program; .war with Playwright). Old CLI/Lite/on-premises/cloud are end of life.. Route: Local `export` command (java -jar structurizr-playwright.war export -format png/svg) from DSL written by the agent. Official MCP only validates DSL and exports PlantUML/Mermaid text, not images; not run. |
| [tldraw](https://tldraw.com) | tested | tldraw SDK 5.7.0 (open-source npm package) in headless Chromium, development mode on 127.0.0.1, local. Route: Official MCP (mcp.tldraw.com) needs tldraw.com OAuth sign-in (401 without), not used. Host agent writes tldraw editor API calls; the SDK's own getSvgString/toImage export writes SVG and PNG (verified by running, workflow agent via SDK). |
| [ToDiagram](https://todiagram.com) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
| [Whimsical](https://whimsical.com) | listed | drawing MCP (as researched); hosted account needed; needs a sign-in or key, see [owner steps](tools/OWNER-KEYS.md) |
<!-- tools:end -->

## Run or contribute

Needs Python 3.9 or later. No packages to install.

    python3 scripts/bench.py list                     # tools and statuses
    python3 scripts/bench.py run d2 --source my.d2    # run one tool (see tools/d2/README.md)
    python3 scripts/bench.py process --limit 1 --host-cmd 'CMD'   # next eligible tool
    python3 scripts/bench.py import TOOL --config native --edition "..." --workflow "..." --provenance "who, when, how" --export out.png
    python3 scripts/bench.py review TOOL RUN_ID --reviewer you --correctness 4 --correctness-why "reason"
    python3 scripts/bench.py add-tool "Tool name or https://official.url"
    python3 scripts/bench.py build                    # rebuild this README and results/README.md, offline
    python3 scripts/bench.py check                    # prompt sync, metadata, paths, reviews, links
    python3 -m unittest discover tests                # tests

Keys for hosted tools: copy `.env.example` to `.env.local` (git-ignored, `chmod 600`) and fill in the value, for example `DRAWAGO_API_KEY=`. The runner reads, in order: the environment variable, `.env.local`, then `~/.config/diagram-benchmark/drawago.key`. It never prints or saves a key. `check` fails if `.env.local` is tracked by git. Details: [tools/drawago/NOTES.md](tools/drawago/NOTES.md). What each hosted tool needs (sign-in, key or paid plan), with doc links: [tools/OWNER-KEYS.md](tools/OWNER-KEYS.md).

Every run records tool version, harness and version, model, route and settings (`unknown` is allowed, blank is not; `check` flags blanks).

To submit a result or a review, open a pull request with the new folder under `results/`, then run `build` and `check`. Reviews are small JSON files under `results/<tool>/<run>/reviews/`; see [RUBRIC.md](RUBRIC.md). The full list of runs is in [results/README.md](results/README.md). Prompt wording rules are in [prompts/README.md](prompts/README.md).

## Credit and license

Maintained by Bilgin Ibryam. The tool list comes from the article [Architecture Diagramming Tools and AI Generators](https://generativeprogrammer.com/p/architecture-diagramming-tools-and). The idea of a fixed prompt, real outputs and recorded failures is inspired by Simon Willison's [pelican-bicycle](https://github.com/simonw/pelican-bicycle). This repo is an original implementation.

Prompt, rubric and text: CC BY 4.0. Scripts, adapters and tests: MIT. Tool outputs under `results/` keep their own terms. See [LICENSE.md](LICENSE.md).

Tested with Diagram Benchmark by Bilgin Ibryam.
