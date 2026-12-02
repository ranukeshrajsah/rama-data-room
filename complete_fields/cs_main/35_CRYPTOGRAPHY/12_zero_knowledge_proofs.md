---
id: cr-012
title: "Zero-Knowledge Proofs and Succinct Arguments"
domain: cryptography
subdomain: zero_knowledge
abstract: "Zero-knowledge proof systems: interactive proof basics, Sigma protocols, non-interactive proofs via Fiat-Shamir, zk-SNARKs (Groth16, PLONK), zk-STARKs, Bulletproofs, recursive proofs, and applications in blockchain, privacy, and verifiable computation."
keywords: [zero-knowledge, zk-SNARK, zk-STARK, Sigma protocol, Bulletproofs, PLONK, Groth16, proof system]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Goldwasser-Micali-Rackoff 1985", "Groth16 paper", "Ben-Sasson et al. STARKs", "Bunz et al. Bulletproofs", "Zcash protocol spec"]
evidence_class: mathematically_proven
related: [cr-009, cr-013]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/12_zero_knowledge_proofs.md
document_type: document
last_reviewed: 2026-11-25
---

# Zero-Knowledge Proofs

Zero-knowledge proofs (ZKPs) allow one party (prover) to convince another (verifier) that a statement is true without revealing any information beyond the statement's truth. They enable privacy-preserving verification — prove you know a password without revealing it, prove transaction validity without revealing amounts.

## 1. Interactive Proofs

A proof system for language L: prover P and verifier V interact; V accepts iff statement x ∈ L.

- **Completeness**: honest prover convinces honest verifier.
- **Soundness**: cheating prover convinces verifier with negligible probability.
- **Zero-knowledge**: verifier learns nothing beyond x ∈ L — simulated transcript indistinguishable.

**Example**: graph 3-coloring — prover commits to coloring, verifier challenges random edges; soundness error 1/2 per round; repeat n times for negligible error.

## 2. Sigma Protocols

Three-move protocols: commitment → challenge → response — the foundation of non-interactive ZK:

- **Schnorr identification**: prove knowledge of discrete log — commit to random r, respond to challenge c with s = r + cx.
- **Fiat-Shamir transform**: replace verifier's random challenge with hash of commitment + statement — makes protocol non-interactive (in ROM).
- **Applications**: signature schemes (Schnorr, EdDSA), identification, coin flipping.

## 3. zk-SNARKs (Succinct Non-interactive Arguments of Knowledge)

SNARKs prove arbitrary computation correctness with:

- **Succinct**: proof size and verification time independent of computation size — constant size (~200 bytes for Groth16).
- **Non-interactive**: single message — no verifier interaction.
- **Argument of knowledge**: extractor can recover witness — needed for applications.
- **Setup**: requires trusted setup (common reference string) — toxic waste must be destroyed.

### 3.1 Groth16

The dominant SNARK (used in Zcash, Tornado Cash):

- **Quadratic arithmetic programs (QAP)**: arithmetic circuits → polynomial constraints.
- **Pairing-based**: verification uses bilinear pairings on elliptic curves (BLS12-381, BN254).
- **Proof size**: ~128-256 bytes; verification ~1-3 pairings — extremely fast.
- **Trusted setup**: circuit-specific — powers of tau ceremony for Zcash.

### 3.2 PLONK

Universal SNARK (2020):

- **Universal setup**: one setup for all circuits in a "universe" — no per-circuit ceremony.
- **Polynomial commitment**: KZG — smaller proofs than Groth16 variants.
- **Used in**: zkSync, Polygon zkEVM, Filecoin.

### 3.3 Halo2, Nova, folding schemes

Recursive proof composition — prove proofs without trusted setup:

- **Nova**: folding scheme — incrementally fold proofs, no trusted setup.
- **Halo2**: recursive SNARK — Zcash's next-gen, no trusted setup.

## 4. zk-STARKs (Scalable Transparent Arguments of Knowledge)

STARKs (Ben-Sasson et al. 2018) — transparent (no trusted setup), post-quantum:

- **Hash-based**: security relies only on hash function — quantum-resistant.
- **Larger proofs**: ~100KB-1MB (vs. SNARK's ~200 bytes) — but still practical.
- **Transparent**: no setup ceremony — anyone can verify.
- **Scalable**: prover time near-linear, verifier polylogarithmic.
- **Used in**: StarkNet, StarkWare, Polygon Miden.

## 5. Bulletproofs

Compact range proofs (2018):

- **Log-size proofs**: ~700 bytes for range proofs — prove value in range without revealing it.
- **No trusted setup**: based on discrete log — post-quantum insecure (unlike STARKs).
- **Applications**: confidential transactions (Monero uses Bulletproofs+).

## 6. Applications

- **Blockchain privacy**: Zcash (Groth16/Sapling), Tornado Cash (Groth16), Monero (Bulletproofs+RingCT).
- **Scalable computation**: zk-rollups — Ethereum L2s (zkSync, StarkNet, Polygon zkEVM) prove transaction validity off-chain, verify on-chain.
- **Identity**: prove age, citizenship, credentials without revealing details — self-sovereign identity.
- **Verifiable computation**: prove ML inference, data processing correctness — trusted computing alternative.
- **Authentication**: passwordless login — prove password knowledge without sending it.

## 7. Security Considerations

- **Trusted setup risk**: SNARK setups require destroying "toxic waste" — compromise breaks soundness; multi-party ceremonies mitigate (Zcash powers of tau, Hermez ceremony).
- **Circuit bugs**: incorrect circuits prove wrong statements — audit critical; Zcash's Sprout vulnerability (2019) found post-launch.
- **Side channels**: proof generation timing/memory — constant-time required for witness privacy.
- **Quantum**: SNARKs using pairings are quantum-vulnerable; STARKs are quantum-resistant.

## 8. Summary

Zero-knowledge proofs enable privacy-preserving verification. Interactive proofs (Sigma protocols) became non-interactive via Fiat-Shamir. zk-SNARKs (Groth16, PLONK) offer succinct proofs with trusted setup; zk-STARKs offer transparent, post-quantum proofs at larger size; Bulletproofs provide compact range proofs. Applications span blockchain privacy, scalable computation (zk-rollups), identity, and verifiable computation. Circuit correctness and setup security are the critical implementation concerns.

## 9. Formal Foundations

**Interactive proof system.** For language L, a pair of probabilistic polynomial-time algorithms (P, V) is an interactive proof if:

- *Completeness:* for x ∈ L, honest P makes V accept with probability ≥ 2/3 (amplifiable to 1 − 2^{-k} by repetition).
- *Soundness:* for x ∉ L, no cheating P* makes V accept with probability ≤ 1/3 (again amplifiable).
- *Zero-knowledge:* for x ∈ L there exists a simulator S that produces transcripts indistinguishable from real ones given only x — the verifier learns nothing beyond membership.

**Arguments vs. proofs.** An *argument* relaxes soundness to hold only against polynomial-time provers — sufficient for all cryptographic uses and what SNARKs actually are. Statistical vs. computational ZK distinguishes whether the simulation is information-theoretic or relies on assumptions.

**Succinctness.** A proof is *succinct* if proof size and verifier time are polylogarithmic (or constant) in the statement size |x|. This is the property that makes on-chain verification feasible: a zk-rollup proving millions of transactions produces a proof verifiable in milliseconds regardless of batch size.

**The random oracle model (ROM).** Fiat-Shamir replaces interaction with hashing, but security proofs assume the hash behaves like a random oracle — a heuristic that has held up in practice but is not a standard-model guarantee. The quantum random oracle model (QROM) is the current frontier for post-quantum ZK analysis.

## 10. Sigma Protocols: The Schnorr Example

Schnorr identification proves knowledge of x such that y = g^x mod p without revealing x:

1. **Commitment:** prover picks random r, sends t = g^r mod p.
2. **Challenge:** verifier sends random c ∈ ℤ_q.
3. **Response:** prover sends s = r + c·x mod q.

Verifier checks g^s = t · y^c mod p — since g^{r + cx} = g^r · (g^x)^c = t·y^c.

**Special soundness:** two accepting transcripts (t, c₁, s₁) and (t, c₂, s₂) with c₁ ≠ c₂ yield x = (s₁ − s₂)/(c₁ − c₂) mod q — an extractor recovers the witness, which is what makes it a *proof of knowledge* rather than mere proof.

**Honest-verifier ZK:** simulator picks s, c randomly, sets t = g^s · y^{-c} — the transcript distribution is identical to real ones, so the verifier learns nothing. For public-coin protocols this extends to full ZK via rewinding techniques.

**Fiat-Shamir:** set c = H(statement, commitment) — the prover computes the challenge itself. Security intuition: the prover cannot predict c before fixing t, so cannot cheat; formally proven in ROM. This transform is what turns Schnorr into a signature scheme (the response s plus commitment-derived data becomes the signature) and underlies every practical SNARK.

## 11. From Circuits to SNARKs: The QAP Pipeline

zk-SNARKs prove statements of the form "witness w satisfies circuit C on public input x." The compilation pipeline:

1. **Arithmetic circuit:** express computation as addition/multiplication gates over a field (typically BN254's scalar field).
2. **R1CS (rank-1 constraint systems):** each gate becomes a constraint ⟨a, w⟩ · ⟨b, w⟩ = ⟨c, w⟩ — a bilinear relation on the witness vector.
3. **QAP:** encode each constraint as polynomial identity A(x)·B(x) = C(x) at roots of a vanishing polynomial Z(x) — a single polynomial equation of degree ~3n.
4. **Polynomial commitment / pairing check:** the prover commits to polynomials representing the witness; the verifier checks the QAP identity via pairings without seeing the polynomials — Groth16 reduces verification to 3 pairings and ~500 field multiplications, constant regardless of circuit size.

**Trusted setup, concretely.** The setup produces a CRS (common reference string) containing powers g^{α^i}, g^{α^i·β}, g^{α^i·γ}, … for toxic waste α, β, γ, δ. If any participant retains α, they can forge proofs for false statements. Multi-party ceremonies (Zcash's powers-of-tau: thousands of participants each contribute entropy and destroy their share) ensure security unless *all* participants collude — the Zcash ceremony involved ~90 contributors and is the largest MPC ceremony run.

**PLONK's improvement.** PLONK uses a universal trusted setup (one CRS works for all circuits in a "universe") plus a custom-gate mechanism — the permutation argument (grand product / copy constraints) handles wiring generically. This is why zkSync and Polygon chose PLONK-lineage systems: deploying a new circuit requires no new ceremony.

## 12. STARKs: FRI and Transparency

zk-STARKs replace pairings with hash-based polynomial commitment via the **FRI protocol** (Fast Reed–Solomon Interactive Oracle Proofs):

1. Prover commits to polynomial f by sending Merkle root of its evaluations on a large domain.
2. Verifier samples random points; prover opens f at those points.
3. Prover folds f into a lower-degree polynomial g(x) = f_even(x²) + x·f_odd(x²) (the "folding" step); repeat O(log d) times until degree 1.
4. Verifier checks consistency between layers — each layer's commitment is a hash, so tampering requires finding hash collisions.

Because security rests only on collision resistance of the hash (SHA-256/KECCAK/Blake), STARKs are post-quantum (Grover still leaves ~128-bit security for 256-bit hashes) and fully transparent — no CRS at all. Costs: proofs ~100KB–1MB (vs. ~200B for Groth16) and prover time higher, though still near-linear. Interactive versions need ~log-log rounds; the non-interactive version uses Fiat-Shamir.

## 13. Bulletproofs and Range Proofs

Confidential transactions need to prove "amount a ∈ [0, 2^n)" without revealing a. Bulletproofs (Bünz et al., 2018) achieve this in O(log n) size — ~700 bytes for 64-bit ranges — using:

- **Pedersen commitments:** commit to vector (a₀,…,a₆₃) bits; prove each is 0/1 via inner-product arguments.
- **Inner product argument:** recursive halving proof that ⟨l, r⟩ equals claimed value — logarithmic size via folding commitments.
- **No trusted setup:** security from discrete log — quantum-vulnerable, which is why Monero's Bulletproofs+ remains classical-security only.

The technique generalizes: Bulletproofs-style inner-product arguments appear inside newer transparent proof systems and in look-up argument constructions.

## 14. Comparison Table

| System | Setup | Proof size | Verify time | Post-quantum | Family |
|---|---|---|---|---|---|
| Groth16 | Per-circuit trusted | ~128–256 B | ~3 pairings (µs) | No | SNARK |
| PLONK | Universal trusted | ~400 B–1 KB | ~ms | No | SNARK |
| STARK (ethSTARK) | None | ~100 KB–1 MB | ~ms | Yes | Transparent |
| Bulletproofs | None | ~700 B (range) | ~ms | No | Argument |
| Nova/Halo2 | None (recursive) | ~KBs | ~ms | No/partial | Folding |

## 15. Security Failure Modes

- **Toxic waste:** any retained setup trapdoor → universal forgery. Mitigated by MPC ceremonies; catastrophic if compromised (Zcash's original Sprout counter bug was different but equally instructive).
- **Circuit bugs:** the proof system faithfully proves *whatever the circuit encodes* — a buggy circuit proves a buggy statement. Auditing circuits (circom, halo2 gadgets) is as critical as auditing the crypto. Tornado Cash's fixed-denomination circuits were simple enough to audit; general-purpose zk-VM circuits are enormously complex.
- **Fiat-Shamir edge cases:** hashing the wrong transcript components (missing public inputs, wrong challenge derivation) breaks soundness — the "Fiat-Shamir with bugs" class of vulnerabilities.
- **Verifier bugs:** accepting malformed proofs, missing subgroup checks on pairing inputs (subgroup confinement attacks on BN254/G1), incorrect challenge scalar ranges.
- **Side channels in proving:** witness-dependent timing/memory leaks the secret input — constant-time provers are an active research area; most production provers are not constant-time.
- **Quantum transition:** all pairing-based SNARKs fall to Shor; STARKs and hash-based systems are the quantum-ready options.

## 15a. A Worked Interactive Example: 3-Coloring

The canonical ZK example: prover claims graph G is 3-colorable without revealing the coloring.

1. Prover assigns each vertex a random permutation of colors {0,1,2} — a relabeling hides the actual coloring.
2. Prover commits to each vertex's color (in the theoretical protocol, via commitments; in practice early protocols used physical envelopes).
3. Verifier picks a random edge (u,v) and asks prover to open both endpoints' commitments.
4. Prover reveals colors; verifier checks they differ.

**Soundness analysis.** If G is not 3-colorable, any claimed coloring has a monochromatic edge. The prover must guess which edge the verifier will query — probability of success per round is at most 1 − 1/|E| of avoiding a bad edge... more precisely, if the prover commits to a fixed (invalid) coloring, at least one edge is monochromatic, and the verifier hits it with probability 1/|E|. Repeating k times drives cheating probability to (1 − 1/|E|)^k → 0. This is the template for all ZK protocols: commit, challenge on random subset, respond; soundness error shrinks exponentially in repetitions while the honest proof stays efficient.

**Why it is zero-knowledge.** The simulator, given only G (not the coloring), can fake a transcript: it guesses the verifier's edge query *before* committing (possible because the simulator controls the random tape), assigns consistent colors to that edge, and produces commitments consistent with the guess. Since the verifier's choice is random and independent, the simulated distribution is identical — the verifier cannot distinguish proof from simulation, hence learns nothing.

## 15b. Proof Composition and Advanced Machinery

- **Sumcheck protocol** (Lund–Fortnow–Karloff–Nisan): the workhorse inside most modern SNARKs — proves a multilinear polynomial sums to a claimed value via O(log n) rounds of univariate sum-checks. PLONK, Spartan, and many transparent arguments build on sumcheck + polynomial commitments.
- **Polynomial commitment schemes (PCS):** KZG (pairing-based, constant-size openings, trusted setup), FRI (hash-based, logarithmic openings, transparent), DARK (dark/grinding-based, transparent, smaller proofs). The PCS choice determines a proof system's setup and post-quantum status more than anything else.
- **Lookup arguments:** prove a committed vector's entries come from a permitted table — used in zkVMs for memory-consistency and in lookup-heavy circuits (e.g., RSA verification, bit decomposition).
- **MPC-in-the-head** (Ishai–Kushilevitz–Ostrovsky–Sahai): build ZK proofs from MPC protocols run "in the head" — the prover simulates all parties, the verifier challenges one branch. Underlies recent transparent signature schemes (e.g., the FAEST/SDitH family advancing through NIST's additional signature process) — fully post-quantum, no setup, practical signature sizes approaching lattice schemes.
- **Recursive composition:** proving "a proof is valid" inside another proof amortizes verification — Nova and Halo2 fold instances incrementally; this is how blockchain systems achieve succinct verification of long computations.

## 15c. ZK in the Broader Landscape

ZK proofs sit at the intersection of three research communities: complexity theory (interactive proofs, IP=PSPACE, MIP=NEXP), cryptography (Sigma protocols, SNARKs), and systems (zk-rollups, anonymous credentials, verifiable ML). The 2013-era explosion was catalyzed by Bitcoin's need for scalable privacy and verification; the 2020s explosion is driven by Ethereum's rollup-centric roadmap, where essentially all transaction validity proofs are ZK. Emerging frontiers include ZKML (proving correct inference of large models — computation sizes that were infeasible five years ago now fit in STARK provers), ZK identity (anonymous credentials, Semaphore-style group membership proofs deployed in Ethereum identity protocols), and ZK TLS (proving properties of HTTPS responses without revealing the response — the DECO/TLSNotary line of work).

## 15d. Historical Milestones

- **1985**: Goldwasser–Micali–Rackoff define interactive proofs and zero-knowledge — the theoretical foundation.
- **1988–1991**: Feige–Shamir, Goldreich–Micali–Wigderson — ZK for NP under standard assumptions; Blum's mental poker game shows the concept predates formalization.
- **1990s**: Okamoto, Cramer–Damgård — Sigma protocol theory; zero-knowledge proofs for specific problems (quadratic residuosity, graph isomorphism).
- **2000s**: Cramer–Damgård–Schoenmakers, Groth — pairing-based ZK; Pinocchio/Groth16 (2013–2016) make constant-size proofs practical.
- **2014**: Zerocash (Goldreich–Miers–Rasmussen) launches Zcash — first large-scale SNARK deployment; powers-of-tau ceremony.
- **2018–2019**: STARKs (Ben-Sasson et al.), Bulletproofs — transparency and setup-free alternatives mature.
- **2020–2021**: PLONK universal setup; zk-rollups on Ethereum drive SNARK adoption to industrial scale.
- **2022–**: Recursive folding schemes (Nova), zkVMs, STARK-based L2s (StarkNet), and PQ signature schemes via MPC-in-the-head signal the next generation.

## 16. Exercises

1. In Schnorr, show that given two accepting transcripts with the same commitment t and challenges c₁ ≠ c₂, one can extract x — write the algebra.
2. Explain why the simulator for Schnorr ZK must program the random oracle (or use the commitment-first ordering) — what breaks if the verifier chooses c before seeing t?
3. Estimate Groth16 proof size vs. STARK proof size for a circuit with 10⁶ constraints; explain why succinctness matters for Ethereum gas costs (~16 gas per non-zero byte).
4. A zk-rollup batch proves 1M transactions. Compute the verification cost on-chain for a Groth16-style proof vs. a STARK proof — why do rollups overwhelmingly choose SNARKs today?
5. Describe the FRI folding step algebraically for a degree-7 polynomial and show why each layer halves the degree.
6. Research the powers-of-tau ceremony: how many participants, what is "toxic waste," and what would total collusion enable?
7. A verifier accepts proofs only if the Fiat-Shamir challenge is computed as H(proof_elements || public_input). An implementation instead uses H(public_input || proof_elements). Explain why this ordering can break soundness — consider what the prover can choose after seeing partial transcript components.
8. Compare the proof-size and verification-cost trade-offs between a STARK (no setup, ~100KB proofs) and a SNARK (trusted setup, ~200B proofs) for a rollup settling 10,000 transactions per batch on Ethereum, where calldata costs dominate, verifier gas limits apply, and proof generation happens off-chain on prover hardware.

## 17. Further Reading

- Goldwasser, Micali, Rackoff, *The knowledge complexity of interactive proof systems* (1985) — the founding paper.
- Groth, *On the size of pairing-based non-interactive arguments* (EUROCRYPT 2016) — Groth16.
- Gabizon, Feldman, Zichron, *PlonK: Permutations over Lagrange-bases for Oecumenical Noninteractive arguments of Knowledge*.
- Ben-Sasson et al., *Scalable, transparent, and post-quantum secure computational integrity* (STARKs, 2018).
- Bünz et al., *Bulletproofs: Short Proofs for Confidential Transactions and More* (IEEE S&P 2018).
- The Zcash protocol specification and the original powers-of-tau ceremony writeup; StarkWare's STARK documentation; the Halo2 book for recursive proof engineering.
