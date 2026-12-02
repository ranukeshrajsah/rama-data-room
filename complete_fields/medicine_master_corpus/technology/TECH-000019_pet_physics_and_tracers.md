---
title: "TECH-000019 — PET Physics, Tracers, and Quantification"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000019_pet_physics_and_tracers.md
document_type: reference
last_reviewed: 2026-11-30
---
# TECH-000019 — PET Physics, Tracers, and Quantification

- **Archive:** technology
- **Category:** medical imaging — positron emission tomography physics
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000003 (PET overview), TEST records for PET imaging, DISEASE oncology records

## Overview

Positron emission tomography images the spatial distribution of positron-emitting radiotracers — molecules labeled with short-lived positron emitters that map metabolism, receptor density, amyloid burden, or infection. PET provides unique molecular information unattainable by anatomical imaging but has limited spatial resolution (~4–6 mm) and requires cyclotron-produced isotopes with half-lives measured in minutes to days. This record covers the physics of coincidence detection, the major radiotracers, quantification methodology, and the hybrid PET/CT and PET/MR systems that dominate clinical practice.

## Physics of positron emission and detection

Positron-emitting radionuclides (¹⁸F, ¹¹C, ¹³N, ¹⁵O, ⁶⁸Ga, ⁸²Rb, ⁶⁴Cu) decay by β⁺ emission; the positron travels a short distance (positron range, up to several mm for high-energy emitters like ⁸²Rb) before annihilating with an electron, producing two 511 keV gamma photons emitted at nearly 180° apart. A ring of scintillation detectors (lutetium-based crystals — LSO, LYSO, LYSO(Ce) — coupled to photomultiplier tubes or silicon photomultipliers) registers **coincidence events** when two opposing detectors fire within a nanosecond-scale timing window (time-of-flight PET exploits picosecond timing to localize the annihilation along the line of response).

The raw data form lines of response (LORs) reconstructed into images by filtered back-projection or iterative algorithms (OSEM) with attenuation, scatter, and randoms correction. Because the annihilation photons must escape the body unattenuated, attenuation correction — traditionally from the CT component of PET/CT — is essential and a major source of quantitative error.

## Major radiotracers

- **¹⁸F-FDG (fluorodeoxyglucose):** the dominant tracer (>90% of clinical PET). FDG is a glucose analog transported into cells and phosphorylated but not further metabolized; trapped in proportion to glucose uptake — mapping glycolysis. Uptake reflects tumor metabolism, inflammation, infection, and normal brain/heart/muscle physiology. Limitation: uptake is nonspecific — inflammation mimics malignancy.
- **¹⁸F-FLT / ¹¹C-methionine:** proliferation markers — less sensitive than FDG but more specific for tumor cell division vs. inflammation.
- **¹⁸F-NaF:** bone turnover — skeletal metastases, Paget's disease.
- **⁶⁸Ga-DOTATATE:** somatostatin receptor imaging — neuroendocrine tumors.
- **¹⁸F-florbetapir / florbetaben, ¹⁸F-flutemetamol:** amyloid PET — Alzheimer's pathology.
- **¹⁸F-PSMA:** prostate cancer imaging — dominant in prostate oncology.
- **⁸²Rb-chloride:** myocardial perfusion — ultra-short half-life (76 s) permits stress-first protocols without cyclotron on-site.
- **¹⁸F-FDG-Avid, ⁶⁸Ga-PSMA-11:** theranostic pairing with ¹⁷⁷Lu-labeled therapy.

## Quantification

PET images are quantitative: the Standardized Uptake Value (SUV) = tissue activity concentration / (injected dose / body weight), corrected for decay, glucose level, and lean body mass variants (SUL for PERCIST). SUV measures relative tracer concentration but is sensitive to uptake time, plasma glucose, reconstruction parameters, and scanner cross-calibration — limiting multicenter comparability. Dynamic PET with arterial input function enables absolute metabolic rate quantification (Patlak analysis) but is research-oriented.

## Hybrid systems

PET/CT fuses functional PET with anatomical CT for attenuation correction and localization — the clinical standard. PET/MR replaces CT with MRI, reducing radiation and improving soft-tissue contrast but with longer scans and more complex attenuation correction. Digital PET detectors (SiPMs, smaller crystals) improve sensitivity and resolution; total-body PET scanners (EXPLORER-class, ~2 m axial field of view) achieve 40-fold sensitivity gains enabling low-dose scans and dynamic whole-body imaging.

## Safety and limitations

Radiation dose combines the radiotracer (~5–15 mSv effective) plus CT. Diabetic patients require glucose management (hyperglycemia reduces FDG uptake); fasting protocols standardize uptake. Claustrophobia, contrast allergy, and renal impairment apply to the CT/MR component. PET's fundamental limit remains nonspecific FDG uptake and modest resolution — PET excels at detection and staging, not microscopic localization.

## Radiotracer production and logistics

Positron emitters must be produced near the point of use: ¹⁸F (half-life 110 min) is produced in on-site cyclotrons or delivered from regional radiopharmacies; ⁶⁸Ga (68 min) comes from a generator (Ge-68/Ga-68 parent-daughter system enabling generator-based production); ⁸²Rb (76 s) is produced by a strontium-82/rubidium-82 generator on the PET scanner itself. This logistics constraint shapes PET network design — FDG distribution requires regional cyclotron infrastructure, while generator-based isotopes enable decentralized imaging. Regulatory frameworks (US NRC, EU EMA) govern production, transport, and dispensing of radiopharmaceuticals as prescription drugs.

## Emerging directions

Total-body PET scanners with extended axial field of view dramatically increase sensitivity, enabling lower injected doses and dynamic whole-body imaging. AI reconstruction and denoising reduce acquisition time and radiation dose. Theranostic pairs — diagnostic PET tracer matched to therapeutic radiopharmaceutical (e.g., ⁶⁸Ga-PSMA imaging paired with ¹⁷⁷Lu-PSMA therapy) — exemplify personalized nuclear medicine. Novel tracers target fibrosis (¹⁸F-FAPI — fibroblast activation protein), neuroinflammation (¹¹C-PBR28 — TSPO), and tau pathology are expanding PET beyond oncology and amyloid imaging.

## Sources

Cherry SR, Sorenson JA, Phelps ME, *Physics in Nuclear Medicine*; SNMMI procedure standards; PERCIST criteria (Wahl et al., JNM 2009); EANM FDG-PET/CT procedure guidelines.
