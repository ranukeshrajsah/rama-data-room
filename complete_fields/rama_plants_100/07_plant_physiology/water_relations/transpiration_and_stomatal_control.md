---
title: Transpiration and Stomatal Control of Water Loss
corpus_id: plants
domain: 07_plant_physiology
subdomain: water_relations
topic: transpiration_and_stomatal_control
document_type: mechanism
biological_scale: cellular — organismal
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/water_relations/transpiration_and_stomatal_control.md
---

**Transpiration** is the evaporation of water from the aerial surfaces of a plant — predominantly through stomata, with a minor fraction through the cuticle — and it is the dominant water flux of the plant body, typically exceeding total water uptake needs for growth by two orders of magnitude. Although transpiration is a cost of doing business in CO₂ uptake, it also drives the cohesion–tension ascent of sap through xylem and cools leaves. **Stomatal control** is the regulation of this water loss by guard cells, which open and close the stomatal pore to balance CO₂ acquisition against water conservation.

## The transpiration pathway: leaf interior to atmosphere

Water vapor moves from the moist interior of the leaf to the comparatively dry atmosphere through a series of resistances:

1. **Mesophyll cell surfaces**: water evaporates from the surfaces of mesophyll cells lining the substomatal cavity. The leaf's intercellular air space is nearly saturated with water vapor (~99–100% relative humidity at leaf temperature), maintained by continuous evaporation and restricted diffusion through the substomatal cavity.
2. **Substomatal cavity → stomatal pore**: water vapor diffuses through the pore bounded by guard cells. The diffusion rate depends on the vapor pressure gradient between the substomatal cavity and outside air, and on the pore's geometry — its area and its boundary-layer conductance.
3. **Boundary layer**: outside the pore, water vapor must diffuse through the laminar boundary layer of still air clinging to the leaf surface. This layer's thickness depends on wind speed and leaf position; it is often the largest single resistance to vapor transfer and is quantified as a **boundary layer conductance** (or resistance). Wind, leaf orientation, and leaf size all modulate it.
4. **Cuticular transpiration**: a small fraction of water vapor escapes directly through the cuticle and epidermal cell walls. Well-developed cuticles restrict this to roughly 1–5% of total transpiration; young leaves, and species in humid environments, have higher cuticular conductance.

The overall flux is commonly expressed as transpiration rate E (mol H₂O m⁻² s⁻¹ or mmol m⁻² s⁻¹), related to the vapor pressure deficit (VPD, the difference between saturation and actual vapor pressure of the air) and the total leaf conductance to water vapor.

### Vapor pressure deficit (VPD)

VPD is the driving force of transpiration: the steeper the difference in water vapor concentration between leaf interior (~saturated) and ambient air, the faster water evaporates. VPD increases with temperature and decreases with humidity, which is why hot, dry, windy conditions maximize transpiration. VPD is also a key environmental signal for stomatal responses.

### Transpiration rate and whole-plant water use

A single well-watered herbaceous leaf may transpire at rates of 5–15 mmol H₂O m⁻² s⁻¹ under moderate conditions, and a crop canopy can lose the equivalent of several millimeters of water per day — an entire soil's worth of stored water over a season. For context, transpiration typically accounts for more than 95% of water absorbed by roots; the remainder is incorporated into tissues, used in photosynthesis, or lost as guttation.

## Stomatal structure and the guard-cell mechanism

Stomata consist of a **pore** flanked by two specialized **guard cells** (in most species) and, often, subsidiary cells that assist movement. Guard cells are kidney-shaped (dicots) or dumbbell-shaped (grasses) and contain chloroplasts (unlike most epidermal cells), thick inner walls, and radial micellar arrays of cellulose microfibrils that bias swelling toward opening.

### Turgor-driven aperture changes

Stomatal opening and closing are driven by **guard-cell turgor**:

- **Opening**: solutes (chiefly K⁺ with counter-anions, and sugars) accumulate in guard-cell vacuoles, lowering Ψs; water enters by osmosis; the cells swell; because the outer wall is thinner than the inner wall and microfibrils constrain radial expansion, swelling bows the cells apart and the pore opens.
- **Closing**: solutes are extruded; water leaves; guard cells become flaccid; the pore closes.

The quantitative link between guard-cell solute content and aperture is described by the **guard-cell osmotic model**: measured apertures correlate closely with the calculated turgor pressure needed to deform the cell walls. The biochemical core is the accumulation of K⁺ (with Cl⁻ and malate²⁻ as counter-ions), regulated by plasma-membrane H⁺-ATPases and ion channels — covered in detail in the stomatal physiology literature and in the corpus document on `cell_signaling`.

### The solute economy of stomatal movements

Opening a stoma requires roughly 3–6 picomoles of K⁺ per guard cell pair (orders of magnitude vary by species). This K⁺ is taken up through inward-rectifying K⁺ channels (KAT1/KAT2 in *Arabidopsis*) powered by H⁺-ATPase-driven membrane hyperpolarization. Counter-anions are provided by Cl⁻ influx through anion channels or by **malate²⁻** synthesis via phosphoenolpyruvate carboxylase (PEPc) — the same enzyme central to C4 and CAM photosynthesis. Closing reverses the fluxes through outward-rectifying K⁺ channels and anion channels; abscisic acid (ABA) accelerates closure by triggering anion-channel activation and Ca²⁺-dependent signaling (see `abscisic_acid.md`).

Solutes for opening are supplied from the apoplast and from guard-cell starch and photosynthate; guard cells are semi-autonomous but depend on the surrounding tissue for photosynthetic carbon, water, and ions. Malate is produced by PEPc-mediated CO₂ fixation within the guard cell itself, linking stomatal function to photosynthetic biochemistry.

## Factors controlling stomatal aperture

Stomata respond to a suite of environmental and endogenous signals, often within minutes:

- **Light**: stomata open in the light (predominantly blue and red light) to supply CO₂ for photosynthesis. Blue light activates phototropins (phot1/phot2) in guard cells, triggering H⁺-ATPase activation, plasma-membrane hyperpolarization, K⁺ uptake, and opening — a pathway largely independent of photosynthesis. Red light acts through chloroplast signals (photosynthetic electron transport, redox state, CO₂ drawdown) and through photosynthesis-derived sugars.
- **CO₂**: low intercellular CO₂ (Ci) promotes opening; elevated CO₂ promotes partial closure. CO₂ sensing involves carbonic anhydrases and HT1 kinase signaling; the mechanism is still being resolved.
- **Humidity/VPD**: high VPD drives closure through a pathway involving ABA synthesis and release, and possibly direct membrane sensing of water loss. This is the dominant environmental constraint on water loss.
- **Temperature**: moderate warming can open stomata (via increased photosynthetic demand and altered enzyme kinetics); high temperature (>~30–35 °C) induces closure through heat-shock and ABA pathways and because VPD rises steeply.
- **Water status**: soil drying or leaf dehydration triggers ABA accumulation and stomatal closure — the primary defense against drought (see `drought_response_physiology.md`).
- **ABA and hormones**: ABA is the dominant closing hormone; auxin can promote opening at low concentrations but its role is complex; cytokinins and brassinosteroids modulate aperture in some contexts.
- **Pathogens and wounding**: PAMP-triggered immunity and wound signals induce closure to limit pathogen entry and water loss; the MAMP flagellin induces stomatal closure within minutes.

## Diurnal and dynamic behavior

Stomatal conductance (gs) follows a characteristic diurnal pattern: low at night, rising at dawn in response to light, peaking late morning, and declining in the afternoon as VPD and temperature climb and soil water depletes. Stomata are not simply reactive: they exhibit **anticipatory behavior**, opening before irradiance rises if the plant has experienced a predictable light/dark cycle (circadian regulation of guard-cell physiology is well documented). Midday depression of photosynthesis in many species results from stomatal closure under high VPD.

Stomatal movements are heterogeneous across the leaf surface — **patchy stomatal closure** under drought can preserve photosynthesis in open patches while reducing total water loss, and stomatal density varies with leaf position, light environment, and genotype (see `stomatal_development` in the anatomy corpus).

## Quantifying stomatal conductance

Stomatal conductance gs (mol H₂O m⁻² s⁻¹) is the inverse of stomatal resistance and is measured with **porometers** (diffusion or steady-state) or inferred from gas-exchange systems measuring H₂O and CO₂ fluxes. Typical maximum gs values range from ~0.1 to ~0.5 mol m⁻² s⁻¹ in C3 crop species, lower in succulents and conifers with sunken stomata. Because gs controls both CO₂ entry and H₂O exit, it is the central variable in models of plant gas exchange, drought response, and crop water productivity.

## Transpiration's benefits and costs

Transpiration is often framed purely as a water cost, but it provides essential services:

- **Bulk flow**: the evaporation-driven tension is the motive force of the cohesion–tension mechanism lifting water and dissolved nutrients to the shoot (see `xylem_water_transport.md`).
- **Cooling**: latent heat of vaporization cools leaves, preventing thermal damage; leaf temperatures can be several °C below air temperature in well-transpiring plants.
- **Nutrient delivery**: transpiration stream carries dissolved minerals from roots to shoots.
- **Turgor maintenance**: continuous water flux keeps xylem under tension and cells turgid.

The cost is water: for C3 plants, transpiration rates per unit CO₂ fixed are high because stomata must stay open to supply RuBisCO with CO₂. Water-use efficiency (WUE = CO₂ assimilated per water lost) is maximized by C4 and CAM plants, which concentrate CO₂ internally and can keep stomata more closed (see `water_use_efficiency.md` and the C4/CAM documents).

## Summary

Transpiration is the evaporation-driven water loss dominated by stomatal vapor diffusion down a steep leaf-to-air humidity gradient. Guard cells convert ion-flux and osmotic changes into aperture changes; opening is promoted by light (blue via phototropins, red via photosynthetic signals), low CO₂, and low VPD, while closure is driven by ABA, high VPD, heat, and drought. Stomatal conductance is the plant's master valve on both water loss and carbon gain, and its regulation — from single-channel biophysics to circadian anticipation — is among the most intensively studied problems in plant physiology.

## Stomatal responses to environmental cues

Stomatal aperture is regulated by multiple environmental signals:

- **Light**: blue light (via phototropins) and red light (via phytochrome) promote stomatal opening — the primary signal for daily opening.
- **CO₂**: low intercellular CO₂ promotes opening; high CO₂ promotes closure.
- **Humidity/VPD**: low humidity (high VPD) promotes closure — reduces transpiration.
- **Temperature**: high temperature promotes closure in most species.
- **ABA**: the primary drought signal — promotes closure.
- **Ozone and pollutants**: can induce stomatal closure as a defense response.
- **Nutrients**: N and P deficiency can affect stomatal conductance.

These signals are integrated by guard cells through multiple signaling pathways — the stomatal response is one of the best-characterized examples of signal integration in plants.

## Stomatal density and development

Stomatal density — the number of stomata per unit leaf area — is determined during leaf development and affects maximum stomatal conductance. Higher density increases maximum CO₂ uptake but also increases water loss potential. Stomatal density is regulated by light, CO₂, and genetic factors — plants grown under high CO₂ or low light typically have lower stomatal density. Understanding stomatal development is important for predicting plant responses to environmental change — rising atmospheric CO₂ may reduce stomatal density, affecting both photosynthesis and water use.

## Transpiration and whole-plant water relations

Transpiration is the primary driver of water movement through plants — it powers xylem transport, nutrient uptake, and leaf cooling. Stomatal regulation balances CO₂ uptake against water loss — the central trade-off of plant physiology. Understanding transpiration is essential for predicting plant water use and for managing irrigation.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Blaszczynski, T.J. et al. (2019). Understanding stomatal dynamics: from molecule to leaf-to-atmosphere models. *Plant Physiology* 181: 1564–1581.
- Hetherington, A.M. and Woodward, F.I. (2003). The role of stomata in sensing and driving environmental change. *Nature* 424: 901–908.
- Kollist, H. et al. (2014). Closing stomata in response to ABA. *Journal of Experimental Botany* 65: 1707–1720.
- Lawson, T. and Blatt, M.R. (2014). Guard cell photosynthesis. *Plant Physiology* 164: 35–45.
- Franks, P.J. and Farquhar, G.D. (2001). The mechanical diversity of stomata and its significance in gas-exchange responses. *Plant Physiology* 125: 1569–1580.
- Willmer, C. and Fricker, M. (1996). *Stomata*, 2nd ed. Chapman & Hall, London.
