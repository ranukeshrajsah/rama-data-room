---
id: cr-011
title: "Post-Quantum Cryptography: Migration, Standards, and Deployment"
domain: cryptography
subdomain: post_quantum
abstract: "The post-quantum transition: quantum threat timeline, NIST PQC standardization process and selected algorithms, hybrid key exchange, crypto-agility requirements, migration strategies for protocols and systems, and the challenges of deploying PQC at internet scale."
keywords: [post-quantum, PQC, NIST PQC, hybrid cryptography, crypto-agility, quantum threat, migration]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["NIST PQC project", "FIPS 203/204/205 (2024)", "RFC 9370 hybrid key exchange", "Google PQC experiment", "Cloudflare PQ experiment"]
evidence_class: officially_specified
related: [cr-010, cr-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/11_post_quantum_cryptography.md
document_type: document
last_reviewed: 2026-11-25
---

# Post-Quantum Cryptography

Quantum computers threaten RSA, ECC, and Diffie-Hellman via Shor's algorithm. The transition to post-quantum cryptography (PQC) is underway — NIST finalized standards in 2024, and deployment is beginning.

## 1. The Quantum Threat

- **Shor's algorithm**: factors integers and computes discrete logs in polynomial time on a quantum computer — breaks RSA, ECC, DH.
- **Timeline uncertain**: estimates range from 5-30 years for cryptographically relevant quantum computers (CRQC) — depends on qubit count, error correction, algorithmic advances.
- **Harvest now, decrypt later**: adversaries can record encrypted traffic today and decrypt when quantum computers arrive — retroactive decryption threat for long-lived secrets.
- **Grover's algorithm**: quadratic speedup for symmetric crypto — AES-256 still ~128-bit secure, SHA-256 ~128-bit — symmetric crypto largely survives with adequate key sizes.

## 2. NIST PQC Standardization

- **Process**: 2016-2022 competition — 69 submissions → 4 finalists → 3 selected + 1 additional.
- **Selected algorithms** (August 2024):
  - **ML-KEM** (FIPS 203): key encapsulation — Kyber-based.
  - **ML-DSA** (FIPS 204): signatures — Dilithium-based.
  - **SLH-DSA** (FIPS 205): hash-based signatures — SPHINCS+.
- **Additional**: **FN-DSA** (Falcon) — compact signatures for constrained devices.
- **Rejected**: SIKE (broken 2022), Rainbow (broken 2022), GeMSS, Picnic — cryptanalysis during competition.

## 3. Deployment Status

- **TLS 1.3 hybrid key exchange**: X25519+ML-KEM-768 — Google, Cloudflare deployed experimentally (2023-2024); Chrome/Firefox support; IETF draft for standardized hybrid groups.
- **SSH**: OpenSSH supports hybrid PQC key exchange (sntrup761+X25519) since 9.0 (2022).
- **Signal**: PQXDH protocol — post-quantum key agreement for messaging.
- **VPNs**: WireGuard PQ experiments, IPsec PQC extensions.
- **Browsers**: Chrome enabled hybrid PQC by default (2024); Firefox experimental.

## 4. Crypto-Agility

The ability to swap cryptographic algorithms without redesigning systems:

- **Protocol agility**: TLS supports multiple cipher suites — add PQC suites alongside classical.
- **Algorithm negotiation**: clients/servers negotiate supported algorithms — graceful transition.
- **Hybrid approach**: combine classical + PQC — if either survives, secure — transition safety.
- **Code design**: abstract crypto operations — don't hardcode algorithms.
- **Inventory**: know where crypto is used — certificates, keys, protocols, hardware.

## 5. Migration Challenges

- **Performance**: PQC operations are larger/slower than ECC — ML-KEM-768: ~1KB keys, ~1KB ciphertexts, ~microseconds-ms (vs. ECDH ~32-byte keys, ~microseconds).
- **Signature size**: ML-DSA signatures ~2.4KB vs. ECDSA ~64 bytes — certificate chains balloon.
- **Hardware constraints**: IoT/embedded devices — PQC may not fit.
- **Interoperability**: not all implementations support PQC — phased rollout needed.
- **Side channels**: new algorithms need constant-time implementations — less mature than AES/ECC.

## 6. Hybrid Cryptography

Combine classical + PQC for transition safety:

- **Key exchange**: X25519+ML-KEM-768 — shared secret = KDF(X25519_secret || ML-KEM_secret).
- **Signatures**: dual signatures or composite schemes — classical + PQC.
- **Certificates**: hybrid certificates carrying both key types.
- **Rationale**: PQC is new — bugs possible; classical is proven — hybrid provides defense in depth during transition.

## 7. Long-Term Considerations

- **Quantum-safe vs. quantum-resistant**: PQC is quantum-resistant (classical algorithms hard for quantum) but not quantum-safe (future quantum algorithms might break them).
- **Symmetric crypto**: largely unaffected — Grover's algorithm gives quadratic speedup only; AES-256, SHA-512 remain secure.
- **Hash-based signatures**: SLH-DSA provides conservative option — based only on hash security.
- **Migration timeline**: NIST recommends starting migration now — systems with 10+ year lifespans should prioritize.

## 8. Summary

Post-quantum cryptography addresses the quantum threat to RSA/ECC via lattice-based (ML-KEM, ML-DSA), hash-based (SLH-DSA), and code-based algorithms. NIST finalized standards in 2024; deployment began with hybrid TLS key exchange. Migration requires crypto-agility — protocol negotiation, hybrid combinations, and algorithm abstraction. Performance and signature size are manageable challenges; harvest-now-decrypt-later makes early migration urgent for long-lived secrets.

## 9. The Quantum Algorithms in Detail

**Shor's algorithm.** For RSA modulus N = pq, Shor reduces factoring to period-finding: pick random a, compute the order r of a mod N via quantum phase estimation on the unitary U|y⟩ = |a·y mod N⟩. The period r divides λ(N) = lcm(p−1, q−1); from a few such periods, gcd(a^{r/2} ± 1, N) yields a factor with probability ≥ 1/2 per attempt. The same framework solves discrete logarithms — hence ECDLP falls too. Resource estimates for breaking RSA-2048 require roughly 20 million physical qubits with error correction (Gidney–Ekerå 2019 estimate), far beyond today's ~1000-qubit noisy devices but conceivably reachable within decades.

**Grover's algorithm.** Provides only a quadratic speedup: searching a space of size N takes O(√N) instead of O(N). For AES-128, that's 2^64 quantum operations — still infeasible. The practical consequence: symmetric primitives need only modest key-size increases (AES-256 retains ~128-bit quantum security), and hash functions are essentially unaffected. This asymmetry — asymmetric crypto collapses, symmetric crypto survives — shapes the entire migration strategy: PQC replaces RSA/ECC/DH, while AES and SHA-2/3 stay.

**Harvest now, decrypt later (HNDL).** The most insidious threat is retroactive: an adversary records TLS ciphertexts today, stores them, and decrypts them once a CRQC exists. For secrets with confidentiality requirements exceeding the time-to-CRQC (state secrets, medical records, financial data, signed documents meant to remain valid for decades), waiting for "quantum computers to exist" is already too late — the ciphertext is already public. This is why NIST, NSA, and national agencies (e.g., Germany's BSI, France's ANSSI timelines) recommend beginning migration *now* for long-lived data, even though CRQC arrival is uncertain.

## 10. NIST PQC Timeline

| Year | Milestone |
|---|---|
| 2015–2016 | NIST issues call for proposals; 82 submissions received |
| 2017 | Round 1: 69 candidates advance to public scrutiny |
| 2019 | Round 2: 26 candidates; lattice schemes dominate |
| 2020 | Round 3: 7 finalists + 8 alternates; SIKE later broken |
| 2022 | Rainbow signature scheme broken; selections announced |
| Aug 2024 | FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA) published |
| 2024– | FN-DSA (Falcon) standardized as FIPS 206; deployment pilots |

The competition's open structure mattered: every candidate survived years of public cryptanalysis, and the two surprise breaks (SIKE in 2022 via Castryck–Decru-style isogeny attacks building on earlier work; Rainbow in 2022 via Beullens' attack on the unbalanced oil-and-vinegar structure) demonstrated that "years without breaks" is not proof of security — the same lesson ECC's SIDH failure taught.

## 11. Hybrid Key Exchange Mechanics

RFC 9370 (and its TLS 1.3 integration drafts) defines hybrid key shares: the client offers multiple key_share entries — e.g., X25519 and ML-KEM-768 — in one ClientHello. The server responds with shares for both; both sides compute two shared secrets and combine them:

```
s_hybrid = HKDF-Extract(salt, KDF(X25519_shared) || KDF(MLKEM_shared))
```

Security argument: if either component survives, the hybrid secret is secure — classical ECDH protects against "PQC has a bug" and PQC protects against "quantum computer exists." The cost: ~1KB extra handshake data and slightly more CPU — acceptable for browsers and servers, heavier for constrained IoT where pure-PQC or classical-only may be forced by size budgets.

OpenSSL 3.5+, BoringSSL, and major TLS stacks ship hybrid groups; Chrome enabled X25519MLKEM768 by default in 2024. Signal's PQXDH (used in the Signal protocol since 2023) similarly combines classical X25519/XEdDSA with Kyber-style KEM for the initial handshake, then ratchets forward with classical primitives — an example of hybridization at the protocol layer rather than the TLS layer.

## 12. Crypto-Agility: Design Patterns

**Inventory first.** You cannot migrate what you cannot find. Organizations need a cryptographic bill of materials (CBOM): every place RSA/ECC keys, certificates, DH parameters, and hardcoded curves appear — TLS terminators, code-signing, firmware signing, JWT libraries, database encryption, HSM configurations, payment terminals. NSA's Cybersecurity Information Sheets and CISA's guidance both emphasize inventory as phase zero.

**Abstraction layers.** Libraries should expose algorithm-agnostic interfaces — "sign this hash with the configured algorithm" — so swapping ECDSA for ML-DSA is a configuration change, not a rewrite. Go's `crypto` package and Java's JCA/JCE are examples of this pattern; the failure mode is hardcoded curve constants and bespoke ASN.1 parsing scattered across services.

**Protocol negotiation.** TLS already negotiates cipher suites and groups; PQC adds new groups rather than replacing old ones. Applications should prefer the strongest mutually supported option but must keep classical fallbacks during transition — removing classical crypto prematurely would break interop and provide no benefit while CRQC doesn't exist.

**Hybrid certificates.** During transition, certificates may carry both classical and PQC keys (composite signatures). The IETF LAMPS working group defines certificate formats; the practical blocker is chain size — ML-DSA signatures (~2.4KB) vs. ECDSA (~64B) means certificate chains grow 10–30×, hitting browser and middlebox limits. Compact certificate formats and PQ-only chains (once clients support them) are the likely end state.

## 13. Migration Playbook

1. **Classify data by lifetime.** Secrets that must stay confidential beyond ~2030 (the often-cited planning horizon for early CRQC) need PQC protection *now* because HNDL applies retroactively. Public data and short-lived sessions can wait.
2. **Inventory and prioritize.** VPN concentrators, email encryption, code signing for long-lived software, and root CA keys are high-value targets — a forged code-signing key is a decade-scale compromise.
3. **Upgrade libraries and protocols.** Enable hybrid key exchange in TLS terminators (one config change in most modern stacks); update SSH to OpenSSH ≥ 9.0 for sntrup761 hybrid; prefer PQC-capable libraries for new code.
4. **Plan certificate migration.** Internal PKIs can issue hybrid or PQ-only certificates ahead of public WebPKI support; monitor CA/B Forum and browser root programs for PQ trust-anchor timelines.
5. **Hardware and embedded.** Devices with 10+ year lifespans (industrial controllers, vehicles, medical devices, smart meters) are the hardest: firmware updates may be impossible, so design choices made at manufacture dominate. NIST's status reports on PQC for embedded/IoT track this space.
6. **Crypto-agility testing.** Regularly rotate and swap algorithms in staging; a migration that has never been exercised will fail during the real transition.

## 14. What Does NOT Need Migration

- **AES-128/256 and SHA-2/SHA-3**: Grover's quadratic speedup leaves AES-256 at ~128-bit quantum security; SHA-256 collision resistance drops to ~2^85 classical-equivalent quantum work but remains adequate; SHA-384/512 are preferred for long-term.
- **HMAC and HKDF**: built on hash functions — same quantum resistance as the underlying hash.
- **Random number generation**: unaffected.
- **Symmetric encryption modes**: AES-GCM remains the recommended AEAD; only key sizes and nonce-misuse resistance matter, unchanged by quantum.

The migration is specifically an *asymmetric cryptography* problem: RSA, finite-field DH, ECDH/ECDSA/EdDSA, and pairing-based schemes all fall to Shor's algorithm.

## 15. Risks and Open Questions

- **New mathematical breaks.** Lattice assumptions are ~20 years old — younger than RSA's 50. A future cryptanalytic breakthrough (like the SIDH break) could force a second migration. Algorithm agility and crypto-bill-of-materials are the hedge.
- **Side channels in new schemes.** PQC implementations are young; constant-time guarantees for NTT-based arithmetic and rejection sampling are less battle-tested than AES-NI/ECC field arithmetic. FIPS 203/204 mandate certain implementation properties; certified implementations are still rolling out.
- **Performance at scale.** ML-DSA signature verification is ~10× slower than ECDSA; at internet scale (every TLS handshake, every JWT) this has real cost implications — hardware acceleration and batch verification are active research areas.
- **Quantum random oracle / quantum-accessible adversaries.** Some PQC security proofs assume classical random oracles; quantum-accessible ROM results exist for most standardized schemes but remain an active proof-theoretic area.
- **Standards churn.** FIPS 206 (FN-DSA/Falcon) completed the signature set; additional schemes (e.g., HQC code-based KEM as backup, CROSS signature) are in draft — expect continued refinement through the decade.

## 15b. The Algorithm Families in More Depth

**Code-based cryptography.** The oldest PQC family (McEliece 1978): security rests on the hardness of decoding a random linear code — given a noisy codeword c = m·G + e, recover m. Classic McEliece uses Goppa codes with enormous public keys (~261KB–1MB) but has 45 years of cryptanalysis without a practical break — the most conservative choice, now positioned as a hedge/backup in some national strategies (e.g., France's PQC roadmap includes it). BIKE and HQC (Hamming quasi-cyclic) are the round-4 code-based KEM candidates, offering smaller keys (~2-5KB) at moderate security.

**Hash-based signatures.** SLH-DSA (SPHINCS+) builds signatures from hash function security alone — no number-theoretic assumptions. The construction uses hypertrees of few-time signatures (WOTS+/XMSS-style one-time signatures aggregated via Merkle trees); signing is slow (~ms–s) and signatures large (~8-50KB), but it is the most future-proof choice: even if every lattice assumption collapses, hash-based signatures survive as long as SHA-2/3 does. Stateless operation (SPHINCS+ vs. stateful XMSS/LMS) is what makes it deployable — stateful schemes risk catastrophic key reuse if state is lost.

**Isogeny-based (post-mortem).** SIKE's August 2022 break by Castryck–Decru used auxiliary torsion-point images that were believed safe; the attack recovered keys in about an hour on a laptop. SQIsign (SeaSign-style isogeny signatures) uses a different construction — the group action on ideal classes rather than torsion points — and survived the attack surface that killed SIDH, but remains complex and slow; it is in NIST's additional-signature pipeline rather than the primary standards.

**Multivariate.** Rainbow and GeMSS relied on the hardness of solving systems of multivariate quadratic equations over finite fields — broken (Rainbow 2022) or impractical; the family is effectively abandoned.

**Symmetric impact quantified.** Under Grover, an n-bit key offers n/2-bit quantum security. Thus AES-128 drops to ~64-bit-equivalent — borderline; AES-192 ~96-bit — acceptable short-term; AES-256 ~128-bit — the recommended choice for long-lived encrypted data. SHA-256's collision resistance falls from 2^128 to ~2^85 quantum work (BHT algorithm); SHA-384/512 or SHA3 variants are preferred where collision resistance matters long-term (signatures, certificates). Preimage resistance drops only quadratically as well — SHA-256 remains ~2^128 quantum for preimage, still fine.

## 15c. Quantum-Safe vs. Quantum-Resistant vs. Quantum-Proof

These terms are often conflated:

- **Quantum-resistant**: classical algorithms with no known efficient quantum attack — this describes all of PQC. The guarantee is "we believe no quantum algorithm breaks this," resting on unproven complexity assumptions.
- **Quantum-safe**: systems designed so that *even if* the underlying assumptions fail, some layer survives — typically achieved via hybridization (classical + PQC) or defense in depth. A hybrid TLS handshake is quantum-safe in this sense.
- **Quantum-proof / information-theoretic**: security independent of computational assumptions — QKD's key distribution, one-time pad. Almost nothing else qualifies; even AES is only computationally secure.

The practical reading: PQC gives quantum-resistance; hybrid deployments approximate quantum-safe; only QKD-style protocols achieve information-theoretic guarantees, and only for key exchange.

## 15d. Deployment Case Studies

**Google & Cloudflare experiments (2023–2024).** Both ran large-scale hybrid X25519+Kyber (now ML-KEM) key exchange experiments covering a substantial fraction of their TLS traffic. Findings: handshake latency increased by a few milliseconds at most, bandwidth overhead ~1KB per handshake, no measurable user-facing degradation. Chrome enabled hybrid key exchange by default in Chrome 124 (2024), making ML-KEM the first PQC algorithm deployed at browser scale.

**OpenSSH.** Since OpenSSH 9.0 (April 2022), `sntrup761x25519-sha512` is the default key-exchange method — a hybrid of NTRU Prime (code/lattice family) and X25519. This quietly put PQC on every SSH connection to updated servers years before TLS hybrid was standardized.

**Signal.** PQXDH (2023) added Kyber-style KEM to the X3DH handshake for initial session establishment; subsequent ratcheting stays classical. The deployment demonstrated that hybrid PQC works in a protocol where forward secrecy and post-compromise security are carefully reasoned about — not just bolted onto TLS.

**VPNs and IPsec.** IKEv2 has drafts for PQC key exchange; WireGuard experiments use hybrid shared secrets. Performance overhead is modest because key exchange happens once per session.

**Enterprise PKI.** Let's Encrypt and commercial CAs began issuing hybrid or PQ test certificates in 2024–2025; the CA/B Forum's baseline requirements are expected to mandate PQ support on defined timelines. Until then, enterprises run internal PQ hierarchies for high-value systems.

## 15e. Performance Numbers (Approximate, Reference Hardware)

| Operation | Classical (ECDSA P-256 / X25519) | PQC (ML-DSA-65 / ML-KEM-768) |
|---|---|---|
| Key generation | ~50 µs | ~30–100 µs |
| Sign / encapsulate | ~60 µs | ~200–500 µs |
| Verify / decapsulate | ~110 µs | ~100–300 µs |
| Public key size | 32–64 B | ~1,200–1,950 B |
| Signature / ciphertext | ~64–71 B | ~2,420 B / ~1,080 B |

The verification gap matters most: ML-DSA verify is roughly 2–5× ECDSA on modern x86 with AVX2; on constrained devices the gap widens. Falcon (FN-DSA) closes most of the signature-size gap (~666–1,280 B signatures) at the cost of implementation complexity (FFT with floating-point — constant-time implementations exist but are delicate).

## 16. Exercises

1. Estimate the qubit count needed for Shor's algorithm on RSA-2048 vs. ECC P-256 — why is the ECC case similar? (Hint: both reduce to period-finding on a group of size ~2^2048 vs ~2^256; the quantum circuit depth differs.)
2. Compute the quantum security of AES-128 under Grover: how many quantum operations for key search, and is it within reach of any plausible adversary?
3. Design a hybrid KEM combining X25519 and ML-KEM-768: write the key-schedule pseudocode and argue security under "at least one component secure."
4. A company stores patient genomic data encrypted with RSA-2048 TLS today. Apply HNDL reasoning: what is the latest safe date to migrate, assuming CRQC plausibly arrives 2035?
5. Compare certificate-chain sizes for ECDSA P-256 vs. ML-DSA-65 end-entity + intermediate + root, and identify where the size pressure lands (TLS handshake, OCSP, path building).
6. Research NSA CNSA 2.0 timeline requirements and list which algorithms it mandates for national-security systems by 2030–2033.

## 17. Further Reading

- NIST IR 8547 (initial PQC standards report) and the FIPS 203/204/205/206 documents.
- Mosca, *Cybersecurity in an era with quantum computers* — the HNDL framework.
- Gidney & Ekerå, *How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits* (2019).
- Alagic et al., *Status Report on the Third Round of the NIST PQC Standardization Process*.
- RFC 9370 (multiple credential shares in TLS 1.3) and the IETF LAMPS PQC certificate drafts.
- CISA/NSA joint guidance on PQC migration; BSI and ANSSI national PQC roadmaps for comparative timelines.
