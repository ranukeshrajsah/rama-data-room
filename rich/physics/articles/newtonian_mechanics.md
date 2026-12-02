---
title: "Newtonian Mechanics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/newtonian_mechanics.md
document_type: document
last_reviewed: 2026-11-30
---
# Newtonian Mechanics — Corpus Notes

> **record_id:** PHYS-ART-MECH-001
> **record_type:** physics.article
> **topic:** classical_mechanics
> **subtopic:** newtonian_mechanics
> **tags:** mechanics, newton, lagrangian, projectile, oscillator
> **confidence:** 0.98
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-005]], [[cite:PHYS-DS-CONST-007]]

Working notes on Newtonian mechanics for streaming/rendering tests. Epistemic markers used throughout this corpus:

- `> **[VERIFIED LAW]**` — established, experimentally confirmed result.
- `> **[DERIVED]**` — follows by logical/mathematical derivation from stated axioms.
- `> **[APPROXIMATION]**` — valid in a stated regime only; boundary conditions matter.
- `> **[CONTESTED]**` — interpretation disputed or regime-dependent.
- `> **[OPEN QUESTION]**` — unresolved or beyond current theory.

## 1. Newton's laws and the second law

> **[VERIFIED LAW]** Newton's second law in modern vector form:
>
> $$\vec{F}_{\mathrm{net}} = \frac{d\vec{p}}{dt} = m\vec{a} \quad (\text{for constant } m)$$

For a particle of mass $m$ under net force $\vec{F}$, acceleration is $\vec{a} = \vec{F}/m$. The momentum form $\vec{F} = d\vec{p}/dt$ is the more general statement and remains valid for variable mass systems (rockets, accretion) where $m\vec{a}$ fails. [[cite:PHYS-DS-CONST-005]]

> **[DERIVED]** For constant mass, integrating once gives $\vec{p}(t) = \vec{p}_0 + \int_0^t \vec{F}(t')\,dt'$, and twice gives the trajectory $\vec{r}(t) = \vec{r}_0 + \vec{v}_0 t + \int_0^t (t - t')\,\vec{a}(t')\,dt'$.

## 2. Work, energy, and conservative forces

The work-energy theorem:

$$W = \int \vec{F} \cdot d\vec{r} = \Delta K, \qquad K = \tfrac{1}{2} m v^2$$

A force is conservative iff its curl vanishes, $\nabla \times \vec{F} = 0$, equivalently iff it derives from a scalar potential, $\vec{F} = -\nabla U$. For such forces total mechanical energy $E = K + U$ is conserved.

> **[APPROXIMATION]** Mechanical energy conservation assumes no dissipation. Real collisions, friction, and drag convert mechanical energy to heat; the "loss" is real, not a bookkeeping artifact. Boundary case: rolling without slipping adds rotational kinetic energy $K_{\mathrm{rot}} = \tfrac{1}{2} I \omega^2$, which naive point-mass treatments miss. See benchmark rows [[cite:PHYS-DS-PROJ-001]]–[[cite:PHYS-DS-PROJ-005]] for drag regimes.

## 3. Projectile motion — vacuum vs drag

In vacuum with $\vec{g} = -g\,\hat{y}$ and launch speed $v_0$ at angle $\theta$:

$$x(t) = v_0 \cos\theta\, t, \qquad y(t) = v_0 \sin\theta\, t - \tfrac{1}{2} g t^2$$

Range and time of flight:

$$R = \frac{v_0^2 \sin 2\theta}{g}, \qquad T = \frac{2 v_0 \sin\theta}{g}, \qquad H = \frac{v_0^2 \sin^2\theta}{2g}$$

> **[VERIFIED LAW]** Maximum range in vacuum occurs at $\theta = 45^\circ$ *for flat terrain and no drag*. This is a derived result, not a universal rule.

> **[APPROXIMATION]** With quadratic drag $\vec{F}_d = -\tfrac{1}{2}\rho C_d A |\vec{v}|\vec{v}$, the 45° rule fails: optimal launch angles drop below 45° depending on drag coefficient, and range becomes launch-height dependent. See the drag series [[cite:PHYS-DS-SERIES-PROJ-001]] and the rendered trajectory `assets/plots/projectile_drag.png`.

## 4. Harmonic oscillator

Linear restoring force $F = -kx$ gives:

$$m\ddot{x} + c\dot{x} + kx = 0 \;\Rightarrow\; \omega_0 = \sqrt{\tfrac{k}{m}}, \quad \zeta = \tfrac{c}{2\sqrt{km}}$$

Underdamped solution ($\zeta < 1$):

$$x(t) = A e^{-\gamma t} \cos(\omega_d t + \phi), \qquad \gamma = \zeta\omega_0,\quad \omega_d = \omega_0\sqrt{1-\zeta^2}$$

> **[VERIFIED LAW]** For undamped oscillators, period is amplitude-independent: $T = 2\pi\sqrt{m/k}$ — the basis of pendulum clocks. [[cite:PHYS-DS-HO-001]]

> **[APPROXIMATION]** Real pendulums are anharmonic: the exact period of a simple pendulum is $T = 4\sqrt{L/g}\,K(\sin^2(\theta_0/2))$ with $K$ the complete elliptic integral; the small-angle formula overestimates accuracy at large amplitude (5% error at $\theta_0 \approx 60^\circ$). [[cite:PHYS-DS-HO-002]]

> **[CONTESTED]** Whether macroscopic "quantum" effects in mechanical oscillators (e.g., ground-state cooling to $\langle n \rangle < 1$) count as quantum or classical stochastic phenomena depends on interpretation; the math is agreed, the ontology is not. See quantum treatment [[cite:PHYS-DS-SERIES-QHO-001]].

## 5. Lagrangian and Hamiltonian formulations

> **[DERIVED]** The Euler–Lagrange equations follow from Hamilton's principle $\delta S = 0$ with action $S = \int_{t_1}^{t_2} L\,dt$, $L = T - V$:

$$\frac{d}{dt}\frac{\partial L}{\partial \dot{q}_i} - \frac{\partial L}{\partial q_i} = 0$$

Canonical momentum $p_i = \partial L / \partial \dot{q}_i$, Hamiltonian:

$$H = \sum_i p_i \dot{q}_i - L, \qquad \dot{q}_i = \frac{\partial H}{\partial p_i}, \quad \dot{p}_i = -\frac{\partial H}{\partial q_i}$$

> **[VERIFIED LAW]** Energy conservation $\dot{H} = 0$ holds when $H$ has no explicit time dependence. Time-dependent constraints or potentials break it legitimately — energy is then exchanged with the driving agent.

> **[OPEN QUESTION]** The arrow of time is not derivable from time-symmetric Lagrangian/Hamiltonian mechanics; the resolution (decoherence, coarse-graining, or fundamental asymmetry) remains interpretation-dependent. [[cite:PHYS-ART-QM-001]]

## 6. Rotational dynamics

Torque $\vec{\tau} = \vec{r} \times \vec{F}$, angular momentum $\vec{L} = \vec{r} \times \vec{p}$, and $\vec{\tau} = d\vec{L}/dt$. For rotation about a fixed axis, $L = I\omega$ and $\tau = I\alpha$ with moment of inertia $I = \sum m_i r_i^2$.

> **[APPROXIMATION]** Treating extended bodies as point masses underestimates $I$; for a solid sphere $I = \tfrac{2}{5}MR^2$ vs $MR^2$ for a hoop — a factor-of-2.5 difference in angular response. Rolling-without-slipping problems require coupling translation and rotation via $v = R\omega$.

## 7. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-005]] | PHYS-DS-CONST-005 | physical_constants | electron mass |
| [[cite:PHYS-DS-CONST-007]] | PHYS-DS-CONST-007 | physical_constants | Boltzmann constant |
| [[cite:PHYS-DS-PROJ-001]]–[[cite:PHYS-DS-PROJ-005]] | PHYS-DS-PROJ-001..005 | kinematics | projectile benchmarks |
| [[cite:PHYS-DS-HO-001]] | PHYS-DS-HO-001 | mechanics | undamped oscillator |
| [[cite:PHYS-DS-HO-002]] | PHYS-DS-HO-002 | mechanics | underdamped oscillator |
| [[cite:PHYS-DS-SERIES-PROJ-001]] | PHYS-DS-SERIES-PROJ-001 | charts | drag trajectory series |
| [[cite:PHYS-DS-SERIES-QHO-001]] | PHYS-DS-SERIES-QHO-001 | charts | QHO level series |
| [[cite:PHYS-DS-GRAPH-FBD-001]] | PHYS-DS-GRAPH-FBD-001 | graphs | free-body force graph |
| [[cite:PHYS-ART-QM-001]] | PHYS-ART-QM-001 | quantum_mechanics | interpretational notes |
