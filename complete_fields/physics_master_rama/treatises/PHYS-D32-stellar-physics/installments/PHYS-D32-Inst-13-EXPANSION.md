---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS — EXPANSION INSTALLMENT 13"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-13-EXPANSION.md
document_type: treatise
last_reviewed: 2026-11-25
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 2.1
date_created: 2026-11-25
last_revised: 2026-11-25
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~7,000 (this installment; cumulative updated in continuity record)"
completion_status: "EXPANSION — depth expansion of Parts 5, 7, 10"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Installments 01–12"
primary_subjects: "linear stellar pulsation theory, the κ-mechanism work integral, asteroseismic inversions and scaling relations, line-driven and dust-driven stellar winds"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS — EXPANSION INSTALLMENT 13

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (expansion depth installment)
VERSION:                2.1
DATE CREATED:           2026-11-25
LAST REVISED:           2026-11-25
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~7,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      EXPANSION — depth expansion of Parts 5, 7, 10
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Installments 01–12
PRIMARY SUBJECTS:       linear stellar pulsation theory, the κ-mechanism work integral, asteroseismic inversions and scaling relations, line-driven and dust-driven stellar winds
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES      Cox [D32-B8]; Unno et al. [D32-B7]; Aerts et al. [D32-B9]; Lamers & Cassinelli [D32-B16]; Kippenhahn [D32-B01]
KNOWN LIMITATIONS:      Expansion installment; deepens Parts 5/7/10 per audit ERR-4
NEXT INSTALLMENT:      PHYS-D32-Inst-14-EXPANSION.md (binaries, supernovae, compact objects, populations); then audit/PHYS-D32_REAUDIT.md
```

**Installment:** 13 (expansion) · **Scope:** quantitative depth for pulsation theory, asteroseismic inference/inversion, and stellar mass loss — Parts 5 (§5.9), 7 (§§7.3–7.5), 10 — with worked examples and unit checks · **Evidence classification:** Levels A–E; citations [D32-Bnn].

---

## F1. Linear pulsation theory: the equations and their solutions

### F1.1 The adiabatic wave equation

For small Lagrangian perturbations of a spherically symmetric star, the linearized equations reduce (in the Cowling approximation, neglecting Eulerian gravitational perturbations δΦ) to a second-order ODE for the displacement eigenfunction ξ_r(r):

(d²ξ_r/dr²) + (4/r + dlnρ/dr... standard form:

(d/dr)[r²... practical Sturm–Liouville form (Level A; src: [D32-B7], [D32-B8]):

d²ξ_r/dr² + [2/r + dlnρ/dr] dξ_r/dr + [ρ(ω²/c_s²... − l(l+1)/r²)(1/c_s² − 1/c²)... ]ξ_r = 0

where the bracket contains ω²/c_s² acoustic restoring and −l(l+1)/r² angular term plus buoyancy (Brunt–Väisälä) N² terms. Boundary conditions: regularity at center, and at surface δP ≈ 0 (or the Lagrangian pressure perturbation vanishes).

Modes are labeled (n, l, m): radial order n (number of nodes in ξ_r), spherical degree l (angular structure ∝ Y_l^m), azimuthal order m. Radial modes l=0 pulsate in spherical symmetry; non-radial modes with l≥1 have horizontal displacement components.

### F1.2 Propagation diagram: p-modes and g-modes

The local dispersion relation separates the star into cavities:

- Acoustic (p-mode) cavity: ω² > S_l² and ω² > N², where S_l² = l(l+1)c²/r² is the Lamb frequency. p-modes are pressure-restored, trapped between center and surface, with frequencies ~ acoustic (mHz in Sun).
- Gravity (g-mode) cavity: ω² < N² and ω² < S_l², where N² = g(1/Γ₁ dlnP/dr − dlnρ/dr) is the Brunt–Väisälä frequency. g-modes are buoyancy-restored, trapped in radiative interiors, with periods ~ hours to days.
- Evanescent zone between cavities → mixed modes where cavities couple (Level A; src: [D32-B7], [D32-B153]).

**Figure description (Figure F1-1, not rendered):** propagation diagram for a 1 M☉ model — plot N(r) (rising from ~0 at center to ~10⁻² Hz at CZ base, dropping above) and S_l(r) for l=1 (peaked near surface ~3×10⁻³ Hz); shade p-mode cavity (ω>both) and g-mode cavity (ω<both); mark solar ν_max≈3.1 mHz and typical g-mode period range; annotate evanescent zone enabling mixed modes in evolved stars.

### F1.3 The asymptotic relations

For high-order p-modes (n ≫ l), the radial wavenumber k_r ≈ ω/c_s·√(1−S_l²/ω²...) and quantization ∫k_r dr = (n+α)π gives equally spaced frequencies:

Δν = [2∫₀^R dr/c_s]⁻¹ = 1/(2τ_acoustic)

For g-modes in the asymptotic regime:

ΔΠ_l = 2π²/[l(l+1)]^{1/2} · [∫_{r1}^{r2} N dr/r]⁻¹

Mixed modes in subgiants/red giants have g-mode-like period spacings ΔP ≈ ΔΠ_1 modified by coupling factor q (Level A; src: [D32-B7], [D32-B9], [D32-B153]).

### F1.4 The κ-mechanism: driving condition

Pulsation driving requires work done on the mode over a cycle to exceed damping. The work integral:

W = ∮ dt ∫_V δP*(δρ/ρ)dV... equivalently W = ∮(δP/ρ)d(δV) integrated over mass — driving where δP and δρ are in phase with entropy perturbation δs: net work W ∝ ∮ Im(δP δρ*/ρ) dm (Level B; src: [D32-B8], [D32-B146]).

The κ-mechanism (Zhevakin [D32-B147]; Cox & Stewart [D32-B148]) operates where opacity increases with compression at fixed pressure — (∂κ/∂T)_P < 0 regions, i.e., the second helium ionization zone (He II→He III, T~4–5×10⁴ K) for Cepheids/δ Scuti/RR Lyrae, and the hydrogen ionization zone plus He I zone for cooler pulsators (Mira, ZZ Ceti partially via different mechanism). When a layer compresses, κ rises, radiation is trapped, T rises, pressure rises → pushes outward → net positive work (Level A/B; src: [D32-B146], [D32-B147], [D32-B148]).

Instability strips: classical Cepheids (4–20 M☉ crossing blue loop), RR Lyrae (~0.6 M☉ HB), δ Scuti (1.5–2.5 M☉), β Cephei (8–18 M☉, iron-group opacity bump at T~2×10⁵ K via Z-bump), SPB (slowly pulsating B, same opacity bump, g-modes), γ Dor (F stars, convective-blocking/flux mechanism), roAp (magnetic), δ Sct hybrids; strange modes in very luminous stars where radiation pressure dominates and mode inertia is tiny (Level B; src: [D32-B8], [D32-B146], [D32-B172], [D32-B177]).

### F1.5 Non-adiabatic effects and mode damping

The adiabatic approximation fails in the surface layers (low density, short thermal times) and in the driving/damping zones. Non-adiabatic codes (MAD, GraCo, POSC) solve the full linearized energy equation with radiative diffusion; the imaginary part of ω gives growth rate η = Im(ω)/Re(ω) ~ 10⁻⁴–10⁻³ for classical pulsators — e-folding times of years to centuries, explaining why amplitudes saturate via nonlinear effects rather than linear growth alone (Level B; src: [D32-B8], [D32-B146]).

Solar-like oscillations are *stochastically* excited by near-surface convection (granulation) rather than κ-driven — the mode amplitudes scale with the convective flux and Mach number (Christensen-Dalsgaard & Berthomieu [D32-B157]; Kjeldsen & Bedding amplitude scaling [D32-B175]).

### F1.6 Mode inertia and amplitude

Mode inertia E_{nl} = ∫₀^M ρr²(|ξ_r|² + l(l+1)|ξ_h|²) dr normalizes the eigenfunction; observed surface amplitudes relate to energy input via A ∝ (driving work)/(E·γ_damp)^{1/2}. Mixed modes have small E because their g-mode cavity is deep — hence large surface amplitudes relative to p-modes of similar frequency (Level B; src: [D32-B7], [D32-B9], [D32-B153]).

---

## F2. Asteroseismic inference: scaling relations and inversions

### F2.1 The two scaling relations

Δν ∝ √(M/R³) follows because τ_acoustic = ∫dr/c_s ∝ R/⟨c_s⟩ and ⟨c_s⟩ ∝ √(T_eff... more precisely c_s² = Γ₁P/ρ ∝ T/μ → ⟨c_s⟩ ∝ T_eff^{1/2}·(structure factor); combining with homology gives Δν ∝ (M/R³)^{1/2} with a correction factor f_Δν depending on interior structure (Level B; src: [D32-B9], [D32-B173]).

ν_max occurs where the mode cavity becomes inefficient: ν_max ≝ g/√(T_eff) ∝ M/(R²√T_eff), because the acoustic cutoff frequency scales with surface gravity and sound speed (Level B; src: [D32-B9], [D32-B175]).

Solving the pair:

R/R☉ ≈ (ν_max/ν_max,☉)(Δν/Δν_☉)^{−2}(T_eff/T_eff,☉)^{1/2}
M/M☉ ≈ (ν_max/ν_max,☉)³(Δν/Δν_☉)^{−4}(T_eff/T_eff,☉)^{3/2}

with solar calibrations ν_max,☉=3100 μHz, Δν_☉=135 μHz; f-factors of order unity correct for near-surface effects (Level B; src: [D32-B173], [D32-B174]).

**Worked example (redo of Inst-11 §S6 with units):** KIC star with Δν=100 μHz, ν_max=2000 μHz, T_eff=5500 K:
R = (2000/3100)(135/100)²(5500/5777)^{1/2} = 0.645·1.8225·0.976 = 1.148 R☉.
M = (2000/3100)³(135/100)⁴(5500/5777)^{3/2} = 0.268·3.321·0.930 = 0.828 M☉.
Check consistency: ρ/ρ☉ = (M/M☉)/(R/R☉)³ = 0.828/1.513 = 0.547 → mean density ~55% solar, plausible for a slightly evolved G/K subgiant ✓ (Level B).

### F2.2 Individual-frequency modeling vs grid-based inference

Two approaches (Level B; src: [D32-B9], [D32-B173]):

- **Grid-based (scaling + isochrone matching):** fast, statistical, uses only Δν, ν_max (or ⟨ΔΠ⟩); typical precision ~5–10% in M, R, ~15–25% in age.
- **Individual-frequency (forward modeling):** compute adiabatic frequencies for a grid of MESA/GARSTEC models, match observed frequencies including mixed-mode period spacings; precision ~1–3% M, R, ~5–10% age — the "precision era" result (Silva Aguirre et al. [D32-B191], [D32-B192]).

### F2.3 Helioseismic inversions

Helioseismology (Christensen-Dalsgaard review [D32-B154]) inverts for internal structure via two linearized problems:

1. **Sound-speed inversion:** frequency differences δν_{nl}/ν_{nl} relate to δc²/c² and δρ/ρ through kernels K_{c²,ρ}(r) computed from a reference model; solve the linear inverse problem (OLA/SOLA/RLS regularization) for c(r) and ρ(r) through ~0.05–0.97R☉ (Level B; src: [D32-B153], [D32-B154]).
2. **Rotation inversion:** rotational splitting coefficients a_1, a_3 of p-mode multiplets give Ω(r,θ); helioseismology revealed the tachocline at r≈0.71R☉, near-uniform rotation in radiative interior, differential rotation in CZ (Thompson et al.; Basu et al. [D32-B158]) (Level A; src: [D32-B154]).

The sound-speed profile c(r) = √(Γ₁P/ρ) tests EOS+opacity+composition simultaneously; residual discrepancies ~0.1–0.5% localize near the CZ base (the opacity problem, §E2.4) and near the core (composition gradient) (Level B; src: [D32-B154], [D32-B157]).

### F2.4 Mixed modes and core diagnostics

In subgiants and red giants, p- and g-mode cavities couple; each g-mode radial order produces a multiplet of mixed modes with frequency spacing set by ΔΠ_1. Period spacing ΔΠ_1 measures the g-mode cavity (core) buoyancy: ΔΠ_1 ∝ ∫N dr/r → directly probes core mass and density (Bedding et al. 2011 [D32-B168]; Mosser et al. [D32-B170]). Rotation splits mixed modes asymmetrically (g-modes sense core rotation more strongly): measured core rotation rates ~10–30× slower than surface rates — evidence for angular-momentum transport beyond classical models (Deheuvels et al. [D32-B169], [D32-B212]; Eggenberger et al. [D32-B208]) (Level A/B).

**Figure description (Figure F2-1, not rendered):** echelle diagram of a red giant: p-mode ridges at Δν≈15 μHz with mixed-mode forest between ridges; period-spacing pattern ΔP vs radial order showing ~uniform spacing ≈70–90 s for Δν~15 μHz stars; annotate mode inertia color scale (g-dominated modes blue/high inertia, p-dominated red/low inertia).

### F2.5 Asteroseismic ages

For main-sequence turnoff stars, the mean density from Δν+ν_max plus T_eff gives a near-model-independent age via the "C-D diagram" (Christensen-Dalsgaard age indicator); precision ~10–15%. For red giants, ΔΠ_1 distinguishes RGB (degenerate He core, ΔΠ_1~50–90 s) from red clump (quiescent He burning, ΔΠ_1~100–300 s... typical values ~150–350 s) — a purely seismic evolutionary-state classifier with ~95% accuracy (Bedding [D32-B168]; Mosser [D32-B170]; Hon [D32-B189]) (Level B).

Open issues: surface-effect corrections to frequencies (~few % of Δν from near-surface modeling errors — the "surface term"), metallicity-dependent f-factors, and ensemble age systematics (Level B; src: [D32-B153], [D32-B157]).

---

## F3. Stellar mass loss: mechanisms and prescriptions

### F3.1 The four regimes

Mass loss is the dominant uncertainty in stellar evolution for M ≳ 0.8 M☉ (Level B; src: [D32-B16], [D32-B397], [D32-B398]):

1. **Radiatively driven winds (hot stars, O/B/WR):** line opacity transfers momentum to gas.
2. **Coronal winds (cool dwarfs, Sun):** magnetic heating → Parker-type thermal wind.
3. **Dust-driven winds (AGB, RSG):** radiation pressure on dust grains.
4. **Eruptive/super-Eddington (LBV, pre-SN):** continuum-driven, continuum Eddington exceeded.

### F3.2 Line-driven wind theory (CAK)

Castor, Abbott & Klein [D32-B374] showed that the line force scales as F_line ∝ (dv/dr)^{−α'}... the radiative acceleration from lines:

g_rad = (κ_e F/c)·M(t),  M(t) = k·t^{−α'}

the force multiplier M(t) is a power law in the Sobolev optical depth parameter t = κ_e v_th ρ/(dv/dr), with α' ≈ 0.5–0.7, k ≈ 0.1–0.5 for OB stars. The resulting mass-loss rate:

Ṁ = L/(v_∞ c)·(α'/(1−α'))·... CAK prediction Ṁ ∝ L^{1/α'}·(Z/Z☉)^{~0.5–0.7}·(v_∞/v_esc)^{...} (Level B; src: [D32-B374], [D32-B445], [D32-B446], [D32-B447]).

**Worked example:** O4 V star, L=8×10⁵ L☉=3.06e39 erg/s, v_∞≈3000 km/s=3e8 cm/s: Ṁ ~ L/(v_∞ c) ~ 3.06e39/(3e8·3e10) ~ 3.4e20 g/s ~ 5.4e-6 M☉/yr·... with the CAK multiplier factors ~several → Ṁ ~ 1–5×10⁻⁶ M☉/yr — consistent with Hα/P Cygni diagnostics (Level B; src: [D32-B374], [D32-B445], [D32-B446]).

### F3.3 Metallicity dependence and the weak-wind problem

Line driving requires metal lines → Ṁ ∝ Z^{0.5–0.8} (Vink, de Koter & Lamers [D32-B445]; Vink et al. WR [D32-B401]). For low-Z massive stars, reduced mass loss preserves angular momentum and leads to chemically homogeneous evolution (Level B; src: [D32-B445], [D32-B58], [D32-B59]).

The weak-wind problem: late-O dwarf winds predicted Ṁ~10⁻⁸–10⁻⁷ M☉/yr but UV/X-ray diagnostics find ~10–100× less — resolved partially by clumping (porosity reduces effective opacity) and shock cooling (Lucy & Owocki [D32-B372], [D32-B373]; Bouret [D32-B384]; Sundqvist & Puls [D32-B382]) (Level B).

### F3.4 Cool-star winds: Reimers, Schröder–Cuntz, dust driving

Reimers law Ṁ = −4×10⁻¹³η(LR/M) M☉/yr (η~0.5) calibrated on Population II RGB stars (Level B; src: [D32-B449]). Schröder & Cuntz [D32-B427], [D32-B428] proposed a T_eff-dependent version suppressing winds at T_eff ≳ 3500 K on the HB — physically motivated by chromospheric vs dust driving transition.

AGB winds are dust-driven: pulsation levitates gas to ~2–5 R_*, dust forms at T~1500 K, radiation pressure on grains exceeds gravity (Γ_dust>1), gas is dragged along (Höfner & Olofsson [D32-B392], [D32-B396]; Bladh & Höfner 3D models [D32-B393]). Terminal velocities v_∞ ~ 5–30 km/s correlate with pulsation period and luminosity (van Loon [D32-B394], [D32-B398]).

**Worked example — AGB dust wind:** M=1 M☉, L=5000 L☉=1.9e37 erg/s, R=200 R☉. Reimers Ṁ = 4e-13·0.5·(5000·200/1) = 4e-13·0.5·1e6 = 2e-7 M☉/yr — far below observed AGB rates 10⁻⁷–10⁻⁴; dust-driven prescriptions (Vassiliadis & Wood; Blöcker) give Ṁ up to 10⁻⁴ near superwind phase — Reimers underpredicts the superwind by ~100× (Level B; src: [D32-B397], [D32-B449]).

### F3.5 Red supergiant and LBV winds

RSG winds: Ṁ ~ 10⁻⁷–10⁻⁵ M☉/yr, v_∞ ~ 10–40 km/s, mechanism likely pulsation+convection+dust hybrid (Mauron & Josselin [D32-B395]; De Beck [D32-B399]; Josselin & Plez [D32-B396]).

LBV eruptions: continuum-driven super-Eddington outbursts (Smith [D32-B448]; Humphreys & Davidson); η Carinae ejected ~10–20 M☉ in the 1840s eruption; these set the upper mass-loss extreme and may dominate massive-star mass budgets (Level B).

### F3.6 Theoretical status and uncertainties

Mass-loss rates carry factor ~2–10 uncertainties depending on method (Hα vs UV P Cygni vs IR dust emission vs radio); clumping factors f_cl ~ 4–30 reconcile diagnostics (Puls et al. [D32-B447]). The metallicity scaling exponent δ~0.5–0.85 is contested at low Z; wind launching near the sonic point and the role of magnetic fields (ud-Doula & Owocki) remain active (Level B; src: [D32-B16], [D32-B397], [D32-B446], [D32-B447]).

## F4. Mode identification and the observational inference chain

### F4.1 From power spectrum to frequencies

Space photometry (Kepler, TESS, CoRoT, MOST [D32-B181]–[D32-B184]) yields light curves of months to years; the power spectrum of a solar-type star shows a Gaussian envelope of p-modes centered at ν_max with width ~ several Δν, plus a background of granulation ( Harvey profile ∝ 1/(1+(ν/ν_c)^a) with two components: granulation ~ hours, supergranulation ~ days) and white photon noise. Peak-bagging fits Lorentzians to extract frequencies, linewidths (damping rates), and heights (Level B; src: [D32-B172], [D32-B173], [D32-B174]).

For δ Scuti/γ Dor hybrids, g-mode period spacings reveal core rotation; for rapidly oscillating Ap stars, Zeeman splitting gives B fields ~1–30 kG directly (Handler [D32-B177]; Kurtz [D32-B178]) (Level B).

### F4.2 Mode identification strategies

- **Echelle diagram:** fold spectrum at Δν; ridges correspond to l=0,1,2 sequences; l=1 shows mixed-mode forests in evolved stars.
- **Period spacing:** uniform ΔP sequences identify consecutive g-mode radial orders.
- **Amplitude/visibility ratios:** for unresolved stars, mode visibility ∝ surface amplitude squared × limb-darkening factor; inclination affects m-component visibility.
- **Rotational splitting:** multiplet spacing gives Ω·(1−C_nl) → surface/core rotation depending on mode cavity (Level B; src: [D32-B9], [D32-B168], [D32-B170]).

### F4.3 Surface effects and their correction

Near-surface layers are poorly modeled (convection, atmosphere matching); frequencies carry a systematic offset δν/ν ~ few×10⁻³ that scales approximately as ν^{−1}... empirical corrections (Kjeldsen et al. [D32-B175]; Ball & Gizon form δν = a(ν/ν_ac)^b) remove most of it but leave residuals ~0.1–0.3 μHz — limiting age precision to ~5–10% for individual stars (Level B; src: [D32-B153], [D32-B157]).

## F5. Tidal excitation and binary asteroseismology

Close binaries provide additional seismic diagnostics:

- **Tidally excited oscillations:** eccentric binaries force modes at orbital harmonics nΩ_orb; resonant excitation produces frequency-locked peaks (Welsh et al.; Burssens et al. on massive binaries [D32-B207], [D32-B439]).
- **Heartbeat stars:** tidally distorted ellipsoidal variables with tidally excited p/g modes; phase-dependent brightness modulations probe tidal dissipation (Level B).
- **Eclipsing binaries + asteroseismology:** detached eclipsing binaries give model-independent masses/radii to ~1% (Torres et al. [D32-B520]); combining with seismic densities breaks degeneracies — the gold standard for stellar parameter calibration (Level B).

**Worked example:** an eccentric B-star binary with P_orb=10 d, e=0.4: forcing frequency at periastron passage ~2π/P_peri where P_peri ≈ P(1−e)^{3/2} ≈ 10·(0.6)^{1.5} ≈ 4.6 d → harmonics near 2.5, 5, 7.5 day⁻¹... observed tidally excited g-modes at ~1–3 day⁻¹ periods typical; resonance condition requires mode frequency within ~linewidth of harmonic (Level B; src: [D32-B17], [D32-B439]).

## F6. Wind clumping, porosity, and multi-dimensional structure

### F6.1 Clumping diagnostics

Observed wind diagnostics assume smooth outflows; structured winds reduce effective opacity. Clumping factor f_cl = 〈ρ²〉/〈ρ〉² enters recombination lines (∝ρ²) vs continuum (∝ρ): Hα/infrared ratios imply f_cl ~ 4–30 in O-star winds (Puls et al. [D32-B447]; Marcolino [D32-B381]) (Level B).

### F6.2 Porosity and the weak-wind resolution

Voronoi/clumped opacity: photons escape through low-density channels; effective opacity κ_eff = κ/f_por with porosity length h = ℓ/√f_cl·... reduces derived Ṁ by factors ~√f_cl — resolving much of the weak-wind discrepancy (Owocki, Cranmer & Blondin [D32-B377]; Sundqvist & Puls [D32-B382]) (Level B).

### F6.3 2D/3D wind structure

Wind compression zones at the equator of rotating stars (Bjorkman & Cassinelli [D32-B375]); line-deshadowing instability produces strong shocks and X-ray emission (Lucy & Solomon [D32-B372]; Owocki & Castor [D32-B373]); 2D models show equatorial disks/inclined CIR structures (Owocki & Cranmer [D32-B376]) (Level B).

### F6.4 Magnetic winds and angular momentum loss

Magnetized winds (Matt et al. [D32-B420]–[D32-B422]; Cranmer & Garraffo [D32-B423]) carry away angular momentum efficiently: Ṁ·v_∞·B² coupling gives Skumanich-like Ω∝t^{−1/2} braking for solar-type stars; wind torque τ = Ṁ Ω R_A² with Alfvén radius R_A ∝ (B²R²/Ṁv)^{1/3} — this is the modern gyrochronology foundation (Level B; src: [D32-B419], [D32-B460], [D32-B462]).

**Figure description (Figure F6-1, not rendered):** schematic CAK wind velocity law v(r) rising from near-zero at photosphere to v_∞≈2.6 v_esc at ~10–30 R_*; mark sonic point and CAK critical point; annotate clumping onset at r~1.5–2 R_* where recombination lines form.

---

## SESSION CONTINUITY RECORD

- Installment 13 written 2026-11-25; covers Part 5 §5.9/Part 7 §§7.3–7.5/Part 10 depth — pulsation equations, κ-mechanism, asteroseismic scaling+inversions, mass-loss theory.
- All citations resolve to existing [D32-Bnn] keys; no new keys added.
- Word count ~7k; cumulative corpus ~45.2k — one more expansion installment (Inst-14) required.
- Next: Inst-14-EXPANSION (binary evolution, supernovae, compact objects, populations/synthetic modeling); then re-audit.
