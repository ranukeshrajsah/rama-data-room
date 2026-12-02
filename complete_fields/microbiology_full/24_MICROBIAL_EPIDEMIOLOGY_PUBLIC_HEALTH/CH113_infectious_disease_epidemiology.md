---
domain_id: MMC-24-113
title: "Infectious Disease Epidemiology"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-12-15
author_agent: agent-mmc-p22-26
keywords: [epidemiology, transmission, R0, generation time, outbreak investigation, contact tracing, surveillance, phylodynamics, spatial epidemiology, reproductive number, epidemic curve, superspreading]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/24_MICROBIAL_EPIDEMIOLOGY_PUBLIC_HEALTH/CH113_infectious_disease_epidemiology.md
document_type: chapter
last_reviewed: 2026-12-15
---

# Infectious Disease Epidemiology

## Abstract

Infectious disease epidemiology studies the patterns, causes, and control of infectious diseases in populations. This chapter covers the fundamental concepts of disease transmission (routes, modes, reproductive number R0 and effective R, generation time and serial interval); epidemic dynamics (exponential growth, herd immunity, epidemic curves, superspreading); outbreak investigation methods (case finding, contact tracing, incubation period estimation, attack rates); surveillance systems (sentinel, syndromic, laboratory-based); molecular epidemiology and phylodynamics (Chapter 114); spatial epidemiology (clustering, diffusion, GIS); and the role of modeling (compartmental models, agent-based models, network models) in predicting and controlling outbreaks. It addresses both endemic diseases (malaria, tuberculosis, HIV) and emerging threats (pandemics, zoonotic spillover), emphasizing the integration of epidemiological data with microbiological characterization.

## Keywords

infectious disease epidemiology, transmission, R0, generation time, serial interval, outbreak investigation, contact tracing, surveillance, phylodynamics, spatial epidemiology, epidemic curve, superspreading, herd immunity, compartmental models

## 1. Disease Transmission

### 1.1 Routes and Modes of Transmission

**Direct transmission**: person-to-person contact (touching, kissing, sexual contact); respiratory droplets (large particles >5 µm that settle quickly); airborne transmission (small particles <5 µm that remain suspended) [ESTABLISHED].

**Indirect transmission**: via fomites (contaminated objects), vectors (mosquitoes, ticks, flies), vehicles (water, food, air), and environmental reservoirs (soil, water, animals) [ESTABLISHED].

**Zoonotic transmission**: spillover from animals to humans (e.g., HIV from primates, SARS-CoV-2 from bats via intermediate hosts, Ebola from bats) [ESTABLISHED]. **Vector-borne**: malaria (Anopheles), dengue/Zika (Aedes), Lyme disease (Ixodes ticks), plague (fleas) [ESTABLISHED].

### 1.2 Infectious Period and Dose

**Infectious period**: time during which an infected person can transmit; varies by pathogen and stage of disease [ESTABLISHED]. **Infectious dose**: number of organisms required to establish infection; varies enormously—*Shigella* ~10–100 cells, *Vibrio cholerae* ~10⁵–10⁸, many viruses ~10²–10⁴ particles [ESTABLISHED]. **Dose-response relationship**: probability of infection increases with dose but is nonlinear; host factors (immunity, genetics, nutrition) modulate susceptibility [ESTABLISHED].

### 1.3 Transmission Dynamics

Transmission depends on: contact rate (number of susceptible contacts), transmission probability per contact, duration of infectiousness, and population susceptibility [ESTABLISHED]. **Heterogeneity** in contact rates creates superspreading events [ESTABLISHED]. **Network structure** of contacts shapes epidemic spread [ESTABLISHED].

## 2. Reproductive Number and Epidemic Dynamics

### 2.1 Basic Reproduction Number (R0)

R0 is the average number of secondary infections caused by one infectious individual in a fully susceptible population [ESTABLISHED]. R0 > 1 → epidemic grows; R0 < 1 → epidemic declines; R0 = 1 → endemic equilibrium [ESTABLISHED].

**Estimation**: R0 can be estimated from early exponential growth rate (r) using R0 ≈ 1 + r·Tg (where Tg is generation time), or from final size data, or from contact tracing [ESTABLISHED]. **R0 is not a fixed property**—it varies with population density, behavior, season, and interventions [ESTABLISHED].

**Examples**: measles R0 ~12–18 (very contagious); pertussis ~12–17; influenza ~1–2; COVID-19 original strain ~2–3, Delta ~5–8, Omicron ~8–10 (estimates vary by context) [ESTABLISHED].

### 2.2 Effective Reproduction Number (R or Rt)

R (or Rt for time-varying) accounts for population immunity and interventions: R = R0·S/N where S is susceptible population [ESTABLISHED]. R < 1 indicates control; R > 1 indicates ongoing transmission [ESTABLISHED]. **Herd immunity threshold**: proportion immune needed to reduce R below 1: 1 − 1/R0 [ESTABLISHED]. For measles (R0=15), threshold ~93%; for influenza (R0=1.5), ~33% [ESTABLISHED].

### 2.3 Generation Time and Serial Interval

**Generation time** (Tg): time between infection of a primary case and infection of a secondary case caused by that primary case [ESTABLISHED]. **Serial interval** (Ts): time between symptom onset in primary and secondary cases; Ts ≤ Tg typically [ESTABLISHED]. Both are critical for estimating R from growth rates and for predicting epidemic trajectory [ESTABLISHED].

**Estimation challenges**: right-truncation (recent cases haven't had time to generate secondary cases); interval censoring (imprecise symptom onset dates); presymptomatic transmission (negative serial intervals) [ESTABLISHED].

### 2.4 Epidemic Curve

The epidemic curve plots cases over time; shape reveals transmission dynamics [ESTABLISHED]. **Exponential growth**: early phase when most contacts are susceptible; **peak**: when susceptible depletion and interventions slow spread; **decline**: when R < 1 [ESTABLISHED]. **Superspreading**: overdispersion in offspring distribution (k parameter); most infections cause few secondary cases, few cause many; SARS-CoV-2 had k ~0.1–0.5, meaning ~10–20% of cases caused ~80% of transmission [ESTABLISHED].

## 3. Outbreak Investigation

### 3.1 Steps in Outbreak Investigation

1. **Verify outbreak**: confirm cases meet case definition; rule out surveillance artifacts [ESTABLISHED].
2. **Establish case definition**: clinical, laboratory, time, place, person criteria [ESTABLISHED].
3. **Find cases**: active case finding through surveillance, contact tracing, and community outreach [ESTABLISHED].
4. **Describe epidemic**: person (age, sex, occupation), place (geography, setting), time (epidemic curve) [ESTABLISHED].
5. **Develop hypotheses**: likely source, mode of transmission, risk factors [ESTABLISHED].
6. **Test hypotheses**: analytical epidemiology (case-control, cohort studies) and environmental sampling [ESTABLISHED].
7. **Implement control**: isolation, quarantine, treatment, vaccination, environmental measures [ESTABLISHED].
8. **Evaluate and report**: assess control measures, communicate findings [ESTABLISHED].

### 3.2 Case Finding and Contact Tracing

**Case finding**: identifying all cases through surveillance systems, laboratory reports, and community engagement [ESTABLISHED]. **Contact tracing**: identifying and monitoring people exposed to cases; quarantining exposed individuals; notifying contacts of exposure; breaking chains of transmission [ESTABLISHED]. **Digital contact tracing**: smartphone apps using Bluetooth or GPS; privacy concerns; effectiveness varies [EMERGING].

### 3.3 Attack Rate and Relative Risk

**Attack rate**: proportion of exposed population that becomes ill; calculated as cases/exposed [ESTABLISHED]. **Relative risk (RR)**: risk in exposed group / risk in unexposed group; measures association strength; **odds ratio (OR)** for case-control studies [ESTABLISHED]. Statistical significance tested by chi-square, Fisher's exact, or logistic regression [ESTABLISHED].

### 3.4 Incubation Period

**Incubation period**: time from exposure to symptom onset; distribution often log-normal or gamma; critical for quarantine duration and case identification [ESTABLISHED]. **Examples**: influenza 1–4 days, measles 7–18 days, COVID-19 2–14 days (median ~5), Ebola 2–21 days [ESTABLISHED]. **Quarantine duration** typically set at 95th or 99th percentile of incubation period [ESTABLISHED].

## 4. Surveillance Systems

### 4.1 Types of Surveillance

- **Passive surveillance**: reports from healthcare providers, laboratories, notifiable disease systems; cheap but underreports [ESTABLISHED].
- **Active surveillance**: proactive case finding through sentinel sites, surveys, screening; more accurate but resource-intensive [ESTABLISHED].
- **Sentinel surveillance**: selected sites (hospitals, clinics) report consistently; used for influenza, HIV, COVID-19 [ESTABLISHED].
- **Syndromic surveillance**: monitors symptoms (fever, cough, diarrhea) before laboratory confirmation; enables early detection [ESTABLISHED].
- **Laboratory-based surveillance**: confirmed diagnoses from reference laboratories; gold standard but delayed [ESTABLISHED].
- **Environmental surveillance**: monitoring wastewater, vectors, animals for pathogens [ESTABLISHED].

### 4.2 Surveillance Quality

**Sensitivity**: proportion of true cases detected; **specificity**: proportion of non-cases correctly identified; **timeliness**: delay from infection to report [ESTABLISHED]. Trade-offs exist: sensitive systems may overreport; specific systems miss cases [ESTABLISHED].

### 4.3 Notifiable Diseases

Many countries require reporting of specific diseases (e.g., tuberculosis, measles, cholera, COVID-19); legal frameworks vary; WHO International Health Regulations (IHR) require reporting of events that may constitute public health emergencies of international concern (PHEIC) [ESTABLISHED].

## 5. Modeling Epidemics

### 5.1 Compartmental Models

**SIR model**: Susceptible → Infectious → Recovered; differential equations describe transitions; predicts epidemic curve and final size [ESTABLISHED]. **SEIR**: adds Exposed (latent) compartment for incubation period [ESTABLISHED]. **SIS**: Susceptible → Infectious → Susceptible for diseases without lasting immunity (e.g., gonorrhea) [ESTABLISHED]. **MSIR**: adds Mortality compartment [ESTABLISHED].

**Parameters**: β (transmission rate), γ (recovery rate); R0 = β/γ·(duration of infectiousness) [ESTABLISHED]. Models can include age structure, spatial structure, vaccination, interventions [ESTABLISHED].

### 5.2 Agent-Based Models

Simulate individual agents with specific behaviors, contacts, and states; capture heterogeneity and network effects; computationally intensive but more realistic [ESTABLISHED]. **Applications**: policy evaluation, intervention design, understanding superspreading [ESTABLISHED].

### 5.3 Network Models

Model contact networks explicitly; capture clustering, degree distribution, superspreading; explain why R0 alone is insufficient to predict epidemic size [ESTABLISHED]. **Scale-free networks** (few highly connected hubs) facilitate rapid spread; **small-world networks** balance clustering and shortcuts [ESTABLISHED].

### 5.4 Stochastic vs. Deterministic Models

**Deterministic**: continuous equations; smooth trajectories; appropriate for large populations [ESTABLISHED]. **Stochastic**: discrete events; captures extinction probability, stochastic fade-out; essential for small outbreaks and early phases [ESTABLISHED].

## 6. Spatial Epidemiology

### 6.1 Spatial Patterns

Epidemics show spatial clustering due to local transmission, environmental factors, and human mobility [ESTABLISHED]. **GIS** maps case locations; **spatial statistics** (Moran's I, Getis-Ord Gi*) identify clusters [ESTABLISHED]. **Kernel density estimation** smooths case distributions [ESTABLISHED].

### 6.2 Spatial Diffusion

Epidemics spread through space via: expansion diffusion (contiguous spread), relocation diffusion (long-distance jumps via travel), hierarchical diffusion (spread through cities) [ESTABLISHED]. **Travel networks** and human mobility data (mobile phones, flight data) inform spread models [ESTABLISHED].

### 6.3 Spatial Modeling

**Metapopulation models**: subpopulations connected by migration; capture spatial heterogeneity [ESTABLISHED]. **Individual-based spatial models**: simulate movement and contact in space [ESTABLISHED]. **Phylogeography**: infers spatial spread from genetic data (Chapter 114) [ESTABLISHED].

## 7. Endemic Diseases and Elimination

### 7.1 Endemicity

**Endemic**: disease consistently present in a population at baseline level; **hyperendemic**: high constant prevalence; **holoendemic**: infection affects most of population from early childhood [ESTABLISHED]. **Examples**: malaria in sub-Saharan Africa, TB globally, HIV in sub-Saharan Africa, hepatitis B in Asia [ESTABLISHED].

**Elimination**: reduction to zero cases in a defined area; **eradication**: global elimination (only smallpox achieved) [ESTABLISHED]. **Elimination strategies**: vaccination, vector control, treatment, surveillance [ESTABLISHED].

### 7.2 Disease Dynamics in Endemic Settings

Endemic diseases reach equilibrium through balance of transmission, immunity, birth/death, and interventions [ESTABLISHED]. **Immunity wanes** (e.g., pertussis, COVID-19) creating periodic epidemics [ESTABLISHED]. **Seasonality**: influenza, RSV, rotavirus show seasonal patterns; malaria transmission depends on temperature and rainfall [ESTABLISHED].

## 8. Emerging and Re-emerging Diseases

### 8.1 Drivers of Emergence

**Zoonotic spillover**: habitat destruction, wildlife trade, agriculture increase human-animal contact [ESTABLISHED]. **Globalization**: travel and trade spread pathogens rapidly [ESTABLISHED]. **Climate change**: alters vector ranges, seasonality, and pathogen survival [ESTABLISHED]. **Antimicrobial resistance**: evolution of resistant pathogens [ESTABLISHED]. **Urbanization**: dense populations facilitate transmission [ESTABLISHED].

### 8.2 Examples

**COVID-19**: SARS-CoV-2 pandemic; rapid global spread; multiple variants; vaccination and non-pharmaceutical interventions [ESTABLISHED]. **Ebola**: repeated outbreaks in Africa; high mortality; vaccine development [ESTABLISHED]. **Zika**: mosquito-borne; congenital microcephaly [ESTABLISHED]. **Mpox**: re-emerged globally in 2022 [ESTABLISHED]. **Antimicrobial-resistant pathogens**: CRE, MRSA, drug-resistant TB [ESTABLISHED].

## 9. Public Health Interventions

### 9.1 Non-Pharmaceutical Interventions (NPIs)

**Isolation**: separating infected individuals; **quarantine**: restricting movement of exposed individuals; **social distancing**: reducing contact rates; **masking**: reducing droplet/aerosol transmission; **travel restrictions**: limiting spread between regions [ESTABLISHED].

### 9.2 Pharmaceutical Interventions

**Vaccination**: induces immunity; reduces transmission and disease severity; herd immunity effects [ESTABLISHED]. **Antivirals**: reduce infectious period and severity; **antibiotics**: treat bacterial infections; **prophylaxis**: prevent infection in high-risk groups [ESTABLISHED].

### 9.3 Evaluation

**Interrupted time series**, **difference-in-differences**, **randomized controlled trials** evaluate intervention effectiveness [ESTABLISHED]. **Cost-effectiveness analysis** guides resource allocation [ESTABLISHED].

## 10. Special Populations and Settings

### 10.1 Healthcare-Associated Epidemiology

Hospital-acquired infections (HAIs) have distinct epidemiology: patients are immunocompromised, invasive devices breach barriers, antibiotic use selects for resistance, and crowding facilitates transmission [ESTABLISHED]. Surveillance systems (NHSN, ECDC) track HAI rates; outbreak investigation in hospitals focuses on environmental reservoirs, contaminated equipment, and healthcare worker colonization [ESTABLISHED]. Antimicrobial stewardship and infection control bundles reduce HAI rates [ESTABLISHED].

### 10.2 Maternal and Child Health

Infectious diseases disproportionately affect pregnant women and children: neonatal sepsis, congenital infections (rubella, CMV, Zika, toxoplasmosis), childhood vaccine-preventable diseases (measles, pertussis, polio) [ESTABLISHED]. Maternal immunization protects both mother and infant through transplacental antibodies and breast milk [ESTABLISHED].

### 10.3 Immunocompromised Populations

HIV/AIDS, chemotherapy, transplant recipients, and biologic therapy patients are vulnerable to opportunistic infections (Pneumocystis, CMV, Aspergillus, NTM) [ESTABLISHED]. Prophylaxis, vaccination, and infection control are critical [ESTABLISHED]. Epidemiology in this population differs: higher attack rates, atypical presentations, longer infectious periods [ESTABLISHED].

### 10.4 Refugee and Displaced Populations

Crowded living conditions, poor sanitation, limited healthcare access, and malnutrition create high risk for infectious diseases (cholera, measles, TB, hepatitis) [ESTABLISHED]. Outbreaks in refugee camps require rapid response: vaccination campaigns, water/sanitation improvements, case isolation [ESTABLISHED].

## 11. Data Sources and Surveillance Infrastructure

### 11.1 Disease Notification Systems

Notifiable disease systems require healthcare providers and laboratories to report specific diseases to public health authorities [ESTABLISHED]. **Examples**: CDC National Notifiable Diseases Surveillance System (NNDSS) in US; WHO International Health Regulations (IHR) for global reporting [ESTABLISHED]. **Challenges**: underreporting, reporting delays, inconsistent case definitions [ESTABLISHED].

### 11.2 Digital Epidemiology

**Syndromic surveillance**: monitors electronic health records, over-the-counter drug sales, school absenteeism, emergency department visits for early outbreak detection [ESTABLISHED]. **Internet-based surveillance**: Google Flu Trends (failed due to algorithm drift), HealthMap (news and social media monitoring), ProMED-mail (proactive reporting) [ESTABLISHED]. **Wastewater surveillance**: SARS-CoV-2, polio, influenza RNA in wastewater provides population-level early warning [ESTABLISHED].

### 11.3 Genomic Surveillance Infrastructure

National and international genomic surveillance networks sequence pathogens for outbreak detection and tracking: PulseNet (foodborne), GISAID (influenza, SARS-CoV-2), Global Microbial Identifier (GMI) [ESTABLISHED]. **Challenges**: data sharing governance, standardization, capacity in LMICs [ESTABLISHED].

### 11.4 Mathematical Modeling Infrastructure

Modeling consortia (Imperial College London, IHME, CDC, WHO) develop and maintain epidemic models for policy guidance [ESTABLISHED]. **Real-time modeling**: during COVID-19, models informed policy decisions with uncertainty quantification [ESTABLISHED]. **Challenges**: model complexity, parameter uncertainty, communication of uncertainty [ESTABLISHED].

## 12. Mathematical Models and Their Applications

### 12.1 Deterministic Models

**SIR/SEIR models**: differential equations describe population dynamics; predict epidemic curves and final sizes [ESTABLISHED]. **Extensions**: age-structured, spatially explicit, metapopulation, network models [ESTABLISHED]. **Applications**: policy evaluation, intervention design, forecasting [ESTABLISHED].

### 12.2 Stochastic Models

**Individual-based models**: simulate discrete events; capture extinction probability and stochastic fade-out [ESTABLISHED]. **Markov chain models**: state transitions with probabilities; flexible for complex dynamics [ESTABLISHED]. **Applications**: small outbreaks, early epidemic phases, rare events [ESTABLISHED].

### 12.3 Agent-Based Models

Simulate individual agents with specific behaviors, contacts, and states; capture heterogeneity and network effects [ESTABLISHED]. **Applications**: evaluating interventions, understanding superspreading, policy scenarios [ESTABLISHED]. **Challenges**: computational intensity, parameter estimation, validation [ESTABLISHED].

### 12.4 Real-Time Modeling

During outbreaks, models are updated in real-time with new data; ensemble models combine multiple approaches; uncertainty quantification communicates confidence [ESTABLISHED]. **COVID-19**: modeling consortia (Imperial College, IHME, CDC) informed policy with daily forecasts [ESTABLISHED].

## 13. Worked Example: Investigating a Restaurant-Associated Outbreak

### 13.1 Scenario and Initial Data

A local health department receives reports of gastroenteritis among diners at a single restaurant over one weekend; 40 illnesses are reported among an estimated 220 patrons (attack rate ≈ 18%) [ESTABLISHED]. Stool cultures confirm *Salmonella* Enteritidis in 12 cases, and the investigation proceeds through the standard outbreak steps (Section 3) with quantitative analysis at each stage [ESTABLISHED].

### 13.2 Descriptive Epidemiology: Person, Place, Time

An epidemic curve plotting illness onset times reveals a point-source pattern: cases rise sharply to a peak on day 2 and decline over 4–5 days, consistent with a single exposure event rather than ongoing transmission [ESTABLISHED]. The incubation period for *Salmonella* (typically 6–72 h, median ~12–36 h) places exposure at a common meal—likely the Friday dinner service [ESTABLISHED]. Attack rates stratified by food item identify a strong association: diners who consumed the hollandaise sauce–tossed salad show an attack rate of 45% versus 8% among those who did not (risk ratio ≈ 5.6) [ESTABLISHED]. Stratification by food item is the analytical core of a **retrospective cohort study**: because the entire exposed population (dining party) can be enumerated, attack rates by exposure directly estimate relative risk without a separate control group [ESTABLISHED].

### 13.3 Analytical Epidemiology: Strengthening the Association

A case–control study within the cohort confirms the association: cases are 6× more likely to have eaten the implicated item after adjusting for other exposures (Section 3) [ESTABLISHED]. Dose–response analysis strengthens causal inference—diners consuming larger portions show higher attack rates, a pattern difficult to explain by confounding [ESTABLISHED]. Environmental health inspection finds temperature-abuse logs showing the sauce held at 12 °C for 4 h, within *Salmonella*'s growth range; the implicated egg-based emulsion was the likely vehicle [ESTABLISHED]. Laboratory confirmation via pulsed-field gel electrophoresis (PFGE) or whole-genome sequencing (Chapter 114) links clinical isolates to the food/environmental isolate, closing the epidemiological loop [ESTABLISHED].

### 13.4 Quantitative Reasoning: Attack Rates, Relative Risk, and Population Impact

The worked numbers illustrate key calculations [ESTABLISHED]. The **attack rate** in the exposed group (45%) versus unexposed (8%) yields a relative risk of 5.6, indicating a strong association [ESTABLISHED]. The **population attributable fraction**—the proportion of cases that would not have occurred without the exposure—approximates (45% − 8%)/45% ≈ 82%, supporting the implicated item as the principal vehicle [ESTABLISHED]. If the restaurant served ~1,000 patrons that weekend and 18% fell ill, the estimated total cases (~180) far exceed the 40 reported, illustrating **under-ascertainment**: mild cases never seek care, and stool testing captures only a fraction of infections (Section 4) [ESTABLISHED]. This gap between reported and true cases is why surveillance counts are treated as a lower bound and why adjustments for care-seeking and testing rates inform burden estimates (Chapter 115) [ESTABLISHED].

### 13.5 Interventions and Secondary Prevention

Immediate control measures follow confirmation: removal of the implicated item, discard of implicated product, correction of temperature-control failures, and exclusion of ill food handlers pending clearance per jurisdictional rules (Section 9) [ESTABLISHED]. Because *Salmonella* can be transmitted person-to-person, contacts of confirmed cases are advised on hygiene; secondary cases, if any, appear in the epidemic curve as a second wave 1–2 incubation periods after the primary peak [ESTABLISHED]. Communication to the public balances transparency with the risk of unnecessary avoidance of the venue, guided by the actual risk period and product involved [ESTABLISHED].

### 13.6 Lessons Generalizable to Other Outbreaks

This example demonstrates principles applicable across pathogens and settings (Section 10) [ESTABLISHED]. **Enumerate the exposed cohort early**—restaurant reservations or event attendee lists enable cohort studies that are statistically efficient and free of selection bias. **Stratify by food and water exposures systematically** rather than testing only suspected items, which risks missing the true vehicle. **Combine epidemiological and laboratory evidence**: the epidemiological link identifies the source; genomics confirms it (Chapter 114) [ESTABLISHED]. **Account for under-ascertainment** when projecting impact or designing interventions [ESTABLISHED]. **Document food-safety system failures** (temperature logs, handler practices) because the outbreak's root cause is usually a breakdown in a control point, not the pathogen's arrival [ESTABLISHED].

## 14. Surveillance Systems: Architecture, Types, and Data Flow

### 14.1 The Purpose and Design of Surveillance

Surveillance is the systematic collection, analysis, and dissemination of health data to guide public health action (Section 4) [ESTABLISHED]. Effective surveillance systems are designed around specific questions: detect outbreaks early, monitor trends, evaluate interventions, and allocate resources [ESTABLISHED]. The architecture involves: (i) **data sources**—laboratory reports, clinician notifications, hospital discharge data, pharmacy records, environmental sampling; (ii) **reporting mechanisms**—mandatory notifiable disease lists, sentinel surveillance networks, electronic health record extraction; (iii) **analysis**—descriptive statistics, aberration detection algorithms, spatial-temporal clustering; and (iv) **dissemination**—bulletins, alerts, dashboards for decision-makers [ESTABLISHED].

### 14.2 Types of Surveillance Systems

| Type | Mechanism | Strengths | Limitations |
|---|---|---|---|
| Passive surveillance | Mandatory/voluntary case reporting | Broad coverage; low cost | Under-ascertainment; reporting delays; variable completeness |
| Sentinel surveillance | Designated sites report consistently | Higher quality; representative | Limited geographic coverage; selection bias |
| Syndromic surveillance | Real-time symptom/visit data | Earliest signal; captures pre-diagnostic cases | Low specificity; requires sophisticated algorithms |
| Laboratory surveillance | Confirmed pathogen identification | High specificity; strain typing | Delayed; misses mild/untested cases |
| Wastewater surveillance | Pathogen detection in sewage | Population-level; no individual testing; early warning | Cannot identify individuals; dilution effects; variable shedding |
| Genomic surveillance | Sequence-based tracking | High resolution; transmission chains | Requires sequencing infrastructure; data-sharing governance |

### 14.3 Notifiable Disease Systems

Most jurisdictions maintain lists of **notifiable diseases**—conditions that clinicians and laboratories must report to public health authorities [ESTABLISHED]. The lists vary by country and reflect local priorities; core lists typically include measles, tuberculosis, HIV/AIDS, and foodborne pathogens like *Salmonella* and *Listeria* [ESTABLISHED]. Reporting timeliness varies: some conditions require immediate notification (e.g., suspected anthrax, viral hemorrhagic fever), others weekly or monthly summaries [ESTABLISHED]. The tension between rapid notification and diagnostic certainty is managed through "suspect" and "confirmed" case categories, allowing action on incomplete information while reserving definitive classification for confirmed cases (Section 4) [ESTABLISHED].

### 14.4 Wastewater Surveillance: A Case Study in Novel Data Streams

Wastewater-based epidemiology monitors pathogens or biomarkers in sewage to estimate community-level infection prevalence without individual testing [ESTABLISHED]. The COVID-19 pandemic demonstrated its value: SARS-CoV-2 RNA concentrations in wastewater preceded clinical case surges by days to weeks, providing early warning and tracking variants [ESTABLISHED]. The method exploits that infected individuals shed pathogen nucleic acids in feces regardless of symptom status; quantitative PCR or sequencing of wastewater samples estimates community prevalence [ESTABLISHED]. Limitations include: dilution in large sewer sheds, variable shedding kinetics, decay during transport, and the inability to identify individuals or risk factors (Section 4) [ESTABLISHED]. The approach is now being extended to influenza, RSV, poliovirus, and antimicrobial resistance genes (Chapter 115) [EMERGING].

### 14.5 Data Integration and the Surveillance Pipeline

Modern surveillance increasingly integrates multiple data streams—laboratory, syndromic, wastewater, genomic—into unified platforms [ESTABLISHED]. Machine-learning algorithms flag aberrations in real time; genomic data add strain-level resolution; wastewater provides unbiased population sampling [EMERGING]. The challenge is **data governance**: integrating health data raises privacy concerns, requires interoperability standards, and demands that surveillance systems balance individual rights with collective benefit (Section 4; Chapter 117) [ESTABLISHED]. Timeliness is paramount: the value of surveillance decays rapidly with delay; systems that report in days rather than weeks enable effective response (Section 5) [ESTABLISHED].

### 14.6 Evaluating Surveillance Quality

Surveillance systems should be evaluated on: **sensitivity** (proportion of true cases detected), **timeliness** (speed from onset to report), **representativeness** (does the sample reflect the population?), and **actionability** (does the data trigger useful response?) [ESTABLISHED]. Under-ascertainment is systematic—mild cases, marginalized populations, and regions with weak health systems are underrepresented; adjustments for care-seeking and testing rates improve burden estimates (Section 4) [ESTABLISHED]. Surveillance is ultimately only as good as the public health response it enables: data without action is merely documentation [ESTABLISHED].

## 15. Conclusion / Synthesis

Infectious disease epidemiology provides the framework for understanding and controlling pathogen spread. Transmission dynamics determine epidemic potential; R0 and generation time quantify spread; outbreak investigation identifies sources and modes; surveillance detects cases; models predict trajectories; and interventions break transmission chains. The integration of epidemiological data with microbiological characterization (genomics, phylogenetics, Chapter 114) creates a powerful toolkit for outbreak response. As emerging threats (pandemics, antimicrobial resistance, climate change) challenge global health, epidemiological methods remain essential for detection, prediction, and control.

## Cross-References

- Chapter 114 (Molecular Epidemiology and Phylodynamics; MMC-24-114) — genomic epidemiology
- Chapter 115 (Antimicrobial Resistance and Public Health; MMC-24-115) — AMR epidemiology
- Virology (Part V, Divisions 11–13) — viral transmission and pathogenesis
- Chapter 78 (Gram-Negative Bacterial Pathogens; MMC-15-078) — bacterial disease epidemiology
- Veterinary Epidemiology and Health (Part XIX, Division 44) — animal disease epidemiology
- Infection Prevention and Control (Public Health Microbiology division) — healthcare epidemiology

## References / Further Reading

- Anderson, R.M., May, R.M. *Infectious Diseases of Humans: Dynamics and Control*, Oxford University Press, 1991.
- Keeling, M.J., Rohani, P. *Modeling Infectious Diseases in Humans and Animals*, Princeton University Press, 2008.
- Fraser, C., Cummings, D.A.T., Klinkenberg, D., Burke, D.S., Ferguson, N.M. "Factors that make an infectious disease outbreak controllable." *Proc. Natl. Acad. Sci. USA* 101: 6146–6151, 2004.
- Lloyd-Smith, J.O. et al. "Superspreading and the effect of individual variation on disease emergence." *Nature* 438: 355–359, 2005.
- Wallinga, J., Lipsitch, M. "How generation intervals shape the relationship between growth rates and reproductive numbers." *Proc. R. Soc. B* 274: 599–604, 2007.
- Gostic, K.M. et al. "Practical considerations for measuring the effective reproductive number, Rt." *PLoS Comput. Biol.* 16: e1008409, 2020.
- WHO. *International Health Regulations (2005)*, 3rd ed., World Health Organization, 2016.
- CDC. *Principles of Epidemiology*, 6th ed., Centers for Disease Control and Prevention, 2023.
- Haydon, D.T., Galvani, A.P. "Optimal design of questions for contact tracing of infectious diseases." *Proc. R. Soc. B* 280: 20133144, 2013.
- Peak, C.M. et al. "Widespread SARS-CoV-2 transmission in white-tailed deer throughout northern Illinois." *Nat. Microbiol.* 8: 426–436, 2023.
