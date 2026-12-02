---
title: "GLOB-000001 — Global Burden of Disease (GBD) Framework"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/global_medicine/GLOB-000001_global_burden_of_disease_framework.md
document_type: document
last_reviewed: 2026-11-30
---
# GLOB-000001 — Global Burden of Disease (GBD) Framework

- **Archive:** global_medicine
- **Category:** disease burden measurement
- **Status:** complete
- **Approx. words:** 950

## Overview

The Global Burden of Disease (GBD) study is a systematic, comparative assessment of mortality and disability from diseases, injuries, and risk factors across countries, time periods, age groups, and sexes. First published in 1990 as a World Bank–sponsored collaboration between the World Health Organization and Harvard School of Public Health (led by Christopher Murray and Alan Lopez), it was institutionalized under the Institute for Health Metrics and Evaluation (IHME) at the University of Washington from 2007 onward. The GBD 2021 cycle covered 371 diseases and injuries, 88 risk factors, and 204 countries and territories, with results published through The Lancet.



## Core methodology

GBD estimates are produced by a consortium of hundreds of researchers who assemble cause-of-death data from vital registration systems, verbal autopsy studies, sample registration systems (e.g., India's SRS), and modeled estimates. Data undergo "cause-of-death ensemble modeling" (CODEm) that redistributes ill-defined or "garbage code" deaths to plausible causes using epidemiological priors. For non-fatal health loss, prevalence and incidence are estimated via DisMod-MR (Bayesian meta-regression) or newer spatiotemporal Gaussian process regression, then converted to years lived with disability (YLDs) using disability weights derived from population health surveys.

## Key metrics

- **Years of life lost (YLL):** remaining life expectancy at age of death × number of deaths.
- **Years lived with disability (YLD):** prevalence × disability weight (0 = perfect health, 1 = equivalent to death).
- **Disability-adjusted life years (DALYs):** YLL + YLD — the headline metric for comparing diseases.
- **Healthy life expectancy (HALE)** and **summary exposure value (SEV)** for risk-factor attribution.

## Findings of enduring significance

GBD documented the epidemiological transition: communicable diseases dominated in 1990, but by the 2010s the leading causes of DALYs globally were ischemic heart disease, neonatal disorders, stroke, lower respiratory infections, and chronic obstructive pulmonary disease. It quantified the double burden in low- and middle-income countries (LMICs), where both undernutrition and obesity-related disease coexist. GBD risk-factor analyses showed that in 2019, the top contributors to attributable DALYs included high systolic blood pressure, tobacco, dietary risks, air pollution, and high fasting plasma glucose — reframing policy attention toward NCDs and environmental risks.

## Critiques and limitations

GBD has faced methodological criticism: heavy reliance on modeled rather than observed data in data-poor countries; disability weights that embed normative judgments; risk-factor attribution that assumes independence between risks; potential undercounting of mental disorders and injuries; and concerns that IHME's singular publication model crowds out national estimation capacity. Some countries (e.g., China) publish parallel national burden studies that diverge from GBD estimates. The framework also risks circularity when GBD estimates feed into funding priorities (e.g., Global Burden of Disease studies informing Gavi/GFATM allocations).

## Cross-references

- GLOB-000002 (DALYs and health metrics), GLOB-000011 (epidemiological transition)
- Domains 77–80 (epidemiology and global health treatises)

## Sources

Murray CJL et al., "The Global Burden of Disease Study at 30 years," *Lancet* 2020;395:200–206. GBD 2021 capstone papers in *Lancet* 2024. Institute for Health Metrics and Evaluation methodology publications. All figures cited are approximate and cycle-dependent.

## Key dates and figures

- **1990:** First GBD study published (World Bank/WHO/Harvard collaboration).
- **2007:** IHME established at University of Washington; GBD becomes biennial.
- **2010:** GBD 2010 introduces SEV and revised DALY methodology (age weighting removed).
- **2020:** GBD 2019 capstone; NCDs and injuries dominate DALYs globally.
- **2024:** GBD 2021 published across *Lancet* — 371 diseases, 88 risk factors, 204 countries/territories.

GBD 2019 estimated ~55 million deaths globally; communicable diseases still dominate in sub-Saharan Africa while NCDs dominate high-SDI regions. The study's open-access results and visualization tools (IHME GBD Compare) are widely used by ministries of health and donors.

## Methodological debates

The GBD's dominance in global health metrics has generated sustained methodological debate. Critics argue that modeling-heavy estimation in data-poor settings produces false precision; that disability weights embed value judgments that systematically undervalue mental health and chronic conditions; and that risk-factor attribution assumes independence between risks, overstating contributions of correlated exposures. Proponents counter that transparent, open methodology and cross-validation against vital registration data provide the best available global estimates. The practical consequence: GBD estimates should be read as modeled approximations with uncertainty intervals, not as measured truth — and national burden studies may legitimately diverge.
