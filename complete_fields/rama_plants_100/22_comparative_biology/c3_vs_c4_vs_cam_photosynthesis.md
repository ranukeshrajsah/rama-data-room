---
title: C3 vs. C4 vs. CAM Photosynthesis
corpus_id: plants
domain: 22_comparative_biology
subdomain: physiology
subdomain_note: comparative
topic: c3_vs_c4_vs_cam_photosynthesis
document_type: comparative
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/22_comparative_biology/c3_vs_c4_vs_cam_photosynthesis.md
---

**C3, C4, and CAM photosynthesis** are the three carbon-concentrating strategies plants use to fix CO₂. They differ in where the initial carbon fixation occurs, which enzyme catalyzes it, and the spatial/temporal separation of carbon fixation from the Calvin cycle. The differences are not merely biochemical curiosities — they determine which plants dominate which climates, crop yields, and the global carbon cycle. See `07_plant_physiology/photosynthesis` for the underlying biochemistry.

## The three pathways

| Feature | C3 | C4 | CAM |
|---|---|---|---|
| Initial CO₂ acceptor | RuBP (3-carbon) via RuBisCO | PEP (3-carbon) via PEP carboxylase | PEP via PEP carboxylase |
| First product | 3-phosphoglycerate (3C) | Oxaloacetate (4C) | Malate (4C) stored in vacuoles |
| Calvin cycle location | Mesophyll chloroplasts | Bundle sheath chloroplasts | Mesophyll chloroplasts |
| Spatial separation | None — all in mesophyll | Kranz anatomy: mesophyll vs. bundle sheath | None — same cells |
| Temporal separation | None | None (simultaneous day) | Day/night: CO₂ fixed at night, released to Calvin cycle by day |
| Stomatal behavior | Open during day | Open during day | Stomata open at night, closed by day |
| Water use efficiency | Lowest | High | Highest |
| Photorespiration | High in hot, dry, bright conditions | Minimal (CO₂ concentrated at RuBisCO site) | Minimal (RuBisCO sees elevated CO₂) |
| Typical habitats | Cool, moist, temperate | Hot, bright, seasonal drought | Arid deserts, epiphytes, CAM epiphytes |
| Example taxa | Most plants: trees, crops (rice, wheat, soybean) | Grasses (maize, sorghum, sugarcane), some sedges | Cacti, agaves, orchids, pineapple, some succulents |

## Mechanisms

### C3 (Calvin–Benson cycle only)

RuBisCO fixes CO₂ directly onto RuBP in mesophyll cells. Simple and efficient at low temperature and high CO₂/low O₂ ratios, but RuBisCO also binds O₂, triggering **photorespiration** — a wasteful pathway that releases fixed carbon. Photorespiration rises steeply with temperature and dryness, making C3 plants inefficient in hot, bright, arid conditions. C3 plants dominate cool, moist, temperate environments and shade habitats where light and CO₂ are not limiting.

### C4 (Hatch–Slack cycle + Kranz anatomy)

Mesophyll cells fix CO₂ onto PEP using PEP carboxylase (which has no oxygenase activity) to form a 4-carbon acid. This acid is transported to **bundle sheath cells**, where it is decarboxylated, releasing concentrated CO₂ around RuBisCO. The result: RuBisCO operates near CO₂ saturation, suppressing photorespiration. The **Kranz anatomy** — concentric rings of mesophyll and bundle sheath cells around veins — is the structural correlate. C4 plants sacrifice some energy (extra ATP for the C4 cycle) but gain large advantages in hot, bright, water-limited environments. Examples: maize, sorghum, sugarcane, *Amaranthus*, many grasses and sedges.

### CAM (Crassulacean acid metabolism)

CAM plants separate fixation and Calvin cycle **in time** rather than space. At night, stomata open, PEP carboxylase fixes CO₂ into malic acid stored in vacuoles. During the day, stomata close (minimizing water loss), malate is decarboxylated, and the released CO₂ feeds the Calvin cycle. CAM is the most water-efficient strategy — up to 5–10× better water-use efficiency than C3 — and is common in succulents, epiphytes, and plants of arid or epiphytic habitats. See `crassulacean_vs_c4_metabolism.md` for the detailed comparison.

## Trade-offs and costs

- **C3**: lowest cost, highest photosynthetic efficiency at low temperature and high CO₂; suffers photorespiration in heat. Dominates by species count and biomass in most biomes.
- **C4**: adds ~2 ATP per CO₂ fixed and requires Kranz anatomy (a developmental cost); pays off when photorespiration would be severe — hot, bright, dry environments. About 7,500–10,000 species, concentrated in grasses, sedges, and some dicots.
- **CAM**: adds vacuolar storage cost and night-time metabolism; pays off under severe water stress or where CO₂ acquisition must be separated from water loss. ~16,000–20,000 species, concentrated in Crassulaceae, Cactaceae, Orchidaceae, Bromeliaceae, and some succulents.

## Ecological distribution and evolution

C4 and CAM evolved independently multiple times — C4 at least 60 times, CAM at least 35 times. C4 is overwhelmingly a grass/sedge phenomenon linked to the Miocene expansion of grasslands and declining atmospheric CO₂; it is concentrated in tropical and subtropical regions but has evolved repeatedly in temperate lineages too (e.g., *Spartina*, some *Alloteropsis*). CAM is concentrated in arid and epiphytic habitats and is less tied to climate zones per se than to microsite water availability.

Human relevance is enormous: C4 crops (maize, sugarcane, sorghum, millet) dominate tropical agriculture; C3 crops (rice, wheat, soybean) dominate temperate agriculture and are the most important targets for photosynthetic improvement. See `C3_vs_C4_water_use_efficiency.md` for the water-use angle and `c3_vs_c4_vs_cam_photosynthesis.md` for deeper mechanism.

## When each strategy wins

C3 wins where temperature is moderate, water is ample, and light is not excessive — temperate forests, wetlands, most crops. C4 wins where heat and drought coincide with bright light — tropical grasslands, savannas, hot deserts. CAM wins where water is chronically scarce or where the plant must fix CO₂ at night — deserts, epiphytes, some succulent lineages. The three strategies are not strictly exclusive: some plants show **C3–C4 intermediates**, facultative CAM, or switch between pathways depending on conditions (e.g., *Mesembryanthemum crystallinum* shifts from C3 to CAM under drought).

## Biochemical detail: the role of PEP carboxylase

Both C4 and CAM use **PEP carboxylase (PEPC)** for initial CO₂ fixation — an enzyme with a very high affinity for HCO₃⁻ and no oxygenase activity, unlike RuBisCO. PEPC fixes HCO₃⁻ onto phosphoenolpyruvate (PEP) to form oxaloacetate, which is rapidly converted to malate or aspartate. The choice of C4 vs. CAM depends on where and when this fixation product is decarboxylated:

- In C4, the 4-carbon acid shuttles to bundle sheath cells where it is decarboxylated by **NADP-malic enzyme**, **NAD-malic enzyme**, or **PEP carboxykinase** — three biochemically distinct C4 subtypes with different energetics.
- In CAM, the acid is stored in vacuoles overnight and decarboxylated the next day in the same cells.

PEPC itself is regulated — it is inhibited by malate and activated by light and CO₂ — ensuring the pathway operates only when conditions favor carbon fixation. The regulation of PEPC and the compartmentation of its product are the key innovations that distinguish C4 and CAM from C3.

## Evolutionary origins

All three pathways use the same Calvin–Benson cycle for final CO₂ fixation; C4 and CAM are modifications that concentrate CO₂ around RuBisCO. C4 likely evolved from C3 ancestors in warm environments where photorespiration was costly; the transition required coordinated changes in anatomy (Kranz), biochemistry (PEPC, decarboxylases), and gene regulation. CAM evolved independently multiple times, often in succulents and epiphytes; it is considered evolutionarily "easier" than C4 because it requires biochemical but not anatomical innovation — though the vacuolar storage requirement is substantial. Intermediate forms exist: C3–C4 intermediates show partial compartmentation; some species switch between C3 and CAM facultatively.

## Quantitative comparison: photosynthetic efficiency

Under optimal conditions (moderate temperature, high CO₂, ample water), C3 plants have the highest quantum yield — they fix more CO₂ per photon absorbed. Under hot, dry, bright conditions, C4 plants outperform C3 by 2–3× in photosynthetic rate; CAM plants can match or exceed C4 in water-use efficiency but have lower maximum photosynthetic rates. The crossover point depends on temperature and water availability — C3 is optimal below ~25°C with ample water; C4 above ~30°C or under water stress; CAM under severe water stress.

**Water-use efficiency (WUE)** — carbon gained per unit water lost — is highest in CAM (up to 10× C3), intermediate in C4 (2–3× C3), lowest in C3. This is why CAM plants dominate deserts and CAM epiphytes dominate canopy habitats where water is limiting.

## References

- Sage, R.F. (2018) The evolution of C4 photosynthesis. *New Phytologist* 227: 994–1013.
- Edwards, G.E., Franceschi, V.R., & Vozzella, L. (2001) C4 photosynthesis: Kranz anatomy is not essential. *Plant Physiology* 125: 1573–1582.
- Silvera, K., Santiago, L.S., Cushman, J.C., & Winter, K. (2010) Crassulacean acid metabolism and epiphytes. *Plant Physiology* 154: 1451–1463.
- Monson, R.K. & Smith, E.N. (eds.) (2015) *Photosynthesis and Cell Respiration*. Jones & Bartlett Learning.
- Raven, P.H., Evert, R.F., & Eichhorn, S.E. (2005) *Biology of Plants*, 7th ed. W.H. Freeman.
