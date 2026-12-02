---
title: "PHYSICS DOMAIN 48 — DARK SECTOR"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "(per treatise metadata)"
domain_number: 48
domain_title: Dark Sector
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: unbudgeted correction material
actual_word_count: "~2,100 (this installment only)"
completion_status: "AUDIT CORRECTIONS — RE-AUDIT PENDING"
academic_level: Graduate monograph
prerequisite_knowledge: "Installments PHYS-D48-Inst-01–11; audit/PHYS-D48_AUDIT.md finding E-02;"
---
# PHYSICS DOMAIN 48 — DARK SECTOR

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             (per treatise metadata)
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Sector
DOCUMENT TYPE:          Errata and Corrections (bibliography re-key)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      unbudgeted correction material
ACTUAL WORD COUNT:      ~2,100 (this installment only)
COMPLETION STATUS:      AUDIT CORRECTIONS — RE-AUDIT PENDING
ACADEMIC LEVEL:         Graduate monograph
PREREQUISITE KNOWLEDGE: Installments PHYS-D48-Inst-01–11; audit/PHYS-D48_AUDIT.md finding E-02;
                        plan/BIBLIOGRAPHY.md entries 274–280 (added for this errata)
PRIMARY SUBJECTS:       Bibliography-key corrections for statistics/inference citations
RELATED DOMAINS:        PHYS-D17, PHYS-D21, PHYS-D46, PHYS-D47 (statistical-methodology
                        shared language)
MATHEMATICAL REQUIREMENTS: Profile-likelihood asymptotics, CLs, look-elsewhere effect,
                        blind analysis, nested sampling, simulation-based inference,
                        emulation
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        audit/PHYS-D48_AUDIT.md (2026-11-24, finding E-02); plan/BIBLIOGRAPHY.md
                        entries 274–280 (Cowan et al. 2011; Klein & Roodman 2005; Gross &
                        Vitells 2010; Skilling 2006; Cranmer, Brehmer & Louppe 2020;
                        Lawrence et al. 2017 Mira-Titan II; Knabenhans et al. 2021
                        EuclidEmulator2); audit/BIBLIOGRAPHY_GAPS_RESOLVED_2.md
SECONDARY SOURCES:      Goodman & Witten, PRD 31, 3059 (1985) [D48-B92] — retained ONLY for
                        WIMP detection-rate claims
KNOWN LIMITATIONS:      Installment prose is NOT rewritten; this errata is authoritative for
                        citation keys wherever it conflicts with Inst-02/04/09/10/11. One
                        residual gap: no dedicated bibliography key yet covers
                        "publication of null results" policy (see R-07). Re-audit required
                        before status promotion from audited_with_flags.
NEXT INSTALLMENT:       Remaining audit errata (E-03 MACS/J0025 keys, E-04 review-level
                        keys, E-01 Part-10 expansion decision) then re-audit per
                        standards/AUDIT_PROMPT.md
```

**Errata ID:** ERRATA-02 · **Scope:** audit finding **E-02** (`audit/PHYS-D48_AUDIT.md`, MODERATE) — systematic mis-key of `[D48-B92]` (Goodman & Witten, *Phys. Rev. D* 31, 3059 (1985), a WIMP direct-detection **rate** paper) for statistics/inference/emulation/SBI/discovery-criteria claims it does not support · **Date of corrections:** 2026-11-24.

---


![PHYS-D48 Dark Matter and Dark Energy Physics: Spin-independent WIMP-nucleon σ vs mass (schematic exclusion)](assets/plots/dm_exclusion.png) <!-- asset:PHYS-D48-dm_exclusion.png -->
## 1. Purpose and convention

This installment records every re-key required by audit finding E-02. The audited installments are **not modified in their scientific prose**: they remain the historical record. Where an installment's `[src: ...]` tag and this errata conflict, **this errata is authoritative** (standards S4: corrections are dated notes, never silent edits). Readers and downstream renderers should substitute the "correct key" column for the "original key" wherever the original contains `D48-B92`/`B92` in the contexts tabulated below.

`[D48-B92]` = Goodman & Witten 1985 (bibliography entry 92) — legitimately supports **only** WIMP detection-rate / recoil-spectrum claims (e.g., the dR/dE_R rate formula context of Inst-04 §4.3.1 and the historical proposal context of Inst-02 §2.8). It does **not** support profile-likelihood/CLs methodology, blind analysis, look-elsewhere corrections, nested sampling, emulators, simulation-based inference, or discovery-criteria frameworks.

Replacement keys added to `plan/BIBLIOGRAPHY.md` (entries 274–280, verified in `audit/BIBLIOGRAPHY_GAPS_RESOLVED_2.md`):

| Key | Reference | Supports |
|-----|-----------|----------|
| D48-B274 | Cowan, Cranmer, Gross & Vitells, *Eur. Phys. J. C* 71, 1554 (2011) | Profile-likelihood asymptotics, q_μ/q₀ test statistics, CLs-style limits, Asimov sensitivity, likelihood-based discovery/limit conventions |
| D48-B275 | Klein & Roodman, *Annu. Rev. Nucl. Part. Sci.* 55, 141 (2005) | Blind-analysis protocol rationale and practice |
| D48-B276 | Gross & Vitells, *Eur. Phys. J. C* 70, 525 (2010) | Look-elsewhere effect / trial-factor corrections |
| D48-B277 | Skilling, *Bayesian Anal.* 1, 833 (2006) | Nested sampling / Bayesian evidence |
| D48-B278 | Cranmer, Brehmer & Louppe, *PNAS* 117, 30055 (2020) | Simulation-based inference (SBI) review |
| D48-B279 | Lawrence et al. (Mira-Titan II), *Astrophys. J.* 847, 50 (2017) | Matter-power-spectrum emulation (Heitmann co-author) |
| D48-B280 | Knabenhans et al. (EuclidEmulator2), *Mon. Not. R. Astron. Soc.* 505, 2840 (2021) | Survey-cosmology emulator standard |

---

## 2. Correction table — `[D48-B92]` occurrences requiring re-key

Severity: all **MODERATE** (citation-integrity, not scientific-error). "Original key" shows the full `src:` tag as written; "correct key" is the substituted tag.

### PHYS-D48-Inst-09.md

| # | File / section (line) | Original key | Correct key | Rationale |
|---|----------------------|--------------|-------------|-----------|
| R-01 | Inst-09 §8.2.1 Binned Poisson likelihoods (L249) | `[D48-B92, B93, B102–B105]` | `[D48-B274, B93, B102–B105]` | B92 supports the rate *normalization* context only; the likelihood methodology (Poisson likelihood + Gaussian constraint terms) is Cowan et al. 2011 territory. B93 (Lewin & Smith rate formulas) and B102–B105 (experiment papers) retained. |
| R-02 | Inst-09 §8.2.2 Profile likelihood and limit-setting (L260) | `[D48-B92, B102]` | `[D48-B274, B102]` | Profile-likelihood ratio q_μ and CLs/CLs+b prescriptions are exactly the asymptotic-formulae content of Cowan et al. 2011 (B274). B102 (LZ) retained as experimental exemplar. |
| R-03 | Inst-09 §8.2.2 (L264) | `[D48-B92]` | `[D48-B274]` | Bayesian-vs-CLs limit convention dependence on prior choice for μ — likelihood-based limit methodology → B274. |
| R-04 | Inst-09 §8.2.2 (L267) | `[D48-B92]` | `[D48-B274, D48-B276]` | 5σ discovery threshold on q₀ (B274 asymptotics) plus explicit look-elsewhere inflation of significances (B276 trial factors). |
| R-05 | Inst-09 §8.2.5 Signal-plus-background modeling (L312) | `[D48-B92, B102]` | `[D48-B275, B102]` | "Analysis blinding extended to analysis multiplicity" — blind-analysis discipline → Klein & Roodman 2005 (B275). |
| R-06 | Inst-09 §8.7.4 Statistical culture (L817) | `[D48-B92, B267, B273]` | `[D48-B275, D48-B276, B267, B273]` | Composite claim: blind analysis (B275), trial-factor/LEE computation (B276), pre-registration and null-publication norms have **no dedicated key** — B267 (CheckMATE reinterpretation) and B273 (lab infrastructure) retained as adjacent coverage. **Residual gap flagged:** consider a dedicated key for publication-of-nulls policy (e.g., a collaboration data-policy or journal-policy reference) at next bibliography revision. |

### PHYS-D48-Inst-10.md

| # | File / section (line) | Original key | Correct key | Rationale |
|---|----------------------|--------------|-------------|-----------|
| R-07 | Inst-10 §9.1.4 The model-building pipeline (L208) | `[D48-B267, B268, B92]` | `[D48-B267, B268, D48-B277]` | "MultiNest/UltraNest-class nested samplers" — nested sampling → Skilling 2006 (B277). B267 (CheckMATE) and B268 retained. |
| R-08 | Inst-10 §9.3.3 Emulators and surrogate inference (L325) | `[D48-B92, B141–B144]` | `[D48-B279, D48-B280, B141–B144]` | Emulator methodology (matter power spectrum, halo mass function, galaxy properties to percent level) → Mira-Titan II (B279; Heitmann co-author) and EuclidEmulator2 (B280). B141–B144 (simulation papers) retained. |
| R-09 | Inst-10 §9.3.3 (L328) | `[D48-B92, B164]` | `[D48-B280, B164]` | "Euclid/BACCO-class emulators" — EuclidEmulator2 (B280) is the direct survey-cosmology emulator key. BACCO-class tools have no dedicated entry; B280 is the closest verified key. B164 (Euclid forecast) retained. |
| R-10 | Inst-10 §9.5.3 Computing and machine learning (L501) | `[D48-B92, D48-B108]` | `[D48-B108]` | Claim is ML event reconstruction / background discrimination in rare-event detectors — a detector-ML claim covered by B108 (detector-technology review). B92 is not an ML source and no B274–B280 key covers generic ML event reconstruction → **drop B92, no replacement**. |
| R-11 | Inst-10 §9.5.3 (L503) | `[D48-B92]` | `[D48-B277, D48-B278, D48-B279, D48-B280]` | "Bayesian inference infrastructure (nested sampling, emulators, simulation-based inference)" — one-to-one mapping: B277 nested sampling, B278 SBI, B279+B280 emulators. |
| R-12 | Inst-10 §9.6.4 The dark sector as a testbed for methodology (L566) | `[D48-B92, D48-B267, D48-B273]` | `[D48-B275, D48-B278, D48-B267, D48-B273]` | Methodology-diffusion claim citing blind analysis (B275) and SBI/emulator-based inference (B278) pioneered in dark-sector contexts. B267/B273 retained. |
| R-13 | Inst-10 §10.10.2 Machine learning and SBI (L1002) | `[D48-B92]` | `[D48-B278]` | SBI methodology — likelihood-free parameter→data learning → Cranmer, Brehmer & Louppe 2020 (B278). |
| R-14 | Inst-10 §10.10.2 (L1005) | `[D48-B92, D48-B141–B144]` | `[D48-B278, D48-B141–B144]` | Full Bayesian inference using the simulation itself as forward model → B278. Simulation papers B141–B144 retained. |
| R-15 | Inst-10 §10.10.2 (L1007) | `[D48-B92]` | `[D48-B278]` | "Forward models are expensive but well-defined" as SBI testbed criterion → B278. |
| R-16 | Inst-10 §12.11 What would constitute a decisive discovery? (L1272) | `[D48-B92, D48-B210]` | `[D48-B274, D48-B276, D48-B210]` | Pre-registered discovery criteria: ≥5σ after look-elsewhere correction → B274 (significance/asymptotics) + B276 (LEE correction). B210 (US Cosmic Visions) retained. |
| R-17 | Inst-10 §12.11 (L1278) | `[D48-B92, B210]` | `[D48-B274, D48-B276, B210]` | Same discovery-criteria framework claim → B274 + B276 + B210. |
| R-18 | Inst-10 §13.2 Equation index (L1331) | `[00_metadata.json, D48-B92]` | `[00_metadata.json, D48-B274]` | Index entry covers "Poisson likelihood, profile-likelihood ratio" among the equation list — the statistics anchor is B274 (Cowan), not B92. |
| R-19 | Inst-10 §14.8 The final assessment (L1580) | `[D48-B92, D48-B267, D48-B273]` | `[D48-B275, D48-B278, D48-B267, D48-B273]` | "Methodology … template for all of precision science" citing blind analysis (B275) and emulator-based/SBI inference (B278). B267/B273 retained. |

---

## 3. `[D48-B92]` occurrences reviewed and RETAINED (no re-key)

These citations are legitimate WIMP detection-rate / modulation-prediction contexts and must keep B92:

| # | File / section (line) | Key as written | Why retained |
|---|----------------------|----------------|--------------|
| K-01 | Inst-02 §2.8 (L185) | `[D48-B91, D48-B92]` | Historical claim: Drukier–Freese and Goodman–Witten 1985 made the WIMP nuclear-recoil detection proposal — exactly what B92 is. |
| K-02 | Inst-04 §4.3.1 (L60) | `[D48-B92]` (inline) | Standard dR/dE_R rate formula — the canonical Goodman & Witten detection-rate result. |
| K-03 | Inst-09 §8.2.4 Annual-modulation Fourier tests (L287, key split across line break as `[D48-B15,` / `B92]`) | `[D48-B15, B92]` | June-2 modulation-phase prediction from Earth's orbital velocity through the DM halo — WIMP-rate/modulation context. |
| K-04 | Inst-09 §8.2.7 Worked example — modulation-amplitude significance (L381) | `[D48-B92, B94–B96]` | DAMA modulation amplitude/rate calculation — detection-rate methodology with unit check; B94–B96 are the DAMA/COSINE experiment keys. |
| K-05 | Inst-09 §8.3.6 S₈ error budget figure source (L474) | `B92–B96` inside `[D48-B27, B92–B96, B102–B108, B128–B136, B213]` | B92 appears only as the first member of the detection-probe reference *range* B92–B96 in a multi-probe systematics-budget figure; the claim is not a statistics-methodology claim. Borderline but retained — flagged for re-audit discretion. |

## 4. Related annotation — Inst-11-EXPANSION pending-key placeholders

`PHYS-D48-Inst-11-EXPANSION.md` (~L685–695, SBI/emulation discussion) contains inline "[pending key: …]" placeholders that anticipated this errata, including an explicit note that "B92 is a WIMP-rate reference, not an SBI source." The now-available resolutions are:

- "[pending key: Cranmer, Brehmer & Louppe 2020 PNAS and follow-ups]" → **D48-B278**
- "[pending key: emulator primary references]" (BACCO/EuclidEmulator2-class, ~1% matter-power accuracy) → **D48-B280** (EuclidEmulator2; BACCO proper remains unkeyed)
- "review-level via B92 flagged per audit E-02" → remove B92 reliance per this table

Prose is not edited; this note records the intended resolution for the re-audit.

## 5. Summary

- **Occurrences of `[D48-B92]`/`B92` scanned:** 25 citation sites across Inst-02, -04, -09, -10, -11 (including one line-broken key and one range member).
- **Re-keyed:** 19 sites (R-01…R-19) → statistics/inference keys D48-B274–B280.
- **Retained as legitimate WIMP-rate citations:** 5 sites (K-01…K-05).
- **No-fit flags:** R-06 partial gap — publication-of-nulls policy has no dedicated key (B267/B273 retained as adjacent coverage); R-09 BACCO-class emulator has no dedicated key (B280 closest); R-10 ML event-reconstruction claim required *dropping* B92 rather than substituting (no B274–B280 key covers generic detector ML).
- **Bibliography state:** `plan/BIBLIOGRAPHY.md` now carries 304 entries; statistics/inference primaries B274–B280 were added specifically for this errata per `audit/BIBLIOGRAPHY_GAPS_RESOLVED_2.md`.

**Status:** corrections recorded 2026-11-24; treatise `status` remains `audited_with_flags` pending re-audit (E-02 disposition: resolved-in-errata, awaiting auditor sign-off).
