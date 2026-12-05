# Mermaid (open source) via mermaid-cli

Edition: Mermaid open-source syntax (mermaid 12.4.1) rendered by `@mermaid-js/mermaid-cli` 12.2.0 (`mmdc`). Not Mermaid AI.
Docs: https://github.com/mermaid-js/mermaid-cli, https://mermaid.js.org. No account, no cost.

## Setup

    cd tools/mermaid && npm install      # uses package.json; downloads headless Chrome (about 2 minutes)

## Render

    tools/mermaid/node_modules/.bin/mmdc -p tools/mermaid/puppeteer-config.json -i source.mmd -o export.svg
    tools/mermaid/node_modules/.bin/mmdc -p tools/mermaid/puppeteer-config.json -i source.mmd -o export.png -s 2 -b white

`puppeteer-config.json` passes `--no-sandbox` to Chrome. In this run, mmdc without it failed with `ConnectionClosedError`.
`tools/mermaid/node_modules/` should be git-ignored. There is no adapter.py: the run was written by hand (workflow "agent via CLI").
