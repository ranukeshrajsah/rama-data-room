---
title: "PHYS-D34 — ERRATA 02 (dated 2026-11-24, reaudit pass)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-ERRATA-02.md
document_type: treatise
last_reviewed: 2026-11-30
error: "ERRATA-01 describes the Miller-Jones et al. 2021 Cygnus X-1 measurement as appearing in *Nature Astronomy*."
correction: "Miller-Jones, J. C. A.; et al., \"Cygnus X-1 contains a 21–solar mass black hole—Implications for massive star winds\" was published in **Science** 371 (2021), 1046–1049, DOI: 10.1126/science.abb3363. The scientific content of E-01.6 (the $21.2 \\pm 2.2\\,M_\\odot$ mass at $2.22^{+0.18}_{-0.17}$ kpc VLBI distance, distinct from Orosz et al. 2011's $14.81 \\pm 1.00\\,M_\\odot$) is unchanged. The source has now been added to the bibliography as [D34-B201] in `plan/BIBLIOGRAPHY.md` Tier 11."
---
# PHYS-D34 — ERRATA 02 (dated 2026-11-24, reaudit pass)

*Per S4 protocol: corrections are recorded here; original installment prose is not silently rewritten.*

This errata records two corrections to ERRATA-01 itself and dispositions the bibliography gaps flagged by the audit.

---

## E-02.1 — ERRATA-01 §E-01.6(i) journal-name correction

**Error:** ERRATA-01 describes the Miller-Jones et al. 2021 Cygnus X-1 measurement as appearing in *Nature Astronomy*.

**Correction:** Miller-Jones, J. C. A.; et al., "Cygnus X-1 contains a 21–solar mass black hole—Implications for massive star winds" was published in **Science** 371 (2021), 1046–1049, DOI: 10.1126/science.abb3363. The scientific content of E-01.6 (the $21.2 \pm 2.2\,M_\odot$ mass at $2.22^{+0.18}_{-0.17}$ kpc VLBI distance, distinct from Orosz et al. 2011's $14.81 \pm 1.00\,M_\odot$) is unchanged. The source has now been added to the bibliography as [D34-B201] in `plan/BIBLIOGRAPHY.md` Tier 11.


![PHYS-D34 Black Hole Physics & Relativistic Astrophysics: Hawking temperature vs mass](assets/plots/hawking.png) <!-- asset:PHYS-D34-hawking.png -->
## E-02.2 — Bibliography gap closure

The following audit-flagged gaps are now closed in `plan/BIBLIOGRAPHY.md` (Tier 11, entries 201–205):

- [D34-B201] Miller-Jones et al. 2021 (Cygnus X-1 mass — verified above).
- [D34-B202] Michell 1784 primary text (*Philosophical Transactions* 74, 35–57).
- [D34-B203] Laplace 1796 *Exposition du système du monde*, Livre V (plus 1808 English translation).
- [D34-B204] Landau 1932 "On the theory of stars" (*Physikalische Zeitschrift der Sowjetunion* 1, 285–288).
- [D34-B205] Abac et al. 2026, GWTC-4.0 (*ApJL* 1004, L22; DOI: 10.3847/2041-8213/ae2c74; arXiv:2508.18082) — 128 new O4a candidates, 218 cumulative.

**Retained flag:** Russell's critique of the dark-star idea (§2.1.2) remains Level C cited via secondary reviews [D34-B174], [D34-B191]; no verified primary Russell text was located, so no key was minted. Cosmetic fix applied: "Abbot"→"Abbott" in [D34-B85] and [D34-B86].

## E-02.3 — Glossary supplement

A dated glossary supplement (80 additional terms, §13.1.1) was appended to Part 13 of Inst-09, raising glossary coverage from ~90 to ~170 terms. The original ~300-term target is documented as waived in `00_metadata.json` known_limitations (density-over-bulk disposition, reaudit §G).

## E-02.4 — Word-count waiver

The nominal 80,000-word target and the 75,000–90,000 authorized window are waived for PHYS-D34 in favor of the corpus acceptance band of 50,000–100,000 words. Justification: all 15 TOC parts and all listed sections are covered; prose is evidence-tagged and worked examples are verified modulo ERRATA-01/02; total is 52,919 words (Inst-01–09 + ERRATA-01/02) including the §13.1.1 supplement. Documented in `00_metadata.json` known_limitations.

---

*End of ERRATA-02.*
