---
title: "TECH-000032 — CAR-T Cell Manufacturing"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000032_cart_cell_manufacturing.md
document_type: reference
last_reviewed: 2026-11-30
chimeric_antigen_receptor_car: "a synthetic receptor combining an antigen-binding domain (scFv — single-chain variable fragment from an antibody, targeting CD19, BCMA, or other tumor antigens), a hinge/transmembrane domain, a costimulatory domain (CD28 or 4-1BB — providing T cell activation signal 2), and an intracellular signaling domain (CD3ζ — signal 1). CAR-T cells recognize tumor surface antigens independent of MHC presentation — overcoming a key immune evasion mechanism."
generations: "first-generation CARs (CD3ζ only) lacked persistence; second-generation (costimulatory domain added) dominate clinical products; third/fourth-generation CARs add cytokine secretion or additional costimulatory signals — investigational."
---
# TECH-000032 — CAR-T Cell Manufacturing

- **Archive:** technology
- **Category:** cellular therapy — biomanufacturing
- **Status:** complete
- **Approx. words:** 850
- **Cross-references:** TECH-000006 (CRISPR), TECH-000031 (gene editing), DISEASE hematologic/oncology records, TECH-000028 (lab automation)

## Overview

CAR-T cell therapy engineers a patient's own T cells to recognize and kill cancer — a living drug manufactured individually for each patient. Six CAR-T products are FDA-approved for hematologic malignancies (lymphomas, leukemias, myeloma), achieving durable remissions in patients refractory to all conventional therapy. The manufacturing process is the bottleneck: a complex, multi-week, patient-specific biomanufacturing pipeline that costs $373,000–$475,000 per treatment and requires specialized infrastructure — making it the most expensive and logistically challenging drug class in medicine.

## CAR-T mechanism

**Chimeric antigen receptor (CAR):** a synthetic receptor combining an antigen-binding domain (scFv — single-chain variable fragment from an antibody, targeting CD19, BCMA, or other tumor antigens), a hinge/transmembrane domain, a costimulatory domain (CD28 or 4-1BB — providing T cell activation signal 2), and an intracellular signaling domain (CD3ζ — signal 1). CAR-T cells recognize tumor surface antigens independent of MHC presentation — overcoming a key immune evasion mechanism.

**Generations:** first-generation CARs (CD3ζ only) lacked persistence; second-generation (costimulatory domain added) dominate clinical products; third/fourth-generation CARs add cytokine secretion or additional costimulatory signals — investigational.

## Manufacturing process

The vein-to-vein process spans 2–4 weeks:

**Leukapheresis:** patient's T cells are collected via apheresis machine — blood is drawn, T cells separated by centrifugation, and remaining blood components returned. Typically 10¹⁰ cells collected; only a fraction (CD4+/CD8+ T cells) are needed.

**Selection and activation:** T cells are enriched (CD4/CD8 selection or CD3 selection), activated with anti-CD3/CD28 beads or cytokines (IL-2, IL-7, IL-15) to induce proliferation.

**Transduction:** the CAR gene is delivered via lentiviral or retroviral vector — integrating into the T cell genome for stable expression. Transduction efficiency (percentage of T cells expressing CAR) is a critical quality attribute.

**Expansion:** cells proliferate in bioreactors over 7–14 days to reach therapeutic doses (typically 0.6–6 × 10⁸ CAR-T cells). IL-2 or alternative cytokines drive expansion; automated systems (Miltenyi CliniMACS Prodigy, Lonza Cocoon) integrate selection, activation, transduction, and expansion in closed systems.

**Formulation and cryopreservation:** final product is formulated in cryoprotectant (DMSO), cryopreserved, and shipped back to the treatment center.

**Quality control:** viability, CAR expression (flow cytometry), sterility, endotoxin, replication-competent virus testing — release testing takes 7–14 days.

**Infusion:** lymphodepleting chemotherapy (fludarabine/cyclophosphamide) precedes infusion to create space for CAR-T expansion; patients are monitored 2–4 weeks for cytokine release syndrome (CRS) and neurotoxicity (ICANS).

## Approved products

| Product | Target | Indication | Manufacturer |
|---------|--------|------------|--------------|
| Kymriah (tisagenlecleucel) | CD19 | pediatric/young adult ALL, DLBCL | Novartis |
| Yescarta (axicabtagene ciloleucel) | CD19 | LBCL, follicular lymphoma, mantle cell | Gilead/Kite |
| Tecartus (brexucabtagene autoleucel) | CD19 | mantle cell lymphoma | Gilead/Kite |
| Breyanzi (lisocabtagene maraleucel) | CD19 | LBCL, follicular lymphoma | BMS/Juno |
| Abecma (idecabtagene vicleucel) | BCMA | relapsed/refractory multiple myeloma | BMS/2Seventy Bio |
| Carvykti (ciltacabtagene autoleucel) | BCMA | relapsed/refractory multiple myeloma | J&J/Legend |

## Toxicities and challenges

**Cytokine release syndrome (CRS):** CAR-T activation triggers systemic inflammation — fever, hypotension, organ dysfunction. Managed with tocilizumab (IL-6R antagonist) and corticosteroids; grading determines intervention.

**Neurotoxicity (ICANS):** immune effector cell-associated neurotoxicity syndrome — confusion, aphasia, seizures, cerebral edema. Managed with corticosteroids; severe cases require ICU.

**Manufacturing challenges:** vein-to-vein time delays treatment for aggressive disease; manufacturing failures (~10% — insufficient T cells, transduction failure); cost limits access; centralized manufacturing creates geographic barriers.

**Relapse:** antigen escape (loss of CD19/BCMA expression), CAR-T exhaustion, and immunosuppressive tumor microenvironment limit durability — median remission ~12–24 months for lymphoma, longer for myeloma.

## Future directions

**Next-generation CAR-T:** armored CARs (secreting cytokines to overcome suppressive microenvironment), logic-gated CARs (AND-gate targeting to spare normal tissue), universal/off-the-shelf CAR-T (allogeneic — gene-edited donor T cells, eliminating patient-specific manufacturing), in vivo CAR-T (direct LNP delivery to generate CAR-T cells in the body — early research), and armored CAR-NK cells (off-the-shelf, no CRS).

**Solid tumors:** CAR-T for solid cancers faces barriers — antigen heterogeneity, immunosuppressive microenvironment, trafficking difficulties. Targets include HER2, GD2 (neuroblastoma — first solid tumor CAR-T approval in 2024 for high-risk neuroblastoma), Claudin-18.2 (gastric), and mesothelin.

**Manufacturing automation:** closed-system automated platforms reduce cleanroom requirements, cost, and vein-to-vein time — enabling decentralized manufacturing.

## Access, cost, and health equity

CAR-T therapy's $373,000–$475,000 price tag (plus hospitalization costs for CRS/ICANS management, potentially exceeding $1 million per episode) creates profound access disparities. US Medicare covers CAR-T for approved indications but patients face coinsurance and the risk of denial for off-label or earlier-line use. Manufacturing slot availability — each facility produces limited batches per month — creates waitlists. Pediatric patients with ALL have the clearest benefit (potential cure vs. palliative chemotherapy); earlier-line use in lymphoma and myeloma is expanding but raises questions about optimal sequencing relative to other therapies (bispecific antibodies, antibody-drug conjugates). Global access is severely limited — manufacturing infrastructure exists primarily in the US, Europe, China, and Japan.

## Sources

FDA approval documents for CAR-T products; Maude et al., NEJM 2018 (tisagenlecleucel); Locke et al., NEJM 2019 (axicabtagene); NCI CAR-T protocol documentation; June CH, Sadelain M, "Chimeric antigen receptor therapy" (NEJM 2018); Bonifant CL et al., "Clinical and manufacturing development of CAR T cell therapies" (Front Immunol 2021).
