---
title: "PHYS-D49 NONLINEAR DYNAMICS — RE-AUDIT OF ERRATA-01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D49-nonlinear-dynamics/audit/PHYS-D49_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
re_audit_date: "2026-11-24 · **Scope:** `installments/PHYS-D49-ERRATA-01.md` (E-1–E-8 + E-8a), `plan/BIBLIOGRAPHY.md` #140–#156 + waiver paragraph, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass, `00_metadata.json`, spot-checks of affected installment sections (S4: installment prose must be unedited — confirmed)."
---
# PHYS-D49 NONLINEAR DYNAMICS — RE-AUDIT OF ERRATA-01

**Re-audit date:** 2026-11-24 · **Scope:** `installments/PHYS-D49-ERRATA-01.md` (E-1–E-8 + E-8a), `plan/BIBLIOGRAPHY.md` #140–#156 + waiver paragraph, `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass, `00_metadata.json`, spot-checks of affected installment sections (S4: installment prose must be unedited — confirmed).

**Verdict: RESOLVED → promote to `complete_audited`.** All audit findings (A-1–A-12, C-1–C-5, D-1–D-2) are correctly dispositioned. Three **minor residual notes** in the errata text itself are logged below (non-blocking; recommend an ERRATA-02 micro-note or parent decision).

---

## E-1 (MAJOR) — Chua f(x): VERIFIED CORRECT

Re-derived: for |x|<1, |x+1|−|x−1| = 2x, so the corrected form
`f(x) = m₁x + (m₀−m₁)/2·(|x+1|−|x−1|)` gives inner slope m₁ + (m₀−m₁) = **m₀ = −1/7** (negative resistance ✓). The printed Inst-05 §5.1 E5.3 (line 84, confirmed still in original form per S4) gives inner slope 2m₁−m₀ = 4/7+1/7 = **5/7** (positive — no double-scroll ✓ matches audit). Equivalent piecewise form `m₀x` (|x|≤1), `m₁x ± (m₀−m₁)` (|x|>1) is the standard Chua/Chua–Komuro–Matsumoto normalization; parameter set retained correctly. Bibliography support: Chua 1984 CAS-31 + CKM 1986 now keyed #143 ✓.

## E-2 (MAJOR) — Lorenz λ unit convention: VERIFIED CORRECT

- Adopted convention λ₁ ≈ 0.906 per Lorenz time unit, 1 unit ≈ 5 days ⇒ λ ≈ 0.181/day ✓ (canonical; Sparrow #141).
- Inst-02 example re-verified: ln(10¹⁶)/0.906 = 36.84/0.906 ≈ 40.66 units × 5 ≈ **203 days** ✓.
- Inst-09 example re-verified: ln(10⁵)/0.906 ≈ 11.513/0.906 ≈ **12.71 Lorenz units ≈ 63.6 days** (errata says ~64 days ✓); doubling ln2/0.906 ≈ 0.765 units ≈ **3.8 days** ✓. Printed "12.7 days / 0.765 days" correctly identified as per-day mislabel.
- §13.4 row fix specified correctly ("λ₁ ≈ 0.906 per Lorenz time unit (≈0.18/day)").
- Interpretive claim corrected properly (toy-model horizon ≠ operational ~2-week limit; model error + larger δ₀). Inst-02 §3.5 printed text confirmed unchanged and matches errata's quotation.
- **Residual R-1 (minor):** Inst-09 §7.9 *intro* (line ~156) also carries "λ ≈ 0.9 day⁻¹ in atmospheric time units" — same convention issue, not listed in E-2's affected-file note (which cites §7.9.4 and ~522 only). Recommend including line ~156 in an ERRATA-02 sweep.

## E-3 (MAJOR, coverage) — FPU: VERIFIED CORRECT

Supplement is historically accurate: FPU–Tsingou 1955, LA-1940, posthumous publication (Collected Papers II, 1965 [#156]); α-model, 64 oscillators, recurrence vs equipartition, KAM/Nekhoroshev connection, boundary rulings to D07/D03 all correct. Timeline/glossary insertion note (§13.6 row before "1954 | Kolmogorov KAM address" — confirmed that row exists at Inst-12 line ~448) is well-formed.

## E-4 (MODERATE) — Mercury ε + attribution: VERIFIED CORRECT

- Recomputed: m_J/m_⊙ = 9.55×10⁻⁴; (0.387/5.20)³ = (0.07442)³ ≈ 4.12×10⁻⁴; product ≈ **3.94×10⁻⁷** ✓. √ε ≈ 6.3×10⁻⁴ ≈ printed "~10⁻³" — the half-width-confusion hypothesis is plausible and correctly hedged.
- Attribution fix correct: Mercury chaos = Laskar 1989 (*Nature* 338, 237–238) / 1994 (*A&A* 287, L9–L12) [#149]; Pluto chaos = Sussman–Wisdom 1992 (*Science* 257, 56–62) [#148] on Wisdom–Holman 1991 (*AJ* 102, 1528–1538) [#147]. Printed §7.10.3/§8.5.1/§8.5.2/§14.3.4 confirmed to carry the muddled attribution exactly as quoted.

## E-5 (MODERATE) — OTOC + Gutzwiller: VERIFIED CORRECT

- Adopted convention C(t) ~ e^{λ_L t}, λ_L ≤ 2πk_BT/ħ (MSS), semiclassical λ_L = 2λ_cl — matches MSS standard and the already-correct §10.13 SYK statement ("e^{λ_L t} with λ_L = 2πk_BT/ħ", Inst-10 line ~323). Printed §5.10 "e^{2λ_L t}" and §10.1.5 "C(t) ~ e^{2λ_L t}" confirmed unchanged (S4) and correctly described.
- Gutzwiller: §10.1.1 Eq. 10.1 confirmed to carry Maslov phase `cos(S_p/ħ − μ_pπ/2)`; E5.10 (Inst-05 §5.10, line ~212–216) confirmed to omit it. Canonical form quoted in errata (`e^{i(S_p/ℏ−μ_pπ/2)}` with Re-sum) is correct.

## E-6 (MODERATE, sources) — Bibliography #140–#156: VERIFIED

All 17 entries are real works with correct authors/venues/years/DOIs — spot-verified against publisher records: BGS 1984 (PRL 52, 1–4 + J. Physique Lett. 45 L-991–L-994) ✓; Sparrow 1982 Springer AMS-41 ✓; Moore et al. 1995 PRL 75, 4598–4601 ✓; Chua 1984 CAS-31(8), 1829–1833 + Chua–Komuro–Matsumoto 1986 CAS-33(11), 1072–1118 ✓; Ott–Antonsen 2008 *Chaos* 18, 037113 ✓; Pecora–Carroll 1998 PRL 80, 2109–2112 ✓; Winfree 1967 JTB 16, 15–42 ✓; Wisdom–Holman 1991 AJ 102, 1528–1538 ✓; Sussman–Wisdom 1992 *Science* 257, 56–62 ✓; Laskar 1989 *Nature* 338, 237–238 + 1994 *A&A* 287, L9–L12 ✓; Fishman–Grempel–Prange 1982 PRL 49, 509–512 ✓; Wigner 1958 *Ann. of Math.* 67(2), 325–327 ✓ (canonical symmetric-matrix-spacing paper; caveat on audit's "1951–59" suggestion correctly noted); Dyson 1962 *J. Math. Phys.* 3, 1199–1215 ✓; Berry–Tabor 1977 *Proc. Roy. Soc. A* 356, 375–394 ✓; Nicholson–Bailey 1935 *J. Anim. Ecol.* 4, 132–178 ✓; Hastings 1997 *PNAS* 94, 3993–3996 ✓; FPU LA-1940 1955 ✓. Audit-suggestion deviations (Wigner 1958 not 1951–57; Chua 1984/CKM 1986 not 1983/1992; S&W 1992 for Pluto not "Wisdom 1987") are each correctly documented in the second-pass caveats. No fabricated entries. Waiver paragraph covers the remaining §15.2 list explicitly by name ✓. No "Ruelle & Yorke 1980" joint paper added — correct (see E-7).

## E-7 (MINOR batch): VERIFIED with one residual note

1. SNA → #135 Physica D 13 (1984) 261–268 ✓ (printed Inst-03 §3.12 line ~207 "flag: original 1984 PRL" confirmed; venue correction accurate).
2. Standard-map 2π convention drift ✓ (Inst-05 §5.2 vs Inst-07 §7.3.2 line ~217 confirmed; K_Inst05 = 2π·K_Inst07 conversion rule correct; the literal ellipsis "K_c ∼ 4π²/…" confirmed at line ~217).
3. "Strange attractor" coinage: no joint Ruelle–Yorke 1980 paper — correct; real item is Ruelle, *Math. Intelligencer* 2(3) (1980), 126–137, DOI 10.1007/BF03023053 ✓. **Residual R-2 (minor):** printed Inst-02 §2.10 (line ~92) additionally asserts the term was "coined by Ruelle and Yorke in 1972" — itself an unverifiable attribution (term appears in Ruelle–Takens 1971 *CMP* 20, 167–192). E-7.3 corrects the "Ruelle & Yorke 1980" parenthetical but does not explicitly address the "1972" coinage claim. Recommend ERRATA-02 line.
4. Tucker 2002 (not 1999 preprint) ✓ [#125]; Ulam 1961 Berkeley proceedings [#123] ✓ — printed §2.17 "Tucker … (1999)" and "Ulam 1960" confirmed at Inst-02 lines ~182–184.
5. Bookkeeping items (word-count headers, 86 terminology rows incl. "18a", overlapping Kaplan–Yorke glossary rows) verified against audit data ✓.
6. Logistic r=4 semi-conjugacy: Inst-01 §1.2.6 (line ~67) "conjugate to the tent map" confirmed; Inst-04 states conjugate-to-angle-doubling/semi-conjugate-to-tent correctly (line ~177). Harmonization note correct.

## E-8 (MODERATE coverage): VERIFIED with one residual note

- Hénon–Heiles supplement: Hamiltonian `V = ½(x²+y²) + x²y − y³/3` ✓ (standard form). **Residual R-3 (minor factual):** errata states "below the escape energy (E ≈ 1/12)" — in *this* normalization the saddle/escape energy is **E_c = 1/6**, with saddles at (0,1) and (±√3/2, −1/2) (verified: ∂V=0 analysis; Zhao–Du 2007; Contopoulos convention; Regensburg notes). E ≈ 1/12 is the approximate *onset of widespread chaos* threshold in the same normalization (Lee–Tepikian "critical energy for chaotic transition E_c = 1/12"), not the escape energy; the parenthetical "(0, ±1) and (±1, 0)-type critical points" is also inaccurate ((0,−1) and (±1,0) are not critical points). Recommend ERRATA-02 correction: "escape energy E_c = 1/6 (saddles at (0,1), (±√3/2,−1/2)); significant chaos appears from E ≈ 1/12." Coverage substance (canonical mixed-phase-portrait exemplar) unaffected.
- Sitnikov supplement: restricted 3-body axial problem, homoclinic/heteroclinic tangles, Melnikov link — correct at Level B with appropriate normalization hedge (McGehee 1973 reference real).
- Part-2 1976–83 addendum: Hénon 1976 (#17), Rössler 1976, Chua 1984 [#143], Lozi 1978, Ikeda 1979 [#139] — all real and correctly cross-referenced; waiver option offered.
- E-8a quantum graphs: boundary-defensible ruling reasonable; waiver paragraph covers "quantum-graph/arithmetic-quantum-chaos niche items" ✓.

## S4 compliance

Spot-checked Inst-01 §1.2.6, Inst-02 §2.10/§2.17/§3.5, Inst-03 §3.12, Inst-05 §5.1/E5.3/§5.10, Inst-07 §7.3.2, Inst-09 §7.9/§7.10.2–3/§8.5.1–2, Inst-10 §10.1.1/§10.1.5/§10.13, Inst-12 §13.4/§13.6/§14.3.4/§15.2 — all original prose confirmed **unedited**; corrections live only in ERRATA-01 + bibliography + gaps doc + metadata, per S4.

## Re-audit checklist results

1. E5.3 corrected form → inner slope m₀ = −1/7 ✓
2. Lorenz convention harmonized (0.906/unit, ≈0.18/day; 203 d / ~64 d / 3.8 d) ✓
3. FPU supplement + timeline/glossary note ✓
4. Mercury ε ≈ 3.9×10⁻⁷ + Laskar/Wisdom–Sussman attribution ✓
5. OTOC convention consistent (C ~ e^{λ_L t}, λ_L ≤ 2πk_BT/ħ, λ_L = 2λ_cl) ✓
6. Bibliography runs to #156 with documented waivers ✓
7. No silent installment edits ✓

## Residuals (non-blocking; recommend ERRATA-02 micro-note)

- **R-1:** Inst-09 §7.9 intro (line ~156) "λ ≈ 0.9 day⁻¹" not listed in E-2 affected files.
- **R-2:** Inst-02 §2.10 "coined by Ruelle and Yorke in 1972" attribution not explicitly corrected by E-7.3 (no such 1972 paper; term in Ruelle–Takens 1971).
- **R-3:** E-8 Hénon–Heiles escape energy: E_c = 1/6 in the stated normalization (saddles (0,1), (±√3/2,−1/2)); 1/12 is the chaos-onset threshold; critical-point parenthetical inaccurate.

**Final status:** all original audit findings resolved → `00_metadata.json` status promoted to `complete_audited`; residuals R-1–R-3 documented for a possible ERRATA-02 micro-fix.

*End of PHYS-D49 re-audit.*
