---
id: rf-005
title: "Secure Multi-Party Computation and Cryptographic Primitives"
domain: research_frontiers
subdomain: secure_computation
abstract: "Secure computation allows parties to jointly compute functions without revealing private inputs. This dossier covers secure multi-party computation (MPC), homomorphic encryption, zero-knowledge proofs, garbled circuits, secret sharing, current protocols and efficiency limits, deployments, and open problems including malicious security, scalability, and composability."
keywords: [MPC, secure multi-party computation, homomorphic encryption, zero-knowledge proofs, garbled circuits, secret sharing, malicious security]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Yao (1982) 'Protocols for secure computations'", "Goldreich-Micali-Wigderson (1987)", "Bogetoft et al., 'Secure Multiparty Computation Goes Live' (2009)", "Goldwasser-Micali-Rackoff (1985)"]
evidence_class: mathematically_proven
related: [rf-001, rf-006]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-005_secure_computation.md
document_type: document
last_reviewed: 2026-11-25
---

# Secure Multi-Party Computation and Cryptographic Primitives

## Problem statement

Can multiple parties jointly compute a function on their private inputs without revealing those inputs? Secure multi-party computation (MPC) solves this: n parties hold inputs x_1..x_n and want f(x_1..x_n) without learning others' inputs.

## Formal formulation

- **Semi-honest (honest-but-curious)**: parties follow protocol but try to learn extra info.
- **Malicious**: parties may deviate arbitrarily.
- **t-out-of-n security**: tolerate up to t corrupted parties.
- **Completeness/soundness/privacy**: protocol must compute correctly, not reveal secrets, and be simulatable (real-world view ≈ simulated view).

## History

- **1982**: Yao's garbled circuits for two-party computation.
- **1986**: Yao's millionaires' problem; GMW protocol for n-party semi-honest.
- **1987**: Goldreich-Micali-Wigderson: completeness for polynomial-time functions.
- **1988**: Ben-Or-Goldwasser-Wigderson: information-theoretic MPC with honest majority.
- **2000s**: BGW/SH-based protocols; SPDZ (Damgård et al.) introduces preprocessing + MACs.
- **2010s**: efficient protocols (TinyOT, miniLEGO, Scale-MAMBA); deployments (Simplex, Partisia, duality).
- **2020s**: zkML (proving ML inference in ZK), HE for ML (CKKS, TFHE), large-scale MPC deployments.

## Current knowledge

### Primitives

- **Secret sharing**: Shamir's scheme; additive sharing; replicated sharing.
- **Garbled circuits**: Yao's 2PC; constant-round for semi-honest; half-gates optimization (Zahur-Rosulek-Evans).
- **Homomorphic encryption**: FHE (Gentry 2009; BGV, CKKS, TFHE schemes); leveled vs. fully homomorphic; bootstrapping.
- **Zero-knowledge proofs**: SNARKs (Groth16, PLONK), STARKs (hash-based, post-quantum), Bulletproofs (no trusted setup).
- **Oblivious transfer, private set intersection, secure aggregation**: specialized primitives.

### Protocols

- **BGW/SH**: honest-majority information-theoretic security.
- **SPDZ**: dishonest-majority, preprocessing-based, efficient.
- **MASCOT**: malicious-secure with OT extension.
- **ABY / SCALE-MAMBA**: hybrid protocols mixing garbled circuits + secret sharing.
- **MP-SPDZ**: flexible framework supporting many protocols.

### Deployed systems

- **Danish sugar beet auction** (2009): first large-scale MPC deployment.
- **Simplex, Partisia**: commercial MPC platforms.
- **Private set intersection**: used by Apple (CSAM detection), Google (password check), Signal.
- **ZK proofs**: used in cryptocurrencies (Zcash, Ethereum rollups), identity, compliance.

## Approaches and techniques

- **Garbled circuits + OT**: efficient for arithmetic-free functions.
- **Secret sharing + preprocessing**: amortized setup, online phase cheap.
- **Homomorphic encryption**: non-interactive but computationally heavy; SIMD packing; bootstrapping.
- **ZK proofs**: succinct proofs of computation; trusted setup vs. transparent (STARK).
- **Hybrid**: combine primitives by subcircuit.

## Limitations and open questions

- **Malicious security costs**: significantly more expensive than semi-honest.
- **Scalability**: parties, rounds, bandwidth remain bottlenecks.
- **FHE performance**: still orders of magnitude slower than plaintext; bootstrapping expensive.
- **ZK prover cost**: proving large computations costly; recursive proof systems help.
- **Usability**: programming MPC is hard; compilers (CBMC, MP-SPDZ frontends, motion) emerging.
- **Composition**: security under arbitrary composition requires UC framework; practical protocols often lack full UC proofs.
- **Post-quantum MPC**: lattice-based primitives exist; efficiency vs. classical trade-offs open.

## Evidence

Real deployments exist at modest scale (auctions, auctions of sugar beets, COVID exposure notification PSI). zkML and HE-ML are active research areas with prototypes but limited production deployment.

## Confidence level

**High confidence primitives are secure under standard assumptions; moderate confidence on efficiency for large-scale use.** Malicious security, FHE performance, and usability are the main open bottleneots.

## Formal foundations

### The ideal functionality model

The gold standard for MPC security is the **ideal functionality** $\mathcal{F}$: a trusted party that receives inputs $x_1, \dots, x_n$ from parties $P_1, \dots, P_n$, computes $f(x_1, \dots, x_n)$, and returns the output. A protocol $\pi$ **securely computes** $\mathcal{F}$ if for every real-world adversary $\mathcal{A}$ there exists an ideal-world simulator $\mathcal{S}$ such that the real and ideal executions are computationally indistinguishable.

**Definition (simulation-based security).** Protocol $\pi$ is secure against a class of adversaries if for every probabilistic polynomial-time adversary $\mathcal{A}$ corrupting parties in that class, there is a simulator $\mathcal{S}$ (with access only to the ideal functionality and corrupted parties' inputs) such that:

$$\mathrm{REAL}_{\pi, \mathcal{A}}(x_1, \dots, x_n) \approx_c \mathrm{IDEAL}_{\mathcal{F}, \mathcal{S}}(x_1, \dots, x_n)$$

This is the **real/ideal paradigm**; it captures privacy (the adversary learns nothing beyond what the ideal functionality reveals) and correctness (the output is correct even under corruption).

### Adversary models

- **Semi-honest (honest-but-curious):** parties follow the protocol exactly but try to infer extra information from their view (messages received, randomness). Security against semi-honest adversaries is easier and sufficient for many applications.
- **Malicious:** parties may deviate arbitrarily — send wrong messages, abort, collude. Security against malicious adversaries requires zero-knowledge proofs, message authentication, and consistency checks; significantly more expensive.
- **Rogue-key / selective abort:** weaker models where adversaries can choose inputs after seeing others' commitments.

### Threshold structures

- **Honest majority:** $t < n/2$ corrupted parties; information-theoretic security possible (no computational assumptions needed).
- **Dishonest majority:** $t \ge n/2$; requires computational assumptions (cryptography) and preprocessing.
- **$t$-out-of-$n$:** tolerate up to $t$ corruptions; Shamir secret sharing works for $t < n/2$ with information-theoretic security, or any $t < n$ with computational security.

## Core primitives in detail

### Shamir secret sharing

To share a secret $s \in \mathbb{F}_p$: choose a random degree-$t$ polynomial $f(x) = s + a_1 x + \cdots + a_t x^t$ over a field $\mathbb{F}_p$. Give party $P_i$ the share $f(i)$. Any $t$ shares determine $f$ (and hence $s$) via Lagrange interpolation; any $t-1$ shares reveal nothing about $s$ (they are consistent with every possible secret).

**Homomorphic property:** shares of $s_1$ and $s_2$ can be added pointwise to get shares of $s_1 + s_2$; multiplication requires degree reduction (for $t < n/2$ honest majority).

### Yao's garbled circuits

For two-party computation of function $f$:

1. **Garbling:** Alice (the garbler) builds a circuit for $f$, assigns two random labels to each wire, and encrypts each gate's output labels under the input labels using symmetric encryption.
2. **Transfer:** Alice sends the garbled circuit plus the labels corresponding to *her* input to Bob.
3. **Evaluation:** Bob obtains labels for his input via **oblivious transfer** (OT), evaluates the garbled circuit gate by gate, and learns only the output label.

Each gate evaluation reveals nothing about the other party's input — the labels are random and the garbled table is semantically secure under the OT receiver's view. Optimizations: **half-gates** (Zahur–Rosulek–Evans 2015) reduce garbled table size by ~2×; **free XOR** eliminates XOR gate cost entirely.

### GMW protocol

For $n$-party semi-honest computation:

1. **Secret sharing:** each party secret-shares its input using Shamir or additive sharing.
2. **Circuit evaluation:** evaluate the circuit gate by gate. For each AND gate, parties use a sub-protocol (based on OT or honest-majority multiplication) to compute shares of the output without revealing inputs.
3. **Reconstruction:** parties combine shares to recover the output.

GMW is information-theoretically secure against semi-honest adversaries with honest majority; for dishonest majority, it requires computational assumptions and additional checks.

### SPDZ and preprocessing-based protocols

**SPDZ** (Damgård et al., 2012) introduces a **preprocessing** model: before inputs are known, parties generate correlated randomness (e.g., multiplication triples) using somewhat homomorphic encryption or OT. The **online phase** then computes on shared inputs using only cheap symmetric operations (XOR, MACs) — making it fast enough for practical use. MASCOT extends SPDZ to malicious security with OT extension.

### Homomorphic encryption

**FHE** allows computation on encrypted data without decryption. Gentry's 2009 breakthrough used **bootstrapping**: evaluate the decryption circuit homomorphically to refresh ciphertexts. Modern schemes:

- **BGV/BFV:** leveled FHE, good for arithmetic circuits, SIMD batching.
- **CKKS:** approximate arithmetic, good for ML inference on encrypted data.
- **TFHE:** fast bootstrapping, good for Boolean circuits and small computations.

FHE is non-interactive (single party computes on encrypted data) but orders of magnitude slower than plaintext — a 10×–1000× overhead depending on the scheme and use case.

### Zero-knowledge proofs

**SNARKs** (Succinct Non-interactive Arguments of Knowledge): a prover convinces a verifier that a computation was performed correctly, with proof size $O(1)$ or $O(\log n)$ and verification time $O(1)$ or $O(\log n)$. Examples: Groth16 (requires trusted setup), PLONK (universal setup), STARKs (hash-based, post-quantum, no trusted setup, larger proofs).

**Bulletproofs:** no trusted setup, logarithmic proof size, but linear verification time — good for small statements.

## Worked example: Yao's millionaires' problem

Two millionaires want to know who is richer without revealing their wealth. Solution via garbled circuits:

1. Build a circuit computing $f(x, y) = [x > y]$ (comparison circuit, $O(n)$ gates for $n$-bit numbers).
2. Alice garbles the circuit; Bob gets garbled labels for his input via OT.
3. Bob evaluates and learns only whether $x > y$ — nothing about the actual values.

The protocol is secure against semi-honest adversaries; malicious security requires additional checks (e.g., cut-and-choose to verify the garbling).

## Composition and the UC framework

The **Universal Composability (UC)** framework (Canetti 2001) defines security under arbitrary composition: a protocol is UC-secure if its real-world execution is indistinguishable from an ideal execution even when composed with arbitrary other protocols. UC-secure protocols can be safely combined — a crucial property for building complex systems from MPC components.

Most practical MPC protocols are proven secure in the standalone model or a restricted UC variant; full UC security is harder and often requires additional machinery (e.g., commitment schemes, zero-knowledge proofs of correct execution).

## Comparison of MPC approaches

| Approach | Rounds | Communication | Security | Best for |
|---|---|---|---|---|
| Garbled circuits (Yao) | Constant (semi-honest), more (malicious) | $O(\text{circuit size})$ | Semi-honest/malicious | Small functions, 2 parties |
| GMW / BGW | $O(\text{depth})$ | $O(n \cdot \text{circuit size})$ | Information-theoretic (honest majority) | Honest-majority, small $n$ |
| SPDZ / MASCOT | $O(1)$ online + preprocessing | Low online, high preprocessing | Malicious, dishonest majority | Arithmetic circuits, many parties |
| ABY / hybrid | Varies | Mixed | Malicious | Mixed arithmetic/Boolean circuits |
| FHE | Non-interactive | Ciphertext size | Semi-honest/malicious (depending on scheme) | Single-server computation on encrypted data |
| ZK proofs | $O(1)$ verify | Proof size | Computational | Verifying computation, not MPC per se |

## Deployments and applications

- **Danish sugar beet auction (2009):** ~1200 farmers computed market-clearing prices via MPC without revealing bids — landmark real-world deployment.
- **Private set intersection (PSI):** Apple uses PSI for CSAM detection (comparing hashes without revealing the database); Google for password breach checking; Signal for contact discovery.
- **Secure aggregation:** federated learning uses MPC to aggregate model updates without revealing individual data.
- **Auctions, voting, genomics:** MPC enables sealed-bid auctions, verifiable voting, and privacy-preserving genetic analysis.
- **zkML:** zero-knowledge proofs of ML inference — prove a model produced a certain output without revealing the model or input.

## Limitations and open problems

- **Malicious security cost:** zero-knowledge proofs and consistency checks add 10–100× overhead vs. semi-honest.
- **Scalability:** bandwidth and rounds grow with parties and circuit size; 100+ parties is challenging.
- **FHE performance:** still too slow for large-scale ML; bootstrapping dominates.
- **ZK prover cost:** proving large computations is expensive; recursive proofs help but add complexity.
- **Usability:** programming MPC requires expertise; compilers (MP-SPDZ, motion, Wysteria) are emerging but immature.
- **Post-quantum MPC:** lattice-based primitives exist; efficiency vs. classical trade-offs are open.
- **Composition:** full UC security for practical protocols remains rare; most deployments use standalone security.

## Exercises

1. Prove Shamir's $(t, n)$ threshold property: show that $t$ shares determine the secret via Lagrange interpolation, and $t-1$ shares reveal nothing (hint: the polynomial is uniformly random given fewer than $t$ points).
2. Describe Yao's garbled circuit protocol for a 2-party AND gate: how many labels, how many encryptions, and what does Bob learn?
3. Explain why honest-majority MPC can be information-theoretically secure while dishonest-majority requires computational assumptions (hint: with honest majority, shares of the secret remain hidden even if $t$ parties collude; with dishonest majority, the adversary may hold enough shares to reconstruct).
4. Compare FHE and MPC for the task of computing on private data: when is each preferable? (hint: FHE is non-interactive but slow; MPC is interactive but faster for small computations).

## Further reading

- Yao, "Protocols for secure computations" (FOCS 1982) — foundational garbled circuits paper.
- Goldreich, Micali, Wigderson, "How to play any mental game" (STOC 1987) — GMW protocol.
- Goldwasser, Micali, Rackoff, "The knowledge complexity of interactive proof systems" (1985) — zero-knowledge foundations.
- Bogetoft et al., "Secure multiparty computation goes live" (Financial Cryptography 2009) — first large-scale deployment.
- Evans, Kolesnikov, Rosulek, "A pragmatic introduction to secure multi-party computation" (2018) — excellent survey.
- Knott et al., "Thirteen ways to look at threshold signatures" — threshold crypto survey.
- Wüst et al., "Dumble: A fast and accurate PReDiCT" — modern MPC frameworks.

## Oblivious transfer and its extensions

**Oblivious transfer (OT)** is the workhorse primitive: sender has two messages $m_0, m_1$; receiver chooses bit $b$ and learns $m_b$ while sender learns nothing about $b$. OT underlies garbled circuits (Bob must obtain his input labels without revealing which he chose) and preprocessing protocols.

**OT extension** (Ishai et al., 2003) amplifies a small number of "base" OT instances into many OT instances using symmetric-key primitives — reducing public-key operations from $O(n)$ to $O(\lambda)$ for $n$ OTs. This is crucial for performance: public-key crypto is ~1000× slower than symmetric crypto, so OT extension makes large-scale MPC feasible.

## Information-theoretic vs. computational security

- **Information-theoretic security:** security holds against unbounded adversaries; requires honest majority or correlated randomness. No cryptographic assumptions needed — security is unconditional.
- **Computational security:** security holds against polynomial-time adversaries; requires assumptions like DDH, LWE, or factoring. Works with dishonest majority and no honest-majority requirement.

Practical protocols often combine both: information-theoretic secret sharing for privacy, computational assumptions for authentication and consistency checks.

## The preprocessing paradigm in detail

Modern high-performance MPC (SPDZ, MASCOT, SCALE-MAMBA) separates computation into:

1. **Offline/preprocessing phase:** before inputs are known, parties generate correlated randomness — multiplication triples $(a, b, c)$ where $c = a \cdot b$ is shared, or Beaver triples for arithmetic circuits. This phase is expensive (uses FHE or OT) but can be done in advance.
2. **Online phase:** once inputs are shared, evaluation uses only cheap operations — XORs, additions, and MACs for authentication. The online phase is fast enough for real-time applications.

The key insight: most of the cryptographic cost is paid in preprocessing, which is amortized over many computations. For repeated computations (e.g., daily auctions, federated learning rounds), this is a huge win.

## Security under composition: UC in practice

The **Universal Composability (UC)** framework ensures protocols remain secure when composed with arbitrary other protocols. However, most practical MPC protocols are proven secure only in the **standalone model** — they assume the protocol runs in isolation. UC-secure MPC protocols exist (e.g., based on commitment schemes and zero-knowledge proofs) but are more complex and less efficient.

A common compromise: prove standalone security, then argue informally that the protocol's use in context preserves security. This is less rigorous but often sufficient for deployments where the MPC protocol is the only cryptographic component.

## Privacy-preserving machine learning

MPC and FHE are being applied to machine learning in two ways:

- **Secure inference:** a client sends encrypted data; the server computes on it without learning the input. FHE schemes like CKKS and TFHE are used; overhead is 10–100×.
- **Secure training:** multiple parties jointly train a model without sharing data. MPC-based secure aggregation (e.g., in federated learning) is deployed; FHE-based training is research-stage.
- **zkML:** prove that a model produced a certain output without revealing the model or input — useful for verifiable AI.

## Exercises (continued)

5. Describe the OT extension protocol: how does it use $O(\lambda)$ base OTs to generate $n$ OTs? (hint: use symmetric-key encryption with correlated randomness).
6. Explain why preprocessing-based MPC (SPDZ) is faster than online-only protocols for repeated computations (hint: the expensive cryptographic operations are amortized).
7. Compare information-theoretic and computational security: give an example where information-theoretic security is possible (hint: honest-majority secret sharing) and one where it is not (hint: dishonest-majority or no correlated randomness).
8. Describe how UC security differs from standalone security and why it matters for composing MPC protocols.

## Further reading (continued)

- Ishai, Kilian, Nissim, Petrank, "Extending oblivious transfers efficiently" (CRYPTO 2003) — OT extension.
- Damgård, Pastro, Smart, Zakarias, "Multiparty computation from somewhat homomorphic encryption" (CRYPTO 2012) — SPDZ.
- Wysteria, MP-SPDZ, SCALE-MAMBA — practical MPC frameworks.
- Mohassel & Zhang, "SecureML: A system for scalable privacy-preserving machine learning" — MPC for ML.
- Juvekar, Vaikuntanathan, Chandrakasan, "GAZELLE: A low latency framework for secure neural network inference" — hybrid MPC/FHE for NN.

## Synthesis (continued)

The trajectory of secure computation is toward **practicality**: preprocessing, OT extension, and hardware acceleration are closing the gap between theory and deployment. The most impactful near-term applications are privacy-preserving ML (secure inference and training), regulatory compliance (GDPR-compliant data sharing), and verifiable computation (ZK proofs for AI and blockchain). The field's deepest open problems — malicious security at scale, FHE performance, and post-quantum MPC — are engineering challenges as much as theoretical ones, and progress on any front will unlock new applications.

## Key takeaways

Secure computation rests on three pillars: secret sharing for information-theoretic privacy, garbled circuits and OT for two-party computation, and homomorphic encryption or ZK proofs for non-interactive or verifiable computation. The security model — semi-honest vs. malicious, honest vs. dishonest majority — determines which primitives suffice and at what cost. Modern protocols achieve practicality through preprocessing and OT extension, but the gap between semi-honest and malicious security, and between classical and post-quantum assumptions, remains the central open challenge. The field's deepest open problems — malicious security at scale, FHE performance, and post-quantum MPC — are engineering challenges as much as theoretical ones, and progress on any front will unlock new applications. As privacy regulations tighten and data sharing becomes more valuable, MPC and its cousins will move from niche deployments to mainstream infrastructure.
