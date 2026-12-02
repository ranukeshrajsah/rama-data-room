---
id: cr-015
title: "Cryptanalysis, Side Channels, and Protocol Security"
domain: cryptography
subdomain: cryptanalysis
abstract: "The attacker's perspective on cryptography: classical cryptanalysis techniques (differential, linear, algebraic), side-channel attacks (timing, power, electromagnetic), implementation attacks, protocol-level attacks (replay, MITM, downgrade), and the discipline of cryptographic protocol design and verification."
keywords: [cryptanalysis, side channel, timing attack, power analysis, protocol attack, differential cryptanalysis, implementation security]
agent: agent_security_graphics
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: ["Biham & Shamir differential cryptanalysis", "Kocher timing attacks 1996", "Mangard et al. power analysis", "Bellare & Rogaway protocol security", "Katz & Lindell"]
evidence_class: experimentally_demonstrated
related: [cr-001, cr-002, cr-016]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/35_CRYPTOGRAPHY/15_cryptanalysis_side_channels_protocols.md
document_type: document
last_reviewed: 2026-11-25
---

# Cryptanalysis, Side Channels, and Protocol Security

Cryptography fails not only through mathematical breaks but through implementation flaws, side channels, and protocol design errors. This treatise covers the attack surface beyond pure algorithm analysis.

## 1. Classical Cryptanalysis

### 1.1 Differential cryptanalysis

Biham & Shamir (1990): analyze how input differences propagate to output differences — craft plaintext pairs with specific differences to recover key bits. Broke DES reduced-round variants; informed AES design (AES has strong differential resistance).

### 1.2 Linear cryptanalysis

Matsui (1993): find linear approximations of cipher — biased linear relations between plaintext, ciphertext, key. Recover key bits from many plaintext/ciphertext pairs. Complementary to differential; also informed AES design.

### 1.3 Algebraic attacks

Express cipher as polynomial equations — solve with Gröbner bases or SAT solvers. Effective against reduced-round ciphers; full AES-128 remains secure against practical algebraic attacks.

### 1.4 Related-key attacks

Some ciphers weaken when same plaintext encrypted under related keys — AES has related-key attacks on 4-round reduced version; full AES-256 has related-key attacks requiring 2^99.5 complexity (impractical but noteworthy).

### 1.5 Slide attacks

Self-similar round structure enables key recovery — design must avoid periodic round functions.

## 2. Side-Channel Attacks

Exploit physical implementation leaks, not mathematical weaknesses:

### 2.1 Timing attacks

Kocher (1996): cryptographic operations take variable time depending on secret data — measure response times to recover keys.

- **Examples**: RSA modular exponentiation timing, ECDSA nonce generation timing, string comparison early-exit.
- **Mitigation**: constant-time implementations — no secret-dependent branches or memory access.

### 2.2 Power analysis

Measure power consumption during crypto operations:

- **SPA** (Simple Power Analysis): direct observation — Hamming weight of intermediate values.
- **DPA** (Differential Power Analysis): statistical analysis of many traces — recover keys from noisy measurements.
- **Countermeasures**: masking (randomize intermediate values), hiding (add noise, random delays), shuffling.

### 2.3 Electromagnetic analysis

EM emanations from crypto operations — similar to power analysis but non-contact.

### 2.4 Cache attacks

Cache timing reveals memory access patterns:

- **Flush+Reload**: evict shared cache lines, measure reload time — detect other process's memory access.
- **Prime+Probe**: fill cache, measure eviction — detect cache usage.
- **Examples**: AES cache attacks, RSA key recovery, browser side channels (Spectre).

### 2.5 Fault injection

Induce errors via voltage/clock glitching, laser, EM pulses — corrupt crypto computations to leak keys or bypass checks.

## 3. Implementation Attacks

Beyond side channels:

- **Buffer overflows**: memory corruption — code execution (treatise 34/12).
- **Use-after-free**: dangling pointer exploitation.
- **Integer overflows**: bypass bounds checks.
- **Format strings**: info leak, write primitive.
- **Memory safety**: Rust/Go/modern C++ eliminate most — Microsoft's ~70% CVE reduction data.

## 4. Protocol-Level Attacks

Cryptographic protocols compose primitives — composition errors are common:

- **Replay attacks**: resubmit captured messages — prevent with nonces, timestamps, sequence numbers.
- **Man-in-the-middle**: intercept/modify communication — prevent with authentication (signatures, DH).
- **Downgrade attacks**: force weaker algorithms — prevent with algorithm pinning, minimum version enforcement.
- **Oracle attacks**: padding oracle (Bleichenbacher), timing oracles — leak information through error messages/timing.
- **Key compromise impersonation**: compromise of long-term key → impersonate — forward secrecy mitigates.

## 5. Protocol Design Principles

- **Formal verification**: prove protocol security — Tamarin, ProVerif, CryptoVerif tools (treatise 36).
- **Defense in depth**: multiple layers — don't rely on single primitive.
- **Fail-safe defaults**: reject malformed input, unknown algorithms.
- **Minimal assumptions**: fewer assumptions = fewer failure modes.
- **Standardize**: use vetted protocols (TLS 1.3, Signal) — don't roll your own.

## 6. Real-World Examples

- **Heartbleed** (2014): OpenSSL buffer over-read — leaked private keys, passwords — implementation bug, not crypto weakness.
- **ROCA** (2017): Infineon RSA key generation flaw — predictable primes — factorable keys.
- **Dual_EC_DRBG** (2013): NSA-influenced backdoor in random number generator — trust nothing, verify everything.
- **Padding oracle**: Bleichenbacher 1998 — RSA PKCS#1 v1.5 padding oracle — still relevant in some systems.

## 7. Quantum Threat to Cryptanalysis

- **Shor's algorithm**: breaks RSA/ECC/DH — exponential speedup.
- **Grover's algorithm**: quadratic speedup for symmetric — AES-256 still secure (~128-bit effective).
- **Harvest now, decrypt later**: record encrypted traffic today — decrypt when quantum arrives — motivates PQC migration (treatise 35/11).

## 8. Summary

Cryptanalysis attacks mathematical weaknesses (differential, linear, algebraic); side-channel attacks exploit physical leaks (timing, power, EM, cache); implementation attacks exploit software bugs; protocol attacks exploit composition errors. Defense requires constant-time implementations, memory safety, formal verification, and protocol design discipline. The boundary between "secure algorithm" and "secure system" is where most real-world failures occur.

## 9. Differential Cryptanalysis: Mechanics

The attacker's tool is the *difference distribution table* (DDT): for an S-box S, DDT[a][b] = #{x : S(x) ⊕ S(x⊕a) = b}. A high-probability entry means an input difference a propagates to output difference b with probability ≫ 2^{-n}.

**How the attack works on a Feistel cipher.** Choose plaintext pairs (P, P⊕ΔP) with a fixed input difference. After r rounds, guess key bits of the last round, partially decrypt one round, and check whether the predicted output difference matches the high-probability characteristic. Correct key guesses produce the expected difference more often; statistics over ~2^{30}–2^{40} pairs recover the last-round key, then peel rounds iteratively. Biham–Shamir broke 15-round DES this way; full 16-round DES fell to improved variants (2^47 work).

**AES's defense.** The AES S-box was chosen (via inversion in GF(2⁸) plus affine transform) so its DDT maximum is 4 — the lowest possible for a bijective 8-bit S-box. Combined with MixColumns diffusion, the best differential characteristic over 4 rounds has probability ~2^{-150}, making differential attacks on full AES-128 computationally meaningless. Linear cryptanalysis similarly guided the S-box choice (LAT maximum bias ~2^{-4}).

## 10. Linear Cryptanalysis: Mechanics

Find linear approximations α·P ⊕ β·C = γ·K holding with bias ε ≠ 0 over random plaintexts. Each approximation leaks a linear equation in key bits; ~1/ε² known plaintexts suffice to recover them via maximum likelihood. Matsui's attack on DES needed ~2^43 known plaintexts. The bias accumulates across rounds only if approximations chain — again, AES's design minimizes LAT entries.

**Algebraic degree** is the unifying lens: both attacks exploit low-degree structure; AES's S-box has algebraic degree 7 (maximal for 8-bit), and its branch number (5 for MixColumns) maximizes diffusion — these design criteria are now standard checklist items for new ciphers.

## 11. Side-Channel Attacks: Engineering Detail

### 11.1 Timing attacks

Kocher's original RSA attack measured modular-exponentiation time: square-and-multiply does a multiply per bit but a *square-multiply* per 1-bit — key bits directly readable from timing if the multiplier isn't constant-time. Modern variants:

- **Lucky13** (2013): TLS CBC padding-oracle-via-timing — MAC verification time leaked padding validity byte-by-byte; worked against ~every TLS stack for years.
- **Minerva** (2019): ECDSA signing time correlated with nonce bit-length — leaked ~256 bits of nonce over ~thousands of signatures, enough to recover keys.
- **TPM-Fail** (2020): Intel/STM TPMs' RSA/ECDSA implementations had data-dependent table lookups — remote timing recovered 256-bit keys in ~4-20 hours of queries.
- **Web timing:** `Array.prototype.indexOf`/string-compare early-exit leaks secret prefixes — the reason modern code uses constant-time `crypto.timingSafeEqual`.

**Constant-time discipline:** every secret-dependent operation must take identical time — fixed-iteration loops, branchless arithmetic, precomputed tables accessed uniformly (or masked). Libraries like NaCl/libsodium, AWS-LC, and BoringSSL are audited for this; JIT'd languages (Java, JS) make it harder — crypto should live in native constant-time code.

### 11.2 Power analysis

The power trace of a CMOS device correlates with Hamming weight/distance of processed data. DPA: collect N traces of the same operation on varying known inputs; for each key-byte guess, compute the predicted intermediate value's leakage model (Hamming weight) and correlate across traces — the correct guess peaks. AES-128 falls to DPA in ~10⁴–10⁶ traces on unprotected software; hardware tokens fall faster.

**Countermeasures:** masking (split each sensitive value into random shares processed independently — security to probing order d requires d+1 shares), shuffling (randomize operation order), hiding (noise, clock randomization, dual-rail logic), and ultimately secure elements with DPA-resistant design.

### 11.3 Cache and transient-execution attacks

- **Flush+Reload/Prime+Probe:** detect cache-line evictions to infer another process's memory accesses — broke AES T-tables, RSA sliding-window exponentiation, and browser JIT secrets.
- **Spectre/Meltdown (2018):** speculative execution leaks data across isolation boundaries — the microarchitectural side channel that bypassed process and VM isolation entirely. Mitigations (site isolation, retpolines, TSX disabling) cost measurable performance; the class remains an active research area with variants (Spectre-BHB, Inception).
- **Rowhammer:** DRAM disturbance errors flip bits in adjacent rows — used to escalate to privilege escalation and to fault-inject crypto.

### 11.4 Fault injection

Voltage glitching, clock manipulation, laser fault injection, EM pulses: induce single-event upsets precisely. Crypto-specific attacks: fault during RSA-CRT recombination leaks the private key from one bad signature (Bellcore attack, 1996); fault during ECDSA nonce generation leaks bits; Laser fault on secure elements has broken commercial HSMs. Defenses: redundancy checks, fault detectors, algorithmic countermeasures (e.g., verifying signatures before release).

## 12. Protocol-Level Attacks: Case Studies

- **BEAST (2011):** TLS 1.0 CBC mode — IV predictability enabled chosen-plaintext recovery of cookies; fix: TLS 1.1+ explicit IVs.
- **CRIME/BREACH (2012–2013):** TLS compression + reflected secrets — length side channel recovered session cookies; fix: disable compression.
- **POODLE (2014):** SSL 3.0 CBC padding oracle — protocol downgrade forced SSLv3; fix: remove SSL entirely.
- **Heartbleed (2014):** OpenSSL heartbeat buffer over-read — 64KB memory disclosure including private keys; a *missing bounds check*, not a crypto flaw — the canonical "implementation ≠ algorithm" lesson.
- **DROWN (2016):** SSLv2 cross-protocol attack — servers supporting SSLv2 leaked RSA keys usable against TLS; fix: disable obsolete protocols.
- **ROBOT (2017):** Bleichenbacher-style oracle revived via TLS implementations with exploitable padding/error behavior.
- **Curveball (2020)::** Windows CryptoAPI accepted forged ECC certificates via explicit curve parameters — certificate-validation logic flaw, not curve weakness.

**Pattern:** nearly every major protocol break exploited *implementation or negotiation* weaknesses, not primitive mathematics. TLS 1.3's redesign (encrypted handshake, removed compression/renegotiation, mandatory forward secrecy) systematically eliminated entire attack classes — the strongest argument for "use the standard, don't roll your own."

## 13. Formal Protocol Security

Bellare & Rogaway's cryptographic game-playing framework (1993+) recast protocol security as games with oracles (LR oracle for indistinguishability, decryption oracles for CCA). Modern tools:

- **Tamarin / ProVerif:** automated verification of protocol security properties (secrecy, authentication) — used to verify TLS 1.3 handshake, Signal, 5G-AKA, WireGuard.
- **CryptoVerif:** computational soundness — proves computational-security protocols from primitive assumptions.
- **ScaffCR, Tamarin's diff-mode:** regression checking — protocol changes verified incrementally.

The verification workflow: model protocol in a formal language, state security lemmas ("session key secret," "responder authenticates initiator"), let the tool search for attacks. Discoveries include real flaws in deployed drafts (e.g., 5G-AKA traceability issues found by Tamarin analyses).

## 14a. The Full Attack Taxonomy

Classical cryptanalysis techniques, organized by what they exploit:

| Technique | Exploits | Representative result |
|---|---|---|
| Differential | S-box DDT biases | DES 15-round break |
| Linear | LAT approximations | DES 2^43 known plaintexts |
| Integral/square | structural set properties | AES reduced-round best attacks |
| Impossible differential | contradictions in propagation | AES up to ~7 rounds |
| Boomerang | combined differential trails | Midori, several ciphers |
| Slide | self-similar round keys | GOST, DESX variants |
| Related-key | key-schedule weakness | AES-256 2^99.5 related-key |
| Algebraic | low-degree polynomial structure | reduced-round AES |
| Meet-in-the-middle | time-memory trade-off | 2DES → 2^56-ish effective |
| Biclique | MITM refinement | full AES-128 ~2^126 (theoretical) |

**Integral (square) attacks** exploit the fact that a set of 256 plaintexts with one active byte sums to zero after a few rounds — a structural invariant that key-recovery filters exploit. **Impossible differentials** work backward: a difference that *cannot* propagate still gives key information when decryption of ciphertext pairs fails to produce it. These are the tools that keep "reduced-round" security margins honest — AES's full 10/12/14 rounds remain far beyond reach, but every new cipher faces this battery.

## 14b. Key-Recovery Mechanics: A Concrete Sketch

Differential key recovery on a toy 4-round Feistel: guess the last-round subkey byte-by-byte (256 candidates each). For each candidate, partially decrypt the ciphertext pairs by one round and count how often the resulting difference matches the expected characteristic. Wrong keys produce ~random counts; the right key produces the characteristic's high-probability count. Iterating byte-by-byte keeps the attack polynomial — this divide-and-conquer is why S-box-local differentials are dangerous: they let the attacker recover the key in chunks rather than all at once.

The same principle underlies linear cryptanalysis (count parity matches) and algebraic attacks (solve the polynomial system the cipher induces — feasible only when degree stays low, which is why S-box degree matters).

## 14c. The Quantum Dimension

Cryptanalysis is entering a quantum era in two ways:

- **Shor's algorithm** eliminates the hardness assumptions of RSA/ECC/DH entirely — asymmetric crypto must migrate regardless of implementation quality (treatise 35/11, 35/16).
- **Grover's algorithm** halves effective symmetric key strength — AES-128 → ~64-bit quantum security argues for AES-256/ChaCha20 with 256-bit keys for long-lived data.
- **Quantum cryptanalysis of symmetric primitives** (BHT collision search, Kuperberg for hidden shifts) gives quadratic speedups on some tasks but no exponential breaks for AES/SHA — symmetric crypto survives quantum with margin.
- **Side channels persist:** quantum computers don't fix timing/power/cache leaks — constant-time discipline remains mandatory in the PQC era, and new PQC implementations must meet the same bar.

## 14d. Oracle Attacks: The Bleichenbacher Family

Padding-oracle attacks exploit the gap between "decryption succeeds" and "padding valid":

- **Bleichenbacher 1998 (RSA PKCS#1 v1.5):** submit modified ciphertexts; the server's error message (or timing) reveals whether the decrypted block starts with 0x00 0x02 — i.e., whether m·s mod N lands in a specific interval. Each oracle answer halves an interval containing the plaintext; ~10⁶ queries recover a full RSA block. Variants persisted for decades because the oracle was subtle (TLS alert differences, timing).
- **Vaudenay 2002 (CBC padding oracle):** modify ciphertext blocks; valid padding vs. invalid padding distinguishable → decrypt arbitrary CBC ciphertexts byte-by-byte. The fix is encrypt-then-MAC or AEAD — never MAC-then-encrypt with padding.
- **Lucky13:** the padding check's timing depended on how many MAC bytes matched — a *timing* padding oracle against TLS 1.2 CBC, practical against real networks with ~10⁶ requests.

The meta-lesson: **decryption oracles are dangerous**. Any system that reveals *anything* about decryption success/failure — error messages, timing, response length — becomes an attack surface. TLS 1.3 eliminates the entire class by using AEAD with no padding and uniform error handling.

## 15. Defense Checklist

- **Algorithm:** vetted primitives only (AES-GCM, ChaCha20-Poly1305, Ed25519/X25519, SHA-2/3); avoid custom constructions.
- **Implementation:** constant-time crypto libraries; memory-safe languages for parsers; fuzz protocol parsers.
- **Protocol:** use TLS 1.3/Signal/SSH standards; disable legacy versions; enforce certificate validation strictly.
- **Key management:** HSMs for root keys, rotation policies, forward secrecy everywhere.
- **Side channels:** masking/shuffling on embedded targets; constant-time guarantees audited; power-analysis testing for hardware.
- **Verification:** formal methods for custom protocols; dependency scanning; responsible disclosure pipelines.

## 16. Exercises

1. Compute the DDT entry for the AES S-box at input difference 0x01 — verify the maximum bias is 4.
2. In a Feistel cipher with 16 rounds, explain why attacking the last round first and peeling is more efficient than attacking round 1.
3. Design a constant-time modular exponentiation: write pseudocode with fixed iteration count and branchless square/multiply selection.
4. Lucky13 recovered padding via timing — explain the statistical method (many samples per byte position) and why CBC's MAC-then-encrypt order made it exploitable.
5. Spectre leaks via speculative execution — describe the flush+reload primitive used to measure the transient load, and why process isolation failed to prevent it.
6. A smartcard implements ECDSA with a table lookup indexed by nonce bits. Describe the power-analysis attack that recovers the key and the masking countermeasure.
7. Compare the threat models of a padding oracle vs. a Bleichenbacher oracle vs. a timing oracle — what does each leak and what protocol feature enables it?
8. A cipher designer proposes an S-box with a DDT maximum entry of 32 (vs. AES's 4). Estimate the differential characteristic probability over 4 rounds and argue whether the cipher is viable.
9. In Minerva-style timing attacks, why does signing the *same* message repeatedly help the attacker, and what countermeasure (beyond constant-time code) breaks the correlation?
10. Heartbleed leaked 64KB per request — explain the missing bounds check, why it yielded private keys, and why "just restart OpenSSL" wasn't the fix that mattered.
11. A TLS server uses RSA decryption with PKCS#1 v1.5 padding and returns distinct errors for "bad padding" vs "bad MAC." Sketch the Bleichenbacher attack loop and estimate the number of oracle queries needed (hint: each answer narrows the interval containing the plaintext by a factor related to the padding format).
12. Why did TLS 1.3's removal of CBC mode, compression, and renegotiation constitute a security improvement beyond mere simplification? Enumerate the attack classes eliminated — padding oracles, compression side channels, protocol confusion — and the design principle (uniform failure behavior, AEAD-only) that prevents recurrence.

## 17. Further Reading

- Biham & Shamir, *Differential Cryptanalysis of the Data Encryption Standard* (1993); Matsui, *Linear cryptanalysis method for DES* (1993).
- Kocher, *Timing attacks on implementations of Diffie-Hellman, RSA, DSS, and other systems* (CRYPTO 1996).
- Mangard, Oswald, Popp, *Power Analysis Attacks* — the side-channel bible.
- Bernstein, *Cache-timing attacks on AES*; Osvik et al., *Cache attacks and countermeasures*.
- Kocher et al., *Spectre attacks: exploiting speculative execution* (2019); Van Bulck et al., *Foreshadow* (SGX).
- Bellare & Rogaway, *Cryptographic theory and practice*; Katz & Lindell, *Introduction to Modern Cryptography* — protocol security chapters.
- Aumasson, *Serious Cryptography* — accessible survey of both cryptanalysis and implementation security.
