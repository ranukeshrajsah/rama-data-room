---
title: "CONSISTENCY AUDIT — Cross-Department Duplicate Topics, Domain-ID Collisions, Range Compliance"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/consistency_audit.md
document_type: meta
last_reviewed: 2026-11-24
---
# CONSISTENCY AUDIT — Cross-Department Duplicate Topics, Domain-ID Collisions, Range Compliance

Audit ID: CONS-001
Auditor: consistency agent (49_QUALITY_AUDITS)
Date: 2026-11-24
Corpus root: `astronomy_astrophysics_main/`
Standards applied: `01_CORPUS_ARCHITECTURE/TAXONOMY_MAP.md`, `STANDARDS.md`
Companion machine-readable report: `audit_findings.csv` (rows QA-041..QA-047)
Scope: (1) same-topic treatises across departments — read and cross-checked;
(2) domain_id collisions; (3) domain_id vs department range compliance.

======================================================================
1. SAME-TOPIC FILES ACROSS DEPARTMENTS
======================================================================

Exact-filename duplicates exist in 3 topic groups (4 files, 7 treatises).
All carry distinct, in-range domain_ids — these are taxonomy overlaps, not
ID collisions. Content was read pairwise and key quantities cross-checked.

### 1.1 Fast Radio Bursts — 14 vs 25 (AA-14-242 vs AA-25-433)

Verdict: substantially CONSISTENT on core facts — Lorimer burst 2007,
FRB 121102 z ≈ 0.193 dwarf host, repeater discovery 2015/2016 (Spitler),
SGR 1935+2154 FRB-like event 2020, CHIME/ASKAP/Parkes/FAST samples,
dispersion coefficient 4.15 ms·DM·Δ(ν⁻²), DM_cosmic ≈ 850–1200·z.

Issues found:

- **Factual/internal error in dept 14**: `14_STELLAR_EVOLUTION_AND_DEATH/
  fast_radio_bursts.md` lists "FRB 20121102A — the first repeater;
  localized to a dwarf galaxy" in BOTH §8 (line ~193) and §13 (line ~277).
  No such FRB exists; the name appears to be a corrupted duplicate of
  FRB 121102, and the file already lists FRB 121102 as the first
  repeater — an internal contradiction within the same treatise.
  (MINOR, factual)
- DM framing differs: dept 14 quotes cosmological DM ~1000–2500 pc cm⁻³;
  dept 25 quotes observed range ~100–3500 pc cm⁻³ (all-sky). Not a
  contradiction (different populations) but the boundary should be
  clarified. (INFO)
- Dept 14 §5 dispersion worked example contains an abandoned incorrect
  intermediate ("Δt ≈ −7.5×10⁵ s") before self-correcting to ~425 ms;
  sloppy but final value consistent with dept 25's ~2.1–2.3 s examples.
  (MINOR, editorial)

### 1.2 Gravitational Collapse — 15 vs 21 (AA-15-262 vs AA-21-371)

Verdict: CONSISTENT on physics — Oppenheimer–Snyder 1939, TOV, Choptuik
critical collapse γ ≈ 0.37, Chandrasekhar ~1.44 M☉, failed SNe /
N6946-BH1 flagged CONTESTED in both, DCBH channel ~10⁴–10⁶ M☉.

Issues found:

- **Numerical inconsistency — solar free-fall/collapse timescale**:
  `21_RELATIVISTIC_ASTROPHYSICS/gravitational_collapse.md` §4.1 computes
  t_ff(Sun, ρ̄ = 1.4 g cm⁻³) ≈ 8,200 s ≈ 2.3 h and τ_collapse = π·t_ff;
  the arithmetic is off by ~5× (correct t_ff ≈ 1/(2√Gρ) ≈ 1,600–2,700 s
  depending on convention), and `15_COMPACT_OBJECTS/gravitational_collapse.md`
  §5.1 gives the Oppenheimer–Snyder collapse time for a solar-mass,
  R₀ = R_☉ dust sphere as ≈ 30 min. The two files disagree by a factor
  ~10–14 on the same quantity; dept 21's intermediate value is also
  internally inconsistent (its own formula applied to its own t_ff gives
  ~1.4 h, not 2.3 h). (MINOR, numerical — verify and fix dept 21)
- Dept 21 TOV max mass "2.1–2.5 M☉ (CONTESTED)" vs dept 15 "~2.0–3.0
  M☉ (EOS-dependent)" — compatible ranges, different emphasis; note only.
  (INFO)

### 1.3 Relativistic Jets — 15 vs 21 vs 25 (AA-15-259 / AA-21-370 / AA-25-436)

Verdict: CONSISTENT on mechanism (BZ ∝ a²B²r_g²c scaling and BP both
appear with the same mass scaling; P_BZ(M87*) ~10⁴³–10⁴⁴ erg/s in all
three), Lorentz-factor ranges (AGN Γ ~ 5–50; GRB Γ ~ 100–1000;
microquasar Γ ~ 2–7), superluminal-motion interpretation, and the σ /
composition problem.

Issues found:

- **Fanaroff–Riley divide frequency basis differs**: dept 21 §6.2 cites
  FR boundary "P_1.4GHz ≲ 10²⁵ W/Hz"; dept 25 §8 cites the standard
  "P_178MHz ~ 10²⁵ W/Hz (Ledlow & Owen 1996)". The canonical threshold
  is defined at 178 MHz; dept 21's restatement at 1.4 GHz is a subtle
  quantitative inconsistency. (MINOR)
- Reported max apparent speeds differ by sample: dept 15 "up to ~50c",
  dept 21 "up to ~30c", dept 25 "10–40c" — plausibly different
  source samples rather than contradiction; unify wording during
  verification pass. (INFO)
- Dept 21 §6 header contains a stray "n" artifact on its own line
  (line ~289) — trivial editorial defect. (INFO)

### 1.4 Gravitational Lensing set — 19 strong / 19 weak / 21 general / 22 DM-evidence

Four files cover the same physics under different names (not filename
duplicates). Formulas verified consistent across all four:
α̂ = 4GM/(bc²); θ_E = √(4GM/c² · D_ls/(D_l D_s));
Σ_crit = c²/(4πG) · D_s/(D_l D_ls); 1919 Eddington deflection
1.75″; 1911 Einstein half-value 0.83″ — all agree.

Issues found:

- **Unedited model scratch-work left in published text**:
  `19_LARGE_SCALE_STRUCTURE/strong_gravitational_lensing.md` §5
  (lines ~229–242) contains the generator's abandoned intermediate
  calculation — "≈ 5.3×10⁸ m ≈ 0.03 arcsec. Hmm, that's too small —
  let me redo:" followed by the corrected θ_E ≈ 3×10⁻⁴ rad ≈ 62 arcsec.
  Final answer is reasonable for a cluster lens but the dead-end
  arithmetic should be removed. (MINOR, editorial)
- Dept 22 uses LaTeX ($…$) formatting while depts 19/21 use unicode —
  cosmetic inconsistency only. (INFO)

### 1.5 Other near-topic pairs spot-checked (no contradictions)

- `13_STELLAR_ASTROPHYSICS/neutron_stars.md` vs
  `15_COMPACT_OBJECTS/neutron_star_structure.md`: mass range
  ~1.2–2.3 M☉, M_max ~2–3 M☉, radii ~10–14 km, PSR J1614−2230 ~2.0 M☉
  — consistent.
- `14_STELLAR_EVOLUTION_AND_DEATH/core_collapse_supernovae.md` +
  `supernova_remnants.md` vs `25_TRANSIENT_ASTRONOMY/
  supernova_transients.md`: explosion energy ~10⁵¹ erg, neutrino
  burst ~3×10⁵³ erg, delayed-neutrino mechanism, SN 1987A — consistent.
- `20_COSMOLOGY/dark_matter_cosmology.md` vs `22_DARK_MATTER_AND_DARK_
  ENERGY/evidence_for_dark_matter.md`: complementary scope; no
  conflicting claims found in sampled quantities.

======================================================================
2. DOMAIN_ID COLLISIONS
======================================================================

Full-corpus extraction of `domain_id:` metadata (594 .md files scanned;
standards/registry docs excluded) found **4 collision pairs**, all
benign in nature — each is a department README reusing its single
treatise's domain_id:

| domain_id | Files | Dept |
|-----------|-------|------|
| AA-39-001 | 39_EQUATIONS_AND_MODELS/equations.md + README.md | 39 |
| AA-DISC-001 | 40_SCIENTIFIC_DISCOVERIES/discoveries.md + README.md | 40 |
| AA-SCI-001 | 41_SCIENTISTS_AND_THINKERS/scientists.md + README.md | 41 |
| AA-LIT-001 | 42_ACADEMIC_LITERATURE/literature.md + README.md | 42 |

No cross-department or cross-domain collisions exist. (MINOR)

Additional malformed/odd IDs:
- `05_PHYSICAL_FOUNDATIONS/README.md` uses `domain_id: AA-05-DEPT` —
  non-numeric suffix violates the AA-<DEPT>-<NNN> format; README should
  use an index-style ID (cf. AA-38-INDEX, AA-31-000 conventions used
  elsewhere). (MINOR)

======================================================================
3. DOMAIN_ID vs DEPARTMENT RANGE COMPLIANCE
======================================================================

Checked every domain_id against TAXONOMY_MAP.md ranges for depts
02–30:

- **All standard AA-NN-NNN ids are within their department's numeric
  range** — zero violations of the form "dept dir N but id AA-M-xxx" or
  "numeric part outside lo–hi".
- Non-standard prefixes (known from QA-007) have numeric suffixes all
  inside range: AA-CM-069..086 (dept 06, range 69–086 ✓),
  AA-LSS-321..336 (dept 19, range 321–336 ✓),
  AA-GW-417..430 (dept 24, range 417–430 ✓). Only the prefix is wrong.
- **Dept 28 has been FIXED since QA-001**: all 12 files now carry
  AA-28-479..490 (previously AA-PE-001..012). Recommend updating QA-001
  status OPEN → RESOLVED.
- Reference/archive departments (31–48) use ad-hoc schemes
  (AA-OBJDB-*, AA-SPACE-035, AA-MW-001, AA-CATALOGUES-001, AA-UNS-001,
  AA-KG-*, AA-DATASETS-001, AA-48-001, AA-45-001, AA-43-001,
  AA-36-001, AA-34-001, AA-31-000/001, AA-38-INDEX/001) — consistent
  with the "AA-31+ reference archives" / "AA-44-*" / "AA-46-*" flexibility
  in TAXONOMY_MAP; no range exists to violate. INFO only.

======================================================================
4. EDITORIAL ARTIFACT SWEEP (related finding)
======================================================================

Grep for generator self-talk ("Hmm", "let me redo", "I'm not sure",
"Wait," etc.) found scratch-work residue in ≥11 treatises beyond the
lensing case above:

- 07_OBSERVATIONAL_ASTRONOMY/adaptive_optics.md (lines ~231, 239, 247 —
  unresolved actuator-count uncertainty for SAXO/SCExAO/MagAO-X)
- 07_OBSERVATIONAL_ASTRONOMY/interferometry.md (~203, SUSI baseline)
- 04_MATHEMATICS/ordinary_differential_equations.md (~227–232)
- 21_RELATIVISTIC_ASTROPHYSICS/relativistic_hydrodynamics.md (~301)
- 10_PLANETARY_SCIENCE/impact_cratering.md (~65)
- 20_COSMOLOGY/recombination_and_photon_decoupling.md (~480)
- 09_SOLAR_PHYSICS/coronal_mass_ejections.md (~118);
  solar_oscillations_helioseismology.md (~143)
- 06_CELESTIAL_MECHANICS/orbital_migration.md (~134)
- 37_MILKY_WAY_ARCHIVE/milky_way.md (~645)
- 08_TELESCOPES_AND_INSTRUMENTATION/reflecting_telescopes.md (~279);
  detectors_and_imaging_sensors.md (~176)
- 19_LARGE_SCALE_STRUCTURE/strong_gravitational_lensing.md (~235)

These passages contain abandoned intermediate arithmetic and explicit
uncertainty about instrument specifications — any numbers stated inside
them are unverified and may contradict the file's own final values.
(MAJOR for verification purposes: affected values need re-derivation
during the dept verification pass.)

======================================================================
SUMMARY
======================================================================

- 7 duplicate-topic treatises across 3 filename groups + 1 lensing
  cluster: core physics and key numbers are mutually consistent.
  Concrete defects: 1 bogus FRB name + internal contradiction
  (dept 14), 1 ~10× timescale error (dept 21 §4.1), 1 FR-divide
  frequency inconsistency (dept 21 §6.2), dead-end scratch math in
  dept 19 strong lensing.
- domain_id collisions: 4 benign README/treatise pairs (depts 39–42);
  1 malformed AA-05-DEPT README id. No cross-department collisions.
- Range compliance: PASS — every numeric domain_id lies inside its
  department's taxonomy range; only non-numeric prefixes (QA-007,
  already logged) and the now-fixed dept-28 scheme needed attention.
- New systemic issue surfaced: generator scratch-work residue in
  ≥11 treatises — recommend a corpus-wide cleanup + value re-check.

New CSV rows: QA-041 .. QA-047 (QA-031..QA-040 already used by the
placeholder/structure audit). QA-001 (dept-28 domain_ids) verified
RESOLVED — status updated in audit_findings.csv.
======================================================================
END OF CONSISTENCY AUDIT





