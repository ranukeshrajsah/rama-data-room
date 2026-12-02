---
title: "PHYS-D22 — Bibliography Gap Resolution Audit"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: 2026-11-24
scope: "documented flags in `installments/PHYS-D22-Inst-03.md`, `Inst-04.md`, `Inst-05.md`"
---
# PHYS-D22 — Bibliography Gap Resolution Audit

**Date:** 2026-11-24
**Scope:** documented flags in `installments/PHYS-D22-Inst-03.md`, `Inst-04.md`, `Inst-05.md`
SESSION CONTINUITY RECORDs and `00_metadata.json` known_limitations (no
`known_limitations` key present; `open_problems` and continuity flags used instead).
`00_metadata.json` and installment files were NOT modified.

## Gap list collected

| # | Flag | Source |
|---|------|--------|
| a | Oscillation worked example: two-flavor approx & "1.27 coefficient" vs NuFIT central values | Inst-03/04/05 records |
| b | Eightfold-way octet figure removed during trimming — candidate errata | Inst-03/04/05 records |
| c | PMNS angles (θ12≈33.4°, θ23≈45–49°, θ13≈8.5°, δ≈−90°) and CKM Wolfenstein params are NuFIT/PDG-era approximations | Inst-03/04/05 records |
| d | Muon-decay radiative correction quoted ~4‰; check vs precise δ_EW | Inst-03/04/05 records |
| e | W-mass worked example used effective sin²θ_W = 0.23122 (leptonic, MS-bar) in tree-level formula — scheme/value choice | Inst-04/05 records |
| f | Vacuum-stability scale left unspecified pending audit check | Inst-05 record |
| g | Flavor-anomaly status described qualitatively "as of cutoff" | Inst-05 record |
| h | `00_metadata.json` known_limitations — key absent; no extra entries | metadata |

## Entries added to `plan/BIBLIOGRAPHY.md` (new "Tier 5 — Gap-fill additions")

| Key | Entry | Resolves |
|-----|-------|----------|
| B59 | Esteban et al., NuFit-6.0, JHEP 12 (2024) 216, arXiv:2410.05380, DOI 10.1007/JHEP12(2024)216 | a, c — authoritative current PMNS central values (θ12≈33.7°, θ13≈8.56°, δCP NO≈212°/IO≈274°, Δm²); supersedes generic B50 |
| B60 | Erler & Freitas, "Electroweak Model and Constraints on New Physics," RPP 2024 (pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf; 2026 ed. de Blas/Dittmaier/Kogler) | e, c — sin²θ_W scheme definitions (on-shell vs MS-bar), electroweak precision observables |
| B61 | Kinoshita & Sirlin, "Radiative Corrections to Fermi Interactions," Phys. Rev. 113 (1959), 1652–1660, DOI 10.1103/PhysRev.113.1652 | d — canonical order-α RC to muon decay |
| B62 | Sirlin, "Electromagnetic Corrections, Current Algebra, and the Intermediate Boson," Phys. Rev. Lett. 19 (1967), 877–880, DOI 10.1103/PhysRevLett.19.877 (+ Sirlin review arXiv:hep-ph/0309187 giving δ_μ = −4.1995×10⁻³ + 1.5×10⁻⁶) | d — precise δ_EW coefficient; the "~4‰" flag resolves to δ_μ ≈ −4.2×10⁻³ |
| B63 | Degrassi et al., "Higgs mass and vacuum stability in the SM at NNLO," JHEP 08 (2012) 098, arXiv:1205.6497, DOI 10.1007/JHEP08(2012)098 | f — vacuum stability analysis |
| B64 | Buttazzo et al., "Investigating the near-criticality of the Higgs boson," JHEP 12 (2013) 089, arXiv:1307.3536, DOI 10.1007/JHEP12(2013)089 | f — instability scale Λ_I ≈ 10¹⁰–10¹² GeV |
| B65 | Ne'eman, "Derivation of Strong Interactions from a Gauge Invariance," Nucl. Phys. 26 (1961), 222–229, DOI 10.1016/0029-5582(61)90134-1 | b — independent SU(3) eightfold-way derivation supporting octet-figure errata |

## Verification method

All entries verified via web_search against primary records (APS/journal pages,
INSPIRE, arXiv, nu-fit.org parameter tables, PDG review PDFs). No fabricated
DOIs/ISBNs. One candidate — Marciano & Sirlin PRL 71 (1993) — could not be
confirmed in search results and was therefore NOT added (skipped).

## Skipped / partially resolved

- **(b) eightfold-way figure itself**: the figure is a document artifact, not a
  bibliography gap. B65 supplies the source citation; the actual figure
  restoration/errata decision remains an installment-edit task (out of scope —
  installment files must not be modified).
- **(g) flavor-anomaly status**: no specific flagged citation required; existing
  LHCb living-anchor entry suffices. Status remains qualitative pending later
  installments.
- **(h)** no `known_limitations` key exists in 00_metadata.json — nothing to resolve.

## Remaining gaps for later installments

- Exact NuFIT 6.0 central values/uncertainties should be re-verified against
  nu-fit.org tables (http://www.nu-fit.org) when Parts 7+ cite them; B59 is the
  correct primary reference.
- W-mass sin²θ_W choice (flag e): B60 defines the schemes; the treatise should
  state which scheme the 0.23122 value assumes (leptonic MS-bar).
- Two-flavor oscillation worked example (flag a) still needs a numerical
  correction when installments are next edited — B59 supplies inputs.
- PDG annual edition citation should be refreshed at each research cutoff
  (B47 covers the general series; B60 pins the 2024 electroweak review).
