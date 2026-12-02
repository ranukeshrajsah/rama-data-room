---
title: "TECH-000006 — CRISPR-Cas Gene Editing"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000006_crispr_gene_editing.md
document_type: reference
last_reviewed: 2026-11-30
the_key_insight_2012: "Jennifer Doudna and Emmanuelle Charpentier showed that the bacterial Cas9 protein could be programmed with a synthetic guide RNA (sgRNA) to cut DNA at a specified location — creating a programmable molecular scissors. This transformed CRISPR from a bacterial immune system into a universal gene-editing tool. Nobel Prize in Chemistry 2020 (Doudna and Charpentier)."
---
# TECH-000006 — CRISPR-Cas Gene Editing

- **Archive:** technology
- **Category:** molecular biology, biotechnology
- **Status:** complete
- **Approx. words:** 950

## Overview

CRISPR-Cas is a revolutionary gene-editing technology derived from bacterial adaptive immune systems. Unlike earlier gene-editing tools (zinc finger nucleases, TALENs), CRISPR is cheap, precise, easy to design, and accessible to virtually any laboratory — democratizing genetic engineering and enabling applications in medicine, agriculture, and basic research.

## Mechanism

CRISPR (Clustered Regularly Interspaced Short Palindromic Repeats) was discovered in bacteria as an adaptive immune system against viruses. Bacteria capture snippets of viral DNA and store them as "spacers" between repeats; CRISPR-associated (Cas) proteins use these spacers to recognize and cleave matching viral DNA.

**The key insight (2012):** Jennifer Doudna and Emmanuelle Charpentier showed that the bacterial Cas9 protein could be programmed with a synthetic guide RNA (sgRNA) to cut DNA at a specified location — creating a programmable molecular scissors. This transformed CRISPR from a bacterial immune system into a universal gene-editing tool. Nobel Prize in Chemistry 2020 (Doudna and Charpentier).

## Editing modes

- **Knockout:** Cas9 creates double-strand breaks; cell repairs via error-prone non-homologous end joining (NHEJ) — often introduces insertions/deletions disrupting the gene.
- **Knock-in:** provide a DNA template with homology arms; cell repairs via homology-directed repair (HDR) — inserts precise sequence changes.
- **Base editing:** engineered Cas9 fused to deaminase enzymes — converts one base to another without double-strand breaks (C→T, A→G).
- **Prime editing:** Cas9 fused to reverse transcriptase — "search and replace" editing without double-strand breaks; can install any small edit.
- **CRISPR interference (CRISPRi) and activation (CRISPRa):** catalytically dead Cas9 (dCas9) fused to repressors/activators — regulates gene expression without cutting DNA.

## Clinical applications

**Approved therapies:**
- **Casgevy (exagamglogene autotemcel, CTX001):** CRISPR-edited autologous hematopoietic stem cells for sickle cell disease and β-thalassemia — first approved CRISPR therapy (UK MHRA November 2023; FDA December 2023). Edits BCL11A enhancer to reactivate fetal hemoglobin.
- **Lyfgenia (lovotibeglogene autotemcel):** lentiviral gene therapy for sickle cell — alternative approach.

**Clinical trials (ongoing):**
- **In vivo editing:** direct delivery of CRISPR to body tissues — NTLA-2001 for transthyretin amyloidosis (liver), EDIT-101 for Leber congenital amaurosis (eye), VERVE-101 for heterozygous familial hypercholesterolemia.
- **Ex vivo editing:** edit cells outside body, reinfuse — CAR-T cell engineering, HIV resistance (CCR5 knockout), cancer immunotherapy.
- **Cancer:** T-cell receptor engineering, tumor suppressor restoration.

**Agriculture:** disease-resistant crops (non-browning mushrooms, blight-resistant potatoes), livestock improvements.

## Delivery challenges

The major barrier is delivery — getting CRISPR components (Cas9 protein + guide RNA) to target cells:

- **Viral vectors:** AAV (adeno-associated virus) — efficient but limited cargo capacity (~4.7 kb) and immunogenicity concerns.
- **Lipid nanoparticles (LNPs):** non-viral delivery — used in mRNA vaccines; being adapted for CRISPR.
- **Electroporation:** for ex vivo cell editing.
- **RNP delivery:** ribonucleoprotein complexes — transient editing, reduced off-target effects.

## Safety and ethics

- **Off-target effects:** CRISPR can cut unintended sites — mitigated by high-fidelity Cas9 variants and guide RNA design.
- **Mosaicism:** in embryos, editing may affect only some cells.
- **Germline editing:** editing embryos/eggs/sperm — ethically controversial; 2018 He Jiankui scandal (CRISPR-edited babies for HIV resistance) led to international condemnation and calls for moratorium.
- **Somatic vs. germline:** somatic editing (body cells) is accepted for therapy; germline editing remains largely prohibited.

## Cross-references

- TECH-000005 (genomics), TECH-000011 (vaccines), HIST-000010 (Nobel)
- Domain 96–100 (emerging medicine)

## Sources

Jinek M et al., "A programmable dual-RNA-guided DNA endonuclease," *Science* 2012; Doudna JA, Charpentier E, Nobel Prize 2020; Frangoul H et al., "CRISPR-Cas9 gene editing for sickle cell disease," *NEJM* 2021; WHO governance framework on human genome editing (2021).

## Key dates and figures

- **2012:** Jinek et al. demonstrate programmable Cas9 gene editing — Science paper.
- **2013:** CRISPR used in human cells for first time (multiple labs).
- **2014:** First CRISPR patents filed; Zhang lab publishes mammalian cell editing.
- **2015:** Base editing developed (Komor et al.) — precise single-base changes.
- **2018:** He Jiankui announces CRISPR-edited babies — international condemnation.
- **2019:** Prime editing developed (Anzalone et al.) — search-and-replace editing.
- **2020:** Doudna & Charpentier receive Nobel Prize in Chemistry.
- **2023:** Casgevy (exagamglogene) approved for sickle cell disease — first CRISPR therapy.
- **2024:** Multiple in vivo CRISPR therapies in clinical trials.

CRISPR has transformed gene editing from specialized technique to routine laboratory tool. Cas9 creates double-strand breaks; base editing avoids breaks for single-base changes; prime editing enables any small edit. Delivery remains the major barrier — viral vectors, lipid nanoparticles, and electroporation are current approaches.
