---
title: "DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_033/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "VII — Clinical Diagnostics and Medical Investigation"
domain: 33 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_07_diagnostics.md`"
---
# DOMAIN 33 — DIAGNOSTIC IMAGING AND RADIOLOGY

## Treatise on the Physics, Practice, Interpretation and Future of Medical Imaging

**Department:** VII — Clinical Diagnostics and Medical Investigation
**Domain:** 33 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_07_diagnostics.md`

---







## TREATISE — PART 005: RADIATION BIOLOGY AT THE CELLULAR LEVEL, INTERVENTIONAL RADIOLOGY PROCEDURE DETAIL AND NUCLEAR MEDICINE THERAPY

### 28 Radiation biology deep-dive: DNA damage, repair, cell survival and tissue response

#### 28.1 Direct and indirect damage mechanisms

Ionizing radiation damages tissue through two mechanisms that operate at different scales.

**Direct damage**: the ionizing photon or secondary electron strikes a DNA molecule directly, ejecting an electron and producing a charged radical site on the sugar-phosphate backbone or base. The resulting lesion — a single-strand break (SSB), double-strand break (DSB), base damage, or sugar damage — is the primary lesion of interest. DSBs are the most consequential lesion: an unrepaired or misrepaired DSB is lethal to the cell or produces mutation. The number of DSBs per unit dose is roughly proportional to absorbed dose; estimates place ~40 DSBs per Gy per cell nucleus for low-LET radiation (X-rays, γ-rays) — an enormous number that is almost entirely repaired.

**Indirect damage** (dominant for low-LET radiation): the photon ionizes water — the dominant constituent of tissue (~70–80% by mass) — producing free radicals: hydroxyl radicals (·OH, the most damaging), hydrated electrons (e⁻aq), and hydrogen atoms (·H). The hydroxyl radical has a diffusion radius of ~1 nm and a lifetime of ~10⁻¹¹ s, so it damages molecules essentially at the site of water ionization. When a radical attacks DNA, it produces the same spectrum of lesions as direct damage. Because ~75% of cellular mass is water and DNA is a small fraction, indirect damage dominates: roughly two-thirds of radiation damage to DNA in living cells is indirect.

**Oxygen enhancement**: free radicals react with molecular oxygen to form peroxyl radicals (ROO·) that are more stable and more damaging than the parent radicals — this is why oxygenated tissue is more radiosensitive than hypoxic tissue. The **oxygen enhancement ratio (OER)** ≈ 2.5–3 for X-rays/γ-rays: a hypoxic cell requires ~3× the dose to achieve the same kill as an oxygenated cell. This has three clinical consequences: (1) hypoxic tumor cores are radioresistant — the rationale for hypoxic radiosensitizers and hypofractionation; (2) tumors with poor vasculature respond poorly to both radiation and chemotherapy; (3) flash and oxygen-mimetic strategies are being investigated to overcome hypoxia.

#### 28.2 The DNA damage response and repair pathways

Cells respond to radiation damage through an orchestrated **DNA damage response (DDR)**:

1. **Detection**: the MRN complex (Mre11-Rad50-Nbs1) and ATM/ATR kinases sense DSBs and stalled replication forks; PARP1 detects SSBs and base damage.
2. **Signaling**: ATM phosphorylates downstream targets (CHK2, p53, BRCA1/2, RAD51) — a cascade that arrests the cell cycle, recruits repair machinery, and activates apoptosis if damage is irreparable.
3. **Repair**: several pathways compete for DSB repair:
   - **Non-homologous end joining (NHEJ)**: dominant in G1 — ligates broken ends without template; fast but error-prone → small insertions/deletions (indels) → potential mutation.
   - **Homologous recombination (HR)**: active in S/G2 — uses sister chromatid as template; accurate repair → minimal mutation; requires RAD51, BRCA1/2.
   - **Microhomology-mediated end joining (MMEJ)**: backup pathway — error-prone, uses short microhomologies.
   - **Base excision repair (BER)**: fixes SSBs and base damage via glycosylases and AP endonuclease — fast, accurate.
   - **Nucleotide excision repair (NER)**: fixes bulky adducts and UV-type damage — slower, accurate.
   - **Mismatch repair (MMR)**: fixes replication errors — relevant to Lynch syndrome, not primary radiation repair.

**Radiation's mutagenic signature**: ionizing radiation produces characteristic mutations — clustered lesions (multiple damages within ~10 bp), complex rearrangements, and translocations. Unlike UV (CC→TT dimers) or tobacco (G→T transversions at CpG), radiation produces a spectrum of lesions with no single hotspot signature, making radiation-induced cancers harder to attribute than UV- or carcinogen-driven tumors.

#### 28.3 Cell survival curves and the linear-quadratic model

The **linear-quadratic (LQ) model** describes cell survival as a function of dose:

**S(D) = exp(−αD − βD²)**

where S = surviving fraction, D = dose, α = linear coefficient (single-hit lethal damage — dominant at low dose), β = quadratic coefficient (two-hit/sublethal damage interaction — dominant at high dose). The ratio **α/β** characterizes tissue sensitivity to fractionation:

- **Early-responding tissues** (tumor, skin, GI mucosa): α/β ≈ 10 Gy — fractionation has less sparing effect; these tissues respond to total dose.
- **Late-responding tissues** (brain, spinal cord, kidney, heart, lung): α/β ≈ 2–3 Gy — highly sensitive to fraction size; small fractions spare late effects disproportionately.

This is the radiobiological basis for fractionation in radiation therapy: dividing a 60 Gy treatment into 30 × 2 Gy fractions spares late-responding normal tissue more than giving 60 Gy in few large fractions, while tumor kill is less fractionation-dependent.

**Cell survival curve shape**: the shoulder at low dose (repair of sublethal damage) transitions to a steep exponential decline at high dose; some cell types (hematopoietic stem cells, lymphocytes) show no shoulder (high α/β, radiosensitive), while others (hepatocytes, neurons) show broad shoulders (radioresistant — post-mitotic cells resist acute killing but accumulate late effects).

#### 28.4 Tissue-specific radiosensitivity and the law of Bergonié–Tribbodeau

Radiosensitivity correlates with **proliferation rate and differentiation state** — the law of Bergonié–Tribbodeau: cells that are undifferentiated and rapidly dividing are most radiosensitive; differentiated, non-dividing cells are most resistant. The classic hierarchy (most → least radiosensitive):

1. **Lymphocytes and hematopoietic stem cells** — extremely radiosensitive (apoptosis within hours of irradiation; used in total body irradiation conditioning for transplant).
2. **Germ cells** (spermatogonia, oocytes) — highly radiosensitive; transient sterility at ~0.15 Gy (sperm count drops), permanent sterility at ~3–4 Gy (testes) / ~5–6 Gy (ovaries); oocytes are non-renewable → permanent damage.
3. **Epithelial stem cells** (GI mucosa, skin basal layer, bone marrow) — sensitive; radiation causes mucositis, dermatitis, marrow suppression — the acute toxicity limiting cancer radiotherapy.
4. **Endothelial cells** — moderately sensitive; late effects (fibrosis, telangiectasia) appear months to years after irradiation.
5. **Fibroblasts** — late effects dominate (fibrosis, contracture).
6. **Neurons and muscle cells** — post-mitotic, low proliferation → resistant to acute kill but vulnerable to late demyelination/necrosis at high doses (brain necrosis >60 Gy; spinal cord myelopathy >45–50 Gy).
7. **Bone and cartilage** — chondrocytes are radioresistant; bone marrow is the sensitive component.

#### 28.5 Radiation-induced tissue reactions: acute and late

**Acute reactions** (days–weeks): driven by depletion of proliferating cells — mucositis (oral, esophageal, GI), dermatitis (epidermal basal cell loss → erythema, desquamation, ulceration), bone marrow suppression (neutropenia, thrombocytopenia, anemia), pneumonitis (alveolar epithelial + endothelial injury → exudative phase), and alopecia (hair follicle matrix cells — reversible; permanent alopecia possible at >50 Gy).

**Late reactions** (months–years): driven by fibroblast activation, microvascular damage, and chronic inflammation —
- **Fibrosis**: excessive collagen deposition → tissue contracture, organ dysfunction (pulmonary fibrosis after chest RT, skin contracture after breast RT, retroperitoneal fibrosis after nodal RT).
- **Telangiectasia**: dilated capillaries in dermis → chronic skin changes.
- **Secondary malignancy**: radiation-induced tumors — solid tumors (breast, thyroid, lung, sarcoma) appear 5–30 years after exposure; leukemia (AML/MDS) peaks at 5–7 years; risk is dose- and age-dependent (childhood exposure → highest risk).
- **Cardiovascular disease**: accelerated atherosclerosis after mediastinal RT (breast cancer, lymphoma) — coronary artery disease, valvular disease, pericardial constriction; risk begins ~5 years post-RT, increases with dose and volume.
- **Neurocognitive effects**: cranial RT in children → IQ decline, learning disability; mechanism: oligodendrocyte injury → demyelination; risk dose- and age-dependent.
- **Osteoradionecrosis**: bone death after high-dose RT (head/neck, pelvis) — hypovascular, hypocellular, hypoxic tissue cannot heal → chronic non-healing wound; risk factors: dental extraction post-RT, trauma, infection.

#### 28.6 Bystander effects, genomic instability and the abscopal effect

**Bystander effect**: cells not directly hit by radiation show damage responses — mediated by gap-junction communication, soluble factors (cytokines, reactive oxygen species), and extracellular vesicles; relevant to low-dose exposures and field effects in radiotherapy.

**Genomic instability**: heritable instability in daughter cells after irradiation — delayed chromosomal aberrations, mutations accumulating over many divisions; mechanism: epigenetic changes, persistent oxidative stress; relevant to radiation carcinogenesis (the "two-hit" hypothesis is insufficient — radiation can induce genomic instability that persists).

**Abscopal effect**: rare but well-documented phenomenon — localized radiotherapy of one tumor produces regression of distant, unirradiated metastases; mechanism: radiation-induced immunogenic cell death releases tumor antigens and danger signals → dendritic cell activation → T-cell response against shared tumor antigens; enhanced by immune checkpoint inhibitors (anti-CTLA-4, anti-PD-1) — the basis of combined radiotherapy-immunotherapy trials.

#### 28.7 Dose-response models and risk estimation

**Linear no-threshold (LNT) model**: assumes cancer risk is linear with dose down to zero — no threshold below which radiation is safe; used for regulatory purposes (conservative — actual risk at low doses may be lower or higher). The LNT model underpins effective dose limits and cumulative dose tracking.

**Threshold models**: some argue for a threshold below which repair mechanisms are fully effective — supported by epidemiological data showing no detectable excess cancer risk below ~100 mSv cumulative dose (statistical power limitation — the effect may exist but be too small to measure).

**BEIR VII report** (NRC, 2006): comprehensive review of radiation cancer risk — estimated excess lifetime cancer risk ~5.5% per Sv for whole-body exposure in general population; age-dependent (children ~2–3× higher risk than adults; >65 years lower risk due to competing mortality); cancer-type-specific (thyroid and breast most radiosensitive for induction, leukemia earliest onset).

**Diagnostic imaging risk context**: a single CT abdomen/pelvis (~10 mSv) carries an estimated lifetime excess cancer risk of ~1 in 1,000 to 1 in 2,000 depending on age/sex — small but non-negligible; the risk-benefit calculation must consider clinical indication, patient age, and alternative modalities (MRI/ultrasound have zero ionizing dose).

#### 28.8 Epidemiology of radiation exposure: the evidence base

Human radiation epidemiology provides the empirical foundation for risk estimates.

**Life Span Study (LSS) of atomic bomb survivors**: the largest and most important cohort — ~120,000 survivors of Hiroshima and Nagasaki followed for 70+ years; dose reconstruction via DS02 dosimetry; demonstrated: (1) solid cancer risk increases linearly with dose (leukemia shows a different temporal pattern — peaks ~5–7 years post-exposure then declines); (2) no evidence of a threshold at low doses — the linear-quadratic model fits well down to ~50–100 mSv; (3) radiation sensitivity varies by organ — thyroid, breast, lung, stomach, colon most sensitive; (4) childhood exposure → higher risk (developing tissues more radiosensitive, longer latency period); (5) sex differences — women have higher risk for many cancer types.

**Medical exposure cohorts**: studies of patients receiving diagnostic or therapeutic radiation — early radiologists (pre-1920s, high cumulative doses — increased leukemia and skin cancer), ankylosing spondylitis patients receiving spinal radiotherapy (increased leukemia and solid tumors), breast cancer radiotherapy patients (contralateral breast cancer risk — supports modern techniques sparing contralateral tissue), childhood cancer survivors (highest risk group — cumulative chemotherapy + radiation + genetic predisposition).

**Chernobyl and nuclear accidents**: liquidators and residents exposed to Chernobyl fallout — increased thyroid cancer (children most affected — I-131 uptake in developing thyroid), leukemia (acute myeloid leukemia in high-dose liquidators), and solid tumors (modest increase, dose-dependent); Fukushima — much lower doses, thyroid cancer screening detected many cases but most likely reflects screening detection bias rather than radiation effect (contested).

**Natural background and radon**: populations in high-background areas (Kerala, Brazil, Iran — up to 100+ mSv/year from monazite sands and radon) show no detectable increase in cancer rates — supports the possibility that low-dose risk may be lower than LNT predicts (though statistical power is limited); radon is the second leading cause of lung cancer after smoking (~21,000 deaths/year in US) — alpha particle irradiation of bronchial epithelium.

#### 28.9 From biology to practice: justification, limits and protection

**ICRP radiation protection framework**: three principles —
1. **Justification**: no practice involving radiation exposure is justified unless it produces sufficient benefit to individuals or society to offset the radiation harm — every imaging examination must be justified.
2. **Optimization (ALARA)**: doses should be as low as reasonably achievable while still achieving the clinical purpose — not "as low as possible" (which compromises diagnostic quality) but "as low as reasonably achievable" considering dose, image quality, and clinical benefit.
3. **Dose limits**: regulatory limits for occupational and public exposure — occupational: 20 mSv/year averaged over 5 years (max 50 mSv in any single year); public: 1 mSv/year; these limits apply to artificial sources, not natural background or medical exposure (patients are not "occupationally exposed" — their exposure is justified by medical benefit).

**Radiation weighting factors**: different radiation types have different biological effectiveness — X-rays/γ-rays = 1, β⁻ particles = 1, α particles = 20, neutrons = 2–20 (energy-dependent); weighting accounts for the higher damage per unit absorbed dose of high-LET radiation.

**Tissue weighting factors** (ICRP 103): reflect relative contribution of each organ to total radiation detriment — breast 0.12, lung 0.12, colon 0.12, stomach 0.12, bone marrow 0.12, gonads 0.08, bladder 0.04, liver 0.04, esophagus 0.04, thyroid 0.04, skin 0.01, bone surface 0.01, brain 0.01, salivary glands 0.01, remainder 0.12 — these determine the effective dose calculation (DLP × k-factor).

**Medical exposure categories**: natural background (~2–3 mSv/year), medical exposure (~0.5–1 mSv/year average — highly variable; CT contributes most), occupational exposure (nuclear industry, interventional radiology — much lower than public limits typically), cosmic radiation (air travel — ~0.005 mSv per flight hour at cruising altitude).

**Practical protection strategies** in diagnostic imaging:
- **Justification**: confirm the examination is indicated — ACR Appropriateness Criteria, clinical decision rules (Ottawa ankle rules, NEXUS cervical spine, Wells PE score, HEART score for chest pain).
- **Optimization**: pediatric protocols (lower kVp/mAs), weight-based tube current, iterative reconstruction, dose modulation, limiting multiphase scans, using MRI/ultrasound when equivalent, avoiding repeat scans, collimation to region of interest.
- **Documentation**: record dose metrics (CTDIvol, DLP) in report; track cumulative dose for patients with repeated imaging (radiation dose registry — e.g., ACR DIR, California Dose Registry).

---

### 29 Interventional radiology deep-dive: procedure mechanics, indications and outcomes

#### 29.1 Image-guided biopsy: technique and specimen adequacy

Percutaneous biopsy is among the most common IR procedures — replacing surgical biopsy for deep lesions.

**Guidance modalities**:
- **CT guidance**: most versatile — deep lesions, lung nodules, bone, retroperitoneal; real-time CT fluoroscopy or intermittent CT confirmation; trade-off: ionizing radiation dose.
- **Ultrasound guidance**: real-time, no radiation — superficial lesions, liver, kidney, thyroid, lymph nodes; limited by operator skill and acoustic window.
- **MRI guidance**: for lesions only visible on MRI (brain, prostate, musculoskeletal); specialized equipment, high cost.

**Needle types and gauge**:
- **Fine-needle aspiration (FNA)**: 22–25 gauge — cytology only; used for thyroid, lung, pancreatic, lymph node; rapid, low complication rate; cannot distinguish architecture-dependent diagnoses (e.g., well-differentiated vs poorly differentiated adenocarcinoma).
- **Core needle biopsy (CNB)**: 16–18 gauge — obtains tissue cores preserving architecture; preferred for lymphoma (flow cytometry needs viable tissue), breast (histologic grading), prostate (Gleason grading), and most solid tumors; automated devices (Bard Magnum, Vacu-Cut) obtain multiple cores in one pass.
- **Vacuum-assisted biopsy**: larger tissue samples (up to 8 cores) — breast lesions; more tissue for receptor testing and genomic profiling.

**Specimen adequacy criteria**:
- **Lung nodule**: ≥2 core biopsies or 1 adequate FNA with on-site adequacy assessment (rapid on-site evaluation — ROSE).
- **Breast**: ≥4 cores for mass, ≥12 cores for calcifications (stereotactic).
- **Prostate**: ≥12 cores systematic (fusion MRI-US for targeted lesions); ≥2 cores per MRI-visible lesion.
- **Liver**: ≥2 cores for diffuse disease (hepatitis, NASH staging); ≥3 cores for focal lesions.
- **Pancreas**: FNA preferred (CNB higher pancreatitis risk); ROSE improves adequacy.

**Complications**: hemorrhage (most common — ~1–5% significant), pneumothorax (lung biopsy ~15–25% — chest tube required ~5–10%), tumor seeding (~0.01–0.1% — tract seeding, rare with coaxial technique), infection, vasovagal reaction, organ-specific (pancreatitis after pancreatic biopsy ~1–3%, bile leak after liver biopsy ~0.5%).

#### 29.2 Drainage procedures

**Seldinger technique** (standard access): puncture with needle → guidewire through needle → needle removed → tract dilated → sheath placed → catheter advanced → wire removed → catheter positioned. Fundamental technique for all IR procedures.

**Abscess drainage**:
- **Percutaneous catheter drainage (PCD)**: 8–14 French pigtail catheter under imaging guidance; continuous or intermittent aspiration; culture-directed antibiotics; success rates ~80–90% for uncomplicated abscesses; smaller catheters (<10 Fr) for thin fluid; larger (12–14 Fr) for viscous/pus.
- **Indications**: liver abscess, renal/perinephric abscess, diverticular abscess, pelvic abscess, subphrenic abscess, infected pancreatic pseudocyst (walled-off necrosis), empyema (chest tube equivalent).
- **Complications**: hemorrhage, bowel injury, catheter dislodgement, sepsis (transient bacteremia — antibiotics coverage), failure requiring surgical drainage.
- **Alternatives**: aspiration alone (single or multi-session) for small/simple collections; surgical drainage for multiloculated, adherent, or failed percutaneous drainage.

**Other drainage**:
- **Thoracentesis**: therapeutic (symptomatic pleural effusion) vs diagnostic (send fluid for cytology, culture, LDH/protein/ADA); ultrasound-guided reduces pneumothorax risk; large-volume drainage risks re-expansion pulmonary edema (>1.5 L).
- **Paracentesis**: diagnostic (SAAG — serum-ascites albumin gradient ≥1.1 = portal hypertension) and therapeutic (refractory ascites); ultrasound-guided, left-lower-quadrant or midline approach; albumin replacement for large-volume paracentesis (>5 L — 6–8 g albumin per L removed prevents paracentesis-induced circulatory dysfunction).
- **Cholecystostomy**: gallbladder drainage for acute cholecystitis in patients unfit for surgery; transhepatic or transperitoneal approach; allows interval cholecystectomy after clinical improvement.
- **Nephrostomy**: percutaneous renal pelvis drainage for obstructing stones, pyonephrosis, post-transplant obstruction; provides access for antegrade stenting or stone extraction.
- **Peritoneal dialysis catheter**: image-guided placement for patients unfit for surgical placement.

#### 29.3 Vascular interventions

**Angioplasty and stenting**:
- **Balloon angioplasty**: catheter-mounted balloon inflated at stenosis site → disrupts plaque, stretches vessel; mechanism: plaque fracture, elastic recoil, dissection → neointimal hyperplasia (restenosis); drug-coated balloons deliver antiproliferative drug (paclitaxel) to reduce restenosis.
- **Stents**: self-expanding (nitinol — peripheral vessels, carotid, iliac) vs balloon-expandable (stainless steel/cobalt-chromium — coronary, renal, iliac); drug-eluting stents (DES) release sirolimus/everolimus/paclitaxel → inhibit neointimal hyperplasia → lower restenosis rates vs bare-metal stents (BMS); dual antiplatelet therapy required after coronary DES (aspirin + clopidogrel for 6–12 months).
- **Venous stenting**: iliac vein compression (May-Thurner syndrome), SVC syndrome, Budd-Chiari, dialysis access stenosis; stents for venous lesions have lower patency than arterial (no muscle pump, lower flow).

**Embolization**:
- **Mechanical embolization**: coils (platinum — peripheral/permanent), plugs (Amplatzer — large vessels), particles (PVA, tris-acryl gelatin microspheres — distal/terminal), liquid embolics (n-BCA glue, Onyx — AVMs, fistulas).
- **Transarterial embolization (TAE)**: proximal occlusion — gelfoam, coils; used for trauma hemorrhage (splenic artery embolization grade III–IV injuries), GI bleeding, postpartum hemorrhage.
- **Transarterial chemoembolization (TACE)**: chemotherapy (doxorubicin, cisplatin) + embolic agent delivered via hepatic artery catheter → high local drug concentration + ischemia; for HCC (BCLC intermediate stage); drug-eluting beads (DEB-TACE — beads loaded with doxorubicin) provide sustained release.
- **Y-90 radioembolization**: yttrium-90 glass or resin microspheres deliver internal radiation (β⁻ emitter, 2.67 MeV mean energy, 64-hour half-life) directly to tumor via hepatic artery; for unresectable HCC, metastatic neuroendocrine tumors, colorectal liver metastases; requires pretreatment ⁹⁹ᵐTc-MAA scan to calculate lung shunt fraction (<20% required — else radiation pneumonitis risk); segmental vs lobar vs whole-liver approaches.
- **Uterine artery embolization (UAE)**: for symptomatic fibroids; bilateral uterine artery embolization with particles ± coils; preserves uterus; ~80–90% symptom improvement.
- **Prostatic artery embolization (PAE)**: for BPH; bilateral internal iliac artery branches → prostatic arteries.
- **AVM/AVF embolization**: liquid embolics (n-BCA, Onyx) for cerebral/spinal AVMs; particle/coils for peripheral AVFs.

**Thrombolysis and thrombectomy**:
- **Catheter-directed thrombolysis (CDT)**: infusion of alteplase (tPA) or reteplase directly into thrombus via catheter — for acute limb ischemia (<14 days), massive PE, mesenteric thrombosis; complications: bleeding (intracranial hemorrhage ~1–2%, major bleeding ~10–15%).
- **Mechanical thrombectomy**: aspiration (Penumbra Indigo, AngioVac), stent retrievers, rotational devices (AngioJet, AngioVac) — for PE, limb ischemia, dialysis access thrombosis; faster than lytic infusion, lower bleeding risk.
- **Pharmacomechanical thrombolysis**: combine low-dose lytic + mechanical fragmentation — reduces lytic dose and bleeding risk.

**TIPS (transjugular intrahepatic portosystemic shunt)**:
- Catheter from right internal jugular vein → hepatic vein → portal vein puncture under ultrasound/fluoroscopy → tract dilated → covered stent placed connecting portal to hepatic vein → decompresses portal system.
- Indications: refractory variceal bleeding, refractory ascites, Budd-Chiari, hepatic hydrothorax, hepatorenal syndrome bridge to transplant.
- Complications: encephalopathy (shunted blood bypasses liver detoxification — ~25–35%), shunt thrombosis/stenosis (~20–30% at 1 year — requires surveillance ultrasound), infection, hemoperitoneum (tract bleeding).

#### 29.4 Ablation modalities

Thermal and non-thermal ablation destroys tumor cells while sparing adjacent normal tissue.

**Radiofrequency ablation (RFA)**: alternating current (375–500 kHz) through electrode → ionic friction → heat (60–100°C) → protein denaturation, coagulative necrosis; for HCC (small lesions <3 cm), renal cell carcinoma, lung metastases, bone metastases; limitations: heat sink (adjacent vessels cool tissue), char (high impedance limits energy deposition), slow heating.

**Microwave ablation (MWA)**: 915 MHz or 2.45 GHz electromagnetic waves → dielectric heating (water molecule rotation) → faster, higher temperatures (100–150°C), larger ablation zones, less heat sink effect than RFA; for liver (HCC, metastases), lung, kidney, bone; fewer sessions than RFA.

**Cryoablation**: argon gas expansion → rapid freezing (-40 to -100°C) → ice crystal formation → cell death; advantages: visible ice ball on imaging (monitor ablation zone), preserves collagenous structures (no heat damage to vessels/nerve); for renal tumors (especially central/hilar — preserves function), prostate, lung; disadvantages: slow (freeze-thaw cycles), cold injury to adjacent structures (skin, nerve), hemorrhage risk (thaw phase).

**Irreversible electroporation (IRE/NanoKnife)**: high-voltage electrical pulses → permanent nanopores in cell membranes → cell death without thermal damage; preserves collagenous structures (vessels, bile ducts, ureters) → unique advantage for tumors near critical structures (pancreatic head near portal vein/bile duct, prostate near rectum, liver near gallbladder); limitations: cardiac arrhythmia risk (synchronize with cardiac cycle), limited ablation zone.

**Ablation principles**:
- **Ablation margin**: goal is 5–10 mm margin beyond tumor → complete necrosis; inadequate margin → local recurrence (most common failure mode).
- **Imaging guidance**: CT (most common for lung/liver/bone), ultrasound (real-time, liver/kidney), MRI (prostate — MR-guided focal therapy emerging).
- **Response assessment**: no enhancement on post-ablation imaging (CT/MRI) = complete ablation; peripheral nodular enhancement = residual/recurrent tumor.

#### 29.5 Vertebral augmentation

**Vertebroplasty**: percutaneous injection of bone cement (polymethylmethacrylate — PMMA) into fractured vertebral body → mechanical stabilization → pain relief; for osteoporotic compression fractures, vertebral hemangioma, metastasis.

**Kyphoplasty**: balloon tamp creates cavity → cement injected under lower pressure → restores vertebral height (partial) → less risk of cement leakage than vertebroplasty.

**Complications**: cement leakage (~30–70% — mostly asymptomatic; epidural leakage → spinal cord compression — rare but serious; pulmonary embolism if cement enters venous plexus — rare); adjacent-level fracture (stiffened vertebra transfers load to neighbors); infection (rare).

#### 29.6 Vascular access and catheter placement

- **Central venous catheter (CVC)**: tunneled ( Hickman, Groshong — long-term chemo/dialysis) vs non-tunneled (short-term ICU); ultrasound-guided internal jugular or subclavian; complications: pneumothorax, arterial puncture, catheter malposition, infection (CLABSI), thrombosis.
- **Peripherally inserted central catheter (PICC)**: inserted in arm vein → tip at SVC/right atrium; ultrasound-guided; for intermediate-term access (weeks–months); lower pneumothorax risk than CVC.
- **Arteriovenous fistula/graft (AVF/AVG)**: surgical or image-guided creation for hemodialysis; AVF (native fistula — radiocephalic, brachiocephalic) preferred over AVG (graft — PTFE); preoperative vein mapping (duplex ultrasound) and postoperative surveillance (flow volumes, resistive indices) maximize patency; stenosis at anastomosis or outflow vein → angioplasty/stenting.
- **IVC filters**: percutaneous placement for patients with contraindication to anticoagulation and high PE risk (recent DVT/PE, trauma, surgery); retrievable filters (Option, Gunther) should be removed when no longer needed (FDA recommends removal within 29–54 days); complications: migration, tilting, perforation, IVC thrombosis, filter fracture.
- **Port-a-cath**: subcutaneous port + catheter to central vein → long-term chemo/TPN access; entirely subcutaneous (no external catheter → lower infection risk); accessed per treatment with Huber needle.

#### 29.7 Interventional radiology in specific clinical scenarios

**GI bleeding**:
- **Upper GI bleeding**: endoscopy first; if endoscopy fails or contraindicated → angiography with embolization (coils, gelfoam, thrombin); brisk bleeding may not show on angiography if intermittent — CT angiography first to localize; embolization success ~85–90% for active bleeding; rebleeding rate ~10–20%.
- **Lower GI bleeding**: colonoscopy first (if stable); CT angiography for localization; angiography + embolization for active bleeding; provocative angiography (vasodilator infusion) for intermittent bleeding; surgery for massive uncontrollable bleeding.
- **Obscure GI bleeding**: capsule endoscopy → double-balloon enteroscopy → angiography/embolization or intraoperative enteroscopy; nuclear medicine bleeding scan (⁹⁹ᵐTc-RBC) for intermittent bleeding.

**Trauma hemorrhage**:
- **Splenic artery embolization**: grade III–IV splenic injuries (AAST classification — subcapsular hematoma, laceration depth, vascular injury); proximal embolization (main splenic artery — preserves collateral flow via short gastric arteries) vs distal embolization (branch — for focal injuries); success ~90%; splenic salvage vs splenectomy.
- **Pelvic hemorrhage**: bilateral internal iliac artery embolization or selective embolization of bleeding branches (obturator, internal pudendal); packing + external fixation for mechanical stabilization; angioembolization for hemodynamically stable patients; unstable → external fixation + angioembolization or preperitoneal packing.
- **Renal trauma**: superselective embolization for active extravasation (segmental artery); nephron-sparing vs nephrectomy; AAST grading guides management (grade I–III → nonoperative; grade IV–V → consider intervention).
- **Liver trauma**: angioembolization for active extravasation or pseudoaneurysm; Pringle maneuver (surgical) vs endovascular control; damage control surgery + angioembolization for massive hemorrhage.

**Oncology interventions**:
- **Portal vein embolization (PVE)**: before major hepatectomy — embolize portal vein branches supplying the future resected lobe → contralateral lobe hypertrophy → increases future liver remnant volume → enables resection in patients with inadequate remnant; success ~90%; complications: post-embolization syndrome (fever, pain, nausea — expected), portal vein thrombosis, non-target embolization.
- **Radioembolization planning**: ⁹⁹ᵐTc-MAA scan (simulation) → measures lung shunt fraction (LSF), identifies extrahepatic deposition (gallbladder, GI tract — must be corrected before therapy); partition model or MIRD dosimetry calculates therapeutic dose; whole-liver vs lobar vs segmental approach.
- **Chemoembolization protocols**: DEB-TACE (drug-eluting beads — doxorubicin loaded), conventional TACE (lipiodol + chemotherapy mixture), bland embolization (no chemotherapy — for bleeding); dosing by tumor burden and liver function (Child-Pugh class).
- **Ablation for oligometastatic disease**: lung metastases (percutaneous RFA/MWA — for ≤3 cm lesions, peripheral location), liver metastases (MWA/RFA — for colorectal, breast, neuroendocrine), bone metastases (RFA/MWA/cryo for painful lesions — palliative pain relief), adrenal metastases (cryoablation — preserves function).

**Vascular interventions**:
- **Dialysis access salvage**: angioplasty/stenting for stenosis at arteriovenous anastomosis, outflow vein, or central veins; thrombectomy for graft thrombosis; stent-graft for pseudoaneurysm; preemptive angioplasty for hemodynamically significant stenosis before thrombosis.
- **May-Thurner syndrome**: left common iliac vein compression by right common iliac artery against lumbar spine → chronic venous hypertension, left leg swelling, DVT risk; diagnosis: intravascular ultrasound (IVUS) or venography with provocative positioning; treatment: iliac vein stenting (self-expanding stent) → excellent long-term patency.
- **Nutcracker syndrome**: left renal vein compression between aorta and superior mesenteric artery → left flank pain, hematuria, varicocele; diagnosis: CT/MR venography, renocaval pressure gradient; treatment: stenting, renal vein transposition, or nephrectomy (rarely needed).
- **Thoracic outlet syndrome**: vascular compression (subclavian artery/vein) by cervical rib or scalene muscle → arm claudication, effort thrombosis (Paget-Schroetter); diagnosis: positional angiography/venography; treatment: thrombolysis + surgical decompression (first rib resection, scalenectomy).

**Genitourinary interventions**:
- **Prostatic artery embolization (PAE)**: bilateral prostatic artery embolization with 100–300 micron particles; for BPH; preserves sexual function better than TURP; ~70–80% IPSS improvement at 1 year.
- **Renal angiomyolipoma embolization**: selective embolization of AML >4 cm (hemorrhage risk) — preserves kidney function; complication: post-embolization syndrome (pain, fever — expected); recurrence possible.
- **Varicocele embolization**: coil embolization of incompetent gonadal vein → infertility treatment, pain relief; success ~85–90%.

**Hepatobiliary interventions**:
- **Biliary drainage**: percutaneous transhepatic cholangiography (PTC) with drainage catheter — for obstructive jaundice, cholangitis, preoperative biliary decompression; internal-external drainage (allows contrast injection) vs external-only (simpler); complication: sepsis (biliary obstruction is infected — antibiotics + drainage), bleeding, bile leak.
- **Cholecystectomy**: percutaneous cholecystostomy (as above) or percutaneous cholecystectomy (emerging — cholecystostomy tract → electrocautery/laparoscopic instruments → fundus-down or top-down technique).

#### 29.8 IR procedure outcomes, complications and post-procedure management

**Technical success** (procedure completed as intended): biopsy ~95–98%, abscess drainage ~90–95%, angioplasty ~95%, embolization ~90–95%, TIPS ~95% technical (clinical success ~80%), ablation ~95% technical (local recurrence depends on tumor biology and margin).

**Clinical success** (symptom relief/imaging response): varies by indication — abscess drainage ~80–90%, TIPS variceal bleeding control ~85%, UFE symptom improvement ~80–90%, ablation complete response ~70–90% (size-dependent).

**Major complications** (require intervention): hemorrhage requiring transfusion (~1–5% for most procedures), organ injury (bowel, lung, kidney — <1%), sepsis (~1–3% for abscess drainage, higher for biliary), pulmonary embolism (~1–2% for embolization), contrast reaction (~0.1–1%), access site complications (pseudoaneurysm, AV fistula — <1%), radiation injury (deterministic skin dose >2 Gy — rare but serious for complex procedures).

**Post-procedure management**:
- **Bed rest**: 2–4 hours post-procedure (longer for anticoagulated patients or large-bore access); monitor access site for hematoma.
- **Vitals**: q15min ×4, q30min ×4, q1h ×4 — detect delayed hemorrhage.
- **Lab monitoring**: CBC (hemoglobin drop), creatinine (contrast nephropathy), coagulation if anticoagulated.
- **Imaging follow-up**: CT/MRI at 1–3 months post-ablation (assess ablation zone), 6–12 months post-TACE (LIRADS response assessment — LI-RADS treatment response categories: complete response, partial response, stable disease, progressive disease), ultrasound surveillance for endoleak/in-stent restenosis.
- **Antibiotics**: peri-procedure prophylaxis for abscess drainage (continue therapeutic course), biliary drainage (biliary obstruction is infected — continue antibiotics), TACE (post-embolization syndrome prevention).
- **Pain management**: post-embolization syndrome (fever, pain, nausea — expected for 3–7 days — treat symptomatically), post-ablation pain (usually resolves in days).

**Radiation dose management in IR**: complex procedures (TACE, TIPS, neuroembolization, EVAR) deliver significant dose — air kerma 2–10 Gy, DAP 100–500 Gy·cm²; strategies: pulsed fluoroscopy (reduces dose ~50%), last-image-hold, collimation, low frame rate, distance from patient, protective equipment (lead apron, thyroid shield, lead glasses — reduce scatter dose to operator ~90%), and dose monitoring (real-time air kerma display).

---

### 30 Nuclear medicine therapy and theranostics: radiopharmaceuticals, dosimetry and emerging targets

#### 30.1 The theranostic paradigm

**Theranostics** (therapy + diagnostics) pairs a diagnostic imaging agent with a therapeutic agent targeting the same molecular pathway — "see what you treat, treat what you see." The paradigm was pioneered with ¹³¹I-therapy for thyroid cancer: diagnostic ¹²³I/¹³¹I scans identify iodine-avid metastases, then therapeutic ¹³¹I delivers ablative doses to the same tissue.

**Modern theranostics** use paired diagnostic/therapeutic radiopharmaceuticals:
- **DOTATATE/DOTATOC**: diagnostic ⁶⁸Ga-DOTATATE (PET) + therapeutic ¹⁷⁷Lu-DOTATATE — for neuroendocrine tumors expressing somatostatin receptor subtype 2 (SSTR2); NETTER-1 trial showed Lu-177 DOTATATE improved progression-free survival vs high-dose octreotide in mid-gut NETs.
- **PSMA**: diagnostic ⁶⁸Ga-PSMA-11 / ¹⁸F-PSMA-1007 (PET) + therapeutic ¹⁷⁷Lu-PSMA-617 — for metastatic castration-resistant prostate cancer expressing prostate-specific membrane antigen; VISION trial showed improved overall survival vs standard care in PSMA-positive mCRPC.
- **FAPI**: fibroblast activation protein inhibitors — diagnostic ⁶⁸Ga-FAPI-04 (PET) for fibrosis/inflammation imaging (tumor stroma, cardiac fibrosis, liver fibrosis); therapeutic ¹⁷⁷Lu-FAPI-46 in trials for pancreatic cancer, glioblastoma.
- **HER2/EGFR/DLL3**: emerging targets with paired diagnostic/therapeutic agents for breast cancer, lung cancer, glioblastoma.

#### 30.2 Radioactive iodine therapy (¹³¹I)

**Mechanism**: ¹³¹I (half-life 8.02 days) emits β⁻ particles (mean 191 keV, max 606 keV — range ~2 mm in tissue) and γ photons (364 keV — 81% abundance, enables imaging); thyroid follicular cells actively transport iodide via the sodium-iodide symporter (NIS) → ¹³¹I concentrates in thyroid tissue.

**Clinical uses**:
- **Thyroid cancer ablation**: post-thyroidectomy remnant ablation + adjuvant therapy for differentiated thyroid cancer (papillary, follicular, Hurthle cell); dose: 30–200 mCi depending on risk stratification (ATA guidelines); rhTSH stimulation (recombinant TSH injection) or thyroid hormone withdrawal (low-iodine diet + levothyroxine withdrawal → TSH >30 mIU/L) to maximize uptake.
- **Hyperthyroidism**: definitive treatment for Graves' disease, toxic nodular goiter — 5–15 mCi destroys overactive thyroid tissue; hypothyroidism is expected outcome.
- **Thyroid storm**: adjunctive therapy with Lugol's iodine + methimazole + propranolol.

**Safety**: radiation precautions for 3–7 days (avoid close contact with children/pregnant women); salivary gland damage (sialadenitis — lemon drops, hydration, amifostine protection); lacrimal gland damage; second primary malignancy risk (low — dose-dependent, ~0.5–1% at high cumulative doses).

#### 30.3 Lutetium-177 peptide therapy (¹⁷⁷Lu)

**¹⁷⁷Lu** (half-life 6.7 days): β⁻ emitter (mean 133 keV, max 498 keV — range ~2 mm) + γ photons (208 keV — 11%, 113 keV — 6.6% — enables SPECT imaging); chelated to DOTATATE or PSMA-617 via DOTA (1,4,7,10-tetraazacyclododecane-1,4,7,10-tetraacetic acid).

**DOTATATE therapy** (NETs): 7.4 GBq (200 mCi) every 8 weeks ×4 cycles; response rates ~30–40% (partial response), disease control ~80%; side effects: myelosuppression (platelets most affected — monitor CBC before each cycle), nephrotoxicity (kidney dose ~0.5–1 Gy/GBq — usually tolerable; amino acid infusion reduces renal uptake), xerostomia.

**PSMA-617 therapy** (prostate cancer): 7.4 GBq every 6 weeks ×6 cycles; PSA response ~50–60% (≥50% decline), objective response ~30%; side effects: xerostomia (salivary glands express PSMA), myelosuppression, renal toxicity (usually mild); selection requires PSMA-PET positivity (PSMA-avid disease on ⁶⁸Ga-PSMA PET).

**Dosimetry** (see §30.6): organ-level absorbed dose estimation guides therapy safety; kidney and bone marrow are dose-limiting organs.

#### 30.4 Alpha-particle therapy and high-LET radionuclides

**Alpha emitters** deliver high-energy α particles (⁴He nuclei — charge +2, mass 4 amu) with extremely short range (~50–100 μm — 2–10 cell diameters) but massive linear energy transfer (LET ~100 keV/μm vs ~0.3 keV/μm for β) → clustered DNA damage → high cell kill with minimal collateral damage.

**Actinium-225 (²²⁵Ac)**: half-life 10 days; decays through 4 α emissions (²²⁵Ac → ²²¹Fr → ²¹⁷At → ²¹³Bi → ²⁰⁹Tl); used in ²²⁵Ac-PSMA-617 (prostate cancer) and ²²⁵Ac-DOTATATE (NETs); early trials show responses in Lu-177-refractory disease; challenges: daughter radionuclide redistribution (²¹³Bi may escape tumor → kidney toxicity), production scarcity (only 2–3 global sources).

**Radium-223 (²²³Ra)**: α emitter (half-life 11.4 days); calcium mimetic → targets bone metastases in prostate cancer; ALSYMPCA trial showed improved overall survival and delayed skeletal events in castration-resistant prostate cancer with bone-only metastases; mechanism: α irradiation of bone surface → tumor kill in bone microenvironment.

**Yttrium-90 microspheres** (see §29.3): β⁻ emitter with longer range (~11 mm max — actually tissue range ~2.5 mm mean) for liver-directed therapy; segmental/lobar approach concentrates dose in tumor while sparing normal liver (hepatic artery → tumor neovasculature preferentially supplies tumor).

**Astatine-211 (²¹¹At)**: α emitter (half-life 7.2 hours); used in ²¹¹At-MABG for neuroblastoma; challenges: short half-life (requires on-site cyclotron production), chemical complexity.

#### 30.5 External beam radionuclide therapy

**131I-rituximab** (Zevalin): ⁹⁰Y- or ¹³¹I-labeled anti-CD20 antibody → targets CD20-expressing B-cell lymphoma; delivers targeted radiation to tumor cells while antibody targets antigen → combined immunologic + radiobiologic effect; for relapsed/refractory follicular lymphoma.

**131I-tositumomab** (Bexxar): anti-CD20 antibody + ¹³¹I → similar concept for NHL; withdrawn from market due to production complexity but concept remains relevant.

**131I-anti-tenascin antibody (81C6)**: glioblastoma — targets tenascin-C in tumor extracellular matrix → delivers radiation across blood-brain barrier (antibody penetrates where free radionuclide cannot).

**131I-edotreotide** (⁹⁰Y/¹³¹I-edotreotide): somatostatin receptor-targeted → neuroendocrine tumors (investigational).

#### 30.6 Dosimetry: the MIRD formalism

**MIRD (Medical Internal Radiation Dose) formalism**: calculates absorbed dose to organs from radiopharmaceutical uptake — the framework for personalized dosimetry in nuclear medicine therapy.

**Basic equation**: D(rk ← rh) = Ã(h) × S(rk ← rh), where:
- **Ã(h)** = cumulated activity in source organ h — total number of decays in h over time (integral of activity over time, Ã = ∫A(t)dt); depends on administered activity, biodistribution, and effective half-life (physical decay + biological clearance).
- **S(rk ← rh)** = S-value — absorbed dose to target region rk per unit cumulated activity in source region h — depends on radionuclide emission spectrum and geometry (energy emitted per decay × absorbed fraction / target mass).

**Practical dosimetry workflow**:
1. **Imaging**: sequential SPECT/CT or PET/CT scans at multiple time points (e.g., 1h, 24h, 48h, 96h, 168h post-therapy) → time-activity curves for each organ.
2. **Biodistribution**: measure activity in source organs (kidneys, liver, spleen, tumor lesions) at each time point → fit exponential curve → integrate → Ã(h).
3. **Dose calculation**: multiply Ã(h) by S-values (from phantom models — OLINDA/EXM software) → absorbed dose per organ (Gy or mGy).
4. **Dose constraints**: kidney dose <23 Gy (5% nephropathy risk), bone marrow <2 Gy (myelosuppression), liver <32 Gy (radiation hepatitis) — these limits guide activity prescription.

**Voxel-based dosimetry**: advanced approach — 3D dose maps co-registered to imaging → identifies hot spots within organs (kidney cortex vs medulla, tumor subregions) → enables voxel-level dose escalation while respecting organ constraints; increasingly used in ¹⁷⁷Lu therapy to maximize tumor dose.

**Dosimetry-driven therapy**: personalize administered activity per patient — patients with rapid renal clearance can receive higher activity; patients with high kidney uptake need lower activity or kidney protection (amino acid infusion, lysine/arginine).

#### 30.7 Emerging radiopharmaceuticals and targets

**⁶⁸Ga/¹⁸F tracers for diagnosis**: beyond FDG — ⁶⁸Ga-DOTATATE (NETs), ⁶⁸Ga-PSMA (prostate), ⁶⁸Ga-FAPI (fibrosis/inflammation), ⁸⁹Zr/⁶⁴Cu-labeled antibodies (immunoPET — longer half-life for slow antibody kinetics), ¹⁸F-FLT (proliferation), ¹⁸F-FMISO (hypoxia), ¹⁸F-NaF (bone turnover), ¹⁸F-FDG dual-tracer protocols.

**Therapeutic alpha/beta emitters in development**: ²¹²Pb/²¹²Bi (generator-produced α), ²²⁷Th/²²³Ra combinations, ¹⁶⁶Ho (holmium-166 — liver radioembolization alternative to Y-90, also used in radiofrequency-like ablation — QuiremSpheres), ¹⁸⁸Re (rhenium-188 — generator-produced β⁻ for pain palliation, prostate brachytherapy).

**Immuno-PET/PET-CT**: ⁸⁹Zr-atezolizumab, ⁸⁹Zr-pembrolizumab — visualize PD-L1 expression in tumors → predict checkpoint inhibitor response; enables patient selection for immunotherapy before treatment.

**Radioligand therapy expansion**: beyond NETs/prostate — ¹⁷⁷Lu/²²⁵Ac-DOTATATE for meningioma (SSTR2+), ¹⁷⁷Lu-PSMA for PSMA+ salivary gland, lung, breast cancers; ¹⁷⁷Lu-DOTATATE for SSTR2+ breast cancer (small trials); ²²⁵Ac-FAPI for pancreatic cancer; ²²⁵Ac-DOTATATE for SSTR2+ glioma.

#### 30.8 Radiopharmaceutical chemistry and production

**Radionuclide production**:
- **Cyclotron-produced**: ¹¹C (half-life 20 min — ¹¹C-choline, ¹¹C-methionine), ¹⁸F (half-life 110 min — FDG, NaF, PSMA-1007), ⁶⁸Ga (half-life 68 min — DOTATATE, PSMA-11, FAPI-04), ¹²³I (half-life 13 hours — thyroid imaging), ¹²⁴I (half-life 4.2 days — dosimetry for ¹³¹I therapy).
- **Generator-produced**: ⁹⁹ᵐTc (from ⁹⁹Mo — half-life 6 hours — MAA for Y-90 planning, MDP bone scan, sestamibi), ⁸²Rb (from ⁸²Sr — half-life 76 seconds — PET MPI), ⁶⁸Ga (from ⁶⁸Ge — half-life 271 days — DOTATATE, PSMA), ¹⁷⁷Lu (from ¹⁷⁶Yb — half-life 6.7 days), ²²³Ra (from ²²⁷Ac — half-life 11.4 days).
- **Reactor-produced**: ¹³¹I (fission of U-235 — half-life 8 days), ⁹⁰Y (from ⁹⁰Sr — half-life 64 hours — Y-90 microspheres), ²²⁵Ac (from ²²⁹Th — extremely scarce — only ~2–3 production sources globally).

**Radiolabeling chemistry**:
- **Chelation**: DOTA (1,4,7,10-tetraazacyclododecane-1,4,7,10-tetraacetic acid) — macrocyclic chelator for ⁶⁸Ga/¹⁷⁷Lu/²²⁵Ac; forms extremely stable complex (kinetic inertness — important for in vivo stability; ⁶⁸Ga-DOTA complexes have dissociation half-life of years); NOTA (1,4,7-triazacyclononane-N,N′,N″-triacetic acid) for ⁶⁸Ga (faster labeling at room temperature); HBED-CC for ⁶⁸Ga-PSMA-11.
- **Covalent conjugation**: ¹⁸F-FDG (fluorodeoxyglucose — ¹⁸F replaces hydroxyl in glucose — trapped by hexokinase as FDG-6-phosphate — cannot be metabolized further); ¹¹C-choline (choline transporter + choline kinase — membrane synthesis marker); ¹¹C-methionine (amino acid transport — tumor protein synthesis).
- **Quality control**: radiochemical purity (>95% required — free ⁶⁸Ga³⁺ or ¹³¹I⁻ indicates failed labeling — must be removed by purification); specific activity (GBq/μmol — higher is better for receptor imaging — avoids receptor saturation); sterility and endotoxin testing for injectable products.

**Stability and pharmacokinetics**:
- **In vivo stability**: chelate stability determines off-target radiation — transchelation (release of free metal ion) causes kidney/liver accumulation; DOTA chelates are highly stable (ideal for therapy); linear chelates (DTPA — older agents) less stable → NSG risk with gadolinium analogues.
- **Biodistribution**: organ uptake determined by pharmacokinetics — DOTATATE: renal clearance (kidneys ~3–5% ID), hepatobiliary excretion (liver ~5–10%), tumor uptake (SSTR2-expressing lesions); PSMA-617: renal clearance (kidneys ~10–20% ID — dose-limiting), salivary glands (~5% — xerostomia), lacrimal glands, small intestine.
- **Effective half-life**: combination of physical half-life (radioactive decay) and biological half-life (clearance) — T_eff = T_phys × T_biol / (T_phys + T_biol); determines cumulated activity Ã for dosimetry.

#### 30.9 Clinical implementation: patient selection, administration and follow-up

**Patient selection for radioligand therapy**:
- **SSTR2 expression**: ⁶⁸Ga-DOTATATE PET — tumor uptake greater than liver (Krenning score 3–4) → candidate for ¹⁷⁷Lu-DOTATATE; high tumor burden with adequate organ function (kidney GFR >40 mL/min, platelets >75,000, hemoglobin >8 g/dL).
- **PSMA expression**: ⁶⁸Ga-PSMA-11/¹⁸F-PSMA-1007 PET — PSMA-avid disease (lesions visible on PET); mCRPC progressing after androgen receptor pathway inhibitor (ARPI) and taxane chemotherapy; adequate organ function.
- **Performance status**: ECOG 0–2 (good functional status required — therapy is well-tolerated but requires multiple clinic visits).
- **Life expectancy**: >6 months (therapy benefit requires time to manifest).

**Pre-therapy workup**: baseline labs (CBC, creatinine, liver function), baseline imaging (diagnostic PET to confirm target expression, CT for anatomic extent), dosimetry scan (¹¹¹In/⁹⁰Y-DOTATATE or ¹⁷⁷Lu-DOTATATE low-dose scan — predicts kidney dose), ECG (QTc — some therapies affect cardiac repolarization).

**Administration**: intravenous infusion over 30–60 minutes; amino acid infusion (lysine + arginine — 25 g lysine + 25 g arginine in 1 L normal saline over 4 hours — reduces renal uptake of DOTATATE/PSMA by competing for proximal tubular reabsorption → reduces kidney dose ~50%); antiemetics (ondansetron) for nausea; hydration (2–3 L oral/IV).

**Radiation safety**: patient is radioactive for days (¹⁷⁷Lu half-life 6.7 days — most activity clears in 2 weeks; ¹³¹I half-life 8 days — precautions 3–7 days); minimize contact with children/pregnant women (~3 days for Lu-177, ~5–7 days for I-131); urine is radioactive (flush twice, wash hands); no special precautions needed for most family members after initial period.

**Follow-up imaging**: response assessment at 3 months post-therapy — ⁶⁸Ga-DOTATATE/PSMA PET (metabolic response — decreased uptake), CT/MRI (anatomic response — RECIST 1.1), tumor markers (chromogranin A for NETs, PSA for prostate cancer); retreatment criteria: response then progression (re-treatment with same therapy if prior response); cumulative activity limits (kidney dose <23–27 Gy lifetime).

**Toxicity monitoring**: CBC before each cycle (myelosuppression — platelets nadir ~3–4 weeks post-therapy); creatinine/GFR (nephrotoxicity — cumulative dose); xerostomia (salivary gland damage — PSMA therapy); liver function (hepatotoxicity — rare); secondary malignancy risk (low — theoretical, dose-dependent).

---

### 31 Synthesis: radiation biology, interventional practice and theranostics

Part 005 has extended the domain from imaging physics and clinical interpretation into three deeper arenas:

- **Radiation biology at the cellular level**: direct vs indirect damage mechanisms, DNA damage response and repair pathways (NHEJ, HR, BER, NER), the linear-quadratic model and α/β ratios, tissue-specific radiosensitivity (Bergonié–Tribbodeau law), acute vs late tissue reactions (fibrosis, secondary malignancy, cardiovascular disease, neurocognitive effects), bystander/genomic instability/abscopal effects, and dose-response models (LNT vs threshold, BEIR VII risk estimates).
- **Interventional radiology procedure detail**: image-guided biopsy (FNA vs CNB vs vacuum-assisted, adequacy criteria, complications), drainage procedures (abscess, thoracentesis, paracentesis, cholecystostomy, nephrostomy), vascular interventions (angioplasty/stenting, embolization — TAE/TACE/Y-90/UAE/PAE, thrombolysis/thrombectomy, TIPS), ablation modalities (RFA, MWA, cryoablation, IRE — mechanism, margin requirements, imaging guidance), vertebral augmentation (vertebroplasty/kyphoplasty), and vascular access (CVC, PICC, AVF/AVG, IVC filters, port-a-cath).
- **Nuclear medicine therapy and theranostics**: the theranostic paradigm (diagnostic/therapeutic radiopharmaceutical pairs), ¹³¹I thyroid therapy, ¹⁷⁷Lu-DOTATATE/PSMA-617 peptide therapy, alpha-particle therapy (²²⁵Ac, ²²³Ra, ²¹¹At), external beam radionuclide therapy (¹³¹I/⁹⁰Y-labeled antibodies), MIRD dosimetry formalism (time-activity curves, S-values, organ dose constraints), voxel-based dosimetry, and emerging radiopharmaceuticals (⁸⁹Zr immuno-PET, ¹⁶⁶Ho, ¹⁸⁸Re, expanded theranostic targets).

These chapters connect the physics of Parts 003–004 to the biological consequences of radiation exposure, the procedural mechanics of minimally invasive therapy, and the emerging paradigm of molecularly targeted radiopharmaceutical therapy — completing the therapeutic dimension of the imaging domain.

*Part 005 complete (~7,000 words): radiation biology at the cellular level (DNA damage/repair, LQ model, tissue radiosensitivity, late effects, abscopal effect, BEIR VII risk), interventional radiology procedure detail (biopsy adequacy, drainage, angioplasty/stenting, embolization, ablation modalities, vertebroplasty, vascular access), and nuclear medicine therapy/theranostics (¹³¹I, ¹⁷⁷Lu-DOTATATE/PSMA, alpha emitters, MIRD dosimetry, emerging targets).*
