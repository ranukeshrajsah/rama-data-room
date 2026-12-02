---
title: "PHYS-D48 — Bibliography Gap Audit"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
---
# PHYS-D48 — Bibliography Gap Audit

Date: 2026-11-24. Scope: documented gaps in `plan/BIBLIOGRAPHY.md` collected from SESSION CONTINUITY RECORDs of installments PHYS-D48-Inst-01.md through Inst-05.md plus `00_metadata.json` → `known_limitations`.

## Gap sources

- Inst-01 record: Kapteyn 1922 and Oort 1932–37 primary sources missing (covered via Sanders 2010 [D48-B70]).
- Inst-02/03/04/05 records: LSND/MiniBooNE anomaly papers lack dedicated keys; primary MACHO/EROS/OGLE survey papers (Alcock et al. 2000; Afonso et al. 2003; Wyrzykowski et al. 2011) missing; Tremaine–Gunn bound cited only via Dodelson & Schmidt [D48-B66]; 3.5 keV line claims need primary-source entries; XENON1T/XENONnT low-energy excess background modeling needs primary entries; Abell 3827 offset claim "pending dedicated bibliography entries".
- `00_metadata.json` known_limitations: same items plus "bibliography entries flagged for verification pass" — all gap-fill entries below verified against publisher/ADS records; no fabricated identifiers or DOIs added.

## Entries added to plan/BIBLIOGRAPHY.md (keys = entry numbers → [D48-Bnn])

| Key | Work | Resolves |
|-----|------|----------|
| 250 | Athanassopoulos et al. (LSND), PRL 81, 1774 (1997) — νμ→νe π-DIF | LSND anomaly |
| 251 | Aguilar et al. (LSND), PRD 64, 112007 (2001) — ν̄μ→ν̄e DAR | LSND anomaly |
| 252 | Aguilar-Arevalo et al. (MiniBooNE), PRL 121, 221801 (2018) — 4.5σ/4.7σ LEE | MiniBooNE anomaly |
| 253 | Aguiar et al. (MiniBooNE & MicroBooNE), PRL 129, 201801 (2022) — 3+1 combined fit | MiniBooNE anomaly follow-up |
| 254 | Alcock et al. (MACHO), ApJ 542, 281–307 (2000) | Primary MACHO survey |
| 255 | Afonso et al. (EROS), A&A 400, 951–956 (2003) — SMC limits | Primary EROS survey |
| 256 | Tisserand et al. (EROS-2), A&A 469, 387–404 (2007) — final Magellanic-Cloud limits | Primary EROS survey (completes 255) |
| 257 | Wyrzykowski et al. (OGLE), MNRAS 416, 2949–2961 (2011) — OGLE-III final MACHO conclusions | Primary OGLE survey |
| 258 | Tremaine & Gunn, PRL 42, 407–410 (1979) — phase-space bound | Replaces reliance on D48-B66 secondary citation |
| 259 | Bulbul et al., ApJ 789, 13 (2014) — 3.55–3.57 keV stacked-cluster line | 3.5 keV claim (cluster stack) |
| 260 | Boyarsky et al., PRL 113, 251301 (2014) — 3.52 keV M31+Perseus line | 3.5 keV claim (single objects) |
| 261 | Aprile et al. (XENON), PRD 102, 072004 (2020) — XENON1T SR0 ER excess | XENON1T excess primary (XENONnT follow-up already covered by entry 100, PRL 129, 161805) |
| 262 | Massey et al., MNRAS 449, 3393–3406 (2015) — Abell 3827 dark-matter offset claim | Abell 3827 flagged entry |
| 263 | van Dokkum et al., MNRAS 477, 669–677 (2018) — ALMA/VLT reanalysis, no offset | Abell 3827 counter-analysis |
| 264 | Kapteyn, ApJ 55, 302–328 (1922) | Historical primary (Inst-01 gap) |
| 265 | Oort, Bull. Astron. Inst. Neth. 6, 249–287 (1932) | Historical primary (Inst-01 gap) |

## Skipped / corrections

- "Tremaine–Gunn 1979 Phys. Lett." — no such paper exists under that title; the canonical bound is PRL 42, 407 (1979) [entry 258]. Verified via APS.
- Boyarsky et al. 2014 page number corrected during verification: PRL 113, **251301** (not 151301).
- XENON1T excess primary is PRD 102, 072004 (2020), not the Science 367, 1441 paper (that is a separate XENON1T result). Corrected via arXiv/APS.
- No items skipped as unverifiable: every gap had at least one verified primary source.

## Remaining gaps / notes for Part 15

- XENONnT "no excess" resolution already covered by existing entry 100; no new entry needed.
- "Oort 1932–37" range: only the verified 1932 BAIN paper was added; no additional Oort paper in that window was located that addresses the missing-mass/rotation context — consider "unverified" if a specific 1933–1937 paper is later cited.
- Some pre-existing entries retain "see #" / "dedup" notes (entries 209, 224, 225) — deferred to Part 15 per the file's usage note.
- Installments and `00_metadata.json` were NOT modified, per task constraints; Part 15 should update the metadata's bibliography-verification limitation when the formal bibliography is generated.
