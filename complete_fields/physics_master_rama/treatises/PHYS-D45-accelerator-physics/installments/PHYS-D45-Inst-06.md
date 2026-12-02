---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-06.md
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
actual_word_count: "8,726 (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 6"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, special relativity, Hamiltonian mechanics, complex analysis; notation per plan/RECONNAISSANCE.md §5"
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
ACTUAL WORD COUNT:      8,726 (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 6
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, special relativity, Hamiltonian mechanics, complex analysis; notation per plan/RECONNAISSANCE.md §5
PRIMARY SUBJECTS:       Transfer-matrix beam optics; symplecticity and Liouville's theorem; Hill/Mathieu stability theory; Hamiltonian and action–angle formulation; perturbation theory and error fields; Fourier methods for bunches and impedances; beam statistics; special functions; complex analysis of impedance; numerical beam tracking; relativistic kinematics recap
RELATED DOMAINS:        PHYS-D03, D16, D20, D42, D44, D49
MATHEMATICAL REQUIREMENTS: Symplectic matrix algebra, Floquet theory, Mathieu stability diagrams, canonical transformations, Fourier–Kramers–Kronig relations, distribution moments, special functions, complex contour methods, symplectic integration
EXPERIMENTAL REQUIREMENTS: None assumed; measurement techniques documented where relevant
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (82 verified entries); Part 4 draws primarily on Tier-2 canonical texts [D45-B36–B44], Hamiltonian mechanics references [D45-B47–B50], and institutional notes [D45-B52, B53]
KNOWN LIMITATIONS:      Installments 07–11 pending; Parts 4–15 incomplete (§§4.1–4.10 now complete Part 4); beam-dynamics formulas given at framework level — physical consequences (tune shifts, growth rates, damping) deferred to Part 5; numerical tracking details deferred to PHYS-D42
NEXT INSTALLMENT:       PHYS-D45-Inst-07.md (Part 5 Fundamental Laws, Principles & Equations: §§5.1–5.15 — Lorentz force, Hamiltonian dynamics, betatron/synchrotron equations, dispersion, chromaticity, synchrotron radiation, Touschek/luminosity/RF/wakefield/FEL formulas, equation catalog)
```

**Installment:** 06 · **Parts covered:** Part 4 Mathematical Foundations (complete: §§4.1–4.10) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Installment 06 covers Part 4 in full — §§4.1–4.10. Part 3 fixed *what* the objects of accelerator physics are; Part 4 fixes *how to compute with them*. The organizing principle is the Hamiltonian structure identified in §3.3: a relativistic charged particle in a periodic lattice is a quasi-periodic Hamiltonian system, and every tool in this part is a specialization of that fact. §4.1 linearizes the dynamics into transfer matrices; §4.2 studies stability of periodic linear systems (Hill, Mathieu, Floquet); §4.3 restores the Hamiltonian structure and its invariants; §4.4 treats nonlinearities as perturbations; §4.5 moves to frequency domain, where impedance and wakefields live; §§4.6–4.8 supply the statistical, special-function, and complex-analysis machinery used throughout Parts 5–7; §§4.9–4.10 bracket the part with numerical and kinematic foundations. No new physics law is derived here — the *laws* are Part 5; the *methods* are this part. Each section states at its head which later section of the treatise consumes its results.)*

## 4.1 Vector and Matrix Formalism for Beam Optics

### 4.1.1 Beam coordinate system

Beam dynamics is formulated in a **curvilinear reference frame** $(x, y, s)$: $s$ measures arc length along the *reference orbit* (the closed ideal trajectory, §3.2.1), $x$ the horizontal deviation, and $y$ the vertical deviation. The coordinate system rotates with the reference orbit so that the design trajectory is always $x = y = 0$. The conjugate momenta are not the Cartesian velocities but the **canonical momenta** $p_x = P_x$, $p_y = P_y$, where $P_x$ is the horizontal component of the total (kinetic-plus-potential) momentum in the rotating frame. This system is what makes a ring look locally like a linac: to first order every element is translationally invariant in $s$. [Level A; D45-B36, B38, B59]

### 4.1.2 Canonical variables and their meaning

The state of a particle at position $s$ is the six-vector $(x, p_x, y, p_y, t, \delta)$ — or, in the paraxial approximation, the transverse pair $(x, p_x)$, $(y, p_y)$ with $p_x, p_y$ dimensionless normalized slopes $x' = p_x/P_0$ in the small-angle limit. The longitudinal degree of freedom is described by arrival-time deviation $t$ (or $z$) and relative energy/momentum deviation $\delta = (p - p_0)/p_0$. The choice of canonical pairs $(q, p)$ — rather than $(x, x')$ — is essential for exact symplecticity; using slopes alone destroys the Hamiltonian structure at second order in the deviation. [Level A; D45-B36–B41, B47]

### 4.1.3 Transfer matrices

Within the **paraxial approximation** — deviations small compared with the orbit radius, fields weakly varying across the beam — the equations of motion in each transverse plane are *linear* in the state vector:

$\begin{pmatrix} x(s) \\ x'(s) \end{pmatrix} = M(s) \begin{pmatrix} x_0 \\ x'_0 \end{pmatrix}$, with $M(s)$ a real $2\times2$ matrix, $\det M = 1$ for lossless elements.

The matrix formalism converts the differential-equation problem of §4.2 into matrix algebra: each lattice element contributes a known matrix, and the full ring is the ordered product of element matrices over one turn. This is the computational backbone of all lattice-design codes (MAD-X, ELEGANT, OPA — §4.9.7) and of every analytic optics estimate in Parts 5–7. [Level A; D45-B36–B41, B52, B53]

### 4.1.4 Symplectic matrices and Liouville's theorem

A $2n\times2n$ matrix $M$ is **symplectic** if $M^T J M = J$ with the canonical symplectic form $J$ (block-diagonal $\begin{pmatrix}0 & 1 \\ -1 & 0\end{pmatrix}$ per degree of freedom). For $n=1$ this reduces to $\det M = 1$. The physical content is **Liouville's theorem**: Hamiltonian flow preserves phase-space volume, so the determinant of the linearized map is unity and the beam's *emittance* (§3.4) — the phase-space area — is invariant under ideal linear transport. Every approximation that violates symplecticity (non-symplectic integrators, incorrect canonical pairs) introduces spurious emittance growth and is a recurring source of numerical artifacts. [Level A; D45-B36, B40, B47, B48]

### 4.1.5 Matrix composition

For a sequence of elements the total matrix is the ordered product $M = M_n M_{n-1} \cdots M_2 M_1$ (rightmost acts first on the state vector). In a periodic lattice, the **one-turn matrix** $M_T$ — the product over a full revolution — is the object whose trace determines stability: the Courant–Snyder stability condition $|\mathrm{Tr}\,M_T/2| < 1$ for each transverse plane. All optical functions — beta functions, phase advance, dispersion — are read off $M_T$ and its powers. [Level A; D45-B36–B41]

### 4.1.6 Thin-lens approximation

When an element's length is short compared with the betatron wavelength $L \ll \beta$, it is modeled as an **impulse**: a quadrupole of focal length $f$ acts as a thin lens with matrix $M_{\rm Q} = \begin{pmatrix}1 & 0 \\ -1/f & 1\end{pmatrix}$; a sextupole as a position-dependent kick. Thin-lens models make analytic design tractable (the FODO cell of §4.2) and are the standard starting point for lattice concept studies; they fail quantitatively for strong or long elements, where thick-element matrices (§4.1.7) are required. [Level A; D45-B36–B41]

### 4.1.7 Thick-element matrices

Exact matrices exist for the idealized uniform elements: **drift** $M_d = \begin{pmatrix}1 & L \\ 0 & 1\end{pmatrix}$; **quadrupole** $M_{\rm Q} = \begin{pmatrix}\cos(kL) & \sin(kL)/k \\ -k\sin(kL) & \cos(kL)\end{pmatrix}$ with $k = G/\rho$ the normalized gradient (§3.5.3); **dipole** including edge focusing. The thin-lens limit is recovered as $kL \to 0$. For realistic magnets with fringe fields, measured field maps, and longitudinal variation, the matrix is obtained either by integrating the equations of motion (§4.9) or by field-map integration — the two routes agree to design tolerance. [Level A; D45-B36–B41, B60]

### 4.1.8 Coupled motion and the 3×3/5×5/6×6 formalism

Real lattices break the planar symmetry: **x–y coupling** arises from rotated quadrupoles, solenoids, skew fields, and vertical dispersion; **dispersion couples to both transverse planes and to energy**. The general transverse motion uses a $4\times4$ (or, including energy spread and longitudinal, $5\times5$/$6\times6$) symplectic matrix with off-diagonal blocks. The 6×6 formalism — $(x, p_x, y, p_y, \delta, t)$ or equivalent — is what tracking codes propagate, and what defines the full **dynamic aperture** (§4.4.5) in coupled nonlinear lattices. Uncoupled-plane design is the exception, achieved deliberately by correction; the general case is the rule. [Level A; D45-B36, B37, B40, B60]

### 4.1.9 Invariants of the one-turn map

The symplectic one-turn matrix $M_T$ has invariants beyond $\det M_T = 1$: its eigenvalues $\lambda_i$ come in reciprocal pairs ($\lambda, 1/\lambda$ for stable oscillatory modes on the unit circle $e^{\pm i\mu}$), and the **Courant–Snyder invariant** — the quadratic form $\gamma x^2 + 2\alpha x x' + \beta x'^2$ — is conserved turn-by-turn for linear motion (§3.5.2, derived in Part 5 §5.3). The eigenvalue pair $e^{\pm i2\pi Q}$ defines the **tune** $Q$; the stability condition $|\mathrm{Tr}\,M_T/2| < 1$ is equivalent to the eigenvalues being complex conjugates on the unit circle. This spectral reading of $M_T$ is the bridge between §4.1 and §4.2's stability theory. [Level A; D45-B36, B38, B60]

## 4.2 ODE Methods: Oscillations and Stability

### 4.2.1 The betatron equation

Linear transverse motion reduces to Hill's equation (below) with periodic coefficient; in the smooth approximation it becomes the constant-coefficient **betatron equation** $x''(s) + K_x(s)\,x(s) = 0$ where $K_x = k_x(s)$ is the local focusing function (§3.5). For constant $K = (2\pi Q/C)^2$ the solution is a harmonic oscillation with wavenumber $\sqrt{K}$ — the betatron oscillation of §3.7.1 — and the transfer matrix over a focusing cell is the rotation-like matrix of §4.1. The betatron equation is the *paradigm* for all subsequent oscillator analyses in the treatise. [Level A; D45-B36–B41]

### 4.2.2 Hill's equation

The general linear transverse equation is **Hill's equation**: $x''(s) + K(s)\,x(s) = 0$ with $K(s + C) = K(s)$ periodic over the ring circumference $C$. Hill's equation governs not only betatron motion but, with a sign change, longitudinal synchrotron motion near the separatrix, and it is the standard form for any periodic-coefficient oscillator in physics. Its theory — Floquet solutions, stability charts — is classical (Whittaker; Mathieu theory) and is presented for beams in the canonical texts [D45-B36–B38, B41, B48, B49]. [Level A]

### 4.2.3 Floquet theory

**Floquet's theorem** states that solutions of a periodic linear ODE are $x(s) = e^{\mu s/C} u(s)$ with $u$ periodic — i.e., any solution is a periodic function times an exponential. For a symplectic one-turn matrix the Floquet exponents are purely imaginary ($\mu = \pm i 2\pi Q$) in stable motion, giving bounded quasi-periodic oscillation; real parts $\pm\alpha$ signal exponential growth — instability. The **Floquet/stability chart** — stability as a function of two lattice parameters — is the working diagram for lattice design. [Level A; D45-B36–B38, B50]

### 4.2.4 The Mathieu equation

The paradigmatic periodic-coefficient equation is the **Mathieu equation** $x'' + (a - 2q\cos 2\tau)x = 0$. Its stability diagram in the $(a, q)$ plane — bands of stability separated by instability tongues emanating from $a = n^2$ at $q = 0$ — is the universal picture for parametric oscillators, and it maps directly onto the FODO-cell stability condition (§4.2.5). Mathieu functions are also the exact solutions for the sinusoidally modulated focusing of certain lattices and for some RF-cavity mode problems. [Level A; D45-B36–B38, B48]

### 4.2.5 Stability diagrams and the FODO cell

The **FODO cell** — drift, focusing quadrupole, drift, defocusing quadrupole — is the minimal periodic lattice. Its thin-lens phase advance per cell satisfies $\sin^2(\mu/2) = kL^2/4$ (Worked Example 12), stability requires $0 < kL^2/4 < 1$, and the tune is $Q = \mu/(2\pi)\times N_c$ for $N_c$ cells per ring. The stability "tongues" of the Mathieu diagram become, in lattice language, the bands $|\mathrm{Tr}\,M_T/2| < 1$ plotted versus quadrupole strength and cell length — the diagram every lattice designer carries. Worked Example 12 (below) works one cell numerically. [Level A; D45-B36–B38]

### 4.2.6 Parametric resonance

**Parametric resonance** occurs when a system parameter is modulated at a frequency commensurate with the natural oscillation — the instability tongues of the Mathieu diagram correspond to drive orders $n = \mu/\pi$-type resonances. In accelerator language these are the **integer and half-integer resonances** of §3.7.3: when the tune $Q_x$ approaches $n/2$ or an integer, small periodic errors — magnet imperfections, space-charge forces, impedance — resonantly drive amplitude growth. The resonance condition and driving-term Fourier analysis are developed in §4.4.4; the stability framework here supplies the linear response. [Level A; D45-B36–B38, B42, B50]

### 4.2.7 The synchrotron equation

Longitudinal motion obeys a **nonlinear pendulum equation**: $\ddot\phi + (\Omega_s^2/\cos\phi_s)(\sin\phi - \sin\phi_s) = 0$-type, derived in Part 5 §5.4. Its structure — a cosine potential well (the RF bucket of §3.8) — supports bounded oscillation (synchrotron motion) below a separatrix energy and unbounded slip above it. Phase stability (McMillan, Veksler; Part 2 §2.6) is precisely the existence of a stable fixed point of this pendulum — the deepest historical example of stability theory in accelerators [D45-B8, B9, B63, B64, B78]. [Level A]

### 4.2.8 Small-amplitude approximation

For amplitudes well inside the separatrix, $\sin\phi \approx \phi$ and the synchrotron equation reduces to a harmonic oscillator with the **synchrotron tune** $Q_s$ — the small-oscillation frequency of §3.8.4. The harmonic approximation underlies the standard formulas for bucket area, bunch length, and momentum spread (Part 3 §3.8; Part 5 §5.4), all derived by expansion about the synchronous phase. Its validity limit — roughly the inner half of the bucket — is where nonlinear detuning (§4.2.9) takes over. [Level A; D45-B36–B38]

### 4.2.9 Large-amplitude effects: detuning and phase mixing

Away from small amplitude the pendulum's period lengthens with amplitude — **amplitude-dependent detune** — so particles at different amplitudes oscillate at different frequencies. This produces **phase mixing**: an initially coherent bunch filament filamentation (spreading) in phase space, the longitudinal analogue of transverse emittance growth by nonlinear detuning. Phase mixing is conservative (Liouville) but changes the *distribution* — it is why matched injection matters and why filamentation (§3.5.6) is a real operational concern rather than a loss mechanism. [Level A; D45-B36–B40]

## 4.3 Hamiltonian Formulation of Beam Dynamics

### 4.3.1 The relativistic Hamiltonian

The exact Hamiltonian for a charge $q$ in electromagnetic potentials is

$H = \sqrt{(\mathbf{p} - q\mathbf{A})^2 c^2 + m^2c^4} + q\phi$,

with $\mathbf{p}$ the canonical momentum. This single expression contains all beam physics: betatron motion (magnetic focusing), synchrotron motion (RF electric fields), and collective effects (self-fields entering $\mathbf{A}, \phi$). Accelerator design is the art of choosing potentials that produce desired Hamiltonian flow — the reason Hamiltonian mechanics is the native language of the field [D45-B36, B37, B45, B47]. [Level A]

### 4.3.2 Canonical momentum

The canonical momentum $\mathbf{P} = \mathbf{p}_{\rm kin} + q\mathbf{A}$ differs from the kinetic momentum $\gamma m \mathbf{v}$ by the field term — this is why $p_x$ in the beam frame includes the vector-potential contribution of the dipole field, and why the canonical angular momentum $P_\theta = \gamma m r v_\theta + q A_\theta r$ is conserved in axisymmetric fields. Conservation of canonical angular momentum is the deep reason strong-focusing rings can bend beams at all without net energy input. [Level A; D45-B36, B45, B47]

### 4.3.3 Hamilton's equations in the beam frame

With $s$ as independent variable (the "time" of accelerator physics), Hamilton's equations become $dx/ds = \partial H/\partial p_x$, $dp_x/ds = -\partial H/\2 -\partial H/\partial x$ (canonical pair structure). The paraxial Hamiltonian — expanded in powers of transverse deviation — separates into a zeroth-order design term and quadratic terms giving the linear betatron equation, plus higher-order terms giving nonlinearities, chromaticity, and dispersion. Part 5 §5.2 derives this expansion systematically; this section fixes the formalism it uses. [Level A; D45-B36, B47, B59]

### 4.3.4 Canonical transformations

**Canonical transformations** — changes of variables preserving Hamilton's equations — are generated by functions $F(q, P)$ with $p\,dq - H\,dt = P\,dQ - K\,dt$. The useful ones for beams: transformations to the *rotating frame* of the reference orbit; transformations to **Courant–Snyder coordinates** that make the one-turn map a pure rotation; and **normalizing transformations** that remove integrable nonlinearities order by order (§4.4.8). Generating-function formalism is the systematic machinery behind all perturbation theory in §4.4. [Level A; D45-B47, B48]

### 4.3.5 Action–angle variables for beams

Integrable Hamiltonian systems admit **action–angle variables** $(J, \theta)$: $J$ is the adiabatic invariant (the Courant–Snyder invariant for linear betatron motion; $J \propto \varepsilon$ up to normalization), $\theta$ advances uniformly at the betatron frequency. Action–angle form makes perturbation theory tractable: a perturbation periodic in $s$ couples to the motion through Fourier components of the Hamiltonian in the angle variables — the exact mechanism of resonance driving (§4.4.4). Beam distributions in action variables are the natural language of beam statistics (§4.6) and of nonlinear dynamics (Part 6 §6.2). [Level A; D45-B47, B48, B50]

### 4.3.6 First- and second-order perturbation theory

Standard perturbation theory expands $H = H_0 + \epsilon H_1 + \epsilon^2 H_2 + \cdots$. First order gives closed-form orbit shifts and tune shifts from error fields (§4.4.2); second order gives chromaticity and amplitude-dependent detuning (§4.4.3). The validity condition is that the perturbation be small over a coherence length — which fails near resonances, where perturbation theory must be resummed (normal forms, §4.4.8). This is the hierarchy used throughout Part 5–6. [Level A; D45-B36–B38, B50]

### 4.3.7 Lie-algebraic methods

A modern systematic formulation treats beam transport as **composition of symplectic maps**: each element is a near-identity symplectic transformation generated by a Lie operator $\exp(\hat{L}_F)$, and the full ring is a product of such exponentials. **Lie-algebraic perturbation theory** (Baker–Campbell–Hausdorff / Dragt–Forest methods) computes multi-turn effects — dynamic aperture, resonance driving terms — order by order without secular breakdown. It is the computational successor to the transfer-matrix method for nonlinear lattices and is introduced here only at framework level; applications belong to Part 6 §6.2. [Level A/B; D45-B36, B42, B50 — detailed methods deferred to Part 6 and D42]

### 4.3.8 Invariants of beam motion

The key invariants: the **Courant–Snyder invariant** $J_x = \gamma x^2 + 2\alpha x p_x + \beta p_x^2$ (linear transverse, exact for linear elements); the **adiabatic invariants** of slowly varying focusing (§4.3.5); **canonical angular momentum** in symmetric fields; and — approximate — the **longitudinal action** $J_s$ for synchrotron oscillation. Each invariant corresponds to a conservation law of the Hamiltonian; when perturbations break them, the corresponding *emittance* grows (§4.6.6). [Level A; D45-B36–B38, B47, B48]

## 4.4 Perturbation Theory and Error Fields

### 4.4.1 Multipole expansion of fields

Magnetic field errors are expanded in **multipoles**: in the transverse plane the scalar potential is $V(x,y) = \sum_{n} (b_n + i a_n)(x+iy)^n/n!$-type, giving pure multipole fields — dipole (bend), quadrupole (focus), sextupole (chromaticity), octupole (nonlinear detuning), decapole… — plus **skew** components for rotated fields. The multipole expansion is the universal language of magnet specification (field quality measured in units of $10^{-4}$ of the main field at reference radius) and of lattice correction (§4.4.6). [Level A; D45-B36–B38, B45, B59]

### 4.4.2 First-order perturbations

To first order, a localized field error $\Delta B$ produces an **orbit shift** $x_{\rm co}(s)$ proportional to its projection onto the beta function: $x_{\rm co}(s) \propto \sqrt{\beta(s)}\,\cos(\text{phase})$-type — errors at high-$\beta$ locations dominate closed-orbit distortion. The same machinery gives **tune shifts** from distributed focusing errors. Closed-orbit correction (§3.2.3) and first-order optics corrections are computed this way and implemented with corrector magnets — the daily work of machine physicists [D45-B52, B53]. [Level A; D45-B36–B38]

### 4.4.3 Second-order effects: chromaticity and nonlinearities

Second-order perturbation gives the **chromaticity** $\xi = dQ/d\delta$ (§3.7.2) — the tune shift with momentum — from the energy dependence of focusing, and the **amplitude-dependent detuning** that limits dynamic aperture. Nonlinear fields (sextupoles and above) shift the tune by amounts proportional to betatron amplitude squared — the mechanism of resonance crossing and filamentation. These second-order quantities are what separate a *designed* lattice from a *working* one. [Level A; D45-B36–B38]

### 4.4.4 Resonance driving terms

A perturbation with azimuthal periodicity drives a resonance when its Fourier component matches a betatron harmonic: the **resonance condition** $m Q_x + n Q_y + p Q_s = k$ (integers) is the content of §3.7.3 made quantitative. The **driving term** — the Fourier coefficient of the perturbing Hamiltonian in action–angle variables — determines the resonance's strength and width; near a strong resonance the stable fixed points can vanish (resonance overlap → chaos, §4.4.5). Fourier analysis of multipole errors along the ring is the practical diagnostic. [Level A; D45-B36–B38, B42, B50]

### 4.4.5 Dynamic aperture

The **dynamic aperture** is the boundary in phase space beyond which motion is unbounded — the practical acceptance of the ring (§3.7.4). Perturbation theory *predicts* it: resonances erode stable regions, resonance overlap destroys them (KAM-theorem breakdown → chaotic sea, D45-B50), and the aperture is set by the most dangerous resonance chain. Direct computation requires nonlinear tracking (§4.9); the perturbative picture explains *why* apertures shrink with intensity (space-charge detuning moves the tune onto resonances) and why correction of a few dominant multipoles recovers most of it. [Level A/B; D45-B36–B42, B50]

### 4.4.6 Error correction

Orbit correction (steering correctors), tune correction (quadrupole trims), chromaticity correction (sextupole families), and coupling correction (skew quadrupoles) are all first-order perturbation inversions: measure the response matrix (orbit/tune change per corrector), invert, apply. Iterative correction converges because the response is linear to excellent approximation; residual nonlinearities are handled by nonlinear correctors (octupoles) or by operational avoidance (tune steering away from resonances). This measurement–inversion loop is the practical content of §4.4.1–4.4.3. [Level A; D45-B36–B38, B52, B53]

### 4.4.7 Lie-algebraic perturbation theory

As in §4.3.7, the Lie-algebraic formulation provides a systematic, non-secular perturbation expansion: the one-turn map is factorized into normal-form (integrable) part plus a remainder that is computed order by order. This is the framework of modern dynamic-aperture optimization and of **frequency-map analysis** (measuring the tune footprint directly from tracking data). Detailed development is deferred to Part 6 §6.2. [Level B; D45-B36, B42, B50]

### 4.4.8 Normal forms

**Normal-form transformations** — successive canonical transformations that remove non-resonant terms order by order — reduce a perturbed Hamiltonian to a resonant normal form in which only the physically important terms survive. The technique explains *why* certain multipole corrections work and provides the analytic basis for resonance-overlap criteria (Chirikov-type estimates). It is the bridge between §4.4's perturbation theory and the nonlinear dynamics of Part 6. [Level A/B; D45-B48, B50]

## 4.5 Fourier Analysis for Beams

### 4.5.1 The bunch spectrum

The line charge of a bunch $\lambda(z)$ has Fourier transform $\Lambda(\omega) = \int \lambda(z) e^{-i\omega z/c}\,dz$; the **bunch spectrum** $|\Lambda(\omega)|^2$ is the frequency content that couples to impedances (§3.12). A Gaussian bunch of rms length $\sigma_z$ has spectrum $\propto \exp(-\omega^2\sigma_z^2/2c^2)$ — a Gaussian roll-off with cutoff frequency $\omega \sim c/\sigma_z$. Short bunches have broad spectra (couple to high-frequency impedances); long bunches couple only to low frequencies — the spectral view of why bunch length is a collective-effects parameter. [Level A; D45-B36, B42, B43]

### 4.5.2 Impedance as a frequency-domain quantity

The **impedance** $Z(\omega) = V(\omega)/I(\omega)$ — voltage per unit beam current at frequency $\omega$ — is the frequency-domain description of beam–structure interaction (§3.12). Each ring element (cavities, resistive wall, bellows, collimators) has a characteristic $Z(\omega)$: narrowband (HOM resonances) or broadband (space charge, resistive wall). The impedance formalism converts the time-domain problem of wakes into an algebra problem over the bunch spectrum — the standard tool for instability estimates (§3.13). [Level A; D45-B36, B42, B43]

### 4.5.3 Wakefields as a time-domain quantity

The **wake function** $w(t)$ — voltage left behind per unit charge of a leading particle, experienced by a trailing particle at delay $t$ — is the time-domain dual (§3.12.2). Longitudinal wake $w_\parallel(t)$ causes energy loss/compensation; transverse wake $w_\perp(t)$ drives transverse instabilities. Wake functions are computed from element geometry (resistive wall $\propto 1/\sqrt{t}$ singularity; cavity modes exponential) and are the direct output of time-domain electromagnetic solvers. [Level A; D45-B36, B42]

### 4.5.4 The impedance–wake Fourier duality

The impedance and wake are related by Fourier transform: $Z(\omega) = \int_0^\infty w(t) e^{i\omega t}\,dt$ (with appropriate normalization and the convention $Z(\omega) = \frac{1}{c}\int w(t)e^{i\omega t}dt$ used in the literature). This duality — already stated qualitatively in §3.12.3 — is now precise: broadband impedance corresponds to short-range wakes; narrowband resonances correspond to long-lived oscillatory wakes. Which representation is convenient depends on the problem: time-domain for single-bunch effects, frequency-domain for multi-bunch coupled-bunch modes (§3.13.4). [Level A; D45-B36, B42]

### 4.5.5 Kramers–Kronig relations

Causality — the wake must vanish for $t < 0$ — imposes **dispersion relations** on the impedance: the real and imaginary parts of $Z(\omega)$ are Hilbert-transform pairs (Kramers–Kronig), so measuring one determines the other. Practical consequence: impedance data cannot be fit arbitrarily — the real (resistive) and imaginary (reactive) parts are constrained, and broadband impedance models must satisfy these sum rules. Violations signal non-physical fits or missing physics (e.g., unmodeled radiation damping). [Level A/B; D45-B36, B42 — formal dispersion-relation treatment in §4.8]

### 4.5.6 Discrete Fourier methods

Numerical impedance/wake calculation uses **discrete Fourier transforms**: sample the bunch charge distribution, compute the spectrum, multiply by $Z(\omega)$, transform back to get the energy kick per turn. FFT-based methods (§4.9.6) are standard in codes; aliasing is controlled by zero-padding and by matching the frequency window to the physical impedance bandwidth. This is the practical engine of bunch-by-bunch instability simulations. [Level A/B; D45-B36, B42]

### 4.5.7 Spectral lines: radiation harmonics

The same Fourier machinery produces the **synchrotron radiation spectrum**: the radiation field of a particle on a periodic orbit is periodic in $s$, hence discrete in frequency — harmonics of the revolution frequency. In undulators (§3.14) the periodic magnetic structure produces the harmonic series $\lambda_n$ of §3.14.5; the harmonic content is the Fourier transform of the particle's trajectory in the periodic field — the deepest example of beam motion → radiation spectrum connection, treated in Part 7 §7.9 and Part 5 §5.13. [Level A; D45-B36, B43]

### 4.5.8 Coherent vs incoherent radiation

For a bunch of $N$ particles, radiation amplitudes add: **coherent** emission scales as $N^2$ when the bunch length is shorter than the radiated wavelength ($\sigma_z \ll \lambda$), **incoherent** as $N$ otherwise. The bunch form factor $|\Lambda(\omega)|^2$ interpolates: coherent synchrotron radiation (CSR) appears at long wavelengths ($\lambda \gtrsim \sigma_z$) and is a known instability driver (§3.13); at optical/X-ray wavelengths bunches are always incoherent. This coherent–incoherent boundary is a direct application of §4.5.1's spectrum. [Level A; D45-B36, B42, B43]

## 4.6 Statistics of Beams

### 4.6.1 The beam distribution function

The complete statistical description is the **6D distribution function** $f(\mathbf{x}, \mathbf{p})$ — the density in phase space, normalized to the particle number. Its evolution is governed by the **Vlasov equation** (collisionless) or Fokker–Planck (with scattering) — the kinetic theory deferred to Part 6 §6.3. Accelerator design works with *moments* of $f$ — sizes, angles, correlations — which is why the Gaussian and KV models below are so useful. [Level A; D45-B36, B39, B42]

### 4.6.2 The Gaussian (Gaussian–ellipsoid) beam

The **6D Gaussian** distribution — product of Gaussians in each degree of freedom with possible correlations — is the workhorse model: it is preserved by linear symplectic transport (convolution of Gaussians stays Gaussian), it has closed-form moments ($\langle x^2\rangle = \varepsilon\beta$-type relations), and it describes real beams well near the core. Most analytic estimates (luminosity §3.9, emittance §3.4, lifetime §3.10) assume Gaussian profiles. Deviations — non-Gaussian tails, halos — are the subject of §4.6.6. [Level A; D45-B36, B39, B42]

### 4.6.3 The KV (Kapchinskij–Vladimirskij) distribution

The **KV distribution** is uniform on the 4D ellipsoid $\gamma x^2 + 2\alpha x p_x + \beta p_x^2 + (\text{y-plane}) \le \varepsilon_0$ — a sharp-edged ellipsoid in transverse phase space with uniform density. It is the *exact* stationary solution of the Vlasov equation for a linear lattice with space-charge forces (the KV beam is the only self-consistent nonlinear equilibrium of simple form), which is why it underlies space-charge theory (§3.12, Part 6 §6.3). Real beams are never exactly KV, but KV provides the envelope equations and the space-charge tune-depression estimates used in booster design. [Level A; D45-B36, B39, B42]

### 4.6.4 Waterbag and other model distributions

The **waterbag** — uniform density inside a phase-space boundary, zero outside — is the simplest finite-extent model, used for quick estimates and for initializing tracking distributions. Other models: the **parabolic (semi-Gaussian) distribution**, the **binomial family** $f \propto (1 - J/J_0)^n$ interpolating Gaussian ($n\to$ large) to KV-like hard edge, and **measured distributions** (from profile monitors, §8.x) used directly in simulations. The choice of distribution matters for predictions sensitive to tails — Touschek lifetime, collimation efficiency, halo formation — and is a recurring Level-C uncertainty in quoted performance numbers. [Level A/B; D45-B36, B39, B42]

### 4.6.5 rms moments and the emittance definition

The **rms emittance** is defined from second moments: $\varepsilon_{\rm rms}^2 = \langle x^2\rangle\langle p_x^2\rangle - \langle x p_x\rangle^2$ (in normalized units), the determinant of the covariance matrix — the symplectic area of the beam's rms ellipse (§3.4.3). All beam statistics reduce to moment calculations: sizes are $\sqrt{\beta\varepsilon}$, divergences $\sqrt{\gamma\varepsilon}$, correlations $\alpha$. The moment formalism is exact for Gaussian beams and approximate for real beams, where higher moments (kurtosis, tail populations) carry the halo physics. [Level A; D45-B36, B39, B58]

### 4.6.6 Halo and non-Gaussian tails

The **halo** — particles at large amplitude beyond the Gaussian core — is where beam loss lives (§3.10.6). Halo formation mechanisms: resonance diffusion (§4.4.4), IBS heating (§3.10.3), space-charge, misalignments, and injection mismatch. Statistically, the halo is the non-Gaussian tail of $f$ — its population is typically 1–10% but dominates losses because collimators and apertures live at several rms. Beam-loss monitoring (§8.x) and collimation efficiency are halo statistics problems; halo suppression (scraping, collimation, feedback) is operational halo control. [Level A/B; D45-B36–B42]

### 4.6.7 Entropy and Liouville

**Phase-space entropy** $S = -\int f\ln f\,d\Gamma$ is conserved by collisionless Hamiltonian flow (Liouville) and *increases* under collisions (IBS, scattering) and radiation damping+quantum excitation (which together reach equilibrium). Entropy is the rigorous version of "emittance growth is irreversible": Hamiltonian transport can rearrange phase space but not compress it; only dissipative or stochastic processes change the entropy. This is why radiation damping (§5.7) must be paired with quantum excitation to give a *finite* equilibrium emittance rather than zero. [Level A; D45-B36, B42, B43, B47]

### 4.6.8 Coherent vs incoherent collective effects

The statistical distinction underlying all of Part 3's collective sections: **coherent** effects involve the bunch acting as a single charge (impedance, CSR, beam–beam); **incoherent** effects involve pairwise particle collisions (IBS, Touschek). The Vlasov equation (§4.6.1) is the collisionless limit; Fokker–Planck adds the collisional terms. The coherent/incoherent boundary determines which physics dominates at which energy and density — the organizing principle of Part 6 §6.3's model hierarchy. [Level A; D45-B36, B42]

## 4.7 Special Functions in Accelerator Physics

### 4.7.1 Bessel functions

**Bessel functions** $J_n(x)$ appear wherever cylindrical symmetry meets wave or field problems: cavity eigenmodes (TM/TE modes of RF cavities are Bessel-function radial profiles), the field of a line charge, and — most importantly — **undulator radiation**, where the spectrum's harmonic structure is governed by Bessel-function sums over the particle's trajectory harmonics [D45-B43, B45]. The Airy-function integrals of synchrotron radiation (§4.7.2) and the Bessel-function mode expansions of cavities (§4.7.5) together cover essentially all the special functions of classical accelerator physics. [Level A; D45-B43, B45]

### 4.7.2 Airy functions and the synchrotron spectrum

The **critical energy** $E_c = (3/2)\hbar\omega_c$ of synchrotron radiation is defined through the **Airy integral**: the single-particle spectrum $dI/d\omega \propto (\omega/\omega_c)\int_{\omega/\omega_c}^\infty K_{5/3}(\xi)d\xi$ involves modified Bessel functions, and its asymptotic forms involve Airy functions $Ai(x), Bi(x)$ — the functions of linear-potential problems that here arise because the radiation formation length samples a linearly varying field. The Airy-function machinery gives the universal spectral shape (rising $\propto \omega^{1/3}$ below $\omega_c$, exponential above) used for all bending-magnet and wiggler sources. [Level A; D45-B43, B45, B46]

### 4.7.3 Mathieu functions

The **Mathieu equation** of §4.2.4 has solutions — Mathieu functions (periodic and modified Mathieu functions) — that are tabulated and used wherever the periodic focusing is sinusoidal: certain FFAG and spiral-ring designs, RF-cavity mode calculations, and Paul-trap-type beam dynamics. In practice most lattices use FODO-like piecewise-constant focusing where transfer matrices suffice; Mathieu functions are needed when the focusing varies smoothly and periodically — e.g., in some FFAG geometries (§2.4.8). [Level A/B; D45-B36–B38, B48]

### 4.7.4 Legendre and associated Legendre functions

**Multipole fields** in 2D are naturally expressed via polar coordinates and **Legendre/associated Legendre functions**: the scalar potential of a pure multipole of order $n$ is $V_n \propto r^n \cos(n\theta)$ or $\sin(n\theta)$, which are the real parts of $z^n$ in complex notation — equivalently spherical-harmonic angular functions on the midplane. The multipole expansion of §4.4.1 is, in this language, a Legendre expansion of the field in the aperture. Associated Legendre functions also appear in the expansion of off-axis fields and in the theory of insertion devices' field errors. [Level A; D45-B45, B59]

### 4.7.5 Spherical harmonics and cavity fields

**RF cavity fields** are solutions of Maxwell's equations in cylindrical or spherical geometry — expansions in Bessel functions (azimuthal) and trigonometric functions (longitudinal), with the mode spectrum determined by boundary conditions. The $TM_{010}$ mode of a pillbox cavity — the workhorse accelerating mode — is a Bessel-function radial profile with a half-wave longitudinal dependence. Mode nomenclature, shunt impedance, and Q-factor formulas (Part 5 §5.11) all derive from these eigenfunction expansions. [Level A; D45-B36, B45]

### 4.7.6 Hypergeometric and other special functions

Less central but present: **hypergeometric functions** appear in exact solutions of certain field configurations (e.g., fields near pole tips, some plasma-acceleration profiles); **confluent hypergeometric** and **parabolic cylinder functions** in quantum treatments of radiation reaction and in the Airy-function asymptotics; **elliptic integrals** in exact synchrotron-radiation integrals over realistic orbits (wiggler spectra, betatron radiation in plasma accelerators — Part 7 §7.10). The treatise flags these as specialist tools used at specific points rather than as a general framework. [Level B; D45-B43, D45-B19, B20 — plasma-radiation integrals deferred to Part 7]

### 4.7.7 Elliptic integrals

**Elliptic integrals** enter where the trajectory in a periodic field is not sinusoidal: exact wiggler spectra (non-sinusoidal $B(s)$), betatron radiation in plasma bubbles (Part 7 §7.10), and certain nonlinear synchrotron-radiation integrals. They are a computational detail — available in every standard library — not a conceptual tool; noted here for completeness of the special-function inventory. [Level B; D45-B43, B19, B20]

### 4.7.8 Error functions and Gaussian profiles

The **error function** $\mathrm{erf}(x)$ and its relatives govern Gaussian-beam profiles: the fraction of beam inside an aperture, the convolution of Gaussian beams at an interaction point (the $\exp(-x^2/2\sigma^2)$ overlap integrals of luminosity §3.9.2), and the erf-shaped edge profiles of collimator scattering. Gaussian optics — where every profile is an erf — is the statistical baseline onto which non-Gaussian corrections (halo §4.6.6) are added. [Level A; D45-B36, B39, B51]

## 4.8 Complex Analysis

### 4.8.1 Complex impedance

Writing impedance as $Z(\omega) = R(\omega) + iX(\omega)$ separates dissipative (resistance — real power loss, heating) from reactive (reactance — stored energy, frequency shift) response. The complex formalism is essential because causality couples $R$ and $X$ (§4.5.5) and because instability growth rates depend on $\mathrm{Im}\,Z$ at specific frequencies while heating depends on $\mathrm{Re}\,Z$ — different parts of the same function control different physics. [Level A; D45-B36, B42]

### 4.8.2 Analytic continuation of impedance functions

Physical impedance functions are analytic in the upper half-plane of complex frequency (causality): they can be analytically continued to evaluate response at complex frequencies, which is how **growth rates** of instabilities are computed — the mode frequency is found as a pole of the dielectric function in the complex plane. Analytic continuation is also how the Kramers–Kronig relations are derived: the contour integral of an analytic function around the real axis relates $\mathrm{Re}\,Z$ and $\mathrm{Im}\,Z$. [Level A/B; D45-B36, B42]

### 4.8.3 Dispersion relations

The **dispersion relations** — integral equations relating the real and imaginary parts of a response function — are the mathematical statement of causality. For impedance: $\mathrm{Re}\,Z(\omega) = \frac{2}{\pi}\mathcal{P}\int_0^\infty \frac{\omega'\,\mathrm{Im}\,Z(\omega')}{\omega'^2 - \omega^2}d\omega'$ (principal value) and its conjugate. These constrain fits to measured impedance data and provide consistency checks on numerical impedance calculations (§4.9.6). [Level A; D45-B36, B42]

### 4.8.4 Cauchy integral theorem

The **Cauchy integral formula** — $f(z_0) = \frac{1}{2\pi i}\oint f(z)/(z-z_0)dz$ — underlies all contour methods used for impedance: closing contours in the upper half-plane picks up the poles that correspond to cavity modes (each HOM is a pole of $Z$ at its resonant frequency with residue giving the shunt impedance). The residue at each pole gives the mode's contribution to the wake — the rigorous derivation of why narrowband impedance ↔ long-lived wake (§4.5.4). [Level A; D45-B36, B45]

### 4.8.5 Residue theorem and mode decomposition

Deforming the Fourier integral into a sum over residues expresses the wake as a sum over cavity modes: $w(t) = \sum_n A_n e^{-\alpha_n t}\sin(\omega_n t + \phi_n)$-type — each HOM contributes a damped oscillatory wake with decay rate $\alpha_n = \omega_n/2Q_n$. This **mode decomposition** is how impedance budgets are built: each cavity's HOM spectrum is computed, each mode's contribution to beam loading and coupled-bunch instability is evaluated (§3.13.4), and the sum gives the total effect. [Level A; D45-B36, B42, B45]

### 4.8.6 Branch cuts and multi-valued functions

Some impedance functions have **branch cuts** — e.g., the resistive-wall impedance $Z \propto (1+i)/\sqrt{\omega}$ (skin-effect) has a square-root branch point at $\omega = 0$, and space-charge impedance has logarithmic branches. Branch-cut structure determines the short-time behavior of the wake (the $1/\sqrt{t}$ resistive-wall wake singularity) and the high-frequency asymptotics. Handling branch cuts correctly is a standard numerical-analysis task in impedance codes. [Level A/B; D45-B36, B42]

### 4.8.7 Complex potentials for 2D field problems

Two-dimensional magnetostatics uses **complex potentials**: the field of a 2D pole is the real part of $\log(z - z_0)$ or $(z-z_0)^{-n}$, and multipole expansions are Laurent series in the complex plane. This is the compact formulation behind the multipole expansion (§4.4.1) and behind conformal-mapping techniques for pole-shape optimization (Level B — specialized design tool). [Level A/B; D45-B45, B59]

## 4.9 Numerical Methods: Beam Tracking Introduction

### 4.9.1 Symplectic integrators

For long-term tracking (millions of turns), the integrator must preserve symplecticity — non-symplectic Runge–Kutta causes spurious emittance growth that mimics real diffusion. **Symplectic integrators** (leapfrog/Verlet, Yoshida higher-order compositions) exactly preserve phase-space volume and bound energy error; they are the standard for Hamiltonian systems (§4.3) and are used in all modern tracking codes [D45-B47, B48, B50]. The price is implicitness or lower order; the benefit is stability over arbitrarily long integration — essential for dynamic-aperture and lifetime studies. [Level A; D45-B36, B47, B48]

### 4.9.2 Thin-lens vs thick-element models

**Thin-lens models** (element = matrix impulse, §4.1.6) are fast and exact for weak elements; **thick-element models** (integrate through the element's field) are needed for strong focusing, fringe fields, and insertion devices. The standard approach: thin-lens for lattice design and optimization (thousands of configurations), thick-element or field-map tracking for final verification and for collective-effects studies where the intra-bunch structure matters. The choice is a trade-off between speed and fidelity that every simulation campaign manages. [Level A; D45-B36–B41]

### 4.9.3 Runge–Kutta and general ODE methods

For non-Hamiltonian or dissipative problems — radiation reaction, cooling, stochastic scattering — **Runge–Kutta** and other high-order ODE integrators are appropriate; they sacrifice symplecticity for accuracy on non-conservative systems. Adaptive step-size control is essential near resonances and separatrices where the dynamics is stiff. The treatise flags the integrator choice as a *physics decision*: symplectic for conservative beam dynamics, dissipative methods for radiation and scattering problems. [Level A; D45-B36, D45-B42, B50]

### 4.9.4 Particle-in-cell (PIC) methods

**PIC methods** — representing the beam as macroparticles and solving the fields on a grid — are the standard for *self-consistent* collective effects: space charge (§3.12), beam–beam (§3.9.3), plasma wakefields (Part 7 §7.10). The method couples particle pushing (Lorentz force) to field solution (Poisson/Vlasov) self-consistently. PIC is computationally expensive but captures physics that impedance models approximate; it is the workhorse of plasma-accelerator simulation [D45-B19, B20] and of detailed space-charge studies. [Level A/B; D45-B36, B19, B20, B42]

### 4.9.5 Monte Carlo methods

**Monte Carlo** techniques model stochastic processes: photon emission (synchrotron radiation as random recoils), scattering (IBS, Touschek, beam–gas), and initial distributions sampled from measured profiles. Radiation damping + quantum excitation is modeled as a stochastic process — the only way to reach the correct equilibrium emittance (§4.6.7). Monte Carlo is also used for error studies: random magnet errors, misalignments, and jitter are sampled to predict performance distributions. [Level A; D45-B36, B42, B43]

### 4.9.6 FFT-based impedance and field solvers

Frequency-domain methods use **FFT** to move between time and frequency domains efficiently: wakefield solvers compute $w(t)$ then FFT to $Z(\omega)$; instability analyses work in frequency domain; CSR and coherent radiation codes use FFT for the bunch spectrum (§4.5.1). FFT-based methods are the computational backbone of impedance budgets and of many collective-effects simulations. [Level A/B; D45-B36, B42]

### 4.9.7 Tracking codes

The ecosystem of beam-tracking codes: **MAD-X** (CERN; lattice design, optics, tracking), **ELEGANT** (SLAC; design and start-to-end linac tracking), **OPAL** (PSI; PIC and lattice tracking), **GPT** (general particle tracer; single-particle through fields), plus facility-specific codes. These implement §§4.1–4.6's mathematics: transfer matrices, symplectic tracking, multipole errors, collective effects. The treatise uses their *results* throughout Parts 5–7 but does not reproduce their documentation — full numerical-methods coverage is deferred to PHYS-D42 (Computational Physics) per the domain boundary [D45-B52, B53]. [Level A/B]

### 4.9.8 Scope and deferral

This section is deliberately an *introduction*: the mathematics of §4.1–4.8 supplies the methods; §4.9 identifies which numerical realizations exist and their regimes of validity. Detailed numerical analysis — convergence, error estimation, algorithm design — belongs to D42; the *physics* of what the simulations reveal belongs to Parts 6–8. [Level A]

## 4.10 Relativistic Kinematics and Dynamics Recap

### 4.10.1 The Lorentz factor

$\gamma = 1/\sqrt{1-\beta^2}$ with $\beta = v/c$ is the single most-used number in accelerator physics: it converts rest-frame quantities to lab frame. At LHC energies $\gamma \approx 7461$ for 7 TeV protons; at LEP $\gamma \approx 1.1\times10^5$ for 104.5 GeV electrons [D45-B35, B51 — LHC values Level C pending archive check]. Every formula in Parts 5–7 carries its $\gamma$ explicitly. [Level A]

### 4.10.2 Relativistic momentum and energy

$p = \gamma m v$, $E = \gamma m c^2$, with the invariant $E^2 = (pc)^2 + (mc^2)^2$. The **rigidity** $B\rho = p/q$ (§3.2.2) is the magnet-strength measure; the **kinetic energy** $K = (\gamma-1)mc^2$ is what accelerators quote. The mass difference between protons ($m_p c^2 = 938.272$ MeV) and electrons ($m_e c^2 = 0.511$ MeV) — factor ~1836 — is why electron machines are radiation-dominated while hadron machines are not (§5.7). [Level A; D45-B51, B56]

### 4.10.3 Velocity addition and the $\beta \to 1$ limit

Relativistic velocity addition (not Galilean) governs beam–beam collisions and fixed-target kinematics: two beams each at $\gamma$ collide with invariant mass $\sqrt{s} = 2E$ in the head-on case vs $\sqrt{s} = \sqrt{2m_pE}$ for fixed target — the collider advantage of Part 3 §3.9. For $\gamma \gg 1$, $\beta = 1 - 1/2\gamma^2$ approaches 1 so closely that the distinction is irrelevant for timing but essential for synchrotron radiation (which scales as powers of $\gamma$). [Level A; D45-B46, B16]

### 4.10.4 Proper time vs lab time

The beam's internal clocks run at proper time $d\tau = dt/\gamma$ — relevant for unstable particles (muons in a muon collider, $\tau_\mu = 2.2$ µs, decay before completing many turns at low energy — Part 2 §2.11) and for radiation reaction timescales. The distinction between lab-frame and rest-frame quantities is the source of most $\gamma$-factors in synchrotron-radiation formulas (§5.7). [Level A; D45-B46, B33]

### 4.10.5 Relativistic equations of motion

The equation of motion is $d\mathbf{p}/dt = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ with $\mathbf{p} = \gamma m\mathbf{v}$ — the **relativistic Lorentz force** that Part 5 §5.1 derives consequences from. In the ultra-relativistic limit the magnetic force dominates ($E \ll vB$ in the beam frame for transverse motion), which is why magnetic focusing is so effective and why electric fields are reserved for acceleration (longitudinal) rather than steering (transverse). [Level A; D45-B45, B46]

### 4.10.6 Transformation to the beam frame

The standard technique: compute in the **beam frame** (where the design orbit is straight and fields are static) then transform back. Lorentz transformation of fields ($E' \approx \gamma vB$ transverse, etc.) is how synchrotron-radiation formulas acquire their $\gamma$ factors. This frame-switching discipline — rest frame for single-particle physics, lab frame for machine parameters — is used without comment throughout Parts 5–7. [Level A; D45-B45, B46]

### 4.10.7 Deferral to PHYS-D16

This recap is deliberately minimal: the full mathematical apparatus of special relativity — Lorentz transformations, relativistic kinematics, relativistic electrodynamics — is the subject of PHYS-D16 (Special Relativity) and is a declared related domain. What Part 4 requires is only the working formulas above; readers needing the derivations should consult D16 and the canonical texts [D45-B45, B46]. [Level A]

---

## Worked Examples

### Worked Example 12 — FODO-cell stability and phase advance (real numbers)

A FODO cell of half-length $L_d$ on each side of a quadrupole of normalized strength $k$ (thin-lens, equal drift $L$ each side) has one-turn matrix $M_{\rm FODO} = M_d(L)\,M_Q\,M_d(2L)\,M_Q\,M_d(L)$-type (standard composition; see D45-B36–B38 for the exact convention). For the symmetric FODO cell the half-cell phase advance satisfies

$\sin^2(\mu/2) = \dfrac{kL^2}{4} \equiv \mu_Q^2/4$ where $\mu_Q = k^{1/2}L$-type parameter.

**Numbers:** take a focusing strength giving $kL^2/4 = 0.5$ (mid-band, stable). Then

$\sin(\mu/2) = \sqrt{0.5} = 0.7071 \Rightarrow \mu/2 = 0.7854 \Rightarrow \mu = 1.5708$ rad $= 90°$ per cell.

For a ring of $N_c = 64$ FODO cells: tune $Q = N_c \mu/(2\pi) = 64 \times 1.5708/(2\pi) = 16.0$. Stability check: $|\mathrm{Tr}\,M_T/2| = |\cos\mu| = |\cos 90°| = 0 < 1$ ✓ — deeply stable.

Unit check: $k$ [1/m²] $\times\,L^2$ [m²] = dimensionless ✓; $Q$ dimensionless ✓.

Interpretation: $kL^2/4 = 0.5$ is the *midpoint* of the stable band $0 < kL^2/4 < 1$ — the design choice maximizes tolerance to errors (both edges, $0$ and $1$, are marginal: weak focusing and the $\mu = 180°$ stopband respectively). This is why real lattices target phase advances near 90° per cell-type cell, not near stability boundaries. [Level A for the formulas; numerical example constructed for pedagogy]

### Worked Example 13 — Gaussian bunch spectrum and coherent-radiation threshold

A bunch with Gaussian longitudinal profile $\lambda(z) \propto \exp(-z^2/2\sigma_z^2)$ has spectral form factor

$|\Lambda(\omega)|^2 \propto \exp(-\omega^2\sigma_z^2/c^2)$, with $-3\mathrm{dB}$ point at $\omega \approx 0.83\,c/\sigma_z$ (where the exponent $\omega^2\sigma_z^2/c^2 = \ln 2$... precisely $\omega = c\sqrt{\ln 2}/\sigma_z \approx 0.83\,c/\sigma_z$).

**Numbers:** LHC-style bunch $\sigma_z = 7.5$ cm $= 0.075$ m (§3.8, Level C representative). Coherent emission requires $\sigma_z \lesssim \lambda/2$-type, i.e., wavelengths $\lambda \gtrsim 2\sigma_z = 15$ cm → frequencies $f \lesssim c/\lambda = 3\times10^8/0.15 = 2$ GHz. So CSR is a *microwave* phenomenon for LHC bunches — consistent with the known fact that CSR matters at low frequencies and THz for shorter bunches (XFEL bunches $\sigma_z \sim 100$ µm → coherent up to ~THz). The spectrum rolls off as $\exp(-\omega^2\sigma_z^2/c^2)$, so at the revolution frequency $f_{\rm rev} = 11.2$ kHz ($\lambda_{\rm rev} = c/f \approx 27$ km $\gg \sigma_z$) the bunch is *fully coherent* at revolution harmonics — all RF harmonics couple; the roll-off only bites at $f \sim$ GHz. [Level A for the formulas; parameters Level C]

Unit check: $\omega\sigma_z/c$ dimensionless ✓; $f$ in Hz ✓.

Interpretation: the bunch spectrum explains *why* low-frequency impedances (resistive wall, space charge) matter for long bunches while high-frequency HOMs couple only to short bunches — and why CSR, a long-wavelength phenomenon, is dangerous precisely for the longest bunches. [Level A]

---

## Figure Descriptions

- **Figure 4.2.5** — *Stability diagram for the FODO cell / Mathieu tongues.* Axes: abscissa $kL^2/4$ (or Mathieu $q$), ordinate phase advance $\mu$ (or Mathieu $a$). Shows the stable band $0 < kL^2/4 < 1$ bounded by the $\mu = 0$ and $\mu = 180°$ stopbands, with the mid-band maximum-margin point marked; analogous to the Mathieu stability chart with instability tongues at integer/half-integer resonances. To be rendered in Part 13.
- **Figure 4.3.5** — *Action–angle representation of betatron motion.* Phase-space ellipse (Courant–Snyder invariant) with radial action $J$ and azimuthal angle $\theta$; perturbations appear as Fourier components in $\theta$ driving resonances at rational $\theta$-frequencies. To be rendered in Part 13.
- **Figure 4.4.5** — *Dynamic aperture erosion.* Stable region in $(x, p_x)$ phase space for a lattice at three sextupole strengths: unperturbed ellipse, mild erosion at isolated resonances, chaotic sea after resonance overlap. To be rendered in Part 13.
- **Figure 4.5.1** — *Bunch spectrum and impedance coupling.* Gaussian bunch spectrum $|\Lambda(\omega)|^2$ overlaid on a schematic broadband impedance $|Z(\omega)|$ and narrowband HOM lines; the product integrand (shaded) shows which frequency bands dominate the energy kick. To be rendered in Part 13.
- **Figure 4.6.2** — *Distribution-function hierarchy.* Gaussian core with KV hard-edge and waterbag models, and a halo tail; rms ellipse vs 95% containment contours. To be rendered in Part 13.
- **Figure 4.8.5** — *Poles of impedance in the complex plane.* Cavity HOMs as poles of $Z(\omega)$ in the lower half-plane (damped modes), branch cut of resistive-wall impedance along negative imaginary axis; contour used for residue decomposition of the wake. To be rendered in Part 13.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          4 (Mathematical Foundations — §§4.1–4.10 complete)
CURRENT CHAPTER:       Part 4 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (Inst-01); Part 2 §§2.1–2.3 (Inst-01);
                       Part 2 §§2.4–2.6 (Inst-02); Part 2 §§2.7–2.11 (Inst-03);
                       Part 3 §§3.1–3.8 (Inst-04) + §§3.9–3.17 (Inst-05, Part 3
                       complete); Part 4 §§4.1–4.10 (this installment: §4.1
                       beam coordinates, canonical variables, 2×2 and
                       5×5/6×6 symplectic transfer matrices, composition,
                       thin/thick lens, coupled motion, one-turn invariants;
                       §4.2 betatron/Long Hill equations, Floquet, Mathieu,
                       FODO stability, parametric resonance, synchrotron
                       pendulum, small/large amplitude; §4.3 relativistic
                       Hamiltonian, canonical momentum, Hamilton's equations,
                       canonical transformations, action–angle, perturbation
                       orders, Lie-algebraic intro, invariants; §4.4 multipole
                       expansion, first/second-order perturbations, resonance
                       driving terms, dynamic aperture, error correction,
                       Lie methods, normal forms; §4.5 bunch spectrum,
                       impedance/wake Fourier duality, Kramers–Kronig, DFT,
                       radiation harmonics, coherent vs incoherent; §4.6
                       distribution function, Gaussian/KV/waterbag models,
                       rms moments, halo, entropy/Liouville, coherent vs
                       incoherent collective effects; §4.7 Bessel, Airy,
                       Mathieu, Legendre, spherical harmonics, hypergeometric,
                       elliptic integrals, error functions; §4.8 complex
                       impedance, analytic continuation, dispersion relations,
                       Cauchy/residue methods, branch cuts, complex potentials;
                       §4.9 symplectic integrators, thin/thick models,
                       Runge–Kutta, PIC, Monte Carlo, FFT methods, tracking
                       codes (MAD-X/ELEGANT/OPAL/GPT), deferral to D42;
                       §4.10 Lorentz factor, relativistic p/E, velocity
                       addition, proper time, EOM, frame transformations,
                       deferral to D16)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.12 (controversies, deferred to Part 2
                       close-out or Part 14); Parts 5–15 (see
                       plan/TOC_AND_ALLOCATION.md); Installments 07–11
ACTUAL WORD COUNT:     8,726 (wc -w, verified post-write)
SOURCES CONSULTED:     [D45-B36–B44 canonical accelerator texts (Lee,
                       Wiedemann, Conte & MacKay, Humphries, Holmes,
                       Edwards & Syphers, Chao, Hofmann, Ziemann); B45
                       Jackson electrodynamics; B46 Landau & Lifshitz;
                       B47–B49 Hamiltonian mechanics (Goldstein, Arnold,
                       Whittaker); B50 Strogatz nonlinear dynamics; B51 PDG;
                       B52–B53 CAS/USPAS; B56–B57 CODATA/BIPM; B58 Oats
                       emittance measurement; B59 Smirnov & Petrov beam
                       dynamics; B60 Guignard betatron equation; B8–B10,
                       B63–B64, B78 synchrotron-principle primary sources;
                       B16 special relativity text; B19–B20 plasma-accel
                       reviews; B33 muon collider RCD; B35 LHC design
                       report]
IMPORTANT CONCEPTS ESTABLISHED: beam coordinate system & canonical
                       variables; symplectic transfer matrices & Liouville;
                       matrix composition & one-turn stability
                       (|Tr M/2|<1); thin-lens vs thick-element models;
                       coupled 5×5/6×6 motion; Hill/Floquet/Mathieu stability
                       theory; FODO phase advance sin²(μ/2)=kL²/4;
                       parametric resonance & stability bands; synchrotron
                       pendulum & phase mixing; relativistic Hamiltonian &
                       canonical momentum; canonical transformations;
                       action–angle variables; Lie-algebraic perturbation;
                       Courant–Snyder/adiabatic invariants; multipole
                       expansion & resonance driving terms; dynamic aperture;
                       orbit/tune/chromaticity correction; bunch spectrum &
                       impedance–wake Fourier duality; Kramers–Kronig;
                       coherent vs incoherent radiation (CSR); distribution
                       functions (Gaussian/KV/waterbag); rms moments;
                       halo & entropy; special-function inventory;
                       complex-impedance analysis & dispersion relations;
                       symplectic vs dissipative integrators; PIC/Monte
                       Carlo/FFT methods; relativistic kinematics recap
WORKED EXAMPLES THIS INSTALLMENT: WE-12 FODO-cell stability & phase
                       advance (kL²/4=0.5 → μ=90°, Q=16 for 64 cells,
                       stability check |Tr M/2|=|cos μ|=0); WE-13 Gaussian
                       bunch spectrum & coherent-radiation threshold
                       (σ_z=7.5 cm → CSR below ~2 GHz; revolution harmonics
                       fully coherent)
FIGURES:               Figure 4.2.5 stability diagram; Figure 4.3.5
                       action–angle representation; Figure 4.4.5 dynamic
                       aperture erosion; Figure 4.5.1 bunch spectrum vs
                       impedance; Figure 4.6.2 distribution hierarchy;
                       Figure 4.8.5 impedance poles — all described,
                       to be rendered in Part 13
CITATIONS USED:        D45-B8, B9, B10, B16, B19, B20, B33, B35, B36–B60
                       (selected), B63, B64, B78 — all keys verified
                       against plan/BIBLIOGRAPHY.md
IMPORTANT OPEN ITEMS:  LHC design-point γ=7461 (WE-12/13 context) remains
                       Level C pending archive-check of B35; §2.12
                       controversies still deferred; "Bohm–Gross"→Bohm–
                       Foldy (B76) and "Kronig 1935" tandem errata still
                       await Part 13 errata pass — not edited this
                       installment
UNRESOLVED RESEARCH QUESTIONS: none new; Part 4 is methodological —
                       physical consequences (tune shifts, growth rates,
                       damping times) deferred to Part 5 derivations
KNOWN ERRORS REQUIRING REVIEW: none new this installment; WE-12 numbers
                       are pedagogical (kL²/4=0.5 chosen for illustration);
                       WE-13 LHC σ_z=7.5 cm and f_rev=11.2 kHz carried
                       Level C pending B35 archive-check
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-07.md — Part 5
                       Fundamental Laws, Principles & Equations
                       (~8,800 w target per TOC_AND_ALLOCATION): §5.1
                       Lorentz force & relativistic dynamics; §5.2
                       Hamiltonian formulation & conservation laws;
                       §5.3 betatron/Courant–Snyder equation derivation;
                       §5.4 synchrotron equation & bucket area; §5.5
                       dispersion & momentum compaction; §5.6
                       chromaticity; §5.7 synchrotron radiation formulas
                       (Larmor, critical energy, power, damping, quantum
                       excitation); §5.8 Sokolov–Ternov polarization; §5.9
                       Touschek/beam-gas/burn-off lifetimes; §5.10
                       luminosity formulas; §5.11 RF cavity equations;
                       §5.12 wakefield/impedance formalism; §5.13
                       undulator/wiggler radiation; §5.14 FEL gain &
                       ρ_FEL; §5.15 equation catalog. Check
                       plan/TOC_AND_ALLOCATION.md Part 5 chapter list
                       for exact subsection breakdown.
```
