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

### D2

| &nbsp; |
|---|
| <a href="results/d2/agent-20261205-01/"><img src="results/d2/agent-20261205-01/export.png" width="700" alt="D2, agent run"></a> |
| **agent**<br>Run: [agent-20261205-01](results/d2/agent-20261205-01/) (details, source, logs)<br>Workflow: Host agent wrote D2 source from the prompt, then the d2 MCP tools check and render produced the files<br>Tool version: d2 v0.10.1 (local)<br>Harness: Kiro (KiroCrew worker session)<br>Harness version: KiroCrew 0.15.0-rc.3 (read from the installed app on 2026-12-05, after the run)<br>Model: unknown (Kiro Auto picks the model; the exact id was not shown to the run)<br>Route: Official MCP server built into the D2 CLI (d2 mcp) over stdio, called by tools/d2/adapter.py<br>Settings: elk layout; PNG longest side 2400 px; no skill; no optional settings changed |

All attempts: [agent-20261205-01](results/d2/agent-20261205-01/run.json) (ok)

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
| [Archi](https://www.archimatetool.com) | listed | manual import |
| [Archify](https://archify.si) | listed | CLI, API or skill |
| [Cacoo](https://nulab.com/cacoo/) | listed | manual import; hosted account needed |
| [cdk-dia](https://github.com/pistazie/cdk-dia) | listed | Not runnable for this task: Draws existing AWS CDK applications. It cannot take a Kubernetes prompt. |
| [Cloudcraft](https://www.cloudcraft.co) | listed | Not runnable for this task: Maps deployed cloud resources. Its MCP gives read access to context, not drawing. |
| [Cloudviz](https://cloudviz.io) | listed | Not runnable for this task: Draws from existing AWS accounts. It cannot take a Kubernetes prompt. |
| [Creately](https://creately.com) | listed | manual import; hosted account needed |
| [D2](https://d2lang.com) | tested | D2 CLI v0.10.1 (open source), built-in MCP server `d2 mcp`. Route: Official MCP server built into the D2 CLI (`d2 mcp`): tools guide, check, render (PNG/SVG/text), storyboard, lint_motion. Verified by running v0.10.1. |
| [Diagrams (mingrammer)](https://diagrams.mingrammer.com) | listed | CLI, API or skill |
| [draw.io](https://www.drawio.com) | tested | Official MCP Tool Server @drawio/mcp 1.14.0 (npm, local stdio) plus draw.io Desktop 32.8.0 CLI for export; hosted MCP App Server at https://mcp.draw.io/mcp exists but was not run. Route: Local @drawio/mcp over stdio: create_drawio_file saves a .drawio file (verified by running). The tool server cannot export PNG/SVG; export used the draw.io Desktop CLI (draw.io -x -f png/svg). Hosted mcp.draw.io/mcp renders inline in chat and exports only from the viewer toolbar (README, not run). |
| [Drawago](https://drawago.com) | tested | Drawago hosted, free plan (docs: free, plans for large teams may appear later); API key route. Route: Official remote MCP at https://mcp.drawago.com/mcp (Streamable HTTP). API key in header X-Api-Key (verified by use). 48 tools; no prompt-to-diagram tool, the host agent draws with draw_skeleton. |
| [Eraser](https://www.eraser.io) | listed | drawing MCP (as researched); hosted account needed |
| [EventCatalog](https://www.eventcatalog.dev) | listed | Not runnable for this task: Its MCP only reads catalog context. It cannot perform this drawing task. |
| [Excalidraw](https://excalidraw.com) | verified | Excalidraw open source MCP App (excalidraw/excalidraw-mcp v0.3.2, MIT), remote https://mcp.excalidraw.com. Plus excluded.. Route: Remote MCP (Streamable HTTP, no auth) at https://mcp.excalidraw.com/mcp, or local build (node dist/index.js --stdio). Model tools: read_me, create_view. App-only tools: export_to_excalidraw, save_checkpoint, read_checkpoint. Verified by tools/list on 2026-12-05 and the repo source. |
| [FigJam](https://www.figma.com/figjam/) | listed | drawing MCP (as researched); hosted account needed |
| [Gliffy](https://www.gliffy.com) | listed | manual import; hosted account needed |
| [Graphviz](https://graphviz.org) | listed | CLI, API or skill |
| [IcePanel](https://icepanel.io) | listed | drawing MCP (as researched); hosted account needed |
| [Ilograph](https://www.ilograph.com) | listed | CLI, API or skill; hosted account needed |
| [InfraMap](https://github.com/cycloidio/inframap) | listed | Not runnable for this task: Draws Terraform. It cannot take a Kubernetes prompt. |
| [LikeC4](https://likec4.dev) | listed | CLI, API or skill |
| [Lucid Cloud Accelerator](https://lucid.co/enterprise/cloud-accelerator) | listed | Not runnable for this task: Imports live AWS, Azure and Google Cloud resources. Not a general prompt-to-diagram tool. |
| [Lucidchart](https://www.lucidchart.com) | listed | drawing MCP (as researched); hosted account needed |
| [Mermaid](https://mermaid.js.org) | tested | Mermaid open source 12.4.1 with @mermaid-js/mermaid-cli 12.2.0 (npm). Not Mermaid AI.. Route: Local CLI `mmdc` (@mermaid-js/mermaid-cli); host agent writes Mermaid text, CLI renders SVG/PNG/PDF. No official MCP for open-source Mermaid found in mermaid.js.org docs (the commercial Mermaid Chart/Mermaid AI product has its own MCP, not tested, account needed). |
| [Mermaid AI](https://mermaid.ai) | listed | drawing MCP (as researched); hosted account needed |
| [Miro](https://miro.com) | listed | drawing MCP (as researched); hosted account needed |
| [OmniGraffle](https://www.omnigroup.com/omnigraffle/) | listed | manual import |
| [PlantUML](https://plantuml.com) | tested | @plantuml/mcp-js 0.2.4 (npm, MIT), local stdio MCP server; PlantUML engine 1.2026.10 compiled to JavaScript. Route: Official local MCP server `@plantuml/mcp-js` over stdio (`npx -y @plantuml/mcp-js`). Tools: plantuml_version, check_syntax, render_diagram, explain_diagram. Verified by running 0.2.4. |
| [SimpleDiagrams](https://simplediagrams.com) | listed | manual import |
| [Structurizr](https://structurizr.com) | listed | CLI, API or skill |
| [tldraw](https://tldraw.com) | listed | drawing MCP (as researched); hosted account needed |
| [ToDiagram](https://todiagram.com) | listed | drawing MCP (as researched); hosted account needed |
| [Whimsical](https://whimsical.com) | listed | drawing MCP (as researched); hosted account needed |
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

Keys for hosted tools: copy `.env.example` to `.env.local` (git-ignored, `chmod 600`) and fill in the value, for example `DRAWAGO_API_KEY=`. The runner reads, in order: the environment variable, `.env.local`, then `~/.config/diagram-benchmark/drawago.key`. It never prints or saves a key. `check` fails if `.env.local` is tracked by git. Details: [tools/drawago/NOTES.md](tools/drawago/NOTES.md).

Every run records tool version, harness and version, model, route and settings (`unknown` is allowed, blank is not; `check` flags blanks).

To submit a result or a review, open a pull request with the new folder under `results/`, then run `build` and `check`. Reviews are small JSON files under `results/<tool>/<run>/reviews/`; see [RUBRIC.md](RUBRIC.md). The full list of runs is in [results/README.md](results/README.md). Prompt wording rules are in [prompts/README.md](prompts/README.md).

## Credit and license

Maintained by Bilgin Ibryam. The tool list comes from the article [Architecture Diagramming Tools and AI Generators](https://generativeprogrammer.com/p/architecture-diagramming-tools-and). The idea of a fixed prompt, real outputs and recorded failures is inspired by Simon Willison's [pelican-bicycle](https://github.com/simonw/pelican-bicycle). This repo is an original implementation.

Prompt, rubric and text: CC BY 4.0. Scripts, adapters and tests: MIT. Tool outputs under `results/` keep their own terms. See [LICENSE.md](LICENSE.md).

Tested with Diagram Benchmark by Bilgin Ibryam.
