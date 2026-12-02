---
id: os-014
title: Virtualization and Containers
domain: operating_systems
subdomain: virtualization
abstract: The technologies that enable running multiple operating systems or applications on a single physical machine — hypervisors (Type 1 and Type 2), virtual machines, containers, and the isolation and resource management they provide.
keywords: [virtualization, hypervisor, VM, container, Docker, Kubernetes, Xen, KVM, VMware, isolation, namespace]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["VMware documentation", "KVM documentation", "Docker documentation", "Kubernetes documentation", "Xen documentation"]
evidence_class: widely_accepted_practice
related: ["os-002", "os-013", "os-016"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/14_virtualization_and_containers.md
document_type: document
last_reviewed: 2026-11-25
---

# Virtualization and Containers

## 1. Introduction

Virtualization enables running multiple operating systems or applications on a single physical machine by abstracting hardware resources. Virtual machines (VMs) provide full OS isolation; containers provide process-level isolation with shared kernel. Both are essential for modern computing: cloud infrastructure, microservices, development environments, and resource consolidation all rely on virtualization.

This treatise covers virtualization technologies: hypervisors (Type 1 and Type 2), virtual machines, containers, and the isolation and resource management they provide. It builds on the OS foundations and security treatises and complements the distributed OS treatise.

## 2. Virtual Machines

### 2.1 What is a virtual machine?

A virtual machine (VM) is a software emulation of a physical computer. It has its own virtual hardware (CPU, memory, disk, network) and runs a guest OS. The hypervisor manages the VMs and provides virtual hardware to them.

### 2.2 Hypervisor types

**Type 1 (bare-metal)**: runs directly on hardware, manages VMs without an underlying OS. Examples: Xen, VMware ESXi, Microsoft Hyper-V, KVM.

**Type 2 (hosted)**: runs on top of an OS, manages VMs as applications. Examples: VMware Workstation, VirtualBox, Parallels.

### 2.3 Virtualization techniques

**Full virtualization**: guest OS runs unmodified; hypervisor emulates all hardware. Requires hardware support (Intel VT-x, AMD-V) for performance.

**Para-virtualization**: guest OS is modified to use hypervisor APIs directly, improving performance. Used by Xen.

**Hardware-assisted virtualization**: CPU provides virtualization extensions (Intel VT-x, AMD-V) that allow efficient execution of guest code. Modern VMs use hardware-assisted virtualization.

### 2.4 VM isolation

VMs provide strong isolation: each VM has its own virtual hardware, memory, and devices. A crash or compromise in one VM doesn't affect others. This is used for security (running untrusted code), testing (multiple OS environments), and consolidation (multiple workloads on one machine).

## 3. Containers

### 3.1 What is a container?

A container is a lightweight, isolated process that shares the host kernel. It packages an application with its dependencies (libraries, binaries) into a single unit that can run anywhere. Containers are faster to start and use less resources than VMs.

### 3.2 Container technology

**Linux containers**: use namespaces (process, network, mount, IPC, UTS, user) for isolation and cgroups for resource management. Docker, containerd, and Podman are popular container runtimes.

**Windows containers**: use Windows Server Containers (process isolation) or Hyper-V Containers (VM isolation).

### 3.3 Container images

Container images are read-only templates containing the application and its dependencies. They're built from Dockerfiles and stored in registries (Docker Hub, private registries). Images are layered: each layer is a filesystem change, allowing efficient storage and sharing.

### 3.4 Container orchestration

Container orchestration manages clusters of containers: scheduling, scaling, networking, and storage. Kubernetes is the dominant orchestrator, providing:

- **Pods**: groups of containers that share network and storage.
- **Deployments**: declarative management of application replicas.
- **Services**: load balancing and service discovery.
- **ConfigMaps/Secrets**: configuration and sensitive data management.

## 4. Virtualization vs. Containers

| Feature | Virtual Machines | Containers |
|---|---|---|
| Isolation | Strong (separate kernel) | Weak (shared kernel) |
| Startup time | Seconds to minutes | Milliseconds |
| Resource overhead | High (full OS) | Low (shared kernel) |
| Security | Strong | Medium (shared kernel) |
| Portability | High (full OS) | High (application-level) |
| Use case | OS isolation, legacy apps | Microservices, cloud-native |

## 5. Virtualization Performance

### 5.1 Hardware virtualization

Modern CPUs provide virtualization extensions (Intel VT-x, AMD-V) that allow near-native performance for VMs. These extensions provide:

- **VMX/SVM**: root mode (hypervisor) and non-root mode (guest).
- **EPT/NPT**: hardware-assisted memory virtualization.
- **VMCB/VMCS**: virtual machine control structures.

### 5.2 Para-virtualization

Para-virtualization modifies the guest OS to use hypervisor APIs, improving performance for I/O and system calls. Xen uses para-virtualization for its dom0 (control domain).

### 5.3 Container performance

Containers have near-native performance because they share the host kernel. The overhead is minimal (namespace setup, cgroup configuration). This makes containers ideal for high-performance workloads.

## 6. Security Considerations

### 6.1 VM security

VMs provide strong isolation but have attack surface:
- **Hypervisor vulnerabilities**: bugs in the hypervisor can compromise all VMs.
- **Side channels**: Spectre, Meltdown, Rowhammer can leak data across VMs.
- **VM escape**: exploits that break out of the VM to the host.

### 6.2 Container security

Containers have weaker isolation (shared kernel):
- **Kernel vulnerabilities**: a kernel bug can affect all containers.
- **Privileged containers**: containers with `--privileged` have full host access.
- **Image vulnerabilities**: containers may contain vulnerable libraries.

### 6.3 Mitigations

- **Minimal images**: use distroless or scratch images to reduce attack surface.
- **Read-only filesystems**: prevent writes to container filesystem.
- **Non-root users**: run containers as non-root.
- **Seccomp/AppArmor**: restrict system calls and file access.
- **Network policies**: restrict network access.

## 7. Use Cases

### 7.1 Cloud computing

Cloud providers use virtualization to provide VMs (IaaS) and containers (PaaS, serverless). AWS EC2, Azure VMs, and Google Compute Engine use VMs; AWS Lambda, Google Cloud Functions, and Azure Functions use containers.

### 7.2 Development and testing

Developers use containers for consistent development environments (Docker Compose) and VMs for testing different OS configurations.

### 7.3 Microservices

Microservices architectures use containers for service isolation and scalability. Kubernetes orchestrates containers across clusters.

### 7.4 Legacy application modernization

VMs allow legacy applications to run on modern hardware without modification. Containers allow legacy applications to be containerized for cloud deployment.

## 8. Conclusion

Virtualization and containers are essential technologies for modern computing, enabling resource consolidation, isolation, and portability. Understanding hypervisors, virtual machines, containers, and their security implications is critical for systems programming, cloud architecture, and DevOps. The treatises that follow examine real-time systems, distributed OS, and OS families in detail.

## 9. How Hardware Virtualization Actually Works

Section 5 gestured at VMX/SVM/EPT; this section traces a guest execution through the hardware so the performance claims are concrete.

### 9.1 Root mode vs. non-root mode

Intel VT-x introduces a new CPU mode bit (`"VMX operation"`) orthogonal to privilege rings. In **VMX root mode** the hypervisor runs with full hardware access; in **VMX non-root mode** the guest executes — including at "ring 0" from its own perspective, but the CPU knows it's a guest. Two structures mediate every transition:

- **VMCS (Virtual Machine Control Structure)**: per-VM state — guest registers, host registers, control fields (which events cause exits), and pointers to EPT tables. `VMREAD`/`VMWRITE` instructions access it; `VMLAUNCH` enters the guest, `VMRESUME` re-enters after an exit.
- **EPT (Extended Page Tables)**: second-level address translation. Guest physical addresses → host physical addresses via EPT. A guest page-table walk produces a GPA; the EPT walk then translates GPA→HPA. Combined cost: ~24 memory accesses worst case for nested walk — which is why TLBs cache *combined* guest-virtual→host-physical translations and why huge pages matter even more under virtualization.

### 9.2 Exits: the cost model

Not every guest instruction can run natively. Events causing **VM exits** to the hypervisor:

- Privileged instructions that would affect physical state (CR writes, MSR access, I/O port access unless explicitly virtualized).
- `CPUID`, `INVD`, `WBINVD`, some `RDMSR`/`WRMSR`.
- External interrupts (unless the guest has its own virtual-APIC via APICv/posted interrupts), NMIs, exceptions configured to exit.
- `EPT violations` — guest accessing an unmapped GPA or a page with wrong EPT permissions.
- `HLT`, `PAUSE` handling, `MWAIT`, triple-fault conditions.

Each exit costs ~hundreds to thousands of cycles: save guest state to VMCS, load host state, run the exit handler, decide (emulate and resume, or inject an event back into the guest), `VMRESUME`. High-frequency exits (e.g., a guest polling `CPUID` or doing port I/O without virtio) can reduce VM performance to a fraction of native — this is why **virtio** exists.

### 9.3 Para-virtualization and virtio

**Virtio** is the standardized paravirtual I/O interface: the guest driver knows it's talking to a hypervisor and uses shared-memory descriptor rings instead of emulating real hardware. The device model splits into a frontend (guest driver) and backend (host process or kernel thread). Benefits: no port-I/O exits, batched completions, and near-native throughput — virtio-net and virtio-blk are the default in every mainstream hypervisor. QEMU's `-device virtio-*-pci` vs. emulated `e1000`/`ide` illustrates the gap: emulated devices trap every I/O; virtio devices do DMA on shared rings.

Xen's original para-virtualization went further: the guest kernel itself was modified to make hypercalls (`vmcall`) instead of executing privileged instructions — eliminating most exits at the cost of a modified kernel. Modern Xen supports HVM (hardware virtualization) as the default, with PV only for special cases.

## 10. Container Internals: Namespaces, Cgroups, and the OCI Stack

Section 3.2 listed the ingredients; here is how they compose into "a container" as users experience it.

### 10.1 The seven namespaces

Linux provides seven namespace types, each virtualizing one kernel-global resource:

| Namespace | Flag | What it isolates |
|---|---|---|
| mount | `CLONE_NEWNS` | Mount table — container sees its own filesystem tree |
| UTS | `CLONE_NEWUTS` | Hostname and domain name |
| IPC | `CLONE_NEWIPC` | SysV IPC, POSIX message queues |
| PID | `CLONE_NEWPID` | Process ID space — container's init is PID 1 inside |
| network | `CLONE_NEWNET` | Network interfaces, routes, iptables |
| user | `CLONE_NEWUSER` | UID/GID mapping — unprivileged user namespaces map container root to host non-root |
| cgroup | `CLONE_NEWCGROUP` | Cgroup namespace root |

`unshare()` or `clone()` with these flags creates the isolation; `setns()` joins an existing namespace (how `docker exec` enters a running container). A container is "just" a process tree inside this namespace cage — no VM, no separate kernel.

### 10.2 Cgroups: resource control, not isolation

Namespaces hide; **cgroups** (control groups) limit and account. The unified hierarchy (cgroup v2) provides `cpu.max` (bandwidth), `cpu.weight` (relative share), `memory.max`/`memory.high` (limits and throttling), `io.max`/`io.weight` (block I/O), `pids.max` (fork-bomb protection), and `memory.events`/`cpu.stat` for metrics. Docker maps `--memory`, `--cpus`, `--pids-limit` onto these files; Kubernetes translates resource requests/limits into cgroup settings per pod/container.

### 10.3 The OCI runtime stack

The container ecosystem is layered:

- **Image**: OCI image spec — layered filesystem (overlayfs by default), config JSON (entrypoint, env, user), and manifest. Built by `docker build`/`buildah`/`ko`, stored in registries.
- **Runtime**: `runc` (the reference OCI runtime) creates namespaces, cgroups, and executes the container init. Alternatives: `crun` (C, faster startup), `youki` (Rust), gVisor (userspace kernel intercepting syscalls — stronger isolation, slower), Kata Containers (VM-backed containers — VM isolation with container UX).
- **High-level tools**: Docker/Podman (daemon + CLI), containerd/CRI-O (daemonless or minimal daemons for Kubernetes), BuildKit (build engine).
- **Orchestrator**: Kubernetes schedules pods (groups of containers sharing namespaces) onto nodes, manages deployments/replicasets/services/ingress, and enforces network policies (CNI plugins like Calico/Cilium) and storage (CSI drivers).

## 11. Isolation Strength: A Threat-Model Analysis

Section 6 gestured at security; a precise comparison clarifies when each technology suffices.

### 11.1 VM isolation

A VM boundary is a *kernel boundary*: guest kernel bugs don't escape because the guest can't touch host memory (EPT enforces GPA→HPA translation) or execute privileged instructions (they exit to the hypervisor). Escape requires a hypervisor bug (VMCS/EPT handling, device emulation, virtio backend) or a CPU side channel. Historical escapes exist (Venom in QEMU's floppy emulation, Cloudburst-style EPT bugs) but they're rare and high-value — the attack surface is the hypervisor itself, which is small compared to a full OS.

### 11.2 Container isolation

A container boundary is a *namespace + cgroup boundary*: all containers share the host kernel. A kernel vulnerability reachable from inside a container (any syscall, any netlink, any filesystem edge case) potentially compromises the host — which is why container security advisories track kernel CVEs, not just image CVEs. Mitigations stack: user namespaces (container root ≠ host root), seccomp profiles (syscall filtering), read-only rootfs, dropped capabilities, no-new-privileges, and runtime-specific hardening (gVisor's sentry, Kata's VM).

### 11.3 When to choose which

- **VMs**: multi-tenant untrusted workloads, different OS kernels required, strong regulatory isolation, legacy software needing full OS semantics.
- **Containers**: same-kernel microservices, rapid scaling, dev/prod parity, high-density workloads where VM overhead matters.
- **gVisor/Kata**: middle ground — container UX with VM-grade isolation for hostile workloads.
- **Serverless**: containers under the hood, but the isolation boundary is the provider's problem — Firecracker microVMs (used by AWS Lambda/Fargate) give each function a minimal VM for stronger isolation at container-like startup (~125 ms).

## 12. Live Migration and VM State

A capability unique to VMs: **live migration** — moving a running VM between physical hosts without downtime. The mechanism:

1. **Pre-copy**: iterate memory pages, copying dirty pages to the destination while the VM keeps running; repeat until the dirty-page rate is low enough that the remaining set copies quickly.
2. **Stop-and-copy**: pause the VM briefly, copy the final dirty pages + device state, resume on destination.
3. **Post-copy** (optional): let the destination fault in remaining pages lazily from the source.

Total downtime is typically tens to hundreds of milliseconds. Requirements: shared/nas-compatible storage (or storage migration), compatible CPU features across hosts, and network bandwidth ≥ dirty-page rate. Used for load balancing, host maintenance, and evacuating failing hardware — and the reason cloud providers can offer "live resize" and automatic healing.

## 13. Worked Example: `docker run` Trace

Tracing `docker run nginx` through the stack:

1. CLI → daemon API → image pull (if absent) → containerd → `runc create`.
2. `runc` reads image config, sets up overlayfs mount (lowerdirs = image layers, upperdir = writable layer), creates the namespace set + cgroup, and invokes the container init (`/bin/sh -c` wrapper → `nginx`).
3. Init enters namespaces, applies cgroup limits, drops capabilities per the default seccomp+cap profile, and `execve`s nginx as PID 1 inside the PID namespace.
4. On `docker stop`: SIGTERM → grace period → SIGKILL; cgroup teardown; overlay upperdir discarded (or committed for `docker commit`).

The whole sequence is ~100–500 ms — versus ~30 s+ for a VM boot — which is why containers dominate orchestration and VMs dominate isolation-sensitive multi-tenancy.

## 14. Nested Virtualization and the Limits of Abstraction

Running a hypervisor inside a VM — **nested virtualization** — exposes where the abstraction leaks. L2 guests need virtualization extensions virtualized: the L0 hypervisor must emulate VMX/SVM for the L1 guest, which itself emulates them for L2. Intel supports this via "VMCS shadowing" (L1's VMCS accesses trap to L0, which maintains a shadow), but performance drops sharply because every L2 exit becomes an L0 exit plus emulation. AMD-V's `nrip_save` and unrestricted guest mode made nested virt practical earlier.

The broader lesson: virtualization is not perfectly transparent. Exposed hardware features (CPUID leaves, MSRs, APIC behavior, timing via `rdtsc`) differ subtly between bare metal and VMs, and software — games with anti-cheat, some DRM systems, certain drivers — detects and refuses to run virtualized. Hypervisors therefore spend effort on **transparency**: hiding hypervisor signatures from CPUID, virtualizing timers accurately, and passing through real devices via PCIe passthrough/SR-IOV when performance or compatibility demands it.

This also explains why "VMs are slower than bare metal" is the wrong framing: with EPT, APICv, virtio, and SR-IOV, modern VMs achieve 95%+ of native on CPU-bound and I/O-heavy workloads; the remaining gap concentrates in privileged-instruction-heavy, latency-sensitive, or device-emulation-bound paths.

## 15. Unikernels and Library Operating Systems

An extreme point on the virtualization spectrum: **unikernels** compile the application and only the OS services it needs into a single-purpose VM image — no general-purpose kernel, no shell, no unused drivers. MirageOS (OCaml), IncludeOS (C++), and Unikraft implement library OSes where `open()`/`tcp_connect()` are function calls into a minimal runtime linked with the app. The result: boot times in milliseconds, attack surface measured in hundreds of KB, and near-native performance — at the cost of reimplementing OS services per language/runtime and losing the "just run a Linux binary" universality that makes containers attractive. Cloud providers experiment with unikraft-style images for function workloads where the security/performance trade favors minimalism.

## 16. Exercises

1. **Exit frequency.** A guest executes `CPUID` in a tight loop. Estimate VM exits/sec and explain why `kvm`'s `-cpu host` and hypervisor CPUID interception matter. How does `perf`/`kvm_stat` reveal exit reasons?
2. **EPT walk cost.** A 4-level guest page table + 4-level EPT: count the memory accesses for one TLB miss with no caching. How do combined TLBs and 2 MiB pages reduce this?
3. **Namespace escape.** A process in a container calls `unshare(CLONE_NEWUSER)` then `setns()` into a host namespace fd it somehow obtained. Which kernel checks prevent this, and what role does `no_new_privs` play?
4. **Cgroup accounting.** A container sets `memory.max=512M` and `memory.high=400M`. Explain the difference — when does reclaim kick in vs. OOM kill?
5. **Migration math.** A 64 GiB VM dirties 200 MiB/sec; pre-copy achieves 90% convergence in 3 iterations. Estimate total migration time at 10 Gbps and the stop-and-copy window.
6. **Virtio vs emulated.** Compare `virtio-net` vs emulated `e1000` for a 10 Gbps flow: count exits per packet for each and explain the throughput gap.
7. **gVisor trade-off.** gVisor intercepts syscalls in a userspace "sentry" written in Go. Which syscall classes benefit most from interception, and where does the overhead concentrate?

![Gradient descent on f=(x−0.5)²+(y+0.3)²](assets/gradient_descent.png) <!-- asset:cs_main-gradient_descent.png -->

![Training loss decay (exponential + noise floor)](assets/loss_curve.png) <!-- asset:cs_main-loss_curve.png -->

## 17. Further Reading

- *Understanding the Linux Virtual Machine Monitor* / KVM documentation — hypervisor internals.
- Intel SDM Vol. 3C (VMX chapters) — authoritative on VMCS, EPT, exits.
- *Linux Kernel Development* and kernel docs `Documentation/virt/`, `Documentation/admin-guide/cgroup-v2.rst` — namespaces and cgroups.
- OCI runtime spec and runc source — container runtime mechanics.
- Kubernetes documentation — pod/scheduling/networking model.
- Firecracker paper/docs — microVM isolation for serverless.
- *The Datacenter as a Computer* (Barroso, Hölzle, Ranganathan) — warehouse-scale virtualization context.

## 17. Summary of Trade-offs

The decision framework reduces to three questions: **How strong must isolation be?** (VM/kernel boundary vs. namespace boundary vs. userspace kernel) **How much overhead can you afford?** (VM exits, context switches, syscall interception) **What operational model fits?** (VM snapshots and live migration vs. container image layering and orchestrator scheduling). No technology dominates all three — which is why production systems increasingly mix them: VMs for the hostile or heterogeneous workloads, containers for the same-kernel elastic ones, and microVMs/serverless for the short-lived functions in between.
