---
id: qc-009
title: "Quantum Cryptography and Quantum Communication"
domain: "Quantum Computing"
subdomain: "Quantum Information Applications"
abstract: "Quantum cryptography and quantum communication: quantum key distribution protocols (BB84, E91), quantum teleportation, quantum repeaters, and the security guarantees provided by quantum mechanics."
keywords: ["quantum cryptography", "quantum key distribution", "BB84", "E91", "quantum teleportation", "quantum repeater", "quantum communication", "no-cloning theorem"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Bennett & Brassard (1984). 'Quantum cryptography: Public key distribution and coin tossing'. ICSSP."
  - "Ekert (1991). 'Quantum cryptography based on Bell's theorem'. PRL."
  - "Nielsen & Chuang (2010). 'Quantum Computation and Quantum Information'."
  - "Gisin et al. (2002). 'Quantum cryptography'. Reviews of Modern Physics."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["qc-001", "qc-002", "qc-004"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/38_QUANTUM_COMPUTING/09_quantum_cryptography_and_communication.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantum Cryptography and Quantum Communication









## 1. Quantum Cryptography

Quantum cryptography uses quantum mechanics for secure communication. Unlike classical cryptography, which relies on computational hardness assumptions, quantum cryptography provides information-theoretic security based on physical laws.

### 1.1 Security Guarantees

- **No-cloning theorem**: Prevents copying unknown quantum states.
- **Measurement disturbance**: Any attempt to intercept quantum states disturbs them.
- **Information-theoretic security**: Security does not depend on computational assumptions.

## 2. Quantum Key Distribution (QKD)

### 2.1 BB84 Protocol

BB84 is the first and most widely deployed QKD protocol:

1. **Preparation**: Alice sends qubits in random states from two bases:
   - Rectilinear basis: |0⟩, |1⟩
   - Diagonal basis: |+⟩, |−⟩
2. **Transmission**: Alice sends qubits to Bob over quantum channel.
3. **Measurement**: Bob measures in randomly chosen basis.
4. **Basis reconciliation**: Alice and Bob publicly compare bases, discard mismatched measurements.
5. **Error checking**: Compare subset of bits to detect eavesdropping.
6. **Privacy amplification**: Apply classical error correction and privacy amplification to extract secret key.

### 2.2 E91 Protocol

E91 uses entanglement and Bell inequalities:

1. **Entanglement distribution**: Source distributes entangled pairs to Alice and Bob.
2. **Measurement**: Alice and Bob measure in randomly chosen bases.
3. **Bell test**: Check Bell inequality violation to detect eavesdropping.
4. **Key extraction**: Use correlated measurement outcomes as key.

### 2.3 Security Analysis

QKD security is based on:

- **Information-theoretic**: Eve cannot gain information without disturbing states.
- **Composable**: Security holds even with other protocols.
- **Device-independent**: Some protocols secure even with untrusted devices.

### 2.4 Practical Implementations

- **Fiber optics**: Most common, range ~100 km.
- **Free space**: Satellite-based QKD for global coverage.
- **Trusted nodes**: Classical repeaters for longer distances (not truly quantum-secure).

## 3. Quantum Teleportation

### 3.1 Protocol

Quantum teleportation transmits an unknown quantum state using entanglement and classical communication:

1. **Shared entanglement**: Alice and Bob share Bell pair |Φ⁺⟩.
2. **Bell measurement**: Alice measures her qubit and the state to be teleported in Bell basis.
3. **Classical communication**: Alice sends 2 classical bits to Bob.
4. **Correction**: Bob applies correction based on classical bits.

### 3.2 Requirements

- **Shared entanglement**: Bell pair between sender and receiver.
- **Classical communication**: 2 bits per qubit.
- **Local operations**: Bell measurement and corrections.

### 3.3 Applications

- **Quantum repeaters**: Extend quantum communication range.
- **Distributed quantum computing**: Connect quantum processors.
- **Quantum networks**: Build quantum internet.

## 4. Quantum Repeaters

### 4.1 Challenge

Quantum signals attenuate exponentially with distance, limiting QKD range.

### 4.2 Repeater Architecture

Quantum repeaters use entanglement swapping and purification:

1. **Entanglement generation**: Create entangled pairs between adjacent nodes.
2. **Entanglement purification**: Improve entanglement quality.
3. **Entanglement swapping**: Extend entanglement over longer distances.
4. **Quantum memory**: Store entanglement for synchronization.

![LRU cache simulation: hit rate 0.3%](assets/cache_sim.png) <!-- asset:cs_main-cache_sim.png -->

### 4.3 Technologies

- **Atomic ensembles**: Cold atoms for quantum memory.
- **Trapped ions**: Long coherence times.
- **NV centers**: Room-temperature quantum memory.
- **Photonic**: Linear optical quantum computing.

## 5. Quantum Communication Networks

### 5.1 Quantum Internet

The quantum internet aims to connect quantum devices globally:

- **Quantum key distribution**: Secure communication.
- **Distributed quantum computing**: Connect quantum processors.
- **Quantum sensing**: Distributed quantum sensors.
- **Quantum cloud**: Access to quantum computers.

### 5.2 Network Architecture

- **Quantum links**: Direct quantum communication between nodes.
- **Quantum repeaters**: Extend range.
- **Quantum routers**: Route quantum information.
- **Quantum switches**: Connect quantum networks.

### 5.3 Current Deployments

- **China**: Micius satellite, Beijing-Shanghai fiber link.
- **Europe**: EuroQCI initiative.
- **US**: Chicago quantum network, DOE quantum internet blueprint.

## 6. Quantum-Safe Cryptography

### 6.1 Transition to Post-Quantum

Quantum computers threaten RSA, ECC, and other public-key cryptography. Quantum-safe cryptography provides alternatives:

- **Lattice-based**: Learning with Errors (LWE).
- **Hash-based**: Lamport signatures.
- **Code-based**: McEliece.
- **Isogeny-based**: Supersingular isogeny Diffie-Hellman.

### 6.2 Hybrid Approaches

Use both classical and quantum-safe cryptography during transition period.

## 7. Security Considerations

### 7.1 Side-Channel Attacks

- **Timing attacks**: Measure response times.
- **Power analysis**: Measure power consumption.
- **Trojan horses**: Malicious devices in QKD systems.

### 7.2 Implementation Attacks

- **Detector blinding**: Manipulate single-photon detectors.
- **Photon number splitting**: Exploit multi-photon pulses.
- **Trojan horse attacks**: Inject light into QKD systems.

### 7.3 Countermeasures

- **Device-independent QKD**: Secure even with untrusted devices.
- **Measurement-device-independent QKD**: Secure against detector attacks.
- **Source-independent QKD**: Secure against source imperfections.

## 8. Summary

Quantum cryptography provides information-theoretic security based on quantum mechanics, with QKD protocols like BB84 and E91 enabling secure key exchange. Quantum teleportation enables transmission of quantum states using entanglement, while quantum repeaters extend communication range. Quantum communication networks aim to build a quantum internet for secure communication, distributed computing, and sensing. The transition to post-quantum cryptography is essential as quantum computers threaten classical public-key cryptography. Understanding quantum cryptography is crucial for the future of secure communication in the quantum era.

## 9. Formal Security Framework

### 9.1 The Quantum Channel Model

A rigorous treatment of QKD models Alice and Bob as honest parties connected by two channels:

- A **quantum channel** carrying qubits (or photonic pulses), which Eve may attack arbitrarily — including coherent attacks across all transmitted signals.
- A **classical authenticated channel** for sifting, error estimation, and key reconciliation. Authentication is classical and can be provided by pre-shared secret keys or a public-key infrastructure that Eve cannot break.

Eve holds a purification of everything she interacts with. The security question becomes: how much classical information about the final key can Eve extract, given her quantum side information? Modern security proofs bound this via the **trace distance** between Eve's actual state and her state conditioned on the ideal scenario (a perfectly uniform key independent of Eve). A protocol is **ε-secure** if this distance is at most ε; **composable security** requires that the key remain secure when used inside any larger cryptographic protocol, which is why ε is typically required to be astronomically small (e.g., 10⁻⁹ or smaller) even though it is never literally zero.

### 9.2 The Holevo Bound

The Holevo bound is the central tool bounding Eve's accessible information. For an ensemble of states {pᵢ, ρᵢ} that Eve might hold, her classical mutual information with the encoded variable is bounded by

    χ({pᵢ, ρᵢ}) = S(Σᵢ pᵢ ρᵢ) − Σᵢ pᵢ S(ρᵢ),

where S(ρ) = −Tr(ρ log₂ ρ) is the von Neumann entropy. The first term is the entropy of the average state; the second is the average entropy of the individual states. For a pure-state ensemble every S(ρᵢ) = 0, so χ reduces to the entropy of the mixture. In BB84, Eve's best individual attack is an intercept–resend measurement in one of the two bases, which yields on average at most one bit of mutual information per sifted bit while necessarily introducing a 25% quantum bit error rate (QBER) on the sifted key — she guesses the basis correctly half the time and, when she does, learns the bit perfectly; when she guesses wrong she disturbs the state and injects errors.

### 9.3 Asymptotic Key Rate

For prepare-and-measure protocols like BB84, the Devetak–Winter bound gives the asymptotic secret-key rate per transmitted qubit as

    r ≥ q · [1 − h(e) − χ_Eve],

where q ≈ 1/2 accounts for basis sifting, h(e) = −e log₂ e − (1−e) log₂(1−e) is the binary Shannon entropy accounting for information leaked during error correction, and χ_Eve is Eve's Holevo information. For BB84 with one-way classical post-processing, the protocol tolerates a QBER up to about **11%**; with two-way post-processing the threshold rises to roughly **20%**, though two-way protocols are slower and consume more of the raw key.

### 9.4 Worked Example: Simulating BB84

The following pseudocode captures the full protocol including sifting and error estimation:

```text
Alice: choose bit b ∈ {0,1} and basis a ∈ {Z,X} uniformly at random
       prepare state |ψ⟩ in basis a encoding bit b; send to Bob
Bob:   choose basis a′ ∈ {Z,X} uniformly at random
       measure in basis a′; record outcome bit b′
       
After transmission (public channel, authenticated):
  1. Alice and Bob reveal all bases a, a′ but not bits.
  2. Discard rounds where a ≠ a′.  (≈50% of rounds survive)
  3. Randomly select a subset of sifted bits; reveal and compare.
     QBER ê = mismatches / compared.  Abort if ê exceeds threshold.
  4. Error correction on remaining bits → Bob recovers Alice's string.
  5. Privacy amplification: both apply universal hash function
     chosen from a public seed → final key of length
     n·[1 − 2h(ê) − safety_margin].
```

The factor of two inside the privacy-amplification length reflects both error correction leakage and Eve's quantum information. In the asymptotic limit the key rate approaches the Devetak–Winter bound; finite-key analyses add statistical fluctuation terms that matter for short keys.

### 9.5 No-Cloning and the Intercept–Resend Bound

The no-cloning theorem — that there is no unitary U with U|ψ⟩|0⟩ = |ψ⟩|ψ⟩ for all |ψ⟩ — is what makes intercept–resend attacks noisy. Its proof is a two-line argument: if cloning were possible, apply U to |ψ⟩ = α|0⟩ + β|1⟩ and to the orthogonal state |ψ⊥⟩; linearity forces |⟨ψ|ψ⊥⟩|² = ⟨ψ|ψ⊥⟩² = ⟨ψ|ψ⊥⟩, which fails whenever ⟨ψ|ψ⊥⟩ is neither 0 nor 1. Eve cannot copy the qubit; she can only measure it, and any measurement that yields information about a state drawn uniformly from a non-orthogonal set necessarily disturbs it with nonzero probability.

![Bayesian update: prior × likelihood → posterior](assets/bayes.png) <!-- asset:cs_main-bayes.png -->

## 10. Detailed Protocol Analysis

### 10.1 BB84 Variants

- **BB84 with decoy states.** Real sources emit weak coherent pulses, not single photons; multi-photon pulses are vulnerable to photon-number-splitting (PNS) attacks. Alice randomly varies pulse intensity (signal, decoy, vacuum). Eve cannot tell which pulses are decoys without disturbing statistics, so PNS attacks are detected through anomalous gain and QBER in the decoy channels. Decoy-state BB84 is the standard deployed form and achieves near-single-photon key rates.
- **SARG04** replaces explicit basis announcements with a different sifting procedure that is more robust to PNS attacks but more complex.
- **Coherent-one-way (COW)** and **differential-phase-shift (DPS)** protocols encode bits in phase/pulse patterns and are used in some deployed fiber links; their security proofs are more subtle than BB84's.

### 10.2 E91 and the CHSH Inequality

E91 replaces trust in the source with a Bell test. Consider two parties choosing measurement settings x, y ∈ {0,1,2} and obtaining outcomes a, b ∈ {−1,+1}. The CHSH correlation is

    S = E(a₀b₀) + E(a₀b₁) + E(a₁b₀) − E(a₁b₁).

For any local hidden-variable theory, |S| ≤ 2. For the singlet state |Ψ⁻⟩ = (|01⟩ − |10⟩)/√2 measured at optimal angles, quantum mechanics gives |S| = 2√2 ≈ 2.828 (Tsirelson's bound). If Alice and Bob observe |S| > 2, no local hidden-variable model can explain their correlations — hence any eavesdropper limited to local operations and classical communication cannot have produced them. In E91, the measurement settings that generate the key are kept secret; the Bell-test settings are revealed afterward. The observed violation certifies entanglement, and monogamy of entanglement bounds how much a third party can share.

### 10.3 Device-Independent QKD

Device-independent QKD (DI-QKD) goes further: it makes **no assumptions about the internal workings of the devices** — only that they produce statistics violating a Bell inequality under space-like separation. Security then rests on the monogamy of Bell nonlocality: if Alice and Bob's outcomes are nonlocal, Eve's information about them is bounded by the observed Bell violation. DI-QKD is experimentally demanding (it needs high-fidelity entanglement, low-loss channels, and fast random setting choices to close the locality loophole) but represents the gold standard of implementation security.

### 10.4 Measurement-Device-Independent QKD

MDI-QKD removes all detector side channels by having Alice and Bob send signals to an untrusted middle node (Charlie) who performs a Bell-state measurement. If the measurement announces success, the resulting key is secure **even if Charlie is fully controlled by Eve** — the entanglement-swapping structure means Eve learns nothing about the key. MDI-QKD has been demonstrated over hundreds of kilometers of fiber and is a practical response to detector blinding and related attacks.

## 11. Quantum Teleportation Derivation

Teleportation transfers an arbitrary state |ψ⟩ = α|0⟩ + β|1⟩ from Alice to Bob using one shared Bell pair and two classical bits. The key identity is obtained by expanding the joint state of the qubit to be teleported (C) and Alice's half of the Bell pair (A) in the Bell basis:

    |ψ⟩_C ⊗ |Φ⁺⟩_{AB} = ½ Σ_{m=0}^{3} |m⟩_{AB} ⊗ (σ_m |ψ⟩)_C,

where the Bell states are |Φ⁺⟩ = (|00⟩+|11⟩)/√2, |Φ⁻⟩ = (|00⟩−|11⟩)/√2, |Ψ⁺⟩ = (|01⟩+|10⟩)/√2, |Ψ⁻⟩ = (|01⟩−|10⟩)/√2, and σ_m are the Pauli corrections I, Z, X, XZ (up to phases). Measuring qubits A and C in the Bell basis collapses Bob's qubit B to σ_m|ψ⟩ with equal probability 1/4; Alice sends m in two classical bits and Bob applies σ_m⁻¹ = σ_m to recover |ψ⟩ exactly.

Two consequences deserve emphasis. First, teleportation **does not transmit matter or energy** — the original qubit is destroyed by Alice's measurement (consistent with no-cloning), and Bob's qubit is a different physical system. Second, the classical bits travel at light speed, so teleportation cannot be used for faster-than-light communication; the no-signaling theorem is preserved because Bob's marginal state before receiving the classical bits is maximally mixed.

## 12. Quantum Repeater Rate Analysis

The fundamental obstacle to long-distance quantum communication is channel loss: photon transmission through fiber of length L succeeds with probability η(L) = 10^(−αL/10), where α ≈ 0.2 dB/km at telecom wavelengths, so η falls by a factor of ten every ~50 km. Without repeaters, QKD key rates decay exponentially with distance.

A repeater chain of n segments of length L/n, each establishing entanglement with fidelity F, can extend entanglement via entanglement swapping. The end-to-end rate scales roughly as

    R ≈ (1/T_cycle) · η^(1/n) · F^(swaps),

where T_cycle is dominated by the two-way classical signaling time needed for entanglement confirmation. The optimal number of repeater nodes balances segment length against the exponential suppression from segment loss: too few nodes leaves long lossy segments; too many nodes multiplies swapping errors and adds latency. Practical repeater proposals — DLCZ-type atomic-ensemble schemes, matter–photon interfaces with trapped ions or NV centers, and all-photonic repeater graphs — differ mainly in where the quantum memory sits and how entanglement is heralded. Quantum memories with millisecond-to-second storage times and high write/read efficiency remain the critical missing component for intercity quantum networks.

## 13. Quantum-Safe Cryptography in Depth

Post-quantum cryptography (PQC) replaces computational assumptions threatened by Shor's algorithm with problems believed hard even for quantum computers:

| Family | Hard Problem | Representative Schemes | Key/Signature Sizes |
|---|---|---|---|
| Lattice | LWE / SIS / Module-LWE | Kyber (KEM), Dilithium (signatures) | ~1–2 KB pub keys |
| Code-based | Syndrome decoding | Classic McEliece | ~1 MB pub keys |
| Hash-based | Preimage resistance | SPHINCS+, LMS/XMSS | Small keys, large sigs |
| Isogeny | Supersingular isogeny path | SIKE (broken 2022) | Small keys |
| Symmetric | Grover only halves security | AES-256, SHA-384+ | Doubling key sizes suffices |

The 2022 SIDH/SIKE break — a polynomial-time classical attack on the isogeny problem using auxiliary torsion-point information — is a useful cautionary tale: hardness assumptions can fail without any quantum computer existing. NIST standardized lattice-based schemes (ML-KEM, ML-DSA, SLH-DSA) in 2024, and hybrid key exchange combining classical and PQC components is recommended during the transition. For symmetric cryptography, Grover's algorithm offers only a quadratic speedup, so AES-256 and SHA-384/512 are considered quantum-safe with margin; AES-128 would need doubling.

## 14. Exercises

1. **Sifting yield.** In BB84, Alice sends 10⁶ qubits. What is the expected number of sifted bits? If the QBER is 3%, estimate the asymptotic secret-key length per sifted bit using the Devetak–Winter bound (compute h(0.03)).

2. **Intercept–resend error rate.** Show that if Eve intercepts every BB84 qubit and resends in a basis chosen uniformly at random, the QBER on sifted bits is 25%. What is the QBER if Eve attacks only a fraction f of the qubits?

3. **CHSH bound.** Verify that for the singlet state and measurement angles 0, π/4, π/8, the CHSH value is S = 2√2. Show that no deterministic local strategy exceeds |S| = 2.

4. **Teleportation identity.** Derive the teleportation expansion |ψ⟩|Φ⁺⟩ = ½ Σ_m |m⟩(σ_m|ψ⟩) explicitly for |ψ⟩ = α|0⟩ + β|1⟩.

5. **No-signaling.** Prove that Bob's reduced state after Alice's Bell measurement but before receiving the classical bits is I/2 regardless of |ψ⟩.

6. **No-cloning.** Give the linearity-based proof that perfect cloning of an arbitrary unknown qubit is impossible.

## 15. Further Reading

- Bennett & Brassard (1984), "Quantum cryptography: Public key distribution and coin tossing" — the original BB84 paper.
- Ekert (1991), "Quantum cryptography based on Bell's theorem" — E91.
- Gisin, Ribordy, Tittel & Zbinden (2002), "Quantum cryptography", Reviews of Modern Physics — comprehensive review.
- Renner (2008), "Security of quantum key distribution", International Journal of Quantum Information — composable security framework.
- Lo, Curty & Tamaki (2014), "Secure quantum key distribution", Nature Photonics — decoy-state review.
- Nielsen & Chuang (2010), *Quantum Computation and Quantum Information*, Chapter 12 — teleportation and superdense coding.
- Pirandola et al. (2020), "Advances in quantum cryptography", Advances in Optics and Photonics — modern survey.
- NIST Post-Quantum Cryptography standardization documents (FIPS 203/204/205, 2024).

## 16. Connecting to the Broader Picture

Quantum cryptography occupies a unique position among quantum technologies: it is the **only quantum application already deployed commercially at scale**, because its requirements — single photons, moderate coherence, modest qubit counts — were met decades before fault-tolerant quantum computers became plausible. This contrasts sharply with quantum computing, where useful advantage likely requires error-corrected logical qubits. QKD also demonstrates a general principle of quantum information: **quantum mechanics constrains what can be copied and measured, and those constraints can be converted into cryptographic guarantees**. The same principles — no-cloning, monogamy of entanglement, and measurement disturbance — reappear in quantum money schemes, quantum digital signatures, and device-independent randomness generation, making quantum cryptography the natural entry point for understanding how quantum mechanics reshapes information security.
