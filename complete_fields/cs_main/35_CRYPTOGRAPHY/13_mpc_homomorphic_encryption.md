---
id: cr-013
title: "Secure Multiparty Computation and Homomorphic Encryption"
domain: cryptography
subdomain: advanced_primitives
abstract: "Advanced cryptographic primitives: secure multiparty computation (MPC) — garbled circuits, secret sharing, GMW/BGW protocols; homomorphic encryption — somewhat (SWHE), leveled, and fully homomorphic (FHE) with BFV/CKKS schemes; and their applications in privacy-preserving computation."
keywords: [MPC, multiparty computation, homomorphic encryption, FHE, garbled circuits, secret sharing, BFV, CKKS, BGW]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Yao 1986 garbled circuits", "BGW 1988, GMW 1987 MPC", "Gentry 2009 FHE breakthrough", "Cheon et al. CKKS", "Fan-Vercauteren BFV"]
evidence_class: mathematically_proven
related: [cr-010, cr-012]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/13_mpc_homomorphic_encryption.md
document_type: document
last_reviewed: 2026-11-25
---

# Secure Multiparty Computation and Homomorphic Encryption

These primitives enable computation on encrypted or distributed data — parties can compute on data they cannot see, or multiple parties can jointly compute without revealing inputs.







## 1. Secure Multiparty Computation (MPC)

MPC allows n parties to jointly compute a function f(x₁,...,xₙ) without learning each other's inputs.

### 1.1 Yao's Garbled Circuits (1986)

For two-party computation:

- **Garbling**: one party (garbler) encrypts each wire's value with random keys — circuit gates become encrypted truth tables.
- **Evaluation**: other party (evaluator) obtains input keys via oblivious transfer, evaluates circuit gate by gate — learns only output.
- **Security**: semi-honest model (honest-but-curious parties follow protocol) — malicious security requires additional techniques.
- **Use case**: private set intersection, auctions, secure two-party computation.

### 1.2 Secret Sharing

Shamir's secret sharing (1979): split secret s into n shares such that any k shares reconstruct s, fewer reveal nothing.

- **(k,n)-threshold**: polynomial evaluation at points — Lagrange interpolation reconstructs.
- **Additive sharing**: s = s₁ + s₂ + ... + sₙ mod p — each party holds random share.
- **Use in MPC**: distribute computation across parties — each computes on shares without knowing actual values.

### 1.3 BGW Protocol (1988)

Information-theoretic MPC for honest majority:

- **Model**: n parties, up to t < n/2 corrupted — perfectly secure (no computational assumptions).
- **Technique**: Shamir secret sharing + polynomial arithmetic — addition is local, multiplication requires interaction.
- **Limitation**: requires honest majority — 2-party computation needs different approach.

### 1.4 GMW Protocol (1987)

Computationally secure MPC:

- **Model**: any number of corrupted parties — relies on cryptographic assumptions (OT, commitments).
- **Technique**: Boolean circuit evaluation with oblivious transfer for AND gates.
- **Use case**: large-scale MPC — hundreds of parties possible.

### 1.5 Modern MPC Frameworks

- **ABY, SCALE-MAMBA, MP-SPDZ**: frameworks for mixed-protocol MPC.
- **MP-SPDZ**: supports BGW, GMW, SPDZ protocols — ring/arithmetic computation.
- **MPC in production**: Danish sugar beet auction (2008), Boston hospital union (2016), financial compliance (partially homomorphic).

## 2. Homomorphic Encryption (HE)

HE allows computation on encrypted data without decryption.

### 2.1 Partially Homomorphic (PHE)

- **RSA**: multiplicatively homomorphic — E(a)·E(b) = E(a·b) — limited use.
- **Paillier**: additively homomorphic — E(a)·E(b) = E(a+b) — used in voting, auctions.

### 2.2 Somewhat Homomorphic (SWHE)

Limited number of operations before noise overwhelms — Gentry's 2009 breakthrough showed bootstrapping enables unlimited operations:

- **Bootstrapping**: homomorphically evaluate decryption circuit to refresh ciphertext — the key insight enabling FHE.

### 2.3 Fully Homomorphic Encryption (FHE)

Unlimited computation on encrypted data:

- **Gentry's scheme**: ideal lattice-based — first FHE (2009) — extremely slow.
- **BFV/BGV** (Fan-Vercauteren, Brakerski-Gentry-Vaikuntanathan): Ring-LWE based — integer arithmetic, leveled FHE (depth-limited without bootstrapping).
- **CKKS** (Cheon-Kim-Kim-Song): approximate arithmetic — floating-point-like, ideal for ML/analytics; used in privacy-preserving ML.
- **TFHE** (Chillotti et al.): fast bootstrapping — gate-by-gate evaluation, excellent for boolean circuits.
- **Performance**: still slow — seconds to minutes per operation vs. microseconds plaintext — practical for specific use cases (encrypted databases, private ML inference).

## 3. Applications

### MPC applications

- **Private set intersection**: find common contacts without revealing full lists — WhatsApp contact discovery.
- **Secure auctions**: bid without revealing until winner determined.
- **Joint analytics**: companies compute aggregate statistics without sharing raw data.
- **Private ML**: train models on distributed data without centralizing — medical research across hospitals.

### FHE applications

- **Encrypted databases**: query encrypted data — CryptDB (limited), opaque systems.
- **Private ML inference**: model on encrypted data — medical diagnosis, financial scoring.
- **Regulatory compliance**: GDPR "compute without access" — process personal data without seeing it.
- **Blockchain**: private smart contracts — compute on encrypted state.

## 4. Current State and Challenges

- **MPC**: production-ready for specific applications — 2-party and small-n computations; performance overhead 10-100×.
- **FHE**: research-to-production transition — Microsoft SEAL, IBM HELib, OpenFHE libraries; still 100-1000× slower than plaintext.
- **Hybrid approaches**: MPC + FHE, MPC + ZK proofs — combining strengths.
- **Standardization**: NIST working on PQC + advanced crypto standards — FHE/MPC not yet standardized.

## 5. Summary

MPC enables joint computation without revealing inputs — garbled circuits (Yao), secret sharing (Shamir), BGW/GMW protocols provide information-theoretic or computational security. Homomorphic encryption enables computation on encrypted data — PHE for limited operations, SWHE for bounded depth, FHE (BFV/CKKS/TFHE) for arbitrary computation at significant performance cost. Both are maturing from research to production for privacy-preserving analytics, ML, and compliance applications.

## 6. MPC Formal Foundations

**Security definitions.** MPC protocols are analyzed in two adversary models:

- *Semi-honest (honest-but-curious):* parties follow the protocol but try to learn extra information from their view (inputs, messages, outputs). Most protocols achieve semi-honest security first; malicious security is strictly harder.
- *Malicious:* corrupted parties deviate arbitrarily — send wrong messages, abort selectively, collude. Malicious-secure protocols need zero-knowledge proofs of correct behavior, commitment schemes, and message authentication on every round.

The security guarantee is *input privacy*: the adversary's view can be simulated given only its own inputs and the output — it learns nothing about honest parties' inputs beyond what the function output reveals.

**The simulation paradigm.** A protocol is secure if for every adversary A there exists a simulator S that, given only the corrupted parties' inputs and f(x), produces a view indistinguishable from the real execution. This is the same real-vs-ideal framework as zero-knowledge proofs — MPC is essentially "ZK in reverse" (hide inputs rather than prove statements).

**Function secret sharing (FSS).** A modern primitive underlying fast MPC: the function f is split into shares f₁,…,fₙ such that f(x) = ⊕ fᵢ(Dᵢ(x)) where each party holds a different "description" Dᵢ of f. Enables garbled-circuit-free evaluation for specific function classes (e.g., AES, comparison) — the basis of several production frameworks.

## 7. Secret Sharing Worked Example

Shamir's (k,n) scheme over prime field 𝔽_p:

1. To share secret s ∈ 𝔽_p: pick random polynomial f(x) = s + a₁x + a₂x² + … + a_{k−1}x^{k−1} with aᵢ uniform in 𝔽_p.
2. Give party Pᵢ the share (i, f(i)).
3. Any k shares determine f uniquely via Lagrange interpolation: f(0) = Σᵢ f(i) · Lᵢ(0) where Lᵢ(0) = Π_{j≠i} (0 − j)/(i − j) mod p = s.

**Worked numbers.** p = 17, s = 7, k = 2, n = 5. Choose f(x) = 7 + 4x. Shares: f(1)=11, f(2)=15, f(3)=2, f(4)=6, f(5)=10. Any single share reveals nothing (each value is equally likely for any s). Given shares (2,15) and (4,6): slope a₁ = (6−15)/(4−2) = −9/2 = −9·9 = −81 ≡ 2 mod 17... let me redo: −9·(2⁻¹=9) = −81 ≡ −81 + 85 = 4 mod 17. So a₁ = 4, s = 15 − 4·2 = 7. ✓

**Why k−1 shares leak nothing.** For any guess s' there exists a degree-(k−1) polynomial through s' and the k−1 observed points — all secrets are equally consistent with the view, giving perfect secrecy.

**Additive sharing** is the k=2 special case in disguise: s = s₁ + s₂ mod p with s₁ uniform — used for fast arithmetic because addition of shares is local: [x] + [y] = [x+y] share-wise with no interaction. Multiplication requires interaction: parties exchange masked values, multiply, and recombine — this is the BGW insight.

## 8. MPC Protocols Compared

| Protocol | Adversary | Setup | Round complexity | Use case |
|---|---|---|---|---|
| Yao garbled circuits | Semi-honest→malicious via OT+ZK | None | ~1 round online | 2-party functions |
| BGW | Honest majority t < n/2 | none (information-theoretic) | O(depth) | Small honest groups |
| GMW | Any t < n | OT setup | O(depth·log) | Large n, computational |
| SPDZ | Any t < n | correlated randomness/PRA | Constant-ish amortized | Arithmetic circuits, finance |
| BMR/WRK | Malicious | setup phase | — | Practical 2-party+ |

**SPDZ** (Damgård et al.) uses preprocessed correlated randomness (beaver triples, distributed zero-knowledge proofs of multiplication correctness) so the online phase is nearly interaction-free — dominant in financial MPC deployments where the same parties compute repeatedly.

**OT extension.** Oblivious transfer — sender has (m₀, m₁), receiver learns m_b for choice bit b without sender learning b — is the workhorse primitive. Naive OT costs public-key ops per instance; OT extension (Ishai–Kushilevitz–Ostrovsky–Sahai) amortizes ~128 base-OTs into millions of OT instances via hashing — this is what makes GMW-style protocols practical at scale.

## 9. Homomorphic Encryption Schemes in Depth

### 9.1 BFV/BGV — exact integer arithmetic

Ring-LWE based; plaintext space is a polynomial ring modulo t. Ciphertexts are pairs (c₀, c₁) with c₀ + c₁·s ≈ m + e structure; homomorphic addition is component-wise, multiplication requires relinearization (key switching) to keep ciphertext size constant. "Leveled" FHE: precompute evaluation keys for a fixed multiplicative depth — no bootstrapping needed if the circuit fits the level budget. Standard for exact arithmetic: database queries, financial computation, private set operations.

### 9.2 CKKS — approximate arithmetic

Encodes real/complex vectors scaled by Δ ≈ 2^40; ciphertexts decrypt to approximations with relative error ~2^{-precision}. Rescaling after each multiplication controls noise growth. Purpose-built for ML: encrypted matrix multiplication (the dominant HE workload) maps directly onto CKKS SIMD slots — a single ciphertext packs thousands of values via SIMD encoding. Used in privacy-preserving ML inference products.

### 9.3 TFHE — fast gate-by-gate

Each ciphertext encrypts one bit; bootstrapping refreshes a ciphertext in ~13ms (historical figure; modern variants faster), enabling arbitrary boolean circuits evaluated gate-by-gate. Excellent for control-flow-heavy programs (decision trees, comparisons) where BFV/CKKS leveled approaches need impractical depth. Programmers write boolean circuits rather than arithmetic — a different programming model.

### 9.4 FHE performance reality

Even optimized implementations remain 100–1000× slower than plaintext for general workloads:

- BFV/CKKS matrix-vector multiply on encrypted data: seconds–minutes for modest sizes vs. microseconds plaintext.
- TFHE bootstrapped gate: ~10ms vs. <1ns plaintext.
- Mitigations: SIMD batching (amortize across thousands of values), hybrid FHE+MPC (MPC handles nonlinear ops), GPU acceleration, algorithmic redesign (arithmetic over smaller plaintext spaces).

**Parameters.** Security level ~128-bit post-quantum requires ring dimension n ≈ 2^14–2^16 depending on scheme and error rate; ciphertext sizes ~MB for BFV/CKKS, ~100B for TFHE. Bootstrapping keys are large (~GBs for CKKS) — a real deployment constraint.

## 10. Hybrid Constructions

Production privacy systems increasingly combine primitives:

- **MPC + FHE:** parties secret-share inputs; FHE evaluates the nonlinear parts; MPC handles the rest — used in some encrypted-analytics products.
- **MPC + ZK:** MPC proves correct computation; ZK compresses the proof — emerging pattern for auditable computation.
- **FHE + ZK:** FHE computes on encrypted data; ZK proves the FHE evaluation was correct — verifiable private computation.
- **MPC + differential privacy:** MPC provides cryptographic privacy among parties; DP provides statistical privacy in outputs — complementary guarantees for data collaborations.

## 11. Applications in Depth

**Private set intersection (PSI).** Two parties hold sets A, B and want A ∩ B without revealing the rest. The simplest protocol: Alice sends a Bloom-filter or polynomial-encoding of her set; Bob evaluates and returns encrypted membership bits; PSI completes in one or two rounds with cost linear in set size. Deployed at scale: WhatsApp's contact discovery uses a PSI variant so the server learns only the intersection size, not the contact lists. Password breach checking (HaveIBeenPwned's k-anonymity model is a weaker alternative) uses PSI to check passwords against breach corpora without sending the password.

**Private auctions and mechanism design.** Sealed-bid auctions via MPC: bids are secret-shared; the auction logic (find max, compute payments) runs on shares; only the outcome is revealed. The Danish sugar beet auction (2008) was the landmark deployment — thousands of farmers submitted encrypted bids processed by MPC, proving mechanism-design privacy is practical for real markets. Subsequent work extends to combinatorial auctions and spectrum allocation.

**Financial compliance.** Banks must compute aggregate risk metrics (e.g., total exposure to a counterparty) without sharing individual positions — regulation both requires the aggregate and forbids the disclosure. MPC enables exactly this: each bank secret-shares its position; the computation runs across the consortium; only the aggregate is published. Several production systems serve this niche.

**Private ML training and inference.** Two distinct problems: (a) *training* — federated learning keeps data local but leaks via gradients; MPC-secured aggregation or DP-SGD closes the gap; (b) *inference* — a hospital encrypts a patient's data (FHE/CKKS) or secret-shares it (MPC), a model provider evaluates without seeing plaintext. CKKS-based encrypted inference on ResNet-scale models takes minutes per image — usable for batch analytics, still too slow for interactive diagnosis.

**Genomic and medical data.** The iDASH competitions benchmarked privacy-preserving genomic analysis: computing SNP distances, disease-risk scores, and variant matching on encrypted genomes. FHE and MPC both demonstrated feasibility; hybrid approaches won several tracks.

**The trust-model spectrum.** Choosing between MPC and FHE is fundamentally a trust-model decision. MPC requires parties to be online simultaneously and to run the protocol honestly enough to follow messages (malicious security handles deviation at cost); FHE requires no interaction after key distribution but concentrates trust in the key holder — whoever holds the secret key can decrypt everything. For data-at-rest analytics where the data owner must retain sole decryption capability, FHE's non-interactivity is decisive; for multi-party joint computation where no single party should hold a master key, MPC's distributed trust is decisive. Modern systems increasingly blur this line: threshold-FHE distributes the secret key across parties, and client-server MPC lets a data owner compute with a service provider without either trusting the other completely.

## 12. Limitations and Open Problems

- **MPC requires interaction.** Unlike FHE (non-interactive after key setup), MPC needs multiple rounds — latency-bound over WAN; suitable for scheduled batch jobs, less so for interactive services.
- **MPC setup costs.** Some protocols need correlated-randomness preprocessing or setup ceremonies; "setup-free" protocols exist but pay online cost.
- **FHE key management.** Bootstrapping keys are huge; key switching keys multiply ciphertext sizes; key rotation and revocation are unsolved at scale.
- **No standardization.** Unlike AES or TLS, no FIPS/NIST standard exists for FHE or MPC — implementations are library-specific (Microsoft SEAL, OpenFHE, TFHE-rs, MP-SPDZ, SCALE-MAMBA). Interoperability is nascent.
- **Auditing paradox.** MPC/FHE prove computation happened correctly but reveal nothing about *what* was computed unless the function is public — combining with ZK proofs (public function, private inputs) resolves this and is an active design pattern.
- **Quantum doesn't help or hurt much.** Both MPC and FHE rely on lattice/RLWE-type assumptions in their post-quantum variants — quantum computers threaten classical DDH-based protocols (GMW over DDH) but not the lattice-based constructions.

## 13. A Concrete FHE Walkthrough (BFV-style)

To make the abstract concrete, trace leveled BFV on tiny parameters: plaintext modulus t = 8, ciphertext modulus q ≈ 2^20, ring R = ℤ_q[x]/(x^4 + 1) (toy dimension).

1. **KeyGen:** secret s ← small polynomial (coefficients in {−1,0,1}); public key pk = (b = −a·s + e mod q, a) for uniform a and small e — an RLWE sample.
2. **Encrypt(m):** sample u, e₁, e₂ small; ciphertext c = (c₀, c₁) = (b·u + e₁ + Δ·m, a·u + e₂) mod q where Δ = ⌊q/t⌋ scales the plaintext into ciphertext space.
3. **Decrypt:** m̃ = ⌊(c₀ + c₁·s) / Δ⌉ mod t — the RLWE error terms stay small enough that rounding recovers m exactly.
4. **Homomorphic add:** c_add = (c₀ + c'₀, c₁ + c'₁) — errors add; capacity for ~log(q/t) additions before noise threatens correctness.
5. **Homomorphic multiply:** tensor then relinearize with evaluation key evk = RLWE encryption of s² under s — ciphertext size returns to 2 components; noise grows quadratically → noise budget consumed faster; this is why multiplicative depth is the scarce resource.

Each ciphertext operation adds Gaussian-ish noise; the leveled scheme precomputes evk for a fixed depth D and fails (decrypts wrong) if the circuit exceeds it — bootstrapping exists precisely to reset this budget at ~1000× the cost of a normal operation.

## 14. Exercises

1. With p = 101, k = 3, reconstruct secret s from shares at x = 1, 3, 4 using Lagrange interpolation — show each step.
2. In BGW, explain why multiplication of two shared values requires interaction but addition does not — what does each party learn if they skip the resharing step?
3. Design an OT-based AND gate for GMW: given shared bits [a], [b] as OT queries, show how parties obtain [a∧b] without learning a or b.
4. For CKKS, explain why SIMD encoding packs ~N/2 complex values per ciphertext and how it changes the cost model vs. naive per-value encryption.
5. A hospital consortium wants to compute a national disease-risk model without sharing patient records. Compare FHE-only, MPC-only, and hybrid designs on trust assumptions, performance, and auditability.
6. Estimate the FHE depth budget for computing ReLU(x) = max(0,x) in CKKS vs. a polynomial approximation — why do practical FHE-ML systems prefer polynomial activations?
7. In the toy BFV walkthrough above, suppose two multiplications consume 60% of the noise budget and additions consume 5% each. Compute the maximum circuit depth before decryption fails, assuming budget resets only via bootstrapping.
8. Explain why MPC protocols based on DDH (like classic GMW) are quantum-vulnerable while BGW over 𝔽_p with honest majority is not — what assumption does each rely on?

## 15. Further Reading

- Yao, *How to generate and exchange secrets* (FOCS 1986) — garbled circuits.
- Goldreich, Micali, Wigderson, *How to play any mental game* (STOC 1987) — GMW.
- Ben-Or, Goldwasser, Wigderson, *Completeness theorems for non-cryptographic fault-tolerant distributed computation* (STOC 1988) — BGW.
- Damgård, Pastro, Smart, Yakoubov, *Efficient protocols for set intersection and pattern matching with security from DL* — SPDZ lineage.
- Gentry, *A fully homomorphic encryption scheme* (STOC 2009) — the FHE breakthrough.
- Chillotti et al., *TFHE: fast fully homomorphic encryption over the torus*; Cheon et al., *Homomorphic encryption for arithmetic of approximate numbers* (CKKS); Fan–Vercauteren BFV.
- Catrina & Saxena, *Secure computation* — practical MPC textbook; the MP-SPDZ documentation for hands-on protocol experimentation.
