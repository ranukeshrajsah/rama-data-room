---
title: "Measurement, Uncertainty & Data Analysis — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/measurement_uncertainty.md
document_type: document
last_reviewed: 2026-11-30
---
# Measurement, Uncertainty & Data Analysis — Corpus Notes

> **record_id:** PHYS-ART-MEAS-001
> **record_type:** physics.article
> **topic:** measurement
> **subtopic:** uncertainty_and_analysis
> **tags:** GUM, uncertainty, error-propagation, statistics, calibration
> **confidence:** 0.96
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-010]]

## 1. The GUM framework

The *Guide to the Expression of Uncertainty in Measurement* (JCGM 100) standardizes uncertainty budgets: every measurement result $y$ is reported as $y \pm U$ where $U = k\,u_c(y)$ is the expanded uncertainty at coverage factor $k$ (usually 2 ≈ 95%).

Combined standard uncertainty for uncorrelated inputs:

$$u_c^2(y) = \sum_i \left(\frac{\partial f}{\partial x_i}\right)^2 u^2(x_i)$$

> **[VERIFIED LAW]** Type A uncertainties come from repeated observations (statistical); Type B from other knowledge (calibration certificates, resolution, priors). Both enter $u_c$ identically — the distinction is provenance, not weight.

## 2. Error propagation — worked example

For $R = \rho L / A$ (resistivity measurement):

$$\frac{u^2(R)}{R^2} = \frac{u^2(\rho)}{\rho^2} + \frac{u^2(L)}{L^2} + \frac{u^2(A)}{A^2}$$

Relative uncertainties add in quadrature for independent inputs — the dominant term usually sets the budget. See `datasets/uncertainty_budget.jsonl` for 8 worked records.

## 3. Statistical tests and significance

> **[DERIVED]** For $n$ Gaussian measurements, the mean has standard error $\sigma/\sqrt{n}$; the Student-$t$ distribution corrects for small $n$. A "5σ" detection means $p < 2.9\times10^{-7}$ under the null — the Hubble tension [[cite:PHYS-DS-UNC-006]]/[[cite:PHYS-DS-UNC-007]] is significant precisely because *both* error budgets are claimed complete.

> **[CONTESTED]** The replication crisis in physics-adjacent fields (psychology, biomedicine) shows that "publishable" $p$-values are often the product of researcher degrees of freedom — optional stopping, HARKing, publication bias. In physics proper, blind analyses and pre-registration are increasingly standard for exactly this reason.

## 4. Calibration and traceability

> **[APPROXIMATION]** Calibration transfers a reference standard's uncertainty to the instrument; it assumes the instrument's response is stable between calibrations. Drift (e.g., electrolytic capacitor aging, laser wavelength creep) can exceed the calibration uncertainty — a real boundary condition for `circuit_measurements.tsv` long-baseline series.

## 5. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-UNC-001]] | PHYS-DS-UNC-001 | measurement | RC tau uncertainty |
| [[cite:PHYS-DS-UNC-002]] | PHYS-DS-UNC-002 | measurement | alpha CODATA |
| [[cite:PHYS-DS-UNC-003]] | PHYS-DS-UNC-003 | measurement | G least precise |
| [[cite:PHYS-DS-UNC-005]] | PHYS-DS-UNC-005 | measurement | Gaia parallax |
| [[cite:PHYS-DS-UNC-006]] | PHYS-DS-UNC-006 | measurement | H0 SH0ES |
| [[cite:PHYS-DS-UNC-007]] | PHYS-DS-UNC-007 | measurement | H0 Planck |
| [[cite:PHYS-DS-UNC-008]] | PHYS-DS-UNC-008 | measurement | g-2 anomaly |
