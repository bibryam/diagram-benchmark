# Archi: setup to repeat or vary this test

Recorded run: [results/archi/agent-20261205-01](../../results/archi/agent-20261205-01/) (prompt `kubernetes-v1`, configuration `agent`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record and adapter. Not re-run (the Archi app is not in this checkout).

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python | 3.9+ | system | owner |
| Archi (bundles its own Java) | 5.12.0, macOS Apple Silicon | copy `Archi.app` into `tools/archi/bin/` (git-ignored), below | **owner downloads the app** |

1. Download `Archi-Mac-Silicon-5.12.0.dmg` from [archimatetool.com/download](https://www.archimatetool.com/download/) and check its SHA-256 against the official checksum file.
2. Copy the app out without installing it:

       hdiutil attach -nobrowse -readonly -mountpoint tools/archi/bin/mnt Archi-Mac-Silicon-5.12.0.dmg
       cp -R tools/archi/bin/mnt/Archi.app tools/archi/bin/
       hdiutil detach tools/archi/bin/mnt

   Or set `ARCHI_APP` to an `Archi.app` you already have.
3. First CLI start creates Archi's workspace in your user Library folder. Test: `tools/archi/bin/Archi.app/Contents/MacOS/Archi -application com.archimatetool.commandline.app -consoleLog -nosplash --help`.

## Keys

None. Archi is free (MIT).

## Reproduce the run from a clean checkout

1. Host step (manual, done by the agent): fresh session, `PROMPT.md` once, agent writes an ArchiMate Open Exchange XML file (elements, relationships, one view with coordinates), for example `work/k8s.xml`.
2. Import, render and record:

       python3 scripts/bench.py run archi --source work/k8s.xml \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>"

   `tools/archi/adapter.py` runs `--xmlexchange.import source.xml --saveModel model.archimate`, then `--loadModel model.archimate --html.createReport <temp>`, and copies the view PNG from Archi's HTML report to `export.png`. The CLI has no direct image export.
3. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

Re-render the saved drawing only: `--source results/archi/agent-20261205-01/source.xml --repeat`.

## Harness used

Kiro, KiroCrew worker session. No MCP (none official).

## Change it

- **Different prompt:** `--prompt <version>`; give the host `prompts/<version>.md`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** host step in another agent; pass `--model`, `--harness`, `--harness-version`. `--host-cmd 'claude -p --append-system-prompt "Reply with only an ArchiMate Open Exchange XML file with one view, in one code block."'` should work the same way (not re-run).
- **Add or swap a skill:** `--config agent+skill --skill <name> --skill-source <URL> --skill-revision <commit>`. None used so far. Community Archi MCP servers exist but are not official and were not used.
- **Repeat:** `--repeat` makes a new run id and keeps old runs; without it, a run with the same prompt, configuration, skill, model and harness is skipped.
