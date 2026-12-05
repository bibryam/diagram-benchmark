# Diagram Benchmark

One Kubernetes prompt, drawn by different AI diagramming tools. Inspired by Simon Willison's [pelican-bicycle](https://github.com/simonw/pelican-bicycle).

## Want your tool tested?

1. **Try the prompt.** Paste it into a fresh session, once, with no follow-ups.
2. **Check the setup.** Each tested tool has a `SETUP.md` (linked below) with the exact versions, harness and commands. [CONTRIBUTING.md](CONTRIBUTING.md) explains the rules and the runner.
3. **Open an issue** to ask for a tool, a newer version, or another model: [request a tool](../../issues/new?template=tool-request.md).
4. **I run every tool myself**, the same way, and add the first completed drawing here, mistakes included.

<details>
<summary><b>The prompt</b> (<code>kubernetes-v1</code>, same text for every tool)</summary>

The copy below is generated from [PROMPT.md](PROMPT.md); `python3 scripts/bench.py check` fails if the two differ.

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

## Results

First completed drawing per configuration. Click a picture for the run facts.

### Archi

agent · [run details](results/archi/README.md) · [setup](tools/archi/SETUP.md)

<a href="results/archi/README.md"><img src="results/archi/agent-20261205-01/export.png" width="720" alt="Archi, agent"></a>

### Archify

agent + skill · [run details](results/archify/README.md) · [setup](tools/archify/SETUP.md)

<a href="results/archify/README.md"><img src="results/archify/agent-20261205-01/preview.png" width="720" alt="Archify, agent + skill"></a>

### D2

agent · [run details](results/d2/README.md) · [setup](tools/d2/SETUP.md)

<a href="results/d2/README.md"><img src="results/d2/agent-20261205-01/export.png" width="720" alt="D2, agent"></a>

### Diagrams (mingrammer)

agent · [run details](results/diagrams/README.md) · [setup](tools/diagrams/SETUP.md)

<a href="results/diagrams/README.md"><img src="results/diagrams/agent-20261205-01/export.png" width="720" alt="Diagrams (mingrammer), agent"></a>

### draw.io

agent · [run details](results/drawio/README.md) · [setup](tools/drawio/SETUP.md)

<a href="results/drawio/README.md"><img src="results/drawio/agent-20261205-01/export.png" width="720" alt="draw.io, agent"></a>

### Drawago

agent · [run details](results/drawago/README.md) · [setup](tools/drawago/SETUP.md)

<a href="results/drawago/README.md"><img src="results/drawago/agent-20261205-01/export.png" width="720" alt="Drawago, agent"></a>

### EventCatalog

agent · [run details](results/eventcatalog/README.md) · [setup](tools/eventcatalog/SETUP.md)

<a href="results/eventcatalog/README.md"><img src="results/eventcatalog/agent-20261205-01/preview.png" width="720" alt="EventCatalog, agent"></a>

### Excalidraw

agent, Claude Code · [run details](results/excalidraw/README.md) · [setup](tools/excalidraw/SETUP.md)

<a href="results/excalidraw/README.md"><img src="results/excalidraw/agent-claude-20261205-01/export.png" width="720" alt="Excalidraw, agent, Claude Code"></a>

### Graphviz

agent · [run details](results/graphviz/README.md) · [setup](tools/graphviz/SETUP.md)

<a href="results/graphviz/README.md"><img src="results/graphviz/agent-20261205-01/export.png" width="720" alt="Graphviz, agent"></a>

### Ilograph

agent · [run details](results/ilograph/README.md) · [setup](tools/ilograph/SETUP.md)

<a href="results/ilograph/README.md"><img src="results/ilograph/agent-20261205-01/export.png" width="720" alt="Ilograph, agent"></a>

### LikeC4

agent · [run details](results/likec4/README.md) · [setup](tools/likec4/SETUP.md)

<a href="results/likec4/README.md"><img src="results/likec4/agent-20261205-01/preview.png" width="720" alt="LikeC4, agent"></a>

### Mermaid

agent · [run details](results/mermaid/README.md) · [setup](tools/mermaid/SETUP.md)

<a href="results/mermaid/README.md"><img src="results/mermaid/agent-20261205-01/export.png" width="720" alt="Mermaid, agent"></a>

### PlantUML

agent · [run details](results/plantuml/README.md) · [setup](tools/plantuml/SETUP.md)

<a href="results/plantuml/README.md"><img src="results/plantuml/agent-20261205-01/preview.png" width="720" alt="PlantUML, agent"></a>

### SimpleDiagrams

agent + skill · [run details](results/simplediagrams/README.md) · [setup](tools/simplediagrams/SETUP.md)

<a href="results/simplediagrams/README.md"><img src="results/simplediagrams/agent-plus-skill-20261205-01/export.png" width="720" alt="SimpleDiagrams, agent + skill"></a>

### Structurizr

agent · [run details](results/structurizr/README.md) · [setup](tools/structurizr/SETUP.md)

<a href="results/structurizr/README.md"><img src="results/structurizr/agent-20261205-01/export.png" width="720" alt="Structurizr, agent"></a>

### tldraw

agent · [run details](results/tldraw/README.md) · [setup](tools/tldraw/SETUP.md)

<a href="results/tldraw/README.md"><img src="results/tldraw/agent-20261205-01/export.png" width="720" alt="tldraw, agent"></a>

## Not tested yet

- Needs a sign-in or key: [Cacoo](tools/cacoo/NOTES.md), [Creately](tools/creately/NOTES.md), [Eraser](tools/eraser/NOTES.md), [FigJam](tools/figjam/NOTES.md), [Gliffy](tools/gliffy/NOTES.md), [IcePanel](tools/icepanel/NOTES.md), [Lucidchart](tools/lucidchart/NOTES.md), [Mermaid AI](tools/mermaid-ai/NOTES.md), [Miro](tools/miro/NOTES.md), [ToDiagram](tools/todiagram/NOTES.md), [Whimsical](tools/whimsical/NOTES.md)
- Blocked: [OmniGraffle](tools/omnigraffle/NOTES.md)
- Cannot draw from a prompt: [cdk-dia](https://github.com/pistazie/cdk-dia), [Cloudcraft](https://www.cloudcraft.co), [Cloudviz](https://cloudviz.io), [InfraMap](https://github.com/cycloidio/inframap), [Lucid Cloud Accelerator](https://lucid.co/enterprise/cloud-accelerator)

## More

- How results are scored: [RUBRIC.md](RUBRIC.md)
- Every run and tool status: [results/README.md](results/README.md), catalog [tools.json](tools.json)
- Tool list from the article [Architecture Diagramming Tools and AI Generators](https://generativeprogrammer.com/p/architecture-diagramming-tools-and)
- By Bilgin Ibryam. Text CC BY 4.0, code MIT, see [LICENSE.md](LICENSE.md). Credit line: "Tested with Diagram Benchmark by Bilgin Ibryam."
