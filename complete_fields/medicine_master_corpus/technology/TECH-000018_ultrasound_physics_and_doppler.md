---
title: "TECH-000018 — Ultrasound Physics and Doppler"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000018_ultrasound_physics_and_doppler.md
document_type: reference
last_reviewed: 2026-11-30
---
# TECH-000018 — Ultrasound Physics and Doppler

- **Archive:** technology
- **Category:** medical imaging — ultrasound physics
- **Status:** complete
- **Approx. words:** 800
- **Cross-references:** TECH-000004 (ultrasound overview), TEST-000006 (diagnostic ultrasound), TEST-000002 (echocardiogram)

## Overview

TECH-000004 covers ultrasound clinically; this record develops the physics: piezoelectric transduction, pulse–echo ranging, acoustic impedance and reflection, attenuation, beam formation and focusing, and Doppler signal processing — the physics that determines image resolution, penetration, artifact patterns, and the quantitative accuracy of velocity measurements.

## Transducer physics and pulse–echo ranging

Diagnostic ultrasound transducers contain arrays of piezoelectric crystals (typically lead zirconate titanate, PZT, or single-crystal composites) that convert electrical pulses into mechanical vibrations and returning echoes back into electrical signals. An applied voltage deforms the crystal, emitting a short acoustic pulse (typically 1–6 cycles) at a center frequency of 2–18 MHz; the same elements receive reflected echoes.

Image formation is based on pulse–echo timing: a reflector at distance d returns an echo after time t = 2d/c, where c ≈ 1540 m/s is the assumed speed of sound in soft tissue. The system places echo amplitude at depth d on the scan line — the basis of A-mode (amplitude), B-mode (brightness), and M-mode displays. Because c varies with tissue (~1450–1650 m/s), depth calibration is approximate; speed errors distort anatomy near fat–muscle and organ interfaces.

## Interaction of sound with tissue

Echoes arise primarily at boundaries where **acoustic impedance** Z = ρc changes — reflection coefficient R = ((Z₂−Z₁)/(Z₂+Z₁))². Muscle–fat interfaces reflect weakly; bone and gas reflect strongly (~99%), which is why bone casts a dark acoustic shadow and why air blocks ultrasound entirely. Attenuation increases with frequency and depth (roughly 0.3–1.5 dB/cm·MHz in soft tissue): higher frequencies give better resolution but shallower penetration — the fundamental frequency trade-off. Time-gain compensation amplifies deeper echoes to compensate.

Scattering from sub-wavelength structures produces the gray-scale texture of parenchyma; specular reflections from smooth surfaces (diaphragm, pericardium) produce bright linear echoes. Acoustic impedance mismatch also drives refraction at oblique incidence, producing edge shadowing and displacement artifacts.

## Beamforming and resolution

Linear, phased, and curved-array transducers electronically steer and focus beams. Dynamic receive focusing uses time delays across elements to keep the receive beam focused at each depth; apodization shapes the beam to trade resolution against side lobes. Axial resolution is set by spatial pulse length (better at high frequency); lateral resolution by beam width (better with focusing and larger apertures). Slice thickness determines the elevational resolution and out-of-plane partial volume.

## Doppler physics

When ultrasound reflects from moving blood cells, the echo frequency shifts by the Doppler effect: Δf = 2f₀v cosθ / c, where v is velocity, f₀ transmit frequency, θ the angle between beam and flow. Continuous-wave Doppler measures high velocities without aliasing but lacks range resolution; pulsed-wave Doppler samples at a chosen depth but aliases when velocity exceeds the Nyquist limit (PRF-dependent). Color Doppler assigns hue to mean velocity and variance at each pixel — variance ("turbulence") flags disturbed flow. Power Doppler integrates signal amplitude and is more sensitive to slow flow but has no directional or velocity information. Angle correction is critical: velocities are accurate only when θ < 60°.

## Artifacts

Posterior acoustic shadowing (behind bone, stones, gas) and enhancement (behind fluid) are diagnostic clues. Reverberation and comet-tail artifacts arise from multiple reflections between strong reflectors; mirror-image artifact duplicates structures across a strong reflector. Side-lobe artifacts create false echoes; anisotropy makes tendons and ligaments appear artificially hypoechoic when imaged off-axis. Aliasing in Doppler is corrected by baseline shift, higher PRF, or continuous-wave mode.

## Contrast and elastography physics

Microbubble contrast agents (1–8 µm gas-filled spheres stabilized by lipid or protein shells) strongly scatter ultrasound — nonlinear oscillation at diagnostic pressures produces harmonic signals isolated by contrast-specific imaging modes. Tissue elastography estimates stiffness from displacement under acoustic radiation force (ARFI) or external compression, mapping strain or shear-wave speed into color overlays.

## Image optimization and measurement accuracy

Sonographers actively manipulate physics parameters during scanning: frequency selection (trade resolution for penetration), focal zone placement (align with region of interest), gain/time-gain compensation (equalize brightness with depth), harmonic imaging (receives at 2× transmit frequency to reduce near-field clutter and side lobes), and compound imaging (steering multiple angles and compounding to reduce speckle and improve border definition). Doppler optimization requires careful PRF adjustment (low PRF for slow venous flow, high PRF or continuous-wave for stenotic jets), wall filter settings (reject low-velocity tissue motion), and angle correction within 60° of true flow direction. Measurement accuracy depends on optimizing these parameters — angle-corrected velocities, pressure gradients (simplified Bernoulli: ΔP = 4v²), and stroke volume calculations all assume ideal physics that artifact and angle error can distort.

## Sources

Kremkau FW, *Diagnostic Ultrasound: Principles and Instruments*; Zagzebski JA, *Essentials of Ultrasound Physics*; AIUM/ACR–AIUM–SRU practice parameter for performance and safety of diagnostic ultrasound.
