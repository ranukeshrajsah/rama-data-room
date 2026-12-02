---
title: "Light Reactions of Photosynthesis: Electron Transport and Photophosphorylation"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/07_plant_physiology/photosynthesis/light_reactions_and_photophosphorylation.md
document_type: document
last_reviewed: 2026-11-30
domain: 07_plant_physiology
subdomain: photosynthesis
topic: light_reactions
biological_scale: "molecular — cellular"
evidence_type: consensus
confidence: high
sources: see References section
---

**Light reactions** (also called the light-dependent reactions or photophosphorylation) are the photosynthetic processes that convert photon energy into chemical energy in the form of ATP and NADPH, using water as the electron donor and producing O₂ as a byproduct. They occur in the thylakoid membranes of chloroplasts and involve two photosystems (II and I), an electron transport chain, and an ATP synthase complex. The products — ATP and NADPH — are exported to the stroma where they power the Calvin–Benson cycle (see `calvin_benson_cycle.md`).

## Photosynthetic pigments and light harvesting

### Pigment composition

Chloroplasts contain several classes of pigments:

- **Chlorophyll a**: the primary photosynthetic pigment, present in both reaction centers (P680, P700) and antenna complexes. It absorbs strongly in the blue (~430 nm) and red (~660 nm) regions and fluoresces red. All oxygenic photosynthesis depends on chlorophyll a.
- **Chlorophyll b**: an accessory pigment in green plants and green algae that absorbs blue-green light (~450 nm) and red (~640 nm), extending the absorption spectrum. It transfers energy to chlorophyll a. Found in light-harvesting complexes (LHCII) but not in reaction centers.
- **Carotenoids**: orange-yellow pigments (β-carotene, lutein, violaxanthin, neoxanthin) that absorb blue-green light and transfer energy to chlorophyll. They also serve as **photoprotective antioxidants** — quenching triplet chlorophyll and scavenging singlet oxygen. Carotenoids are essential for photoprotection (see `photosynthetic_regulation_and_efficiency.md`).
- **Phycobilins** (in cyanobacteria and red algae): water-soluble chromophores covalently attached to phycobiliproteins in phycobilisomes — not present in green plants but relevant to the evolution of photosynthesis.

### Light-harvesting complexes (LHCs)

Most chlorophyll is not in reaction centers but in **light-harvesting antenna complexes** — pigment–protein assemblies that absorb photons and transfer excitation energy to reaction centers by resonance energy transfer. In green plants:

- **LHCII**: the major antenna complex, associated with PSII; contains chlorophyll a, chlorophyll b, and carotenoids. It is mobile and can transfer energy to either PSII or PSI (state transitions — see `photosynthetic_regulation_and_efficiency.md`).
- **LHCI**: antenna complexes associated with PSI.

The antenna size varies with light environment: shade-adapted plants have larger antennas (more LHC per reaction center) to capture scarce light; sun-adapted plants have smaller antennas to avoid excess energy absorption.

## Photosystem II and the oxygen-evolving complex

Photosystem II (PSII) is the protein complex that initiates the light reactions by extracting electrons from water:

### Structure

PSII is a dimeric protein complex in the thylakoid membrane containing:

- **Reaction center**: P680 (a pair of chlorophyll a molecules) that undergoes charge separation.
- **Antenna complexes**: LHCII and CP43/CP47 inner antenna proteins.
- **Electron transport chain**: pheophytin (primary electron acceptor), plastoquinone (QA, QB), cytochrome b₆f complex.
- **Oxygen-evolving complex (OEC)**: a Mn₄CaO₅ cluster on the lumenal side that catalyzes water oxidation.

### Photochemistry

When a photon is absorbed by an antenna chlorophyll, the excitation energy migrates to P680, exciting an electron to a higher energy state. P680* transfers the electron to pheophytin (the primary acceptor), creating P680⁺ (a strong oxidant, E°' ≈ +1.2 V) and reduced pheophytin. P680⁺ is re-reduced by electrons extracted from water via the OEC.

### Water oxidation and O₂ evolution

The OEC cycles through five oxidation states (S₀ to S₄) in the **Kok cycle**, accumulating four oxidizing equivalents before releasing O₂:

2H₂O → O₂ + 4H⁺ + 4e⁻

The chemistry involves sequential oxidation of Mn and Ca ions in the Mn₄CaO₅ cluster, with Tyr-Z (a tyrosine residue) mediating electron transfer from water to P680⁺. Water oxidation releases protons into the thylakoid lumen (contributing to the proton gradient) and electrons that replace those lost by P680.

This reaction is the source of virtually all atmospheric O₂ — approximately 100 billion tonnes of carbon fixed annually by photosynthesis produce a comparable amount of O₂ (estimates vary).

## Electron transport between PSII and PSI

Electrons from PSII flow through the thylakoid electron transport chain to PSI:

1. **Plastoquinone (PQ)**: QB transfers electrons to plastoquinone, which diffuses through the membrane as PQH₂ (reduced form), carrying both electrons and protons.
2. **Cytochrome b₆f complex**: PQH₂ is oxidized at the Qo site, releasing protons into the lumen and transferring electrons through the complex (via cytochrome f and Rieske Fe-S protein) to plastocyanin (PC), a copper-containing protein that carries electrons through the lumen to PSI. The Q cycle at cytochrome b₆f pumps additional protons across the membrane.
3. **Plastocyanin**: diffuses in the lumen to PSI, where it reduces P700⁺.

This electron transport chain is analogous to the mitochondrial respiratory chain but operates in the thylakoid membrane and terminates at NADP⁺ rather than O₂.

## Photosystem I and NADPH formation

Photosystem I (PSI) is the second photosystem, using the energy of a second photon to boost electrons to a potential sufficient to reduce NADP⁺:

### Structure and photochemistry

- **Reaction center**: P700 (a pair of chlorophyll a molecules, E°' ≈ +0.4 V when excited).
- **Antenna**: LHCI complexes.
- **Electron acceptors**: A₀ (chlorophyll a), A₁ (phylloquinone/vitamin K₁), Fe-S clusters (Fₓ, Fₐ, Fᵦ).

A photon absorbed by PSI's antenna excites P700 to P700*, which transfers an electron to A₀ → A₁ → Fe-S clusters → ferredoxin (Fd), a soluble iron-sulfur protein in the stroma. The electron is then transferred to NADP⁺ by **ferredoxin-NADP⁺ reductase (FNR)**, producing NADPH:

2Fd(red) + NADP⁺ + H⁺ → 2Fd(ox) + NADPH

P700⁺ is re-reduced by electrons from plastocyanin, completing the electron transport chain from water to NADP⁺.

### The Z-scheme

The combined action of PSII and PSI, with electron transport between them, is called the **Z-scheme** (because the redox potentials of the carriers, plotted against the membrane, form a "Z" shape). The two photosystems work in series: PSII extracts electrons from water at +0.82 V (E°' of O₂/H₂O) and boosts them to ~0 V (plastiquinone); PSI then boosts them to −0.32 V (Fd) and −0.32 V (NADP⁺/NADPH). Each electron requires **two photons** — one at each photosystem — to reach NADPH.

## Proton gradient and photophosphorylation

The electron transport chain generates a proton motive force across the thylakoid membrane:

- **Proton pumping at PSII**: water oxidation releases 4H⁺ into the lumen per O₂ evolved.
- **PQ/Q cycle at cytochrome b₆f**: PQH₂ oxidation releases protons into the lumen; the Q cycle amplifies this.
- **NADPH formation**: FNR consumes protons from the stroma (lowering stromal pH and increasing the gradient).

The result is a proton gradient (ΔpH ~3 units, lumen pH ~5 vs stroma ~8) plus an electrical potential component (Δψ ~50–100 mV). Protons flow back to the stroma through **ATP synthase (CF₀CF₁)**, driving ATP synthesis — **photophosphorylation**.

### ATP synthase structure

The chloroplast ATP synthase (CF₀CF₁) is analogous to the mitochondrial F₀F₁:

- **CF₀**: membrane-embedded proton channel.
- **CF₁**: catalytic head (α₃β₃γδε subunits) in the stroma.
- Protons flowing through CF₀ rotate the γ subunit, driving conformational changes in α₃β₃ that catalyze ADP + Pi → ATP.

### Linear versus cyclic electron flow

Two modes of electron transport exist:

- **Linear electron flow (LEF)**: electrons flow from water through PSII → cytochrome b₆f → PSI → NADP⁺, producing ATP, NADPH, and O₂ in approximately 1.3–1.5 ATP per NADPH (the exact ratio depends on proton stoichiometry and is somewhat debated). This is the dominant mode in saturating light.
- **Cyclic electron flow (CEF)**: electrons from PSI's Fe-S clusters return to cytochrome b₆f via plastoquinone instead of reducing NADP⁺, cycling back to PSI. This pumps additional protons without producing NADPH or O₂, generating extra ATP — important for balancing the ATP:NADPH ratio and for photoprotection under stress.

## Quantum efficiency and energy conversion

The theoretical maximum quantum efficiency of oxygenic photosynthesis is ~8–10 photons per CO₂ fixed (in practice ~10–12 for C3 plants under field conditions). Energy conversion efficiency — the fraction of incident solar energy stored as chemical energy — is typically 1–5% for C3 crops under field conditions (canopy-level, including reflection and respiration losses), higher for C4 under hot conditions and for CAM at night. These efficiencies are central to bioenergy and crop productivity calculations.

## Regulation of light reactions

Light reactions are regulated to match carbon fixation capacity:

- **State transitions**: LHCII mobile between PSII and PSI to balance excitation.
- **Non-photochemical quenching (NPQ)**: excess energy dissipated as heat via xanthophyll cycle and PsbS protein.
- **Photoinhibition**: damage to PSII under excess light; repaired by D1 protein turnover.
- **Feedback from carbon metabolism**: high ATP/NADPH relative to Calvin cycle demand slows electron transport via thylakoid lumen acidification and redox regulation of cytochrome b₆f.

## Quantum efficiency and energy losses

The light reactions convert photon energy to chemical energy with specific efficiency constraints: each photon absorbed by an antenna transfers its energy to a reaction center with ~95% efficiency, but only a fraction of absorbed photons drive productive photochemistry — the rest is lost as fluorescence, heat, or drives cyclic electron flow. The overall quantum yield of oxygenic photosynthesis is theoretically ~0.125 mol CO₂ per mol photons absorbed (8 photons per CO₂ in the Z-scheme with 2 photons per electron × 4 electrons), but realized values are lower due to losses at each step. Understanding these losses is essential for engineering improved photosynthetic efficiency — even small improvements in quantum yield translate to significant yield gains in crops.

## Cyclic electron flow and ATP/NADPH balancing

Cyclic electron flow (CEF) — electrons cycling from PSI back to cytochrome b₆f instead of reducing NADP⁺ — is essential for balancing the ATP:NADPH ratio. The Calvin cycle requires ~1.5 ATP per NADPH, but linear electron flow produces them in a ratio closer to 1:1. CEF generates additional ATP without NADPH, adjusting the ratio to meet Calvin cycle demands. CEF is also important for photoprotection — it acidifies the lumen, activating NPQ and protecting against excess light. Understanding CEF is essential for engineering improved photosynthetic efficiency — the balance between linear and cyclic electron flow determines how efficiently light energy is converted to the ATP and NADPH that power carbon fixation.

## Light reactions and photoprotection

The light reactions are the primary site of photodamage — excess light generates ROS that damage PSII, PSI, and surrounding membranes. Photoprotection mechanisms — NPQ (non-photochemical quenching), xanthophyll cycle, antioxidant systems — are essential for surviving high light. Understanding photoprotection is important for breeding light-tolerant crops and for predicting plant responses to high-light stress in natural environments.

## References

- Taiz, L., Zeiger, E., Møller, I.M., and Murphy, A. (2018). *Plant Physiology and Development*, 6th ed. Sinauer Associates.
- Blankenship, R.E. (2014). *Molecular Mechanisms of Photosynthesis*, 2nd ed. Wiley-Blackwell.
- Ke, B. (2006). *Photosynthesis: Photobiochemistry and Photobiophysics*. Science Press.
- Rutherford, A.W. and Boussac, A. (2004). Water photolysis in biology. *Chemical Reviews* 104: 1233–1261.
- Kramer, D.M. et al. (2004). Regulation of photosynthesis. In *Discoveries in Plant Biology*. World Scientific.
- Allen, J.F. (2003). Cyclic, pseudocyclic and noncyclic photophosphorylation. *Trends in Plant Science* 8: 15–19.
- Govindjee and van Rensen, J.J.S. (1993). The oxygen evolving complex. In *The Photosynthetic Reaction Center*. Academic Press.
