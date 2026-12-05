# draw.io notes (checked 2026-12-05)

## Official routes (from the jgraph/drawio-mcp README)
| Route | Creates | Exports | Account |
|---|---|---|---|
| Hosted MCP App Server, https://mcp.draw.io/mcp | yes: create_diagram, search_shapes, get_drawio_reference, create_semantic_diagram | Only in the chat viewer toolbar (.drawio, PNG, SVG) where the host allows; no headless export tool | none stated; NOT run here |
| Local MCP Tool Server, npx @drawio/mcp | yes | .drawio file via create_drawio_file; no PNG/SVG | none |
| Assistant plugins (Claude Code, Codex, Copilot, Cursor) | .drawio | PNG/SVG/PDF via draw.io Desktop CLI | none; not Kiro |
| draw.io Desktop CLI (jgraph/drawio-desktop) | no | `-x` export of a .drawio to png/svg/pdf | none |

Hosted server sends the diagram to draw.io's servers (README, Data Residency). The tool server does not.

## Verified by running
- Tool server 1.14.0 tools (tools/list): open_drawio_xml, open_drawio_csv, open_drawio_mermaid, get_drawio_reference, create_drawio_file, list_pages, get_page, set_page, search_shapes.
- open_drawio_* only open the browser editor (URL fragment). create_drawio_file writes a .drawio file with no browser. Neither exports PNG/SVG.
- Desktop 32.8.0 CLI exported PNG (2985x1905, embedded XML) and SVG from that file.

## Not verified
- Hosted https://mcp.draw.io/mcp was not called, so its live tool list and any limits are unchecked.
- Whether the README benchmark claims (Sonnet/Opus timings) hold: not checked.
- Desktop app is a GitHub release download; signature/notarization not checked.
- draw.io Desktop is not a Kiro-native part; the export step is outside the MCP server. Honest workflow label: MCP creates the file, Desktop CLI exports.
- Time and cost not measured.
