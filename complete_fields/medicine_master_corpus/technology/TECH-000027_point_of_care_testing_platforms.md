---
title: "TECH-000027 — Point-of-Care Testing"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000027_point_of_care_testing_platforms.md
document_type: reference
last_reviewed: 2026-11-30
lateral_flow_immunoassays_lfia: "the dominant POCT format — capillary-driven sample flow through nitrocellulose membrane with antibody/antigen capture lines producing visual color change. Pregnancy tests, rapid strep, malaria, HIV, COVID-19 antigen, and drug-of-abuse screens all use LFIA. Read by eye (subjective) or reflectance photometry (objective)."
microfluidic_lab_on_chip: "miniaturized fluid handling integrating sample preparation, amplification, and detection — enabling multiplexed molecular tests (e.g., respiratory panels detecting 20+ pathogens simultaneously). Droplet digital PCR and lab-on-a-chip devices extend POCT to nucleic acid testing."
biosensors: "electrochemical (glucose meters — glucose oxidase on screen-printed electrodes), optical (SPR, fluorescence), and piezoelectric sensors. Glucose meters remain the most widely used POCT device globally — billions of tests annually."
near_patient_analyzers: "benchtop/handheld chemistry analyzers (i-STAT, Piccolo Xpress) measure electrolytes, blood gases, cardiac markers, coagulation — cartridge-based reagent systems delivering lab-quality results in 2–15 minutes. Blood gas analyzers are standard in ICUs and emergency departments."
molecular_poct: "nucleic acid amplification tests (NAAT) — PCR-based (GeneXpert, Cepheid) and isothermal amplification (LAMP) — detect pathogens at point of care. COVID-19 NAAT demonstrated feasibility at scale; GeneXpert runs tuberculosis, influenza, RSV, STI panels."
urinalysis: "dipstick (chemical pads for pH, protein, glucose, ketones, blood, nitrite, leukocyte esterase) plus microscopy — rapid screening for UTI, diabetes, renal disease."
blood_gas_and_co_oximetry: "pH, pO₂, pCO₂, bicarbonate, electrolytes, lactate, carboxyhemoglobin — critical for ICU and emergency management."
---
# TECH-000027 — Point-of-Care Testing

- **Archive:** technology
- **Category:** diagnostics — point-of-care testing (POCT)
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000015 (POCT overview), TEST-000011–000018 (lab tests), DISEASE emergency/infectious records

## Overview

TECH-000015 surveys POCT broadly; this record examines the technology platforms, test categories, regulatory framework, quality assurance, and clinical integration challenges of near-patient testing. POCT brings laboratory analysis to the bedside, clinic, ambulance, pharmacy, or home — delivering results in minutes rather than hours or days. The trade-off is analytical performance: POCT devices typically offer lower sensitivity/specificity, narrower measuring ranges, and less standardization than central laboratory methods — making appropriate test selection and quality management critical.

## Technology platforms

**Lateral flow immunoassays (LFIA):** the dominant POCT format — capillary-driven sample flow through nitrocellulose membrane with antibody/antigen capture lines producing visual color change. Pregnancy tests, rapid strep, malaria, HIV, COVID-19 antigen, and drug-of-abuse screens all use LFIA. Read by eye (subjective) or reflectance photometry (objective).

**Microfluidic lab-on-chip:** miniaturized fluid handling integrating sample preparation, amplification, and detection — enabling multiplexed molecular tests (e.g., respiratory panels detecting 20+ pathogens simultaneously). Droplet digital PCR and lab-on-a-chip devices extend POCT to nucleic acid testing.

**Biosensors:** electrochemical (glucose meters — glucose oxidase on screen-printed electrodes), optical (SPR, fluorescence), and piezoelectric sensors. Glucose meters remain the most widely used POCT device globally — billions of tests annually.

**Near-patient analyzers:** benchtop/handheld chemistry analyzers (i-STAT, Piccolo Xpress) measure electrolytes, blood gases, cardiac markers, coagulation — cartridge-based reagent systems delivering lab-quality results in 2–15 minutes. Blood gas analyzers are standard in ICUs and emergency departments.

**Molecular POCT:** nucleic acid amplification tests (NAAT) — PCR-based (GeneXpert, Cepheid) and isothermal amplification (LAMP) — detect pathogens at point of care. COVID-19 NAAT demonstrated feasibility at scale; GeneXpert runs tuberculosis, influenza, RSV, STI panels.

**Urinalysis:** dipstick (chemical pads for pH, protein, glucose, ketones, blood, nitrite, leukocyte esterase) plus microscopy — rapid screening for UTI, diabetes, renal disease.

**Blood gas and co-oximetry:** pH, pO₂, pCO₂, bicarbonate, electrolytes, lactate, carboxyhemoglobin — critical for ICU and emergency management.

## Clinical applications

**Emergency and critical care:** troponin (rule-out MI), blood gas analysis, lactate, glucose, coagulation (INR for warfarin dosing), and ultrasound-guided procedures dominate acute POCT.

**Infectious disease:** rapid strep, influenza/COVID-19, malaria, HIV, syphilis, hepatitis — particularly valuable where laboratory turnaround would delay isolation, treatment, or contact tracing. TB diagnostics in resource-limited settings depend heavily on GeneXpert.

**Chronic disease management:** home glucose monitoring, INR self-testing for anticoagulated patients, HbA1c point-of-care for diabetes follow-up.

**Screening and prevention:** lipid panels, HbA1c, blood pressure, and wellness panels at pharmacies and community settings.

**Perioperative:** preoperative Hb, pregnancy testing, glucose monitoring.

## Regulatory framework

POCT devices are regulated as in vitro diagnostics (IVDs). In the US, FDA oversight varies by complexity — waived tests (CLIA-waived: pregnancy, glucose, urinalysis) require minimal quality control; moderate/high-complexity tests require laboratory certification under CLIA. The CLIA-waived category enables POCT in non-laboratory settings (clinics, pharmacies, homes) but constrains test complexity. Internationally, CE marking under EU IVDR and national regulations (TGA, MHRA, NMPA) apply similar risk-tiered frameworks.

## Quality assurance and limitations

POCT introduces preanalytical vulnerabilities absent in central labs: sample collection by non-laboratory staff, improper storage, inadequate training, and environmental extremes (temperature, humidity, altitude). Quality control requires daily/weekly verification, external quality assessment (proficiency testing), and competency assessment of operators. Test selection must balance clinical need against analytical performance — POCT is appropriate when rapid results change immediate management, not as a replacement for laboratory testing where accuracy is paramount.

**Analytical limitations:** narrower measuring ranges (hemoglobin, glucose extremes), matrix effects (hematocrit, lipemia, icterus), hook effects (falsely low results at very high analyte concentrations in immunoassays), and calibration drift. POCT results should be confirmed by laboratory testing when results are unexpected or clinically critical.

## Global health impact and access

POCT is transformative in resource-limited settings where central laboratories are unavailable or distant. The WHO ASSURED criteria (Affordable, Sensitive, Specific, User-friendly, Rapid and robust, Equipment-free, Deliverable) guide POCT development for global health — malaria rapid diagnostic tests, HIV self-tests, and TB molecular assays have revolutionized disease control in sub-Saharan Africa and Southeast Asia. Challenges include temperature stability (reagents degrade outside 2–30°C), supply chain fragility, and the need for training non-laboratory personnel. POCT quality assurance programs — external quality assessment schemes, competency testing — are essential where laboratory oversight is limited. The COVID-19 pandemic demonstrated both the power and the pitfalls of mass POCT deployment: antigen tests enabled widespread screening but variable sensitivity led to false reassurance and continued transmission.

## Sources

Price CP, "Principles and practice of point-of-care testing"; CAP (College of American Pathologists) POCT guidelines; CLIA regulations (42 CFR 493); FDA IVD guidance; WHO POCT for infectious diseases guidelines; Clinical and Laboratory Standards Institute (CLSI) POCT standards (POCT01, POCT02).
