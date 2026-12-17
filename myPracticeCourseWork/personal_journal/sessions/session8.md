[Personal Journal](../README.md) | [Session Notes](./README.md)

# Session 8 – Kubernetes and Container Orchestration

## Topics covered

- Introduction to Kubernetes.
- Understanding container orchestration.
- Differences between Docker Compose and Kubernetes.
- Kubernetes cluster architecture.
- Control plane and worker nodes.
- Understanding pods, deployments and replica sets.
- Kubernetes namespaces.
- Configuring services and load balancing.
- Managing Kubernetes resources using kubectl.
- Horizontal application scaling.
- Understanding ConfigMaps and Secrets.
- Application availability and fault tolerance.
- Rolling updates and deployment management.

## Personal Notes and research following this session

### Introduction to Kubernetes

- Kubernetes is an open-source container orchestration platform.
- It automates the deployment, scaling and management of containerised applications.
- Kubernetes allows administrators to define the desired state of an application using configuration files.
- The platform continuously monitors application resources and attempts to maintain the desired state.
- Kubernetes supports application deployment across multiple machines within a cluster.
- Its capabilities include service discovery, load balancing, automated recovery and scaling.

### Docker Compose and Kubernetes

The previous sessions introduced Docker and Docker Compose for deploying individual containers and multi-container applications. Kubernetes extends these concepts by providing orchestration capabilities across a cluster of machines.

| Feature | Docker Compose | Kubernetes |
|:--------|:---------------|:-----------|
| Configuration | YAML files | YAML manifests |
| Typical deployment | Single host | Single or multiple nodes |
| Application scaling | Manual scaling | Manual and automatic scaling |
| Self-healing | Container restart policies | Automated resource reconciliation |
| Load balancing | Additional configuration | Integrated service mechanisms |
| Rolling updates | Limited native support | Supported through deployments |
| Management complexity | Lower | Higher |
| Typical application | Development and smaller deployments | Distributed application environments |

Docker Compose is suitable for relatively simple application environments, while Kubernetes provides additional capabilities for managing more complex and distributed infrastructure.

### Kubernetes Architecture

A Kubernetes cluster consists of a control plane and one or more nodes that execute application workloads.

| Component | Purpose |
|:----------|:--------|
| Control Plane | Manages the overall state of the cluster |
| API Server | Receives and processes Kubernetes API requests |
| etcd | Stores cluster configuration and state |
| Scheduler | Selects suitable nodes for new pods |
| Controller Manager | Maintains the desired state of resources |
| Worker Node | Provides computing resources for application workloads |
| Kubelet | Ensures containers assigned to a node are running |
| Container Runtime | Executes containers |
| kubectl | Provides command-line interaction with Kubernetes |

### Kubernetes Pods

- A pod is the smallest deployable computing unit within Kubernetes.
- A pod contains one or more closely related containers.
- Containers within the same pod share networking resources.
- Each pod normally receives its own IP address.
- Pods are replaceable and may receive different addresses when recreated.
- Kubernetes services provide a consistent method of accessing applications across changing pods.

### Deployments and ReplicaSets

A Kubernetes Deployment manages application updates and maintains the required number of pod replicas through ReplicaSets.

For example, if a deployment specifies three replicas, Kubernetes attempts to maintain three matching pods.

If a managed pod becomes unavailable, the associated controller can create a replacement to restore the desired replica count.

Deployments also support rolling updates, allowing application versions to be introduced gradually.

### Kubernetes Namespaces

Namespaces provide a method of organising Kubernetes resources within a cluster.

They can be used to separate resources associated with different applications, teams or operating environments.

Common examples include:

- Development environments.
- Testing environments.
- Production environments.
- Monitoring applications.
- Individual application projects.

Namespaces can also be combined with access control policies, network policies and resource quotas.

### Kubernetes Services

Kubernetes services provide stable network endpoints for accessing applications running within pods.

| Service Type | Purpose |
|:-------------|:--------|
| ClusterIP | Provides internal access within the cluster |
| NodePort | Exposes a service through a port on cluster nodes |
| LoadBalancer | Requests an external load balancer through a supported implementation |
| ExternalName | Maps a service to an external DNS name |

Services use selectors to identify the pods that should receive application traffic.

### ConfigMaps and Secrets

- ConfigMaps store non-sensitive application configuration information.
- Secrets store sensitive information such as passwords and authentication details.
- Separating application configuration from container images improves deployment flexibility.
- Kubernetes Secrets require appropriate access controls and encryption arrangements.
- Sensitive configuration information should be excluded from public GitHub repositories.

### Horizontal Pod Autoscaling

Horizontal Pod Autoscaling (HPA) allows Kubernetes to adjust the number of application replicas according to monitored performance metrics.

These metrics can include:

- CPU utilisation.
- Memory utilisation.
- Application-specific metrics.
- External performance metrics.

Automatic scaling can help an application respond to changing workloads and improve resource utilisation.

The feature requires suitable metrics to be available and appropriate scaling thresholds to be configured.

### Relevance to Sirius Cybernetics Corporation

Sirius Cybernetics Corporation requires an infrastructure solution capable of supporting continued organisational expansion.

Kubernetes could support the deployment and management of containerised applications across the organisation's infrastructure. Applications could be defined using reusable YAML manifests and maintained through centralised version control.

The ability to increase application replicas could help accommodate additional users as regional offices are introduced. Kubernetes could also support application recovery and controlled software updates.

However, Kubernetes introduces additional infrastructure requirements and administrative complexity. Its implementation should be justified by application demand, available technical expertise and operational requirements.

For the proposed Sirius solution, Kubernetes could initially be evaluated at the head office before wider adoption.

## Exercises and results

### Exercise 1 – Preparing the Kubernetes environment

The practical example introduced Kubernetes through a local Docker Desktop environment.

The following commands can be used to inspect the Kubernetes installation and cluster configuration.

```bash
kubectl version
kubectl cluster-info
kubectl get nodes
```

These commands provide information about:

- Kubernetes client and server versions.
- Cluster connectivity.
- Available nodes.
- Node readiness.
- Kubernetes platform configuration.

The laboratory evidence identifies the following Kubernetes node.

| Parameter | Configuration |
|:----------|:--------------|
| Node name | desktop-control-plane |
| Environment | Local Kubernetes cluster |
| Application namespace | k8s-demo |
| Application deployment | k8s-demo-app |
| Application service | k8s-demo-service |

### Exercise 2 – Creating a Kubernetes namespace

The first configuration stage involves creating a dedicated namespace for the demonstration application.

The following example illustrates the namespace configuration.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: k8s-demo
```

The namespace can be created using:

```bash
kubectl apply -f k8s/namespace.yaml
```

The available namespaces can be inspected using:

```bash
kubectl get namespaces
```

Using a dedicated namespace allows the application resources to be managed separately from unrelated cluster resources.

### Exercise 3 – Creating a Kubernetes deployment

The teaching materials provided a deployment configuration that initially requested three application replicas.

The following extract is adapted from the supplied deployment manifest.

```yaml
apiVersion: apps/v1
kind: Deployment

metadata:
  name: k8s-demo-app
  namespace: k8s-demo

spec:
  replicas: 3

  selector:
    matchLabels:
      app: k8s-demo

  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
```

The configuration defines the following behaviour:

- The deployment is named `k8s-demo-app`.
- Application resources are associated with the `k8s-demo` namespace.
- Kubernetes maintains three application replicas.
- Labels identify the pods managed by the deployment.
- Rolling updates allow one additional pod during an update.
- The update strategy aims to maintain the required number of available replicas.

The complete deployment manifest includes additional information about the container image, application configuration and resource requirements.

The following commands apply the relevant configuration files from the Kubernetes example directory.

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Any required application secrets must also be configured separately according to the project instructions.

The deployment can be inspected using:

```bash
kubectl get deployments -n k8s-demo
```

```bash
kubectl get pods -n k8s-demo
```

### Exercise 4 – Configuring a LoadBalancer service

The Kubernetes practical included a LoadBalancer service to provide access to the demonstration application.

The following configuration is based on the supplied service manifest.

```yaml
apiVersion: v1
kind: Service

metadata:
  name: k8s-demo-service
  namespace: k8s-demo

spec:
  type: LoadBalancer

  selector:
    app: k8s-demo

  ports:
    - name: http
      protocol: TCP
      port: 80
      targetPort: 3000
```

The service receives HTTP traffic on TCP port 80 and forwards it to the application containers listening on port 3000.

| Configuration | Value |
|:--------------|:------|
| Service name | k8s-demo-service |
| Namespace | k8s-demo |
| Service type | LoadBalancer |
| Protocol | TCP |
| Service port | 80 |
| Target port | 3000 |
| Pod selector | app: k8s-demo |

The service configuration can be inspected using:

```bash
kubectl get services -n k8s-demo
```

This provides information about the service type, cluster address, external address and published ports.

### Exercise 5 – Verifying the initial deployment

The following command provides an overview of the main application resources within the demonstration namespace.

```bash
kubectl get all -n k8s-demo
```

The laboratory evidence recorded the following results.

| Parameter | Observed Result |
|:----------|:----------------|
| Namespace | k8s-demo |
| Deployment | k8s-demo-app |
| Desired replicas | 3 |
| Ready replicas | 3 |
| Up-to-date replicas | 3 |
| Available replicas | 3 |
| Pod status | Running |
| Container restarts | 0 |
| Service type | LoadBalancer |
| External IP address | 172.18.0.5 |
| Service port | TCP 80 |

**Observed result:** The Kubernetes deployment reported three ready application replicas. All three pods were running without recorded container restarts, and the LoadBalancer service had been assigned an external address.

These results confirm that the application resources were running within the laboratory environment. Separate HTTP testing would be required to confirm successful application access.

**Supporting evidence:** COM511 AE1 Report, Appendix M, Figure M1, page 56.

### Exercise 6 – Scaling the Kubernetes deployment

The next practical example demonstrated horizontal scaling by increasing the application replica count from three to five.

The following command is provided within the Session 8 teaching materials.

```bash
kubectl scale deployment k8s-demo-app \
  -n k8s-demo --replicas=5
```

Alternatively, the command can be entered on a single line.

```bash
kubectl scale deployment k8s-demo-app -n k8s-demo --replicas=5
```

The updated pod configuration can be inspected using:

```bash
kubectl get pods -n k8s-demo -o wide
```

The `-o wide` option provides additional information, including pod IP addresses and node assignments.

The supporting laboratory evidence recorded the following changes.

| Parameter | Before Scaling | After Scaling |
|:----------|:---------------|:--------------|
| Application replicas | 3 | 5 |
| Running pods | 3 | 5 |
| Additional pods | 0 | 2 |
| Ready containers per pod | 1/1 | 1/1 |

The two additional pods were assigned the following IP addresses.

| Additional Pod | IP Address | Recorded Age |
|:---------------|:-----------|:-------------|
| New pod 1 | 10.244.0.8 | 20 seconds |
| New pod 2 | 10.244.0.9 | 20 seconds |

The original three pods had been running for approximately four minutes and sixteen seconds.

**Observed result:** Kubernetes increased the number of running application pods from three to five while retaining the existing replicas.

All five pods were assigned to the same node, `desktop-control-plane`.

The results demonstrate manual horizontal scaling within the local Kubernetes environment.

**Supporting evidence:** COM511 AE1 Report, Appendix M, Figure M2, page 56.

### Exercise 7 – Understanding automated scaling

The Session 8 project also contains a Horizontal Pod Autoscaler configuration.

The configuration targets the application deployment using the following structure.

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler

metadata:
  name: k8s-demo-hpa
  namespace: k8s-demo

spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: k8s-demo-app
```

This configuration identifies the deployment that the autoscaler should manage. The complete manifest also requires scaling limits and performance metrics.

The following commands can be used to inspect autoscaling and resource utilisation when metrics are available.

```bash
kubectl get hpa -n k8s-demo
```

```bash
kubectl top pods -n k8s-demo
```

The practical evidence demonstrates manual scaling. Further testing would be required to establish whether automatic scaling responds correctly to increased application demand.

### Useful Kubernetes Management Commands

| Command | Purpose |
|:--------|:--------|
| `kubectl version` | Displays Kubernetes version information |
| `kubectl cluster-info` | Displays cluster information |
| `kubectl get nodes` | Lists cluster nodes |
| `kubectl get namespaces` | Lists available namespaces |
| `kubectl get pods` | Displays pod status |
| `kubectl get deployments` | Displays application deployments |
| `kubectl get services` | Displays Kubernetes services |
| `kubectl get replicasets` | Displays ReplicaSets |
| `kubectl describe pod` | Provides detailed pod information when a pod name is supplied |
| `kubectl logs` | Retrieves container logs for a specified workload |
| `kubectl apply -f` | Applies a configuration manifest |
| `kubectl scale` | Changes the desired replica count |
| `kubectl get events` | Displays recent cluster events |

### Challenges and Technical Considerations

The Kubernetes practical highlighted several important infrastructure considerations.

- Applications require sufficient CPU and memory resources to support additional replicas.
- Incorrect labels or selectors can prevent services from reaching the intended pods.
- A running pod does not necessarily indicate that the application is ready to receive traffic.
- Automatic scaling requires suitable resource metrics.
- Deployment configuration files should remain consistent with the intended application state.
- Sensitive application information should be managed securely.
- Multiple replicas operating on a single node remain vulnerable to node failure.
- Production deployments require monitoring, access controls and appropriate recovery procedures.

The laboratory deployment demonstrated application scaling within a single-node environment. A production implementation would require additional nodes and appropriate workload distribution to improve resilience.

### Practical Files

- [Session 8 Teaching Materials](../../../sessions/session8/)
- [Session 8 Notes](../../../sessions/session8/docs/sessionNotes.md)
- [Kubernetes Demonstration Project](../../../sessions/session8/kubernetes-example1/)
- [Application Dockerfile](../../../sessions/session8/kubernetes-example1/Dockerfile)
- [Namespace Configuration](../../../sessions/session8/kubernetes-example1/k8s/namespace.yaml)
- [Deployment Configuration](../../../sessions/session8/kubernetes-example1/k8s/deployment.yaml)
- [Service Configuration](../../../sessions/session8/kubernetes-example1/k8s/service.yaml)
- [ConfigMap Configuration](../../../sessions/session8/kubernetes-example1/k8s/configmap.yaml)
- [Horizontal Pod Autoscaler](../../../sessions/session8/kubernetes-example1/k8s/hpa.yaml)
- [Ingress Configuration](../../../sessions/session8/kubernetes-example1/k8s/ingress.yaml)
- [Kustomization Configuration](../../../sessions/session8/kubernetes-example1/k8s/kustomization.yaml)

## Summary of learning

- I developed an understanding of Kubernetes and container orchestration.
- I understood the differences between Docker Compose and Kubernetes.
- I learned how Kubernetes manages containerised applications through pods and deployments.
- I developed an understanding of control plane and worker node responsibilities.
- I learned how namespaces organise Kubernetes resources.
- I understood how services provide consistent network access to application containers.
- I learned how YAML manifests define the desired state of application resources.
- I developed an understanding of manual horizontal scaling.
- I recognised the requirements for automated application scaling.
- I understood how rolling updates can reduce application disruption.
- I recognised the limitations of running multiple replicas on a single physical node.
- I developed an appreciation of the additional administrative and security requirements associated with Kubernetes.

This session expanded my knowledge of containerisation by introducing a platform capable of managing applications across distributed infrastructure.

I found the concept of desired state management particularly interesting. Kubernetes allows administrators to specify how many instances of an application should exist and provides mechanisms for maintaining that configuration.

The scaling exercise demonstrated how additional application instances could be introduced without replacing the existing pods. However, the placement of all five pods on a single node highlighted the difference between increasing application capacity and providing infrastructure resilience.

From a cyber security perspective, Kubernetes introduces additional responsibilities relating to access control, application secrets, network policies and container image security. These considerations would need to be addressed before deploying Kubernetes within a production environment.

## References and Further Reading

- [COM511 – Session 8 Course Materials](../../../sessions/session8/)
- [COM511 – Kubernetes Session Notes](../../../sessions/session8/docs/sessionNotes.md)
- [COM511 – Kubernetes Demonstration Project](../../../sessions/session8/kubernetes-example1/README.md)
- [Kubernetes – Overview](https://kubernetes.io/docs/concepts/overview/)
- [Kubernetes – Cluster Architecture](https://kubernetes.io/docs/concepts/architecture/)
- [Kubernetes – Pods](https://kubernetes.io/docs/concepts/workloads/pods/)
- [Kubernetes – Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Kubernetes – Services](https://kubernetes.io/docs/concepts/services-networking/service/)
- [Kubernetes – Namespaces](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/)
- [Kubernetes – Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
- [Kubernetes – ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/)
- [Kubernetes – Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
- [Kubernetes – kubectl Reference](https://kubernetes.io/docs/reference/kubectl/)

---

[Previous Session – OpenNMS and Semaphore](./session7.md) | [Next Session – Firewalls and VPNs](./session9.md)
