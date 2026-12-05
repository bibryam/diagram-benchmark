# Structurizr notes

Docs read (docs.structurizr.com, 2026-12-05): /ai/mcp, /export, /export/png-and-svg, /binaries, /cli (end-of-life banner).

- Editions: Structurizr CLI, Lite, on-premises and cloud are all marked end of life on the docs site. The current product is one `structurizr` program (Docker image or Java 21 `.war`) with commands: playground, local, server, export, validate, inspect and others. All are free except `server` (licence).
- Image export: the `export` command has `-format png|svg`. It renders with the Structurizr browser renderer via Microsoft Playwright. The docs say it needs the `-playwright.war` (or a source build) and is not in the plain Docker image. The first run downloads Chromium, Firefox and WebKit (~300 MB) into the user cache. So the tool makes its own picture. Text formats (PlantUML, Mermaid, C4-PlantUML, WebSequenceDiagrams, JSON) also exist; they would need another renderer and were not used.
- Official MCP (github.com/structurizr/structurizr, module structurizr-mcp; hosted at https://mcp.structurizr.com/mcp): tools validate/parse/inspect DSL, export a view to Mermaid/PlantUML/C4-PlantUML text, and create/read/update/delete workspaces on a Structurizr server. It cannot draw an image. Not run in this test (the route used is the export command).
- Brief said Java exists at /usr/bin/java. It is only the macOS stub ("Unable to locate a Java Runtime"). A Temurin 21 JRE was downloaded from the official Adoptium GitHub release into tools/structurizr/bin (gitignored), as was the war from download.structurizr.com.
- Run `agent-20261205-01`: first drawing kept. See its run.json for flaws (cross-worker arrows).
- Not checked: time, cost, model id, Kiro version, the MCP server, Docker route, dark mode, hand layout, themes.
