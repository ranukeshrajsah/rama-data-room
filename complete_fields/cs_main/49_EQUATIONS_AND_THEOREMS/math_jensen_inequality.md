---
id: eq-jensen-inequality
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Jensen's Inequality"
domain: equations_and_theorems
subdomain: analysis
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Jensen inequality, convexity, expectation, probability]
sources: [Boyd & Vandenberghe "Convex Optimization", Cover & Thomas "Elements of Information Theory", Steele "The Cauchy-Schwarz Master Class"]
related: [eq-cauchy-schwarz, mf-probability-theory, mf-optimization-convex]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_jensen_inequality.md
document_type: document
last_reviewed: 2026-11-24
---

# Jensen's Inequality

- **Name**: Jensen's inequality
- **Formal statement**: Let $\varphi$ be a convex function and $X$ an integrable random variable. Then:
$$\varphi(E[X]) \leq E[\varphi(X)]$$
If $\varphi$ is strictly convex, equality holds iff $X$ is almost surely constant. For concave $\varphi$, the inequality reverses: $\varphi(E[X]) \geq E[\varphi(X)]$.
- **Expression**: $\varphi\!\left(\mathbb{E}[X]\right) \leq \mathbb{E}[\varphi(X)]$ for convex $\varphi$; discrete form: $\varphi\!\left(\sum_i p_i x_i\right) \leq \sum_i p_i \varphi(x_i)$.
- **Symbol definitions**: $\varphi$ convex function on interval containing range of $X$; $X$ random variable with $E|X|, E|\varphi(X)| < \infty$; $p_i$ probabilities, $\sum p_i = 1$.
- **Preconditions**: $\varphi$ convex; expectations exist (integrability).
- **Assumptions**: $\varphi$ defined on convex domain; Jensen extends to conditional expectations: $\varphi(E[X \mid \mathcal{F}]) \leq E[\varphi(X) \mid \mathcal{F}]$.
- **Proof/derivation**: Discrete case: convexity gives $\varphi(x_i) \geq \varphi(\mu) + s(x_i - \mu)$ for a subgradient $s$ at $\mu = \sum p_i x_i$. Multiply by $p_i$ and sum: $\sum p_i \varphi(x_i) \geq \varphi(\mu) + s\sum p_i(x_i - \mu) = \varphi(\mu)$ since $\sum p_i(x_i - \mu) = 0$. Continuous case by approximation/Riemann sums.
- **Interpretation**: averaging before vs. after a convex transformation — convex functions "reward" spread: $E[\varphi(X)] \geq \varphi(E[X])$; the gap measures variability (e.g., $\varphi = x^2$ gives $\text{Var}(X) \geq 0$).
- **Example**: $\varphi(x) = x^2$ convex: $E[X^2] \geq (E[X])^2$ — i.e., $\text{Var}(X) \geq 0$. $\varphi(x) = e^x$: $E[e^X] \geq e^{E[X]}$ — basis for Chernoff bounds. $\varphi(x) = -\log x$ convex on $x>0$: $-E[\log X] \geq -\log E[X]$, i.e., $E[\log X] \leq \log E[X]$ (AM-GM connection).
- **Applications**: deriving variance lower bounds; Chernoff/Hoeffding concentration inequalities; proving AM–GM inequality; information theory (concavity of entropy, $H(X) \leq \log|\mathcal{X}|$); optimization (Jensen gap in variational inference); economics (expected utility).
- **Limitations**: bound can be loose when $\varphi$ nearly linear or $X$ concentrated; requires convexity — fails for non-convex transformations; does not give the magnitude of gap without more information.
- **Related**: eq-cauchy-schwarz, mf-probability-theory, mf-optimization-convex.
- **References**: Jensen (1906); Boyd & Vandenberghe, *Convex Optimization* (Appendix B); Steele, *The Cauchy-Schwarz Master Class*.
