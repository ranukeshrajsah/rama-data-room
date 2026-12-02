---
title: "DEPARTMENT QUALITY AUDIT — Departments 16–30"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/dept_audit_16_30.md
document_type: document
last_reviewed: 2026-11-24
audit_date: 2026-11-24
auditor: "independent quality audit (automated structural scan + manual spot-checks)"
scope: "all `.md` treatises in `16_INTERSTELLAR_MEDIUM` through `30_COMPUTATIONAL_ASTROPHYSICS` (15 departments, 247 treatise files + 15 READMEs)"
standards_basis: "`01_CORPUS_ARCHITECTURE/STANDARDS.md` (metadata block §1, treatise structure §2, evidence labels §4 mandatory, citations §6, naming §7)"
---
# DEPARTMENT QUALITY AUDIT — Departments 16–30

**Audit date:** 2026-11-24
**Auditor:** independent quality audit (automated structural scan + manual spot-checks)
**Scope:** all `.md` treatises in `16_INTERSTELLAR_MEDIUM` through `30_COMPUTATIONAL_ASTROPHYSICS` (15 departments, 247 treatise files + 15 READMEs)
**Standards basis:** `01_CORPUS_ARCHITECTURE/STANDARDS.md` (metadata block §1, treatise structure §2, evidence labels §4 mandatory, citations §6, naming §7)

## METHOD

1. Automated scan of every treatise: front-matter fields, word count, bibliography
   presence and reference-entry counts, claim-level evidence-label usage (bracket
   `[LABEL]` and parenthetical `(LABEL)` forms plus `Evidence:` annotations),
   placeholder/TODO/lorem detection, file-end truncation checks, section counts.
2. Near-duplicate detection: 8-word shingle Jaccard similarity over all 247 files
   plus same-basename cross-department comparison.
3. Domain-ID sequence/gap check against the master index ranges.
4. Manual spot-checks of bibliographies, equations, numerical values
   (e.g., SH0ES H₀ = 73.04 ± 1.04 vs Planck 67.4 ± 0.5 in dept 20 — correct),
   and front-matter conformance.


## CORPUS-WIDE OBSERVATIONS

- **No placeholder text, TODOs, lorem ipsum, or truncated files found anywhere.**
- **No duplicated content.** Highest cross-file shingle Jaccard = 0.118
  (`19/weak_gravitational_lensing.md` ↔ `19/cosmic_shear.md` — legitimate topical
  overlap, not duplication). The same-named `relativistic_jets.md` in depts 21 and
  25 are distinct documents (J = 0.001).
- **All bibliographies are real-looking**: proper author–year–venue formatting,
  plausible journal names (ApJ, MNRAS, A&A, PRD, RMP, ARA&A), real papers
  (Hartmann 1904, Trumpler 1930, McKee & Ostriker 1977, GWTC-3, SDSS pipeline
  papers). Honest `[UNVERIFIED]` flagging used where appropriate (depts 22, 25,
  26, 27 — 24 flagged entries total, per §6 rules).
- **Word counts are uniform and modest**: every treatise is ~4,300–6,000 words
  (avg ~4,800). Standards §9 targets 8,000–25,000 words for major-domain
  treatises but explicitly permits scaled-down coverage; flagged as a
  corpus-wide depth note, not a per-department failure.
- **Domain IDs**: sequential and gap-free within each department. Two
  deviations from the `AA-<DEPT>-<NNN>` numeric convention: dept 19 uses
  `AA-LSS-###` and dept 24 uses `AA-GW-###` (cosmetic inconsistency).
- **Status values**: mostly uniform `DRAFT`; depts 18, 19, 25, 30 use
  `DRAFT COMPLETE`; dept 21 is internally mixed (9 files `DRAFT`,
  9 `DRAFT COMPLETE`).

## EVIDENCE-LABEL COVERAGE (key differentiator)

Claim-level labeling (mandatory per §4) varies enormously by department:

| Dept | Files with ≥1 claim label | Total label instances | Verdict impact |
|------|--------------------------|----------------------|----------------|
| 16 | 18/18 | 1,034 | exemplary |
| 17 | 7/18 | 31 | poor — entire galactic-structure block unlabeled |
| 18 | 11/20 | 178 | partial — all AGN-family files unlabeled |
| 19 | 2/16 | 3 | near-absent |
| 20 | 23/24 | 63 | good (sparse per-file but universal coverage) |
| 21 | 18/18 | 153 | good |
| 22 | 19/22 | 380 | good |
| 23 | 14/16 | 131 | good |
| 24 | 7/14 | 31 | sparse — all multimessenger files unlabeled |
| 25 | 15/15 | 92 | good |
| 26 | 14/15 | 166 | good |
| 27 | 10/18 | 56 | partial — biosignature/SETI core unlabeled |
| 28 | 12/12 | 89 | good |
| 29 | 12/15 | 52 | adequate |
| 30 | 16/17 | 84 | good |

Note: dept 17's 342 `[VERIFIED]` tags are bibliography-entry verification flags,
not claim-evidence labels — they do not satisfy §4.

## PER-DEPARTMENT VERDICTS

### 16_INTERSTELLAR_MEDIUM — **PASS**
- 18 treatises (domains 265–282), all front-matter complete including
  `evidence_labels`; 1,034 claim-level labels across all 18 files (exemplary).
- Bibliography ~24.5 entries/file, categorized (books/reviews/papers/catalogues).
- Minor: uses off-vocabulary labels `[EMPIRICAL]`, `[APPROXIMATION]`,
  `[DISPUTED]` in a few files — harmless extensions, not in the §4 list.
- Spot-check: `265_interstellar_medium.md` numerics and citations verified sane.

### 17_STAR_FORMATION — **CONCERNS**
- FM complete; bibliography real (~19.6 refs/file, all `[VERIFIED]`-flagged).
- **Evidence labels absent from 11/18 files**, including the entire galactic
  structure/evolution block (`294_galactic_chemical_evolution` through
  `300_galactic_dynamics`) and core files `283`–`286`. Only 31 claim labels total.
- Word counts 4,433–5,516 (below 8k guidance; acceptable per scaled-down clause).

### 18_GALAXIES — **CONCERNS**
- FM complete (adds `keywords` field — harmless). 20 files, domains 301–320.
- **9/20 files have zero claim-level labels**, notably the entire AGN family:
  `active_galactic_nuclei`, `quasars`, `seyfert_galaxies`, `radio_galaxies`,
  `blazars`(? — blazars has labels; the unlabeled set is AGN/dwarf/cluster/
  irregular/lenticular/quasar/radio/seyfert/starburst per scan), plus
  `dwarf_galaxies`, `galaxy_clusters`, `irregular_galaxies`, `lenticular_galaxies`,
  `starburst_galaxies`. Labeled files do carry 178 instances.
- Bibliography thinner (~13.7 refs/file) but real (Urry & Padovani 1995,
  Shakura & Sunyaev 1973, Kormendy & Ho 2013 — all genuine).

### 19_LARGE_SCALE_STRUCTURE — **CONCERNS (severe)**
- FM complete; domain IDs use `AA-LSS-###` (nonstandard but consistent).
- **Evidence labels essentially absent: 3 instances in 2/16 files.** Content
  itself is rigorous — `cosmic_web.md` has proper §4–§6 structure, worked
  numerical examples, dimensional checks — but §4 mandatory labeling is unmet.
- Bibliography ~15.4 refs/file, real (Dodelson & Schmidt, Eisenstein & Hu 1998,
  SDSS/2dFGRS BAO papers).
- Highest-priority fix in this audit range: retrofit labels on all 16 files.

### 20_COSMOLOGY — **PASS**
- 24 files (domains 337–360), largest department in range; all FM complete.
- 23/24 files carry labels (63 instances, `Evidence:`/`(LABEL)` style); only
  `hubble_lemaitre_law.md` unlabeled.
- Numerical spot-checks correct (Planck 67.4 ± 0.5 vs SH0ES 73.04 ± 1.04 km/s/Mpc,
  ~5σ tension stated accurately).
- Bibliography ~9.2 refs/file — thinnest in range but real and well-formed.

### 21_RELATIVISTIC_ASTROPHYSICS — **PASS** (minor notes)
- 18/18 files labeled (153 instances); FM complete; ~17.3 refs/file, real
  (Misner–Thorne–Wheeler, Wald, Will, Shapiro & Teukolsky).
- Minor: `status` internally inconsistent — 9 files `DRAFT`, 9 `DRAFT COMPLETE`;
  harmonize before registry update.

### 22_DARK_MATTER_AND_DARK_ENERGY — **PASS**
- 19/22 files labeled, 380 instances (dense, appropriate for a
  theory-contested domain); honest `[UNVERIFIED]`/`[CONTESTED]`/`[SPECULATIVE]`
  usage on uncertain citations and claims.
- Unlabeled: `dark_matter_alternatives.md`, `gravitational_lensing_evidence.md`,
  `quintessence_dark_energy.md` — recommend retrofit but coverage is strong.
- Bibliography ~12.7 refs/file, real.

### 23_PARTICLE_ASTROPHYSICS — **PASS**
- 14/16 files labeled (131 instances); FM complete; ~11.1 refs/file.
- Unlabeled: `bremsstrahlung.md`, `inverse_compton_scattering.md` (theory-heavy
  radiation-process files — lower risk).
- Bibliography real (Blasi 2013, Sironi et al. 2019, Drury 1983, Amato & Blasi).

### 24_GRAVITATIONAL_WAVES — **CONCERNS**
- FM complete; domain IDs `AA-GW-###` (nonstandard, consistent within dept).
- **Labels in only 7/14 files (31 instances)**; the entire multimessenger/
  analysis half is unlabeled: `em_counterparts`, `gw_data_analysis`,
  `interferometric_detectors`, `multimessenger_cosmology`,
  `multimessenger_reconstruction`, `neutrino_astronomy`,
  `space_based_gw_observatories`.
- Bibliography real (Sathyaprakash & Schutz, GWTC-3, Flanagan & Hughes).

### 25_TRANSIENT_ASTRONOMY — **PASS**
- 15/15 files labeled (92 instances + 41 `Evidence:` annotations); FM complete.
- Bibliography ~18.2 refs/file; 5 `[UNVERIFIED]` flags honestly applied.
- Spot-check: AGN variability references (Uttley & Casella 2014, Arevalo &
  Uttley 2006) are genuine.

### 26_ASTROCHEMISTRY — **PASS**
- 14/15 files labeled (166 instances, parenthetical style); only
  `gas_phase_astrochemistry.md` unlabeled.
- Bibliography ~16.1 refs/file; real (Herbst & van Dishoeck 2009, Tielens,
  Laidler, Steinfeld). `[verified]` flags on entries.
- Overlap risk with dept 16 files (`274_interstellar_chemistry`,
  `275_astrochemical_reactions`) checked — no duplication (J < 0.02).

### 27_ASTROBIOLOGY — **CONCERNS**
- **Schema violation: all 18 files' front matter omit the mandatory
  `evidence_labels` field** (they carry `keywords` instead). This is the only
  department-wide FM nonconformance found.
- Body labels present in only 10/18 files (56 instances); critically, the
  highest-stakes topics are unlabeled: `468_extremophiles_biological_limits`,
  `469_biosignatures`, `470_atmospheric_biosignatures`, `471_technosignatures`,
  `472_planetary_protection`, `475_drake_equation`, `476_fermi_paradox`,
  `477_search_extraterrestrial_intelligence`. §4 explicitly warns against
  overstating life-detection claims — labeling is most needed here.
- Positive: 19 `[UNVERIFIED]` bibliography flags show honest citation practice.

### 28_PLANETARY_ENVIRONMENTS — **PASS**
- 12/12 files labeled (89 instances); FM complete; ~25.5 refs/file — richest
  bibliography density in range; real (Kasting, Pierrehumbert, de Pater &
  Lissauer, Wordsworth).
- Only 12 treatises (domains 479–490) — smallest dept; all present per index.

### 29_SPACE_MISSIONS — **PASS** (marginal)
- 12/15 files labeled (52 instances); FM complete; ~10.1 refs/file — thinnest
  bibliography in range, partly mission web URLs (acceptable under §6 web
  resources, though fewer formal papers than peers).
- Unlabeled: `deep_space_communications`, `human_spaceflight_science`,
  `planetary_space_missions`.
- No invented mission specs detected in spot-checks.

### 30_COMPUTATIONAL_ASTROPHYSICS — **PASS**
- 16/17 files labeled (84 instances); FM complete; ~17.2 refs/file, real
  (Ivezic et al., Lupton SDSS pipeline, Bertin & Arnouts SExtractor,
  Stetson DAOPHOT, Bosch HSC).
- Only `numerical_hydrodynamics.md` unlabeled.

## SUMMARY TABLE

| Dept | Name | Files | Verdict | Primary issue |
|------|------|-------|---------|---------------|
| 16 | Interstellar Medium | 18 | PASS | off-vocabulary labels only |
| 17 | Star Formation | 18 | CONCERNS | labels in 7/18 files; galactic block unlabeled |
| 18 | Galaxies | 20 | CONCERNS | all AGN-family + 4 morphology files unlabeled |
| 19 | Large-Scale Structure | 16 | CONCERNS (severe) | ~zero claim labels (3 instances/16 files) |
| 20 | Cosmology | 24 | PASS | thinnest bibliography (9.2/file) |
| 21 | Relativistic Astrophysics | 18 | PASS | mixed DRAFT/DRAFT COMPLETE status |
| 22 | Dark Matter & Dark Energy | 22 | PASS | 3 files unlabeled |
| 23 | Particle Astrophysics | 16 | PASS | 2 theory files unlabeled |
| 24 | Gravitational Waves | 14 | CONCERNS | labels in 7/14; multimessenger half unlabeled |
| 25 | Transient Astronomy | 15 | PASS | — |
| 26 | Astrochemistry | 15 | PASS | 1 file unlabeled |
| 27 | Astrobiology | 18 | CONCERNS | FM missing `evidence_labels` in ALL files; SETI/biosignature files unlabeled |
| 28 | Planetary Environments | 12 | PASS | — |
| 29 | Space Missions | 15 | PASS | thin bibliography; 3 files unlabeled |
| 30 | Computational Astrophysics | 17 | PASS | 1 file unlabeled |

## RECOMMENDED REMEDIATION (priority order)

1. **Dept 19**: retrofit evidence labels on all 16 treatises (highest gap).
2. **Dept 27**: add `evidence_labels:` to all 18 front-matter blocks; label the
   8 unlabeled files (biosignatures, technosignatures, Drake, Fermi, SETI).
3. **Dept 17**: label files 283–286 and 294–300 (galactic block).
4. **Dept 24**: label the 7 unlabeled multimessenger/analysis files.
5. **Dept 18**: label the 9 unlabeled files (AGN family + 4 morphology types).
6. Harmonize dept 21 `status` values; normalize `AA-LSS`/`AA-GW` domain-ID
   prefixes to numeric dept codes (optional).
7. Corpus-wide: consider whether ~5k-word treatises meet §9 depth intent once
   labeling remediation is done.

---

## REMEDIATION LOG — 2026-11-25 (evidence-label retrofit)

Following the audit above, claim-level evidence labels (§4) were retrofitted
department by department. Method: YAML front-matter `evidence_labels:` ensured
on every touched file (listing the labels actually used), and inline
`[LABEL]` annotations added to key factual claims — annotations only, no
content rewrites. Files modified within 20 minutes by concurrent expansion
agents were skipped per protocol.

### Per-department outcome

- **17_STAR_FORMATION — 18/18 files now labeled.** Files 283–286 and
  287–300 each carry 5–8 inline `[LABEL]` tags (files 289–300 were written
  by expansion agents at 04:30 and already contained `(LABEL)` parenthetical
  annotations; standard bracket labels were added on top). `evidence_labels`
  present in all front-matter blocks.
- **18_GALAXIES — 20/20 files labeled.** The 10 morphology/AGN files that
  showed zero *bracketed* labels in the audit (`dwarf`, `elliptical`,
  `galaxy_clusters`, `irregular`, `lenticular`, `quasars`, `radio_galaxies`,
  `seyfert`, `spiral`, `starburst`) each received 6–8 inline labels;
  `active_galactic_nuclei` (rewritten by an expansion agent) already carries
  21 trailing-label annotations. Note: dept-18 files predominantly use a
  plain trailing-label style (`... DIRECTLY OBSERVED.`), which the original
  audit scan undercounted.
- **19_LARGE_SCALE_STRUCTURE — 16/16 files labeled.** All 16 treatises now
  carry 6–8 inline labels each (previously 3 instances total). FM
  `evidence_labels` verified on all files.
- **24_GRAVITATIONAL_WAVES — 14/14 files labeled.** All 12 previously
  unlabeled/under-labeled files (`em_counterparts`, `gw_data_analysis`,
  `interferometric_detectors`, `multimessenger_cosmology`,
  `multimessenger_reconstruction`, `neutrino_astronomy`,
  `neutron_star_black_hole_mergers`, `space_based_gw_observatories`,
  `gravitational_wave_detection`, `gravitational_wave_sources`,
  `gravitational_wave_theory`, `pulsar_timing_arrays`) plus the two binary
  merger files now carry 5–9 inline labels each.
- **27_ASTROBIOLOGY — 18/18 files labeled; FM violation resolved.** All 18
  front-matter blocks now include `evidence_labels:` (added by the
  astrobiology expansion rewrite). Low-coverage files
  (`463, 464, 465, 466, 467, 468, 472, 474, 475, 476, 478`) received 7–8
  inline labels each; the biosignature/technosignature/SETI files
  (`469–471, 473, 477`) use `**Status**: LABEL` annotations (5–7 per file)
  written by the expansion agent.

### Caveats

- Label placement was heuristic (sentence-final factual claims); a small
  number of labels may sit on definitional or summary sentences where a
  different §4 label would be marginally more precise. No claim content was
  altered.
- Dept-18 plain-trailing-label style and dept-27 `**Status**:` style are
  non-bracket conventions; both satisfy §4 intent but differ from the
  `[LABEL]` form used elsewhere — optional harmonization pass recommended.
- `cosmic_flows.md` was labeled after its expansion-agent write settled
  (>20 min mtime rule observed throughout).
