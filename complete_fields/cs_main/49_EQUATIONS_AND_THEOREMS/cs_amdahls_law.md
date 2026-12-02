---
id: eq-amdahls-law
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "Amdahl's Law"
domain: equations_and_theorems
subdomain: parallel-computing
evidence_class: mathematical_derivation
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [Amdahl law, parallel speedup, serial fraction, scalability]
sources: [Amdahl 1967, Hennessy-Patterson "Computer Architecture"]
related: [eq-big-o-definition, eq-master-theorem]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_amdahls_law.md
document_type: document
last_reviewed: 2026-11-24
---

# Amdahl's Law

- **Name**: Amdahl's Law (Amdahl's argument)
- **Formal statement**: If a fraction $p$ of a computation is perfectly parallelizable and the remaining fraction $1-p$ is serial, then the maximum speedup from parallelizing across $N$ processors is $S(N) \le \frac{1}{(1-p) + p/N}$.
- **Expression**: $S(N) = \frac{T_1}{T_N} \le \frac{1}{(1-p) + \frac{p}{N}}$; as $N \to \infty$, $S \to \frac{1}{1-p}$.
- **Symbol definitions**: $p$ = parallelizable fraction of runtime; $1-p$ = serial fraction; $N$ = number of processors; $T_1$ = single-processor time; $T_N$ = $N$-processor time; $S(N)$ = speedup.
- **Preconditions**: Perfect parallelization of the parallel portion; negligible overhead; $p$ measured on the baseline single-processor run.
- **Assumptions**: The serial portion cannot be parallelized; communication/overhead is negligible or ignored.
- **Proof/derivation**: $T_1 = T_{serial} + T_{parallel}$. On $N$ processors: $T_N = T_{serial} + T_{parallel}/N$. Speedup $S = T_1/T_N = (T_s + T_p)/(T_s + T_p/N)$. Divide numerator and denominator by $T_1$: with $p = T_p/T_1$, $S = 1/((1-p) + p/N)$. As $N\to\infty$, $p/N \to 0$, so $S \to 1/(1-p)$.
- **Interpretation**: Even small serial fractions cap achievable speedup — 10% serial code limits speedup to 10× regardless of processor count. Amdahl's law explains why adding cores yields diminishing returns and why identifying serial bottlenecks matters.
- **Example**: If 95% of a program parallelizes, max speedup = $1/0.05 = 20×$ — even infinite cores give only 20×. If 99% parallelizes, max is 100×. This is why "embarrassingly parallel" workloads (p≈1) scale well but real programs (p≈0.9) don't.
- **Applications**: Parallel algorithm design (minimize serial fraction); performance engineering (profile to find serial bottlenecks); hardware design (why multicore scaling saturates); cost-benefit analysis of parallelization effort.
- **Limitations**: Assumes perfect parallelization and zero overhead — real systems have communication costs, load imbalance, and imperfect scaling (Gustafson's law addresses the fixed-time variant). $p$ is workload-dependent and may change with scale.
- **Related**: eq-big-o-definition, eq-master-theorem, cs-hierarchy-theorems.
- **References**: Amdahl (1967) "Validity of the single processor approach"; Hennessy & Patterson, *Computer Architecture*; Gustafson (1988) "Reevaluating Amdahl's law".
