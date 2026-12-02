---
title: Crassulacean (CAM) vs. C4 Metabolism
corpus_id: plants
domain: 22_comparative_biology
subdomain: physiology
subdomain_note: comparative
topic: crassulacean_vs_c4_metabolism
document_type: comparative
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/22_comparative_biology/crassulacean_vs_c4_metabolism.md
---

**CAM** (Crassulacean acid metabolism) and **C4** photosynthesis are both carbon-concentrating mechanisms that suppress photorespiration, but they solve the problem differently: C4 separates carbon fixation and the Calvin cycle **in space** using Kranz anatomy, while CAM separates them **in time** by fixing CO₂ at night and releasing it to the Calvin cycle during the day. Both use PEP carboxylase for initial fixation; the differences in timing, anatomy, and ecological context are substantial. For the three-way comparison including C3, see `c3_vs_c4_vs_cam_photosynthesis.md`.

## Core mechanism comparison

| Feature | C4 | CAM |
|---|---|---|
| Initial fixation enzyme | PEP carboxylase (PEPC) | PEP carboxylase (PEPC) |
| First stable product | Oxaloacetate → malate/aspartate | Malic acid (stored in vacuoles) |
| Separation of fixation from Calvin cycle | Spatial: mesophyll vs. bundle sheath | Temporal: night vs. day |
| Anatomical requirement | Kranz anatomy (or equivalent compartmentation) | Large vacuoles for acid storage; no Kranz required |
| Stomatal timing | Open during day | Open at night, closed during day |
| Water loss pattern | Transpiration during day alongside photosynthesis | Transpiration concentrated at night (lower VPD) |
| Water-use efficiency | High (2–3× C3) | Very high (up to 5–10× C3) |
| CO₂ uptake timing | Continuous during day | Pulsed at night |
| Energy cost | Extra ATP for C4 cycle | Extra ATP for night fixation + vacuolar transport |
| Typical tissue | Leaves with Kranz anatomy | Succulent leaves/stems, or ordinary leaves in some species |

## Mechanistic details

### C4 pathway

In mesophyll cells, atmospheric CO₂ is fixed by PEPC onto PEP, forming oxaloacetate, which is converted to malate or aspartate. This 4-carbon acid diffuses to bundle sheath cells through plasmodesmata, where it is decarboxylated — releasing CO₂ at high concentration around RuBisCO in the chloroplast. The regenerated 3-carbon skeleton (pyruvate) returns to mesophyll cells to be re-phosphorylated to PEP using ATP. The net effect: RuBisCO operates near CO₂ saturation, minimizing photorespiration. The system requires **Kranz anatomy** — concentric layers of mesophyll and bundle sheath cells around each vein — though some C4 species (e.g., *Chenopodium*, some sedges) show reduced or modified Kranz structure, and a few use single-cell C4 (e.g., *Bienertia*, *Salsola*).

### CAM pathway

CAM plants open stomata at night when vapor pressure deficit (VPD) is low, fixing CO₂ via PEPC into malic acid stored in large vacuoles. During the day, stomata close; malate is exported from vacuoles, decarboxylated (via NADP-malic enzyme or PEP carboxykinase depending on subtype), and the released CO₂ feeds the Calvin cycle in the same mesophyll cells. Subtypes include **CAM-C3** (night fixation only), **CAM-idling** (partial CAM under mild stress), **CAM-cycling** (PEPC refixation during day without net CO₂ uptake), and **facultative CAM** (switches between C3 and CAM depending on water availability — e.g., *Mesembryanthemum crystallinum*, some *Clusia*).

## Ecological contexts

- **C4** dominates hot, bright, seasonally dry environments — tropical and subtropical grasslands, savannas, deserts. It is strongly associated with the Poaceae (grasses) and Cyperaceae (sedges), and with the Miocene expansion of grassland biomes.
- **CAM** dominates environments where water stress is chronic or where CO₂ must be acquired without daytime transpiration — deserts (cacti, agaves), epiphytic habitats (orchids, bromeliads, some ferns), and saline or nutrient-poor substrates. Some CAM species are not succulents at all (e.g., many orchids use CAM with thin leaves).

## Trade-offs

- **C4** pays an energy cost (2 ATP per CO₂) and requires specialized anatomy; it does not reduce total water loss as dramatically as CAM because stomata are open during the hot day, though higher water-use efficiency still helps. C4 is most advantageous when light is abundant and temperature high — the conditions where photorespiration would otherwise dominate.
- **CAM** pays a larger energy cost and requires bulky vacuolar storage; its advantage is maximal water conservation and the ability to use CO₂ fixed at night. CAM is most advantageous when water is the primary limiting factor — deserts, epiphytes, saline soils.
- **Overlap**: some species show both C4 and CAM-like features; *Salsola* and some Chenopodiaceae are C4-CAM intermediates. The pathways are evolutionarily labile — CAM has evolved from C3 ancestors many times, and C4 from C3 many times; C4→CAM transitions are rarer.

## When each wins

C4 wins in hot, bright, moderately dry environments with seasonal rainfall — savannas, tropical grasslands, warm deserts. CAM wins in arid deserts, epiphytic microhabitats, and saline or nutrient-poor substrates where daytime transpiration must be minimized. The two strategies are complementary rather than competitive: C4 optimizes photosynthesis under heat and moderate drought, CAM optimizes water conservation under chronic scarcity. Many CAM species (e.g., *Opuntia*, *Aloe*) are also succulents whose tissue water storage complements the metabolic strategy.

## Biochemical subtypes and intermediates

CAM is not monolithic. Three decarboxylation enzymes define CAM subtypes: **NADP-malic enzyme CAM** (most common, e.g., cacti, agaves), **NAD-malic enzyme CAM**, and **PEP carboxykinase CAM** (e.g., *Clusia*, some orchids). Each has different energy costs and taxonomic distributions. Intermediate forms blur the boundaries:

- **C3–CAM intermediates**: some species show partial CAM — fixing some CO₂ at night while also fixing CO₂ during the day via C3 (e.g., *Clusia rosea* in its natural range vs. greenhouse-grown).
- **CAM-cycling**: PEPC refixation of respired CO₂ during the day without net CO₂ uptake — a water-saving mechanism without full CAM.
- **CAM-idling**: stomata remain closed even at night; the plant survives on stored CO₂ — extreme drought survival mode.
- **Facultative CAM**: species switch between C3 and CAM depending on water availability (*Mesembryanthemum crystallinum*, *Portulaca oleracea*) — the same genotype produces different phenotypes.

C4 similarly shows subtypes (NADP-ME, NAD-ME, PEPCK) and intermediates (C3–C4 intermediates with partial Kranz anatomy, single-cell C4). The existence of intermediates in both pathways suggests they evolved gradually rather than as complete innovations.

## Agronomic and biotechnological relevance

Engineering C4 photosynthesis into C3 crops (rice, wheat) is a major research goal — it could increase yield potential by 30–50% in hot climates. CAM engineering is less pursued but could benefit water-limited agriculture. Understanding the regulatory networks (e.g., *Scarecrow* genes for Kranz anatomy, *PPCK* for CAM) is the current frontier. The comparison matters practically: C4 improves yield under heat; CAM improves yield under drought.

## Energetics and resource costs

Both pathways cost more energy than C3 — this is the fundamental trade-off. C4 requires 2 extra ATP per CO₂ fixed (for PEP regeneration); CAM requires similar energy plus vacuolar transport costs. The energy cost is justified when photorespiration would otherwise waste more energy — in hot, bright conditions where C3 plants lose up to 50% of fixed carbon to photorespiration.

CAM has an additional cost: it operates at night when light is unavailable for photosynthesis — the fixed carbon must be stored until day. This requires large vacuoles and imposes a temporal constraint — the plant cannot respond rapidly to changing light conditions. C4 operates continuously during the day — it can adjust photosynthesis rate in real-time.

## References

- Edwards, G.E. & Vozzella, L. (2018) C4 photosynthesis: from single cells to whole plant. *Molecular Plant* 11: 11–28.
- Silvera, K., et al. (2010) Crassulacean acid metabolism and epiphytes. *Plant Physiology* 154: 1451–1463.
- Winter, K. & Smith, J.A.C. (Eds.) (1996) *Crassulacean Acid Metabolism: Biochemistry, Ecophysiology and Evolution*. Springer.
- Sage, R.F. (2018) The evolution of C4 photosynthesis. *New Phytologist* 227: 994–1013.
- Lüttge, U. (2004) Ecophysiology of Crassulacean acid metabolism. *Annals of Botany* 93: 629–652.
