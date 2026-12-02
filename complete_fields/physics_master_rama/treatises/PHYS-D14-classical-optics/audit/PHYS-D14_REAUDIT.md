---
title: "PHYS-D14 CLASSICAL OPTICS — RE-AUDIT OF ERRATA DISPOSITION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/audit/PHYS-D14_REAUDIT.md
document_type: meta
last_reviewed: 2026-11-24
e_11: "arcsin(1/1.333)=48.60° — both recomputed, corrections correct);"
---
# PHYS-D14 CLASSICAL OPTICS — RE-AUDIT OF ERRATA DISPOSITION

**Re-audit date:** 2026-11-24 · **Scope:** verify disposition of every errata
entry E-01–E-17 in `installments/PHYS-D14-ERRATA-01.md` against
`audit/PHYS-D14_AUDIT.md` (verdict `audited_with_flags`), re-verify all
MODERATE items, re-verify bibliography gap-fill B93–B97, decide final status.
**Method:** recomputation of all MODERATE corrected values; spot-check of every
affected installment location; live Crossref verification of B93–B97 DOIs;
metadata/session-record hygiene sweep.

---

## A. MODERATE items — re-verified

| Erratum | Errata disposition | Independent re-verification | Verdict |
|---|---|---|---|
| E-01 | Inst-09 §12.2-1 patch ≈0.0315 pc ≈6,500 AU | Recomputed: θ₀=0.314·0.100/1.0×10⁴=3.14×10⁻⁶ rad; s=θ₀·L=3.14×10⁻⁶×3.1×10²⁰ m=9.73×10¹⁴ m → 9.73×10¹⁴/3.086×10¹⁶ = **0.0315 pc**; /1.496×10¹¹ = **6,510 AU ≈ 6,500 AU**. Original "0.01 pc ≈ 2,000 AU" confirmed wrong; correction exact. | PASS |
| E-02 | Inst-09 §12.1-1: 1/(f·f_c)=5.5 µrad = λ₀/D ≠ λ₀/(2NA)=2.75 µrad | Recomputed: f=0.500 m, f_c=3.64×10⁵ m⁻¹ → 1/(f·f_c)=5.49×10⁻⁶ rad ≈ **5.5 µrad ≈ 1.13″**; λ₀/(2NA)=550 nm/0.2=2.75 µrad; λ₀/D=550 nm/0.100 m=5.5 µrad — the errata identity 1/(f·f_c)=λ₀/D confirmed (since NA·f=D/2). Erroneous equality in installment prose confirmed present at Inst-09 §12.1-1 Step 3 (~line 313) and correctly superseded by errata. | PASS |
| E-03 | 0.53° = angular diameter; radius 0.265° = 4.63×10⁻³ rad | Confirmed: original "α_sun ≈ 0.53° … (angular radius)" still in Inst-03 §4.9-1 (~line 705) and session record (~line 877) — correctly preserved as audited prose per S4. Numerics rechecked: 0.61λ/α_r = 0.61×550 nm/4.63×10⁻³ ≈ 7.25×10⁻⁵ m ≈ 72 µm — the printed result stands. | PASS |
| E-04 | C_max ≈1.05×10⁵ (n=1.5); ≈4.7×10⁴ (n=1) | Recomputed: sin²(4.624×10⁻³)=2.138×10⁻⁵; n=1.5 → 2.25/2.138×10⁻⁵ = **1.05×10⁵**; n=1 → 4.68×10⁴ ≈ 4.7×10⁴. Original "≈46,000 for n=1.5" confirmed in Inst-04 §5.9.3 (~line 759) — superseded by errata. | PASS |
| E-05 | Fizeau/Foucault ~10⁻³ relative, not ppm | Historical check: Fizeau 1849 ≈0.5%, Foucault 1850/1862 ≈0.3% — thousands of ppm, i.e., order 10⁻³ relative. ppm-level c required 20th-c. rotating-mirror methods (Michelson). Original "parts per million in the nineteenth century" confirmed at Inst-10 §14.3 (~line 176) — superseded. | PASS |
| E-06 | Glossary ~150 terms; formal re-baseline accepted for v1.0 | §13.1 (Inst-09 line 452) verified: condensed glossary, ~150 terms, expansion to ~250 explicitly flagged. Re-baseline decision recorded with written justification in ERRATA-01 E-06 and mirrored in metadata known_limitations — admissible per audit F.6 option (b). | PASS (waiver accepted) |
| E-07 | ±2λN² ≈ ±4 µm at f/2 | Recomputed: ±2×0.55×10⁻⁶×2² = ±4.4×10⁻⁶ m ≈ ±4 µm; quoted ±0.1–0.2 mm requires N≈10–14 (slow lens), inconsistent with "fast lens". Original parenthetical confirmed at Inst-06 §7.2-1 (~line 632) — superseded; conclusion (chromatic blur dominates) unchanged. | PASS |
| E-08 | Kirchhoff sourcing → cite [D14-B89]–[D14-B91] | Stale claim confirmed still present at Inst-04 §5.10.1 (~lines 777–781: "no Tier-1 key in bibliography, per standing convention") and SOURCES CONSULTED block (~line 954). Errata correctly identifies B89–B91 as the now-available Tier-1 keys (already cited at Inst-07 §8.4, Inst-10 §15.1). Disposition: dated correction note — acceptable under S4. | PASS |

## B. MINOR items E-09–E-17

All spot-checked against installment locations; dispositions are accurate and
non-controversial: critical-angle roundings (E-09: arcsin(1.0003/1.52)=41.15°;
E-11: arcsin(1/1.333)=48.60° — both recomputed, corrections correct);
Rayleigh ratio 4.9×→5.9× for 450/700 nm (E-10, recomputed (700/450)⁴≈5.92);
stale R≈99.96% records vs text 99.98% (E-12, confirmed at Inst-08 lines 800,
904 vs line 480); bare "[Bnn]" key style in §15.1 register (E-13, confirmed
lines 300–335 — cosmetic); VLTI/EHT timeline row (E-14, confirmed Inst-09
~line 773: "1999 — Fabry–Pérot/AO/VLTI mature; EHT era begins" — VLTI first
fringes 2001, EHT results 2017–2019); TOC §10.8 numbering collision retained
in plan file only (E-15); r₀≈20→23 cm at 1 µm (E-16, recomputed
10×2^1.2≈23 cm); metadata hygiene (E-17 — duplicate stale "Installments 8–10
pending" entries confirmed pruned from `00_metadata.json`).

## C. Wolf/Mandel/Parrent gap-fill B93–B97 — live Crossref verification (2026-11-24)

| Key | Claimed | Crossref result | Verdict |
|---|---|---|---|
| B93 | Wolf 1954, Proc. R. Soc. A 225:96–111, DOI 10.1098/rspa.1954.0189 | Resolves; title, author, journal, vol. 225, pp. 96–111 all match | REAL |
| B94 | Wolf 1955, Proc. R. Soc. A 230:246–265, DOI 10.1098/rspa.1955.0127 | Resolves; title (incl. "II."), vol. 230, pp. 246–265 match | REAL |
| B95 | Wolf 1982, JOSA 72:343–351, DOI 10.1364/JOSA.72.000343 | Resolves; title, vol. 72, p. 343 match | REAL |
| B96 | Mandel & Wolf 1965, Rev. Mod. Phys. 37:231–287, DOI 10.1103/RevModPhys.37.231 | Resolves; authors MANDEL, WOLF; vol. 37, pp. 231–287 match | REAL |
| B97 | Parrent 1959, JOSA 49:787–798, DOI 10.1364/JOSA.49.000787 | Resolves; title, vol. 49, p. 787 match | REAL |

The skipped/unverified 1948 Wolf *Proc. R. Soc.* papers are correctly marked
"do not cite"; Kirchhoff-1862 and Kirchhoff heat-conduction omissions remain
properly documented. No fabricated references introduced.

## D. Residual observations (non-blocking)

1. **Stale session-record flags inside installments:** "Wolf coherence
   primaries still absent" persists in dated session/continuity blocks of
   Inst-06 (~lines 797, 846), Inst-07 (~lines 1257, 1302), Inst-08 (~lines
   79, 812), Inst-09 (~lines 62, 981), Inst-10 (header KNOWN LIMITATIONS,
   ~line 484). These are historical session records; per S4 they are
   superseded by ERRATA-01's dated RESOLVED section and metadata entries —
   acceptable, but a reader browsing only installment files could be
   misled. Noted for a future v1.1 maintenance pass.
2. **Errata mechanism compliance:** installment prose was NOT silently
   edited (verified — original erroneous strings still present at all cited
   locations); ERRATA-01 is registered in `00_metadata.json` →
   `errata[]` and `audit_files[]` convention holds.
3. **`references` field** in metadata still reads "plan/BIBLIOGRAPHY.md
   (92 entries)" — should read 97 post-gap-fill. Cosmetic; corrected in this
   re-audit.
4. E-06 glossary re-baseline is a documented deviation, not a defect; the
   ~150-term glossary covers all equation-index terms.

## E. Final verdict

**All 8 MODERATE items correctly dispositioned; all 9 MINOR items
dispositioned; Wolf gap genuinely filled with five verified primaries.** No
CRITICAL or MAJOR issues exist. The two non-blocking residuals above are
bookkeeping/cosmetic and do not affect scientific content.

**Status transition: `audited_with_flags` → `complete_audited`.**
