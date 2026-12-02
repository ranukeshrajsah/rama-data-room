---
id: cr-006
title: "Digital Signatures: RSA, DSA, ECDSA, and EdDSA"
domain: cryptography
subdomain: digital_signatures
abstract: "Digital signature schemes: RSA signatures (PKCS#1 v1.5, PSS), DSA and ECDSA, Ed25519/EdDSA, Schnorr signatures, formal security (EUF-CMA), hash function role, implementation pitfalls, and the evolution from RSA dominance to elliptic curve signatures."
keywords: [digital signature, RSA-PSS, ECDSA, Ed25519, Schnorr, EUF-CMA, PKCS1, signature scheme]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["FIPS 186-4/186-5 DSA/ECDSA/EdDSA", "RFC 8032 EdDSA", "PKCS#1 v2.2", "Boneh & Shoup — A Graduate Course in Applied Cryptography"]
evidence_class: officially_specified
related: [cr-001, cr-004, cr-007]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/06_digital_signatures.md
document_type: document
last_reviewed: 2026-11-25
---

# Digital Signatures

Digital signatures provide **authenticity** (who signed), **integrity** (message unchanged), and **non-repudiation** (signer can't deny) — the asymmetric counterpart to MACs.

## 1. Formal Definition and Security

A signature scheme:

- **KeyGen**: (pk, sk) ← KGen(1^λ)
- **Sign**: σ = Sign(sk, m)
- **Verify**: Ver(pk, m, σ) → accept/reject

Security: **EUF-CMA** — adversary with signing oracle cannot produce valid signature on new message. Stronger: SUF-CMA prevents signature malleability.

## 2. RSA Signatures

Based on RSA trapdoor permutation (treatise on key exchange covers RSA math):

- **Textbook RSA**: σ = m^d mod n — **insecure** — existential forgery possible without private key (multiplicative property).
- **PKCS#1 v1.5**: padded encoding — EMSA-PKCS1-v1_5 adds DigestInfo prefix + padding — existentially unforgeable under RSA assumption but **malleable** (padding oracle attacks — Bleichenbacher 1998, 2018 variants).
- **RSA-PSS** (Probabilistic Signature Scheme): randomized padding with salt — provably EUF-CMA under RSA assumption in ROM; standardized in PKCS#1 v2.1+, FIPS 186-4. **Current recommendation** for RSA signatures.

## 3. DSA (Digital Signature Algorithm)

FIPS 186-4 standard — discrete logarithm based:

- **Parameters**: prime p, generator g, private key x, public key y = g^x mod p.
- **Signing**: random k per signature — r = (g^k mod p) mod q, s = k⁻¹(H(m) + xr) mod q.
- **Verification**: check s·g^(H(m)·s⁻¹) ... standard verification equation.
- **Security**: 2048-bit p minimum (3072 recommended); 160-bit q subgroup.
- **Nonce reuse catastrophic**: same k for two signatures → private key recovery (Sony PS3 fail0verflow 2010 — reused k exposed signing key).

## 4. ECDSA (Elliptic Curve DSA)

DSA on elliptic curves — shorter keys, faster operations:

- **Curve**: secp256r1 (NIST P-256), secp256k1 (Bitcoin), Curve25519 (Ed25519's curve).
- **Security**: 256-bit curve ≈ 128-bit security — equivalent to RSA-3072.
- **Same nonce vulnerability**: k reuse → private key recovery — many real-world breaches (Android Bitcoin wallet 2013, various blockchain thefts).
- **Implementation complexity**: side-channel resistant ECDSA requires constant-time scalar multiplication — notoriously hard to implement correctly.
- **FIPS 186-4/186-5**: standardized curves (P-256, P-384, P-521).

## 5. EdDSA (Ed25519)

Deterministic signatures — modern standard:

- **Design**: Edwards-curve Digital Signature Algorithm — Schnorr-like on twisted Edwards curves.
- **Deterministic**: nonce derived from message hash + secret key — **no RNG required**, no nonce reuse possible.
- **Fast**: ~2× faster verification than ECDSA; batch verification possible.
- **Side-channel resistant**: designed for constant-time implementation — no secret-dependent branches.
- **Small signatures**: 64 bytes (vs. ECDSA's ~70-72).
- **RFC 8032**: standardized; used in SSH, Signal, WireGuard (as of recent versions), age encryption, minisign.
- **Ed448**: higher security variant (224-bit security).

## 6. Schnorr Signatures

Theoretical foundation of EdDSA and modern signature schemes:

- **Design**: proof of knowledge of discrete log via Fiat-Shamir — simpler than DSA/ECDSA.
- **Security**: EUF-CMA in ROM under discrete log assumption.
- **Batch verification**: aggregate many signatures — efficient for certificates, blockchain.
- **Variants**: BIP-340 (Bitcoin Taproot), MuSig (multi-signatures), FROST (threshold signatures).

## 7. Hash Function Role

Signatures sign **hashes** of messages, not messages directly:

- **Efficiency**: signature size independent of message length.
- **Second-preimage requirement**: attacker must not find m' ≠ m with H(m') = H(m) — hash must be collision-resistant.
- **Message recovery**: some schemes (RSA with message recovery) embed message in signature — rarely used.

## 8. Implementation Pitfalls

- **Nonce management**: ECDSA/DSA nonce reuse → key recovery; use deterministic k (RFC 6979) or EdDSA.
- **Encoding issues**: ECDSA malleability — (r, s) and (r, n-s) both valid; normalize s to lower half.
- **Curve validation**: verify public keys are on the curve — invalid curve attacks.
- **Algorithm confusion**: RSA-PKCS1 vs PSS parsing differences — Bleichenbacher-style attacks.
- **Side channels**: ECDSA scalar multiplication timing — constant-time required.

## 9. Summary

Digital signatures provide authenticity, integrity, non-repudiation. RSA-PSS is the current RSA standard (PKCS#1 v1.5 deprecated). DSA/ECDSA require careful nonce management — reuse is catastrophic; EdDSA (Ed25519) eliminates this via deterministic nonces and is the modern recommendation. Schnorr signatures underpin EdDSA and enable advanced constructions (threshold, aggregate). Implementation security — constant-time, proper encoding, algorithm agility — is as critical as mathematical security.

## 10. RSA-PSS Internals

### 10.1 The EMSA-PSS Encoding

RSA-PSS (Probabilistic Signature Scheme) uses randomized padding with a salt. The EMSA-PSS encoding (RFC 8017) proceeds as follows, producing an encoded message EM of emLen octets:

1. **Hash the message**: mHash = H(M), hLen octets.
2. **Generate salt**: a random octet string of length sLen (commonly equal to hLen).
3. **Form M′**: M′ = mHash ‖ salt.
4. **Hash again**: H = H(M′) — this is the "hash of the hash plus salt" that binds the salt to the message.
5. **Padding string**: PS = 0x00 repeated (emLen − sLen − hLen − 2) octets.
6. **Data block**: DB = PS ‖ 0x01 ‖ mHash ‖ salt — length emLen − 1 octets; the 0x01 separator makes the boundary between padding and data unambiguous.
7. **Mask**: dbMask = MGF(H, emLen − hLen − 1) where MGF is a mask generation function (MGF1 with the same hash, or SHAKE for SHA-3 based variants); maskedDB = DB ⊕ dbMask.
8. **Assemble**: EM = maskedDB ‖ H ‖ 0xbc — maskedDB is emLen − hLen − 1 octets, H is hLen octets, and 0xbc is the trailer.

Verification reverses the process: check the trailer, recover H, regenerate dbMask from H, unmask maskedDB to recover DB, verify the 0x01 separator sits exactly where expected, extract mHash and salt, recompute H = H(mHash ‖ salt), and compare.

The key properties:

- **Randomized**: the salt makes every signature on the same message different — the signature is probabilistic, not deterministic.
- **Salt binding**: the salt is hashed into H, which is then used as the MGF seed — an attacker cannot choose the salt to control the masked DB.
- **Provable security**: the Fujisaki–Okamoto–Pointcheval–Stern reduction (1997) proves RSA-PSS is EUF-CMA secure in the random oracle model under the RSA assumption — among the first practical signatures with a rigorous proof.

### 10.2 Why PSS Fixed PKCS#1 v1.5's Problems

PKCS#1 v1.5 uses deterministic padding: EM = 0x00 ‖ 0x01 ‖ PS ‖ 0x00 ‖ DigestInfo ‖ H(m), where PS is zero padding. The padding structure is fixed and publicly known — an attacker who sees one signature can produce related signatures by manipulating the padding bytes. Bleichenbacher's 1998 attack exploited the malleability of this encoding to forge signatures without the private key, by querying a verification oracle that revealed whether a manipulated encoding was "close" to valid.

PSS's randomized salt prevents this entirely: the signature is probabilistic, so the attacker cannot predict the padding structure. The MGF1 masking makes the encoded message pseudorandom — the attacker cannot control any bits of the signature except through the hash of the message.

### 10.2 Why PSS Fixed PKCS#1 v1.5's Problems

PKCS#1 v1.5 uses deterministic padding: EM = 0x00 ‖ 0x01 ‖ PS ‖ 0x00 ‖ DigestInfo ‖ H(m). The padding is all zeros except the DigestInfo prefix — this creates a malleability: an attacker who sees one signature can produce related signatures by manipulating the padding. Bleichenbacher's 1998 attack exploited this to forge signatures without the private key.

PSS's randomized salt prevents this: the signature is probabilistic, so the attacker cannot predict the padding structure. The MGF1 masking makes the encoded message pseudorandom — the attacker cannot control any bits of the signature except through the hash.

## 11. DSA/ECDSA Nonce Management

### 11.1 RFC 6979 Deterministic Nonces

RFC 6979 specifies deterministic nonce generation for DSA/ECDSA: k is derived from H(m) and the private key x via a PRF. This eliminates RNG dependence and nonce reuse:

k = PRF_x(H(m)) where PRF is HMAC-DRBG or similar.

The deterministic approach is secure because:
- The nonce depends on the message — different messages get different nonces.
- The nonce depends on the private key — an attacker who sees k cannot compute it without x.
- No RNG failure modes — the nonce is always well-defined.

This is the recommended approach for ECDSA/DSA when EdDSA is not available. Many libraries now implement RFC 6979 by default.

### 11.2 Nonce Reuse Catastrophes

The Sony PlayStation 3 fail0verflow attack (2010) is the canonical example: Sony's ECDSA implementation used a fixed nonce k for all signatures. Given two signatures (r, s₁) and (r, s₂) on different messages with the same r (indicating same k), the private key is recovered:

s₁ = k⁻¹(H(m₁) + xr) mod n
s₂ = k⁻¹(H(m₂) + xr) mod n

Subtracting: s₁ − s₂ = k⁻¹(H(m₁) − H(m₂)) mod n
=> k = (H(m₁) − H(m₂)) / (s₁ − s₂) mod n
=> x = (s₁·k − H(m₁)) / r mod n

This broke PS3's signing in days. Similar attacks have hit Android Bitcoin wallets (2013), various blockchain projects, and IoT devices with poor RNG.

## 12. Schnorr Signatures and the Fiat-Shamir Transform

### 12.1 The Schnorr Identification Protocol

Schnorr signatures are based on a three-move identification protocol:

1. **Commitment**: prover sends R = r·G (or g^r in finite fields).
2. **Challenge**: verifier sends random challenge c.
3. **Response**: prover sends s = r + c·x (where x is the secret key).

The verifier checks: s·G = R + c·Y where Y = x·G is the public key.

This is a proof of knowledge of x — the prover must know x to produce valid (R, s) pairs. The protocol is honest-verifier zero-knowledge: the transcript (R, c, s) can be simulated without knowing x.

### 12.2 The Fiat-Shamir Transform

To make Schnorr signatures non-interactive (no verifier challenge), the Fiat-Shamir transform replaces the verifier's random challenge with a hash of the commitment and message:

c = H(R ‖ m)

This is secure in the random oracle model — the hash acts as a random oracle, providing the same security as a random challenge. The resulting signature is (R, s) — compact and efficient.

EdDSA (Ed25519) is essentially Schnorr signatures on Edwards curves with deterministic nonce generation — combining the simplicity of Schnorr with the safety of deterministic nonces.

### 12.3 Batch Verification

Schnorr signatures support batch verification: to verify n signatures (Rᵢ, sᵢ) on messages mᵢ, check:

Σ sᵢ·G = Σ Rᵢ + Σ cᵢ·Yᵢ

where cᵢ = H(Rᵢ ‖ mᵢ). This reduces n verification equations to one — a significant speedup for certificate chains, blockchain validation, and high-throughput systems.

## 13. Threshold and Aggregate Signatures

### 13.1 Threshold Signatures

Threshold signatures distribute signing power among n parties, requiring t-of-n to produce a signature:

- **FROST** (Flexible Round-Optimized Schnorr Threshold): two-round protocol, secure against adaptive adversaries.
- **GG20** (Gennaro–Goldfeder): ECDSA threshold — more complex, used in cryptocurrency custody.
- **MuSig2**: two-round MuSig for Bitcoin Taproot — aggregate signatures from multiple signers.

These are used in cryptocurrency custody (multi-sig wallets), distributed certificate authorities, and any system where no single party should hold the full signing key.

### 13.2 Aggregate Signatures

Aggregate signatures combine multiple signatures into one:

- **BLS signatures**: support aggregation — Σ σᵢ is a valid signature on the set of messages.
- **MuSig**: aggregate Schnorr signatures — used in Bitcoin Taproot for key aggregation.

Aggregation reduces signature size and verification time — important for blockchain scalability.

## 14. Side-Channel Resistance in Signatures

### 14.1 Constant-Time Requirements

ECDSA and EdDSA scalar multiplication must be constant-time — no secret-dependent branches, table lookups, or memory access patterns. A timing attack can recover the private key bit-by-bit:

- **Double-and-add scalar multiplication**: leaks bits of the scalar through timing — must use constant-time algorithms.
- **Table lookups**: precomputed tables indexed by secret bits leak via cache timing — must use constant-time tables or algorithms.
- **Ed25519**: designed for constant-time implementation — the ref10 implementation is constant-time by construction.

### 14.2 Blinding and Masking

For implementations that cannot be fully constant-time, **blinding** randomizes the computation:

- **Scalar blinding**: multiply the scalar by a random value and adjust the result.
- **Point blinding**: add a random point to the base point.

These techniques reduce timing leakage but don't eliminate it — constant-time algorithms are preferred.

## 15. Implementation Pitfalls Summary

- **Nonce management**: ECDSA/DSA nonce reuse → key recovery; use RFC 6979 or EdDSA.
- **Encoding issues**: ECDSA malleability — (r, s) and (r, n−s) both valid; normalize s.
- **Curve validation**: verify public keys are on the curve — invalid curve attacks.
- **Algorithm confusion**: RSA-PKCS1 vs PSS parsing differences — Bleichenbacher-style attacks.
- **Side channels**: ECDSA scalar multiplication timing — constant-time required.
- **Weak randomness**: deterministic nonces (EdDSA) or RFC 6979 eliminate RNG dependence.
- **Key generation**: ensure private keys have sufficient entropy — weak RNG has compromised many systems.

## 16. Exercises

1. Implement RSA-PSS signing and verification in pseudocode. Explain why the salt is necessary and what happens if it's omitted.
2. Given two ECDSA signatures with the same r value (same nonce k) on different messages, derive the private key. Show the algebra.
3. Explain the Fiat-Shamir transform: why does replacing the verifier's random challenge with H(R ‖ m) preserve security? What is the role of the random oracle?
4. Design a threshold signature scheme using Shamir's secret sharing: how do n parties jointly produce a signature without any single party knowing the full private key?
5. Compare ECDSA and EdDSA for a resource-constrained device: which is faster? Which is easier to implement correctly? Which is more side-channel resistant?
6. A signature scheme is EUF-CMA secure. Is it necessarily secure against *selective* forgery? What additional property is needed?
7. Explain why Schnorr signatures support batch verification but ECDSA does not. What is the mathematical property that enables aggregation?

## 17. Further Reading

- FIPS 186-4/186-5 — DSA, ECDSA, EdDSA standards.
- RFC 8032 — EdDSA specification.
- PKCS#1 v2.2 — RSA-PSS.
- Boneh & Shoup, *A Graduate Course in Applied Cryptography* — signature theory.
- Schnorr, "Efficient Identification and Signatures for Smart Cards" (1989).
- Bernstein et al., "EdDSA for more curves" — EdDSA generalization.

## 18. Additional Depth: Advanced Signature Topics

### 18.1 Message Recovery Signatures

Most signature schemes sign a hash of the message — the signature alone doesn't contain the message. **Message recovery signatures** embed the message (or part of it) in the signature, allowing recovery of the message from the signature alone:

- **RSA with message recovery**: the message is encoded in the signature's padding — verification recovers the message. Rarely used because it limits message size to the signature size.
- **Nyberg–Rueppel**: DSA variant with message recovery.
- **ECNR (Elliptic Curve Nyberg–Rueppel)**: ECDSA variant with message recovery.

Message recovery is useful for bandwidth-constrained channels (e.g., SMS) where sending a separate signature and message is wasteful, but it complicates security analysis and is rarely deployed.

### 18.2 Signature Malleability and SUF-CMA

A signature scheme is **malleable** if an adversary can transform a valid signature σ on m into a different valid signature σ' on the same m. ECDSA is malleable: (r, s) and (r, n − s) are both valid signatures on the same message — this is because the verification equation is symmetric in s.

SUF-CMA (Strong EUF-CMA) security prevents this: the adversary cannot produce a different valid signature even on a previously-signed message. EdDSA achieves SUF-CMA because its deterministic nonce makes each signature unique — there's no alternative valid signature for the same message.

Malleability matters for protocols that use signatures as unique identifiers or in consensus protocols where signature uniqueness is required (e.g., blockchain validators must produce distinct signatures).

### 18.3 Post-Quantum Signature Transition

Quantum computers threaten RSA, DSA, ECDSA, and EdDSA via Shor's algorithm — all are based on factoring or discrete logarithms. NIST's post-quantum signature standards (FIPS 204/205, finalized 2024):

- **ML-DSA** (Module-Lattice Digital Signature Algorithm, formerly CRYSTALS-Dilithium): lattice-based, relatively compact signatures (~2-3 KB).
- **SLH-DSA** (Stateless Hash-Based Digital Signature, formerly SPHINCS+): hash-based, conservative security, larger signatures (~8-50 KB).
- **FN-DSA** (FFT over NTRU-Lattice, formerly Falcon): lattice-based, smallest signatures but complex implementation.

The transition strategy is **hybrid signatures**: sign with both classical and post-quantum algorithms — if either survives, the signature is secure. This is being deployed in TLS, SSH, and other protocols during the transition period.

### 18.4 Signature Aggregation Security

Aggregate signatures combine multiple signatures into one — efficient for blockchain and certificate chains. However, aggregation introduces new attack surfaces:

- ** Rogue key attacks**: an adversary registers a public key that cancels out others in the aggregate — mitigated by proof-of-possession requirements.
- **Key substitution**: an attacker replaces a public key in the aggregation — mitigated by binding keys to identities.
- **Wagner's algorithm**: for BLS signatures, Wagner's generalized birthday attack can forge aggregate signatures if the adversary controls enough keys — mitigated by requiring proofs of possession.

These attacks are why aggregate signature schemes require careful protocol design — the mathematical aggregation is secure, but the surrounding protocol must prevent key manipulation.

### 18.5 Deterministic vs. Probabilistic Signatures

EdDSA's deterministic nonces eliminate RNG dependence but introduce a subtle issue: if the same private key signs the same message twice, the signatures are identical. This is fine for most uses but problematic for protocols that require signature uniqueness (e.g., some consensus protocols). The solution is to include a unique identifier in the message or use a different signature scheme for those protocols.

Probabilistic signatures (RSA-PSS, randomized ECDSA) produce different signatures for the same message — this can be a feature (signature unlinkability) or a bug (replay attacks if the protocol doesn't handle duplicates).

### 18.6 Signature Verification Performance

Signature verification is typically much faster than signing — this asymmetry is exploited in certificate chains (verify many signatures quickly) and blockchain validation (verify thousands of signatures per second). ECDSA verification requires two scalar multiplications; EdDSA verification requires one — EdDSA is roughly 2× faster for verification. Batch verification (Schnorr, BLS) provides further speedups by aggregating multiple verifications into one equation — critical for scaling certificate transparency logs and blockchain networks.
