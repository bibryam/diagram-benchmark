# Archi notes

- Edition: Archi 5.12.0 (released 2026-11-23, newest on archimatetool.com/download, read 2026-12-05). Official "macOS Silicon" dmg, SHA-256 `fe07f1d1...e1a0ab` matched the official checksum file. Archi is MIT licensed and bundles its own Java runtime, so no system Java is needed.
- MCP and AI: none official. archimatetool.com and the archimatetool GitHub org list no MCP server or AI feature (read 2026-12-05). Community MCP servers exist (for example fanievh/archi-mcp-server, thijs-hakkenberg/archimate-mcp); they are not official and were not used.
- Route: host agent writes an ArchiMate Open Exchange XML file (elements, relationships, one view with coordinates). The Archi Command Line Interface imports it, saves `model.archimate`, and builds an HTML report. The report holds one PNG of the view, rendered by Archi. Workflow "agent via CLI".
- The CLI has no option that exports a view image directly. SVG and PDF view export exist in the GUI. jArchi (the scripting plugin, `--script.runScript`) is not bundled and was not installed or tested.
- Install (no system install): download `Archi-Mac-Silicon-5.12.0.dmg`, `hdiutil attach -nobrowse -readonly`, copy `Archi.app` to `tools/archi/bin/` (gitignored), detach. Or set `ARCHI_APP` to another `Archi.app`.
- The CLI runs with no window: `Archi.app/Contents/MacOS/Archi -application com.archimatetool.commandline.app -consoleLog -nosplash --help`. It creates `~/Library/Application Support/Archi/` (workspace and config) on first run.
- Adapter: `tools/archi/adapter.py` copies the source to `source.xml`, runs `--xmlexchange.import source.xml --saveModel model.archimate`, then `--loadModel model.archimate --html.createReport <tmp>`, and copies the report's view PNG to `export.png`. A failed export can be retried from the saved model.
- Run: `python3 scripts/bench.py run archi --source FILE.xml`
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG 2760x1820. See run.json notes.
- Not measured: time, cost. Model id unknown. Harness version copied from the D2 run record.
