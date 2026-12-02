---
id: eq-cauchy-schwarz
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Cauchy–Schwarz Inequality"
domain: equations_and_theorems
subdomain: analysis
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Cauchy-Schwarz, inner product, inequality, vectors, analysis]
sources: [Axler "Linear Algebra Done Right", Rudin "Principles of Mathematical Analysis", Steele "The Cauchy-Schwarz Master Class"]
related: [eq-rank-nullity, mf-linear-algebra, mf-information-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_cauchy_schwarz.md
document_type: document
last_reviewed: 2026-11-24
---

# Cauchy–Schwarz Inequality

- **Name**: Cauchy–Schwarz inequality (Cauchy–Bunyakovsky–Schwarz)
- **Formal statement**: For vectors $u, v$ in a real inner product space $(V, \langle \cdot, \cdot \rangle)$:
$$|\langle u, v \rangle| \leq \|u\| \cdot \|v\|$$
where $\|u\| = \sqrt{\langle u, u \rangle}$. In $\mathbb{R}^n$ with standard inner product $\langle u,v\rangle = \sum u_i v_i$:
$$\left(\sum_{i=1}^n u_i v_i\right)^2 \leq \left(\sum_{i=1}^n u_i^2\right)\left(\sum_{i=1}^n v_i^2\right)$$
Also holds for integrals: $\left(\int fg\right)^2 \leq \int f^2 \int g^2$, and for random variables: $(E[XY])^2 \leq E[X^2]E[Y^2]$.
- **Expression**: $|\langle u,v\rangle| \leq \|u\|\,\|v\|$; discrete: $(\sum u_i v_i)^2 \leq (\sum u_i^2)(\sum v_i^2)$.
- **Symbol definitions**: $u, v \in V$ inner product space; $\langle \cdot,\cdot \rangle$ inner product; $\|\cdot\|$ induced norm; $u_i, v_i$ components; $f, g$ integrable functions; $X, Y$ random variables.
- **Preconditions**: inner product space axioms; finite sums/integrals well-defined; $E[X^2], E[Y^2] < \infty$ in probabilistic version.
- **Assumptions**: positive-definiteness of inner product ($\langle u,u\rangle \geq 0$, $=0$ iff $u=0$).
- **Proof/derivation**: For all real $t$, $\|u + tv\|^2 = \langle u+tv, u+tv\rangle = \|u\|^2 + 2t\langle u,v\rangle + t^2\|v\|^2 \geq 0$. This quadratic in $t$ is nonnegative for all $t$ iff discriminant $\leq 0$: $(2\langle u,v\rangle)^2 - 4\|u\|^2\|v\|^2 \leq 0$, i.e., $\langle u,v\rangle^2 \leq \|u\|^2\|v\|^2$. Equality iff $u, v$ linearly dependent.
- **Interpretation**: bounds correlation/covariance — measures how "aligned" two vectors can be; $\cos\theta = \langle u,v\rangle/(\|u\|\|v\|) \in [-1,1]$ defines the angle; equality iff parallel.
- **Example**: $u = (1,2,3)$, $v = (4,5,6)$: $\langle u,v\rangle = 32$, $\|u\|=\sqrt{14}$, $\|v\|=\sqrt{77}$; check $32^2 = 1024 \leq 14 \cdot 77 = 1078$. Probability: for $X,Y$ with variance 1 and correlation $\rho$, $(E[XY])^2 = \rho^2 \leq 1$.
- **Applications**: defining angles/correlation; proving triangle inequality for norms; quantum mechanics (transition probabilities); machine learning (kernel methods, cosine similarity); numerical analysis (error bounds); information theory ($I(X;Y) \leq \sqrt{H(X)H(Y)}$-type bounds); probability bounds (Chebyshev-style).
- **Limitations**: upper bound only — does not determine when equality holds constructively beyond dependence; for infinite-dimensional spaces needs completeness for full generality; does not directly give lower bounds on inner products.
- **Related**: eq-rank-nullity, mf-linear-algebra, mf-information-theory.
- **References**: Cauchy (1821); Bunyakovsky (1859); Schwarz (1885); Steele, *The Cauchy–Schwarz Master Class*.

