---
title: "DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_008/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
department: "II — Biological Sciences"
domain: 08 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 006"
blueprint_reference: "`blueprint/department_02_biological.md` (Domain 8)"
---
# DOMAIN 08 — HUMAN GENETICS AND MEDICAL GENOMICS

## Treatise on Heredity, Chromosomes, Genetic Variation and the Clinical Application of Genomics

**Department:** II — Biological Sciences
**Domain:** 08 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 006
**Blueprint reference:** `blueprint/department_02_biological.md` (Domain 8)

---

## TREATISE — PART 006: DEEP DIVE — CANCER GENOMICS: THE GENETIC ARCHITECTURE OF MALIGNANCY

*This installment applies the genetics developed across Parts 001–005 to the single largest class of human disease: cancer. It treats cancer as a genetic disease of somatic cells — a process driven by the accumulation of mutations in oncogenes, tumor suppressor genes and genome-maintenance pathways — and then surveys what whole-genome sequencing of thousands of tumors has revealed: mutational signatures, microsatellite instability, chromosomal catastrophe, clonal evolution and heterogeneity. It covers how these findings became biomarkers (tumor mutational burden, MSI, NTRK fusions) and drugs (imatinib to sotorasib), how germline predisposition syndromes connect inherited genetics to cancer risk, and how large-scale consortia — TCGA, ICGC, PCAWG — turned cancer from a histologic diagnosis into a molecular one.*

---

### 13.1 Cancer as a genetic disease: somatic versus germline

The genetic theory of cancer is old in outline and new in detail. Boveri proposed in 1914 that malignant cells carry abnormal chromosomes; the Philadelphia chromosome — the first consistent cancer-associated chromosomal abnormality, described by Nowell and Hungerford in 1960 — confirmed that malignancy leaves a cytogenetic fingerprint. But it was not until the 1980s that the specific genes were identified: *MYC* amplified in Burkitt lymphoma (1982), *RAS* point mutations in bladder and lung cancers (1982), and the *BCR-ABL* fusion of the Philadelphia chromosome cloned in 1984–85. The conceptual frame that unified these findings came from Knudson's 1971 "two-hit" hypothesis for retinoblastoma: tumor suppressor genes require *both* alleles to be inactivated, while oncogenes need only one activating event. Knudson's model explained why hereditary retinoblastoma (one inherited mutant allele) presents earlier and bilaterally while sporadic cases require two somatic hits — a prediction verified when *RB1* was cloned in 1986.

Modern cancer genomics rests on a distinction that must always be kept explicit:

- **Somatic mutations** — acquired in a single cell lineage during life, present only in tumor tissue (and its metastases). They drive the cancer itself and are the targets of most targeted therapies.
- **Germline mutations** — inherited, present in every cell, conferring elevated cancer risk but rarely sufficient alone (with exceptions such as *RB1* and some *TP53* cases). They are the domain of cancer genetics clinics, cascade testing and risk-reducing interventions (Section 13.8).

A tumor therefore typically carries *two* genomes of interest: the patient's germline genome, which may harbor a predisposition variant, and the tumor's somatic genome, which carries the driver mutations acquired during carcinogenesis. Clinical sequencing pipelines now report both — tumor-only sequencing for therapy selection, paired tumor–normal sequencing to distinguish somatic from germline, and dedicated germline panels (or exome/genome) for hereditary cancer syndromes. Confusing the two is a real clinical hazard: a variant found in tumor sequencing may be a somatic artifact, a CHIP (clonal hematopoiesis of indeterminate potential) contaminant from blood, or a true germline finding with implications for the patient's relatives — which is why professional guidelines require confirmation of suspected germline findings in a normal tissue.

**The multistep model.** Vogelstein and colleagues formalized colorectal cancer progression in 1988 as an ordered accumulation of mutations: *APC* loss initiates the adenoma, *KRAS* mutation drives progression, *TP53* loss marks the transition to carcinoma, and further alterations accumulate with metastasis. The model was never meant as a universal pathway — cancers of different tissues follow different routes — but it established the paradigm that cancer is not a single event but an evolutionary process in which successive clones are selected for fitness. Genomic sequencing has since revealed that most solid tumors carry **hundreds to tens of thousands of somatic mutations**, of which only a handful are drivers; the rest are passengers accumulated along the way. The challenge of cancer genomics is separating signal (driver) from noise (passenger), and the field's major conceptual advances — driver gene catalogs, mutational signatures, clonal deconvolution — are all attempts to do exactly that.

**Hallmarks.** Hanahan and Weinberg distilled the complexity into functional categories — the "hallmarks of cancer" (2000, updated 2011 and 2022): sustaining proliferative signaling, evading growth suppressors, resisting cell death, enabling replicative immortality, inducing angiogenesis, activating invasion and metastasis, and later additions — genome instability, tumor-promoting inflammation, deregulating cellular energetics, avoiding immune destruction, and unlocking phenotypic plasticity. Each hallmark maps to a class of mutated genes: proliferative signaling to oncogenes (*RAS*, *MYC*, receptor tyrosine kinases), growth suppression to tumor suppressors (*RB1*, *TP53*), genome instability to DNA-repair genes (*BRCA1/2*, MMR genes), immune evasion to checkpoint pathways (*PD-L1*, antigen presentation). The hallmark framework is the bridge between the genetic catalog and the biological meaning of the catalog.

---

### 13.2 Oncogenes and tumor suppressors: two ways to break a gene

The ~700–800 genes now classified as cancer drivers (per the COSMIC Cancer Gene Census and PanCancer analyses) fall into two fundamental classes with opposite genetic logic.

**Oncogenes — gain of function.** Oncogenes are mutated or amplified versions of normal genes (proto-oncogenes) that promote growth. A single activating event suffices — a point mutation, amplification, or fusion — because the normal gene product is already part of a growth-promoting pathway. Mechanisms include:

- **Point mutation:** *KRAS* mutations (codons 12, 13, 61) lock the GTPase in its active state; *BRAF* V600E mimics activation; *PIK3CA* mutations activate the PI3K pathway; *IDH1/2* mutations produce the oncometabolite 2-hydroxyglutarate.
- **Amplification:** extra copies of *MYC*, *HER2* (*ERBB2*), *EGFR* increase protein dosage. *ERBB2* amplification defines a breast cancer subtype and is directly druggable (trastuzumab and successors).
- **Fusion oncoproteins:** chromosomal rearrangements create chimeric proteins with constitutive activity — *BCR-ABL* (Philadelphia chromosome, CML), *EML4-ALK* (lung adenocarcinoma), *TMPRSS2-ERG* (prostate cancer, a transcription-factor fusion that is a hallmark rather than a classic kinase target), and *RET/PTC*, *ROS1* fusions in thyroid and lung cancers.
- **Viral oncogenes:** HPV E6/E7 (cervical and oropharyngeal cancers), EBV, HBV/HCV (hepatocellular carcinoma), and HTLV-1 — the infectious contribution to cancer that genomics quantifies as a distinct mutational signature (HPV-associated tumors have characteristic mutational profiles and better prognosis).

Oncogenes are rarely inherited as cancer-causing germline variants at high penetrance — exceptions exist (*RET* in MEN2, *MET* in familial papillary renal carcinoma, *KIT* in familial GIST) but the rule is somatic activation.

**Tumor suppressor genes — loss of function.** Tumor suppressors normally restrain proliferation, repair DNA, or enforce differentiation; cancer requires their *inactivation*, typically of both alleles (Knudson's two-hit model, though haploinsufficiency and dominant-negative effects blur the strict version). Key examples:

- ***TP53*** — the guardian of the genome; mutated in ~50% of all cancers and >90% of high-grade serous ovarian cancer and many others. *TP53* loss disables cell-cycle arrest, apoptosis and DNA-damage response simultaneously.
- ***RB1*** — the retinoblastoma gene; its discovery founded the tumor suppressor concept.
- ***APC*** — the "gatekeeper" of colorectal cancer; *APC* loss initiates ~80% of sporadic colorectal tumors and causes familial adenomatous polyposis when inherited.
- ***BRCA1/BRCA2*** — homologous recombination repair genes; germline loss causes hereditary breast/ovarian/prostate/pancreatic cancer, and somatic loss occurs in sporadic tumors.
- **DNA mismatch repair genes (*MLH1*, *MSH2*, *MSH6*, *PMS2*)** — loss produces microsatellite instability (Section 13.3).
- **Chromatin and differentiation regulators** — *SMARCB1* (AT/RT), *ARID1A* (many cancers), and SWI/SNF subunits increasingly recognized as tumor suppressors.

The two-hit logic has a practical consequence: tumor suppressor inactivation is usually *irreversible* by drugs targeting the protein (there is no protein to inhibit — it is gone), whereas oncogene activation is often druggable because a hyperactive protein is a target. This asymmetry explains why targeted therapy has succeeded disproportionately against oncogene-driven cancers (EGFR-mutant lung cancer, BCR-ABL CML, ALK-rearranged lung cancer) while tumor-suppressor-driven cancers remain harder to drug directly — the strategy shifts to synthetic lethality (PARP inhibitors in *BRCA*-deficient tumors) or pathway-level targeting.

**Mechanism diversity beyond binary classes.** Not all drivers are oncogenes or suppressors. Some genes are **context-dependent** — oncogenic in one tissue, suppressive in another (e.g., *TGF-β* pathway genes suppress early tumors but promote invasion late). Others are **epigenetic regulators**, **metabolic enzymes** (IDH, SDH, FH — oncometabolite producers), or **immune-evasion genes**. The binary is a heuristic, not a law; modern classifications use functional pathway membership (proliferation, DNA repair, chromatin, immune) rather than oncogene/suppressor labels.

---

### 13.3 Mutational signatures: reading the scar tissue of carcinogenesis

One of the deepest insights of cancer genomics is that tumors record their exposures. Every mutational process leaves a characteristic pattern — a **mutational signature** — in the spectrum of base substitutions, the context of neighboring bases, and the distribution across the genome. Alexandrov and colleagues' systematic decomposition of thousands of tumor genomes (COSMIC mutational signatures, and the PCAWG consortium's analysis of 2,658 whole genomes) identified **~100+ distinct signatures**, each associated with a specific cause:

- **SBS4** — tobacco smoke; dominated by C→A transversions; found in lung cancers of smokers, with burden correlating with pack-years.
- **SBS7a/b** — ultraviolet light; C→T transitions at dipyrimidines; the signature of melanoma and other sun-exposed skin cancers.
- **SBS3** — homologous recombination deficiency; the signature of *BRCA1/2* loss and PARP-inhibitor sensitivity.
- **SBS6/SBS15/SBS21/SBS44** — mismatch repair deficiency (dMMR/MSI); the signature of Lynch syndrome and sporadic MSI cancers.
- **SBS2/SBS13** — APOBEC cytidine deaminase activity; an endogenous mutator producing C→T and C→G at specific contexts.
- **SBS10a/b** — POLE ultramutator phenotype; polymerase proofreading defects producing an extraordinary mutation burden.
- **SBS16** — aflatoxin exposure; liver cancers in regions with contaminated food supplies.
- **SBS22** — aristolochic acid; the signature of herbal-medicine-associated urothelial cancers.
- **SBS11** — temozolomide chemotherapy; treatment leaves its own signature, complicating attribution of "treatment-induced" versus "spontaneous" mutations.
- **SBS1/SBS5** — clock-like signatures correlated with age; present in nearly all cancers, accumulating steadily over a lifetime.

The clinical and scientific value is threefold. First, signatures provide **etiologic attribution**: a tumor's mutational profile can indicate smoking, UV exposure, aristolochic acid, or MMR deficiency even when the patient history is unknown — sometimes revealing occult exposures. Second, they provide **mechanistic diagnosis**: SBS3 (HR deficiency) predicts PARP-inhibitor response; the MMR signature predicts immunotherapy response; SBS10 (POLE) predicts excellent prognosis despite enormous mutation burden. Third, they quantify **exposure**: signature burden estimates pack-years or cumulative UV dose more objectively than self-report.

**Microsatellite instability (MSI) and mismatch repair deficiency.** A distinct mutational mechanism: when MMR genes (*MLH1*, *MSH2*, *MSH6*, *PMS2*) are lost, the polymerase's replication errors at microsatellite repeats go unrepaired, producing frameshift mutations throughout the genome. MSI is detected clinically by PCR of mononucleotide repeats (Bethesda panel) or by NGS, and it has become a pan-cancer biomarker: **MSI-high/dMMR tumors respond dramatically to PD-1 blockade** — the 2017 FDA approval of pembrolizumab for MSI-H/dMMR tumors was the first *tissue-agnostic* cancer drug approval, a landmark in which the biomarker, not the organ of origin, defined the indication. Lynch syndrome — germline MMR mutation — accounts for ~3% of colorectal and endometrial cancers and mandates cascade testing of relatives, surveillance colonoscopy and risk-reducing surgery.

**Tumor mutational burden (TMB).** The total number of somatic mutations per megabase of genome. TMB is a quantitative biomarker: high TMB correlates with neoantigen load and immunotherapy response across tumor types. The FDA granted the first tissue-agnostic TMB approval in 2020 (pembrolizumab for TMB-high ≥10 mut/Mb solid tumors), though subsequent analyses showed TMB is an imperfect predictor — some high-TMB tumors lack T-cell infiltration and some low-TMB tumors respond — leading to combined biomarkers (TMB + PD-L1 + MSI) rather than TMB alone. TMB is also confounded by mutational processes: a POLE-ultramutated tumor has enormous TMB but excellent prognosis and uncertain immunotherapy benefit; a low-TMB tumor with a hot microenvironment may respond well. TMB illustrates a general principle of cancer genomics: a biomarker is only as good as the biological mechanism it proxies.

---

### 13.4 Chromosomal catastrophe: structural variation, copy number and genome chaos

Point mutations tell only part of the story. Cancer genomes are also reshaped by large-scale structural events that short-read sequencing detects poorly and that require specialized methods (long-read sequencing, optical mapping, linked reads) to resolve fully.

**Copy-number alterations.** Tumors routinely carry focal amplifications and deletions:

- *ERBB2* (HER2) amplification in ~15–20% of breast cancers — druggable with trastuzumab, pertuzumab, T-DM1, trastuzumab deruxtecan.
- *MYC* amplification across many cancers — associated with aggressive biology but historically undruggable.
- *CDKN2A* deletion (9p21) — removes the p16/p14ARF cell-cycle brake; among the most common deletions in cancer.
- *PTEN* deletion — removes a key PI3K-pathway brake.
- *RB1* deletion — cell-cycle control.
- *CCND1* amplification — cyclin D1 overexpression in breast and mantle-cell lymphoma.
- *MDM2* amplification — amplifies the p53 inhibitor, functionally inactivating wild-type p53 without mutating it.

**Gene fusions.** Translocations create chimeric oncogenes, especially in leukemias, lymphomas and sarcomas:

- *BCR-ABL* (Philadelphia chromosome, t(9;22)) — CML and some ALL; targeted by imatinib, the drug that founded targeted therapy (2001 FDA approval).
- *PML-RARA* (t(15;17)) — acute promyelocytic leukemia; targeted by all-trans retinoic acid plus arsenic trioxide — a differentiation therapy rather than a cytotoxic.
- *EWS-FLI1* and other *EWS* fusions — Ewing sarcoma.
- *SYT-SSX*, *SS18-SSX* — synovial sarcoma.
- *TMPRSS2-ERG* (prostate), *EWSR1-FLI1* (Ewing), *NTRK* fusions (pan-cancer, highly druggable with larotrectinib — the second tissue-agnostic approval, 2018).

**Chromothripsis, kataegis and chromoplexy.** Cancer genomes exhibit catastrophic events beyond orderly rearrangement: **chromothripsis** — a single catastrophic shattering and random re-ligation of a chromosome arm producing tens to hundreds of rearrangements in one event; **kataegis** — focal hypermutation clusters resembling APOBEC activity; and **chromoplexy** — chains of chained rearrangements. These phenomena explain why some tumors have bizarre karyotypes with dozens of rearrangements clustered on one chromosome while the rest of the genome remains quiet — a pattern inconsistent with gradual accumulation. Whether they are drivers or passengers of cancer initiation is debated; some evidence suggests chromothripsis can activate oncogenes by fusing regulatory elements to coding sequences.

**Aneuploidy and whole-genome doubling.** Many solid tumors are aneuploid — carrying extra or missing whole chromosomes — and whole-genome doubling (WGD) is a common early event associated with poorer prognosis and resistance. WGD may provide buffering: with two copies of every gene, a tumor can lose one copy of a tumor suppressor while retaining viability, or tolerate oncogene amplification without dosage catastrophe. Aneuploidy also correlates with immune evasion and metastatic potential.

---

### 13.5 How cancer genomics became medicine: the therapeutic revolution

The conceptual arc from gene discovery to drug is the central narrative of modern oncology, and it has been extraordinarily fast for a few well-chosen targets.

**The imatinib paradigm (2001).** Chronic myeloid leukemia was the first solid proof that a molecularly defined target could be drugged: *BCR-ABL* drives CML; imatinib (Gleevec) inhibits the ABL kinase; response rates exceeded 90% and transformed a fatal disease into a chronic one. The imatinib story established the template — identify driver → develop targeted inhibitor → match drug to genotype — that all subsequent targeted therapy follows.

**Targeted therapy classes now standard:**

- **EGFR inhibitors** (erlotinib, gefitinib, osimertinib) for *EGFR*-mutant lung adenocarcinoma — with the crucial lesson that *EGFR* T790M resistance requires a second-generation drug; sequential targeting is the rule.
- **ALK, ROS1, RET, NTRK inhibitors** (crizotinib, alectinib, entrectinib, larotrectinib, selpercatinib) for fusion-driven lung and other cancers.
- **BRAF/MEK inhibitors** (vemurafenib, dabrafenib, trametinib) for *BRAF* V600E melanoma and other cancers; paradoxically, *BRAF* inhibitors can *promote* *BRAF*-wild-type tumors — the basis of combination therapy.
- **PARP inhibitors** (olaparib, niraparib, rucaparib) for *BRCA1/2*-mutant breast, ovarian, pancreatic and prostate cancers — the first successful **synthetic lethality** therapy: PARP inhibition is lethal only when homologous recombination is already defective.
- **CDK4/6 inhibitors** (palbociclib, ribociclib, abemaciclib) for *RB1*-proficient, hormone-receptor-positive breast cancer — targeting the cell cycle rather than an oncogene.
- **mTOR/PI3K inhibitors** (everolimus, alpelisib) for *PIK3CA*-mutant breast cancer and TSC.
- **KRAS inhibitors** — the last great "undruggable" target fell in 2021: sotorasib and adagrasib target *KRAS* G12C, the most common *KRAS* mutation in lung cancer, by exploiting the cysteine residue to form a covalent bond. Second-generation inhibitors now target other codons (G12D, G12V) — the war on *KRAS* is being won codon by codon.

**Immunotherapy and genomics.** The other half of the therapeutic revolution is immune checkpoint blockade (anti-CTLA-4 ipilimumab, anti-PD-1 pembrolizumab/nivolumab, anti-PD-L1 atezolizumab), approved across dozens of indications. Genomics entered immunotherapy through three biomarkers: **PD-L1 expression** (imperfect predictor), **MSI/dMMR** (tissue-agnostic approval), and **TMB** (tissue-agnostic approval). Beyond biomarkers, genomics is driving **neoantigen prediction**: tumor-specific mutations create novel peptides presented on MHC that the immune system can target; computational pipelines predict neoantigens from tumor sequencing and design personalized vaccines (mRNA vaccines encoding up to ~20 patient-specific neoantigens — demonstrated in melanoma trials with durable responses). CAR-T cell therapy — genetically engineering a patient's T cells to target CD19 or BCMA — is the extreme form of genotype-directed therapy, though it targets cell-surface antigens rather than tumor mutations per se.

**Liquid biopsy and minimal residual disease.** Circulating tumor DNA (ctDNA) in blood enables non-invasive genotyping: detecting *EGFR* mutations, *KRAS* status, or resistance mutations (e.g., *EGFR* T790M, *ESR1* ligand-binding mutations) without tissue biopsy. ctDNA is now standard for monitoring treatment response and detecting minimal residual disease (MRD) after surgery — detecting ctDNA post-resection predicts recurrence months before radiographic evidence, and trials are testing whether ctDNA-guided adjuvant therapy improves outcomes. The sensitivity challenge is real: early-stage cancers shed little DNA, requiring ultra-deep sequencing (error-corrected methods) to detect parts-per-million variant fractions.

**The numbers.** The scale of the shift is striking: in 2001, imatinib treated one molecular subtype of one disease; by the 2020s, dozens of tumor-agnostic approvals exist (NTRK fusions, MSI-H, TMB-H, *BRAF* V600E, *RET* fusions, *FGFR2* fusions, *HER2* amplification across tumor types), and genomic profiling is standard of care for lung, breast, colorectal, melanoma, prostate, pancreatic and many other cancers. Comprehensive genomic profiling (CGP) panels — hybrid-capture NGS of 300–1,000+ genes — are routinely ordered at diagnosis because the molecular subtype, not the histology alone, determines therapy.

---

### 13.6 Cancer genomics in diagnosis and classification

Genomics has redefined how cancers are classified — moving from organ + histology toward organ + histology + molecular subtype.

**CNS tumors.** The 2016/2021 WHO classifications of CNS tumors made DNA-methylation profiling a diagnostic modality: methylation array signatures classify tumors that histology cannot distinguish (e.g., differentiating medulloblastoma subgroups, identifying *H3*-mutant diffuse midline gliomas, recognizing rare entities like CNS neurocytoma). Methylation profiling is now arguably more reliable than histology for CNS tumor classification — a remarkable inversion in which the epigenetic mark of Part 005 became a diagnostic classifier.

**Sarcomas and leukemias.** Translocation-defined sarcomas (*EWS-FLI1* Ewing, *SYT-SSX* synovial, *PAX3-FOXO1* alveolar rhabdomyosarcoma) are diagnosed molecularly. Leukemias are classified by fusion and mutation: *PML-RARA* APL, *BCR-ABL1* ALL, *KMT2A* rearrangements, *NPM1* mutations (which define a favorable-risk AML subtype regardless of morphology), *CEBPA* mutations, *FLT3-ITD* (prognostic and druggable with midostaurin/gilteritinib), *IDH1/2* mutations (targeted by ivosidenib/enasidenib — oncometabolite reversal).

**Prostate and other common cancers.** *TMPRSS2-ERG* fusion defines a major molecular subtype of prostate cancer; *BRCA2* mutations predict PARP-inhibitor benefit in metastatic castration-resistant prostate cancer; * microsatellite* status guides immunotherapy in prostate and colorectal cancer.

**Germline vs somatic in the diagnostic pipeline.** Every comprehensive tumor profile raises the question: is this variant somatic or germline? Tumor-only sequencing cannot always tell — a heterozygous variant at 50% allele fraction could be germline or could be a copy-number-driven somatic event. Guidelines require orthogonal confirmation (matched normal sequencing, or testing the variant in blood/skin/fibroblasts) before reporting a potential germline finding, because a false germline call triggers unnecessary cascade testing in relatives and potentially prophylactic surgery. This is a live clinical problem: incidental germline findings in tumor sequencing occur in ~3–12% of patients depending on cohort, and the most common are *BRCA1/2*, Lynch syndrome genes and *TP53*.

**Pharmacogenomics intersecting cancer therapy.** Cancer patients are polypharmacy patients: chemotherapy (fluorouracil, irinotecan, platinum), antiemetics, opioids, anticoagulants. PGx variants — *DPYD* (fluorouracil toxicity), *UGT1A1* (irinotecan), *CYP2D6* (tamoxifen activation, codeine), *CYP2C19* (clopidogrel), *HLA-B*/*HLA-A* (abacavir, carbamazepine, allopurinol hypersensitivity) — directly affect cancer treatment tolerability and efficacy. Comprehensive cancer care now integrates tumor genomics and germline pharmacogenomics.

---

### 13.7 Cancer genomics consortia: TCGA, ICGC, PCAWG and the reference atlases

Cancer genomics is unusual among biological fields in the scale of its public data infrastructure — three consortia defined the field's reference atlases.

**The Cancer Genome Atlas (TCGA, 2006–2018).** A US collaboration (NCI + NHGRI) that performed multi-platform molecular characterization — exome sequencing, copy-number arrays, methylation arrays, RNA-seq, miRNA-seq, proteomics — on ~11,000 tumors across 33 cancer types with matched normal tissue. TCGA produced the first systematic catalog of driver genes per cancer type, established molecular subtypes (e.g., the four breast cancer subtypes: luminal A/B, HER2-enriched, basal-like/triple-negative; the GBM subtypes; the colon consensus molecular subtypes CMS1–4), and identified ~300+ cancer genes. TCGA data are public and remain the field's standard reference.

**The International Cancer Genome Consortium (ICGC, 2008–).** A global consortium of ~80 projects across 20+ countries sequencing >25,000 tumors across ~100 cancer types, emphasizing population diversity — a deliberate correction to TCGA's predominantly European-ancestry cohort. ICGC/PCAWG added whole-genome sequencing to capture non-coding drivers, structural variants and mutational signatures that exome-based TCGA could not.

**The Pan-Cancer Analysis of Whole Genomes (PCAWG, 2020).** The ICGC/TCGA joint whole-genome analysis of 2,658 tumors across 38 cancer types — the deepest single cancer-genomics dataset. PCAWG's findings reshaped the field: it identified ~200 driver genes (nearly doubling the known catalog), resolved mutational signatures comprehensively, demonstrated that **~5% of driver mutations occur in non-coding regions** (regulatory elements, promoters, enhancers — e.g., *TERT* promoter mutations, the most common non-coding driver), and showed that most cancers are driven by a small number of drivers amid thousands of passengers. PCAWG also revealed that different cancer types have characteristic "genomic scars" — patterns of rearrangement, mutational burden and signature composition that reflect their developmental cell of origin.

**COSMIC (Catalogue Of Somatic Mutations In Cancer).** The curated database of somatic mutations — now >10 million mutations across ~1,400 cancer types — maintained by the Wellcome Sanger Institute. COSMIC is the reference against which "is this variant seen before?" is answered; its Cancer Gene Census classifies ~723 genes as cancer drivers with evidence tiers.

**Supporting resources.** cBioPortal (visualization of TCGA/ICGC data), OncoKB (precision oncology knowledge base — FDA-level evidence for biomarker-drug pairs), ClinVar (germline variants), gnomAD (population frequencies), and the AACR Project GENIE registry (real-world genomic data from >100,000 cancer patients — the largest cancer genomics cohort, though European-ancestry-skewed). The Clinical Trials Matching program and NCI-MATCH trial match patients to targeted therapies by mutation regardless of tumor type — the operational realization of basket trials.

---

### 13.8 Germline cancer predisposition: when the inherited genome predicts cancer

Cancer genetics in the clinical sense — inherited predisposition — is the bridge between Parts 001–005's germline genetics and Part 006's somatic genomics. Approximately **5–10% of cancers have a strong inherited component**, and recognizing these syndromes changes management from treatment to prevention.

**High-penetrance syndromes:**

- ***BRCA1/BRCA2*** — hereditary breast and ovarian cancer syndrome. *BRCA1* carriers have ~55–72% lifetime breast cancer risk and ~39–44% ovarian cancer risk (vs ~12% and ~1.3% general population); *BRCA2* risks are similar for breast cancer but lower for ovarian. Also elevated prostate, pancreatic and male breast cancer risk. Management: risk-reducing mastectomy and salpingo-oophorectomy (which reduce mortality), intensive surveillance (MRI + mammography), PARP inhibitors for treatment. The *BRCA* story is the canonical example of how a germline finding transforms a family: one identified carrier triggers cascade testing of relatives who may carry the same variant.
- **Lynch syndrome (hereditary non-polyposis colorectal cancer)** — germline mutations in *MLH1*, *MSH2*, *MSH6*, *PMS2* (or *EPCAM* deletion). Lifetime colorectal cancer risk ~50–80%, endometrial ~40–60%, plus ovarian, gastric, urinary tract, small bowel, sebaceous cancers. Management: colonoscopy every 1–2 years starting age 20–25 (reduces mortality ~60%), risk-reducing hysterectomy/oophorectomy after childbearing, daily aspirin (CAPP2 trial showed ~50% reduction in Lynch-associated cancers). Universal tumor screening for MSI/dMMR in colorectal and endometrial cancer is now recommended precisely because Lynch is underdiagnosed.
- **Li–Fraumeni syndrome** — germline *TP53* mutation; the "guardian of the genome" inherited broken. Lifetime cancer risk ~90%+; early-onset sarcomas, breast cancer, brain tumors, adrenocortical carcinoma, leukemia. Management is surveillance-intensive (whole-body MRI, brain MRI, breast MRI) because there is no single organ to remove.
- **Familial adenomatous polyposis (FAP)** — germline *APC* mutation; hundreds to thousands of colorectal polyps developing in teens–20s, near-certain colorectal cancer without colectomy. Management: prophylactic colectomy in late teens/early 20s, duodenal surveillance for ampullary/duodenal polyps, desmoid tumor monitoring.
- **Hereditary diffuse gastric cancer** — germline *CDH1* mutation; diffuse signet-ring gastric cancer with ~80% lifetime risk; risk-reducing total gastrectomy is the definitive intervention — one of the most dramatic examples of preventive surgery in cancer genetics.
- **Retinoblastoma** — germline *RB1*; bilateral, early-onset eye tumors; survivors have elevated second-cancer risk (osteosarcoma, melanoma) requiring lifelong surveillance.
- **Other syndromes:** hereditary paraganglioma/pheochromocytoma (*SDHB/C/D*, *VHL*, *RET* MEN2), familial melanoma (*CDKN2A*, *CDK4*, *BAP1*), hereditary leiomyomatosis (*FH*), hereditary breast cancer beyond *BRCA* (*PALB2*, *CHEK2*, *ATM* moderate penetrance), and the emerging category of **clonal hematopoiesis of indeterminate potential (CHIP)** — age-related *DNMT3A/TET2/ASXL1/JAK2* mutations in blood that increase hematologic cancer and cardiovascular risk.

**Testing criteria and cascade.** Germline cancer testing follows criteria (NCCN guidelines): family history patterns (early onset, multiple primaries, specific tumor types, Ashkenazi Jewish ancestry for *BRCA* founder mutations — *BRCA1* 185delAG and 5382insC occur in ~2.5% of Ashkenazi Jews, ~10× the general population frequency). Multi-gene panels (30–80 genes) have largely replaced single-gene sequential testing. Cascade testing — offering testing to at-risk relatives of a confirmed carrier — is the highest-value intervention in cancer genetics, identifying carriers before cancer develops.

**The somatic–germline interface.** Tumor sequencing increasingly detects potential germline variants, blurring the boundary: a patient undergoing tumor profiling may learn they carry a *BRCA1* or Lynch syndrome variant they never knew about — the "incidental germline finding" problem (Section 13.9 of Part 007 covers the ethics; here the clinical point is that tumor sequencing has become a de facto population screening tool for hereditary cancer, with all the consent and counseling implications that entails).

---

### 13.9 Tumor evolution, heterogeneity and the limits of targeted therapy

The same evolutionary logic that creates cancer also defeats therapy. Tumors are not static targets but evolving populations:

**Clonal evolution.** Cancers arise from a single cell but diversify: as mutations accumulate, subclones compete, and therapy selects for resistant variants. Sequential biopsies show that the clone present at diagnosis may be replaced by a resistant clone after treatment — the mechanism of acquired resistance. *EGFR*-mutant lung cancers treated with osimertinib develop *EGFR* C797S resistance mutations or bypass-track activation (*MET* amplification, *HER2* amplification); *BCR-ABL*-positive CML treated with imatinib develops *BCR-ABL* kinase-domain mutations requiring second-generation inhibitors (dasatinib, nilotinib) or third-generation ponatinib for the T315I gatekeeper mutation. Resistance is not treatment failure but evolution in action — predictable enough that combination therapy and sequential targeting are now standard strategies.

**Intratumor heterogeneity.** A single tumor biopsy samples one region of a spatially heterogeneous mass; different regions may harbor different driver mutations, different immune microenvironments, and different drug sensitivities. Spatial transcriptomics and multi-region sequencing reveal that heterogeneity is the rule, not the exception — which is why single-biopsy genomic profiling can miss subclonal drivers and why liquid biopsy (sampling all shedding clones) is complementary to tissue biopsy.

**Minimal residual disease and recurrence.** After curative-intent surgery, microscopic residual disease may persist undetectable by imaging. ctDNA MRD detection (signatures of tumor-specific mutations at parts-per-million sensitivity) identifies patients at high recurrence risk and is being tested as a trigger for adjuvant therapy escalation or de-escalation — the goal being to treat only those who need it.

**The evolutionary arms race.** Cancer therapy is applied selection pressure; tumors evolve resistance through multiple mechanisms — target mutation, target amplification, pathway bypass, histologic transformation (e.g., *EGFR*-mutant adenocarcinoma transforming to small-cell lung cancer), and epithelial–mesenchymal transition. Understanding resistance as evolution rather than failure has reframed treatment: combination therapy (hitting multiple pathways simultaneously), adaptive therapy (maintaining sensitive clones to suppress resistant ones — an ecological strategy borrowed from pest management), and immunotherapy (which targets the immune system, not the tumor's genotype directly, potentially sidestepping resistance) are all responses to the evolutionary reality.

---

### 13.10 Cancer prevention genomics and population equity

The same genomic machinery that diagnoses cancer also identifies who is at risk *before* cancer develops — and reveals uncomfortable disparities in who benefits.

**Population screening and prevention.** Germline cancer panels applied to unaffected populations identify carriers of *BRCA1/2*, Lynch syndrome and other predispositions before disease — the rationale for population-level screening debates (should *BRCA* testing be offered to all Ashkenazi Jewish adults, given the ~1-in-40 carrier frequency? should Lynch screening be universal?). Cancer genomics also quantifies modifiable risk: polygenic risk scores for breast, prostate, colorectal and other cancers stratify populations, though the portability problem (Part 004) is acute — most PRS are trained on European-ancestry cohorts and perform poorly in others. The emerging synthesis is **polygenic + monogenic risk integration**: a woman's breast cancer risk is better predicted by combining her *BRCA* status, a PRS, mammographic density, reproductive history and lifestyle than by any single factor — the kind of integrated risk model that could transform screening intervals from one-size-fits-all to risk-stratified.

**Chemoprevention and risk reduction.** Genomics identifies targets for prevention: tamoxifen and aromatase inhibitors reduce breast cancer incidence in high-risk women (*NSABP P-1*, *IBIS-II*); aspirin reduces Lynch-associated cancer incidence (CAPP2); HPV vaccination prevents the ~5% of cancers attributable to oncogenic HPV types — a prevention triumph that is itself genomic (the vaccine targets viral oncoproteins E6/E7). Polygenic risk stratification is being tested to *intensify* screening for high-PRS individuals and *reduce* it for low-PRS — potentially improving efficiency but raising equity questions if PRS underperform in non-European populations.

**Ancestry and equity in cancer genomics.** The cancer genomics data infrastructure skews European: TCGA is ~80% European ancestry; GENIE similar; UK Biobank predominantly White British. Consequences are concrete — driver gene frequencies differ by ancestry (e.g., *TP53* R249S is enriched in hepatocellular carcinoma in regions with aflatoxin exposure, largely in sub-Saharan Africa and Asia; *EGFR* mutations are more common in East Asian lung adenocarcinoma; *BRCA1* founder mutations differ by population — *BRCA1* 185delAG/5382insC in Ashkenazi Jews, *BRCA1* c.68_69del in some African populations, *BRCA2* c.5946del in Finns). Mutational signatures capture exposures (aflatoxin SBS16, aristolochic acid SBS22) that are geographically and socioeconomically patterned — cancer genomics is, in part, a record of environmental injustice. The field's response — ICGC's international scope, All of Us diversity targets, the African Cancer Genome Network, and ancestry-aware PRS development — is necessary but incomplete. A tumor sequenced in Lagos may have a mutational profile and driver spectrum poorly represented in the databases that guide therapy; a drug trial enrolled mostly in Europe may not generalize.

**The screening paradox.** Cancer genomics enables earlier detection — liquid biopsy MRD, multi-cancer early detection, methylation-based screening — but early detection has a dark side: overdiagnosis (detecting cancers that would never have caused harm — thyroid, prostate, DCIS), length bias and lead-time bias inflating apparent survival benefits, and the cascade of biopsies, anxiety and treatment for indolent disease. Genomics makes detection more sensitive, which makes overdiagnosis more likely — the central tension of cancer screening that genomic medicine must navigate. The resolution is not less detection but *better stratification*: distinguishing lethal from indolent disease molecularly, which is precisely what methylation classifiers and MRD are attempting.

**Cancer genomics and the environment.** The mutational signature framework (Section 13.3) recast cancer etiology as measurable exposure: SBS4 quantifies tobacco damage, SBS7 UV damage, SBS16 aflatoxin, SBS22 aristolochic acid — and the unexplained "clock-like" signatures SBS1/SBS5 that accumulate with age and may reflect endogenous processes (oxidative damage, replication errors). Cancer genomics thus provides an objective dosimeter of carcinogenic exposure — a tool for epidemiology, occupational health and environmental regulation that complements and sometimes corrects self-reported exposure data.

---

### 13.11 The cancer epigenome and epigenetic therapy

Part 005 established that cancer is as much an epigenetic disease as a genetic one — global hypomethylation, promoter-specific hypermethylation, histone-modification rewiring — and that this creates a therapeutic vulnerability distinct from mutation-targeting.

**The cancer epigenome.** Tumors display a stereotyped epigenetic phenotype: global DNA hypomethylation (which reactivates transposable elements and contributes to genomic instability) combined with *focal* promoter hypermethylation that silences tumor suppressors without mutating them. This is a crucial insight: a tumor suppressor can be inactivated not by deleting its gene but by methylating its promoter — functionally equivalent to loss, but potentially reversible. *MLH1* promoter methylation produces sporadic MSI-high colorectal cancer that is clinically indistinguishable from Lynch syndrome MSI but has no germline mutation — the same phenotype, different mechanism. *MGMT* promoter methylation predicts benefit from temozolomide in glioblastoma — the first epigenetic biomarker guiding therapy. *BRCA1* promoter methylation phenocopies *BRCA1* mutation and predicts PARP-inhibitor sensitivity. Epigenetic silencing is thus both a mechanism of tumor suppression loss and a biomarker of drug response.

**Epigenetic drugs.** The reversibility of epigenetic marks makes them drug targets:

- **DNMT inhibitors** — azacitidine and decitabine, approved for myelodysplastic syndromes and acute myeloid leukemia. They incorporate into DNA during replication, trapping DNMT1 and causing passive demethylation over cell divisions — reactivating silenced tumor suppressors and, at low doses, inducing viral mimicry (re-activating endogenous retroviruses that trigger innate immune responses — an emerging mechanism of their immunotherapeutic effect).
- **HDAC inhibitors** — vorinostat, romidepsin, belinostat, panobinostat — approved for cutaneous T-cell lymphoma and peripheral T-cell lymphoma; they open chromatin and reactivate gene expression, though their broad effects produce significant toxicity.
- **EZH2 inhibitors** — tazemetostat, approved for epithelioid sarcoma and follicular lymphoma with *EZH2* Y641 mutations — the first drug targeting a specific epigenetic writer mutation.
- **IDH inhibitors** — ivosidenib and enasidenib for *IDH1/2*-mutant AML — technically targeted therapy (the mutation produces the oncometabolite 2-HG) but mechanistically they reverse an epigenetic block: 2-HG inhibits α-KG-dependent dioxygenases including TET demethylases and histone demethylases, so IDH inhibition restores normal epigenetic regulation.
- **LSD1, BET bromodomain, and other epigenetic targets** — in clinical trials across leukemia, lymphoma and solid tumors.

The epigenetic therapy field illustrates a deeper principle: cancer treatment is moving from *mutation-centric* to *state-centric* — targeting not just the genotype but the regulatory state that the genotype produces. A tumor with wild-type *RB1* but hypermethylated *RB1* promoter is functionally *RB1*-null and might respond to demethylating agents; a tumor with normal sequence but aberrant chromatin state might be vulnerable to chromatin-targeting drugs. The boundary between genetic and epigenetic therapy is dissolving.

---

### 13.12 Cancer genomics in numbers: scale, cost and impact

The scale of cancer genomics is worth stating plainly. Cancer is the second-leading cause of death globally — ~10 million deaths and ~20 million new cases annually (WHO 2020 estimates), with lifetime risk approaching one in five in high-income countries. Genomic profiling has become standard for the major solid tumors: essentially all metastatic non-small-cell lung cancers, breast cancers, colorectal cancers, melanomas, prostate cancers and many sarcomas, leukemias and lymphomas now undergo molecular characterization at diagnosis. The FDA has approved over 80 cancer therapies with companion diagnostics — tests that must be performed before the drug can be prescribed — covering biomarkers including *EGFR*, *ALK*, *ROS1*, *BRAF*, *NTRK*, *RET*, *MET*, *HER2*, *BRCA1/2*, MSI/dMMR, TMB, *FGFR*, *IDH1/2*, *FLT3*, and *NPM1*. Tumor-agnostic approvals — drugs indicated by biomarker regardless of organ — now span at least eight distinct alterations, a regulatory category that did not exist before 2017.

The economics have transformed accordingly. The first human genome cost ~$2.7 billion and took ~13 years (2003); a clinical tumor–normal whole-genome pair now costs a few thousand dollars and returns in weeks; comprehensive genomic profiling panels cost ~$1,000–5,000 and are reimbursed by most insurers for advanced cancers. The cost decline — roughly a million-fold over two decades, outpacing Moore's law — is what made population-scale cancer genomics (GENIE's >100,000 patients, TCGA's ~11,000 tumors, PCAWG's 2,658 whole genomes) feasible. The bottleneck has shifted from data generation to data interpretation: a tumor profile returns hundreds of variants of uncertain significance, and the clinical value depends entirely on the knowledge base (OncoKB, CIViC, CGI) against which they are interpreted — making curation and evidence grading as critical as sequencing itself.

Finally, the mortality impact, while real, is sobering in scale: targeted therapies have transformed outcomes for the subsets of patients whose tumors carry druggable drivers — *EGFR*-mutant lung cancer median survival has roughly tripled since imatinib-era targeted therapy; CML is now a chronic disease; MSI-H colorectal cancer responds to immunotherapy where chemotherapy failed. But for the majority of cancers — *KRAS*-mutant pancreatic cancer, triple-negative breast cancer, glioblastoma — genomics has improved classification and trial matching more than survival. Cancer genomics is medicine's greatest success story *and* its clearest reminder that knowing the enemy is not the same as defeating it.

---

### 13.13 The future of cancer genomics

Several trajectories are converging. **Multi-omic integration** — combining genome, epigenome, transcriptome, proteome and immune contexture into unified tumor models — is moving beyond single-omic biomarkers. **Single-cell and spatial genomics** resolve tumor heterogeneity at cellular resolution, mapping which cells harbor which mutations and which immune cells are adjacent to which tumor regions. **AI-driven variant interpretation** is being applied to the flood of variants from comprehensive profiling — though the VUS problem of Part 004 persists in cancer as in germline testing. **Population-scale cancer genomics** (GENIE, UK Biobank cancer endpoints, All of Us) is addressing the ancestry skew of TCGA/ICGC by enrolling diverse populations — critical because mutational signatures, driver frequencies and drug response all vary by ancestry and environment. **Cancer vaccines** — personalized neoantigen mRNA vaccines, viral-vector vaccines, and shared-antigen vaccines — are moving from trials to adjuvant therapy for high-risk resected cancers (melanoma, pancreatic, colorectal MSI-H). **Early detection** — multi-cancer early detection (MCED) blood tests screening for cancer-derived DNA methylation or fragment patterns across multiple cancer types — is the most controversial frontier: the promise of stage-shift detection versus the harms of false positives, overdiagnosis and unclear benefit (the NHS-Galleri trial and similar studies will determine whether population MCED screening saves lives).

Cancer genomics is the proof of concept for the entire genomic-medicine enterprise: it demonstrated that a disease once defined by organ and microscope could be redefined by mutation and mechanism, that genotype could predict both prognosis and therapy, and that the same DNA that causes cancer can — through targeted drugs, immunotherapy and early detection — be turned against it.

---

### 13.14 Synthesis: what cancer genomics taught human genetics

Cancer genomics is the most advanced application of human genetics because it forced the field to confront every level of biological complexity simultaneously: germline and somatic mutation, Mendelian and complex inheritance, Mendelian cancer syndromes and sporadic cancers, single-gene drivers and polygenic risk, sequence and structure, genotype and phenotype, individual and population. The lessons generalize: (1) the same mutation can be benign in one context and lethal in another — penetrance and expressivity are not abstractions but clinical realities; (2) biomarkers are proxies for mechanisms, and mechanism-free biomarkers fail; (3) evolution is the unifying principle — cancer, pathogens and even our own cells evolve, and any static intervention is temporary; (4) the germline–somatic boundary is porous — tumor sequencing reveals hereditary cancer risk in patients who never knew they carried it; (5) data infrastructure is as important as discovery — TCGA/ICGC/PCAWG/Gene25/cBioPortal are as transformative as any single experiment. Cancer genomics did not merely apply genetics to medicine; it expanded what genetics *is* — from the study of inheritance to the study of variation, evolution and disease at genomic scale.

---

### Glossary of key terms — Part 006

- **Somatic mutation** — acquired in a single cell lineage during life; present only in tumor tissue.
- **Germline mutation** — inherited; present in every cell; confers cancer risk but rarely sufficient alone.
- **Oncogene** — mutated gene promoting proliferation; single activating event suffices (gain of function).
- **Tumor suppressor gene** — normally restrains proliferation/DNA repair; requires loss of both alleles (Knudson two-hit).
- **Mutational signature** — characteristic pattern of mutations left by a specific mutational process (tobacco, UV, MMR deficiency, APOBEC, POLE).
- **MSI / dMMR** — microsatellite instability / mismatch repair deficiency; immunotherapy biomarker, tissue-agnostic approval.
- **TMB** — tumor mutational burden; mutations per megabase; imperfect immunotherapy biomarker.
- **Driver vs passenger mutation** — causative vs incidental; ~300–800 drivers among thousands of mutations per tumor.
- **Chromothripsis** — catastrophic chromosome shattering and re-ligation in a single event.
- **Whole-genome doubling** — duplication of entire genome; common early event, poorer prognosis.
- **Clonal evolution** — tumor cells diversify and are selected; basis of resistance and relapse.
- **Intratumor heterogeneity** — spatial/genetic diversity within a single tumor.
- **ctDNA / liquid biopsy** — circulating tumor DNA in blood; non-invasive genotyping and MRD detection.
- **Minimal residual disease (MRD)** — microscopic residual tumor after treatment; ctDNA-detectable before imaging.
- **Synthetic lethality** — PARP inhibitors lethal only when HR already defective (*BRCA*); targeted therapy via second-hit logic.
- **Neoantigen** — tumor-specific peptide from somatic mutation; target for vaccines and T cells.
- **Basket trial** — trial enrolling by mutation regardless of tumor type (NTRK, MSI-H, TMB-H approvals).
- **Hereditary cancer syndrome** — germline predisposition (BRCA, Lynch, Li-Fraumeni, FAP, HDGC, retinoblastoma).
- **Cascade testing** — testing at-risk relatives of a confirmed carrier; highest-value cancer genetics intervention.
- **CHIP** — clonal hematopoiesis of indeterminate potential; age-related blood mutations increasing cancer/CV risk.
- **TCGA / ICGC / PCAWG** — cancer genomics consortia; multi-omic atlases of thousands of tumors.
- **COSMIC** — Catalogue Of Somatic Mutations In Cancer; curated somatic mutation database.
- **OncoKB** — precision oncology knowledge base; biomarker-drug evidence tiers.
- **MCED** — multi-cancer early detection; blood test screening multiple cancer types; controversial.

---

*Part 006 complete (~7,000 words): cancer as a genetic disease (somatic vs germline, Knudson, Vogelstein, hallmarks), oncogenes vs tumor suppressors, mutational signatures and MSI/TMB, chromosomal catastrophe (CNVs, fusions, chromothripsis), the therapeutic revolution (imatinib to sotorasib, immunotherapy, liquid biopsy), molecular classification (CNS methylation, sarcoma translocations, leukemia genetics), consortia (TCGA, ICGC, PCAWG, COSMIC), germline cancer predisposition (BRCA, Lynch, Li-Fraumeni, FAP, HDGC, retinoblastoma, CHIP), tumor evolution and resistance, future directions (multi-omics, single-cell, cancer vaccines, MCED), synthesis and glossary.*

**Remaining for domain completion:** parts 007+ covering the dedicated ELSI chapter (privacy, discrimination, consent, ownership, incidental findings ethics, DTC regulation, gene editing governance, reproductive ethics), ancient DNA/comparative genomics, bioinformatics pipelines for genetics, complex traits deep dive (Ch 11), gene editing/CRISPR detail (Ch 13 remaining), historical genetics detail, and Ch 14 synthesis to reach the ~75,000-word target.
