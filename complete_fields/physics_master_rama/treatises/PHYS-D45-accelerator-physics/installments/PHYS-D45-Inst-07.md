---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D45
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 45
domain_title: Accelerator Physics and Beam Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "8,087 (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 7"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, special relativity, Hamiltonian mechanics, accelerator notation per plan/RECONNAISSANCE.md §5; Parts 3–4 of this treatise"
---
# PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS

```
DOCUMENT ID:            PHYS-D45
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          45
DOMAIN TITLE:           Accelerator Physics and Beam Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      8,087 (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 7
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, special relativity, Hamiltonian mechanics, accelerator notation per plan/RECONNAISSANCE.md §5; Parts 3–4 of this treatise
PRIMARY SUBJECTS:       Lorentz force and relativistic beam dynamics; Hamiltonian formulation and conservation laws; betatron/Courant–Snyder equation; synchrotron (longitudinal) equation, bucket area, slip factor; dispersion and momentum compaction; chromaticity; synchrotron radiation (power, critical energy, damping, quantum excitation); Sokolov–Ternov polarization; beam lifetimes (Touschek, beam–gas, burn-off); luminosity formulas; RF cavity equations; wakefield/impedance formalism; undulator/wiggler radiation; FEL gain and ρ_FEL; equation catalog
RELATED DOMAINS:        PHYS-D03, D11, D16, D20, D22, D36, D42, D44, D49
MATHEMATICAL REQUIREMENTS: Relativistic mechanics, Hamiltonian dynamics, Hill-equation stability, separatrix analysis of the synchrotron pendulum, radiation integrals, Fourier impedance theory, special functions (Bessel K_{5/3}, Airy)
EXPERIMENTAL REQUIREMENTS: None assumed; facility parameter values flagged Level C where design-report provenance applies
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (82 verified entries); Part 5 draws on canonical texts [D45-B36–B44], electrodynamics [D45-B45, B46], primary synchrotron-principle papers [D45-B8–B10, B63, B64, B76, B77], Schwinger [D45-B15], Sokolov–Ternov [D45-B16], FEL theory [D45-B17, B23, B24, B73–B75], collective-effects text [D45-B42], synchrotron-radiation monograph [D45-B43], design reports [D45-B25–B35]
KNOWN LIMITATIONS:      Installments 08–11 pending; Parts 5–15 incomplete (§§5.1–5.15 now complete Part 5); several formulas carry sign/factor-of-2π convention dependence across texts — flagged inline; LHC design-point values remain Level C pending B35 archive-check; §2.12 controversies still deferred; Inst-01 "Kronig 1935" and Inst-02 "Bohm–Gross"→Bohm–Foldy errata still await Part 13 pass
NEXT INSTALLMENT:       PHYS-D45-Inst-08.md (Part 6 Theoretical Frameworks & Models: §§6.1–6.9 — linear beam dynamics, nonlinear dynamics, collective-effects/Vlasov framework, synchrotron-radiation theory, FEL theory, plasma-accelerator theory, SCRF theory, model hierarchy, approximation limits)
```

**Installment:** 07 · **Parts covered:** Part 5 Fundamental Laws, Principles & Equations (complete: §§5.1–5.15) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

*(Installment 07 covers Part 5 in full — §§5.1–5.15. This is the treatise's equation archive: every governing law of accelerator and beam physics, stated with symbols, units, assumptions, domain of validity, limiting cases, and cross-references. The organizing logic follows the dynamics hierarchy established in Parts 3–4: §5.1–5.2 give the *microscopic laws* (Lorentz force, Hamiltonian structure); §5.3–5.6 give the *single-particle linear dynamics* equations (betatron, synchrotron, dispersion, chromaticity); §5.7–5.9 give *radiative and lifetime* laws; §5.10–5.12 give *collective interaction* laws (luminosity, RF, impedance); §5.13–5.14 give *coherent radiation* laws (insertion devices, FELs); §5.15 tabulates the whole. Each equation is tagged with its evidence level and the approximation class it belongs to — exact law, linear approximation, smooth approximation, or phenomenological scaling — per the directive's requirement to distinguish these explicitly.)*

## 5.1 The Lorentz Force Law and Relativistic Beam Dynamics

### 5.1.1 The Lorentz force

The single governing law of accelerator physics is the **Lorentz force** on a point charge $q$ moving with velocity $\mathbf{v}$ through electromagnetic fields $\mathbf{E}$, $\mathbf{B}$:

$\mathbf{F} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)$.

Electric fields change the particle's energy; magnetic fields change only its direction — the asymmetry that makes phase-stable acceleration possible (§5.4). All of Parts 3–7 is the study of this one force law applied to relativistic beams in engineered fields. [Level A; D45-B45, B46, B36–B41]

### 5.1.2 Relativistic equation of motion

In relativistic form the law governs the momentum $\mathbf{p} = \gamma m\mathbf{v}$:

$\dfrac{d\mathbf{p}}{dt} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right), \qquad \dfrac{dE}{dt} = q\,\mathbf{v}\cdot\mathbf{E}$,

with $E = \gamma mc^2$ the total energy and $\gamma = (1-\beta^2)^{-1/2}$, $\beta = v/c$. The second equation states that magnetic fields do no work — a theorem, not an approximation — while the RF electric field does work at the rate $qvE$. [Level A; D45-B45, B46]

### 5.1.3 Magnetic rigidity

For a particle of charge $q$ and momentum $p$ in a pure bending field $B$ on a circular orbit of radius $\rho$, the centripetal requirement $pv = qvB\rho$ (relativistically exact) gives the **magnetic rigidity**

$B\rho = \dfrac{p}{q}$,

with $B\rho$ in tesla·metres when $p/q$ is in SI units. The practical form used throughout the field:

$p\,[\mathrm{GeV}/c] = 0.2998\,B\,[\mathrm{T}]\,\rho\,[\mathrm{m}]$ (for $|q| = e$).

This single relation fixes the scale of every ring: LHC dipoles at $B \approx 8.3$ T bend 7 TeV protons ($p \approx 7$ GeV/c per unit charge) on $\rho \approx 2800$ m (parameters Level C pending B35 archive-check). Rigidity, not energy, is the conserved design quantity — it is why different species at the same rigidity share optics. [Level A for the law; Level C for facility values; D45-B36–B41, B51, B56]

### 5.1.4 Focusing and bending forces

In the paraxial approximation the Lorentz force decomposes into the forces that do all the work of a lattice. A dipole field $B_y(s)$ bends in the horizontal plane with local curvature $1/\rho = qB_y/p$. A quadrupole field $B_y = Gx$, $B_x = Gy$ produces a transverse force $F_x = -qGx/p$-type restoring (or defocusing, with sign) — linear in displacement, which is why multipoles of order $n$ produce forces $\propto x^{n-1}$ and hence the multipole classification of §3.5. The $1/p$ dependence of all magnetic forces is the root of chromaticity (§5.6), while the $v\times B$ structure is why magnetic focusing weakens as $1/\gamma$ for fixed geometry — one of the reasons linacs prefer RF focusing (solenoidal or RF-gap) at low energy. [Level A; D45-B36–B41]

### 5.1.5 Domain of validity and limiting cases

The Lorentz law is exact for classical point charges in vacuum fields; it fails (and must be replaced) when (i) radiation reaction becomes important — handled by the Liénard extension and by synchrotron-radiation theory in §5.7; (ii) quantum effects matter — spin dynamics (§5.8) and quantum excitation (§5.7.5); (iii) collective self-fields dominate — space charge and wakefields (§5.12), which enter the *same* Lorentz law through the beam's own $\mathbf{E},\mathbf{B}$. The nonrelativistic limit $\mathbf{F} = q(\mathbf{E}+\mathbf{v}\times\mathbf{B})$ with $\mathbf{p} \to m\mathbf{v}$ recovers cyclotron motion $\omega_c = qB/m$ (§2.4). [Level A; D45-B45, B46]

## 5.2 Hamiltonian Formulation and Conservation Laws

### 5.2.1 The relativistic Hamiltonian

Introducing the electromagnetic potentials $(\phi, \mathbf{A})$ with $\mathbf{E} = -\nabla\phi - \partial_t\mathbf{A}$, $\mathbf{B} = \nabla\times\mathbf{A}$, the Hamiltonian for a charge $q$ is

$H = \sqrt{(\mathbf{p}-q\mathbf{A})^2c^2 + m^2c^4} + q\phi$,

where $\mathbf{p}$ is the **canonical momentum**, distinct from the kinetic momentum $\gamma m\mathbf{v} = \mathbf{p} - q\mathbf{A}$. This expression — derived in Part 4 §4.3 and used there as the foundation of beam dynamics — contains every single-particle effect in the treatise: bending ($\mathbf{A}$ of dipoles), focusing (spatial gradients of $\mathbf{A}$), acceleration ($\phi$ of RF cavities), and collective effects (self-consistent $\mathbf{A},\phi$). [Level A; D45-B36, B45, B47]

### 5.2.2 Conservation laws

Three conservation laws organize all beam dynamics. **Energy conservation**: for static fields ($\partial_t = 0$), $H$ is conserved — the reason magnetic elements preserve beam energy exactly. **Canonical angular momentum**: in axisymmetric systems, $P_\theta = \gamma m r v_\theta + qA_\theta r$ is conserved — the deep reason a bending field can steer a beam without net energy input, and the origin of the adiabatic invariants governing transition crossing (§5.5.3). **Phase-space volume**: Hamiltonian flow preserves Liouville measure — the microscopic origin of emittance conservation under ideal transport (Part 4 §4.1.4). [Level A; D45-B36, B45, B47, B48]

### 5.2.3 Action–angle structure

For integrable subsystems — betatron motion in each plane, synchrotron motion — action–angle variables $(J,\theta)$ exist with $J$ the Courant–Snyder invariant (transverse) or bucket action (longitudinal). The actions are adiabatic invariants: they are conserved under slow parameter changes (ramp of bending field, energy change) and are the natural coordinates for perturbation theory and for beam statistics (Part 4 §§4.3.5, 4.6). [Level A; D45-B36, B47, B48]

### 5.2.4 From Hamiltonian to equations of motion

Hamilton's equations with $s$ (path length) as independent variable, $dx/ds = \partial H/\partial p_x$, $dp_x/ds = -\partial H/\partial x$, expanded to second order in transverse deviations, yield the betatron equation (§5.3); expansion in the longitudinal degree yields the synchrotron equation (§5.4); first-order energy dependence yields the dispersion equation (§5.5). The derivation chain is given in full in the canonical texts [D45-B36–B41]; this installment states the resulting laws and their domains. [Level A; D45-B36–B41, B59, B60]

## 5.3 The Betatron Equation (Courant–Snyder)

### 5.3.1 Derivation outline

Expanding the Hamiltonian of §5.2.1 about the reference orbit in a lattice of dipoles and multipoles gives, to second order in $(x, p_x)$, the transverse equation of motion — **Hill's equation** with periodic coefficient:

$x''(s) + K_x(s)\,x(s) = 0$,

where $K_x(s) = k_x(s) + [\text{geometric terms from dipole curvature}]$ combines the normalized quadrupole gradient $k_x = (q/p)(\partial B_y/\partial x)$ with edge-focusing and curvature terms. In the **smooth approximation** — replacing the periodic $K_x(s)$ by its ring average $\langle K_x\rangle = (2\pi Q_x/C)^2$ — this reduces to the constant-coefficient **betatron equation** $x'' + (2\pi Q_x/C)^2 x = 0$, harmonic oscillation at the betatron frequency. The full derivation, including the exact $K(s)$ for combined-function and separated-function magnets, is in [D45-B36–B41, B59, B60]. [Level A]

### 5.3.2 Stability criterion

For the periodic equation, the one-turn transfer matrix $M_T$ (Part 4 §4.1) must satisfy the **Courant–Snyder stability condition**

$\left|\mathrm{Tr}\,M_T/2\right| < 1$ in each transverse plane.

Equivalently the eigenvalues are $e^{\pm i\mu}$ with $\mu$ the phase advance per turn, and the **tune** is $Q = \mu/(2\pi)$. This single inequality — the alternation of stability bands in the $(k_x, k_y)$ plane — is the mathematical content of the strong-focusing revolution (Part 2 §2.7). [Level A; D45-B12, B13, B36–B41, B60]

### 5.3.3 Twiss solution

The general stable solution is $x(s) = \sqrt{\beta_x(s)\,\varepsilon_x}\cos[\psi_x(s)+\psi_0]$ with $\beta_x(s)$ the **beta function** (local oscillation amplitude), $\alpha_x = -\beta_x'/2$, $\gamma_x = (1+\alpha_x^2)/\beta_x$, and $\psi_x' = 1/\beta_x$ the phase advance. The **Courant–Snyder invariant** $J_x = \gamma_x x^2 + 2\alpha_x x p_x + \beta_x p_x^2$ is conserved for linear motion and equals (up to normalization) the geometric emittance $\varepsilon_x$. [Level A; D45-B36–B41]

### 5.3.4 Limiting cases and extensions

Drift: $K=0$ gives free propagation $M_d$. Thin quadrupole: impulse $M_Q$ with $1/f = kL$. Coupled motion: $4\times4$/$6\times6$ symplectic matrices (Part 4 §4.1.8). Radiation damping and quantum excitation perturb the invariant slowly (§5.7.4–5.7.5). Space charge adds an amplitude-dependent, generally defocusing term (§5.12.4). [Level A; D45-B36–B44]

## 5.4 The Synchrotron (Longitudinal) Equation of Motion

### 5.4.1 Derivation

Two competing effects govern the longitudinal degree of freedom: the RF cavity gives an energy kick $qV_{rf}\sin\phi$ per turn, while the slip factor $\eta$ (below) converts energy error into arrival-time error. With $\phi$ the particle's RF phase, $u \equiv \Delta p/p \simeq \Delta E/(\beta^2 E_s)$, and $f_{rev} = \omega_0/2\pi$ the revolution frequency:

$\dfrac{d\phi}{dt} = h\,\omega_0\,\eta\,u, \qquad \dfrac{du}{dt} = \dfrac{\omega_0\,qV_{rf}}{2\pi\beta^2 E_s}\left(\sin\phi - \sin\phi_s\right)$,

where $h$ is the RF harmonic number and $\phi_s$ the synchronous phase fixed by the energy-balance condition $qV_{rf}\sin\phi_s = U_0$ (energy lost per turn to synchrotron radiation, §5.7; for hadron machines $U_0 \approx 0$ and $\phi_s \approx 0$). Eliminating $u$ gives the **synchrotron equation** — a nonlinear pendulum:

$\ddot\phi + \dfrac{h\,\omega_0^2\,qV_{rf}\,\eta\,\cos\phi_s}{2\pi\beta^2 E_s}\,(\sin\phi - \sin\phi_s) = 0$ (linearized form),

or exactly $\ddot\phi = -\Omega_s^2(\sin\phi - \sin\phi_s)$ with $\Omega_s^2 = h\omega_0^2 qV_{rf}|\eta\cos\phi_s|/(2\pi\beta^2E_s)$ under the stability condition $\eta\cos\phi_s < 0$ (sign conventions per [D45-B36–B41]; below transition $\eta<0$ requires $\cos\phi_s>0$). The independent discovery of phase stability by McMillan and Veksler (Part 2 §2.6) is the historical origin of this equation [D45-B8, B9, B63, B64, B78]. [Level A; D45-B36–B41, B44, B60]

### 5.4.2 Slip factor and transition energy

The **momentum compaction factor** $\alpha_c$ and **slip factor**

$\eta = \alpha_c - \dfrac{1}{\gamma^2}$

relate relative momentum error to revolution-frequency error: $\Delta f/f = -\eta\,\Delta p/p$. At the **transition energy** $\gamma_t = \alpha_c^{-1/2}$, $\eta = 0$ and phase stability is lost — machines either race through transition quickly (booster-class) or are designed to avoid it (most modern rings operate with $\eta$ fixed-sign). [Level A; D45-B36–B41]

### 5.4.3 Synchrotron frequency and tune

Small-amplitude oscillation frequency:

$\Omega_s = \omega_0\sqrt{\dfrac{h\,qV_{rf}\,|\eta\cos\phi_s|}{2\pi\beta^2 E_s}}, \qquad Q_s = \dfrac{\Omega_s}{\omega_0}$ (synchrotron tune).

The synchrotron tune is typically $10^{-3}$–$10^{-2}$ — three orders below the betatron tunes — which is why longitudinal motion is adiabatically separable and why its resonances ($mQ_x + nQ_y + pQ_s = k$) are weak but numerous (Part 4 §4.4.4). [Level A; D45-B36–B41, B44]

### 5.4.4 Bucket area and energy acceptance

The separatrix of the synchrotron pendulum encloses the **RF bucket**. For the stationary bucket ($\phi_s = 0$ or $\pi$) the area in $(\phi, \Delta E)$ space is

$A_b = \dfrac{16\,\beta^2 E_s\,\Omega_s}{h\,\omega_0\,|\eta|}$ [energy·radian],

and in engineering units $(t, \Delta E)$ [eV·s], $A_b = 16\beta^2 E_s\Omega_s/(h^2\omega_0^2|\eta|)$ with $\omega_{rf} = h\omega_0$. The maximum energy deviation on the separatrix is

$\Delta E_{max} = \dfrac{2\beta^2 E_s\,\Omega_s}{h\,\omega_0\,|\eta|} = \beta\sqrt{\dfrac{2qV_{rf}E_s}{\pi h|\eta|}}\;Y(\phi_s)$,

where $Y(\phi_s)$ is the bucket-height reduction factor ($Y=1$ at $\phi_s = 0,\pi$; $\approx 0.3$ at $30^\circ$/$150^\circ$). For accelerated buckets ($\phi_s \neq 0,\pi$) the separatrix is asymmetric and both quantities require numerical evaluation; the reduction is substantial — the reason high-luminosity colliders minimize $\phi_s$. [Level B for closed forms; numerical factors convention-dependent — see D45-B36–B41, B44; worked example WE-16]

### 5.4.5 Transition crossing

At $\gamma = \gamma_t$ the slip factor vanishes ($\eta = 0$): the bucket collapses to zero area, synchrotron oscillations stop, and particles stream freely in phase — a regime where any energy spread translates directly into arrival-time spread. Machines either (i) cross transition quickly by ramping through it at high speed (booster strategy — non-adiabatic but brief), or (ii) are designed with $\alpha_c$ such that transition is never crossed in normal operation. The adiabatic-invariant argument of §5.2.3 fails at $\eta = 0$ because the longitudinal action is no longer well-defined — a classic singular-perturbation problem. [Level A; D45-B36–B41, B44]

### 5.4.6 Limiting cases

Small-amplitude limit: harmonic oscillator, $Q_s$ constant, elliptical bucket. Separatrix limit: period diverges (phase mixing, Part 4 §4.2.9). Stationary bucket: analytic separatrix. Above transition ($\eta>0$): stable phase moves to $\cos\phi_s<0$. Zero-voltage limit: no bucket — the free-drifting case of a debunched beam. High-voltage limit: bucket area grows as $\sqrt{V_{rf}}$ while $Q_s$ grows as $V_{rf}^{1/4}$-type — acceptance improves faster than oscillation frequency, the reason high-$V_{rf}$ colliders have huge energy acceptance. [Level A; D45-B36–B41]

## 5.5 Dispersion and Momentum Compaction

### 5.5.1 The dispersion function

A particle with momentum error $\delta = \Delta p/p$ follows, to first order, the **dispersive orbit** $x(s) = D_x(s)\,\delta$ superimposed on its betatron oscillation. The **dispersion function** $D_x(s)$ — with units of metres — measures how far off-momentum particles are displaced transversely at position $s$; it is largest in bending regions and vanishes (by design) at interaction points and in straight sections. [Level A; D45-B36–B41]

### 5.5.2 Governing equation

$D_x(s)$ satisfies the inhomogeneous Hill equation

$D_x''(s) + K_x(s)\,D_x(s) = \dfrac{1}{\rho(s)}$

(for separated-function lattices; combined-function and edge terms modify the source). The source term — the geometric requirement that off-momentum particles take a different radius in bends — makes dispersion a *forced* solution of the same focusing equation as betatron motion, which is why $D_x$ and $\beta_x$ are computed by the same transfer-matrix machinery. [Level A; D45-B36–B41, B59]

### 5.5.3 Momentum compaction, transition energy, slip factor

Integrating the orbit-length change around the ring gives the **momentum compaction factor**

$\alpha_c = \dfrac{1}{C}\oint \dfrac{D_x(s)}{\rho(s)}\,ds$,

the fractional path-length change per unit fractional momentum change. The transition energy $\gamma_t = \alpha_c^{-1/2}$ is where $\alpha_c = 1/\gamma^2$, i.e., where relativistic velocity increase and path-length increase cancel; the **slip factor** $\eta = \alpha_c - 1/\gamma^2$ (§5.4.2) drives all longitudinal dynamics. [Level A; D45-B36–B41, B44]

## 5.6 Chromaticity

### 5.6.1 Definition

**Chromaticity** measures the momentum dependence of the tunes:

$\xi_x = \dfrac{dQ_x}{d\delta}, \qquad \xi_y = \dfrac{dQ_y}{d\delta}$, with $\delta = \Delta p/p$.

Natural ("first-order") chromaticity is negative — higher-momentum particles see weaker focusing since $k \propto 1/p$ — and amounts to $\xi \sim -Q/4\pi$-type values of order unity per unit $\delta$ for typical rings. [Level A; D45-B36–B41]

### 5.6.2 Sources and the sextupole correction

To first order,

$\xi_x = \dfrac{1}{4\pi}\oint \beta_x(s)\left[\Delta k_x(s) + k_2(s)\,D_x(s)\right]ds$,

where $\Delta k_x$ is the explicit momentum dependence of the quadrupole focusing ($\Delta k_x/k_x = -\delta$) and the second term is the **sextupole contribution**: a sextupole's gradient varies linearly with position, and the dispersive orbit $x = D_x\delta$ makes an off-momentum particle see an effective quadrupole $k_2 D_x\,\delta$. Chromaticity correction — the delicate art of placing sextupoles to cancel $\xi$ while minimizing their resonance-driving side effects — is a central lattice-design activity; the resonance-driving analysis is Part 4 §4.4. [Level A; D45-B36–B41, B60]

### 5.6.3 Higher orders and limitations

Second-order chromaticity ($d^2Q/d\delta^2$), amplitude-dependent detuning, and the momentum acceptance — the maximum $|\delta|$ before hitting a resonance or the dynamic aperture — are the quantities that limit collider performance (§3.7). [Level A/B; D45-B36–B41]

## 5.7 Synchrotron Radiation

### 5.7.1 Relativistic Larmor power

The Liénard relativistic generalization of the Larmor formula gives the instantaneous radiated power of an accelerated charge; for circular motion of radius $\rho$ at $\beta \to 1$:

$P = \dfrac{e^2 c}{6\pi\epsilon_0}\,\dfrac{\gamma^4}{\rho^2}$ (per particle, SI),

scaling as $\gamma^4/\rho^2$ — the steepest energy dependence in accelerator physics, and the physical origin of the "radiation wall" that limits lepton colliders (§2.8–2.9). [Level A; D45-B15, B43, B45, B46]

### 5.7.2 Energy loss per turn

Multiplying by the revolution period $T = 2\pi\rho/\beta c$:

$U_0 = \dfrac{e^2\gamma^4}{3\epsilon_0\,\rho} = C_\gamma\,\dfrac{E^4}{\rho}$, with $C_\gamma = 8.85\times10^{-5}\ \mathrm{GeV}^{-3}\mathrm{m}$ for electrons (proportional to $1/m^4$ for other species — the $(m_e/m)^4$ scaling that makes proton rings nearly radiation-free).

$U_0$ sets the synchronous phase via $\sin\phi_s = U_0/(qV_{rf})$ and the damping rates below. [Level A; D45-B15, B43]

### 5.7.3 Critical energy and spectrum

The spectrum is broad, peaked near the **critical energy**

$E_c = \dfrac{3}{2}\,\dfrac{\hbar c\,\gamma^3}{\rho} = \hbar\omega_c$, with $\omega_c = \tfrac{3}{2}c\gamma^3/\rho$,

and the spectral distribution $dI/d\omega \propto (\omega/\omega_c)\int_{\omega/\omega_c}^{\infty} K_{5/3}(\xi)\,d\xi$ — the Bessel-$K_{5/3}$ function of Part 4 §4.7 — extends to several $E_c$ with mean photon energy $\langle E_\gamma\rangle \approx 0.33\,E_c$. Practical form (electrons): $E_c[\mathrm{keV}] \approx 2.218\,E^3[\mathrm{GeV}]/\rho[\mathrm{m}]$. [Level A; D45-B15, B43, B45]

### 5.7.4 Radiation damping — derivation sketch

The damping mechanism is recoil: each emitted photon carries momentum $\hbar\mathbf{k}$ opposite to the emission direction (predominantly tangential for ultrarelativistic particles), so the emitting particle loses a small amount of momentum — on average, energy — at each turn. Summed over the photon spectrum of §5.7.3, the mean energy loss per turn is $U_0$ and the mean rate is $U_0 f_{rev}$. The fluctuation about the mean — shot noise in photon number and direction — is the quantum excitation of §5.7.5. Because the loss is energy-dependent through $P \propto E^4$ (at fixed $\rho$), particles above the synchronous energy lose more and are pulled back: an effective friction term $-\dot E_{damp} = -(U_0f_{rev}/2E_s)\cdot\Delta E$-type, giving exponential damping with the partition-weighted rates $\tau_i^{-1} = U_0f_{rev}j_i/(2E_s)$. The partition numbers $j_i$ distribute the damping among horizontal, vertical, and longitudinal planes and satisfy the sum rule $j_x + j_y + j_z = 4$; the "4" counts the two transverse and one longitudinal oscillator degrees of freedom with their associated radiation-reaction terms, and individual $j_i$ can exceed their naive values or even go negative through dispersion coupling in bends — a subtlety exploited in "partition number" lattice design. [Level A/B; D45-B36–B44, B43]

### 5.7.5 Quantum excitation and equilibrium emittance

Photon emission is quantized: each emission is a random recoil exciting the oscillation. The balance of damping (§5.7.4) and quantum excitation sets the **equilibrium emittance**

$\varepsilon_x = \dfrac{C_q\,\gamma^2}{4\pi}\,\langle H_x\rangle$, with $C_q = 3.83\times10^{-13}$ m and $H_x = \beta_x D_x^2 + 2\alpha_x D_x D_x' + \gamma_x D_x'^2$ the dispersion invariant,

plus analogous equilibrium momentum spread and bunch length. Physically: photons are emitted preferentially where dispersion is large (bends), and the recoil excites betatron oscillation in proportion to the local dispersion — hence $\varepsilon_x \propto \langle H_x\rangle$, the ring average of the dispersion function weighted by beta functions. The $\gamma^2$ scaling means equilibrium emittance grows quadratically with energy — the reason high-energy light sources are hard and why the LHC's hadron beams, immune to this mechanism, can be far brighter per particle. This is the fundamental emittance floor of any electron storage ring — the reason light sources need damping rings and why linac-based sources (FELs) bypass it. Prefactor conventions vary by $2\pi$ across texts — flagged. [Level B; D45-B36–B44, B43]

### 5.7.6 Validity and corrections

Classical formulas hold when $\hbar\omega_c \ll E$ (the quantum parameter $\chi = E_c/E \ll 1$); spin-dependent corrections enter at order $\chi$ (§5.8); coherent emission from bunch structure modifies the single-particle spectrum at long wavelengths (CSR, Part 4 §4.5.6). [Level A; D45-B15, B16, B43]

## 5.8 Sokolov–Ternov Polarization

### 5.8.1 The effect

Radiative spin-flip transitions are slightly asymmetric: electrons in a planar ring preferentially flip to spin **anti-parallel** to the guide field (positrons parallel), producing self-polarization. The buildup is exponential:

$P(t) = P_{eq}\left(1 - e^{-t/\tau_{ST}}\right)$, with asymptotic polarization $P_{eq} = \dfrac{8}{5\sqrt{3}} \approx 92.4\%$ (ideal planar ring, zero energy spread).

[Level A; D45-B16, D45-B51]

### 5.8.2 The polarization time

For an isomagnetic ring the Sokolov–Ternov rate is

$\tau_{ST}^{-1} = \dfrac{5\sqrt{3}}{8}\,\dfrac{\hbar\, r_e\,\gamma^5}{m_e\,\rho^3}$ (SI; $r_e = 2.818\times10^{-15}$ m),

generalizing to $\tau_{ST}^{-1} = (5\sqrt{3}/8)(\hbar r_e\gamma^5/m_eC)\oint ds/|\rho(s)|^3$ for non-isomagnetic lattices — the third synchrotron-radiation integral. The $\gamma^5/\rho^3$ scaling makes polarization a minutes-to-hours phenomenon in high-energy rings and utterly negligible in hadron machines (proton spin dynamics are instead governed by resonances — different physics, D22). [Level A; D45-B16, B51]

### 5.8.3 Departures from ideal

Real rings depolarize through spin resonances ($\nu_{spin} = G\gamma$ crossing integers/half-integers, $G$ the anomalous magnetic moment factor), betatron/ synchrotron spin-orbit coupling, and solenoidal fields; the Derbenev–Kondratenko formalism replaces $P_{eq}$ by a reduced $P_{DK}$ accounting for these. Sokolov–Ternov polarization underpinned the SLC and LEP polarization programs and remains central to polarized-light-source design. [Level A/B; D45-B16, B51]

## 5.9 Beam Lifetime Formulas

### 5.9.1 Beam–gas scattering

Elastic and inelastic scattering on residual gas removes particles from the beam:

$\dfrac{1}{\tau_{gas}} = n_g \sum_i f_i \langle\sigma_i v\rangle \approx n_g\,\bar\sigma_{loss}\,\beta c$,

with $n_g$ the gas density, $f_i$ species fractions, and $\bar\sigma_{loss}$ the loss cross-section (typically $10^{-24}$–$10^{-22}$ m² for nuclear/ Coulomb processes at relativistic energies). At $10^{-9}$–$10^{-8}$ Pa vacuum, $\tau_{gas}$ ranges from hours to days; ultrahigh vacuum is a first-order design parameter. [Level B; D45-B36–B41, D45-B51]

### 5.9.2 Touschek lifetime

Within a bunch, Coulomb scattering between particles transfers transverse momentum; particles scattered beyond the momentum acceptance are lost:

$\dfrac{1}{\tau_T} \propto \dfrac{N_b\,r_0^2\,c}{\gamma^3\,\varepsilon_x\varepsilon_y\,\sigma_z}\,\mathcal{F}(\text{acceptance})$,

scaling inversely with $\gamma^3$ — the strong reason colliders are "radiation-dominated" at high energy — and directly with bunch population $N_b$. The full expression involves the momentum-acceptance integral and the beam-beam/dynamic-aperture boundary, and is given in [D45-B42, B51]; Touschek is the limiting lifetime mechanism for dense low-$\gamma$ beams (light sources, injectors) and a significant contributor in hadron colliders at top energy. [Level B; D45-B42, B51]

### 5.9.3 Burn-off and injection lifetime

**Burn-off**: hadron colliders lose beam to nuclear collisions at the interaction points, $1/\tau_{burn} = \mathcal{L}\,\sigma_{inel}/N_b$-type (per beam), with $\sigma_{inel}$ the inelastic cross-section — the physics that gives the LHC its ~10–20 h store and motivates **top-up injection**. **Injection lifetime**: capture efficiency and injection-region losses set the refill rate; the balance of these four mechanisms — gas, Touschek, burn-off, injection — is the empirical beam-lifetime decomposition $1/\tau = \sum_i 1/\tau_i$ (Part 3 §3.10). In practice the *luminosity* lifetime $\tau_L = \mathcal{L}/(d\mathcal{L}/dt)$ differs from the particle lifetime because $\mathcal{L} \propto N^2$: a beam decaying exponentially in $N$ loses luminosity twice as fast, $\mathcal{L}(t) = \mathcal{L}_0 e^{-2t/\tau_N}$ in the burn-off-dominated regime — the factor-of-two that makes top-up injection essential for high-luminosity operation. [Level B; D45-B36–B44, B51]

## 5.10 Luminosity Formulas

### 5.10.1 Geometric luminosity

For two beams colliding head-on at frequency $f_{coll}$:

$\mathcal{L}_{geo} = \dfrac{n_b N_1 N_2 f_{coll}}{4\pi\sigma_x\sigma_y}$,

with $n_b$ bunches per beam, $N_{1,2}$ particles per bunch, and $\sigma_{x,y}$ the rms spot sizes at the interaction point. For identical beams $N_1=N_2=N$ colliding at $f_{coll} = f_{rev}$: $\mathcal{L} = n_b N^2 f_{rev}/(4\pi\sigma_x\sigma_y)$. For fixed-target or asymmetric collisions the formula generalizes with the appropriate beam densities and the $\sqrt{s}$ kinematic factors of Part 3 §3.9. The $1/(\sigma_x\sigma_y)$ scaling is why final-focus demagnification and emittance control dominate collider design — halving both spot sizes quadruples luminosity at fixed beam. [Level A; D45-B36–B44]

### 5.10.2 Corrections: crossing angle and hourglass

A crossing angle $\theta_c$ reduces the effective overlap: $\mathcal{L} \to \mathcal{L}_{geo}/\sqrt{1+(\theta_c\sigma_z/2\sigma_x)^2}$-type (hourglass/Piwinski factor), and finite bunch length $\sigma_z$ relative to the beta-function $\beta^* $ at the IP reduces luminosity through the **hourglass effect**: $\mathcal{L} \propto 1/\sqrt{1+(\sigma_z/\beta^*)^2}$-form. These corrections are $\mathcal{O}(10\%)$–$\mathcal{O}(1)$ factors in real colliders and drive the crab-cavity and crab-waist optics programs (Part 3 §3.9; Part 7 §7.2). [Level B; D45-B36–B44, B25, B30, B33]

### 5.10.3 Beam–beam limit

Each beam acts on the other as a lens; the incoherent tune shift per IP is, for round beams at high $\gamma$,

$\xi_{x,y} \approx \dfrac{N_b r_0}{2\pi\varepsilon_{n,x,y}}$ ($r_0 = e^2/4\pi\epsilon_0 m_ec^2$ the classical radius),

and the practical luminosity ceiling is set by $\xi$ approaching the dynamic-aperture/resonance limit ($\xi \sim 0.01$–$0.05$ per IP depending on the machine). The beam–beam interaction is simultaneously the luminosity's source and its limit — the central trade-off of collider physics, treated dynamically in Part 7 §7.2. [Level B; D45-B36–B44, B42]

### 5.10.4 Integrated luminosity and top-up

$\int\mathcal{L}\,dt$ — the physics yield — accumulates over stores; burn-off (§5.9.3) and burn-off-induced emittance growth set the store length, and **top-up injection** maintains $\mathcal{L}$ near its peak by continuously refilling the bunch train. For hadron colliders $\mathcal{L}$ decays roughly exponentially with the luminosity lifetime $\tau_L$, while for $e^+e^-$ machines it decays faster because beamstrahlung (§7.2) and quantum excitation degrade emittance even without particle loss. HL-LHC targets $\int\mathcal{L} \sim 3000$ fb⁻¹-class values (Level C pending design-report archive-check); the distinction between peak $\mathcal{L}$, average $\mathcal{L}$ over a fill, and integrated $\mathcal{L}$ over a year is a frequent source of confusion in facility reporting — the three differ by fill efficiency, turnaround time, and availability factors of typically 30–50%. [Level B/C; D45-B30, B34]

## 5.11 RF Cavity Equations

### 5.11.1 Cavity parameters

A resonant cavity is characterized by its resonant frequency $\omega_{rf}$, **shunt impedance** $R_s$ (voltage produced per unit power dissipated), quality factors $Q_0 = \omega U/P_{diss}$ ( unloaded) and $Q_L$ (loaded, including beam coupling), and the ratio $R/Q$ (geometric factor). Standing-wave and traveling-wave structures differ in field distribution and in how $R_s$, $Q$, and the synchronous-phase convention map onto beam dynamics; the two conventions are a perennial source of factor-of-2 confusion — flagged. [Level A; D45-B36–B44, B52, B53]

### 5.11.2 Voltage buildup and beam loading

The accelerating voltage seen by the beam is the superposition of the generator-driven field and the **beam-loading** field induced by the beam's own image currents:

$V_{cav} = \dfrac{V_{gen}}{1 + i(Q_L/Q_{ext})\cdot(\text{detuning terms})} - \dfrac{I_b R_s}{Q_L}\cdot F_{BL}$,

schematically — the beam induces a voltage opposing (or, with proper phasing, augmenting) acceleration, and the reactive part shifts the effective synchronous phase. Heavy beam loading limits achievable current in high-$Q$ systems and is the driver of low-$\beta$ cavity and higher-order-mode (HOM) dampers. [Level B; D45-B36–B44, D45-B42]

### 5.11.3 Lorentz force detuning and microphonics

The RF magnetic pressure deforms the cavity walls, shifting the resonance:

$\dfrac{\Delta f}{f} = K_L\,E_{acc}^2$ (Lorentz force detuning, $K_L$ a cavity constant),

while mechanical vibrations (microphonics, typically 10–100 Hz) modulate $f$ directly. Both must be compensated by the low-level RF feedback system (Part 7 §7.8) at the sub-degree phase and sub-Hz frequency level for stable beams. [Level B; D45-B36–B44, B52]

### 5.11.4 Cavity types and frequency scaling

RF frequencies span nine orders of magnitude across the field: electrostatic accelerators (§2.3) at DC–MHz, cyclotrons at tens of MHz, linacs and light-source rings at 100 MHz–several GHz, and XFEL linacs at 1.3–12 GHz (LCLS 1.3 GHz TESLA-type; CLIC 12 GHz normal-conducting). Higher frequency shortens the bucket in time and raises the shunt-impedance-per-length but shrinks aperture and increases surface losses ($P_{diss} \propto \omega^{1/2}$-type for normal conductors); superconducting technology reverses the trade by making $Q_0$ so large that gradient, not efficiency, is the limit. This is why SCRF dominates modern linac design (§5.11.5). [Level B; D45-B36–B44, B26, B28, B30]

### 5.11.5 Superconducting RF context

In superconducting cavities the same equations apply with $Q_0 \sim 10^{9}$–$10^{10}$ (vs $10^4$–$10^5$ normal-conducting), gradients limited by the superconducting critical surface (§3.15), quench, and field emission; the TESLA/ILC technology is the canonical implementation [D45-B26, D28, D30]. [Level B; D45-B26, B28, B30]

### 5.11.6 RF power and efficiency

The wall-plug-to-beam efficiency of an RF system is the product of source efficiency (klystrons ~40–65%, solid-state ~60–70%), waveguide/cavity coupling, and the fraction of stored energy delivered to the beam. For high-current rings the beam-loading term of §5.11.2 means a significant fraction of cavity voltage does work *on* the beam rather than being dissipated — the basis of energy-recovery linacs (§9.8), where the decelerating beam returns energy to the cavities and wall-plug power drops by an order of magnitude. [Level B; D45-B36–B44, B52]

## 5.12 Wakefields and Impedance

### 5.12.1 The impedance–wakefield duality

A relativistic bunch excites electromagnetic fields that trail behind it (**wakefields** $w(t)$ in time domain) or, equivalently, act on it through a frequency-dependent **impedance** $Z(\omega)$:

$Z(\omega) = \int_{-\infty}^{\infty} w(t)\,e^{i\omega t}\,dt$ (Fourier pair; sign conventions vary).

The duality — developed mathematically in Part 4 §4.5 — is the computational bridge: structure calculations give $Z(\omega)$, beam dynamics consumes $w(t)$. [Level A; D45-B36–B44, B42]

### 5.12.2 Loss factor and energy loss

A bunch loses energy $U = k_{loss}\,q^2 N^2$-type per passage, with the **loss factor**

$k_{loss} = \dfrac{1}{2\pi}\int_{-\infty}^{\infty} |\Lambda(\omega)|^2 Z(\omega)\,d\omega$ (schematic; conventions vary),

where $\Lambda(\omega)$ is the bunch spectrum (§3.12, Part 4 §4.5.2). High-frequency impedance is suppressed by long bunches ($|\Lambda|^2 \propto e^{-\omega^2\sigma_z^2/c^2}$); short bunches couple strongly to HOMs. [Level B; D45-B36–B44, B42]

### 5.12.3 Instability growth rates

Impedance drives collective instabilities whose growth rates scale as $\tau^{-1} \propto (I_b/\varepsilon_n)\cdot|Z/n|$-type for broadband impedance — the reason intensity frontier colliders are impedance-limited and why feedback systems (Part 7 §7.5) are mandatory. Head-tail, coupled-bunch, and microwave instabilities are the named phenomenologies (§3.13). [Level B; D45-B42, B44]

### 5.12.4 Space charge

At low energy the beam's own space-charge field dominates: a defocusing, amplitude-dependent force scaling as $1/\gamma^2$ — negligible at collider energies, dominant in injectors and light-source booster rings. Its Hamiltonian enters the same framework through the self-consistent potentials of §5.2.1. [Level A; D45-B36–B44, D45-B42]

### 5.12.5 Impedance sources and classification

The impedance of a vacuum chamber is the sum of identifiable contributions, each with a characteristic frequency signature: **space charge** (low-frequency, $1/\gamma^2$-suppressed); **resistive wall** ($Z \propto (1+i)/\sqrt{\omega}$-type for a conducting pipe — the dominant broadband impedance of most rings); **narrowband resonances** from RF cavities and their higher-order modes (HOMs, typically 100 MHz–10s of GHz); **geometric discontinuities** (bellows, steps, buttons — short-range wakes); and, in colliders, the **beam–beam** force treated separately (§5.10.3). Each source maps to a wake via the Fourier pair of §5.12.1, and each has a corresponding mitigation: higher-conductivity walls or coatings (NEG), HOM dampers, smoother chambers, and feedback (§7.5). [Level B; D45-B36–B44, D45-B42]

## 5.13 Undulator and Wiggler Radiation

### 5.13.1 The undulator parameter

A periodic magnetic structure of period $\lambda_u$ and peak field $B$ is characterized by

$K = \dfrac{eB\lambda_u}{2\pi m_e c} \approx 0.934\,B[\mathrm{T}]\,\lambda_u[\mathrm{cm}]$,

the ratio of magnetic to rest energy — $K \lesssim 1$ defines an undulator (quasi-monochromatic radiation), $K \gg 1$ a wiggler (bending-magnet-like continuum). [Level A; D45-B43, B51]

### 5.13.2 Harmonic structure

On-axis, radiation appears at odd harmonics of the fundamental

$\lambda_n = \dfrac{\lambda_u}{2n\gamma^2}\left(1 + \dfrac{K^2}{2} + \gamma^2\theta^2\right)$,

with $n = 1,3,5,\ldots$ on axis; the $1+K^2/2$ term is the longitudinal-motion (figure-8) correction. The critical energy of the insertion device $E_c \propto \hbar c\gamma^2 K/(\lambda_u(1+K^2/2)^{3/2})$-type sets the photon-energy reach; angular divergence $\sim 1/(\gamma\sqrt{N_u})$ gives the extreme brightness that makes third-generation light sources and XFELs possible (§2.9, §3.14). [Level A; D45-B43, B51]

### 5.13.3 Brightness

Spectral brightness $B_\gamma \propto \dot N_\gamma/[(\Delta\lambda/\lambda)\,\varepsilon_x\varepsilon_y]$ — photons per second per bandwidth per unit phase-space area — is the figure of merit linking beam emittance (§3.4) to photon utility, and the quantity that FELs circumvent via coherence (§5.14). [Level B; D45-B43, B51]

### 5.13.4 Undulator vs wiggler vs bending magnet

The three insertion-device regimes differ quantitatively, not just in $K$: a bending magnet radiates a smooth continuum critical energy $E_c \propto \gamma^3/\rho$; a wiggler ($K \gg 1$, many periods) produces the same continuum but $N_u$ times brighter by coherence of the periodic field; an undulator ($K \lesssim 1$) produces narrow harmonics whose brightness scales as $N_u^2$ per harmonic — the coherent enhancement that made third-generation light sources revolutionary. The transition is not sharp: "wiggler" and "undulator" are operational labels at $K \sim 1$–$2$, and real devices span the range (APPLEX, for example, operates at intermediate $K$). The undulator's effect on the ring — energy loss per pass, transverse kick, detuning — must be compensated in lattice design (§3.14, §7.9). [Level B; D45-B36–B44, D45-B43, B51]

## 5.14 Free-Electron Laser Gain

### 5.14.1 The FEL mechanism

An electron beam traversing an undulator radiates coherently when its microbunching (at the radiation wavelength) is self-consistently amplified by the radiation field — the Madey gain mechanism [D45-B73–B75]. The exponential small-signal gain of SASE is governed by the dimensionless **FEL parameter**

$\rho_{FEL} = \dfrac{1}{2}\left(\dfrac{I_b}{I_A}\cdot\dfrac{r_e\lambda_u}{\pi\gamma}\cdot\dfrac{K^2 J_0^2(\xi) + J_1^2(\xi)}{2}\right)^{1/3}$-type (conventions vary; $I_A = 17$ kA the Alfvén current),

with gain length $L_G \approx \lambda_u/(4\pi\sqrt{3}\,\rho_{FEL})$ and saturation power $P_{sat} \sim \rho_{FEL} P_{beam}$. [Level B; D45-B17, B23, B24, D45-B73]

### 5.14.2 SASE vs seeded

**SASE** starts from shot noise and reaches saturation in $\sim 20$–$30$ gain lengths, producing high peak brightness but partial temporal coherence. **Seeded** FELs inject an external coherent seed (laser or HHG), reaching full coherence at lower power but limited to seed harmonics. Harmonic cascades and self-seeding extend the scheme to shorter wavelengths. The foundational SASE theory is Bonifacio–Casagrande–Huang–Pellegrini [D45-B17]; the canonical reviews are Huang–Kim [D45-B24] and McNeil–Thompson [D45-B23]. [Level B; D45-B17, B23, B24]

### 5.14.3 Slippage and cooperation length

The radiation slips ahead of the electrons by one wavelength per undulator period; over the **cooperation length** $L_c = \lambda_r/(4\pi\rho_{FEL}^2)$-type the electrons and radiation exchange energy efficiently. Slippage sets the minimum bunch length and the attosecond-pulse capabilities of modern XFELs, and it is why SASE start-up is a *noise* process: the radiation must slip through the electron bunch to find the microbunching that seeds exponential growth — a delay of roughly one cooperation length that sets the effective start-up distance. [Level B; D45-B23, B24, B25]

### 5.14.4 SASE start-up and saturation statistics

In SASE the initial radiation is shot noise — the random microbunching of the electron distribution — and the first ~$10$–$20$ gain lengths are a linear amplification regime where output power grows as $e^{z/L_G}$. Saturation occurs when the radiation power becomes comparable to $\rho_{FEL}$ times the beam power, at which point the simple exponential picture fails and the electron beam is left with a large correlated energy spread. The result — demonstrated at FLASH (2007), LCLS (2009), FERMI (2011), and the hard-X-ray FELs that followed (§2.9, §2.10) — is peak brightness $10^{10}$–$10^{12}$ times that of incoherent undulator radiation, at the cost of pulse-to-pulse fluctuations that seeded schemes are designed to suppress. [Level B; D45-B17, B21, B22, B23, B24]

## 5.15 Equation Catalog

The master table of Part 5 — each entry states the conventional name, expression, key symbols, SI units, and validity class. (Symbol definitions follow RECONNAISSANCE §5.)

| # | Name | Expression | Units / validity |
|---|------|-----------|------------------|
| 5.1 | Lorentz force | $\mathbf{F} = q(\mathbf{E}+\mathbf{v}\times\mathbf{B})$ | N; exact classical |
| 5.1 | Relativistic work | $dE/dt = q\,\mathbf{v}\cdot\mathbf{E}$ | W; exact |
| 5.1 | Magnetic rigidity | $B\rho = p/q$; $p[\mathrm{GeV}/c]=0.2998B[\mathrm{T}]\rho[\mathrm{m}]$ | T·m; exact |
| 5.2 | Relativistic Hamiltonian | $H = \sqrt{(\mathbf{p}-q\mathbf{A})^2c^2+m^2c^4}+q\phi$ | J; exact |
| 5.3 | Betatron equation | $x''+K_x(s)x = 0$ | m⁻² for $K$; linear/paraxial |
| 5.3 | Courant–Snyder stability | $|\mathrm{Tr}\,M_T/2|<1$ | dimensionless; linear |
| 5.3 | Twiss invariant | $J_x = \gamma_xx^2+2\alpha_xxp_x+\beta_xp_x^2$ | m·rad (normalized) |
| 5.4 | Synchrotron eq. | $\ddot\phi = -\Omega_s^2(\sin\phi-\sin\phi_s)$ | pendulum; $\eta\cos\phi_s<0$ stable |
| 5.4 | Synchrotron tune | $Q_s = \sqrt{hqV_{rf}|\eta\cos\phi_s|/(2\pi\beta^2E_s)}$ | dimensionless; small-amplitude |
| 5.4 | Slip factor | $\eta = \alpha_c - 1/\gamma^2$ | dimensionless; exact (linear compaction) |
| 5.4 | Bucket area | $A_b = 16\beta^2E_s\Omega_s/(h\omega_0|\eta|)$ [$\phi,\Delta E$] | eV·rad; stationary bucket |
| 5.4 | Energy acceptance | $\Delta E_{max} = \beta\sqrt{2qV_{rf}E_s/(\pi h|\eta|)}Y(\phi_s)$ | eV; separatrix |
| 5.5 | Dispersion eq. | $D_x''+K_xD_x = 1/\rho$ | m; linear |
| 5.5 | Momentum compaction | $\alpha_c = C^{-1}\oint(D_x/\rho)ds$ | dimensionless |
| 5.5 | Transition energy | $\gamma_t = \alpha_c^{-1/2}$ | dimensionless |
| 5.6 | Chromaticity | $\xi_x = dQ_x/d\delta$; $\xi_x = (4\pi)^{-1}\oint\beta_x[\Delta k_x+k_2D_x]ds$ | dimensionless; linear |
| 5.7 | SR power | $P = e^2c\gamma^4/(6\pi\epsilon_0\rho^2)$ | W; classical, $\beta\to1$ |
| 5.7 | Energy/turn | $U_0 = e^2\gamma^4/(3\epsilon_0\rho) = C_\gamma E^4/\rho$ | J; classical |
| 5.7 | Critical energy | $E_c = (3/2)\hbar c\gamma^3/\rho$ | eV; classical |
| 5.7 | Damping time | $\tau_i^{-1} = U_0f_{rev}j_i/(2E_s)$, $\sum j_i = 4$ | s; partition convention-dependent |
| 5.7 | Equilibrium emittance | $\varepsilon_x = C_q\gamma^2\langle H_x\rangle/(4\pi)$ | m·rad; prefactor convention-dependent |
| 5.8 | Sokolov–Ternov | $\tau_{ST}^{-1} = (5\sqrt3/8)\hbar r_e\gamma^5/(m_e\rho^3)$; $P_{eq}=8/(5\sqrt3)$ | s, dimensionless; isomagnetic |
| 5.9 | Beam–gas lifetime | $1/\tau_{gas} = n_g\bar\sigma_{loss}\beta c$ | s; cross-section dependent |
| 5.9 | Touschek | $1/\tau_T \propto N_br_0^2c/(\gamma^3\varepsilon_x\varepsilon_y\sigma_z)$ | s; scaling form |
| 5.10 | Geometric luminosity | $\mathcal{L} = n_bN^2f_{rev}/(4\pi\sigma_x\sigma_y)$ | cm⁻²s⁻¹; head-on, uncorrected |
| 5.10 | Beam–beam tune shift | $\xi_{x,y} \approx N_br_0/(2\pi\varepsilon_{n,x,y})$ | dimensionless; round-beam high-$\gamma$ |
| 5.11 | Shunt impedance | $R_s = V^2/(2P_{diss})$-type | Ω; standing-wave convention |
| 5.11 | Quality factor | $Q_0 = \omega U/P_{diss}$ | dimensionless |
| 5.11 | Lorentz detuning | $\Delta f/f = K_LE_{acc}^2$ | dimensionless; per cavity |
| 5.12 | Impedance–wake duality | $Z(\omega) = \int w(t)e^{i\omega t}dt$ | Ω; Fourier pair |
| 5.13 | Undulator K | $K = eB\lambda_u/(2\pi m_ec) \approx 0.934B[T]\lambda_u[\mathrm{cm}]$ | dimensionless |
| 5.13 | Harmonic wavelength | $\lambda_n = \lambda_u(1+K^2/2+\gamma^2\theta^2)/(2n\gamma^2)$ | m |
| 5.14 | FEL parameter | $\rho_{FEL} \sim [(I_b/I_A)(r_e\lambda_u/\gamma)]^{1/3}$ | dimensionless; SASE conventions vary |
| 5.14 | Gain length | $L_G \approx \lambda_u/(4\pi\sqrt3\,\rho_{FEL})$ | m; exponential-gain regime |

*Table 5.15.1 — Part 5 equation catalog. Entries marked "convention-dependent" have factor-of-$2\pi$ or sign differences across the canonical texts [D45-B36–B44]; the physical content is unambiguous but numerical application requires fixing conventions explicitly — a recurring theme in accelerator physics pedagogy.*

---

## Worked Examples

### Worked Example 14 — Magnetic rigidity and the LHC bending scale (real numbers)

For a 7 TeV proton ($p \approx 7000$ GeV/c, $|q| = e$) in an LHC main dipole at $B = 8.3$ T (design-point values Level C pending B35 archive-check):

$B\rho = p/(0.2998) = 7000/0.2998 = 23{,}349$ T·m $\Rightarrow \rho = B\rho/B = 23{,}349/8.3 = 2813$ m.

Unit check: $B\rho$ in T·m; $p$ in GeV/c; the 0.2998 factor carries units (GeV/c)/(T·m). ✓ The result matches the LHC bending radius ($\sim 2804$ m, Level C) — the consistency check that the machine's geometry, field, and energy are mutually consistent. For electrons at the same rigidity the energy would be only $\sim 7$ GeV (same $B\rho$, $p$ identical — rigidity depends on $p/q$, not mass): illustrating why lepton colliders need different geometries. [Level A for formula; Level C for parameters]

### Worked Example 15 — Synchrotron radiation loss and critical energy for LHC protons (real numbers)

For LHC protons at $E = 7$ TeV: $\gamma = E/m_pc^2 = 7{,}000/0.938 = 7461$, $\gamma^4 = 3.10\times10^{15}$; bending radius $\rho \approx 2804$ m (Level C pending B35).

Energy loss per turn: $U_0 = e^2\gamma^4/(3\epsilon_0\rho) = (1.602\times10^{-19})^2(3.10\times10^{15})/(3\times8.854\times10^{-12}\times2804)$ J $= 7.95\times10^{-23}/7.45\times10^{-8} = 1.07\times10^{-15}$ J $= 6.7$ keV.

Critical energy: $E_c = (3/2)\hbar c\gamma^3/\rho = 1.5\times197.3\times10^{-9}\ \mathrm{eV\,m}\times(4.15\times10^{11})/2804 = 43.8$ eV.

Unit check: $e^2/(4\pi\epsilon_0)$-type SI combinations give joules; $\hbar c$ in eV·m gives eV. ✓ Interpretation: LHC protons lose only ~7 keV/turn (vs ~3 GeV/turn for LEP electrons at similar $\gamma$ — the $(m_e/m_p)^4 \approx 8\times10^{-14}$ mass scaling), and the photons are extreme-ultraviolet, not X-rays — why synchrotron radiation is a heating/vacuum concern at the LHC but a resource at lepton machines. This tiny $U_0$ is why hadron colliders are "radiation-transparent" while $e^+e^-$ colliders hit the radiation wall (§2.8). [Level A for formulas; Level C for parameters]

### Worked Example 16 — Synchrotron tune, energy acceptance, and bucket area (constructed example)

Consider a light-source-class ring: $E_s = 1$ GeV ($\beta \approx 1$), total RF voltage $V_{rf} = 1$ MV, harmonic $h = 1$, slip factor $|\eta| = 10^{-3}$, $f_{rev} = 1$ MHz ($\omega_0 = 2\pi\times10^6$), stationary bucket $\phi_s = 0$.

Synchrotron tune: $Q_s = \sqrt{hqV_{rf}|\eta\cos\phi_s|/(2\pi\beta^2E_s)} = \sqrt{1\times10^6\times10^{-3}/(2\pi\times10^9)} = \sqrt{1.59\times10^{-7}} = 4.0\times10^{-4}$, so $\Omega_s = Q_s\omega_0 = 2.5\times10^3$ rad/s.

Energy acceptance: $\Delta E_{max} = \beta\sqrt{2qV_{rf}E_s/(\pi h|\eta|)} = \sqrt{2\times10^6\times10^9/(\pi\times10^{-3})} = \sqrt{6.37\times10^{17}} = 8.0\times10^8$ eV — i.e., $\sim 80\%$ of beam energy: an enormous bucket, illustrating how strongly $V_{rf}$ and $|\eta|$ control acceptance. (Check via $2\beta^2E_s\Omega_s/(h\omega_0|\eta|) = 2\times10^9\times2500/(6.28\times10^6\times10^{-3}) = 8.0\times10^8$ eV ✓.)

Bucket area: $A_b = 16\beta^2E_s\Omega_s/(h^2\omega_0^2|\eta|) = 16\times10^9\times2500/(3.95\times10^{13}\times10^{-3}) = 1.0\times10^3$ eV·s.

Unit check: $\Omega_s$ [rad/s], $\omega_0$ [rad/s] — radians dimensionless; $A_b$ in eV·s. ✓ Interpretation: increasing $V_{rf}$ by 4× doubles $Q_s$ and $\Delta E_{max}$ and quadruples $A_b$ — the lever arms of RF system design. Note this toy has $|\eta|$ fixed; real machines near transition see $\eta \to 0$ and the bucket collapses — the transition-crossing problem. [Level A for formulas; numerical example constructed for pedagogy]

### Worked Example 17 — Geometric luminosity of a collider (real numbers)

For an LHC-like pp collider at design (parameters Level C pending B35/B30 archive-check): $n_b = 2808$ bunches/train, $N = 1.15\times10^{11}$ protons/bunch, $f_{rev} = 11.2$ kHz, IP spot sizes $\sigma_x \approx \sigma_y \approx 16$ $\mu$m (with $\beta^* = 0.55$ m, $\varepsilon_n \approx 3.75$ $\mu$m — Level C representative).

$\mathcal{L}_{geo} = n_bN^2f_{rev}/(4\pi\sigma_x\sigma_y) = 2808\times(1.15\times10^{11})^2\times1.12\times10^4/(4\pi\times(16\times10^{-6})^2)$

Numerator: $2808\times1.32\times10^{22}\times1.12\times10^4 = 4.16\times10^{29}$ s⁻¹. Denominator: $4\pi\times2.56\times10^{-10} = 3.22\times10^{-9}$ m². $\mathcal{L}_{geo} = 4.16\times10^{29}/3.22\times10^{-9} = 1.29\times10^{38}$ m⁻²s⁻¹ $= 1.29\times10^{34}$ cm⁻²s⁻¹.

The actual LHC design luminosity $\sim 1\times10^{34}$ cm⁻²s⁻¹ (Level C) is reproduced within the geometric estimate's accuracy — the residual difference being hourglass, crossing-angle, and beam–beam corrections of §5.10.2–5.10.3, which reduce $\mathcal{L}$ by factors of order unity. Unit check: $N^2f$ [s⁻¹]$/\sigma^2$ [m²] = m⁻²s⁻¹; conversion $1\ \mathrm{m}^{-2} = 10^{-4}\ \mathrm{cm}^{-2}$. ✓ Interpretation: luminosity scales as $N^2$ — doubling bunch intensity quadruples $\mathcal{L}$ — but beam–beam tune shift (§5.10.3) and burn-off (§5.9.3) cap $N$, which is why the intensity frontier is a balance, not a maximization. [Level B for formula; Level C for parameters]

---

## Figure Descriptions

- **Figure 5.3.1** — *Betatron phase-space ellipse and beta function.* Top: $\beta_x(s)$ around a FODO cell (maxima at quadrupoles, minima at drifts). Bottom: Courant–Snyder ellipse at three positions showing $\alpha_x$ rotation while $J_x$ is conserved. To be rendered in Part 13.
- **Figure 5.4.1** — *Synchrotron phase space and separatrix.* $(\phi, \Delta E)$ portrait for a stationary bucket ($\phi_s = 0$) and an accelerated bucket ($\phi_s = 60°$), showing the separatrix, stable fixed point, unstable fixed point at $\phi = \pi - \phi_s$, and the bucket-area reduction $Y(\phi_s)$. To be rendered in Part 13.
- **Figure 5.5.1** — *Dispersion function around a ring.* $D_x(s)$ over one superperiod: zero in straights/interaction points, peaks in bends; overlaid off-momentum closed orbits at $\delta = \pm 10^{-3}$. To be rendered in Part 13.
- **Figure 5.7.1** — *Synchrotron radiation spectrum.* $dI/d\omega$ vs $\omega/\omega_c$ with the $K_{5/3}$-integral shape, marking $E_c$, mean photon energy $0.33E_c$, and the exponential cutoff; inset shows the $\gamma^4/\rho^2$ power scaling. To be rendered in Part 13.
- **Figure 5.8.1** — *Sokolov–Ternov polarization buildup.* $P(t)/P_{eq}$ exponential approach to 92.4% with time constant $\tau_{ST}$; annotations for ring parameters scaling $\tau_{ST} \propto \rho^3/\gamma^5$. To be rendered in Part 13.
- **Figure 5.10.1** — *Luminosity geometry at an IP.* Beam spot ellipses, crossing angle $\theta_c$, beta function $\beta^*$, and hourglass envelope showing where $\sigma_z > \beta^*$ degrades overlap. To be rendered in Part 13.
- **Figure 5.14.1** — *FEL exponential gain and saturation.* Power vs undulator length showing noise start-up, exponential SASE regime with gain length $L_G$, and saturation at $P_{sat} \sim \rho_{FEL}P_{beam}$; slippage arrow indicating radiation–electron offset. To be rendered in Part 13.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          5 (Fundamental Laws, Principles & Equations — §§5.1–5.15 complete)
CURRENT CHAPTER:       Part 5 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (Inst-01); Part 2 §§2.1–2.3 (Inst-01);
                       Part 2 §§2.4–2.6 (Inst-02); Part 2 §§2.7–2.11 (Inst-03);
                       Part 3 §§3.1–3.8 (Inst-04) + §§3.9–3.17 (Inst-05, Part 3
                       complete); Part 4 §§4.1–4.10 (Inst-06, Part 4 complete);
                       Part 5 §§5.1–5.15 (this installment: §5.1 Lorentz
                       force, relativistic EOM, magnetic rigidity; §5.2
                       Hamiltonian, canonical momentum, conservation laws;
                       §5.3 betatron/Courant–Snyder equation, stability,
                       Twiss; §5.4 synchrotron equation, slip factor,
                       synchrotron tune, bucket area, energy acceptance;
                       §5.5 dispersion, momentum compaction, transition
                       energy; §5.6 chromaticity sources & sextupole
                       correction; §5.7 SR power U_0, critical energy,
                       damping partition, quantum excitation equilibrium
                       emittance; §5.8 Sokolov–Ternov P_eq=8/(5√3),
                       τ_ST∝ρ³/γ⁵; §5.9 beam–gas/Touschek/burn-off/
                       injection lifetimes; §5.10 geometric luminosity,
                       hourglass/crossing-angle, beam–beam ξ, integrated
                       luminosity/top-up; §5.11 shunt impedance, Q factors,
                       beam loading, Lorentz detuning, microphonics,
                       SCRF context; §5.12 impedance–wake duality, loss
                       factor, instability growth scaling, space charge;
                       §5.13 undulator K, harmonics, brightness; §5.14
                       ρ_FEL, gain length, SASE vs seeded, slippage;
                       §5.15 equation catalog table 5.15.1)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.12 (controversies, deferred to Part 2
                       close-out or Part 14); Parts 6–15 (see
                       plan/TOC_AND_ALLOCATION.md); Installments 08–11
                       (note: TOC installment/part alignment shifted by
                       one after the Part-3 split across Inst-04/05 —
                       actual sequence is Inst-08=Part 6, Inst-09=Part 7,
                       Inst-10=Parts 8+9, Inst-11=Parts 10+11+12,
                       Inst-12=Parts 13+14+15)
ACTUAL WORD COUNT:     8,087 (wc -w, verified post-write)
SOURCES CONSULTED:     [D45-B8, B9, B10, B12, B13, B15, B16, B17, B23, B24,
                       B25–B35 (design reports, archive-check flags),
                       B36–B44 canonical texts, B45 Jackson, B46 L&L,
                       B47–B50 mechanics, B51 PDG, B52–B53 CAS/USPAS,
                       B56–B57 CODATA/BIPM, B58 Oats, B59 Smirnov & Petrov,
                       B60 Guignard, B63–B64 synchrotron-principle
                       reprints, B73–B75 FEL primaries, B76 Bohm–Foldy,
                       B77 Dennison–Berlin, B78 Veksler PR]
IMPORTANT CONCEPTS ESTABLISHED: Lorentz force & relativistic EOM;
                       magnetic rigidity p[GeV/c]=0.2998Bρ; relativistic
                       Hamiltonian & canonical momentum; conservation
                       laws (energy, canonical angular momentum, Liouville);
                       betatron equation & Courant–Snyder stability
                       |Tr M_T/2|<1; Twiss parameters & beta functions;
                       synchrotron pendulum equation; slip factor
                       η=α_c−1/γ²; transition energy γ_t; synchrotron
                       tune Q_s; stability condition ηcosφ_s<0
                       (convention-dependent); bucket area
                       A_b=16β²E_sΩ_s/(hω_0|η|); energy acceptance
                       ΔE_max=β√(2qV_rfE_s/(πh|η|))Y(φ_s); dispersion
                       D_x''+K_xD_x=1/ρ; α_c, γ_t; chromaticity ξ=dQ/dδ
                       with sextupole correction k_2D_x; SR power
                       P=e²cγ⁴/(6πε₀ρ²); U_0=C_γE⁴/ρ with
                       C_γ=8.85e-5 GeV⁻³m (electrons); E_c=(3/2)ℏcγ³/ρ;
                       damping τ_i^{-1}=U_0f_rev j_i/2E_s, Σj=4;
                       equilibrium emittance ε_x=C_qγ²⟨H_x⟩/4π;
                       Sokolov–Ternov τ_ST^{-1}=(5√3/8)ℏr_eγ⁵/(m_eρ³),
                       P_eq=8/(5√3); beam–gas/Touschek/burn-off/
                       injection lifetime decomposition; geometric
                       luminosity ℒ=n_bN²f_rev/(4πσ_xσ_y);
                       hourglass & crossing-angle corrections;
                       beam–beam ξ≈N_br_0/(2πε_n); shunt impedance,
                       Q_0, R/Q, beam loading, Lorentz detuning
                       Δf/f=K_LE_acc²; impedance–wake Fourier duality;
                       loss factor; space-charge ∝1/γ²; undulator
                       K=0.934Bλ_u; harmonic λ_n; FEL ρ_FEL,
                       L_G≈λ_u/(4π√3ρ), P_sat∼ρP_beam
WORKED EXAMPLES THIS INSTALLMENT: WE-14 magnetic rigidity & LHC bending
                       scale (7 TeV p → Bρ=23349 T·m → ρ=2813 m at
                       8.3 T; Level C parameters); WE-15 LHC proton SR
                       (γ=7461 → U_0=6.7 keV/turn, E_c=43.8 eV; mass
                       scaling vs LEP; Level C parameters); WE-16
                       synchrotron tune/acceptance/bucket for toy ring
                       (1 GeV, 1 MV, h=1, |η|=1e-3 → Q_s=4.0e-4,
                       ΔE_max=8.0e8 eV, A_b=1.0e3 eV·s); WE-17
                       geometric luminosity LHC-like (n_b=2808,
                       N=1.15e11, σ=16 μm → ℒ_geo=1.29e34 cm⁻²s⁻¹,
                       Level C parameters)
FIGURES:               Figure 5.3.1 beta function & CS ellipse; Figure
                       5.4.1 synchrotron phase space/separatrix; Figure
                       5.5.1 dispersion function; Figure 5.7.1 SR
                       spectrum; Figure 5.8.1 Sokolov–Ternov buildup;
                       Figure 5.10.1 luminosity geometry; Figure 5.14.1
                       FEL gain curve — all described, to be rendered
                       in Part 13
CITATIONS USED:        D45-B8, B9, B10, B12, B13, B15, B16, B17, B23, B24,
                       B25, B26, B28, B30, B33, B34, B35, B36–B44, B45,
                       B46, B47, B48, B51, B52, B53, B56, B58, B59, B60,
                       B63, B64, B73, B74, B75, B76, B77, B78 — all keys
                       verified against plan/BIBLIOGRAPHY.md
IMPORTANT OPEN ITEMS:  LHC design-point values (WE-14/15/17: γ=7461,
                       ρ≈2804 m, B=8.3 T, n_b=2808, σ=16 μm) remain
                       Level C pending archive-check of B35/B30; several
                       Part-5 formulas carry sign/convention
                       dependencies (synchrotron stability condition,
                       damping partition numbers, equilibrium-emittance
                       4π prefactor, ρ_FEL normalization, shunt-
                       impedance standing/traveling convention) — flagged
                       inline, to be harmonized in Part 13 errata pass;
                       §2.12 controversies still deferred; "Kronig 1935"
                       tandem and "Bohm–Gross"→Bohm–Foldy (B76)
                       errata still await Part 13 audit pass — not
                       edited this installment
UNRESOLVED RESEARCH QUESTIONS: none new; Part 5 closes the equation
                       archive — remaining physics questions (model
                       validity, collective-effect theory, FEL/plasma
                       regimes) are the subject of Part 6 frameworks
KNOWN ERRORS REQUIRING REVIEW: none new this installment; WE-16/17
                       numerical values are pedagogical (constructed
                       parameters, not facility claims); WE-14/15/17
                       facility parameters carried Level C per standing
                       flag
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-08.md — Part 6
                       Theoretical Frameworks & Models (~7,200 w
                       target per TOC_AND_ALLOCATION): §6.1 linear beam
                       dynamics (Courant–Snyder, Twiss); §6.2 nonlinear
                       dynamics (multipoles, resonance theory, dynamic
                       aperture, chaos); §6.3 collective effects
                       (Vlasov equation, impedance formalism, mode
                       analysis); §6.4 synchrotron-radiation theory
                       (classical, quantum corrections, spin); §6.5 FEL
                       theory (SASE, seeded, slippage, cooperation
                       length); §6.6 plasma-accelerator theory (LWFA/
                       PWFA, blowout, dephasing, emittance preservation);
                       §6.7 SCRF theory (cavity electrodynamics, surface
                       resistance, quench, field emission); §6.8 model
                       hierarchy (single-particle → collective →
                       coherent); §6.9 approximations and limits
                       (paraxial, thin-lens, smooth, rigid-bunch).
                       Check plan/TOC_AND_ALLOCATION.md Part 6 chapter
                       list for exact subsection breakdown.
```
