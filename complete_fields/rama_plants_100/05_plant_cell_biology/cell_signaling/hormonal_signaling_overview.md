---
title: Hormonal Signaling in Plants — Overview
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cell_signaling
topic: hormonal_signaling_overview
document_type: foundations
biological_scale: cellular
geographic_scope: global — all land plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cell_signaling/hormonal_signaling_overview.md
---

**Plant hormones** — small molecules produced in one part of the plant and acting at a distance to regulate growth, development, and responses to the environment — are the primary long-distance signaling system in plants. Unlike animals, plants lack a nervous system; instead, they use a diverse array of hormones, peptides, and other signals to coordinate responses across tissues and over long distances. This document provides an overview of the major hormone classes and their signaling mechanisms; specific hormone pathways are covered in `07_plant_physiology/` and `09_plant_development_and_reproduction/`.

## Major hormone classes

### Auxins

**Auxin** (primarily indole-3-acetic acid, IAA) is the master growth hormone, regulating cell elongation, apical dominance, root initiation, and tropisms. Auxin is synthesized primarily in young tissues (shoot apex, young leaves) and transported downward through the stem via **polar auxin transport** — a directional transport system mediated by PIN efflux carriers. See `cell_signaling/long_distance_signaling.md`.

### Gibberellins (GAs)

**Gibberellins** are diterpenoid hormones that promote stem elongation, seed germination, and flowering. They are synthesized from geranylgeranyl diphosphate via the plastid MEP pathway and cytosolic mevalonate pathway. GA signaling involves the **GID1** receptor, which triggers degradation of DELLA repressors via the SCFSLY1/GID2 ubiquitin ligase complex.

### Cytokinins

**Cytokinins** (e.g., isopentenyladenine, trans-zeatin) promote cell division, shoot initiation, and delay senescence. They are synthesized in roots and transported upward; signaling involves **histidine kinase receptors** (AHK2, AHK3, AHK4/CRE1) that activate a phosphorelay to type-B response regulators.

### Abscisic acid (ABA)

**ABA** is the stress hormone — it promotes stomatal closure, seed dormancy, and stress tolerance in response to drought, salinity, and cold. ABA signaling involves **PYR/PYL/RCAR receptors** that inhibit PP2C phosphatases, activating **SnRK2 kinases** that phosphorylate transcription factors (AREB/ABF).

### Ethylene

**Ethylene** (C₂H₄) is a gaseous hormone that promotes fruit ripening, senescence, and abscission. It is synthesized from methionine via **ACC synthase** and **ACC oxidase**; signaling involves **ethylene receptors** (ETR1, ERS1) that activate **CTR1** kinase, which regulates **EIN2/EIN3/EIL1** transcription factors.

### Brassinosteroids (BRs)

**Brassinosteroids** are steroid hormones that promote cell elongation, photomorphogenesis, and stress tolerance. They are synthesized from campesterol via **DWF4/CYP90B1** and other enzymes; signaling involves **BRI1** receptor kinase and **BZR1/BES1** transcription factors.

### Jasmonates (JAs) and salicylic acid (SA)

- **Jasmonic acid** — mediates defense against herbivores and necrotrophic pathogens; also regulates flowering and root growth. Synthesized from α-linolenic acid via the octadecanoid pathway; signaling involves **COI1-JAZ** complexes and **MYC2** transcription factors.
- **Salicylic acid** — mediates defense against biotrophic pathogens and systemic acquired resistance (SAR); synthesized from chorismate via **ICS1**; signaling involves **NPR1/NPR3/NPR4** and **TGA** transcription factors.

### Strigolactones

**Strigolactones** are apocarotenoid hormones that regulate shoot branching (inhibit bud outgrowth), mycorrhizal symbiosis, and seed germination. Synthesized from carotenoids via **CCD7/CCD8** and **MAX1**; signaling involves **D14** receptor and **MAX2** F-box protein.

### Peptide hormones

Plants also use peptide hormones — small proteins that act as signals:

- **CLE peptides** — regulate meristem maintenance and vascular development.
- **EPF/EPFL peptides** — regulate stomatal development.
- **PSK peptides** — promote cell proliferation.
- **Systemin** — a wound-response peptide that activates defense.

## Hormone signaling mechanisms

Plant hormone signaling involves:

- **Receptors** — membrane-bound receptors (for ethylene, BRs, GAs, cytokinins) or intracellular receptors (for auxin, ABA, JAs, SA, strigolactones).
- **Second messengers** — Ca²⁺, cGMP, ROS, and other signals transmit the hormonal signal.
- **Protein phosphorylation** — receptor kinases and MAP kinases phosphorylate target proteins.
- **Transcription factors** — hormone-responsive transcription factors (e.g., ARFs for auxin, ABFs for ABA, MYCs for JAs) regulate gene expression.
- **Proteasomal degradation** — auxin (Aux/IAA degradation), GA (DELLA degradation), and JA (JAZ degradation) signaling all involve targeted protein degradation.

## Hormone crosstalk

Hormones do not act in isolation — they interact through **crosstalk**: auxin and cytokinin antagonize each other in root/shoot development; ABA and GA antagonize in seed germination; ethylene and auxin interact in fruit ripening; SA and JA antagonize in defense responses. This crosstalk allows plants to integrate multiple signals into coordinated responses.

## Long-distance hormone transport

Hormones are transported over long distances:

- **Auxin** — polar transport via PIN efflux carriers; see `cell_signaling/long_distance_signaling.md`.
- **Cytokinin** — root-to-shoot transport via xylem.
- **ABA** — root-to-shoot transport via xylem; synthesized in roots and shoots.
- **Strigolactones** — root-to-shoot transport; also exuded into the rhizosphere to signal mycorrhizal fungi.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Santner, A., & Estelle, M. (2009). Molecular signaling mechanisms regulating plant responses to auxin. *Current Opinion in Cell Biology*, 21(2), 220–225.
- Ku, Y.-S., et al. (2020). Advances in understanding the regulation of plant hormones. *Plant Physiology*, 182(4), 1582–1597.
- Wang, J.-W., & Lin, Y.-L. (2019). Evolution of plant hormone response pathways. *Annual Review of Plant Biology*, 70, 575–601.
