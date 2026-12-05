# SimpleDiagrams notes

- Edition: SimpleDiagrams 5.4.2 for macOS 15+, DMG from https://simplediagrams.com/desktop/download/mac/ (downloaded with curl, no account). Plus the official agent skill `simplediagrams-diagram-skill` 0.7.0 (https://github.com/mcquilleninteractive/simplediagrams-diagram-skill, MIT, commit 8a191fd).
- Cost and account: the home page says "Try it free for 7 days with the download from our website, or buy it once on the Mac App Store" and "The Mac App Store edition has no trial" (https://simplediagrams.com/, read 2026-12-05). The app binary holds a keychain-based trial clock. The download needed no sign-in. The app itself was not launched, so it is not confirmed that the trial starts without a signup.
- MCP: none found. The skill is the agent route.
- What the skill does: the host agent writes a JSON spec; `scripts/build_diagram.py` checks it and writes a new `.simplediagram` package (format 21, opens in SimpleDiagrams 5.4.0+). `scripts/preview_diagram.py` writes a wireframe SVG of frames only, not the app's rendering. The skill does not export images.
- Export: only inside the app. The app has no command-line export and no AppleScript dictionary (no `.sdef` in the bundle). Driving the app's window would take over the owner's screen, which this run was told not to do. So export is a **manual import**.
- Run `agent-plus-skill-20261205-01`: spec written once and built once (24 shapes, 16 connectors, 0 errors, 1 warning: 5 pairs of connectors cross). `source.simplediagram/` and `source.spec.json` are in the run folder. No image yet. run.json says generation success, export not-attempted.
- Setup (inside `tools/simplediagrams/bin/`, gitignored):
  1. `curl -L -o bin/SimpleDiagrams-5.4.2.dmg https://simplediagrams.com/desktop/download/mac/`, then copy `SimpleDiagrams.app` out of the mounted DMG (no install into /Applications).
  2. `git clone https://github.com/mcquilleninteractive/simplediagrams-diagram-skill bin/skill`
  3. The builder needs Python 3.10+ and Pydantic 2 (the local Pydantic 2.14.1 was used, no `uv`).
- Build: `python3 bin/skill/scripts/build_diagram.py SPEC.json NEW.simplediagram`
- Owner step to finish (manual import): open `results/simplediagrams/agent-plus-skill-20261205-01/source.simplediagram` in SimpleDiagrams 5.4.2 (7-day trial, or the App Store purchase), export the page as PNG with the app's own export, then run `python3 scripts/bench.py import simplediagrams ...` per the repo README so the PNG is attached to this run.
- Not measured: time, cost. Model id unknown.
