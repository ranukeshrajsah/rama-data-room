---
id: os-013
title: Protection and Security
domain: operating_systems
subdomain: security
abstract: The OS mechanisms for protecting system resources — user/kernel mode separation, access control, authentication, authorization, auditing, and the security features (ASLR, NX, SMEP/SMAP, PKU) that defend against exploitation.
keywords: [protection, security, access control, authentication, authorization, auditing, ASLR, NX, SMEP, SMAP, PKU, sandbox]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, security", "Windows security documentation"]
evidence_class: widely_accepted_practice
related: ["os-001", "os-009", "os-010", "memstor-005"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/13_protection_and_security.md
document_type: document
last_reviewed: 2026-11-25
---

# Protection and Security

## 1. Introduction

Protection and security are fundamental OS functions that ensure only authorized users and processes can access system resources. The OS provides mechanisms for authentication (verifying identity), authorization (controlling access), and auditing (logging security events). Modern OSes also provide hardware-assisted security features (ASLR, NX, SMEP/SMAP, PKU) to defend against exploitation.

This treatise covers OS protection and security: user/kernel mode separation, access control, authentication, authorization, auditing, and security features. It builds on the OS foundations and memory management treatises and complements the virtualization treatise.

## 2. User/Kernel Mode Separation

### 2.1 Privilege levels

The CPU has privilege levels: user mode (restricted, can't access hardware directly) and kernel mode (privileged, can access all hardware). System calls, interrupts, and exceptions transition from user to kernel mode; return instructions transition back.

### 2.2 Protection ring

x86 has 4 privilege rings (0–3): ring 0 (kernel), ring 1–2 (OS services), ring 3 (user). Modern systems use only ring 0 (kernel) and ring 3 (user); rings 1–2 are unused.

### 2.3 Why separation?

User/kernel separation prevents user programs from:
- Accessing hardware directly (could crash system).
- Accessing other processes' memory (could steal data).
- Modifying OS code (could gain privileges).

## 3. Access Control

### 3.1 Access control models

**Discretionary Access Control (DAC)**: owner controls access. Unix/Linux permissions, Windows ACLs.

**Mandatory Access Control (MAC)**: system controls access. SELinux, AppArmor.

**Role-Based Access Control (RBAC)**: access based on roles. Enterprise systems.

**Attribute-Based Access Control (ABAC)**: access based on attributes. Cloud systems.

### 3.2 Unix/Linux permissions

Unix/Linux uses simple permissions: owner, group, other; read, write, execute. `chmod()` changes permissions; `chown()` changes ownership.

### 3.3 ACLs

ACLs provide fine-grained permissions: specify access for specific users and groups. Used in enterprise environments.

### 3.4 Windows permissions

Windows uses NTFS ACLs: permissions for users and groups, with inheritance from parent directories.

## 4. Authentication and Authorization

### 4.1 Authentication

Authentication verifies user identity. Methods:

- **Password**: user provides password.
- **Public key**: user provides private key.
- **Biometric**: fingerprint, face, iris.
- **Token**: hardware token or smart card.
- **Multi-factor**: combination of methods.

### 4.2 Authorization

Authorization determines what an authenticated user can do. Based on permissions, roles, or policies.

### 4.3 PAM (Pluggable Authentication Modules)

Linux uses PAM for authentication: pluggable modules for different authentication methods (password, fingerprint, smart card).

## 5. Auditing

### 5.1 What is auditing?

Auditing logs security-relevant events: logins, file accesses, system calls, privilege changes. Used for forensics, compliance, and intrusion detection.

### 5.2 Audit mechanisms

- **syslog**: system log for events.
- **auditd**: Linux audit daemon for detailed auditing.
- **Windows Event Log**: Windows event logging.

## 6. Security Features

### 6.1 ASLR (Address Space Layout Randomization)

ASLR randomizes the base addresses of the stack, heap, libraries, and mmap regions, making it harder for attackers to predict addresses for exploitation.

### 6.2 NX (No-Execute)

NX marks pages as non-executable, preventing execution of data pages (stack, heap). This mitigates buffer overflow exploits.

### 6.3 SMEP/SMAP

SMEP prevents kernel from executing user pages; SMAP prevents kernel from accessing user pages. These mitigate privilege escalation.

### 6.4 PKU (Protection Keys for Userspace)

x86 PKU adds per-page protection keys, allowing fine-grained protection within the user address space.

### 6.5 Sandboxing

Sandboxing restricts what a process can do: limit system calls, file access, network access. Used for browsers, applications, and containers.

## 7. Security in Modern OSes

### 7.1 Linux security

Linux provides:
- **SELinux**: mandatory access control.
- **AppArmor**: application sandboxing.
- **Seccomp**: system call filtering.
- **Namespaces**: process isolation.
- **Capabilities**: fine-grained privileges.

### 7.2 Windows security

Windows provides:
- **UAC (User Account Control)**: privilege elevation control.
- **Windows Defender**: antivirus and anti-malware.
- **Credential Guard**: protect credentials from kernel attacks.
- **Device Guard**: code integrity.

### 7.3 macOS security

macOS provides:
- **Gatekeeper**: app notarization and quarantine.
- **System Integrity Protection (SIP)**: protect system files.
- **App Sandbox**: restrict app capabilities.
- **FileVault**: disk encryption.

## 8. Conclusion

Protection and security are fundamental OS functions that ensure only authorized users and processes can access system resources. Understanding user/kernel mode separation, access control, authentication, authorization, auditing, and security features is essential for systems programming and security analysis. The treatises that follow examine virtualization, containers, and other OS components in detail.

## 9. Exploitation Mechanics: What the Defenses Actually Defend Against

Sections 6 catalogued mitigations; this section explains the attack each one counters, because the defense only makes sense against a concrete exploitation primitive.

### 9.1 The buffer-overflow exploitation chain

The canonical attack: a stack buffer overflow overwrites the saved return address, redirecting execution. Defenses intervene at each stage:

- **NX/W^X** blocks stage "execute injected shellcode on the stack/heap" — data pages are non-executable, so the attacker must reuse existing code.
- **ASLR** blocks stage "jump to a known gadget address" — library/stack/heap bases are randomized per process, so addresses aren't predictable. Partial pointer overwrites and heap-spray techniques exist to defeat weak ASLR (low entropy on 32-bit, or bugs that leak addresses).
- **Stack canaries** (a guard value checked before return) detect the overwrite itself — the function aborts (`__stack_chk_fail`) before returning to the corrupted address. Canaries are per-process random and sit between locals and saved registers.
- **CFI (Control-Flow Integrity)** — forward-edge (valid call targets per call site) and backward-edge (valid return addresses) — defeats ROP/JOP even with leaked addresses. Intel CET provides hardware shadow-stack enforcement on newer CPUs.

![Binary entropy H(p)=−p log₂p−(1−p)log₂(1−p)](assets/entropy.png) <!-- asset:cs_main-entropy.png -->

### 9.2 SMEP/SMAP and ret2usr/ret2dir

Before SMEP/SMAP, kernel exploits used **ret2usr**: overwrite a kernel function pointer to point at user-space shellcode — the CPU happily executed user pages in ring 0. SMEP (Supervisor Mode Execution Prevention) makes the CPU fault on supervisor-mode execution of user pages. SMAP (Supervisor Mode Access Prevention) blocks the kernel from *reading/writing* user pages except through explicit `stac`/`clac`-guarded copy helpers — defeating **ret2dir**-style attacks where kernel code is tricked into dereferencing a user-controlled pointer as if it were kernel memory. Both require CR4 bits and are exposed to guests via VMCS.

### 9.3 PKU, MPK, and fine-grained protection

x86 **PKU** (Protection Keys for Userspace) adds 16 protection keys; each PTE carries a key and each key has R/W permissions in PKRU. `pkey_alloc`/`pkey_mprotect` let an application protect regions differently within one address space — used by runtimes (e.g., protecting JIT code pages, isolating crypto keys from speculative reads) and by kernels for per-thread protection domains. ARM's **MTE** (Memory Tagging Extension) goes further: pointer tags detect use-after-free and buffer overflows in hardware by checking allocation tags on every access.

### 9.4 Spectre/Meltdown class

These are microarchitectural side channels, not memory-safety bugs: speculative execution leaks data across privilege boundaries. Meltdown (rogue data cache loads) is largely fixed by KPTI (Kernel Page-Table Isolation — unmapping kernel pages while in user mode); Spectre v1/v2 required retpolines, IBPB/IBRS, and site isolation in browsers. The OS-level lesson: security boundaries must hold even under *speculative* execution, which is why modern kernels disable certain speculation features around sensitive operations.

## 10. Mandatory Access Control in Practice: SELinux and AppArmor

DAC answers "may user U access file F?"; MAC answers "may *any* subject access F given its security context?" — enforced regardless of DAC permissions, which is why root can still be confined.

**SELinux** labels every subject (process) and object (file, socket, device) with a security context (`user_u:role_r:type_t:s0`). Policy is a compiled ruleset (`.te` files → binary policy) evaluated by the kernel LSM hooks on every permission check. Denials are default: anything not explicitly allowed is denied. A typical policy rule `allow httpd_t httpd_log_t:file write;` permits only that. Confined domains like `httpd_t` can't read `/etc/shadow` even as root-owned processes. Modes: enforcing, permissive (log-only), disabled.

**AppArmor** is path-based rather than label-based: profiles attach to executables and restrict which paths they can read/write/execute (`/usr/bin/foo flags=(complain) { /etc/foo r, }`). Simpler to write, coarser granularity, default in Ubuntu. Landlock (unprivileged, stacked LSM) and Yama (ptrace scoping) round out the Linux MAC landscape.

Windows equivalents: Mandatory Integrity Control (Low/Medium/High/System integrity levels gate write/execute), plus WDAC/Device Guard code-integrity policies.

## 11. Capability-Based Security and Privilege Separation

The Unix model concentrates power in uid 0; **capabilities** decompose it into ~40 discrete rights (`CAP_SYS_ADMIN`, `CAP_NET_BIND_SERVICE`, `CAP_DAC_OVERRIDE`, `CAP_SYS_PTRACE`, ...). A process holds permitted/effective/inheritable capability sets; file capabilities (`setcap cap_net_bind_service=+ep /usr/bin/foo`) grant specific powers to specific binaries without full root. This enables **privilege separation**: daemons drop to unprivileged uids and retain only the capabilities they need — sshd's privsep model and systemd's `CapabilityBoundingSet=`/`AmbientCapabilities=` are canonical examples.

## 12. Side Channels and Kernel Information Leaks

Even without memory corruption, the kernel leaks information through timing and shared-state channels:

- **Kernel pointer leaks**: `/proc/kallsyms` historically exposed symbol addresses to unprivileged users (now restricted via `kptr_restrict`); `%pK` format specifiers hash pointers by default.
- **Prefetch/TSX side channels**: `prefetch` timing and TSX abort behavior leak ASLR bases and memory contents — mitigations include `md_clear` (verw) on AMD and IBPB on context switch.
- **Rowhammer**: DRAM disturbance errors flip bits in adjacent rows — a hardware-level write primitive that bypasses all software protections; mitigations are TRR (targeted row refresh) in modern DRAM and periodic `memtest`-style scrubbing.

## 13. Cryptographic Services in the Kernel

The OS doesn't just enforce access control — it provides the cryptographic primitives that higher layers build on:

- **Random number generation**: `/dev/urandom` (and `getrandom()` syscall) draw from `crng` — a ChaCha20-based CSPRNG seeded from hardware entropy sources (RDRAND/RDSEED, TPM, jitter). Early-boot entropy is a real concern: systems without hardware RNGs can block in `getrandom()` until the pool initializes; `crng` reseeds periodically and on demand.
- **Kernel crypto API**: `crypto_alloc_cipher`/ahash/skcipher provide AEAD (AES-GCM), hashes (SHA-256), and public-key (RSA, ECDH via asymmetric keyrings) primitives used by dm-crypt, IPsec, TLS kTLS, and module signature verification. Implementations are pluggable: AES-NI/SHA-NI hardware paths vs. portable C fallbacks selected at boot.
- **dm-crypt / LUKS**: full-disk encryption sits in the device-mapper layer — sectors are encrypted per-sector with ESSIV-derived IVs; the key never touches userspace after unlock. LUKS2 adds Argon2id key derivation and multiple keyslots.
- **Module signing**: `CONFIG_MODULE_SIG` requires modules signed with a kernel-trusted key (or the MOK — Machine Owner Key — enrolled via shim on UEFI systems); unsigned modules are rejected. This closes the trivial "insmod rootkit" path on locked-down systems.
- **Secure boot chain**: UEFI Secure Boot verifies bootloader → kernel → initramfs signatures; measured boot (TPM PCRs) extends this to runtime attestation. The kernel verifies its own integrity only insofar as the boot chain guarantees it — once running, kernel self-modification protection (like Windows' PatchGuard/DSE) is the OS vendor's choice.

## 14. Sandboxing Mechanisms Compared

Section 6.5 listed sandboxing abstractly; the mechanisms differ substantially:

| Mechanism | Scope | Strength | Overhead | Example users |
|---|---|---|---|---|
| seccomp-BPF | Syscall filter | Medium (syscall-level) | ~ns per syscall | Docker default, Chrome, systemd |
| Namespaces + cgroups | Resource/visibility isolation | Medium (shared kernel) | Low | Containers |
| AppArmor/SELinux | MAC policy | High (object-level) | Low (LSM hook) | Ubuntu, RHEL, Android |
| Landlock | Unprivileged LSM stacking | Medium | Low | Sandboxed desktop apps |
| pledge/unveil (OpenBSD) | Promise-based syscall+path promises | High | Minimal | OpenBSD base system |
| Seatbelt (macOS) | Sandbox profiles per process | High | Low | Safari, App Store apps |
| Windows AppContainer | Capability-based isolation | High | Low | UWP apps, Edge |

The trend across all modern OSes is **capability reduction by default**: browsers, container runtimes, and desktop sandboxes all start from "deny everything" and grant narrowly — the inverse of the historical "root can do anything" model.

## 15. The Reference Monitor and Security Kernel Principles

All the mechanisms above instantiate one abstract idea from the Orange Book / Saltzer–Schroeder tradition: the **reference monitor**. A security kernel must be (1) **always invoked** — every protected access passes through it, no bypass paths; (2) **tamperproof** — the monitor itself can't be modified by untrusted code; (3) **verifiable** — small enough to audit for correctness. Modern kernels satisfy (1) through the LSM hook framework (every file/socket/process operation routes through security_* hooks), (2) through privilege separation (only ring 0 can install hooks; kernel text isn't user-writable), and (3) imperfectly — the Linux kernel is ~30M lines, far beyond manual audit, which is why defense-in-depth (multiple overlapping mechanisms) substitutes for formal verification in practice.

Saltzer–Schroeder's design principles still guide OS security: least privilege (capabilities, containers), fail-safe defaults (SELinux deny-by-default, seccomp allowlists), economy of mechanism (small TCBs like seL4's ~10K-LOC verified kernel), complete mediation (LSM hooks on every access), open design (Kerckhoffs's principle — security through obscurity fails), and separation of privilege (M-of-N schemes like Shamir, dual-control for key operations).

## 16. Authentication Internals: PAM and Credential Caching

Section 4.3 named PAM; the mechanics deserve expansion. PAM splits authentication into **stacked modules** per service (`/etc/pam.d/sshd`): `auth` (verify identity), `account` (is the account allowed to log in — expiry, locking), `password` (change password), `session` (setup/teardown — mount home dirs, set up audit). Each stack is a sequence of modules (`pam_unix`, `pam_ldap`, `pam_google_authenticator`, `pam_faillock`) with control flags (`required`, `requisite`, `sufficient`, `optional`) defining how failures combine. This is why adding 2FA to SSH is a config change, not a code change — and why PAM misconfiguration (e.g., `sufficient` placed wrongly) is a classic privilege-escalation vector.

Credential caching layers on top: `sssd`/`nslcd` cache directory lookups and group membership to survive directory-server outages; `pam_sss` with `offline_credentials_expiration` controls staleness; Kerberos keytabs and `kinit` ccache provide ticket-based auth where the OS never sees the password after initial login. The security boundary is always "who can read the credential store" — hence `/etc/shadow` is mode 000/root-only, keytabs are 0600, and TPM-sealed keys exist for disk encryption passphrases.

## 17. Security Boundaries Across the System

The OS protection model doesn't end at the syscall boundary — security properties span every layer:

- **Boot chain**: firmware → bootloader → kernel → initramfs → init. Each link must verify the next (Secure Boot signatures, dm-verity for rootfs, measured boot into TPM PCRs). A compromised bootloader undermines every runtime protection, which is why UEFI capsule updates and signed shim exist.
- **Runtime attestation**: TPM 2.0 can quote PCR values to a remote verifier, proving the boot chain ran unmodified software — the basis of remote attestation for confidential computing (Intel SGX/TDX, AMD SEV-SNP create VM-level enclaves with memory encryption keyed to the CPU).
- **Inter-process boundaries**: ptrace scope (`kernel.yama.ptrace_scope`), `PR_SET_DUMPABLE` (controls core-dump credential exposure), and `hidepid` mount options on `/proc` restrict one process's visibility into another's memory maps, sockets, and environment — closing `/proc/<pid>/environ` secret-leak paths.
- **Network boundary**: iptables/nftables, eBPF socket filters, and kernel TLS offload move packet filtering into the kernel for performance; SELinux adds per-socket labeling so a compromised web server can't exfiltrate even if it can send packets.
- **Physical boundary**: IOMMU groups (DMA isolation), Thunderbolt security levels (DMA-capable peripherals gated behind user authorization), and kernel lockdown mode (`/sys/kernel/security/lockdown`) restrict what even root can do to kernel memory when Secure Boot is active.

The unifying lesson: security is a property of *boundaries*, and every boundary — CPU rings, address spaces, mount namespaces, DMA domains, boot stages — must be individually enforced because attackers specialize in crossing whichever boundary is weakest.

## 18. Case Study: Anatomy of a Modern Linux Attack Surface

Putting the pieces together, consider what an attacker faces exploiting a typical Linux desktop or server:

1. **Initial access** (userland bug in browser/renderer) lands in a sandboxed process: seccomp limits syscalls, namespaces hide other processes, AppArmor/SELinux confines file access. Escaping requires a kernel bug *and* defeating KASLR (leak a kernel pointer), KPTI/SMEP/SMAP (can't jump to user code or read user memory from kernel), CFI (can't arbitrarily redirect control flow), and kernel lockdown (can't modify kernel text even with write primitive).
2. **Persistence** requires surviving reboot: Secure Boot + signed modules block unsigned kernel code; dm-verity/initramfs signing block rootfs tampering; auditd + EDR telemetry raise detection odds.
3. **Lateral movement** hits capability separation: the compromised service's uid/capabilities/bounding set limit what it can reach; network policies and SELinux socket permissions constrain exfiltration.

Each layer is individually bypassable in principle — real-world exploits chain multiple bugs — but the *cost* compounds: an exploit that needed one bug in 2005 needs a chain of five coordinated primitives today. That cost asymmetry is the actual security win, and it's why OS vendors invest disproportionately in exploit mitigations even when individual bugs remain unpatched.

## 19. Exercises

1. **Canary bypass.** A stack overflow must overwrite a return address but the canary sits between locals and saved regs. Describe two realistic bypasses (heap overflow reaching the return path differently; leaking the canary via format string) and which mitigation still applies.
2. **SMEP/SMAP pairing.** Explain why SMEP alone is insufficient against an attacker who can make the kernel dereference a user pointer as a function table — which bit closes that hole?
3. **SELinux deny analysis.** Given an AVC denial `avc: denied { read } for pid=1234 comm="httpd" name="shadow" dev="dm-0" ino=... scontext=u:r:httpd_t:s0 tcontext=u:object_r:shadow_t:s0`, write the minimal `allow` rule and explain why granting it is still a bad idea.
4. **Capability audit.** List which capabilities a web server binding port 80, reading `/var/www`, and writing logs actually needs; compare `setcap` on the binary vs. systemd unit directives.
5. **seccomp vs LSM.** Contrast seccomp-BPF and SELinux on: granularity (syscall vs object), performance cost (per-syscall BPF eval vs hook check), and composability (stacking).
6. **KPTI cost.** Meltdown mitigation (KPTI) flushes most kernel mappings on every syscall/interrupt. Estimate the syscall-overhead impact and which workloads suffer most.

## 20. Further Reading

- Silberschatz et al., *Operating System Concepts*, protection and security chapter — access matrices and security models.
- *The Practice of System and Network Security* or NIST SP 800-53 — formal security-control catalog.
- Linux kernel documentation: `Documentation/security/` (SELinux, credentials, keys, IMA) — authoritative on LSM hooks and capabilities.
- `man 7 capabilities`, `man 5 proc` (`/proc/self/status` Cap* fields), `man 2 prctl` (PR_SET_NO_NEW_PRIVS, seccomp) — interface-level reference.
- Project Zero / kernelCTF writeups — real-world exploitation writeups demonstrating each mitigation's role.
- Anderson, *Security Engineering* — the broader discipline context.
