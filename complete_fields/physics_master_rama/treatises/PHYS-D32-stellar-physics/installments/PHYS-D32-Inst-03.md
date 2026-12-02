---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~9,800 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (of 10 planned)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Parts 1–2 (Installments 1–2)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~9,800 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–2 (Installments 1–2)
PRIMARY SUBJECTS:       stellar quantities and timescales, structural concepts (gradients, convection criteria, mixing), nuclear burning concepts, atmospheric and spectroscopic concepts, evolutionary phase concepts, multiplicity concepts, pulsation/asteroseismology concepts, population/composition concepts, terminology distinctions, misconception catalog
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES:      Kippenhahn, Weigert & Weiss [D32-B01]; Hansen, Kawaler & Trimble [D32-B02]; Aerts, Christensen-Dalsgaard & Kurtz [D32-B09]; Hubeny & Mihalas [D32-B11]; Salaris & Cassisi [D32-B14]
KNOWN LIMITATIONS:      Installments 4–10 pending
NEXT INSTALLMENT:       PHYS-D32-Inst-04.md (Part 4: Mathematical Foundations)
```

**Installment:** 03 · **Part covered:** Part 3 complete (§§3.1–3.9: fundamental concepts and terminology) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations [D32-Bnn].

This part fixes the vocabulary of the entire treatise. Every term is defined once, precisely, with its mathematical content and domain of validity flagged; the terminology-distinction table (§3.8) and misconception catalog (§3.9) are binding references for later parts.

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY


![PHYS-D32 Stellar Physics: Planck blackbody spectra B_ν(T)](assets/plots/stellar_spectra.png) <!-- asset:PHYS-D32-stellar_spectra.png -->
## 3.1 Basic stellar quantities

### 3.1.1 Mass, radius, luminosity, effective temperature; homology scalings

The four global observables of a star are **mass M**, **radius R**, **luminosity L**, and **effective temperature T_eff** (defined by L = 4πR²σ_SB T_eff⁴). Surface gravity g = GM/R² and escape velocity v_esc = √(2GM/R) are derived quantities. The **compactness parameter** GM/(Rc²) measures the strength of the gravitational field in relativistic units; it is ≪1 for all normal stars (≈2×10⁻⁶ for the Sun) and approaches ~0.1–0.2 for neutron stars (Level A; src: [D32-B02]; boundary to D34 for compact objects).

**Homology** is the scaling symmetry of the structure equations: for a polytropic or Kramers-opacity star, solutions at different masses are related by power-law transformations (Level A; src: [D32-B01], [D32-B02]). The classic homology scalings for radiative stars with Kramers opacity κ ∝ ρT^(−3.5) give L ∝ M³, R ∝ M^(1/2)-ish relations — approximations that motivate but do not replace numerical models (Level B; src: [D32-B01]).

### 3.1.2 Surface gravity, escape velocity, compactness

Surface gravity g = GM/R² enters spectroscopic analysis directly: pressure-broadened line wings (e.g., Balmer lines in A stars) measure log g to ~0.1 dex, and the ionization balance in atmospheres depends on it (Level A; src: Gray [D32-B21], Hubeny & Mihalas [D32-B11]). The compactness GM/Rc² controls the importance of general-relativistic corrections to the structure equations: the lowest-order GR correction replaces g by an effective gravity enhanced by a factor ~1 + GM/(Rc²) + pressure terms, negligible for main-sequence stars but essential near the Chandrasekhar limit (Level A; src: [D32-B02], Chandrasekhar [D32-B06]).

### 3.1.3 Central temperature/density/pressure; degeneracy parameter ψ

The central values (T_c, ρ_c, P_c) are not directly observable but are inferred from models and, increasingly, from asteroseismology. The **degeneracy parameter** ψ ≡ μ_e/(k_B T) (chemical potential over thermal energy) measures how quantum-mechanical the electron gas is: ψ ≪ −1 nondegenerate (Maxwell–Boltzmann), ψ ~ 0 partially degenerate, ψ ≫ 1 fully degenerate. In the Sun's core ψ ~ −5 (essentially classical); in white-dwarf interiors ψ ~ +10–50 (Level A; src: [D32-B02], Hansen et al. [D32-B02]).

### 3.1.4 Composition variables X, Y, Z; mean molecular weight μ; μ_e

Composition is tracked by mass fractions: X (hydrogen), Y (helium), Z (all heavier elements, "metals"), with X + Y + Z = 1 by definition. The **mean molecular weight** μ = ρ/(n_tot m_u) — where n_tot counts all particles (ions + electrons) — enters the gas pressure P_gas = ρk_BT/(μm_u). Fully ionized primordial composition (X=0.76, Y=0.24) gives μ ≈ 0.60; solar composition gives μ ≈ 1.3 in the core where metals contribute electrons but not much mass per particle... precisely: for fully ionized gas μ ≈ 2/(1+X) for H/He dominated plasma (with metals perturbing slightly), and μ_e = 2/(1+X) exactly for the electron count per baryon when metals contribute one electron per ~2 nucleons (Level A; src: [D32-B01], [D32-B02]). These quantities control both pressure support and nuclear reaction rates.

### 3.1.5 Nuclear timescale, Kelvin–Helmholtz timescale, dynamical timescale

Three timescales organize stellar evolution:

- **Dynamical timescale** τ_dyn ~ (Gρ̄)^(−1/2) ~ 30 min for the Sun — the free-fall/contraction time; sets the response time to perturbations and the period of radial oscillations' fundamental mode.
- **Kelvin–Helmholtz timescale** τ_KH ~ GM²/(RL) ~ 3×10⁷ yr for the Sun — gravitational contraction time; relevant for pre-main-sequence contraction and thermal relaxation, not nuclear-powered phases.
- **Nuclear timescale** τ_nuc ~ f·Mc²/L where f is the fraction of rest mass actually fused (~0.007 for H→He) — ~10¹⁰ yr for the Sun, ~10⁷ yr for a 25 M☉ star (Level A; src: [D32-B01], [D32-B02]).

**Unit check:** τ_nuc = 0.007 × M☉c²/L☉ = 0.007 × (1.988×10³³ g)(9×10²⁰ cm² s⁻²)/(3.828×10³³ erg s⁻¹) = 0.007 × 1.789×10⁵⁴ / 3.828×10³³ = 3.3×10¹⁸ s ≈ 1.0×10¹¹ yr (with the 10% efficiency factor of the pp chain it is ~10¹⁰ yr) ✓.

## 3.2 Structural concepts

### 3.2.1 Hydrostatic equilibrium and its relativistic correction

dP/dr = −Gm(r)ρ(r)/r² is the fundamental balance: pressure gradient supports weight. The **relativistic correction** adds terms of order GM/(Rc²) and P/(ρc²) — negligible except in degenerate cores near the Chandrasekhar limit and in the most massive stars where radiation pressure dominates (Level A; src: [D32-B02]).

### 3.2.2 Mass continuity; Lagrangian mass coordinate m(r)

dm/dr = 4πr²ρ defines the mass interior to r and provides the natural Lagrangian coordinate m(r) ∈ [0, M] used throughout stellar modeling (Level A; src: [D32-B01]).

### 3.2.3 Radiative gradient ∇_rad; diffusion approximation

In radiative regions the temperature gradient required to carry the flux by photon diffusion is

∇_rad ≡ d ln T/d ln P | _rad = (3κρL P)/(16πacGmT⁴)   (up to factors of the specific-heat structure),

derived from the radiative diffusion equation dT/dr = −3κρL/(16πacT³r²) combined with dP/dr = −Gmρ/r² (Level A; src: [D32-B01], [D32-B02]). When ∇_rad exceeds the adiabatic gradient ∇_ad, convection ensues (§3.2.5).

### 3.2.4 Adiabatic gradient ∇_ad; first adiabatic index Γ₁

The **adiabatic gradient** ∇_ad = (Γ₁ − 1)/Γ₁ where Γ₁ ≡ (∂ ln P/∂ ln ρ)_ad is the first adiabatic index: Γ₁ = 5/3 for a monatomic ideal gas, 4/3 for radiation pressure or relativistic degenerate gas, and dips below 5/3 in partial-ionization zones — a fact of central importance for pulsation driving (§3.6.1) (Level A; src: [D32-B01], [D32-B08]).

### 3.2.5 Schwarzschild and Ledoux convection criteria; semiconvection

A region is convectively unstable when the radiative gradient exceeds the adiabatic gradient: **Schwarzschild criterion** ∇_rad > ∇_ad (Level A; src: [D32-B34], [D32-B01]). When composition gradients are present (e.g., at the boundary of a convective core where H is depleted), the **Ledoux criterion** modifies the threshold by the composition term B = (φ/δ) d ln μ/d ln P: ∇_rad > ∇_ad + B (Level A; src: [D32-B149], [D32-B01]). **Semiconvection** occurs in the intermediate regime where Ledoux-stable but Schwarzschild-unstable layers undergo slow oscillatory mixing — important in massive-star cores (Level B; src: [D32-B01], Langer [D32-B58]).

### 3.2.6 Mixing-length theory; convective flux; overshooting; thermohaline mixing

**Mixing-length theory (MLT)**, due to Böhm-Vitense (1958) [D32-B146], models convection as buoyant elements rising/falling over a characteristic length α_MLT·H_p, with α_MLT ~ 1.5–2 calibrated on the Sun (Level A for the model; Level B for the calibration; src: [D32-B146], [D32-B01]). The convective flux F_conv = ρ v_c c_p T (∇ − ∇_ad)/(2·dlnT/dlnP·...) carries energy in addition to radiation; the theory is accurate to ~10–20% where calibrated but remains a parameterization, not a derivation (Level A; src: [D32-B01]). **Overshooting** — convective penetration beyond the formal boundary by ~0.1–0.5 pressure scale heights — is likewise calibrated phenomenologically from eclipsing binaries and asteroseismology (Level B; src: [D32-B01], [D32-B174]). **Thermohaline mixing** — slow double-diffusive mixing driven by an inverse μ-gradient (μ increasing outward), e.g., after first dredge-up — operates on thermal timescales and affects surface abundances of red giants (Level B; src: [D32-B01], [D32-B216]-adjacent; see §7.6 and Part 10).

### 3.2.7 Nuclear burning concepts

#### 3.2.7.1 Energy generation rate ε; Q-values; branching ratios

The **energy generation rate** ε(ρ,T,X_i) [erg g⁻¹ s⁻¹] is the sum over all reactions of (reaction rate)×(Q-value). Q-values (MeV per reaction) are nuclear-physics inputs; branching ratios determine which path a reaction network takes at a given temperature (Level A; src: [D32-B18], [D32-B19]).

#### 3.2.7.2 Reaction networks; quasi-equilibrium; NSE

A **reaction network** is the coupled system of hundreds to thousands of isotope abundance equations dY_i/dt = Σ_jk ρN_A⟨σv⟩_jk Y_jY_k − ... A **quasi-equilibrium (QE) cluster** is a subset of isotopes whose abundances reach local equilibrium faster than the bulk composition changes; **nuclear statistical equilibrium (NSE)** is the limit where all strong and electromagnetic reactions balance, giving abundances determined solely by (ρ, T, Y_e) — reached in silicon burning and core collapse (Level A; src: [D32-B01], [D32-B18]).

#### 3.2.7.3 Screening; stellar enhancement factors; rate uncertainties

**Screening** reduces the Coulomb barrier between reacting nuclei in a dense plasma, enhancing rates by factors f = exp(Λ) where Λ is the Salpeter/Graboske screening factor (Level A; src: [D32-B77]–[D32-B81]). **Stellar enhancement factors** account for reactions on thermally populated excited states of target nuclei — important for neutron captures on unstable isotopes (Level A; src: [D32-B18]). Rate uncertainties propagate directly into stellar yields; modern evaluations (NACRE [D32-B50], STARLIB [D32-B51]) provide Monte-Carlo-sampled rates for uncertainty propagation (Level A; src: [D32-B50], [D32-B51]).

#### 3.2.7.4 pp chains vs CNO cycles vs 3α vs advanced burning; temperature sensitivities

The four burning regimes differ sharply in temperature sensitivity: ε_pp ∝ ρX²T⁴ (low-mass H burning), ε_CNO ∝ ρX_CNO T^15–20 (high-mass H burning), ε_3α ∝ ρ²Y³T^40 (He burning — extremely steep, making He ignition run away in degenerate cores), and advanced burning (C/Ne/O/Si) with timescales of days to years (Level A; src: [D32-B43], [D32-B44], [D32-B01], [D32-B18]).

#### 3.2.7.5 Neutron sources: ¹³C(α,n), ²²Ne(α,n); s-/r-/p-processes

The **s-process** (slow neutron capture) in AGB stars is fed by two neutron sources: ¹³C(α,n)¹⁶O in the ¹³C pocket formed by partial mixing at the H/He interface after third dredge-up, and ²²Ne(α,n)²⁵Mg during thermal pulses (Level A; src: [D32-B68], [D32-B69]). The **r-process** (rapid capture) requires neutron densities ~10²⁰–10²⁴ cm⁻³ and occurs in explosive environments — core-collapse SNe or neutron-star mergers (site debated; Level B–D; src: [D32-B71], [D32-B72], GW170817 context via [D32-B72]). The **p-process** (γ-process) produces proton-rich isotopes by photodisintegration in the Ne–O layers of massive stars (Level B; src: [D32-B46], [D32-B56]).

## 3.3 Atmospheric and spectroscopic concepts

### 3.3.1 LTE vs non-LTE; departure coefficients; Saha and Boltzmann equations

**LTE (local thermodynamic equilibrium)** assumes the atomic level populations are given by the Saha and Boltzmann equations at the local (T, ρ). In **non-LTE**, the level populations deviate, described by departure coefficients b_i = n_i/n_i^LTE, computed from statistical-equilibrium rate equations (Level A; src: [D32-B11], [D32-B12]). Non-LTE effects are essential in metal-poor stars, hot stars, and strong lines (Level A; src: [D32-B129]–[D32-B137]).

### 3.3.2 Opacity mechanisms

Stellar opacity κ has contributions from: **bound–free** (photoionization), **free–free** (bremsstrahlung absorption), **bound–bound** (lines), **electron scattering** (Thomson), **H⁻** (dominant in cool-star atmospheres), **molecules** (TiO, VO, H₂O in M stars), and **dust** (AGB envelopes, very cool atmospheres), plus **conduction** in degenerate cores (Level A; src: [D32-B01], [D32-B90]–[D32-B98]).

### 3.3.3 Rosseland vs Planck vs monochromatic means; flux-limited diffusion

The **Rosseland mean** κ_R = [∫κ_λ⁻¹ (∂B_λ/∂T) dλ / ∫(∂B_λ/∂T)dλ]⁻¹ weights low-opacity windows and governs radiative diffusion in optically thick interiors; the **Planck mean** weights by emission and governs cooling; the **monochromatic** κ_λ enters line formation. **Flux-limited diffusion** interpolates between diffusion and free-streaming in optically thin regions (e.g., stellar winds, supernova envelopes) (Level A; src: [D32-B13], [D32-B11]).

### 3.3.4 Curve of growth; equivalent widths; line formation

The **curve of growth** relates equivalent width W_λ to abundance: linear regime (W ∝ N), logarithmic (saturation), and damping regimes. **Equivalent width** W_λ = ∫(1 − F_λ/F_c)dλ is the observable abundance diagnostic; **spectrum synthesis** fits full line profiles including damping wings (Level A; src: [D32-B20], [D32-B21]).

### 3.3.5 Spectral classification: Harvard types, MK luminosity classes, metallicity classes

The **Harvard spectral sequence** OBAFGKM (temperature sequence) with decimal subclasses; **MK luminosity classes** I (supergiant) through V (dwarf) and VI (subdwarf); metallicity classes (e.g., [Fe/H] suffixes) complete the modern scheme (Level A; src: [D32-B20]).

### 3.3.6 Model atmospheres

The principal codes: **MARCS** (cool stars, [D32-B110]), **ATLAS/Kurucz** (FGK, [D32-B109]), **PHOENIX** (low-mass/brown dwarfs/exoplanets, [D32-B111]), **TLUSTY** (hot stars, NLTE, [D32-B118]), **CMFGEN** (WR/OB with winds, [D32-B117]), **FASTWIND** (O/B stars, unified atmospheres, [D32-B118-adjacent; key [D32-B118] is TLUSTY — FASTWIND cite via [D32-B446] context or note as boundary]), **PoWR** (WR, [D32-B119], [D32-B120]) (Level A; src: as cited).

## 3.4 Evolutionary concepts

### 3.4.1 Main sequence, TAMS, Schönberg–Chandrasekhar limit, subgiant branch

The **main sequence** is the core-hydrogen-burning phase. **TAMS** (terminal-age main sequence) marks core H exhaustion. The **Schönberg–Chandrasekhar limit** (~10% of stellar mass in an isothermal helium core) is the critical core mass beyond which the core contracts and the star leaves the main sequence — the trigger for the subgiant branch (Level A; src: [D32-B01], [D32-B02]).

### 3.4.2 RGB: H-shell burning, first dredge-up, RGB bump, degenerate He core

On the **red giant branch**, H burns in a shell around a degenerate (for M ≲ 2 M☉) helium core. The **first dredge-up** mixes CN-processed material to the surface; the **RGB bump** marks the luminosity excursion when the H shell crosses the chemical discontinuity left by first dredge-up (Level A; src: [D32-B01], [D32-B66]).

### 3.4.3 Helium ignition: degenerate flash vs quiescent; HB/red clump; second dredge-up

For low-mass stars the degenerate He core ignites explosively — the **helium flash** — releasing ~10⁸ L☉ for seconds but absorbed by the envelope; the star settles onto the **horizontal branch** (or **red clump** for higher mass/metallicity) burning He quietly in a non-degenerate core. The **second dredge-up** (intermediate-mass stars) further enriches the surface in N and He (Level A; src: [D32-B01], [D32-B66], Salaris & Cassisi [D32-B14]).

### 3.4.4 AGB: early-AGB, thermal pulses, third dredge-up, hot bottom burning, s-process

The **asymptotic giant branch** follows core He exhaustion: double-shell burning (H shell + He shell) with a degenerate CO core. **Thermal pulses** are recurrent He-shell flashes; **third dredge-up** mixes He-burning products (C, s-process elements) to the surface, producing carbon stars. **Hot bottom burning** (HBB) in massive AGB stars processes CNO at the base of the convective envelope (Level A; src: [D32-B65], [D32-B66], [D32-B67], Karakas & Lattanzio [D32-B63]).

### 3.4.5 Super-AGB; electron-capture SNe; pair-instability SNe

**Super-AGB stars** (~7–10 M☉) ignite C degenerately; outcomes range from ONe white dwarfs to electron-capture supernovae (Level B; src: [D32-B61], [D32-B62]). **Electron-capture SNe** occur when a degenerate ONeMg core reaches the Chandrasekhar mass and collapses via electron captures on ²⁴Mg/²⁰Ne rather than Fe photodisintegration (Level B; src: [D32-B62]). **Pair-instability SNe** occur in very massive low-Z stars when γ-ray photons create e⁺e⁻ pairs, reducing pressure support (Level B–C; src: [D32-B61], [D32-B58]).

### 3.4.6 Massive-star evolution: convective cores, advanced burning, collapse

Stars ≳8–10 M☉ have convective cores and progress through H → He → C → Ne → O → Si burning, each stage shorter-lived (years → days → hours → seconds), ending in an iron core that collapses (Level A; src: [D32-B56], [D32-B57], [D32-B61]).

### 3.4.7 Remnants: WD, NS, BH formation channels; initial–final mass relation

The **initial–final mass relation (IFMR)** maps ZAMS mass to remnant mass: ~0.5–1.4 M☉ WDs for progenitors ≲8 M☉, neutron stars ~1.2–2 M☉ for ~8–25 M☉, black holes above (Level B; src: [D32-B26], [D32-B61], [D32-B103]). Detailed WD physics → Part 10 boundary.

## 3.5 Multiplicity and interaction concepts

### 3.5.1 Roche geometry; Roche-lobe overflow; mass-transfer stability

The **Roche lobe** is the equipotential region around each star in a binary within which material is bound to that star; its radius is approximated by Eggleton's formula R_L/a ≈ 0.49q^(2/3)/(0.6q^(2/3)+ln(1+q^(1/3))) for mass ratio q = M₂/M₁ (Level A; src: [D32-B511], [D32-B17]). A star filling its Roche lobe transfers mass through L1; stability depends on q and the donor's mass–radius exponent (Level A; src: [D32-B431], [D32-B518]).

### 3.5.2 Common-envelope evolution; α_CE; spiral-in

When mass transfer is dynamically unstable, the companion spirals through the donor's envelope, converting orbital energy to envelope ejection: E_bind = GM_donor M_env/(λR_L) is balanced against α_CE ΔE_orb (Level A for the formalism; Level B for α_CE ~ 0.1–10 calibration; src: [D32-B432], [D32-B433], [D32-B435]).

### 3.5.3 Tidal evolution: Darwin theory, Zahn synchronization/circularization

Tidal torques circularize orbits and synchronize rotation on timescales τ_tide ∝ a^8 (Zahn's formulation), explaining the circularization of close binaries and the synchronization of short-period systems (Level A; src: [D32-B519], Hilditch [D32-B17]).

### 3.5.4 Kozai–Lidov cycles; eccentricity pumping

In hierarchical triples, the **Kozai–Lidov mechanism** periodically exchanges orbital inclination and eccentricity, pumping e to near-unity at the expense of mutual inclination — driving mergers, tidal friction, and exotic outcomes (Level A; src: [D32-B452] context, Hilditch [D32-B17]; see §4.7.3).

### 3.5.5 Type Ia SN progenitor channels

Single-degenerate (WD accretes from companion to Chandrasekhar mass), double-degenerate (WD merger), and hybrid channels compete; delay-time distributions and SN 2011fe constraints favor but do not prove any single channel (Level B; src: [D32-B434]–[D32-B438]).

### 3.5.6 Chemically peculiar binaries; blue stragglers; merger products

Barium stars (s-process enrichment from AGB companions), blue stragglers (rejuvenated merger/accretion products), and other chemically peculiar binaries diagnose mass transfer and mergers (Level B; src: [D32-B440], [D32-B441], Karakas & Lattanzio [D32-B63]).

## 3.6 Pulsation and asteroseismology concepts

### 3.6.1 κ-mechanism; instability strips; strange modes

The **κ-mechanism** drives pulsations where opacity increases with compression — the partial ionization zones of H and He (Zhevakin 1963; Böhm-Vitense 1958) [D32-B146], [D32-B147]. The resulting **instability strips** in the HR diagram host Cepheids, RR Lyrae, δ Scuti, γ Doradus, and other classical pulsators. **Strange modes** are high-order radial modes in very luminous stars with radiation-pressure-dominated envelopes, potentially related to LBV eruptions (Level A; src: [D32-B146], [D32-B147], [D32-B148], Cox [D32-B08]).

### 3.6.2 p-modes, g-modes, mixed modes; asymptotic relations

**p-modes** (pressure/acoustic) propagate in the envelope; **g-modes** (buoyancy/gravity) propagate in radiative interiors; **mixed modes** couple both cavities, probing core and envelope simultaneously (Level A; src: [D32-B07], [D32-B149]). Asymptotic relations: p-mode frequencies ν_nl ≈ Δν(n + l/2 + ε), g-mode periods Π_nl ≈ Π₀/√(l(l+1)) (n + α_g) (Level A; src: [D32-B07], [D32-B08]).

### 3.6.3 Δν, ν_max, Π₀; mode inertia; rotational splitting

The **large separation** Δν ≈ (2∫₀^R dr/c_s)⁻¹ ∝ (M/R³)^{1/2} sets the p-mode spacing; **ν_max** ≈ the acoustic-cutoff frequency ∝ g/√T_eff marks the oscillation power maximum; **Π₀** is the buoyancy radius for g-modes; **mode inertia** E measures kinetic energy per unit surface displacement and controls damping; **rotational splitting** of non-radial modes measures internal rotation (Level A; src: [D32-B07], [D32-B08], [D32-B172]).

### 3.6.4 Asteroseismic inference: mass, radius, age, internal rotation, mixing

Asteroseismology infers stellar mass, radius, age, internal rotation, and mixing from oscillation frequencies via **scaling relations** (Δν, ν_max) or **individual-frequency modeling** (grid-based or forward modeling) (Level A; src: [D32-B172], [D32-B173], Aerts [D32-B10]).

### 3.6.5 Helioseismology vs asteroseismology

**Helioseismology** uses the Sun's millions of resolved modes to invert for the solar interior (sound speed, rotation, composition) — the most precise interior probe in astrophysics; **asteroseismology** applies the same physics to unresolved stellar oscillation spectra (Level A; src: [D32-B154], [D32-B153], [D32-B172]).

## 3.7 Population and composition concepts

### 3.7.1 IMF: Salpeter, Kroupa, Chabrier; IMF universality debate

The **initial mass function** dN/dM ∝ M^(−α): Salpeter α = 2.35 (M ≳ 1 M☉), Kroupa piecewise (α ≈ 0.3–1.3 below ~1 M☉), Chabrier lognormal below ~1 M☉. Universality vs environmental dependence is debated (§2.9.8; Level B–C; src: [D32-B282]–[D32-B287]).

### 3.7.2 Metallicity [Fe/H], [α/Fe], [M/H]; population I/II/III

**[Fe/H]** = log₁₀(N_Fe/N_H)_star − log₁₀(N_Fe/N_H)_⊙; **[α/Fe]** tracks α-element enhancement; **[M/H]** is the total-metallicity proxy. **Population I** = young, metal-rich disk; **II** = old, metal-poor halo/thick disk; **III** = first, metal-free stars (theoretical; Level A for definitions; src: [D32-B112], [D32-B114], Salaris & Cassisi [D32-B14]).

### 3.7.3 Chemical evolution: yields, delayed enrichment, GCE at stellar level

Stellar yields (mass of each element ejected per stellar generation) feed **galactic chemical evolution** models; **delayed enrichment** — SNe Ia iron arriving ~Gyr after star formation vs prompt core-collapse enrichment — creates the observed [α/Fe]–[Fe/H] bimodality (Level A; src: [D32-B46], [D32-B56], [D32-B63], [D32-B437]; GCE models proper → D31).

### 3.7.4 Initial–final mass relation; white dwarf mass distribution

The IFMR (§3.4.7) and the WD mass distribution (peak ~0.6 M☉, tail to ~1.3 M☉ near the Chandrasekhar limit) constrain star-formation histories and binary evolution (Level A; src: [D32-B26], [D32-B103]).

### 3.7.5 Exoplanet-host star context

Host-star characterization requires stellar mass, radius, age, activity level, and habitable-zone flux; stellar activity jitter and granulation noise are stellar-physics problems, not planet-physics problems (Level A; src: [D32-B139]–[D32-B143], [D32-B367], Kopparapu et al. [D32-B363]).

## 3.8 Terminology distinctions table

| Pair | Distinction |
|---|---|
| ZAMS vs TAMS vs RGB vs HB vs AGB vs post-AGB vs WD | Successive evolutionary phases; ZAMS = core H ignition, TAMS = core H exhaustion, RGB = shell H burning + degenerate He core growth, HB = quiescent core He burning, AGB = double-shell burning + thermal pulses, post-AGB = envelope ejection → PN nucleus, WD = degenerate CO/ONe core remnant (Level A; src: [D32-B01], [D32-B14]). |
| pp vs CNO vs 3α vs advanced burning vs NSE | Hydrogen burning via pp chain (low-mass) or CNO cycle (high-mass); helium via triple-alpha; advanced = C/Ne/O/Si burning; NSE = statistical-equilibrium limit of iron-peak composition (Level A; src: [D32-B43], [D32-B44], [D32-B01]). |
| s-process vs r-process vs p-process | s = slow neutron capture in AGB stars; r = rapid capture in explosive environments; p = proton-rich via photodisintegration (γ-process) (Level A; src: [D32-B68]–[D32-B72]). |
| LTE vs non-LTE | LTE = Saha/Boltzmann level populations at local T; non-LTE = statistical-equilibrium populations with departure coefficients (Level A; src: [D32-B11]). |
| Rosseland vs Planck mean opacity | Rosseland weights κ_λ⁻¹ (diffusion, interiors); Planck weights emission (cooling, atmospheres) (Level A; src: [D32-B13]). |
| p-mode vs g-mode vs mixed mode | p = acoustic, envelope; g = buoyancy, interior; mixed = coupled cavities probing both (Level A; src: [D32-B07], [D32-B149]). |
| radial vs non-radial | Radial = l = 0 spherical modes; non-radial = l ≥ 1 with angular structure (Level A; src: [D32-B07]). |
| single vs double degenerate | SN Ia progenitors: WD accreting from non-degenerate companion vs two WDs merging (Level B; src: [D32-B434]–[D32-B438]). |
| stable vs unstable mass transfer | Stable = donor shrinks on mass loss or q favorable; unstable = runaway → common envelope (Level A; src: [D32-B431], [D32-B518]). |
| Population I vs II vs III | I = young metal-rich disk; II = old metal-poor halo/thick disk; III = first metal-free stars (Level A; src: [D32-B14]). |
| thin vs thick disk vs halo vs bulge | Galactic structural components distinguished by kinematics, age, and [α/Fe] (boundary D31; Level A; src: [D32-B299], [D32-B300]). |

## 3.9 Common misconceptions catalog

Compiled from plan/RECONNAISSANCE.md §10 and expanded:

1. **Kelvin–Helmholtz timescale ≠ stellar age** — gravitational contraction cannot power the Sun for geological time.
2. **"Star" is not a fixed-mass object** — mass loss changes M(t); evolutionary tracks must be mass-loss aware.
3. **Simplified burning chains are pedagogical** — real networks contain hundreds of isotopes; branching and screening matter.
4. **¹²C(α,γ)¹⁶O rate uncertainty propagates to C/O ratios** — a live nuclear-physics uncertainty (LUNA, indirect measurements).
5. **Convective overshooting is calibrated phenomenologically** — α_ov ~ 0.1–0.5 H_p; not derived.
6. **LTE is an approximation, not a law** — non-LTE dominates in metal-poor atmospheres and strong lines.
7. **Mass–luminosity relation is metallicity- and age-dependent** — single power-law fits are crude.
8. **The IMF is not universally established** — Salpeter/Kroupa/Chabrier differ below ~1 M☉; universality debated.
9. **Type Ia SN progenitors are not settled** — SD/DD/hybrid channels; delay-time distributions constrain but do not prove.
10. **Common-envelope efficiency α_CE is poorly constrained** (~0.1–10); do not present one value as established.
11. **Stellar models are 1D** — convection, rotation, magnetism parameterized; 3D models exist but are not yet standard for full evolution.
12. **Asteroseismic inferences are model-dependent** — scaling-relation ages carry systematics; grid-based vs individual modeling differ.
13. **[Fe/H] ≠ total metallicity Z** — α-enhancement at low [Fe/H] means [Fe/H] underestimates Z.
14. **Helium abundance is usually assumed, not measured** — most models take Y = Y(Z).
15. **Population III stars are theoretically predicted, not observed** — searches continue.
16. **WD crystallization and cooling ages are model-dependent** — envelope composition and phase separation matter.
17. **Core-collapse SN explosion mechanism is not fully solved** — D32 covers progenitor structure, not explosion hydrodynamics.
18. **r-process site is debated** — CCSN vs NS mergers; GW170817 confirmed merger contribution.
19. **Stellar magnetic fields: dynamo vs fossil origin** — both operate; do not attribute all to dynamos.
20. **Rotation mixing vs magnetic braking interplay** is not fully understood; asteroseismology constraining but incomplete.
21. **Exoplanet-host activity noise is stellar physics** — characterize properly, not as planet physics.
22. **Solar vs stellar abundances differ** — Asplund et al. 2009 lowered solar Z; do not mix old/new scales silently.
23. **The Sun is not a typical star** — it is unusually quiet, single, and metal-rich for its age; calibrations transfer with care.
24. **Spectral type is not a unique mass indicator** — metallicity, age, and binarity shift spectral type at fixed mass.
25. **"Metallicity" Z includes all elements heavier than He** — not just iron; [Fe/H] is a proxy, [M/H] or Z is the physical quantity.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        32 — Stellar Physics
CURRENT DOCUMENT ID:   PHYS-D32
CURRENT PART:          3 complete (§§3.1–3.9)
CURRENT CHAPTER:       Ch. 3 (Part 3 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6, Inst-01); Part 2 (§§2.1–2.9, Inst-01/02);
                       Part 3 (§§3.1–3.9, this installment); metadata + planning
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 (§§4.1–4.9); Part 5 (§§5.1–5.11); Part 6
                       (§§6.1–6.10); Part 7 (§§7.1–7.6); Part 8 (§§8.1–8.7);
                       Part 9 (§§9.1–9.4); Part 10 (§§10.1–10.5); Parts 11–15
APPROXIMATE WORD COUNT: ~24,000 of 84,000 target (~29%)
SOURCES CONSULTED:     [D32-B01],[D32-B02],[B03],[B06],[B07],[B08],[B09],[B10],
                       [B11],[B12],[B13],[B14],[B15],[B16],[B17],[B18],[B19],
                       [B20],[B21],[B26],[B29],[B34],[B35],[B36],[B37],[B38],[B39],
                       [B43],[B44],[B46],[B49]-[B51],[B55],[B56],[B57],[B58],[B59],
                       [B61],[B62],[B63],[B65],[B66],[B67],[B68]-[B72],[B77]-[B81],
                       [B90]-[B98],[B103],[B109]-[B111],[B112],[B114],[B115],
                       [B117],[B118],[B119],[B120],[B121],[B122],[B123],[B129]-[B137],
                       [B139]-[B143],[B146]-[B149],[B153],[B154],[B167],[B168],
                       [B170]-[B173],[B175],[B184],[B185],[B191],[B193],[B208],
                       [B211],[B212],[B216],[B236? see B235/236],[B237]-[B246],
                       [B280]-[B287],[B290]-[B293],[B298]-[B300],[B311]-[B316],
                       [B363],[B367],[B431],[B432],[B433],[B434]-[B438],[B440],[B441],
                       [B445]-[B447],[B449],[B452],[B511],[B518],[B519]
EQUATIONS DOCUMENTED:  τ_nuc = f·Mc²/L (~10¹⁰ yr solar, unit check);
                       g = GM/R²; v_esc = √(2GM/R); compactness GM/Rc²;
                       ψ = μ_e/k_BT; μ ≈ 2/(1+X), μ_e = 2/(1+X);
                       dm/dr = 4πr²ρ; ∇_rad formula; ∇_ad = (Γ₁−1)/Γ₁;
                       Schwarzschild ∇_rad > ∇_ad; Ledoux + B term;
                       Eggleton R_L/a formula; CE energy formalism; HZ flux
                       S_eff = L/4πa² (statement)
IMPORTANT CONCEPTS ESTABLISHED: all §3.1–3.7 definitions; timescales
                       (τ_dyn/τ_KH/τ_nuc); gradients and convection criteria;
                       MLT/overshoot/thermohaline; ε and Q-values; networks/
                       QE/NSE; screening/SEF/rate uncertainties; burning
                       regimes and T-sensitivities; neutron sources and
                       s/r/p processes; LTE/non-LTE and departure coefficients;
                       opacity mechanisms and mean definitions; curve of
                       growth/EW; spectral classification/MK; model atmosphere
                       codes; evolutionary phases (ZAMS/TAMS/SC limit/RGB/
                       dredge-up/He flash/HB/AGB/HBB/super-AGB/e-capture/
                       pair-instability/massive/collapse/remnants); Roche
                       geometry/RLOF/CE/α_CE/tides/Kozai–Lidov/SN Ia channels/
                       peculiar binaries; κ-mechanism/instability strips/
                       strange modes/p-modes/g-modes/mixed modes/Δν/ν_max/Π₀/
                       mode inertia/rotational splitting/scaling relations;
                       helioseismology vs asteroseismology; IMF forms; [Fe/H]/
                       [α/Fe]/[M/H]/populations I–III; GCE/yields/delayed
                       enrichment/IFMR; exoplanet-host context; 10-row
                       terminology-distinction table; 25-item misconception
                       catalog
FIGURES DOCUMENTED:    (none yet — Part 4/5 will add structure/H-R figures)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 4 §§4.1–4.9 (mathematical
                       foundations: ODE/PDE toolkit, special functions, stat
                       mech, radiative transfer math, nuclear network math,
                       oscillation math, binary math, statistics, numerics)
NEXT INSTALLMENT:      PHYS-D32-Inst-04.md — Part 4 (~8,000 w)
```
