# Mermaid notes

- MCP: the mermaid.js.org docs (ecosystem pages, getting started, sitemap) name no MCP server for open-source Mermaid. `@mermaid-js/mermaid-mcp` is not on npm (404). The commercial Mermaid Chart / Mermaid AI product has its own MCP; it needs an account and is out of scope. Not tested.
- Route used: host agent writes `.mmd`, `mmdc` renders. Workflow recorded as "agent via CLI".
- Export: first attempt failed (ConnectionClosedError, headless Chrome closed). Retried from the same source with `--no-sandbox`; it worked. Cause of the first failure not confirmed.
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG is 1568x388, very wide; text is small. See run.json notes.
- Not measured: time, cost. Model id unknown. Harness version copied from an earlier run record.
- The run was done in a temporary copy of the repo (historical; the copy is gone). tools.json in the source repo is untouched; use catalog.json.
