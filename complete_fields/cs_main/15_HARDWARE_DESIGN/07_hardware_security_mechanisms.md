---
id: "15-07"
title: "Hardware Security Mechanisms: TPM, Secure Boot, TrustZone, and PUFs"
domain: "Hardware Design"
subdomain: "Hardware Security"
abstract: "A detailed treatment of hardware security mechanisms: Trusted Platform Module (TPM), secure boot, ARM TrustZone, Intel SGX/TDX, AMD SEV, Physical Unclonable Functions (PUFs), and hardware root of trust. Covers how hardware establishes trust for secure systems."
keywords: ["TPM", "secure boot", "TrustZone", "SGX", "TDX", "SEV", "PUF", "hardware security", "root of trust"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.7"
sources:
  - "TCG TPM 2.0 Library Specification"
  - "ARM TrustZone documentation"
  - "Intel SGX/TDX documentation"
  - "AMD SEV documentation"
evidence_class: "officially_specified"
related: ["13-16", "34"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/15_HARDWARE_DESIGN/07_hardware_security_mechanisms.md
document_type: document
last_reviewed: 2026-11-25
---

# Hardware Security Mechanisms





## 1. Hardware Root of Trust

A **hardware root of trust** is a hardware component that provides a
foundation for secure operation:

- **Immutable**: can't be modified by software.
- **Isolated**: separate from main system.
- **Trusted**: assumed secure.

Examples: TPM, secure enclaves, TrustZone, PUFs.

## 2. Trusted Platform Module (TPM)

**TPM (Trusted Platform Module)** is a dedicated security chip:

- **Crypto processor**: RSA, ECC, SHA.
- **Secure storage**: keys, certificates.
- **Attestation**: prove system state.
- **Measured boot**: log boot process.

TPM versions:

- **TPM 1.2**: legacy, criticized for security issues.
- **TPM 2.0**: modern, flexible, widely deployed.

TPM functions:

- **Platform Integrity**: measure boot components.
- **Key storage**: non-exportable keys.
- **Remote attestation**: prove to remote party.
- **Sealed storage**: encrypt data tied to TPM state.

## 3. Secure Boot

**Secure boot** ensures only trusted software boots:

- **Chain of trust**: ROM → bootloader → OS → applications.
- **Signature verification**: each stage verifies next.
- **Rollback protection**: prevent downgrade attacks.

Implementations:

- **UEFI Secure Boot**: PC standard.
- **ARM Trusted Firmware**: ARM secure boot.
- **Google Verified Boot**: Android.
- **Apple Secure Boot**: iOS/macOS.

## 4. ARM TrustZone

**TrustZone** creates a secure world alongside normal world:

- **Secure world**: isolated execution environment.
- **Normal world**: regular OS/applications.
- **Monitor mode**: secure monitor mediates transitions.
- **Trusted Execution Environment (TEE)**: OP-TEE, Trustonic Kinibi.

TrustZone enables:

- **DRM**: protect content.
- **Mobile payments**: secure transactions.
- **Biometrics**: secure fingerprint/face data.
- **Enterprise security**: containerized secure apps.

## 5. Intel SGX and TDX

**Intel SGX (Software Guard Extensions)**: enclaves for secure computation.

- **Enclaves**: encrypted, isolated memory regions.
- **Remote attestation**: prove enclave integrity.
- **Use cases**: secure ML, confidential computing.

**Intel TDX (Trust Domain Extensions)**: VM-based secure execution.

- **Trust domains**: encrypted VMs.
- **Separation**: from hypervisor.
- **Use cases**: confidential VMs in cloud.

## 6. AMD SEV

**AMD SEV (Secure Encrypted Virtualization)**: encrypted VMs.

- **SEV**: encrypts VM memory.
- **SEV-ES**: encrypts CPU register state.
- **SEV-SNP**: adds integrity protection.

Used for confidential computing in cloud.

## 7. Physical Unclonable Functions (PUFs)

**PUFs** exploit manufacturing variations for unique device identity:

- **SRAM PUF**: power-up state of SRAM cells.
- **RO PUF**: ring oscillator frequency variations.
- **Coating PUF**: physical coating variations.

PUFs provide:

- **Device authentication**: unique ID.
- **Key generation**: derive keys from PUF response.
- **Anti-counterfeiting**: verify genuine devices.

Challenges: reliability, aging, environmental sensitivity.

## 8. Other Hardware Security

- **ARM Pointer Authentication (PAC)**: sign pointers to prevent corruption.
- **ARM Memory Tagging Extension (MTE)**: detect memory errors.
- **Intel CET**: control-flow enforcement.
- **AMD SEV-SNP**: secure VMs with integrity.
- **RISC-V**: cryptography extensions, physical memory protection.

## 9. Threats and Attacks

- **Side channels**: power, timing, EM, acoustic.
- **Fault injection**: voltage, clock, laser.
- **Hardware Trojans**: malicious modifications.
- **Counterfeiting**: fake chips.
- **Supply chain**: compromised components.

Hardware security mechanisms mitigate but don't eliminate these threats.

## 11. Worked Example: Spectre Attack Flow

Spectre exploits speculative execution to leak secrets via cache timing:

```
1. Mistrain branch predictor: train it to predict "in bounds"
2. Speculative execution: bypass bounds check, access secret[i]
   - Secret[i] is mapped to cache line based on secret value
   - Even though instruction is later squashed, cache line stays
3. Measure cache access time: probe all possible cache lines
   - Fast access = cache hit = guessed secret value correct
   - Repeat for each bit/byte of secret
```

**Code sketch (conceptual):**

```c
// array[256] is secret-dependent data
// attacker trains predictor with in-bounds indices
for (i = 0; i < 100; i++)
    victim_fn(in_bounds_index);  // train predictor

// now trigger with out-of-bounds index
victim_fn(secret_byte);  // speculatively accesses array[secret_byte]

// measure which cache line was loaded
for (i = 0; i < 256; i++) {
    t = rdtsc();
    probe[i];  // access cache line i
    dt = rdtsc() - t;
    if (dt < threshold) secret = i;  // cache hit reveals secret
}
```

## 12. Meltdown: Kernel Memory Leak

Meltdown exploits out-of-order execution to read kernel memory from
user space:

```
1. User process attempts to read kernel address (will fault)
2. CPU speculatively executes the load before fault is raised
3. Loaded value influences cache state (transient)
4. Even though fault is raised, cache side channel leaks the value
```

**Fix:** Kernel Page Table Isolation (KPTI) — separate user/kernel
page tables, kernel pages unmapped in user mode. Performance cost:
~5–30% on syscall-heavy workloads (context switch flushes TLB).

## 13. Hardware Security Features

| Feature | Purpose | Implementation |
|---|---|---|
| TPM (Trusted Platform Module) | Secure key storage, attestation | Discrete or firmware TPM |
| Secure Boot | Verify boot chain signatures | UEFI/BIOS + hardware root of trust |
| Intel SGX/TDX | Enclave isolation, confidential computing | Hardware-enforced memory encryption |
| ARM TrustZone | Secure world vs. normal world | Hardware partition, secure monitor |
| ARM CCA | Confidential computing for VMs | Realm management, memory encryption |
| Memory encryption | Protect data at rest/in transit | AES engine in memory controller |
| Pointer authentication | Prevent return-oriented programming | ARM PAC, Intel CET |
| Shadow stacks | Detect stack corruption | Hardware shadow of call stack |

## 14. Side-Channel Attacks Beyond Spectre

- **Timing attacks:** measure execution time to infer secrets (RSA,
  AES key recovery).
- **Power analysis:** measure power consumption — DPA (differential
  power analysis) recovers keys from smartcards.
- **Electromagnetic:** EM emissions leak information — near-field
  probes recover crypto keys.
- **Acoustic:** coil whine correlates with computation — infer
  operations from sound.
- **Rowhammer:** DRAM bit flips from repeated row access — escalate
  to privilege escalation or data corruption.

## 15. Exercises

1. Spectre requires mistraining the branch predictor. What hardware
   features limit this? (IBRS, STIBP, eIBRS)
2. KPTI costs ~5-30% performance on syscalls. Why does it cost so much?
   What workloads are most affected?
3. Compare Intel SGX vs. ARM TrustZone vs. RISC-V Keystone: which is
   more secure? Which is more practical?
4. Rowhammer flips DRAM bits. What mitigations exist? (TRR, ECC,
   higher refresh rate)

## 16. Confidential Computing

**Intel SGX/TDX:**
- SGX: enclave-based isolation — application partitions protected.
- TDX: VM-level isolation — entire VMs confidential.
- Memory encryption: AES-128/256 in memory controller.

**ARM CCA (Confidential Compute Architecture):
- Realm: isolated VM environment.
- Realm Management Monitor (RMM): manages realm lifecycle.
- Memory encryption: similar to SGX.

**AMD SEV/SEV-ES/SEV-SNP:**
- SEV: memory encryption for VMs.
- SEV-ES: encrypted register state.
- SEV-SNP: secure nested paging, integrity protection.

## 17. Hardware Root of Trust

**TPM (Trusted Platform Module):**
- Secure key storage (RSA, ECC).
- Platform attestation — prove system integrity.
- Measured boot — verify boot chain.

**eFuse:**
- One-time programmable fuses — store device keys, calibration data.
- Used for secure boot, device provisioning.

**PUF (Physical Unclonable Function):**
- Exploits manufacturing variations for device-unique keys.
- No stored secret — key derived from physical characteristics.

## 18. Exercises (continued)

5. Compare SGX vs. TDX vs. CCA: which is more practical for cloud
   confidential computing?
6. TPM vs. PUF: which is more secure? Which is more practical?
7. Spectre mitigations: which are most effective? What's the
   performance cost?
8. Design a secure boot chain: BIOS → bootloader → kernel → application.
   Where do you verify signatures?

## 21. Confidential Computing

**Intel SGX/TDX:**
- SGX: enclave-based isolation — application partitions protected.
- TDX: VM-level isolation — entire VMs confidential.
- Memory encryption: AES-128/256 in memory controller.

**ARM CCA (Confidential Compute Architecture):**
- Realm: isolated VM environment.
- Realm Management Monitor (RMM): manages realm lifecycle.
- Memory encryption: similar to SGX.

**AMD SEV/SEV-ES/SEV-SNP:**
- SEV: memory encryption for VMs.
- SEV-ES: encrypted register state.
- SEV-SNP: secure nested paging, integrity protection.

## 22. Hardware Root of Trust

**TPM (Trusted Platform Module):**
- Secure key storage (RSA, ECC).
- Platform attestation — prove system integrity.
- Measured boot — verify boot chain.

**eFuse:**
- One-time programmable fuses — store device keys, calibration data.
- Used for secure boot, device provisioning.

**PUF (Physical Unclonable Function):**
- Exploits manufacturing variations for device-unique keys.
- No stored secret — key derived from physical characteristics.

## 23. Exercises (continued)

17. Compare SGX vs. TDX vs. CCA: which is more practical for cloud
    confidential computing?
18. TPM vs. PUF: which is more secure? Which is more practical?
19. Spectre mitigations: which are most effective? What's the
    performance cost?
20. Design a secure boot chain: BIOS → bootloader → kernel → application.
    Where do you verify signatures?

## 24. Side-Channel Attacks Beyond Spectre

- **Timing attacks:** measure execution time to infer secrets (RSA,
  AES key recovery).
- **Power analysis:** measure power consumption — DPA (differential
  power analysis) recovers keys from smartcards.
- **Electromagnetic:** EM emissions leak information — near-field
  probes recover crypto keys.
- **Acoustic:** coil whine correlates with computation — infer
  operations from sound.
- **Rowhammer:** DRAM bit flips from repeated row access — escalate
  to privilege escalation or data corruption.

## 25. Spectre Attack Flow

Spectre exploits speculative execution to leak secrets via cache timing:

```
1. Mistrain branch predictor: train it to predict "in bounds"
2. Speculative execution: bypass bounds check, access secret[i]
   - Secret[i] is mapped to cache line based on secret value
   - Even though instruction is later squashed, cache line stays
3. Measure cache access time: probe all possible cache lines
   - Fast access = cache hit = guessed secret value correct
   - Repeat for each bit/byte of secret
```

## 26. Exercises (continued)

21. Spectre requires mistraining the branch predictor. What hardware
    features limit this? (IBRS, STIBP, eIBRS)
22. KPTI costs ~5-30% performance on syscalls. Why does it cost so much?
    What workloads are most affected?
23. Compare Intel SGX vs. ARM TrustZone vs. RISC-V Keystone: which is
    more secure? Which is more practical?
24. Rowhammer flips DRAM bits. What mitigations exist? (TRR, ECC,
    higher refresh rate)

## 27. Meltdown: Kernel Memory Leak

Meltdown exploits out-of-order execution to read kernel memory from
user space:

```
1. User process attempts to read kernel address (will fault)
2. CPU speculatively executes the load before fault is raised
3. Loaded value influences cache state (transient)
4. Even though fault is raised, cache side channel leaks the value
```

**Fix:** Kernel Page Table Isolation (KPTI) — separate user/kernel
page tables, kernel pages unmapped in user mode. Performance cost:
~5–30% on syscall-heavy workloads (context switch flushes TLB).

## 28. Hardware Security Features

| Feature | Purpose | Implementation |
|---|---|---|
| TPM (Trusted Platform Module) | Secure key storage, attestation | Discrete or firmware TPM |
| Secure Boot | Verify boot chain signatures | UEFI/BIOS + hardware root of trust |
| Intel SGX/TDX | Enclave isolation, confidential computing | Hardware-enforced memory encryption |
| ARM TrustZone | Secure world vs. normal world | Hardware partition, secure monitor |
| ARM CCA | Confidential computing for VMs | Realm management, memory encryption |
| Memory encryption | Protect data at rest/in transit | AES engine in memory controller |
| Pointer authentication | Prevent return-oriented programming | ARM PAC, Intel CET |
| Shadow stacks | Detect stack corruption | Hardware shadow of call stack |

## 29. Exercises (continued)

25. Spectre requires mistraining the branch predictor. What hardware
    features limit this? (IBRS, STIBP, eIBRS)
26. KPTI costs ~5-30% performance on syscalls. Why does it cost so much?
    What workloads are most affected?
27. Compare Intel SGX vs. ARM TrustZone vs. RISC-V Keystone: which is
    more secure? Which is more practical?
28. Rowhammer flips DRAM bits. What mitigations exist? (TRR, ECC,
    higher refresh rate)

## 10. Summary

- Hardware root of trust: immutable, isolated, trusted component.
- TPM: crypto processor, secure storage, attestation, measured boot.
- Secure boot: chain of trust, signature verification.
- TrustZone: secure world, TEE, mobile security.
- Intel SGX/TDX: enclaves, trust domains, confidential computing.
- AMD SEV: encrypted VMs.
- PUFs: unique device identity from manufacturing variations.
- Other: PAC, MTE, CET, RISC-V crypto.
- Threats: side channels, fault injection, Trojans, counterfeiting.

## 30. TPM 2.0: Attestation and Sealed Storage, Pseudocode

A TPM 2.0 device exposes a command interface (usually memory-mapped over
LPC/SPI or SPI). The key concepts map to concrete commands:

```
PCR_Extend(pcr_index, digest):
    # PCRs (Platform Configuration Registers) are 24 hash-chained
    # 32-byte slots that can only be extended, never written.
    new = Hash(old_pcr_value || digest)
    write pcr_index = new          # irreversible: can't "un-extend"

Quote(attestation_key_handle, pcr_mask):
    # Returns PCR values signed by an AIK (Attestation Identity Key),
    # proving "these PCRs hold these values on THIS genuine TPM."
    return Sign(AIK_priv, nonce || pcr_values || clock_info)

Seal(data, pcr_policy):
    # Encrypt data such that it can only be unsealed if the named PCRs
    # still match — i.e., only on the same boot state.
    blob = AES-GCM(data, key = KDF(TPM_secret, pcr_policy))
```

**Measured boot flow:** firmware measures each boot stage (firmware →
bootloader → OS kernel) and extends PCRs 0–7 in order. A remote verifier
requests a Quote with a fresh nonce; it checks the signature against an
EK certificate chain (proving genuine TPM) and recomputes the expected
PCR values from known-good binaries. Any tampered stage changes the PCR
chain and the Quote fails — this is remote attestation in production
(e.g., Azure MAA, TPM-based device health in Windows).

**Limitations worth knowing:** a TPM proves boot *state*, not ongoing
runtime integrity (that's what enclaves add); TPMs can be disabled in
BIOS, emulated in software (fTPM — fine for most threats, weaker against
physical attackers), and the EK privacy CA infrastructure has had
operational hiccups historically.

## 31. Secure Boot Chain: Verification Sequence

```
Reset vector (mask ROM, immutable)
   │ verifies signature of stage-1 bootloader (key hash fused in ROM)
   ▼
Stage-1 bootloader (e.g., UEFI PEI/early DXE or coreboot)
   │ verifies stage-2 / UEFI firmware volume
   ▼
UEFI / bootloader (GRUB/systemd-boot/shim)
   │ verifies OS bootloader/kernel via shim + db keys
   ▼
OS kernel → measures itself into TPM PCRs → loads signed modules/drivers
```

Key properties:

- **Root of trust in ROM:** the first verification key hash is burned in
  silicon at manufacture — software cannot change it.
- **Rollback index:** a monotonic counter (TPM or eFuse) prevents
  downgrade to known-vulnerable firmware versions.
- **Failure handling:** verification failure halts boot or drops to a
  recovery mode — it must *never* fall back to unsigned code silently.
- **Update path:** firmware updates are themselves signed; the vendor
  key rotates via a signed certificate chain, so key compromise requires
  revoking the old key at the ROM level (or accepting residual risk).

## 32. TrustZone World Switch Mechanics

When a core runs TrustZone, the `SCR`/`EL` state determines whether the
current context is secure or non-secure. The transition is governed by
the secure monitor (running at Monitor mode / EL3 on ARMv8):

```
Normal world → secure world:
  1. Non-secure code executes SMC (secure monitor call) or an
     interrupt configured to target secure world.
  2. CPU traps to EL3 monitor; monitor saves non-secure context
     (banked registers, PSTATE).
  3. Monitor switches to secure world, restores secure context, jumps
     to secure OS entry point (e.g., OP-TEE).

Secure world → normal world: symmetric path via SMC return or
  configured exception return.
```

Everything is partitioned by the memory system: TZASC/TZMA address-space
controllers tag memory regions as secure or non-secure; non-secure
accesses to secure regions fault. Peripherals get secure/non-secure
aliases. The TEE OS (OP-TEE is the common open-source one) hosts trusted
applications as isolated processes inside the secure world — the normal
world sees only a small API surface.

## 33. PUF Enrollment and Reconstruction

An SRAM PUF works because each SRAM cell powers up in a slightly
preferred state determined by manufacturing variation. Enrollment:

```
1. Power-cycle the device N times (e.g., 100).
2. For each cell i, record the power-up value; cells that are stable
   across all cycles form the "reliable" PUF response.
3. Store helper data (e.g., for code-offset or fuzzy extractor) —
   never store the raw response as the key.
4. To reconstruct the key: power up again, read cells, apply the
   fuzzy extractor with stored helper data → recover identical key.
```

Reliability math: if per-cell stability is 99%, a 256-bit raw response
has only ~8% chance of reproducing exactly — hence error correction or
fuzzy extractors (code-offset construction: store `response XOR codeword`
plus syndrome bits) are mandatory. Ring-oscillator PUFs trade density
for better stability; coating PUFs use physical unclonability of sprayed
patterns. No PUF is perfect: aging, voltage, and temperature all shift
responses, which is why PUFs are usually used to *wrap* a stored key
rather than as the key itself.

## 34. Threat Model Summary

| Threat | Mechanism | Mitigation |
|---|---|---|
| Malicious software | OS/kernel compromise | TEE/enclave isolation, secure boot |
| Physical attack | Probing, glitching, decapping | PUFs, tamper detection, HSMs |
| Side channels | Timing, power, EM, cache | Constant-time crypto, masking, KPTI |
| Speculative leaks | Spectre/Meltdown class | eIBRS, STIBP, KPTI, MDS mitigations |
| Counterfeit silicon | Recycled/fake chips | PUF attestation, optical inspection |
| Supply chain | Trojan insertion | DFT, layout-vs-schematic checks, split manufacturing |
| Fault injection | Voltage/clock/laser glitch | Sensors, redundancy, hardened crypto |

## 35. Further Exercises

33. Trace the PCR extension chain: firmware hashes 0xAA, bootloader
    hashes 0xBB, kernel hashes 0xCC. Write the three PCR-0 values after
    each stage (assume SHA-256, show the chaining formula).
34. In TrustZone, why can't non-secure code simply read the secure
    world's memory if it knows the physical address? What hardware
    blocks it?
35. An SRAM PUF has 99.5% per-bit stability. For a 128-bit response,
    what fraction reproduces exactly? How many helper bits (ECC) would
    you need to guarantee 99.999% reconstruction?
36. Compare SGX enclave attestation vs. TPM Quote: what does each
    prove, and to whom?
