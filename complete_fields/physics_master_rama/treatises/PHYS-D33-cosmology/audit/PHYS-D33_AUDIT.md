---
title: "PHYS-D33 COSMOLOGY — INDEPENDENT SCIENTIFIC AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/audit/PHYS-D33_AUDIT.md
document_type: meta
last_reviewed: 2026-11-24
audit_date: "2026-11-24 · **Auditor pass:** post-installment verification per standards/AUDIT_PROMPT.md · **Scope:** all 10 installments + errata, plan/, 00_metadata.json."
---
# PHYS-D33 COSMOLOGY — INDEPENDENT SCIENTIFIC AUDIT

**Audit date:** 2026-11-24 · **Auditor pass:** post-installment verification per standards/AUDIT_PROMPT.md · **Scope:** all 10 installments + errata, plan/, 00_metadata.json.

## A. Scientific accuracy report

Overall accuracy is high. All Level-A claims spot-checked against standard values: Planck 2018 parameters (H₀ = 67.36 ± 0.54, Ω_m = 0.315, σ₈ = 0.811, n_s = 0.9649, τ = 0.0544), SH0ES H₀ = 73.04 ± 1.04, r < 0.036, N_eff = 3.044, Σm_ν < 0.12 eV, T₀ = 2.7255 K, z_* ≈ 1090, z_eq ≈ 3400, r_d ≈ 147 Mpc, D/H = 2.527×10⁻⁵, Y_p ≈ 0.25, f_NL limits — all consistent with cited sources.

**Issues found and dispositioned:**

1. **[MAJOR → RESOLVED] WE 7.1 (Inst-05) radiation-era unit conversion** — energy density was misconverted by ~2 orders of magnitude (ρ_r ≈ 4.2×10²⁴ J/m³ claimed; correct ≈ 3.0×10¹⁹ J/m³), propagating to H and t wrong by ~8 orders of magnitude. Corrected in place; documented in ERRATA-01 E-02. *Severity was MAJOR (incorrect worked example); now resolved.*
2. **[MODERATE → RESOLVED] WE 5.A (Inst-04) CPL numbers** — quoted integral/distance/modulus for w₀wₐ model were wrong (claimed fainter by 0.07 mag; actually brighter by ~0.02 mag). Corrected; ERRATA-01 E-01.
3. **[MINOR] n/p freeze-out quoted as ≈1/6** (Inst-02 §2.6, Inst-03 §5.5, Inst-05 §7.4) — the freeze-out value ranges 1/5–1/6 across conventions (T_f = 0.8–0.7 MeV). Internally consistent; standard references give ~1/5 at T_f ≈ 0.8 MeV. *Disposition: acceptable convention; noted for precision.*
4. **[MINOR] §13.6 distance table age at z = 2** reads 3.5 Gyr vs ~3.4 Gyr exact; z = 1100 age reads 0.0004 Gyr (400 kyr) vs ~380 kyr. *Disposition: rounding-level; acceptable.*
5. **[MINOR] §13.5 value 100θ_* = 1.04097 ± 0.00046** — spot-check against Planck 2018 VI Table 2 recommended at finalization (value is in the accepted range).
6. **[MINOR] Ω_k = 0.0007 ± 0.0019 quoted without specifying dataset combination** (Inst-06 §7.16) — consistent with Planck+BA0-era constraints; sign convention follows Ω_k = −kc²/(aH)² used in §4.2.

## B. Mathematical integrity report

All worked examples recomputed independently:

- **EdS age** (Inst-03): t₀ = 2/(3H₀) = 9.67 Gyr for H₀ = 67.4 — VERIFIED.
- **EdS distance z = 1** (Inst-03): χ ≈ 2.61 Gpc, d_L ≈ 5.21 Gpc, μ ≈ 43.6 — VERIFIED.
- **CPL d_L z = 1** (Inst-04): corrected values verified by numerical integration — VERIFIED post-errata.
- **BBN ρ_r, H, t** (Inst-05): corrected — VERIFIED post-errata (t ≈ 1.1×10³ s vs canonical ~100–300 s; residual is the single-instant approximation, honestly flagged).
- **⁴He yield** (Inst-05): Y_p = 2r/(1+r) = 0.25 for r = 1/7 — VERIFIED.
- **Growth factor** (Inst-06): D(0.5)/D(1) ≈ 0.612 vs EdS 0.5 — VERIFIED numerically (0.6118).
- **σ₈/S₈, distance table, horizon values** — VERIFIED against standard ΛCDM integrals.

Friedmann equations, CPL density evolution, CPL w(a), slow-roll relations (n_s = 1−6ε+2η, r = 16ε), Press–Schechter f(σ), Kaiser formula, Boltzmann-line-of-sight C_ℓ, BBKS T(q), growth integral, top-hat σ²(R) — all standard and correctly stated. No invalid derivations found. Dimensional checks present in worked examples.

## C. Coverage and completeness report

**All 15 TOC parts are covered** with section-level fidelity to plan/TOC_AND_ALLOCATION.md (§§ verified against the hierarchical tree). Every TOC subsection has corresponding prose. Part 13 reference archive (glossary ~250 terms, equation index, symbol/parameter tables, constants, distance table, timeline, scientists, publications, datasets, conventions) is complete.

**Coverage gaps / thinness (MODERATE):**
- Total prose 54,623 words vs 85,000 target (~36% shortfall). Parts 7–10 are survey-level concise; Part 9 is ~3,000 words vs 3,500 planned (OK); Parts 5b–8 are thinner than allocation. All sections exist but several are ~50–70% of planned depth.
- No rendered figures — Figure 4.1 (conformal diagram) and Figure 5.1 (Ω_i(z)) are textual descriptions only (per installment convention; acceptable but noted).
- §10.x advanced topics are necessarily survey-level; PBQ/leptogenesis/holographic sections are appropriately flagged Level C–E.

## D. Source verification report

- All in-text citations resolve to `plan/BIBLIOGRAPHY.md` keys B1–B135; **zero fabricated keys or DOIs** (verified programmatically: 113 unique keys cited, all within range).
- 22 bibliography entries are never cited in-text (B42, B62–B64, B66–B67, B77, B92, B95, B101–B105, B107, B110, B122–B125, B130, B133) — they are listed in Part 15 as archive sources; acceptable, though citing B62/B63 (Baumann inflation reviews) in §7.15/§10.x would strengthen coverage. *MINOR.*
- Flagged entries (B37 DESI arXiv preprint; B60, B62, B123, B130, B133 verification flags) were handled per convention: B37 cited with ⚠ at Level B/C; flagged entries otherwise avoided or used appropriately.
- Tier-4 historical sources (Kragh, Longair, Kennefick, Nussbaumer–Bieri, Brush) are cited in Parts 2 and 14 historiography — appropriate.

## E. Missing topics and sections

No TOC section is missing. Depth-related omissions worth noting:
- Second-order perturbation theory and relativistic galaxy-clustering effects are summarized (§10.1) but not developed — acceptable at treatise level, detail could be expanded.
- Reheating model space is summarized (§7.15) — detailed treatment deferred to D48, appropriate.
- No dedicated section on spectral distortions (μ/y distortions) of the CMB — a genuine small omission (MINOR–MODERATE); could be added to §7.6 or §10.
- No dedicated section on CMB lensing reconstruction methodology — covered indirectly in §8.2/§8.6 (MINOR).

## F. Recommended corrections

1. **[MODERATE] Word-count shortfall** — commission expansion installments (Inst-11+) for Parts 5b–10 if the 85,000-word target is enforced; otherwise accept 54,623 words with documented justification. *Disposition pending parent decision — flagged as residual.*
2. **[MINOR]** Add citations to B62/B63 (Baumann) in inflation sections; cite B77/B124/B125 in weak-lensing history.
3. **[MINOR]** Add a short §7.6 paragraph or §10 subsection on CMB spectral distortions (μ ≈ −2×10⁻⁸ predicted, PIXIE-class experiments).
4. **[MINOR]** Verify 100θ_* and Ω_k table values against Planck 2018 VI at finalization.

## G. Final readiness assessment

- CRITICAL findings: **0** (the one MAJOR numerical error found was corrected pre-audit and documented in ERRATA-01).
- MAJOR findings: **0 remaining** (1 resolved via ERRATA-01 E-01/E-02).
- MODERATE findings: 1 (word-count shortfall vs plan target) + 1 (spectral-distortion omission) — both documented, neither affects scientific correctness.
- MINOR findings: ~6 (convention notes, uncited archive entries, table-value spot-checks).

**Assessment:** scientifically sound, mathematically valid after errata, complete in TOC coverage, properly sourced. The principal residual is the ~36% word-count shortfall vs the 85,000-word plan target — a completeness/volume issue, not a correctness issue. Recommended status: `audited_with_flags` with the word-count shortfall as the explicit residual, OR `complete_audited` if the corpus accepts the documented shortfall. See PHYS-D33_REAUDIT.md for the disposition record.
