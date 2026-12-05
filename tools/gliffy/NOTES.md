# Gliffy: setup and how to run later

Status 2026-12-05: **docs read, not run.** No sign-in used.

## Verified from official docs (read 2026-12-05)

Sources: https://help.gliffy.com/confluence/Content/GliffyConfluence/gliffy-ai-faq.htm, https://help.gliffy.com/confluence/Content/GliffyConfluence/Create-diagram-from-prompt.htm, https://www.gliffy.com/pricing

| Question | Answer |
|---|---|
| Edition | Gliffy Diagrams for Confluence Cloud. AI is in Confluence Cloud only. |
| AI | "Create with AI": text prompt makes a template diagram, refine it as Mermaid, then it becomes a Gliffy diagram. Also the Gliffy Diagram agent in Atlassian Rovo chat. |
| MCP / API | None found. Our host agent cannot reach it. |
| Export | JPEG, PNG, SVG from the app. |
| Cost | Free up to 10 users; $3.80/user/month for 11-100. Needs a Confluence Cloud site. |

## Owner must do

- Manual only. In a Confluence Cloud site with Gliffy installed: Create with AI (or Rovo > Gliffy Diagram agent), paste the exact `PROMPT.md`, export PNG/SVG, import the file.

## Not checked

- Whether Rovo is on the owner's Confluence plan.
- Whether the AI output for an architecture prompt is a flowchart (docs list flowchart, sequence, class, ERD types).
