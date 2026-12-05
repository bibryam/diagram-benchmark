# Graphviz: setup to repeat or vary this test

Recorded run: [results/graphviz/agent-20261205-01](../../results/graphviz/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: the render step was re-run on 2026-12-05 from the saved `source.dot` in a scratch copy of the repo (`bench.py run graphviz --source ... --repeat`, success). The host step was not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Graphviz `dot` | 16.1.2 (Homebrew bottle, macOS arm64) | `brew install graphviz` | **owner, in their own Terminal** (Homebrew failed inside the agent sandbox) |

Check: `dot -V` prints `dot - graphviz version 16.1.2 (20261121.0218)`. Homebrew installs the newest version; to use another binary set `DOT_BIN`.

## Keys

None.

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): fresh session, `PROMPT.md` once, agent writes DOT to a file, for example `work/k8s.dot`.
2. Render and record:

       python3 scripts/bench.py run graphviz --source work/k8s.dot \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   `tools/graphviz/adapter.py` copies the file to `source.dot` and runs `dot -Tsvg` and `dot -Tpng` (default DPI).
3. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

Re-render the saved drawing only: `--source results/graphviz/agent-20261205-01/source.dot --repeat`.

## Harness used

Kiro, KiroCrew worker session. No MCP (Graphviz has no official one).

## Change it

- **Different prompt:** `--prompt <version>` and give the host `prompts/<version>.md`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** run the host step in another agent and pass `--model`, `--harness`, `--harness-version`. Non-interactive (not re-run): `--host-cmd 'claude -p --append-system-prompt "Reply with only Graphviz DOT in one code block."'`, and note that text in `--settings`.
- **Add or swap a skill:** `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`, with the skill installed in the host. None used so far.
- **Repeat:** `--repeat` makes a new run id and keeps old runs. Without it, `run` skips when the same prompt, configuration, skill, model and harness already succeeded.
