---
title: Photorespiration in Plants
corpus_id: plants
domain: 07_plant_physiology
subdomain: photosynthesis
topic: photorespiration
document_type: mechanism
biological_scale: molecular — cellular
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/photosynthesis/photorespiration.md
---

**Photorespiration** is the metabolic pathway initiated by the oxygenase activity of RuBisCO — the competitive reaction in which O₂, rather than CO₂, is added to ribulose-1,5-bisphosphate (RuBP). Because photorespiration consumes energy and releases previously fixed CO₂ without producing carbohydrate, it is considered a wasteful side reaction that reduces photosynthetic efficiency, particularly in C3 plants under warm, dry conditions. However, photorespiration also serves essential functions: it recycles carbon and nitrogen, prevents toxic metabolite accumulation, and provides metabolic intermediates for other pathways.

## The RuBisCO oxygenase reaction

RuBisCO is a bifunctional enzyme with two competing activities:

- **Carboxylase activity**: RuBP + CO₂ + H₂O → 2 × 3-phosphoglycerate (3-PGA) — the productive reaction that fixes carbon.
- **Oxygenase activity**: RuBP + O₂ → 1 × 3-PGA + 1 × 2-phosphoglycolate (2-PG) — the unproductive reaction that initiates photorespiration.

The ratio of carboxylation to oxygenation depends on the relative concentrations of CO₂ and O₂ at the enzyme active site and on temperature:

v_c/v_o = (V_c/K_c)·(K_o/O) / [(V_o/K_o)·(K_c/C)] ≈ (C/O) × specificity factor

where C and O are chloroplast CO₂ and O₂ concentrations, K_c and K_o are Michaelis constants, and the **specificity factor** (S_c/o = (V_c/K_c)/(V_o/K_o)) quantifies the enzyme's preference for CO₂ over O₂. S_c/o ranges from ~60–90 for most C3 plants to ~200+ for some C4 plants (values vary by species and measurement method). Higher temperature shifts the balance toward oxygenation because the oxygenase reaction has a higher activation energy.

## The photorespiratory pathway

The pathway spans three organelles — chloroplast, peroxisome, and mitochondrion — and involves ~10 enzymatic steps:

### Chloroplast steps

1. RuBP + O₂ → 3-PGA + 2-phosphoglycolate (catalyzed by RuBisCO oxygenase activity).
2. 3-PGA enters the Calvin cycle normally.
3. **Phosphoglycolate phosphatase** dephosphorylates 2-PG → glycolate.

### Peroxisome steps

4. **Glycolate oxidase** oxidizes glycolate → glyoxylate + H₂O₂, using O₂ as electron acceptor. H₂O₂ is detoxified by catalase.
5. **Glutamate:glyoxylate aminotransferase** transaminates glyoxylate with glutamate → glycine.

### Mitochondrion steps

6. **Glycine decarboxylase complex (GDC)**: two glycine molecules → serine + CO₂ + NH₃ + NADH. This releases the CO₂ that was previously fixed — the "photorespiratory carbon loss."
7. **Serine hydroxymethyltransferase**: serine is formed from glycine.
8. Serine returns to the peroxisome.
9. **Serine:glyoxylate aminotransferase**: serine + glyoxylate → hydroxypyruvate + glycine.
10. **Hydroxypyruvate reductase**: hydroxypyruvate + NADH → glycerate.
11. Glycerate returns to the chloroplast.

### Chloroplast completion

12. **Glycerate kinase**: glycerate + ATP → 3-PGA + ADP — re-entering the Calvin cycle.

### Stoichiometry

For every 2 glycolate produced (one RuBP oxygenation event producing 1 3-PGA + 1 2-PG):

- 1 CO₂ released (in mitochondrion)
- 1 NH₃ released (reassimilated via GS/GOGAT)
- 1 NADH produced (mitochondrial)
- 1 ATP consumed (glycerate kinase)
- 1 NADH consumed (hydroxypyruvate reductase, peroxisomal)
- Net: ~1 ATP and ~1 NADPH wasted per CO₂ released, plus the loss of the carbon skeleton

## Costs of photorespiration

Photorespiration reduces photosynthetic efficiency through several mechanisms:

- **Carbon loss**: ~25% of the carbon fixed by RuBisCO carboxylation can be lost as CO₂ in photorespiration under warm conditions (estimate varies with temperature and CO₂).
- **Energy waste**: ATP and NADPH consumed without net carbon gain.
- **Nitrogen cycling**: the GDC reaction releases NH₃ that must be reassimilated, consuming additional energy.
- **Reduced quantum yield**: each photorespiratory cycle wastes photons that could have fixed CO₂.

Under hot, dry conditions (high temperature, low CO₂ from stomatal closure, high O₂), photorespiration can consume 20–50% of the energy of photosynthesis in C3 plants — the primary reason C3 crops are less productive than C4 crops in tropical environments.

## Photorespiration is not purely wasteful

Despite its energetic cost, photorespiration has essential functions:

- **Nitrogen remobilization**: the pathway recycles nitrogen from photorespiratory intermediates; plants with impaired photorespiration accumulate toxic glycine and show growth defects even under ambient CO₂.
- **Redox balance**: photorespiration dissipates excess reducing power and prevents over-reduction of the electron transport chain under high light.
- **Carbon salvage**: ~75% of the carbon in 2-PG is recovered as 3-PGA; only 25% is lost as CO₂.
- **Signaling**: photorespiratory intermediates (e.g., glycolate, glyoxylate) may act as signals in stress responses.
- **Evolutionary relic**: photorespiration may have been essential when atmospheric O₂ was rising and CO₂ was falling — it may have been selected for its role in preventing RuBisCO inhibition by O₂ rather than as a wasteful accident.

Mutants deficient in photorespiratory enzymes (e.g., P-glcT, the glycolate transporter) show severe growth inhibition under ambient conditions, demonstrating that the pathway is essential even when "wasteful."

## Photorespiration and C4/CAM evolution

C4 and CAM plants evolved mechanisms to concentrate CO₂ at RuBisCO, suppressing photorespiration:

- **C4 plants**: PEP carboxylase fixes HCO₃⁻ in mesophyll cells; the resulting C4 acids are transported to bundle-sheath cells where they are decarboxylated, raising CO₂ around RuBisCO ~10-fold. This suppresses oxygenation.
- **CAM plants**: temporal separation — CO₂ fixed at night as malate, decarboxylated during the day while stomata are closed, achieving similar CO₂ concentration.

The existence of photorespiration as a significant cost drove the repeated, convergent evolution of C4 photosynthesis (~60+ independent origins) and CAM (~35+ origins) — see `c4_photosynthesis.md` and `cam_photosynthesis.md`.

## Photorespiration vs. respiration

Photorespiration is frequently confused with mitochondrial respiration, but they are fundamentally different:

| Feature | Photorespiration | Respiration |
|---------|-----------------|-------------|
| Location | Chloroplast + peroxisome + mitochondrion | Mitochondrion |
| Trigger | RuBisCO oxygenase activity | Continuous metabolic demand |
| Light dependence | Requires light (depends on RuBisCO activity) | Occurs in light and dark |
| Net effect | Releases CO₂, consumes ATP/NADPH | Releases CO₂, produces ATP |
| Purpose | Carbon/nitrogen recycling, redox balance | Energy production |

See `respiration/photorespiration_vs_respiration.md` for detailed comparison.

## Regulation

Photorespiration is regulated indirectly through:

- **Stomatal conductance**: lower gₛ → lower cᵢ → higher O₂:CO₂ ratio → more photorespiration.
- **Temperature**: higher temperature increases the oxygenase:carboxylase ratio.
- **CO₂ concentration**: elevated CO₂ suppresses photorespiration — one reason C3 crops benefit disproportionately from CO₂ fertilization.

## Photorespiration and the global carbon cycle

Photorespiration has implications beyond individual plants — it affects ecosystem and global carbon cycling. Because photorespiration releases CO₂ that was recently fixed, it reduces net primary productivity (NPP) — the carbon actually retained by plants. In tropical ecosystems where C3 plants dominate understory vegetation, photorespiration can reduce NPP by 20–30% under warm conditions. This has implications for carbon cycle models: models that ignore photorespiration overestimate terrestrial carbon uptake. As atmospheric CO₂ rises, photorespiration is suppressed (higher CO₂:O₂ ratio), potentially increasing NPP — one mechanism behind the "CO₂ fertilization effect" on ecosystem productivity. Understanding photorespiration is thus essential for predicting how terrestrial ecosystems will respond to climate change.

## Photorespiration suppression strategies

Suppressing photorespiration is a major strategy for improving C3 crop yields:

- **C4 introduction**: spatial CO₂ concentration suppresses oxygenation — the most ambitious approach.
- **Photorespiration bypasses**: engineering alternative pathways that recover carbon and energy lost in photorespiration — e.g., glycolate oxidation in chloroplasts, malate shuttle pathways.
- **RuBisCO engineering**: increasing CO₂ specificity or catalytic rate reduces oxygenation.
- **CO₂ enrichment**: raising atmospheric or leaf-level CO₂ suppresses photorespiration — the basis of CO₂ fertilization.

These strategies face challenges: photorespiration is deeply integrated with metabolism (nitrogen recycling, redox balance); bypasses may have unintended consequences; and the yield benefit depends on growing conditions (hot, dry environments benefit most). Nevertheless, even modest photorespiration suppression could significantly increase C3 crop yields — a major research frontier.

## Photorespiration and nitrogen metabolism

Photorespiration is intimately linked to nitrogen metabolism: the glycine decarboxylase step releases NH₃ that must be reassimilated via GS/GOGAT — the same pathway used for nitrate assimilation. This coupling means photorespiration affects N use efficiency — plants with high photorespiration may have altered N allocation. Understanding this link is important for predicting how photorespiration suppression might affect N metabolism and yield.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Sage, R.F. and Monson, R.K. (eds.) (1999). *C4 Plant Biology*. Academic Press.
- Keys, A.J. et al. (1978). Reassessing the pathway of glycolate metabolism in photosynthetic tissues. *Journal of Experimental Botany* 29: 1101–1110.
- Foyer, C.H. et al. (2009). Photorespiration as indispensable. *Journal of Experimental Botany* 60: 2235–2250.
- Lorimer, G.H. et al. (1978). The relative specificity of ribulose diphosphate carboxylase/oxygenase. *Biochemistry* 17: 4892–4896.
- Hagemann, M. and Bauwe, H. (2016). Photorespiration and alternative photorespiration. *Nature Plants* 2: 16155.
- Busche, R. et al. (2022). Engineering photorespiration to increase photosynthetic efficiency. *Trends in Plant Science* 27: 501–515.
