# Diagrams (mingrammer) notes

- Edition: diagrams 0.25.1 from PyPI (MIT), with its dependency graphviz (Python wrapper) 0.20.3. Rendering uses the Graphviz `dot` binary, here 16.1.2.
- Graphviz underneath: the library builds a Graphviz graph and calls `dot` to lay it out and draw it. The images are still Diagrams' own output (its icons, cluster styles, orthogonal edges), but the layout engine is Graphviz.
- MCP: none official. Route: host agent writes Python, the library renders. Workflow "agent via CLI".
- Install (docs: diagrams.mingrammer.com/docs/getting-started/installation): Python 3.7+, Graphviz installed, then
  `python3 -m venv tools/diagrams/.venv && tools/diagrams/.venv/bin/pip install diagrams`. The venv is local only; add `tools/*/.venv/` to .gitignore.
- Adapter: `tools/diagrams/adapter.py` copies the source to `source.py` and runs it with the venv Python in the run folder. The source must write `export.png` (`filename="export"`).
- Run: `python3 scripts/bench.py run diagrams --source FILE.py`
- Run `agent-20261205-01`: first drawing kept, no edits or rerolls. PNG 1768x2273. The library also wrote `export.dot`; it was dropped because it holds absolute local icon paths. SVG was not asked for: Diagrams SVG links icons by local path too.
- Python used: 3.15.0. Not measured: time, cost. Model id unknown.
