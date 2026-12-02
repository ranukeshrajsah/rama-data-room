---
id: cl-04-kubernetes
title: "Kubernetes: Container Orchestration at Scale"
domain: cloud-computing
subdomain: infrastructure
description: "Kubernetes (K8s) in depth: architecture (control plane, nodes, etcd), core resources (pods, deployments, services, ingresses), scheduling, self-healing, horizontal pod autoscaling, service discovery, storage classes, and operational practices for running production workloads on Kubernetes."
abstract: "This treatise develops Kubernetes as the dominant container orchestration platform. It covers architecture in detail—control plane components (API server, etcd, scheduler, controller manager) and node components (kubelet, kube-proxy, container runtime)—then core resources: pods (scheduling unit), deployments (declarative updates), services (stable endpoints), ingresses (HTTP routing), configmaps and secrets (configuration), persistent volumes (storage), and namespaces (isolation). It examines scheduling (node selection, taints/tolerations, affinity/anti-affinity, resource requests/limits), self-healing (liveness/readiness probes, restart policies), horizontal pod autoscaling (HPA), service discovery, and operational practices: GitOps, monitoring, logging, security (RBAC, network policies, pod security), and multi-cluster management."
keywords: [Kubernetes, K8s, orchestration, pods, deployments, services, scheduling, autoscaling, GitOps]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kubernetes documentation; Kubernetes the Hard Way"
  - "Burns et al. — 'Kubernetes: Up and Running'"
  - "CNCF Kubernetes whitepapers"
evidence_class: widely_accepted_practice
related: [cl-03-containers, cl-06-iac, cl-07-security, cl-11-scheduling]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/04_kubernetes.md
document_type: document
last_reviewed: 2026-11-25
---

# Kubernetes: Container Orchestration at Scale

## 1. Why Kubernetes

Running containers on a single host is easy; running thousands across hundreds of machines requires orchestration: scheduling, failover, rolling updates, service discovery, storage, and networking. Kubernetes (K8s) is the CNCF-graduated platform that solves this.

Kubernetes provides:
- **Declarative configuration**: describe desired state; controllers reconcile actual state.
- **Self-healing**: restart failed containers, reschedule pods on node failure.
- **Horizontal scaling**: add/remove replicas based on load.
- **Service discovery**: stable DNS names for dynamic pod sets.
- **Storage abstraction**: persistent volumes independent of pods.
- **Rolling updates**: deploy new versions without downtime.

## 2. Architecture

### 2.1 Control Plane

- **API Server**: REST API front-end; all kubectl commands go through it; handles authentication/authorization.
- **etcd**: distributed key-value store; holds cluster state (pods, services, configs). Raft-replicated for HA.
- **Scheduler**: watches for unscheduled pods; assigns to nodes based on resources, affinity, taints.
- **Controller Manager**: runs controllers—replication controller, deployment controller, endpoint controller, etc. Each reconciles actual vs desired state.
- **Cloud Controller Manager**: provider-specific logic (load balancers, volumes, nodes).

### 2.2 Worker Nodes

- **kubelet**: node agent; watches API server for pod assignments; starts/stops containers via runtime; runs health probes.
- **kube-proxy**: network proxy; maintains iptables/IPVS rules for service load balancing.
- **Container Runtime**: containerd or CRI-O; runs containers per OCI spec.

### 2.3 Cluster Communication

All components communicate via API server; etcd is only accessed by control plane; nodes communicate via pod network (CNI plugins: Calico, Cilium, Flannel, AWS VPC CNI).

## 3. Core Resources

### 3.1 Pods

Smallest schedulable unit; one or more containers sharing network namespace and storage volumes.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
spec:
  containers:
  - name: nginx
    image: nginx:1.25
    ports:
    - containerPort: 80
    resources:
      requests: {cpu: 100m, memory: 128Mi}
      limits: {cpu: 500m, memory: 256Mi}
    livenessProbe:
      httpGet: {path: /healthz, port: 80}
      initialDelaySeconds: 10
      periodSeconds: 10
    readinessProbe:
      httpGet: {path: /ready, port: 80}
      initialDelaySeconds: 5
      periodSeconds: 5
```

- **requests**: guaranteed resources for scheduling.
- **limits**: max resources before throttling/OOM kill.
- **Probes**: liveness (restart if failing), readiness (remove from service endpoints), startup (delay other probes).

### 3.2 Deployments

Declarative management of pod replicas with rolling updates:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels: {app: web}
  template:
    metadata:
      labels: {app: web}
    spec:
      containers:
      - name: web
        image: nginx:1.25
```

- **RollingUpdate**: gradually replace old pods with new (default).
- **Recreate**: kill all old pods then start new (downtime).
- **Rollback**: `kubectl rollout undo deployment/web`.

### 3.3 Services

Stable virtual endpoint for dynamic pod sets:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector: {app: web}
  ports:
  - port: 80
    targetPort: 8080
  type: ClusterIP   # or NodePort, LoadBalancer
```

- **ClusterIP**: internal only; default.
- **NodePort**: exposes on each node's port.
- **LoadBalancer**: cloud LB (AWS ELB, GCP LB, Azure LB).
- **Headless**: no cluster IP; direct pod DNS.

Service discovery: pods get DNS names like `web.default.svc.cluster.local`.

### 3.4 Ingress

HTTP/HTTPS routing to services:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
spec:
  rules:
  - host: example.com
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: api
            port:
              number: 80
```

Requires ingress controller (NGINX, Traefik, AWS ALB).

### 3.5 ConfigMaps and Secrets

- **ConfigMap**: non-sensitive configuration (env vars, config files).
- **Secret**: sensitive data (passwords, tokens, keys); base64-encoded (not encrypted by default); use external secrets operator for real encryption.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  database_url: "postgres://db:5432/app"
---
apiVersion: v1
kind: Secret
metadata:
  name: db-secret
type: Opaque
data:
  password: cGFzc3dvcmQ=  # base64
```

### 3.6 Persistent Volumes

- **PV (PersistentVolume)**: cluster storage resource.
- **PVC (PersistentVolumeClaim)**: pod's request for storage.
- **StorageClass**: dynamic provisioning (e.g., `gp3` on AWS EBS, `standard` on GCP PD).

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data
spec:
  accessModes: ["ReadWriteOnce"]
  storageClassName: gp3
  resources:
    requests:
      storage: 10Gi
```

### 3.7 Namespaces

Logical partitioning: separate environments (dev/staging/prod), teams, or applications. Provides resource isolation, RBAC scoping, network policies.

## 4. Scheduling

### 4.1 Node Selection

- **nodeSelector**: simple label matching.
- **nodeAffinity**: complex expressions (required/preferred).
- **podAffinity/antiAffinity**: co-locate or spread pods.

### 4.2 Taints and Tolerations

- **Taint**: repel pods from node (e.g., dedicated nodes).
- **Toleration**: allow pod to schedule on tainted node.

```yaml
spec:
  taints:
  - key: dedicated
    value: gpu
    effect: NoSchedule
  tolerations:
  - key: dedicated
    operator: Equal
    value: gpu
    effect: NoSchedule
```

### 4.3 Resource Management

- **Requests**: guaranteed resources; scheduler ensures sum of requests ≤ node capacity.
- **Limits**: max resources; exceeding → throttling (CPU) or OOM kill (memory).
- **QoS classes**: Guaranteed (requests=limits), Burstable (requests<limits), BestEffort (no requests).

## 5. Self-Healing

- **Liveness probe**: restart container if failing (e.g., deadlock).
- **Readiness probe**: remove from service endpoints if not ready.
- **Startup probe**: delay liveness/readiness for slow-starting apps.
- **Restart policy**: Always (default), OnFailure, Never.
- **Node failure**: pods rescheduled to healthy nodes after `pod-eviction-timeout` (default 5min).

## 6. Horizontal Pod Autoscaling (HPA)

Automatically scale replicas based on metrics:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: web-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

Also supports custom metrics (requests/sec, queue depth) via metrics server or Prometheus adapter.

## 7. Service Discovery and Networking

- **Cluster DNS**: CoreDNS provides DNS for services and pods.
- **Service types**: ClusterIP, NodePort, LoadBalancer, ExternalName.
- **Network policies**: firewall rules for pod-to-pod traffic.
- **Service mesh**: Istio, Linkerd for mTLS, traffic management, observability.

## 8. Operational Practices

### 8.1 GitOps

Store manifests in Git; automated sync to cluster:
- **ArgoCD**: pull-based; watches Git repo.
- **Flux**: GitOps toolkit; Helm/Kustomize support.

### 8.2 Monitoring

- **Metrics**: Prometheus + Grafana; kube-state-metrics for cluster metrics.
- **Logs**: Fluentd/Fluent Bit → Elasticsearch/Loki; kubectl logs for debugging.
- **Traces**: OpenTelemetry + Jaeger/Tempo.

### 8.3 Security

- **RBAC**: Role-based access control; roles, rolebindings, clusterroles.
- **Network policies**: restrict pod communication.
- **Pod security**: PodSecurityPolicy (deprecated) → Pod Security Standards (restricted/baseline/privileged).
- **Secrets management**: External Secrets Operator, Vault, cloud secret managers.
- **Image security**: scan images, sign images (Cosign), admission control (OPA/Gatekeeper).

### 8.4 Multi-Cluster

- **Cluster API**: manage clusters as code.
- **Karmada, Clusternet**: multi-cluster orchestration.
- **Service mesh**: multi-cluster traffic management.

## 9. Managed Kubernetes

- **AWS EKS**: managed control plane; integrates with AWS services.
- **Azure AKS**: managed; Azure AD integration.
- **GCP GKE**: managed; Autopilot mode for serverless K8s.
- **Others**: DigitalOcean DOKS, Linode LKE, Rancher, OpenShift (Red Hat).

Managed services handle control plane upgrades, etcd, API server; you manage nodes and workloads.

## 11. Kubernetes Architecture in Depth

Kubernetes follows a **control plane / node** separation. The control plane is responsible for maintaining the desired state of the cluster; nodes run the workloads.

### Control Plane Components

- **API Server**: The front door for all Kubernetes operations. Every `kubectl` command, every controller, and every kubelet communicates with the API server. It authenticates requests, authorizes them (RBAC), validates them, and persists state changes to etcd. The API server is stateless—it can be horizontally scaled behind a load balancer.
- **etcd**: A distributed, consistent key-value store that holds all cluster state: pods, deployments, services, secrets, configmaps, and custom resources. etcd uses the Raft consensus algorithm for replication and leader election. etcd performance is critical: slow etcd causes API server timeouts and cluster instability. Best practices: run etcd on dedicated nodes with SSD storage, monitor latency, and maintain odd-numbered clusters (3 or 5 members) for quorum.
- **Scheduler**: Watches for unscheduled pods and assigns them to nodes based on resource requests, affinity/anti-affinity rules, taints/tolerations, and custom scheduling policies. The scheduler does not run pods—it only decides *where* they should run.
- **Controller Manager**: Runs controllers that reconcile actual state with desired state. Examples: the deployment controller ensures the correct number of replicas exist; the replicaset controller manages pod replicas; the endpoint controller maintains service endpoints; the node controller detects node failures.
- **Cloud Controller Manager**: Handles cloud-provider-specific logic (load balancer provisioning, volume attachment, node lifecycle) so the core Kubernetes codebase remains cloud-agnostic.

### Node Components

- **kubelet**: The node agent. It receives pod specifications from the API server, ensures containers are running (via the container runtime), reports node and pod status, and executes liveness/readiness probes.
- **kube-proxy**: Manages network rules on each node to implement Service load balancing and routing. It uses iptables or IPVS to route traffic from Service virtual IPs to backend pods.
- **Container Runtime**: containerd or CRI-O runs the actual containers. Kubernetes does not include a container runtime; it uses the Container Runtime Interface (CRI).

### The Control Loop

Kubernetes operates on a **reconciliation loop** (control loop): controllers continuously observe the actual state of the cluster (via the API server) and take actions to drive it toward the desired state. This is the core design pattern that enables self-healing and declarative configuration. When you apply a Deployment manifest, you are not telling Kubernetes "create 3 pods"—you are telling it "I want 3 pods with these properties to exist." The deployment controller continuously ensures this invariant holds, recreating pods if they fail, scaling if the replica count changes, and rolling updates if the pod template changes.

## 12. Core Resources and Their Relationships

Kubernetes organizes workloads through a hierarchy of resources:

- **Pod**: The smallest schedulable unit. A pod contains one or more containers that share network namespace and storage volumes. Pods are ephemeral—they may be rescheduled or restarted at any time. Most applications run one container per pod.
- **ReplicaSet**: Ensures a specified number of pod replicas are running. Usually managed by Deployments rather than created directly.
- **Deployment**: A declarative update mechanism for ReplicaSets. It manages the rollout of new pod versions, supports rollback, and provides zero-downtime updates via rolling update strategies.
- **StatefulSet**: Like a Deployment but for stateful workloads. It provides stable network identities (pod-0, pod-1), stable storage (each pod gets its own PersistentVolume), and ordered deployment/scaling. Used for databases, Kafka, ZooKeeper, and other stateful systems.
- **DaemonSet**: Ensures one pod runs on every node (or selected nodes). Used for logging agents, monitoring agents, network plugins, and storage daemons.
- **Job**: Runs pods to completion for batch workloads. A Job creates pods that run until they exit successfully; failed pods are retried according to the restart policy.
- **CronJob**: Schedules Jobs at specified times (cron syntax). Used for periodic batch tasks.

### Networking Resources

- **Service**: Provides a stable virtual IP and DNS name that load-balances across a set of pods. Types: ClusterIP (internal), NodePort (exposes on each node's IP), LoadBalancer (provisions a cloud load balancer), ExternalName (DNS alias).
- **Ingress**: Manages external HTTP/HTTPS access to services, typically through a reverse proxy (nginx, Traefik, ALB). Ingress is not a Service type; it is a separate resource that routes by host/path to backend Services.
- **NetworkPolicy**: A firewall for pod-to-pod traffic. By default, all pods can communicate with all pods; NetworkPolicies restrict this based on labels, namespaces, and ports.

### Configuration and Storage Resources

- **ConfigMap**: Stores non-sensitive configuration data (config files, environment variables) that can be mounted as volumes or injected as environment variables.
- **Secret**: Stores sensitive data (passwords, API keys, TLS certificates). Secrets are base64-encoded by default (not encrypted); encryption at rest requires additional configuration or external secret stores.
- **PersistentVolume (PV)**: A piece of storage in the cluster, provisioned statically or dynamically by a StorageClass.
- **PersistentVolumeClaim (PVC)**: A request for storage by a pod. The pod binds to a PV matching its requirements (size, access mode, storage class).
- **StorageClass**: Defines how PVs are dynamically provisioned (e.g., AWS EBS, GCP Persistent Disk, Azure Disk).

## 13. Scheduling Deep Dive

The Kubernetes scheduler places pods on nodes based on multiple constraints:

### Resource Requests and Limits

Every container should specify resource requests (minimum guaranteed) and limits (maximum allowed). Requests are used for scheduling decisions; limits enforce cgroup constraints. If a pod requests more CPU/memory than any node has available, it remains unscheduled (`Pending`).

### Node Selection and Affinity

- **nodeSelector**: Simple label-based node selection. Pods with `nodeSelector: {disk: ssd}` only schedule on nodes with that label.
- **nodeAffinity**: More expressive version of nodeSelector, supporting `requiredDuringScheduling` (hard constraint) and `preferredDuringScheduling` (soft preference).
- **podAffinity/podAntiAffinity**: Control co-location of pods. Anti-affinity is commonly used to spread replicas across nodes or zones for high availability.

### Taints and Tolerations

Taints repel pods from nodes; tolerations allow pods to be scheduled despite taints. The control plane nodes are typically tainted with `node-role.kubernetes.io/control-plane:NoSchedule` so that workloads don't run on them. Dedicated GPU nodes might be tainted so only GPU workloads schedule there.

### Priority and Preemption

Pods can have priority classes. If a high-priority pod cannot be scheduled, the scheduler may preempt lower-priority pods to make room. This is useful for critical workloads but requires careful configuration to avoid priority inversion.

### Scheduling Example

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payment-service
spec:
  replicas: 3
  template:
    spec:
      affinity:
        podAntiAffinity:
          preferredDuringSchedulingIgnoredDuringExecution:
          - weight: 100
            podAffinityTerm:
              labelSelector:
                matchLabels:
                  app: payment-service
              topologyKey: kubernetes.io/hostname
      tolerations:
      - key: "dedicated"
        operator: "Equal"
        value: "payments"
        effect: "NoSchedule"
      containers:
      - name: payment
        image: registry.example.com/payment:v2.1
        resources:
          requests:
            cpu: "500m"
            memory: "512Mi"
          limits:
            cpu: "1"
            memory: "1Gi"
```

This deployment: prefers to spread replicas across nodes (anti-affinity), tolerates the `dedicated=payments` taint (so it can schedule on dedicated payment nodes), and requests/limits resources for predictable scheduling.

## 14. Self-Healing and Health Checks

Kubernetes provides three probe types:

- **Liveness probe**: Determines if a container is alive. If it fails, the kubelet restarts the container. Use for detecting deadlocks or hung processes. Do not use for detecting temporary overload (that causes restart loops).
- **Readiness probe**: Determines if a container is ready to serve traffic. If it fails, the pod is removed from Service endpoints but not restarted. Use for detecting when a container has finished initialization (e.g., database connections established, cache warmed).
- **Startup probe**: For slow-starting applications. Disables liveness/readiness checks until the startup probe succeeds, preventing premature restarts during initialization.

Best practices:

- Use HTTP probes for web services; use `exec` probes for non-HTTP checks (e.g., checking a file, running a command).
- Set appropriate `initialDelaySeconds`, `periodSeconds`, `timeoutSeconds`, and `failureThreshold` to avoid false positives.
- Liveness probes should be lightweight and fast; they run frequently.
- Readiness probes should check dependencies (database, cache) that the service needs to function.

## 15. Horizontal Pod Autoscaling (HPA)

HPA automatically scales the number of pod replicas based on observed metrics. It supports CPU utilization, memory utilization, and custom metrics (via the metrics API or external metrics adapters like Prometheus Adapter, KEDA).

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

HPA evaluates metrics every 15 seconds by default and adjusts replica count to keep metrics within target ranges. It works with Deployments, ReplicaSets, StatefulSets, and custom resources.

For more sophisticated scaling, **KEDA** (Kubernetes Event-driven Autoscaling) scales based on external triggers: queue depth, Kafka lag, Prometheus metrics, cron schedules. KEDA can scale to zero, which HPA cannot.

## 16. Storage in Kubernetes

Kubernetes abstracts storage through PersistentVolumes (PV) and PersistentVolumeClaims (PVC). The workflow:

1. A pod declares a PVC specifying required storage (size, access mode, storage class).
2. The persistent volume controller finds or provisions a PV matching the claim.
3. The pod mounts the PV via the PVC.
4. When the pod is deleted, the PVC and PV may be retained or deleted depending on reclaim policy.

StorageClasses enable dynamic provisioning: when a PVC requests storage with a specific StorageClass, the provisioner automatically creates the underlying cloud volume (EBS, Persistent Disk, Azure Disk). This eliminates manual PV management.

Access modes:
- **ReadWriteOnce (RWO)**: mounted by one node at a time. Most common for databases.
- **ReadOnlyMany (ROX)**: mounted by many nodes read-only. For shared config or static assets.
- **ReadWriteMany (RWX)**: mounted by many nodes read-write. Requires shared filesystem (NFS, EFS, Azure Files).

## 17. Security: RBAC, Network Policies, Pod Security

### RBAC (Role-Based Access Control)

Kubernetes uses RBAC to control who can do what. Roles define permissions within a namespace; ClusterRoles define permissions cluster-wide. RoleBindings and ClusterRoleBindings associate subjects (users, groups, service accounts) with roles.

Best practices: use service accounts for pod-to-API communication, grant least privilege, avoid using `cluster-admin` except for emergencies, and audit RBAC bindings regularly.

### Network Policies

By default, all pods can communicate with all pods. NetworkPolicies restrict this:

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: backend-policy
spec:
  podSelector:
    matchLabels:
      app: backend
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    ports:
    - protocol: TCP
      port: 8080
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: database
    ports:
    - protocol: TCP
      port: 5432
```

This policy allows only frontend pods to reach backend on port 8080, and backend to reach database on port 5432.

### Pod Security Standards

Kubernetes defines three pod security levels: **Privileged** (unrestricted), **Baseline** (prevents known privilege escalations), and **Restricted** (strictest, follows Pod Security Standards). Use namespaces with `pod-security.kubernetes.io/enforce=restricted` labels to enforce security policies.

## 18. GitOps and Operational Practices

**GitOps** is the practice of using Git as the source of truth for cluster state. Tools like ArgoCD and Flux continuously reconcile the cluster state with a Git repository. Benefits: auditability (every change is a Git commit), rollback (revert the commit), and separation of concerns (developers commit manifests; operators manage the GitOps controller).

Operational maturity requires:

- **Monitoring**: Prometheus for metrics, Grafana for visualization, Alertmanager for alerting. Monitor control plane health, node resources, pod status, and application metrics.
- **Logging**: Centralized logging with Fluentd/Fluent Bit, Loki, or cloud logging services. Structured logs with correlation IDs for distributed tracing.
- **Service mesh**: Istio or Linkerd for traffic management (canary deployments, retries, circuit breaking), observability (distributed tracing, metrics), and security (mTLS, authorization policies).
- **Multi-cluster management**: Tools like Rancher, OpenShift, or custom solutions for managing multiple clusters. Consider fleet management, centralized monitoring, and consistent policy enforcement.
- **Disaster recovery**: etcd backups, cluster state backups, and tested recovery procedures. Define RTO/RPO and practice recovery regularly.

## 19. Exercises

1. **Architecture design**: Design a Kubernetes deployment for a microservices application with 3 services (frontend, backend, database). Specify Deployments/StatefulSets, Services, Ingress, ConfigMaps/Secrets, and NetworkPolicies. Justify your choices.
2. **Scheduling problem**: A cluster has 3 nodes: one with 4 CPU/16GB RAM (general), one with 8 CPU/32GB RAM (compute-optimized), one with 2 CPU/8GB RAM tainted for batch jobs. Schedule the following workloads: (a) web frontend (1 CPU/1GB), (b) ML training job (6 CPU/24GB, 4-hour runtime), (c) batch ETL (2 CPU/4GB, runs nightly). Explain your scheduling decisions.
3. **HPA tuning**: An API service has p99 latency of 200ms at 50% CPU and 800ms at 90% CPU. Current HPA target is 70% CPU. Should you adjust the target? What other metrics should you consider for scaling decisions?
4. **Security audit**: A Kubernetes manifest runs a pod as root, mounts a Secret as an environment variable, has no NetworkPolicy, and uses `latest` image tag. Identify all security issues and provide a corrected manifest.
5. **GitOps workflow**: Describe the end-to-end workflow for deploying a new version of a service using GitOps with ArgoCD. Include the steps from code commit to production deployment, and explain how rollback works.

## 20. Further Reading

- "Kubernetes: Up and Running" by Burns, Beda, and Hightower — practical guide.
- "Kubernetes in Action" by Marko Lukša — deeper architectural understanding.
- Kubernetes documentation (kubernetes.io) — authoritative reference.
- "Kubernetes Security" by Liz Rice — security-focused guide.
- CNCF Kubernetes whitepapers and case studies — production patterns.

## 10. Summary

Kubernetes is the industry-standard container orchestration platform: declarative configuration, self-healing, horizontal scaling, service discovery, and storage abstraction. Its architecture (control plane + nodes) separates concerns; core resources (pods, deployments, services) model applications; scheduling and autoscaling optimize resource use. Operational maturity requires GitOps, monitoring, security, and multi-cluster strategies. Kubernetes is complex but powerful—master it for production-grade container workloads.
