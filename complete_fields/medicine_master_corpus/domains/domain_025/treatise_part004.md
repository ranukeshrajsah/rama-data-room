---
title: "DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_025/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 25 of 100
status: "IN PROGRESS — Part 004 (Deepening Pass: Clinical Applications)"
---
# DOMAIN 25 — MOLECULAR PATHOLOGY AND TRANSLATIONAL PATHOLOGY

## Treatise on the Molecular Diagnosis of Disease and the Translation of Molecular Knowledge to Clinical Care

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 25 of 100
**Status:** IN PROGRESS — Part 004 (Deepening Pass: Clinical Applications)

---

### INTRODUCTION TO PART 004

Part 003 detailed the technical machinery of molecular pathology — sequencing platforms, bioinformatics pipelines, immunohistochemical marker systems, molecular classification frameworks, and liquid-biopsy analytes. This installment addresses the clinical counterpart: how that machinery is deployed in real oncology practice. The organizing arc runs from *testing to treatment* — the precision-oncology workflow that converts a tissue diagnosis into a molecularly informed therapy plan; through the companion diagnostics that link specific biomarkers to specific drugs; through the hereditary cancer syndromes that transform a tumor diagnosis into a family-health intervention; through pharmacogenomics, which personalizes chemotherapy dosing at the germline level; and finally through minimal residual disease, where molecular detection is redefining what "cured" means. The synthesis section draws these threads together and tabulates the actionable biomarker landscape as of this writing, with the caveat that this landscape evolves monthly and requires periodic verification.

---

### 12B. THE PRECISION ONCOLOGY WORKFLOW: FROM TISSUE TO THERAPY

#### 12B.1 The diagnostic cascade

Precision oncology begins not with a molecular test but with a tissue diagnosis. The clinical sequence for a suspected malignancy is:

**Step 1 — Tissue acquisition.** A biopsy (core needle, excisional, or cytology) provides the specimen. Preanalytical quality determines everything downstream: adequate tissue volume, representative tumor content (≥20% for most NGS assays; lower for hotspot PCR), prompt fixation (6–72 hours for breast markers per ASCO/CAP), and proper handling for ancillary studies. A specimen that is entirely consumed by frozen section or that has insufficient tumor cannot be tested — a preventable failure that multidisciplinary tumor boards now track.

**Step 2 — Histologic diagnosis.** Hematoxylin and eosin morphology establishes the tumor type and grade. Immunohistochemistry refines the diagnosis (lineage markers, subtype markers) and provides predictive information (ER/PR/HER2, PD-L1, ALK IHC). This step determines which molecular tests are indicated — a lung adenocarcinoma requires EGFR/ALK/ROS1/etc. testing; a colorectal adenocarcinoma requires KRAS/NRAS/BRAF/MSI testing; a breast carcinoma requires ER/PR/HER2 ± genomic assay.

**Step 3 — Molecular profiling.** NGS panel (tissue or liquid), IHC/ISH for protein-level biomarkers, and/or targeted PCR/FISH for specific alterations. The choice of test is guided by tumor type, stage, specimen quality, and clinical question (predictive vs. prognostic vs. diagnostic). Results return as a molecular report with variants classified by actionability tier.

**Step 4 — Multidisciplinary molecular tumor board (MTB).** Molecular results are interpreted in clinical context: Is the variant actionable? Is the patient eligible for a clinical trial? Is the variant germline (triggering hereditary cancer evaluation)? Is the result consistent with the morphology (could this be a different tumor type — e.g., a *SMARCB1*-deficient tumor misdiagnosed as carcinoma)? MTBs integrate pathology, oncology, genetics, and bioinformatics expertise.

**Step 5 — Therapy selection.** The oncologist selects therapy based on stage, molecular profile, performance status, comorbidities, and patient preference. Targeted therapy (matched to the molecular alteration) vs. chemotherapy vs. immunotherapy vs. combination approaches. For actionable alterations, targeted therapy is generally preferred over chemotherapy.

**Step 6 — Monitoring and resistance surveillance.** Treatment response is monitored clinically and radiographically; serial liquid biopsy (ctDNA) tracks molecular response and detects emerging resistance; tissue re-biopsy at progression characterizes resistance mechanisms and guides next-line therapy.

#### 12B.2 The molecular tumor board as infrastructure

The MTB is the organizational innovation that makes precision oncology work at scale. Its functions: (a) *interpretive* — resolving ambiguous variants, distinguishing passenger from driver, integrating germline findings; (b) *matching* — connecting molecular profiles to available therapies and trials (often via knowledge bases like OncoKB, CIViC, or molecular tumor boards with access to trial matching services); (c) *governance* — ensuring appropriate test utilization, managing incidental findings, coordinating genetic counseling referrals; and (d) *education* — keeping clinicians current with the rapidly evolving actionable landscape. MTBs are increasingly formalized with molecular pathologists, molecular geneticists, bioinformaticians, oncologists, and genetic counselors as core members.

#### 12B.3 Test utilization and the "right test for the right question"

Over-testing and under-testing are both failure modes. Over-testing: ordering WES/WGS when a targeted panel would answer the clinical question; repeating tests on inadequate specimens; testing variants unlikely to be actionable. Under-testing: failing to test a biomarker with an approved therapy; testing the wrong specimen type (e.g., cytology vs. tissue for fusion detection); missing germline implications. Utilization management — ensuring the right test is ordered at the right time on the right specimen — is a pathology quality metric increasingly tracked by laboratories and payers.

---

### 12C. COMPANION DIAGNOSTICS: THE BIOMARKER-DRUG PAIRS

Companion diagnostics are the formalized pairing of a molecular test with a specific therapy — the test is required (or strongly recommended) to identify patients who will benefit from (or be harmed by) the drug. This section details the major established pairs, organized by tumor type. The landscape evolves continuously; specific drug-test approvals should be verified against current regulatory databases (FDA, EMA, NCCN guidelines).

#### 12C.1 Non-small cell lung cancer (NSCLC): the richest CDx landscape

NSCLC is the paradigmatic precision-oncology tumor type, with the largest number of actionable biomarkers and approved targeted therapies:

**EGFR (epidermal growth factor receptor)**: Activating mutations in exons 18–21 (most commonly exon 19 deletions and L858R, ~10–15% of NSCLC in Western populations, ~40–50% in East Asian populations) predict benefit from EGFR tyrosine kinase inhibitors (gefitinib, erlotinib, afatinib, osimertinib). Osimertinib is the preferred first-line agent and covers the T790M resistance mutation. EGFR testing is required before EGFR-inhibitor therapy; wild-type EGFR predicts resistance. Detection by NGS or PCR; IHC does not detect activating mutations (only overexpression, which is not predictive).

**ALK (anaplastic lymphoma kinase) rearrangement**: ~3–7% of NSCLC; *EML4-ALK* fusion (most common) or other *ALK* partners predict benefit from ALK inhibitors (crizotinib, alectinib, brigatinib, lorlatinib). Detection: IHC (D5F3 clone, highly sensitive screening), FISH (break-apart probe), or NGS (DNA or RNA). ALK IHC is the recommended first-line screen in many guidelines; positive IHC reflexes to FISH/NGS confirmation. ALK-positive patients have dramatic responses to ALK inhibitors, often with prolonged progression-free survival.

**ROS1 rearrangement**: ~1–2% of NSCLC; *CD74-ROS1*, *SLC34A2-ROS1*, and other fusions predict benefit from crizotinib, entrectinib, or repotrectinib. Detection: IHC (D4D6 clone, screening), FISH, or NGS. ROS1-positive NSCLC responds to ROS1 TKIs similarly to ALK.

**BRAF V600E**: ~1–3% of NSCLC; predicts benefit from dabrafenib + trametinib combination. Detection by NGS or PCR.

**KRAS G12C**: ~13% of NSCLC; predicts benefit from sotorasib or adagrasib (KRAS G12C inhibitors). Detection by NGS; KRAS testing is also required to exclude anti-EGFR therapy in colorectal cancer.

**MET exon 14 skipping**: ~3–4% of NSCLC; predicts benefit from MET inhibitors (capmatinib, tepotinib). Detection by NGS (RNA-seq preferred; DNA panels may miss splice-site mutations).

**RET rearrangement**: ~1–2%; predicts benefit from selpercatinib or pralsetinib. Detection by NGS (RNA preferred).

**NTRK1/2/3 fusion**: rare (~0.1–0.3%) but highly actionable; predicts benefit from larotrectinib or entrectinib (tumor-agnostic approval). Detection by NGS RNA panel or pan-TRK IHC screening.

**HER2 (ERBB2) mutation/amplification**: emerging target; trastuzumab-deruxtecan approved for HER2-mutant NSCLC. Detection by NGS.

**PD-L1 expression**: IHC (TPS score) predicts benefit from pembrolizumab monotherapy (TPS ≥50%) or combination chemo-immunotherapy (TPS ≥1%). PD-L1 is the only predictive IHC biomarker in NSCLC; it is complementary to, not a substitute for, molecular profiling.

The NSCLC testing paradigm illustrates the multiplex nature of precision oncology: a single tumor type requires testing for 7–10 distinct biomarkers, each with its own assay method (IHC, FISH, PCR, NGS), each predicting a different therapy, and each requiring specific interpretation. Comprehensive NGS panels have become the efficient solution — one assay interrogating all actionable genes simultaneously.

#### 12C.2 Melanoma: BRAF and beyond

**BRAF V600E/K mutation**: ~40–50% of cutaneous melanoma; predicts benefit from BRAF inhibitors (vemurafenib, dabrafenib, encorafenib) combined with MEK inhibitors (cobimetinib, trametinib, binimetinib). BRAF testing is required before BRAF-inhibitor therapy. BRAF mutations also occur in ~10% of colorectal cancer (predicting *resistance* to anti-EGFR therapy and eligibility for BRAF+MEK inhibitor regimens like encorafenib+cetuximab) and in hairy cell leukemia (vemurafenib approved), Langerhans cell histiocytosis, and other tumors — the same mutation has different implications by tumor type.

**Other melanoma biomarkers**: **NRAS** mutations (~20–25%, prognostic, MEK-inhibitor trials); **KIT** mutations/amplifications in mucosal and acral melanoma (~15–20%, imatinib/nilotinib); **NF1** loss (predicts MEK-inhibitor sensitivity in some contexts); **TMB** (tumor mutational burden) as a general immunotherapy biomarker; **PD-L1** (variable predictive value). Melanoma is also the paradigmatic tumor for immune-checkpoint therapy — ipilimumab (anti-CTLA-4), pembrolizumab/nivolumab (anti-PD-1) — where biomarkers are less predictive than in targeted therapy but TMB and PD-L1 provide some guidance.

#### 12C.3 Breast cancer: ER/PR/HER2 and genomic assays

Breast cancer is the most biomarker-dense solid tumor:

**ER/PR**: hormone-receptor-positive breast cancer (~70%) is treated with endocrine therapy (tamoxifen for premenopausal, aromatase inhibitors for postmenopausal). ER IHC positivity (≥1% nuclear staining) defines eligibility; higher Allred/H-scores predict greater benefit. PR co-expression refines prognosis. ESR1 mutations emerge as a resistance mechanism to aromatase inhibitors in metastatic disease (detectable in ctDNA).

**HER2**: HER2-positive breast cancer (~15–20%) is treated with trastuzumab-based regimens; HER2-low (IHC 1+ or 2+/ISH-negative) is eligible for trastuzumab-deruxtecan in metastatic setting; HER2 IHC 3+ or ISH-amplified defines HER2-positive. HER2 testing by IHC and ISH (FISH/CISH) is standardized and required for all invasive breast cancers.

**Genomic assays**: multigene expression signatures stratify recurrence risk and chemotherapy benefit in hormone-receptor-positive, HER2-negative early breast cancer: **Oncotype DX** (21-gene Recurrence Score — predicts chemotherapy benefit; RS <11 low, 11–25 intermediate, >25 high); **MammaPrint** (70-gene signature, binary high/low risk); **Prosigna/PAM50** (intrinsic subtyping + risk of recurrence); **EndoPredict** and **Breast Cancer Index** (prognostic for extended endocrine therapy). These assays use targeted gene-expression measurement (RT-qPCR or nCounter) rather than full RNA-seq, and are validated for specific clinical contexts.

**PIK3CA mutation**: ~40% of HR+/HER2− metastatic breast cancer; predicts benefit from alpelisib (PI3Kα inhibitor) in combination with fulvestrant. Detection by NGS.

**BRCA1/2 germline**: predicts benefit from PARP inhibitors (olaparib, talazoparib) in metastatic HER2-negative breast cancer; also indicates hereditary cancer syndrome requiring family counseling. Detection by germline testing (not tumor NGS alone — tumor NGS may detect somatic or germline BRCA, requiring germline confirmation).

**CDK4/6 pathway**: CDKN2A loss and RB1 loss are emerging resistance mechanisms; CDK4/6 inhibitors (palbociclib, ribociclib, abemaciclib) are standard in HR+/HER2− metastatic disease — biomarkers for CDK4/6 benefit are still being defined.

#### 12C.4 Gastric and gastroesophageal cancer: HER2, MSI, PD-L1

**HER2**: ~15–20% of gastric/GEJ adenocarcinoma overexpress HER2; trastuzumab + chemotherapy improves survival in HER2-positive metastatic disease. Testing by IHC (different scoring criteria than breast — gastric uses basolateral/lateral membranous staining patterns) and/or ISH; tumor heterogeneity is common, requiring adequate sampling (multiple biopsies recommended).

**MSI-H/dMMR**: ~15–20% of gastric cancer is MSI-H or dMMR; pembrolizumab is approved for MSI-H/dMMR solid tumors regardless of site (tumor-agnostic approval, 2017). MSI testing by IHC (MLH1, MSH2, MSH6, PMS2 — loss of expression indicates dMMR) or PCR (Bethesda panel) or NGS.

**PD-L1**: CPS (combined positive score — tumor + immune cells) ≥5 predicts benefit from pembrolizumab in combination with chemotherapy for HER2-negative gastric cancer.

**CLDN18.2**: emerging target; zolbetuximab (anti-CLDN18.2) approved for CLDN18.2-positive gastric cancer; IHC testing emerging.

**EBV**: Epstein-Barr virus-positive gastric cancer (~10%) has distinct biology and may respond differently to immunotherapy; EBER-ISH detects EBV.

#### 12C.5 Tumor-agnostic approvals: MSI/MMR and NTRK

Two biomarkers have achieved formal tumor-agnostic FDA approval — meaning the drug is approved for *any* solid tumor harboring the biomarker, regardless of tissue of origin:

**MSI-H/dMMR → pembrolizumab** (2017): the first tumor-agnostic approval. MSI-H/dMMR results from defective mismatch repair (MLH1, MSH2, MSH6, PMS2 mutations or epigenetic silencing), producing a hypermutated phenotype with abundant neoantigens that respond to PD-1 blockade. ~3–5% of all solid tumors are MSI-H/dMMR, including ~15% of colorectal, ~15–20% of endometrial, ~15–20% of gastric, and smaller fractions of pancreatic, ovarian, prostate, and other cancers. Testing is recommended for all advanced solid tumors. The approval was based on the KEYNOTE-158 basket trial across 15 tumor types.

**NTRK fusion → larotrectinib/entrectinib** (2018/2019): *NTRK1/2/3* fusions produce constitutively active TRK receptors; these fusions occur in ~0.1–1% of all solid tumors but are highly actionable. Larotrectinib (a TRK inhibitor) achieved tumor-agnostic approval based on pooled basket-trial data showing ~75% response rate across tumor types. NTRK testing is recommended for patients with rare tumors, salivary gland cancers, infantile fibrosarcoma, secretory breast carcinoma, and other NTRK-enriched histologies, and increasingly for all advanced solid tumors via comprehensive NGS.

**TMB-H (tumor mutational burden-high)**: pembrolizumab is approved for TMB-H (≥10 mutations/megabase) solid tumors — a third tumor-agnostic indication, though its predictive value is less specific than MSI or NTRK.

These tumor-agnostic approvals represent a conceptual shift: the biomarker, not the tissue, defines the treatment indication. A patient with MSI-H pancreatic cancer receives the same pembrolizumab as one with MSI-H colorectal cancer — the molecular lesion transcends histology.

#### 12C.6 Colorectal cancer: KRAS/NRAS/BRAF and MSI

Colorectal cancer biomarker testing is among the most established:

**KRAS/NRAS (extended RAS)**: *KRAS* and *NRAS* mutations (~50–55% of CRC) predict resistance to anti-EGFR antibodies (cetuximab, panitumumab). Extended RAS testing (exons 2, 3, 4 of KRAS and NRAS) is required before anti-EGFR therapy. *KRAS* G12C specifically predicts benefit from sotorasib/adagrasib combinations in CRC.

**BRAF V600E**: ~10% of CRC; predicts poor prognosis and resistance to anti-EGFR monotherapy; encorafenib+cetuximab (BRAF+EGFR combination) is approved for BRAF V600E CRC. BRAF testing also identifies BRAF-mutant CRC as distinct molecular subtype (CMS1, MSI-H enriched).

**MSI-H/dMMR**: ~15% of CRC; pembrolizumab approved; also predicts lack of benefit from 5-FU adjuvant chemotherapy in stage II disease.

**HER2 amplification**: ~3–5% of CRC; trastuzumab/tucatinib-based regimens for HER2-positive metastatic CRC.

**NTRK fusions**: rare but actionable (tumor-agnostic).

#### 12C.7 Other tumor types with established CDx

| Tumor type | Biomarker | Therapy |
|------------|-----------|---------|
| Ovarian cancer | BRCA1/2 (germline or somatic), HRD score | PARP inhibitors (olaparib, niraparib, rucaparib) |
| Prostate cancer | BRCA2, ATM, other HRR genes; AR-V7 (CTC) | PARP inhibitors; AR-directed therapy |
| Urothelial carcinoma | FGFR2/3 alterations, TMB-H | Erdafitinib (FGFR), pembrolizumab |
| Thyroid cancer | RET fusions, NTRK fusions, BRAF V600E | Selpercatinib, larotrectinib, dabrafenib+trametinib |
| Sarcoma | NTRK fusions, MDM2 amplification, specific fusions | Larotrectinib, RG7112 trials, histology-specific |
| GIST | KIT/PDGFRA mutations | Imatinib (first-line), sunitinib/regorafenib |
| AML | FLT3-ITD, IDH1/2, NPM1 | Midostaurin/gilteritinib, ivosidenib/enasidenib |
| CML | BCR-ABL1 | TKIs (imatinib, dasatinib, nilotinib, bosutinib, ponatinib) |
| Hairy cell leukemia | BRAF V600E | Vemurafenib |
| Cholangiocarcinoma | IDH1/2, FGFR2 fusions, BRAF V600E, HER2 | Ivosidenib/enasidenib, pemigatinib/infigratinib, dabrafenib+trametinib, trastuzumab |
| Cervical cancer | PD-L1, MSI-H | Pembrolizumab |
| Endometrial cancer | MSI-H/dMMR, TMB-H, POLE | Pembrolizumab, dostarlimab |
| Head/neck SCC | HPV status, PD-L1 | Pembrolizumab/ nivolumab; HPV+ better prognosis |
| Merkel cell carcinoma | Merkel cell polyomavirus, PD-L1 | Pembrolizumab/avelumab |

---

### 12D. HEREDITARY CANCER SYNDROMES: FROM TUMOR TO FAMILY

#### 12D.1 Germline testing in pathology

Hereditary cancer syndromes are caused by inherited pathogenic variants in cancer-predisposition genes, conferring elevated lifetime cancer risk. Pathology's role: (a) identifying index cases through tumor testing (somatic findings that suggest germline origin — e.g., BRCA1/2 mutations in ovarian cancer, MMR deficiency in colorectal/endometrial cancer, TP53 mutations in specific sarcoma patterns); (b) confirming germline status through dedicated germline testing (blood or saliva); (c) enabling cascade testing of at-risk relatives; and (d) guiding surveillance and risk-reduction strategies.

The distinction between somatic and germline testing is critical: a BRCA1 mutation found in tumor tissue may be somatic (acquired, only in the tumor) or germline (in every cell, transmissible). Tumor sequencing suggests germline origin when: VAF ~50% for SNVs or ~100% for LOH-consistent patterns; the gene is a known cancer-predisposition gene; the tumor type is characteristic (e.g., high-grade serous ovarian cancer with BRCA1/2 mutation → ~15–20% germline); or multiple pathogenic variants cluster. Germline confirmation requires testing of non-tumor tissue (blood, saliva, or unaffected tissue).

#### 12D.2 BRCA1 and BRCA2

**BRCA1/2** are tumor-suppressor genes involved in homologous recombination repair (HRR) of DNA double-strand breaks. Pathogenic germline variants confer: breast cancer risk ~55–72% (BRCA1) and ~45–69% (BRCA2) lifetime; ovarian cancer risk ~39–44% (BRCA1) and ~11–17% (BRCA2); prostate cancer risk ~7–26% (BRCA2); pancreatic cancer risk ~1–4%; and elevated melanoma risk. Somatic BRCA1/2 mutations or promoter methylation also occur and predict PARP-inhibitor sensitivity.

**Management**: intensified surveillance (annual breast MRI + mammography starting age 25–30; transvaginal ultrasound + CA-125 for ovarian — though ovarian screening efficacy is limited); risk-reducing salpingo-oophorectomy (RRSO) typically age 35–40 for BRCA1, 40–45 for BRCA2, which reduces ovarian cancer risk by ~80–90% and breast cancer risk if premenopausal; risk-reducing mastectomy (optional, ~90–95% risk reduction); PARP inhibitors for treatment of BRCA-associated cancers. Genetic counseling is essential for family cascade testing — first-degree relatives have 50% risk of inheriting the variant.

**Founder mutations**: specific BRCA1/2 variants recur in founder populations — Ashkenazi Jewish (185delAG, 5382insC in BRCA1; 6174delT in BRCA2), Icelandic (999del5 in BRCA2), Polish, Dutch, and others — enabling targeted population screening.

#### 12D.3 Lynch syndrome (hereditary nonpolyposis colorectal cancer, HNPCC)

**Lynch syndrome** results from germline pathogenic variants in DNA mismatch repair genes: *MLH1*, *MSH2*, *MSH6*, *PMS2*, or *EPCAM* (deletion affecting MSH2). It is the most common hereditary cancer syndrome (~1 in 279 individuals carry a Lynch variant). Clinical features: early-onset colorectal cancer (median age ~45, vs. ~65 sporadic), endometrial cancer (the most common Lynch-associated cancer in women), ovarian cancer, gastric cancer, urinary tract cancer, small bowel cancer, sebaceous adenomas/carcinomas (Muir-Torre variant), and brain tumors (Turcot variant).

**Diagnostic criteria**:

*Amsterdam criteria II* (clinical, pre-genetic): ≥3 relatives with Lynch-associated cancer (colorectal, endometrial, small bowel, ureter/renal pelvis); one is a first-degree relative of the other two; ≥2 successive generations affected; one diagnosed <50 years; FAP excluded. Amsterdam is specific but insensitive — misses many Lynch families.

*Bethesda guidelines* (revised Bethesda, more sensitive): any of — CRC diagnosed <50; synchronous/metachronous Lynch-associated tumors; CRC with MSI-H histology; CRC with small bowel cancer; CRC with ≥10 adenomatous polyps; endometrial cancer with synchronous/metachronous Lynch tumor; sebaceous adenoma/carcinoma. Bethesda triggers MSI/IHC screening.

*Molecular screening* (the modern approach): universal MSI/IHC screening of all colorectal and endometrial cancers (regardless of age/family history) identifies dMMR tumors; dMMR → reflex germline testing for Lynch genes. IHC pattern interpretation: loss of MLH1+PMS2 (most common — could be Lynch MLH1 or sporadic MLH1 promoter methylation); loss of MSH2+MSH6 or MSH2 alone (Lynch MSH2/EPCAM); loss of MSH6 (Lynch MSH6); loss of PMS2 (Lynch PMS2). MLH1-deficient tumors require BRAF V600E testing and/or MLH1 promoter methylation testing to distinguish sporadic (BRAF-mutant or methylated) from Lynch-associated MLH1 loss — ~15% of CRC is dMMR, but only ~3% is Lynch syndrome; the rest is sporadic (MLH1 promoter methylation, often BRAF-mutant).

**Management**: colonoscopy every 1–2 years starting age 20–25 (reduces CRC mortality by ~60%); annual/endometrial surveillance; aspirin chemoprevention (evidence supports 600 mg/day reducing CRC risk); risk-reducing hysterectomy/salpingo-oophorectomy after childbearing for women; cascade testing of relatives. Immunotherapy (pembrolizumab) is effective for MSI-H Lynch tumors.

#### 12D.4 Li-Fraumeni syndrome (TP53)

**Li-Fraumeni syndrome (LFS)** results from germline pathogenic variants in *TP53*, the "guardian of the genome." It is rare (~1 in 5,000–20,000) but clinically devastating: very high lifetime cancer risk (~90% by age 60), early onset (median ~30), broad tumor spectrum (breast, soft-tissue sarcoma, osteosarcoma, brain tumors, adrenocortical carcinoma, leukemia, and many others), and specific tumor-type patterns (the classic LFS tumor set: sarcoma, breast cancer <45, brain tumor, adrenocortical carcinoma — the "Li-Fraumeni spectrum").

**Diagnosis**: Chompret criteria (most sensitive): TP53 testing indicated for — proband with LFS-spectrum tumor <46 years + any first/second-degree relative with LFS-spectrum tumor <56 or multiple primaries; proband with adrenocortical carcinoma or choroid plexus carcinoma at any age; breast cancer <31 years. Classic LFS criteria (more specific) require two first-degree relatives with LFS-spectrum tumors at young ages.

**Management**: the Toronto protocol — intensive surveillance (annual whole-body MRI, brain MRI, breast MRI/mammography, colonoscopy, upper endoscopy) detects cancers at earlier, more treatable stages and improves survival; avoidance of radiation therapy (TP53-mutant cells have impaired DNA repair — radiation may induce secondary malignancies); risk-reducing mastectomy consideration for women; TP53 testing for all LFS-spectrum tumors at young age.

#### 12D.5 Multiple endocrine neoplasia (MEN1 and MEN2)

**MEN1** results from germline variants in *MEN1* (menin tumor suppressor): parathyroid hyperplasia/adenoma (~90%), pituitary adenoma (~30%), pancreatic neuroendocrine tumors (~30–80%). Surveillance: annual calcium/PTH, prolactin/IGF-1, and pancreatic imaging. No effective chemoprevention; surgery for symptomatic tumors.

**MEN2** results from germline variants in *RET* proto-oncogene: MEN2A (medullary thyroid carcinoma ~95%, pheochromocytoma ~50%, parathyroid hyperplasia ~20%); MEN2B (medullary thyroid carcinoma ~100%, pheochromocytoma ~50%, mucosal neuromas, marfanoid habitus — more aggressive). RET testing guides timing of prophylactic thyroidectomy (can be performed in infancy for highest-risk MEN2B variants) and pheochromocytoma screening. Somatic RET fusions in NSCLC are a separate entity (predict selpercatinib benefit).

#### 12D.6 Familial adenomatous polyposis (FAP/APC)

**FAP** results from germline variants in *APC*: hundreds to thousands of colorectal adenomas beginning in adolescence, with near-100% CRC risk if untreated. Attenuated FAP (fewer polyps, later onset) also occurs. Associated tumors: duodenal/periampullary adenomas and carcinoma, desmoid tumors, thyroid cancer, medulloblastoma (Turcot variant), osteomas, epidermoid cysts. Management: prophylactic total colectomy (typically late teens/early 20s); lifelong duodenal surveillance (EGD with side-viewing scope); desmoid tumor monitoring; APC testing for all patients with >10 cumulative colorectal adenomas or attenuated polyposis.

#### 12D.7 PTEN hamartoma tumor syndrome (Cowden syndrome)

**PTEN** germline variants cause Cowden syndrome: breast cancer (~25–50%), thyroid cancer (~3–10%, often follicular), endometrial cancer (~5–10%), and hamartomatous overgrowths. PTEN also causes Bannayan-Riley-Ruvalcaba syndrome (macrocephaly, intestinal polyps, lipomas). Management: enhanced breast/thyroid/endometrial surveillance; PTEN testing for patients with multiple hamartomas, macrocephaly + polyps, or characteristic family history.

#### 12D.8 RB1 and other syndromes

**Retinoblastoma (RB1)**: germline *RB1* variants cause hereditary retinoblastoma (bilateral, early-onset) and elevate lifetime risk of osteosarcoma, melanoma, and second primary cancers. Management: early ophthalmologic surveillance for at-risk children; RB1 testing for bilateral retinoblastoma or family history.

**Other hereditary cancer syndromes**: **Von Hippel-Lindau** (VHL — clear cell RCC, hemangioblastoma, pheochromocytoma); **Hereditary paraganglioma/pheochromocytoma** (SDHB/C/D, MAX, TMEM127); **Hereditary diffuse gastric cancer** (CDH1 — signet-ring gastric cancer, lobular breast cancer); **Familial melanoma** (CDKN2A, CDK4, MITF, BAP1); **Ataxia-telangiectasia** (ATM — breast cancer, lymphoma); **Fanconi anemia** (FA genes — leukemia, squamous cell carcinoma); **Bloom syndrome** (BLM — many cancers); **Werner syndrome** (WRN — sarcomas, many cancers); **DICER1 syndrome** (pleuropulmonary blastoma, thyroid, ovarian); **SMARCB1/INI1** (rhabdoid tumors, epithelioid sarcoma); **SDH-deficient** GIST; and numerous rarer syndromes. Comprehensive hereditary cancer panels (30–100+ genes) are now standard for patients meeting testing criteria.

#### 12D.9 Cascade testing and population screening

Cascade testing — offering genetic testing to at-risk relatives of an identified carrier — is the highest-yield intervention in hereditary cancer: each identified carrier enables testing of first-degree relatives (50% risk), who if positive enter surveillance/risk-reduction programs that prevent cancer or detect it early. Population screening (e.g., BRCA1/2 testing for all Ashkenazi Jewish individuals, universal tumor MSI screening for CRC) identifies carriers without family-history ascertainment. The yield of universal tumor screening for Lynch syndrome (all CRC/endometrial cancers) exceeds family-history-based referral — a paradigm shift toward tumor-first screening.

---

### 12E. PHARMACOGENOMICS IN ONCOLOGY: PERSONALIZING CHEMOTHERAPY

#### 12E.1 Germline pharmacogenomics for chemotherapy dosing

While companion diagnostics address somatic tumor mutations predicting targeted-therapy response, germline pharmacogenomics addresses inherited variants affecting drug metabolism — determining *how much* chemotherapy a patient can safely tolerate. Two variants are particularly consequential:

**DPYD (dihydropyrimidine dehydrogenase)**: DPYD encodes the rate-limiting enzyme in fluoropyrimidine metabolism (5-fluorouracil, capecitabine). Partial or complete DPYD deficiency causes severe, sometimes fatal, fluoropyrimidine toxicity — mucositis, diarrhea, neutropenia, hand-foot syndrome, neurotoxicity. Four DPYD variants account for most clinically relevant deficiency: *DPYD*\*2A (rs3918290, c.1905+1G>A — splice defect, ~0.5% carrier frequency in Europeans, near-complete deficiency in homozygotes), c.2846A>T (rs67376798 — partial deficiency), c.1679T>G (rs55886062 — partial deficiency), and c.1236G>A (rs56038477 — reduced function via linkage with c.1129-5923C>G). CPIC guidelines recommend DPYD genotyping before fluoropyrimidine therapy with dose reduction (25–50% for heterozygous carriers of reduced-function alleles; avoid or drastically reduce for homozygous/compound heterozygous). DPYD testing is now recommended by major oncology guidelines (ESMO, FDA label updates for capecitabine/5-FU) and is increasingly standard pre-treatment testing — a rare case where germline PGx directly prevents chemotherapy death.

**UGT1A1 (uridine diphosphate glucuronosyltransferase 1A1)**: UGT1A1 metabolizes SN-38, the active metabolite of irinotecan. The *UGT1A1*\*28/*6 promoter variants reduce enzyme activity, causing irinotecan accumulation and severe neutropenia/diarrhea. Homozygous *28/*28 ("Gilbert syndrome" genotype, ~10% of Europeans) requires irinotecan dose reduction (~30%) per CPIC/PharmGKB guidelines; heterozygotes may need monitoring. UGT1A1 testing is recommended before irinotecan-containing regimens (FOLFIRI for colorectal cancer, irinotecan for other cancers).

**Other germline PGx in oncology**: **TPMT/NUDT15** (thiopurine metabolism — 6-mercaptopurine, azathioprine; critical in ALL maintenance therapy where homozygous TPMT deficiency causes fatal myelosuppression — dose reduction 10–90% per genotype); **CYP2D6** (tamoxifen activation — controversial clinical utility; CYP2D6 poor metabolizers may have reduced tamoxifen benefit, though evidence is mixed and guidelines vary); **HLA-B\*15:02** (carbamazepine SJS/TEN — pre-prescription testing in Asian populations); **CYP2C19** (clopidogrel — relevant if cancer patients need antiplatelet therapy); and **SLCO1B1** (statin myopathy — relevant for supportive care).

#### 12E.2 Somatic pharmacogenomics vs. germline pharmacogenomics

The distinction is essential for test ordering and interpretation: somatic pharmacogenomics (companion diagnostics) tests the *tumor* for mutations predicting targeted-therapy benefit (EGFR mutation → osimertinib); germline pharmacogenomics tests the *patient's normal DNA* for variants affecting drug metabolism (DPYD variant → 5-FU dose reduction). A comprehensive NGS panel may detect both — a DPYD variant found in tumor tissue is likely germline (DPYD is not typically somatically mutated in cancer) and triggers germline confirmation; an EGFR mutation found at VAF ~50% in tumor-only sequencing may be germline (rare but possible — hereditary EGFR T790M syndrome exists) and warrants germline testing.

#### 12E.3 Implementation challenges

Germline PGx implementation faces barriers: (a) *ordering* — oncologists may not think to order DPYD/UGT1A1 testing before chemotherapy; preemptive panel testing (testing a PGx panel before any chemotherapy is planned) is emerging as a solution; (b) *interpretation* — PGx results require pharmacogenetic expertise to translate genotype into dose recommendation; (c) *alert fatigue* — if every variant triggers an alert, clinicians ignore them; tiered reporting (only actionable, high-evidence variants) is preferred; (d) *evidence evolution* — CPIC guidelines are updated as evidence accumulates; labs must track guideline versions; and (e) *cost-effectiveness* — DPYD/UGT1A1 testing costs ~$100–300 but prevents toxicity costing far more in hospitalization and dose reduction; cost-effectiveness studies support routine testing for fluoropyrimidines and irinotecan.

---

### 12F. MINIMAL RESIDUAL DISEASE: THE MOLECULAR DEFINITION OF CURE

#### 12F.1 The clinical problem restated

Minimal residual disease (MRD) is the presence of tumor cells or tumor-derived molecules below the detection threshold of imaging and morphology — the microscopic persistence of cancer that determines relapse. Conventional surveillance (CT scans every 3–6 months) detects recurrence only when tumor burden reaches ~10^8–10^9 cells; MRD detection aims to identify residual disease at ~10^2–10^6 cells — orders of magnitude earlier — enabling treatment intensification or confirming cure.

#### 12F.2 Flow cytometry MRD in hematologic malignancies

For leukemia and lymphoma, flow cytometry has been the MRD standard for two decades. The principle: identify the immunophenotypic signature of the patient's leukemia/lymphoma at diagnosis (aberrant marker expression, maturation arrest patterns), then track that signature in follow-up bone marrow or blood samples. Sensitivity: 10^-4 to 10^-5 (detecting 1 leukemic cell per 10,000–100,000 normal cells). Flow MRD is standardized for ALL (the original application — MRD negativity at end of induction is a strong prognostic factor guiding therapy escalation/de-escalation), AML (after consolidation), and CLL (IGHV-mutated vs. unmutated prognostic significance). Limitations: requires viable cells (fresh samples, not FFPE); phenotypic shifts during therapy can cause false negatives (leukemia cells may change immunophenotype under selective pressure — "phenotypic switch"); and the signature must be established at diagnosis (not applicable to all patients).

#### 12F.3 NGS-based MRD in hematologic malignancies

Next-generation sequencing of antigen receptor rearrangements (IGH, IGK, IGL for B-cell malignancies; TCR for T-cell malignancies) achieves sensitivity of 10^-5 to 10^-6 — superior to flow cytometry — by tracking the unique V(D)J recombination sequence that defines each clone. The clonoSEQ assay (Adaptive Biotechnologies) is the leading commercial platform: it sequences the immunoglobulin/TCR repertoire, identifies the dominant malignant clone at diagnosis, and tracks that clone's frequency in follow-up samples. NGS-MRD is FDA-cleared for CLL and multiple myeloma and is used in ALL and other lymphoid malignancies. Advantages over flow: higher sensitivity, less dependence on immunophenotype (stable DNA sequence), and ability to track multiple clones simultaneously. Limitations: requires diagnostic sample for clone identification; slower turnaround; higher cost; and the malignant clone may not be the dominant clone at diagnosis (subclonal architecture).

For myeloid malignancies (AML, MDS), NGS-MRD tracks somatic mutations identified at diagnosis — but CHIP mutations (DNMT3A, TET2, ASXL1) confound interpretation, requiring mutation-specific tracking or error-corrected sequencing.

#### 12F.4 ctDNA-MRD in solid tumors

For solid tumors, ctDNA is the MRD analyte. Two strategies (detailed in Part 003):

**Tumor-informed** (e.g., Signatera, Natera): identify up to 16 patient-specific somatic variants from the tumor tissue (or sometimes from ctDNA at diagnosis), then design a personalized panel tracking those variants in serial blood draws. UMI error correction achieves LoD ~10^-6 (one tumor molecule per million normal fragments). Turnaround: 3–6 weeks for assay design after tissue receipt. This is the highest-sensitivity approach and is the current standard for MRD-guided trials.

**Tumor-agnostic** (e.g., Guardant Reveal): fixed panels detect common cancer signatures (methylation patterns, hotspot mutations) without requiring tumor tissue. Lower sensitivity (~10^-5), faster availability, but cannot achieve the ultra-low LoD of tumor-informed approaches. Suitable for patients without adequate tissue or when rapid MRD assessment is needed.

**Clinical evidence**: ctDNA-MRD positivity after curative-intent treatment predicts recurrence across cancer types. The strongest evidence is in colorectal cancer: the DYNAMIC trial (NEJM 2022) showed that ctDNA-guided adjuvant chemotherapy (treating only ctDNA-positive patients, de-escalating ctDNA-negative patients) was non-inferior for recurrence-free survival with significantly less chemotherapy use — the first randomized trial demonstrating that MRD can guide therapy de-escalation without compromising outcomes. Similar trials are ongoing in breast, lung, bladder, and other cancers.

**Clinical applications**:
- **Post-surgical MRD**: detect residual disease after surgery before adjuvant therapy decisions — positive MRD → intensify adjuvant therapy; negative MRD → consider de-escalation.
- **Post-neoadjuvant MRD**: in breast cancer, ctDNA positivity after neoadjuvant chemotherapy predicts residual disease and recurrence risk — may guide adjuvant therapy escalation.
- **Surveillance**: serial ctDNA monitoring detects molecular recurrence months before radiographic recurrence — enabling earlier intervention.
- **Treatment response**: ctDNA dynamics during therapy predict response earlier than imaging.

**Challenges**: not all tumors shed ctDNA (some cancers have intrinsically low ctDNA — e.g., brain tumors, some sarcomas); dormancy may be MRD-negative but clinically relevant; clonal evolution changes the molecular signature during therapy (a variant tracked at diagnosis may be lost in the resistant clone); preanalytical variability; and the clinical-actionability gap — a positive MRD result does not yet have universally accepted management (intensify? change therapy? enroll in trial?).

#### 12F.5 MRD vs. minimal residual disease terminology

The field is converging on "molecular residual disease" (MRD) or "minimal residual disease" — the term is used interchangeably but molecular detection is increasingly the standard. The key distinction is sensitivity: morphological MRD (flow cytometry, IHC on marrow) detects ~10^-4; molecular MRD (NGS-MRD, ctDNA) detects ~10^-5 to 10^-6. The clinical question is not just "is disease present" but "at what level and with what kinetics" — serial MRD monitoring (rising vs. falling vs. stable) is more informative than a single positive/negative result.

---

### 12F.5 WORKED CLINICAL VIGNETTES: THE WORKFLOW IN PRACTICE

#### Vignette 1 — Lung adenocarcinoma, never-smoker, stage IV

A 52-year-old woman, never-smoker, presents with a 3 cm right-upper-lobe mass and mediastinal lymphadenopathy. CT-guided core biopsy yields adenocarcinoma on morphology; IHC shows TTF-1+/napsin A+, p40−, confirming lung adenocarcinoma lineage. PD-L1 IHC returns TPS 65%. Comprehensive NGS panel on FFPE tissue (tumor content ~40%, DV200 adequate for RNA fusion panel) identifies an *EGFR* exon 19 deletion (VAF 38%) and no other reportable variants; MSI stable; TMB low. MTB review confirms *EGFR*-mutant NSCLC: first-line osimertinib recommended (third-generation EGFR TKI covering sensitizing and T790M resistance mutations). Germline review: *EGFR* mutations are almost invariably somatic; no hereditary syndrome triggered. Baseline ctDNA drawn before treatment confirms the *EGFR* mutation at low VAF — establishing a tumor-informed baseline for subsequent MRD-style monitoring. At 6 weeks, ctDNA is undetectable and CT shows partial response. At month 14, ctDNA rises with emergence of an *EGFR* C797S resistance mutation on serial plasma profiling; tissue re-biopsy confirms C797S without T790M. MTB recommends second-line chemotherapy + anti-angiogenesis (osimertinib resistance without a druggable target). The case illustrates the full cascade: IHC lineage → NGS genotype → MTB interpretation → targeted therapy → ctDNA surveillance → resistance detection → next-line selection.

#### Vignette 2 — Endometrial cancer with dMMR

A 58-year-old woman undergoes hysterectomy for endometrial endometrioid adenocarcinoma. Surgical pathology shows tumor infiltrating >50% of myometrium (stage IB). IHC for mismatch repair proteins shows loss of MLH1 and PMS2 with retained MSH2/MSH6 — the classic sporadic-or-Lynch MLH1 pattern. Reflex testing: BRAF V600E IHC is negative and MLH1 promoter methylation is absent — arguing against sporadic MLH1 silencing and favoring Lynch syndrome. Germline testing identifies a pathogenic *MLH1* variant (c.677C>T, p.Arg226*). The patient enters the Lynch surveillance program (annual colonoscopy, gynecologic surveillance for remaining risk organs, cascade testing offered to first-degree relatives — two sisters and three children tested, one sister positive). The tumor's MSI-H/dMMR status also makes it eligible for pembrolizumab if recurrence occurs — the same molecular lesion that defines hereditary risk also predicts immunotherapy benefit. The case illustrates the dual significance of one IHC pattern: germline syndrome identification and somatic treatment prediction, resolved by orthogonal methylation/BRAF testing.

#### Vignette 3 — Metastatic colorectal cancer, liver-dominant

A 64-year-old man with metastatic sigmoid colon adenocarcinoma (liver + lung metastases) undergoes tissue NGS: *KRAS* G12D mutation (VAF 45%), MSS, *BRAF* wild-type, *HER2* negative, *NTRK* negative. *KRAS* mutation excludes anti-EGFR therapy (cetuximab/panitumumab); FOLFOX/FOLFIRI + bevacizumab selected. Pre-treatment ctDNA panel confirms *KRAS* G12D and establishes baseline. After 4 cycles, ctDNA declines >90%; CT shows partial response. At month 8, rising ctDNA reveals *KRAS* amplification — a known anti-EGFR/VEGF resistance mechanism — preceding radiographic progression by 10 weeks. At progression, ctDNA shows *KRAS* G12D + amplification + emergent *ERBB2* amplification; tissue re-biopsy confirms. Second-line therapy selected to avoid EGFR/VEGF dependence; *ERBB2* amplification noted for potential trastuzumab-tucatinib trial eligibility. The case illustrates ctDNA's role in resistance surveillance: molecular progression detected months before imaging, guiding therapy before clinical deterioration.

#### Vignette 4 — Triple-negative breast cancer, germline BRCA2

A 39-year-old woman with triple-negative breast cancer (ER−/PR−/HER2−) undergoes germline panel testing because of age <50 and family history (mother with premenopausal breast cancer). A pathogenic *BRCA2* variant is identified. Treatment: neoadjuvant pembrolizumab + chemotherapy (KEYNOTE-522 regimen for early TNBC), followed by surgery; adjuvant olaparib if residual disease or high-risk features ( OlympiA trial eligibility — BRCA-mutated high-risk early breast cancer). Family cascade: sister tests positive, enters enhanced breast surveillance (annual MRI + mammography); brother tests positive — male breast cancer risk and prostate cancer surveillance initiated. The case illustrates the dual role of BRCA testing: therapeutic (PARP inhibitor eligibility) and preventive (family cascade into surveillance programs that prevent cancer in relatives).

### 12G. SYNTHESIS AND FORWARD LINKS

#### 12G.1 The integrated precision oncology pathway

The complete precision-oncology pathway integrates every technique detailed in Parts 001–004:

1. **Diagnosis**: morphology + IHC establishes tumor type (e.g., lung adenocarcinoma).
2. **Molecular profiling**: NGS panel identifies actionable alterations (EGFR L858R); IHC/ISH for protein biomarkers (PD-L1 TPS 60%).
3. **Germline evaluation**: incidental findings or characteristic patterns trigger germline testing (e.g., BRCA2 variant in ovarian cancer → genetic counseling).
4. **Therapy selection**: MTB matches molecular profile to therapy (osimertinib for EGFR-mutant NSCLC; pembrolizumab if PD-L1-high).
5. **Pharmacogenomic optimization**: germline PGx testing before chemotherapy (DPYD before 5-FU; UGT1A1 before irinotecan).
6. **Response monitoring**: imaging + serial ctDNA tracks molecular response.
7. **Resistance surveillance**: ctDNA detects emerging resistance (EGFR T790M → osimertinib failure; MET amplification) before radiographic progression.
8. **MRD assessment**: post-treatment ctDNA determines residual disease burden.
9. **Family cascade**: hereditary findings trigger cascade testing and surveillance for relatives.

Each step uses a different molecular technique — IHC for phenotype, NGS for genotype, FISH/ISH for specific alterations, ctDNA for monitoring, germline testing for inherited risk — and each step feeds the next. The pathologist is not a single-test technician but an integrator of molecular evidence across the clinical arc.

#### 12G.2 The actionable biomarker landscape (as of this writing)

| Biomarker class | Examples | Tumor types | Therapy class | Approval status |
|-----------------|----------|-------------|---------------|-----------------|
| Oncogenic driver mutations | EGFR, KRAS G12C, BRAF V600E, PIK3CA | Lung, CRC, melanoma, breast | TKIs, PI3K inhibitors | Established |
| Gene fusions | ALK, ROS1, RET, NTRK, FGFR | Lung, thyroid, sarcoma, cholangiocarcinoma | TKIs | Established |
| Amplifications | HER2, MET, FGFR | Breast, gastric, lung, urothelial | Antibodies, TKIs | Established |
| Mismatch repair / MSI | MSI-H, dMMR | CRC, endometrial, gastric, pan-tumor | Pembrolizumab (tumor-agnostic) | Established |
| Homologous recombination deficiency | BRCA1/2, HRD score | Ovarian, breast, prostate, pancreatic | PARP inhibitors | Established |
| Tumor mutational burden | TMB-H (≥10 mut/Mb) | Pan-solid-tumor | Pembrolizumab | Established (less specific) |
| Germline cancer syndromes | BRCA, Lynch, Li-Fraumeni, MEN, FAP | Hereditary | Surveillance, risk reduction, targeted therapy | Established |
| Germline pharmacogenomics | DPYD, UGT1A1, TPMT/NUDT15 | Chemotherapy patients | Dose adjustment | Established (DPYD/UGT1A1) |
| Minimal residual disease | ctDNA, NGS-MRD, flow MRD | Post-treatment solid/heme | Therapy guidance (emerging) | Investigational for most solid tumors |
| Expression signatures | Oncotype DX, PAM50, MammaPrint | Breast cancer | Chemotherapy/endocrine decisions | Established (specific contexts) |

#### 12G.3 Epistemic cautions and forward links

This treatise has maintained epistemic discipline throughout: distinguishing established evidence (FDA-approved companion diagnostics, randomized-trial-validated biomarkers) from emerging evidence (MRD-guided therapy de-escalation, exosome diagnostics, multi-cancer early detection); flagging rapidly evolving areas (the actionable landscape changes monthly; specific drug-test pairs require verification against current regulatory databases); and avoiding presentation of educational content as clinical guidance. The reader is directed to current FDA, EMA, NCCN, and CAP/AMP/ASCO guidelines for the authoritative, current state of companion diagnostics and hereditary cancer management.

**Forward links**: Domain 25 connects to Domain 21 (general pathology — the morphological foundation), clinical pharmacology (drug mechanisms), clinical genetics (hereditary disease beyond cancer), laboratory medicine (assay standardization), bioinformatics (pipeline development), and oncology (therapeutic decision-making). The techniques detailed here — NGS, IHC, ISH, FISH, digital pathology, liquid biopsy — are the diagnostic substrate for precision medicine; the clinical applications detailed here — companion diagnostics, hereditary cancer, pharmacogenomics, MRD — are the translational payoff. The next frontier (single-cell, spatial, multi-omics, methylation classification, AI) was previewed in Chapter 22 and will mature into clinical practice over the coming decade — this treatise has documented the foundation on which that future will be built.

---

### CLOSING NOTE ON DOMAIN 025

This completes the deepening pass for Parts 003–004, bringing the domain to approximately 24,000 words across four installments. The remaining path to the ~75,000-word target requires continued expansion of all chapters with case vignettes, detailed protocols, evidence tables with trial citations, and cross-referenced entity records. The domain's intellectual arc — from molecular principles through technical methods to clinical applications to future directions — is now substantially documented; what remains is enrichment and verification rather than foundational coverage.
