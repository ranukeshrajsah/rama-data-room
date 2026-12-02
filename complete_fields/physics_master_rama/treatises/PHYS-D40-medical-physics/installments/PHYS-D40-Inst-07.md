---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-07.md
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
actual_word_count: "8,015 (this installment, verified by wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 7"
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
ACTUAL WORD COUNT:      8,015 (this installment, verified by wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability
PRIMARY SUBJECTS:       Radiation dosimetry, radiotherapy physics, medical imaging physics,
                        nuclear medicine physics, ultrasound physics, MRI physics,
                        radiation protection and health physics
RELATED DOMAINS:        PHYS-D11, D12, D14, D15, D20, D23, D38, D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: Bremsstrahlung spectrum integrals; Richardson–Dushman emission;
                        relativistic kinematics; exponential attenuation and buildup;
                        PDD/TMR formalism; TG-43 geometry factors; LQ/BED/EQD2;
                        modulation-factor bookkeeping; geometric arc/helical dosimetry
EXPERIMENTAL REQUIREMENTS: None assumed; protocols and QA procedures developed in Parts 8–9
PRIMARY SOURCES:        ICRU Reports 35, 49, 60, 62; IAEA TRS-398; IAEA Podgorsak handbook;
                        AAPM task-group reports 40, 53, 106, 142, 148, 155, 184, 219
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Attix; Cember & Johnson; Hall & Giaccia; Joiner & van der Kogel;
                        Paganetti; Bentel; Van Dyk; Metcalfe/Jones/Smith
KNOWN LIMITATIONS:      Installments 8–14 pending; Parts 7B–14 incomplete;
                        Part 7A completed in full within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-08.md (Part 7B — imaging phenomena, §§7.10–7.15)
```

**Installment:** 07 · **Parts covered:** Part 7A (complete — §§7.1–7.9) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–6: Parts 1–6 are complete. Part 5 supplied the governing equations; Part 6 supplied the computational models built on them. This installment asks the complementary physical question: **what machine, source, or delivery geometry produces the beam, and what happens to it on the way to and through the patient?** Sections 7.1–7.3 cover *radiation production* — the X-ray tube, the clinical linear accelerator, and accelerator/radionuclide sources. Sections 7.4–7.5 cover *brachytherapy and external-beam transport* — sealed-source physics (air-kerma strength, anisotropy, TG-43) and the depth-dose formalism (PDD, TMR, heterogeneity corrections) that turns linac output into patient dose. Section 7.6 covers *charged-particle phenomena* — the Bragg curve and its exploitation. Sections 7.7–7.9 cover the *therapy phenomena layer* — radiobiological response functions, image guidance and extreme hypofractionation, and the mechanical-electrical phenomena of modulated delivery. Level B clinical conventions are flagged throughout; carried-forward open questions — FLASH dose-rate biology (B116–B121), proton range/RBE uncertainty, the LEM/MKM discrepancy — are re-encountered where they bear on the phenomena described.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS OF MEDICAL RADIATION

Part 7 is organized into two halves. **Part 7A (this installment)** treats phenomena governing *production, transport, and therapy*: how ionizing radiation is generated (§§7.1–7.3), how sealed and external sources deliver it (§§7.4–7.5), what charged-particle beams do in tissue (§7.6), and how delivered dose becomes biological and geometric effect (§§7.7–7.9). **Part 7B (next installment)** treats the same question for imaging: projection radiography, CT, MRI, ultrasound, and nuclear-medicine physics (§§7.10–7.15). The organizing principle is identical: for each modality, *which physical phenomenon is exploited, which is a nuisance, and which is a hard boundary condition on performance.* In 7A the exploited phenomena are Bremsstrahlung production, RF acceleration, inverse-square and inverse-depth dose falloff, the Bragg peak, and LQ-model sparing; the nuisances are heel effect, beam horns, scatter disequilibrium, nuclear fragmentation, motion, and MLC leakage; the boundary conditions are proton range uncertainty, the ~3%/3 mm IMRT agreement problem, and the unresolved FLASH mechanism.

## 7.1 X-ray tube physics

### 7.1.1 Thermionic emission

The clinical X-ray tube descends directly from Coolidge's 1913 hot-cathode design [D40-B2, Level A for history]. Electrons boiled off a thoriated-tungsten filament by thermionic emission are accelerated across 20–150 kVp. Emission follows Richardson–Dushman, J = A_R T² exp(−φ/kT), with tungsten φ ≈ 4.5 eV and A_R ≈ 60 A cm⁻² K⁻²; at filament temperatures ~2200–2600 K the current density is ~0.1–1 A cm⁻² [Level A law; Level B operating points]. Tube current (mA) is set by filament temperature; kVp sets electron energy. Two constraints dominate: **space-charge limitation** — mutual repulsion caps current at roughly I ∝ V^(3/2) — and **anode heat loading**, which for a rotating anode (~1–2 kg copper-tungsten at 3,000–10,000 rpm, focal-track speeds ~10²–10³ m/s) limits continuous power to ~3–5 kW while permitting ~50–100 kW instantaneous [Level B]. Diagnostic tubes run ~100 kVp at 10–500 mA.

### 7.1.2 Bremsstrahlung spectrum

Electron deceleration in the anode produces a continuous photon spectrum extending to the endpoint E_max = e·V (keV photons per kVp). Kramers' law, dI/dE ∝ Z(E_max − E)/E, is a non-relativistic approximation ignoring anode self-absorption [Level B]. Two features matter clinically: the **mean photon energy** is roughly one-third to one-half of E_max — a 120 kVp spectrum averages ~50–60 keV — and the spectrum **hardens** with filtration, each mm of added aluminum preferentially removing low-energy photons and raising HVL from ~3–4 mm Al at 80 kVp to ~5–6 mm Al at 120 kVp [Level B; cross-sections per NIST XCOM [D40-B111]]. At megavoltage energies the tube is abandoned: clinical linacs (§7.2) produce 6–25 MV photons, and even orthovoltage therapy (200–500 kVp) relies on heavy filtration — 1–3 mm Cu plus Al — to suppress the low-energy component that would overdose skin [D40-B67, Level A era].

### 7.1.3 Characteristic X-ray lines

Superimposed on the continuum are discrete characteristic lines from inner-shell ionization followed by radiative filling. Tungsten anodes give Kα₁/Kα₂ at 59.3/58.0 keV and Kβ ~67.2 keV; molybdenum anodes (mammography) give Kα ~17.4 keV — chosen because the photoelectric cross-section of breast tissue peaks just above the calcium K-edge (4.04 keV) while remaining dose-efficient [D40-B70, Level A for energies; Level B for rationale]. The characteristic-to-continuum ratio scales roughly as Z·(E_binding/E)³, so characteristic radiation is significant diagnostically but negligible (>99% continuum) at megavoltage energies [Level B]. Mammography is constrained by the Mo anode's self-absorption edge (~20 keV), forcing Mo, Rh/Rh, or W/Rh target-filter combinations — tube material selection tied directly to imaging performance [Level B].

### 7.1.4 Focal spot and heel effect

The **focal spot** — the anode area struck by electrons — sets geometric unsharpness, u_g ≈ f·d/F, for focal size f, object–detector distance d, source–object distance F [Level A for geometry]. Line-focus anodes tilt the target 12–20° so the *effective* focal spot foreshortens in the anode-cathode direction — at the price of the **heel effect**: self-absorption in the anode drops intensity by up to ~30–40% from cathode to anode side of the field [Level B]. Diagnostic work compensates with heel-compensation filters; orthovoltage therapy historically exploited the heel gradient as a crude wedge. Acceptance testing (TG-53/TG-142 lineage [D40-B41, B42]) measures this variation directly.

### 7.1.5 Filtration and beam hardening

**Filtration** — inherent (glass, oil, anode backing) plus added (Al, Cu, Pb for therapy; Mo/Rh/W for mammography) — shapes the spectrum and produces **beam hardening**: preferential removal of low-energy photons raises mean energy with depth, so effective attenuation decreases with depth. This is why I(x) = I₀e^(−μx) fails quantitatively for polyenergetic beams, why PDD curves steepen-then-flatten, and why uncorrected hardening produces CT cupping artifacts [Level A physics; Level B magnitudes; D40-B70, B68]. At 6 MV the Compton fraction exceeds ~80% of tissue interactions and skin dose falls to acceptable levels without heroic filtration — the physical basis of the orthovoltage→megavoltage transition of Part 2 §2.2 [Level B].

**Figure 7.1 (described)** — *Spectrum shaping and its depth consequences.* Left: Kramers continua for 80 kVp Mo and 120 kVp W anodes with characteristic lines marked (Mo Kα 17.4 keV; W Kα 59.3/58.0 keV) and successively filtered spectra showing low-energy suppression and mean-energy shift. Right: resulting depth-dose curves in water — unfiltered vs hardened — demonstrating beam hardening as slope-then-flattening, with d_max shifting slightly deeper. Arrows link each spectral feature to its dosimetric consequence: characteristic lines → differential tissue weighting; hardening → μ_eff decreasing with depth; heel effect noted on the focal-spot inset.

## 7.2 Linear accelerator physics

### 7.2.1 RF acceleration principles

The clinical linac replaced the tube above ~500 kVp because no practical voltage source reaches megavolts [D40-B7, Level A for history]. In the **RF accelerator**, electrons from a thermionic gun are injected into a waveguide and gain energy from the longitudinal field of a microwave pulse. Phase stability requires synchronism between electron transit time and RF period; off-crest particles gain less or slip into decelerating phase and are lost. The accelerating gradient is breakdown-limited to ~10–30 MV/m in clinical structures, so multi-MeV beams need ~1–2 m of waveguide with many gaps [Level A mechanism; Level B parameters]. Beam current is pulsed: ~2–6 µs macropulses at 100–400 Hz, containing microbunches spaced by the RF period (~0.33 ns at 3 GHz), with dose rate set by pulse repetition and beam current — the quantity that later becomes the FLASH parameter (§7.7.2) [Level B].

### 7.2.2 Traveling-wave vs standing-wave structures

In a **traveling-wave (TW) structure** the RF wave propagates along the guide and electrons travel with it, sampling the accelerating field continuously. In a **standing-wave (SW) structure** the guide forms a cavity resonance; electrons shuttle between gaps, gaining energy twice per RF cycle. SW structures dominate modern 6 MV linacs for efficiency and compactness; TW is favored at higher energy and for electron modes [Level A distinction; Level B deployment]. The 2.998 GHz S-band frequency (λ ≈ 10.0 cm) persists from radar heritage, though X-band (~11 GHz) and C-band variants exist [Level A for frequency; Level B for variants]. Dose is monitored by redundant transmission ionization chambers calibrated in monitor units, MU ≈ cGy under reference conditions [Level A principle; Level B calibration].

### 7.2.3 Bending magnets and beam transport

After acceleration the beam is steered and (for photons) converted to X-rays. **Bending magnets** exploit p = 0.2998·Bρ (GeV/c, B in tesla, ρ in m): a 6 MeV electron (p ≈ 0.006 GeV/c) in a 0.5 T field bends with ρ ≈ 4 cm — a tight bend folding the waveguide into the compact slab geometry of clinical linacs, typically 270° or 90° [Level A formula]. At 18–25 MV the radius grows and achromatic bending with quadrupoles preserves beam quality. Emittance through the magnet sets focal-spot quality and hence penumbra. For photons the beam strikes a **bremsstrahlung target** (tungsten ~7–9 mm at 6 MV) where ~10–30% of electron energy converts to photons; the remainder heats the actively cooled target (~50–100 kW peak) [Level B]. For electrons, scattering foils or scanning shape the beam before applicators (§7.2.6). Flattening-filter-free (FFF) linacs omit the filter, producing a forward-peaked beam reshaped by treatment planning — central to SBRT delivery (§7.8) [Level B].

### 7.2.4 Flattening filters and wedges

The raw photon beam is forward-peaked; **flattening filters (FF)** — shaped aluminum or copper attenuators, thicker on axis — produce the field flatness (dose uniformity within a few percent) required clinically. FF scatter produces residual off-axis maxima, the **horns**, ~5–15% depending on field size and depth [Level B]. FFF mode removes the filter, raising central-axis dose ~1.5–2× at the same MU rate with a peaked profile that the TPS must model explicitly [Level B]. **Wedges** — physical angled attenuators or virtual wedges from asymmetric jaws or MLC modulation — produce dose gradients of specified angle (15°–60°); the **wedge factor** (wedge/open dose-rate ratio, typically 0.7–0.9) is a commissioning quantity in TRS-398 formalism [D40-B38, Level A].

### 7.2.5 Multi-leaf collimators (MLC)

**MLCs** are banks of computer-controlled tungsten leaves shaping the field: typically 40–80 leaf pairs, leaf width 2.5/5/10 mm at isocenter, leaf speed ~2–3 cm/s, interleaf transmission ~1.5–2.5%, tongue-and-groove reducing the straight-through gap to ~0.5–1 mm effective leakage [Level B]. Leaves move per control point (100–400 per IMRT field), turning a static jaw-defined field into a time-varying aperture — the physical basis of IMRT (§7.9). MLC-defined penumbra is slightly wider than jaw-defined (~1–3 mm degradation from finite leaf width and rounded ends) [D40-B51, Level B]. MLC dosimetric parameters (transmission, tongue-and-groove, leaf-end offset) are beam-data items commissioned under TG-184/TG-106 [D40-B47, B43].

### 7.2.6 Electron applicators and cones

Electron beams cannot use photon jaw collimation because their sharp lateral falloff is destroyed by scatter; they pass through **scattering foils** (or are scanned) and are collimated by **electron applicators** — cones of ~1–4 cm radius with thin plastic scatter plates — that define field size while preserving the distribution. Applicator position changes effective energy and output, so applicator-specific factors and profiles are commissioned per cone [D40-B43, Level A formalism]. The sharp distal falloff (practical range ~half the CSDA range, §5.4) suits superficial and nodal treatments; cone geometry and the ~5–10 cm foil-to-surface air gap are dosimetric parameters because air scatter broadens the beam and changes output [Level B].

## 7.3 Betatrons and other accelerator sources

### 7.3.1 Betatrons

The **betatron**, invented by Kerst in 1941, accelerates electrons by induction — a time-varying magnetic flux drives a circumferential electric field that keeps pace with the orbit [D40-B8, Level A]. Historical betatrons reached 20–50 MeV and served clinically for electron therapy (6–25 MeV, 1970s–80s) and later photon beams from thick targets. The mechanism's elegance — acceleration and focusing from one magnet — is offset by the 2:1 field-index instability and orbit sensitivity to field errors, so linacs superseded betatrons for therapy, but they remain the bridge between electrostatic accelerators and synchrotrons [Level A mechanism; Level B history].

### 7.3.2 Microtrons

The **microtron** is a CW or pulsed accelerator in which electrons recirculate through a single RF cavity while their orbit radius grows each turn, reaching MeV energies compactly. Microtrons (e.g., the Scanditronix series) delivered 4–25 MeV electrons clinically through the 1990s and serve in research isotope production; they are no longer competitive with linacs for new photon installations but remain in niche use [Level B].

### 7.3.3 Cyclotrons for radionuclide production

**Cyclotrons** accelerate protons or deuterons in a constant field with an RF cavity; extracted 10–70 MeV proton beams produce PET/SPECT radionuclides by (p,n), (p,α), or (p,2n) reactions on enriched targets: ¹⁸F (t½ 109.8 min) from ¹⁸O(p,n)¹⁸F dominates PET supply; ¹¹¹In, ¹²³I, ⁶⁷Ga, and ⁸²Rb (via a ⁸²Sr generator) fill diagnostic niches; ⁶⁸Ga generators enable PSMA PET [D40-B69, B72, Level A reactions; Level B logistics]. A 16–30 MeV H⁻ cyclotron in a self-shielded vault delivers curie-level ¹⁸F daily; beam energy tunes the radionuclidic impurity spectrum and hence imaging background [Level B]. Cyclotrons also produce the β⁺ emitters for theranostic pairs (⁶⁸Ga/¹⁷⁷Lu, ⁶⁴Cu) of Part 2 §2.10 [Level B].

### 7.3.4 Synchrotrons for research isotopes and particle therapy

**Synchrotrons** — circular machines with RF cavities and ramped bending magnets — reach GeV energies and serve dual roles. For radionuclides, high-energy protons drive spallation producing research isotopes (e.g., ⁸⁹Zr, ⁶¹Cu) inaccessible to compact cyclotrons [Level B]. For therapy they are the accelerator of choice for carbon and heavier ions: GSI, HIMAC (first patient 1994), and CNAO (operational 2012) all use synchrotron-class rings or gantries to deliver ¹²C beams of ~200–400 MeV/u with controlled extraction [D40-B78, B95, Level A facilities; Level B energies]. Proton installations use cyclotrons (compact, fixed energy, degraders) or synchrotrons (variable energy, active scanning) [Level B].

## 7.4 Brachytherapy source physics

### 7.4.1 The source lineage: Ra-226 → Cs-137 → Ir-192 → Pd-103/Au-198/Co-60 → I-125/Y-90/Lu-177

Brachytherapy — from Greek *brachys*, "short" — places sealed sources in or against tissue [D40-B44, Level A]. The source landscape evolved along three axes: half-life matched to treatment duration, photon energy matched to penetration, and radiation type. **Ra-226** (T½ 1600 y) was the original source but its gaseous daughter Rn-222 made encapsulation critical; mean γ ~0.8 MeV gave high penetration. **Cs-137** (T½ 30.05 y, γ 662 keV, 85% branch) replaced Ra for LDR intracavitary work [Level A half-lives; Level B roles]. **Ir-192** (T½ 73.83 d, mean γ ~380 keV) became the HDR workhorse — its short half-life forces source exchanges every ~3 months, which is precisely what makes remote afterloaders practical. **Pd-103** (T½ 16.99 d, mean photon ~21 keV) and **I-125** (T½ 59.4 d, ~28–30 keV) are LDR prostate seeds exploiting steep low-energy falloff (range ~1.5–2 cm in tissue) to spare rectum and urethra. **Au-198** (T½ 2.70 d, 412 keV) and **Y-90** (T½ 64 h, β⁻ max 2.28 MeV) serve specialized roles including liver radioembolization [Level B]. **Co-60** (T½ 5.27 y, γ 1.17/1.33 MeV) survives in HDR afterloaders and in the 201-source Gamma Knife (§7.8.4). The newest member is **Lu-177** (T½ 6.65 d, β⁻ max 497 keV plus γ 208/113 keV ~11%/6.4%) for targeted radiopharmaceutical therapy (Lu-177-PSMA, Lu-177-DOTATATE) — the β⁻ does the therapy and the γ enables imaging; this is Part 7A's boundary with Part 10 nuclear-medicine imaging [D40-B59, B64, Level B].

### 7.4.2 Source encapsulation and anisotropy

Every clinical source is **encapsulated** — Ir-192 in a double-welded stainless capsule ~3–4 mm diameter; seeds in titanium or silver jackets — to prevent leakage and define clean dosimetry geometry. Encapsulation creates two realities. First, **anisotropy**: dose rate varies with angle through self-absorption in capsule, weld, and source geometry; the TG-43 anisotropy function F(r,θ) captures this, with values near the transverse plane differing from the 90° value by ~5–15% at 1 cm for Ir-192 seeds and more near source ends [D40-B44, Level A formalism; Level B magnitudes]. Second, **air-kerma strength** S_K — the air-kerma rate at 1 m times distance squared — is the calibration quantity transferring to dose via Λ (§7.4.3). For seeds, ~0.1–0.2 mm Ti attenuates already-low-energy I-125/Pd-103 photons by ~10–30%, so seed design trades shielding against dose rate [Level B]. HDR sources undergo leakage (<0.1% of S_K at 1 m) and wipe tests per regulatory limits [D40-B44, B53, Level A frame].

### 7.4.3 Air-kerma strength S_K and the TG-43 formalism

**Air-kerma strength** S_K is the air-kerma rate at 1 m from the source center times the square of the distance, in units U = µGy·m²·h⁻¹ (= cGy·cm²·h⁻¹). It is measured with a calibrated well chamber and serves as the source-strength standard because air kerma is nearly spectrum-independent in the megavoltage range [D40-B38, B44, Level A]. Dose rate at (r,θ) follows the **TG-43 two-dimensional formalism** [D40-B44, Level A]:

Ḋ(r,θ) = S_K · Λ · [G_L(r,θ)/G_L(r₀,θ₀)] · g_L(r) · F(r,θ)

with Λ the dose-rate constant (~1.11 cGy·U⁻¹·h⁻¹ for Ir-192 [Level B]), G_L the line-source geometry function, g_L(r) the radial dose function, and F(r,θ) the 2D anisotropy function. Beyond ~5 cm the line-source approximation reduces to Ḋ ≈ S_K·Λ·r⁻² with tabulated corrections — the inverse-square law making brachytherapy a steep-gradient modality par excellence [Level A].

**Worked Example 7.1 — HDR Ir-192 dose rate from air-kerma strength.** *Given:* an Ir-192 HDR source with S_K = 40,000 U (typical clinical range 30,000–50,000 U [Level B]); Λ = 1.11 cGy·U⁻¹·h⁻¹; compute dose rate at 1 cm on the transverse axis, neglecting anisotropy. *Solution:* At r = 1 cm the geometry-function ratio, g_L(1 cm) ≈ 0.99, and F(1 cm, 90°) ≈ 1.0 by convention are all ≈ unity at the reference point, so Ḋ(1 cm) ≈ S_K·Λ = 40,000 × 1.11 = 44,400 cGy/h = 444 Gy/h. *Unit check:* U·(cGy·U⁻¹·h⁻¹) = cGy·h⁻¹ ✓. *Interpretation:* one 40,000 U Ir-192 source delivers ~444 Gy/h at 1 cm — this is why HDR fractions of 5–10 Gy are delivered in 3–10 minutes and why the dwell-time calculation (seconds per position) is the entire dosimetric plan: dose = rate × time, with rate set by S_K decay (~0.9%/day for Ir-192) and position by the afterloader indexer. The inverse-square law means 2 cm delivers a quarter of 1 cm — the steep gradient that spares normal tissue but demands sub-mm source-position accuracy [D40-B44, Level B].

### 7.4.4 HDR vs LDR source design

**Dose-rate regime** partitions brachytherapy design. **LDR** (0.4–2 Gy/h) historically used Ra-226/Cs-137 implants left in place for days — continuous low dose letting normal tissue repair between sub-lethal-damage events. **HDR** (>12 Gy/h, hundreds of Gy/h at 1 cm) uses Ir-192/Co-60 driven by remote afterloader through a catheter; each dwell position is effectively a single high-dose-rate fraction and total effect depends on the *temporal pattern* of dwells — which is why inverse-planned HDR for cervix implants optimizes dwell times, not just positions [D40-B51, B79, Level B]. **PDR** pulses the source hourly to mimic LDR repair. Permanent implants (I-125/Pd-103 prostate seeds, ~140–160 seeds at ~0.3–0.5 mCi) deliver a decaying dose rate over months — the source decay itself is the fractionation schedule [Level B]. Regime choice is therefore a radiobiology decision executed through source physics.

## 7.5 External-beam transport phenomena

### 7.5.1 Depth-dose curves and PDD

Megavoltage photon dose does not decrease monotonically with depth: it rises from the surface through **build-up** to a maximum at **d_max** (~1.5 cm for 6 MV, ~3 cm for 18 MV) because forward-directed secondary electrons reach equilibrium only after traveling several millimeters — the CSDA physics of §6.2 [D40-B68, Level A mechanism; Level B d_max values]. Beyond d_max dose falls approximately exponentially with an *effective* attenuation steeper than narrow-beam μ because scatter is lost — the **percent depth dose (PDD)**, PDD(d) = 100·D(d)/D(d_max) at given field size and SSD [Level A definition]. PDD depends on energy, field size, and SSD, and is the primary beam-data quantity in TPS commissioning [D40-B47, B38]. For small perturbations PDD(d) ≈ 100·e^(−μ_eff·(d−d_max)) with μ_eff ≈ 0.03–0.04 cm⁻¹ for 6 MV water, flattening with depth as beam hardening reduces μ_eff [Level B].

**Worked Example 7.2 — SSD correction for PDD.** *Given:* 6 MV beam, PDD(10 cm) = 67% at SSD = 100 cm, 10×10 cm field; find the relative depth dose at 10 cm when SSD = 120 cm (extended-distance/isocentric delivery). *Solution:* PDD is tabulated at fixed SSD; changing SSD changes inverse-square geometry. The SSD correction (Mayneord-type) gives D_SSD′(d)/D_SSD(d) = [(SSD+d_max)/(SSD′+d_max)]² · [(SSD′+d)/(SSD+d)]² = [(100+1.5)/(120+1.5)]² · [(120+10)/(100+10)]² = (101.5/121.5)²·(130/110)² = 0.6980·1.3967 = 0.9750. *Unit check:* length ratios squared are dimensionless; × PDD fraction → corrected percent depth dose ✓. *Interpretation:* the 10 cm depth dose at SSD 120 cm is ~2.5% lower relative to d_max than at SSD 100 cm — small but clinically mandatory because output is specified at reference SSD and inverse-square is exact (Level A) while PDD is only tabulated at reference geometry (Level B). This is why every TPS implements SSD corrections or works in TMR formalism where geometry is normalized out (§7.5.2).

### 7.5.2 Tissue-maximum ratio (TMR)

**TMR(d, r_d)** — dose at depth d divided by dose at d_max for the same field size *at the depth* (isocentric geometry) — removes inverse-square dependence and is preferred for isocentric treatments and irregular fields [Level A definition]. TMR is related to PDD through the SSD/inverse-square correction inverted; TPSs tabulate TMR directly from measurement or Monte Carlo [Level A; Level B relation]. Its advantages: for SAD = 100 cm beams the field size at depth is fixed by collimator setting, removing one variable; TMR also enters the Clarkson sector-integration method for irregular fields and equivalent-square formalism for off-axis calculations [D40-B51, Level B].

### 7.5.3 Off-axis profiles and horns

Real photon beams are not flat: the **profile** shows horns (off-axis maxima from FF scatter, ~3–10% for 6 MV depending on field size and depth), a rounded penumbra (~3–7 mm 80–20%), and energy-dependent falloff at large off-axis distances. Off-axis softening — lower mean energy off-axis because the FF preferentially attenuates the central spectrum — makes off-axis PDD differ slightly from central-axis PDD, modeled in TPS by separate off-axis data or convolution kernels [Level B]. FFF beams are peaked by design (central/edge ratio ~1.5–2.5 at 10×10) with *less* off-axis softening because no FF hardens the spectrum [Level B].

### 7.5.4 Wedge and compensator effects

Physical wedges produce dose gradients by differential attenuation, with three physical consequences: (i) **beam hardening** along the thick edge — wedge-filtered spectrum is harder, so PDD through the wedge differs from open beam; (ii) **scatter asymmetry** — wedge scatter adds dose on the thin side; (iii) **heel effect within the wedge** — an additional gradient along the wedge direction [Level B]. TPSs model wedges as modified beam data (separate wedge profiles and PDDs per angle). **Compensators** — milled attenuators equalizing dose over irregular surfaces (tangent fields, breast tangents) — correct both contour irregularity and oblique incidence at the cost of CT-based planning and custom machining; largely superseded by MLC-based IMRT/VMAT but retained for specialized techniques [Level B].

### 7.5.5 Heterogeneity corrections (lung, bone, metal)

**Heterogeneity** — lung (ρ ≈ 0.3 g/cm³), bone (ρ ≈ 1.6–1.9 g/cm³), metal implants — violates the water-equivalent assumption of pencil-beam algorithms. Three effects must be corrected: (i) **primary attenuation** — less in lung, more in bone/metal; (ii) **electron transport** — secondary electrons travel farther in low-density lung, so dose at a lung point is *lower* than water-equivalent because electrons escape without local deposition (loss of lateral electronic equilibrium); (iii) **scatter disequilibrium** — reduced scatter from low-density regions lowers dose further [Level A mechanisms; Level B magnitudes]. Correction methods: **density-scaling (path-length)** corrects primary attenuation but fails for lateral electron transport — acceptable for large lung fields, error-prone below ~3–4 cm; **analytical convolution/superposition** (§6.4.2) models lateral transport in density-scaled kernels, better for lung but struggling with high-Z; **Monte Carlo** (§6.4.4) is the reference (~1–2%) but too slow for routine planning; **collapsed-cone** (§6.4.3) is the clinical compromise [D40-B51, B68, Level A taxonomy; Level B accuracy]. Bone is easier (higher density, modest MV photoelectric change); metal produces severe CT artifacts corrupting the density map, requiring artifact-reduction or bulk-density overrides [Level B].

## 7.6 Charged-particle phenomena

### 7.6.1 Bragg curve depth and range

Charged particles deposit dose differently from photons: continuous energy loss along a short track produces a **Bragg curve** rising to a sharp maximum at end of range — the **Bragg peak** — then falling to near zero within millimeters. The physics (§5.4) is the dE/dx ∝ 1/v² divergence of stopping power; the peak is broad for protons and narrow for heavier ions. Practical range R_p ≈ 0.5–0.7·R_CSDA [Level B]. The Bragg peak was recognized by W. H. Bragg in 1903 and exploited clinically by Lawrence (1946 proton, Berkeley) and later HIMAC/MedAustron/CNAO (carbon) [D40-B78, B95, Level A history; Level B physics].

### 7.6.2 Range-energy relationships

For protons in tissue, R ∝ E^p with p ≈ 1.75 (from S ∝ 1/β² relativistic kinematics [Level A scaling; Level B exponent]). A 150 MeV proton ranges ~15–16 cm in water — matching deep-seated tumor depth from a gantry; 200 MeV reaches ~26 cm for pelvis [Level B; verify against PSTAR [D40-B112]]. Range straggling (~1–3% of range) sets distal falloff width; combined with beam-energy spread and CT-range conversion uncertainty (~1–2% of range, the dominant error), total proton range uncertainty is ~2–3% of range — at 15 cm depth, ~3–5 mm — which is why proton plans add distal range margins and why in-vivo verification (prompt-gamma, PET activation) is an active area [D40-B97, Level A problem; Level B numbers]. Carbon ions have a steeper per-nucleon relation but the same uncertainties compounded by fragmentation (§7.6.5).

### 7.6.3 RBE along track (proton vs carbon)

**RBE** varies along the track because LET increases as the particle slows. Protons: track-averaged LET rises from ~0.5 keV/µm in the entrance to ~10–20 keV/µm at the peak, RBE from ~1.0 to ~1.3–1.7 at the distal falloff — clinical convention applies flat RBE = 1.1 (§5.8, §6.3.3) [Level B]. Carbon: the primary ¹²C ion reaches LET ~10–30 keV/µm at the peak with RBE ~2–3 averaged over the SOBP and ~4–5 at the distal edge — why carbon is preferred for radioresistant tumors and why normal tissue beyond the peak sees only low-LET fragments (§7.6.5) [Level B; model dependence is the LEM/MKM discrepancy of §6.7, Level C]. The **oxygen effect** also weakens for high-LET radiation: OER falls from ~2.5–3 for photons to ~1.0–1.5 for carbon at the peak, so hypoxic tumor cores respond better to carbon [Level B; §7.7.3].

### 7.6.4 Distal falloff sharpness

The **distal falloff** — dose decrease from 80% to 20% of peak beyond the Bragg peak — is the clinical signature of particle therapy: ~3–6 mm for protons (range straggling + energy spread), ~1–3 mm for carbon (less straggling per unit range) [Level B]. The sharpness is both advantage and vulnerability: it spares the organ-at-risk immediately distal but demands sub-millimeter range accuracy because a 2 mm range error shifts the high-dose region by 2 mm — the reason for range margins and in-vivo verification research [D40-B97, Level A problem; Level B widths].

### 7.6.5 Fragmentation tail (carbon ions)

Inelastic nuclear interactions fragment ¹²C into lighter ions (p, α, Li, Be, B) with lower charge and higher velocity for the same rigidity — they penetrate *beyond* the primary Bragg peak, producing a **fragmentation tail** of dose extending several centimeters past it, carrying ~10–20% of total dose with lower LET (RBE ~1–1.5) but nonzero biological effect [Level B]. This is the major proton-vs-carbon difference: protons produce a relatively clean Bragg curve (secondary production is a small correction), while carbon's tail is a first-order dosimetric and radiobiological feature modeled explicitly in TPS (analytical Bragg-curve models of §6.3.2 include a tail term) [D40-B78, B95, Level B]. The tail means carbon's distal sparing is *less* sharp than the primary curve suggests — dose falls not to zero but to a low-LET plateau [Level B].

### 7.6.6 Nuclear interactions in tissue

Both beams undergo **nuclear interactions** — elastic scattering (direction change, contributes to penumbra), inelastic scattering (nuclear excitation, γ emission), and fragmentation. For protons the non-elastic probability is ~1%/cm in water [Level B], producing secondary protons and light fragments that carry dose downstream and broaden the lateral penumbra — why MC algorithms (§6.4.4) outperform pencil-beam for proton heterogeneities [Level B]. For carbon the fragmentation probability is much higher (~10–20%/cm) — the tail of §7.6.5. Nuclear interactions also produce secondary neutrons, mainly (p,n) and spallation in the nozzle, range shifter, and patient; yields of order 10⁻⁴–10⁻³ neutrons per incident proton give an isocenter neutron equivalent dose of ~1–10 mSv per fraction for passive scattering, several-fold lower for pencil-beam scanning — small versus photon dose but relevant to shielding and secondary-malignancy risk [Level B].

## 7.7 Radiobiology physical phenomena

### 7.7.1 Fractionation effect

The **fractionation effect** — many small doses kill fewer cells than one large dose of the same total — is the founding observation of clinical radiobiology (Coutard/Regaud, Institut du Radium, 1920s–30s [D40-B5, Level A history]). The LQ model (§5.8, §6.6) gives the mechanism: log cell kill = αD + βD², so splitting dose D into n fractions of d = D/n reduces the quadratic term from βD² to βD²/n — the sparing is the β-term, attributed to sublethal-damage repair between fractions [D40-B27, Level A]. The clinical quantity is the **α/β ratio** — ~10 Gy for tumor, ~3 Gy for late-responding normal tissue (population averages, Level B) — determining whether hypofractionation (SBRT, §7.8.3) is tumor-sparing or normal-tissue-toxic. Sparing saturates below ~1 Gy/fraction; fractionation also interacts with repopulation (§7.7.6) for protracted courses [D40-B79, B80, Level B].

### 7.7.2 Dose-rate effect

The **dose-rate effect** is the dependence of biological effect on delivery rate, arising because sublethal-damage repair proceeds *during* irradiation. At conventional linac rates (~0.5–10 Gy/min) the Lea-Catcheside protraction factor G < 1 reduces the effective β-term by a few percent [D40-B26, Level B]. At very low rates (<~0.1 Gy/min, permanent LDR implants at 0.4–2 Gy/h) repair nearly keeps pace and survival becomes purely exponential — the β-term is effectively eliminated [Level B]. At very high rates — **FLASH** (>40 Gy/s in <0.5 s pulses vs conventional ~0.1 Gy/s) — the effect *reverses*: normal tissue is spared while tumor is not, the **FLASH effect** first shown by Favaudon et al. 2014 [D40-B116, Level A observation] and linked to reduced ROS (Montay-Gruel et al. [D40-B118]). The mechanism remains **Level D** — hypotheses include oxygen depletion in normal tissue, transient radical recombination, and immune effects; the LQ dose-rate correction is undefined [D40-B117, B119, Level D]. First-in-human FLASH was electron beam (2018, CHUV [D40-B120]) and proton (FAST-01, 2023 [D40-B121]); clinical-scale photon FLASH is not yet established [Level A trials; Level D mechanism].

### 7.7.3 Oxygen effect and OER

The **oxygen effect** — hypoxic cells are ~2.5–3× more radioresistant than oxic cells for low-LET radiation — is the largest single modifier of fractionated response [D40-B79, Level B]. Damage is fixed by reaction with molecular oxygen; without O₂ it is chemically repairable. The **oxygen enhancement ratio (OER)** = D_hypoxic/D_oxic; for photons OER ≈ 2.5–3.0 at conventional dose rates and *decreases* at very high dose rates — at FLASH rates oxygen is depleted faster than it can diffuse in, one proposed contributor to differential sparing of well-oxygenated normal tissue [D40-B118, Level B/C]. For high-LET radiation OER ≈ 1–1.5 because direct ionization dominates over oxygen-dependent free-radical chemistry — a key rationale for carbon therapy in hypoxic tumors [D40-B78, Level B]. Fractionation also helps hypoxic tumors through reoxygenation between fractions [Level B].

### 7.7.4 LET/RBE dependence

**LET** — energy deposited per unit track length — correlates with biological effectiveness. Low-LET radiation (photons, electrons, entrance-region protons; LET ~0.2–2 keV/µm) produces sparse ionization dominated by indirect, oxygen-dependent, repairable damage. High-LET radiation (α, carbon at Bragg peak; LET ~50–200 keV/µm) produces dense ionization dominated by direct, less oxygen-dependent, less repairable damage [Level A mechanism; Level B values]. **RBE** = D_reference/D_test for equal effect (§5.8, modeled in §6.7) rises with LET up to ~100 keV/µm then *falls* at very high LET through the "overkill" effect [D40-B92, B93, Level A mechanism; Level B values]. This is why carbon (LET ~10–80 keV/µm at peak) is biologically more potent than protons (LET ~1–20 keV/µm) at similar physical dose, and why LEM/MKM attempt first-principles RBE rather than a single LET value — the ~20–30% model discrepancy at the Bragg peak is the carried-forward open problem [Level C].

### 7.7.5 Repair kinetics (Elkind-Sutton)

Sublethal-damage repair follows kinetics measured by Elkind & Sutton in 1959 [D40-B24, Level A experiment]. Two-dose split-dose survival shows biphasic recovery: a fast component (~0.3–0.5 h) and a slow component (~1.5–4 h), the slow dominating in most mammalian cells [Level B values]. This is why ~6 h interfraction intervals achieve near-complete repair while accelerated regimens (<4–6 h) show incomplete repair — modeled by the Thames incomplete-repair formalism [D40-B26] where residual unrepaired damage adds to the next fraction. Repair kinetics also govern the dose-rate effect: at rates where irradiation time is comparable to repair half-times, repair occurs *during* exposure and reduces the effective β-term. For FLASH the pulse is too short for repair — sparing must come from another mechanism, which is precisely why FLASH remains Level D [D40-B116–B121].

### 7.7.6 Repopulation during fractionated courses

For protracted courses (4–8 weeks), **repopulation** — accelerated tumor division — counteracts cell kill. Tumor repopulation has a **kick-off time** (~28–30 days for head-and-neck squamous cell carcinoma) after which daily dose requirement rises (~0.6 Gy/day for H&N — each day of prolongation needs ~0.6 Gy extra to hold effect) [Level C; tumor-type dependent]. Normal-tissue repopulation also accelerates late in treatment for some tissues (skin, mucosa), partially offsetting increased tumor kill. **Overall treatment time** is therefore a prescription parameter, not just total dose and fraction size — the reason accelerated fractionation (e.g., 6 fractions/week for H&N) can improve control despite higher acute toxicity. The interplay between repopulation (favoring shorter overall time) and repair (favoring longer interfraction intervals) defines the fractionation-design space [D40-B80, Level B].

**Worked Example 7.3 — SBRT BED/EQD2.** *Given:* SBRT 5 × 10 Gy to a lung tumor, tumor α/β = 10 Gy, late tissue α/β = 3 Gy; compare with conventional 30 × 2 Gy. *Solution:* SBRT: BED_tumor = 50(1 + 10/10) = 100 Gy₁₀; BED_late = 50(1 + 10/3) = 216.7 Gy₃; EQD2_tumor = 100/1.2 = 83.3 Gy₂; EQD2_late = 216.7/1.667 = 130 Gy₂. Conventional: BED_tumor = 60(1 + 2/10) = 72 Gy₁₀ → EQD2 60 Gy₂; BED_late = 60(1 + 2/3) = 100 Gy₃ → EQD2 60 Gy₂. *Unit check:* Gy × dimensionless → Gy; BED in Gy_α/β; EQD2 in Gy₂ ✓. *Interpretation:* SBRT gives 83.3 vs 60 Gy₂-equivalent to tumor (+39%) but 130 vs 60 to late tissue (+117%) — which is why SBRT demands exquisite conformality (§7.8.3) and why α/β assumption dominates the safety case (if late α/β = 4, BED_late = 50(1+10/4) = 175 → EQD2 = 116.7 Gy₂, still high). The LQ model's validity at 10 Gy/fraction is itself Level B — it may overestimate effect at high dose per fraction through repair saturation [Level C].

## 7.8 IGRT/SBRT/SRS phenomena

### 7.8.1 Image-guidance lag and latency

Image-guided radiotherapy closes the imaging-to-delivery loop, but the loop has **latency** — time between acquiring an image and delivering dose to the observed anatomy. CBCT acquisition takes ~30–60 s with seconds of reconstruction, so the image is a respiratory time-average — 4D-CT/CBCT captures the cycle but adds complexity [Level B]. kV/MV planar imaging or fiducial tracking has latency ~100–500 ms — short enough for respiratory gating, too long for real-time tracking at respiratory speeds (~1–2 cm/s at the diaphragm) [Level B]. The **image-guidance lag** — the difference between where the tumor was when imaged and where it is at beam arrival — is the fundamental uncertainty motion management (§7.8.2) must bound [D40-B51, Level B]. For SRS/SBRT the margin is small: a 1 mm localization error in a 20 Gy single fraction shifts the 80% isodose by 1 mm, risking target miss or OAR overdose [Level B].

### 7.8.2 Motion management (gating, tracking, breath-hold)

Tumor motion — primarily respiratory (lung, liver, pancreas, upper abdomen), plus cardiac, peristaltic, and setup — has amplitude ~3–20 mm and period ~3–5 s [Level B]. Three strategies: **gating** delivers the beam only in a chosen respiratory phase (e.g., end-expiration) using an external surrogate (bellows, spirometer) or internal fiducial; duty cycle ~30–50%, increasing treatment time [Level B]. **Tracking** adjusts beam position or MLC aperture in real time — limited by §7.8.1 latency and MLC speed (~2–3 cm/s) [Level B]. **Breath-hold** — voluntary (DIBH) or active breathing control — immobilizes the tumor ~15–30 s per hold; used for breast (DIBH spares heart) and some lung/SBRT cases; requires compliance and limits beam-on time [Level B]. For lung SBRT, combining motion management with steep gradients (§7.8.3) is the difference between cure and geographic miss [D40-B51, Level B].

### 7.8.3 SBRT dose gradients and conformity

**Stereotactic body radiotherapy (SBRT)** delivers 1–5 fractions of 6–20 Gy to extracranial targets, exploiting tumor-vs-late-tissue α/β differences (§7.7.1) and small-field steep falloff. The **conformality index** (prescription-isodose volume/PTV volume) is ~1.1–1.3 for SBRT vs ~1.5–3 for conventional IMRT [Level B]. The **dose gradient** at the PTV edge is ~10–20%/mm for SBRT vs ~5–10%/mm conventional — from small collimator settings (5–10 cm), FFF beams, and MLC shaping [Level B]. A 2 mm setup error shifts the 80% isodose by 2 mm — why SBRT requires image guidance, motion management, and tight PTV margins (2–5 mm) [D40-B51, Level B]. Small-field penumbra is broader than large-field penumbra from lost lateral electronic equilibrium (§7.5.5): the 80–20% penumbra for a 2 cm field can be ~8–10 mm vs ~5 mm for 10 cm — limiting how small a target can be treated safely [Level B; TRS-483 [D40-B52] addresses small-field dosimetry].

### 7.8.4 Radiosurgery dose falloff (Gamma Knife, CyberKnife)

**Stereotactic radiosurgery (SRS)** delivers a single high dose (12–24 Gy) to intracranial targets with sub-millimeter precision. The **Gamma Knife** uses 201 Co-60 sources in a hemispherical array, each collimated to a 4–8 mm beam; multiple "shots" (isocenters) conform dose to irregular targets. Falloff is governed by inverse-square and source geometry — the 50% isodose typically coincides with the target margin, falling to ~10–20% within 2–3 mm beyond [D40-B11, B12, Level A principle; Level B values]. **CyberKnife** uses a compact 6 MV linac on a robotic arm delivering ~100–200 non-coplanar beams through fixed circular collimators (5–60 mm), producing similar falloff from a single-source geometry [Level B]. Both achieve falloff through **geometric convergence** — many beams intersecting at a point; the physical limit is each beam's penumbra convolved with target size [Level B]. SRS treats brain metastases, AVMs, and functional targets (trigeminal neuralgia) where conventional fractionation would need 25–30 fractions and spare less normal tissue [D40-B11, Level B].

**Figure 7.2 (described)** — *Radiosurgery dose falloff geometry.* Three panels: (a) Gamma Knife hemispherical array of 201 Co-60 sources converging through collimator helmets; nested isodose spheres around a target with 50% at the margin and 80% inside. (b) CyberKnife robotic arm delivering non-coplanar beams from ~100 positions converging on target. (c) Dose profile along the beam axis through isocenter — steep sigmoid from ~100% central through 50% at margin to ~10% at 3 mm beyond, annotated with inverse-square and penumbra contributions; side panel notes physical limits: individual-beam penumbra (~2–3 mm for 6 MV), Co-60 source-size penumbra (~1–2 mm), and the convolution setting composite falloff.

## 7.9 IMRT/VMAT/TomoTherapy phenomena

### 7.9.1 Beam modulation and leaf sequencing

**Intensity-modulated radiation therapy (IMRT)** uses MLC leaves (§7.2.5) to make the time-integrated **fluence** vary across the field — high dose to PTV, low to OARs simultaneously. The **leaf sequencing** problem computes MLC trajectories and beam-on-time modulation approximating a desired fluence map — a constrained optimization under finite leaf speed (~2–3 cm/s), finite resolution (5–10 mm), tongue-and-groove, and minimum-gap constraints; typical fields use 100–400 control points [D40-B46, B51, Level B]. The **modulation factor** (max/min MLC-open time) is ~2–4 for IMRT vs ~1 for 3D-CRT; higher modulation means more MUs, longer treatment, and more low-dose spill [Level B]. Physical consequences: MLC transmission ~1.5–2.5% and tongue-and-groove leakage ~0.5–1% per leaf, integrating over hundreds of segments to ~2–5% added integral dose [Level B]. IMRT's advantage is concave dose distributions (prostate sparing rectum, H&N sparing parotid) geometrically impossible with open fields [Level A capability; Level B magnitude].

### 7.9.2 Arc delivery (VMAT) physics

**Volumetric modulated arc therapy (VMAT/RapidArc)** delivers IMRT-quality dose in one or few continuous gantry rotations, modulating MLC aperture, dose rate, and gantry speed simultaneously. Advantage: dose distributed over 360° rather than 5–9 fixed fields, reducing integral dose to normal tissue ~10–30% and treatment time to ~1–3 min vs ~10–20 min step-and-shoot [Level B]. Challenges: (i) gantry rotation during beam-on smears the MLC aperture across angles — effective fluence is the MLC pattern convolved with the angular sweep, which the TPS must model exactly; (ii) dose-rate modulation must synchronize with gantry position (100–600 MU/min) while leaves move; (iii) leaf speed limits aperture change rate — ~2–3 cm/s and 10 mm leaf width means ~2–3 cm traversal per 10–20° arc segment [Level B]. Timing errors of ±50 ms produce dose errors ~1–3%, so VMAT QA is correspondingly harder [Level B; TG-148/TG-219 [D40-B45, B48]].

### 7.9.3 Helical delivery (TomoTherapy) physics

**TomoTherapy** (Accuray Radixact) combines a 6 MV fan-beam linac with CT-scanner geometry: the gantry rotates continuously while the couch translates at constant speed, producing a **helical** dose distribution. The MLC is a binary (on/off) 64-leaf fan-beam collimator; intensity modulation is encoded in the *time* each leaf is open per rotation — modulation in the temporal domain [Level B]. Parameters: gantry period ~15–20 s, couch speed ~0.5–3 cm/s (pitch = couch travel per rotation, typically 0.3–0.5), fan-beam width ~5–40 mm at isocenter, leaf width ~6.25 mm [Level B]. Advantage: dose conformity for long targets (spine, pelvis, craniospinal) and excellent OAR avoidance along target length; disadvantage: binary MLC + helical delivery produce a characteristic **dose ripple** — periodic dose oscillations along the target axis with period equal to pitch — requiring optimization compensation [Level B]. Integral dose exceeds VMAT for compact targets (the beam always traverses full patient width) but is superior for long targets [Level B].

### 7.9.4 QA complexity of modulated beams

Modulated beams are harder to verify than open fields because dose depends on the *temporal sequence* of machine parameters, not just the static beam. QA has three layers [D40-B45, B46, B48, Level A framework]: (i) **machine QA** — daily/weekly/monthly MLC calibration, dose-rate stability, gantry-angle accuracy, imaging-guidance accuracy (TG-142 [D40-B42]); (ii) **plan QA** — patient-specific verification with ionization-chamber arrays, film, or EPID portal dosimetry using **gamma analysis** (3%/3 mm or tighter); typical passing rates 95–98% of pixels within gamma ≤1, discrepancies >5% trigger investigation [Level B]; (iii) **independent calculation** — a second dose calculation (often MC or different algorithm) verifying the TPS without repeating its assumptions [D40-B48, Level B]. The fundamental limit is **measurement uncertainty** ~2–3% for IMRT QA, within which small systematic errors (MLC transmission modeling, tongue-and-groove, small-field output) can hide; TG-219 recommends independent calculation as complement to measurement [Level B]. Modulated-beam complexity also means small machine faults (one miscalibrated leaf, 1° gantry error) produce clinically significant dose errors invisible in open-field QA — hence tighter tolerances for IMRT/VMAT/TomoTherapy machines [D40-B46, B42, Level B].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          7A (physical phenomena & mechanisms — COMPLETE)
CURRENT CHAPTER:       Ch. 7A (Part 7A complete; 7B pending)
COMPLETED SECTIONS:    Parts 1–6 complete (Inst-01 through Inst-06);
                       Part 7A §§7.1–7.9 all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7B (§§7.10–7.15 imaging phenomena) + Parts 8–14
ACTUAL WORD COUNT:     8,015 (this installment, wc -w; cumulative ~56,956)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B2, B5, B6–B8, B11–B12,
                       B24–B27, B38, B41–B48, B51–B52, B59, B64, B67–B70,
                       B78–B80, B92–B93, B95–B97, B111–B112, B116–B121]
EQUATIONS DOCUMENTED:  Richardson–Dushman J = A_R T² exp(−φ/kT);
                       Kramers dI/dE ∝ Z(E_max − E)/E;
                       p = 0.2998·Bρ; TG-43 Ḋ = S_K·Λ·[G_L/G_L(r₀,θ₀)]
                       ·g_L·F; PDD(d) = 100·D(d)/D(d_max); TMR;
                       SSD correction (Mayneord); R ∝ E^1.75;
                       R_p/R_CSDA ≈ 0.5–0.7; LET keV/µm; RBE = D_ref/D_test;
                       OER ≈ 2.5–3 (photon), ~1–1.5 (high-LET);
                       BED/EQD2 (SBRT); Elkind-Sutton repair; Thames
                       incomplete-repair; Lea-Catcheside G;
                       modulation factor; gamma 3%/3mm
FIGURES DESCRIBED:     Figure 7.1 — spectrum shaping & depth consequences
                       (Kramers spectra, characteristic lines, filtration,
                       beam hardening); Figure 7.2 — radiosurgery falloff
                       geometry (Gamma Knife array, CyberKnife beams,
                       dose profile with inverse-square + penumbra)
IMPORTANT CONCEPTS ESTABLISHED: thermionic emission → Bremsstrahlung →
                       characteristic lines → filtration; heel effect,
                       focal spot; linac RF acceleration, TW/SW, bending
                       magnets, FF/FFF, MLC, electron applicators;
                       betatron/microtron/cyclotron/synchrotron roles;
                       brachytherapy source lineage, encapsulation,
                       anisotropy, S_K, TG-43, HDR/LDR/PDR; PDD/TMR/SSD
                       formalism; off-axis horns; wedge/compensator;
                       heterogeneity corrections; Bragg curve,
                       range-energy, RBE-along-track, distal falloff,
                       fragmentation tail, nuclear interactions;
                       fractionation/dose-rate/oxygen/LET/repair/
                       repopulation; FLASH (Level A obs, Level D mech);
                       IGRT latency, motion management, SBRT gradients,
                       radiosurgery falloff; IMRT leaf sequencing,
                       VMAT arc, TomoTherapy helical, modulated-beam QA
WORKED EXAMPLES:       Example 7.1 — HDR Ir-192 dose rate from S_K
                       (S_K = 40,000 U, Λ = 1.11 → 444 Gy/h at 1 cm;
                       unit checks; inverse-square implications);
                       Example 7.2 — SSD correction for PDD (6 MV,
                       PDD(10) = 67%, SSD 100→120 → factor 0.975;
                       unit checks; Mayneord formula);
                       Example 7.3 — SBRT BED/EQD2 (5×10 Gy vs 30×2 Gy;
                       tumor 83.3 vs 60 Gy₂, late tissue 130 vs 60 Gy₂;
                       α/β sensitivity; LQ validity caveat Level C)
CROSS-REFERENCES CREATED: Part 2 §2.2 (orthovoltage→megavoltage),
                       §2.9 (FLASH history), §2.10 (theranostics);
                       Part 5 §5.4 (stopping, CSDA, LET), §5.8 (LQ/BED/
                       EQD2/RBE/OER), §5.9 (protection); Part 6 §6.2
                       (Molière/CSDA), §6.3 (extended Bragg–Gray,
                       analytical Bragg curves), §6.4 (dose algorithms),
                       §6.6–6.7 (LQ, LEM/MKM); Part 7B §7.10–7.15;
                       Part 8 (commissioning), Part 9 (protection/
                       shielding), Part 10 (nuclear medicine detail),
                       Part 11 (open problems: FLASH, proton range/RBE)
UNRESOLVED RESEARCH QUESTIONS: FLASH mechanism (Level D — oxygen
                       depletion vs ROS vs immune; LQ dose-rate
                       correction undefined); proton range uncertainty
                       ~2–3% (CT-to-range conversion dominant); LEM/MKM
                       RBE discrepancy ~20–30% at Bragg peak; LQ
                       validity at SBRT dose per fraction; α/β
                       tissue-specific values (Level B); heterogeneity
                       correction accuracy in lung for small fields;
                       IMRT QA measurement uncertainty ~2–3% floor;
                       proton neutron production yield (Level B);
                       TomoTherapy dose ripple compensation (Level B)
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-08.md — Part 7B
                       (imaging phenomena: §§7.10–7.15 per
                       TOC_AND_ALLOCATION.md): X-ray imaging
                       (radiography, fluoroscopy, angiography,
                       mammography, film/screen vs digital); CT
                       (fan/beam geometry, FBP, iterative,
                       dual-energy, photon-counting); MRI (precession,
                       T1/T2/T2*, pulse sequences, k-space, parallel
                       imaging, DWI/ASL/BOLD, high-field); ultrasound
                       (piezoelectric, beamforming, TGC, Doppler,
                       elastography, microbubbles); nuclear medicine
                       (PET coincidence, attenuation/scatter, TOF,
                       SPECT, radiopharmaceutical kinetics); emerging
                       modalities (OCT, photoacoustic, optical,
                       MR-guided RT, FLASH). Target ~6,000 words.
KNOWN ERRORS REQUIRING REVIEW: proton neutron yield flagged Level B —
                       verify exact figure; SBRT dose gradient ~10–20%/
                       mm flagged Level B — machine/field-dependent;
                       TomoTherapy pitch/ripple parameters flagged
                       Level B — model-specific; MLC transmission/
                       tongue-and-groove values flagged Level B —
                       vendor-dependent; HDR Ir-192 Λ = 1.11 flagged
                       Level B — verify against TG-43 updates; PDD(10)
                       = 67% for 6 MV flagged Level B — machine-
                       specific; SSD correction flagged Level B —
                       approximate for large corrections; LQ validity
                       at 10 Gy/fraction flagged Level C; FLASH
                       citations B116–B121 verified against
                       bibliography gap-closure entries; brachytherapy
                       half-lives flagged Level A (NNDC/ICRP) but
                       verify decay schemes in Part 10
```