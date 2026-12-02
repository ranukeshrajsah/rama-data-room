---
domain_id: AIIS-14-068
title: Classical Information Theory II — Channels, Capacity, and Rate-Distortion
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [channel capacity, noisy channel, Shannon limit, error correction, mutual information, rate-distortion theory, channel coding theorem, data processing inequality]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/14_INFORMATION_THEORY_INFORMATION_SCIENCE/CH068_CHANNEL_CAPACITY_RATE_DISTORTION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Classical Information Theory II — Channels, Capacity, and Rate-Distortion

## Abstract

This chapter completes the classical Shannon framework: the noisy-channel coding theorem, channel capacity as the supremum of mutual information over input distributions, the data processing inequality, error-correcting codes from Hamming to modern capacity-approaching codes (LDPC, Turbo, polar), and rate-distortion theory — the fundamental limits of lossy compression. The binary symmetric and erasure channels are worked in detail, including the surprising result that feedback does not increase capacity for memoryless channels, and the asymptotic equipartition argument underlying reliable communication at rates arbitrarily close to capacity. Applications to modern systems — Wi-Fi/5G/DSL standards, storage codes, and the theoretical bounds underlying neural compression — are discussed, with explicit attention to where practice meets and departs from the asymptotic ideal. All core results are established theorems.

## Keywords

channel capacity, noisy channel, Shannon limit, error correction, mutual information, rate-distortion, channel coding theorem, LDPC, Hamming codes

## 1. The Noisy Channel Model

Shannon's channel: input $X \in \mathcal{X}$ passes through a channel characterized by transition probabilities $p(y \mid x)$ producing output $Y$; a decoder estimates $\hat{X}$ from $Y$. The channel is **memoryless** if $p(y^n \mid x^n) = \prod_i p(y_i \mid x_i)$ — each symbol affected independently. Real channels have memory (inter-symbol interference, fading) — handled via equalization or coded modulation in practice [ESTABLISHED].

### 1.1 Canonical channels

- **Binary symmetric channel (BSC)**: input/output bits; crossover probability $\epsilon$: $p(y \neq x) = \epsilon$. Capacity $C = 1 - H_b(\epsilon)$ bits/use, where $H_b(p) = -p\log_2 p - (1-p)\log_2(1-p)$ is binary entropy [ESTABLISHED].
- **Binary erasure channel (BEC)**: each bit erased with probability $\epsilon$, else received perfectly. Capacity $C = 1 - \epsilon$ [ESTABLISHED].
- **Additive white Gaussian noise (AWGN)**: $Y = X + N$, $N \sim \mathcal{N}(0, \sigma^2)$; power constraint $E[X^2] \leq P$ gives $C = \frac{1}{2}\log_2(1 + \text{SNR})$ bits/channel use [ESTABLISHED].

## 2. Channel Capacity

### 2.1 Definition

The **capacity** of a discrete memoryless channel:

$$C = \max_{p(x)} I(X; Y) = \max_{p(x)} \left[ H(Y) - H(Y \mid X) \right]$$

bits per channel use — the maximum rate at which information can be transmitted with arbitrarily small error probability [ESTABLISHED]. The maximization is over input distributions; for symmetric channels (BSC, BEC) the uniform input achieves capacity [ESTABLISHED].

Note $H(Y \mid X)$ depends only on the channel, not the input — so maximizing $I$ is equivalent to maximizing output entropy $H(Y)$ subject to the channel's constraints [ESTABLISHED].

### 2.2 Data processing inequality

For the Markov chain $X \to Y \to Z$:

$$I(X; Y) \geq I(X; Z)$$

— processing cannot increase information about the source [ESTABLISHED]. Corollary: any deterministic or randomized function of the channel output carries no more information about the input than the output itself. This is the information-theoretic foundation of the data-processing bottleneck in ML pipelines [ESTABLISHED].

### 2.3 Fano's inequality and converse

Reliable communication requires small decoding error $P_e$. Fano's inequality relates error to conditional entropy:

$$H(X \mid Y) \leq H_b(P_e) + P_e \log(|\mathcal{X}| - 1)$$

This yields the converse: any code with $P_e \to 0$ must have rate $R = \frac{\log M}{n} \leq I(X;Y) + \epsilon$ asymptotically — capacity is a hard upper bound [ESTABLISHED].

## 3. Channel Coding Theorem

**Theorem (Shannon, 1948)**: For a DMC with capacity $C$, for any rate $R < C$ and any $\epsilon > 0$, there exists a block code of sufficiently large length $n$ with $M = 2^{nR}$ messages achieving decoding error $P_e < \epsilon$. For $R > C$, reliable communication is impossible [ESTABLISHED].

### 3.1 Achievability intuition

- **Random coding**: choose $M$ codewords i.i.d. from the capacity-achieving input distribution.
- **Typicality decoding**: received sequence is jointly typical with the sent codeword with high probability.
- The number of "confusable" codewords vanishes as $n \to \infty$ when $R < C$ — the AEP ensures typical sequences are exponentially concentrated.

### 3.2 Practical implications

The theorem is asymptotic and nonconstructive — it does not tell us *how* to build codes. For decades, practical codes fell far short of capacity (the " Shannon gap"). The gap closed with:

- **Turbo codes** (Berrou et al., 1993): parallel concatenated convolutional codes with iterative decoding — first to approach capacity within ~0.7 dB [ESTABLISHED].
- **LDPC codes** (Gallager 1962, rediscovered 1990s): sparse parity-check matrices decoded by belief propagation — capacity-approaching for many channels [ESTABLISHED].
- **Polar codes** (Arıkan, 2009): provably capacity-achieving for symmetric channels via channel polarization; adopted in 5G control channels [ESTABLISHED].
- **Spatially coupled / modern codes**: continue closing gaps for specific channels.

## 4. Error-Correcting Codes: A Taxonomy

### 4.1 Classical block codes

- **Hamming codes**: perfect 1-error-correcting codes; e.g., Hamming(7,4) encodes 4 data bits into 7 with 3 parity bits — detects/corrects any single-bit error [ESTABLISHED].
- **BCH/Reed–Solomon**: algebraic codes; Reed–Solomon corrects burst errors and is used in CDs, DVDs, QR codes, deep-space comms [ESTABLISHED].
- **Perfect codes**: Hamming and Golay codes achieve the sphere-packing bound exactly.

### 4.2 Modern codes

- **LDPC**: parity-check matrix $H$ sparse; belief propagation on factor graph; near-capacity for BSC/AWGN.
- **Turbo**: two convolutional codes + interleaver; iterative MAP decoding.
- **Polar**: recursive channel combining/splitting; successive cancellation decoding.
- ** fountain/LT and Raptor codes**: rateless erasure codes — generate unlimited encoded symbols; decode from any sufficient subset; used in multicast and deep-space [ESTABLISHED].
- **Network coding**: intermediate nodes combine packets — increases multicast capacity (Ahlswede et al.) [ESTABLISHED].

### 4.3 Fundamental bounds

The **sphere-packing bound** and **GV bound** bracket achievable rates for finite block lengths; finite-length information theory (Polyanskiy–Poor–Verdú) provides precise non-asymptotic bounds now used in short-packet regimes (IoT, URLLC) [ESTABLISHED].

## 5. Rate-Distortion Theory

Lossy compression trades fidelity for rate. Given source $X$, reproduction $\hat{X}$, and distortion measure $d(x, \hat{x})$ (e.g., squared error, Hamming), the **rate-distortion function**:

$$R(D) = \min_{p(\hat{x} \| x) : E[d(X,\hat{X})] \leq D} I(X; \hat{X})$$

bits/sample — the minimum rate needed to achieve average distortion $D$ [ESTABLISHED].

### 5.1 Properties

- $R(D)$ is non-increasing, convex in $D$.
- $R(0) = H(X)$ for discrete sources (lossless = zero distortion limit).
- $R(D) = 0$ for $D \geq D_{max}$ (distortion achievable without any rate).
- For Gaussian source with squared error: $R(D) = \frac{1}{2}\log_2(\sigma^2 / D)$ for $D \leq \sigma^2$ [ESTABLISHED].

### 5.2 Operational meaning

Rate-distortion is the lossy analog of source coding: joint typicality over blocks again gives achievability; the optimal test channel $p(\hat{x}|x)$ defines the effective compression scheme [ESTABLISHED]. Practical codecs — JPEG (DCT + quantization), MP3/AAC (psychoacoustic models), H.264/HEVC (motion-compensated prediction) — approximate rate-distortion operating points with perceptually weighted distortion measures [ESTABLISHED].

### 5.3 Modern connection

Neural compression (learned image/video codecs, VAE-based compression) directly optimizes rate-distortion objectives with neural networks — an active area where information theory and deep learning meet [EMERGING]. The information bottleneck (Chapter 67 §6) is the representation-learning analog [EMERGING].

## 6. Feedback, Memory, and Compound Channels

- **Feedback**: for memoryless DMCs, feedback does not increase capacity — but it simplifies coding and enables variable-length schemes [ESTABLISHED].
- **Channels with memory**: intersymbol interference, burst-error channels (Gilbert–Elliott), fading channels — capacity results exist but are channel-specific; equalization and interleaving are standard mitigations [ESTABLISHED].
- **Compound/arbitrarily varying channels**: capacity under uncertainty about channel state — randomized coding and common randomness matter [ESTABLISHED].

## 7. Applications and Engineering

- **Storage**: RAID, erasure codes in distributed storage (Reed–Solomon variants, regenerating codes) — reliability targets of 11+ nines drive code design [ESTABLISHED].
- **Wireless**: Wi-Fi, 4G/5G (LDPC for data, polar for control), satellite (Turbo/Turbo-like codes since Voyager) [ESTABLISHED].
- **Deep space**: concatenated codes, CCSDS standards — Voyager still communicates at ~160 bits/s from interstellar space [ESTABLISHED].
- **DNA data storage**: emerging medium with severe noise; coding theory central [EMERGING].
- **Quantum error correction**: quantum analogs of these ideas — Chapter 70 [EMERGING].

## 8. Limitations and Open Frontiers

- **Finite blocklength**: real systems can't use infinite blocks; finite-length bounds now guide design [ESTABLISHED].
- **Semantic communication**: classical capacity ignores meaning — semantic-aware communication (transmit meaning, not bits) is an emerging research direction relevant to LLM-era systems [EMERGING/HYPOTHESIS].
- **Computational limits**: capacity-achieving codes must also be efficiently encodable/decodable; the gap between information-theoretic and computational limits (cryptographic assumptions) is a deep open area [EMERGING].
- **Non-asymptotic ML**: generalization bounds in learning theory echo rate-distortion trade-offs but are looser in practice [CONTESTED as precise connection].

## 9. Worked Examples: Channels in Numbers

### 9.1 BSC capacity computed

A binary symmetric channel with crossover $\epsilon = 0.11$ (a "noisy" channel flipping 11% of bits) [ESTABLISHED]:

$$C = 1 - H_b(0.11) = 1 - (-0.11\log_2 0.11 - 0.89\log_2 0.89)$$

$H_b(0.11) \approx 0.50$ bits, so $C \approx 0.50$ bits per channel use. Interpretation: you can transmit at half the raw bit rate with arbitrarily low error — send 1 bit of information per 2 channel uses. At $\epsilon = 0.5$, $H_b(0.5) = 1$, so $C = 0$ — the channel is pure noise, carrying zero information regardless of coding. At $\epsilon = 0.01$, $H_b \approx 0.08$, $C \approx 0.92$ — near-perfect. The capacity curve is steep near $\epsilon = 0$ and flat near $\epsilon = 0.5$: small noise increases are cheap, large ones catastrophic [ESTABLISHED].

### 9.2 Hamming(7,4) encode/decode trace

Hamming(7,4) (§4.1): 4 data bits $d_1d_2d_3d_4$ plus 3 parity bits $p_1p_2p_3$ placed so each parity covers a subset: $p_1$ covers positions {1,3,5,7}, $p_2$ covers {2,3,6,7}, $p_3$ covers {4,5,6,7} (positions numbered 1–7) [ESTABLISHED].

For data `1011`: arrange as positions 3,5,6,7 = 1,0,1,1 (data at non-power-of-2 positions); compute parities: position1 = XOR of {3,5,7} = 1⊕0⊕1 = 0; position2 = XOR of {3,6,7} = 1⊕1⊕1 = 1; position4 = XOR of {5,6,7} = 0⊕1⊕1 = 0. Codeword: `0 1 1 0 0 1 1` (positions 1–7).

Suppose bit at position 5 flips in transmission → received `0 1 1 0 1 1 1`. The decoder recomputes each parity over its covered positions and obtains a nonzero *syndrome*; because each position participates in a unique subset of parity checks, the syndrome pattern is a binary address identifying position 5 — the decoder flips it back. Single-error correction is guaranteed; double errors may miscorrect (the syndrome of two flips can coincide with a single-position syndrome), which is why Hamming codes are concatenated with stronger codes in practice (§4.2) [ESTABLISHED].

### 9.3 Rate-distortion for a Gaussian source

A sensor measures temperature with Gaussian noise, variance $\sigma^2 = 4$ °C². With squared-error distortion, the rate-distortion function (§5.1):

$$R(D) = \frac{1}{2}\log_2\frac{\sigma^2}{D} \text{ bits/sample for } D \leq \sigma^2$$

At distortion $D = 1$ °C² (RMS error 1°C): $R = 0.5\log_2(4/1) = 1$ bit/sample — encode each reading in ~1 bit to achieve 1°C RMS error. At $D = 0.25$: $R = 0.5\log_2(16) = 2$ bits/sample. At $D = 4 = \sigma^2$: $R = 0$ — you can achieve error equal to the source variance by *always predicting the mean*, transmitting nothing [ESTABLISHED]. This is the formal basis of sensor compression, quantization design, and why "just send the raw data" is rarely optimal: the information-theoretic minimum for a given fidelity is computable, and modern codecs approach it [ESTABLISHED].

### 9.4 Finite blocklength reality

The channel coding theorem promises capacity $C$ as blocklength $n \to \infty$. Real packets are short — an IoT sensor sends 100-byte packets, $n \approx 800$ bits. Polyanskiy–Poor–Verdú finite-length bounds (§4.3) show the achievable rate is $R^*(n, \epsilon) \approx C - \sqrt{V/n}\, Q^{-1}(\epsilon) + O(\log n / n)$, where $V$ is channel dispersion — for short blocks the backoff from capacity is significant: at $n = 800$, $\epsilon = 10^{-3}$, the penalty can be 10–20% of capacity [ESTABLISHED]. This is why ultra-reliable low-latency communication (URLLC) in 5G required new code designs — the asymptotic promise doesn't fit in short packets [ESTABLISHED].

### 9.5 Channel comparison summary

| Channel | Noise model | Capacity | Achieving input | Key insight |
|---|---|---|---|---|
| BSC($\epsilon$) | bit flips | $1 - H_b(\epsilon)$ | uniform | capacity → 0 at $\epsilon = 0.5$ |
| BEC($\epsilon$) | erasures | $1 - \epsilon$ | uniform | erasures easier than flips |
| AWGN | Gaussian noise | $\frac{1}{2}\log_2(1+\text{SNR})$ | Gaussian | Shannon limit for wireless |
| Z-channel | asymmetric | $H_b(\epsilon/(1+\epsilon))$-ish | biased | asymmetry exploitable |

The unifying theme: capacity is always mutual information maximized over inputs — the channel determines what inputs are informative, and the optimal input distribution adapts to noise structure [ESTABLISHED].

### 9.6 Network coding and erasure codes, concretely

Two advanced ideas repay concrete treatment (§4.2, §6). **Erasure codes** (Reed–Solomon, fountain codes): a file split into $k$ fragments can be reconstructed from any $k$ of $n$ encoded fragments — tolerating $n - k$ losses without retransmission. A storage system with 10 fragments and 4 parities survives any 4 fragment losses; this is how distributed storage achieves "11 nines" durability without replication's 3× overhead — erasure coding achieves the same reliability at ~1.4× overhead [ESTABLISHED]. **Network coding** (Ahlswede et al., §4.2) goes further: intermediate nodes *combine* packets (XOR or linear combinations) rather than merely forwarding them. The classic butterfly network shows the gain: two sources send to two destinations through a shared bottleneck link — naive forwarding achieves 1 bit/time-slot total; network coding achieves 2 bits/time-slot by having the bottleneck transmit $A \oplus B$, from which each destination recovers its missing packet [ESTABLISHED]. This is capacity-achieving for multicast — information theory improving networking practice, not just bounding it [ESTABLISHED].

### 9.7 Data processing inequality in ML pipelines

The DPI (§2.2) — processing cannot increase information about the source — has direct ML consequences [ESTABLISHED]. In a pipeline $X \to Y \to Z$ (raw data → features → predictions), each stage can only lose information about $X$, never gain it: $I(X;Y) \geq I(X;Z)$. This formalizes two practical facts: (a) feature selection cannot create information — it can only preserve or discard what the raw data contained; a "predictive" feature extracted from noise is noise, not signal; (b) compression for transmission (sending features instead of raw data) loses information irreversibly — the receiver cannot reconstruct what was discarded. The DPI is also the information-theoretic basis of the data-processing bottleneck in representation learning (§5.3 of CH067): the information bottleneck objective explicitly trades $I(X;T)$ (compression) against $I(T;Y)$ (prediction) under the constraint that processing cannot create information [ESTABLISHED].

### 9.8 The asymptotic ideal vs engineering reality

The capacity theorems are asymptotic: infinite blocklength, known channel statistics, unlimited compute for encoding/decoding. Every real system violates all three [ESTABLISHED]: blocklengths are finite (§9.4 backoff), channels are estimated not known (fading, interference), and decoders must run in real time on hardware. The gap between theory and practice is bridged by *robust* design: codes with performance guarantees across channel uncertainty (compound channels, §6), adaptive modulation that estimates SNR online, and iterative decoding that trades latency for proximity to capacity [ESTABLISHED]. The remarkable durability of Shannon's framework is that these engineering approximations still orbit the theoretical limits — modern systems operate within fractions of a dB of capacity, a gap that would have seemed miraculous in 1948 [ESTABLISHED].

## 10. Conclusion / Synthesis

Classical information theory is complete in its domain: entropy bounds compression (Chapter 67), capacity bounds reliable communication, mutual information governs all information transfer, and rate-distortion bounds lossy representation. Shannon's 1948 framework has proven astonishingly durable — every modern communication system is built on its theorems, and its limits remain unbeaten after 75 years. The frontier now lies in extending these ideas to semantic content (meaning-aware communication), quantum systems (Chapter 70), and the algorithmic/intrinsic view (Chapter 69).

## Cross-References

- Chapter 66 (Information Foundations; AIIS-14-066) — conceptual framing.
- Chapter 67 (Entropy and Source Coding; AIIS-14-067) — source-coding counterpart.
- Chapter 69 (Algorithmic Information Theory; AIIS-14-069) — Kolmogorov/MDL view of compression.
- Chapter 62 (Data Acquisition; AIIS-13-062) — acquisition noise as the practical analog of channel noise.
- Chapter 70 (Physical and Quantum Information; AIIS-14-070) — quantum channel capacity and error correction.

## References / Further Reading

- Shannon, C. E. (1948). "A Mathematical Theory of Communication." *BSTJ* 27(3), 379–423; 27(4), 623–656.
- Shannon, C. E. (1959). "Coding Theorems for a Discrete Source with a Fidelity Criterion." *IRE Convention Record*, 4, 142–163.
- Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley.
- Berrou, C., Glavieux, A., & Thitimajshima, P. (1993). "Near Shannon Limit Error-Correcting Coding." *ICC*.
- Arıkan, E. (2009). "Channel Polarization: A Method for Constructing Capacity-Achieving Codes." *IEEE Trans. IT*, 55(7), 3051–3073.
- Polyanskiy, Y., Poor, H. V., & Verdú, S. (2010). "Channel Coding Rate in the Finite Blocklength Regime." *IEEE Trans. IT*, 56(5), 2307–2359.
- Richardson, T., & Urbanke, R. (2008). *Modern Coding Theory*. Cambridge UP.
- Ahlswede, R., Cai, N., Li, S.-Y. R., & Yeung, R. W. (2000). "Network Information Flow." *IEEE Trans. IT*, 46(4), 1204–1216.
