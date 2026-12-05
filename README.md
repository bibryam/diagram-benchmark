# Diagram Benchmark

One Kubernetes prompt, drawn by different AI diagramming tools and skills.

<details>
<summary><b>The prompt</b> (<code>kubernetes-v1</code>, same text for every tool)</summary>

Paste it into a fresh session, once, with no follow-ups. The copy below is generated from [PROMPT.md](PROMPT.md); `python3 scripts/bench.py check` fails if the two differ.

Prompt version `kubernetes-v1`, SHA-256 `729feb2e18fe26d86f80437d6c27c76da8bfc7725c7ab75c35edee10e4923e45`. Canonical file: [PROMPT.md](PROMPT.md).

````text
Draw a Kubernetes architecture diagram for a software engineer who understands containers and is new to Kubernetes. Show what happens when a developer runs `kubectl apply -f deployment.yaml` for a Deployment with two replicas. Use one Pod on each worker as the example outcome.

Place kubectl outside the cluster. Inside the cluster, show the control plane and two worker nodes. In the control plane, include the API server, etcd, controller manager, and scheduler. On each worker, show a kubelet, a container runtime, and a Pod containing one application container.

Show these interactions:
- kubectl submits the Deployment to the API server. The API server reads and writes cluster state in etcd.
- Within the controller manager, the Deployment controller watches Deployments and creates a ReplicaSet. The ReplicaSet controller watches ReplicaSets and creates two Pod objects. Both controllers watch and write through the API server.
- The scheduler watches the API server for unassigned Pods and records a node assignment for each Pod through the API server.
- Each kubelet watches the API server for Pods assigned to its node and asks its local container runtime to start their containers.

Produce one diagram. Use short verb phrases to label interactions. Make it clear which components run on each node, which API objects each controller creates, and which container runs inside each Pod. Choose the layout and visual style yourself. Keep the diagram readable at a glance.
````

</details>

<table>
<tr><td align="center" valign="top"><a href="results/archi/README.md"><img src="results/archi/agent-20261205-01/export.png" width="280" alt="Archi, agent"></a><br><a href="results/archi/README.md"><b>Archi</b></a><br>agent</td><td align="center" valign="top"><a href="results/archify/README.md"><img src="results/archify/agent-20261205-01/preview.png" width="280" alt="Archify, agent + skill"></a><br><a href="results/archify/README.md"><b>Archify</b></a><br>agent + skill</td><td align="center" valign="top"><a href="results/d2/README.md"><img src="results/d2/agent-20261205-01/export.png" width="280" alt="D2, agent"></a><br><a href="results/d2/README.md"><b>D2</b></a><br>agent</td></tr>
<tr><td align="center" valign="top"><a href="results/diagrams/README.md"><img src="results/diagrams/agent-20261205-01/export.png" width="280" alt="Diagrams (mingrammer), agent"></a><br><a href="results/diagrams/README.md"><b>Diagrams (mingrammer)</b></a><br>agent</td><td align="center" valign="top"><a href="results/drawio/README.md"><img src="results/drawio/agent-20261205-01/export.png" width="280" alt="draw.io, agent"></a><br><a href="results/drawio/README.md"><b>draw.io</b></a><br>agent</td><td align="center" valign="top"><a href="results/drawago/README.md"><img src="results/drawago/agent-20261205-01/export.png" width="280" alt="Drawago, agent"></a><br><a href="results/drawago/README.md"><b>Drawago</b></a><br>agent</td></tr>
<tr><td align="center" valign="top"><a href="results/eventcatalog/README.md"><img src="results/eventcatalog/agent-20261205-01/preview.png" width="280" alt="EventCatalog, agent"></a><br><a href="results/eventcatalog/README.md"><b>EventCatalog</b></a><br>agent</td><td align="center" valign="top"><a href="results/excalidraw/README.md"><img src="results/excalidraw/agent-claude-20261205-01/export.png" width="280" alt="Excalidraw, agent, Claude Code"></a><br><a href="results/excalidraw/README.md"><b>Excalidraw</b></a><br>agent, Claude Code</td><td align="center" valign="top"><a href="results/graphviz/README.md"><img src="results/graphviz/agent-20261205-01/export.png" width="280" alt="Graphviz, agent"></a><br><a href="results/graphviz/README.md"><b>Graphviz</b></a><br>agent</td></tr>
<tr><td align="center" valign="top"><a href="results/ilograph/README.md"><img src="results/ilograph/agent-20261205-01/export.png" width="280" alt="Ilograph, agent"></a><br><a href="results/ilograph/README.md"><b>Ilograph</b></a><br>agent</td><td align="center" valign="top"><a href="results/likec4/README.md"><img src="results/likec4/agent-20261205-01/preview.png" width="280" alt="LikeC4, agent"></a><br><a href="results/likec4/README.md"><b>LikeC4</b></a><br>agent</td><td align="center" valign="top"><a href="results/mermaid/README.md"><img src="results/mermaid/agent-20261205-01/export.png" width="280" alt="Mermaid, agent"></a><br><a href="results/mermaid/README.md"><b>Mermaid</b></a><br>agent</td></tr>
<tr><td align="center" valign="top"><a href="results/plantuml/README.md"><img src="results/plantuml/agent-20261205-01/preview.png" width="280" alt="PlantUML, agent"></a><br><a href="results/plantuml/README.md"><b>PlantUML</b></a><br>agent</td><td align="center" valign="top"><a href="results/simplediagrams/README.md"><img src="results/simplediagrams/agent-plus-skill-20261205-01/export.png" width="280" alt="SimpleDiagrams, agent + skill"></a><br><a href="results/simplediagrams/README.md"><b>SimpleDiagrams</b></a><br>agent + skill</td><td align="center" valign="top"><a href="results/structurizr/README.md"><img src="results/structurizr/agent-20261205-01/export.png" width="280" alt="Structurizr, agent"></a><br><a href="results/structurizr/README.md"><b>Structurizr</b></a><br>agent</td></tr>
<tr><td align="center" valign="top"><a href="results/tldraw/README.md"><img src="results/tldraw/agent-20261205-01/export.png" width="280" alt="tldraw, agent"></a><br><a href="results/tldraw/README.md"><b>tldraw</b></a><br>agent</td></tr>
</table>

First completed drawing per configuration, mistakes included. Click a picture for the run facts.

**No picture yet.** Needs a sign-in or key: [Cacoo](tools/cacoo/NOTES.md), [Creately](tools/creately/NOTES.md), [Eraser](tools/eraser/NOTES.md), [FigJam](tools/figjam/NOTES.md), [Gliffy](tools/gliffy/NOTES.md), [IcePanel](tools/icepanel/NOTES.md), [Lucidchart](tools/lucidchart/NOTES.md), [Mermaid AI](tools/mermaid-ai/NOTES.md), [Miro](tools/miro/NOTES.md), [ToDiagram](tools/todiagram/NOTES.md), [Whimsical](tools/whimsical/NOTES.md). Blocked: [OmniGraffle](tools/omnigraffle/NOTES.md). Cannot draw from a prompt: [cdk-dia](https://github.com/pistazie/cdk-dia), [Cloudcraft](https://www.cloudcraft.co), [Cloudviz](https://cloudviz.io), [InfraMap](https://github.com/cycloidio/inframap), [Lucid Cloud Accelerator](https://lucid.co/enterprise/cloud-accelerator).

- Article: [Architecture Diagramming Tools and AI Generators](https://generativeprogrammer.com/p/architecture-diagramming-tools-and)
- How results are scored: [RUBRIC.md](RUBRIC.md)
- Every run and tool status: [results/README.md](results/README.md), catalog [tools.json](tools.json)
- Run or contribute: [CONTRIBUTING.md](CONTRIBUTING.md)
- Credit and license: by Bilgin Ibryam, tool list from [the article](https://generativeprogrammer.com/p/architecture-diagramming-tools-and), idea from Simon Willison's [pelican-bicycle](https://github.com/simonw/pelican-bicycle). Text CC BY 4.0, code MIT, see [LICENSE.md](LICENSE.md). Credit line: "Tested with Diagram Benchmark by Bilgin Ibryam."
