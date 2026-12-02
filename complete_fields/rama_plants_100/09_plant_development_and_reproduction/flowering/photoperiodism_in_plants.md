---
title: Photoperiodism in Plants
corpus_id: plants
domain: 09_plant_development_and_reproduction
subdomain: flowering
topic: photoperiodism
document_type: mechanism
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/09_plant_development_and_reproduction/flowering/photoperiodism_in_plants.md
---

**Photoperiodism** is the physiological response of plants to the relative lengths of day and night, most famously the regulation of flowering. Because day length is a reliable seasonal cue, photoperiodism allows plants to flower at the time of year that maximizes reproductive success — avoiding frost, coinciding with pollinator activity, or timing seed maturation with favorable conditions. The response is measured not by absolute day length alone but by the **critical photoperiod** relative to the species' own requirement.

## Critical photoperiod and plant classes

Plants are classified by their flowering response:

| Class | Response | Typical ecology | Examples |
|---|---|---|---|
| **Long-day (LD)** | Flower when days exceed critical length | Spring/summer annuals and perennials of temperate zones | Spinach (*Spinacia oleracea*), radish, henbane |
| **Short-day (SD)** | Flower when days shorter than critical length | Late-summer/autumn tropical and subtropical species | Soybean (*Glycine max*), rice (*Oryx sativa*), chrysanthemum |
| **Day-neutral** | Flower regardless of photoperiod (age/size dependent) | Many tropical and desert species | Tomato, cotton, many weeds |
| **Intermediate** | Flower only within a narrow day-length range | Relatively rare | Certain *Nicotiana* and *Chenopodium* species |

Critically, most species measure the **night length**: extending the night promotes flowering in short-day plants even if the day is artificially shortened. A night interrupted by a brief flash of light resets the clock, proving that darkness is the measured quantity.

## The photoperiodic mechanism

The photoperiodic signal is perceived in **leaves**, not the shoot apex. Leaves contain photoreceptors — phytochromes (red/far-red), cryptochromes (blue), and phototropins — whose states report day length to the circadian clock and to genes in the leaf phloem. The mobile output is the protein **FT (FLOWERING LOCUS T)**, produced in leaf companion cells under inductive photoperiods, which moves through the phloem to the shoot apex where it interacts with the bZIP transcription factor **FD** to activate *APETALA1* and *SOC1* and initiate floral development (see `flowering_time_genes.md`, `circadian_control_of_development.md`).

The clock gates FT expression: *FT* transcription peaks only when the circadian oscillator and light coincide — a **coincidence mechanism**. In *Arabidopsis* (a long-day plant), *CONSTANS* (*CO*) protein is stabilized by light in the evening; only under long days does high CO coincide with the evening expression window of *FT* activators. Under short days, CO is degraded before it can activate *FT*.

## Ecological significance and limits

Photoperiodism is an adaptation to seasonal environments: short-day plants of the tropics flower when day length drops below ~12–13 h, timing reproduction to the wet or dry season; long-day plants of temperate zones flower in late spring. However, photoperiodism is often only one cue — many species require **vernalization** (cold) in addition, and some have lost photoperiodic sensitivity entirely.

Under climate change, warming can decouple temperature cues from day length. Species whose flowering is driven by accumulated warmth rather than photoperiod may flower earlier while day length is still inappropriate for their pollinators — an example of phenological mismatch (see `seasonal_reproduction.md`).

## References

- Garner, S. & Allard, H.A. (1920) Effect of the relative length of day and night and other factors of the environment on growth and reproduction in plants. *Journal of Agricultural Research* 18: 553–606.
- Thomas, B. & Vince-Prue, D. (1997) *Photoperiodism in Plants*, 2nd ed. Academic Press.
- Corbesier, L., Vincent, C., Jourdain, A., et al. (2007) FT protein movement contributes to long-distance signaling in floral induction of *Arabidopsis*. *Science* 316: 1030–1033.
- Suárez-López, P., Wheatley, K., Robson, F., et al. (2001) CONSTANS mediates long-day regulatory pathway in *Arabidopsis* flowering. *Nature* 410: 1116–1120.
- Taiz, L., Zeiger, E., Møller, I.M. & Murphy, A. (2015) *Plant Physiology and Development*, 6th ed. Sinauer.
