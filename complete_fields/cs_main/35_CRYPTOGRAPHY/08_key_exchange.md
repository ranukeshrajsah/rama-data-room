---
id: cr-008
title: "Key Exchange: Diffie-Hellman, ECDH, and Forward Secrecy"
domain: cryptography
subdomain: key_exchange
abstract: "Key exchange protocols: Diffie-Hellman fundamentals and variants, elliptic curve DH, finite field DH parameters, forward secrecy, authenticated key exchange, KEMs (key encapsulation mechanisms), post-quantum key exchange, and real-world usage in TLS and messaging protocols."
keywords: [Diffie-Hellman, ECDH, key exchange, forward secrecy, KEM, X25519, PFS, authenticated key exchange]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Diffie-Hellman 1976", "RFC 7748 elliptic curves for DH", "NIST SP 800-56A", "Signal protocol spec", "TLS 1.3 RFC 8446"]
evidence_class: mathematically_proven
related: [cr-009, cr-010, cr-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/08_key_exchange.md
document_type: document
last_reviewed: 2026-11-25
---

# Key Exchange

Key exchange lets two parties establish a shared secret over an insecure channel — the foundation of encrypted communication. Alice and Bob can agree on a secret that eavesdroppers cannot compute, without prior shared secrets.






## 1. Diffie-Hellman (DH)

The original 1976 protocol:

- **Parameters**: prime p, generator g (public).
- **Alice**: picks secret a, sends A = g^a mod p.
- **Bob**: picks secret b, sends B = g^b mod p.
- **Shared secret**: s = B^a mod p = A^b mod p = g^(ab) mod p.
- **Eavesdropper sees**: p, g, A, B — must compute g^(ab) from g^a, g^b — the **Computational Diffie-Hellman (CDH) problem**.

**Security**: relies on discrete logarithm hardness — given g^x, finding x is hard. Best algorithms are subexponential (index calculus for finite fields) — requires large p (2048+ bits for 112-bit security, 3072+ for 128-bit).

**Variants**:
- **Static DH**: long-term keys — no forward secrecy (compromise key → all past sessions exposed).
- **Ephemeral DH (DHE)**: per-session keys — forward secrecy (past sessions safe even if key compromised).
- **Fixed DH**: one party static — partial forward secrecy.

## 2. Elliptic Curve DH (ECDH)

DH on elliptic curve groups — shorter keys, faster operations:

- **Curve**: secp256r1 (NIST P-256), Curve25519 (X25519), secp256k1.
- **Protocol**: same structure — A = a·G, B = b·G, shared = ab·G.
- **Security**: ECDLP (elliptic curve discrete log) — best attacks are exponential (~√n via Pollard's rho) — 256-bit curve ≈ 128-bit security.
- **X25519**: Curve25519 in Montgomery form — designed by Bernstein for speed and safety; used in TLS 1.3, WireGuard, Signal.
- **X448**: higher security variant.

## 3. Finite Field DH Parameters

- **Safe primes**: p = 2q+1 where q prime — prevents small subgroup attacks.
- **Generator selection**: g should generate large subgroup.
- **Validation**: parties must validate received public keys — invalid curve/small subgroup attacks.

## 4. Forward Secrecy

**Forward secrecy (PFS)**: compromise of long-term keys doesn't expose past session keys — because ephemeral DH keys are deleted after use.

- **Achieved by**: ephemeral key exchange (DHE/ECDHE) — new key pair per session.
- **Modern standard**: TLS 1.3 mandates forward secrecy — all key exchanges are ephemeral.
- **Signal protocol**: X3DH + Double Ratchet — forward secrecy + post-compromise security.

## 5. Authenticated Key Exchange (AKE)

Plain DH is vulnerable to **man-in-the-middle** — Mallory can establish separate secrets with Alice and Bob, relaying messages. Authentication required:

- **Signed DH**: sign DH public keys with long-term signing keys — TLS uses this (server signs ECDHE params).
- **PAKE** (Password-Authenticated Key Exchange): SRP, SPAKE2 — authenticate via password without sending it.
- **Signal's X3DH**: authenticated DH via pre-key bundles — used in messaging.
- **TLS 1.3**: server authentication via certificate + ECDHE — client auth optional via certificates.

## 6. Key Encapsulation Mechanisms (KEMs)

Modern abstraction for key exchange:

- **KEM interface**: KeyGen → (pk, sk); Encaps(pk) → (K, c); Decaps(sk, c) → K.
- **DH as KEM**: ECIES (Elliptic Curve Integrated Encryption Scheme) — encapsulate symmetric key via ECDH + KDF.
- **HPKE** (Hybrid Public Key Encryption, RFC 9180): standard framework — KEM + KDF + AEAD — used in messaging, MLS.

## 7. Post-Quantum Key Exchange

Quantum computers threaten DH/ECDH (Shor's algorithm) — PQC replacements:

- **ML-KEM** (Module-Lattice KEM, formerly CRYSTALS-Kyber): NIST standard 2024 — lattice-based, relatively fast.
- **Classic McEliece**: code-based — large keys (~1MB) but conservative security.
- **Hybrid key exchange**: combine classical + PQC — if either survives, secure — TLS 1.3 hybrid groups (X25519+ML-KEM-768) deployed.

## 8. Real-World Usage

- **TLS 1.3**: ECDHE with X25519 or P-256 — mandatory forward secrecy.
- **WireGuard**: X25519 only — simple, secure.
- **Signal**: X3DH + Double Ratchet — forward secrecy + post-compromise security.
- **SSH**: ECDH key exchange — curve25519-sha256 preferred.
- **IPsec/IKEv2**: DH groups — MODP groups or ECP groups.

## 9. Summary

Key exchange establishes shared secrets without prior communication. Diffie-Hellman (finite field) is the original; ECDH provides equivalent security with smaller keys. Ephemeral DH provides forward secrecy — the modern standard (TLS 1.3 mandates it). Authentication prevents man-in-the-middle attacks. KEMs abstract the primitive for composition; post-quantum KEMs (ML-KEM) are the migration path. Proper parameter validation and ephemeral key management are critical implementation requirements.

## 10. Diffie-Hellman Security Analysis

### 10.1 The CDH and DDH Problems

The security of DH rests on two related problems:

- **Computational Diffie-Hellman (CDH)**: given (g, g^a, g^b) in a group G, compute g^(ab). This is the problem an eavesdropper must solve to recover the shared secret.
- **Decisional Diffie-Hellman (DDH)**: given (g, g^a, g^b, g^c), decide whether c = ab. This is a stronger problem — DDH implies CDH but not conversely.

For ElGamal encryption, DDH is required: the ciphertext (g^r, m·g^(rx)) must be indistinguishable from random, which requires distinguishing g^(rx) from random — a DDH problem. For key exchange alone, CDH suffices: the shared secret g^(ab) is computationally hidden if CDH is hard.

### 10.2 Why DDH ≠ CDH

In some groups, CDH is believed hard but DDH is easy — most notably **pairing-friendly groups** where a bilinear map e: G₁ × G₂ → G_T allows computing e(g^a, g^b) = e(g, g)^(ab), giving a DDH oracle. This is why pairing-based cryptography (Boneh–Franklin IBE, BLS signatures) uses different assumptions — the DDH assumption fails in pairing groups.

For classical DH in finite fields or elliptic curves, DDH is believed to hold — no efficient algorithm distinguishes g^(ab) from random. This is the **Gap Diffie-Hellman** assumption in some contexts, but for standard DH groups it's the DDH assumption.

### 10.3 Index Calculus and Subexponential Attacks

Finite-field DH (MODP groups) is vulnerable to **index calculus** — a subexponential algorithm for discrete logarithms:

- Classical index calculus: L_p[1/3, (64/9)^(1/3)] ≈ exp((64/9)^(1/3) · (ln p)^(1/3) · (ln ln p)^(2/3)).
- For 2048-bit p, this gives ~2^112 security — adequate but not comfortable.
- For 3072-bit p, ~2^128 security — the current recommendation.

This is why finite-field DH requires much larger keys than ECDH: ECDLP has no known subexponential algorithm (best is Pollard's rho ~√n), while finite-field DLP has index calculus. ECDH with a 256-bit curve provides ~128-bit security equivalent to 3072-bit finite-field DH.

## 11. Small Subgroup and Invalid Curve Attacks

### 11.1 Small Subgroup Attacks

If the DH group has small subgroups (subgroups of order q where q is small), an attacker can send a public key in a small subgroup and recover the secret key modulo q. Repeating for all small subgroups recovers the full key via CRT.

**Mitigation**: use groups with large prime order (safe primes for finite fields, prime-order curves for ECC), or validate that received public keys are in the correct subgroup.

### 11.2 Invalid Curve Attacks

In ECC, if the implementation doesn't validate that a received public key is on the curve, an attacker can send a point on a different curve with a small subgroup — recovering the secret key bit by bit. This is the **invalid curve attack**.

**Mitigation**: validate that public keys satisfy the curve equation before use. Curve25519/X25519 is designed to prevent this — the Montgomery ladder doesn't require point validation because the curve equation is implicit in the ladder structure.

### 11.3 Twist Attacks

Even with curve validation, the **twist** of an elliptic curve (a related curve with the same x-coordinates but different y) may have a small subgroup. If an attacker sends a point on the twist, the ladder may compute in the wrong group. Curve25519's twist has prime order — this is why X25519 is safe without explicit validation.

## 12. Static vs. Ephemeral DH Analysis

### 12.1 Static DH

Both parties use long-term static keys: A = g^a, B = g^b where a, b are fixed. The shared secret is g^(ab) — the same for every session.

**Problems**:
- **No forward secrecy**: compromise of a or b exposes all past sessions.
- **Key compromise impersonation**: if Alice's key is compromised, attacker can impersonate Alice to Bob.
- **Unknown key share**: attacker can establish a shared secret with Alice that Alice thinks is with Bob.

Static DH is only acceptable with additional authentication (e.g., signed DH) and for protocols where forward secrecy is not required.

### 12.2 Ephemeral DH (DHE/ECDHE)

Each session uses fresh ephemeral keys: A = g^a, B = g^b where a, b are random per session and deleted after use.

**Advantages**:
- **Forward secrecy**: compromise of long-term keys doesn't expose past sessions.
- **Key compromise impersonation resistance**: ephemeral keys are independent of long-term keys.
- **Unknown key share resistance**: ephemeral keys are fresh, so attacker can't predict shared secrets.

The cost: additional computation per session (key generation + DH) and slightly larger messages (ephemeral public keys must be transmitted). TLS 1.3 mandates ephemeral DH — all key exchanges are forward-secret.

### 12.3 Authenticated DH

Plain DH is vulnerable to man-in-the-middle attacks — Mallory can establish separate secrets with Alice and Bob. Authentication is required:

- **Signed DH**: sign the DH public keys with long-term signing keys — TLS uses this (server signs ECDHE params).
- **Password-authenticated DH**: SRP, SPAKE2 — authenticate via password without sending it.
- **Pre-key bundles**: Signal's X3DH — authenticated DH via pre-published keys.

## 13. Authenticated Key Exchange Security Models

### 13.1 The CK Model

Canetti–Krawczyk (2001) defined the standard security model for authenticated key exchange:

- **Session freshness**: each session has a unique session ID — prevents replay attacks.
- **Key secrecy**: the session key is indistinguishable from random to the adversary.
- **Unknown key share**: adversary cannot make Alice think she's talking to Bob when she's talking to Mallory.
- **Key compromise impersonation**: compromise of Alice's long-term key doesn't let attacker impersonate Alice to Bob (if the protocol is designed correctly).

### 13.2 Security Properties

A secure AKE protocol must provide:
- **Mutual authentication**: both parties verify each other's identity.
- **Forward secrecy**: compromise of long-term keys doesn't expose past sessions.
- **Post-compromise security**: compromise of current session keys doesn't expose future sessions (achieved by key ratcheting in Signal).
- **Session key independence**: compromise of one session key doesn't affect other sessions.

TLS 1.3 provides forward secrecy but not post-compromise security — a compromised session key exposes only that session. Signal's Double Ratchet provides both forward secrecy and post-compromise security.

## 14. KEMs and HPKE in Detail

### 14.1 KEM Security Definitions

A KEM (Key Encapsulation Mechanism) has three algorithms:

- **KeyGen(1^λ) → (pk, sk)**: generate key pair.
- **Encaps(pk) → (K, c)**: encapsulate a shared key K, producing ciphertext c.
- **Decaps(sk, c) → K′**: decapsulate c to recover K′ (or ⊥ on invalid).

Security notions:
- **OW-CPA** (One-Way under Chosen Plaintext Attack): given c, it's hard to find K — the encapsulated key is hidden.
- **IND-CCA** (Indistinguishability under Chosen Ciphertext Attack): K is indistinguishable from random even with decapsulation oracle access — the standard notion for public-key encryption.

### 14.2 DH as a KEM

Diffie-Hellman can be viewed as a KEM:
- Encaps(pk = g^b): pick random a, compute c = g^a, K = H(g^(ab)).
- Decaps(sk = b, c = g^a): compute K = H(c^b) = H(g^(ab)).

The shared secret g^(ab) is the "encapsulated key" — only the holder of b can compute it. This is the basis of ECIES (Elliptic Curve Integrated Encryption Scheme) — a KEM combined with symmetric encryption for public-key encryption.

### 14.3 HPKE (Hybrid Public Key Encryption)

HPKE (RFC 9180) is a standard framework for public-key encryption:

- **KEM**: establishes a shared secret (e.g., DH, ML-KEM).
- **KDF**: derives encryption keys from the shared secret.
- **AEAD**: encrypts the message with the derived keys.

HPKE modes:
- **Base mode**: single-recipient encryption.
- **PSK mode**: adds a pre-shared key for additional authentication.
- **Auth mode**: adds sender authentication via static DH.
- **AuthPSK mode**: combines both.

HPKE is used in MLS (Messaging Layer Security), Signal's PQXDH, and other modern protocols.

## 15. Post-Quantum KEMs in Detail

### 15.1 ML-KEM (Module-Lattice KEM)

ML-KEM (formerly CRYSTALS-Kyber) is the NIST standard for post-quantum key encapsulation:

- **Security**: based on Module-LWE (Learning With Errors over module lattices) — provably at least as hard as worst-case lattice problems.
- **Key sizes**: ML-KEM-768 has ~1184-byte public keys, ~2400-byte ciphertexts — much larger than ECDH (~32 bytes) but manageable.
- **Performance**: fast — comparable to ECDH on modern hardware.
- **NIST standard**: FIPS 203 (August 2024).

### 15.2 Other PQC KEMs

- **Classic McEliece**: code-based — very large keys (~1 MB) but conservative security; used in some high-security applications.
- **HQC**: code-based — smaller keys than McEliece, still larger than ML-KEM.
- **BIKE**: code-based — similar to HQC.

### 15.3 Hybrid Key Exchange

Hybrid key exchange combines classical and post-quantum KEMs:

- **X25519 + ML-KEM-768**: the shared secret is derived from both DH and ML-KEM — if either survives, the key is secure.
- **TLS 1.3 hybrid groups**: negotiated via supported_groups extension — clients and servers can use hybrid groups during transition.
- **Signal PQXDH**: combines X3DH (classical) with ML-KEM for post-quantum security.

The hybrid approach provides defense-in-depth: even if one scheme is broken, the other maintains security.

## 16. Real-World Key Exchange Deployment

### 16.1 TLS 1.3

TLS 1.3 mandates ephemeral DH — all key exchanges are forward-secret:

- **Supported groups**: X25519, P-256, P-384, X448, plus hybrid groups (X25519+ML-KEM-768).
- **Key share**: client sends ephemeral public key in ClientHello; server responds with its ephemeral public key.
- **Authentication**: server signs the handshake transcript with its certificate — proves possession of the private key.

### 16.2 Signal Protocol

Signal uses a multi-layer key exchange:

- **X3DH**: initial key exchange using pre-key bundles — establishes a shared secret.
- **Double Ratchet**: ongoing key ratcheting — provides forward secrecy and post-compromise security.
- **PQXDH**: post-quantum extension — adds ML-KEM to X3DH.

### 16.3 SSH

SSH uses DH or ECDH for key exchange:

- **curve25519-sha256**: preferred — fast, secure, forward-secret.
- **diffie-hellman-group14-sha256**: finite-field DH — 2048-bit MODP group.
- **diffie-hellman-group16-sha512**: 4096-bit MODP group — higher security.

## 17. Exercises

1. Prove that CDH implies the shared secret g^(ab) is computationally hidden: given g^a and g^b, computing g^(ab) is equivalent to solving CDH.
2. Explain why finite-field DH requires larger keys than ECDH: compare index calculus (subexponential) vs. Pollard's rho (exponential) for discrete logarithms.
3. Design a small subgroup attack on DH: given a group with subgroups of order 2, 3, 5, show how an attacker recovers the secret key modulo each subgroup and combines via CRT.
4. Compare static DH and ephemeral DH for a messaging protocol: which provides forward secrecy? Which is vulnerable to key compromise impersonation? Which requires more computation?
5. Implement the CK security model for a simple DH protocol: define session freshness, key secrecy, and unknown key share properties.
6. Explain why pairing-friendly groups break DDH: given a bilinear map e: G₁ × G₂ → G_T, show how to distinguish g^(ab) from random.
7. Design a hybrid key exchange combining X25519 and ML-KEM-768: how are the shared secrets combined? What happens if one scheme is broken?

## 18. Further Reading

- Diffie & Hellman, "New Directions in Cryptography" (1976).
- RFC 7748 — Elliptic Curves for Security (X25519, X448).
- NIST SP 800-56A — Key Establishment Schemes.
- Canetti & Krawczyk, "Analysis of Key-Exchange Protocols and Their Use for Building Secure Channels" (2001).
- RFC 9180 — HPKE (Hybrid Public Key Encryption).
- NIST FIPS 203 — ML-KEM (Module-Lattice KEM).

## 19. Additional Depth: Protocol Attacks and Parameter Validation

### 19.1 Unknown Key Share Attack

In an unknown key share attack, Mallory establishes a shared secret with Alice that Alice believes is shared with Bob. This happens when the protocol doesn't bind the parties' identities to the DH public keys:

1. Mallory runs DH with Alice, obtaining shared secret s_AM.
2. Mallory forwards Alice's DH public key to Bob as if it were his own.
3. Bob runs DH with "Alice's" key (actually Mallory's), obtaining shared secret s_BM.
4. If the protocol doesn't authenticate the DH public keys, Alice and Bob may both believe they share a secret with each other — but actually Alice shares with Mallory and Bob shares with Mallory.

**Mitigation**: authenticate DH public keys — sign them with long-term keys, or use a protocol like SIGMA that binds identities to the key exchange.

### 19.2 Key Compromise Impersonation (KCI)

In a KCI attack, an attacker who compromises Alice's long-term key can impersonate Alice to Bob. This is possible in protocols where the long-term key is used for authentication but not for key exchange — the attacker can sign DH parameters as Alice.

**Mitigation**: use ephemeral DH keys that are independent of long-term keys — compromise of the long-term key doesn't reveal past or future ephemeral keys. This is why TLS 1.3's ephemeral DH provides better KCI resistance than static DH.

### 19.3 Group Parameter Validation

DH implementations must validate group parameters:

- **Safe primes**: for finite-field DH, p = 2q + 1 where q is prime — ensures the group has large prime order.
- **Generator validation**: g must generate the full group or a large subgroup — small generators enable small subgroup attacks.
- **Public key validation**: received public keys must be in the correct group — values outside [2, p−2] or not on the curve must be rejected.

Curve25519/X25519 is designed to make validation unnecessary — the Montgomery ladder accepts any 32-byte input and produces a valid output, clamping the input to ensure it's in the correct subgroup.

### 19.4 Quantum Threat Timeline

Shor's algorithm breaks DH, ECDH, RSA, and ECC in polynomial time on a quantum computer. The timeline for cryptographically relevant quantum computers (CRQCs) is uncertain:

- **Optimistic estimates**: 10-15 years for fault-tolerant quantum computers with ~4000 logical qubits.
- **Conservative estimates**: 20-30 years or more.
- **Harvest now, decrypt later**: adversaries may be recording encrypted traffic now to decrypt it when quantum computers become available — this is why post-quantum migration is urgent for long-lived secrets.

The transition to post-quantum cryptography is already underway — NIST standardized ML-KEM in August 2024, and hybrid deployments are being tested in TLS, SSH, and messaging protocols.
