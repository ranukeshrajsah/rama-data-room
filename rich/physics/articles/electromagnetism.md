---
title: "Electromagnetism — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/electromagnetism.md
document_type: document
last_reviewed: 2026-11-30
---
# Electromagnetism — Corpus Notes

> **record_id:** PHYS-ART-EM-001
> **record_type:** physics.article
> **topic:** electromagnetism
> **subtopic:** classical_and_circuits
> **tags:** maxwell, circuits, fields, waves, relativity
> **confidence:** 0.98
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-001]], [[cite:PHYS-DS-CONST-004]]

## 1. Maxwell's equations — differential form

In SI units, vacuum:

$$\nabla \cdot \vec{E} = \frac{\rho}{\varepsilon_0}, \qquad \nabla \times \vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

$$\nabla \cdot \vec{B} = 0, \qquad \nabla \times \vec{B} = \mu_0 \vec{J} + \mu_0 \varepsilon_0 \frac{\partial \vec{E}}{\partial t}$$

> **[VERIFIED LAW]** These four equations are among the most precisely confirmed in physics (tests of Coulomb's law to ~$10^{-16}$ relative precision). The displacement-current term $\varepsilon_0 \partial \vec{E}/\partial t$ was Maxwell's key addition; without it charge conservation fails. [[cite:PHYS-DS-CONST-001]], [[cite:PHYS-DS-CONST-008]]

## 2. Integral form and physical content

Gauss's law for electricity: $\oint \vec{E}\cdot d\vec{A} = Q_{\mathrm{enc}}/\varepsilon_0$. For a point charge $Q$ at distance $r$: $|\vec{E}| = Q/(4\pi\varepsilon_0 r^2)$ — Coulomb's law, an inverse-square law.

> **[CONTESTED]** Action-at-a-distance vs field ontology: the equations are identical either way; whether $\vec{E}$ is a "real" entity or a bookkeeping device for source-to-source interaction is interpretational (see [[cite:PHYS-ART-QM-001]] for the parallel measurement problem). No experiment in this corpus distinguishes them.

Faraday's law: $\mathcal{E} = -d\Phi_B/dt$ with $\Phi_B = \int \vec{B}\cdot d\vec{A}$. Lenz's law fixes the sign — induced EMF opposes the change producing it, which is energy conservation in disguise.

## 3. Waves and the speed of light

Taking the curl of Faraday and Ampère–Maxwell gives the wave equation:

$$\nabla^2 \vec{E} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2} = 0, \qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}$$

> **[VERIFIED LAW]** $c = 299\,792\,458\ \mathrm{m\,s^{-1}}$ exactly (SI definition since 1983). EM waves are transverse: $\vec{k} \cdot \vec{E} = 0$ in vacuum.

> **[DERIVED]** Special relativity follows from the constancy of $c$: Lorentz factor $\gamma = 1/\sqrt{1 - v^2/c^2}$, time dilation $\Delta t' = \gamma \Delta t$, length contraction $L' = L/\gamma$. The electromagnetic field transforms as a rank-2 antisymmetric tensor $F^{\mu\nu}$.

## 4. Circuits — RC transient

Series RC driven by step voltage $V_0$:

$$V_C(t) = V_0\left(1 - e^{-t/RC}\right), \qquad I(t) = \frac{V_0}{R} e^{-t/RC}, \qquad \tau = RC$$

> **[APPROXIMATION]** Ideal-RC theory assumes lumped elements: physical size $\ll$ wavelength ($\lambda = c/f$). At $f > \sim 100\ \mathrm{MHz}$ for cm-scale boards, distributed effects dominate and the ODE model fails — a concrete boundary condition for [[cite:PHYS-DS-SERIES-RC-001]] and `circuit_measurements.tsv`.

Bench fixture: $R = 1\ \mathrm{k}\Omega$, $C = 47\ \mu\mathrm{F}$, $V_0 = 5\ \mathrm{V}$, $\tau = 47\ \mathrm{ms}$; schematic `assets/diagrams/rc_circuit.svg`, plot `assets/plots/rc_step_response.png`, apparatus `assets/diagrams/apparatus_flow.svg`.

## 5. RL and RLC circuits

RL step: $I(t) = (V_0/R)(1 - e^{-t/\tau_L})$, $\tau_L = L/R$.

RLC series resonance:

$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad Q = \frac{\omega_0 L}{R} = \frac{1}{R}\sqrt{\frac{L}{C}}, \qquad f_0 = \frac{\omega_0}{2\pi}$$

> **[VERIFIED LAW]** At resonance, impedance is purely resistive ($Z = R$) and current is maximal — the principle of every tuned radio receiver.

> **[APPROXIMATION]** Real inductors have core losses and self-resonant frequency; real capacitors have ESR and dielectric absorption. Component non-ideality limits achievable $Q$ to $10^2$–$10^3$ for practical parts.

## 6. Units and dimensional analysis

electric field $[E] = \mathrm{V\,m^{-1}} = \mathrm{kg\,m\,s^{-3}\,A^{-1}}$; magnetic field $[B] = \mathrm{T} = \mathrm{kg\,s^{-2}\,A^{-1}}$. Dimensional consistency is a cheap parser check: any equation whose two sides differ in dimensions is wrong before any physics is consulted.

## 7. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-001]] | PHYS-DS-CONST-001 | physical_constants | speed of light |
| [[cite:PHYS-DS-CONST-004]] | PHYS-DS-CONST-004 | physical_constants | elementary charge |
| [[cite:PHYS-DS-SERIES-RC-001]] | PHYS-DS-SERIES-RC-001 | charts | RC step series |
| [[cite:PHYS-DS-CIRC-ROW-000]]–[[cite:PHYS-DS-CIRC-ROW-199]] | PHYS-DS-CIRC-ROW-* | circuit_measurement | RC bench log |
| [[cite:PHYS-DS-MAT-001]] | PHYS-DS-MAT-001 | materials | copper resistivity |
