# SimpleDiagrams (agent skill): setup to repeat or vary this test

Recorded run: [results/simplediagrams/agent-plus-skill-20261205-01](../../results/simplediagrams/agent-plus-skill-20261205-01/) (prompt `kubernetes-v1`, configuration `agent+skill`, skill simplediagrams-diagram-skill 0.7.0 at `8a191fd`, Kiro worker session, model unknown). More detail: [NOTES.md](NOTES.md).

Status of this guide: written from the run record and NOTES.md. Not re-run. The export step is manual by design.

## Prerequisites

| What | Version used | Install | Who |
|---|---|---|---|
| Python + Pydantic 2 | Python 3.10+, Pydantic 2.14.1 (no `uv`) | `python3 -m venv tools/simplediagrams/.venv && tools/simplediagrams/.venv/bin/pip install "pydantic>=2,<3"` | anyone |
| Skill | simplediagrams-diagram-skill 0.7.0, commit `8a191fd` | git clone, below | anyone |
| SimpleDiagrams app (export only) | 5.4.2 for macOS 15+ (app version used for the export: unknown) | website DMG with a 7-day trial, or Mac App Store purchase | **owner** |

    mkdir -p tools/simplediagrams/bin
    git clone https://github.com/mcquilleninteractive/simplediagrams-diagram-skill tools/simplediagrams/bin/skill
    git -C tools/simplediagrams/bin/skill checkout 8a191fd
    curl -L -o tools/simplediagrams/bin/SimpleDiagrams-5.4.2.dmg https://simplediagrams.com/desktop/download/mac/

Copy `SimpleDiagrams.app` out of the mounted DMG (no install into /Applications needed). `tools/*/bin/` is git-ignored.

## Keys

None. The app needs its trial or a purchase.

## Reproduce the run from a clean checkout

No `adapter.py`.

1. Host step (agent with the skill): fresh session, `PROMPT.md` once. The agent reads the skill's `SKILL.md` and writes a JSON spec, `work/sd/source.spec.json`.
2. Build the document (the skill's builder checks the spec):

       tools/simplediagrams/.venv/bin/python tools/simplediagrams/bin/skill/scripts/build_diagram.py work/sd/source.spec.json work/sd/source.simplediagram

3. **Manual, by the owner:** open `work/sd/source.simplediagram` in the SimpleDiagrams app and export a PNG by hand to `work/sd/export.png`. Make no edits. The app has no CLI or AppleScript export, and agents must not drive the owner's screen.
4. Record:

       python3 scripts/bench.py import simplediagrams --config agent+skill \
         --skill simplediagrams-diagram-skill --skill-source https://github.com/mcquilleninteractive/simplediagrams-diagram-skill --skill-revision 8a191fd \
         --edition "SimpleDiagrams 5.4.2 + simplediagrams-diagram-skill 0.7.0" --workflow "agent with skill; PNG exported by the owner in the app (manual)" \
         --source work/sd/source.spec.json --export work/sd/export.png \
         --tool-version "SimpleDiagrams <app version>; skill 0.7.0" --route "Official agent skill; app export by hand" \
         --model "<model id>" --harness "Kiro (KiroCrew worker session)" --harness-version "<version>" \
         --provenance "<who exported, when, edits or none>"

   `import` keeps one `--source` file; copy the `.simplediagram` package into the new run folder by hand, as the original run did.
5. `python3 scripts/bench.py build && python3 scripts/bench.py check`.

## Harness used

Kiro, KiroCrew worker session, reading the skill from the clone.

## Change it

- **Different prompt:** give the host `prompts/<version>.md` and add `--prompt <version>` to `import`. Rules: [prompts/README.md](../../prompts/README.md).
- **Different model or harness:** install the skill in Claude Code, Codex or Kiro (for Claude Code, under `.claude/skills/` of the work folder; not re-run), do the host step, and set `--model`, `--harness`, `--harness-version` on `import`.
- **Add or swap a skill:** a newer skill version is a new `--skill-revision`; check out that commit first. Old runs keep theirs.
- **Repeat:** run `import` again; each import makes a new run id and keeps old runs.
