---
title: "PHYS-D40 — BIBLIOGRAPHY GAP CLOSURE AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D40-medical-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: 2026-11-24
scope: Named-but-uncited references recorded in the SESSION CONTINUITY
method: Each candidate was verified by web search against independent
---
# PHYS-D40 — BIBLIOGRAPHY GAP CLOSURE AUDIT

**Date:** 2026-11-24
**Scope:** Named-but-uncited references recorded in the SESSION CONTINUITY
RECORDs of `installments/PHYS-D40-Inst-01.md` through `Inst-04.md`, the
`known_limitations` field of `00_metadata.json`, and bibliography flags noted
in `plan/` files. In particular: the ICRP-140 flag for Part 12, the FLASH
Level-D research front, and the "B42 / TG-142 wrong-domain" note.
**Method:** Each candidate was verified by web search against independent
records (icrp.org, journals.sagepub.com, Science/AAAS, PubMed/PMC, PNAS,
Radiotherapy and Oncology/Elsevier, JAMA Network, Wiley/AAPM). Only verified
details were added; nothing fabricated. No installment or `00_metadata.json`
files were modified.

## Gap list collected

| # | Gap (source) | Status |
|---|--------------|--------|
| 1 | ICRP 140 flagged for Part 12 reference archive (`00_metadata.json` known_limitations; Inst-04 NOTE) | RESOLVED — entry 59 was **erroneous** (title + volume/year did not correspond to any ICRP publication); corrected in place to the real ICRP Publication 140 |
| 2 | FLASH-related Level-D works (Inst-02 §2.9.2 names Curie Institute, Penn lineage, CHUV, CERN/PSI human treatments; Inst-03/04 carry FLASH as unresolved Level-D mechanism) | RESOLVED → B116–B121 |
| 3 | "B42 / TG-142 wrong-domain removed" flag | VERIFIED — no action needed; entry 42 (TG-142) is a genuine, correctly-cited, in-domain report (see below) |
| 4 | Oldendorf SPECT/CT precursor, flagged "Level C — not in the primary bibliography" (Inst-02 §2.10) | STILL UNVERIFIED for primary citation — remains deliberately uncited |
| 5 | Bourhis et al. "transient oxygen depletion" hypothesis paper (mechanism hypothesis named in Inst-02 §2.9.2, Part 11 §11.3) | UNVERIFIED — exact bibliographic record could not be confirmed by search; not cited |

## Corrections and additions to `plan/BIBLIOGRAPHY.md`

### Corrected in place

- **Entry 59** — previously read "Occupational Radiological Protection:
  Protecting Workers and the Public from Radiation in Medical Care. ICRP
  Publication 140. Annals of the ICRP 51(3/4), 2021." Verification showed that
  **no ICRP publication carries that title**; the real ICRP Publication 140 is
  *Radiological Protection in Therapy with Radiopharmaceuticals*, Ann. ICRP
  48(1), 2019 (Yonekura, Mattsson, Flux, Bolch, Dauer, Fisher, Lassmann,
  Palm, Hosono, Doruff, Divgi, Zanzonico). Entry 59 was corrected to this
  citation, with a note that ICRP 139 (2018, interventional procedures) and
  ICRP 149 (2021, brachytherapy) are the related occupational-in-medicine
  reports should Parts 11–12 need them. **Note for downstream writers:** the
  `00_metadata.json` note "ICRP 140 (2021) occupational revision" is likewise
  inaccurate — the 2021-relevant occupational-in-medicine reports are ICRP
  139/149; ICRP 140 is the radiopharmaceutical-therapy report.

### Entries appended (new section "Additional verified entries",
keys continue the [D40-Bnn] scheme → B116–B121)

- **B116** Favaudon et al. 2014 — first FLASH-effect demonstration,
  *Sci. Transl. Med.* 6(245):245ra93, DOI 10.1126/scitranslmed.3008973.
- **B117** Montay-Gruel et al. 2018 — first X-ray FLASH proof of concept,
  *Radiother. Oncol.* 129(3):582–588, DOI 10.1016/j.radonc.2018.08.016.
- **B118** Montay-Gruel et al. 2019 — long-term neurocognitive FLASH benefits
  and reduced ROS/H₂O₂ mechanism, *PNAS* 116(22):10943–10951,
  DOI 10.1073/pnas.1901777116.
- **B119** Bourhis et al. 2019 — clinical-translation review (dose-rate/pulse
  parameters), *Radiother. Oncol.* 139:11–17, DOI 10.1016/j.radonc.2019.04.008.
- **B120** Bourhis et al. 2019 — first-in-human FLASH treatment (electron
  beam, 5.6-MeV linac, CHUV Lausanne, Oct 2018), *Radiother. Oncol.*
  139:18–22, DOI 10.1016/j.radonc.2019.06.019.
- **B121** Mascia et al. 2023 — FAST-01 first-in-human proton FLASH
  (Cincinnati Children's/UC Health), *JAMA Oncol.* 9(1):62–69,
  DOI 10.1001/jamaoncol.2022.5843.

### Corrections surfaced for Part 12 (installments NOT modified per task scope)

Inst-02 §2.9.2 attributes the first human FLASH treatments to "proton FLASH
at CERN/PSI, photon FLASH at CHUV Lausanne." The verified record is:
first-in-human FLASH was **electron FLASH at CHUV** (Bourhis 2019, B120);
first-in-human **proton** FLASH was **FAST-01 at Cincinnati Children's/UC
Health** (Mascia 2023, B121), not CERN/PSI. CERN's CLEAR facility does run
VHEE/FLASH-related studies, but the "proton FLASH at CERN/PSI" phrasing is
not supported by the primary literature. Part 12 should correct this when
written; flagged here because installments must not be edited in this pass.

## Skipped / unverified

- **Oldendorf SPECT precursor (Inst-02 §2.10, Level C)** — secondary
  histories document Oldendorf's early emission-tomography device (1960s),
  but no primary publication could be confirmed by search (candidate:
  Oldendorf EH, *Radiology* 1961, "Topographic brain study with
  radiocaesium" — unconfirmed). Per corpus rule: unverified — do not cite.
- **Bourhis et al., "Hypothesis: FLASH effect explained by transient oxygen
  depletion during the radiolytic oxygen consumption"** (*Radiother. Oncol.*
  2019;130(2):190–195, widely cited in FLASH reviews) — multiple searches
  could not surface the record's bibliographic details (journal/volume/pages
  unconfirmed). Marked **unverified — do not cite** until a primary record
  (PubMed/Sage) is confirmed.
- **"Limoli et al., 'Pioneer studies on FLASH radiotherapy: dose-rate'"** —
  title could not be matched to a real publication; not cited.

## Remaining gaps / watch items

- **TG-142 (entry 42):** verified — Klein et al., "Task Group 142 report:
  quality assurance of medical accelerators," *Medical Physics* 2009;
  36(9):4197–4212, DOI 10.1118/1.3190392. It is linac/medical-accelerator
  QA — squarely in-domain, not a wrong-domain item; entry retained as-is.
- **ICRP 139 (2018) and ICRP 149 (2021)** — real, verified occupational-
  protection-in-medicine reports not yet in the bibliography; add in Part 11/12
  if occupational-protection depth requires them.
- **FLASH mechanism (Level D)** — still unresolved by design; B116–B121 give
  the citable primary/clinical anchors for Parts 11–12 without asserting a
  mechanism.
- **AI-assisted planning / MR-linac MC / FLASH recombination validity** —
  unresolved research questions (Inst-02/04 records); no dedicated citations
  yet; consider vendor-agnostic reviews when Parts 9–11 are written.
