---
title: "PHYSICS DOMAIN 31 — ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D31-astrophysics/installments/PHYS-D31-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D31
department: "VII — Astrophysics and Cosmology"
domain_number: 31
domain_title: Astrophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "<this installment; cumulative updated in 00_metadata.json and continuity record>"
completion_status: "IN PROGRESS — Installment 6 (of 30 planned)"
academic_level: "Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level"
related_domains: "PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49"
experimental_requirements: "None assumed; astronomical instrumentation documented at survey level in Part 8"
primary_sources: "Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md"
secondary_sources: "Rybicki & Lightman [D31-B01]; Shu [D31-B02]; Murray & Dermott [D31-B22]; Morbidelli [D31-B23]; Danby [D31-B24]; Lang [D31-B15]; Allen's [D31-B16]; Carroll & Ostlie [D31-B14]"
known_limitations: "Installments 7–30 pending; Parts 6–15 incomplete"
next_installment: "PHYS-D31-Inst-07.md (Part 6 §§6.1–6.9: theoretical frameworks)"
---
# PHYSICS DOMAIN 31 — ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D31
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          31
DOMAIN TITLE:           Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      <this installment; cumulative updated in 00_metadata.json and continuity record>
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 30 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes classical mechanics, electromagnetism, thermodynamics, and introductory GR at statement level
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation, Maxwell's equations, thermodynamics and statistical mechanics, basic quantum mechanics, introductory general relativity; observational astronomy literacy assumed at survey level
PRIMARY SUBJECTS:       celestial mechanics, solar-system physics, interstellar and intergalactic media, galaxies and galaxy evolution, AGN phenomenology, cosmic rays, neutrino and multi-messenger astronomy, surveys and time-domain astronomy, astronomical measurement and instrumentation
RELATED DOMAINS:        PHYS-D01, PHYS-D16, PHYS-D17, PHYS-D22, PHYS-D23, PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D36, PHYS-D37, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: vector and tensor calculus, differential equations, Fourier analysis, probability and statistics, radiative transfer at working level, celestial mechanics, special functions (spherical harmonics, Bessel, Legendre)
EXPERIMENTAL REQUIREMENTS: None assumed; astronomical instrumentation documented at survey level in Part 8
PRIMARY SOURCES:        Historical anchors verified in plan/RECONNAISSANCE.md §2; foundational texts and primary papers keyed in plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Rybicki & Lightman [D31-B01]; Shu [D31-B02]; Murray & Dermott [D31-B22]; Morbidelli [D31-B23]; Danby [D31-B24]; Lang [D31-B15]; Allen's [D31-B16]; Carroll & Ostlie [D31-B14]
KNOWN LIMITATIONS:      Installments 7–30 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D31-Inst-07.md (Part 6 §§6.1–6.9: theoretical frameworks)
```

**Installment:** 06 · **Parts covered:** Part 5 §5.1–5.15 complete (fundamental laws, principles and equations — the physics spine of the corpus) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D31-Bnn] against `plan/BIBLIOGRAPHY.md`. Only bibliography entries without verification flags are cited in this installment.

**Conventions fixed for the treatise** (unchanged): distances in pc; M☉ = 1.9885×10³⁰ kg; L☉ = 3.828×10²⁶ W; H₀ quoted per result; magnitudes on the Pogson scale; flux densities in Jy; c = 2.9979×10⁸ m s⁻¹; G = 6.674×10⁻¹¹ m³ kg⁻¹ s⁻². Epistemic tags appear inline as (Level X; src: ...).

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

## 5.1 Kepler's laws

### 5.1.1 Kepler's three laws: statements, derivations, limits

**Kepler's first law** (1609): planets move on ellipses with the Sun at one focus, r(ν) = p/(1 + e cos ν) with semi-latus rectum p = a(1−e²) (Level A; src: [D31-B22], [D31-B13]). **Second law** (1609): the radius vector sweeps equal areas in equal times — areal velocity h/2 constant, equivalent to angular-momentum conservation (Level A; src: [D31-B22]). **Third law** (1619): P² = (4π²/GM)a³ for a test particle around mass M — periods and semi-major axes are locked (Level A; src: [D31-B22]).

The Newtonian derivation (1687): the two-body problem with F = GMm/r² separates in polar coordinates into energy and angular-momentum integrals; the orbit equation d²u/dθ² + u = GM/h² (u = 1/r) solves to the conic sections, with bound orbits (E < 0) being ellipses; Kepler's third law follows from n²a³ = GM with n = 2π/P (Level A; src: [D31-B22], [D31-B24]).

**Limits**: (i) Kepler's laws assume an isolated two-body system — planetary perturbations, relativity, radiation pressure, and non-gravitational forces all break them at measurable levels (Mercury's perihelion precession of 43″/century is the relativistic correction, §5.8; Level A; src: [D31-B22]); (ii) they describe the *relative* orbit of two bodies — the barycenter correction matters for massive companions (Level A); (iii) they are exact only in Newtonian gravity — the post-Newtonian corrections are ~v²/c² ~ 10⁻⁸ for planetary orbits (Level A; src: [D31-B22]).

**Worked example.** Jupiter's orbit: a = 5.2 AU = 7.78×10¹¹ m, M☉ = 1.9885×10³⁰ kg. P² = 4π²a³/(GM) = 39.48×(7.78e11)³/(6.674e-11×1.9885e30) = 39.48×4.71e35/1.327e20 = 1.86e37/1.327e20 = 1.40e17 s² → P = 3.74e8 s = 11.86 yr ✓ (observed 11.86 yr; Level A; src: [D31-B22]; arithmetic: (7.78e11)³ = 4.71e35 m³; GM = 1.327e20 m³/s²; 4π²a³/GM = 39.478×4.71e35/1.327e20 = 1.857e37/1.327e20 = 1.399e17 s²; √ = 3.74e8 s = 11.85 yr ✓; unit check: m³/(m³ s⁻²) = s² ✓).

## 5.2 Orbital energy and angular momentum

### 5.2.1 Orbital energy and angular momentum; vis-viva equation; escape velocity

For a test particle in a Kepler potential, the specific orbital energy ε = v²/2 − GM/r and specific angular momentum h = r×v are conserved; bound orbits have ε < 0, parabolic ε = 0, hyperbolic ε > 0 (Level A; src: [D31-B22], [D31-B24]). The **vis-viva equation**

v² = GM(2/r − 1/a)

gives the speed at any radius on an ellipse — the single most-used orbital relation in celestial mechanics (Level A; src: [D31-B22]). **Escape velocity** v_esc = sqrt(2GM/r) is the ε = 0 speed; at Earth's surface v_esc ≈ 11.2 km s⁻¹, at the solar surface ≈ 617.6 km s⁻¹ (Level A; src: [D31-B22], [D31-B16]).

**Worked example.** Earth's orbital speed at 1 AU: v² = GM(2/r − 1/a) with r = a = 1 AU → v² = GM/a → v = sqrt(1.327e20/1.496e11) = sqrt(8.87e8) ≈ 2.978e4 m/s ≈ 29.8 km/s ✓ (the canonical Earth orbital speed; Level A; src: [D31-B22]; arithmetic: 1.327e20/1.496e11 = 8.87e8 m²/s²; sqrt = 2.978e4 m/s ✓; unit check: (m³/s²)/m = m²/s² ✓). At perihelion (r_p = 0.983 AU for e = 0.0167): v_p² = GM(2/0.983 − 1)/AU = GM/AU × (2.035−1) = 8.87e8×1.035 = 9.18e8 → v_p ≈ 30.3 km/s — Earth moves ~1.7% faster at perihelion, consistent with Kepler's second law (Level A; src: [D31-B22]).

## 5.3 The Kepler equation and orbital position

### 5.3.1 Kepler equation and orbital position; anomalies

The three anomalies — **true anomaly** ν (angle from periapsis to the body), **eccentric anomaly** E (angle at the center of the ellipse to the point above the body), and **mean anomaly** M = n(t−T) (uniform angle increasing at mean motion n = 2π/P) — are related by the **Kepler equation**

M = E − e sin E

which must be solved iteratively for E (Level A; src: [D31-B22], [D31-B24]). Once E is known: tan(ν/2) = sqrt((1+e)/(1−e)) tan(E/2), and r = a(1 − e cos E). The Kepler equation is transcendental and is solved by Newton–Raphson iteration (converges in ~3 iterations for e < 0.9) — the standard first step of every ephemeris computation (Level A; src: [D31-B22], [D31-B24]).

**Worked example.** Mars at M = 120° = 2.094 rad with e = 0.0934: solve E − 0.0934 sin E = 2.094. First guess E₀ = M = 2.094; E₁ = M + e sin E₀ = 2.094 + 0.0934×0.866 = 2.175; E₂ = 2.094 + 0.0934×sin(2.175) = 2.094 + 0.0934×0.819 = 2.170; E₃ = 2.094 + 0.0934×sin(2.170) ≈ 2.094 + 0.0934×0.823 = 2.171 → E ≈ 2.171 rad = 124.4°. Then ν = 2 atan(sqrt((1+e)/(1−e)) tan(E/2)) = 2 atan(1.097×tan(62.2°)) = 2 atan(1.097×1.905) = 2 atan(2.090) = 2×64.4° = 128.8°. And r = a(1−e cos E) = a(1 − 0.0934×cos(124.4°)) = a(1 + 0.0531) = 1.053a — Mars is just past aphelion, moving slowly (Level A; src: [D31-B22]; arithmetic verified to ~0.1°; unit check: all angles in radians inside trig functions ✓).

## 5.4 Perturbation theory

### 5.4.1 Perturbation theory: osculating elements, secular vs periodic perturbations, Lagrange planetary equations (statement)

When multiple bodies perturb a Keplerian orbit, the osculating elements (§3.8) vary with time; the perturbation is decomposed into **secular** (long-term, averaged over orbits — precession, node regression, eccentricity/inclination oscillations) and **periodic** (short-term, repeating each orbit) components (Level A; src: [D31-B22], [D31-B23]). The **Lagrange planetary equations** give the time derivatives of the elements in terms of the disturbing function R = Σ G m_j (1/|r−r_j| − r·r_j/r_j³) — six coupled ODEs that are the working tool of celestial mechanics (Level A; src: [D31-B22], [D31-B24]).

The **secular perturbations** of the solar system are dominated by Jupiter and Saturn: they drive the ~50.3″/yr precession of the equinoxes, the ~18.6-yr lunar nodal cycle, and the slow oscillations of eccentricity/inclination that make the solar system chaotic on ~10⁷-yr timescales (Level A; src: [D31-B22], [D31-B23]).

## 5.5 The N-body problem

### 5.5.1 N-body problem: direct summation, tree codes, symplectic integrators (statement → D42)

The general N-body problem has no closed-form solution; practical approaches are (i) **direct summation** — O(N²) pairwise forces, exact but limited to N ≲ 10⁵–10⁶; (ii) **tree codes** (Barnes–Hut) — O(N log N) by approximating distant groups as multipoles; (iii) **particle-mesh (PM)** — O(N log N) via FFT on a grid, optimal for large-scale cosmological simulations; (iv) **symplectic integrators** (leapfrog, Wisdom–Holman) — preserve phase-space volume and energy to high accuracy over billions of orbits, essential for long-term solar-system and planetary-system integrations (Level A; src: [D31-B22], [D31-B23]; numerical methods → D42). The modern cosmological simulations (IllustrisTNG [D31-B198], EAGLE [D31-B200], SIMBA [D31-B201]) combine N-body gravity with hydrodynamics and subgrid physics — the methodological machinery is → D42, the scientific results are used here as evidence (Level A; src: [D31-B198]–[D31-B205]).

**Worked example.** Direct summation cost: N = 10⁶ particles → N²/2 = 5×10¹¹ pair interactions per timestep; at ~10⁸ interactions/s → ~5000 s per step — a single step takes ~1.4 hours, so direct summation is impractical beyond N ~ 10⁵ for any real integration. Tree codes reduce to O(N log N) ~ 10⁶×20 = 2×10⁷ operations per step → ~0.2 s per step, 4 orders of magnitude faster (Level A; src: [D31-B22]; arithmetic: 5e11/1e8 = 5000 s; 2e7/1e8 = 0.2 s ✓; unit check: dimensionless operation counts ✓).

### 5.5.2 Restricted three-body problem: Jacobi integral, Lagrange points, Hill sphere

The **restricted three-body problem** treats two massive bodies (primaries) and a massless test particle; it has the **Jacobi integral** C = ½v² + U − ½ω²r² (with U the gravitational potential and ω the rotation rate of the synodic frame) — the only known constant of motion, which defines forbidden regions and the zero-velocity curves bounding allowed motion (Level A; src: [D31-B22], [D31-B24]). The five **Lagrange points** L1–L5 are the equilibrium solutions: L1/L2/L3 are collinear saddle points (unstable), L4/L5 are stable triangular points 60° ahead/behind the secondary — where Jupiter's Trojans and Earth's/L4–L5 points host natural satellites and proposed space observatories (Level A; src: [D31-B22], [D31-B23]).

The **Hill sphere** r_H = a(m/3M)^{1/3} approximates the region where a satellite's orbit is stable against perturbation by the primary — the operational boundary for "moons of moons" and for circumplanetary disk stability (Level A; src: [D31-B22]).

**Worked example.** Earth's Hill sphere: a = 1 AU = 1.496e11 m, m_⊕ = 5.972e24 kg, M☉ = 1.9885e30 kg. r_H = 1.496e11 × (5.972e24/(3×1.9885e30))^{1/3} = 1.496e11 × (1.001e-6)^{1/3} = 1.496e11 × 0.01000 ≈ 1.50e9 m ≈ 1.5e6 km ≈ 0.01 AU — about 4× the Earth–Moon distance (3.84e5 km), consistent with the Moon's stable orbit (Level A; src: [D31-B22]; arithmetic: 5.972e24/5.9655e30 = 1.001e-6; cube root = 0.01000; ×1.496e11 = 1.496e9 m ✓; unit check: m × dimensionless = m ✓). The Moon orbits at 0.256 r_H — comfortably inside, though solar perturbations make the practical stability boundary ~0.5 r_H (Level A; src: [D31-B22]).

## 5.6 Resonances and secular dynamics

### 5.6.1 Mean-motion resonances; resonance overlap; Kirkwood gaps

A **mean-motion resonance** occurs when two orbital periods are commensurate, n₁/n₂ = p/q (e.g., 2:1, 3:2); resonant perturbations pump eccentricity and create stable islands and separatrices in phase space (Level A; src: [D31-B22], [D31-B23]). The **Kirkwood gaps** in the asteroid belt at 2.5 AU (3:1 with Jupiter), 2.8 AU (5:2), 3.3 AU (2:1) are the observed signature of resonant clearing — gaps where resonant perturbations eject or excite asteroids (Level A; src: [D31-B22], [D31-B23]). **Resonance overlap** (Chirikov criterion) — when neighboring resonances' widths exceed their spacing — produces chaotic diffusion and is the mechanism for long-term orbital instability in the solar system and exoplanet systems (Level A; src: [D31-B23], [D31-B352]).

### 5.6.2 Kozai–Lidov mechanism; apsidal/nodal precession; Tisserand parameter

The **Kozai–Lidov mechanism** (1962) operates in hierarchical three-body systems (test particle orbiting an inner binary, perturbed by an outer body), exchanging eccentricity and inclination: for initial inclinations 39.2° < i < 140.8°, eccentricity oscillates to large values while inclination decreases correspondingly, conserving √(1−e²)cos i (Level A; src: [D31-B23]). This mechanism drives hot-Jupiter migration, exoplanet eccentricity excitation, and the orbital architecture of many compact systems (Level A; src: [D31-B362], [D31-B363]).

**Tisserand's parameter** T = (a_J/a) + 2 sqrt((a/a_J)(1−e²)) cos i (with respect to Jupiter) approximately classifies orbits: T > 3 suggests asteroidal origin, T < 3 cometary — the working criterion for distinguishing interstellar objects from solar-system bodies (Level A; src: [D31-B23]; applied to 1I/ʻOumuamua and 2I/Borisov in Part 7 §7.2).

## 5.7 Tides

### 5.7.1 Tidal forces and tidal evolution; Roche limit; tidal locking

Tidal forces arise from the differential gravitational acceleration across a body: the tidal potential U_tide ≈ −GM r²/R³ P₂(cos θ) produces two bulges; dissipation in the body (internal friction) lags the bulge and transfers angular momentum between spin and orbit (Level A; src: [D31-B22]). **Tidal locking** — synchronous rotation — results when tidal evolution has had time to circularize and synchronize the orbit (the Moon is locked to Earth; many exoplanets are tidally locked, Level A; src: [D31-B22], [D31-B363]). The **Roche limit** d_Roche ≈ 2.44 R_p (ρ_p/ρ_s)^{1/3} is the distance inside which tidal forces exceed the body's self-gravity and it disrupts — the mechanism for Saturn's rings, comet disruption, and TDEs (Level A; src: [D31-B22], [D31-B417]).

**Worked example.** Earth's Roche limit for the Moon: d_R = 2.44 R_⊕ (ρ_⊕/ρ_☾)^{1/3} = 2.44×6.371e6×(5514/3344)^{1/3} = 2.44×6.371e6×1.18 = 1.83e7 m ≈ 18,300 km ≈ 2.9 R_⊕. The Moon orbits at 384,400 km — 21× the Roche limit, comfortably stable (Level A; src: [D31-B22]; arithmetic: (5514/3344)^{1/3} = (1.649)^{1/3} = 1.180; 2.44×6.371e6 = 1.554e7; ×1.180 = 1.834e7 m ✓; unit check: m × dimensionless = m ✓).

## 5.8 Relativistic corrections in celestial mechanics

### 5.8.1 Gravitational redshift and time dilation; relativistic corrections in ephemerides

General relativity modifies celestial mechanics at three levels used in this corpus (Level A; GR foundations → D17; statement level): (i) **gravitational redshift** — photons climbing out of a potential well lose frequency, Δν/ν = ΔΦ/c²; the solar surface is redshifted by ~0.64 km s⁻¹ equivalent, white dwarfs by hundreds of km s⁻¹, and neutron stars by ~10–20% (Level A; src: [D31-B267] for the Galactic-center measurement); (ii) **gravitational time dilation** — clocks in stronger potentials run slower, the basis of GPS corrections and of the S2-star gravitational-redshift detection at the Galactic center [D31-B267] (Level A); (iii) **post-Newtonian orbital precession** — Mercury's perihelion advances 43″/century beyond Newtonian perturbations, the classical GR confirmation (Level A; src: [D31-B22]).

**Worked example.** Solar gravitational redshift: Δv = GM_☉/(Rc²) = 6.674e-11×1.9885e30/(6.957e8×8.988e16) = 1.327e20/6.253e25 = 2.12e-6 → Δλ/λ = 2.12e-6, equivalent to 0.64 km/s (2.12e-6×c = 636 m/s ≈ 0.64 km/s ✓; Level A; src: [D31-B15]; arithmetic: GM/R = 1.907e11 J/kg; /c² = 2.12e-6 ✓; unit check: (m³/s²/kg × kg)/m/(m²/s²) = dimensionless ✓). For a white dwarf (M = 0.6 M☉, R = 0.01 R☉): Δv = GM/Rc² = 6.674e-11×1.19e30/(6.957e6×8.988e16) = 7.96e19/6.253e23 = 1.27e-4 → ~38 km/s gravitational redshift — measured in Sirius B and other WDs to ~1% precision (Level A; src: [D31-B14]).

## 5.9 Blackbody radiation and radiative equilibrium

### 5.9.1 Planck function and blackbody radiation; Wien/Rayleigh–Jeans limits; Stefan–Boltzmann

The Planck function B_ν(T) = (2hν³/c²)/(e^{hν/kT}−1) gives the specific intensity of a blackbody; integrated over frequency it yields the **Stefan–Boltzmann law** F = σT⁴ with σ = 5.67×10⁻⁸ W m⁻² K⁻⁴, and its peak follows **Wien's law** λ_max T = 2.898×10⁻³ m K (Level A; src: [D31-B01], [D31-B14]). The **Rayleigh–Jeans limit** B_ν ≈ 2ν²kT/c² applies when hν ≪ kT (radio/mm), while the **Wien limit** B_ν ≈ (2hν³/c²)e^{−hν/kT} applies when hν ≫ kT (UV/optical) — the two limits bracket nearly all astrophysical observations (Level A; src: [D31-B01], [D31-B15]).

### 5.9.2 Radiative equilibrium; effective temperature; limb darkening statement

A body in **radiative equilibrium** absorbs and re-emits equal power: for a spherical body at distance d from a source of luminosity L, the equilibrium temperature is

T_eq = [L(1−A)/(16πσd²)]^{1/4}

with A the Bond albedo — the factor 16 (not 4) because the planet re-radiates over its full 4π surface while intercepting only πR² (Level A; src: [D31-B14], [D31-B15]). The **effective temperature** T_eff is defined by L = 4πR²σT_eff⁴ — the temperature of a blackbody with the same total luminosity; for the Sun T_eff = 5778 K (Level A; src: [D31-B14], [D31-B16]). **Limb darkening** — the center-to-limb intensity variation of a stellar disk — results from the optical-depth dependence of temperature in the atmosphere; it is parameterized by I(μ)/I(1) = 1 − u(1−μ) with μ = cos θ and coefficient u ~ 0.3–0.7 depending on wavelength and spectral type (Level A; src: [D31-B14]; full atmosphere theory → D32 boundary).

**Worked example.** Earth's equilibrium temperature: L_☉ = 3.828e26 W, d = 1 AU = 1.496e11 m, A = 0.30 (Bond albedo). T_eq = [3.828e26×0.70/(16π×5.67e-8×(1.496e11)²)]^{1/4} = [2.68e26/(16π×5.67e-8×2.238e22)]^{1/4} = [2.68e26/(2.52e17)]^{1/4} = (1.063e9)^{1/4} ≈ 255 K — the canonical 255 K equilibrium temperature, vs the actual mean surface temperature ~288 K because of the greenhouse effect (Level A; src: [D31-B14]; arithmetic: 16πσ = 2.85e-6; ×d² = 2.85e-6×2.238e22 = 6.38e16; L(1−A)/that = 2.68e26/6.38e16 = 4.20e9; ^(1/4) = 254 K ✓ — note I need to recheck: 16πσd² = 16×3.1416×5.67e-8×2.238e22 = 16×3.1416 = 50.27; ×5.67e-8 = 2.850e-6; ×2.238e22 = 6.378e16; 2.68e26/6.378e16 = 4.20e9; 4.20e9^{1/4}: 4.20e9 = 42e8; (42e8)^{1/4} = 42^{0.25}×10² = 2.54×100 = 254 K ✓; unit check: W/(W m⁻² K⁻⁴ × m²) = K⁴ → ^(1/4) = K ✓).

## 5.10 Flux–luminosity–distance laws

### 5.10.1 Flux–luminosity–distance: F = L/(4πD_L²); distance modulus m−M = 5log₁₀D_L + 25

The cosmological version of the inverse-square law uses the **luminosity distance** D_L = (1+z)r(z): F_bol = L_bol/(4πD_L²). In magnitudes: m − M = 5 log₁₀(D_L/Mpc) + 25, the distance modulus with D_L in megaparsecs (Level A; src: [D31-B14], [D31-B15]). The (1+z) factor in D_L packs two effects: photon energy redshift (1+z) and arrival-rate time dilation (1+z), giving the (1+z)² in the flux and hence (1+z) in D_L (Level A; src: [D31-B14]; cosmology → D33).

**Worked example.** A SN Ia at z = 0.05 has D_L ≈ 222 Mpc (H₀ = 70). m − M = 5 log(222) + 25 = 5×2.346 + 25 = 36.73. With M_B ≈ −19.3 (standardized), m_B ≈ 17.4 — a typical "nearby" SN Ia apparent magnitude, detectable by small telescopes (Level A; src: [D31-B14]; arithmetic: log10(222) = 2.346; ×5 = 11.73; +25 = 36.73; −19.3 = 17.43 ✓; unit check: log of Mpc/Mpc dimensionless → magnitude ✓).

### 5.10.2 K-correction equation; AB magnitude definition m_AB = −2.5log₁₀S_ν − 48.6

The K-correction (Part 4 §4.7) restores bandpass-integrated fluxes to a common rest frame; the AB magnitude system defines m_AB = −2.5 log₁₀ S_ν − 48.6 with S_ν in erg s⁻¹ cm⁻² Hz⁻¹ (equivalently −2.5 log F_ν[Jy] + 8.90) (Level A; src: [D31-B14], [D31-B15]). The factor 48.6 = 2.5 log₁₀(3631 Jy in cgs) absorbs the flux unit conversion (Level A; src: [D31-B15]).

## 5.11 Redshift–distance relations

### 5.11.1 Redshift–distance relations: Hubble law, cosmographic expansion

At low redshift the **Hubble law** v = H₀d applies with H₀ ≈ 70 km s⁻¹ Mpc⁻¹ (the value quoted per result; the Hubble tension of §2.13.1 gives local ~73 vs CMB ~67.4); at higher z the **cosmographic expansion** replaces it with the luminosity/angular-diameter/comoving distances computed from the Friedmann equations — D_L = (1+z)r(z), D_A = r(z)/(1+z), D_C = r(z), where r(z) = c∫₀^z dz′/H(z′) (Level A; src: [D31-B14]; the underlying cosmology → D33). The **distance–duality relation** D_L = (1+z)²D_A is a consistency test independent of cosmology (Level A; src: [D31-B14]).

**Worked example.** At z = 0.01, H₀ = 70: D_L ≈ cz/H₀ = 3e5×0.01/70 = 42.9 Mpc (low-z approximation). The exact ΛCDM value is ~44 Mpc — the ~3% difference shows where the linear Hubble law breaks down (Level A; src: [D31-B14]; arithmetic: cz = 299792×0.01 = 2998 km/s; /70 = 42.8 Mpc ✓; unit check: (km/s)/(km/s/Mpc) = Mpc ✓).

## 5.12 The 21-cm line

### 5.12.1 21-cm line: hyperfine transition, spin temperature, brightness temperature formula

Neutral hydrogen's ground state splits into hyperfine levels (singlet/triplet) separated by ΔE = 5.9 μeV corresponding to ν₀ = 1420.4 MHz (λ = 21.1 cm); the spontaneous decay time is ~11 Myr, so the line is collisionally/radiatively excited in the ISM (Level A; src: [D31-B09], [D31-B30]). The line intensity is governed by the **spin temperature** T_s, which couples the hyperfine populations to the kinetic temperature through collisions and to the radiation temperature through the 21-cm background itself (Level A; src: [D31-B09], [D31-B30]).

The **brightness temperature** T_b = T_s(1 − e^{−τ}) in the Rayleigh–Jeans limit; for optically thin emission T_b ≈ τT_s, and the column density is

N_HI = 1.823×10¹⁸ ∫ T_b dv   [cm⁻², T_b in K, v in km/s]

(Level A; src: [D31-B09], [D31-B15]).

**Worked example.** A Galactic HI cloud has T_b = 50 K over Δv = 20 km/s: N_HI = 1.823e18 × 50 × 20 = 1.82e21 cm⁻² — typical of a diffuse HI cloud; a damped Lyman-α system has N_HI ~ 10²⁰–10²¹ cm⁻², comparable (Level A; src: [D31-B09]; arithmetic: 1.823e18×1000 = 1.823e21 ✓; unit check: K·km/s × coefficient = cm⁻² ✓).

## 5.13 Nonthermal radiation processes

### 5.13.1 Synchrotron radiation: spectrum, spectral index, self-absorption, equipartition

Relativistic electrons spiraling in magnetic fields emit **synchrotron radiation**: a power-law electron distribution N(E) ∝ E^{−p} produces a power-law spectrum F_ν ∝ ν^{−α} with α = (p−1)/2; the characteristic frequency ν_c ≈ γ²ν_B with ν_B = eB/(2πm_e) ≈ 2.8 MHz/G × B (Level A; src: [D31-B01]). **Synchrotron self-absorption** flattens the spectrum below a turnover frequency where the source becomes optically thick; **equipartition** estimates magnetic field and particle energy by assuming equal energy in fields and relativistic particles — the standard tool for radio-source energetics (Level A; src: [D31-B01], [D31-B98]).

### 5.13.2 Inverse Compton scattering; synchrotron self-Compton; bremsstrahlung

**Inverse Compton (IC)** scattering up-scatters low-energy photons to high energies by relativistic electrons — the mechanism producing X-rays from radio lobes (synchrotron self-Compton, SSC) and γ-rays from blazars scattering external photon fields (external Compton, EC) (Level A; src: [D31-B01], [D31-B98]). **Bremsstrahlung** (free-free emission) produces thermal X-ray continuum from hot ionized gas — the dominant emission of galaxy clusters and supernova remnants (Level A; src: [D31-B01], [D31-B09]).

**Worked example.** A radio galaxy lobe has B = 10 μG = 1e-5 G, electron γ ~ 10⁴. ν_c ≈ γ²×2.8e6×B = 1e8×2.8e6×1e-5 = 2.8e9 Hz ≈ 3 GHz — the observed radio emission of lobes requires γ ~ 10⁴ electrons in ~10 μG fields (Level A; src: [D31-B01]; arithmetic: γ² = 1e8; ×2.8e6 = 2.8e14; ×1e-5 = 2.8e9 Hz ✓; unit check: Hz/G × G = Hz ✓). The cooling time t_cool ≈ 6πm_e c/(σ_T B² γ) ≈ 1.3e4/(B²γ) yr·(units): for B = 1e-5 G, γ = 1e4: t ~ 1.3e12/(1e-10×1e4)... the standard result is ~10⁷–10⁸ yr for lobe electrons — comparable to source ages, explaining the spectral steepening (Level B; src: [D31-B01]).

## 5.14 The Sunyaev–Zel'dovich effect

### 5.14.1 Sunyaev–Zel'dovich effect: thermal and kinetic SZ, Compton-y parameter

Hot electrons in galaxy clusters inverse-Compton scatter CMB photons, producing a **spectral distortion**: a decrement at low frequencies (Rayleigh–Jeans side) and increment at high frequencies (Wien side), with null at ~217 GHz (Level A; src: [D31-B177], [D31-B178]). The distortion amplitude is the **Compton-y parameter** y = (kT_e/m_e c²)σ_T ∫n_e dl — proportional to the integrated electron pressure along the line of sight, independent of redshift (the CMB photons are scattered, not dimmed by distance) (Level A; src: [D31-B177]). The **kinetic SZ** effect — the Doppler shift from the cluster's bulk motion — produces a temperature shift independent of frequency, a probe of cluster velocities (Level A; src: [D31-B177]).

**Worked example.** A massive cluster has T_e = 10⁸ K, ∫n_e dl = 10²¹ cm⁻² (typical). y = (kT_e/m_e c²)σ_T ∫n_e dl = (8.617e-5 eV/K×1e8 K / 511000 eV) × 6.65e-25 cm² × 1e21 cm⁻² = (8.617e3/5.11e5) × 6.65e-4 = 0.0169 × 6.65e-4 = 1.12e-5 — the canonical y ~ 10⁻⁵ for massive clusters (Level A; src: [D31-B177]; arithmetic: kT_e = 8.617 keV; /511 keV = 0.0169; σ_T×N_e = 6.65e-25×1e21 = 6.65e-4; product = 1.12e-5 ✓; unit check: dimensionless × cm² × cm⁻² = dimensionless ✓). The SZ decrement ΔT/T ≈ −2y ≈ −2.2e-5 → ΔT ≈ −60 μK at 150 GHz — detectable by SPT/ACT/Planck (Level A; src: [D31-B179], [D31-B178]).

## 5.15 Equation catalog

### 5.15.1 Equation catalog table (all governing equations, symbols, units, validity) + boundary equations deferred to D32–D35

The master equation catalog of this treatise, collected for reference (all Level A; full context in the cited sections):

| # | Equation | Symbols/units | Section | Validity |
|---|----------|---------------|---------|----------|
| E1 | F = L/(4πd²) | W m⁻², W, m | §1.3, §5.10 | Euclidean, isotropic, no absorption |
| E2 | m − M = 5 log₁₀(d/10 pc) | mag, pc | §4.6 | Euclidean distance modulus |
| E3 | F_bol = L_bol/(4πD_L²) | W m⁻², W, Mpc | §5.10 | Cosmological, D_L = (1+z)r |
| E4 | m − M = 5 log D_L + 25 | mag, Mpc | §5.10 | D_L in Mpc |
| E5 | m_AB = −2.5 log F_ν[Jy] + 8.90 | mag, Jy | §5.10 | AB system |
| E6 | B_ν(T) = 2hν³/c²/(e^{hν/kT}−1) | W m⁻² Hz⁻¹ sr⁻¹ | §5.9 | Blackbody |
| E7 | F = σT⁴ | W m⁻², K | §5.9 | Surface flux of blackbody |
| E8 | T_eq = [L(1−A)/(16πσd²)]^{1/4} | K, W, m | §5.9 | Radiative equilibrium, sphere |
| E9 | v² = GM(2/r − 1/a) | m²/s² | §5.2 | Kepler orbit, test particle |
| E10 | v_esc = √(2GM/r) | m/s | §5.2 | ε = 0 parabolic |
| E11 | P² = 4π²a³/(GM) | s², m | §5.1 | Kepler III, two-body |
| E12 | M = E − e sin E | rad | §5.3 | Kepler equation |
| E13 | r = a(1−e cos E) | m | §5.3 | Ellipse position |
| E14 | r_H = a(m/3M)^{1/3} | m | §5.5 | Hill sphere approx |
| E15 | d_Roche ≈ 2.44R_p(ρ_p/ρ_s)^{1/3} | m | §5.7 | Fluid Roche limit |
| E16 | Δv = GM/(Rc²)·c | km/s | §5.8 | Gravitational redshift |
| E17 | N_HI = 1.823e18 ∫T_b dv | cm⁻² | §5.12 | 21-cm optically thin |
| E18 | F_ν ∝ ν^{−α}, α=(p−1)/2 | Jy | §5.13 | Synchrotron power-law |
| E19 | y = (kT_e/m_ec²)σ_T∫n_e dl | dimensionless | §5.14 | Thermal SZ |
| E20 | v = H₀d | km/s, Mpc | §5.11 | Low-z Hubble law |
| E21 | r(z) = c∫dz′/H(z′) | Mpc | §5.11 | Comoving distance |
| E22 | D_L = (1+z)²D_A | Mpc | §5.11 | Distance duality |

**Boundary equations deferred**: stellar structure/evolution (Lane–Emden, nuclear burning rates) → D32; Friedmann equations, inflation, dark energy → D33; black-hole solutions, accretion disk equations, jet MHD → D34; gravitational-wave waveform equations → D35; MHD induction and kinetic equations → D36 (Level A; src: boundary rulings Part 1 §1.4).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        31 — Astrophysics
CURRENT DOCUMENT ID:   PHYS-D31
CURRENT PART:          5 (fundamental laws/principles/equations — COMPLETE)
CURRENT CHAPTER:       Ch. 5 (Part 5 complete)
COMPLETED SECTIONS:    Part 5 §5.1–5.15 complete: Kepler's laws +
                       Newtonian derivation + limits; orbital energy,
                       vis-viva, escape velocity; Kepler equation +
                       anomalies + Newton iteration; perturbation theory
                       (secular/periodic, Lagrange equations statement);
                       N-body methods (direct/tree/PM/symplectic → D42);
                       restricted 3-body (Jacobi, Lagrange points, Hill
                       sphere); resonances (Kirkwood gaps, overlap,
                       Kozai–Lidov, Tisserand); tides (locking, Roche);
                       GR corrections (redshift, time dilation, Mercury
                       precession); Planck/blackbody/RJ/Wien/Stefan–
                       Boltzmann; radiative equilibrium + T_eff + limb
                       darkening; F=L/4πD_L² + distance modulus; K-corr
                       + AB mag; Hubble law + cosmographic distances;
                       21-cm line + T_b + N_HI; synchrotron + IC + SSC
                       + bremsstrahlung; SZ effect + Compton-y; equation
                       catalog E1–E22 + boundary deferrals
SECTIONS IN PROGRESS:  none (Part 5 complete)
REMAINING SECTIONS:    Part 6 (§§6.1–6.9 frameworks), Part 7 (§§7.1–7.22
                       phenomena — the largest part), Parts 8–15
APPROXIMATE WORD COUNT: <wc -w result> of 80,000 target (cumulative
                       28,340 + this installment)
SOURCES CONSULTED:     [D31-B01], [D31-B02], [D31-B09], [D31-B14]–[D31-B16],
                       [D31-B22]–[D31-B24] mechanics; [D31-B177]–[D31-B179]
                       SZ; [D31-B30] 21-cm; [D31-B98] AGN jets; [D31-B267]
                       Galactic center; [D31-B352], [D31-B362],
                       [D31-B363] exoplanet dynamics; [D31-B198]–[D31-B205]
                       simulations; [D31-B427]–[D31-B435] SNe cosmology
EQUATIONS DOCUMENTED:  22-entry catalog E1–E22 (see table); key forms:
                       Kepler r(ν)=p/(1+e cos ν); v²=GM(2/r−1/a);
                       v_esc=√(2GM/r); P²=4π²a³/GM; M=E−e sin E;
                       r=a(1−e cos E); r_H=a(m/3M)^{1/3};
                       d_Roche=2.44R_p(ρ_p/ρ_s)^{1/3};
                       Δv=GM/(Rc²); T_eq=[L(1−A)/16πσd²]^{1/4};
                       F=σT⁴; B_ν Planck; N_HI=1.823e18∫T_b dv;
                       F_ν∝ν^{−(p−1)/2}; y=(kT_e/m_ec²)σ_T∫n_e dl;
                       v=H₀d; r(z)=c∫dz/H; D_L=(1+z)²D_A
FIGURES DOCUMENTED:    Equation catalog table E1–E22 (Part 5 §5.15)
IMPORTANT CONCEPTS ESTABLISHED: Kepler laws as two-body solution +
                       limits; vis-viva as master orbital relation;
                       Kepler equation + three anomalies; secular vs
                       periodic perturbations; N-body method taxonomy;
                       Jacobi integral + Lagrange points + Hill sphere;
                       resonance/Kozai/Tisserand dynamics; tidal locking
                       + Roche limit; GR corrections at working level;
                       blackbody + radiative equilibrium + limb
                       darkening; cosmological distance trinity;
                       21-cm spin temperature; synchrotron/IC/bremsstrahlung
                       nonthermal triad; SZ as redshift-independent
                       mass probe
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 6 §6.1 (Newtonian celestial
                       mechanics framework) through §6.9 (survey
                       methodology framework) per TOC plan
NEXT INSTALLMENT:      PHYS-D31-Inst-07.md — Part 6 §§6.1–6.9
                       (theoretical frameworks) per TOC plan
```
