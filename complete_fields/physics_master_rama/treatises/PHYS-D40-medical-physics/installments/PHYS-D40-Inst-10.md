---
title: "PHYSICS DOMAIN 40 — MEDICAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-Inst-10.md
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
completion_status: "IN PROGRESS — Installment 10"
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
ACTUAL WORD COUNT:      (verified by wc -w after writing; see continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 10
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes university physics
PREREQUISITE KNOWLEDGE: Classical electromagnetism, quantum mechanics (introductory), nuclear decay,
                        calculus and differential equations, basic statistics and probability,
                        Parts 3–8 of this treatise (dosimetric quantities, cavity theory, MC
                        methods, dosimetry protocols, QA)
PRIMARY SUBJECTS:       Clinical applications of radiation physics: external-beam and
                        brachytherapy delivery, particle therapy, image-guided/adaptive therapy,
                        diagnostic imaging, interventional radiology, nuclear medicine therapy,
                        radiation protection applications, emerging modalities, outcome metrics
RELATED DOMAINS:        PHYS-D04 (measurement/statistics), D11, D12, D14, D20, D23, D38,
                        D41, D42, D44, D45
MATHEMATICAL REQUIREMENTS: TG-43 formalism; LQ/BED/EQD2 dose-fractionation arithmetic;
                        TCP/NTCP logistic models; MIRD absorbed-dose formalism; shielding
                        attenuation arithmetic; range-energy relations for charged particles
EXPERIMENTAL REQUIREMENTS: None assumed; clinical systems and protocols developed in Parts 7–8
PRIMARY SOURCES:        ICRU Reports 49, 62; AAPM task-group reports 43, 142, 148, 155,
                        184, 219; NCRP Reports 147, 151; ICRP 103, 116, 140;
                        MIRD Pamphlets 11, 14; TG-43 update reports
SECONDARY SOURCES:      Khan; Podgorsak (IAEA handbook); Bushberg; Cherry/Sorenson/Phelps;
                        Webb; Van Dyk; Bentel; Zagzebski; Kremkau; GLATSTEIN et al.;
                        Paganetti (Proton Therapy Physics)
KNOWN LIMITATIONS:      Installments 11–14 pending; Parts 10–14 incomplete;
                        Part 9 complete within this installment
NEXT INSTALLMENT:       PHYS-D40-Inst-11.md (Part 10 — advanced & specialized topics)
```

**Installment:** 10 · **Parts covered:** Part 9 (complete — §§9.1–9.10) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM §S2; sources cited as [D40-Bnn] against `plan/BIBLIOGRAPHY.md`. Continuity with Installments 1–9: Parts 1–8 are complete — production physics, transport, interaction, signal formation, dosimetric quantities, cavity theory, Monte Carlo, calibration protocols, and QA are established. Part 9 is the *clinical synthesis*: it asks not *how radiation interacts* but *how a known, calibrated beam becomes a prescribed dose distribution in a patient* — which modality, which geometry, which fractionation, which verification loop. The organizing principle: **the physics of Part 7 tells you what a beam can do; Part 8 tells you what a chamber reads; Part 9 is where the two meet the patient — every clinical modality is a different answer to the same question: how to maximize tumor dose while sparing tissue that cannot be avoided.** Carried flags from Inst-09 remain operative: TG-43 parameters (Λ, g, F) are Level B and source-specific; proton range uncertainty ~2–3% is Level B pending in-vivo verification [D40-B97]; FLASH biology remains Level D for mechanism; TCP/NTCP parameters are Level B pending QUANTEC-era meta-analysis [D40-B101–B104]; standards without bibliography keys (TG-23/66/116/204, NRC 10 CFR 35, trial reports) are flagged for Part-14 keying.

---

# PART 9 — APPLICATIONS & TECHNOLOGY

Part 9 tours the clinical delivery landscape in order of increasing geometric and radiobiological sophistication: external-beam photon therapy from 3D-CRT through arc therapy and radiosurgery (§9.1), brachytherapy — dose deposited *inside* the target (§9.2), charged-particle therapy exploiting the Bragg peak (§9.3), the image-guided and adaptive layer that makes all of the above safe (§9.4), the parallel universe of diagnostic and interventional imaging physics (§§9.5–9.6), nuclear-medicine therapy where the *radiopharmaceutical* is the beam (§9.7), the protection layer that bounds every modality (§9.8), emerging technologies that may reshape the field (§9.9), and the outcome models — TCP, NTCP, quality of life — that justify the enterprise (§9.10).

## 9.1 External-beam radiotherapy

### 9.1.1 Conventional 3D-CRT

Three-dimensional conformal radiotherapy (3D-CRT) is the baseline architecture of modern photon therapy: a small number of fixed gantry angles (typically 4–9 fields), each shaped by multileaf collimators to the beam's-eye-view projection of the target plus margin [D40-B67, B77; Level A]. The physics was established in Parts 4–7: percent depth dose, tissue-phantom ratio, off-axis ratio, and wedge/compensator corrections define each field; the planning system superposes dose distributions in the patient CT grid; the composite must cover the planning target volume to prescription while respecting organs-at-risk constraints [D40-B75; Level A]. The margin problem is fundamental: the clinical target volume is expanded by an internal margin (motion, setup) to form the PTV, then further expanded for penumbra and setup error — the ITV/PRV bookkeeping that drives beam design [Level A]. 3D-CRT's geometric limitation — each field is a single aperture — means conformality is bought with beam count; integral dose to normal tissue rises with entry portals, the trade-off IMRT was invented to attack [D40-B67; Level A]. Historically, 3D-CRT became standard in the late 1980s–1990s as CT-based planning replaced simulator films, building on the Cormack–Hounsfield imaging revolution of Part 2 §2.5 [Level A history].

### 9.1.2 IMRT

Intensity-modulated radiotherapy replaces the uniform aperture with a spatially varying fluence map: each field is decomposed into beamlets (~1 cm nominal at isocenter) with independently optimized weights, and the MLC sequences through the aperture to deliver the modulation [D40-B46, B77; Level A]. The optimization is the inverse problem of Part 4 §4.8–4.9: a cost function — weighted target-coverage terms plus normal-tissue penalties — is minimized over beamlet weights, subject to MLC mechanical constraints (leaf speed, minimum segment width, tongue-and-groove, transmission) [D40-B41, B46; Level A]. The consequences are threefold: (i) conformality improves dramatically — concave isodose distributions hugging complex targets become possible; (ii) monitor units rise 2–4× over 3D-CRT from segmentation overhead and leaf leakage, increasing integral dose [Level B]; (iii) delivery becomes sensitive to every systematic error — a 2 mm leaf-position error produces a dose error far larger than in a uniform field, which is why patient-specific QA (TG-119/TG-218, Part 8 §8.9.3) exists [D40-B45, B48; Level A]. Plans are calculated with convolution/superposition or Monte Carlo and are only as good as the beam model that generated them (TG-53 commissioning, Part 8 §8.9.2) [D40-B41, B46, B51; Level A].

### 9.1.3 VMAT

Volumetric modulated arc therapy delivers modulation *while the gantry rotates* — typically one or two 360° arcs replace 5–9 static IMRT fields [D40-B46, B77; Level A]. The physics advantage is geometric: dose is deposited from all angles continuously, so integral dose to any single normal-tissue path is lower, treatment time is shorter (2–4 min vs 15–30 min for step-and-shoot IMRT), and intrafraction motion effects are reduced because modulation is delivered faster than typical respiratory excursion [Level B]. The cost is optimization complexity: the control variables are dynamic — gantry angle, MLC leaf positions as continuous functions of angle, dose rate, collimator angle — producing a four-dimensional fluence map subject to MLC speed limits and dose-rate constraints. Direct machine parameter optimization and progressive sampling solve this as a constrained optimal-control problem rather than the static linear program of IMRT [Level B; per B41, B46]. QA consequences follow Part 8 §8.9.3: arc delivery introduces new failure modes (gantry-angle encoding errors, dose-rate servo errors, MLC lag) with machine-specific action levels [D40-B48; Level A].

### 9.1.4 TomoTherapy

TomoTherapy is IMRT delivered by a dedicated fan-beam system: a 6 MV linac on a ring gantry rotates while the patient translates through the bore, producing a helical dose distribution — a binary MLC (64 leaves, open/closed only) modulates the fan beam as it sweeps [D40-B46, B77; Level A]. The helical geometry is the physical point: the beam is always perpendicular to the patient axis and sweeps continuously, so superior–inferior conformity comes from couch-speed modulation rather than field arrangement, and integral dose is distributed over the entire arc — advantageous for long targets (craniospinal irradiation, large pelvic fields) where conventional arcs would require junctioning [Level B]. The binary-leaf constraint forces a different optimization: leaf patterns approximate desired fluence with open/close decisions per projection, trading modulation resolution for delivery speed [Level B]. TomoTherapy's imaging chain is integral — megavoltage CT on the treatment unit provides daily image guidance with lower soft-tissue contrast than kV CBCT but without added imaging dose [Level B; AAPM Report 184 framework, D40-B49].

### 9.1.5 SBRT and SRS

Stereotactic body radiotherapy (SBRT) and stereotactic radiosurgery (SRS) deliver ablative doses — 20–60 Gy in 1–5 fractions for SBRT, single-fraction or few-fraction for intracranial SRS — in millimeter-precision geometries [D40-B11, B12, B46; Level A]. The physics is a forcing function on everything above: the target must be immobilized to sub-millimeter accuracy; the dose gradient at the field edge must be extremely steep — typical SBRT prescriptions specify 60–90% isodose conformality with falloff of ~10–20% per mm at the PTV edge [Level B]; and fractionation exploits the differential α/β response of tumor vs late-responding normal tissue (Part 5 §5.6, LQ): ablative fractions maximize the therapeutic ratio only if NTCP stays controlled — which is why SBRT normal-tissue constraints (QUANTEC-derived, B101) are strict functions of volume and fraction size [D40-B101, B102; Level A framework, Level B parameters]. The historical anchor is Leksell's Gamma Knife (1968; B11, B12) — 201 Co-60 sources converging on a focal point, the purest geometric expression of radiosurgery; modern frameless SRS achieves equivalent precision with imaging guidance rather than a rigid frame [Level A history].

### 9.1.6 Whole-brain radiotherapy

Whole-brain radiotherapy (WBRT) treats diffuse intracranial disease — metastases, leukemia prophylaxis, some primary brain tumors — with opposed lateral fields or VMAT arcs delivering 20–37.5 Gy in 5–15 fractions [D40-B67, B77; Level A]. The physics is deliberately non-conformal: the target is the entire brain parenchyma, so conformality is traded for coverage certainty; the dose-limiting structures are the lenses (cataract risk), optic apparatus, brainstem, and the hippocampus (neurocognitive decline — the rationale for hippocampal avoidance). The modern refinements are physics-driven: hippocampal-avoidance VMAT shapes dose around the limbic system; the NRG CC001 randomized trial showed hippocampal avoidance plus memantine reduced cognitive failure — the first major trial where the *geometric* precision of the plan itself was the intervention [Level B — trial literature, no bibliography key; flagged for Part-14 keying]. WBRT is the counterexample that proves the conformality principle: when the disease is diffuse, the best plan is the most uniform one.

### 9.1.7 Palliative treatments

Palliative radiotherapy is the largest-volume application of this section's physics: bone metastases, spinal cord compression, hemoptysis, obstruction — treated with hypofractionated courses (8 Gy × 1, 20 Gy × 5, 30 Gy × 10) chosen to maximize symptomatic relief per unit of patient burden [D40-B67; Level A]. The physics is conventional 3D-CRT or simple field arrangements — the sophistication is in the *selection*: matching beam energy and field size to target depth, using electron or orthovoltage beams for superficial lesions, and recognizing that many palliative patients cannot tolerate long courses [Level B]. The dosimetric sophistication of Part 8 still applies — calibration, QA, in-vivo verification where indicated — but the optimization target is different: not dose conformality but *robust simplicity*, because the patient may be too ill for complex setups and anatomy may change between simulation and treatment [Level B]. Palliative physics is where the planning chain meets clinical triage: the same TG-51-calibrated beam, the same PDD tables, but the "optimal" plan is often a single AP field.

## 9.2 Brachytherapy

### 9.2.1 Intracavitary therapy — gynecological applications

Intracavitary brachytherapy places sealed sources inside body cavities adjacent to the target — the paradigmatic application is gynecological cancer, where applicators (tandem-and-ovoid, Fletcher–Suit, ring-and-cylinder designs) position Ir-192 or Co-60 sources millimeters from the cervix and parametria [D40-B44, B75, B77; Level A]. The dosimetric formalism is TG-43 (Part 7 §7.4): dose rate at point (r,θ) from a source of strength S_K is Ḋ(r,θ) = S_K·Λ·[G_L(r,θ)/G_L(r₀,θ₀)]·g_L(r)·F(r,θ), where Λ is the dose-rate constant, G_L the geometry function, g_L the radial dose function, and F the 2D anisotropy function [D40-B44; Level A framework]. The tandem-and-ovoid geometry produces a dose distribution conforming to the pear-shaped target of cervical cancer better than any external beam could: sources are *inside* the high-dose region, dose falls steeply with distance from the tandem, and the ovoids pull isodoses laterally to cover parametria while sparing rectum and bladder [Level A]. The transition from LDR (Cs-137, Co-60 sources in place for days) to HDR (Ir-192 driven by remote afterloader for minutes per fraction) transformed the specialty in the 1980s–90s: HDR delivers the same biologically effective dose in 3–6 fractions of ~5–8 Gy each, converting an inpatient procedure into outpatient treatment and enabling image-guided optimization of dwell positions [Level A history].

### 9.2.2 Interstitial therapy

Interstitial brachytherapy implants sources directly into tissue — prostate (permanent I-125 or Pd-103 seeds; temporary Ir-192 HDR catheters), breast (balloon or multi-catheter implants for boost), head-and-neck (Ir-192 HDR catheters) [D40-B44, B75, B77; Level A]. The physics advantage over intracavitary is geometric precision: catheters or seeds are placed within or adjacent to the tumor under image guidance (transrectal ultrasound for prostate, CT/MRI for breast/H&N), so the high-dose cloud wraps the target rather than approximating it from a cavity wall [Level A]. Permanent prostate implants are the purest example of *calculated* brachytherapy: ~100–150 low-energy photon sources (I-125 mean ~27–35 keV; Pd-103 ~21 keV) are deposited by needle through the perineum, and post-implant CT/MRI verifies coverage — the physics challenge is that these low-energy photons produce dose distributions dominated by attenuation and anisotropy, so TG-43 parameters are energy- and model-specific [D40-B44; Level A framework, Level B parameters]. Breast interstitial implants deliver the tumor-bed boost external whole-breast irradiation cannot reach without uniformly irradiating the whole breast [Level B].

### 9.2.3 HDR versus LDR

The HDR/LDR distinction is a radiobiology-physics trade-off as much as logistics [D40-B24, B25, B27, B79; Level A]. LDR delivers dose at ~0.4–2 Gy/h continuously over 24–144 h — low enough that sublethal-damage repair proceeds during irradiation, approximating the *protracted* limit of the LQ model; the biologically effective dose per physical Gy is lower than acute delivery, but normal tissues get the same protraction benefit, and the therapeutic ratio is governed by differential repair capacity of tumor vs late-responding tissue [Level A]. HDR delivers dose at ~1–10 Gy/min in minutes — the *acute* limit, where the quadratic (β) term of LQ dominates, so BED per physical Gy is *higher* for both tumor and late tissue; the clinical compensation is fractionation: HDR's 4–6 fractions exploit the differential α/β (tumor ~10 Gy, late tissue ~3 Gy) so late-tissue BED per fraction rises faster than tumor BED, keeping the therapeutic ratio favorable while shortening treatment [Level A framework; Level B α/β]. HDR sources are high-activity (10–40,000 U for Ir-192) requiring remote afterloading and heavy shielding; LDR sources are lower activity but require inpatient isolation. HDR dominates gynecological and most interstitial applications; LDR persists in permanent prostate implants and select intracavitary protocols [Level A].

### 9.2.4 Remote afterloading systems

Remote afterloading is the safety-critical engineering layer of HDR brachytherapy: the source (Ir-192, ~3.5 mm active length) is stored in a shielded safe; a computer-controlled drive cable advances it through transfer tubes into the applicator, dwells at programmed positions for programmed times, and retracts — all while staff are outside the shielded room [D40-B44, B77; Level A]. The physics requirements are stringent: (i) positional accuracy ~1 mm because dose falls ~1/r² near the source; (ii) temporal accuracy ~1% on dwell times of 1–300 s; (iii) fail-safe — loss of power, air pressure, or signal must trigger immediate source retraction ("source stuck" is the catastrophic failure mode); (iv) shielding — the safe and maze must attenuate Ir-192's ~380 keV average photon emission to background levels outside the room [Level A]. Modern systems add imaging capability and dwell-time optimization around OARs [Level B]. QA (Part 8 §8.9.1) includes daily source-position checks, quarterly S_K well-chamber assays, and annual end-to-end phantom tests [D40-B42, B44; Level A].

**Worked Example 9.1 — HDR brachytherapy dose rate at a dwell position (TG-43 formalism).** *Given:* A remote-afterloading Ir-192 HDR source of air-kerma strength S_K = 4.0 × 10⁴ U (≈10 Ci; typical clinical range 3–5 × 10⁴ U [Level B]) treats cervical cancer. A point at r = 2.0 cm on the transverse plane (θ = 90°) from a dwell position is evaluated; active length L = 0.35 cm. TG-43 parameters (Level B — source-model-specific): Λ = 1.11 cGy·U⁻¹·h⁻¹; g_L(2 cm) ≈ 0.990; F(2 cm, 90°) ≈ 1.000; geometry function for line source G_L(r,θ) = [r² − (L²/4)sin²θ]⁻¹. *Find:* dose rate at the point. *Solution:* Geometry-function ratio G_L(2,90°)/G_L(1,90°) = [1 − L²/4]/[4 − L²/4] = [1 − 0.0306]/[4 − 0.0306] = 0.9694/3.9694 = 0.2443. Dose rate Ḋ = S_K·Λ·G·g·F = (4.0×10⁴ U)(1.11 cGy·U⁻¹·h⁻¹)(0.2443)(0.990)(1.000) = 4.44×10⁴ × 0.2443 = 1.0848×10⁴; ×0.990 = 1.0740×10⁴ cGy/h ≈ **107.4 Gy/h ≈ 1.79 Gy/min**. *Clinical check:* a 300 s dwell delivers 107.4/12 = 8.95 Gy — consistent with typical HDR fractions of 5–8 Gy [Level B]. *Unit check:* S_K [cGy·cm²·h⁻¹] × Λ [cGy·U⁻¹·h⁻¹] with G dimensionless (the tabulated Λ and G convention absorb the cm⁻²) yields cGy/h — verified by dimensional analysis against the TG-43 dataset units (D40-B44). *Level A formalism; Level B parameters (Λ, g, F are source-model-specific — verify against manufacturer TG-43 dataset).*

## 9.3 Particle therapy

### 9.3.1 Proton therapy centers

Proton therapy exploits the Bragg peak (Part 5 §5.4, Part 7 §7.6): protons of 70–250 MeV lose energy continuously and deposit most of their dose in a narrow peak at end of range — the basis for the spread-out Bragg peak (SOBP) that delivers uniform dose across tumor depth by stacking weighted Bragg peaks [D40-B78, B95; Level A mechanism]. The clinical infrastructure is heavy: a cyclotron or synchrotron (70–250 MeV), energy-selection system, beam transport, gantry (~100-ton rotating structure, ~4 m bore), and nozzle with range shifter and patient-specific apertures [D40-B78, B68; Level A]. The first hospital-based center opened at Loma Linda in 1990 (following the Los Alamos/MDAH program of the 1950s–70s); M.D. Anderson, PSI, and European centers followed; by the 2020s there are ~100 centers worldwide [Level A institutional history]. The clinical case rests on integral-dose reduction: for deep targets adjacent to critical structures, the Bragg peak eliminates exit dose — dose-volume histograms for organs distal to target improve by factors of 2–5× [Level B]. The counter-argument is equally physical: secondary neutrons (10⁻⁴–10⁻³ n/proton, Part 7A §7.6.4), range uncertainty ~2–3% (Part 7 §7.6), and cost 2–3× photon therapy — so protons are justified where the dosimetric advantage is demonstrable, not as a universal upgrade [D40-B95, B96, B97; Level B].

### 9.3.2 Carbon-ion therapy

Carbon-ion therapy extends the hadron advantage: ¹²C nuclei at 400–4000 MeV/u have a Bragg peak *narrower* than protons (less multiple scattering, higher Z → more stopping power) and undergo nuclear fragmentation at end of range, producing a low-dose tail plus secondary particles distal to the target [D40-B78, B95, B96; Level A mechanism]. The radiobiological argument is distinct: carbon ions have high LET in the SOBP (~50–200 keV/μm vs ~1–2 keV/μm for protons), so RBE is ~2–4× photon at tumor depth — exploiting the same α/β differential as hypofractionation but with a physical rather than fractionation mechanism [D40-B78, B95, B96; Level B]. Clinical evidence is concentrated: HIMAC (Chiba, 1994) pioneered clinical carbon therapy; Heidelberg HIT (2009) and CNAO Pavia (2012) are the European centers; Japan's program has treated >10,000 patients [Level A institutional history]. Carbon's strongest rationale — radioresistant sarcomas, melanoma, skull-base chordomas — is exactly where photon/proton therapy historically failed, consistent with the high-LET RBE advantage [D40-B95, B96; Level B]. Challenges are harder: range uncertainty ~3.5% (worse than proton due to fragmentation), beam monitoring via prompt-gamma emission (Part 10 §10.6.3), and cost exceeding proton centers [D40-B97; Level B].

### 9.3.3 Gantry design and beam delivery

Particle-therapy gantries are the engineering apex of medical physics: a proton gantry weighs 100–200 tons, rotates 360° about a fixed isocenter, and carries the beam transport inside a 3–4 m bore [D40-B78, B68; Level A]. Two delivery paradigms compete: (i) **scattering** — passive beam spreaders, ridge filters, compensators, and apertures shape the Bragg peak into a conformal distribution at fixed angles, the dominant early approach; (ii) **scanning** — pencil-beam scanning steers a 3–8 mm sigma spot across the tumor layer-by-layer with per-spot intensity modulation — the modern standard enabling intensity-modulated particle therapy (IMPT) [D40-B78, B95; Level A]. Scanning reduces integral dose (no range shifter or compensator scatter) and creates steep gradients, at the cost of real-time beam monitoring (position, intensity, energy) because dose is painted spot-by-spot [Level B]. Fixed horizontal beams in compact facilities avoid gantry cost but sacrifice angular freedom — the trade-off between facility cost and treatment flexibility is the dominant design decision [Level B].

### 9.3.4 Range uncertainty management

The Bragg peak's sharp distal falloff is also its vulnerability: proton/ion range in tissue is uncertain by ~2–3.5% of range because of (i) CT-to-stopping-power conversion uncertainty (~1.5–2%), (ii) setup uncertainty (1–3 mm), (iii) organ motion (respiratory liver motion up to 2 cm), and (iv) nuclear-interaction modeling [D40-B97, B78; Level A mechanism]. A 3% uncertainty on a 20 cm range is 6 mm — larger than the typical penumbra — so the clinical solution is **range margins**: the distal target edge is extended by 3.5% of range + 1–3 mm, partially negating the physical advantage [D40-B97; Level B]. Mitigation is physics-driven: **prompt-gamma imaging** (nuclear interactions emit 4–7 MeV gammas that can verify range in real time — Part 10 §10.6.3); **PET activation imaging** (¹¹C, ¹⁵O produced by nuclear interactions image the beam path post-treatment); **in-vivo dosimetry**; and **robust optimization** — optimizing over an ensemble of range/shift scenarios so coverage holds across the uncertainty distribution (Part 4 §4.8, Part 6 §6.4) [D40-B97, B78, B107; Level B]. The frontier is *online adaptive* range verification [Level C].

### 9.3.5 Patient selection criteria

Particle therapy is not a universal upgrade; selection follows physical criteria: (i) **depth** — target deep enough that photon entrance dose is clinically significant (typically >10 cm); (ii) **critical structure distal to target** — Bragg-peak advantage is maximal when a radiosensitive organ lies immediately distal; (iii) **pediatric patients** — integral-dose reduction matters most for developing tissue; (iv) **reirradiation** — the sharp distal falloff enables retreatment when prior radiation precludes photon escalation; (v) **radioresistant histology** — for carbon, the high-LET RBE advantage selects for sarcoma, melanoma, low-α/β tumors [D40-B95, B96, B101; Level B]. The evidence hierarchy matters: phase III randomized proton-vs-photon trials are limited for most indications; much justification rests on dosimetric-planning studies showing superior DVHs, which QUANTEC normal-tissue data (B101) translate into predicted NTCP reductions — a Level B argument pending randomized outcome data [D40-B101, B104; Level B]. Selection is therefore itself a physics application: the planner computes photon and proton plans side-by-side, compares DVHs against QUANTEC constraints, and the physicist quantifies the integral-dose and NTCP difference — the *decision* is clinical, but the *evidence* is dosimetric [Level A framework].

## 9.4 Image-guided and adaptive therapy

### 9.4.1 CBCT and kV/MV imaging

Image-guided radiotherapy closes the loop between simulation and treatment: the patient is imaged on the treatment machine immediately before or during delivery, and images are registered to the planning CT to correct setup errors — typically reducing residual uncertainty from ~5–10 mm to ~1–3 mm [D40-B49, B75; Level A]. The dominant modality is **cone-beam CT**: a kV source and flat-panel detector rotate around the patient on the linac gantry, acquiring a volumetric reconstruction in ~60–120 s; soft-tissue contrast is limited compared to diagnostic CT (fewer projections, scatter, lower mA), but bone and air cavities are well visualized — sufficient for bony anatomy and fiducials [D40-B49, B66; Level A]. **MV imaging** uses the treatment beam or portal panel: better dose penetration, worse contrast [D40-B49; Level B]. The physics chain connects to Part 8: CBCT dose is quantified (typically ~2–10 mSv effective dose for head/body protocols [Level B]), and AAPM Report 184 specifies image-quality and geometric-accuracy commissioning tests [D40-B49; Level A standard]. Daily CBCT is standard for SBRT/SRS and common for conventionally fractionated treatments; the residual question is *when* imaging is needed — daily for prostate (organ motion), weekly for breast, none for palliative bone — a risk-based decision [Level B].

### 9.4.2 Surface-guided radiotherapy (SGRT)

Surface-guided radiotherapy uses optical cameras (structured-light or stereo-vision) to track the patient's *external surface* in real time at sub-millimeter, sub-degree accuracy — no ionizing radiation, no imaging dose [D40-B46, B75; Level A mechanism]. A 3D surface model from planning CT (or optical scan) is registered to the live surface; deviations in position and rotation are measured continuously, and the beam is gated or the patient repositioned when tolerance is exceeded [Level A]. SGRT is most valuable for breast treatments (surface ≈ target), cranial SRS/SBRT (sub-mm tracking replaces invasive frames), and DIBH for left-breast cardiac sparing — the surface surrogate tracks respiratory phase with ~100 ms latency [Level B]. The limitation is fundamental: surface tracking measures *external* motion, and the surface-to-internal-target correlation (chest wall vs lung tumor) is imperfect — SGRT is a *surrogate*, not a target tracker [Level B]. Modern systems integrate SGRT with CBCT: optical tracking for real-time gating, CBCT for periodic volumetric verification [Level A framework].

### 9.4.3 MR-Linac systems

MR-Linac integrates a diagnostic-quality MRI (typically 0.35 T) with a 6 MV linac in one room: the patient is imaged *during* treatment, and the beam can be gated or adapted on real-time soft-tissue visualization — the first system where the planner sees tumor and OARs while dose is delivered [D40-B81, B82, B83, B49; Level A]. The physics challenges are severe: (i) **magnetic-field effects on the beam** — the 0.35 T field bends secondary electrons (electron-return effect, Part 7A §7.3) and perturbs dose by ~1–3% locally [Level B]; (ii) **RF interference** — linac pulsed RF and MRI gradient coils must be mutually shielded; (iii) **electron transport** — the field alters electron paths, requiring MC dose calculation with magnetic-field physics (Part 6 §6.4, B107); (iv) **imaging during irradiation** — fast motion-robust sequences acquire images between or during beam pulses [Level B]. The clinical payoff is *online adaptive radiotherapy*: for pancreatic, liver, and prostate treatments, anatomy changes between simulation and treatment, and the MR-Linac enables daily re-planning delivered in the same session [D40-B81, B83; Level B]. The physics is a forcing function on the Part 8 chain: calibration must be MR-Linac-specific and QA must verify imaging and dosimetry under field-on conditions [Level B].

### 9.4.4 Adaptive replanning

Adaptive replanning is the logical endpoint of image guidance: instead of delivering the simulation plan to whatever anatomy is present, the plan is re-optimized on the daily anatomy — the dose conforms to the *current* patient, not the *simulated* one [D40-B49, B51, B75; Level A concept]. Two paradigms: (i) **offline adaptive** — daily imaging is acquired, the plan re-optimized offline (minutes to hours), delivered at next fraction or same session; (ii) **online adaptive** — re-optimization *while the patient is on the table*, typically within 10–20 minutes, enabled by fast dose calculation and automated contouring [Level B]. The dosimetric benefit is measurable: for pelvic sites where bladder/rectum filling varies daily, adaptive replanning can reduce OAR dose by 10–30% while maintaining target coverage [Level B]. The physics challenges are computational: **autocontouring** (ML-based segmentation, Part 10 §10.7.2), **dose-calculation speed** (MC accurate but slow; analytical fast but less accurate for heterogeneity), and **accumulated-dose tracking** (deformable registration sums adapted fractions on a reference anatomy) [Level B]. Adaptive replanning is the bridge between the *population* plan and *patient-specific* reality — the ultimate expression of Part 9's principle that the beam must conform to the patient [Level A].

## 9.5 Diagnostic imaging applications

### 9.5.1 CT — diagnostic, screening, and interventional

CT is the workhorse of diagnostic imaging and the foundation of radiotherapy planning: the physics of Part 7B §7.11 (beam hardening, scatter, iterative reconstruction) translates directly to clinical practice — diagnostic CT at 80–140 kVp produces images in seconds at ~1–10 mSv effective dose depending on protocol [D40-B14, B70, B105, B106; Level A]. Applications span the risk spectrum: **diagnostic** CT (trauma, oncology staging, cardiac) at 2–10 mSv; **screening** CT (low-dose lung screening ~1.5 mSv) where benefit-risk is population-level; **interventional** CT (biopsy, ablation) where imaging dose adds to operator scatter [Level B]. Dose-optimization is ALARA in action: tube-current modulation, iterative reconstruction (30–60% dose reduction, Part 7B §7.11.3), dual-energy CT (Part 10 §10.4.1), and photon-counting detectors (Part 10 §10.4.2) [D40-B70, B105, B106; Level B]. The radiation-protection quantification is the Brenner & Hall and Pearce analyses (B105, B106): CT now contributes ~half of all medical radiation exposure in developed countries, and the childhood-CT risk data established the LNT model's clinical relevance at diagnostic doses [Level B]. CT is also the *simulation* modality for radiotherapy — the planning scan (typically 2–5 mSv) is a small but non-negligible addition to the treatment course [Level B].

### 9.5.2 MRI — diagnostic, functional, and diffusion

MRI uses *no ionizing radiation* — the physics of Parts 3, 5.8, 6.9 (Bloch equations, relaxation, k-space, diffusion encoding) translates into clinical applications spanning anatomy, function, and metabolism [D40-B15, B16, B17, B81–B85; Level A]. Applications: anatomical imaging (T1/T2), functional imaging (BOLD-fMRI, B18), diffusion (DWI, DTI — Stejskal–Tanner B28), perfusion (DSC, ASL), and spectroscopy (MRS — Part 10 §10.3.2). The clinical physics challenges are *safety* and *quantification*: **SAR limits** — specific absorption rate limited to ~2 W/kg whole-body to prevent tissue heating; the dielectric-heating physics and the image-quality/SAR trade-off are central to sequence design [D40-B66; Level B]; **gradient acoustic noise** (~100 dB requiring hearing protection); **susceptibility artifacts** at air-tissue interfaces and near metal; **quantitative MRI** — T1/T2 mapping, magnetization transfer, relaxometry require standardized sequences and phantoms [D40-B81, B82; Level B]. The frontier is *MRI-guided therapy* (§9.4.3): the same physics that makes MRI safe (no ionizing radiation) makes it ideal for daily imaging during radiotherapy [Level B].

### 9.5.3 Ultrasound — diagnostic, interventional, and obstetric

Ultrasound uses *mechanical* waves — no ionizing radiation, no magnetic fields — making it the safest modality and first-line tool for obstetrics, abdominal imaging, and interventional guidance [D40-B19, B20, B86–B89; Level A]. The physics of Part 3 §3.9 (impedance, attenuation, Doppler, harmonic imaging) and Part 6 §6.9 (scattering, cavitation, MI/TI) translates to practice: **diagnostic** B-mode at 2–15 MHz, Doppler flow, elastography (Part 10 §10.5.2); **interventional** biopsy, nerve blocks, vascular access, ablation (RFA, microwave, HIFU — Part 10 §10.5.4); **obstetric** fetal imaging and growth assessment, where 60+ years and millions of exposures support the ALARA principle with no demonstrated adverse effects at diagnostic intensities [D40-B89, B86; Level A]. The safety physics is the **thermal and mechanical indices** (MI = p_r.3/√f_c, TI = W_p/W_deg — Part 6 §6.9.4, AIUM/NEMA UD-3 B66): operators keep them below 1.0 for routine scanning — a Level B conservative threshold [D40-B66, B89]. Interventional applications exploit real-time imaging for mm-precision needle placement; HIFU uses the same acoustic physics at therapeutic intensities to ablate tissue non-invasively — the diagnostic/therapeutic boundary is the intensity level [D40-B86, B88, B89, B90; Level B].

### 9.5.4 Nuclear medicine — diagnostic and therapeutic

Nuclear medicine uses radiopharmaceuticals — radioactive atoms chemically bound to targeting molecules — to image or treat disease from *inside* the body [D40-B21, B22, B23, B69, B72, B98, B99; Level A]. Diagnostics: PET (¹⁸F-FDG oncology, ¹¹C/¹⁵O/¹³N brain, Part 7B §7.14) and SPECT (⁹⁹ᵐTc cardiac/bone/renal, Part 7B §7.13). Therapeutics (§9.7) pair with diagnostics via **theranostics**: the same targeting molecule is labeled first with a diagnostic isotope (⁶⁸Ga-PET) to verify uptake, then a therapeutic isotope (¹⁷⁷Lu, ⁹⁰Y) to deliver dose — the diagnostic scan *predicts* the therapeutic distribution [D40-B99, B95; Level B]. The physics chain is the MIRD formalism (Part 3 §3.3): administered activity A₀ → time-integrated activity Ã → absorbed dose D = Ã·S(r_target←r_source), where S is the dose factor from radionuclide decay, biodistribution, and photon/electron transport [D40-B64, B65; Level A framework]. The clinical impact is *personalized* dosimetry: instead of fixed activities, MIRD computes patient-specific absorbed doses to tumors and OARs, enabling dose escalation to maximum tolerable level — the same optimization principle as external-beam therapy, but with the source inside the patient [Level B].

**Figure 9.1 (described)** — *The clinical delivery landscape: modality × clinical problem.* A matrix diagram with clinical problems on the vertical axis (localized tumor, diffuse disease, functional/vascular, pediatric, reirradiation, theranostic) and modalities on the horizontal axis (3D-CRT, IMRT/VMAT, SBRT/SRS, brachytherapy LDR/HDR, proton, carbon-ion, NM diagnostic, NM therapeutic, MRI-guided adaptive). Cells are shaded by suitability: dark = standard of care, medium = selected indications, light = investigational. Annotations highlight the physical rationale: conformality (IMRT/VMAT/SRS), dose falloff (brachytherapy, proton/carbon Bragg peak), integral-dose reduction (proton, carbon, MRI-guided), real-time imaging (SGRT, CBCT, MR-Linac), and internal targeting (NM therapy, brachytherapy). A side panel shows the *evolutionary* path: 3D-CRT → IMRT → VMAT → SBRT → MR-Linac adaptive, with brachytherapy (LDR → HDR → image-guided) and particle therapy (scattering → scanning → arc) as parallel tracks.

## 9.6 Interventional radiology physics

### 9.6.1 Fluoroscopy guidance

Interventional radiology (IR) is the highest-dose diagnostic specialty: procedures like TACE, TIPS, biopsy, and drainage are performed under continuous fluoroscopic guidance — the physician watches a live X-ray image while manipulating catheters, at entrance dose rates of 20–100 mGy/min and procedure times of 10–60 min [D40-B70, B105; Level B]. The physics is the same fluoroscopy of Part 7B §7.10.2 at the diagnostic-therapeutic boundary: the *patient* receives entrance doses of 0.5–5 Gy for complex procedures (deterministic skin-injury thresholds ~2 Gy for temporary epilation, ~5–10 Gy for moist desquamation [Level B]), and the *operator* receives scatter doses of 0.1–1 mSv per procedure at the collar — the highest occupational dose category in medicine [Level B]. Dose-reduction physics is ALARA in real time: pulsed fluoroscopy (reducing dose rate 50–75%), last-image-hold, added copper filtration (hardens the beam, reduces skin dose), collimation, and digital subtraction angiography [D40-B70, B105; Level B]. The stochastic risk follows the same LNT model as CT, compounded by repeat interventions in patients who may already carry diagnostic radiation exposure [Level B].

### 9.6.2 Dose management in IR

IR dose management applies radiation-protection physics: every procedure has a *reference point* (typically 15 cm back from image-intensifier entrance), and cumulative air kerma (K_a,r) and dose-area product (DAP) are displayed in real time — DAP is the primary metric because it correlates with both patient dose and operator scatter [D40-B70, B91, B105; Level A]. Dose reduction operates at three levels: **acquisition** — imaging protocol (kVp, mA, pulse rate, filtration) determines dose per image, with automatic exposure control maintaining quality at minimum dose; **geometry** — source-to-image and source-to-skin distances exploit inverse-square falloff; **protocol** — the physician chooses among fluoroscopy (continuous, high rate), spot films (single high-quality images), and roadmap/last-image-hold (stored images, zero additional dose) [D40-B70, B105; Level B]. Deterministic skin injury is managed by tracking cumulative K_a,r against thresholds and rotating beam angle to spread dose; stochastic cancer risk is managed by minimizing DAP and justifying each exposure [Level B]. Occupational protection is §9.8 physics: lead aprons (0.5 mm Pb attenuates ~90–95% of scatter at diagnostic energies [Level B]), thyroid shields, ceiling-suspended shields reduce operator dose 5–20× [D40-B91; Level B].

### 9.6.3 Embolization physics

Embolization is the therapeutic application of IR physics: particles, coils, or liquid embolics are delivered through catheters to occlude vessels — the physics is fluid dynamics and catheter mechanics, but imaging physics determines precision [D40-B70; Level B]. Modalities: **particle embolization** (PVA, microspheres 40–1200 μm for tumor embolization, fibroids, AVMs); **coil embolization** (platinum coils for aneurysms, varices); **liquid embolics** (n-BCA, Onyx for AVMs); **radioembolization** (Y-90 microspheres — §9.7.3); **drug-eluting beads** (DEB-TACE) [D40-B70, B72; Level B]. The physics challenge is *flow dynamics*: the embolic must navigate the vascular tree to reach the target, and distribution depends on flow rate, vessel caliber, and particle size — the same fluid mechanics governing blood flow (Part 3, Poiseuille) determines embolic distribution [Level B]. Guidance is the same fluoroscopy/DSA physics: catheter navigation under real-time imaging, contrast mapping vascular anatomy, embolic delivery under fluoroscopic monitoring [Level B]. Precision is limited by *reflux* — embolic flowing backward into non-target vessels — managed by injection rate, catheter position, and particle size [Level B]. Embolization is the boundary between diagnostic IR (imaging-guided) and interventional oncology (therapy-delivery): the same physics, the same dose, but the goal is occlusion rather than diagnosis [Level A].

## 9.7 Nuclear medicine therapy

### 9.7.1 Radioimmunotherapy (RIT)

Radioimmunotherapy conjugates a radionuclide to an antibody targeting a tumor antigen — Ehrlich's "magic bullet" realized with modern molecular biology [D40-B99, B95; Level A concept]. Clinical applications: **Bexxar (I-131 tositumomab)** and **Zevalin (Y-90 ibritumomab tiuxetan)** for relapsed/refractory B-cell NHL — anti-CD20 delivers radiation to CD20+ B cells; **radium-223** for bone-metastatic prostate cancer — an alpha emitter targeting bone mineral; **lutetium-177 dotatate** for gastroenteropancreatic NETs [D40-B95, B99, B59; Level B]. The physics is MIRD dosimetry (§9.5.4): antibody biodistribution determines which organs receive dose, and emission type determines deposition — beta emitters (I-131, Y-90) have ranges ~0.3–12 mm (I-131 mean ~0.4 mm, Y-90 ~2.5 mm [Level B]) creating a "crossfire" effect; alpha emitters (Ra-223, Ac-225) have ranges ~50–100 μm — single-cell lethality requiring direct targeting [D40-B95, B99; Level B]. The dose-rate effect is critical: NM therapy delivers dose over days (physical half-life + biological clearance), much slower than external beam — the LQ protraction factor (Thames incomplete-repair, B26) applies, with beta RBE ~1 and alpha RBE ~3–7 [D40-B25, B26, B27; Level B]. The clinical challenge is *hematologic toxicity* — the antibody targets all CD20+ cells including normal B cells, causing prolonged depletion; the therapeutic window is narrow [Level B].

### 9.7.2 Peptide receptor radionuclide therapy (PRRT)

PRRT targets somatostatin receptors (SSTR2) on neuroendocrine tumors using radiolabeled somatostatin analogs — the diagnostic-therapeutic pair is ⁶⁸Ga-DOTATATE (PET) and ¹⁷⁷Lu-DOTATATE (therapy) [D40-B95, B99, B59; Level B]. The physics is the MIRD formalism with a *peptide* instead of an antibody: smaller molecule (1.5 kDa vs 150 kDa), faster clearance, higher tumor-to-background ratio, and pre-therapy imaging (theranostics, §9.7.4) [Level B]. Radionuclides: ¹⁷⁷Lu emits beta (mean range ~0.5 mm) plus gamma photons (208, 113 keV — SPECT-imageable), half-life 6.7 d; ⁹⁰Y is a pure high-energy beta emitter (mean ~2.5 mm, max ~11 mm) with no gamma — higher dose per decay but no imaging [D40-B95, B99, B64; Level B]. The dose-limiting organ is the kidneys — peptide is filtered and reabsorbed in proximal tubules; mitigation is amino-acid infusion (lysine/arginine) reducing renal dose ~30–50% [Level B]. Clinical outcomes: PRRT achieves disease control in ~60–80% of progressive NETs; the NETTER-1 trial showed ¹⁷⁷Lu-DOTATATE extended progression-free survival vs high-dose octreotide [Level B — trial literature, no bibliography key]. The frontier is *alpha-emitting* PRRT — ²²⁵Ac-DOTATATE delivers alpha particles with RBE ~5–7 and ~50–100 μm range, potentially more effective for micrometastatic disease but with higher renal toxicity concerns [Level C — investigational].

### 9.7.3 Radioembolization (Y-90 microspheres)

Radioembolization delivers Y-90 microspheres (30–50 μm glass or resin) directly into the hepatic artery feeding a liver tumor — spheres lodge in tumor microvasculature, delivering high local dose while sparing normal liver (portal vein supplies normal hepatocytes, hepatic artery supplies tumors — the anatomical selectivity basis) [D40-B95, B72, B99; Level B]. Y-90 is a pure beta emitter (2.28 MeV mean, 11 mm max range, 64 h half-life); dose is delivered over ~2 weeks as it decays, highly heterogeneous (hot spots around each sphere) but average tumor dose can reach 100–300 Gy [Level B]. The dose calculation is the **MIRD partition model** or dose-point kernel method: liver is partitioned into tumor and normal compartments, the microsphere distribution (predicted by ⁹⁹ᵐTc-MAA SPECT simulation) maps the Y-90 distribution, and absorbed doses are computed — the §9.5.4 formalism applied to a therapeutic radiopharmaceutical [D40-B64, B65; Level B]. The lung-shunt problem is the critical safety check: arteriovenous shunts can carry microspheres to the lungs causing pneumonitis — the MAA scan quantifies lung shunt (<10–20% required) [Level B]. Clinical applications: HCC, neuroendocrine liver metastases, colorectal liver metastases; SIR-Spheres and TheraSphere are FDA-approved [Level B]. The physics challenge is *dosimetric heterogeneity*: dose is not uniform, and TCP/NTCP models must account for spatial non-uniformity — a problem voxel-based MC (Part 10 §10.1.3) addresses [Level B].

### 9.7.4 Theranostics (Lu-177 PSMA)

Theranostics is the NM realization of personalized medicine: the same molecular target is imaged with a diagnostic isotope and treated with a therapeutic isotope — the diagnostic scan *predicts* the therapeutic distribution before committing to treatment [D40-B99, B95, B59; Level B]. The paradigm case is **PSMA-targeted therapy** for metastatic castration-resistant prostate cancer: ⁶⁸Ga-PSMA-11 or ¹⁸F-PSMA-1007 PET identifies PSMA-avid metastases; ¹⁷⁷Lu-PSMA-617 (Pluvicto, FDA-approved 2022) delivers beta radiation to the same targets — the PET image is the *dosimetric map* for therapy [D40-B95, B99; Level B]. Advantages: **patient selection** (only PSMA-avid patients treated); **dose verification** (post-therapy SPECT using Lu-177's 208 keV gamma); **personalized dosimetry** (MIRD-based activities); **combination with external beam** (PET-identified oligometastases boosted with SBRT while Lu-177 treats micrometastatic disease) [Level B]. The VISION trial showed Lu-177-PSMA-617 improved overall and radiographic progression-free survival in PSMA-avid mCRPC — the first phase III survival benefit for a theranostic agent [Level B — trial literature, no bibliography key]. The frontier is *alpha-emitting* theranostics — ²²⁵Ac-PSMA (RBE ~5–7, ~50–100 μm range), potentially more effective for small-volume disease but with higher toxicity; subcellular distribution makes dose modeling harder [Level C — investigational]. Theranostics bridges diagnostic imaging (§9.5.4) and therapy (§9.7.1–9.7.3): the *same* physics, the *same* patient is both image and target [Level A concept].

## 9.8 Radiation protection applications

### 9.8.1 Shielding design (NCRP 147)

Radiation shielding design applies the protection physics of Part 3 §3.7 and Part 5 §5.9 to facility architecture: limit occupational and public dose to ALARA levels while allowing clinical workload — the *useful beam* must be contained, leakage and scatter attenuated [D40-B60, B63, B91, B105; Level A]. The US methodology for diagnostic X-ray facilities is **NCRP Report 147**: barrier requirement B = P·d²/(W·U·T), where P is permitted weekly dose (0.02 mSv uncontrolled, 0.1 mSv controlled), d is source-to-occupied-area distance, W is workload (mA·min/week at operating kVp), U is use factor, T is occupancy factor; thickness x = ln(B)/[ln(10)·(μ/ρ·ρ)] using broad-beam transmission data [D40-B60; Level A method]. Physics is Part 5 §5.1 attenuation applied to *architectural* barriers — concrete, lead, gypsum, steel — each with energy-dependent transmission [D40-B60, B63; Level B]. Design accounts for all sources: primary beam, leakage (<1% of useful beam [Level A regulatory]), scatter (~0.1–1% of incident at 1 m [Level B]), and secondary barriers attenuating leakage + scatter. CT complicates the picture: the gantry rotates so all barriers are secondary; workload is quantified in mA·min/week at isocenter [D40-B60, B105; Level B]. NCRP 147 is the US standard; the UK equivalent is IPEM 75 / Sutton & Williams (B63); physics is universal, regulatory limits jurisdiction-dependent [Level A].

### 9.8.2 Facility design for radiation safety

Facility design extends shielding to the *operational* safety of the radiation environment: room layout, corridors, and occupied areas determine worker and public dose — the same inverse-square law and attenuation, but design must account for *all* sources and *all* occupancy patterns [D40-B60, B63, B91; Level A]. Key principles: **distance** — dose falls as 1/r²; **shielding** — barriers designed for maximum workload and most restrictive occupancy; **time** — occupancy factors (corridors T=1/4, offices T=1, toilets T=1/16 [D40-B60; Level B]); **controlled vs uncontrolled areas** — controlled staff-only areas permit higher dose (5 mSv/y occupational vs 1 mSv/y public [D40-B57; Level A]); **HDR maze design** — maze attenuates high-energy photons, door has shielded window or interlock; **neutron shielding for >10 MV linacs** — photoneutrons require additional concrete or borated polyethylene [D40-B61, B91; Level B]. A well-designed facility is the first line of defense: it reduces reliance on personal shielding and keeps dose within limits even under workload increase or shielding failure; verification is the radiation survey — measured dose rates compared against design calculations, the Part 8 §8.1 metrology chain applied to architecture [Level B].

### 9.8.3 Personnel monitoring programs

Personnel monitoring is the *verification* layer: workers who may receive >10% of the dose limit (or 1 mSv/y) wear personal dosimeters — TLD, OSL, film badges, or electronic personal dosimeters (EPD) [D40-B55, B91; Level A]. The physics is Part 8 §8.7 detector physics optimized for *passive* monitoring: TLD uses LiF/CaF₂ crystals releasing trapped charge as light during heating — output proportional to dose; OSL uses Al₂O₃ with laser-stimulated readout — higher sensitivity, reusable, ~10 μSv threshold [D40-B91, B92; Level B]. The measured quantity is personal dose equivalent H_p(d) — dose equivalent at depth d (1 mm skin, 10 mm deep) approximating effective dose for photon/electron exposure [D40-B57, B58; Level A]. Program requirements (NRC 10 CFR 35 for US, IAEA BSS international): quarterly monitoring for most workers, dose limits (50 mSv/y effective dose max, 5 mSv/y declared pregnant workers, 500 mSv/y extremities [D40-B57; Level A]), investigation at 50% of limit, lifetime-plus-30-years record retention [Level B]. Clinical applications: radiotherapy technologists (collar and waist badges), interventional radiologists (highest occupational dose, dual badges), NM technologists (thyroid monitoring for radioiodine) [Level B]. ALARA is operationalized through monitoring data: departments review dose trends, identify high-dose workers, implement engineering/administrative controls [Level A].

### 9.8.4 Patient release criteria

Patient release criteria determine when a radiopharmaceutical-therapy patient can be discharged — public dose must be below regulatory limits [D40-B53, B57, B59; Level A]. The physics is MIRD applied to *exposure*: patient activity A(t) decays physically and biologically, dose rate at 1 m is calculated from exposure-rate constant and remaining activity, and release occurs when dose rate falls below threshold [D40-B59, B64; Level A method]. The US criterion (NRC 10 CFR 35.75, current revision — flagged for Part-14 keying): release if dose to any individual <5 mSv, or dose rate at 1 m <0.07 mSv/h [Level A regulatory; NRC 10 CFR 35 — no bibliography key; verify current revision]. IAEA BSS is similar: <1 mSv to any individual or <0.1 mSv/h at 1 m [D40-B53; Level A]. Clinical reality: most ¹⁷⁷Lu-PSMA (7.4 GBq) or ¹³¹I-MIBG patients are released same-day — dose rate at 1 m falls below 0.07 mSv/h within 24–48 h; high-activity ¹³¹I thyroid patients (>7.4 GBq) may require 1–3 days [Level B]. Patient instructions are part of the physics: maintain distance from others (especially children and pregnant women) for a specified period, sleep alone, follow the decay curve — the patient becomes a temporary *uncontrolled source*; administered activity, release dose rate, and instructions are documented and retained [Level B].

## 9.9 Future technologies

### 9.9.1 FLASH radiotherapy

FLASH radiotherapy delivers doses at *ultra-high dose rates* — >40 Gy/s, typically 10⁵–10⁷ Gy/s for pulsed beams — 100–1000× conventional — and preliminary evidence suggests a *differential* response: normal tissues spared while tumors receive the same biological effect — the "FLASH effect" [D40-B116–B121; Level A observation; Level D mechanism]. The physics is the same delivery as §9.1–9.3 but at microsecond–millisecond timescales — dose-per-pulse ~1–10 Gy, entire fraction in <1 s [D40-B119, B121; Level A]. The biological mechanism is *unknown* — hypotheses include oxygen depletion, radical recombination, and immune-system sparing [D40-B116, B118; Level D]. First-in-human FLASH was electron beam (CHUV, 2018, B120) and proton (FAST-01, 2023, B121) for palliative bone metastases — promising toxicity profiles but no randomized efficacy data [Level B]. Physics challenges: ion recombination exceeds the two-voltage correction range (Part 8 §8.3.1, Level C); beam monitoring at unprecedented rates; biological validation. FLASH is the most promising *physics-driven* innovation since IMRT [Level D].

### 9.9.2 Spatially fractionated radiation therapy (GRID/LATTICE)

SFRT is a *century-old* concept revived by modern physics: the target receives *heterogeneous* dose — high-dose "peaks" (20–30 Gy) separated by low-dose "valleys" (2–5 Gy) — exploiting the hypothesis that peaks sterilize tumor while valleys spare normal tissue through bystander/immune-mediated effects [D40-B67, B77; Level B]. The historical GRID technique used lead blocks with holes; modern LATTICE therapy uses MLC-shaped fields or proton scanning for millimeter-precision peaks-and-valleys [Level B]. The physics is the same IMRT/VMAT delivery but with a *deliberately non-uniform* objective function — a reformulation of conventional inverse planning that minimizes heterogeneity [Level B]. The biological rationale is *uncertain* — "bystander effect" and "vascular normalization" are hypotheses, not established mechanisms [Level D]. Clinical evidence is limited — phase I/II trials in bulky tumors — with promising local control but no randomized phase III data [Level B]. SFRT is the *opposite* of IMRT: where IMRT homogenizes dose, SFRT *exploits* heterogeneity — same physics, inverted objective [Level A concept].

### 9.9.3 Boron neutron capture therapy (BNCT)

BNCT is the most exotic radiation therapy: a patient is infused with boron-10 compound concentrating in tumor; the tumor is irradiated with *epithermal neutrons* (0.5 eV–10 keV) that thermalize in tissue and are captured by ¹⁰B via ¹⁰B(n,α)⁷Li — producing alpha particles and lithium nuclei with combined range ~10 μm (one cell diameter) [D40-B95; Level B]. The physics is the *three-component* dose: alpha/lithium dose from boron capture (tumor-selective, high LET); nitrogen-capture and hydrogen-recoil doses (background) [Level B]. Selectivity comes from *boron pharmacokinetics*: ¹⁰B-conjugated compounds accumulate in tumor at 3–4× normal-tissue concentration — the "boron concentration ratio" [Level B]. Clinical experience is limited: glioblastoma, head-and-neck, melanoma trials show feasibility but no clear survival benefit — selectivity is imperfect and epithermal beams penetrate only ~10 cm [Level B]. Physics challenges: *neutron transport* (moderation/collimation without fast-neutron contamination); *boron imaging* (478 keV capture gamma); *RBE modeling* (mixed field requires microdosimetric RBE — Part 10 §10.1.1) [Level C]. BNCT is the *interface* between external-beam and radiopharmaceutical therapy — external beam, dose generated by nuclear reaction *inside* the patient [Level A concept].

### 9.9.4 Alpha radionuclide therapy

Alpha radionuclide therapy is the NM frontier: alpha emitters (²²⁵Ac, ²¹³Bi, ²¹²Pb, ²¹¹At) deliver high-LET radiation with ~50–100 μm ranges — single-cell lethality requiring direct targeting [D40-B95, B99; Level B]. The advantage over beta is *RBE*: alpha RBE ~3–7 vs beta ~1, so the same administered activity delivers much higher biologically effective dose — potentially more effective for micrometastatic disease and resistant tumors [Level B]. The challenge is *pharmacokinetics*: alpha emitters must reach the target without clearance or toxicity — ²²⁵Ac-DOTATATE, ²¹³Bi-PSMA, and ²¹²Pb-trastuzumab are in trials [Level C]. The *dose calculation* is more complex than beta: alpha range is so short that dose deposits in a single cell layer around each decay site, and MIRD must account for subcellular distribution — "hit probability" depends on the alpha track's geometry relative to DNA [D40-B92, B93; Level C]. Imaging is limited (few usable gammas) — theranostic pairs use a beta analog for imaging [Level B]. Alpha therapy is the *ultimate* targeted radiation: the therapeutic window is set entirely by targeting-molecule specificity; the physics is solved, the biology is the frontier [Level C].

### 9.9.5 Proton arc therapy

Proton arc therapy extends VMAT to protons: the beam is delivered from multiple angles in an arc — the gantry rotates while pencil-beam scanning paints the dose distribution [D40-B78, B95; Level B]. The advantage is *dose conformity*: protons already have a sharp distal falloff, but entrance dose irradiates normal tissue proximal to target; arc delivery spreads this entrance dose over many angles — the photon-VMAT integral-dose argument with the Bragg-peak advantage preserved [Level B]. Implementation is demanding: the gantry must rotate while scanning magnets steer the beam — control must synchronize gantry angle, spot position, and energy; the SOBP is built layer-by-layer at each angle; beam intensity is lower than photon VMAT so treatment times are longer [Level B]. Demonstrated on research gantries (e.g., PROSCAN, PSI) but not commercially available — the engineering challenge is *fast energy selection* for arc-rate SOBP painting [Level C — investigational]. Proton arc is the *convergence* of the two most advanced delivery technologies [Level D — hypothesis].

### 9.9.6 AI-driven treatment planning

AI-driven planning applies machine learning to the entire chain: auto-segmentation, dose prediction, plan optimization, and QA [D40-B101, B107; Level B]. The physics is the same as conventional planning but *accelerated* — deep-learning models trained on thousands of clinical plans learn the anatomy→dose mapping, generating plans in seconds that take hours manually [Level B]. Applications: **auto-segmentation** — U-Net-type networks contour OARs in ~10–30 s vs 30–60 min manual; **dose prediction** — GANs or diffusion models predict 3D dose directly from CT; **plan optimization** — reinforcement learning or neural surrogates replace the iterative optimizer; **QA** — anomaly detection flags plan errors before treatment [Level B]. The *validation* challenge is fundamental: AI plans must satisfy the same physics as conventional plans — dose calculable, constraints satisfiable, clinical goals met — the AI is a *tool*, not a *replacement* for physics [Level A]. The *regulatory* challenge is *interpretability*: a neural network's dose prediction cannot be easily audited — the "black box" problem is a safety issue when the plan determines patient dose [Level C]. The *future* is *hybrid*: AI for segmentation and initial generation, physics-based optimization for final refinement [Level B].

## 9.10 Outcomes and quality metrics

### 9.10.1 Tumor control probability (TCP)

TCP is the *endpoint* of all the physics above: the probability the tumor is eradicated — a function of dose distribution, fractionation, and radiobiological parameters [D40-B25, B27, B79, B101; Level A]. The standard model is the **logistic TCP**: TCP(D) = 1/(1 + exp(−4γ₅₀·(D−D₅₀)/D₅₀)), where D₅₀ is the dose for 50% control and γ₅₀ the normalized dose-response gradient [D40-B25, B27; Level B]. Parameters are tumor-specific: D₅₀ for head-and-neck SCC ~67–70 Gy, prostate ~70–80 Gy, NSCLC ~70–80 Gy (conventional fractionation); γ₅₀ ~1–4 [Level B — QUANTEC-era estimates]. Physics enters through the dose distribution: TCP is computed from the equivalent uniform dose (EUD) or DVH — not the mean dose but the *entire* distribution, because cells in low-dose regions may survive [D40-B101; Level B]. Clinical application is *dose escalation*: if TCP is steep (γ₅₀ large), small dose increases yield large TCP gains; if shallow, marginal benefit is small [Level B]. Limitations: parameters are population estimates, the model assumes uniform radiosensitivity (ignoring hypoxia, stem-cell heterogeneity), and dose-response is confounded by chemotherapy, surgery, and immune effects [Level B]. TCP is the *goal* — but the *evidence* for any plan is the DVH, not the TCP number [Level A].

**Worked Example 9.2 — BED/EQD2 for hypofractionated SBRT.** *Given:* A peripheral lung tumor is treated with SBRT: 54 Gy in 3 fractions of 18 Gy. Compute BED and EQD2 for tumor (α/β = 10 Gy) and late-responding normal tissue (α/β = 3 Gy). *Solution:* BED = nd(1 + d/(α/β)) = 54(1 + 18/(α/β)). Tumor: BED = 54(1 + 1.8) = 54 × 2.8 = 151.2 Gy₁₀; EQD2 = 151.2/(1 + 2/10) = 151.2/1.2 = 126.0 Gy₂. Late tissue: BED = 54(1 + 18/3) = 54 × 7 = 378.0 Gy₃; EQD2 = 378/(1 + 2/3) = 378/1.6667 = 226.8 Gy₂. *Interpretation:* the same physical dose is biologically equivalent to 126 Gy₂ for tumor but 226.8 Gy₂ for late tissue — late-tissue BED is 2.5× tumor BED, which is why SBRT requires strict OAR constraints: the *therapeutic ratio* depends on spatial separation of tumor and OAR, not just dose [D40-B24, B25, B27, B101; Level A formulas; Level B α/β values]. *Unit check:* BED = Gy·(1 + Gy/Gy) = Gy; EQD2 = Gy; α/β in Gy; d in Gy. *Clinical check:* 126 Gy₂ for tumor is consistent with SBRT TCP ~90% for peripheral lung tumors [Level B]; 226.8 Gy₂ for late tissue would be catastrophic if uniform — the DVH ensures mean late-tissue dose is much lower (typically 10–20 Gy₂) while tumor gets 126 Gy₂ [Level B].*

### 9.10.2 Normal tissue complication probability (NTCP)

NTCP is the *complement* of TCP: the probability a normal tissue suffers a clinically significant complication — a function of dose distribution, tissue tolerance, and endpoint (xerostomia, rectal bleeding, pneumonitis) [D40-B101–B104; Level A]. The standard model is **Lyman-Kutcher-Burman (LKB)**: NTCP = (1/√(2π))∫₋∞ᵗ exp(−t²/2)dt, where t = (D_eff − TD₅₀)/(m·TD₅₀), D_eff is the effective dose from the DVH via Kutcher-Burman reduction, TD₅₀ is the dose for 50% complication probability, m the slope parameter [D40-B103, B104; Level B]. Parameters are endpoint-specific: rectum grade ≥2 late toxicity TD₅₀ ~75 Gy, m ~0.15; lung pneumonitis TD₅₀ ~30–35 Gy mean dose, m ~0.3; parotid xerostomia TD₅₀ ~25–30 Gy, m ~0.3 [Level B — QUANTEC values]. Physics enters through the DVH: Kutcher-Burman reduces the inhomogeneous distribution to an effective uniform dose — NTCP is a function of the *entire* DVH [D40-B103, B104; Level B]. Clinical application is *plan evaluation*: a plan is acceptable if NTCP for all OARs is below tolerance (typically <5–10% for grade ≥2) — constraints are dose-volume functions [Level B]. Limitations mirror TCP: population parameters, heterogeneous endpoints, ignored patient factors (comorbidities, genetics, concurrent chemotherapy) [Level B]. NTCP is the *constraint* — physics must satisfy it while maximizing TCP [Level A].

### 9.10.3 Quality-of-life outcomes

Quality-of-life outcomes are the *patient-centered* endpoint: treatment success is measured not just by tumor control and toxicity but by *function* — the ability to swallow, breathe, work, live without treatment-related disability [D40-B101, B79; Level B]. Physics contributes indirectly: better conformality (IMRT, VMAT, SBRT) reduces OAR dose, translating to less xerostomia, less rectal bleeding, less pneumonitis — measured in quality-adjusted life years (QALYs) [Level B]. The *evidence* is randomized trials: RTOG 0619 (prostate SBRT) showed equivalent control with better convenience; RTOG 0618 (NSCLC SBRT) showed high local control with acceptable toxicity; NRG CC001 showed reduced cognitive decline — each trial's *physics* (dose distribution, fractionation, target definition) was the intervention, and outcome was measured in patient-reported quality of life, not just survival [Level B — trial literature, no bibliography keys; flagged for Part-14 keying]. The *frontier* is *patient-specific* outcomes: radiomics, genomics, and AI-predicted toxicity could enable personalized dose escalation — same physics, but the *optimization target* is the individual patient's predicted outcome [Level C]. Quality of life is the *ultimate* justification for all the physics in this treatise: the beam must be calibrated, the plan optimized, the dose verified — for the patient's ability to live well after treatment [Level A].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        40 — Medical Physics
CURRENT DOCUMENT ID:   PHYS-D40
CURRENT PART:          9 (applications & technology — COMPLETE)
CURRENT CHAPTER:       Ch. 9 (Part 9 fully covered §§9.1–9.10)
COMPLETED SECTIONS:    Parts 1–8 complete (Inst-01 through Inst-09);
                       Part 9 §§9.1–9.10 all subsections this installment
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 10–14
ACTUAL WORD COUNT:     (to be filled by wc -w; cumulative ~80,000)
SOURCES CONSULTED:     BIBLIOGRAPHY.md entries [D40-B11–B12 (Leksell
                       radiosurgery), B14 (Hounsfield CT), B15–B18 (MRI
                       primaries, Ogawa BOLD), B19–B20 (Dussik US, Satomura
                       Doppler), B21–B23 (Phelps PET, Kuhl SPECT), B24–B28
                       (Elkind-Sutton, Thames, Fowler, Stejskal-Tanner),
                       B41–B49 (TG-53/142/148/155/184/219, TG-43, AAPM 184
                       CBCT), B51–B55 (IAEA handbook, TRS-483, BSS, NS-R-1,
                       SSI-112), B57–B59 (ICRP 103/116/140), B60–B63 (NCRP
                       147/151/116, Sutton & Williams), B64–B66 (MIRD
                       11/14, AIUM/IEC/NEMA), B67–B72 (Khan, Podgorsak,
                       Cherry, Bushberg, Hedrick), B75–B85 (Van Dyk,
                       Bentel, Paganetti, Hall & Giaccia, Joiner, MRI
                       texts), B86–B90 (US texts), B91–B94 (Cember, Attix,
                       Rossi & Zaider, Glatstein), B95–B99 (Durante,
                       Jäkel, Knopf, Phelps, Wahl), B100 (Muir & Rogers
                       kQ), B101–B106 (QUANTEC, Emami, Okunieff, Marks,
                       Brenner & Hall, Pearce), B107–B108 (Geant4,
                       Budinger TOF), B111–B115 (NIST XCOM, ESTAR/PSTAR,
                       ICRP/ICRU databases, AAPM archive, BIPM),
                       B116–B121 (FLASH primary/reviews)
EQUATIONS DOCUMENTED:  TG-43 dose-rate formalism Ḋ = S_K·Λ·(G_L/G_L0)·g_L·F;
                       LQ BED = nd(1+d/(α/β)); EQD2 = BED/(1+2/(α/β));
                       logistic TCP = 1/(1+exp(−4γ50(D−D50)/D50));
                       LKB NTCP with t=(D_eff−TD50)/(m·TD50);
                       Kutcher-Burman DVH reduction; NCRP 147 shielding
                       B = P·d²/(W·U·T); MIRD absorbed dose D = Ã·S;
                       FLASH dose-rate threshold >40 Gy/s; MI = p_r.3/√f_c;
                       TI = W_p/W_deg
IMPORTANT CONCEPTS ESTABLISHED: 3D-CRT/IMRT/VMAT/TomoTherapy delivery
                       architectures; SBRT/SRS geometric precision;
                       brachytherapy intracavitary/interstitial; HDR vs LDR
                       radiobiology; remote afterloading safety; proton
                       Bragg peak/SOBP/scanning; carbon-ion high-LET RBE;
                       gantry design; range uncertainty management;
                       patient selection; CBCT/kV/MV/SGRT/MR-Linac imaging;
                       adaptive replanning; CT/MRI/US/NM diagnostic
                       applications; IR fluoroscopy dose management;
                       embolization physics; RIT/PRRT/radioembolization/
                       theranostics; NCRP 147 shielding; facility design;
                       personnel monitoring; patient release criteria;
                       FLASH/SFRT/BNCT/alpha therapy/proton arc/AI planning;
                       TCP/NTCP/LKB models; quality-of-life outcomes
FIGURES DESCRIBED:     Figure 9.1 — clinical delivery landscape matrix
                       (modality × clinical problem with physical
                       rationale annotations and evolutionary path);
                       Figure 9.2 — proton vs photon depth-dose with
                       Bragg peak, LET/RBE annotations, and range-
                       uncertainty band (carried flag: ~2–3% Level B)
WORKED EXAMPLES:       Example 9.1 — HDR brachytherapy TG-43 dose rate:
                       S_K = 4.0×10⁴ U, r = 2 cm, θ = 90°, Λ = 1.11
                       cGy·U⁻¹·h⁻¹, g = 0.990, F = 1.000, G-ratio =
                       0.2443 → Ḋ ≈ 107.4 Gy/h ≈ 1.79 Gy/min; 300 s
                       dwell → 8.95 Gy (unit check: U·Λ·G·g·F = cGy/h;
                       Level B parameters); Example 9.2 — SBRT BED/EQD2:
                       54 Gy in 3×18 Gy; tumor α/β=10 → BED = 151.2 Gy,
                       EQD2 = 126.0 Gy₂; late α/β=3 → BED = 378.0 Gy,
                       EQD2 = 226.8 Gy₂ (unit check: Gy·(1+Gy/Gy) = Gy;
                       Level B α/β values)
CROSS-REFERENCES CREATED: Part 3 §3.3 (MIRD → NM therapy §9.5.4, §9.7);
                       §3.7 (detector physics → personnel monitoring
                       §9.8.3); §3.8 (diffusion → MRI applications §9.5.2);
                       §3.9 (ultrasound → diagnostic/interventional §9.5.3,
                       §9.6); §3.9.4 (MI/TI → US safety §9.5.3); Part 4
                       §4.8 (optimization → IMRT/VMAT/TomoTherapy §9.1,
                       adaptive replanning §9.4.4, AI planning §9.9.6);
                       Part 5 §5.4 (Bragg peak → proton/carbon §9.3);
                       §5.6–5.7 (LQ/RBE → HDR vs LDR §9.2.3, SBRT §9.1.5,
                       carbon RBE §9.3.2, alpha therapy §9.9.4); §5.9
                       (dose limits → protection §9.8); Part 6 §6.4
                       (dose engines → MR-Linac §9.4.3, proton arc §9.9.5);
                       §6.9 (MRI physics → MRI applications §9.5.2);
                       Part 7 §7.4 (TG-43 → brachytherapy §9.2); §7.5 (PDD
                       → 3D-CRT §9.1.1); §7.6 (proton transport → §9.3);
                       §7.9 (IMRT/VMAT/TomoTherapy → §9.1); Part 7A §7.3
                       (electron-return → MR-Linac §9.4.3), §7.6.4
                       (neutron yield → proton §9.3.1); Part 7B §7.10
                       (fluoroscopy → IR §9.6), §7.11 (CT → diagnostic/
                       therapeutic §9.5.1, §9.4), §7.13–7.14 (SPECT/PET →
                       NM §9.5.4, §9.7); Part 8 §8.1 (calibration → all
                       therapy §9.1–9.3), §8.9 (QA → all modalities),
                       §8.10 (uncertainty → range uncertainty §9.3.4);
                       Part 10 (microdosimetry, MIRD voxel MC, hypoxia
                       imaging, qMRI, spectral CT, 3D/4D US, total-body
                       PET, ML in MP — advanced frontier); Part 11
                       (comparative analysis, open problems: FLASH
                       mechanism, proton range, MRI safety, low-dose risk,
                       AI validation)
UNRESOLVED RESEARCH QUESTIONS: FLASH radiobiology mechanism — oxygen
                       depletion vs radical recombination vs immune
                       sparing (Level D; B116–B121); proton/carbon range
                       uncertainty — in-vivo verification (prompt-gamma,
                       PET activation) not yet clinical standard (Level B;
                       B97); MR-Linac online adaptive replanning — clinical
                       benefit vs conventional CBCT-guided adaptive
                       (Level B); AI treatment planning — validation,
                       interpretability, regulatory pathway (Level C);
                       alpha-emitting theranostics — pharmacokinetics,
                       imaging, RBE modeling (Level C); BNCT — boron
                       compound selectivity, epithermal beam quality
                       (Level B); SFRT/LATTICE — biological mechanism,
                       randomized evidence (Level D); proton arc therapy —
                       engineering feasibility, clinical benefit (Level C);
                       TCP/NTCP parameters — population estimates, need for
                       patient-specific radiosensitivity (Level B)
EXACT NEXT GENERATION TASK: Write PHYS-D40-Inst-11.md — Part 10
                       (advanced & specialized topics, ~8,000 words per
                       TOC): advanced dosimetry (microdosimetry/lineal
                       energy, site-specific MIRD, voxel-based MC);
                       advanced radiobiology interface (hypoxia imaging
                       FMISO-PET/BOLD-MRI, adaptive fractionation,
                       radiosensitizers/radioprotectors); advanced MRI
                       (qMRI, MRS, CEST, ASL, DKI, tractography); advanced
                       CT (spectral/dual-energy, photon-counting, phase-
                       contrast, CBCT dosimetry); advanced ultrasound
                       (3D/4D, shear-wave elastography, photoacoustic
                       hybrids, HIFU); advanced PET (total-body uEXPLORER,
                       digital PET, prompt-gamma imaging, theranostic
                       pair design); ML in medical physics (DL
                       reconstruction, auto-segmentation, dose prediction,
                       synthetic CT); open problems (FLASH mechanism,
                       proton range uncertainty, MRI safety limits,
                       low-dose radiation effects, AI validation)
KNOWN ERRORS REQUIRING REVIEW: TG-43 parameters (Λ = 1.11 cGy·U⁻¹·h⁻¹,
                       g_L, F values) flagged Level B — source-model-
                       specific; verify against manufacturer TG-43 datasets
                       (D40-B44); Ir-192 S_K = 4.0×10⁴ U flagged Level B —
                       typical clinical range 3–5×10⁴ U; proton range
                       uncertainty ~2–3% flagged Level B — machine/beam-
                       specific; carbon-ion range uncertainty ~3.5% flagged
                       Level B — HIMAC/HIT/CNAO specific; SBRT dose
                       gradient ~10–20%/mm flagged Level B — protocol/
                       machine-specific; α/β values (tumor 10, late 3)
                       flagged Level B — QUANTEC-era estimates; TCP
                       D50/γ50 values flagged Level B — population
                       estimates; NTCP TD50/m values flagged Level B —
                       QUANTEC; NCRP 147 shielding parameters (HVL, TVL,
                       occupancy factors) flagged Level B — energy/
                       jurisdiction-specific; patient release criterion
                       0.07 mSv/h flagged Level A regulatory (NRC 10 CFR
                       35) — verify current revision, no bibliography key
                       (Part-14 keying); personnel dose limits (50 mSv/y,
                       5 mSv/y declared pregnant) flagged Level A
                       regulatory (ICRP 103/NRC) — jurisdiction-
                       dependent; FLASH dose-rate threshold >40 Gy/s
                       flagged Level B–C — definitional debate (B119);
                       FLASH mechanism flagged Level D; MI/TI thresholds
                       flagged Level B — conservative indicators (B66);
                       all clinical trial references (NETTER-1, VISION,
                       RTOG 0619/0618, NRG CC001, FAST-01) lack
                       bibliography keys — flagged for Part-14 keying;
                       MR-Linac electron-return effect ~1–3% flagged
                       Level B — machine-specific; IMRT MU increase 2–4×
                       flagged Level B — plan-dependent; CBCT dose ~2–10
                       mSv flagged Level B — protocol-dependent; IR patient
                       doses 0.5–5 Gy flagged Level B — procedure-
                       dependent; Y-90 microsphere dose 100–300 Gy flagged
                       Level B — partition-model dependent; alpha-emitter
                       RBE ~3–7 flagged Level B–C — microdosimetric
                       estimate; proton arc therapy flagged Level C —
                       investigational
```
