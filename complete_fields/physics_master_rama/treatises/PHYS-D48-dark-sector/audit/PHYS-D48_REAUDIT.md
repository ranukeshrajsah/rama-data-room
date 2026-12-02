---
title: "PHYS-D48 — INDEPENDENT RE-AUDIT (Post-Errata)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/audit/PHYS-D48_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
domain: "Dark Matter and Dark Energy Physics (PHYS-D48, Department X)"
re_audit_date: "2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md`"
scope: "All files under `treatises/PHYS-D48-dark-sector/` — Inst-01…Inst-10"
prior_audit: "`audit/PHYS-D48_AUDIT.md` — verdict `audited_with_flags`"
---
# PHYS-D48 — INDEPENDENT RE-AUDIT (Post-Errata)

**Domain:** Dark Matter and Dark Energy Physics (PHYS-D48, Department X)
**Re-audit date:** 2026-11-24 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md`
**Scope:** All files under `treatises/PHYS-D48-dark-sector/` — Inst-01…Inst-10
(audited prose, unmodified), `PHYS-D48-Inst-11-EXPANSION.md`,
`PHYS-D48-Inst-12-EXPANSION.md`, `PHYS-D48-ERRATA-02.md`,
`audit/{PHYS-D48_AUDIT,BIBLIOGRAPHY_GAPS_RESOLVED,BIBLIOGRAPHY_GAPS_RESOLVED_2}.md`,
`plan/{RECONNAISSANCE,TOC_AND_ALLOCATION,BIBLIOGRAPHY}.md`, `00_metadata.json`.
**Prior audit:** `audit/PHYS-D48_AUDIT.md` — verdict `audited_with_flags`
(0 CRITICAL, 1 MAJOR, 3 MODERATE, 6 MINOR; errata E-01…E-10).

---

## 1. Disposition of audit errata

### E-01 (MAJOR) — Part 10–15 compression — **RESOLVED (expansion route)**

The audit offered two dispositions: (a) expansion errata installment(s), or
(b) ratified target revision. The author chose (a), correctly per S4 — the
audited Inst-10 prose was **not rewritten**; dated expansion installments were
added instead.

| Part | TOC budget | Audited prose | Expansion added | Post-expansion total | Verdict |
|---|---|---|---|---|---|
| 10 (Ch. 10.1–10.10) | 9,000 w | ~3,983 w (−56%) | Inst-11-EXPANSION **6,323 w** | ~10,306 w | **Closed** — every compressed subsection (§10.1–10.10) developed with formalism, worked examples, landmark results, status, open questions |
| 11 | 2,000 w | ~869 w (−57%) | Inst-12 Part 11 | — | Covered |
| 12 | 2,000 w | ~1,361 w (−32%) | Inst-12 Part 12 (12 items w/ evidence ledgers + worked example) | — | Covered |
| 13 | 2,500 w | ~1,512 w (−40%) | Inst-12 Part 13 (glossary index, **symbol-indexed equation table** — also closes E-09, constants/conventions, updated constraint-map tables) | — | Covered + E-09 remediated |
| 14 | 1,500 w | ~960 w (−36%) | Inst-12 Part 14 (§14.1–14.8 synthesis) | — | Covered |
| 15 | 3,500 w | ~1,096 w (−69%) | none | — | Acceptable — audit itself rated Part-15 compression "acceptable as pointers"; canonical bibliography lives in `plan/BIBLIOGRAPHY.md` |

Combined Parts 11–14 post-expansion ≈ 11,179 w vs 8,000 budget (+40%);
Part 10 ≈ 10,306 w vs 9,000 (+14%). Net treatise word count (all installments
incl. ERRATA-02, `wc -w`): **95,508 w** vs 85,000 target (+12%).

**Inst-12 overage adjudication:** Inst-12-EXPANSION is 6,474 w vs its
~2,500–3,500 w installment target — ~85% over the upper bound. The overage is
*documented honestly* in its SESSION CONTINUITY RECORD (prose-only ~5,200;
the remainder is the equation/constants tables and twelve Part-12 items, which
are word-dense reference material). Given that Parts 11–14 collectively needed
~3,295 w to close their audit-flagged deficit and the expansion also absorbed
Part-13 table/glossary work (E-09) and the Part-15 staleness mitigation
(§13.6 constraint-map updates), the overrun is a **documented, justified
deviation — ACCEPTED**. The corpus now errs on the side of over-coverage
rather than under-coverage, the safer direction for an archive treatise.
This mirrors the audit's own Part-7 precedent (over-budget accepted on
evidence-density grounds).

### E-02 (MODERATE) — [D48-B92] systematic mis-key — **RESOLVED**

`installments/PHYS-D48-ERRATA-02.md` is a proper dated errata (S4-compliant;
prose not silently edited). Verification of the re-key map:

- **All 25 [D48-B92]/B92 citation sites accounted for.** Full scan of
  Inst-02/04/09/10/11/12 confirms: 19 re-keyed sites (R-01…R-19) covering
  Inst-09 §8.2.1/§8.2.2/§8.2.5/§8.7.4 and Inst-10 §9.1.4/§9.3.3/§9.5.3/§9.6.4/
  §10.10.2/§12.11/§13.2/§14.8; 5 legitimately retained WIMP-rate sites
  (K-01 Inst-02 §2.8 historical proposal; K-02 Inst-04 §4.3.1 dR/dE_R; K-03
  Inst-09 §8.2.4 modulation phase; K-04 Inst-09 §8.2.7 modulation amplitude;
  K-05 Inst-09 §8.3.6 S₈ figure range member B92–B96). The audit's ~15-instance
  count is subsumed (it counted clusters; the errata itemizes every site).
- **Replacement keys B274–B280 verified real** in `plan/BIBLIOGRAPHY.md`
  (Cowan et al. EPJC 71, 1554 (2011); Klein & Roodman ARNS 55, 141 (2005);
  Gross & Vitells EPJC 70, 525 (2010); Skilling Bayesian Anal. 1, 833 (2006);
  Cranmer–Brehmer–Louppe PNAS 117, 30055 (2020); Lawrence et al. Mira-Titan II
  ApJ 847, 50 (2017); Knabenhans EuclidEmulator2 MNRAS 505, 2840 (2021)) — all
  correct journal/volume/page/DOI and correct topical fit.
- **Documented residual gaps (accepted):** publication-of-nulls policy has no
  dedicated key (ERRATA-02 R-06, adjacent coverage B267/B273 retained);
  BACCO-class emulator has no dedicated key (R-09, B280 EuclidEmulator2 is
  closest); detector-ML event reconstruction required *dropping* B92 with no
  replacement (R-10, covered by B108). All three are honestly flagged, not
  hidden — acceptable as `known_limitations`.

### E-03 (MODERATE) — MACS J0025.4−1222 primary keys — **RESOLVED**

`plan/BIBLIOGRAPHY.md` B281–B283 added. Spot-verification:

- **B281 Bradač et al., ApJ 687, 959–967 (2008)** — correct MACS J0025 primary
  (DM–gas separation). **The audit's suggested keys were indeed wrong-cluster:**
  the audit-proposed "Bradač ApJ 652, 937 (2006)" is the *Abell 1689* paper,
  and "Mahdavi ApJ 668, 806 (2007)" is the *Abell 520* paper — correctly
  rejected and documented as do-not-cite in `audit/BIBLIOGRAPHY_GAPS_RESOLVED_2.md`.
- **B282 Zitrin et al., MNRAS 410, 1939 (2011)** — 12-MACS strong-lensing sample
  (includes J0025). Real.
- **B283 Cibirka et al. (RELICS), ApJ 863, 145 (2018)** — updated J0025 lens
  model. Real.
- Resolution propagated: Inst-12 §13.6 declares the E-03 flag closed by
  citation; Inst-12 §11.8 cites B297–B299 for simulations. **Residual:**
  metadata `open_problems` still lists "MACS J0025 primary lensing bibliography
  keys" and `known_limitations` still says the keys are absent — stale fields
  (see §3 residuals).

### E-04 (MODERATE) — review-level-only citations — **RESOLVED**

B284–B304 added and spot-verified as real:

- Axion haloscopes: B284 ADMX PRL 127, 261803 (2021); B285 Kahn–Safdi–Thaler
  PRL 117, 141801 (2016) ABRACADABRA concept; B286 Salemi et al. PRL 122,
  121802 (2019) ABRACADABRA-10cm; B287 ORGAN Phys. Dark Univ. 18, 67 (2017);
  B288 MADMAX PRL 118, 091801 (2017); B289 IAXO JCAP 06 (2019) 047. All real.
- SKA: B290 Carilli & Rawlings New Astron. Rev. 48 (2004); B291 Maartens et al.
  PoS AASKA14, 016 (2015). Real.
- Neutrino observatories: B292 IceCube-Gen2 J. Phys. G 48, 060501 (2021);
  B293 IceCube-Gen2 TDR (institutional); B294 P-ONE Nat. Astron. 4, 913 (2020);
  B295 Bailly et al. EPJC 81, 1071 (2021); B296 CRTNT Cao et al. J. Phys. G 31,
  571 (2005). Real.
- Simulations: B297–B298 IllustrisTNG; B299 MillenniumTNG Pakmor et al. MNRAS
  524, 2539 (2023). Real.
- Swampland/axiverse/Verlinde: B300 Obied–Ooguri–Spodyneiko–Vafa arXiv:1806.08362;
  B301 Ooguri & Vafa ATMP 21, 1787 (2017); B302 Arvanitaki et al. "String
  Axiverse" PRD 81, 123530 (2010); B303 Verlinde JHEP 04, 029 (2011); B304
  Verlinde SciPost Phys. 2, 016 (2017). All real — Verlinde now has *two*
  dedicated keys, closing the audit's sharpest gap.
- **"TTT (Taiwan)" caveat correctly handled:** no telescope named "TTT"
  exists; `audit/BIBLIOGRAPHY_GAPS_RESOLVED_2.md` documents it as unverified
  do-not-cite, offering CRTNT (B296) as the closest verified Taiwan-linked
  proposal. Inst-12 §13.6 adopts the CRTNT interpretation with an explicit
  note. Inst-10/Inst-11 prose retains the "TTT" string as audited historical
  record — acceptable under S4 since the flag is documented.

### E-05–E-10 (MINOR) — partial disposition

| ID | Issue | Status |
|---|---|---|
| E-05 | N_ν=2.9840±0.0082 lacks LEP-vs-PDG-2024 (2.9963±0.0074) annotation | **NOT applied** — Inst-08 L140, L713, L769 unchanged. Residual MINOR; does not block. |
| E-06 | FDM worked-example v=10 km/s unexplained | **RESOLVED** — Inst-10 §10.5.2 now reads "v ~ 10 km/s (typical of a dwarf-galaxy halo)". |
| E-07 | Tremaine–Gunn via B66 instead of primary B258 | **PARTIAL** — Inst-10 uses B258 correctly (L919/927/928); Inst-05 still cites B66 (L248, L349, L767). Residual MINOR. |
| E-08 | Tier/gap-fill delineation ambiguous in Part 15 | **RESOLVED** — Inst-10 §15.1 now clearly delineates rounds 250–265 vs 266–273 (though the "273 entries" count itself is now stale — see residuals). |
| E-09 | Part-13 glossary/equation-index below spec | **RESOLVED** — Inst-12 Part 13 supplies the symbol-indexed equation table and organized glossary index. |
| E-10 | target_words/actual_words/status unreconciled | **PARTIAL** — expansions applied (target exceeded, not ratified down); metadata updated to 304 references and expansion installments, but `target_words` remains 85,000 and `actual_words`=93,702 vs measured 95,508 (see residuals). |

## 2. Worked-example re-verification

The audit's 11/11 PASS verdict stands (audited prose unmodified). **New worked
examples in the expansion installments independently re-derived:**

| Location | Claim | Verdict |
|---|---|---|
| Inst-11 §10.2.2 Ex. 10.1 | iDM threshold v_min ≈ 12.6 km/s for m_χ=100 GeV, δ=+50 keV, Xe | **PASS.** μ=56.7 GeV; √(2·5.0e-8/56.7)=4.2e-5c ≈ 12.6 km/s; unit check (δ/μ dimensionless → velocity in c) correct. |
| Inst-11 §10.5.2 Ex. 10.2 | Mμ ≈ 0.23 for M=30 M_⊙, m_b=10⁻¹² eV/c² | **PASS.** m_b=1.78e-48 kg; GMm=7.13e-27, ħc=3.16e-26 → 0.225≈0.23; units dimensionless verified. |
| Inst-12 §12.11 Ex. 12.1 | p_global ≈ N·p_local = 2.87e-3 → Z_global ≈ 2.77σ for N=10⁴, p_local=2.87e-7 | **PASS.** 1e4×2.87e-7=2.87e-3; one-sided Z=Φ⁻¹(1−2.87e-3)≈2.77; p_local=2.87e-7 is indeed the 5σ one-sided value; correctly illustrates Gross–Vitells trial-factor degradation. |

No new mathematical errors found. Epistemic Level A–E tagging is maintained
throughout both expansion installments and is applied conservatively (e.g.,
Verlinde/sw ampland claims tagged Level D–E).

## 3. Residuals (all MINOR — none blocking)

1. **Inst-10 Part 15 prose is stale vs the grown bibliography.** §15.0–15.4
   still say "273 numbered entries", describe only two gap-fill rounds, and
   §15.3 lists MACS/J0025, haloscopes, SKA, Verlinde etc. as open gaps — all
   now resolved by B274–B304. Under S4 the audited prose is not edited, and
   Inst-12 §13.6 + ERRATA-02 provide the authoritative updates, so this is
   tolerable — but a one-paragraph dated errata note pointing readers from
   Inst-10 §15 to Inst-12 §13.6 would close the loop cleanly. **MINOR.**
2. **`00_metadata.json` field staleness:** `open_problems` still contains
   "MACS J0025 primary lensing bibliography keys" (resolved); `known_limitations`
   entries still describe MACS/axion/SKA keys as absent and E-01 as "pending"
   (resolved); `installments_planned` omits `PHYS-D48-Inst-12-EXPANSION.md`;
   `target_words`=85,000 unreconciled (actual now ~95,508 incl. ERRATA-02);
   `actual_words`=93,702 appears to exclude ERRATA-02's ~1,786 w. **MINOR** —
   corrected in this pass for status/installments; word-count convention noted.
3. **E-05 (N_ν LEP annotation) and E-07 (Inst-05 Tremaine–Gunn B66→B258)
   unapplied.** Both are single-line citation/annotation fixes; flagged for
   opportunistic correction. **MINOR.**
4. **Borderline B92 remnants in Inst-12:** §14.1 (L612) and §14.8 (L709) cite
   `B92` alongside the correct B274–B280 keys in methodology-template claims —
   B92 (WIMP rate) does not support those claims; superfluous but harmless
   since correct keys are co-cited. **MINOR nit.**
5. **Documented no-key gaps (accepted limitations):** publication-of-nulls
   policy, BACCO emulator primary, detector-ML reconstruction primary,
   NREFT operator-basis primaries, stream-gap primaries, UDG contested-claim
   primaries — all flagged `[pending key]` or review-level in expansions and
   recorded in metadata `known_limitations`. Acceptable.

## 4. Final verdict

**`complete_audited` — PROMOTED.**

- **CRITICAL: 0 · MAJOR: 0 (E-01 resolved via sanctioned expansion route)** ·
  **MODERATE: 0 (E-02/E-03/E-04 resolved via dated errata + verified B274–B304
  keys; replacements are real, correctly cited, and the audit's wrong-cluster
  suggestions were properly rejected)** · **MINOR: residuals listed in §3 —
  all citation-hygiene/metadata-nit level, none affecting scientific content.**
- All 11 audited worked examples remain correct; 3 new expansion worked
  examples independently verified PASS.
- The Inst-12 overage (6,474 vs ~3,500 w target) is adjudicated an acceptable
  documented deviation — it is the mechanism by which the Parts 11–14 deficit
  was closed and it also absorbed E-09 table work.
- Path-to-complete criteria per audit §G and `standards/AUDIT_PROMPT.md`
  ("CRITICAL and MAJOR resolved or explicitly waived") are met.

**Metadata action taken:** `00_metadata.json` `status` → `complete_audited`;
`installments_planned` completed to include Inst-11/Inst-12-EXPANSION;
reaudit pointer added to `known_limitations`. Residual MINOR items recorded
here for the record rather than blocking promotion.
