# D2: setup to repeat or vary this test

Recorded run: [results/d2/agent-20261205-01](../../results/d2/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [README.md](README.md).

Status of this guide: the render step was re-run on 2026-12-05 from the saved `source.d2` in a scratch copy of the repo (`bench.py run d2 --source ...`, success). The host step (an agent writing D2) was not re-run.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ (3.15.0 here) | system | owner |
| D2 CLI (has the MCP server built in) | v0.10.1 | see below, local copy in `tools/d2/bin/` (git-ignored) | anyone |

    curl -L -o d2.tgz https://github.com/terrastruct/d2/releases/download/v0.10.1/d2-v0.10.1-macos-arm64.tar.gz
    tar xzf d2.tgz && mkdir -p tools/d2/bin && cp d2-v0.10.1/bin/d2 tools/d2/bin/d2
    tools/d2/bin/d2 --version      # v0.10.1

Other platforms: pick the matching file on the [v0.10.1 release page](https://github.com/terrastruct/d2/releases/tag/v0.10.1), or set `D2_BIN` to any `d2` v0.10.0 or later.

## Keys

None. No account, no cost.

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): start a fresh agent session, give it `PROMPT.md` once, and ask it to write D2 source to a file, for example `work/k8s.d2`. The original host also knew it was drawing for D2 (it had read the benchmark brief).
2. Render and record:

       python3 scripts/bench.py run d2 --config agent --source work/k8s.d2 \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   The adapter (`tools/d2/adapter.py`) starts `d2 mcp` over stdio, calls `check`, then `render` as SVG and PNG (longest side 2400 px, elk layout). It writes `results/d2/<new run id>/` with `source.d2`, `export.svg`, `export.png`, `mcp-calls.json` and `run.json`.
3. Rebuild pages: `python3 scripts/bench.py build && python3 scripts/bench.py check`.

To re-render only the saved drawing (no agent), use the recorded source: `--source results/d2/agent-20261205-01/source.d2 --repeat`.

## Harness used

Kiro, in a KiroCrew worker session (KiroCrew 0.15.0-rc.3). The agent wrote the D2 text; the adapter did the rest. No MCP config was needed in the harness, because the adapter speaks to `d2 mcp` itself.

## Change it

- **Different prompt:** add `--prompt <version>` (reads `prompts/<version>.md`) and give the host that file instead of `PROMPT.md`. Example: `python3 scripts/bench.py run d2 --source work/k8s.d2 --prompt kubernetes-v2`. See [prompts/README.md](../../prompts/README.md) for how to add a version.
- **Different model or harness:** run the host step in Claude Code, Codex or Kiro, then pass what you used: `--model "<id>" --harness "Claude Code" --harness-version "$(claude --version)"`. Non-interactive (not re-run): `--host-cmd 'claude -p --append-system-prompt "Reply with only D2 source in one code block."'`; the prompt goes in on stdin, the first code block of the reply becomes the source. Put that system text in `--settings` too. Any other host that reads stdin and prints D2 works the same way.
- **Add or swap a skill:** install the skill in the host (or tell the host to read its `SKILL.md`), then run with `--config agent+skill --skill <name> --skill-source <repo URL> --skill-revision <commit>`. No D2 skill was used so far.
- **Repeat:** add `--repeat`. It makes a new run id (`agent-YYYYMMDD-NN`) and keeps every old run. Without `--repeat`, `run` skips when a successful run already has the same prompt, configuration, skill, model and harness.
