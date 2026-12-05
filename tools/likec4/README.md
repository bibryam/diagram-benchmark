# LikeC4 (CLI)

Edition: `likec4` 1.61.1 from npm. Docs: https://likec4.dev, https://likec4.dev/tooling/mcp/. No account, no cost.

## Setup

    cd tools/likec4 && npm install

## Check and render

    tools/likec4/node_modules/.bin/likec4 validate results/likec4/agent-20261205-01
    tools/likec4/node_modules/.bin/likec4 export png -o OUTDIR results/likec4/agent-20261205-01

The CLI exports PNG, JPEG, JSON, DrawIO and Markdown. It has no SVG export. There is no adapter.py; the run was done by hand.
`export png` writes one PNG per view, named after the view id (`index.png`).
