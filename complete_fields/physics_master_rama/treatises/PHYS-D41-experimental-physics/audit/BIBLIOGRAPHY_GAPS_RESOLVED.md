---
title: "PHYS-D41 — BIBLIOGRAPHY GAP CLOSURE AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D41-experimental-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: 2026-11-24
scope: Named-but-uncited references recorded in SESSION CONTINUITY RECORDs of
method: Each candidate was verified by web search against independent
---
# PHYS-D41 — BIBLIOGRAPHY GAP CLOSURE AUDIT

**Date:** 2026-11-24
**Scope:** Named-but-uncited references recorded in SESSION CONTINUITY RECORDs of
`installments/PHYS-D41-Inst-04.md`, `Inst-05.md`, `Inst-06.md`, and the
`references`/`notes` fields of `00_metadata.json`.
**Method:** Each candidate was verified by web search against independent
publications (INSPIRE, INIS, IEEE/APS/Springer/Elsevier records, world-radio-history
archive). Only verified details were added; nothing fabricated. No installment or
metadata files were modified.

## Gap list collected

| # | Gap (source) | Status |
|---|--------------|--------|
| 1 | McIntyre excess-noise theory — named in §5.7/Inst-05, no key | RESOLVED → B71 |
| 2 | Friis 1944 noise-figure cascade — named in §4.9/Table 5.1 | RESOLVED → B72 |
| 3 | Kendall queueing reference — named in §4.12, no key | RESOLVED → B73 |
| 4 | IEEE Std 1241 (ENOB/SINAD convention) — named in §5.1/Table 5.1 | RESOLVED → B74 |
| 5 | SRIM range tables — referenced generically, no key | RESOLVED → B75 |
| 6 | Highland θ₀ constant — attributed to PDG only | RESOLVED → B76 (primary source added alongside B54) |
| 7 | Hecht equation (charge collection) — named in §5.4, no key | RESOLVED → B77 |
| 8 | Shockley–Ramo theorem — named in §5.4, no key | RESOLVED → B78 |
| 9 | Birks quenching law constants — named in §5.6, no key | RESOLVED → B79 |
| 10 | Lutz et al. 1988 [D41-B24] "Silicon microstrip detectors" NIM A 273 (1988), 511–516 — pagination unverified | STILL UNVERIFIED — remains deliberately uncited |

## Entries added to `plan/BIBLIOGRAPHY.md` (new section "Additional verified
entries", keys continue the [D41-Bnn] scheme)

- **B71** McIntyre, R. J. "Multiplication noise in uniform avalanche photodiodes."
  *IEEE Trans. Electron Devices* ED-13 (1966), 164–168. DOI 10.1109/T-ED.1966.15651.
- **B72** Friis, H. T. "Noise figures of radio receivers." *Proc. IRE* 32 (1944),
  419–422. DOI 10.1109/JRPROC.1944.232049.
- **B73** Kendall, D. G. "Stochastic processes occurring in the theory of queues
  and their analysis by the method of the imbedded Markov chain." *Ann. Math.
  Statist.* 24 (1953), 338–354. DOI 10.1214/aoms/1177728975.
- **B74** IEEE Std 1241-2023, *IEEE Standard for Terminology and Test Methods for
  Analog-to-Digital Converters*. IEEE, 2023 (supersedes 2010 edition; cite 2023).
- **B75** Ziegler, J. F.; Ziegler, M. D.; Biersack, J. P. "SRIM – The stopping and
  range of ions in matter (2010)." *Nucl. Instrum. Methods B* 268 (2010),
  1818–1823. DOI 10.1016/j.nimb.2010.02.091.
- **B76** Highland, V. L. "Some practical remarks on multiple scattering." *Nucl.
  Instrum. Methods* 129 (1975), 497–499. DOI 10.1016/0029-554X(75)90743-0
  (erratum Nucl. Instrum. Methods 161 (1979), 171).
- **B77** Hecht, K. "Zum Mechanismus des lichtelektrischen Primärstromes in
  isolierenden Kristallen." *Z. Phys.* 77 (1932), 235–245. DOI
  10.1007/BF01338917.
- **B78** Shockley, W. "Currents to conductors induced by a moving point charge."
  *J. Appl. Phys.* 9 (1938), 635–636. DOI 10.1063/1.1710367; and Ramo, S.
  "Currents induced by electron motion." *Proc. IRE* 27 (1939), 584–585. DOI
  10.1109/JRPROC.1939.228757.
- **B79** Birks, J. B. "Scintillations from organic crystals: specific fluorescence
  and relative response to different radiations." *Proc. Phys. Soc. A* 64 (1951),
  874–877. DOI 10.1088/0370-1298/64/10/303.

## Skipped / unverified

- **B24 (Lutz et al. 1988)** — multiple searches could not confirm the
  "Silicon microstrip detectors" article at NIM A 273 (1988) pages 511–516.
  Searches surfaced other real NIM A 273 (1988) papers (Kemmer & Lutz p. 588;
  Anzivino et al. p. 615; Buttler et al. p. 778) but not the cited title at
  those pages. Per the standing rule, B24 remains **not cited anywhere** and
  pagination stays flagged. Recommend deletion or replacement with a verified
  review (e.g., Richter & Lutz tutorial) at Part 15.
- **Dilution-fridge Q̇ ∝ T² scaling** (Inst-06) — flagged Level C approximation,
  not a named publication; no bibliography entry attempted.
- **Gas-tube conductance correction formula** (Inst-06) — flagged for exact-form
  verification; a candidate monograph (O'Hanlon, *A User's Guide to Vacuum
  Technology*) exists but was not needed for the documented gap list and was
  not added.

## Remaining gaps (not closure-blocking)

- All beam/vacuum/cryogenics/detector numerical values remain typical-class
  Level B/C (no instrument-cited measurements) — a content-flag, not a
  citation gap.
- B24 citation status still open (see above).
- Part 15 still needs to convert BIBLIOGRAPHY.md entries 1–79 to formal
  bibliography format and re-key in-text citations for B71–B79 where the
  continuity records named them.
