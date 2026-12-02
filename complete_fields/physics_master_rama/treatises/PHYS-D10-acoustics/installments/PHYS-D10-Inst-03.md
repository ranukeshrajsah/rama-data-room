---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
department: "I — Foundations of Physics"
domain_number: 10
domain_title: Acoustics and Wave Mechanics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "5,013 (this installment, wc -w; cumulative ~15,235 incl. Inst-01/02)"
completion_status: "IN PROGRESS — Installment 3 (of 8 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, elementary calculus, basic vectors,"
---
# PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS

```
DOCUMENT ID:            PHYS-D10
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          10
DOMAIN TITLE:           Acoustics and Wave Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      5,013 (this installment, wc -w; cumulative ~15,235 incl. Inst-01/02)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 8 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Darrigol
KNOWN LIMITATIONS:      Installments 4–8 pending; Parts 5–15 incomplete
NEXT INSTALLMENT:       PHYS-D10-Inst-04.md (Part 5 Fundamental Laws & Equations)
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.10 complete (Mathematical Foundations) · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Part 4 assembles the mathematical machinery that distinguishes *acoustics* from a catalogue of empirical formulas. We assume from D01 the elementary tools (algebra, calculus, linear ODEs) and from D03 the advanced ones (Fourier theory, distributions, vector calculus); what this part does is **instantiate that machinery for the wave equation and its relatives**, establishing the derivations and conventions that Parts 5–10 use without re-derivation. Each section states its prerequisites and marks the evidence level of its key claims.

A note on conventions fixed for the entire treatise, set here once: the **time dependence** of harmonic quantities is e^{−iωt} in phasor form (physics convention; engineers often use e^{+iωt} — we flag every place the choice matters); **p** denotes excess (acoustic) pressure in Pa, ρ₀ ambient density in kg/m³, **v** particle velocity in m/s, c₀ sound speed in m/s, k angular wavenumber in rad/m, ω angular frequency in rad/s, Z₀ = ρ₀c₀ characteristic impedance in Pa·s/m. All angles in radians. SI units throughout unless explicitly noted.

## 4.1 Vector fields and the calculus of acoustics

Acoustic fields are functions of position **r** = (x, y, z) and time t: pressure p(**r**,t), particle velocity **v**(**r**,t), density fluctuation ρ′(**r**,t). These are **fields** — scalar fields (p, ρ′) or vector fields (**v**). The three first-order operators of vector calculus act on them with distinct physical meanings:

- **Gradient** ∇p — the spatial rate of change of the scalar field; its direction is the direction of steepest pressure increase. In acoustics, −∇p/ρ₀ is (through the linearized Euler equation, §5.4) the acceleration field of the fluid: pressure gradients *are* forces.
- **Divergence** ∇·**v** — the net outflow per unit volume; measures compression/rarefaction of the medium. Continuity (§5.1) makes ∇·**v** proportional to the rate of density change: acoustic compression *is* velocity divergence.
- **Curl** ∇×**v** — the local rotation of the velocity field. In a lossless, barotropic ideal fluid started from rest, vorticity is conserved and typically zero in acoustic problems; ∇×**v** = 0 is the **irrotational** condition that permits the velocity potential φ with **v** = ∇φ (§5.4). When vorticity is present (convection, mean flows — Godin [D10-B45]), the acoustic field is no longer purely compressional and the scalar-wave description acquires vector corrections.

The **Laplacian** ∇² = ∂²/∂x² + ∂²/∂y² + ∂²/∂z² measures the local curvature of a scalar field; it is the spatial operator of the wave equation and of the Helmholtz equation. In curvilinear coordinates it generates the Bessel and Legendre operators that §4.9 exploits. These facts are standard vector calculus (D03); what matters acoustically is that the wave equation is simply *"pressure has the same curvature as its acceleration"*:

  ∇²p = (1/c₀²) ∂²p/∂t²,

a relation we derive physically in §5.2 and mathematically analyze throughout this part. Evidence level: Level B — textbook mathematics (Morse & Ingard [D10-B21]; Crighton et al. [D10-B30]).

### 4.1.1 Why these operators are the right ones

Each operator has a conservation-theoretic meaning that will reappear as an exact law in Part 5. The divergence theorem ∮**F**·d**A** = ∫∇·**F** dV converts flux integrals into volume integrals; applied to particle velocity it yields the integrated statement of mass conservation (continuity), and applied to intensity **I** = ⟨p**v**⟩ it yields the statement that acoustic energy flux divergence equals minus the rate of energy-density change — the energy balance that defines attenuation. Stokes' theorem ∮**F**·d**l** = ∫(∇×**F**)·d**A** underlies the potential description: vanishing circulation of the velocity field around every loop is equivalent to ∇×**v** = 0, which permits **v** = ∇φ and reduces the vector problem to a scalar one. Gradient, divergence, curl, and Laplacian are therefore not an arbitrary calculus kit but precisely the operators that mass, momentum, and energy conservation select; Part 5 §5.1 makes this correspondence explicit when the conservation laws are written down (Level B; [D10-B21, D10-B30]).

## 4.2 Ordinary differential equations: the resonator as archetype

Before partial differential equations, the acoustic world reduces (often exactly) to **second-order linear ODEs with constant coefficients** — the mathematics of the harmonic oscillator:

  m ẍ + c ẋ + k_s x = F(t),

whose homogeneous solutions are exponentials e^{st} with s determined by the characteristic polynomial m s² + c s + k_s = 0. Three regimes matter: **underdamped** (complex roots → damped oscillation at ω_d = √(ω₀² − γ²)), **critically damped**, and **overdamped**. For acoustics the same equation describes: a mass on a spring; an RLC circuit; a **Helmholtz resonator** (air slug in a neck — stiffness of the compressed volume, mass of the slug); a loudspeaker cone suspension; and — most importantly — **every normal mode of a bounded system**, since separation of variables (§4.6) reduces each mode to an oscillator in time. The driven-oscillator solution, a sum of a transient and a steady-state particular solution at the driving frequency, is the template for resonance phenomena throughout Part 7 (evidence: Level B; physical acoustics of oscillators per [D10-B21, D10-B23]).

Two ODE-level facts recur in disguise: the **eigenfrequency** condition (a cavity mode exists only when its spatial pattern satisfies boundary conditions — the spatial problem is an eigenvalue problem, §4.6) and the **quality factor** Q = ω₀/Δω = 2π·(stored energy)/(energy lost per cycle), which measures resonance sharpness and underlies decay-time and reverberation theory (§5.10, §6.6).

### 4.2.1 Acoustic analogues of the oscillator

The oscillator equation is not merely an analogy — several acoustic elements *are* literally oscillators. A Helmholtz resonator is an air mass m_a in a neck attached to a compliant volume V: the volume's compression provides stiffness k_s = ρ₀c₀²S_n²/V and the slug provides mass m_a = ρ₀L_eff S_n, giving ω₀ = c₀√(S_n/(V L_eff)) — the formula behind bottle resonances, car-cabin boom, and Helmholtz silencers (Part 9). A loudspeaker's moving coil in its suspension is a driven oscillator whose resonance peak shapes its bass response. A drum membrane mode, a guitar string mode, and each room mode of §4.6 are all, at fixed spatial pattern, the same ODE in time. Recognizing this unity is the practical payoff of ODE theory: every resonance curve, every decay rate, every Q measurement in Parts 7–9 is oscillator mathematics wearing a spatial costume (Level B; [D10-B21, D10-B23]).

## 4.3 Partial differential equations: classification and the wave equation's place

A PDE relates a field to its derivatives in several variables. The classification that governs solution strategy:

- **Elliptic** (e.g., Laplace's equation ∇²φ = 0): boundary-value problems, no propagation, solutions depend globally on all boundaries. Steady-state diffusion, electrostatics.
- **Hyperbolic** (e.g., the wave equation): initial-value problems, finite propagation speed, characteristics (lines along which information travels). *This is the class of acoustics.*
- **Parabolic** (e.g., the heat equation ∂T/∂t = κ∇²T): infinite propagation speed, smoothing/irreversibility. Appears in acoustics only as the *energy-density diffusion equation* of statistical room acoustics (§6.6, Part 10) and in attenuation-dominated long-range ocean propagation.

The **wave equation** in 3D,

  ∂²p/∂t² = c₀² ∇²p,

is hyperbolic because its second-order structure yields characteristic surfaces x ± c₀t = const along which disturbances travel at exactly c₀ — the mathematical statement that sound propagates finitely fast. In one dimension the general solution is d'Alembert's form p(x,t) = f(x − c₀t) + g(x + c₀t): arbitrary right- and left-moving profiles, each translating rigidly at c₀ — the cleanest possible demonstration that hyperbolic equations propagate *shape*, not just energy. In higher dimensions no such closed general solution exists, which is why the Green's-function machinery of §4.7 is needed: the 3D spherical wave e^{ikR}/R is the Huygens wavelet, and superposition of wavelets rebuilds the general solution.

Characteristics deserve a second look because they generate the **method of characteristics**: along a characteristic, the PDE reduces to an ODE, so initial data propagate along characteristic curves — the basis of ray acoustics (§6.3) and of the transport equations of high-frequency asymptotics (eikonal equation, ray paths; Part 7). The ray picture is thus not an independent approximation but the short-wavelength limit of the hyperbolic structure itself — geometrical acoustics is what hyperbolicity looks like when k → ∞ (Level B; [D10-B21, D10-B30]).

The **Helmholtz equation**

  ∇²p + k²p = 0,   k = ω/c₀,

an elliptic-looking equation that is not: Helmholtz inherits hyperbolicity through the radiation/causality condition (outgoing waves only), which selects the correct Green's function (§4.7) and forbids the exponentially growing solutions the purely elliptic reading would allow. This subtlety — Helmholtz is *not* Laplace's equation with a sign change — is a standard source of error; the Sommerfeld radiation condition is the fix (Level B; [D10-B21, D10-B30]).

### 4.3.1 Parabolic limit and the energy equation

Parabolic equations do enter acoustics in two disguised ways. First, when attenuation dominates propagation — very low frequencies over very long distances, or energy transport well beyond the coherence length — the wave equation coarse-grains into a **diffusion equation for acoustic energy density** E(**r**,t): ∂E/∂t = D_E ∇²E with diffusion coefficient D_E related to c₀ and mean free path. This is the mathematical basis of Sabine/Eyring statistical room acoustics (§6.6, §5.10) and of the diffusion approximation in underwater acoustics. Second, the **telegraph equation** — wave equation plus first-order damping ∂p/∂t term — interpolates between hyperbolic (short times, wavefront) and parabolic (long times, diffusion); it governs lossy transmission lines and, acoustically, strongly attenuating porous media. Recognizing when the parabolic limit applies is a matter of comparing propagation time to absorption time — the same criterion that decides whether reverberation or diffusion language is appropriate in a given room (Level B; [D10-B21, D10-B26, D10-B30]).

## 4.4 Fourier analysis: spectra of wavefields

Because the wave equation is linear, **any** solution decomposes into harmonic solutions; Fourier theory is therefore not a convenience but the *native language* of linear acoustics.

- **Fourier series**: a periodic waveform p(t) of period T = 1/f₀ expands as Σ c_n e^{−inω₀t} with c_n = (1/T)∫p e^{+inω₀t}dt — the harmonic series of musical acoustics (§7.9).
- **Fourier transform pair**: P(ω) = ∫p(t)e^{iωt}dt, p(t) = (1/2π)∫P(ω)e^{−iωt}dω — the spectrum of a pulse, a room impulse response, or a sonar echo.
- **Multidimensional extension**: p(**r**) = (2π)^{−3}∫∫∫ P(**k**)e^{i**k**·**r**} d³k — the angular spectrum of a field; plane-wave decomposition underlies beamforming, waveguide modes, and scattering theory.
- **Parseval's theorem**: ∫|p(t)|²dt = (1/2π)∫|P(ω)|²dω — energy conservation between time and frequency domains; the reason spectra are physically meaningful (they are energy distributions).
- **Bandwidth–duration product**: Δf·Δt ≳ 1/(4π) — a pulse cannot be simultaneously sharp in time and narrow in frequency. This single inequality governs pulse-echo resolution in ultrasound (Part 9), sonar range resolution, and the time–frequency trade-off of all acoustic signals. Heisenberg-like not because of quantum mechanics but because Fourier duality is the same mathematics.

### 4.4.1 A worked spectral example

A Gaussian pulse p(t) = p₀ exp(−t²/2τ²) has transform P(ω) ∝ exp(−ω²τ²/2) — its spectral width Δω ~ 1/τ, confirming the bandwidth–duration product with the Gaussian saturating it (Gaussians minimize time–bandwidth product, which is why window functions for spectral analysis are chosen near-Gaussian). The same pulse radiated from a point source produces, at distance r, the delayed and geometrically spread version p(r,t) = (p₀r₀/r) exp(−(t−r/c₀)²/2τ²): propagation delays and dilutes but does not distort the *shape* in a nondispersive medium — dispersion (§3.8) is precisely the failure of this statement. The analytic signal and its envelope — obtained via the Hilbert transform p_a(t) = p(t) + iH[p](t) — give instantaneous amplitude and phase of narrowband signals; used for envelope detection, group-delay measurement, and time–frequency analysis (D42/D38). We use it here only as a named tool; its full development belongs to signal-processing domains.

Evidence: Level B–A (mathematical fact; applied throughout [D10-B21–B23]).

## 4.5 Complex notation: phasors and spectral filters

A real harmonic field p(t) = Re{P e^{−iωt}} is represented by the complex amplitude (phasor) P = |P|e^{iφ}. Linear operations — differentiation, integration, filtering — become algebraic in the phasor domain: ∂/∂t → −iω, ∂/∂x → ik for a +x-traveling wave, impedance → multiplication by Z₀. The convention e^{−iωt} is used throughout; the alternative e^{+iωt} flips signs of all imaginary parts — a translation hazard we manage by consistency.

Time-averaged products simplify: ⟨Re{Ae^{−iωt}}·Re{Be^{−iωt}}⟩ = ½Re{A*B} — e.g., intensity I = ½Re{P**V***} for phasors P, **V** (vector generalization of §3.5's ⟨p**v**⟩). Phasor notation converts the entire steady-state acoustics of Part 5 into complex algebra.

### 4.5.1 Level arithmetic (applied)

Levels add by power, not by level: incoherent sources combine as L_tot = 10log₁₀ Σ_j 10^{L_j/10} (intensity/power), or 20log₁₀|Σ_j p_j| when phases matter. Doubling intensity = +3.01 dB; doubling distance of a spherical wave = −6.02 dB; cylindrical = −3.01 dB — constants used constantly in Parts 7 and 9. Decibels are dimensionless logarithmic ratios; every level statement requires its reference (§3.6).

### 4.5.2 Frequency weighting A/C/Z (IEC 61672)

Weighting networks are **frequency-dependent filters** applied to the spectrum before computing a level — hence their natural place here. IEC 61672-1 defines the analog weighting curves by the magnitude responses (f in Hz):

  R_A(f) = (12194² f⁴) / [(f² + 20.6²)√(f² + 107.7²)√(f² + 737.9²)(f² + 12194²)]
  A(f) = 20 log₁₀ R_A(f) + 2.00  dB

  R_C(f) = (12194² f²) / [(f² + 20.6²)(f² + 12194²)]
  C(f) = 20 log₁₀ R_C(f) + 0.06  dB

  Z(f) = 0 dB (flat, unweighted)

with normalized corner frequencies more precisely f₁ = 20.598997, f₂ = 107.65265, f₃ = 737.86223, f₄ = 12194.217 Hz (Annex E of IEC 61672-1); the +2.00 dB (A) and +0.06 dB (C) offsets normalize each curve to 0 dB at 1 kHz. A-weighting approximates the 40-phon equal-loudness contour and dominates environmental and occupational noise regulation; C-weighting approximates the 100-phon contour and is used for high-level/peak measurements; Z is the unweighted reference. Standard nominal values: A(100 Hz) ≈ −19.1 dB, A(31.5 Hz) ≈ −39.4 dB, A(4 kHz) ≈ +1.0 dB, A(16 kHz) ≈ −6.6 dB; C is within ~±0.5 dB of flat between ~50 Hz and 10 kHz and rolls off below ~30 Hz and above ~10 kHz. Evidence: Level A for the standard's formulas (IEC 61672-1 [D10-B47]); psychoacoustic basis in §7.12 and PHYS-D38.

## 4.6 Separation of variables and eigenfunctions of bounded domains

A bounded acoustic domain (room, duct, cavity) with separable geometry reduces the Helmholtz equation to **ordinary** eigenvalue problems: assume p(**r**) = X(x)Y(y)Z(z), substitute, divide by XYZ, and set each term equal to a separation constant — each constant is an eigenvalue, each factor solves a 1D Sturm–Liouville problem whose eigenfunctions are sines/cosines (rectangular), Bessels (cylindrical), or Legendre/spherical harmonics (spherical), subject to boundary conditions (p = 0 pressure-release; ∂p/∂n = 0 rigid; impedance for absorptive walls).

The result is a **modal expansion**: p(**r**,t) = Σ_n a_n ψ_n(**r**)e^{−iωt}, where {ψ_n} are orthogonal eigenfunctions and the allowed ω_n are the **eigenfrequencies** — discrete because the domain is bounded. Completeness of the eigenfunctions (Sturm–Liouville theory) guarantees the expansion represents any field satisfying the boundary conditions; the coefficients are projection integrals a_n = ∫p ψ_n dV/∫ψ_n² dV.

### 4.6.1 Sturm–Liouville structure and modal density

Each separated factor solves a Sturm–Liouville problem of the form −(p(x)y′)′ + q(x)y = λw(x)y with eigenvalue λ and weight w; the eigenfunctions are orthogonal under ∫w y_m y_n dx = 0 (m≠n) and complete. For the rigid rectangular room of Worked Example 1 the eigenfunctions are cos(nπx/L_x)cos(mπy/L_y)cos(lπz/L_z) and the eigenvalues are (c₀π/2)²(n²/L_x² + m²/L_y² + l²/L_z²) — the squared eigenfrequencies are *additive in inverse-square dimensions*, which is why tangential and oblique modes densely fill the spectrum above the first few axial modes. At high frequency the mode count below f grows as N(f) ≈ (4π/3)Vf³/c₀³ (Weyl's law for the Neumann/rigid cavity; the counting function of −∇²), giving modal density dN/df = 4πVf²/c₀³ — a result that underlies the statistical assumption of diffuse fields: when many modes overlap within a bandwidth, individual modes become indistinguishable and energy transport becomes diffusive (§6.6). The crossover from modal to statistical description is one of the central structural ideas of room acoustics (Level B; [D10-B21, D10-B26]).

## 4.7 Green's functions: from point sources to all fields

The **Green's function** G(**r**, **r**′; t) is the field produced by a unit impulse source at **r**′ — the acoustic analogue of the impulse response of a linear system. Because the wave equation is linear, *any* source distribution radiates as the superposition (convolution) of Green's functions:

  p(**r**,t) = ∫∫∫∫ G(**r**,**r**′; t−t′) q(**r**′,t′) dV′ dt′,

where q is the volume source density. This single representation — the **retarded potential** integral — generates every radiation formula in acoustics: the point source's spherical wave, the Rayleigh integral for baffled pistons, the Kirchhoff–Helmholtz diffraction integral (§4.8), and the boundary-element method of computation (D42). The retarded-time argument (t′ = t − |**r**−**r**′|/c₀) encodes causality: only sources within the past light cone contribute.

For the Helmholtz equation in free space, G satisfies ∇²G + k²G = −δ(**r**−**r**′), and the outgoing solution is the spherical wave G = e^{ikR}/(4πR) with R = |**r**−**r**′| (Sommerfeld radiation condition selects the sign). The derivation is short enough to sketch: away from the source the equation is homogeneous, so spherical symmetry gives G = A e^{ikr}/r + B e^{−ikr}/r; the radiation condition kills the incoming term (B = 0); integrating ∇²G + k²G over a small sphere of radius ε around the source gives 4πA = −1 by the divergence theorem applied to the ∇²G term (the k²G term vanishes as ε³), fixing A = −1/4π — hence G = e^{ikR}/(4πR) for the convention ∇²G + k²G = −δ. Time-domain counterpart: G = δ(t − R/c₀)/(4πR) — Huygens' spherical wavelet, the mathematical form of Huygens' principle (§4.8).

Boundaries modify G: the Green's function for a rigid or pressure-release wall is the free-space G plus an image source (method of images — Worked Example for a source near a rigid plane: G_total = e^{ikR₁}/(4πR₁) ± e^{ikR₂}/(4πR₂) with sign set by boundary type); for general boundaries G is constructed by eigenfunction expansion in the domain (§4.6) or by boundary integrals (§4.8). This layered structure — free-space G, then images, then modal sums, then integral equations — is the standard escalation path of every acoustic calculation (Level A–B; Rayleigh's treatment in [D10 primary #8], modern in [D10-B21, D10-B44]).

## 4.8 Distributions, delta sources, and integral representations

Acoustic sources are often idealized as **point sources** — pressure fields singular at a point — which require **distributions**: the Dirac delta δ(**r**) defined by ∫f(**r**)δ(**r**−**r**′)dV = f(**r**′), the derivative δ′ for dipoles, and their use in source terms q = Qδ(**r**−**r**′). Distribution theory (Schwartz; applied throughout D03) legitimizes these objects; physically they are the thin-source limit of finite sources. With delta sources, the wave equation's solution is *by definition* the Green's function — the distributional viewpoint makes §4.7's superposition theorem almost tautological, which is why it is so powerful.

**Huygens' principle** — every point of a wavefront acts as a secondary source — acquires precise form through the Green's function: the field at **r** equals an integral of sources and their normal derivatives over any enclosing surface. The **Kirchhoff–Helmholtz integral** makes this quantitative for the Helmholtz equation: for a source-free region V bounded by surface S,

  p(**r**) = ∮_S [G ∂p/∂n − p ∂G/∂n] dS,

so the field inside is determined by pressure and its normal derivative *on the surface alone* — a boundary-data theorem that makes the interior field computable from surface measurements (the principle behind near-field acoustic holography and boundary-element methods). The formula requires both p and ∂p/∂n on S; the Rayleigh integral for a baffled plane reduces it to a single integral when one of the two quantities vanishes by symmetry.

**Sommerfeld's half-plane solution** (§2.9.2) is the canonical application: exact diffraction of a plane wave by a semi-infinite rigid screen, interpolating between ray optics far away and cylindrical-wave behavior near the edge — the first exact solution showing that wave theory, not ray theory, governs diffraction. Its modern descendants are the Wiener–Hopf and null-field methods for arbitrary screens (D03/D42 territory). Full derivation: Crighton et al. [D10-B30]; Morse & Ingard [D10-B21] (Level B).

## 4.9 Special functions for curved geometries

Cartesian separation (§4.6) uses sines and cosines; cylindrical and spherical domains produce the classical special functions (D03 supplies the theory):

- **Bessel functions** J_n(kr), Y_n(kr), and Hankel functions H_n^(1,2)(kr) = J_n ± iY_n solve the radial Helmholtz equation in cylindrical coordinates. Physical selection: outgoing cylindrical waves use H_n^(1) (asymptotically ∝ e^{ikr}/√r); J_n alone gives standing cylindrical waves; Y_n is singular at r = 0 and therefore excluded from problems containing the axis — the same singularity-selection logic as the Sommerfeld condition in §4.7. Applications: line sources, duct modes (the (n,m) mode indices of a circular duct are Bessel zeros), circular piston radiation, cylindrical room modes. The large-argument asymptotic J_n(kr) ≈ √(2/πkr)cos(kr − nπ/2 − π/4) shows Bessel waves locally plane at distances ≫ λ — the curved→ray transition again.
- **Legendre functions** P_l(cos θ) and **spherical harmonics** Y_lm(θ,φ) solve the angular Helmholtz equation on the sphere. Applications: spherical multipole expansions (each l is a multipole order — monopole l=0, dipole l=1, quadrupole l=2 — the same multipoles as electrostatics and Lighthill's aeroacoustic multipoles, §7.8/§10.7), scattering by spheres (Mie theory analogue, Part 10), and the spherical mode expansions of underwater acoustics. The free-space spherical wave itself expands as e^{ikR}/R = ik Σ_l (2l+1) j_l(kR) P_l(cos γ) — the addition theorem that makes multipole scattering calculations systematic.

Orthogonality and completeness of both families permit modal expansions exactly as in §4.6; their asymptotics recover plane-wave behavior far from the axis — the curved-wave → ray transition. Evidence: Level B (mathematics); acoustic applications in [D10-B21, D10-B27, D10-B34].

## 4.10 Numerical methods: finite differences and FDTD

When analytic separation fails — arbitrary geometry, inhomogeneous media, nonlinearity — the wave equation is solved numerically. The **finite-difference time-domain (FDTD)** method discretizes the wave equation directly: replace derivatives by differences on a staggered grid (Yee's scheme, 1966) and march in time. The 1D update for p_tt = c₀²p_xx is the explicit leapfrog

  p_i^{n+1} = 2p_i^n − p_i^{n−1} + (c₀Δt/Δx)²(p_{i+1}^n − 2p_i^n + p_{i−1}^n),

second-order accurate in both space and time, trivially parallel, and — crucially — *local*: each update needs only nearest neighbors, exactly mirroring the finite propagation speed of the continuum equation. Stability requires the **CFL condition** c₀Δt ≤ Δx/√D (D = dimension): the numerical domain of dependence must contain the physical one — a direct numerical shadow of hyperbolicity (§4.3). Violating CFL does not merely degrade accuracy; the scheme goes exponentially unstable.

FDTD is authoritative in computational acoustics and is treated in full under D42; here we note only that *the same CFL condition that makes electromagnetics FDTD stable is the wave equation's* — scalar acoustics is the simpler cousin. Frequency-domain alternatives (boundary-element, finite-element, spectral methods) trade time-stepping for matrix solves and dominate when only a few frequencies matter; time-domain methods dominate for transients, nonlinearities, and broadband problems (Part 9, Part 10). Evidence: Level B; Yee 1966 as cited in the FDTD literature (D42 authoritative).

### Worked example 1 — eigenfrequencies of a rectangular room (separation of variables, §4.6)

Consider a rectangular room L_x = 12.0 m, L_y = 7.0 m, L_z = 3.5 m with rigid walls (∂p/∂n = 0) and c₀ = 343 m/s (20 °C). The rigid-wall eigenfrequencies are

  f_{nml} = (c₀/2)√[(n/L_x)² + (m/L_y)² + (l/L_z)²],   n,m,l = 0,1,2,… (not all zero).

Evaluating the lowest modes:

| (n,m,l) | f (Hz) | mode type |
|---|---|---|
| (1,0,0) | 14.3 | axial, length |
| (0,1,0) | 24.5 | axial, width |
| (0,0,1) | 49.0 | axial, height |
| (1,1,0) | 28.3 | tangential |
| (1,0,1) | 51.0 | tangential |
| (0,1,1) | 54.8 | tangential |
| (2,0,0) | 28.6 | axial |
| (1,1,1) | 56.6 | oblique |

Example computation: f_{010} = (343/2)(1/7.0) = 343/14 = 24.5 Hz. The low-frequency region below ~200 Hz is densely but *discretely* populated — this modal structure is why small rooms boom at bass frequencies and why modal decay matters for bass response (§7.4, §6.7). The figure below illustrates the geometry.

**Figure 4.1 (description).** A perspective sketch of the rectangular enclosure 12.0 × 7.0 × 3.5 m with the three lowest axial eigenmodes drawn as standing-wave pressure patterns along each axis: along x, one half-wavelength (pressure antinode at each end wall, node at mid-length); along y, one half-wavelength; along z, one half-wavelength. Pressure-release walls would show the complementary pattern (node at walls, antinode at center). Caption notes that for rigid walls the pressure pattern is cos(nπx/L_x)cos(mπy/L_y)cos(lπz/L_z).

### Worked example 2 — A-weighted level of a single tone

A 100 Hz tone at p_rms = 1.0 Pa has unweighted L_p = 20log₁₀(1.0/2×10⁻⁵) = 20log₁₀(5×10⁴) = 93.98 dB. Its A-weighted level subtracts |A(100 Hz)| ≈ 19.1 dB → L_A ≈ 74.9 dB; its C-weighted level subtracts |C(100 Hz)| ≈ 0.3 dB → L_C ≈ 93.7 dB. The same physical tone reads ~19 dB "lower" on an A-weighted meter — the formal statement that the ear is far less sensitive at 100 Hz than at 1 kHz at moderate levels. At 1 kHz the same pressure gives L_p = 93.98 dB and L_A = L_C = L_p by normalization. These corrections are standard table values of IEC 61672-1 [D10-B47] (Level A for the standard).

## 4.11 Summary of Part 4 and transition

Part 4 has fixed the mathematical objects — fields, operators, ODE/PDE classification, Fourier duality, phasors, eigenfunction expansions, Green's functions, distributions, special functions, and numerical stability — that Part 5 now deploys to *derive the governing equations of acoustics from physical conservation laws*. The wave equation ∇²p = c₀⁻²∂²p/∂t² appears here as a given hyperbolic PDE; Part 5 shows where c₀ and the equation itself come from.

*Part 4 concludes. Part 5 derives the fundamental laws and equations: conservation laws → wave equation, speed of sound, constitutive relations, impedance, boundary conditions, level laws, elastic waves, Sabine, nonlinear equations, and the sonar equation.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          4 (complete); Parts 1–3 complete
CURRENT CHAPTER:       Ch. 1–4 (Parts 1–4 complete)
COMPLETED SECTIONS:    Part 4 §§4.1–4.10 complete (vector fields/calculus
                       operators, ODE oscillator archetype, PDE classification
                       hyperbolic/elliptic/parabolic + Helmholtz caveat,
                       Fourier analysis incl. Parseval + bandwidth-duration,
                       phasor convention e^{-iωt} + level arithmetic + IEC 61672
                       A/C/Z weighting formulas with verified constants,
                       separation of variables + modal expansion, Green's
                       functions + retarded potentials, distributions/delta/
                       Huygens/Kirchhoff–Helmholtz intro, Bessel/Hankel +
                       Legendre/spherical harmonics, FDTD + CFL intro)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md); Part 4 complete,
                       no split needed
APPROXIMATE WORD COUNT: 5,013 this installment (wc -w); cumulative ~15,235 of
                       75,000 target
SOURCES CONSULTED:     Morse & Ingard [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Kuttruff [D10-B26];
                       Medwin & Clay [D10-B27]; Crighton et al. [D10-B30];
                       Beranek [D10-B24]; Junger & Feit [D10-B44]; Godin
                       [D10-B45]; IEC 61672-1 [D10-B47]; Rayleigh [primary #8];
                       Darrigol [D10-B52]; no unlisted citations used
EQUATIONS DOCUMENTED:  ∇²p = c₀⁻² ∂²p/∂t²; Helmholtz ∇²p + k²p = 0;
                       mẍ + cẋ + k_sx = F(t); Q = ω₀/Δω;
                       Δf·Δt ≳ 1/(4π); ⟨Re{Ae^{-iωt}}Re{Be^{-iωt}}⟩ =
                       ½Re{A*B}; I = ½Re{P*V*}; L_tot = 10logΣ10^{L/10};
                       A/C/Z weighting formulas + constants (f₁=20.598997,
                       f₂=107.65265, f₃=737.86223, f₄=12194.217 Hz;
                       +2.00 dB A / +0.06 dB C normalization; Z flat);
                       f_{nml} = (c₀/2)√[(n/Lx)²+(m/Ly)²+(l/Lz)²];
                       G = e^{ikR}/(4πR), G = δ(t−R/c₀)/(4πR);
                       CFL c₀Δt ≤ Δx/√D
IMPORTANT CONCEPTS ESTABLISHED: convention block (p=excess pressure, e^{-iωt}
                       phasors, SI units); ∇/div/curl physical meanings in
                       acoustics; Helmholtz is NOT Laplace+sign (Sommerfeld
                       radiation condition); Fourier duality as native language
                       of linear acoustics; bandwidth-duration; weighting =
                       spectral filter; Sturm–Liouville eigenexpansions;
                       retarded-time causality; Kirchhoff–Helmholtz surface
                       integral; outgoing Hankel H_n^(1) ~ e^{ikr}/√r;
                       multipole orders l=0,1,2 ↔ monopole/dipole/quadrupole;
                       CFL = numerical shadow of hyperbolicity
CROSS-REFERENCES CREATED: D01 (ODEs/oscillators), D03 (vector calculus,
                       distributions, special functions, retarded potentials),
                       D04 (calibration), D09 (elastic eigenproblems),
                       D38 (psychoacoustics/equal-loudness), D42 (FDTD/BEM),
                       D43 (transducers/impedance analogy)
UNRESOLVED RESEARCH QUESTIONS: none new; Part 4 preliminary-form intensity
                       example in Inst-02 §3.5 used Z₀ = 413 Pa·s/m
                       (ρ₀ = 1.204 kg/m³, c₀ = 343 m/s at 20 °C) — keep consistent
KNOWN ERRORS REQUIRING REVIEW: none; A/C/Z constants verified against
                       IEC 61672-1 Annex E formulations (f₁..f₄ breakpoints,
                       +2.00/+0.06 dB offsets) — nominal table values
                       (A(100 Hz) ≈ −19.1 dB etc.) cross-checked with standard
                       published tables; flag for Part 13 constants table
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-04.md — Part 5 Fundamental
                       Laws & Equations (§§5.1–5.13 per TOC: conservation laws
                       → wave equation derivation chain (continuity + linearized
                       Euler + adiabatic constitutive relation), linear acoustic
                       wave equation + d'Alembert general solution, c₀ =
                       √(∂p/∂ρ)_s = √(γP/ρ) = √(γRT/M) derivation +
                       temperature dependence, constitutive relations
                       p = c₀²ρ′, **v** = −(1/ρ₀)∫∇p dt, Z₀ = ρ₀c₀,
                       I = p_rms²/Z₀, boundary conditions + reflection
                       coefficient, decibel addition laws, Navier elastic wave
                       equations c_L/c_T/Rayleigh, Sabine T₆₀ = 0.161V/ΣαS +
                       Eyring, Burgers/Westervelt/KdV + shock distance,
                       sonar equation, equation catalog table). TOC budget
                       ~9,000 words may require splitting into Inst-04 (5.1–5.7)
                       and Inst-05 (5.8–5.13) — decide by word budget at
                       generation time.
```
