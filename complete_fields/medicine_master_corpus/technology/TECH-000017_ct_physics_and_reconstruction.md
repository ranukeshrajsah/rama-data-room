---
title: "TECH-000017 — CT Physics and Image Reconstruction"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000017_ct_physics_and_reconstruction.md
document_type: reference
last_reviewed: 2026-11-30
---
# TECH-000017 — CT Physics and Image Reconstruction

- **Archive:** technology
- **Category:** medical imaging — computed tomography physics
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000001 (CT overview), TEST-000004 (CT diagnostic test), TECH-000021 (radiation therapy physics)

## Overview

Computed tomography reconstructs cross-sectional images from X-ray transmission measurements taken at many angles around the patient. Invented by Godfrey Hounsfield and Allan Cormack (Nobel Prize 1979), CT became the workhorse of diagnostic radiology because it delivers fast, high-resolution, quantitative images of the entire body — at the cost of ionizing radiation exposure that must be managed carefully, especially in children and repeated imaging.

## Physics of acquisition

An X-ray tube emits a polyenergetic bremsstrahlung beam (typically 80–140 kVp in diagnostic CT, with tin filtration shaping the spectrum). The beam traverses the patient and is attenuated according to the linear attenuation coefficient μ of each tissue — bone absorbs strongly, air barely at all, soft tissues in between. A rotating gantry carries the tube and a detector array; in modern systems the tube makes a full 360° rotation in under a second (or uses dual-source/flying-spot geometries for even faster acquisition and temporal resolution).

Each projection measures the line integral of attenuation — effectively the Radon transform of the object. Collecting projections across angles yields a sinogram: the raw data from which the image must be reconstructed. Detector elements convert X-ray photons to electrical signals; modern systems use energy-integrating or photon-counting detectors, the latter enabling spectral (dual-energy) CT by discriminating photon energies.

## Reconstruction algorithms

**Filtered back-projection (FBP)** is the classical analytic method: each projection is filtered (convolved with a ramp or soft-tissue kernel) and smeared back across the image plane. FBP is fast and robust but amplifies noise and produces streak artifacts from sparse or inconsistent data.

**Iterative reconstruction** (statistical and model-based) repeatedly compares a forward-projected estimate to measured data, applying regularization to suppress noise. Commercial implementations (ASIR-V, SAFIRE, ADMIRE, AIDR 3D) permit roughly 30–60% dose reduction at equivalent image quality. Model-based iterative reconstruction (MBIR) goes further toward true noise reduction but at higher computational cost and a characteristic "waxy" image texture.

**Deep-learning reconstruction** (e.g., TrueFidelity, AiCE, Precise Image) uses convolutional neural networks trained on paired low-dose/full-dose data to suppress noise beyond what iterative methods achieve — enabling further dose reduction, though with regulatory questions about learned priors altering quantitative fidelity.

## Image quality and artifacts

Spatial resolution is governed by focal spot size, detector size, and reconstruction kernel (sharp kernels enhance bone detail; soft kernels reduce noise). Temporal resolution depends on gantry rotation speed, pitch, and cardiac gating. Common artifacts include beam hardening (low-energy photons preferentially absorbed, causing cupping and streaks — mitigated by filtration and correction algorithms), metal streak artifacts (hip prostheses, dental fillings — mitigated by iterative metal artifact reduction and dual-energy virtual monoenergetic images), motion blur, and partial-volume averaging at high-contrast boundaries.

## Radiation dose and safety

CT delivers far higher dose than radiography — a chest CT ≈ 7 mSv, roughly 350 chest X-rays. Dose is quantified by CTDI_vol (per scan) and DLP (dose-length product, which multiplied by a region-specific conversion factor gives effective dose). Protocols are optimized by tube current modulation (adjusting mA to patient size), automated exposure control, and low-kVp techniques for small patients and pediatric imaging. The Image Gently/Step Lightly campaigns promote child-specific protocols. Pregnancy remains a relative contraindication except when clinically essential.

## Clinical role and alternatives

CT excels at trauma (whole-body pan-scan in polytrauma), stroke imaging (non-contrast + perfusion/CTA), pulmonary embolism (CTA), abdominal emergencies, oncology staging, and interventional guidance. MRI avoids radiation and offers superior soft-tissue contrast; ultrasound avoids radiation entirely and is preferred for many abdominal, obstetric, and vascular questions.

## Clinical workflow and dose optimization

A typical CT examination follows a structured workflow: patient preparation (contrast screening — renal function, allergy history), positioning (isocentering, breath-hold coaching), scout/topogram for planning, diagnostic acquisition, and post-processing (multiplanar reformats, MIPs, curved planar reformats, dual-energy post-processing). Dose optimization is protocol-driven: tube current modulation adjusts mA during rotation based on patient attenuation; automated exposure control (AEC) selects technique from scout data; size-based protocols (pediatric weight bands) prevent adult-dose application to children. Iterative and deep-learning reconstruction permit lower mAs settings while preserving diagnostic quality — a key strategy for cumulative dose reduction in patients requiring repeated CT (oncology surveillance, Crohn's disease, renal colic follow-up). Dose monitoring software tracks cumulative patient exposure and flags outliers for review.

## Sources

Hendee WR, Ritenour ER, *Medical Imaging Physics*; McCollough CH et al., AAPM/RSNA physics tutorials; ACR–AAPM–SPR practice parameter for diagnostic reference levels; ACR Manual on MR Safety analog for CT (ACR CT accreditation).
