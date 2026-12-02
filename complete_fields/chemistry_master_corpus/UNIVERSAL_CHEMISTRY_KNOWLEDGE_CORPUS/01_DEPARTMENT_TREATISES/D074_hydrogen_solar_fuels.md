---
title: "D074 — Hydrogen, Solar Fuels, and Electrocatalytic Water Splitting"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D074_hydrogen_solar_fuels.md
document_type: document
last_reviewed: 2026-11-25
---
# D074 — Hydrogen, Solar Fuels, and Electrocatalytic Water Splitting

- Domain ID: D074
- Department: XV — Electrochemical, Energy and Industrial Processes
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: Appendix B — PEM cell-voltage
  budget, LOHC toluene/MCH mass balance, solar-to-hydrogen STH chain,
  electrolysis water-demand case study, ASU nitrogen energy, SMR+CCS
  mass balance, and offshore-wind-to-ammonia export chain)
- Authoring agent: O
- Status: draft
- Cross-references: D004, D028, D029, D030, D036, D040, D071, D073, D075, D097

## 1. Scope and definition

This treatise covers the chemistry of hydrogen production, storage, and use,
together with the closely related field of solar fuels — fuels produced by
capturing solar energy in chemical bonds (H₂, CO, syngas, hydrocarbons,
ammonia). Topics include:

- Thermodynamics of water splitting and fuel-cell reactions
- Electrolysis: alkaline (AEL), proton-exchange membrane (PEM), anion-
  exchange membrane (AEM), and solid-oxide electrolysis (SOEC)
- Thermochemical and photoelectrochemical water splitting
- Steam methane reforming (SMR), partial oxidation, and biomass
  gasification as current industrial H₂ routes
- HER, OER, and CO₂ reduction electrocatalysis
- Solar fuels: photoelectrolysis, photocatalytic water splitting,
  artificial photosynthesis, and CO₂ reduction to fuels
- Fuel cells (covered in D073 from a storage perspective; here from the
  hydrogen-production side)
- Storage, transport, and safety of hydrogen

Fundamental electrochemistry (Nernst, kinetics, Tafel) is in D028;
heterogeneous catalysis fundamentals in D029; photochemistry in D030;
relevant materials in D038/D040.

## 2. Hydrogen: properties and significance

H₂ is the simplest element and the most energy-dense chemical fuel by mass:

- **LHV (lower heating value)**: 120 MJ/kg (HHV 142 MJ/kg) — approximately
  three times the LHV of gasoline (44 MJ/kg, unverified — check current
  values). By volume at STP, H₂ has only ~1/3 the energy density of
  natural gas.
- **Combustion**: 2 H₂ + O₂ → 2 H₂O(l), ΔH ≈ −286 kJ/mol (LHV basis
  −242 kJ/mol). Flame is nearly invisible; wide flammability range
  (4–75 vol% in air); low ignition energy (~0.02 mJ); buoyant (rises rapidly
  when leaked).
- **Production today**: >95% of global H₂ is from fossil sources — SMR
  of natural gas (~70%) and coal gasification (~25%) (unverified — check
  IEA/IRENA for current split). Green hydrogen (electrolysis powered by
  renewables) is growing but remains <1% of supply.

## 3. Thermodynamics of water splitting

### 3.1 The overall reaction

    2 H₂O(l) → 2 H₂(g) + O₂(g)     ΔG° = +237.1 kJ/mol (at 25 °C, 1 bar)
    2 H₂O(l) → 2 H₂(g) + O₂(g)     ΔH° = +285.8 kJ/mol

The reversible cell voltage:

    E° = −ΔG°/(nF) = −237130/(2 × 96485) = −1.229 V

The **thermoneutral voltage** (where electrical energy input equals
enthalpy of reaction):

    E_tn = ΔH°/(nF) = 285830/(2 × 96485) = 1.481 V

Below 1.481 V, the electrolysis absorbs heat from surroundings (endothermic
overall); above 1.481 V, excess electrical energy appears as heat. Practical
electrolyzers operate at 1.7–2.2 V due to overpotentials.

### 3.2 Half-reactions

Alkaline/neutral media:

    Cathode (HER): 2 H₂O + 2e⁻ → H₂ + 2OH⁻    E° = −0.828 V vs SHE
    Anode (OER):   4OH⁻ → O₂ + 2H₂O + 4e⁻     E° = +0.401 V vs SHE

Acidic media:

    Cathode (HER): 2H⁺ + 2e⁻ → H₂             E° = 0.000 V vs SHE
    Anode (OER):   2H₂O → O₄ + 4H⁺ + 4e⁻       E° = +1.229 V vs SHE

### 3.3 Nernst equation for water splitting

At non-standard conditions, the reversible voltage depends on pH, partial
pressures, and temperature. For alkaline electrolysis:

    E = E° − (RT/nF) ln [p_H₂ · p_OH⁻² / p_O₂ · a_H₂O²]

Higher temperature reduces the thermodynamic voltage (~1.18 V at 100 °C,
unverified — check temperature dependence tables) but increases material
challenges.

## 4. Electrolysis technologies

### 4.1 Alkaline water electrolysis (AEL)

The most mature technology (>100 years). KOH electrolyte (20–30 wt%),
Ni-based electrodes (Ni, NiFe, NiMo alloys for HER; Ni, NiCo, NiFe for
OER), asbestos or newer diaphragm separators. Operates at 60–80 °C,
1–30 bar. Efficiency ~60–70% (HHV basis). Advantages: low cost,
long lifetime, no precious metals. Disadvantages: lower current density,
KOH management, cannot operate at low load efficiently, gas crossover.

### 4.2 Proton-exchange membrane electrolysis (PEM)

Uses a solid polymer electrolyte (Nafion) — protons conduct through the
membrane; only water and protons cross. Operates at 50–80 °C,
up to ~30 bar differential. Iridium and platinum catalysts required at
anode and cathode respectively. Advantages: high current density
(1–3 A/cm² vs 0.2–0.4 for AEL), fast response to renewables, compact,
pure H₂ output, high pressure. Disadvantages: expensive catalysts and
membrane, shorter lifetime than AEL, sensitivity to impurities.

    Anode: 2H₂O → O₂ + 4H⁺ + 4e⁻     (IrO₂ catalyst)
    Cathode: 4H⁺ + 4e⁻ → 2H₂         (Pt/C catalyst)

### 4.3 Anion-exchange membrane electrolysis (AEM)

Emerging technology using an anion-conducting polymer membrane. OH⁻ ions
carry charge; operates in alkaline or neutral conditions. Enables non-
precious metal catalysts (Ni, Fe, Co) at both electrodes. Still in early
commercial stage; lifetime and conductivity challenges remain.

### 4.4 Solid-oxide electrolysis (SOEC)

Uses a ceramic oxide electrolyte (YSZ or ceria-based) operating at
600–850 °C. Steam is fed to the cathode; O²⁻ ions conduct through the
electrolyte to the anode where O₂ is released. Advantages: highest
efficiency when coupled with waste heat (can operate below thermoneutral
voltage using heat), produces H₂ and O₂ separately at high temperature,
can co-electrolyze CO₂ to CO. Disadvantages: high operating temperature,
thermal cycling degradation, slower startup.

    Cathode: H₂O + 2e⁻ → H₂ + O²⁻
    Anode:   O²⁻ → ½O₂ + 2e⁻

### 4.5 Comparison

| Technology | T (°C) | Current density (A/cm²) | Catalyst | Maturity |
|---|---|---|---|---|
| AEL | 60–80 | 0.2–0.6 | Ni-based | Commercial |
| PEM | 50–80 | 1–3 | Pt/Ir | Commercial |
| AEM | 40–80 | 0.1–1 | Ni/Co/Fe | Early commercial |
| SOEC | 600–850 | 0.5–2 | Ni/cerium | Demonstration |

**Case-study note — technology selection for a solar-coupled plant.**
A 100 MW electrolyzer sited next to a solar farm faces a specific duty
cycle: full output for ~4–6 h/day, near-zero at night, ramps at dawn/
dusk. Three constraints decide the technology: (i) *turndown* — AEL
units lose efficiency badly below ~20–40% load and cannot cold-start
quickly, while PEM stacks respond in seconds and tolerate frequent
cycling; (ii) *pressure* — PEM produces H₂ at up to ~30 bar,
compressing savings downstream; (iii) *lifetime vs capex* — AEL stacks
last 60,000–100,000 h but need periodic diaphragm/KOH maintenance,
while PEM stacks need membrane and catalyst replacement on shorter
intervals. The emerging answer is hybrid: AEL for the baseload
night-time/wind component and PEM for the solar-following peaking
component — but the simpler answer for most projects is PEM when
renewable coupling dominates, AEL when cheap grid power or industrial
waste heat is available. SOEC remains attractive only where high-grade
waste heat (e.g., steel, cement, nuclear) is co-located, because its
600–850 °C operation is incompatible with distributed solar.

## 5. Thermochemical and other hydrogen production routes

### 5.1 Steam methane reforming (SMR)

The dominant industrial H₂ route (~70% of global supply). Two steps:

    Step 1 (reforming):  CH₄ + H₂O → CO + 3H₂    ΔH° = +206 kJ/mol (endothermic)
    Step 2 (water-gas shift): CO + H₂O → CO₂ + H₂  ΔH° = −41 kJ/mol (exothermic)

Overall: CH₄ + 2H₂O → CO₂ + 4H₂, ΔH° ≈ +165 kJ/mol.

Conditions: Ni catalyst on alumina, 700–1000 °C, 20–40 bar. The WGS
reaction is typically run in two stages (high-temperature shift over FeCr,
then low-temperature shift over Cu/ZnO) to maximize H₂ yield. CO₂ is
captured or vented; "blue hydrogen" = SMR + CCS; "grey hydrogen" = SMR
without CCS.

### 5.2 Partial oxidation of methane (POX)

    CH₄ + ½O₂ → CO + 2H₂    ΔH° = −36 kJ/mol (exothermic)

Operates at ~1300–1500 °C, no catalyst required, produces syngas (CO + H₂)
rather than pure H₂. Autothermal reforming combines SMR and POX.

### 5.3 Coal gasification

    C + H₂O → CO + H₂    (gasification)
    CO + H₂O → CO₂ + H₂  (water-gas shift)

High-temperature (1200–1600 °C) gasification of coal or biomass produces
syngas; shift converts to H₂. Coal gasification is the second-largest
industrial H₂ source.

### 5.4 Biomass gasification and pyrolysis

Biomass (wood, agricultural waste, energy crops) gasified with steam/oxygen
produces syngas → H₂ after shift and cleanup. Pyrolysis produces bio-oil
which can be reformed. Lower H₂ yields than fossil routes but renewable.

### 5.5 Photoelectrochemical (PEC) and photocatalytic water splitting

Direct solar-to-hydrogen using semiconductor photoelectrodes or
photocatalyst suspensions:

    Photoanode:  H₂O + hν → ½O₂ + 2H⁺ + 2e⁻
    Photocathode: 2H⁺ + 2e⁻ → H₂

Requires a semiconductor with bandgap ~1.6–2.0 eV that straddles the
water redox potentials and is stable in aqueous solution. BiVO₄ (bandgap
~2.4 eV) is a leading photoanode candidate; Si, GaAs, and perovskites
are under investigation. STH (solar-to-hydrogen) efficiency is the key
metric; state-of-the-art PEC devices reach ~15–20% STH in laboratory
(unverified — check NREL records for current records).

### 5.6 Thermochemical water splitting

Two-step or multi-step thermochemical cycles use heat (often concentrated
solar or nuclear) to split water without direct electrolysis:

    Example (sulfur-iodine cycle, Ispra process):
    Step 1: H₂SO₄ → SO₂ + H₂O + ½O₂   (850 °C)
    Step 2: 2HI → H₂ + I₂             (450 °C)
    Step 3: SO₂ + I₂ + 2H₂O → 2HI + H₂SO₄   (120 °C)

Other cycles: hybrid sulfur, cerium oxide (CeO₂) redox, zinc oxide (ZnO)
dissociation. Challenges: high temperatures, corrosive intermediates,
material stability, and system complexity. No commercial deployment yet.

## 6. Electrocatalysis: HER, OER, and CO₂RR

### 6.1 Hydrogen evolution reaction (HER)

The cathodic half-reaction in electrolysis (and anodic in fuel cells).
Mechanism in acid:

    Volmer step:  H⁺ + e⁻ + * → H*      (discharge)
    Heyrovsky step: H* + H⁺ + e⁻ → H₂ + *   (electrochemical desorption)
    Tafel step:   2H* → H₂ + 2*         (chemical desorption)

In alkaline, the Volmer step is 2H₂O + 2e⁻ → H₂ + 2OH⁻. HER is facile on
Pt (exchange current density ~10⁻³ A/cm², the benchmark); Ni and NiMo
are good alkaline catalysts; non-precious catalysts (MoS₂, Ni₂P, single-
atom catalysts) are active research areas.

### 6.2 Oxygen evolution reaction (OER)

The bottleneck in water electrolysis — sluggish 4-electron, 4-proton
coupled reaction:

    2H₂O → O₂ + 4H⁺ + 4e⁻     E° = +1.229 V vs SHE

Mechanism (acidic, simplified):

    * + H₂O → *OH + H⁺ + e⁻
    *OH + H₂O → *O + H⁺ + e⁻
    *O + H₂O → *OOH + H⁺ + e⁻
    *OOH → O₂ + H⁺ + e⁻ + *

IrO₂ and RuO₂ are the best acidic OER catalysts but expensive and scarce.
NiFe oxyhydroxides (NiFeOOH) are excellent alkaline OER catalysts —
Earth-abundant and highly active. Perovskites (LaCoO₃, LaNiO₃), spinels
(Co₃O₄), and single-atom catalysts are under investigation. OER overpotential
at 10 mA/cm² is typically 200–350 mV for good catalysts.

### 6.3 CO₂ reduction reaction (CO₂RR)

Electrochemical reduction of CO₂ to fuels and chemicals:

    CO₂ + 2H⁺ + 2e⁻ → CO + H₂O           (CO production)
    CO₂ + 6H⁺ + 6e⁻ → CH₃OH + H₂O        (methanol)
    2CO₂ + 12H⁺ + 12e⁻ → C₂H₄ + 4H₂O     (ethylene)
    CO₂ + 8H⁺ + 8e⁻ → CH₄ + 2H₂O         (methane)

Product selectivity depends on catalyst: Au/Ag → CO; Cu → C₂+ products
(ethylene, ethanol, propanol); Sn/Bi/In → formate; Ni/Co phthalocyanines →
CO. Challenges: competing HER, low Faradaic efficiency for desired products,
catalyst stability, and product separation. Cu-based catalysts achieve
>60% Faradaic efficiency to C₂+ products in optimized conditions
(unverified — check recent literature).

### 6.4 Nitrogen reduction reaction (NRR)

    N₂ + 6H⁺ + 6e⁻ → 2NH₃

Electrochemical ammonia synthesis as a potential alternative to
Haber–Bosch. Extremely challenging: N≡N triple bond is very strong
(945 kJ/mol), competing HER dominates, and NH₃ detection at trace levels
is difficult. Faradaic efficiencies >10% are rare and often questionable
due to contamination. Still a frontier research area.

## 7. Fuel cells (hydrogen side)

Covered in D073 from storage perspective; here the production-relevant
chemistry:

- **PEM fuel cells**: H₂ oxidized at anode (Pt catalyst), O₂ reduced at
  cathode (Pt or Pt-alloy). Efficiency ~40–60% electrical. Requires pure
  H₂ (<10 ppm CO). Vehicle applications.
- **Alkaline fuel cells**: Ni or Ag catalysts, KOH electrolyte. Space
  applications historically.
- **SOFC**: Ni-YSZ anode, perovskite cathode. Internal reforming of
  natural gas possible; high temperature enables co-electrolysis of
  H₂O + CO₂ → syngas.

## 8. Hydrogen storage and transport

- **Compressed gas**: 350–700 bar tanks for vehicles; ~5.7 wt% H₂ by
  mass achievable (DOE target ~5.5 wt% system-level).
- **Liquid H₂**: cryogenic at −253 °C; higher volumetric density but
  30% energy loss to liquefaction.
- **Metal hydrides**: reversible H₂ absorption (LaNi₅H₆, TiFeH₂, MgH₂);
  safe but heavy and slow kinetics.
- **Chemical carriers**: ammonia (NH₃), liquid organic hydrogen carriers
  (LOHCs like dibenzyltoluene), formic acid; enable transport using
  existing infrastructure.
- **Pipelines**: existing natural gas pipelines can carry up to ~20 vol%
  H₂ blend; pure H₂ pipelines require new materials (embrittlement).

**Case-study note — pipeline blending limits.** Blending H₂ into
natural-gas pipelines is the lowest-cost early infrastructure strategy,
but the ceiling is set by three constraints: (i) *materials* — H₂
embrittles high-strength steels; older pipelines with unknown steel
grade are limited to ~5–10% by volume before embrittlement risk rises
(unverified — depends on grade and operating history); (ii) *end-use*
— residential boilers and appliances tolerate only ~10–20% H₂ before
flame-speed and NOx effects matter; (iii) *measurement* — H₂'s low
density makes energy-content correction non-trivial; a 20 vol% blend
carries only ~3–4% of the energy (H₂'s volumetric energy density is
~30% of methane's). This is why "20% hydrogen blending" headlines
translate to single-digit energy contributions — the volumetric
penalty of A.17 working in reverse. Dedicated H₂ pipelines avoid all
three limits but must be built new or fully repurposed; the economic
threshold for dedicated pipelines is roughly >50% H₂ utilization along
the route, which is why early H₂ economies cluster around industrial
clusters and ports rather than diffuse distribution.

## 9. Solar fuels and artificial photosynthesis

Solar fuels aim to store solar energy in chemical bonds for use when the
sun is not shining. The general scheme:

    Sunlight + H₂O/CO₂ → Fuel + O₂

### 9.1 Photoelectrochemical (PEC) cells

A semiconductor photoelectrode absorbs light, generates electron-hole
pairs, and drives water splitting or CO₂ reduction. The semiconductor
must have: (a) bandgap matching solar spectrum (1.6–2.2 eV ideal for
single junction, ~1.0–1.6 eV for tandem), (b) band edges straddling the
redox potentials, (c) stability in aqueous electrolyte, (d) high charge
carrier mobility.

- **Photoanodes**: BiVO₄ (2.4 eV, stable, moderate efficiency), Fe₂O₃
  (2.1 eV, very stable but poor charge transport), WO₃, Ta₃N₅.
- **Photocathodes**: Si, GaAs, Cu₂O (unstable), perovskites.
- **Tandem cells**: two semiconductors stacked to use more of the solar
  spectrum; record STH efficiencies ~20% in lab (unverified — check NREL).

### 9.2 Photocatalytic powder systems

Semiconductor powders suspended in water with sacrificial reagents or
co-catalysts (Pt for HER, Co-Pi for OER). Lower efficiency than PEC but
simpler. SrTiO₃, Ta₃N₅, g-C₃N₄ are common photocatalysts. Z-scheme
heterojunctions mimic natural photosynthesis for overall water splitting.

### 9.3 CO₂ reduction to solar fuels

Photocatalytic or electrochemical CO₂RR to CO, formate, methanol,
ethylene, ethanol. Same catalyst challenges as electrochemical CO₂RR
(§6.3) but powered by sunlight instead of grid electricity.

### 9.4 Thermochemical solar fuels

Concentrated solar heat drives endothermic reactions:

    H₂O + CO₂ → CO + H₂ (reverse water-gas shift, RWGS) at ~800–1000 °C
    H₂O → H₂ + ½O₂ at very high T (thermolysis)

Solar thermochemical cycles (e.g., ZnO/Zn, CeO₂/Ce₂O₃) use redox materials
to split water at moderate temperatures. All remain pre-commercial.

## 10. Haber–Bosch and the nitrogen connection

Haber–Bosch (covered in D036/D072 as industrial process) is relevant here
as it consumes ~1–2% of global energy and produces H₂-consuming ammonia:

    N₂ + 3H₂ → 2NH₃   ΔH° = −92 kJ/mol

Green ammonia (H₂ from electrolysis + N₂ from air separation) is a proposed
hydrogen carrier and fertilizer feedstock. The reverse — using ammonia as
H₂ carrier and cracking it back — is under development.

**Case-study note — green ammonia project economics.** A wind-powered
green-ammonia plant couples three capital-intensive units: electrolyzer
(~$700–1500/kW, A.13), air-separation unit for N₂ (~$200–400/t-day NH₃,
unverified), and Haber–Bosch loop (~$1–2B for a 1 Mt/yr plant class,
unverified). The product is fungible with grey ammonia (~$300–600/t
historical range; highly volatile — check current markets), so the
project only works if the green premium is monetized: carbon credits,
offtake agreements with premium buyers (fertilizer decarbonization,
shipping fuel pilots), or policy mandates. The H₂ cost floor from A.13
(~$3.5–6/kg at solar capacity factors) propagates to ~$600–1000/t NH₃
before N₂ and synthesis costs — above grey parity. The strategic
appeal is not cost but *optionality*: the same electrolyzer produces
H₂ for fuel cells, ammonia for fertilizer, or methanol for shipping —
whichever market pays. This is the "hydrogen hub" logic made concrete:
ammonia is valuable not because it is the best carrier but because it
has an existing global market.

## 11. Safety

Key safety considerations include:

- **Flammability**: H₂ has wide flammability range and low ignition energy;
  invisible flame; requires leak detection and ventilation.
- **Embrittlement**: H₂ diffuses into steel and causes hydrogen embrittlement;
  pipeline and vessel materials must be selected carefully.
- **High pressure**: compressed H₂ at 350–700 bar requires specialized
  tanks (Type III/IV carbon fiber composites).
- **Cryogenic hazards**: liquid H₂ at −253 °C causes severe cold burns;
  boil-off management required.
- **Electrolyzer safety**: H₂/O₂ crossover in electrolyzers can form
  explosive mixtures; interlocks and purge systems required.

**Case-study note — the 2019/2020 Norway H₂ station explosion.** A
hydrogen refueling station in Norway suffered an explosion during
filling when H₂ released at high pressure ignited. The investigation
highlighted three issues this treatise's safety section anticipates:
(i) the venting system released H₂ at high pressure rather than through
a designed flare/safe-dispersion path; (ii) the dispensing hose
connection lacked adequate pressure-relief and leak detection; (iii)
the station's ventilation did not account for H₂'s buoyancy — the gas
accumulated near the ceiling where it found an ignition source.
The generalizable lesson: H₂ safety is dominated by *dispersion and
detection*, not by the fuel's chemistry — its wide flammability range
(4–75%) means any confined accumulation is potentially explosive, and
its buoyancy means the dangerous zone is above, not at floor level.
This is why modern H₂ stations use explosion-proof electrical zones,
continuous H₂ sensors at multiple heights, and passive venting designed
for upward gas release.

## 12. Cross-disciplinary connections

- **D028** — fundamental electrochemistry (Nernst, Tafel kinetics).
- **D029** — heterogeneous catalysis for HER/OER/CO₂RR.
- **D030** — photochemistry for PEC and photocatalytic systems.
- **D073** — batteries and fuel cells as complementary storage/conversion.
- **D075** — corrosion in electrolyzers, fuel cells, and H₂ infrastructure.
- **D036** — industrial processes (SMR, Haber–Bosch, gasification).
- **D040** — materials for electrolyzers, fuel cells, and storage.

## 13. Frontier research

- **Earth-abundant catalysts**: replacing Pt and Ir with NiFe, CoP, MoS₂,
  single-atom catalysts for HER/OER.
- **High-current-density PEM**: pushing PEM electrolyzers to >3 A/cm²
  for direct coupling with renewables.
- **CO₂ electrolysis scale-up**: moving from lab-scale H-cells to
  industrial electrolyzers; product separation and purification.
- **Solar-to-fuel efficiency**: tandem PEC cells approaching 20% STH;
  photocatalyst stability improvements.
- **Green hydrogen cost**: targeting <$2/kg by 2030 (DOE goal) through
  electrolyzer cost reduction and renewable electricity cost decline.
- **Hydrogen blending**: natural gas pipeline blending for gradual
  infrastructure transition.

## 14. Synthesis

Hydrogen is the simplest fuel and the most versatile energy carrier, but
its production is still dominated by fossil fuels. The transition to green
hydrogen requires solving three coupled problems: cheap renewable
electricity, efficient and durable electrolyzers, and safe storage/transport
infrastructure. The science spans thermodynamics (water splitting
voltage), kinetics (HER/OER catalysis), materials (membranes, catalysts,
electrodes), and engineering (system integration, safety). Solar fuels
extend the same principles to direct sunlight-to-chemical conversion,
closing the loop on a fully renewable energy system.

## 15. Glossary

- **HER**: hydrogen evolution reaction; cathodic water splitting.
- **OER**: oxygen evolution reaction; anodic water splitting.
- **CO₂RR**: CO₂ reduction reaction; electrochemical CO₂ to fuels.
- **NRR**: nitrogen reduction reaction; electrochemical NH₃ synthesis.
- **PEM**: proton exchange membrane; solid polymer electrolyte.
- **AEM**: anion exchange membrane; anion-conducting polymer electrolyte.
- **SOEC**: solid oxide electrolysis cell; high-temperature electrolysis.
- **SMR**: steam methane reforming; dominant industrial H₂ production.
- **WGS**: water-gas shift; CO + H₂O → CO₂ + H₂.
- **STH**: solar-to-hydrogen efficiency.
- **PEC**: photoelectrochemical; semiconductor-driven water splitting.
- **LOHC**: liquid organic hydrogen carrier.
- **HHV/LHV**: higher/lower heating value.
- **FARADAIC efficiency**: fraction of current producing desired product.
- **SYNGAS**: synthesis gas; CO + H₂ mixture.
- **RWGS**: reverse water-gas shift; CO₂ + H₂ → CO + H₂O.

## 16. Bibliography (foundational, not exhaustive)

- Bard, A. J., Faulkner, L. R. *Electrochemical Methods*, 2nd ed., Wiley.
- Pletcher, D., Wills, R. *Industrial Electrochemistry*, 2nd ed., CRC Press.
- IEA. *The Future of Hydrogen* (2019) and subsequent reports.
- IRENA. *Green Hydrogen Cost Reduction* (2020) and updates.
- DOE Hydrogen Program. *Hydrogen Shot* targets ($1/kg by 2030).
- Nocera, D. G. et al. (2011). The artificial leaf. *Acc. Chem. Res.* 45,
  767–777.
- Hisatomi, T., Kubota, J., Domen, K. (2014). Recent advances in
  semiconductors for photocatalytic and photoelectrochemical water
  splitting. *Chem. Soc. Rev.* 43, 7520–7535.
- Walter, M. G. et al. (2010). Solar water splitting cells. *Chem. Rev.*
  110, 6446–6473.
- Seh, Z. W. et al. (2017). Combining theory and experiment in electrocatalysis.
  *Science* 355, eaad4998.
- Nitopi, S. et al. (2019). Progress and perspectives of electrochemical
  CO₂ reduction. *Chem. Rev.* 119, 7610–7672.
- Greenwood, N. N., Earnshaw, A. *Chemistry of the Elements*, 2nd ed.,
  Butterworth-Heinemann.
- Smil, V. *Energy and Civilization*, MIT Press; *Hydrogen Economy*,
  Islands Press.

## Appendix A — Worked electrolyzer efficiency analysis

The efficiency of an electrolyzer is a chain of three factors: the
thermodynamic voltage floor, the actual cell voltage (overpotentials +
IR losses), and the faradaic efficiency (fraction of current making H₂).
All examples use F = 96485 C/mol and H₂ molar mass 2.016 g/mol.

### A.1 Voltage breakdown and the efficiency ladder

For water splitting, the minimum electrical input per mole of H₂ is set
by the reversible voltage. At 25 °C:

    E_rev = 1.229 V (ΔG basis)
    E_tn  = 1.481 V (ΔH basis — thermoneutral)

At 80 °C (typical PEM/AEL operating point) the reversible voltage drops
to roughly 1.18 V (temperature dependence per standard tables;
unverified — check NIST/DOE values before quoting). A practical cell
runs at V_cell = E_rev + η_anode + η_cathode + iR, e.g.:

    PEM example: 1.18 + 0.35 (OER overpotential at ~2 A/cm²)
               + 0.05 (HER overpotential) + 0.32 (membrane + contact IR)
               ≈ 1.90 V

The **voltage efficiency** relative to thermoneutral operation is:

    η_V = E_tn(80°C)/V_cell ≈ 1.44/1.90 ≈ 0.76

(E_tn also falls slightly with T; ~1.44 V at 80 °C is approximate.)
This is the first major loss: ~24% of the electricity above the
thermoneutral point appears as waste heat.

### A.2 Energy consumption per kg H₂ — the key engineering number

Producing 1 kg H₂ requires 1000/2.016 ≈ 496 mol H₂; each mole needs 2
mol e⁻, i.e., charge Q = 496 × 2 × 96485 ≈ 9.57×10⁷ C ≈ 26.6 kAh.
At cell voltage V_cell and faradaic efficiency η_F (fraction of charge
making H₂ rather than O₂ crossover or side reactions):

    Energy = Q × V_cell / η_F   (Ah × V = Wh)

**PEM at 1.90 V, η_F = 0.96:**

    Energy = 26.6 kAh × 1.90 V / 0.96 ≈ 52.6 kWh per kg H₂

**AEL at 1.80 V, η_F = 0.995:**

    Energy = 26.6 × 1.80 / 0.995 ≈ 48.1 kWh per kg H₂

**SOEC at 1.30 V, η_F = 0.98, with heat input:**

    Electric only = 26.6 × 1.30 / 0.98 ≈ 35.3 kWh per kg H₂,
    but ~17 MJ/kg (~4.7 kWh/kg) of the reaction enthalpy is supplied as
    heat → effective total energy input ≈ 39–40 kWh/kg equivalent.
    (SOEC can run below thermoneutral voltage because waste heat supplies
    part of ΔH; this is its principal efficiency advantage.)

### A.3 Efficiency on an LHV/HHV basis

H₂ lower heating value ≈ 120 MJ/kg ≈ 33.3 kWh/kg (HHV ≈ 39.4 kWh/kg).

    η_LHV = 33.3 / (kWh_electric per kg H₂)

- PEM 1.90 V: η_LHV = 33.3/52.6 ≈ 63%
- AEL 1.80 V: η_LHV = 33.3/48.1 ≈ 69%
- SOEC 1.30 V + heat: electricity-only basis gives 33.3/35.3 ≈ 94%,
  but this exceeds what pure electricity can deliver — the missing
  energy comes in as heat, so the correct figure is total-energy
  efficiency ≈ 85–90% (HHV basis ~75–80%). Do not quote >100%.

These figures align with published electrolyzer efficiency ranges:
AEL ~65–70%, PEM ~60–67% (system level, HHV/LHV conventions differ —
always state which).

### A.4 Worked example: sizing an electrolyzer for a renewable plant

Goal: produce 1,000 kg H₂/day (~45 MW chemical LHV output).

Using PEM at 52.6 kWh/kg:

    Electrical input = 1000 × 52.6 = 52,600 kWh/day ≈ 2.19 MW average

At current density 2 A/cm² and cell voltage 1.9 V, power density per
cell area = 2 × 1.9 = 3.8 W/cm² = 38 kW/m² of active cell area.
Required active area:

    A = 2.19 MW / 38 kW/m² ≈ 58 m² of membrane active area

A commercial PEM stack of ~1 m² active area per stack thus needs
~60 stacks (or fewer, larger stacks) for this duty — the active-area
figure excludes manifolds, cooling, and gas handling. This illustrates
why electrolyzer cost scales with membrane area and why current
density (power density) is the key lever: pushing PEM to 3 A/cm² cuts
required area by a third.

### A.5 Faradaic efficiency losses — where the current goes

η_F < 1 arises from:

- **Gas crossover**: H₂ diffusing through the membrane to the anode
  (or O₂ to cathode) recombines — worst at high pressure differential,
  thin membranes, high temperature.
- **Side reactions**: corrosion of cell components, oxidation of
  organics in PEM membranes, impurity reactions.
- **Parasitic currents** in large stacks via shunt paths in manifolds.

A 4% loss (η_F = 0.96) costs ~2.1 kWh/kg extra electricity — small
compared to the ~15 kWh/kg gap between cell voltage and thermoneutral,
which is why R&D focuses on catalysts/membranes (lower overpotential)
rather than crossover alone.

### A.6 SMR comparison — why electrolysis must get cheap

Steam methane reforming + WGS for comparison:

    CH₄ + 2H₂O → CO₂ + 4H₂

Per kg H₂: 496 mol H₂ requires 496/4 = 124 mol CH₄ ≈ 1.99 kg CH₄ per kg
H₂, plus steam at roughly 3:1 mol H₂O:CH₄ → ~124 × 3 × 18 ≈ 6.7 kg
steam per kg H₂ (stoichiometric minimum is 2 H₂O per CH₄ ≈ 4.5 kg;
excess steam is used in practice for heat integration and shift
conversion). Thermal energy demand ~ 250–300 MJ/kg H₂ (unverified — varies with
integration and whether export steam credits apply). At natural gas
prices, grey H₂ costs roughly $1–2.5/kg vs green H₂ targets of $2/kg
(IRENA/DOE goals). The electrolyzer efficiency analysis above shows why
the gap is closing only if electricity is very cheap (<$30/MWh) or
cell voltage drops toward ~1.6 V system level.

### A.7 Solar-to-hydrogen (STH) worked example

PEC or PV+electrolyzer chain:

- PV module efficiency: η_PV = 20% (commercial)
- Electrolyzer system efficiency: η_el = 60% (LHV)
- Coupling/balance-of-plant: η_BOP = 95%

    STH = η_PV × η_el × η_BOP = 0.20 × 0.60 × 0.95 ≈ 11.4%

Direct PEC research devices claim laboratory STH up to ~20% (record
values; unverified — check NREL). The PV+electrolyzer route at ~11–12%
is already commercially deployable; direct PEC must roughly double its
best lab efficiency and prove stability before competing — the reason
most "solar fuel" deployment today is PV-driven electrolysis rather
than photoelectrochemistry.

### A.8 Water-gas shift equilibrium — temperature as the selectivity knob

The WGS reaction CO + H₂O ⇌ CO₂ + H₂ (ΔH = −41 kJ/mol, exothermic) is
equilibrium-limited; the equilibrium constant falls with temperature.
Approximate log₁₀ K_p values (standard tables; unverified — verify
before use):

| T (°C) | log₁₀ K_p (≈) |
|---|---|
| 200 | ~5.0 |
| 300 | ~3.5 |
| 400 | ~2.5 |
| 600 | ~1.0 |
| 800 | ~0.2 |

This is why SMR uses two shift stages: a high-temperature shift
(350–450 °C) for fast kinetics on FeCr catalyst, then a low-temperature
shift (200–250 °C) on Cu/ZnO to push equilibrium toward H₂. Each 50 °C
drop in the LT stage roughly doubles K_p — at the cost of slower
kinetics and poison sensitivity (sulfur kills Cu catalysts).

Worked conversion check: feed after reforming ≈ 1 mol CO, 3 mol H₂,
1 mol H₂O (per mol CH₄). At 250 °C, K_p ≈ 10^4. With essentially all
CO convertible:

    K_p = (p_CO₂ · p_H₂)/(p_CO · p_H₂O) ≈ 10⁴

Even a residual p_CO/p_H₂O ratio of 10⁻³ is consistent with >99.9%
CO conversion — matching why well-designed LT shift achieves <0.5%
CO slip. The residual CO then goes to methanation or PSA polishing
down to <10 ppm for PEM fuel-cell-grade H₂.

### A.9 Haber–Bosch equilibrium — the same physics at higher T

N₂ + 3H₂ ⇌ 2NH₃, ΔH = −92 kJ/mol. The equilibrium constant is large
at low T (log₁₀ K_p ~ 5–6 at 300–400 °C, ~1–2 at 500 °C; unverified —
check standard tables) but the iron catalyst is kinetically frozen
below ~400 °C. The plant therefore runs at 400–550 °C and 150–300 bar
— a compromise between equilibrium yield and rate. Raising pressure
shifts equilibrium toward NH₃ (Δn_gas = −2) but costs compression
energy; the ~15% per-pass conversion is recycled, so the loop achieves
~97% overall conversion at high recycle ratio. Green ammonia swaps the
H₂ source (electrolysis) while keeping this equilibrium physics
identical — which is why "green" vs "grey" ammonia differ only in the
upstream H₂ carbon intensity.

### A.10 Tafel analysis — turning overpotential into current

For the HER on Pt in acid, exchange current density i₀ ≈ 10⁻³ A/cm²
(the benchmark value quoted in §6.1). In the Tafel regime (η > ~50 mV):

    η = b log(i/i₀),   b ≈ 30 mV/dec for Pt HER

At a target current density of 1 A/cm² (typical PEM electrolyzer):

    η = 0.030 × log(1/10⁻³) = 0.030 × 3 = 0.090 V

Only ~90 mV HER overpotential on Pt — which is why Pt-group catalysts
dominate PEM despite cost. Compare a non-precious Ni catalyst in
alkaline: i₀ ≈ 10⁻⁶ A/cm², b ≈ 120 mV/dec:

    η = 0.120 × log(0.5/10⁻⁶) ≈ 0.120 × 5.7 ≈ 0.68 V

~0.7 V HER overpotential at moderate current — the AEL penalty that
forces higher cell voltage unless catalysts or temperature improve.
These two numbers (i₀ and b) fully determine the cathode contribution
to the voltage breakdown in A.1; OER is worse still (i₀ ~ 10⁻⁹–10⁻¹⁰
A/cm² on Pt, ~0.3–0.5 V overpotential even on IrO₂) — which is why the
anode, not the cathode, is the efficiency bottleneck.

### A.11 LOHC round-trip energy penalty

Liquid organic hydrogen carriers (e.g., dibenzyltoluene) store H₂ by
catalytic hydrogenation/dehydrogenation. Worked penalty estimate: if
the hydrogenation step runs at ~90% H₂ utilization and the
cracking/dehydrogenation step delivers H₂ at ~95% purity with ~10%
energy loss as heat, plus compression/liquefaction overhead:

    Round-trip H₂ energy penalty ≈ 1 − (0.90 × 0.95 × 0.90) ≈ 23%

So ~1.3 kg of carrier-transported H₂ energy is lost per kg delivered —
acceptable for long-distance shipping where pipeline build-out is
prohibitive, marginal for domestic use. This is the honest trade-off
behind "hydrogen carrier" proposals: they solve logistics at the cost
of a double-digit energy round-trip penalty.

### A.12 Catalyst cost worked example — why Ir matters

PEM electrolyzer anodes require IrO₂ for OER. Typical Ir loading in a
commercial MEA: ~0.5–2 mg Ir per cm² of active area (unverified —
manufacturer-dependent). For the 58 m² active area computed in A.4:

    Ir mass = 58 m² × 10⁴ cm²/m² × 1 mg/cm² ≈ 580 g Ir per MW-class plant

At Ir prices of roughly $1500–5000/oz (~$50–170/g; highly volatile,
unverified — check current market), that is ~$30k–100k of iridium per
plant — modest for a multi-MW installation but a critical supply-chain
concentration: ~7–10 tonnes Ir/year would be needed for ~10 GW of PEM
capacity at 1 mg/cm² (order-of-magnitude). This single number explains
both the intense search for Ir-free OER catalysts (NiFe, perovskites)
and the strategic-materials debate around PEM scaling — the catalyst
is a small fraction of stack cost but a large fraction of supply risk.

### A.13 Capacity factor and the real cost of green H₂

Electrolyzer capital is paid per installed kW, but production scales
with capacity factor (CF). Worked example for the 2.19 MW plant of A.4:

- Capex: ~$700–1500/kW installed (unverified — IRENA range for PEM;
  AEL cheaper at ~$500–1000/kW) → ~$1.5–3.3M for 2.19 MW
- Electricity at $30/MWh, CF = 30% (solar-heavy): annual production
  = 2.19 MW × 0.30 × 8760 h / 52.6 kWh/kg ≈ 109,000 kg H₂/yr
  (check: 2.19 MW × 8760 h × 0.3 = 5.76 GWh electricity;
   ÷ 52.6 kWh/kg = 109,500 kg)
- Electricity cost: 5.76 GWh × $30/MWh = $173k/yr
- Capex amortized at 7%/10 yr ≈ $0.20–0.45M/yr
- Total ≈ $0.39–0.64M/yr ÷ 109,500 kg ≈ $3.6–5.8/kg H₂

The DOE $2/kg target therefore requires *both* cheap electricity
(<$20/MWh) *and* higher capacity factors (grid-connected electrolysis
at CF ~70–90% amortizes capex over far more kg) *and* lower cell
voltage. This is the honest arithmetic behind green-hydrogen roadmaps —
the technology works; the capacity-factor economics are the binding
constraint.

### A.14 Cell-voltage sensitivity — the cost of each 100 mV

Electrolyzer cost is dominated by electricity, so cell voltage is the
single most sensitive parameter. Starting from the A.2 baseline (PEM at
1.90 V → 52.6 kWh/kg H₂), each 100 mV change moves the energy figure:

    E[kWh/kg] = 26.6 kAh × V_cell / η_F
    V = 1.80 V → 49.8 kWh/kg   (−2.8 kWh/kg vs 1.90 V)
    V = 2.00 V → 55.4 kWh/kg   (+2.8 kWh/kg)

At $30/MWh electricity, the 100 mV swing is worth ~$0.08/kg H₂ — small
per kg, but at 100 tonnes/day production (~36,500 t/yr) it is ~$3M/yr.
This is why OER catalyst research (the ~0.35 V anode overpotential in
A.1) is the highest-leverage R&D in electrolysis: eliminating half the
OER overpotential (~0.18 V) saves ~$1.50/kg H₂ at $30/MWh — more than
the entire capex contribution at moderate capacity factors. The same
sensitivity analysis explains technology choices: AEL accepts higher
overpotential in exchange for cheap Ni catalysts; PEM pays for Pt/Ir to
buy back voltage; SOEC operates below thermoneutral by spending heat
instead of electricity. Every architecture is a different point on the
same voltage-cost curve.

### A.15 SOEC co-electrolysis worked example

Solid-oxide cells can co-feed H₂O + CO₂ to produce syngas directly:

    Cathode: H₂O + 2e⁻ → H₂ + O²⁻
    Cathode: CO₂ + 2e⁻ → CO + O²⁻
    Anode:   2O²⁻ → O₂ + 4e⁻

At 750 °C with an applied cell voltage of ~1.1 V (below the ~1.29 V
thermoneutral for H₂O splitting alone; CO₂→CO has E° ≈ 0.99 V vs SHE
difference, so co-electrolysis voltage sits between the two), producing
1 mol H₂ + 1 mol CO requires 4 mol e⁻:

    Charge per mol syngas pair = 4 × 96485 ≈ 386 kC
    Electric energy = 386 kC × 1.1 V ≈ 424 kJ per mol pair
    One mol pair = 2 g H₂ + 28 g CO = 30 g syngas →
    424 kJ / 0.030 kg ≈ 14.1 MJ/kg of syngas mixture

The advantage: one unit produces both H₂ and CO for Fischer–Tropsch or
methanol synthesis without a separate RWGS step, and high-T operation
uses industrial waste heat — SOEC co-electrolysis is the leading route
to "solar fuels" beyond pure H₂. Still demonstration-scale; the
materials challenge (chromia-scale degradation, seal integrity at
750 °C) is unchanged from single-gas SOEC.

### A.16 Hydrogen liquefaction — the energy penalty quantified

Liquid H₂ (LH₂) enables high volumetric density for shipping/rockets but
costs energy to liquefy. The thermodynamic minimum (ideal liquefaction
from 300 K gas to 20 K liquid) is ~12 kJ/mol ≈ 3.3 kWh/kg H₂; practical
plants with orthoplhase/Claude cycles and heat-leak losses run
~10–13 kWh/kg — call it ~30–40% of H₂'s LHV (120 MJ/kg ≈ 33.3 kWh/kg)
lost before the fuel is even stored (unverified — check IEA/DOE figures;
the oft-quoted "~30% liquefaction loss" is consistent). Combined with
boil-off (0.5–3%/day for well-insulated tanks) and regasification,
LH₂ delivered energy is ~55–65% of the electricity input to the
electrolyzer — versus ~85–90% for compressed gas at 350–700 bar
(compression ~1–2 kWh/kg for 700 bar, isothermal ideal ~0.9 kWh/kg —
check). This is why LH₂ is reserved for space and niche transport:
the liquefaction plant is a second industrial facility whose energy
bill rivals the electrolyzer's.

### A.17 Compressed-storage volumetric check — why H₂ is hard to store

DOE system-level target: 5.5 wt% H₂ by mass (the tank must store ≥5.5%
H₂ including the vessel). At 700 bar, H₂ density ≈ 40 kg/m³ (real-gas;
ideal-gas estimate would be ~57 kg/m³ — Z ≈ 1.4 at 700 bar/298 K, so
always use real-gas data). A Type IV carbon-fiber tank holds ~5–6 kg
H₂ in ~130–150 L internal volume → system gravimetric capacity
~5.5–6 wt% — just at the target. By comparison, gasoline holds ~44 MJ/kg
and ~35 MJ/L; 5.5 kg H₂ = ~660 MJ ≈ 18.9 kg gasoline equivalent ≈
~23 L gasoline. So a 700-bar tank packs the energy of ~23 L of gasoline
into ~130–150 L of tank — a **6× volumetric penalty** that no materials
breakthrough removes, only compresses. This is the fundamental
infrastructure problem of the H₂ economy: pipelines, not tanks, are
the mass-market answer, and pipeline blending (§8) exists precisely
because pure-H₂ pipeline retrofits are expensive.

### A.18 SMR CO₂ intensity — the blue-hydrogen ledger

Steam methane reforming emits CO₂ from two places: the process reaction
itself and combustion heat for the furnace. Per kg H₂:

- Reaction: CH₄ + 2H₂O → CO₂ + 4H₂. Per kg H₂ (496 mol): 124 mol CH₄
  → 124 mol CO₂ = 5.46 kg CO₂ — but some of that CO₂ can be shifted
  and captured; the *process* CO₂ is ~5.5 kg/kg H₂ (this is the WGS+
  reforming stoichiometry; unverified — verify against plant data).
- Furnace combustion: ~250–300 MJ/kg H₂ thermal input (A.6). With
  economizers/preheat recovering much of the exhaust heat, net
  combustion emissions are roughly comparable to the process term;
  modern SMR with 90%+ capture can reach ~2–4 kg CO₂/kg H₂
  (unverified — check DNV/GHGTI guidelines and current plant data).

So "grey" H₂ ≈ 9–12 kg CO₂/kg H₂ total (process + combustion;
range reflects integration quality), "blue" ≈ 1–3 kg CO₂/kg H₂ with
CCS, and electrolysis-powered-by-grid H₂ can be *worse* than grey if
the grid is carbon-intensive — the honest comparison that makes
"green" a property of the electricity, not the electrolyzer. This is
why electrolyzer efficiency (A.1–A.4) and grid carbon intensity must
be multiplied, not just efficiency.

### A.19 Haber–Bosch recycle-loop mass balance

Per-pass NH₃ yield is only ~10–15% at 400–550 °C / 150–300 bar (A.9);
the loop recycles unreacted gas. Worked balance for a loop producing
100 t/day NH₃:

- NH₃ output: 100,000 kg/d ÷ 17.03 kg/kmol ≈ 5,870 kmol/d ≈ 244 kmol/h.
- At 12% per-pass conversion, fresh feed must supply the *converted*
  portion: per pass, feed F gives 0.12F NH₃; with perfect recycle the
  steady-state requires fresh makeup = 244 kmol/h ÷ 0.12... more
  precisely, at recycle ratio R the loop throughput is F_feed×R and
  conversion per pass X_p; overall conversion = X_p + (1−X_p)X_p + …
  For X_p = 0.12 and R ≈ 8–10, overall conversion ≈ 65–75% (recycle
  does not reach 100% because purge removes inerts). Fresh feed ≈
  244/(0.70) ≈ 350 kmol/h of N₂+3H₂.
- Stoichiometry: 350 kmol/h N₂ + 1050 kmol/h H₂ → ~700 kmol/h NH₃
  theoretical; actual makeup feeds ~60–70% of that because recycle
  carries the rest (illustrative — real loops are optimized by LP).

The engineering consequence: the recycle compressor is one of the
largest power consumers in the plant (~a few % of global electricity
for Haber–Bosch overall, matching §10), and the purge stream carries
unreacted H₂/N₂ plus argon buildup — argon has no reaction path and
must be purged, which is a real H₂ loss term in the loop economics.

### A.20 Ammonia cracking — the hydrogen carrier round trip

Using NH₃ as an H₂ carrier: produce NH₃ from green H₂ + N₂, ship it,
crack it back:

    2NH₃ → N₂ + 3H₂   ΔH ≈ +92 kJ/mol NH₃ (endothermic; needs heat or
    catalyst at ~600–900 °C over Ru/Fe catalysts — unverified, check)

Round-trip penalty: NH₃ synthesis (Haber–Bosch at ~60–75% thermal
efficiency) + shipping + cracking (~80–90% H₂ recovery) gives an
end-to-end efficiency of ~45–60% vs direct H₂ pipeline (~90%+).
Ammonia wins only when (a) distance is large (ship vs pipeline),
(b) existing NH₃ infrastructure is used (fertilizer terminals), or
(c) the NH₃ is consumed directly as fuel/chemical. The energy penalty
is the honest cost of "hydrogen logistics by another molecule" — the
same ~20–40% round-trip loss that LOHCs pay (A.11), paid here in a
molecule that already has a global supply chain.

### A.21 Electrolyzer degradation — the efficiency-fade calculation

PEM electrolyzer voltage rises ~2–10 µV/h per cell under steady
operation (unverified — manufacturer data; accelerated by high current
density, temperature cycling, and impurities). For a stack designed at
1.90 V/cell at BOL (beginning of life), after 40,000 h at 5 µV/h:

    ΔV = 5×10⁻⁶ V/h × 40,000 h = 0.20 V/cell
    V_EOL = 1.90 + 0.20 = 2.10 V → energy rises 52.6 → 58.2 kWh/kg
    (+10.6% electricity for the same H₂ output)

At $30/MWh and 100 t/day production, that degradation costs
~$350k/yr in extra electricity — which is why stack replacement
(~every 60,000–80,000 h for PEM, longer for AEL) is a major OPEX
line, and why operating strategies (lower current density, stable
temperature, high-purity water) are tuned to slow voltage drift rather
than maximize instantaneous efficiency. The LCO in A.13 already
assumed steady-state efficiency; a rigorous project model integrates
the degradation curve, because "levelized cost of hydrogen" is really
"levelized cost over the efficiency trajectory," not a point value.

### A.22 Takeaway

Electrolyzer economics reduce to one number: kWh of electricity per kg
of H₂ (~48–53 for current AEL/PEM, ~35 electric + heat for SOEC). Every
design choice — catalyst (overpotential), membrane (IR loss), current
density (capital vs efficiency trade-off), operating temperature
(thermodynamic voltage) — moves that number. Compare it to 33.3 kWh/kg
LHV and the efficiency falls out; compare the electricity cost to
SMR's gas cost and the business case falls out.


## Appendix B — Additional worked examples and case studies (v0.4)

### B.1 PEM electrolyzer cell-voltage budget — where the 50 kWh/kg comes from

A PEM electrolyzer at 80 °C and ~2 A·cm⁻² runs near 1.8–1.9 V per cell
(unverified — manufacturer data). Decompose the voltage into its
physical parts:

    E_rev(80 °C, ~1 bar)      ≈ 1.18 V   (thermodynamic floor; lower
                                        than 1.23 V at 25 °C because
                                        ΔS > 0 for water splitting)
    η_anode (OER)             ≈ +0.40 V  (slow 4-electron kinetics —
                                        the dominant loss)
    η_cathode (HER)           ≈ +0.08 V  (fast on Pt, small)
    η_ohmic (membrane+contact)≈ +0.14 V  (∝ current density; thinner
                                        membranes trade durability
                                        for this term)
    V_cell ≈ 1.80 V           → system ~1.85–1.90 V with auxiliaries

Convert to energy per kg H₂ (A.13's framework made explicit):

    n(H₂) per kg = 1000/2.016 ≈ 496 mol
    Charge per kg = 2 × 96485 × 496 ≈ 95.7 MC (megacoulombs)
    E = Q·V = 95.7e6 × 1.80 J ≈ 172 MJ ≈ 47.9 kWh·kg⁻¹  (cell level)
    System (~1.88 V incl. BOP losses) ≈ 50.1 kWh·kg⁻¹

Two checks make the number meaningful. First, the *heat* fraction:
energy beyond the thermoneutral voltage (~1.48 V) leaves as heat:

    Heat fraction of electrical input = (1.80 − 1.48)/1.80 ≈ 18%

A 1 MW electrolyzer therefore dumps ~180 kW of low-grade heat — enough
to justify heat recovery for water preheating or nearby district
heating, and enough to size the cooling loop. Second, sensitivity:
each +100 mV costs ~2.7 kWh·kg⁻¹ (A.14 quantified this as a cost);
here it is visible structurally — the anode overpotential is ~70% of
the gap between reversible and operating voltage, which is why
anode catalyst research (IrO₂ → Mn/Co/Ni mixed oxides, AEM cells) is
where the efficiency gains live.

### B.2 LOHC mass balance — toluene/methylcyclohexane round trip

Liquid organic hydrogen carriers avoid cryogenics and 700-bar tanks by
storing H₂ as chemical bonds in a recyclable liquid. Work the
methylcyclohexane (MCH) route:

    Toluene (C₇H₈, M = 92.14) + 3 H₂ → Methylcyclohexane
    (C₇H₁₄, M = 98.19)   ΔH_hydrogenation ≈ −200 kJ·mol⁻¹ (exothermic;
    unverified — releases heat on loading)

Mass balance per tonne of MCH charged:

    H₂ stored = 3 mol × 2.016 g per 98.19 g MCH = 6.16 wt%
    Volumetric: MCH ρ ≈ 0.77 kg·L⁻¹ → 0.77 × 61.6 g·L⁻¹ ≈ 47 g H₂·L⁻¹
      ≈ 47 kg H₂·m⁻³ — versus ~42 kg·m⁻³ for 700-bar compressed H₂
      (A.17). LOHC volumetric density is *comparable*, not better —
      its advantage is ambient-temperature liquid handling, not
      storage density.

Dehydrogenation (release) is endothermic: ~+204 kJ per mol MCH
(unverified) → per kg H₂ released:

    204,000 J / (3 × 2.016 g H₂) ≈ 33.7 MJ·kg⁻¹ ≈ 9.4 kWh·kg⁻¹ of
    heat required at ~200–300 °C over a Pt/Al₂O₃ catalyst

That heat input is ~28% of H₂'s LHV — the LOHC round-trip penalty of
A.11 made concrete. Combined chain: make H₂ at ~50 kWh·kg⁻¹ (B.1) +
dehydrogenation heat ~9.4 kWh·kg⁻¹ equivalent → ~59 kWh of primary
energy per kg H₂ delivered, versus ~52 for compressed-H₂ delivery but
with none of the cryogenic/compression infrastructure at the point of
use. The economic verdict mirrors A.11: LOHC wins where liquid
logistics dominate (existing fuel infrastructure, long-distance ship
transport) and loses where energy efficiency is the metric.

### B.3 Solar-to-hydrogen (STH) — the full chain efficiency

STH efficiency is the figure of merit for solar fuels: solar energy in
to H₂ LHV out. Worked chain for a PV-driven PEM electrolyzer:

    PV module (STC)        η_PV   = 20%
    DC/DC + power electronics η_inv = 97%
    Electrolyzer system    η_el   = LHV_H₂/E_elec = 33.3/50 ≈ 0.67
      (using B.1's 50 kWh·kg⁻¹ system number)

    STH = 0.20 × 0.97 × 0.67 ≈ 0.130 → ~13%

This matches the published range for PV+electrolysis (~10–14%,
unverified) and decomposes the losses honestly: the PV is the biggest
single loss (80% of photons don't make electrons), the electrolyzer is
the second (33% of electricity doesn't become fuel LHV). Annual yield
per m²:

    Instantaneous H₂ power = 1000 W·m⁻² × 0.13 = 130 W·m⁻²
    At capacity factor 15% (good solar resource):
      130 × 0.15 × 8760 ≈ 171 kWh·m⁻²·yr⁻¹ of H₂ LHV
      → 171/33.3 ≈ 5.1 kg H₂·m⁻²·yr⁻¹

Two sensitivities close the calculation. (i) Electrolyzer degradation
(A.21): if V_cell drifts +0.2 V over the project life, η_el falls to
~0.63 → STH drops to ~12.2% — a ~6% relative loss in fuel output.
(ii) If the PV is replaced by a higher-efficiency tandem (~30%,
lab-stage, unverified) STH rises to ~19% — showing that in solar
fuels the *solar* side, not the electrolyzer, is where most of the
remaining gains live. This is the strategic asymmetry: electrolyzer
research has squeezed overpotential hard; PV and its integration
(BIPV, floating arrays, spectral matching to electrolysis) is the
less-tapped frontier.

### B.4 Case study — water demand for electrolysis: the hidden feedstock

Every kilogram of H₂ requires 9 kg of water *stoichiometrically*:

    2 H₂O → 2 H₂ + O₂ ;  M(H₂O)/M(H₂) = 18.015/2.016 ≈ 8.94

A 100 t·day⁻¹ green-H₂ plant therefore consumes ~894 t·day⁻¹ of
water ≈ 37 t·h⁻¹ — roughly the daily water use of a small town. The
nuance that trips up naive analyses: **water consumption is set by
stoichiometry, not efficiency** — unlike electricity, where 50 kWh/kg
vs 48 kWh/kg matters, water is consumed once per H₂ molecule
regardless of voltage. Losses add ~5–15% on top (moisture in H₂
product, purge streams, water treatment rejects — unverified).

Implications by context:

    Arid-region siting: 894 m³·day⁻¹ of freshwater is the real
      constraint — at 2,000 mm·yr⁻¹ evaporation, dedicated evaporation
      ponds need ~0.16 km², and brackish/sea water requires
      desalination (~3 kWh·m⁻³ RO) adding only ~0.03 kWh·kg⁻¹ —
      negligible energetically, but the *water rights* are the
      binding issue, not the energy.
    PEM vs AEL: PEM demands high-purity water (resistivity
      ~10 MΩ·cm class, unverified); AEL tolerates lower purity — a
      real OPEX difference in remote sites.
    SMR comparison: steam methane reforming *also* consumes water as
      reactant (~? — roughly 8–12 kg per kg H₂ depending on shift
      extent, unverified) plus generates process water; blue/green
      comparisons that count only the electrolyzer's water bill are
      incomplete — both routes have a water ledger.

The case-study lesson is the treatise's recurring theme: the
headline number (kWh·kg⁻¹) is one line in a mass-and-energy balance
that includes water, nitrogen (for ammonia), CO₂ (for e-fuels),
land, and capital — the full ledger is what makes a project financeable.

### B.5 Nitrogen for green ammonia — the air-separation energy term

Green ammonia (NH₃) synthesis needs N₂ at Haber–Bosch purity (~99.99%
N₂ with <10 ppm O₂-class limits, unverified). Cryogenic air separation
supplies it; the specific energy is often omitted from "green ammonia"
LCOA figures but is not negligible:

    Per tonne NH₃: stoichiometric N₂ = 14/17 × (28/28) ≈ 0.82 t N₂
      (from NH₃ = N + 3H, M ratio N₂/NH₃ = 28/17 ≈ 1.65 → 0.82 t per t)
    Cryogenic ASU specific power ≈ 0.25–0.4 kWh·kg⁻¹ N₂ (unverified —
      varies with scale and whether O₂/Ar are co-produced)
    → N₂ separation adds ≈ 205–330 kWh per tonne NH₃

Total green NH₃ energy at ~10–12 MWh·t⁻¹ (unverified — dominated by
H₂ production ~10 MWh·t⁻¹ at ~50 kWh·kg⁻¹ H₂ and ~0.2 t H₂ per t NH₃):
the ASU term is ~2–3% of the total — small but not zero, and it grows
relatively important if electrolysis efficiency improves faster than
ASU efficiency. The alternative — pressure-swing adsorption or
membrane N₂ (~0.1–0.2 kWh·kg⁻¹, unverified, lower purity) — trades
capital for energy and purity margin. This is a useful reminder that
"green" supply chains have hidden utility loads at every step; the
LCOA is an integrated calculation, not a single electrolyzer number.

### B.6 SMR with CCS — the capture mass balance made explicit

A.18 computed CO₂ intensity per kg H₂; here the full mass balance for
a 100 t·day⁻¹ SMR with 90% capture (illustrative, unverified):

    Feed: natural gas ~3.3–3.6 t per t H₂? No — methane feed for SMR
      is roughly 0.15–0.18 t CH₄ per kg H₂ before shift optimization
      (unverified); per tonne H₂ use ~165 kg CH₄ + ~170 kg H₂O feed.
    Reactions: CH₄ + H₂O → CO + 3H₂ ; CO + H₂O → CO₂ + H₂
    CO₂ generated ≈ (165/16.04) × 44.0 ≈ 452 kg CO₂ per 1000 kg H₂
      from carbon balance alone (all feed carbon ends as CO₂)
    Captured at 90% ≈ 407 kg; vented ≈ 45 kg

Compare the *intensity* framing of A.18: 0.45 t CO₂ per kg H₂ gross,
0.045 t after 90% capture — the same number expressed as "blue" vs
"grey." The two framings matter for different audiences: the mass
balance shows the physical reality (you cannot capture more CO₂ than
the carbon feed contains), the intensity shows the policy metric.
Compression and transport add the next ledger: CO₂ to ~110 bar for
pipeline transport costs ~0.1–0.15 MWh·t⁻¹ (unverified), and injection
adds another ~0.05–0.1 — so "90% capture" really delivers
~0.05–0.07 t CO₂ per kg H₂ *at the reservoir*, not at the stack.
Every stage of the chain has its own efficiency and its own loss
stream; the LCA boundary you choose (well-to-gate vs well-to-wheel)
decides which losses count.

### B.7 Case study — offshore wind to green ammonia: the export-logic chain

A 500 MW offshore wind farm feeding an onshore ammonia plant illustrates
why hydrogen carriers exist. Worked energy flow (illustrative):

    Wind 500 MW × CF 50% = 250 MW average → electrolyzers at ~50
      kWh·kg⁻¹ → 250 MJ·s⁻¹ / 50 kWh·kg⁻¹ = 5,000 kg·h⁻¹ =
      5 t·h⁻¹ H₂ → annual ~43,800 t H₂
    Haber–Bosch: 43,800 t H₂ → ~43,800 × 17/(3×2.016) ≈ 123,000 t NH₃·yr⁻¹
      (requires N₂ ~0.82 t per t NH₃ ≈ 101,000 t·yr⁻¹ from ASU, B.5)
    Export as NH₃: liquid at −33 °C or pressurized ~8–18 bar —
      shipping ~123 kt·yr⁻¹ of NH₃ vs ~44 kt·yr⁻¹ of H₂ equivalent:
      the carrier triples the mass shipped but avoids liquefaction
      (A.16: ~13 kWh·kg⁻¹ penalty) and 700-bar transport entirely.

The chain economics: wind LCOE ~$40–60/MWh (unverified, site-dependent)
→ H₂ cost ~$2–3/kg → NH₃ cost ~$400–600/t (unverified) — competitive
with grey ammonia (~$300–400/t) only where carbon pricing or import
premiums apply. The quantitative insight is the *carrier choice as an
optimization*: NH₃ wins on transport energy and existing infrastructure
(ammonia is already a traded commodity with ports, ships, and storage),
LOHC wins where a liquid-fuel-compatible drop-in is needed (B.2), and
LH₂ wins only where end-use is hydrogen and the liquefaction penalty
is acceptable. "Green fuel" is not one product — it is a family of
molecules chosen by the logistics of the last mile, and the mass
balances above are the arithmetic that chooses among them.

### B.8 Technology selection worked check — PEM vs AEL vs SOEC for the same duty

For a 10 MW-class electrolyzer, the three technologies differ in the
B.1 voltage budget:

    AEL:  E_rev ~1.23 V at 80 °C; η_total ~0.45–0.55 V → V_cell
      ~1.75–1.85; system ~52–55 kWh·kg⁻¹; cheapest capex (Ni catalysts,
      asbestos-free diaphragms — unverified range).
    PEM:  V_cell ~1.80–1.90 → system ~50–53 kWh·kg⁻¹; higher capex
      (Ir, Ti) but fastest dynamics and smallest footprint — best for
      renewable-coupled duty with ramping.
    SOEC:  runs at ~0.9–1.1 V cell (reversed solid-oxide cell) with
      ~700 °C heat input → system ~35 kWh electric + ~20 kWh heat
      per kg H₂ (unverified); highest efficiency but needs heat
      integration — best where waste heat is free (e.g., nuclear or
      industrial co-location).

The selection rule that falls out: dynamic response (PEM) vs capex
(AEL) vs efficiency-with-heat (SOEC) — three different points on the
same B.1 voltage-overpotential frontier, and the "winner" is decided
by the duty cycle and the available heat source, not by headline
efficiency. This is the treatise's closing pattern: every hydrogen
technology decision is an integrated mass-and-energy ledger with a
price tag on each loss term.
