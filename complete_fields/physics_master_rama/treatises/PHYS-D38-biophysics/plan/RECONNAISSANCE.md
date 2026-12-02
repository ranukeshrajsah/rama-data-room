---
title: "PHYS-D38 BIOPHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D38-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (9 installments planned)"
---
# PHYS-D38 BIOPHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D38-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (9 installments planned)

## 1. Discipline identity

Biophysics is the application of physical methods, models, and theory to biological systems at every scale from single molecules to whole organisms. It asks *how* physical principles — thermodynamics, electromagnetism, mechanics, statistical physics, information theory — organize and constrain living matter, and it uses physical measurement (single-molecule techniques, optical and mechanical probes, electrophysiology) to make biological mechanism quantitatively precise.

The defining intellectual move of the field is treating life as a physical process rather than a mysterious one: proteins are polymers with energy landscapes, membranes are elastic interfaces and capacitors, the cytoskeleton is an active gel, the brain is a dynamical network. Historical founding narrative: the question "what is life, physically?" — from Galvani's animal electricity through Schrödinger's *What Is Life?* (1944) to the molecular-biology revolution — makes biophysics the bridge between physics and molecular biology.

## 2. Scope

**In scope:**
- **Molecular biophysics:** protein structure, folding energy landscapes, molten globules, chaperones, aggregation/pathology, intrinsically disordered proteins; nucleic acid physics (DNA elasticity, supercoiling, persistence length, chromatin mechanics); single-molecule manipulation and measurement.
- **Membrane biophysics:** lipid bilayer phase behavior, Helfrich elasticity, membrane proteins, ion channels (gating, selectivity, single-channel currents), electrochemical gradients (Nernst, Goldman), cable theory and action-potential propagation, saltatory conduction, synaptic transmission (quantal release), gap junctions.
- **Cellular biomechanics:** cytoskeleton polymer mechanics (actin, microtubules, intermediate filaments), motor-protein kinetics and processivity, mechanotransduction, cell adhesion (integrins, focal adhesions, Bell model), cell motility (crawling, blebbing, flagellar hydrodynamics), cell division mechanics.
- **Tissue and organism biomechanics:** bone (Wolff's law, mechanostat), muscle (sliding-filament, Hill model, cross-bridge cycle), cardiovascular physics (Poiseuille flow, Murray's law, hemodynamics, pulsatile flow), respiratory mechanics, locomotion scaling (Froude/Strouhal), hydrostatics of soft animals, insect flight (Weis-Fogh), bird flight, fish swimming (Lighthill).
- **Neural biophysics:** neuron electrophysiology (membrane section above), network dynamics (Wilson–Cowan), neural coding (rate vs temporal), oscillations (gamma/theta), cortical criticality/avalanches, connectomics, brain energy budget (Attwell–Laughlin), sensory biophysics (phototransduction/rhodopsin, cochlear mechanics/Bekésy traveling wave, olfaction theories, mechanoreceptors, electro/magnetoreception), neuromorphic-physics intro (deep treatment → D24/D50).
- **Evolutionary biophysics:** fitness landscapes, adaptive dynamics, allometric scaling (Kleiber, West–Brown–Enquist fractal models), biomechanical constraints on evolution, aging physics (reliability theory/Kirkwood).

**Out of scope (deferred):**
- Quantum biology (tunneling enzymes, quantum coherence claims, avian magnetoreception quantum mechanisms) → **D20** only where established experimentally; D38 treats the physical phenomenology without quantum-theory development.
- Chemical reaction dynamics, transition-state chemistry fundamentals → **D39**; D38 uses kinetics phenomenologically.
- Medical/dosimetric applications of biophysics (radiation therapy, MRI physics, clinical instrumentation) → **D40**; D38 covers only the underlying biophysical mechanisms.
- Imaging/microscopy instrument engineering → **D44/D41**; D38 covers the physical measurement principles (optical tweezers, FRET, patch clamp, cryo-EM physics) at the level needed to interpret biological data.
- Molecular dynamics simulation methods, force fields, numerical algorithms → **D42**; D38 states what simulations predict, not how they are coded.
- Complex systems/networks general theory, critical phenomena formalism → **D50**; D38 covers biological criticality phenomenologically.
- Pure molecular structure/chemistry → **D19** (D38 owns the physics of structure, dynamics, mechanics).
- Biochemistry pathway mechanisms beyond physical description → biochemistry literature (cross-ref only).

## 3. Branch/subdiscipline map

1. Molecular biophysics of proteins and nucleic acids
2. Single-molecule biophysics and techniques
3. Membrane physics (lipids, bilayers, elasticity)
4. Membrane proteins and ion transport
5. Electrophysiology of excitable cells
6. Cellular and cytoskeletal mechanics
7. Tissue/organ/organism biomechanics
8. Neural dynamics, coding, and connectomics
9. Sensory biophysics
10. Evolutionary and systems biophysics
11. History of biophysics (17th–21st c.)
12. Foundations: thermodynamics of life, information theory of biological systems

## 4. Mathematical prerequisites

Algebra, calculus (ODEs and PDEs of the diffusion/reaction type), probability and statistics (stochastic kinetics, Markov chains), linear algebra (membrane matrices, network graphs), Fourier transforms (signals, power spectra), basic statistical mechanics and thermodynamics (free energy, chemical potential), elasticity theory basics (cross-ref D09), electromagnetism (Gauss's law, capacitors — cross-ref D11). D03 supplies: stochastic calculus, path integrals (free-energy perturbation), renormalization intro (scaling), information-theoretic tools. D07 supplies: ensemble theory, fluctuation theorems (Jarzynski/Crooks), Brownian motion.

## 5. Notation conventions (fixed for this treatise)

- Lengths in SI units; typical cell ~10–100 μm, protein ~nm, membrane ~4 nm thick.
- Concentrations: mol/m³ or μM as customary in biology; state both where ambiguity arises.
- Membrane potential V_m in volts (or mV); ion currents I in amperes or pA for single channels.
- Force: piconewtons (pN) is the natural unit for single-molecule experiments; stress σ in Pa/N/m².
- Dimensionless groups flagged at first use: Peclet number, Reynolds number, Froude number, Strouhal number, Debye length vs membrane thickness.
- Thermal energy k_BT at T = 310 K (37 °C) ≈ 4.28 pN·nm; at 298 K ≈ 4.11 pN·nm — state which when used.
- Greek letters per corpus convention; Einstein summation avoided unless declared.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D19 Molecular Physics | D38 owns physical dynamics/mechanics of biomolecules (folding landscapes, elasticity); electronic structure, spectroscopy fundamentals, chemical bonding → D19/D39. |
| D20 Quantum Mechanics | Quantum biology claims (enzyme tunneling, radical-pair magnetoreception) treated phenomenologically in D38; QM formalism → D20. |
| D07 Statistical Mechanics | Ensemble and fluctuation-theory foundations live in D07; D38 applies them (free-energy landscapes, Jarzynski equality) without re-deriving. |
| D08 Fluid Mechanics | Navier–Stokes, turbulence → D08; D38 owns low-Reynolds biological flows (creeping flow, swimming, hemodynamics) using D08 results as tools. |
| D09 Continuum Mechanics | General elasticity/plasticity → D09; D38 owns specialized biological constitutive models (Helfrich, viscoelastic cytoskeleton, soft-tissue hyperelasticity). |
| D10 Acoustics | General acoustics → D10; D38 owns biological sound production/detection physics (hearing, vocalization) at mechanism level. |
| D11/D12 Electromagnetism | Maxwell theory → D11/D12; D38 owns bioelectricity (membrane potentials, action potentials) using circuit/field tools. |
| D20/D25 Quantum | Established quantum effects in biology (photosynthetic energy transfer — note it is contested/classical-dominated, radical pairs) → D38 phenomenology + cross-ref D20/D25 for interpretation. |
| D39 Chemical Physics | Reaction dynamics, transition state theory fundamentals → D39; D38 owns enzyme kinetics *application* and conformational dynamics. |
| D40 Medical Physics | Clinical instrumentation, dosimetry, MRI → D40; D38 owns the biophysical mechanisms (e.g., NMR relaxation origins in tissue) at Level A/B. |
| D41/D44 Experimental/AMO | Generic experimental method → D41; laser/microscopy instrumentation physics → D44; D38 owns the *biophysical* measurement principles. |
| D42 Computational Physics | Simulation algorithms/MD force fields → D42; D38 owns what biophysical models predict and how they are interpreted. |
| D49/D50 | Chaos/complexity formalism → D49/D50; biological criticality and active matter in D38 at phenomenological level with cross-refs. |
| D24 Quantum Information | Neuromorphic/quantum-computing applications of biophysics → D24; D38 covers the biophysical substrate. |

## 7. Key figures and their canonical contributions (verified)

- **Galvani** (1791): animal electricity, frog-leg experiments — founding observation of bioelectricity.
- **Volta** (1790s–1800): voltaic pile; argued contact electricity vs Galvani — first great biophysics controversy.
- **Helmholtz** (1850/1874): measured nerve conduction velocity (~27 m/s in frog sciatic nerve) — killed "instantaneous" nerve theories.
- **Du Bois-Reymond, Bernstein** (1848–1902): action currents; Bernstein's membrane theory (1902) — selective K⁺ permeability.
- **Overton, Adrian, Cole** (1900s–1930s): membrane capacitance, impedance, all-or-none response.
- **Hodgkin & Huxley** (1952): quantitative squid-axon model — Nobel 1963 (with Eccles). Cable equation → action potential.
- **Katz** (1950s–60s): quantal synaptic release; Nobel 1970 (with Eccles, von Euler).
- **Neher & Sakmann** (1976): patch clamp; Nobel 1991 (with Erwin Neher).
- **Perutz, Kendrew** (1960): first protein structures (myoglobin/hemoglobin) — Nobel 1962 with John Kendrew (shared with Crick/Watson/Franklin/Wilkins chemistry side).
- **Anfinsen** (1957–73): thermodynamic hypothesis of protein folding — Nobel 1972.
- **Levinthal** (1969): folding paradox; **Dill/Wolynes/Onuchic** (1990s): energy-landscape/funnel theory.
- **Evans & Rawicz** (1977): membrane micropipette aspiration; **Helfrich** (1973): bending elasticity.
- **Hille** (1970s–): ion channel selectivity and gating theory.
- **Svoboda & Block** (1994): optical-trap force measurements on kinesin.
- **Ashkin** (1986/1997): optical tweezers — Nobel 2018.
- **Moerner, Orrit, Zewail** (single-molecule): single-molecule detection, fluorescence spectroscopy, femtochemistry — Nobel 2014 (Moerner, Hell, Betzig).
- **Betzig, Hell** (2006/1994): super-resolution microscopy — shared 2014 Nobel.
- **Dubochet, Frank, Henderson** (2015–17): cryo-EM revolution — Nobel 2017.
- **O'Keefe & Dostrovsky** (1971): place cells — Nobel 2014 (with May-Britt & Edvard Moser).
- **Hafting, Fyhn, Molden, Moser, Moser** (2005): grid cells.
- **Deisseroth/Boyden** (2005+): optogenetics — control of neurons by light.
- **Beggs & Plenz** (2003): neuronal avalanches/criticality.
- **Berg & Purcell** (1970): physical limits of chemoreception.
- **Bell** (1978): cell adhesion bond kinetics.
- **Howard** (mechanics of motor proteins), **Boal** (cell mechanics), **Bialek** (biophysics principles), **Phillips et al.** (Physical Biology of the Cell) — canonical modern texts.
- **Kleiber** (1932), **West–Brown–Enquist** (1997): metabolic scaling.
- **Murray** (1926): minimum-work vascular scaling; **Lighthill** (1975): biofluiddynamics; **Alexander** (1975+): animal locomotion mechanics; **Weis-Fogh** (1973): insect flight aerodynamics; **Bekésy** (1960s): cochlear traveling wave; **Hodgkin–Huxley → cable theory** via Hodgkin–Rushton (1937) and Rall (1962).

## 8. Landmark experiments/evidence

- Galvani's frog-leg experiments (1780s–1791) and the Galvani–Volta controversy.
- Helmholtz's nerve-velocity measurement (1850).
- Bernstein's membrane-potential inference (1902).
- Cole & Curtis impedance measurements; Hodgkin–Huxley voltage-clamp squid axon (1952).
- Katz's miniature end-plate potentials → quantal release (1950s).
- Neher & Sakmann single-channel recordings (1976, Nobel 1991).
- Perutz/Kendrew X-ray crystallography (myoglobin 1960, hemoglobin 1962).
- Anfinsen's RNase A denaturation–renaturation (1957–58).
- Ashkin optical trapping of dielectric particles (1986); single-molecule stretching (1990s).
- Svoboda–Block single-kinesin force–velocity (1994).
- FRET single-molecule spectroscopy (1990s; Moerner & Orrit).
- Optical tweezers DNA stretching (Bustamante 1994; Strick 1996; Smith lab magnetic tweezers).
- AFM single-molecule force spectroscopy (Rief, Evans labs, 1990s).
- Super-resolution: STED (Hell 1994/2000), PALM/STORM (Zhuang, Betzig, Moerner labs 2006).
- Cryo-EM: Henderson's bacteriorhodopsin (1990), Dubochet vitrification (1987), direct-electron detectors + RELION (2013+).
- O'Keefe place cells (1971), Moser grid cells (2005), connectomics (serial EM, e.g., Drosophila hemibrain 2020).
- Bekésy cochlear traveling-wave measurements (1960s Nobel 1961).
- Hill muscle-force measurements (1938); Huxley–Hanson sliding-filament EM (1954).
- Murray's-law vascular casting studies; Froude/Strouhal scaling experiments.

## 9. Research literature (primary anchors)

Tier-1 primary: Galvani 1791; Helmholtz 1850/1874; Bernstein 1902; Hodgkin & Rushton 1937; Hodgkin & Huxley 1952; Katz 1966; Hille; Perutz 1960; Kendrew 1960; Anfinsen 1957/1961; Levinthal 1969; Helfrich 1973; Evans & Rawicz 1977; Neher & Sakmann 1976; Svoboda & Block 1994; Bustamante 1994; Strick 1996; Ashkin 1986/1997; Moerner & Orrit 1999; Betzig 2006; Hell 1994; Dubochet/Frank/Henderson (cryo-EM papers 1987–2015); O'Keefe & Dostrovsky 1971; Hafting 2005; Deisseroth 2011; Bell 1978; Berg & Purcell 1970; Jarzynski 1997; Crooks 1999.
Tier-2 texts (verified real): Bialek *Biophysics: Searching for Principles* (2012); Phillips, Kondev, Theriot, Garcia *Physical Biology of the Cell* 2nd ed. (2012); Nelson *Biological Physics* 2nd ed. (2020); Boal *Mechanics of the Cell* (2001); Howard *Mechanics of Motor Proteins and the Cytoskeleton* (2001); Alberts et al. *Molecular Biology of the Cell* 6th ed. (2015); Purves et al. *Neuroscience* 5th ed. (2011); Hille *Ionic Channels of Excitable Membranes* 3rd ed. (2001); Jack, Noble, Tsien *Electric Current Flow in Excitable Cells* (1975); Kuffler, Nicholls, Martin *From Neuron to Brain* 5th ed. (2008); Berg *Random Walks in Biology* 3rd ed. (1993); Creighton *Proteins: Structures and Molecular Properties* 2nd ed. (1993); Fersht *Structure and Mechanism in Protein Science* (1999); Dobson reviews (2003); Dill *Annual Review* 2006; Onuchic et al. Annu. Rev. Phys. Chem. 1995; Schliwa *Molecular Motors* (2003); Spudich *Molecular Motors* (2011); McMahon & Bone "Cytoskeleton" Cold Spring Harb. Perspect. Biol. 2015; Fletcher & Mullins Nature 2010; Denny & Yount *Mechanobiology of Cells and Tissues* (2014); Fung *Biomechanics* (1997); Alexander *Dynamic Behaviors in Vertebrates* (1995); Schmidt-Nielsen *Scaling* (1984); Kleiber 1932; West, Brown, Enquist Science 1997; Murray PNAS 1926; Lighthill *Mathematical Biofluiddynamics* (1975); Weis-Fogh J. Exp. Biol. 1973; Attwell & Laughlin JCBFM 2001; Wilson & Cowan Biophys. J. 1972; Buzsáki *Rhythms of the Brain* (2006); Beggs & Plenz J. Neurosci. 2003; Sporns et al. PLoS Comput. Biol. 2005; Ramaswamy Annu. Rev. 2010; Vicsek & Zafeiris Phys. Rep. 2012; Marchetti et al. Rev. Mod. Phys. 2013; Vologodskii *Biophysics of DNA* (2006); de Gennes *Scaling Concepts in Polymer Physics* (1979); Safran *Statistical Thermodynamics of Surfaces* (1994); Jarzynski PRL 1997; Crooks PRE 1999; Alder? no.
Tier-3: NobelPrize.org official records; Protein Data Bank; CODATA; UniProt; Allen Cell Explorer/Cellxgene (methods only).

## 10. Known pitfalls to avoid

- Do not present "water is anomalous" claims or popular-science metaphors as physics; every biophysical claim needs physical units and a Level tag.
- Distinguish well-established results (HH model, patch clamp, single-molecule force spectroscopy) from contested frontier claims (quantum coherence in photosynthesis, quantum magnetoreception, "protein second genetic code" speculations).
- The energy-landscape/funnel model is a framework, not a solved theory — Levinthal's paradox is resolved conceptually but folding remains an active research problem; do not overclaim.
- Membrane biophysics: distinguish between bilayer bending elasticity (Helfrich), area/density elasticity, and protein-mediated mechanics; conflating them is the most common error.
- Neural biophysics: rate coding vs temporal coding is an unresolved debate, not settled fact; criticality is a hypothesis, not established law.
- Do not treat evolutionary claims teleologically; fitness landscapes are mathematical constructs with specific assumptions.
- "Free energy" in biology ≠ ATP; distinguish thermodynamic free energy from metabolic energy currency.
- Historical misattribution risks: Galvani–Volta priority; the patch clamp's two authors; optogenetics multiple independent contributions (Boyden, Deisseroth, Zemelman/Zhang); cryo-EM long prehistory (already 1980s–90s) before 2017 Nobel.
- Units chaos: pN, nm, pA, mV, μM must be defined consistently; mixing kJ/mol with pN·nm conversions is a common error (1 pN·nm = 0.602 kJ/mol — state when used).

## 11. Completion criteria for this treatise

All 15 parts developed; 75,000 words; ≥300 leaf topics in hierarchical tree; ~50-entry verified bibliography; audit file `audit/PHYS-D38_AUDIT.md` signed off before COMPLETE status.
