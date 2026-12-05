# OmniGraffle: setup and how to run later

Status 2026-12-05: **blocked, not run.** Docs read. Not installed. No account, no trial, no purchase.

## Verified from official docs (read 2026-12-05)

| Question | Answer | Source |
|---|---|---|
| Current version | OmniGraffle 7.26.1 for Mac (macOS 14+). OmniGraffle 8.0 is in public test builds (macOS 15+), not released. | [download](https://www.omnigroup.com/download), [release notes](https://www.omnigroup.com/releasenotes/omnigraffle), [test builds](https://omnistaging.omnigroup.com/omnigraffle/) |
| Trial | 14-day free trial, full features. It starts **only after signing in with an Omni Account** in the app. No charge after it ends; the app falls back to a viewer. | [trial versions](https://support.omnigroup.com/trial-versions/), [unlocking apps](https://support.omnigroup.com/unlocking-apps/) |
| Official AI / MCP | None shipped. Omni Group says it is thinking about "first-class MCP support" (via Omni Automation or App Intents). Omni Automation plug-ins can call Apple Foundation Models, but that is not a diagram generator. | [Omni Roadmap 2026, post-WWDC](https://www.omnigroup.com/blog/omni-roadmap-2026-post-wwdc-update) |
| Community MCP | omnigraffle-bindcraft (single maintainer). Not official, not used. | third-party summary only, [supergood.ai](https://supergood.ai/api-report-card/omnigraffle) |
| Scripting | Omni Automation (JavaScript) runs inside the app. From the shell: `osascript -e 'tell application "OmniGraffle" to evaluate javascript "..."'` (example posted by Omni staff). | [omni-automation.com](https://omni-automation.com/omnigraffle/index.html), [Omni forum post](https://discourse.omnigroup.com/t/new-omni-automation-api-available-for-looking-up-omni-automation-api-as-typescript-declarations/71552) |
| Export | `document.makeFileWrapper(name, type)`; writable types include `public.png` and `public.svg-image`. | [export docs](https://omni-automation.com/omnigraffle/export.html) |
| Headless? | **No.** The app must be running. Scripts sent from outside the app (osascript counts) show a modal Script Security sheet each time, unless the owner sets the `OJSBypassPreviews` preference. | [script security](https://omni-automation.com/script-security.html) |

## Checked on this Mac

- `ls /Applications | grep -i omni`: nothing. `~/Applications`: nothing. Spotlight for `com.omnigroup.OmniGraffle*`: nothing.

## Blocker

- Not installed, and the trial needs an Omni Account sign-in. The brief forbids sign-up or an account trial. So no run.

## Owner must do (to unblock)

1. Download OmniGraffle 7.26.1 from https://www.omnigroup.com/download and put it in /Applications.
2. Launch it once and sign in with an Omni Account. This starts the 14-day trial.
3. Then pick one:
   - **Agent route.** Tell the agent it may run. It writes one Omni Automation script from `PROMPT.md`, sends it with `osascript ... evaluate javascript`, and exports PNG and SVG. You click **Run** on the Script Security sheet once. (Setting `OJSBypassPreviews` would skip that sheet, but it lowers a security check; your call.)
   - **Manual route.** Draw `PROMPT.md` yourself, export PNG/SVG, import the files.

## Not checked

- Price of Standard and Pro.
- The exact AppleScript app name for v7 ("OmniGraffle" vs "OmniGraffle 7"); the Omni example uses "OmniGraffle".
- How the FileWrapper is written to a path from a script (the write call), and whether SVG export keeps text as text.
- Whether OmniGraffle 8 test builds add MCP. Release notes for 8.0 were not read.
- The community MCP server was not installed or tried.
