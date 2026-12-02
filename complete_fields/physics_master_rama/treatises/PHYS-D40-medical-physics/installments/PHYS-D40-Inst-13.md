---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-13.md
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
actual_word_count: "(verified by wc -w after writing; see continuity record)"
completion_status: "IN PROGRESS — Installment 13"
academic_level: "Postgraduate / research monograph; assumes university physics"
prerequisite_knowledge: "All of Parts 1–11 — production physics, transport,"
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
ACTUAL WORD COUNT:      (verified by wc -w after writing; see continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 13
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: All of Parts 1–11 — production physics, transport,
                        dosimetric quantities, cavity theory, Monte Carlo,
                        dosimetry protocols, QA, clinical delivery landscape,
                        advanced topics, and comparative analysis with
                        boundary rulings and open problems
PRIMARY SUBJECTS:       Reference & technical archive — condensed glossary,
                        equation and symbol indexes, constants, unit
                        conversions, milestone timeline, key figures,
                        standards index, recommended texts
RELATED DOMAINS:        PHYS-D04, D11, D14, D15, D20, D23, D38, D41, D42, D44,
                        D45, D48
MATHEMATICAL REQUIREMENTS: None beyond Parts 3–6; this part indexes them
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        NIST XCOM/ESTAR-PSTAR databases [D40-B111, B112];
                        ICRP/ICRU dose-coefficient databases [D40-B113];
                        BIPM SI conventions [D40-B115]
SECONDARY SOURCES:      IAEA handbook [D40-B51]; Khan [D40-B67]; Podgorsak
                        handbook [D40-B68]; Bushberg [D40-B70]; Attix
                        [D40-B92]; Cherry/Sorenson/Phelps [D40-B69]
KNOWN LIMITATIONS:      Installments 14 pending; Parts 13–14 incomplete.
                        Glossary condensed from ~300 to ~150 highest-value
                        terms; tabular data limited to Level-B metrology
                        references; Part-14 bibliography keying pending.
NEXT INSTALLMENT:       PHYS-D40-Inst-14.md (Parts 13–14 — critical synthesis
                        and research bibliography)
```

**Installment:** 13 · **Parts covered:** Part 12 (complete — §§12.1–12.9) · **Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM §S2. **Target-revision note:** cumulative corpus was ~99,700 words before this installment (~133% of the 75,000-word preferred target); Parts 12–14 retain compressed budgets per the Inst-12 continuity record. Part 12 is an *archive*, not new physics: it condenses vocabulary, equations, constants, units, chronology, personnel, standards, and texts for retrieval. Table values are either definitional conversions (Level A), metrology-database values flagged Level B where spectrum- or machine-specific, or explicitly flagged C/D where the underlying science is unsettled.

---

# PART 12 — REFERENCE & TECHNICAL ARCHIVE

## 12.1 Glossary (condensed to ~150 highest-value terms)

### 12.1.1 Dosimetric quantities and radiological protection

- **Absorbed dose (D):** energy imparted per unit mass; gray (Gy = J kg⁻¹). Level A [D40-B37].
- **Air kerma (K_air):** kinetic energy released per unit mass of air; free-air-chamber standard. Level A.
- **Kerma:** kinetic energy released per unit mass of medium, K = Ψ·(μ_tr/ρ). Level A.
- **Exposure (X):** legacy ionization quantity, C kg⁻¹ air; 1 R = 2.58×10⁻⁴ C kg⁻¹. Level A historical [D40-B32].
- **Equivalent dose (H_T):** Σ_R w_R·D_{T,R}; sievert. Level A [D40-B57].
- **Effective dose (E):** Σ_T w_T·H_T; population-weighted construct, not individual risk. Level A definition; Level B interpretation limits [D40-B57].
- **Committed dose:** dose accrued over a stated period after intake/inhalation. Level A.
- **w_R / w_T:** radiation and tissue weighting factors (ICRP 103 values). Level A [D40-B57].
- **ALARA:** as low as reasonably achievable — optimization principle. Level A [D40-B53, B62].
- **Justification / optimization / limitation:** the three protection principles. Level A [D40-B53].
- **CTDI / CTDI_vol / DLP / SSDE:** CT dose indices — phantom dose metric, pitch-normalized metric, dose-length product, size-specific estimate. Level A [D40-B114].
- **Effective-dose coefficient k:** DLP→effective-dose conversion (mSv·mGy⁻¹·cm⁻¹); population average. Level B [D40-B113].
- **Administered activity (A₀):** activity injected, Bq or MBq. Level A.
- **Cumulated activity (Ã):** time-integrated activity = A₀/λ_eff. Level A [D40-B64, B65].
- **Time-integrated activity coefficient (ã), S-value:** MIRD organ dosimetry quantities — Ã per unit activity; mean dose per cumulated activity. Level A [D40-B64].
- **DVH:** dose-volume histogram for a structure. Level A.
- **BED / EQD2:** biologically effective dose nd(1 + d/(α/β)); equivalent dose in 2 Gy fractions. Level A for LQ, Level C extrapolation [D40-B79].
- **α/β ratio:** LQ dose where linear and quadratic terms are equal; tissue parameter. Level B [D40-B79].
- **RBE / OER:** relative biological effectiveness D_ref/D_test; oxygen enhancement ratio. Level A concept; Level B/C magnitudes [D40-B79].
- **LET / LET_Δ:** unrestricted and restricted linear energy transfer (keV µm⁻¹). Level A [D40-B92].
- **Lineal energy y, ȳ_D, y_F:** microdosimetric energy-deposition metrics per domain. Level A framework; Level B values [D40-B92, B93].
- **Quality factor Q:** ICRU-60-era factor (superseded by w_R). Level A historical [D40-B56, B57].
- **Detriment:** ICRP aggregate harm measure including stochastic effects. Level A [D40-B57].
- **H_T(τ):** committed equivalent dose over commitment period τ. Level A.

### 12.1.2 Interaction, transport, and stopping

- **σ / Σ:** microscopic and macroscopic cross sections. Level A.
- **μ/ρ, μ_tr/ρ, μ_en/ρ:** mass attenuation, energy-transfer, energy-absorption coefficients. Level A [D40-B111].
- **Photoelectric effect:** absorption ∝ Z³–⁴/E³. Level A.
- **Compton scattering:** incoherent photon–electron scattering; Klein–Nishina. Level A.
- **Pair production:** γ → e⁺e⁻ above 1.022 MeV. Level A.
- **Rayleigh scattering:** coherent elastic photon scattering. Level A.
- **Photo-nuclear reaction:** photon-induced nuclear disintegration. Level A physics; clinical significance Level C.
- **S/ρ (mass stopping power):** dE/dx per density, MeV cm² g⁻¹; collision vs radiative partition. Level A [D40-B112].
- **CSDA range (R_CSDA):** continuous-slowing-down range ∫dE/(S_col/ρ). Level A.
- **Practical range / Bragg peak / SOBP:** depth of ~10% distal falloff; distal dose maximum; spread-out Bragg peak. Level A/B [D40-B92].
- **Multiple Coulomb scattering:** stochastic angular deflection; Molière/Highland. Level A [D40-B111, B112].
- **Radiation length (X₀):** electron energy-loss/straggling scale. Level A.
- **Buildup / PDD / TMR / scatter-to-primary:** megavoltage depth-dose formalism. Level A.
- **Nuclear fragmentation:** projectile breakup; neutron and lighter-ion tails. Level A physics; clinical yield Level B [D40-B95].
- **Prompt gamma:** ns-scale de-excitation γ; candidate range-verification signal. Level B [D40-B97].
- **Activation products:** β⁺ emitters (¹¹C, ¹⁵O) from proton-induced reactions; PET range signal. Level B [D40-B97].

### 12.1.3 Radiobiology interface (physical layer)

- **Target theory:** lethal lesions via single vs paired hits. Level B [D40-B24, B25].
- **LQ model:** S = exp(−αD − βD²); exponential repair assumed. Level B [D40-B27].
- **SLD / PLD:** sublethal (quadratic-term) and potentially lethal (hours-scale) damage. Level A/B.
- **Elkind–Sutton repair:** biphasic fast/slow repair. Level B [D40-B24].
- **Thames incomplete repair:** residual damage between fractions. Level B [D40-B26].
- **Lea–Catcheside G:** dose-rate/protraction correction factor. Level B.
- **Repopulation:** tumor regrowth during protraction; kick-off ~4 wk (Level C). [D40-B79]
- **Oxygen effect:** ~2.5–3× damage enhancement; OER falls at high LET. Level A concept.
- **High-LET / overkill:** dense ionization raises RBE to an optimum then declines. Level A.
- **Dual radiation action / LPL / LQL:** lesion-pair, lethal–potentially-lethal, and extended LQ models. Level C.
- **LEM / MKM:** Local Effect and Microdosimetric Kinetic models for high-LET RBE. Level C [D40-B95].
- **GyE:** Gray-equivalent prescription in carbon therapy. Level C institutional.
- **TCP / NTCP:** tumor-control and normal-tissue-complication probabilities. Level B [D40-B79, B101–B104].
- **FLASH effect:** normal-tissue sparing at ultra-high dose rate (>~40 Gy/s definitional). Level A observation; Level D mechanism [D40-B116–B121].
- **SFRT:** spatially fractionated therapy (GRID/LATTICE peaks/valleys); mechanism Level C/D.

### 12.1.4 Imaging physics

- **MTF / PSF / LSF:** modulation transfer function; point- and line-spread functions. Level A.
- **NEQ / DQE / η_QDE:** noise-equivalent quanta; detective quantum efficiency; zero-frequency quantum efficiency. Level A.
- **Detectability index d′:** task-based metric ΔS/σ_N. Level B.
- **Spatial/temporal resolution, contrast:** fundamental image-quality axes. Level A.
- **HU:** Hounsfield unit, (μ−μ_water)/μ_water·1000. Level A.
- **k-space:** MR Fourier domain; trajectory sets FOV/resolution. Level A [D40-B30].
- **Larmor frequency:** ω₀ = γB₀; ¹H γ/2π = 42.577 MHz T⁻¹. Level A [D40-B29].
- **T₁/T₂/T₂*: ** longitudinal, transverse, effective transverse relaxation. Level A [D40-B28].
- **TR/TE/TI, flip angle α:** sequence timing parameters; RF rotation. Level A.
- **SAR / PNS:** specific absorption rate (W kg⁻¹); peripheral nerve stimulation limit. Level A/B [D40-B66].
- **Ernst equation:** steady-state GRE signal S ∝ sinα(1−e^(−TR/T₁))e^(−TE/T₂*). Level A.
- **EPI:** echo-planar single-shot imaging. Level A.
- **SENSE / GRAPPA:** parallel-imaging reconstructions (Pruessmann 1999; Breuer 2009). Level A [D40-B30, B31].
- **Compressed sensing:** sparse recovery min‖Ψx‖₁ s.t. ‖Ax−y‖₂ ≤ ε. Level B clinical.
- **DWI/ADC, ASL, BOLD, qMRI:** diffusion, perfusion, functional, quantitative MR contrasts. Level B/C.
- **Beam hardening / ring / streak artifacts:** spectrum and detector artifacts. Level A.
- **Iterative reconstruction / photon-counting CT:** statistical and energy-resolving reconstruction/detection. Level B [D40-B111].
- **Annihilation photons / coincidence / TOF-PET:** 511 keV back-to-back pair; paired detection; timing localization. Level A [D40-B108].
- **SUV:** standardized uptake value. Level B convention.
- **Partial-volume effect:** resolution-induced underestimation of small regions. Level A.
- **SPECT:** collimated single-photon tomography. Level A.
- **Attenuation / scatter correction:** photon-loss compensation in PET/SPECT. Level A.
- **Z = ρc; Doppler Δf = 2f₀v cosθ/c; TGC:** acoustic impedance, Doppler shift, time-gain compensation. Level A.
- **Speckle, MI, TI:** coherent texture; mechanical and thermal indices. Level A/B [D40-B111].
- **HIFU / elastography / photoacoustics:** therapeutic ultrasound; stiffness imaging; optical–acoustic imaging. Level B/C.
- **CBCT / IGRT / synthetic CT:** cone-beam guidance; image-guided therapy; MRI-derived CT. Level B (synthetic-CT HU ~50–100 flag).

### 12.1.5 Therapy delivery

- **SSD / isocenter / MLC:** setup distance; beam axis intersection; multileaf collimator. Level A.
- **IMRT / VMAT / Tomotherapy:** modulated photon delivery techniques. Level A/B machine-specific.
- **SBRT/SRS:** stereotactic high-dose-per-fraction regimens. Level B.
- **IGRT latency:** imaging-to-treatment delay ~100–500 ms kV/MV; ~30–60 s CBCT. Level B.
- **Respiratory gating:** beam synchronization to breathing phase. Level B.
- **TG-51 / TRS-398 / TG-106:** AAPM/IAEA absorbed-dose codes of practice. Level A protocols [D40-B38, B39, B43].
- **TG-43:** brachytherapy dose formalism Ḋ = S_K·Λ·(G/G₀)·g_L·F. Level B parameters [D40-B44].
- **S_K / HDR / LDR / PDR:** air-kerma strength; high-/low-/pulsed-dose-rate regimes. Level A.
- **Dose-rate effect:** repair-driven protraction reduction (Lea–Catcheside). Level B.
- **Fractionation:** dose splitting exploiting repair/repopulation. Level A.
- **Bragg–Gray / Spencer–Attix:** cavity-theory dosimetry formalisms. Level A [D40-B92].
- **k_Q:** beam-quality conversion factor. Level B protocol values [D40-B39, B100].
- **Reference / relative dosimetry:** absolute calibration vs phantom PDD/profile measurement. Level A.
- **Small-field dosimetry:** TRS-483 formalism for fields <~3 cm. Level A/B.
- **Patient-specific QA / independent calculation:** delivery verification (TG-148/219). Level A protocols [D40-B45, B48].
- **EPID:** electronic portal imaging device. Level B.
- **Range uncertainty:** proton range straggling + conversion errors ~2–3%. Level B [D40-B97].
- **Prompt-gamma verification:** in-vivo Bragg-peak localization ~1–2 mm principle. Level B [D40-B97].
- **Particle therapy / GyE / BNCT / targeted α:** hadron modalities; RBE-weighted prescription; ¹⁰B(n,α)⁷Li; α-emitter therapy. Level A physics to Level C clinical [D40-B95].
- **Theranostics:** paired diagnostic/therapeutic radiopharmaceuticals. Level B.
- **FLASH dosimetry:** ion-recombination-corrected measurement at extreme dose rate. Level C flagged.

### 12.1.6 Protection and instrumentation

- **Survey / area monitor:** portable and fixed radiation detectors. Level A.
- **Contamination survey:** removable vs fixed activity checks. Level A.
- **Personnel dosimeter:** TLD/OSL/badge/EPD. Level A.
- **Patient release criteria:** post-NM-therapy release thresholds (NRC 10 CFR 35). Level B regulatory.
- **Free-air chamber / water calorimeter:** primary air-kerma and absorbed-dose standards. Level A.
- **ADCL / traceability:** AAPM calibration laboratory; SI→primary→secondary→clinical chain. Level A.
- **Type A/B uncertainty, u_c, k:** GUM statistical/non-statistical components, combined uncertainty, coverage factor. Level A.
- **Dead time:** detector count-rate saturation regimes. Level A.
- **TLD / OSL / EPD:** thermoluminescent, optically stimulated, electronic personal dosimeters. Level A.
- **Scintillation / semiconductor / photon-counting detectors:** NaI/LaBr₃; Si/CdTe/CZT; SiPM pulse-height-resolved counting. Level A/B.
- **P_ion / P_pol / P_tp / P_hum:** ion-recombination, polarity, temperature–pressure, humidity chamber corrections. Level A/B (P_ion sign-convention flag Level C).
- **Effective point of measurement:** shifted chamber reference for electrons. Level A.
- **IAEA/AAPM audits:** mailed-phantom external quality audits. Level A.
- **NCRP 147/151:** diagnostic and therapy shielding reports. Level A [D40-B60, B61].
- **IEC 60601-2-33 / IEC 62127 / NEMA UD-3 / AIUM:** MR safety limits; US acoustic output standardization. Level A [D40-B66].

## 12.2 Equation index

| Relation | Form | First § | Level |
|---|---|---|---|
| Decay law / Bateman | A = λN, λ = ln2/T½; daughter chains | §2.1, §4.2 | A |
| MIRD dosimetry | Ã = A₀/λ_eff; D_T = Σ_S Ã_S·S(r_T←r_S) | §3.5, §10.1 | A |
| Kerma/dose | K = Ψ(μ_tr/ρ); D = Ψ(μ_en/ρ) under CPE | §5.2 | A |
| Exposure→dose | 1 R → ≈8.77 mGy air | §3.1 | A |
| Protection quantities | H_T = Σw_R D_{T,R}; E = Σw_T H_T; H_T(τ) | §5.9 | A |
| Attenuation | I = I₀e^(−μx); B(x,E); HVL = ln2/μ; TVL = ln10/μ | §4.1 | A |
| Statistics | Poisson σ = √N; dead time; χ² | §4.4 | A |
| Monte Carlo | Q̂ = (1/N)Σq_i; FOM = 1/(R²T) | §4.5, §6.6 | A |
| Scattering | Molière/Highland θ₀ ∝ √(x/X₀)/(pv) | §6.2.1 | B |
| Stopping/range | S/ρ; R_CSDA = ∫dE/(S_col/ρ); R ∝ E^1.75 | §5.4, §6.2, §7.6 | A/B |
| Dose engines | pencil-beam convolution; superposition; collapsed-cone | §4.11, §6.4 | B |
| TCP/NTCP | TCP = exp(−N·S); NTCP logistic/LKB | §6.5 | B |
| LQ/fractionation | S = exp(−αD−βD²); BED = nd(1+d/(α/β)); EQD2 | §5.8 | B |
| Repair models | Elkind–Sutton; Thames; Lea–Catcheside G | §6.6 | B |
| MRI | Bloch equations; ω₀ = γB₀; Ernst equation; S = S₀e^(−bD_app) | §5.6, §6.8 | A |
| Ultrasound | Z = ρc; R = [(Z₂−Z₁)/(Z₂+Z₁)]²; Δf = 2f₀v cosθ/c | §5.7 | A |
| Image quality | MTF = |FT{PSF}|; NEQ = DQE·Φ; d′ = ΔS/σ_N | §4.7, §6.10 | A/B |
| Reconstruction | Radon/p(θ,s); FBP; SENSE; GRAPPA; CS min‖Ψx‖₁ | §4.9–4.10 | A/B |
| Dosimetry protocols | TG-51 D = M·N_D,w·k_Q; TRS-398; TG-106; TG-43 Ḋ = S_KΛ(G/G₀)g_LF | §7.4, §8.4 | A protocol |
| Corrections | P_ion·P_pol·P_tp·P_hum | §8.3 | A/B |
| Uncertainty | u_c = √(Σu_i²); U = k·u_c | §8.10 | A |
| CT dose | CTDI_vol = CTDI_w/pitch; DLP = CTDI_vol·L; E ≈ k·DLP | §8.8 | A/B |
| High-LET models | LEM/MKM; GyE = D·RBE | §10.2, §11.5.2 | C |
| Verification | prompt-gamma yield ~10⁻³/proton | §10.6.3 | B |
| Safety | SAR ∝ B₀²·duty; MI = p_r/(√f₀·C_MI); TI | §6.9, §11.4 | A/B |
| Frontier | FLASH >~40 Gy/s; uEXPLORER ~40× sensitivity; BNCT ¹⁰B(n,α)⁷Li | §7.7, §10.6, §11.4 | C/B/A |

## 12.3 Symbol index

Principal symbols, alphabetically; multi-context symbols disambiguated (D = dose vs diffusion; S = survival vs signal vs S-value; w = weight vs width).

**Greek:** α — LQ linear coeff.; MRI flip angle; α-particle. β — LQ quadratic coeff. γ — gyromagnetic ratio; photon. λ — decay constant; wavelength. μ — attenuation/stopping coefficient; mean. ν — frequency. σ — cross section; standard deviation. ω — angular frequency. Φ — particle fluence/flux. Ψ — energy fluence. τ — mean lifetime; commitment period. ρ — density; proton density. χ² — chi-square. ε — mean excitation energy I. θ, φ — polar/azimuthal angles (TG-43; scattering). Λ — TG-43 dose-rate constant. Λ_eff — effective decay constant. Σ — macroscopic cross section. η — quantum efficiency. Δ — LET/energy cutoff; voxel spacing. y, ȳ_D, ȳ_F — lineal-energy metrics. θ₀ — Molière/Highland angle.

**Latin:** A — activity; Ã — time-integrated activity; ã — its coefficient. B — magnetic field; B₀ main field; buildup factor. b — diffusion weighting. C — speed of light; count rate; C_MI. c — specific heat; sound speed. D — absorbed dose; D_app diffusion coefficient. d — dose/fraction; depth. E — effective dose; energy; field. F — TG-43 anisotropy; FOM. f — frequency; f-factor. G — TG-43 geometry function; Lea–Catcheside G. g — TG-43 radial function; g-factor. H — equivalent dose H_T. I — mean excitation energy. J — current density. K — kerma; K^trans (DCE). k — Boltzmann constant; k-space variable; effective-dose coefficient; k_Q. L — length; LOR (PET). M — electrometer reading; MLC. N — particle/cell count; N_D,w calibration factor. n — fraction number; refractive index; principal quantum number. P — pressure; P_ion/P_pol/P_tp/P_hum. p — momentum; proton; pitch. Q — charge; quality factor; Q̂ MC estimator. R — radius; w_R context; roentgen. r — position vector; radial distance. S — survival fraction; signal; S-value; S_K source strength. s — path length; standard uncertainty. T — temperature; T₁/T₂; tissue index. t — time. U — expanded uncertainty; brachy strength unit (µGy·m²·h⁻¹). u — standard uncertainty. V — volume. v — velocity; v_max. W — energy; W_air. w — weighting factor (w_R, w_T); width. X — exposure; X₀ radiation length. x — depth/position. Y — yield; ȳ lineal energy. y — lineal energy. Z — atomic number; impedance. z — specific energy; depth.

## 12.4 Physical constants and reference data

Representative constants and generic reference data only — machine/patient-specific values are not archived here (Part-14 keying governs protocols).

### 12.4.1 Mass energy-absorption coefficients (μ_en/ρ, water; Level B, NIST XCOM-derived [D40-B111])

| Photon quality | Approx. mean E | μ_en/ρ (cm² g⁻¹) |
|---|---|---|
| Co-60 (1.17+1.33 MeV) | ~1.25 MeV | ~0.029–0.030 |
| 6 MV linac (hardened) | ~2 MeV eff. | ~0.027 |
| 10 MV linac | ~3–4 MeV | ~0.025 |
| CT 120 kVp | ~70 keV eff. | ~0.040 water; ~0.15 bone; ~0.03 air |
| 511 keV annihilation | 511 keV | ~0.033 water |

Spectrum-averaged coefficients are beam- and phantom-specific (Level B); cite beam-specific data clinically.

### 12.4.2 Stopping powers and ranges (Level B; NIST ESTAR/PSTAR [D40-B112])

| Particle/medium | Quantity | Representative value |
|---|---|---|
| ¹⁰B α (2.3 MeV) tissue | CSDA range | ~9 µm |
| ¹⁰B ⁷Li (1.47 MeV) tissue | CSDA range | ~5 µm |
| 6 MeV e⁻ in water | S_col/ρ | ~1.9–2.0 MeV cm² g⁻¹ |
| Co-60 Compton e⁻ (~1 MeV) water | S_col/ρ | ~1.85 MeV cm² g⁻¹ |
| 150 MeV proton water | R_CSDA ~16 cm; practical ≈0.5–0.7·R | Level B |
| Water critical energy E_c | bremsstrahlung crossover | ~7–8 MeV |

### 12.4.3 Decay data for medical radionuclides (Level B; NIST/LNHB-class tables via [D40-B111–B113])

| Nuclide | Half-life | Emissions | Clinical use |
|---|---|---|---|
| ⁹⁹ᵐTc | 6.01 h | 140.5 keV γ (89%) | SPECT |
| ¹⁸F | 109.8 min | β⁺ (96.7%), 511 keV γ | PET |
| ⁶⁸Ga | 68 min | β⁺ (89%) | PET (PSMA/DOTATATE) |
| ¹¹¹In | 2.8 d | γ 171/245 keV | SPECT |
| ¹²³I / ¹³¹I | 13.2 h / 8.04 d | γ; β⁻+γ | Thyroid imaging/therapy |
| ¹⁷⁷Lu | 6.7 d | β⁻ + γ | Peptide/PSMA therapy |
| ²²⁵Ac | 10.0 d | α chain | Targeted α therapy (trial) |
| ⁹⁰Y / ¹⁵³Sm / ⁸⁹Sr | 64.1 h / 46.3 h / 50.5 d | β⁻ (±γ) | Radioembolization, palliation |
| ¹⁰³Pd / ¹²⁵I / ¹⁹⁸Au | 17.0 d / 59.4 d / 2.7 d | γ/X | Permanent implants |
| ⁶⁰Co / ¹³⁷Cs / ¹⁹²Ir | 5.27 y / 30.2 y / 73.8 d | γ/β | Teletherapy/LDR/HDR sources |
| ²²⁶Ra | 1600 y | α chain | Bone metastases therapy |
| ¹⁰B | stable | — | BNCT capture target |

Daughter ingrowth matters for ¹³¹I, ²²⁵Ac, Ra-226 (§5.5); effective half-life combines physical and biological clearance. Generators: ⁹⁹ᵐTc/⁹⁹Mo (66 h), ⁶⁸Ga/⁶⁸Ge (270 d), ⁸¹Rb/⁸²Sr (25 d).

## 12.5 SI units and conversions

### 12.5.1 Dose, protection, and legacy units

| Quantity | SI | Legacy conversion | Notes |
|---|---|---|---|
| Absorbed dose | Gy = J kg⁻¹ | 1 rad = 0.01 Gy; 1 cGy = 0.01 Gy | Clinical Rx in Gy/cGy |
| Kerma | Gy | — | K_air for photons |
| Equivalent/effective dose | Sv | 1 rem = 0.01 Sv; 1 cSv = 0.01 Sv | mSv effective ≠ mGy absorbed |
| Exposure | C kg⁻¹ air | 1 R = 2.58×10⁻⁴ C kg⁻¹; ≈8.77 mGy/R air kerma (spectrum-dependent) | Level A/B |
| Activity | Bq = s⁻¹ | 1 Ci = 3.7×10¹⁰ Bq; 1 mCi = 37 MBq | NM dosing in MBq |
| Fluence / energy fluence | m⁻² / J m⁻² | — | Transport variables |

Brachytherapy strength in U (µGy·m²·h⁻¹); CT dose in mGy·cm (DLP); protection quantities in mSv.

### 12.5.2 Energy and LET units

| Unit | Context |
|---|---|
| keV / MeV | diagnostic (20–150 keV) / therapy (MV) ranges |
| MeV cm² g⁻¹ = keV µm⁻¹ (exact) | mass stopping power ≡ LET unit |
| LET <~10 keV µm⁻¹ | low-LET (photons, electrons) |
| LET >~100 keV µm⁻¹ | high-LET (α, carbon ions, BNCT products) |
| Bragg-peak LET | ~×3–5 entrance value; distal RBE rise |
| 511 keV | annihilation γ pair |
| BNCT products | 2.34 MeV α; 1.47 MeV ⁷Li; range ~5–9 µm tissue |
| Proton range | ~1 cm per ~10 MeV (rough); R ∝ E^1.75 Level B |
| ȳ lineal energy | keV µm⁻¹ microdosimetric |

## 12.6 Timeline of major milestones

| Year | Milestone | Key | Cite |
|---|---|---|---|
| 1895–1902 | X-rays; radioactivity; radium | Röntgen; Becquerel; Curies | B1, B3, B4 |
| 1913 | Hot-cathode tube | Coolidge | B2 |
| 1928 | Linac principle | Widerøe | B6 |
| 1930s | Fractionation doctrine | Coutard, Regaud | B5 |
| 1941–48 | Betatron; traveling-wave linac | Kerst; Dossett | B8, B7 |
| 1946 | First proton patient | Lawrence (Berkeley) | — |
| 1951 | First Co-60 teletherapy; first linac patient | Saskatoon; Hammersmith line | — |
| 1958–65 | CPMG; spin-echo MRI physics; diffusion encoding | Meiboom–Gill; Hahn; Stejskal–Tanner | B29, B28 |
| 1963–68 | CT mathematics; early SPECT; first Gamma Knife | Cormack; Kuhl; Leksell | B13, B23, B11 |
| 1971–77 | First patient CT; MRI; first PET; spin-warp | Hounsfield; Damadian/Lauterbur/Mansfield; Phelps; Mansfield | B14, B15, B16, B17, B21, B22 |
| 1980s | IMRT inverse planning | Brahme | B9, B10 |
| 1983 | TOF-PET concept | Budinger | B108 |
| 1985 | Gamma Knife clinical series | Leksell et al. | B12 |
| 1990 | BOLD-fMRI | Ogawa et al. | B18 |
| 1994 | HIMAC carbon therapy; first CyberKnife patient | — | — |
| 1999–2000 | TG-51; SENSE; TRS-398 | Alfonso; Pruessmann; Andreo | B39, B30, B38 |
| 2009 | GRAPPA; ICRP 103 | Breuer; ICRP | B31, B57 |
| 2010–13 | QUANTEC; range-verification review | QUANTEC; Knopf–Lomax | B101, B97 |
| 2014–19 | FLASH demonstrated; X-ray FLASH; first-in-human | Favaudon; Montay-Gruel; Bourhis | B116–B120 |
| 2022–23 | 10.5T human MRI; FAST-01 proton FLASH | —; Mascia et al. | B121 |

## 12.7 Key figures table

| Figure | Contribution | Installment |
|---|---|---|
| Röntgen / Becquerel / Curies | Discovery era (X-rays, radioactivity, radium) | 1–2 |
| Coolidge | Hot-cathode tube | 1–2 |
| Coutard / Regaud | Fractionation doctrine | 2 |
| Widerøe / Kerst / Dossett / Lawrence | Linac principle → betatron → clinical linac → cyclotron/protons | 2 |
| Cormack / Hounsfield | CT mathematics → first patient CT | 2 |
| Damadian / Lauterbur / Mansfield | MR contrast → image formation → spin-warp | 2 |
| Ogawa | BOLD-fMRI | 2 |
| Phelps / Hoffman / Kuhl | Clinical PET lineage | 2 |
| Leksell | Gamma Knife | 2 |
| Brahme | IMRT inverse planning | 2 |
| Goitein / Koehler | Proton therapy planning/physics | 2 |
| Bragg / Gray | Bragg curve; gray unit; target theory | 4–5 |
| Attix | Cavity theory; Spencer–Attix | 5 |
| Meiboom–Gill / Stejskal–Tanner | CPMG; diffusion encoding | 5 |
| Pruessmann / Breuer | SENSE; GRAPPA | 5, 6 |
| Fowler / Thames / Elkind–Sutton | LQ; incomplete repair; repair halftime | 5 |
| Brenner–Hall / Pearce | CT radiation-risk assessment | 9–11 |
| Budinger | TOF-PET | 10 |
| Favaudon / Vozenin / Bourhis | FLASH effect | 6, 10–11 |

## 12.8 Standards and protocols index

**Dosimetry codes:** IAEA TRS-398 [B38]; TRS-483 small fields [B52]; MC guide STI/PUB/1548 [B50]; AAPM TG-51 [B39]; TG-106 electrons [B43]; TG-155 IMRT commissioning [B46]; TG-184 TPS beam data [B47]; TG-219 independent calculation [B48]; ICRU 49/60/62 (heavy particles, quantities, proton prescribing) [B35, B37, B36].

**Brachytherapy/MIRD:** TG-43/TG-43U [B44]; MIRD Pamphlets 11/14 [B64, B65]; ICRU 44/50.

**QA:** TG-40 [B40]; TG-53 [B41]; TG-142 [B42]; TG-148/218 [B45]; AAPM Report 184 CBCT [B49]; TG-100 MRI; TG-23/66/116/204 CT; AIUM/ACR US; IEC 60601-2-33 (MR); IEC 62127 + NEMA UD-3 (US indices) [B66].

**Protection:** ICRP 60/103 [B56, B57]; ICRP 116 [B58]; ICRP 128 via [B113]; ICRP 139/149 (occupational-in-medicine; flag pending); NCRP 116 [B62]; NCRP 147/151 shielding [B60, B61]; IAEA BSS GSR-3 [B53]; NS-R-1 [B54]; Safety Series 112 [B55]; NRC 10 CFR 35 (patient release; verify revision); ICRU 38 [B32]; MIRD formalism pamphlets.

**Imaging/regulatory:** AAPM/RSNA guidelines; DICOM; FDA 510(k) pathway (regulatory, not physics).

## 12.9 Recommended textbooks and review articles

Full annotated list in `plan/BIBLIOGRAPHY.md` (115 entries). Condensed spine:

**Textbooks (Tier 3):** Khan [B67]; Podgorsak IAEA handbook [B68]; Cherry/Sorenson/Phelps [B69]; Bushberg et al. [B70]; Webb [B71]; Hedrick et al. [B72]; Hendee & Ritenour [B73]; Metcalfe et al. (historical) [B74]; Van Dyk [B75]; Paganetti proton therapy [B78]; Hall & Giaccia [B79]; Joiner & van der Kogel [B80]; Haacke et al. [B81]; Liang & Lauterbur [B82]; McRobbie et al. [B83]; Huettel et al. [B85]; Zagzebski [B86]; Kremkau [B87]; Henderson et al. [B88]; ter Haar [B89]; Cember & Johnson [B91]; Attix [B92]; Rossi & Zaider [B93].

**Frontier reviews (Tier 4):** Durante & Loeffler [B95]; Jäkel [B96]; Knopf & Lomax [B97]; Phelps [B98]; Wahl et al. [B99]; Muir & Rogers [B100]; QUANTEC/Emami/Okunieff/Marks [B101–B104]; Brenner & Hall / Pearce [B105, B106]; Geant4 [B107]; Budinger [B108]; Gofman [B109]; FLASH B116–B121; IAEA QA [B110].

**Databases (Tier 5):** NIST XCOM [B111]; ESTAR/PSTAR [B112]; ICRP/ICRU coefficients [B113]; AAPM archive [B114]; IAEA RPO + BIPM SI [B115].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:        VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:            40 — Medical Physics
CURRENT DOCUMENT ID:       PHYS-D40
CURRENT PART:              12 (COMPLETE — reference & technical archive)
CURRENT CHAPTER:           — (Part 12 has no chapters; §§12.1–12.9 complete)
COMPLETED SECTIONS:        12.1 (six sub-domains, ~150 condensed terms),
                           12.2 equation index (~25 relation groups),
                           12.3 symbol index (Greek + Latin, multi-context
                           disambiguated), 12.4 constants (12.4.1 μ_en/ρ,
                           12.4.2 stopping/ranges, 12.4.3 ~14 nuclide
                           classes), 12.5 unit conversions (dose/
                           protection/legacy; energy/LET), 12.6 timeline
                           (~40 milestones), 12.7 key figures (~25
                           grouped entries), 12.8 standards index, 12.9
                           recommended texts
SECTIONS IN PROGRESS:      —
REMAINING SECTIONS:        Part 13 (critical synthesis §§13.1–13.6),
                           Part 14 (research bibliography §§14.1–14.5)
APPROXIMATE WORD COUNT:    ~4,9xx (this installment; cumulative ~104,9xx —
                           wc-verified figure in 00_metadata.json)
SOURCES CONSULTED:         Consolidated Parts 1–11; B32–B37 ICRU; B38–B52
                           protocols; B53–B66 protection/standards;
                           B67–B94 textbooks; B95–B110 reviews/primaries;
                           B111–B115 databases
EQUATIONS DOCUMENTED:      Equation index §12.2; unit-conversion
                           identities §12.5
IMPORTANT CONCEPTS ESTABLISHED: Condensed ~150-term glossary; equation/
                           symbol indexes as retrieval layer; explicit
                           "machine/patient-specific values not archived"
                           rule; Level-B flagging of spectrum-averaged
                           coefficients and decay tables
CROSS-REFERENCES CREATED:  §12.1.1 → §3.3–3.4, §5.9; §12.1.2 → §4.1,
                           §5.1–5.4, §6.2, §7.6; §12.1.3 → §5.6–5.8,
                           §6.6, §10.2, §11.5; §12.1.4 → §4.7–4.10,
                           §5.6–5.7, §7.10–7.15, §10.4–10.6; §12.1.5 →
                           §7.2–7.9, §8.3–8.5, §9.x, §11.4; §12.1.6 →
                           §8.11–8.12, §9.8; §12.2 → Parts 4–10
                           derivations; §12.4 → B111–B113; §12.8 →
                           B38–B66 protocols
UNRESOLVED RESEARCH QUESTIONS: All Part-11 open problems remain open
                       (FLASH mechanism Level D; proton range ~2–3%
                       Level B; LQ/LEM–MKM Level C; effective dose
                       Level B); Part-14 must complete bibliography
                       keying for trial references (DAHANCA, RTOG 0618,
                       FAST-01 context) and ICRP 140/149 clarification
KNOWN ERRORS REQUIRING REVIEW: All carried flags from Inst-12 remain
                       operative: TG-43 Level B; proton range ~2–3%
                       Level B; FLASH mechanism Level D; ~40 Gy/s
                       Level C; α/β, TCP/NTCP Level B; LEM/MKM
                       ~20–30% Level C; LQ validity 10 Gy/fx Level C;
                       P_ion sign convention Level C review; ICRP 103
                       pending ICRP 140/149; microdosimetry ȳ_D
                       example Level B; MIRD voxel S-values Level A/B;
                       spectral-CT basis vectors Level B; uEXPLORER
                       ~40× Level B; SiPM ~200–300 ps Level B;
                       prompt-gamma ~10⁻³/proton Level B; low-dose
                       epidemiology Level B confounding; DL validation
                       Level C; synthetic CT HU ~50–100 Level B;
                       DAHANCA/RTOG 0618/FAST-01 trial keys pending
                       Part-14. NEW this installment: μ_en/ρ
                       spectrum-averaged values Level B
                       (beam-specific caveats stated); decay-data
                       half-lives Level B metrology; unit conversions
                       Level A definitional; LET identity Level A;
                       timeline entries without bibliography keys
                       (Berkeley 1946 proton, 1951 Co-60/linac firsts,
                       HIMAC/CyberKnife 1994, 10.5T ~2022) flagged
                       Level B institutional-history pending Part-14
                       primary keys
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-14.md — Parts 13–14
                       (final installment). Part 13 critical synthesis:
                       §13.1 intellectual achievements; §13.2 most
                       powerful explanatory principles; §13.3 strongest
                       experimentally verified results; §13.4 conceptual
                       and mathematical limitations; §13.5 unresolved
                       questions and future development; §13.6
                       relationship with other sciences. Part 14 research
                       bibliography: §14.1 primary sources; §14.2
                       authoritative textbooks; §14.3 review articles
                       and monographs; §14.4 standards and regulatory
                       documents; §14.5 web resources and databases —
                       with full formal entries, resolving the
                       trial-reference keying gap and ICRP 139/149
                       clarification. On completion set
                       00_metadata.json status to "complete" and run the
                       audit per standards/AUDIT_PROMPT.md (S4).
```
