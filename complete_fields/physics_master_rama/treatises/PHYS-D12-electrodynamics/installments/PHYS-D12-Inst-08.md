---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~8,000"
actual_word_count: "8,009 (this installment, wc -w; cumulative 59,692 in continuity record)"
completion_status: "IN PROGRESS — Installment 8"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~8,000
ACTUAL WORD COUNT:      8,009 (this installment, wc -w; cumulative 59,692 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 4–6 of this treatise (mathematical methods, governing equations, frameworks); Part 7 §§7.1–7.12 (radiation phenomena and mechanisms); Part 8 (measurement methods); Part 9 (applications); Part 5 §5.9 approximation hierarchy
PRIMARY SUBJECTS       Advanced and specialized topics in classical electrodynamics: radiation reaction and the classical electron theory, covariant radiation theory, exact synchrotron and undulator theory, coherent emission and classical FEL physics, advanced scattering (Mie details, physical optics, GTD), irregular waveguides and electromagnetic bandgap structures, dispersive/anisotropic media and causal bounds, ultrafast radiation (attosecond, few-cycle), inverse source and scattering problems, computational electrodynamics; then Part 11 comparative analysis of D12's boundaries with D11, D13–D16, D21, D36, D41, D42, D44, D45
RELATED DOMAINS:        PHYS-D11, PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45
MATHEMATICAL REQUIREMENTS: Four-vectors and field tensors, modified Bessel and Airy functions, Kramers–Kronig analyticity, integral equations of the first/second kind (MoM), Courant stability condition (FDTD), variational forms (FEM), inverse-problem conditioning (Parts 4–5, 9)
EXPERIMENTAL REQUIREMENTS: None assumed; this installment applies the measurement results documented in Parts 8–9 to advanced theory and draws on cited experimental literature
PRIMARY SOURCES        Abraham–Lorentz–Dirac and self-force literature [D12-B10, B23, B26, B37]; Minkowski covariant formulation [D12-B11]; Schwinger synchrotron theory [D12-B16]; Hofmann synchrotron/undulator monograph [D12-B39]; Mie [D12-B62]; Slater [D12-B65]; de Kronig Kramers–Kronig [D12-B70]; Landau–Lifshitz Classical Theory of Fields and Continuous Media [D12-B25, B26]; Jackson ch. 9/14/16 [D12-B19]; Zangwill [D12-B21]; Taflove–Hagness FDTD [D12-B38]; CODATA 2022 [D12-B41]; PDG [D12-B42]
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (70 verified entries, keys [D12-B01]–[D12-B70])
KNOWN LIMITATIONS:      Installments 9–10 pending; Parts 12–15 deferred; Abraham–Minkowski momentum remains unresolved (Level C/D, carried from Inst-07); classical radiation-reaction consistency remains a Level C/D open problem handed to Part 12; attosecond/HHG, metamaterial bounds, and hard inverse-scattering uniqueness are flagged at Level B–D; facility parameters remain Level B–C and must be verified at use time
NEXT INSTALLMENT:       PHYS-D12-Inst-09.md (Part 12 all open problems and research frontiers §§12.1–12.6: radiation-reaction consistency, Schwinger-limit fields, coherent-source frontiers, inverse scattering, causal/loss bounds, radiometric standards; then Part 13 §§13.1–13.6 reference and technical archive)
```

**Installment:** 08 · **Parts covered:** Part 10 §§10.1–10.10 (all advanced and specialized topics) and Part 11 §§11.1–11.4 (comparative analysis) · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# INLINE TABLE OF CONTENTS (this installment)

- **Part 10 — Advanced and Specialized Topics**
  - 10.1 Radiation reaction and classical electron theory — 10.1.1 Abraham–Lorentz–Dirac equation; 10.1.2 self-force and renormalization
  - 10.2 Covariant radiation theory — 10.2.1 retarded Green function in covariant form; 10.2.2 radiation invariants
  - 10.3 Synchrotron and undulator theory — 10.3.1 exact synchrotron spectrum; 10.3.2 undulator harmonics
  - 10.4 Coherent emission and FEL physics — 10.4.1 form factors and bunching; 10.4.2 classical FEL
  - 10.5 Advanced scattering — 10.5.1 Mie theory details; 10.5.2 physical optics and GTD
  - 10.6 Waveguide and cavity advanced topics — 10.6.1 irregular waveguides; 10.6.2 photonic/EM bandgap structures
  - 10.7 Media and metamaterials — 10.7.1 dispersive and anisotropic media; 10.7.2 causal bounds
  - 10.8 Ultrafast radiation — 10.8.1 attosecond pulse production; 10.8.2 few-cycle and carrier-envelope effects
  - 10.9 Inverse problems — 10.9.1 source reconstruction; 10.9.2 scattering inversion
  - 10.10 Computational electrodynamics — 10.10.1 CEM methods; 10.10.2 multiscale modeling
- **Part 11 — Comparative Analysis and Scientific Relationships**
  - 11.1 D12 vs D11 — 11.1.1 boundary table; 11.1.2 shared concepts
  - 11.2 D12 vs D13/D14/D15 — 11.2.1 circuits vs fields; 11.2.2 optics and quantum optics
  - 11.3 D12 vs D16/D21 — 11.3.1 relativity and QED
  - 11.4 D12 vs D36/D41/D42/D44/D45 — 11.4.1 plasma, experiment, computation, AMO, accelerators

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

*(This installment closes the technical content of the treatise with the deepest and most specialized material in classical electrodynamics: radiation reaction and the classical electron theory, the covariant formulation placing radiation in spacetime, the exact spectral theory of synchrotron and undulator sources, the pendulum dynamics of the free-electron laser, the asymptotic edge of scattering theory, waveguide geometries beyond the canonical ones, the causal constraints on electromagnetic media, the ultrafast frontier, inverse problems that turn fields back into sources, and the computational machinery carrying the theory into engineering. Where the classical theory is internally inconsistent — radiation reaction above all — the failure is documented as precisely as the consistent content, because the failure modes are part of the scientific record.)*

## 10.1 Radiation reaction and classical electron theory

### 10.1.1 Abraham–Lorentz–Dirac equation

The retarded-field formalism of Parts 5–6 computes the field of a prescribed charge trajectory. Self-consistency demands more: the charge's own field must act back on the charge, and that is the radiation-reaction problem — the oldest unresolved wound in classical electrodynamics [D12-B10, B23, B26; Level A as a problem statement]. The Abraham–Lorentz equation (1903, in the electron-theory tradition of Lorentz [D12-B06, B10]) adds to the external force a term proportional to the time derivative of acceleration:

m **a** = **f**_ext + (e²/6πε₀c³) **ȧ** = **f**_ext + m τ₀ **ȧ**,

where τ₀ = e²/(6πε₀mc³) = 2r_e/(3c) ≈ 6.26×10⁻²⁴ s is the characteristic radiation-reaction time built from the classical electron radius r_e = e²/(4πε₀mc²) ≈ 2.818 fm [D12-B41; Level A for the equation's derivation]. The covariant generalization is the Abraham–Lorentz–Dirac (ALD) equation, m du^μ/dτ = f^μ_ext + mτ₀ [d²u^μ/dτ² − u^μ (du_ν/dτ)(du^ν/dτ)], which preserves Lorentz covariance at the cost of third-order dynamics — acceleration appears in the equation of motion, so position and velocity alone do not determine the future [D12-B23, B26; Level A].

The pathology is immediate and rigorous. For constant external force, the ALD equation admits runaway solutions in which the charge accelerates exponentially, u ~ e^{t/τ₀}, extracting unlimited energy from its own field — violating energy conservation catastrophically. It also admits *pre-acceleration*: the charge begins to move before the external force arrives, an acausal response extending over times of order τ₀ [D12-B23, B26, B37; Level A]. Both are exact solutions, not approximations.

**Worked example 10.1-1 (units checked).** The runaway growth time is τ₀ ≈ 6.26×10⁻²⁴ s, but the *observable* consequence is governed by how quickly external forces compete. For an electron in a field E = 10¹¹ V/m (a typical RF cavity gradient), the external acceleration is eE/m_e ≈ 1.76×10¹⁹ m/s². For sinusoidal drive at angular frequency ω, the criterion for the reaction force to stay negligible is ωτ₀ ≪ 1, satisfied for all frequencies below ~10²³ rad/s — which is why the Abraham–Lorentz force is utterly negligible in every accelerator and laser-plasma application, yet the runaway solutions exist at *all* frequencies: perturbative smallness does not rescue the equation [D12-B19, B37; Level A for the scaling, Level C for interpreting it as harmless].

### 10.1.2 Self-force and renormalization

The divergence underlying the pathology is the self-energy of the point charge. The field energy in a sphere of radius ε around a charge diverges as ε → 0; Abraham's classical electron theory handles this by positing a finite classical radius and *renormalizing* the observed mass: m_obs = m_bare + (2/3)r_e mc²/ε-type corrections, with the electromagnetic self-energy contributing a finite fraction of the observed inertial mass [D12-B10, B23; Level A historically, Level C physically]. The program fails in detail — the self-stress tensor of a purely electromagnetic electron is not Lorentz-covariant without Poincaré stresses (non-electromagnetic internal forces), the "electron" ceases to be a point, and the mass decomposition is gauge-dependent — but the *method* of mass renormalization invented here is the direct ancestor of QED renormalization [D12-B26, B37; Level B].

The modern classical resolution is the Landau–Lifshitz reduction of order: substituting the ALD equation iteratively into its own radiation term yields a second-order equation m **a** = **f**_ext + τ₀ d**f**_ext/dt + O(τ₀²), which eliminates runaways at the cost of an effective description valid when τ₀|ȧ/a| ≪ 1 [D12-B26; Level A]. Beyond that, the consistent treatment is quantum: radiation reaction becomes stochastic, the ALD equation is recovered only as a semiclassical limit, and the full problem belongs to strong-field QED — the boundary flagged at §7.12(e) and owned jointly with D21/D22 [D12-B26, B69; Level B/C]. A modern classical effective-field-theory reformulation of the self-force problem exists; its detailed comparison with the ALD and Landau–Lifshitz forms is Level C/D territory deferred to Part 12 §12.1.

## 10.2 Covariant radiation theory

### 10.2.1 Retarded Green function in covariant form

Parts 4–5 developed the retarded Green function in 3+1 form, G(**r**, t) = δ(t − r/c)/(4πr), whose integral produces the retarded potentials of §5.2. The covariant reformulation, due essentially to Minkowski's 1908 synthesis [D12-B11], writes everything in terms of the four-potential A^μ = (φ/c, **A**) and the retarded Green function of the wave operator □ = ∂_μ∂^μ:

G_ret(x − x′) = (1/2π) δ((x − x′)²) θ(x⁰ − x′⁰),

where (x − x′)² is the Minkowski interval and θ enforces the future light cone — the covariant statement of causality: the field at x depends only on sources inside the past light cone of x [D12-B11, B26; Level A]. The Lorenz-gauge wave equation □A^μ = −μ₀J^μ (with □ = ∂_μ∂^μ and metric signature convention fixed once and for all) then yields, for a point charge q on worldline x_q^μ(τ),

A^μ(x) = (μ₀q/4π) u^μ(τ_ret) / [u_ν(τ_ret)(x^ν − x_q^ν(τ_ret))],

which is the covariant Liénard–Wiechert potential: the four-velocity u^μ = γ(c, **v**) contracts with the separation four-vector to produce the (1 − **n**·**β**) retardation denominator of §5.2 in a manifestly Lorentz-invariant way [D12-B21, B26; Level A]. The field tensor F^{μν} = ∂^μA^ν − ∂^νA^μ packages **E** and c**B** into one antisymmetric tensor whose Lorentz transformation laws are the field transformations of special relativity — the mathematical content of Minkowski's unification [D12-B11, B26; Level A].

### 10.2.2 Radiation invariants

The antisymmetry of F^{μν} guarantees two independent Lorentz invariants constructed from the fields. In SI units they are

I₁ = E² − c²B²,   I₂ = c **E**·**B**,

(the factors of c restoring dimensional consistency; in Gaussian units they read E² − B² and **E**·**B**). Their physical content is sharp: in any frame where I₂ = 0 one can find a frame with **E**⊥**B**, and the sign structure of I₁ classifies the field as electric-like (I₁ > 0), magnetic-like (I₁ < 0), or null/radiation-like (I₁ = 0). The radiation zone is the unique region where *both* invariants vanish: far from sources the fields are locally plane waves with E = cB and E⊥B, so I₁ = I₂ = 0 exactly — the covariant signature of radiation [D12-B19, B26; Level A]. Near fields carry nonzero invariants and cannot be transformed away; this invariant distinction is the rigorous version of the "induction vs radiation" split of §3.3, and it explains why radiation carries energy to infinity while reactive near fields store it locally [Level A].

The invariants also organize the polarimetry of synchrotron and undulator sources (§10.3): the two linear polarization components of synchrotron radiation correspond to projections of F^{μν} onto the orbit plane, and their ratio is fixed by the invariants evaluated in the electron's instantaneous rest frame — making polarization a Lorentz-invariant diagnostic of source kinematics [D12-B16, B39; Level B].

*Figure 10.2-1 (description).* *Covariant structure of the retarded field.* Panel (a): spacetime diagram of a point charge's worldline with the past light cone of a field point (x, t); the retarded point where the worldline pierces the cone is marked, illustrating that A^μ(x) depends only on the source history inside the cone. Panel (b): classification of field regions by the invariants (I₁, I₂): the radiation zone occupies the origin (null fields), near fields populate I₁ ≠ 0 half-planes, and the axes themselves correspond to purely electric or purely magnetic configurations in some frame. Axes labeled with SI-invariant combinations E² − c²B² and cE·B; regions annotated with physical interpretation.

## 10.3 Synchrotron and undulator theory

### 10.3.1 Exact synchrotron spectrum

The Liénard formula of §5.3 gives the total synchrotron power, but the *spectrum* requires the Fourier transform of the pulsed emission from each orbit — the calculation Schwinger completed in his 1949 classical theory of accelerated-charge radiation [D12-B16]. For an ultrarelativistic electron in a circular orbit of radius ρ, the spectral power per unit angular frequency is

P(ω) = (√3 e² γ ω / 8πε₀ c) [∫_{ω/ω_c}^∞ K_{5/3}(ξ) dξ],   ω_c = (3/2) γ³ c/ρ,

where K_{5/3} is a modified Bessel function and ω_c the critical frequency already used in §9.3.1 [D12-B16, B39; Level A]. The spectrum is broad — essentially flat below ω_c and exponentially suppressed above it — with half the power radiated below ω_c and a tail extending several ω_c. Expressed in the natural variable x = ω/ω_c, the shape is universal: every circular-orbit synchrotron source, from a storage ring to a supernova remnant, emits the same normalized spectrum; only ω_c and the total power P = e²cγ⁴/(6πε₀ρ²) change [D12-B16, B36, B39; Level A].

The same calculation resolves the polarization: the σ-component (electric field in the orbit plane) and π-component (perpendicular) carry different Bessel-function weights, giving a characteristic polarization that swings from linear in the orbital plane to elliptical/circular on-axis — the basis of synchrotron polarimetry in radio astronomy and of beamline polarimetry at light sources [D12-B16, B39; Level B].

**Worked example 10.3-1 (units checked).** For a 3 GeV electron (γ = 3×10⁹ eV/5.11×10⁵ eV ≈ 5.87×10³) in a bending magnet of radius ρ = 10 m, the critical energy is E_c = ħω_c = (3/2)ħcγ³/ρ = 1.5 × 1.973×10⁻⁷ eV·m × (5.87×10³)³ / 10 m ≈ 1.5 × 1.973×10⁻⁷ × 2.02×10¹¹ / 10 ≈ 6.0×10³ eV ≈ 6 keV — soft X-rays, exactly the regime of a mid-energy synchrotron bending-magnet beamline [D12-B39, B47; Level A for the formula; Level B–C for the illustrative machine parameters]. The corresponding critical frequency is ω_c = E_c/ħ ≈ 6.0×10³ eV / 6.582×10⁻¹⁶ eV·s ≈ 9.1×10¹⁸ rad/s, and the total power P = e²cγ⁴/(6πε₀ρ²) ≈ (2/3)r_e m_e c³ γ⁴/ρ² ≈ 1.3×10⁻⁴ W — a few hundred microwatts per electron, which multiplied by a 100 mA stored beam (~6×10¹⁷ e⁻) gives ~10¹³ W of total radiation, of which only the narrow beamline solid angle is usable [Level B–C for facility numbers].

### 10.3.2 Undulator harmonics

In a periodic magnetic structure the electron executes a transverse oscillation superimposed on forward drift, and the radiation becomes quasi-monochromatic — the physics of §7.5.2 made exact. The undulator parameter K = eB₀λ_u/(2πm_ec) ≈ 0.934 B₀[T] λ_u[cm] measures the transverse excursion in units of the reduced wavelength γλ̄_c; K ≲ 1 defines the undulator regime (harmonics well-separated, narrow bandwidth), while K ≫ 1 recovers the wiggler's broad synchrotron-like spectrum [D12-B39; Level A]. The resonant wavelength of harmonic n at observation angle θ is

λ_n = (λ_u/2nγ²)(1 + K²/2 + γ²θ²),

with on-axis fundamental λ₁ = λ_u(1 + K²/2)/(2γ²); planar undulators radiate predominantly odd harmonics with linear polarization in the plane, helical undulators radiate all harmonics with (ideally) circular polarization, and off-axis emission adds the γ²θ² angular term that sets the intrinsic opening angle ~1/(γ√n) [D12-B39, B45; Level A for the resonance law; Level B for polarization details]. Harmonic content is governed by Bessel-function coefficients of K, so tuning B₀ or the gap shifts every harmonic together — the tuning law already exploited in §9.3.1.

**Worked example 10.3-2 (units checked).** A 3 GeV electron (γ ≈ 5871) through a planar undulator with λ_u = 3.0 cm and B₀ = 0.36 T gives K = 0.934 × 0.36 × 3.0 ≈ 1.01. The fundamental wavelength is λ₁ = 0.03 m × (1 + 1.01²/2)/(2 × 5871²) = 0.03 × 1.51/(6.90×10⁷) ≈ 6.6×10⁻¹⁰ m = 0.66 nm, i.e., photon energy hc/λ₁ ≈ 1240 eV·nm/0.66 nm ≈ 1.9 keV — a hard-X-ray fundamental from a cm-scale device, the reason undulator beamlines displaced bending magnets as the primary source of modern light-source science [D12-B39, B47; Level A for the physics; Level B–C for the machine parameters]. The third harmonic (n = 3) lands at ~5.7 keV, and the bandwidth of each harmonic is Δλ/λ ≈ 1/N_u (N_u = number of periods), so a 100-period undulator delivers ~1% bandwidth — the narrowband brilliance that makes FEL seeding possible (§10.4) [Level B].

The quantum boundary was noted in §7.12(e): when ħω_c approaches γm_ec² the discrete recoil and spin-flip channels of Sokolov–Ternov theory [D12-B69] modify the classical Bessel spectrum — relevant at the highest-energy light sources and mandatory at colliders, negligible at the facilities of Part 9 [Level B].

*Figure 10.3-1 (description).* *Synchrotron and undulator spectra.* Panel (a): universal synchrotron spectral power P(ω)/P_tot versus x = ω/ω_c on log–log axes, showing the flat low-frequency plateau, the broad maximum near x ≈ 0.3, and exponential cutoff for x > 1; the σ and π polarization components sketched as dashed curves with their different weights. Panel (b): schematic undulator harmonic comb — narrow peaks at λ_n = λ_u(1+K²/2)/(2γ²n) for n = 1, 3, 5 (planar case), with relative heights set by Bessel coefficients in K, drawn for the worked-example parameters (3 GeV, λ_u = 3 cm, K ≈ 1); the wiggler limit K ≫ 1 indicated by the arrow toward a smooth continuum.

## 10.4 Coherent emission and FEL physics

### 10.4.1 Form factors and bunching

The bunch form factor of §7.7.1 — F(ω) = (1/N)Σ exp(iωt_j) — is the complete classical description of longitudinal coherence. Its deeper structure deserves the advanced treatment: F(ω) is the Fourier transform of the normalized longitudinal density profile, so bunch *shaping* is spectral engineering; the transverse form factor plays the same role for the transverse profile and couples to the radiation's angular spectrum through the phase factor exp(i**k**_⊥·**r**_⊥); and the shot-noise floor — the incoherent sum over uncorrelated particles — sets the seed from which any collective instability grows [D12-B45, B67, B68; Level A for the formalism, Level B for engineering practice]. In a storage ring or bunch compressor, the form factor can be measured directly (coherent transition-radiation or coherent synchrotron-radiation monitors) and used to infer bunch length with femtosecond resolution — one of the standard nonperturbative beam diagnostics of §9.3.3 [Level B].

### 10.4.2 Classical FEL

The free-electron laser is best understood as a relativistic pendulum. An electron in the combined undulator and radiation fields experiences a ponderomotive potential proportional to the radiation intensity times the undulator field; in the resonant frame the longitudinal dynamics reduce to a pendulum equation d²θ/dz² = −k_s² sinθ (with θ the phase of the electron relative to the radiation and k_s a gain coefficient set by beam and undulator parameters), whose separatrix defines the *bucket* that traps electrons and produces the microbunching of §7.7.2 [D12-B67, B68; Level B]. The quantitative outputs of the theory are: Madey's theorem (small-signal gain ∝ dP_spont/dω, i.e., maximum gain where the spontaneous spectrum has maximum slope), the BPN three-dimensional high-gain analysis with slippage, and the saturation mechanism in which trapped electrons execute synchrotron oscillations in the ponderomotive bucket and the radiation extracts a fixed fraction of the beam's kinetic energy [D12-B67, B68, B45; Level B].

Two advanced features complete the classical picture. *Harmonic lasing* — operation at odd harmonics of the fundamental — extends FELs to shorter wavelengths at the cost of gain and is the classical route to the hard-X-ray regime before SASE schemes matured [Level B]. *Seeding* — injecting an external or self-generated pulse — replaces shot noise as the start-up, improving stability and coherence; the transition from SASE to seeded to harmonic-seeded operation is the engineering history of modern FELs [D12-B18, B45, B46; Level B]. The quantum boundary — photon statistics, shot-noise discreteness, Sokolov–Ternov polarization [D12-B69], and ultimately the D15 description of light — is reached only at low gain or very short wavelengths; the classical pendulum remains the correct framework for the high-gain XFELs of Part 9 [Level B].

## 10.5 Advanced scattering

### 10.5.1 Mie theory details

The Mie coefficients a_l, b_l and partial-wave sums of §§4.6 and 5.6 are exact for a homogeneous sphere; the advanced content is in their asymptotic regimes. Three deserve emphasis. First, *anomalous diffraction*: for size parameter x = ka ≫ 1 with modest refractive index, the extinction efficiency approaches Q_ext → 2 — the extinction paradox of §5.6 derived from the edge-ray contribution of the geometric-optics wave plus diffraction — while the scattering pattern develops strong forward peaks describable by stationary phase [D12-B62, B24, B35; Level A]. Second, *resonances*: the Mie coefficients have poles near real frequencies corresponding to morphology-dependent (whispering-gallery-type) modes — light trapped by total internal reflection circulating inside the sphere — which produce narrow spectral features exploited in microsphere resonators and which are the classical precursors of the resonances of §10.6.2 [D12-B62; Level B]. Third, *internal-field and absorption structure*: when the sphere is absorbing, the coefficients acquire imaginary parts whose sum gives Q_abs, and the optical theorem of §5.6.2 continues to hold exactly — the partial-wave unitarity bound |S_l| ≤ 1 being the algebraic statement that absorption cannot exceed extinction [D12-B19, B62; Level A].

**Worked example 10.5-1 (units checked).** A water droplet of radius a = 10 μm at λ = 500 nm has x = 2πa/λ = 2π × 10/0.5 = 125.7 — deep in the Mie regime, far beyond Rayleigh (x ≪ 1) but short of the strict geometric limit; the extinction efficiency is already within ~10% of the asymptotic Q_ext = 2, consistent with anomalous diffraction, while the scattering pattern shows the forward diffraction lobe of angular width ~λ/a ≈ 0.05 rad ≈ 2.9° plus the rainbow structure at the ~42° primary-rainbow angle already discussed in §7.4 [D12-B62, B19; Level A for the framework; Level B for the specific droplet optics].

### 10.5.2 Physical optics and GTD

At high frequencies the exact Mie series becomes computationally unwieldy for electrically large objects (x ~ 10²–10³ for radar or optical scatterers), and asymptotic methods take over. *Physical optics* approximates the induced surface current by the geometrical-optics current on the lit portion of a smooth surface and integrates it — accurate for large smooth bodies at moderate angles, exact in the forward and specular directions, and the workhorse of radar-cross-section prediction [D12-B33, B35; Level B]. Its systematic corrections are the *edge* and *tip* diffraction terms of the geometrical theory of diffraction (GTD): Keller's diffraction coefficients attach cylindrical waves to every edge and vertex, with caustic corrections when those waves focus — the modern extension of the Sommerfeld half-plane solution [D12-B61, B35; Level B]. At the deepest level, *creeping waves* — surface waves diffracting around smooth convex bodies, first identified by Watson and Frank–Bach — explain the shadow-region field of a sphere and the resonance structure of Mie coefficients at high x, closing the circle between exact partial-wave theory and asymptotic ray theory [D12-B24, B35; Level C as classical-asymptotic content].

## 10.6 Waveguide and cavity advanced topics

### 10.6.1 Irregular waveguides

Canonical waveguides — rectangular, circular — are solved by separation of variables (§4.5). Real structures are bends, tapers, steps, junctions, and corrugations, and their analysis is *mode matching*: expand the field on each uniform section in its TE/TM eigenmodes, enforce continuity of tangential fields at each junction, and solve the resulting linear system for the modal amplitudes [D12-B27, B31, B32; Level A as method]. The method is exact in principle and converges rapidly because evanescent modes absorb the near-junction field; its practical subtleties are mode conversion (a bend couples TE to TM and to higher-order modes), mode orthogonality under nonuniform media, and the appearance of *complex* modes in lossy or open guides [Level B]. The equivalent circuit and network (S-parameter) formulations of microwave engineering (Pozar [D12-B30]) are the lumped description of the same mode-matching physics — the bridge to D13 already flagged in Part 11.

### 10.6.2 Photonic/EM bandgap structures

A waveguide with periodically modulated boundary conditions — a corrugated guide, a photonic crystal, an electromagnetic bandgap (EBG) structure — exhibits *band structure for light*: propagation constants become complex inside frequency gaps where no propagating mode exists, and defect cavities placed in the gap trap light with quality factors limited only by absorption and radiation loss [Level B for the physics; Level C for device specifics]. The classical electrodynamics of these structures is the Bloch-wave analysis of periodic media — the same mathematics as §4.5 applied to a periodic rather than uniform cross-section — and the slow-light regime near band edges, where the group velocity v_g → 0 while the density of states diverges, enhances light–matter interaction by orders of magnitude and underlies slow-light buffers and enhanced nonlinear devices [Level B/C]. Causality constrains what is achievable: Kramers–Kronig dispersion (§10.7.2) forbids a lossless bandgap with perfectly flat dispersionless propagation, so every slow-light or cloaking promise carries an absorption–bandwidth price [D12-B70; Level B].

## 10.7 Media and metamaterials

### 10.7.1 Dispersive and anisotropic media

The constitutive relations **D** = ε₀ε(ω)**E**, **B** = μ₀μ(ω)**H** of §5.1 and D11's matter theory become genuinely dispersive when ε and μ are complex functions of frequency — ε(ω) = ε′(ω) + iε″(ω) with ε″ ≥ 0 in passive media — and genuinely anisotropic when they become tensors ε_{ij}(ω), μ_{ij}(ω) in crystals and engineered media [D12-B25; Level A]. The consequences for radiation are threefold. Dispersion makes the wave equation frequency-dependent, so different spectral components of a pulse travel at different phase and group velocities — the physics of §10.8.2 and of anomalous dispersion near resonances. Anisotropy makes the dispersion relation a surface rather than a sphere: extraordinary waves, walk-off between phase and energy velocity, and — in hyperbolic media where ε_{∥}ε_{⊥} < 0 — the unbounded isofrequency surfaces that produce negative refraction and super-resolution imaging effects [Level B for hyperbolic media; Level C for device claims]. Spatial dispersion (**k**-dependence of ε) and nonlocality appear in metals at optical frequencies and in plasmas, complicating the local-constitutive picture of Parts 4–6 [Level B/C].

### 10.7.2 Causal bounds

The deepest constraint on all of the above is causality. The Kramers–Kronig relations of §4.3 — derived from the analyticity of the response function in the upper half of the complex-frequency plane — tie the real and imaginary parts of ε(ω) and μ(ω): absorption at one frequency *requires* dispersion at all others, and the response cannot be both lossless and nondispersive [D12-B70, B25; Level A]. Passivity adds positivity constraints (ε″ ≥ 0, μ″ ≥ 0 for passive media). Together these produce rigorous *bounds*: limits on achievable refractive index for a given loss, on bandwidth for a given delay, on optical forces for a given absorption, and on the performance of perfect absorbers, cloaks, and superlenses — making causal constraints a quantitative design tool rather than a philosophical remark [Level B for established bounds; Level C for frontier metamaterial-specific results]. The Abraham–Minkowski question of §7.8.2 is, at root, a question about which part of the medium's response is being tracked — the same bookkeeping ambiguity that causal bounds resolve by insisting on a definite system boundary [Level C/D].

## 10.8 Ultrafast radiation

### 10.8.1 Attosecond pulse production

The shortest pulses now produced are attosecond (10⁻¹⁸ s), and their production is at the boundary of this treatise: high-harmonic generation (HHG) in gases is a strong-field atomic process owned by D15, while X-ray FELs produce few-femtosecond and, in sliced or self-seeded configurations, sub-femtosecond and attosecond-scale pulses whose production is accelerator physics owned by D45 — but whose *characterization* is classical electromagnetics [D12-B18, B45, B46; Level B for the sources; Level A for the characterization physics]. The electrodynamics content here is the field-level description: an attosecond X-ray pulse is a classical electromagnetic wavepacket of duration Δt satisfying the bandwidth–duration bound of §7.11.2, carrying ~10¹⁰–10¹² photons per pulse at FEL facilities — far above the single-photon regime — and characterized by streaking, correlation, and spectral interferometry techniques that are all classical field measurements [Level B]. The one-cycle and sub-cycle regime is where the classical wavepacket description begins to strain: when the pulse contains only a few cycles, the carrier-envelope phase becomes a physical parameter and the slowly-varying-envelope approximation underlying §4.3's phasor formalism fails [Level B].

### 10.8.2 Few-cycle and carrier-envelope effects

A pulse of duration Δt at carrier frequency ν₀ contains N ≈ ν₀Δt cycles; at 800 nm (ν₀ ≈ 3.75×10¹⁴ Hz) a 5 fs pulse contains N ≈ 1.9 cycles — the few-cycle regime where the envelope is not slowly varying and the carrier-envelope phase (CEP), the phase of the carrier relative to the envelope maximum, becomes experimentally controllable and physically significant [Level B]. Classical pulse propagation in dispersive media is governed by the frequency-dependent propagation constant β(ω) = n(ω)ω/c: expanding β around ω₀ gives group velocity v_g = (dβ/dω)⁻¹ and group-velocity dispersion β₂ = d²β/dω², which broadens a pulse as it propagates. For a Gaussian pulse of duration τ₀ (intensity FWHM) through a medium with total GVD β₂L, the output duration is τ = τ₀√(1 + (4ln2·β₂L/τ₀²)²) — the standard result of linear pulse propagation [D12-B19, B25; Level A for the formula; Level B for parameters].

**Worked example 10.8-1 (units checked).** A 5 fs pulse at 800 nm in fused silica, whose β₂ ≈ 36 fs²/mm at this wavelength [Level B], propagating through 10 mm acquires β₂L ≈ 360 fs². Then 4ln2·β₂L/τ₀² = 2.77 × 360/25 ≈ 40, so τ ≈ 5 fs × √(1 + 1600) ≈ 5 × 40 ≈ 200 fs — a forty-fold broadening from a centimeter of glass, which is why few-cycle laser systems require dispersion-compensating mirrors and hollow-core fibers rather than bulk glass [D12-B19; Level A for the propagation formula; Level B–C for the β₂ value and application]. At the same time, the pulse's bandwidth Δν ≈ 0.44/5 fs ≈ 88 THz is ~23% of the carrier — deeply in the few-cycle regime where CEP stabilization is required for reproducible strong-field experiments [Level B].

## 10.9 Inverse problems

### 10.9.1 Source reconstruction

The forward problem — sources to fields — is solved by retarded potentials; the *inverse* problem — fields to sources — is the antenna measurement problem in disguise. The near-field to far-field (NF-FF) transform reconstructs a source's far-zone pattern from measurements on a surface enclosing it: expand the measured tangential fields in the source-free region's eigenfunctions (plane waves via plane-wave spectrum, or spherical harmonics for spherical surfaces), propagate each component to the far zone, and sum — exact for sources entirely inside the measurement surface [D12-B27, B28; Level A as method]. The practical issues are phase retrieval (measuring only amplitude loses the phase needed for coherent back-propagation), probe–source interaction (the measurement perturbs the field), and the conditioning of the transform: evanescent components decay exponentially with distance, so near-field information finer than ~λ/2 is lost within a wavelength of the source — a fundamental resolution limit, not a technical one [Level B]. Phase-retrieval algorithms (iterative Gerchberg–Saxton-type and convex-relaxation methods) recover phase from intensity measurements but suffer from ambiguities and stagnation; their analysis is Level C/D territory shared with computational imaging [Level C/D].

### 10.9.2 Scattering inversion

Reconstructing a scatterer's shape or material from its scattering data is the inverse problem of §4.6/§5.6 run backward. The Born-approximation inverse — linearizing the Lippmann–Schwinger equation and inverting the resulting Fourier relation — gives the object's Fourier components directly (diffraction tomography) but fails for strong scatterers and for angles that don't illuminate the object [D12-B19, B35; Level B]. Beyond Born, the problem is nonlinear and severely ill-posed: the map from shape to far-field pattern is many-to-one (different objects can produce identical patterns at a single frequency and direction), the inverse is exponentially sensitive to noise (the same evanescent-wave decay that limits §10.9.1), and uniqueness theorems exist only under strong a priori constraints (finite number of components, known material contrast, multi-frequency multi-static data) [Level C/D for the hard-analysis results]. The practical methods — distorted-wave Born iteration, contrast-source inversion, factorization methods for sampling — are active research areas whose rigorous status is Level C/D and belongs jointly to inverse-problem mathematics and D42 computational methods [Level C/D].

## 10.10 Computational electrodynamics

### 10.10.1 CEM methods

When analytical methods fail — arbitrary geometry, inhomogeneous media, broadband pulses — the Maxwell equations are solved numerically, and three method families organize the field [D12-B38; Level A for the taxonomy]. *Integral-equation methods* (moment method, MoM) reduce the problem to currents on surfaces and volumes via the Green function of §4.2, producing dense but well-conditioned systems for scattering and radiation problems; the Rao–Wilton–Glisson basis and fast-multipole acceleration are the standard implementations [Level B]. *Finite-difference time-domain* (FDTD, Taflove–Hagness [D12-B38]) discretizes Maxwell's equations on a Yee grid, evolves them in time, and handles broadband and transient problems naturally; the Courant condition Δt ≤ Δx/(c√3) is the stability constraint that couples spatial and temporal resolution [D12-B38; Level A]. *Finite-element methods* (FEM) discretize the weak (variational) form of the wave equation, handle complex geometry and material anisotropy naturally, and produce the large sparse systems solved by iterative methods — the standard tool for cavities, antennas, and photonic devices [Level B]. All three are approximations whose accuracy is controlled by mesh resolution relative to wavelength and by the V&V (verification and validation) protocol that compares against analytical solutions and measurement — the boundary to D42's numerical-methods treatise already noted in §4.8 [Level A as boundary].

### 10.10.2 Multiscale modeling

The deepest computational problem is bridging scales: a metamaterial's effective response emerges from subwavelength structure; an antenna's near field contains evanescent components invisible to the far field; a plasma's kinetic response underlies its dielectric function. *Homogenization* — replacing a periodic microstructure by effective ε, μ tensors — is rigorous when the structure is deep-subwavelength and fails near resonances, band edges, and when spatial dispersion matters (§10.7.1) [Level B]. *Domain decomposition* couples different methods to different regions (MoM for metal, FEM for dielectric, ray tracing for electrically large smooth regions) — the standard strategy for realistic platforms [Level B]. *Coupled physics* — fields driving particles (PIC), fields driving thermal or mechanical response — extends beyond electrodynamics proper into D36 and D27/D40 territory [Level B/C]. The central epistemic point is that every multiscale model is an *approximation with a declared validity boundary*, and the treatise's §5.9 hierarchy is the classical-electrodynamics version of that declaration [Level A].

---

# PART 11 — COMPARATIVE ANALYSIS AND SCIENTIFIC RELATIONSHIPS

*(Part 11 positions electrodynamics within the corpus. The organizing claim is that D12 owns the *radiation and propagation phenomena of classical electromagnetism* — what fields do when sources are time-dependent, when waves propagate in structures and media, when objects scatter, and how sources are reconstructed or computed — while neighboring domains own the *matter response, the circuit abstraction, the quantum description, the spacetime kinematics, or the experimental/computational machinery* that the same equations describe. The boundaries are drawn where the *questions* change, not where the *equations* change: the same Maxwell equations serve D11, D13, and D14, but the phenomena, approximations, and questions belong to different domains.)*

## 11.1 D12 vs D11

### 11.1.1 Boundary table

D11 (Electromagnetism) owns the *matter response and the constitutive foundations*: how materials polarize and magnetize, the microscopic origin of ε and μ, boundary conditions at material interfaces, and the quasistatic limit where fields follow sources instantaneously. D12 (Electrodynamics) owns the *radiation and propagation phenomena*: what happens when sources vary in time, when fields propagate as waves, when retardation and causality matter, and when the finite speed of light is the essential physics [Level A as boundary].

| Question | D11 (Electromagnetism) | D12 (Electrodynamics) |
|---|---|---|
| What is ε, μ? | Constitutive response of matter | Given ε(ω), μ(ω) as inputs |
| Boundary conditions | Interface conditions from D | Same conditions, but for wave problems |
| Quasistatics | Primary regime | Approximation of the wave theory |
| Radiation | Not the focus | Central subject |
| Retardation | Negligible | Essential |
| Potentials/gauges | Introduced | Used for radiation and covariance |
| Energy/momentum | Field energy density | Poynting flux, radiation pressure |

The boundary is cleanest in the quasistatic limit: when the system size L ≪ c/ω (equivalently L ≪ λ), D11's instantaneous description is exact and D12's wave corrections are perturbative; when L ~ λ or larger, D12's retardation is essential and D11's quasistatics fails. The same Maxwell equations serve both — the difference is which terms dominate and which questions are asked [Level A].

### 11.1.2 Shared concepts
n
Potentials, gauges, energy-momentum, and boundary conditions are shared infrastructure: the scalar and vector potentials of §3.2 are the same objects in both domains, the Lorenz and Coulomb gauges are choices that serve different problems (radiation vs quasistatics), the Poynting theorem of §5.1 is the energy conservation law of both, and the boundary conditions at material interfaces are the same matching conditions whether the problem is electrostatic or radiative [Level A]. The Abraham–Minkowski controversy of §7.8.2 is the sharpest shared problem: it arises precisely at the D11/D12 boundary, where the question of whether a dielectric is "part of the system" or "a boundary condition" determines which momentum bookkeeping is correct — and it remains unresolved at Level C/D [Level C/D].

## 11.2 D12 vs D13/D14/D15

### 11.2.1 Circuits vs fields

D13 (Electronics and Circuit Physics) owns the *lumped-element abstraction*: when components are small compared with wavelength, fields reduce to voltages and currents, Maxwell's equations become Kirchhoff's laws, and the transmission-line equations of §5.5 are the bridge. D12 owns the *field-level description*: the full wave solution, the modal expansions, the radiation patterns, and the questions that arise when the lumped approximation fails [Level A as boundary].

The boundary criterion is the electrical size: a component is lumped when its dimensions are ≪ λ/10 (a rule of thumb, Level B), transmission-line when one dimension is comparable to λ but cross-section is small, and waveguide/full-wave when two or more dimensions are ~λ. The same physics appears at three levels of description: a coaxial cable is a transmission line (D13), a rectangular waveguide is a modal structure (D12 §7.3), and a patch antenna is a radiating cavity (D12 §7.2) — all described by the same Maxwell equations, distinguished by which approximation is valid [Level A]. The S-parameter formalism of microwave engineering is the network abstraction of D12's modal scattering; the transition is seamless because both are exact in their regimes [Level A].

### 11.2.2 Optics and quantum optics

D14 (Classical Optics) owns the *ray and wave optics of light*: geometrical optics, interference, diffraction, polarization, and the paraxial wave equation — the λ → small limit of D12's full wave theory where the wavelength is small compared with all structure but the fields remain classical. D12 owns the *full-wave electrodynamics*: the exact solutions, the near fields, the evanescent components, the scattering resonances, and the questions that arise when the paraxial or ray approximation fails [Level A as boundary].

The boundary is the paraxial approximation: D14's wave optics assumes propagation predominantly along one axis with slow transverse variation; D12's full solutions include evanescent waves, near fields, and the vector nature of the field that D14's scalar treatment misses. The same diffraction integral appears in both — the Fraunhofer pattern of D14 is the far-zone of D12's Green function — but D12 adds the vector corrections, the polarization coupling, and the near-field structure that D14's scalar approximation neglects [Level A]. D15 (Modern and Quantum Optics) owns the *quantum and laser* description: photon statistics, quantum coherence, laser theory, and the quantum-electrodynamic vacuum — the boundary already flagged at §7.12(c) and §10.8.1 where the classical field description gives way to the quantized one [Level A as boundary].

## 11.3 D12 vs D16/D21

### 11.3.1 Relativity and QED

D16 (Special Relativity) owns the *kinematical foundations*: Lorentz transformations, spacetime geometry, relativistic dynamics, and the transformation laws that D12's covariant formulation uses. D12 owns the *electromagnetic applications*: the covariant potentials, the field tensor, the Liénard–Wiechert fields, and the radiation formulas that are the electrodynamic content of special relativity [Level A as boundary].

The relationship is that of foundation to application: D16 derives the Lorentz group and the transformation laws; D12 applies them to the electromagnetic field and obtains the covariant wave equation, the retarded Green function, and the radiation invariants of §10.2. The same Lorentz transformations govern both — D16 asks "how do coordinates and velocities transform," D12 asks "how do the fields and their sources transform" — and the answers are the same mathematics applied to different objects [Level A]. D21 (Quantum Field Theory) owns the *quantized* description: the photon as a quantum, the QED vacuum, the renormalized self-energy, and the strong-field QED of §7.12(e) and §10.1.2 — the boundary where the classical point charge's self-energy divergence is resolved by quantization rather than renormalization [Level A as boundary]. The Abraham–Lorentz–Dirac equation of §10.1 is the classical shadow of QED's radiation reaction; the Landau–Lifshitz reduction is the semiclassical approximation; the full quantum treatment belongs to D21/D22 [Level B/C].

## 11.4 D12 vs D36/D41/D42/D44/D45

### 11.4.1 Plasma, experiment, computation, AMO, accelerators

The remaining boundaries are with domains that *use* electrodynamics rather than *found* it:

- **D36 (Plasma Physics)** owns the *kinetic and collective* description of ionized media: the Vlasov equation, dielectric response, wave modes, and instabilities of plasmas. D12 supplies the single-particle radiation formulas (§7.9) and the dielectric boundary conditions; D36 owns the medium's own dynamics. The boundary is the plasma frequency: below it the medium is opaque to EM waves, above it the plasma supports its own modes — a boundary that is simultaneously D12's wave-propagation problem and D36's kinetic-theory problem [Level A].
- **D41 (Experimental Methods)** owns the *measurement techniques* and instrumentation: detectors, calibration, data acquisition, and the experimental method itself. D12 supplies the field-level predictions that the measurements test — the patterns, spectra, and cross sections of Parts 7–9 — while D41 owns the apparatus and the uncertainty analysis. The boundary is the observable: D12 predicts what the field *is*, D41 measures what the instrument *reads* [Level A].
- **D42 (Computational Methods)** owns the *numerical methods* themselves: the algorithms, convergence theory, and software of scientific computing. D12 uses the CEM methods of §10.10 as tools; D42 owns their mathematical foundations and their application across all domains. The boundary is the method vs the physics: D12 asks "what does Maxwell's theory predict," D42 asks "how do we compute it reliably" [Level A].
- **D44 (Atomic, Molecular, and Optical Physics)** owns the *matter response at the atomic scale*: atomic structure, transitions, and the microscopic origin of the polarizability that D11's ε(ω) summarizes. D12 uses the resulting dielectric functions as inputs; D44 derives them. The boundary is the length scale: D44 resolves atoms, D12 resolves wavelengths [Level A].
- **D45 (Accelerator Physics)** owns the *beam dynamics*: the design and operation of particle accelerators, storage rings, and light sources. D12 supplies the radiation physics — synchrotron, undulator, FEL, beamstrahlung — that determines the accelerator's performance and limitations; D45 owns the machine. The boundary is the source vs the system: D12 predicts what the beam *radiates*, D45 designs the machine that produces and uses the beam [Level A].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          Parts 1–11 complete; Parts 12–15 pending
CURRENT CHAPTER:       Ch. 10 (completed) and Ch. 11
COMPLETED SECTIONS:    Part 10 all advanced topics (§§10.1–10.10):
                       radiation reaction and classical electron
                       theory — Abraham–Lorentz–Dirac equation,
                       runaway and pre-acceleration pathologies,
                       worked example (τ₀ = 2r_e/3c ≈ 6.26×10⁻²⁴ s,
                       RF-cavity criterion ωτ₀ ≪ 1); self-force
                       and renormalization (classical electron
                       radius r_e ≈ 2.82 fm, mass renormalization,
                       Poincaré stresses, Landau–Lifshitz
                       reduction of order, quantum boundary);
                       covariant radiation theory — retarded Green
                       function G_ret = (1/2π)δ((x−x′)²)θ(x⁰−x′⁰),
                       covariant Liénard–Wiechert potential,
                       field tensor F^{μν}, radiation invariants
                       I₁ = E² − c²B² and I₂ = cE·B, radiation-zone
                       null-field signature; synchrotron theory —
                       exact spectrum with K_{5/3} Bessel function,
                       critical frequency ω_c = (3/2)γ³c/ρ,
                       σ/π polarization components, worked
                       example (3 GeV, ρ = 10 m → E_c ≈ 6 keV,
                       P ≈ 1.3×10⁻⁴ W/electron); undulator theory
                       — K parameter ≈ 0.934B[T]λ_u[cm],
                       harmonic wavelength law, planar vs
                       helical, worked example (3 GeV, λ_u = 3 cm,
                       K ≈ 1 → λ₁ ≈ 0.66 nm ≈ 1.9 keV); coherent
                       emission — form factors as spectral
                       engineering, shot-noise floor, coherent
                       diagnostics; classical FEL — pendulum
                       equation, Madey theorem, BPN high-gain,
                       slippage, saturation, harmonic lasing,
                       seeding, quantum boundary; advanced
                       scattering — Mie anomalous diffraction
                       (Q_ext → 2), morphology-dependent
                       resonances, worked example (a = 10 μm,
                       λ = 500 nm → x = 125.7); physical optics
                       and GTD (edge/tip diffraction, creeping
                       waves); irregular waveguides (mode
                       matching, mode conversion, complex modes);
                       photonic/EM bandgap structures (band gaps,
                       defect cavities, slow light, causal
                       bandwidth–loss bounds); dispersive and
                       anisotropic media (ε(ω), μ(ω) tensors,
                       hyperbolic media); causal bounds
                       (Kramers–Kronig, passivity, physical
                       bounds on n, bandwidth, cloaking); ultrafast
                       radiation — attosecond production boundary
                       (HHG→D15, XFEL→D45, characterization→D12),
                       few-cycle/CEP effects, GVD pulse
                       broadening worked example (5 fs at 800 nm
                       through 10 mm fused silica → ~200 fs);
                       inverse problems — NF-FF source
                       reconstruction, phase retrieval, resolution
                       limit ~λ/2, scattering inversion
                       (Born, distorted-wave, nonuniqueness,
                       ill-posedness); computational
                       electrodynamics — MoM/FDTD/FEM taxonomy,
                       Courant condition, V&V boundary to D42,
                       multiscale modeling (homogenization,
                       domain decomposition, coupled physics);
                       Part 11 all comparative analysis: D12 vs
                       D11 (matter response vs radiation
                       phenomena, quasistatic boundary, shared
                       potentials/gauges/energy-momentum);
                       D12 vs D13/D14/D15 (lumped-element
                       criterion ~λ/10, transmission-line
                       bridge, paraxial approximation, quantum
                       boundary); D12 vs D16/D21 (kinematical
                       foundations vs electromagnetic
                       applications, quantization boundary);
                       D12 vs D36/D41/D42/D44/D45 (plasma
                       kinetics, experimental methods,
                       numerical methods, atomic matter
                       response, accelerator beam dynamics)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 12 all open problems and research
                       frontiers (§§12.1–12.6: radiation-
                       reaction consistency, Schwinger-limit
                       fields, coherent-source frontiers,
                       inverse scattering, causal/loss bounds,
                       radiometric/antenna standards); Part 13
                       reference and technical archive (§§13.1–
                       13.6: glossary, equation index, symbol
                       and unit tables, constants/conversions,
                       formula tables, historical timeline and
                       scientist table); Part 14 critical
                       synthesis; Part 15 bibliography and
                       source archive
EQUATIONS DOCUMENTED:  Abraham–Lorentz–Dirac equation with
                       τ₀ = 2r_e/3c ≈ 6.26×10⁻²⁴ s; Landau–
                       Lifshitz reduction of order; classical
                       electron radius r_e ≈ 2.82 fm; covariant
                       retarded Green function G_ret(x) =
                       (1/2π)δ((x−x′)²)θ(x⁰−x′⁰); covariant
                       Liénard–Wiechert potential A^μ =
                       (μ₀q/4π)u^μ/[u_ν(x^ν−x_q^ν)]; field
                       tensor F^{μν} = ∂^μA^ν − ∂^νA^μ;
                       radiation invariants I₁ = E² − c²B²,
                       I₂ = cE·B; synchrotron spectral power
                       P(ω) = (√3 e²γω/8πε₀c)∫_{ω/ωc}^∞
                       K_{5/3}(ξ)dξ; critical frequency
                       ω_c = (3/2)γ³c/ρ; undulator parameter
                       K = eB₀λ_u/(2πm_ec) ≈ 0.934B[T]λ_u[cm];
                       undulator harmonic wavelength
                       λ_n = (λ_u/2nγ²)(1+K²/2+γ²θ²);
                       bunch form factor as Fourier transform
                       of density profile; FEL pendulum
                       equation d²θ/dz² = −k_s²sinθ; Mie size
                       parameter x = ka; extinction paradox
                       Q_ext → 2; Courant condition Δt ≤
                       Δx/(c√3); GVD pulse broadening
                       τ = τ₀√(1+(4ln2·β₂L/τ₀²)²);
                       carrier-envelope phase and cycle
                       number N = ν₀Δt; NF-FF transform via
                       plane-wave spectrum; Born-approximation
                       inverse as Fourier transform
CROSS-REFERENCES CREATED: D11 (matter response/constitutive
                       foundations), D13 (circuit/lumped
                       abstraction), D14 (ray/paraxial
                       optics), D15 (quantum optics/HHG/
                       attosecond boundary), D16 (Lorentz
                       kinematics), D21/D22 (QED radiation
                       reaction, strong-field), D24/D25
                       (quantum sensing/interpretation),
                       D26/D27 (homogenized media/materials),
                       D36 (plasma kinetic theory), D40
                       (medical applications), D41
                       (experimental methods), D42
                       (computational methods/V&V), D44
                       (atomic matter response), D45
                       (accelerator beam dynamics/FEL
                       facilities)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Lorentz–Dirac
                       runaway/pre-acceleration consistency
                       (Level C/D, handed to Part 12 §12.1);
                       Abraham–Minkowski momentum in complex/
                       dispersive media (Level C/D, carried);
                       strong-field QED at χ ≳ 1 (Level B/C,
                       Parts 12–14); quantum corrections to
                       classical FEL and synchrotron spectra
                       (Level B); metamaterial causal bounds
                       (Level B–C); hard inverse-scattering
                       uniqueness and stability (Level C/D);
                       phase-retrieval ambiguities (Level
                       C/D); facility parameters (Level B–C,
                       verify at use time)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-09.md —
                       Part 12 all open problems and research
                       frontiers (§§12.1–12.6: classical
                       radiation-reaction consistency and
                       self-force regularization; Schwinger-
                       limit strong-field radiation and vacuum
                       polarization; high-brightness FEL
                       stability and attosecond coherence,
                       plasma-based accelerator radiation;
                       inverse scattering uniqueness, stability,
                       regularization; causal and loss bounds on
                       EM media and metamaterials;
                       radiometric and antenna primary
                       standards) then Part 13 reference and
                       technical archive (§§13.1–13.6:
                       glossary of radiation and antenna
                       terms, numbered equation index,
                       symbol/unit tables, constants and
                       conversions, special-function and
                       formula tables, historical timeline
                       and scientist table)
```

*Installment 8 completes Part 10 (all advanced and specialized topics §§10.1–10.10) and completes Part 11 (all comparative analysis §§11.1–11.4). Installment 9 covers all of Part 12 (open problems and research frontiers) and all of Part 13 (reference and technical archive). Part 14 (critical synthesis) and Part 15 (bibliography and source archive) remain for installment 10, which completes the treatise.*
