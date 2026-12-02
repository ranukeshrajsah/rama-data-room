---
title: "TECH-000026 — Wearable Sensors and Continuous Glucose Monitoring"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000026_wearable_sensors_and_cgm.md
document_type: reference
last_reviewed: 2026-11-30
photoplethysmography_ppg: "optical heart rate and SpO₂ measurement from green/red/infrared LEDs detecting blood-volume pulsations in capillaries. PPG is the core of smartwatch heart rate, AF detection (irregular pulse notifications), and sleep staging. Accuracy degrades with motion, skin tone (melanin absorbs green light — performance gaps documented), poor perfusion, and tattooing."
electrocardiography_ecg: "single-lead ECG from wearable electrodes (Apple Watch, KardiaMobile) enables rhythm assessment — AFib detection, QT monitoring, ischemia screening (limited). Clinical-grade 12-lead remains the diagnostic standard."
accelerometry: "3-axis accelerometers measure movement, posture, falls, and activity — foundation of step counting, sleep staging, seizure detection (accelerometer + EDA), and fall detection for elderly care."
electrodermal_activity_eda: "skin conductance reflects sympathetic arousal — used in stress research and seizure prediction."
temperature: "skin temperature sensors detect fever, ovulation, and infection prodrome (COVID-19 wearable studies showed temperature + HR elevation preceded symptoms)."
ballistocardiography_and_bioimpedance: emerging non-contact methods measure cardiac output and body composition from mattress/scale sensors.
---
# TECH-000026 — Wearable Sensors and Continuous Glucose Monitoring

- **Archive:** technology
- **Category:** digital health — wearable biosensors
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000012 (digital health), TECH-000025 (telemedicine/RPM), PHYS glucose physiology

## Overview

Wearable medical sensors transform episodic clinical measurement into continuous physiologic monitoring. Two technologies dominate: consumer/research wearables (smartwatches, chest straps, rings) measuring heart rate, heart rate variability, SpO₂, temperature, activity, and sleep — and continuous glucose monitors (CGMs) measuring interstitial glucose every 1–5 minutes. Together they enable disease detection, chronic disease management, and research-grade digital biomarkers — shifting medicine from snapshots to trajectories.

## Sensor technologies

**Photoplethysmography (PPG):** optical heart rate and SpO₂ measurement from green/red/infrared LEDs detecting blood-volume pulsations in capillaries. PPG is the core of smartwatch heart rate, AF detection (irregular pulse notifications), and sleep staging. Accuracy degrades with motion, skin tone (melanin absorbs green light — performance gaps documented), poor perfusion, and tattooing.

**Electrocardiography (ECG):** single-lead ECG from wearable electrodes (Apple Watch, KardiaMobile) enables rhythm assessment — AFib detection, QT monitoring, ischemia screening (limited). Clinical-grade 12-lead remains the diagnostic standard.

**Accelerometry:** 3-axis accelerometers measure movement, posture, falls, and activity — foundation of step counting, sleep staging, seizure detection (accelerometer + EDA), and fall detection for elderly care.

**Electrodermal activity (EDA):** skin conductance reflects sympathetic arousal — used in stress research and seizure prediction.

**Temperature:** skin temperature sensors detect fever, ovulation, and infection prodrome (COVID-19 wearable studies showed temperature + HR elevation preceded symptoms).

**Ballistocardiography and bioimpedance:** emerging non-contact methods measure cardiac output and body composition from mattress/scale sensors.

## Continuous glucose monitoring

CGMs measure glucose in interstitial fluid via glucose oxidase or fluorescence-based sensors. Three generations:

- **Dexcom G6/G7:** real-time CGM, factory-calibrated, 10-day wear, smartphone integration, no fingerstick confirmation required for treatment decisions (G7 15-day wear, non-adjunct labeling).
- **Abbott FreeStyle Libre:** flash CGM — scan-to-read (Libre 2/3 add real-time alerts), 14-day wear, lower cost.
- **Medtronic Guardian:** integrated with insulin pumps for automated insulin delivery (AID/hybrid closed-loop systems — Tandem t:slim, Omnipod 5).

CGM metrics have transformed diabetes management: **time in range (TIR, 70–180 mg/dL)** is now the primary glycemic metric alongside HbA1c; **glycemic variability** (coefficient of variation) measures glucose stability; **ambulatory glucose profile (AGP)** reports standardize CGM data. CGMs are reimbursed for insulin-treated patients and increasingly for non-insulin type 2 diabetes.

## Clinical applications

**Chronic disease management:** hypertension (cuffless BP estimation from PPG — research-stage), heart failure (weight, activity, sleep disruption as decompensation predictors), COPD (respiratory rate, activity), asthma (exposure tracking).

**Digital biomarkers and disease detection:** AFib screening (Apple Heart Study — 400k participants), COVID-19 pre-symptomatic detection (temporal temperature deviation), epilepsy seizure detection, Parkinson's motor symptoms, atrial fibrillation burden.

**Clinical trial endpoints:** wearables provide continuous, objective endpoints — step count, sleep, activity — complementing patient-reported outcomes. Regulatory frameworks (FDA Digital Health Center of Excellence, EMA qualification) are developing for wearable-derived endpoints.

**Remote patient monitoring:** RPM programs transmit wearable data to care teams for proactive intervention — CMS reimbursement codes support RPM.

## Limitations

**Accuracy:** consumer wearables are not medical devices — heart rate accuracy is good at rest but degrades with motion; SpO₂ has documented racial bias (overestimation in dark skin tones — documented in multiple studies); PPG signal quality varies by device site (wrist vs. finger vs. earlobe).

**Data overload:** continuous streams generate data without clinical context — most wearable data are never reviewed; alert fatigue and false positives are common.

**Privacy and security:** health data from consumer devices lack HIPAA protection in the US (unless provided by a covered entity); data monetization practices are opaque.

**Regulatory gap:** consumer wearables claiming medical features (AF detection, sleep apnea screening) operate under varying regulatory frameworks — FDA-cleared features vs. "general wellness" claims.

## Future directions

Continuous blood pressure (cuffless BP from PPG pulse transit time — promising but calibration-limited), continuous lactate, sweat-based sensors (electrolytes, cortisol, drugs), smart contact lenses (intraocular pressure, glucose — Google/Novartis project discontinued), ingestible sensors (abbreviation: digital pills with adherence tracking), and AI-driven digital biomarkers for early disease detection are active research areas.

## Data analytics and clinical decision support

The volume of wearable data — continuous streams from millions of users — requires analytics infrastructure beyond traditional EHR systems: time-series databases, edge computing for real-time anomaly detection, and AI models for pattern recognition. Digital biomarker development involves extracting clinically meaningful features from raw sensor data — heart rate variability metrics, sleep architecture parameters, activity fragmentation indices — then validating them against clinical outcomes. Regulatory frameworks are emerging: FDA's Digital Health Center of Excellence provides guidance on clinical decision support software, and the FDA's predetermined change control plan allows AI algorithms to improve over time without new submissions for each update. Clinical integration requires careful alert threshold setting to balance sensitivity (catching deterioration) against specificity (avoiding alarm fatigue).

## Sources

Gierach G, "Wearable technology and its potential in healthcare"; FDA Digital Health Center of Excellence guidance; Dexcom/Abbott/Medtronic product documentation; Apple Heart Study (NEJM 2020); Mordaunt et al. on PPG racial bias; International Consensus on Time in Range (Battelino et al., Diabetes Care 2019).
