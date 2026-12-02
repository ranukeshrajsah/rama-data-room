---
id: eq-shannon-entropy
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Shannon Entropy"
domain: equations_and_theorems
subdomain: information_theory
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Shannon entropy, information theory, entropy, mutual information, coding]
sources: [Shannon 1948 "A Mathematical Theory of Communication", Cover & Thomas "Elements of Information Theory"]
related: [eq-bayes-theorem, mf-information-theory, mf-coding-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_shannon_entropy.md
document_type: document
last_reviewed: 2026-11-24
---

# Shannon Entropy

- **Name**: Shannon Entropy (information entropy)
- **Formal statement**: For a discrete random variable $X$ with probability mass function $p(x) = P(X = x)$ over countable support $\mathcal{X}$:
$$H(X) = -\sum_{x \in \mathcal{X}} p(x) \log_b p(x) = \mathbb{E}[-\log_b p(X)]$$
with the convention $0 \log 0 = 0$. Base $b = 2$ gives bits, $b = e$ nats.
- **Expression**: $H(X) = -\sum_x p(x)\log p(x)$; continuous analog: $h(X) = -\int f(x)\log f(x)\,dx$ (differential entropy).
- **Symbol definitions**: $X$ discrete r.v.; $p(x)$ PMF; $H(X)$ entropy in bits/nats; $\mathcal{X}$ support.
- **Preconditions**: $\sum_x p(x) = 1$, $p(x) \geq 0$.
- **Assumptions**: discrete case; for continuous, $h$ can be negative (only differences meaningful).
- **Proof/derivation**: Shannon axiomatized entropy via three properties: continuity in $p$, monotonicity in uniform case ($H(\text{uniform on } n) = \log n$), and additivity for independent events ($H(X,Y) = H(X) + H(Y)$ when independent). The unique (up to constant) function satisfying these is $-\sum p \log p$.
- **Interpretation**: average surprise/uncertainty per outcome; the minimum average code length achievable for the source (source coding theorem); measures information content.
- **Example**: Fair coin: $H = -2(0.5 \log_2 0.5) = 1$ bit. Biased coin $p=0.9$: $H \approx 0.469$ bits. English text: $\approx 1$–$1.5$ bits/letter.
- **Applications**: data compression (Huffman/arithmetic coding approach $H$); channel capacity $C = \max I(X;Y)$; feature selection (information gain); clustering; neural network regularization (information bottleneck); anomaly detection.
- **Limitations**: source coding theorem only guarantees achievability asymptotically for iid sources; differential entropy can be negative and is coordinate-dependent; does not capture semantic meaning of information.
- **Related**: eq-bayes-theorem, mf-information-theory, mf-coding-theory.
- **References**: Shannon (1948); Cover & Thomas, *Elements of Information Theory*.
