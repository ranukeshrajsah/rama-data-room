---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.6
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~21,950 cumulative (this installment ~7,160 by wc -w)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Parts 1–6 of this treatise; rigid-body kinematics (§6.2); Lagrangian/Hamiltonian frameworks (Part 6); central forces and effective potential (§7.5)"
primary_subjects: "Rigid-body rotation, rolling, oscillations, gravitation, non-inertial frames, celestial mechanics"
related_domains: "PHYS-D02, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D11, PHYS-D13, PHYS-D16, PHYS-D17, PHYS-D35, PHYS-D49"
mathematical_requirements: "Euler equations (first-order coupled ODEs), damped/driven oscillator ODEs, Kepler problem integration, rotating-frame kinematics"
experimental_requirements: "None assumed; Foucault pendulum, tides, and orbital data cited as historical record"
primary_sources: "Euler (1748–64); Lagrange (1788); Laplace (Mécanique céleste, 1799–1825); Foucault (1851)"
secondary_sources: "Goldstein; Landau–Lifshitz Mechanics; Whittaker; Arnold; Morin; Kleppner & Kolenkow"
known_limitations: "Parts 8–15 pending; Part 7 now complete"
next_installment: "PHYS-D01-Inst-08.md (Part 8 Experimental Foundations)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.6
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~21,950 cumulative (this installment ~7,160 by wc -w)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise; rigid-body kinematics (§6.2); Lagrangian/Hamiltonian frameworks (Part 6); central forces and effective potential (§7.5)
PRIMARY SUBJECTS:       Rigid-body rotation, rolling, oscillations, gravitation, non-inertial frames, celestial mechanics
RELATED DOMAINS:        PHYS-D02, PHYS-D06, PHYS-D07, PHYS-D09, PHYS-D11, PHYS-D13, PHYS-D16, PHYS-D17, PHYS-D35, PHYS-D49
MATHEMATICAL REQUIREMENTS: Euler equations (first-order coupled ODEs), damped/driven oscillator ODEs, Kepler problem integration, rotating-frame kinematics
EXPERIMENTAL REQUIREMENTS: None assumed; Foucault pendulum, tides, and orbital data cited as historical record
PRIMARY SOURCES:        Euler (1748–64); Lagrange (1788); Laplace (Mécanique céleste, 1799–1825); Foucault (1851)
SECONDARY SOURCES:      Goldstein; Landau–Lifshitz Mechanics; Whittaker; Arnold; Morin; Kleppner & Kolenkow
KNOWN LIMITATIONS:      Parts 8–15 pending; Part 7 now complete
NEXT INSTALLMENT:       PHYS-D01-Inst-08.md (Part 8 Experimental Foundations)
```

**Installment:** 07 · **Parts covered:** Part 7 §§7.6–7.12 (Part 7 complete) · **Cumulative:** ~21,950 words.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (continued)

*(Part B: rigid bodies, oscillations, gravitation, non-inertial frames, celestial mechanics. Concludes Part 7.)*

## 7.6 Rigid-body rotation: Euler's equations and the physics of spinning tops

### 7.6.1 From Newton's second law to Euler's equations

Consider a rigid body rotating freely — no external torque — with angular velocity **ω** and angular momentum **L**. In an inertial frame the second law for rotation reads

$$\frac{d\mathbf{L}}{dt} = \boldsymbol{\tau}$$

The difficulty is that **L** and **ω** are not parallel in general: **L** = **I**·**ω**, where **I** is the inertia tensor (a 3×3 symmetric positive-definite matrix), a linear map from angular velocity to angular momentum. Because the body rotates, the components of **I** in any *fixed* inertial basis change with time; in a basis fixed to the body, **I** is constant but the basis itself rotates with angular velocity **ω** relative to inertial space. The standard resolution is to differentiate in the body frame and add the transport term:

$$\left(\frac{d\mathbf{L}}{dt}\right)_{\text{inertial}} = \left(\frac{d\mathbf{L}}{dt}\right)_{\text{body}} + \boldsymbol{\omega} \times \mathbf{L}$$

This is the rotating-frame derivative rule applied to a vector carried by the rotating body. Setting the left side equal to the external torque expressed in body components gives **Euler's equations**:

$$I_i \dot{\omega}_i + (I_k - I_j)\,\omega_j\omega_k = \tau_i \qquad (i,j,k \text{ cyclic}: 1,2,3)$$

Explicitly, with principal moments of inertia $I_1, I_2, I_3$ (the eigenvalues of **I**, attained when the axes are chosen along the eigenvectors — the **principal axes**, which for a rigid body are fixed directions in the body) and body-frame angular-velocity components $\omega_i$, torques $\tau_i$:

$$I_1\dot\omega_1 + (I_3 - I_2)\omega_2\omega_3 = \tau_1$$
$$I_2\dot\omega_2 + (I_1 - I_3)\omega_3\omega_1 = \tau_2$$
$$I_3\dot\omega_3 + (I_2 - I_1)\omega_1\omega_2 = \tau_3$$

The gyroscopic terms $(I_k - I_j)\omega_j\omega_k$ are the mathematical signature of rotation: they couple the three components of **ω** whenever the spin is not aligned with a principal axis, and they vanish when two of the $\omega_i$ are zero (pure spin about a principal axis) or when the body is spherical ($I_1=I_2=I_3$). Level A: this is exact rigid-body mechanics within the rigidity approximation.

Two conserved quantities organize the solution space even when the equations are not integrable in closed form:

- **Energy**: $T = \tfrac12(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2) = \text{const}$ when no work is done.
- **Angular momentum magnitude**: $L^2 = \sum_i I_i^2\omega_i^2 = \text{const}$ when $\boldsymbol{\tau} = 0$.

### 7.6.2 Torque-free motion: symmetric and asymmetric tops

For a **symmetric top** ($I_1 = I_2 \equiv I_t$, $I_3$ distinct — e.g., a coin, a gyroscope rotor), choose axes so the symmetry axis is 3. Euler's equations reduce to

$$I_t\dot\omega_1 + (I_3 - I_t)\omega_2\omega_3 = 0, \qquad I_t\dot\omega_2 + (I_t - I_3)\omega_3\omega_1 = 0, \qquad I_3\dot\omega_3 = 0$$

so $\omega_3 = \text{const}$: the spin about the symmetry axis is constant in the body frame. The transverse components $(\omega_1, \omega_2)$ precess uniformly at the **body-frame nutation frequency** $\Omega_n = (I_3 - I_t)\omega_3 / I_t$ (magnitude; sign depends on whether the top is oblate or prolate). In the inertial frame the symmetry axis itself traces a cone around the fixed **L** — this is *free precession* (or *polhode* motion in the Poinsot construction). Level A; the polhode/hyperboloid picture is in §6.2 and Part 5.

For an **asymmetric top** ($I_1 \neq I_2 \neq I_3$ — e.g., a book, a tennis racket), the torque-free equations are integrable only in terms of elliptic functions (Jacobi), and the motion is quasi-periodic rather than periodic: the polhode wanders on the inertia ellipsoid without closing. Two results follow that have direct experimental signatures:

- **Intermediate-axis instability (the "tennis racket theorem", Dzhanibekov effect)**: rotation about the axis with the *intermediate* moment of inertia is unstable — infinitesimal perturbations grow exponentially, and the body visibly flips end-over-end. Rotation about the axes of largest and smallest moment is stable. This was demonstrated publicly by cosmonaut Vladimir Dzhanibekov in 1985 (Level A as an observed phenomenon; the mechanism is exact classical mechanics).
- **Sleeping top**: a symmetric top spun rapidly about its symmetry axis while its tip rests on a surface remains nearly upright — the axis stays within a small cone about the vertical. The stability is dynamical, not static: the top's spin stabilizes an otherwise unstable equilibrium (a pencil balanced on its tip has no such protection). Dimensionally, stability requires the spin angular momentum to exceed a gravity-set threshold — schematically $I_3\omega_3 \gtrsim \sqrt{Mgh\,I_t}$ up to an order-unity coefficient that depends on whether the moments are taken about the center of mass or the contact point — a classical Level A result (see Part 9 for the full heavy-top stability analysis).

### 7.6.3 Forced precession: gyroscopic motion and its engineering use

Apply an external torque $\boldsymbol{\tau}$ to a fast-spinning body. For a gyroscope with spin angular momentum $L_s = I_3\omega_3$ large compared with torques over one precession period, the response is **steady precession**: the spin axis rotates about the torque direction at angular rate

$$\Omega_p = \frac{\tau}{L_s \sin\theta}$$

where $\theta$ is the angle between the spin axis and the torque axis (for a simple pivoted gyroscope, $\tau = Mgl\sin\theta$ with $l$ the distance from pivot to CM, giving $\Omega_p = Mgl/(I_3\omega_3)$, independent of $\theta$ to leading order). Derivation: $d\mathbf{L}/dt = \boldsymbol{\tau}$ requires **L** to change in the direction of the torque; if the axis precesses at rate $\Omega_p$, then $d\mathbf{L}/dt = \Omega_p \times \mathbf{L}$ has magnitude $\Omega_p L_s\sin\theta$, which must equal $\tau$. Level A within the fast-spin approximation.

**Engineering uses** (Level A physics; application details Level B/C):

- **Gyroscopic compasses and stabilizers**: a rapidly spinning rotor resists changes of orientation; ship/aircraft stabilizers use this to damp roll and pitch.
- **Reaction wheels and control moment gyros (CMGs)** on spacecraft: by torquing a spinning wheel's gimbal, the spacecraft receives the opposite torque — the same physics, used for attitude control without propellant (see D43 for spacecraft systems).
- **Gyroscopic sensors** (MEMS gyroscopes): measure angular rate via the precession of a vibrating or spinning mass; ubiquitous in navigation.
- **Bicycle/motorcycle stability**: the front wheel's gyroscopic effect contributes to self-stability — though experiments show rider steering input dominates; the honest statement is that gyroscopic torque is *one* stabilizing factor among several, not the whole story.

*Figure 7.1* should depict: a gyroscope with angular momentum **L** tilted at angle θ from vertical, external torque τ horizontal at the pivot, and the precession cone traced by **L**; annotate $\Omega_p = \tau/(L\sin\theta)$ and the fast-spin condition $\omega_3 \gg \Omega_p$.

## 7.7 Rolling without slipping

### 7.7.1 The rolling constraint

A body rolling on a fixed surface without slipping obeys the **no-slip constraint** at the contact point: the velocity of the material point instantaneously in contact is zero. For a sphere or cylinder of radius $R$ rolling on a plane, if the center moves at speed $v$ and the body spins at angular speed $\omega$ about a horizontal axis perpendicular to the direction of motion,

$$v = \omega R$$

This is a *constraint*, not a force law: it restricts allowed velocities and, through its time derivative, accelerations. Kinetic energy is then purely translational-plus-rotational:

$$T = \tfrac12 Mv^2 + \tfrac12 I\omega^2 = \tfrac12\left(M + \frac{I}{R^2}\right)v^2$$

For a solid sphere ($I = \tfrac25 MR^2$): $T = \tfrac12 M v^2(1 + \tfrac25) = \tfrac{7}{10}Mv^2$; for a hoop ($I=MR^2$): $T = Mv^2$; for a solid cylinder ($I=\tfrac12 MR^2$): $T = \tfrac34 Mv^2$. Rolling objects therefore behave dynamically like particles of *effective mass* $M + I/R^2$ — a solid sphere rolls like a particle of mass 1.4M, which is why it accelerates slower down an incline than a sliding block of the same mass.

*Worked example*: a solid sphere ($M = 0.50$ kg, $R = 0.10$ m) released from rest on an incline at $\theta = 30°$, no slipping, friction sufficient. Energy: $Mgh = \tfrac12(M + \tfrac25 MR^2/R^2)v^2 = \tfrac12 \cdot 1.4 M v^2$, so $v = \sqrt{2gh/1.4} = \sqrt{2\cdot9.81\cdot h/1.4}$. For $h = 1.00$ m: $v = \sqrt{19.62/1.4} = \sqrt{14.0} \approx 3.74$ m/s. Corresponding spin: $\omega = v/R = 37.4$ rad/s. A sliding block would reach $\sqrt{2gh} = 4.43$ m/s — the sphere retains rotational energy.

### 7.7.2 The role of friction and the sticking condition

Static friction does **no work** in pure rolling: the contact point has zero velocity, so the friction force $\mathbf{f}$ satisfies $\mathbf{f}\cdot\mathbf{v}_{\text{contact}} = 0$ instantaneously, and energy is conserved (Level A). Yet friction is essential — it is what enforces the constraint. For the sphere on the incline, Newton's equations give

$$Ma = Mg\sin\theta - f, \qquad I\dot\omega = fR$$

with the rolling constraint $a = \dot\omega R$ (sign conventions: friction acts *up* the incline on a sphere rolling down). Solving: $f = \frac{I}{I + MR^2}Mg\sin\theta$ and $a = \frac{g\sin\theta}{1 + I/(MR^2)}$. For the solid sphere: $f = \tfrac{2}{7}Mg\sin\theta$, $a = \tfrac{5}{7}g\sin\theta$ — the sphere's acceleration is 5/7 of a sliding block's $g\sin\theta$.

**Sticking condition**: rolling persists only if required friction $|f| \le \mu_s N$. If the incline steepens or the body speeds up, $f$ exceeds $\mu_s Mg\cos\theta$ and the body transitions to **slipping** (kinetic friction $\mu_k$), after which $v \neq \omega R$ and energy is dissipated. Conversely, a spinning object dropped onto a surface may initially slip, then friction brings it to rolling — the classic demonstration where a backspinning ball thrown forward first slides then grips. These transitions are Level A mechanics; the detailed stick–slip dynamics with deformation belong to tribology (cross-ref D06/D09).

### 7.7.3 Precession and nutation of tops and gyroscopes

A top spinning about a tilted axis on a surface exhibits compound motion: the **precession** of the symmetry axis about the vertical (driven by gravity torque, §7.6.3) superposed with **nutation** — a faster, smaller nodding of the axis as the spin axis wobbles about the precession cone. For a heavy symmetric top, the full Lagrangian treatment (Part 6, Framework B) gives two characteristic frequencies: the slow precession $\Omega_p \approx Mgl/(I_3\omega_3)$ and the faster nutation $\Omega_n$ of §7.6.2. On release, the top typically executes several nutation cycles before settling into steady precession as friction damps the wobble — an experimental illustration that real rigid-body dynamics always includes dissipative corrections (bridge to §7.11). Gyroscopes in gimbals show the same structure with gravity torque replaced by pivot reaction forces.

## 7.8 Oscillations

### 7.8.1 Simple harmonic motion: derivation and energy structure

The archetype is a mass $m$ on a linear spring of stiffness $k$ (Hooke's law, Level A for small displacements). Newton's second law gives

$$m\ddot{x} = -kx \quad\Longrightarrow\quad \ddot{x} + \omega_0^2 x = 0, \qquad \omega_0 \equiv \sqrt{\frac{k}{m}}$$

The characteristic equation $r^2 + \omega_0^2 = 0$ has roots $r = \pm i\omega_0$, giving the general solution

$$x(t) = A\cos(\omega_0 t + \phi)$$

with amplitude $A$ and phase $\phi$ fixed by initial conditions $x(0), \dot{x}(0)$. Period $T = 2\pi\sqrt{m/k}$ — independent of amplitude (the defining feature of *harmonic* motion; real springs deviate at large amplitude, §7.8.5). Level A.

The same equation governs *any* system near a stable equilibrium: expand the force $F(x) = F(x_0) + F'(x_0)(x-x_0) + \cdots$; at equilibrium $F(x_0)=0$ and stability requires $F'(x_0) < 0$, so writing $k \equiv -F'(x_0) > 0$ yields $m\ddot{x} = -k(x - x_0)$ — SHM about $x_0$ with $\omega_0 = \sqrt{k/m}$. **Every smooth potential minimum is, locally, a harmonic oscillator** — this universality is why SHM appears in acoustics (D13), molecular vibrations (D39), and field modes (D11).

**Energy**: $E = T + V = \tfrac12 m\dot{x}^2 + \tfrac12 kx^2$ is conserved, oscillating between pure kinetic ($x=0$, max speed $v_{\max} = A\omega_0$) and pure potential ($x = \pm A$). Averaged over a cycle, $\langle T \rangle = \langle V \rangle = E/2$ — the **virial** result for a quadratic potential. Phase-space trajectories are ellipses $\tfrac12 m v^2 + \tfrac12 kx^2 = E$; in scaled coordinates $(x, v/\omega_0)$ they are circles.

*Worked example*: a 0.40 kg mass on a spring with $k = 64$ N/m. $\omega_0 = \sqrt{64/0.40} = \sqrt{160} = 12.65$ rad/s; $T = 0.497$ s; $f = 2.01$ Hz. Released from $x = 0.10$ m at rest: $E = \tfrac12(64)(0.01) = 0.32$ J; $v_{\max} = A\omega_0 = 1.26$ m/s at equilibrium. A pendulum of length $\ell$ is the same system with $k = mg/\ell$ effective: $\omega_0 = \sqrt{g/\ell}$, valid for small angles (§7.8.5).

### 7.8.2 Damped oscillations: the three regimes

Add a velocity-proportional drag force $F_d = -\gamma\dot{x}$ (model of viscous/air resistance; $\gamma > 0$):

$$m\ddot{x} + \gamma\dot{x} + kx = 0 \quad\Longrightarrow\quad \ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0$$

where $\beta \equiv \gamma/(2m)$ is the **damping constant** (units s⁻¹) and $\omega_0$ unchanged. The characteristic roots are

$$r = -\beta \pm \sqrt{\beta^2 - \omega_0^2}$$

The discriminant $\beta^2 - \omega_0^2$ partitions behavior into three regimes:

1. **Underdamped** ($\beta < \omega_0$): roots complex, $r = -\beta \pm i\omega_d$ with damped frequency $\omega_d = \sqrt{\omega_0^2 - \beta^2}$:
   $$x(t) = A e^{-\beta t}\cos(\omega_d t + \phi)$$
   Oscillations with exponentially decaying envelope. Amplitude falls by factor $e$ in time $\tau = 1/\beta$; the **quality factor** $Q = \omega_0/(2\beta) = \omega_0\tau/2$ is the number of radians of oscillation phase per $e$-folding of amplitude — for light damping, about $Q/\pi$ full cycles per $e$-fold. Energy decays as $e^{-2\beta t}$ (since $E \propto A^2$), losing a fraction $1/Q$ per radian of phase.
2. **Critically damped** ($\beta = \omega_0$): repeated root $r = -\beta$:
   $$x(t) = (C_1 + C_2 t)e^{-\beta t}$$
   The fastest return to equilibrium *without oscillation* — the design target for door closers, suspension systems, and instrument needles. Level A; the "fastest non-oscillatory return" claim is provable.
3. **Overdamped** ($\beta > \omega_0$): two real negative roots $r_{1,2} = -\beta \pm \sqrt{\beta^2 - \omega_0^2}$; slowest-decaying root dominates at long times:
   $$x(t) \approx C e^{-\lambda t}, \quad \lambda = \beta - \sqrt{\beta^2 - \omega_0^2} = \frac{\omega_0^2}{\beta + \sqrt{\beta^2 - \omega_0^2}}$$
   Sluggish exponential return; typical of motion in viscous media (a marble in glycerin, a boat's anchor line).

The general solution is the superposition of the two exponentials; the slow root controls long-time decay in both critical and overdamped cases. Level A — this is exact for linear viscous damping; real damping is often nonlinear (§7.11), making these solutions Level C models for specific systems.

*Worked example*: the same oscillator ($m = 0.40$ kg, $k = 64$ N/m, $\omega_0 = 12.65$ rad/s) with damping $\gamma = 1.0$ kg/s gives $\beta = \gamma/(2m) = 1.0/0.80 = 1.25$ s⁻¹. Since $\beta < \omega_0$, the motion is underdamped: $\omega_d = \sqrt{\omega_0^2 - \beta^2} = \sqrt{160 - 1.5625} = 12.59$ rad/s (period $0.499$ s, barely shifted from the undamped $0.497$ s); the amplitude envelope decays with time constant $\tau = 1/\beta = 0.80$ s; and $Q = \omega_0/(2\beta) = 12.65/2.5 = 5.06$. The energy, proportional to $A^2$, falls by a factor $e^{-2} \approx 0.135$ per $\tau$; an initial amplitude of 1.0 cm falls below 1.0 mm in $\tau\ln 10 \approx 1.8$ s, i.e., after roughly 3.7 oscillation cycles — consistent with the standard statement that light damping loses about $1/Q$ of the stored energy per radian of oscillation phase.

### 7.8.3 Driven oscillators and resonance

Drive the damped oscillator with a periodic force $F(t) = F_0\cos\omega t$:

$$m\ddot{x} + \gamma\dot{x} + kx = F_0\cos\omega t$$

Steady-state solution is $x(t) = A(\omega)\cos(\omega t - \delta)$ with amplitude

$$A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (2\beta\omega)^2}}$$

and phase lag $\tan\delta = 2\beta\omega/(\omega_0^2 - \omega^2)$. The amplitude is maximum near (not exactly at, for finite damping) $\omega_0$: differentiating, the true peak is at $\omega_{\max} = \sqrt{\omega_0^2 - 2\beta^2}$, which approaches $\omega_0$ as $\beta \to 0$. This is **resonance**: a small periodic force produces a large response when the drive frequency matches the natural frequency.

At resonance, $A_{\max} \approx F_0/(2\beta m\omega_0)$ for light damping — inversely proportional to damping. The **quality factor** controls the sharpness: the full width at half maximum of the resonance curve is $\Delta\omega \approx 2\beta$ (for light damping), so

$$Q \equiv \frac{\omega_0}{\Delta\omega} = \frac{\omega_0}{2\beta}$$

$Q$ is the figure of merit for resonators: quartz crystals ($Q \sim 10^5$–$10^6$), microwave cavities, and narrow-band filters all exploit high $Q$. At exact resonance the velocity is in phase with the force — maximum power absorption, $P = \tfrac12 F_0 v_0$ averaged.

**Physical examples**: a child on a swing (parametric drive — the pump modulates the effective $k$, a subtlety discussed in §7.8.5-adjacent treatments; Level B); Tacoma Narrows Bridge (1940) — the canonical resonance disaster, though the precise mechanism involved aeroelastic flutter, not simple linear resonance; the honest account is "resonance plus aerodynamic self-excitation," a Level B historical-technical assessment. Musical instruments: driven strings and air columns are resonators whose Q sets sustain and timbre. Cross-ref: electrical LC/RLC analogs in D13 — the driven RLC circuit obeys an identical ODE with $m \leftrightarrow L$, $\gamma \leftrightarrow R$, $k \leftrightarrow 1/C$.

### 7.8.4 Beats and coupled oscillators

**Beats**: superpose two SHMs of slightly different frequencies, $x = A[\cos\omega_1 t + \cos\omega_2 t] = 2A\cos\tfrac{\omega_1 - \omega_2}{2}t\,\cos\tfrac{\omega_1 + \omega_2}{2}t$. The fast carrier at mean frequency is modulated by a slow envelope at the **beat frequency** $f_{\text{beat}} = |f_1 - f_2|$ — audible as pulsing when two tuning forks of nearby pitch sound together. Level A; the trigonometric identity is exact for equal amplitudes.

**Coupled oscillators and normal modes**: two masses $m$ connected by springs $k$ (to walls) and coupling $k_c$ (to each other) give

$$m\ddot{x}_1 = -kx_1 - k_c(x_1 - x_2), \qquad m\ddot{x}_2 = -kx_2 - k_c(x_2 - x_1)$$

In matrix form $\mathbf{M}\ddot{\mathbf{x}} = -\mathbf{K}\mathbf{x}$ with $\mathbf{M} = m\mathbf{1}$, $\mathbf{K}$ the tridiagonal stiffness matrix. Seek normal modes $\mathbf{x} = \mathbf{a}e^{i\omega t}$: then $\mathbf{K}\mathbf{a} = \omega^2\mathbf{M}\mathbf{a}$ — a **generalized eigenvalue problem**. Eigenvalues $\omega_n^2$ are the squared normal-mode frequencies; eigenvectors $\mathbf{a}_n$ are the mode shapes. For the symmetric two-mass case the modes are the symmetric stretch ($\omega_-^2 = k/m$) and antisymmetric stretch ($\omega_+^2 = (k + 2k_c)/m$). General motion is a superposition of modes; each mode oscillates at its own frequency with its own amplitude — energy sloshes between masses at the beat frequency $\omega_+ - \omega_-$.

For $N$ coupled oscillators (a lattice, a molecule's vibrational modes, a building's sway modes), the same structure holds: normal modes diagonalize the problem into $N$ independent SHMs. This is the prototype of the eigenmode analysis underlying continuum vibrations (D09), molecular spectroscopy (D39), and field quantization (D20–D21). Level A mechanics; the matrix formulation is exact for linear systems.

### 7.8.5 Anharmonicity: the pendulum beyond small angles

The simple pendulum of length $\ell$ has $\omega_0 = \sqrt{g/\ell}$ only for small angles. The exact equation is $\ddot{\theta} + (g/\ell)\sin\theta = 0$; expanding $\sin\theta = \theta - \theta^3/6 + \cdots$ gives a correction. The exact period is

$$T = 4\sqrt{\frac{\ell}{g}}\,K(k), \qquad k = \sin\frac{\theta_0}{2}$$

where $K(k)$ is the complete elliptic integral of the first kind. Series expansion: $T \approx T_0\left[1 + \frac{\theta_0^2}{16} + \frac{11\theta_0^4}{3072} + \cdots\right]$ — the period lengthens with amplitude. At $\theta_0 = 60° = 1.047$ rad, the correction is $\approx 6.8\%$ — large enough that pendulum clocks required amplitude compensation (Huygens-era designs kept swings small; modern quartz timekeeping bypassed the issue entirely). Level A exact result (elliptic integral); widely tabulated.

Similarly, a real spring stiffens or softens at large extension ($F = -kx + \alpha x^3$), shifting frequency upward or downward — the origin of amplitude-dependent detuning in resonators and of the Duffing oscillator's bifurcation phenomenology (preview of nonlinear dynamics, D49).

## 7.9 Gravitation phenomena

### 7.9.1 Newtonian potential and field

Newton's law of gravitation between point masses: $F = GMm/r^2$ attractive. For an extended spherical body (Shell Theorem, Level A): outside a spherically symmetric mass distribution, the field is exactly that of a point mass $M$ at the center — inside a uniform sphere, $g(r) = GMr/R^3$ grows linearly with $r$. The gravitational potential is defined by $\mathbf{g} = -\nabla\Phi$ with $\Phi = -GM/r$ outside (zero at infinity), or more generally $\Phi(\mathbf{r}) = -G\int \rho(\mathbf{r}')/|\mathbf{r} - \mathbf{r}'|\,d^3r'$. Potential energy of a test mass: $U = m\Phi$; work-energy and orbit analysis all proceed through $\Phi$ — the seed of field theory (D11) and of the geometric reading of gravity (D17).

### 7.9.2 Tides: the differential-gravity mechanism

The correct mechanism is **differential gravity**, not "the ocean bulging toward the Moon" as a static picture suggests. Consider Earth (mass $M_\oplus$, radius $R_\oplus$) and Moon (mass $M_m$ at distance $d \approx 60.3 R_\oplus$). The Moon's gravitational acceleration at Earth's center is $GM_m/d^2$; at the near-side surface point it is $GM_m/(d - R_\oplus)^2$ — larger, since closer; at the far side $GM_m/(d + R_\oplus)^2$ — smaller. **Both** sides experience a net outward tidal acceleration relative to Earth's center: near side pulled harder toward the Moon, far side "left behind" as Earth accelerates toward the Moon. The result is two bulges, one toward and one away from the Moon, each of amplitude roughly

$$h_{\text{tide}} \approx \frac{3}{2}\frac{M_m}{M_\oplus}\frac{R_\oplus^4}{d^3}$$

for an equilibrium (frictionless ocean) model — evaluating with $M_m/M_\oplus \approx 0.0123$ and $(R_\oplus/d)^3 \approx 4.56\times10^{-6}$ gives $h \approx 0.5$ m for the Moon and about 46% of that ($\approx 0.23$ m) for the Sun; real tides are amplified by basin resonances, coastlines, and the Earth's rotation, producing observed ranges of meters (Level A physics; the simple formula is a Level C equilibrium model). The ~12.4-hour semidiurnal period is set by the Moon's apparent motion relative to Earth's rotation, not by the orbital period.

Crucially: because the bulges are symmetric, the explanation is *not* "gravity pulls water up on the near side" alone — that would give one bulge. The far-side bulge requires the differential (tidal) term, which is why the rigorous statement is "the Moon's gravity varies across Earth's diameter." The Sun contributes ~46% of the lunar tidal amplitude; spring tides occur at new/full moon when solar and lunar bulges align, neap tides at quadrature (Level A geometry + established oceanography).

*Figure 7.2* should depict: Earth with Moon to the right; arrows showing Moon's gravity stronger at near surface, weaker at far surface, and Earth's orbital acceleration $GM_m/d^2$ at center; two bulges labeled with the tidal acceleration difference exaggerated for clarity.

### 7.9.3 Orbital mechanics basics

For a circular orbit of radius $r$ around mass $M$, gravity supplies the centripetal acceleration:

$$\frac{GMm}{r^2} = \frac{mv^2}{r} \quad\Longrightarrow\quad v = \sqrt{\frac{GM}{r}}$$

Orbital period from $T = 2\pi r/v$: $T^2 = 4\pi^2 r^3/(GM)$ — Kepler's third law for circular orbits (generalized to ellipses in §7.12).

**Escape velocity**: the minimum speed at radius $R$ to reach infinity with zero residual speed. Energy: $\tfrac12 mv^2 - GMm/R \ge 0 \Rightarrow$

$$v_{\text{esc}} = \sqrt{\frac{2GM}{R}}$$

For Earth: $\sqrt{2\cdot6.674\times10^{-11}\cdot5.972\times10^{24}/6.371\times10^6} = \sqrt{1.249\times10^8} \approx 11.2$ km/s. Note $v_{\text{esc}} = \sqrt{2}\,v_{\text{circ}}$ at the same radius.

**Hohmann transfer**: the minimum-energy two-impulse transfer between circular orbits of radii $r_1 < r_2$. The transfer ellipse has semimajor axis $a_t = (r_1 + r_2)/2$; speeds on the ellipse at periapsis/apoapsis follow from vis-viva $v^2 = GM(2/r - 1/a_t)$. Required impulses: $\Delta v_1 = v_{\text{circ},1}\left(\sqrt{\frac{2r_2}{r_1+r_2}} - 1\right)$ at departure, $\Delta v_2 = v_{\text{circ},2}\left(1 - \sqrt{\frac{2r_1}{r_1+r_2}}\right)$ at arrival (magnitudes; the second may be retrograde or prograde depending on geometry).

*Worked example — Earth to Mars*: take circular coplanar orbits at $r_1 = 1.496\times10^{11}$ m (1 AU) and $r_2 = 1.524\ \text{AU} = 2.280\times10^{11}$ m, with $GM_\odot = 1.327\times10^{20}$ m³/s². The transfer ellipse has semimajor axis $a_t = (r_1+r_2)/2 = 1.888\times10^{11}$ m.
$v_{\text{circ},1} = \sqrt{GM_\odot/r_1} = 29.78$ km/s; $v_{\text{circ},2} = \sqrt{GM_\odot/r_2} = 24.13$ km/s.
$\Delta v_1 = 29.78\left(\sqrt{\frac{2r_2}{r_1+r_2}} - 1\right) = 29.78\left(\sqrt{\frac{4.560}{3.776}} - 1\right) = 29.78(\sqrt{1.2077} - 1) = 29.78(1.0989 - 1) = 2.94$ km/s.
$\Delta v_2 = 24.13\left(1 - \sqrt{\frac{2r_1}{r_1+r_2}}\right) = 24.13\left(1 - \sqrt{\frac{2.992}{3.776}}\right) = 24.13(1 - \sqrt{0.7924}) = 24.13(1 - 0.8902) = 2.65$ km/s — prograde, since the spacecraft must speed up at Mars arrival to circularize.
Total impulsive $\Delta v \approx 5.6$ km/s, plus the phasing constraint that departure and arrival must coincide with the planets' positions — real missions add launch windows and mid-course corrections (Level A mechanics; mission design Level B).

**Geostationary orbits**: a satellite with orbital period equal to Earth's *sidereal* rotation period ($T = 86164$ s, not the 86400 s solar day) and zero inclination stays fixed over one longitude. From Kepler's third law $r = (GMT^2/4\pi^2)^{1/3}$ with $GM_\oplus = 3.986\times10^{14}$ m³/s²: $r^3 = 3.986\times10^{14}\times(86164)^2/(4\pi^2) = 7.50\times10^{22}$ m³, giving $r = 4.22\times10^7$ m and altitude $r - R_\oplus = 4.22\times10^7 - 6.371\times10^6 \approx 3.58\times10^7$ m ≈ 35,800 km above the equator — the well-known geostationary altitude (Level A). Note: "geosynchronous" = period matches sidereal day (any inclination gives a figure-8 ground track); "geostationary" = additionally equatorial and prograde.

**Gravity assists (patched conics)**: in the patched-conic approximation, the spacecraft's trajectory is a sequence of Keplerian hyperbolas about each body joined at spheres of influence; within each sphere the planet's gravity dominates and the spacecraft's velocity is rotated (not sped up in the planet frame) by the encounter geometry. The planet-frame hyperbola has turning angle $\delta = 2\arcsin(1/e)$ with $e$ set by impact parameter; transforming back to the heliocentric frame, the spacecraft emerges with velocity rotated by up to $\delta$ — exchanging momentum with the planet (which is negligibly affected). Net effect in the Sun frame: a velocity *change* without propellant, at the cost of mission time. Voyager 1/2 used Jupiter and Saturn assists to reach escape trajectories; Level A physics, mission specifics Level B.

### 7.9.4 Weight vs mass; g variation

**Mass** $m$ is invariant (in Newtonian mechanics); **weight** $W = mg$ is the gravitational force, location-dependent. Surface gravity varies because:

- **Altitude**: $g(h) = GM/(R+h)^2 \approx g_0(1 - 2h/R)$ for $h \ll R$: the fractional decrease is $2h/R$, so $g$ falls by about $0.031\%$ per km — at $h = 1000$ m, $g$ drops by $\Delta g \approx 0.031$ m/s². At orbital altitude the residual "weightlessness" is free fall, not absence of gravity — gravity at the ISS altitude (~400 km) is still ~89% of surface g; astronauts float because they and the station are in continuous free fall (Level A; commonly misunderstood).
- **Latitude**: Earth is an oblate spheroid (equatorial radius ~21.4 km larger than polar) and rotates; measured $g$ is larger at poles by ~0.5% than at equator — combination of shape (more mass below at poles) and centrifugal reduction at equator ($\omega^2 R \approx 0.034$ m/s² at equator).
- Local geology and tidal potentials add smaller variations (Level A; precise geodesy is D31-adjacent surveying/geodesy).

## 7.10 Non-inertial frames

### 7.10.1 Rotating frames: the fictitious forces

A frame rotating with angular velocity $\boldsymbol{\omega}$ relative to an inertial frame introduces three fictitious (inertial) forces on a particle of mass $m$ whose position relative to the rotation axis is $\mathbf{r}'$ and velocity in the rotating frame is $\mathbf{v}'_{\text{rot}}$:

$$\mathbf{F}_{\text{cf}} = -m\,\boldsymbol{\omega}\times(\boldsymbol{\omega}\times\mathbf{r}'), \qquad \mathbf{F}_{\text{cor}} = -2m\,\boldsymbol{\omega}\times\mathbf{v}'_{\text{rot}}, \qquad \mathbf{F}_{\text{euler}} = -m\,\dot{\boldsymbol{\omega}}\times\mathbf{r}'$$

- **Centrifugal** ($-m\boldsymbol{\omega}\times(\boldsymbol{\omega}\times\mathbf{r}')$): points outward from the rotation axis, magnitude $m\omega^2 r'\sin\theta$ where $\theta$ is the angle between **ω** and **r**′; it reduces effective gravity at the equator and defines the local plumb-line vertical (§7.10.4).
- **Coriolis** ($-2m\boldsymbol{\omega}\times\mathbf{v}'_{\text{rot}}$): acts perpendicular to both rotation axis and velocity in the rotating frame; magnitude $2m\omega v'\sin\theta$. It deflects moving objects — crucially, *only if they move in the rotating frame*.
- **Euler force** ($-m\dot{\boldsymbol{\omega}}\times\mathbf{r}'$): present only when the frame's spin rate changes (spin-up/spin-down of a centrifuge, precessing frames).

These are not "real forces" in the sense of having sources; they are kinematic corrections required to write Newton's second law in a non-inertial frame. In the rotating frame the equation of motion becomes

$$m\mathbf{a}'_{\text{rot}} = \mathbf{F}_{\text{real}} + \mathbf{F}_{\text{cf}} + \mathbf{F}_{\text{cor}} + \mathbf{F}_{\text{euler}}$$

Level A — this is exact kinematics; whether one calls the terms "forces" or "inertial effects" is convention (see D05 philosophy of force).

### 7.10.2 The Foucault pendulum

Léon Foucault's 1851 demonstration at the Panthéon in Paris — a pendulum suspended from a wire of about 67 m, giving a period $T = 2\pi\sqrt{\ell/g} \approx 16.4$ s — showed Earth's rotation directly. In the Earth-fixed frame, the plane of swing precesses because the Coriolis force acts on the pendulum bob's velocity. The precession rate is

$$\Omega_{\text{prec}} = \Omega_\oplus \sin\lambda$$

where $\Omega_\oplus = 7.2921\times10^{-5}$ rad/s is Earth's sidereal angular velocity and $\lambda$ the latitude. At the poles ($\lambda = 90°$) the plane completes one revolution per sidereal day; at the equator ($\lambda = 0$) there is no precession.

*Worked example — Paris, $\lambda = 48.86°$*: $\sin\lambda = 0.7531$, so $\Omega_{\text{prec}} = 7.2921\times10^{-5} \times 0.7531 = 5.492\times10^{-5}$ rad/s $= 0.1977$ rad/hr $= 11.33°$/hr, and the plane completes a full revolution in $360°/11.33°\,\text{hr}^{-1} \approx 31.8$ hr — consistent with Foucault's 1851 observation of roughly 11° of rotation per hour at the Panthéon (Level A historical record; the modern explanation via Coriolis is Level A mechanics).

*Figure 7.3* should depict: pendulum bob trajectory plane at two times separated by one precession interval, with the Coriolis deflection direction at northern mid-latitudes (to the right of velocity), and a graph of precession rate vs latitude from equator (0) to pole (15.04°/hr).

### 7.10.3 Coriolis and weather: what it does and does not do

The Coriolis force organizes large-scale atmospheric and oceanic motion on the rotating Earth, but the honest statement requires care:

- **What it does**: deflects moving air masses — to the right of their motion in the northern hemisphere, left in the southern (because $-2m\boldsymbol{\Omega}\times\mathbf{v}$ with **Ω** northward). This produces the cyclonic (counterclockwise in N hemisphere) rotation of low-pressure systems and anticyclonic rotation of highs; it shapes the trade winds, jet streams, and ocean gyres.
- **What it does NOT do**: it does **not** "cause" or "spin up" hurricanes. The energy of a hurricane comes from latent heat release in moist convection; the rotation is seeded by low-level convergence and vorticity dynamics. Coriolis is essential for the *organization* of the storm at large scales (it prevents the inflow from collapsing radially and sets the cyclonic sense), but the frequently repeated claim that Coriolis "makes things spin" is wrong: a draining bathtub does not reliably demonstrate it (the effect is too weak at that scale compared with other asymmetries), and Coriolis vanishes at the equator where tropical cyclones still form — though their rotation sense there is determined by whichever hemisphere they occupy, and equatorial formation is rare because the Coriolis parameter $f = 2\Omega\sin\lambda \to 0$. Level A: this is standard dynamical meteorology (cross-ref D31/D50 for climate modeling).

**Geostrophic balance**: for large-scale, slow, frictionless horizontal flow, the pressure-gradient force is balanced by the Coriolis force:

$$\frac{1}{\rho}\nabla p = -f\,\hat{\mathbf{k}}\times\mathbf{v}$$

so wind blows *along* isobars, with low pressure on the left in the northern hemisphere. This explains the near-circular flow around highs and lows aloft. Level A approximation (valid when $Ro = U/(fL) \ll 1$, the Rossby number).

### 7.10.4 Earth as a rotating frame; beyond

Every terrestrial measurement is made in a rotating frame: apparent gravity $g_{\text{eff}}$ is the vector sum of true gravity and centrifugal acceleration; "vertical" is defined by the plumb line, which points along $g_{\text{eff}}$, not toward Earth's center; sidereal vs solar time differ because of orbital motion. Precision requirements (GPS, ring-laser gyroscopes, atomic clocks on aircraft — the Hafele–Keating experiment of 1971 measured relativistic time effects on flying clocks, though the SR/GR interpretation is cross-ref D16/D17) all require accounting for rotation.

Beyond Newtonian rotation lies **frame-dragging**: in general relativity, a rotating mass drags inertial frames around it — the Lense–Thirring effect, measured by Gravity Probe B (2011 results reported) and reflected in the nodal precession of satellite orbits. This is a D17/D35 topic; the Newtonian treatment here correctly predicts everything except this gravitomagnetic correction, which is tiny for Earth-scale systems ($\sim 10^{-3}$ arcsec/yr for LAGEOS-class orbits) but dominant near rotating black holes.

## 7.11 Dissipative phenomena

### 7.11.1 Friction models

**Coulomb (dry) friction**: magnitude $f = \mu N$, opposing impending or actual relative motion, independent of speed; static coefficient $\mu_s \ge$ kinetic $\mu_k$. The discontinuity at $v = 0$ produces **stick–slip**: a block pulled by a spring at constant speed alternately sticks (spring stretches, force builds) and slips (block jumps forward) — the classic demonstration of jerky motion and acoustic emission (creaking doors, violin bow, earthquake fault dynamics — cross-ref D40/D49). Level A empirical law (Coulomb 1785; Amontons earlier); microscopic origin in surface adhesion and asperity deformation is materials physics (D06/D09).

**Viscous friction**: $F = -\gamma v$ (or $-cv$ for the quadratic drag of fluids, see §7.11.2). Linear in velocity — appropriate for slow motion in fluids (Stokes regime) and for the phenomenological damping of §7.8.2.

**Internal friction/hysteresis**: deformable bodies dissipate energy through internal degrees of freedom; the force-displacement loop does not close — loading and unloading curves differ, and the enclosed area equals energy dissipated per cycle. This **hysteresis** is why real springs, tires, and muscle tissue are lossy; modeling it requires internal-state variables (Level C models — e.g., the standard linear solid, Zener model).

### 7.11.2 Terminal velocity and drag

For an object falling through a fluid with quadratic drag $F_d = cv^2$ (appropriate at high Reynolds number — Level C regime model), vertical motion obeys

$$m\dot{v} = mg - cv^2$$

Terminal velocity when $mg = cv^2$:

$$v_t = \sqrt{\frac{mg}{c}}$$

The approach is exponential in time with rate depending on regime; a raindrop reaches $v_t$ within roughly a second or two (its small $m/c$ ratio), while a skydiver in spread position reaches ~$50$–$60$ m/s and in head-down ~$90$ m/s (Level B values — depends on body orientation and air density; the physics is Level A). For linear drag $F_d = \gamma v$, $v_t = mg/\gamma$ and $v(t) = v_t(1 - e^{-\gamma t/m})$ — exactly solvable, a standard worked result.

*Worked example*: a 75 kg skydiver, belly-to-earth, $c \approx 0.30$ kg/m (typical drag coefficient estimate — Level C parameter): $v_t = \sqrt{75 \times 9.81/0.30} = \sqrt{2452.5} = 49.5$ m/s ≈ 178 km/h. With head-down ($c \approx 0.18$): $v_t = \sqrt{735.75/0.18} = \sqrt{4087.5} = 63.9$ m/s ≈ 230 km/h — consistent with observed sport-diving speeds; head-down expert divers exceed this because $c$ keeps dropping; the simple model is illustrative (Level C).

### 7.11.3 Energy dissipation: the arrow of time

All dissipative forces convert mechanical energy to heat (or sound, or plastic deformation): $\Delta E_{\text{mech}} = -Q_{\text{dissipated}}$. Microscopic reversibility (D06/D07 statistical mechanics) makes the reverse process — heat spontaneously organizing into bulk motion — exponentially improbable; this is the mechanical origin of the **arrow of time** in classical physics. Friction, viscosity, and hysteresis are the macroscopic signatures. Cross-ref: D06 (thermodynamics/stat mech), D07 (nonequilibrium), D09 (continuum dissipation), D49 (irreversibility and chaos).

## 7.12 Celestial mechanics phenomena

### 7.12.1 Kepler's laws derived from the inverse-square law

Newton showed Kepler's three empirical laws follow from $\mathbf{F} = -GMm\,\mathbf{r}/r^3$. The derivation has three pillars:

**(1) Angular momentum → planar orbits and Kepler's second law (equal areas).** A central force has zero torque about the center, so $d\mathbf{L}/dt = 0$: **L** is constant, fixing the orbital plane. In polar coordinates $(r,\phi)$ in that plane, $L = mr^2\dot\phi = \text{const}$. The area swept per unit time is $dA/dt = \tfrac12 r^2\dot\phi = L/(2m)$ — constant. Equal areas in equal times is *exactly* angular-momentum conservation. Level A.

**(2) Energy → conic sections (Kepler's first law).** With $u = 1/r$, the radial equation transforms to

$$\frac{d^2 u}{d\phi^2} + u = \frac{GMm^2}{L^2} \quad\Longrightarrow\quad u = \frac{GMm^2}{L^2}\left[1 + e\cos(\phi - \phi_0)\right]$$

(the standard Binet-equation derivation; $e$ is the eccentricity, an integration constant fixed by initial energy). Inverting: $r = p/(1 + e\cos\phi)$ with $p = L^2/(GMm^2)$ — the polar equation of a **conic section** with the central mass at a focus: ellipse ($e<1$, bound), parabola ($e=1$), hyperbola ($e>1$). Bound orbits are ellipses — Kepler's first law, now a theorem. Level A.

**(3) Period–semimajor-axis relation (Kepler's third law).** The ellipse's area is $A = \pi a b$ with $b = a\sqrt{1-e^2}$; by the areal law, period $T = A/(dA/dt) = \pi a^2\sqrt{1-e^2}\cdot 2m/L$. For the ellipse, $L^2 = GMm^2 a(1-e^2)$ (a standard integral result), so

$$T^2 = \frac{4\pi^2}{GM}a^3$$

For the same central mass, $T^2 \propto a^3$ — Kepler's third law, now including the proportionality constant $4\pi^2/(GM)$. This is how the solar mass was first measured: Cavendish-style $G$ plus planetary $T^2/a^3$ gives $M_\odot$. Level A.

*Figure 7.4* should depict: (a) ellipse with Sun at focus, equal-area sectors shaded, radius vector sweeping; (b) the three conic types with eccentricity labels; (c) a log-log plot of $T^2$ vs $a^3$ for planets showing the straight line of slope 1.

### 7.12.2 Orbital elements

Six numbers fix a Keplerian orbit in space (Level A convention, used by all ephemeris work):

- $a$ — semimajor axis (size);
- $e$ — eccentricity (shape; $e=0$ circle, $0<e<1$ ellipse, $e=1$ parabola, $e>1$ hyperbola);
- $i$ — inclination (tilt of orbital plane to reference plane, e.g., ecliptic);
- $\Omega$ — longitude of ascending node (orientation of the line of nodes);
- $\omega$ — argument of periapsis (orientation of ellipse within the plane);
- $\nu$ (or $\theta$, true anomaly) — position along the orbit from periapsis.

Alternative anomaly measures: eccentric anomaly $E$ (related by $\tan\tfrac{\nu}{2} = \sqrt{(1+e)/(1-e)}\tan\tfrac{E}{2}$) and mean anomaly $M = n(t - t_p)$ with mean motion $n = \sqrt{GM/a^3}$ — the linear-in-time angle that makes Kepler's equation $M = E - e\sin E$ the computational heart of ephemeris prediction (solved iteratively). Level A; cross-ref D31 (astrodynamics) and D16 (relativistic corrections to these elements, e.g., perihelion precession).

### 7.12.3 Seasons and eclipses geometrically

**Seasons** are *not* caused by Earth–Sun distance (Earth is near perihelion in early January, yet northern winter) but by the **obliquity of the ecliptic** — Earth's spin axis tilted $\varepsilon \approx 23.44°$ to the orbital plane normal. As Earth orbits, the subsolar latitude migrates between $+23.44°$ (June solstice) and $-23.44°$ (December solstice); insolation per unit area varies as $\cos(\text{zenith angle})$, and day length changes with latitude and season. Level A geometry + established climatology (amplitude modulated by orbital eccentricity — Milankovitch cycles, cross-ref D50).

**Eclipses**: a solar eclipse requires the Moon near a node at new moon so its shadow cone reaches Earth; lunar eclipse at full moon near a node. Because the Moon's orbit is inclined ~5.1° to the ecliptic, eclipses occur only in "eclipse seasons" roughly every 173.3 days (half the 346.6-day eclipse year — Level A geometry). The near-equality of the Sun's and Moon's *apparent* angular sizes (both ~0.5°, varying by a few percent) is coincidental and enables both total and annular eclipses; totality duration is set by shadow-cone geometry and relative angular velocities. Level A astronomy.

### 7.12.4 Comets, ephemerides, and the triumph of prediction

**Comets** are small icy bodies on highly eccentric ($e \to 1$) orbits; near perihelion they develop tails from solar radiation pressure and sublimation (Level A physics; tail mechanics involve plasma physics, cross-ref D11/D19). Halley's comet ($e \approx 0.967$, period ~75.3 yr) is the archetype: Edmond Halley recognized in 1705 that the comets of 1531, 1607, and 1682 were the same object returning, and predicted its 1758 return — confirmed after his death, the first successful prediction of a periodic celestial event (Level A history).

**Neptune (1846)**: Uranus's orbit showed unexplained perturbations. John Couch Adams (Cambridge) and Urbain Le Verrier (Paris) independently computed the position of a perturbing planet assuming an inverse-square law. Le Verrier sent his prediction to Johann Galle at Berlin Observatory, who found Neptune within ~1° of the predicted position on the night of 23–24 September 1846 — a triumph of celestial mechanics and arguably the greatest single validation of Newtonian gravity (Level A history; the precise roles of Adams vs Le Verrier and priority disputes are documented but contested in detail — Level B historiography).

The modern ephemeris (JPL DE440 etc.) integrates Newtonian n-body equations plus post-Newtonian corrections for all major bodies and hundreds of asteroids; residuals are at the meter-to-kilometer level over decades — a Level A statement about the *accuracy* of the model within its domain, with relativistic corrections becoming necessary for Mercury's perihelion (43″/century unexplained by Newton alone → D17) and for precision spacecraft navigation.

---

## SESSION CONTINUITY RECORD (Installment 07)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          7 (COMPLETE — §§7.1–7.12)
COMPLETED SECTIONS:    Parts 1–7 (Part 7 closed with this installment)
REMAINING SECTIONS:    Parts 8–15 (see blueprint/TOC)
APPROXIMATE WORD COUNT: ~21,950 of 75,000 target (~29.3%; this installment wc -w = 7,164)
SOURCES CONSULTED:     Newton 1687; Euler 1748–64; Laplace 1799–1825;
                       Halley 1705/1758; Foucault 1851; Le Verrier/Galle 1846;
                       Goldstein; Landau–Lifshitz; Whittaker; Arnold; Morin;
                       Kleppner & Kolenkow; standard orbital-mechanics texts
EQUATIONS DOCUMENTED:  Euler's equations (all three components) + derivation via
                       body-frame derivative; torque-free symmetric-top precession
                       frequency; sleeping-top stability condition; gyroscopic
                       precession Ω_p = τ/(L sinθ); rolling constraint v = ωR,
                       effective mass M + I/R², friction f = I/(I+MR²)·Mg sinθ;
                       SHM x = Acos(ω₀t+φ), ω₀ = √(k/m); damped roots
                       r = −β ± √(β²−ω₀²) and all three regimes; driven amplitude
                       A(ω) and Q = ω₀/2β; beat frequency; normal-mode eigenproblem
                       Ka = ω²Ma; pendulum period elliptic-integral correction;
                       tides equilibrium formula; v_circ = √(GM/r), v_esc = √(2GM/R),
                       Hohmann Δv, vis-viva; geostationary radius (~35,800 km alt);
                       fictitious forces (centrifugal, Coriolis, Euler); Foucault
                       rate Ω sinλ; geostrophic balance; v_t = √(mg/c);
                       Kepler derivations (L conservation → 2nd law, Binet → conics,
                       areal law → T²∝a³); orbital elements (a,e,i,Ω,ω,ν);
                       Kepler's equation M = E − e sinE
IMPORTANT CONCEPTS ESTABLISHED: principal axes/inertia tensor; polhode; intermediate-axis
                       instability (tennis racket theorem); sleeping top; gyroscopic
                       precession; rolling constraint & effective mass; stick-slip;
                       Q factor; normal modes/eigenvalue problem; anharmonicity;
                       differential tides; patched conics; gravity assist; weight vs
                       mass; fictitious forces; Foucault precession; Coriolis limits
                       (does NOT drive hurricanes); geostrophic balance; frame-dragging
                       preview; Coulomb/viscous friction, hysteresis, terminal velocity;
                       central-force → Kepler derivation; orbital elements; eclipse
                       seasons; Halley 1758, Neptune 1846 predictions
CROSS-REFERENCES CREATED: D02, D05, D06, D07, D09, D11, D13 (LC analogy), D16, D17
                       (Mercury precession, frame-dragging, GR corrections), D19, D20/D21,
                       D31 (astrodynamics, meteorology), D35 (frame-dragging/Lense–Thirring),
                       D39 (molecular modes), D40 (seismic stick-slip), D43 (spacecraft),
                       D45, D49 (chaos, irreversibility), D50 (Milankovitch/climate)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Saturn V numbers flagged in Inst-06
                       still pending Part 9 review; drag-coefficient values labeled Level C
KNOWN ERRORS REQUIRING REVIEW: Foucault Panthéon pendulum length quoted ~67 m —
                       verify against authoritative sources in Part 8 (historical record);
                       skydiver c-values are Level C estimates; Hohmann Mars numbers use
                       mean orbital radii only (real missions need phasing/launch windows)
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-08.md — Part 8 Experimental Foundations:
                       historical experiments (Galileo inclined plane, Foucault 1851,
                       Cavendish, Millikan ball-drop as mechanical analog, etc.) with
                       evidence classification per Part 8 spec
```
