---
title: "DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_025/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 25 of 100
status: "IN PROGRESS — Part 007 (Deepening Pass: Laboratory Regulation and Quality Assurance II — CLIA/CAP/IVDR Frameworks, NGS Bioinformatics Deep-Dive, and Validation Science)"
---
# DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY

## Treatise on the Molecular Diagnosis of Disease and the Translation of Molecular Knowledge to Clinical Care

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 25 of 100
**Status:** IN PROGRESS — Part 007 (Deepening Pass: Laboratory Regulation and Quality Assurance II — CLIA/CAP/IVDR Frameworks, NGS Bioinformatics Deep-Dive, and Validation Science)

---

### INTRODUCTION TO PART 007

Parts 001–006 established what molecular pathology measures and how its measurements become clinical decisions. Part 006 ended with a forward pointer to quality assurance and laboratory regulation. Part 007 takes up that pointer, then turns inward to the computational machinery that makes molecular diagnostics possible: the bioinformatics pipeline. The two subjects are inseparable in practice. A perfectly validated assay produces meaningless results if the software that calls its variants is unvalidated, silently misconfigured, or fed specimens it was never designed to handle. Conversely, sophisticated bioinformatics cannot rescue a specimen that arrived degraded, mislabeled, or contaminated.

The part is organized as follows. Section 15A examines the regulatory architecture — the Clinical Laboratory Improvement Amendments, College of American Pathologists accreditation, the evolving FDA framework for laboratory-developed tests, and the European IVDR — with attention to what each framework actually requires of a molecular laboratory. Section 15B addresses preanalytical quality control: the specimen journey from patient to sequencer, and where it fails. Section 15C covers analytical quality assurance: control materials, run acceptance, verification versus validation, proficiency testing, and external quality assessment programs. Section 15D is the technical core of the installment: a deep dive into NGS bioinformatics — alignment, germline and somatic variant calling, copy-number calling, MSI detection, fusion and structural-variant detection, annotation, and interpretation — describing how each algorithm works, where it fails, and how laboratories validate it. Section 15E covers postanalytical standards, reporting, and quality metrics. The installment closes with synthesis.

Throughout, the treatise maintains its epistemic discipline: regulatory requirements change; specific program details must be verified against current agency guidance; and nothing here constitutes clinical guidance. It describes how the discipline works, not what a particular laboratory should do.

---

## 15A. THE REGULATORY ARCHITECTURE OF MOLECULAR DIAGNOSTICS

### 15A.1 Why regulation matters here

Molecular pathology occupies an unusual regulatory position. The same physical measurement — a variant allele frequency, an MSI score, an HRD index — can function as a diagnostic test, a prognostic indicator, a treatment-selection criterion, or a research finding, depending entirely on how it is validated, labeled, and used. A laboratory may develop an assay entirely in-house and offer it clinically (a laboratory-developed test, or LDT) or may adopt an FDA-cleared or approved assay (an in-vitro diagnostic, or IVD). The regulatory burden, evidence standard, and permissible claims differ enormously between these paths, yet the underlying science is often identical. Understanding this architecture is prerequisite to understanding quality assurance, because quality assurance is, at bottom, the operationalization of whatever evidence standard the regulatory path demands.

### 15A.2 CLIA: the baseline framework

The Clinical Laboratory Improvement Amendments of 1988 (CLIA, 42 CFR Part 493) establish the federal floor for clinical laboratory quality in the United States. CLIA categorizes tests into waiver, moderate-complexity, and high-complexity categories; virtually all molecular pathology assays — PCR, Sanger sequencing, NGS panels, FISH — are high-complexity tests. High-complexity laboratories must maintain personnel qualifications, quality systems, and proficiency testing participation appropriate to the complexity.

The CLIA quality systems requirements for high-complexity testing include, in substance: facility administration; quality systems for preanalytic, analytic, and postanalytic phases; personnel standards; test systems validation and verification; proficiency testing; and enforcement mechanisms. For molecular pathology specifically, the operative standards are performance specifications — laboratories must establish and verify accuracy, precision, analytical sensitivity and specificity, reportable range, and reference intervals (where applicable) for each test or test system before clinical use. CLIA does not prescribe which assay to use; it prescribes that whatever assay is used must be demonstrably fit for its intended clinical purpose.

A critical CLIA concept is the distinction between validation and verification. Validation — the full evaluation of analytical and clinical performance against an intended use — is required for laboratory-developed tests (LDTs) and for modified FDA-cleared assays. Verification — a narrower demonstration that a commercially cleared assay performs as claimed in the laboratory's own hands — suffices for unmodified FDA-cleared IVDs. In practice, molecular laboratories performing NGS almost universally validate their own pipelines because no commercial platform covers every use case; the boundary between "unmodified IVD" and "modified IVD" is frequently litigated in practice.

### 15A.3 CAP accreditation and the quality-management system

The College of American Pathologists (CAP) accreditation program is the dominant voluntary accreditation for US clinical laboratories and is a de facto quality standard beyond CLIA's floor. CAP requirements are organized as a quality management system (QMS) covering preanalytic, analytic, and postanalytic phases, with checklists specific to molecular pathology, cytogenetics, and next-generation sequencing. CAP molecular pathology checklists address specimen requirements, nucleic-acid extraction and quantification, assay design and controls, sequencing run acceptance criteria, bioinformatics pipeline validation, variant interpretation, and reporting.

CAP proficiency testing (PT) — administered through its PT programs and, for some analytes, through CMS-approved PT providers — introduces an external blind-sample mechanism: laboratories receive unknown specimens and must return correct results. PT performance below acceptable thresholds triggers corrective action and, in extreme cases, sanctions. For molecular pathology, PT challenges include genotyping panels, fusion detection, and MSI/TMB determination; the challenge design often reveals more about assay robustness than routine clinical samples do. PT is a minimum; laboratories are expected to supplement PT with internal quality control, split-sample studies, and orthogonal-method comparisons.

The CAP framework also drives standardization through its published guidelines and through its molecular tumor boards and case conferences, which function as continuing-education and quality-improvement venues. Laboratories pursuing or maintaining CAP accreditation must document quality indicators — error rates, turnaround times, test-utilization metrics, critical-value reporting — and demonstrate corrective action when indicators degrade.

### 15A.4 FDA oversight and the LDT rule

The FDA's historical position was that most LDTs were not actively regulated, though FDA had always asserted theoretical authority. In 2024 the FDA issued a final rule asserting jurisdiction over LDTs under the Federal Food, Drug, and Cosmetic Act, with phased implementation beginning in 2025. Under this framework, laboratories would be required to comply with medical-device requirements — premarket review for higher-risk tests, quality-system regulation, adverse-event reporting — in stages over several years. The rule faced immediate legal challenges from laboratory associations and was subject to injunction proceedings; its status must be verified against current litigation before relying on it. The practical significance for this treatise is not the rule's survival but the conceptual point it clarifies: the regulatory line between "test" and "service" in molecular diagnostics was never stable, and quality assurance requirements will continue to evolve regardless of which framework prevails.

For companion diagnostics specifically, FDA approval creates a tighter coupling: the diagnostic is approved for use with a specific drug in a specific population, and off-label use (testing a different population, or using the result to guide a different drug) places responsibility on the ordering physician under the practice of medicine. Molecular pathologists must understand which assays are FDA-approved CDx, which are guideline-endorsed LDTs, and which are investigational — because the evidence standard and the permissible claims differ at each level.

### 15A.5 EU IVDR and global harmonization

The European Union's In Vitro Diagnostic Regulation (EU 2017/746, IVDR) replaced the older Directive 98/79/EC and substantially raised the evidence bar for IVDs. Under IVDR, molecular diagnostics are risk-classified; many cancer biomarker tests fall into Class C (high individual risk) or Class D (highest risk, e.g., certain infectious-disease tests). Class C devices require notified-body conformity assessment, clinical-performance evaluation, and post-market surveillance. Companion diagnostics face additional scrutiny. The IVDR's implementation has been phased and extended multiple times due to capacity constraints in notified bodies; laboratories should verify current implementation status and any national derogations.

Other jurisdictions operate parallel frameworks: the UK's post-Brexit regime, Health Canada's licensing system, Japan's PMDA framework, and China's NMPA system. For a treatise, the point is that "clinical-grade" is not a single standard but a family of standards whose details differ by jurisdiction. Global laboratories and those serving patients through telemedicine or reference testing must maintain awareness of which framework governs each test.

### 15A.6 What regulation does and does not guarantee

Regulatory compliance is necessary but not sufficient for diagnostic quality. CLIA/CAP/IVDR frameworks ensure that processes are defined, documented, and monitored; they do not guarantee that a particular assay is biologically appropriate, that a variant classification is correct, or that a clinical interpretation is sound. A laboratory can be fully compliant and still produce suboptimal results if its assay selection is poor or its interpretation expertise is weak. Conversely, a technically excellent LDT developed outside strict regulatory frameworks may outperform a compliant but poorly designed FDA-cleared assay for a specific use case. Regulation sets the floor; scientific judgment determines what is built on it.

### 15A.7 Emerging regulatory issues

Several regulatory issues are actively evolving and require monitoring. The FDA's LDT rule faces legal challenges; its final form and implementation timeline remain uncertain. AI-based diagnostic tools are subject to evolving oversight under both the FDA's SaMD framework and the EU AI Act; the classification and evidence requirements for AI-assisted pathology are still being defined. Data-privacy regulations (HIPAA in the US, GDPR in Europe) govern the use of genomic data for research and secondary purposes; laboratories must ensure compliance when specimens or data are used beyond the original clinical indication. International harmonization efforts (e.g., mutual recognition agreements, ISO 15189 accreditation) aim to reduce duplication but remain incomplete.

For molecular pathology specifically, the regulatory landscape is complicated by the field's rapid evolution. New biomarkers, new platforms, and new clinical applications emerge faster than regulatory frameworks can adapt. Laboratories must navigate this uncertainty by maintaining robust quality systems, documenting their evidence base, and staying current with regulatory guidance. The pathologist's role includes understanding not just the science but the regulatory context in which it is practiced.

---

## 15B. PREANALYTICAL QUALITY: THE SPECIMEN JOURNEY

### 15B.1 The preanalytical phase as the dominant error source

The preanalytical phase — everything from test ordering through specimen receipt and processing — accounts for the majority of laboratory errors in most studies of diagnostic error. For molecular pathology, preanalytical failure modes are specific and well-characterized. A specimen that arrives degraded produces a false-negative result indistinguishable from true absence. A specimen contaminated with another patient's tissue produces a false-positive or chimeric result. A specimen collected into the wrong preservative produces artifacts that mimic somatic variants. A specimen with inadequate tumor cellularity produces VAFs too low for reliable detection. Each failure is silent: the assay runs, produces data, and reports a result that is technically valid but clinically wrong.

### 15B.2 Ordering and test selection

The preanalytical chain begins with the test order. An order that specifies the wrong specimen type — FFPE block when a blood draw was needed, or plasma when a germline test was intended — produces an inevitable failure. An order that does not specify tumor type forces the laboratory to infer context from the requisition, which may be incomplete. An order that requests "comprehensive genomic profiling" on a specimen that cannot support it wastes resources and produces unhelpful data. Good ordering practices — clear indication, appropriate specimen type, adequate clinical history — are as important to result quality as any analytical step.

### 15B.3 Specimen collection and preservation

**FFPE tissue** is the dominant specimen for solid-tumor molecular testing. Formalin fixation cross-links nucleic acids, introduces C>T transitions at CpG sites, and fragments DNA; fixation time, fixative concentration, and decalcification all modulate the damage. Standardization efforts (e.g., fixation-time recommendations, use of molecular-grade fixatives) reduce but do not eliminate FFPE artifacts. Cold ischemia time — the interval between devascularization and fixation — affects RNA integrity and must be controlled for RNA-based assays.

**Fresh-frozen tissue** preserves nucleic-acid integrity better than FFPE but requires infrastructure and coordination. For assays sensitive to FFPE artifacts — some fusion detection methods, methylation analysis, certain long-read applications — fresh-frozen tissue may be preferable.

**Cytology specimens** (fine-needle aspirates, effusions, cerebrospinal fluid) are increasingly used for molecular testing. They present unique challenges: low cellularity, variable preservation, and the need to separate tumor cells from background inflammatory cells. Cell-block preparation improves nucleic-acid yield; liquid cytology specimens require specialized extraction protocols.

**Blood for liquid biopsy** requires specific collection tubes containing cell-free DNA stabilizers (e.g., Streck, Roche Cell-Free DNA BCT). Standard EDTA tubes permit leukocyte lysis and genomic-DNA contamination, diluting the ctDNA fraction and invalidating sensitive assays. Hemolysis releases intracellular DNA and must be minimized. Processing delays allow white-cell lysis and ctDNA degradation. Plasma must be separated from cells within the specified window and stored frozen if not processed immediately. Each step is a potential failure point that silently degrades the analyte.

### 15B.4 Specimen identification and tracking

Positive patient identification is the foundational safety requirement. Two-patient errors — specimens mislabeled, swapped, or contaminated — produce catastrophic diagnostic consequences. Molecular pathology laboratories must implement barcode-based identification, specimen reconciliation at receipt, and chain-of-custody documentation. For NGS, the risk is amplified: a single specimen mix-up in a multiplexed sequencing run can contaminate multiple samples simultaneously. Unique molecular identifiers (UMIs) help detect but cannot fully prevent cross-sample contamination; laboratory information systems and physical separation of pre- and post-PCR workflows are the primary defenses.

### 15B.5 Specimen adequacy assessment

The pathologist or laboratory must assess specimen adequacy before committing to an assay. Adequacy criteria include: presence of tumor cells in the expected quantity; absence of excessive necrosis or inflammation; sufficient tissue remaining after histologic sections are taken; and compatibility with the intended assay's sensitivity requirements. A 1 mm core of tumor with 50% cellularity may be adequate for IHC but inadequate for comprehensive NGS; the same core with 10% cellularity may be inadequate for both. Digital pathology tools can quantify tumor cellularity and guide macrodissection, improving both adequacy and purity.

### 15B.6 Handoff to analysis

Once a specimen passes adequacy assessment, it enters the analytical phase: nucleic-acid extraction, quantification, quality assessment (e.g., DIN for FFPE DNA, RIN for RNA), and library preparation. The preanalytical phase ends when the extracted nucleic acid meets the input requirements of the assay. Documenting each preanalytical step — collection time, fixation time, extraction yield, quality metrics — creates the audit trail necessary for error investigation and continuous improvement.

### 15B.7 Specimen transport, stability, and chain of custody

Between collection and receipt, specimens are in transit — a vulnerable period where temperature, time, and handling determine whether the analyte survives. FFPE blocks are stable at room temperature but can be damaged by heat, humidity, or physical trauma; slides and unstained sections require controlled storage. Fresh-frozen tissue must remain frozen; thawing even partially degrades nucleic acids. Blood tubes for liquid biopsy must be kept at specified temperatures; delays allow cell lysis and ctDNA degradation.

Chain-of-custody documentation tracks the specimen from collection to disposal: who collected it, when, in what container, under what conditions, who transported it, when it was received, and who processed it. Breaks in chain of custody — missing documentation, temperature excursions, delays — trigger investigation. For forensic or medico-legal specimens, chain of custody is a legal requirement; for clinical specimens, it is a quality requirement that enables error investigation.

Stability studies determine how long a specimen remains suitable for testing under specified conditions. A specimen that is stable for 72 hours at 4°C may not be stable for 72 hours at room temperature; a specimen that is stable for frozen storage may not be stable for freeze-thaw cycles. Laboratories must know the stability limits of their assays and reject specimens that exceed them. Rejecting a specimen is a quality decision, not a failure; accepting an unstable specimen produces unreliable results.

---

## 15C. ANALYTICAL QUALITY ASSURANCE

### 15C.1 Control materials and run acceptance

Every molecular assay requires controls that bracket the analytical range and detect failure. For PCR-based assays, positive and negative controls validate amplification and detection; for NGS, a positive control (known variant or reference material) validates the pipeline end-to-end, and a negative control (no-template or normal sample) detects contamination. Run acceptance criteria define the quality metrics that must be met before patient results are released: sequencing depth, on-target rate, uniformity, base quality, contamination estimates, and variant-calling concordance with expected results.

Control materials themselves are a subtle problem. Commercial reference materials (e.g., NIST Genome in a Bottle, Horizon Discovery HD standards, Seraseq mixes) provide characterized variants at known allele frequencies but may not represent the full complexity of clinical specimens. In-house controls — characterized patient samples or cell-line mixtures — complement commercial materials but require rigorous characterization and stability monitoring. The ideal control strategy uses multiple materials spanning the reportable range, refreshed regularly to prevent degradation.

### 15C.2 Verification versus validation

Verification demonstrates that an FDA-cleared or approved assay performs as claimed in the laboratory's hands; validation demonstrates that an LDT or modified assay meets its intended use. Both require documented evidence of analytical performance — accuracy, precision, sensitivity, specificity, reportable range — but validation additionally requires clinical-performance evidence where the assay makes clinical claims. A laboratory validating an NGS panel must establish not only that the pipeline calls known variants correctly but that the variant classifications and clinical interpretations are evidence-based. This is why comprehensive NGS panels, which function as multiple tests bundled into one assay, require particularly rigorous validation: each gene-disease-drug association is effectively a separate claim requiring separate evidence.

### 15C.3 Proficiency testing and external quality assessment

Proficiency testing (PT) and external quality assessment (EQA) are complementary but distinct. PT is a regulatory requirement under CLIA for certain analytes; EQA is a voluntary quality-improvement mechanism. PT challenges are administered by CMS-approved providers; EQA programs are administered by professional organizations (CAP, UK NEQAS, EMQN, and others). Both send unknown specimens to participating laboratories and compare returned results to the consensus or reference answer.

For molecular pathology, PT/EQA challenges include genotyping panels, fusion detection, MSI determination, and — increasingly — NGS-based variant detection. Performance below acceptable thresholds triggers investigation; repeated failures can result in sanctions. The value of PT/EQA extends beyond pass/fail: challenge results reveal systematic weaknesses (e.g., consistent failure on low-VAF variants, specific gene dropout, MSI algorithm drift) that internal QC may miss because internal controls are chosen for convenience rather than challenge.

Laboratories should participate in PT/EQA for every assay offered clinically, maintain records of performance, and document corrective actions for failures. PT is a floor, not a ceiling: a laboratory passing PT may still have poor performance on real-world specimens outside the challenge's scope.

### 15C.4 Internal quality control and quality indicators

Internal QC monitors every run for drift, contamination, and failure. Levey-Jennings charts track control values over time; Westgard rules define when a run is rejected; and trend analysis identifies gradual degradation before it causes failures. For NGS, QC metrics include sequencing yield, Q30 scores, on-target rate, uniformity, duplication rate, contamination estimates, and variant-calling concordance. Each metric has acceptance criteria; runs failing criteria are investigated before patient results are released.

Quality indicators extend beyond run acceptance to operational metrics: turnaround time, test-utilization rates, critical-value reporting, error rates, and customer satisfaction. CAP-accredited laboratories must track and report quality indicators and demonstrate corrective action when indicators degrade. These metrics are not bureaucratic overhead; they are the early-warning system for systemic problems.

### 15C.5 Personnel and competency

Molecular pathology requires personnel with specific qualifications: doctoral-level directors for high-complexity testing, technologists with appropriate certification and training, and bioinformaticians or molecular geneticists for NGS interpretation. Competency must be documented through initial assessment, ongoing training, and periodic re-evaluation. The rapid evolution of molecular pathology means that personnel must engage in continuing education; a technologist trained on one platform five years ago may not be competent on a current platform without retraining. Personnel records should document training, competency assessments, and continuing-education activities.

### 15C.6 The quality management system as a living system

The QMS is not a static document but a dynamic system of processes, responsibilities, and feedback loops. CAP accreditation requires documented procedures for every phase of testing, regular internal audits, management review, and corrective-action systems. The goal is not compliance for its own sake but a laboratory culture in which quality is continuously measured, improved, and sustained. For molecular pathology, where a single error can have profound clinical consequences, this culture is not optional — it is the foundation of trustworthy results.

### 15C.7 Root-cause analysis and corrective action

When a quality failure occurs — a PT failure, a QC trend violation, a specimen rejection, a discordant result — the laboratory must investigate systematically. Root-cause analysis identifies why the failure occurred, not just what happened. Common root causes in molecular pathology include: inadequate specimen quality, reagent lot changes, instrument drift, software updates, personnel error, and process gaps. Corrective action addresses the root cause; preventive action addresses the systemic weakness.

CAP-accredited laboratories must document investigations, root-cause analyses, corrective actions, and effectiveness checks. The documentation must demonstrate that the failure was understood, addressed, and prevented from recurring. A laboratory that repeatedly fails PT without effective corrective action faces sanctions; a laboratory that documents thorough investigations and improvements demonstrates quality culture.

For molecular pathology, root-cause analysis is complicated by the complexity of the testing process. A variant-calling error may result from alignment issues, caller parameters, annotation errors, or interpretation mistakes; a false-positive may result from contamination, artifact, or genuine biology. Investigating such errors requires expertise across the entire pipeline — from specimen to report — and often requires reanalysis with orthogonal methods.

### 15C.8 Laboratory information systems and data integrity

The laboratory information system (LIS) manages the flow of specimens, results, and reports. For molecular pathology, the LIS must track specimen identity, test orders, run status, result entry, and report delivery. Data integrity is critical: a transcription error in variant nomenclature, a swapped specimen identifier, or a lost report can have severe clinical consequences. LIS validation must ensure that the system accurately records and transmits data; LIS audits must verify data integrity over time.

For NGS, the LIS must integrate with the bioinformatics pipeline: sequencing data must be linked to the correct specimen; pipeline outputs must be imported accurately; and reports must be generated from validated templates. The interface between LIS and bioinformatics is a potential source of error; validation must test this interface explicitly. Data security is also critical: genomic data are sensitive health information; LIS access must be controlled, audited, and compliant with privacy regulations.

---

## 15D. NGS BIOINFORMATICS DEEP-DIVE: FROM READS TO REPORTS

### 15D.1 The pipeline architecture

An NGS bioinformatics pipeline transforms raw sequencing reads into a clinical report through a series of computational stages, each with specific algorithms, parameters, and failure modes. The canonical pipeline for tumor-normal paired sequencing is:

1. **Demultiplexing and quality control:** Convert raw instrument output (BCL files) to per-sample FASTQ files; assess read quality, adapter contamination, and sample identity.
2. **Alignment:** Map reads to a reference genome (typically GRCh38/hg38 for clinical work); generate BAM files.
3. **Duplicate marking:** Identify PCR duplicates; mark or remove them to avoid inflating variant allele frequencies.
4. **Indel realignment and base-quality recalibration:** Improve alignment accuracy around indels; recalibrate base qualities based on empirical error rates.
5. **Variant calling:** Detect single-nucleotide variants (SNVs), insertions/deletions (indels), copy-number alterations (CNAs), and structural variants (SVs) using specialized algorithms.
6. **Annotation and filtering:** Annotate variants with population frequency, predicted functional impact, and clinical significance; filter artifacts, germline variants, and low-quality calls.
7. **Interpretation:** Apply evidence frameworks (AMP/ASCO/CAP for somatic, ACMG/AMP for germline) to classify variants and generate clinical reports.

Each stage can introduce errors; each error can propagate downstream. A misaligned read in stage 2 produces a false variant in stage 5; a missed variant in stage 5 produces a false-negative report in stage 7. Pipeline validation must therefore test each stage, not just the end-to-end result.

### 15D.2 Alignment: the foundation

Alignment maps each sequencing read to its most likely position in the reference genome. For short-read sequencing (Illumina, Ion Torrent), the dominant aligner is BWA-MEM (or its successor BWA-MEM2), which uses a seed-and-extend strategy: it finds exact matches (seeds) via a suffix array or FM-index, then extends them with gapped alignment. Alternative aligners include Bowtie2 (faster but less accurate for complex regions), DRAGEN (Illumina's hardware-accelerated aligner), and Sentieon (commercial optimized tools). For long-read sequencing (PacBio, ONT), aligners like minimap2 handle the longer, error-prone reads differently, using minimizer-based seeding and adaptive banding.

Alignment quality affects every downstream step. Reads that map to multiple locations (repetitive regions, pseudogenes, paralogs) are ambiguous; aligners assign mapping quality scores (MAPQ) to reflect confidence. Low-MAPQ reads are typically filtered or down-weighted in variant calling. Reference-genome choice matters: GRCh38 is the current clinical standard, but some legacy data and databases use GRCh37/hg19; coordinate conversion (liftover) between builds introduces errors, particularly around indels and complex regions. Clinical laboratories should standardize on one reference build and validate all pipelines against it.

### 15D.3 Germline variant calling

Germline variant calling identifies inherited variants in patient DNA. The dominant tools are GATK HaplotypeCaller (for SNVs and small indels), DeepVariant (a deep-learning-based caller), and Strelka2 (for joint calling in trios or families). For clinical germline testing, the typical workflow is: alignment → base-quality recalibration → HaplotypeCaller → VQSR or CNN-based filtering → annotation → ACMG/AMP classification.

Germline calling is more mature than somatic calling because the biology is simpler: each cell has two alleles, variant frequencies cluster near 0%, 50%, or 100%, and population databases provide strong priors for filtering common polymorphisms. The challenges are specific: homopolymer regions (where indels are hard to call), copy-number variants (which require different algorithms), structural variants (which require specialized callers), and mosaicism (where variant frequency does not match expectation). Clinical germline pipelines must also handle the ACMG/AMP classification framework, which requires evidence from population frequency, functional prediction, segregation, de novo occurrence, and other sources.

### 15D.4 Somatic variant calling

Somatic variant calling is harder because tumor samples contain a mixture of tumor and normal cells, variant allele frequencies are typically low (5–50%), and the tumor genome is heterogeneous. The dominant tools are Mutect2 (GATK), Strelka2, VarScan2, and deep-learning-based callers like DeepSomatic and VarDict. Each has different strengths: Mutect2 is sensitive and widely used; Strelka2 is fast and accurate for indels; VarScan2 is simple and robust; deep-learning callers can achieve higher sensitivity at low VAF but require substantial training data.

Somatic calling requires a matched normal sample to distinguish tumor-derived variants from germline variants. Tumor-only calling is possible but requires sophisticated germline filtering using population databases (gnomAD, ExAC) and tumor-germline inference algorithms. Even with matched normal, artifacts remain: FFPE damage produces C>T transitions; sequencing errors produce low-VAF false positives; tumor heterogeneity produces subclonal variants that may be missed or misclassified. Somatic pipelines must implement stringent filtering: panel-of-normals, strand-bias filters, artifact databases (e.g., COSMIC's known artifacts, the ICGC/TCGA mutation artifact catalog), and VAF thresholds calibrated to tumor purity.

### 15D.5 Copy-number alteration calling

Copy-number calling detects gains and losses of genomic segments. For targeted panels, CNV calling is challenging because off-target reads provide limited coverage uniformity; algorithms like CNVkit, Sequenza, and FACETS estimate copy number from read-depth ratios normalized to a reference. For WES/WGS, segmentation algorithms like CBS (circular binary segmentation), GISTIC, and ASCAT provide more robust estimates. For targeted panels, CNV calling typically requires a matched normal or a robust panel-of-normals to distinguish true CNAs from coverage fluctuations.

CNV interpretation requires integration with SNV and SV data. A focal amplification of ERBB2 supports HER2-positive breast cancer; a broad gain of chromosome 7 may indicate EGFR amplification in glioma; a deletion of CDKN2A supports cell-cycle dysregulation. CNVs can also indicate tumor suppressor loss (e.g., PTEN deletion) or oncogene amplification (e.g., MYC amplification). The clinical significance of a CNV depends on the gene, the tumor type, and the amplitude — a low-level gain may be noise, while a high-level amplification is likely driver.

### 15D.6 MSI detection algorithms

NGS-based MSI detection analyzes microsatellite regions from sequencing data. The dominant algorithms include mSINGS, MSIsensor, MSIseq, and Variscan. These algorithms measure the length distribution of reads spanning microsatellite loci and compare it to expected distributions. mSINGS uses a statistical model to compare tumor and normal read-length distributions; MSIsensor calculates an instability score based on the number of loci showing length shifts; MSIseq uses a machine-learning classifier trained on known MSI-H and MSS samples.

NGS-MSI can be performed on targeted panels, exomes, or genomes. Targeted panels must include sufficient microsatellite coverage; WES provides broader coverage but may miss loci in poorly captured regions; WGS provides the most comprehensive coverage. NGS-MSI does not require matched normal tissue if the algorithm uses population baselines, but matched normal improves accuracy. The clinical validation of NGS-MSI against PCR-MSI is ongoing; most studies show high concordance for MSI-H but variable performance for MSI-L.

### 15D.7 Fusion and structural-variant calling

Fusion detection identifies chromosomal rearrangements that join two genes, producing chimeric transcripts or proteins. DNA-based fusion calling uses split-read and discordant-pair analysis: split reads span the breakpoint; discordant pairs map to distant or different chromosomes. Tools include LUMPY, DELLY, Manta, and GRIDSS. RNA-based fusion calling is more sensitive because fusion transcripts are expressed; tools include STAR-Fusion, Arriba, FusionCatcher, and ERICSCRIPT. RNA-seq is generally preferred for fusion detection because it directly observes the chimeric transcript and is less affected by intronic breakpoints.

Fusion calling is challenging because breakpoints can be complex (inversions, translocations, copy-number changes), some fusions have multiple partners, and low-expression fusions may be missed. Validation requires orthogonal confirmation — FISH, RT-PCR, or IHC — for clinically actionable fusions. False positives are common; many predicted fusions are artifacts of alignment or library preparation. Clinical fusion pipelines must implement stringent filtering and require confirmation for reportable results.

### 15D.8 Annotation and interpretation

Variant annotation attaches biological and clinical information to each called variant. Annotation databases include population frequency (gnomAD, ExAC), functional prediction (SIFT, PolyPhen, CADD, REVEL), cancer-specific databases (COSMIC, OncoKB, CIViC, ClinVar), and gene-disease-drug associations (OncoKB, CIViC, FDA labels, NCCN guidelines). Annotation tools include VEP (Ensembl Variant Effect Predictor), ANNOVAR, and custom pipelines that integrate multiple databases.

Interpretation applies evidence frameworks to classify variants. For somatic variants, AMP/ASCO/CAP tiers (Tier I: strong clinical significance; Tier II: potential significance; Tier III: uncertain; Tier IV: benign) guide reporting. For germline variants, ACMG/AMP criteria (pathogenic, likely pathogenic, uncertain significance, likely benign, benign) guide classification. The interpretation step is where bioinformatics meets clinical judgment: a variant may be technically called correctly but misclassified if the evidence is misapplied, or correctly classified but clinically irrelevant if the tumor type or clinical context is wrong.

### 15D.9 Pipeline validation and monitoring

Pipeline validation must demonstrate that each stage produces accurate results across the intended range of inputs. For variant calling, validation uses characterized reference materials (NIST Genome in a Bottle, Horizon Discovery standards, Seraseq mixes) with known variants at known allele frequencies. For CNV calling, validation uses cell-line mixtures with known copy-number profiles. For fusion calling, validation uses characterized fusion-positive cell lines or synthetic constructs. For MSI, validation uses characterized MSI-H and MSS samples.

Pipeline monitoring tracks performance over time. Metrics include variant-calling concordance with reference materials, sensitivity at low VAF, specificity (false-positive rate), and turnaround time. Drift — gradual degradation in performance due to software updates, reference-genome changes, or database updates — must be detected and corrected. Software updates require revalidation; database updates require re-annotation and re-interpretation of historical cases where clinically indicated.

### 15D.10 Unique molecular identifiers and error-corrected sequencing

The analytical sensitivity of NGS is limited not by sequencing chemistry alone but by the error rate of the platform. Illumina sequencing has a per-base error rate of roughly 0.1–1%; at a variant allele frequency of 0.1%, a true variant is present in only one of a thousand molecules, far below the platform's raw error rate. Unique molecular identifiers (UMIs) solve this problem by tagging each original DNA molecule with a random barcode before amplification. After sequencing, reads sharing a UMI are grouped into a consensus family; the consensus call suppresses random sequencing errors, reducing the effective error rate to ~10^-6 or lower. This enables reliable detection of variants at VAFs of 0.01–0.1% — the range required for liquid biopsy, MRD detection, and low-purity tumor specimens.

UMI-based error correction is not free. It reduces effective coverage because only reads within high-quality consensus families are retained; it complicates alignment because UMIs must be parsed and tracked; and it requires specialized callers (e.g., Mutect2 with UMI support, VarDict, LoFreq, fgbio pipelines) rather than standard germline or somatic callers. Clinical laboratories must validate UMI pipelines separately from non-UMI pipelines, because the error model, coverage requirements, and filtering thresholds differ substantially. A variant called by a UMI pipeline at 0.05% VAF is not equivalent to the same variant called by a non-UMI pipeline at 5% VAF; the confidence intervals and artifact profiles are different.

### 15D.11 Tumor purity estimation and its consequences

Tumor purity — the fraction of cells in a specimen that are malignant — is a hidden parameter in every somatic analysis. A variant at 50% VAF in a 100%-pure tumor is heterozygous; the same variant at 10% VAF in a 20%-pure tumor is also heterozygous in the tumor cells. Without knowing purity, VAF cannot be translated into clonality. Conversely, knowing purity enables more accurate interpretation: a variant at VAF equal to purity/2 is likely clonal heterozygous; a variant at VAF near purity is likely clonal homozygous or amplified; a variant at VAF much lower than expected is likely subclonal.

Several algorithms estimate tumor purity from sequencing data. ABSOLUTE uses copy-number and mutation data to infer purity and ploidy; PURPLE (part of the Hartwig pipeline) jointly estimates purity, ploidy, and allele-specific copy number; ichorCNA estimates tumor fraction from low-coverage cfDNA sequencing. For targeted panels, purity estimation is less accurate because off-target coverage is limited; matched-normal sequencing improves estimates by providing a clean baseline.

Purity affects every downstream analysis. Low-purity specimens reduce sensitivity for low-VAF variants; they compress the dynamic range of copy-number calls; they reduce MSI detection sensitivity; and they inflate apparent heterogeneity because subclonal variants become indistinguishable from noise. Pathology must estimate and report tumor cellularity; bioinformatics must incorporate purity estimates into variant filtering and interpretation. A report that does not specify tumor purity is incomplete.

### 15D.12 Reannotation, version control, and the living report

Variant classification is not static. A variant classified as a VUS today may be reclassified as pathogenic next year when new evidence emerges; a gene may be added to a panel; a drug approval may change a variant's actionability. Clinical laboratories must therefore maintain version control over annotation databases and interpretation guidelines, and must have a process for reannotating historical cases when classifications change.

Reannotation is computationally straightforward — re-run the annotation step with updated databases — but operationally complex. Which cases need reannotation? All cases? Only cases with VUS? Only cases from the last N years? Who reviews the reannotated results? How are clinicians notified of changed classifications? These are quality-management questions that require documented procedures. CAP-accredited laboratories are expected to have reannotation policies; the specific implementation varies.

Version control also applies to the pipeline itself. Software updates, reference-genome changes, and parameter changes can alter results for the same input. Laboratories must document pipeline versions, validate updates before clinical use, and maintain the ability to reproduce historical results. A result reported in 2023 should be reproducible in 2026; if it is not, the laboratory cannot defend its accuracy.

### 15D.13 The interface between bioinformatics and clinical judgment

The bioinformatics pipeline produces data; the pathologist produces interpretation. The interface between them is where clinical value is created or destroyed. A pipeline that calls variants correctly but annotates them with outdated databases produces misleading reports; a pipeline that filters too aggressively misses actionable variants; a pipeline that reports every VUS overwhelms clinicians. The pathologist's role is to ensure that the pipeline's output is clinically meaningful — that variants are classified correctly, that clinical significance is assessed in context, and that the report communicates what matters and what does not.

This requires bioinformatics expertise within the pathology department or close collaboration with a bioinformatics core. The pathologist must understand enough bioinformatics to evaluate pipeline performance, recognize artifacts, and question suspicious results. The bioinformatician must understand enough pathology to recognize clinically implausible findings and flag them for review. Neither can work effectively alone; the integration of computational and morphological expertise is the essence of modern molecular pathology.

---

## 15E. POSTANALYTICAL STANDARDS AND REPORTING

### 15E.1 Report structure and content

A molecular pathology report is a clinical document that must be complete, accurate, and interpretable. Minimum content includes: patient and specimen identifiers; specimen type and adequacy assessment; assay method and platform; coverage and quality metrics; variants detected with HGVS nomenclature, classification, and clinical significance; MSI status; TMB; HRD status if applicable; germline implications; limitations; and recommendations for additional testing or clinical trial enrollment.

The report should distinguish between actionable findings (variants with established clinical significance) and incidental findings (variants of uncertain significance or findings unrelated to the primary question). Incidental findings require careful handling: they may have clinical significance for the patient or their family, but they should not overwhelm the primary report. Genetic counseling referrals are appropriate for hereditary cancer-predisposition findings.

### 15E.2 Critical values and communication

Some molecular findings are clinically urgent: a germline BRCA1/2 pathogenic variant, a Lynch-syndrome diagnosis, or a highly actionable somatic variant may require immediate clinical action. Laboratories must define critical-value criteria and communication pathways; a report that sits unread for days may delay life-saving treatment. Turnaround time is a quality metric; for urgent cases, expedited processing and reporting may be appropriate.

### 15E.3 Result interpretation in context

Molecular results must be interpreted in clinical context. A variant of uncertain significance is not a diagnosis; a negative result is not a guarantee of absence; a positive result is not always actionable. The pathologist's role is to integrate molecular findings with morphology, IHC, clinical history, and imaging to produce a coherent interpretation. Discordant results — IHC-positive but NGS-negative, MSI-IHC-loss but PCR-MSS, ctDNA-positive but tissue-negative — require systematic resolution and honest communication of uncertainty.

### 15E.4 Documentation and audit trail

Every step of the testing process must be documented: specimen receipt, adequacy assessment, extraction, library preparation, sequencing, bioinformatics, interpretation, and reporting. Documentation enables error investigation, quality improvement, and regulatory audit. For NGS, documentation includes pipeline versions, parameters, reference-genome build, database versions, and quality metrics. Without this audit trail, a result cannot be reproduced or defended.

### 15E.5 Continuous improvement and emerging challenges

Molecular pathology is evolving rapidly. New assays, new biomarkers, new regulatory frameworks, and new computational methods continuously expand the field. Laboratories must maintain a culture of continuous improvement: monitoring quality indicators, participating in PT/EQA, staying current with guidelines, and adapting processes as evidence evolves. The pathologist's role is not just to produce results but to ensure that results are produced reliably, interpreted accurately, and communicated appropriately — the foundation of trustworthy molecular medicine.

### 15E.6 Critical-value communication and urgent reporting

Some molecular findings require immediate clinical action. A germline BRCA1/2 pathogenic variant may trigger surgical decisions; a Lynch-syndrome diagnosis may trigger surveillance protocols; a highly actionable somatic variant may trigger targeted therapy; and a critical pharmacogenomic variant may prevent a fatal adverse drug reaction. Laboratories must define critical-value criteria and communication pathways, and must verify that critical results are received and acknowledged by the ordering clinician.

Critical-value reporting is a patient-safety requirement, not a courtesy. A report that documents a critical finding but does not confirm clinician notification is incomplete; a critical finding that sits unread for days may delay life-saving treatment. Laboratories should track critical-value reporting metrics, investigate failures, and implement redundant communication pathways (e.g., phone calls, secure messaging, escalation protocols) to ensure timely notification.

The same rigor applies to non-critical but clinically significant findings. A report that identifies a variant of uncertain significance, a low-level MRD signal, or a borderline biomarker result requires nuanced communication: what was found, what it means, what it does not mean, and what follow-up is recommended. The pathologist's communication is as important as the assay's analytical performance; a perfectly accurate result communicated poorly is a clinical failure.

---

## 15F. SYNTHESIS AND FORWARD LINKS

### 15F.1 The quality-assurance framework

Quality assurance in molecular pathology is a system, not a checklist. It encompasses regulatory compliance (CLIA/CAP/IVDR), preanalytical controls (specimen handling and identification), analytical controls (assay validation and run acceptance), postanalytical controls (reporting and interpretation), and continuous improvement (PT/EQA, quality indicators, personnel competency). Each component depends on the others; a failure in one compromises the whole.

### 15F.2 The bioinformatics pipeline as a clinical instrument

The NGS bioinformatics pipeline is not merely software; it is a clinical instrument that must be validated, monitored, and maintained like any other diagnostic tool. Each algorithm — aligner, variant caller, CNV caller, fusion caller, MSI detector — has specific strengths, limitations, and failure modes. Pipeline validation must test each stage; pipeline monitoring must detect drift; and pipeline updates require revalidation. The bioinformatician is as essential to molecular pathology as the technologist or pathologist.

### 15F.3 The integration of science and regulation

The deepest lesson of Part 007 is that molecular pathology is both a science and a regulated discipline. The science — the biology of disease, the chemistry of nucleic acids, the mathematics of variant calling — determines what is possible. The regulation — CLIA, CAP, FDA, IVDR — determines what is permissible and how it must be documented. Quality assurance is the bridge between them: it ensures that the science is applied reliably, the regulation is satisfied completely, and the results are clinically trustworthy.

Part 008 will extend this foundation into the frontier of molecular pathology: fragmentomics and methylation-based liquid biopsy, the clinical trial landscape for MRD-guided therapy, single-cell and spatial omics, and AI foundation models — the emerging technologies that will shape the next decade of the discipline.

---

### CLOSING NOTE ON PART 007

This installment deepens the domain's quality-assurance and bioinformatics coverage, adding approximately 7,000 words to the treatise. It establishes the regulatory architecture (CLIA/CAP/FDA/IVDR), preanalytical and analytical quality controls, proficiency testing and EQA, and the complete NGS bioinformatics pipeline from reads to reports. Together with Parts 005–006, it provides the technical and quality foundation for the domain's remaining chapters on liquid biopsy, MRD, emerging omics, and clinical implementation.
