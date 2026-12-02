---
title: "DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_025/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 25 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_05_pathology.md` (Department V; domains 21–25)"
---
# DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY

## Treatise on the Molecular Diagnosis of Disease and the Translation of Molecular Knowledge to Clinical Care

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 25 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_05_pathology.md` (Department V; domains 21–25)

---







## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation |
|----|-------|-----------|
| 0 | Domain charter, scope and method | 2,000 |
| 1 | Molecular pathology: principles and preanalytical foundations | 4,500 |
| 2 | DNA analysis in tissue | 4,000 |
| 3 | RNA analysis in tissue | 4,000 |
| 4 | Immunohistochemistry and immunofluorescence | 5,000 |
| 5 | In situ hybridization | 4,000 |
| 6 | Fluorescence in situ hybridization (FISH) | 4,500 |
| 7 | Chromogenic in situ hybridization and related in situ methods | 2,500 |
| 8 | Digital pathology and computational pathology | 5,000 |
| 9 | Next-generation sequencing in pathology | 6,000 |
| 10 | Liquid biopsy | 5,000 |
| 11 | Molecular classification of tumors | 6,000 |
| 12 | Companion diagnostics and predictive biomarker testing | 5,000 |
| 13 | Translational pathology: from bench to bedside | 5,000 |
| 14 | Biomarker discovery and validation | 5,000 |
| 15 | Pharmacogenomics in pathology | 4,000 |
| 16 | Minimal residual disease detection | 4,500 |
| 17 | Molecular staging | 3,500 |
| 18 | Precision oncology: targeted therapy selection | 5,000 |
| 19 | Hereditary cancer syndromes | 5,000 |
| 20 | Molecular pathology of non-cancer diseases | 5,000 |
| 21 | Quality assurance in molecular diagnostics | 4,000 |
| 22 | Future directions: single-cell, spatial, multi-omics, AI | 5,000 |
| 23 | Synthesis and reference archive | 4,000 |
| | **Total** | **~75,000** |

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–12

### 0.1 Domain charter

Molecular pathology is the branch of pathology that detects, characterizes, and interprets disease at the level of DNA, RNA, proteins, and their higher-order organization within cells, tissues, and body fluids. Where classical surgical pathology asks *what does this tissue look like*, and clinical pathology asks *what do these analytes measure*, molecular pathology asks *what is wrong with the information itself* — a mutated gene, a fused transcript, an amplified locus, a methylated promoter, a protein whose localization has shifted. The discipline sits at the convergence of histology, genetics, biochemistry, bioinformatics, and clinical oncology (and increasingly non-oncologic medicine), and it is the diagnostic substrate on which modern precision medicine rests.

This domain covers both the *methods* of molecular pathology — in situ hybridization, immunohistochemistry, fluorescence in situ hybridization, next-generation sequencing, digital pathology, liquid biopsy — and its *clinical applications* — tumor classification, companion diagnostics, minimal residual disease detection, hereditary cancer testing, and molecular analysis of non-neoplastic disease. A second major theme is translation: how molecular discoveries move from bench to bedside, how biomarkers are discovered and validated, and how molecular results reshape clinical decision-making.

Scope boundaries: general pathology (domain 21) establishes morphological and mechanistic foundations; this domain presupposes them and extends them molecularly. Clinical laboratory medicine details (immunoassays, clinical chemistry) belong to clinical pathology domains; here only protein analysis *in tissue context* is treated. Clinical genetics of non-cancer disease is referenced but detailed where relevant. Pharmacology of targeted agents is covered in the pharmacology departments; this domain treats the *diagnostic* side — which test predicts which drug.

### 0.2 Why this domain matters

Molecular pathology is no longer a subspecialty niche. It is embedded in routine cancer care: virtually every solid tumor diagnosis in a high-income health system now involves some form of molecular or immunophenotypic testing; treatment selection for many cancers is impossible without it; hereditary cancer identification depends on it; and it is expanding into non-oncologic domains (transplant rejection, infectious disease, neurodegeneration, metabolic and storage disease). The domain is also where pathology's future is being written — AI-assisted image analysis, spatial omics, single-cell resolution, and methylation-based classifiers are redefining what a "diagnosis" is.

### 0.3 Method and epistemic discipline

Following corpus convention, this treatise distinguishes established evidence from hypothesis, states absent evidence as absent, and flags where practice varies by region or evolves rapidly. Specific assay performance characteristics, FDA-approved indications, and guideline recommendations are stated at the level of general principles; individual product claims and regulatory statuses must be verified against current sources before clinical application, because this field changes on a timescale of months, not years.

---

## 1. MOLECULAR PATHOLOGY: PRINCIPLES AND PREANALYTICAL FOUNDATIONS

### 1.1 What distinguishes molecular pathology

Classical pathology interrogates phenotype — architecture, cytology, staining patterns. Molecular pathology interrogates genotype and its direct products. The distinction matters clinically: two morphologically identical tumors can behave entirely differently because one harbors an *EGFR* mutation and the other does not; two identical-appearing lymphomas are different diseases because of different rearrangements. Molecular findings can also *establish* diagnoses that morphology cannot — a *SS18-SSX* fusion defines synovial sarcoma even when histology is ambiguous.

### 1.2 Specimen types

Molecular pathology works on several specimen classes, each with distinct preanalytical constraints:

- **FFPE tissue** — the dominant specimen. Formalin fixation cross-links proteins and nucleic acids, fragments DNA (~200 bp average), deaminates cytosines (creating C>T artifacts that mimic mutations), and chemically modifies bases. Despite this, well-optimized assays work reliably on FFPE; fixation time (typically 6–72 hours) and cold ischemia time are the critical controllable variables.
- **Fresh/frozen tissue** — highest molecular quality; required for some RNA assays and always preferred when feasible.
- **Cytology specimens** — fine-needle aspirates, brushings, cerebrospinal fluid, urine; often cell-poor or obscured by blood/blood-borne inhibitors.
- **Body fluids** — blood, plasma, CSF, urine, ascites; the substrate of liquid biopsy (Chapter 10).
- **Circulating cells** — circulating tumor cells and rare cell populations.

### 1.3 Nucleic acid extraction and quality

Extraction from tissue must overcome cross-linked, fragmented, and inhibitor-rich input. Key quality metrics: DNA yield and purity (260/280, 260/230 ratios), fragment size distribution (assessed by capillary electrophoresis or Bioanalyzer-type platforms), and amplifiability (qPCR of a housekeeping amplicon). RNA is far more labile: RNases are ubiquitous, and FFPE RNA is heavily degraded — successful RNA work depends on short amplicons, gene-specific normalization, and realistic expectations. Pathology laboratories validate extraction against known-positive and negative controls for each specimen type.

### 1.4 Amplification, detection, and contamination control

Polymerase chain reaction (PCR) underlies most molecular pathology. Endpoint PCR gives presence/absence; quantitative PCR (qPCR) gives copy number or allele fraction; digital PCR partitions the sample into thousands of reactions for absolute quantification without standard curves — increasingly important for low-abundance mutations and minimal residual disease. Contamination control is existential in molecular pathology: amplicon carryover, patient-to-patient carryover, and germline contamination must be controlled by physical separation of pre- and post-amplification areas, uracil-N-glycosylase (UNG) systems, no-template controls, and unidirectional workflow.

### 1.5 The molecular pathologist's report

A molecular report must state specimen identity and adequacy, assay platform and validated scope, the variants detected with standardized nomenclature (HGVS), allele fraction or copy number where relevant, interpretation (pathogenic/benign/VUS for germline; oncogenic/likely oncogenic for somatic), and explicit limitations (e.g., "assay detects variants in the covered regions only"). Reporting standards exist — AMP/ASCO/CAP for somatic variants, ACMG/AMP for germline — but implementation varies and remains a quality-assurance frontier (Chapter 21).

---

## 2. DNA ANALYSIS IN TISSUE

### 2.1 PCR-based mutation detection

Mutation detection strategies trade sensitivity, breadth, and cost: **allele-specific PCR** and **ARMS/Scorpion**-type assays detect known hotspots with high sensitivity (down to ~1% allele fraction in optimized systems); **digital PCR** enables absolute quantification of known variants, copy number, and rare events; **Sanger sequencing** remains useful for confirmation, small panels, and germline testing where the variant spectrum is broad; **pyrosequencing** detects defined mutation patterns (notably *KRAS*, *BRAF* codons) with semi-quantitative output. Next-generation sequencing (Chapter 9) has largely displaced these for multi-gene panels but they persist where cost, speed, or single-gene scope dominates.

### 2.2 Methylation analysis

DNA methylation is a major epigenetic layer of disease. Diagnostic applications include: promoter hypermethylation of tumor suppressors (e.g., *MGMT* in glioblastoma predicting temozolomide response; *MLH1* in sporadic colorectal cancer); methylation classifiers that assign tissue of origin or tumor type from cell-free DNA (cfDNA) — increasingly used in cancer of unknown primary; and methylation-based age estimation and forensic applications. Bisulfite conversion remains the standard chemistry, though enzymatic and oxidative bisulfite-free methods are emerging to reduce DNA damage.

### 2.3 Copy number and loss of heterozygosity

Amplification (e.g., *HER2*, *EGFR*, *MET*) and deletion events are detected by FISH, chromogenic in situ hybridization (CISH), qPCR relative quantification, MLPA (multiplex ligation-dependent probe amplification), and array CGH. LOH analysis — historically via microsatellite markers — revealed the second hit in tumor suppressor biology and remains part of Lynch syndrome evaluation (Chapter 19). Modern sequencing detects copy number and LOH genome-wide from NGS data.

### 2.4 Microsatellite instability

MSI results from defective mismatch repair (MMR) and is detected either by PCR of mononucleotide/dinucleotide repeat panels (Bethesda-style markers) or, increasingly, computationally from NGS sequence data. MSI status is both prognostic and predictive (immunotherapy response) in colorectal and endometrial cancer and flags possible Lynch syndrome — making it a dual-purpose assay.

### 2.5 FFPE-specific artifacts and pitfalls

The dominant pitfall is fixation artifact: C>T deamination at CpG dinucleotides produces false-positive mutation calls that sequencing pipelines must distinguish from true variants. Formalin also induces apurinic/apyrimidinic sites and strand breaks. Mitigations include uracil-DNA-glycosylase pretreatment (in some workflows), strict fixation-time monitoring, and bioinformatic artifact filters. Laboratories must know their own artifact spectrum — it differs by fixative, fixation duration, and block age.

---

## 3. RNA ANALYSIS IN TISSUE

### 3.1 Why RNA matters diagnostically

DNA analysis misses what only RNA reveals: gene fusions created at the RNA level (rare but real), splice variants, allele-specific expression, and quantitative expression programs that define tumor biology (e.g., estrogen receptor signaling). Many driver alterations — *ALK*, *ROS1*, *RET*, *NTRK*, *BCR-ABL1*, *EWSR1* fusions — are best detected at the RNA level because intronic breakpoints are heterogeneous and the fusion transcript is a direct, interpretable product.

### 3.2 RNA extraction from FFPE

FFPE RNA is heavily fragmented (typically <300 nt) and chemically modified. Successful extraction requires proteinase-K digestion optimized for cross-linked material, column purification with DNase treatment, and quantification by fluorometry (not spectrophotometry alone, since degraded RNA overestimates integrity). The DV200 metric (percentage of RNA fragments >200 nt) is the standard quality measure; assays are designed around short amplicons compatible with degraded input.

### 3.3 Fusion detection

Three methodological families detect fusions: **RT-PCR** with fusion-specific primers (high sensitivity, requires known partners); **FISH break-apart probes** (detects any partner, loses partner identity); and **RNA-based NGS panels** (detects all partners, quantifies, and multiplexes). RNA-seq has become the most comprehensive approach where input RNA permits. DNA-level detection of fusions is possible but suffers from intronic breakpoint heterogeneity — panels targeting introns capture only known breakpoint clusters.

### 3.4 Expression analysis

Quantitative RT-PCR of gene panels (e.g., the 21-gene Oncotype DX recurrence score lineage) and RNA-seq expression profiling underpin prognostic assays. miRNA and small-RNA analysis adds a layer of regulatory information; several miRNAs are diagnostically useful in situ (e.g., miR-205 in prostate pathology) and as biomarkers. Normalization strategy is the Achilles heel of expression analysis — housekeeping gene stability must be validated per specimen type, and FFPE-specific reference sets are required.

---

## 4. IMMUNOHISTOCHEMISTRY AND IMMUNOFLUORESCENCE

### 4.1 Principles

Immunohistochemistry (IHC) detects proteins in tissue sections using antibody binding visualized by chromogenic (DAB, AEC, VIP) or fluorescent detection. It is the workhorse of diagnostic pathology: lineage markers classify tumors (e.g., CD45 for hematopoietic, cytokeratin for epithelial, S100/SOX10 for melanocytic), proliferation indices (Ki-67) grade activity, and predictive markers (ER, PR, HER2, PD-L1, ALK, TTF-1, p40) directly guide therapy.

### 4.2 The antibody and its validation

IHC quality begins with antibody selection: clone specificity, epitope retrieval requirements, and cross-reactivity profiles differ markedly between clones of "the same" antibody. Analytical validation for clinical use includes testing across the expected specimen types, comparison with reference methods, and establishment of scoring criteria. The CAP and similar bodies publish antibody validation guidance; FDA-cleared companion-diagnostic antibodies are legally tied to specific assays.

### 4.3 Antigen retrieval and detection chemistry

FFPE epitopes are masked by cross-linking; heat-induced epitope retrieval (HIER, citrate or EDTA buffers) or enzymatic retrieval unmasks them. Detection systems evolved from PAP/ABC to polymer-based and polymer-HRP systems offering higher sensitivity with less background. Chromogenic output is permanent and compatible with routine brightfield review; fluorescence enables multiplexing but suffers from quenching, autofluorescence, and slide stability issues.

### 4.4 Scoring and interpretation

IHC results require standardized, reproducible scoring: the Allred score and H-score for hormone receptors, the 0–3+ HER2 membrane pattern with reflex FISH/ISH for equivocal cases, TPS/CPS scoring for PD-L1, nuclear positivity percentages for MIB-1, and binary/categorized patterns for most predictive markers. Interobserver variability is a recognized problem — pathologist training, image-analysis assistance, and AI augmentation (Chapter 8) are active mitigation strategies.

### 4.5 Multiplex immunofluorescence

Multiplex IF (Opal/PhenoCycler-type systems) detects 6–60+ markers simultaneously on one section, enabling spatial analysis of tumor microenvironments — immune cell subsets, stromal compartments, and their spatial relationships. It is moving from research into translational and selected clinical applications (e.g., immune profiling research, some CDx-adjacent contexts) but is not yet a routine clinical standard.

---

## 5. IN SITU HYBRIDIZATION

### 5.1 Principles

In situ hybridization (ISH) detects specific nucleic acid sequences within intact cells or tissue, preserving morphology — combining molecular specificity with histologic context. Probes are labeled with fluorophores (FISH) or chromogens (CISH). ISH detects RNA (gene expression at single-cell resolution) or DNA (gene amplification, viral genomes, repeat expansions).

### 5.2 Chromogenic ISH

Chromogenic ISH uses enzyme-conjugated probes with NBT/BCIP or similar substrates producing a permanent colored precipitate viewable on brightfield. It is simpler to implement than FISH (no fluorescence microscope required) and suits viral detection (EBER-ISH for EBV in lymphomas and nasopharyngeal carcinoma; HPV ISH in cervical and head/neck cancers) and mRNA detection.

### 5.3 RNAscope and next-generation ISH

RNAscope (ACD Bio) uses a proprietary probe design with signal amplification cascades enabling single-molecule detection of RNA targets — including highly degraded FFPE RNA that defeats conventional ISH. Applications include fusion transcript detection (*ALK*, *ROS1*, *MET* exon 14 skipping, *NTRK*), viral RNA, and gene expression in situ. BaseScope detects single-nucleotide variants in situ with single-base specificity. These methods occupy the niche between IHC (protein) and NGS (bulk tissue) — single-cell spatial molecular information.

### 5.5 miRNA ISH

Locked nucleic acid (LNA)-based ISH detects miRNAs in situ and has diagnostic applications (e.g., miR-205 in prostate lesions, miR-21 in various contexts), though standardization has limited clinical adoption.

---

## 6. FLUORESCENCE IN SITU HYBRIDIZATION (FISH)

### 6.1 Principles

FISH uses fluorescently labeled DNA probes that hybridize to complementary target sequences in intact nuclei. Probe designs include: **enumeration probes** (centromeric or locus-specific, counting copy number), **dual-color dual-fusion probes** (fused signal indicates a rearrangement between two loci), and **break-apart probes** (separated signals indicate disruption of a locus, partner-agnostic).

### 6.2 Oncologic applications

FISH is the reference method for several companion diagnostics: **HER2** amplification in breast and gastric cancer (dual-probe enumeration); **ALK** rearrangement in lung adenocarcinoma (break-apart, with IHC as screening alternative); **EWSR1**, **SYT**, and sarcoma-associated translocations; **1p/19q** codeletion in oligodendroglioma (two enumeration probes with internal controls); **MDM2** amplification in liposarcoma/dedifferentiated liposarcoma; **BCR-ABL1** in CML (though NGS/PCR dominate); and gene fusions where break-apart probes detect any partner. FISH also detects viral integration and gene copy number in non-oncologic contexts.

### 6.3 Scoring and pitfalls

FISH scoring requires counting signals in defined numbers of nuclei (e.g., 20–40 cells for HER2; 200 interphase nuclei for some assays) with strict criteria for amplifications, polysomy, and heterogeneity. Common pitfalls: section thickness (too thin loses nuclei, too thick overlaps signals), nuclear truncation, signal overlap, weak/failed hybridization, and interpretation of borderline ratios (HER2 ratio 1.8–2.2 equivocal zone mandates reflex ISH). FISH remains essential because it gives spatial, single-cell copy-number information that bulk sequencing averages away — critical in heterogeneous tumors.

### 6.4 FISH vs. IHC vs. NGS

The three modalities are complementary, not interchangeable: IHC measures protein (fast, cheap, semi-quantitative), FISH measures DNA copy number/rearrangement in situ (spatial, single-cell, copy-number precise), NGS measures sequence broadly (all variants, but loses spatial context). Modern practice increasingly uses IHC as screen with FISH/NGS confirmation, or NGS with FISH for equivocal cases.

---

## 7. CHROMOGENIC IN SITU HYBRIDIZATION AND RELATED METHODS

Chromogenic ISH (CISH) detects DNA or RNA targets with brightfield-visible precipitates — simpler infrastructure than FISH and compatible with routine histology review. The HER2 CISH assay ( INFORM-type systems) provides an alternative to FISH for HER2 amplification. Brightfield ISH also underlies viral detection (EBER, HPV) described above.

Related in situ methods include **immunocytochemistry** on cytology specimens (e.g., PD-L1 on cell blocks, thyroid FNA markers), **tissue microarrays** (extracted IHC/ISH data across hundreds of specimens for research), and **in situ sequencing** methods (research-stage). The unifying principle: preserve morphology while gaining molecular specificity — the central innovation of molecular pathology.

---

## 8. DIGITAL PATHOLOGY AND COMPUTATIONAL PATHOLOGY

### 8.1 Whole-slide imaging

Whole-slide imaging (WSI) digitizes glass slides into high-resolution images, enabling remote review, archiving without physical storage, computational analysis, and AI applications. Scanner types include brightfield (routine H&E/IHC), fluorescence (FISH, IF), and multispectral systems. Scan quality — focus, color fidelity, compression artifacts — directly affects downstream analysis.

### 8.2 Image analysis

Computational pathology applies image analysis to quantitate what pathologists estimate: tumor cellularity (critical for NGS input adequacy), Ki-67 index, ER/PR/HER2/PD-L1 scoring, mitotic counts, and immune cell infiltration. These tools reduce interobserver variability and standardize scoring, though they require validation against pathologist ground truth and regulatory clearance for clinical use.

### 8.3 AI and machine learning

Deep learning systems now perform tasks approaching or exceeding pathologist performance in defined settings: detection of metastatic carcinoma in lymph nodes (e.g., systems cleared by FDA for lymph node screening), prostate cancer grading assistance, and biomarker quantification (e.g., ER/PR scoring algorithms). Foundation models trained on millions of slides are emerging for pan-cancer analysis. Key caveats: AI performance degrades on out-of-distribution specimens (different scanners, stains, populations); validation must be population-representative; and regulatory frameworks for AI as medical device are evolving (FDA SaMD pathways).

### 8.4 Spatial and multiplex computational pathology

Computational analysis of multiplex IF and spatial transcriptomics data (Chapter 22) is creating a new layer: not just "what marker is present" but "where is it relative to tumor, stroma, and immune cells." This spatial context is increasingly recognized as biologically meaningful — the same immune infiltrate has different prognostic meaning depending on its location.

### 8.5 Regulatory and workflow implications

Digital pathology is transforming pathology practice: primary diagnosis on digital slides (now standard in many health systems), AI-assisted screening, remote subspecialty consultation, and computational biomarker quantification. Challenges include scanner standardization, data governance (patient privacy, image ownership), validation burden, and reimbursement models that don't yet reflect digital workflow.

---

## 9. NEXT-GENERATION SEQUENCING IN PATHOLOGY

### 9.1 Platforms and scope

NGS enables massively parallel sequencing of targeted regions, whole exomes, or whole genomes. In pathology, the dominant applications are **targeted gene panels** (50–500 genes covering actionable hotspots), **fusion panels** (DNA and RNA), **whole-exome sequencing** (research and selected clinical cases), and **whole-genome sequencing** (primarily research and rare disease). The unit of analysis is the formalin-fixed paraffin-embedded block or fresh tissue — the pathologist's specimen — but the output is genomic data analyzed by bioinformatics pipelines foreign to most pathologists.

### 9.2 Tumor-normal vs. tumor-only sequencing

Tumor-normal paired sequencing (comparing tumor to patient-matched normal) distinguishes somatic from germline variants — the gold standard for somatic interpretation. Tumor-only sequencing is cheaper and works when normal tissue is unavailable but requires bioinformatics germline filtering and careful interpretation — variants of unknown significance and potential germline findings create reporting and counseling obligations. Many clinical assays default to tumor-only with algorithms to flag likely germline variants for follow-up testing.

### 9.3 What NGS detects

Modern panels detect: single nucleotide variants (SNVs), insertions/deletions (indels), copy number alterations, gene fusions (especially RNA-based panels), microsatellite instability (computationally), tumor mutational burden, and viral integration. RNA-seq panels detect fusions and expression programs DNA panels miss. The breadth means a single assay can answer multiple clinical questions simultaneously — driver mutations, resistance mechanisms, MSI/TMB for immunotherapy, and hereditary cancer flags.

### 9.4 Interpretation and reporting

Variant interpretation follows AMP/ASCO/CAP tiers (Tier I: strong clinical significance; Tier II: potential clinical significance; Tier III: unknown significance; Tier IV: benign/likely benign). Pathologists must understand: coverage depth and its implications for sensitivity; the distinction between hotspot panels (high depth, limited breadth) and broad panels; tumor content requirements (typically 20%+ for reliable detection); and the critical role of the pathologist in specimen selection — NGS is only as good as the tissue it's run on.

### 9.5 Clinical applications

NGS is now standard for: lung cancer (EGFR, ALK, ROS1, BRAF, MET, RET, NTRK, KRAS — the full actionable landscape); colorectal cancer (RAS/RAF for anti-EGFR therapy, MSI for immunotherapy); melanoma (BRAF, NRAS, KIT); breast cancer (PIK3CA, ESR1, BRCA for PARP inhibitors); sarcomas (fusion detection); CNS tumors (IDH, 1p/19q, TERT, H3); and hematologic malignancies (myeloid panels, lymphoid rearrangements). It is increasingly used for therapy-resistant disease to identify escape mechanisms (e.g., *EGFR* T790M → osimertinib resistance → C797S).

### 9.6 Data infrastructure and the bioinformatics bottleneck

NGS generates data at scales far beyond molecular pathology's traditional outputs — a single panel run produces gigabytes of sequence data requiring alignment, variant calling, annotation, and clinical interpretation. The pathologist's role has expanded to include oversight of this pipeline: verifying sample identity, assessing tumor content and coverage, reviewing flagged variants, and ensuring that the computational pipeline's reference databases are current. Laboratory information systems must integrate genomic data with pathology reports; electronic health records must display results in clinician-usable form. Variants of uncertain significance (VUS) accumulate in patient records — a growing challenge for genetic counseling and clinical decision support. The bioinformatics workforce — molecular pathologists with computational training, bioinformaticians, and data scientists — is a recognized bottleneck in scaling NGS services.

### 9.7 Limitations and failure modes

NGS is not infallible: low tumor content produces false-negative results; formalin artifacts can create false positives that bioinformatics must filter; coverage gaps mean some variants escape detection; gene fusions can be missed by DNA-only panels; and homologous recombination deficiency scoring depends on proprietary algorithms with variable performance. A negative NGS result does not exclude the presence of actionable alterations outside the panel's scope — clinical correlation and reflex testing remain essential.

---

## 10. LIQUID BIOPSY

### 10.1 Circulating analytes

Liquid biopsy analyzes tumor-derived material in body fluids — most commonly blood plasma. The analytes: **cell-free DNA (cfDNA)** — fragments released by tumor and normal cell turnover, carrying tumor-specific mutations; **circulating tumor cells (CTCs)** — intact tumor cells in circulation; **exosomes and extracellular vesicles** — membrane-bound cargo (DNA, RNA, protein); and **circulating RNA/protein** analytes. Each has different biology, stability, and clinical role.

### 10.2 cfDNA applications

cfDNA analysis detects tumor-derived mutations using the same NGS/PCR platforms as tissue but on blood. Applications: **therapy selection** when tissue is unavailable or insufficient (e.g., advanced lung cancer where biopsy is risky); **resistance monitoring** — serial cfDNA tracks emerging resistance mutations before radiographic progression; **minimal residual disease** detection post-treatment (Chapter 16); **treatment response** assessment; and **cancer screening/early detection** (emerging, cfDNA methylation classifiers for multi-cancer early detection — still investigational with unresolved specificity/sensitivity tradeoffs).

### 10.3 Technical challenges

cfDNA is scarce (nanograms per milliliter) and dominated by normal hematopoietic DNA — tumor fraction (ctDNA fraction) may be <0.1% in early disease or post-treatment. Sensitivity requires either tumor-informed approaches (tracking patient-specific mutations identified from tissue — personalized panels like Signatera) or ultra-deep sequencing with error correction (unique molecular identifiers, duplex sequencing). Preanalytical variables — collection tube type (EDTA vs. preservative tubes), time to processing, hemolysis — critically affect results.

### 10.4 CTCs and other analytes

CTCs enable single-cell analysis (genomics, transcriptomics, drug testing on living cells) but are rare (1 per billion blood cells) and technically demanding. CTC counts have prognostic value (e.g., CellSearch in breast, prostate, colorectal cancer) but limited therapeutic application. Exosomal cargo is promising but not yet clinically standardized. Protein markers in plasma (PSA, CA-125, etc.) are established but lack the molecular specificity of nucleic acid approaches.

### 10.5 Regulatory and clinical status

Several cfDNA assays are FDA-cleared/approved for specific indications: EGFR mutation detection in lung cancer (Guardant360, FoundationOne Liquid CDx), companion diagnostic use, and MSI detection. MRD assays are under regulatory review. Multi-cancer early detection tests (e.g., Galleri-type methylation classifiers) are commercially available but evidence for mortality benefit remains under investigation — a critical caveat for clinical use.

### 10.6 Clinical integration and future trajectory

Liquid biopsy is shifting from a tissue-substitute assay to a monitoring platform: baseline molecular profiling at diagnosis (liquid-first strategies are being tested), serial monitoring during therapy for response and resistance, and MRD assessment post-treatment. The trajectory points toward multi-analyte integration — combining cfDNA mutations, methylation patterns, fragmentomics (nucleosome positioning signatures), and protein markers to improve sensitivity and specificity. Early detection via multi-cancer screening remains the most consequential but least validated application — large prospective trials are underway, and clinical adoption awaits evidence that screening reduces mortality without unacceptable harm from false positives.

---

## 11. MOLECULAR CLASSIFICATION OF TUMORS

### 11.1 The shift from morphology to molecules

Traditional tumor classification is morphological (histology + immunophenotype). Molecular classification adds genomic layers that often supersede or refine morphology: tumors that look alike prove molecularly distinct; tumors that look different prove molecularly unified. The WHO Classification of Tumours increasingly integrates molecular features as defining criteria — the CNS tumor classification (2016/2021) is the landmark example where *IDH* mutation and *1p/19q* codeletion define entities regardless of morphology.

### 11.2 CNS tumors — the exemplar

Diffuse gliomas are now classified by *IDH* mutation status and *1p/19q* codeletion: *IDH*-mutant astrocytoma, *IDH*-mutant and *1p/19q*-codeleted oligodendroglioma, and *IDH*-wildtype glioblastoma — a molecular taxonomy replacing the old "grade II–IV" morphology. *H3* histone mutations define diffuse midline glioma; *BRAF* V600E defines pleomorphic xanthoastrocytoma and ganglioglioma subsets; *TERT* promoter mutations and *MGMT* methylation add prognostic/predictive layers. This classification directly determines therapy (temozolomide response predicted by *MGMT* methylation).

### 11.3 Sarcomas and soft tissue tumors

Sarcoma classification has been revolutionized by fusion detection: *EWSR1-FLI1* (Ewing sarcoma), *SS18-SSX* (synovial sarcoma), *PAX3/7-FOXO1* (alveolar rhabdomyosarcoma), *ASPSCR1-TFE3* (alveolar soft part sarcoma), and many more. These fusions are diagnostic — they establish lineage where morphology is ambiguous — and increasingly therapeutic targets. NGS fusion panels have become standard for undifferentiated sarcomas.

### 11.4 Carcinomas — actionable subtypes

- **Lung adenocarcinoma:** *EGFR*, *ALK*, *ROS1*, *BRAF*, *MET* exon 14, *RET*, *NTRK*, *KRAS* define molecular subtypes each with specific targeted therapies; PD-L1 and TMB guide immunotherapy.
- **Breast cancer:** intrinsic subtypes (luminal A/B, HER2-enriched, basal-like) defined by expression profiling; *BRCA1/2* and *PALB2* germline status determines PARP inhibitor eligibility; *PIK3CA* predicts alpelisib benefit.
- **Colorectal:** MSI/dMMR status defines immunotherapy-responsive subset; *BRAF* V600E and *HER2* amplification define smaller actionable subsets; *KRAS/NRAS* wild-type required for anti-EGFR therapy.
- **Melanoma:** *BRAF* V600 (vemurafenib/dabrafenib), *NRAS*, *KIT* (mucosal/acral) define targeted therapy subsets.

### 11.5 Hematologic malignancies

The WHO classification of hematolymphoid neoplasms is heavily molecular: *BCR-ABL1* defines CML; *PML-RARA* defines APL; *JAK2* V617F defines MPNs; *MYD88* L265P defines Waldenström macroglobulinemia; immunoglobulin/T-cell receptor rearrangement studies establish clonality; and flow cytometry + molecular genetics define lymphoma entities (e.g., *MYC*, *BCL2*, *BCL6* rearrangements in DLBCL determine prognosis).

### 11.6 Classification as therapy determinant

The clinical stakes of molecular classification are concrete: a lung adenocarcinoma with *EGFR* exon 19 deletion gets osimertinib, not chemotherapy; an *IDH*-mutant glioma gets different therapy than *IDH*-wildtype; an MSI-high colorectal cancer gets pembrolizumab regardless of organ. Classification is no longer academic — it is the first step in precision oncology.

---

## 12. COMPANION DIAGNOSTICS AND PREDICTIVE BIOMARKER TESTING

### 12.1 Definition and regulatory framework

A companion diagnostic (CDx) is a test whose result is essential for safe and effective use of a specific drug — the test identifies patients who will benefit or who will be harmed. The FDA's co-development paradigm requires pharmaceutical companies to develop the drug and its CDx together, ensuring the biomarker-drug pair is validated as a unit. EU regulations (IVDR) similarly require clinical performance evidence. CDx may be IHC (PD-L1, HER2), ISH/FISH (HER2, ALK), PCR (EGFR, BRAF), or NGS panels (FoundationOne CDx, Guardant360 CDx).

### 12.2 Established companion diagnostics

Examples of FDA-approved CDx-test pairs (as of knowledge cutoff; verify current status):

- **HER2 IHC/ISH + trastuzumab/pertuzumab/T-DM1** — breast and gastric cancer
- **ER/PR IHC + endocrine therapy** — breast cancer
- **PD-L1 IHC (22C3, 28-8, SP142, SP263) + pembrolizumab/nivolumab/atezolizumab** — multiple tumor types with different scoring systems (TPS, CPS, IC)
- **ALK IHC/FISH/NGS + crizotinib/alectinib** — lung cancer
- **EGFR mutation PCR/NGS + erlotinib/gefitinib/osimertinib** — lung cancer
- **BRAF V600E PCR/NGS + vemurafenib/dabrafenib** — melanoma, colorectal, thyroid, NSCLC
- **KRAS/NRAS wild-type + cetuximab/panitumumab** — colorectal cancer (negative CDx — absence required)
- **BRCA1/2 germline + olaparib/other PARP inhibitors** — ovarian, breast, pancreatic, prostate cancer
- **MSI-H/dMMR + pembrolizumab** — tissue-agnostic approval
- **NTRK fusion + larotrectinib/entrectinib** — tissue-agnostic
- **PIK3CA mutation + alpelisib** — breast cancer
- **FGFR2/3 alterations + erdafitinib/pegemunib** — urothelial, cholangiocarcinoma

### 12.3 Predictive vs. prognostic biomarkers

Predictive biomarkers predict response to a specific therapy (HER2 → trastuzumab benefit); prognostic biomarkers predict outcome regardless of therapy (stage, grade, certain mutations). Confusing them leads to treatment errors — a prognostic marker may correlate with outcome but not predict drug benefit. Some biomarkers are both (e.g., MSI is prognostic and predictive for immunotherapy).

### 12.4 Emerging CDx landscapes

Newer CDx areas include: *MET* amplification/exon 14 skipping + capmatinib/tepotinib; *RET* fusion + selpercatinib/pralsetinib; *KRAS* G12C + sotorasib/adagrasib; *HER2* mutations + trastuzumab deruxtecan; *IDH1/2* + ivosidenib/enasidenib; tumor mutational burden as pan-tumor immunotherapy predictor (controversial); and homologous recombination deficiency scores (myChoice, FoundationOne HRD) expanding PARP inhibitor eligibility. The pace means this list is perpetually incomplete — the discipline requires continuous updating.

### 12.5 Challenges in CDx implementation

- **Assay heterogeneity:** Different assays for the same biomarker (PD-L1 has four FDA-approved assays with different antibodies and scoring) create confusion about interchangeability — many are not interchangeable.
- **Specimen issues:** Insufficient tissue, hemodilution, decalcification (bone metastases), and prior therapy effects can invalidate results.
- **Access disparities:** CDx availability varies globally; some tests are not approved in all regions.
- **Resistance evolution:** Targeted therapies select for resistance mutations — serial testing (tissue and liquid biopsy) is needed to track escape mechanisms.

---

### 12.6 Diagnostic stewardship and test utilization

The proliferation of molecular tests creates a stewardship problem: ordering the wrong test, duplicating tests, or using expensive broad panels when a targeted assay suffices wastes resources and delays results. Effective molecular pathology requires utilization management — clear algorithms for when to use IHC vs. FISH vs. PCR vs. NGS, reflex testing protocols (e.g., PD-L1 reflex to NGS for negative cases), and molecular tumor boards that integrate pathology, oncology, and bioinformatics expertise. The molecular tumor board — a multidisciplinary conference reviewing complex cases — has become standard at academic centers and is spreading to community settings, reflecting the reality that molecular results often require expert interpretation beyond any single test report.

*Part 001 complete (~5,800 words covering Chapter 0 and Chapters 1–12). Next installment (Part 002): Chapter 13 onward — translational pathology (bench to bedside), biomarker discovery and validation, pharmacogenomics, minimal residual disease, molecular staging, precision oncology applications, hereditary cancer syndromes, molecular pathology of non-cancer diseases, quality assurance, and future directions (single-cell, spatial transcriptomics).*
