---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D40
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 40
domain_title: Medical Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "8,648 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 5"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "Classical electromagnetism, quantum mechanics (introductory), nuclear decay,"
---
# PHYSICS DOMAIN 40 — MEDICAL PHYSICS

```
DOCUMENT ID:            PHYS-D40
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          40
DOMAIN TITLE:           Medical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      8,648 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Exponential attenuation and decay laws; Fourier analysis;
                        Poisson statistics; variational optimization; Monte Carlo methods;
                        k-space formalism; cavity theory
EXPERIMENTAL REQUIREMENTS: None assumed; experimental and protocol material developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 38, 60; ICRP Publications 60, 103, 116;
                        IAEA TRS-398; AAPM task-group reports
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Haacke; McRobbie; Kremkau; Zagzebski; ter Haar
KNOWN LIMITATIONS:      Installments 6–14 pending; Parts 6–14 incomplete;
                        Part 5 completed in full within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-06.md (Part 6 — theoretical frameworks and models)
```

**Installment:** 05 · **Parts covered:** Part 5 (complete — §§5.1–5.10) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–4: Parts 1–4 are complete; Part 4 supplied the mathematical machinery. This installment performs the inverse move — for each governing physical law it states the equation, symbols, units, domain of validity, and derivation pointer, then assembles the master equation catalog of §5.10. Where two formulations coexist (μ_en vs μ_tr; LET∞ vs LET_Δ; ICRP 60 vs 103), the differences are stated explicitly.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

Part 5 is the archival core of the treatise: the governing equations of medical physics, organized by physical subsystem, each stated with its domain of validity and its connection to the measurement chain built in Parts 3–4. Sections 5.1–5.4 cover **ionizing-radiation physics** — interaction cross-sections, energy-transfer coefficients, cavity theory, and charged-particle stopping — the chain from beam to absorbed dose. Sections 5.5–5.7 cover **radioactivity and the two non-ionizing imaging modalities** — decay and ingrowth solutions, the Bloch equations of MRI, and the wave/acoustic equations of ultrasound. Sections 5.8–5.9 cover the **biological and regulatory endpoints** — radiobiological dose-response laws and the protection-quantity hierarchy. Section 5.10 is the equation catalog indexing every governing equation of Parts 3–5. Where two formulations coexist (μ_en vs μ_tr; LET_∞ vs LET_Δ; ICRP 60 vs 103), the differences are stated explicitly.

## 5.1 Interaction cross-sections

### 5.1.1 σ(E) — the energy-dependent cross-section

Every interaction between radiation and matter is characterized by a **cross-section** σ(E), a function of incident particle energy and of the target species. Dimensionally, σ is an area (SI: m²; conventionally barns, 1 b = 10⁻²⁸ m²) [Level A]. Its physical meaning is operational: for a thin target containing N_t target atoms per unit volume, the interaction probability per unit path length is N_t σ — the cross-section *is* the effective area presented by the target, averaged over impact parameters. Differential cross-sections dσ/dΩ or dσ/dE give the angular and energy distribution of secondaries — the Klein–Nishina distribution of Compton-scattered photons being the canonical example (§5.1.5) [D40-B67, B92, Level A]. Two qualifications prevent misuse: σ depends on the quantum state of the interaction — the same photon energy sees different σ for photoelectric, Compton, pair, and coherent channels, and total σ sums over all open channels; and σ for a *compound* is not computed from elemental σ by simple mass-weighting for photoelectric and pair channels, because atomic binding effects scale nonlinearly with Z. The practical route is Bragg additivity or direct NIST XCOM tables [D40-B111, Level A].

### 5.1.2 Macroscopic cross-section Σ = Σᵢ Nᵢσᵢ

For a material of several constituent species, the **macroscopic cross-section** sums microscopic contributions weighted by number density:

Σ(E) = Σᵢ Nᵢ σᵢ(E)  [Level A]

where Nᵢ is the number density of species i (atoms or molecules per unit volume, m⁻³). The units of Σ are inverse length (m⁻¹), making it the coefficient in the transport equation of §4.3.1: the loss rate is Σ_t φ, the gain rate is the scattering integral. For compounds, Nᵢ = ρ wᵢ N_A/Aᵢ, so Σ depends on both composition and physical density — the reason Σ values tabulated for water (ρ = 1.00 g cm⁻³) must be rescaled for lung (ρ ≈ 0.3 g cm⁻³) or cortical bone (ρ ≈ 1.9 g cm⁻³) [Level A for the formalism; Level B for tissue densities]. The decomposition Σ_t = Σ_s + Σ_a distinguishes interactions that *redistribute* energy (scattering) from those that *remove* it (absorption); for photons this is energy- and channel-dependent, for charged particles it is made at the level of collision vs radiative stopping (§5.4.1) [Level A].

### 5.1.3 Linear attenuation coefficient μ = Σ·ρ

The link between microscopic physics and the attenuation law of §4.1 is

μ(E) = Σ_t · ρ  per species,  equivalently  (μ/ρ)_mix = Σᵢ wᵢ(μ/ρ)_i  [Level A]

with μ/ρ tabulated in mass coefficients. The operational point of §4.1.1 stands: μ is the *interaction* coefficient — total removal from the uncollided beam — and differs from the coefficients governing energy deposition, μ_tr/ρ and μ_en/ρ (§5.2). The ratio μ_en/μ is the fraction of *interactions* whose energy is ultimately deposited locally; it approaches but never reaches unity because scattered photons carry energy away [Level A for definitions; Level B for tabulated values].

### 5.1.4 The photoelectric effect — τ ∝ Z³–Z⁴/E³

For photon energies below ~100 keV in high-Z media (and below ~30 keV in tissue), the **photoelectric effect** dominates: the photon is absorbed completely, ejecting a bound electron (typically from the K shell when energetically allowed — binding energies: Fe K ≈ 7.1 keV, I K ≈ 33 keV, Pb K ≈ 88 keV [Level A — evaluated atomic data]). The cross-section per atom scales steeply,

τ_atom ∝ Z³–Z⁴ / E³ (below the K-edge; steeper above it),  [Level A for scaling; Level B for exponents]

with the K-edge discontinuity (absorption jumps as photon energy crosses the K-shell binding energy) producing the characteristic sawtooth structure of attenuation curves [D40-B67, B111, Level A]. Three consequences dominate clinical practice. First, the Z³–Z⁴ scaling is the entire basis of **contrast in diagnostic radiography**: iodine (Z = 53) and barium (Z = 56) have photoelectric cross-sections per atom orders of magnitude above soft tissue (effective Z ≈ 7.4) at 60–90 kVp [Level A]. Second, the same scaling makes bone (effective Z ≈ 13.8) dominate over soft tissue at low kVp, hardening the beam and shaping depth-dose curves — the reason orthovoltage depth doses fall steeply [Level A]. Third, the ejected photoelectron deposits its energy locally, while the fluorescence yield (Auger/X-ray emission, ~0.1–0.9 depending on Z and shell) lets a small fraction escape — the origin of the μ_en < μ_tr correction [Level B].

### 5.1.5 Compton scattering — Klein–Nishina

Above ~30 keV in tissue, **Compton (incoherent) scattering** from (approximately free) atomic electrons dominates. The differential cross-section is given by the **Klein–Nishina formula**:

(dσ/dΩ)_KN = (r_e²/2) (ν′/ν)² [ν/ν′ + ν′/ν − sin²θ]  [Level A — QED tree-level result]

where r_e = 2.82×10⁻¹⁵ m is the classical electron radius, ν′/ν = 1/(1 + α(1−cosθ)) with α = hν/m_ec², and θ the photon scattering angle. The formula encodes three physical facts used throughout the treatise: the scattered photon loses energy by the Compton shift (maximum loss at 180° backscatter), the cross-section per electron is nearly independent of Z (Compton depends on electron *density*, not atomic number — which is why it dominates in low-Z media like tissue and water), and the angular distribution becomes increasingly forward-peaked with energy [D40-B67, B92, Level A]. The **Compton edge** — the maximum energy transferable to a recoil electron — is E_edge = E₀·2α/(1+2α), α = E₀/511 keV. In dosimetry the scattered photon continues through the medium carrying most of its energy — which is why Compton events are classified as *scattering* (Σ_s) not *absorption*, and why μ_en for Compton-dominated beams is substantially below μ [Level A]. The Klein–Nishina formula is exact for free electrons at rest; atomic binding corrections matter below ~50 keV and are folded into NIST XCOM [D40-B111, Level A].

### 5.1.6 Pair production — threshold 2m_ec² = 1.022 MeV

When hν ≥ 1.022 MeV, a photon can convert in the nuclear (or, at high energy, electron) field into an electron–positron pair. The threshold energy is 2m_ec² = 1.022 MeV; above threshold the cross-section rises approximately linearly with E, scales ~Z² (nuclear field) with a smaller ~Z (electron field) component, and — critically for dosimetry — the created positron annihilates, typically producing two 511 keV photons, one of which may escape [D40-B67, B92, Level A]. Two consequences: (i) pair production is the reason high-energy photon beams have a *different* attenuation regime — above ~4 MeV in tissue μ is dominated by Compton with a growing pair component that increases effective attenuation and produces annihilation photons detectable as PET-like signatures; (ii) the local energy deposition per interaction is high because both leptons are charged and short-ranged — pair events deposit essentially all transferred energy locally after annihilation, making pair-dominated beams have μ_en closer to μ than Compton-dominated beams [Level A for physics; Level B for clinical relevance].

### 5.1.7 Rayleigh (coherent) scattering

**Rayleigh scattering** is elastic scattering from the atom as a whole — no energy loss, phase-coherent, strongly forward-peaked (∝1+cos²θ modified by atomic form factor). It dominates the *total* cross-section at diagnostic energies (~30–150 keV) in high-Z media but transfers essentially no energy: the scattered photon has the same energy and is only slightly deflected. It matters clinically two ways: it contributes to beam attenuation (removing photons from the primary beam counts μ upward) but not to dose; and in diagnostic imaging it is the dominant source of *scatter reaching the detector* at certain geometries, motivating anti-scatter grids and air-gap techniques [D40-B70, Level A for physics; Level B for imaging impact]. Because Rayleigh removes fluence without depositing energy, it widens the gap between μ and μ_en — the formal reason μ_en/ρ < μ/ρ at diagnostic energies even in photoelectric-free approximations [Level A]. A further channel, **photo-nuclear reactions** ((γ,n), (γ,p) above the giant-dipole resonance ~10–30 MeV), produces secondary neutrons and radioactive residuals; it is negligible below ~8–10 MeV, matters for high-energy linacs (>10 MV neutron contamination, Part 9 §9.8) and particle therapy (Part 7 §7.10), and is excluded from standard treatment-planning dose calculations [D40-B111, Level B].

**Figure 5.1 (described)** — *Photon interaction cross-sections vs energy for water and lead.* A log-log plot (energy 1 keV–100 MeV horizontal; μ/ρ, cm² g⁻¹ vertical) showing total μ/ρ (solid) and μ_en/ρ (dashed) for each medium, with the photoelectric region rising steeply at low energy (∝E⁻³), the Compton plateau dominating mid-energies (~0.02–0.06 cm² g⁻¹ in water), and the pair-production upturn above 1.022 MeV. Annotations mark the K-edges of iodine (33 keV) and lead (88 keV), the pair-production threshold, and the Compton-dominated regime. The pedagogical point: μ_en/ρ tracks μ/ρ at low energy but diverges at Compton energies because scattered photons carry energy away — the visual statement of why dose ≠ kerma ≠ fluence.

## 5.2 Photon attenuation and energy transfer

### 5.2.1 Mass energy-transfer coefficient μ_tr/ρ

The **mass energy-transfer coefficient** μ_tr/ρ accounts for the energy transferred from photon to charged-particle kinetic energy per unit mass thickness:

μ_tr/ρ = (μ/ρ) · E_tr/E  [Level A]

where E_tr/E is the mean fraction of incident photon energy appearing as charged-particle kinetic energy (excluding energy re-radiated as fluorescence or annihilation photons). For Compton events E_tr/E is the mean scattered-photon energy loss; for photoelectric it is ≈1 minus fluorescence yield; for pair production it is (E − 2m_ec² − annihilation escape fraction)/E. The collision kerma is K_col = Ψ·(μ_tr/ρ)_col, where (μ_tr/ρ)_col excludes radiative losses of the secondary electrons (bremsstrahlung) — the distinction that produces μ_tr vs μ_en (§5.2.2) [D40-B67, B92, Level A].

### 5.2.2 Mass energy-absorption coefficient μ_en/ρ

The **mass energy-absorption coefficient** μ_en/ρ is the energy actually absorbed *locally* per unit mass thickness:

μ_en/ρ = μ_tr/ρ − (bremsstrahlung fraction)  [Level A — definitional]

For low-Z media (tissue, water) at radiotherapy energies (<10 MeV) the radiative fraction is small (bremsstrahlung yield of 10 MeV electrons in water ≈ 1–2% [Level B]), so μ_en ≈ μ_tr within ~1–2%; for high-Z media or high energies the difference matters. The absorbed dose under charged-particle equilibrium is D = Ψ·(μ_en/ρ) — the operational equation connecting photon energy fluence to dose [D40-B92, B67, Level A].

### 5.2.3 Build-up of secondary electrons

As developed in §4.1.5, dose buildup arises because kerma is maximal where photon fluence is maximal (the surface), but dose requires secondary electrons to traverse their range. The dose at depth d is the convolution of the electron production density with the electron slowing-down kernel — maximum dose occurs at approximately one practical electron range beyond the surface (d_max). For a 6 MV photon beam d_max ≈ 1.5 cm in water; for 18 MV ≈ 3.3 cm; for ⁶⁰Co ≈ 0.5 cm [Level B — measured depth-dose data]. The buildup region is where cavity-theory approximations (local CPE) are least accurate and where pencil-beam algorithms historically failed — motivating convolution and MC dose engines (§4.11) [D40-B68, B75, Level B].

### 5.2.4 Transient charged-particle equilibrium (TCPE)

**TCPE** (§4.1.5) is the condition under which the photon fluence gradient over one electron range is small enough that secondary-electron production ≈ local absorption, making D ≈ K_col to within a small correction. Formally, TCPE requires (dΨ/dx)/Ψ ≪ 1/R_e where R_e is the electron CSDA range — satisfied for megavoltage photon beams in water beyond d_max, but violated: (i) in the buildup region; (ii) at field edges where lateral electron transport breaks equilibrium (small fields — TRS-483 [D40-B52, Level B]); (iii) at the distal falloff of proton beams where no equilibrium exists at all [D40-B67, B78, Level A for concept; Level B for specific regimes].

**Worked Example 5.1 — photon energy transfer to dose, with unit check.** For a ⁶⁰Co beam in water at d_max, take NIST XCOM values at the mean energy 1.25 MeV: μ/ρ ≈ 0.063 cm² g⁻¹ [D40-B111, Level A] and μ_en/ρ ≈ 0.029 cm² g⁻¹ [Level B — verify against XCOM before protocol use]. *Step 1:* Convert to SI: (μ_en/ρ) = 0.029 cm² g⁻¹ = 2.9×10⁻³ m² kg⁻¹. *Step 2:* For photon energy fluence Ψ = 1 J m⁻², D = Ψ·(μ_en/ρ) = 2.9×10⁻³ J kg⁻¹ = 2.9 mGy. *Unit check:* (J m⁻²)(m² kg⁻¹) = J kg⁻¹ = Gy ✓. *Step 3:* K_col = Ψ·(μ_tr/ρ) with μ_tr/ρ ≈ 0.031 cm² g⁻¹ → K = 3.1 mGy for the same Ψ. *Step 4:* D/K = μ_en/μ_tr ≈ 0.935 — dose is ~6.5% below collision kerma because ~6% of transferred energy escapes as secondary-photon/bremsstrahlung energy at this energy in water. *Clinical note:* at megavoltage energies the gap widens (10 MV: μ_en/μ_tr ≈ 0.90–0.93 [Level B]), which is why calibration protocols distinguish air kerma from water dose via k_Q (§5.3.3) rather than a fixed ratio.

## 5.3 Cavity theory

### 5.3.1 Bragg–Gray cavity theory

**Bragg–Gray theory** (Bragg 1905; Gray 1930s; full development in Attix [D40-B92]) states that for a small cavity in a medium, the dose to the medium equals the dose to the cavity gas multiplied by the ratio of mass energy-absorption (or restricted stopping-power) coefficients:

D_medium = D_cavity · (μ_en/ρ)_medium/(μ_en/ρ)_cavity  [Level A — cavity-theory statement]

for photon irradiation, or the stopping-power form for electron irradiation. The theory's conditions: (i) the cavity must be small compared with the range of secondary electrons so that the electron fluence inside is the unperturbed medium fluence; (ii) wall effects must be negligible or corrected; (iii) the cavity must not perturb the photon field. These conditions are met by thimble ionization chambers in megavoltage photon/electron beams — the foundation of absolute dosimetry [D40-B92, B38, Level A]. The modern statement uses **restricted** stopping powers (§5.3.2) because the unrestricted form diverges for low-energy delta rays [Level A].

### 5.3.2 Spencer–Attix formalism

The **Spencer–Attix cavity theory** refines Bragg–Gray by introducing a cutoff energy Δ (conventionally Δ = 10 keV [D40-B38, Level A]) separating "slow" secondary electrons (tracked explicitly) from "fast" delta rays (treated as absorbed locally). The dose to the medium is

D = ∫ Φ(E)·(S_col/ρ)(E)_Δ dE · (wall correction factors)  [Level A — Spencer–Attix integral]

where Φ(E) is the electron fluence spectrum and (S_col/ρ)_Δ is the collision stopping power restricted to transfers below Δ. The formalism resolves the low-energy divergence of unrestricted stopping power and provides the theoretical basis for the **stopping-power ratio** s_water,air that converts ion-chamber readings in air to dose in water [D40-B92, B100, Level A]. For photon beams the ratio is computed by Monte Carlo (Muir & Rogers formalism, [D40-B100, Level B]) and tabulated as part of k_Q.

### 5.3.3 k_Q factors and the TRS-398 formalism

The clinical implementation of cavity theory is the **beam-quality conversion factor** k_Q (IAEA TRS-398 notation [D40-B38]; AAPM TG-51 uses the equivalent P_gr^Q formalism [D40-B39]). Dose to water at the reference point is

D_w,Q = M_Q · N_D,w,Q0 · k_Q,Q0  [Level A — TRS-398 formalism]

where M_Q is the chamber reading in beam quality Q (corrected for influence quantities), N_D,w,Q0 is the calibration coefficient in the reference quality Q0 (typically ⁶⁰Co), and k_Q,Q0 converts between beam qualities. k_Q is computed as a product of stopping-power ratio and perturbation factors (P_repl, P_wall, P_cel), and is chamber- and beam-quality-specific; for a Farmer-type chamber in a 6 MV beam k_Q ≈ 0.98–1.00 depending on chamber model [Level B — values are chamber-specific and must be taken from the calibration certificate or TRS-398 tables]. The k_Q formalism is the practical bridge between the cavity-theory integrals of §5.3.2 and the clinical measurement chain of Part 8; its uncertainty (~0.5–1% combined) dominates the dosimetry uncertainty budget (§4.10.4) [D40-B38, B39, B100, Level B].

### 5.3.4 Stopping-power ratios s_water,air

The **stopping-power ratio** s_{water,air} = (S_col/ρ)_water/(S_col/ρ)_air is the cavity-theory quantity that converts dose measured in an air cavity to dose in water. For megavoltage photon beams it is approximately 1.10–1.13 (restricted to Δ = 10 keV) — i.e., water absorbs ~10–13% more energy per unit mass than air for the same electron fluence, primarily because the density-effect correction differs [D40-B92, B38, Level A for formalism; Level B for numerical value]. The ratio is beam-quality-dependent: slightly higher for low-energy electron beams (weak density effect) and slightly lower for high-energy photon beams (strong density effect) [Level B]. The historical ~1.13 was baked into the roentgen-to-gray conversion; modern dosimetry computes it per beam quality rather than assuming a constant [Level A].

**Worked Example 5.2 — cavity theory in a Farmer chamber, with unit check.** A 0.6 cm³ Farmer-type chamber calibrated in ⁶⁰Co has N_D,w,Q0 = 5.00×10⁷ Gy C⁻¹ (typical value; actual value from calibration certificate [Level B — chamber-specific]). In a 6 MV beam the corrected reading is M_Q = 2.000 nC at the reference depth, with k_Q = 0.990 [Level B — chamber-specific]. *Step 1:* D_w,Q = M_Q · N_D,w,Q0 · k_Q = (2.000×10⁻⁹ C)·(5.00×10⁷ Gy C⁻¹)·(0.990) = 0.0990 Gy = 9.90 cGy. *Unit check:* C × Gy C⁻¹ = Gy ✓. *Step 2 (stopping-power check):* if the chamber had been calibrated in air-kerma terms (N_K = 4.50×10⁷ Gy C⁻¹), water dose would require s ≈ 1.12: D_w ≈ M·N_K·s = 0.1008 Gy ≈ 10.1 cGy — within ~2% of the k_Q result, consistent because k_Q already contains the stopping-power ratio plus perturbation corrections [Level B]. *Clinical note:* the ~2% difference is the size of perturbation factors (P_repl, P_wall, P_cel) that k_Q folds in and the naive air-kerma route omits — the reason TRS-398/TG-51 mandate the k_Q route.

## 5.4 Electron and charged-particle stopping

### 5.4.1 Collision vs radiative stopping power

A fast charged particle loses energy by two channels: **collision stopping** (S_col/ρ — energy transferred to atomic electrons, producing ionization and excitation, the biologically relevant channel) and **radiative stopping** (S_rad/ρ — bremsstrahlung photon emission, dominant at high energy and high Z). The total stopping power is S/ρ = S_col/ρ + S_rad/ρ [Level A]. The **critical energy** E_c is where S_col = S_rad; for electrons in water E_c ≈ 7–8 MeV [Level B — depends on medium], above which bremsstrahlung dominates. For therapeutic electrons (<25 MeV) collision stopping dominates in tissue but radiative losses are non-negligible at the high end; for proton/carbon beams radiative losses are negligible (bremsstrahlung scales ∝(q/m)² — proton bremsstrahlung is ~10⁻⁴ of electron bremsstrahlung at the same velocity [Level B]).

The **restricted collision stopping power** (S_col/ρ)_Δ counts only energy transfers below Δ (conventionally 10 keV), excluding delta rays above Δ which are treated separately in cavity theory (§5.3.2) [D40-B92, Level A]. The unrestricted form diverges as Δ→0 for low-energy delta rays — the formal reason restricted quantities are used in dosimetry [Level A].

### 5.4.2 CSDA range

The **continuous-slowing-down approximation (CSDA) range** treats the particle as losing energy continuously at the mean stopping power:

R_CSDA = ∫₀^{E₀} dE / (S_col/ρ)  [Level A — definition; units g cm⁻²]

This is a *mean* range: the actual range fluctuates because straggling is significant for electrons. The practical range R_p ≈ 0.5–0.55 × R_CSDA (the depth where dose falls to ~10–20% of maximum) [Level B — empirical rule]. Typical CSDA ranges in water: 1 MeV electron ≈ 0.44 g cm⁻²; 6 MeV ≈ 3.0; 10 MeV ≈ 4.9; 20 MeV ≈ 10.5 g cm⁻² [Level B — NIST ESTAR values [D40-B112]; verify before protocol use]. The CSDA range is the quantity tabulated in TPS beam-data files (TG-184 [D40-B47]) and is the basis of electron-beam depth-dose calculations [D40-B43, Level B].

### 5.4.3 Bragg curve and Bragg peak

**Bragg's curve** describes the depth-dose distribution of a charged-particle beam. For electrons, dose rises slowly (buildup from secondary-electron equilibrium) then falls roughly exponentially near the range — a broad maximum, no sharp peak. For **heavy charged particles** (protons, carbon ions), the specific energy loss dE/dx rises steeply as the particle slows (∝1/v² at non-relativistic energies, modified by charge-exchange and nuclear interactions), producing the **Bragg peak**: a sharp maximum at end of range followed by a steep distal falloff. The peak-to-plateau ratio for a monoenergetic proton beam is ~3–4; for carbon ions it can exceed 10 due to the fragmentation tail [D40-B78, Level A for physics; Level B for typical ratios]. The Bragg peak is the *physical basis of proton and ion therapy*: the beam can be spread-out (SOBP) by stacking multiple energies to cover a tumor while sparing distal tissue — developed in Part 7 §7.10 and the subject of ICRU 62 [D40-B36, Level A]. The distal falloff sharpness (~few mm for protons) is both advantage and challenge: range uncertainty of ±3.5% of range + ~1 mm is the standard clinical margin [D40-B97, Level B].

**Figure 5.2 (described)** — *Bragg curves: electron vs proton depth-dose.* A depth-dose plot (depth in water, 0–25 cm; relative dose 0–1.2) showing: (i) a 10 MeV electron curve rising to a broad maximum at ~2.5 cm then falling to zero near ~5 cm; (ii) a monoenergetic 150 MeV proton curve with a low entrance plateau (~0.3 relative dose), rising to a sharp Bragg peak at ~15–16 cm, then falling steeply within ~5 mm; (iii) a spread-out Bragg peak (SOBP) built by summing proton energies into a flat-topped distribution over a tumor region (e.g., 10–12 cm). The pedagogical point: electrons deposit dose *entrance-heavy*, protons *peak-heavy* — the physical origin of the proton-therapy advantage.

### 5.4.4 LET formulation

**Linear energy transfer** LET = dE/dx (keV μm⁻¹ or J m⁻¹) is the energy deposited per unit path length. Two definitions matter: **LET_∞** (unrestricted — all energy transfers counted, the total stopping power) and **LET_Δ** (restricted to transfers below Δ = 10 keV, excluding delta rays that escape the microscopic site — the biologically relevant quantity for RBE). The distinction is not pedantic: a 1 MeV electron has LET_∞ ≈ 2 keV μm⁻¹ but LET_Δ ≈ 0.4 keV μm⁻¹ because most of its energy loss is to high-energy delta rays that travel far from the primary track [D40-B92, Level A]. Typical LET_Δ values: ⁶⁰Co photons ~0.3 keV μm⁻¹; 6 MV photons ~0.3–0.4; diagnostic X-rays ~2–3 (higher due to photoelectric); 150 MeV protons at Bragg peak ~10–20; carbon ions at Bragg peak ~50–100 keV μm⁻¹ [Level B — order-of-magnitude values]. LET is the physical variable that connects dosimetry (Gy) to radiobiology (RBE) — developed in §5.8.4 [D40-B79, B80, Level A].

## 5.5 Radioactive decay

### 5.5.1 Decay law N = N₀e^(−λt)

Already established in §4.2.1: N(t) = N₀e^(−λt), A = λN, λ = ln2/T½. The law is exact for an ensemble of independent nuclei; for small N the fluctuations are Poisson (§4.4) [Level A]. The decay constant λ is a nuclear property independent of chemical state, temperature, pressure, or environment — the basis of radionuclide identity and of the use of radioactive tracers (Part 7 §7.9) [D40-B69, Level A].

### 5.5.2 Daughter ingrowth — Bateman equations

For a decay chain, the Bateman equations give the daughter populations. For a two-member chain (parent P → daughter D), with N_P(0) = N₀ and N_D(0) = 0:

N_D(t) = λ_P N₀/(λ_D − λ_P) · (e^(−λ_P t) − e^(−λ_D t))  [Level A — Bateman solution]

This was stated in §4.2.5; the general n-member form (product of exponentials with partial-fraction coefficients) is rarely needed clinically because medical chains are short (two members for generators, three for some therapeutic chains like ²²⁵Ac) [D40-B69, Level A]. The daughter activity A_D = λ_D N_D reaches a maximum at t_max = ln(λ_D/λ_P)/(λ_D − λ_P) for λ_D > λ_P — the optimal elution time for a generator (e.g., ⁹⁹ᵐTc from ⁹⁹Mo: t_max ≈ 23 h for a fresh generator, but practical elution every ~24 h because the parent is carrier-added) [D40-B72, Level B].

### 5.5.3 Equilibrium states

Three equilibrium regimes were defined in §4.2.5: secular (λ_P ≪ λ_D), transient (λ_P < λ_D), and no equilibrium (λ_P > λ_D). For secular equilibrium, A_D ≈ A_P after ingrowth; for transient, A_D = A_P·λ_D/(λ_D − λ_P) (constant ratio); for no equilibrium, A_D peaks early with a time-dependent ratio. Medical applications: ⁹⁹ᵐTc/⁹⁹Mo generators (near-secular ingrowth), ¹³¹I therapy (direct β⁻ decay to stable ¹³¹Xe — no daughter issues), ²²⁵Ac α-therapy (four-member chain — dosimetry must account for all members [D40-B99, Level B]), and ²²³Ra (α-chain — MIRD dosimetry of the full chain [D40-B65, Level B]).

## 5.6 MRI physics laws

### 5.6.1 Bloch equations

The macroscopic magnetization **M** of a spin ensemble in a static field B₀ẑ obeys the Bloch equations [D40-B81, B82, Level A]:

dM_x/dt = γ(M_y B_z − M_z B_y) − M_x/T₂
dM_y/dt = γ(M_z B_x − M_x B_z) − M_y/T₂
dM_z/dt = γ(M_x B_y − M_y B_x) − (M_z − M₀)/T₁

where γ is the gyromagnetic ratio (for ¹H, γ/2π = 42.577 MHz/T [Level A — CODATA]), T₁ is the spin-lattice (longitudinal) relaxation time, and T₂ is the spin-spin (transverse) relaxation time. The first terms describe precession about the local field; the relaxation terms describe return to equilibrium. In the rotating frame at the Larmor frequency the equations reduce to relaxation-only dynamics — the basis of all MRI sequence design (Part 10 §10.2) [D40-B81, B83, Level A].

### 5.6.2 Larmor precession ω₀ = γB₀

In a static field B₀, the magnetization precesses about the field axis at the **Larmor frequency**

ω₀ = γB₀,  f₀ = (γ/2π)B₀  [Level A]

For ¹H at B₀ = 1.5 T (clinical standard), f₀ = 42.577 × 1.5 = 63.87 MHz; at 3.0 T, 127.74 MHz [Level A — CODATA γ]. Spatial encoding exploits the fact that a gradient field G_z makes the Larmor frequency position-dependent: f(z) = (γ/2π)(B₀ + G_z·z), so frequency maps to position — the basis of slice selection (RF at f₀ + Δf selects a slice) and frequency-encoding (readout gradient gives x-position) [D40-B82, Level A].

### 5.6.3 Relaxation rates 1/T1, 1/T2

After excitation, the transverse magnetization M_xy decays with time constant T₂ (spin-spin dephasing — irreversible loss of phase coherence plus reversible T₂* decay from field inhomogeneity), and the longitudinal magnetization M_z recovers with time constant T₁ (spin-lattice relaxation — energy transfer to the molecular environment). The observed free-induction decay is T₂* where 1/T₂* = 1/T₂ + 1/T₂_inhomogeneity — the distinction between true T₂ and apparent T₂* (which includes static field inhomogeneity) is critical for image contrast and for the spin-echo technique that refocuses T₂* back to T₂ [D40-B81, B83, Level A]. T₁ and T₂ are tissue-specific: at 1.5 T, gray matter T₁ ≈ 900–1300 ms, T₂ ≈ 90–100 ms; white matter T₁ ≈ 700–800 ms, T₂ ≈ 70–80 ms; CSF T₁ ≈ 3000–4000 ms, T₂ ≈ 2000+ ms (appears dark on T1, bright on T2) [Level B — values are field-strength- and sequence-dependent; see Haacke/McRobbie for tables].

### 5.6.4 Signal equation M_xy ∝ sinα(1−e^(−TR/T1))e^(−TE/T2)

The steady-state signal for a spoiled-gradient-echo sequence (FLASH/SPGR) with flip angle α, repetition time TR, and echo time TE is

S ∝ M₀ · sinα · (1 − e^(−TR/T₁))/(1 − cosα·e^(−TR/T₁)) · e^(−TE/T₂*)  [Level A — Ernst equation]

For gradient-echo the T₂ dependence is T₂* (includes inhomogeneity); for spin-echo sequences T₂ replaces T₂* at the echo. The Ernst equation shows the three contrast mechanisms: T₁-weighting (short TR, large flip angle), T₂-weighting (long TE), and proton-density weighting (long TR, small flip angle, short TE). The **Ernst angle** α_E = arccos(e^(−TR/T₁)) maximizes signal for given TR — the optimal flip angle that balances saturation against signal [D40-B81, B82, Level A]. SAR (specific absorption rate — RF power deposition) constraints limit α and TR at high field, making sequence optimization a constrained problem [Level B].

## 5.7 Ultrasound wave physics

### 5.7.1 Pressure wave propagation

Diagnostic ultrasound uses pulsed acoustic waves (typically 2–15 MHz) propagating through tissue at speed c ≈ 1540 m s⁻¹ (soft tissue; the value is a convention — actual c varies 1450–1700 m s⁻¹ [Level B]). The wave equation for pressure p is ∂²p/∂t² = c²∇²p; attenuation follows an approximately linear-in-frequency law α(f) ≈ α₀·f with α₀ ≈ 0.3–1.0 dB cm⁻¹ MHz⁻¹ in soft tissue (~0.5 is the common planning value [Level B — tissue-dependent]). Attenuation is the dominant limit on penetration: at 5 MHz, α ≈ 2.5 dB cm⁻¹, so a round trip to 10 cm depth (20 cm path) loses ~50 dB — the reason diagnostic frequencies are chosen to match target depth [D40-B87, B88, Level A for physics; Level B for tissue values].

### 5.7.2 Acoustic impedance Z = ρc

The **acoustic impedance** of a medium is Z = ρc (density × sound speed), units Pa s m⁻¹ or MRayl (1 MRayl = 10⁶ Pa s m⁻¹). Typical values: air ≈ 0.0004 MRayl; water ≈ 1.48; soft tissue ≈ 1.5–1.7; fat ≈ 1.35; muscle ≈ 1.70; bone ≈ 6–7.8; lung ≈ 0.18 (air-filled) [Level B — order-of-magnitude values from Kremkau/Zagzebski]. Impedance mismatch at interfaces determines both reflection and transmission (the fraction transmitted is 1 − R, §5.7.3). The large impedance difference between soft tissue and air (factor ~4000) is why an air gap or gel is mandatory — without coupling, essentially all the pulse reflects at the skin surface and no image forms [Level A].

### 5.7.3 Reflection coefficient R = ((Z₂−Z₁)/(Z₂+Z₁))²

At a plane interface between media of impedances Z₁ and Z₂, the **intensity reflection coefficient** is

R = [(Z₂ − Z₁)/(Z₂ + Z₁)]²  [Level A]

and the transmission coefficient (intensity) is T = 4Z₁Z₂/(Z₁+Z₂)², with R + T = 1 for lossless media. Clinical examples: soft tissue → water (Z₁ = 1.60, Z₂ = 1.48): R ≈ 0.0015 — essentially invisible; soft tissue → bone (Z₂ = 7.0): R ≈ 0.39 — bone appears bright; soft tissue → air (Z₂ = 0.0004): R ≈ 1.0 — total reflection, the basis of lung imaging (bright pleural line with distal shadowing) [Level A for formula; Level B for impedance values]. At oblique incidence the reflection coefficient increases (Fresnel equations); the specular nature of reflection means smooth interfaces reflect strongly while rough interfaces scatter — the basis of ultrasound image texture [Level B].

### 5.7.4 Doppler shift Δf = 2f₀v·cosθ/c

When the reflecting target (blood cells, tissue) moves with velocity v at angle θ to the beam, the received frequency is shifted by the **Doppler effect**:

Δf = 2 f₀ v cosθ / c  [Level A — factor 2 from round-trip]

The factor of 2 arises because the moving scatterer both receives the shifted frequency and re-emits it. For blood flow: f₀ = 5 MHz, v = 0.5 m s⁻¹, θ = 60°, c = 1540 m s⁻¹ → Δf ≈ 1623 Hz — detectable by spectral, color, or power Doppler processing [D40-B87, B88, Level A]. The cosθ dependence makes angle correction essential — the dominant source of Doppler velocity error in clinical practice [Level B]. Doppler is the basis of all hemodynamic ultrasound: spectral Doppler for flow waveforms, color Doppler for 2D velocity mapping, power Doppler for sensitive flow detection [D40-B87, Level B].

**Worked Example 5.3 — ultrasound Doppler shift and reflection, with unit check.** A 3 MHz cardiac probe interrogates blood flowing at v = 0.8 m s⁻¹ at θ = 60°. *Step 1 (Doppler):* Δf = 2 f₀ v cosθ/c = 2 × 3×10⁶ × 0.8 × 0.5 / 1540 = 1558 Hz ≈ 1.56 kHz. *Unit check:* (Hz)(m s⁻¹)(dimensionless)/(m s⁻¹) = Hz ✓. *Step 2 (Nyquist):* v_max = c·PRF/(4f₀); for PRF = 10 kHz, v_max = 1.28 m s⁻¹ — the 0.8 m s⁻¹ flow is within range but close; aliasing requires baseline shift or lower f₀ [Level A]. *Step 3 (tissue–bone reflection):* for Z₁ = 1.60 MRayl (myocardium), Z₂ = 7.0 MRayl (ribs): R = (5.4/8.6)² = 0.394 → 39.4% reflected at each rib interface — the reason rib shadows obscure cardiac structures [Level B].

## 5.8 Radiobiology dose-response laws

### 5.8.1 Surviving fraction S = e^(−αD−βD²)

The **linear-quadratic (LQ) model** is the standard phenomenological description of cell survival vs dose [D40-B24, B25, B27, Level B — strongly supported empirically, mechanistic basis partially understood]:

S(D) = exp(−αD − βD²)  [Level B]

where D is absorbed dose (Gy), α (Gy⁻¹) is the linear coefficient (single-hit lethal lesions), and β (Gy⁻²) is the quadratic coefficient (pairwise lethal lesions — mechanistically, the probability that two sublethal lesions interact within a repair time). The ratio α/β (Gy) characterizes tissue sensitivity to fractionation: tumors typically α/β ≈ 10 Gy (range 8–15); late-responding normal tissues ≈ 3 Gy (range 1.5–5: spinal cord ~2, fibroblasts ~3, prostate cancer debated ~1.5); early-responding normal tissues ≈ 10 Gy (similar to tumors) [Level B]. These values are population averages with substantial uncertainty — the fitted parameters' confidence intervals matter for hypofractionation decisions [D40-B79, B80, Level B].

### 5.8.2 BED = nd(1 + d/(α/β))

The **biologically effective dose** generalizes the LQ model to fractionated regimens:

BED = nd·(1 + d/(α/β))  [Level B]

where n is the number of fractions and d the dose per fraction (Gy). For n fractions of d Gy each, BED = nd + nd²/(α/β) — the linear term scales with total dose, the quadratic term with dose per fraction squared. This is the mathematical statement of the **fractionation effect**: splitting a fixed total dose into more, smaller fractions reduces BED because the quadratic (pairwise-lesion) component is suppressed — the radiobiological basis of fractionated radiotherapy established by Coutard and Regaud (§2.4) [D40-B5, B24, B27, Level B].

### 5.8.3 EQD2 conversion

The **equivalent dose in 2 Gy fractions** converts any regimen to the total dose that, delivered in 2 Gy fractions, gives the same BED:

EQD2 = BED / (1 + 2/(α/β)) = nd(d + α/β)/(2 + α/β)  [Level B]

EQD2 is the clinical lingua franca for comparing regimens: a hypofractionated SBRT regimen of 5×12 Gy has BED = 60·(1 + 12/10) = 132 Gy₁₀ (α/β = 10) → EQD2 = 110 Gy; the same regimen for late tissue (α/β = 3) gives BED = 300 Gy₃ → EQD2 = 180 Gy — the high BED for late tissue is why SBRT requires tight margins and why α/β uncertainty is clinically critical [D40-B79, Level B].

### 5.8.4 RBE = D_ref/D

The **relative biological effectiveness** is the ratio of doses producing the same biological effect:

RBE = D_reference / D_test  [Level A — definition]

where the reference is typically ⁶⁰Co γ-rays (historically) or 6 MV photons (modern convention for particle therapy [D40-B78, Level B]). RBE depends on dose, dose rate, LET, tissue type, and endpoint — it is not a constant. For protons, RBE ≈ 1.1 at the Bragg peak (the physical basis is the slightly higher LET of protons vs photons, ~10–20 vs ~0.3 keV μm⁻¹ [Level B]); for carbon ions, RBE rises from ~1.0 in the entrance plateau to ~2–3 at the Bragg peak due to the high LET (~50–100 keV μm⁻¹) [Level B — clinical RBE models are under active development; see Jäkel 2011 [D40-B96] and Paganetti [D40-B78]]. The clinical use of RBE-weighted dose (Gy(RBE)) in proton/carbon planning is standard but the underlying models carry Level C uncertainty — a key open problem (§11.4) [Level C].

### 5.8.5 OER = D_nitrogen/D_oxygen

The **oxygen enhancement ratio** is the ratio of doses required for the same effect under nitrogen (anoxic) vs oxygen (normoxic) conditions:

OER = D_nitrogen / D_oxygen  [Level A — definition]

For low-LET radiation (photons, electrons), OER ≈ 2.5–3.0 at high doses, decreasing to ~1 at very low doses (<~0.5 Gy per fraction) because the oxygen effect requires the quadratic (pairwise) component of the LQ model — oxygen fixes radiation-induced free-radical damage, and this fixation requires two nearby radicals (the β term) [D40-B79, B80, Level B]. For high-LET radiation (protons at Bragg peak, carbon ions), OER ≈ 1.1–1.5 — the reduced OER is part of the rationale for particle therapy in hypoxic tumors [Level B]. The OER's dose-dependence means it cannot be a single number: the LQ-consistent form is OER(D) = (α + βD)/(α_ox + β_ox·D) with subscript ox denoting oxygenated parameters [Level A for LQ framework; Level B for typical values]. Hypoxia is a major cause of radioresistance in solid tumors; OER modeling informs hypoxia-targeted strategies [D40-B79, Level B].

**Worked Example 5.4 — LQ model: fractionation and EQD2, with unit check.** Compare two regimens for a tumor (α/β = 10 Gy) and late-responding tissue (α/β = 3 Gy): A: 30 fractions × 2 Gy (conventional); B: 5 fractions × 12 Gy (SBRT). *Step 1 (BED, tumor):* A: 30×2×(1+2/10) = 72 Gy₁₀; B: 5×12×(1+12/10) = 132 Gy₁₀. *Unit check:* Gy × dimensionless = Gy ✓. *Step 2 (EQD2, tumor):* A: 72/1.2 = 60 Gy; B: 132/1.2 = 110 Gy. *Step 3 (BED, late tissue):* A: 60×(1+2/3) = 100 Gy₃; B: 60×(1+12/3) = 300 Gy₃. *Step 4 (EQD2, late tissue):* A: 100/1.667 = 60 Gy; B: 300/1.667 = 180 Gy. *Interpretation:* B delivers 110 Gy EQD2 to tumor vs 60 Gy for A — nearly double the biological effect — but 180 Gy EQD2 to late tissue vs 60 Gy — triple the late-tissue BED. The therapeutic ratio worsens from 0.72 to 0.44, meaning SBRT's advantage comes from geometric precision (small margins, steep falloff), not a better biological ratio at α/β = 10/3. If the tumor α/β were ~3 (as some prostate data suggest), the ratio would change — the α/β uncertainty is the dominant modeling uncertainty in hypofractionation [Level B]. *Note:* the LQ model is validated for dose per fraction up to ~15–20 Gy; beyond that (FLASH ultra-high dose rates [D40-B117, B119, Level D mechanism], single fractions >20 Gy) its validity is unconfirmed [Level C — see §11.4].

## 5.9 Protection quantities

### 5.9.1 Committed dose

The **committed effective dose** (or committed equivalent dose to an organ) accounts for dose delivered over the entire future lifetime from an intake of radioactive material: H_T(τ) = ∫₀^τ Ḋ_T(t) dt where τ is the commitment period (50 years for workers, 70 years for the public per ICRP convention [D40-B57, Level A]). For internally deposited radionuclides, the dose accumulates as the material decays and is cleared biologically; for external exposure the commitment is effectively the exposure duration. The formalism connects internal dosimetry (MIRD, Part 7 §7.10) to protection quantities: the cumulated activity Ã = ∫A(t)dt of §3.5 is the input, and the committed dose is the Ã-weighted sum over source organs and emissions [D40-B64, B65, B57, Level A].

### 5.9.2 Equivalent dose to organs H_T

The **equivalent dose** to organ T is H_T = Σ_R w_R · D_{T,R} where w_R is the radiation weighting factor (photons/electrons w_R = 1, alphas w_R = 20, neutrons energy-dependent 2.5–20 per ICRP 103 [D40-B57, Level A]) and D_{T,R} is the mean absorbed dose to organ T from radiation type R. H_T has units of sievert (Sv) and is the protection quantity for stochastic effects (cancer, hereditary) — it converts physical dose (Gy) to biologically weighted dose. The committed equivalent dose H_T(τ) extends this to internal exposure over the commitment period. For medical exposure, H_T is computed for the irradiated organs and used in risk-benefit assessment [D40-B57, B60, Level A].

### 5.9.3 Effective dose E

The **effective dose** is the tissue-weighted sum of equivalent doses:

E = Σ_T w_T · H_T  [Level A]

where w_T are ICRP 103 tissue weighting factors (breast, lung, colon, stomach, red bone marrow each 0.12; remainder tissues 0.12 total; gonads 0.08; bladder, esophagus, liver, thyroid each 0.04; skin, bone surfaces, brain, salivary each 0.01 — summing to 1.0 [D40-B57, Level A; ICRP 140 revision for radiopharmaceutical therapy contexts noted in bibliography [D40-B59]]). E represents the total stochastic detriment to the exposed individual and is used for: (i) regulatory compliance (dose limits); (ii) comparison of exposure scenarios; (iii) epidemiological risk estimates. Its limitations are well-documented: it is a population-average construct, not a measure of individual risk; it can mislead for highly non-uniform exposures (a single-organ dose from interventional radiology produces a small E despite high local dose); and it is not intended for medical patient dose assessment where organ doses are more informative [D40-B57, B70, Level A for definition; Level B for limitations].

### 5.9.4 Dose limits

ICRP 103 recommends dose limits [D40-B57, Level A]:
- **Public:** effective dose ≤ 1 mSv per year for continuous exposure.
- **Occupational:** effective dose ≤ 20 mSv per year averaged over 5 years, with no single year exceeding 50 mSv; equivalent dose to lens of eye ≤ 20 mSv/y averaged over 5 years (no single year > 50 mSv); skin ≤ 500 mSv/y; extremities ≤ 500 mSv/y.
- **Medical exposure:** no dose limit applies to patients — the principle is **justification** (exposure must do more good than harm) and **optimization/ALARA** (doses kept as low as reasonably achievable consistent with the clinical purpose) — the fundamental distinction between *occupational* protection (dose limits) and *medical* exposure (justification + optimization) [D40-B53, B57, Level A].

The limits are recommendations, not physical laws — national regulations (e.g., US NRC 10 CFR 20, EU Directive 2013/59/Euratom) implement them with variations; medical physicists must apply the locally adopted values. The ICRP 140 report on radiopharmaceutical therapy [D40-B59] addresses specific guidance for nuclear-medicine therapy patients and caregivers; the correction of the earlier bibliographic misattribution is noted in the bibliography entry [D40-B59, Level A for existence; Level B for content].

## 5.10 Equation catalog

### 5.10.1 Master table of governing equations

The following catalog indexes every governing equation introduced in Parts 3–5 with its symbol, units, validity domain, and derivation pointer. This is the reference table for Parts 6–14.

| # | Equation | Symbols (units) | Validity | Derivation pointer |
|---|----------|----------------|----------|--------------------|
| 1 | I(x) = I₀e^(−μx) | μ (m⁻¹), x (m) | Narrow-beam, uncollided fluence | §4.1.1, Poisson survival |
| 2 | HVL = ln2/μ; TVL = ln10/μ | μ (m⁻¹) | Any exponential attenuation | §4.1.3–4.1.4 |
| 3 | B(x,E) buildup factor | B (dimensionless) | Broad-beam, tabulated | §4.1.2 |
| 4 | N(t) = N₀e^(−λt); A = λN | λ (s⁻¹), A (Bq) | Ensemble decay | §4.2.1, §5.5.1 |
| 5 | λ = ln2/T½ | T½ (s) | Pure isotope | §4.2.2 |
| 6 | Bateman N_D(t) | λ_P, λ_D (s⁻¹) | Two-member chain | §4.2.5, §5.5.2 |
| 7 | Σ = ΣᵢNᵢσᵢ | Σ (m⁻¹), Nᵢ (m⁻³), σ (m²) | Mixture | §5.1.2 |
| 8 | μ = Σ_t·ρ (per species) | μ (m⁻¹), ρ (kg m⁻³) | Homogeneous medium | §5.1.3 |
| 9 | μ_tr/ρ = (μ/ρ)(E_tr/E) | μ_tr/ρ (m² kg⁻¹) | Photon energy transfer | §5.2.1 |
| 10 | μ_en/ρ = μ_tr/ρ − brems | μ_en/ρ (m² kg⁻¹) | Local absorption | §5.2.2 |
| 11 | K = Ψ(μ_tr/ρ); D = Ψ(μ_en/ρ) | Ψ (J m⁻²), K,D (Gy) | Under CPE/TCPE | §5.2, §4.1.5 |
| 12 | Bragg–Gray: D_med = D_cav·(μ_en/ρ)_med/(μ_en/ρ)_cav | ratios dimensionless | Small cavity, CPE | §5.3.1 |
| 13 | Spencer–Attix: D = ∫Φ(E)(S_col/ρ)_Δ dE | Φ, S (see §5.3.2) | Δ = 10 keV cutoff | §5.3.2 |
| 14 | D_w,Q = M_Q·N_D,w,Q0·k_Q | M (C), N (Gy C⁻¹), k_Q | TRS-398 | §5.3.3 |
| 15 | S = exp(−αD − βD²) | α (Gy⁻¹), β (Gy⁻²), D (Gy) | LQ model | §5.8.1 |
| 16 | BED = nd(1 + d/(α/β)) | n,d (—, Gy), α/β (Gy) | LQ fractionation | §5.8.2 |
| 17 | EQD2 = BED/(1 + 2/(α/β)) | EQD2 (Gy) | LQ conversion | §5.8.3 |
| 18 | RBE = D_ref/D_test | ratio (—) | Isobiological comparison | §5.8.4 |
| 19 | OER = D_N₂/D_O₂ | ratio (—) | LET- and dose-dependent | §5.8.5 |
| 20 | ω₀ = γB₀; f₀ = (γ/2π)B₀ | γ/2π = 42.577 MHz/T | MRI | §5.6.2 |
| 21 | Bloch equations (3-component) | T₁,T₂ (s), M (A m⁻¹) | Spin ensemble | §5.6.1 |
| 22 | Ernst: S ∝ sinα(1−e^(−TR/T₁))e^(−TE/T₂*) | TR,TE,T₁,T₂ (s), α (rad) | Steady-state GRE | §5.6.4 |
| 23 | Z = ρc | Z (Pa s m⁻¹), ρ (kg m⁻³), c (m s⁻¹) | Acoustic medium | §5.7.2 |
| 24 | R = [(Z₂−Z₁)/(Z₂+Z₁)]² | Z (MRayl) | Plane interface, normal incidence | §5.7.3 |
| 25 | Δf = 2f₀v cosθ/c | f₀ (Hz), v (m s⁻¹), c (m s⁻¹) | Moving reflector, Doppler | §5.7.4 |
| 26 | H_T = Σ_R w_R·D_{T,R} | w_R (—), D (Gy), H (Sv) | ICRP 103 weighting | §5.9.2 |
| 27 | E = Σ_T w_T·H_T | w_T (—) | ICRP 103 tissue weights | §5.9.3 |
| 28 | H_T(τ) = ∫₀^τ Ḋ_T dt | τ = 50 y (worker), 70 y (public) | Internal commitment | §5.9.1 |

### 5.10.2 Symbol/unit conventions

SI units are primary throughout: meters, kilograms, seconds, joules, becquerels (s⁻¹), grays (J kg⁻¹), sieverts (J kg⁻¹ weighted). Legacy units appear only in historical context and unit-conversion worked examples: roentgen (R), rad, rem, curie (Ci), mCi. Conversions: 1 R ≈ 8.77 mGy air kerma (Example 3.1); 1 Ci = 3.7×10¹⁰ Bq; 1 Gy = 100 rad; 1 Sv = 100 rem; 1 MeV cm² g⁻¹ = 1.602×10⁻¹⁴ J m² kg⁻¹ [D40-B115, Level A for SI definitions].

### 5.10.3 Derivation pointers

Each equation's derivation is located at the indicated section; the catalog serves as a navigational index rather than a re-derivation. Level B parameters carry stated validity domains and uncertainties; Level C items (e.g., RBE models for particles, LQ at extreme dose per fraction) are flagged inline and revisited in Part 11 (open problems) and Part 12 (reference archive). The catalog will be updated in Parts 6–14 as additional equations (dose algorithms, imaging reconstruction, protection formalism details) are introduced.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          5 (fundamental laws, principles & equations — COMPLETE)
CURRENT CHAPTER:       Ch. 5 (Part 5 complete)
COMPLETED SECTIONS:    Parts 1–5 complete (Inst-01 through Inst-05);
                       Part 5 §§5.1–5.10 all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–14 (see TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     8,648 (this installment, wc -w; cumulative ~40,305)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B5, B24–B27, B36, B38–B39,
                       B43, B47, B52–B53, B57–B60, B64–B65, B67–B70, B72, B75,
                       B78–B83, B86–B88, B92, B96–B97, B99–B100, B107,
                       B111–B112, B115–B121 range]
EQUATIONS DOCUMENTED:  σ(E); Σ = ΣᵢNᵢσᵢ; μ = Σ·ρ; τ ∝ Z³–⁴/E³;
                       Klein–Nishina dσ/dΩ; pair threshold 1.022 MeV;
                       Rayleigh coherent; photo-nuclear; μ_tr/ρ, μ_en/ρ;
                       K = Ψ(μ_tr/ρ); D = Ψ(μ_en/ρ) under CPE/TCPE;
                       Bragg–Gray; Spencer–Attix (Δ = 10 keV);
                       TRS-398 D_w,Q = M_Q·N_D,w,Q0·k_Q;
                       s_water,air ≈ 1.10–1.13; S_col vs S_rad;
                       E_c ≈ 7–8 MeV; R_CSDA = ∫dE/(S_col/ρ); Bragg peak;
                       LET_∞ vs LET_Δ; Bateman ingrowth; Bloch equations;
                       ω₀ = γB₀ (γ/2π = 42.577 MHz/T ¹H); Ernst equation;
                       Z = ρc; R = [(Z₂−Z₁)/(Z₂+Z₁)]²; Δf = 2f₀v cosθ/c;
                       S = exp(−αD − βD²); BED = nd(1+d/(α/β));
                       EQD2 = BED/(1+2/(α/β)); RBE = D_ref/D_test;
                       OER = D_N₂/D_O₂; H_T(τ); H_T = Σ w_R D_{T,R};
                       E = Σ w_T H_T; ICRP 103 dose limits
FIGURES DESCRIBED:     Figure 5.1 — photon interaction cross-sections vs energy
                       (water/lead, μ/ρ vs μ_en/ρ, K-edges, pair threshold);
                       Figure 5.2 — Bragg curves (10 MeV e⁻ vs 150 MeV p⁺
                       vs SOBP, depth-dose in water)
IMPORTANT CONCEPTS ESTABLISHED: cross-section hierarchy σ→Σ→μ; photoelectric
                       Z-scaling and contrast mechanism; Compton kinematics
                       and Compton edge; pair production and annihilation
                       photons; Rayleigh (fluence loss, no energy deposit);
                       photo-nuclear reactions; μ_tr vs μ_en vs μ; TCPE
                       validity domains; Bragg–Gray and Spencer–Attix
                       cavity theory; k_Q and TRS-398; stopping-power ratio;
                       collision vs radiative stopping; CSDA range and
                       practical range; Bragg peak and SOBP; LET_∞ vs
                       LET_Δ; RBE connection; Bateman ingrowth and
                       equilibrium regimes; Bloch equations and Larmor
                       precession; T₁/T₂/T₂* and Ernst equation; acoustic
                       impedance and reflection; Doppler shift and Nyquist;
                       LQ parameters (α/β values); BED/EQD2; RBE/OER;
                       committed dose and ICRP 103 protection quantities
WORKED EXAMPLES:       Example 5.1 — Co-60 energy transfer to dose
                       (μ_en/ρ ≈ 0.029 cm² g⁻¹ → D = 2.9 mGy per J m⁻²;
                       μ_en/μ_tr ≈ 0.935; unit checks);
                       Example 5.2 — Farmer chamber dosimetry (M = 2 nC,
                       N_D,w = 5×10⁷ Gy C⁻¹, k_Q = 0.990 → D = 9.90 cGy;
                       air-kerma check ~10.1 cGy; unit checks);
                       Example 5.3 — ultrasound Doppler (f₀ = 3 MHz,
                       v = 0.8 m s⁻¹, θ = 60° → Δf = 1.56 kHz; v_max =
                       1.28 m s⁻¹; tissue–bone R = 39%; unit checks);
                       Example 5.4 — LQ fractionation (30×2 Gy vs 5×12 Gy:
                       tumor EQD2 60 vs 110 Gy; late tissue EQD2 60 vs
                       180 Gy; therapeutic ratio worsens 0.72→0.44;
                       unit checks)
CROSS-REFERENCES CREATED: D23 (nuclear decay), D38 (radiobiology depth:
                       DNA repair, target theory), D41 (detectors), D42
                       (computational dosimetry), D45 (accelerator physics),
                       Part 6 §6.x (interaction models, LQ framework),
                       Part 7 §7.9–7.10 (radiopharmaceuticals/MIRD, particle
                       therapy), Part 8 §8.x (dosimetry protocols),
                       Part 9 §9.x (protection formalism, shielding),
                       Part 10 §10.x (MRI/ultrasound sequence design),
                       Part 11 (RBE uncertainty, FLASH-LQ validity)
UNRESOLVED RESEARCH QUESTIONS: RBE model validity for protons/carbon in
                       vivo (Level C); LQ validity at extreme dose per
                       fraction and FLASH dose rates (Level C); α/β values
                       for specific tumors (Level C); OER dose-dependence
                       (Level B); MRI safety-limit biology (Level C);
                       FLASH mechanism (Level D)
KNOWN ERRORS REQUIRING REVIEW: μ_en/ρ for water at 1.25 MeV flagged Level
                       B — verify against NIST XCOM; CSDA ranges flagged
                       Level B — verify against ESTAR; ultrasound
                       impedances flagged Level B — tissue-dependent;
                       ICRP 103 dose limits flagged Level B — verify
                       current ICRP 140/149 revisions before regulatory
                       use; α/β values flagged Level B — population
                       averages with wide confidence intervals
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-06.md — Part 6
                       (theoretical frameworks and models, §§6.1–6.x per
                       TOC_AND_ALLOCATION.md): photon interaction models
                       (photoelectric, Compton, pair, coherent), electron
                       transport models (condensed history, CSDA,
                       Fokker–Planck), cavity-theory models, LQ and
                       alternative radiobiology models (LQ-L, TCP/NTCP),
                       MRI signal models, ultrasound imaging models,
                       dose-calculation algorithm models (pencil-beam,
                       superposition, collapsed-cone, MC), and imaging
                       reconstruction models. Target ~8,000 words per TOC.
                       NOTE: ICRP 140 (radiopharmaceutical therapy, 2019) is
                       confirmed in-domain [D40-B59]; ICRP 149 (2021)
                       occupational guidance relevant for Part 9 — flag
                       for Part 12 reference archive.
```
