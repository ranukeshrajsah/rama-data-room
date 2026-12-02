---
id: rf-006
title: "Post-Quantum Cryptography and the Quantum Threat"
domain: research_frontiers
subdomain: post_quantum_crypto
abstract: "Shor's algorithm threatens RSA, Diffie-Hellman, and elliptic-curve cryptography. This dossier covers the quantum threat timeline, NIST's post-quantum cryptography standardization (ML-KEM, ML-DSA, SLH-DSA), candidate families (lattices, codes, hashes, isogenies), migration challenges, and open problems including security reductions and implementation side channels."
keywords: [post-quantum cryptography, PQC, NIST, ML-KEM, Kyber, Dilithium, Shor's algorithm, lattice-based, code-based, isogeny]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Shor (1994) 'Algorithms for quantum computation'", "NIST PQC standardization project", "Regev (2005) LWE", "Alagic et al., NIST PQC standards (FIPS 203/204/205)"]
evidence_class: mathematically_proven
related: [rf-005, rf-007]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-006_post_quantum_crypto.md
document_type: document
last_reviewed: 2026-11-25
---

# Post-Quantum Cryptography and the Quantum Threat

## Problem statement

Large-scale quantum computers will break RSA, Diffie-Hellman, and elliptic-curve cryptography via Shor's algorithm. Post-quantum cryptography (PQC) seeks classical algorithms secure against quantum adversaries.

## Formal formulation

- **Security**: PQC schemes must remain secure against quantum polynomial-time (QPT) adversaries.
- **Assumptions**: lattice problems (LWE, SIS), code problems (decoding random linear codes), hash functions, multivariate quadratics, isogenies.
- **Quantum security**: reduce to problems believed hard for quantum computers.

## History

- **1994**: Shor's algorithm breaks factoring and discrete log.
- **1996**: Grover's algorithm gives quadratic speedup for search (symmetric crypto halving).
- **2005**: Regev introduces LWE—foundation of most lattice-based schemes.
- **2016**: NIST launches PQC standardization competition (69 submissions).
- **2022**: NIST selects CRYSTALS-Kyber (ML-KEM), CRYSTALS-Dilithium (ML-DSA), SPHINCS+ (SLH-DSA), FALCON (FN-DSA).
- **2024**: FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA) published—first PQC standards.
- **2025+**: migration begins; "harvest now, decrypt later" threat drives urgency.

## Current knowledge

### NIST-standardized schemes

- **ML-KEM (Kyber)**: module-LWE KEM; key encapsulation; fastest standard KEM.
- **ML-DSA (Dilithium)**: module-LWE signature; primary signature scheme.
- **SLH-DSA (SPHINCS+)**: stateless hash-based signature; conservative, larger signatures.
- **FN-DSA (FALCON)**: compact lattice signature; smaller signatures than ML-DSA.

### Candidate families (non-standardized but notable)

- **Code-based**: Classic McEliece (very conservative, huge keys); BIKE, HQC (NIST 4th round alternates).
- **Multivariate**: Rainbow (broken 2022); UOV.
- **Isogeny-based**: SIKE (broken 2022 by Castryck-Decru attack).
- **Hash-based**: XMSS, LMS (stateful); SPHINCS+ (stateless, standardized).

### Security status

- Lattice problems (LWE/SIS) best known attacks are exponential; believed quantum-hard.
- Code-based: decoding random linear codes believed quantum-hard.
- Hash-based: relies only on hash function security—most conservative.
- Isogeny: SIKE broken; isogeny problems remain of interest but risky.

## Approaches

- **Lattice-based**: most efficient; module-LWE/Ring-LWE; NTRU heritage.
- **Code-based**: oldest PQC family (McEliece 1978); conservative but large keys.
- **Hash-based**: minimal assumptions; signatures only (no encryption/KEM).
- **Symmetric**: Grover implies doubling key sizes (AES-128→256, SHA-256→512).

## Limitations and open problems

- **Key/signature sizes**: PQC keys 10–100× larger than RSA/ECC; bandwidth and storage costs.
- **Implementation security**: side-channel attacks (timing, power, cache) on lattice schemes; masking and constant-time implementations needed.
- **Security proofs**: reductions often have loose tightness; some schemes rely on non-standard assumptions.
- **Hybrid schemes**: combining classical+PQC for transition safety (still debated).
- **Protocol integration**: TLS, SSH, IPsec need PQC key exchange; hybrid key exchange deployed experimentally.
- **"Harvest now, decrypt later"**: adversaries store ciphertext today to decrypt with future quantum computers—urgent migration needed for long-lived secrets.

## Evidence

Standards exist (FIPS 203/204/205); implementations in OpenSSL 3.5, liboqs, AWS/Azure/GCP trial deployments; Chrome/Firefox experimental hybrid key exchange.

## Confidence level

**High confidence PQC is necessary and lattice-based schemes are plausibly secure; moderate confidence on long-term security margins.** Migration is the bottleneck, not algorithm design.

## The quantum threat in detail

### Shor's algorithm

Shor's algorithm (1994) solves integer factorization and discrete logarithm in polynomial time on a quantum computer. For factoring $N = pq$:

1. **Period finding:** choose random $a$, compute the order $r$ of $a$ modulo $N$ — the smallest $r$ such that $a^r \equiv 1 \pmod N$.
2. **Quantum period finding:** use quantum Fourier transform (QFT) to find $r$ in polynomial time — the key quantum subroutine that extracts periodicity from superposition.
3. **Classical post-processing:** if $r$ is even and $a^{r/2} \not\equiv -1 \pmod N$, then $\gcd(a^{r/2} \pm 1, N)$ yields a nontrivial factor.

The algorithm runs in $O((\log N)^3)$ quantum operations — polynomial in the bit length. For RSA-2048, estimates suggest ~20 million physical qubits and ~8 hours of runtime (Gidney 2025) — far beyond current hardware but conceivable within decades.

**Impact:** RSA, Diffie-Hellman, ElGamal, ECDSA, ECDH — all broken. This includes most of the public-key infrastructure securing the internet.

### Grover's algorithm

Grover's algorithm (1996) provides a quadratic speedup for unstructured search: finding a marked item among $N$ takes $O(\sqrt{N})$ quantum queries vs. $O(N)$ classically. This halves the effective security of symmetric cryptography: AES-128 → 64-bit security, SHA-256 → 128-bit security. Doubling key sizes restores security (AES-256, SHA-512).

Grover does **not** break public-key cryptography directly — it only speeds up brute-force search, not the number-theoretic structure Shor exploits.

## Lattice problems and LWE

### The learning with errors problem

**Definition (LWE).** Given a matrix $A \in \mathbb{Z}_q^{m \times n}$ and vector $b = A s + e \pmod q$ where $s$ is a secret and $e$ is a small error vector, recover $s$. The error $e$ is drawn from a narrow distribution (e.g., discrete Gaussian with small standard deviation).

LWE is believed hard for both classical and quantum computers. The best known algorithms run in time $2^{\Omega(n / \log n)}$ — subexponential but still exponential.

**Regev's reduction (2005):** LWE is at least as hard as worst-case lattice problems (GapSVP, SIVP) — a worst-case-to-average-case reduction that is the foundation of lattice cryptography's confidence. If LWE is easy on average, then lattice problems are easy in the worst case — a strong guarantee.

### Module-LWE and Ring-LWE

**Module-LWE** generalizes LWE to modules over polynomial rings — the basis of ML-KEM and ML-DSA. **Ring-LWE** uses a single polynomial ring; it was broken by subfield attacks in some parameter choices, so module-LWE (with multiple ring elements) is preferred for security margin.

## NIST standardization in detail

NIST ran a multi-year public competition (2016–2024) with four rounds:

1. **Round 1 (2017):** 69 submissions; 26 advanced.
2. **Round 2 (2019):** 17 candidates; lattice-based schemes dominated.
3. **Round 3 (2020):** 7 finalists + 8 alternates.
4. **Round 4 (2022–2024):** selected ML-KEM, ML-DSA, SLH-DSA for standardization; FALCON as alternate signature.

**FIPS 203 (ML-KEM):** module-LWE KEM, based on CRYSTALS-Kyber. Key encapsulation mechanism — Alice and Bob agree on a shared secret via public keys. Fast, small keys (~1–2 KB), suitable for TLS key exchange.

**FIPS 204 (ML-DSA):** module-LWE signature, based on CRYSTALS-Dilithium. Primary signature scheme; signatures ~2–4 KB, keys ~1–2 KB. Fiat-Shamir transform of a Sigma protocol.

**FIPS 205 (SLH-DSA):** stateless hash-based signature, based on SPHINCS+. Conservative — relies only on hash function security. Large signatures (~8–50 KB) but minimal assumptions. Stateless (no need to track used keys, unlike XMSS/LMS).

**FN-DSA (FALCON):** lattice signature with smaller signatures than ML-DSA (~0.7–1.5 KB) via GPV trapdoor technique — but more complex implementation.

## Comparison of PQC families

| Family | Assumption | Key size | Signature size | Speed | Status |
|---|---|---|---|---|---|
| Lattice (ML-KEM/ML-DSA) | LWE/SIS | ~1–2 KB | ~2–4 KB | Fast | NIST standard |
| Hash-based (SLH-DSA) | Hash function | ~1–2 KB | ~8–50 KB | Medium | NIST standard |
| Code-based (McEliece) | Decoding random codes | ~1 MB | ~100 KB | Fast sign, slow keygen | Conservative, not standardized |
| Multivariate (UOV) | MQ problem | ~1–10 KB | ~1–10 KB | Fast | Research; Rainbow broken |
| Isogeny (SIKE) | Isogeny path | ~300 B | ~300 B | Fast | **Broken 2022** |
| Symmetric (AES-256) | Block cipher | — | — | Fast | Grover-resistant with doubling |

## Side-channel attacks and implementation security

Lattice-based schemes are vulnerable to **side-channel attacks**: timing variations, power analysis, cache attacks, and fault injection can leak secret keys. Mitigations:

- **Constant-time implementation:** ensure all operations take the same time regardless of secret values.
- **Masking:** split secrets into shares; combine only at the end.
- **Shuffling:** randomize operation order.
- **Fault detection:** detect and respond to induced faults.

NIST required side-channel analysis for all candidates; implementations in liboqs, OpenSSL 3.5, and AWS-LC incorporate these protections. However, side-channel resistance remains an active research area — new attacks are discovered regularly.

## Migration challenges

### "Harvest now, decrypt later"

Adversaries can store ciphertext today and decrypt it when quantum computers arrive. For long-lived secrets (state secrets, medical records, financial data), migration cannot wait — the threat is retroactive.

### Hybrid key exchange

To hedge against unknown weaknesses in PQC, **hybrid key exchange** combines classical and post-quantum algorithms: the shared secret is the combination of both, so breaking either alone is insufficient. Chrome/Firefox have deployed hybrid X25519+ML-KEM key exchange experimentally; TLS 1.3 supports hybrid key shares.

### Protocol integration

TLS, SSH, IPsec, and VPNs need PQC support. The main challenges:

- **Key/signature sizes:** PQC keys are 10–100× larger than RSA/ECC — bandwidth and storage costs.
- **Certificate chains:** PKI infrastructure needs to issue and validate PQC certificates.
- **Backward compatibility:** hybrid schemes allow gradual migration.
- **Performance:** PQC operations are slower than ECC but still fast enough for most uses (ML-KEM keygen ~microseconds, signing ~milliseconds).

## Exercises

1. Explain why Shor's algorithm breaks RSA but not AES (hint: Shor exploits number-theoretic structure; AES is symmetric and only vulnerable to Grover's quadratic speedup).
2. Describe the LWE problem and explain why the error term $e$ is necessary (hint: without error, $b = As$ is a linear system solvable in polynomial time).
3. Compare ML-KEM and SLH-DSA: when would you choose each? (hint: ML-KEM for speed and small signatures; SLH-DSA for conservative assumptions).
4. Explain the "harvest now, decrypt later" threat and why it makes PQC migration urgent even before quantum computers exist.

## Further reading

- Shor, "Algorithms for quantum computation: discrete logarithms and factoring" (1994).
- Grover, "A fast quantum mechanical algorithm for database search" (1996).
- Regev, "On lattices, learning with errors, random linear codes, and cryptography" (JACM 2009).
- NIST PQC standardization project documents and FIPS 203/204/205.
- Alagic et al., "Status report on the third round of NIST PQC standardization" (2021).
- Bernstein & Lange, "Post-quantum cryptography" (Nature 2017) — accessible survey.
- Bos et al., "CRYSTALS-Kyber" and "CRYSTALS-Dilithium" specifications.
- NIST IR 8547 (initial public draft) — transition to PQC guidance.

## Lattice problems in depth

Lattice cryptography rests on several related problems:

- **Shortest Vector Problem (SVP):** given a lattice $L$, find the shortest nonzero vector. NP-hard in the worst case.
- **Closest Vector Problem (CVP):** given a lattice $L$ and target $t$, find the lattice point closest to $t$. NP-hard.
- **GapSVP / GapCVP:** approximation versions with a gap parameter $\gamma$; these are the basis for worst-case hardness reductions.
- **Shortest Integer Solution (SIS):** given matrix $A$, find short $x$ such that $Ax = 0 \pmod q$. Basis for signatures.
- **Learning With Errors (LWE):** as defined above; basis for encryption and KEMs.

The **worst-case to average-case reduction** (Regev 2005, Ajtai 1996) shows that solving LWE on average implies solving SVP/CVP in the worst case — this is what gives lattice cryptography its confidence. The reduction is quantum (uses QFT), so it also establishes quantum hardness.

**NTRU** (Hoffstein–Pipher–Silverman 1998) was an early lattice scheme using polynomial rings; it influenced Ring-LWE and Module-LWE. NTRU was broken in some parameter choices by lattice reduction attacks, leading to the module-LWE constructions used in ML-KEM/ML-DSA.

## Code-based cryptography

**McEliece (1978)** is the oldest PQC scheme: encrypt by adding a random error vector to a codeword of a binary Goppa code; decryption corrects the errors. Security relies on the hardness of decoding random linear codes — a problem with no known quantum algorithm better than exponential.

- **Classic McEliece:** very conservative, huge public keys (~1 MB), fast encryption/decryption. Not standardized by NIST but remains a backup.
- **BIKE and HQC:** NIST 4th-round alternates using quasi-cyclic codes; smaller keys than McEliece.
- **Rank-based and code-based variants:** research continues on rank-metric and other code structures.

Code-based schemes are the most conservative PQC family — they've been studied for 45 years with no breaks — but their large keys make them impractical for most applications.

## The SIKE break and isogeny cryptography

**SIKE** (Supersingular Isogeny Key Encapsulation) was a NIST candidate based on the hardness of finding isogenies between supersingular elliptic curves. In 2022, Castryck and Decru broke SIKE using a novel attack combining isogenies with auxiliary torsion point information — recovering keys in hours on a laptop.

The attack exploited the fact that SIKE's public keys leaked enough torsion point information to recover the secret isogeny via a higher-dimensional isogeny computation. This was a landmark result: it showed that a NIST candidate could be broken overnight, underscoring the risk of relatively new mathematical assumptions. Isogeny-based cryptography is now considered high-risk; research continues on variants that might resist the attack, but confidence is low.

## Quantum security reductions

PQC schemes must be secure against **quantum polynomial-time (QPT)** adversaries. Security proofs typically show:

1. **Classical reduction:** if the scheme is broken, then some underlying problem (LWE, SIS, decoding) is easy — for classical adversaries.
2. **Quantum reduction:** if the scheme is broken by a quantum adversary, then the underlying problem is easy for a quantum adversary.

For lattice problems, the best known quantum algorithms (e.g., Kuperberg's algorithm for dihedral hidden subgroup) run in subexponential time $2^{O(\sqrt{n})}$ — better than classical exponential but still far from polynomial. This gives lattice schemes a comfortable security margin.

For code-based problems, decoding random linear codes has no known quantum algorithm better than exponential — the most conservative assumption.

For hash-based schemes, security reduces to the hash function's collision/preimage resistance — the same assumption as classical hash-based signatures, with Grover's quadratic speedup accounted for by doubling output sizes.

## Implementation and deployment status

- **liboqs:** open-source library implementing all NIST PQC schemes; used by OpenSSL, AWS-LC, BoringSSL.
- **OpenSSL 3.5:** supports ML-KEM and ML-DSA.
- **AWS, Azure, GCP:** experimental PQC support in TLS and key management.
- **Chrome/Firefox:** hybrid key exchange (X25519+ML-KEM) enabled by default in some configurations.
- **Signal, WhatsApp:** PQC key exchange in development.
- **Government:** NIST, NSA, and allied agencies have published PQC migration guidance; the NSA's "Commercial National Security Algorithm Suite" includes ML-KEM and ML-DSA.

## Exercises (continued)

5. Explain why LWE is believed hard for quantum computers: what is the best known quantum algorithm for LWE, and why does it not give polynomial time?
6. Describe the worst-case to average-case reduction for LWE: why does it matter that LWE is hard on average if SVP is hard in the worst case?
7. Compare the security assumptions of ML-KEM (LWE), SLH-DSA (hash), and Classic McEliece (decoding): which is most conservative and why?
8. Explain why the SIKE break was significant: what did it reveal about the risks of newer mathematical assumptions in PQC?

## Further reading (continued)

- Regev, "On lattices, learning with errors, random linear codes, and cryptography" (JACM 2009) — foundational LWE paper.
- Hoffstein, Pipher, Silverman, "NTRU: A ring-based key exchange protocol" (1998) — early lattice crypto.
- Castryck & Decru, "An efficient key recovery attack on SIDH" (2022) — the SIKE break.
- Alagic et al., "Status report on the third round of NIST PQC standardization" (2021).
- NIST IR 8547 (initial public draft) — transition to PQC guidance.
- Bernstein & Lange, "Post-quantum cryptography" (Nature 2017).
- NIST's "PQC Readiness" resources and the "harvest now, decrypt later" guidance.

## Cryptographic agility and long-term security

PQC schemes must remain secure not just against today's quantum computers but against future advances. This requires **cryptographic agility**: the ability to swap algorithms as threats evolve. Key principles:

- **Algorithm diversity:** don't rely on a single assumption; hybrid schemes combine classical and PQC for defense in depth.
- **Parameter flexibility:** choose security parameters with margin (e.g., AES-256 instead of AES-128, SHA-512 instead of SHA-256) to account for Grover's quadratic speedup and future improvements.
- **Migration readiness:** design protocols to support algorithm negotiation, so new schemes can be deployed without breaking compatibility.
- **Long-term confidentiality:** for data that must remain secret for decades, use the strongest available schemes now — quantum computers may arrive sooner than expected.

## Exercises (continued)

9. Explain why AES-256 is considered quantum-safe while AES-128 is not (hint: Grover's quadratic speedup halves effective security; AES-256 → 128-bit quantum security).
10. Describe how hybrid key exchange works: why does combining X25519 with ML-KEM provide better security than either alone?
11. Explain the difference between KEM and signature schemes: why can't ML-KEM be used for signatures, and why can't ML-DSA be used for key encapsulation?
12. Discuss the trade-offs between ML-DSA (larger signatures, simpler) and FN-DSA/FALCON (smaller signatures, more complex): when would you choose each?

## Synthesis

Post-quantum cryptography is no longer speculative — NIST standards exist, implementations are deployed, and migration is underway. The lattice-based schemes (ML-KEM, ML-DSA) offer the best performance and are the primary recommendation; hash-based SLH-DSA provides a conservative fallback. The main challenges are not algorithmic but practical: key sizes, side-channel resistance, protocol integration, and the "harvest now, decrypt later" urgency. Organizations should begin migration now — inventory cryptographic assets, prioritize long-lived secrets, and deploy hybrid key exchange where possible. The transition will take years, but the threat is real and the standards are ready.

The PQC landscape is now dominated by lattice-based schemes, with hash-based signatures as a conservative fallback and code-based schemes as a research backup. The SIKE break demonstrated that newer mathematical assumptions carry risk — isogeny problems were thought secure until a clever attack emerged overnight. This underscores the importance of diversification: NIST selected multiple schemes precisely because no single assumption is guaranteed. The migration challenge is organizational, not technical: enterprises must inventory cryptographic assets, prioritize long-lived secrets, and deploy hybrid key exchange to hedge against unknown weaknesses. The standards are ready; the work is in deployment. The window for proactive migration is now — every year of delay increases the "harvest now, decrypt later" exposure for long-lived secrets. The transition will take years, but the threat is real and the standards are ready.
