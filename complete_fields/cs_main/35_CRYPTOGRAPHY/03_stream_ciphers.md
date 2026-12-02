---
id: cr-003
title: "Stream Ciphers and Authenticated Encryption"
domain: cryptography
subdomain: stream_ciphers
abstract: "Stream cipher design and analysis: keystream generation, synchronous vs. asynchronous ciphers, RC4 history and weaknesses, ChaCha20 and Salsa20 modern designs, LFSR-based ciphers and their cryptanalysis, nonce requirements, and the relationship between stream ciphers and AEAD modes."
keywords: [stream cipher, ChaCha20, Salsa20, RC4, LFSR, keystream, nonce, authenticated encryption]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["RFC 8439 ChaCha20-Poly1305", "DJB Salsa20/ChaCha specifications", "RFC 4345 RC4", "Menezes et al. Handbook of Applied Cryptography"]
evidence_class: officially_specified
related: [cr-002, cr-005, cr-015]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/03_stream_ciphers.md
document_type: document
last_reviewed: 2026-11-25
---

# Stream Ciphers

Stream ciphers encrypt by XORing plaintext with a pseudorandom keystream — bit-by-bit or byte-by-byte. They are simpler and faster than block ciphers for certain applications but require careful nonce management.

## 1. Formal Definition

A stream cipher consists of:

- **Key**: secret seed.
- **Nonce/IV**: unique per encryption — critical for security.
- **Keystream generator**: produces pseudorandom bitstream.
- **Encryption**: c = m ⊕ KS (XOR).
- **Decryption**: m = c ⊕ KS (same operation — XOR is self-inverse).

Security requires the keystream to be indistinguishable from random — IND-CPA security means ciphertexts leak no information about plaintext structure.

## 2. Synchronous vs. Asynchronous

- **Synchronous**: keystream depends only on key + nonce — independent of plaintext/ciphertext. Enables random access, parallelization; loses synchronization if bits are lost/inserted.
- **Asynchronous (self-synchronizing)**: keystream depends on previous ciphertext — resynchronizes automatically after errors; error propagation limited; harder to parallelize.
- **Most modern ciphers are synchronous** — error-free channels (TCP) make resynchronization unnecessary.

## 3. RC4 — The Cautionary Tale

RC4 (Rivest 1987) was the dominant stream cipher for ~20 years (WEP, TLS, SSH):

- **Design**: key-scheduling algorithm (KSA) + pseudo-random generation algorithm (PRGA) — state is a 256-byte permutation.
- **Weaknesses discovered**: Fluhrer-Mantin-Shamir (2001) broke WEP in minutes; Klein's attack, broadcast attacks — biases in keystream bytes.
- **Practical attacks**: TLS RC4 biases allowed plaintext recovery over many connections — disabled in TLS 1.3.
- **Lesson**: "no known attack" for decades ≠ security; design simplicity doesn't imply strength; statistical biases accumulate over many samples.

## 4. ChaCha20 and Salsa20

Modern stream ciphers designed by Daniel J. Bernstein:

- **ChaCha20**: ARX (add-rotate-XOR) design — 20 rounds of quarter-round operations on 16 32-bit words. No S-boxes — simple, fast, constant-time by design.
- **Salsa20**: predecessor — similar ARX structure, different round function arrangement.
- **Security**: no practical attacks; reduced-round versions analyzed extensively (8-round attacks exist with impractical complexity); strong statistical properties.
- **Performance**: extremely fast on software — no AES-NI required; used in TLS 1.3, WireGuard, Signal, OpenSSH.
- **Hardware**: increasingly hardware-accelerated — ARMv8 crypto extensions, Intel VAES/AVX-512.

## 5. LFSR-Based Ciphers

Linear Feedback Shift Registers — historical stream cipher building blocks:

- **Design**: shift register with feedback polynomial — produces pseudorandom sequence.
- **Examples**: A5/1 (GSM), E0 (Bluetooth), self-shrinking generator.
- **Cryptanalysis**: Berlekamp-Massey algorithm recovers LFSR state from keystream — linear complexity is the weakness.
- **Nonlinear combinations**: combining multiple LFSRs with nonlinear functions — harder but still analyzed.
- **Modern use**: LFSRs still appear in some lightweight ciphers and as building blocks, but never alone for security.

## 6. Nonce Requirements

The nonce/IV is critical:

- **Uniqueness**: each (key, nonce) pair must encrypt at most one message — reuse is catastrophic (two-time pad: XOR of ciphertexts reveals XOR of plaintexts).
- **Random vs. counter**: 96-bit random nonces (collision-resistant for ~2⁴⁸ messages) or sequential counters — both acceptable if managed correctly.
- **Implementation bugs**: nonce reuse has broken real systems — WEP used 24-bit IVs (reused quickly), early TLS implementations reused nonces.

## 7. Authenticated Encryption

Modern stream ciphers are used in AEAD constructions:

- **ChaCha20-Poly1305** (RFC 8439): ChaCha20 encryption + Poly1305 authentication — the standard for WireGuard, TLS 1.3, Signal, OpenSSH.
- **AES-GCM**: AES-CTR + GHASH — block cipher AEAD equivalent.
- **Salsa20-Poly1305**: older variant, still secure but ChaCha preferred.

AEAD provides confidentiality (IND-CPA/IND-CCA) + integrity/authenticity in one primitive — never use encryption without authentication (malleability attacks).

## 8. Other Stream Ciphers

- **Grain, Trivium, Mickey**: lightweight stream ciphers for constrained devices (RFID, IoT) — NIST LWC competition finalists.
- **ZUC**: Chinese national standard for 4G/5G mobile encryption.
- **Snow, Rabbit**: eSTREAM competition ciphers — academic interest.
- **SoSEMANUK**: SNOW 2.0 variant — used in some French government systems.

## 9. Summary

Stream ciphers encrypt via XOR with pseudorandom keystream. RC4 demonstrated that longevity doesn't imply security — statistical biases accumulated into practical attacks. ChaCha20/Salsa20 are the modern standards — ARX design, constant-time, fast on all platforms. Nonce uniqueness is critical — reuse is catastrophic. Modern usage is through AEAD modes (ChaCha20-Poly1305, AES-GCM) providing both confidentiality and integrity.

## 10. The Keystream Generator Model

### 10.1 Formal Security Definition

A stream cipher is a pair of algorithms: KG (keystream generator) taking key k and nonce N, producing a bitstream z = KG(k, N); and the encryption is simply c = m ⊕ z. The relevant security notion is **keystream indistinguishability**: no PPT adversary, given oracle access to either KG(k, ·) outputs or truly random strings, can distinguish which it received.

This is a PRF-like property: the keystream must be indistinguishable from uniform random *to an adversary that sees long stretches of output*. The critical difference from block ciphers is that the adversary sees the keystream directly in known-plaintext scenarios — stream cipher security must hold even when large portions of the keystream are known (e.g., TLS records with known headers).

The XOR construction itself provides a clean security reduction: if the keystream z is indistinguishable from uniform, then c = m ⊕ z is also indistinguishable from uniform regardless of m's distribution — this is the **one-time pad argument generalized to pseudorandom keystreams**. Formally: for any message distribution M (even one the adversary chooses adaptively), M ⊕ U ≈_c U where U is uniform, because for every fixed m, m ⊕ U is uniform; and indistinguishability is preserved under XOR with any efficiently sampleable distribution. This is why stream ciphers are said to achieve "confidentiality for free" once keystream security holds — there is no padding, no block alignment, no error propagation.

### 10.2 Synchronous vs. Asynchronous, Analyzed

The synchronous/asynchronous distinction determines error behavior:

- **Synchronous ciphers** (ChaCha20, AES-CTR): keystream position depends only on (key, nonce, counter). If a bit is lost in transit, all subsequent decryption is garbage — the receiver cannot resynchronize without protocol-level framing. This is acceptable on reliable transports (TCP) but requires care on lossy channels.
- **Asynchronous ciphers** (RC4 in some modes, cipher feedback constructions): keystream depends on ciphertext history, so decryption self-corrects after a bounded number of corrupted bits (typically one block). The cost: error propagation within the affected block, and more complex analysis.

Modern deployments overwhelmingly use synchronous ciphers because reliable transports are universal and self-synchronization adds attack surface (an attacker who can inject or delete bits can exploit resynchronization behavior).

## 11. RC4 Internals and Failure Analysis

### 11.1 The KSA/PRGA Structure

RC4 maintains a 256-byte state array S, a permutation of {0,…,255}, plus two indices i and j.

**Key Scheduling Algorithm (KSA)**: initialize S[i] = i; then for i = 0..255: j = (j + S[i] + key[i mod keylen]) mod 256; swap S[i], S[j]. This scrambles the state based on the key.

**Pseudo-Random Generation Algorithm (PRGA)**: for each output byte: i = (i+1) mod 256; j = (j + S[i]) mod 256; swap S[i], S[j]; output S[(S[i] + S[j]) mod 256].

### 11.2 Why RC4 Failed

The design has a subtle statistical weakness: the output byte is biased toward certain values, and early keystream bytes are strongly biased. The Fluhrer–Mantin–Shamir attack (2001) exploited the KSA's key-dependent initialization: for WEP's 24-bit IV prepended to the key, the first keystream bytes leak key information with probability ~5% per byte — collecting ~40,000 packets recovers the key in minutes. This broke WEP practically overnight.

Subsequent work found:

- **Broadcast attacks**: ciphertexts encrypted under many keys with related IVs allow statistical key recovery (used against TLS RC4 with ~2^30 ciphertexts — impractical for most attackers but demonstrated).
- **Single-byte biases**: Mantin–Shamir showed the second output byte is biased toward 0 with probability 2/256 instead of 1/256 — enough to recover plaintext bytes over ~2^30 encryptions in some protocols.
- **Invariance weaknesses**: certain key classes produce related states, enabling state recovery with ~2^241 work (impractical) — but the accumulated practical attacks were sufficient.

The lesson generalizes: RC4's state space (256! ≈ 2^1684) is enormous, yet the *output function* leaks information about the state faster than brute force. Security depends not on state size but on the statistical quality of the output mapping — a lesson applied directly in ChaCha's design (ARX operations chosen for provable diffusion).

## 12. ChaCha20 and Salsa20 Internals

### 12.1 The Quarter Round

ChaCha's core is the **quarter-round** operation on four 32-bit words (a, b, c, d):

```
a += b; d ^= a; d <<<= 16
c += d; b ^= c; b <<<= 12
a += b; d ^= a; d <<<= 8
c += d; b ^= c; b <<<= 7
```

This is ARX — addition mod 2^32 (nonlinear over GF(2) due to carries), rotation, XOR. The rotations are carefully chosen (16, 12, 8, 7 for ChaCha; 7, 9, 13, 18 for Salsa20) to maximize diffusion: after the quarter-round, every output word depends on every input word.

### 12.2 State and Rounds

ChaCha20 operates on a 16-word (512-bit) state:

```
[constants(4) | key(8) | counter(1) | nonce(3)]
```

Constants are "expand 32-byte k" (0x61707865, 0x3320646e, 0x79622d32, 0x6b206574). The state is organized as a 4×4 matrix; each "double round" applies quarter-rounds to columns then diagonals (the ChaCha round structure). 20 rounds = 10 double rounds.

**Block function output**: after 20 rounds, add the original state (feed-forward) and serialize — each 64-byte block of keystream requires one full ChaCha20 permutation. The counter increments per block.

### 12.3 Why ARX Works

- **Addition provides nonlinearity**: carries in modular addition create complex bit dependencies — no S-box needed.
- **Rotation provides diffusion**: bits move across word boundaries quickly.
- **XOR provides linear mixing**: cheap, constant-time.
- **Constant-time by design**: no table lookups, no data-dependent branches — side-channel resistant without special implementation effort. This is a major advantage over AES software implementations that need bitslicing or AES-NI.

Security analysis: reduced-round ChaCha (8 rounds) has been attacked with complexity ~2^252 (impractical); the full 20-round version has no known attacks better than brute force. The designers chose 20 rounds for a large safety margin — Salsa20's original 20 rounds were later reduced to 12/8 for performance in some variants, but ChaCha20 standardizes on 20.

### 12.4 ChaCha20-Poly1305 AEAD

RFC 8439 specifies the AEAD construction: ChaCha20 encrypts, Poly1305 authenticates. The Poly1305 key is derived from the first 32 bytes of the ChaCha20 keystream block 0 (with counter 0); encryption uses counter 1 onward. AAD is fed into Poly1305 with padding. This is the construction used in TLS 1.3, WireGuard, Signal, and OpenSSH.

## 13. LFSR-Based Ciphers and Cryptanalysis

### 13.1 LFSR Mathematics

A linear feedback shift register of length L maintains L bits; each clock shifts left and feeds back the XOR of taps specified by a polynomial. The output sequence satisfies a linear recurrence — its **linear complexity** is at most L. The Berlekamp–Massey algorithm finds the shortest LFSR generating a given sequence in O(L²) time from 2L output bits.

This is devastating: any cipher whose keystream is generated by a single LFSR (or a linear combination of LFSRs) is broken by observing ~2L keystream bits and running Berlekamp–Massey. A5/1 (GSM) used three LFSRs with a clocking mechanism; it was broken by Babbage and Golic (1997) and improved attacks recover the key in real time — which is why GSM encryption is considered broken.

### 13.2 Nonlinear Combinations

To resist Berlekamp–Massey, designers combined LFSRs with nonlinear filtering functions or nonlinear combining functions. The alternating step generator, shrinking generator, and self-shrinking generator all attempted this. Cryptanalysis continued: correlation attacks exploit statistical correlations between LFSR outputs and the combined output (Meier–Staffelbach 1988); algebraic attacks (Courtois) solve the system of equations relating keystream to initial state. No combination of LFSRs has survived serious cryptanalysis — which is why no modern cipher uses LFSRs as the primary primitive.

### 13.3 Why LFSRs Persist

Despite their cryptographic weakness, LFSRs remain useful:

- **Scramblers** in communications hardware — whitening noise, not security.
- **Lightweight cipher components** — some NIST LWC candidates use LFSR-like structures combined with nonlinear elements.
- **Error-correcting codes** — LFSRs generate maximal-length sequences used in CDMA and scramblers.

## 14. Nonce Misuse: A Taxonomy of Failures

Nonce reuse in stream ciphers is not a single failure mode but a family:

| Scenario | Consequence | Example |
|---|---|---|
| Same (key, nonce), two messages | XOR of plaintexts recovered | Two-time pad; crib-dragging |
| Counter wraps to reused value | Same as above after wrap | Embedded systems with poor counter management |
| Random nonce collision | Same as above after ~2^(nonce_bits/2) messages | 96-bit nonce: ~2^48 messages |
| Key + nonce derived from weak PRNG | Predictable keystream | Debian OpenSSL bug (2008), embedded device RNG failures |
| Nonce reset on reboot without key change | Deterministic reuse | IoT devices, session resumption bugs |

The cryptographic fix is protocol-level: derive nonces deterministically from a master key and message counter, or use random nonces with collision detection (monitor for repeats and alert). Some AEAD modes (AES-SIV, AES-GCM-SIV) are **nonce-misuse resistant** — they remain secure even if nonces repeat, at the cost of slightly reduced performance and the requirement that the nonce still be unique per key for the SIV construction to provide full security.

## 15. Stream Ciphers in the AEAD Landscape

| Construction | Cipher | MAC | Usage |
|---|---|---|---|
| ChaCha20-Poly1305 | ChaCha20 | Poly1305 | TLS 1.3, WireGuard, Signal, OpenSSH |
| AES-GCM | AES-CTR | GHASH | TLS, IPsec, disk encryption |
| AES-CCM | AES-CTR | CBC-MAC | 802.15.4, some IoT |
| ChaCha20-Poly1305 (IETF) | ChaCha20 | Poly1305 | RFC 8439 — standard nonce sizes |

The shift from block-cipher-based AEAD (AES-GCM) to stream-cipher-based AEAD (ChaCha20-Poly1305) was driven by software performance: ChaCha20 is faster than AES without AES-NI and is naturally constant-time. On devices with AES-NI, AES-GCM is faster; on everything else, ChaCha20-Poly1305 wins. TLS 1.3 supports both and lets the client choose based on its hardware.

## 16. Exercises

1. Prove the one-time pad argument for pseudorandom keystreams: if z is indistinguishable from uniform, then for any message m (even adversarially chosen), m ⊕ z is indistinguishable from uniform.
2. Implement ChaCha20's quarter-round in pseudocode and verify that after one double round, every output word depends on every input word (draw the dependency graph).
3. Explain why the Berlekamp–Massey algorithm breaks any stream cipher whose keystream has linear complexity L with only 2L known bits. What is the minimum LFSR length that would resist BM for 2^80 security?
4. RC4's second keystream byte is biased toward 0 with probability 2/256. If an attacker observes N ciphertexts encrypted under different keys with the same IV, how many observations are needed to distinguish RC4 keystream from random with advantage 0.5? (Use the bias to compute the distinguishing advantage per observation.)
5. Design a nonce management scheme for a device that reboots unpredictably: the device has a master key, a hardware RNG, and a monotonic counter that resets on reboot. How do you guarantee nonce uniqueness across reboots? Consider both random and deterministic approaches and their failure modes.
6. Compare ChaCha20 and AES-CTR for a software implementation on a device without AES-NI: estimate the cycles per byte for each and explain why ChaCha20's ARX design is faster on such hardware.
7. Show that XORing two ciphertexts encrypted under the same (key, nonce) reveals the XOR of the plaintexts. Then explain why this is information-theoretically insecure (not just computationally).

## 17. Further Reading

- Bernstein, "ChaCha, a variant of Salsa20" (2008) — the ChaCha20 specification.
- RFC 8439 — ChaCha20-Poly1305 AEAD.
- Menezes, van Oorschot & Vanstone, *Handbook of Applied Cryptography*, Chapter 6 — stream cipher theory.
- Fluhrer, Mantin & Shamir, "Weaknesses in the Key Scheduling Algorithm of RC4" (2001).
- Babbage & Golic, "Cryptanalysis of LFSR-based stream ciphers" — GSM A5/1 attacks.
- Courtois & Meier, "Algebraic Attacks on Stream Ciphers" — algebraic cryptanalysis of LFSR-based designs.

## 18. Additional Depth: Keystream Generators Beyond ChaCha

### 18.1 The eSTREAM and NIST LWC Competitions

The eSTREAM project (2004–2008) evaluated software- and hardware-oriented stream ciphers; the NIST Lightweight Cryptography competition (2018–2022) evaluated candidates for constrained devices. Both competitions produced ciphers that illustrate the design space:

- **Salsa20/ChaCha20**: ARX-based, optimized for 32-bit software — won eSTREAM software profile.
- **Grain-128a**: NFSR + LFSR combination — hardware-oriented, won NIST LWC for certain profiles.
- **Trivium**: 288-bit state, 1152 initialization rounds — hardware-optimized, extremely simple (few gates).
- **Sosemanuk**: SNOW 2.0 variant — software-oriented, 256-bit state.

These ciphers demonstrate that stream cipher design involves trade-offs between software speed (ARX), hardware efficiency (small state, simple gates), and cryptanalytic margin (round count). The NIST LWC winner Ascon (sponge-based AEAD) represents a shift toward authenticated-encryption-first design rather than pure keystream generation.

### 18.2 Self-Synchronizing Stream Ciphers

A self-synchronizing stream cipher derives each keystream bit from the key and the previous ciphertext bits — the keystream "catches up" automatically after errors. The classic design is CFB mode (cipher feedback) applied to a block cipher, but dedicated stream ciphers like RC4 in certain modes and the self-shrinking generator also exhibit partial self-synchronization.

The security analysis is harder: the ciphertext history becomes part of the keystream state, so the adversary's view includes information about previous plaintext (through the ciphertext feedback). This creates **error propagation** — a single corrupted bit affects decryption for the next block — but also **synchronization recovery** — after the corrupted block, decryption resynchronizes. For protocols that cannot tolerate error propagation (e.g., real-time audio), self-synchronization is a feature; for protocols that can retransmit (TCP-based), it's a liability because the attacker can exploit the feedback mechanism.

### 18.3 Theoretical Limits of Stream Ciphers

Information-theoretic security (Shannon's perfect secrecy) requires the keystream to be truly random, truly secret, and as long as the message — the one-time pad. Any pseudorandom keystream provides only computational security: an adversary with unbounded time can eventually distinguish the keystream from random. This is not a practical limitation (the distinguishing advantage is negligible for all polynomial-time adversaries) but a theoretical boundary: stream ciphers are inherently computationally secure, not information-theoretically secure.

The practical implication: stream cipher security depends entirely on the keystream generator's resistance to cryptanalysis. There is no "padding oracle" or "malleability" in the raw cipher — those are protocol-level concerns handled by AEAD modes. The cipher itself provides only confidentiality; integrity must come from an external MAC or AEAD construction.
