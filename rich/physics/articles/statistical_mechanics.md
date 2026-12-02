---
title: "Statistical Mechanics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/statistical_mechanics.md
document_type: document
last_reviewed: 2026-11-30
---
# Statistical Mechanics — Corpus Notes

> **record_id:** PHYS-ART-STATMECH-001
> **record_type:** physics.article
> **topic:** statistical_mechanics
> **subtopic:** ensembles_and_phase_transitions
> **tags:** entropy, partition-function, ising, phase-transition, emergence
> **confidence:** 0.96
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-007]]

## 1. From mechanics to statistics

> **[VERIFIED LAW]** The Boltzmann entropy $S = k_B \ln \Omega$ connects microscopic multiplicity to macroscopic irreversibility. For $N \sim 10^{23}$ particles, $\ln\Omega$ is astronomically large yet $S$ is finite — the logarithm is what makes thermodynamics extensive.

The fundamental postulate: an isolated system in equilibrium is equally likely to be found in any of its $\Omega$ accessible microstates. Everything else — canonical distributions, Boltzmann factors, the second law — follows from this plus counting.

## 2. Ensembles and the partition function

For the canonical ensemble at temperature $T$:

$$Z = \sum_i e^{-\beta E_i}, \qquad \beta = \frac{1}{k_B T}, \qquad F = -k_B T \ln Z$$

$$\langle E \rangle = -\frac{\partial \ln Z}{\partial \beta}, \qquad \langle N \rangle = \frac{1}{\beta}\frac{\partial \ln Z}{\partial \mu}$$

> **[DERIVED]** The Boltzmann factor $e^{-\beta E}$ is not postulated but derived: maximizing $\ln\Omega - \beta(E - \langle E\rangle)$ subject to fixed mean energy yields the canonical distribution. The Lagrange multiplier $\beta$ *is* inverse temperature.

## 3. The Ising model and phase transitions

The 2-D Ising Hamiltonian on a square lattice:

$$H = -J \sum_{\langle ij \rangle} s_i s_j - h \sum_i s_i, \qquad s_i = \pm 1$$

> **[VERIFIED LAW]** Onsager's exact solution (1944) gives a critical temperature $k_B T_c / J = 2/\ln(1+\sqrt{2}) \approx 2.269$ for zero field, with spontaneous magnetization $M \sim (1 - T/T_c)^{1/8}$ below $T_c$ — a *non-mean-field* exponent, proving fluctuations change universality-class physics.

Mean-field (Bragg–Williams) predicts $M \sim (1 - T/T_c)^{1/2}$ and $T_c^{MF} = 4J/k_B$ — wrong exponent, wrong $T_c$, right qualitative picture. This is the canonical example of why "derivation" and "approximation" markers matter: mean-field is a controlled approximation only above the upper critical dimension $d > 4$.

> **[APPROXIMATION]** Mean-field theory neglects correlations; it fails quantitatively in $d \leq 4$ but becomes exact as $d \to \infty$ (or equivalently for infinite-range interactions). Series data: [[cite:PHYS-DS-SERIES-ISING-001]].

## 4. Emergence and universality

> **[CONTESTED]** Whether universality classes are "real" or a convenient coarse-graining is debated philosophically, but the *predictions* are unambiguous: critical exponents are shared across fluids, magnets, and alloys within a class — verified to ~4 significant figures in careful experiments.

> **[OPEN QUESTION]** The foundations of statistical mechanics for *small* systems (nanoscale magnets, single molecules) lack consensus: ensemble inequivalence, negative temperatures in isolated systems, and the definition of temperature for few-particle systems are active research areas, not settled law.

## 5. Decay and kinetics

Radioactive decay follows $N(t) = N_0 e^{-\lambda t}$ with $\lambda = \ln 2 / t_{1/2}$. For decay chains $A \to B \to C$ with $\lambda_A \neq \lambda_B$, Bateman equations give the full time dependence — see [[cite:PHYS-DS-DECAY-001]]–[[cite:PHYS-DS-DECAY-008]] for half-life data spanning 6 hours (Tc-99m) to 14 Gyr (Th-232).

> **[APPROXIMATION]** Exponential decay assumes constant decay probability per unit time — verified to extraordinary precision for fundamental decays, but breakdowns occur in environments that perturb the decay (electron capture depends on atomic charge state; bound-state beta decay in fully ionized atoms).

## 6. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-007]] | PHYS-DS-CONST-007 | physical_constants | Boltzmann constant |
| [[cite:PHYS-DS-DECAY-001]]–[[cite:PHYS-DS-DECAY-008]] | PHYS-DS-DECAY-001..008 | nuclear_physics | decay chains/modes |
| [[cite:PHYS-DS-SERIES-ISING-001]] | PHYS-DS-SERIES-ISING-001 | charts | magnetization curve |
| [[cite:PHYS-ART-THERMO-001]] | PHYS-ART-THERMO-001 | thermodynamics | ensembles |
