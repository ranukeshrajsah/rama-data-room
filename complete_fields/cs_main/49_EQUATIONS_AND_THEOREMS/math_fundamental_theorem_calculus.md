---
id: eq-fundamental-theorem-calculus
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Fundamental Theorem of Calculus"
domain: equations_and_theorems
subdomain: real_analysis
evidence_class: mathematically_proven
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [fundamental theorem of calculus, differentiation, integration, antiderivative]
sources: [Apostol "Mathematical Analysis", Rudin "Principles of Mathematical Analysis", Stewart "Calculus"]
related: [eq-euler-formula, mf-real-analysis, mf-numerical-analysis]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/math_fundamental_theorem_calculus.md
document_type: document
last_reviewed: 2026-11-24
---

# Fundamental Theorem of Calculus

- **Name**: Fundamental Theorem of Calculus (FTC)
- **Formal statement**: (Part 1) If $f$ is continuous on $[a,b]$, then $F(x) = \int_a^x f(t)\,dt$ is differentiable on $(a,b)$ with $F'(x) = f(x)$. (Part 2) If $F$ is an antiderivative of $f$ (i.e., $F' = f$) and $f$ is Riemann integrable on $[a,b]$, then $\int_a^b f(x)\,dx = F(b) - F(a)$.
- **Expression**: $\dfrac{d}{dx}\int_a^x f(t)\,dt = f(x)$; $\displaystyle\int_a^b f(x)\,dx = F(b) - F(a)$ where $F' = f$.
- **Symbol definitions**: $f$ integrable function on $[a,b]$; $F$ antiderivative; $x$ variable of integration limit; $a, b$ bounds.
- **Preconditions**: Part 1: $f$ continuous (or suitably integrable); Part 2: $F$ differentiable with $F' = f$ a.e., $f$ integrable.
- **Assumptions**: Riemann or Lebesgue integrability as appropriate; FTC holds in greater generality (absolute continuity) under Lebesgue theory.
- **Proof/derivation**: Part 1: for $h > 0$, $\frac{F(x+h) - F(x)}{h} = \frac{1}{h}\int_x^{x+h} f(t)dt$. By continuity of $f$, the average value over $[x, x+h]$ approaches $f(x)$ as $h \to 0$ (mean value theorem for integrals / squeeze argument). Part 2: apply Part 1 to $F(x) = \int_a^x f$; since antiderivatives differ by constants, $\int_a^b f = F(b) - F(a)$.
- **Interpretation**: differentiation and integration are inverse operations — the deepest connection in elementary analysis. Integration "undoes" differentiation and vice versa; areas under curves computable via antiderivatives.
- **Example**: $\int_0^1 x^2 dx = [x^3/3]_0^1 = 1/3$. Part 1 example: $F(x) = \int_0^x \sin t\, dt = 1 - \cos x$, $F'(x) = \sin x$.
- **Applications**: evaluating definite integrals in physics/engineering; fundamental theorem justifies Newton–Leibniz formula used throughout science; basis of ODE theory ($y' = f$ solutions via integration); numerical quadrature error analysis; probability (CDF = integral of PDF).
- **Limitations**: requires integrability — not all derivatives have elementary antiderivatives (e.g., $e^{-x^2}$, $\sin x / x$); FTC in Riemann setting needs care with discontinuities; does not give the antiderivative — only relates it to the integral.
- **Related**: eq-euler-formula, mf-real-analysis, mf-numerical-analysis.
- **References**: Newton/Leibniz (17th c.); Apostol, *Mathematical Analysis*; Rudin, *Principles of Mathematical Analysis*.

