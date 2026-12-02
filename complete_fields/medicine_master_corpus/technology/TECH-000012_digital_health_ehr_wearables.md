---
title: "TECH-000012 — Digital Health: EHRs, Wearables, and Health Data"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000012_digital_health_ehr_wearables.md
document_type: reference
last_reviewed: 2026-11-30
challenges: "cost ($ billions for large hospital systems), usability issues (alert fatigue, documentation burden), interoperability gaps, and \"note bloat\" (copy-forward errors). The 21st Century Cures Act (US, 2016) mandates information blocking prohibitions and patient data access."
---
# TECH-000012 — Digital Health: EHRs, Wearables, and Health Data

- **Archive:** technology
- **Category:** health information technology
- **Status:** complete
- **Approx. words:** 900

## Overview

Digital health encompasses electronic health records (EHRs), health information exchange, wearable devices, mobile health apps, telemedicine, and health data analytics. The digitization of health data enables coordinated care, population health management, clinical research, and patient engagement — while raising challenges of privacy, interoperability, and data quality.

## Electronic health records (EHRs)

EHRs replaced paper records with digital documentation of patient encounters, medications, results, and clinical notes. Major systems: Epic, Cerner (Oracle Health), MEDITECH, athenahealth (US); varied systems globally. EHRs enable:

- **Clinical documentation:** structured notes, orders, results — improving completeness and accessibility.
- **Decision support:** drug interaction alerts, clinical guidelines, order sets — reducing errors.
- **Population health:** registries, quality reporting, risk stratification.
- **Research:** real-world data for observational studies.
- **Patient access:** portals for test results, messaging, appointment scheduling.

**Challenges:** cost ($ billions for large hospital systems), usability issues (alert fatigue, documentation burden), interoperability gaps, and "note bloat" (copy-forward errors). The 21st Century Cures Act (US, 2016) mandates information blocking prohibitions and patient data access.

## Health information exchange (HIE)

HIEs enable sharing of patient data across organizations — critical for care coordination, emergency access, and public health surveillance. Models vary: centralized (state/regional HIEs), federated (peer-to-peer), and hybrid. FHIR (Fast Healthcare Interoperability Resources) is the emerging standard for API-based data exchange — replacing legacy HL7 v2 messaging.

## Wearable devices and remote monitoring

Consumer and medical wearables continuously monitor health metrics:

- **Activity/fitness:** step count, heart rate, sleep tracking (Fitbit, Apple Watch, Garmin).
- **Cardiac:** ECG (Apple Watch, AliveCor), AFib detection, continuous heart rate.
- **Glucose monitoring:** continuous glucose monitors (CGM) for diabetes — Dexcom, FreeStyle Libre.
- **Blood pressure:** cuffless BP estimation (research stage).
- **Respiratory:** SpO2, respiratory rate (Apple Watch, Oura).
- **Sleep:** sleep stages, apnea detection.

**Clinical applications:** remote patient monitoring (RPM) for chronic disease — hypertension, diabetes, heart failure, COPD — reduces hospitalizations and improves outcomes. CMS reimburses RPM in the US.

## Mobile health (mHealth) apps

Thousands of health apps cover medication reminders, symptom tracking, mental health (Headspace, Calm), chronic disease management (mySugr for diabetes), and fitness. Challenges: evidence of efficacy is limited for most apps; privacy concerns (data sharing with third parties); regulatory classification (medical device vs. wellness app).

## Health data analytics

- **Population health:** claims data, EHR data, and public health surveillance for disease monitoring, outbreak detection, quality measurement.
- **Predictive analytics:** readmission risk, deterioration prediction, disease risk stratification.
- **Real-world evidence:** EHR and claims data complement clinical trials — post-market surveillance, comparative effectiveness.
- **Genomics integration:** linking genomic data to clinical phenotypes (UK Biobank, All of Us).

## Privacy and security

Health data is highly sensitive — breaches expose patients to discrimination, identity theft, and insurance discrimination. Regulations: HIPAA (US, 1996, updated 2009/2013/2021), GDPR (EU), and national equivalents. Security challenges: ransomware attacks on hospitals, insider threats, and the tension between data utility and privacy. De-identification and differential privacy are emerging techniques.

## Cross-references

- TECH-000007 (AI), TECH-000008 (telemedicine), GLOB-000009 (health workforce)
- Domain 86–90, Domain 91–95

## Sources

ONC Health IT certification; HIMSS digital health definitions; FDA digital health guidance; Pew Research mobile health studies; FHIR standard documentation (HL7); ONC interoperability rules; studies on RPM clinical outcomes.

## Key dates and figures

- **1960s:** First hospital information systems; MUMPS/Epic predecessors.
- **1990s:** EHR adoption begins; HIPAA enacted (1996).
- **2009:** HITECH Act — US EHR incentive program; Meaningful Use.
- **2015:** FHIR standard released — API-based interoperability.
- **2016:** 21st Century Cures Act — information blocking prohibitions.
- **2018:** Apple Watch ECG cleared by FDA — first consumer wearable medical device.
- **2020:** COVID-19 accelerates telehealth and RPM adoption.
- **2021:** ONC interoperability rules; TEFCA launched.
- **2020s:** AI scribes (Nuance DAX), ambient documentation mainstream.

~95% of US hospitals have EHRs; ~$30 billion spent on EHR implementation. Interoperability remains fragmented — FHIR adoption growing but legacy HL7 v2 persists. >100 million wearable devices sold annually. Remote patient monitoring reduces heart failure hospitalizations ~20–30% in trials.

## Interoperability and privacy

Health information exchange (HIE) enables care coordination across organizations — critical for emergency access and public health surveillance. FHIR (Fast Healthcare Interoperability Resources) is the emerging API standard replacing legacy HL7 v2 messaging. Privacy regulations (HIPAA, GDPR) govern health data; de-identification and differential privacy are emerging techniques. The 21st Century Cures Act (US) prohibits information blocking and mandates patient data access. Security challenges include ransomware attacks on hospitals and insider threats.
