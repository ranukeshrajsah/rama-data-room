---
id: cl-03-containers
title: "Containers and Container Orchestration"
domain: cloud-computing
subdomain: infrastructure
description: "Container technology: Docker fundamentals (images, containers, Dockerfiles), container runtimes (containerd, CRI-O), and orchestration platforms (Kubernetes, Docker Swarm). Covers container isolation, image management, networking, volumes, and the evolution from VMs to containers to serverless."
abstract: "This treatise examines container technology and orchestration. It covers Docker fundamentals: images (layered filesystem), containers (running instances), Dockerfiles (build instructions), and the Docker daemon/CLI. It discusses container runtimes (containerd, CRI-O) and the OCI standards. It develops Kubernetes architecture: control plane (API server, etcd, scheduler, controller manager), nodes (kubelet, kube-proxy, container runtime), and core resources (pods, services, deployments, configmaps, secrets). It compares Docker Swarm and Kubernetes, discusses service discovery, load balancing, storage, and security. It provides practical guidance for containerizing applications and choosing orchestration platforms."
keywords: [containers, Docker, Kubernetes, orchestration, containerd, microservices, OCI]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Docker documentation; Kubernetes documentation"
  - "containerd, CRI-O documentation; OCI specifications"
  - "Burns et al. — 'Designing Distributed Systems', Ch. 8"
evidence_class: widely_accepted_practice
related: [cl-04-kubernetes, cl-01-service-models, cl-07-security]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/03_containers.md
document_type: document
last_reviewed: 2026-11-25
---

# Containers and Container Orchestration



## 1. From VMs to Containers

**Virtual Machines**: hypervisor virtualizes hardware; each VM runs full OS; heavy isolation; slow startup (minutes).

**Containers**: share host OS kernel; isolate processes via namespaces and cgroups; lightweight; fast startup (seconds); pack more per host.

Containers provide process-level isolation without VM overhead—ideal for microservices and cloud-native apps.

## 2. Docker Fundamentals

### 2.1 Images and Containers

- **Image**: read-only template with application code, dependencies, OS libraries.
- **Container**: running instance of image; writable layer on top.

```bash
# Pull image
docker pull nginx:latest

# Run container
docker run -d -p 8080:80 --name web nginx

# List containers
docker ps

# Execute command in container
docker exec -it web bash
```

### 2.2 Dockerfile

Build instructions for images:

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["node", "server.js"]
```

Best practices:
- **Multi-stage builds**: build in one stage, copy artifacts to minimal final image.
- **Layer caching**: order instructions to maximize cache hits.
- **Minimal base images**: Alpine, distroless, scratch.
- **Non-root user**: security best practice.

### 2.3 Docker Architecture

- **Docker daemon**: manages containers, images, networks.
- **Docker CLI**: client for daemon.
- **Docker Hub**: public registry.
- **Docker Compose**: multi-container apps on single host.

## 3. Container Runtimes

### 3.1 containerd

CNCF graduated project; industry-standard runtime; used by Docker, Kubernetes.

### 3.2 CRI-O

Lightweight runtime for Kubernetes; OCI-compliant; minimal.

### 3.3 OCI Standards

Open Container Initiative defines:
- **Image spec**: image format.
- **Runtime spec**: container runtime interface.
- **Distribution spec**: registry API.

## 4. Kubernetes

Kubernetes (K8s) is the dominant container orchestration platform.

### 4.1 Architecture

**Control Plane**:
- **API Server**: REST API for all operations.
- **etcd**: distributed key-value store for cluster state.
- **Scheduler**: assigns pods to nodes.
- **Controller Manager**: runs controllers (replication, deployment, etc.).

**Nodes**:
- **kubelet**: agent; manages pods on node.
- **kube-proxy**: network proxy; service load balancing.
- **Container Runtime**: containerd, CRI-O.

### 4.2 Core Resources

- **Pod**: smallest deployable unit; one or more containers sharing network/storage.
- **Deployment**: declarative updates for pods; rolling updates, rollbacks.
- **Service**: stable endpoint for pods; load balancing.
- **ConfigMap**: configuration data.
- **Secret**: sensitive data (passwords, tokens).
- **Namespace**: logical partitioning.
- **Ingress**: HTTP/HTTPS routing to services.
- **PersistentVolume (PV)**: storage abstraction.
- **PersistentVolumeClaim (PVC)**: request for storage.

### 4.3 Example Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: nginx:1.25
        ports:
        - containerPort: 80
        resources:
          requests:
            memory: "64Mi"
            cpu: "250m"
          limits:
            memory: "128Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
  type: LoadBalancer
```

### 4.4 kubectl Commands

```bash
kubectl apply -f deployment.yaml
kubectl get pods
kubectl get services
kubectl logs -f pod/web-xxx
kubectl exec -it pod/web-xxx -- /bin/sh
kubectl scale deployment web --replicas=5
kubectl rollout status deployment/web
kubectl rollout undo deployment/web
```

## 5. Docker Swarm vs Kubernetes

| Feature | Docker Swarm | Kubernetes |
|---|---|---|
| Complexity | Lower | Higher |
| Features | Basic orchestration | Rich ecosystem |
| Ecosystem | Docker-native | CNCF, huge ecosystem |
| Production | Suitable for small | Enterprise-grade |
| Learning curve | Gentle | Steep |

Swarm is simpler for small deployments; Kubernetes dominates for production at scale.

## 6. Container Networking

### 6.1 Docker Networks

- **Bridge**: default; containers on same host communicate.
- **Host**: container uses host network.
- **Overlay**: multi-host networking (Swarm, K8s).

### 6.2 Kubernetes Networking

- **Pod network**: each pod gets IP; containers in pod share network.
- **Service**: virtual IP/load balancer for pods.
- **Ingress**: HTTP routing to services.
- **Network policies**: firewall rules for pod traffic.

## 7. Container Storage

- **Volumes**: persistent storage; survive container restarts.
- **Bind mounts**: host directory mounted into container.
- **tmpfs**: in-memory storage.
- **Kubernetes PV/PVC**: abstract storage; support NFS, EBS, GCE PD, Ceph, etc.

## 8. Container Security

- **Non-root user**: run containers as non-root.
- **Read-only filesystem**: prevent writes except volumes.
- **Minimal images**: fewer packages = fewer vulnerabilities.
- **Image scanning**: scan for vulnerabilities (Trivy, Clair).
- **Runtime security**: seccomp, AppArmor, SELinux.
- **Pod security policies**: restrict privileged containers.

## 9. When to Use Containers

- **Microservices**: independent deployment, scaling.
- **CI/CD**: consistent build/test environments.
- **Dev/prod parity**: same container runs everywhere.
- **Resource efficiency**: pack more apps per host than VMs.
- **Portability**: run anywhere (laptop, cloud, on-prem).

## 10. Summary

Containers provide lightweight, portable isolation for applications. Docker popularized containers; Kubernetes orchestrates them at scale. Container images are layered, reproducible, and portable; orchestration handles scheduling, scaling, and self-healing. Containers are the foundation of cloud-native architectures—combined with serverless, service mesh, and GitOps, they enable modern distributed systems.

## 11. Container Isolation: Namespaces and Cgroups

Containers achieve isolation not through hardware virtualization but through two Linux kernel mechanisms: **namespaces** and **cgroups** (control groups). Understanding these primitives is essential for reasoning about container security and performance.

**Namespaces** provide isolation of kernel resources. Each namespace gives processes inside it a distinct view of a particular resource:

- `pid` namespace: the container sees only its own processes; PID 1 inside the container is unrelated to PID 1 on the host.
- `net` namespace: the container has its own network stack, interfaces, and routing table.
- `mnt` namespace: the container has its own mount table and filesystem view.
- `uts` namespace: the container has its own hostname and domain name.
- `ipc` namespace: the container has its own inter-process communication resources (shared memory, message queues).
- `user` namespace: the container's UID/GID space is mapped to a different range on the host, so a process running as root inside the container (UID 0) may map to an unprivileged UID on the host.

A container shares the host kernel; it is not a virtual machine. This is why containers start in milliseconds (no guest OS to boot) and why a kernel vulnerability affects all containers on the host. It is also why container escapes—exploiting a kernel bug or misconfiguration to break out of the namespace/cgroup sandbox—are a critical security concern.

**Cgroups** (control groups) limit and account for resource usage. They enforce CPU shares/quotas, memory limits, I/O bandwidth, and process counts. Without cgroups, a single container could consume all host memory or CPU, starving other containers. Kubernetes resource requests and limits map directly onto cgroup settings.

A useful mental model: **a container is a process (or set of processes) with isolated namespaces and constrained cgroups**. The container runtime (containerd, CRI-O) creates these namespaces and cgroups, sets up the root filesystem from the image layers, and starts the entrypoint process. Docker adds a user-friendly API and image build tooling on top of these primitives.

## 12. Container Images: Layers and Immutability

A container image is a **read-only, layered filesystem** plus metadata (entrypoint, environment variables, exposed ports, user). Each instruction in a Dockerfile produces a layer:

```dockerfile
FROM python:3.11-slim          # base layer
WORKDIR /app                   # layer 1
COPY requirements.txt .        # layer 2
RUN pip install -r requirements.txt  # layer 3 (large)
COPY . .                       # layer 4
CMD ["python", "app.py"]       # metadata, not a layer
```

Layers are content-addressed and shared across images. If two images share the same base layer and the same `pip install` layer, they are stored once. This makes image pulls efficient: the runtime only downloads layers it doesn't already have.

Immutability is a design principle: **images are never modified at runtime**. When a container runs, the runtime creates a writable layer on top of the image (the "container layer"). All writes go to this layer; the image remains pristine. When the container is removed, the writable layer is discarded. This makes containers ephemeral by default—consistent with the "cattle, not pets" philosophy.

Best practices for image construction:

- **Minimize layers and size**: fewer layers mean faster builds and pulls. Combine related commands; use multi-stage builds to exclude build tools from the final image.
- **Order layers for cache efficiency**: put infrequently-changing layers (dependencies) before frequently-changing ones (application code) so Docker can reuse cached layers.
- **Use specific, pinned versions**: `python:3.11.4-slim` rather than `python:3.11-slim` or `python:latest`. Pin by digest for maximum reproducibility.
- **Run as non-root**: add a `USER` directive; running as root inside the container increases blast radius if the container is compromised.
- **Scan images**: use tools like Trivy, Grype, or Docker Scout to scan for known vulnerabilities before deployment.

## 13. Container Runtimes and the OCI Standards

The **Open Container Initiative (OCI)** defines industry standards for container formats and runtimes. Two key specifications:

- **OCI Image Specification**: defines the image format (manifest, config, layers).
- **OCI Runtime Specification**: defines the container lifecycle (create, start, stop) and the `config.json` describing namespaces, cgroups, and mounts.

**containerd** is a high-performance container runtime that implements the OCI runtime spec. It is the default runtime for Kubernetes (via the CRI interface) and is used by Docker. **CRI-O** is a lightweight, Kubernetes-focused runtime that also implements CRI. **runc** is the reference OCI runtime implementation; it is what actually creates namespaces and cgroups.

The relationship: Kubernetes → kubelet → CRI (Container Runtime Interface) → containerd/CRI-O → runc → namespaces/cgroups. Docker is not required for Kubernetes; it uses containerd under the hood. This decoupling allows Kubernetes to work with any CRI-compliant runtime.

## 14. Orchestration: From Docker Swarm to Kubernetes

**Docker Swarm** is Docker's built-in orchestration tool. It is simpler than Kubernetes but less feature-rich. Swarm uses "services" (declarative definitions of replicated containers) and "tasks" (individual container instances). It provides service discovery, load balancing, rolling updates, and secrets. Swarm is appropriate for small teams or simple use cases where Kubernetes is overkill.

**Kubernetes** is the industry standard. It provides:

- **Declarative configuration**: you describe desired state ("3 replicas of this deployment, each with 512MB memory"); controllers continuously reconcile actual state to desired state.
- **Self-healing**: if a container crashes, the kubelet restarts it; if a node fails, the scheduler reschedules its pods elsewhere.
- **Horizontal scaling**: the Horizontal Pod Autoscaler (HPA) adjusts replica count based on CPU/memory/custom metrics.
- **Service discovery and load balancing**: Services provide stable DNS names and virtual IPs; kube-proxy load-balances across pods.
- **Storage abstraction**: PersistentVolumes decouple storage from pods; StorageClasses provision dynamically.
- **Extensibility**: CRDs (Custom Resource Definitions), operators, and admission controllers allow domain-specific extensions.

Kubernetes is complex. The control plane (API server, etcd, scheduler, controller manager) and node components (kubelet, kube-proxy, container runtime) must be understood and operated. Managed Kubernetes services (EKS, AKS, GKE, OpenShift) handle control plane operations but leave node and workload management to the consumer.

## 15. Worked Example: Containerizing a Three-Tier Application

Consider a typical web application with a frontend, backend API, and database:

**Frontend (React SPA)**: Build with Node.js in a multi-stage Dockerfile. Stage 1: `node:20` builds the app with `npm run build`. Stage 2: `nginx:alpine` serves the static files. Final image is small (~20MB) with no Node.js runtime.

**Backend API (Python/FastAPI)**: Single-stage Dockerfile using `python:3.11-slim`. Install dependencies, copy code, run with `uvicorn`. Expose port 8000. Health check endpoint `/health` for orchestration probes.

**Database (PostgreSQL)**: Use the official `postgres:16` image. Mount a PersistentVolume for data. Configure via environment variables. Do not run in the same pod as the backend—use a separate StatefulSet or managed database service.

**Kubernetes deployment**:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: backend
  template:
    metadata:
      labels:
        app: backend
    spec:
      containers:
      - name: backend
        image: registry.example.com/backend:v1.2.3
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 30
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 10
```

Key points: resource requests ensure scheduling; limits prevent runaway consumption; liveness probes restart unhealthy containers; readiness probes remove containers from service endpoints until ready.

## 16. Security Considerations

Container security has several layers:

- **Image security**: scan for vulnerabilities, use minimal base images, sign images (cosign, Notary) to verify provenance.
- **Runtime security**: run as non-root, drop capabilities, use read-only filesystems where possible, apply seccomp/AppArmor profiles.
- **Orchestration security**: RBAC for Kubernetes API access, network policies for pod-to-pod traffic, pod security standards (restricted/baseline/privileged).
- **Supply chain security**: verify image signatures, use trusted registries, scan dependencies.
- **Secret management**: never bake secrets into images; use Kubernetes Secrets, external secret stores (Vault, AWS Secrets Manager), or sealed secrets.

The shared responsibility model applies: the container runtime and orchestrator provide isolation primitives; the consumer must configure them correctly.

## 17. Exercises

1. **Namespace mapping**: A container needs to bind to port 80 inside its network namespace but the host already has a service on port 80. Explain how this is possible and what mechanisms enable it.
2. **Layer optimization**: Given a Dockerfile that copies application code before installing dependencies, explain why builds are slow and rewrite it for optimal caching.
3. **Runtime comparison**: Compare containerd and CRI-O for a Kubernetes cluster. When would you choose one over the other?
4. **Security audit**: A Dockerfile runs as root, copies a `.env` file containing API keys, and uses `apt-get install` without version pinning. Identify all security issues and provide a corrected Dockerfile.
5. **Orchestration decision**: A team of 5 engineers needs to deploy a simple REST API with a database. Should they use Docker Swarm, Kubernetes, or a managed container service (ECS, Cloud Run)? Justify your answer considering complexity, cost, and operational overhead.

## 18. Container Networking

Containers need network connectivity for inter-service communication, external access, and service discovery. Kubernetes provides several networking models:

- **Pod networking**: Each pod gets its own IP address (typically from the cluster's pod CIDR). Containers within a pod share the network namespace, so they communicate via `localhost`.
- **Service networking**: Services provide stable virtual IPs and DNS names that load-balance across pods. kube-proxy implements this using iptables or IPVS rules.
- **Ingress networking**: Ingress controllers (nginx, Traefik, ALB) provide HTTP/HTTPS routing from external traffic to services.
- **Network policies**: Firewall rules controlling pod-to-pod traffic.

Container network plugins (CNI) implement the actual networking: Calico, Cilium, Flannel, AWS VPC CNI. The choice affects performance, features (network policy, eBPF), and scalability.

## 19. Volumes and Persistent Storage

Containers have ephemeral filesystems by default; data written to the container layer is lost when the container is removed. Persistent storage requires volumes:

- **emptyDir**: Temporary storage tied to pod lifecycle; useful for cache or scratch space.
- **hostPath**: Mounts a host directory into the pod; useful for logs or node-specific data, but breaks portability.
- **PersistentVolume (PV)**: Cluster-level storage resource; dynamically or statically provisioned.
- **PersistentVolumeClaim (PVC)**: Pod-level request for storage; binds to a PV.
- **ConfigMap/Secret volumes**: Mount configuration data as files.
- **CSI drivers**: Container Storage Interface drivers for cloud volumes (EBS, Persistent Disk, Azure Disk).

Stateful workloads (databases, message queues) require persistent storage and are typically deployed as StatefulSets rather than Deployments.

## 20. Container Orchestration Decision Framework

Choosing between orchestration platforms:

- **Docker Swarm**: Simple, built into Docker, good for small teams or simple use cases. Limited features compared to Kubernetes.
- **Kubernetes**: Industry standard, powerful, complex. Best for large-scale, multi-team environments, complex workloads, and cloud-native architectures.
- **Managed container services** (AWS ECS, Azure Container Apps, GCP Cloud Run): Simpler than Kubernetes, managed by provider. Good for teams wanting containers without Kubernetes complexity.
- **Serverless containers** (AWS Fargate, Azure Container Instances): Run containers without managing servers. Pay per use, automatic scaling. Good for batch jobs, microservices with variable load.

Decision factors: team size and expertise, workload complexity, scalability requirements, operational overhead tolerance, existing infrastructure, and cost model.

## 21. Container Runtime Security

Container runtimes provide isolation but have security considerations:

- **User namespaces**: Map container UIDs to unprivileged host UIDs; reduces blast radius of container escapes.
- **Seccomp profiles**: Restrict system calls available to containers; default Docker profile blocks dangerous syscalls.
- **AppArmor/SELinux**: Mandatory access control for container processes; restrict file access and capabilities.
- **Read-only root filesystem**: Prevent writes to container image layers; use volumes for writable data.
- **Capability dropping**: Remove Linux capabilities not needed by the application (e.g., `NET_ADMIN`, `SYS_ADMIN`).
- **No-new-privileges**: Prevent privilege escalation via setuid binaries.

Runtime security tools: Falco (runtime threat detection), Sysdig, Aqua Security, Twistlock.

## 22. Container Orchestration at Scale

Running containers at scale requires addressing:

- **Cluster sizing**: node pools for different workload types (general, compute, memory, GPU).
- **Multi-tenancy**: namespace isolation, resource quotas, network policies.
- **High availability**: control plane HA, etcd quorum, multi-AZ node distribution.
- **Disaster recovery**: etcd backups, cluster state backups, tested recovery procedures.
- **Upgrade strategies**: rolling upgrades, blue-green deployments, canary releases.

Managed Kubernetes services (EKS, AKS, GKE) handle control plane operations but leave node and workload management to the consumer.

## 23. Further Reading

- "Docker Deep Dive" by Nigel Poulton — comprehensive Docker and container technology.
- "Kubernetes: Up and Running" by Burns, Beda, and Hightower — practical Kubernetes guide.
- OCI specifications (opencontainers.org) — image and runtime standards.
- Kubernetes documentation (kubernetes.io) — authoritative reference.
- "Container Security" by Liz Rice — security-focused container guide.
