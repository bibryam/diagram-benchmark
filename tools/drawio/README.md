# draw.io

Edition tested: official MCP Tool Server `@drawio/mcp` 1.14.0 (npm, local, stdio) + draw.io Desktop 32.8.0 CLI for export.
Docs: https://github.com/jgraph/drawio-mcp (read 2026-12-05). No account, no cost, no API key.

## Setup

    mkdir work && cd work && npm i @drawio/mcp          # tool server (local)
    curl -L -o dio.zip https://github.com/jgraph/drawio-desktop/releases/download/v32.8.0/draw.io-arm64-32.8.0.zip
    unzip dio.zip -d app                                  # draw.io.app, used only for CLI export

`tools/drawio/bin/` is not used by the run; keep the app outside the repo (git-ignore it if you put it there).

## Run

The host agent writes draw.io XML (it can call `get_drawio_reference` first), then `create_drawio_file` saves `source.drawio`:

    python3 tools/drawio/mcp_client.py     # example client: starts node .../@drawio/mcp/src/index.js over stdio

Export (retry from the same file if it fails):

    app/draw.io.app/Contents/MacOS/draw.io --no-sandbox -x -f png -s 2 -b 20 -e -o export.png source.drawio
    app/draw.io.app/Contents/MacOS/draw.io --no-sandbox -x -f svg -b 20 -o export.svg source.drawio

`--no-sandbox` was needed here: without it the Electron sandbox failed ("Operation not permitted"). Drop it on a normal machine.

`mcp_client.py` is a small stdio JSON-RPC helper written by this run (its `run()` function logs calls). It is not an official file.
