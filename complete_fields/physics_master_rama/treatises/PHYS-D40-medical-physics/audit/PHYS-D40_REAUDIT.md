---
title: "PHYS-D40 — RE-AUDIT (ERRATA CLOSURE)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/audit/PHYS-D40_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-25
---
# PHYS-D40 — RE-AUDIT (ERRATA CLOSURE)

*Re-audit date: 2026-11-25 · Scope: `installments/PHYS-D40-ERRATA-01.md` (ERR-01–ERR-13 + Inst-14 adjudication table), `plan/BIBLIOGRAPHY.md` keying for the RTOG 0614 citation-mapping request.*

**Verdict up front: PASS — all 13 errata items verified correctly dispositioned; the missing bibliography keys are now appended (B142 = RTOG 0614, B143 = NRG CC001). One citation-string correction was required during keying (see below). Recommend `status → complete_audited`.**

---

## 1. ERR-04 keying — RTOG 0614 / NRG CC001

- **Verification result:** the ERR-04 "citation mapping" string — *JAMA 2013;309(8):806–814, DOI:10.1001/jama.2013.923* — **failed verification**. The DOI returns no record; JAMA 309(8) (Feb 2013) contains no such article. The actual RTOG 0614 primary publication is **Brown PD, Pugh S, Laack NN, et al., Neuro-Oncology 2013;15(10):1429–1437, DOI:10.1093/neuonc/not114** (PMID 23956241; PMCID PMC3779047) — verified via PMC/PubMed.
- **Appended keys:** **B142** = RTOG 0614 memantine trial (corrected citation above); **B143** = NRG CC001 (Brown PD, Gondi V, Pugh SL, et al., JCO 2020;38(10):1019–1029, DOI:10.1200/JCO.19.02767, PMID 32058845) — the trial that literally matches Inst-10 §9.1.6's "hippocampal avoidance plus memantine" description (adj. HR 0.74, P=.02).
- **Disposition:** ERR-04's conservative "read every 'NRG CC001' as RTOG 0614" stands and is now fully keyed at **[D40-B142]**; if §9.1.6 is ever revised to keep the hippocampal-avoidance attribution, **[D40-B143]** is available. The "NRG CC001" unverified flag (BIBLIOGRAPHY verification record, Inst-14 §14.6, metadata known_limitations) is **closed**. The JAMA string is recorded **do-not-cite** in BIBLIOGRAPHY.md.
- Note: errata's outcome-nuance caveat is confirmed by the source — RTOG 0614 primary endpoint (delayed recall at 24 wk) did not reach significance (P=.059); time-to-cognitive-decline HR 0.78 (P=.01) was the positive result. Level-B tagging with qualification is correct.

## 2. Re-verification of ERR-01–ERR-13 dispositions

| Erratum | Re-audit check | Verdict |
|---|---|---|
| ERR-01 (TG-43 G_L) | Recomputed: G_L=β/(L·r·sinθ), β=2·atan(L/2r), L=0.35 cm → G(1)=0.9900, G(2)=0.2494, ratio **0.2519**; Ḋ=44,400×0.2519×0.990=11,072 cGy/h = **110.7 Gy/h ≈1.84–1.85 Gy/min**; 300 s dwell ≈ **9.23 Gy**. Matches errata values (audit had rounded 110.9). Formula claim verified against TG-43U1 formalism (D40-B44). Old bracketed form confirmed non-TG-43 off-axis. | **RESOLVED** |
| ERR-02 (TG-51 depth + P_ion) | d_ref=10 cm correction consistent with §8.4.1 and TG-51 (B39). P_ion=(2−1)/(2−1.018)=1/0.982=**1.0183**; M=19.850×1.00691×1.01833×0.997=20.292 nC → D=20.292×5.02×0.990=**100.85 cGy** — unchanged, consistent. Sign-convention flag resolved. | **RESOLVED** |
| ERR-03 (FDG dose) | 370 MBq × 0.019 mSv/MBq = **7.03 mSv ≈7 mSv**; PET/CT total ≈14 mSv (CT leg 800×0.015=12 mSv unaffected). Arithmetic verified. | **RESOLVED** |
| ERR-04 (trial attribution) | See §1. Citation keying corrected (Neuro-Oncology, not JAMA); both candidate trials now keyed B142/B143. | **RESOLVED** |
| ERR-05 (BNCT kinematics) | Q≈2.79 MeV: dominant branch α 1.78 + ⁷Li 1.01 = 2.79 ✓; minor branch α 1.47 + ⁷Li* 0.84 + γ 0.48 = 2.79 ✓; ~94% dominant-branch share consistent with ~93.7/6.1 split (remainder = negligible branches). Original 2.3/1.47 pair correctly identified as kinematically impossible (sum > Q). | **RESOLVED** |
| ERR-06 (NCRP 147) | x = ln(1/B)/μ = −ln(B)/μ = TVL·log₁₀(1/B) — algebra verified (TVL=ln10/μ ⇒ TVL·log₁₀(1/B)=ln(1/B)/μ). Original form confirmed to give negative thickness. B = P·d²/(WUT) unchanged. | **RESOLVED** |
| ERR-07 (proton 1946→1954) | Wilson 1946 = proposal [B140 verified]; first patient 1954 Berkeley — standard institutional history, Level B. All four listed locations (Inst-02 §2.8.3, §2.11.1; Inst-07 §7.6.1; Inst-13 §12.6) covered; the errata's correction of Inst-14's mis-cited §2.9.3 location is accurate (§2.9.3 contains no proton claim — spot-checked). | **RESOLVED** |
| ERR-08 (DAHANCA) | Nimorazole phase III = DAHANCA Protocol 5-85 [B122, Overgaard 1998, verified in first audit]; DAHANCA 10 = darbepoetin [B124] — distinct trial confirmed. | **RESOLVED** |
| ERR-09 (RTOG labels) | RTOG 0618 = NSCLC SBRT (B125, verified); prostate SBRT = King et al. [B126, verified]. "RTOG 0619" label confirmed non-standard. | **RESOLVED** |
| ERR-10 (SAR) | IEC 60601-2-33 limits whole-body 2 W/kg, head 3.2 W/kg, local 10 W/kg/10 g — consistent with Inst-11 §10.8.3 [B66]; 4 W/kg is the FDA-guidance figure. Harmonization correct. | **RESOLVED** |
| ERR-11 (minors) | (1) SPECT §7.13→§7.14.4 — §7.13 is ultrasound, §7.14.4 is SPECT, confirmed in sections_completed. (2) Event-mean ȳ=0.823 keV/µm, amplification 3.41/0.823=**4.14×** — recomputed, matches errata (0.757/4.5× was wrong). (3) Inst-08 word count 7,067 matches `wc -w` recorded in metadata. (4) "first linac" wording fix is accurate (Saskatoon 1951 = Co-60; Ontario/Hammersmith = linac firsts). | **RESOLVED** |
| ERR-12 (spectral-CT advisory) | No correction required; framing is loose but flagged in-text. Accepted as advisory. | **CLOSED (advisory)** |
| ERR-13 (out-of-domain standards) | IEC 62244 / ASTM E595 confirmed out-of-domain, deliberately unkeyed. | **CLOSED** |

Inst-14 errata-note adjudication table (5 rows) re-checked: all dispositions consistent with the above; no orphaned items.

## 3. Residual flags after re-audit

- **Bourhis "transient oxygen depletion" mechanism paper** — still unverified, retained as flagged Level-B/C literature claim (not an erratum item; acceptable).
- **Linac firsts (Ontario 1951, Hammersmith 1952) and Loma Linda proton 1990** — remain Level-B institutional history without primary keys; documented and acceptable per keying protocol.
- **JAMA citation string** — recorded do-not-cite; superseded by B142.

No CRITICAL, MAJOR, or MODERATE issues remain open. Per `standards/AUDIT_PROMPT.md` ("update status to `complete_audited` only when CRITICAL and MAJOR issues are resolved or explicitly waived"), all are resolved.

## 4. Verdict

**APPROVED — `00_metadata.json` status promoted to `complete_audited`.** ERR-01–ERR-13 all verified; bibliography extended to B143; installment prose intentionally unmodified per S4 (ERRATA-01 is the authoritative correction layer).
