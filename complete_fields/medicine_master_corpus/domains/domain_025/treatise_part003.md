---
title: "DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_025/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 25 of 100
status: "IN PROGRESS — Part 003 (Deepening Pass: Molecular Techniques)"
---
# DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY

## Treatise on the Molecular Diagnosis of Disease and the Translation of Molecular Knowledge to Clinical Care

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 25 of 100
**Status:** IN PROGRESS — Part 003 (Deepening Pass: Molecular Techniques)

---

### INTRODUCTION TO PART 003

Parts 001 and 002 established the domain's framework: the principles of molecular pathology, the major assay families, the translational pipeline, and the clinical context in which molecular results are generated and used. This installment deepens the technical core. Chapter 9 (next-generation sequencing) receives its fullest treatment yet, decomposed into the platform physics that determine what each technology can and cannot see; Chapter 4 (immunohistochemistry) is extended into a practical atlas of marker selection for tumor diagnosis; Chapter 11 (molecular classification) is expanded into a structured taxonomy of how molecular data reorganize tumor nosology; and Chapter 10 (liquid biopsy) is dissected into its four principal analyte classes with their distinct biologies and failure modes. The organizing principle throughout is *fitness for purpose*: a molecular assay is defined not by its sophistication but by the clinical question it can answer — and every technique section is framed by the questions it can and cannot resolve.

---

### 9B. NEXT-GENERATION SEQUENCING: PLATFORMS, ARCHITECTURE, AND CLINICAL TRADE-OFFS

#### 9B.1 Sequencing chemistry: what NGS actually measures

All NGS platforms share one logical architecture: (1) library preparation converts nucleic acid into a clonally amplified, adapter-tagged fragment population; (2) sequencing chemistry generates base calls through massively parallel amplification or single-molecule detection; (3) base calling converts raw signal into nucleotide sequences; (4) secondary analysis aligns reads to a reference genome or transcriptome and calls variants. Platforms differ at every step, and the differences compound.

**Library preparation** is the most underappreciated determinant of assay behavior. DNA fragmentation method (enzymatic vs. mechanical shearing), end-repair and adapter ligation chemistry, unique molecular identifier (UMI) incorporation, and PCR amplification strategy all shape the error profile and effective coverage distribution. UMIs — short random barcodes ligated to each original molecule — are the critical innovation enabling error correction: by collapsing reads sharing a UMI into a consensus, PCR and sequencing errors are distinguished from true low-frequency variants. Tumor-only assays in FFPE tissue essentially require UMI-based error suppression because formalin fixation introduces deamination artifacts (especially C>T transitions) at rates comparable to true low-VAF mutations.

**Amplification bias** is the second structural limitation. PCR preferentially amplifies GC-balanced, shorter fragments; GC-extreme regions and long inserts are underrepresented. Coverage uniformity — measured as the percentage of target bases covered at ≥20× or ≥100× — is therefore more informative than mean depth. A 500× mean-depth assay with poor uniformity may leave clinically critical exons at 8×, below the detection threshold for heterozygous variants.

#### 9B.2 Short-read sequencing platforms

The dominant clinical platform family is short-read Illumina sequencing-by-synthesis: fragments of 100–300 bp are bridge-amplified into dense clusters on a flow cell, and reversible-terminator chemistry reads bases one cycle at a time. Illumina's MiSeq, NextSeq, and NovaSeq instruments span the throughput range from single-sample panels (MiSeq, ~1–15 Gb/run) to population-scale WGS (NovaSeq, ~6 Tb/run). Clinical pathology laboratories most often deploy MiSeq or NextSeq-class instruments for panel testing.

Illumina chemistry characteristics relevant to pathology:
- **Read length**: 2×150 bp paired-end is the clinical standard; longer reads (2×250) improve indel calling and RNA-seq fusion detection but reduce cluster density and increase cost.
- **Error rate**: ~0.1–1% per base after quality filtering, with systematic errors at homopolymers and specific sequence contexts (e.g., G>T transversions in NovaSeq chemistry v1.5).
- **Indel accuracy**: excellent for small indels; the dominant mode for detecting frameshifts and splice-site mutations.
- **Structural variant detection**: poor for balanced rearrangements, inversions, and copy-number breakpoints — the read length is too short to span most breakpoints, and discordant-pair/split-read inference is probabilistic.
- **Phasing**: limited to ~300–500 bp within a fragment; distant variants cannot be phased directly, which matters for interpreting compound heterozygosity in germline testing.

The competing short-read chemistry is Ion Torrent (Thermo Fisher), which detects pH changes during nucleotide incorporation. Ion Torrent offers fast run times (~4 hours for a 400-base-read run) and simple workflows but suffers characteristic homopolymer errors (indels in poly-A/T/G/C runs) that require specialized variant callers, and its market share in clinical oncology has declined relative to Illumina.

#### 9B.3 Long-read sequencing: Oxford Nanopore and PacBio

Long-read sequencing is the genuinely new capability class. Two commercial technologies dominate:

**Oxford Nanopore (ONT)** threads single DNA or RNA molecules through protein nanopores; ionic current disruptions identify bases in real time. Read lengths routinely exceed 10 kb and can reach megabases for high-molecular-weight DNA. ONT advantages for pathology: (a) direct detection of structural variants — gene fusions, inversions, complex rearrangements — by spanning entire breakpoints in single reads; (b) direct RNA sequencing, preserving base modifications (m6A, pseudouridine) and full-length isoform information; (c) real-time analysis enabling adaptive sampling (enrich targets computationally during the run); (d) portable MinION devices for point-of-care or field deployment. Limitations: higher per-base error rates (~1–5% for older chemistries, improving with R10.4.1+ pores to ~1%), throughput per flow cell lower than Illumina NovaSeq for population scale, and variant calling requires specialized tools. ONT has been clinically deployed for fusion detection (e.g., *BCR-ABL1*, *KMT2A*-rearranged leukemias) and for rapid germline diagnosis.

**PacBio (Pacific Biosciences)** uses zero-mode waveguides with phospholinked nucleotides observed in real time — the basis of HiFi sequencing. HiFi reads are typically 10–25 kb with accuracy >99.9% (Q30+), combining long-read contiguity with short-read accuracy. For clinical applications requiring both structural variant resolution and single-nucleotide precision — complex germline diagnosis, repeat-expansion disorders, fusion characterization — HiFi is currently the gold standard where budget permits. PacBio's Revio platform has made HiFi throughput competitive with mid-range Illumina.

Clinical positioning: long-read sequencing is not replacing short-read panels for routine oncology — cost, throughput, and validated pipeline maturity still favor Illumina. But for specific questions — *which* fusion partner, *what* complex rearrangement, *is* there a repeat expansion, *what* methylation pattern — long-read is the only technology that answers directly.

#### 9B.4 Targeted panels vs. exome vs. genome

The clinical assay-design decision tree begins with scope of interrogation:

**Targeted gene panels** (typically 20–500 genes) are the workhorse of molecular oncology. Design elements: hybridization capture (biotinylated RNA probes pull down target regions — flexible, high specificity, requires more input DNA) vs. amplicon-based panels (multiplex PCR — fast, low input, but limited to smaller panels and prone to amplification artifacts). Panel content is determined by genes with established or emerging therapeutic relevance; panels are versioned and updated as the actionable landscape evolves. Key advantages: deep coverage (500–2000×) enabling low-VAF detection in heterogeneous or low-tumor-content specimens; fast turnaround (3–7 days); lower cost; simpler interpretation; high sensitivity for the variants the panel was designed to find. The critical limitation is *panel scope*: a variant in a gene not on the panel is invisible, and "negative" results must be interpreted as "no variant in the interrogated regions."

**Whole-exome sequencing (WES)** interrogates all protein-coding regions (~1–2% of the genome, ~30–60 Mb). It requires substantially more input DNA, delivers lower effective depth per base (~100–200× typical), and generates a larger interpretive burden — thousands of variants of uncertain significance per exome. In oncology, tumor-normal WES is used for research cohorts, rare tumor characterization, and cases where panel testing is exhausted; it is increasingly adopted for pediatric and rare cancers where the actionable fraction is diffuse. Tumor-only WES is problematic: without matched normal, germline variants contaminate the somatic call set.

**Whole-genome sequencing (WGS)** interrogates the entire genome including non-coding regions — regulatory elements, structural variants, repeat expansions, and regions of unknown function. Clinical WGS is standard for rare disease diagnosis (where ~10–20% of diagnoses come from non-coding or structural findings invisible to exome) and is emerging in oncology for cases requiring complete structural variant detection. Cost has fallen to the point where clinical WGS (~$1,000–3,000) is feasible, but interpretation remains the bottleneck — a WGS run produces tens of thousands of variants requiring triage.

**RNA sequencing (RNA-seq)** deserves separate treatment because it answers a different question: not *what is the DNA* but *what is being transcribed*. In oncology, RNA-seq detects gene fusions (the dominant application — fusions are often invisible or ambiguous on DNA panels because breakpoints fall in introns), quantifies expression (supporting IHC-equivalent assessment and pathway activity inference), detects splice-site mutations, and identifies gene-expression signatures (e.g., Oncotype DX-type prognostic signatures, though those use targeted qPCR/nCounter rather than full RNA-seq). Targeted RNA panels (e.g., Archer FusionPlex, FoundationOne Heme RNA) offer fusion-focused interrogation with lower cost than whole-transcriptome RNA-seq. FFPE RNA is degraded (DV200 metric — percentage of fragments >200 nt — gates usability; DV200 >50% is the common threshold), which limits fusion detection sensitivity in older blocks but does not eliminate it.

#### 9B.5 The tumor-normal vs. tumor-only decision

Sequencing a tumor without matched normal tissue is operationally simpler (one specimen, no extra cost, faster) but interpretively harder: germline variants — which are common, benign, and clinically meaningful in their own right — appear in the variant list indistinguishable from somatic mutations without allele-frequency and database filtering. Tumor-normal sequencing (matched blood, saliva, or adjacent tissue) cleanly separates somatic from germline, enabling accurate VAF interpretation, MSI calling, and CNV analysis. Modern tumor-only pipelines use sophisticated germline filtering (population allele frequency databases, ClinVar, predicted deleteriousness) and flag likely-germline variants (VAF ~50% for SNVs, ~100% for LOH-consistent calls) for confirmatory germline testing. The practical compromise in many labs: tumor-only panel first; reflex to germline confirmation for variants in cancer-predisposition genes (BRCA1/2, Lynch genes, TP53, etc.) meeting VAF and pathogenicity criteria.

#### 9B.6 Assay performance characteristics

Analytical validation establishes limits that drive clinical interpretation:

- **Limit of detection (LoD)**: the lowest variant allele fraction reliably detected. For solid-tumor panels with UMI error correction, LoD is typically 1–5% VAF for SNVs; for hotspot amplicon assays without UMIs, ~5–10%; for fusion detection, depends on expression level.
- **Limit of blank (LoB)**: the highest signal in known-negative samples — defines the noise floor. FFPE deamination can elevate apparent VAF for C>T changes at specific sequence contexts.
- **Input requirements**: FFPE DNA yields are variable; tumor content (percentage of neoplastic cells) must be estimated histologically and is the dominant determinant of effective sensitivity. A specimen with 20% tumor cellularity and 500× mean depth has effective mutant-allele coverage of ~100× — adequate for clonal heterozygous variants (VAF ~50% of tumor fraction = 10% overall) but marginal for subclonal variants.
- **Coverage uniformity and on-target rate**: determine whether every clinically relevant base is interrogated at sufficient depth.

#### 9B.7 Platform selection summary

| Question | Preferred platform |
|----------|-------------------|
| Hotspot mutations in known genes (EGFR, KRAS, BRAF) | Targeted DNA panel or allele-specific PCR |
| Gene fusions in solid tumors | RNA-based fusion panel or targeted DNA panel with intronic coverage |
| Gene fusions in leukemia/lymphoma | Targeted DNA panel (breakpoints clustered) or RNA panel |
| Unknown/novel variants, rare cancers | Tumor-normal WES or WGS |
| Structural variants, complex rearrangements | Long-read sequencing (ONT/PacBio HiFi) |
| Repeat expansions, methylation, isoforms | Long-read or targeted long-read assay |
| MRD (ultra-low VAF) | Tumor-informed UMI panel or bespoke digital assay |
| FFPE degraded RNA | DNA panel preferred; RNA if DV200 adequate |

---

### 9C. THE BIOINFORMATICS PIPELINE: FROM READS TO REPORT

#### 9C.1 Pipeline stages

A clinical NGS bioinformatics pipeline transforms raw sequencing output into a curated variant list. The canonical stages:

**Stage 1 — Demultiplexing and quality control.** Reads are assigned to samples by index/barcode; per-sample metrics (total reads, Q30 rate, duplication rate, on-target rate, mean depth, coverage uniformity, insert size) are computed. Samples failing QC thresholds are flagged before variant calling — a low-depth or low-uniformity sample produces unreliable negative results.

**Stage 2 — Alignment/mapping.** Reads are mapped to a reference genome (GRCh38 for DNA; transcriptome or genome-plus-annotation for RNA). BWA-MEM2 (or DRAGEN, a hardware-accelerated aligner common in clinical labs) is the standard for DNA. Alignment produces BAM files — sorted, indexed read alignments with quality scores.

**Stage 3 — Preprocessing.** Duplicate reads (arising from PCR amplification of the same original molecule) are marked or removed; base quality recalibration (BQSR) corrects systematic quality-score biases; local realignment around indels reduces false-positive indel calls in homopolymer regions.

**Stage 4 — Variant calling.** This is the analytical heart. For DNA panels, callers like Mutect2 (GATK), VarScan, or Strelka2 identify SNVs and small indels by comparing tumor reads against the reference (tumor-only) or matched normal (tumor-normal) at each position. Key parameters: minimum depth, minimum variant-supporting reads, strand bias filters, and population-frequency filters. For CNV, tools like CNVkit or GATK gCNV estimate copy-number ratios across targets relative to reference or pooled-normal baselines. For MSI, MSIsensor or mSINGS-type algorithms count unstable microsatellite loci. For fusions, tools like Manta, LUMPY, or RNA-based callers (STAR-Fusion, Arriba, FusionCatcher) detect discordant pairs and split reads at breakpoints.

**Stage 5 — Annotation.** Each candidate variant is annotated with: gene and transcript consequence (missense, nonsense, frameshift, splice-site, in-frame indel, synonymous); predicted protein effect; population allele frequency (gnomAD, ExAC, 1000 Genomes); clinical significance databases (ClinVar, OncoKB, CIViC, COSMIC); conservation scores; in-silico predictors (SIFT, PolyPhen, CADD, REVEL); and cancer-specific knowledge (COSMIC mutational signatures, known hotspots). Annotation databases are versioned — a variant classified pathogenic in 2023 may be reclassified by 2026, which is why clinical reports must carry database versions and reanalysis policies.

**Stage 6 — Filtering and prioritization.** Raw callers produce hundreds to thousands of candidates. Filtering layers: (a) technical filters (depth, VAF, strand bias, mapping quality, read-position bias); (b) population filters (remove variants with population AF above threshold — typically >1% for somatic contexts, though cancer-predisposition genes use lower thresholds); (c) consequence filters (prioritize protein-altering variants; synonymous variants require splice-context analysis); (d) database filters (prioritize known pathogenic/likely pathogenic, known oncogenic, and hotspot variants); (e) tumor-type filters (gene-disease validity — a *TP53* mutation means something different in ovarian vs. lung cancer). The output is a curated list of typically 1–30 variants requiring interpretation.

**Stage 7 — Interpretation and classification.** Each retained variant receives a clinical classification — the subject of §9C.3.

**Stage 8 — Report generation.** The final report synthesizes variants into clinical language: gene, variant (HGVS nomenclature), VAF, zygosity, classification, therapeutic implication, prognostic implication, and germline suspicion flag. Reporting standards (AMP/ASCO/CAP guidelines, AMP/ASCO/CAP somatic variant interpretation) define tier structures: Tier I (variants of strong clinical significance — FDA-approved therapy or professional guideline), Tier II (potential clinical significance — clinical trial eligibility or emerging evidence), Tier III (unknown significance — insufficient evidence), Tier IV (benign/likely benign — should generally not be reported for somatic contexts).

#### 9C.2 Error correction and low-frequency detection

UMI-based error correction deserves detailed treatment because it defines the sensitivity frontier. Each original DNA molecule receives a random UMI during library prep; after sequencing, reads sharing a UMI are consensus-called, and variants present in only a fraction of reads within a UMI family are treated as errors. This suppresses both PCR errors (introduced during amplification) and sequencing errors. The residual error rate after UMI correction can approach 10^-6, enabling detection of variants at VAF ~0.1% in optimal conditions — the foundation of ctDNA-MRD assays.

Duplex sequencing goes further: UMIs tag both strands of the original molecule, and only variants confirmed on both strands are called — achieving error rates ~10^-8 but requiring substantially more input and depth. For tissue-based oncology, single-strand UMI correction is the practical standard; duplex is reserved for ultra-low-VAF applications like MRD and CHIP detection.

FFPE-specific artifacts require additional handling: formalin fixation causes cytosine deamination (C>T at CpG and other contexts), which can mimic true mutations — particularly at low VAF. Mitigations include: damage-aware base callers, restriction of low-VAF C>T calls at FFPE-characteristic contexts, comparison against artifact databases (e.g., the FFPE artifact catalog), and preference for DNA from fresh/frozen tissue or blood when available. The C>T artifact problem is most severe in older blocks and in specimens with low tumor content.

#### 9C.3 ACMG/AMP variant classification

The American College of Medical Genetics and Genomics (ACMG) and Association for Molecular Pathology (AMP) published standards for sequence variant interpretation (Richards et al. 2015, updated 2023) that provide a formal framework for classifying germline variants. The framework combines evidence criteria across several domains:

**Pathogenic evidence (PVS, PS, PM, PP)** — very strong (e.g., null variant in a gene where loss-of-function is a known mechanism), strong (e.g., >5× increased odds of pathogenicity in case-control data; functional studies show damaging effect), moderate (e.g., located in a mutational hotspot; absent from population databases at significant frequency), supporting (e.g., computational predictions agree; phenotype consistent).

**Benign evidence (BA, BS, BP, BP)** — stand-alone (e.g., allele frequency >5% in a dominant disorder gene), strong (e.g., well-established functional studies show no impact), supporting (e.g., computational predictions suggest benign; observed in unaffected individuals).

**Combination rules** classify variants: Pathogenic (≥1 very strong + ≥1 strong, or ≥2 strong, or 1 strong + ≥3 moderate, etc.); Likely pathogenic; Uncertain significance (VUS — the default when evidence is insufficient or conflicting); Likely benign; Benign. The 2023 update refined rules for splice variants, in-frame indels, and low-penetrance/risk alleles, and added sequence variant interpretation for CNVs.

For **somatic variants**, the AMP/ASCO/CAP guidelines define a parallel but distinct framework emphasizing therapeutic and prognostic actionability rather than disease causation. A somatic *KRAS* G12C mutation in colorectal cancer is Tier I (resistance to anti-EGFR therapy) even though it is not "pathogenic" in the ACMG germline sense; a somatic *TP53* R175H is Tier II (prognostic, trial eligibility) rather than Tier I despite being a canonical oncogene. The classification is cancer-type-specific: the same variant can be Tier I in one tumor type and Tier III in another.

#### 9C.4 Germline vs. somatic interpretation pitfalls

Several interpretation pitfalls recur in clinical practice:

- **VUS management**: a VUS is not a negative result and not a positive result — it is unresolved. VUS in cancer-predisposition genes trigger cascade-testing dilemmas; clinical guidance (e.g., ENIGMA for BRCA, InSiGHT for Lynch genes) recommends treating VUS as negative for clinical management while pursuing reclassification.
- **Incidental findings**: tumor-only sequencing surfaces germline variants incidentally. ACMG recommends reporting pathogenic/likely pathogenic variants in a defined set of medically actionable genes (the ACMG SF v3.2 list — ~80 genes including BRCA1/2, Lynch genes, TP53, etc.) even when not the testing indication, with appropriate genetic counseling referral.
- **Mosaicism and clonal hematopoiesis (CHIP)**: low-VAF variants in blood-derived "normal" samples may represent CHIP rather than germline or tumor — a critical distinction in tumor-only sequencing where blood is the normal comparator. DNMT3A, TET2, ASXL1, and TP53 CHIP variants at VAF 2–20% are common in older patients and can contaminate variant interpretation.
- **Tumor heterogeneity**: a single biopsy samples one spatial location; subclonal variants may be missed entirely. Multi-region sequencing studies show that 20–40% of driver mutations are subclonal, and the clinically relevant resistant clone may reside in an unsampled region.

#### 9C.5 RNA-seq bioinformatics

RNA-seq pipelines differ structurally from DNA pipelines. Reads are aligned to a transcriptome reference (STAR, HISAT2) or genome-plus-annotation; expression is quantified (featureCounts, Salmon for pseudoalignment); fusions are called by split-read and discordant-pair evidence (STAR-Fusion, Arriba, FusionCatcher, Manta+RNA); and splice junctions are identified de novo (rMATS, MAJIQ). Fusion calling benefits from UMI-based targeted panels where available. The key quality metric for FFPE RNA is DV200; degradation fragments reads toward the 3' end of transcripts, which can bias fusion detection if the breakpoint is 5' of the degradation point.

#### 9C.6 Reporting and data governance

Clinical reports must be interpretable, traceable, and actionable. Standard elements: specimen and tumor content; assay platform and validated gene list; variants with classification and evidence; genes with adequate coverage but no reportable variants (the "negative" scope); limitations (regions not covered, low tumor content, RNA degradation); and interpretive comments linking findings to clinical implications. Laboratory-developed tests (LDTs) vs. FDA-cleared companion diagnostics carry different regulatory obligations but similar interpretive standards. Data retention policies, variant reanalysis triggers (new evidence, new therapies), and patient re-contact procedures are increasingly formalized as genomic data accumulate.

---

### 9D. IMMUNOHISTOCHEMISTRY: MARKER SELECTION FOR TUMOR DIAGNOSIS

#### 9D.1 The logic of marker panels

Immunohistochemistry answers a different question than sequencing: not *what is the genotype* but *what is the expressed phenotype*. For tumor diagnosis, IHC markers are selected to discriminate between entities in the differential diagnosis — the panel is designed around the specific diagnostic uncertainty. A poorly differentiated carcinoma of unknown primary requires a broad screening panel; a suspected lymphoma requires lineage and subtype markers; a suspected sarcoma requires a different vocabulary entirely. Marker selection is therefore problem-directed, not comprehensive.

#### 9D.2 Carcinoma of unknown primary: the screening panel

The first-line IHC panel for metastatic carcinoma of unknown primary establishes broad lineage and tissue-of-origin signals:

| Marker | Positive in | Negative/interpretation |
|--------|-------------|------------------------|
| **CK7** | Lung, breast, ovarian, pancreatic, cholangiocarcinoma, upper GI | GI colon typically CK7−/CK20+ |
| **CK20** | Colorectal, gastric (variable), Merkel cell | Most non-GI adenocarcinomas CK20− |
| **CK7+/CK20−** | Lung, breast, ovarian, pancreatic, thyroid | Suggests non-colorectal origin |
| **CK7−/CK20+** | Colorectal (classic), Merkel cell | Strong colorectal signal |
| **CK7+/CK20+** | Gastric, pancreatobiliary, some ovarian | Overlapping profile |
| **TTF-1 (NKX2-1)** | Lung adenocarcinoma (~75–80%), thyroid | Nuclear staining; also in small-cell lung |
| **Napsin A** | Lung adenocarcinoma (~80%), renal, ovarian | Cytoplasmic; complements TTF-1 |
| **p63 / p40** | Squamous cell carcinoma (lung, H&N, esophageal, cervical) | Nuclear; distinguishes squamous from adeno |
| **ER (estrogen receptor)** | Breast, endometrial, ovarian (mucinous) | Nuclear; hormone-driven tumors |
| **PR (progesterone receptor)** | Breast (co-expressed with ER) | Often lost in high-grade tumors |
| **GATA3** | Breast, urothelial | Nuclear transcription factor |
| **CDX2** | Intestinal differentiation (colorectal, gastric intestinal-type) | Nuclear; enteric marker |
| **SATB2** | Colorectal (lower GI) | Nuclear; colorectal-specific |
| **PAX8** | Thyroid, renal, Müllerian (ovarian/endometrial), thymic | Nuclear; broad gynecologic/renal |
| **WT1** | Ovarian serous carcinoma, mesothelioma | Nuclear |
| **Calretinin / WT1 / D2-40** | Mesothelioma | Mesothelial markers |
| **MOC-31 / BerEP4 / B72.3** | Adenocarcinoma (epithelial) | Distinguish carcinoma from mesothelioma |

The CK7/CK20 dichotomy is the foundational screening axis: CK7+/CK20− points to lung/breast/ovarian/pancreatic; CK7−/CK20+ points to colorectal/Merkel; CK7+/CK20+ suggests gastric/pancreatobiliary/ovarian-mucinous; CK7−/CK20− requires the second-tier panel. TTF-1 and napsin A refine the lung adenocarcinoma call; p40 confirms squamous differentiation; ER/PR/GATA3 establish breast origin; PAX8 establishes Müllerian or renal/thyroid; SATB2/CDX2 confirm intestinal. No single marker is definitive — panels are interpreted in combination, and ~5–10% of carcinomas of unknown primary remain unclassified after IHC alone, prompting molecular profiling (which may identify tissue-of-origin signatures via methylation or expression).

#### 9D.3 Lung cancer markers

Lung tumor IHC has diagnostic and predictive dimensions. **TTF-1** and **napsin A** confirm adenocarcinoma lineage (TTF-1+/napsin A+ is the classic profile; discordance occurs — TTF-1−/napsin A+ or vice versa — requiring correlation with morphology). **p40** (ΔNp63) confirms squamous differentiation; p63 without p40 is less specific. **Chromogranin, synaptophysin, CD56, INSM1** establish neuroendocrine differentiation for small-cell and carcinoid tumors. Predictive IHC: **PD-L1** (22C3, 28-8, SP263 clones) quantifies immune-checkpoint expression for pembrolizumab/nivolumab eligibility — tumor proportion score (TPS) thresholds of ≥1%, ≥50% define different indications; **ALK** IHC (D5F3 clone) screens for ALK rearrangement before FISH/NGS confirmation; **ROS1** IHC is investigational. Napsin A also has prognostic associations.

#### 9D.4 Breast cancer markers

Breast IHC is among the most clinically consequential marker sets in oncology:

- **ER and PR**: hormone-receptor status defines endocrine-therapy eligibility. ER is scored by Allred or H-score systems (proportion of positive nuclei × intensity); any nuclear staining ≥1% is technically positive, but clinical benefit concentrates at higher scores. PR is often co-expressed; PR loss with retained ER suggests growth-factor-driven dedifferentiation.
- **HER2 (ERBB2)**: scored by IHC (0, 1+, 2+, 3+ with complete membranous staining intensity and percentage criteria) and/or ISH (FISH/CISH for HER2:CEP17 ratio). IHC 3+ or ISH-amplified = HER2-positive, eligible for trastuzumab-family therapy. IHC 2+ is equivocal and reflexes to ISH. HER2-low (IHC 1+ or 2+/ISH-negative) is now a distinct category with trastuzumab-deruxtecan eligibility in metastatic breast cancer.
- **Ki-67**: proliferation index, prognostic and used in luminal tumor classification (luminal A vs. B in some guidelines).
- **GATA3, mammaglobin, GCDFP-15**: lineage confirmation in metastatic breast cancer of unknown primary.

The intrinsic molecular subtypes (luminal A, luminal B, HER2-enriched, basal-like/triple-negative) are approximated by ER/PR/HER2 IHC ± Ki-67, with full classification requiring expression profiling (PAM50) — IHC is the practical clinical surrogate.

#### 9D.5 Hematolymphoid markers: the lymphoma panel

Lymphoma diagnosis is the most IHC-intensive domain in surgical pathology. The screening panel establishes lineage and maturity:

| Marker | Identifies |
|--------|-----------|
| **CD45 (leukocyte common antigen)** | Pan-leukocyte; distinguishes hematolymphoid from carcinoma/sarcoma |
| **CD20** | B-cell lineage (mature B cells, most B-cell lymphomas) |
| **CD3** | T-cell lineage (pan-T) |
| **CD5** | T-cells + subset of B-cells (CLL/SLL, mantle cell lymphoma) |
| **CD10** | Germinal-center B cells, follicular lymphoma, Burkitt, some ALL |
| **BCL6** | Germinal-center B-cell origin (follicular lymphoma, DLBCL-GCB) |
| **BCL2** | Anti-apoptotic; follicular lymphoma (t(14;18)), some DLBCL |
| **CD23** | CLL/SLL, follicular dendritic cells |
| **Cyclin D1** | Mantle cell lymphoma (t(11;14) → CCND1 overexpression) |
| **SOX11** | Mantle cell lymphoma (nuclear; distinguishes from cyclin D1+ mimics) |
| **MUM1/IRF4** | Activated B-cell origin (ABC-DLBCL, plasma cells) |
| **CD30** | Reed-Sternberg cells (Hodgkin), anaplastic large-cell lymphoma, some DLBCL |
| **PAX5** | B-cell commitment (early B cells through mature B; lost in plasma cells) |
| **CD138** | Plasma cells (multiple myeloma, plasmacytoma) |
| **CD56** | NK cells, some plasma cell neoplasms, neuroendocrine tumors |
| **TdT** | Lymphoblastic lymphoma/leukemia (immature) |
| **Kappa/lambda light chains** | Clonality (light-chain restriction = monoclonal) |

Subtype classification proceeds hierarchically: CD45+ → CD20+ (B-cell) or CD3+ (T-cell/NK) → maturity markers (TdT for blasts, CD30 for activated) → germinal-center vs. post-germinal-center markers (CD10/BCL6 vs. MUM1) → disease-defining aberrations (cyclin D1 for mantle cell, CD5/CD23 for CLL, CD138/light-chain restriction for plasma cell). The 2016/2022 WHO classifications of lymphoid neoplasms integrate morphology, immunophenotype, genetics, and clinical features — IHC provides the immunophenotypic axis, FISH/NGS the genetic axis.

For **acute leukemia**, the flow-cytometry equivalent of IHC uses the same markers quantitatively; IHC on marrow or extramedullary tissue uses CD34, TdT, myeloperoxidase (MPO), lysozyme, CD117, and lineage markers to distinguish ALL from AML and mixed-phenotype acute leukemia (MPAL requires scoring >20% blasts positive for both myeloid and lymphoid markers by flow or IHC criteria).

#### 9D.6 Sarcoma and other tumor-type markers

Sarcoma diagnosis relies on a different marker vocabulary: **vimentin** (mesenchymal intermediate filament — nearly universal in sarcomas but nonspecific); **desmin** (muscle differentiation); **SMA (smooth muscle actin)** and **caldesmon** (smooth muscle/myofibroblastic); **CD34** (vascular, solitary fibrous tumor, dermatofibrosarcoma protuberans, Ewing sarcoma); **CD31, D2-40, ERG** (vascular/lymphatic/endothelial — angiosarcoma, Kaposi); **S100/SOX10** (neural crest — melanoma, MPNST, clear cell sarcoma); **DOG1** (GIST); **CD117 (c-KIT)** (GIST, some melanomas); **INI1/SMARCB1** (loss defines SMARCB1-deficient tumors — epithelioid sarcoma, malignant rhabdoid tumor, poorly differentiated chordoma); **H3K27me3** (loss in malignant peripheral nerve sheath tumor); **MDM2/CDK4** (amplification in well-differentiated liposarcoma, dedifferentiated liposarcoma — IHC surrogate for 12q amplification); **SATB2** (osseous/soft-tissue osteosarcoma differentiation); **pan-TRK** (NTRK fusion screening). Many sarcoma diagnoses require molecular confirmation (fusion detection by FISH/NGS, e.g., *SS18-SSX* in synovial sarcoma, *EWSR1-FLI1* in Ewing sarcoma) because morphology and IHC overlap substantially.

#### 9D.7 Marker validation and pitfalls

IHC markers require analytical validation: antibody clone selection (different clones have different sensitivity/specificity — e.g., multiple ER clones with different performance), antigen retrieval optimization (heat-induced epitoform unmasking conditions), detection system (polymer vs. biotin-based), and scoring standardization (inter-observer variability is substantial for semi-quantitative scores like HER2 2+ and PD-L1 TPS). Preanalytical variables — cold ischemia time, fixation duration (ASCO/CAP recommends 6–72 hours for ER/PR/HER2 testing), decalcification for bone specimens — can degrade antigenicity and produce false negatives. Internal controls (normal tissue elements on the same slide) verify assay performance per run. External quality assessment (CAP, UK NEQAS) monitors inter-laboratory concordance.

---

### 9E. MOLECULAR CLASSIFICATION SYSTEMS: THE NOSOLOGY OF GENOTYPE

#### 9E.1 The shift from morphology to integrated diagnosis

Tumor classification has historically been morphological — what the cells look like under the microscope. Molecular classification adds genotypic and transcriptomic dimensions, and the modern WHO classification (5th edition, 2022–2023) formally integrates morphology, immunophenotype, and molecular features into "integrated diagnoses." The practical consequence: two morphologically identical tumors may be different diseases (e.g., *IDH*-mutant vs. *IDH*-wildtype glioma are now separate entities with different prognosis and treatment); two morphologically distinct tumors may be the same disease (e.g., *NTRK*-fusion sarcomas regardless of histology).

#### 9E.2 CNS tumors: the paradigm case

The WHO Classification of Tumours of the Central Nervous System (5th edition, 2021) was the first WHO classification to make molecular features *defining* rather than merely supportive. Key reclassifications:

- ***IDH*-mutant astrocytoma**: diffuse astrocytic gliomas are now classified by *IDH* mutation status and *CDKN2A/B* deletion and *ATRX* mutation, graded 2–4 by molecular features rather than histology alone. *IDH*-wildtype diffuse astrocytic tumors with *EGFR* amplification, +7/−10, or *TERT* promoter mutation are now classified as glioblastoma regardless of histologic grade — a molecular diagnosis that overrides morphology.
- **Diffuse midline glioma, H3 K27-altered**: defined by *H3F3A* K27M mutation (or *HIST1H3B/C* K27M); diagnosis requires the mutation regardless of location or morphology. This replaced "DIPG" (diffuse intrinsic pontine glioma) — the molecular entity can occur outside the pons.
- **Glioma, circumscribed**: pilocytic astrocytoma now defined by *BRAF* fusion or *FGFR1* alteration + methylation class; other entities include *MYB*-altered, *MYBL1*-altered, and *MN1*-altered astrocytomas.
- **CNS tumor methylation classes**: genome-wide methylation profiling has become a diagnostic tool — the capper/Neuropathology classifier and similar platforms classify CNS tumors into ~100 methylation classes with >90% accuracy, resolving cases where morphology and IHC are ambiguous (e.g., distinguishing glioblastoma from CNS lymphoma, or identifying rare entities). Methylation classification is increasingly first-line for challenging CNS cases.

The CNS example demonstrates the full arc of molecular classification: a tumor type that was purely morphological ("astrocytoma, grade III") is now a genotype-phenotype matrix where *IDH*, *ATRX*, *TP53*, *CDKN2A/B*, *EGFR*, *TERT*, *H3* status, and methylation class jointly define the entity.

#### 9E.3 Sarcoma classification

Sarcoma classification illustrates the fusion-driven reorganization. Many sarcomas are defined by specific translocations: **synovial sarcoma** (*SS18-SSX1/2/4*); **Ewing sarcoma** (*EWSR1-FLI1/ERG* and Ewing-like sarcomas with *CIC-DUX4*, *BCOR-CCNB3*); **myxoid liposarcoma** (*FUS-DDIT3* or *EWSR1-DDIT3*); **clear cell sarcoma** (*EWSR1-ATF1*); **alveolar soft part sarcoma** (*ASPSCR1-TFE3*); **dermatofibrosarcoma protuberans** (*COL1A1-PDGFB*); **inflammatory myofibroblastic tumor** (*ALK*, *ROS1*, *RET*, *PDGFRB* fusions in ~50%); **desmoid-type fibromatosis** (*CTNNB1* exon 3 mutations or *APC* alterations). The WHO 5th edition soft-tissue and bone tumor classification integrates these molecular definitions; a morphologically nonspecific spindle-cell sarcoma with *SS18-SSX* is synovial sarcoma regardless of appearance. This has direct therapeutic consequences — NTRK-fusion sarcomas (any histology) are eligible for larotrectinib/entrectinib; *MDM2*-amplified liposarcomas have specific biology; *NTRK* and other fusion-driven sarcomas are increasingly treated by fusion-targeted therapy rather than histology-based chemotherapy.

#### 9E.4 Carcinoma classification

Carcinoma classification remains predominantly morphological + immunophenotypic, but molecular features are increasingly incorporated: lung adenocarcinoma vs. squamous is morphological/IHC; but *EGFR*-mutant, *ALK*-rearranged, *ROS1*-rearranged, *BRAF* V600E, *KRAS* G12C, *MET* exon 14-skipping, *RET*-rearranged, and *NTRK*-fusion lung adenocarcinomas are molecularly defined subsets with distinct therapy. Breast cancer intrinsic subtypes (luminal A/B, HER2-enriched, basal-like) are approximated by IHC and defined by expression profiling. Colorectal cancer is classified by *KRAS/NRAS/BRAF* mutation status (predictive for anti-EGFR therapy), MSI/MMR status (immunotherapy eligibility), and consensus molecular subtypes (CMS1–4, research-grade). Pancreatic cancer is morphologically defined but molecularly stratified (*KRAS* mutations in >90%, *CDKN2A*, *TP53*, *SMAD4* as progression drivers). Endometrial carcinoma is classified by molecular features — POLE-mutated (ultramutated, excellent prognosis), MSI-H/dMMR, *p53*-abnormal (serous-like, poor prognosis), and *NSMP* (no specific molecular profile) — a four-class prognostic system that can de-escalate therapy in POLE-mutated tumors.

#### 9E.5 Hematologic malignancy classification

The WHO 5th edition hematolymphoid classification (2022) and the ICC (International Consensus Classification, 2022) represent parallel but converging molecular-integrated systems. Key molecular definitions: **AML** is classified by recurrent genetic abnormalities (*PML-RARA*, *RUNX1-RUNX1T1*, *CBFB-MYH11*, *KMT2A* rearrangements, *NPM1* mutation, *CEBPA* mutation, *TP53* mutation) that override morphology for diagnosis; **ALL** is classified by *BCR-ABL1*, *KMT2A*, *ETV6-RUNX1*, hyperdiploidy, hypodiploidy; **myelodysplastic syndromes** are classified by cytogenetic/molecular features; **lymphomas** integrate morphology, immunophenotype, and genetics (e.g., *MYC* rearrangement defines Burkitt lymphoma; *CCND1* defines mantle cell; *BCL2/BCL6/MYC* "double-hit" or "triple-hit" high-grade B-cell lymphoma is a distinct entity). The ICC and WHO differ in thresholds and naming for some entities, reflecting ongoing nosologic evolution.

#### 9E.6 Methylation-based classification: the frontier

Genome-wide DNA methylation profiling is emerging as a universal tumor classifier. The principle: each tumor type has a characteristic methylation signature (CpG island methylator phenotype) that is more stable and more specific than morphology or individual mutations. Clinical platforms (e.g., the Heidelberg CNS tumor classifier, sarcoma classifiers) match a tumor's methylation profile against reference databases of ~100+ tumor classes. Applications beyond CNS: distinguishing primary vs. metastatic tumors of unknown primary; classifying soft-tissue sarcomas with ambiguous morphology; identifying rare tumor types; and potentially classifying liquid-biopsy cfDNA methylation patterns for tissue-of-origin prediction. Methylation classification is the most promising near-term application of epigenomics in diagnostic pathology.

---

### 9F. LIQUID BIOPSY: THE FOUR ANALYTE CLASSES

#### 9F.1 Overview: what is in a tube of blood

A liquid biopsy analyzes tumor-derived material in body fluids — most commonly peripheral blood, but also urine, cerebrospinal fluid, pleural fluid, and saliva. Four principal analyte classes exist, each with distinct biology, abundance, and clinical utility:

| Analyte | What it is | Abundance | Half-life | Primary applications |
|---------|-----------|-----------|-----------|---------------------|
| **ctDNA** | Tumor-derived cell-free DNA fragments (147 bp modal) | Variable; ~0.01–10% of total cfDNA | ~1–2 hours | Mutation detection, MRD, monitoring, resistance |
| **CTCs** | Intact viable tumor cells in circulation | Very rare: ~1–100 per mL blood | Hours–days | Prognosis, drug testing, CTC enumeration |
| **Exosomes/EVs** | Extracellular vesicles carrying proteins, RNA, DNA | 10^9–10^12 particles/mL | Hours–days | Biomarker discovery, early detection (emerging) |
| **cfRNA / other** | Cell-free RNA, proteins, metabolites | Variable | Minutes–hours | Emerging; less validated |

#### 9F.2 Circulating tumor DNA (ctDNA)

ctDNA is the dominant liquid-biopsy analyte. Tumor cells release DNA fragments through apoptosis, necrosis, and active secretion; these fragments enter circulation and are cleared rapidly (half-life ~1–2 hours) by hepatic and renal clearance and nuclease degradation. The ctDNA fraction of total cell-free DNA varies enormously: in metastatic cancer it may be 1–10% or higher; in early-stage or low-burden disease it can be <0.01%, below detection limits of most assays.

**Biology of ctDNA release**: ctDNA fragments are shorter than hematopoietic cfDNA (modal ~147 bp vs. ~167 bp for normal cfDNA), reflecting nucleosomal packaging in apoptotic cells. Fragment-size analysis can enrich for tumor-derived fragments. ctDNA carries the tumor's mutational and methylation signature — somatic mutations, copy-number alterations, fusion breakpoints, and tumor-specific methylation patterns are all detectable. Clonal hematopoiesis (CHIP) is the major confounder: DNMT3A, TET2, ASXL1, and TP53 mutations in blood-derived cfDNA from non-malignant clones can be mistaken for tumor-derived variants, particularly at low VAF — a critical interpretive issue in tumor-only or tumor-agnostic liquid biopsy.

**ctDNA assay architectures**:
- **Targeted panels** (e.g., FoundationOne Liquid, Guardant360): hybridization-capture panels of 70–500+ genes with UMI error correction; detect SNVs, indels, fusions, CNVs at VAF ~0.1–1%. Standard for advanced-cancer molecular profiling when tissue is unavailable or insufficient.
- **Tumor-informed MRD assays** (e.g., Signatera): bespoke panels tracking 16 patient-specific variants identified in the tumor; personalized PCR or capture with error correction; LoD ~10^-6. Require tissue for assay design (3–6 week turnaround) but achieve the highest sensitivity.
- **Tumor-agnostic MRD** (e.g., fixed panels like Guardant Reveal): detect common cancer signatures without tumor tissue; lower sensitivity, faster availability.
- **Methylation-based classifiers**: detect tumor-specific methylation patterns; potentially tissue-of-origin agnostic; emerging for early detection and MRD.

**Clinical applications of ctDNA**:
- **Advanced cancer profiling**: when tissue is insufficient, ctDNA provides a non-invasive alternative — ~85% concordance with tissue for actionable mutations in most studies, with higher concordance for hotspot mutations and lower for CNVs and fusions.
- **Resistance monitoring**: serial ctDNA detects emerging resistance mutations (e.g., *EGFR* T790M → osimertinib resistance; *KRAS* amplification; *MET* amplification) weeks to months before radiographic progression, enabling therapy switch before clinical deterioration.
- **MRD detection**: post-treatment ctDNA positivity predicts recurrence across cancer types (see Chapter 16 deep dive in Part 004).
- **Treatment response monitoring**: ctDNA dynamics correlate with treatment response more rapidly than imaging; a rising ctDNA after treatment initiation may indicate early failure.
- **Multi-cancer early detection (MCED)**: methylation-based or fragmentomic assays (e.g., GRAIL Galleri, CancerSEEK-type) aim to detect cancers before symptoms; sensitivity is high for later-stage but limited for early-stage; specificity is high but false positives require workup; mortality benefit is unproven in prospective trials.

**Limitations**: low ctDNA fraction in early-stage/low-burden disease; CHIP confounding; assay-specific blind spots (CNVs and fusions harder than SNVs); preanalytical variability (collection tube type, time to plasma separation, freeze-thaw); biological variability (not all tumors shed equally — some cancers have intrinsically low ctDNA); and the clinical-actionability gap — detecting ctDNA does not always dictate what to do.

#### 9F.3 Circulating tumor cells (CTCs)

CTCs are intact tumor cells shed into circulation — typically 1–100 cells per mL of blood in metastatic cancer, and often undetectable in early-stage disease. They represent a different biological compartment than ctDNA: viable cells that may seed metastases, carry intact genomes and proteomes, and can be cultured or analyzed individually.

**Enrichment and detection**: CTCs are rare (1 per 10^9 blood cells) and require enrichment. Platforms: **CellSearch** (FDA-cleared, 2004) uses immunomagnetic separation with EpCAM-coated beads followed by cytokeratin/CD45/DAPI immunofluorescence — the clinical standard for enumeration in breast, prostate, and colorectal cancer (≥5 CTCs/7.5 mL predicts poor prognosis). **Microfluidic devices** (e.g., Parsortix, Vortex) use size/deformability-based separation without EpCAM dependence — capturing EpCAM-negative CTCs missed by CellSearch. **DepArray, dielectrophoresis, and acoustic** methods offer alternative physics. **Negative depletion** removes CD45+ leukocytes and CD16+ granulocytes, enriching all remaining cells.

**CTC characterization**: beyond enumeration, CTCs can be analyzed for: protein expression (immunofluorescence for ER/PR/HER2, PD-L1); genomic alterations (single-cell sequencing, FISH on isolated cells); gene expression (single-cell RNA-seq); and functional assays (CTC cultures, CTC-derived xenografts, drug sensitivity testing). CTC clusters (2–50 cells traveling together) have higher metastatic potential than single CTCs and are associated with worse outcomes.

**Clinical utility**: CTC enumeration is prognostic (validated in breast, prostate, colorectal cancer — the only liquid-biopsy application with FDA clearance for prognosis); CTC-based molecular profiling is investigational (ER/PR/HER2 status on CTCs can guide therapy when tissue is unavailable, with ~85% concordance); CTC cultures for drug testing remain research-grade. CTCs are less clinically mature than ctDNA because they are rarer, harder to capture comprehensively (EpCAM-negative CTCs escaped by epithelial-marker-based enrichment), and technically demanding to analyze.

#### 9F.4 Exosomes and extracellular vesicles

Exosomes are 30–150 nm extracellular vesicles released by all cells, including tumor cells, carrying a cargo of proteins, lipids, mRNA, miRNA, and DNA. Tumor-derived exosomes are enriched in circulation and carry tumor-specific cargo — mutated DNA, oncogenic miRNAs, immunosuppressive proteins.

**Isolation challenges**: exosomes are abundant (10^9–10^12/mL) but heterogeneous — distinguishing tumor-derived from normal-cell-derived exosomes requires surface markers (e.g., EpCAM, GPC1 for pancreatic cancer) or cargo-based classification. Isolation methods (ultracentrifugation, size-exclusion chromatography, immunoaffinity capture, precipitation) each introduce bias. Standardization remains a major barrier to clinical translation.

**Cargo analysis**: exosomal miRNA panels, mutated DNA (e.g., *KRAS* G12D in pancreatic cancer exosomes), and protein markers (e.g., GPC1, CD63, CD81) have shown diagnostic potential. Exosomal PD-L1 has been reported as an immunotherapy-response biomarker. However, clinical validation is far less mature than ctDNA — no exosome-based test has achieved regulatory clearance for oncology diagnostics, and most evidence is preclinical or early-phase.

**Emerging applications**: exosomes as drug-delivery vehicles, as immune-modulating agents (tumor exosomes suppress anti-tumor immunity), and as sources of biomarkers for early detection, minimal residual disease, and treatment response. The field is scientifically rich but clinically premature — the path from discovery to validated diagnostic is longer than for ctDNA.

#### 9F.5 Comparative clinical positioning

For routine oncology practice, ctDNA is the liquid-biopsy analyte of choice: highest sensitivity, simplest workflow, broadest validation, and clear clinical actionability (FDA-cleared companion diagnostics exist for ctDNA — e.g., Guardant360 CDx for *EGFR* T790M, FoundationOne Liquid CDx for multiple biomarkers). CTCs serve a niche prognostic role (enumeration) and a research role (single-cell analysis, drug testing). Exosomes remain investigational. The emerging trend is multi-analyte integration — combining ctDNA mutation detection with methylation classification and fragmentomics (fragment size, end-motif patterns) for higher sensitivity and tissue-of-origin prediction.

---

### SYNTHESIS OF PART 003

This installment has deepened the technical foundations established in Parts 001–002. The NGS section decomposed sequencing into platform physics, library chemistry, and bioinformatics stages, revealing that assay performance is determined less by the sequencer than by library preparation, coverage uniformity, error correction, and interpretive annotation. The bioinformatics pipeline emerged as a formal knowledge-production system — from raw reads through alignment, variant calling, annotation, filtering, classification, and reporting — with ACMG/AMP classification providing the interpretive grammar for germline variants and AMP/ASCO/CAP tiers for somatic ones. The IHC section reframed marker selection as a diagnostic reasoning exercise organized by differential diagnosis: CK7/CK20 and lineage markers for carcinoma of unknown primary, TTF-1/napsin A/p40 for lung, ER/PR/HER2 for breast, and the CD-marker vocabulary for lymphoma. Molecular classification was shown to be reorganizing nosology itself — CNS tumors defined by *IDH*/*H3*/methylation, sarcomas by fusions, endometrial cancer by four molecular classes — with methylation profiling emerging as a universal classifier. Liquid biopsy was dissected into its four analyte classes, with ctDNA the clear clinical leader and exosomes the most scientifically promising but least mature. The unifying theme is fitness for purpose: every technique is defined by the clinical questions it can answer, and every result carries an implicit scope-of-interrogation statement that the interpreting pathologist must convey.

**Continuity note for Part 004:** the technical machinery detailed here — platforms, pipelines, markers, classifiers, and analytes — now requires its clinical counterpart: how these tests are deployed in precision-oncology workflows, how companion diagnostics link biomarkers to specific therapies, how hereditary cancer syndromes are identified and managed, how pharmacogenomics personalizes chemotherapy dosing, and how minimal residual disease detection is maturing from research to clinical practice. Part 004 addresses these clinical applications in detail.
