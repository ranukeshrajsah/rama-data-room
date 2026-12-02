---
title: "PHYS-D40 — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/audit/PHYS-D40_AUDIT.md
document_type: meta
last_reviewed: 2026-11-25
verdict_up_front: "The treatise is scientifically strong — physically correct formalism throughout, consistent Level A–E evidence tagging, and worked examples that are overwhelmingly arithmetically correct. **No CRITICAL errors found.** Three MAJOR issues (a wrong TG-43 geometry-function formula in a flagship worked example, a TG-51 depth-protocol error in a flagship worked example, and a ~2.7× arithmetic error in the effective-dose comparison example) plus one cluster of MODERATE issues require correction before "
---
# PHYS-D40 — INDEPENDENT SCIENTIFIC AUDIT

*Audit date: 2026-11-25 · Auditor: independent pass per `standards/AUDIT_PROMPT.md` (S4) · Scope: all 14 installments (108,063 words), `plan/` files, `00_metadata.json`, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`, and `plan/BIBLIOGRAPHY.md` B01–B141.*

**Verdict up front:** The treatise is scientifically strong — physically correct formalism throughout, consistent Level A–E evidence tagging, and worked examples that are overwhelmingly arithmetically correct. **No CRITICAL errors found.** Three MAJOR issues (a wrong TG-43 geometry-function formula in a flagship worked example, a TG-51 depth-protocol error in a flagship worked example, and a ~2.7× arithmetic error in the effective-dose comparison example) plus one cluster of MODERATE issues require correction before `complete_audited` status is defensible. Status recommendation: **audited_with_flags** pending errata application.

---

## A. Scientific accuracy report

### Verified correct (spot-check results)

| Location | Check | Result |
|---|---|---|
| Inst-07 Ex. 7.1 | S_K=40,000 U × Λ=1.11 cGy·U⁻¹·h⁻¹ → 44,400 cGy/h = 444 Gy/h; unit chain U·Λ→cGy/h | **PASS** |
| Inst-07 Ex. 7.2 | Mayneord SSD factor (101.5/121.5)²·(130/110)² = 0.6979×1.3967 = 0.975 | **PASS** |
| Inst-07 Ex. 7.3 | 5×10 Gy SBRT: BED_t=100 Gy₁₀→EQD2 83.3; BED_l=216.7→130.0; conventional 60/60; α/β=4 sensitivity → 116.7 | **PASS** |
| Inst-08 Ex. 7.4 | R=((1.70−1.38)/(1.70+1.38))²=0.0108 ≈1.1%; bone R≈40% consistent | **PASS** |
| Inst-08 Ex. 7.5 | e^(−0.0966·15)=0.235; squared coincidence survival=5.5% | **PASS** |
| Inst-09 Ex. 8.2 | Nine-component uncertainty quadrature: Σu²=0.5475 → u_c=0.740%, U(k=2)=1.48% | **PASS** |
| Inst-09 Ex. 8.1 (numerics) | P_tp=1.00691, P_ion≈1.0183, P_hum=0.997 → M=20.292 nC × 5.02 cGy/nC × 0.990 k_Q = **100.85 cGy ≈ 1.0085 Gy** | **PASS numerically** (but see A-2 for protocol error) |
| Inst-10 Ex. 9.2 | 54 Gy/3×18: BED_t=151.2→EQD2 126.0; BED_l=378→226.8; BED ratio 132/300=0.72 vs 72/100=0.44 | **PASS** |
| Inst-11 Ex. 10.1 | l̄=2d/3=0.667 µm; ȳ_e=0.75, ȳ_α=30.0 keV/µm; dose fractions 90.9/9.1%; **ȳ_D=3.41 keV/µm** | **PASS headline** (supporting figure wrong — see M-4) |
| Inst-11 Ex. 10.2 | c_I=(1.80−0.206)/(2.50−0.206)=0.695; high-energy check 0.428≠1.20 flagged as inconsistent **by design** — reads exactly as intended (methodology + phantom-calibration caveat) | **PASS** |
| Inst-12 Ex. 11.1 (CT leg) | 800 mGy·cm × 0.015 = 12 mSv | **PASS** |
| Inst-01 Ex. 2.1 | Ra-226 1 g → 3.66×10¹⁰ Bq ≈ 0.99 Ci | **PASS** |
| Inst-02 Ex. 2.2 | Co-60 1 g → 4.25×10¹³ Bq ≈ 1150 Ci; 1000 Ci ≈ 0.87 g | **PASS** |
| Inst-03 Ex. 3.1–3.2 | 1 R → 8.77 mGy air kerma; mixed-field H_lung=10.5 Sv | **PASS** |
| Inst-04 Ex. 4.1–4.3 | μ=0.063 cm⁻¹, TVL=36.6 cm, T(20)=0.284; 740→46.5 MBq; Poisson σ=500/50 | **PASS** |
| Inst-05 Ex. 5.1–5.4 | μ_en conversion 2.9 mGy/J·m⁻²; k_Q dose 9.90 cGy; Doppler 1.56 kHz, Nyquist 1.28 m/s, rib R=39.4%; LQ 30×2 vs 5×12 BED/EQD2 all values | **PASS** |
| Inst-06 Ex. 6.1–6.2 | Highland θ₀=0.135 rad≈7.7°; NEQ=4.5×10⁵ mm⁻², σ_quantum=1.49×10⁻³, d′=2.0 | **PASS** |

All worked examples carry unit checks and Level tags; dimensional consistency is good throughout. The corpus's characteristic strength — honest Level A–E labeling of Level-B clinical constants and Level-C/D contested biology — is consistent and credible.

### Issues found

**A-1 (MAJOR) — Inst-10 §9.2.1, Worked Example 9.1: TG-43 geometry function is wrong.** The example states *"geometry function for line source G_L(r,θ) = [r² − (L²/4)sin²θ]⁻¹"* and evaluates it at θ=90°, giving ratio G(2 cm)/G(1 cm) = 0.2443 → Ḋ ≈ 107.4 Gy/h and 8.95 Gy/300 s. This is **not the TG-43 geometry function**. TG-43 defines G_L(r,θ) = β/(L·r·sinθ) for θ≠0 (β = subtended angle), and the [r²−L²/4]⁻¹ form applies **only at θ=0** (on the source axis). On the transverse plane the correct evaluation gives β=2·atan(L/2r): G(1)=0.988, G(2)=0.249, ratio ≈ **0.252** → Ḋ ≈ **110.9 Gy/h**, ~9.2 Gy per 300 s dwell. Error ~3% in dose rate. *Significance:* the flagship brachytherapy worked example teaches a non-existent formula; the inverse-square conclusion is unaffected. *Correction:* replace the formula with G_L(r,θ)=β/(L·r·sinθ) for θ≠0 (or state the point-source/line-source approximation properly), recompute ratio (≈0.252) and results (≈110.9 Gy/h; ≈9.2 Gy/300 s), or explicitly mark the simplified form as an approximation with quantified error. Verification source: TG-43U1/TG-43 report (D40-B44) definition of G_L.

**A-2 (MAJOR) — Inst-09 §8.4, Worked Example 8.1: TG-51 measured at the wrong depth.** The example says the Farmer chamber "is used at d_max = 1.5 cm in water" for a 6 MV photon beam. TG-51 specifies the photon reference depth **d_ref = 10 cm** in water (SSD=100 cm, 10×10 cm²); the installment's own §8.4.1 states this correctly ("measure charge at d_ref = 10 cm"). The example contradicts the protocol it claims to execute. Additionally the P_ion derivation is written as an extended sign-confusion digression ("P_ion = (1−2)/(1.018−1) = −55.6 … the correct signed formula …") before landing on the correct two-voltage value ≈1.0183 — numerically right but pedagogically confusing. *Significance:* flagship dosimetry example teaches a protocol error; a reader could conclude TG-51 permits d_max measurements. *Correction:* change measurement depth to 10 cm (d_ref per TG-51), restate P_ion cleanly as P_ion=(V_H/V_L − 1)/(V_H/V_L − M_H/M_L) = 1/0.982 ≈ 1.0183, and keep the arithmetic (result stays ≈100.85 cGy only if M_raw is interpreted as the charge at 10 cm). Verification source: TG-51 report (D40-B39).

**A-3 (MAJOR) — Inst-12 §11.1.1, Worked Example 11.1: FDG effective-dose arithmetic.** The example computes: CT ≈12 mSv; FDG-PET/CT "administered activity ≈370 MBq … effective dose from the radiotracer ≈ 19 mSv (≈0.019 mSv/MBq)". But 370 MBq × 0.019 mSv/MBq = **7.0 mSv**, not 19 mSv; 19 mSv would correspond to ~1 GBq administered activity. The stated total "≈26 mSv" should be ≈7 (FDG) + ~7 (CT) ≈ **14 mSv**. *Significance:* the example's point — that effective dose is a population construct, not individual risk — survives, but the headline numbers are wrong by ~2× and the text is internally inconsistent (coefficient and activity given correctly, product wrong). *Correction:* change tracer dose to ≈7 mSv and PET/CT total to ≈14 mSv. Verification source: ICRP 128 dose coefficients (via D40-B113).

**A-4 (MODERATE cluster) — BNCT reaction kinematics stated incorrectly in three places.** Inst-12 §11.4.5: "2.3 MeV α particle and 1.47 MeV ⁷Li ion"; Inst-13 §12.4.2: "¹⁰B α (2.3 MeV) … CSDA range ~9 µm; ¹⁰B ⁷Li (1.47 MeV) ~5 µm"; Inst-13 §12.5.2: "BNCT products 2.34 MeV α; 1.47 MeV ⁷Li". The ¹⁰B(n,α)⁷Li reaction has Q≈2.79 MeV: dominant branch (93.7%) gives **α 1.78 MeV + ⁷Li 1.01 MeV**; minor branch (6.1%) gives α 1.47 MeV + ⁷Li* 0.84 MeV + 0.48 MeV γ. The stated energies are wrong (1.47 MeV is a *minor-branch α* energy, not the ⁷Li energy; no 2.3/2.34 MeV α exists), and the pair sums exceed Q. The quoted combined range (~5–9 µm) is correct. *Correction:* state the two branches correctly or use the dominant-branch values. Verification source: NNDC/ICRP reaction data; IAEA BNCT reviews.

**A-5 (MODERATE) — Inst-10 §9.8.1: NCRP 147 barrier-thickness equation has a sign/factor error.** Text gives x = ln(B)/[ln(10)·(μ/ρ·ρ)] with B = P·d²/(W·U·T) the required transmission factor (<1). As written, ln(B)<0 yields negative thickness, and the ln(10) factor is misplaced: correct form is x = ln(1/B)/(μ_en) = −ln(B)/μ_en (or equivalently TVL·log10(1/B)). *Correction:* fix sign and remove the erroneous ln(10) denominator (or express via TVL). Verification source: NCRP Report 147 (D40-B60).

**A-6 (MODERATE) — Proton-therapy first-patient date: two additional occurrences beyond the erratum's listed locations.** Inst-14 errata item 1 covers Inst-02 §2.9.3 and Inst-13 §12.6, but the error also appears at **Inst-02 §2.8.3** ("first proton therapy patient … 1946 by Ernest Lawrence's group") and in the §2.9-era timeline line (~line 253: "proton therapy (Lawrence 1946, Loma Linda 1990)"), and at **Inst-07 §7.6.1** ("exploited clinically by Lawrence (1946 proton, Berkeley)"). All should read 1954 for first patient / 1946 for Wilson's proposal [D40-B140]. *Endorse erratum 1 and extend its location list.*

**A-7 (MODERATE) — Inst-08 §7.12.7 vs Inst-11 §10.8.3: SAR whole-body limit inconsistency.** Inst-08 states "whole-body ≤4 W/kg … per IEC/FDA guidance"; Inst-11 correctly states IEC 60601-2-33 whole-body 2 W/kg. The 4 W/kg figure is the FDA value, not IEC; the two installments disagree. *Correction:* harmonize — IEC 2 W/kg whole-body, 3.2 W/kg head, 10 W/kg local (10 g); FDA guidance differs. Verification source: IEC 60601-2-33 [D40-B66].

**A-8 (MODERATE) — Inst-10 §9.5.4 cross-reference error.** "SPECT (⁹⁹ᵐTc cardiac/bone/renal, Part 7B §7.13)" — SPECT is §7.14.4; §7.13 is ultrasound. *Correction:* change to §7.14.4.

**A-9 (MINOR) — Inst-11 Ex. 10.1 supporting figure.** "The event-mean would be ~0.757 keV/µm — the dose weighting amplifies the rare heavy events by ~4.5×." Correct frequency-mean lineal energy = (2×10⁶·0.75 + 5×10³·30.0)/2.005×10⁶ = **0.823 keV/µm**, giving amplification 3.41/0.823 ≈ 4.1×, not 4.5×. Headline ȳ_D=3.41 unaffected.

**A-10 (MINOR) — Inst-08 header/metadata mismatch.** File header and continuity record state ACTUAL WORD COUNT 7,482 and cumulative ~64,438; `wc -w` gives **7,067** (as correctly recorded in `00_metadata.json`). Header figure is stale/wrong — cosmetic but should be corrected for internal consistency.

**A-11 (MINOR) — Inst-12 timeline (§12.6 in Inst-13) residual unkeyed institutional entries.** First clinical linac treatments (Ontario London 1951, Hammersmith 1952) and Loma Linda proton opening 1990 remain Level-B unkeyed — acceptable per the documented keying protocol, but the "first linac patient … Saskatoon; Hammersmith line" row is loosely worded (Saskatoon 1951 was the Co-60 unit, not a linac; Ontario/Hammersmith entries conflate modalities). Recommend wording fix when errata are applied.

**A-12 (MINOR) — Inst-11 §10.4.1 example formulation.** The "3 equations, 2 unknowns — overdetermined" framing is loose: standard DECT solves exactly 2 equations for 2 basis-material densities without imposing c_w+c_I=1 (which mixes volume/mass-fraction conventions). The example's didactic intent — inconsistency → empirical basis vectors — is achieved and explicitly flagged, so this is a refinement note only.

### Omission check vs TOC (all 14 parts)

All TOC sections §§1.1–14.6 are present per `00_metadata.json` sections_completed and verified in the installment structure (§§3.1–3.11, §4.1–4.11, …, §14.6 all accounted for). Coverage is complete; Parts 12–14 compression is documented in TOC_AND_ALLOCATION.md and continuity records, and is a budget decision, not a coverage gap. Glossary condensed to ~150 terms as documented (acceptable per compression note; the ~150-term claim is consistent with §12.1's six sub-blocks). No fundamental medical-physics topic is missing: production (tube/linac/brachy/hadron), transport, dosimetry chain, all major imaging modalities, therapy delivery modalities, QA, protection, advanced topics (microdosimetry, MIRD voxel, spectral/PCD CT, total-body PET, ML), comparative analysis, open problems, archive, synthesis, bibliography. Open problems are unusually well handled (§§11.3, 10.8, 13.5).

---

## B. Mathematical integrity report

- All displayed equations are dimensionally consistent and carry unit checks in worked examples.
- **B-1:** TG-43 geometry-function formula error (A-1) — the only incorrect displayed physics formula found in the corpus.
- **B-2:** NCRP 147 shielding equation sign/denominator error (A-5).
- **B-3:** Three arithmetic slips (Ex. 11.1 FDG product A-3; Ex. 10.1 event-mean A-9; stale word count A-10).
- No invalid derivations, no theory/observation confusion found. MC estimators, Fourier/k-space formalism, LQ algebra, uncertainty quadrature, Poisson statistics, stopping-power and attenuation laws all check out. The "3 equations/2 unknowns" spectral-CT framing is loose but flagged (A-12).

## C. Coverage and completeness report

Complete against the 14-part TOC. Compressed Parts 12–14 are transparently documented (metadata `parts_note`, TOC ACTUAL MAPPING, Inst-13/14 target-revision notes). Glossary ~150 terms as declared. No missing subdisciplines identified beyond the errata-level items below. Duplication is controlled; cross-referencing between installments is dense and accurate except A-8.

## D. Source verification report

All sampled B-keys resolve to `plan/BIBLIOGRAPHY.md` B01–B141. Verified the Part-14 keying block (B122–B141) directly:

- **B122 DAHANCA nimorazole:** Overgaard et al., Radiother Oncol 1998;46(2):135–146, DOI 10.1016/S0167-8140(97)00220-X — **correct** (the nimorazole phase-III is DAHANCA Protocol 5-85; "DAHANCA 5" alone is acceptable shorthand).
- **B124 DAHANCA 10:** Overgaard et al. 2018, darbepoetin-alfa — **correct**; errata item 2's correction (Inst-11 conflated "DAHANCA 5/DAHANCA 10" for nimorazole) is **valid and needed**: Inst-11 §10.2.3 says "a Phase III trial (DAHANCA 5/DAHANCA 10)" for nimorazole — DAHANCA 10 is the darbepoetin trial. Correct to "DAHANCA Protocol 5-85 [D40-B122]".
- **B125 RTOG 0618:** Timmerman et al., JAMA Oncol 2018;4(9):1263–1266, DOI 10.1001/jamaoncol.2018.1251 — **correct** (operable stage-I NSCLC SBRT). But Inst-13 §13.3 and Inst-10 §9.10.3 cite "RTOG 0618 two-year primary-tumor control ~92%" and list "RTOG 0618" among prostate-adjacent trials — RTOG 0618 is NSCLC, not prostate. Errata item 3 is **valid**: the prostate SBRT evidence is King et al. [D40-B126, IJROBP 2013;85(4):965–971] — verified.
- **B126 King et al. 2013 IJROBP** — verified correct.
- **B127 10 CFR 35** — e-CFR, §35.75 release criteria 0.07 mSv/h at 1 m — **correct** (current rev. retained).
- **B128–B131 AAPM Reports 96/83/116/204 = TG-23/66/116/204** — **correct** keying (Report 96=TG-23 CT dosimetry, Report 83=TG-66 CT simulator QA, Report 116=TG-116 exposure indicator, Report 204=SSDE). Note: B129 TG-66 is a CT-*simulator* QA report — relevant to §8.8 as cited.
- **B132 ICRP 139** (interventional radiology, Ann. ICRP 47(2) 2018) and **B133 ICRP 149** (brachytherapy, Ann. ICRP 50(3) 2021) — **correct**; the ICRP 139/149 clarification is genuinely closed (140=B59 radiopharmaceutical therapy).
- **B134 Co-60 retrospective** (Van Dyk/Battista/Almond, Med. Phys. Int. SI-04 2020) — plausible institutional-history key, Level B acceptable.
- **B135–B136 HIMAC** (Kanai et al. IJROBP 1999, DOI 10.1016/S0360-3016(98)00544-6; Mohamad/Makishima/Kamada Cancers 2018;10(3):66) — **correct**; first HIMAC carbon patient 24 June 1994 confirmed by B135 note.
- **B137 CyberKnife** (Cheng & Adler 2006) — Stanford prototype first patient June 1994 flagged Level B — acceptable.
- **B138–B139 10.5T MRI** (He et al. MRM 2020;84(1):289; Sadeghi-Tarakameh et al. MRM 2020;84(1):484) — **correct** (447 MHz, first in-vivo human 10.5T).
- **B140 Wilson 1946** (Radiology 1946;47(5):487–491) — **correct**; supports errata 1.
- **B141 ISO/IEC 17025:2017** — **correct**.
- **Unverified flags resolved/adjudicated:** "NRG CC001" — bibliography itself flags it unverified and identifies RTOG 0614 (Brown et al., JAMA 2013, memantine+WBRT, NRG/RTOG) as the verified trial. The corpus attribution "NRG CC001" is **not confirmed** — should be corrected to RTOG 0614 (or re-keyed). This is an **MAJOR** residual source issue since a named trial is cited as evidence. "RTOG 0619→King B126" — confirmed valid (0619 not a standard prostate SBRT citation; King 2013 is the right phase-II key). "Proton first patient 1946→1954" — confirmed correct (Lawrence's first patient 1954 at Berkeley 184-inch synchrocyclotron; Wilson 1946 was the proposal). Bourhis "transient oxygen depletion" mechanism paper remains unverified — acceptable as flagged.
- IEC 62244/ASTM E595 correctly identified out-of-domain and unkeyed — good audit hygiene.

Earlier-keyed B01–B121 were spot-checked against the keying protocol; no fabricated references detected. Citation-key coverage is essentially complete.

## E. Missing topics and sections

No missing TOC sections. Candidate depth notes (all MODERATE at most, none blocking):
1. No dedicated subsection on **ultrasound safety/output indices deep-dive** beyond MI/TI mention — adequate given scope.
2. **Grid therapy/LATTICE** and SFRT covered briefly — adequate.
3. **Ocular/skin radiation effects** — deterministic skin injury thresholds appear in §9.6.1 but no systematic deterministic-effects section; acceptable given scope compression elsewhere.
4. Patient-specific **genomic radiosensitivity** — mentioned in §10.8.4; adequate.
5. The compressed Part 12 archive omits ~150 glossary terms by design — acceptable.

## F. Recommended corrections (ERRATA)

Apply as dated correction notes/installment errata per S4 — do not silently edit:

| # | Severity | Item | Action |
|---|---|---|---|
| E1 | MAJOR | Inst-10 Ex. 9.1 TG-43 G_L formula + results | Correct formula to β/(L·r·sinθ); recompute ≈0.252 → ≈110.9 Gy/h, ≈9.2 Gy/300 s |
| E2 | MAJOR | Inst-09 Ex. 8.1 TG-51 depth | Change d_max=1.5 cm → d_ref=10 cm per §8.4.1; clean up P_ion presentation |
| E3 | MAJOR | Inst-12 Ex. 11.1 FDG dose | 19 mSv → ≈7 mSv; total ≈26 → ≈14 mSv |
| E4 | MAJOR | Inst-10 §9.10.3 "NRG CC001" | Replace with verified trial (RTOG 0614 memantine, Brown et al. JAMA 2013) or mark Level-C unverified |
| E5 | MODERATE | BNCT kinematics (Inst-12 §11.4.5, Inst-13 §12.4.2, §12.5.2) | Correct to α 1.78+⁷Li 1.01 MeV (94%) / α 1.47+⁷Li* 0.84+γ (6%) |
| E6 | MODERATE | Inst-10 §9.8.1 NCRP147 equation | Fix sign/log factor |
| E7 | MODERATE | Proton 1946→1954 | Extend errata-1 locations: Inst-02 §2.8.3, §2.9 timeline line ~253, Inst-07 §7.6.1 |
| E8 | MODERATE | DAHANCA 5/10 (Inst-11 §10.2.3) | → "DAHANCA Protocol 5-85 [B122]" |
| E9 | MODERATE | RTOG 0618 prostate label (Inst-13 §13.3, Inst-10 §9.10.3) | RTOG 0618 = NSCLC; prostate = King [B126] |
| E10 | MODERATE | SAR inconsistency Inst-08 §7.12.7 | IEC 2 W/kg whole-body (harmonize with Inst-11) |
| E11 | MINOR | Inst-10 §9.5.4 §7.13→§7.14.4; Inst-11 event-mean 0.823/4.1×; Inst-08 word-count header | Text corrections |
| E12 | MINOR | Inst-13 §12.6 "first linac" wording | Separate Saskatoon Co-60 (1951) from linac firsts (Ontario/Hammersmith 1951–52) |

## G. Final readiness assessment

**Status recommendation: `audited_with_flags`.**

Rationale: zero CRITICAL issues; physics formalism, unit consistency, evidence tagging, bibliography integrity, and coverage are all strong. However, four MAJOR items remain unresolved: three are self-contained arithmetic/formula errors in flagship worked examples (E1–E3) that can be corrected by dated errata without prose rewrites, and one is an unverified trial attribution (E4) needing a citation fix. Per AUDIT_PROMPT.md, `complete_audited` requires CRITICAL and MAJOR issues resolved or explicitly waived; these four should be resolved via an errata installment first, after which the status can move to `complete_audited`. The Inst-14 errata block (items 1–5) is endorsed with the location extensions and one addition (NRG CC001 → RTOG 0614) noted above.

*Word target note:* 108,063 words (~144% of 75k preferred, ~120% of 90k metadata target) — over target but consistently documented; not a scientific defect.
