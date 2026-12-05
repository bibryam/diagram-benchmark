workspace "kubectl apply -f deployment.yaml" "What happens when a Deployment with two replicas is applied" {

    model {
        dev = person "Developer" "Runs kubectl"

        kubectl = softwareSystem "kubectl" "Command line client, outside the cluster"

        k8s = softwareSystem "Kubernetes cluster" {
            api = container "API server" "Front door for all cluster state" "kube-apiserver"
            etcd = container "etcd" "Stores cluster state" "Key-value store"
            sched = container "Scheduler" "Picks a node for each new Pod" "kube-scheduler"
            depCtl = container "Deployment controller" "Watches Deployments" "Controller"
            rsCtl = container "ReplicaSet controller" "Watches ReplicaSets" "Controller"
            kubelet = container "kubelet" "Node agent" "kubelet"
            runtime = container "Container runtime" "Runs containers" "containerd"
            app = container "Application container" "The app, one per Pod" "Container"
        }

        dev -> kubectl "runs apply"
        kubectl -> api "submits Deployment"
        api -> etcd "reads and writes state"

        depCtl -> api "watches Deployments"
        depCtl -> api "creates ReplicaSet"
        rsCtl -> api "watches ReplicaSets"
        rsCtl -> api "creates 2 Pod objects"

        sched -> api "watches unassigned Pods"
        sched -> api "assigns Pod to node"

        kubelet -> api "watches Pods for its node"
        kubelet -> runtime "asks to start containers"
        runtime -> app "starts"

        prod = deploymentEnvironment "Cluster" {
            deploymentNode "Developer laptop" {
                softwareSystemInstance kubectl
            }
            deploymentNode "Kubernetes cluster" {
                deploymentNode "Control plane" {
                    deploymentNode "Controller manager" {
                        containerInstance depCtl "CP"
                        containerInstance rsCtl "CP"
                    }
                    containerInstance api "CP"
                    containerInstance etcd "CP"
                    containerInstance sched "CP"
                }
                deploymentNode "Worker node 1" {
                    containerInstance kubelet "CP,W1"
                    containerInstance runtime "W1"
                    deploymentNode "Pod 1" {
                        containerInstance app "W1"
                    }
                }
                deploymentNode "Worker node 2" {
                    containerInstance kubelet "CP,W2"
                    containerInstance runtime "W2"
                    deploymentNode "Pod 2" {
                        containerInstance app "W2"
                    }
                }
            }
        }
    }

    views {
        deployment * prod "k8s-apply" {
            include *
            autoLayout tb
        }
        styles {
            element "Element" {
                background #ffffff
                color #000000
                stroke #444444
            }
            element "Container" {
                background #dbeafe
                shape roundedbox
            }
            element "Infrastructure Node" {
                shape box
            }
        }
    }
}
