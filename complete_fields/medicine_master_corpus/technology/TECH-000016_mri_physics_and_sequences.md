---
title: "TECH-000016 — MRI Physics and Pulse Sequences"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000016_mri_physics_and_sequences.md
document_type: reference
last_reviewed: 2026-11-30
---
# TECH-000016 — MRI Physics and Pulse Sequences

- **Archive:** technology
- **Category:** medical imaging — magnetic resonance imaging physics
- **Status:** complete
- **Approx. words:** 850
- **Cross-references:** TECH-000002 (MRI overview), TEST-000005 (MRI diagnostic test), ANAT/PHYS anatomy-physiology records

## Overview

TECH-000002 surveys MRI as a clinical modality; this record examines the underlying physics that makes it work: nuclear magnetic resonance of hydrogen protons, gradient and RF magnetic fields, k-space data acquisition, and the pulse sequences that turn raw signals into diagnostic images. MRI produces no ionizing radiation and offers superb soft-tissue contrast, but its dependence on magnetic fields, proton density, and relaxation times imposes fundamental constraints on speed, safety, and artifact behavior.

## Nuclear magnetic resonance fundamentals

Hydrogen nuclei (single protons) possess spin angular momentum and a magnetic moment. In a strong static magnetic field (B₀, typically 1.5–3.0 T clinical; research systems exceed 7 T and ultra-high-field 7 T+ systems are now routine in research), protons align with or against the field, creating a small net longitudinal magnetization M_z. The population difference between the two spin states is tiny — roughly a few parts per million — which is why MRI requires high field strength and long acquisition times relative to other modalities.

A radiofrequency (RF) pulse oscillating at the Larmor frequency (ω = γB₀, where γ ≈ 42.6 MHz/T for protons) tips magnetization into the transverse plane. After the pulse, transverse magnetization precesses and dephases while longitudinal magnetization recovers via spin–lattice (T1) relaxation and transverse coherence decays via spin–spin (T2) relaxation. Tissue contrast in MRI arises primarily from differences in proton density, T1, and T2 relaxation times — and from motion, flow, and susceptibility effects that are often considered artifacts but can be exploited diagnostically.

## Spatial encoding: gradients and k-space

MRI cannot form an image from a single RF pulse alone; it needs spatial encoding. Three pairs of gradient coils produce linear magnetic-field variations along x, y, and z. The slice-select gradient selects a plane; frequency-encoding (readout) gradients encode position along one in-plane axis by making local Larmor frequency position-dependent; phase-encoding gradients encode the other axis by imparting position-dependent phase shifts.

The acquired data are Fourier samples of "k-space" — a spatial-frequency domain. Image reconstruction applies an inverse Fourier transform (with gridding/interpolation for non-Cartesian trajectories) to produce the image. This architecture explains key MRI properties: k-space center holds contrast information (low spatial frequencies), k-space periphery holds fine detail (high spatial frequencies), and artifacts such as motion, aliasing, and truncation ripple can be understood as k-space corruption.

## Major pulse sequences

- **Spin echo (SE):** 90°–180° pulse pair refocuses static dephasing; robust T2-weighted contrast, less sensitive to susceptibility than gradient echo.
- **Gradient echo (GRE/GE):** short TR/TE, fast acquisitions, sensitive to flow and susceptibility (blood appears bright — "flow void" vs. "flow bright" depending on sequence); basis of modern fast imaging.
- **Fast spin echo (FSE/TSE):** multiple 180° refocusing pulses per TR — standard for T2-weighted imaging.
- **Inversion recovery (IR):** an initial 180° inversion pulse nulls a chosen tissue's signal — STIR (short TI inversion recovery) suppresses fat; FLAIR suppresses CSF for white-matter lesion detection.
- **EPI (echo-planar imaging):** entire k-space in a single readout train — millisecond-scale acquisition, foundation of fMRI and diffusion imaging, but susceptible to susceptibility and motion distortion.
- **Diffusion-weighted imaging (DWI):** sensitizes signal to Brownian water motion via diffusion gradients; restricted diffusion marks acute stroke (minutes–hours) and highly cellular tumors.
- **SWI (susceptibility-weighted imaging):** phase-sensitive GRE highlighting blood products, calcification, iron — microbleeds and cavernomas.

## Advanced techniques

Parallel imaging (SENSE/GRAPPA) uses coil sensitivity maps to undersample k-space and shorten scans. Compressed sensing exploits sparsity for further acceleration. Quantitative mapping (T1, T2, T2*, MTR) extracts biophysical parameters rather than weighted images. MR spectroscopy measures metabolite peaks; MR perfusion uses arterial spin labeling or contrast bolus tracking; fMRI measures blood-oxygen-level-dependent (BOLD) signal as a proxy for neural activity.

## Safety and constraints

The static field is always on: ferromagnetic projectiles and implants are the principal hazards. Specific absorption rate (SAR) limits RF heating; gradient acoustic noise requires hearing protection. Susceptibility artifacts near metal and air–tissue interfaces (sinuses, skull base) degrade images. Scan times of minutes remain the main throughput limitation versus CT, though acceleration techniques have shortened most routine protocols substantially.

## Clinical workflow and protocol selection

Protocol selection balances diagnostic question, patient tolerance, and throughput. A routine brain MRI might comprise T1-weighted anatomical, T2/FLAIR, DWI, and GRE SWI sequences in 20–30 minutes; a prostate multiparametric MRI adds dedicated high-resolution T2, DWI with computed b-values, and dynamic contrast-enhanced sequences. Radiologists and technologists must weigh sequence interactions — long scan times increase motion artifact risk, while aggressive acceleration trades SNR for speed. Protocol optimization is an active area for AI-assisted sequence selection and motion-robust reconstruction.

## Sources

Haacke EM et al., *Magnetic Resonance Imaging: Physical Principles and Sequence Design*; Bernstein MA, *Handbook of MRI Pulse Sequences*; ACR Manual on MR Safety; ISMRM educational materials.
