---
id: eq-bayes-theorem
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Bayes' Theorem"
domain: equations_and_theorems
subdomain: probability
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Bayes theorem, conditional probability, Bayesian inference, posterior]
sources: [Feller "An Introduction to Probability Theory", Gelman "Bayesian Data Analysis"]
related: [eq-shannon-entropy, mf-bayesian-statistics, mf-probability-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_bayes_theorem.md
document_type: document
last_reviewed: 2026-11-24
---

# Bayes' Theorem

- **Name**: Bayes' Theorem / Bayes' Rule
- **Formal statement**: For events $A, B$ with $P(B) > 0$:
$$P(A \mid B) = \frac{P(B \mid A)\, P(A)}{P(B)}$$
For multiple hypotheses $H_1,\ldots,H_n$ partitioning the space, the denominator expands via total probability: $P(B) = \sum_i P(B \mid H_i) P(H_i)$.
- **Expression**: $P(A \mid B) = \dfrac{P(B \mid A)\,P(A)}{\sum_i P(B \mid H_i)P(H_i)}$.
- **Symbol definitions**: $A, B, H_i$ events; $P$ probability measure; $P(A)$ prior probability of $A$; $P(A \mid B)$ posterior; $P(B \mid A)$ likelihood.
- **Preconditions**: $P(B) > 0$ (evidence has nonzero probability).
- **Assumptions**: standard probability axioms; events measurable.
- **Proof/derivation**: From definition of conditional probability, $P(A \mid B) = P(A \cap B)/P(B)$. By symmetry of intersection, $P(A \cap B) = P(B \mid A)P(A)$. Substitute. For the denominator, partition on hypotheses: $B = \bigcup_i (B \cap H_i)$ disjoint, so $P(B) = \sum_i P(B \mid H_i)P(H_i)$.
- **Interpretation**: formal rule for updating beliefs with evidence — posterior ∝ likelihood × prior. The engine of Bayesian inference: start with prior, observe data (likelihood), obtain posterior.
- **Example**: Disease prevalence $P(D) = 0.01$; test sensitivity $P(+ \mid D) = 0.99$; false positive rate $P(+ \mid \neg D) = 0.05$. Then $P(D \mid +) = \frac{0.99 \cdot 0.01}{0.99 \cdot 0.01 + 0.05 \cdot 0.99} \approx 0.167$ — a positive test only raises probability to ~17%.
- **Applications**: medical diagnosis; spam filtering (naive Bayes); machine learning (Bayesian inference, MAP estimation); scientific reasoning; legal evidence evaluation; A/B testing.
- **Limitations**: sensitive to prior choice when data weak; requires well-specified likelihood; computationally hard for complex models (needs MCMC/variational methods); "base rate fallacy" shows human intuition fails without it.
- **Related**: eq-shannon-entropy, mf-bayesian-statistics, mf-probability-theory.
- **References**: Bayes (1763); Feller, *An Introduction to Probability Theory*; Gelman et al., *Bayesian Data Analysis*.

