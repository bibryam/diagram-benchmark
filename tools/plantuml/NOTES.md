# PlantUML: setup, verified facts, status

Status on 2026-12-05: **tested.** One run, `results/plantuml/agent-20261205-01`.

## Verified (package README read from the npm tarball, then run)

- Package: `@plantuml/mcp-js` 0.2.4, MIT, on npm. Repo: https://github.com/plantuml/plantuml. The server reports itself as 0.2.0 (its own string).
- Pure Node. The PlantUML engine is compiled to JavaScript (TeaVM). No Java. Graphviz-type layouts use `@viz-js/viz` (WASM).
- Tools: `plantuml_version`, `check_syntax`, `render_diagram`, `explain_diagram`. Confirmed by `tools/list`.
- Create and export: the host writes PlantUML source. `render_diagram` returns SVG. **SVG only.** PNG/PDF need the Java `plantuml-mcp` server (not tested).
- No account, no key, no cost. The npm page itself returned 403 to a fetch, so the README was read from `npm pack`.
- Limits (README): `!theme` is ignored, `!include` fails. Not used here.

## Setup

    cd tools/plantuml && npm ci          # installs @plantuml/mcp-js 0.2.4 into node_modules (git-ignore it)
    python3 tools/plantuml/adapter.py SOURCE.puml results/plantuml/<run-id>

Kiro MCP config (not tested in the Kiro UI; the adapter spoke stdio directly):

    { "mcpServers": { "plantuml-js": { "command": "npx", "args": ["-y", "@plantuml/mcp-js@0.2.4"] } } }

The adapter calls `plantuml_version`, `check_syntax`, `render_diagram` once each. It never edits the source. If export fails, rerun it on the same `source.puml`.

## Preview image

`preview.png` is a headless Chrome screenshot of the tool's `export.svg` (2x). Chrome only rasterizes. The drawing is PlantUML's.

## Not checked

Editability (3-replica change), the Java server, PNG export, minimum Node version, running inside the Kiro MCP UI, elapsed time, cost.
