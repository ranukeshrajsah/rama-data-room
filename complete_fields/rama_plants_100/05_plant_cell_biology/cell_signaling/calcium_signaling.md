---
title: Calcium Signaling in Plants
corpus_id: plants
domain: 05_plant_cell_biology
subdomain: cell_signaling
topic: calcium_signaling
document_type: mechanism
biological_scale: cellular
geographic_scope: global — all land plants
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/05_plant_cell_biology/cell_signaling/calcium_signaling.md
---

**Calcium signaling** is the dominant mechanism for rapid, local intercellular and intracellular communication in plants. Cytosolic Ca²⁺ concentration is kept low (~100 nM) but can transiently rise to micromolar levels in response to stimuli — light, hormones, touch, wounding, pathogen attack — generating **calcium signatures** (spatiotemporal patterns of Ca²⁺ elevation) that encode information about the stimulus. These signatures are decoded by Ca²⁺-binding proteins that activate downstream responses.

## Ca²⁺ homeostasis

Cytosolic Ca²⁺ is maintained at low concentration by active transport:

- **Plasma membrane Ca²⁺-ATPases** — pump Ca²⁺ out of the cell using ATP.
- **SERCA-type Ca²⁺-ATPases** — pump Ca²⁺ into the ER lumen.
- **Vacuolar Ca²⁺/H⁺ exchangers** — sequester Ca²⁺ into the vacuole using the proton gradient; see `cellular_architecture/vacuoles_and_turgor.md`.
- **Plasma membrane Ca²⁺ channels** — release Ca²⁺ into the cytosol in response to stimuli.

## Ca²⁺ influx mechanisms

### Stretch-activated channels

**Mechanosensitive channels** — including the MSL (mechanosensitive channel-like) family and OSCA/TMEM16 family — open in response to membrane tension, releasing Ca²⁺ in response to touch, gravity, and osmotic stress.

### Voltage-gated channels

**Depolarization-activated Ca²⁺ channels** — including cyclic nucleotide-gated channels (CNGCs) and glutamate receptor-like channels (GLRs) — open in response to membrane depolarization, releasing Ca²⁺ in response to electrical signals and hormone-induced depolarization.

### Ligand-gated channels

**Inositol 1,4,5-trisphosphate (IP₃)-gated channels** — located on the ER and vacuole; IP₃ is produced by phospholipase C (PLC) in response to hormone and pathogen signals, triggering Ca²⁺ release from internal stores.

### ROS-activated channels

**ROS-activated Ca²⁺ channels** — including the RBOH-dependent pathway; reactive oxygen species activate Ca²⁺ channels, creating a positive feedback loop between ROS and Ca²⁺ signaling.

## Ca²⁺ signatures

Ca²⁺ signals are not uniform but have characteristic spatiotemporal patterns:

- **Oscillations** — periodic Ca²⁺ spikes that encode frequency information; different frequencies encode different signals.
- **Waves** — propagating Ca²⁺ waves that spread through tissues; important for long-distance signaling.
- **Localized transients** — brief, localized Ca²⁺ elevations near the stimulus site.
- **Global elevations** — sustained Ca²⁺ increases throughout the cell.

Different stimuli produce different Ca²⁺ signatures — e.g., touch produces rapid, localized transients; pathogen attack produces oscillatory waves; cold produces sustained elevations. The signature is decoded by Ca²⁺-binding proteins.

## Ca²⁺-binding proteins

### Calmodulin (CaM) and CaM-like proteins (CMLs)

**Calmodulin** is a small, highly conserved Ca²⁺-binding protein that undergoes a conformational change upon Ca²⁺ binding, activating downstream targets including:

- **CaM-dependent protein kinases (CPKs/CIPKs)** — phosphorylate target proteins.
- **CaM-binding transcription factors** — regulate gene expression.
- **Ion channels and pumps** — regulate membrane transport.

### Calcineurin B-like proteins (CBLs) and CBL-interacting protein kinases (CIPKs)

The **CBL/CIPK** pathway is a major Ca²⁺ signaling module in plants: CBLs bind Ca²⁺ and recruit CIPKs to phosphorylate target proteins, regulating ion transport and stress responses.

### Other Ca²⁺ sensors

- **Calcium-dependent protein kinases (CPKs/CDPKs)** — kinases with a built-in Ca²⁺-binding domain; directly activated by Ca²⁺.
- **Annexins** — Ca²⁺-binding proteins involved in membrane trafficking and signaling.

## Ca²⁺ signaling in plant responses

Ca²⁺ signatures coordinate responses to:

- **Light** — light-induced Ca²⁺ transients regulate phototropism, stomatal opening, and gene expression.
- **Hormones** — auxin, gibberellins, ABA, and other hormones trigger Ca²⁺ signals that modulate their responses.
- **Touch and mechanical stress** — touch-induced Ca²⁺ transients regulate thigmotropism and defense.
- **Pathogen attack** — pathogen-associated molecular patterns (PAMPs) trigger Ca²⁺ waves that activate defense genes; see `cell_signaling/ros_signaling.md`.
- **Wounding** — wound-induced Ca²⁺ signals propagate through tissues to activate defense.
- **Nutrient status** — Ca²⁺ signals regulate nutrient uptake and homeostasis.

## Ca²⁺ waves and long-distance signaling

Ca²⁺ waves can propagate through tissues via plasmodesmata and through the ER network — see `cell_signaling/long_distance_signaling.md`. They are important for systemic signaling: a local stimulus (e.g., wounding) generates a Ca²⁺ wave that spreads through the plant, activating defense responses in distant tissues.

## References

- Buchanan, B. B., Gruissem, W., & Jones, R. L. (Eds.). (2015). *Biochemistry and Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Taiz, L., Zeiger, E., Møller, I. M., & Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Kudla, J., et al. (2010). Advances in calcium signaling and application to agriculture. *New Phytologist*, 186(4), 767–780.
- Dodd, A. N., et al. (2010). Calcium signaling in plants. *Plant Signaling & Behavior*, 5(10), 1281–1285.
- Zhao, J., et al. (2020). Calcium signaling: a key regulator of plant development. *Annual Review of Plant Biology*, 71, 287–316.
