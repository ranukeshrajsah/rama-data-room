---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.7
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "3,094 (this installment, wc -w; cumulative ~36,110)"
completion_status: "IN PROGRESS — Installment 8 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01; Part 4 toolkit; Parts 5–7 §7.1 (Inst-04–07)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49"
mathematical_requirements: "Nonholonomic constraints (Chetaev), minimal coupling, averaging methods, separatrix structure, Dirac–Bergmann"
experimental_requirements: None assumed
primary_sources: "Chetaev; Dirac (1950); Ostrogradsky (1850); Poincaré (1892–99); Liouville (1849/1855); Lagrange (1788)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.7
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      3,094 (this installment, wc -w; cumulative ~36,110)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01; Part 4 toolkit; Parts 5–7 §7.1 (Inst-04–07)
PRIMARY SUBJECTS:       Constrained systems as phenomena (rolling, charged particle, EM gauge), perturbation phenomena (secular terms, adiabatic invariants, resonances, averaging), integrable-system phenomena (Toda, monodromy), singular/degenerate systems
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Nonholonomic constraints (Chetaev), minimal coupling, averaging methods, separatrix structure, Dirac–Bergmann
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Chetaev; Dirac (1950); Ostrogradsky (1850); Poincaré (1892–99); Liouville (1849/1855); Lagrange (1788)
SECONDARY SOURCES:      Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Sudarshan–Mukunda (1974); Abraham–Marsden (1978); Marsden–Ratiu (1999); Lichtenberg–Lieberman (1992); Guckenheimer–Holmes (1983); Drazin (1992); Littlejohn (2004); Cushman–Bates (1997); Mishchenko–Fomenko (1978); Whittaker (1937); Hand–Finch (1998)
KNOWN LIMITATIONS:      Installments 9+ pending; Part 7 now complete; Parts 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-09.md (Part 8 Experimental Foundations + Part 9 Applications)
```

**Installment:** 08 · **Parts covered:** Part 7 §§7.2–7.5 COMPLETE (constrained systems as phenomena; perturbation phenomena; integrable system phenomena; singular/degenerate systems) — **Part 7 now complete** — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (concluded)

*Inst-07 covered §7.1 (canonical integrable systems). This installment completes Part 7 with §§7.2–7.5.*

## 7.2 Constrained systems as phenomena

### 7.2.1 Bead on wire; particle on sphere; rolling without slipping

- **Bead on wire:** a bead constrained to a curve/wire — the simplest holonomic constraint; the constraint force is whatever keeps the bead on the wire, found via Lagrange multiplier (§5.2.2) (Level A; src: [D02-B21]).
- **Particle on sphere:** constraint $x^2+y^2+z^2=R^2$; spherical coordinates $(\theta,\varphi)$ are the natural minimal coordinates; the Lagrangian is $L=\tfrac12 mR^2(\dot\theta^2+\sin^2\theta\,\dot\varphi^2)-V(\theta,\varphi)$ — a 2-DOF system on $S^2$ (Level A; src: [D02-B21]).
- **Rolling without slipping:** the paradigm *nonholonomic* constraint — $v_{\rm contact}=0$ relates velocities without restricting configurations; a sphere or disk rolling on a plane has fewer effective DOF in velocity space than configuration space suggests. The Chetaev equations (§5.2.3) apply: the constraint forces do no work in virtual displacements consistent with rolling (Level A; src: [D02-B21]; [D02-B29]). Rolling problems are the classic arena where the Chetaev/vakonomic distinction matters physically (§3.6.4): the Chetaev equations describe *physical* rolling, the vakonomic equations a different (unphysical-for-rolling) system (Level C; src: [D02-B29]; flag carried).

### 7.2.2 Charged particle in magnetic field: minimal coupling, gauge freedom, guiding center

A charge $q$ in magnetic field $\mathbf{B}=\nabla\times\mathbf{A}$ is described by the **minimal-coupling Lagrangian**
$$L=\tfrac12 m\dot{\mathbf{r}}^2+\frac{q}{c}\,\mathbf{A}(\mathbf{r})\cdot\dot{\mathbf{r}}-q\phi(\mathbf{r}),$$
(SI units drop the $c$: $L=\tfrac12 m\dot{\mathbf{r}}^2+q\mathbf{A}\cdot\dot{\mathbf{r}}-q\phi$). The canonical momentum $\mathbf{p}=m\dot{\mathbf{r}}+q\mathbf{A}$ differs from kinetic momentum $m\dot{\mathbf{r}}$ by the field term — the gauge potential enters the mechanics directly (Level A; src: [D02-B21]; → D11).

**Gauge freedom.** Under $\mathbf{A}\mapsto\mathbf{A}+\nabla\chi$, $L\to L+q\,d\chi/dt$ — a total time derivative (§5.2.4), so the equations of motion are unchanged. Different gauges give different canonical momenta but the same physics — the mechanical avatar of electromagnetic gauge invariance (Level A; src: [D02-B21]; → D11).

**Uniform B field — guiding center.** For $\mathbf{B}=B\hat{\mathbf{z}}$, $\mathbf{A}=\tfrac12 B(-y,x,0)$ (symmetric gauge), the motion decomposes into circular **gyro-motion** at the cyclotron frequency $\omega_c=qB/m$ plus a drift of the orbit's center — the **guiding center** — which moves with $\mathbf{E}\times\mathbf{B}$ drift $\mathbf{v}_d=\mathbf{E}\times\mathbf{B}/B^2$ when an electric field is present (Level A; src: [D02-B21]; [D02-B22]). The guiding-center reduction is a canonical perturbation/Routhian reduction — the fast gyromotion is averaged out, leaving slow drift dynamics (Level A; src: [D02-B22]; [D02-B43]; → plasma physics D27 boundary).

**Worked check.** Electron ($m=9.11\times10^{-31}\,\mathrm{kg}$, $q=-1.60\times10^{-19}\,\mathrm{C}$) in $B=1.00\,\mathrm{T}$: $\omega_c=|q|B/m=1.76\times10^{11}\,\mathrm{rad/s}$ (cyclotron frequency $f_c=\omega_c/2\pi=28.0\,\mathrm{GHz}$) — the basis of electron cyclotron resonance and magnetic confinement (Level A; src: [D02-B21]; → D27/D11).

### 7.2.3 Electromagnetic field as constraint/gauge system (preview → D11)

The electromagnetic field itself is a gauge field: the vector potential's gauge freedom (§7.2.2) is the finite-dimensional shadow of the gauge-field redundancy that dominates quantum field theory (→ D21). In Hamiltonian form, electromagnetism is a *singular* Lagrangian system — the Dirac constraint $\nabla\cdot\mathbf{E}=\rho$ (Gauss's law) is a first-class constraint generating gauge transformations $\mathbf{A}\mapsto\mathbf{A}+\nabla\chi$, $\phi\mapsto\phi-\partial_t\chi$ (Level A; src: [D02-B10]; [D02-B11]; → D11/D21). The mechanical charged particle (§7.2.2) is the matter sector; the field sector is the constrained Hamiltonian system par excellence (Level A; src: [D02-B10]; [D02-B11]).

### 7.2.4 Nonholonomic systems: rolling, skating, wheeled vehicles

Nonholonomic mechanics governs systems with velocity constraints that don't integrate to configuration restrictions: rolling without slipping (§7.2.1), ice skating (blade constrains lateral velocity but not forward), wheeled vehicles (no sideways slip at wheels), and Chaplygin's sleigh — the classic nonholonomic examples (Level A; src: [D02-B21]; [D02-B29]; [D02-B22]).

The Chetaev equations (§5.2.3) give the correct equations for ideal constraints (constraint forces perpendicular to allowed virtual displacements). The physics is subtle: nonholonomic systems are *not* Hamiltonian — no symplectic structure survives on the constraint distribution, Liouville's theorem fails (phase volume is not preserved), and energy conservation holds only because ideal constraints do no work (Level A; src: [D02-B29]; [D02-B31]). This makes nonholonomic mechanics a frontier where the standard machinery partially fails — the subject of active research (§12.1.5) (Level A; src: [D02-B29]; → D49 boundary).

### 7.2.5 Constraints in relativity (preview → D17)

In relativistic mechanics the mass-shell condition $p^\mu p_\mu=-m^2c^2$ is a first-class constraint; the world-line action $S=-mc\int ds$ is reparametrization-invariant, making the Lagrangian singular — the Dirac constraint formalism applies directly (Level A; src: → D17; [D02-B10]). Constraints in relativity are thus the constrained-dynamics framework of §6.5 applied to spacetime — the classical root of gauge gravity (Level A; src: → D17/D21).

## 7.3 Perturbation phenomena

### 7.3.1 Weakly perturbed oscillator: secular terms, frequency shifts

A weakly perturbed oscillator $H=H_0+\\varepsilon H_1$ develops **secular terms** — corrections growing linearly in time — and **frequency shifts** $\omega=\omega_0+\varepsilon\omega_1+\cdots$ computed by canonical perturbation theory (§10.1) or averaging (§10.4.2). The Duffing oscillator $H=p^2/2m+\tfrac12 m\omega_0^2x^2+\tfrac14\alpha x^4$ has frequency shift $\omega\approx\omega_0(1+\frac{3\alpha A^2}{8m\omega_0^2})$ — amplitude-dependent, the seed of nonlinear resonance (Level A; src: [D02-B22]; [D02-B35]; [D02-B43]). Secular terms signal the failure of naive perturbation and require resummation or canonical normalization (Level A; src: [D02-B18]; [D02-B43]).

### 7.3.2 Adiabatic invariants: pendulum with slowly varying length; magnetic moment

When a parameter varies slowly compared to the orbital period, the **action variables** $I_j$ are adiabatic invariants (§5.8.5, Born–Einstein 1916). Two canonical examples:

- **Pendulum with slowly varying length $\ell(t)$:** $I=E/\omega$ conserved with $\omega=\sqrt{g/\ell}$, so $E\propto\omega\propto\ell^{-1/2}$ — shortening the pendulum *raises* the energy (pumping a swing). For $\ell$ from $1.00\,\mathrm{m}$ to $0.50\,\mathrm{m}$, $\omega$ increases by $\sqrt{2}$ and $E$ by $\sqrt{2}\approx1.41$ — a 41% energy gain (Level A; src: [D02-B22]; [D02-B46]).
- **Magnetic moment** $\mu=mv_\perp^2/(2B)$: conserved in slowly varying $B$ — the basis of magnetic-mirror confinement and the Van Allen belts (Level A; src: [D02-B22]; → D27).

The adiabatic invariant is *not* exact — exponentially small violations remain (Level A; src: [D02-B46]); it is the classical analogue of quantum adiabatic theorem (→ D20) (Level A; src: [D02-B22]).

### 7.3.3 Resonances and separatrix crossing (foundations; chaos → D49)

When $\mathbf{k}\cdot\boldsymbol{\omega}=0$ (§5.8.4), the perturbation can pump energy secularly — **resonance**. Separatrices (boundaries between libration and rotation, or between different resonance islands) are where adiabatic invariance fails most dramatically: orbits crossing a separatrix suffer $O(\sqrt{\varepsilon})$ jumps in action — the mechanism of chaotic transport in celestial mechanics and plasma physics (Level A; src: [D02-B35]; [D02-B13]; → D49). The Melnikov method (§10.4.6) detects separatrix splitting under perturbation — the analytical signature of chaos (Level A; src: [D02-B36]; → D49).

### 7.3.4 Celestial mechanics: secular perturbations, lunar theory

Celestial mechanics is the historical home of perturbation theory: the Moon's motion is a perturbed Kepler problem (Earth's oblateness, solar perturbation), solved by **secular perturbation theory** — averaging over fast orbital angles to get slow evolution of orbital elements (Level A; src: [D02-B13]; [D02-B34]). Lunar theory (Euler, Clairaut, Laplace, Delaunay, Brown) developed the methods: numerical integration, analytical perturbation series, and eventually KAM-type results explaining the Solar System's stability (Level A; src: [D02-B13]; [D02-B49]). The methods developed here (§10.1, §10.4) are exactly those used — D02 owns the general machinery, D31 owns the celestial applications (Level A; src: [D02-B13]; → D31).

### 7.3.5 Averaging: van der Pol-type systems (foundations; nonlinear dynamics → D49)

The **method of averaging** (§3.5.3) replaces rapidly oscillating terms by their mean over the fast period — the workhorse of nonlinear oscillations. The **van der Pol oscillator** $\ddot x+\varepsilon(1-x^2)\dot x+x=0$ has a stable limit cycle obtained by averaging: the amplitude equation $\dot A=\frac{\varepsilon}{2}A(1-A^2/4)$ gives $A\to2$ — the famous relaxation-oscillation result (Level A; src: [D02-B35]; [D02-B36]; [D02-B37]). Averaging is the simplest instance of multiple-timescale analysis — the general theory is in §10.4.2 (Level A; src: [D02-B36]).

## 7.4 Integrable system phenomena

### 7.4.1 Harmonic oscillator lattice: normal modes, phonons preview (→ D27)

A lattice of coupled oscillators (atoms in a crystal, masses on springs) has normal modes labeled by wavevector $\mathbf{k}$ — the **phonon** dispersion $\omega(\mathbf{k})$ is the classical normal-mode spectrum; quantization gives phonons (→ D27) (Level A; src: [D02-B21]; [D02-B22]). The lattice is integrable (it's a quadratic Hamiltonian) — a rare exactly-solvable many-body system (Level A; src: [D02-B22]).

### 7.4.2 Kepler problem degeneracy and hidden symmetry (Runge–Lenz vector)

The Kepler problem's extra integrability comes from the **Runge–Lenz vector** $\mathbf{A}=\mathbf{p}\times\mathbf{L}/(m)-GMm\,\hat{\mathbf{r}}$ (or equivalent), conserved for the $1/r$ potential — it points along the orbit's periapsis with magnitude $GMme$ (Level A; src: [D02-B23]; [D02-B40]). The five integrals $(E,\mathbf{L},\mathbf{A})$ generate $SO(4)$ symmetry — the hidden symmetry behind the closed ellipses and the $n^2$ degeneracy of hydrogen energy levels in the old quantum theory (→ D20) (Level A; src: [D02-B23]; [D02-B40]).

### 7.4.3 Rigid body integrability (Euler, Lagrange cases)

The rigid body has two integrable cases: **Euler top** (force-free, §7.1.5) and **Lagrange top** (symmetric body in gravity, §7.1.5). The general asymmetric top in gravity is *nonintegrable* — its phase space shows chaotic regions (Level A; src: [D02-B22]; [D02-B29]; → D49). The Kovalevskaya top is a third integrable case discovered in 1889 — a rare exactly-solvable asymmetric system (Level A; src: [D02-B29]; → D49 boundary).

### 7.4.4 Toda lattice intro (integrable nonlinear system; solitons → D49)

The **Toda lattice** — masses connected by exponential springs $V=\sum e^{-(q_{i+1}-q_i)}$ — is an integrable *nonlinear* lattice: it has $N$ independent integrals of motion (Lax pairs, §10.3.5), supports soliton solutions, and is the paradigm of integrable nonlinear systems bridging mechanics and soliton theory (Level A; src: [D02-B41]; [D02-B36]; → D49). Its integrability is *not* from harmonic decoupling — it's a genuinely nonlinear phenomenon, the starting point of modern integrable-systems theory (Level A; src: [D02-B41]).

### 7.4.5 Monodromy and focus-focus singularities (advanced)

**Monodromy** (§5.8.6) is the obstruction to global action–angle variables: analytic continuation of angle variables around a singular torus can shift them by constants — the spherical pendulum and certain integrable systems exhibit this (Level A; src: [D02-B40]; Littlejohn 2004 [D02-B46]). **Focus-focus singularities** are the local model of monodromy — a pinched torus where two cycles collapse; the quantum manifestation is lattice defects in spectra (Level A; src: [D02-B46]; → D20 for the quantum signature). These are the global obstructions that make integrable systems richer than the local action–angle picture suggests (Level A; src: [D02-B40]; [D02-B46]).

## 7.5 Singular/degenerate systems

### 7.5.1 Singular Lagrangians: examples, Ostrogradsky instability

Singular Lagrangians ($\det W=0$) arise whenever velocities are constrained or gauge-redundant: the relativistic particle ($L=-mc\sqrt{-\dot x^\mu\dot x_\mu}$), the electromagnetic field, Chern–Simons mechanics, and higher-derivative theories (Level A; src: [D02-B10]; [D02-B11]). The danger is **Ostrogradsky instability** (§3.6.1): higher-derivative $L$'s give unbounded Hamiltonians — the reason Ostrogradsky ghosts are pathologies, not physics (Level A; src: [D02-B7]).

### 7.5.2 Dirac–Bergmann algorithm applications: electromagnetism, gravity (preview)

The Dirac–Bergmann algorithm (§6.5.1) applied to:
- **Electromagnetism:** yields Gauss's law as a first-class constraint, gauge freedom $\mathbf{A}\mapsto\mathbf{A}+\nabla\chi$ as gauge orbits, and the physical phase space as transverse fields modulo gauge — the rigorous Hamiltonian formulation of QED's classical limit (Level A; src: [D02-B10]; [D02-B11]; → D11/D21).
- **Gravity (ADM):** the Hamiltonian and diffeomorphism constraints are first-class; physical states are gauge-invariant — the starting point of canonical quantum gravity (→ D17; Level A; src: [D02-B10]; [D02-B11]).
- **Yang–Mills:** nonabelian gauge fields have the same structure with structure-constant complications (→ D21; Level A; src: [D02-B11]).

### 7.5.3 Gauge systems: electromagnetism, Yang–Mills preview (→ D21)

Gauge systems are singular Lagrangians whose constraints generate gauge transformations — redundancies in the description, not physical restrictions. The mechanical template is the charged particle (§7.2.2); the field-theoretic versions are electromagnetism and Yang–Mills (→ D21) (Level A; src: [D02-B10]; [D02-B11]; [D02-B9]). The Dirac–Bergmann machinery developed in §6.5 is *the* tool for all of them (Level A; src: [D02-B10]; [D02-B11]).

### 7.5.4 Reduction to physical degrees of freedom

The end product of constraint analysis is the **reduced phase space** — the quotient of the constraint surface by gauge orbits — whose dimension counts only physical degrees of freedom ($2n-2m_1-m_2$, §3.6.4). For electromagnetism this is the space of transverse gauge-invariant fields; for gravity, superspace modulo diffeomorphisms; for the relativistic particle, the mass-shell quotient (Level A; src: [D02-B10]; [D02-B31]; [D02-B32]). Reduction is where "redundant description" becomes "physical dynamics" — the conceptual core of gauge theory (Level A; src: [D02-B31]; [D02-B32]; → D21).

---

## Worked Example 7.2 — Charged particle in uniform B: guiding-center drift

We compute the guiding-center drift velocity for an electron in crossed E and B fields — the worked application of minimal coupling and averaging.

**System.** Electron ($q=-e=-1.602\times10^{-19}\,\mathrm{C}$, $m=9.109\times10^{-31}\,\mathrm{kg}$) in uniform $\mathbf{B}=B\hat{\mathbf{z}}$ with $B=0.500\,\mathrm{T}$ and perpendicular electric field $\mathbf{E}=E\hat{\mathbf{x}}$ with $E=1000\,\mathrm{V/m}=1000\,\mathrm{N/C}$.

**Cyclotron motion.** $\omega_c=|q|B/m=(1.602\times10^{-19})(0.500)/(9.109\times10^{-31})=8.79\times10^{10}\,\mathrm{rad/s}$; $f_c=\omega_c/(2\pi)=14.0\,\mathrm{GHz}$; gyroradius for thermal speed $v_\perp=10^6\,\mathrm{m/s}$: $r_L=v_\perp/\omega_c=1.14\times10^{-5}\,\mathrm{m}=11.4\,\mu\mathrm{m}$.

**Guiding-center drift.** The $\mathbf{E}\times\mathbf{B}$ drift is
$$\mathbf{v}_d=\frac{\mathbf{E}\times\mathbf{B}}{B^2}=\frac{(1000\,\hat x)\times(0.500\,\hat z)}{0.25}=\frac{1000\times0.500\,(\hat x\times\hat z)}{0.25}=\frac{500\,(-\hat y)}{0.25}=-2000\,\hat y\ \mathrm{m/s}.$$
So the guiding center drifts in $-\hat y$ at $2.00\,\mathrm{km/s}$ — independent of charge sign and mass (a remarkable result: all species drift together, which is why $E\times B$ drift doesn't separate plasma species) (Level A; src: [D02-B21]; [D02-B22]; → D27).

**Derivation sketch.** In the drift frame moving at $\mathbf{v}_d$, the electric field transforms to $\mathbf{E}'=\mathbf{E}+\mathbf{v}_d\times\mathbf{B}=0$ (nonrelativistic field transformation), leaving pure $B$ — circular gyro-motion about a stationary guiding center. The drift is found by averaging the Lorentz force over the gyro-period — the averaging method of §7.3.5 applied to the fast cyclotron motion (Level A; src: [D02-B22]; [D02-B43]).

**Unit check.** $[\mathbf{E}\times\mathbf{B}/B^2]=\mathrm{(V/m)(T)}/\mathrm{T^2}=\mathrm{V/(m\cdot T)}=\mathrm{(J/C)/(m\cdot kg/(C\cdot s))}=\mathrm{(kg\,m^2/s^2/C)\cdot(C\,s)/(m\,kg)\cdot(1/m)}$... cleaner: $E/B$ has units of velocity ($\mathrm{V/m}/\mathrm{T}=(\mathrm{N/C})/(\mathrm{kg/(C\,s)})=\mathrm{N\,s/kg=m/s}$ ✓). $v_d=E/B\sin\theta=1000/0.500=2000\,\mathrm{m/s}$ for perpendicular fields ✓.

---

## Figure 7.2 — Schematic: separatrix crossing and resonance overlap

**Description for the plate/figure file.** A two-panel phase-space figure. *Left panel:* a pendulum's phase portrait ($\varphi$–$p_\varphi$ cylinder) showing libration islands (closed curves around stable equilibria), the separatrix (bold curve through the saddle), and rotation curves above/below; arrows show a trajectory slowly drifting across the separatrix under weak perturbation, with the action $I$ jumping by $O(\sqrt{\varepsilon})$ at crossing. *Right panel:* resonance overlap — two adjacent resonance islands in action space whose widths grow with perturbation strength $\varepsilon$ until they merge; caption: Chirikov overlap criterion, the standard route to global chaos (→ D49). Intended to connect the adiabatic-invariant failure (§7.3.3) with the onset of chaos — the boundary between Part 7's perturbation phenomena and D49's chaos theory.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-08.md (Part 7 §§7.2–7.5 — Part 7 COMPLETE)
VERSION:              1.7
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 7 §7.2 Constrained systems as phenomena — bead on wire,
      particle on sphere, rolling without slipping (nonholonomic);
      charged particle in B field (minimal coupling L, canonical vs
      kinetic momentum, gauge freedom A→A+∇χ, guiding-center drift
      v_d=E×B/B², cyclotron frequency ω_c=qB/m); EM as constraint/
      gauge system (Gauss constraint, →D11/D21); nonholonomic
      rolling/skating/vehicles (Chetaev vs vakonomic flag);
      relativity constraints preview (mass-shell, →D17)
  Part 7 §7.3 Perturbation phenomena — weakly perturbed oscillator
      (Duffing frequency shift), secular terms; adiabatic invariants
      (pendulum length E∝ω∝ℓ^(-1/2), magnetic moment μ=mv_⊥²/2B);
      resonances & separatrix crossing (Melnikov →D49); celestial
      secular perturbations/lunar theory (→D31); averaging
      (van der Pol limit cycle A→2)
  Part 7 §7.4 Integrable system phenomena — oscillator lattice/
      phonons (→D27); Kepler degeneracy & Runge–Lenz vector (hidden
      SO(4), →D20); rigid-body integrability (Euler, Lagrange,
      Kovalevskaya cases); Toda lattice (integrable nonlinear,
      solitons →D49); monodromy & focus-focus singularities
  Part 7 §7.5 Singular/degenerate systems — singular Lagrangians
      (relativistic particle, EM, Chern–Simons, higher-derivative);
      Ostrogradsky instability; Dirac–Bergmann applications (EM,
      GR/ADM, Yang–Mills); gauge systems; reduction to physical DOF —
      PART 7 NOW COMPLETE
REMAINING SECTIONS:    Part 8 (Experimental Foundations), Part 9
                       (Applications & Technology), Part 10 (Advanced
                       & Specialized), Parts 11–15 per TOC.
APPROXIMATE WORD COUNT: ~36,110 cumulative (~50% of 75,000 target)
SOURCES CONSULTED:     Dirac 1950/1964; Ostrogradsky 1850; Chetaev
                       (via Sudarshan–Mukunda 1974); Poincaré 1892–99;
                       Liouville 1849/1855; Lagrange 1788; Noether
                       1918; KAM originals; Hori 1966; Deprit 1969;
                       Whittaker 1937; Goldstein–Poole–Safko 2002;
                       Landau–Lifshitz 1976; Arnold 1989;
                       Abraham–Marsden 1978; Marsden–Ratiu 1999;
                       Sudarshan–Mukunda 1974; Lichtenberg–Lieberman
                       1992; Guckenheimer–Holmes 1983; Drazin 1992;
                       Strogatz 2015; Littlejohn 2004; Cushman–Bates
                       1997; Mishchenko–Fomenko 1978; McDuff–Salamon
                       1998; Hand–Finch 1998; plan/BIBLIOGRAPHY.md
                       [D02-B1–B55]
EQUATIONS DOCUMENTED:  minimal-coupling Lagrangian L=½mv̇²+qA·v̇−qφ;
                       canonical momentum p=mv+qA; gauge transform
                       A→A+∇χ ⇒ L→L+qdχ/dt; cyclotron frequency
                       ω_c=qB/m; guiding-center drift v_d=E×B/B²;
                       adiabatic pendulum E∝ω∝ℓ^(−1/2); magnetic
                       moment μ=mv_⊥²/(2B); Duffing frequency shift
                       ω≈ω₀(1+3αA²/(8mω₀²)); Runge–Lenz vector
                       A=p×L/m−GMm r̂; sleeping-top ω₃²>4Mgl/I₃;
                       Toda lattice potential V=Σe^(−Δq); separatrix
                       action jump O(√ε); van der Pol amplitude
                       equation Ȧ=(ε/2)A(1−A²/4)
IMPORTANT CONCEPTS ESTABLISHED: PART 7 COMPLETE — constrained
                       systems as physical phenomena; minimal coupling
                       & gauge freedom in mechanics; guiding-center
                       reduction; nonholonomic mechanics (Chetaev);
                       perturbation phenomena (secular, adiabatic,
                       resonance, separatrix, averaging); integrable
                       system zoo (lattice, Kepler, rigid body, Toda);
                       global obstructions (monodromy, focus-focus);
                       singular systems & Dirac–Bergmann applications
CROSS-REFERENCES CREATED: D01, D03, D04, D05, D11, D16, D17, D19, D20,
                       D21, D27, D31, D35, D42, D49
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried — now physically relevant to rolling);
                       Liouville attribution flag (carried);
                       nonholonomic integrability → §12.1.5.
KNOWN ERRORS REQUIRING REVIEW: none new. E×B drift sign verified:
                       E=x̂, B=ẑ ⇒ E×B=−ŷ, v_d=−2000 ŷ m/s ✓.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-09.md — Part 8
                       (Experimental Foundations, 3,000 w) + Part 9
                       (Applications & Technology, 3,500 w). Part 8:
                       §8.1 nature of evidence (formal framework,
                       indirect confirmation, correspondence);
                       §8.2 historical anchors (Kepler's laws,
                       Foucault pendulum, Cavendish G, spectroscopy/
                       Bohr–Sommerfeld); §8.3 modern context (lunar
                       laser ranging, ephemerides, spectroscopy/
                       MD benchmarks, atom interferometry →D44,
                       torsion balance →D01); §8.4 measurement &
                       uncertainty (positions/momenta/energies,
                       phase-space limits →D20, reproducibility).
                       Part 9: §9.1 celestial mechanics (orbital
                       perturbation, lunar theory, spacecraft,
                       resonances/Kirkwood gaps/spin-orbit); §9.2
                       molecular/atomic (MD, normal modes/spectra,
                       action–angle in QC, molecular symmetry);
                       §9.3 engineering/control (robotics Lagrangian,
                       vehicle dynamics nonholonomic, vibration/
                       modal/gyroscopic, optimal control/Pontryagin
                       intro); §9.4 field theory & modern physics
                       (field Lagrangians →D21, canonical quantization
                       Poisson→commutators →D20, path integrals →D20/21,
                       GR Hamiltonian →D17); §9.5 computational
                       (variational/symplectic integrators →D42, MD
                       codes, perturbation in computational celestial
                       mechanics). Include ≥1 worked example
                       (suggest adiabatic-invariant check or orbital
                       perturbation estimate with real numbers) and
                       ≥1 textual figure.
```
