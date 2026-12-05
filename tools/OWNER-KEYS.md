# What the owner must add or sign in to

Checked in official docs on 2026-12-05. Nothing here was signed in to or run. Keys go in `.env.local` (git-ignored, chmod 600), never in chat.

Per-tool details and sources: [cacoo](cacoo/NOTES.md), [creately](creately/NOTES.md), [eraser](eraser/NOTES.md), [figjam](figjam/NOTES.md), [gliffy](gliffy/NOTES.md), [icepanel](icepanel/NOTES.md), [lucidchart](lucidchart/NOTES.md), [mermaid-ai](mermaid-ai/NOTES.md), [miro](miro/NOTES.md), [todiagram](todiagram/NOTES.md), [whimsical](whimsical/NOTES.md), [omnigraffle](omnigraffle/NOTES.md), [simplediagrams](simplediagrams/NOTES.md), [ilograph](ilograph/NOTES.md). Every claim's doc URL is also in `tools.json` (`documentation_url`, `sources`).

| Tool | What to do | Free or paid | Doc |
|---|---|---|---|
| Eraser | Sign in once via OAuth when the MCP connects, **or** add `ERASER_API_KEY` to `.env.local` | Free (3 files, 3 AI credits) | [MCP docs](https://docs.eraser.io/mcp) |
| Mermaid AI | Sign in once via OAuth when the MCP connects; for AI generate, add `MERMAID_API_KEY` | Free login; API generate costs 25-30 credits | [MCP](https://mermaid.ai/docs/ai/mcp-server), [API skill](https://mermaid.ai/docs/guides/mermaid-api-skill) |
| ToDiagram | Sign in once via OAuth when the MCP connects | Free (drawing free, 3 saved docs) | [MCP](https://todiagram.com/mcp) |
| Whimsical | Sign in once via OAuth when the MCP connects | Free (50 board objects a month) | [MCP guide](https://github.com/WhimsicalCode/mcp-server-guide) |
| Lucidchart | Sign in once via OAuth when the MCP connects | Free plan supported | [Help](https://help.lucid.co/hc/en-us/articles/42578801807508-Integrate-Lucid-with-AI-tools-using-the-Lucid-MCP-server) |
| Miro | Sign in once via OAuth, pick a team; export image by hand | Free (100 MCP calls a day) | [MCP](https://developers.miro.com/docs/miro-mcp) |
| FigJam | Sign in once via OAuth to Figma | Free Starter (20 MCP calls a month) | [Figma MCP](https://help.figma.com/hc/en-us/articles/32132100833559) |
| IcePanel | Buy a paid plan, turn on OAuth write access, then sign in via OAuth | **Paid** (Growth $40/editor/mo, annual) | [MCP](https://docs.icepanel.io/integrations/mcp-server) |
| Creately | Draw by hand with in-app AI, export, import file | Export needs **Pro** (paid); Free has 45-shape cap | [AI help](https://creately.com/help/ai/using-creately-ai/), [Plans](https://creately.com/plans/) |
| Gliffy | Draw by hand in Confluence Cloud (Create with AI or Rovo agent), export, import file | Free up to 10 users; needs a Confluence Cloud site | [Rovo agent](https://help.gliffy.com/confluence/Content/GliffyConfluence/Create-diagram-from-prompt.htm) |
| Cacoo | Draw by hand (no AI, no API drawing), export, import file; optional `CACOO_API_KEY` for SVG export | Unknown (pricing page 404) | [API v2](https://cacoo.com/api/v2/llms.txt) |
| OmniGraffle | Install OmniGraffle 7 from omnigroup.com/download, launch it, sign in with an Omni Account (starts the trial). Then let an agent run one Omni Automation script (approve the Script Security sheet once), or draw by hand and import | 14-day trial after Omni Account sign-in, then **paid** (price not checked) | [Omni Automation](https://omni-automation.com/omnigraffle/index.html), [trial](https://support.omnigroup.com/trial-versions/) |
| SimpleDiagrams | Export by hand (steps below). The skill already drew the document | 7-day trial from the website, or one-time App Store purchase | [skill](https://github.com/mcquilleninteractive/simplediagrams-diagram-skill), [app](https://simplediagrams.com/) |
| Ilograph | Nothing now. The Desktop trial started 2026-12-05 and ends about 2026-12-19; a rerun after that needs a licence | 14-day trial, no registration; then $11.99/month billed yearly or $14.99 monthly | [pricing](https://www.ilograph.com/pricing.html) |
| EventCatalog (B) | Nothing: local `eventcatalog dev`, no account | Free, open source | [Studio MCP tools](https://www.eventcatalog.dev/docs/development/studio/reference) |

The other B tools (cdk-dia, Cloudcraft, Cloudviz, InfraMap, Lucid Cloud Accelerator) need nothing: they cannot draw this prompt.

## SimpleDiagrams: manual export

The skill made the document. Only the Mac app can turn it into an image.

1. Open `results/simplediagrams/agent-plus-skill-20261205-01/source.simplediagram` in SimpleDiagrams 5.4.2. Do not edit it.
2. Export the page as PNG with the app's own export, to `<download-folder>/simplediagrams/export.png`.
3. From the repo root, run:

```sh
python3 scripts/bench.py import simplediagrams --config agent+skill \
  --skill simplediagrams-diagram-skill \
  --skill-source https://github.com/mcquilleninteractive/simplediagrams-diagram-skill \
  --skill-revision 8a191fd \
  --edition "SimpleDiagrams 5.4.2 + simplediagrams-diagram-skill 0.7.0, local" \
  --workflow "agent with skill; PNG exported by hand in the SimpleDiagrams app" \
  --provenance "Document from run agent-plus-skill-20261205-01 (skill output, not edited), exported to PNG by the owner in SimpleDiagrams 5.4.2" \
  --source results/simplediagrams/agent-plus-skill-20261205-01/source.simplediagram/document.json \
  --export <download-folder>/simplediagrams/export.png \
  --tool-version "SimpleDiagrams 5.4.2; skill 0.7.0 (git 8a191fd)" \
  --harness "Kiro (KiroCrew worker session)" \
  --route "Official agent skill writes .simplediagram; image exported by hand in the Mac app"
python3 scripts/bench.py build
python3 scripts/bench.py check
```

This makes a new run folder next to the first one. The first run stays as the record of the skill step.
