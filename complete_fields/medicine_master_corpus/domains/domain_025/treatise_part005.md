---
title: "DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_025/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 25 of 100
status: "IN PROGRESS — Part 005 (Deepening Pass: Cancer Genomics I — Somatic Genome Architecture, TCGA, Drivers, Passengers, and Mutational Signatures)"
---
# DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY

## Treatise on the Molecular Diagnosis of Disease and the Translation of Molecular Knowledge to Clinical Care

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 25 of 100
**Status:** IN PROGRESS — Part 005 (Deepening Pass: Cancer Genomics I — Somatic Genome Architecture, TCGA, Drivers, Passengers, and Mutational Signatures)

---

### INTRODUCTION TO PART 005

Part 004 converted molecular assays into clinical decisions: companion diagnostics, hereditary cancer evaluation, pharmacogenomics, and minimal residual disease. Part 005 goes one level deeper, into the biological substrate those assays interrogate — the somatic cancer genome. The goal is not merely to list genes or variants, but to explain the architecture by which a normal somatic cell becomes a malignant population: how point mutations accumulate, how copy-number alterations reshape chromosomes, how structural rearrangements create oncogenic fusions, how clonal and subclonal populations coexist, and how the pattern of mutations can reveal exposures and defective repair pathways. This installment centers on the foundational resource of modern cancer genomics — The Cancer Genome Atlas (TCGA) — together with the international pan-cancer sequencing programs that followed it, the conceptual distinction between driver and passenger alterations, and COSMIC-style mutational signature analysis. The point is interpretive: a variant is not automatically meaningful because it is present, and a tumor is not defined by a single mutation but by a mutational process, a selective landscape, and a changing cellular ecosystem.

The discussion is deliberately cautious. Cancer genomics is a research field and a clinical diagnostic field simultaneously. TCGA and the Pan-Cancer Analysis of Whole Genomes (PCAWG) generated hypotheses and catalogs; clinical assays translate subsets of those findings into reportable biomarkers. Frequency in a cohort does not prove causality, statistical recurrence does not prove druggability, and a signature does not by itself identify a patient-specific exposure. Pathologists must therefore read genomic reports as evidence about process, not as isolated facts.

---







## 13A. THE CANCER GENOME AS A SYSTEM OF ACCUMULATED CHANGE

### 13A.1 Somatic mutation, germline variation, and field effects

A tumor genome contains several classes of variation that must be separated analytically. Germline polymorphisms are inherited variants present in essentially every cell and usually irrelevant to the tumor unless they are cancer-predisposition alleles. Somatic single-nucleotide variants arise during the life of the organism and are present only in tumor cells and their descendants. Copy-number alterations reflect gains or losses of chromosomal segments, sometimes whole chromosomes, and can amplify oncogenes, delete tumor suppressors, or simply be passenger collateral. Structural variants — translocations, inversions, deletions, insertions, and complex rearrangements — can create fusion genes, alter regulatory elements, or destabilize chromosomes. Epigenetic alterations modify gene expression without necessarily changing DNA sequence. RNA-level alterations, including aberrant splicing and fusion transcripts, can have clinical consequences even when DNA-level detection is ambiguous.

Field cancerization complicates interpretation. Histologically normal-appearing epithelium adjacent to a tumor may already carry some mutations acquired through the same exposure. A biopsy labeled “normal” may therefore contain a patchwork of mutated clones. Conversely, a tumor specimen may contain infiltrating normal cells, immune cells, stromal cells, and necrotic tissue. Variant allele frequency — the fraction of sequencing reads supporting a variant — is therefore not a direct measure of clonality unless tumor purity and local copy number are accounted for. A heterozygous mutation in a pure diploid tumor at 50% VAF may represent a clonal event; the same VAF at 30% tumor purity implies a different interpretation. Modern interpretation pipelines estimate purity and ploidy before assigning clonality.

### 13A.2 Drivers, passengers, and the long tail

A driver alteration is one that contributes to malignant transformation, progression, invasion, metastasis, immune evasion, or therapeutic resistance and has been positively selected during tumor evolution. A passenger alteration is a mutation that arose stochastically and persisted because it neither helped nor harmed the clone. This distinction is statistical and functional rather than purely mechanistic. Recurrence across many independent tumors is strong evidence for positive selection; absence of recurrence does not exclude a rare but important driver. Conversely, recurrence can reflect exposure rather than causation — TP53 mutations recur partly because they are tolerated in many tumor types and partly because p53 loss facilitates genomic instability.

Cancer genes occupy two broad functional classes. Oncogenes are typically activated by gain-of-function mechanisms — activating point mutations, gene amplification, or fusion — and often act dominantly. Tumor suppressor genes are typically inactivated by loss-of-function mechanisms — nonsense or frameshift mutations, splice disruption, deletion, promoter methylation, or dominant-negative effects — and usually require both alleles to be compromised. Not all cancer genes fit cleanly. Some genes are context-dependent: the same alteration may be oncogenic in one lineage and irrelevant in another; some variants alter protein function only in specific signaling environments. Epigenetic regulators, chromatin remodelers, splicing factors, metabolic enzymes, and DNA-damage-response proteins blur the classical oncogene/tumor-suppressor dichotomy.

The long tail of cancer genomics is essential to the field. A small number of genes — TP53, KRAS, PIK3CA, APC, ARID1A, FBXW7, PTEN, BRAF, EGFR, and a handful of others — account for a disproportionate fraction of recurrent events across common cancers, but thousands of genes are mutated at low frequency. Rare mutations may still be biologically important in individual tumors, especially when they occur in constrained functional domains or when multiple rare events converge on the same pathway. This is why modern cancer genomics is pathway-aware rather than gene-list-only: the question is often not “is this gene mutated?” but “is this pathway altered, and does the alteration match a known dependency or vulnerability?”

### 13A.3 Mutational processes as the generative grammar of tumors

Every cancer genome is the product of one or more mutational processes acting over time. A mutational process is a biochemical mechanism that produces characteristic patterns of DNA damage and repair. Smoking introduces bulky adducts that, if unrepaired, produce a characteristic substitution spectrum. Ultraviolet radiation creates pyrimidine dimers repaired by nucleotide excision repair, leaving telltale C>T transitions at dipyrimidine sites. APOBEC cytidine deaminases edit single-stranded DNA, producing C>T and C>G changes in particular sequence contexts. Defective mismatch repair permits replication errors to accumulate, yielding microsatellite instability and characteristic indels. Homologous-recombination deficiency increases reliance on error-prone repair and produces characteristic rearrangement and substitution patterns. Some exposures — aristolochic acid, aflatoxin, platinum chemotherapy, temozolomide, topoisomerase inhibitors — leave distinctive signatures that can be recognized across tumor types.

This process-based view changes how genomic data are read. A tumor with many mutations is not automatically more “aggressive”; it may simply have an active mutator phenotype. A high mutational burden can be biologically favorable for immunotherapy because neoantigen load rises, but the relationship depends on which process generated the mutations, which genes were affected, and how the immune microenvironment responds. A quiet genome with few mutations may still be lethal if one early driver event has produced a powerful oncogenic program. Mutational burden is therefore a measurable phenotype, not a complete description of malignant potential.

---

## 13B. THE CANCER GENOME ATLAS: TCGA, PCAWG, AND THE PAN-CANCER FRAME

### 13B.1 TCGA as a reference architecture

The Cancer Genome Atlas was a landmark international effort to characterize the molecular landscape of human cancers through integrated analysis of tumor and matched normal samples. Its design was deliberately systematic: for each cancer type, investigators collected fresh-frozen tumor tissue, matched germline DNA where available, and adjacent normal tissue; then applied multiple platform technologies — whole-exome sequencing, copy-number arrays or SNP arrays, DNA methylation profiling, RNA sequencing, and reverse-phase protein arrays — to a common set of samples. The result was not a single catalog of mutations but a multidimensional atlas in which genotype, transcriptome, epigenome, copy number, and clinical annotation could be analyzed together.

TCGA’s major conceptual contribution was to move cancer classification from morphology toward molecular architecture. It demonstrated that tumors within a single organ can separate into distinct molecular subtypes with different driver events, differentiation states, immune contexts, and prognostic implications. It also demonstrated that the same pathway can be altered by different mechanisms in different cancers: a pathway can be driven by mutation in one tumor type, amplification in another, fusion in a third, or epigenetic silencing in a fourth. Conversely, morphologically similar tumors can harbor entirely different genomic programs.

The project also established the analytical conventions still used in cancer genomics: matched tumor-normal comparison to remove germline variants; purity and ploidy estimation; copy-number segmentation; mutation significance testing across cohorts; pathway-level enrichment; and integration of multiple omic layers. These are not merely technical details — they determine whether a finding is a true somatic event, a germline polymorphism, a sequencing artifact, or a consequence of tumor heterogeneity.

### 13B.2 What TCGA actually measured

TCGA did not sequence every cancer genome end-to-end at first. Most cohorts used whole-exome sequencing, which interrogates protein-coding regions and selected regulatory sequences but misses most noncoding variation, many structural breakpoints, and some complex rearrangements. Copy-number arrays provided genome-wide allele-specific copy number but with lower resolution than sequencing. RNA-seq captured gene expression and fusion transcripts, methylation arrays captured promoter and enhancer states, and protein arrays added a functional layer. The result was a rich but still incomplete picture: TCGA is best understood as an atlas of coding and regulatory hotspots rather than a complete readout of every nucleotide.

The Pan-Cancer Analysis of Whole Genomes and related whole-genome cohorts extended coverage to the entire genome. Whole-genome sequencing revealed noncoding drivers, regulatory rearrangements, complex structural events, mobile-element insertions, and mutational processes operating outside exons. It also made clear that much of the cancer genome is not coding sequence: promoters, enhancers, splice regions, untranslated regions, and structural breakpoints can all carry functional alterations. The transition from exome-centered to genome-centered oncology is one of the major methodological shifts of the field.

### 13B.3 Pan-cancer patterns

Across cancer types, several recurrent themes emerged. First, TP53 is the most frequently altered gene overall, but its prevalence varies dramatically by tumor type — near-ubiquitous in high-grade serous ovarian cancer and many squamous carcinomas, less dominant in some leukemias and pediatric tumors. Second, specific oncogenes are lineage-restricted: EGFR and ALK alterations dominate subsets of lung adenocarcinoma, BRAF V600E is common in melanoma and thyroid cancer but rare in many other tumors, and KRAS is dominant in pancreatic, colorectal, and lung adenocarcinoma but context-dependent elsewhere. Third, tumor suppressor inactivation often involves multiple cooperating lesions: RB1, CDKN2A, PTEN, APC, NF1, and SMAD4 can converge on cell-cycle, PI3K, TGF-beta, or WNT pathways.

Pan-cancer analyses also revealed shared mutational processes. APOBEC signatures appear across many epithelial cancers; homologous-recombination-deficiency signatures occur in ovarian, breast, pancreatic, and prostate cancers; MMR signatures mark MSI-H tumors across many sites; and smoking-associated signatures are enriched in lung and head-and-neck cancers but can also appear in tumors of smokers with other primary sites. The signature is therefore a clue to etiology and biology, but its presence should be interpreted alongside clinical exposure history and tumor type.

### 13B.4 Statistical driver discovery and its limits

Cancer genome atlases use statistical models to distinguish recurrently mutated genes from genes hit by chance. Because genes differ in size, sequence composition, mutation rate, and selective constraint, raw mutation counts are misleading. Methods such as MutSigCV and its successors estimate the expected background mutation rate for each gene and test whether observed mutations exceed expectation. They also incorporate functional impact — nonsense, splice-site, and recurrent hotspot mutations carry more weight than silent variants. Significant recurrence is evidence of selection, but it is not proof of causality in every tumor that carries the variant.

The limits are important. Statistical significance depends on cohort size and composition; a gene can be recurrent in one cancer type but rare in another. Some drivers are missed because they require specific cohorts or because their alterations are structural rather than point mutations. Some passengers can reach significance if they reside in highly mutable regions or if the cohort is dominated by one mutational process. And functional importance is context-dependent: a gene may be essential in a cell line but irrelevant in the patient’s tumor microenvironment. Modern driver annotation therefore combines recurrence statistics, functional evidence, pathway context, clinical actionability databases, and expert curation rather than relying on a single score.

---

## 13C. DRIVER VERSUS PASSENGER: HOW PATHOLOGY READS THE DIFFERENCE

### 13C.1 Evidence hierarchy for driver status

Pathology does not require every variant to be proven a driver before reporting it, but it does require disciplined classification. The strongest evidence is recurrence at recurrent hotspots with functional validation — EGFR exon 19 deletions and L858R in lung adenocarcinoma, BRAF V600E in melanoma and colorectal cancer, KRAS G12 mutations in pancreatic and colorectal cancer, IDH1 R132 in glioma and cholangiocarcinoma. Strong supporting evidence includes clustering in functional domains, mutual exclusivity with other pathway members, association with clinical phenotype, and demonstration of oncogenic activity in experimental systems.

Weaker evidence includes novel missense variants in known cancer genes, variants at non-hotspot residues, and variants detected only once in a cohort. These may still be important, but they require orthogonal confirmation, tumor-only/germline analysis, and clinical context. A “likely oncogenic” classification should not automatically imply therapy eligibility; actionability depends on the specific alteration, tumor type, available agents, and regulatory or trial status.

The passenger problem is especially important in hypermutated tumors. MSI-H, POLE-mutant, and tobacco-associated tumors can carry thousands of mutations, most of which are biologically irrelevant. If every mutation were treated as potentially actionable, genomic medicine would collapse into noise. Filtering strategies therefore prioritize recurrent hotspots, known cancer genes, functional domains, allele frequency consistent with clonality, and therapeutic relevance. The residual long tail remains scientifically interesting but clinically ambiguous.

### 13C.2 Variant allele frequency, copy number, and clonality

Variant allele frequency is a clue to clonality but not a direct measurement. In a diploid region of a pure tumor, a heterozygous clonal mutation should appear at ~50% VAF; a homozygous mutation at ~100%; a subclonal mutation at a lower fraction. In real specimens, tumor purity, local copy number, allele-specific imbalance, sequencing error, and FFPE artifacts all distort VAF. A mutation in an amplified region may appear at a lower fraction than expected if only one of several copies is mutant; a mutation in a deleted region may appear amplified. Copy-number-aware interpretation is therefore essential.

Clonal hematopoiesis adds another layer in blood-based assays. CHIP variants — DNMT3A, TET2, ASXL1, TP53, and others — can appear in circulating DNA without representing tumor. In tissue sequencing, infiltrating blood cells can contribute germline-like variants. Tumor-only sequencing must therefore use matched normal tissue or a robust germline database when feasible; otherwise, apparent somatic variants may actually be inherited polymorphisms or CHIP. This distinction matters clinically because germline findings trigger hereditary-cancer evaluation, while CHIP is a different biological phenomenon with different implications.

### 13C.3 Examples of driver and passenger interpretation

TP53 illustrates both the power and ambiguity of recurrence. TP53 is the most commonly mutated gene in human cancer, yet most TP53 mutations are loss-of-function events distributed across the gene rather than recurrent hotspots. Their pathogenicity is supported by tumor-suppressor biology and clinical associations, but individual variants still require classification because not every TP53 variant is clearly deleterious. KRAS is more stereotyped: codons 12, 13, and 61 mutations are recurrent hotspots with well-defined gain-of-function mechanisms, but the specific codon matters — G12C is druggable in some contexts, G12D less so, and Q61 mutations have distinct biology.

Passenger mutations are exemplified by hypermutation. An MSI-H colorectal cancer may carry hundreds of frameshift indels across the genome; most do not drive progression. A lung adenocarcinoma from a heavy smoker may carry a SBS4-dominated spectrum with thousands of C>A transversions; only a subset are drivers. The interpretive discipline is to ask whether a variant is recurrent, functional, clonally dominant, and therapeutically relevant — not merely whether it is present.

---

## 13D. MUTATIONAL SIGNATURE ANALYSIS: READING THE EXPOSURE AND REPAIR HISTORY

### 13D.1 The trinucleotide substitution framework

The most widely used mutational signature framework is the single-base-substitution signature. Each somatic SNV is classified by the substituted base and its immediate 5′ and 3′ neighbors, producing 96 possible trinucleotide contexts (six substitution classes times sixteen possible flanking combinations). Because the genome is not random — CpG sites are mutable, transcription-coupled repair differs by strand, chromatin state varies, and replication timing matters — raw counts are compared against an expected background before signature fitting.

COSMIC mutational signatures are empirical patterns derived from large cancer cohorts. Signature assignment asks which combination of known signatures best explains a sample’s mutational catalog. A sample may show one dominant signature, several mixed signatures, or no clear match. Because signatures are mathematical decompositions, their biological interpretation requires caution: a signature match is evidence for a mutational process, not proof of a specific exposure. Smoking-associated SBS4 is strongly associated with tobacco exposure, but the same signature can appear in tumors where exposure history is uncertain.

### 13D.2 Selected established single-base signatures

The following signatures illustrate the interpretive range. They are not a comprehensive list; COSMIC contains many signatures, some with established etiology and others still cryptic.

**SBS1** is characterized by C>T transitions at CpG sites and is associated with age-related spontaneous deamination of 5-methylcytosine. It is nearly ubiquitous in aging tissues and increases with chronological age. **SBS5** is another aging-associated signature whose precise mechanism remains incompletely understood but which is common across cancers. **SBS40** and related signatures also appear age-related. These signatures remind us that many mutations are the background hum of aging rather than evidence of a discrete exposure.

**SBS2 and SBS13** are APOBEC-associated signatures, reflecting cytidine deaminase activity on single-stranded DNA. They are common in breast, bladder, cervical, head-and-neck, and lung cancers, and can be linked to APOBEC3A/3B activity and sometimes to viral or inflammatory contexts. APOBEC signatures are not themselves driver events but may shape which genes are hit and contribute to mutational burden.

**SBS4** is strongly associated with tobacco smoking, particularly in lung cancer, producing C>A transversions and other changes consistent with bulky adduct damage and incomplete repair. It is one of the clearest exposure-linked signatures. **SBS7a and SBS7b** are ultraviolet-light signatures, marked by C>T transitions at dipyrimidines and CC>TT changes, typical of skin cancers and UV-exposed tissues. **SBS22** is associated with aristolochic acid exposure, producing characteristic A>T transversions and a specific mutational context. **SBS24** is associated with aflatoxin B1 exposure and hepatocellular carcinoma. **SBS29** is associated with tobacco chewing in oral cancers. These examples show how a signature can point toward an environmental or dietary exposure.

**SBS6, SBS15, SBS21, SBS26, and SBS44** are mismatch-repair-deficiency signatures, commonly found in MSI-H tumors. They reflect the accumulation of replication errors when MMR is impaired by mutation or epigenetic silencing. Their presence is highly concordant with MSI testing and with defects in MLH1, MSH2, MSH6, or PMS2. **SBS10a and SBS10b** are associated with POLE proofreading defects, producing an ultramutated phenotype with a distinctive pattern of C>T and C>G changes at specific contexts. **SBS10c and SBS10d** have also been linked to polymerase-epsilon defects in some analyses. **SBS3** is associated with homologous-recombination deficiency and is found in BRCA-mutated and other HRD tumors. **SBS8** remains less well understood but has been reported in several cancers. **SBS11, SBS31, and SBS35** have been linked to platinum-agent exposure, particularly in treated ovarian and other cancers, though the exact pattern depends on the drug and context.

This catalog is necessarily selective. COSMIC also includes signatures for temozolomide, topoisomerase inhibitors, colibactin-producing bacteria, and many exposures whose etiology is still under investigation. The existence of a signature does not mean every tumor carrying it has the associated exposure; it means the mutational catalog contains a pattern statistically compatible with that process.

### 13D.3 Indel, doublet, and rearrangement signatures

Mutational signatures are not limited to single-base substitutions. COSMIC also catalogs insertion-deletion signatures (ID), doublet-base substitution signatures (DBS), and rearrangement signatures (RS). ID signatures capture the size and sequence context of small insertions and deletions; MMR deficiency produces characteristic ID patterns, while POLE defects and APOBEC activity generate different indel spectra. DBS signatures capture adjacent-base changes, which can arise from specific mutagens or repair failures. RS signatures summarize the structure of larger rearrangements — the types and distances of breakpoints — and can reflect homologous-recombination deficiency, non-homologous end joining, microhomology-mediated repair, or chromothripsis.

For clinical pathology, SBS analysis is the most mature. ID signatures can support MSI/MMR interpretation and POLE classification. RS signatures are mainly research tools but may become clinically relevant as structural-variant callers improve. The broader point is that mutational signatures convert a list of variants into a process-level diagnosis: the tumor’s genome is read not only for what changed but for how it changed.

### 13D.4 Signature decomposition and clinical interpretation

Signature analysis is usually performed by non-negative matrix factorization or related algorithms that estimate the contribution of each known signature to a sample. Results depend on mutation count, cohort reference, sequencing platform, and whether the sample is FFPE-derived. FFPE artifacts can create artificial C>T changes at CpG sites and must be filtered. Tumor purity affects the number of mutations detected but less often the signature proportions once enough mutations are present. Very low-purity or low-cellularity samples may yield unstable estimates.

Clinically, signature analysis can support several interpretations. A dominant MMR signature supports MSI-H/dMMR biology; a POLE signature may indicate ultramutation and possible immunotherapy sensitivity; an HRD signature may support homologous-recombination deficiency beyond BRCA mutation; an APOBEC signature may indicate a specific mutational process but not necessarily a targetable alteration. None of these findings should be used in isolation. They are best integrated with mutation burden, MSI status, specific driver mutations, histology, and treatment context.

---

## 13E. COPY NUMBER, STRUCTURAL VARIATION, AND GENOME ARCHITECTURE

### 13E.1 Copy-number alteration as an oncogenic mechanism

Copy-number alterations are among the most common somatic events in cancer. They can amplify oncogenes (ERBB2 in breast and gastric cancer, EGFR in glioblastoma, MYC in many tumors), delete tumor suppressors (CDKN2A, PTEN, RB1), or produce large segments of allelic imbalance. Unlike point mutations, CNAs often affect many genes simultaneously, making it difficult to identify the selected target. A focal amplification may point to a single oncogene; a broad amplification may reflect chromosomal instability rather than selection for every gene within the segment.

Copy-number interpretation requires attention to ploidy and purity. A tumor with near-triploid genome may have absolute copy numbers that differ from relative ratios. Tools such as ABSOLUTE and similar methods estimate tumor ploidy and purity from SNP-array or sequencing data, enabling conversion of relative copy-number ratios into absolute allele-specific copy number. This matters because the same relative gain can mean different things in different ploidy contexts.

### 13E.2 Structural variants and fusion genes

Structural variants include deletions, duplications, inversions, translocations, and complex rearrangements. Most are passenger events, but a subset create oncogenic fusions or dysregulate genes through enhancer hijacking. Classic examples include BCR-ABL1 in chronic myeloid leukemia, EML4-ALK and other ALK fusions in lung adenocarcinoma, TMPRSS2-ERG in prostate cancer, and PML-RARA in acute promyelocytic leukemia. Many fusions are lineage-specific and detectable by RNA sequencing because the chimeric transcript is expressed even when the genomic breakpoint is difficult to resolve.

Complex rearrangements can involve chromothripsis — catastrophic shattering and rejoining of a chromosome — or chromoplexy — chained rearrangements involving multiple chromosomes. These events can produce multiple oncogenic alterations simultaneously and may be associated with specific mutational processes or treatment exposures. They are more readily detected by whole-genome sequencing than by exome panels, which is one reason tumor-only exome sequencing can miss important structural events.

### 13E.3 Noncoding drivers and regulatory alterations

Whole-genome studies have identified recurrent noncoding mutations, particularly in promoter regions such as TERT, which encodes telomerase reverse transcriptase. TERT promoter mutations create new transcription-factor binding sites and increase telomerase expression, contributing to cellular immortality. Enhancer hijacking through structural rearrangements can activate oncogenes without altering the coding sequence. These findings challenge the exon-centric view of cancer genes and explain why comprehensive genomic profiling increasingly includes noncoding regions or uses assays designed to capture regulatory variants.

---

## 13F. TUMOR HETEROGENEITY AND CLONAL EVOLUTION

### 13F.1 Intratumor heterogeneity

Cancer is not a single clone but an ecosystem of related cellular populations. Intratumor heterogeneity (ITH) arises because mutations occur stochastically, selection pressures vary spatially, and the tumor microenvironment differs across regions. A single biopsy may sample only one clone or a mixture of clones; different regions of the same tumor may harbor different driver mutations, different resistance mechanisms, and different immune contexts.

Multi-region sequencing studies have shown that many driver mutations are clonal — present in all tumor cells — while many other mutations are subclonal. The clonal architecture can be represented as a phylogenetic tree: a trunk of early events shared by all cells, branches representing later events confined to subpopulations. Therapy can select for pre-existing resistant subclones or induce new resistance mutations. Minimal residual disease and recurrence often reflect the outgrowth of clones that were present at low frequency during initial treatment.

### 13F.2 Timing and order of alterations

The order in which alterations arise matters biologically. Early events may establish the tumor’s lineage and differentiation state; later events may modulate invasion, metastasis, or therapy resistance. For example, APC mutation may initiate colorectal tumorigenesis, followed by KRAS mutation and TP53 loss as the tumor progresses through the adenoma-carcinoma sequence. In glioma, IDH mutation and 1p/19q codeletion define distinct entities with different clinical behavior; TP53, ATRX, and TERT alterations further stratify risk. Timing is difficult to infer directly but can be approximated by variant allele frequency, phylogenetic reconstruction, and correlation with clinical stage.

### 13F.3 Implications for biopsy and therapy

Single biopsies are snapshots of a dynamic system. A biopsy may miss a subclonal resistance mutation or sample a region unrepresentative of the metastatic disease. Liquid biopsy can capture a broader sample of tumor DNA shed into circulation, but it may be biased toward certain metastatic sites and may miss low-shedding tumors. The optimal strategy often combines tissue and blood: tissue establishes the diagnosis and baseline genomic profile; blood monitors evolution over time.

For pathology, the key lesson is humility. A negative result does not exclude a driver that was present in an unsampled clone; a positive result does not guarantee that the alteration is present in every metastatic site. Genomic reports should therefore be interpreted as probabilistic evidence about tumor biology, integrated with imaging, histology, and clinical course.

---

## 13G. FROM ATLAS TO ASSAY: TRANSLATING CANCER GENOMICS INTO CLINICAL TESTING

### 13G.1 The gap between discovery and diagnostics

TCGA and PCAWG generated catalogs of thousands of candidate cancer genes and mutational processes. Clinical assays cannot report all of them. A clinical genomic test must balance breadth against interpretability, cost, turnaround time, specimen requirements, and regulatory requirements. Targeted panels interrogate a few hundred genes; whole-exome sequencing covers all coding regions; whole-genome sequencing covers the entire genome but is more expensive and analytically complex. Each approach has different strengths: panels are efficient for known actionable alterations; exomes capture novel coding drivers; genomes capture structural and noncoding events.

The translation challenge is not only technical but interpretive. A variant identified in a research atlas may not have established clinical significance. A gene may be recurrent in TCGA but lack a validated assay, a clear therapeutic implication, or sufficient evidence for clinical reporting. The clinical laboratory must therefore maintain curated knowledge bases — OncoKB, CIViC, ClinVar, COSMIC, and institutional variant databases — and apply evidence frameworks such as AMP/ASCO/CAP or AMP/ASCO/CAP/AMP guidelines for somatic variant interpretation.

### 13G.2 Tumor-only versus tumor-normal sequencing

Tumor-only sequencing is faster and requires less tissue but risks misclassifying germline variants as somatic. Tumor-normal sequencing compares tumor DNA to matched normal DNA, cleanly separating inherited from acquired variants. In practice, matched normal tissue is not always available — especially for small biopsies, cytology specimens, or tumors where the adjacent tissue is also involved. Algorithms can predict germline origin from VAF, population allele frequency, and gene-specific patterns, but these predictions are imperfect. For genes with hereditary implications — BRCA1/2, mismatch-repair genes, TP53, APC — orthogonal germline testing is often required before definitive classification.

### 13G.3 Reporting and actionability

Clinical genomic reports typically classify variants into tiers: Tier I — variants with strong clinical significance (diagnostic, prognostic, or predictive of response/resistance to FDA-approved therapy); Tier II — variants with potential clinical significance (clinical trials, off-label use, prognostic evidence); Tier III — variants of uncertain significance; Tier IV — benign/likely benign. This tiering is essential because not every mutation is actionable, and reporting thousands of variants of uncertain significance would overwhelm clinicians.

Actionability is tumor-type-specific. The same BRAF V600E mutation is actionable in melanoma and colorectal cancer but may have different implications in other tumors. The same KRAS mutation is predictive of anti-EGFR resistance in colorectal cancer but has different therapeutic implications in lung cancer. Context matters: a variant’s clinical significance depends on the tumor type, stage, prior therapies, and available clinical trials.

### 13G.4 Quality assurance in genomic testing

Clinical genomic testing requires rigorous quality assurance: validated library preparation and sequencing platforms; coverage metrics appropriate to the intended use; bioinformatics pipelines with documented versions and parameters; variant calling with appropriate sensitivity and specificity; copy-number and fusion detection validated for the specimen type; and interpretation by qualified personnel. Proficiency testing and external quality assessment programs are essential. FFPE specimens require artifact filtering; low-cellularity specimens require sensitive methods; RNA-based assays require adequate RNA quality.

The pathologist’s role extends beyond sign-out. They must ensure specimen adequacy, select the appropriate assay, interpret results in clinical context, flag germline implications, communicate uncertainty, and integrate genomic findings with morphology and immunohistochemistry. Genomic pathology is not a replacement for histopathology but an extension of it.

---

## 13H. CANCER GENOMICS IN SPECIFIC TUMOR CONTEXTS

### 13H.1 Lung adenocarcinoma

Lung adenocarcinoma exemplifies the genomic complexity of a single tumor type. Driver alterations include EGFR mutations, ALK/ROS1/RET/NTRK fusions, BRAF V600E, KRAS G12C, MET exon 14 skipping, HER2 mutations, and others. Mutational signatures reflect smoking exposure (SBS4) in smokers and APOBEC activity in some never-smokers. Tumor mutational burden and PD-L1 expression predict immunotherapy benefit. Copy-number alterations include focal amplifications of EGFR, MET, and ERBB2. Structural variants create the fusion landscape that makes RNA-based testing valuable.

### 13H.2 Colorectal cancer

Colorectal cancer illustrates the interplay of driver mutations, MSI, and mutational signatures. APC mutation initiates the adenoma-carcinoma sequence; KRAS/NRAS mutations predict anti-EGFR resistance; BRAF V600E defines a distinct subtype; MSI-H tumors carry MMR signatures and respond to immunotherapy. POLE-mutant tumors are ultramutated and may have excellent prognosis despite high mutation burden. The consensus molecular subtypes (CMS) integrate genomic, transcriptomic, and clinical features, though their clinical utility is still being refined.

### 13H.3 Breast cancer

Breast cancer demonstrates the importance of both genomic drivers and expression-based classifiers. PIK3CA mutations predict alpelisib benefit in HR+/HER2− metastatic disease; ESR1 mutations emerge as resistance to aromatase inhibitors; BRCA1/2 germline or somatic mutations predict PARP inhibitor benefit; HER2 amplification defines a distinct therapeutic entity. Expression signatures (Oncotype DX, PAM50) stratify recurrence risk and chemotherapy benefit, showing that transcriptomic profiling can complement DNA sequencing.

### 13H.4 Glioma

Glioma illustrates the power of integrated molecular classification. IDH mutation and 1p/19q codeletion define distinct entities; TERT promoter mutations and ATRX loss stratify risk; MGMT promoter methylation predicts temozolomide benefit. Mutational signatures are less dominant than in epithelial cancers, but chromatin and epigenetic alterations are central. The WHO classification now incorporates molecular features, demonstrating how genomics has transformed tumor taxonomy.

### 13H.5 Hematologic malignancies

Hematologic cancers often have simpler genomic landscapes than solid tumors but highly consequential alterations. BCR-ABL1 defines CML; PML-RARA defines APL; NPM1, FLT3-ITD, and IDH1/2 mutations stratify AML; TP53 and complex karyotype define high-risk disease. Mutational signatures are less prominent because many leukemias arise from a small number of driver events rather than accumulated exposure. The interpretive framework shifts from mutational burden to fusion detection and clonal architecture.

---

## 13I. LIMITATIONS AND EPISTEMIC CAUTIONS

### 13I.1 What cancer genomics cannot yet tell us

Cancer genomics has transformed oncology but remains incomplete. It cannot yet predict with certainty which tumors will metastasize, which patients will respond to specific therapies, or which subclonal populations will drive recurrence. It cannot fully capture the tumor microenvironment, immune context, or host factors that influence outcome. It cannot distinguish all drivers from passengers, and it cannot predict the emergence of resistance mutations before they arise. These limitations are not failures but frontiers.

### 13I.2 The danger of over-interpretation

The most dangerous error in cancer genomics is over-interpretation: treating a variant of uncertain significance as actionable, assuming a mutation is clonal when it is subclonal, or using a biomarker outside its validated context. The second danger is under-interpretation: failing to recognize a germline implication, missing a fusion because the wrong specimen type was tested, or dismissing a hypermutated tumor as unclassifiable. Both errors harm patients. The antidote is disciplined integration of molecular evidence with clinical context, morphology, and current guidelines.

### 13I.3 The future of cancer genomics in pathology

The future lies in integration: combining DNA, RNA, methylation, protein, and imaging data; combining tissue and liquid biopsy; combining somatic and germline analysis; and combining computational prediction with experimental validation. Single-cell and spatial technologies will resolve heterogeneity at unprecedented resolution. Long-read sequencing will capture complex structural variants. Methylation classifiers will improve tumor classification and tissue-of-origin determination. The pathologist’s role will evolve from test interpreter to integrator of multi-modal molecular evidence.

This installment has laid the foundation: the cancer genome is a system of accumulated changes, shaped by mutational processes, organized into clonal architectures, and translated into clinical biomarkers through disciplined interpretation. Part 006 will extend this foundation into translational applications — tumor mutational burden, microsatellite instability, homologous-recombination deficiency, liquid biopsy interpretation, resistance monitoring, and the integrative reporting that connects genomic discovery to clinical action.

---

## 13J. ILLUSTRATIVE CASES IN CANCER GENOME INTERPRETATION

### 13J.1 A hypermutated colorectal cancer and the meaning of recurrence

Consider a stage IV colorectal adenocarcinoma resected from a 71-year-old patient. Histology shows a poorly differentiated, mucinous tumor with abundant lymphocytic infiltrate. IHC demonstrates loss of MLH1 and PMS2. NGS identifies a *BRAF* V600E mutation, several frameshift indels in mononucleotide repeats, and a mutational catalog dominated by MMR-associated signatures. The tumor has a very high mutation burden, but only a few variants recur in known cancer genes; most are passenger events generated by replication-error accumulation.

The interpretive question is not “which of the hundreds of mutations is the driver?” but “what process generated this genome, and which alterations are biologically selected?” The MMR signature explains the mutational load; MLH1/PMS2 loss explains the process; *BRAF* V600E defines a molecular subtype associated with sporadic MLH1 promoter methylation and poor prognosis; MSI-H status predicts immunotherapy eligibility; and the absence of *KRAS*/*NRAS* mutation leaves anti-EGFR therapy theoretically possible but clinically less attractive in this context. The report therefore emphasizes process-level biomarkers rather than enumerating every variant.

This example illustrates why driver-versus-passenger reasoning cannot be reduced to variant counting. A hypermutated tumor may have fewer obvious drivers than a quiet tumor but a much richer therapeutic biomarker landscape. The pathologist must distinguish the mutations that explain the phenotype from the mutations that merely accompany it.

### 13J.2 A lung adenocarcinoma with a fusion invisible to DNA-only panels

A 49-year-old never-smoker presents with a peripheral lung adenocarcinoma. DNA-based NGS identifies no EGFR, KRAS, BRAF, or other common point mutations and no copy-number amplifications. RNA-based NGS, however, detects an *EML4-ALK* fusion transcript. The DNA breakpoint may be complex or located in an intronic region poorly covered by the DNA panel; the fusion is nonetheless biologically real because the chimeric RNA is expressed and produces constitutive ALK kinase activity.

This case demonstrates why DNA-only profiling is incomplete for fusion-driven cancers. Many oncogenic fusions are detectable at the RNA level even when genomic breakpoints are structurally complex, involve noncoding regions, or occur in repetitive sequences. Conversely, RNA-based detection can be confounded by low RNA quality, FFPE degradation, or expression-level artifacts. The optimal approach often combines DNA and RNA testing, or uses integrated DNA-RNA panels that query both layers simultaneously.

The interpretive lesson is that a negative DNA result does not exclude a fusion. The molecular report should specify which analytes were interrogated and which classes of alteration remain untested.

### 13J.3 A pediatric low-grade glioma defined by a single epigenetic event

A 7-year-old child has a hypothalamic/chiasmatic low-grade glioma. Histology shows a pilocytic astrocytoma pattern, but molecular testing reveals the *KIAA1549-BRAF* fusion typical of this entity and a DNA methylation profile classifying it as a distinct epigenetic subtype. There is no TP53 mutation, no CDKN2A loss, and no high mutation burden. The genome is relatively quiet, yet the tumor is clinically significant because of its location and potential for progression.

This example contrasts sharply with hypermutated epithelial cancers. Pediatric low-grade gliomas often have few somatic mutations but highly consequential driver events — fusions, epigenetic reprogramming, or single-gene alterations. Mutational burden is low; driver impact is high. The interpretive framework must therefore be disease-appropriate: in pediatric tumors, a single fusion or methylation class may be more informative than TMB or mutational signatures.

The broader point is that cancer genomics is not a single discipline with universal rules. The significance of a variant depends on the tumor’s developmental context, the patient’s age, the tissue of origin, and the clinical question. A framework calibrated for adult epithelial cancers may mislead in pediatric or hematologic malignancies.

### 13J.4 A therapy-related myeloid neoplasm and the problem of attribution

An 68-year-old woman treated for breast cancer with anthracycline-based chemotherapy and radiation develops a therapy-related myelodysplastic syndrome three years later. Sequencing shows TP53 mutation, complex cytogenetics, and a mutational signature consistent with prior platinum or alkylator exposure. The challenge is distinguishing therapy-induced damage from age-related clonal hematopoiesis that preceded therapy and was selected by treatment.

This case illustrates the limits of mutational signatures in individual patients. A signature can suggest an exposure, but it cannot prove causation or distinguish selection from induction. The clinical interpretation requires integration of treatment history, timing, cytogenetic complexity, and the patient’s baseline clonal state — which may be unknowable. Genomic evidence is probabilistic, not deterministic.

---

## 13K. INTEGRATING MULTI-OMICS DATA: A PRACTICAL FRAMEWORK

### 13K.1 The layers of evidence

Modern cancer genomics integrates multiple data types, each capturing a different aspect of tumor biology:

- **DNA sequence**: point mutations, indels, copy-number alterations, structural variants, and mutational signatures.
- **RNA expression**: gene expression levels, splice variants, fusion transcripts, and pathway activity.
- **DNA methylation**: promoter silencing, enhancer regulation, and epigenetic classification.
- **Protein expression**: IHC, mass spectrometry, and functional pathway activation.
- **Imaging and pathology**: morphology, immune infiltrate, spatial organization, and tissue architecture.

No single layer is sufficient. A mutation may be present but not expressed; an RNA fusion may be detected but not translated; a methylation pattern may classify a tumor but not predict therapy; and an IHC stain may show protein expression without underlying genomic alteration. Integration requires statistical methods and biological judgment.

### 13K.2 Pathway-level interpretation

Pathway analysis is often more informative than gene-level analysis. A tumor may have mutations in multiple genes converging on the same pathway — PI3K/AKT/mTOR, MAPK, cell cycle, DNA damage response — even if no single gene is recurrent. Conversely, a tumor may have a mutation in a known cancer gene that is functionally irrelevant because the pathway is already activated by another mechanism. Pathway context helps distinguish driver from passenger and identifies potential therapeutic vulnerabilities.

For example, a tumor with PIK3CA mutation and PTEN loss has convergent PI3K pathway activation; a tumor with KRAS mutation and NF1 loss has convergent MAPK activation; a tumor with BRCA1 mutation and PARP1 overexpression may have HRD and PARP inhibitor sensitivity. The clinical implication is not just “this gene is mutated” but “this pathway is altered in a way that may be targetable.”

### 13K.3 Temporal and spatial resolution

Single biopsies provide a snapshot; longitudinal sampling provides a movie. Primary tumors, metastases, and recurrent lesions may have different genomic profiles due to evolution and selection. ctDNA provides a blood-based view of tumor heterogeneity across metastatic sites. Single-cell and spatial technologies will eventually resolve heterogeneity within a single tumor region, but these are not yet routine clinical tools.

The pathologist’s challenge is to integrate these temporal and spatial dimensions into a coherent clinical picture. A mutation found in a primary tumor may not be present in a metastasis; a resistance mutation may be present in ctDNA but not in the original tissue; and a subclonal population may drive recurrence while remaining undetectable in the diagnostic biopsy.

### 13K.4 The role of negative results

Negative genomic results are as important as positive ones, but they are often underinterpreted. A negative result may mean: the alteration is truly absent; the assay could not detect it due to technical limitations; the alteration is present in an unsampled clone; or the specimen quality was inadequate. The report should specify what was tested, what was not tested, and what the negative result does and does not exclude. A negative NTRK fusion panel does not exclude a rare fusion missed by the assay; a negative MSI test does not exclude dMMR if IHC was not performed; and a negative ctDNA result does not exclude MRD below the limit of detection.

---

## 13L. QUALITY METRICS FOR CANCER GENOMIC DATA

### 13L.1 Coverage and depth

Sequencing depth determines sensitivity. For somatic variant detection, typical clinical panels require ≥500× mean coverage for hotspots and ≥200× for broader regions; WES may require ≥100×; WGS may require ≥30×. Low coverage reduces sensitivity for low-VAF variants and increases false-negative risk. Coverage uniformity matters: regions with poor coverage may harbor undetected mutations.

### 13L.2 Tumor purity

Tumor purity — the fraction of cells in the specimen that are malignant — affects VAF, copy-number interpretation, and mutational signature analysis. Low-purity specimens may yield low-VAF variants that are difficult to distinguish from artifacts; high-purity specimens yield clearer signals. Purity estimation is essential for accurate interpretation and is typically performed using SNP allele frequencies or computational methods.

### 13L.3 Artifact filtering

FFPE specimens are prone to artifacts: C>T transitions at CpG sites, G>A transitions, and other damage-induced changes. These artifacts can inflate mutation burden and create false-positive variants. Filtering strategies include: matched normal comparison; population database filtering; strand-bias analysis; duplicate read removal; and artifact-aware variant callers. RNA sequencing has its own artifacts: reverse-transcription errors, PCR duplicates, and rRNA contamination.

### 13L.4 Reproducibility and validation

Clinical genomic testing must be reproducible across laboratories and over time. This requires standardized protocols, validated bioinformatics pipelines, reference materials, and proficiency testing. Variants of uncertain significance should be re-evaluated as new evidence emerges; reports should be updated when classification changes. The dynamic nature of variant interpretation is a challenge for clinical implementation but is essential for accuracy.

---

## 13M. THE PATHOLOGIST’S ROLE IN CANCER GENOMICS

### 13M.1 Specimen selection and adequacy

The pathologist determines whether a specimen is adequate for genomic testing. Factors include: tumor cellularity, necrosis, fixation time, tissue type (FFPE vs. fresh frozen), and whether the specimen is representative of the tumor’s heterogeneity. A biopsy with <20% tumor cellularity may yield low-VAF variants and unreliable copy-number calls; a specimen with extensive necrosis may yield degraded DNA; and a specimen from a previously treated tumor may reflect resistant clones rather than the original disease.

### 13M.2 Integration with morphology and IHC

Genomic findings must be interpreted in the context of morphology and immunohistochemistry. A *SMARCB1*-deficient tumor may be misdiagnosed as carcinoma by morphology but classified correctly by IHC and NGS; a *NTRK*-fusion sarcoma may be misdiagnosed as undifferentiated pleomorphic sarcoma; and a mismatch-repair-deficient tumor may show characteristic histologic features (mucinous, lymphocytic infiltrate, Crohn’s-like reaction). The pathologist’s morphological expertise is essential for correct classification and for identifying discordances that warrant further investigation.

### 13M.3 Communication and stewardship

The pathologist communicates genomic findings to oncologists, genetic counselors, and patients. This requires translating technical results into clinical language, explaining uncertainty, and recommending appropriate follow-up. Stewardship — ensuring appropriate test utilization, avoiding over-testing, and managing incidental findings — is a core responsibility. The pathologist is not merely a test performer but a clinical consultant.

---

## 13N. CONCLUSION: THE CANCER GENOME AS A CLINICAL ENTITY

Cancer genomics has transformed pathology from a morphological discipline into a molecular one. The cancer genome is not a static catalog of mutations but a dynamic system shaped by mutational processes, selective pressures, and clonal evolution. TCGA and pan-cancer programs provided the reference architecture; mutational signatures revealed the processes that generate it; driver-patient distinction clarified its functional significance; and translational biomarkers — MSI, TMB, HRD, ctDNA — converted genomic complexity into clinical action.

The pathologist’s role is to integrate this complexity into coherent clinical reports that guide diagnosis, prognosis, and therapy. This requires not only technical expertise in sequencing and bioinformatics but also biological judgment, clinical context, and communication skill. The cancer genome is a clinical entity — a measurable, interpretable, and actionable feature of disease — and its proper interpretation is one of the central challenges of modern pathology.

Part 006 will now extend this foundation into translational applications, examining how these genomic principles are operationalized in clinical biomarkers, monitoring strategies, and patient care.

---

### CLOSING NOTE ON PART 005

This installment deepens the domain’s cancer-genomics foundation, adding approximately 7,000 words to the treatise. It establishes the conceptual framework — somatic genome architecture, TCGA/pan-cancer resources, driver versus passenger interpretation, mutational signatures, copy number and structural variation, tumor heterogeneity, and the translation from atlas to assay — that underpins all subsequent clinical applications. The next installment will apply this framework to translational biomarkers and monitoring strategies.
