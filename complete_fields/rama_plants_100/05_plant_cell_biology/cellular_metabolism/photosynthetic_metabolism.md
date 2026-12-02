---
title: Photosynthetic Metabolism in Plants
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cellular_metabolism
topic: photosynthetic_metabolism
document_type: mechanism
biological_scale: cellular
geographic_scope: global — photosynthetic Viridiplantae
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cellular_metabolism/photosynthetic_metabolism.md
---

**Photosynthesis** is the process by which plants convert light energy into chemical energy stored as carbohydrates — the foundation of nearly all life on Earth. It occurs in chloroplasts through two coupled stages: **light-dependent reactions** that generate ATP and NADPH using light energy, and the **Calvin cycle** (light-independent reactions) that uses these energy carriers to fix CO₂ into organic carbon. This document describes the metabolic pathways of photosynthesis; the organelle structure is covered in `cellular_architecture/chloroplasts.md`.

## Light-dependent reactions

### Photosystem II (PSII)

Light is absorbed by **photosystem II**, a protein complex containing chlorophyll *a*, chlorophyll *b*, carotenoids, and the **oxygen-evolving complex (OEC)**. Excited electrons are transferred from P680 chlorophyll to **pheophytin**, then through **QA/QB plastoquinones**, to the **cytochrome *b₆f* complex**, and finally to **plastocyanin** (a copper-containing protein). The OEC splits water molecules, releasing O₂, protons (H⁺), and electrons that replace those lost from P680.

### Cytochrome *b₆f* complex

The cytochrome *b₆f* complex transfers electrons from plastoquinol (PQH₂) to plastocyanin, pumping protons across the thylakoid membrane and contributing to the proton gradient that drives ATP synthesis.

### Photosystem I (PSI)

Light is absorbed by **photosystem I**, which transfers electrons to **ferredoxin**, then to **ferredoxin-NADP⁺ reductase (FNR)**, which reduces NADP⁺ to NADPH. The electrons for PSI come from plastocyanin (from PSII via cyt *b₆f*) in linear electron flow, or from cytochrome *b₆f* in cyclic electron flow.

### ATP synthesis

Protons pumped across the thylakoid membrane create a proton gradient (proton motive force) that drives **chloroplast ATP synthase (CF₀CF₁)**, producing ATP from ADP and Pi. The ATP/NADPH ratio is adjusted by cyclic electron flow around PSI, which produces ATP without NADPH.

### Linear vs cyclic electron flow

- **Linear electron flow** — electrons flow from water through PSII → cyt *b₆f* → PSI → NADP⁺; produces ATP, NADPH, and O₂.
- **Cyclic electron flow** — electrons flow from PSI back to cyt *b₆f* via ferredoxin and plastoquinone; produces ATP only, used to balance the ATP/NADPH ratio for the Calvin cycle.

## Calvin cycle (Calvin-Benson-Bassham cycle)

The Calvin cycle fixes CO₂ into organic carbon using ATP and NADPH from the light reactions. It occurs in the chloroplast stroma and comprises three phases:

### 1. Carboxylation

**RuBisCO** (ribulose-1,5-bisphosphate carboxylase/oxygenase) catalyzes the fixation of CO₂ to **ribulose-1,5-bisphosphate (RuBP)**, producing two molecules of **3-phosphoglycerate (3-PGA)**. RuBisCO is the most abundant protein on Earth and the rate-limiting enzyme of photosynthesis.

### 2. Reduction

3-PGA is phosphorylated to **1,3-bisphosphoglycerate** by phosphoglycerate kinase (using ATP), then reduced to **glyceraldehyde-3-phosphate (G3P)** by glyceraldehyde-3-phosphate dehydrogenase (using NADPH).

### 3. Regeneration

Five-sixths of G3P is used to regenerate RuBP through a series of reactions involving **triose phosphate isomerase**, **aldolase**, **transketolase**, **sedoheptulose-1,7-bisphosphatase**, and **ribulose-5-phosphate kinase** (using ATP). The remaining one-sixth of G3P is exported to the cytosol for sucrose and starch synthesis.

### Overall stoichiometry

For each CO₂ fixed: 3 CO₂ + 9 ATP + 6 NADPH → 1 G3P + 8 ADP + 6 NADP⁺ + 8 Pi. Three turns produce one G3P; six turns produce one glucose equivalent.

## Photorespiration

RuBisCO can also bind O₂ instead of CO₂, producing **phosphoglycolate** — a wasteful byproduct that must be recycled through **photorespiration**:

1. Phosphoglycolate is dephosphorylated to glycolate in the chloroplast.
2. Glycolate is oxidized to glyoxylate in peroxisomes (producing H₂O₂).
3. Glyoxylate is transaminated to glycine.
4. Two glycine molecules are converted to serine in mitochondria (releasing CO₂ and NH₃).
5. Serine is converted back to 3-PGA in peroxisomes/chloroplasts.

Photorespiration consumes energy and releases CO₂, reducing photosynthetic efficiency by ~25% in C3 plants under warm, dry conditions. See `cellular_metabolism/carbohydrate_metabolism.md`.

## C4 and CAM photosynthesis

Some plants have evolved mechanisms to concentrate CO₂ and reduce photorespiration:

- **C4 photosynthesis** — spatial separation of CO₂ fixation (mesophyll) and Calvin cycle (bundle sheath); see `07_plant_physiology/c4_photosynthesis.md`.
- **CAM photosynthesis** — temporal separation of CO₂ fixation (night) and Calvin cycle (day); see `07_plant_physiology/cam_photosynthesis.md`.

## Regulation

Photosynthesis is regulated by:

- **Light** — light activates photosynthesis through multiple mechanisms (enzyme activation, gene expression, metabolite levels).
- **CO₂ availability** — stomatal conductance controls CO₂ uptake.
- **Temperature** — high temperatures reduce RuBisCO specificity for CO₂.
- **Nutrient status** — nitrogen and phosphorus availability limit photosynthetic capacity.
- **Feedback inhibition** — high sugar levels inhibit photosynthesis.

## Detailed light reaction mechanism

### Photosystem II

PSII is a protein complex in the thylakoid membrane containing:

- **Reaction center** — P680 chlorophyll pair; undergoes photochemistry.
- **Antenna complexes** — LHCII proteins with chlorophyll *a*, *b*, and carotenoids.
- **Oxygen-evolving complex (OEC)** — Mn₄CaO₅ cluster that splits water.

Excited electrons flow from P680 → pheophytin → QA → QB → plastoquinone → cyt *b₆f* → plastocyanin → PSI.

### Cytochrome *b₆f* complex

The cyt *b₆f* complex transfers electrons from plastoquinol (PQH₂) to plastocyanin, pumping protons across the thylakoid membrane. It also participates in cyclic electron flow around PSI.

### Photosystem I

PSI contains P700 chlorophyll pair and transfers electrons to ferredoxin → FNR → NADP⁺. In cyclic electron flow, electrons return to cyt *b₆f* via plastoquinone.

### ATP synthase

The proton gradient across the thylakoid membrane drives **CF₀CF₁ ATP synthase**, producing ATP from ADP + Pi.

## References

- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Blankenship, R. E. (2014). *Molecular Mechanisms of Photosynthesis*, 2nd ed. Wiley-Blackwell.
- Dai, Z., et al. (2020). On the mechanism of photosynthesis. *Photosynthesis Research*, 144(1), 1–15.
- Horsch, J. D., et al. (2021). RuBisCO kinetics and specificity in C3 plants. *Annual Review of Plant Biology*, 72, 215–236.
