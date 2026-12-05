# Ilograph: setup to repeat or vary this test

Recorded run: [results/ilograph/agent-20261205-01](../../results/ilograph/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record, adapter and `drive.mjs`. Not re-run (the app is not in this checkout).

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Node and npm | Node v26.12.0 | system | owner |
| Ilograph Desktop | 2.4.8, macOS arm64 | copy the app into `tools/ilograph/bin/` (git-ignored), below | **owner: needs a trial or licence** |
| playwright-core | ^1.65.2 (locked in `package-lock.json`) | `cd tools/ilograph && npm ci` | anyone |

    mkdir -p tools/ilograph/bin
    curl -L -o tools/ilograph/bin/ilograph.dmg "https://www.ilograph.com/desktop/release/Ilograph%20Desktop-2.4.8-arm64.dmg"
    hdiutil attach -nobrowse -readonly -mountpoint tools/ilograph/bin/mnt tools/ilograph/bin/ilograph.dmg
    cp -R "tools/ilograph/bin/mnt/Ilograph Desktop.app" tools/ilograph/bin/
    hdiutil detach tools/ilograph/bin/mnt
    cd tools/ilograph && npm ci

## Keys

No key. Ilograph Desktop runs a 14-day trial with no registration. On this machine it started 2026-12-05 and ends about 2026-12-19; after that a rerun needs a paid licence ([pricing](https://www.ilograph.com/pricing.html)).

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): fresh session, `PROMPT.md` once, agent writes Ilograph YAML ([spec](https://www.ilograph.com/docs/spec/)), for example `work/k8s.ilograph`.
2. Open, export and record:

       python3 scripts/bench.py run ilograph --source work/k8s.ilograph \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   The adapter calls `node drive.mjs`. It starts the app through Playwright's Electron driver with `--no-sandbox`, opens the file with File > Open (a path on the command line is ignored), and uses the app's own File > Export to Image... (PNG, default 1600x1000 window at 2x). The PNG includes the app's editor and notes panes.
3. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

Re-render the saved drawing only: `--source results/ilograph/agent-20261205-01/source.ilograph --repeat`.

## Harness used

Kiro, KiroCrew worker session. No MCP or CLI exists; the app is driven by `drive.mjs` in the background (no screen takeover).

## Change it

- **Different prompt:** `--prompt <version>`; give the host `prompts/<version>.md`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; pass `--model`, `--harness`, `--harness-version`, or use `--host-cmd 'claude -p --append-system-prompt "Reply with only Ilograph YAML in one code block."'` (not re-run).
- **Add or swap a skill:** Ilograph's own skill ([ilograph/skills](https://github.com/ilograph/skills), `/generate-ilograph`) writes sequence diagrams of a codebase; it was not used because it does not fit this prompt. To try it: install it in the host, then `--config agent+skill --skill generate-ilograph --skill-source https://github.com/ilograph/skills --skill-revision <commit>`.
- **Repeat:** `--repeat` makes a new run id and keeps old runs; without it, a run with the same prompt, configuration, skill, model and harness is skipped.
