---
title: "TECH-000031 — CRISPR Gene-Editing Platforms"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000031_crispr_gene_editing_platforms.md
document_type: reference
last_reviewed: 2026-11-30
cas9_class_2_type_ii: "the most widely used system — a single-protein effector guided by a ~20-nucleotide spacer RNA complementary to the target DNA sequence. Cas9 recognizes a protospacer-adjacent motif (PAM — NGG for Streptococcus pyogenes Cas9) and creates a double-strand break (DSB) ~3 bp upstream. Cellular repair determines the outcome: non-homologous end joining (NHEJ — error-prone, creates insertions/deletions for gene knockout) or homology-directed repair (HDR — precise editing when a donor template is supplie"
cas_variants_and_alternatives: "high-fidelity Cas9 variants (SpCas9-HF1, eSpCas9) reduce off-target cleavage; smaller Cas orthologs (SaCas9, Cas12f/Cas14) enable delivery via AAV; Cas12a (Cpf1 — different PAM, staggered cuts, trans-cleavage activity for diagnostics); Cas13 (targets RNA — no DNA cutting, useful for transient knockdown and RNA editing); base editors (cytosine/adenine base editors — convert single bases without DSBs); prime editors (reverse transcriptase-fused Cas9 nickase — writes arbitrary small edits without D"
delivery: "editing machinery must reach target cells — viral vectors (AAV — efficient but immunogenic, limited cargo; lentivirus — integrates, used ex vivo), lipid nanoparticles (LNPs — non-viral, transient, FDA-approved for mRNA vaccines and first CRISPR therapy), electroporation (ex vivo cells), and ribonucleoprotein (RNP) complexes (direct Cas9-gRNA delivery, minimizes off-target duration)."
---
# TECH-000031 — CRISPR Gene-Editing Platforms

- **Archive:** technology
- **Category:** molecular biology — gene editing
- **Status:** complete
- **Approx. words:** 850
- **Cross-references:** TECH-000006 (CRISPR overview), TECH-000029 (sequencing), DISEASE genetic records

## Overview

TECH-000006 surveys CRISPR biology and its medical applications; this record examines the platform technology: the molecular machinery of CRISPR-Cas systems, the engineering toolkit (guide RNA design, delivery vehicles, editing modes), the spectrum of clinical applications from approved therapies to research programs, and the technical challenges of precision, efficiency, and safety. CRISPR has evolved from a bacterial immune system into the dominant programmable gene-editing platform, with approved therapies for sickle cell disease and β-thalassemia marking its clinical arrival.

## Molecular machinery

**Cas9 (Class 2, type II):** the most widely used system — a single-protein effector guided by a ~20-nucleotide spacer RNA complementary to the target DNA sequence. Cas9 recognizes a protospacer-adjacent motif (PAM — NGG for Streptococcus pyogenes Cas9) and creates a double-strand break (DSB) ~3 bp upstream. Cellular repair determines the outcome: non-homologous end joining (NHEJ — error-prone, creates insertions/deletions for gene knockout) or homology-directed repair (HDR — precise editing when a donor template is supplied, but inefficient in non-dividing cells).

**Cas variants and alternatives:** high-fidelity Cas9 variants (SpCas9-HF1, eSpCas9) reduce off-target cleavage; smaller Cas orthologs (SaCas9, Cas12f/Cas14) enable delivery via AAV; Cas12a (Cpf1 — different PAM, staggered cuts, trans-cleavage activity for diagnostics); Cas13 (targets RNA — no DNA cutting, useful for transient knockdown and RNA editing); base editors (cytosine/adenine base editors — convert single bases without DSBs); prime editors (reverse transcriptase-fused Cas9 nickase — writes arbitrary small edits without DSBs or donor DNA). Each trades precision, efficiency, and editing scope differently.

**Delivery:** editing machinery must reach target cells — viral vectors (AAV — efficient but immunogenic, limited cargo; lentivirus — integrates, used ex vivo), lipid nanoparticles (LNPs — non-viral, transient, FDA-approved for mRNA vaccines and first CRISPR therapy), electroporation (ex vivo cells), and ribonucleoprotein (RNP) complexes (direct Cas9-gRNA delivery, minimizes off-target duration).

## Clinical applications

**Approved therapies:**
- **Casgevy (exagamglogene autotemcel, Vertex/CRISPR Therapeutics):** first CRISPR therapy approved (UK 2023, US 2023) — autologous CD34+ hematopoietic stem cells edited ex vivo to disrupt BCL11A enhancer (reactivating fetal hemoglobin) for sickle cell disease and transfusion-dependent β-thalassemia. Patient cells are collected, edited, and reinfused after myeloablative conditioning.
- **Lyfgenia (lovotibeglogene autotemcel, bluebird bio):** lentiviral gene therapy for sickle cell disease — adds functional β-globin gene (not CRISPR but same ex vivo platform).

**Clinical trials:**
- **In vivo editing:** NTLA-2001 (Intellia/Regeneron) — LNP-delivered CRISPR editing of TTR gene for hereditary transthyretin amyloidosis — first in vivo CRISPR therapy in humans (Phase 1, interim data showed dose-dependent TTR reduction). VERVE-101 for heterozygous familial hypercholesterolemia (PCSK9 editing); EDIT-101 for Leber congenital amaurosis (in vivo retinal editing).
- **Ex vivo editing:** engineered T cells for cancer (CRISPR-edited CAR-T — PD-1 knockout, allogeneic/off-the-shelf CAR-T), edited hematopoietic stem cells for HIV (CCR5 knockout — Berlin patient precedent via transplant), sickle cell/thalassemia (multiple programs).

**Research applications:** functional genomics screens (CRISPR knockout/activation libraries — GeCKO, Brunello), disease modeling in organoids and iPSCs, and synthetic biology.

## Technical challenges

**Off-target effects:** Cas9 can cleave at sites with partial guide complementarity — mitigated by high-fidelity variants, RNP delivery, and whole-genome off-target detection (GUIDE-seq, CIRCLE-seq, DISCOVER-seq).

**On-target efficiency and mosaicism:** editing efficiency varies by cell type and delivery method; incomplete editing creates mosaic tissues. HDR (precise editing) is inefficient — most clinical editing uses NHEJ for gene disruption rather than correction.

**Delivery limitations:** reaching specific tissues in vivo remains the bottleneck — AAV has immunogenicity and packaging limits (~4.7 kb); LNPs target liver preferentially; targeted delivery to brain, muscle, and other tissues is an active challenge.

**Immunogenicity:** pre-existing immunity to Cas9 (from bacterial origin) and AAV capsids can neutralize therapy; immunosuppression or engineered orthologs address this.

**Manufacturing:** ex vivo therapies require patient-specific cell processing — vein-to-vein time of weeks, cost ~$2–3 million per treatment, and complex logistics.

## Ethical and regulatory landscape

Heritable germline editing remains prohibited or heavily restricted — the 2018 He Jiankui affair (CCR5-edited embryos) catalyzed global condemnation. Somatic editing (non-heritable) is the clinical path. Regulatory frameworks (FDA, EMA) treat CRISPR therapies as gene therapies requiring long-term follow-up (15 years for integrating vectors). The NIH Somatic Cell Genome Editing program coordinates responsible research.

## Future directions

In vivo delivery improvements (tissue-specific LNPs, AAV capsid engineering), multiplexed editing (multiple genes simultaneously), epigenome editing (CRISPR-dCas9 activators/repressors — reversible, no DNA cutting), diagnostic applications (SHERLOCK/DETECTR — CRISPR-based pathogen detection), and allogeneic CAR-T platforms are active development areas.

## Sources

Doudna JA, Charpentier E, *Science* 2012 (CRISPR-Cas9 mechanism); Jinek et al., *Science* 2012; FDA approval documents for Casgevy; NTLA-2001 Phase 1 trial data (Gillmore et al., NEJM 2021); Anzalone et al., *Nature* 2019 (prime editing); Komor et al., *Nature* 2016 (base editing); NIH NHGRI genome editing resources.
