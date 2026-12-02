---
id: eq-euler-formula
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Euler's Formula: e^{iθ} = cos θ + i sin θ"
domain: equations_and_theorems
subdomain: complex_analysis
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Euler formula, complex exponentials, trigonometry, Fourier analysis]
sources: [Ahlfors "Complex Analysis", Brown & Churchill "Complex Variables and Applications"]
related: [eq-fundamental-theorem-calculus, mf-complex-analysis, mf-information-theory]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_euler_formula.md
document_type: document
last_reviewed: 2026-11-24
---

# Euler's Formula

- **Name**: Euler's formula (Euler's identity as special case)
- **Formal statement**: For all real $\theta$:
$$e^{i\theta} = \cos\theta + i\sin\theta$$
where $e^{i\theta}$ is defined via the complex exponential series $e^z = \sum_{n=0}^\infty z^n/n!$ evaluated at $z = i\theta$.
- **Expression**: $e^{i\theta} = \cos\theta + i\sin\theta$; special case $\theta = \pi$: $e^{i\pi} + 1 = 0$.
- **Symbol definitions**: $i = \sqrt{-1}$; $\theta \in \mathbb{R}$ angle in radians; $\cos, \sin$ circular functions; $e^z$ complex exponential.
- **Preconditions**: $\theta$ real (extends to complex $z$: $e^{x+iy} = e^x(\cos y + i\sin y)$).
- **Assumptions**: power series convergence for complex exponentials; definition of $i$.
- **Proof/derivation**: Expand $e^{i\theta} = \sum (i\theta)^n/n! = \sum (-1)^k \theta^{2k}/(2k)! + i\sum (-1)^k \theta^{2k+1}/(2k+1)! = \cos\theta + i\sin\theta$, using $i^{2k} = (-1)^k$ and separating even/odd powers — the series for $\cos$ and $\sin$.
- **Interpretation**: unifies exponential and trigonometric functions through complex numbers; points on unit circle parametrized by angle; foundation of Fourier analysis and signal processing.
- **Example**: $\theta = \pi/2$: $e^{i\pi/2} = i$. $\theta = \pi$: $e^{i\pi} = -1$. De Moivre: $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.
- **Applications**: Fourier transform ($e^{-i\omega t}$ basis); AC circuit analysis (impedance $Z = Re^{i\phi}$); quantum mechanics (phase factors $e^{i\phi}$); signal processing (complex exponentials); Euler's method for ODEs is unrelated (named for Leonhard Euler's numerical scheme).
- **Limitations**: requires complex analysis framework; purely real interpretations need care; numerical evaluation of $e^{i\theta}$ for large $\theta$ needs argument reduction.
- **Related**: eq-fundamental-theorem-calculus, mf-complex-analysis, mf-information-theory.
- **References**: Euler (1748, *Introductio in analysin infinitorum*); Ahlfors, *Complex Analysis*.
