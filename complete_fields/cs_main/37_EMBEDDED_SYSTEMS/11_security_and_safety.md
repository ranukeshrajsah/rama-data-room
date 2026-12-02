---
id: emb-011
title: "Embedded Security and Safety-Critical Systems"
domain: "Embedded Systems"
subdomain: "Security and Safety"
abstract: "Security and safety in embedded systems: secure boot, trusted execution environments, cryptographic acceleration, functional safety standards (ISO 26262, DO-178C, IEC 61508), fault tolerance, and the design of dependable embedded systems."
keywords: ["embedded security", "secure boot", "trusted execution environment", "functional safety", "ISO 26262", "DO-178C", "IEC 61508", "fault tolerance", "watchdog", "redundancy"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "ISO 26262 Road Vehicles Functional Safety (public summaries)."
  - "RTCA DO-178C Software Considerations in Airborne Systems (public summaries)."
  - "IEC 61508 Functional Safety of Electrical/Electronic/Programmable Electronic Safety-related Systems (public summaries)."
  - "ARM TrustZone and Platform Security Architecture documentation."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-001", "emb-004", "emb-007", "emb-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/11_security_and_safety.md
document_type: document
last_reviewed: 2026-11-25
---

# Embedded Security and Safety-Critical Systems

## 1. The Security and Safety Imperative

Embedded systems increasingly operate in safety-critical and security-sensitive applications: automotive braking, aircraft flight control, medical devices, industrial control systems, and critical infrastructure. Failures in these systems can cause loss of life, environmental damage, or security breaches. This dual requirement — safety (preventing harm from failures) and security (preventing malicious exploitation) — drives specialized design practices and certification processes.

### 1.1 Safety vs Security

- **Safety**: Ensuring the system does not cause harm, even if it fails. Achieved through redundancy, fault tolerance, and formal verification.
- **Security**: Ensuring the system resists malicious attacks. Achieved through authentication, encryption, and access control.

Safety and security are related but distinct: a safe system can be insecure (e.g., a brake system that fails safely but can be hacked), and a secure system can be unsafe (e.g., a secure system that fails dangerously).

## 2. Functional Safety Standards

### 2.1 IEC 61508

IEC 61508 is the umbrella standard for functional safety of electrical/electronic/programmable electronic (E/E/PE) safety-related systems. It defines:

- **Safety Integrity Levels (SIL)**: SIL 1 (lowest) to SIL 4 (highest), based on required risk reduction.
- **Safety lifecycle**: Requirements, design, implementation, verification, validation, and operation.
- **Techniques and measures**: Recommended practices for each SIL level.

IEC 61508 is the foundation for domain-specific standards.

### 2.2 ISO 26262 (Automotive)

ISO 26262 adapts IEC 61508 for road vehicles. It defines:

- **Automotive Safety Integrity Levels (ASIL)**: QM (lowest) to ASIL D (highest).
- **Safety goals**: Derived from hazard analysis and risk assessment.
- **Safety mechanisms**: Hardware and software techniques for fault detection and mitigation.
- **Tool qualification**: Requirements for development tools.

ISO 26262 covers the entire vehicle lifecycle from concept to decommissioning.

### 2.3 DO-178C (Avionics)

DO-178C is the software standard for airborne systems. It defines:

- **Design Assurance Levels (DAL)**: A (catastrophic) to E (no safety effect).
- **Software lifecycle**: Planning, development, verification, configuration management, and quality assurance.
- **Structural coverage**: Statement, decision, modified condition/decision coverage (MC/DC) for higher DALs.

DO-178C is complemented by DO-254 for hardware and DO-330 for tool qualification.

### 2.4 IEC 62304 (Medical Devices)

IEC 62304 defines software lifecycle requirements for medical devices:

- **Software safety classes**: A (no injury), B (non-serious injury), C (death or serious injury).
- **Risk management**: Integration with ISO 14971.
- **Verification and validation**: Testing, reviews, and traceability.

### 2.5 ISO 13849 / IEC 62061 (Machinery)

Standards for safety-related parts of control systems in machinery, defining Performance Levels (PL) and Safety Integrity Levels (SIL).

## 3. Embedded Security Mechanisms

### 3.1 Secure Boot

Secure boot ensures only authenticated firmware runs:

1. **ROM bootloader**: Immutable code in mask ROM verifies the next stage.
2. **Signature verification**: Cryptographic signatures (RSA, ECDSA) verify firmware authenticity.
3. **Chain of trust**: Each boot stage verifies the next, extending to the application.
4. **Anti-rollback**: Prevents downgrade to vulnerable firmware versions.

Secure boot requires hardware support: cryptographic accelerators, secure key storage, and immutable boot code.

### 3.2 Trusted Execution Environments (TEEs)

TEEs provide isolated execution environments for sensitive code:

- **ARM TrustZone**: Splits processor into Secure and Normal worlds. Secure world runs trusted code; Normal world runs untrusted OS and applications.
- **Intel SGX**: Hardware-based enclaves for x86 processors.
- **RISC-V PMP**: Physical Memory Protection for isolation.

TEEs protect against software attacks but require careful design to avoid vulnerabilities.

### 3.3 Cryptographic Accelerators

Hardware cryptographic engines accelerate and protect cryptographic operations:

- **AES**: Symmetric encryption for data at rest and in transit.
- **SHA**: Hash functions for integrity verification.
- **RSA/ECC**: Asymmetric encryption for key exchange and signatures.
- **True Random Number Generator (TRNG)**: Hardware entropy source for key generation.

Cryptographic accelerators are essential on resource-constrained MCUs where software crypto is too slow.

### 3.4 Secure Storage

- **Secure elements**: Dedicated chips for key storage and cryptographic operations.
- **TPM (Trusted Platform Module)**: Hardware security module for key storage and attestation.
- **Secure flash**: Encrypted storage with hardware encryption engine.
- **One-time programmable (OTP) memory**: For storing keys and configuration.

### 3.5 Communication Security

- **TLS/DTLS**: Transport Layer Security for TCP/UDP connections.
- **IPsec**: Network-layer security for IP communications.
- **Wireless security**: WPA3 for Wi-Fi, BLE Secure Connections, LoRaWAN security.

## 4. Fault Tolerance and Dependability

### 4.1 Redundancy

- **Hardware redundancy**: Duplicate processors, sensors, or communication channels.
- **Software redundancy**: Diverse implementations (N-version programming) or recovery blocks.
- **Information redundancy**: Error-correcting codes, checksums, and parity.

### 4.2 Fault Detection

- **Watchdog timers**: Detect system hangs and trigger reset.
- **Self-tests**: Periodic or startup tests for memory, CPU, and peripherals.
- **Error-correcting codes (ECC)**: Detect and correct memory errors.
- **Parity and checksums**: Detect data corruption.

### 4.3 Fault Recovery

- **Graceful degradation**: Continue operating with reduced functionality.
- **Fail-operational**: Maintain critical functions despite faults.
- **Fail-safe**: Enter a safe state on fault detection.
- **Checkpoint and restart**: Save state and restart from checkpoint.

### 4.4 Formal Verification

Formal methods prove correctness properties:

- **Model checking**: Verify finite-state models against specifications.
- **Theorem proving**: Prove properties using mathematical logic.
- **Abstract interpretation**: Statically analyze code for safety properties.

Formal verification is increasingly used for safety-critical software.

## 5. Safety-Critical Design Practices

### 5.1 Requirements Engineering

- **Hazard analysis**: Identify hazards and assess risks (HAZOP, FMEA, FTA).
- **Safety requirements**: Derive safety requirements from hazard analysis.
- **Traceability**: Link requirements to design, implementation, and verification.

### 5.2 Design and Implementation

- **Modular design**: Small, well-defined modules for easier verification.
- **Defensive programming**: Check preconditions, postconditions, and invariants.
- **Coding standards**: MISRA C/C++, CERT C, or similar for safety-critical code.
- **Static analysis**: Automated detection of potential defects.

### 5.3 Verification and Validation

- **Unit testing**: Test individual modules.
- **Integration testing**: Test module interactions.
- **System testing**: Test complete system against requirements.
- **Structural coverage**: Measure code coverage (statement, branch, MC/DC).
- **Independent verification**: Separate team reviews and tests.

### 5.4 Configuration Management

- **Version control**: Track all software and hardware changes.
- **Baseline management**: Establish and maintain baselines.
- **Change control**: Formal process for approving changes.

## 6. Cybersecurity for Embedded Systems

### 6.1 Threat Modeling

Identify assets, threats, and vulnerabilities:

- **Assets**: Data, functionality, safety mechanisms.
- **Threats**: Attackers, malware, physical tampering.
- **Vulnerabilities**: Weak cryptography, buffer overflows, insecure protocols.

### 6.2 Security Controls

- **Authentication**: Verify identity of users, devices, and services.
- **Authorization**: Control access to functions and data.
- **Encryption**: Protect data confidentiality and integrity.
- **Intrusion detection**: Monitor for anomalous behavior.
- **Secure update**: Authenticated and encrypted firmware updates.

### 6.3 Security Standards

- **IEC 62443**: Industrial automation and control systems security.
- **ISO 27001**: Information security management.
- **NIST Cybersecurity Framework**: Risk management framework.
- **Common Criteria**: Security evaluation standard.

## 7. Mixed-Criticality Systems

Mixed-criticality systems integrate components with different safety and security requirements on shared hardware. Examples: automotive zonal controllers, avionics integrated modular avionics (IMA).

Challenges:
- **Resource partitioning**: Ensure high-criticality tasks are not affected by low-criticality tasks.
- **Temporal isolation**: Guarantee timing for critical tasks.
- **Spatial isolation**: Prevent memory corruption across partitions.
- **Certification**: Different components may require different certification levels.

Solutions include hypervisors, ARINC 653 partitioning, and time/space partitioning kernels.

## 8. Case Studies

### 8.1 Automotive Brake-by-Wire

- **Safety**: ASIL D, redundant brake control units, diverse software implementations.
- **Security**: Secure boot, message authentication, intrusion detection.
- **Standards**: ISO 26262, ISO/SAE 21434 (cybersecurity).

### 8.2 Aircraft Flight Control

- **Safety**: DAL A, triple-redundant flight computers, dissimilar hardware.
- **Security**: ARINC 653 partitioning, secure boot, signed updates.
- **Standards**: DO-178C, DO-254, DO-326A/ED-202A (airworthiness security).

### 8.3 Medical Infusion Pump

- **Safety**: IEC 62304 Class C, redundant dose calculation, hardware interlocks.
- **Security**: Secure boot, encrypted communications, access control.
- **Standards**: IEC 62304, ISO 14971, FDA guidance.

## 9. Future Directions

- **Post-quantum cryptography**: Prepare for quantum computer attacks.
- **AI safety**: Ensure ML-based systems are safe and secure.
- **Supply chain security**: Secure hardware and software supply chains.
- **Formal verification**: More widespread use of formal methods.
- **Continuous certification**: Runtime assurance and monitoring.

## 10. Worked Example: From Hazard to ASIL

Quantitative safety reasoning is best shown end to end. Consider a brake-by-wire function: unintended acceleration due to a spurious throttle command. A simplified FMEA might estimate a random hardware failure rate of 10 FIT (failures in time; 1 FIT = 10⁻⁹ failures/hour) per ECU and a systematic software fault probability of 10⁻³ per vehicle-lifetime for an unmitigated design. With two redundant ECUs and cross-monitoring, the residual random-failure contribution drops to ~(10⁻⁸)² order terms plus common-cause factors (typically derated by a β-factor of 1–10%), while diverse software (N-version or different teams/compilers) reduces common-mode software faults.

The target: ISO 26262 ASIL D requires <10⁻⁸ hazardous failures per hour for the safety goal "prevent unintended acceleration." Meeting it demands not just redundancy but evidence: FMEDA (fault-mode effects and diagnostics analysis) showing each failure mode is detected or tolerated, proof of freedom from interference between ASIL-D and lower-ASIL software (often via an MPU or hypervisor partition), and WCET/schedulability evidence. This example illustrates why safety cases cost more than code: the engineering deliverable is a *body of evidence*, and the dominant cost is typically verification and documentation, not implementation.

## 11. Secure Boot: A Stage-by-Stage Walkthrough

A typical Cortex-M secure-boot chain (e.g., STM32H7 with RDP level 1–2, or an A-class MPU with a ROM bootloader) proceeds:

1. **ROM bootloader (immutable)**: Mask ROM verifies a signature over the first-stage bootloader using a hash of the public key fused in eFuses/OTP. Verification covers the header — load address, image length, version counters for anti-rollback.
2. **First-stage bootloader (flash)**: Verifies the application image signature (ECDSA-P256 or RSA-2048/3072), checks anti-rollback version against a monotonic counter in tamper-resistant storage, then authenticates the external flash/XIP image if used.
3. **Application**: Runs in the Normal world (TrustZone-M) or unprivileged context; secrets (device private key) live in the Secure world or a secure element, never exposed to the application.

Timing reality: RSA-2048 signature verification costs ~50–150 ms on a Cortex-M4 without a crypto accelerator and ~5–15 ms with one; ECDSA-P256 verification is ~10× faster (~5–15 ms software, <1 ms with an ECC accelerator). On deeply embedded parts without accelerators this dominates boot time, which is why boot-time budgets are an explicit design parameter. Key storage distinguishes the tiers: OTP fuses (cheap, one-time), secure element (ATECC608, ~$0.50, best isolation), and TrustZone secure storage (intermediate). The chain-of-trust is only as strong as the immutable root — a bootloader stored in writable flash that verifies itself is circular and provides no security.

## 12. Fault Injection and Runtime Assurance

Certification evidence increasingly includes fault-injection testing: deliberately corrupting memory, clock signals, or voltage to verify that safety mechanisms (ECC on RAM, lockstep cores, watchdogs, safety monitors) detect and respond within their fault-tolerant time interval (FTTI). A representative test campaign for an ASIL-B ECU might inject thousands of stuck-at and transient faults across the flash image and measure diagnostic coverage — the fraction of injected faults detected before they violate a safety goal. This is how FMEDA's claimed diagnostic coverage is validated experimentally rather than assumed. Runtime assurance extends the idea: a safety monitor (independent checker, often a small formally verified kernel like seL4 or a separate safety MCU) continuously validates that the primary computation stays within its certified envelope, triggering a safe state on violation — the architectural pattern behind modern integrated modular avionics and zonal automotive controllers.

## 13. Exercises

1. **FTA/RBD.** Construct a reliability block diagram for a brake-by-wire system with dual ECUs, a safety monitor, and a mechanical backup. Compute the top-event probability under independent and β-factor common-cause assumptions and state which ASIL the result supports.
2. **Boot-time budget.** An ECU must boot to "ready" within 200 ms. Given RSA-3072 verify at 120 ms (software), ECDSA-P256 at 15 ms, flash decompression at 30 ms, and app init at 40 ms, choose a signature scheme and justify; compute the margin.
3. **Mixed-criticality partitioning.** A Cortex-A7 runs an ASIL-D control partition and a QM infotainment partition under a hypervisor. List three mechanisms required to prove freedom from interference (spatial, temporal) and the evidence each requires.
4. **Fault injection plan.** Design a fault-injection campaign for a medical infusion pump's dose-calculation module: specify fault models (stuck-at, bit-flip, timing), injection points, detection mechanisms, and the acceptance metric.
5. **Security vs safety conflict.** Describe a scenario where a security patch introduces a safety hazard (e.g., an OTA update changing timing behavior), and propose a process that reconciles ISO 21434 cybersecurity management with ISO 26262 safety lifecycle requirements.

## 15. Threat Modeling Embedded Systems Specifically

Embedded threat models differ from enterprise ones in ways that matter. The STRIDE categories still apply, but the asset inventory and attacker model shift:

- **Assets include the physical process**, not just data: a compromised HVAC controller is a safety event before it is an information event; a manipulated insulin pump is a weapon. Safety analysis (Section 2) and security analysis (Section 6) must be merged — ISO 21434 explicitly requires this convergence for automotive.
- **Attackers have physical access**: debug headers (SWD/JTAG) left enabled in production are the single most common embedded vulnerability class; decoupling capacitors, exposed test points, and UART consoles on shipping boards enable fault injection and firmware extraction. Production designs should disable debug, read-protect flash, and treat any accessible header as a threat surface.
- **Lifetimes exceed cryptographic horizons**: a smart meter deployed today lives 15+ years; cryptographic choices (RSA-2048, ECC-P256, SHA-256) made at design time must remain adequate for the full deployment window — which is why NIST post-quantum standardization (ML-KEM/ML-DSA finalized 2024) now informs new designs despite the larger key/signature sizes that challenge constrained devices.
- **Update channels are attack vectors**: the OTA pipeline of emb-007 is simultaneously the primary remediation mechanism and the primary attack surface — signed, staged, rollback-capable updates are the security control that makes long device lifetimes survivable.

The practical methodology: maintain a threat catalog per product line, map each threat to a security goal, derive security requirements (authentication strength, key storage class, update-signing policy), and verify them with penetration testing plus code review — recognizing that for embedded devices, "verified" means demonstrated against the actual hardware attack surface, not just the protocol specification.

## 16. Certification Economics and Process Reality

Safety certification is a business process as much as a technical one, and understanding its economics explains many design decisions. For an automotive program, ISO 26262 compliance for a single ECU can cost $500K–$5M in process, tools, and documentation — often exceeding the hardware NRE. The cost structure explains three recurring patterns:

- **Safety manuals and safety cases as deliverables**: the primary artifacts are not code but documents — hazard analyses, safety goals, technical safety concepts, verification reports. A well-structured safety case argues that residual risk is acceptably low *with evidence*, and its quality determines audit outcomes more than any single test result.
- **Tool qualification dominates toolchain choice**: compilers, static analyzers, and even requirements-management tools used at higher ASILs/DALs must themselves be qualified (DO-330, ISO 26262-8 tool confidence levels). This is why certified toolchains (IAR, Green Hills, LDRA, Polyspace) command premium prices — the license buys qualification evidence, not just software.
- **Organizational independence requirements**: higher DALs require independence between development and verification roles — the engineer who writes the code cannot be the sole verifier. This shapes team structure and explains why safety programs staff verification teams at 1:1 or higher ratios to development teams.

The practical consequence for embedded engineers: certification is not a phase at the end but a continuous constraint on every decision — coding standard, tool selection, test coverage targets, documentation granularity — and the programs that fail audits most often do so on traceability gaps (a requirement with no linked test) rather than on technical deficiencies.

## 17. Summary

Embedded security and safety are critical disciplines for systems where failures can cause harm or enable attacks. Functional safety standards (IEC 61508, ISO 26262, DO-178C, IEC 62304) define processes for ensuring safety, while security mechanisms (secure boot, TEEs, cryptography) protect against malicious exploitation. Fault tolerance techniques (redundancy, fault detection, recovery) ensure dependability, and mixed-criticality systems integrate diverse requirements on shared hardware. As embedded systems grow more complex and connected, security and safety will remain foundational concerns for responsible engineering.

## 18. ASIL and DAL Reference Table

The automotive and avionics safety standards grade risk with integer scales that drive verification rigor. The automotive ASIL scale (ISO 26262) combines severity, exposure, and controllability; the avionics DAL scale (DO-178C/ED-12) maps to failure-condition categories.

| Level | Meaning (ISO 26262 ASIL) | Typical verification burden |
|---|---|---|
| QM | Quality management only — no safety requirements | Standard development process |
| A | Low | Requirements + structural coverage |
| B | Medium | + statement coverage |
| C | High | + branch/MC/DC coverage on ASIL-C/D items |
| D | Highest | Full MC/DC, independence between dev and verification, tool qualification |

| DAL (DO-178C) | Failure condition | Development assurance |
|---|---|---|
| A | Catastrophic | Most rigorous: MC/DC, independent V&V, formal reviews |
| B | Hazardous | High rigor, extensive testing |
| C | Major | Moderate rigor |
| D | Minor | Basic development process |
| E | No effect | Minimal |

The mapping principle is identical in both worlds: higher integrity levels demand more independent verification, higher structural coverage targets, qualified tools, and documented traceability — the process burden grows super-linearly with the level, which is why safety architects fight to de-rate requirements (e.g., argue a function is ASIL B not D) as hard as they fight hardware cost.

## 19. Threat-Model Walkthrough: Connected Brake-by-Wire ECU

A worked threat model illustrates how security and safety intersect. Consider an automotive brake ECU with a CAN-FD interface to the chassis network:

1. **Assets**: brake-torque command authority, diagnostic session state, cryptographic key material, firmware image integrity.
2. **Adversaries**: remote attacker via infotainment-to-CAN gateway, local attacker with OBD-II access, compromised supplier toolchain.
3. **Attacks**: message injection (spoofed torque commands), replay of legitimate messages, diagnostic-session abuse to flash malicious firmware, bus-off/DoS to silence safety messages.
4. **Mitigations mapped to mechanisms**: message authentication (SecOC / AUTOSAR SecOC provides per-message freshness via rolling counters and CMAC), secure boot chain (HSM-rooted verification of boot stages), diagnostic authentication (seed-key or certificate-based UDS 0x27), and bus-level redundancy/diversity.
5. **Safety interplay**: the security monitor itself becomes a safety element — if authentication fails closed (reject all messages), a false-positive flood becomes an availability attack on braking; the design must specify fail-operational vs. fail-safe behavior, which is exactly the kind of requirement that lands in the safety case.

This walkthrough shows why security analysis cannot be bolted on after safety analysis: the same ECU needs both a threat model and an FMEA/FMEDA, and the mitigations interact — a watchdog reset triggered by an intrusion detection system is simultaneously a safety mechanism and a potential DoS amplifier.

## 20. Exercises

1. An item has severity S=3, exposure E=4, controllability C=2 under ISO 26262's tables. Determine its ASIL and the minimum structural coverage required for its software unit.
2. Explain why MC/DC coverage is required for ASIL-D software but not ASIL-B, and describe a masking fault example that branch coverage would miss but MC/DC catches.
3. In the brake-ECU threat model, a SecOC counter desynchronizes after a bus-off event. Propose a resynchronization strategy that preserves replay protection without opening a replay window.
4. A watchdog must distinguish "hung task" from "slow but correct task." Compare task-increment watchdogs, hardware windowed watchdogs, and heartbeat monitoring on detection latency and false-trip rate.

## 21. Further Reading

- ISO 26262-6 — software-level requirements, including coverage metrics and verification methods per ASIL.
- RTCA DO-178C + DO-330 — software and tool qualification objectives for airborne systems.
- AUTOSAR specifications on SecOC and E2E protection — practical message-authentication profiles.
- Leveson, N. (2011). *Engineering a Safer World* — STAMP/STPA hazard analysis, complementary to FMEA.
