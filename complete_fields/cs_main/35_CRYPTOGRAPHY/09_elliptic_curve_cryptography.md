---
id: cr-009
title: "Elliptic Curve Cryptography"
domain: cryptography
subdomain: ecc
abstract: "Elliptic curve mathematics for cryptography: curve equations, point arithmetic, the elliptic curve discrete logarithm problem, standard curves (NIST, Curve25519, secp256k1), pairing-based cryptography (BLS, Boneh-Franklin), isogeny-based crypto and its 2022 break, and ECC implementation considerations."
keywords: [elliptic curve, ECC, ECDLP, Curve25519, secp256k1, pairing, BLS signature, isogeny]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Hankerson, Menezes, Vanstone — Guide to ECC", "Bernstein — Curve25519 paper", "FIPS 186-4/186-5", "Castryck-Decru 2022 SIDH break"]
evidence_class: mathematically_proven
related: [cr-008, cr-006, cr-010]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/09_elliptic_curve_cryptography.md
document_type: document
last_reviewed: 2026-11-25
---

# Elliptic Curve Cryptography

ECC provides the same security as RSA/DH with much smaller keys — 256-bit ECC ≈ 3072-bit RSA. It underpins modern TLS, Bitcoin, Signal, and most contemporary cryptographic systems.

## 1. Elliptic Curve Mathematics

An elliptic curve over finite field F_p is defined by:

**y² = x³ + ax + b (mod p)**

with discriminant 4a³ + 27b² ≠ 0 (ensures nonsingular curve).

Points on the curve form an abelian group under geometric addition:

- **Point addition**: P + Q — draw line through P,Q, intersect curve at third point, reflect over x-axis.
- **Point doubling**: P + P — tangent line at P.
- **Scalar multiplication**: k·P — repeated addition/doubling — the cryptographic operation.

**Group order**: number of points on curve — prime order subgroups preferred for crypto.

## 2. The ECDLP

The security assumption: given points P and Q = k·P on curve, finding k is computationally infeasible.

- **Best attacks**: Pollard's rho algorithm — O(√n) — exponential in key size.
- **No subexponential attacks**: unlike finite-field DH, no index calculus equivalent exists for general curves.
- **Small subgroup attacks**: if curve order has small factors, attacker can recover key bits — curves must have prime or near-prime order.
- **Invalid curve attacks**: malicious public keys on different curves with small subgroups — must validate points.

## 3. Standard Curves

### 3.1 NIST curves

- **P-256 (secp256r1)**: FIPS 186-4 standard — used in TLS, government systems.
- **P-384, P-521**: higher security variants.
- **Concern**: NSA-designed constants — unexplained seed values; some distrust ("nothing-up-my-sleeve" principle violated) — SafeCurves project evaluates rigorously.

### 3.2 Curve25519 family

- **Curve25519**: Montgomery curve by Bernstein — designed for safety (complete formulas, no exceptional cases), speed.
- **X25519**: ECDH on Curve25519 — used in TLS 1.3, WireGuard, Signal.
- **Ed25519**: Edwards curve signature — same security as X25519, different curve form.
- **Design principles**: rigid generation (nothing-up-my-sleeve), complete addition formulas, twist security.

### 3.3 secp256k1

Bitcoin's curve — Koblitz curve (efficient endomorphisms) — faster scalar multiplication; used in Bitcoin, Ethereum.

### 3.4 Other curves

- **Brainpool**: European standard, alternative to NIST.
- **Curve448/Ed448**: higher security (224-bit).
- **FourQ, SIKE** (broken): research curves — SIKE (isogeny-based) broken 2022.

## 4. Pairing-Based Cryptography

Pairings (bilinear maps) enable advanced schemes:

- **Definition**: map e: G₁ × G₂ → G₃ — bilinear, non-degenerate, computable.
- **Types**: Type 1 (symmetric — insecure now), Type 2 (efficient), Type 3 (most efficient, asymmetric groups).
- **BLS signatures**: Boneh-Lynn-Shacham — aggregate signatures, threshold signatures, used in Ethereum consensus (BLS12-381 curve).
- **Boneh-Franklin IBE**: identity-based encryption — encrypt to email address, no certificate needed.
- **Attribute-based encryption**: fine-grained access control.
- **zk-SNARKs**: pairings enable efficient proof systems (treatise 35/12).

## 5. Isogeny-Based Cryptography — The Cautionary Tale

**SIDH** (Supersingular Isogeny Diffie-Hellman) was a leading PQC candidate — compact keys, fast.

- **2022 break**: Castryck-Decru attack — recovered secret keys in hours using auxiliary torsion point information that was supposed to be safe.
- **Lesson**: "no known attack" for years ≠ security; new mathematical techniques can break schemes suddenly; isogeny-based crypto largely abandoned for key exchange (SQIsign remains for signatures — different construction).

## 6. Implementation Considerations

- **Constant-time**: scalar multiplication must be constant-time — timing leaks key bits; use Montgomery ladder (X25519) or complete formulas (Ed25519).
- **Point validation**: verify public keys on curve and correct subgroup — invalid curve attacks.
- **Twist security**: ensure twist has large prime order — small subgroup attacks on twist.
- **Randomness**: nonce generation for ECDSA — RFC 6979 deterministic nonces prevent RNG failures.
- **Side channels**: power analysis on ECC — masking, blinding required for hardware tokens.

## 7. ECC vs. RSA

| Property | ECC (256-bit) | RSA (3072-bit) |
|---|---|---|
| Key size | 256 bits | 3072 bits |
| Signature size | ~64 bytes | ~384 bytes |
| Performance | Faster sign/verify | Slower, larger |
| Quantum threat | Shor's algorithm | Shor's algorithm |
| Maturity | Younger, less deployed | Older, more scrutiny |

ECC is the modern preference for new systems — smaller, faster, equally secure classically; both broken by quantum (treatise 35/15).

## 8. Summary

Elliptic curve cryptography provides efficient public-key operations on curve groups. Security rests on ECDLP — exponential hardness for properly chosen curves. Curve25519/Ed25519 are the modern standards — designed for safety and constant-time implementation. NIST curves remain for compatibility. Pairing-based crypto enables advanced schemes (BLS, IBE, zk-SNARKs). SIDH's 2022 break demonstrates that mathematical assumptions can fail suddenly — algorithm agility is essential.

## 9. The Group Law in Detail

The geometric description of point addition hides an algebraic formula that is what actually gets implemented. For a short Weierstrass curve y² = x³ + ax + b over F_p with P = (x₁, y₁) and Q = (x₂, y₂), P ≠ Q and P ≠ −Q:

- Slope: λ = (y₂ − y₁)/(x₂ − x₁) mod p
- Sum: x₃ = λ² − x₁ − x₂ mod p, y₃ = λ(x₁ − x₃) − y₁ mod p

For doubling (P = Q, y₁ ≠ 0):

- Slope: λ = (3x₁² + a)/(2y₁) mod p
- Same formulas for x₃, y₃ with x₂ = x₁, y₂ = y₁.

P + (−P) = O (the point at infinity), and O + P = P. The identity element is the point at infinity, not a finite point, which is why implementations represent it specially (e.g., x = 0 sentinel in projective coordinates).

**Projective coordinates.** Implementations almost never use affine coordinates because each addition would require a modular inversion — a relatively expensive extended-Euclidean operation that is also hard to make constant-time. Jacobian coordinates (X, Y, Z) represent the affine point (X/Z², Y/Z³), and projective formulas for addition and doubling use only multiplications and additions — no inversions — until the very end, when a single inversion converts back. The trade-off: more multiplications per operation but a much more regular memory and timing profile.

**Scalar multiplication via double-and-add.** The naive left-to-right binary method processes bits of k from MSB to LSB: maintain R = O; for each bit b of k: R = 2R; if b = 1 then R = R + P. This costs at most 2·⌈log₂ k⌉ group operations. Windowed methods (fixed-window wNAF) precompute small multiples and reduce the number of additions at the cost of table storage — relevant both for speed and for cache side-channel analysis.

**The Montgomery ladder.** For curves in Montgomery form By² = x³ + Ax² + x, the ladder computes k·P using only the x-coordinate, with a differential-addition chain that has a fixed operation pattern independent of the bits of k. This is why X25519 is naturally constant-time: there are no secret-dependent branches, no secret-dependent table lookups, and the sequence of field operations is identical for every scalar. A worked example on the small curve y² = x³ + 2x + 2 over F₁₇ (order 19) illustrates the group: the point G = (5, 1) generates the group, and 2G = (6, 3), 3G = (10, 6), 4G = (3, 1), and so on — students can verify the chord-and-tangent construction by hand and observe that G + (−G) = O.

## 10. ECDSA: A Worked Protocol

The Elliptic Curve Digital Signature Algorithm (ECDSA, FIPS 186-4/186-5) is the workhorse signature of TLS, SSH, and Bitcoin. Its correctness proof is a clean exercise in algebra.

**Key generation.** Choose curve with base point G of prime order n. Pick private key d ∈ [1, n−1] uniformly at random. Public key Q = d·G.

**Signing message m.**
1. Compute z = leftmost N bits of H(m) — the hash truncated to the bit-length of n.
2. Choose ephemeral nonce k ∈ [1, n−1].
3. Compute R = k·G; let r = R.x mod n. If r = 0, restart.
4. Compute s = k⁻¹(z + r·d) mod n. If s = 0, restart.
5. Output (r, s).

**Verification.** Given (r, s), public key Q:
1. Check r, s ∈ [1, n−1].
2. Compute w = s⁻¹ mod n, u₁ = z·w mod n, u₂ = r·w mod n.
3. Compute X = u₁·G + u₂·Q; let v = X.x mod n.
4. Accept iff v = r.

**Correctness argument.** Since R = k·G, we have k·G.x ≡ r. The verifier computes u₁·G + u₂·Q = w(z·G + r·d·G) = w(z + r·d)·G = (z + r·d)/s · G. Substituting s = k⁻¹(z + r·d) gives w·s = (z + r·d)·s⁻¹ · ... more directly: w(z + rd) = (z + rd)/s, and since s = (z + rd)/k mod n, we get (z + rd)/s = k mod n. Therefore the verifier's point equals k·G = R, so v = r and the signature verifies. The argument fails only with probability ~2/n if r does not uniquely determine x (two points share an x-coordinate, P and −P), which is negligible for large n.

**The nonce is everything.** Two catastrophic failure modes: (i) reusing k for two signatures leaks d algebraically — given (r, s₁) and (r, s₂) for the same r, d = (s₁z₂ − s₂z₁)/(r(s₂ − s₁)) mod n; this exact failure occurred in the 2010 PlayStation 3 ECDSA nonce reuse and repeatedly in embedded wallets. (ii) Biased or predictable nonces leak key bits — the "Minerva" and "TPM-Fail" attacks exploited partial nonce leakage. RFC 6979 replaces random k with a deterministic function of the private key and message hash (HMAC_DRBG construction), eliminating RNG dependence while remaining compatible with verifiers.

## 11. Security Levels and Curve Selection

Matching key sizes to security targets (NIST SP 800-57 style):

| Security level | ECC | RSA/DH | Symmetric |
|---|---|---|---|
| 112 bits | 224 | 2048 | 3TDEA / AES-112 |
| 128 bits | 256 | 3072 | AES-128 |
| 192 bits | 384 | 7680 | AES-192 |
| 256 bits | 521 | 15360 | AES-256 |

Pollard's rho on a prime-order group of size n costs ≈ √(πn/4) group operations (the kangaroo variant helps when the exponent range is bounded). For n ≈ 2²⁵⁶, this is ~2¹²⁸ operations — the same order as a brute-force attack on AES-128 — hence the table.

**Curve selection checklist** (from the SafeCurves project and Bernstein's criteria):

- Prime (or near-prime) group order with cofactor 1 or small known factors.
- Twist security: the quadratic twist must also have large prime-order subgroup, or invalid-curve attacks against ECDH become feasible.
- Complete addition formulas (Edwards/Montgomery forms) to avoid exceptional-case branches.
- Constant-time field arithmetic: no data-dependent branches in modular reduction.
- Nothing-up-my-sleeve parameter generation: coefficients derived from a small seed (e.g., Curve25519's p = 2²⁵⁵ − 19 is the first prime of that form; secp256k1's b = 7).
- Rigidity: coefficients must not encode hidden structure exploitable by the designers.

**Invalid-curve and small-subgroup attacks.** In static-ephemeral ECDH, if an attacker can supply a public key that is not on the intended curve but on a different curve with smooth order, they can recover the private key modulo small factors via Pohlig–Hellman on each small subgroup. Defenses: validate that received points satisfy the curve equation (or use twist-secure curves so that off-curve points land on a twist of equally large order), multiply by the cofactor when necessary, and prefer ephemeral-static protocols where the ephemeral side is validated.

**Pohlig–Hellman.** When the group order n factors as ∏ qᵢ^{eᵢ}, the discrete log decomposes: solve k mod qᵢ^{eᵢ} in subgroups of order qᵢ^{eᵢ} (cost ~√qᵢ per factor) and combine via CRT. This is why anomalous or smooth-order curves are catastrophically weak, and why the group order should be prime or have one large prime factor.

## 12. Pairings in More Depth

A pairing on an elliptic curve is a bilinear map e: G₁ × G₂ → G_T where G₁, G₂ are subgroups of E(F_p) or E(F_{p²}) and G_T is a subgroup of the multiplicative group of a finite field extension. Bilinearity means e(aP, bQ) = e(P, Q)^{ab} — the algebraic property that makes everything work.

- **Weil pairing**: defined for points in E[n] with n | #E(F_p); computed via Miller's algorithm — a double-and-add over divisors. Requires embedding degree k where n | p^k − 1.
- **Ate pairing**: more efficient variant for curves with small embedding degree — used in BLS12-381 and BN254, the two curves behind most deployed SNARKs and BLS signatures.
- **Embedding degree**: for BN254, k = 12, meaning G_T lives in F_{p¹²}; pairing output must be hashed or checked for membership to avoid subgroup confinement attacks.

**Type-3 pairings** (G₁ ≠ G₂, no efficiently computable isomorphism) are the only kind still considered safe: the 2020 attack on Type-1 pairings (adjoint operation / Cheon's attack variants) effectively retired symmetric pairings for new systems.

**BLS signatures** aggregate: given signatures σᵢ = H(mᵢ)^x on messages, anyone can compute σ = ∏ σᵢ which verifies against the aggregated public keys — enabling compact multi-signatures and threshold schemes where each signer holds a share xᵢ and the group key is x·G. Ethereum's consensus layer uses BLS12-381 for aggregate attestation signatures, where a committee of hundreds of validators compresses to a single ~96-byte signature verified with a handful of pairings.

## 13. Curve Generation Methods

How trustworthy curves get made:

- **Complex multiplication (CM) method**: pick a small discriminant D, solve for curve parameters via Hilbert class polynomials — how secp256k1 and NIST P-curves' field parameters were derived (though P-curves' seeds remain opaque).
- **Semaev/Arbitrary curves**: Curve25519 uses the Montgomery form with A = 486662 derived from the simplest CM construction; the "rigid" claim comes from p, A, base point all being the smallest/most natural choices.
- **SSWU (Shallue–van de Woestijne–Ulas) maps**: encode arbitrary byte strings to curve points — used in hashed-to-curve standards (hash-to-curve RFC 9380) so that protocols can hash to G₂ without a map.
- **Twist-secure generation**: choose p ≡ 3 mod 4 or check twist order explicitly — Curve25519's twist has order 8·q' with q' prime, which is why cofactor-8 handling in X25519 is a known footgun (must mask the top bit and multiply by cofactor on the receiving side).

## 14. Pseudocode: Constant-Time Scalar Multiplication

```
// Montgomery ladder on Curve25519-style x-only arithmetic
function x25519(k_bytes, u_bytes):
    k = clamp(k_bytes)          // clear 3 LSBs, set bit 254, clear bit 255
    x1 = u_bytes with top bit masked
    x2, z2 = 1, 0                // point at infinity (projective x-only)
    x3, z3 = x1, 1               // base point
    swap = 0
    for t = 254 down to 0:
        kt = bit k[t]
        swap ^= kt
        cswap(swap, x2, x3); cswap(swap, z2, z3)
        swap = kt
        // differential addition + doubling, always executed
        (x3, z3) = xADD(x2, z2, x3, z3, x1, 1)
        (x2, z2) = xDBL(x2, z2)
    cswap(swap, x2, x3); cswap(swap, z2, z3)
    return x2 * z2^{-1} mod p    // single inversion at the end
```

Key property: `cswap` executes both branches' worth of work every iteration (select via mask, not branch), so the instruction trace is identical regardless of k. Field arithmetic itself must also be branch-free — Montgomery reduction with a fixed number of rounds, no early exits.

## 15. Pollard's Rho for ECDLP

The generic-group lower bound says any algorithm needs Ω(√n) group operations; Pollard's rho achieves it with small memory:

```
function pollard_rho(P, Q, n):
    // solve Q = x·P
    partition curve points into 3 sets S1,S2,S3 by x mod 3
    a1=b1=1; a2=b2=0; a3=b3=1   // tracks P = ai·G + bi·Q style bookkeeping
    x = y = random point
    while True:
        x = f(x)                // deterministic pseudo-random walk
        y = f(y)
        x = f(x)
        y = f(y)
        if x == y:              // cycle detected via Floyd
            solve (a_x - a_y)·G = (b_y - b_x)·Q for x
```

Expected ~√(πn/4) iterations; distinguished-point variants (van Oorschot–Wiener parallel rho) distribute the work across machines with negligible communication — this is how the ~2⁶³-operation SECG secp112r1 and various challenge curves have been solved. For secp256k1 (n ≈ 2²⁵⁶), the required ~2¹²⁸ group operations remain far beyond reach; Bitcoin's security rests on this gap.

## 16. Exercises

1. On y² = x³ + 2x + 2 over F₁₇, verify that (5,1) has order 19 by computing multiples, and find 7·(5,1).
2. Show that if an ECDSA signer reuses nonce k for messages m₁, m₂, the private key is recoverable — derive the formula.
3. Explain why the point at infinity cannot be used as a public key and what an implementation should do if scalar multiplication returns O.
4. Compute the cost of Pollard rho for a 224-bit curve and compare to AES-112 brute force.
5. Design a small-subgroup attack scenario: describe what happens if a static ECDH implementation accepts an invalid public key on a curve of order 2⁴·q.
6. Research RFC 9380 (hash-to-curve) and explain why hashing to G₂ naively (try-and-increment) is insecure for some pairing-friendly curves.
7. Trace through one iteration of the Montgomery ladder by hand on the curve y² = x³ + 486662x² + x over F_p with a toy modulus, tracking which field operations execute — confirm that no branch depends on a secret bit.

## 17. Further Reading

- Hankerson, Menezes, Vanstone, *Guide to Elliptic Curve Cryptography* (2004) — the standard reference.
- Bernstein, *Curve25519: new Diffie-Hellman speed records* (2006) and the SafeCurves criteria.
- FIPS 186-4/-5 for ECDSA/EdDSA specifications; RFC 6979 for deterministic nonces; RFC 7748 for X25519.
- Galbraith, *Mathematics of Public Key Cryptography* — chapters on ECDLP algorithms.
- The Castryck–Decru 2022 ePrint 2022/975 for the SIDH break; SQISign papers for surviving isogeny signatures.
- Joux, *A Brief Introduction to Pairings* — concise pairing primer.
