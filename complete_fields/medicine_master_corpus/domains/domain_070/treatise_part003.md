---
title: "DOMAIN 70 — PHARMACEUTICAL SCIENCES AND DRUG DELIVERY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_070/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
department: "XIV — Pharmacology and Therapeutics"
domain: 70 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 003"
blueprint_reference: "`blueprint/department_14_pharmacology.md` (Domain 70 scope)"
prerequisites: "Domain 70 Parts 001–002; Domains 66–69; Domains 16–20; chemistry, biology, engineering, statistics, regulatory science and quality management."
---
# DOMAIN 70 — PHARMACEUTICAL SCIENCES AND DRUG DELIVERY

## Treatise on the Science of Turning Drugs into Medicines and Delivering Them Safely to Patients

**Department:** XIV — Pharmacology and Therapeutics
**Domain:** 70 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 003
**Blueprint reference:** `blueprint/department_14_pharmacology.md` (Domain 70 scope)
**Prerequisites:** Domain 70 Parts 001–002; Domains 66–69; Domains 16–20; chemistry, biology, engineering, statistics, regulatory science and quality management.

---

## TREATISE — PART 003: DELIVERY MECHANISMS DEEP-DIVE — RELEASE SCIENCE, EXCIPIENTS, POLYMERS, PEGYLATION AND CARRIER SYSTEMS

### 19. RELEASE SCIENCE AND DOSAGE-FORM DESIGN

#### 19.1 From dose to release: the formulation problem in one sentence

A drug substance is a chemical or biological entity with pharmacological activity but almost never a medicine. The medicine is a dosage form — a designed object with defined geometry, composition, microstructure, packaging and instructions for use — that converts the drug substance into a predictable exposure in a specific patient at a specific site. Release science is the branch of pharmaceutical sciences that asks: once the dosage form is administered, how does the drug leave the form, reach the site of action, and at what rate? The answer couples the physical chemistry of the dosage form to the physiology of the absorption barrier, and both halves must be engineered together.

#### 19.2 Dissolution and its models

Dissolution is the process by which a solid drug particle enters solution. It governs oral bioavailability for BCS class II and IV compounds, is a release-limiting step in many controlled-release systems, and is a release-specification test for tablets and capsules. The foundational model is the Noyes–Whitney equation:

*dM/dt = (D·A/h)·(Cs − Cb)*

where the dissolution rate equals the diffusion coefficient D times the surface area A divided by the thickness h of the stagnant diffusion layer, multiplied by the concentration gradient between the saturation solubility Cs and the bulk concentration Cb. The equation explains why micronization, salt formation, amorphous dispersions and surfactant wetting improve dissolution: they raise A or Cs or reduce h. It also explains why dissolution slows as the bulk concentration approaches saturation — a self-limiting behavior that underlies both dissolution-rate-limited absorption and the design of sustained-release matrices.

Two phenomenological models dominate controlled-release description. The **Higuchi equation**, *Mt/M∞ = k·t^0.5*, describes drug release from a planar matrix by Fickian diffusion: drug dissolved at the surface diffuses out while the diffusion front recedes. The square-root-of-time profile is characteristic of matrix tablets and many hydrogels. The **Korsmeyer–Peppas power law**, *Mt/M∞ = k·t^n*, generalizes this: n ≈ 0.5 indicates Fickian diffusion, n ≈ 1.0 indicates Case-II (zero-order, erosion- or swelling-controlled) release, and intermediate values indicate anomalous transport combining diffusion and polymer relaxation. For cylindrical geometry the thresholds shift slightly; for spherical systems the interpretation is again geometry-dependent. These models are not merely descriptive — they diagnose the dominant mechanism, which determines which formulation variables (polymer viscosity, porosity, coating thickness, particle size) will control release.

#### 19.3 Absorption mechanisms

Once dissolved, drug must cross biological membranes. The principal mechanisms are:

- **Passive transcellular diffusion** through the lipid bilayer, favored by lipophilicity, small size and unionized form. Most small-molecule oral drugs use this route; the pH-partition hypothesis (absorption depends on the unionized fraction at each GI pH) explains why weak bases absorb in the stomach and duodenum while weak acids absorb more distally.
- **Paracellular transport** through tight-junction spaces, relevant for small polar molecules and especially for peptides and some nanoparticles; tight junctions restrict this to molecules below roughly 500–1000 Da in most epithelia.
- **Carrier-mediated transport** — saturable uptake and efflux transporters (PEPT1 for peptides, OATP family for anions, nucleoside transporters) that can enhance or, for efflux pumps like P-glycoprotein, reduce absorption.
- **Endocytosis** — receptor-mediated, adsorptive and fluid-phase uptake of macromolecules, nanoparticles and some peptides; this is the dominant route for insulin across nasal or oral mucosa experimentally, for nanoparticle uptake by enterocytes and macrophages, and for antibody fragment or ADC internalization at tumor cells.
- **Active secretion and efflux** — transporters that move drug back into the lumen or into bile; P-gp in the gut wall is the canonical example and explains food–drug and drug–drug interactions.

Absorption is not a single event. Drugs may be absorbed in the stomach, small intestine, colon, buccal cavity, nasal mucosa, lung alveoli, skin or ocular surfaces; each site has different area, pH, transit time, enzyme content and tight-junction integrity. Site selection is itself a formulation decision.

#### 19.4 Bioavailability: the composite measure

Absolute bioavailability F is the fraction of an administered dose reaching systemic circulation unchanged. For oral dosing it factorizes approximately as **F = Fa · Fg · Fh** — the fraction absorbed across the enterocyte apical membrane, the fraction escaping gut-wall metabolism, and the fraction escaping hepatic first-pass metabolism. A drug may dissolve perfectly yet achieve low F because of presystemic metabolism; conversely, a highly permeable drug may be limited by dissolution. This factorization is why formulation strategies differ: BCS class I drugs (high solubility, high permeability) are usually formulation-insensitive; class II (low solubility, high permeability) demand dissolution enhancement; class III (high solubility, low permeability) demand permeation enhancement or transporter exploitation; class IV demands both.

Relative bioavailability — the AUC of a test product divided by that of a reference — is the regulatory metric for generics and is measured under standardized fasting or fed conditions. The fed/fasted distinction matters because gastric emptying, bile secretion, pH and food interactions can shift F substantially; some drugs are deliberately labeled to be taken with food (e.g., certain HIV protease inhibitors, fatty-meal-dependent absorption) to exploit bile-mediated solubilization.

#### 19.5 Worked example: reading a release profile

Suppose a matrix tablet shows 25% drug released at 1 h, 50% at 4 h and 75% at 9 h. A log–log plot of Mt/M∞ versus t gives slope n ≈ 0.5, indicating Fickian diffusion from a planar matrix. The formulation scientist can then predict that increasing the polymer fraction or reducing tablet porosity will slow release proportionally, that reducing drug particle size will accelerate early release (more surface area for dissolution at the matrix surface), and that a thicker hydrophobic coating would shift the mechanism toward membrane-controlled zero-order release. Conversely, if the same tablet showed n ≈ 0.9, release would be erosion/swelling-controlled, and the controlling variables would be polymer molecular weight and cross-link density rather than porosity. This mechanistic diagnosis — diffusion versus erosion versus membrane — is what separates rational formulation design from trial-and-error.

A second worked example illustrates Noyes–Whitney: a poorly soluble drug (Cs = 10 µg/mL) in a tablet has bulk concentration Cb ≈ 0 in the diffusion layer at early times, giving maximum gradient Cs − Cb = 10 µg/mL. If the effective diffusion-layer thickness h is 30 µm and D ≈ 7×10⁻⁶ cm²/s, the initial dissolution rate per unit area is roughly D·Cs/h ≈ (7×10⁻⁶ cm²/s)(10 µg/mL)/(0.003 cm) — on the order of tens of micrograms per cm² per second. Micronizing the drug to increase A fivefold raises the rate fivefold; converting it to a salt that doubles Cs doubles the rate; adding a surfactant that lowers h or increases wetting improves it further. These multiplicative levers are why solubility-enhancement strategies are combined rather than chosen singly.

#### 19.6 Dosage-form design: matching mechanism to need

Dosage-form design begins with a Quality Target Product Profile (QTPP): the clinical performance the product must deliver — onset time, duration, site of action, patient population, route constraints. Release mechanism selection follows from the drug's properties and the desired profile:

- **Immediate release** suits drugs needing rapid onset (analgesics, rescue medications) or those with wide therapeutic windows; tablet disintegration and rapid dissolution are engineered through disintegrants and particle-size control.
- **Delayed release** (enteric coatings) protects acid-labile drugs or prevents gastric irritation; the coating dissolves only at intestinal pH.
- **Sustained/extended release** flattens peaks and extends duration to reduce dosing frequency, smooth adverse effects or maintain concentrations; mechanisms include matrix diffusion, reservoir membranes, osmotic pumps and multiparticulate systems.
- **Targeted/local release** implants, depots and inhaled or intravitreal systems concentrate drug at the site and minimize systemic exposure.
- **Pulsatile or chronopharmacologic release** matches circadian rhythms (e.g., morning hypertension dosing).

The design space is constrained by manufacturability, stability, patient acceptability (swallowability, taste, dosing frequency) and analytical control. A beautiful release mechanism that cannot be made reproducibly at scale is not a dosage form; it is a concept.

---

### 20. EXCIPIENT SCIENCE AND POLYMER CHEMISTRY IN DETAIL

#### 20.1 Excipients as functional ingredients

Excipients are everything in a dosage form except the active pharmaceutical ingredient. Historically dismissed as inert fillers, they are now recognized as formulation-critical materials whose physicochemical properties co-determine performance, stability and safety. The International Pharmaceutical Excipients Council and pharmacopeias (USP, Ph. Eur., JP) catalog thousands of excipients with defined grades, test methods and safety limits. Key functional classes:

- **Fillers/diluents/bulking agents** (microcrystalline cellulose, lactose, mannitol, dibasic calcium phosphate) provide tablet mass, flow and compressibility. They must be compatible with the API, chemically stable, and appropriately sized for direct compression or granulation.
- **Binders** (povidone/PVP, hydroxypropyl cellulose, starch, maltodextrin) impart cohesion during granulation and compression. Binder grade, molecular weight and concentration control granule strength and disintegration behavior.
- **Disintegrants** (croscarmellose sodium, sodium starch glycolate, crospovidone, cornstarch) swell, wick water or exert shape memory to break tablets apart after swallowing. Disintegrant choice and concentration determine disintegration time — the first step before dissolution. Too little and the tablet fails to break; too much and the tablet crumbles during handling.
- **Lubricants and glidants** (magnesium stearate, stearic acid, talc, colloidal silicon dioxide) reduce die-wall friction and improve powder flow during compression. Magnesium stearate is hydrophobic — excessive levels coat drug particles and retard dissolution, a classic formulation trade-off between manufacturability and performance.
- **Surfactants and wetting agents** (sodium lauryl sulfate, polysorbates, lecithin) lower surface tension to wet hydrophobic drug particles, aid dissolution of poorly soluble drugs and stabilize emulsions and suspensions. In parenterals, polysorbate 80 and polysorbate 20 solubilize lipophilic drugs (e.g., paclitaxel in early Cremophor EL formulations) and stabilize proteins.
- **Solubilizers and complexing agents** (cyclodextrins, bile salts, co-solvents such as ethanol, propylene glycol, polyethylene glycol) increase apparent solubility of poorly soluble drugs; they are central to injectable formulations of hydrophobic drugs.
- **Coatings** (sugar, film-forming polymers such as HPMC, ethylcellulose, methacrylate copolymers) provide moisture protection, taste masking, aesthetics and controlled release. Film coatings are usually <5% weight; functional coatings can be much thicker and rate-controlling.
- **Preservatives** (benzalkonium chloride, parabens, phenoxyethanol, chlorobutanol) prevent microbial growth in multi-dose liquids and ophthalmic preparations; they must be effective at low concentration and safe for the route.
- **Antioxidants** (BHT, BHA, ascorbic acid, tocopherols, sodium metabisulfite) protect oxidation-labile drugs; chelating agents (EDTA, citric acid) bind metal ions that catalyze degradation.
- **pH adjusters and buffers** (citric acid, sodium citrate, phosphate buffers, tromethamine) maintain drug solubility and stability — many weak bases require acidic pH to stay dissolved.
- **Flavorings, sweeteners and colors** (for pediatric and geriatric acceptability), **plasticizers** (glycerin, propylene glycol, triethyl citrate — soften films and capsules), **viscosity modifiers** (carbomers, cellulose ethers, xanthan gum), **tonicity agents** (sodium chloride, mannitol, dextrose — for injectable and ophthalmic isotonicity) and **chelating/complexing agents** complete the palette.

The art of formulation is balancing these materials so that manufacturability, stability, bioavailability and patient acceptability are simultaneously satisfied. Excipient interactions — sorption of drug onto magnesium stearate, complexation with cyclodextrins, catalysis by residual moisture — can be subtle and are studied in preformulation compatibility trials.

#### 20.2 Polymer classes and their roles

Polymers recur throughout delivery because they can be hydrophilic or hydrophobic, crystalline or amorphous, biodegradable or permanent, and their chain length, branching and functional groups can be tuned. Major classes:

- **Cellulosics and polysaccharides** — microcrystalline cellulose, HPMC, carboxymethylcellulose, ethylcellulose, starch derivatives; generally biocompatible, often used as fillers, binders, coatings and hydrogel matrices. Ethylcellulose is insoluble and forms rate-controlling membranes; HPMC forms hydrating gels used in matrix tablets and ophthalmic lubricants.
- **Vinyl polymers** — PVP (binder, disintegrant aid), polyvinyl acetate phthalate and methacrylate copolymers (enteric and controlled-release coatings), carbomers (gelling agents in topical and ophthalmic products).
- **Polyesters and polycarbonates** — PLGA, PLA, polycaprolactone, poly(glycolic acid); the workhorses of biodegradable depots and sustained-release particles (Section 21).
- **Polyethers** — PEG and PEO; the standard "stealth" polymer for prolonging circulation and reducing immunogenicity (Section 22).
- **Polypeptides and proteins** — gelatin, albumin, collagen, chitosan (a cationic polysaccharide with mucoadhesive and antimicrobial properties); used as binders, capsule shells, coating materials and nanoparticle matrices.
- **Silicones and fluoropolymers** — medical-grade silicones (catheters, implants, transdermal adhesives), PTFE; valued for chemical inertness and device properties.
- **Inorganics** — hydroxyapatite, calcium phosphates, bioactive glass; used in bone-targeting and orthopedic drug delivery.

Polymer performance is governed by molecular weight, polydispersity, glass-transition temperature (Tg), crystallinity and end-group chemistry. Tg determines whether a polymer is glassy (rigid, below Tg) or rubbery (flexible, above Tg) at body temperature — a key determinant of release kinetics in matrix and coating systems. Crystallinity controls both mechanical strength and degradation rate; highly crystalline polymers degrade slowly, amorphous regions hydrate and erode faster.

#### 20.3 Excipient–function summary table

| Excipient class | Representative materials | Primary function | Key trade-off |
|---|---|---|---|
| Fillers/diluents | Microcrystalline cellulose, lactose, mannitol | Bulk, flow, compressibility | Compatibility, moisture sensitivity |
| Binders | PVP, HPMC, starch | Granule/powder cohesion | Over-binding slows disintegration |
| Disintegrants | Croscarmellose, crospovidone, sodium starch glycolate | Break tablet after swallowing | Excess causes friability |
| Lubricants | Magnesium stearate, stearic acid | Die-wall lubrication | Hydrophobic film retards dissolution |
| Glidants | Colloidal SiO₂, talc | Powder flow | Overuse reduces compressibility |
| Surfactants | SLS, polysorbates, lecithin | Wetting, solubilization | May irritate mucosa |
| Coatings | HPMC, ethylcellulose, methacrylates | Taste, protection, release control | Adds process steps, defects |
| Preservatives | Benzalkonium, parabens, phenoxyethanol | Antimicrobial protection | Sensitization, incompatibility |
| Antioxidants/chelators | BHT, ascorbate, EDTA, citric acid | Oxidation/metal control | Discoloration, pH effects |
| pH adjusters/buffers | Citric acid, phosphate, tromethamine | Solubility and stability | Buffer capacity vs tonicity |
| Plasticizers | Glycerin, propylene glycol, TEC | Film/capsule flexibility | Migration, tackiness |
| Tonicity agents | NaCl, mannitol, dextrose | Isotonicity for injectables/ophthalmics | Hemolysis, irritation if hypotonic/hypertonic |

---

### 21. BIODEGRADABLE POLYMER DEPOTS: PLGA, LACTIC AND GLYCOLIC ACIDS, AND SUSTAINED-RELEASE MICROSPHERES

#### 21.1 Why biodegradable polymers

Some therapies require drug release over weeks or months: hormonal contraception, depot antipsychotics, leuprolide for prostate cancer or endometriosis, chemotherapy microspheres, long-acting peptides that would otherwise need daily injection. A biodegradable polymer solves this by encapsulating the drug in particles that release it by diffusion and then erode, after which the polymer breaks down into biocompatible metabolites that are excreted. No device removal is needed; the implant effectively disappears. The dominant polymer family is the aliphatic polyesters — poly(lactic-co-glycolic acid) (PLGA), polylactic acid (PLA), poly(glycolic acid) (PGA) and polycaprolactone (PCL) — because they degrade by hydrolysis into lactic and glycolic acids, which enter normal metabolic pathways.

#### 21.2 PLGA chemistry and degradation

PLGA is a random or block copolymer of lactic acid and glycolic acid, written as poly(lactic-co-glycolic acid). The ratio of lactide to glycolide units — most commonly 50:50, 75:25 or 85:15 — sets the degradation rate: more glycolide (more hydrophilic, more amorphous) degrades faster. The 50:50 composition degrades over roughly 1–2 months; higher lactide fractions extend this to several months. Molecular weight also matters: higher MW degrades more slowly because chain scission must reduce chains to soluble oligomers before mass is lost.

Degradation proceeds by **bulk hydrolysis**: ester bonds in the polymer backbone are cleaved by water throughout the particle, producing shorter chains (oligomers), then monomers — lactic acid and glycolic acid. Early in degradation the oligomers remain insoluble and trapped; later they become water-soluble and diffuse out. Two consequences matter clinically:

- **The acidic microenvironment.** Lactic and glycolic acids accumulate inside the degrading particle faster than they diffuse away, creating a locally acidic interior (pH can fall substantially below physiological 7.4). This acidic microenvironment can degrade acid-labile drugs — peptides and proteins especially — and is a major reason protein-loaded PLGA microspheres lose potency over the release period.
- **Non-linear mass loss.** Weight loss typically lags behind molecular-weight loss; a particle can lose most of its molecular integrity while still retaining mass, then erode rapidly. Release profiles therefore often show an initial burst, a sustained diffusion phase, and sometimes a late acceleration as the matrix loses integrity.

The degradation products themselves — lactic and glycolic acids — are normal metabolites; lactic acid enters the Cori cycle and glycolic acid is excreted renally. Biocompatibility is generally good, but the transient acidic microclimate and local inflammation at the injection site are real effects that constrain formulation choices.

#### 21.3 Microspheres versus nanoparticles

PLGA can be processed into **microspheres** (typically 10–500 µm) injected as a suspension (e.g., Lupron Depot monthly or 3-month formulations) or into **nanoparticles** (roughly 100–300 nm) for intravenous or targeted delivery. Microsphere depots release drug over weeks to months and are used where a local or systemic depot is acceptable; nanoparticles circulate, can exploit the enhanced permeability and retention (EPR) effect in tumors, and are taken up by cells. The same polymer chemistry underlies both, but the size regime changes administration route, release duration, biodistribution and regulatory pathway.

#### 21.4 Clinical examples and FDA-approved products

PLGA depot formulations have an extensive FDA-approved history:

- **Leuprolide acetate depots (Lupron Depot and generics)** encapsulate the GnRH agonist in PLGA microspheres for monthly or quarterly release, treating prostate cancer, endometriosis, precocious puberty and uterine fibroids. Leuprolide is a peptide — demonstrating that PLGA can deliver biologically fragile molecules, albeit with potency losses that formulation science must manage.
- **Risperidone long-acting injectable (Risperdal Consta)** uses PLGA microspheres for monthly antipsychotic therapy in schizophrenia and bipolar disorder, improving adherence over oral dosing.
- **Other PLGA microsphere products** include naltrexone (Vivitrol) for alcohol and opioid dependence and octreotide (Sandostatin LAR) for acromegaly and carcinoid tumors — both demonstrating how depots convert daily or frequent dosing into monthly or quarterly administration.
- **Nanoparticle applications** include drug-delivery candidates in oncology and the established principle that PLGA nanoparticles can carry chemotherapeutics, peptides and proteins.

These products illustrate the core trade-off of depot systems: enormous gains in adherence and stable exposure versus the risks of burst release at injection, injection-site reactions (nodules, sterile abscesses), difficulty removing or reversing a dose once administered, dose dumping if the depot is disrupted, and lot-to-lot variability in release that demands rigorous in vitro-in vivo correlation studies.

#### 21.5 Related biodegradable polymers

- **PLA (polylactic acid)** degrades more slowly than PLGA and produces only lactic acid; used in longer-acting implants, sutures and some microsphere formulations.
- **PCL (polycaprolactone)** degrades very slowly (years) and is valued for long-term implants and scaffolds where slow resorption is desired.
- **Chitosan** is a cationic polysaccharide derived from chitin; it is mucoadhesive, antimicrobial and pH-responsive (dissolves in acidic environments), used in wound dressings, nasal and oral delivery and nanoparticle coatings.
- **Poly(glycolic acid) (PGA)** degrades fastest of the polyesters and is used in sutures and some fast-resorbing systems.

#### 21.6 PLGA product landscape and in vitro–in vivo correlation

The FDA-approved PLGA depot products form a family rather than isolated cases:

| Product | Drug | Indication | Release duration |
|---|---|---|---|
| Lupron Depot | Leuprolide acetate | Prostate cancer, endometriosis, precocious puberty | Monthly or 3–6 months |
| Risperdal Consta | Risperidone | Schizophrenia, bipolar I | Monthly |
| Vivitrol | Naltrexone | Alcohol/opioid dependence | Monthly |
| Sandostatin LAR | Octreotide | Acromegaly, carcinoid tumors | Monthly |
| Eligard / other leuprolide | Leuprolide | Prostate cancer | Monthly or 3–4 months |

Developing these products depends on **in vitro–in vivo correlation (IVIVC)**: demonstrating that the in vitro dissolution/release test predicts the in vivo plasma profile. Because PLGA degradation is affected by temperature, pH, ionic strength, sink conditions and particle size, the in vitro method must mimic physiological conditions (37 °C, pH 7.4 buffer with surfactant) and the in vivo study must sample plasma over the full release period. A level-A IVIVC (point-to-point correlation) allows the in vitro test to substitute for clinical studies when making manufacturing changes — a major regulatory and economic advantage for depot products whose clinical trials are long and expensive.

The formulation variables that control PLGA release are well characterized: lactide:glycolide ratio (degradation rate), molecular weight (chain length), particle size and porosity (diffusion path), drug loading and distribution (surface vs core — drug near the surface causes burst release), excipient choice (hydrophilic excipients create pores and accelerate release; hydrophobic excipients retard it), and sterilization method (γ-irradiation can alter polymer molecular weight; aseptic processing is preferred). Burst release — an initial rapid release of surface-associated drug — is a persistent problem managed by washing, annealing or encapsulation depth control.

---

### 22. PEGYLATION, LIPOSOMES, LIPID NANOPARTICLES AND OTHER CARRIER SYSTEMS

#### 22.1 PEGylation: stealth polymers and half-life extension

Polyethylene glycol (PEG) is a hydrophilic polyether that, when conjugated to a drug or grafted onto a nanoparticle surface, confers a "stealth" property: it forms a hydrated, sterically repulsive layer that reduces opsonization (protein adsorption that marks particles for immune clearance), reduces reticuloendothelial uptake and prolongs circulation. The practical result is a longer half-life, reduced immunogenicity and sometimes reduced dosing frequency.

**Peginterferon alfa** (Pegasys, PegIntron) attaches PEG to interferon alfa to extend its half-life from hours to days, allowing weekly rather than thrice-weekly dosing for hepatitis C (now largely superseded by direct-acting antivirals) and retaining use in hepatitis B. **Pegfilgrastim (Neulasta)** pegylates filgrastim (G-CSF) to extend its half-life from hours to days, enabling a single injection per chemotherapy cycle instead of daily injections to prevent neutropenia. **Pegaptanib (Macugen)** was a PEGylated aptamer for wet age-related macular degeneration — later largely replaced by anti-VEGF antibodies. **PEGylated liposomal doxorubicin (Doxil)** uses PEGylated lipids to prolong circulation and improve tumor accumulation.

PEGylation is not free of cost. The PEG corona can reduce cellular uptake (a stealth particle may reach the tumor but fail to enter cells), can trigger anti-PEG antibodies in some patients (accelerated blood clearance on repeat dosing), and adds analytical complexity. Each PEGylated product must balance circulation time against target engagement.

#### 22.2 Liposomes: phospholipid vesicles and Doxil

Liposomes are bilayer vesicles of phospholipids (commonly phosphatidylcholine, often with cholesterol and charged lipids). Their structure allows **dual loading**: hydrophilic drugs partition into the aqueous core; hydrophobic drugs intercalate into the lipid membrane. Size, lamellarity, cholesterol content, lipid saturation and surface charge determine circulation time, release rate and biodistribution. PEGylated liposomes evade some reticuloendothelial clearance and accumulate preferentially in tumors via the EPR effect — the leaky, poorly lymphatically drained tumor vasculature that lets particles extravasate and become trapped.

**Liposomal doxorubicin (Doxil, also Caelyx)** is the canonical clinical example. Conventional doxorubicin causes dose-limiting cardiotoxicity via free radical generation in cardiomyocytes. Encapsulating doxorubicin in long-circulating PEGylated liposomes dramatically reduces cardiotoxicity — cardiac exposure to free drug falls because the liposomes release drug slowly and the PEG corona prolongs circulation — while maintaining antitumor efficacy. The trade-offs are characteristic of liposomal oncology: hand-foot syndrome (palmar-plantar erythrodysesthesia), infusion reactions, and the "accelerated blood clearance" phenomenon with repeated dosing. Liposomal amphotericin B similarly reduces nephrotoxicity of the antifungal amphotericin B — the same principle of reducing free-drug exposure to a toxic agent.

Liposomal limitations: leakage of encapsulated drug during storage, oxidation of unsaturated lipid acyl chains, particle fusion or growth on freeze-thaw, complement activation and hypersensitivity, limited penetration beyond the perivascular tumor rim (the EPR effect is heterogeneous across patients and tumor types), and manufacturing complexity in controlling size distribution and encapsulation efficiency at scale.

#### 22.3 Lipid nanoparticles: the mRNA vaccine platform

Lipid nanoparticles (LNPs) are the delivery system that made mRNA medicine practical. They protect fragile mRNA from RNases, enable cellular uptake and endosomal escape, and have enabled the COVID-19 vaccines (Pfizer-BioNTech BNT162b2 and Moderna mRNA-1273) and the RSV vaccine (Moderna mRNA-1345). A typical LNP contains four components: an **ionizable lipid** (positively charged at low pH to bind mRNA during manufacturing and promote endosomal escape, near-neutral at physiological pH to reduce toxicity), a **helper lipid** (DSPC — provides bilayer structure), **cholesterol** (stabilizes the membrane and tunes fluidity) and a **PEGylated lipid** (controls particle size, prevents aggregation and modulates biodistribution, typically a small mole fraction).

The ionizable lipid is the key innovation: at formulation pH (~pH 4) it is protonated and complexes the negatively charged mRNA; at physiological pH 7.4 it is largely neutral, reducing toxicity; within the endosome (acidic) it re-protonates, destabilizing the endosomal membrane and releasing mRNA into the cytosol — the critical endosomal-escape step that determines whether mRNA ever reaches ribosomes. Different ionizable lipids (e.g., SM-102 in Moderna's products, ALC-0315 in Pfizer-BioNTech's) define each product's properties. LNPs have also delivered siRNA therapeutically (patisiran for hATTR amyloidosis) and are central to gene-editing delivery (mRNA encoding Cas9 or base editors). The same LNP architecture carries inherent challenges: innate immune activation (which is partly desirable for vaccines but problematic for protein replacement therapy), liver tropism (most systemically administered LNPs accumulate in liver and spleen), complement activation, and cold-chain requirements that have constrained global distribution.

#### 22.4 Polymeric nanoparticles and other carriers

**Albumin-bound paclitaxel (Abraxane)** is a clinically established polymeric/protein nanoparticle: paclitaxel is bound to albumin, eliminating the Cremophor EL solvent that caused hypersensitivity reactions with conventional paclitaxel and enabling higher doses and shorter infusion. Albumin nanoparticles exploit albumin's natural transport properties (gp60-mediated transcytosis, SPARC binding in tumors).

**Polymeric nanoparticles** of PLGA, PLA, chitosan, polycaprolactone and others encapsulate hydrophobic or hydrophilic drugs, sustain release and can be surface-functionalized with ligands for targeting. They are biodegradable and biocompatible but face the same challenges as PLGA depots: burst release, acidic microenvironment for protein cargo, protein corona masking targeting ligands, and reticuloendothelial clearance.

**Dendrimers** — most commonly PAMAM (polyamidoamine) — are perfectly branched, monodisperse polymers with a defined number of generations and terminal surface groups (amine, hydroxyl or carboxyl). Their multivalency allows high drug loading, multiple ligand attachment and imaging probe conjugation. Cationic PAMAM dendrimers can condense nucleic acids and enhance cellular uptake, but their positive surface charge causes cytotoxicity and hemolysis, limiting clinical use; anionic or neutral dendrimers and PEGylated dendrimers mitigate this. Dendrimer clinical translation remains largely investigational despite attractive architecture.

**Inorganic nanoparticles** — gold, silica, iron oxide — are primarily imaging and theranostic agents rather than drug carriers. Iron oxide nanoparticles (e.g., Ferumoxytol, originally an MRI contrast agent) are superparamagnetic and are being explored for magnetic targeting and hyperthermia. Gold nanoparticles enable photothermal therapy and surface-enhanced imaging; silica nanoparticles offer tunable pores for drug loading; quantum dots offer multiplexed fluorescence imaging but contain toxic heavy metals (cadmium) that have limited their clinical use. Biodegradation and long-term retention are the central safety questions for all inorganic systems.

**Micelles** — self-assembled amphiphilic block copolymers with hydrophobic cores and hydrophilic coronas — solubilize poorly water-soluble drugs and can be PEGylated for prolonged circulation. Their critical weakness is dissociation below the critical micelle concentration: upon dilution in blood or interstitial fluid, micelles can fall apart and release drug prematurely. Cross-linked or stabilized micelles address this but add complexity.

#### 22.5 Hydrogels and implantable devices

**Hydrogels** are cross-linked hydrophilic polymer networks that swell in water to form gel-like materials. Cross-linking can be chemical (covalent), physical (hydrogen bonding, ionic interactions, crystallization) or hybrid. Hydrogels are used as wound dressings (maintaining moist healing environment, absorbing exudate, delivering antimicrobials or growth factors), contact lenses (hydrated, oxygen-permeable polymer networks — a drug-delivery platform for ocular therapeutics), vaginal rings (silicone or hydrogel matrices releasing hormones or microbicides over weeks to months), in situ forming depots (liquid injected that gels at body temperature or pH), and tissue-engineering scaffolds. Release from hydrogels is typically diffusion-controlled (Higuchi-like) or erosion-controlled; the high water content provides a biocompatible, protein-compatible environment but also means hydrophilic drugs diffuse quickly unless the network is designed to retard them.

**Implantable devices** extend beyond depots: drug-eluting coronary stents (sirolimus-eluting and paclitaxel-eluting stents prevent restenosis after angioplasty — covered in the cardiology context), contraceptive implants (etonogestrel implant, Nexplanon — a radiopaque rod releasing progestin for up to three years), intraocular implants (dexamethasone and fluocinolone implants for retinal disease), vaginal rings, and orthopedic antibiotic coatings. Each is a drug–device combination product requiring evaluation of both the drug and the device.

#### 22.6 Route-by-route mechanism summary

- **Oral** — dissolution → GI absorption → portal vein → hepatic first-pass → systemic. Engineered via immediate, delayed or sustained release; BCS-driven formulation strategy.
- **Parenteral** — direct systemic or local delivery bypassing absorption barriers; IV gives 100% bioavailability and precise control, IM/SC depots sustain release, intrathecal delivers to CSF, intravitreal to the eye.
- **Transdermal** — passive diffusion through stratum corneum (limited to lipophilic, low-dose drugs) or active enhancement (iontophoresis, sonophoresis, microneedles); patches deliver fentanyl, nicotine, nitroglycerin, scopolamine, estradiol.
- **Inhalation** — deposition in airways or alveoli; MDIs, DPIs, nebulizers; engineered for particle size (1–5 µm for airway deposition, smaller for alveolar).
- **Mucosal** — nasal (rapid absorption, bypasses first-pass partially, used for desmopressin, naloxone, vaccines), buccal/sublingual (rapid, avoids first-pass for nitroglycerin, fentanyl citrate), vaginal, rectal.
- **Topical** — local skin action (creams, ointments, gels) or transdermal systemic delivery; formulation rheology and skin penetration govern performance.

#### 22.7 Route-specific systems in detail

**Drug-eluting stents.** After percutaneous coronary intervention, the arterial injury triggers neointimal hyperplasia and restenosis. Bare-metal stents mechanically hold the artery open but restenose in a substantial fraction of cases; drug-eluting stents (DES) coat the stent struts with a polymer matrix containing an antiproliferative agent — sirolimus (or its analogs everolimus, zotarolimus) or paclitaxel — that elutes over weeks to months to inhibit smooth-muscle proliferation. The stent is simultaneously a mechanical device and a drug-delivery system: the polymer controls release kinetics, the strut geometry determines drug distribution to the vessel wall, and the balance between preventing restenosis and impairing endothelial healing determines thrombosis risk. DES dramatically reduced restenosis rates and remain a cornerstone of interventional cardiology, though late stent thrombosis and the need for dual antiplatelet therapy are recognized trade-offs. The same drug-eluting principle extends to peripheral vascular stents and, experimentally, to other luminal devices.

**Contraceptive implants.** The etonogestrel implant (Nexplanon) is a radiopaque, flexible rod inserted subdermally in the upper arm that releases progestin steadily for up to three years. The rod's polymer membrane controls release by diffusion; removal requires a minor procedure. Implants illustrate the ideal depot use case — a long-acting, reversible, user-independent contraceptive — and also illustrate retrieval considerations (the drug is removed by extracting the intact rod).

**Transdermal systems in detail.** The stratum corneum — roughly 10–20 µm of cornified cells in a lipid matrix — is the principal barrier to skin penetration. Passive transdermal delivery works only for drugs that are lipophilic, potent (low dose), and have molecular weight typically below ~500 Da: fentanyl, nicotine, nitroglycerin, estradiol, scopolamine, clonidine, rivastigmine. Patch design includes a rate-controlling membrane, adhesive layer, drug reservoir or matrix, and backing. Active enhancement methods include **iontophoresis** (a small electric current drives charged drug molecules across the skin — used for pilocarpine in glaucoma and lidocaine anesthesia) and **phonophoresis/sonophoresis** (ultrasound energy transiently disrupts the stratum corneum to enhance penetration — largely investigational for drug delivery but established in physical therapy). Chemical enhancers (ethanol, propylene glycol, terpenes, fatty acids) fluidize the lipid bilayer; microneedle arrays create microscopic pores (see Part 004).

**Inhalation in detail.** Pulmonary delivery exploits the lung's vast surface area (~70 m² of alveolar surface) and thin air-blood barrier for rapid systemic absorption or local airway action. The critical parameter is **aerodynamic particle size**: particles of 1–5 µm deposit in the conducting airways (ideal for asthma/COPD drugs targeting airway smooth muscle and mucus), while particles of 0.5–3 µm reach the alveoli for systemic absorption. Particles >10 µm impact in the oropharynx and are swallowed; particles <0.5 µm are exhaled. Devices include **metered-dose inhalers (MDIs)** which propel drug suspension or solution via hydrofluoroalkane or HFA propellant; **dry powder inhalers (DPIs)** which disperse micronized drug blended with a carrier (e.g., lactose) that the patient inhales — requiring sufficient inspiratory flow; and **nebulizers** which generate aerosol from liquid for patients who cannot generate adequate inspiratory effort. Formulation challenges include particle engineering to control aerodynamic diameter (not just geometric diameter), dispersion stability, dose uniformity across actuations, and the interplay between device design and patient technique — a major cause of suboptimal asthma control.

**Intrathecal and intravitreal delivery.** **Intrathecal** administration delivers drug directly into cerebrospinal fluid via lumbar puncture, bypassing the blood–brain barrier — used for spinal anesthesia, baclofen for spasticity (often via implanted programmable pumps), morphine for cancer pain, and investigational antisense oligonucleotides for neurological diseases. The CSF volume is small (~150 mL in adults), so doses are tiny and spread is governed by CSF flow and drug properties. **Intravitreal** injection delivers drug directly into the vitreous humor of the eye — the standard route for anti-VEGF agents (ranibizumab, aflizumab, bevacizumab) treating neovascular age-related macular degeneration and diabetic retinopathy, for steroids and antibiotics treating endophthalmitis, and for sustained-release implants (dexamethasone, fluocinolone) that release over months. Both routes illustrate the principle that when systemic delivery cannot achieve therapeutic concentrations at the target without toxicity, direct local administration to a protected compartment is the solution.

**Mucosal delivery.** Nasal delivery offers rapid absorption with partial bypass of hepatic first-pass — used for desmopressin, naloxone (emergency opioid overdose), sumatriptan, and intranasal vaccines (COVID-19, influenza). The nasal mucosa has high vascularity but also mucociliary clearance and enzymatic degradation; formulations use mucoadhesive polymers, absorption enhancers or direct deposition to the olfactory region for nose-to-brain delivery of peptides and potentially CNS drugs. Buccal and sublingual routes avoid first-pass metabolism and provide rapid onset — nitroglycerin under the tongue for angina, fentanyl citrate for breakthrough cancer pain. Vaginal and rectal routes provide local or partial systemic delivery with first-pass bypass.

#### 22.8 Stimuli-responsive and in situ systems

A growing class of delivery systems releases drug in response to an environmental trigger rather than passively. **pH-responsive** polymers (e.g., methacrylate copolymers, chitosan, alginate) dissolve or swell at specific GI pH, enabling colon-targeted delivery or enteric protection. **Temperature-responsive** systems (Pluronics/Poloxamers, chitosan-β-glycerophosphate) are liquid at room temperature and gel at body temperature, forming in situ depots after injection. **Enzyme-responsive** systems release drug in response to proteases overexpressed in tumors or inflamed tissue. **Redox-responsive** systems exploit the elevated glutathione concentration inside cells to trigger disulfide-bond cleavage and drug release. **Light-, ultrasound- or magnetically-triggered** systems release drug on external stimulus — useful for on-demand dosing but requiring device integration.

**In situ forming systems** deserve special mention: a liquid formulation is injected and then gels, precipitates or cross-links at the injection site to form a depot. Examples include PLGA-based in situ implants (e.g., for leuprolide or testosterone), thermosensitive chitosan gels for intratumoral or intravesical delivery, and alginate or hyaluronic-acid formulations that cross-link in vivo. These combine the convenience of an injection with the sustained release of an implant, but share depot risks: burst release before gelling, incomplete gelation, injection-site reactions and difficulty removing the depot.

#### 22.9 Carrier-system summary table

| Carrier class | Representative materials | Representative products | Primary advantage | Primary limitation |
|---|---|---|---|---|
| Liposomes | Phosphatidylcholine, cholesterol, PEG-lipids | Doxil (doxorubicin), liposomal amphotericin B | Reduced toxicity, dual hydrophilic/hydrophobic loading | Leakage, complement activation, limited tumor penetration |
| LNPs | Ionizable lipid, DSPC, cholesterol, PEG-lipid | mRNA-1273, BNT162b2, mRNA-1345, patisiran | mRNA protection, endosomal escape, vaccine platform | Liver tropism, innate immune activation, cold chain |
| PLGA microspheres | PLGA 50:50, 75:25 | Lupron, Risperdal Consta, Vivitrol, Sandostatin LAR | Monthly–quarterly dosing, biodegradable | Burst release, acidic microenvironment, injection-site reactions |
| PLGA nanoparticles | PLGA, PLA | Investigational oncology, peptide delivery | EPR targeting, cellular uptake | Protein corona, reticuloendothelial clearance |
| Albumin nanoparticles | Albumin-bound paclitaxel | Abraxane | Eliminates Cremophor solvent, higher dose | Albumin supply, cost |
| Micelles | PEG-PLA, PEG-PCL block copolymers | Investigational solubilization | Solubilize hydrophobic drugs | Dissociation below CMC |
| Dendrimers | PAMAM, PPI | Investigational nucleic-acid/drug delivery | Multivalent loading, defined structure | Cationic cytotoxicity, purification |
| Inorganic nanoparticles | Gold, silica, iron oxide | MRI contrast agents, photothermal therapy | Imaging, magnetic targeting | Long-term retention, toxicity |
| Hydrogels | HPMC, chitosan, PVA, alginate | Contact lenses, wound dressings, vaginal rings | Biocompatible, sustained local release | Fast diffusion of hydrophilic drugs, mechanical weakness |
| Implants/stents | Sirolimus/paclitaxel polymers, silicone rods | Drug-eluting stents, Nexplanon | Local sustained release, device integration | Removal difficulty, thrombosis/infection risk |

---

## INTERIM SYNTHESIS OF PART 003

Part 003 deepens the delivery-mechanism layer of the domain. Release science supplies the quantitative language — Noyes–Whitney dissolution, Higuchi matrix diffusion, Korsmeyer–Peppas power-law diagnosis — that connects dosage-form geometry to release kinetics. Excipients are functional ingredients, not inert fillers; each class trades off manufacturability, stability and bioavailability. PLGA and related polyesters enable biodegradable depots whose degradation chemistry (lactic and glycolic acids, acidic microenvironment, protein instability) explains both their clinical success (leuprolide, risperidone, naltrexone, octreotide depots) and their limitations. PEGylation creates stealth pharmacokinetics; liposomes reduce toxicity of encapsulated drugs (doxorubicin, amphotericin B); lipid nanoparticles made mRNA medicine practical; and hydrogels, implants and route-specific systems complete the delivery landscape. The recurring lesson: every carrier is a compromise between protection, targeting, release control and biological fate.

*Remaining work:* Part 004 will deepen targeted-delivery modalities (ADCs, bispecifics, PROTACs, aptamers, siRNA/ASO, mRNA, gene therapy, oncolytic viruses, exosomes, microneedles), biopharmaceutical barriers and special-population delivery, stability/packaging/supply-chain detail, and advanced manufacturing and cell/gene-therapy delivery frontiers.
