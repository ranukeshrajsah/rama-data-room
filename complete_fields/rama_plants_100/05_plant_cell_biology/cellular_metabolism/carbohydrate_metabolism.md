---
title: Carbohydrate Metabolism in Plants
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_metabolism
topic: carbohydrate_metabolism
document_type: foundations
biological_scale: cellular
geographic_scope: global — all land plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_metabolism/carbohydrate_metabolism.md
---

**Carbohydrate metabolism** encompasses the synthesis, degradation, and interconversion of sugars and polysaccharides in plants — the foundation of plant energy metabolism and carbon partitioning. Plants produce carbohydrates through photosynthesis, store them as starch, transport them as sucrose, and degrade them for energy through glycolysis and respiration. This document covers the major carbohydrate metabolic pathways; photosynthesis is detailed in `cellular_metabolism/photosynthetic_metabolism.md`.

## Photosynthetic carbon fixation

Photosynthesis fixes CO₂ into organic carbon via the Calvin cycle — see `cellular_metabolism/photosynthetic_metabolism.md`. The products are **triose phosphates** (glyceraldehyde-3-phosphate, G3P), which are exported to the cytosol for sucrose and starch synthesis.

## Sucrose synthesis and transport

Sucrose is the primary transport sugar in plants — it is non-reducing, stable, and easily transported through the phloem.

### Sucrose synthesis

Sucrose is synthesized in the cytosol from triose phosphates exported from the chloroplast:

1. **Triose phosphate export** — G3P is exchanged for Pi across the chloroplast envelope.
2. **Fructose-1,6-bisphosphatase** — converts fructose-1,6-bisphosphate to fructose-6-phosphate.
3. **Glucose-6-phosphate isomerase** — converts F6P to glucose-6-phosphate.
4. **Sucrose phosphate synthase (SPS)** — converts G6P + UDP-glucose to sucrose-6-phosphate.
5. **Sucrose phosphatase** — converts sucrose-6-phosphate to sucrose.

Sucrose is then loaded into the phloem for transport to sinks — see `12_plant_biochemistry/primary_metabolism/photosynthate_transport_metabolites.md`.

## Starch synthesis and degradation

### Starch synthesis

Starch is the primary storage carbohydrate in plants — a polymer of glucose stored in plastids (chloroplasts for transitory starch, amyloplasts for storage starch).

1. **ADP-glucose pyrophosphorylase (AGPase)** — produces ADP-glucose from glucose-1-phosphate and ATP in the plastid stroma.
2. **Starch synthases** — add glucose residues to starch chains (granule-bound and soluble forms).
3. **Branching enzyme (SBE)** — introduces α-1,6 branches to form amylopectin.
4. **Debranching enzyme** — removes branches to form amylose.

### Starch degradation

Starch is degraded to maltose and glucose:

1. **α-Amylase** — cleaves α-1,4 links internally.
2. **β-Amylase** — cleaves α-1,4 links from the non-reducing end.
3. **Debranching enzyme** — removes α-1,6 branches.
4. **Maltase** — converts maltose to glucose.

Starch degradation is critical at night when photosynthesis stops — transitory starch in chloroplasts is degraded to maltose for export to the cytosol and phloem loading.

## Glycolysis and respiration

Carbohydrates are degraded for energy through glycolysis and the TCA cycle — see `cellular_metabolism/plant_respiration.md`.

## Sugar metabolism and signaling

Sugars are not just energy sources but also signaling molecules:

- **Sucrose** — regulates gene expression through hexokinase-dependent and -independent pathways.
- **Glucose** — regulates seed germination, flowering, and stress responses.
- **Fructose** — involved in stress responses.
- **Trehalose** — a disaccharide that regulates stress tolerance and development.

See `cell_signaling/hormonal_signaling_overview.md` for sugar-hormone interactions.

## Cell wall carbohydrate metabolism

Cell wall polysaccharides (cellulose, hemicellulose, pectin) are synthesized and degraded through specialized pathways — see `cell_walls/cell_wall_biosynthesis.md` and `cell_walls/cell_wall_remodeling_and_expansion.md`.

## Comparative carbohydrate metabolism

Different plant groups have different carbohydrate metabolism strategies:

- **C3 plants** — standard Calvin cycle; see `cellular_metabolism/photosynthetic_metabolism.md`.
- **C4 plants** — CO₂ concentrating mechanism; see `07_plant_physiology/c4_photosynthesis.md`.
- **CAM plants** — temporal CO₂ separation; see `07_plant_physiology/cam_photosynthesis.md`.
- **Storage organs** — tubers, roots, and seeds accumulate starch through specialized amyloplast metabolism.

## Regulation

Carbohydrate metabolism is regulated by:

- **Light** — light activates photosynthesis and starch synthesis; darkness activates starch degradation.
- **Sugar levels** — high sugar levels inhibit photosynthesis (feedback inhibition) and activate storage.
- **Developmental stage** — carbohydrate metabolism changes during growth, flowering, and senescence.
- **Stress** — drought, salinity, and temperature stress alter carbohydrate partitioning.

## Detailed enzyme functions

### Sucrose synthesis enzymes

- **Sucrose phosphate synthase (SPS)** — catalyzes G6P + UDP-glucose → sucrose-6-phosphate; the committed step of sucrose synthesis; regulated by phosphorylation and allosterically by metabolites.
- **Sucrose phosphatase (SPP)** — converts sucrose-6-phosphate to sucrose; produces Pi.
- **Triose phosphate isomerase** — interconverts G3P and DHAP.
- **Fructose-1,6-bisphosphatase** — converts F1,6BP to F6P in the cytosol.
- **Glucose-6-phosphate isomerase** — converts F6P to G6P.

### Starch synthesis enzymes

- **ADP-glucose pyrophosphorylase (AGPase)** — produces ADP-glucose from G1P + ATP; the rate-limiting enzyme of starch synthesis.
- **Granule-bound starch synthase (GBSS/Waxy)** — elongates amylose chains.
- **Soluble starch synthase (SSS)** — elongates amylopectin chains.
- **Starch branching enzyme (SBE)** — introduces α-1,6 branches.
- **Starch debranching enzyme (DBE)** — removes branches to form amylose and adjust granule structure.

### Starch degradation enzymes

- **α-Amylase** — endo-acting; cleaves α-1,4 links.
- **β-Amylase** — exo-acting; cleaves α-1,4 links from non-reducing ends.
- **Debranching enzyme (isoamylase, pullulanase)** — removes α-1,6 branches.
- **Maltase** — converts maltose to glucose.
- **Disproportionating enzyme (D-enzyme)** — transfers glucan units between chains.

## Detailed sucrose transport mechanism

Sucrose is loaded into the phloem through two mechanisms:

### Symplastic loading

In some plants (many trees, some herbs), sucrose moves from mesophyll cells to sieve tube elements through plasmodesmata:

- Sucrose diffuses through plasmodesmatal connections.
- No energy required for loading.
- Requires high plasmodesmatal connectivity between mesophyll and phloem.

### Apoplastic loading

In many herbaceous plants, sucrose is loaded through the apoplast:

1. **Sucrose export** — sucrose is exported from mesophyll cells into the apoplast by SWEET efflux carriers or H⁺/sucrose symporters in reverse.
2. **Apoplastic diffusion** — sucrose diffuses through the cell wall space.
3. **Sieve tube uptake** — sucrose is taken up into sieve tube elements by SUTs (H⁺/sucrose symporters) using the proton gradient maintained by H⁺-ATPases.

Apoplastic loading is more efficient for long-distance transport and is common in herbaceous plants.

## References

- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Stitt, M., & Zeeman, S. C. (2012). Starch turnover: Its relevance to photosynthesis and yield. *Current Opinion in Plant Biology*, 15(2), 156–163.
- Turgeon, R. (2010). The plant vascular system: Evolution, development and functions. *Journal of Integrative Plant Biology*, 52(1), 1–3.
- Kiss, T., et al. (2020). Sucrose metabolism: Sucrose biosynthesis and degradation. *In: Plant Sugar Metabolism in Agriculture*, Springer.
