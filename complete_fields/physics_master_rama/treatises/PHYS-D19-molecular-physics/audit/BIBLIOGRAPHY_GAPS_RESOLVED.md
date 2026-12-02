---
title: "PHYS-D19 — BIBLIOGRAPHY GAP RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** `treatises/PHYS-D19-molecular-physics/plan/BIBLIOGRAPHY.md` · **Method:** gap list collected from SESSION CONTINUITY RECORD (end of `installments/PHYS-D19-Inst-01.md`) and `00_metadata.json` `known_limitations`; every candidate verified via web_search against catalog/DOI records. No entry was fabricated; unverifiable items are marked as such below."
---
# PHYS-D19 — BIBLIOGRAPHY GAP RESOLUTION AUDIT

**Date:** 2026-11-24 · **Scope:** `treatises/PHYS-D19-molecular-physics/plan/BIBLIOGRAPHY.md` · **Method:** gap list collected from SESSION CONTINUITY RECORD (end of `installments/PHYS-D19-Inst-01.md`) and `00_metadata.json` `known_limitations`; every candidate verified via web_search against catalog/DOI records. No entry was fabricated; unverifiable items are marked as such below.

## Gap sources

- Continuity record "KNOWN ERRORS REQUIRING REVIEW": Deslandres, Fortrat, Kratzer named in Part 2 text without dedicated bibliography keys — previously cited via Herzberg/Bernath/Brown–Carrington ([D19-B42], [D19-B46], [D19-B50]).
- Continuity record "NEXT GENERATION TASK" / §2.4 preamble names: Kossel (1916 ionic theory), Le Bel (1874 stereochemistry), Kekulé (1865/1872 detail).
- `00_metadata.json` `known_limitations` field contains only "Installments 2–10 pending; Parts 2b–15 incomplete" — a work-progress note, not a bibliography gap; no action needed.
- `van't Hoff` and `Arrhenius` were already keyed ([D19-B05], [D19-B06]); no duplicates added.

## Entries added (keys D19-B87–B94)

Appended as "Addendum — historical primary sources added during gap resolution" in `plan/BIBLIOGRAPHY.md`, before the Usage note:

| Key | Source | Verification |
|-----|--------|--------------|
| B87 | Deslandres, H. *Comptes Rendus* 103 (1886), 375–379 (+ 1885–88 series; thesis 1888) | Verified via NBS Misc. Pub. 281 bibliography + Lequeux 2022 (J. Astron. Hist. Heritage); Royal Society obituary confirms 1888 band-spectra thesis |
| B88 | Fortrat, R. *J. Phys. Radium* 5 (1924), 33–50, DOI 10.1051/jphysrad:019240050203300 | Verified — EDP Sciences record; same paper explicitly presents the "diagramme Fortrat" (confirmed by Ruedy 1929 J. Phys. Radium commentary) |
| B89 | Kratzer, A. *Z. Physik* 3 (1920), 289–307, DOI 10.1007/BF01327754 | Verified — Springer/Zenodo record; title "Die ultraroten Rotationsspektren der Halogenwasserstoffe" (the Kratzer-formula paper) |
| B90 | Kossel, W. *Ann. Phys.* (4th ser.) 49 (1916), 229–324, DOI 10.1002/andp.19163540302 | Verified — Wiley/Annalen record; title "Über die Molekülbildung als Frage des Atombaus" |
| B91 | Le Bel, J. A. *Bull. Soc. Chim. France* (2e série) 22 (1874), 337–347 | Verified — multiple independent sources incl. Fechete 2016 *Comptes Rendus Chimie* 19:3–9 and Wikipedia chirality timeline |
| B92 | Kekulé, A. *Ann. Chem. Pharm.* 106(2) (1858), 129–159, DOI 10.1002/jlac.18581060202 | Verified — tetravalent-carbon paper |
| B93 | Kekulé, A. *Bull. Soc. Chim. France* (3e série) 3 (1865), 98–110; German version *Ber. Dtsch. Chem. Ges.* 3 (1870); full text *Ann. Chem. Pharm.* 137(2) (1866), 129–196, DOI 10.1002/jlac.18661370202 | Verified — BSCF page range confirmed by BnF/Gallica record and secondary literature; Annalen record verified |
| B94 | Kekulé, A. *Ann. Chem. Pharm.* 162(1) (1872), 77–124, DOI 10.1002/jlac.18721620110 | Verified — printed title is "Ueber einige Condensationsproducte des Aldehyds" but this is the paper completing the benzene-constitution saga (per 2022 EJOC Kekulé-perspective and Annals of Science 1985) |

## Skipped / flagged items

- **Kekulé Berichte BDCG 3 (1870) page range for the German 1865 benzene paper:** commonly cited as 1305–1307 in secondary literature, but I could not confirm the page range directly against the catalog record. B93 cites the volume/year without a page range and explicitly flags that the page range in existing archival pointer [D19-B41] ("Berichte … 3, 1334–1434") "should be re-checked against catalog records." **Unverified page range — flagged, not fabricated.**
- **Kekulé "dream of the snake" anecdote:** a historical anecdote (first recounted in Kekulé's 1890 Benzolfest speech), not a publication — no bibliography entry appropriate; belongs in Part 2 narrative text only.
- **Kossel's second 1916 Göttingen paper** ("Über Molekülbindung in Kristallen," *Nachrichten der Gesellschaft der Wissenschaften zu Göttingen* 1916): referenced in secondary literature but the exact page range was not confirmed in this pass — B90 cites the verified Annalen paper instead, which is the canonical ionic-bond source.
- **Deslandres full series:** B87 anchors on the verified 1886 Comptes Rendus paper; the full 1885–1888 series and 1888 thesis are noted descriptively rather than enumerated page-by-page (unverified individual entries).
- **Fortrat's earlier papers** in *Annales de Chimie et de Physique* / *Comptes Rendus* (pre-1924 band work): existence confirmed via CTHS biography and secondary citations, but exact titles/pages not verified — noted descriptively in B88.

## Remaining gaps / follow-ups

- [D19-B41] archival pointer's Kekulé Berichte page range ("1334–1434") conflicts with the usual secondary citation (~1305–1307); recommend correction at Part 15 formalization.
- If Part 2 text later needs Franck's 1912/1913 photodissociation papers or Imes's infrared band papers, those are not yet keyed — Franck–Condon is covered via [D19-B30] (Franck 1926 + Condon 1926).
- `00_metadata.json` and installment files were NOT modified, per task scope; in-text [D19-Bnn] keys in installments still resolve to pre-addendum numbering (B87–B94 are available for future installments).
