---
title: "PHYS-D14 CLASSICAL OPTICS — BIBLIOGRAPHY GAP RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24. **Scope:** named-but-uncited works flagged in"
---
# PHYS-D14 CLASSICAL OPTICS — BIBLIOGRAPHY GAP RESOLUTION AUDIT

**Date:** 2026-11-24. **Scope:** named-but-uncited works flagged in
`00_metadata.json` known_limitations and SESSION CONTINUITY RECORDs of
installments 2, 3, and 4 (Kirchhoff radiation laws; Biot optical activity), plus a
sweep for other named works discussed in installments without bibliography keys.

## Method

Each candidate was verified via independent web sources (publisher/DOI records,
archive.org full texts, bibliographic references) before entry creation. No
fabricated details. New entries appended as B85–B92 **without renumbering** the
existing B1–B84 (in-text `[D14-Bnn]` citations must remain stable).

## Gaps found in source records

1. **Inst-02 record** — "Kirchhoff radiation laws (boundary)" cited only via
   textbooks/histories; no Tier-1 key. Inst-03 and Inst-04 repeat the flag.
2. **Inst-02/03/04 records** — "Biot optical activity" (Inst-02 §2.7; listed in
   Inst-04 sources note) cited via textbooks/histories only; no primary key.
3. **Inst-02 §2.6** — Euler's 18th-century wave-theory advocacy discussed in
   detail (Nova theoria) with no bibliography entry.
4. **Inst-01 §2.1.2** — Hero of Alexandria's *Catoptrics* (reflection law,
   earliest variational principle) discussed with no bibliography entry.
5. **Inst-02 §2.9 / Fraunhofer-lines context** — Kirchhoff's Fraunhofer-line and
   spectral-analysis papers named in text but no primary keys existed.

## Added keys (plan/BIBLIOGRAPHY.md, "Additional primary sources" section)

| Key | Work | Verification basis |
|---|---|---|
| D14-B85 | Euler, *Nova theoria lucis et colorum*, *Opuscula varii argumenti* t.1, 1746, pp. 169–244 | Euler Archive E88; Oper. Omnia III:5; Persée bibliography |
| D14-B86 | Hero of Alexandria, *Catoptrics*, ed. Schmidt & Nix, *Heronis Alexandrini Opera omnia* II.1, Teubner 1900, pp. 301–372 | PerseusCatalog; Jones (Sciamvs 2001); Geometor — attribution debated, noted |
| D14-B87 | Biot, "Mémoire sur un nouveau genre d'oscillations…", Mém. Inst. t.1, pp. 1–372 (1812–14) | Optical Rotatory Power (archive.org); Fresnel/Girard bibliography |
| D14-B88 | Biot, "Mémoire sur les rotations…axes de polarisation", Mém. Acad. Sci. t.2, pp. 41–136 (1817–18) | Frankel 1976 citation; Wikisource tome 2; Wikipedia chiral-drug ref. |
| D14-B89 | Kirchhoff, "Über die Fraunhofer'schen Linien", Sitzungsber. Berlin 1860, pp. 662–665; Pogg. Ann. 109, 148–150 | Deutsche Biographie; Becker (2001) J. Hist. Astron. |
| D14-B90 | Kirchhoff, "Über den Zusammenhang zwischen Emission und Absorption…", Sitzungsber. Berlin 1860, pp. 783–787 | Deutsche Biographie works list; Planck-history ref. |
| D14-B91 | Kirchhoff, "Ueber das Verhältniss zwischen dem Emissionsvermögen…", Ann. Phys. 109 (1860), 275–301, DOI 10.1002/andp.18601850205 | Wiley DOI record; Physics Book bibliography |
| D14-B92 | Kirchhoff & Bunsen, "Chemische Analyse durch Spectralbeobachtungen", Ann. Phys. 110 (1860), 161–189, DOI 10.1002/andp.18601860602 | Heidelberg heiDOK archive; Wiley DOI record; ADS bibcode |

## Skipped / unverifiable

- **Kirchhoff, "Über die Gesetze der Wärmestrahlung" (Berlin Academy, 1862)** —
  the paper is real (it is where Kirchhoff coined the term *schwarzer Körper*),
  but exact bibliographic details (series, volume, page range) could not be
  verified against primary catalog records during this pass. Marked
  **"unverified — do not cite"** in BIBLIOGRAPHY.md; the α=ε content is already
  covered by B90/B91.
- **Kirchhoff's heat-conduction theorem** (*Mathematische Annalen* 3, 1871) —
  only relevant at the Planck/blackbody boundary; deferred to D06/D15
  bibliographies rather than added here.

## Remaining gaps / notes for later installments

- The 1862 Kirchhoff radiation-laws paper should be re-verified at Part 15
  (formal bibliography pass) — likely findable in *Abhandlungen der
  Königlich Preussischen Akademie der Wissenschaften* or the Berlin
  Sitzungsberichte for 1862.
- Biot's broader 1817–18 memoirs on double refraction
  (Mém. Acad. Sci. t.3, 1818, pp. 177–384, DOI-level detail unverified) may be
  needed when Part 10/11 covers anisotropic media; currently Level B via
  textbooks.
- `00_metadata.json` still reports "(84 entries)" in `references` — per task
  scope it was **not modified**; parent agent may wish to update to "92 entries"
  at the next metadata revision.
- Installments still cite Kirchhoff/Biot via B63/B64/B83/B84 keys in-text;
  the new B85–B92 keys are available for use from Part 6 onward (and may
  retro-fit §5.10 Kirchhoff citations if an editor chooses).
