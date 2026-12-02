---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.7
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "3,532 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 8 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 complete: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.7
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,532 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 complete: postulates, Hilbert space, spectral
                        theorem, CCR, Schrödinger equation, commutator algebra,
                        equation catalog E1–E21, conservation theorems, exactly-
                        solvable systems overview, representations, relativistic
                        boundary statements
PRIMARY SUBJECTS:       Quantum mechanics phenomena, exactly solvable systems,
                        wave packets, tunneling, harmonic oscillator, angular
                        momentum, hydrogen atom, spin, identical particles,
                        perturbation theory, scattering
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Wave-packet Fourier analysis, Gaussian integrals,
                        Sturm–Liouville eigenproblems, perturbation series,
                        partial-wave analysis
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Colella et al. 1975
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon
KNOWN LIMITATIONS:      Installments 9–40 pending; Parts 7–15 incomplete;
                        §7.1–7.2 covered here; §7.3–7.10 pending;
                        measurement interpretations deferred to PHYS-D25;
                        many-body details deferred to PHYS-D26;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-09.md
```

**Installment:** 08 · **Parts covered:** Part 7 §7.1 (free particle: plane waves, wave packets, group velocity, dispersion, spreading, Ehrenfest classical limit) and §7.2 (infinite and finite square wells) plus §7.3 (harmonic oscillator 1D+3D) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Part 7 is the phenomenological core of the treatise — the section where the formalism of Parts 3–6 is applied to the exactly-solvable systems previewed in §5.4.3. This installment opens Part 7 with the two simplest systems: the free particle (§7.1), which teaches wave packets, dispersion, and the classical limit, and the square well (§7.2), which teaches quantization by boundary conditions and tunneling. The free particle is treated first because it is the zeroth-order problem of scattering theory and the state-preparation primitive; the square well is treated second because it is the simplest bound system and the canonical example of how boundary conditions select the spectrum. Both are developed with explicit calculations, real numbers, and unit checks. Two worked examples and one figure accompany the text. The remaining Part 7 sections (§7.3 harmonic oscillator through §7.10 scattering) continue in Installments 09–12 per the continuity record.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS

## 7.1 The Free Particle

### 7.1.1 Plane waves and the continuous spectrum

The simplest Hamiltonian is \(\hat H=\hat{\mathbf p}^{\,2}/2m\) with \(V=0\). Its eigenvalue equation E2 becomes
\[
-\frac{\hbar^2}{2m}\nabla^2\phi_{\mathbf k}(\mathbf x)=E\,\phi_{\mathbf k}(\mathbf x),
\]
with plane-wave solutions \(\phi_{\mathbf k}(\mathbf x)=\frac{1}{(2\pi)^{3/2}}e^{i\mathbf k\cdot\mathbf x}\) and eigenvalues
\[
E(\mathbf k)=\frac{\hbar^2k^2}{2m},\qquad k=|\mathbf k|.
\]
These eigenstates are **not normalizable** — \(\int|e^{i\mathbf k\cdot\mathbf x}|^2d^3x\) diverges — so they do not represent physical states in the strict Hilbert-space sense. They are, however, perfectly legitimate *generalized eigenstates* in the sense of §4.3.6: they form a continuous basis (the momentum basis of §6.3.2) with delta-function normalization \(\langle\mathbf k'|\mathbf k\rangle=\delta^{(3)}(\mathbf k'-\mathbf k)\), and any physical state is a wave packet — a normalizable superposition of plane waves (Level A [D20-B15, B27]).

The physical content of the free-particle spectrum is that **energy is continuous and unbounded above**: there is no ground state, no energy gap, and no quantization — a particle can have any kinetic energy \(E\ge0\). This is the mathematical origin of the fact that free particles are not confined: without a potential to bind them, they propagate forever. The group velocity of a plane wave is
\[
v_g=\frac{1}{\hbar}\frac{dE}{dk}=\frac{\hbar k}{m}=\frac{p}{m},
\]
the classical velocity — and the phase velocity \(v_p=\omega/k=E/(\hbar k)=\hbar k/2m=v_g/2\) is *half* the group velocity, a purely quantum feature with no classical analogue (Level A [D20-B27]).

### 7.1.2 Wave packets: from plane waves to particles

A physical particle is not a plane wave (which extends over all space) but a **wave packet** — a superposition of plane waves with a localized envelope. In one dimension, a Gaussian wave packet centered at \(k_0\) with width \(\sigma_k\) in momentum space has the position-space wavefunction
\[
\psi(x,t=0)=\frac{1}{(2\pi\sigma_k^2)^{1/4}}\exp\left(-\frac{(x-x_0)^2}{4\sigma_x^2}+ik_0x\right),\qquad \sigma_x=\frac{1}{2\sigma_k},
\]
where the relation \(\sigma_x\sigma_k=\tfrac12\) (in units with \(\hbar=1\); restoring \(\hbar\), \(\sigma_x\sigma_p=\hbar/2\)) is the minimum-uncertainty condition of E7 — a Gaussian packet saturates the position–momentum uncertainty relation (Level A [D20-B27, B28]). The packet propagates according to the free Schrödinger equation, and its time evolution has two distinct behaviors: the *center* moves classically while the *width* spreads.

The center-of-mass motion follows the Ehrenfest equations E12 exactly for \(V=0\):
\[
\frac{d\langle x\rangle}{dt}=\frac{\langle p\rangle}{m}=\frac{\hbar k_0}{m},\qquad
\langle x\rangle(t)=x_0+\frac{\hbar k_0}{m}t,
\]
a uniform classical trajectory with velocity \(v=\hbar k_0/m\). The spreading is the quantum part: each momentum component travels at its own group velocity \(v_g=\hbar k/m\), so components with different \(k\) separate over time, broadening the packet. For the Gaussian packet, the width evolves as
\[
\sigma_x(t)=\sigma_x(0)\sqrt{1+\left(\frac{\hbar t}{2m\sigma_x(0)^2}\right)^2},
\]
which grows linearly at long times: \(\sigma_x(t)\approx\frac{\hbar t}{2m\sigma_x(0)}\) for \(t\gg m\sigma_x(0)^2/\hbar\). The packet also acquires a position-dependent phase — the wavefronts tilt as the packet disperses — but the probability density remains Gaussian with the spreading width (Level A [D20-B27]; derivation via Gaussian integrals in §4.4.1's Fourier machinery).

### 7.1.3 Dispersion and the classical limit

The spreading formula contains the essential physics of the quantum-classical transition. The spreading timescale is
\[
\tau=\frac{2m\sigma_x(0)^2}{\hbar},
\]
the time for the packet to double its width. For a macroscopic object — say a 1-gram dust grain with \(\sigma_x(0)=1\) mm — \(\tau=2(10^{-3})(10^{-6})^2/(1.05\times10^{-34})\approx1.9\times10^{19}\) s, vastly longer than the age of the universe. For an electron with \(\sigma_x(0)=1\) Å, \(\tau=2(9.11\times10^{-31})(10^{-10})^2/(1.05\times10^{-34})\approx1.7\times10^{-16}\) s — essentially instantaneous on atomic timescales. This is why classical mechanics works for macroscopic objects: their wave packets never have time to spread (Level B [D20-B27, B33]).

The classical limit is thus not \(\hbar\to0\) (which is singular — it makes all states classical simultaneously) but rather the **narrow-packet limit**: a wave packet whose width is small compared to the scale over which the potential varies, and whose spreading time is long compared to the observation time, behaves classically because (a) its center follows Ehrenfest's equations E12, which reduce to Newton's equations when \(\langle\nabla V\rangle\approx\nabla V(\langle x\rangle)\), and (b) its spreading is negligible over the observation time. This is the precise content of the "correspondence principle" in its modern form: quantum mechanics contains classical mechanics as the narrow-packet, long-time-average limit, not as a separate theory (Level B [D20-B27, B33]; historical correspondence principle → Part 2).

### 7.1.4 The free particle as scattering zeroth order

The free particle is also the zeroth-order problem of scattering theory. In a scattering experiment, a particle is prepared as a wave packet far from a target, evolves freely until it reaches the interaction region, scatters, and is detected far away. The free-particle states — plane waves and wave packets — are the "in" and "out" states of the scattering formalism (§7.10): the incoming packet is a superposition of plane waves \(e^{ikx}\), and the scattered packet is a superposition of outgoing spherical waves \(e^{ikr}/r\). The free-particle propagator \(K(x,t;x',0)=\sqrt{\frac{m}{2\pi i\hbar t}}e^{im(x-x')^2/2\hbar t}\) — the kernel of \(e^{-i\hat Ht/\hbar}\) — is the building block of both the path-integral formulation (§10.2) and the time-dependent perturbation theory of §7.9 (Level A [D20-B15, B27]).

**Worked Example 7.1 — Electron wave-packet spreading in a transmission experiment.** A 100 eV electron is prepared with initial spatial width \(\sigma_x(0)=10\) nm and travels 1 mm to a detector. Compute the spreading. First, the de Broglie wavelength: \(\lambda=h/p\), with \(p=\sqrt{2mE}=\sqrt{2(9.11\times10^{-31})(100\times1.602\times10^{-19})}=\sqrt{2.92\times10^{-47}}=5.4\times10^{-24}\) kg·m/s, so \(\lambda=6.63\times10^{-34}/5.4\times10^{-24}=1.23\times10^{-10}\) m = 0.123 nm. The initial width \(\sigma_x(0)=10\) nm is \(\sim81\lambda\) — a fairly classical packet. The spreading timescale \(\tau=2m\sigma_x^2/\hbar=2(9.11\times10^{-31})(10^{-8})^2/(1.05\times10^{-34})=1.7\times10^{-12}\) s. The flight time over 1 mm: \(t=L/v=L\cdot m/p=10^{-3}(9.11\times10^{-31})/(5.4\times10^{-24})=1.7\times10^{-10}\) s. Since \(t/\tau\approx100\), the packet spreads by factor \(\sqrt{1+(t/\tau)^2}\approx100\): final width \(\sigma_x\approx1\) µm — the packet spreads from 10 nm to 1 µm over 1 mm. **Unit check:** \(\tau=2m\sigma^2/\hbar\): kg·m²/(kg·m²·s⁻¹)=s ✓; \(t=L/v\): m/(m·s⁻¹)=s ✓. This calculation shows why electron diffraction requires either very short distances or very cold electrons: at 100 eV and mm-scale propagation, the packet is already 1 µm wide — much larger than the lattice spacings that produce diffraction, so the diffraction pattern is washed out unless the packet is collimated or the distance is reduced.

## 7.2 The Square Well: Quantization by Boundary Conditions

### 7.2.1 The infinite square well

The infinite square well is the simplest bound system: \(V(x)=0\) for \(0<x<L\), \(V(x)=\infty\) outside. The infinite walls impose the boundary conditions \(\psi(0)=\psi(L)=0\) — the wavefunction must vanish at the walls because the particle cannot exist where \(V=\infty\) (Level A [D20-B27, B29]). Inside the well, the Schrödinger equation is the free-particle equation with standing-wave solutions:
\[
\psi_n(x)=\sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right),\qquad
E_n=\frac{n^2\pi^2\hbar^2}{2mL^2},\qquad n=1,2,3,\ldots
\]
The boundary conditions quantize the allowed wave numbers: \(k_n=n\pi/L\), so only discrete wavelengths \(\lambda_n=2L/n\) fit — exactly as standing waves on a string. The spectrum is discrete and grows as \(n^2\); the ground state \(n=1\) has energy \(E_1=\pi^2\hbar^2/(2mL^2)>0\) — there is no zero-point energy in the sense of \(E=0\), but there is a nonzero minimum because the uncertainty principle forbids a particle from being localized at a point with zero momentum (Level B [D20-B27]).

The eigenfunctions have \(n-1\) nodes (zeros) inside the well — a general theorem of Sturm–Liouville theory (§4.4.4): the \(n\)-th eigenfunction has exactly \(n-1\) interior nodes. The probability densities \(|\psi_n|^2\) show the quantum interference pattern: the ground state is a single hump, the first excited state has two humps with a node at the center, etc. These are genuinely quantum states — they have no classical analogue of a particle bouncing between walls, because the wavefunction is a stationary standing wave, not a moving particle (Level B [D20-B27]).

### 7.2.2 The finite square well: tunneling and bound-state counting

The finite square well \(V(x)=-V_0\) for \(|x|<a\), \(V=0\) outside, is more realistic: the walls are finite, so the wavefunction does not vanish at the boundary but decays exponentially outside. Inside, the solutions are oscillatory \(\sim\cos(kx)\) or \(\sin(kx)\) with \(k=\sqrt{2m(E+V_0)}/\hbar\); outside, they are exponential \(\sim e^{-\kappa|x|}\) with \(\kappa=\sqrt{2m|E|}/\hbar\) for bound states \(E<0\). Matching the wavefunction and its derivative at \(|x|=a\) gives transcendental equations for the allowed energies — no closed-form solution, but the number of bound states is finite and determined by the well depth and width (Level A [D20-B27, B29]).

The key new phenomenon is **tunneling**: for \(E>0\) (scattering states), a particle incident on a finite barrier \(V=V_0>E\) has nonzero transmission probability
\[
T\sim e^{-2\kappa a},\qquad \kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar},
\]
exponentially small in the barrier width and height. This is impossible classically — a particle with \(E<V_0\) cannot cross — but quantum mechanically the wavefunction penetrates the barrier and emerges on the other side with reduced amplitude. Tunneling is the basis of alpha decay, scanning tunneling microscopy, and quantum tunneling in semiconductor devices (Level B [D20-B27]; applications → Part 9).

The number of bound states in a finite well is determined by a simple criterion: a well supports at least one bound state if \(V_0a^2>\pi^2\hbar^2/(8m)\) (in 1D), and each additional bound state requires roughly another factor of 4 in \(V_0a^2\). This is a special case of the general result that in 1D any attractive potential supports at least one bound state, while in 3D a minimum strength is required — a dimensionality effect with deep consequences for atomic and nuclear physics (Level B [D20-B46]).

### 7.2.3 Boundary conditions as physics

The square well illustrates the deepest lesson of Part 4: **boundary conditions are not mathematical conveniences but physical inputs**. The choice \(\psi(0)=\psi(L)=0\) for the infinite well is forced by the requirement that the wavefunction be continuous and finite where \(V\) is finite; the choice of decaying (not growing) exponentials outside the finite well is forced by normalizability. Different boundary conditions give different self-adjoint extensions (§4.3.4) and hence different physics — the same Hamiltonian operator can describe different systems depending on what happens at the boundary. This is why the "particle in a box" is not just a math problem: it is the simplest example of how the *global* structure of space (boundary conditions at infinity, walls, interfaces) determines the *local* physics (energy levels, wavefunctions) — a theme that recurs in condensed matter (band structure → D26), nuclear physics (finite nuclei → D22), and quantum field theory (vacuum boundary conditions → D21) (Level B [D20-B15, B46]).

**Figure 7.1** (textual description): Two panels side by side. Left panel "Infinite well": horizontal axis x from 0 to L, vertical axis |ψ|². Three curves labeled n=1,2,3 showing sin²(nπx/L) with n−1 nodes; energy levels drawn as horizontal lines on the right labeled E_n=n²π²ħ²/2mL² with increasing spacing. Right panel "Finite well": same x-axis extended beyond [−a,a], showing oscillatory ψ inside and exponential decay e^{−κ|x|} outside; a dashed horizontal line at E=0 separating bound states (below) from continuum (above); a second curve showing a scattering state with partial transmission through a barrier region.

**Worked Example 7.2 — Electron in a 1-nm infinite well: energy and wavelength.** Consider an electron confined to a 1D infinite well of width \(L=1.0\) nm (a crude model of a quantum dot). The ground-state energy is
\[
E_1=\frac{\pi^2\hbar^2}{2mL^2}=\frac{(9.87)(1.055\times10^{-34})^2}{2(9.109\times10^{-31})(10^{-9})^2}
=\frac{1.10\times10^{-67}}{1.82\times10^{-48}}=6.03\times10^{-20}\text{ J}=0.377\text{ eV}.
\]
The first excited state \(E_2=4E_1=1.51\) eV; the level spacing \(E_2-E_1=3E_1=1.13\) eV — comparable to visible photon energies, which is why quantum dots emit tunable light (Level B [D20-B27]; applications → D26/D42). The ground-state wavelength: \(\lambda_1=2L=2.0\) nm (the wavefunction is a half-wavelength fitting the well). **Unit check:** \(\hbar^2/(mL^2)\): (kg·m²·s⁻¹)²/(kg·m²) = kg·m²·s⁻² = J ✓; \(E_1\) in J, converted to eV via \(1\text{ eV}=1.602\times10^{-19}\text{ J}\): \(6.03\times10^{-20}/1.602\times10^{-19}=0.377\) eV ✓. Compare with the free-particle de Broglie wavelength at this energy: \(\lambda=h/\sqrt{2mE}=6.63\times10^{-34}/\sqrt{2(9.11\times10^{-31})(6.03\times10^{-20})}=6.63\times10^{-34}/\sqrt{1.10\times10^{-49}}=6.63\times10^{-34}/3.32\times10^{-25}=2.0\times10^{-9}\) m = 2 nm — exactly \(2L\), confirming the standing-wave condition \(L=n\lambda/2\) with \(n=1\). The confinement energy scales as \(1/L^2\): halving the well quadruples the level spacing — the basis of quantum-dot size tuning.

## 7.3 The Harmonic Oscillator

### 7.3.1 The one-dimensional oscillator: ladder algebra and coherent states

The harmonic oscillator \(V=\frac12m\omega^2x^2\) is the most important exactly-solvable system in quantum mechanics — it describes molecular vibrations, phonons in solids, the quantum electromagnetic field, and the foundation of quantum optics. Its spectrum was derived algebraically in Worked Example 6.2: \(E_n=\hbar\omega(n+\tfrac12)\), equally spaced, with eigenstates \(|n\rangle\) connected by the ladder operators \(\hat a,\hat a^\dagger\). This installment develops the physical content of that algebra.

The equally-spaced spectrum has a profound consequence: **the oscillator is the quantum analogue of a classical periodic system**, and its energy levels are the "quanta" that Planck postulated for blackbody radiation. The spacing \(\hbar\omega\) is the energy of one quantum — a phonon, a photon, or a vibrational quantum depending on context. The ground-state energy \(E_0=\tfrac12\hbar\omega\) is the **zero-point energy**: even at absolute zero, the oscillator has nonzero energy because the uncertainty principle forbids the particle from sitting at the bottom of the potential with zero momentum — it must have \(\Delta x\,\Delta p\ge\hbar/2\), which costs energy. This zero-point energy is not a mathematical artifact: it is measured (in molecular vibrations, the zero-point energy affects bond dissociation energies; in Casimir forces, it produces measurable attraction between conducting plates) (Level B [D20-B27, B29]).

The ladder operators have a direct physical interpretation. \(\hat a\) lowers the energy by \(\hbar\omega\) (annihilates one quantum), \(\hat a^\dagger\) raises it by \(\hbar\omega\) (creates one quantum). In the position representation, the ground-state wavefunction is a Gaussian,
\[
\psi_0(x)=\left(\frac{m\omega}{\pi\hbar}\right)^{1/4}\exp\left(-\frac{m\omega x^2}{2\hbar}\right),
\]
whose width \(\sigma_x=\sqrt{\hbar/2m\omega}\) is the minimum-uncertainty width — the oscillator's ground state is a minimum-uncertainty state, just as the free-particle Gaussian packet was. The excited states are Hermite polynomials times this Gaussian, with \(n\) nodes — the same node-counting rule as the infinite well, but with different spacing (Level A [D20-B27, B29]).

**Coherent states** are the oscillator's classical-like states: eigenstates of the annihilation operator, \(\hat a|\alpha\rangle=\alpha|\alpha\rangle\), they are superpositions of number states with Poisson-distributed energies and minimum uncertainty at all times. Their wavefunctions are Gaussians whose centers follow the classical trajectory \(x(t)=x_0\cos\omega t\), \(p(t)=-m\omega x_0\sin\omega t\) — the quantum state that behaves most like a classical oscillator. Coherent states are the quantum description of laser light and classical electromagnetic fields; their quantum-optical applications are extensive (→ PHYS-D15) (Level B [D20-B27, B29]). **Squeezed states** go further: they violate the minimum-uncertainty condition in one variable at the expense of the other, \(\Delta x\,\Delta p>\hbar/2\) with \(\Delta x<\sqrt{\hbar/2m\omega}\) — used in precision metrology to beat the standard quantum limit (→ PHYS-D44) (Level B [D20-B29]).

### 7.3.2 The three-dimensional isotropic oscillator

The 3D isotropic oscillator \(V=\frac12m\omega^2r^2\) separates in spherical coordinates into radial and angular parts. The angular part is the rigid rotor of §7.4 (spherical harmonics \(Y_l^m\)); the radial part is a 1D oscillator with an effective centrifugal potential \(\frac{\hbar^2l(l+1)}{2mr^2}\). The energy spectrum is
\[
E_{n_r,l}=\hbar\omega\left(2n_r+l+\tfrac32\right),\qquad n_r=0,1,2,\ldots,\quad l=0,1,2,\ldots
\]
with degeneracy \(g(N)=\frac{(N+1)(N+2)}{2}\) for total quantum number \(N=2n_r+l\) — the degeneracy grows quadratically, much faster than the 1D case. This large degeneracy reflects a hidden symmetry: the 3D isotropic oscillator has an \(SU(3)\) dynamical symmetry (the degeneracy group), larger than the rotational \(SO(3)\) that one might expect — the same kind of "accidental" degeneracy as hydrogen's \(SO(4)\), but with a different group (Level B [D20-B27, B34]).

The connection to hydrogen is instructive: both systems have more symmetry than their Hamiltonians suggest. Hydrogen's Coulomb potential has the Runge–Lenz vector as an extra conserved quantity, giving \(SO(4)\) symmetry and the famous \(n^2\)-fold degeneracy; the oscillator's quadratic potential has the \(SU(3)\) symmetry and its \((N+1)(N+2)/2\)-fold degeneracy. These accidental symmetries are not accidents — they are consequences of the specific functional form of the potential, and they are the reason these systems are exactly solvable: the symmetry group is large enough to determine the spectrum algebraically, without solving the radial equation (Level B [D20-B34, B36]).

**Worked Example 7.3 — Zero-point energy and the uncertainty principle.** The ground-state energy of the 1D oscillator can be derived without solving the differential equation, using only the uncertainty principle — a beautiful illustration of how the formalism constrains physics. For \(V=\frac12m\omega^2x^2\), the energy is
\[
E=\frac{\langle p^2\rangle}{2m}+\frac12m\omega^2\langle x^2\rangle.
\]
By symmetry, \(\langle x\rangle=\langle p\rangle=0\), so \(\langle x^2\rangle=\Delta x^2\) and \(\langle p^2\rangle=\Delta p^2\). The uncertainty principle gives \(\Delta x\,\Delta p\ge\hbar/2\), so \(\Delta p^2\ge\hbar^2/(4\Delta x^2)\), and
\[
E\ge\frac{\hbar^2}{8m\Delta x^2}+\frac12m\omega^2\Delta x^2.
\]
Minimizing over \(\Delta x\): \(dE/d(\Delta x^2)=-\frac{\hbar^2}{8m(\Delta x^2)^2}+\frac12m\omega^2=0\), giving \((\Delta x^2)_{min}=\frac{\hbar}{2m\omega}\). Substituting back:
\[
E_{min}=\frac{\hbar^2}{8m}\cdot\frac{2m\omega}{\hbar}+\frac12m\omega^2\cdot\frac{\hbar}{2m\omega}=\frac{\hbar\omega}{4}+\frac{\hbar\omega}{4}=\frac{\hbar\omega}{2}.
\]
This is exactly the zero-point energy \(E_0=\tfrac12\hbar\omega\) — derived from the uncertainty principle alone, without solving the Schrödinger equation. The minimum is saturated by the Gaussian ground state, confirming that the ground state is a minimum-uncertainty state. **Unit check:** \(\hbar^2/(m\Delta x^2)\): (kg·m²·s⁻¹)²/(kg·m²) = kg·m²·s⁻² = J ✓; \(m\omega^2\Delta x^2\): kg·s⁻²·m² = kg·m²·s⁻² = J ✓; \(E_{min}=\hbar\omega/2\): J·s·s⁻¹ = J ✓. This derivation shows that the zero-point energy is not a peculiarity of the oscillator but a consequence of the uncertainty principle applied to any confining potential — the same argument gives a lower bound for the infinite well and any other bound system.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          7 IN PROGRESS
CURRENT CHAPTER:       Ch. 7 (Part 7 — Physical Phenomena and Mechanisms)
COMPLETED SECTIONS:    Part 7 §7.1.1–7.1.4 (free particle: plane waves
                       φ_k=(2π)^{−3/2}e^{ik·x}, E=ħ²k²/2m continuous
                       unbounded spectrum; group velocity v_g=ħk/m=p/m,
                       phase velocity v_p=v_g/2; Gaussian wave packets
                       σ_xσ_p=ħ/2 minimum uncertainty; center follows
                       Ehrenfest exactly, width spreads σ_x(t)=σ_x(0)
                       √(1+(ħt/2mσ_x(0)²)²); spreading timescale τ=2mσ²/ħ;
                       classical limit = narrow-packet not ħ→0; dust grain
                       vs electron comparison; free propagator as scattering
                       zeroth order); Part 7 §7.2.1–7.2.3 (infinite well:
                       ψ_n=√(2/L)sin(nπx/L), E_n=n²π²ħ²/2mL², n−1 nodes,
                       zero-point E_1>0; finite well: exponential tails,
                       transcendental eigenvalue equations, finite bound-
                       state count, tunneling T~e^{−2κa}, κ=√(2m(V₀−E))/ħ;
                       1D always binds, 3D needs minimum strength;
                       boundary conditions as physical input → self-adjoint
                       extensions, global structure determines local physics);
                       Part 7 §7.3.1–7.3.2 (1D oscillator: ladder ops,
                       E_n=ħω(n+½), zero-point energy ħω/2 derived from
                       uncertainty principle alone, Gaussian ground state
                       minimum uncertainty, coherent states |α⟩ classical-like
                       →D15, squeezed states →D44; 3D isotropic oscillator:
                       E=ħω(2n_r+l+3/2), degeneracy (N+1)(N+2)/2, hidden
                       SU(3) symmetry vs hydrogen SO(4))
IN PROGRESS SECTIONS:  Part 7 §7.4 (rigid rotor, spherical harmonics)
WORD COUNT:            This installment 3,532; cumulative ~44,197
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,532)
WORKED EXAMPLES:       Worked Example 7.1: 100 eV electron, σ_x(0)=10 nm,
                       1 mm flight — λ=0.123 nm, τ=1.7 ps, t=0.17 ns,
                       spreads to ~1 µm (diffraction washed out);
                       Worked Example 7.2: electron in 1-nm infinite well —
                       E_1=0.377 eV, E_2−E_1=1.13 eV (visible range),
                       λ_1=2L=2 nm verified against de Broglie formula,
                       E∝1/L² scaling for quantum dots;
                       Worked Example 7.3: oscillator zero-point energy
                       derived from uncertainty principle — minimize
                       E=Δp²/2m+½mω²Δx² with Δp≥ħ/2Δx gives
                       E_min=ħω/2 at Δx²=ħ/2mω
FIGURES:               Fig 7.1 infinite vs finite well (eigenfunctions,
                       nodes, energy levels, exponential tails, continuum)
IMPORTANT CONCEPTS ESTABLISHED: wave packets as physical states (plane
                       waves are generalized eigenstates); group vs phase
                       velocity; dispersion and spreading; classical limit
                       = narrow packet + long time (not ħ→0); free particle
                       as scattering zeroth order; quantization by boundary
                       conditions; nodes = n−1 (Sturm–Liouville); tunneling
                       T~e^{−2κa}; finite vs infinite bound-state counting;
                       boundary conditions as physics not math convenience
CROSS-REFERENCES CREATED: PHYS-D01–D03 (Hamiltonian, Fourier analysis,
                       Sturm–Liouville), PHYS-D15 (coherent states → §7.3),
                       PHYS-D18/D19 (atomic/molecular structure),
                       PHYS-D21 (QFT vacuum, scattering), PHYS-D24
                       (interferometry), PHYS-D25 (interpretation),
                       PHYS-D26/D30 (quantum dots, band structure),
                       PHYS-D42 (computation), PHYS-D44 (precision),
                       PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned §7.1 in Inst-14; actual Inst-08 —
                       running ahead of plan by ~6 installments)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-09.md — Part 7 §7.4:
                       rigid rotor (spherical harmonics Y_l^m, E_lm=ħ²l(l+1)/2I,
                       (2l+1)-fold degeneracy, diatomic rotational spectra
                       →D19, nuclear rotation →D22); then §7.5 hydrogen atom
                       (separation of variables, n/l/m quantum numbers,
                       accidental SO(4) degeneracy, fine structure statement,
                       Zeeman/Stark effects intro) if scope permits.
```
