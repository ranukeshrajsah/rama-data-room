---
title: "D040 — Energy Chemistry and Electrochemical Materials"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D040_energy_electrochemical_materials.md
document_type: document
last_reviewed: 2026-11-24
---
# D040 — Energy Chemistry and Electrochemical Materials
- Domain ID: D040
- Department: VIII — Industrial and Materials Chemistry
- Version: 0.1
- Created: 2026-11-24
- Authoring agent: H
- Status: draft
- Cross-references: D028 (electrochemistry), D038 (materials), D015 (solid-state), D037 (polymers), D049 (green chemistry), D071/D073/D074 (Dept XV)

## 1. Definition and Scope

Energy chemistry is the application of chemical thermodynamics, kinetics
and materials science to energy conversion, storage and carrier systems.
The central discipline is **electrochemistry applied to energy devices**:
batteries, fuel cells, electrolyzers, supercapacitors and thermoelectrics.
This treatise covers the chemistry of electrochemical energy materials —
electrode materials, electrolytes, separators, catalysts — with Li-ion
batteries as the detailed worked example, plus an overview of other
systems (lead-acid, NiMH, Na-ion, flow batteries, solid-state batteries,
fuel cells, electrolyzers, supercapacitors).

## 2. Historical Development

Primary batteries: Volta pile (1800); Daniell cell (1836); Leclanché
dry cell (1866 — ancestor of zinc–carbon). Rechargeable: Planté lead-acid
(1859); nickel–cadmium (1899); nickel–metal hydride (1980s); lithium
metal (Li–MoS2, Exxon, 1970s; Li–TiS2, Whittingham 1976). The modern
era began with Goodenough's layered LiCoO2 cathode (1980) and Yazami's
petroleum-coke Li-intercalation anode (1980) — Sony commercialized the
Li-ion battery in 1991. Subsequent cathode evolution: LMO (spinels),
NMC/NCA (layered nickel-rich), LFP (polyanion). Anodes: graphite
commercialized 1990s, now Si/graphite blends. Electrolyte: LiPF6 in
carbonate solvents; solid electrolytes (LLZO, sulfides) for
solid-state batteries emerging.

Fuel cells: Grove's demonstration (1839); Bacon alkaline (1959–1965,
Apollo); PEMFC for spacecraft; DMFC. Electrolysis: industrial
chlor-alkali (D036), water electrolysis (alkaline/PEM/SOEC) for
hydrogen. Supercapacitors: electric double-layer capacitors (1950s–70s).

## 3. Mathematical Framework

- **Nernst equation**: E = E° − (RT/nF) ln Q — cell voltage dependence
  on concentrations/activities.
- **Gibbs free energy**: ΔG = −nFE — voltage ↔ energy conversion.
- **Capacity**: specific capacity C_s = nF/M (mAh·g⁻¹); areal
  capacity mAh·cm⁻²; volumetric Wh·L⁻¹.
- **Energy and power density**: E = V·Q; P = V·I; Ragone plot.
- **C-rate**: current normalized to capacity; 1C = full discharge in 1 h.
- **Faraday's law**: m = MIt/(nF) — mass deposited/consumed.
- **Diffusion**: Fick's laws; solid-state diffusion in electrodes
  governs rate capability; t+ (transference number) for electrolytes.
- **SEI**: solid electrolyte interphase formation — consumes Li,
  stabilizes anode, determines efficiency/lifetime.

## 4. Physics of Electrochemical Devices

- **Intercalation**: reversible insertion of Li+ into layered/ spinel/
  olivine host lattices with charge compensation by transition-metal
  redox (Co4+/Co3+, Ni4+/Ni3+, Fe3+/Fe2+).
- **Phase transformations**: order–disorder, two-phase coexistence
  (lever rule), solid-solution vs. two-phase reaction pathways —
  affects voltage profile (sloping vs. plateau).
- **Solid-state diffusion**: vacancy/interstitial mechanisms;
  activation energies ~0.3–1.0 eV for Li in oxides (unverified,
  material-dependent).
- **Interface kinetics**: charge-transfer resistance (Butler–Volmer),
  double-layer capacitance, SEI ion transport.
- **Electrolyte transport**: Li+ solvated in carbonate solvents;
  conductivity σ ~0.5–10 mS·cm⁻¹ typical liquid electrolytes; t+ ~0.3.

## 5. Atomic and Molecular Basis

- **Cathode hosts**: layered LiMO2 (M = Co, Ni, Mn; O3 structure,
  R-3m), spinel LiMn2O4 (Fd-3m), olivine LiFePO4 (Pnma).
- **Anode hosts**: graphite (stage compounds LiC6, LiC12... LiC2),
  Si (Li15Si4, Li22Si5 phases, ~300% volume expansion), LTO Li4Ti5O12
  (zero-strain).
- **Electrolyte**: LiPF6 dissociated in EC/DMC/DEC carbonate blends;
  additives (VC, FEC, LiBOB) form functional SEI.
- **Separator**: polyolefin microporous membrane (PE/PP, ~25 µm),
  ceramic-coated for thermal stability; ionically insulating.
- **Current collectors**: Cu (anode), Al (cathode) foils.

## 6. Structure and Classification

**Battery types**:
- Primary (non-rechargeable): Zn–MnO2, Li–SOCl2, Li–MnO2.
- Secondary (rechargeable): lead-acid, NiCd, NiMH, Li-ion variants
  (LCO, NMC, NCA, LFP, LMO), Na-ion, Li–S, Li–air, flow batteries
  (vanadium redox), solid-state.

**Fuel cells**: PEMFC (H2/air, Nafion), SOFC (oxide, high T), MCFC,
PAFC, DMFC, AEMFC.

**Electrolyzers**: alkaline, PEM, SOEC — reverse of fuel cells.

**Supercapacitors**: EDLC (carbon), pseudocapacitive (RuO2, MnO2,
conducting polymers), hybrid.

## 7. Fundamental Laws

- Thermodynamic limit: cell voltage = difference of electrode
  potentials; practical voltage lower due to overpotentials
  (activation η_a, concentration η_c, ohmic η_ohm = IR).
- Energy conservation: Coulombic efficiency (~99.5%+) vs energy
  efficiency (~90–95%) — voltage hysteresis reduces energy efficiency.
- Capacity fade mechanisms: SEI growth, active material loss,
  lithium plating, cathode dissolution, transition-metal dissolution,
  particle cracking.

## 8. Thermochemistry of Li-ion Systems

Representative values (vs. Li/Li+ unless noted; conditions vary —
mark (unverified) where approximate):

| Material | Role | Voltage (V) | Capacity (mAh·g⁻¹) | Notes |
|---|---|---|---|---|
| LiCoO2 | Cathode | ~3.9 | ~140–155 | Layered, stable, expensive |
| LiNi0.8Mn0.1Co0.1O2 | Cathode | ~3.8 | ~200+ | Ni-rich, high capacity |
| LiMn2O4 | Cathode | ~4.1 | ~120 | Spinel, Mn dissolution |
| LiFePO4 | Cathode | ~3.45 (plateau) | ~170 | Olivine, safe, lower V |
| Graphite | Anode | ~0.1–0.2 | ~372 (LiC6) | Staged intercalation |
| Si/C composite | Anode | ~0.3–0.4 avg | ~1000–3500 | High capacity, expansion |
| Li4Ti5O12 | Anode | ~1.55 | ~175 | Zero-strain, safe |

Full cell: LiCoO2/graphite nominal 3.7 V; practical energy density
commercial cells ~250–300 Wh·kg⁻¹ (cell level, varies).

## 9. Reactions and Mechanisms

### 9.1 Li-ion battery operation

Discharge: Li+ deintercalates from anode (graphite → LiC6 → C6 + Li+ + e−),
migrates through electrolyte/separator, intercalates into cathode
(Li1−xMO2 + xLi+ + xe− → LixMO2); electrons flow through external circuit.
Charge reverses. Overall: no net chemical change — "rocking chair"
battery (intercalation chemistry only).

**Cathode redox** (LCO example): LiCoO2 ⇌ Li1−xCoO2 + xLi+ + xe−;
Co oxidized Co3+→Co4+ on charge. Voltage set by Li+ chemical potential
difference between electrodes.

**Anode**: graphite staging — Li+ intercalate between graphene layers
forming LiC6 (fully lithiated, stage 1) through intermediate stages;
volume change ~10%. SEI formed during first charge: electrolyte
reduction on graphite surface → Li2CO3, LiF, ROCO2Li, polymeric layers;
consumes ~5–10% of initial capacity (irreversible loss).

**Electrolyte stability window**: carbonate electrolytes stable ~1.0–4.3 V
vs Li+/Li; cathode at >4.3 V oxidizes electrolyte → HF formation,
transition-metal dissolution (Mn especially), impedance growth; anode
<1.0 V reduces electrolyte → SEI.

### 9.2 Solid-state batteries

Replace liquid electrolyte + separator with solid electrolyte
(oxide: LLZO Li7La3Zr2O12 garnet; sulfide: Li10GeP2S12, Li6PS5Cl;
polymer: PEO-based). Advantages: safety (no flammable liquid),
thinner cells, lithium metal anode compatibility. Challenges: interfacial
contact/resistance, dendrite suppression, processing cost.
Reactions: same intercalation at electrodes; Li+ transport through
solid lattice (or polymer segmental motion).

### 9.3 Other electrochemical energy systems

**Lead-acid**: Pb + PbO2 + 2H2SO4 ⇌ 2PbSO4 + 2H2O (discharge direction
as written; charge reverses). ~2 V/cell, flooded/VRLA/AGM variants.

**NiMH**: MH + NiOOH + H2O ⇌ M + Ni(OH)2 + ... (metal hydride
absorbs/desorbs H); ~1.2 V/cell.

**Na-ion**: analogous intercalation; cathodes Na-layered/NVP
(Na3V2(PO4)3); anode hard carbon; lower voltage/cost.

**Flow batteries**: vanadium redox (V2+/V3+ anolyte, VO2+/VO2+ catholyte
in H2SO4), all-iron, zinc-bromine; capacity scales with tank size,
power with stack — decoupled energy/power.

**Fuel cells**: H2 + 1/2O2 → H2O + electricity; PEMFC catalyst Pt/C
both electrodes; SOFC Ni-YSZ anode, LSM cathode, YSZ electrolyte.

**Electrolyzers**: reverse reactions — alkaline: 2H2O + 2e− → H2 +
2OH− at cathode; OER at anode (Ir/Ru oxides); PEM electrolyzer
similar with Nafion.

**Supercapacitors**: EDL charging (non-faradaic, carbon surface) vs
pseudocapacitance (faradaic surface redox); energy ~ Wh·kg⁻¹ range
much lower than batteries but power ~10⁴–10⁵ W·kg⁻¹.

## 10. Structure–Property Relationships

- **Cathode**: Ni content ↑ → capacity ↑ but thermal stability ↓ and
  surface reactivity ↑; Mn spinels cheaper but Mn dissolution at high T;
  LFP olivine 1D Li+ channels, excellent thermal stability, lower
  conductivity (needs carbon coating); single-crystal vs polycrystalline
  particles — secondary particle cracking in NMC.
- **Anode**: graphite safe but capacity-limited (372 mAh·g⁻¹); Si high
  capacity but ~300% volume change → particle pulverization, needs
  nanostructuring/binders; LTO zero-strain, fast, low capacity.
- **Electrolyte**: conductivity vs stability trade-off; high-voltage
  additives; solid electrolytes decouple safety from energy density.
- **Electrode engineering**: porosity ~30–40% for electrolyte
  infiltration; particle size distribution for packing density;
  binders (PVDF, CMC/SBR); conductive additives (carbon black, CNT).

## 11. Experimental and Analytical Methods

- **Electrochemical**: CV, EIS (electrochemical impedance spectroscopy),
  GITT (galvanostatic intermittent titration — diffusion coefficients),
  rate capability, cycling, dV/dQ analysis.
- **Structural**: XRD (phase identification, lattice parameter tracking),
  neutron diffraction (Li positions, magnetic structure), TEM/SEM
  (morphology, SEI imaging, cryo-EM for Li dendrites), XAS/XANES
  (oxidation states), solid-state NMR (⁷Li environments).
- **Surface**: XPS (SEI composition), ToF-SIMS (depth profiling),
  AFM/Kelvin probe.
- **Thermal**: DSC/TGA, ARC (accelerating rate calorimetry) for
  thermal runaway, nail penetration.
- **Operando**: in-situ XRD, operando gas analysis (OEMS) for gas
  evolution during abuse.

## 12. Quantitative Chemistry

- Theoretical capacity: graphite LiC6 = 372 mAh·g⁻¹; LiCoO2 ~274 mAh·g⁻¹
  theoretical (140–155 practical); LFP ~170 practical (170 theoretical
  for full lithiation ~209 theoretical); Si ~3579 mAh·g⁻¹ (Li15Si4,
  ~100% practical utilization impossible).
- Energy density: E = C·V·ε_active; practical cell ~60–80% of
  electrode-level sum due to inactive mass (current collectors,
  electrolyte, casing).
- Coulombic efficiency vs capacity fade: fade rate %/cycle determines
  cycle life (EV target >80% after 1000–2000 cycles, (unverified)
  varies by chemistry).

## 13. Advanced Models

- **DFT** for voltage prediction (Li+ insertion energies, Pourbaix
  diagrams for stability windows).
- **Phase-field / CALPHAD** for phase equilibria in electrode systems.
- **DFT + ML interatomic potentials** for solid electrolyte screening.
- **DFN model** (Doyle–Fuller–Newman): pseudo-2D porous electrode
  model coupling diffusion, kinetics, electrolyte transport — standard
  for cell simulation.
- **Molecular dynamics** for electrolyte solvation structure.

## 14. Applications

- Consumer electronics (smartphones, laptops — LCO/graphite dominant).
- Electric vehicles (NMC/NCA/LFP + graphite/Si-graphite; ~60–100 kWh
  packs, ranges ~400–600 km vary).
- Grid storage (LFP stationary, flow batteries, Na-ion emerging).
- Aerospace/defense (high-energy-density Li-ion, Li-S research).
- Medical implants (primary Li batteries).
- Hydrogen economy: electrolyzers (PEM/alkaline/SOEC) for green H2;
  fuel cells for vehicles/power.

## 15. Safety

- **Thermal runaway**: internal short → SEI breakdown → exothermic
  electrolyte oxidation → cathode oxygen release → propagation; onset
  ~130–200 °C; mitigation: separators with shutdown function,
  electrolyte additives, BMS, cell formats.
- **Lithium metal**: dendrite growth → internal short; suppressed in
  graphite anodes (SEI), but lithium metal anodes (solid-state) risk
  remains.
- **Toxicity**: HF from LiPF6 hydrolysis; cobalt/nickel supply-chain
  and toxicity concerns; electrolyte flammability.
- **Transport/regulatory**: UN 38.3 testing, thermal abuse tests.

## 16. Frontier Research

- **Solid-state batteries**: sulfide electrolytes (Li6PS5Cl),
  lithium metal anode, thin-film microbatteries.
- **Anodes**: pure Si nanostructures, SiOx, Li metal with 3D hosts.
- **Cathodes**: anion-redox (Li-rich NMC), single-crystal NMC,
  high-voltage spinels, disordered rocksalt cathodes.
- **Beyond Li**: Na-ion (cost/abundance), K-ion (research), Mg/Zn
  multivalent (promising but challenging).
- **Alternative chemistries**: Li–S (theoretical 2600 Wh·kg⁻¹, polysulfide
  shuttle problem), Li–air (O2 electrode challenges), solid-state
  Li–S.
- **Sodium-ion and potassium-ion** commercialization for stationary
  storage.
- **Recycling**: hydrometallurgical and pyrometallurgical recovery
  of Li, Co, Ni; direct recycling of cathode materials.
- **Electrolyte innovation**: high-concentration electrolytes,
  localized high-concentration (LHCE), fluorinated solvents,
  solid polymer electrolytes.

## 17. Cross-Disciplinary Connections

D028 electrochemistry (foundations), D038 materials (electrode/
electrolyte materials), D037 polymers (binders, separators, gel
polymer electrolytes), D015 solid-state (intercalation, defects),
D029 catalysis (ORR/OER catalysts for fuel cells), D049 green chemistry
(electrification, recycling), D071 reaction engineering (cell
manufacturing), D073 (batteries/fuel cells/storage — Dept XV detail),
D074 (hydrogen/solar fuels).

## 18. Synthesis, Glossary, Bibliography

### Major equations

- ΔG = −nFE; E = E° − (RT/nF) ln Q
- Capacity: C_s = nF/M (mAh·g⁻¹)
- Cathode: LiMO2 ⇌ Li1−xMO2 + xLi+ + xe−
- Anode: xLi+ + xe− + 6C → LixC6
- Lead-acid: Pb + PbO2 + 2H2SO4 ⇌ 2PbSO4 + 2H2O
- Fuel cell: H2 + 1/2O2 → H2O
- Electrolysis: 2H2O → 2H2 + O2 (overall)
- Butler–Volmer: i = i0[exp(αaFη/RT) − exp(−αcFη/RT)]
- Nernst: E = E° − (RT/nF) ln Q

### Glossary

Intercalation; deintercalation; rocking chair; SEI; Coulombic efficiency;
energy efficiency; C-rate; specific capacity; areal/volumetric energy
density; OCV; DOD; NMC/NCA/LCO/LFP/LMO; graphite staging; LiC6; LTO;
solid electrolyte (LLZO, sulfide, polymer); separator; current
collector; electrolyte additive; thermal runaway; dendrite; GITT; EIS;
DFN model; Pourbaix diagram; half-cell; full-cell; Ragone plot;
flow battery; PEMFC; SOFC; electrolyzer; supercapacitor; pseudocapacitance.

### Bibliography

- Goodenough & Park (eds.), *The Li-Ion Rechargeable Battery* (Wiley).
- Pletcher & Wills, *Industrial Electrochemistry*.
- Bard & Faulkner, *Electrochemical Methods* (foundations).
- Tarascon & Armand, "Issues and challenges facing rechargeable
  Li batteries" (Nature 2001).
- Bruce, Scrosati & Tarascon, "Nanomaterials for rechargeable
  lithium batteries" (Angew. Chem. 2008).
- Dahn et al., reviews on NMC degradation mechanisms.
- Manthiram, "A reflection on lithium-ion battery cathode chemistry"
  (Nature Communications).
- Reviews in *J. Electrochem. Soc.*, *Nature Energy*, *Advanced Energy
  Materials*.
