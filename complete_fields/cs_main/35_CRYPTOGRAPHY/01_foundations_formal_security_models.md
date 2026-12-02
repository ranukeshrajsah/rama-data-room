---
id: cr-001
title: "Cryptographic Foundations: Formal Security Models"
domain: cryptography
subdomain: foundations
abstract: "The mathematical and formal foundations of modern cryptography: negligible functions, computational indistinguishability, security games and oracles, IND-CPA/IND-CCA confidentiality, EUF-CMA signatures, the random oracle model, standard assumptions, and the discipline of not equating 'no known attack' with security."
keywords: [security definitions, IND-CPA, EUF-CMA, negligible function, random oracle, cryptographic assumptions, security games]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Katz & Lindell — Introduction to Modern Cryptography", "Boneh & Shoup — A Graduate Course in Applied Cryptography", "Bellare & Rogaway 1993 game-based security"]
evidence_class: mathematically_proven
related: [cr-002, cr-006, cr-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/01_foundations_formal_security_models.md
document_type: document
last_reviewed: 2026-11-25
---

# Cryptographic Foundations: Formal Security Models

Modern cryptography is defined not by algorithms but by **security games**: precise mathematical statements of what an adversary can and cannot do. This treatise establishes the formal vocabulary used throughout the field.

## 1. The Computational Model

Cryptography studies **probabilistic polynomial-time (PPT) adversaries** — attackers with arbitrary computation bounded by polynomial time in the security parameter λ (typically key size). Security claims are asymptotic: an attacker's success probability must be **negligible** — smaller than 1/p(λ) for every polynomial p and sufficiently large λ.

A function f is **negligible** if for every polynomial p, f(λ) < 1/p(λ) for all sufficiently large λ. This formalizes "computationally infeasible" — no efficient algorithm can succeed.

## 2. Indistinguishability

Two distributions X_λ and Y_λ are **computationally indistinguishable** (X ≈_c Y) if no PPT distinguisher D can tell them apart with non-negligible advantage:

|Pr[D(X)=1] − Pr[D(Y)=1]| ≤ negl(λ)

This is the workhorse notion: ciphertexts are indistinguishable from random, keys look random, protocol transcripts reveal nothing.

## 3. Security Games and Oracles

Security is defined by a game between challenger C and adversary A:

- **IND-CPA** (Indistinguishability under Chosen-Plaintext Attack): A submits two plaintexts m₀, m₁; C encrypts a random one → c*; A outputs guess b'. A wins if b'=b. Secure if advantage negligible. Models passive eavesdroppers who can also inject chosen plaintexts (e.g., via known plaintext formats).

- **IND-CCA / IND-CCA2** (Adaptive Chosen Ciphertext): A gets a decryption oracle — can submit any ciphertext ≠ c* and get plaintext. Models active attackers who can observe decryption results (padding oracle scenarios). CCA2 is the standard for public-key encryption.

- **EUF-CMA** (Existential Unforgeability under Chosen-Message Attack): A gets a signing oracle — can request signatures on messages of choice; wins if it produces a valid signature on any *new* message. The standard signature security notion.

- **SUF-CMA**: strong unforgeability — also prevents forging a *different* signature on an already-signed message.

## 4. Oracle Paradigm

The adversary interacts via **oracles** — black-box interfaces simulating real capabilities:

- Encryption oracle: Enc(pk, m) → c
- Decryption oracle: Dec(sk, c) → m (or ⊥ on invalid)
- Signing oracle: Sign(sk, m) → σ
- Hash oracle: H(x) → h (random oracle model)

The adversary's queries model its real-world knowledge; the security definition bounds its success despite these queries.

## 5. The Random Oracle Model

H is modeled as a truly random function accessible via oracle — used to prove security of hash-based and Fiat-Shamir constructions.

**Caveat**: the random oracle model is an idealization — real hash functions are only *believed* to behave randomly. Security proofs in ROM don't automatically transfer to concrete hash functions. The standard model (no oracle) is preferred but harder; some schemes have standard-model proofs, most practical ones rely on ROM heuristics.

## 6. Standard Assumptions

Security proofs reduce to hardness assumptions:

- **One-way functions**: easy to compute, hard to invert — minimal assumption for most crypto.
- **Trapdoor permutations**: RSA assumption (factoring), Diffie-Hellman (CDH/DDH), discrete log (DLP), learning with errors (LWE), isogenies (SIDH — broken).
- **A scheme is only as strong as its weakest assumption** — and assumptions can fall (factoring threatened by quantum; SIDH broken 2022).

## 7. Composition and Hybrid Arguments

Complex protocols are proven secure by **hybrid arguments**: gradually replace real components with idealized ones; if a distinguisher could tell the difference, it would break some component's security. This compositional reasoning is how TLS, Signal, and other protocols are analyzed.

## 8. The "No Known Attack" Fallacy

**Critical epistemological point**: absence of known attacks does not imply security. Security claims require either:

- **Provable reduction** to a well-studied hardness assumption, or
- **Significant cryptanalytic effort** with no breaks (weaker evidence), or
- **Practical attack resistance** under realistic threat models.

MD5 was "secure" for years before collisions were found; SHA-1 similar; SIDH was state-of-the-art until Castryck-Decru 2022 broke it in hours. Every construction's security is conditional and revisable.

## 9. Summary

Modern cryptography defines security via games: negligible adversarial advantage under formal assumptions. IND-CPA/CCA for encryption, EUF-CMA for signatures, random oracle model for hash-based constructions. Security is never absolute — it's a conditional claim reducible to assumptions that can themselves fail. This rigor distinguishes cryptography from security through obscurity.

## 10. Properties of Computational Indistinguishability

The relation ≈_c is not merely a definition but an algebra with provable closure properties. These properties are what make hybrid arguments and modular proofs work.

**Reflexivity, symmetry, transitivity.** X ≈_c X trivially (any distinguisher's advantage is zero by definition). Symmetry follows by flipping the distinguisher's output bit: if D distinguishes Y from X with advantage ε, then D' that outputs 1 − D(y) distinguishes X from Y with the same advantage. Transitivity is the load-bearing property: if X ≈_c Y and Y ≈_c Z then X ≈_c Z. The proof is the triangle inequality on distinguishing advantage:

|Pr[D(X)=1] − Pr[D(Z)=1]| ≤ |Pr[D(X)=1] − Pr[D(Y)=1]| + |Pr[D(Y)=1] − Pr[D(Z)=1]|

If the first term is ≤ negl₁(λ) and the second ≤ negl₂(λ), their sum is still negligible (a sum of two negligible functions is negligible — the class of negligible functions is closed under polynomially many additions, multiplication by polynomials, and composition with polynomials). This closure under polynomial operations is exactly why asymptotic security survives composition: adding polynomially many "small" leakage terms keeps the total negligible.

**Preservation under efficient operations.** If X ≈_c Y then f(X) ≈_c f(Y) for any probabilistic polynomial-time function f, because composing f after a distinguisher for f(X)/f(Y) yields a distinguisher for X/Y. Similarly, XOR with an independent value, concatenation with a public string, and application of a public permutation all preserve indistinguishability. These facts are used constantly: for example, "the first half of an IND-CPA secure ciphertext is pseudorandom" because it is a fixed public function of an indistinguishable distribution.

**The hybrid argument, made precise.** Suppose a protocol has n components, and replacing component i by an ideal version changes the output distribution by at most ε_i. Then replacing all n changes it by at most Σε_i. Formally, define hybrid distributions H_0, H_1, …, H_n where H_0 is the real execution and H_n is the ideal execution, and H_i differs from H_{i−1} only in component i. Any distinguisher D for H_0 vs. H_n yields a distinguisher for some adjacent pair with advantage at least (Adv(H_0,H_n))/n — a pigeonhole argument over n hybrids. This is the engine behind proofs that real protocol transcripts are simulatable: each step swaps one cryptographic primitive for an ideal oracle, incurring one security loss. The conclusion: composing n primitives costs at most a factor-n (or polynomial) loss in security, which is acceptable because security parameters are chosen with exponential margin.

## 11. Game-Based vs. Simulation-Based Security

The IND-*/EUF-* definitions are **game-based**: they specify a single interaction between challenger and adversary. This is simple and composable in practice but has known limitations — a scheme can be IND-CPA secure yet leak information when composed in protocols (the classic problem of encryption schemes that are secure alone but not when keys are reused across contexts, or when ciphertexts are combined algebraically).

**Simulation-based security** (the universal composability framework of Canetti, and earlier work on zero-knowledge) takes a different approach: a protocol is secure if for every adversary A attacking the real protocol, there exists a simulator S interacting only with an ideal functionality F such that no environment can distinguish real from ideal. Intuitively, the ideal functionality is a trusted black box ("give me two messages, get back one encrypted"), and security means the real protocol is indistinguishable from talking to that oracle. This framework proves security under **concurrent, arbitrary composition**: if every component is UC-secure, any protocol built from them is secure. The cost is proof complexity — UC proofs are substantially harder than game-based proofs, which is why most deployed systems are still analyzed with game-based arguments plus careful composition theorems (e.g., the Bellare–Rogaway framework for authenticated encryption).

A middle ground is **indifferentiability**, introduced by Maurer and Renner: a construction C^ρ using ideal primitives ρ is indifferentiable from an ideal primitive if any adversary interacting with C^ρ can be simulated by one interacting with a random oracle. This is the right tool for hash-function-based constructions and for analyzing HMAC, because it lets one prove "HMAC is a secure PRF if the compression function is ideal" rather than proving properties of the concrete hash. The HMAC security proof (Bellare 2006) is a landmark example: HMAC is a secure PRF under the assumption that the compression function is a PRF, with the PRF-security then transferring to the iterated construction via indifferentiability-style reasoning.

## 12. Concrete Security: Beyond Asymptotics

Asymptotic definitions answer "is there an attack with non-negligible probability?" but not "how much work does the best attack need at key size 128?" **Concrete security** fills this gap by stating bounds in terms of explicit adversary resources: time t, queries q, success probability ε. A typical concrete statement looks like:

Adv^{IND-CPA}_A(λ) ≤ q · Adv^{PRP}_B(λ) + q²/2^n

where the right side bounds the attacker's advantage by the advantage of a reduction adversary B against the underlying primitive (a PRP, i.e., a block cipher modeled as a random permutation) plus a birthday-bound collision term. Reading this: every query the attacker makes costs at most one "unit" of the underlying primitive's insecurity, and the q²/2^n term accounts for block-cipher codebook collisions. This is why security parameters matter: choosing n = 128 gives birthday collisions at 2^64 queries — acceptable for most uses but not for very high-volume systems.

The discipline of concrete security produced two important corrections to folklore:

- **Birthday bounds are real security limits.** A 128-bit block cipher in CBC mode with random IVs is limited to about 2^64 blocks of data per key before collision attacks (Sweet32 on 64-bit DES/3DES was the practical demonstration). This is why AES-256 has the same 128-bit block and thus the same multi-user limit, and why disk encryption modes like XEX/XTS were designed around it.
- **Query complexity counts.** An adversary making q encryption queries to a scheme whose proof loses a factor q is meaningfully weaker than one with constant loss. This distinction drives choices like AES-GCM's per-nonce query limits (NIST caps at 2^32 blocks per nonce) — not because the asymptotic proof fails, but because the concrete bound degrades with q.

## 13. Standard Assumptions, Stated Precisely

A "hardness assumption" is itself a game. Stating them precisely matters because cryptographic folklore contains many imprecise claims.

**One-way function (OWF).** A polynomial-time computable f: {0,1}* → {0,1}* is one-way if for every PPT A, Pr[A(f(x)) ∈ f⁻¹(f(x))] is negligible, where x is uniform. The subtlety: f need not be injective, so "inverting" means finding *any* preimage. One-way functions are the minimal assumption for much of cryptography — but their existence is not proven from standard complexity assumptions; it is consistent with but not implied by P ≠ NP.

**Trapdoor one-way function / permutation.** Easy to compute, hard to invert without a trapdoor, easy with it. RSA's function x ↦ x^e mod n is conjectured to be a trapdoor permutation (inverting without d is the RSA problem, related to factoring); Rabin's x ↦ x² mod n is a trapdoor function whose inversion is *provably* equivalent to factoring (a randomized reduction exists). The difference matters: Rabin gives a tight reduction to a well-defined problem, RSA only a heuristic connection (factoring reduces to RSA inversion for e=3 under some conditions, but the general equivalence is not proven).

**Decisional Diffie–Hellman (DDH).** Given (g, g^a, g^b, g^c) in a group, decide whether c = ab mod |G|. DDH is stronger than CDH (computational DH: given g, g^a, g^b, compute g^ab) — DDH implies CDH trivially but not conversely. The gap matters: ElGamal encryption is IND-CPA secure under DDH, not merely CDH, because a "gap-CDH" adversary that can solve CDH with a DDH oracle breaks ElGamal. In pairing-friendly groups DDH fails (the pairing gives a DDH oracle), which is why pairing-based cryptography needs different assumptions (k-linear, etc.).

**Learning With Errors (LWE).** Given A ∈ Z_q^{m×n} uniform and b = As + e with small e, find s. LWE is the foundation of lattice cryptography and is *provably* at least as hard as worst-case lattice problems like GapSVP (via Regev's reduction) — a remarkable property: average-case hardness reduced to worst-case hardness. This is why lattice assumptions are considered more conservative than, say, RSA, where no such worst-case connection is known.

**Random oracle vs. standard model.** The random oracle model assumes H behaves as a random function with lazy sampling: each new query point gets a uniform independent output, recorded for consistency. Proofs in ROM show: "if adversary breaks scheme using q_H hash queries, we build an adversary that breaks the underlying assumption using roughly the same resources." The known caveat (Canetti–Goldreich–Krawczyk 1998) is that there exist schemes provably secure in ROM yet insecure for *every* concrete hash function — so ROM proofs are evidence, not proof, about deployed systems. Standard-model proofs avoid this but are harder; notable standard-model results include Boneh–Franklin IBE and some lattice signatures.

## 14. Worked Example: Reading an IND-CPA Reduction

Consider a proof sketch that CBC with a random IV is IND-CPA secure assuming the block cipher is a secure PRP. The reduction works as follows: suppose adversary A wins the CBC game with advantage ε. We construct B against the PRP game: B receives oracle access to either E_K(·) (real cipher) or a random permutation P(·), and must distinguish them.

B simulates the IND-CPA challenger for A: it picks random IV, and to answer A's encryption queries m, it computes CBC encryption using its oracle for each block — possible because CBC only needs forward cipher evaluations. For the challenge ciphertext, B picks b ← {0,1}, encrypts m_b under CBC using the oracle, and hands c* to A. When A outputs guess b', B outputs "real" if b' = b.

Analysis: if B's oracle is the real cipher, A's view is exactly the IND-CPA game, so B wins with advantage ε/2 (A's advantage translates directly). If B's oracle is a random permutation, the CBC ciphertexts are statistically close to uniform (this uses the fact that CBC with random IV is a strong pseudorandom permutation up to the birthday bound), so A's advantage drops to at most the statistical distance — bounded by q²/2^n for q blocks. Therefore Adv_B(PRP) ≥ ε/2 − q²/2^{n+1}. Rearranging: ε ≤ 2·Adv_B(PRP) + q²/2^n. This is the shape of every reduction: adversary's advantage is bounded by (reduction's advantage against the assumption) plus (statistical error terms). Every term in the bound has an operational meaning — the q²/2^n term is precisely the probability that two IVs or intermediate values collide, after which the "random permutation" behaves differently from the real cipher.

## 15. Common Misconceptions, Corrected

- **"The adversary is all-powerful, so asymptotic security is meaningless."** Wrong: the adversary is all-powerful *within polynomial time*. A 2^128-work attack is not polynomial, so asymptotic security correctly rules it out. The meaningful criticism is that polynomial-time bounds say nothing about constants — hence concrete security.
- **"Negligible means zero."** No — negligible functions are nonzero; they just decay faster than any polynomial. For λ = 128, "negligible" typically means below 2^−128, which is a concrete engineering target, not a proof of impossibility.
- **"Random oracle proofs are worthless."" They are heuristic evidence with a known failure mode (CGK separations). In practice, schemes like RSA-FDH, ECIES, and most hash-based signatures rely on ROM and are widely deployed; the separations are contrived. Still, standard-model results are strictly stronger and preferred where available.
- **"EUF-CMA implies non-malleability."** False — EUF-CMA does not prevent an adversary from *transforming* a valid signature into a different valid one. RSA PKCS#1 v1.5 is EUF-CMA (under RSA in ROM) yet malleable; RSA-PSS was designed partly to address this. For encryption, IND-CPA does not imply non-malleability — that requires IND-CCA.
- **"Asymptotic security implies concrete security."** Not automatically — a scheme could have a huge constant. This is why concrete bounds and benchmarked attacks matter alongside asymptotic proofs.

## 16. Exercises

1. Prove that the sum of two negligible functions is negligible, and that a negligible function composed with a polynomial remains negligible. Use these to show that a hybrid argument over n = poly(λ) hybrids preserves negligible advantage.
2. Show that computational indistinguishability is preserved under XOR with an independent uniform string: if X ≈_c Y then X ⊕ U ≈_c Y ⊕ U for U uniform and independent.
3. In the IND-CPA game, suppose the adversary may query the encryption oracle on m₀ and m₁ *before* seeing the challenge ciphertext (this is the "left-or-right" variant). Prove that left-or-right IND-CPA is equivalent to standard IND-CPA up to a factor-2 loss in advantage.
4. Explain why DDH must hold in the group used for ElGamal encryption, and construct a group where CDH is believed hard but DDH is easy (pairing groups).
5. A MAC scheme is EUF-CMA secure. Is it necessarily secure against *selective* forgery (adversary must forge a tag on a message it chose in advance)? Argue both directions.
6. The CGK separation shows ROM security doesn't imply standard-model security. Sketch the intuition: why does giving the adversary oracle access to H break the proof technique even though real hash functions are "close to random"?

## 17. Further Reading

- Katz & Lindell, *Introduction to Modern Cryptography* (3rd ed.) — the standard textbook treatment of game-based definitions.
- Boneh & Shoup, *A Graduate Course in Applied Cryptography* — free online; exceptionally rigorous treatment of reductions and concrete security.
- Bellare & Rogaway, "The Security of Cipher Block Chaining" (1993) and subsequent work — the foundation of game-based cryptanalysis.
- Canetti, "Universally Composable Security" (2001) — simulation-based security and UC.
- Maurer, Renner, Holenstein, "Indifferentiability, Impossibility of Black-Box Reductions, and Applications" — indifferentiability and the limits of black-box proofs.
- Bellare, "New Proofs for NMAC and HMAC" (2006) — the HMAC PRF proof.
