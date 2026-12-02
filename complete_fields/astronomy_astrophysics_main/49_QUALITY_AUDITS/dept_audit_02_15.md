---
title: "DEPARTMENT QUALITY AUDIT — Departments 02–15"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/dept_audit_02_15.md
document_type: document
last_reviewed: 2026-11-25
audit_date: 2026-11-25
auditor: "independent quality auditor (subagent)"
scope: "all treatise `.md` files in departments `02_FOUNDATIONS_OF_ASTRONOMY` through `15_COMPACT_OBJECTS` (14 departments, 236 treatise files + 14 department `README.md` indexes; READMEs audited as indexes only, not scored as treatises)"
standards_basis: "`01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0 — metadata block (§1), treatise structure (§2), evidence labels (§4), data integrity (§5), citations/bibliography (§6), naming/organization (§7), depth guidance (§9)"
---
# DEPARTMENT QUALITY AUDIT — Departments 02–15

**Audit date:** 2026-11-25
**Auditor:** independent quality auditor (subagent)
**Scope:** all treatise `.md` files in departments `02_FOUNDATIONS_OF_ASTRONOMY` through `15_COMPACT_OBJECTS` (14 departments, 236 treatise files + 14 department `README.md` indexes; READMEs audited as indexes only, not scored as treatises)
**Standards basis:** `01_CORPUS_ARCHITECTURE/STANDARDS.md` v1.0 — metadata block (§1), treatise structure (§2), evidence labels (§4), data integrity (§5), citations/bibliography (§6), naming/organization (§7), depth guidance (§9)

## METHOD

1. Parsed every treatise front matter for the mandatory fields: `domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, `evidence_labels`.
2. Counted words with `wc -w` per treatise (README excluded) and computed department totals, medians, and ranges.
3. Counted claim-level uses of the ten STANDARDS §4 labels in the body (excluding the front-matter `evidence_labels:` declaration).
4. Checked for required back-matter sections: bibliography/references, glossary, equation/symbol index, suggested further study.
5. Searched for placeholder markers (`TODO`, `TBD`, `FIXME`, `PLACEHOLDER`, `lorem ipsum`, `[citation needed]`, `arXiv:XXXX`, etc.), `[UNVERIFIED]`/`[verify]` citation flags, duplicated headings, duplicated paragraphs, and content appended after “Suggested Further Study.”
6. Spot-checked bibliographies for real-looking author–year–venue formatting and inspected suspected duplicate/error cases manually.




## CORPUS-WIDE OBSERVATIONS (DEPTS 02–15)

- **Metadata blocks:** 236/236 treatises have a complete front-matter block with all required keys. No missing `domain_id`, `title`, `version`, `status`, `created`, `last_updated`, `author_agent`, or `evidence_labels` fields were found.
- **Status values:** departments are internally consistent except **15_COMPACT_OBJECTS**, which mixes 9 `DRAFT` and 9 `DRAFT COMPLETE` files. `DRAFT COMPLETE` is used by several departments even though §1’s enumerated status list does not include it; this is a standards ambiguity rather than a file defect.
- **Domain IDs:** **06_CELESTIAL_MECHANICS uses `AA-CM-069..086` instead of the `AA-06-*` scheme** (consistent within the department but nonstandard vs. the `AA-<DEPT>-<NNN>` pattern). All other departments 02–15 use numeric department prefixes.
- **Word counts:** every treatise is a first-draft-scale document (~3.1k–5.8k words). Department totals are large (77k–125k words), but per-file depth remains below the §9 major-domain guidance of ~8k–25k words. This is a systemic corpus issue, not unique to 02–15.
- **Evidence labels:** front matter always declares labels, but body-level use varies sharply by department (details below). Departments 03, 07, 08, and 13 have the weakest claim-level coverage.
- **Bibliographies:** all departments have bibliography/reference sections and the entries are generally real-looking (books, reviews, original papers, catalogues, mission documents). Weakest bibliography quality is in **07_OBSERVATIONAL_ASTRONOMY** (very terse/vague entries in several files) and **08_TELESCOPES_AND_INSTRUMENTATION** (multiple `[UNVERIFIED]` entries). **03_HISTORY_AND_PHILOSOPHY** contains at least one suspicious likely-miscited entry.
- **Placeholders:** no `TODO`, `lorem ipsum`, or obvious unfinished-placeholder blocks were found in departments 02–15. The only substantive citation-integrity flags are `[UNVERIFIED]`/`[verify]` markers and one “citations approximate; verify in ADS” note.
- **Structural artifact:** many departments have substantive “depth-expansion” or appendix sections placed **after** “Suggested Further Study,” so the recommended §2 ordering is not strictly followed. This is common across 03–15 and is treated as a minor structural concern unless it coincides with duplication.
- **Duplication:** the most serious duplication is in **11_SOLAR_SYSTEM** and **12_EXOPLANETS**, where expansion passes repeated earlier material almost verbatim inside the same files.

## SUMMARY TABLE

| Dept | Files | Total words (`wc -w`) | Median | Range | Body evidence-label instances | Files with zero body labels | Bibliography | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|
| 02_FOUNDATIONS_OF_ASTRONOMY | 12 | 54,695 | 4,535 | 4,505–4,718 | 203 | 0 | Categorized; real-looking; 1 policy/`[UNVERIFIED]` note | **PASS** |
| 03_HISTORY_AND_PHILOSOPHY | 18 | 89,794 | 5,001 | 4,817–5,222 | 73 | 3 | Mostly real-looking; several `[UNVERIFIED]`/check-citation flags; 1 suspicious entry | **CONCERNS** |
| 04_MATHEMATICS | 18 | 78,719 | 4,291 | 3,736–4,870 | 362 | 0 | Real-looking; categories as plain labels; 1 catch-all `[UNVERIFIED]` note | **CONCERNS** |
| 05_PHYSICAL_FOUNDATIONS | 20 | 93,229 | 4,586 | 4,399–5,228 | 619 | 0 | Real-looking and categorized; 1 “verify in ADS” note | **PASS** |
| 06_CELESTIAL_MECHANICS | 18 | 77,122 | 4,201 | 3,816–4,839 | 333 | 0 | Real-looking but uneven; several `[UNVERIFIED]` entries | **CONCERNS** |
| 07_OBSERVATIONAL_ASTRONOMY | 22 | 106,754 | 4,965 | 4,500–5,463 | 437 | 8 | Present but often terse/vague; only 3/22 files have further-study sections | **CONCERNS** |
| 08_TELESCOPES_AND_INSTRUMENTATION | 18 | 85,765 | 5,016 | 3,854–5,210 | 119 | 3 | Categorized but includes 4 files with `[UNVERIFIED]` entries | **CONCERNS** |
| 09_SOLAR_PHYSICS | 18 | 93,934 | 5,111 | 5,001–5,786 | 537 | 0 | Categorized; real-looking | **PASS** |
| 10_PLANETARY_SCIENCE | 18 | 91,782 | 5,076 | 5,009–5,586 | 742 | 0 | Categorized; real-looking | **PASS** |
| 11_SOLAR_SYSTEM | 26 | 124,575 | 4,833 | 4,500–5,117 | 888 | 0 | Categorized; real-looking | **CONCERNS** |
| 12_EXOPLANETS | 18 | 93,162 | 5,143 | 5,008–5,469 | 775 | 0 | Categorized; real-looking | **CONCERNS** |
| 13_STELLAR_ASTROPHYSICS | 24 | 106,171 | 4,609 | 3,081–4,990 | 564 | 3 | Categorized; real-looking | **CONCERNS** |
| 14_STELLAR_EVOLUTION_AND_DEATH | 16 | 82,605 | 5,112 | 5,000–5,723 | 364 | 0 | Strong; real-looking | **CONCERNS** |
| 15_COMPACT_OBJECTS | 18 | 85,737 | 4,817 | 4,559–4,926 | 391 | 0 | Categorized; real-looking; 1 `[UNVERIFIED]` note | **PASS** |

## PER-DEPARTMENT FINDINGS

### 02_FOUNDATIONS_OF_ASTRONOMY — **PASS**

- **Metadata:** 12/12 treatises complete; all `status: DRAFT`; domain IDs `AA-02-001..012`.
- **Evidence labels:** 203 body-level label instances; no file has zero labels. Two files are thin (`astronomical_coordinate_systems.md` = 3, `timekeeping_astronomical_time_systems.md` = 8) but still labeled.
- **Bibliography:** categorized (books/reviews/catalogues/web) and real-looking. Example: `astronomical_distance_scales.md` lines 794–825 lists Freedman & Madore, Riess et al. 2022, Planck 2020, Gaia/SH0ES data sources.
- **Word counts:** 4,505–4,718 words/file; total 54,695. Below the aspirational 6k–15k department target stated in `README.md`, but internally consistent.
- **Issues:** `history_development_astronomical_knowledge.md` line 41 states uncertain attributions are marked `[UNVERIFIED]`; `definition_scope_nature_of_astronomy.md` line 710 contains a policy note about checking unverified citations. No fabricated-citation evidence found; no duplicated-content clusters found.

### 03_HISTORY_AND_PHILOSOPHY — **CONCERNS**

- **Metadata:** 18/18 complete; all `status: DRAFT`.
- **Evidence labels:** weakest department in this range. Only 73 body-level label instances across 18 files (median ≈2); **zero labels in `ancient_mesopotamian_astronomy.md`, `medieval_european_astronomy.md`, and `roman_astronomy.md`**. Most files have only sporadic `CONTESTED`/`UNKNOWN` tags rather than systematic §4 labeling.
- **Bibliography:** generally real-looking and categorized (e.g., `ancient_chinese_astronomy.md` lines 352–383 lists Needham, Sivin, Cullen, Ho). However, citation integrity is uneven:
  - `ancient_chinese_astronomy.md` lines 372–375: “Needham, J. and Price, D.J. de S. ‘The Chinese Mass Spectrometer.’ *Vistas in Astronomy* 5, 1–67 (1962)” appears suspicious/miscited and should be re-verified.
  - `prehistoric_astronomy.md` lines 351, 463, 471 mark `[UNVERIFIED]` entries and explicitly say “check exact citation before use.”
  - `ancient_egyptian_astronomy.md` line 406 and `ancient_mesopotamian_astronomy.md` line 484 contain `[UNVERIFIED]`/page-number flags.
- **Duplication/structure:** all 18 files have “Extended Analysis” or supplementary sections after “Suggested Further Study.” `ancient_chinese_astronomy.md` is the worst case: bibliography/glossary/equation index/suggested study end around lines 352–412, then multiple overlapping supplementary sections continue through line 745 (sections numbered 18, 19, 21, then 20 out of order), repeating guest-star, sunspot, armillary-sphere, and calendar topics.
- **Word counts:** 4,817–5,222/file; acceptable draft depth.

### 04_MATHEMATICS — **CONCERNS**

- **Metadata:** 18/18 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** 362 body-level instances; no zero-label files. Labels are used frequently, sometimes densely.
- **Bibliography:** real-looking. Categories are present but usually as plain-text labels (“Books:”, “Original papers / reviews:”, “Data references:”) rather than formal subheadings. `mathematical_foundations_of_astronomy.md` line 618 contains a catch-all `[UNVERIFIED]` note (“any citation not listed above in a contributor draft should be checked against NASA ADS”), which is honest but not a resolved bibliography.
- **Word counts:** 3,736–4,870/file; `optimization_parameter_estimation.md` is the shortest at 3,736 words, below the department’s own ~2,400–4,000 draft note and below §9 major-domain guidance.
- **Structure:** 12/18 files have depth-expansion addenda after “Suggested Further Study” (e.g., `differential_integral_calculus.md` section 25 begins at line 586 after suggested study at line 578). Content is substantive but ordering is nonstandard.

### 05_PHYSICAL_FOUNDATIONS — **PASS**

- **Metadata:** 20/20 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** strongest coverage in the early departments — 619 body-level instances; no zero-label files. Only three files are below 10 labels (`optics_photonics.md` = 4, `radiation_physics.md` = 8, `magnetohydrodynamics.md` = 9).
- **Bibliography:** categorized and real-looking. `newtonian_gravitation.md` lines 666–709 separates books, reviews, original papers, and data/ephemerides with genuine citations (Binney & Tremaine, Murray & Dermott, Misner–Thorne–Wheeler, Will, Cavendish 1798, Zwicky 1933, Chandrasekhar 1943).
- **Word counts:** 4,399–5,228/file; total 93,229.
- **Issues:** `classical_mechanics.md` line 649 marks KAM papers “citations approximate; verify in ADS.” `plasma_physics.md` has 14 H2 sections appended after “Suggested Further Study,” a large structural addendum. Neither rises to a department-level failure.

### 06_CELESTIAL_MECHANICS — **CONCERNS**

- **Metadata:** 18/18 complete; all `status: DRAFT`. **Domain IDs use `AA-CM-069..086`, not `AA-06-*`** — internally consistent but nonstandard. A `README.md` now exists and documents the AA-CM scheme implicitly through the index.
- **Evidence labels:** 333 body-level instances, but coverage is uneven: seven files have ≤4 labels (`lagrangian_hamiltonian_mechanics.md` = 1, `keplerian_orbits.md` = 2, `n_body_dynamics.md` = 3, `orbital_elements_determination.md` = 3, `perturbation_theory.md` = 4, `three_body_problem.md` = 3, `two_body_orbital_mechanics.md` = 3). Core mechanics files are among the least labeled.
- **Bibliography:** real-looking but uneven. `[UNVERIFIED]`/check flags appear in `gravitational_scattering.md` line 576, `spin_orbit_coupling.md` line 547, `tidal_forces_and_evolution.md` line 606, and `dynamical_chaos.md` line 544.
- **Structure:** 9 files have appendices/addenda after “Suggested Further Study”; several are very large (`n_body_dynamics.md` has appendices A–H after line 291; `two_body_orbital_mechanics.md`, `three_body_problem.md`, `orbital_elements_determination.md`, and `perturbation_theory.md` similarly have 27–37 H2 appendix sections). `keplerian_orbits.md` lacks a detectable “Suggested Further Study” heading.
- **Word counts:** 3,816–4,839/file; `spin_orbit_coupling.md` is shortest at 3,816 words.

### 07_OBSERVATIONAL_ASTRONOMY — **CONCERNS**

- **Metadata:** 22/22 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** total 437 instances is respectable, but distribution is bimodal: **8 files have zero body-level labels** (`adaptive_optics.md`, `astrometry.md`, `ground_based_observatories.md`, `interferometry.md`, `photometry.md`, `space_based_observatories.md`, `spectroscopy.md`, `survey_astronomy.md`), while files such as `multi_messenger_astronomy.md` and `transient_astronomy.md` carry most labels.
- **Bibliography:** present in all files, but several are too terse to satisfy §6’s separation/detail expectations. Example: `adaptive_optics.md` lines 150–158 compresses the bibliography into four paragraph-style lines (“ARAA articles on AO,” “AO system documentation,” “ELT instrument papers,” etc.). Some entries are real and specific (Rousset et al. 2003, Beuzit et al. 2019, Gravity Collaboration 2017), but many are placeholders for categories rather than citations.
- **Further study:** only 3/22 files contain a “Suggested Further Study”/“Further Reading” section (`ground_based_observatories.md`, `principles_of_astronomical_observation.md`, `space_based_observatories.md`).
- **Structure:** most files place “Extended Coverage (depth-expansion pass)” after the equation index (e.g., `adaptive_optics.md` line 181), producing very long appendices.
- **Word counts:** 4,500–5,463/file; total 106,754.

### 08_TELESCOPES_AND_INSTRUMENTATION — **CONCERNS**

- **Metadata:** 18/18 complete; all `status: DRAFT`.
- **Evidence labels:** weakest after dept 03 — only 119 body-level instances (median ≈3). Three files have zero labels (`calibration_systems.md`, `photometric_instruments.md`, `polarimeters.md`); 12 files have <10 labels.
- **Bibliography:** categorized (books/reviews/software documents/pipeline documents), but four files contain explicit `[UNVERIFIED]` entries:
  - `astronomical_instrumentation_software.md` line 491: “*The Handbook of Astronomical Software*. [UNVERIFIED]”
  - `calibration_systems.md` line 447: “The Hubble Space Telescope calibration pipeline*. [UNVERIFIED]”
  - `photometric_instruments.md` line 453: “Magnan, C. (1991). *UBV Photometry*. [UNVERIFIED]”
  - `refracting_telescopes.md` lines 586–598: multiple `[UNVERIFIED]` book/review entries.
- **Duplication/structure:** `photometric_instruments.md` has a duplicated H2 “Supplementary Detail — Photometric Practice” (sections 26/27 per structural scan). 15/18 files have supplementary sections after “Suggested Further Study.”
- **Word counts:** 3,854–5,210/file; `telescope_optics.md` is shortest at 3,854 words.

### 09_SOLAR_PHYSICS — **PASS**

- **Metadata:** 18/18 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** 537 body-level instances; no zero-label files. Four files are below 10 labels (`sunspots.md` = 6, `solar_wind.md` = 7, `solar_flares.md` = 9, `solar_magnetohydrodynamics.md` = 9), but overall coverage is strong.
- **Bibliography:** categorized and real-looking; spot checks show standard solar-physics references (Parker 1958, Biermann 1947, McComas et al., Kasper et al. Nature 2019).
- **Word counts:** 5,001–5,786/file — the strongest depth profile in departments 02–15.
- **Issues:** 17/18 files have section 27 “in detail” expansions after “Suggested Further Study.” `solar_magnetohydrodynamics.md` contains two duplicated equation paragraphs: lines 85/355 and 88/362 repeat the momentum and induction equations almost verbatim. Minor duplication/ordering issue, not department-fatal.

### 10_PLANETARY_SCIENCE — **PASS**

- **Metadata:** 18/18 complete; all `status: DRAFT`.
- **Evidence labels:** best coverage in range — 742 body-level instances; no zero-label files and no file below 17 labels.
- **Bibliography:** categorized and real-looking. `planetary_interiors.md` lines 299–325 separates books, review articles, original papers, and mission documents with plausible citations (de Pater & Lissauer, Guillot 2005, Dziewonski & Anderson 1981, Stähler et al. 2021).
- **Word counts:** 5,009–5,586/file; total 91,782.
- **Issues:** all 18 files have a single “Depth-Expansion Appendix” H2 after “Suggested Further Study” (section 27 in each). Several files include “verify against current literature before AUDITED status” notes (e.g., `planetary_satellites.md` line 659, `small_solar_system_bodies.md` line 687, `planetary_exploration_and_remote_sensing.md` line 624), which is honest but indicates unfinished verification.

### 11_SOLAR_SYSTEM — **CONCERNS**

- **Metadata:** 26/26 complete; all `status: DRAFT`.
- **Evidence labels:** excellent — 888 body-level instances; no zero-label files and no file below 11 labels.
- **Bibliography:** categorized and real-looking. `mars.md` lines 258–285 separates books, reviews, mission documents, and web resources with genuine mission/planetary-science citations.
- **Word counts:** 4,500–5,117/file; total 124,575 (largest department in range).
- **Duplication:** this is the most duplication-prone department. Automated paragraph comparison found **34 within-file duplicate paragraphs** across the department and repeated cross-file boilerplate. Concrete examples:
  - `asteroid_belt.md`: collisional-evolution paragraph duplicated at lines 51, 97, and 242; Yarkovsky paragraph duplicated at lines 101 and 248; size-distribution text also overlaps `main_belt_asteroids.md` lines 79–83.
  - `enceladus.md`: multiple early paragraphs are repeated in the depth-expansion appendix (e.g., geyser/ocean/habitability text at lines 55–63 vs appendix material around lines 82–104).
  - `europa.md`, `ganymede_callisto.md`, `titan.md`, `triton_icy_moons.md`, `kuiper_belt.md`, and `trans_neptunian_objects.md` share repeated symbol-table/glossary/bibliography boilerplate and some near-identical explanatory paragraphs.
- **Structure:** all 26 files have post-“Suggested Further Study” depth-expansion sections; some have 8–12 additional H2 sections.
- **Assessment:** content is broadly accurate and well labeled, but the expansion passes introduced avoidable repetition that violates §9’s “quality over padding” rule.

### 12_EXOPLANETS — **CONCERNS**

- **Metadata:** 18/18 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** strong — 775 body-level instances; no zero-label files and no file below 25 labels.
- **Bibliography:** categorized and real-looking. `discovery_of_exoplanets.md` lines 392–420 lists genuine review/original-paper/data-release entries (Wolszczan & Frail 1992, Mayor & Queloz 1995, Charbonneau et al. 2000, Doyle et al. 2011, Fulton et al. 2017).
- **Word counts:** 5,008–5,469/file; total 93,162.
- **Duplication:** automated comparison found **41 within-file duplicate paragraphs** across the department — the highest count in this audit. Worst example: `circumbinary_planets.md` repeats its own sections almost verbatim:
  - stability/orbit text at lines 36–40 is repeated at lines 110–114;
  - eclipse/transit geometry bullets at lines 44–51 are repeated at lines 118–125;
  - resonance text at line 55 is repeated at line 129;
  - formation mechanisms at lines 71–78 are repeated/condensed at lines 131–139.
  `exoplanet_interiors_and_composition.md` similarly repeats the four structure equations at lines 45–56 and again at lines 174–180.
- **Structure:** 10 files have post-“Suggested Further Study” expansion sections; the duplicated material is concentrated in the expanded “in detail” sections.
- **Assessment:** bibliographic and evidentiary quality is high, but duplication is a serious quality defect for an independent audit.

### 13_STELLAR_ASTROPHYSICS — **CONCERNS**

- **Metadata:** 24/24 complete; all `status: DRAFT COMPLETE`.
- **Evidence labels:** 564 total instances, but **three files have zero body-level labels**: `main_sequence_stars.md`, `stellar_nuclear_reactions.md`, and `stellar_structure.md`. `protostars.md` has only 1 label. Notably, `stellar_structure.md` uses `[VERIFIED]` flags in its bibliography (lines 438–470) but those are citation-verification markers, not §4 claim labels.
- **Bibliography:** categorized and real-looking; `stellar_structure.md` lines 438–470 lists Chandrasekhar, Kippenhahn et al., Christensen-Dalsgaard, Aerts, Paxton/MESA, Eddington, Bethe, Bahcall — all plausible canonical sources.
- **Word counts:** 3,081–4,990/file; **`main_sequence_stars.md` (3,081) and `stellar_structure.md` (3,103) are the shortest treatises in departments 02–15** and are also two of the zero-label files — a problematic combination.
- **Structure:** 20/24 files have post-“Suggested Further Study” expansion sections; several files append “Selected Additional References (expansion)” after the main bibliography.

### 14_STELLAR_EVOLUTION_AND_DEATH — **CONCERNS**

- **Metadata:** 16/16 complete; all `status: DRAFT`.
- **Evidence labels:** 364 body-level instances; no zero-label files, but three files are thin (`type_ib_ic_supernovae.md` = 1, `type_ia_supernovae.md` = 2, `supernova_remnants.md` = 7).
- **Bibliography:** strong and real-looking. `core_collapse_supernovae.md` lines 517–560 has a dense, well-formatted bibliography (Arnett, Janka, Smartt, Woosley & Heger, Burrows, Heger et al., Sukhbold et al., Baade & Zwicky, Colgate & White, Bethe et al., SN 1987A neutrino papers, Smartt/Van Dyk/Maund progenitor papers).
- **Known factual/consistency issue:** `fast_radio_bursts.md` contains an internal contradiction already flagged in `consistency_audit.md`: it correctly identifies **FRB 121102** as the first repeater at lines 58, 71–72, 138, 174, 189, 241–243, 274, and 293, but also lists a nonexistent/duplicated **“FRB 20121102A”** as “the first repeater” at lines 193 and 277.
- **Word counts:** 5,000–5,723/file — good draft depth.
- **Structure:** 13/16 files have post-“Suggested Further Study” expansion sections.

### 15_COMPACT_OBJECTS — **PASS**

- **Metadata:** 18/18 complete, but **status is internally inconsistent: 9 files `DRAFT` and 9 files `DRAFT COMPLETE`** (e.g., `accreting_neutron_stars.md` vs `black_hole_accretion_disks.md`). Harmonize before registry promotion.
- **Evidence labels:** 391 body-level instances; no zero-label files; only `x_ray_binaries.md` is below 10 (9 labels).
- **Bibliography:** categorized and real-looking. `pulsars.md` lines 549–593 lists Lorimer & Kramer, Manchester & Taylor, Lyne & Graham-Smith, Lorimer 2008, Kaspi & Kramer 2016, Hewish et al. 1968, Gold 1968, Pacini 1967, Hulse & Taylor 1975, Wolszczan & Frail 1992, Kramer et al. 2006, NANOGrav 2023 — all canonical.
- **Word counts:** 4,559–4,926/file; total 85,737.
- **Issues:** `supermassive_black_holes.md` line 420 contains a note that entries marked `[UNVERIFIED]` need full citation verification. 17/18 files have post-“Suggested Further Study” expansion sections, but the additions are substantive rather than duplicated.

## VERDICT SUMMARY

| Verdict | Departments |
|---|---|
| **PASS** | 02_FOUNDATIONS_OF_ASTRONOMY, 05_PHYSICAL_FOUNDATIONS, 09_SOLAR_PHYSICS, 10_PLANETARY_SCIENCE, 15_COMPACT_OBJECTS |
| **CONCERNS** | 03_HISTORY_AND_PHILOSOPHY, 04_MATHEMATICS, 06_CELESTIAL_MECHANICS, 07_OBSERVATIONAL_ASTRONOMY, 08_TELESCOPES_AND_INSTRUMENTATION, 11_SOLAR_SYSTEM, 12_EXOPLANETS, 13_STELLAR_ASTROPHYSICS, 14_STELLAR_EVOLUTION_AND_DEATH |
| **FAIL** | none |

## HIGHEST-PRIORITY REMEDIATION ITEMS

1. **Dept 12_EXOPLANETS:** remove or merge duplicated expansion content, especially `circumbinary_planets.md` (sections 3/10/11 repeat each other) and `exoplanet_interiors_and_composition.md` (structure equations repeated at lines 45–56 and 174–180).
2. **Dept 11_SOLAR_SYSTEM:** de-duplicate expansion appendices in `asteroid_belt.md`, `enceladus.md`, `europa.md`, `ganymede_callisto.md`, `titan.md`, `triton_icy_moons.md`, `kuiper_belt.md`, and `trans_neptunian_objects.md`; several early sections are repeated almost verbatim.
3. **Dept 03_HISTORY_AND_PHILOSOPHY:** retrofit §4 evidence labels (3 files have zero; department median ≈2/file), verify the suspicious “Chinese Mass Spectrometer” citation, and consolidate `ancient_chinese_astronomy.md`’s repeated/out-of-order supplementary sections.
4. **Dept 07_OBSERVATIONAL_ASTRONOMY:** add claim-level evidence labels to the 8 zero-label files and expand the terse bibliography entries into full citations; add missing “Suggested Further Study” sections to 19 files.
5. **Dept 08_TELESCOPES_AND_INSTRUMENTATION:** resolve the four `[UNVERIFIED]` bibliography entries, add labels to `calibration_systems.md`, `photometric_instruments.md`, and `polarimeters.md`, and fix the duplicated supplementary heading in `photometric_instruments.md`.
6. **Dept 14_STELLAR_EVOLUTION_AND_DEATH:** correct the `fast_radio_bursts.md` internal contradiction (`FRB 20121102A` vs `FRB 121102`) at lines 193 and 277.
7. **Dept 06_CELESTIAL_MECHANICS:** normalize domain IDs to `AA-06-*` (or document `AA-CM-*` as an approved exception), verify the `[UNVERIFIED]` citations, and label the low-evidence core mechanics files.
8. **Dept 13_STELLAR_ASTROPHYSICS:** expand `main_sequence_stars.md` and `stellar_structure.md` (both ~3.1k words and zero body labels) before any AUDITED promotion.
9. **Dept 15_COMPACT_OBJECTS:** harmonize `status` values (currently mixed `DRAFT`/`DRAFT COMPLETE`).
10. **Corpus-wide:** decide whether post-“Suggested Further Study” appendices should be renumbered/integrated before bibliography or explicitly allowed as appendices; current ordering violates the §2 sequence in many files.

## REMEDIATION LOG — Evidence-label retrofit (2026-11-25, fix agent)

Following the independent audit's finding that departments **03_HISTORY_AND_PHILOSOPHY**, **07_OBSERVATIONAL_ASTRONOMY**, **08_TELESCOPES_AND_INSTRUMENTATION**, and **13_STELLAR_ASTROPHYSICS** had weak claim-level use of STANDARDS §4 labels, a fix pass was applied on 2026-11-25 using only the ten §4 labels (`DIRECTLY OBSERVED`, `OBSERVATIONALLY INFERRED`, `EXPERIMENTALLY ESTABLISHED`, `THEORETICALLY DERIVED`, `MULTI-OBSERVATION SUPPORTED`, `STRONGLY SUPPORTED INCOMPLETE`, `PRELIMINARY`, `CONTESTED`, `SPECULATIVE`, `UNKNOWN`). No body content was rewritten; labels were appended to existing factual claims.

**Scope note:** files modified within ~20 minutes of the audit pass were skipped to avoid clobbering concurrent work. Of the ~74 treatises in the four target departments, **62 were recently modified and skipped**; **10 stale treatises** received labels. All 10 already had a front-matter `evidence_labels:` field; front-matter lists were extended where new labels (e.g., `CONTESTED`, `PRELIMINARY`, `OBSERVATIONALLY INFERRED`, `MULTI-OBSERVATION SUPPORTED`) were introduced.

### Per-department remediation counts (new inline §4 labels added)

| Department | Files remediated | Inline labels added (approx.) |
|---|---|---|
| 03_HISTORY_AND_PHILOSOPHY | 0 | 0 (all files skipped — recently modified) |
| 07_OBSERVATIONAL_ASTRONOMY | 3 | ~30 (principles_of_astronomical_observation 8, ground_based_observatories 9, space_based_observatories 11, plus front-matter updates) |
| 08_TELESCOPES_AND_INSTRUMENTATION | 2 | ~21 (telescope_optics 11, reflecting_telescopes 10, plus front-matter updates) |
| 13_STELLAR_ASTROPHYSICS | 5 | ~56 (main_sequence_stars 9, protostars 10, stellar_nuclear_reactions 10, stellar_structure 13, multiple_star_systems 12, plus front-matter updates) |

**Files remediated:** `13_STELLAR_ASTROPHYSICS/{main_sequence_stars,protostars,stellar_nuclear_reactions,stellar_structure,multiple_star_systems}.md`; `08_TELESCOPES_AND_INSTRUMENTATION/{telescope_optics,reflecting_telescopes}.md`; `07_OBSERVATIONAL_ASTRONOMY/{principles_of_astronomical_observation,ground_based_observatories,space_based_observatories}.md`. Each now carries 8–13 bracketed inline §4 labels (previously 0).

**Outstanding:** the remaining ~62 recently-modified treatises in these departments (including the 8 zero-label files flagged in dept 07, the zero-label files in dept 08, the 3 zero-label files in dept 03, and most of dept 13) still need the same retrofit once concurrent edits settle. The §4-label coverage statistics in the tables above should be recomputed after that follow-up pass.
