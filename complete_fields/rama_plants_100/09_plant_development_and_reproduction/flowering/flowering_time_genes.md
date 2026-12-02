---
title: Flowering Time Genes — FT, FLC, SOC1, and CO
corpus_id: plants
domain: 09_plant_development_and_reproduction
subdomain: flowering
topic: flowering_time_genes
document_type: mechanism
biological_scale: molecular
geographic_scope: global — gene names from *Arabidopsis*; orthologs in crops
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/09_plant_development_and_reproduction/flowering/flowering_time_genes.md
---

Flowering time in plants is controlled by a relatively small set of regulatory genes that act as integrators of environmental and endogenous signals. Four genes — **FT**, **FLC**, **SOC1**, and **CO** — form the core of the best-characterized network, discovered primarily in *Arabidopsis thaliana*. These genes are not universal names across all species; orthologs exist in crops and other plants but may have different names (e.g., *Hd3a* in rice, *VRN3* in wheat are FT orthologs). Understanding this network explains how plants measure day length, remember winter, and time reproduction (see `floral_induction.md`, `photoperiodism_in_plants.md`, `vernalization.md`).

## The florigen concept: FT

**FT (FLOWERING LOCUS T)** encodes a small phosphatidylethanolamine-binding protein that acts as the mobile **florigen** — the long-sought "flowering hormone." FT is produced in leaf companion cells under inductive conditions and transported through the phloem to the shoot apex, where it interacts with the bZIP transcription factor **FD** and 14-3-3 proteins to form a complex that activates *APETALA1* (*AP1*) and *SOC1* in the meristem, triggering floral identity (see `axillary_and_flower_meristems.md`).

FT is the convergence point of all major flowering pathways:

- **Photoperiod pathway** — activates *FT* under long days via CO.
- **Vernalization pathway** — silences *FLC*, which represses *FT*.
- **Gibberellin pathway** — promotes *FT* expression.
- **Autonomous/age pathway** — activates *FT* as plants mature.

The discovery that FT protein itself (not just mRNA) moves over long distances was a landmark result (Corbesier et al. 2007), confirming the florigen hypothesis first proposed by Chailakhyan in the 1930s.

## The repressor: FLC

**FLC (FLOWERING LOCUS C)** is a MADS-box transcription factor that represses flowering by directly binding and silencing *FT* and *SOC1* promoters. FLC is the target of vernalization: prolonged cold induces chromatin modifications (H3K27me3 marks) at the *FLC* locus that stably silence its expression. Without vernalization, FLC remains active and prevents flowering — the molecular basis of winter annual and biennial habit.

FLC integrates multiple inputs: it is activated by FRIGIDA (*FRI*), a protein that promotes *FLC* expression in winter ecotypes; it is repressed by the autonomous pathway and by gibberellins; and its silencing by cold is mitotically stable but reset during embryogenesis.

## The integrator: SOC1

**SOC1 (SUPPRESSOR OF OVEREXPRESSION OF CONSTANS 1)**, also called *AGL20*, is a MADS-box transcription factor that integrates signals from all flowering pathways. It is activated by FT-FD complexes, by gibberellins, and by the autonomous pathway; it is repressed by FLC. SOC1 then activates floral meristem identity genes (*AP1*, *LEAFY*, *CAL*) and promotes the transition of the shoot apex to flowering. SOC1 acts as a hub — its expression level reflects the sum of all inductive and repressive inputs.

## The photoperiod sensor: CO

**CO (CONSTANS)** is a zinc-finger transcription factor that activates *FT* expression under long days. CO protein is stabilized by light (via phytochrome and cryptochrome signaling) and degraded in darkness. Under long days, CO protein accumulates in the evening and coincides with the clock-gated expression window of *FT* activators — the **coincidence mechanism** that measures day length. Under short days, CO is degraded before it can activate *FT*. CO also regulates other photoperiod-responsive genes, linking the clock to flowering.

## Additional regulators

- **GI (GIGANTEA)** — a nuclear protein that stabilizes CO and regulates circadian clock outputs; promotes *FT* expression.
- **TFL1 (TERMINAL FLOWER 1)** — a phosphatidylethanolamine-binding protein related to FT that *represses* flowering and maintains indeterminate inflorescence meristems; the FT/TFL1 balance determines whether the apex flowers or continues growing.
- **AP1, LFY, CAL** — floral meristem identity genes activated downstream of FT/SOC1; AP1 and LFY are required for sepal/petal/stamen identity.

## Conservation and crop applications

FT orthologs are the most conserved flowering genes across angiosperms: *Hd3a* in rice, *SP* (SELF PRUNING) in tomato, *VRN3* in wheat, and *TFL1* homologs in poplar all regulate seasonal flowering. In crops, allelic variation at FT-pathway genes underlies major domestication traits — photoperiod insensitivity in soybean and rice, vernalization requirement in wheat, and flowering time in maize (*ZmCCT* genes). Manipulating FT expression can induce flowering on demand, with applications in breeding and year-round production.

## References

- Corbesier, L., Vincent, C., Jourdain, A., et al. (2007) FT protein movement contributes to long-distance signaling in floral induction of *Arabidopsis*. *Science* 316: 1030–1033.
- Pin, P.A. & Nilsson, O. (2012) The multifaceted role of FLOWERING LOCUS T in plant development. *Plant Biotechnology Journal* 10: 520–531.
- Andrés, F. & Coupland, G. (2012) The genetic basis of flowering responses to seasonal cues. *Nature Reviews Genetics* 13: 627–639.
- Taiz, L., Zeiger, E., Møller, I.M. & Murphy, A. (2015) *Plant Physiology and Development*, 6th ed. Sinauer.
- Coen, E.S. & Meyerowitz, E.M. (1991) The war of the worlds: molecular interactions between plants, animals, microbes and insects. *Cell* 67: 815–819.
