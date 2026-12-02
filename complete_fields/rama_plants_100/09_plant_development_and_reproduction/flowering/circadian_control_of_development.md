---
title: Circadian Control of Plant Development
corpus_id: plants
domain: 09_plant_development_and_reproduction
subdomain: flowering
topic: circadian_control_of_development
document_type: mechanism
biological_scale: cellular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/09_plant_development_and_reproduction/flowering/circadian_control_of_development.md
---

**Circadian rhythms** are endogenous ~24-hour oscillations in gene expression, physiology, and behavior that persist under constant conditions but entrain to environmental cycles — primarily light/dark and temperature. In plants, the circadian clock is not merely a timekeeper for daily metabolism; it is a central regulator of development, gating photoperiodic responses, controlling stomatal rhythms, and timing defense and growth processes. It is the mechanistic basis of photoperiodism (see `photoperiodism_in_plants.md`) and interacts with vernalization and hormonal pathways to schedule flowering (see `flowering_time_genes.md`).

## The core oscillator

The plant circadian clock is a transcriptional-translational feedback loop of ~10–15 core genes:

- **CCA1** (*CIRCADIAN CLOCK ASSOCIATED 1*) and **LHY** (*LATE ELONGATED HYPOCOTYL*) are morning-expressed MYB transcription factors that repress evening genes.
- **TOC1** (*TIMING OF CAB EXPRESSION 1*), **PRR5/7/9** (*PSEUDO-RESPONSE REGULATORS*), and **GI** (*GIGANTEA*) are evening/afternoon-expressed repressors.
- The loop generates self-sustaining ~24 h oscillations: morning CCA1/LHY repress *TOC1* and *PRR* genes; as their protein decays, evening genes are derepressed, their products repress *CCA1*/*LHY*, and the cycle restarts.

Post-translational regulation — phosphorylation by casein kinases (CK1/CK2 homologs), regulated protein degradation, and alternative splicing — fine-tunes period and phase. Light resets the clock via phytochromes and cryptochromes, which modulate *CCA1*/*LHY* expression and protein stability.

## Clock control of development

The clock regulates development at multiple levels:

- **Photoperiodism** — clock-controlled genes (*GI*, *CO*, *FT*) are expressed in specific phases. The coincidence of clock-gated expression with light is what makes day-length measurement precise (see `flowering_time_genes.md`).
- **Stem elongation** — hypocotyl and internode elongation show circadian rhythms, with maximal elongation at subjective dawn; the clock interacts with auxin and gibberellin signaling.
- **Leaf movements and stomatal opening** — both are clock-gated to anticipate dawn, optimizing water use and carbon gain.
- **Defense and immunity** — clock gating of defense responses means pathogen susceptibility varies with time of day.
- **Cell division and meristem activity** — the clock influences meristematic cell cycle timing, though this is less well characterized than in animals.

## Clock-environment interaction

The clock is entrained primarily by light but also by temperature. Temperature compensation — the ability to maintain ~24 h period across a range of ambient temperatures — is a defining clock property; mutations that disrupt compensation cause arrhythmic or aberrant phenotypes. In natural environments, daily temperature cycles provide a second entraining signal, especially under cloudy conditions.

## Clock genes across plant diversity

Core clock components are conserved across land plants, but their regulatory wiring differs: the relative importance of CCA1/LHY vs. TOC1/PRR loops varies among species, and some lineages (e.g., certain grasses) have evolved distinct clock architectures. Whether the circadian system in bryophytes and algae is homologous to that of angiosperms is an active area of research.

## References

- McClung, C.R. (2013) Beyond Arabidopsis: the circadian clock in non-model plants. *Trends in Plant Science* 18: 47–55.
- Nagel, D.H. & Kay, S.A. (2012) Genome-wide circadian analysis of gene expression in *Arabidopsis*. *Methods in Molecular Biology* 921: 81–92.
- Pokhilko, A., Fernández, A.P., Edwards, K.D., et al. (2012) The transcriptional clock of *Arabidopsis* adapts to winter and summer. *The Plant Cell* 24: 2723–2737.
- Creux, N.M. & Zielinski, T. (2013) Light input into the plant circadian clock. *Journal of Experimental Botany* 64: 1539–1546.
- Taiz, L., Zeiger, E., Møller, I.M. & Murphy, A. (2015) *Plant Physiology and Development*, 6th ed. Sinauer.
