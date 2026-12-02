---
title: "TECH-000034 — Organ-on-Chip and Microphysiological Systems"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000034_organ_on_chip.md
document_type: reference
last_reviewed: 2026-11-30
microfluidic_architecture: "devices are typically PDMS (polydimethylsiloxane) or thermoplastic chips with micron-scale channels (100–500 µm) etched or molded. Cells are seeded into compartments separated by porous membranes (porous PET or PDMS) coated with ECM proteins — mimicking the epithelial/endothelial interfaces of real organs."
perfusion_and_mechanical_cues: "microfluidic pumps or gravity-driven flow perfuse media through channels, delivering nutrients and removing waste — creating physiological flow conditions (shear stress, concentration gradients) absent in static culture. Some devices incorporate mechanical actuation — vacuum chambers stretching membranes to mimic breathing (lung-on-chip), electrical pacing for cardiomyocyte contraction (heart-on-chip), or peristaltic-like stretching for gut motility."
multi_organ_systems: "chips are connected in series or parallel via microfluidic tubing, with shared or compartmentalized media — creating \"body-on-chip\" systems where drug metabolites from liver flow to kidney, or gut absorption feeds liver metabolism. The NIH/NCATS Tissue Chip for Drug Screening program and the EU ORCHID project coordinate multi-organ platforms."
---
# TECH-000034 — Organ-on-Chip and Microphysiological Systems

- **Archive:** technology
- **Category:** biomedical engineering — microphysiological systems
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000033 (3D printing), DISEASE drug development records, TECH-000030 (single-cell omics)

## Overview

Organ-on-chip (OoC) platforms are microfluidic devices containing living human cells arranged to mimic organ structure and function — lung-on-chip, liver-on-chip, heart-on-chip, kidney-on-chip, gut-on-chip, and multi-organ systems. They bridge the gap between 2-D cell culture (too simplistic) and animal models (species differences, ethical concerns, poor translation) — enabling drug testing, disease modeling, and personalized medicine with human-relevant biology at microscale.


## Technology platform

**Microfluidic architecture:** devices are typically PDMS (polydimethylsiloxane) or thermoplastic chips with micron-scale channels (100–500 µm) etched or molded. Cells are seeded into compartments separated by porous membranes (porous PET or PDMS) coated with ECM proteins — mimicking the epithelial/endothelial interfaces of real organs.

**Perfusion and mechanical cues:** microfluidic pumps or gravity-driven flow perfuse media through channels, delivering nutrients and removing waste — creating physiological flow conditions (shear stress, concentration gradients) absent in static culture. Some devices incorporate mechanical actuation — vacuum chambers stretching membranes to mimic breathing (lung-on-chip), electrical pacing for cardiomyocyte contraction (heart-on-chip), or peristaltic-like stretching for gut motility.

**Multi-organ systems:** chips are connected in series or parallel via microfluidic tubing, with shared or compartmentalized media — creating "body-on-chip" systems where drug metabolites from liver flow to kidney, or gut absorption feeds liver metabolism. The NIH/NCATS Tissue Chip for Drug Screening program and the EU ORCHID project coordinate multi-organ platforms.

## Organ-specific platforms

**Lung-on-chip:** alveolar-capillary interface — epithelial cells on one side of porous membrane, endothelial cells on the other, with air-liquid interface above and medium flow below; mechanical stretching mimics breathing. Models pulmonary edema, fibrosis, infection (influenza, SARS-CoV-2), and drug-induced lung toxicity.

**Liver-on-chip:** hepatocytes co-cultured with Kupffer cells and stellate cells in perfused channels — maintains albumin production, CYP450 enzyme activity, and bile acid transport for weeks. Predicts drug-induced liver injury (DILI — the leading cause of drug withdrawal).

**Heart-on-chip:** cardiomyocytes on flexible posts or in microtissues, electrically paced — measures contractile force, electrophysiology, and drug response (arrhythmia, cardiotoxicity — hERG channel effects).

**Kidney-on-chip:** proximal tubule cells under flow — models reabsorption, secretion, nephrotoxicity (cisplatin, gentamicin), and polycystic kidney disease.

**Gut-on-chip:** intestinal epithelial cells with villus-like structures, microbiome co-culture — models absorption, inflammation (IBD), infection (C. difficile), and first-pass metabolism.

**Blood-brain barrier-on-chip:** brain microvascular endothelial cells with tight junctions — models drug penetration, neurotoxicity, and CNS diseases.

## Applications

**Drug development:** pharma uses OoC for early toxicity screening (cardiotoxicity, hepatotoxicity, nephrotoxicity), pharmacokinetic prediction (absorption, metabolism, distribution), and efficacy testing — reducing animal use and improving translation. The FDA's Modernization Act 2.0 (2022) removed the mandate for animal testing, accelerating OoC adoption.

**Disease modeling:** patient-derived cells (iPSCs, organoids) on chips model genetic diseases, cancer, and infection in patient-specific context — enabling personalized drug testing.

**Regenerative medicine:** OoC platforms test biomaterials and tissue-engineered constructs before implantation.

**Environmental toxicology:** testing chemical, particulate, and nanoparticle toxicity with human-relevant biology.

## Limitations

**Biological complexity:** chips simplify organ systems — lack immune system integration, endocrine signaling, and long-term development; cell sources (primary cells senesce, iPSC-derived cells immature) limit fidelity.

**Standardization:** device designs vary widely — results are difficult to compare across platforms; no universal manufacturing or quality standards exist.

**Scalability:** microfluidic devices are expensive to fabricate and operate; throughput is limited compared to high-throughput screening plates.

**Regulatory acceptance:** OoC data are not yet accepted as substitutes for animal studies in regulatory submissions — qualification pathways are developing but incomplete.

## Future directions

**Multi-organ integration:** body-on-chip systems linking 10+ organs for systemic drug testing; closed-loop perfusion with shared media.

**AI integration:** machine learning for image analysis, drug response prediction, and device optimization.

**Standardization:** ISO/ASTM standards for OoC design, manufacturing, and validation are emerging; the FDA's ISTAND program pilots novel methods including OoC.

**Clinical adoption:** patient-specific OoC for personalized medicine — testing drugs on patient-derived tissue before treatment; companion diagnostics applications.

## Materials and fabrication

OoC devices are fabricated from PDMS (soft lithography — replica molding from SU-8 masters), thermoplastics (injection molding, hot embossing, laser cutting — cyclic olefin copolymer, PMMA), or hydrogels. Porous membranes (track-etched PET, polycarbonate, or PDMS with defined pore sizes) separate epithelial and endothelial compartments while permitting molecular exchange. Surface coatings (ECM proteins — collagen, fibronectin, Matrigel) promote cell adhesion and polarization. Microfluidic control uses syringe pumps, peristaltic pumps, or passive gravity-driven flow; integrated valves and mixers enable complex perfusion protocols. Sensor integration — electrodes for TEER (trans-epithelial electrical resistance — barrier integrity), optical windows for microscopy, and microelectrode arrays for electrophysiology — transforms devices from passive culture platforms into quantitative measurement systems.

## Sources

Ingber DE, "Human organs-on-chips" (Nat Biotechnol 2013); Wyss Institute organ-on-chip publications; FDA Modernization Act 2.0 (2022); NCATS Tissue Chip program; ISO/ASTM OoC standards; Huh D et al., "Reconstituting organ-level lung functions on a chip" (Science 2010).
