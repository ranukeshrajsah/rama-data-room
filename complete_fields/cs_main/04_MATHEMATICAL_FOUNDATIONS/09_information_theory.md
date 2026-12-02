---
id: mf-information-theory
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Information Theory: Shannon Entropy and Coding"
domain: mathematical_foundations
subdomain: information_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: "IN PROGRESS"
abstract: "Information theory essentials: entropy, mutual information, channel capacity, coding theorems, and applications in data compression, communication, and machine learning."
keywords: [information theory, entropy, mutual information, channel capacity, coding theory, compression, machine learning]
sources: [Cover & Thomas "Elements of Information Theory", Shannon 1948, MacKay "Information Theory, Inference, and Learning Algorithms"]
related: [mf-coding-theory, mf-probability-theory, mf-machine-learning]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/04_MATHEMATICAL_FOUNDATIONS/09_information_theory.md
document_type: document
last_reviewed: 2026-11-24
---

# Information Theory: Shannon Entropy and Coding

## 1. Entropy

The **entropy** of a discrete random variable $X$ with PMF $p(x)$ is:
$$H(X) = -\sum_x p(x) \log p(x)$$

**Interpretation**: average uncertainty/surprise about $X$.

### Properties

- $H(X) \geq 0$, equality iff $X$ deterministic
- $H(X) \leq \log |\mathcal{X}|$, equality iff uniform
- $H(X) = 0$ iff $X$ is constant
- Concave in $p$: $H(\lambda p + (1-\lambda)q) \geq \lambda H(p) + (1-\lambda)H(q)$

### Examples

- **Fair coin**: $H = 1$ bit
- **Biased coin** ($p = 0.9$): $H \approx 0.47$ bits
- **English text**: $H \approx 1-1.5$ bits per letter

### Conditional entropy

$H(X \mid Y) = -\sum_{x,y} p(x,y) \log p(x \mid y)$ — remaining uncertainty about $X$ given $Y$.

**Chain rule**: $H(X, Y) = H(X) + H(X \mid Y) = H(Y) + H(Y \mid X)$.

## 2. Mutual information

The **mutual information** between $X$ and $Y$ is:
$$I(X; Y) = H(X) - H(X \mid Y) = H(Y) - H(Y \mid X) = H(X) + H(Y) - H(X,Y)$$

**Interpretation**: information shared between $X$ and $Y$; reduction in uncertainty.

### Properties

- $I(X; Y) \geq 0$, equality iff independent
- Symmetric: $I(X; Y) = I(Y; X)$
- $I(X; Y) \leq \min(H(X), H(Y))$

### Examples

- **Identity**: $I(X; X) = H(X)$
- **Independent**: $I(X; Y) = 0$
- **Perfect correlation**: $I(X; Y) = H(X) = H(Y)$

## 3. Channel capacity

For a channel with input $X$, output $Y$, transition $p(y \mid x)$:

$$C = \max_{p(x)} I(X; Y)$$

**Shannon's channel coding theorem**: for any rate $R < C$, there exists a code with arbitrarily small error probability.

### Examples

- **Binary symmetric channel** (BSC): crossover probability $p$; capacity $C = 1 - H(p)$ bits
- **Binary erasure channel** (BEC): erasure probability $\epsilon$; capacity $C = 1 - \epsilon$ bits
- **Gaussian channel**: $Y = X + N$, $N \sim N(0, \sigma^2)$; capacity $C = \frac{1}{2} \log(1 + SNR)$ bits

## 4. Coding theorems

### Source coding theorem

For any discrete source with entropy rate $H$, there exists a code with average length $\geq H$ and arbitrarily close to $H$.

**Consequence**: entropy is the fundamental limit of compression.

### Channel coding theorem

For any rate $R < C$, there exists a code with arbitrarily small error probability. For $R > C$, error probability is bounded away from 0.

**Consequence**: capacity is the fundamental limit of reliable communication.

### Joint source-channel coding

Separate source and channel coding is optimal (separation theorem) — can optimize independently.

## 5. Applications in computing

### Data compression

- **Huffman coding**: prefix codes based on symbol frequencies — optimal for symbol-by-symbol
- **Arithmetic coding**: encodes sequences, approaches entropy limit
- **LZ77/LZ78**: dictionary-based compression (gzip, zlib)
- **JPEG**: DCT + quantization + entropy coding

### Communication

- **Error-correcting codes**: add redundancy to combat channel noise
- **Channel capacity**: determines maximum reliable rate
- **Network information theory**: multiple access, broadcast channels

### Machine learning

- **Feature selection**: mutual information measures relevance
- **Clustering**: information-theoretic clustering
- **Neural networks**: information bottleneck principle
- **Variational inference**: minimize KL divergence (related to mutual information)

### Cryptography

- **Perfect secrecy**: one-time pad achieves $I(M; C) = 0$ (Shannon's theorem)
- **Key length**: entropy determines security

## 6. KL divergence and related measures

### KL divergence

$D_{KL}(p \| q) = \sum p(x) \log \frac{p(x)}{q(x)}$ — measures difference between distributions.

**Properties**: non-negative, zero iff $p = q$, asymmetric (not a metric).

### Applications

- **Variational inference**: minimize $D_{KL}(q \| p)$
- **Maximum likelihood**: minimize $D_{KL}(p_{data} \| p_{model})$
- **Information bottleneck**: trade-off compression vs. prediction

### Cross-entropy

$H(p, q) = -\sum p(x) \log q(x) = H(p) + D_{KL}(p \| q)$ — used in ML loss functions.

## 7. Rate-distortion theory

For lossy compression with distortion $D$:

$$R(D) = \min_{p(\hat{x} \mid x) : E[d(X, \hat{X})] \leq D} I(X; \hat{X})$$

**Rate-distortion function**: minimum rate for given distortion.

**Applications**: image/video compression, quantization, lossy compression standards.

## 8. Summary

Information theory provides fundamental limits for communication and compression. Entropy measures uncertainty; mutual information measures shared information; channel capacity determines reliable communication rates; and coding theorems establish achievability. Applications span data compression (Huffman, arithmetic coding), error correction, machine learning (feature selection, information bottleneck), and cryptography (perfect secrecy). Information theory is the mathematical foundation of the digital age.

## 9. Formal definitions and additional measures

### Entropy rate and typicality

For a stationary stochastic process $\{X_i\}$, the **entropy rate**

$$H(\mathcal{X}) = \lim_{n \to \infty} \frac{1}{n} H(X_1, \ldots, X_n)$$

measures the asymptotic bits per symbol needed to describe the process. For an i.i.d. source it equals the single-symbol entropy $H(X)$. The source coding theorem applies to entropy rate, which is why compressors on correlated data (text, video) can beat per-symbol entropy: they exploit redundancy across symbols.

**Typical sets**: for i.i.d. $X^n \sim p^n$, the typical set $A_\varepsilon^{(n)} = \{x^n : |{-}\tfrac{1}{n}\log p^n(x^n) - H(X)| < \varepsilon\}$ has probability approaching 1 while containing at most $2^{n(H(X)+\varepsilon)}$ sequences. This is the mechanism behind both source and channel coding theorems: only typical sequences matter.

### Conditional entropy and the chain rule

For joint distributions,

$$H(X, Y \mid Z) = H(X \mid Z) + H(Y \mid X, Z),$$

which telescopes to $H(X_1, \ldots, X_n) = \sum_i H(X_i \mid X_1, \ldots, X_{i-1})$. Mutual information likewise chains: $I(X_1, \ldots, X_n; Y) = \sum_i I(X_i; Y \mid X_1, \ldots, X_{i-1})$.

### Differential entropy

For continuous random variables with density $f$,

$$h(X) = -\int f(x) \log f(x)\, dx.$$

Unlike discrete entropy, $h(X)$ can be negative and is not invariant under change of variables: $h(aX) = h(X) + \log|a|$. It must be interpreted relative to a reference measure; only differences and mutual information $I(X;Y) = h(X) - h(X\mid Y)$ (which equals $h(X) + h(Y) - h(X,Y)$ with differential entropies) are coordinate-invariant.

### Entropy power inequality

For independent continuous $X, Y$,

$$e^{2h(X+Y)} \ge e^{2h(X)} + e^{2h(Y)},$$

equivalently $N(X+Y) \ge N(X) + N(Y)$ where $N(X) = e^{2h(X)}/(2\pi e)$ is the **entropy power**. Equality holds iff both variables are Gaussian — this is why Gaussian distributions maximize entropy under a variance constraint.

## 10. Key derivations

### Entropy maximization

Maximize $H(p) = -\sum_i p_i \log p_i$ subject to $\sum_i p_i = 1$. The Lagrangian $\mathcal{L} = -\sum p_i \log p_i + \lambda(\sum p_i - 1)$ gives $\partial \mathcal{L}/\partial p_i = -\log p_i - 1 + \lambda = 0$, so $p_i = e^{\lambda - 1}$ is constant: the uniform distribution maximizes entropy, achieving $\log n$ bits. This is the entropy counterpart of the Gaussian result for differential entropy.

### Binary symmetric channel capacity

The BSC flips each bit with probability $p$ (assume $p \le 1/2$). By symmetry the capacity-achieving input is uniform, $P(X=0) = P(X=1) = 1/2$, and

$$I(X;Y) = H(Y) - H(Y \mid X) = 1 - H(p) \text{ bits},$$

because $Y$ is uniform (output of symmetric channel with uniform input) and, given $X$, $Y$ is $X$ passed through a BSC($p$), so $H(Y|X) = H(p)$. Hence $C = 1 - H(p)$. At $p = 0$ capacity is 1 bit/use; at $p = 1/2$ the output is independent of the input and $C = 0$.

### Binary erasure channel capacity

For the BEC with erasure probability $\epsilon$: with uniform input, $H(Y) = 1$ bit per use (output is a bit or an erasure symbol), and $H(Y \mid X) = \epsilon \cdot 1 + (1-\epsilon)\cdot 0 = \epsilon$, since the erased output is pure noise ($H=1$ over the erasure-alphabet interpretation yields $H(Y|X) = \epsilon$ bits when measured appropriately). Thus $C = 1 - \epsilon$: the receiver gets each bit perfectly with probability $1 - \epsilon$, and a $(1-\epsilon)$ fraction of uses carry information.

### Gaussian channel capacity sketch

For $Y = X + N$, $N \sim \mathcal{N}(0, \sigma^2)$, power constraint $E[X^2] \le P$: the mutual information $I(X;Y) = h(Y) - h(N)$. Since $h(N) = \frac{1}{2}\log(2\pi e \sigma^2)$ is fixed, maximizing $I$ means maximizing $h(Y)$. Under the power constraint $Y$ has variance $\le P + \sigma^2$, and Gaussian $Y$ maximizes entropy, giving

$$C = \tfrac{1}{2}\log\left(1 + \tfrac{P}{\sigma^2}\right) \text{ bits per channel use}.$$

Gaussian inputs achieve it; the capacity grows logarithmically in SNR — each doubling of power adds only $\frac{1}{2}$ bit. This is the Shannon–Hartley law, the basis of all digital communications rate analysis.

### Data processing inequality

If $X \to Y \to Z$ form a Markov chain (i.e., $p(z|x,y) = p(z|y)$), then $I(X;Z) \le I(X;Y)$. Proof sketch: $I(X;Y) - I(X;Z) = I(X;Y|Z) - I(X;Z|Y) = I(X;Y|Z) \ge 0$, since $X$ and $Z$ are conditionally independent given $Y$, so $I(X;Z|Y) = 0$. Consequence: no downstream processing can increase information about $X$; this is why post-processing cannot recover what a channel destroyed, and why feature extraction in ML cannot create information about the label that is not already in the data pipeline.

## 11. Worked examples

### Entropy of a non-uniform distribution

Let $X$ take values $\{a,b,c,d\}$ with $p = (0.5, 0.25, 0.125, 0.125)$. Then

$$H(X) = -[0.5\log 0.5 + 0.25\log 0.25 + 2(0.125\log 0.125)] = 0.5 + 0.5 + 0.75 = 1.75 \text{ bits}.$$

Check against $\log 4 = 2$: the distribution is far from uniform, so entropy is well below maximum. A Huffman code for these probabilities assigns lengths $1, 2, 3, 3$, average length $0.5\cdot1 + 0.25\cdot2 + 0.125\cdot3 + 0.125\cdot3 = 1.75$ — exactly $H(X)$ here, illustrating that Huffman codes can attain entropy on dyadic distributions.

### Mutual information of a BSC

For BSC($p$) with uniform input: $H(X) = 1$, $H(X|Y) = H(p)$ (the posterior flip probability equals $p$ by symmetry), so $I(X;Y) = 1 - H(p)$ — matching the capacity derivation above since uniform input is optimal.

### Rate-distortion for a Bernoulli source

For $X \sim \operatorname{Bern}(1/2)$ with Hamming distortion, the rate-distortion function is

$$R(D) = 1 - H(D), \quad 0 \le D \le 1/2,$$

and $R(D) = 0$ for $D \ge 1/2$ (just always guess the majority symbol). At $D = 0$ we recover lossless compression $R(0) = H(X) = 1$ bit. This curve is the fundamental trade-off every lossy compressor (JPEG, speech codecs) operates on.

## 12. Counterexamples and pitfalls

- **Entropy is not additive.** $H(X, Y) \ne H(X) + H(Y)$ unless $X \perp Y$; for correlated variables the joint entropy is smaller. Subadditivity $H(X,Y) \le H(X) + H(Y)$ always holds, with equality iff independent.
- **Mutual information is not correlation.** $I(X;Y) = 0$ iff independent, but nonzero $I$ does not imply a monotone relationship — e.g., $Y = X^2$ for symmetric $X$ has $I(X;Y) > 0$ while Pearson correlation is 0.
- **Conditioning can increase entropy (for discrete variables)?** Actually for discrete entropy, conditioning reduces entropy on average: $H(X|Y) \le H(X)$. The surprising reversal happens for *differential* entropy: $h(X|Y)$ can exceed $h(X)$, and "conditioning increases entropy" phenomena occur there. Discrete conditional entropy never exceeds unconditional.
- **KL divergence is not a metric.** $D_{KL}(p\|q) \ne D_{KL}(q\|p)$ in general, and it violates the triangle inequality. Example: $p = (0.9, 0.1)$, $q = (0.1, 0.9)$, $r = (0.5, 0.5)$ gives asymmetric values that fail triangle inequality.
- **More data can hurt a fixed code.** The entropy of a distribution estimated from data is biased downward (plug-in estimator); using empirical entropy as a compression target without accounting for model cost leads to the "compression is prediction" fallacy — you must transmit the model too.
- **Channel capacity is not always achieved by Gaussian inputs** — only for the additive white Gaussian noise channel under an average power constraint. For non-Gaussian noise or peak-power constraints, the capacity-achieving distribution can be discrete.

## 13. Applications in computing (expanded)

- **Compression internals.** gzip/zlib implement LZ77 (match finding) + Huffman coding; the deflate format's Huffman step is literally a symbol-by-symbol entropy coder approaching $H$ per symbol. Brotli and Zstandard add context mixing and larger dictionaries. Arithmetic coding (used in JPEG2000, H.264/HEVC CABAC) encodes the whole message as a number in $[0,1)$, approaching entropy to within a fraction of a bit per message rather than per symbol — why it beats Huffman on skewed distributions.
- **JPEG pipeline.** 8×8 DCT concentrates energy; quantization is lossy compression trading rate for distortion (rate-distortion theory); the quantized coefficients are entropy-coded. The entire standard is an engineered approximation of $R(D)$ for image statistics.
- **Channel coding in networks.** Wi-Fi (802.11n/ac/ax) uses convolutional + LDPC codes; 5G NR uses LDPC for data channels and polar codes for control — polar codes are the first codes *proven* to achieve symmetric-channel capacity with practical successive-cancellation decoding. Deep-space probes (Voyager, New Horizons) use concatenated Reed-Solomon + convolutional codes because the extreme distances leave SNR far below capacity, so every fraction of a dB matters.
- **Mutual information in ML.** Feature selection ranks variables by $I(X_i; Y)$; the information bottleneck principle compresses $X$ to a representation $T$ maximizing $I(T;Y) - \beta I(T;X)$, giving a variational bound implemented in the "deep variational information bottleneck". In VAE training, the ELBO is exactly $\log p(x) - D_{KL}(q(z|x) \| p(z))$-style decomposition: reconstruction error plus KL regularizer, i.e., rate-distortion with a learned prior.
- **Privacy and security.** Differential privacy can be analyzed via mutual information bounds; $I(X;Y) \le \varepsilon$ bounds are used to certify that released statistics leak little. Shannon's perfect secrecy theorem: $I(M;C) = 0$ requires key entropy $\ge H(M)$ — the one-time pad is not just secure, it is *information-theoretically* secure, immune to unbounded computation.
- **Randomized algorithms and hashing.** Entropy arguments underpin load balancing (power of two choices), Bloom filters (false-positive rate tied to information content), and universal hashing lower bounds.

## 14. Exercises

1. Compute $H(X)$ for $X \sim \operatorname{Geom}(p)$ with $p = 1/2$ (support $\{1,2,\ldots\}$) and show it equals 2 bits.
2. Prove the chain rule $H(X,Y) = H(X) + H(Y|X)$ from the definitions.
3. For the BEC with $\epsilon = 0.2$, compute capacity and the probability that a length-100 transmission has at most 10 erasures (use Poisson approximation or exact binomial).
4. Show that for any channel, $C \le \log|\mathcal{X}|$ and $C \le \log|\mathcal{Y}|$, with equality conditions.
5. Verify the entropy power inequality for two independent Gaussians with variances $\sigma_1^2, \sigma_2^2$, showing equality holds.
6. Given a joint distribution table for $(X,Y)$, compute $I(X;Y)$ both via $H(X) - H(X|Y)$ and via $D_{KL}(p(x,y) \| p(x)p(y))$, and confirm they agree.
7. Design (on paper) a Huffman code for frequencies $\{a:5, b:9, c:12, d:13, e:16, f:45\}$ and compute its expected length; compare to $H$.

## 15. Further reading

- Cover & Thomas, *Elements of Information Theory* (2006) — the standard graduate text; problems are excellent.
- Shannon, "A Mathematical Theory of Communication" (1948) — the founding paper, still worth reading.
- MacKay, *Information Theory, Inference, and Learning Algorithms* (2003) — free online; connects IT to inference and ML.
- Polyanskiy & Wu, *Information Theory: From Coding to Learning* (2024) — modern treatment emphasizing finite-blocklength and learning connections.
- El Gamal & Kim, *Network Information Theory* (2011) — multi-user extensions (MAC, broadcast, relay).
- Csiszár & Körner, *Information Theory: Coding Theorems for Discrete Memoryless Systems* (2011) — rigorous source/channel coding foundations.
