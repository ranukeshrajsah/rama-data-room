---
id: cs-006
title: "Operating System Security and Hardening"
domain: cybersecurity
subdomain: os_security
abstract: "Host-level security: Linux and Windows hardening, privilege separation, mandatory access control, sandboxing, secure boot, patch management, logging and audit, container security foundations, and the kernel attack surface."
keywords: [OS hardening, SELinux, AppArmor, sandboxing, privilege separation, secure boot, patch management, container security, kernel security]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["CIS Benchmarks", "NIST SP 800-123 guide to general server security", "SELinux documentation", "Windows Security Baseline", "Docker/Podman security docs"]
evidence_class: widely_accepted_practice
related: [cs-001, cs-011, cs-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/34_CYBERSECURITY/06_os_hardening.md
document_type: document
last_reviewed: 2026-11-25
---

# Operating System Security and Hardening

The OS is the foundation of host security — it mediates all resource access. A hardened OS is the last line of defense when application security fails.

## 1. Core Security Mechanisms

### 1.1 Authentication and access control

- **Users and groups**: principle of least privilege — no root/admin for daily work.
- **File permissions**: Unix mode bits (rwx), ACLs for granular control; Windows NTFS ACLs.
- **Mandatory Access Control (MAC)**: SELinux (RHEL/Fedora), AppArmor (Ubuntu/SUSE), Windows Mandatory Integrity Control — system-enforced labels beyond discretionary permissions.
  - **SELinux**: every process and file has a security context; policies define allowed transitions — extremely powerful but complex; targeted policy is practical middle ground.
  - **AppArmor**: path-based profiles — simpler than SELinux, default on Ubuntu.
- **Capabilities (Linux)**: fine-grained privileges (CAP_NET_BIND_SERVICE) — split root powers.

### 1.2 Process isolation

- **Namespaces** (Linux): PID, network, mount, user, IPC, UTS — containers' foundation.
- **cgroups**: resource limits (CPU, memory, I/O) — prevent resource exhaustion.
- **seccomp**: syscall filtering — restrict which syscalls a process can make.
- **chroot/jails**: limited filesystem visibility — FreeBSD jails, Solaris zones, Linux chroot (weak alone).

### 1.3 Memory protection

- **ASLR** (Address Space Layout Randomization): randomize memory addresses — defeats return-oriented programming.
- **NX/DEP**: non-executable memory — prevents shellcode injection.
- **Stack canaries**: detect stack buffer overflows.
- **CFI** (Control Flow Integrity): enforce valid control flow — kernel and user-space.

## 2. Hardening Practices

### 2.1 Linux hardening

- **Minimal installation**: remove unneeded packages/services.
- ** CIS Benchmarks**: industry-standard hardening guides — level 1 (general use) and level 2 (high security).
- **SSH hardening**: disable password auth, use keys, disable root login, change port (security through obscurity — minimal benefit), fail2ban for brute force.
- **Kernel hardening**: sysctl parameters (disable IP forwarding if not needed, restrict core dumps), kernel module signing.
- **Audit**: auditd for syscall monitoring — file access, privilege escalation.

### 2.2 Windows hardening

- **Windows Security Baseline / Defender**: Microsoft baseline configurations, Defender AV/EDR.
- **AppLocker/WDAC**: application whitelisting — only approved executables run.
- **Credential Guard**: isolate LSASS credentials — protects against credential dumping.
- **Attack Surface Reduction (ASR) rules**: Defender exploit protection — block Office child processes, script abuse.
- **BitLocker**: full-disk encryption.

## 3. Secure Boot and Firmware

- **UEFI Secure Boot**: verify bootloader/kernel signatures — prevents bootkit/rootkit persistence.
- **TPM** (Trusted Platform Module): hardware root of trust — measured boot, key storage, BitLocker key escrow.
- **Measured boot**: log boot components to TPM — remote attestation verifies system integrity.
- **Firmware vulnerabilities**: UEFI/BIOS bugs — less visible than OS, harder to patch (see treatise 11).

## 4. Patch Management

- **Vulnerability scanning**: OpenVAS, Nessus, Qualys — identify missing patches.
- **Prioritization**: CVSS + exploitability + exposure — not all CVEs equal.
- **Automation**: WSUS (Windows), unattended-upgrades (Linux), Ansible/Salt for fleet management.
- **Testing**: patch test environments before production rollout.
- **Zero-day window**: time between disclosure and patch — virtual patching (WAF rules) bridges the gap.

## 5. Logging and Audit

- **Centralized logging**: syslog, Windows Event Log → SIEM (treatise 16).
- **Audit policies**: log authentication, privilege escalation, file access to sensitive data.
- **Tamper protection**: logs immutable once written — append-only storage, remote syslog.
- **Retention**: balance storage cost vs. forensic needs — typically 90 days minimum for security logs.

## 6. Container Security Foundations

Containers share the host kernel — isolation is weaker than VMs:

- **Image security**: scan for vulnerabilities (Trivy, Grype), minimal base images (distroless, alpine), signed images (cosign).
- **Runtime security**: read-only filesystems, non-root users, dropped capabilities, seccomp profiles.
- **Orchestration**: Kubernetes RBAC, network policies, pod security standards.
- **VM vs. container**: VMs provide stronger isolation (hardware virtualization); containers provide lighter weight — choose based on threat model.

## 7. Summary

OS security combines access control (permissions, MAC), process isolation (namespaces, sandboxing), memory protection (ASLR, DEP, CFI), hardening (minimal services, secure configurations), secure boot (UEFI, TPM), patch management, and logging. Defense in depth means the OS is one layer — application and network security remain essential.

## 8. Linux Privilege Model Deep Dive

The Linux privilege model is more nuanced than "root vs. user":

**User IDs (UIDs)**: 0 = root (full privileges), 1–999 = system accounts, 1000+ = regular users. Processes run with the privileges of their UID — a compromised process can only do what its UID allows.

**Groups and supplementary groups**: users belong to groups; file access checks consider all groups. `sudo` grants temporary root — configured via `/etc/sudoers` with fine-grained rules (which commands, which users, whether password required).

**Capabilities**: Linux splits root's powers into ~40 discrete capabilities:

| Capability | Power |
|---|---|
| CAP_NET_BIND_SERVICE | Bind to ports <1024 |
| CAP_NET_RAW | Raw socket access (packet crafting) |
| CAP_SYS_ADMIN | Mount filesystems, namespaces (≈root) |
| CAP_DAC_OVERRIDE | Bypass file permission checks |
| CAP_SETUID | Change process UID |
| CAP_SYS_PTRACE | Debug/trace other processes |

`setcap` grants specific capabilities to binaries without full root — e.g., `ping` needs `CAP_NET_RAW` but shouldn't run as root. `getcap`/`setcap` manage this.

**setuid/setgid binaries**: `chmod u+s` makes a binary run with the file owner's privileges — necessary for `sudo`, `passwd`, `ping`. Attack surface: any setuid binary with a vulnerability is a privesc path. Audit with `find / -perm -4000`.

**Privilege escalation paths**: kernel exploits (Dirty Pipe, Dirty COW), misconfigured sudo rules, writable service files, PATH hijacking, cron job abuse, NFS no_root_squash, Docker socket access.

## 9. SELinux and AppArmor Deep Dive

Mandatory Access Control goes beyond discretionary permissions — the *system* enforces policy regardless of file ownership.

### SELinux (Security-Enhanced Linux)

- **Subjects**: processes (domains like `httpd_t`, `mysqld_t`).
- **Objects**: files, ports, processes (all labeled).
- **Labels**: every entity has a security context `user:role:type:level` — e.g., `system_u:object_r:httpd_sys_content_t:s0`.
- **Policy**: rules define allowed transitions — `httpd_t` can read `httpd_sys_content_t` but not `etc_t`.
- **Enforcement modes**: Enforcing (blocks violations), Permissive (logs only), Disabled.
- **Targeted policy**: protects specific services, not the whole system — practical middle ground between Disabled and strict MLS.

**SELinux troubleshooting**: `ausearch -m avc` finds access vector cache denials; `audit2allow` generates policy rules from denials; `semanage`/`sealert` manage contexts.

### AppArmor

- **Path-based profiles**: rules like `/usr/sbin/nginx { /var/www/** r, }` — simpler than SELinux's label model.
- **Profiles**: per-application — `aa-status` shows loaded profiles, `aa-genprof` generates from execution trace.
- **Default on Ubuntu**: many profiles ship enabled — Firefox, Chrome, etc.
- **Complain/enforce modes**: like SELinux permissive/enforcing.

**Comparison**:

| Feature | SELinux | AppArmor |
|---|---|---|
| Labeling | Type-based (contexts) | Path-based (profiles) |
| Complexity | High | Medium |
| Default distros | RHEL, Fedora, CentOS | Ubuntu, openSUSE |
| Multi-level security | Yes (MLS) | No |
| Learning curve | Steep | Moderate |

## 10. Container Security Architecture

Containers share the host kernel — isolation is fundamentally weaker than VMs:

**Namespace isolation**: PID, network, mount, UTS, IPC, user namespaces create the illusion of separate systems. A container escape = host compromise.

**cgroup resource limits**: prevent one container from starving others — CPU, memory, I/O, PID limits.

**seccomp profiles**: filter syscalls — default Docker profile blocks ~44 dangerous syscalls; custom profiles can be stricter.

**Capabilities**: containers get a reduced capability set by default — `CAP_SYS_ADMIN` is the dangerous one (enables namespace/mount operations).

**Image security**:
- **Minimal base images**: `distroless`, `alpine`, `scratch` — fewer packages = smaller attack surface.
- **Vulnerability scanning**: Trivy, Grype, Snyk — scan images before deployment.
- **Image signing**: cosign, Notary — verify image provenance and integrity.
- **Immutable images**: never modify running containers — rebuild and redeploy.

**Runtime security**:
- Read-only root filesystem (`--read-only`)
- Non-root user (`USER` directive)
- Dropped capabilities (`--cap-drop ALL`)
- No privilege escalation (`--security-opt no-new-privileges`)
- Seccomp profile (`--security-opt seccomp=profile.json`)

**Kubernetes-specific**:
- **RBAC**: fine-grained API access control — who can do what to which resources.
- **Network policies**: default-deny pod-to-pod communication — explicit allow rules.
- **Pod Security Standards**: baseline/restricted profiles — enforce security contexts.
- **Service mesh** (Istio, Linkerd): mTLS between services, fine-grained traffic policies.

## 11. Patch Management Strategy

Effective patch management is a risk-based process, not "patch everything":

**Vulnerability assessment**:
1. Scan: OpenVAS, Nessus, Qualys, Microsoft Defender Vulnerability Management — identify missing patches and misconfigurations.
2. Prioritize: CVSS base score × exploitability (EPSS score, CISA KEV catalog) × asset criticality.
3. CISA KEV (Known Exploited Vulnerabilities): vulnerabilities with confirmed exploitation — patch these first regardless of CVSS.

**Patch deployment**:
- **Test environment**: validate patches don't break applications.
- **Phased rollout**: canary → pilot → production — limit blast radius.
- **Automation**: WSUS/SCCM (Windows), unattended-upgrades/Ansible (Linux), Kubernetes operators for container images.
- **Rollback plan**: every patch deployment needs a tested rollback path.

**Zero-day window**: time between vulnerability disclosure and patch availability — mitigate with virtual patching (WAF rules, IDS signatures), network segmentation, and compensating controls.

**Metrics**: patch latency (CVE publish → deployed), patch compliance (% systems current), mean time to remediate critical vulnerabilities.

## 12. OS Hardening Checklist

**Linux**:
- [ ] Minimal installation — remove unneeded packages/services
- [ ] CIS Benchmark Level 1 applied
- [ ] SSH: key-only auth, disable root login, disable password auth
- [ ] SELinux/AppArmor enforcing (not permissive)
- [ ] Automatic security updates enabled
- [ ] Firewall (firewalld/ufw/nftables) — default deny inbound
- [ ] Audit logging enabled (auditd)
- [ ] No unnecessary setuid binaries
- [ ] Kernel parameters hardened (sysctl)
- [ ] File integrity monitoring (AIDE, OSSEC)

**Windows**:
- [ ] Windows Security Baseline applied
- [ ] Defender AV/EDR enabled with ASR rules
- [ ] Credential Guard enabled (LSASS protection)
- [ ] AppLocker/WDAC application whitelisting
- [ ] BitLocker full-disk encryption
- [ ] LAPS (Local Administrator Password Solution) for local admin passwords
- [ ] PowerShell logging and constrained language mode
- [ ] SMBv1 disabled, SMB signing required
- [ ] RDP restricted (NLA, IP allowlist, or disabled)
- [ ] Windows Update automatic, WSUS/SCCM managed

**macOS**:
- [ ] System Integrity Protection (SIP) enabled
- [ ] FileVault full-disk encryption
- [ ] Gatekeeper enabled (app notarization)
- [ ] Firewall enabled
- [ ] MDM profile for enterprise management
- [ ] Regular macOS updates

## 13. Exercises

1. **Privilege escalation**: You're auditing a Linux server. Find all setuid binaries, sudo rules, and capabilities. Which present the highest risk?
2. **SELinux policy**: A web app needs to read `/var/www/html` and write logs to `/var/log/app`. Write the SELinux contexts and policy rules needed.
3. **Container hardening**: Write a Dockerfile for a Node.js app that runs as non-root, uses read-only filesystem, drops all capabilities, and has a minimal attack surface.
4. **Patch prioritization**: You have 50 unpatched CVEs. 5 are in CISA KEV, 10 are critical CVSS but not exploited, 35 are medium/low. What's your patching order and timeline?
5. **MAC comparison**: Your organization runs both RHEL (SELinux) and Ubuntu (AppArmor) servers. Write a comparison of the two MAC systems for your security team.

## 14. Further Reading

- CIS Benchmarks — hardening guides for all major OSes.
- NIST SP 800-123 — Guide to General Server Security.
- "The Linux Programming Interface" by Michael Kerrisk — deep syscall/kernel coverage.
- SELinux Notebook (SELinuxProject.org) — comprehensive SELinux reference.
- Docker Security documentation and CIS Docker Benchmark.
- Windows Security Baseline and Security Compliance Toolkit.
- "Practical Linux Hardening" by Carlos Morillo.

## 15. Kernel Security Mechanisms

The kernel is the ultimate security boundary — understanding its protections reveals both capabilities and attack surface.

**Memory protection**:
- **ASLR**: randomizes memory layout — defeats return-oriented programming (ROP) and ret2libc attacks. Check: `cat /proc/sys/kernel/randomize_va_space` (2 = full randomization).
- **NX/DEP**: marks stack/heap non-executable — prevents shellcode injection. CPU feature (NX bit), kernel enforces.
- **Stack canaries**: random value before return address — detects stack buffer overflows. Compiler-inserted (`-fstack-protector-strong`).
- **CFI** (Control Flow Integrity): validates indirect calls/jumps — kernel CFI (kCFI) on Linux, Intel CET on x86.

**Kernel attack surface**:
- **System calls**: user→kernel interface — seccomp filters restrict which syscalls a process can make.
- **Kernel modules**: loadable code — signed modules prevent unauthorized loading; lockdown mode restricts even root.
- **eBPF**: extended Berkeley Packet Filter — programmable kernel hooks for networking/observability. Powerful but attack surface (kernel verifier bugs).
- **io_uring**: async I/O interface — complex, historically buggy, frequently exploited.

**Kernel hardening parameters** (sysctl):
```bash
# Disable core dumps (prevent memory disclosure)
fs.suid_dumpable = 0
kernel.core_pattern = |/bin/false

# Restrict kernel pointers in logs/proc
kernel.kptr_restrict = 2

# Restrict dmesg access
kernel.dmesg_restrict = 1

# Disable unprivileged user namespaces (reduce container escape surface)
kernel.unprivileged_userns_clone = 0

# Restrict ptrace
kernel.yama.ptrace_scope = 2
```

**Kernel self-protection**:
- **SMEP/SMAP**: prevent kernel from executing/reading user memory — blocks ret2usr attacks.
- **KASLR**: kernel address space layout randomization — kernel equivalent of ASLR.
- **Kernel lockdown**: UEFI Secure Boot → kernel lockdown mode — restricts module loading, /dev/mem access, kexec.
- **SELinux enforcing**: confines kernel exploits — even with kernel code execution, SELinux limits what attacker can do.

## 16. Endpoint Detection and Response (EDR)

EDR is the modern endpoint security paradigm — goes beyond antivirus signature matching:

**Traditional AV**: signature-based — matches files against known malware signatures. Reactive, easily bypassed by polymorphic malware.

**EDR capabilities**:
- **Behavioral detection**: monitors process behavior — suspicious API calls, registry modifications, network connections.
- **Telemetry**: collects process, network, file, registry events — rich data for investigation.
- **Threat hunting**: proactive search for indicators of compromise — query telemetry for anomalous patterns.
- **Automated response**: isolate host, kill process, quarantine file — reduce dwell time.
- **Forensic capabilities**: memory capture, disk imaging, timeline analysis.

**EDR vs. XDR**: EDR focuses on endpoints; XDR (Extended Detection and Response) correlates across endpoint, network, cloud, email — unified detection and response.

**Deployment considerations**:
- Agent performance impact — telemetry collection consumes CPU/IO.
- Privacy concerns — employee monitoring vs. security monitoring balance.
- Coverage gaps — BYOD, personal devices, shadow IT.
- Alert fatigue — too many false positives overwhelm analysts.

**Complementary controls**: EDR is one layer — application whitelisting (AppLocker/WDAC), network segmentation, least privilege, patching remain essential.

## 17. Cloud Workload Security

Cloud workloads face unique security challenges:

**Shared responsibility model**: cloud provider secures the infrastructure (physical, hypervisor, network); customer secures workloads (OS, applications, data, access).

**Container security** (covered in §10): image scanning, runtime protection, orchestration policies.

**Serverless security**: function-level isolation, event source validation, least-privilege execution roles, secret management for function credentials.

**VM security**: hypervisor vulnerabilities (Spectre/Meltdown class), VM escape risks, snapshot/data exposure, metadata service abuse (IMDS).

**Cloud-native controls**:
- **Security groups/NSGs**: network-level access control.
- **IAM policies**: fine-grained resource access — least privilege critical.
- **Encryption**: KMS-managed keys, envelope encryption, customer-managed keys (CMK).
- **Secrets management**: AWS Secrets Manager, Azure Key Vault, HashiCorp Vault — never hardcode.
- **CSPM** (Cloud Security Posture Management): automated misconfiguration detection — ScoutSuite, Prowler, AWS Security Hub.
- **CWPP** (Cloud Workload Protection Platform): runtime protection — Falco, Sysdig, Wiz.

## 18. Exercises (Continued)

6. **Kernel exploit analysis**: Research a recent Linux kernel CVE (e.g., Dirty Pipe CVE-2022-0847). What was the vulnerability? What mitigations would have prevented it?
7. **EDR deployment**: Design an EDR deployment for 500 endpoints. What agents, what policies, what integration with SIEM?
8. **Cloud workload audit**: Audit an AWS EC2 instance for security issues — IAM role permissions, security groups, encryption, patching, logging.
9. **sysctl hardening**: Write a sysctl configuration for a high-security Linux server. Which parameters matter most?
10. **Container escape**: Research a container escape technique (e.g., CVE-2019-5736 runc vulnerability). What defenses prevent it?

## 19. Virtualization Security

Hypervisors are the foundation of cloud and virtualized environments — their security is critical.

**Hypervisor types**:
- **Type 1 (bare metal)**: runs directly on hardware — ESXi, Hyper-V, KVM. Smaller attack surface, better performance.
- **Type 2 (hosted)**: runs on top of OS — VirtualBox, VMware Workstation. Larger attack surface, easier deployment.

**VM escape attacks**: exploit hypervisor vulnerabilities to break out of VM → compromise host → access other VMs. Historical examples: VENOM (QEMU floppy), Cloudburst (VMware), various KVM bugs.

**Mitigations**:
- Keep hypervisor patched — hypervisor CVEs are high severity.
- Minimal hypervisor configuration — disable unused features (USB passthrough, shared folders).
- Hardware-assisted isolation — Intel VT-x, AMD-V with EPT/NPT.
- VM encryption — encrypted VM state, snapshots, memory.
- Separate management network — hypervisor management isolated from VM traffic.

**Side-channel attacks**: Spectre, Meltdown, Foreshadow — exploit CPU speculative execution to read memory across VM boundaries. Mitigations: microcode updates, kernel page-table isolation, disabling hyperthreading (performance cost).

**Snapshot security**: VM snapshots contain memory state — may include secrets, keys, decrypted data. Encrypt snapshots, restrict access, delete when no longer needed.

## 20. Mobile Device Management (MDM)

Enterprise mobile security requires MDM/MAM solutions:

**MDM capabilities**: remote wipe, app whitelisting/blacklisting, configuration profiles, location tracking, jailbreak/root detection, containerization (work profile on Android, managed apps on iOS).

**BYOD challenges**: personal devices accessing corporate data — privacy vs. security balance. Containerization separates work/personal data; selective wipe removes only corporate data.

**Mobile threats**: malicious apps, phishing, unsecured WiFi, device theft, jailbreaking/rooting, app store malware. MDM provides visibility and control but can't prevent all threats.

**Zero trust mobile**: device posture (OS version, patch level, encryption, jailbreak status) informs access decisions — unhealthy devices get limited access or none.

## 21. Incident Response on Endpoints

When endpoint compromise is suspected:

**Detection**: EDR alerts, anomalous process behavior, unauthorized software, suspicious network connections, file integrity changes.

**Containment**: isolate host from network (EDR quarantine), disable compromised account, block malicious IPs/domains at firewall.

**Investigation**: collect forensic artifacts — memory dump, disk image, process list, network connections, registry keys, event logs. Timeline analysis: when did compromise occur, what was accessed, what was exfiltrated?

**Eradication**: remove malware, patch vulnerability, close attack vector, reset credentials, verify no persistence mechanisms remain.

**Recovery**: restore from clean backup or rebuild, monitor for reinfection, validate security controls.

**Lessons learned**: update detection rules, hardening baselines, patch priorities — feed back into security program.
