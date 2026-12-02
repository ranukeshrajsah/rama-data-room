---
title: "Optics & Photonics Lab — Weekly Status"
corpus_id: rich
corpus_path: rich/physics/web/lab_page_clean.md
document_type: document
last_reviewed: 2026-11-30
---
# Optics & Photonics Lab — Weekly Status

*Posted by Dr. Amara Okafor on 20 November 2026 · Last edited 22 Nov 2026*

## Bench calibration results

This week we calibrated the series RC test board used for the transient-response labs. Nominal values: **R = 1 kΩ**, **C = 47 µF**, giving a theoretical time constant *τ = RC = 47 ms*. The oscilloscope fit returned **τ₂ = 48.2 ms**, within 2% of nominal, which we accepted as a passing calibration.[^1]

The charging curve follows

V_C(t) = V_0 (1 − e^(−t/RC))

with V_0 = 5 V from the function generator. Channel 2 probe attenuation was verified at 10× before the run.[^2]

## Quantum harmonic oscillator demo

For the demonstration unit we computed the level spacing of a model oscillator. Energy levels are

E_n = ℏω(n + 1/2),  n = 0,1,2,…

where ℏ = 1.054571817×10⁻³⁴ J·s is the reduced Planck constant. The n = 0 ground state retains a zero-point energy of ½ℏω, confirmed indirectly by the observed line positions in last month's spectrum.[^3]

## Projectile range experiment

Ballistic-pendulum cross-checks of the spring launcher gave a vacuum-equivalent range of **254.8 m** at v_0 = 50 m/s, θ = 45°. With the measured quadratic drag coefficient k = 0.001 m⁻¹ the simulated range dropped to **214.4 m**, and the optimal launch angle shifted below 45°. The classic "forty-five degrees is optimal" rule is therefore only a special case.

## Action items

- Log τ fit residuals for all 200 samples (owner: Tech Liu)
- Re-run projectile simulation using the measured drag coefficient
- Update the constants table to CODATA 2022

## Open questions

Whether the zero-point energy should be interpreted as real vacuum energy or a formal offset remains a matter of interpretation; the Casimir-force measurement scheduled for next month should help bound the discussion.[^4]

---

[^1]: Oscilloscope: Rigol DS1054Z, 1 MSa/s, probe 10×.
[^2]: Probe compensation verified with the built-in 1 kΩ cal output.
[^3]: See PHYS-DS-SERIES-QHO-001 for the computed level series.
[^4]: Casimir prediction: F/A = ℏπ²/(240 d⁴) for parallel plates.
