---
id: cr-016
title: "Quantum Cryptography: QKD, Post-Quantum, and the Quantum Security Landscape"
domain: cryptography
subdomain: quantum_crypto
abstract: "Quantum cryptography: quantum key distribution (BB84, E91, decoy states, measurement-device-independent QKD), quantum random number generation, the difference between quantum-safe and post-quantum cryptography, practical QKD deployments and limitations, and the realistic security landscape for quantum-era cryptography."
keywords: [quantum key distribution, QKD, BB84, decoy states, quantum random number, post-quantum, quantum-safe]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Bennett & Brassard 1984 BB84", "Ekert 1991 E91", "Lo et al. decoy state 2005", "NIST PQC standards", "ITU-T QKD standards"]
evidence_class: experimentally_demonstrated
related: [cr-011, cr-015]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/16_quantum_cryptography_qkd.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantum Cryptography

"Quantum cryptography" covers two distinct concepts often conflated: **quantum key distribution (QKD)** — using quantum mechanics for secure key exchange — and **post-quantum cryptography (PQC)** — classical algorithms resistant to quantum attacks. They solve different problems.

## 1. Quantum Key Distribution (QKD)

QKD uses quantum mechanics to distribute symmetric keys with information-theoretic security — eavesdropping is physically detectable.

### 1.1 BB84 Protocol (1984)

Bennett & Brassard's original protocol:

1. **Quantum transmission**: Alice sends photons polarized in random bases (rectilinear + or ×, diagonal). Bob measures in random bases.
2. **Basis reconciliation**: Alice and Bob publicly compare bases — keep bits where bases match (~50%).
3. **Error estimation**: compare sample bits — eavesdropping introduces detectable errors (no-cloning theorem).
4. **Privacy amplification**: hash to extract shorter, secure key.

**Security**: any eavesdropping disturbs quantum states — detectable via error rate. Information-theoretic security — no computational assumptions.

### 1.2 E91 Protocol (1991)

Ekert's entanglement-based protocol:

- Uses entangled photon pairs (Bell states) — Einstein-Podolsky-Rosen correlations.
- Security via Bell inequality violations — eavesdropping breaks quantum correlations.
- Device-independent QKD potential — security without trusting devices.

### 1.3 Practical QKD

Real-world QKD faces challenges:

- **Distance limitation**: photon loss in fiber — ~100-400km practical range; quantum repeaters not yet practical.
- **Key rate**: ~Mbps at short distances, kbps at long distances — much slower than classical crypto.
- **Authentication still needed**: QKD requires authenticated classical channel — doesn't solve authentication.
- **Implementation attacks**: detector blinding, photon number splitting, Trojan horse attacks — side channels in real devices.
- **Decoy states**: mitigate photon-number-splitting — weak coherent pulses with decoy intensities (Lo et al. 2005).
- **Measurement-device-independent (MDI) QKD**: removes detector side channels — most practical secure variant.

## 2. Quantum Random Number Generation (QRNG)

Quantum mechanics provides true randomness:

- **Photon arrival times**: Poisson process — inherently random.
- **Beam splitter**: photon takes random path — quantum randomness.
- **Vacuum fluctuations**: quantum noise — random.
- **Advantage**: true entropy vs. classical PRNGs (deterministic, seed-dependent).
- **Use**: cryptographic key generation, lottery, security tokens.

## 3. QKD vs. PQC — Critical Distinction

| Property | QKD | PQC |
|---|---|---|
| Security basis | Quantum mechanics | Computational hardness |
| Threat model | Quantum eavesdropping | Quantum computers |
| Key type | Symmetric (information-theoretic) | Asymmetric (computational) |
| Distance | Limited (~100-400km) | Unlimited |
| Key rate | kbps-Mbps | Gbps+ |
| Deployment | Specialized hardware | Software upgrade |
| Authentication | Still needs classical auth | Built-in |

**QKD does NOT replace PQC** — it solves key distribution for symmetric crypto but doesn't provide authentication, signatures, or general-purpose encryption.

## 4. Practical QKD Deployments

- **China**: Micius satellite (2016) — satellite-to-ground QKD, ~1200km; Beijing-Shanghai quantum backbone.
- **Europe**: EuroQCI initiative — quantum communication infrastructure.
- **US**: DOE quantum networks, Chicago quantum exchange.
- **Commercial**: ID Quantique, Toshiba, Huawei QKD products — niche market.

## 5. Limitations and Criticisms

- **Niche application**: QKD only solves key exchange — doesn't replace RSA/ECC for signatures, authentication.
- **Cost**: specialized hardware — expensive vs. software PQC.
- **Integration**: requires dedicated fiber/satellite links — not internet-scale.
- **Security assumptions**: implementation security still matters — device imperfections exploitable.
- **PQC preferred**: NIST PQC standards provide quantum-resistant asymmetric crypto — software-deployable, no special hardware.

## 6. The Realistic Quantum Security Landscape

- **Near-term**: PQC migration is the priority — classical algorithms resistant to quantum.
- **QKD niche**: high-value, short-distance links where information-theoretic security justifies cost — government/military applications.
- **Quantum internet**: research vision — quantum networks for distributed quantum computing, QKD, quantum sensing — decades away.
- **Hybrid approach**: PQC for general use, QKD for specific high-assurance links.

## 7. Summary

Quantum cryptography encompasses QKD (quantum key distribution via BB84/E91 protocols) and PQC (post-quantum classical algorithms). QKD provides information-theoretic security for symmetric key exchange but is limited by distance, key rate, and implementation challenges — it does not replace PQC for general-purpose public-key cryptography. QRNG provides true randomness from quantum mechanics. The realistic near-term strategy is PQC migration; QKD serves niche high-assurance applications. "Quantum-safe" systems combine both approaches appropriately and deliberately.

## 8. BB84 Worked Example

Concrete walkthrough with single photons. Alice encodes bits using two conjugate bases:

- Rectilinear (Z) basis: |0⟩ = horizontal polarization, |1⟩ = vertical.
- Diagonal (X) basis: |+⟩ = 45°, |−⟩ = 135° — superpositions of the Z states.

Suppose Alice sends 8 photons with random bit+base choices:

| Photon | Bit | Basis | State sent |
|---|---|---|---|
| 1 | 0 | Z | \|0⟩ |
| 2 | 1 | X | \|−⟩ |
| 3 | 1 | Z | \|1⟩ |
| 4 | 0 | X | \|+⟩ |
| 5 | 0 | Z | \|0⟩ |
| 6 | 1 | X | \|−⟩ |
| 7 | 1 | Z | \|1⟩ |
| 8 | 0 | X | \|+⟩ |

Bob measures each in a randomly chosen basis. Outcomes:

- Same basis → deterministic correct bit (photon collapses to the sent state).
- Different basis → random outcome (50/50), photon destroyed.

After basis reconciliation (publicly comparing bases, not bits), ~4 photons match — say photons 2,4,5,7. Bob's sifted key bits: photon2=1, photon4=0, photon5=0, photon7=1 → "1001". They then sacrifice ~half for error estimation; if Eve intercepted photon 4, her measurement in a wrong basis would have collapsed it — introducing ~25% error rate on intercepted photons. Observed error rate ~0 → high confidence no eavesdropping; privacy amplification hashes the remaining bits to final key.

**No-cloning theorem** is the security foundation: an unknown quantum state cannot be copied — Eve cannot measure-and-forward without disturbing. Any intercept-resend attack necessarily introduces detectable errors; information-theoretic security proofs (Shor–Preskill 2000, using entanglement distillation) show the final key is secure against *any* quantum adversary given error rate below ~11% (the BB84 threshold; decoy-state MDI variants push practical thresholds higher).

## 9. Decoy-State QKD

Practical sources emit weak coherent pulses — sometimes containing 0, 1, or multiple photons. Multi-photon pulses enable **photon-number-splitting (PNS) attacks**: Eve splits off one photon, lets the rest through, measures her photon later after basis revelation.

**Decoy-state protocol** (Lo–Ma–Chen 2005; Wang 2005): Alice randomly varies pulse intensity among signal (μ ≈ 0.5), decoy (ν ≈ 0.1), and vacuum (0) levels. Since Eve cannot tell which intensity a given pulse had before measurement, she cannot selectively attack multi-photon signals. Yield statistics for each intensity let Alice and Bob bound the single-photon contribution and its error rate — restoring security to near-ideal single-photon levels. Modern QKD systems are almost universally decoy-state.

## 10. Measurement-Device-Independent QKD

MDI-QKD (Lo–Curty–Qi 2012) removes *all* detector side channels — the most exploited implementation weakness:

- Both Alice and Bob send quantum states to an **untrusted middle node** (Charlie) that performs a Bell-state measurement.
- Successful Bell projections herald entanglement between Alice's and Bob's remaining photons — time-reversed entanglement swapping.
- Security holds even if Charlie is fully malicious: he learns nothing about the key because the measurement outcomes are public and the key bits come from Alice/Bob's own modulation choices correlated through the heralded entanglement.
- Twin-field QKD (Lucamarini et al. 2018) extends MDI to beat the repeaterless rate–distance bound (PLOB bound) — achieving key rates at distances where conventional QKD was thought impossible, at the cost of interferometric phase-stability requirements.

## 11. QKD Security Proofs and Finite Keys

Asymptotic security proofs (Shor–Preskill) assume infinitely many signals. Practical systems exchange ~10⁶–10⁹ signals, requiring **finite-key analysis**: composable security definitions (ε-secure: trace distance between real and ideal ≤ ε) with key-length formulas like

ℓ ≥ s_{X,0} + s_{X,1}[1 − h(e_{ph})] − leak_EC − log₂(2/ε_sec)

where s_{X,0}, s_{X,1} are vacuum/single-photon counts in the X basis, e_{ph} the phase-error rate, h the binary entropy, leak_EC the error-correction cost, and ε_sec the security parameter (~10⁻¹⁰ typical). Parameter estimation consumes a fraction of signals; the tighter the ε, the more signals needed — this is why high-rate long-distance QKD remains engineering-limited.

## 12. Quantum Repeaters and the Distance Problem

Fiber attenuation (~0.2 dB/km at 1550nm) limits direct QKD to ~100–400 km. Quantum repeaters would solve this via entanglement swapping + purification, but require:

- **Quantum memories** with storage times exceeding two-way communication delays — ms-to-s coherence at scale remains unsolved.
- **Entanglement purification/distillation** protocols.
- **Trusted-node networks** as interim: the Micius satellite and ground stations use trusted nodes (key material decrypted and re-encrypted at each node) — security then depends on node trustworthiness, a significant caveat often glossed in popular accounts.

**Satellite QKD** sidesteps fiber loss: Micius (2016) demonstrated satellite-to-ground QKD over ~1200 km and intercontinental QKD (China–Austria, 2017). Free-space links avoid fiber attenuation but require precise pointing (microradian stability) and are weather-limited.

## 13. QRNG: Principles and Products

Commercial QRNGs exploit:

- **Phase diffusion:** laser phase noise amplified to macroscopic level — simplest, cheapest (~$50 modules).
- **Vacuum fluctuation homodyne detection:** shot-noise-limited measurement — high bitrate (~Gbps).
- **Photon arrival time / beam splitter:** single-photon detectors — compact, certified entropy.
- **Trusted-device vs. device-independent:** DI-QRNG uses Bell violations to certify randomness without trusting the device — research-stage, low rates.

QRNG output feeds everything from TLS nonces to lottery draws; NIST SP 800-90B validates entropy sources. Even with QRNG, the *processing* must be uniform and seeded correctly — QRNG solves entropy, not randomness management.

## 14. QKD's Real Limitations — The Honest Assessment

- **QKD authenticates nothing.** The classical channel still needs authentication (pre-shared keys or PQ signatures) — man-in-the-middle attacks on the classical reconciliation are possible without it. This is the most commonly misunderstood point.
- **Trusted nodes weaken guarantees.** Long-distance QKD networks rely on trusted relays; the "information-theoretic" claim applies only hop-by-hop.
- **Side channels in practice.** Detector blinding (Makarov 2010) fooled commercial systems by forcing detectors into classical regime; Trojan-horse attacks inject bright light to read modulator settings; calibration loopholes remain an arms race — MDI-QKD addresses the biggest class but is not yet ubiquitous.
- **Rate and distance.** kbps–Mbps key rates vs. classical crypto's Gbps+; 100–400 km range without repeaters — a complement, not a replacement.
- **Cost.** Specialized hardware, dedicated fiber or satellite links — orders of magnitude more expensive than software PQC.
- **PQC comparison:** NIST PQC algorithms provide quantum-resistant *public-key* crypto (signatures, authentication, encryption) in software — QKD provides only symmetric key distribution with information-theoretic security on dedicated links.

## 15. The Realistic Architecture

Expert consensus (NSA, ENISA, academic surveys):

- **PQC for the internet:** software-deployable, universal, handles all crypto functions.
- **QKD for niche high-assurance links:** government/military/backbone links where information-theoretic key exchange justifies dedicated infrastructure; combine with PQC for authentication.
- **Hybrid key delivery:** QKD-established keys can encrypt PQC key-exchange messages or seed symmetric session keys — layered defense.
- **Quantum internet research:** distributed quantum computing, quantum sensing networks — QKD is one service among many on that long-term vision.

## 15a. Entanglement-Based Protocols Beyond E91

E91 was the first entanglement-based QKD, but the family is broader:

- **BBM92 (Bennett–Brassard–Mermin 1992):** entanglement-based BB84 — a source emits Bell pairs; one half goes to Alice, the other to Bob. Measurement outcomes are correlated; bases are chosen randomly as in BB84. Equivalent security, different hardware requirements (entangled-photon sources vs. weak coherent pulses + modulators).
- **Device-independent QKD (DI-QKD):** security certified by Bell-inequality violation alone — no trust in devices, sources, or detectors. The catch: requires near-lossless, high-efficiency detection (the detection loophole) — current experiments achieve DI-QKD only over meters, though twin-field and measurement-device-independent variants push practical distances.
- **Measurement-device-independent QKD** (detailed above) occupies the pragmatic middle: untrusted middle node, trusted end devices.

**Bell-state measurement detail.** Charlie's Bell projection succeeds only when the two incoming photons are indistinguishable in all degrees of freedom — polarization, timing, spectrum. This indistinguishability requirement is what enforces that no which-path information leaks to Charlie; imperfect mode matching reduces key rates and is a major engineering constraint in deployed MDI-QKD systems.

## 15b. Quantum Network Architecture

A quantum network layers several technologies:

1. **Access layer:** QKD links or entanglement distribution to end users.
2. **Core layer:** fiber/satellite QKD, trusted nodes, or (future) quantum repeaters.
3. **Key management layer:** authenticated classical channels, key relays, integration with existing PKI.
4. **Application layer:** symmetric encryption seeded by QKD keys — AES-GCM sessions, IPsec/QoS encryption, database encryption.

The EuroQCI program and China's backbone illustrate the scale: hundreds of km of dedicated fiber with trusted-node QKD, integrated into government and financial networks. Commercial viability remains niche — QKD-as-a-service offerings exist but serve high-assurance verticals (finance, government, defense) rather than mass markets.

## 15c. Standards and Certification Landscape

QKD is unusually well-standardized for a quantum technology:

- **ETSI:** ISG-QKD produced the first QKD security definitions (GS QKD 004) and implementation-security standards; ongoing work on QKD networks and interfaces.
- **ITU-T:** Y.3800-series recommendations cover QKD networks, key management, and protocol architectures.
- **NIST:** does not certify QKD (it certifies PQC instead) but publishes guidance on quantum-safe cryptography migration.
- **Common Criteria:** several QKD products hold CC certificates — among the first quantum products with formal security evaluation.
- **SECOQC/Darmstadt testbeds:** early European test networks established interoperability benchmarks.

This standards maturity reflects QKD's 40-year head start over other quantum technologies — but also highlights the gap: QKD solves one narrow problem while PQC addresses the full asymmetric-crypto replacement.

## 15d. The "Quantum Winter" Debate

Skeptics (notably cryptographers like Scott Aaronson and implementation-security researchers) argue:

- **PQC is "good enough":** NIST standards provide quantum-resistant crypto in software — why invest in exotic hardware for one function?
- **QKD's security proofs assume idealized devices:** real implementations have side channels requiring constant countermeasure development.
- **Network effects favor software:** PQC deploys via TLS libraries everywhere; QKD needs dedicated infrastructure.

Proponents counter that information-theoretic security has no expiration date — even if future mathematics breaks every lattice assumption, QKD's key distribution survives (in principle, with ideal devices). The honest synthesis: both are needed; QKD's niche is real but narrow, and its implementation-security burden is ongoing rather than solved.

## 15e. QKD in the Post-Quantum Migration Context

The relationship between QKD and PQC is complementary rather than competitive:

- **Different problems:** PQC replaces RSA/ECC for *all* public-key functions (signatures, authentication, key exchange); QKD only distributes symmetric keys on dedicated quantum links.
- **Different guarantees:** PQC is computationally secure (belief in lattice hardness); QKD is information-theoretically secure (physical law) but only hop-by-hop with trusted nodes.
- **Different deployment:** PQC is a software upgrade deployable everywhere; QKD requires specialized hardware and infrastructure.
- **Combined architectures:** QKD can distribute keys that authenticate PQC handshakes (solving QKD's authentication problem), or PQC can protect the classical reconciliation channel of QKD (defense in depth).

National strategies reflect this: China's quantum backbone prioritizes QKD infrastructure; NIST and NSA prioritize PQC software migration; the EU's EuroQCI pursues both. The realistic near-term outcome is PQC everywhere with QKD serving high-assurance niche links — government backbones, financial settlement networks, and research testbeds.

## 16. Exercises

1. In BB84, Alice sends 1000 photons; Bob chooses bases randomly. Compute expected sifted key length and the probability that a specific photon survives basis reconciliation.
2. An eavesdropper intercepts fraction η of photons with intercept-resend. Derive the quantum bit error rate she introduces and the maximum η detectable at QBER threshold 11%.
3. Explain why decoy states defeat PNS attacks: what prevents Eve from distinguishing signal from decoy pulses, and what statistics bound the single-photon yield?
4. Compare MDI-QKD and standard BB84 on the detector-side-channel threat model — which attacks does MDI eliminate and which remain?
5. A QKD link spans 300 km with 0.2 dB/km loss. Compute the photon survival probability and explain why key rates drop exponentially with distance.
6. Why does QKD still require an authenticated classical channel? Describe a man-in-the-middle attack on the basis-reconciliation step if authentication is absent.
7. Estimate the secure-key length for a finite-key QKD session exchanging 10⁸ signals at QBER 2% — identify which terms in the key-length formula dominate.
8. A commercial QKD system claims "information-theoretic security" but uses weak coherent pulses without decoy states. Explain the PNS vulnerability and estimate at what channel loss the attack becomes practical.
9. Design a hybrid QKD+PQC key establishment: QKD distributes symmetric keys over a dedicated link; PQC (ML-KEM) handles the public-key exchange for the general internet. Describe how the two layers complement each other and where the trusted-node caveat applies.
10. Research the PLOB bound (Pirandola–Laurenza–Ottaviani–Banchi): what is the fundamental rate–distance limit for repeaterless QKD, and how does twin-field QKD beat it?
11. A skeptic argues QKD is obsolete because PQC provides quantum-resistant cryptography in software. Write a balanced counterargument covering: information-theoretic vs. computational security, the authentication gap, trusted-node caveats, and the niche where QKD genuinely excels today.

## 17. Further Reading

- Bennett & Brassard, *Quantum cryptography: public key distribution and coin tossing* (1984) — BB84.
- Ekert, *Quantum cryptography based on Bell's theorem* (1991) — E91.
- Lo, Ma, Chen, *Decoy state quantum key distribution* (2005); Lo, Curty, Qi, *Measurement-device-independent QKD* (2012).
- Shor & Preskill, *Simple proof of security of the BB84 quantum key distribution protocol* (2000).
- Scarani et al., *The security of practical quantum key distribution* (Rev. Mod. Phys. 2009) — the standard review.
- Lucamarini et al., *Overcoming the rate–distance limit of quantum key distribution without quantum repeaters* (Nature 2018) — twin-field QKD.
- Gisin, Ribordy, Tittel, Zbinden, *Quantum cryptography* (Rev. Mod. Phys. 2002); the ETSI/ITU-T QKD standards series; Micius satellite experiment reports (Nature 2017).
