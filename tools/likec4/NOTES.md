# LikeC4 notes

- MCP: `likec4 mcp` (stdio or http) and `@likec4/mcp` are query tools over an existing model (list-projects, read-view, search-element, query-*, find-relationships, ...). Per https://likec4.dev/tooling/mcp/ the only drawing-like tools are `render-view` and `preview-view`, which render inline in hosts that support MCP Apps. Kiro is not such a host. The MCP does not write DSL or export files. Not counted as drawing. The MCP server was not started in this run; this comes from the docs only.
- Skill: official `likec4-dsl` skill (`npx skills add https://likec4.dev/`). Not installed, not used.
- Route used: host agent writes `source.c4`, `likec4 validate`, `likec4 export png`. Workflow recorded as "agent via CLI".
- First `validate` failed on my own syntax slip (stray `{ head open }`). Fixed before any export. Export worked first time, no sandbox flag needed.
- Output: PNG only, 9084x2450 px, very wide. preview.png is a 2400 px downscale.
- Not measured: time, cost, model id. Harness version copied from an earlier run record.
- Run done in a copy of the repo; the source repo's tools.json is untouched; use catalog.json.
