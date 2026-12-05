# Rubric

Three separate scores, each 1 to 5. Reviewers may use 2 or 4. There is no total and no weighting. Score only what you assessed. A dimension nobody tried is "not assessed", not zero. The rubric is not given to the tool during generation.

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Architecture correctness | A central relationship is wrong or the deployment flow cannot be followed. | The main flow is correct, with a meaningful omission or ambiguity. | All required components, boundaries, and interactions are represented accurately. |
| Visual clarity | Labels or connectors make the flow hard to trace. | The diagram is readable, but at least one important relationship takes effort to disambiguate. | At README viewing size, labels and arrow endpoints are clear and a reader can trace one Pod from submission to startup. |
| Editability | The prescribed change cannot be completed in the delivered artifact or requires redrawing it. | The change works but requires repairing connectors, labels, or unrelated layout. | The change can be made cleanly while preserving unrelated content and relationships. |

Accept different visual conventions when the meaning is clear. Do not score similarity to any reference image.

## Answer key (from PROMPT.md, version kubernetes-v1)

- kubectl is outside the cluster. The cluster holds a control plane and two worker nodes.
- Control plane: API server, etcd, controller manager, scheduler.
- Each worker: kubelet, container runtime, one Pod with one application container.
- kubectl submits the Deployment to the API server. The API server reads and writes state in etcd.
- The Deployment controller watches Deployments and creates a ReplicaSet. The ReplicaSet controller watches ReplicaSets and creates two Pod objects. Both go through the API server.
- The scheduler watches the API server for unassigned Pods and records a node assignment per Pod through the API server.
- Each kubelet watches the API server for Pods on its node and asks its local container runtime to start the containers.

Reviewer questions for correctness:

1. Who creates the ReplicaSet? (Deployment controller)
2. Who creates the Pod objects? (ReplicaSet controller)
3. Who records node assignments? (Scheduler, through the API server)
4. What does the kubelet call to start containers? (Its local container runtime)
5. Does anything talk to etcd other than the API server? (It should not.)
6. Which container runs in which Pod, and on which node?

## Editability check

Work on a copy of the artifact. Keep the original untouched. Change the Deployment to three replicas: two Pods on Worker A, one Pod on Worker B. Record whether a person edited the native artifact by hand or used the product's AI editing. If you did not try it, leave editability out. If you tried and had to redraw, score 1.

## Review file

Reviews are stored apart from run facts, at `results/<tool>/<run-id>/reviews/<handle>-<date>.json`. Add a new file for each review. Never overwrite another reviewer's file. Example (not a real review):

```json
{
  "reviewer": "your-handle",
  "date": "2026-12-05",
  "scores": {"correctness": 4, "clarity": 3},
  "rationale": {
    "correctness": "All components present; the ReplicaSet creator is unclear.",
    "clarity": "Labels are small at README width."
  },
  "editability_method": "not assessed"
}
```

Or use `python3 scripts/bench.py review ...`, which checks the values. Generation success, export success, elapsed time and cost live in `run.json`, not in reviews. `null` means unknown, never zero. A blocked run has a factual status and no scores.
