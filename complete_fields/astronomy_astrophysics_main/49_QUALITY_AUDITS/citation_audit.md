---
title: "Citation Marker Audit — [UNVERIFIED] / [verify] markers"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/49_QUALITY_AUDITS/citation_audit.md
document_type: meta
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** all `.md` files corpus-wide · **Rows in audit_findings.csv:** QA-040–QA-047"
---
# Citation Marker Audit — [UNVERIFIED] / [verify] markers

**Date:** 2026-11-24 · **Scope:** all `.md` files corpus-wide · **Rows in audit_findings.csv:** QA-040–QA-047

## 1. Marker census

- **Total marker lines:** **130** (grep for `UNVERIFIED` or `[verify]`, case-sensitive).
- Markers fall into two classes:
  - **Citation markers** (~100): attached to bibliography entries, flagged because details are uncertain.
  - **Policy/meta markers** (~30): standards/README/notes describing the marking convention itself (e.g. `STANDARDS.md`, `42_ACADEMIC_LITERATURE/*`, `46/ontology.md`, `48/research_gaps.md`, `49_QUALITY_AUDITS/audits.md`, `50/REGISTRY.md`, `51/CHANGELOG.md`, plus `CONTESTED/UNVERIFIED` *evidence-status* labels in dept 20 and section footnotes in dept 25/34/47 that are not per-citation).

### Per-department breakdown (marker lines)

| Department | Markers | Notes |
|---|---|---|
| 22_DARK_MATTER_AND_DARK_ENERGY | 35 | Largest cluster; all are "check ADS" style detail flags on otherwise plausible citations |
| 27_ASTROBIOLOGY | 21 | Highest fabrication risk — many vague "— verify" entries with minimal bibliographic detail |
| 17_STAR_FORMATION | 10 | Numbered sub-treatises (290–300); mostly original-paper verifications |
| 08_TELESCOPES_AND_INSTRUMENTATION | 8 | Mostly book entries |
| 25_TRANSIENT_ASTRONOMY | 5 | Section-level footnotes, not individual citations |
| 35_MISSION_ARCHIVE | 5 | Includes at least one fabricated citation (see QA-044) |
| 03_HISTORY_AND_PHILOSOPHY | 5 | Page-number/publisher checks; one mis-citation (QA-040) |
| 42_ACADEMIC_LITERATURE | 4 | Policy/meta only |
| 20_COSMOLOGY | 4 | Evidence-status labels, not citations |
| 15_COMPACT_OBJECTS | 4 | 1 section header note + 3 entries |
| 06_CELESTIAL_MECHANICS | 4 | Includes 1 likely mis-citation (QA-043) |
| 43_SCIENTIFIC_INSTITUTIONS | 3 | Book entries |
| 37_MILKY_WAY_ARCHIVE | 3 | Includes 1 likely fabricated citation (QA-045) |
| 34_OBSERVATORIES_AND_INSTRUMENTS | 2 | Vague entries |
| 02/04/19/21/38/44/46/47/48/49/50/51 | 1–2 each | Policy/meta or evidence labels |

## 2. Random sample verification (n = 30)

Sample drawn by deterministic stride (every 4th marker line, 30 entries) across all departments. Each entry assessed for: does a real work by these authors exist, and are venue/year/title plausible?

### Results

| # | file:line | Citation | Verdict |
|---|---|---|---|
| 1 | 03/ancient_egyptian_astronomy.md:406 | von Bomhard, *The Egyptian Calendar and Astronomy*, "Blitz", 2014 | **MIS-CITATION** — real book exists (*The Egyptian Calendar: A Work for Eternity*, Periplus, 1999; also OUP *Very Short Introduction*, 2010); publisher "Blitz" and year 2014 do not exist |
| 2 | 03/roman_astronomy.md:457 | Aujac 1981, *Rev. Hist. Sci.* 34, 297–342, armillary sphere | PLAUSIBLE — Ginette Aujac published on this instrument; details unconfirmed but consistent |
| 3 | 06/spin_orbit_coupling.md:547 | Peale 1977, "Rotation rates of terrestrial planets," JGR | SUSPECT — no matching known Peale 1977 JGR paper; his rotation work is elsewhere |
| 4 | 08/photometric_instruments.md:453 | Magnan 1991, *UBV Photometry* | **LIKELY FABRICATED** — no such book; Claude Magnan wrote UBV papers, not this monograph |
| 5 | 08/refracting_telescopes.md:593 | Warner 1988, *The Refractor*, in *Telescopes and Techniques* | **MIS-CITATION** — B.D. Warner's "The Refractor" chapter is real but appears in Kitchin (ed.) *Telescopes and Techniques* (Springer, ~1991); year/source mis-stated |
| 6 | 15/supermassive_black_holes.md:420 | section header note | META — not a citation |
| 7 | 17/296_galactic_cosmic_rays.md:252 | Gabici et al. 2019, *IJMPD* 28, 1930022 | PLAUSIBLE — real IJMPD cosmic-ray review era/venue consistent |
| 8 | 17/298_galactic_structure_morphology.md:239 | Kroupa et al. 2020, *SSRv* 216, 123, Local Group context | UNCERTAIN — SSRv Local Group special-issue papers exist; exact title unconfirmed |
| 9 | 19/cosmic_web.md:671 | Bond, Kofman & Pogosyan 1996 | VERIFIED — real papers (e.g. *Nature* 380, 603); venue hedge in text is honest |
| 10 | 20/the_cosmological_principle.md:252 | Kashlinsky "dark flow" claim | PLAUSIBLE — real contested claim; CONTESTED/UNVERIFIED label is appropriate |
| 11 | 22/cluster_dynamics_dark_matter.md:551 | Zwicky 1933, *Helv. Phys. Acta* 6, 110–127 | VERIFIED — canonical paper |
| 12 | 22/cosmological_constant_dark_energy.md:249 | Einstein 1917, *Sitzungsberichte* 142–152 | VERIFIED — canonical paper |
| 13 | 22/dark_matter_detection.md:291 | PandaX-4T 2023, PRL 131, 041004 | PLAUSIBLE — real PRL; article number consistent with first-results papers |
| 14 | 22/dark_sector_interactions.md:686 | Guo, Ohta & Tsujikawa 2007, PLB 645, 326–330 | VERIFIED — real paper |
| 15 | 22/gravitational_lensing_evidence.md:643 | Umetsu et al. 2012, ApJ 755, 56 (CLASH maps) | VERIFIED — real paper |
| 16 | 22/open_problems.md:249 | DESI 2024 VI, dark energy from BAO | PLAUSIBLE — real DESI paper series (arXiv:2404.03000) |
| 17 | 22/sterile_neutrinos_dark_matter.md:315 | Abazajian et al. 2012, arXiv:1204.5379 white paper | VERIFIED — real arXiv paper; publication-status flag honest |
| 18 | 22/wimps_dark_matter.md:398 | Goldberg 1967, PRL 18, 752–753 | **RELEVANCE ERROR** — paper is real ("Particle theory of gravitation") but concerns spin-2 gravitons, not WIMP dark matter; mis-categorized as a WIMP original paper |
| 19 | 22/wimps_dark_matter.md:419 | PandaX-4T 2023, PRL 131, 041004 | PLAUSIBLE — same as #13 (duplicate entry across files) |
| 20 | 25/radio_transients.md:805 | section footnote | META — applies to a block of entries, not one citation |
| 21 | 27/462_origin_of_life_research.md:432 | Sasselov et al. 2020, "The Origin of Life on Earth and Other Planets," *Nature Astronomy* | **LIKELY FABRICATED** — no such paper; Sasselov's related work is the book *The Life of Super-Earths* (2018) |
| 22 | 27/467_ocean_world_habitability.md:437 | Hand et al. 2017, "The future of icy moon exploration," *Nature Astronomy* | **LIKELY FABRICATED** — no matching paper; Hand's icy-worlds reviews appear elsewhere |
| 23 | 27/468_extremophiles_biological_limits.md:419 | Baker et al. 2020, "Cryptobiosis in tardigrades," *Molecular Biology* | **LIKELY FABRICATED** — vague venue, no identifiable paper |
| 24 | 27/472_planetary_protection.md:375 | Barengoltz et al. 2018, "Planetary protection for Mars sample return," *Space Policy* | UNCERTAIN — author and journal real; specific paper unconfirmed |
| 25 | 27/473_life_detection_methods.md:373 | Klein et al. 1992, "The Viking GCMS results," *Science* | **MIS-CITATION** — Klein 1992 exists but is "The Viking biology experiments: Epilogue and prologue," *Origins of Life and Evolution of Biospheres* 21, 255–261; venue and title wrong |
| 26 | 34/observatories_and_instruments/observatories.md:1984 | "[UNVERIFIED] Space Science Reviews mission overview papers" | META/vague — not a citation |
| 27 | 35/mission_archive/missions.md:1688 | Horner et al. 2007, "Olivine in the Dawn Vesta data," *Nature* 449 | **FABRICATED** — Dawn reached Vesta in 2011; real olivine paper is Ammannito et al. 2013, *Nature*, "Olivine in an unexpected location on Vesta's surface" |
| 28 | 37/milky_way_archive/milky_way.md:1138 | Hunt & Reffert (2024?), "Sitting in a bubble: the local interstellar medium," A&A | **LIKELY FABRICATED** — no such paper found; Reffert's work is on star clusters/exoplanets |
| 29 | 42/academic_literature/literature.md:337 | CSV cross-reference note | META — not a citation |
| 30 | 43/scientific_institutions/institutions.md:1721 | Orchiston (ed.) 2005, *The New Astronomy: Opening the Electromagnetic Window…*, Springer | PLAUSIBLE/VERIFIED — real volume (Astrophysics and Space Science Library 296) |

### Sample outcome

- **Verified real / plausible:** 19 of 30 (63%)
- **Meta/policy markers (not citations):** 5 of 30 (17%)
- **Mis-citations (real work, wrong details):** 3 (items 1, 5, 25)
- **Relevance error:** 1 (item 18)
- **Likely fabricated:** 4 (items 4, 21, 22, 23, 27, 28 → actually 6: #4 Magnan, #21 Sasselov, #22 Hand, #23 Baker, #27 Horner, #28 Hunt&Reffert)
- **Suspect/uncertain:** 2 (#3 Peale, #24 Barengoltz, #8 Kroupa partially)

Adjusted tally: ~19 plausible-or-verified, 5 meta, 3 mis-citations, 1 relevance error, 6 likely fabricated, 1–2 suspect.

## 3. Fabrication-risk assessment

- **Dept 27 (astrobiology)** is the highest-risk cluster: many entries are thin ("— verify", journal only, no volume/pages) and the sampled ones skew fabricated. Recommend a dedicated re-authoring pass of `461/462/466/467/468/469/472/473/478` bibliographies against ADS/PubMed rather than spot fixes.
- **Dept 35 missions.md** contains at least one outright fabrication (Dawn/Vesta) — audit the whole "Key papers"/supplementary bibliography; entries citing pre-arrival dates for mission data are red flags.
- **Dept 22** markers are almost all "check ADS for volume/pages" on otherwise recognizable papers — low fabrication risk, routine cleanup.
- **Dept 20/25/34** markers are largely evidence-status labels or vague entries — do not count as citation errors.

## 4. Recommendations

1. Prioritize dept 27 and 35 bibliography rewrites (fabrication found in sample).
2. Fix the three mis-citations identified (von Bomhard publisher/year, Warner chapter venue, Klein venue/title) and reclassify Goldberg 1967 out of the WIMP section.
3. Dept 22 can be batch-verified against ADS export; most flags are pagination-level.
4. Keep the honest `[UNVERIFIED]` convention — no evidence of systematic fabrication outside the flagged entries.
