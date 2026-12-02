---
title: "PHYS-D17 GENERAL RELATIVITY — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/audit/PHYS-D17_AUDIT.md
document_type: meta
last_reviewed: 2026-11-25
audit_date: "2026-11-25 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-installment Stage 3)"
scope: "all 10 installments (54,375 words), `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`"
---
# PHYS-D17 GENERAL RELATIVITY — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-25 · **Auditor:** independent pass per `standards/AUDIT_PROMPT.md` (post-installment Stage 3)
**Scope:** all 10 installments (54,375 words), `plan/TOC_AND_ALLOCATION.md`, `plan/BIBLIOGRAPHY.md`, `00_metadata.json`

---

## A. Scientific accuracy report

Overall accuracy is high: the conceptual treatment of GR (geometry, field equations, Newtonian limit, exact solutions, phenomena, experiments) is sound and appropriately hedged with evidence levels A–E. Issues found:

| # | Section | Finding | Severity |
|---|---------|---------|----------|
| A1 | Inst-03, Worked Example 5 (§4.x consolidated) | **Tidal-acceleration arithmetic is wrong in three places.** (i) Earth surface, $L=1$ m: printed $4.9\times10^{-7}$ m/s²; correct value is $2GM_\oplus L/r^3 = 3.07\times10^{-6}$ m/s² (factor ~6.3 low). (ii) Solar-mass BH at $r=10r_s=29.5$ km: printed $3.4\times10^{3}$ m/s² (~350 g); correct value is $1.03\times10^{7}$ m/s² (~$10^{6}$ g) — off by ~3000×. (iii) Interpretation claims horizon tidal field "~$10^{8}$ g" for a solar-mass hole across a human body — correct is ~$1.8\times10^{9}$ g (for 1.7 m); and "$10^{9}M_\odot$ horizon crossing ~$10^{-3}$ g" — correct scaling gives ~$1.8\times10^{-9}$ g; the $10^{-3}$ g figure corresponds to $10^{6}M_\odot$ (Sgr A* scale), not $10^{9}M_\odot$. The qualitative conclusion (stellar BHs are lethal, supermassive are gentle) survives, but every displayed number is incorrect. | **MAJOR** |
| A2 | Inst-02, Worked Example 2 (GPS redshift) | The displayed intermediate $\frac{GM_\oplus/c^2}{r_e\,r_o}$ is dimensionally wrong (product of radii in the denominator, not a difference of reciprocals) and numerically gives neither $2.6\times10^{-10}$ (printed) nor the correct $5.28\times10^{-10}$. The final values ($+45$ μs/day GR, $-7$ μs/day SR, net $+38$ μs/day) are correct and consistent with $5.28\times10^{-10}\times86{,}400$ s. | **MODERATE** |
| A3 | Inst-07 §7.10 | The SI tidal formula was handled correctly ($\Delta a = 2GML/r^3$, no $c^{-2}$ in SI form), but an earlier draft expression $2GM/(c^2r^3)L$ was shown and explicitly retracted in-line — acceptable pedagogy, though it adds clutter. No error in final numbers. | MINOR |
| A4 | Throughout | Claims about future/marginal status (LISA, space clocks, atom interferometry EP tests, PTA "evidence" vs "detection") are consistently Level B and correctly boundary-flagged to D33/D34/D35/D42/D44/D46/D47/D48. No theory/observation confusion found. | — |

No fabricated references, no invented physics, no misrepresented laws detected. Historical claims (Entwurf, Nov 1915 priority, 1919 eclipse, Hulse–Taylor, GP-B, EHT, LIGO) are accurate at the level stated.

## B. Mathematical integrity report

Recomputed worked examples:

- **Inst-01 WE1** Schwarzschild radius: $2GM_\odot/c^2 = 2.95$ km ✓
- **Inst-02 WE2** GPS redshift: correct value $5.28\times10^{-10}$; printed intermediate wrong (see A2) — **MODERATE**
- **Inst-03 WE5** tidal forces: three numeric errors (see A1) — **MAJOR**
- **Inst-04 WE4.6** $g_{00}$ at Earth surface: $-1+1.39\times10^{-9}$, redshift $6.96\times10^{-10}$ ✓
- **Inst-04 WE5.2** ISCO energy $E/\mu c^2 = (1-2x)/\sqrt{1-3x}$ at $x=1/6$ → $0.9428$ ✓
- **Inst-05 WE5.6** junction-condition units $[S]=c^4[K]/G$ → J m⁻²; $8\pi G S_{\tau\tau}/c^4 \approx 1.9\times10^{-22}$ m⁻¹ ✓; shell mass $4\pi R^2\sigma \approx 1.3\times10^{17}$ kg ✓
- **Inst-05 WE6.1** light deflection: Newtonian $4.25\times10^{-6}$ rad, GR $8.49\times10^{-6}$ rad = $1.75''$ ✓
- **Inst-06 §7.1** Mercury: $\Delta\omega = 42.97''$/century from $6\pi GM/(c^2a(1-e^2))$ with $a=5.7909\times10^{10}$ m, $1-e^2=0.95772$, $415.2$ orbits/century ✓
- **Inst-07** redshift, GPS decomposition, Lense–Thirring/geodetic magnitudes, ISCO/photon sphere/marginally-bound radii, quadrupole and binary-inspiral formulas, Shapiro delay — all verified dimensionally and numerically ✓
- **Inst-08–10** contain no new numerical worked examples requiring recomputation (survey/synthesis/archive content) ✓

Dimensional analyses are consistently correct except A1/A2 above. Equation catalog (§13.2) matches in-text equations.

## C. Coverage and completeness report

- All 15 TOC parts and all enumerated sections (§§1.1–15.5) are present — verified by heading scan.
- **Total words: 54,375** — within the acceptable 50k–100k band but **32% below the 80,000 nominal target**. Parts 9–15 are necessarily more compact (applications, advanced topics, synthesis, bibliography carry less derivational prose than Parts 1–8). Assessment: coverage is complete; depth in Parts 9–10 is adequate for a survey-level treatment but thinner than Parts 3–8. **MODERATE** (under-target; recommend noting as accepted variance or expanding Part 10 topics if a future revision occurs).
- Installment structure deviates from the original 9-installment plan (10 installments used); TOC updated accordingly. Not an error — recorded for traceability.
- No missing fundamental topics: EP hierarchy, PPN, junction conditions, Petrov, singularity theorems, positive mass theorem, asymptotic structure, spin-weighted harmonics, all experimental tests, open problems — all present.

## D. Source verification report

- Programmatic check: all `[D17-Bnn]` citations in installments resolve to keys 1–60 in `plan/BIBLIOGRAPHY.md`; **zero out-of-range or fabricated keys** after correction of `-crossref` pseudo-keys introduced during generation (fixed in place before audit; see F2).
- Bibliography itself: 60 entries, all real works with stable identifiers where available; Tier-1 primary sources correctly identified (Einstein 1916 DOI 10.1002/andp.19163540702, Kerr PRL 11 (1963) 237, Hulse–Taylor ApJ 195 (1975) L51, etc.). Spot-checked entries are accurate.
- **Bibliography gaps (noted, not blocking):** no dedicated quantum-gravity/loop-quantum-gravity source (D46 deferred by design); no dedicated cosmology text (D33 deferred by design); no dedicated numerical-relativity monograph beyond Gourgoulhon (D42 deferred). These are intentional boundary deferrals, but a reader wanting QG context must consult the related domains — acceptable per `boundary_rulings`.
- Living Reviews citations (B42, B43, B55) are appropriate for current-status claims.

## E. Missing topics and sections

- **None blocking.** Optional enrichments for a future revision: (i) Newman–Penrose formalism is named but not developed (§10.8 gives Petrov classification without the NP machinery — acceptable at this level); (ii) gravitational-wave memory is stated but not derived (§10.7, appropriately deferred to D35); (iii) the positive mass theorem is stated with proof sketches only (§10.9 — appropriate); (iv) Part 13 glossary lists ~200 terms but several entries are single-line — adequate for an index-style archive.
- Historical coverage (§2.x) is thorough through the modern era; the priority dispute, Entwurf, and 1919 eclipse historiography are handled with appropriate caution.

## F. Recommended corrections

- **F1 (MAJOR):** Correct Inst-03 Worked Example 5 numbers → see `installments/PHYS-D17-ERRATA-01.md`.
- **F2 (MODERATE, resolved pre-audit):** Inst-02 WE2 intermediate formula/number → corrected in errata (prose left untouched per S4).
- **F3 (MINOR, resolved pre-audit):** invalid `[D17-Bnn-crossref]` pseudo-keys and single-digit `[D17-Bn]` keys normalized to the `[D17-Bnn]` scheme — mechanical citation-format fixes applied 2026-11-25, recorded here for traceability. No scientific content changed.
- **F4 (MODERATE):** word count 54,375 vs 80,000 target — disposition: **accepted variance**; all TOC content covered, band requirement (50k–100k) met. No action required unless the corpus standard demands the full target.
- **F5 (MINOR):** `00_metadata.json` previously listed 9 planned installments; now 10 — updated. TOC word-mapping table appended.

## G. Final readiness assessment

**READY WITH FLAGS → dispositioned.** One MAJOR finding (Inst-03 WE5 arithmetic) and one MODERATE finding (Inst-02 WE2 intermediate) are corrected via dated errata `PHYS-D17-ERRATA-01.md` per S4 protocol (original installment prose preserved). All citation keys verified. Coverage complete. Word count within acceptable band. After errata disposition, status may proceed to `complete_audited` per the reaudit.
