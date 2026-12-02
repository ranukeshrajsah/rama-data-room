---
id: cr-002
title: "Symmetric Block Ciphers: Feistel, SPN, AES, and Modes of Operation"
domain: cryptography
subdomain: symmetric_ciphers
abstract: "Block cipher design and analysis: Feistel networks, substitution-permutation networks, AES (Rijndael) internals, DES/3DES history and weaknesses, modes of operation (ECB, CBC, CTR, GCM), and the security properties required of block ciphers including IND-CPA/IND-CCA."
keywords: [block cipher, AES, Rijndael, Feistel, SPN, DES, modes of operation, ECB, CBC, CTR]
agent: agent_security_graphics
created: "2026-11-24"
updated: "2026-11-25"
version: 0.2
sources: ["FIPS 197 AES specification", "Daemen & Rijmen — The Design of Rijndael", "NIST SP 800-38A modes", "Biham & Shamir differential cryptanalysis"]
evidence_class: officially_specified
related: [cr-001, cr-003, cr-005]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/02_symmetric_block_ciphers.md
document_type: document
last_reviewed: 2026-11-25
---

# Symmetric Block Ciphers

Block ciphers encrypt fixed-size blocks under a shared key. They are the workhorses of symmetric cryptography — AES alone secures the majority of encrypted data on the internet.

## 1. Design Principles

A secure block cipher must be:

- **Confusion**: complex relationship between key and ciphertext — S-boxes (substitution tables) provide this.
- **Diffusion**: each plaintext bit affects many ciphertext bits — permutation layers.
- **Sufficient rounds**: enough iterations that no shortcut attack exists — AES has 10/12/14 rounds for 128/192/256-bit keys.

Two classical structures:

### Feistel network

Split block into halves L, R; each round: L' = R, R' = L ⊕ F(R, K). The round function F need not be invertible — decryption uses the same structure. DES (Data Encryption Standard, 1977) is a 16-round Feistel cipher with 64-bit blocks — now broken (56-bit key brute-forced in 1998; Sweet32 birthday attack on 64-bit blocks).

**3DES** (Triple DES): DES applied three times with two/three keys — extends effective key to 112/168 bits but still limited by 64-bit block (Sweet32). Deprecated for new systems; still used in legacy payment systems with mitigations.

### Substitution-Permutation Network (SPN)

Modern ciphers use SPN: SubBytes (S-box) → ShiftRows → MixColumns → AddRoundKey, repeated. AES is the canonical SPN — designed for efficient hardware/software implementation with strong security margins.

## 2. AES (Rijndael)

The Advanced Encryption Standard (FIPS 197, 2001) — selected via open competition:

- **Block size**: 128 bits (Rijndael also defined 192/256-bit blocks; AES standardizes 128).
- **Key sizes**: 128, 192, 256 bits — 10/12/14 rounds respectively.
- **Round structure**: SubBytes (nonlinear S-box — multiplicative inverse in GF(2⁸) + affine transform), ShiftRows (byte permutation), MixColumns (linear diffusion over GF(2⁸)), AddRoundKey (XOR with round key).
- **Key schedule**: expands key into round keys via S-box and rotations — related-key attacks considered in design.
- **Security**: no practical attacks against full AES; best known are reduced-round (7 rounds for AES-128 with impractical complexity). Side-channel resistance requires implementation care (constant-time, masking — treatise 15).

## 3. Modes of Operation

Block ciphers encrypt blocks; modes define how to encrypt messages of arbitrary length. Critical security distinction: **ECB mode is insecure** for most uses — identical plaintext blocks produce identical ciphertext blocks, leaking patterns (the famous ECB penguin image).

- **ECB** (Electronic Codebook): each block independent — deterministic, leaks structure. Never use for messages; acceptable only for single-block encryption of fixed data.

- **CBC** (Cipher Block Chaining): c_i = E(p_i ⊕ c_{i-1}) — IV must be random/unpredictable; padding oracle attacks possible if padding errors are distinguishable (POODLE, Lucky13). IND-CPA secure with proper padding (e.g., randomized padding), not IND-CCA.

- **CTR** (Counter): keystream = E(counter++), XOR with plaintext — turns block cipher into stream cipher; no padding needed, parallelizable; nonce reuse catastrophic (two-time pad).

- **CFB/OFB**: ciphertext/plaintext feedback variants — stream cipher modes; OFB has error propagation issues.

- **GCM** (Galois/Counter Mode): CTR encryption + GHASH authentication — authenticated encryption (AEAD); nonce reuse breaks security completely; standard for TLS.

- **CCM**: another AEAD mode — used in some protocols.

- **XTS**: disk encryption mode — tweakable, handles sector-level random access without IV storage.

## 4. Security Requirements for Block Ciphers

Beyond IND-CPA/IND-CCA (treatise 01):

- **Avalanche effect**: single-bit plaintext/key change → ~50% ciphertext bits change.
- **Linear/differential cryptanalysis resistance**: Biham-Shamir attacks on reduced-round ciphers informed AES design.
- **Related-key resistance**: cipher shouldn't weaken when same plaintext encrypted under related keys.
- **Slide attacks**: self-similar round structure vulnerabilities — design must avoid periodicity.

## 5. Implementation Considerations

- **Constant-time**: no data-dependent branches/timing — side-channel resistance requires constant-time implementations (AES-NI hardware instructions help).
- **Hardware acceleration**: AES-NI (Intel/AMD), ARMv8 crypto extensions — orders of magnitude faster than software.
- **Mode selection**: never ECB for messages; prefer AEAD modes (GCM, CCM) or CTR+HMAC for authenticated encryption.
- **IV/nonce management**: random IVs for CBC, unique nonces for CTR/GCM — reuse is catastrophic.

## 6. Summary

Block ciphers provide the symmetric encryption primitive: AES (SPN) is the current standard, DES/3DES are legacy with known weaknesses. Modes transform block ciphers into message ciphers — ECB is insecure, CBC/CTR need careful IV management, AEAD modes (GCM/CCM) provide confidentiality + integrity. Security requires both algorithmic strength and correct implementation — constant-time code, proper nonce handling, and avoidance of deprecated constructions.

## 7. AES Internals in Detail

### 7.1 State Representation

AES treats the 128-bit input as a 4×4 array of bytes, filled column-wise: byte i of the input goes to position (row = i mod 4, column = ⌊i/4⌋). All operations are defined on this state array.

### 7.2 The S-Box

The AES S-box is not an arbitrary table — it has algebraic structure that aids analysis while providing the needed nonlinearity:

1. Compute the multiplicative inverse of the input byte in GF(2⁸) (with the convention 0⁻¹ = 0), represented as a polynomial over GF(2) modulo the irreducible polynomial x⁸ + x⁴ + x³ + x + 1 (0x11B).
2. Apply an affine transformation: b = A·a ⊕ 0x63, where A is a fixed 8×8 binary matrix.

This construction gives the S-box excellent cryptographic properties: it has differential uniformity 4 (the minimum possible for a permutation on 8 bits is 4, achieved by the AES S-box and the inverse S-box), a maximum LAT (linear approximation table) entry of 32/256 = 2⁻³, and algebraic degree 7. These bounds are what the designers of differential and linear cryptanalysis use to bound attacks: each S-box application can be approximated linearly with bias at most 2⁻⁴, and differential characteristics through the full cipher require tracking probabilities across all S-boxes.

**Worked example — one round.** Take plaintext state as the identity matrix bytes 00 01 02 … 0F arranged column-wise. After AddRoundKey with round key k₀, each byte b becomes b ⊕ k₀[i]. SubBytes replaces each byte via the S-box (e.g., 0x00 ↦ 0x63, 0x53 ↦ 0xed). ShiftRows rotates row r left by r positions: row 1 shifts by 1, row 2 by 2, row 3 by 3 — this spreads each byte's influence across columns. MixColumns treats each column as a vector over GF(2⁸) and multiplies by the fixed matrix:

```
[02 03 01 01]
[01 02 03 01]
[01 01 02 03]
[03 01 01 02]
```

The coefficients 01, 02, 03 are field elements; 02 = x, 03 = x + 1. Multiplication in GF(2⁸) is polynomial multiplication mod 0x11B — xtime(a) = (a << 1) ⊕ (0x1B if high bit set). MixColumns is where diffusion happens: changing one input byte changes all four output bytes of its column, and after ShiftRows those changes land in different columns for the next round.

### 7.3 Key Schedule

The key schedule expands the cipher key into n_r + 1 round keys of 128 bits each (n_r = 10/12/14). For AES-128, the 16-byte key becomes 11 round keys = 176 bytes. The schedule operates on 32-bit words:

- Words w[0..3] are the key bytes.
- For i ≥ 4: w[i] = w[i−4] ⊕ g(w[i−1]) where g applies RotWord (rotate bytes), SubWord (S-box each byte), and Rcon (round constant, a power of x in GF(2⁸) in the high byte) — but only every 4th word; otherwise w[i] = w[i−4] ⊕ w[i−1].
- AES-192 and AES-256 interleave additional words (the schedule differs subtly — AES-256 applies SubWord to two words per cycle).

Security relevance: the designers analyzed related-key attacks — scenarios where an adversary observes encryptions under keys differing in known ways. Early AES had a related-key weakness (Biryukov–Khovratovich 2009, a related-key attack on AES-256 with 2^99 complexity — impractical but notable); the current assessment is that full AES remains secure against related-key attacks at practical complexity levels. Still, related-key security is *not* part of the standard IND-CPA model — it's an additional property needed when keys might be derived from a master key in structured ways.

### 7.4 Reduced-Round Analysis

The security margin is measured by how many rounds can be attacked:

- Best known attacks on AES-128 reach about 7 rounds (Biclique attack, ~2^126 — barely below exhaustive 2^128); 8-round attacks exist at 2^126.1 for AES-192 and similar for AES-256.
- Square/integral attacks, impossible differentials, and mixture differential cryptanalysis all break reduced-round variants.
- The full 10/12/14 rounds have comfortable margins; no attack better than exhaustive key search is known.

This margin matters for long-term confidence: cryptanalysis typically improves incrementally, and a cipher broken at 7 of 10 rounds with 2^126 work is not imminently threatened, but a cipher broken at 9 of 10 rounds would be.

## 8. DES and the Feistel Structure, Examined

### 8.1 DES Round Function

DES operates on 64-bit blocks with a 56-bit key (plus 8 parity bits). Each of 16 rounds:

1. **Expansion**: the 32-bit right half R is expanded to 48 bits by duplicating bits (E-table) — this ensures every bit of R affects the S-boxes.
2. **Key mixing**: XOR with 48 bits of round key (derived from the 56-bit key via PC-1 permutation, 16 rotations, PC-2 selection).
3. **S-boxes**: eight 6→4 bit substitution boxes — the only nonlinearity in DES. Each takes 6 bits, outputs 4. DES's S-boxes were designed by NSA with criteria classified until the 1990s; later analysis (Coppersmith) showed they were strengthened against differential cryptanalysis *before* Biham–Shamir publicly discovered the technique — a remarkable example of classified defensive cryptanalysis.
4. **Permutation**: P-box spreads output bits.
5. **Feistel swap**: new L = R, new R = L ⊕ F(R, K).

### 8.2 Why Feistel Works

The Feistel structure guarantees invertibility regardless of F's invertibility: decryption applies rounds in reverse order with the same F. Each round is an involution-like permutation on (L, R). Three rounds of Feistel already provide meaningful diffusion; DES's 16 rounds provide substantial margin. The weakness was never the structure but the parameters: 56-bit keys fell to brute force (EFF's Deep Crack, 1998, ~56 hours; modern GPU clusters do it in hours for ~$10k of hardware time).

### 8.3 Attacks That Killed DES

- **Brute force**: 2^56 ≈ 7.2 × 10^16 — within reach of distributed computing since the late 1990s.
- **Differential cryptanalysis**: Biham–Shamir (1990) — chosen-plaintext attack needing 2^47 chosen plaintexts on 15-round DES; full 16-round DES resisted at 2^58 (more than brute force).
- **Linear cryptanalysis**: Matsui (1993) — known-plaintext attack with 2^43 known plaintexts, bias 2^-3 per approximation.
- **Sweet32** (2016): the *birthday attack on the block size* — with 64-bit blocks, after ~2^32 blocks under one key, ciphertext blocks collide, and in CBC/CTR modes this leaks plaintext XOR relationships. This killed 3DES for bulk encryption regardless of key length, because the effective security is bounded by block size birthday collisions.

### 8.4 Why AES's 128-bit Block Is Also Limited

The Sweet32 lesson applies to AES too: with a 128-bit block, birthday collisions appear after ~2^64 blocks (256 exabytes — not a practical limit for most uses, but relevant for disk encryption where a single key encrypts petabytes over years, and for TLS where a single session key might encrypt many records). This is why:

- TLS 1.3 caps the number of records per key.
- Disk encryption uses XTS with per-sector tweaks, effectively getting independent block cipher calls per sector.
- Some protocols derive fresh keys after a bounded amount of data (key update mechanisms in TLS 1.3, Signal's ratchet).

## 9. Modes of Operation: Detailed Analysis

### 9.1 ECB — Why Patterns Leak

ECB encrypts each block independently: c_i = E_k(p_i). If plaintext has repeated blocks (images with uniform backgrounds, HTML with padding, database records with fixed fields), the ciphertext reveals the repetition pattern exactly — identical plaintext blocks give identical ciphertext blocks. The famous ECB penguin demonstrates that even without decrypting, an observer learns the image's structure. Formally, ECB is deterministic, so it cannot be IND-CPA secure for messages longer than one block: an adversary submitting m₀ = 0^128‖0^128 and m₁ = 0^128‖1^128 can distinguish by checking whether c₁ = c₂.

The only acceptable ECB use is encrypting a single fixed-size block or data that is already pseudorandom (e.g., encrypting a random key — a use that survives in some KEM designs like RSA-KEM, though even there it's better to use proper padding).

### 9.2 CBC — The Padding Oracle Derivation

CBC encryption: c_i = E_k(p_i ⊕ c_{i−1}), c_0 = IV. CBC decryption: p_i = D_k(c_i) ⊕ c_{i−1}. The padding oracle attack (Vaudenay 2002; practical: POODLE 2014, Lucky13 2013) works when the decryption oracle distinguishes "padding valid" from "padding invalid":

1. Attacker submits modified ciphertext blocks; the oracle reveals whether the last block's padding is valid.
2. By iterating byte-by-byte over ~256 queries per byte, the attacker recovers the intermediate value D_k(c_i) for each block, then XORs with c_{i−1} to get plaintext.

The fix is not to make padding unambiguous but to authenticate: in encrypt-then-MAC, the MAC is verified *before* decryption, so invalid ciphertexts are rejected without revealing padding validity. TLS 1.3 removed CBC entirely partly for this reason — AEAD modes have no padding.

### 9.3 CTR — The Two-Time Pad Failure

CTR mode: c_i = p_i ⊕ E_k(IV + i) (counter as nonce). Encryption and decryption are identical operations. The catastrophic failure mode is nonce reuse: if the same (key, IV) pair encrypts two messages m and m', then c ⊕ c' = m ⊕ m' — the keystream cancels, leaving the XOR of the plaintexts. With crib-dragging (guessing likely plaintext fragments), the full plaintexts can be recovered. Real incidents: early TLS implementations, the Linux kernel's /dev/urandom-based nonce generation bugs, and most notably the reuse of nonces in some VPN implementations.

CTR nonce requirements: the pair (key, nonce) must be unique across all encryptions. Two safe strategies: (a) random 96-bit nonces — collision probability becomes significant only after ~2^48 messages (birthday bound); (b) deterministic counters — safe if the counter never wraps and restarts are handled.

### 9.4 GCM — GHASH and Its Limits

GCM combines CTR-mode encryption with GHASH authentication:

- Encryption: identical to CTR with counter J0 = IV ‖ 0^31‖1 (for 96-bit IVs).
- Authentication: GHASH computes a polynomial evaluation over GF(2^128):
  GHASH_H(A, C) = (((A_1·H ⊕ C_1)·H ⊕ A_2)·H ⊕ C_2)·H ⊕ … ⊕ T
  where H = E_k(0^128) is the hash subkey, and A, C are padded AAD and ciphertext blocks.

GHASH is a polynomial hash — its security relies on the secrecy of H (derived from the block cipher). Known results:

- **Nonce reuse is fatal**: if the same nonce is used twice, the attacker obtains two GHASH evaluations with the same H, which allows recovering H via linear algebra, after which the attacker can forge tags for arbitrary messages. This is why AES-GCM deployments must enforce unique nonces — NIST SP 800-38D limits each key+nonce pair to 2^32 invocations of the underlying cipher.
- **Truncated tags**: GCM tags are commonly truncated to 96 or 64 bits; the security loss is linear in the truncation — a 32-bit tag gives only ~2^32 forgery resistance.
- **AAD is authenticated but not encrypted** — it must be integrity-protected metadata (headers, sequence numbers), not secret data.

### 9.5 XTS — Disk Encryption Mode

XTS (XEX-based tweaked codebook) is designed for random-access storage encryption:

- Each sector is encrypted independently with a tweak derived from the sector number — same plaintext in different sectors gives different ciphertext.
- The tweak is multiplied by α (a primitive element in GF(2^128)) per block within the sector, then XORed into the plaintext before encryption and the ciphertext after — this is the XEX construction.
- No authentication: integrity is provided by filesystem checksums or dedicated AEAD layers above it. This is an accepted trade-off for random-access disk encryption — the threat model is confidentiality against offline theft of the disk, not active tampering.

## 10. Other Notable Block Ciphers

- **Serpent**: AES finalist — 32 rounds, 4-bit S-boxes, conservative design; slower than AES but very conservative security margin. Largely unused.
- **Twofish**: AES finalist — key-dependent S-boxes, 16 rounds; complex, not widely deployed.
- **Camellia**: Japanese standard (NESSIE, ISO) — Feistel-like SPN hybrid, comparable to AES.
- **SM4**: Chinese national standard — 128-bit block, 32 rounds, similar structure to AES; mandated in Chinese commercial cryptography regulations.
- **PRESENT, SIMON, SPECK**: lightweight block ciphers for constrained devices — smaller state, fewer rounds, designed for low gate counts.
- **Threefish, Skein**: SHA-3 candidate hash functions also usable as block ciphers — large state (256-1024 bits), not standardized for encryption but used in some protocols.
- **Kuznyechik (GOST R 34.12-2015)**: Russian national standard — 128-bit block, 10 rounds, Feistel-like.

## 11. Block Cipher Security Notions Beyond IND-CPA

A block cipher is a ** pseudorandom permutation (PRP)** — indistinguishable from a random permutation. The relevant security notions:

- **PRP security (single-user)**: adversary with oracle access to E_k(·) or E_k⁻¹(·) cannot distinguish from a random permutation — equivalent to IND-CPA for the block cipher used in ECB-like settings.
- **Strong PRP**: adversary gets both forward and inverse oracle access — needed for security proofs of CBC decryption (where the adversary effectively gets D_k via malformed ciphertext queries).
- **Multi-user security**: distinguishing encryptions under *different* keys — the relevant notion for TLS where many sessions use different keys. Multi-user attacks exploit codebook structure across users and can be stronger than single-user bounds suggest (the "multi-user PRP" bounds by Bellare–Kohno).
- **Related-key security**: security when the adversary can query under keys related to the target key by known transformations — needed for protocols that derive many keys from a master key. AES was not originally designed for related-key security; the 2009 related-key attack on AES-256 showed the gap between assumed and proven properties.
- **Slide attacks**: exploit self-similar round structure — if all rounds are identical (no round constants), a slid pair of plaintexts produces slid ciphertexts. AES avoids this via round constants and key schedule asymmetry.

## 12. Implementation Security Checklist

- **Constant-time**: all operations independent of secret data — table lookups on secret indices leak via cache timing; bitsliced or vectorized implementations needed for AES software.
- **AES-NI / ARM crypto extensions**: hardware instructions provide constant-time AES and significant speedup — use them when available.
- **Nonce/IV generation**: never reuse; random IVs need ≥ block size bits of entropy (96-bit random IVs for GCM give ~2^32 messages before birthday collision on the tag computation).
- **Key management**: keys in HSMs/secure enclaves, zeroization after use, no key-dependent branches.
- **Mode selection**: AEAD modes (GCM, CCM, ChaCha20-Poly1305) for new protocols; EtM composition for legacy CBC; never ECB for structured data.
- **Authentication of metadata**: AAD in AEAD modes must cover sequence numbers, headers, and any unencrypted fields — otherwise attackers can reorder or modify unauthenticated fields.

## 13. Exercises

1. Derive the CBC encryption equations for a 3-block message with IV. Show that flipping a bit in c_1 changes p_2 predictably and garbles p_3.
2. Show that ECB encryption of two identical blocks always produces identical ciphertext, and construct an explicit IND-CPA adversary with advantage 1 against ECB for 2-block messages.
3. Compute one AES round by hand for a small state: given state [[0x00,0x11,0x22,0x33],…] and round key, apply SubBytes, ShiftRows, MixColumns, AddRoundKey. Verify the MixColumns matrix multiplication in GF(2⁸).
4. Explain why DES's key schedule rotates the key register by different amounts each round, and what attack this prevents.
5. Prove that CBC with a random IV is IND-CPA secure if the block cipher is a secure PRP — write the reduction adversary B explicitly.
6. GCM nonce reuse: given two ciphertexts under the same nonce, show how to recover the GHASH key H and forge a tag for an arbitrary message. (This is the forbidden attack — the point is to understand why nonce uniqueness is mandatory.)
7. Compare the birthday bounds: for a 64-bit block cipher (DES) vs. 128-bit (AES), how many blocks can be safely encrypted under one key before collision attacks become feasible? Relate to Sweet32.

## 14. Further Reading

- Daemen & Rijmen, *The Design of Rijndael* — the definitive AES design document.
- NIST FIPS 197 (AES), FIPS 46-3 (DES), SP 800-38A (modes), SP 800-38D (GCM).
- Biham & Shamir, *Differential Cryptanalysis of the Data Encryption Standard* — the attack that reshaped cipher design.
- Matsui, "Linear Cryptanalysis Method for DES Cipher" (1993).
- Menezes, van Oorschot & Vanstone, *Handbook of Applied Cryptography* — comprehensive reference.
- Aumasson, *The Secret S-Box* — accessible history of S-box design including AES and the classified DES S-boxes.
