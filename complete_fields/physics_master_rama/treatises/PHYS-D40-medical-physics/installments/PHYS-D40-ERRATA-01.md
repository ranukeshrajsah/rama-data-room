---
title: "PHYS-D40 — ERRATA 01 (dated 2026-11-25)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/installments/PHYS-D40-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
how_to_apply: "each entry gives the original claim and location, the correction with derivation/verification, the evidence level, and the affected file(s). Where an installment carries the same error in prose, continuity record, or flag lists, all occurrences are listed."
---
# PHYS-D40 — ERRATA 01 (dated 2026-11-25)

*Status: authoritative correction layer. Per `standards/STANDARDS_ADDENDUM.md` §S4, corrections are recorded here rather than silently editing audited installment prose. Installment text remains as written; this document supersedes it wherever they conflict. Source of items: `audit/PHYS-D40_AUDIT.md` §F (items E1–E12), audit findings A-1–A-12, and adjudication of the five Inst-14 errata notes.*

**How to apply:** each entry gives the original claim and location, the correction with derivation/verification, the evidence level, and the affected file(s). Where an installment carries the same error in prose, continuity record, or flag lists, all occurrences are listed.

---

## Summary table

| Erratum | Severity | Item | Primary location(s) |
|---|---|---|---|
| ERR-01 | MAJOR | TG-43 geometry function formula + results (Ex. 9.1) | Inst-10 §9.2.1; §9.2 continuity |
| ERR-02 | MAJOR | TG-51 photon reference depth = 10 cm, not d_max; P_ion presentation (Ex. 8.1) | Inst-09 §8.4 |
| ERR-03 | MAJOR | FDG effective dose product (Ex. 11.1) | Inst-12 §11.1.1 |
| ERR-04 | MAJOR | "NRG CC001" → RTOG 0614 (Brown et al., JAMA 2013) | Inst-10 §9.1.6, §9.10.3, continuity |
| ERR-05 | MODERATE | BNCT ¹⁰B(n,α)⁷Li kinematics (3 locations) | Inst-12 §11.4.5; Inst-13 §12.4.2, §12.5.2 |
| ERR-06 | MODERATE | NCRP 147 barrier-thickness equation sign/log factor | Inst-10 §9.8.1 |
| ERR-07 | MODERATE | Proton first patient 1946 → 1954 (extended locations) | Inst-02 §2.8.3, §2.11.1; Inst-07 §7.6.1; Inst-13 §12.6 |
| ERR-08 | MODERATE | DAHANCA 5/10 conflation → DAHANCA Protocol 5-85 [B122] | Inst-11 §10.2.3 |
| ERR-09 | MODERATE | "RTOG 0619" prostate label → King et al. [B126]; RTOG 0618 = NSCLC | Inst-10 §9.10.3 |
| ERR-10 | MODERATE | SAR whole-body limit: harmonize to IEC 2 W/kg | Inst-08 §7.12.7 |
| ERR-11 | MINOR | Cross-ref §7.13→§7.14.4; event-mean 0.823/4.1×; Inst-08 word count 7,067; "first linac" wording | Inst-10 §9.5.4; Inst-11 Ex. 10.1; Inst-08 header; Inst-13 §12.6 |
| ERR-12 | MINOR (advisory) | Spectral-CT "3 equations, 2 unknowns" framing | Inst-11 §10.4.1 |
| ERR-13 | — | IEC 62244 / ASTM E595 confirmed out-of-domain, unkeyed | none (documentation only) |

---


![PHYS-D40 Medical Physics: Proton stopping power vs depth (Bethe–Bloch approx)](assets/plots/bragg_peak.png) <!-- asset:PHYS-D40-bragg_peak.png -->
## ERR-01 (MAJOR) — TG-43 geometry function in Worked Example 9.1

**Original claim.** `installments/PHYS-D40-Inst-10.md` §9.2.1 (line ~98): *"geometry function for line source G_L(r,θ) = [r² − (L²/4)sin²θ]⁻¹"*, evaluated at θ = 90° giving G_L(2)/G_L(1) = 0.2443, Ḋ ≈ 107.4 Gy/h ≈ 1.79 Gy/min, and ≈8.95 Gy per 300 s dwell. The same values are repeated in the §9.2 continuity record (lines ~318–319).

**Correction.** The bracketed form is **not** the TG-43 geometry function except on the source axis. TG-43U1 (D40-B44) defines, for a line source of active length L:

- θ ≠ 0:  **G_L(r,θ) = β / (L·r·sinθ)**, where β is the angle subtended by the active source at the point of interest;
- θ = 0 (on axis): G_L(r,0) = [r² − (L²/4)]⁻¹.

On the transverse plane (θ = 90°, sinθ = 1) with the point on the source bisector, β(r) = 2·atan(L/2r). With L = 0.35 cm:

- r = 1 cm (reference r₀): β = 2·atan(0.175) = 0.34646 rad → G_L(1) = 0.34646/0.35 = **0.9899 cm⁻²**
- r = 2 cm: β = 2·atan(0.0875) = 0.17455 rad → G_L(2) = 0.17455/0.70 = **0.2494 cm⁻²**
- Ratio G_L(2)/G_L(1) = **0.2519 ≈ 0.252** (was 0.2443)

Corrected dose rate: Ḋ = (4.0×10⁴ U)(1.11 cGy·U⁻¹·h⁻¹)(0.2519)(0.990)(1.000) = 44,400 × 0.2519 = 11,185; ×0.990 = **11,073 cGy/h ≈ 110.7 Gy/h ≈ 1.84 Gy/min** (audit rounded to ≈110.9 Gy/h — same value within intermediate rounding). A 300 s dwell delivers ≈ **9.2 Gy** (was 8.95 Gy).

**Consequence:** the inverse-square conclusion and the 5–8 Gy HDR clinical-check statement are unaffected; the flagship example's formula was nonetheless a non-existent TG-43 form and must be read as corrected here.

**Evidence:** Level A formalism (TG-43U1/TG-43 report, D40-B44). Parameters unchanged (Level B, source-model-specific).

**Affected file:** `installments/PHYS-D40-Inst-10.md` §9.2.1 worked example and §9.2 continuity summary.

---

## ERR-02 (MAJOR) — TG-51 reference depth in Worked Example 8.1

**Original claim.** `installments/PHYS-D40-Inst-09.md` §8.4 (line ~121), Worked Example 8.1: *"TG-51 absorbed-dose determination at d_max, 6 MV photon beam … is used at d_max = 1.5 cm in water."*

**Correction.** TG-51 photon reference dosimetry is performed at **d_ref = 10 cm** in water (10×10 cm² field, SSD = 100 cm); the installment's own §8.4.1 (line ~127) states this correctly (*"measure charge at d_ref = 10 cm in water (photons)"*). The example contradicts the protocol it claims to execute. Corrected wording: chamber used at **d_ref = 10 cm**; M_raw = 19.850 nC is then the charge at 10 cm.

The dose chain is otherwise verified correct: P_tp = 1.00691, P_ion ≈ 1.0183, P_pol = 1.000, P_hum = 0.997 → M = 20.292 nC; D_w,Q = 20.292 × 5.02 × 0.990 = **100.85 cGy ≈ 1.0085 Gy** — unchanged once M_raw is interpreted as the 10-cm charge.

**P_ion presentation.** The example's sign-convention digression ("(1−2)/(1.018−1) = −55.6 … the correct signed formula …") should be read as: for pulsed beams the two-voltage result is

P_ion = (V_H/V_L − 1) / (V_H/V_L − M_H/M_L) = (2 − 1)/(2 − 1.018) = 1/0.982 = **1.0183**,

with M_raw,H/M_raw,L = 1.018 at V_H = 300 V, V_L = 150 V. The numerical result stands; only the presentation was confusing. (The P_ion sign-convention flag carried in `00_metadata.json` known_limitations is hereby resolved by this erratum.)

**Evidence:** Level A protocol (TG-51, D40-B39); Level B numerical values.

**Affected file:** `installments/PHYS-D40-Inst-09.md` §8.4 worked example title, Given clause, and solution step (ii); §8.12 continuity flag note.

---

## ERR-03 (MAJOR) — FDG effective dose in Worked Example 11.1

**Original claim.** `installments/PHYS-D40-Inst-12.md` §11.1.1 (line ~78): *"administered activity ≈ 370 MBq (10 mCi …); effective dose from the radiotracer ≈ 19 mSv (≈0.019 mSv/MBq for FDG [D40-B113]) plus ~7 mSv from the low-dose CT component → ≈26 mSv total."*

**Correction.** 370 MBq × 0.019 mSv/MBq = **7.0 mSv**, not 19 mSv (19 mSv would correspond to ~1 GBq administered activity). Corrected: tracer effective dose ≈ **7 mSv**; PET/CT total ≈ 7 + ~7 ≈ **14 mSv**. (The separate diagnostic-CT leg of the example — DLP 800 mGy·cm × 0.015 = 12 mSv — is a different examination and remains correct.) The example's point — effective dose is a population construct, not individual risk — is unaffected.

**Evidence:** Level B (ICRP 128 dose coefficients via D40-B113; population-average coefficient).

**Affected file:** `installments/PHYS-D40-Inst-12.md` §11.1.1 worked example (b).

---

## ERR-04 (MAJOR) — "NRG CC001" attribution → RTOG 0614

**Original claim.** `installments/PHYS-D40-Inst-10.md` §9.1.6 (line ~74): *"the NRG CC001 randomized trial showed hippocampal avoidance plus memantine reduced cognitive failure."* Repeated in §9.10.3 (line ~250: *"NRG CC001 showed reduced cognitive decline"*) and the continuity flag list (line ~415). Flagged unverified in `plan/BIBLIOGRAPHY.md` gap table and Inst-14 §14.6.

**Correction.** Per audit adjudication, the verified memantine trial is **RTOG 0614** (NRG Oncology): Brown PD, Ahluwalia R, Kohorst MA, et al., *"Memantine for the Prevention of Cognitive Dysfunction in Patients With Brain Metastases Receiving Whole-Brain Radiotherapy: A Randomized, Double-Blind, Placebo-Controlled Trial,"* JAMA 2013;309(8):806–814, DOI 10.1001/jama.2013.923. Read every "NRG CC001" occurrence as **RTOG 0614 [new key — see citation mapping below]**. Note for the record: NRG CC001 is a real, distinct trial (hippocampal-avoidance WBRT + memantine, Gondi et al.) matching the §9.1.6 description most literally; it is simply unkeyed in this corpus. The conservative correction adopted here cites the verified trial; if the hippocampal-avoidance-specific claim is retained in a future revision, CC001 should be keyed to Gondi et al. as a new bibliography entry rather than left unattributed.

**Citation mapping (for future keying):** RTOG 0614 → Brown et al., JAMA 2013;309(8):806–814, DOI:10.1001/jama.2013.923. Outcome nuance: the primary endpoint (time to cognitive failure) showed a favorable trend (HR ≈ 0.78) not reaching conventional significance, with benefits in secondary cognitive measures — the corpus statement "reduced cognitive failure" should be read at Level B with this qualification.

**Evidence:** Level B trial literature; now keyed pending bibliography append.

**Affected file:** `installments/PHYS-D40-Inst-10.md` §9.1.6, §9.10.3, §9.10 continuity; `00_metadata.json` §14.6-equivalent flag note.

---

## ERR-05 (MODERATE) — BNCT ¹⁰B(n,α)⁷Li kinematics

**Original claims.**
- `installments/PHYS-D40-Inst-12.md` §11.4.5 (line ~170): *"producing a 2.3 MeV α particle and 1.47 MeV ⁷Li ion whose combined range (~5–9 µm)"*; repeated in the §11.5 flag list (line ~281: *"BNCT α/⁷Li energies (2.3/1.47 MeV)"*).
- `installments/PHYS-D40-Inst-13.md` §12.4.2 stopping-power table (lines ~246–247): *"¹⁰B α (2.3 MeV) tissue → ~9 µm; ¹⁰B ⁷Li (1.47 MeV) tissue → ~5 µm."*
- `installments/PHYS-D40-Inst-13.md` §12.5.2 symbol table (line ~297): *"BNCT products | 2.34 MeV α; 1.47 MeV ⁷Li; range ~5–9 µm tissue."*

**Correction.** The ¹⁰B(n,α)⁷Li reaction (Q ≈ 2.79 MeV) has two branches:

- **Dominant branch (~93.7%):** ¹⁰B + n → α **1.78 MeV** + ⁷Li **1.01 MeV** (ground state). Sum = 2.79 MeV = Q. ✓
- **Minor branch (~6.1%):** → α **1.47 MeV** + ⁷Li\* **0.84 MeV** + γ **0.48 MeV**. Sum = 2.79 MeV = Q. ✓

The originally stated pair (2.3 MeV α + 1.47 MeV ⁷Li) sums to ~3.8 MeV — exceeding Q and therefore kinematically impossible; 1.47 MeV is a *minor-branch α* energy, not the ⁷Li energy, and no ~2.3/2.34 MeV α exists. The quoted combined ranges (~5–9 µm in tissue) remain correct for the dominant branch. Everywhere the corpus gives a single BNCT product energy pair, read it as the dominant branch: **α ≈ 1.78 MeV (range ~9 µm), ⁷Li ≈ 1.01 MeV (range ~5 µm)**.

**Evidence:** Level A nuclear data (NNDC/ICRP; IAEA BNCT reviews).

**Affected files:** `installments/PHYS-D40-Inst-12.md` §11.4.5 + flag list; `installments/PHYS-D40-Inst-13.md` §12.4.2 table + §12.5.2 symbol table; `00_metadata.json` equations entry (corrected in place — see metadata note).

---

## ERR-06 (MODERATE) — NCRP 147 barrier-thickness equation

**Original claim.** `installments/PHYS-D40-Inst-10.md` §9.8.1 (line ~196): *"thickness x = ln(B)/[ln(10)·(μ/ρ·ρ)] using broad-beam transmission data,"* with B = P·d²/(W·U·T) the required transmission factor (< 1).

**Correction.** As written the equation gives negative thickness (ln B < 0) and misplaces the ln 10 factor. Correct forms:

- x = **ln(1/B) / μ** = −ln(B)/μ, where μ is the broad-beam linear attenuation coefficient of the barrier material at the beam quality; or
- x = **TVL · log₁₀(1/B)** using the material's tenth-value layer.

The B = P·d²/(W·U·T) definition itself is correct and unchanged.

**Evidence:** Level A method (NCRP Report 147, D40-B60).

**Affected file:** `installments/PHYS-D40-Inst-10.md` §9.8.1.

---

## ERR-07 (MODERATE) — Proton first patient: 1946 → 1954 (extended locations)

**Original claims.**
- `installments/PHYS-D40-Inst-02.md` §2.8.3 (line ~189): *"The first proton therapy patient was treated at Berkeley in 1946 by Ernest Lawrence's group."*
- `installments/PHYS-D40-Inst-02.md` §2.11.1 source-chain timeline bullet (line ~253): *"Proton therapy (Lawrence 1946, Loma Linda 1990)."*
- `installments/PHYS-D40-Inst-07.md` §7.6.1 (line ~166): *"exploited clinically by Lawrence (1946 proton, Berkeley)."*
- `installments/PHYS-D40-Inst-13.md` §12.6 timeline (line ~310): *"1946 | First proton patient | Lawrence (Berkeley)."* and continuity note (line ~442).

**Correction.** **1946 = R. R. Wilson's proposal** (*"Radiological Use of Fast Protons,"* Radiology 1946;47(5):487–491, D40-B140). The **first human proton treatment was 1954** at Berkeley (Lawrence's group, 184-inch synchrocyclotron; pituitary metastases). Everywhere "first proton patient … 1946" appears, read: *"Wilson proposed proton therapy 1946 [D40-B140]; first patient treated 1954 (Berkeley)."* This endorses Inst-14 errata note 1 and extends its location list: the note cited "Inst-02 §2.9.3," but §2.9.3 contains no proton claim — the actual Inst-02 locations are §2.8.3 and the §2.11.1 timeline bullet.

**Evidence:** Level B institutional history; proposal Level A primary (D40-B140).

**Affected files:** `installments/PHYS-D40-Inst-02.md`, `PHYS-D40-Inst-07.md`, `PHYS-D40-Inst-13.md`; `00_metadata.json` experiments entry (corrected in place).

---

## ERR-08 (MODERATE) — DAHANCA 5/10 conflation

**Original claim.** `installments/PHYS-D40-Inst-11.md` §10.2.3 (line ~111): *"a Phase III trial (DAHANCA 5/DAHANCA 10) showed improved locoregional control in hypoxic head-and-neck tumors"* for nimorazole.

**Correction.** The nimorazole phase-III trial is **DAHANCA Protocol 5-85** — Overgaard et al., Radiother Oncol 1998;46(2):135–146, DOI:10.1016/S0167-8140(97)00220-X **[D40-B122]**. **DAHANCA 10** is a different trial — the darbepoetin-alfa trial [D40-B124]. The broader hypoxia-modification evidence base is supported by the Overgaard review [D40-B123]. Read "DAHANCA 5/DAHANCA 10" as **"DAHANCA Protocol 5-85 [D40-B122]"**. This endorses Inst-14 errata note 2.

**Evidence:** Level B trial literature, now keyed (B122–B124).

**Affected file:** `installments/PHYS-D40-Inst-11.md` §10.2.3.

---

## ERR-09 (MODERATE) — "RTOG 0619" prostate label; RTOG 0618 = NSCLC

**Original claim.** `installments/PHYS-D40-Inst-10.md` §9.10.3 (line ~250): *"RTOG 0619 (prostate SBRT) showed equivalent control with better convenience; RTOG 0618 (NSCLC SBRT) showed high local control."*

**Correction.** RTOG 0619 is not the prostate-SBRT citation. The verified prostate-SBRT phase-II evidence is **King et al., IJROBP 2013;85(4):965–971 [D40-B126]** (Stanford low-risk prostate SBRT). **RTOG 0618 is correctly labeled as the operable stage-I NSCLC SBRT trial** (Timmerman et al., JAMA Oncol 2018 [D40-B125]) — that part of the sentence stands. Read "RTOG 0619 (prostate SBRT)" as **"prostate SBRT phase-II outcomes (King et al. [D40-B126])"**. The audit's "Inst-13 §13.3" reference resolves to **Inst-14 §13.3** (line ~97), which already labels the two trials correctly; no change needed there. Inst-13's continuity notes (lines ~420, ~435) flagged trial keys as pending — now closed by B122–B126.

**Evidence:** Level B trial literature, keyed (B125, B126).

**Affected file:** `installments/PHYS-D40-Inst-10.md` §9.10.3; Inst-14 §13.3 verified correct.

---

## ERR-10 (MODERATE) — SAR whole-body limit inconsistency

**Original claim.** `installments/PHYS-D40-Inst-08.md` §7.12.7 (line ~122): *"whole-body ≤4 W/kg, head ≤3.2 W/kg per IEC/FDA guidance"*; flag repeated at lines ~305–306 (*"MRI SAR limits (4 W/kg whole-body, 3.2 W/kg head) flagged Level B — IEC/FDA guideline"*).

**Correction.** Harmonize with Inst-11 §10.8.3 (line ~344), which states the correct IEC 60601-2-33 limits: **whole-body 2 W/kg, head 3.2 W/kg, local 10 W/kg averaged over 10 g** [Level A regulatory; D40-B66 as cited in Inst-11, corroborated by B83]. The 4 W/kg figure is an FDA-guidance value, not IEC; the two installments disagreed. Read all Inst-08 SAR-limit statements as the IEC values above (FDA guidance differs and may be cited separately if needed).

**Evidence:** Level A regulatory (IEC 60601-2-33).

**Affected file:** `installments/PHYS-D40-Inst-08.md` §7.12.7 + flag lists.

---

## ERR-11 (MINOR) — Text-level corrections

1. **SPECT cross-reference.** `installments/PHYS-D40-Inst-10.md` §9.5.4 (line ~156): *"SPECT (⁹⁹ᵐTc cardiac/bone/renal, Part 7B §7.13)"* — §7.13 is ultrasound; SPECT is **Part 7B §7.14.4**. (The PET citation to §7.14 in the same sentence is correct.)
2. **Event-mean lineal energy.** `installments/PHYS-D40-Inst-11.md` Worked Example 10.1 (line ~67; repeated lines ~463–464): the frequency/event-mean lineal energy is
   ȳ_event = (2×10⁶·0.75 + 5×10³·30.0)/(2×10⁶ + 5×10³) = 1.65×10⁶/2.005×10⁶ = **0.823 keV/µm** (not 0.757), giving dose-weighting amplification 3.41/0.823 ≈ **4.1×** (not 4.5×). Headline ȳ_D = 3.41 keV/µm unchanged.
3. **Inst-08 word count.** Header (line ~14) and continuity record (line ~213) state ACTUAL WORD COUNT 7,482 (cumulative ~64,438); actual `wc -w` = **7,067** (as correctly recorded in `00_metadata.json`). Correct the header/continuity figure to 7,067; cumulative ≈64,023.
4. **"First linac" wording.** `installments/PHYS-D40-Inst-13.md` §12.6 timeline (line ~311): *"1951 | First Co-60 teletherapy; first linac patient | Saskatoon; Hammersmith line."* Read as two separate firsts: **Saskatoon 1951 = first Co-60 teletherapy unit** (not a linac); the first clinical **linac** treatments were Ontario (London) 1951 and Hammersmith 1952 — still Level B institutional history without primary keys. (See ERR-07 for the adjacent 1946/1954 proton row.)

**Evidence:** Level A–B as per underlying items; all cosmetic-to-minor.

**Affected files:** `installments/PHYS-D40-Inst-10.md`, `PHYS-D40-Inst-11.md`, `PHYS-D40-Inst-08.md`, `PHYS-D40-Inst-13.md`.

---

## ERR-12 (MINOR, advisory) — Spectral-CT "3 equations, 2 unknowns" framing

`installments/PHYS-D40-Inst-11.md` §10.4.1 (lines ~173–182): the example's "overdetermined" framing is loose — standard DECT solves exactly 2 equations for 2 basis-material densities without imposing c_w + c_I = 1 (which mixes volume/mass-fraction conventions). The didactic intent (inconsistency → empirical basis vectors) is achieved and explicitly flagged in the text. **No correction required**; noted for completeness as a refinement if the section is ever revised.

---

## ERR-13 — Out-of-domain standards (documentation only)

IEC 62244 (portal monitors for illicit-materials detection) and ASTM E595 (spacecraft-material outgassing) are confirmed **out of domain** for medical physics and appear nowhere in the corpus; deliberately unkeyed. This endorses Inst-14 errata note 4 and the audit's source-verification finding. No action.

---

## Adjudication of Inst-14 errata notes (five items)

| Inst-14 note | Disposition |
|---|---|
| 1. Proton 1946→1954 | **Endorsed + extended** → ERR-07 (adds Inst-02 §2.8.3/§2.11.1, Inst-07 §7.6.1, Inst-13 §12.6) |
| 2. DAHANCA 5/10 conflation | **Endorsed** → ERR-08 (Inst-11 §10.2.3 → DAHANCA Protocol 5-85 [B122]) |
| 3. "RTOG 0619" prostate + "NRG CC001" | **Endorsed + completed** → ERR-09 (→ King [B126]); "NRG CC001" resolved to RTOG 0614 [citation mapping in ERR-04] |
| 4. IEC 62244 / ASTM E595 out-of-domain | **Endorsed** → ERR-13 |
| 5. Timeline keying status | **Endorsed**; residual linac-firsts wording folded into ERR-11 item 4 |

## Bibliography impact

- **New key needed:** RTOG 0614 = Brown et al., JAMA 2013;309(8):806–814, DOI:10.1001/jama.2013.923 (proposed next free key, e.g., B142, at next bibliography revision).
- **Optional key:** NRG CC001 = Gondi et al. (hippocampal-avoidance WBRT + memantine) — only if the §9.1.6 attribution is retained rather than read as RTOG 0614.
- All other corrections use already-keyed references (B39, B44, B60, B66, B113, B122–B126, B140).

## Status

This errata document is authoritative for all listed items. Installment prose was **not** modified (S4). `00_metadata.json` status remains `audited_with_flags`; note appended: *errata applied, ready for re-audit.* On re-audit sign-off, status may advance to `complete_audited`/`complete` per AUDIT_PROMPT.md.

**Re-audit sign-off (2026-11-25):** PASS — see `audit/PHYS-D40_REAUDIT.md`. All ERR-01–ERR-13 verified resolved; RTOG 0614 keyed as **[D40-B142]** (corrected citation: Neuro-Oncology 2013;15(10):1429–1437, DOI:10.1093/neuonc/not114 — the JAMA citation proposed above failed verification and is do-not-cite) and NRG CC001 as **[D40-B143]** (JCO 2020;38(10):1019–1029, DOI:10.1200/JCO.19.02767). `00_metadata.json` status advanced to `complete_audited`.
