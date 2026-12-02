---
domain_id: AIIS-14-067
title: Classical Information Theory I — Entropy, Source Coding, and Compression Limits
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [entropy, Shannon entropy, conditional entropy, mutual information, source coding, Huffman coding, arithmetic coding, compression, Kraft inequality, source coding theorem]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/14_INFORMATION_THEORY_INFORMATION_SCIENCE/CH067_ENTROPY_SOURCE_CODING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Classical Information Theory I — Entropy, Source Coding, and Compression Limits

## Abstract

This chapter develops the source-coding half of Shannon's theory with full mathematical detail: entropy as expected surprise, its properties (concavity, grouping rule, maximum under uniform distributions), conditional entropy and mutual information, joint and chain rules, and the entropy rate of stochastic processes. It then proves the source coding theorem — that entropy is the fundamental limit of lossless compression — and surveys practical codes: fixed-length, Huffman prefix codes, arithmetic/range coding, and modern compressors (LZ77/DEFLATE, BWT-based methods, PAQ-class context mixing). The chapter closes with applications to data science: entropy as a feature-selection criterion, information gain in decision trees, MDL connections to Chapter 69, and entropy's role in quantifying uncertainty in machine learning models. All results here are classical and established.

## Keywords

entropy, Shannon entropy, conditional entropy, mutual information, source coding theorem, Huffman coding, arithmetic coding, compression, information gain

## 1. The Communication Model and Source Coding Problem

Shannon's model: a source emits symbols from alphabet $\mathcal{X}$ with probabilities $p(x)$; an encoder maps source outputs to binary strings; a decoder reconstructs them at the receiver. **Source coding** (data compression) asks: what is the minimum average length $L$ of a uniquely decodable binary code?

The answer is entropy — but proving and exploiting this requires the formal machinery below.

## 2. Entropy: Definition and Properties

### 2.1 Definition

For a discrete random variable $X$ over alphabet $\mathcal{X}$ with pmf $p(x) = P(X = x)$:

$$H(X) = -\sum_{x \in \mathcal{X}} p(x) \log_2 p(x) = E[-\log_2 p(X)]$$

with $0 \log 0 := 0$. Units: bits (log base 2). $H(X)$ is the **expected surprise**: outcomes with low probability surprise us more; $H$ measures the average information content of the source [ESTABLISHED].

### 2.2 Key properties

1. **Non-negativity**: $H(X) \geq 0$, with equality iff $X$ is deterministic.
2. **Maximum**: for $|\mathcal{X}| = n$, $H(X) \leq \log_2 n$, with equality iff $p$ is uniform. Proof: by Jensen's inequality applied to concavity of $-p\log p$, or via Gibbs' inequality.
3. **Concavity in $p$**: $H$ is a concave function of the probability vector — mixing distributions increases uncertainty.
4. **Grouping rule** (chain decomposition): if outcomes partition into groups $\mathcal{X}_1, \dots, \mathcal{X}_m$ with group probabilities $q_j = \sum_{x \in \mathcal{X}_j} p(x)$, then
$$H(X) = H(q) + \sum_j q_j H(X \mid X \in \mathcal{X}_j)$$
i.e., entropy decomposes into between-group and within-group uncertainty.
5. **Invariance**: $H(X)$ depends only on the probability distribution, not on the symbols' meanings — the syntactic limitation noted in Chapter 66.

### 2.3 Continuous analog

For continuous $X$ with density $f$: differential entropy

$$h(X) = -\int f(x) \log_2 f(x)\, dx$$

can be negative and is not invariant under coordinate changes — unlike discrete entropy, it is not an absolute quantity [ESTABLISHED]. Relative entropy (KL divergence) restores coordinate invariance:

$$D_{KL}(p \| q) = \int p(x) \log_2 \frac{p(x)}{q(x)}\, dx \geq 0$$

with equality iff $p = q$ a.e. (Gibbs' inequality) [ESTABLISHED].

## 3. Joint, Conditional, and Mutual Information

### 3.1 Joint entropy

$$H(X, Y) = -\sum_{x,y} p(x,y) \log_2 p(x,y)$$

### 3.2 Conditional entropy

$$H(X \mid Y) = -\sum_{x,y} p(x,y) \log_2 p(x \mid y) = H(X,Y) - H(Y)$$

Interpretation: expected remaining uncertainty about $X$ after observing $Y$.

### 3.3 Chain rule

$$H(X_1, \dots, X_n) = \sum_{i=1}^n H(X_i \mid X_1, \dots, X_{i-1})$$

and symmetrically $H(X,Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$.

### 3.4 Mutual information

$$I(X; Y) = H(X) - H(X \mid Y) = H(Y) - H(Y \mid X) = H(X) + H(Y) - H(X,Y)$$

$I(X;Y) \geq 0$ with equality iff $X \perp Y$. $I(X;Y)$ measures the information $Y$ carries about $X$ — symmetric, but *not* a causal measure (Chapter 65's causal methods address this) [ESTABLISHED].

### 3.5 Conditional mutual information

$$I(X; Y \mid Z) = H(X \mid Z) - H(X \mid Y, Z)$$

measures information shared beyond what $Z$ explains — the basis of information-theoretic feature selection and the **information bottleneck** (Tishby et al.) used in representation learning [ESTABLISHED].

### 3.6 Entropy rate of stochastic processes

For a stationary process $\{X_t\}$, the **entropy rate**

$$H = \lim_{n\to\infty} \frac{1}{n} H(X_1, \dots, X_n)$$

measures irreducible per-symbol uncertainty. By the chain rule, $H = \lim_n H(X_n \mid X_1..X_{n-1})$. For i.i.d. sources $H = H(X)$; for Markov sources $H = H(X_n \mid X_{n-1})$; for processes with long memory, conditioning on the entire past is necessary [ESTABLISHED]. This quantity — not single-symbol entropy — is what governs compression of sequences.

## 4. Source Coding Theorem

### 4.1 Statement

**Source Coding Theorem (Shannon, 1948)**: For a discrete memoryless source with entropy $H(X)$ bits/symbol, for any $\epsilon > 0$ and sufficiently large block length $n$:

- There exists a prefix code with average length $L < n(H(X) + \epsilon)$.
- No uniquely decodable code achieves $L < n(H(X) - \epsilon)$.

Thus $H(X)$ is the fundamental limit of lossless compression; coding over blocks of symbols approaches it [ESTABLISHED].

### 4.2 Proof sketch

- *Achievability*: by the asymptotic equipartition property (AEP), $-\frac{1}{n}\log p(x^n) \to H(X)$ in probability; sequences in the typical set number $\approx 2^{nH}$, each needing $\approx nH$ bits — assign fixed-length codes to typical sequences.
- *Converse*: any uniquely decodable code satisfies Kraft's inequality $\sum_x 2^{-l(x)} \leq 1$; Jensen's inequality then gives $E[l] \geq H(X)$.

### 4.3 Kraft–McMillan inequality

For any prefix code with lengths $l_i$: $\sum_i 2^{-l_i} \leq 1$; conversely any lengths satisfying this admit a prefix code [ESTABLISHED]. This is the combinatorial foundation of arithmetic coding.

## 5. Practical Codes

### 5.1 Fixed-length codes

Encode each of $n$ symbols in $\lceil \log_2 n \rceil$ bits — optimal only for uniform distributions; wasteful otherwise (e.g., English text entropy ≈ 1–1.5 bits/char vs 8-bit ASCII) [ESTABLISHED].

### 5.2 Huffman coding

Greedy algorithm builds an optimal prefix code for known symbol probabilities: repeatedly merge the two least-probable nodes; code lengths equal tree depths. Properties [ESTABLISHED]:

- Optimal among prefix codes for the given distribution (single-symbol, not block).
- Lengths satisfy $l_i \leq \lceil \log_2(1/p_i) \rceil + 1$, so $H \leq L < H + 1$ bit per symbol — within 1 bit of entropy.
- Practical gap: Huffman approaches entropy only via **block coding** (coding groups of symbols jointly) or via arithmetic coding.

### 5.3 Arithmetic and range coding

Arithmetic coding encodes an entire message as a single number in $[0,1)$ by successive interval subdivision according to symbol probabilities — approaching entropy arbitrarily closely without explicit codewords. Range coding is the practical variant (integer arithmetic, byte-oriented output) used in modern compressors [ESTABLISHED].

### 5.4 Dictionary and transform methods

- **LZ77/LZSS/DEFLATE** (gzip, PNG): replace repeated substrings with (distance, length) back-references; exploits redundancy beyond symbol statistics.
- **BWT + MTF + RLE + arithmetic** (bzip2, brotli): Burrows–Wheeler transform clusters similar contexts for better entropy coding.
- **PAQ-class context mixing**: blend predictions from many context models — state-of-the-art on text benchmarks.
- **Prediction by partial matching (PPM)**: order-$n$ context models with escape mechanisms.

Modern compressors (zstd, brotli, xz) combine these ideas; typical text compression ratios 3–5× approach but do not reach entropy because real sources have long-range structure requiring context, not just symbol statistics [ESTABLISHED].

## 6. Entropy in Data Science and Machine Learning

### 6.1 Feature selection and information gain

Decision trees (Chapter 64) split on the attribute maximizing information gain $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$ — literally entropy reduction. C4.5 uses gain ratio to correct bias toward multi-valued attributes [ESTABLISHED].

### 6.2 Uncertainty in models

- **Entropy of predictive distributions**: $H(p_{model})$ measures confidence; high-entropy predictions flag unfamiliar inputs (links to OOD detection).
- **Cross-entropy loss**: $H(p, q) = -\sum p \log q$ — the standard classification loss; minimizing cross-entropy is maximum likelihood under the model.
- **Bayesian surprise / information gain** in active learning: query points maximizing expected entropy reduction [ESTABLISHED].
- **Representation learning**: the information bottleneck objective minimizes $I(X; T)$ while preserving $I(T; Y)$ — a formal compression-prediction trade-off [ESTABLISHED].

### 6.3 MDL connection

Minimum description length (Chapter 69) generalizes source coding: prefer the model+data encoding of minimum length — "compression is inference" [ESTABLISHED]. Entropy-based criteria (AIC, BIC approximations) are MDL's parametric cousins [ESTABLISHED].

## 7. Limitations and Extensions

- **Memoryless assumption**: entropy rate handles memory, but single-symbol entropy misleads for correlated sources — always use entropy rate for sequences [ESTABLISHED].
- **Alphabet dependence**: entropy depends on symbol granularity; discretization choices change $H$ — a practical pitfall in continuous-data binning [ESTABLISHED].
- **Differential entropy pitfalls**: can be negative, not coordinate-invariant — use KL divergence for continuous comparisons [ESTABLISHED].
- **Universal coding**: for unknown distributions, universal codes (Lempel–Ziv achieves entropy rate asymptotically without knowing the source) are the theoretical answer [ESTABLISHED].
- **Semantic blindness**: entropy is syntactic — identical entropy for meaningful and random text of same statistics (Chapter 66 §4) [ESTABLISHED].

## 8. Worked Examples: Entropy and Coding in Numbers

### 8.1 Entropy of a biased source

A loaded die has faces {1..6} with probabilities (0.4, 0.2, 0.15, 0.1, 0.1, 0.05). Its entropy:

$$H = -\sum p_i \log_2 p_i = -(0.4\log_2 0.4 + 0.2\log_2 0.2 + 0.15\log_2 0.15 + 2 \times 0.1\log_2 0.1 + 0.05\log_2 0.05)$$

$$\approx 0.529 + 0.464 + 0.411 + 0.664 + 0.216 \approx 2.28 \text{ bits}$$

Compare: a fair die has $H = \log_2 6 \approx 2.58$ bits; a deterministic die has $H = 0$. The loaded die's 2.28 bits is the compression limit — on average, no code beats ~2.28 bits/roll asymptotically (§4) [ESTABLISHED].

### 8.2 Huffman code construction

Symbols {a,b,c,d,e} with probabilities (0.4, 0.2, 0.15, 0.1, 0.15)... let me use cleaner values: (0.4, 0.2, 0.15, 0.15, 0.1) summing to 1.0 [ESTABLISHED]:

Huffman tree construction (§5.2): merge least-probable pairs iteratively:

- Merge e(0.1)+d(0.15) → node 0.25; merge c(0.15)+node(0.25) → 0.40; merge b(0.2)+node(0.40) → 0.60; merge a(0.4)+node(0.60) → 1.0.

Code lengths: a:1 bit, b:2 bits, c:3 bits, d:4 bits, e:4 bits. Average length:

$$L = 0.4(1) + 0.2(2) + 0.15(3) + 0.15(4) + 0.1(4) = 0.4 + 0.4 + 0.45 + 0.6 + 0.4 = 2.25 \text{ bits}$$

Entropy: $H \approx 2.12$ bits (compute: $-0.4\log_2 0.4 = 0.529$, $-0.2\log_2 0.2 = 0.464$, $-0.15\log_2 0.15 = 0.411$ ×2, $-0.1\log_2 0.1 = 0.332$ → total ≈ 2.15 bits). So $H \approx 2.15 \leq L = 2.45 < H + 1 = 3.15$ — the Huffman bound of §5.2 holds, and the ~0.3-bit gap closes via block coding or arithmetic coding [ESTABLISHED].

### 8.3 Arithmetic coding trace

For message "abb" under the distribution above: arithmetic coding maintains interval $[low, high)$, subdividing per symbol (§5.3). Start $[0,1)$; symbol a occupies $[0, 0.4)$ → interval becomes $[0, 0.4)$; b occupies upper portion of that — under cumulative distribution, b spans $[0.4, 0.6)$ globally, so within $[0,0.4)$ it maps to $[0.16, 0.24)$; second b → $[0.192, 0.200)$ roughly. Any number in the final interval (e.g., 0.195) encodes the message — ~3 symbols in under 1 byte demonstrates sub-symbol efficiency impossible for prefix codes [ESTABLISHED]. This is why arithmetic/range coding is universal in modern compressors (§5.3–5.4).

### 8.4 Information gain for a decision-tree split

Parent node: 100 samples, 60 positive / 40 negative → $H(S) = -0.6\log_2 0.6 - 0.4\log_2 0.4 \approx 0.971$ bits. Split on attribute A: left child 50 samples (45 pos/5 neg), right child 50 (15 pos/35 neg) [ESTABLISHED]:

- $H(left) = -(0.9\log_2 0.9 + 0.1\log_2 0.1) \approx 0.469$ bits
- $H(right) = -(0.3\log_2 0.3 + 0.7\log_2 0.7) \approx 0.881$ bits
- Weighted: $H(S|A) = 0.5(0.469) + 0.5(0.881) \approx 0.675$ bits
- $IG(S,A) = 0.971 - 0.675 = 0.296$ bits

The split "pays" 0.296 bits of uncertainty reduction — C4.5's gain ratio then corrects for the attribute's branching factor (§6.1) [ESTABLISHED].

### 8.5 Entropy rate of a two-state Markov chain

A source emits bits where the next bit depends on the previous: $P(0 \to 1) = 0.3$, $P(1 \to 0) = 0.7$, giving stationary distribution $\pi_0 = 0.7$, $\pi_1 = 0.3$ [ESTABLISHED]. The marginal entropy is $H(X) = H_b(0.3) \approx 0.881$ bits, but the *entropy rate* (§3.6) — the true compression limit for sequences — is the conditional entropy:

$$H = \sum_i \pi_i \cdot H(X_{t+1} \mid X_t = i) = 0.7 \cdot H_b(0.3) + 0.3 \cdot H_b(0.7)$$

Since $H_b(0.3) = H_b(0.7)$, this evaluates to $H_b(0.3) \approx 0.881$ bits — coincidentally equal to the marginal here because both states have symmetric transition entropy. For asymmetric chains the rate falls strictly below marginal entropy, because the previous symbol carries predictive information about the next. The general principle (§3.6): for first-order Markov sources $H = H(X_{t+1} \mid X_t)$, not $H(X_{t+1})$ — the correction §7 warns about: using marginal entropy for correlated sequences overestimates achievable compression.

### 8.6 LZ77 parse trace

Dictionary methods (§5.4) exploit redundancy beyond symbol statistics. Compressing `aacaabaabaaac` with LZ77-style parsing: emit literals until a repeat is found — `a,a,c,a,a` then a match for `caab` at distance 4, length 4 → back-reference (4,4), then `aaac` literals. The encoding replaces eight symbols with five literals plus one (distance,length) pair — compression from redundancy, not from symbol probabilities [ESTABLISHED]. LZ77 is universal (§7): it achieves the entropy rate asymptotically *without knowing the source statistics*, because it discovers repeated substrings directly — the same universality as arithmetic coding but via pattern matching rather than probability estimation [ESTABLISHED]. This is why gzip/deflate dominate practical compression: they combine LZ77's adaptivity with Huffman/arithmetic coding's efficiency, reaching within ~10–20% of entropy on text without any explicit source model [ESTABLISHED].

### 8.7 Cross-entropy vs entropy: the ML distinction

In machine learning (§6.2) the loss function is *cross-entropy* $H(p, q) = -\sum_x p(x) \log q(x)$, not entropy $H(p)$. The distinction is crucial: $H(p)$ measures the source's intrinsic uncertainty (fixed, and unknowable in practice); $H(p,q)$ measures the *penalty* for using model $q$ to encode source $p$ — it decomposes as $H(p,q) = H(p) + D_{KL}(p \| q)$ [ESTABLISHED]. Minimizing cross-entropy is therefore equivalent to minimizing KL divergence — the model is trained to make its predicted distribution $q$ match the true distribution $p$ [ESTABLISHED]. This is why cross-entropy is the standard classification loss: it is simultaneously a proper scoring rule (incentivizing honest probabilities), a maximum-likelihood objective, and an information-theoretic divergence minimization [ESTABLISHED]. The practical consequence: a model can achieve low cross-entropy on a high-entropy task (inherently uncertain) — the loss conflates task difficulty with model quality, which is why evaluation should report calibration and accuracy separately rather than the loss alone [ESTABLISHED].

### 8.8 Entropy estimation pitfalls

Estimating entropy from data (§2) is harder than it looks [ESTABLISHED]: (a) the *plugin estimator* $\hat{H} = -\sum \hat{p}_i \log \hat{p}_i$ is biased downward for small samples — rare symbols appear rarer than they are; (b) the Miller–Madow correction adds approximately $(K-1)/(2n)$ for $K$ observed symbols and sample size $n$; (c) for continuous data, differential entropy (§2.3) requires density estimation — bandwidth choice dramatically affects estimates; (d) for high-dimensional data, most samples are far from any other (curse of dimensionality, Chapter 61 §2.3), so entropy estimation becomes unreliable above roughly ten dimensions without structural assumptions [ESTABLISHED]. These pitfalls matter because entropy-based criteria (information gain, MDL, feature selection) inherit estimation error — a feature with estimated information gain of 0.01 bits may have true gain of zero [ESTABLISHED].

## 9. Conclusion / Synthesis

Entropy is the keystone quantity of information theory: expected surprise, compression limit, feature-selection criterion, uncertainty measure, and loss function all flow from $H(X) = -\sum p \log p$. The source coding theorem establishes that no code beats entropy asymptotically; practical codes approach it via clever context modeling. Chapter 68 extends the framework to noisy channels (capacity, error correction); Chapter 69 replaces probabilistic sources with individual strings via Kolmogorov complexity; Chapter 70 takes information into physics and quantum regimes.

## Cross-References

- Chapter 66 (Information Foundations; AIIS-14-066) — conceptual framing of information and entropy.
- Chapter 68 (Channel Coding; AIIS-14-068) — transmission counterpart of source coding.
- Chapter 69 (Algorithmic Information Theory; AIIS-14-069) — Kolmogorov complexity and MDL extensions.
- Chapter 64 (Data Mining; AIIS-13-064) — information gain in decision trees and pattern evaluation.
- Chapter 65 (EDA, Methods; AIIS-13-065) — entropy-based feature selection and uncertainty quantification.

## References / Further Reading

- Shannon, C. E. (1948). "A Mathematical Theory of Communication." *BSTJ* 27(3), 379–423.
- Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory*, 2nd ed. Wiley.
- Huffman, D. A. (1952). "A Method for the Construction of Minimum-Redundancy Codes." *Proc. IRE*, 40(9), 1098–1101.
- Sayood, K. (2017). *Introduction to Data Compression*, 5th ed. Morgan Kaufmann.
- Bell, T. C., Cleary, J. G., & Witten, I. H. (1990). *Text Compression*. Prentice Hall.
- Tishby, N., Pereira, F., & Bialek, W. (1999). "The Information Bottleneck Method." *Allerton Conference*.
- Lempel, A., & Ziv, J. (1977). "A Universal Algorithm for Sequential Data Compression." *IEEE Trans. IT*, 23(3), 337–343.
