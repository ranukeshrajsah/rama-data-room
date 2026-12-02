---
title: "PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/installments/PHYS-D41-Inst-15.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D41
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 41
domain_title: Experimental Physics
version: "2.0 (FINAL installment)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (REVISED — see target-revision note; cumulative"
---
# PHYSICS DOMAIN 41 — EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D41
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          41
DOMAIN TITLE:           Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.0 (FINAL installment)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (REVISED — see target-revision note; cumulative
                        actual exceeded original target at Inst-13)
ACTUAL WORD COUNT:      6,619 (this installment, wc -w; cumulative 106,218 in continuity record)
COMPLETION STATUS:      PROSE COMPLETE — Installment 15 (Part 13 Reference
                        Archive §§13.1–13.12; Part 14 Critical Synthesis
                        §§14.1–14.6; Part 15 Bibliography & Gap Closure).
                        ALL 15 PARTS COMPLETE. Audit stage is next.
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–12 complete — measurement theory (Parts 3–4),
                        detector physics (Part 5), inference practice (Part 6),
                        phenomena (Part 7), practice (Part 8), applications
                        (Part 9), advanced topics (Part 10), comparative audit
                        (Part 11), frontier map (Part 12)
RELATED DOMAINS:        PHYS-D04 (metrology foundations), PHYS-D42 (ML methods),
                        PHYS-D20/D25 (quantum measurement foundations),
                        PHYS-D45 (accelerator/facility physics), PHYS-D05
                        (philosophy of science), PHYS-D40/D43 (safety/industry)
PRIMARY SOURCES:        Detector texts [D41-B29–B44]; quantum detectors
                        [D41-B26–B28]; metrology suite [D41-B45–B51, B60, B69];
                        HEP infrastructure [D41-B55–B59]; statistics
                        [D41-B52–B54]; history/philosophy [D41-B61–B68];
                        primary-method papers [D41-B71–B79]
SECONDARY SOURCES:      SRIM [D41-B75]; IEEE ADC standard [D41-B74];
                        IAEA [D41-B50, B70]; CODATA [D41-B48]; SI brochure
                        [D41-B47]
KNOWN LIMITATIONS:      All Parts 1–12 limitations stand; Part 13 values are
                        class-level typicals (Level B/C) unless tagged;
                        Part 15 records the residual named-but-uncited
                        register — a defined corpus of frontier literature
                        (accelerator TDRs, LGAD/ML-trigger papers, quantum-
                        measurement formalism, standards detail) that lacks
                        bibliography keys and is handed to the audit stage;
                        [D41-B24] permanently waived (unverifiable).
NEXT INSTALLMENT:       NONE — prose series complete; next stage is the
                        independent AUDIT per STANDARDS_ADDENDUM S4
                        (standards/AUDIT_PROMPT.md)
```

**Installment:** 15 (FINAL) · **Parts covered:** Part 13 §§13.1–13.12 (Reference & Technical Archive, compressed), Part 14 §§14.1–14.6 (Critical Synthesis), Part 15 §§15.1–15.3 (Bibliography consolidation + citation-gap closure) · **Evidence classification:** Levels A–E marked per Master Directive §7 and STANDARDS_ADDENDUM S2.

**Citation convention:** References use bibliography keys [D41-Bnn] from `plan/BIBLIOGRAPHY.md`. Part 15 closes the citation architecture: every key B1–B79 is registered below; every named-but-uncited item carried through Inst-01–14 is either resolved (keys B71–B79), permanently waived ([D41-B24]), or recorded in the residual named-uncited register (§15.3) for the audit stage. No new citations are introduced in Parts 13–14 beyond the existing key set.

**Target-revision note (binding for metadata):** cumulative actual word count stood at 99,599 after Inst-14 — ~133% of the 75,000-word target. Per MASTER_DIRECTIVE §"Never mistake the completion of a document for the completion of knowledge" and the Inst-13/14 precedent, Parts 13–15 were executed as efficient/compressed installments: Part 13 condenses the archive to lookup tables rather than re-deriving content already established in Parts 1–12; Part 14 synthesizes rather than extends; Part 15 consolidates rather than re-annotates. The de facto corpus total lands near ~106k words; `target_words` remains 75,000 as the *planned* target with this revision recorded in `notes`; `actual_words` records the true cumulative figure.

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

Part 13 is a lookup layer, not a narrative. Everything of substance was derived and argued in Parts 1–12; this part consolidates the referents — terms, equations, symbols, constants, units, performance figures, timelines, institutions, and textbooks — into a single archive so that any claim earlier in the treatise can be resolved to a definition, a formula, or a source in one step. Compressed by design: where an entry would require more than a few lines, the entry points to the section that owns the detail.

## 13.1 Glossary (compressed)

The treatise's terminology was built term-by-term in Part 3 (§§3.1–3.10) and exercised in Parts 4–12. The compressed registry below groups ~110 terms by subsystem; full definitions live in §3.1–3.10 and the cited sections. Keys: measurand vocabulary (§3.1); signal vocabulary (§3.2); detector performance (§3.3–3.4); calibration/metrology (§3.5); statistics (§3.6); detector physics (§3.7); beams (§3.8); cryo/vacuum (§3.9); distinctions §3.10.

**Measurement vocabulary.** *Observable* — a physical quantity that can be measured. *Measurand* — the specific quantity intended to be measured (VIM [D41-B46]). *Measurement result* — the set of values assigned plus their uncertainties. *Uncertainty* — non-negative parameter characterizing the dispersion of values; *standard uncertainty* u, *combined* u_c, *expanded* U = k·u_c (GUM [D41-B45]). *Type A* — evaluated by statistical analysis of repeated observations; *Type B* — by other means (calibration certificates, manufacturer data, judgment). *Coverage factor* k (typically 2, ~95% for near-Gaussian). *Traceability* — property of a measurement result whereby it can be related to a reference through a documented unbroken chain of calibrations [D41-B45–B47, B60]. *Calibration* vs *standardization* vs *verification* (§6.3): calibration quantifies the relationship; standardization sets conformity to a specification; verification checks adequacy for a stated use. *Uncertainty budget* — the tabulated sum of all contributing uncertainty sources with sensitivities.

**Signal and detector performance.** *Signal* — the measurand's representation in the measurement chain; *noise* — everything else (§3.2). *Sensitivity* — smallest detectable change; *resolution* — smallest distinguishable difference; *accuracy* — closeness to truth; *precision* — closeness of repeated values (§3.2). *Efficiency* — fraction of true events detected; *acceptance* — fraction of phase space the detector covers; *fiducial volume* — the region where response is calibrated; *deadtime* — lost live time after an event; *pileup* — overlapping events; *occupancy* — fraction of channels/channels-per-event in use (§3.3). *Energy resolution* σ_E/E, *timing resolution* σ_t, *position resolution*, *momentum resolution* σ_p/p (§3.4). *FWHM* — full width at half maximum = 2.355σ for Gaussian; the standard resolution figure in spectroscopy.

**Detector-physics terms.** *Depletion region* — field-free-ish zone swept of carriers in a reverse-biased junction; *full depletion* — when the depletion width equals the detector thickness. *Charge collection* — fraction of created charge reaching the electrodes; *collection time*; *trapping* — charge loss to defects. *Gain* — signal multiplication (gas avalanche M, PMT dynode chain G = δⁿ, APD/SiPM); *excess noise factor* F (McIntyre [D41-B71]); *quenching* — scintillator light-yield suppression for heavily ionizing particles (Birks [D41-B79]); *afterpulsing*, *crosstalk* (§3.7). *W-value* — mean energy per electron–hole pair; *Fano factor* — variance suppression in pair creation. *dE/dx* — specific energy loss (Bethe–Bloch); *Landau distribution* — straggling tail for thin absorbers; *critical energy* E_c and *radiation length* X₀ — electromagnetic-shower scales; *Molière radius** R_M — lateral shower scale (§5.3).

**Beam and facility terms.** *Emittance* ε — phase-space area occupied by the beam; *normalized emittance* ε_n = βγε (relativistic invariant); *Twiss parameters* β, α, γ — envelope description; *acceptance** — beam phase-space area the machine transmits (distinct from detector acceptance, §3.10); *dispersion* D = dx/dδ; *chromaticity* ξ = ∂Q/∂δ; *brightness* B_n = I/(ε_nx ε_ny); *β*** — amplitude function at the interaction point; *luminosity* L — collision rate per cross-section (§3.8).

**Cryogenics and vacuum.** *mK regimes*: 77 K LN₂, 4.2 K LHe bath, 2.17 K superfluid λ-point, ~10–30 mK dilution-fridge base (§3.9). *Quench* — superconducting magnet's sudden normal transition (§7.9). *Outgassing* — surface release of absorbed gas; *permeation* — diffusion through bulk material; *virtual leak* — trapped gas volume released slowly; *bake-out** — elevated-temperature desorption cycle (§7.10). *Mean free path* λ = 1/(nσ); *Knudsen number* Kn = λ/L; *molecular flow* — free-molecule regime with C = ¼⟨v⟩A; *conductance* C; *pumping speed** S; *base pressure** P_base = Q_load/S_eff (§5.11).

**Statistical terms.** *Estimator* — function of data estimating a parameter; *bias*, *variance*, *consistency*, *efficiency* (§4.2). *Fisher information* I(θ); *Cramér–Rao bound* Var(θ̂) ≥ 1/I. *χ²*, *likelihood*, *profile likelihood*, *Wilks' theorem* (§4.4–4.5). *Prior*, *posterior*, *credible interval*, *marginalization*, *hierarchical model* (§4.6). *p-value*, *coverage*, *CLs* [D41-B53], *Feldman–Cousins ordering*, *look-elsewhere/trials factor* (§4.13, §6.6). *Blind analysis** — hidden signal region protocol (§6.8).

## 13.2 Equation index

The consolidated equation registry is Table 5.1 (§5.14) — 25 cataloged equations covering signal chain (§5.1), sampling/quantization (§5.2), interaction physics (§5.3), semiconductor (§5.4), gas (§5.5), scintillator (§5.6), photodetector (§5.7), tracking (§5.8), calorimetry (§5.9), beam dynamics (§5.10), vacuum (§5.11), cryogenics (§5.12), and statistics (§5.13). Entries below add the practice-level relations developed in Parts 6–10 that are used but not cataloged in Table 5.1; each names its owning section.

| Relation | Section | Validity domain |
|---|---|---|
| u_c² = Σcᵢ²uᵢ² + 2Σcov (GUM propagation) | §8.3 | any well-characterized model |
| U = k·u_c | §8.3 | k=2 ≈ 95% near-Gaussian |
| N_pe = N_γ·QE·(light collection); σ_E/E ≈ 1/√N_pe | §8.9, §9.1 | photostatistics floor only |
| TOF separation Δt = (L/c)(1/β_K − 1/β_π) | §8.10 | ultra-relativistic limit, fixed L |
| E = a·ch + b (energy calibration line) | §8.9 | photopeak-dominated regime |
| r_true = r_obs/(1 − r_obs·τ) (non-paralyzable) | §4.11 | τ ≪ 1/r_obs |
| p_global = 1 − (1 − p)^N (trials factor) | §4.13 | independent searches |
| ε(He-3) = 1 − e^(−nσL); σ(²³⁴U fission) = 585 b | §10.11 | thermal neutrons, thin-target approx |
| σ_t ≈ σ_V/(dV/dt) (timing from slew rate) | §10.8 | leading-order timing jitter |
| A = (N↑ − N↓)/(N↑ + N↓) (polarization asymmetry) | §10.9 | polarized beam, analyzing power known |
| θ₀ = (13.6 MeV/βpc)√(x/X₀)[1 + 0.038 ln(x/X₀)] | §5.8 (Highland [D41-B76]) | small-angle, high-energy |
| POVM completeness ΣE_k = I; p_k = Tr(ρE_k) | §6.2 | quantum measurement framework → D20/D25 |
| DPHEP preservation levels 0–4 | §6.9 | institutional tiers, not formulas |
| ΔE_TES ≈ 2.355·√(4k_BT²C) | §10.3 (worked) | ideal TES floor, illustrative |

Units: every cataloged entry carries SI or stated engineering units; the engineering-unit conventions (keV, FWHM, ps, mm, T, fC, mbar) are fixed in §13.5.

## 13.3 Symbol index

Compact symbol → meaning registry (context resolves overloads; full development in the owning section):

- *a, b, c* — calorimeter resolution coefficients (§5.9); *A* — activity (Bq), mass number, acceptance — context (§8.7, §3.3)
- *B* — magnetic field (T); *B_n* — normalized brightness (§5.10)
- *C* — conductance (m³/s), capacitance (pF/F), Cherenkov angle cos θ_c = 1/(nβ) — context (§5.11, §7.1)
- *d* — detector thickness/depletion width (§5.4); *D* — dispersion (§5.10), diffusion coefficient (§7.2), dose (§8.18)
- *E* — energy (eV/keV/MeV); *E_c* — critical energy; *ε* — emittance, efficiency, permittivity — context (§5.10, §3.3, §5.4)
- *F* — Fano factor, excess noise factor, force — context (§5.6, §5.7, §4.3)
- *g* — statistical weight / gravitational acceleration / gain element — context (§4.1, §5.7)
- *G* — PMT dynode gain; *G* (étendue) — optical throughput (§5.7, §3.8)
- *h* — Planck constant; *H* — Hamiltonian/transfer matrix — context (§13.4, §4.8)
- *I* — current, Fisher information, beam current — context (§4.2, §5.10)
- *k* — coverage factor, Boltzmann constant k_B, Birks constant k_B — context (§8.3, §13.4, §5.6)
- *L* — length, luminosity, likelihood, inductance, radiation length X₀ vs L — context (§5.8, §5.9, §5.10)
- *M* — avalanche gain, molar mass — context (§5.5, §8.7)
- *N* — counts, number density, neutron number — context (§4.1, §5.11, §8.7)
- *n* — refractive index, number density, dynode count — context (§7.1, §5.11, §5.7)
- *p* — momentum (GeV/c), probability, p-value — context (§5.8, §4.1)
- *Q* — charge (fC/C), heat load (W), source strength (Pa·m³/s) — context (§5.4, §5.12, §5.11)
- *R* — resistance, range, resolution function, rejection factor — context (§5.8, §5.11, §6.4)
- *S* — signal, sampling rate, pumping speed, entropy — context (§3.2, §5.2, §5.11)
- *T* — temperature (K), period (s), transmission — context (§13.4, §4.1)
- *u* — standard uncertainty; *U* — expanded uncertainty (§3.5)
- *v* — drift velocity, beam velocity β = v/c, quench voltage — context (§5.5, §5.8, §8.13)
- *W* — W-value, Lambert W / bandwidth, depletion width — context (§5.5, §4.12, §5.4)
- *X₀* — radiation length (§5.3); *x/X₀* — material budget in radiation lengths
- *α, β, γ* — Twiss functions; *α* — fine-structure constant, Townsend coefficient, TES α — context (§5.10, §13.4, §5.5, §10.3)
- *β*** — Twiss β at IP; *β, γ* relativistic factors (§5.10, §5.8)
- *Δt, ΔE, Δx* — timing/energy/position resolution or difference (§4.x, §5.4)
- *ε_n* — normalized emittance; *η* — collection efficiency, secondary-emission/attachment coefficient, eta meson — context (§3.7, §5.5)
- *θ* — scattering angle, parameter vector, θ₀ Highland constant — context (§5.8, §4.x)
- *κ* — thermal conductivity, spring constant, curvature — context (§5.12, §8.17)
- *λ* — mean free path, wavelength, decay constant, CP parameter — context (§5.11, §7.1, §8.7)
- *μ* — mobility, chemical potential, permeability — context (§5.4, §5.5)
- *ν* — frequency, filling factor (quantum Hall) — context (§4.7, §9.6)
- *ρ* — density, correlation coefficient, queue utilization — context (§4.10, §4.12)
- *σ* — cross-section, standard deviation, conductivity — context (§5.11, §4.x)
- *τ* — deadtime, shaping time, lifetime — context (§4.11, §5.1, §8.7)
- *φ* — fluence, phase, flux — context (§10.7, §4.7)
- *χ²* — chi-square statistic/distribution (§4.4)
- *Ω* — solid angle; *ω* — angular frequency (§3.8, §4.7)

## 13.4 Physical constants (CODATA)

Authoritative values [D41-B48] (CODATA 2018 adjustment, RMP 93 (2021) 025010; 2022 update at BIPM [D41-B47]). Post-2019 SI: h, e, k_B, N_A are *exact*; c, μ₀-via-α, m_e are measured/measurand-bearing.

| Constant | Symbol | Value | Unit | Relative unc. (class) |
|---|---|---|---|---|
| Speed of light in vacuum | c | 299,792,458 | m/s | exact |
| Planck constant | h | 6.62607015×10⁻³⁴ | J·s | exact (2019 SI) |
| Reduced Planck | ħ = h/2π | 1.054571817×10⁻³⁴ | J·s | exact-derived |
| Elementary charge | e | 1.602176634×10⁻¹⁹ | C | exact (2019 SI) |
| Electron mass | m_e | 9.1093837015×10⁻³¹ | kg | ~3×10⁻¹⁰ |
| Boltzmann constant | k_B | 1.380649×10⁻²³ | J/K | exact (2019 SI) |
| Avogadro constant | N_A | 6.02214076×10²³ | mol⁻¹ | exact (2019 SI) |
| Vacuum permeability | μ₀ | 1.25663706212×10⁻⁶ | N/A² | ~2×10⁻¹⁰ |
| Fine-structure | α | 7.2973525693×10⁻³ | — | ~1.5×10⁻¹⁰ |
| Electron-volt | eV | 1.602176634×10⁻¹⁹ | J | exact-derived |
| Atomic mass unit | u | 1.66053906660×10⁻²⁷ | kg | ~3×10⁻¹⁰ |
| Gravitational constant | G | 6.67430×10⁻¹¹ | m³/(kg·s²) | ~2.2×10⁻⁵ |
| Stefan–Boltzmann | σ | 5.670374419×10⁻⁸ | W/(m²·K⁴) | ~2×10⁻¹⁰ |
| Silicon bandgap | E_g | 1.12 (300 K) | eV | Level B typical |
| e–h pair creation (Si) | W | ~3.6 | eV/pair | Level B typical |
| ²³⁸U half-life | t_½ | 4.468×10⁹ | yr | Level B |
| ⁶⁰Co half-life | t_½ | 5.2714 | yr | Level B |

## 13.5 SI units and detector-convention units

**SI base (post-2019 [D41-B47]):** meter (c, Cs), kilogram (h via Kibble balance), second (Cs), ampere (e via single-electron transport/Josephson–Hall chain), kelvin (k_B), mole (N_A), candela (cryogenic radiometer). Derived units used throughout: eV (energy, 1 eV = e joules exactly), Hz, Bq = s⁻¹, Gy = J/kg, Sv = J/kg·w_R.

**Detector conventions:** energy in eV/keV/MeV with FWHM or σ stated; timing in ps/ns; position in μm/mm; charge in fC/pC; gain dimensionless; fields in V/cm or T; pressures in Pa (SI) or mbar/Torr (engineering, 1 mbar = 100 Pa; 1 Torr ≈ 133.3 Pa); fluence n_eq/cm² for displacement damage; rates in Hz or s⁻¹ with livetime stated. Cross-sections in barns (1 b = 10⁻²⁸ m²) — ²³⁵U thermal fission 585 b, ²³⁸U 2.7 b, ³He(n,p) 5333 b at 0.025 eV (§10.11).

## 13.6 Detector performance reference table

Class-level typicals only — Level B/C unless noted; per-device values require vendor/TDR citations on the residual register (§15.3). Consistent with the §11.2 matrix and Part-12 frontier notes.

| Detector class | Energy res. (class) | Timing (class) | Position | Rate limit (class) | Maturity |
|---|---|---|---|---|---|
| Silicon microstrip/pixel | ~0.3–1% MIP dE/dx; FWHM ~2–5 keV @5.9 keV class | ~ns | ~5–50 μm | ~MHz/cm² | production |
| HPGe coaxial | ~0.1% FWHM @1.33 MeV | ~μs (poor timing) | — | low (spectroscopy) | production |
| Gas (MWPC/drift/TPC) | ~15–25% FWHM @5.9 keV (gas W-value) | ~ns–μs | ~100–500 μm | ~kHz–MHz | production |
| Scintillator+PMT | ~6–8% @662 keV (NaI); ~4–5% (LaBr₃) | ~ns | cm (γ), mm (with SiPM arrays) | ~MHz | production |
| SiPM-readout scint. | ~5–8% class | ~1 ns | mm | ~MHz | production |
| Sampling EM calorimeter | σ/E ≈ a/√E⊕b⊕c/E; a~10–20%/√GeV | ~ns | ~cm⊕5 | ~10–100 MHz | production |
| Hadronic calorimeter | ~50–100%/√E class | ~ns | ~10 cm | high | production |
| LGAD (4D tracker) | dE/dx + ToA | ~30–50 ps | ~10–50 μm | high (HL-LHC) | R&D→production |
| TES microcalorimeter | ~2–10 eV FWHM | ~μs | array | kHz-class | niche |
| SNSPD | single-photon, η>90% class | ~ps jitter | fiber-coupled | ~MHz | niche–imaging |
| MKID | photon-number resolving | ~μs | array | multiplexed | R&D |
| Bubble/spark (historic) | photographic | ~μs | ~mm | low | obsolete |
| BF₃/³He proportional | thermal-neutron ε~99% @4 atm,10 cm (worked §10.11) | ~μs | cm | moderate | production (³He supply crisis → §10.11) |

## 13.7 Vacuum and cryogenics parameter tables

**Vacuum regimes** (§5.11, §8.14): rough (10⁵–10³ Pa) → HV (10³–10⁻¹ Pa) → UHV (10⁻¹–10⁻⁷ Pa). λ(air, 300 K, 10⁻³ Pa) ≈ 66 m → molecular flow established; Kn = λ/L. Conductance aperture 10 mm: C = ¼⟨v⟩A ≈ 9.3 L/s (N₂ @300 K); series balance 1/S_eff = 1/S_pump + 1/C. Bake-out 150–250 °C; RGA cracking-pattern table in §8.14. Materials: 304/316L electropolished, CF flanges, copper gaskets; ASTM E595-class outgassing (named, uncited — §15.3).

**Cryogenics** (§5.12, §8.13): LN₂ 77 K; LHe 4.2 K bath; superfluid λ-point 2.17 K; dilution base ~10–30 mK. Q̇_rad = εσA(T_h⁴−T_c⁴) (T_c⁴ suppression: 300→4 K removes ~10⁻⁸ of room-temperature load per unit emissivity); Q̇_cond = κ̄(A/L)ΔT with sapphire/sapphire-stack low-κ supports; Kapitza R_K = ΔT/Q̇ across bonded interfaces (worked ~2 mK/μW on 1 mm²); COP ≤ T_c/(T_h−T_c) bounds dilution cooling; boil-off ṁ = Q̇/L_v (LHe L_v ≈ 2.6 kJ/L → worked ~16.5 L/day at 0.5 W on 500 L, ~3.3%/day). Thermometry: RuO₂/Cernox/³He vapor pressure, ITS-90/PLTS traceable (§8.13). Quench: U = ½LI² stored energy, τ = L/R dump, dump resistor + heaters (§8.13, §7.9).

## 13.8 Statistical tables (recipes, not re-derivations)

Full derivations in Part 4; recipes here.

- **Gaussian:** u_c = √(Σcᵢ²uᵢ²); U = 2u_c ≈ 95%; χ² = Σ((yᵢ−fᵢ)/σᵢ)² with ν = N − p; p(gof) from χ²_ν tables/software.
- **Poisson counting:** rate r̂ = N/T, u(r̂) = √N/T; Garwood/χ²-based exact intervals (worked Inst-07 §6.1); Bayesian Gamma posterior (worked Inst-07).
- **Rare events:** CLs = p_{s+b}/(1−p_b) [D41-B53]; Feldman–Cousins ordering for small samples [D41-B53]; trials factor p_global = 1−(1−p)^N_eff; 5σ convention for discovery claims (§4.13, §6.6).
- **Fit diagnostics:** pulls (yᵢ−fᵢ)/σᵢ ~ N(0,1) under correct model; χ²/ndf ≈ 1; residual-vs-fit plots reveal unmodeled structure (§8.16).
- **Deadtime:** non-paralyzable r_true = r_obs/(1−r_obs·τ); paralyzable r_o = r_t e^(−r_t τ); pulser diagnostic distinguishes (§4.11).
- **Reference tables:** χ² quantiles, Poisson cumulative tables, Student-t, F-distribution — standard texts [D41-B42, B43, B52, B54].

## 13.9 Historical timeline of the experimental method (condensed)

Full narrative in Part 2; date-anchored skeleton:

1620 Bacon *Novum Organum* → 1638 Galileo *Discorsi* → 1661 Boyle *Sceptical Chymist* → 1665 Hooke *Micrographia* → 1670s Newton/Huygens pendulum-clock precision → 1672–1727 Newton optics experiments → 1798 Cavendish G → 1840s Joule mechanical equivalent → 1849 Fizeau / 1862 Foucault light speed → 1881 Michelson / 1887 Michelson–Morley → 1896 Becquerel radioactivity → 1908–1913 Geiger–Marsden + Geiger counter + Wilson chamber → 1909–1913 Millikan oil drop → 1923 Compton → 1932 Cockcroft–Walton + Van de Graaff + Lawrence cyclotron → 1933–34 Frisch–Petry coincidences → 1930s–50s bubble chamber (1952 Glaser) → 1954 spark chamber (Conversi–Pancini–Piccioni) → 1969–70 CCD (Boyle–Smith) → 1974 TPC (Nygren) → 1980s silicon microstrips → 1990s collider-detector era (LEP/Tevatron) → 1995 TES (Irwin) → 2001 SNSPD (Gol'tsman) → 2009 DPHEP → 2019 SI redefinition → 2020s HL-LHC/triggerless DAQ/quantum-detector maturation.

## 13.10 Key institutions

| Institution | Role | Key |
|---|---|---|
| BIPM (Sèvres) | SI definitions, KCDB, key comparisons | [D41-B47, B60] |
| NIST (Gaithersburg) | US NMI; primary standards, SRMs, calibration services | [D41-B49, B69] |
| PTB (Braunschweig) | German NMI; Kibble balance lineage | [D41-B60] |
| NPL, NRC, others | National metrology institutes in CIPM MRA | [D41-B46, B60] |
| CERN | Collider experiments, LHC detector program, Open Data | [D41-B55, B58, B59] |
| IAEA | Safeguards, dosimetry TRS, calibration-source guidance | [D41-B50, B70] |
| CODATA Task Group | Fundamental-constant adjustments | [D41-B48] |
| JCGM (BIPM working group) | GUM/VIM documents | [D41-B45, B46] |
| IEEE | Instrumentation standards (ADC 1241 etc.) | [D41-B74] |
| ASTM/ISO | Materials (E595), cleanrooms (14644), QMS (17025) | §15.3 register |
| APS/APS journals | Physics publication infrastructure | §15.3 |
| DPHEP (ICFA) | Data-preservation policy | [D41-B56] |

## 13.11 Landmark experiments timeline (measurement-credibility anchors)

Part 2 owns the full history; anchors most cited later in the corpus: Cavendish G (1798, first precision weak-force constant); Joule paddle-wheel (1840s); Fizeau/Foucault c (1849/1862); Michelson–Morley null (1887 — systematic control exemplar); Becquerel (1896); Geiger–Marsden (1908–1913 — statistics as discovery); Millikan (1913 — single-charge quantization, with documented data-selection caveat §2.12); Compton coincidence (1923+); Cockcroft–Walton (1932 — first artificial disintegration); Lawrence cyclotron (1932); Frisch–Petry coincidences (1933–34); Glaser bubble chamber (1952–53); spark chamber (1954); CCD (1969–70); TPC (1974); silicon strips (1980s); LHC detector era (1990s–); TES/SNSPD quantum detectors (1995/2001); 2019 SI redefinition; COVID-era reproducibility audits of the anomaly-claim literature (§12.3).

## 13.12 Recommended textbooks (annotated)

Selection criteria: research-level coverage, longevity, citation density. Full entries in `plan/BIBLIOGRAPHY.md`.

- **Detector physics:** Knoll [D41-B29] — the canonical radiation-detection text; Leo [D41-B30] — how-to practice; Grupen & Shwartz [D41-B31] and Kolanoski & Wermes [D41-B33] — modern surveys; Green [D41-B36] — mathematical depth; Spieler [D41-B34, B35] — semiconductor and systems; Bock [D41-B32] — taxonomy.
- **Tracking/drift chambers:** Blum & Riegler [D41-B37].
- **Experimental practice/statistics:** Tavernier [D41-B38], Fernow [D41-B39], Ferbel [D41-B40] — HEP practice; Squires [D41-B41] — general lab; Taylor [D41-B42], Bevington & Robinson [D41-B43] — error analysis/fitting; Cowan [D41-B52] — HEP statistics; Feldman & Cousins [D41-B53], PDG statistics [D41-B54] — interval construction.
- **HEP context:** Perkins [D41-B44].
- **Quantum detectors:** Irwin TES [D41-B26], Gol'tsman SNSPD [D41-B27], Natarajan SNSPD review [D41-B28] — primary/review layer.
- **Metrology:** GUM [D41-B45], VIM [D41-B46], SI brochure [D41-B47], CODATA [D41-B48], NIST TN 1297 [D41-B49].
- **History/philosophy:** Daston & Galison [D41-B61], Galison *Image and Logic* [D41-B62], Kuhn [D41-B65], Gooding/Pinch/Schaffer [D41-B66], Hacking [D41-B67], Baird [D41-B68] — epistemology of instruments → D05 boundary.

---

# PART 14 — CRITICAL SYNTHESIS

Part 14 steps back from the archive and asks what the assembled method *is*, what it achieves, where it fails, and what it cannot do. Parts 1–13 built the apparatus; Part 14 renders the verdict the apparatus implies. This is the treatise's self-assessment, so the same evidentiary discipline applies: strengths and limitations are stated symmetrically, and every judgment is tagged.

## 14.1 The intellectual achievement: turning nature into numbers with stated reliability

The deepest achievement of experimental physics is not any instrument or any result but a *discipline of accounting*: the insistence that a number about nature is meaningless unless it arrives with (i) a stated procedure for obtaining it, (ii) a stated procedure for what could have gone wrong, (iii) a quantified uncertainty budget that includes the model dependence of the inference, and (iv) an archival trail sufficient for independent re-analysis. Parts 3–8 built this machinery piece by piece — VIM-aligned definitions (§3.1), GUM budgets (§8.3), calibration chains (§8.4–8.5), blind analysis (§6.8), data preservation (§6.9) — and Parts 9–12 showed it operating at scales from the clinical gamma camera to the HL-LHC. That four conditions are simultaneously satisfiable *and routinely satisfied* at exabyte scale is, historically, extraordinary: the Cavendish torsion balance (1798) measured G to ~1% with a stated uncertainty; the LHC measures cross-sections to sub-percent with stated systematic budgets and preserved data. The method scales — which is itself a result worth stating (Level A for the existence of the practice; Level B for the scale claim).

## 14.2 Strengths: universality, cumulative precision, and metrological infrastructure

Three structural strengths organize the method's reliability.

**Universality of method.** The same chain — transduction → conditioning → digitization → reduction (§1.3) — underlies a pendulum timing of g, a PET scanner, and a collider detector. The mathematical machinery (Part 4) is domain-independent: χ² fitting, likelihoods, uncertainty propagation, Monte Carlo do not care whether the data came from a cloud chamber or a CMS event. This universality is what makes cross-domain comparison possible and what lets a calibration chain run from the Kibble balance through a clinical linac to a patient dose (§9.1, §9.6). Level A.

**Cumulative precision.** Precision is cumulative in a way theory is not: the 2019 SI redefinition [D41-B47] works because two centuries of measurement progressively constrained the constants CODATA now tabulates (§13.4). Each generation inherits the last generation's instruments and systematics knowledge; the uncertainty budget shrinks not by fiat but by accumulation. The Kibble balance (~10⁻⁸, §12.4) is the endpoint of a chain running back through artifact kilograms and electrical standards — and forward into every calibrated device on Earth. Level A for the mechanism; Level B for the magnitude trajectory.

**Metrological infrastructure.** The deepest strength is institutional: NMIs, the CIPM MRA, CIPM-K key comparisons, KCDB [D41-B60], calibration certificates, proficiency testing, SRMs — an international audit layer that makes "traceable" a checkable property rather than a claim (§8.4–8.5). This infrastructure is the experimental method's immune system: it is what converts individual competence into collective reliability. Its existence is Level A; its uneven coverage (frontier detectors, niche fields) is the §12.3/§14.3 caveat.

## 14.3 Limitations: model-dependence, systematic blind spots, and resource asymmetry

The symmetric ledger is equally clear.

**Model-dependence of inference.** Every detection is model-mediated (§12.7): the same pulse is particle, delta ray, or noise depending on the response model; every cross-section is theory-folded; every unfolding is prior-shaped (§6.4). The method makes model dependence *auditable* — it must appear in the uncertainty budget — but it cannot make it disappear. §12.5's discrimination floor and §12.7's semantics of "observed" are the same limitation seen from statistics and philosophy respectively: at the margin, "measurement" is an inference whose reliability is exactly as good as the least-audited model in the chain. Level A for the structure; the size of the residual is case-dependent (Level C).

**Systematic blind spots.** The anomaly-claim record (§12.3) — 750 GeV diphoton, 17 keV sterile neutrino, OPERA superluminal result — is not evidence of method failure but of method *limits*: each passed every internal check and failed at the boundary the checks did not cover (look-elsewhere, timing calibration, fiber delay). The pattern is that systematics are discovered at the edge of statistical power, which means the method's self-audit is necessarily retrospective. Blind analysis (§6.8) and registered reports reduce but cannot eliminate this — they guard the analysis, not the apparatus. Level B for the pattern; Level C for any specific claim about frequency.

**Resource asymmetry.** The method's reliability scales with resources: HPGe screening, underground halls, billion-channel DAQ, decade-long exposures. The consequence is a *selection effect in what gets measured precisely* — the literature over-represents what well-funded fields can measure well, and the §12.3 file-drawer problem is partly a resource problem (who can afford the null-result experiment?). This asymmetry is structural, not incidental, and no procedural fix inside the method resolves it — it is an institution-and-funding boundary (→ D40/D43, D05). Level B.

## 14.4 The human and institutional dimension

Experimental physics at scale is a *collaboration technology* as much as an instrument technology. The LHC experiments are ~3,000-author institutions with internal review, blind-analysis protocols, authorship rules, and data-preservation obligations (§6.10, §8.16, §12.2). The treatise's recurring theme — accountability — is ultimately about *who is answerable for a number*. Three observations follow. (1) Credit allocation in mega-collaborations remains contested and is a known distortion of incentive (§12.3). (2) The method's auditability is also its *portability*: anyone can in principle re-analyze preserved data, which is why DPHEH preservation levels (§6.9, [D41-B56]) are a scientific-integrity technology, not an archival luxury. (3) The human element — the trained judgment that decides when a systematic is "big enough" to matter — is the least formalized and least reproducible component of the method; Parts 8–11 documented the procedures around it but the judgment itself resists proceduralization. Level C for these characterizations.

## 14.5 Future trajectory: AI-augmented measurement, quantum sensors, exabyte data

The frontier map of Part 12 projects the trajectory in three directions.

**AI-augmented measurement.** ML is already inside the measurement chain — triggering (§10.6), reconstruction (§12.2), analysis (§12.6). The trajectory question is whether it stays a *component* (a learned estimator inside an accountable protocol, with its systematic budget stated) or becomes the *protocol itself* (an end-to-end learned inference whose uncertainty is opaque). §12.6's barriers — provenance, uncertainty encoding, scale — are the audit criteria: physics-aware ML is the form compatible with the method; black-box ML is not, unless wrapped in the same accountability machinery. Level D for the trajectory; Level A for the current practice.

**Quantum sensors.** §10.3 and §12.1 catalogued TES/SNSPD/MKID/NV-center maturity: extraordinary niche performance, blocked from scale by multiplexing and radiation hardness. The trajectory is *domain-specific penetration* — quantum sensors will own niche high-value channels (axion haloscopes, quantum networking, astronomical instrumentation) before any collider application. The method accommodates them naturally — a quantum detector is a POVM with a calibration chain like any other (§6.2) — so adoption is an engineering, not an epistemological, problem. Level B for niche maturity; Level D for scale.

**Exabyte data and facilities.** §12.2/§12.8: data volumes and facility demands outrun infrastructure, and the binding constraint is anticipatory instrumentation (§12.8 meta-frontier). The trajectory depends on institutional choices — tiered preservation, online analysis, detector R&D ahead of facility approval — more than on physics. Level C/D; the physics frontiers (§12.1) are real but secondary to the institutional ones.

## 14.6 What experimental physics cannot do

The boundary is the treatise's most important negative result. Experimental physics cannot: (i) *guarantee* truth — it quantifies reliability, and reliability has a floor set by systematics and models (§14.3); (ii) *measure what no instrument couples to* — unobservable-in-principle quantities are theory's domain (→ D05/D20); (iii) *resolve interpretation* — the same data admit multiple consistent models, and experiment adjudicates between *predictively distinct* models only (under-determination is permanent, → D05); (iv) *transcend resource asymmetry* — what cannot be funded cannot be measured precisely (§14.3); (v) *certify its own completeness* — every measurement embeds assumptions the measurement cannot test (the apparatus is part of the measurand's definition). These are not failures but *the definition of the domain's competence*: Parts 1–13 map what the method can deliver with stated reliability; Part 12 mapped where that reliability currently runs out; this section names what no extension of the method can fix. The honest closure is that experimental physics is the discipline that knows exactly what it does not know — which is what makes its knowns worth having. Level A for the boundary characterization (it follows from Parts 3–12 structure); the residual philosophical depth → D05/D20/D25.

---

# PART 15 — BIBLIOGRAPHY CONSOLIDATION & CITATION-GAP CLOSURE

Part 15 performs three functions: it consolidates the treatise's citation architecture into its final registry, it closes the gaps resolvable at this stage, and it hands the residual register — the literature that could not be keyed within the corpus's verification rules — to the audit stage with full documentation. The corpus rule is absolute: no fabricated citations; every entry a real, verified work [D41-B1–B79]; everything else named and flagged.

## 15.1 Consolidated bibliography registry

The authoritative annotated bibliography remains `plan/BIBLIOGRAPHY.md` — 79 verified entries in four tiers. The registry below maps the key ranges to their treatise roles; full annotations (authors, titles, venues, DOIs where verified) are in the plan file and are not duplicated here.

- **B1–B28 (Tiers 1–2, primary + canonical texts):** method founders (Bacon [B1], Boyle [B2], Hooke [B3], Galileo [B4], Newton [B5]); landmark experiments (Cavendish [B6], Joule [B7], Michelson [B8], Michelson–Morley [B9], Becquerel [B10], Rutherford [B11], Geiger–Marsden [B12], Wilson [B13], Geiger [B14], Millikan [B15], Compton [B16], Cockcroft–Walton [B17], Van de Graaff [B18], Lawrence [B19], Frisch–Petry [B20], Glaser [B21], Conversi–Pancini–Piccioni [B22], Nygren TPC [B23], Lutz silicon microstrips [B24 — WAIVED, see §15.2], Boyle–Smith CCD [B25]); quantum detectors (Irwin TES [B26], Gol'tsman SNSPD [B27], Natarajan review [B28]).
- **B29–B44 (Tier 2, textbooks):** detector canon (Knoll [B29], Leo [B30], Grupen–Schwartz [B31], Bock [B32], Kolanoski–Wermes [B33], Spieler×2 [B34, B35], Green [B36], Blum–Riegler [B37], Tavernier [B38], Fernow [B39], Ferbel [B40], Squires [B41], Taylor [B42], Bevington–Robinson [B43], Perkins [B44]).
- **B45–B60 (Tier 3, standards/metrology/statistics/databases):** GUM [B45], VIM [B46], SI brochure [B47], CODATA [B48], NIST TN 1297 [B49], IAEA TRS-398 [B50], Eurachem [B51], Cowan [B52], Feldman–Cousins [B53], PDG [B54], ROOT [B55], DPHEP [B56], INSPIREHEP [B57], HEPData [B58], CERN Open Data [B59], BIPM KCDB [B60].
- **B61–B70 (Tier 4, history/philosophy + institutional):** Daston–Galison [B61], Galison [B62], Franklin [B63], Holton [B64], Kuhn [B65], Gooding/Pinch/Schaffer [B66], Hacking [B67], Baird [B68], NIST PML [B69], IAEA instruments [B70].
- **B71–B79 (gap-fill, verified 2026-11-24):** McIntyre excess noise [B71], Friis noise figure [B72], Kendall queueing [B73], IEEE Std 1241-2023 [B74], SRIM [B75], Highland θ₀ [B76], Hecht charge collection [B77], Shockley–Ramo [B78], Birks quenching [B79].

**Citation audit result:** every in-text key [D41-Bnn] used across Inst-01–15 resolves to an entry above; B71–B79 citations introduced at Inst-08+ now have plan-file entries (they were named-uncited in Inst-04–07 continuity records and were resolved by the `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` pass). No orphan keys; no uncited-plan-entry conflicts other than B24, handled below.

## 15.2 Citation-gap closure record

**Resolved during the series (keys now exist):** Friis 1944 [B72], McIntyre 1966 [B71], Kendall 1953 [B73], IEEE Std 1241 [B74], SRIM [B75], Highland 1975 [B76], Hecht 1932 [B77], Shockley–Ramo [B78], Birks 1951 [B79]. These nine gaps — the full Inst-04/05/06 named-uncited list — are closed; `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` documents the verification method.

**[D41-B24] — formal waiver.** Entry 24 cites "Lutz et al., *Silicon microstrip detectors*, NIM A 273 (1988), 511–516," flagged unverified since Inst-03. Inst-15 attempted verification: independent searches (INSPIRE, publisher records) confirm NIM A 273 (1988) contains real Lutz-era papers — Kemmer & Lutz, "New structures for position sensitive semiconductor detectors," pp. 588ff; Buttler et al., readout electronics, pp. 778–783; Batignani et al., double-sided detectors, pp. 677–681 — but the specific title/attribution at pp. 511–516 could not be confirmed in repeated queries, matching the audit's negative result. **Disposition: B24 is permanently WAIVED — it is cited nowhere in the treatise and the bibliography entry is marked WAIVED;** the silicon-detector era is instead anchored by verified citations (Spieler [B34], Kolanoski–Wermes [B33], Green [B36] and the NIM A 273 (1988) record itself, cited here by venue/year only). Recommend the audit stage either delete entry 24 or replace it with a verified review (e.g., Richter & Lutz tutorial, MIDEM 1999 — confirmed real) if a primary-era citation is wanted.

**Residual named-uncited register (handed to audit stage — NOT fabricable within this session's verification budget):** the following were named in continuity records Inst-01–14 and remain without bibliography keys. They are *named, not cited* throughout the treatise; the audit stage may either commission verification entries (next B80+) or leave them flagged.

- *Frontier detector literature:* LGAD/3D-sensor primary papers; ML-trigger/ML-HEP papers; XFEL instrumentation papers; EIC/CDR and FCC TDR documents; Allen/O² triggerless-DAQ papers; LHC TDRs and DAQ Technical Design Reports (ATLAS/CMS/LHCb/ALICE).
- *Facility documents:* FRIB, ISOLDE, NSCL facility reports; underground-lab documentation (SNOLAB, Jinping, etc.); dark-matter experiment TDRs; FAIR-status papers.
- *Standards detail:* IEC 62244 (portal-monitor standards); ISO/IEC 17025 detail; ISO 14644 cleanrooms; ASTM E595 (named at §8.14); 10 CFR 20 / IAEA SSR safeguards detail; ECSS and NASA-STD space-qualification documents.
- *Metrology detail:* Kibble-balance primary papers (NIST-4/BIPM lineage); Lounasmaa *Cryogenics*; ISO 17025/ILAC G8/JCGM-VIM deep detail; BIPM-SIR comparisons; ENSDF and CIPM-K key-comparison papers; metrology-GDP economic studies (Level C claims remain flagged).
- *Quantum measurement formalism:* QND/cavity-QED literature; quantum-uncertainty/reproducibility-crisis studies; LHCb/Belle internal blind-analysis protocols; directional-detection R&D papers; ³He-alternative neutron-detector papers; NIST/ASTM NIEL displacement-damage compilations; RD50 annealing papers; GEANT4-class MC framework papers; FAIR-principle original paper (Wilkinson et al. 2016, arXiv:1611.07686 — real, DOI-level verified by title at Inst-14 but unentered).

This register is the treatise's honest bibliographic frontier: the *named* literature exists and is correctly identified; the *keyed* literature is what Parts 1–15 could verify. The distinction is deliberate and mirrors the §11.5 citation-gap-vs-scope-gap analysis.

## 15.3 Series closure statement

With Inst-15, the PHYS-D41 prose series is complete: 15 installments, 15 parts, all sections delivered, cumulative ~106k words against a revised-effective target documented since Inst-13. The corpus now contains a full measurement-science treatise — method (Parts 1–8), applications (Part 9), frontiers (Parts 10–12), archive (Part 13), self-assessment (Part 14), and citation architecture (Part 15). Per MASTER_DIRECTIVE §16 and STANDARDS_ADDENDUM S4, the next stage is not more prose but the **independent audit** (`standards/AUDIT_PROMPT.md`) producing `audit/PHYS-D41_AUDIT.md`, followed by severity-classified corrections. The continuity record below names that as the exact next task.

**Figure 15.1 (described):** *The accountable-inference pipeline as treatise map* — a horizontal flow diagram of the measurement chain (physical system → instrument → electronics → DAQ → reconstruction → statistical inference → publication → preservation) with the Parts 3–9 machinery annotated beneath each stage and the Part-12 frontier pressure points (systematics floor, data rate, quantum limit, background irreducibility) drawn as downward arrows at the stages where Part 12 showed reliability thinning. The figure makes the treatise's central claim visible: reliability is a property of the *whole chain*, weakest at the least-audited link.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D41
INSTALLMENT:            15 (FINAL)
DATE:                   2026-11-24
PARTS COVERED:          Part 13 §§13.1–13.12 (Reference & Technical Archive —
                        compressed: grouped glossary ~110 terms, equation
                        index Table-5.1+practice-level additions, symbol
                        index, CODATA constants table, SI/detector-unit
                        conventions, detector performance table, vacuum/
                        cryogenics parameter tables, statistical recipes,
                        condensed timelines, institutions table, landmark-
                        experiment anchors, annotated textbook list);
                        Part 14 §§14.1–14.6 (Critical Synthesis: intellectual
                        achievement = discipline of accounting; strengths
                        universality/cumulative-precision/metrological
                        infrastructure; limitations model-dependence/
                        systematic blind spots/resource asymmetry; human-
                        institutional dimension; future trajectory AI/
                        quantum-sensors/exabyte; boundary of competence);
                        Part 15 §§15.1–15.3 (Bibliography consolidation:
                        B1–B79 registry by tier, citation audit result,
                        B24 formal waiver, residual named-uncited register
                        → audit stage, series closure statement)
VERSION:                2.0 (final installment of the series)
ACTUAL WORDS (this file, wc -w): 6,619
CUMULATIVE WORDS:       99,599 + 6,619 = 106,218
EVIDENCE LEVELS:        A — existence/structure claims (method practice,
                        SI exact values, BIPM/CIPM infrastructure, citation
                        registry completeness); B — class-typical detector/
                        facility/metrology figures carried from Parts 1–12;
                        C — synthesis characterizations (resource asymmetry,
                        institutional dimensions, frontier trajectory);
                        D — future-trajectory projections (§14.5); E — none
                        asserted. Part-13 tables inherit their source
                        sections' levels (mostly B/C typicals).
CITATIONS USED:         Parts 13–15 cite only existing keys: [D41-B26–B79]
                        range as appropriate (B26–B28 quantum detectors,
                        B29–B44 texts, B45–B60 metrology/infra, B61–B70
                        history, B71–B79 gap-fill); no new keys introduced;
                        B24 explicitly WAIVED (unverifiable — see §15.2).
                        Residual named-uncited register fully documented
                        in §15.3 for audit-stage disposition.
WORKED EXAMPLES:        none new — Part 13 archives prior worked examples
                        (§4.1–§12.5); Part 14/15 are synthesis/registry.
FIGURES DESCRIBED:      Figure 15.1 — accountable-inference pipeline map
                        (chain stages × frontier pressure points).
B24 DISPOSITION:        WAIVED — verification attempted at Inst-15
                        (INSPIRE/publisher searches confirm NIM A 273
                        (1988) Lutz-era papers at other pages; title at
                        pp. 511–516 unconfirmable). Entry flagged; never
                        cited in treatise.
NEW GAPS:               none beyond §15.3 residual register (pre-existing
                        named-uncited items consolidated, not new).
ERRORS FOUND:           none.
CARRIED FORWARD:        All Parts 1–12 complete; Parts 13–15 now COMPLETE —
                        PROSE SERIES FINISHED at 15 installments / 15 parts.
                        Cumulative ~106k words vs revised-effective target
                        (documented since Inst-13; 75k retained as planned
                        target in metadata).
EXACT NEXT GENERATION TASK: PROSE COMPLETE — do NOT write further
                        installments. Next stage per STANDARDS_ADDENDUM S4:
                        run the independent audit (standards/AUDIT_PROMPT.md)
                        producing audit/PHYS-D41_AUDIT.md with severity
                        classifications; apply corrections as errata/new
                        installments with dated correction notes; optionally
                        commission verification of §15.3 residual register
                        into new B80+ keys; then mark treatise COMPLETE and
                        update corpus_index.json. Update
                        TOC_AND_ALLOCATION ACTUAL MAPPING note:
                        Inst-15 = Parts 13–15 COMPLETE (prose series done).
```

---

*End of Installment 15 — FINAL. PHYS-D41 prose series complete: Parts 1–15, Installments 1–15. Audit stage is next per STANDARDS_ADDENDUM S4.*
