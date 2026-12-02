---
title: "DOMAIN 44 — ONCOLOGY AND CANCER MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_044/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
---
# DOMAIN 44 — ONCOLOGY AND CANCER MEDICINE

## TREATISE — PART 003: CANCER BIOLOGY IN DEPTH — HALLMARKS, DRIVERS, SUPPRESSORS, METABOLISM, MICROENVIRONMENT, AND METASTASIS

**Scope of this installment.** This part deepens Part 001's survey of cancer biology. It provides mechanistic detail on the Hanahan 2022 hallmarks of cancer (all eleven hallmarks and the two enabling characteristics); enumerates the major oncogene families and tumor suppressor genes with their pathway effects and clinical therapeutic implications; examines cancer metabolism (aerobic glycolysis, glutamine addiction, lipid rewiring); details the cellular constituents of the tumor microenvironment; and dissects the metastatic cascade from local invasion through dormancy and organotropism. Together with Part 001 this completes Chapters 4–6 of the domain blueprint at a depth suitable for clinical reference.

---

## 9. THE HALLMARKS OF CANCER: THE HANAHAN 2022 FRAMEWORK IN DETAIL

### 9.1 Framework recap and structure

The "Hallmarks of Cancer" framework, first articulated by Hanahan and Weinberg in 2000, revised in 2011, and re-extended by Hanahan in 2022, organizes the bewildering complexity of malignant biology into a small set of functional capabilities that a cancer cell must acquire. The 2022 revision retains the original six hallmarks and two enabling characteristics, and adds three new hallmarks reflecting advances in developmental biology, senescence biology, and microbiome research:

**Enabling characteristics (modulate the hallmarks):**
- Genome instability and mutation
- Tumor-promoting inflammation

**Hallmarks of cancer (capabilities acquired by tumor cells):**
1. Sustaining proliferative signaling
2. Evading growth suppressors
3. Resisting cell death
4. Enabling replicative immortality
5. Inducing angiogenesis
6. Activating invasion and metastasis
7. Deregulating cellular energetics
8. Avoiding immune destruction
9. Unlocking phenotypic plasticity *(new, 2022)*
10. Senescent cells *(new, 2022)*
11. Polymorphic microbiomes *(new, 2022)*

This section treats each in mechanistic detail.

### 9.2 Sustaining proliferative signaling

Normal tissues regulate cell division through a tight network of mitogens, growth factor receptors, and checkpoint controls. Cancer cells achieve autonomy from these external cues by acquiring **autonomous, self-sufficient growth signaling**. Mechanisms include:

- **Ligand-independent receptor activation**: constitutive dimerization/activation of receptor tyrosine kinases (RTKs) — EGFR mutations (deletion of exons 18–21) in NSCLC, ERBB2 amplification in breast/gastric cancer, KIT mutations in GIST, PDGFRA in gastrointestinal stromal tumors, FGFR3 mutations in urothelial carcinoma, RET fusions in thyroid and lung cancer.
- **Autocrine growth factor loops**: tumor cells produce their own mitogens — e.g., TGF-α/EGFR loops, IL-6/IL-6R loops in multiple myeloma and HCC, VEGF self-production.
- **Downstream pathway activation independent of receptor**: RAS mutations (KRAS G12/G13/Q61) bypass upstream RTKs entirely and become oncogenic "always-on" GTPases; BRAF V600E locks the MAPK cascade in the ON state; PIK3CA mutations constitutively activate PI3K; AKT1 E17K amplifies survival signaling.
- **Loss of negative feedback**: RTK endocytosis and degradation machinery is impaired; SOCS proteins that normally degrade JAK-STAT signaling are silenced; DUSP phosphatases that restrain MAPK are lost.

The convergent picture: proliferative signaling in cancer flows through three master pathways — **RAS-RAF-MEK-ERK (MAPK)**, **PI3K-AKT-mTOR**, and **JAK-STAT** — plus cyclin-CDK cell-cycle machinery. Nearly every solid tumor activates MAPK and/or PI3K; the specific entry point (EGFR, KRAS, ALK, BRAF, MET) determines druggability.

### 9.3 Evading growth suppressors

Normal cells respond to anti-proliferative signals (contact inhibition, TGF-β, differentiation cues) by arresting in G1 via the retinoblastoma (RB) checkpoint. Cancer cells evade this brake through two routes:

- **Loss of RB-pathway function**: homozygous RB1 deletion (retinoblastoma, small-cell lung cancer, osteosarcoma), CDKN2A (p16INK4a) loss removing the cyclin-dependent kinase inhibitor, CCND1/CDK4 amplification (breast cancer, liposarcoma) driving RB phosphorylation and inactivation, E2F amplification.
- **Loss of TP53-mediated arrest**: TP53 is the "emergency brake" — when DNA damage or oncogenic stress is detected, p53 activates p21 (CDKN1A) to enforce G1 arrest, or triggers apoptosis. Loss of TP53 (mutation, deletion, MDM2 amplification) removes this checkpoint, allowing damaged cells to enter S-phase. This is why TP53 loss is nearly universal in high-grade cancers and is a prerequisite for many genomic catastrophes.

Contact inhibition is lost through disruption of adherens junctions (loss of E-cadherin/CDH1, upregulation of N-cadherin — the "cadherin switch") and Hippo pathway dysregulation (YAP/TAZ nuclear accumulation driving proliferation in dense tissue).

### 9.4 Resisting cell death

Apoptosis — programmed cell death — is the primary mechanism by which damaged, aberrant, or displaced cells are eliminated. Cancer cells resist apoptosis at every level:

- **Intrinsic (mitochondrial) pathway**: BCL-2 family proteins govern mitochondrial outer membrane permeabilization. Oncogenic BCL-2 translocation (follicular lymphoma t(14;18)), BCL-2/BCL-XL overexpression, MCL1 amplification, and loss of pro-apoptotic BIM, PUMA, or BAX shift the balance toward survival. Venetoclax, a BCL-2 inhibitor, exploits this dependency in CLL and AML.
- **Extrinsic (death receptor) pathway**: downregulation of death receptors (FAS/CD95, TRAIL-R1/DR4, TRAIL-R2/DR5), upregulation of c-FLIP decoy proteins, and caspase-8 silencing blunt immune- and therapy-induced death signals.
- **p53 loss** removes the transcriptional activator of pro-apoptotic genes (BAX, PUMA, NOXA).
- **Alternative death modalities**: cancer cells can also resist **necroptosis** (RIPK1/RIPK3/MLKL axis), **ferroptosis** (iron-dependent lipid peroxidation — emerging therapeutic target), **autophagy-dependent survival** (autophagy is protective under metabolic stress), and **anoikis** (death on detachment — critical for metastasis; metastatic cells acquire anoikis resistance through integrin-FAK-SRC signaling and BCL-2 family upregulation).

### 9.5 Enabling replicative immortality

Normal somatic cells undergo a finite number of divisions before telomeres erode and senescence or crisis ensues. Cancer cells bypass this limit — the **Hayflick limit** — through two mechanisms:

- **Telomerase reactivation**: ~85–90% of cancers re-express telomerase (TERT promoter mutations are among the most common noncoding mutations in melanoma, glioblastoma, bladder cancer; TERT amplification in many others), maintaining telomere length indefinitely.
- **Alternative lengthening of telomeres (ALT)**: ~10–15% of cancers (especially sarcomas, some gliomas, osteosarcomas) maintain telomeres by homologous recombination at telomeric repeats without telomerase.

Immortality also requires evading **oncogene-induced senescence** — the p16INK4a/Rb and p53/p21 barriers that normally arrest cells with activated oncogenes. Cancer cells either lose these checkpoints or, paradoxically, in some cases maintain a **senescent-like state** that is itself protumorigenic (see 9.10).

### 9.6 Inducing angiogenesis

Tumors larger than ~1–2 mm³ cannot receive adequate oxygen/nutrients by diffusion alone and must induce neovascularization. The **angiogenic switch** converts a quiescent vascular bed into an actively growing one.

- **Pro-angiogenic signals**: VEGF-A is the master driver — produced by tumor cells and stromal cells under hypoxia (HIF-1α induction), VEGF binds VEGFR-2 on endothelial cells driving proliferation, migration, and vessel permeability. Other factors: FGF, PDGF-BB, ANG-2/Tie2, PlGF, CXCL8/IL-8.
- **Anti-angiogenic brake release**: loss of thrombospondin-1 and other endogenous inhibitors; MMP-mediated degradation of the vascular basement membrane.
- **Vessel abnormalities**: tumor vessels are tortuous, leaky, poorly perfused, and lack pericyte coverage — creating hypoxia, acidosis, and drug-delivery barriers.
- **Therapeutic exploitation**: anti-VEGF antibodies (bevacizumab), multi-kinase inhibitors with anti-angiogenic activity (sunitinib, axitinib, lenvatinib), and VEGFR-2 inhibitors are established in renal cell carcinoma, hepatocellular carcinoma, colorectal cancer, glioblastoma, and ovarian cancer. Combined with immunotherapy, anti-angiogenesis can normalize vessels and improve T-cell infiltration (e.g., atezolizumab + bevacizumab in HCC — IMbrave150).

### 9.7 Activating invasion and metastasis

Metastasis — the spread of tumor cells to distant sites — accounts for ~90% of cancer deaths and is treated in detail in Section 15. The enabling hallmark is the **acquisition of motility and invasiveness**, discussed there mechanistically.

### 9.8 Deregulating cellular energetics

Cancer cells rewire metabolism — covered in Section 13. The core phenotype: aerobic glycolysis (Warburg effect), glutamine addiction, altered lipid metabolism, and metabolic symbiosis within the tumor.

### 9.9 Avoiding immune destruction

Cancer cells evolve under continuous immune surveillance (immunoediting: elimination → equilibrium → escape) and acquire mechanisms to suppress or evade anti-tumor immunity:

- **Checkpoint exploitation**: tumor cells express PD-L1 (and PD-L2) which engages PD-1 on T cells, delivering an inhibitory signal; CTLA-4 similarly restrains T-cell activation. Checkpoint blockade antibodies (anti-PD-1/PD-L1, anti-CTLA-4) release this brake — a therapeutic revolution detailed in Part 002 §13.5.
- **Antigen presentation defects**: loss of MHC class I (β2-microglobulin mutations, TAP defects) makes tumors invisible to CD8 T cells; compensatory NK-cell activation is then countered by HLA-E upregulation engaging NKG2A.
- **Immunosuppressive microenvironment**: recruitment of Tregs, MDSCs, TAMs (M2 phenotype), and CAFs (see Section 14); secretion of TGF-β, IL-10, adenosine, arginase; metabolic competition (glucose depletion, lactate accumulation acidifying the microenvironment, tryptophan depletion via IDO1).
- **Immune-excluded phenotype**: physical barriers (desmoplastic stroma, abnormal vasculature) exclude T cells from tumor nests.
- **Soluble factors**: exosomes carrying PD-L1, TGF-β, miRNAs that suppress immunity systemically.

### 9.10 Genome instability and mutation (enabling characteristic)

Genomic instability — the increased rate of acquiring DNA alterations — is both a cause and consequence of cancer. It is driven by defects in DNA repair (see Section 11), exposure to mutagens (tobacco, UV, aflatoxin), and defects in chromosome segregation. Instability generates the raw variation on which selection acts; paradoxically, too much instability is lethal, so tumors operate in a "Goldilocks zone" of mutational burden — high enough for evolution, low enough for viability. This underlies the concept of **mutational signatures** (COSMIC signatures: SBS1 aging/5-methylcytosine deamination, SBS4 tobacco, SBS7 UV, SBS6 mismatch repair deficiency) used in clinical molecular diagnostics.

### 9.11 Tumor-promoting inflammation (enabling characteristic)

Chronic inflammation creates a protumorigenic microenvironment: inflammatory cells release ROS and RNS causing DNA damage; cytokines (TNF-α, IL-6, IL-1β) promote proliferation and survival; prostaglandins (via COX-2) stimulate angiogenesis and suppress immunity. Clinical correlations: colitis→colorectal cancer, hepatitis B/C→hepatocellular carcinoma, H. pylori→gastric cancer and MALT lymphoma, pancreatitis→pancreatic cancer. Anti-inflammatory agents (aspirin, COX-2 inhibitors) modestly reduce colorectal cancer incidence in high-risk populations.

### 9.12 Unlocking phenotypic plasticity *(Hanahan 2022)*

Cancer cells can reversibly transition between differentiation states — an **epithelial-mesenchymal transition (EMT)** and its reverse (MET) — acquiring stem-like properties, motility, and therapy resistance without new mutations. This **cellular plasticity** is driven by transcription factors (SNAIL, SLUG, TWIST, ZEB1/2), signaling (TGF-β, Wnt, Notch), and epigenetic reprogramming. Plasticity explains:

- **Phenotypic heterogeneity** within a tumor beyond genetic subclones.
- **Therapy resistance** — non-genetic, adaptive resistance (e.g., EGFR-mutant lung cancer cells shifting to a mesenchymal, AXL-high state under TKI pressure; hormone-receptor-positive breast cancer shifting to a basal-like state under endocrine therapy).
- **Metastatic competence** — EMT enables dissemination; MET may be required for colonization at secondary sites.
- **Lineage plasticity in treatment resistance**: prostate cancers losing AR expression and transdifferentiating to neuroendocrine phenotype under androgen deprivation; EGFR-mutant lung adenocarcinomas transforming to small-cell lung cancer.

Plasticity is increasingly recognized as a therapeutic target — differentiation therapy (e.g., ATRA in APL), epigenetic drugs that lock cells in a differentiated state, and targeting the EMT/stemness axis.

### 9.13 Senescent cells *(Hanahan 2022)*

Cellular senescence — stable cell-cycle arrest with a secretory phenotype (SASP) — was long viewed as tumor-suppressive. The 2022 framework recognizes the dual role of senescent cells in cancer:

- **Tumor-suppressive senescence**: oncogene-induced senescence (OIS) is a barrier — p16/Rb or p53/p21 arrest of oncogene-activated cells; senescence limits premalignant expansion.
- **Pro-tumorigenic senescence**: senescent cells accumulate with age and therapy; their SASP secretes inflammatory cytokines (IL-6, IL-8), growth factors (VEGF, amphiregulin), and proteases that promote tumor growth, angiogenesis, and metastasis; senescent stromal cells create a permissive niche. Therapy-induced senescence (TIS) of tumor cells can paradoxically promote relapse.
- **Therapeutic implication**: **senolytics** (drugs selectively killing senescent cells — dasatinib + quercetin, navitoclax) are in clinical trials to reduce therapy side effects and prevent recurrence; senomorphic drugs suppress the SASP.

### 9.14 Polymorphic microbiomes *(Hanahan 2022)*

The 2022 framework formally recognizes the **tumor microbiome** — bacteria, viruses, and fungi residing within tumors and their surroundings — as modulators of cancer hallmarks:

- **Intratumor bacteria**: found in many solid tumors (colon, breast, pancreas, lung, prostate); Fusobacterium nucleatum in colorectal cancer promotes tumor growth via FadA adhesion to E-cadherin and immune modulation; intratumor bacteria metabolize chemotherapy drugs (gemcitabine inactivation by pancreatic cancer microbiome); bacteria can influence immunotherapy response.
- **Gut microbiome and immunotherapy**: the composition of the gut microbiota strongly predicts response to checkpoint inhibitors (e.g., Akkermansia muciniphila, Faecalibacterium prausnitzii associated with response; antibiotic use impairs ICI efficacy). Fecal microbiota transplantation is being tested to overcome resistance.
- **Oncogenic microbes**: established carcinogens (HBV/HCV, HPV, EBV, H. pylori, Schistosoma) detailed in Part 001.
- **Therapeutic horizon**: engineered bacteria for tumor-targeted delivery, microbiome-based biomarkers, and microbial modulation as an adjunct to systemic therapy.

### 9.15 Synthesis: how the hallmarks interlock

No hallmark operates in isolation. A concrete example — KRAS-mutant pancreatic cancer — illustrates the integration: mutant KRAS sustains proliferative signaling (MAPK/PI3K), drives metabolic rewiring toward glutamine and lipid synthesis, induces VEGF-mediated angiogenesis, promotes EMT and invasion, recruits immunosuppressive TAMs and MDSCs to avoid immune destruction, accumulates mutations under defective DNA repair (KRAS-mutant PDAC is typically MSS but mutationally chaotic), and harbors a distinctive intratumor microbiome that modulates therapy response. Modern oncology's therapeutic challenge is that inhibiting one hallmark selects for compensatory pathways — the rationale for combination therapy and for targeting the enabling characteristics (genomic instability → synthetic lethality; inflammation → anti-inflammatory adjuncts) alongside the hallmarks themselves.

---

## 10. ONCOGENES IN DETAIL

### 10.1 Principles of oncogenes

Oncogenes are **gain-of-function** alleles — mutations, amplifications, or translocations that convert a normal proto-oncogene into a driver. Classification by mechanism:

- **Growth factor oncogenes**: rare (e.g., PDGFB in dermatofibrosarcoma protuberans via COL1A1-PDGFB fusion).
- **Receptor tyrosine kinase oncogenes**: EGFR, ERBB2, MET, FGFR1–4, KIT, PDGFRA, RET, ALK, ROS1, NTRK1–3.
- **Signal transducers**: RAS (KRAS, NRAS, HRAS), BRAF, RAF1, PIK3CA, AKT1, JAK2.
- **Transcription factors**: MYC family (MYC, MYCN, LYL1), MYB, MLL/KMT2A fusions.
- **Cell-cycle regulators**: CCND1, CDK4, MDM2.
- **Anti-apoptotic**: BCL2.

Oncogenic activation mechanisms: point mutation (KRAS G12D), amplification (ERBB2, MYC, EGFR), chromosomal translocation creating fusion oncoproteins (BCR-ABL, ALK fusions, EWS-FLI1, PML-RARA, TMPRSS2-ERG), promoter insertion (retroviral integration activating MYC in leukemias), and viral oncoproteins (HPV E6/E7, EBV LMP1, HTLV-1 Tax).

### 10.2 The RAS family: KRAS, NRAS, HRAS

RAS proteins (KRAS, NRAS, HRAS; ~85% of RAS mutations are KRAS) are small GTPases cycling between inactive GDP-bound and active GTP-bound states. Oncogenic mutations at codons 12, 13, or 61 lock RAS in the GTP-bound state, constitutively activating RAF-MEK-ERK and PI3K-AKT.

- **Cancer distribution**: KRAS mutated in ~90% of pancreatic adenocarcinoma (G12D/V/R most common; G12C ~13% of PDAC and ~14% of NSCLC), ~40% of colorectal cancer (mutual exclusivity with anti-EGFR therapy response — KRAS-mutant CRC does not respond to cetuximab/panitumumab), ~30% of NSCLC (adenocarcinoma, mutually exclusive with EGFR/ALK alterations), ~5% of endometrial/ovarian. NRAS mutated in ~25% of melanoma and ~10% of AML. HRAS in ~10–15% of head and neck squamous cell carcinoma, bladder cancer.
- **Therapeutic targeting**: long considered "undruggable" — the GTP pocket is smooth with picomolar GTP affinity. Breakthroughs: **sotorasib and adagrasib** (KRAS G12C covalent inhibitors, FDA-approved 2021/2022) for NSCLC; **divarasib, glecirasib** next-generation; **KRAS G12D inhibitors** (MRTX1133, RMC-9805) in trials for PDAC; **SOS1 inhibitors, SHP2 inhibitors, and pan-KRAS inhibitors** in development; **downstream targeting** — MEK inhibitors (trametinib, cobimetinib) show limited single-agent activity in KRAS-mutant cancers but are rational in combinations; **ERK inhibitors** (ulixertinib) emerging; in CRC, EGFR antibodies combined with anti-angiogenics remain the standard for RAS-wildtype only.
- **Mutant-specific dependencies**: KRAS-mutant tumors are dependent on glutamine and macropinocytosis for nutrient uptake (see Section 13); co-mutations (STK11/LKB1, TP53) define biological subtypes with different immune and metabolic phenotypes — STK11-mutant KRAS tumors are immunologically cold.

### 10.3 MYC family

MYC (c-MYC), MYCN, and MYCL1 are transcription factors forming heterodimers with MAX to activate hundreds of genes governing proliferation, biosynthesis, metabolism, and stemness.

- **MYC dysregulation mechanisms**: gene amplification (MYC in breast cancer ~15–20%, neuroblastoma, small-cell lung cancer; MYCN amplification in ~20% of neuroblastoma defining high-risk disease), translocation (Burkitt lymphoma t(8;14) placing MYC under IGH enhancer; t(2;8), t(8;22) variants), viral insertion, upstream pathway activation (Wnt/β-catenin in colorectal, Notch in T-ALL), promoter mutations.
- **Biological consequences**: MYC drives the "addiction" to glutamine and serine/glycine metabolism, nucleotide biosynthesis, ribosome biogenesis, glycolysis (via HIF-1α stabilization and LDHA induction), and cell-cycle entry by sequestering MIZ1 away from p21/p15 promoters.
- **Therapeutic status**: no direct MYC inhibitor is clinically approved. Approaches in trials: MYC degradation via BET bromodomain inhibitors (JQ1-class — limited efficacy), inhibition of MYC's transcriptional machinery (CDK7 inhibitors, CDK9 inhibitors like zotiraciclib), OTX015/others; metabolic vulnerabilities (MYC-driven tumors may be sensitive to glutaminase inhibitors, CDK4/6 blockade in some contexts); synthetic lethality screens seeking MYC-specific dependencies.

### 10.4 HER2/ERBB2

ERBB2 (HER2) is a receptor tyrosine kinase with no known ligand — it activates by dimerization with other ERBB family members. Amplification/overexpression occurs in ~15–20% of breast cancers, ~15–20% of gastroesophageal adenocarcinomas, subsets of salivary gland, bladder, and biliary cancers.

- **Detection**: IHC (0/1+/2+/3+ scoring), FISH (HER2:CEP17 ratio), NGS (ERBB2 amplification).
- **Therapeutics**: trastuzumab (anti-HER2 mAb), pertuzumab (blocks dimerization), ado-trastuzumab emtansine (T-DM1 ADC), trastuzumab deruxtecan (T-DXd, topoisomerase-I ADC — DESTINY-Breast03/04/05 established it as standard), lapatinib/neratinib/tucatinib (TKIs; tucatinib brain-penetrant for HER2+ brain mets — HER2CLIMB), margetuximab. Landmark trials: trastuzumab in adjuvant (HERA, BCIRG 006), neoadjuvant (NeoSphere), metastatic ( Slamon 2001), and HER2+ gastric (ToGA).
- **Resistance**: HER2 loss, PIK3CA mutation, HER2 truncations, bypass via HER3/MET/EGFR, ADC payload resistance (SLFN11 loss).

### 10.5 BCR-ABL

The Philadelphia chromosome — t(9;22)(q34;q11) — creates the BCR-ABL1 fusion tyrosine kinase, the founding oncogene of targeted therapy.

- **Disease**: chronic myeloid leukemia (CML — >90% of cases), ~25–30% of Philadelphia-positive ALL, rare AML.
- **Mechanism**: BCR-ABL1 constitutively activates RAS-MAPK, PI3K-AKT, and JAK-STAT; BCR coiled-coil domain drives oligomerization and autophosphorylation.
- **Therapy**: imatinib (first-generation TKI — IRIS trial transformed CML into a chronic disease), then dasatinib, nilotinib, bosutinib, ponatinib (covers T315I gatekeeper mutation), asciminib (STAMP inhibitor — myristoyl-pocket binder, first-in-class). Treatment-free remission achievable in ~40–50% of patients who achieve deep molecular response.
- **Lessons**: the paradigm of oncogene addiction (leukemic cells are exquisitely dependent on BCR-ABL), TKI resistance via kinase domain mutations, and the clinical proof that a single molecular target can produce durable disease control.

### 10.6 ALK, ROS1, RET, NTRK, MET fusions and rearrangements

The "kinase fusion" family of oncogenes — originally discovered in hematologic malignancies, now recognized across solid tumors:

- **ALK** (anaplastic lymphoma kinase): ALK fusions in ~3–7% of NSCLC (EML4-ALK most common), ALK+ anaplastic large-cell lymphoma, inflammatory myofibroblastic tumor. Targeted by crizotinib, alectinib (ALEX trial — superior PFS vs crizotinib), brigatinib, lorlatinib (third-gen, covers resistance mutations incl. G1202R solvent-front mutations and compound mutations). Alectinib/lorlatinib have CNS penetration — critical since ALK+ NSCLC frequently metastasizes to brain.
- **ROS1**: ROS1 fusions in ~1–2% of NSCLC; treated with crizotinib, entrectinib, repotrectinib (next-gen).
- **RET**: RET fusions (KIF5B-RET, CCDC6-RET) and activating mutations in NSCLC, thyroid cancer; selpercatinib and pralsetinib approved.
- **NTRK1/2/3**: neurotrophin receptor fusions — extremely rare (<1% of solid tumors) but highly druggable; larotrectinib and entrectinib approved as **tissue-agnostic** therapies (first truly tumor-agnostic FDA approvals for NTRK fusion-positive cancers).
- **MET**: MET exon 14 skipping mutations (~3–4% of NSCLC) and MET amplification (drives EGFR-TKI resistance); capmatinib, tepotinib approved for exon 14 skipping; MET-directed TKIs (savolitinib, vebreltinib) and bispecifics/amivantamab (EGFR-MET bispecific) in development for acquired resistance.
- **Other fusions**: FGFR2/3 fusions (cholangiocarcinoma — pemigatinib, futibatinib; urothelial — erdafitinib for FGFR3 alterations); BRAF fusions; RAF1; PDGFR/FGFR1 in glioma; EWS-FLI1/ERG (Ewing sarcoma — transcription factor fusions, not directly druggable).

These fusions exemplify **oncogene addiction** and precision oncology: rare, targetable, with response rates of 60–80% to matched TKIs.

### 10.7 PIK3CA and the PI3K pathway

PIK3CA encodes the p110α catalytic subunit of PI3K. Hotspot mutations (E542K, E545K helical domain; H1047R kinase domain) occur in ~30–40% of breast cancers, ~15% of colorectal, endometrial (often with PTEN loss), and others.

- **Pathway**: PI3K → PIP3 → AKT → mTOR; parallel PTEN (phosphatase) dephosphorylates PIP3 as the brake.
- **Therapeutics**: alpelisib (PI3Kα-selective inhibitor — FDA-approved with fulvestrant for PIK3CA-mutant HR+/HER2− advanced breast cancer, SOLAR-1 trial); capivasertib (AKT inhibitor — CAPItello-291 in AKT-altered breast cancer); everolimus/temsirolimus (mTOR inhibitors — approved in breast/renal, limited efficacy as monotherapy); in combination with endocrine therapy and CDK4/6 inhibitors.
- **Feedback loops**: PI3K inhibition relieves feedback suppression of RTKs and induces HER3-dependent rebound — rationale for combining PI3K/AKT inhibitors with HER3-directed or endocrine agents.

### 10.8 Other recurrent oncogenes (reference table)

| Oncogene | Alteration | Cancer(s) | Targeted therapy |
|---|---|---|---|
| EGFR | Exon 19 del/L858R activating; T790M resistance; exon 20 insertions | NSCLC (~10–15% of adenocarcinoma, enriched in never-smokers, Asian) | Osimertinib (third-gen TKI — FLAURA), amivantamab+chemo (exon 20 ins — MARIPOSA), mobocertinib |
| BRAF | V600E (~50% melanoma, thyroid, hairy cell leukemia, colorectal subset); non-V600 fusions/class II/III | Melanoma, NSCLC, colorectal, glioma | Dabrafenib+trametinib (COMBI trials), encorafenib+binimetinib (CRC), vemurafenib |
| FGFR | FGFR2/3 fusions/amplifications; FGFR3 mutations in bladder | Cholangiocarcinoma, urothelial, breast (rare) | Pemigatinib, futibatinib, erdafitinib, infigratinib |
| KIT | Exon 11/9 mutations, exon 17 resistance | GIST (~80–85% KIT-mutant) | Imatinib, sunitinib, regorafenib, ripretinib |
| PDGFRA | D842V and other mutations | GIST (~5–10%) | Avapritinib (D842V), imatinib |
| JAK2 | V617F | MPNs (myelofibrosis, polycythemia vera, essential thrombocythemia — domain 43) | Ruxolitinib, fedratinib |
| IDH1/IDH2 | R132H/R140Q/R172 mutations | AML, cholangiocarcinoma, glioma (lower grade) | Ivosidenib, enasidenib, vorasidenib |
| CCND1 | Amplification/t(11;14) | Mantle cell lymphoma, breast | Palbociclib/ribociclib/abemaciclib (CDK4/6i) |
| CDK4 | Amplification/mutation | Melanoma, sarcoma, glioma | Palbociclib, ribociclib, abemaciclib, trilaciclib |
| MDM2 | Amplification | Sarcoma, glioma | Idasanutlin, milademetan (investigational) |
| NPM1 | Mutation (cytoplasmic) | AML (~30%) | Venetoclax-based; menin inhibitors (revumenib) investigational |
| FLT3 | Internal tandem duplication, TKD mutations | AML (~30%) | Midostaurin, gilteritinib, quizartinib, sorafenib |
| GNAS | R201 activating | IPMN, McCune-Albright | No approved direct inhibitor |
| CTNNB1/β-catenin | Exon 3 mutations (APC-loss context) | HCC, colorectal (APC-mutant), endometrial | Tegavivint, β-catenin degraders (investigational) |

---

## 11. TUMOR SUPPRESSOR GENES IN DETAIL

### 11.1 Principles

Tumor suppressors are **loss-of-function** alleles — mutations, deletions, epigenetic silencing, or LOH that remove brakes on proliferation, DNA repair, or differentiation. Two-hit hypothesis (Knudson): both alleles must be inactivated for tumor suppressor function to be lost (classic: RB1 in retinoblastoma; TP53 in Li-Fraumeni; APC in FAP). Modern understanding: haploinsufficiency (one copy insufficient) occurs for some suppressors (e.g., some DNA repair genes, TGFBR2); dominant-negative and gain-of-function mutant p53 effects complicate the model.

### 11.2 TP53 — the guardian of the genome

TP53 is the most frequently mutated gene in human cancer (~50% of all cancers; >80% in high-grade serous ovarian, ~60% of breast/triple-negative, ~45% of colorectal, ~30–40% of NSCLC, nearly universal in high-grade serous ovarian and most squamous carcinomas).

**Function as the "guardian of the genome":**
- **Cell-cycle arrest**: DNA damage → ATM/ATR/CHK1/CHK2 phosphorylate p53 (stabilizing it against MDM2-mediated degradation) → p53 transactivates p21 (CDKN1A) → G1 arrest; also G2/M arrest via 14-3-3σ, GADD45.
- **Apoptosis**: sustained/irreparable damage → p53 induces BAX, PUMA, NOXA → mitochondrial permeabilization → intrinsic apoptosis.
- **DNA repair**: transactivates repair genes (GADD45, XPC, p53R2); coordinates repair pathway choice.
- **Senescence**: low-level oncogenic stress → p53/p21 → senescence (OIS barrier).
- **Metabolic regulation**: p53 promotes oxidative phosphorylation, inhibits glycolysis (via TIGAR), supports antioxidant defense (SESN1/2, GPX1).
- **Anti-angiogenesis**: induces thrombospondin-1, inhibits VEGF.
- **Genome stability maintenance**: p53 loss → centrosome amplification, chromosomal instability, tetraploidization.

**Mutation spectrum**: missense mutations in the DNA-binding domain (codons 175, 245, 248, 273, 282 — "hotspot" residues); mutations classified by effect — loss-of-function (null), dominant-negative, and **gain-of-function** (mutant p53 acquiring oncogenic activities: enhanced invasion, genomic instability, metabolic rewiring, immune evasion).

**Clinical implications**:
- TP53 mutation correlates with high-grade, aggressive biology, poor prognosis, chemoresistance, and genomic instability (COSMIC SBS signatures).
- **TP53 as a biomarker**: detected by IHC (aberrant overexpression = missense mutation; complete loss = deletion/nonsense) and NGS; guides prognosis in many tumor types.
- **Therapeutic targeting — the holy grail**: decades of failed attempts (MDM2 inhibitors like idasanutlin, APR-246/eprenetapopt for mutant p53 — mixed results); emerging approaches: mutant-p53 reactivators, p53 pathway restoration, synthetic lethality in TP53-mutant tumors (ATR inhibitors — berzosertib, ceralasertib; WEE1 inhibitors — adavosertib; POLθ inhibitors — synthetic lethality with HR deficiency).
- **Li-Fraumeni syndrome**: germline TP53 mutation → predisposition to sarcomas, breast cancer, brain tumors, adrenocortical carcinoma, leukemia — the archetypal cancer predisposition syndrome.

### 11.3 RB1 — the retinoblastoma pathway

RB1 (retinoblastoma protein) is the gatekeeper of the G1/S transition: hypophosphorylated RB binds E2F, repressing S-phase genes; cyclin D-CDK4/6 and cyclin E-CDK2 phosphorylate RB, releasing E2F.

- **Loss-of-function consequences**: RB1 deletion/mutation in retinoblastoma (biallelic — Knudson's paradigm), osteosarcoma, small-cell lung cancer (~90% RB1 loss), triple-negative breast cancer subset, glioblastoma.
- **Therapeutic irony**: CDK4/6 inhibitors (palbociclib, ribociclib, abemaciclib) are **most effective in RB-intact tumors** — they prevent RB phosphorylation, enforcing the G1 arrest that functional RB mediates. RB1 loss confers primary resistance. This makes RB1 status a predictive biomarker (IHC/Rb protein) for CDK4/6i eligibility.
- **Viral oncoproteins**: HPV E7, SV40 large T, adenovirus E1A all bind and inactivate RB — explaining cervical and other virus-associated cancers.

### 11.4 APC/Wnt pathway

The **Wnt/β-catenin pathway** drives intestinal stem cell proliferation; APC is its chief negative regulator.

- **APC function**: part of the destruction complex (APC + AXIN + GSK3β + CK1α) that phosphorylates β-catenin for proteasomal degradation. APC loss → β-catenin accumulation → TCF/LEF transcription of MYC, CCND1, LGR5, AXIN2.
- **Mutations**: APC mutated in ~80% of sporadic colorectal cancers and ~100% of FAP (familial adenomatous polyposis — hundreds to thousands of colorectal polyps, near-certain CRC without colectomy). Also mutated in desmoid tumors (often APC or CTNNB1), endometrial, gastric.
- **β-catenin (CTNNB1) mutations**: exon 3 mutations stabilizing β-catenin — HCC (~30%), endometrial (~20%), colorectal (~5–10% mutually exclusive with APC). RNF43 mutations also stabilize β-catenin (porcupine inhibitor ETC-159 sensitivity — investigational).
- **Therapeutic implications**: Wnt pathway is notoriously hard to drug (no approved inhibitors; porcupine inhibitors, β-catenin degraders, FZD antibodies in trials); APC/CTNNB1 status informs prognosis and emerging Wnt-directed therapies; FAP patients require intensive surveillance (annual colonoscopy from teens) and prophylactic surgery options.
- **Other Wnt components**: RNF43/ZNRF3 E3 ligases (mutated in ~10–15% CRC, MSI cancers), RSPO fusions (rare), AXIN2, TCF/LEF transcription factors.

### 11.5 PTEN and the PI3K pathway

PTEN is a lipid phosphatase converting PIP3 → PIP2, terminating PI3K signaling.

- **Loss mechanisms**: mutation (endometrial ~30%, glioblastoma ~40%, prostate, breast), deletion (10q23 — common in glioma, prostate), epigenetic silencing, post-translational regulation.
- **Consequences**: unrestrained AKT/mTOR signaling → proliferation, survival, metabolism; also PTEN's non-lipid functions (protein phosphatase toward FAK, MAPK; nuclear functions in DNA repair, genomic stability — PTEN maintains HR proficiency).
- **Clinical significance**: PTEN loss predicts poor prognosis in endometrial, prostate, glioma; PTEN-mutant endometrial cancers may respond to AKT/mTOR inhibitors; PTEN loss is a mechanism of resistance to PI3K/AKT inhibition and endocrine therapy in breast cancer; PTEN germline mutations cause **Cowden syndrome** (breast, thyroid, endometrial cancers; hamartomas) — PTEN hamartoma tumor syndrome.
- **Synthetic lethality**: PTEN-deficient tumors show PARP inhibitor sensitivity in some contexts (HR defects) — exploited in trials.

### 11.6 BRCA1 and BRCA2 — homologous recombination and genomic guardians

BRCA1 and BRCA2 are essential for **homologous recombination (HR)** — the high-fidelity repair pathway for double-strand breaks using the sister chromatid as template.

- **Mechanism**: BRCA1 (with PALB2, BRIP1) loads BRCA2-RAD51 onto resected DSBs; RAD51 mediates strand invasion and accurate repair. Loss → error-prone repair via NHEJ → genomic instability, chromosomal rearrangements.
- **Cancer association**: BRCA1 germline mutations → ~55–72% lifetime breast cancer risk (often triple-negative, early-onset), ~39–44% ovarian cancer risk, increased prostate, pancreatic risk. BRCA2 → breast (~45–69%), ovarian (~11–17%), prostate (~20% lifetime in some series), pancreatic (~5–10%), melanoma. Both genes mutated somatically across cancers.
- **HR deficiency (HRD) signature**: genomic scars (LOH, TAI, LST) and mutational signature 3 identify HRD tumors regardless of BRCA status — the basis of PARP inhibitor eligibility expansion ("BRCAness").
- **Therapeutic exploitation — PARP inhibitor synthetic lethality**: PARP inhibitors (olaparib, niraparib, rucaparib, talazoparib) trap PARP on DNA, generating lesions requiring HR repair; HRD cells cannot repair → synthetic lethality. Landmark trials: OlympiA (olaparib adjuvant in HER2− high-risk breast with germline BRCA — improved invasive DFS and OS), SOLO-1 (olaparib maintenance in BRCA-mutant ovarian — unprecedented PFS), PROfound (olaparib in BRCA-mutant metastatic prostate), POLEM (dostarlimab actually — dMMR; but POLEM is immunotherapy; POLO for olaparib in germline BRCA pancreatic). HRD-positive (non-BRCA) tumors also respond — "BRCAness."
- **Resistance**: BRCA reversion mutations restoring the reading frame, 53BP1 loss restoring HR, drug efflux, replication fork stabilization.
- **Clinical genetics**: universal germline testing for BRCA1/2 now recommended in ovarian, pancreatic, metastatic prostate, and high-risk breast; guides PARP inhibitor use, risk-reducing surgery (mastectomy, salpingo-oophorectomy), and family cascade testing.

### 11.7 DNA mismatch repair genes and MSI

The **mismatch repair (MMR)** system — MLH1, MSH2, MSH6, PMS2 (with EXO1) — corrects base-base mismatches and insertion/deletion loops during DNA replication.

- **MMR deficiency (dMMR/MSI-H)**: causes microsatellite instability — slippage errors in repetitive sequences — and dramatically elevated mutation rates. Etiology: **Lynch syndrome** (germline MSH2/MLH1/MSH6/PMS2/EPCAM mutations — hereditary CRC, endometrial, ovarian, gastric, urinary tract, sebaceous neoplasms; Amsterdam criteria/Bethesda guidelines for testing), or **sporadic** dMMR via MLH1 promoter hypermethylation (~15% of CRC, ~30% of endometrial) often associated with BRAF V600E ("serrated pathway").
- **Consequences**: MSI-H/dMMR tumors have the highest mutational burden (~10–100 mutations/Mb) and neoantigen load — the most immunogenic solid tumors; respond exceptionally to PD-1 blockade (pembrolizumab's first **tissue-agnostic** approval was for MSI-H/dMMR solid tumors — KEYNOTE-158; CheckMate-142 nivolumab in CRC).
- **Clinical testing**: IHC for the four MMR proteins (loss pattern identifies the gene), PCR-based MSI testing (Bethesda panel — MSI-H/MSI-L/MSS), NGS TMB and MSI algorithms; universal MMR/MSI testing now standard for all newly diagnosed CRC and endometrial cancer.
- **Other DNA repair syndromes**: POLE/POLD1 proofreading mutations (ultramutated tumors — excellent prognosis, immunotherapy-sensitive), Fanconi anemia pathway (FANCA–FANCV — crosslink repair; FA patients → leukemia, solid tumors; platinum sensitivity), ATM, CHEK2, PALB2 (moderate-penetrance breast/ovarian/pancreatic), RAD51 paralogs.

### 11.8 POLE/POLD1 — the ultra-mutator phenotype

POLE (polymerase epsilon catalytic subunit) and POLD1 (polymerase delta) possess 3'→5' exonuclease proofreading domains. Hotspot mutations (POLE P286R, V411L; POLD1 L424V) abolish proofreading → **ultramutation** (>100 mutations/Mb, often >500).

- **Clinical**: ~1–3% of CRC, endometrial; associated with excellent prognosis in localized disease (near-zero recurrence risk); extremely high neoantigen load → robust immunotherapy responses even in MSS context.
- **Distinguish from dMMR**: POLE-mutant tumors are MSS but ultramutated — a distinct molecular class requiring NGS to detect (IHC MMR normal, PCR MSI stable).

### 11.9 Other tumor suppressors — reference

| Gene | Function | Cancer association | Clinical notes |
|---|---|---|---|
| NF1/NF2 | RAS GAP (NF1), merlin/Hippo (NF2) | Neurofibromatosis syndromes, glioma, schwannoma, mesothelioma | NF1 → MPNST risk; NF2 → bilateral vestibular schwannomas |
| VHL | HIF-1α degradation (E3 ligase) | Clear cell RCC, hemangioblastoma, pheochromocytoma | VHL disease; sporadic ccRCC ~90% VHL loss; HIF-driven angiogenesis |
| STK11/LKB1 | AMPK upstream kinase; metabolism, polarity | Peutz-Jeghers syndrome; KRAS-mutant PDAC/NSCLC subset | LKB1-mutant tumors: cold immune phenotype, metabolic dependencies |
| SMAD4/DCC | TGF-β signaling, 18q deletion | Pancreatic (~55%), CRC, juvenile polyposis | SMAD4 loss → poor prognosis PDAC; TGF-β pathway evasion |
| CDKN2A | p16INK4a (CDK inhibitor), p14ARF (MDM2 inhibitor) | Melanoma (~50%), pancreatic (~95%), glioma | Homozygous deletion common; ARF loss → p53 destabilization |
| CDH1 | E-cadherin adhesion | Hereditary diffuse gastric cancer (HDGC), lobular breast | Germline → prophylactic gastrectomy; sporadic lobular breast |
| RUNX1, CBL, WT1 | Transcription/ubiquitin | Hematologic (domain 43) | — |
| TGFBR1/2 | TGF-β receptor | Loeys-Dietz syndrome; CRC subset | — |
| BAP1 | Chromatin remodeler, DDR | Uveal melanoma, mesothelioma, RCC, BAP1 tumor predisposition | Germline BAP1 → melanoma, mesothelioma, RCC |
| SDH genes | TCA enzyme | Pheochromocytoma/paraganglioma, GIST, renal | SDHB → metastatic risk |
| MEN1 | Transcriptional repressor | MEN1 syndrome (parathyroid, pituitary, pancreatic NETs) | — |

---

## 12. CANCER METABOLISM IN DETAIL

### 12.1 The Warburg effect: aerobic glycolysis

Cancer cells preferentially metabolize glucose by glycolysis even in oxygen (aerobic glycolysis — Warburg, 1920s; Nobel 1931). The phenotype: massive glucose uptake (FDG-PET imaging exploits this via GLUT1/3 and hexokinase II), lactate production, and relatively inefficient ATP yield — compensated by high glycolytic flux.

**Why glycolysis despite oxygen?** Not primarily for ATP but for **biosynthetic precursors**: glycolytic intermediates feed nucleotide, amino acid, and lipid synthesis; NADPH via pentose phosphate pathway for reductive biosynthesis and ROS defense; lactate exported via MCT1/MCT4 acidifies the microenvironment (immune suppression, invasion, therapy resistance). Oncogenic drivers: MYC, KRAS, HIF-1α, PI3K-AKT-mTOR, p53 loss.

**Regulation**: GLUT1/3 upregulation, hexokinase II overexpression, PFK-1 activation, PKM2 (less active dimeric form accumulating upstream intermediates for biosynthesis), LDHA, MCT1/4 lactate transporters.

**Therapeutic implications**: FDG-PET is diagnostic/staging standard; metabolic targeting in trials — hexokinase inhibitors (2-DG), LDHA inhibitors, MCT1 inhibitors, PKM2 activators, IDH inhibitors (approved for IDH-mutant cancers — redirect metabolism), glutaminase inhibitors (telaglenastat — failed phase 3 in RCC but context-dependent), phenformin/biguanides (mitochondrial complex I — metformin epidemiology), dietary interventions (ketogenic — investigational).

### 12.2 Glutamine addiction

Many cancers are **glutamine-addicted**: glutamine is the major nitrogen donor for nucleotide and amino acid synthesis, a carbon source via glutaminolysis (GLS → glutamate → α-KG entering TCA), and maintains redox balance via glutathione.

- **Drivers**: MYC, KRAS, mTORC1; ASCT2 (SLC1A5) transporter upregulation; GLS1/GLS2 isoforms.
- **Context**: KRAS-mutant PDAC uses glutamine for redox homeostasis and macropinocytosis-derived amino acids; triple-negative breast and MYC-driven cancers are glutamine-dependent.
- **Therapeutics**: glutaminase inhibitors (telaglenastat/CB-839 — phase 3 failure in RCC 2023, ongoing in other contexts), ASCT2 inhibitors, amino acid deprivation strategies (arginine deiminase — pegargiminase approved in Japan for arginine-auxotrophic cancers; asparaginase in ALL), methionine restriction, serine/glycine targeting in MYC-driven tumors.
- **Synthetic lethality**: MYC-driven tumors may be selectively sensitive to glutamine or serine/glycine pathway inhibition.

### 12.3 Lipid metabolism rewiring

Cancer cells reprogram lipid metabolism for membrane biogenesis (proliferation), signaling (lipid second messengers — PIP3, ceramide, prostaglandins), energy storage, and redox (NADPH via fatty acid oxidation/PPP).

- **FASN (fatty acid synthase)**: de novo lipogenesis upregulated in many cancers — target of TVB-2640 (denifanstat, phase 3 in NSCLC/HCC — results mixed/negative 2024), C75 (preclinical).
- **Cholesterol metabolism**: SREBP pathway activation; LDL receptor upregulation; statins show epidemiologic cancer associations (mixed evidence); ACAT/SOAT inhibitors, LXR agonists in trials.
- **Fatty acid oxidation**: CPT1A (etomoxir), PPARα — some cancers (especially under metabolic stress, dormant cells, therapy-resistant states) depend on FAO.
- **Lipid signaling**: COX-2/prostaglandins (celecoxib chemoprevention — APPROVe/PreSAP trials; colorectal adenoma reduction), sphingolipid metabolism (ceramide — pro-apoptotic; sphingosine-1-phosphate — pro-survival; S1P inhibitors — fingolimod repurposing trials), eicosanoid pathways.
- **Nutrient exchange in TME**: metabolic symbiosis — hypoxic tumor cells produce lactate consumed by oxygenated cells; stromal cells (CAFs) provide alanine, lactate, fatty acids to tumor cells (reverse Warburg effect in some contexts).

### 12.4 Other metabolic hallmarks

- **Nucleotide metabolism**: TK1, RRM2 (ribonucleotide reductase — target of gemcitabine), DHODH, MTHFD — antifolate chemotherapy targets this axis.
- **Amino acid dependencies**: arginine auxotrophy (ASS1 loss — pegargiminase), asparagine (ALL — asparaginase), tryptophan/kynurenine (IDO1 immunosuppression), cysteine/glutathione (xCT/SLC7A11 — ferroptosis defense), serine/glycine.
- **One-carbon metabolism**: folate cycle, methionine cycle — antifolates (methotrexate, pemetrexed) exploit this.
- **Redox homeostasis**: ROS as signaling molecules; antioxidant systems (NRF2 pathway — KEAP1/NRF2 mutations in NSCLC, HCC; NRF2 activation → therapy resistance and poor prognosis — KEAP1/NRF2-mutant NSCLC subset; target: KEAP1-NRF2 pathway inhibitors, glutathione depletion).
- **pH regulation**: CAIX (carbonic anhydrase IX) under hypoxia; NHE1, V-ATPases; tumor acidity as therapeutic target.

---

## 13. THE TUMOR MICROENVIRONMENT IN DETAIL

The tumor microenvironment (TME) comprises cancer cells plus a complex ecosystem of stromal cells, immune cells, extracellular matrix, vasculature, and signaling molecules. The TME is not passive scaffolding — it actively shapes tumor initiation, progression, therapy response, and metastasis. Far from being uniformly immunosuppressive, the TME exhibits spatial and temporal heterogeneity: inflamed (immune-infiltrated) vs excluded vs desert phenotypes, which predict immunotherapy response.

### 13.1 Cancer-associated fibroblasts (CAFs)

CAFs are the most abundant stromal cell type — activated fibroblasts/myofibroblasts that remodel the ECM and secrete growth factors.

- **Origins**: resident fibroblasts, mesenchymal stem cells, endothelial cells (via EndMT), pericytes, adipocytes.
- **Subtypes**: inflammatory CAFs (iCAFs — secrete IL-6, LIF, CXCL12), myofibroblastic CAFs (myCAFs — α-SMA+, ECM deposition), antigen-presenting CAFs (apCAFs — MHC-II+, can activate T cells in pancreatic cancer).
- **Protumorigenic functions**: ECM remodeling (collagen I, fibronectin, hyaluronan — desmoplasia in PDAC creates a physical barrier to drug delivery); growth factor secretion (HGF, FGF, TGF-β, CXCL12); metabolic support (lactate, alanine, fatty acid provision — "reverse Warburg"); immune modulation (CXCL12 recruiting Tregs, TGF-β suppressing T cells, PD-L1 expression); therapy resistance (stromal shielding — hedgehog pathway in PDAC; FAP-targeted strategies).
- **Dual roles**: some CAF subtypes restrain tumors (tumor-restricting CAFs in pancreatic cancer — deletion accelerates PDAC in some models); context-dependent.
- **Therapeutic targeting**: FAP-directed agents (FAP-ADC, FAP-CAR-T, FAP radioligands), hedgehog inhibitors (vismodegib — failed in PDAC phase 3, SONAR trial ongoing), stroma-depleting strategies, TGF-β inhibitors.

### 13.2 Tumor-associated macrophages (TAMs)

TAMs derive from monocytes recruited by tumor-derived CSF-1, CCL2, and other chemoattractants; they polarize along a spectrum from M1-like (pro-inflammatory, anti-tumor) to M2-like (pro-tumorigenic, immunosuppressive, tissue-repair).

- **Protumorigenic functions**: immunosuppression (IL-10, TGF-β, arginase-1, PD-L1 expression); angiogenesis (VEGF, FGF, MMPs); ECM remodeling (MMP2/9, cathepsins); tumor cell support (EGF, HGF, IGF-1); metastasis promotion (CCL2-CCL5 axes recruiting Tregs, tumor cell intravasation support); therapy resistance.
- **CSF-1/CSF-1R axis**: tumors produce CSF-1 recruiting macrophages expressing CSF-1R — target of emactuzumab, pexidartinib (approved for TGCT — tenosynovial giant cell tumor, a CSF-1R-driven neoplasm), cabiralizumab; combinations with checkpoint inhibitors in trials.
- **Therapeutic strategies**: CSF-1R inhibitors, CCL2/CCR2 inhibitors, CD40 agonists (reprogram TAMs to anti-tumor), STING agonists, TLR agonists, TAM-repolarizing approaches.

### 13.3 Regulatory T cells (Tregs)

Tregs (CD4+CD25+FOXP3+) suppress anti-tumor immunity through CTLA-4, IL-10, TGF-β, and direct contact inhibition.

- **Tumor infiltration**: high Treg density correlates with poor prognosis in many cancers (ovarian, breast, colorectal — though context-dependent; in CRC intratumoral Tregs may paradoxically associate with better prognosis in some analyses).
- **Chemokine recruitment**: CCL22/CCR4, CCL28/CCR10 axes recruit Tregs to tumors.
- **Therapeutic targeting**: anti-CTLA-4 (ipilimumab — depletes intratumoral Tregs via ADCC), anti-CCR4 (mogamulizumab — approved for ATLL, trials in solid tumors), Treg-depleting strategies; challenges — systemic Treg depletion risks autoimmunity.

### 13.4 Myeloid-derived suppressor cells (MDSCs)

MDSCs are immature myeloid cells (polymorphonuclear PMN-MDSCs and monocytic M-MDSCs) expanded in cancer, suppressing T-cell responses.

- **Mechanisms**: arginase-1 and iNOS deplete arginine (T-cell starvation); ROS and peroxynitrite; TGF-β and IL-10; Treg induction; PD-L1 expression.
- **Clinical significance**: MDSC expansion correlates with advanced stage, poor prognosis, and resistance to chemotherapy and immunotherapy; elevated in virtually all solid tumors and hematologic malignancies.
- **Therapeutic targeting**: arginase inhibitors (INCB001158 — trials in NSCLC/CRC), iNOS inhibitors, CSF-1R inhibitors (reduce M-MDSC), all-trans retinoic acid (differentiation therapy), STAT3 inhibitors, CXCR2 inhibitors (PMN-MDSC recruitment).

### 13.5 Other TME components

- **Endothelial cells**: tumor vasculature — abnormal, leaky, hypoxic; tip/stalk cell dynamics; endothelial-tumor cell interactions (vascular mimicry by tumor cells); lymphatic vessels mediate metastasis to lymph nodes; high endothelial venules (HEVs) — specialized vessels that can facilitate T-cell entry when induced (HEV induction as immunotherapy strategy).
- **Adipocytes**: cancer-associated adipocytes provide fatty acids, aromatase (estrogen production in breast/prostate), adipokines (leptin — proliferation; adiponectin — protective).
- **Neurons and glia**: perineural invasion is a route of spread and poor prognostic feature (pancreatic, prostate, head/neck cancers); neurotrophic signaling (NGF/TrkA) promotes tumor growth; denervation experiments show neural dependence.
- **Extracellular matrix**: collagen I/III/IV, fibronectin, laminin, hyaluronan, proteoglycans; stiffness (mechanotransduction via integrins, YAP/TAZ, FAK) promotes proliferation and invasion; matrix metalloproteinases (MMPs) degrade ECM enabling invasion; LOX-mediated collagen crosslinking stiffens matrix; ECM as drug-delivery barrier (PDAC desmoplasia); ECM components as prognostic/therapeutic targets (hyaluronidase — PEGPH20 trials failed phase 3; focal adhesion kinase inhibitors).
- **Soluble factors**: cytokines (IL-6, IL-8/CXCL8, TNF-α, TGF-β), chemokines, growth factors, exosomes (tumor-derived vesicles carrying proteins, miRNAs, DNA — pre-metastatic niche preparation), metabolites (lactate, adenosine, kynurenine, succinate — oncometabolite in SDH/FH-deficient tumors activating HIF).
- **Hypoxia/HIF-1α** (see 13.6).
- **Nerves, lymphatics, and the pre-metastatic niche**: tumor-secreted factors (VEGF, TNF-α, TGF-β, exosomes carrying integrins α6β4/α6β1 directing organotropism — see Section 15) prepare distant organs before tumor cells arrive.

### 13.6 Hypoxia and HIF-1α

Tumor hypoxia (<1% O2 in regions) arises from rapid growth outstripping the abnormal vasculature. Hypoxia-inducible factors (HIF-1α/HIF-1β heterodimer; HIF-2α) are stabilized under low oxygen, transactivating ~100+ genes:

- **Angiogenesis**: VEGF-A, PDGF, angiopoietins.
- **Glycolysis**: GLUT1, HK2, LDHA, MCT4 — the Warburg program is HIF-driven.
- **pH regulation**: CAIX, NHE1.
- **Metastasis**: EMT inducers (SNAIL, TWIST), MMPs, lysyl oxidase.
- **Stemness**: OCT4, NANOG, SOX2 maintenance.
- **Immune evasion**: PD-L1 upregulation, recruitment of Tregs/MDSCs/TAMs, adenosine generation.
- **Therapy resistance**: radiation requires oxygen (hypoxic cells radioresistant ~3×); chemotherapy delivery impaired by poor perfusion; HIF-1α stabilizes oncogenic drivers.

**Therapeutic implications**: hypoxia-activated prodrugs (TH-302/evofosfamide — mixed results), HIF-1α inhibitors (in trials — PT2385/PT2977 selective HIF-2α inhibitors approved for VHL-associated RCC — belzutifan, first-in-class HIF-2α inhibitor), oxygenation strategies (hyperbaric, carbogen breathing during radiation), anti-angiogenics paradoxically normalize vasculature improving oxygenation and drug delivery.

---

## 14. METASTASIS IN DETAIL

### 14.1 Overview and clinical significance

Metastasis is the defining lethal feature of cancer — responsible for ~90% of cancer deaths. A primary tumor may be curable by local therapy, but once cells disseminate, systemic disease renders local control insufficient. Understanding the metastatic cascade is essential for staging, treatment sequencing, and developing anti-metastatic strategies.

### 14.2 The invasion-metastasis cascade

The cascade has sequential, rate-limiting steps, each inefficient — which is why metastasis is rare relative to tumor cell shedding:

1. **Local invasion**: tumor cells breach the basement membrane and invade surrounding stroma. Mechanisms: EMT (loss of E-cadherin, gain of N-cadherin/vimentin — SNAIL, SLUG, TWIST, ZEB1/2 transcription factors), protease secretion (MMPs degrade ECM; cathepsins; ADAM metalloproteinases), actin-based motility (lamellipodia, filopodia; invadopodia — actin-rich protrusions concentrating MMPs), Rho-ROCK contractility, collective vs single-cell invasion (many carcinomas invade as clusters/streams — collective invasion may be more metastatically competent).
2. **Intravasation**: tumor cells enter blood or lymphatic vessels — often at the invasive front where CAFs, TAMs, and endothelial cells facilitate; tumor-associated lymphangiogenesis (VEGF-C/VEGFR-3) mediates lymph node metastasis; perineural invasion as an additional route.
3. **Circulation survival**: cells in transit face anoikis (detachment-induced death), shear stress, immune attack (NK cells), and complement. Survival mechanisms: anoikis resistance (integrin-FAK-SRC, BCL-2 family), platelet cloaking (tumor cell-platelet aggregates shield from NK), neutrophil entrapment (NETs), cluster survival (CTC clusters have ~50× metastatic potential of single CTCs).
4. **Arrest and extravasation**: CTCs arrest in capillary beds (mechanical trapping, size; active adhesion via selectins, integrins — VCAM-1, ICAM-1 on activated endothelium). Extravasation: tumor cells extend protrusions, disrupt endothelial junctions (VE-cadherin, JAMs), transmigrate into tissue.
5. **Micrometastasis formation and colonization**: surviving cells must proliferate in the foreign microenvironment — most micrometastases fail (dormancy, immune elimination, incompatible niche). Successful colonization requires adaptation (MET — mesenchymal-epithelial transition may restore proliferative program; or persistent stem-like state).

### 14.3 Metastatic inefficiency

The cascade is extraordinarily inefficient: millions of cells shed daily from a tumor, yet only a tiny fraction form macrometastases. This inefficiency has implications:

- **Dormancy**: disseminated tumor cells may remain quiescent for years/decades — the basis of late recurrences (ER+ breast cancer recurrences 10–20+ years post-diagnosis; melanoma dormancy). Dormancy mechanisms: quiescence (G0 arrest), balanced proliferation/death, immune equilibrium, angiogenic dormancy (micrometastases <1–2 mm³ cannot sustain growth without neovascularization — "angiogenic dormancy"). Dormant cells are resistant to chemotherapy (which targets proliferating cells) but may be susceptible to immunotherapy or differentiation therapy.
- **Pre-metastatic niche**: primary tumor secretes factors (VEGF, TNF-α, TGF-β, lysyl oxidase, exosomes with integrins α6β4/α6β1 directing lung/liver tropism, MMP9, S100A4) that prepare distant organs — recruiting bone marrow-derived cells (VEGFR1+ progenitors, macrophages), depositing fibronectin, altering ECM — creating a supportive soil before tumor cells arrive. Exosome integrin patterns predict organotropism (lung vs liver vs brain).

### 14.4 Seed and soil hypothesis

Paget's 1889 observation: metastases distribute non-randomly — breast cancer to bone/lung/liver/brain, prostate to bone, colorectal to liver, neuroblastoma to bone marrow. Mechanisms:

- **Mechanical/anatomical**: first-pass filtration (portal circulation → liver for GI cancers; Batson's vertebral venous plexus → spine; lymphatic drainage routes).
- **Molecular compatibility (Paget's "soil")**: organ-specific adhesion molecules, chemokine receptors matching target organ chemokines (CXCR4-CXCL12 for bone marrow/lung; CCR7-CCL21 for lymph nodes), growth factor availability (IGF-1 in bone/lung supporting prostate/breast metastases), metabolic compatibility (liver lipids for CRC; brain's glucose dependence and BBB).
- **Exosome-mediated organotropism**: tumor exosome integrin expression directs pre-metastatic niche formation in specific organs.
- **Clinical correlation**: organotropism guides surveillance imaging (bone scans for prostate/breast; brain MRI for HER2+/EGFR-mutant lung/ melanoma; liver imaging for CRC) and adjuvant therapy decisions.

### 14.5 Common metastatic sites and patterns

| Primary | Common metastatic sites | Route |
|---|---|---|
| Breast | Bone (~70%), lung, liver, brain | Hematogenous + lymphatic |
| Colorectal | Liver (~50%), lung, peritoneum | Portal vein → liver first |
| Prostate | Bone (osteoblastic — ~90% of mCRPC) | Batson's plexus, hematogenous |
| Lung (NSCLC) | Adrenal, brain, bone, liver | Hematogenous + lymphatic |
| Melanoma | Lung, liver, brain, bone, subcutaneous | Hematogenous (wide distribution) |
| Pancreatic | Liver, peritoneum, lung | Hematogenous + transcoelomic |
| Ovarian | Peritoneum (transcoelomic seeding — omental cake) | Peritoneal fluid dissemination |
| Renal cell | Lung, bone, liver, brain | Hematogenous (hypervascular) |
| Testicular | Retroperitoneal nodes → lung/liver | Lymphatic then hematogenous |

### 14.6 Lymphatic metastasis

Tumor-associated lymphangiogenesis (VEGF-C/VEGF-D → VEGFR-3 on lymphatic endothelium) generates new lymphatic vessels draining tumor cells to regional lymph nodes. Lymph node involvement is a staging criterion (N in TNM) and prognostic factor. Sentinel lymph node biopsy (blue dye/radiocolloid mapping) identifies the first draining node — if negative, regional nodes can be spared (breast, melanoma, endometrial, cervical). Lymphatic spread patterns are relatively predictable by primary site (e.g., breast → axillary; melanoma → basin nodes; testicular → para-aortic).

### 14.7 Metastasis-specific biology by cancer type

- **Bone metastasis**: vicious cycle — tumor cells secrete PTHrP → osteoblast RANKL → osteoclast activation → bone resorption releasing TGF-β, IGF-1, calcium → tumor growth. Osteoblastic (prostate — Wnt signaling) vs osteolytic (breast, myeloma, lung). Bone-targeted agents: bisphosphonates (zoledronic acid), denosumab (RANKL inhibitor) — prevent skeletal-related events; radium-223 (alpha emitter targeting bone metastases in prostate — ALSYMPCA trial).
- **Brain metastasis**: protected by blood-brain barrier; mechanisms — transendothelial migration, vessel co-option; common from lung (EGFR-mutant, ALK+ — high CNS tropism), breast (HER2+, TNBC), melanoma, renal. CNS-penetrant TKIs essential (osimertinib, alectinib, lorlatinib, tucatinib, encorafenib+binimetinib for BRAF melanoma brain mets).
- **Liver metastasis**: portal drainage makes liver the first-pass site for GI cancers; hepatic stellate cells, liver-specific adhesion (fibronectin, collagen), metabolic adaptation to hepatic microenvironment; colorectal liver mets may be resectable/ablatable — potentially curable oligometastatic disease.
- **Peritoneal metastasis**: transcoelomic seeding — ovarian (omental cake), gastric, pancreatic, colorectal; HIPEC (hyperthermic intraperitoneal chemotherapy) at cytoreductive surgery for selected patients.
- **Adrenal metastasis**: common in lung cancer — often asymptomatic incidental findings; surgical resection for isolated adrenal met possible.
- **Oligometastatic disease**: limited metastatic burden (1–5 lesions) — potentially curable with metastasectomy, SBRT, or ablation combined with systemic therapy (oligometastatic paradigm — Gomez trials in NSCLC showed PFS benefit of local consolidative therapy + maintenance; SABR-COMET trial suggested OS benefit in oligometastatic solid tumors).

### 14.8 Mechanisms of metastatic competence — synthesis

Metastatic competence requires the convergence of: genomic alterations enabling invasion/motility/survival (EMT program, anoikis resistance, stemness), microenvironmental interactions (CAFs, TAMs, platelet cloaking), and organ-specific adaptation (seed-soil compatibility, metabolic rewiring). The inefficiency of the cascade means that therapies could theoretically intervene at any step — yet few anti-metastatic drugs are approved. Adjuvant therapy (post-resection systemic treatment of micrometastatic disease) is the clinical expression of anti-metastatic intent; circulating tumor cell and ctDNA monitoring increasingly guide adjuvant decisions.

---

## SUMMARY OF PART 003

This installment delivered mechanistic depth on cancer biology: the Hanahan 2022 hallmarks framework with all eleven hallmarks (proliferative signaling, growth suppressor evasion, cell death resistance, replicative immortality, angiogenesis, invasion/metastasis, metabolic deregulation, immune evasion, phenotypic plasticity, senescent cells, polymorphic microbiomes) and two enabling characteristics (genomic instability, tumor-promoting inflammation); detailed oncogene biology (RAS family including KRAS G12C inhibitors, MYC amplification/translocation, HER2/ERBB2 targeted therapy, BCR-ABL and the TKI revolution, ALK/ROS1/RET/NTRK/MET kinase fusions with tissue-agnostic approvals, PIK3CA/PI3K pathway, and a comprehensive oncogene reference table); tumor suppressors (TP53 as guardian of the genome with mutant-p53 targeting frontier, RB1 and CDK4/6i dependency, APC/Wnt in colorectal and FAP, PTEN/PI3K in Cowden syndrome, BRCA1/2 homologous recombination and PARP inhibitor synthetic lethality including OlympiA/SOLO-1/PROfound, MMR/MSI and Lynch syndrome with tissue-agnostic pembrolizumab approval, POLE/POLD1 ultramutation, and an extended suppressor reference table); cancer metabolism (Warburg aerobic glycolysis, glutamine addiction, lipid rewiring, nucleotide/amino acid/one-carbon/redox metabolism, NRF2-KEAP1, therapeutic targeting status); tumor microenvironment cellular constituents (CAFs subtypes, TAM polarization and CSF-1R, Tregs, MDSCs, endothelium/lymphatics, adipocytes, neurons/perineural invasion, ECM mechanics, exosomes, hypoxia/HIF-1α); and the metastatic cascade in detail (invasion-metastasis cascade steps, metastatic inefficiency and dormancy, pre-metastatic niche, seed-and-soil organotropism, common metastatic patterns table, bone/liver/brain/peritoneal/adrenal metastasis biology, oligometastatic paradigm).

---

## NEXT INSTALLMENT NOTE

**Part 004** will cover clinical oncology deep-dive: cancer screening (USPSTF recommendations — mammography, colonoscopy/CRC, Pap/HPV cervical, LDCT lung with NLST data, PSA prostate debate, skin cancer screening); cancer diagnosis in detail (tissue acquisition methods, frozen section, IHC markers by tumor type, molecular testing workflow, liquid biopsy — ctDNA/CTCs/MCED); staging detail (TNM principles, FIGO for gynecologic, Ann Arbor for lymphoma, Gleason/ISUP prostate, Nottingham breast); treatment principles (multidisciplinary tumor board, neoadjuvant/adjuvant rationale, treatment sequencing, response assessment — RECIST 1.1, iRECIST for immunotherapy); clinical trial design (phases, endpoints OS/PFS/ORR, randomization, blinding, intention-to-treat, subgroup analysis pitfalls); supportive care (antiemetic protocols, growth factors, transfusions, nutrition, psychosocial support); survivorship (late effects, surveillance, cancer-related PTSD, financial toxicity); and palliative oncology.
