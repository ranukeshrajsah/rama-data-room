---
title: "PHYS-D19 MOLECULAR PHYSICS — RE-AUDIT (POST-ERRATA)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/audit/PHYS-D19_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Auditor:** independent verification pass (AUDIT_PROMPT.md protocol) · **Scope:** disposition of `installments/PHYS-D19-ERRATA-01.md` (ERR-01…ERR-09) and `installments/PHYS-D19-GLOSSARY-ADD-01.md` against `audit/PHYS-D19_AUDIT.md`."
method: "every errata claim was re-derived or re-verified independently; affected installment passages were re-read to confirm originals were *not* silently edited (STANDARDS_ADDENDUM §S4 compliance) and that corrections are scientifically correct."
---
# PHYS-D19 MOLECULAR PHYSICS — RE-AUDIT (POST-ERRATA)

**Re-audit date:** 2026-11-24 · **Auditor:** independent verification pass (AUDIT_PROMPT.md protocol) · **Scope:** disposition of `installments/PHYS-D19-ERRATA-01.md` (ERR-01…ERR-09) and `installments/PHYS-D19-GLOSSARY-ADD-01.md` against `audit/PHYS-D19_AUDIT.md`.

**Method:** every errata claim was re-derived or re-verified independently; affected installment passages were re-read to confirm originals were *not* silently edited (STANDARDS_ADDENDUM §S4 compliance) and that corrections are scientifically correct.

---

## A. Per-erratum verification

### ERR-01 (MAJOR) — Benzene Hückel π eigenvalues — **VERIFIED, RESOLVED**

- Original error confirmed still present at `PHYS-D19-Inst-04.md` §5.4.3 (line 167): "benzene's six π levels at α ± β, ±√3β (doubly degenerate)" — correctly left unedited per §S4.
- Errata correction independently verified: for the 6-cycle Hückel matrix, ε_k = α + 2βcos(2πk/6), k = 0…5 → **α+2β, α+β (×2), α−β (×2), α−2β**. The corrected spectrum is the standard benzene result; the closed-shell-of-6 conclusion survives. Level A justified.
- The ±√3β values in the original text do not correspond to any standard ring spectrum — confirmed as a genuine (now corrected) mathematical error.

### ERR-02 (MODERATE) — NH₃ maser J=K label — **VERIFIED, RESOLVED**

- Original mislabel confirmed at `PHYS-D19-Inst-06.md` §7.3.5 (line 140): "the J = K = 1 inversion transition used by the ammonia maser" at 23.87 GHz.
- Correction verified: the canonical ammonia maser operates on the **J = K = 3** inversion doublet of the (v₂ = 1) level at **23.870 GHz** (Townes et al. [D19-B22]); J = K = 1 is a distinct nearby inversion line (~23.7 GHz). The worked-example arithmetic (0.79 cm⁻¹ → 23.7 GHz) was always correct; only the quantum-number attachment was wrong. Fig 7.1's "ν ≈ 23.87 GHz" is unaffected. Level A justified.

### ERR-03 (MODERATE) — para-H₂ symmetry labels — **VERIFIED, RESOLVED**

- Original error confirmed at `PHYS-D19-Inst-04.md` line 117: "para-H₂ has I=0, symmetric spin, and *even* J for the antisymmetric electronic ground state."
- Errata correction verified against the standard symmetry chain: X¹Σg⁺ electronic ground state is **symmetric** (+) under nuclear exchange; the I = 0 singlet (para) is **antisymmetric**; vibration (+) × rotation (−1)^J × spin must give total antisymmetric for two spin-½ fermions ⇒ even J ↔ para, odd J ↔ ortho, 3:1 statistical ratio. Internally consistent with Inst-03 §4.2.1. Level A justified.

### ERR-04 (MODERATE) — Einstein-A prefactor — **VERIFIED, RESOLVED**

- Original prefactor confirmed at `PHYS-D19-Inst-04.md` §5.6.1 (line 205): "A_{ul}[s⁻¹] = 2.0261×10⁻⁶ ν̃³·|μ|²[D²]/(2J_l+1)".
- Independent SI re-derivation: A = ω³S/(3πε₀ℏc³) with ω = 2πcν̃ gives **A[s⁻¹] ≈ 3.14×10⁻⁷ · ν̃³[cm⁻¹] · S[D²]** (computed: 8π²·10⁶·(3.33564×10⁻³⁰)²/(3ε₀ℏ) = 3.14×10⁻⁷). Printed 2.0261×10⁻⁶ is ~6.46× too large — audit's estimate confirmed.
- Numerical cross-check: CO J = 1→0 (ν̃ = 3.845 cm⁻¹, μ = 0.110 D, S = μ²/3 = 4.03×10⁻³ D²) → A ≈ 7.2×10⁻⁸ s⁻¹, matching the literature value (~7.4×10⁻⁸) and the treatise's own "10⁻⁷–10⁻⁸ s⁻¹" statements; the printed prefactor would give ~4.6×10⁻⁷, inconsistent. Level A justified.
- The errata's degeneracy-convention note (replace /(2J_l+1) with explicit line-strength S) is the correct fix; E15 (cgs form) correctly left unchanged.

### ERR-05 (MODERATE) — H + H₂ thermal rate — **VERIFIED, RESOLVED**

- Original comparison figure confirmed at `PHYS-D19-Inst-04.md` §5.7.4 (line 241): "measured thermal rate ~10⁻¹²–10⁻¹⁰ cm³/s at 300 K".
- **References verified real and precisely cited:**
  - Mielke, Peterson, Schwenke, Garrett, Truhlar, Michael, Su, Sutherland, *Phys. Rev. Lett.* **91**, 063201 (2003) — "H+H₂ Thermal Reaction: A Convergence of Theory and Experiment" (shock tube, 167–2112 K). ✓
  - Lique, Honvault & Faure, *J. Chem. Phys.* **137**, 154303 (2012) — ortho–para-H₂ conversion by hydrogen exchange on the OPC/Mielke H₃ PES, comparison with experiment 300–444 K. ✓ (Cited in errata as "OPC study" — accurate enough; same H₃ PES program.)
  - Schulz & LeRoy, *J. Chem. Phys.* **42**, 3869–3873 (1965) — flow-tube H + p-H₂ → o-H₂ + H, 300–444 K. ✓ **Numerical check:** their fit log₁₀k₁ = 15.454 − 3490/T + 383600/T² cm³ mol⁻¹ s⁻¹ gives k(300 K) ≈ 1.2×10⁸ cm³ mol⁻¹ s⁻¹ ≈ **2×10⁻¹³ cm³ molecule⁻¹ s⁻¹** — squarely inside the errata's corrected range ~10⁻¹³–10⁻¹⁴ and ~1–2 orders below the printed 10⁻¹²–10⁻¹⁰. The corrected value is verified, not merely plausible.
- The pedagogical conclusion (classical TST underestimates because it omits tunneling) is unchanged and correct.

### ERR-06 (MODERATE) — Glossary coverage — **VERIFIED, RESOLVED (with documented residual)**

- `installments/PHYS-D19-GLOSSARY-ADD-01.md` exists and contains **178 defined terms** (counted `- **` entries), exceeding its own "~120" claim — the supplement is larger than advertised. Combined with Inst-10 §13.2 (~60–75 terms), total glossary coverage is ~240 terms.
- Residual vs plan's ~300 is explicitly documented and formally accepted in ERR-06 with a dated decision ("no further glossary installments planned unless a re-audit objects"). This re-audit **accepts** the documented shortfall: the plan's leaf-count tree is a topic inventory, not a glossary-length spec, and ~240 terms now cover all recurring vocabulary of Parts 1–15.

### ERR-07 (MINOR) — HCl ω_e/ν₀ mixing — **VERIFIED, RESOLVED**

- Original slip confirmed at `PHYS-D19-Inst-02.md` §3.6.1 (line 273): "0.717 → DCl's fundamental lies near 2091 cm⁻¹".
- Errata arithmetic verified: 0.717 × ω_e(HCl) = 0.717 × 2990.9 = **2146 cm⁻¹** (harmonic prediction), while observed ν₀(DCl) = 2090.9 cm⁻¹ is a *fundamental*; like-for-like comparison gives ~2069 vs 2090.9 (~1% anharmonic/isotope residual). Correction is correct; terminology distinction already catalogued in Part 3.

### ERR-08 (MINOR) — [D19-B41] Kekulé Berichte page range — **VERIFIED, RESOLVED**

- Original confirmed at `plan/BIBLIOGRAPHY.md` entry 41 (line 47): still prints "1334–1434" — correctly **not** silently edited per §S4; the errata is the dated correction record.
- Correction verified: the German version "Ueber die Constitution der aromatischen Verbindungen," Ber. Dtsch. Chem. Ges. 3 (1870) spans **~1305–1307**; B93 (verified correct) gives the French original BSCF 3 (1865), 98–110 and the Annalen development. "1334–1434" is inconsistent with both. Cross-reference to B93 is appropriate.
- **Cosmetic inconsistency noted (non-blocking):** `PHYS-D19-Inst-10.md` §15.2 ledger row still reads "OPEN (§15.3.viii)" and §15.3(viii) still describes the item as flagged for a future errata pass. The ERRATA-01 file explicitly declares both "CLOSED by this errata," so the authoritative record is consistent; the installment text is historical. Acceptable, but a one-line ledger annotation at the next revision would remove ambiguity.

### ERR-09 (MINOR) — Stale headers / thin symbol index — **VERIFIED, DISPOSITION ACCEPTED**

- Confirmed: `PHYS-D19-Inst-01.md`–`-09.md` headers still read "COMPLETION STATUS: IN PROGRESS" and carry stale bibliography counts. Superseded by `00_metadata.json`; deferred header refresh is cosmetic and accepted.
- Symbol index (~28 grouped entries in Inst-10 §13.4) accepted as-is for this revision; equation index E1–E40 adequate; fuller index logged as optional future work.

---

## B. Bibliography-key disposition for ERR-05 references

Mielke et al. PRL 91:063201 (2003), Lique et al. JCP 137:154303 (2012), and Schulz & LeRoy JCP 42:3869 (1965) are **not** keyed in `plan/BIBLIOGRAPHY.md` (max key B112; no B113+ exists). They are given as full citations inside ERR-05 and flagged "for a future bibliography errata pass."

**Disposition: waiver-with-future-key.** The errata supplies complete bibliographic detail sufficient for traceability and independent verification (all three verified real above); the corrected rate figure does not depend on keyed entries. **Recommendation (non-blocking):** assign keys B113–B115 in the next bibliography revision to close the loop formally.

## C. Residual items carried forward (all MINOR/editorial)

1. Stale "IN PROGRESS" headers, Inst-01–09 (ERR-09, deferred refresh).
2. Thin symbol index (ERR-09, accepted; optional future work).
3. Glossary ~240 vs plan ~300 (ERR-06, formally documented and accepted).
4. Inst-10 §15.2/§15.3 text still shows B41 item as OPEN — superseded by ERR-08 closure declaration; cosmetic.
5. Three ERR-05 references unkeyed — full citations in errata; recommend B113–B115 later.
6. Residual gaps §15.3 (i)–(vii) unchanged and honestly recorded.

## D. Final readiness assessment

- **Scientific accuracy:** All nine recomputed/verified worked-example issues from the audit are now correctly dispositioned. ERR-01 (the sole MAJOR) is corrected with a verified derivation; ERR-02–ERR-05 (MODERATE) are corrected or verified against primary literature, including an independent numerical confirmation of the Schulz & LeRoy 1965 Arrhenius fit (k(300 K) ≈ 2×10⁻¹³ cm³ molecule⁻¹ s⁻¹, inside the corrected range).
- **Mathematical integrity:** ERR-01 and ERR-04 corrections independently re-derived; both check out to the stated precision.
- **Source verification:** All three ERR-05 references verified as real publications with exact volume/page match; no fabrication. B41 archival correction verified against B93.
- **§S4 compliance:** Originals untouched; corrections live in dated installments; metadata is the authoritative status record.

**Verdict: all CRITICAL/MAJOR and MODERATE errata resolved or formally dispositioned; residual items are MINOR/editorial and documented. Recommend promoting `00_metadata.json` status to `complete_audited`.**

*Actions taken by this re-audit: wrote this report; updated `00_metadata.json` status → `complete_audited` (version 2.0). No installment or bibliography content was edited.*
