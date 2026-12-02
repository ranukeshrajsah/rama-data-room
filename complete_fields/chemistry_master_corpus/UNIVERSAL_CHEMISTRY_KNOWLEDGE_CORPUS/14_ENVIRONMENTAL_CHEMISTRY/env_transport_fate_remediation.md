---
title: "14_ENVIRONMENTAL_CHEMISTRY — env_transport_fate_remediation.md"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/14_ENVIRONMENTAL_CHEMISTRY/env_transport_fate_remediation.md
document_type: document
last_reviewed: 2026-11-24
---
# 14_ENVIRONMENTAL_CHEMISTRY — env_transport_fate_remediation.md

- Archive ID: ENV-ARCHIVE-02 (record prefix DATA-)
- Domain cross-references: D041 (Environmental Chemistry), D043 (Atmospheric), D044 (Aquatic/Marine), D045 (Nuclear), D046 (Computational), D076–D080 (Soil/Agricultural/Pesticide/Pollution/Water), D079 (Pollution and Remediation), D097 (Flow/process)
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: AA
- Status: draft
- Authoritative sources: EPA remediation guidance (CLU-IN, EPA/540 series), ITRC (Interstate Technology & Regulatory Council) technical/regulatory guidance documents, WHO drinking-water guidelines, OECD test guidelines (OECD TG 301/307/308/309 biodegradation; TG 106 adsorption; TG 111 hydrolysis; TG 105 degradation in water), ISO guidance documents.

Scope note: this file describes environmental transport, fate, and remediation science at the framework/technology level. It contains no site-specific design data and no operational instructions for contaminant handling; half-lives, distribution coefficients, and treatment parameters cited are order-of-magnitude screening values that vary by matrix and must be verified against primary literature or regulatory documents (EPA, ITRC, OECD test reports).







## 1. Environmental compartments and transport processes

Contaminants move through five compartments: atmosphere, surface water, groundwater/saturated zone, unsaturated zone (soil/vadose), and biota. Transport processes per compartment:

- Atmospheric: advection (wind), turbulent diffusion, dry deposition (particle/gas), wet deposition (precipitation scavenging), gas–particle partitioning (see section 2).
- Surface water: advection (flow), dispersion, sorption to suspended solids, sedimentation, volatilization (Henry's law), photolysis at surface, biodegradation.
- Groundwater: advection (Darcy flow), hydrodynamic dispersion, sorption/desorption (retardation), biodegradation (often rate-limiting), diffusion into low-permeability zones (back-diffusion — long tailing).
- Unsaturated zone: downward water infiltration (leaching), vapor diffusion, sorption to soil organic carbon.
- Biota: uptake routes (respiration, ingestion, dermal), bioconcentration/biomagnification (see env_cycles_pollutants.md).

## 2. Partitioning models (equilibrium distribution)

At equilibrium, contaminant distribution among phases is described by partition coefficients:

- Henry's law constant (H or H'): air–water partitioning. H' (dimensionless) = C_air / C_water. High H' → volatile; low H' → stays dissolved. Temperature- and salinity-dependent.
- Octanol–water partition coefficient (Kow) / log Kow: organic carbon affinity proxy; predicts sorption to soil organic matter and bioconcentration potential. Correlates with BCF (e.g., Veith/Di Toro relationships — see D044/D057).
- Soil–water distribution coefficient (Kd) = C_sorbed / C_dissolved; often estimated as Kd = Koc · foc where Koc is organic-carbon-normalized coefficient and foc is fraction organic carbon in soil. Koc correlates with Kow for non-ionic organics.
- Air–soil partitioning for volatile organics in vadose zone (dimensionless Henry analog).
- Fugacity concept (Mackay): unified equilibrium partitioning framework across all phases — basis of multimedia fate models (Level I/II/III fugacity models).
- Limitations: equilibrium assumptions fail for kinetically limited systems (back-diffusion, desorption hysteresis, NAPL dissolution); co-solvents, dissolved organic carbon, and ionization (for ionizable organics — use Dow/octanol-D distributions) modify effective Kd.

## 3. Degradation pathways

Fate ≠ disappearance: distinguish transformation (parent → products), mineralization (→ CO₂, H₂O, inorganic ions), and sequestration (bound residue).

### 3.1 Abiotic

- Photolysis: direct (absorption of actinic radiation, λ-dependent quantum yields) and indirect (sensitized via •OH, ¹O₂, NO₃• radicals in atmosphere/water surface). Rates depend on light intensity, depth, turbidity, season, latitude.
- Hydrolysis: nucleophilic substitution at susceptible centers (esters, amides, halogenated aliphatics); pH-dependent (acid/base catalysis); half-lives from OECD TG 111.
- Oxidation/reduction: •OH attack in advanced oxidation; reductive dehalogenation in anaerobic aquifers (e.g., chlorinated ethene dechlorination — reductive dehalogenase pathways: PCE → TCE → DCE → VC → ethene; vinyl chloride is a known human carcinogen — IARC Group 1; cis-1,2-DCE and trans-1,2-DCE and VC — note VC classification); oxygen-dependent cometabolism; manganese/iron oxide-mediated electron transfer.
- Radiolysis: radioactive decay-driven chemistry (see D045); significant near high-activity sources.

### 3.2 Biodegradation

- Aerobic: O₂ as terminal electron acceptor; monooxygenase/dioxygenase ring cleavage for aromatics; β-oxidation for aliphatics.
- Anaerobic: nitrate, Mn(IV), Fe(III), sulfate, methanogenesis as electron acceptors in redox sequence; fermentation.
- Cometabolism: transformation without energy gain; requires inducer substrate.
- Intrinsic vs enhanced: natural attenuation (MNA) vs biostimulation (add electron acceptor/nutrients) vs bioaugmentation (add organisms).
- Half-life reporting: OECD TG 301 (ready biodegradability, 28-day screening), TG 307/308 (soil/sediment), TG 309 (water) — regulatory frameworks (REACH PBT assessment) use these standardized tests.

### 3.3 Sorption/sequestration

- Partition to soil organic matter (Kd/Koc), clay mineral surfaces, soot/black carbon (strong sorption — non-linear Freundlich isotherms), NAPL dissolution (non-aqueous phase liquids as long-term sources).
- Bound residues: covalent incorporation into soil organic matter or humic substances — reduces bioavailability but complicates risk assessment.

## 4. Remediation technologies (overview by class)

Selection depends on contaminant type, concentration, depth, geology, hydrogeology, receptors, and regulatory framework (see safety_regulatory_sds.md for regulatory context).

### 4.1 Excavation and off-site treatment/disposal

- Source removal for shallow contamination; cost and secondary impacts limit applicability.

### 4.2 Pump-and-treat (groundwater)

- Extraction wells + above-ground treatment; effectiveness limited by mass-transfer constraints and back-diffusion from low-permeability zones; long operational tailing — documented limitation in EPA/ITRC literature.

### 4.3 In situ physical/chemical treatment

- Soil vapor extraction (SVE): volatile organic compounds (VOCs) removed via vacuum extraction from vadose zone.
- Air sparging/biosparging: air injection for volatile/semi-volatile compounds in saturated zone; coupling with bioremediation.
- In situ chemical oxidation (ISCO): injection of oxidants (persulfate, permanganate, H₂O₂, ozone) — mineralization or partial oxidation; reactions generate •OH/other oxidants.
- In situ chemical reduction (ISCR): ZVI (zero-valent iron), H₂, organic substrates for reductive dechlorination of chlorinated solvents.
- Thermal: electrical resistance heating, steam injection, thermal conduction heating — for DNAPLs, recalcitrant sites.

### 4.4 In situ biological treatment

- Monitored natural attenuation (MNA): rely on intrinsic biodegradation/dispersion/sorption; requires lines of evidence (electron acceptor consumption, daughter product formation, microbial counts, compound-specific isotope analysis — CSIA).
- Biostimulation/bioaugmentation as above.
- Phytoremediation: plant uptake/accumulation (phytoextraction, phytovolatilization, phytodegradation, rhizodegradation) — niche applications; metal hyperaccumulators for certain elements.
- Constructed wetlands for nutrient/metals polishing (D080 link).

### 4.5 Above-ground / ex situ biological and physical treatment

- Landfarming, composting, biopiles for soils; bioreactors for groundwater/surface water.
- Air stripping and air sparging for VOCs; activated carbon/GAC adsorption for organics and metals (as organometallic complexes); advanced oxidation processes (AOPs) for refractory organics.
- Membrane processes (RO, NF) for water polishing; ion exchange for metals/nutrients; chemical precipitation (hydroxide/sulfide) for metals.

### 4.6 Emerging/active research

- Nanoremediation (nZVI, nanoscale persulfate activation) — promising but field-scale validation ongoing.
- Electrokinetic remediation for low-permeability clays.
- Permeable reactive barriers (PRB): ZVI or other reactive media placed in plume path.
- Biological treatment of PFAS — very limited; PFAS resistance to biodegradation is a defining challenge (see "forever chemicals" literature — EPA 2024 drinking-water MCLs for PFOA/PFOS at 4 ng/L each as an example of regulatory action; verify current rule).

## 5. Exposure and risk assessment linkage

- Exposure pathways: source → transport medium → exposure point → exposure route → receptor. Break any link to break exposure.
- Risk-based corrective action (RBCA): site-specific risk targets vs generic screening levels; EPA Regional Screening Levels (RSLs) and state equivalents are jurisdiction- and pathway-specific tables — MUST be pulled from current EPA/State sources, not memory.
- Fate-and-transport modeling: MODFLOW/MT3D-type groundwater models, AERMOD air dispersion — model selection and parameterization require specialist review (see D046 for computational methods).

## 6. Special topics

- NAPL behavior: LNAPL (light non-aqueous phase liquid, e.g., gasoline-range) floats on water table; DNAPL (dense, e.g., chlorinated solvents) migrates downward — smear zones and residual saturation control source longevity.
- PFAS: perfluoroalkyl/ polyfluoroalkyl substances — extremely persistent (C–F bond), surfactant properties, precursor transformation in environment; EPA has issued drinking-water standards and is regulating PFAS under multiple statutes — verify current 40 CFR Part 141/302 and TSCA Part 705 actions.
- Microplastics remediation: research-stage; no established full-scale remediation technology — flag as preliminary.
- Radioactive contamination: remediation via soil washing, vitrification, monitored decay, or institutional controls — see D045 for isotope chemistry.

## 7. DATA records

### DATA-000011 — Environmental partitioning record
- Record type: framework / model
- Content: Henry's law, Kow/Koc/Kd, fugacity models, gas–particle partitioning (Section 2)
- Status: established framework; substance-specific coefficients in primary literature/EPA databases

### DATA-000012 — Abiotic degradation record
- Record type: process class
- Authority: OECD TG 111/113/307/308/309 test frameworks
- Content: photolysis, hydrolysis, oxidation/reduction, radiolysis (Section 3.1)
- Status: established

### DATA-000013 — Biodegradation record
- Record type: process class
- Authority: OECD TG 301/307/308/309; EPA/ITRC bioremediation guidance
- Content: aerobic/anaerobic pathways, cometabolism, MNA framework (Section 3.2)
- Status: established

### DATA-000014 — Remediation technology class record
- Record type: technology overview
- Authority: EPA CLU-IN; ITRC technical/regulatory guidance documents
- Content: excavation, pump-and-treat, SVE/air sparging, ISCO/ISCR, thermal, bioremediation, MNA, phytoremediation, PRB, ex situ treatment, AOPs (Section 4)
- Status: established technology classes; site-specific applicability requires engineering evaluation

### DATA-000015 — NAPL source behavior record
- Record type: process / conceptual site model element
- Content: LNAPL/DNAPL behavior, residual saturation, back-diffusion tailing (Sections 1, 4, 6)
- Status: established hydrogeology

### DATA-000016 — PFAS environmental behavior record
- Record type: pollutant class — emerging regulatory focus
- Authority: EPA (drinking-water MCLs, TSCA Part 705, CERCLA designation); peer-reviewed literature
- Content: persistence, precursor transformation, limited biodegradation (Section 6)
- Status: established persistence; remediation technology immature — flag research gaps

## 8. Glossary

- AOP: advanced oxidation process.
- BOD/COD: biochemical/chemical oxygen demand (see D080).
- CSIA: compound-specific isotope analysis.
- DNAPL/LNAPL: dense/light non-aqueous phase liquid.
- H': dimensionless Henry's law constant.
- ISCO/ISCR: in situ chemical oxidation/reduction.
- Koc/Kd/Kow: organic-carbon/sorbent/octanol partition coefficients.
- MNA: monitored natural attenuation.
- NAPL: non-aqueous phase liquid.
- PRB: permeable reactive barrier.
- RBCA: risk-based corrective action.
- SVE: soil vapor extraction.
- zVI: zero-valent iron.

## 9. Bibliography

- EPA CLU-IN (Contaminant-Focused Treatment Technologies), current web guidance.
- ITRC technical and regulatory guidance documents (current series).
- OECD Test Guidelines for the Testing of Chemicals (TG 106/111/113/301/307/308/309).
- EPA Regional Screening Levels (RSLs) — current tables.
- Mackay, D. et al., Multispecies Fugacity in the Environment (fugacity modeling framework).
- Schwarzenbach, Gans, Imboden, Environmental Organic Chemistry (standard textbook).
- Vidonish, J.E. et al., "A review of the fate and transport of chlorinated ethenes in the subsurface" and related EPA reports (chlorinated solvent fate).
- EPA PFAS Strategic Roadmap and drinking-water rulemaking (40 CFR Part 141, current edition).
