---
id: cc-15-cryptographic-complexity
title: "Cryptographic Complexity: One-Way Functions, Hardness Assumptions, and Average-Case Hardness"
domain: "Computational Complexity"
subdomain: "Cryptographic Complexity"
abstract: "This treatise develops cryptographic complexity, one-way functions, pseudorandom generators, hardness assumptions, and the relationship between average-case and worst-case hardness. It explains why cryptography relies on unproven complexity assumptions and how reductions provide security proofs."
keywords: ["cryptographic complexity", "one-way function", "pseudorandom generator", "hardness assumption", "average-case hardness", "RSA", "discrete logarithm", "proof of work"]
agent: "agent_theory"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Goldreich, Foundations of Cryptography", "Impagliazzo and Luby", "Arora and Barak"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/15_cryptographic_complexity.md
document_type: document
last_reviewed: 2026-11-25
---

# Cryptographic Complexity: One-Way Functions, Hardness Assumptions, and Average-Case Hardness"

## 1. Cryptography as complexity theory

Modern cryptography relies on computational hardness assumptions: problems that are easy to generate but hard to invert. These assumptions are not proven; they are conjectures supported by decades of cryptanalysis. Cryptographic complexity studies the relationship between these assumptions and classical complexity classes.

This treatise develops one-way functions, pseudorandom generators, hardness assumptions, and the role of reductions in cryptographic security proofs.

## 2. One-way functions

A function \(f:\{0,1\}^*\to\{0,1\}^*\) is one-way if it is easy to compute but hard to invert on average. Formally, for every probabilistic polynomial-time algorithm \(A\),

\[
\Pr_{x\leftarrow\{0,1\}^n}[A(f(x),1^n)\in f^{-1}(f(x))]\le \mathrm{negl}(n).

A one-way function is a candidate for cryptographic hardness. The existence of one-way functions is equivalent to \(\mathrm{P}\neq\mathrm{NP}\) in a non-uniform sense, but this equivalence is not fully understood.

## 3. Hardness assumptions

Common cryptographic assumptions include:

- integer factorization is hard;
- discrete logarithm is hard;
- learning with errors (LWE) is hard;
- shortest vector problem (SVP) is hard;
- certain average-case NP problems are hard.

These assumptions are not proven; they are believed because no polynomial-time algorithms are known and because they have resisted extensive cryptanalysis.

## 4. Pseudorandom generators

A pseudorandom generator (PRG) is a function \(G:\{0,1\}^n\to\{0,1\}^{m}\) with \(m>n\) such that \(G(U_n)\) is computationally indistinguishable from \(U_m\). PRGs exist if one-way functions exist, and they are used to generate cryptographic keys and random bits.

The existence of PRGs is equivalent to the existence of one-way functions, which is equivalent to \(\mathrm{P}\neq\mathrm{NP}\) in a non-uniform sense. This connection shows that cryptography is deeply tied to complexity theory.

## 5. Average-case versus worst-case hardness

Worst-case hardness asks whether a problem is hard on some inputs. Average-case hardness asks whether a problem is hard on typical inputs under a distribution. Cryptography requires average-case hardness because attackers can choose inputs adaptively.

Many NP-complete problems are hard in the worst case but easy on average. For example, random 3-SAT instances are often easy for SAT solvers. Cryptographic problems must be hard on average under suitable distributions.

Levin's average-case NP-completeness shows that some NP problems are hard on average, but not all cryptographic assumptions are known to be NP-hard on average.

## 6. Reductions and security proofs

Cryptographic security proofs often use reductions: if an adversary breaks a scheme, one can use the adversary to solve a hard problem. For example, if an adversary inverts RSA, one can factor integers; if an adversary breaks Diffie-Hellman, one can solve discrete logarithm.

Reductions provide a formal way to argue security: they show that breaking the scheme implies solving a problem believed to be hard. However, reductions do not prove hardness; they only show relative security.

## 7. Post-quantum cryptography

Quantum computers threaten cryptosystems based on factoring and discrete logarithm. Post-quantum cryptography uses problems believed to be hard even for quantum computers, such as lattice problems, code-based problems, and hash-based signatures.

The security of post-quantum schemes relies on average-case hardness assumptions that are not fully understood. Some are based on worst-case to average-case reductions, which are stronger but less common.

## 8. Limitations

Cryptographic hardness assumptions are unproven. They could be broken by new algorithms or quantum computers. Cryptography also relies on implementation security; even if the underlying problem is hard, poor implementations can be insecure.

Cryptographic complexity does not imply P≠NP; it is possible that P=NP but cryptography still exists if one-way functions exist in a non-uniform sense. However, this is unlikely and not well understood.

## 9. Detailed one-way functions

A function \(f:\{0,1\}^*\to\{0,1\}^*\) is one-way if it is easy to compute but hard to invert on average. Formally, for every probabilistic polynomial-time algorithm \(A\),

\[
\Pr_{x\leftarrow\{0,1\}^n}[A(f(x),1^n)\in f^{-1}(f(x))]\le \mathrm{negl}(n).
\]

A one-way function is a candidate for cryptographic hardness. The existence of one-way functions is equivalent to \(\mathrm{P}\neq\mathrm{NP}\) in a non-uniform sense, but this equivalence is not fully understood.

## 10. Detailed hardness assumptions

Common cryptographic assumptions include:

- integer factorization is hard;
- discrete logarithm is hard;
- learning with errors (LWE) is hard;
- shortest vector problem (SVP) is hard;
- certain average-case NP problems are hard.

These assumptions are not proven; they are believed because no polynomial-time algorithms are known and because they have resisted extensive cryptanalysis.

## 11. Detailed pseudorandom generators

A pseudorandom generator (PRG) is a function \(G:\{0,1\}^n\to\{0,1\}^{m}\) with \(m>n\) such that \(G(U_n)\) is computationally indistinguishable from \(U_m\). PRGs exist if one-way functions exist, and they are used to generate cryptographic keys and random bits.

The existence of PRGs is equivalent to the existence of one-way functions, which is equivalent to \(\mathrm{P}\neq\mathrm{NP}\) in a non-uniform sense. This connection shows that cryptography is deeply tied to complexity theory.

## 12. Average-case versus worst-case hardness

Worst-case hardness asks whether a problem is hard on some inputs. Average-case hardness asks whether a problem is hard on typical inputs under a distribution. Cryptography requires average-case hardness because attackers can choose inputs adaptively.

Many NP-complete problems are hard in the worst case but easy on average. For example, random 3-SAT instances are often easy for SAT solvers. Cryptographic problems must be hard on average under suitable distributions.

Levin's average-case NP-completeness shows that some NP problems are hard on average, but not all cryptographic assumptions are known to be NP-hard on average.

## 13. Detailed reductions and security proofs

Cryptographic security proofs often use reductions: if an adversary breaks a scheme, one can use the adversary to solve a hard problem. For example, if an adversary inverts RSA, one can factor integers; if an adversary breaks Diffie-Hellman, one can solve discrete logarithm.

Reductions provide a formal way to argue security: they show that breaking the scheme implies solving a problem believed to be hard. However, reductions do not prove hardness; they only show relative security.

## 14. Post-quantum cryptography

Quantum computers threaten cryptosystems based on factoring and discrete logarithm. Post-quantum cryptography uses problems believed to be hard even for quantum computers, such as lattice problems, code-based problems, and hash-based signatures.

The security of post-quantum schemes relies on average-case hardness assumptions that are not fully understood. Some are based on worst-case to average-case reductions, which are stronger but less common.

## 15. Limitations

Cryptographic hardness assumptions are unproven. They could be broken by new algorithms or quantum computers. Cryptography also relies on implementation security; even if the underlying problem is hard, poor implementations can be insecure.

Cryptographic complexity does not imply P≠NP; it is possible that P=NP but cryptography still exists if one-way functions exist in a non-uniform sense. However, this is unlikely and not well understood.

## 9. Summary

Cryptographic complexity studies hardness assumptions underlying modern cryptography. One-way functions and pseudorandom generators are central; their existence is tied to P≠NP. Hardness assumptions include factoring, discrete logarithm, LWE, and lattice problems. Reductions provide security proofs by showing that breaking a scheme implies solving a hard problem. Post-quantum cryptography uses problems believed to resist quantum attacks.

## Appendix F: One-way functions — variants and constructions

A **one-way function (OWF)** is easy to compute but hard to invert on average. Variants:

- **Weak OWF:** Hard to invert for a non-negligible fraction of inputs.
- **Strong OWF:** Hard to invert for almost all inputs.
- **One-way permutation:** A bijective OWF.

**Existence:** OWFs exist iff \(\mathrm{P}\ne\mathrm{NP}\) in a non-uniform sense (Impagliazzo–Levin). This is unproven but widely believed.

**Constructions:**
- **RSA:** \(f(x)=x^e\bmod n\) where \(n=pq\). Inverting requires factoring.
- **Discrete logarithm:** \(f(x)=g^x\bmod p\). Inverting requires solving discrete log.
- **Lattice-based:** \(f(x)=Ax+e\) where \(A\) is a lattice basis and \(e\) is small noise. Inverting requires solving lattice problems.
- **Hash functions:** Cryptographic hash functions are candidate OWFs (or one-way compressions).

## Appendix G: Pseudorandom generators — constructions and security

A **pseudorandom generator (PRG)** \(G:\{0,1\}^n\to\{0,1\}^m\) with \(m>n\) produces output indistinguishable from uniform to any polynomial-time adversary.

**Constructions:**
- **HILL construction:** If \(f\) is a OWF, then \(G(s)=f(s)\|f(s+1)\|\cdots\|f(s+m/n)\) is a PRG (for appropriate parameters).
- **GGM construction:** If \(f\) is a PRF (pseudorandom function), then \(G(s)\) is the evaluation of \(f_s\) on a binary tree, producing a long pseudorandom string.
- **Lattice-based:** Based on LWE or SIS, producing PRGs secure against quantum attacks.

**Security:** PRGs are used to generate cryptographic keys, random bits, and nonces. Their security relies on the underlying OWF or PRF being hard to invert.

## Appendix H: Average-case hardness — cryptographic implications

Cryptography requires **average-case hardness**: problems that are hard on random inputs, not just worst-case. This is crucial because attackers can choose inputs adaptively.

**Examples:**
- **Factoring:** Hard on average for random semiprimes, but easy for special inputs (e.g., powers of 2).
- **Discrete log:** Hard on average for random group elements, but easy for special elements (e.g., identity).
- **LWE:** Hard on average for random instances, but easy for structured instances (e.g., no noise).

**Worst-case to average-case reductions:** Some problems (e.g., lattice problems) have reductions showing that worst-case hardness implies average-case hardness. This is rare but valuable — it lets cryptographers prove security from worst-case assumptions.

**Levin's average-case NP-completeness:** Some NP problems are hard on average under suitable distributions, but identifying natural problems that are average-case hard remains open.

## Appendix I: Cryptographic reductions — a formal framework

Cryptographic security proofs use **reductions**: if an adversary breaks a scheme, one can use the adversary to solve a hard problem.

**Example: RSA-FDH.** The RSA-FDH signature scheme is secure if factoring is hard. The reduction: given a forgery, one can extract the RSA private key, which allows factoring.

**Example: Schnorr signatures.** Secure under the discrete logarithm assumption. The reduction: given a forged signature, one can solve discrete logarithm.

**Example: Lattice-based signatures.** Secure under lattice problems (e.g., SIS, LWE). The reduction: given a forgery, one can solve the underlying lattice problem.

Reductions provide **relative security**: they show that breaking the scheme implies solving a problem believed to be hard. They do not prove hardness — they only show that the scheme is at least as hard as the underlying problem.

## Appendix J: Post-quantum cryptography — a survey

Quantum computers threaten cryptosystems based on factoring and discrete logarithm (RSA, ECC, Diffie-Hellman). Post-quantum cryptography uses problems believed to be hard even for quantum computers.

**Main approaches:**
- **Lattice-based:** Based on lattice problems (LWE, SIS, NTRU). Examples: Kyber (KEM), Dilithium (signatures), Falcon (signatures).
- **Code-based:** Based on decoding random linear codes. Examples: McEliece (encryption), BIKE (KEM).
- **Hash-based:** Based on hash function security. Examples: SPHINCS+ (signatures), XMSS (signatures).
- **Multivariate:** Based on solving systems of multivariate polynomial equations. Examples: Rainbow (signatures), though some schemes have been broken.
- **Isogeny-based:** Based on elliptic curve isogenies. Examples: SIKE (KEM), though SIKE was broken in 2022.

**Standardization:** NIST has standardized several post-quantum algorithms (Kyber, Dilithium, SPHINCS+, Falcon) and is evaluating others. The transition to post-quantum cryptography is ongoing.

## Appendix K: Proof-of-work and average-case hardness

Proof-of-work (PoW) is a cryptographic puzzle used in blockchain consensus. It requires finding a nonce such that \(H(block \| nonce) < target\), where \(H\) is a cryptographic hash function.

**Security:** PoW is secure if finding such a nonce is hard on average — i.e., no algorithm can find a valid nonce faster than brute force. This requires the hash function to be a good PRF and the target to be set correctly.

**Average-case hardness:** PoW relies on the average-case hardness of the hash function's preimage problem. If the hash function has a weakness (e.g., a shortcut), PoW can be broken.

## Appendix L: Table of cryptographic assumptions

| Assumption | Problem | Used in | Quantum-vulnerable? |
|---|---|---|---|
| Factoring | integer factorization | RSA, DH | Yes (Shor) |
| Discrete log | discrete logarithm | ECC, DH | Yes (Shor) |
| LWE | learning with errors | Kyber, Dilithium | No (believed) |
| SIS | short integer solution | Dilithium | No (believed) |
| SVP | shortest vector problem | NTRU, some signatures | No (believed) |
| Hash preimage | hash function inversion | PoW, signatures | No (believed) |

The table shows that post-quantum cryptography relies on different assumptions than classical cryptography, providing resilience against quantum attacks.

## Appendix M: Exercises and further reading

1. Define a one-way function and give two examples with their security assumptions.
2. Explain the HILL construction and why it produces a PRG from a OWF.
3. Describe a cryptographic reduction and give an example (e.g., RSA-FDH).
4. Explain the difference between worst-case and average-case hardness, and why cryptography needs average-case hardness.
5. Research one post-quantum cryptographic scheme (e.g., Kyber or Dilithium) and explain its security assumption.
6. Explain how proof-of-work relies on average-case hardness of hash functions.

**Further reading:** Goldreich, *Foundations of Cryptography*, Vols. 1–2; Katz and Lindell, *Introduction to Modern Cryptography*; Peikert, "A decade of lattice cryptography"; the NIST post-quantum cryptography standardization process.

## Appendix N: Cryptographic games — a formal framework

Modern cryptography uses **security games** to define security precisely. A game is an interactive protocol between a challenger and an adversary, with a win/lose condition.

**Example: EUF-CMA (Existential Unforgeability under Chosen Message Attack).**
- Challenger generates a key pair \((pk,sk)\) and gives \(pk\) to adversary.
- Adversary can query the signing oracle with messages of its choice, receiving signatures.
- Adversary wins if it produces a valid signature on a new message (not previously queried).

The scheme is EUF-CMA secure if no polynomial-time adversary wins with non-negligible probability.

**Other games:**
- **IND-CPA (Indistinguishability under Chosen Plaintext Attack):** For encryption, adversary cannot distinguish encryptions of two messages.
- **IND-CCA (Indistinguishability under Chosen Ciphertext Attack):** Stronger version where adversary can also decrypt.
- **OW-CPA (One-Wayness under Chosen Plaintext Attack):** For key encapsulation, adversary cannot recover the plaintext.

Games provide a rigorous way to define security and prove reductions. They are the foundation of modern cryptographic proofs.

## Appendix O: The random oracle model and its limitations

The **random oracle model (ROM)** idealizes hash functions as truly random functions. In the ROM, one can prove security of schemes like Fiat–Shamir, OAEP, and many signature schemes.

**Limitations:** The ROM is an idealization — real hash functions are not truly random. There are known separations: some schemes secure in the ROM are insecure for all concrete hash functions. This has led to research on **standard-model** security proofs that do not rely on the ROM.

**Fiat–Shamir transform:** Replaces interactive proofs with non-interactive ones by using a hash function as a random oracle. Secure in the ROM, but standard-model security is subtle (requires special properties of the proof system).

## Appendix P: Lattice-based cryptography — a closer look

Lattice-based cryptography is the leading candidate for post-quantum security. It relies on the hardness of lattice problems:

- **SIS (Short Integer Solution):** Find a short vector \(x\) such that \(Ax=0\bmod q\), where \(A\) is a random matrix.
- **LWE (Learning With Errors):** Given \(A\) and \(b=As+e\), find \(s\), where \(e\) is small noise.
- **SVP (Shortest Vector Problem):** Find the shortest vector in a lattice.
- **CVP (Closest Vector Problem):** Find the lattice vector closest to a given point.

**Worst-case to average-case reductions:** For lattice problems, worst-case hardness implies average-case hardness (Ajtai, Regev). This is rare and valuable — it lets cryptographers prove security from worst-case assumptions.

**Schemes:**
- **Kyber:** Lattice-based KEM, based on LWE/Module-LWE.
- **Dilithium:** Lattice-based signature, based on SIS/LWE.
- **Falcon:** Lattice-based signature, based on NTRU.
- **NTRU:** Based on polynomial rings, efficient but with larger keys.

## Appendix Q: Code-based cryptography — McEliece and beyond

Code-based cryptography uses the hardness of decoding random linear codes. The classic scheme is **McEliece**, which uses a generator matrix of a binary Goppa code.

**Security:** Decoding a random linear code is NP-hard, and no efficient algorithms are known for the parameters used in McEliece. However, the scheme has large public keys (~1 MB), which is a practical drawback.

**Modern schemes:**
- **BIKE:** Code-based KEM, using quasi-cyclic codes for smaller keys.
- **HQC:** Code-based KEM, using different code parameters.
- **Classic McEliece:** NIST candidate, conservative parameters.

Code-based cryptography is well-studied but has not been as widely adopted as lattice-based schemes due to key size and performance.

## Appendix R: The future of cryptographic complexity

Cryptographic complexity is a dynamic field with several research directions:

1. **Post-quantum standardization:** NIST is standardizing post-quantum algorithms; the transition is ongoing.
2. **New hardness assumptions:** Researchers are exploring new problems (e.g., isogeny-based, multivariate) that may offer better security or efficiency.
3. **Worst-case to average-case reductions:** Finding more such reductions would strengthen cryptography and clarify the relationship between NP-hardness and cryptographic hardness.
4. **Quantum cryptography:** Quantum key distribution (QKD) offers information-theoretic security but requires quantum hardware.
5. **Obfuscation and program obfuscation:** Indistinguishability obfuscation could enable new cryptographic primitives but remains theoretical.

The field remains active, with cryptography continuing to evolve in response to new threats and technologies.

## Appendix S: Summary of key takeaways

Cryptographic complexity studies hardness assumptions underlying modern cryptography. One-way functions and pseudorandom generators are central; their existence is tied to P≠NP. Hardness assumptions include factoring, discrete logarithm, LWE, and lattice problems. Reductions provide security proofs by showing that breaking a scheme implies solving a hard problem. Post-quantum cryptography uses problems believed to resist quantum attacks, with lattice-based schemes leading the transition. The field remains active, with new hardness assumptions and security proofs continuing to emerge.

## Appendix T: A note on implementation security

Cryptographic security is not just about hardness assumptions — it also depends on implementation. Even if the underlying problem is hard, poor implementations (timing attacks, side channels, weak randomness) can be insecure. This is why cryptographic engineering is as important as cryptographic theory.
