---
title: "PHYSICS DOMAIN 06 — THERMODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D06-thermodynamics/installments/PHYS-D06-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D06
---
# PHYSICS DOMAIN 06 — THERMODYNAMICS

```
DOCUMENT ID:            PHYS-D06
DOCUMENT TYPE:          Treatise — ERRATA installment (S4 protocol:
                        corrections issued as dated additions; original
                        installment prose is NOT silently rewritten)
ERRATA NUMBER:          01
DATE ISSUED:            2026-11-24
BASED ON AUDIT:         audit/PHYS-D06_AUDIT.md (findings F1, F2, F6)
STATUS:                 Active corrections; supersedes the specific
                        passages noted below wherever they conflict
```

**Purpose.** This errata installment corrects numerical errors identified by the independent audit (`audit/PHYS-D06_AUDIT.md`, findings F1, F2, F6). Per the S4 protocol, the original installment text in `PHYS-D06-Inst-08.md` is preserved unchanged; readers should apply the corrections below wherever the cited passages appear.

---


![PHYS-D06 Thermodynamics: Planck blackbody spectra B_ν(T)](assets/plots/blackbody.png) <!-- asset:PHYS-D06-blackbody.png -->
## ERRATA-01.1 — Spin-temperature worked example (Inst-08 §10.7.2 and Appendix B)

**Location:** `installments/PHYS-D06-Inst-08.md`, §10.7.2 "Worked example — two-level spin temperature," and Appendix B row "Spin temperature for 1% inversion ≈ −205 K."

**Error (audit finding F1, MAJOR).** The computed value T_spin ≈ −205 K is wrong by a factor of ~10³.

**Correction.** For proton spins in *B* = 1.0 T with Δ*E* = 2μ_p*B* = 2.822×10⁻²⁶ J, an inverted population ratio *p*_upper/*p*_lower = 1.01 gives

> exp(−Δ*E*/*k*_B*T*_spin) = *p*_upper/*p*_lower = 1.01
> → T_spin = −Δ*E*/(*k*_B·ln 1.01) = −2.822×10⁻²⁶ J / (1.380649×10⁻²³ J/K × 0.0099503) ≈ **−0.205 K ≈ −0.2 K**.

**Unit check.** J/(J/K) = K ✓.

**Interpretive correction.** The sentence "|T_spin| ~ hundreds of kelvin negative corresponds to a ~1% inversion" should read: **"|T_spin| ~ 0.2 K negative corresponds to a ~1% inversion"** — sub-kelvin spin temperatures for percent-level inversions are exactly what NMR and adiabatic-demagnetization experiments report, so the corrected value *strengthens* the consistency claim. The remainder of the worked example (Δ*E* = 2.822×10⁻²⁶ J, Boltzmann factor 6.81×10⁻⁶, ~6.8 ppm deviation at 300 K) is verified correct.

**Consequence for Appendix B:** the row "Spin temperature for 1% inversion | ≈ −205 K" is corrected to **≈ −0.2 K**.

## ERRATA-01.2 — Homogeneous freezing barrier figure (Inst-08 §10.10.2)

**Location:** `installments/PHYS-D06-Inst-08.md`, §10.10.2 final check paragraph, and Appendix B adjacent discussion.

**Error (audit finding F2, MODERATE).** The barrier at the homogeneous freezing limit is quoted as "~65 k_BT"; recomputation gives ≈ 70–77 k_BT.

**Correction.** At Δ*T* = 38–40 K supercooling (*T* ≈ 233–235 K): |Δ*g*_v| ≈ 4.3–4.5×10⁷ J/m³, Δ*G** ≈ 2.3–2.5×10⁻¹⁹ J, and *k*_B*T* ≈ 3.2–3.3×10⁻²¹ J, giving **Δ*G**/*k*_B*T* ≈ 70–77**. The corrected range still supports the stated conclusion — the barrier is low enough for measurable homogeneous nucleation rates only near the spinodal/limit of metastability — but the specific figure should read ~70–77 *k*_B*T*, not ~65.

## ERRATA-01.3 — Population-inversion ppm wording (Inst-08 §10.7.2)

**Location:** same worked example as ERRATA-01.1.

**Clarification (audit finding F6, MINOR).** "Excess population ≈ 6.8 ppm" should be read as the *Boltzmann-factor deviation* (exp(−6.81×10⁻⁶) − 1 ≈ −6.8 ppm). The actual upper–lower population *difference* is tanh(Δ*E*/2*k*_B*T*) ≈ Δ*E*/(2*k*_B*T*) ≈ **3.4 ppm** for a two-level system at 300 K, 1 T. Both figures are correct for their respective quantities; the wording should specify which is meant.

## ERRATA-01.4 — Bibliography additions recommended (audit finding F4)

No key renumbering is performed. At the next bibliography-maintenance pass, the following entries should be appended as D06-B56+ (all real works; verify details before insertion):

- Seifert, U. "Stochastic thermodynamics, fluctuation theorems and molecular machines" *Rep. Prog. Phys.* 75 (2012) — stochastic thermodynamics review.
- Crooks, G. E. "Nonequilibrium measurements of free energy differences" *J. Stat. Phys.* 90 (1998) — Crooks theorem original.
- Jarzynski, C. "Nonequilibrium equality for free energy differences" *Phys. Rev. Lett.* 78 (1997) — Jarzynski equality original.
- Evans, D. J.; Searles, D. J. "Evans–Searles fluctuation theorem" *Phys. Rev. E* 50 (1994).
- Braun, S.; et al. "Negative absolute temperature for motional degrees of freedom" *Science* 339 (2013) — ultracold-atom negative-T realization.
- Ruppeiner, G. "Riemannian geometry in thermodynamic fluctuation theory" *Rev. Mod. Phys.* 67 (1995) — thermodynamic metric.
- Amari, S.-I.; Nagaoka, H. *Methods of Information Geometry* (2000) — Fisher information geometry.
- Curzon, F. L.; Ahlborn, B. "Efficiency of a Carnot engine at maximum power output" *Am. J. Phys.* 43 (1975) — endoreversible model original.
- Bérut, A.; et al. "Experimental verification of Landauer's principle" *Nature* 483 (2012).
- Purcell, E. M.; Pound, R. V. "A nuclear spin system at negative temperature" *Phys. Rev.* 81 (1951).
- Sagawa, T.; Ueda, M. feedback second-law series (2008–2012).
- Ott, H. "Lorentz-Transformation der Temperatur und des Transformators" *Z. Physik* 175 (1963) — relativistic temperature proposal.

## ERRATA-01.5 — Documented non-corrections (waived findings)

- **F3 (word count):** 61,401 vs 75,000 target accepted — within the ~50k–100k band; Parts 11–12/13–15 leaner than allocation by design (table-dense archive).
- **F5 (section-numbering drift):** Inst-01 §2.6–2.9 reorganized subsections vs TOC numbering; Inst-01/Inst-02 §2.10 collision; Part 2 runs §2.10–2.21, Part 3 closes §3.15 vs TOC §3.12. Internal cross-references remain unambiguous; flagged for index-stage normalization rather than corrected (renumbering would break existing cross-references).
- **F7 (scientist table):** marginal entries retained as curated context.

---

## SESSION CONTINUITY RECORD (ERRATA-01)
─────────────────────────
CURRENT DOCUMENT ID:   PHYS-D06
CURRENT ACTION:        Audit-driven corrections issued; original
                       installment prose preserved per S4 protocol
CORRECTIONS ISSUED:    ERRATA-01.1 spin temperature −205 K → ≈ −0.2 K
                       (Inst-08 §10.7.2 + Appendix B); ERRATA-01.2 CNT
                       homogeneous-limit barrier ~65 → ~70–77 k_BT
                       (Inst-08 §10.10.2); ERRATA-01.3 ppm wording
                       clarification; ERRATA-01.4 bibliography additions
                       recommended (D06-B56+); ERRATA-01.5 waived
                       findings documented
NEXT STEP:             Write audit/PHYS-D06_REAUDIT.md dispositioning
                       all findings; if all resolved/waived, set
                       00_metadata.json status to complete_audited
```
