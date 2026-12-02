---
title: "DOMAIN 23 — HEMATOPATHOLOGY AND BLOOD DISORDERS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_023/treatise_part006.md
document_type: treatise
last_reviewed: 2026-11-30
department: "V — Pathology and Disease Mechanisms"
domain: 23 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 006 (deepening pass)"
blueprint_reference: "`blueprint/department_05_pathology.md` (Ch 20: advanced and emerging research)"
---
# DOMAIN 23 — HEMATOPATHOLOGY AND BLOOD DISORDERS

## Treatise on the Biology, Pathology and Clinical Medicine of Blood

**Department:** V — Pathology and Disease Mechanisms
**Domain:** 23 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 006 (deepening pass)
**Blueprint reference:** `blueprint/department_05_pathology.md` (Ch 20: advanced and emerging research)

---

## TREATISE — PART 006: CURATIVE AND EMERGING THERAPIES IN HEMATOLOGY

Parts 001–005 established the biology, diagnostics, and conventional management of blood disorders. This installment addresses the frontier: the therapies that have moved hematology from a discipline of chronic management to one of cure and precision intervention. Gene therapy has produced the first approved curative treatments for sickle cell disease and transfusion-dependent β-thalassemia; CAR-T cell therapy has cured patients with refractory B-cell malignancies who had exhausted every conventional option; bispecific antibodies and antibody-drug conjugates have created a new therapeutic class between chemotherapy and cell therapy; targeted kinase inhibitors have converted several once-fatal leukemias into chronic diseases; and measurable residual disease monitoring has made treatment response quantifiable to a level that guides every subsequent decision. The structure follows the same discipline as earlier installments: the molecular mechanism first, then the clinical application, then the limitations and the evidence — because in emerging therapy the mechanism and the evidence are inseparable, and the distance between a promising mechanism and an approved therapy is measured in years and failed trials.

---

## 55. GENE THERAPY FOR HEMOGLOBINOPATHIES: FROM BENCH TO BEDSIDE

### 55.1 The therapeutic problem and the gene therapy solution

Sickle cell disease and transfusion-dependent β-thalassemia are caused by mutations in the HBB gene on chromosome 11 that reduce or abolish production of adult β-globin. The therapeutic goal of gene therapy is to restore functional hemoglobin production — either by correcting the mutated gene, adding a functional copy, or reactivating the fetal γ-globin genes that are silenced after birth. The last approach has proven most tractable because it exploits a developmental biology insight: the γ-globin genes are intact in every patient; they are simply switched off, and the switch is controlled by a small number of regulatory elements.

### 55.2 The BCL11A strategy: releasing the fetal hemoglobin switch

The master regulator of the fetal-to-adult hemoglobin switch is **BCL11A**, a zinc-finger transcription factor that represses γ-globin expression in adult erythroid cells. BCL11A binds directly to the γ-globin promoters and to distal regulatory elements, recruiting chromatin-modifying complexes that silence the γ genes. In individuals with hereditary persistence of fetal hemoglobin (HPFH), mutations in BCL11A binding sites or in BCL11A itself leave γ-globin partially active into adulthood — a benign condition that demonstrates the therapeutic principle: if γ-globin can be reactivated, the patient produces HbF (α2γ2), which does not sickle and compensates for absent or defective β-globin.

Gene therapy exploits this by **disrupting BCL11A function in the patient's own hematopoietic stem cells**. The strategy: harvest CD34+ hematopoietic stem cells from the patient's bone marrow or peripheral blood (mobilized with G-CSF and plerixafor), transduce them ex vivo with a lentiviral vector carrying either (a) a short hairpin RNA (shRNA) that knocks down BCL11A expression, or (b) CRISPR-Cas9 machinery that introduces targeted double-strand breaks in the BCL11A erythroid enhancer region, or (c) an antisense oligonucleotide approach. The edited cells are infused back after myeloablative conditioning (busulfan or melphalan) destroys the native marrow. The edited stem cells engraft and produce erythroid progeny with reduced BCL11A → reactivated γ-globin → HbF production → clinical benefit.

### 55.3 The approved products

**Casgevy (exagamglogene autotemcel, exa-cel):** the first CRISPR-based therapy approved by the FDA (December 2023 for sickle cell disease; January 2024 for transfusion-dependent β-thalassemia). It uses CRISPR-Cas9 to introduce targeted double-strand breaks in the BCL11A erythroid enhancer, disrupting BCL11A expression and reactivating γ-globin. Clinical trials showed transfusion independence in ~90% of β-thalassemia patients and elimination of vaso-occlusive crises in ~90% of sickle cell patients at 12+ months follow-up.

**Lyfgenia (lovotibeglogene autotemcel, lovo-cel):** a lentiviral vector carrying a functional β-globin gene (with modified regulatory elements that favor expression in erythroid cells) plus an shRNA that knocks down endogenous BCL11A — a dual approach that both adds functional β-globin and reactivates γ-globin. Approved by FDA in December 2023 for sickle cell disease.

**Zynteglo (betibeglogene autotemcel, beti-cel):** a lentiviral vector carrying a functional β-globin gene, approved by the EMA (2020) for transfusion-dependent β-thalassemia. Adds functional β-globin without the BCL11A knockdown.

### 55.4 The clinical reality: cure with a price

Gene therapy is not a simple infusion — it is a months-long process: stem cell mobilization and collection (multiple apheresis sessions), ex vivo genetic modification (4–8 weeks in a specialized laboratory), myeloablative conditioning (busulfan or melphalan — which itself causes infertility, mucositis, and a period of aplasia), infusion of the edited cells, and engraftment (2–6 weeks of pancytopenia before the edited marrow repopulates). The conditioning is the most toxic component — it is essentially a bone marrow transplant without a donor. The procedure requires specialized centers with gene therapy infrastructure, and the cost (currently $2–3 million per patient) limits access to a fraction of eligible patients.

The durability is still being established — the longest follow-up is ~3–5 years, and the question of whether the edited stem cells maintain their function over decades is unanswered. Insertional mutagenesis — the risk that the integrating lentiviral vector activates a proto-oncogene — is a theoretical concern that has not yet materialized in clinical trials but remains under surveillance. The myeloablative conditioning carries its own long-term risks (secondary malignancy, infertility, pulmonary complications). Gene therapy is thus a cure with a finite but real cost — and the cost-benefit calculation is different for each patient.

### 55.5 Gene therapy beyond hemoglobinopathies

The same ex vivo HSC gene therapy platform is being applied to: **severe combined immunodeficiency (SCID-X1, ADA-SCID)** — the first successful gene therapy (early 2000s, with subsequent leukemia cases from insertional mutagenesis leading to improved vector design); **Wiskott-Aldrich syndrome**; **Chronic granulomatous disease**; **Leukocyte adhesion deficiency**; and **Fanconi anemia** (correcting the FANC gene). The platform — harvest HSCs, correct the mutation ex vivo, myeloablate, reinfuse — is disease-agnostic; only the gene being corrected changes.

---

## 56. GENE THERAPY FOR COAGULATION DISORDERS AND MULTIPLE MYELOMA

### 56.1 Hemophilia: the coagulation factor gene therapies

Hemophilia A (factor VIII deficiency) and hemophilia B (factor IX deficiency) are X-linked recessive bleeding disorders treated for decades with prophylactic factor replacement — intravenous infusions of recombinant or plasma-derived factor concentrate, typically 2–3 times weekly for severe disease, for the patient's entire life. The burden is enormous: a child with severe hemophilia may receive thousands of infusions by age 20, with the risk of inhibitor development (antibodies against the infused factor), joint damage from breakthrough bleeds, and the psychological burden of chronic treatment.

Gene therapy offers a one-time alternative: deliver a functional copy of the factor gene to the patient's own hepatocytes (the liver produces factor VIII and IX naturally) using an adeno-associated virus (AAV) vector. The liver is the target because it is easily transduced by AAV and produces the coagulation factors in quantities sufficient for hemostasis.

**Hemophilia B:** **etranacogene dezaparvovec (Hemgenix, AMT-061)** — AAV5 vector carrying a codon-optimized FIX gene — was approved by the FDA in November 2022. A single infusion produces FIX levels of ~20–50% of normal (enough to convert severe hemophilia to mild), eliminating the need for prophylactic infusions in most patients. The durability is being established — current follow-up shows stable expression at 3–5 years.

**Hemophilia A:** **valoctocogene roxaparvovec (Roctavian, BMN 270)** — AAV5 vector carrying a B-domain-deleted FVIII gene — was approved by the FDA in June 2023. Produces FVIII levels of ~10–40% of normal, sufficient to reduce bleeding. The FVIII expression declines over time (FVIII is a larger, more complex protein than FIX and is produced at lower levels), so durability is less certain than for hemophilia B.

**FLT190 (Sanofi)** for hemophilia A and **fidanacogene elaparvovec (SPK-9001, Spark)** for hemophilia B are in clinical trials with different AAV serotypes and promoter designs aiming for higher and more durable expression.

### 56.2 Multiple myeloma: BCMA-targeted CAR-T

Multiple myeloma is a plasma cell malignancy that was uniformly fatal before the introduction of proteasome inhibitors (bortezomib), immunomodulatory drugs (lenalidomide, pomalidomide), anti-CD38 antibodies (daratumumab), and autologous stem cell transplant. Despite these advances, relapsed/refractory myeloma remains incurable for most patients. CAR-T cell therapy targeting BCMA (B-cell maturation antigen — uniformly expressed on myeloma cells) has produced deep and durable remissions in patients who have exhausted all other options.

**Idecabtagene vicleucel (Abecma)** — anti-BCMA CAR-T — was approved by the FDA in March 2021 for relapsed/refractory myeloma after ≥4 prior lines of therapy. **Ciltacabtagene autoleucel (Carvykti)** — a second-generation anti-BCMA CAR-T with a tandem VHH binder — was approved in February 2022. Both produce overall response rates of ~80–90% and complete response rates of ~30–60% in heavily pretreated patients, with median progression-free survival of ~20–30 months — unprecedented in this population.

The mechanism is the same as for B-cell malignancy CAR-T (Chapter 57): harvest patient T cells, transduce with a CAR construct targeting BCMA, expand ex vivo, and reinfuse after lymphodepleting chemotherapy. The unique feature of myeloma CAR-T is the target — BCMA is expressed on normal plasma cells (causing hypogammaglobulinemia as an on-target off-tumor effect) but not on other tissues, making it a relatively clean target.

---

## 57. CAR-T CELL THERAPY IN HEMATOLOGIC MALIGNANCIES

### 57.1 The principle: engineering the immune system to cure cancer

Chimeric antigen receptor T-cell (CAR-T) therapy is the most dramatic advance in hematology of the past decade — the first therapy to produce durable remissions in patients with chemotherapy-refractory B-cell malignancies. The principle: a patient's own T cells are removed, engineered ex vivo to express a synthetic receptor (the CAR) that recognizes a specific antigen on cancer cells, expanded to billions of cells, and reinfused. The CAR-T cells then circulate, recognize the antigen, and kill the cancer cells — and because they are living cells, they persist and provide ongoing surveillance, producing durable remissions that chemotherapy cannot achieve.

### 57.2 The CAR construct

A CAR is a synthetic receptor with three domains: (1) an **extracellular antigen-binding domain** — typically a single-chain variable fragment (scFv) derived from a monoclonal antibody, which determines the antigen specificity; (2) a **transmembrane domain** that anchors the CAR in the T-cell membrane; and (3) an **intracellular signaling domain** — typically CD3ζ (which triggers T-cell activation) plus one or more costimulatory domains (CD28 or 4-1BB, which determine the T-cell's persistence and function).

The CAR generations have evolved: first-generation CARs (CD3ζ only) had limited persistence; second-generation CARs (CD3ζ + CD28 or 4-1BB) are the current standard; third-generation CARs add additional costimulatory domains; fourth-generation "armored" CARs secrete cytokines or express additional receptors. The costimulatory domain choice matters: CD28-containing CARs expand rapidly but persist less; 4-1BB-containing CARs expand more slowly but persist longer — a trade-off that affects both efficacy and toxicity.

### 57.3 Approved CAR-T products

**CD19-targeted CAR-T** (for B-cell malignancies):
- **Tisagenlecleucel (Kymriah)** — first approved CAR-T (2017) for pediatric ALL and adult DLBCL; 4-1BB costimulatory domain.
- **Axicabtagene ciloleucel (Yescarta)** — for DLBCL and other large B-cell lymphomas; CD28 costimulatory domain; faster expansion, shorter persistence.
- **Lisocabtagene maraleucel (Breyanzi)** — for DLBCL and CLL; 4-1BB; a defined 1:1 CD4:CD8 ratio for more consistent product.

**BCMA-targeted CAR-T** (for multiple myeloma):
- **Idecabtagene vicleucel (Abecma)** and **ciltacabtagene autoleucel (Carvykti)** — as described in Chapter 56.

**CD19 CAR-T** is also being studied for other B-cell malignancies (follicular lymphoma, mantle cell lymphoma, CLL) and for autoimmune diseases (lupus — early trials show CAR-T can produce drug-free remissions in refractory lupus, targeting autoreactive B cells).

### 57.4 The manufacturing process and the logistics

CAR-T manufacturing is a complex, patient-specific process: (1) leukapheresis — collect patient T cells (a 3–4 hour procedure); (2) transport to a centralized manufacturing facility (cryopreserved); (3) activation and transduction with the CAR vector (lentiviral or retroviral); (4) expansion over 7–14 days to billions of cells; (5) quality control testing; (6) cryopreservation and transport back; (7) lymphodepleting chemotherapy (fludarabine + cyclophosphamide) to create space and reduce regulatory T cells; (8) CAR-T infusion; (9) monitoring for cytokine release syndrome and neurotoxicity.

The entire process takes 3–6 weeks from leukapheresis to infusion, during which the patient's disease may progress — bridging therapy (chemotherapy, radiation, or other agents) is often needed. The cost is $350,000–$475,000 per treatment, and the specialized infrastructure required (apheresis centers, manufacturing facilities, ICU capability for toxicity management) limits availability to major academic centers.

### 57.5 Toxicity: cytokine release syndrome and neurotoxicity

CAR-T therapy produces two characteristic toxicities that define its risk profile:

**Cytokine release syndrome (CRS):** the CAR-T cells recognize antigen and activate, releasing pro-inflammatory cytokines (IL-6, IFN-γ, TNF-α) that cause fever, hypotension, hypoxia, and in severe cases, multi-organ failure. CRS typically occurs 1–14 days after infusion and correlates with tumor burden (more cancer cells = more antigen = more activation). Management: supportive care (fluids, vasopressors), tocilizumab (IL-6 receptor antagonist — the standard first-line), and corticosteroids for severe cases. Most CRS is grade 1–2 and self-limited.

**Immune effector cell-associated neurotoxicity syndrome (ICANS):** a distinct toxicity characterized by encephalopathy, tremor, aphasia, seizures, and in severe cases, cerebral edema. The mechanism is not fully understood — it may involve CAR-T cell infiltration of the CNS, endothelial activation, or cytokine-mediated blood-brain barrier disruption. ICANS typically occurs 3–10 days after infusion and can occur with or without concurrent CRS. Management: supportive care, corticosteroids (which do not appear to impair CAR-T efficacy), and in severe cases, anakinra (IL-1 antagonist) or siltuximab.

**Prolonged cytopenias** (low blood counts lasting months) are a recognized late toxicity, and **hypogammaglobulemia** (from B-cell depletion — CD19 is on normal B cells too) requires immunoglobulin replacement. The risk of secondary malignancy from the integrating lentiviral vector is a theoretical concern under surveillance.

### 57.6 Efficacy: the cure that wasn't supposed to work

In pediatric ALL, tisagenlecleucel produces complete remission in ~80% of patients with relapsed/refractory disease — patients who had failed multiple chemotherapy regimens and were considered incurable. In DLBCL, axi-cel produces complete response in ~40–50% of patients with refractory disease, with a subset achieving durable remissions beyond 5 years. In myeloma, BCMA CAR-T produces response rates of ~80–90% with deep remissions. The durability varies: some patients remain in remission for years (suggesting cure), while others relapse — often with antigen-loss variants (CD19-negative or BCMA-negative clones) that escape CAR-T recognition. The mechanism of relapse is instructive: the cancer cells that survive are those that downregulate or lose the target antigen, which is why combination approaches (CAR-T + bispecific antibodies, dual-target CARs) are being developed.

---

## 58. BISPECIFIC ANTIBODIES AND ANTIBODY-DRUG CONJUGATES

### 58.1 Bispecific T-cell engagers (BiTEs)

Bispecific antibodies are engineered proteins with two antigen-binding arms: one binds a T-cell marker (CD3) and the other binds a tumor antigen (CD19, CD20, BCMA, etc.). By physically linking a T cell to a cancer cell, the bispecific antibody forces an immune synapse — the T cell's cytotoxic machinery is activated against the cancer cell without requiring MHC presentation or T-cell receptor specificity. This is "off-the-shelf" CAR-T therapy: the antibody is manufactured in bulk, not patient-specific, and can be given repeatedly.

**Blinatumomab** (Blincyto) — the first approved BiTE (2014) — targets CD19 on B cells and is used for relapsed/refractory B-ALL. It is administered as a continuous intravenous infusion over 4-week cycles because of its short half-life. Response rates in relapsed/refractory ALL are ~40–50%, with some patients achieving MRD-negative remission.

**Glofitamab** (CD20×CD3) and **epcoritamab** (CD20×CD3) are approved for relapsed/refractory DLBCL and follicular lymphoma — off-the-shelf alternatives to CAR-T for patients who are not candidates for cell therapy. **Teclistamab** (BCMA×CD3) is approved for relapsed/refractory myeloma — an off-the-shelf alternative to BCMA CAR-T.

The advantage over CAR-T: no manufacturing wait, no lymphodepleting chemotherapy, outpatient administration possible, and the ability to retreat. The disadvantage: shorter duration of action (requires repeated dosing), lower response rates in some settings, and the same CRS/neurotoxicity risks (though generally milder because the antibody is cleared between doses).

### 58.2 Antibody-drug conjugates (ADCs)

ADCs are monoclonal antibodies linked to a cytotoxic payload (a chemotherapy agent, a topoisomerase inhibitor, or a microtubule inhibitor) via a chemical linker. The antibody targets a tumor antigen; upon binding and internalization, the payload is released inside the cancer cell, killing it. The ADC delivers chemotherapy specifically to antigen-expressing cells, sparing normal tissue — a "smart bomb" approach.

**Brentuximab vedotin** (Adcetris) — anti-CD30 antibody linked to MMAE (a microtubule inhibitor) — is used for Hodgkin lymphoma and anaplastic large cell lymphoma. CD30 is expressed on Reed-Sternberg cells in HL and on ALCL cells. The ADC produces response rates of ~70–90% in relapsed/refractory HL with less toxicity than conventional chemotherapy.

**Polatuzumab vedotin** (Polivy) — anti-CD79b antibody linked to MMAE — targets B-cell lymphomas (DLBCL, follicular lymphoma) and is combined with bendamustine and rituximab for relapsed/refractory disease.

**Loncastuximab tesirine** (Zynlonta) — anti-CD19 antibody linked to a PBD dimer (a DNA cross-linking agent) — targets B-cell lymphomas and is used after CAR-T failure.

**Belantamab mafodotin** (Blenrep) — anti-BCMA antibody linked to MMAF — targets multiple myeloma and is used for relapsed/refractory disease, particularly in patients who have exhausted other options.

**Gemtuzumab ozogamicin** (Mylotarg) — anti-CD33 antibody linked to calicheamicin — targets AML (CD33 is expressed on myeloid blasts) and is used for CD33-positive AML, particularly in older patients who cannot tolerate intensive chemotherapy.

### 58.3 Other emerging antibody-based therapies

**CD47-SIRPα axis:** CD47 is a "don't eat me" signal that tumors express to evade macrophage phagocytosis; SIRPα is the macrophage receptor. Blocking this axis (magrolimab, evorpacept) enhances macrophage-mediated killing of cancer cells and is in clinical trials for AML, MDS, and lymphoma — a fundamentally different mechanism that recruits the innate immune system rather than T cells.

**Natural killer (NK) cell therapy:** NK cells kill without prior sensitization and without the HLA restriction of T cells; they are being engineered with CARs (CAR-NK) to target hematologic malignancies — a potential "off-the-shelf" cell therapy that avoids the manufacturing complexity and GVHD risk of CAR-T.

---

## 59. TARGETED KINASE INHIBITORS AND PRECISION THERAPY IN HEMATOLOGY

### 59.1 The paradigm: from cytotoxic chemotherapy to targeted therapy

The transformation of hematology over the past 20 years is the story of targeted therapy — drugs designed to inhibit specific molecular drivers of cancer rather than indiscriminately killing dividing cells. The proof of concept was imatinib (Gleevec), approved in 2001 for CML: a small molecule that inhibits the BCR::ABL1 tyrosine kinase, converting a uniformly fatal leukemia into a chronic disease with near-normal life expectancy. Every subsequent targeted therapy follows the same logic: identify the driver mutation, design a drug that inhibits it, and combine with other agents to prevent resistance.

### 59.2 BCR::ABL1 tyrosine kinase inhibitors (TKIs) in CML and Ph+ ALL

**Imatinib** (first-generation TKI) was the proof of concept; subsequent generations — **dasatinib**, **nilotinib**, **bosutinib**, **ponatinib** — are more potent and overcome most resistance mutations, at the cost of different toxicity profiles. Ponatinib is the only TKI that inhibits the T315I gatekeeper mutation (the most resistant mutation). The choice of TKI depends on the patient's risk score (ELTS), comorbidities (ponatinib causes vascular events; nilotinib causes metabolic syndrome; dasatinib causes pleural effusions), and response milestones. TKIs are taken orally daily for life; treatment-free remission is possible for a subset of patients who achieve deep molecular response (MR4.5 — BCR::ABL1 ≤0.0032% IS) and remain in remission after TKI discontinuation.

### 59.3 FLT3 inhibitors in AML

**FLT3** is mutated in ~30% of AML (internal tandem duplication, FLT3-ITD, confers poor prognosis; tyrosine kinase domain mutations less common). **Midostaurin** (first-generation FLT3 inhibitor) is added to standard induction chemotherapy for FLT3-mutated AML; **gilteritinib** (second-generation, more potent, longer half-life) is approved for relapsed/refractory FLT3-mutated AML. **Quizartinib** and **gilteritinib** are being studied in combination with other agents and in the front-line setting. The FLT3 inhibitors target the constitutively active kinase that drives leukemic proliferation.

### 59.4 IDH inhibitors in AML and MDS

**IDH1** and **IDH2** mutations occur in ~15–20% of AML and ~5–10% of MDS. Mutant IDH produces 2-hydroxyglutarate (2-HG), an oncometabolite that inhibits α-ketoglutarate-dependent dioxygenases (TET2, histone demethylases), causing epigenetic dysregulation and blocked differentiation. **Ivosidenib** (IDH1 inhibitor) and **enasidenib** (IDH2 inhibitor) block 2-HG production, inducing differentiation of leukemic blasts — a "differentiation therapy" rather than cytotoxic therapy. Response rates in relapsed/refractory AML are ~40%, with some patients achieving durable remissions. Combination with hypomethylating agents (azacitidine) improves outcomes.

### 59.5 Other targeted agents

- **JAK inhibitors** — **ruxolitinib** (JAK1/JAK2) for myelofibrosis and polycythemia vera; **fedratinib** (JAK2) for myelofibrosis; **pacritinib** (JAK2/FLT3) for myelofibrosis with thrombocytopenia. These target the constitutively active JAK-STAT pathway driven by JAK2V617F, CALR, or MPL mutations.
- **BTK inhibitors** — **ibrutinib**, **acalabrutinib**, **zanubrutinib** for CLL, mantle cell lymphoma, and Waldenström macroglobulinemia; **pirtobrutinib** (non-covalent BTK inhibitor) for CLL after covalent BTK inhibitor failure.
- **BCL2 inhibitors** — **venetoclax** for CLL, AML, and MDS; targets the anti-apoptotic BCL2 protein that malignant cells depend on for survival; combined with hypomethylating agents for AML in elderly/unfit patients.
- **Proteasome inhibitors** — **bortezomib**, **carfilzomib**, **ixazomib** for multiple myeloma and some lymphomas; block the proteasome, causing accumulation of misfolded proteins and apoptosis in plasma cells (which produce large amounts of immunoglobulin).
- **Immunomodulatory drugs (IMiDs)** — **lenalidomide**, **pomalidomide** for myeloma, MDS, and mantle cell lymphoma; enhance NK-cell and T-cell activity and degrade IKZF1/3 transcription factors.
- **HDAC inhibitors** — **vorinostat**, **romidepsin** for T-cell lymphomas and cutaneous T-cell lymphoma.
- **MEK inhibitors** — **trametinib** for hairy cell leukemia variant (BRAF V600E) and LCH.
- **PI3K inhibitors** — **idelalisib**, **duvelisib**, **copanlisib** for CLL and follicular lymphoma.
- **BCR::ABL1 and other fusion inhibitors** — **asciminib** (STAMP inhibitor — a first-in-class allosteric inhibitor of BCR::ABL1 that binds a different site than ATP-competitive TKIs) for CML after TKI failure.
- **Menin inhibitors** — **revumenib** for KMT2A-rearranged leukemia (targets the menin-KMT2A interaction that drives the leukemic transcriptional program) — first approved targeted therapy for a fusion-driven leukemia.
- **DOT1L inhibitors** — **pinometostat** for KMT2A-rearranged leukemia (inhibits the DOT1L methyltransferase that KMT2A recruits).

### 59.6 Hypomethylating agents

**Azacitidine** and **decitabine** are cytidine analogues that incorporate into DNA and inhibit DNA methyltransferases, causing DNA hypomethylation and reactivation of silenced tumor suppressor genes. They are the standard therapy for higher-risk MDS and for AML in elderly/unfit patients — producing response rates of ~40–50% with a median survival of ~12–18 months. Their mechanism is epigenetic rather than cytotoxic, which is why they are better tolerated than intensive chemotherapy and why they are combined with targeted agents (venetoclax + azacitidine for AML) for synergistic effect.

### 59.7 The resistance problem

Every targeted therapy eventually faces resistance — the cancer cell acquires a secondary mutation in the target (e.g., BCR::ABL1 T315I for imatinib resistance, FLT3 D835 for gilteritinib resistance), activates an alternative pathway (e.g., bypass signaling through other kinases), or transforms to a different lineage (myeloid blast crisis). The management is sequential or combination therapy: switch to a more potent TKI, combine targeted agents with chemotherapy or immunotherapy, or proceed to allogeneic stem cell transplant for cure. The resistance mechanism is itself diagnostic — molecular monitoring (see Chapter 60) detects resistance mutations months before clinical relapse, allowing preemptive therapy change.

---

## 60. MEASURABLE RESIDUAL DISEASE AND MOLECULAR MONITORING

### 60.1 The concept: treating to a molecular endpoint

Measurable residual disease (MRD) is the presence of cancer cells below the detection limit of conventional morphology — detected by flow cytometry, PCR, or next-generation sequencing. The concept transforms cancer treatment from a morphologic endpoint (complete remission = no blasts on marrow) to a molecular endpoint (MRD-negative = no detectable cancer by the most sensitive method). The sensitivity matters: conventional morphology detects ~1 cancer cell in 100 (1%); flow cytometry detects ~1 in 10,000 (0.01%); PCR detects ~1 in 100,000–1 million (0.001–0.0001%); NGS can detect even lower levels.

MRD is not just a prognostic marker — it is a **treatment decision tool**. In pediatric ALL, MRD at end of induction is the single strongest predictor of relapse: patients who achieve MRD-negative status have ~95% cure rate; those who remain MRD-positive have ~50% relapse rate and require intensified therapy. In CML, molecular response (BCR::ABL1 transcript levels by PCR) determines whether a patient can stop TKI therapy safely. In AML, MRD at end of induction predicts relapse and guides the decision for consolidation chemotherapy versus transplant. In myeloma, MRD negativity after therapy predicts prolonged remission.

### 60.2 MRD methods

**Multiparameter flow cytometry (MFC):** detects aberrant immunophenotypes — the leukemia/lymphoma cells express markers in combinations not seen on normal cells (e.g., CD34+CD38+CD19+ cells in ALL). Sensitivity ~0.01%. Advantages: rapid (hours), applicable to most leukemias/lymphomas, does not require patient-specific assay development. Limitations: requires expertise in gating strategy, and "different from normal" immunophenotypes can be difficult to distinguish from regenerating normal progenitors after chemotherapy.

**Allele-specific oligonucleotide PCR (ASO-PCR):** detects patient-specific fusion transcripts (BCR::ABL1, PML::RARA, RUNX1::RUNX1T1) or mutations (NPM1, FLT3-ITD). Sensitivity ~0.001–0.0001%. Advantages: extremely sensitive, quantitative, standardized for common fusions. Limitations: requires a known target (not applicable to all leukemias), and the assay must be developed for each patient or standardized for each fusion.

**Next-generation sequencing (NGS) MRD:** tracks mutations or immunoglobulin/T-cell receptor gene rearrangements (IG/TR) at high sensitivity. For ALL, IG/TR sequencing is the most sensitive method (~0.0001%). For myeloma, NGS tracks the clone-specific immunoglobulin rearrangement. Advantages: does not require a known fusion, can track multiple clones, and the IG/TR approach is applicable to nearly all B-cell and T-cell malignancies. Limitations: requires specialized bioinformatics, and the sensitivity depends on the number of cells analyzed.

**Digital PCR (dPCR):** an emerging method that provides absolute quantification without a standard curve — useful for monitoring specific mutations like NPM1 or JAK2V617F.

### 60.3 MRD-guided therapy: the new paradigm

The integration of MRD into treatment protocols has changed how hematologic malignancies are managed. In pediatric ALL, the treatment intensity is now stratified by MRD: standard-risk patients with MRD-negative end-of-induction get standard therapy; high-risk patients with MRD-positive get intensified therapy including blinatumomab, CAR-T, or transplant. In AML, MRD-positive patients after induction are candidates for allogeneic transplant even if they achieved morphologic remission — because MRD positivity predicts relapse that morphologic remission does not. In CML, the decision to attempt TKI discontinuation is based on sustained deep molecular response (MR4.5 or better for ≥2 years). In myeloma, MRD negativity is increasingly used as a surrogate endpoint in clinical trials because it predicts prolonged remission.

The principle is that MRD converts "remission" from a binary morphologic state into a quantitative molecular state — and the quantitative state is what predicts outcome. This is the deepest change in hematologic oncology since the introduction of chemotherapy: the treatment endpoint is no longer "no visible cancer" but "no detectable cancer by the most sensitive method available."

### 60.4 Clonal hematopoiesis and MRD interpretation

A critical caveat: not all detectable mutations represent residual cancer. **Clonal hematopoiesis of indeterminate potential (CHIP)** — age-related expansion of hematopoietic clones carrying mutations like DNMT3A, TET2, ASXL1, JAK2 — can produce positive MRD signals that do not represent residual leukemia. Distinguishing CHIP from MRD requires understanding the clinical context: a DNMT3A mutation in an elderly patient in remission from AML may be CHIP (benign) rather than residual disease; the same mutation in a young patient with persistent blasts is MRD. The variant allele frequency (VAF) helps — CHIP typically has low VAF (<10%), while MRD in a patient with morphologic remission may have higher VAF. The hematopathologist must integrate MRD results with morphology, immunophenotype, and clinical context — MRD is a powerful tool but not a standalone diagnostic.

---

## 61. ARTIFICIAL INTELLIGENCE, DIGITAL PATHOLOGY, AND THE FUTURE OF HEMATOPATHOLOGY

### 61.1 AI in morphology: the computer-assisted hematopathologist

The peripheral blood smear and bone marrow aspirate remain the foundation of hematologic diagnosis, but their interpretation is subjective and dependent on the pathologist's experience. Artificial intelligence is beginning to automate and standardize this interpretation. Deep learning systems trained on tens of thousands of annotated cell images can now classify RBC morphology (spherocytes, schistocytes, sickle cells, target cells), identify blasts and classify them by lineage, and flag abnormal cells for pathologist review. These systems do not replace the pathologist — they function as a second reader, reducing inter-observer variability and flagging cells that a tired pathologist might miss at 2 AM.

The most mature applications are in: (1) **digital morphology** — automated cell classification on digitized smears; (2) **bone marrow cellularity estimation** — AI analysis of trephine biopsy images to estimate blast percentage and cellularity more objectively than manual counting; (3) **flow cytometry analysis** — automated gating strategies that reduce the time and expertise required for immunophenotyping; and (4) **molecular diagnostics** — AI-assisted variant interpretation in NGS data, distinguishing pathogenic mutations from benign variants.

### 61.2 Liquid biopsy in hematology

Cell-free DNA (cfDNA) and circulating tumor DNA (ctDNA) are emerging as non-invasive tools for hematologic malignancy monitoring. In leukemia, cfDNA can detect residual disease without marrow aspiration — a blood draw instead of an invasive procedure. In lymphoma, ctDNA tracks the clone-specific immunoglobulin rearrangement or somatic mutations. The sensitivity is improving but not yet equivalent to marrow-based MRD — cfDNA is diluted by normal hematopoietic cell-free DNA, and the assay must distinguish tumor-derived from normal cfDNA. The technology is most mature in CML (BCR::ABL1 transcripts in peripheral blood — already standard) and is being developed for other leukemias and lymphomas. The potential is transformative: MRD monitoring without marrow biopsy, enabling more frequent monitoring and earlier detection of relapse.

### 61.3 The frontier: what is coming

The next decade of hematology will be defined by several converging technologies:

**In vivo CAR-T and allogeneic CAR-T:** current CAR-T requires ex vivo manufacturing (weeks, $400K, specialized infrastructure). In vivo CAR-T — administering the CAR construct directly, using lipid nanoparticles or viral vectors to transduce T cells in the patient's body — could eliminate manufacturing and reduce cost. Allogeneic CAR-T — using donor or "off-the-shelf" CAR-T cells from healthy donors — could provide immediate availability without the manufacturing wait. Both are in early clinical trials.

**CRISPR-edited allogeneic CAR-T:** combining gene editing with CAR-T — knocking out the endogenous TCR (to prevent GVHD) and adding the CAR — could produce universal donor CAR-T cells that are immediately available.

**Multi-target CARs and logic-gated CARs:** dual-target CARs (CD19+CD22, BCMA+GPRC5D) reduce antigen-loss relapse; logic-gated CARs that activate only in the tumor microenvironment could reduce on-target off-tumor toxicity.

**Cellular therapy beyond CAR-T:** tumor-infiltrating lymphocytes (TILs), NK cell therapies, gamma-delta T cells, and engineered macrophages are all in development for hematologic malignancies.

**Gene editing beyond gene therapy:** base editing and prime editing — more precise than CRISPR-Cas9 — are being developed for correcting point mutations (e.g., correcting the HBB sickle mutation directly rather than reactivating γ-globin). These are earlier-stage than the approved gene therapies but represent the next generation of precision.

**AI-driven drug discovery:** machine learning is being used to identify novel drug targets, predict drug response from genomic data, and design clinical trials — accelerating the drug development pipeline that has produced the targeted therapies of Chapter 59.

### 61.4 The enduring role of morphology and the pathologist

Despite the technological advances, the fundamental diagnostic tools remain the peripheral smear, the marrow aspirate, and the biopsy — because hematologic disease is fundamentally a disease of cells, and cells have morphology. AI enhances but does not replace morphological interpretation; molecular diagnostics refine but do not eliminate the need for morphologic correlation; targeted therapies are designed against molecular targets but the diagnosis still begins with a blood sample examined under a microscope. The hematopathologist's role is evolving from pattern-recognition to integration — integrating morphology, immunophenotype, cytogenetics, molecular genetics, and clinical context into a unified diagnostic and therapeutic interpretation. The technology changes the tools but not the fundamental task: understanding the disease at the level of the cell, the molecule, and the patient simultaneously.

---

## 62. SYNTHESIS TABLES AND CROSS-REFERENCES — CURATIVE AND EMERGING THERAPIES

### Table 62.1 — Gene therapy products in hematology

| Product | Indication | Mechanism | Vector | Status |
|---------|-----------|-----------|--------|--------|
| Casgevy (exa-cel) | SCD, TDT β-thalassemia | CRISPR disruption of BCL11A enhancer → γ-globin reactivation | CRISPR-Cas9 (ex vivo HSC) | FDA approved 2023 |
| Lyfgenia (lovo-cel) | SCD | Lentiviral β-globin + BCL11A shRNA | Lentiviral (ex vivo HSC) | FDA approved 2023 |
| Zynteglo (beti-cel) | TDT β-thalassemia | Lentiviral functional β-globin | Lentiviral (ex vivo HSC) | EMA approved 2020 |
| Hemgenix (etranacogene) | Hemophilia B | AAV5-FIX gene → hepatic FIX production | AAV5 (in vivo) | FDA approved 2022 |
| Roctavian (valoctocogene) | Hemophilia A | AAV5-FVIII gene → hepatic FVIII production | AAV5 (in vivo) | FDA approved 2023 |
| Abecma (ide-cel) | Relapsed/refractory myeloma | Anti-BCMA CAR-T | Lentiviral CAR (ex vivo T) | FDA approved 2021 |
| Carvykti (cilta-cel) | Relapsed/refractory myeloma | Anti-BCMA CAR-T (tandem VHH) | Lentiviral CAR (ex vivo T) | FDA approved 2022 |
| Kymriah (tisagenlecleucel) | Pediatric ALL, DLBCL | Anti-CD19 CAR-T | Lentiviral CAR (ex vivo T) | FDA approved 2017 |
| Yescarta (axi-cel) | DLBCL, large B-cell lymphoma | Anti-CD19 CAR-T | Retroviral CAR (ex vivo T) | FDA approved 2017 |
| Breyanzi (liso-cel) | DLBCL, CLL | Anti-CD19 CAR-T (1:1 CD4:CD8) | Lentiviral CAR (ex vivo T) | FDA approved 2021 |

### Table 62.2 — Bispecific antibodies and ADCs in hematology

| Agent | Target | Payload/Mechanism | Indication |
|-------|--------|-------------------|------------|
| Blinatumomab | CD19×CD3 | BiTE (T-cell engager) | Relapsed/refractory B-ALL |
| Glofitamab | CD20×CD3 | BiTE | Relapsed/refractory DLBCL, FL |
| Epcoritamab | CD20×CD3 | BiTE | Relapsed/refractory DLBCL, FL |
| Teclistamab | BCMA×CD3 | BiTE | Relapsed/refractory myeloma |
| Talquetamab | GPRC5D×CD3 | BiTE | Relapsed/refractory myeloma |
| Brentuximab vedotin | CD30 | MMAE ADC | Hodgkin lymphoma, ALCL |
| Polatuzumab vedotin | CD79b | MMAE ADC | Relapsed/refractory DLBCL, FL |
| Loncastuximab tesirine | CD19 | PBD ADC | Relapsed/refractory B-NHL |
| Belantamab mafodotin | BCMA | MMAF ADC | Relapsed/refractory myeloma |
| Gemtuzumab ozogamicin | CD33 | Calicheamicin ADC | CD33+ AML |

### Table 62.3 — Targeted kinase inhibitors in hematology

| Drug | Target | Indication | Key toxicity |
|------|--------|-----------|--------------|
| Imatinib | BCR::ABL1 | CML, Ph+ ALL | Edema, myelosuppression |
| Dasatinib | BCR::ABL1 (+SRC) | CML, Ph+ ALL | Pleural effusion |
| Nilotinib | BCR::ABL1 | CML | Metabolic syndrome, QT prolongation |
| Ponatinib | BCR::ABL1 (incl. T315I) | Resistant CML | Vascular events |
| Asciminib | BCR::ABL1 (STAMP) | TKI-resistant CML | Hypertension |
| Midostaurin | FLT3 | FLT3-mutated AML | Myelosuppression |
| Gilteritinib | FLT3 | Relapsed/refractory FLT3+ AML | QT prolongation |
| Ivosidenib | IDH1 | IDH1-mutated AML/MDS | Differentiation syndrome |
| Enasidenib | IDH2 | IDH2-mutated AML/MDS | Differentiation syndrome |
| Ruxolitinib | JAK1/JAK2 | Myelofibrosis, PV | Cytopenias, infections |
| Ibrutinib | BTK | CLL, MCL, WM | Atrial fibrillation, bleeding |
| Acalabrutinib | BTK | CLL, MCL | Headache, neutropenia |
| Venetoclax | BCL2 | CML/CLL/AML/MDS | Tumor lysis syndrome |
| Bortezomib | Proteasome | Myeloma, some lymphomas | Peripheral neuropathy |
| Revumenib | Menin | KMT2A-rearranged leukemia | Differentiation syndrome |

### Table 62.4 — MRD methods comparison

| Method | Sensitivity | Target | Turnaround | Limitation |
|--------|------------|--------|------------|------------|
| Morphology | ~1% | All | Hours | Insensitive |
| Multiparameter flow | ~0.01% | Most leukemias/lymphomas | Hours | Requires expertise; regenerating cells |
| ASO-PCR (fusion/mutation) | ~0.001–0.0001% | Known fusions/mutations | Days | Patient-specific assay |
| NGS (IG/TR) | ~0.0001% | B-cell/T-cell malignancies | Days–weeks | Bioinformatics complexity |
| Digital PCR | ~0.001% | Specific mutations | Days | Limited targets |
| cfDNA/liquid biopsy | ~0.01–0.1% | Various | Days | Diluted by normal cfDNA |

### Table 62.5 — Emerging therapy categories

| Category | Mechanism | Examples | Stage |
|----------|-----------|----------|-------|
| In vivo CAR-T | Direct CAR delivery to T cells | LNP-vector CAR-T | Early clinical |
| Allogeneic CAR-T | Donor-derived CAR-T | Universal donor CAR-T | Clinical trials |
| CRISPR-edited CAR-T | Gene-edited donor T cells | TCR-knockout CAR-T | Clinical trials |
| Multi-target CAR | Dual antigen targeting | CD19+CD22, BCMA+GPRC5D | Clinical trials |
| Logic-gated CAR | Tumor-microenvironment activation | SynNotch CAR | Preclinical |
| Base/prime editing | Precise point mutation correction | HBB correction | Preclinical |
| CAR-NK | NK cell CAR therapy | CD19 CAR-NK | Clinical trials |
| CD47-SIRPα blockade | Macrophage checkpoint | Magrolimab | Clinical trials |

### 62.6 Cross-references and continuity

**Part-by-part progression:**
- Part 001–002: classification, disease mechanisms, diagnostic overview
- Part 003: diagnostic methodology in depth (smear, marrow, flow, cytogenetics, molecular)
- Part 004: clinical management of common disorders (anemia, hemolysis, iron, B12/folate, transfusion, hemoglobinopathies, MPN)
- Part 005: special populations (pediatric, neonatal, pregnancy, elderly, immunocompromised, global health)
- Part 006 (this installment): curative and emerging therapies (gene therapy, CAR-T, bispecifics, ADCs, targeted inhibitors, MRD, AI)

**Cross-domain references:**
- Domain 21 (general pathology): gene therapy and cell therapy as extensions of transplantation principles
- Domain 25 (molecular pathology): CRISPR mechanism, AAV vector biology, NGS MRD methodology
- Domain 35 (precision oncology): targeted therapy principles shared across oncology
- Pharmacology directory: imatinib, dasatinib, nilotinib, ponatinib, midostaurin, gilteritinib, ivosidenib, enasidenib, ruxolitinib, ibrutinib, acalabrutinib, zanubrutinib, venetoclax, bortezomib, carfilzomib, lenalidomide, pomalidomide, azacitidine, decitabine, blinatumomab, teclistamab, talquetamab, brentuximab vedotin, polatuzumab vedotin, gemtuzumab ozogamicin
- Genetics archive: BCL11A, HBB, HBA1/2, BCR, ABL1, FLT3, IDH1, IDH2, JAK2, CALR, MPL, BTK, BCL2, BCMA (TNFRSF17), CD19, CD20, CD33, CD30, CD79b, KMT2A, NPM1, TP53, DNMT3A, TET2, ASXL1
- Clinical departments: oncology (leukemia/lymphoma/myeloma treatment), immunology (CAR-T mechanism, checkpoint biology), transfusion medicine (gene therapy manufacturing parallels apheresis), critical care (CRS/ICANS management)

**Remaining for domain completion:**
- Chapter 29 synthesis and reference apparatus — master glossary, cross-reference tables (DISEASE-, PATH-, TEST-, DRUG-, GENE- records), annotated bibliography, corpus gaps
- History of hematology (Malpighi, Leeuwenhoek, Virchow, Ehrlich, Farber, Elion/Hitchings, molecular classification era)
- Ethics chapter (transfusion consent, gene therapy consent, CAR-T consent, research ethics)
- Health systems chapter (blood banking, donor systems, transfusion safety regulation)
- Quality audit and bibliography verification

---
*End of Part 006. Domain 23 continues with synthesis and reference apparatus (Chapter 29).*
