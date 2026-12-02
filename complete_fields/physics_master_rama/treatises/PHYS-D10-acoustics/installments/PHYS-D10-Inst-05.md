---
title: "PHYSICS DOMAIN 10 — ACOUSTICS AND WAVE MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D10-acoustics/installments/PHYS-D10-Inst-05.md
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
actual_word_count: "7,408 (this installment, wc -w; cumulative ~29,703 incl. Inst-01..05)"
completion_status: "IN PROGRESS — Installment 5 (of 8 planned; see continuity record)"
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
ACTUAL WORD COUNT:      7,408 (this installment, wc -w; cumulative ~29,703 incl. Inst-01..05)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 8 planned; see continuity record)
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
                        complex phasor notation, special functions (Bessel/Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Mersenne (1636); Newton (1687); Laplace (1816);
                        Biot (1809/1816); Stokes (1845–51); Helmholtz (1863);
                        Rayleigh (1877–78); Sabine (1922/1930); Westervelt (1963);
                        Korteweg & de Vries (1895); Zabusky & Kruskal (1965)
SECONDARY SOURCES:      Morse & Ingard; Pierce; Kinsler et al.; Skudrzyk; Kuttruff;
                        Medwin & Clay; Hamilton & Blackstock; Beyer; Urick; Irvine;
                        Graff; Achenbach; Darrigol
KNOWN LIMITATIONS:      Installments 6–8 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D10-Inst-06.md (Part 6 §6.1–6.11 theoretical
                        frameworks; Part 7 phenomena opening per revised allocation)
```

**Installment:** 05 · **Parts covered:** Part 5 §5.9–5.13 (Fundamental Laws & Equations, second half: Navier elastic waves → Sabine reverberation → Burgers/Westervelt/KdV nonlinear acoustics → sonar equation → equation catalog) · **Evidence classification:** Levels A–E marked per §7 of the Master Directive.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (continued)

Installment 04 established the fluid chain: continuity + linearized Euler + isentropic constitutive → the scalar wave equation ∂²p/∂t² = c₀²∇²p, with dispersion relation ω = c₀k, impedance Z₀ = ρ₀c₀, intensity I = p_rms²/Z₀, boundary reflection coefficients, and decibel arithmetic (§5.1–5.8, equations 5.1–5.14). This installment completes Part 5. It does four things: (i) lifts the restriction to fluids — waves in solids obey Navier's vector equations, not the scalar wave equation, and support two body-wave polarizations plus a surface wave (§5.9); (ii) enters the *statistical* regime, where the wave equation is abandoned in favor of an energy-balance argument yielding the Sabine reverberation formula (§5.10); (iii) relaxes the small-amplitude assumption, producing the Burgers, Westervelt, and KdV equations and the shock-formation distance (§5.11); and (iv) assembles the *engineering* sonar equation — the single most-used formula in applied acoustics (§5.12). The installment closes with the §5.13 equation catalog, the Part 5 deliverable per the Master Directive's Part-5 protocol.

## 5.9 Elastic waves in solids: Navier's equations

### 5.9.1 From the fluid wave equation to the vector wave equation

The derivation chain of §5.1 assumed an inviscid fluid: a single pressure field p′, a single longitudinal displacement, one wave speed. Solids violate all three simplifications: they sustain *shear* stress (fluids cannot), their constitutive law is a rank-2 tensor relation, and the displacement field **u** is a vector whose gradient decomposes into a dilatational (compressional) part and a rotational (shearing) part that propagate at *different* speeds. The correct governing equation is therefore not scalar but the **Navier equation of linear elasticity** (Level A; [D10-B40, D10-B42, D10-B43]; the elasticity formalism itself is owned by D09 — here we need only its wave consequences):

  ρ ∂²**u**/∂t² = (λ + μ) ∇(∇·**u**) + μ∇²**u**,   or equivalently
  ρ ∂²u_i/∂t² = (λ + μ) ∂_j u_{j,i} + μ ∂_j u_{i,j},   i = x,y,z.   (5.15)

Here **u** is the displacement vector (m); ρ the mass density (kg/m³); λ and μ the Lamé parameters (Pa). Equation (5.15) is the direct analogue of §5.1's momentum equation with the pressure-gradient force −∇p′ replaced by the divergence of the elastic stress tensor σ_ij = λδ_ij(∇·**u**) + 2μu_{ij}, where u_{ij} = ½(∂_i u_j + ∂_j u_i) is the infinitesimal strain tensor and σ_{ij,j} ≡ ∂σ_ij/∂x_j. The constitutive link σ = C : ε that produced (5.4) for a fluid is now a full fourth-rank elasticity tensor contracted to two parameters (λ, μ) for isotropic media — the statement that isotropic elasticity needs exactly two independent moduli is the continuum analogue of "a fluid needs one" (bulk modulus K_s). Level A ([D10-B40, D10-B42, D10-B43]; D09 for the tensor formalism).

### 5.9.2 Helmholtz decomposition and the two body-wave speeds

The vector identity ∇²**u** = ∇(∇·**u**) − ∇×(∇×**u**) lets us rewrite (5.15) in terms of the Helmholtz decomposition **u** = **u**_L + **u**_T with ∇·**u**_T = 0 and ∇×**u**_L = 0 — longitudinal (irrotational) and transverse (solenoidal) parts that, as the equation shows, decouple:

  ∇²**u**_L = (1/c_L²) ∂²**u**_L/∂t²,   c_L = √((λ + 2μ)/ρ) = √((K_s + 4μ/3)/ρ),   (5.16)
  ∇²**u**_T = (1/c_T²) ∂²**u**_T/∂t²,   c_T = √(μ/ρ).                                  (5.17)

Each component obeys *the same scalar wave equation* as fluid acoustics — Part 4's solutions (plane, spherical, cylindrical) apply componentwise — but there are now two speeds and two polarizations. The **longitudinal (P) wave** has **u**_L ∥ **k** (particle motion along propagation, like sound in a fluid); the **transverse (S or shear) wave** has **u**_T ⊥ **k** (particle motion perpendicular, like a plucked string extended into a volume). The labels: "P" = primary/compressional (arrives first), "S" = secondary/shear; in seismology also "pressure" and "shear." Eliminating λ, μ in favor of the measurable engineering constants — Young's modulus E and Poisson's ratio ν, via λ = Eν/((1+ν)(1−2ν)) and μ = E/(2(1+ν)) — gives the standard pair

  c_T = √(E/(2ρ(1+ν))),   c_L = √(E(1−ν)/(ρ(1+ν)(1−2ν))),   (5.18)

and the ratio depends on ν alone:

  c_L/c_T = √(2(1−ν)/(1−2ν)).   (5.19)

The ratio is a diagnostic: ν = 0.25 gives c_L/c_T = √3 ≈ 1.73 (the case λ = μ); ν → 0.5 gives c_L/c_T → ∞ (nearly incompressible solid, K_s → ∞ while c_T stays finite); ν → −1 (auxetic limit) gives c_L/c_T → √(4/3) ≈ 1.155 — the tightest possible ratio in isotropic elasticity, a constraint used in materials characterization ([D10-B40, D10-B43]; Level A).

**Fluid limit check.** As μ → 0 (no shear strength), c_T → 0 — shear waves cannot propagate, which is exactly why fluids support only sound — and c_L → √(λ/ρ) = √(K_s/ρ), since for a fluid λ = K_s − 2μ/3 → K_s. The fluid sound speed of §5.3 is recovered as the μ → 0 limit of (5.16). Water is the instructive intermediate case: μ_water ≈ 0 on acoustic timescales but K_s ≈ 2.2 GPa, so c_water ≈ √(K_s/ρ) ≈ 1480 m/s is a pure bulk-modulus "P-wave" speed with no S-wave analogue. Solids differ from fluids precisely because μ ≠ 0. Level A ([D10-B40, D10-B27]).

### 5.9.3 The Rayleigh surface wave

A traction-free surface (σ·**n** = 0 at z = 0) supports a third wave type: the **Rayleigh wave**, a wave guided along the surface with amplitude decaying exponentially with depth. Its displacement is retrograde elliptical — particles move in ellipses in the vertical plane, counter-rotating relative to the propagation direction at the surface. The speed c_R does not follow from a simple modulus combination; it is the subsonic root of the Rayleigh function (implicit equation, Level A; [D10-B40, D10-B42, D10-B43]):

  (1 − 2c_T²/c_R²)² = 4 √(1 − c_T²/c_L²) √(1 − c_T²/c_R²),   with c_L > c_T > c_R.   (5.20)

Because c_L > c_T > c_R, the wave is evanescent in both polarizations below the surface — all energy is trapped in a layer roughly one wavelength thick. The universal ordering c_R < c_T < c_L holds for all stable isotropic solids (0 ≤ ν ≤ 0.5); c_R ≈ 0.87–0.95 c_T depending on ν — ν = 0.25 gives c_R ≈ 0.919 c_T. A standard engineering interpolation c_R ≈ c_T(0.862 + 1.14ν)/(1 + ν) reproduces the exact root to better than ~0.5% over the physical ν range (Level C approximation; the exact value requires numerical solution of (5.20)). Rayleigh waves are the dominant seismic surface phase and the basis of ultrasonic surface-wave NDT; their ellipticity and retrograde particle motion distinguish them experimentally from bulk arrivals. **Love waves** — the other guided surface mode — require a layered structure (low-velocity layer over half-space), are transverse-horizontal, and are treated with the elastic waveguide theory in Part 10 §10.2 ([D10-B41, D10-B42]).

### 5.9.4 Worked example — body-wave and Rayleigh speeds in steel

Take structural steel: ρ = 7850 kg/m³, E = 210 GPa, ν = 0.29 (Level B; standard handbook values, [D10-B40]).

Step 1 — shear modulus: μ = E/(2(1+ν)) = 210 GPa/(2 × 1.29) = 81.4 GPa.

Step 2 — transverse speed: c_T = √(μ/ρ) = √(81.4×10⁹/7850) = √(1.037×10⁷) = 3220 m/s. Units: √(Pa/(kg/m³)) = √((kg/(m·s²))·(m³/kg)) = √(m²/s²) = m/s ✓.

Step 3 — longitudinal speed: λ = Eν/((1+ν)(1−2ν)) = 210×0.29/(1.29×0.42) = 60.9/0.5418 = 112.4 GPa → λ + 2μ = 112.4 + 162.8 = 275.2 GPa; c_L = √(275.2×10⁹/7850) = √(3.507×10⁷) = 5922 m/s.

Cross-check via (5.19): predicted c_L/c_T = √(2(1−0.29)/(1−0.58)) = √(1.42/0.42) = √3.381 = 1.839 → c_L = 1.839 × 3220 = 5922 m/s ✓ consistent.

Step 4 — Rayleigh speed via the interpolation: c_R ≈ 3220 × (0.862 + 1.14×0.29)/1.29 = 3220 × (0.862 + 0.3306)/1.29 = 3220 × 0.9245 = 2977 m/s. Ordering check: c_R < c_T < c_L ✓. (Exact root of (5.20) for ν = 0.29 is c_R ≈ 0.9256 c_T ≈ 2981 m/s; the interpolation's 0.15% low bias is within its stated accuracy — Level C.) Order-of-magnitude timing: a P wave crosses 1 m of steel in 0.169 ms, an S wave in 0.311 ms, a Rayleigh wave in 0.336 ms.

Physical interpretation: a buried disturbance in steel separates into a fast compressional front (~5.9 km/s), a slower shear front (~3.2 km/s), and a surface-trapped Rayleigh wave (~3.0 km/s) that can travel kilometers along a plate edge with only cylindrical spreading — the reason tap-testing and guided-wave NDT exploit Rayleigh/Lamb modes rather than bulk waves (Level A for the physics; applications Part 9).

### 5.9.5 Elastic waves as a generalization — and what it costs

The Navier system retains vector character: P and S waves at a boundary *mode-convert* — an incident P wave reflects partly as P and partly as S (and vice versa), governed by the Zoeppritz equations of seismology (D37 cross-ref). Polarization gives elastic waves an extra degree of freedom absent in fluids: two independent shear polarizations, enabling shear-wave splitting in anisotropic media (a probe of Earth's mantle, D37) and polarization-sensitive ultrasound in solids. The price of generality is that no single scalar potential suffices — the decomposition **u** = ∇φ + ∇×**A**, with φ the P-wave potential and **A** the S-wave potential, replaces the velocity potential of §4.1 (Level A; [D10-B40, D10-B42]). Where fluid acoustics of §5.1–5.8 is a single-scalar theory, elastic wave theory is a two-potential vector theory — the same conservation-law skeleton, a richer constitutive link.

**Figure 5.1 (description).** Cross-sectional schematic of a steel half-space (z > 0) with traction-free surface at z = 0. Three wavefronts emanate from a buried point source: (a) P-wavefront — concentric quarter-circles labeled "c_L ≈ 5920 m/s, longitudinal"; (b) S-wavefront — concentric quarter-circles of smaller radius labeled "c_T ≈ 3220 m/s, transverse" (drawn at the instant the P front has traveled ~1.8× farther, showing speed ordering); (c) Rayleigh wave — a horizontally guided wave packet hugging the surface with an exponential-decay envelope into the bulk, annotated "c_R ≈ 2980 m/s, retrograde elliptical particle motion, amplitude ∝ e^{−κz}, κ⁻¹ ~ one wavelength". A small inset shows the elliptical particle trajectory at the surface (counter-clockwise, retrograde relative to propagation direction). Caption notes the universal ordering c_R < c_T < c_L and that all three solutions descend from Navier's equation (5.15).

## 5.10 The Sabine reverberation formula

### 5.10.1 From wave equation to energy balance

Room acoustics presents a regime where tracking individual reflections fails: above the Schroeder frequency a room supports ~10⁶ overlapping modes and thousands of reflections per second. The correct object is not the field p(**r**,t) but the *energy density* E(**r**,t), whose balance is a decay law. The **Sabine formula** — the most cited equation in architectural acoustics — estimates the time for reverberant energy to decay by 60 dB (a factor of 10⁶) ([D10 primary #11, #12]; Level A as a widely validated engineering law; [D10-B26]):

  T₆₀ = 0.161 V / (Σ_i α_i S_i),   (5.21)

where V is room volume (m³), S_i the area of surface i (m²), and α_i its *Sabine absorption coefficient* — the fraction of incident diffuse-field energy absorbed per encounter (α = 1 − R for the energy reflection coefficient in diffuse incidence; α_Sabine may slightly exceed 1 for special resonant absorbers, a known empirical quirk, Level B). The denominator Σα_iS_i has units of m² and is measured in "sabins" (metric sabin = m² of perfect absorber). The constant 0.161 s/m derives from 55.26/c₀ with c₀ = 343 m/s (§5.10.2); in imperial units (ft) the constant is 0.049 — the origin of the famous "0.049 V/A" formula ([D10-B24, B26]).

### 5.10.2 Derivation sketch

Consider a diffuse field — energy density E uniform in direction (justified above the Schroeder frequency, §5.10.4). Two standard diffuse-field results do the work (Level A; [D10-B21, B26]):

- **Mean free path**: the average distance a ray travels between wall encounters is Λ = 4V/S_tot, where S_tot = ΣS_i. (The factor 4 is the isotropic-average result: Λ = 4V/S for a convex enclosure.)
- **Wall flux**: the energy striking unit wall area per unit time is (c₀/4)·E — one quarter of the energy density times the sound speed, the standard result for isotropic radiation.

The mean time between wall encounters is therefore τ_b = Λ/c₀ = 4V/(c₀S_tot). In a small time dt the energy striking walls is (c₀E/4)·S_tot·dt/V·(fraction absorbed). Absorbing fraction α_i at surface i, the fractional energy loss rate is

  dE/dt = −(c₀ E / 4V) Σ_i α_i S_i.   (5.22)

Equation (5.22) is exponential decay: E(t) = E₀ exp(−t/τ_r) with decay constant τ_r = 4V/(c₀Σα_iS_i). The 60 dB time is when E drops by 10⁶, i.e., t = τ_r ln(10⁶) = 13.8155 τ_r:

  T₆₀ = 13.8155 · 4V/(c₀ Σα_iS_i) = (55.26/c₀)·V/Σα_iS_i = 0.161 V/Σα_iS_i at c₀ = 343 m/s.   (5.23)

The constant is thus 55.26/c₀ = 55.26/343 = 0.161 s/m — it rescales as 1/c₀ with temperature and medium. Level A derivation ([D10-B21, B26]); the formula's empirical status rests on Sabine's own measurements in Harvard lecture halls and a subsequent century of validation (Level A; [D10 primary #11, #12]).

### 5.10.3 Eyring refinement and the assumptions

Sabine's model treats each wall encounter as an independent *infinitesimal* absorption trial — valid only when the mean absorption coefficient ᾱ ≡ Σα_iS_i/S_tot is small. For finite ᾱ the correct bookkeeping is discrete: each encounter multiplies the surviving energy by (1 − ᾱ), where encounters occur at rate 1/τ_b = c₀S_tot/(4V). The energy after time t is E(t) = E₀(1 − ᾱ)^{t/τ_b}, and solving E/E₀ = 10⁻⁶ gives the **Eyring formula** ([D10-B26]; Level B):

  T_Eyring = τ_b · ln(10⁶)/(−ln(1 − ᾱ)) = 0.161 V / [S_tot · (−ln(1 − ᾱ))]   (5.24)

at c₀ = 343 m/s (for other c₀ the numerator constant becomes 55.26/c₀). Check the limit: as ᾱ → 0, −ln(1 − ᾱ) → ᾱ, so T_Eyring → 0.161V/(S_tot·ᾱ) = 0.161V/(Σα_iS_i) — Sabine is recovered exactly. For finite ᾱ, −ln(1−ᾱ) > ᾱ, so T_Eyring < T_Sabine: the linear model *overestimates* decay time in dead rooms because it treats absorption as a continuous drain rather than discrete multiplicative survival. Whether measured T₆₀ lies closer to Sabine or Eyring depends on ᾱ and frequency — in practice measured values typically fall between the two estimates, which is why room design iterates with measurement (ISO 3382, [D10-B47]) rather than trusting either formula alone (Level B; [D10-B24, B26]).

The assumptions, stated once: (i) diffuse field — valid above the **Schroeder frequency** f_sch = 2000√(T₆₀/V) Hz, below which modal structure dominates and statistical formulas fail (for V = 200 m³, T₆₀ = 1 s: f_sch ≈ 141 Hz); (ii) ᾱ small for Sabine (use Eyring otherwise); (iii) spatially uniform absorption — no focusing reflectors; (iv) air at ~20 °C. Limitations: the field is never perfectly diffuse near boundaries; coupled spaces (e.g., a reverberant stage opening into a dead hall) produce double-slope decays that violate the single-exponential model; and α_i is frequency-dependent, so T₆₀ is reported per octave band, never as a single number (Level B; [D10-B26, B47]).

### 5.10.4 Worked example — T₆₀ of a rehearsal room

Room: V = 8.0 m × 5.5 m × 3.0 m = 132 m³. Surfaces (octave-band-averaged α at mid frequencies): floor 44.0 m² wood, α = 0.15; ceiling 44.0 m² acoustic tile, α = 0.75; walls 2×(8.0×3.0 + 5.5×3.0) = 81.0 m² plasterboard, α = 0.10. (α values are representative Sabine coefficients, Level B; [D10-B26].)

Σα_iS_i = 44.0(0.15) + 44.0(0.75) + 81.0(0.10) = 6.60 + 33.0 + 8.10 = 47.7 m² sabins. S_tot = 44 + 44 + 81 = 169 m²; ᾱ = 47.7/169 = 0.282.

Sabine: T₆₀ = 0.161 × 132/47.7 = 21.25/47.7 = 0.446 s.
Eyring: −ln(1 − 0.282) = −ln(0.718) = 0.331 → T = 21.25/(169 × 0.331) = 21.25/55.9 = 0.380 s.

The ~15% gap shows the correction matters even at moderate ᾱ. Design context: rehearsal rooms target T₆₀ ≈ 0.4–0.6 s at mid frequencies, so 0.45 s (Sabine) is in range. For a drier target of 0.40 s by Sabine, required ΣαS = 0.161×132/0.40 = 53.1 m² — an additional 5.4 m² sabins, e.g., a 6 m² panel of α = 0.9 hung on a wall. (Unit check throughout: 0.161 s/m × m³ / m² = s ✓; α dimensionless ✓.) But note the Eyring cross-check: with ΣαS = 53.1, ᾱ = 53.1/169 = 0.314, −ln(0.686) = 0.377, T_Eyring = 21.25/(169×0.377) = 0.333 s — the two formulas now disagree by 20%, which is precisely why certified room design ends with a measured impulse-response T₆₀ (ISO 3382) rather than a formula alone. Level A for the formulas, Level B for the α values and the design targets.

This example also fixes the constants' provenance: 0.161 s/m = 55.26/c₀; the formula is temperature-dependent through c₀. And α_i values are *Sabine coefficients measured in diffuse incidence* — distinct from the plane-wave absorption coefficient of §5.7; the two differ for porous absorbers because diffuse incidence averages over angle (Level B; [D10-B26]).

**Figure 5.2 (description).** Energy-decay curve for the §5.10.4 room: vertical axis 10log₁₀(E/E₀) in dB (0 at top, −60 at bottom), horizontal axis time in seconds. A straight line of slope −60/T₆₀ descends from 0 dB; two candidate lines are drawn — the Sabine prediction reaching −60 dB at t = 0.446 s and the Eyring prediction at t = 0.380 s — with a band labeled "typical measured scatter" between them. An inset shows the diffuse-field picture: a room cross-section with a ray undergoing ~8 wall reflections, each annotated with survival factor (1−ᾱ) and mean free path Λ = 4V/S_tot ≈ 3.1 m. Caption notes that real decay curves are not perfectly straight: early time shows faster initial drop (direct field), late time may show coupled-space second slopes, and the −5 dB to −35 dB regression range is the ISO 3382 convention.

## 5.11 Nonlinear acoustics: Burgers, Westervelt, KdV

### 5.11.1 Why the linear theory fails at finite amplitude

The three assumptions of §5.1.5 fail first and most importantly at assumption (i), small amplitude. The dropped convective term (**v**·∇)**v** is quadratic in the acoustic variable; when the acoustic Mach number M_a = u₀/c₀ (u₀ = particle velocity amplitude) is not negligible, the local propagation speed becomes amplitude-dependent — the crest of a wave (where particle velocity points along propagation) travels slightly faster than the trough, so the waveform *steepens* with distance. This is the acoustic analogue of a traffic jam: fast vehicles (crest) catch slow ones (trough). The steepening continues until the pressure gradient diverges, at which point a **shock** forms — a near-discontinuity in pressure stabilized by dissipation. The characteristic distance is the **shock formation distance** (Level A; [D10-B28, B29]; [D10-B18] for the experimental confirmation):

  x̄ = 1/(β ε k) = ρ₀ c₀³ / (β ω p₀),   (5.25)

where ε = p₀/(ρ₀c₀²) is the condensation amplitude (the dimensionless pressure amplitude of §5.4), k = ω/c₀ the wavenumber, and β the **nonlinearity coefficient** of the medium: β ≡ 1 + B/(2A), with B/A the parameter of nonlinearity from the equation-of-state expansion p = p₀ + A(s−s₀) + (B/2)(s−s₀)² + ⋯. For an ideal gas B/A = γ − 1, giving β = (γ+1)/2 = 1.2 for air (γ = 1.4) — the number that appears in every shock-distance estimate ([D10-B28, B29]). The two equivalent forms: in pressure variables x̄ = ρ₀c₀³/(βωp₀); in particle-velocity variables x̄ = c₀²/(βωu₀) since p₀ = ρ₀c₀u₀ for a plane wave. Level A for the formula; Level B for β ≈ 1.2 in air (B/A = 0.4 is well measured; [D10-B28]).

### 5.11.2 The Burgers equation — one-dimensional steepening with dissipation

Retaining the convective term but restricting to plane waves and adding thermoviscous dissipation yields the **Burgers equation** (Level A; [D10-B28, B29, B30]):

  ∂p/∂x = (βp/(ρ₀c₀³)) ∂p/∂τ + (δ/(2c₀³)) ∂²p/∂τ²,   τ = t − x/c₀ retarded time,   (5.26)

where δ = (4/3)ν + (γ−1)χ is the **sound diffusivity** (m²/s): ν = μ/ρ₀ the kinematic viscosity, χ = κ/(ρ₀c_p) the thermal diffusivity, γ = c_p/c_v — the coefficient controlling both shock thickness and the classical thermoviscous attenuation of Part 10 §10.4 (Level B; [D10-B30]). Equation (5.26) is *integrable* — the Cole–Hopf transformation linearizes it — and its solutions describe the full steepening-to-shock lifecycle: an initially sinusoidal wave evolves into an N-wave (a sharp compressive front followed by a gradual rarefaction ramp), the waveform seen in every shock-tube experiment ([D10-B18]). Burgers is the minimal nonlinear model: two terms — steepening (first τ-derivative, quadratic in p) and smoothing (second τ-derivative, linear) — balancing exactly at the shock-thickness scale where the two effects are comparable. Its exact solution for an initial pulse gives the sawtooth N-wave profile whose peak pressure decays as x^{−1/2} after shock formation (Level A; [D10-B28]).

### 5.11.3 The Westervelt equation — directed beams and parametric arrays

For a *directive* beam (finite aperture, many wavelengths across), diffractive spreading competes with nonlinear steepening and the parabolic (KZK-type) approximation yields the **Westervelt equation** (Level A; [D10 primary #15]; [D10-B28, B30]):

  ∂²p/∂z² − (1/c₀²)∂²p/∂t² = −(β/(ρ₀c₀⁴)) ∂²(p²)/∂t² − (δ/c₀³) ∂³p/∂t³,   (5.27)

where z is the beam axis. The left side is the linear wave operator in parabolic approximation; the first right-hand term is the nonlinear source — proportional to ∂²(p²)/∂t² — and the second is the dissipative term. Westervelt's 1963 insight was that two *high-frequency* primary beams at f₁, f₂ can be arranged so their nonlinear interaction generates a *low-frequency* difference-frequency wave at f₁ − f₂ whose beamwidth is set by the primary frequencies, not by the difference frequency — the **parametric array**. The generated pressure grows with the product p₁p₂ of the primaries and the interaction length: p_diff ∝ β p₁p₂ L k_diff/(2ρ₀c₀²) times geometric factors — a second-order effect in the primaries that nonetheless produces usable levels at tens of meters (Level B; [D10 primary #15]). The same second-harmonic generation (p² source at 2f₀) underlies tissue-harmonic imaging in medical ultrasound ([D10-B28]; medical context D40). Westervelt's equation is the workhorse of bounded-beam nonlinear acoustics; its extension to bounded beams including diffraction is the Khokhlov–Zabolotskaya–Kuznetsov (KZK) equation, treated in Part 10 §10.7 ([D10-B30]).

### 5.11.4 The KdV equation — solitons and the balance of steepening and dispersion

A different nonlinear balance — steepening against *dispersion* rather than dissipation — produces solitons. For long shallow-water waves (or any weakly dispersive, weakly nonlinear system), the **Korteweg–de Vries equation** (Level A; [D10 primary #16]):

  ∂η/∂t + c₀ ∂η/∂x + (3c₀/(2h)) η ∂η/∂x + (c₀ h²/6) ∂³η/∂x³ = 0,   (5.28)

where η(x,t) is the surface displacement (m), h the undisturbed depth (m), c₀ = √(gh) the shallow-water speed. The second term is linear propagation, the third the nonlinear steepening (same structure as Burgers' first term), and the fourth *dispersive* spreading — short components travel faster than long ones, so the wave spreads rather than shocks. Solitons exist because the two effects balance exactly: a sech²-shaped pulse whose amplitude and width are locked together propagates without change of form. Zabusky & Kruskal's 1965 numerical experiment showed two solitons survive collision with only a phase shift — the phenomenon that founded soliton theory ([D10 primary #17]; bridges to D49's integrable-systems material). KdV is introduced here as the canonical *third* nonlinear equation; its acoustic realizations (solitons in bubbly liquids, ion-acoustic waves) and its inverse-scattering solution belong to Part 10 §10.7 and D49 (Level A for the equation; Level B for physical acoustic soliton observations — real but specialized; [D10-B30]).

### 5.11.5 Worked example — shock formation distance for a loudspeaker

A 1 kHz plane wave in air (ρ₀ = 1.204 kg/m³, c₀ = 343 m/s at 20 °C) radiates with pressure *peak* amplitude p₀ = 100 Pa — rms 70.7 Pa, giving L_p = 20log(70.7/2×10⁻⁵) = 131.0 dB, dangerous but physically realizable in a shock tube or a stadium-scale array. Nonlinearity coefficient β = 1.2 (air, ideal gas); ω = 2π × 1000 = 6283 rad/s.

  x̄ = ρ₀c₀³/(βωp₀) = 1.204 × (343)³ / (1.2 × 6283 × 100)
     = 1.204 × 4.035×10⁷ / 7.540×10⁵
     = 4.858×10⁷ / 7.540×10⁵
     = 64.4 m.   (Level A formula; numerical inputs Level B)

Interpretation: a 131 dB, 1 kHz tone steepens measurably within ~60 m — a stadium or large hall at high SPL develops harmonic distortion from propagation alone, independent of transducer quality. Sanity checks: (i) halving p₀ to 50 Pa doubles x̄ to ~129 m — shock distance is inversely proportional to amplitude, the reason high-amplitude focused ultrasound forms shocks near the focus; (ii) doubling f to 2 kHz halves x̄ (ω in the denominator at fixed p₀) — higher frequencies shock faster at fixed pressure amplitude; (iii) units: ρc³ has units (kg/m³)(m³/s³) = kg/s³; ωp₀ has units (1/s)(kg/(m·s²)) = kg/(m·s³); the ratio is m ✓.

Compare limiting cases: conversational speech p₀ ~ 0.02 Pa → x̄ ~ 320 km — utterly linear, validating everyday acoustics; a focused HIFU beam p₀ ~ 10⁶ Pa at 1 MHz → x̄ ~ millimeters — shocks form inside the focal zone, the operating regime of lithotripsy and HIFU therapy ([D10-B28, B30]; medical applications D40). Validity caveats: (5.25) assumes plane-wave, weakly nonlinear propagation before dissipation matters; in absorbing media a shock may be absorbed before fully forming (thin- vs thick-shock regimes), and in ducts or horns geometric spreading modifies x̄ — corrections in Part 10 §10.7 (Level C).

**Figure 5.3 (description).** Time-domain waveform sketches at three propagation distances for the §5.11.5 example (x = 0, x = x̄/2 ≈ 32 m, x > x̄): pressure vs retarded time τ over one period. Initially sinusoidal; at 32 m the crest has steepened slightly forward (asymmetric profile) with an inset spectrum showing growing 2f₀, 3f₀ harmonic components; beyond x̄ ≈ 64 m the profile has collapsed to the N-wave sawtooth — near-discontinuous compressive front followed by a linear rarefaction ramp — with shock thickness set by the β–δ balance of (5.26). Caption notes that ∫p dτ = 0 is conserved (no net mass transport) and that the spectral inset shows energy cascading from f₀ to harmonics — the mechanism behind waveform-distortion measurements in Part 8.

## 5.12 The sonar equation

### 5.12.1 Statement and definitions

The **sonar equation** packages the entire detection problem — source level, propagation loss, target strength, and receiver threshold — into one decibel balance ([D10-B33]; Level A as an engineering identity; its accuracy is Level B because each term is itself a model). Active sonar (echo ranging):

  EL = SL − 2TL + TS,   detection when EL ≥ DT,   (5.29)

Passive sonar (listening for a target's self-noise):

  SL − TL = DT,   detection when the received level exceeds the detection threshold.   (5.30)

Symbol inventory (levels in dB re 1 μPa unless noted):

- **SL — source level**: the level the source would produce at 1 m in free field, referenced to 1 μPa — a *reference* level, not a near-field measurement. For a transducer radiating power W: SL ≈ DI + 170 + 10log₁₀(W/W₀) in the standard electroacoustic form (Level B; [D10-B33]).
- **TL — transmission loss**: TL = 20log₁₀(r/r₀) + αr + TL_corrections, with r₀ = 1 m, the first term spherical spreading (the −6 dB per doubling of §5.8), α the absorption coefficient in dB per unit distance (Thorp's formula for seawater, [D10 primary #19]), and the corrections covering refraction, boundary interaction, and ducting by the sound-speed profile — everything propagation does to the signal lives in TL.
- **TS — target strength**: TS = 10log₁₀(σ_bs/4π) where σ_bs is the backscattering cross-section (m²) — the target's effective echoing area. TS > 0 for large rigid targets (a surfaced submarine might be +10 to +25 dB), TS ≪ 0 for small or compliant targets (a fish school might be −30 dB). TS is measured, tabulated, or computed from scattering theory (Rayleigh/Mie, Part 10 §10.3; [D10-B27, B33]).
- **DT — detection threshold**: the received level at which detection probability meets the criterion (typically 50% or 90% detection at a specified false-alarm rate), inclusive of receiver bandwidth and array processing gain — a receiver figure of merit, not a propagation quantity.
- **EL — echo level**: the level returning to the receiver; (5.29) is energy conservation in decibels: the signal leaves at SL, suffers spreading and absorption on the way out *and* on the way back (hence 2TL), picks up the target's reflectivity TS, and must exceed DT.

### 5.12.2 Worked example — active sonar detection margin

A hull-mounted active sonar: SL = 230 dB re 1 μPa @ 1 m (high-power; typical range 210–235 dB, [D10-B33]), operating at f = 10 kHz where seawater absorption α ≈ 1 dB/km (Thorp regime; Thorp's formula gives ~0.9–1.0 dB/km at 10 kHz — Level B, [D10 primary #19]). Target: a surface ship, TS = +15 dB.

Target at r = 2.0 km. Spreading per leg: 20log₁₀(2000/1) = 20log₁₀(2000) = 66.03 dB. Absorption per leg: 1 dB/km × 2.0 km = 2.0 dB. One-way TL = 68.03 dB; two-way (echo path) 2TL = 136.06 dB.

  EL = SL − 2TL + TS = 230 − 136.06 + 15 = 108.9 dB re 1 μPa.

Detection threshold DT = 75 dB (directional receiver with processing gain at 10 kHz, Level B; [D10-B33]). Margin: EL − DT = +33.9 dB — comfortable. Stress test: same target at r = 10 km → spreading per leg 20log₁₀(10⁴) = 80.0 dB, absorption 10 dB, TL_leg = 90.0 dB, 2TL = 180 dB → EL = 230 − 180 + 15 = 65 dB < 75 dB → detection fails by 10 dB. The crossover range solves EL = DT:

  230 − 2[20log₁₀ r + (0.001 dB/m)·r] + 15 = 75
  → 20log₁₀ r + 0.001 r = 85   (r in metres; log argument dimensionless via r/r₀, r₀ = 1 m)
  → r ≈ 7500 m   (check: 20log₁₀ 7500 = 77.50, + 7.5 = 85.0 ✓).

Maximum detection range ≈ 7.5 km for these parameters (Level B numbers; the algebra is Level A).

Passive contrast: a quiet submarine radiating SL = 120 dB against DT = 70 dB must satisfy 120 − TL = 70 → TL = 50 dB → 20log₁₀ r + 0.001r = 50 → r ≈ 300 m (20log₁₀ 300 = 49.5, +0.3 ≈ 49.8 ✓). Passive detection ranges are dramatically shorter — which is why modern ASW relies on array processing gain (lowering effective DT by 10–20 dB) and platform quieting ([D10-B33]; Level B for the representative numbers).

### 5.12.3 The sonar equation's honest status

The sonar equation is not a law of physics but a *bookkeeping identity*: exactly true given the definitions, and its predictive power equals the quality of its four inputs. TL is the weak link — real oceans are not spherically spreading absorptive media; they contain ducts (the SOFAR channel traps energy near ~1000 m depth, extending detection ranges to hundreds of km — §5.5 phenomenon, Part 10 §10.9), shadow zones, and boundary interactions that make TL range- and geometry-dependent ([D10-B27, B33, B34]). Modern practice replaces the single TL term with propagation models (ray tracing, normal modes, parabolic equation — Jensen et al. [D10-B34]) while retaining the sonar equation as the interface between physics and operational decision. The equation's enduring value is that it *separates* source, propagation, target, and receiver — each improvable independently — which is why it survived eight decades of ocean-acoustics progress essentially unchanged since its Urick-era codification ([D10-B33]; Level A for the identity, Level C for TL-as-a-single-number in real oceans).

## 5.13 Equation catalog — Part 5 closure

Table 5.1 collects the governing equations of Part 5 in the Part-5 protocol format: name, mathematical statement, symbol inventory with units, domain of validity. Equation numbers 5.1–5.14 are from Installment 04 (§§5.1–5.8, fluids); 5.15–5.30 are new in this installment. This catalog is the treatise's working reference; later parts cite equation numbers rather than restating.

**Table 5.1 — Part 5 equation catalog (fluid acoustics, elasticity, room acoustics, nonlinear acoustics, sonar)**

| Eq. | Name | Statement | Key symbols (units) | Validity / caveats |
|---|---|---|---|---|
| 5.1 | Continuity | ∂ρ/∂t + ∇·(ρ**v**) = 0 | ρ kg/m³, **v** m/s | Exact mass conservation, any compressible flow (A) |
| 5.2 | Linearized continuity | ∂ρ′/∂t + ρ₀∇·**v** = 0 | ρ′ kg/m³ | Small amplitude (A) |
| 5.3 | Linearized Euler | ρ₀∂**v**/∂t = −∇p′ | p′ Pa | Small amplitude, inviscid leading order (A) |
| 5.4 | Isentropic constitutive | p′ = (∂p/∂ρ)_s ρ′ = K_s ρ′ | K_s Pa | Fast (isentropic) compression; fails at low f (B) |
| 5.5 | Acoustic wave equation | ∂²p′/∂t² = c₀²∇²p′ | c₀ m/s | The linear master equation (A) |
| 5.6 | Dispersion relation | ω = c₀k | ω rad/s, k rad/m | Nondispersive; uniform lossless medium (A) |
| 5.7 | Sound speed (gas) | c₀ = √(γp/ρ) = √(γRT/M) | γ dim-less, R J/(mol·K), M kg/mol | Ideal gas; ~0.3% residual vs measured (B) |
| — | c(T) engineering | c₀ ≈ 331.3√(1+T_°C/273.15) m/s | T_°C °C | Dry air near 0–30 °C (B) |
| — | c₀ general | c₀ = √(K_s/ρ₀) | K_s Pa | Any fluid/solid bulk response (A) |
| 5.8 | Characteristic impedance | Z₀ = ρ₀c₀ | Pa·s/m | Property of medium, plane wave (A) |
| 5.9 | Intensity | I = p_rms²/Z₀ = \|P\|²/(2Z₀) | I W/m² | Plane progressive wave (A) |
| 5.10 | Reflection coefficient | R = (Z₂cosθ₁−Z₁cosθ₂)/(Z₂cosθ₁+Z₁cosθ₂) | R dim-less | Oblique incidence, two media (A) |
| 5.11 | Sound pressure level | L_p = 20log(p_rms/20 μPa) | p_rms Pa | re 20 μPa, IEC 61672 (A) |
| 5.12 | Intensity level | L_I = 10log(I/10⁻¹²) | I W/m² | re 10⁻¹² W/m² (A) |
| 5.13 | Power level | L_W = 10log(W/10⁻¹²) | W W | re 10⁻¹² W (A) |
| 5.14 | Incoherent addition | L_tot = 10log Σ_j 10^{L_j/10} | — | Independent sources (A) |
| 5.15 | Navier equation | ρ∂²**u**/∂t² = (λ+μ)∇(∇·**u**) + μ∇²**u** | λ,μ Pa | Linear isotropic elasticity (A) |
| 5.16 | P-wave speed | c_L = √((λ+2μ)/ρ) = √(E(1−ν)/(ρ(1+ν)(1−2ν))) | E,λ,μ Pa; ν dim-less | Isotropic solid (A) |
| 5.17 | S-wave speed | c_T = √(μ/ρ) = √(E/(2ρ(1+ν))) | μ Pa | Isotropic solid; absent in fluids (A) |
| 5.19 | Speed ratio | c_L/c_T = √(2(1−ν)/(1−2ν)) | ν dim-less | 1.15–∞ for −1≤ν≤0.5 (A) |
| 5.20 | Rayleigh equation | (1−2c_T²/c_R²)² = 4√(1−c_T²/c_L²)√(1−c_T²/c_R²) | speeds m/s | Traction-free isotropic half-space (A) |
| 5.21 | Sabine T₆₀ | T₆₀ = 0.161 V/Σα_iS_i | V m³, S m², α dim-less | Diffuse field, ᾱ small, c₀≈343 (A/B) |
| 5.22 | Diffuse decay rate | dE/dt = −(c₀E/4V)Σα_iS_i | E J/m³ | Diffuse field (A) |
| 5.23 | T₆₀ from decay | T₆₀ = (55.26/c₀)V/ΣαS = 0.161V/ΣαS | c₀ m/s | Same as 5.21 (A) |
| 5.24 | Eyring T | T = 0.161V/[S_tot(−ln(1−ᾱ))] | ᾱ = ΣαS/S_tot | Diffuse field, any ᾱ (B) |
| — | Schroeder frequency | f_sch = 2000√(T₆₀/V) | Hz | Statistical↔modal boundary (C) |
| 5.25 | Shock distance | x̄ = 1/(βεk) = ρ₀c₀³/(βωp₀) | ε dim-less, β dim-less | Pre-shock plane wave (A) |
| 5.26 | Burgers equation | ∂p/∂x = (βp/ρ₀c₀³)∂p/∂τ + (δ/2c₀³)∂²p/∂τ² | β dim-less, δ m²/s, τ s | Plane wave, weak nonlinearity (A) |
| 5.27 | Westervelt equation | ∂²p/∂z² − c₀⁻²∂²p/∂t² = −(β/ρ₀c₀⁴)∂²(p²)/∂t² − (δ/c₀³)∂³p/∂t³ | p Pa | Directed beam, parabolic approx (A) |
| 5.28 | KdV equation | ∂η/∂t + c₀∂η/∂x + (3c₀/2h)η∂η/∂x + (c₀h²/6)∂³η/∂x³ = 0 | η,h m | Weakly nonlinear dispersive (A) |
| 5.29 | Active sonar equation | EL = SL − 2TL + TS ≥ DT | all dB | Bookkeeping identity; TL is the model (A/C) |
| 5.30 | Passive sonar equation | SL − TL ≥ DT | all dB | Same caveat (A/C) |

Catalog notes: rows 5.1–5.14 are the fluid equations established in Installment 04; rows 5.15–5.30 are new. The nonlinearity coefficient β = 1 + B/(2A) = (γ+1)/2 ≈ 1.2 for air is the single most-reused parameter in Part 10 §10.7; the sound diffusivity δ = (4/3)ν + (γ−1)χ controls both shock thickness (5.26) and classical attenuation (§10.4). The catalog deliberately excludes phenomenological fits (absorption curves, equal-loudness contours, sonar TL-vs-range curves) — those are data, not laws, and live in Part 13 tables. Every row's evidence level is stated inline; Level C flags mark results that are engineering-grade rather than exact.

## Summary of Part 5 §§5.9–5.13 and Part 5 closure

Part 5 is now complete. The second half extended the equation set along four axes: **generality** (scalar fluid wave equation → Navier vector elasticity with P, S, and Rayleigh waves and the universal ordering c_R < c_T < c_L); **statistics** (deterministic field → Sabine/Eyring energy-decay formulas for diffuse enclosures, with the Schroeder frequency marking the modal/statistical boundary); **nonlinearity** (linear superposition → Burgers steepening with the N-wave attractor, Westervelt beam interaction and parametric arrays, KdV soliton balance, and the shock-formation distance x̄ = ρ₀c₀³/(βωp₀)); and **engineering** (the sonar equation SL − 2TL + TS = DT as a bookkeeping identity). The three assumptions of §5.1.5 — small amplitude, lossless, quiescent uniform — have now each been systematically relaxed in at least one section, mapping exactly onto Parts 6 (frameworks that handle each relaxation) and 10 (advanced treatments). The equation catalog (Table 5.1) closes the Part 5 deliverable required by the Master Directive: every law stated with symbols, units, assumptions, and validity.

*Part 5 concludes with this installment. Part 6 next: the theoretical frameworks — linear acoustics in ideal fluids, Kirchhoff–Stokes viscothermal theory, geometrical vs wave acoustics, statistical vs modal room theory, nonlinear frameworks (Burgers/KZK/Westervelt), the aeroacoustic analogy, and underwater propagation methods.*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        10 — Acoustics and Wave Mechanics
CURRENT DOCUMENT ID:   PHYS-D10
CURRENT PART:          5 COMPLETE (§5.1–5.13 done across Inst-04+05)
CURRENT CHAPTER:       Ch. 5 closed; Part 6 opens next
COMPLETED SECTIONS:    Part 5 §5.9 Navier equation ρü = (λ+μ)∇(∇·u) + μ∇²u,
                       Helmholtz split → c_L = √((λ+2μ)/ρ), c_T = √(μ/ρ),
                       c_L/c_T = √(2(1−ν)/(1−2ν)), fluid limit μ→0 recovers
                       c₀ = √(K_s/ρ); Rayleigh implicit eq. (5.20),
                       c_R < c_T < c_L ordering, interpolation formula
                       (Level C); steel worked example c_L = 5922,
                       c_T = 3220, c_R ≈ 2977–2981 m/s; §5.10 Sabine
                       T₆₀ = 0.161V/ΣαS (constant = 55.26/c₀), derivation
                       via mean free path 4V/S_tot and wall flux c₀E/4,
                       Eyring T = 0.161V/[S_tot(−ln(1−ᾱ))], Schroeder
                       frequency f_sch = 2000√(T₆₀/V), rehearsal-room
                       worked example (T_Sabine 0.446 s vs T_Eyring
                       0.380 s); §5.11 shock distance x̄ = 1/(βεk) =
                       ρ₀c₀³/(βωp₀), β = 1+B/2A = (γ+1)/2 ≈ 1.2 air,
                       Burgers eq (5.26) with sound diffusivity
                       δ = (4/3)ν + (γ−1)χ, N-wave attractor,
                       Westervelt eq (5.27) + parametric array,
                       KdV eq (5.28) + soliton balance, shock-distance
                       worked example (131 dB peak, 1 kHz → x̄ ≈ 64 m);
                       §5.12 sonar eq active EL = SL − 2TL + TS ≥ DT,
                       passive SL − TL ≥ DT, term definitions
                       (SL/TS/DT/TL), worked example (SL = 230 dB,
                       r = 2 km → EL = 108.9 dB, margin +33.9 dB;
                       detection crossover ≈ 7.5 km; passive r ≈ 300 m);
                       §5.13 Table 5.1 equation catalog (30 rows,
                       eqs 5.1–5.30)
SECTIONS IN PROGRESS:  none — Part 5 closed
REMAINING SECTIONS:    Part 6 §6.1–6.11 (theoretical frameworks: ideal-
                       fluid linear acoustics, Kirchhoff–Stokes viscothermal,
                       geometrical/ray acoustics, full wave theory,
                       elasticity framework, statistical vs modal room
                       acoustics, nonlinear frameworks, aeroacoustic
                       analogy, underwater methods, model hierarchy);
                       then Parts 7–15
APPROXIMATE WORD COUNT: 7,408 this installment (wc -w);
                       cumulative ~29,703 of 75,000 target
SOURCES CONSULTED:     Morse & Ingard [D10-B21]; Pierce [D10-B22];
                       Kinsler et al. [D10-B23]; Beranek [D10-B24];
                       Kuttruff [D10-B26]; Medwin & Clay [D10-B27];
                       Hamilton & Blackstock [D10-B28]; Beyer [D10-B29];
                       Crighton et al. [D10-B30]; Urick [D10-B33];
                       Jensen et al. [D10-B34]; Irvine [D10-B40];
                       Graff [D10-B41]; Miklowitz [D10-B42];
                       Achenbach [D10-B43]; Junger & Feit [D10-B44];
                       Godin [D10-B45]; JASA/Acta Acustica [D10-B46];
                       ISO/IEC/ANSI standards [D10-B47];
                       primary #11,#12 (Sabine); #15 (Westervelt);
                       #16 (Korteweg–de Vries); #17 (Zabusky–Kruskal);
                       #18 (Blackstock); #19 (Thorp); #8 (Rayleigh);
                       CODATA via D04; no unlisted citations used
EQUATIONS DOCUMENTED:  Navier ρ∂²u/∂t² = (λ+μ)∇(∇·u) + μ∇²u;
                       c_L = √((λ+2μ)/ρ) = √(E(1−ν)/(ρ(1+ν)(1−2ν)));
                       c_T = √(μ/ρ) = √(E/(2ρ(1+ν)));
                       c_L/c_T = √(2(1−ν)/(1−2ν));
                       Rayleigh (1−2c_T²/c_R²)² = 4√(1−c_T²/c_L²)
                       √(1−c_T²/c_R²); Sabine T₆₀ = 0.161V/ΣαS;
                       dE/dt = −(c₀E/4V)ΣαS; T = (55.26/c₀)V/ΣαS;
                       Eyring T = 0.161V/[S_tot(−ln(1−ᾱ))];
                       f_sch = 2000√(T₆₀/V); x̄ = 1/(βεk) =
                       ρ₀c₀³/(βωp₀), β = 1+B/2A;
                       Burgers ∂p/∂x = (βp/ρ₀c₀³)∂p/∂τ +
                       (δ/2c₀³)∂²p/∂τ², δ = (4/3)ν + (γ−1)χ;
                       Westervelt ∂²p/∂z² − c₀⁻²∂²p/∂t² =
                       −(β/ρ₀c₀⁴)∂²(p²)/∂t² − (δ/c₀³)∂³p/∂t³;
                       KdV ∂η/∂t + c₀∂η/∂x + (3c₀/2h)η∂η/∂x +
                       (c₀h²/6)∂³η/∂x³ = 0; sonar EL = SL − 2TL + TS
                       ≥ DT; passive SL − TL ≥ DT
IMPORTANT CONCEPTS ESTABLISHED: Navier eq as vector generalization of
                       scalar wave eq (P/S polarizations); c_R < c_T < c_L
                       universal ordering; Helmholtz decomposition
                       u = ∇φ + ∇×A; fluid limit μ→0; diffuse-field
                       mean free path 4V/S_tot and wall flux c₀E/4;
                       Sabine vs Eyring (continuous drain vs discrete
                       survival); Schroeder frequency as modal/
                       statistical boundary; shock formation as balance
                       of convection vs dissipation; N-wave as Burgers
                       attractor; parametric-array difference-frequency
                       generation; soliton = steepening–dispersion
                       balance; sonar eq as bookkeeping identity with
                       TL as model weak link
CROSS-REFERENCES CREATED: D09 (elasticity tensor formalism — Navier eq
                       used here at wave level only); D27 (elastic
                       constants of solids); D33/D37 (seismic P/S/
                       Rayleigh phases, Zoeppritz); D36 (plasma wave
                       analogues); D38/D40 (hearing, medical
                       ultrasound, HIFU shocks); D42 (FDTD/Burgers
                       numerics); D49 (KdV solitons, integrable
                       systems); D04 (CODATA constants); D08
                       (compressible flow, sound diffusivity)
UNRESOLVED RESEARCH QUESTIONS: carried flag — ideal-gas c₀ formula
                       (~343.5 m/s at 20 °C) vs measured 343.2 m/s
                       residual ~0.3%, attributed to γ_eff vibrational
                       relaxation + humidity + non-ideality; revisit
                       in Part 13 constants table. New flags: Eyring-vs-
                       measurement systematic offset in highly
                       absorptive coupled rooms (Level C) — for Part 10
                       §10.11 statistical wave theory; sonar TL single-
                       number approximation fails in ducted/shadowed
                       geometries — for Part 10 §10.9
KNOWN ERRORS REQUIRING REVIEW: none new this installment; Inst-04's
                       c₀ self-correction (343.5 vs earlier 345.5)
                       stands as the authoritative value; Part 5
                       equation numbering continues Inst-04's scheme
                       (5.1–5.14 fluids, 5.15–5.30 this installment)
EXACT NEXT GENERATION TASK: Write PHYS-D10-Inst-06.md (~7,000–8,000
                       words): Part 6 §6.1–6.11 theoretical
                       frameworks — §6.1 linear acoustics in ideal
                       fluids (assumptions, domain of validity);
                       §6.2 viscothermal theory (Kirchhoff–Stokes
                       attenuation α ∝ f², boundary layers); §6.3
                       geometrical/ray acoustics (eikonal, rays,
                       caustics); §6.4 full wave theory (Rayleigh's
                       framework); §6.5 elasticity framework
                       (isotropic linear elasticity → elastic waves,
                       D09 cross-ref); §6.6 statistical room acoustics
                       (diffuse-field theory, Sabine/Eyring status);
                       §6.7 modal room acoustics (normal modes,
                       modal density, overlap); §6.8 nonlinear
                       frameworks (Burgers/KZK/Westervelt hierarchy);
                       §6.9 aeroacoustic theory (Lighthill's analogy,
                       quadrupole scaling); §6.10 underwater
                       frameworks (ray + normal-mode + parabolic
                       equation, intro); §6.11 model hierarchy
                       (string→membrane→plate→3D→nonlinear→
                       statistical). If budget allows, open Part 7
                       §7.1–7.3 (propagation, reflection/transmission,
                       dispersion phenomena). Include worked example
                       (e.g., Kirchhoff attenuation at audio
                       frequency, or modal density of a room) +
                       figure description. Carry forward: c₀ residual
                       flag; Eyring offset; TL caveat. Budget note:
                       if Part 6 overflows ~8k words, split §6.10–6.11
                       into Inst-07 and start Part 7 there.
```