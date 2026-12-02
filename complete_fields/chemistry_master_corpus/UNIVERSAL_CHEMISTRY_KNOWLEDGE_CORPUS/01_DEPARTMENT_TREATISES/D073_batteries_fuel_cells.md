---
title: "D073 — Batteries, Fuel Cells, and Electrochemical Energy Storage"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D073_batteries_fuel_cells.md
document_type: document
last_reviewed: 2026-11-25
---
# D073 — Batteries, Fuel Cells, and Electrochemical Energy Storage

- Domain ID: D073
- Department: XV — Electrochemical, Energy and Industrial Processes
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: Appendix B — series/parallel
  pack sizing, coulomb-counting SOC error budget, PEMFC air-supply
  and water balance, VRFB electrolyte sizing, DC fast-charge taper,
  behind-the-meter peak-shaving case study, and Na-ion vs LFP
  crossover arithmetic)
- Authoring agent: O
- Status: draft
- Cross-references: D004, D026, D028, D038, D040, D074, D075, D097

## 1. Scope and definition

This treatise covers electrochemical energy storage and conversion devices:
primary (non-rechargeable) and secondary (rechargeable) batteries, flow
batteries, supercapacitors, and fuel cells. It treats the underlying
electrochemistry (electrode potentials, intercalation, electrolyte
conductivity, degradation), the major chemistries in commercial use, and the
engineering metrics that determine performance: voltage, capacity, energy
density, power density, cycle life, and cost.

Fundamental electrochemistry — Nernst equation, electrode kinetics, double
layer — is treated in D028; materials science of electrodes and separators in
D038/D040. This treatise focuses on the device-level integration of these
principles into practical energy storage systems.

## 2. Historical development

- **1800** — Voltaic pile (Volta): first electrochemical cell, zinc–copper.
- **1836** — Daniell cell (Zn–Cu sulfate), first practical battery.
- **1859** — Planté lead–acid battery (rechargeable).
- **1866** — Leclanché dry cell (zinc–MnO₂).
- **1899** — NiCd (Jungner), commercialized by Edison.
- **1901** — NiFe (Edison).
- **1960s** — Primary lithium cells (Li–MnO₂, Li–(CF)x).
- **1970s–80s** — Intercalation chemistry discovered: LiTiS₂ (Whittingham,
  Exxon), LiCoO₂ (Goodenough, Oxford), LiMn₂O₄ spinel, graphite anode
  (Dahn, Aono).
- **1991** — Sony commercializes Li-ion battery (LiCoO₂/graphite).
- **1990s–2000s** — LiFePO₄ (Padhi/Goodenough, 1997), NMC cathodes,
  silicon anode research, EV-scale deployment.
- **2010s–present** — Na-ion commercialization, solid-state electrolyte
  race, lithium-sulfur and lithium-air research, grid-scale storage.

## 3. Fundamental electrochemistry of a battery cell

A battery is an electrochemical cell that stores chemical energy and
converts it to electrical work. The cell potential is determined by the
difference in electrode potentials:

    E_cell = E_cathode − E_anode   (at standard conditions)

Under load, the operating voltage is reduced by overpotentials:

    V_operating = E_cell − η_anode − η_cathode − iR_loss

where η are activation and concentration overpotentials and iR_loss is the
ohmic drop across electrolyte, separator, and contacts.

### 3.1 Key metrics

- **Specific capacity** (mAh/g or Ah/kg): charge stored per unit mass.
- **Energy density** (Wh/kg or Wh/L): capacity × voltage; determines how
  much energy a device stores.
- **Power density** (W/kg or W/L): how fast energy can be delivered.
- **Coulombic efficiency**: ratio of charge out to charge in (ideally 100%).
- **Cycle life**: number of charge/discharge cycles before capacity fades
  below 80% of initial.
- **Calendar life**: time at rest before degradation.
- **Self-discharge**: spontaneous capacity loss over time.

### 3.2 The discharge reaction (general form)

At the anode (oxidation during discharge):

    M → M^{n+} + ne⁻    (metal anode)
    or  LiC₆ → C₆ + Li⁺ + e⁻   (graphite intercalation anode)

At the cathode (reduction during discharge):

    M′^{n+} + ne⁻ → M′    (conversion cathode)
    or  Li_{1−x}MO₂ + xLi⁺ + xe⁻ → LiMO₂   (intercalation cathode)

Electrons flow through the external circuit; ions migrate through the
electrolyte/separator to maintain charge balance.

## 4. Lithium-ion batteries (LiB)

The dominant rechargeable battery technology, used in EVs, consumer
electronics, and grid storage.

### 4.1 Cell architecture

A Li-ion cell consists of:

- **Anode**: typically graphite (LiC₆) where Li⁺ intercalates between
  graphene layers; or silicon/silicon-graphite composites for higher
  capacity; or lithium titanate (LTO) for power and safety.
- **Cathode**: layered oxide (LiCoO₂, NMC, NCA), spinel (LiMn₂O₄, LNMO),
  or olivine (LiFePO₄).
- **Electrolyte**: lithium salt (LiPF₆ typically) dissolved in organic
  carbonate solvents (EC, DEC, DMC, EMC) — nonaqueous because water would
  react with Li metal and decompose at the potentials involved.
- **Separator**: porous polyolefin (PE/PP) that blocks electronic
  conduction but allows ion transport.

### 4.2 Intercalation chemistry

Both electrodes operate by reversible intercalation — insertion/extraction
of Li⁺ into host crystal structures:

    Anode (discharge):  LiC₆ → C₆ + Li⁺ + e⁻   (delithiation)
    Cathode (discharge): Li_{1−x}MO₂ + xLi⁺ + xe⁻ → LiMO₂   (lithiation)

The voltage is determined by the difference in Li chemical potential between
the two hosts. Graphite operates at ~0.1–0.2 V vs Li/Li⁺; cathode materials
at 3.5–4.3 V vs Li/Li⁺; giving full-cell voltages of 3.2–3.7 V typical.

### 4.3 Cathode chemistries

| Cathode | Formula | Voltage (V vs Li/Li⁺) | Specific capacity (mAh/g) | Notes |
|---|---|---|---|---|
| LCO | LiCoO₂ | ~3.9 | ~274 (practical ~140) | High energy, Co cost/safety concerns |
| NMC | LiNi_xMn_yCo_zO₂ | ~3.7 | ~200–280 | Balanced energy/safety/cost |
| NCA | LiNi_{0.8}Co_{0.15}Al_{0.05}O₂ | ~3.6 | ~200 | High Ni, energy dense |
| LFP | LiFePO₄ | ~3.2 | ~170 | Safe, long cycle, lower energy |
| LNMO | LiNi_{0.5}Mn_{1.5}O₄ | ~4.7 | ~120 | High voltage, spinel |
| LMO | LiMn₂O₄ | ~4.0 | ~120 | Spinel, power, cost-effective |

Practical cell-level capacities are lower than theoretical due to
incomplete utilization, inactive materials (binder, conductive additive,
current collector), and safety margins.

### 4.4 Anode chemistries

- **Graphite**: theoretical capacity 372 mAh/g; operates near Li/Li⁺
  potential (~0.1 V), stable SEI formation.
- **Silicon**: theoretical capacity ~4200 mAh/g (Li₄.₄Si) but ~300% volume
  expansion on lithiation causes pulverization; practical Si-graphite
  composites reach ~600–800 mAh/g with engineering solutions (nanostructuring,
  binders, pre-lithiation).
- **LTO (Li₄Ti₅O₁₂)**: theoretical 175 mAh/g, operates at ~1.55 V vs
  Li/Li⁺ (no SEI, no plating risk), extremely long cycle life and fast
  charging; lower energy density due to higher anode potential.
- **Lithium metal**: theoretical 3860 mAh/g; enables highest energy density
  but dendrite formation causes safety issues; solid-state electrolytes
  aim to enable this.

### 4.5 SEI formation

The solid-electrolyte interphase (SEI) forms on the anode during the first
few charge cycles when electrolyte decomposes at the low anode potential.
The SEI is essential — it passivates the anode against further electrolyte
reduction while allowing Li⁺ transport. SEI composition and stability depend
on electrolyte additives (VC, FEC, LiPO₂F₂, etc.). SEI growth consumes
lithium inventory (irreversible capacity loss) and increases impedance over
life.

### 4.6 Degradation mechanisms

- **SEI growth**: continuous slow growth consumes Li inventory and
  increases resistance; accelerated at high temperature and high SOC.
- **Cathode degradation**: transition-metal dissolution (Mn especially),
  surface reconstruction, oxygen release at high voltage, microcracking
  from anisotropic lattice expansion.
- **Plating**: at low temperature or high charge rate, Li⁺ reduces to
  metallic Li on the anode surface instead of intercalating; dendrites can
  penetrate separator → internal short → thermal runaway.
- **Thermal runaway**: exothermic decomposition of cathode (oxygen release)
  + electrolyte + SEI; temperature can exceed 800 °C; releases flammable
  gases. Triggered by mechanical abuse, electrical abuse, or thermal abuse.
- **Calendar aging**: degradation at rest, accelerated by high SOC and
  temperature; SEI grows slowly even without cycling.

### 4.7 Typical performance (cell-level, illustrative)

| Chemistry | Energy density (Wh/kg) | Cycle life | Notes |
|---|---|---|---|
| LCO/graphite | ~250 | 500–1000 | Consumer electronics |
| NMC/graphite | ~200–300 | 1000–2000 | EVs |
| NCA/graphite | ~250–350 | 1000–1500 | EVs (Tesla) |
| LFP/graphite | ~120–160 | 3000–5000 | EVs, stationary |
| LTO | ~60–90 | 10000+ | Power, safety |

Values are approximate and vary by manufacturer, format, and test protocol.

## 5. Sodium-ion batteries (Na-ion)

Commercially emerging as a lower-cost alternative to Li-ion for stationary
storage and cost-sensitive applications.

### 5.1 Chemistry

- **Anode**: hard carbon (disordered carbon, ~300 mAh/g theoretical) or
  Na-metal (for advanced designs).
- **Cathode**: layered oxides (NaNi_{1/3}Fe_{1/3}Mn_{1/3}O₂, NFM),
  polyanionics (Na₃V₂(PO₄)₃, NASICON), or Prussian blue analogues.
- **Electrolyte**: NaPF₆ or NaClO₄ in carbonate solvents (similar to Li-ion).

### 5.2 Advantages and challenges

- **Advantages**: Na is ~1000× more abundant than Li; lower material cost;
  similar intercalation chemistry to Li-ion; no dendrite-free hard carbon
  anode is easier to manufacture.
- **Challenges**: ~10% lower voltage than Li-ion (Na⁺ larger, weaker
  intercalation driving force); lower energy density; cathode materials
  less mature; hard carbon anode has lower capacity than graphite.

### 5.3 Current status

Na-ion cells are in early commercial deployment for stationary storage and
low-cost EVs (e.g., BYD, CATL products — unverified specific models).
Expected to reach ~80–90% of Li-ion energy density at significantly lower
cost for applications where weight is not critical.

## 6. Flow batteries

Flow batteries store energy in liquid electrolytes pumped through a cell
stack; energy capacity is decoupled from power capacity (tank size vs cell
stack size).

### 6.1 Vanadium redox flow battery (VRFB)

The most mature flow battery. Both half-cells use vanadium in different
oxidation states, eliminating cross-contamination:

    Positive: VO²⁺ + H₂O ⇌ VO₂⁺ + 2H⁺ + e⁻   (V(IV)/V(V))
    Negative: V²⁺ ⇌ V³⁺ + e⁻               (V(II)/V(III))

Cell voltage ~1.4 V. Electrolyte: vanadium sulfate in sulfuric acid.
Advantages: long cycle life (>10000 cycles claimed), deep discharge,
no degradation of active material. Disadvantages: vanadium cost, electrolyte
complexity, lower energy density (~20–30 Wh/L system-level) than Li-ion.

### 6.2 Other flow chemistries

- **Zinc-bromine**: Zn anode, Br₂/Br₃⁻ catholyte; high energy density but
  bromine management and membrane challenges.
- **Iron-chromium**: low-cost but lower voltage and crossover issues.
- **Organic flow batteries**: quinone-based electrolytes (Harvard/MIT work)
  — potentially very low cost and sustainable.
- **Hydrogen-bromine, zinc-cerium, etc.**: research-stage chemistries.

## 7. Solid-state batteries

Replace the liquid electrolyte with a solid electrolyte (sulfide,
oxide, or polymer) to enable lithium metal anodes, improve safety, and
increase energy density.

### 7.1 Solid electrolytes

- **Sulfide-based** (Li₁₀GeP₂S₁₂, LGPS): highest ionic conductivity
  (~10⁻² S/cm, comparable to liquid electrolyte), but moisture-sensitive
  and challenging to process.
- **Oxide-based** (Li₇La₃Zr₂O₁₂, LLZO; LiPON): stable but lower conductivity
  (~10⁻⁴–10⁻³ S/cm); require high-temperature sintering or thin-film
  deposition.
- **Polymer-based** (PEO, PVDF): flexible, easy to process, but require
  elevated temperature (>60 °C) for adequate conductivity.

### 7.2 Advantages

- Enables Li metal anode (highest theoretical capacity)
- No flammable liquid electrolyte → improved safety
- Potentially higher energy density (>400 Wh/kg cell-level claimed by
  some manufacturers — unverified, still in development)
- Simplified thermal management

### 7.3 Challenges

- Interface resistance between solid electrolyte and electrodes
- Dendrite formation still possible at Li metal interface
- Manufacturing complexity and cost
- Long-term cycling stability

Major players (Toyota, QuantumScape, Samsung SDI, CATL) are in pilot or
early production; timelines for mass-market solid-state EVs remain
uncertain (unverified — check current announcements).

## 8. Supercapacitors and hybrid devices

Supercapacitors (electrochemical double-layer capacitors, EDLCs, and
pseudocapacitors) store charge electrostatically or via fast surface
redox, delivering very high power density and millions of cycles but much
lower energy density than batteries.

- **EDLC**: activated carbon electrodes, energy stored in double layer;
  ~5–10 Wh/kg, ~10⁶ cycles.
- **Pseudocapacitor**: metal oxides (RuO₂, MnO₂) or conducting polymers;
  higher energy density but lower cycle life.
- **Hybrid supercapacitors**: combine battery-like and capacitor-like
  electrodes (e.g., Li-ion capacitor) for intermediate performance.

## 9. Fuel cells

Fuel cells convert chemical energy directly to electricity without
combustion; they are covered here as electrochemical energy converters
rather than storage devices.

### 9.1 PEM fuel cells (PEMFC)

Proton exchange membrane fuel cells use a solid polymer electrolyte
(Nafion) and operate at 60–80 °C. Anode: H₂ → 2H⁺ + 2e⁻; cathode:
½O₂ + 2H⁺ + 2e⁻ → H₂O. Platinum catalysts required for both electrodes.
Used in vehicles (Toyota Mirai, Hyundai Nexo) and stationary power.

### 9.2 Alkaline fuel cells (AFC)

Use liquid KOH electrolyte; operate at 60–90 °C. Historically used in
spacecraft (Apollo, Space Shuttle). Pure H₂ and O₂ required (CO₂ poisons
the electrolyte).

### 9.3 Solid oxide fuel cells (SOFC)

Ceramic electrolyte (yttria-stabilized zirconia, YSZ) operating at
600–1000 °C. Can use hydrocarbon fuels directly (internal reforming).
High efficiency (~60% electrical, ~85% CHP) but slow startup and thermal
cycling challenges. Used in stationary power and some auxiliary power
units.

### 9.4 Molten carbonate fuel cells (MCFC) and phosphoric acid fuel cells
(PAFC)

MCFC operates at ~650 °C with molten Li₂CO₃/K₂CO₃ electrolyte; PAFC at
~200 °C with phosphoric acid. Both are stationary power technologies
with combined-cycle integration.

## 10. Battery management and system integration

- **BMS (Battery Management System)**: monitors cell voltage, current,
  temperature; enforces safe operating window; performs cell balancing;
  estimates state-of-charge (SOC) and state-of-health (SOH).
- **SOC estimation**: coulomb counting, voltage-based, model-based (EKF,
  particle filters), and data-driven methods.
- **Thermal management**: air cooling for consumer, liquid cooling for EVs,
  phase-change materials for stationary; must keep cells within ~15–45 °C
  for optimal life.
- **Pack design**: cells → modules → packs; structural integration,
  crash safety, fire suppression for EV applications.

## 11. Safety considerations

- **Thermal runaway**: the primary safety concern for Li-ion; can propagate
  between cells in a pack; requires careful BMS, thermal management, and
  pack design.
- **Mechanical abuse**: crushing, penetration, bending can cause internal
  shorts → thermal runaway.
- **Electrical abuse**: overcharge, over-discharge, external short circuit.
- **Transport**: UN 38.3 testing required for shipping lithium batteries;
  fire risk in cargo holds has led to new regulations (2022+).
- **Recycling**: Li-ion recycling is growing (hydrometallurgical and
  pyrometallurgical routes); recovering Co, Ni, Mn, Li, Cu, Al is both
  economic and environmental necessity.

**Case-study note — the 2013 Boeing 787 battery incidents.** Two
thermal-runaway events grounded the 787 fleet in 2013. The root cause
chain, reconstructed by NTSB/investigation reports, is a textbook
example of the failure modes in §4.6: (i) an internal short (manufacturing
defect in the cell) drove localized heating; (ii) the cell's protection
circuit had a design flaw that did not isolate the failing cell from
the parallel strings; (iii) propagation to adjacent cells released
flammable electrolyte gas in the battery bay. The remediation —
titanium containment box, venting to exterior, redesigned BMS with
cell-level isolation, and reduced charging voltage — maps exactly onto
the safety layers in §11: hardware containment, electrical isolation,
and charge-protocol limits. The lesson for this treatise: thermal
runaway is rare per cell-cycle but catastrophic per event, so safety
engineering treats the *pack* as the hazard unit, not the cell.

## 12. Applications

- **Consumer electronics**: LCO and NMC pouch/cylindrical cells.
- **Electric vehicles**: NMC/NCA/graphite and LFP/graphite packs; 400–800 V
  architectures; 75–100 kWh typical pack.
- **Grid storage**: LFP for 2–4 h duration; flow batteries for 4–12 h;
  Na-ion emerging for cost-sensitive long-duration.
- **Portable power**: primary Li-MnO₂, NiMH for low-drain devices.
- **Aerospace/defense**: Li-SOCl₂ primary, Li-ion for satellites, fuel
  cells for UAVs.

**Case-study note — grid battery " augmentation" dispatch.** A utility
battery does not earn revenue by storing energy; it earns it by
providing capacity (MW available on demand) and energy (MWh shifted).
Worked example for a 100 MW / 400 MWh LFP system: capacity payments
dominate — at ~$50–150/kW-yr capacity value (unverified, market-
dependent) that is $5–15M/yr, while energy arbitrage on 300 cycles/yr
at $20–40/MWh spread is only ~$2–5M/yr. The operational consequence:
the BMS holds the pack at ~30–60% SOC (calendar-life protection, A.12)
rather than cycling deeply, and dispatches for peak shaving and
frequency regulation (seconds-scale, high-value) rather than daily
arbitrage alone. This is why "battery storage" and "battery cycling"
are different business models — the electrochemistry (fade, SOC
windows, efficiency) sets the feasible operating envelope, and the
market sets which point inside that envelope is profitable.

## 13. Frontier research

- **Lithium-sulfur (Li-S)**: sulfur cathode (theoretical ~2600 mAh/g)
  promises 2–3× energy density but suffers from polysulfide shuttling and
  lithium anode instability; still pre-commercial.
- **Lithium-air (Li-O₂)**: theoretical energy density ~3500 Wh/kg;
  major challenges in electrolyte stability and round-trip efficiency.
- **Multivalent batteries**: Mg²⁺, Ca²⁺, Al³⁺ offer higher theoretical
  capacity but face slow kinetics and poor electrolyte compatibility.
- **Anode-free designs**: deposit Li directly on current collector during
  charge; reduces weight but requires precise control.
- **Battery digital twins**: physics-based + ML models for lifetime
  prediction and second-life assessment.
- **Recycling innovation**: direct recycling of cathode materials,
  hydrometallurgical recovery of all critical elements.

**Case-study note — sodium-ion commercialization.** CATL, BYD, and
others have announced Na-ion cells for stationary storage and budget
EVs (§5.3). The chemistry works: hard-carbon anode + layered or
polyanion cathode in NaPF₆ carbonate electrolyte, ~3.0–3.4 V full-cell
voltage, ~120–160 Wh/kg cell-level energy density (unverified —
manufacturer data). The deployment logic is cost, not performance:
Na is ~1000× more abundant than Li and the cathode chemistries avoid
Co/Ni entirely. For grid storage where weight is irrelevant and cycle
life matters more than energy density, Na-ion's lower cost and
simpler supply chain is compelling; for EVs it competes only in the
short-range/budget segment where the ~30–40% energy-density penalty
vs LFP is acceptable. The strategic significance: Na-ion is the first
post-Li-ion chemistry to reach genuine commercial scale, proving that
the "lithium monopoly" is a supply-chain choice, not a physical law —
the intercalation framework of §4 generalizes to any sufficiently
small, mobile alkali ion.

## 14. Cross-disciplinary connections

- **D028** — fundamental electrochemistry (Nernst, kinetics, mass transfer).
- **D038/D040** — materials science of electrode materials, electrolytes,
  separators.
- **D074** — hydrogen production and fuel cell integration with batteries.
- **D075** — corrosion of current collectors and cell hardware.
- **D097** — flow chemistry and process intensification for battery
  manufacturing.
- **D093** — safety and thermal runaway management.

## 15. Synthesis

Batteries are electrochemical devices that store energy in chemical bonds
and release it as electrical work. The field has evolved from lead-acid and
NiCd through the Li-ion revolution to the current diversification into
Na-ion, solid-state, and flow chemistries. The core scientific challenge is
the same throughout: find electrode materials with high capacity, stable
structure over thousands of cycles, and compatible electrolyte that does
not degrade. The engineering challenge is equally persistent: pack cells
into systems that deliver required power and energy safely over a
lifetime measured in years and thousands of cycles. The transition to
electrified transportation and renewable energy storage makes this one of
the most consequential areas of applied electrochemistry.

## 16. Glossary

- **Intercalation**: reversible insertion of ions into a host crystal
  structure.
- **SEI**: solid-electrolyte interphase; protective layer on anode formed
  by electrolyte decomposition.
- **Coulombic efficiency**: ratio of discharge charge to charge charge.
- **Energy density**: energy stored per unit mass or volume (Wh/kg, Wh/L).
- **Power density**: rate of energy delivery per unit mass or volume.
- **Cycle life**: number of full charge/discharge cycles to 80% capacity.
- **SOC**: state of charge; SOC; remaining capacity as fraction of full.
- **SOH**: state of health; SOH; remaining capacity as fraction of initial.
- **Dendrite**: needle-like Li metal growth that can short cells.
- **Thermal runaway**: uncontrolled exothermic decomposition leading to
  fire/explosion.
- **NMC**: nickel-manganese-cobalt layered oxide cathode.
- **LFP**: lithium iron phosphate olivine cathode.
- **LTO**: lithium titanate anode.
- **VRFB**: vanadium redox flow battery.
- **PEMFC**: proton exchange membrane fuel cell.
- **SOFC**: solid oxide fuel cell.

## 17. Bibliography (foundational, not exhaustive)

- Whittingham, M. S. (1980). Chemistry of intercalation compounds. *Prog.
  Solid State Chem.* 12, 41–84.
- Goodenough, J. B., Kim, Y. (2010). Challenges for rechargeable Li
  batteries. *Chem. Mater.* 22, 587–603.
- Tarascon, J. M., Armand, M. (2001). Issues and challenges facing
  rechargeable Li batteries. *Nature* 414, 359–367.
- Armand, M., Tarascon, J. M. (2008). Building better batteries. *Nature*
  451, 652–657.
- Nykvist, B., Nilsson, M. (2015). Rapidly falling costs of battery
  packs for electric vehicles. *Nat. Clim. Change* 5, 329–332.
- Winter, M., Besenhard, J. O. (1999). *Lithium-Ion Batteries*, Wiley-VCH.
- Pletcher, D., Wills, R. *Industrial Electrochemistry*, 2nd ed., CRC Press.
- Bard, A. J., Faulkner, L. R. *Electrochemical Methods*, 2nd ed., Wiley.
- VRFB: Skyllas-Kazacos, M. et al. (1988). *J. Electrochem. Soc.* 135, 2956.
- Solid-state reviews: Janek, J., Zeier, W. G. (2016). A solid future for
  batteries. *Nature Energy* 1, 16141.

## Appendix A — Worked capacity and energy calculations

All examples use F = 96485 C/mol and standard molar masses. Cell-level
numbers are computed from active-material properties; pack-level numbers
include realistic overhead factors and are illustrative.

### A.1 Theoretical capacity from stoichiometry

Specific capacity follows directly from the intercalation reaction:

    Q = n F / M    (C/g)   →   Q[mAh/g] = 26.80 × n / M[g/mol]

where n = electrons transferred per formula unit and M = molar mass of
the active material (per mole of charge-compensating ion).

**LiCoO₂ cathode.** M(LiCoO₂) = 6.94 + 58.93 + 32.00 = 97.87 g/mol; one
Li⁺ per formula unit (n = 1):

    Q = 26.80 / 97.87 × 1000 ≈ 274 mAh/g

**Graphite anode.** Reaction LiC₆ → C₆ + Li⁺ + e⁻ transfers one electron
per six carbons. Two conventions appear in the literature:

- Counting only the carbon host (6 × 12.011 = 72.07 g per mole of Li):
  Q = 26.80/72.07 × 1000 ≈ 372 mAh/g — the commonly quoted value.
- Counting LiC₆ as a whole (79.0 g/mol): Q ≈ 339 mAh/g.

This treatise quotes 372 mAh/g following the dominant convention; the
~9% difference matters when comparing against full-cell mass balances,
which is why the worked pack example below uses cell-level figures
instead.

**LiFePO₄ cathode.** M = 6.94 + 55.85 + 4×16.00 = 157.79 g/mol,
n = 1:

    Q = 26.80/157.79 × 1000 ≈ 170 mAh/g

matching the table in §4.3 — a useful check that the formula reproduces
catalog values.

### A.2 Cell-level energy density

Energy density = specific capacity × average discharge voltage, on an
active-material basis:

**LCO/graphite cell.** Practical cathode utilization ~140 mAh/g (about
half of theoretical, reflecting real cutoff voltages and inactive mass),
anode-limited cell voltage ~3.7 V:

    w = 140 mAh/g × 3.7 V = 518 mWh/g ≈ 518 Wh/kg
        (per kg of cathode active material)

On a whole-electrode-pair basis, both electrodes' masses must be counted.
Anode requirement: to balance 140 mAh/g cathode, graphite at 350 mAh/g
practical needs 140/350 = 0.40 g graphite per gram of cathode; plus
binder, conductive carbon, current collectors, separator, and electrolyte
typically add 60–100% overhead. The often-quoted "cell-level" energy
densities in §4.7 (~250 Wh/kg for LCO) already include these overheads —
they are roughly half the bare-active-material value, which is the right
sanity check.

**LFP/graphite.** 150 mAh/g practical × 3.2 V ≈ 480 Wh/kg active-material
basis → ~120–160 Wh/kg cell level after overhead, consistent with §4.7.

### A.3 EV pack sizing example

Design target: 75 kWh usable pack, nominal 400 V architecture.

- Cell: NMC/graphite pouch, 3.7 V nominal, 75 Ah capacity.
- Series count for ~400 V: N_s = 400/3.7 ≈ 108 → choose 108 or 110
  (typical packs use 96–110s).
- Energy per parallel string: 108 × 3.7 V × 75 Ah = 29.97 kWh.
- Parallel strings needed: 75/29.97 ≈ 2.5 → N_p = 3.
- Total cells: 108 × 3 = 324 cells.
- Actual pack energy (before BMS reserve): 324 × 3.7 V × 75 Ah ≈ 90 kWh
  nominal; usable ~75–80 kWh after depth-of-discharge and BMS margin.

Mass check: at ~200 Wh/kg cell level (NMC), ~45 kg of cells for 90 kWh
nameplate — consistent with real EV packs where cells are ~60–70% of pack
mass and the rest is structure, cooling, and BMS.

### A.4 Efficiency definitions and a round-trip example

Three efficiencies are routinely confused:

- **Coulombic (faradaic) efficiency** η_Q = Q_discharge/Q_charge ≈ 0.999
  for a healthy Li-ion cell per cycle.
- **Voltage efficiency** η_V = V_discharge/V_charge ≈ 0.93–0.97
  (discharge plateau is below charge plateau by overpotentials and IR).
- **Energy (round-trip) efficiency** η_E = η_Q × η_V.

Example: charge at 4.1 V average, discharge at 3.85 V average,
η_Q = 0.999:

    η_E = (3.85/4.1) × 0.999 ≈ 0.938

~94% round-trip — typical for Li-ion. Contrast a VRFB (§6.1):
η_Q ≈ 0.98 but η_V ≈ 0.85–0.90 because of membrane and electrolyte
resistance, giving η_E ≈ 83–88% — a real penalty for long-duration
storage.

### A.5 VRFB sizing exercise

Vanadium redox flow battery, cell voltage ~1.4 V (at standard
concentrations; lower under load). System energy density is set by
electrolyte tank volume, not cell count. Illustrative system-level value
~25 Wh/L of electrolyte (both tanks combined, including stack and
balance-of-plant overhead is optimistic — published system values range
~15–30 Wh/L; unverified):

Target: 1 MWh (4-hour, 250 kW) storage.

    V_electrolyte ≈ 1,000,000 Wh / 25 Wh/L = 40,000 L = 40 m³ total
    (split ~20 m³ positive + ~20 m³ negative electrolyte)

Power side: stack sized for 250 kW at ~0.8–1.0 V/cell under load;
~300–400 cells in series at ~0.8 V each ≈ 240–320 V DC, with parallel
stacks for current. The decoupling of energy (tank size) and power
(stack size) is the defining VRFB advantage; the vanadium cost and
~20–30 Wh/L system density are the defining liabilities.

### A.6 Cycle-life projection

Capacity fade is often approximately linear in early life:

    Q(n) = Q_0 (1 − r_f n)

For an LFP cell fading at r_f ≈ 0.02%/cycle = 2×10⁻⁴ per cycle:

    Cycles to 80% SOH: 0.8 = 1 − 2×10⁻⁴ n → n = 1000 cycles

At one full cycle per day, 1000 cycles ≈ 2.7 years — the reason grid
LFP warranties specify throughput (MWh) rather than just cycles.
Calendar aging adds an independent term; a cell at 100% SOC and 35 °C
can lose several % per year even unused, which is why BMS keeps grid
batteries at ~30–60% SOC when idle.

### A.7 Power capability and the C-rate concept

Power density is limited by internal resistance. For a cell with DCIR
(direct-current internal resistance) R_int, the maximum continuous
discharge current is roughly:

    I_max ≈ (V_OCV − V_min)/R_int

Worked example: a 50 Ah pouch cell, V_OCV = 3.7 V, R_int = 0.5 mΩ
(typical for a large-format Li-ion pouch at 25 °C):

    I_max ≈ (3.7 − 2.5)/0.0005 = 2400 A ≈ 48C for a brief pulse;
    continuous rating is set lower (~3–5C) by thermal limits.

**C-rate** normalizes current to capacity: 1C = 50 A for this cell,
discharging in 1 hour. A 3C discharge = 150 A. Energy available at high
rate falls because V = E − iR: at 150 A the IR drop is 150 × 0.0005 =
0.075 V — small. But at 1000 A the drop is 0.5 V, cutting delivered
energy nearly in half. This is why power cells (LTO, high-surface-area
electrodes) trade energy density for low R_int, and why cold
-temperature performance collapses: electrolyte conductivity falls
~2–3× from 25 °C to 0 °C, raising R_int proportionally.

### A.8 State-of-charge estimation — coulomb counting error analysis

The simplest BMS SOC method integrates current:

    SOC(t) = SOC(t₀) + (1/Q_nom) ∫ I dt

Error accumulates: a current-sensor offset of just 50 mA on a 75 Ah
pack integrates to 1.2 Ah per day — ~1.6% SOC drift daily if uncorrected.
Voltage-based correction anchors SOC periodically: for LFP the
voltage plateau (3.2–3.3 V) is nearly flat between 20–80% SOC, so
voltage alone cannot resolve SOC there — the flat plateau is precisely
why LFP BMS algorithms are model-based (extended Kalman filter or
equivalent-circuit observers). This is an instructive example of why
electrode chemistry dictates BMS algorithm choice, not just cell
electronics.

### A.9 Energy vs power — the Ragone trade-off quantified

The Ragone plot is E_specific vs P_specific. Two anchor points for
Li-ion:

- Energy-optimized cell: ~250 Wh/kg, ~500 W/kg continuous
- Power-optimized cell: ~120 Wh/kg, ~3000 W/kg

The trade-off is physical: thick electrodes maximize energy (more
active material per area) but lengthen ion-diffusion paths (lower
power); thin electrodes do the reverse. LTO sits at the power extreme
(~60–90 Wh/kg, multi-kW/kg, 10,000+ cycles) because its higher anode
voltage (1.55 V vs Li/Li⁺) eliminates SEI and plating entirely — the
"safety and cycle life" purchase is paid for in energy density. No
single chemistry wins both axes; pack design (series for voltage,
parallel for current) and hybridization (battery + supercapacitor for
regenerative braking) are the engineering responses.

### A.10 Fuel-cell efficiency worked example — PEMFC

For a PEM fuel cell at 80 °C with pure H₂ and air:

- Reversible voltage ~1.18 V (lower than 1.23 V at 25 °C because
  entropy term favors higher T; approximate).
- Practical cell voltage under load ~0.65–0.75 V for a good MEA —
  activation overpotential (ORR especially, ~0.3–0.4 V combined
  anode+cathode), ohmic losses, and mass transport.

Voltage efficiency: η_V = 0.70/1.18 ≈ 0.59. With fuel utilization
~0.95 and parasitic losses (compressor, humidifier, cooling ~10–15%
of stack output):

    System electrical efficiency ≈ 0.59 × 0.95 × 0.88 ≈ 0.49

~50% LHV efficiency for a PEMFC system — consistent with published
vehicle fuel-economy data. Compare the SOFC at 60% electrical +
85% CHP: high temperature buys voltage efficiency back because ORR
kinetics are far faster and internal reforming removes balance-of-plant
losses. The fuel-cell "efficiency penalty" vs the battery is mostly
the ORR overpotential — which is why Pt loading and PGM-free catalyst
research is the central cost problem of PEMFCs.

### A.11 Theoretical limits — Li-S as a worked example

The sulfur cathode reacts S + 2e⁻ + 2Li⁺ → Li₂S. Per mole of sulfur
(M = 32.06 g/mol), 2 electrons:

    Q_S = 26.80 × 2 / 32.06 × 1000 ≈ 1671 mAh/g of sulfur

If the cathode were 100% sulfur (impossible in practice — conductive
additives, binder, and host structure are required), pairing with a Li
metal anode at ~2.2 V average gives a theoretical gravimetric energy of
1671 mAh/g × 2.2 V ≈ 3676 Wh/kg cathode basis; the oft-quoted ~2600
Wh/kg "Li-S cell" figure includes lithium mass and realistic sulfur
utilization. Practical Li-S cells today reach ~300–400 Wh/kg at the
cell level with ~50–80 mg/cm² sulfur loading — the gap between
1671 mAh/g theory and ~500 mAh/g practical is polysulfide shuttling,
incomplete conversion, and lithium anode losses (§13). This arithmetic
is why Li-S is pursued despite its problems: the theoretical number is
~6× current Li-ion.

### A.12 Calendar aging — a worked projection

A grid battery at 100% SOC and 35 °C might lose ~3% capacity per year
from calendar aging alone (SEI growth on graphite plus cathode
side reactions; value illustrative). Combined with cycling fade:

    SOH(t) ≈ 1 − r_cal·t − r_cyc·n_cycles

At 300 equivalent full cycles/year and r_cyc = 0.02%/cycle:

    Year 1: 1 − 0.03 − 0.0002×300 = 1 − 0.03 − 0.06 = 0.91 → ~91% SOH
    Year 5: 1 − 0.15 − 0.30 → below 80% SOH in ~4–5 years

This is why stationary batteries are oversized ~20% and operated at
reduced SOC windows — the arithmetic of degradation, not the nameplate
capacity, sets the true usable energy over the warranty period.

### A.13 Supercapacitor worked comparison — same joules, different delivery

An EDLC stores charge in the double layer:

    E = ½ C V²

A 3000 F, 2.7 V Maxwell-type cell stores:

    E = 0.5 × 3000 × 2.7² = 0.5 × 3000 × 7.29 ≈ 10,935 J ≈ 3.0 Wh

Weighing ~60 g → ~50 Wh/kg electrode basis, ~5–10 Wh/kg at module
level. Delivering that 3 Wh in 1 second (3 kW pulse) is trivial for an
EDLC — power density ~10 kW/kg. The same energy from a Li-ion cell
would need ~0.6 Wh of a 200 Wh/kg cell ≈ 3 g active, but a 3 kW pulse
from 3 g means ~1000C — physically impossible. This is the entire
argument for hybrid packs: the supercapacitor absorbs the 10-second
regen burst that would destroy the battery's cycle life, while the
battery supplies the 300 km range. The Ragone plot of A.9 is not
marketing — it is E = ½CV² vs intercalation thermodynamics.

### A.14 Thermal runaway energy release — a screening calculation

When a Li-ion cell enters thermal runaway, the heat released scales
with stored energy plus decomposition enthalpy. A first-order screen:

- Cell stored energy: 75 Ah × 3.7 V ≈ 278 Wh ≈ 1.0 MJ
- Decomposition of charged cathode + electrolyte adds roughly
  comparable heat (order-of-magnitude similar; depends on chemistry)
- Total adiabatic heat release: ~2–3 MJ per ~0.5 kg cell ≈ 4–6 kJ/g

For a 324-cell pack (A.3), full-pack propagation could release
~700–900 MJ — equivalent to ~200 kg TNT. This is why pack design treats
thermal runaway propagation as the design-basis event: cell-to-cell
barriers, venting, and BMS isolation are sized so that a single-cell
failure cannot cascade. The numbers are illustrative but the scaling
is real: energy storage density is what makes battery fires
energetically severe even though ignition probability is low.

### A.15 Grid arbitrage worked example — why efficiency is the whole game

A 4-hour battery cycling once daily earns the spread between off-peak
and peak electricity. With LFP round-trip efficiency η_E ≈ 94% and a
daily price spread of $40/MWh (charge at $20, discharge at $60):

    Revenue per MWh discharged = $60
    Cost to recharge = $20/0.94 ≈ $21.3/MWh (accounting for losses)
    Gross margin ≈ $38.7/MWh per cycle

If a VRFB were used instead (η_E ≈ 85%):

    Cost = $20/0.85 ≈ $23.5 → margin ≈ $36.5/MWh

The ~9-point efficiency gap costs ~$2/MWh/cycle — about 5% of margin.
Over 365 cycles/yr on a 100 MWh system: ~$7.3M vs ~$6.6M gross — the
efficiency difference alone is ~$700k/yr of revenue. This is the
quantitative reason Li-ion dominates 2–4 h storage despite flow
batteries' superior cycle life: for daily cycling, efficiency beats
calendar life in the LCO.

### A.16 Silicon anode — capacity gain vs volume-expansion penalty

Silicon lithiation: Si + 3.75Li⁺ + 3.75e⁻ → Li₃.₇₅Si (practical limit
~Li₃.₇₅Si rather than the Li₄.₄Si theoretical maximum, because the fully
lithiated phase is unstable — unverified, check literature).

    Q_Si = 26.80 × 3.75 / 28.09 × 1000 ≈ 3577 mAh/g

versus graphite's 372 mAh/g — a ~9.6× capacity advantage per gram of
host. The catch is volumetric: lithiation expands Si by ~300% (density
of Li₃.₇₅Si ≈ 1.2 g/cm³ vs Si 2.33 g/cm³ → volume ratio ≈ 2.9×). A
silicon-graphite composite anode at 10 wt% Si therefore gains:

    Q_anode = 0.10×3577 + 0.90×372 ≈ 358 + 335 = 693 mAh/g (host basis)

~1.9× graphite alone — real products reach ~600–800 mAh/g with
nanostructuring and binders (§4.4). But every cycle the Si particles
expand and contract; after ~100–300 cycles unprotected Si pulverizes
and capacity fades steeply. Engineering responses (SiOx pre-oxidation to
buffer expansion, polymer binders with self-healing, pre-lithiation to
supply the SEI-forming lithium that Si consumes irreversibly) each cost
energy or money. The honest trade: silicon buys ~40–50% more cell-level
energy density at the anode-limited margin, paid for in cycle-life and
manufacturing complexity — which is why Si-anode cells dominate in
consumer electronics (life is short anyway) but only gradually entering
EV packs where 1000+ cycle life is required.

### A.17 NMC vs LFP pack — same kWh, different mass and cost

Two pack designs for a 75 kWh usable EV pack:

| Parameter | NMC/graphite | LFP/graphite |
|---|---|---|
| Cell energy density | ~200 Wh/kg | ~140 Wh/kg |
| Pack overhead | ~35% | ~35% |
| Pack-level Wh/kg | ~150 | ~105 |
| Cell mass needed | 75,000/150 ≈ 500 kg | 75,000/105 ≈ 714 kg |
| Cycle life | ~1500 cycles | ~4000 cycles |
| Fast-charge ability | moderate | excellent |
| Thermal stability | moderate | superior |

The LFP pack is ~40% heavier — acceptable for sedans, problematic for
long-range/lightweight EVs. The NMC pack costs more per kWh in cathode
material but less in cooling/structural mass. The decisive economic
factor for stationary storage is different: at 300 cycles/yr, an NMC
pack hits 80% SOH in ~5 years while LFP lasts ~13 years (A.6) — per
cycle delivered, LFP is roughly 2–3× cheaper despite lower energy
density. This is why grid projects overwhelmingly choose LFP while EVs
remain split — the application, not the chemistry, decides.

### A.18 VRFB vs Li-ion lifecycle cost — a worked comparison

Same 4-hour, 10 MWh storage task:

- **Li-ion (LFP)**: round-trip η_E ≈ 94%, calendar life ~10–15 yr,
  throughput-limited warranty ~3000 cycles.
- **VRFB**: η_E ≈ 85%, cycle life >10,000 claimed, calendar life
  ~20+ yr, but electrolyte (vanadium) is a large upfront material
  cost and system energy density ~20 Wh/L → ~500 m³ tank farm for
  10 MWh (10,000 kWh / 20 Wh/L).

Annual arbitrage margin (A.15 method): at $40/MWh spread,
10 MWh × 365 cycles × $38/MWh ≈ $139k/yr gross for Li-ion vs
~$127k/yr for VRFB. Over 15 years the VRFB survives (lithium would
need replacement ~year 10–13), but its electrolyte tank capital is
2–4× the Li-ion container cost per kWh installed (unverified —
project-specific). The crossover: for daily cycling <10 yr, Li-ion
wins on efficiency and footprint; for >15 yr continuous cycling or
safety-critical installations (no thermal runaway), VRFB's cycle life
and non-flammable electrolyte win. This is the actual decision
frontier for long-duration storage — not energy density but
**levelized cost per discharged MWh over the project life**.

### A.19 Mobility fuel-cell stack sizing — a worked example

A PEMFC stack for a mid-size vehicle needs ~100 kW net electrical
output. At a practical power density of ~1.0–1.5 W/cm² of active area
(typical for automotive MEAs at ~1.5–2 A/cm² and ~0.65–0.7 V):

    Active area = 100,000 W / 1.2 W/cm² ≈ 83,000 cm² ≈ 8.3 m²

A typical MEA active area per cell ~400 cm² → ~210 cells in series.
At ~0.65 V/cell under load: stack voltage ≈ 210×0.65 ≈ 137 V DC —
consistent with real 300–400 V systems using DC-DC boost. Platinum
loading ~0.025–0.05 mg/cm² total (anode+cathode, modern low-PGM
meets; unverified):

    Pt mass = 83,000 cm² × 0.04 mg/cm² ≈ 3.3 g Pt per vehicle

~$150–300 of platinum per stack at ~$50–90/g (volatile; unverified) —
the PGM cost problem quantified: it is small per vehicle but
concentrated at scale (1M vehicles/yr → 3.3 t Pt/yr). Hydrogen
consumption: at 50% system efficiency (A.10), 100 kW electrical needs
200 kW chemical = 200 kJ/s ÷ 120 MJ/kg = ~6 g/s = ~22 kg H₂/hour —
a 5–6 kg tank gives ~15 min of full-power driving or ~400–600 km of
real-world range at partial load, matching published vehicle data
(Mirai-class, unverified for current model).

### A.20 Lithium plating onset — a temperature-rate check

Li plating occurs when the anode potential drops below 0 V vs Li/Li⁺
locally — typically at low temperature (slow intercalation kinetics)
and/or high charge rate (surface Li⁺ flux exceeds diffusion into
graphite). A screening rule from the literature (unverified — see
D028 for the electrochemical basis): plating risk rises sharply below
~10–15 °C at 1C charging for graphite/NMC cells. Quantitative check:
for a 75 Ah cell at 1C = 75 A, the surface overpotential from charge
transfer is η ≈ b·log(i/i₀); with graphite i₀ ~ 10⁻⁴–10⁻³ A/cm² and
b ~ 30–50 mV/dec, η is tens of mV — small at 25 °C but the exchange
current collapses ~10× per 20–30 °C drop (Arrhenius), so the same 75 A
at 0 °C can drive the surface below plating potential. This is why
BMS derates charge current in the cold (the "cold-weather charging
curve" in EVs is literally this electrochemistry made visible) and why
preheating the pack to ~20–25 °C before fast charging restores
rate capability — the energy spent heating (~0.5–2 kWh for a 500 kg
pack, order-of-magnitude) is repaid in charging speed and plating
avoidance.

### A.21 Lead-acid vs Li-ion for stationary backup — a worked comparison

A 500 kWh backup power system, 4-hour discharge (125 kW):

- **VRLA lead-acid**: ~30–40 Wh/kg cell level, ~70–80% round-trip,
  ~500–1000 cycles, calendar life ~3–5 yr, cost ~$150–300/kWh.
- **LFP**: ~140 Wh/kg, ~94% round-trip, ~3000+ cycles, ~10–15 yr,
  cost ~$150–400/kWh (installed, market-dependent — unverified).

Mass: lead-acid needs ~15 tonnes of batteries; LFP ~3.5 tonnes.
Lifecycle: over 12 years lead-acid needs ~3 replacements (~$135k–270k
total for the energy capacity) vs one LFP install. Even at equal
installed cost, LFP wins on footprint and replacement downtime for
new builds; lead-acid survives only where extreme low cost, wide
-temperature tolerance, or recycling infrastructure dominates. This
is the same arithmetic that moved telecom and UPS markets to Li-ion
over the last decade — and why "lead-acid is dead" is wrong only
for the most cost-sensitive, low-cycling niches.

### A.22 DC fast-charge energy check — what 350 kW actually means

A 75 kWh pack at 350 kW DC fast charging: C-rate = 350/75 ≈ 4.7C —
deep into the fast-charge regime that most NMC packs restrict to low
SOC and moderate temperature. Energy delivered in 15 min ≈
350 kW × 0.25 h ≈ 87.5 kWh — but tapering means real-world 10–80%
charging takes ~20–30 min. The electrochemical cost: at 4.7C the
anode surface flux is ~5× the 1C design point, so plating risk (A.20)
and cathode cracking accelerate; manufacturers therefore limit
sustained fast-charge throughput to ~100–200 full-equivalent cycles
before warranty-relevant degradation (unverified — OEM-specific).
The infrastructure math: a 350 kW dispenser at 95% uptime delivers
~3 MWh/day; a 10-stall site moves ~30 MWh/day ≈ ~500 EV charges —
which is why DCFC sites are sized by *daily energy throughput*, not
peak kW, and why battery-buffered dispensers (which shave the peak
and let the grid connection stay small) are an active design trend.

### A.23 Second-life economics — retired EV pack as grid storage

An EV pack retired at ~70–80% SOH still holds most of its energy; the
question is whether the residual value beats new LFP. Worked example:

- Retired 75 kWh NMC pack at 75% SOH → ~56 kWh usable.
- Second-life applications tolerate lower energy density (stationary
  footprint is cheap) and lower cycle life (fewer cycles needed).
- New LFP system cost ~$150–300/kWh installed; second-life pack cost
  after remanufacturing (testing, re-packaging, new BMS) ~$80–150/kWh
  (unverified — emerging market).

Value check: the retired pack must be sorted, tested for internal
resistance and capacity uniformity (mismatched cells limit usable
capacity to the weakest parallel string), and re-warrantied — the
remanufacturing cost is the gate. Where it works: telecom backup,
behind-the-meter storage, and microgrids with modest cycle counts.
Where it fails: applications needing >2000 more cycles, because the
retired NMC cathode is already halfway through its fade curve (A.12
projection: if it fades 0.06%/cycle-cycle-equivalent, another 1500
cycles takes it to ~65% — still usable for backup but not for daily
cycling). The emerging consensus: second-life is a niche, not a
business — the pack's residual energy is worth less than the testing
and liability costs unless the application is forgiving.

### A.24 Takeaway

Battery performance numbers fall out of three lines of arithmetic:
storage (Q = nF/M per gram of active material), voltage (set by the
chemical-potential difference between host structures), and overhead
(inactive mass, electrolyte, hardware, BMS margin). Any datasheet number
can be sanity-checked against these — a "cell" claiming 400 Wh/kg at
3.7 V would need ~108 mAh/g of combined active-material utilization,
which is plausible for Si-anode/NMC designs but not for graphite/NMC.


## Appendix B — Additional worked examples and case studies (v0.4)

### B.1 Series–parallel pack configuration — a worked cell-count design

Design a traction pack from a 21700-format NMC cell: 3.6 V nominal
(4.2 V full, 2.5 V empty), 5.0 Ah → 18 Wh per cell (illustrative;
unverified). Target: 100 kWh usable at ~400 V nominal.

Step 1 — series count for voltage: 400 V / 3.6 V ≈ 111 cells in series
(typical packs use 96–110s to keep max charge voltage under ~460 V
BMS limits). Step 2 — total cells for energy:

    N_cells = 100,000 Wh / 18 Wh ≈ 5,556 cells
    N_parallel = 5,556 / 111 ≈ 50 strings

Pack = 50p111s = 5,550 cells. Step 3 — mass and gravimetric density:
a 21700 cell masses ~70 g (unverified) → cells alone ≈ 389 kg; with
housing, busbars, BMS, thermal hardware at ~1.25–1.35× overhead →
~490–525 kg → ~190–205 Wh·kg⁻¹ pack-level. That is consistent with
real-world packs (~180–220 Wh/kg, unverified) and illustrates why the
cell-to-pack gap (~250 Wh/kg cell vs ~200 Wh/kg pack) is structural —
every kg of non-active material dilutes the chemistry.

Step 4 — current and loss check at 1C (100 kW discharge): pack current
= 50 strings × 5 A = 250 A. With cell DCIR ≈ 20 mΩ (unverified for
this format), string resistance = 111 × 20 mΩ = 2.22 Ω, pack
resistance = 2.22/50 ≈ 44 mΩ → I²R loss = 250² × 0.044 ≈ 2.8 kW,
i.e. ~2.8% of discharge power — the same order as real packs
(2–5%). The B.1 lesson: pack design is three constraints solved
simultaneously — voltage fixes series count, energy fixes total cell
count, and resistance/thermal limits fix how much of that count can be
used at high power. A "100 kWh" pack that cannot deliver its power at
cold temperature (A.20's plating boundary) is a different product
from the same cells.

### B.2 Coulomb-counting SOC — the integrator and its error budget

SOC estimation by integrating current is the standard BMS algorithm:

    SOC(t) = SOC(t_0) − (1/Q_nominal)·∫ I(t)·dt  (+ η corrections on charge)

Worked example: a 100 Ah pouch cell at SOC = 90% discharges at 0.5C
(50 A) for 1.0 h, rests 2 h, then discharges again. Removed charge =
50 Ah → naive SOC = 40%. Corrections that matter in practice:

    (i)  Coulombic efficiency: on charge, η_c ≈ 0.995 means 100 Ah
         into the terminals stores only ~99.5 Ah — SOC must be
         integrated on stored charge, not terminal charge.
    (ii) Capacity fade: if the cell has aged from 100 → 95 Ah nominal,
         a BMS still dividing by 100 Ah reports SOC high by up to
         ~5% at full charge — which is exactly why BMS firmware
         periodically recalibrates against a full charge/discharge
         voltage signature or a learned capacity.
    (iii) Current-sensor bias: ±0.5% full-scale on a 200 A shunt is
         ±1 A; over a 20 h drive that integrates to ±20 Ah — a
         ±20% SOC error if uncorrected. Offset calibration at rest
         (I = 0 known) is mandatory.

The flat-OCV-region problem is worst for LFP: its discharge curve
sits within ~3.20–3.30 V from ~20% to ~80% SOC, so voltage-based SOC
lookup has ±10–15% ambiguity there (unverified — chemistry dependent).
The practical answer is a fused estimator: coulomb counting between
OCV "anchor" points (usually at rest, >30 min after current stops),
with the OCV table used only where dV/dSOC is steep (near 0% and
100%). This is a filtering problem as much as an electrochemistry one
— the same family of estimation techniques used for fuel-cell
humidity and corrosion-potential monitoring elsewhere in this
corpus.

### B.3 PEMFC cathode air supply — stoichiometry and parasitic power

For a 100 kW_net PEMFC at ~55% stack efficiency (LHV basis,
unverified), the H₂ feed rate is set by energy balance:

    H₂ LHV input = 100/0.55 ≈ 182 kW
    Moles H₂ = 182,000 W / 241.9 kJ·mol⁻¹ (LHV of H₂ ≈ 120 MJ·kg⁻¹ ×
      2.016 g·mol⁻¹) ≈ 0.75 mol·s⁻¹
    O₂ consumed = ½ × 0.75 = 0.38 mol·s⁻¹

Cathode air supply runs at stoichiometric ratio λ ≈ 1.8–2.2 to avoid
oxygen starvation at the outlet (unverified — typical design value):

    Air required = 0.38 × 2.0 / 0.21 ≈ 3.6 mol·s⁻¹
                ≈ 88 L·s⁻¹ at 25 °C ≈ 315 m³·h⁻¹

That is ~3 m³ of air per second for a passenger-car-scale fuel cell —
the single largest auxiliary load. Compressor power (isentropic,
η_c ≈ 0.7, delivering ~2.5 bar absolute):

    T₂ = T₁(P₂/P₁)^((γ−1)/γ) = 298 × (2.5/1.013)^0.286 ≈ 384 K
    W ≈ ṅ·c_p·(T₂−T₁)/η_c = 3.6 × 29 × 86 / 0.7 ≈ 12.8 kW

≈13% of stack output — matching the real-world observation that air
management + humidification consume 15–25% of gross power (A.19 sized
the stack; this sizes its shadow). Water balance completes the
picture: overall cell reaction produces 0.75 mol H₂O·s⁻¹ ≈ 48.7 kg·h⁻¹
of product water, while the cathode *consumes* water in the membrane
transport direction at high load — net water must be removed at the
anode and added at the cathode in precisely balanced loops, which is
why PEMFC balance-of-plant is largely a water-management problem
dressed as a plumbing problem.

### B.4 VRFB sizing — energy from electrolyte volume

A vanadium redox flow battery stores energy in the *electrolyte*, not
the electrodes, so its capacity is set by tank volume and vanadium
concentration. Worked sizing for a 4 MWh / 1 MW (4 h) system:

    V(II)/V(III) and V(IV)/V(V) couples each transfer 1 e⁻ per V atom.
    Typical electrolyte: [V] ≈ 1.6 mol·L⁻¹ in each half (unverified —
    1.5–2.0 M is the commercial range).
    Charge per litre of *system* volume (0.5 L pos + 0.5 L neg):
      0.5 × 1.6 + 0.5 × 1.6 = 1.6 mol V → 1.6 mol e⁻
      Q = 1.6 × 26.8 Ah = 43 Ah per litre-pair... equivalently
      per litre of combined electrolyte ≈ 21.4 Ah·L⁻¹
    Cell voltage ≈ 1.4–1.5 V → chemical energy density ≈ 30–32 Wh·L⁻¹
    System-level (stacks, pumps, BOP, tanks) ≈ 15–22 Wh·L⁻¹ (unverified)

Volume for 4 MWh at 20 Wh·L⁻¹ ≈ 200 m³ of electrolyte — a tank farm,
versus ~16 m³ for an equivalent Li-ion system at ~250 Wh·L⁻¹. The
trade is duration: VRFB capacity scales linearly with tank volume at
nearly constant cost per kWh (just more electrolyte), while its power
scales with stack count at nearly constant cost per kW — decoupled,
which is exactly why flow batteries win at 4–10 h durations where
Li-ion's energy:power coupling becomes expensive. Round-trip efficiency
~70–75% (unverified) and 20+ year electrolyte life (no degradation
mechanism — the vanadium is just shuffled between oxidation states)
complete the picture; A.18 compared lifecycle cost, this sizes the
physical plant.

### B.5 Case study — DC fast-charge taper: why 350 kW is a curve, not a number

A 350 kW DC fast-charge session (A.22 sized the energy) is governed
by the anode's plating boundary (A.20). Worked taper for a 75 kWh
pack, 10–80% SOC window, cell-level limits (illustrative, unverified):

    Phase 1 (10–50% SOC): 350 kW constant — anode potential safely
      negative of plating, cell ΔT rise acceptable.
    Phase 2 (50–65%): taper to ~200 kW — anode overpotential rising,
      plating margin shrinking; current reduced to hold η_anode below
      the plating threshold.
    Phase 3 (65–80%): taper to ~80–100 kW — near the top of charge the
      anode potential is hardest to keep below plating; BMS blends
      reduced current with brief rest pulses that let the anode
      potential relax (the "pulse charging" strategy).

Energy delivered in the window: ~0.7 × 75 = 52.5 kWh. If phase 1
delivers ~40% of it at 350 kW (21 kWh → 3.6 min), phase 2 ~35% at
~180 kW avg (18 kWh → 6 min), phase 3 ~25% at ~90 kW avg
(13 kWh → 8.7 min): total ≈ 18–19 min — consistent with real-world
10–80% times of ~20–30 min for 350 kW-class vehicles (unverified).
The quantitative point: the advertised "350 kW" is a peak that exists
only in phase 1; the *average* power over the session is ~170 kW, and
the taper shape is dictated by the plating-onset boundary of A.20 —
a materials property (anode formulation, electrolyte additives like
VC/FEC that raise the plating threshold) sets the charging curve more
than the charger does. This is the same frontier-vs-BOP theme as B.3:
the electrochemistry sets the envelope, the electronics track it.

### B.6 Case study — behind-the-meter peak shaving: sizing storage from a load duration curve

A facility pays demand charges on its monthly peak kW and energy charges
per kWh. Storage is sized by the load duration curve — the fraction of
hours the load exceeds a threshold. Worked example (illustrative):

    Facility average load 400 kW; monthly peak 900 kW sustained for
    ~40 h/month (the top ~5% of hours). Demand charge $15/kW-month,
    energy arbitrage spread $0.08/kWh.

Option A — shave the peak: a battery must cover the *energy* of the
peak window, not just its power. If the top-40-hour window averages
700 kW of shaveable load (i.e., storage supplies 700 kW while the
grid sees 200 kW), energy required ≈ 700 kW × 40 h = 28 MWh — but that
is a huge battery. More realistically, shave only the top 10 hours to
600 kW peak: storage power 300 kW, energy ≈ 300 kW × ~6 h effective =
1.8 MWh. At LFP system cost ~$150/kWh installed (unverified) →
~$270k capital. Annual benefit: demand-charge reduction
300 kW × $15 × 12 ≈ $54k/yr + arbitrage on ~1.8 MWh × 300 cycles ×
$0.08 × 0.9 (round-trip) ≈ $39k/yr → ~$93k/yr → simple payback ~3 yr
before degradation and augmentation. The load-duration-curve method
is the key move: you buy the *area under the top of the curve*, and
every kWh of battery only earns revenue in the few hours it actually
discharges — which is why duration (not just kWh) and cycle count per
year determine whether storage pays, and why the same 100 kWh pack is
a different product in a 1C EV (300+ cycles/yr) versus a 0.2C
behind-the-meter application (~300 shallow cycles/yr) — the degradation
trajectory of A.12 decides which one survives its warranty.

### B.7 Case study — sodium-ion vs lithium iron phosphate: the crossover arithmetic

Na-ion cells trade ~10–15% lower gravimetric/volumetric energy density
for the absence of lithium (unverified — depends on hard-carbon anode
and layered-oxide cathode choices). The crossover is a materials-cost
and supply-chain calculation, not a performance one:

    Li-ion cell materials: Li₂CO₃-equivalent lithium content ~0.05–0.1
      kg per kWh cell (unverified); at Li₂CO₃ ~$15–20/kg (unverified)
      the lithium cost contribution is ~$1–2/kWh — small today but
      exposed to ~10× price swings.
    Na-ion: sodium ~$0.3/kg, hard carbon anode ~$5–10/kg (unverified),
      cathode often Prussian-white or layered oxide — cell cost target
      parity with LFP by ~2025–2030 (manufacturer claims, unverified).

Where Na-ion wins on paper: (i) stationary storage where energy density
is irrelevant and cycle/calendar life dominate — Na-ion cathodes show
flatter voltage curves and no thermal-runaway chemistry comparable to
NMC; (ii) cold climates — Na-ion retains more capacity at −20 °C than
LFP (unverified, chemistry dependent); (iii) supply-chain security —
no lithium, cobalt, or nickel dependence. Where it loses: EV range
(every Wh/kg and Wh/L counts) and fast-charge capability (hard-carbon
anodes have slower kinetics). The quantitative frame is the same as
every comparison in this treatise: write the cost-per-kWh-throughput
and the degradation-per-cycle for each chemistry under *your* duty
cycle, and let the arithmetic — not the headline Wh/kg — pick the
winner. Second-life implications are notable: a Na-ion pack retired at
~80% SOH faces a smaller residual-value pool than NMC (A.23) because
the stationary market it would serve is itself being contested by new
Na-ion and LFP builds.
