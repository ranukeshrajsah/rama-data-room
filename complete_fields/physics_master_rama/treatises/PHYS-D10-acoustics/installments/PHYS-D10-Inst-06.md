---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D10
department: "I — Foundations of Physics"
domain_number: 10
domain_title: Acoustics and Wave Mechanics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); 7,000–8,000 (this installment)"
actual_word_count: "8,000 (this installment, wc -w; cumulative ~37,703 incl. Inst-01..06)"
completion_status: "IN PROGRESS — Installment 6 (Part 6 complete; Part 7 opens next)"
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
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); 7,000–8,000 (this installment)
ACTUAL WORD COUNT:      8,000 (this installment, wc -w; cumulative ~37,703 incl. Inst-01..06)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (Part 6 complete; Part 7 opens next)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, elementary calculus, basic vectors,
                        elementary differential equations (D01); Fourier methods and
                        distribution theory are applied, not re-derived (D03);
                        linear elasticity is assumed at the level of stress–strain
                        tensor definitions (D09 cross-reference)
PRIMARY SUBJECTS:       Mechanical waves, sound propagation, elastic waves,
                        room acoustics, nonlinear acoustics, musical acoustics,
                        underwater acoustics, noise control, psychoacoustics (introductory)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D08, PHYS-D09,
                        PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D15, PHYS-D16,
                        PHYS-D20, PHYS-D27, PHYS-D36, PHYS-D37, PHYS-D38,
                        PHYS-D43, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, PDE classification, Fourier
                        series/transforms, separation of variables, Green's functions,
                        complex phasor notation, special functions (Bessel/Legendre),
                        eigenvalue problems in bounded domains, WKB/eikonal methods
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78); Sabine (1922/1930); Westervelt (1963);
                        Korteweg & de Vries (1895); Zabusky & Kruskal (1965);
                        Lighthill (1952, 1978)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Beyer; Urick; Irvine;
                        Graff; Achenbach; Crighton et al.; Dowling & Ffowcs Williams;
                        Howe; Jensen et al.; Darrigol
KNOWN LIMITATIONS:      Parts 7–15 incomplete; model hierarchies in §6.11 are
                        schematic pending Part 10 advanced treatments
NEXT INSTALLMENT:       PHYS-D10-Inst-07.md (Part 7 §7.1–7.12 physical phenomena
                        and mechanisms — wave propagation, boundaries, dispersion,
                        room/underwater/elastic/nonlinear/aeroacoustic/musical/
                        ultrasound/infrasound/perceptual phenomena)
```

**Installment:** 06 · **Parts covered:** Part 6 §6.1–6.11 complete (Theoretical Frameworks & Models — eleven frameworks spanning fluid acoustics, viscothermal losses, ray acoustics, exact wave theory, elasticity, statistical and modal room acoustics, nonlinear acoustics, aeroacoustics, underwater propagation, and the model hierarchy) · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Parts 3–5 assembled the discipline's atoms: concepts, mathematical machinery, and governing equations. Part 5 produced the equations; Part 6 supplies what equations alone cannot — the answer to three questions: (i) under what assumptions does a given equation set describe nature; (ii) what physics did the derivation discard; and (iii) when does the framework fail, and what replaces it? The survey below covers eleven frameworks — the organized answer to those questions. The organizing axis is the relaxation of the three assumptions of §5.1.5 — small amplitude, lossless, quiescent uniform medium — plus the independent axes of geometry and medium type, yielding a model hierarchy (§6.11) that is the spine of Parts 7–15.

## 6.1 Linear acoustics in ideal fluids (framework A)

### 6.1.1 Statement of the framework

**Framework A — linear acoustics in an ideal fluid** is the framework whose equations Part 5 §5.1–5.8 derived. Its postulates are exactly the three assumptions flagged there: (i) the acoustic perturbation is small compared with the ambient state — formally |ρ′|/ρ₀ ≪ 1, |p′|/p₀ ≪ 1, and Mach number M_a = u₀/c₀ ≪ 1, so that products of perturbation quantities (the convective term (**v**·∇)**v**, |v|², and quadratic constitutive corrections) may be dropped; (ii) the medium is lossless — viscosity, heat conduction, molecular relaxation, and boundary absorption are neglected; (iii) the medium is quiescent, uniform, and at rest — no ambient flow, no stratification, no gradients in c₀ or ρ₀. Under these postulates the governing system is linear, time-invariant, and translation-invariant, and its master equation is the scalar wave equation (Level A; [D10-B21, D10-B22, D10-B23]):

  ∂²p′/∂t² = c₀² ∇²p′,   c₀² = K_s/ρ₀ = (∂p/∂ρ)_s.   (6.1)

The constitutive assumption deserves precision: (6.1) uses the *isentropic* stiffness because acoustic compression is adiabatic on acoustic timescales. This was Laplace's 1816 correction to Newton's isothermal formula (§2.5, primary #2–#4); the residual ~0.3% discrepancy between the ideal-gas prediction and measured c₀ in moist air is a carried flag of Inst-04/05, resolved in Part 13. Level A for the framework; the c₀ residual is Level B ([D10-B23]; CODATA via D04).

### 6.1.2 Domain of validity

Framework A is valid wherever all three assumptions hold simultaneously. Concretely: frequencies low enough that molecular absorption is negligible (below roughly 10²–10³ Hz in air for long paths; the failure is gradual, not abrupt); wavelengths long compared with the mean free path so the continuum hypothesis survives (λ ≫ ~0.1 μm in air — in practice the framework survives to MHz frequencies); propagation distances short compared with the shock-formation distance x̄ of (5.25) — i.e., p₀ ≪ ρ₀c₀²·(c₀/(βωL))·... more simply, whenever measured harmonic distortion is below tolerance; and geometries where boundary conditions are either absent, rigid, pressure-release, or locally reacting with frequency-independent impedance. In this domain the framework is not an approximation but essentially exact: linear systems obey superposition exactly, energy is conserved exactly, and the solutions of Part 4 (plane, spherical, cylindrical waves; modal expansions) are exact solutions of (6.1) (Level A; [D10-B21, D10-B22]).

### 6.1.3 What framework A cannot do — the systematic map

The framework's failures are as informative as its successes, and they generate the remaining ten frameworks of Part 6. (a) *No attenuation*: losslessness means a plane wave propagates forever at constant amplitude; real media absorb — framework B (§6.2) restores viscosity and heat conduction, molecular relaxation, and boundary losses. (b) *No steepening or shocks*: linearity forbids harmonic generation; at finite amplitude the convective term of §5.11 returns and §6.8 takes over. (c) *No refraction*: uniform c₀ means straight rays; stratified media require §6.3's variable-c₀ ray theory, and flowing media the convected wave equation of Godin ([D10-B45]; Level B). (d) *No diffraction by default*: ray and modal limits of (6.1) omit edge diffraction, supplied by §6.4. (e) *Fluids only*: solids need the vector Navier theory of §6.5. (f) *Deterministic fields only*: reverberant enclosures above the Schroeder frequency yield to statistical theory (§6.6). (g) *No moving sources or boundaries*: aeroacoustic sources (§6.9) and flow–acoustic interaction lie outside (6.1) entirely. This taxonomy — each framework exists because framework A failed in a specific, identifiable way — is the key to navigating Part 6.

**Figure 6.1 (description).** Framework-map diagram. Panel (a): horizontal axis "assumption relaxed" with columns *lossless → lossy*, *linear → nonlinear*, *uniform → stratified/flowing*, *fluid → elastic/porous*; beneath each, the framework that handles it (§6.2 Kirchhoff–Stokes + relaxation; §6.8 Burgers→KZK→second-order; §6.3 rays + convected equation [D10-B45]; §6.5 elasticity / [D10-B46] porous media). Panel (b): frequency–amplitude plane with regions: "framework A exact" (low f, low amplitude), "Kirchhoff attenuation relevant" (high f), "nonlinear regime" (above the shock-distance locus from (5.25), drawn diagonally), "ray acoustics valid" (high f), "statistical acoustics valid" (above a Schroeder-frequency line in enclosures). Caption: boundaries are approximate (Level C); overlap zones use hybrid methods (Parts 10–11).

## 6.2 Linear acoustics with viscothermal losses (framework B)

### 6.2.1 From lossless to lossy: the Kirchhoff–Stokes theory

Framework A set viscosity and heat conduction to zero. **Framework B — the Kirchhoff–Stokes theory** restores them at leading order in the small parameters ν/c₀²-scale, obtaining a *complex* wavenumber — equivalently, a frequency-dependent attenuation coefficient — while keeping the equations linear (Level A; [D10-B21, D10-B23]; Stokes' original papers are primary #6, 1845–51). The procedure is mechanical: the linearized momentum equation acquires the viscous stress divergence (4/3)μ∇²**v** + μ∇(∇·**v**) + μ_b∇(∇·**v**) — the factor 4/3 on the transverse part and the bulk-viscosity term μ_b accounting for the compressional dissipation — and the energy equation acquires heat conduction κ∇²T. Eliminating the thermal variable via the linearized entropy relation produces a modified wave equation (Level A; [D10-B21]):

  ∇²p − c₀⁻² ∂²p/∂t² = (δ/c₀³) ∂³p/∂t³ − (κ/(ρ₀c_p c₀²)) ∂/∂t(∇²p),   (6.2)

with δ = (4/3)ν + (γ−1)χ the sound diffusivity already introduced in (5.26) — the same coefficient that controls shock thickness in the nonlinear theory controls classical attenuation in the linear theory, a satisfying unity. Seeking harmonic solutions p ∝ e^{i(ωt−kx)} gives a complex wavenumber k = k_r − ik_i with attenuation (amplitude, in Np/m):

  α_cl = δ ω² / (2 c₀³).   (6.3)

In intensity terms the decay is 2α_cl Np/m, i.e. 8.686·2α_cl dB/m. The classical result has two unmistakable signatures: α ∝ f² (since ω²) and α ∝ δ (viscosity + thermal diffusivity). Both are real but, in air at audio frequencies, quantitatively insufficient — see §6.2.3.

### 6.2.2 Worked example — classical attenuation of a 1 kHz tone in air

Air at 20 °C, 1 atm: ρ₀ = 1.204 kg/m³, c₀ = 343 m/s, γ = 1.40; kinematic viscosity ν = μ/ρ₀ ≈ 1.51×10⁻⁵ m²/s; thermal diffusivity χ = κ/(ρ₀c_p) ≈ 0.0257/(1.204×1005) ≈ 2.13×10⁻⁵ m²/s (Level B; standard air-property tables via [D10-B22, B23]).

Step 1 — sound diffusivity:
  δ = (4/3)ν + (γ−1)χ = (4/3)(1.51×10⁻⁵) + 0.40(2.13×10⁻⁵)
    = 2.01×10⁻⁵ + 0.85×10⁻⁵ = 2.87×10⁻⁵ m²/s.

Step 2 — at f = 1 kHz, ω = 2π×10³ = 6283 rad/s, ω² = 3.948×10⁷ s⁻²:
  α_cl = δω²/(2c₀³) = (2.87×10⁻⁵)(3.948×10⁷)/(2 × 4.035×10⁷)
       = 1.133×10³/8.07×10⁷ = 1.40×10⁻⁵ Np/m (amplitude).

Step 3 — to dB: intensity attenuation coefficient is 2α_cl = 2.81×10⁻⁵ Np/m → in dB/m: 8.686 × 2.81×10⁻⁵ = 2.44×10⁻⁴ dB/m ≈ 0.24 dB/km.

Unit check: δ [m²/s] × ω² [1/s²] / c₀³ [m³/s³] = (m²/s³)/(m³/s³) = 1/m ✓; Np dimensionless so α in Np/m ✓.

Interpretation: the classical viscothermal mechanism removes only ~0.24 dB/km at 1 kHz — utterly negligible for a concert hall but relevant at kilometer ranges and high frequencies. The measured attenuation at 1 kHz, 20 °C, moderate humidity is roughly two to four times larger (≈0.5–1 dB/km order; Level C — the exact value depends strongly on humidity through the oxygen relaxation described next). The discrepancy is not an error: it signals that the dominant loss mechanism in air at audio frequencies is not viscosity or heat conduction at all.

### 6.2.3 Molecular relaxation — the dominant audio-frequency loss

Air is diatomic; its N₂ and O₂ molecules store energy in vibrational modes that equilibrate with translation/rotation only over finite relaxation times τ_vib ~ 10⁻⁵–10⁻⁴ s near atmospheric pressure (Level B; [D10-B21, B23]). When ωτ_vib ≲ 1 the vibrations lag the acoustic compression, absorbing energy — the Debye relaxation mechanism. The result is an absorption spectrum with a broad peak near f ~ 1/(2πτ_vib) and approximately f² scaling below it, f⁰ (plateau) near it, transitioning to the classical f² law only at high frequency. Critically, the relaxation strength — and therefore the absorption — depends on *humidity*: water vapor catalyzes O₂ vibrational relaxation, roughly doubling the O₂ contribution near 50% RH (Level B; [D10-B23]; the operational consequence is that ISO 9613-1 attenuation tables are parameterized by temperature *and* relative humidity, [D10-B47]). This is why outdoor-noise propagation codes (Part 9 §9.8) cannot use a single absorption coefficient. Framework B is therefore properly stated as *three nested approximations*: classical Kirchhoff–Stokes (6.2.1), molecular relaxation (this section), and — for boundaries — viscothermal boundary layers.

### 6.2.4 Boundary layers and duct attenuation

Near a wall, the no-slip and isothermal conditions force thin viscous and thermal boundary layers of thickness δ_v ~ √(2ν/ω), δ_T ~ √(2χ/ω) — at 1 kHz in air both are ~70–80 μm, far below any practical duct dimension but not negligible for narrow tubes or porous structures. The wall layer carries the viscous/thermal dissipation that the bulk theory misses; for a wide duct of radius a ≫ δ_v, Kirchhoff's formula gives attenuation per unit length scaling as α_duct ~ (1/(ac₀))·√(ων/2)·[1 + (γ−1)/√Pr] with Pr = ν/χ the Prandtl number (Level B; [D10-B21, B23]). For a 5 cm-radius duct at 1 kHz this contributes of order 0.1–1 dB/m — the reason long narrow ducts are acoustically lossy even though the bulk air is nearly transparent. Boundary-layer theory reappears in Part 10 §10.4 with full viscothermal duct acoustics; the framework statement here is that *framework B's losses live partly in the bulk and partly at boundaries*, and which dominates depends on geometry.

## 6.3 Geometrical (ray) acoustics

### 6.3.1 The high-frequency limit

**Framework C — geometrical acoustics** is the λ → 0 asymptotic limit of wave theory (Level B; [D10-B21, B22, B34]). The ansatz is a rapidly oscillating field p = A(**r**) e^{iωτ(**r**)} with real phase τ(**r**) — the eikonal. Substituting into (6.1) and collecting the O(ω²) terms gives the **eikonal equation**:

  |∇τ|² = 1/c₀²,   or   ∇τ = **s**/c₀   (**s** = unit ray direction).   (6.4)

The O(ω) term gives a transport equation for the amplitude: ∇·(A²∇τ) = 0 in a lossless medium — conservation of energy flux along the ray tube. In a stratified medium c₀ = c₀(**r**) the eikonal becomes |∇τ|² = n(**r**)²/c_ref² with refractive index n = c_ref/c₀(**r**); Fermat's principle then yields curved rays and Snell's law in continuous form. Ray equations (Hamiltonian form): d**r**/dσ = ∂H/∂**k**, d**k**/dσ = −∂H/∂**r** with H = ½(|**k**|²c₀² − ω²) — the acoustic analogue of geometrical optics, with c₀(**r**) playing the role of the optical index (Level A; [D10-B22, B34]).

### 6.3.2 Validity and its breakdown

Ray theory requires the wavelength to be small against every relevant length scale — obstacle size, boundary curvature, and the scale over which c₀ varies. Quantitatively, the first Fresnel zone √(λL) (L = propagation distance) should fit inside unobstructed space; equivalently f ≳ c₀·(few)/L_min for feature L_min. In a room of characteristic dimension ~8 m, λ = 0.343 m at 1 kHz gives λ/L ~ 0.04 — marginal; geometrical acoustics becomes trustworthy roughly above 1–2 kHz for such rooms, which is why hybrid methods (image sources + diffraction corrections) dominate room modeling below that (Level C; [D10-B26, B47] standards practice). The signature failures are (i) *shadow zones* — rays cannot reach geometrically forbidden regions, yet diffracted energy does (every shadow has sound in it); (ii) *caustics* — where neighboring rays cross, ray density and predicted amplitude diverge; (iii) *boundary diffraction* — edge scattering invisible to pure ray theory. These failures are cured, respectively, by the wave theory of §6.4 (which contains diffraction exactly) and by uniform asymptotic methods — the Maslov phase correction at caustics (a π/2 phase jump per caustic crossing) and Keller's geometrical theory of diffraction (Level B; [D10-B30] covers these asymptotic methods). Underwater propagation uses ray theory as its workhorse (§6.10), precisely because ocean problems are high-frequency and large-scale.

### 6.3.3 Figure 6.2 (description)

Side-view schematic of a horizontally stratified atmosphere/ocean: sound speed c₀(z) drawn as a curve with a minimum near the surface duct axis (typical of both the atmospheric boundary layer and the SOFAR channel at ~1000 m depth, §6.10). Three ray families launch from a source at left: (a) a steep ray that reaches a turning height where the local sound speed equals the ray's horizontal slowness (labeled "turning point: ray horizontal wavenumber conserved, vertical component → 0"), arcs back down, and is refracted again — forming an arc; (b) a shallow ray trapped in the duct, oscillating about the axis with successive turning points; (c) a ray launched steeply enough to escape to space, labeled "leakage". A dashed vertical line marks a receiver in the shadow zone between caustic crossings where pure ray theory predicts zero field; an annotation notes "diffracted energy fills the shadow — wave theory §6.4 required". Inset: a caustic point where two ray branches cross, with amplitude marked "→ ∞ in ray theory; finite in wave theory (Airy/Maslov)". Caption: Fermat's principle in a stratified medium; the same formalism governs atmospheric infrasound propagation (§7.11) and the SOFAR channel (§6.10).

## 6.4 Wave theory of sound — Rayleigh's framework

### 6.4.1 The exact formulation

**Framework D — the full wave theory** treats (6.1) without the λ → 0 restriction: the complete Helmholtz equation ∇²p + k²p = 0 (k = ω/c₀) with exact boundary conditions, solved by whatever mathematical machinery the geometry admits (Level A; [D10-B08] Rayleigh's *Theory of Sound*, primary #8, remains the founding systematic text; modern expositions [D10-B21, B22]). Its central tool is the **Kirchhoff–Helmholtz integral**: for a source-free region bounded by surface S, the field at interior point **r** is determined entirely by boundary values,

  p(**r**) = ∮_S [ G(**r**,**r**′) ∂p/∂n′ − p(**r**′) ∂G/∂n′ ] dS′,   (6.5)

where G is the free-space Green's function e^{ikR}/(4πR) and the normal derivative is outward. Equation (6.5) is exact and embodies Huygens' principle in its rigorous form: every boundary point acts as a secondary source weighted by its local field and gradient. Its practical use is as a boundary-integral equation method — discretize S, solve for unknown boundary data, propagate anywhere. The framework's exactness is purchased with cost: closed-form solutions exist only in separable geometries (rectangular/cylindrical/spherical cavities — the eigenfunction expansions of Part 4 §4.6), and general geometries require numerical solution whose cost grows steeply with the number of modes, i.e., with (f/f_sch)³ in a room. Wave theory is therefore the *reference standard* against which all other frameworks are validated, not the everyday tool: it is the correct answer, but usually an intractable one.

### 6.4.2 Diffraction as wave theory's unique content

What wave theory provides that rays cannot is *diffraction* — the bending of waves around obstacles and into shadows. Rayleigh's diffraction theory (late nineteenth century; the same treatise that founded room acoustics) showed that diffraction is governed by Fresnel zones: an obstacle blocks the field only insofar as it intercepts the first Fresnel ellipsoid, of radius √(λd₁d₂/(d₁+d₂)) at distances d₁, d₂ from source and observer (Level A; [D10-B08]). The practical consequence — that barriers attenuate less than ray intuition suggests, and that low frequencies diffract around everything — is quantified in Part 9 §9.2 noise-control work and Part 7 §7.2. Wave theory also supplies the *exact* modal description of bounded domains: the eigenfunctions of §6.7 are Helmholtz solutions with boundary conditions, complete and orthogonal, forming the basis of all room and waveguide analysis. In this sense framework D is the parent of frameworks C (its λ → 0 child), F and G (its eigenfunction-expansion children), and the numerical methods of Part 8 §8.3 and Part 10.

## 6.5 Elasticity theory for solids

### 6.5.1 The framework statement

**Framework E — linear isotropic elasticity** is the solid-state analogue of framework A (Level A; continuum mechanics owned by D09; acoustic consequences worked in §5.9–5.11; texts [D10-B40, B41, B42, B43]). Its postulates: (i) infinitesimal strain — displacement gradients ≪ 1, so the nonlinear strain terms of finite elasticity are dropped; (ii) linear stress–strain relation σ_ij = C_ijkl ε_kl, with C_ijkl the fourth-rank elasticity tensor having 21 independent components in the general anisotropic case and exactly 2 (λ, μ, or equivalently E, ν) in the isotropic case — the same counting argument that gives a fluid one modulus; (iii) the stress tensor is symmetric (angular momentum conservation), eliminating 6 more constants. The dynamic problem — Navier's equation ρ∂²**u**/∂t² = (λ+μ)∇(∇·**u**) + μ∇²**u** with traction boundary conditions σ·**n** = **t** — was derived and solved at wave level in §5.9; here we record its framework status. Positive-definiteness of the strain energy U = ½σ:ε restricts the moduli to μ > 0, K_s > 0, −1 < ν < 0.5 — the bounds already encountered in the Rayleigh-speed analysis (§5.9.3). Where framework A has one wave type (scalar pressure), framework E has three (P, SV, SH in 3D, plus boundary modes: Rayleigh, Love, and the Lamb modes of plates treated in Part 10 §10.2). The acoustic framework therefore *generalizes* rather than replaces: fluids are the μ → 0 limit (§5.9.2), and every result of §5.9–5.11 carries over with polarization degrees of freedom added.

### 6.5.2 Framework E's role in the treatise

Elasticity enters acoustics at three levels: as a wave medium (ultrasonic NDT, seismology — D37/D33 cross-refs; §7.6 phenomena), as a *structure* that vibrates and radiates into fluid (vibroacoustics — the structure–acoustic coupling of Junger & Feit [D10-B44], and the basis of noise control in Part 9 §9.2), and as a *boundary* that mode-converts and traps energy (interface waves, Scholte waves at fluid–solid boundaries, Level B; [D10-B41, B43]). The framework's limitation is equally clear: it assumes linear elasticity — valid for strains below ~10⁻³ and for materials without rate-dependent or hysteretic behavior; rocks, soils, and biological tissue violate these assumptions often enough that Parts 9–10 must carry poroelastic (Biot) and viscoelastic extensions ([D10-B46] review literature; Part 10 §10.5).

## 6.6 Statistical room acoustics

### 6.6.1 The framework's premises

**Framework F — statistical room acoustics** abandons the field p(**r**,t) as the primary object and replaces it with the *energy density* E(**r**,t) = ⟨p²⟩/(ρ₀c₀²) — the time-averaged acoustic energy per unit volume (Level B; [D10-B24, B26]). Its premises, stated as a coherent framework: (i) above the Schroeder frequency f_sch = 2000√(T₆₀/V) (§5.10.4) the modal overlap is large enough that the field is well described as a random superposition of modes; (ii) the field is *diffuse* — energy density uniform in space and direction, justified because reverberant energy has undergone many wall encounters; (iii) wall encounters form a Poisson process with survival probability (1−ᾱ) per encounter — the discrete bookkeeping that produced the Eyring formula (5.24); (iv) the decay is exponential, E(t) = E₀e^{−t/τ}, which follows from (iii) by the law of large numbers.

Under these premises the framework yields, essentially uniquely, the energy-balance equation dE/dt = −(c₀/4V)Σα_iS_i·E of §5.10 and hence T₆₀. Its deeper structure — and its limitations — live in three refinements: (a) *diffusion*: when absorption is weak or the room large, energy transport toward walls is itself diffusive; the energy density obeys a diffusion equation ∂E/∂t = D_E ∇²E − (c₀ΣαS/4V)E with diffusion constant D_E of order c₀Λ/3 (Λ = mean free path 4V/S_tot) — a photon-diffusion analogy whose rigorous form is statistical wave theory, deferred to Part 10 §10.11 (Level C; carried flag from Inst-05); (b) *statistics of decay*: a single measured T₆₀ is a random variable — decay times fluctuate with relative variance ~1/(number of modes excited), which is why ISO 3382 prescribes ensemble averaging ([D10-B47]); (c) *coupled spaces*: when rooms connect through openings, the decay becomes bi-exponential — fast initial slope (energy in the dead coupled room drains) followed by slow slope (energy returns) — violating the single-exponential premise and requiring multi-slope analysis (Level B; [D10-B26]).

### 6.6.2 The carried Eyring flag

The Inst-05 continuity record flagged a systematic offset between Eyring predictions and measurements in highly absorptive coupled rooms (Level C). In framework terms the issue is premise (iii): when ᾱ is not small, the per-encounter survival probability is not uniform — early reflections sample the direct field non-uniformly, and absorbers that also scatter (open windows, porous panels) redirect rather than merely remove energy. The correct modern form — reverberation as a Markov chain on the room's ray/mode graph — is research-grade; the flag is held for Part 10 §10.11 and Part 12. Level C; [D10-B26, B30].

## 6.7 Modal room acoustics

### 6.7.1 The eigenvalue framework

**Framework G — modal room acoustics** is framework D restricted to bounded domains: solve the eigenvalue problem

  ∇²ψ_n + k_n² ψ_n = 0 inside V,   with boundary conditions at S (rigid: ∂ψ/∂n = 0; impedance: ∂ψ/∂n = −ikβψ; pressure-release: ψ = 0),   (6.6)

whose eigenfunctions ψ_n form a complete orthogonal set for any reasonable enclosure (Level A; [D10-B21, B26]). The acoustic field is then the damped modal expansion p(**r**,t) = Σ_n A_n ψ_n(**r**) e^{−iω_n t}e^{−t/τ_n}, with complex eigenfrequencies ω_n − i/τ_n absorbing wall losses into modal decay times. For the rectangular room the solution is the standing-wave family f_{nml} = (c₀/2)√[(n/L_x)² + (m/L_y)² + (l/L_z)²] already given in Part 4 — the modes are products of cosines, and every mode has a definite spatial pattern of nodes and antinodes. Real rooms are never rectangular; their spectra are irregular but retain the same statistical structure, which is precisely the bridge to framework F: when modes are dense and overlapping, the modal sum can be replaced by its ensemble average.

### 6.7.2 Modal density and the crossover to statistics

The central quantitative object is the **modal density** dN/df — the number of eigenfrequencies per unit frequency interval. Weyl's asymptotic law for a three-dimensional enclosure gives (Level B; [D10-B21, B26]):

  dN/df ≈ 4πV f² / c₀³,   N(f) ≈ (4πV/3c₀³) f³.   (6.7)

The f² growth is purely geometric — it counts lattice points in a sphere of radius f/c₀ in wavenumber space; boundary shape enters only at low order. The modal *overlap* — the number of modes simultaneously excited within one decay bandwidth ~1/T₆₀ — grows as f²·T₆₀/V and crosses unity at a frequency of order the Schroeder frequency (6.7's parent formula f_sch = 2000√(T₆₀/V) Hz, §5.10.4). Below f_sch the room is a set of discrete resonances (bass boom, flutter echo, position-dependent loudness); above it, the field is effectively diffuse and framework F applies. This is the cleanest statement in acoustics of a *crossover*: two frameworks, each exact in its regime, meeting at a computable frequency.

### 6.7.3 Worked example — modal density of the §5.10.4 rehearsal room

Room V = 132 m³, c₀ = 343 m/s, T₆₀ ≈ 0.446 s (Sabine, §5.10.4).

Step 1 — modal density at f = 500 Hz:
  dN/df = 4π(132)(500)²/(343)³ = 4π × 132 × 2.5×10⁵ / 4.035×10⁷
        = (12.566 × 132 × 2.5×10⁵)/4.035×10⁷
        = 4.146×10⁸/4.035×10⁷ ≈ 10.3 modes/Hz.

Step 2 — at f = 2 kHz the f² scaling gives ×16 ≈ 165 modes/Hz.

Step 3 — compare with the decay bandwidth: modal decay rate for T₆₀ = 0.446 s is Γ = 6.91/T₆₀ ≈ 15.5 s⁻¹ → bandwidth in Hz Δf ≈ Γ/(2π) ≈ 2.5 Hz. Overlap parameter at 500 Hz: M ≈ (dN/df)·Δf ≈ 10.3 × 2.5 ≈ 26 modes within one decay bandwidth — comfortably above unity, so 500 Hz is deep in the statistical regime. At f = 100 Hz: dN/df = 10.3×(100/500)² = 0.41 modes/Hz; overlap ≈ 1.0 — marginal; this room's modal/statistical boundary sits near ~100–140 Hz, consistent with f_sch = 2000√(0.446/132) = 2000×0.0581 = 116 Hz ✓ (the two estimates agree to ~15%, the expected accuracy of both asymptotics, Level B).

Interpretation: at speech frequencies the room is a statistical system — no single mode dominates, position matters little; below ~120 Hz individual axial modes (e.g., the 8 m dimension's f_{n00} = nc₀/(2L) = n×21.4 Hz) create audible peaks and nulls. Unit check: V f²/c³ has units m³·(1/s²)/(m³/s³) = s = 1/Hz ✓ (dN/df in modes per Hz).

**Figure 6.3 (description).** Modal analysis chart for the §6.7.3 room: horizontal axis frequency 0–3 kHz (log scale); left panel shows cumulative mode count N(f) = (4πV/3c³)f³ as a smooth cubic curve reaching ~800 modes at 1 kHz and ~6,300 at 2 kHz, with individual eigenfrequencies of the rectangular room marked as ticks beneath (denser at high f); a vertical dashed line at f_sch ≈ 116 Hz separates "discrete modal regime" (shaded left) from "statistical/diffuse regime" (shaded right). Right panel shows a simulated pressure magnitude vs position along the room's long axis at three frequencies: 80 Hz (deep nulls and peaks — standing-wave pattern), 300 Hz (partially filled-in pattern), 1 kHz (nearly uniform). Caption: the crossover is a property of the room, not the source — driven by V, T₆₀, and f through Weyl's law and the Schroeder criterion.

## 6.8 Nonlinear acoustics frameworks — the hierarchy made explicit

Part 5 §5.11 derived three nonlinear equations; §6.8 organizes them as a *hierarchy* — an ordered family of models of increasing completeness (Level A for the equations; [D10-B28, B29, B30]). The organizing principle: each framework retains a different subset of the three nonlinear physics — waveform steepening (convection), diffraction/spreading (geometry), and dissipation — and drops the rest:

- **Burgers equation (5.26)**: plane wave, one space dimension, steepening balanced by thermoviscous dissipation. Exact (Cole–Hopf), the canonical model for shock formation and N-wave decay. Fails for beams (no diffraction) and for 3D spreading.
- **Westervelt equation (5.27)**: parabolic approximation for a *directed* beam — retains steepening and dissipation, adds diffractive spreading in the transverse plane implicitly through the parabolic wave operator, drops backscatter. The parametric-array workhorse.
- **KZK equation**: Westervelt plus an explicit transverse diffraction term — the complete model for bounded beams (harmonic imaging, lithotripsy, parametric arrays). Level A; [D10-B28, B30]; full treatment Part 10 §10.7.
- **Second-order (Lighthill-type) compressible-flow acoustics**: perturbation expansion of the full Navier–Stokes equations to second order in Mach number, valid for arbitrary unbounded geometry — the framework underlying both aeroacoustic sources (§6.9) and general nonlinear propagation. Level B; [D10-B30, B31].

The hierarchy's logic is one of *controlled approximation*: start from the exact second-order system, and under successively stronger assumptions (plane symmetry, directed beam, weak dissipation) reduce to Westervelt → Burgers. Each reduction is valid in a stated regime and fails predictably outside it — Burgers cannot describe a focused beam's transverse structure; second-order theory cannot be solved in closed form for complex geometry and requires numerical simulation (D42). A further framework dimension is *time-domain vs frequency-domain*: shock dynamics is naturally time-domain (the N-wave is a temporal object); parametric-array design is naturally frequency-domain (ω₁, ω₂ → ω₁−ω₂). Choosing the wrong representation obscures the physics — a framework decision, not a mathematical one. Level A/B throughout.

## 6.9 Aeroacoustic theory — Lighthill's analogy

### 6.9.1 The framework

**Framework H — aeroacoustics** begins with Lighthill's 1952 acoustic analogy (primary #13; review #14) (Level B; [D10-B31, B32]): take the exact compressible Navier–Stokes equations for a real flow and algebraically rearrange them into the form of an *inhomogeneous wave equation* for the density perturbation in a fictitious uniform medium at rest:

  ∂²ρ′/∂t² − c₀²∇²ρ′ = ∂²T_ij/∂x_i∂x_j,   T_ij = ρv_iv_j + (p − c₀²ρ)δ_ij − σ_ij,   (6.8)

where T_ij is the **Lighthill stress tensor** — the sum of Reynolds stresses ρv_iv_j, the pressure–density mismatch, and the viscous stress. The physical content: *turbulence is a quadrupole source distribution radiating into a quiescent medium*. The framework is an analogy, not an approximation — the rearrangement is exact; its power lies in separating "source" (the flow, however complicated) from "propagation" (simple, uniform-medium acoustics). Two consequences follow immediately. First, the source term is a *double divergence*: by the multipole expansion, a quadrupole radiates inefficiently at low Mach number — acoustic power scales as W ∝ ρ₀U⁸D²/c₀⁵ for a jet of velocity U and diameter D (the eighth-power law), i.e., acoustic efficiency ∝ M⁵ relative to the jet's mechanical power ρU³D² (Level B; [D10-B31, B32]; the dimensionless prefactor is empirical, Level C — typically quoted as W = Kρ₀U⁸D²/c₀⁵ with K of order 10⁻⁴–10⁻³ depending on nozzle geometry). Second, *surfaces* change the multipole order: flow past a solid boundary radiates as a dipole (lift/dipole forces on the body), which is acoustically far more efficient — this is why fan and edge noise dominate over free-jet quadrupole noise at low Mach number, and why the Ffowcs Williams–Hawkings equation (the moving-surface extension of (6.8)) is the standard tool for rotor and airframe noise (Level B; [D10-B30, B32]). Convected-wave corrections account for mean-flow refraction of the radiated field at higher Mach numbers (Level C; [D10-B45]).

### 6.9.2 Framework H's status

Aeroacoustics is the least "acoustic" framework in Part 6 — its subject matter is fluid mechanics, and its equation is exact only because it is a *rearrangement*. Its framework value is precisely that rearrangement: it converts an intractable coupled problem (turbulent flow generating sound) into two tractable problems (compute or model T_ij; propagate with Green's functions). Modern computational aeroacoustics resolves the coupled problem directly at high cost (D42/D49 cross-refs); the analogy remains the design tool because its source–propagation separation mirrors how noise-control engineers actually work. Applications — aircraft certification, wind-turbine noise — are Part 9 §9.7; advanced formulations are Part 10 §10.8.

## 6.10 Underwater acoustics frameworks

### 6.10.1 The medium and its consequences

**Framework I — underwater acoustics** is not a new equation but a new *parameter regime* plus specialized solution methods (Level B; [D10-B27, B33, B34]). The medium changes everything: seawater at ~10 °C has c₀ ≈ 1485–1490 m/s (bulk-modulus dominated — a pure "P-wave" medium, §5.9.2), ρ ≈ 1025 kg/m³, hence Z₀ ≈ 1.5×10⁶ Rayl — about 3600 times air's impedance — making the air–sea interface a nearly perfect pressure-release reflector (R ≈ −1). Absorption is far weaker than air at low frequency (Thorp's measurements, primary #19) but rises steeply with f — the usable bandwidth is wide but range-limited. The decisive feature is the **sound-speed profile** c(z): temperature, salinity, and pressure make c₀ vary by ~5% through the water column, and since rays bend toward lower sound speed, the profile — not the boundaries — controls propagation.

### 6.10.2 The three propagation methods

Underwater propagation theory offers a hierarchy of methods matched to geometry and frequency (Level B; [D10-B27, B34]):

- **Ray theory (§6.3 applied)**: geometric acoustics in the SSP — rays curve, turn where their horizontal slowness exceeds the local sound speed, and form ducts. Valid at high frequency and large scale; produces the beautiful ray fans of ocean acoustics but misses diffraction into shadow zones. The **SOFAR channel** — the deep sound channel formed where c(z) has its minimum near ~1000 m depth — traps energy by successive refraction, enabling propagation over thousands of kilometers; it is the oceanic analogue of an optical fiber, with leakage through the surface and bottom as its loss mechanism (Level B; [D10-B27, B34]).
- **Normal modes**: separation of variables in a range-independent waveguide — depth eigenfunctions (the modes) times range dependence e^{ikr}; each mode has a cutoff frequency below which it cannot propagate. Modes are the wave-theoretic completion of ray theory: they exist at all frequencies, handle diffraction exactly, and at high frequency reproduce the ray picture through their interference (Level B; [D10-B34]). In range-dependent oceans modes couple, requiring coupled-mode or adiabatic-mode theory (Part 10 §10.9).
- **Parabolic equation (PE)**: a one-way marching approximation to the Helmholtz equation — replace the range-second-derivative with i(2k/c)∂/∂r to obtain a parabolic equation marched in range, which handles range-dependent media that defeat normal modes. The workhorse of modern ocean acoustic prediction (Level B; [D10-B34, B44]).

The framework's TL structure mirrors §5.12's sonar equation: near-field spherical spreading (20log r) transitions to cylindrical spreading (10log r) in ducted propagation (SOFAR), then to exponential absorption-dominated decay αr (Thorp). The sonar equation's single-TL weakness — flagged in Inst-05 for Part 10 §10.9 — is precisely a statement about which of these three methods is needed: TL is not a number but a model choice.

## 6.11 The model hierarchy — synthesis

### 6.11.1 The axes of approximation

Part 6's eleven frameworks are not alternatives but rungs of a hierarchy, ordered by which physics they retain. Three independent axes organize them: **frequency/wavelength** (λ vs system size → wave vs ray vs statistical), **amplitude** (linear vs nonlinear), and **geometry/medium** (separable exact → numerical → statistical). Table 6.1 lays out the hierarchy; Figure 6.4 visualizes it.

**Table 6.1 — The acoustics model hierarchy (Part 6 synthesis)**

| Level | Model | Retains | Drops | Validity domain | § |
|---|---|---|---|---|---|
| 0 | 1D string | transverse waves, tension | bending, width | λ ≫ width | 6.11.2 |
| 1 | 2D membrane | surface tension waves | bending stiffness | thin, low f | 6.11.2 |
| 2 | Thin plate (Kirchhoff–Love) | bending stiffness D | thickness modes, shear | f below first thickness resonance | 6.11.2 |
| 3a | 3D fluid — linear | scalar pressure field, one speed | loss, nonlinearity | framework A | 6.1 |
| 3b | 3D elastic — linear | vector field, P/S/Rayleigh | loss, nonlinearity | framework E | 6.5 |
| 4a | Lossy linear (Kirchhoff–Stokes + relaxation + boundary layers) | classical attenuation | nonlinearity | weakly lossy media | 6.2 |
| 4b | Nonlinear hierarchy: Burgers → Westervelt → KZK → second-order | amplitude-dependent c, shocks, harmonic generation | (progressively less dropped) | ε not ≪ 1 | 6.8 |
| 5 | Geometric acoustics (ray/eikonal) | propagation paths, transport | diffraction, phase detail | λ ≪ all scales | 6.3 |
| 6 | Exact wave theory (Helmholtz + BCs) | everything linear | (none — reference standard) | always; cost ∝ modes | 6.4 |
| 7 | Modal eigenexpansion | all linear physics in bounded domains | (exact) | separable/numerically tractable | 6.7 |
| 8 | Statistical acoustics (diffuse field, energy balance) | ensemble-averaged energy | phase/coherence detail | above Schroeder frequency | 6.6 |
| — | Aeroacoustic analogy (Lighthill/FW–H) | exact rearrangement, source–propagation split | (none — but needs flow model) | low-Mach aero sources | 6.9 |
| — | Underwater methods: ray → normal modes → PE | range-dependent propagation | (progressive approximations) | ocean waveguides | 6.10 |

### 6.11.2 The structural ladder: string → membrane → plate → continuum

The simplest models anchor the hierarchy because they isolate one physical effect each. The **1D string** obeys ∂²y/∂t² = (T/μ_s)∂²y/∂x² with wave speed √(T/μ_s) (T = tension, μ_s = mass per length) — nondispersive, fixed/free-end modes f_n = (n/2L)√(T/μ_s); it is the acoustic problem with zero width. The **2D membrane** adds a second transverse dimension: ∇²y = c⁻²ÿ, modes given by Bessel-function zeros (circular drum) — still nondispersive (ω ∝ k) but with two-dimensional mode counting. The **thin plate** changes the physics qualitatively: bending stiffness adds a fourth spatial derivative, giving the Kirchhoff–Love equation D∇⁴w + ρ_sẅ = 0 with D = Eh³/(12(1−ν²)) the flexural rigidity and ρ_s the mass per area. Its dispersion relation is *dispersive*: ω = √(D/ρ_s) k² — waves of different frequency travel at different speeds, which is why struck plates sound inharmonic (bars and plates, not strings, produce the non-harmonic partials of idiophones) and why plate waves exhibit negative group-velocity regimes at high k (Level A for the equation; [D10-B40, B41]). The plate is valid only while thickness modes and shear deformation are unexcited — i.e., below the first thickness resonance, a frequency-scaling criterion expressible as kh ≪ 1 with h the thickness (Level B). Above it, Mindlin–Herrmann plate theory (three-dimensional elasticity reduced) takes over — Part 10 §10.2. This ladder — string → membrane → plate → 3D continuum — is the acoustics instance of a general pattern in mathematical physics: each dimension and each constitutive refinement changes the dispersion relation, and the dispersion relation is what an ear (or an instrument) actually hears.

### 6.11.3 Choosing a framework — the decision content

The hierarchy's practical use is *selection*: identify (a) the smallest model retaining the physics of interest; (b) the regime boundary it will hit; (c) the next rung if the boundary is approached. A concert hall at 500 Hz: too many modes for modal theory → statistical framework F; at 80 Hz: modal framework G. A parametric array: Westervelt (KZK if diffraction matters). A jet: Lighthill for scaling, CAA for detail. An ocean survey at 50 Hz over 100 km: normal modes or PE; at 10 kHz over 5 km: ray theory. The discipline's maturity is measured by how rarely one needs the exact-but-intractable level 6 — and by knowing precisely when approximation becomes error. That judgment is the content of Parts 7–15.

**Figure 6.4 (description).** Three-dimensional framework-space diagram (axes: wavelength ratio λ/L on horizontal, acoustic Mach/amplitude ε on depth, geometry complexity on vertical). Framework regions plotted as labeled boxes: framework A at low ε, all λ/L; Kirchhoff–Stokes B above A at high f; ray acoustics C at low λ/L high f; wave theory D filling the "exact" region; modal G in bounded low-λ/L boxes; statistical F at high f in enclosures; nonlinear H-tier (Burgers/Westervelt/KZK/second-order) at high ε; Lighthill aeroacoustic region at high ε with flow; underwater PE/modes/ray stack at right. Overlapping boundary zones are hatched and labeled "hybrid methods (Part 10)". Caption: the diagram is schematic (Level C) — boundaries are problem-dependent; Table 6.1 gives the precise validity criteria.

## Summary of Part 6 §§6.1–6.11

Part 6 has converted the equation catalog of Part 5 into a theory of *when each equation applies*. Framework A (linear ideal-fluid acoustics) is exact within its three assumptions and generates all others by their systematic violation: viscosity and heat conduction produce Kirchhoff–Stokes attenuation α = δω²/(2c₀³), quantitatively subordinate to molecular relaxation at audio frequencies — which is why humidity enters the absorption problem; the λ → 0 limit yields ray acoustics with its eikonal, transport, caustic, and shadow-zone pathologies; full Helmholtz theory supplies diffraction and modal completeness at the price of intractability; elasticity generalizes the scalar field to a vector field with P/S/Rayleigh polarizations; statistical room acoustics replaces the field by energy density above the Schroeder crossover while modal theory describes the discrete regime below — meeting quantitatively at f_sch = 2000√(T₆₀/V); the nonlinear hierarchy (Burgers → Westervelt → KZK → second-order) orders models by retained physics; Lighthill's analogy reorganizes aeroacoustics into source-plus-propagation with the U⁸ jet-noise scaling and dipole surface sources; underwater acoustics reframes the same equations around the sound-speed profile, yielding ray, normal-mode, and parabolic-equation methods; and §6.11's hierarchy — string → membrane → plate → continuum → lossy → nonlinear → geometrical → exact → statistical — provides the selection logic for every subsequent part. Two worked examples (Kirchhoff attenuation at 1 kHz; modal density of a 132 m³ room) and three figure descriptions anchor the content. Carried flags — c₀ residual, Eyring offset, TL caveat — route to Parts 10, 12, and 13.

*Part 6 concludes with this installment. Part 7 next: the phenomena themselves — propagation, boundaries, dispersion, room and underwater behavior, elastic waves, nonlinear effects, aeroacoustic sources, musical acoustics, ultrasound, infrasound, and perception.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          6 COMPLETE (§6.1–6.11 done in this installment)
CURRENT CHAPTER:       Ch. 6 closed; Part 7 opens next
COMPLETED SECTIONS:    Part 6 §6.1 framework A (linear ideal-fluid
                       acoustics): three assumptions, isentropic
                       constitutive, c₀ residual flag carried;
                       §6.2 framework B (Kirchhoff–Stokes): viscous
                       stress (4/3)μ + bulk viscosity, heat
                       conduction, complex k, α_cl = δω²/(2c₀³)
                       amplitude Np/m, worked example air 20°C
                       1 kHz → δ = 2.87e-5 m²/s, α_cl = 1.40e-5
                       Np/m ≈ 0.24 dB/km classical vs ~2–4×
                       measured (Level C) → molecular relaxation
                       (O2/N2 vibrational, Debye, humidity-
                       dependent via O2 catalysis, ISO 9613 RH
                       dependence) + boundary-layer losses
                       (δ_v ~ √(2ν/ω), duct attenuation ∝ 1/(ac₀)
                       √(ων/2)[1+(γ−1)/√Pr]); §6.3 framework C
                       geometrical acoustics: eikonal |∇τ|² =
                       1/c₀², transport ∇·(A²∇τ)=0, Fermat/
                       Snell in stratified c(z), caustics/
                       Maslov π/2, Keller GTD mention, validity
                       λ ≪ scales, Fresnel-zone criterion;
                       §6.4 framework D wave theory: Helmholtz
                       ∇²p+k²p=0, Kirchhoff–Helmholtz integral
                       (6.5), Rayleigh diffraction/Fresnel zones,
                       eigenfunction completeness — exact but
                       cost ∝ mode count; §6.5 framework E
                       elasticity: infinitesimal strain, C_ijkl
                       21→2 constants isotropic, energy
                       positive-definiteness bounds (μ>0,
                       K_s>0, −1<ν<0.5), traction BCs, fluid
                       limit μ→0, vibroacoustic/poroelastic
                       extensions flagged; §6.6 framework F
                       statistical room acoustics: diffuse-field
                       premises, energy balance dE/dt =
                       −(c₀ΣαS/4V)E, diffusion D_E ~ c₀Λ/3
                       (Level C, →§10.11), decay-time statistics,
                       bi-exponential coupled-space decay,
                       Eyring flag carried →§10.11/Part 12;
                       §6.7 framework G modal acoustics:
                       eigenproblem (6.6) with rigid/impedance/
                       pressure-release BCs, damped modal
                       expansion, Weyl modal density dN/df =
                       4πVf²/c₀³, overlap vs Schroeder
                       crossover, worked example 132 m³ room:
                       10.3 modes/Hz @500 Hz, 165 @2 kHz,
                       overlap ~26, f_sch ≈ 116 Hz consistent
                       with §5.10.4; §6.8 nonlinear hierarchy:
                       Burgers (plane, steepening+δ) → Westervelt
                       (directed beam parabolic) → KZK (+
                       diffraction) → second-order
                       Lighthill-type; time vs frequency domain
                       choice; §6.9 framework H aeroacoustics:
                       Lighthill tensor T_ij = ρv_iv_j +
                       (p−c₀²ρ)δ_ij − σ_ij, wave eq (6.8),
                       quadrupole → W ∝ ρ₀U⁸D²/c₀⁵ eighth-power
                       law, dipole surfaces (FW–H), Mach-number
                       efficiency ∝ M⁵, prefactor Level C;
                       §6.10 framework I underwater: c≈1485
                       m/s, Z₀≈1.5 MRayl (~3600× air), Thorp
                       absorption #19, SSP refraction, SOFAR
                       channel ~1000 m axis, ray → normal
                       modes → parabolic equation hierarchy,
                       TL structure spherical→cylindrical→
                       exponential; §6.11 model hierarchy:
                       Table 6.1 (10 rows) + string→membrane→
                       plate→continuum ladder, plate dispersion
                       ω = √(D/ρ_s)k² inharmonicity, kh ≪ 1
                       validity, framework selection logic
SECTIONS IN PROGRESS:  none — Part 6 closed
REMAINING SECTIONS:    Part 7 §7.1–7.12 (physical phenomena and
                       mechanisms: propagation/spreading/
                       diffraction/interference/standing waves;
                       reflection/transmission/impedance/
                       coincidence; dispersion/waveguides/
                       plate dispersion; room phenomena
                       reverberation/modes/critical distance/
                       flutter echo; underwater refraction/
                       SOFAR/boundary interaction/scattering;
                       elastic P/S/Rayleigh/Love/mode conversion;
                       nonlinear steepening/harmonics/shocks/
                       radiation pressure/streaming/cavitation;
                       aeroacoustic jet/edge/dipole-quadrupole;
                       musical strings/pipes/membranes/Helmholtz/
                       inharmonicity; ultrasound piezo/pulse-echo/
                       Doppler/cavitation; infrasound volcanoes/
                       meteors/CTBTO; perceptual pitch/loudness/
                       masking/critical bands); then Parts 8–15
APPROXIMATE WORD COUNT: 8,000 this installment (wc -w);
                       cumulative 37,703 of 75,000 target
SOURCES CONSULTED:     Morse & Ingard [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Beranek [D10-B24];
                       Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Hamilton & Blackstock [D10-B28]; Beyer
                       [D10-B29]; Crighton et al. [D10-B30];
                       Dowling & Ffowcs Williams [D10-B31];
                       Howe [D10-B32]; Urick [D10-B33]; Jensen et
                       al. [D10-B34]; Irvine [D10-B40]; Graff
                       [D10-B41]; Miklowitz [D10-B42]; Achenbach
                       [D10-B43]; Junger & Feit [D10-B44]; Godin
                       [D10-B45]; JASA/Acta Acustica [D10-B46];
                       ISO/IEC/ANSI [D10-B47]; Rayleigh [primary #8];
                       Laplace [#3]; Stokes [#6]; Lighthill
                       [#13, #14]; Westervelt [#15]; KdV [#16];
                       Zabusky–Kruskal [#17]; Blackstock [#18];
                       Thorp [#19]; CODATA via D04; no unlisted
                       citations used
EQUATIONS DOCUMENTED:  (6.1) ∂²p′/∂t² = c₀²∇²p′, c₀² = K_s/ρ₀;
                       (6.2) lossy wave eq with δ = (4/3)ν +
                       (γ−1)χ and thermal term; (6.3) α_cl =
                       δω²/(2c₀³) Np/m amplitude; (6.4) eikonal
                       |∇τ|² = 1/c₀²; transport ∇·(A²∇τ) = 0;
                       (6.5) Kirchhoff–Helmholtz integral;
                       (6.6) eigenproblem ∇²ψ_n + k_n²ψ_n = 0 +
                       BCs; (6.7) dN/df = 4πVf²/c₀³ (Weyl);
                       (6.8) Lighthill ∂²ρ′/∂t² − c₀²∇²ρ′ =
                       ∂²T_ij/∂x_i∂x_j, T_ij = ρv_iv_j +
                       (p−c₀²ρ)δ_ij − σ_ij; W ∝ ρ₀U⁸D²/c₀⁵;
                       plate D∇⁴w + ρ_sẅ = 0, ω = √(D/ρ_s)k²;
                       duct α ∝ (1/(ac₀))√(ων/2)[1+(γ−1)/√Pr]
IMPORTANT CONCEPTS ESTABLISHED: framework = assumptions +
                       discarded physics + failure modes;
                       systematic map of framework-A failures →
                       frameworks B–I; three relaxation axes
                       (loss, amplitude, geometry/medium);
                       Kirchhoff α ∝ f² classical vs relaxation
                       f-scaling and humidity dependence;
                       boundary-layer vs bulk losses;
                       eikonal/transport/caustic-Maslov pathologies;
                       diffraction as wave theory's unique
                       content (Fresnel zones); elasticity as
                       vector generalization (21→2 constants,
                       energy bounds); statistical vs modal
                       crossover at Schroeder frequency;
                       diffusion constant D_E ~ c₀Λ/3 (Level C);
                       nonlinear hierarchy Burgers→Westervelt→
                       KZK→second-order; Lighthill source–
                       propagation separation, quadrupole U⁸ law,
                       dipole surfaces; underwater ray/modes/PE
                       hierarchy and SOFAR ducting; string→
                       membrane→plate→continuum structural ladder
                       with dispersion-relation changes;
                       framework selection logic (smallest model
                       retaining the physics)
CROSS-REFERENCES CREATED: D09 (elasticity tensor, Mindlin–Herrmann
                       plates); D08 (compressible flow,
                       second-order acoustics); D27/D37/D33
                       (seismic/elastic wave applications);
                       D36 (plasma wave analogues); D38/D40
                       (hearing, medical ultrasound); D42
                       (CAA/FDTD numerics); D49 (integrable
                       systems, CAA); D04 (CODATA air properties);
                       D03 (eigenfunction theory, WKB)
UNRESOLVED RESEARCH QUESTIONS: carried flags — (i) ideal-gas
                       c₀ ~343.5 vs measured 343.2 m/s residual
                       ~0.3% → Part 13 constants table; (ii)
                       Eyring-vs-measurement offset in coupled
                       rooms → Part 10 §10.11 + Part 12; (iii)
                       sonar TL single-number fails in ducted/
                       shadowed geometries → Part 10 §10.9.
                       New flags: (iv) diffusion constant D_E
                       for acoustic energy is order-of-magnitude
                       only (Level C) — rigorous form in §10.11;
                       (v) Lighthill U⁸ prefactor K empirical
                       (Level C) — Part 10 §10.8; (vi) plate
                       validity boundary kh ~ 1 needs Mindlin
                       correction quantification — Part 10 §10.2
KNOWN ERRORS REQUIRING REVIEW: none new this installment;
                       Inst-04/05 c₀ self-correction stands;
                       Part 6 uses framework letters A–I
                       (distinct from part numbering); equation
                       numbers restart at 6.1 per-part scheme
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-07.md
                       (~7,000–8,000 words): Part 7 §7.1–7.12
                       physical phenomena and mechanisms —
                       §7.1 propagation (spreading laws,
                       diffraction, interference, standing
                       waves); §7.2 boundaries (reflection/
                       transmission, impedance mismatch,
                       coincidence effect); §7.3 dispersion
                       (waveguide/plate/interface dispersion);
                       §7.4 room phenomena (reverberation,
                       absorption, modes in situ, critical
                       distance, flutter echo); §7.5 underwater
                       (refraction, SOFAR, surface/bottom
                       interaction, bubble/organism scattering);
                       §7.6 elastic waves (P/S/Rayleigh/Love,
                       mode conversion, guided waves);
                       §7.7 nonlinear phenomena (steepening,
                       harmonics, shocks, radiation pressure,
                       streaming, cavitation intro); §7.7.8
                       aeroacoustic phenomena (jet noise,
                       edge scattering, dipole/quadrupole);
                       §7.9 musical (strings, pipes, membranes,
                       Helmholtz resonance, inharmonicity);
                       §7.10 ultrasound (piezo generation,
                       pulse-echo, Doppler, cavitation);
                       §7.11 infrasound (volcanoes, meteors,
                       CTBTO); §7.12 perceptual intro (pitch,
                       loudness, masking, critical bands,
                       equal-loudness). Include ≥1 worked
                       example (e.g., critical distance of a
                       room, coincidence frequency of a panel,
                       or Doppler shift) + ≥1 figure description.
                       If Part 7 overflows ~8k words, split:
                       Inst-07 = §7.1–7.6, Inst-08 = §7.7–7.12,
                       then Parts 8–15 accordingly (~Inst-09..11).
                       Carry forward: c₀ residual; Eyring offset;
                       TL caveat; new flags (iv)–(vi) above.
                       Update TOC_AND_ALLOCATION installment
                       table or add dated correction note — it is
                       stale vs the continuity record (Inst-05/06
                       actual: Part 5 split across Inst-04+05,
                       Part 6 = Inst-06; revised plan: Inst-07+ =
                       Part 7 split, then Parts 8, 9, 10, 11–15).
```
