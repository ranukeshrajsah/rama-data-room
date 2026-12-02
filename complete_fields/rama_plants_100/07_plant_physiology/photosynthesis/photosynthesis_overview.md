---
title: "Photosynthesis: Overview of Light and Carbon Reactions"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/photosynthesis/photosynthesis_overview.md
document_type: document
last_reviewed: 2026-11-30
domain: 07_plant_physiology
subdomain: photosynthesis
topic: photosynthesis_overview
biological_scale: "molecular — organismal"
evidence_type: consensus
confidence: high
sources: see References section
---

**Photosynthesis** is the process by which photoautotrophic organisms convert light energy into chemical energy stored in organic molecules, using CO₂ and water as substrates and releasing O₂ as a byproduct. In plants and algae, photosynthesis occurs in chloroplasts and comprises two coupled reaction sequences: the **light reactions** (photophosphorylation in thylakoid membranes) that generate ATP and NADPH, and the **carbon reactions** (the Calvin–Benson cycle in the stroma) that use that energy to fix CO₂ into carbohydrate. Photosynthesis is the foundation of nearly all food chains and produces the oxygen atmosphere that makes aerobic life possible.

## Historical and conceptual framework

The discovery of photosynthesis unfolded over two centuries:

- **1771**: Joseph Priestley showed that mint "restores" air vitiated by burning candles — the first demonstration that plants produce O₂.
- **1779**: Jan Ingenhousz showed that light is required and that only the green parts of plants do this.
- **1782**: Jean Senebier identified CO₂ as the carbon source.
- **1804**: Nicholas Théodore de Saussure quantified that plants consume CO₂ and water and release O₂ in proportion.
- **1845**: Julius Robert Mayer proposed that plants convert light energy to chemical energy.
- **1882–1883**: Engelmann demonstrated the action spectrum of photosynthesis using oxygen-seeking bacteria and showed that chlorophyll absorbs the effective wavelengths.
- **1905**: Blackman showed that photosynthesis has light-dependent and temperature-dependent ("dark") phases.
- **1930s**: van Niel proposed the general equation using purple sulfur bacteria, correctly inferring that O₂ comes from water, not CO₂.
- **1954**: Arnon showed photophosphorylation — light-driven ATP synthesis in isolated chloroplasts.
- **1961**: Melvin Calvin's group elucidated the carbon pathway using ¹⁴CO₂ labeling in *Chlorella*, earning the 1961 Nobel Prize.

## The overall equation

The net reaction for oxygenic photosynthesis is:

6CO₂ + 12H₂O + light → C₆H₁₂O₆ + 6O₂ + 6H₂O

or more accurately, for the carbon-reduction process:

CO₂ + 2NADPH + 3ATP → (CH₂O) + 2NADP⁺ + 3ADP + 3Pi + H₂O

The light reactions generate the ATP and NADPH; the carbon reactions consume them. The ratio of ATP:NADPH produced by the light reactions must match the ratio consumed by carbon fixation — a constraint that shapes photosynthetic efficiency and the evolution of C4 and CAM pathways (see `c4_photosynthesis.md`, `cam_photosynthesis.md`).

## Chloroplast structure and compartmentation

Photosynthesis is compartmentalized within the chloroplast:

- **Thylakoid membranes**: flattened sacs containing the photosynthetic pigments (chlorophylls a and b, carotenoids) and protein complexes (photosystem II, cytochrome b₆f, photosystem I, ATP synthase). Light reactions occur here; the proton gradient for photophosphorylation is generated across the thylakoid membrane.
- **Stroma**: the aqueous matrix surrounding thylakoids, containing the enzymes of the Calvin–Benson cycle, starch synthesis, and many other metabolic pathways. Carbon fixation and most biosynthesis occur here.
- **Envelope**: the double membrane separating chloroplast from cytosol, controlling metabolite exchange via translocators (e.g., the triose phosphate/Pi antiporter).

## Light reactions: an overview

The light reactions convert photon energy into chemical energy through a series of oxidation–reduction reactions:

1. **Light absorption**: chlorophyll molecules in antenna complexes absorb photons, exciting electrons to higher energy states. The excitation energy is transferred by resonance energy transfer to reaction-center chlorophylls (P680 in PSII, P700 in PSI).
2. **Charge separation**: at each reaction center, the excited electron is transferred to a primary electron acceptor, creating a charge-separated state — a highly oxidized reaction-center chlorophyll (P680⁺ or P700⁺) and a reduced acceptor.
3. **Electron transport**: electrons flow from water through PSII, the cytochrome b₆f complex, and PSI to NADP⁺, generating NADPH. Along the way, the cytochrome b₆f complex pumps protons across the thylakoid membrane, creating a proton motive force.
4. **Photophosphorylation**: the proton gradient drives ATP synthesis through ATP synthase (CF₀CF₁ complex) — the light-driven analogue of mitochondrial oxidative phosphorylation.
5. **Water oxidation**: PSII extracts electrons from water, releasing O₂ — the source of all atmospheric O₂ from photosynthesis.

The light reactions are detailed in `light_reactions_and_photophosphorylation.md`.

## Carbon reactions: the Calvin–Benson cycle

The Calvin–Benson cycle (also called the C3 cycle or reductive pentose phosphate pathway) fixes CO₂ into organic molecules using ATP and NADPH:

1. **Carboxylation**: RuBisCO (ribulose-1,5-bisphosphate carboxylase/oxygenase) catalyzes the addition of CO₂ to ribulose-1,5-bisphosphate (RuBP), producing two molecules of 3-phosphoglycerate (3-PGA).
2. **Reduction**: 3-PGA is phosphorylated by ATP and reduced by NADPH to glyceraldehyde-3-phosphate (G3P).
3. **Regeneration**: most G3P is recycled through a series of reactions to regenerate RuBP (consuming more ATP); a fraction is exported to synthesize sucrose, starch, and other carbohydrates.

For every 3 CO₂ fixed, the cycle produces 1 G3P net and consumes 9 ATP and 6 NADPH. The cycle is detailed in `calvin_benson_cycle.md`.

## Photorespiration

RuBisCO's oxygenase activity — the competing reaction of O₂ with RuBP — initiates the **photorespiratory pathway**, which consumes energy and releases CO₂ without fixing carbon. Photorespiration is particularly costly in C3 plants under warm, dry conditions (high O₂:CO₂ ratio at the enzyme, high temperature favoring oxygenation). C4 and CAM plants evolved mechanisms to concentrate CO₂ at RuBisCO and suppress photorespiration — see `photorespiration.md`, `c4_photosynthesis.md`, and `cam_photosynthesis.md`.

## C3, C4, and CAM photosynthesis

Three photosynthetic types are recognized:

- **C3 photosynthesis**: the ancestral pathway, used by ~95% of plant species. CO₂ is fixed directly by RuBisCO in mesophyll cells. Simple but inefficient under hot, dry, or low-CO₂ conditions due to photorespiration.
- **C4 photosynthesis**: a spatial separation of initial CO₂ fixation (in mesophyll cells via PEP carboxylase) and final fixation (in bundle-sheath cells via RuBisCO). CO₂ is concentrated ~10-fold at RuBisCO, suppressing photorespiration. Evolved independently ~60+ times, dominant in tropical grasses (maize, sorghum, sugarcane). See `c4_photosynthesis.md`.
- **CAM photosynthesis**: a temporal separation — stomata open at night to fix CO₂ as malate, which is decarboxylated during the day to supply CO₂ to RuBisCO while stomata are closed. Highest water-use efficiency; typical of succulents, epiphytes, and desert plants. See `cam_photosynthesis.md`.

## Regulation of photosynthesis

The light reactions and the Calvin cycle must be balanced: if light reactions produce more ATP/NADPH than the cycle can use, the excess energy damages the photosynthetic apparatus. Regulation occurs at multiple levels:

- **Light harvesting regulation**: non-photochemical quenching (NPQ) dissipates excess absorbed energy as heat, protecting against photoinhibition.
- **Enzyme regulation**: RuBisCO activase (an ATP-dependent chaperone) maintains RuBisCO in its catalytically competent form; SBPase (sedoheptulose-1,7-bisphosphatase) is a major regulatory point in RuBP regeneration; the cytochrome b₆f complex controls electron flow rate.
- **Stomatal control**: stomata regulate CO₂ supply and water loss, linking photosynthesis to water relations.
- **Long-term acclimation**: plants adjust photosynthetic capacity (Rubisco content, antenna size, electron transport capacity) to growth conditions over days to weeks.

See `photosynthetic_regulation_and_efficiency.md` for details.

## Factors limiting photosynthesis

Photosynthesis is limited by:

- **Light**: at low light, the light reactions limit the rate; at saturating light, the carbon reactions or electron transport capacity limit.
- **CO₂**: atmospheric CO₂ (~420 ppm) is well below the saturation point (~1000+ ppm for C3); rising CO₂ is a major driver of the "CO₂ fertilization effect."
- **Temperature**: optimal range varies by species; high temperature increases photorespiration and can denature enzymes; low temperature slows all reactions.
- **Water**: stomatal closure during drought reduces CO₂ supply.
- **Nutrients**: N (Rubisco, light-harvesting), P (ATP), Mg (chlorophyll), Fe (electron transport) all limit photosynthesis when deficient.

## Ecological and agricultural significance

Photosynthesis is the primary energy input to most ecosystems and the basis of crop yield. Its efficiency determines:

- **Crop productivity**: yield is fundamentally limited by photosynthetic capacity; even small improvements in photosynthetic efficiency translate to large yield gains.
- **Ecosystem carbon uptake**: terrestrial photosynthesis removes ~120 billion tonnes of CO₂ annually (estimates vary), making it central to the global carbon cycle.
- **Oxygen production**: virtually all atmospheric O₂ derives from oxygenic photosynthesis.

Efforts to improve photosynthesis — engineering RuBisCO kinetics, introducing C4 traits into rice, optimizing light use efficiency — represent major research frontiers.

## Evolution of oxygenic photosynthesis

Oxygenic photosynthesis — the use of water as electron donor with O₂ release — evolved in cyanobacteria approximately 2.4–2.7 billion years ago, during the Great Oxidation Event. This innovation transformed Earth's atmosphere and enabled aerobic life. The photosynthetic machinery in plants descends from cyanobacterial ancestors: chloroplasts originated through endosymbiosis of a cyanobacterium, and the photosystems, electron transport chain, and Calvin cycle enzymes are conserved. Understanding this evolutionary heritage explains several features of plant photosynthesis: the dual photosystem requirement (two photons per electron), the oxygen-evolving complex's complexity, and the high efficiency of the system. It also explains why attempts to engineer more efficient photosynthesis face constraints — the system is already highly optimized by billions of years of evolution.

## Photosynthesis and the global carbon cycle

Photosynthesis is the primary carbon input to the terrestrial biosphere — removing ~120 billion tonnes of CO₂ annually (estimates vary). This gross primary productivity (GPP) is partially offset by respiration (~half returns to atmosphere), leaving net primary productivity (NPP) of ~50–60 billion tonnes C/year that supports all heterotrophic life. Photosynthesis also produces virtually all atmospheric O₂ — the oxygen we breathe is a byproduct of water oxidation in photosystem II. Understanding photosynthesis is thus essential not just for plant biology but for understanding the entire Earth system — the carbon cycle, oxygen cycle, and climate.

## Photosynthesis and bioenergy

Photosynthesis is the basis of bioenergy — biomass, biofuels, and bio-based materials all derive from photosynthetically fixed carbon. Improving photosynthetic efficiency could increase bioenergy yields: higher WUE means more biomass per unit water; higher light-use efficiency means more biomass per unit land. However, bioenergy crops face the same yield–efficiency trade-offs as food crops — improving photosynthesis may not always translate to higher biomass if sink capacity is limiting. Understanding photosynthesis is thus essential for both food and energy security.

## Photosynthesis and the origin of life

Photosynthesis is arguably the most important biological process on Earth — it created the oxygen atmosphere that enabled aerobic life, it fixed carbon that supports all food chains, and it continues to regulate the global carbon cycle. The evolution of oxygenic photosynthesis ~2.4–2.7 billion years ago transformed Earth's atmosphere and enabled the diversification of life. Understanding photosynthesis is thus not just about plant physiology — it is about understanding the process that made complex life possible and that continues to sustain it.

## Photosynthesis and food security

Photosynthesis underpins global food production — all crops depend on photosynthetic carbon fixation. Improving photosynthetic efficiency is a major strategy for increasing yields to feed a growing population. Understanding photosynthesis is thus essential for food security.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Sage, R.F. and Monson, R.K. (eds.) (1999). *C4 Plant Biology*. Academic Press.
- Blankenship, R.E. (2014). *Molecular Mechanisms of Photosynthesis*, 2nd ed. Wiley-Blackwell.
- Ke, B. (2006). *Photosynthesis: Photobiochemistry and Photobiophysics*. Science Press.
- Falkowski, P.G. and Raven, J.A. (2013). *Aquatic Photosynthesis*, 2nd ed. Princeton University Press.
- Calvin, M. and Benson, A.A. (1948). The path of carbon in photosynthesis. *Science* 107: 476–480.
- Arnon, D.I. (1954). The role of light in photosynthesis. *Science* 120: 649–655.
- Benson, A.A. and Bassham, J.A. (1971). *The Path of Carbon in Photosynthesis*. Springer.
