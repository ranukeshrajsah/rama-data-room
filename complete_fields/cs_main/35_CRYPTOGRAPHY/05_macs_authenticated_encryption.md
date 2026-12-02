---
id: cr-005
title: "Message Authentication Codes and Authenticated Encryption"
domain: cryptography
subdomain: authenticated_encryption
abstract: "Message authentication: MAC definitions and security (EUF-CMA), HMAC construction and analysis, CMAC/OMAC, Poly1305, GCM details, encrypt-then-MAC vs. MAC-then-encrypt composition pitfalls, AEAD security definitions (IND-CCA + integrity), and real-world authenticated encryption usage."
keywords: [MAC, HMAC, CMAC, Poly1305, GCM, AEAD, authenticated encryption, encrypt-then-MAC]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["RFC 2104 HMAC", "NIST SP 800-38D GCM", "RFC 8439 ChaCha20-Poly1305", "Rogaway — authenticated encryption survey", "Katz & Lindell"]
evidence_class: officially_specified
related: [cr-002, cr-003, cr-004]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/05_macs_authenticated_encryption.md
document_type: document
last_reviewed: 2026-11-25
---

# Message Authentication Codes and Authenticated Encryption

Encryption alone doesn't prevent tampering — an attacker can modify ciphertext and the recipient gets garbled but "valid" plaintext. Message Authentication Codes (MACs) provide integrity and authenticity; Authenticated Encryption (AE) combines confidentiality and integrity.


## 1. MAC Formal Definition

A MAC scheme consists of:

- **Key generation**: k ← KGen(1^λ)
- **Tag generation**: t = Tag(k, m)
- **Verification**: Ver(k, m, t) → accept/reject

Security: **EUF-CMA** — adversary with oracle access to Tag(k, ·) cannot produce a valid (m, t) pair for any new message m. This prevents both forgery (fake messages) and modification (tampered messages).

## 2. MAC Constructions

### 2.1 Hash-based MACs

- **HMAC** (RFC 2104): nested hash construction — H((K⊕opad) || H((K⊕ipad) || m)). Solves length extension. Standard for API auth, JWT.
- **KMAC**: SHA-3 based — newer alternative.
- **TMAC/DMAC**: CBC-MAC variants — NIST CMAC is the standardized version.

### 2.2 Block cipher MACs

- **CBC-MAC**: encrypt message in CBC mode, output last block — insecure for variable-length messages (length extension).
- **CMAC/OMAC** (NIST SP 800-38B): CBC-MAC with subkey derivation — secure for variable-length messages; standard for constrained devices.
- **XCBC, PMAC**: parallelizable variants.

### 2.3 Polynomial MACs

- **Poly1305**: evaluates polynomial over GF(2^130-5) — extremely fast, used with ChaCha20. One-time key per message (derived from main key + nonce).
- **GHASH**: GCM's authentication function — polynomial evaluation over GF(2^128).

## 3. Authenticated Encryption Modes

AE combines encryption + authentication. Two composition approaches:

### 3.1 Encrypt-then-MAC (EtM) — RECOMMENDED

1. Encrypt: c = Enc(k_e, m)
2. Authenticate: t = MAC(k_m, c) — authenticate ciphertext
3. Send: c || t
4. Verify MAC first, then decrypt — don't decrypt unauthenticated data.

**Security**: IND-CCA + INT-CTXT (ciphertext integrity). EtM is the recommended composition — prevents padding oracle attacks because MAC is verified before decryption.

### 3.2 MAC-then-Encrypt (MtE)

1. Authenticate: t = MAC(k_m, m)
2. Encrypt: c = Enc(k_e, m || t)

**Security**: IND-CPA + INT-PTXT (plaintext integrity). Vulnerable to padding oracle attacks if decryption reveals padding validity before MAC check — must decrypt-then-verify carefully.

### 3.3 Encrypt-and-MAC (EaM)

Authenticate plaintext, encrypt both — rarely used.

## 4. AEAD Modes

Authenticated Encryption with Associated Data — encrypts plaintext + authenticates additional unencrypted data (headers, metadata):

- **AES-GCM** (NIST SP 800-38D): AES-CTR encryption + GHASH authentication + AAD support. Ubiquitous in TLS, IPsec, storage encryption. **Nonce reuse is catastrophic** — same nonce + key → authentication key recovery → complete break.
- **ChaCha20-Poly1305** (RFC 8439): ChaCha20 + Poly1305 — the standard for WireGuard, Signal, OpenSSH, modern TLS. No hardware acceleration needed — fast on all platforms.
- **AES-CCM**: AES-CTR + CBC-MAC — used in some protocols; less common than GCM.
- **AES-EAX, AES-SIV**: nonce-misuse resistant variants — SIV is synthetic IV derived from plaintext+key — nonce reuse safe.

**Security definition**: IND-CCA (confidentiality) + INT-CTXT (integrity of ciphertext) + authenticity of AAD.

## 5. Real-World Usage

- **TLS 1.3**: AES-GCM or ChaCha20-Poly1305 mandatory — no CBC suites.
- **WireGuard**: ChaCha20-Poly1305 exclusively — simple, secure, fast.
- **Signal protocol**: AES-GCM or ChaCha20-Poly1305 per-message.
- **IPsec**: AES-GCM or AES-CCM.
- **Disk encryption**: XTS mode (no authentication — different requirements for random access).
- **JWT**: HS256 (HMAC-SHA256) or RS256/ES256 (signature-based).

## 6. Implementation Pitfalls

- **Nonce/IV management**: random nonces must be unique — GCM nonce reuse is catastrophic; use counters or random with collision monitoring.
- **Key separation**: never reuse keys for encryption and authentication — derive separate keys.
- **AAD binding**: authenticate all unencrypted metadata — headers, sequence numbers, associated data.
- **Truncation**: tags can be truncated (96-bit common) — balance security vs. overhead; never truncate below security level.
- **Timing attacks**: verification must be constant-time — early-exit comparison leaks timing.

## 7. Summary

MACs provide integrity without confidentiality — HMAC is the universal construction for hash-based MACs, CMAC for block cipher MACs, Poly1305 for polynomial MACs. Authenticated encryption combines both — encrypt-then-MAC is the recommended composition; AEAD modes (AES-GCM, ChaCha20-Poly1305) are the modern standard providing confidentiality, integrity, and AAD authentication in one primitive. Nonce management and key separation are critical implementation requirements.

## 8. MAC Security in Detail

### 8.1 The EUF-CMA Game for MACs

The MAC security game is analogous to signature unforgeability but symmetric:

1. Challenger generates key k ← KGen(1^λ).
2. Adversary A gets oracle access to Tag(k, ·) — can query tags on any messages.
3. A outputs (m*, t*).
4. A wins if Ver(k, m*, t*) accepts AND (m*, t*) was not previously queried.

The "not previously queried" condition is crucial: it prevents trivial wins where A just replays an oracle response. This is **existential unforgeability** — A can choose any message, not a specific target. A stronger notion, **selective unforgeability**, requires A to commit to m* before seeing oracle responses — rarely used because existential is already strong enough for most applications.

### 8.2 Why MACs Need Fresh Keys

A MAC key must never be reused across different purposes or protocols. If the same key K is used for HMAC in two different protocols, an attacker who obtains a valid tag in one protocol can potentially forge tags in the other (cross-protocol attacks). The standard mitigation is **key separation**: derive independent subkeys via a KDF: K_mac = KDF(master_key, "mac"), K_enc = KDF(master_key, "enc"). This is why TLS 1.3 derives separate keys for different purposes from the handshake secret.

### 8.3 Information-Theoretic MACs

 computationally secure MACs rely on hardness assumptions, but **information-theoretically secure MACs** exist — the Wegman–Carter construction uses a random key from a universal hash family:

- **Almost XOR Universal (AXU) hash**: h_k(m) with Pr[h_k(m) = h_k(m')] ≤ ε for m ≠ m'.
- **Wegman–Carter MAC**: tag = h_k(m) ⊕ r where r is a one-time pad from the key.

The security is information-theoretic: no computational assumption needed. The cost: the key must be as long as the message (one-time pad per message) — impractical for most uses but theoretically important. This construction underlies some quantum-resistant MACs and is used in some specialized protocols.

## 9. HMAC Construction Analysis

### 9.1 The Nested Structure

HMAC(K, m) = H((K ⊕ opad) ‖ H((K ⊕ ipad) ‖ m))

where ipad = 0x36 repeated to block size, opad = 0x5C repeated.

The inner hash H((K ⊕ ipad) ‖ m) produces a fixed-size output; the outer hash H((K ⊕ opad) ‖ inner_output) produces the final tag. The key is XORed with different constants for inner and outer — this provides domain separation.

### 9.2 Why Length Extension Fails

In naive H(K ‖ m), the hash output is the internal state after processing K ‖ m — an attacker can continue hashing from that state. In HMAC, the inner hash output is a *fixed-size* value (e.g., 256 bits for SHA-256) that becomes the *input* to the outer hash along with the outer key. The attacker sees the final HMAC output but not the inner hash state — they cannot continue hashing because they don't know the inner hash's chaining value.

### 9.3 HMAC Security Bounds

HMAC's security is bounded by:

- **Birthday bound on inner hash**: ~2^(n/2) queries before collision attacks on the inner hash become feasible.
- **PRF security of compression function**: if the compression function is a secure PRF, HMAC is a secure PRF (Bellare's proof).
- **Key length**: keys longer than block size are hashed first — this is a preprocessing step that can leak timing information if not constant-time.

For HMAC-SHA256, the practical security is ~128 bits (birthday bound on 256-bit output) — this is why HMAC-SHA256 is considered 128-bit secure, not 256-bit.

## 10. CMAC/OMAC Subkey Derivation

### 10.1 The Problem with CBC-MAC

CBC-MAC encrypts a message in CBC mode and outputs the last block: T = CBC-MAC_k(m) = last block of CBC encryption. This is insecure for variable-length messages because:

- **Length extension**: given T for m, an attacker can compute T for m ‖ m' by continuing the CBC chain — the last block of m becomes the IV for m'.
- **Prefix attacks**: given T for m, an attacker can compute T for m ‖ padding ‖ m'' where padding is chosen to make the chain continue correctly.

### 10.2 CMAC Subkey Derivation

CMAC (NIST SP 800-38B) fixes this by deriving two subkeys K₁ and K₂ from the master key:

1. L = E_k(0^128) — encrypt the zero block.
2. K₁ = L << 1 (left shift by 1 in GF(2^128), with reduction if MSB set).
3. K₂ = K₁ << 1 (same operation).

For a message of n blocks:
- If n = 1 or the last block is complete: XOR last block with K₁ before encryption.
- If the last block is incomplete: pad with 10* and XOR with K₂.

The subkey derivation ensures that messages of different lengths produce different tags — the K₁/K₂ distinction prevents length extension because the attacker cannot predict which subkey was used without knowing the message length.

### 10.3 OMAC Variants

OMAC1 and OMAC2 are earlier variants with similar subkey derivation. PMAC and XCBC are parallelizable variants that allow concurrent processing of message blocks — useful for high-throughput applications.

## 11. Poly1305 in Detail

### 11.1 The Polynomial Construction

Poly1305 evaluates a polynomial over GF(2^130 − 5):

Tag = (m₁·r¹ + m₂·r² + … + mₙ·rⁿ + s) mod p

where:
- p = 2^130 − 5 (a prime)
- r is a 128-bit key (clamped to 124 bits — top 4 bits cleared)
- s is a 128-bit "addition key" (the second half of the 256-bit key)
- mᵢ are 16-byte message blocks (with 1 bit appended for padding)

### 11.2 Why Poly1305 Is Fast

The evaluation is a sequence of multiply-and-add operations in GF(2^130 − 5) — no S-boxes, no complex permutations. The field arithmetic uses the special form 2^130 − 5 which allows efficient reduction (multiply by 5 and shift). This makes Poly1305 extremely fast — often faster than the encryption it authenticates.

### 11.3 One-Time Key Requirement

Poly1305 uses a **one-time key** (r, s) per message — the same key must never be reused. In ChaCha20-Poly1305, the Poly1305 key is derived from the ChaCha20 keystream block 0 (with counter 0), so each message gets a fresh Poly1305 key. Reusing a Poly1305 key allows an attacker to forge tags by solving linear equations — the security proof requires r to be secret and used only once.

## 12. GCM Forbidden Attack: Detailed Derivation

### 12.1 The GHASH Function

GHASH computes a polynomial evaluation over GF(2^128):

GHASH_H(X₁, …, Xₙ) = ((…((X₁·H ⊕ X₂)·H ⊕ X₃)·H ⊕ …)·H ⊕ Xₙ)

where H = E_k(0^128) is the hash subkey, and Xᵢ are padded AAD and ciphertext blocks.

### 12.2 Nonce Reuse Catastrophe

If the same (key, nonce) encrypts two messages, the attacker obtains two GHASH evaluations with the same H. Given enough pairs, the attacker can solve for H using linear algebra over GF(2^128) — each GHASH evaluation is a linear function of H. Once H is known, the attacker can compute valid tags for arbitrary messages.

This is why AES-GCM implementations must enforce nonce uniqueness — the forbidden attack is not theoretical; it's a practical break requiring only a few hundred KB of ciphertext under reused nonces.

### 12.3 Tag Truncation Trade-offs

GCM tags are commonly truncated to 96 or 64 bits for bandwidth efficiency. The security loss is linear in the truncation: a t-bit tag provides ~t/2 bits of forgery resistance (birthday bound on tag guessing). NIST SP 800-38D recommends minimum 96-bit tags for most uses; 32-bit tags are only acceptable for very low-value data.

## 13. Composition Pitfalls: EtM vs. MtE vs. EaM

### 13.1 Encrypt-then-MAC (EtM) — The Safe Choice

EtM encrypts first, then MACs the ciphertext: c = Enc(k_e, m), t = MAC(k_m, c). The receiver verifies the MAC before decrypting.

**Security**: IND-CCA + INT-CTXT — the strongest composition. The MAC prevents any ciphertext modification from reaching the decryption oracle, so padding oracle attacks are impossible. This is the composition used in TLS 1.2's EtM cipher suites and recommended by all modern guidelines.

**Pitfall**: if the implementation decrypts before verifying the MAC (a common bug), the padding oracle vulnerability returns. The order of operations is critical.

### 13.2 MAC-then-Encrypt (MtE) — The Dangerous Choice

MtE MACs the plaintext first, then encrypts both: t = MAC(k_m, m), c = Enc(k_e, m ‖ t). The receiver decrypts, then verifies the MAC.

**Security**: IND-CPA + INT-PTXT — weaker than EtM. The decryption oracle processes unauthenticated ciphertext, so padding oracle attacks are possible if the implementation reveals padding validity. TLS 1.0/1.1 used MtE and was vulnerable to BEAST and padding oracle attacks.

**Pitfall**: the receiver must decrypt before checking the MAC — there's no way to verify integrity without first recovering the plaintext. This is inherent to MtE.

### 13.3 Encrypt-and-MAC (EaM) — Rarely Used

EaM encrypts the plaintext and MACs it separately: c = Enc(k_e, m), t = MAC(k_m, m). The receiver decrypts and verifies independently.

**Security**: provides INT-PTXT but not INT-CTXT — an attacker can modify the ciphertext without detection if they can also modify the MAC (which requires the MAC key). Rarely used because it doesn't provide ciphertext integrity.

## 14. AEAD Security Definitions

An AEAD scheme provides three security properties:

1. **IND-CCA**: confidentiality — ciphertexts are indistinguishable from random even with decryption oracle access.
2. **INT-CTXT**: ciphertext integrity — adversary cannot produce a new valid ciphertext (forgery).
3. **INT-PTXT**: plaintext integrity — adversary cannot modify plaintext without detection.

AEAD modes like AES-GCM and ChaCha20-Poly1305 provide all three. The security proof typically shows that the scheme is IND-CCA secure if the underlying cipher is IND-CPA secure and the MAC is EUF-CMA secure — the composition is proven secure, not just assumed.

### 14.1 Nonce-Misuse Resistant AEAD

Some AEAD modes are designed to remain secure even if nonces are reused:

- **AES-SIV** (Synthetic IV): derives the IV from the plaintext and key — nonce reuse safe but deterministic (same plaintext → same ciphertext).
- **AES-GCM-SIV**: combines GCM with SIV — nonce misuse resistant, used in some embedded systems.
- **HCTR**: hash-then-CTR — nonce misuse resistant but requires careful implementation.

These modes trade some performance and flexibility for robustness against implementation errors — valuable for systems where nonce management is difficult.

## 15. Real-World Implementation Checklist

- **Never reuse nonces**: GCM nonce reuse is catastrophic; use counters or random with collision monitoring.
- **Separate keys**: never use the same key for encryption and authentication — derive subkeys.
- **Authenticate AAD**: all unencrypted metadata (headers, sequence numbers) must be included in AAD.
- **Constant-time verification**: tag comparison must not leak timing information.
- **Truncation limits**: never truncate tags below the security level; 96-bit minimum for most uses.
- **Key rotation**: rotate keys periodically; forward secrecy requires ephemeral keys.
- **Algorithm agility**: support multiple AEAD modes for future migration.

## 16. Exercises

1. Implement HMAC-SHA256 in pseudocode and explain why the ipad/opad constants (0x36, 0x5C) are chosen. What happens if they're the same?
2. Derive the CMAC subkeys K₁ and K₂ for a toy block cipher. Show that messages of different lengths produce different tags.
3. Given two ciphertexts encrypted under the same AES-GCM nonce, show how to recover the GHASH key H and forge a valid tag for an arbitrary message. (This is the forbidden attack — understand why nonce uniqueness is mandatory.)
4. Compare the security of EtM vs. MtE for a CBC-mode block cipher: which provides IND-CCA security? Which is vulnerable to padding oracle attacks? Explain the order-of-operations requirement.
5. Poly1305 uses a one-time key (r, s). If the same key is reused for two messages, show how an attacker can forge a valid tag for a third message by solving linear equations over GF(2^130 − 5).
6. Design an AEAD scheme using only a hash function and a stream cipher: specify the construction, prove its security, and identify the nonce requirements.
7. Explain why AES-SIV is nonce-misuse resistant while AES-GCM is not. What are the trade-offs (performance, determinism, key size)?

## 17. Further Reading

- NIST SP 800-38B (CMAC), SP 800-38D (GCM), RFC 2104 (HMAC), RFC 8439 (ChaCha20-Poly1305).
- Rogaway, "Authenticated-Encryption Modes" — comprehensive survey.
- Bellare & Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition" (2000).
- Krovetz & Rogaway, "The Software Performance of Authenticated-Encryption Modes" (2011).
- Aumasson, *The Design of Cryptographic Hash Functions and Applications* — HMAC and MAC design.

## 18. Additional Depth: MAC Security Hierarchy and Attack Scenarios

### 18.1 The MAC Security Hierarchy

MAC security notions form a hierarchy:

- **EUF-CMA** (Existential Unforgeability under Chosen-Message Attack): adversary cannot produce any valid (m, t) pair for a new message — the standard notion.
- **SUF-CMA** (Strong EUF-CMA): adversary cannot produce a valid (m, t) pair even for a previously-signed message with a *different* tag — prevents tag malleability.
- **PRF security**: the MAC is indistinguishable from a random function — stronger than EUF-CMA, needed for some protocol compositions.
- **Information-theoretic security**: no computational assumption — only achievable with keys as long as messages (Wegman–Carter).

Most deployed MACs (HMAC, CMAC, Poly1305) provide EUF-CMA; some (HMAC in idealized models) provide PRF security. SUF-CMA is rarely required but important for protocols that might see tag transformations.

### 18.2 Real-World MAC Attack Scenarios

- **Length extension**: naive H(key ‖ message) allows extending messages — fixed by HMAC or prefix-free encoding.
- **Timing attacks**: early-exit comparison leaks tag validity — fixed by constant-time comparison.
- **Key reuse across protocols**: same MAC key in two protocols enables cross-protocol forgery — fixed by key separation.
- **Truncated tags**: reducing tag size below security level enables brute-force forgery — fixed by minimum tag length requirements.
- **Nonce/IV reuse in AEAD**: GCM nonce reuse enables tag forgery — fixed by nonce uniqueness enforcement.

### 18.3 The Encrypt-then-MAC Proof Intuition

EtM's security proof relies on the MAC providing INT-CTXT: the adversary cannot produce a new valid ciphertext without the MAC key. This means the decryption oracle only ever sees ciphertexts that were honestly generated — the adversary cannot use the decryption oracle as a padding oracle because invalid ciphertexts are rejected before decryption. This is the key difference from MtE, where the decryption oracle processes unauthenticated input.

The proof typically proceeds by a hybrid argument: first replace the MAC with an ideal MAC (indistinguishable by EUF-CMA security), then replace the encryption with an ideal encryption (indistinguishable by IND-CPA/CCA security). The composition is secure if both components are secure — this is the compositional reasoning that makes EtM the recommended choice.
