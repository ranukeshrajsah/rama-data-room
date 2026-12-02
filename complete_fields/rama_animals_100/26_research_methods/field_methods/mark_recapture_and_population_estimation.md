---
title: Mark–Recapture and Population Estimation Methods
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: mark-recapture-population-estimation
document_type: methodology
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/mark_recapture_and_population_estimation.md
---

# Mark–Recapture and Population Estimation Methods

Mark–recapture (or capture–mark–recapture, CMR) is the family of methods that estimates population size, survival, recruitment, and movement by marking individuals, releasing them, and recording later recaptures or resightings. It is the backbone of population ecology because it converts repeated encounters into quantitative demographic rates rather than raw counts.

## Core logic

If animals are marked at random and marks are not lost, the proportion of marked individuals in a later sample estimates the proportion of the population that was marked earlier. The simplest estimator, Lincoln–Petersen, is N̂ = nM/m, where n is the number captured in the second sample, M is the number marked in the first, and m is the number of marked animals recaptured. Real populations require models that account for unequal catchability, mortality, recruitment, and temporary emigration.

## Closed-population models

Closed-population models assume no births, deaths, or permanent immigration/emigration during the study window (typically days to weeks). Common estimators include:

- **Lincoln–Petersen / Petersen**: simple two-sample estimator; sensitive to heterogeneity.
- **Chapman**: a bias-corrected version of Lincoln–Petersen, preferred for small samples.
- **Otis et al. models (M0–M_t)**: eight models covering heterogeneity in capture probability, trap response (trap-happiness or trap-shyness), and time variation. Model selection uses information criteria.
- **Huggins closed-capture models**: condition on the number of distinct individuals captured, allowing explicit modelling of individual covariates (size, sex, behaviour) that affect capture probability.

The choice among these matters: if some individuals are inherently trap-shy, closed models that assume homogeneous capture probability will overestimate abundance.

## Open-population models

Open-population models allow births, deaths, and migration. The Cormack–Jolly–Seber (CJS) model estimates apparent survival (φ) and recapture probability (p) from encounter histories, and Pradel models add recruitment or population growth rate (λ). Robust design models combine closed-population sessions within an open framework, allowing temporary emigration to be modelled explicitly.

Key parameters:

- **Apparent survival (φ)**: probability an animal survives and remains in the study area between occasions. It conflates death with permanent emigration — an animal that leaves is indistinguishable from one that died.
- **Recapture probability (p)**: probability a surviving animal present in the area is captured on a given occasion. Low p produces imprecise survival estimates.
- **Recruitment**: entry of new individuals (births plus immigration) into the marked population.

## Marking methods

- **Physical marks**: leg bands, ear tags, fin clips, tattoos, shell notches. Inexpensive but can affect survival or behaviour if poorly fitted.
- **Paint or dye**: temporary, useful for short studies of insects and small vertebrates.
- **Passive integrated transponders (PIT tags)**: subcutaneous microchips read by antennas; standard for small mammals, fish, and amphibians. Requires handling for injection.
- **Genetic marking**: non-invasive genotyping from hair, faeces, or skin samples; essential for species that cannot be captured (e.g., large carnivores) and for estimating population size via spatial capture–recapture.
- **Natural marks**: unique pelage patterns (whales, big cats, giraffes), dorsal fin shapes (sharks), spot patterns (leopard sharks, some rays) allow photo-identification without handling.

## Spatial capture–recapture

Spatial capture–recapture (SCR) extends CMR by recording where each capture or detection occurs. Encounter locations are modelled with a spatial detection function centred on each individual's activity centre, and the activity centre itself is treated as a latent variable estimated from the data. SCR produces density estimates (animals per km²) rather than just population size, which is essential for management. Non-invasive genetic sampling combined with SCR is now standard for species like tigers, bears, and jaguars.

## Assumptions and violations

All CMR models rest on assumptions that are almost never perfectly met:

- Marks are not lost or overlooked.
- Marked animals are not differentially affected by marking.
- Capture probability is correctly modelled (homogeneity or known sources of heterogeneity).
- The population is closed (closed models) or demographic processes are correctly parameterized (open models).
- Animals do not emigrate permanently without being modelled.

Violations produce bias: trap-shyness inflates abundance estimates; mark loss deflates recapture rates and biases survival downward; heterogeneity inflates variance and can bias estimates.

## Study design considerations

- **Sample size and occasions**: survival estimates need many occasions and many marked individuals; short studies with few recaptures give wide confidence intervals.
- **Trap spacing**: spacing relative to home-range size determines whether individuals are exposed to multiple traps; too sparse loses spatial information, too dense wastes effort.
- **Bait and lure**: bait type affects which individuals are caught and can bias capture probability.
- **Handling time and stress**: minimize processing time; marking must not impair flight, swimming, or social behaviour.
- **Pilot data**: estimate expected recapture rates before committing to a design.

## Data analysis

Encounter histories (binary sequences of capture/non-capture across occasions) are analysed with maximum likelihood or Bayesian methods using software such as Program MARK, RMark, or Bayesian SCR packages (e.g., `secr`, `nimble`). Model selection compares candidate models with AICc or DIC. Goodness-of-fit tests (e.g., TEST in Program MARK) assess whether the model structure matches the data.

## Common pitfalls

- Treating N̂ as a fixed number rather than an estimate with uncertainty.
- Ignoring heterogeneity in capture probability.
- Using closed models for populations with births/deaths during the study.
- Confusing apparent survival with true survival.
- Reporting only the point estimate without confidence intervals or model selection.
- Assuming marks persist for the full study duration without testing.

## References

- Williams, B. K., Nichols, J. D., & Conroy, M. J. (2002). *Analysis and Management of Animal Populations*. Academic Press.
- Borchers, D. L., & Efford, M. G. (2008). Spatially explicit maximum likelihood methods for capture–recapture studies. *Biometrics*, 64(2), 377–385.
- Efford, M. G. (2004). Density estimation in live-trapping studies. *Oikos*, 106(3), 598–610.
- Lebreton, J.-D., Burnham, K. P., Clobert, J., & Anderson, D. R. (1992). Modeling survival and testing biological hypotheses using marked animals: a unified approach with case studies. *Ecological Monographs*, 62(1), 67–118.
- Otis, D. L., Burnham, K. P., White, G. C., & Anderson, D. R. (1978). Statistical inference from capture data on closed animal populations. *Wildlife Monographs*, 62, 3–135.
