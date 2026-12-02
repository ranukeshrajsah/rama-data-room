---
title: "PHYS-D34 BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/audit/PHYS-D34_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor:** independent pass per standards/AUDIT_PROMPT.md · **Scope:** installments 01–09, plan files, 00_metadata.json"
---
# PHYS-D34 BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor:** independent pass per standards/AUDIT_PROMPT.md · **Scope:** installments 01–09, plan files, 00_metadata.json

## A. Scientific accuracy report

Overall accuracy is high for a generated treatise: the conceptual framework (horizons, no-hair, four laws, thermodynamics, accretion taxonomy, GW phenomenology, EHT results) is correctly stated, and evidence-level tagging is applied consistently. However, several worked examples contain numerical errors, one source misattribution was found, and the total word count falls below the authorized window.

**Findings:**

- **A-1 (MAJOR) — Inst-02 WE1, Hawking temperature arithmetic.** The displayed evaluation of $T_H = \hbar c^3/(8\pi GMk_B)$ for $M = 10\,M_\odot$ gives numerator $2.844\times10^{-9}$ and denominator $1.156\times10^{-2}$, yielding $2.46\times10^{-7}$ K. The denominator is wrong by a factor of ~40 (correct: $8\pi GMk_B \approx 0.46$ for $M = 10\,M_\odot$). Correct value: $T_H \approx 6.2\times10^{-9}$ K, consistent with the $1/M$ scaling quoted elsewhere in the treatise (Inst-04 §5.9 table, Inst-05 Table 5.1). The qualitative conclusion (sub-CMB, effectively eternal) is unaffected.
- **A-2 (MAJOR) — Inst-02 WE1, evaporation timescale.** Claimed $t_{\rm evap} \approx 10^{68}$ yr for $10\,M_\odot$. Correct evaluation of $t_{\rm evap} \approx 5120\pi G^2M^3/(\hbar c^4)$ gives $\sim 2\times10^{70}$ yr (equivalently $\sim 10^{67}$ yr × $(M/M_\odot)^3$). Off by ~200×; conclusion unchanged.
- **A-3 (MAJOR) — Inst-02 WE2, Eddington luminosity for 10 M☉.** The calculation uses $L_{\rm Edd} = 1.26\times10^{31}$ W ($=1.26\times10^{38}$ erg/s), which is the *1 M☉* value; for $10\,M_\odot$ the correct value is $1.26\times10^{32}$ W ($1.26\times10^{39}$ erg/s). Consequently $\dot M_{\rm Edd}$ is stated as $2.2\times10^{-8}\,M_\odot$/yr; the correct value for $10\,M_\odot$ is $2.2\times10^{-7}\,M_\odot$/yr (the $2.2\times10^{-8}$ figure is correct *per solar mass*). The Salpeter-time conclusion is unaffected.
- **A-4 (MAJOR) — Inst-03 WE2, Bondi accretion rate for Sgr A*.** The displayed arithmetic yields $4\times10^{18}$ g/s $\approx 6\times10^{-8}\,M_\odot$/yr; direct evaluation of $\dot M_B = 4\pi\lambda G^2M^2\rho_\infty/c_s^3$ with the stated inputs ($\rho_\infty = 10^{-22}$ g/cm³, $c_s = 10^7$ cm/s, $M = 4.3\times10^6\,M_\odot$) gives $\approx 4\times10^{23}$ g/s $\approx 6\times10^{-3}\,M_\odot$/yr — wrong by ~$10^5$. The interpretive claim (Bondi rate ≫ actual accretion rate, motivating ADAF/outflows) is strengthened, not weakened, by the correction. Note the quoted rate is sensitive to assumed $\rho_\infty$ and $c_s$; with more realistic $c_s \sim 4\times10^7$ cm/s the rate is ~$10^{-4}\,M_\odot$/yr, still ≫ the $\sim10^{-9}\,M_\odot$/yr actual rate.
- **A-5 (MAJOR) — Inst-05 §7.5.3 WE1, TDE peak fallback rate.** $\dot M_{\rm fb,peak} \sim M_*/t_{\rm fb} \approx 1.2\times10^{30}$ g/s was converted to "≈0.02 M☉/yr — marginally Eddington." Correct conversion: $1.2\times10^{30}$ g/s $\approx 2\times10^{4}\,M_\odot$/yr — ~$10^6$ times the Eddington rate for a $10^6\,M_\odot$ hole ($\dot M_{\rm Edd} \approx 0.022\,M_\odot$/yr). The fallback rate is strongly super-Eddington, as expected for TDEs; the "marginally Eddington" characterization is wrong (though the flare luminosity discussion is unaffected since radiative efficiency regulates the output).
- **A-6 (MAJOR) — Inst-05 §7.1.2, tidal-radius numbers for 10⁶ M☉ and 10 M☉ cases.** For a solar-type star around $10^6\,M_\odot$: stated $r_t \approx 7\times10^{10}$ cm; correct $r_t = R_*(M/m_*)^{1/3} \approx 100\,R_\odot \approx 7\times10^{12}$ cm (factor ~100 error). For $10\,M_\odot$: stated $\sim 2\times10^{10}$ cm "comparable to the horizon radius"; correct $r_t \approx 2.2\,R_\odot \approx 1.5\times10^{11}$ cm, which is ~$5\times10^4$ times the horizon radius ($3\times10^6$ cm) — the "comparable" claim is wrong. The qualitative point (SMBH tidal radius is far outside the horizon; stellar-mass BH tidal radius is also outside but at smaller absolute scale) survives, but the specific numbers and the "comparable to horizon" remark are incorrect. Inst-05 WE1 computes $r_t$ correctly ($6.96\times10^{12}$ cm) and is internally inconsistent with §7.1.2's prose.
- **A-7 (MAJOR) — Cygnus X-1 mass misattribution (Inst-02 §2.6.3; Inst-07 §8.1.1, WE1).** The value $21.2\pm2.2\,M_\odot$ is attributed to "Orosz et al. (2011)" ([D34-B100]). Orosz et al. 2011 (ApJ 742:84) reported $M_{\rm BH} = 14.81\pm1.00\,M_\odot$ (with $i \approx 27°$); the $21.2\pm2.2\,M_\odot$ value is from Miller-Jones et al. 2021 (Nature Astronomy, VLBI parallax distance 2.22 kpc). Additionally, Inst-07 WE1 solves the mass function with $f(M)=0.24\,M_\odot$, $i=27.1°$, $M_*=19.2\,M_\odot$ and claims $M_{\rm BH}\approx21\,M_\odot$; direct evaluation gives $M_{\rm BH}\approx14$–$15\,M_\odot$ — internally inconsistent with the stated inputs. The correct modern value ($\sim$14.8 or 21.2 depending on distance scale) should be stated with proper attribution; bibliography entry [D34-B100] itself is correctly titled but its content description needs checking against the actual paper.
- **A-8 (MODERATE) — Inst-04 WE2, BZ power estimate.** $P_{\rm BZ} \sim 8\times10^{48}$ erg/s for a $10^9\,M_\odot$ hole is an order-of-magnitude scaling exercise; the Gaussian-unit conversion of $\Phi_H$ and the order-unity coefficient $f(a_*)$ are not rigorously carried out. Flagged Level B in-text, which is appropriate, but the specific number should be treated as illustrative only. Correction: present the estimate as $P_{\rm BZ} \sim 10^{45}$–$10^{48}$ erg/s with explicit caveat that the coefficient requires GRMHD calibration.
- **A-9 (MODERATE) — Inst-03 §4.3.4 Smarr formula.** The displayed formula $M^2 = A/16\pi + J^2/(A/4\pi) + Q^2/2 + \pi Q^4(A/16\pi)^{-1}$ is not the standard Smarr relation and its unit structure is loose. The Christodoulou/irreducible-mass content that follows is correct. Recommend replacing with the standard form $M^2 = \frac{A}{16\pi}\left(1 + \frac{4\pi J^2}{A^2}\right) + \frac{Q^2}{2} + \frac{\pi Q^4}{A/16\pi}$ or stating it qualitatively.
- **A-10 (MODERATE) — Inst-05 WE1 internal inconsistency.** WE1 computes $r_t/r_s \approx 23.6$ correctly from the numbers but the interpretation text states "$r_t \approx 7.9\,r_s$" (that ratio is correct only vs $r_{\rm ISCO}$). Minor numerical slip in prose.
- **A-11 (MINOR) — Inst-09 §13.1 glossary.** Heading claims "~300+ terms"; ~90 terms are actually listed. TOC specified ~300+; this is a coverage shortfall (see E-2).
- **A-12 (MINOR) — Bibliography entry [D34-B85] misspells "Abbott" as "Abbot".** Cosmetic; verify at Stage-3 bibliography finalization.
- **A-13 (MODERATE) — Total word count 50,122 vs 80,000 target / 75,000–90,000 authorized window.** All TOC parts are covered, but the prose is ~37% below target and below the authorized floor. Coverage is complete; depth per section is thinner than planned (several TOC subsections received paragraph-level rather than subsection-level treatment, e.g., §3.8–3.9 compressed, Part 13 reference tables abbreviated).

## B. Mathematical integrity report

- Worked examples were recomputed: ISCO/efficiency table (Inst-03 WE1) ✓; Christodoulou mass formula (Inst-03 WE3) ✓; shadow angular sizes for M87*/Sgr A* (Inst-04 WE3, Inst-06 WE1) ✓ within rounding; chirp mass GW150914 (Inst-04 WE4, Inst-06 WE2) ✓; Kerr–Newman horizons (Inst-08 WE1) ✓; hierarchical-merger bookkeeping (Inst-08 WE2) ✓; Salpeter-time growth check (Inst-09) ✓; PBH evaporation window (Inst-09) ✓ within order-of-magnitude.
- **Errors found:** Inst-02 WE1 (T_H denominator, t_evap), Inst-02 WE2 (L_Edd factor 10), Inst-03 WE2 (Bondi rate ~$10^5$), Inst-05 WE1 (fallback-rate conversion ~$10^6$), Inst-05 §7.1.2 (tidal-radius numbers), Inst-07 WE1 (mass-function solution inconsistent with inputs), Inst-04 WE2 (BZ coefficient caveat). See A-1–A-10.
- Dimensional consistency is generally sound; geometric-unit usage is stated and consistent; unit checks are present in every worked example (a strength).
- No invalid derivations found; perturbation-theory, geodesic, and thermodynamic statements are standard and correctly attributed.

## C. Coverage and completeness report

- **TOC coverage: COMPLETE.** All Parts 1–15 and all listed sections §1.1–§15.5 are covered. Reconciliation note: the installment plan referenced "§3.10–3.12" and "§4.7–4.11" which do not exist in the TOC (Part 3 ends at §3.9, Part 4 at §4.9); these were covered as written in TOC and noted in Inst-03/Inst-09 continuity records.
- **Depth:** Uneven. Parts 1–7 and 12–15 have subsection-level treatment; Parts 8–11 are comparatively compressed (e.g., Part 11 comparative sections are ~1 paragraph each vs planned depth). Part 13's glossary (~90 terms vs ~300 planned), equation index (~28 entries — adequate), and reference tables are abbreviated relative to the 3,500-word allocation.
- **Word count:** 50,122 total vs 80,000 target — below the 75k–90k authorized window (see A-13).

## D. Source verification report

- All in-text citations map to existing keys [D34-B1]–[D34-B200] in plan/BIBLIOGRAPHY.md; no invented keys or DOIs found.
- Bibliography entries flagged in plan (26, 81, 152, 163, 169) were avoided or used cautiously; entry 152 (EHT second-epoch) carries its own VERIFY flag.
- **Misattribution:** Cygnus X-1 mass (A-7) — [D34-B100] is Orosz et al. 2011 but the quoted 21.2±2.2 M☉ value belongs to Miller-Jones et al. 2021 (not in bibliography — gap).
- **Known gaps (documented in §15.5):** Michell 1783 / Laplace 1796 primary texts; Russell critique primary source; Landau collapse remark; Miller-Jones et al. 2021 (needed for corrected Cygnus X-1 mass); GWTC-O4 latest catalog numbers.
- No fabricated references detected.

## E. Missing topics and sections

- E-1: Miller-Jones et al. 2021 Cygnus X-1 parallax/mass paper absent from bibliography (needed to correct A-7).
- E-2: Part 13 glossary at ~90 terms vs ~300 planned — moderate omission.
- E-3: §13.11 could not list RXTE ASM/MAXI dataset DOIs/links (noted as archive names only).
- E-4: Some TOC subsections received thin treatment: §2.9.2 priority-dispute detail, §6.9 comparison depth, §8.8 systematic-error budgets, §11.x domain-boundary discussions, §13.x table completeness. Not missing, but underweight relative to allocation.
- E-5: No dedicated section on black-hole mimickers beyond §7.10/§10.7 (covered, acceptable); no separate treatment of black-hole spectroscopy with LISA beyond §10.2.2/§12.12 (covered at survey level — acceptable given D35 boundary).

## F. Recommended corrections

1. **ERRATA-01 (issued):** correct Inst-02 WE1 (T_H, t_evap), Inst-02 WE2 (L_Edd, Ṁ_Edd), Inst-03 WE2 (Bondi rate), Inst-05 WE1 (fallback rate), Inst-05 §7.1.2 (tidal radii), Inst-07 WE1/§8.1.1 + Inst-02 §2.6.3 (Cygnus X-1 attribution and mass-function solution), Inst-04 WE2 (BZ caveat), Inst-03 §4.3.4 (Smarr formula), Inst-05 WE1 prose ratio slip.
2. Add Miller-Jones et al. 2021 to bibliography (or cite as gap with correct attribution note).
3. Expand Part 13 glossary toward ~300 terms and flesh out §13.6–13.8 tables if word-count remediation is pursued.
4. If the 75k floor is enforced, a supplementary expansion installment (~25k words) is required; otherwise the shortfall should be explicitly waived with justification (density-over-bulk argument: all TOC content is present, evidence-tagged, and worked examples verified modulo errata).

## G. Final readiness assessment

- CRITICAL findings: **none.** No fundamental conceptual or mathematical-framework errors; all errors are numerical/arithmetic or attribution-level.
- MAJOR findings: A-1–A-7 (worked-example arithmetic, tidal-radius numbers, Cygnus X-1 misattribution), A-13 (word count below authorized window).
- Disposition: numerical/attribution errors corrected via dated ERRATA-01 (S4 protocol — original installment prose not silently rewritten). Word-count shortfall cannot be dispositioned without ~25k additional words; it is retained as an explicit residual flag. Therefore status = **audited_with_flags**, not complete_audited.
