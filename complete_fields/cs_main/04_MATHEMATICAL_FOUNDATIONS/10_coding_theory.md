---
id: mf-coding-theory
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Coding Theory: Error Correction and Detection"
domain: mathematical_foundations
subdomain: coding_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Coding theory essentials: error-correcting codes, Hamming codes, Reed-Solomon codes, linear codes, cyclic codes, and applications in communication and storage."
keywords: [coding theory, error correction, Hamming codes, Reed-Solomon, linear codes, cyclic codes, communication]
sources: [MacWilliams & Sloane "The Theory of Error-Correcting Codes", Cover & Thomas "Elements of Information Theory", Roth "Introduction to Coding Theory"]
related: [mf-information-theory, mf-abstract-algebra, mf-linear-algebra]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/10_coding_theory.md
document_type: document
last_reviewed: 2026-11-24
---

# Coding Theory: Error Correction and Detection

## 1. Error-correcting codes

An **error-correcting code** adds redundancy to detect/correct transmission errors. Code maps message $m$ to codeword $c = E(m)$; decoder $D(c')$ recovers $m$ if $c'$ is close to $c$.

### Parameters

- **Length** $n$: codeword length
- **Dimension** $k$: message length
- **Rate** $R = k/n$: efficiency (higher = less redundancy)
- **Minimum distance** $d$: minimum Hamming distance between codewords — determines error correction capability

### Error correction capability

- **Detect** $s$ errors: $d \geq s + 1$
- **Correct** $t$ errors: $d \geq 2t + 1$

## 2. Hamming codes

### Hamming(7,4)

- 4 data bits + 3 parity bits = 7-bit codeword
- Minimum distance $d = 3$: detects 2 errors, corrects 1

### Construction

Parity bits at positions 1, 2, 4 (powers of 2). Each parity bit covers positions where corresponding binary digit is 1:
- $p_1$ covers 1, 3, 5, 7
- $p_2$ covers 2, 3, 6, 7
- $p_4$ covers 4, 5, 6, 7

**Syndrome**: computed parities identify error position (binary representation).

### Hamming bound

Perfect codes achieve sphere-packing bound: $\sum_{i=0}^t \binom{n}{i} = 2^{n-k}$. Hamming codes are perfect.

## 3. Linear codes

A **linear code** $C \subseteq \mathbb{F}_q^n$ is a subspace: closed under addition and scalar multiplication.

### Generator matrix

$G$ is $k \times n$ matrix whose rows form basis of $C$. Encoding: $c = mG$.

### Parity-check matrix

$H$ is $(n-k) \times n$ matrix such that $C = \{c : Hc^T = 0\}$. Decoding: compute syndrome $s = Hc'^T$; nonzero $s$ indicates error.

### Properties

- Minimum distance = minimum weight of nonzero codeword
- Syndrome decoding: find lowest-weight error with given syndrome

## 4. Cyclic codes

A **cyclic code** is a linear code where every cyclic shift of a codeword is a codeword.

### Polynomial representation

Codewords ↔ polynomials over $\mathbb{F}_q$: $c(x) = c_0 + c_1 x + \cdots + c_{n-1} x^{n-1}$.

**Generator polynomial** $g(x)$: $C = \{m(x)g(x) \mod (x^n - 1)\}$.

### BCH codes

Bose-Chaudhuri-Hocquenghem codes: cyclic codes with designed minimum distance. Used in:
- **CD/DVD**: Reed-Solomon + BCH
- **Deep space**: Voyager, Cassini
- **Flash memory**: BCH for error correction

## 5. Reed-Solomon codes

### Construction

Polynomials over $\mathbb{F}_{2^m}$ evaluated at distinct points. Message = polynomial coefficients; codeword = evaluations.

### Properties

- **Maximum distance separable (MDS)**: achieves Singleton bound $d = n - k + 1$
- Corrects $t = (n-k)/2$ errors
- Excellent for burst errors (errors clustered together)

### Applications

- **CDs/DVDs**: Reed-Solomon for data integrity
- **QR codes**: error correction for damaged codes
- **Deep space**: Voyager, Galileo
- **RAID**: erasure coding

## 6. Convolutional codes

Unlike block codes, convolutional codes process streams:

- **State machine**: finite states, input bits → output bits + next state
- **Viterbi algorithm**: maximum likelihood decoding — $O(n \cdot 2^m)$ for $m$ memory elements
- **Turbo codes**: concatenated convolutional codes — near Shannon limit
- **LDPC codes**: sparse parity-check — iterative decoding, near capacity

## 7. Applications

### Communication

- **WiFi**: convolutional codes, LDPC
- **5G**: LDPC for data, polar codes for control
- **Satellite**: Reed-Solomon, convolutional
- **Deep space**: concatenated codes

### Storage

- **Hard drives**: Reed-Solomon for bad sectors
- **SSDs**: BCH, LDPC for flash errors
- **RAID**: erasure codes

### DNA storage

- **Oligo synthesis/sequencing**: error-correcting codes for DNA

## 8. Modern developments

- **Polar codes**: provably capacity-achieving for symmetric channels — used in 5G
- **LDPC**: sparse graphs, iterative decoding — used in WiFi, 5G, storage
- **Quantum error correction**: surface codes, stabilizer codes — for quantum computers

## 9. Summary

Coding theory adds redundancy to combat errors: Hamming codes correct single errors; linear codes generalize via algebra; cyclic codes enable efficient decoding; Reed-Solomon codes achieve optimal distance; convolutional codes handle streams; and modern codes (LDPC, polar) approach Shannon limits. Applications span communication (WiFi, 5G, satellite), storage (hard drives, SSDs, RAID), and emerging DNA/quantum storage.

## 10. Formal definitions and fundamental bounds

### Code parameters, precisely

An $(n, k, d)_q$ **code** is a set of $q^k$ (for linear codes) codewords of length $n$ over $\mathbb{F}_q$ with minimum Hamming distance $d$. The **rate** $R = k/n \in [0,1]$ measures information per transmitted symbol; $1 - R$ is the redundancy fraction. Two fundamental bounds constrain what is achievable:

- **Hamming (sphere-packing) bound**: radius-$t$ Hamming balls around codewords must be disjoint, so
  $$q^k \sum_{i=0}^{t} \binom{n}{i}(q-1)^i \le q^n, \qquad t = \lfloor (d-1)/2 \rfloor.$$
  A code meeting this with equality is **perfect** — every received word lies in exactly one decoding ball. The Hamming and Golay codes are the only known nontrivial perfect codes.
- **Singleton bound**: puncturing (deleting) any $d-1$ coordinates of a codeword must leave the message recoverable, and deleting $d$ coordinates must allow two codewords to collide, so
  $$d \le n - k + 1, \qquad R \le 1 - \frac{d-1}{n}.$$
  Codes achieving equality are **maximum distance separable (MDS)** — Reed–Solomon codes are the flagship example.
- **Gilbert–Varshamov bound** (existence): there exist codes with rate satisfying
  $$R \ge 1 - H_q\!\left(\frac{d-1}{n}\right),$$
  where $H_q$ is the $q$-ary entropy. This guarantees good codes exist even though finding them is hard — the theoretical foundation of random coding arguments in Shannon theory.

### Generator and parity-check matrices

For a binary linear $[n,k]$ code, a generator matrix $G \in \mathbb{F}_2^{k \times n}$ has rows forming a basis of $C$: every codeword is $c = mG$ for $m \in \mathbb{F}_2^k$. A parity-check matrix $H \in \mathbb{F}_2^{(n-k)\times n}$ satisfies $GH^T = 0$ and $C = \ker H = \{c : Hc^T = 0\}$. The minimum distance equals the minimum number of columns of $H$ that are linearly dependent — this is why Hamming codes work: their $H$ has all nonzero binary columns of length 3 exactly once, so any single column (single error) is identified by the syndrome.

### Syndrome decoding

On receiving $r = c + e$, the decoder computes $s = Hr^T = He^T$. For a code correcting $t$ errors, the map $e \mapsto He^T$ is injective on error patterns of weight $\le t$, so $s$ uniquely identifies the error; decoding is table lookup or algebraic inversion. For Hamming(7,4), $H$'s columns are the binary representations of $1,\dots,7$, so $s$ literally *is* the error position.

## 11. Key derivations and constructions

### Hamming(7,4) worked construction

Label positions $1..7$ in binary: $001, 010, 011, 100, 101, 110, 111$. Place parity bits at positions that are powers of two ($1, 2, 4$); data at $3, 5, 6, 7$. Each parity bit is the XOR of all positions whose binary label has a 1 in that bit position:

- $p_1$ (pos 1, label $001$): XOR of positions 1, 3, 5, 7
- $p_2$ (pos 2, label $010$): XOR of positions 2, 3, 6, 7
- $p_4$ (pos 4, label $100$): XOR of positions 4, 5, 6, 7

Message $(d_1 d_2 d_3 d_4) = (1,0,1,1)$ at positions 3,5,6,7 gives codeword bits: position 3 = 1, 5 = 0, 6 = 1, 7 = 1; then $p_1 = 1\oplus0\oplus1 = 0$, $p_2 = 0\oplus1\oplus1 = 0$, $p_4 = 0\oplus1\oplus1 = 0$. Codeword $(0,0,1,0,0,1,1)$. If bit at position 6 flips, recomputing parities yields syndrome bits $(p_1\text{-check}, p_2\text{-check}, p_4\text{-check}) = (1,1,0)$ = binary $110$ = 6 — pointing exactly at the error. This is the entire mechanism: parity-check equations as binary counters.

### Reed–Solomon MDS property

An RS code over $\mathbb{F}_q$ with message polynomial $m(x)$ of degree $< k$ produces codeword $(m(\alpha_1), \ldots, m(\alpha_n))$ at distinct nonzero $\alpha_i$. If two messages $m_1 \ne m_2$ produced codewords agreeing in $\ge k$ positions, then $m_1 - m_2$ is a nonzero polynomial of degree $< k$ with $\ge k$ roots — impossible. Hence any two codewords differ in $> n - k$ positions, giving $d \ge n - k + 1$, which meets the Singleton bound: RS codes are MDS. The same argument shows RS corrects $t = \lfloor (n-k)/2 \rfloor$ errors by polynomial interpolation (Berlekamp–Welch / Euclidean algorithms), and corrects up to $n - k$ *erasures* (known positions) because erasures need only $k$ correct evaluations.

### Cyclic code algebra

Cyclic codes correspond to ideals in $\mathbb{F}_q[x]/(x^n - 1)$: a code is generated by a divisor $g(x)$ of $x^n - 1$, with codewords $c(x) = a(x)g(x) \bmod (x^n - 1)$. Cyclicity makes encoding a shift-register operation and decoding reducible to syndrome computation in the quotient ring — the reason cyclic codes (Hamming, BCH, RS in their narrow-sense form) dominated hardware implementations for decades.

## 12. Worked examples

### Example: erasure vs. error distinction

A code with $d = 5$ corrects $t = 2$ *errors* (unknown positions) but $d - 1 = 4$ *erasures* (known positions). Intuition: an erasure only needs its position excluded from interpolation, while an error must be both located and valued. This is why RAID-6 (which tolerates 2 disk failures) uses an MDS code: two failed disks are erasures to the surviving nodes, and RS-style codes recover them with only $k$ surviving blocks rather than $2k$.

### Example: CRC as a cyclic code

CRC-32 (Ethernet, ZIP, PNG) is a cyclic code with generator polynomial $g(x)$ of degree 32: the message $m(x)$ is multiplied by $x^{32}$, divided by $g(x)$, and the remainder appended. Any burst error of length $\le 32$ bits changes the received remainder in a detectable way — CRC is error *detection* (all burst errors up to the polynomial degree, plus most longer ones), not correction. The check is one polynomial division, which is why it costs almost nothing in hardware.

### Example: convolutional encoding intuition

A rate-$1/2$, memory-$m$ convolutional encoder maps each input bit to 2 output bits via shift registers; the $2^m$ states form a trellis. Viterbi decoding keeps the $2^m$ most likely paths and extends them each step, pruning to the maximum-likelihood path in $O(n \cdot 2^m)$ time. A catastrophic code has a nonzero input that produces all-zero output — undetectable infinite error propagation — so generator polynomials are chosen relatively prime.

## 13. Counterexamples and pitfalls

- **Minimum distance does not tell the whole story for burst errors.** Two codes with identical $d$ can differ wildly on burst-error performance; interleaving (spreading codeword symbols across time/frequency) is the standard fix — used in CD players (interleaved RS across the disc spiral) and OFDM (subcarriers).
- **Perfect codes are rare.** The Hamming bound is rarely tight; most codes have a gap between rate and distance, which is why asymptotic results (GV bound, random coding) matter more than finite perfect codes.
- **More redundancy is not free.** Every parity symbol consumes bandwidth or storage. The engineer's problem is matching code rate to channel quality: too little redundancy → undetectable errors; too much → wasted capacity. This is the fundamental trade-off expressed by channel coding theorem: rates below capacity are achievable, but approaching capacity requires long codes and complex decoding.
- **Decoding complexity is the real constraint.** Maximum-likelihood decoding is $O(q^n)$; clever algebraic structure (Hamming, BCH, RS) makes decoding polynomial but only for restricted distances. Modern capacity-approaching codes (LDPC, polar) achieve near-capacity rates with iterative decoding precisely because they are *designed for decodability*, not just minimum distance.
- **MDS ≠ best for all channels.** RS codes are optimal for Hamming-metric errors but suboptimal for erasures handled differently, fading channels (where rank-metric codes win), and adversarial errors vs. random errors (list-decoding capacity differs).

## 14. Applications in computing (expanded)

- **Optical media.** CDs use CIRC (cross-interleaved RS, 28/24 data + parity) precisely because disc scratches create *burst* errors; DVDs layer RS-PC (product code) for two-dimensional protection. Blu-ray adds BD-C (reed-solomon + LDPC hybrid).
- **RAID and distributed storage.** RAID-5/6 use XOR / Reed-Solomon erasure codes so any $k$ of $n$ fragments reconstruct data — the same MDS mathematics as RS, applied to disk failures rather than bit flips. Modern erasure-coded storage (Hadoop, Ceph) uses locally repairable codes and regenerating codes to reduce repair bandwidth.
- **QR codes.** QR uses Reed-Solomon over $\mathbb{F}_{256}$ with four levels of error correction (L–H, ~7%–30% damage tolerance); the finder patterns plus RS redundancy let phones decode damaged codes.
- **Deep space.** Voyager used concatenated convolutional + RS; modern missions (Mars rovers, New Horizons) add turbo codes and sophisticated interleaving because round-trip light time precludes retransmission — errors must be corrected onboard, autonomously.
- **5G and Wi-Fi.** 5G NR data channels use LDPC (capacity-approaching, supports large blocks and rate flexibility); control channels use polar codes (provably capacity-achieving for symmetric channels, with successive-cancellation list decoding). Wi-Fi 6/7 uses LDPC + high-order modulation; the codes are chosen jointly with the modulation (coded modulation).
- **DNA data storage.** Synthetic DNA stores bits as nucleotide sequences; synthesis/sequencing errors require codes over larger alphabets ($q = 4$), constrained codes (avoiding homopolymers and GC extremes), and concatenated schemes — an active research area where coding theory meets molecular biology.
- **Fountain/LT codes.** Rateless codes generate a potentially infinite stream of coded symbols; any sufficiently large subset suffices for recovery. Used in peer-to-peer content distribution, satellite broadcast, and 3GPP MBMS.
- **Checksums everywhere.** CRCs guard Ethernet frames, storage sectors, compressed archives, and firmware images; cryptographic hashes (SHA-256) serve the same role when adversarial tampering is the threat model rather than random noise.

## 15. Exercises

1. Construct the generator and parity-check matrices for Hamming(7,4) and verify $GH^T = 0$.
2. For a binary code with $d = 7$, compute the maximum numbers of errors correctable and erasures recoverable.
3. Prove that an MDS code satisfies $d = n - k + 1$ using the Singleton-bound argument.
4. For RS over $\mathbb{F}_8$ with $n = 7$, $k = 3$: how many errors can it correct, and how many erasures?
5. Show that a burst error of length $\le r$ in a cyclic code with generator degree $r$ is always detected by CRC.
6. Compute the Hamming bound for a binary code with $n = 15$, $t = 1$: what is the maximum possible $k$? Compare with the actual Hamming(15,11) code.
7. Explain why interleaving improves burst-error performance and describe a concrete interleaving scheme for a CD.

## 16. Further reading

- MacWilliams & Sloane, *The Theory of Error-Correcting Codes* (1977) — encyclopedic classical reference.
- Cover & Thomas, *Elements of Information Theory*, ch. 10–16 — connects coding to capacity.
- Roth, *Introduction to Coding Theory* (2006) — modern, accessible.
- Guruswami, *Essential Coding Theory* (draft, freely available) — emphasizes modern list-decoding and algorithmic views.
- Richardson & Urbanke, *Modern Coding Theory* (2008) — LDPC and capacity-approaching codes.
- Moon, *Error Correction Coding* (2005) — practical hardware-oriented treatment.
