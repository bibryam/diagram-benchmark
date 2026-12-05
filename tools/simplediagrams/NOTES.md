# SimpleDiagrams notes

- Edition: SimpleDiagrams 5.4.2 for macOS 15+, DMG from https://simplediagrams.com/desktop/download/mac/ (downloaded with curl, no account). Plus the official agent skill `simplediagrams-diagram-skill` 0.7.0 (https://github.com/mcquilleninteractive/simplediagrams-diagram-skill, MIT, commit 8a191fd).
- Cost and account: the home page says "Try it free for 7 days with the download from our website, or buy it once on the Mac App Store" and "The Mac App Store edition has no trial" (https://simplediagrams.com/, read 2026-12-05). The app binary holds a keychain-based trial clock. The download needed no sign-in. The app itself was not launched, so it is not confirmed that the trial starts without a signup.
- MCP: none found. The skill is the agent route.
- What the skill does: the host agent writes a JSON spec; `scripts/build_diagram.py` checks it and writes a new `.simplediagram` package (format 21, opens in SimpleDiagrams 5.4.0+). `scripts/preview_diagram.py` writes a wireframe SVG of frames only, not the app's rendering. The skill does not export images.
- Export: only inside the app. The app has no command-line export and no AppleScript dictionary (no `.sdef` in the bundle). Driving the app's window would take over the owner's screen, which this run was told not to do. So export is a **manual import**.
- Run `agent-plus-skill-20261205-01`: spec written once and built once (24 shapes, 16 connectors, 0 errors, 1 warning: 5 pairs of connectors cross). `source.simplediagram/` and `source.spec.json` are in the run folder. The skill made the drawing; the image is the owner's manual export (see below).
- Setup (inside `tools/simplediagrams/bin/`, gitignored):
  1. `curl -L -o bin/SimpleDiagrams-5.4.2.dmg https://simplediagrams.com/desktop/download/mac/`, then copy `SimpleDiagrams.app` out of the mounted DMG (no install into /Applications).
  2. `git clone https://github.com/mcquilleninteractive/simplediagrams-diagram-skill bin/skill`
  3. The builder needs Python 3.10+ and Pydantic 2 (the local Pydantic 2.14.1 was used, no `uv`).
- Build: `python3 bin/skill/scripts/build_diagram.py SPEC.json NEW.simplediagram`
- Export (done 2026-12-05, manual): the owner opened that `source.simplediagram` in the SimpleDiagrams app and exported a PNG by hand, with no edits reported. It was copied unchanged to the run as `export.png` (1568x1438, sha256 `f9603175f82b15845e21e2a9765b61a28aa49b9c55282397823bd5dd6bad3ca2`). The app version used for the export is unknown: the source file does not store it and the app bundle was not readable from the repo. All 24 shape labels and 16 connector labels from `document.json` show in the PNG; three connector labels are cut off where they cross shapes. run.json now says export success, preview `export.png`, and tools.json says tested.
- Not measured: time, cost. Model id unknown.
