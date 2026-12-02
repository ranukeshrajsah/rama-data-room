---
id: cr-004
title: "Cryptographic Hash Functions"
domain: cryptography
subdomain: hash_functions
abstract: "Hash function design and analysis: formal properties (preimage, second-preimage, collision resistance), Merkle-Damgård construction and length extension attacks, SHA family history (SHA-1 to SHA-3), sponge construction, HMAC, and the collision attacks that reshaped the field."
keywords: [hash function, SHA-256, SHA-3, Merkle-Damgard, sponge, collision resistance, length extension, HMAC]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["FIPS 180-4 SHA family", "FIPS 202 SHA-3", "Merkle-Damgard 1989", "Wang et al. MD5 collision 2004", "NIST SP 800-107 HMAC"]
evidence_class: officially_specified
related: [cr-002, cr-005, cr-006]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/04_hash_functions.md
document_type: document
last_reviewed: 2026-11-25
---

# Cryptographic Hash Functions

Hash functions compress arbitrary-length input to fixed-size output. They are the glue of cryptography — digital signatures, password storage, integrity verification, blockchain, and HMAC all depend on them.

## 1. Formal Security Properties

A cryptographic hash function H: {0,1}* → {0,1}ⁿ must provide:

- **Preimage resistance**: given h = H(m), infeasible to find m' with H(m') = h — protects password hashes, commitments.
- **Second-preimage resistance**: given m, infeasible to find m' ≠ m with H(m') = H(m) — protects digital signatures (attacker can't forge signature on different message with same hash).
- **Collision resistance**: infeasible to find any m ≠ m' with H(m) = H(m') — the strongest property; birthday bound gives ~2^(n/2) security.

For an n-bit hash, ideal security: preimage 2ⁿ, second-preimage 2ⁿ, collision 2^(n/2).

## 2. Merkle-Damgård Construction

The dominant hash construction (MD5, SHA-1, SHA-2):

1. **Padding**: append 1-bit, zeros, then 64-bit message length.
2. **Chaining**: process message in blocks through compression function f, chaining state h_i = f(h_{i-1}, m_i).
3. **Output**: final state is the hash.

**Length extension attack**: given H(m) and length(m), attacker can compute H(m || padding || extension) without knowing m — because the chaining state after m is exposed as the hash. This breaks naive MAC constructions (key || message hashed directly) — the fix is HMAC (treatise 05) or prefix-free encoding.

**Collision attacks on MD construction**: Wang et al. (2004) found MD5 collisions using differential cryptanalysis — practical, seconds on laptop. SHA-1 collision demonstrated by Google/CWI (SHAttered, 2017) — 6,500 CPU-years of computation, chosen-prefix collisions cheaper. These attacks exploited the Merkle-Damgård structure + weak compression functions.

## 3. SHA Family

- **MD5** (1992): 128-bit output — collisions trivial (seconds). Broken; only for legacy compatibility.
- **SHA-1** (1995): 160-bit output — collision demonstrated 2017 (SHAttered). Deprecated for signatures (NIST disallowed 2013); still used for Git checksums (collision risk acceptable there).
- **SHA-2 family** (2001): SHA-224, SHA-256, SHA-384, SHA-512 — Merkle-Damgård with improved compression. Current standard; no practical attacks. SHA-256 dominates (Bitcoin, TLS, JWT).
- **SHA-3 family** (2015): Keccak-based — **sponge construction** instead of Merkle-Damgård.
  - Sponge: absorb input into state, permute, squeeze output — different structure, no length extension.
  - SHA3-256, SHA3-512, SHAKE128/256 (extendable output — arbitrary length).
  - Selected via NIST competition (2007-2012) — different design team (Belgian) from SHA-2 (NSA-designed).

## 4. Other Hash Functions

- **BLAKE2/BLAKE3**: faster than SHA-2, similar security — BLAKE3 is extremely fast (parallelizable), used in some systems.
- **Whirlpool**: ISO standard, less common.
- **RIPEMD-160**: older, used in Bitcoin address derivation (legacy).
- **Non-cryptographic hashes**: FNV, MurmurHash, xxHash — fast, not collision-resistant — for hash tables, not security.

## 5. HMAC — Hash-Based MAC

HMAC (RFC 2104) solves the length extension problem:

HMAC(K, m) = H((K ⊕ opad) || H((K ⊕ ipad) || m))

- **Key padding**: keys < block size padded with zeros; keys > block size hashed first.
- **Nested structure**: inner hash with ipad, outer with opad — length extension impossible because inner hash output is padded inside outer hash.
- **Security**: secure if H is a PRF (pseudorandom function) — proven for Merkle-Damgård hashes under mild assumptions.
- **Use**: API authentication, JWT signing (HS256), message authentication.

## 6. Applications

- **Digital signatures**: hash message, sign hash — signature schemes operate on hashes for efficiency.
- **Password storage**: slow hashes (bcrypt, Argon2 — treatise in cybersecurity) or PBKDF2 — never plain SHA-256 for passwords (too fast for brute force).
- **Data integrity**: checksums, file verification, blockchain.
- **Commitments**: hash of value commits without revealing — zero-knowledge proofs use this.
- **Randomness extraction**: hash DRBGs — NIST SP 800-90A.

## 7. Quantum Considerations

Grover's algorithm provides quadratic speedup for preimage attacks — effectively halves security bits. SHA-256 → ~128-bit post-quantum security, SHA-512 → ~256-bit. Collision resistance unaffected (Grover doesn't help collisions; BHT algorithm gives ~2^(n/3) — still adequate for SHA-256/512).

## 8. Summary

Hash functions require preimage, second-preimage, and collision resistance. Merkle-Damgård dominated for decades but length extension attacks and MD5/SHA-1 collisions exposed weaknesses — SHA-3's sponge construction is the modern alternative. HMAC provides secure MAC construction from hashes. SHA-256 remains the workhorse; SHA-3 provides an alternative construction; BLAKE3 offers speed. Post-quantum, Grover's algorithm halves effective preimage security — SHA-256 still provides ~128-bit security.

## 9. Compression Functions and the Merkle-Damgård Construction in Detail

### 9.1 The Davies–Meyer Construction

The Merkle–Damgård hash builds on a **compression function** f: {0,1}ⁿ × {0,1}ᵐ → {0,1}ⁿ that compresses a chaining value and a message block into a new chaining value. The canonical way to build f from a block cipher E is the **Davies–Meyer construction**:

f(h, m) = E_m(h) ⊕ h

Here the message block m serves as the *key* to the block cipher, and the chaining value h is the *plaintext*. The feed-forward XOR prevents trivial fixed points. This construction is proven collision-resistant (in the ideal cipher model) if E is an ideal cipher — the proof shows that finding a collision in f requires finding a collision in E or inverting E, both hard.

MD5 and SHA-1 both use Davies–Meyer variants; SHA-2 uses a modified version with additional message expansion. The choice of block cipher internals determines the compression function's resistance to differential and linear cryptanalysis — which is where Wang's attacks succeeded.

### 9.2 Padding and Length Encoding

Merkle–Damgård padding appends:

1. A single '1' bit.
2. Enough '0' bits to make the message length ≡ 448 mod 512 (for SHA-256's 512-bit blocks).
3. A 64-bit big-endian encoding of the *original* message length in bits.

This ensures the padded message is a multiple of the block size and that the length is unambiguous — critical for collision resistance because without length encoding, m and m‖padding could collide trivially.

### 9.3 Length Extension, Worked Example

Given H(m) = h for SHA-256, an attacker who knows m's length can compute H(m ‖ pad ‖ extension) without knowing m:

The hash processes m in blocks, producing intermediate state h_k = f(h_{k−1}, m_k). The final hash H(m) = h_k after processing the padded m. The padding is deterministic given length(m). So the attacker knows the full internal state after m — it IS the hash value. To extend, the attacker computes:

H(m ‖ extension) = continue_hashing(h_k, pad(m) ‖ extension)

where continue_hashing applies the compression function to the remaining blocks starting from state h_k. This requires no knowledge of m — only h_k and the ability to compute f. The attack is devastating for naive MACs: MAC = H(key ‖ message) allows an attacker who sees one MAC to compute valid MACs for extended messages.

**The fix**: HMAC's nested structure prevents this because the inner hash output is fed into the outer hash *with* the outer key — the attacker never sees the outer hash's input state. Alternatively, prefix-free MACs (e.g., H(prefix ‖ length ‖ message)) or randomized hashing also prevent extension.

## 10. The SHA-3 / Keccak Sponge Construction

### 10.1 Sponge Structure

SHA-3 uses the **sponge construction** instead of Merkle–Damgård:

- **State**: b-bit state (1600 bits for SHA-3), divided into rate r and capacity c.
- **Absorb phase**: XOR input blocks into the rate portion, apply permutation f (Keccak-f[1600]).
- **Squeeze phase**: output rate-sized blocks, applying f between blocks if more output needed.

For SHA3-256: rate = 1088 bits, capacity = 512 bits. For SHAKE128: rate = 1344, capacity = 256.

### 10.2 Why Sponge Avoids Length Extension

In Merkle–Damgård, the hash output IS the internal chaining state — exposing it exposes the state needed to continue hashing. In the sponge, the output is squeezed from the rate portion while the capacity portion remains secret — an attacker who sees the output cannot reconstruct the full state needed to continue absorbing. The capacity acts as a secret "key" that prevents extension.

### 10.3 Keccak Permutation

Keccak-f[1600] is a permutation on 1600 bits organized as 5×5×64 array of lanes. Each round applies:

- **θ (theta)**: column parity mixing — XOR each column's parity into all lanes.
- **ρ (rho)**: bit rotation within lanes — offsets chosen for good diffusion.
- **π (pi)**: lane permutation — rearranges lane positions.
- **χ (chi)**: nonlinear S-box layer — the only nonlinear step; operates on rows of 5 bits.
- **ι (iota)**: round constant XOR — breaks symmetry between rounds.

24 rounds for Keccak-f[1600]. The design is different from SHA-2's Davies–Meyer block cipher approach — it's a permutation-based sponge, providing natural resistance to length extension and a different cryptanalytic surface.

### 10.4 SHAKE — Extendable Output

SHAKE128 and SHAKE256 are extendable-output functions (XOFs): they can produce arbitrary-length output by continuing the squeeze phase. This is useful for key derivation (deriving 256-bit keys from a seed), random number generation, and as a PRF. SHAKE128 provides 128-bit security, SHAKE256 provides 256-bit.

## 11. Collision Attacks: A Detailed History

### 11.1 MD5 (Wang et al., 2004)

Xiaoyun Wang's team broke MD5 using **differential cryptanalysis**: they found pairs of messages (m, m') with specific XOR differences that propagate through the compression function with high probability. The attack complexity was ~2^39 — practical on a laptop in seconds.

The technique: MD5's compression function uses four rounds of operations on 32-bit words. Wang found "message modification" techniques that force specific differences to cancel out, reducing the probability of a successful collision to manageable levels. This was the first practical collision attack on a major hash function.

### 11.2 SHA-1 (SHAttered, 2017)

Google and CWI Amsterdam demonstrated the first SHA-1 collision (SHAttered) using an improved version of Wang's techniques plus massive computation:

- **Identical-prefix collision**: two different PDF files with the same SHA-1 hash — 6,500 CPU-years of computation (using Google's infrastructure over ~2 years).
- **Chosen-prefix collision**: two messages with attacker-chosen prefixes colliding — ~2^63.4 work, feasible for well-resourced attackers.

The attack exploited SHA-1's 80 rounds with weaknesses in the message expansion and round function — specifically, the fact that the same differential characteristics could be maintained through more rounds than MD5.

### 11.3 Current Status

- **MD5**: collisions trivial — seconds on commodity hardware.
- **SHA-1**: collisions demonstrated — still used in Git for checksums (where collision attacks are less relevant because Git uses SHA-1 for content addressing, not security), but deprecated for digital signatures since 2013.
- **SHA-2**: no practical attacks — the current standard. Best cryptanalysis reaches ~31/64 rounds for SHA-256 (reduced-round attacks only).
- **SHA-3**: no practical attacks — alternative construction with different security properties.

## 12. HMAC Security Proof Sketch

HMAC's security rests on the assumption that the compression function is a **PRF** (pseudorandom function) when keyed by the chaining value. The proof (Bellare 2006) shows:

If H is a Merkle–Damgård hash built on a compression function f that is a secure PRF, then HMAC is a secure PRF — meaning no PPT adversary can distinguish HMAC(K, ·) from a random function.

The proof technique: **indifferentiability**. HMAC is shown to be indifferentiable from a random oracle (or random function) when the compression function is ideal. The inner and outer hash constructions provide enough domain separation that length extension and other structural attacks fail.

The practical consequence: HMAC-SHA256 is secure as a MAC as long as SHA-256's compression function is a secure PRF — which is believed but not proven (the compression function could have undiscovered weaknesses). This is why HMAC is considered "hash-based" security: it inherits the hash function's security level but adds the PRF property needed for MAC security.

## 13. Quantum Considerations in Detail

### 13.1 Grover's Algorithm Impact

Grover's algorithm provides a quadratic speedup for unstructured search: finding a preimage of an n-bit hash takes ~2^(n/2) quantum operations instead of 2^n classical. This halves the effective security:

- SHA-256 preimage: 2^256 → 2^128 (still adequate)
- SHA-512 preimage: 2^512 → 2^256 (very adequate)
- Collision resistance: Grover doesn't directly help — collision finding is a different problem (BHT algorithm gives ~2^(n/3) for collisions, which for SHA-256 is ~2^85 — still adequate but worth noting)

### 13.2 BHT Algorithm

Brassard–Høyer–Tapp (BHT) extends Grover for collision finding: ~2^(n/3) quantum queries for an n-bit hash. For SHA-256, this gives ~2^85 — below the 2^128 classical birthday bound but still computationally infeasible. For SHA-512, ~2^171 — comfortably secure.

### 13.3 Practical Implications

Current hash functions remain secure against quantum attacks for the foreseeable future — Grover's quadratic speedup is significant but not catastrophic for 256-bit outputs. The transition to post-quantum cryptography focuses on public-key schemes (RSA, ECC, DH) where Shor's algorithm provides exponential speedup; hash functions are comparatively unaffected.

## 14. Applications in Depth

### 14.1 Digital Signatures

Signature schemes operate on hashes: Sign(sk, H(m)) produces σ; Verify(pk, H(m), σ) checks. This provides:

- **Efficiency**: signature size independent of message length.
- **Second-preimage requirement**: attacker must not find m' ≠ m with H(m') = H(m) — this is why signatures require collision-resistant hashes (or at least second-preimage resistant).
- **Hash agility**: protocols can upgrade hash functions without changing signature algorithms (though in practice algorithm agility is rarely deployed).

### 14.2 Password Storage

Plain SHA-256 is **never** used for password storage — it's too fast for brute-force attacks. Instead:

- **bcrypt**: adaptive cost factor, 72-byte password limit.
- **scrypt**: memory-hard, designed to resist GPU/ASIC attacks.
- **Argon2**: winner of Password Hashing Competition — memory-hard, side-channel resistant, recommended by OWASP.
- **PBKDF2**: NIST standard — iterated hashing with salt.

The principle: password hashing must be **slow and memory-hard** to make brute-force attacks expensive, while remaining fast enough for legitimate logins (~100ms).

### 14.3 Commitments and Zero-Knowledge Proofs

Hash commitments: commit to value v by publishing h = H(v ‖ r) where r is random. The commitment is **binding** (can't find v' ≠ v with H(v' ‖ r') = h — requires collision resistance) and **hiding** (h reveals nothing about v — requires preimage resistance). Zero-knowledge proofs use commitments extensively to hide witnesses while proving properties.

### 14.4 Randomness Extraction

Hash functions can extract uniform randomness from weak sources: NIST SP 800-90A specifies Hash_DRBG — a deterministic random bit generator based on hashing. The security relies on the hash function's preimage resistance: given the hash output, an adversary cannot determine the internal state.

### 14.5 Blockchain and Data Integrity

Bitcoin uses SHA-256d (double SHA-256) for block hashing — the double hash provides additional security margin against potential weaknesses in a single application. Ethereum uses Keccak-256 (the SHA-3 predecessor). Git uses SHA-1 for content addressing — collision attacks are theoretically possible but practically irrelevant for Git's use case (content-addressed storage, not security).

## 15. Exercises

1. Implement the Davies–Meyer compression function using a toy block cipher (e.g., a 16-bit block cipher). Show that f(h, m) = E_m(h) ⊕ h is collision-resistant in the ideal cipher model.
2. Given SHA-256(m) and length(m), compute SHA-256(m ‖ pad ‖ "extra") without knowing m. Write pseudocode for the length extension attack.
3. Explain why HMAC prevents length extension attacks while naive H(key ‖ message) does not. Draw the computation graph for both constructions.
4. The sponge construction's capacity c provides security against state recovery. For SHA3-256 (rate 1088, capacity 512), what is the security level against preimage attacks? Against collision attacks? Relate to the capacity size.
5. Wang's MD5 attack used differential cryptanalysis with message modification. Explain why the attack complexity (2^39) is much lower than brute-force collision search (2^64) — what structural weakness did Wang exploit?
6. Compare the quantum security of SHA-256 vs. SHA-512 for preimage and collision attacks. Which provides better post-quantum security margin?
7. Design a password hashing scheme using Argon2: specify memory cost, time cost, and parallelism parameters for a system that must handle 1000 logins/second on commodity hardware.

## 16. Further Reading

- FIPS 180-4 (SHA-2), FIPS 202 (SHA-3/Keccak).
- Merkle & Damgård, "A Method for Producing a Fingerprint" (1979).
- Wang et al., "Collisions for Hash Functions" (2004) — MD5 attack.
- Stevens et al., "The first collision for full SHA-1" (2017) — SHAttered.
- Keccak team, "Keccak" submission to SHA-3 competition.
- Bellare, "New Proofs for NMAC and HMAC" (2006).

## 17. Additional Depth: Structural Properties and Second-Preimage Resistance

### 17.1 Second-Preimage vs. Collision Resistance

A subtle but important distinction: collision resistance (finding *any* pair m ≠ m' with H(m) = H(m')) is weaker than second-preimage resistance (given a specific m, finding m' ≠ m with H(m') = H(m)). Birthday attacks give collision resistance ~2^(n/2) but second-preimage resistance ~2^n — a factor of 2^(n/2) difference. For SHA-256, collision resistance is ~2^128 while second-preimage resistance is ~2^256.

This distinction matters for signatures: a signature on H(m) is vulnerable if an attacker can find m' with H(m') = H(m) — that's a *second-preimage* attack, not a collision attack. The attacker doesn't get to choose m — it's fixed by the legitimate signer. This is why signatures only require second-preimage resistance, while protocols that commit to hashes (e.g., blockchain) need collision resistance.

### 17.2 Herding Attacks and the Kelsey–Schneier Construction

A **herding attack** (Kelsey & Schneier 2004) is a chosen-prefix collision variant: given a target hash value h*, an attacker can find a message m with H(m) = h* in time ~2^(n−k) after precomputation of 2^k work — a time-memory tradeoff. For SHA-256, this means an attacker who invests 2^128 work can later produce a preimage in 2^128 time, but the precomputation is the bottleneck. Herding attacks are relevant to digital signatures: an attacker who precomputes a large diamond structure can later "herd" a signature request into a collision.

### 17.3 The Random Oracle Model for Hash Functions

In the random oracle model, H is treated as a truly random function — each input gets an independent uniform output. This model is used to prove security of hash-based constructions (RSA-FDH signatures, Fiat-Shamir, HMAC in some analyses). The known limitation (Canetti–Goldreich–Krawczyk 1998) is that there exist schemes provably secure in ROM yet insecure for *every* concrete hash function — the separation relies on the adversary being able to program the oracle's outputs, which a real hash function cannot do. In practice, ROM proofs are considered strong heuristic evidence, but standard-model proofs are strictly stronger.

### 17.4 Hash Function Agility and Migration

The history of hash function failures (MD5 → SHA-1 → SHA-2 → SHA-3) demonstrates the importance of **algorithm agility**: the ability to upgrade cryptographic primitives without redesigning protocols. TLS supports multiple hash algorithms in cipher suites; JWT allows algorithm selection; SSH supports multiple MACs. However, agility is rarely exercised in practice — most systems deploy a single algorithm and don't plan for migration. The post-quantum transition is forcing the issue: hybrid signatures and dual-algorithm deployments are being designed specifically to enable future algorithm changes.

### 17.5 Extendable Output Functions (XOFs) in Practice

SHAKE128/SHAKE256 (and KangarooTwelve, a parallel variant) provide arbitrary-length output, making them versatile primitives:

- **Key derivation**: derive 256-bit keys, 512-bit seeds, or arbitrary-length key material from a single hash.
- **PRF construction**: SHAKE can be used as a pseudorandom function for MACs, stream ciphers, and protocol transcripts.
- **Randomness extraction**: extend a short seed to arbitrary-length pseudorandom output.
- **File integrity**: hash large files with streaming XOF output.

The security level is determined by the capacity (256 bits for SHAKE128, 512 bits for SHAKE256) — the rate can be adjusted for performance without affecting security.
