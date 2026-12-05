from diagrams import Cluster, Diagram, Edge
from diagrams.k8s.compute import Deploy, Pod, RS
from diagrams.k8s.controlplane import API, CM, Kubelet, Sched
from diagrams.k8s.infra import ETCD
from diagrams.onprem.client import User
from diagrams.onprem.container import Containerd, Docker

graph_attr = {"fontsize": "20", "labelloc": "t", "pad": "0.4", "nodesep": "0.6", "ranksep": "1.0"}

with Diagram("kubectl apply -f deployment.yaml (Deployment, 2 replicas)", filename="export",
             outformat=["png", "dot"], show=False, direction="LR", graph_attr=graph_attr):
    kubectl = User("developer\nkubectl")

    with Cluster("Kubernetes cluster"):
        with Cluster("Control plane"):
            api = API("API server")
            etcd = ETCD("etcd")
            sched = Sched("scheduler")
            with Cluster("controller manager"):
                dep_ctrl = CM("Deployment\ncontroller")
                rs_ctrl = CM("ReplicaSet\ncontroller")

        with Cluster("API objects"):
            deploy = Deploy("Deployment")
            rs = RS("ReplicaSet")
            pod_obj1 = Pod("Pod 1 object\n(worker-1)")
            pod_obj2 = Pod("Pod 2 object\n(worker-2)")

        workers = []
        for i in (1, 2):
            with Cluster("worker-%d" % i):
                kubelet = Kubelet("kubelet")
                runtime = Containerd("container runtime")
                with Cluster("Pod %d" % i):
                    app = Docker("app container")
                workers.append((kubelet, runtime, app))

    kubectl >> Edge(label="submit Deployment", color="darkorange", style="bold") >> api
    api >> Edge(label="read/write state") << etcd

    dep_ctrl >> Edge(label="watch & write") << api
    rs_ctrl >> Edge(label="watch & write") << api
    dep_ctrl >> Edge(label="watches", style="dotted") >> deploy
    dep_ctrl >> Edge(label="creates", style="dashed") >> rs
    rs_ctrl >> Edge(label="watches", style="dotted") >> rs
    rs_ctrl >> Edge(label="creates", style="dashed") >> [pod_obj1, pod_obj2]

    sched >> Edge(label="watch unassigned Pods,\nrecord node assignment") << api

    for kubelet, runtime, app in workers:
        api >> Edge(label="watch Pods for this node") >> kubelet
        kubelet >> Edge(label="start containers") >> runtime
        runtime >> Edge(label="runs") >> app
