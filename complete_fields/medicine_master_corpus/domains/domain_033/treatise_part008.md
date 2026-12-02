---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part008.md
document_type: treatise
last_reviewed: 2026-11-30
department: VII
domain: 33 of 100
status: "IN PROGRESS — Part 008"
continues: "`treatise_part005.md` (imaging physics and detector technology)"
purpose: "Expand biological dosimetry, acute radiation syndrome and management, hematopoietic support pharmacotherapy, CAR-T cellular therapy, and the precision-diagnostics/RWE ecosystem surrounding radiation-medicine practice."
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise — PART 008: DEEPENING PASS — RADIATION BIOLOGY, INJURY AND CELLULAR THERAPY

**Department:** VII
**Domain:** 33 of 100
**Status:** IN PROGRESS — Part 008
**Continues:** `treatise_part005.md` (imaging physics and detector technology)
**Purpose:** Expand biological dosimetry, acute radiation syndrome and management, hematopoietic support pharmacotherapy, CAR-T cellular therapy, and the precision-diagnostics/RWE ecosystem surrounding radiation-medicine practice.

---

## CHAPTER 48 — RADIATION BIOLOGY AND BIOLOGICAL DOSIMETRY

### 48.1 Why biological dosimetry exists

Physical dosimeters (Ch 45) measure what a badge or survey meter says the dose was; **biological dosimetry** measures what the body's cells say the dose was. When physical monitoring is absent or disputed — an unmonitored exposure, a dosimeter malfunction, a suspected accident, a covert or partial-body exposure — the only reliable dose estimate comes from radiation-induced changes in blood and tissue. The Radiation Emergency Assistance Center/Training Site (REAC/TS) network, the IAEA's emergency response framework, and national CBRN programs all rely on biological assays to triage and dose-assess potentially exposed populations.

### 48.2 Mechanisms of radiation injury at cellular level

Ionizing radiation damages cells by two routes:

- **Direct damage:** the photon or secondary electron breaks DNA strands directly.
- **Indirect damage (~60–70% of damage):** radiolysis of water produces hydroxyl radicals (·OH), hydrated electrons, and hydrogen peroxide, which attack DNA bases and the sugar-phosphate backbone.

The critical lesions are **double-strand breaks (DSBs)** — both strands severed within ~10 base pairs — because single-strand breaks are efficiently repaired and base damage is largely tolerated. Unrepaired or misrepaired DSBs produce chromosome aberrations (dicentrics, translocations), cell death (mitotic catastrophe, apoptosis), or oncogenic mutations. The **linear no-threshold (LNT) model** — used for radiation-protection purposes — assumes cancer risk rises linearly with dose even at low doses; the shape of the dose–response at low doses remains scientifically contested but is operationally settled for regulatory purposes.

### 48.3 Dicentric chromosome aberration analysis (DCA)

The **dicentric chromosome assay (DCA)** is the gold standard for acute whole-body photon/beta dosimetry in the ~0.1–5 Gy range. Irradiated lymphocytes undergo dicentric formation — two chromosome fragments fuse at their centromeres, producing an asymmetric chromosome with two centromeres — visible at metaphase after PHA stimulation and Giemsa staining. Scoring ~500–1,000 metaphases yields a dicentric frequency per cell; calibration curves (laboratory-specific, established with known-dose samples) convert frequency to absorbed dose. DCA provides retrospective dose assessment for weeks after exposure (lymphocyte lifespan), distinguishes partial-body exposure (dose gradients across the body), and is the primary assay for mass-casualty triage (e.g., Goiânia 1987, Chernobyl, Fukushima). Limitations: labor-intensive (2–3 days per sample), requires skilled scorers, saturation above ~5 Gy (too few metaphases), and insensitivity below ~0.1 Gy.

### 48.4 Micronucleus assay

The **micronucleus assay** detects chromosome fragments or whole chromosomes excluded from the daughter nucleus during cell division — visible as small additional nuclei in binucleated cells. Applied to lymphocytes (cytokinesis-block micronucleus, CBMN) or buccal epithelial cells, it offers a simpler, faster alternative to DCA with sensitivity ~0.2–0.5 Gy; it integrates dose over the cell-cycle time of the sampled tissue and is used for population screening (e.g., Chernobyl liquidators, uranium miners, radiation workers). It cannot distinguish acute from chronic exposure and has lower dose precision than DCA, but its accessibility makes it valuable for field and retrospective assessment.

### 48.5 Comet assay (single-cell gel electrophoresis)

The **comet assay** lyses individual cells in agarose, electrophoreses the DNA, and stains with fluorescent dyes; fragmented DNA migrates farther, producing a "comet" tail whose length and moment correlate with DNA damage. It detects single- and double-strand breaks at doses down to ~0.05–0.1 Gy, is fast (hours), and can be applied to any nucleated cell (lymphocytes, buccal cells, sperm). Its disadvantage: it measures primarily breakage (including repairable lesions) rather than stable aberrations, so it reflects recent damage rather than integrated dose — useful for assessing current exposure status, less useful for retrospective dose reconstruction.

### 48.6 Immunofluorescence foci assays

DNA damage-response proteins form nuclear foci at DSB sites within minutes of irradiation; counting foci per cell provides a rapid molecular dosimeter:

- **γ-H2AX foci:** phosphorylated histone H2AX (γ-H2AX) spreads around each DSB within ~3 minutes; each focus corresponds to ~one DSB (with some clustering ambiguity). γ-H2AX foci can be detected within minutes of exposure and persist ~24–48 hours before repair; it is the fastest and most sensitive radiation biomarker, used for real-time triage (e.g., after a radiological incident) and in radiotherapy research.
- **53BP1 foci:** 53BP1 accumulates at DSBs and is a marker of unrepaired or misrepaired breaks; colocalizes with γ-H2AX but persists longer, indicating damage that has escaped fast repair — a marker of potentially lethal damage.
- **RAD51 foci:** RAD51 is a recombinase involved in homologous recombination repair; RAD51 foci form at resected DSBs and indicate cells actively engaging HR repair — a functional marker of repair capacity and radiosensitivity.
- **ATR foci/CHK1 signaling:** ATR (ataxia-telangiectasia and Rad3-related) responds to single-stranded DNA and stalled replication forks; ATR-pathway activation indicates replication-stress responses to radiation and is relevant to fractionated radiotherapy and repair-deficiency syndromes.

These assays provide molecular resolution of damage and repair but are primarily research/clinical tools rather than routine field dosimeters; γ-H2AX is the most clinically validated for acute triage.

### 48.7 Radiation triage frameworks

After a mass-casualty radiological event, triage must rapidly categorize exposed individuals by dose without waiting for cytogenetic assays (which take days). The **SALT** (Sort, Assess, Lifesaving interventions, Treatment/Transport) triage system, developed by REAC/TS and adopted by CDC/ASPR, uses clinical signs — time to vomiting, lymphocyte depletion kinetics, skin findings — to estimate dose categories (0–1, 1–2, 2–4, 4–6, 6–8, >8 Gy) and direct resources. The **clinical decision-support algorithms** (e.g., the Biodosimetry Assessment Tool, modified Medical Management of Radiation Casualties algorithms) integrate prodromal symptoms, serial lymphocyte counts, and physical dosimetry to estimate dose within hours. The goal is not precision but actionable stratification: who needs cytokine therapy, who needs transplantation evaluation, who can be discharged.

### 48.8 Biodosimetry in clinical and forensic contexts

Beyond mass-casualty triage, biological dosimetry serves:

- **Occupational monitoring:** DCA and CBMN screen radiation workers for accidental overexposures; γ-H2AX and comet assays research individual radiosensitivity.
- **Forensic/verification:** cytogenetic analysis verifies claimed or suspected exposures (e.g., nuclear-weapon test participants, covert exposures, malpractice investigations).
- **Radiotherapy:** γ-H2AX and comet assays measure tumor and normal-tissue radiosensitivity, informing fractionation and combination therapy.
- **Space radiation:** astronaut biodosimetry is unsolved — physical dosimeters measure dose, but the mixed-field, high-LET environment of galactic cosmic rays requires biological assays (and remains a gap for long-duration missions).

### 48.9 Limitations and frontiers

Biodosimetry faces persistent challenges: inter-individual variability in radiosensitivity (10–20% of population shows extreme sensitivity — AT, NBS, FA patients), confounding by chemotherapy, smoking, age, and viral infection (lymphocyte counts vary widely), and the time-dependence of each assay. Machine-learning approaches combining multiple assays (DCA + γ-H2AX + gene-expression signatures) are being developed for faster, more accurate dose estimation. The dream of a "universal biodosimeter" — a single blood test returning dose within hours — remains aspirational but is closer than ever with transcriptomic signatures (e.g., radiation-response gene panels) entering validation.

---

## CHAPTER 49 — ACUTE RADIATION SYNDROME: PATHOPHYSIOLOGY AND CLINICAL COURSE

### 49.1 Definition and dose thresholds

**Acute radiation syndrome (ARS)** is the constellation of clinical signs and symptoms following whole-body or near-whole-body exposure to ionizing radiation at doses sufficient to cause widespread cell death — typically >1 Gy for the hematopoietic form, >10 Gy for gastrointestinal, >50 Gy for cardiovascular, >100 Gy for CNS. Partial-body exposures produce localized injury without the systemic syndrome. ARS is classified into four forms by the predominant organ system affected: **hematopoietic**, **gastrointestinal (GI)**, **cardiovascular (CV)**, and **central nervous system (CNS)** — though in practice these overlap, and the hematopoietic form is the only one with established effective treatment (supportive care, cytokines, transplantation).

### 49.2 Prodromal phase

The **prodromal (pre-manifest) syndrome** occurs within hours of exposure and predicts severity. Symptoms reflect dose:

- **Nausea/vomiting:** onset time correlates inversely with dose — vomiting within ~10 min suggests >6–8 Gy; within ~1 h, >2–4 Gy; within ~4 h, >1–2 Gy. The mechanism involves enterochromaffin cells and the chemoreceptor trigger zone.
- **Anorexia, fatigue, headache, fever, diarrhea:** early symptoms reflect hypothalamic-pituitary-adrenal and GI neuroendocrine activation.
- **Skin erythema:** early transient redness may precede the latent phase.
- **Lymphocyte count:** the rate of lymphocyte decline in the first 24–48 h is the single most reliable early indicator of dose — a drop to <1.0 × 10⁹/L within 24 h predicts >4 Gy; the **absolute lymphocyte count (ALC) trajectory** is a core triage tool.

The prodromal phase is short (minutes to hours) and is followed by a **latent (apparent recovery) phase** of variable duration — hours to weeks — during which the patient feels well while sublethal damage accumulates in stem-cell compartments. Latent phase duration is inversely related to dose: at 2 Gy it may be weeks; at 6 Gy it is days.

### 49.3 Manifest illness phase

The **manifest illness phase** reflects the failure of depleted stem-cell compartments:

- **Hematopoietic syndrome (1–10 Gy):** bone-marrow stem-cell depletion causes pancytopenia — neutropenia (infection risk peaks ~2–4 weeks post-exposure), thrombocytopenia (bleeding risk), anemia. Lymphopenia begins within hours (lymphocytes are among the most radiosensitive cells). Without treatment, death from sepsis or hemorrhage occurs ~30–60 days post-exposure. With aggressive supportive care and cytokine therapy, survival is possible up to ~6–8 Gy in healthy adults; >10 Gy is generally fatal without marrow transplantation.
- **GI syndrome (>10 Gy):** intestinal crypt stem-cell death causes mucosal breakdown, severe diarrhea, fluid loss, bacterial translocation, and sepsis; onset ~days after exposure; mortality approaches 100% without intensive support.
- **Cardiovascular syndrome (>50 Gy):** direct damage to myocardium, vasculature, and conducting system; hypotension, arrhythmias, pericarditis; onset within days; universally fatal.
- **CNS syndrome (>100 Gy):** direct neuronal damage, cerebral edema, seizures, coma; onset within hours; universally fatal.

### 49.4 Pathophysiological mechanisms

ARS reflects the radiosensitivity hierarchy of tissues: **hematopoietic stem cells** (HSCs) are exquisitely radiosensitive (D₀ ~1.0–1.5 Gy for marrow progenitors); **intestinal crypt stem cells** are similarly sensitive; **neurons and cardiac myocytes** are relatively radioresistant but their supporting vasculature and connective tissue fail at high doses, producing the delayed CV and CNS syndromes. The **bystander effect** — damage to unirradiated cells near irradiated cells via gap-junction signaling and soluble factors — amplifies tissue injury beyond the directly irradiated volume. The **hematopoietic syndrome** is the most survivable because marrow has regenerative capacity if enough stem cells survive; the GI syndrome is borderline because crypt stem cells can regenerate if the mucosal architecture is preserved; the CV and CNS syndromes are lethal because the damaged tissues lack regenerative capacity.

### 49.5 Clinical staging and grading

ARS is graded by severity: Grade 1 (mild, ~1–2 Gy) — transient lymphopenia, recovery without treatment; Grade 2 (~2–4 Gy) — moderate cytopenias, requires monitoring; Grade 3 (~4–6 Gy) — severe cytopenias, requires cytokine therapy; Grade 4 (>6 Gy) — life-threatening, requires maximal intervention including transplantation consideration. The **hematopoietic syndrome** is the primary determinant of survival; GI, CV, and CNS syndromes are largely unsurvivable above their thresholds.

### 49.6 Special considerations

- **Partial-body exposure:** localized radiation burns, marrow sparing, and potential for autologous marrow rescue from unirradiated sites; dose reconstruction is complex.
- **Combined injury:** trauma, burns, or infection superimposed on radiation exposure dramatically worsens prognosis; the REAC/TS protocols account for combined injury in triage.
- **Internal contamination:** inhaled or ingested radioactive material adds internal dose; decorporation agents (DTPA for actinides, Prussian blue for cesium, S-blocking agents for iodine) are time-critical.
- **Delayed effects:** even survivors of ARS face increased cancer risk (leukemia, solid tumors) and accelerated aging; long-term follow-up is mandatory.

---

## CHAPTER 50 — MANAGEMENT OF ACUTE RADIATION SYNDROME AND HEMATOPOIETIC SUPPORT

### 50.1 Principles of ARS management

ARS management is supportive and time-critical:

1. **Remove from exposure** and decontaminate (external and internal).
2. **Triage** by dose estimate (SALT algorithm, lymphocyte counts, clinical signs).
3. **Supportive care:** infection prophylaxis (antibiotics, antifungals), transfusion support (packed RBCs, platelets), fluid/electrolyte management, nutritional support, pain control, psychological support.
4. **Hematopoietic growth factors:** cytokines to stimulate residual marrow recovery.
5. **Transplantation:** allogeneic hematopoietic stem-cell transplantation for irreversible marrow failure (>6–8 Gy) — controversial because of graft-versus-host disease, infection risk, and the fact that radiation-damaged tissues may not tolerate conditioning regimens.
6. **Experimental therapies:** mesenchymal stem cells, gene therapy, and radioprotectors (amifostine) are investigational.

### 50.2 Hematopoietic growth factors: mechanism and agents

The hematopoietic cytokines act on specific lineage stages to accelerate recovery:

- **G-CSF (granulocyte colony-stimulating factor):** filgrastim (Neupogen) and pegfilgrastim (Neulasta, pegylated for longer half-life) stimulate neutrophil progenitors; sargramostim (GM-CSF, Leukine) stimulates granulocyte-macrophage progenitors more broadly. In ARS, G-CSF is given subcutaneously daily starting within hours of exposure; it reduces neutropenia duration and infection mortality. Timing is critical — earlier administration is more effective.
- **Erythropoietin (EPO):** epoetin alfa, darbepoetin alfa (longer half-life), and methoxy polyethylene glycol-epoetin beta (Mircera, ultra-long-acting) stimulate erythroid progenitors; used for anemia support but less critical than neutrophil recovery.
- **Thrombopoietin (TPO) mimetics:** romiplostim (Nplate, a TPO-receptor agonist peptide-Fc fusion) and eltrombopag (Promacta/Revolade, oral TPO receptor agonist) stimulate megakaryocyte proliferation; lusutrombopag and avatrombopag are newer oral agents. In ARS, TPO mimetics are investigational but promising for thrombocytopenia support.
- **IL-11:** oprelvekin (Neumega) is an IL-11 analog that stimulates megakaryocytes; less commonly used than TPO mimetics.

### 50.3 Immunomodulatory and marrow-protective agents

Several agents originally developed for hematologic malignancies (myelodysplastic syndromes, multiple myeloma) are being investigated for radiation-induced marrow injury:

- **Thalidomide, pomalidomide, lenalidomide:** immunomodulatory drugs (IMiDs) with anti-angiogenic, immunomodulatory, and direct marrow-stimulating properties; lenalidomide has shown marrow-protective effects in preclinical models.
- **Proteasome inhibitors:** bortezomib, carfilzomib, ixazomib — reduce inflammatory cytokine signaling and may protect marrow progenitors.
- **Monoclonal antibodies:** daratumumab (anti-CD38), isatuximab (anti-CD38), elotuzumab (anti-SLAMF7) — target plasma cells and immune cells; venetoclax (BCL-2 inhibitor) — induces apoptosis in sensitive cells; ibrutinib, zanubrutinib, acalabrutinib (BTK inhibitors) — immunomodulatory.
- **CAR-T therapies:** see Ch 51.

These agents are largely investigational for ARS but represent the expanding pharmacopeia of marrow-protective and immunomodulatory strategies.

### 50.4 Transplantation and its limits

Allogeneic hematopoietic stem-cell transplantation (allo-HSCT) can rescue patients with irreversible marrow failure, but in ARS it faces unique challenges: the pre-transplant conditioning must not further damage already-injured tissues; graft-versus-host disease risk is high in patients with damaged mucosal and immune barriers; and the radiation-damaged marrow microenvironment may not support engraftment. Current practice reserves allo-HSCT for the narrow window of ~4–8 Gy whole-body exposure in otherwise healthy patients with HLA-matched donors, and even then outcomes are uncertain. Autologous transplantation is not an option (the patient's own marrow is damaged). The **radiation-marrow transplant** concept — transplanting unirradiated marrow from a shielded site — is theoretically possible in partial-body exposure but rarely feasible.

### 50.5 Long-term management

ARS survivors require lifelong follow-up: annual CBC, monitoring for hypothyroidism (if neck irradiated), cataract screening (if ocular exposure), secondary malignancy surveillance (leukemia peaks ~5–7 years post-exposure; solid tumors ~10–30 years), and psychological support. The **late effects** of radiation are cumulative and dose-dependent; even survivors of moderate ARS face elevated cancer risk comparable to atomic-bomb survivors.

---

## CHAPTER 51 — CAR-T CELL THERAPY: BIOLOGY, MANUFACTURING AND CLINICAL APPLICATION

### 51.1 What CAR-T is

**Chimeric antigen receptor T-cell therapy (CAR-T)** is a form of adoptive cellular immunotherapy in which a patient's own T cells are genetically engineered to express a synthetic receptor that targets a specific antigen on cancer cells, expanded ex vivo, and reinfused. CAR-T has transformed the treatment of refractory B-cell malignancies — diffuse large B-cell lymphoma (DLBCL), mantle-cell lymphoma, follicular lymphoma, acute lymphoblastic leukemia (ALL), and multiple myeloma — and is expanding into solid tumors, autoimmune disease, and HIV.

### 51.2 CAR-T structure and mechanism

A CAR is a synthetic receptor with four domains:

- **Extracellular antigen-binding domain:** typically a single-chain variable fragment (scFv) derived from a monoclonal antibody, conferring antigen specificity (e.g., CD19 for B-cell malignancies, BCMA for myeloma, CD22 for ALL).
- **Hinge/transmembrane domain:** anchors the CAR to the T-cell membrane.
- **Costimulatory domain:** CD28 or 4-1BB (CD137) provides activation signal 2, enhancing T-cell persistence and function; 4-1BB CARs tend to produce longer-lasting responses with less exhaustion.
- **Intracellular signaling domain:** CD3ζ provides the primary activation signal (signal 1) that triggers T-cell killing.

Upon antigen binding, the CAR triggers T-cell activation, cytokine release (IFN-γ, IL-2), and cytotoxic killing of antigen-positive cells. CAR-T cells persist in vivo — potentially for years — providing ongoing surveillance against relapse.

### 51.3 CAR-T manufacturing process

CAR-T manufacturing is a complex, multi-step, patient-specific process:

1. **Leukapheresis:** T cells are collected from the patient's blood via apheresis; typically ~10¹⁰ cells are harvested.
2. **T-cell enrichment and activation:** CD4+ and CD8+ T cells are separated (or used unselected), activated with anti-CD3/CD28 beads or similar.
3. **Genetic modification:** a viral vector (lentivirus or gamma-retrovirus) delivers the CAR gene; transduction efficiency is typically 30–70%.
4. **Expansion:** T cells are cultured in bioreactors for ~7–14 days, expanding to ~10⁹–10¹⁰ CAR-positive cells.
5. **Formulation and cryopreservation:** cells are washed, formulated in cryoprotectant (DMSO), and cryopreserved until infusion.
6. **Release testing:** potency assays (CAR expression, cytokine production, cytotoxicity), sterility, mycoplasma, endotoxin, viability (>70–80%), and identity testing.

The **vein-to-vein time** — from leukapheresis to CAR-T infusion — is typically 3–6 weeks and is a critical metric; delays in manufacturing or bridging therapy can allow disease progression. Manufacturing failure rates are ~5–10%, usually due to poor T-cell quality (prior chemotherapy, age, disease burden).

### 51.4 Approved CAR-T products

As of 2024–2025, FDA-approved CAR-T products include:

- **CD19-targeted:** tisagenlecleucel (Kymriah, ALL and DLBCL), axicabtagene ciloleucel (Yescarta, DLBCL and follicular lymphoma), brexucabtagene autoleucel (Tecartus, mantle-cell lymphoma), lisocabtagene maraleucel (Breyanzi, DLBCL and follicular lymphoma), relmacabtagene autoleucel (JCAR017/relma-cel, DLBCL), and others.
- **BCMA-targeted (multiple myeloma):** idecabtagene vicleucel (Abecma), ciltacabtagene autoleucel (Carvykti), idecabtagene vicleucel, ciltacabtagene autoleucel, and others.
- **CD22-targeted:** loncastuximab tesirine-lpyl (Zynlonta, a CD19/CD3 bispecific antibody-drug conjugate, not CAR-T but related).
- **Allogeneic CAR-T:** off-the-shelf CAR-T from healthy donors is investigational — offers immediate availability and lower cost but risks graft-versus-host disease and rejection; gene-editing (TRAC knockout) reduces GVHD risk.

### 51.5 CAR-T toxicity: CRS, ICANS and beyond

CAR-T toxicity is the primary barrier to wider use:

- **Cytokine release syndrome (CRS):** systemic inflammation driven by CAR-T activation and cytokine release (IL-6, IL-1, IFN-γ); graded 1–4 by fever, hypotension, and organ dysfunction; managed with tocilizumab (IL-6 receptor antagonist), corticosteroids, and supportive care. Incidence ~50–90% depending on product and disease.
- **Immune effector cell-associated neurotoxicity syndrome (ICANS):** neurotoxicity ranging from encephalopathy to seizures and cerebral edema; graded by ICE (Immune Effector Cell-Associated Encephalopathy) score, CAPD (Cornell Assessment of Pediatric Delirium) for children, and continuous EEG monitoring; managed with corticosteroids, anakinra (IL-1 antagonist), and supportive care.
- **Hemophagocytic lymphohistiocytosis (HLH)/macrophage activation syndrome (MAS):** hyperinflammatory syndrome with cytopenias, hepatosplenomegaly, coagulopathy; treated with anakinra, tocilizumab, and chemotherapy.
- **Tumor lysis syndrome (TLS):** rapid tumor cell death releases intracellular contents causing hyperkalemia, hyperphosphatemia, hypocalcemia, hyperuricemia; managed with rasburicase, allopurinol, and aggressive hydration.
- **B-cell aplasia:** CD19 CAR-T eliminates normal B cells as well as malignant ones, causing hypogammaglobulinemia; managed with IVIG replacement and infection prophylaxis.
- **Antigen escape:** tumor cells downregulate or lose the target antigen (e.g., CD19-negative relapse) and evade CAR-T; dual-target CARs (CD19/CD22, BCMA/GPRC5D) are being developed.
- **Infection risk:** immunosuppression from chemotherapy, CAR-T, and B-cell aplasia predisposes to bacterial, viral (CMV, EBV, HHV-6), and fungal infections; prophylaxis and monitoring are essential.
- **Long-term effects:** secondary malignancies (rare but reported), prolonged cytopenias, hypogammaglobulinemia, and neurocognitive effects; long-term follow-up registries track outcomes for 15+ years.

### 51.6 CAR-T access, cost and reimbursement

CAR-T is among the most expensive therapies in medicine:

- **Drug acquisition cost:** $373,000–$475,000 per infusion (tisagenlecleucel ~$475K, axicabtagene ~$373K, idecabtagene ~$419K, ciltacabtagene ~$465K).
- **Total cost of care:** including hospitalization, CRS/ICANS management, and follow-up, total costs often exceed $1 million per patient.
- **Reimbursement models:** outcomes-based agreements (e.g., pay-for-response), bundled payments, and CMS Coverage with Evidence Development (CED) for some products; commercial payer prior authorization is extensive.
- **Financial toxicity:** even with insurance, out-of-pocket costs can exceed $50,000–$100,000; patient-assistance programs and foundation grants help but don't eliminate the burden.
- **Access barriers:** CAR-T centers require specialized infrastructure (leukapheresis, cell-processing labs, ICU capability); rural and underserved patients face geographic barriers; Medicare and Medicaid coverage varies by state.

### 51.7 CAR-T quality of life and long-term outcomes

CAR-T responders often achieve durable remissions — potentially curative in a subset of patients with refractory disease. Quality-of-life studies show significant improvement in responders (reduced disease burden, improved functional status) but persistent concerns about infection risk, hypogammaglobulinemia, and psychological effects of a "living drug." Long-term follow-up is mandated by FDA (15-year registry) and tracked by CIBMTR (Center for International Blood and Marrow Transplant Research) and CART-CELL (European Society for Blood and Marrow Transplantation registry). Real-world outcomes are generally comparable to trial data but with higher toxicity rates in older and sicker patients.

### 51.8 Pharmacovigilance and post-marketing surveillance

CAR-T safety is monitored through multiple channels: FDA MedWatch/FAERS (adverse event reporting), VAERS (for vaccine-related CAR-T? No — VAERS is vaccines; CAR-T uses FAERS), EMA's EudraVigilance, and disease-specific registries. Signal detection for long-term risks (secondary malignancies, prolonged cytopenias, neurotoxicity) relies on registry data and claims databases (SEER-Medicare, Optum, MarketScan). The FDA has required boxed warnings for CRS/ICANS and restricted REMS-like certification of treatment centers.

---

## CHAPTER 52 — PRECISION ONCOLOGY DIAGNOSTICS AND REAL-WORLD EVIDENCE ECOSYSTEM

### 52.1 The molecular diagnostics landscape

Precision oncology relies on comprehensive genomic profiling (CGP) of tumors and germline testing of patients. The major commercial and academic laboratories and platforms include:

**Tumor profiling (somatic):**
- **Foundation Medicine (FoundationOne CDx, FoundationOne Liquid CDx):** FDA-approved CGP assays for solid tumors and liquid biopsy; detects actionable mutations (EGFR, ALK, KRAS, BRAF, etc.) guiding targeted therapy.
- **Guardant Health (Guardant360 CDx):** liquid-biopsy CGP from circulating tumor DNA; FDA-approved for multiple indications; useful when tissue is unavailable or for monitoring.
- **Tempus (xT assay):** AI-enabled CGP combining genomic and clinical data; used for clinical trial matching and treatment selection.
- **Caris Life Sciences (MI Profile):** multi-omic profiling (DNA, RNA, IHC) for treatment selection; emphasizes immunotherapy response prediction.
- **Exact Sciences (Oncotype DX, Cologuard):** early-stage breast cancer recurrence risk (Oncotype DX) and colorectal cancer screening (Cologuard, a stool DNA test).
- **Myriad Genetics (Myriad myChoice, myRisk):** hereditary cancer panels and tumor profiling.

**Germline testing:**
- **Invitae, Ambry Genetics, GeneDx, PreventionGenetics, ARUP Laboratories, Mayo Clinic Laboratories:** hereditary cancer panels (BRCA1/2, Lynch syndrome, etc.) and diagnostic exome/genome testing.
- **Quest Diagnostics, LabCorp, Natera (Signatera for MRD):** clinical lab testing, carrier screening, and minimal residual disease monitoring.

**Hospital/academic labs:** Mayo Clinic Laboratories, ARUP, and major academic centers provide specialized testing (rare disease panels, pharmacogenomics, transplant HLA typing).

### 52.2 The data and evidence ecosystem

Precision oncology generates vast amounts of data; extracting real-world evidence (RWE) requires large-scale data sources:

**Claims databases:**
- **IBM MarketScan (Truven Health MarketScan, IQVIA PharMetrics Plus, Komodo Health):** commercial insurance claims for tens of millions of patients; used for treatment patterns, cost analysis, and outcomes research.
- **Optum Clinformatics:** similar commercial claims data with linked EHR and pharmacy data.
- **SEER-Medicare:** Surveillance, Epidemiology, and End Results registry linked to Medicare claims for patients 65+; the gold standard for cancer outcomes research.
- **Flatiron Health:** EHR-derived oncology data from community practices; used for real-world treatment patterns and outcomes.
- **Tempus, Guardant, Foundation Medicine:** proprietary genomic-clinical datasets linking tumor profiling to outcomes.

**Cancer registries:**
- **CIBMTR:** hematopoietic cell transplant outcomes registry (including CAR-T); tracks long-term survival, relapse, and toxicity.
- **EBMT (European Society for Blood and Marrow Transplantation):** European transplant registry.
- **CART-CELL:** CAR-T specific registry tracking long-term outcomes.
- **SEER:** population-based cancer incidence and mortality surveillance.

**Pharmacovigilance:**
- **FDA FAERS:** adverse event reporting for all drugs and biologics (including CAR-T).
- **EMA EudraVigilance:** European adverse event database.
- **WHO VigiBase:** global pharmacovigilance database.

**Genomic databases:**
- **The Cancer Genome Atlas (TCGA):** comprehensive molecular characterization of 33 cancer types; foundational for precision oncology.
- **GENIE (Genomics Evidence Neoplasia Information Exchange):** AACR project linking genomic data to clinical outcomes across multiple institutions.

### 52.3 From diagnostics to therapy: the precision oncology workflow

The clinical workflow integrates multiple data sources:

1. **Diagnosis and staging:** pathology, imaging (CT, PET, MRI), and molecular testing.
2. **Molecular profiling:** tumor biopsy for CGP (FoundationOne, Guardant360, etc.) or liquid biopsy for ctDNA; germline testing for hereditary cancer syndromes.
3. **Treatment selection:** targeted therapy (EGFR inhibitors, ALK inhibitors, PARP inhibitors), immunotherapy (PD-1/PD-L1, CTLA-4), or cellular therapy (CAR-T for hematologic malignancies).
4. **Response monitoring:** imaging (RECIST criteria), ctDNA (minimal residual disease), and clinical assessment.
5. **Resistance and relapse:** repeat profiling for acquired resistance mutations; clinical trial matching.

### 52.4 Challenges and controversies

- **Cost and reimbursement:** CGP testing costs $3,000–$7,000 per tumor; reimbursement varies; not all payers cover all tests.
- **Data sharing and privacy:** genomic data is highly identifying; HIPAA and GDPR impose strict requirements; patients may face genetic discrimination despite GINA protections.
- **Clinical utility:** not all genomic alterations have targeted therapies; many "actionable" mutations lack FDA-approved treatments; clinical trial enrollment is limited.
- **Equity:** genomic testing and CAR-T access are concentrated at academic centers; rural and underserved populations face barriers.
- **Data quality:** claims databases have coding inaccuracies, missing data, and selection bias; genomic-clinical datasets are smaller and less representative.

---

## CHAPTER 53 — SYNTHESIS: THE INTEGRATED RADIOLOGY–NUCLEAR MEDICINE–ONCOLOGY ECOSYSTEM

### 53.1 The continuum from physics to patient

Radiology, medical imaging, and nuclear medicine form a continuum from fundamental physics (photon–matter interactions, detector technology) through clinical instrumentation (X-ray tubes, gamma cameras, PET scanners) to clinical practice (diagnosis, treatment planning, therapy) and outcomes (survival, quality of life, cost). The deepening passes in Parts 001–006 have traced this continuum: from exercise physiology (the original domain charter) through imaging physics, detector technology, radiation biology, acute injury management, cellular therapy, and precision diagnostics.

### 53.2 The radiation-medicine workforce

The ecosystem depends on specialized professionals: medical physicists (equipment QA, shielding, dose optimization), radiologic technologists/radiographers (image acquisition, patient positioning, radiation safety), nuclear medicine technologists (radiopharmaceutical preparation, imaging), radiologists and nuclear medicine physicians (interpretation), radiation oncologists (treatment planning and delivery), medical dosimetrists (treatment planning), and the emerging precision-oncology teams (molecular tumor boards, genetic counselors, bioinformaticians).

### 53.3 Regulatory and safety frameworks

Radiation medicine operates under layered oversight: FDA (device and drug approval, REMS for CAR-T), NRC/Agreement States (radioactive materials, occupational exposure), state health departments (facility licensing, technologist certification), ACR (accreditation), Joint Commission (hospital safety), and professional societies (AAPM, ACR, SNMMI, ASTRO). The ALARA principle, justified-and-optimized practice, and informed consent are universal ethical requirements.

### 53.4 Open questions and future directions

- **Low-dose radiation risk:** the LNT model's validity at diagnostic doses remains contested; epidemiological studies of nuclear workers and atomic-bomb survivors provide the primary evidence base.
- **Photon-counting CT and spectral imaging:** will these technologies reduce dose while improving diagnostic accuracy?
- **CAR-T for solid tumors:** overcoming the immunosuppressive tumor microenvironment and antigen heterogeneity remains the key challenge.
- **Allogeneic CAR-T:** off-the-shelf cellular therapy could democratize access but requires solving GVHD and rejection.
- **Precision oncology equity:** genomic testing and targeted therapy access must expand beyond academic centers.
- **AI in imaging and diagnosis:** deep-learning reconstruction, computer-aided detection, and AI-based treatment selection are transforming practice but raise regulatory and ethical questions.
- **Radiation biodosimetry:** faster, more accurate assays are needed for mass-casualty triage and individual radiosensitivity assessment.
- **Long-term CAR-T outcomes:** 15+ year follow-up will reveal late effects (secondary malignancies, chronic cytopenias, neurocognitive effects).

### 53.5 Concluding observation

The deepening of Domain 084 reveals a field where physics, biology, engineering, and clinical medicine converge. The same photon that exposes a radiograph can be a therapeutic agent (radiopharmaceuticals, radiotherapy) or a hazard (occupational exposure, accidental contamination). The detectors that capture diagnostic images are cousins of the dosimeters that protect workers and the biodosimeters that assess biological damage. The CAR-T cells that cure refractory leukemia are manufactured by the same bioprocessing principles that produce monoclonal antibodies and gene therapies. And the genomic data that guides precision oncology flows through the same data ecosystems that power real-world evidence research. This integration — of measurement and meaning, of physics and patient — is the defining characteristic of modern radiology, medical imaging, and nuclear medicine.

---

## CHAPTER 54 — RADIOPHARMACEUTICAL THERAPY AND INTERNAL DOSIMETRY

### 54.1 Theranostics: the diagnostic–therapeutic pairing

**Theranostics** pairs a diagnostic radiopharmaceutical with a therapeutic one targeting the same molecular pathway — image first to confirm target expression and estimate absorbed dose, then treat. The paradigm is now standard in neuroendocrine tumors and prostate cancer:

- **Somatostatin receptor (SSTR):** Ga-68 DOTATATE PET images SSTR-expressing neuroendocrine tumors; Lu-177 DOTATATE (Lutathera) delivers beta radiation to the same targets. The NETTER-1 trial established Lu-177 DOTATATE's progression-free and overall survival benefit over high-dose octreotide.
- **PSMA (prostate-specific membrane antigen):** Ga-68 PSMA-11/PSMA-617 PET images prostate-cancer metastases; Lu-177 PSMA-617 (Pluvicto) delivers therapy; the VISION trial established benefit in PSMA-positive metastatic castration-resistant prostate cancer.
- **FAP (fibroblast activation protein):** FAP-targeted agents are investigational for desmoplastic tumors.

### 54.2 Physical properties of therapeutic radionuclides

Therapeutic radiopharmaceuticals use beta emitters (electrons) or alpha emitters:

- **Beta emitters:** Lu-177 (6.7-day half-life, beta max 497 keV, mean tissue range ~0.5–2 mm, ~11% gamma emission enabling imaging), Y-90 (64-hour half-life, beta max 2.28 MeV, pure beta, longer range ~11 mm max), I-131 (8-day half-life, beta + 364 keV gamma). Beta range determines dose distribution: Lu-177's shorter range suits small-volume disease; Y-90's longer range suits larger tumors but increases cross-fire to normal tissue.
- **Alpha emitters:** Ac-225 (10-day half-life, alpha ~5–8 MeV, range ~50–100 µm — approximately one cell diameter — extremely high linear energy transfer ~100 keV/µm), Ra-223 (11-day half-life, alpha + gamma, for bone metastases), Pb-212/Bi-213 generators. Alpha emitters deliver massive dose to targeted cells but require extremely high target specificity because off-target toxicity is severe; clinical trials are expanding (Ac-225 PSMA, Ac-225 SSTR).
- **Auger emitters:** I-125, In-111 — very short range, require nuclear localization for effect; investigational.

### 54.3 Internal dosimetry: MIRD formalism

Internal dosimetry estimates absorbed dose from radiopharmaceuticals using the **MIRD (Medical Internal Radiation Dose) formalism**: absorbed dose = Ã × S, where Ã is the time-integrated activity (cumulated activity) in a source organ and S is the dose factor (energy deposited per unit activity). For patient-specific dosimetry:

- **Activity quantification:** serial SPECT/CT or planar imaging measures activity in tumor and organs over time; time–activity curves are fitted (usually mono- or bi-exponential) to estimate cumulated activity.
- **Voxel-level dosimetry:** 3D dose maps from registered SPECT/CT or PET/CT enable voxel-by-voxel dose calculation — critical for heterogeneous tumors and for sparing dose-limiting organs (kidneys, bone marrow, salivary glands).
- **Dose limits and constraints:** kidney dose is the typical dose-limiting constraint for Lu-177 DOTATATE (typically ≤23 Gy mean absorbed dose); bone-marrow dose limits apply to Lu-177 PSMA; salivary-gland and lacrimal-gland dose matter for PSMA therapies.
- **Response prediction:** higher tumor absorbed dose correlates with better response; dosimetry-guided dosing (escalating activity until organ tolerance) is an active research area aiming to personalize beyond fixed-activity protocols.

### 54.4 Radiopharmaceutical therapy outcomes and toxicities

- **Lu-177 DOTATATE (NETs):** grade 3–4 hematologic toxicity ~10%, nephrotoxicity mitigated by amino-acid infusion (L-lysine/L-arginine), cumulative dose typically 4 cycles × 7.4 GBq.
- **Lu-177 PSMA-617 (mCRPC):** xerostomia (salivary toxicity), dry eyes, fatigue, myelosuppression; patient selection by PSMA PET is mandatory (PSMA-negative patients do not benefit).
- **Y-90 radioembolization (SIRT):** for unresectable liver tumors (HCC, colorectal metastases); segmental or lobar delivery with microspheres; complications include radiation-induced liver disease, GI ulceration (if shunting), and post-embolization syndrome.
- **Ra-223 (bone metastases):** for castration-resistant prostate cancer with symptomatic bone metastases; myelosuppression is dose-limiting.
- **Ac-225 therapies:** early-phase but promising; high potency may enable fewer cycles; long-term safety unknown.

### 54.5 Regulatory and manufacturing considerations

Radiopharmaceuticals are produced under GMP with short half-lives requiring regional distribution networks; Lu-177 is reactor-produced (or accelerator-produced) and globally scarce relative to demand; Ac-225 supply is critically limited (primarily from Th-229 decay or Ac-227). Regulatory approval requires demonstration of safety, efficacy (typically randomized phase III), and dosimetry protocols; FDA approvals for Lu-177 DOTATATE (2018) and Lu-177 PSMA-617 (2022) established the precedent.

---

## CHAPTER 55 — CAR-T PRODUCT LANDSCAPE, REAL-WORLD OUTCOMES AND THE FUTURE OF CELLULAR THERAPY

### 55.1 The approved CAR-T armamentarium in detail

Each approved CAR-T product differs in costimulatory domain, viral vector, manufacturing process, and target:

- **Tisagenlecleucel (Kymriah, Novartis):** first approved CAR-T (2017); 4-1BB costimulatory domain; lentiviral vector; targets CD19; approved for pediatric/young-adult ALL and adult DLBCL; pivotal trials showed ~83% complete remission in ALL.
- **Axicabtagene ciloleucel (Yescarta, Gilead/Kite):** CD28 costimulatory domain; retroviral vector; CD19; approved for DLBCL and follicular lymphoma; ZUMA-1 showed ~82% objective response, ~54% complete response in DLBCL; higher CRS/ICANS rates than 4-1BB products.
- **Brexucabtagene autoleucel (Tecartus, Gilead/Kite):** CD28 domain; retroviral vector; CD19; approved for mantle-cell lymphoma; ZUMA-2 showed ~93% objective response in relapsed/refractory MCL.
- **Lisocabtagene maraleucel (Breyanzi, BMS/Juno):** 4-1BB domain; lentiviral vector; CD19; approved for DLBCL and follicular lymphoma; TRANSCEND studies showed ~73% objective response in DLBCL with potentially lower toxicity.
- **Relmacabtagene autoleucel (JCAR017, Gilead/Kite):** CD28 domain; lentiviral vector; CD19; approved for DLBCL.
- **Idecabtagene vicleucel (Abecma, BMS/Celgene):** 4-1BB domain; lentiviral vector; BCMA; approved for relapsed/refractory multiple myeloma; KarMMa-3 showed ~73% overall response.
- **Ciltacabtagene autoleucel (Carvykti, J&J/Legend):** 4-1BB domain; lentiviral vector; BCMA (dual scFv for higher avidity); approved for relapsed/refractory multiple myeloma; CARTITUDE-1 showed ~98% overall response, ~83% complete response — among the highest response rates in oncology.

### 55.2 Real-world effectiveness and outcomes

Registry data (CIBMTR, CART-CELL, EBMT) show that real-world CAR-T outcomes broadly match trial results but with important differences:

- **Patient selection:** real-world patients are older, sicker, and more heavily pretreated than trial participants; outcomes are correspondingly worse.
- **Toxicity:** CRS and ICANS rates in real-world practice are similar or slightly higher than trials; early tocilizumab and corticosteroid use may be higher.
- **Access disparities:** CAR-T centers are concentrated at academic medical centers; rural patients, Medicaid patients, and minority populations face barriers; studies show racial and socioeconomic disparities in CAR-T access.
- **Long-term outcomes:** durable remissions in ~30–40% of DLBCL patients at 2–3 years; myeloma CAR-T responses are deep but relapses remain common; secondary malignancies are rare (~1–2%) but reported.

### 55.3 Next-generation CAR-T engineering

The field is evolving rapidly:

- **Dual-target CARs:** CD19/CD22, BCMA/GPRC5D — reduce antigen escape; early trials show promise.
- **Armored CARs:** CAR-T cells engineered to secrete cytokines (IL-12, IL-15, IL-18) or express dominant-negative receptors to overcome immunosuppression; investigational for solid tumors.
- **Universal/allogeneic CAR-T:** off-the-shelf CAR-T from healthy donors with gene editing (TRAC knockout to prevent GVHD, CD52 knockout for compatibility) — offers immediate availability and lower cost; early trials show feasibility but persistence and efficacy are inferior to autologous.
- **In vivo CAR-T:** direct administration of CAR gene via lipid nanoparticles or viral vectors to engineer T cells in the body — eliminates leukapheresis and manufacturing; early-phase trials are underway.
- **Logic-gated CARs:** CARs that require two signals for activation (AND-gate logic) to improve tumor specificity and reduce on-target off-tumor toxicity; investigational for solid tumors.
- **CAR-NK and CAR-M:** natural killer cells and macrophages engineered with CARs — offer "off-the-shelf" potential and different toxicity profiles; early clinical trials.

### 55.4 The manufacturing and access challenge

CAR-T manufacturing remains the bottleneck: each product is patient-specific, requiring leukapheresis, viral-vector transduction, ex vivo expansion, and cryopreservation. The **vein-to-vein time** (3–6 weeks) is critical — disease can progress during manufacturing; bridging therapy (chemotherapy, bispecific antibodies) is often needed. Manufacturing failures (~5–10%) require repeat collection or alternative therapy. Cost ($373K–$475K drug acquisition, >$1M total) limits access; outcomes-based pricing and CMS Innovation Center models are being tested.

### 55.5 The future of cellular therapy

CAR-T is the first approved cellular therapy but likely not the last: CAR-NK, CAR-M, TCR-T (T-cell receptor therapy for solid tumors), TIL (tumor-infiltrating lymphocyte) therapy (lifileucel for melanoma), and stem-cell therapies for non-oncologic diseases (sickle cell disease with exa-cel, beta-thalassemia) are expanding the field. The convergence of synthetic biology, gene editing (CRISPR), and bioprocessing automation will determine whether cellular therapy remains a boutique treatment or becomes a mainstream modality.

---

## CHAPTER 56 — OCCUPATIONAL, ENVIRONMENTAL AND EMERGENCY RADIATION PROTECTION

### 56.1 The protection framework: justification, optimization, limitation

Radiation protection rests on three principles codified by the International Commission on Radiological Protection (ICRP, Publication 103) and adopted in various forms by national regulators (US NRC 10 CFR 20, IAEA Safety Standards Series):

1. **Justification:** no practice involving radiation exposure shall be adopted unless it produces sufficient benefit to the exposed individuals or society to offset the radiation detriment.
2. **Optimization (ALARA):** all exposures shall be kept as low as reasonably achievable, economic and social factors being taken into account.
3. **Limitation:** individual doses shall not exceed prescribed dose limits — 20 mSv/year averaged over 5 years (with no more than 50 mSv in any single year) for occupational exposure; 1 mSv/year for public exposure.

### 56.2 Dose limits and tissue weighting

Effective dose (E) = Σ w_T · H_T, where H_T is equivalent dose to organ T and w_T is the tissue weighting factor. ICRP 103 weights: bone marrow, colon, lung, stomach, breast, gonads each 0.12; bladder, esophagus, liver, thyroid 0.04; skin, bone surface, brain, salivary glands 0.01; remainder 0.12 distributed across 13 organs. The gonads retain w_T = 0.08 collectively? (ICRP 60 had 0.20; ICRP 103 reduced to 0.08). These weights reflect detriment from cancer and hereditary effects; they evolve with epidemiological evidence.

Radiation weighting factors w_R: 1 for photons/electrons/beta, 5 for neutrons <10 keV rising to 20 for >1 MeV, 20 for alpha particles and heavy ions. These convert absorbed dose (Gy) to equivalent dose (Sv).

### 56.3 Occupational exposure in medical imaging

Occupational exposure in radiology is dominated by scatter from patients, not the primary beam:

- **Interventional radiology/cardiology:** operators receive scatter dose to head, neck, and hands; annual effective doses typically 1–5 mSv with lead apron (0.5 mm Pb equivalent attenuates ~90–95% at diagnostic energies); ceiling-suspended shields and table-side drapes reduce scatter further; real-time dosimetry badges track cumulative exposure.
- **Nuclear medicine technologists:** exposure from patient activity (Tc-99m, F-18 patients emit gammas); dose rates at 1 m are ~10–100 µSv/h per GBq administered; lead aprons and distance are the primary protections.
- **Radiographers:** exposure during portable exams, trauma, and pediatric work where staff may be in the room; beam-on time is brief but cumulative dose adds up.
- **Pregnancy:** declared pregnant workers have a 5 mSv gestational dose limit (US NRC); fetal dose monitoring is required after declaration.

### 56.4 Environmental and public exposure

Public exposure comes from natural background (cosmic rays, terrestrial radionuclides — ~2.4 mSv/year globally, varying from ~1 mSv/year in coastal areas to ~10+ mSv/year in high-altitude or radon-rich regions), medical imaging (the largest man-made source of public exposure — a chest CT delivers ~7 mSv, roughly 3 years of natural background), and nuclear facilities (regulated to keep public dose <1 mSv/year at the site boundary). Environmental monitoring networks (RadNet, EURDEP) track background dose and detect anomalies; airport and border portal monitors detect illicit radioactive material.

### 56.5 Emergency response frameworks

Radiological/nuclear emergencies trigger coordinated response:

- **ICRP Publication 103 emergency guidance:** acute exposure guidance levels (AEGLs) — 1% lethal dose thresholds for various durations; emergency workers have higher limits (up to 500 mSv for life-saving work, 100 mSv for other urgent work) with strict justification requirements.
- **US framework:** NRC (reactor/nuclear material), EPA (environmental), HHS/ASPR (medical response), FEMA (coordination); the National Response Framework integrates these.
- **International:** IAEA Safety Standards, WHO Radiation Emergency Medical Preparedness (REMP) network, PAHO, and regional agreements.
- **Decontamination:** external decontamination removes ~90–99% of contamination; internal decorporation agents (DTPA, Prussian blue, S-blocking agents) are time-critical; contaminated wounds are surgically debrided when possible.

### 56.6 Radiation protection in nuclear medicine therapy

Therapeutic radiopharmaceuticals (Ch 54) create unique protection challenges: patients remain radioactive for days after Lu-177 or I-131 therapy; release criteria are based on activity retained and dose-rate at 1 m; family members receive instructions on distance, hygiene, and contact restrictions; wastewater management prevents environmental release. The **patient-as-source** model requires balancing therapeutic benefit against public exposure — a patient discharged home with 7 GBq Lu-177 may deliver ~20–50 µSv/day to a caregiver at 1 m, well below public limits but warranting precautionary instructions.

### 56.7 Long-term epidemiology and the LNT debate

The linear no-threshold model underpins all radiation-protection standards but remains scientifically contested at low doses. Key evidence: Life Span Study (LSS) of atomic-bomb survivors (clear dose–response for solid cancers and leukemia above ~100 mSv, debated below), nuclear-worker cohorts (INWORKS, ~300,000 workers, ~1 Sv average, suggests risk roughly consistent with LNT), and medical-exposure studies (radiation-induced second cancers after radiotherapy). The **dose and dose-rate effectiveness factor (DDREF)** of 2 is applied to low-dose, low-dose-rate exposures, effectively halving the risk estimate for diagnostic doses. Whether a threshold exists below which no risk occurs remains unresolved — a critical question for millions of annual CT scans and interventional procedures.

---

## PART 008 SUMMARY AND CONTINUATION NOTES

Part 006 has covered: biological dosimetry mechanisms and assays (Ch 48), acute radiation syndrome pathophysiology and clinical course (Ch 49), ARS management and hematopoietic support pharmacotherapy (Ch 50), CAR-T cell therapy biology, manufacturing, toxicity, and access (Ch 51), and the precision-oncology diagnostics and real-world evidence ecosystem (Ch 52–53).

**Remaining deepening topics for Part 007+:**
- Detailed CAR-T product-specific data (each approved product's pivotal trial, response rates, toxicity profile)
- Radiopharmaceutical therapy (Lu-177 PSMA, Y-90 radioembolization, Ac-225) dosimetry and outcomes
- Advanced imaging modalities (MRI physics, ultrasound, photoacoustic imaging, MR spectroscopy)
- Radiobiology of fractionation, linear-quadratic model, and combination therapies
- Detailed health economics of imaging and oncology (cost-effectiveness, value-based care)
- Regulatory pathways for AI/ML medical devices
- Global health disparities in access to radiation medicine
- History of radiation discovery and early medical applications
- Radiation protection standards (ICRP, NCRP, ICRP 103 tissue weighting factors)
- Nuclear medicine theranostics (diagnostic-therapeutic pairs)

**Word count target:** ~78,000 total; Parts 001–006 now total approximately 38,000 words. Continued deepening is needed.
