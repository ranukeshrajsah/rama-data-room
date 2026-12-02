---
title: "15_SAFETY_AND_TOXICOLOGY — safety_exposure_toxicology.md"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/15_SAFETY_AND_TOXICOLOGY/safety_exposure_toxicology.md
document_type: document
last_reviewed: 2026-11-24
---
# 15_SAFETY_AND_TOXICOLOGY — safety_exposure_toxicology.md

- Archive ID: SAFE-ARCHIVE-02
- Domain cross-references: D041 (Environmental Chemistry), D043 (Atmospheric Chemistry), D044 (Aquatic and Marine Chemistry), D085 (Molecular Toxicology), D093, D094
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: AA
- Status: draft
- Authoritative sources: WHO IPCS (International Programme on Chemical Safety) Environmental Health Criteria monographs; US EPA IRIS (Integrated Risk Information System) assessment documents; US ATSDR Toxicological Profiles and Minimal Risk Levels (MRLs); NIOSH Pocket Guide to Chemical Hazards; IARC Monographs on the Evaluation of Carcinogenic Risks to Humans; OECD Test Guidelines.

Scope note: toxicology records below cite authoritative frameworks and illustrative published values only. All numeric thresholds that govern real-world exposure decisions (occupational exposure limits, health-based guidance values, acceptable intake levels) are jurisdiction-specific, substance-specific, and must be taken from the primary source cited — EPA IRIS/RfC-RfD, ATSDR MRLs, OSHA/NIOSH limits, WHO/EPA drinking-water criteria, ECHA DNEL/PNEC values. This file deliberately does not reproduce a general-purpose exposure-limit table because such tables go stale and are frequently jurisdiction-mismatched. For carcinogen classification see IARC Groups (1, 2A, 2B, 3) — an evidence-strength classification, not a numeric limit.


## 1. Definitions and dose concepts

- Dose: amount of substance administered or absorbed per unit body mass or per unit body surface area per unit time. Common units: mg·kg⁻¹ (body mass) for bolus doses; mg·m⁻²·day⁻¹ (body surface) for developmental/reproductive studies.
- Exposure: contact of a substance with a target (organism, population, ecosystem). Routes: oral/ingestion, inhalation, dermal, and other (injection, ocular) — route determines toxicokinetics.
- LD50 (median lethal dose): dose predicted to cause death in 50% of a defined test population under specified conditions (species, sex, route, age, duration). It is an acute lethality statistic, NOT a safety threshold; regulatory use is declining (OECD replaced acute oral/toxicity tests with alternative methods for many endpoints).
- LC50: analogous concentration-based statistic for inhalation (or aquatic) exposure; units e.g. mg·L⁻¹ or ppm·v/v with stated duration (e.g., 4-h LC50).
- ED50/ID50: median effective/median inhibitory doses.
- NOAEL (no-observed-adverse-effect level) and LOAEL (lowest-observed-adverse-effect level): study-specific, dependent on dose spacing and endpoints.
- Benchmark dose (BMD): modelled dose associated with a specified response increment (e.g., BMDL10 = lower 95% confidence limit of dose giving 10% extra risk); preferred over NOAEL for quantitative risk assessment.
- Reference dose (RfD, EPA) / tolerable intake (WHO/JECFA) / acceptable daily intake concepts: chronic daily human intake estimated to be without appreciable risk over a lifetime. Each is substance- and endpoint-specific and published only in the primary assessment.
- Margin of exposure (MOE): ratio of a dose producing a measurable effect to estimated human exposure; used qualitatively in risk characterization.

![Michaelis–Menten enzyme kinetics v=[E]·V_max·S/(K_m+S)](assets/enzyme_kinetics.png) <!-- asset:chemistry_master_corpus-enzyme_kinetics.png -->

## 2. Dose–response relationships

- Monotonic dose–response: effect increases with dose (typical for many endpoints). Threshold vs non-threshold models: regulators treat carcinogens differently — some jurisdictions apply linear no-threshold extrapolation for genotoxic carcinogens, others use MOE/BMD approaches (see EPA cancer guidelines, current edition).
- Non-monotonic and U-shaped/J-shaped responses are documented for some endocrine-active substances; do not assume monotonicity when characterizing a novel substance.
- Individual variability: age, sex, genetics (e.g., acetylator status, G6PD deficiency), disease state, and prior exposure modify dose–response.
- Time factors: acute (single/few exposures, <24 h convention), subacute/subchronic (repeated, ~weeks–90 days convention), chronic (lifetime or long-term). Duration is part of the dose definition.
- Route-to-route extrapolation is NOT valid by default; toxicokinetics differ per route.

## 3. Toxicokinetics (what the body does to the substance)

Phases: absorption → distribution → metabolism → excretion (ADME). Understand these before applying effect data.

- Absorption: route, solubility, pH, particle size (inhalation), first-pass metabolism (oral → portal circulation → liver).
- Distribution: plasma protein binding, blood–brain barrier penetration, adipose sequestration (lipophilic compounds), volume of distribution; half-life (t½) governs accumulation — steady state after ~5 half-lives for constant exposure.
- Metabolism (biotransformation): Phase I (oxidation, reduction, hydrolysis — often CYP450-mediated) and Phase II (conjugation — glucuronidation, sulfation, glutathione). Metabolism can detoxify OR bioactivate (e.g., parathion → paraoxon is a bioactivation example).
- Excretion: renal (glomerular filtration, tubular secretion/reabsorption), biliary/fecal, pulmonary (volatile organics), sweat/milk. Clearance concepts parallel pharmacokinetics.
- Bioavailability: fraction of administered dose reaching systemic circulation unchanged.

## 4. Toxicodynamics (what the substance does to the body)

Mechanisms by which toxic effects occur — receptor binding, enzyme inhibition, membrane disruption, oxidative stress, DNA adduct formation, mitochondrial dysfunction, immune sensitization. Key principles:

- Selective toxicity: differential susceptibility (e.g., developmental toxicity of thalidomide — historical case study, mechanism now understood at molecular level).
- Latency: effects may appear long after exposure (e.g., asbestos-related disease latency measured in decades; mesothelioma is classified IARC Group 1).
- Reversibility: some effects are reversible on cessation; others (e.g., fibrosis, certain cancers) are not.
- Synergism/antagonism/potentiation in mixtures: effects of mixtures cannot generally be predicted from components alone; WHO/IPCS mixture guidance and EPA mixture risk frameworks apply.

## 5. Acute vs chronic toxicity and special populations

- Acute toxicity: high dose, short duration; organs of concern often liver, kidney, CNS, respiratory tract.
- Chronic toxicity: low dose, long duration; cancer, organ dysfunction, developmental effects. Latency and cumulative exposure matter.
- Susceptible populations: children (higher dose per kg, developing systems), pregnant individuals (placental transfer, teratogenicity window), elderly, people with pre-existing conditions. EPA and WHO guidance recommend child-protective default assumptions.
- Occupational vs general-population vs ecological exposure scenarios are assessed separately (see D085 for molecular mechanisms).

## 6. GHS acute-toxicity categories (criteria summary)

GHS assigns acute toxicity categories by LD50 (oral/dermal, mg·kg⁻¹) and LC50 (inhalation, mg·L⁻¹ or ppm·v/v for gases, with duration specified). The GHS Part 3 cut-offs are standardized test-method-dependent values; Category 1 is the most lethal band and Category 5 denotes low acute toxicity (used only in some jurisdictions/systems). Exact cut-off table: GHS Part 3, Tables 3.1.1–3.1.3. This file does not reproduce the table to avoid transcription errors; consult the current GHS text.

## 7. Representative published LD50 values (illustrative only)

Published acute oral LD50 values in rats vary by strain, vehicle, and study; the values below are literature-typical magnitudes cited to illustrate dose scales — NOT regulatory values. Source class: peer-reviewed toxicology literature; verify per-substance in PubChem/GHS/SDS before any use.

| Substance | Species/route | Literature LD50 (mg·kg⁻¹, approximate) | Notes |
|---|---|---|---|
| Sodium chloride | rat, oral | ~3 000 | table salt; illustrates high acute threshold |
| Ethanol | rat, oral | ~7 000–15 000 (range) | vehicle and fasting state alter values substantially |
| Caffeine | rat, oral | ~150–250 (range) | anhydrous basis; study-dependent |
| Aspirin | rat, oral | ~1 000–1 500 (range) | formulation-dependent |

Rule for this archive: any future record claiming a specific LD50 must cite the primary study or a recognized secondary source (e.g., OECD SIDS, ATSDR profile) and mark status (peer-reviewed / regulatory / (unverified)).

## 8. Authoritative value frameworks (do not transcribe — consult)

- EPA IRIS: RfD/RfC, cancer slope factors, unit risk — substance assessment documents, current versions only.
- ATSDR: Minimal Risk Levels (acute/intermediate/chronic) and Toxicological Profiles — site-specific screening values, NOT cleanups standards.
- OSHA/NIOSH: PELs (OSHA, 29 CFR 1910 Subpart Z and general industry standards) and RELs (NIOSH Pocket Guide) — see safety_lab_industrial_practice.md.
- NIOSH Pocket Guide: IDLH values — immediately dangerous to life or health concentrations; escape-only context.
- IARC Monographs: Groups 1 (carcinogenic), 2A (probably), 2B (possibly), 3 (not classifiable), 4 (probably not).
- WHO IPCS Environmental Health Criteria: hazard characterization documents.
- ECHA REACH dossiers: DNELs (worker/general population), PNECs — EU regulatory values.
- GHS/Japan PIS, Korea, China GB standards: national implementations.

## 9. SAFE records

### SAFE-000005 — Toxicokinetic/pharmacokinetic framework record
- Record type: framework / methodology
- Authority: WHO IPCS; standard pharmacology texts (e.g., Rowland & Tozer, Clinical Pharmacokinetics)
- Content: ADME phases, bioavailability, half-life, clearance, first-pass metabolism (Section 3)
- Status: established

### SAFE-000006 — Dose–response and risk-assessment framework record
- Record type: framework / methodology
- Authority: EPA Guidelines for Carcinogen Risk Assessment (current edition); WHO/IPCS risk assessment framework
- Content: NOAEL/LOAEL/BMD, MOE, RfD/RfC, cancer slope factor/unit risk, linear no-threshold vs MOE approaches (Sections 1–2)
- Status: established; EPA guidelines were updated (2024 final guidance) — verify edition

### SAFE-000007 — Acute lethality endpoints record
- Record type: endpoint methodology
- Authority: OECD Test Guidelines (e.g., TG 401–403 family historically; TG 420/423/425); GHS Part 3
- Content: LD50/LC50 definitions, GHS category bands, declining regulatory use, humane endpoints alternatives
- Status: established; LD50-based classification being phased out in favor of GHS category 5 and non-animal methods in several jurisdictions

### SAFE-000008 — IARC carcinogen classification record
- Record type: hazard classification
- Authority: IARC Monographs Program
- Content: Groups 1/2A/2B/3/4; evaluation of mechanistic + epidemiological evidence
- Status: established; each substance's group is a published verdict, not a threshold

### SAFE-000009 — ATSDR MRL framework record
- Record type: screening values
- Authority: US ATSDR (Agency for Toxic Substances and Disease Registry)
- Content: Minimal Risk Levels by duration (acute/intermediate/chronic); comparison value, not a regulatory standard
- Status: established; values are substance-specific and published per profile

## 10. Glossary

- ADME: absorption, distribution, metabolism, excretion.
- BMD/BMDL: benchmark dose / lower confidence limit of benchmark dose.
- BCF/BAF: bioconcentration/biota accumulation factors (see env_cycles_pollutants.md).
- Bioactivation: metabolic conversion to a more toxic species.
- Half-life (t½): time for plasma/ tissue concentration to fall by 50% in elimination phase.
- IARC Group: carcinogenicity evidence classification (1, 2A, 2B, 3, 4).
- IDLH: immediately dangerous to life or health (NIOSH).
- LOAEL/NOAEL: lowest/no observed-adverse-effect level.
- MRL: ATSDR minimal risk level.
- MOE: margin of exposure.
- RfD/RfC: EPA reference dose / reference concentration.
- TDI: tolerable daily intake (WHO/JECFA).

## 11. Bibliography

- WHO IPCS, Environmental Health Criteria series (multiple volumes; UNEP/ILO/WHO/OECD/IPCS).
- US EPA, IRIS database and assessment documents (current versions).
- US ATSDR, Toxicological Profiles and Minimal Risk Levels (current versions).
- US NIOSH, Pocket Guide to Chemical Hazards (current edition).
- IARC Monographs on the Evaluation of Carcinogenic Risks to Humans (WHO, Lyon).
- OECD Test Guidelines for the Testing of Chemicals (current series).
- EPA Guidelines for Carcinogen Risk Assessment (final 2024 guidance, Federal Register notice; verify edition).
- UN GHS, Part 3 (health hazards) — see safety_hazard_classification.md.
