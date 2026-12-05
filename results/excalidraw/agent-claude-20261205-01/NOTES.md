# Notes: excalidraw agent-claude-20261205-01

## Transcripts removed for privacy (2026-12-05)

The Claude Code transcripts (`logs/transcript-draw.jsonl`, `logs/transcript-export-1.jsonl`, `logs/transcript-export-2.jsonl`) and the browser install logs (`logs/install-chrome-for-testing.log`, `logs/install-webkit.log`) are not published. They held details of the owner's machine and Claude Code setup. They were removed from every commit of this repo's history.

Nothing else in this run changed: the drawing, exports, prompts, `export.js`, MCP configs and `logs/time-*.txt` are as recorded.

The facts the run claims were read from the transcripts before removal and are kept in `run.json`:

| Invocation | Model | Claude Code | Turns | Claude duration_ms | total_cost_usd (cumulative) |
|---|---|---|---|---|---|
| draw | claude-fable-5-2 | 2.1.337 | 14 | 248035 | 2.1109178 |
| export-1 (failed export) | claude-fable-5-2 | 2.1.337 | 5 | 37445 | 2.466956 |
| export-2 (export done) | claude-fable-5-2 | 2.1.337 | 11 | 80996 | 3.3197214 |

All three `result` lines had `subtype` `success`. Wall times come from `logs/time-*.txt` (kept): 251.72 s, 39.496 s and 83.19 s.

The owner's user-level Claude Code plugins and their SessionStart hooks were active during the run and added context. Their names are withheld for privacy.
