---
title: Chloroplasts
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_architecture
topic: chloroplasts
document_type: foundations
biological_scale: cellular
geographic_scope: global — photosynthetic Viridiplantae
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_architecture/chloroplasts.md
---

The **chloroplast** is the double-membrane-bound organelle in which oxygenic photosynthesis occurs, converting light energy into chemical energy stored as carbohydrate and fixed carbon. Beyond photosynthesis, chloroplasts synthesize amino acids, fatty acids, isoprenoids, and many secondary metabolites, store starch transiently or permanently, and act as a signaling hub coordinating nuclear and cytoplasmic responses to light, stress, and development. Chloroplasts descend from an ancient cyanobacterial endosymbiont and retain their own genome, ribosomes, and division machinery — evidence of their origin that persists in every photosynthetic plant cell.

## Structure

A chloroplast is typically 5–10 µm long in leaf mesophyll cells, lens- or disc-shaped, and contains an internal membrane system of remarkable complexity:

- **Outer and inner envelope membranes** regulate metabolite exchange with the cytosol. The inner envelope carries **TIC/TOC translocons** (translocon at the inner/outer envelope membrane of chloroplasts) that import the thousands of nuclear-encoded proteins synthesized in the cytosol — the majority of the chloroplast proteome.
- **Thylakoid membranes** form flattened sacs stacked into **grana**; the membranes house the photosynthetic electron-transport chain and the light-harvesting complexes that capture photons. Granal stacks are connected by unstacked **stroma lamellae**, and the entire thylakoid system is a continuous membrane network rather than discrete compartments.
- **Stroma** is the aqueous phase containing the Calvin cycle enzymes (including RuBisCO, the most abundant protein on Earth), starch granules, plastid DNA, 70S ribosomes, and the enzymes of many biosynthetic pathways.
- **Plastoglobuli** are lipid droplets within thylakoids rich in plastoquinone, carotenoids, tocopherols, and other isoprenoids; they are sites of lipid metabolism and antioxidant storage.

The internal volume is alkalized to about pH 8 during illumination (versus ~pH 7 in the dark), which activates ATP synthase and the Calvin cycle enzymes — a light-driven proton gradient doing double duty as both energy source and regulatory signal.

## The photosynthetic machinery

Light absorption is performed by **photosystem II** (PSII) and **photosystem I** (PSI), each containing chlorophyll *a*, accessory chlorophylls *b* and *c*, and carotenoids bound to light-harvesting complexes (LHC). Excited electrons flow from water through PSII → plastoquinone → the cytochrome *b₆f* complex → plastocyanin → PSI → ferredoxin → NADP⁺ reductase, producing NADPH and, via proton translocation across the thylakoid membrane, an electrochemical gradient that drives **chloroplast ATP synthase** (CF₀CF₁). The overall stoichiometry per O₂ evolved is approximately 8 photons at each photosystem per electron pair, yielding roughly 2 NADPH + 3 ATP per CO₂ fixed under optimal conditions, though the ATP/NADPH ratio varies with conditions and species.

The two photosystems cooperate in **linear electron flow** (also called noncyclic flow); **cyclic electron flow** around PSI can adjust the ATP/NADPH ratio upward when carbon assimilation demands more ATP. Under stress — high light, drought, low CO₂ — alternative electron sinks engage: the **Mehler reaction** transfers electrons to O₂ forming superoxide, and **plastid terminal oxidase (PTOX)** oxidizes plastoquinol to dissipate excess reducing power. These safety valves are essential because photosynthetic electron transport generates reactive oxygen species that can damage the photosynthetic apparatus.

## Plastid genome and gene expression

Plastids retain a circular genome (~120–160 kb in most land plants) encoding rRNAs, tRNAs, and about 100–130 proteins, mainly subunits of the photosynthetic apparatus (e.g., subunits of PSII, PSI, cytochrome *b₆f*, ATP synthase) and ribosomal proteins. The majority of plastid proteins (~2,000–3,000) are encoded in the nucleus, synthesized in the cytosol, and imported via the TIC/TOC machinery — a division of labor reflecting endosymbiotic gene transfer to the nucleus during evolution.

Plastid gene expression is regulated at transcription (plastid-encoded RNA polymerase plus a phage-type polymerase imported from the nucleus), RNA processing (extensive RNA editing in some lineages), translation, and protein stability. Because chloroplasts divide semi-autonomously and inherit their genomes maternally in most angiosperms, plastid genetics underlies **cytoplasmic male sterility (CMS)** — a trait exploited in hybrid seed production — and provides markers for phylogenetic studies.

## Chloroplast differentiation and transitions

Chloroplasts are developmentally plastic organelles that interconvert with other plastid types:

- **Etioplasts** form in dark-grown seedlings; they contain prolamellar bodies (membrane lattices) and accumulate **protochlorophyllide**, which is photoreduced to chlorophyllide upon illumination by NADPH:protochlorophyllide oxidoreductase (POR). During greening, etioplasts differentiate into chloroplasts within hours.
- Chloroplasts can differentiate into **chromoplasts** (pigment-storing, e.g., in ripe fruit), **amyloplasts** (starch-storing, e.g., in tubers and roots), or **leucoplasts**; see `chromoplasts_and_leucoplasts.md`.
- In some species, chloroplasts transdifferentiate back during senescence into **gerontoplasts** — chloroplasts stripped of photosynthetic machinery that persist until autophagic degradation.
- In non-photosynthetic tissues (roots, seeds), proplastids differentiate directly into leucoplasts without passing through a chloroplast stage.

## Metabolic roles beyond photosynthesis

The stroma hosts more than the Calvin cycle:

- **Nitrogen assimilation** — glutamate synthase (Fd-GOGAT or NADH-GOGAT) and glutamine synthetase (GS) incorporate ammonia into amino acids; the GS/GOGAT cycle is the primary route for N assimilation in leaves.
- **Fatty acid synthesis** — acetyl-CoA carboxylase (ACCase) and fatty acid synthase (FAS) produce C16–C18 fatty acids exported to the cytosol/ER for membrane lipid synthesis.
- **Isoprenoid biosynthesis** — the methylerythritol phosphate (MEP) pathway produces IPP and DMAPP for chlorophyll, carotenoid, plastoquinone, and monoterpene synthesis; the cytosolic mevalonate pathway supplies sesquiterpenes and sterols.
- **Tetrapyrrole synthesis** — the 5-aminolevulinic acid (ALA) pathway produces chlorophyll and heme precursors; intermediates like Mg-protoporphyrin IX act as retrograde signals.
- **Starch synthesis** — ADP-glucose pyrophosphorylase (AGPase) produces ADP-glucose for starch synthases; transitory starch accumulates in the light and is degraded at night for export to sinks.

These roles are detailed in `cellular_metabolism/` and `12_plant_biochemistry/`.

## Signaling functions

Chloroplasts generate **retrograde signals** — including the tetrapyrrole precursor Mg-protoporphyrin IX, phosphonucleotide derivatives (e.g., 3′-phosphoadenosine 5′-phosphate, PAP), reactive oxygen species, and metabolites such as 2-C-methyl-D-erythritol 2,4-cyclodiphosphate (MEcPP) — that inform the nucleus about light, stress, and developmental state. These signals modulate nuclear gene expression through transcription factors such as GUN1 (a chloroplast-localized pentatricopeptide repeat protein) and downstream pathways. Retrograde signaling is treated in `long_distance_signaling.md` and `ros_signaling.md`.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Stern, D. B., et al. (2010). Chloroplast retrograde signaling: interactions between stress responses, development and metabolism. *Molecular Plant*, 3(2), 257–268.
- Uemura, T., Yamamoto, N., Katayama, N., Makino, A., & Yokota, A. (2015). Organization and dynamics of the plastid genome. *Annu. Rev. Plant Biol.*, 66, 93–114.
- Niyogi, K. K. (1999). Safety valves for photosynthesis. *Current Opinion in Plant Biology*, 2(6), 475–480.
