# Diagrams (mingrammer): setup to repeat or vary this test

Recorded run: [results/diagrams/agent-20261205-01](../../results/diagrams/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: the install and render steps were re-run on 2026-12-05 in a scratch copy of the repo (fresh venv, `pip install diagrams==0.25.1`, `bench.py run diagrams --source results/diagrams/agent-20261205-01/source.py --repeat`, success). The host step was not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.7+ (3.15.0 here) | system | owner |
| Graphviz `dot` (Diagrams draws through it) | 16.1.2 | `brew install graphviz` | **owner, in their own Terminal** |
| diagrams (PyPI) | 0.25.1 (with graphviz wrapper 0.20.3) | local venv, below | anyone |

    python3 -m venv tools/diagrams/.venv
    tools/diagrams/.venv/bin/pip install diagrams==0.25.1

The venv is git-ignored (`tools/*/.venv/`).

## Keys

None.

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): fresh session, `PROMPT.md` once, agent writes a Python file that uses `diagrams` and saves `export.png` (`Diagram(..., filename="export", outformat="png", show=False)`), for example `work/k8s.py`.
2. Render and record:

       python3 scripts/bench.py run diagrams --source work/k8s.py \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   `tools/diagrams/adapter.py` copies the file to `source.py` and runs it with the venv Python inside the run folder. The `.dot` file Diagrams also writes holds absolute icon paths; the original run dropped it.
3. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

Re-render the saved drawing only: `--source results/diagrams/agent-20261205-01/source.py --repeat`.

## Harness used

Kiro, KiroCrew worker session. No MCP.

## Change it

- **Different prompt:** `--prompt <version>`; give the host `prompts/<version>.md`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; pass `--model`, `--harness`, `--harness-version`. Non-interactive (not re-run): `--host-cmd 'claude -p --append-system-prompt "Reply with only a Python file using the diagrams library that writes export.png, in one code block."'`; note that text in `--settings`.
- **Add or swap a skill:** `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far.
- **Repeat:** `--repeat` makes a new run id and keeps old runs; without it, a run with the same prompt, configuration, skill, model and harness is skipped.
