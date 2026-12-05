# Cacoo: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in, no key used.

## Verified from official docs (read 2026-12-05)

Sources: https://developer.nulab.com/docs/cacoo/, https://cacoo.com/api/v2/llms.txt, https://developer.nulab.com/docs/cacoo/api/1/create-diagram/, https://nulab.com/whats-new/cacoo/code-to-graph/

| Question | Answer |
|---|---|
| Edition | Cacoo hosted (Nulab). |
| AI | No prompt-to-diagram AI found. Code-to-Graph turns text syntax into graphs and UML, in the editor, on all plans. |
| MCP | None official. |
| API v1 | Can create an **empty** diagram (title, folder, security only). Cannot add shapes. |
| API v2 | Read-only: structure JSON, export SVG (one sheet) or PDF. Export may need a plan (`403 plan_upgrade_required`). |
| Auth | `X-Api-Key: <key>` or OAuth 2.0 `Authorization: Bearer <token>` with scope `diagram:read`. Key page: Cacoo space settings > Integrations > Developer tools. |

## Owner must do

- Manual only. Sign in to Cacoo, draw the diagram (Code-to-Graph can help), export PNG or SVG, then import the file with the benchmark's manual import.
- Optional: add `CACOO_API_KEY=` to `.env.local` so the SVG can be pulled by API v2 for the record.

## Not checked

- Cacoo pricing (pricing URL returned 404).
- Code-to-Graph syntax and whether it can nest Pods inside nodes.
