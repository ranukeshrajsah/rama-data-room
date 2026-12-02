---
title: Nitrogen Physiology in Plants
corpus_id: plants
domain: 07_plant_physiology
subdomain: mineral_nutrition
topic: nitrogen_physiology
document_type: mechanism
biological_scale: molecular — organismal
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/mineral_nutrition/nitrogen_physiology.md
---

**Nitrogen physiology** encompasses the acquisition, assimilation, transport, and utilization of nitrogen — the most abundant mineral nutrient in plant tissue and the element most frequently limiting plant growth. Plants absorb nitrogen primarily as nitrate (NO₃⁻) or ammonium (NH₄⁺), assimilate it into amino acids through the glutamine/glutamate pathway, distribute it via xylem and phloem, and deploy it to synthesize proteins, nucleic acids, chlorophyll, and secondary metabolites. Because nitrogen is central to photosynthetic capacity, leaf area development, and yield, its physiology intersects virtually every aspect of plant function.

## Nitrogen forms in soil and atmosphere

Plants access nitrogen through several pools:

- **Nitrate (NO₃⁻)**: produced by nitrification (oxidation of NH₄⁺ by *Nitrosomonas* and *Nitrobacter*) and the dominant available form in many aerated agricultural soils. Highly mobile in soil solution, prone to leaching.
- **Ammonium (NH₄⁺)**: produced by organic matter mineralization and fertilizer application; dominant in flooded, acidic, or recently fertilized soils. Less mobile, subject to volatilization as NH₃ and fixation in clay interlayers.
- **Organic nitrogen**: amino acids, peptides, and dissolved organic matter — historically considered unavailable to most plants, though some species possess amino-acid transporters and many rely on mycorrhizal fungi for organic N acquisition.
- **Atmospheric N₂**: unavailable to most plants directly; accessible only through biological nitrogen fixation (see `nitrogen_fixation_symbiosis_physiology.md`).
- **Atmospheric deposition**: NOₓ and NH₃ from fossil fuel combustion and agriculture contribute significant N inputs in industrial regions.

Soil N availability is controlled by the balance of mineralization, nitrification, denitrification, leaching, and plant uptake — processes mediated largely by microbial communities.

## Uptake mechanisms

Root cells acquire N through plasma membrane transporters in the epidermis and root hairs:

### Nitrate uptake

Nitrate uptake proceeds in two phases:

- **Low-affinity transport system (LATS)**: low-affinity nitrate transporters (NRT1 family, e.g., NRT1.1/CHL1) operate at high external nitrate concentrations (millimolar). NRT1.1 also functions as a nitrate sensor and signaling component, translocating to plasma membrane domains to sense nitrate availability.
- **High-affinity transport system (HATS)**: high-affinity nitrate transporters (NRT2 family, e.g., NRT2.1) coupled to a small polypeptide partner (NAR2) operate at micromolar concentrations, essential under N-limiting conditions. HATS expression is strongly induced by N starvation.

Nitrate uptake is an active process requiring proton-coupled symport (H⁺/NO₃⁻ cotransport), energized by the plasma membrane H⁺-ATPase.

### Ammonium uptake

Ammonium is taken up by ammonium transporters (AMT family), also proton-coupled. AMT1 transporters are high-affinity and dominate under low NH₄⁺ availability; AMT2 family members have lower affinity. Ammonium uptake acidifies the rhizosphere (H⁺ cotransport), which can mobilize other nutrients.

Both transport systems are regulated transcriptionally and post-translationally by N status: N starvation induces transporter expression; high N represses it. Shoot-to-root signaling via mobile peptides (e.g., CLE peptides) and the transcription factor NLP7 coordinates root N uptake with plant N demand.

## Nitrate reduction and assimilation

Nitrate must be reduced before incorporation into organic molecules:

1. **Nitrate reduction in cytosol**: nitrate reductase (NR) catalyzes NO₃⁻ + 2e⁻ + 2H⁺ → NO₂⁻ + H₂O, using NAD(P)H as electron donor. NR is a cytosolic enzyme regulated by phosphorylation (14-3-3 protein binding inhibits it) and by N status, light, and carbon supply.
2. **Nitrite reduction in plastids/chloroplasts**: nitrite reductase (NiR) catalyzes NO₂⁻ + 6e⁻ + 8H⁺ → NH₄⁺ + 2H₂O, using reduced ferredoxin (in chloroplasts) or NADPH (in roots). This step is essentially irreversible.
3. **Ammonium assimilation**: NH₄⁺ is toxic at high concentration and is rapidly incorporated via the **GS/GOGAT pathway**:
   - **Glutamine synthetase (GS)**: NH₄⁺ + glutamate + ATP → glutamine + ADP + Pi. Two isoforms exist: cytosolic GS2 in photorespiratory tissues and plastidic GS1 in roots and non-photosynthetic tissues.
   - **Glutamate synthase (GOGAT)**: glutamine + 2-oxoglutarate + reduced ferredoxin (or NADPH) → 2 glutamate. Two types: Fd-GOGAT (chloroplasts) and NADH-GOGAT (plastids/mitochondria).

The net reaction: 2-oxoglutarate + NH₄⁺ + NAD(P)H + ATP → 2 glutamate, producing the primary amino-group acceptor for synthesis of all other amino acids via transamination.

In roots receiving NH₄⁺ directly, assimilation follows the same pathway but with NADH-GOGAT predominating and carbon skeletons supplied by glycolysis and the TCA cycle.

## N transport and distribution

After assimilation, N moves through the plant in several forms:

- **Xylem transport**: nitrate, ammonium, and amino acids move upward with the transpiration stream to leaves, where assimilation occurs primarily (for nitrate).
- **Phloem transport**: glutamine, asparagine, and other amino acids move from leaves (sources) to sinks (roots, fruits, seeds). Glutamine and asparagine are the dominant transported forms because they have high N:C ratios and are nontoxic.
- **Remobilization**: during senescence, N is hydrolyzed from proteins (by proteases and autophagy), converted to glutamine/asparagine, and exported — a critical mechanism for N use efficiency in crops.

## Nitrogen and plant growth

Nitrogen status profoundly affects plant development:

- **Leaf growth**: N drives cell division and expansion; N deficiency reduces leaf area and number, producing small, pale plants.
- **Photosynthesis**: Rubisco (the CO₂-fixing enzyme) contains ~16% N by mass and accounts for up to 25–30% of leaf N; other photosynthetic proteins (light-harvesting complexes, cytochromes) are also N-rich. N availability directly limits photosynthetic capacity and thus carbon gain.
- **Root architecture**: N form and availability shape root morphology — nitrate promotes lateral root proliferation and root hair growth in N-rich patches; ammonium tends to inhibit lateral root formation.
- **Flowering and yield**: N timing affects reproductive development; adequate N during grain filling supports kernel number and protein content.

## Nitrogen deficiency and toxicity

**Nitrogen deficiency** is the most widespread nutrient disorder: generalized chlorosis starting on older leaves (N is phloem-mobile and remobilized), stunted growth, reduced branching, delayed flowering, and in severe cases premature senescence. In crops, N deficiency directly reduces yield potential.

**Nitrogen excess** (particularly as ammonium) causes toxicity: NH₄⁺ accumulation disrupts pH gradients, inhibits K⁺ uptake, and causes leaf burn. Nitrate itself is relatively nontoxic but can accumulate to high concentrations, posing health concerns when consumed.

## Nitrogen use efficiency

**Nitrogen use efficiency (NUE)** — grain yield per unit N available — is the central metric for crop N management. It has two components: **uptake efficiency** (fraction of soil N acquired) and **utilization efficiency** (yield per unit N in plant). Global cereal NUE is typically estimated at 30–50% of applied fertilizer N recovered in grain (estimates vary widely), with the remainder lost to leaching, denitrification, volatilization, and soil immobilization. Improving NUE through better genetics (root architecture, N remobilization, stay-green traits), precision fertilizer management, and nitrification inhibitors is a major goal of sustainable agriculture.

## Nitrogen assimilation energetics

Nitrogen assimilation is energetically expensive — a key reason N limits plant growth:

- **Nitrate reduction**: NO₃⁻ → NH₄⁺ requires 8 electrons per N atom (2 for NR, 6 for NiR) — comparable to the energy cost of CO₂ fixation.
- **NH₄⁺ assimilation**: GS/GOGAT requires 1 ATP + 2 NAD(P)H per NH₄⁺ incorporated.
- **Total cost**: ~12–16 ATP equivalents per N atom assimilated — roughly comparable to the cost of synthesizing the carbon skeletons.

This high energy cost explains why N limitation directly reduces photosynthetic capacity — the plant cannot afford to invest in N-rich photosynthetic proteins when N is scarce. It also explains why N-fertilized crops show dramatic yield responses: the energy investment in N assimilation pays off in increased photosynthesis.

## Nitrogen forms and plant preference

Most plants can use both nitrate and ammonium, but they differ in preference and tolerance. Nitrate is the preferred form for most crops — it is less toxic, more mobile in soil, and supports higher growth rates. Ammonium is preferred by some species (e.g., rice, some trees) but is toxic at high concentrations — it acidifies the rhizosphere, inhibits K⁺ uptake, and disrupts pH gradients. The ratio of nitrate to ammonium in fertilizer affects plant growth, soil pH, and nutrient uptake efficiency — a key consideration in fertilizer management.

## Nitrogen assimilation and photosynthesis coupling

Nitrogen assimilation is tightly coupled to photosynthesis: nitrate reduction in leaves uses photosynthetic reducing power (NADPH, ferredoxin); ammonium assimilation via GS/GOGAT consumes ATP and NADPH; and the carbon skeletons (2-oxoglutarate) come from the TCA cycle fed by photosynthate. This coupling means N availability directly limits photosynthetic capacity — N-deficient plants cannot maintain high Rubisco and light-harvesting protein levels, reducing photosynthesis. Conversely, high N availability supports high photosynthetic rates — explaining why N fertilization dramatically increases crop yields.

## Nitrogen and plant development

Nitrogen status profoundly affects plant development: N drives leaf growth (cell division and expansion), photosynthetic capacity (Rubisco is N-rich), and reproductive development (flowering, seed set). N deficiency reduces leaf area, photosynthetic rate, and yield; N excess can delay senescence and reduce nutrient remobilization. The timing of N availability is critical — N applied during vegetative growth promotes leaf area; N applied during reproductive growth promotes grain filling. Understanding N physiology is thus essential for optimizing fertilizer timing and for breeding N-efficient crops.

## Nitrogen fixation vs. fertilizer nitrogen

Biological N fixation and synthetic fertilizer represent two strategies for meeting plant N demand. Legumes use symbiotic N fixation — energetically expensive but sustainable; most other crops rely on fertilizer N — energetically cheap to produce but environmentally costly (leaching, denitrification, N₂O emissions). Understanding both is essential for sustainable agriculture — improving N fixation could reduce fertilizer dependence.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Marschner, H. (2012). *Mineral Nutrition of Higher Plants*, 3rd ed. Academic Press.
- Crawford, N.M. (1995). Nitrate: nutrients and signals in plant growth. *The Plant Cell* 7: 859–868.
- Krapp, A. et al. (2011). Nitrogen use efficiency, metabolic and developmental signals. *Journal of Experimental Botany* 62: 1435–1443.
- Ivanski, R. et al. (2019). Transporters in source–sink partitioning. *Trends in Plant Science* 24: 170–184.
- Mu, A. and Liu, T. (2019). Molecular mechanisms of nitrogen use efficiency. *Plant and Soil* 439: 1–18.
- Masclaux-Daubresse, C. et al. (2010). Nitrogen uptake, assimilation and remobilization in plants. *Annals of Botany* 105: 1141–1157.
