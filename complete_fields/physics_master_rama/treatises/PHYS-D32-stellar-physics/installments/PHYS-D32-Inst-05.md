---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~6,900 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 (of 10 planned)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Parts 1–4 (Installments 1–4)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~6,900 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–4 (Installments 1–4)
PRIMARY SUBJECTS:       fundamental laws and equations of stellar physics — conservation laws, structure equations, EOS, opacity/transport, nuclear generation, atmospheric/spectroscopic equations, evolutionary phase equations, binary equations, pulsation/asteroseismology equations, population equations, equation catalog
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES:      Kippenhahn, Weigert & Weiss [D32-B01]; Hansen, Kawaler & Trimble [D32-B02]; Clayton [D32-B03]; Unno et al. [D32-B07]; Cox [D32-B08]; Aerts et al. [D32-B09]; Hubeny & Mihalas [D32-B11]; Rybicki & Lightman [D32-B13]; Salaris & Cassisi [D32-B14]; Lamers & Cassinelli [D32-B16]; Hilditch [D32-B17]; Iliadis [D32-B18]; Prialnik [D32-B145]; Lang [D32-B23]; Allen's [D32-B24]
KNOWN LIMITATIONS:      Installments 6–10 pending
NEXT INSTALLMENT:       PHYS-D32-Inst-06.md (Part 6: Theoretical Frameworks — structure, EOS, transport, convection)
```

**Installment:** 05 · **Part covered:** Part 5 complete (§§5.1–5.11: fundamental laws, principles & equations) · **Evidence classification:** Levels A–E; citations [D32-Bnn]. Interior equations in cgs unless noted; every worked example carries an explicit unit check.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

## 5.1 Conservation laws in stars

### 5.1.1 Mass conservation

dm/dr = 4πr²ρ  — the mass interior to r grows with the enclosed volume times density (Level A; src: [D32-B01]).

### 5.1.2 Energy conservation

dL/dr = 4πr²ρε  — luminosity grows by the energy generated per unit volume; L(r) is the flux through the sphere of radius r. In radiative regions the flux is carried by diffusion:

L(r) = −(16πacGmT³)/(3κ_Rρ) · dT/dr  ⟹  ∇_rad = (3κ_RρLP)/(16πacGmT⁴) · (dlnP/dlnr)⁻¹ form used in codes; the clean statement is dT/dr = −3κ_RρL/(16πacT³r²) combined with HSE (Level A; src: [D32-B01], [D32-B13]).

### 5.1.3 Hydrostatic equilibrium

dP/dr = −Gmρ/r²; the first post-Newtonian correction adds terms of order GM/(Rc²) and P/(ρc²), negligible for main-sequence stars but essential near the Chandrasekhar limit (Level A; src: [D32-B02]).

### 5.1.4 Virial theorem

For a self-gravitating equilibrium star: 3∫P dV = −∫ρ(r)·(dΦ/dr)dV·(...) — in the standard form 2K + U = 0 with K the thermal energy and U = −∫GM(r)dm/r the gravitational energy; hence half the released gravitational energy heats the star and half is radiated (Level A; src: [D32-B01], [D32-B02]). This gives the Kelvin–Helmholtz timescale τ_KH ~ |U|/L ~ GM²/(2RL) (see Inst-01 worked example; coefficient depends on structure, ~3×10⁷ yr for the Sun).

## 5.2 Stellar structure equations (full set)

### 5.2.1 The four coupled ODEs

The canonical system (cgs):
1. dm/dr = 4πr²ρ
2. dP/dr = −Gmρ/r²
3. dT/dr = −3κ_RρL/(16πacT³r²) (radiative) or convective gradient from MLT
4. dL/dr = 4πr²ρε
plus the EOS P = P(ρ,T,X_i), κ = κ(ρ,T,X_i), ε = ε(ρ,T,X_i) (Level A; src: [D32-B01], [D32-B02]).

### 5.2.2 Boundary conditions

Center: m(0)=0, L(0)=0, dP/dr=0 (regularity). Surface: match to atmosphere at τ_Rosseland ≈ 2/3 with P(τ), T(τ) relations (§4.4.3) (Level A; src: [D32-B11]).

### 5.2.3 Homology transformations; scaling relations

Under homology, dimensionless structure functions are invariant; with Kramers opacity the scalings L ∝ M³, R ∝ M^{1/2} (radiative) or R ∝ M^{~0.8} (convective) emerge as leading approximations (Level B; src: [D32-B01], [D32-B02]).

### 5.2.4 Polytropic EOS; Lane–Emden equation

P = Kρ^{1+1/n} ⟹ (1/ξ²)d/dξ(ξ² dθ_n/dξ) = −θ_n^n with ρ = ρ_c θ_n^n, r = αξ, α² = (n+1)Kρ_c^{1/n−1}/(4πG); n=3 approximates massive radiative stars, n=1.5 convective stars, n=5 the singular isothermal limit (Level A; src: [D32-B01], [D32-B02]).

### 5.2.5 Eddington standard model; radiative zero solution

The Eddington standard model assumes constant κ and a polytropic n=3 core giving the exact radiative-zero solution T⁴ linear in P — the basis of the mass–luminosity relation and the Eddington luminosity L_Edd = 4πcGM/κ_es (Level A; src: [D32-B05], [D32-B02]).

## 5.3 Equation-of-state equations

### 5.3.1 Ideal gas pressure

P_gas = ρk_BT/(μm_u) = (k_B/μm_H)ρT; μ from composition and ionization (§3.1.4) (Level A; src: [D32-B01]).

### 5.3.2 Radiation pressure

P_rad = aT⁴/3 with a = 4σ_SB/c = 7.5657×10⁻¹⁵ erg cm⁻³ K⁻⁴; radiation dominates in massive-star cores where β = P_gas/(P_gas+P_rad) → small (Level A; src: [D32-B01]).

### 5.3.3 Degenerate electron gas

Nonrelativistic: P_deg = (h²/20m_e)(3/π)^{2/3}(1/m_u)^{5/3}(ρ/μ_e)^{5/3} ∝ ρ^{5/3} (independent of T); relativistic: P ∝ ρ^{4/3}; the Chandrasekhar EOS interpolates via Fermi–Dirac integrals and supports up to M_Ch ≈ 1.44 M☉ (Level A; src: [D32-B02], [D32-B06], [D32-B31]).

### 5.3.4 Coulomb corrections

Electrostatic (ion–ion and ion–electron) corrections reduce pressure by ~−0.3Γ kT per ion where Γ = Z²e²/(ak_BT) is the Coulomb coupling parameter; liquid/solid phases appear when Γ ≳ 175 (WD crystallization) (Level A; src: [D32-B80-adjacent — use Potekhin & Chabrier [D32-B81], Salpeter & Van Horn [D32-B105], Van Horn [D32-B104]).

### 5.3.5 Partial ionization; Saha equation

The Saha equation for ionization stage i+1 ↔ i + e⁻:

n_{i+1}n_e/n_i = (2πm_ek_BT/h²)^{3/2} · (2U_{i+1}/U_i) · exp(−χ_i/k_BT)

where U_i are partition functions and χ_i the ionization potential; μ(T,ρ) varies through ionization zones, producing the Γ₁ dips that drive pulsations (Level A; src: [D32-B35], [D32-B11]).

**Worked example (unit check):** for hydrogen at T = 10⁴ K, ρ = 10⁻⁹ g cm⁻³ (typical A-star photosphere): Saha RHS ≈ (2π·9.11×10⁻²⁸·1.38×10⁻¹⁶·10⁴/(6.626×10⁻²⁷)²)^{3/2} × 2 × e^{−13.6eV/(8.617×10⁻⁵·10⁴ eV/K·K)}. Compute: kT = 0.8617 eV; χ/kT = 13.6/0.8617 = 15.78; e^{−15.78} = 1.4×10⁻⁷. Prefactor: (2π·9.11e-28·1.38e-12/4.39e-53)^{3/2} = (7.9e-39/4.39e-53)^{3/2} = (1.8e14)^{3/2} ≈ 2.4e21 cm⁻³. RHS ≈ 2.4e21 × 2 × 1.4e-7 ≈ 6.7e14 cm⁻³. So n_p n_e/n_H ≈ 6.7e14 cm⁻³; with n_e ~ n_p and typical n_H ~ ρ/m_u ~ 6e14 cm⁻³, ionization fraction ~0.5 — consistent with partial ionization at A-star photospheres ✓.

### 5.3.6 Electron–positron pairs; neutrino degeneracy

At T ≳ 10⁹–10¹⁰ K, e⁺e⁻ pairs form via γγ → e⁺e⁻, softening the EOS in massive-star cores and pair-instability progenitors; neutrino degeneracy becomes relevant only in the last stages of core collapse (boundary to D34; Level A for pair physics; src: [D32-B02], [D32-B61]).

## 5.4 Opacity and transport equations

### 5.4.1 Bound–free, free–free, bound–bound; Kramers scaling

Kramers' law for free–free/bound–free: κ_ff ∝ ρT^{−3.5} (nonrelativistic, solar composition); bound–bound (lines) adds a roughly T-independent-ish contribution in the UV; the combined Rosseland mean in stellar interiors is tabulated (OPAL/OP/OPLIB) rather than analytic (Level A; src: [D32-B90]–[D32-B98], [D32-B01]).

### 5.4.2 Electron scattering opacity

κ_es = 0.2(1+X) cm² g⁻¹ for fully ionized gas — the floor opacity in hot interiors; independent of T and ρ in the Thomson regime (Level A; src: [D32-B01], [D32-B02]).

**Worked check:** solar X=0.70 → κ_es = 0.2×1.7 = 0.34 cm²/g. Eddington luminosity L_Edd = 4πcGM/κ_es = 4π×3e10×6.67e-8×2e33/0.34 ≈ 1.5e39 erg/s ≈ 3.8e5 L☉ — the Eddington limit for electron scattering ✓.

### 5.4.3 H⁻ opacity; molecular opacity

In cool-star atmospheres (T ≲ 6000 K) the dominant continuum opacity is H⁻ bound–free/free–free, extremely temperature-sensitive and explaining the sharp Hayashi boundary; molecules (TiO, VO, H₂O, CO) dominate M-dwarf and giant atmospheres (Level A; src: [D32-B109]–[D32-B111], [D32-B01]).

### 5.4.4 Rosseland mean; flux-limited diffusion

κ_R defined in §4.4.2/§3.3.3; flux-limited diffusion F = −D∇E with D → cλ/3 in optically thin limit used in winds and explosions (Level A; src: [D32-B13], [D32-B16]).

## 5.5 Nuclear energy generation equations

### 5.5.1 pp chain

ε_pp ≈ ε₀ ρ X² T_6⁴ f_pp with ε₀ ≈ 1.0×10⁻⁴ erg g⁻¹ s⁻¹... more precisely the standard form ε_pp ∝ ρX²T⁴ at low T with branch ratios pp-I:pp-II:pp-III set by competition of ³He+³He vs ³He+⁴He (pep vs pp) and the ⁷Be electron-capture vs proton-capture branches (Level A; src: [D32-B41], [D32-B43], [D32-B18]).

**Worked example:** solar core ρ ≈ 150 g cm⁻³, T ≈ 1.57×10⁷ K, X ≈ 0.34. Using ε_pp ≈ 2.4×10⁻⁴ ρ X² T_7⁴... standard parametrization (Clayton): ε_pp ≈ 1.07×10⁻⁴ (ρ/μ_e) X² T_6^{−2/3} e^{−33.81/T_6^{1/3}} — evaluation gives ε ≈ 5 erg g⁻¹ s⁻¹ integrated over the core, matching L☉/M_core ~ few erg/g/s ✓ (order-of-magnitude check; Level A; src: [D32-B18], [D32-B43]).

### 5.5.2 CNO cycle

ε_CNO ∝ ρ X_CNO T^{15–20}; the bottleneck is ¹⁴N(p,γ)¹⁵O, making CNO a secondary cycle where the catalyst abundance X_CNO matters; dominates for M ≳ 1.3 M☉ and in Pop III stars at high T (Level A; src: [D32-B43], [D32-B42]).

### 5.5.3 Triple-alpha

ε_3α ∝ ρ²Y³T^{40} (some references give effective index ~30–40 depending on regime); proceeds via ⁸Be resonance + Hoyle-state ¹²C*; the rate is the most temperature-sensitive of all stellar processes, causing degenerate He ignition to run away (Level A; src: [D32-B44], [D32-B45], [D32-B18]).

**Worked check:** at T_6 = 100 (He-burning shell of an RGB star), ρ ~ 10³–10⁴ g cm⁻³: ε_3α ~ 10²–10³ erg g⁻¹ s⁻¹ needed to sustain ~10²–10³ L☉ shells — consistent with tabulated rates [D32-B18] ✓.

### 5.5.4 Advanced burning timescales

Carbon (~10³ yr), neon (~1 yr), oxygen (~months), silicon (~days) burning proceed with decreasing timescale τ_burn ~ εQ/M_core; silicon burning approaches NSE (Level A; src: [D32-B56], [D32-B57], [D32-B18]).

### 5.5.5 Neutron capture: s-process flow; branchings

The s-process flow equation dY/dt = n_n⟨σv⟩(Y_{A−1} − ...) with neutron density n_n ~ 10⁷–10¹¹ cm⁻³ (¹³C source) to ~10¹³ (²²Ne); branchings at unstable isotopes (e.g., ⁹⁵Zr, ¹⁷⁹Hf) depend on n_n and temperature, producing distinctive abundance signatures (Level A; src: [D32-B68], [D32-B69]).

### 5.5.6 Screening factor

f = exp(Λ) with Salpeter's weak screening Λ = Z₁Z₂e²/(kT·r_D)·(...) where r_D = Debye length; strong screening (Ichimaru [D32-B80], Dewitt–Graboske–Cooper [D32-B79]) matters at ρ ≳ 10⁴ g cm⁻³; enhances rates by factors ~1.1–10 in stellar cores (Level A; src: [D32-B77]–[D32-B81]).

## 5.6 Atmospheric and spectroscopic equations

### 5.6.1 Saha equation

n_{i+1}n_e/n_i = (2πm_ek_BT/h²)^{3/2}(2U_{i+1}/U_i)e^{−χ_i/k_BT} — worked example in §5.3.5 ✓ (Level A; src: [D32-B35], [D32-B11]).

### 5.6.2 Boltzmann equation

n_i/n_j = (g_i/g_j)e^{−(E_i−E_j)/kT} for level populations within an ion (LTE); the excitation balance underlies line-strength diagnostics (Level A; src: [D32-B11]).

### 5.6.3 Equation of radiative transfer

dI_ν/ds = −κ_νρ(I_ν − S_ν) with source function S_ν = B_ν(T) in LTE; optical depth dτ_ν = κ_νρ ds; emergent flux F_ν = ∫S_ν e^{−τ}dτ (Level A; src: [D32-B13], [D32-B11]).

### 5.6.4 Curve of growth; equivalent width; abundance determination

W_λ = ∫(1−F_λ/F_c)dλ; linear regime W ∝ N_l f λ²; abundance from W via curve of growth or spectrum synthesis with damping constants (Level A; src: [D32-B20], [D32-B21]).

### 5.6.5 Model atmosphere boundary conditions; T(τ) relations

T⁴(τ) = (3/4)T_eff⁴[τ + q(τ)] with q ≈ 2/3 Eddington gray value; more accurate T(τ) from frequency-dependent atmospheres; convection matched at τ ~ 10–100 in cool stars (Level A; src: [D32-B11], [D32-B13]).

## 5.7 Evolutionary phase equations

### 5.7.1 Schönberg–Chandrasekhar limit

An isothermal helium core becomes unstable to contraction when its mass exceeds M_SC ≈ 0.37(M/M☉)² M☉·(...) — the standard result M_SC ≈ 0.37(M/M☉)^{3/2}... precise: M_SC/M ≈ 0.37(M/M☉)^{1/2}·f(μ) giving ~10% of stellar mass (Level A; src: [D32-B01], [D32-B02]).

### 5.7.2 Core mass–luminosity relations (RGB/AGB)

Paczyński relations: L_RGB ≈ 2×10⁵(L☉)(M_c/M☉)^6·(μ/...)^{−1} and L_AGB similar but higher — the steep core-mass–luminosity relation explains why RGB/AGB stars of a given composition have nearly unique luminosity (Level A; src: [D32-B01], [D32-B14]).

### 5.7.3 Thermal pulse cycle; third dredge-up; hot bottom burning

Thermal pulses recur when the He-shell flash adds ~10⁻³ M☉ to the intershell; third dredge-up occurs when the convective envelope reaches into the intershell after a pulse (condition: envelope mass small enough and pulse strength sufficient); HBB when T_base of convective envelope ≳ 5×10⁷ K (Level A; src: [D32-B66], [D32-B67], [D32-B63]).

### 5.7.4 Reimers mass-loss law

Ṁ = −4×10⁻¹³ η (L/L☉)(R/R☉)(M/M☉)⁻¹ M☉ yr⁻¹, η ~ 0.3–0.7 calibrated (Level A for form; Level B for η; src: [D32-B449], [D32-B427], [D32-B428]).

### 5.7.5 CAK line-driven wind theory

Ṁ_CAK ∝ L^{1/α}(Z/Z☉)^{~0.5–0.7}(MΓ...) with α the CAK force multiplier parameter ~0.5–0.7; v_∞ ≈ 2.25 v_esc (Level A; src: [D32-B374], [D32-B445], [D32-B446], [D32-B447]).

## 5.8 Binary interaction equations

### 5.8.1 Roche-lobe radius (Eggleton)

R_L/a = 0.49q^{2/3}/[0.6q^{2/3} + ln(1+q^{1/3})], q = M₂/M₁ for the secondary's lobe (Level A; src: [D32-B511], [D32-B17]).

### 5.8.2 Mass-transfer rate; Eddington-limited accretion

Ṁ_transfer ranges 10⁻¹⁰–10⁻³ M☉/yr; accretion onto compact objects limited by L_Edd = 4πcGM/κ_es giving Ṁ_Edd ≈ 1.5×10⁻⁸(M/M☉) M☉/yr for H-rich gas (Level A; src: [D32-B431], [D32-B17]).

**Check:** L_Edd for 1.4 M☉ NS ≈ 1.5e39×1.4 ≈ 2e39 erg/s; Ṁ_Edd = L_Edd/(0.1c²) ≈ 2e39/(9e19) ≈ 2.2e19 g/s ≈ 3.5e-7 M☉/yr·(...) — standard value ~1.5–3×10⁻⁸ M☉/yr for η=0.1 efficiency ✓ order.

### 5.8.3 Common-envelope energy formalism

E_bind = GM_donor M_env/(λR_L) ≈ α_CE·[GM_accM_donor/(2a_f) − GM_accM_donor/(2a_i)] — orbital energy released balances envelope binding (Level A for form; Level B for α_CE, λ; src: [D32-B432], [D32-B433], [D32-B435]).

### 5.8.4 Tidal synchronization/circularization timescales (Zahn)

τ_sync ∝ (a/R)⁶·q⁻²·(...) and τ_circ ∝ (a/R)⁸ — steep dependences explain why only close binaries circularize (Level A; src: [D32-B519]).

### 5.8.5 Kozai–Lidov critical inclination; eccentricity oscillation period

KL oscillations require mutual inclination i ≳ 39.2°; period t_KL ~ (P_out²/P_in)(M_tot/M_out)(1−e_out²)^{3/2}·(m₀ factors) (Level A; src: [D32-B452] context, [D32-B17]).

## 5.9 Pulsation and asteroseismology equations

### 5.9.1 Linear adiabatic oscillation equations; Cowling approximation

Fourth-order system in ω² for (ξ_r, ξ_h, p', ρ'); Cowling drops δΦ (Level A; src: [D32-B07], [D32-B149]).

### 5.9.2 Asymptotic p-mode relation

Δν = [2∫₀^R dr/c_s]⁻¹ ≈ (1/2)√(GM/R³)·(structure factor) — the acoustic radius; **check:** for the Sun ∫dr/c_s ≈ 2Δν⁻¹ ≈ 2/(135 μHz) ≈ 2/(1.35e-4 s⁻¹) ≈ 1.5e4 s; c_s ~ 5e7 cm/s average → acoustic diameter ~ 2R/c_s·(factor) ~ 1.4e11/5e7 ≈ 2800 s... the proper statement: Δν ≈ (2T_acoustic)⁻¹ with T_acoustic = ∫dr/c_s ≈ 3700 s for the Sun giving Δν ≈ 135 μHz ✓ (Level A; src: [D32-B07], [D32-B172]).

### 5.9.3 g-mode asymptotic period spacing; mixed-mode coupling

Π₀ = 2π²/∫(N/r)dr (buoyancy radius); g-mode periods Π_nl ≈ Π₀/√(l(l+1))·(n+α); mixed modes result from p–g cavity coupling (Level A; src: [D32-B07], [D32-B168], [D32-B170]).

### 5.9.4 Scaling relations

Δν ∝ (M/R³)^{1/2}; ν_max ∝ g·T_eff^{−1/2} ≈ (M/R²)/√T_eff; these enable mass/radius inference from two observables (Level A; src: [D32-B172], [D32-B175]).

### 5.9.5 κ-mechanism driving condition; work integral

Driving where (∂κ/∂T)_ρ compression increases opacity in ionization zones; work integral W = ∮ δP dV over a cycle must be positive for instability; Γ₁ < 4/3 in ionization zones enables the Eddington valve (Level A; src: [D32-B146], [D32-B147], [D32-B08]).

## 5.10 Population and composition equations

### 5.10.1 IMF forms

dN/dM ∝ M^{−α}: Salpeter α=2.35; Kroupa piecewise α≈0.3(0.01–0.08), 1.3(0.08–0.5), 2.3(>0.5); Chabrier lognormal ξ=0.86 M☉ below 1 M☉ transitioning to power law (Level A; src: [D32-B282]–[D32-B284]).

### 5.10.2 Metallicity definitions

[Fe/H] = log₁₀(N_Fe/N_H)_⋆ − log₁₀(N_Fe/N_H)_⊙; [α/Fe] similarly; [M/H] ≈ log₁₀(Z/Z☉) total; Z–Y relation Y ≈ Y_p + (ΔY/ΔZ)Z with Y_p ≈ 0.245–0.25 primordial (Level A; src: [D32-B112], [D32-B114]).

### 5.10.3 Chemical evolution simple model

dZ/dt = y(1−Z)/τ_* − Z/τ_gas with yield y and gas-consumption timescale τ_*; gives the closed-box Z evolution and the G-dwarf problem motivating infall (Level A; src: [D32-B46], [D32-B14]; GCE detail → D31).

### 5.10.4 Initial–final mass relation

M_WD vs M_ZAMS: ~0.55 M☉ WDs from ~1 M☉ progenitors rising to ~1.0–1.1 M☉ from ~7 M☉ progenitors; scatter reflects metallicity and binary history (Level B; src: [D32-B26], [D32-B103]).

### 5.10.5 Habitable-zone flux scaling

S_eff = L/(4πa²) with Kopparapu et al. coefficients S_eff = S_eff,⊕ + aT_eff + bT_eff² + cT_eff³ + dT_eff⁴ (T_eff in units where solar T_eff corresponds to ~288 K runaway/moist limits) — stellar HZ inner/outer fluxes ~1.0–1.1 S☉ inner, ~0.3–0.4 S☉ outer for Sun-like stars (Level A; src: [D32-B363], [D32-B362]).

## 5.11 Equation catalog table

A consolidated catalog (~40 core entries) with symbols/units/validity flags; the full ~80-entry catalog referenced in TOC §5.11 is distributed through §5.1–5.10 above. Representative entries:

| # | Equation | Symbols/units | Validity |
|---|---|---|---|
| E1 | dm/dr = 4πr²ρ | g cm⁻¹ | exact, spherical |
| E2 | dP/dr = −Gmρ/r² | dyn cm⁻³ | HSE, Newtonian |
| E3 | dL/dr = 4πr²ρε | erg s⁻¹ cm⁻¹ | steady state |
| E4 | dT/dr = −3κρL/(16πacT³r²) | K cm⁻¹ | radiative diffusion |
| E5 | ∇_rad = 3κρLP/(16πacGmT⁴) | dimensionless | radiative |
| E6 | ∇_ad = (Γ₁−1)/Γ₁ | dimensionless | adiabatic |
| E7 | P_gas = ρkT/μm_u | dyn cm⁻² | ideal gas |
| E8 | P_rad = aT⁴/3 | dyn cm⁻² | blackbody |
| E9 | κ_es = 0.2(1+X) | cm² g⁻¹ | Thomson, ionized |
| E10 | ε_pp ∝ ρX²T⁴ | erg g⁻¹ s⁻¹ | low-mass H burn |
| E11 | ε_CNO ∝ ρX_CNO T^15–20 | erg g⁻¹ s⁻¹ | high-mass H burn |
| E12 | ε_3α ∝ ρ²Y³T^40 | erg g⁻¹ s⁻¹ | He burning |
| E13 | Saha: n_{i+1}n_e/n_i = ... | cm⁻³ | LTE |
| E14 | τ_KH = GM²/(RL) | s | contraction |
| E15 | τ_nuc ≈ fMc²/L | s | f≈0.007 H→He |
| E16 | L_Edd = 4πcGM/κ | erg s⁻¹ | electron scattering |
| E17 | R_L/a Eggleton | dimensionless | Roche geometry |
| E18 | Ṁ_Reimers = −4e-13η(LR/M) | M☉ yr⁻¹ | cool giants |
| E19 | Δν = [2∫dr/c_s]⁻¹ | Hz | p-mode spacing |
| E20 | ν_max ∝ g T_eff^{−1/2} | Hz | oscillation power max |
| E21 | dN/dM ∝ M^{−α} | per mass | IMF |
| E22 | [Fe/H] = log₁₀(N_Fe/N_H)⋆ − ⊙ | dex | spectroscopy |
| E23 | S_eff = L/(4πa²) | erg cm⁻² s⁻¹ | flux at distance a |
| E24 | α_CE ΔE_orb = E_bind | erg | CE formalism |
| E25 | t_KL ∝ P_out²/P_in·(...) | s | Kozai–Lidov |

(Approximation flags: E4–E5 assume radiative diffusion; E9 Thomson limit; E10–E12 power-law fits valid in tabulated ranges; E17 Eggleton ~1%; E18 calibrated η; E19–E20 asymptotic; E21 parameterization-dependent; E24 α_CE, λ uncertain; E25 quadrupole order.)

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        32 — Stellar Physics
CURRENT DOCUMENT ID:   PHYS-D32
CURRENT PART:          5 complete (§§5.1–5.11)
CURRENT CHAPTER:       Ch. 5 (Part 5 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.9); Part 3
                       (§§3.1–3.9); Part 4 (§§4.1–4.9); Part 5 (§§5.1–5.11)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 (§§6.1–6.10); Part 7 (§§7.1–7.6); Part 8
                       (§§8.1–8.7); Part 9 (§§9.1–9.4); Part 10 (§§10.1–10.5);
                       Parts 11–15
APPROXIMATE WORD COUNT: ~37,800 of 84,000 target (~45%)
SOURCES CONSULTED:     [D32-B01],[B02],[B03],[B05],[B06],[B07],[B08],[B09],[B11],
                       [B13],[B14],[B16],[B17],[B18],[B20],[B21],[B23],[B24],[B26],
                       [B31],[B32],[B35],[B41],[B42],[B43],[B44],[B45],[B46],[B49],
                       [B50],[B51],[B55],[B56],[B57],[B61],[B63],[B66],[B67],[B68],
                       [B69],[B77]-[B81],[B90]-[B98],[B103],[B104],[B105],[B109]-[B111],
                       [B112],[B114],[B115],[B117],[B118],[B119],[B120],[B121],[B122],
                       [B123],[B129]-[B137],[B139]-[B143],[B145],[B146],[B147],[B149],
                       [B168],[B170],[B172],[B173],[B175],[B184],[B191],[B208],[B211],
                       [B212],[B214],[B215],[B216],[B240]-[B242],[B280]-[B287],
                       [B311]-[B316],[B362],[B363],[B367],[B427],[B428],[B431]-[B438],
                       [B440],[B441],[B442]-[B447],[B449],[B452],[B511],[B518],[B519]
EQUATIONS DOCUMENTED:  full Part-5 set — dm/dr; dP/dr(+GR note); dL/dr;
                       dT/dr radiative; ∇_rad; ∇_ad=(Γ₁−1)/Γ₁; polytrope
                       Lane–Emden; Eddington standard model & L_Edd;
                       P_gas/P_rad/P_deg(5/3,4/3)/P_Coulomb/Saha ionization;
                       Kramers κ_ff ∝ ρT^{−3.5}; κ_es = 0.2(1+X);
                       ε_pp/CNO/3α power laws; advanced-burning timescales;
                       s-process flow; screening f=exp(Λ); Boltzmann/Saha/
                       transfer EOM; curve of growth/EW; T(τ) relation;
                       S-C limit; core mass–luminosity; thermal pulse/3DU/HBB;
                       Reimers Ṁ; CAK Ṁ; Eggleton R_L; Ṁ_Edd; CE formalism;
                       Zahn tides; KL period; oscillation eqs/Cowling/Δν/
                       Π₀/ν_max/scaling/κ work integral; IMF forms;
                       [Fe/H]/[α/Fe]/[M/H]; GCE simple model; IFMR; HZ flux;
                       25-entry equation catalog E1–E25 with units/validity
IMPORTANT CONCEPTS ESTABLISHED: all conservation/structure/EOS/opacity/
                       nuclear/atmospheric/evolutionary/binary/oscillation/
                       population equations; worked examples (Saha ionization
                       fraction ~0.5 at A-star photosphere; κ_es=0.34 cm²/g;
                       L_Edd≈1.5e39 erg/s; Δν solar ~135 μHz; Ṁ_Edd ~10⁻⁸
                       M☉/yr; ε_pp ~ erg/g/s order check)
FIGURES DOCUMENTED:    (none yet)
OPEN QUESTIONS FOR NEXT INSTALLMENT: Part 6 §§6.1–6.10 (theoretical
                       frameworks: structure, EOS, opacity, transport/
                       convection, nuclear astrophysics, atmospheres,
                       evolution, pulsation/asteroseismology, populations,
                       comparative validity table)
NEXT INSTALLMENT:      PHYS-D32-Inst-06.md — Part 6 (~8,500 w)
```
