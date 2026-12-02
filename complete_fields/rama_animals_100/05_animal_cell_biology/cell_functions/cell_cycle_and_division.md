---
title: The Animal Cell Cycle and Division
corpus_id: animals
domain: 05_animal_cell_biology
subdomain: cell_functions
topic: cell_cycle_and_division
anatomical_system: cellular
document_type: foundations
biological_scale: cellular
geographic_scope: global — universal eukaryotic cell-cycle machinery in animals
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/05_animal_cell_biology/cell_functions/cell_cycle_and_division.md
---

The **cell cycle** is the ordered sequence of events by which a cell duplicates its contents and divides into two daughter cells. In animals, the cell cycle is the engine of growth, development, tissue maintenance, and reproduction — and its dysregulation is the basis of cancer. This document covers the phases of the cell cycle, the molecular machinery that drives and controls it, and how division differs across animal cell types and lineages.

## Phases of the cell cycle

The eukaryotic cell cycle is divided into two broad phases:

### Interphase (~90% of cycle time)

- **G1 (Gap 1)** — cell growth, protein synthesis, organelle duplication; the cell decides whether to divide, differentiate, or exit the cycle (quiescence/G0). Duration varies enormously: minutes in early embryonic cells, days to years in adult tissues.
- **S (Synthesis)** — DNA replication; each chromosome is duplicated into two sister chromatids joined at the centromere.
- **G2 (Gap 2)** — further growth; preparation for mitosis; DNA damage checkpoint verification.

### M phase (mitosis and cytokinesis)

- **Prophase** — chromatin condenses into visible chromosomes; nuclear envelope breaks down; spindle apparatus forms from microtubules nucleated at centrosomes.
- **Prometaphase** — spindle microtubules attach to kinetochores on chromosomes.
- **Metaphase** — chromosomes align at the metaphase plate; the spindle assembly checkpoint verifies all chromosomes are correctly attached.
- **Anaphase** — sister chromatids separate and move to opposite poles (anaphase A: chromosome movement; anaphase B: spindle elongation).
- **Telophase** — chromosomes decondense; nuclear envelopes re-form.
- **Cytokinesis** — cytoplasm divides; in animal cells, a **contractile ring** of actin and myosin II pinches the cell in two.

## Molecular control: cyclins and CDKs

The cell cycle is driven by **cyclin-dependent kinases (CDKs)** — enzymes whose activity requires binding to cyclin proteins that oscillate in concentration through the cycle:

- **G1/S transition** — Cyclin D–CDK4/6 phosphorylates Rb (retinoblastoma protein), releasing E2F transcription factors that activate S-phase genes. This is the major restriction point ("Start" in yeast, restriction point in mammals).
- **S phase** — Cyclin E–CDK2 initiates DNA replication; Cyclin A–CDK2 maintains it.
- **G2/M transition** — Cyclin B–CDK1 (MPF, maturation-promoting factor) triggers mitosis.

CDK activity is opposed by **CDK inhibitors** (p21, p27, p16) and regulated by checkpoints, phosphatases, and ubiquitin-mediated degradation (the anaphase-promoting complex/cyclosome, APC/C, targets cyclins and securin for destruction).

## Checkpoints: quality control

Checkpoints pause the cycle in response to problems:

- **DNA damage checkpoint** — ATM/ATR kinases detect DNA damage and activate p53, which induces cell-cycle arrest (via p21) or apoptosis. p53 is the "guardian of the genome" — mutated in >50% of human cancers.
- **Spindle assembly checkpoint** — ensures all chromosomes are properly attached before anaphase; defects cause aneuploidy.
- **DNA replication checkpoint** — ensures replication is complete before mitosis.
- **Spindle position checkpoint** — ensures proper orientation for asymmetric division (important in stem cells and epithelia).

## Mitosis vs meiosis

Animals use two distinct division modes:

### Mitosis

Produces two genetically identical diploid daughter cells — used for growth, tissue maintenance, and asexual reproduction. Chromosomes replicate once; sister chromatids separate once.

### Meiosis

Produces four genetically diverse haploid cells (gametes or spores) — used for sexual reproduction. Two rounds of division (meiosis I and II) with only one round of DNA replication; homologous chromosomes pair and recombine (crossing over) in meiosis I, generating genetic diversity. Meiosis I is reductional (homologs separate); meiosis II is equational (sister chromatids separate). Errors in meiosis cause aneuploidy — the basis of conditions like Down syndrome (trisomy 21).

## Cell-cycle variations across animal cell types

- **Embryonic cells** — extremely rapid cycles (minutes in Drosophila, ~12-24 hours in mammals); G1 and G2 are abbreviated or absent; driven by maternal factors deposited in the egg.
- **Adult stem cells** — mostly quiescent (G0), activated by tissue demand; asymmetric division produces one stem cell + one progenitor.
- **Differentiated cells** — most exit the cycle permanently (neurons, cardiomyocytes, skeletal muscle fibers); some retain limited proliferative capacity (hepatocytes, fibroblasts).
- **Germ cells** — undergo meiosis to produce gametes; spermatogenesis is continuous, oogenesis is cyclic.
- **Syncytial divisions** — early insect embryos (Drosophila) undergo rapid nuclear divisions without cytokinesis, forming a syncytial blastoderm before cellularization.

## Regeneration and cell-cycle re-entry

Some animals can re-enter the cell cycle for regeneration:

- **Liver** — hepatocytes re-enter the cycle after injury (partial hepatectomy triggers proliferation).
- **Planarians** — neoblasts (pluripotent stem cells) drive whole-body regeneration.
- **Axolotl** — limb regeneration involves dedifferentiation and blastema formation.
- **Mammals** — limited regeneration (skin wounds, liver, bone); most tissues cannot regenerate complex structures.

## Cancer: cell-cycle dysregulation

Cancer is fundamentally a disease of cell-cycle control: mutations in oncogenes (e.g., Ras, Myc) promote proliferation; mutations in tumor suppressors (Rb, p53, APC) remove brakes; genomic instability accumulates. The hallmarks of cancer (sustained proliferative signaling, evasion of growth suppressors, resistance to cell death, etc.) all reflect cell-cycle and checkpoint failures — see `cell_signaling_and_second_messengers.md` for signaling context.

## Uncertainties and active research

- The complete network of cell-cycle regulators is still being mapped — hundreds of genes influence the cycle.
- How cell-cycle decisions are integrated with differentiation and cell fate is incompletely understood.
- The role of cell-cycle heterogeneity in tissues (e.g., quiescent vs active stem cells) is an active area.
- How to safely target cancer cell cycles without harming normal tissues remains a major therapeutic challenge.
- The evolutionary conservation and diversification of cell-cycle control across animal lineages is being studied comparatively.

## References

- Alberts, B. et al. (2022). *Molecular Biology of the Cell*, 7th ed. W. W. Norton.
- Morgan, D. O. (2007). *The Cell Cycle: Principles of Control*. New Science Press.
- Malumbres, M. & Barbacid, M. (2009). Cell cycle, CDKs and cancer: a changing paradigm. *Nature Reviews Cancer* 9: 153–166.
- Nurse, P. (2000). A new order for the age of order: understanding the control of the eukaryotic cell cycle. *Annual Review of Cell and Developmental Biology* 16: 233–246.
- Diffley, J. F. X. (2011). Regulation of eukaryotic replication origin licensing. *Philosophical Transactions of the Royal Society B* 366: 3638–3649.
