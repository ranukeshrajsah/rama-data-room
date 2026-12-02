---
title: "D072 — Petroleum and Petrochemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D072_petroleum_petrochemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D072 — Petroleum and Petrochemistry

- Domain ID: D072
- Department: XV — Electrochemical, Energy and Industrial Processes
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: Appendix B — Fenske/Underwood
  column-design calculation, hydrocracker hydrogen/yield slate,
  reformer blend LP, cracker feed-slate economics, coker-vs-SDA
  comparison, polymer chain yield, and hydrogen-network pinch case
  study)
- Authoring agent: O
- Status: draft
- Cross-references: D026, D027, D029, D036, D071, D074, D080

## 1. Scope and definition

Petroleum refining and petrochemistry convert crude oil — a complex mixture
of hydrocarbons — into transportation fuels (gasoline, diesel, jet fuel,
marine fuel), lubricants, and the chemical feedstocks (ethylene, propylene,
butadiene, benzene, toluene, xylene, methanol, ammonia, hydrogen) that
underpin plastics, solvents, synthetic fibers, and fertilizers.

This treatise covers:

- crude oil composition, characterization, and assay
- the unit operations of modern refineries: distillation, conversion,
  finishing, and blending
- the chemistry of the principal catalytic and thermal processes
- yield vectors and product slates
- the petrochemical chain: steam cracking → monomers → polymers
- environmental and regulatory constraints

Reaction-engineering fundamentals (reactor types, kinetics, heat effects)
are treated in D071; catalytic science in D029; environmental fate of
petroleum products in D041/D043/D080.

## 2. Crude oil: composition and characterization

Crude oil is a mixture of:

- **Paraffins (alkanes)** — straight-chain and branched saturated hydrocarbons;
  dominant in paraffinic crudes.
- **Naphthenes (cycloalkanes)** — cyclopentane, cyclohexane, and fused
  ring systems.
- **Aromatics** — benzene, toluene, xylenes, naphthalene, and polynuclear
  aromatics (PAH).
- **Resins and asphaltenes** — high-molecular-weight polar fractions;
  concentrated in heavy, sour crudes.
- **Sulfur, nitrogen, oxygen, metals** (Ni, V, Fe) — heteroatoms that
  poison catalysts and create SOx/NOx emissions on combustion.

### 2.1 Classification

- **API gravity**: γ_API = (141.5/SG) − 131.5, where SG is specific gravity at
  60 °F. Light crudes have high API (>31.1 °API is "light"); heavy crudes
  <22.3 °API (conventional thresholds, unverified — check current API
  definitions). Heavy crudes are viscous, high-sulfur, and hard to upgrade.
- **Sulfur content**: sweet (<0.5 wt% S) vs sour (>0.5 wt% S); thresholds
  vary by contract and market.
- **Distillation assay**: true boiling point (TBP) curve gives the
  distribution of material by volatility — the single most important
  characterization of a crude.

### 2.2 Typical crude assays

- **Light sweet crude** (e.g., WTI-type, Brent-type): high naphtha and
  distillate yield, low residuum; paraffinic to mixed base.
- **Medium sour crude**: balanced yields; requires hydrotreating.
- **Heavy sour crude** (e.g., Orinoco, some Middle Eastern): high residuum,
  high sulfur/nickel/vanadium; needs coking or residue upgrading.

Exact assays vary field by field; values above are compositional descriptors,
not single-crude guarantees.

## 3. The refinery flowsheet: overview

A modern refinery is a heat-integrated network of separation and reaction
units:

```
Crude → Desalter → Atmospheric Distillation → Vacuum Distillation
                    ↓
              Naphtha → Catalytic Reforming / Isomerization → Gasoline blending
              Kero/Jet → Hydrotreating
              Diesel → Hydrotreating / Hydrocracking
              VGO → FCC / Hydrocracking
              Resid → Coking / Resid Upgrading / Fuel Oil
                    ↓
              Light gases → Alkylation / Polymerization / Hydrotreating → LPG
              Off-gas → Hydrogen recovery / Fuel
```

## 4. Separation: atmospheric and vacuum distillation

### 4.1 Atmospheric distillation

Crude is preheated and flashed in the atmospheric distillation column at
near-atmospheric pressure (~1–1.5 bar top). Products by boiling range:

| Cut | Approx. boiling range (°C) | Approx. carbon range |
|---|---|---|
| LPG / light gases | <30 | C1–C4 |
| Light naphtha | 30–90 | C5–C6 |
| Heavy naphtha | 90–180 | C6–C10 |
| Kerosene/jet | 150–275 | C10–C14 |
| Diesel | 175–350 | C12–C20 |
| Atmospheric residuum | >350 | >C20 |

Cut points vary by refinery configuration and crude assay.

### 4.2 Vacuum distillation

Atmospheric residuum is further distilled under vacuum (typically 10–50
mmHg top pressure, unverified — configuration dependent) to avoid thermal
cracking of heavy molecules at atmospheric-equivalent temperatures that
would exceed ~400 °C. Vacuum distillation yields vacuum gas oil (VGO),
heavy vacuum gas oil (HVGO), and vacuum residuum (VR), which feed FCC,
hydrocracking, and coking.

## 5. Conversion processes

Conversion units break large molecules into smaller, more valuable ones or
rearrange them into higher-value isomers. The major conversion processes:

### 5.1 Fluid catalytic cracking (FCC)

The workhorse of the modern refinery. VGO and resid feed is contacted with
fluidized zeolite catalyst (primarily USY — ultrastable Y zeolite — plus
ZSM-5 additives) at ~500–550 °C and near-atmospheric pressure.

Primary chemistry: β-scission of carbenium ions formed by protolytic
cracking on Brønsted acid sites:

    R-CH2-CH2-CH2-R′ + H+ → R-CH2+ + CH3-CH2-R′
    R-CH2+ → R-CH=CH2 + H+   (β-scission → olefin + smaller fragment)

Secondary: hydride transfer (disproportionation), cyclization, aromatization,
isomerization. Product slate: gasoline-range olefins and aromatics (high
octane), LPG, light cycle oil (diesel-range), and coke deposited on catalyst
(1–5 wt% of feed typical). Coke is burned off in the regenerator to
reoxidize the catalyst and supply the endothermic heat of cracking.

FCC is the dominant source of gasoline in many refineries and the largest
single refinery process by throughput.

**Case-study note — the "FCC equilibrium" of operation.** A typical FCC
unit runs at ~500–550 °C with a catalyst-to-oil ratio of ~5–10 and a
residence time of ~3–10 s in the riser. Three coupled balances set the
operating point: (i) conversion rises with temperature and catalyst
activity but coke make rises faster above ~540 °C, shrinking gasoline
yield to light ends and fuel gas; (ii) regenerator temperature is set by
coke burn rate and must stay below catalyst-deactivation limits (~720–760
°C); (iii) the heat balance of A.12 must close — if the unit is heat-
starved, conversion drops until coke make rises enough to compensate,
a self-correcting but yield-penalizing feedback. Operators therefore
"trade octane for coke": pushing severity for more aromatics (higher
RON) burns more coke, which either forces feed-rate cuts or requires
higher regenerator temperature. This is why FCC optimization is a
multi-variable LP problem, not a single setpoint.

### 5.2 Hydrocracking

VGO and deasphalted resid are reacted with hydrogen over bifunctional
catalysts (acidic zeolite + hydrogenation metal, typically NiMo or CoMo on
alumina) at ~300–450 °C and 80–200 bar. Chemistry: hydrogenolysis of C–C
and C–S bonds, saturation of aromatics and olefins, hydrodesulfurization,
hydrodenitrogenation. Products are high-quality middle distillates and
naphtha with very low sulfur/nitrogen; essentially no coke because hydrogen
suppresses coking.

    R-S-R′ + 2 H2 → R-H + R′-H + H2S   (hydrodesulfurization, simplified)

Hydrocracking is more flexible than FCC in product slate (can be tuned to
make diesel, jet, or naphtha) but more capital- and energy-intensive due to
high-pressure hydrogen consumption.

### 5.3 Catalytic reforming

Heavy naphtha (C6–C10) is converted to high-octane aromatics and
branched paraffins over Pt/Re or Pt/Sn on alumina at ~480–530 °C and
10–35 bar. Reactions: dehydrogenation of naphthenes to aromatics,
isomerization of n-paraffins to iso-paraffins, and hydrocracking of
paraffins to LPG (undesired). Net: aromatics yield of 60–80% of reformate
by volume is achievable with high-severity operation (unverified — varies
by unit). Continuous catalyst regeneration (CCR) units allow higher
severity without shutdown.

The key driving force is octane: aromatics and branched paraffins resist
detonation far better than n-paraffins. Reforming also co-produces hydrogen
(2–4 wt% of feed, unverified) which is captured for hydrotreating/hydrocracking.

### 5.4 Catalytic cracking vs thermal cracking

Early refineries used thermal cracking (steam cracking of resid at
~450–540 °C, high pressure) — low yields, high coke, poor selectivity.
Catalytic cracking (fixed-bed then fluid-bed FCC) largely replaced it for
transport fuels; thermal processes survive mainly in ethylene/propylene
production (steam cracking, §7) and resid coking.

### 5.5 Alkylation and oligomerization

Light olefins (propylene, butylene) are reacted with isobutane/isobutene
over strong acid catalysts (H2SO4, HF historically; solid acid zeolites and
ionic liquids in newer units) to produce high-octane C8 alkylate — a
premium gasoline blending component with low vapor pressure and no aromatics.
Ionic-liquid-catalyzed alkylation (e.g., chloroaluminate ionic liquids) is
the modern replacement for HF, motivated by safety.

### 5.6 Isomerization

n-Paraffins are rearranged to iso-paraffins over Pt/chloride-on-alumina or
zeolite catalysts at ~120–180 °C. Raises octane of light naphtha; operates
near equilibrium so conversion is limited by thermodynamics, not kinetics.

### 5.7 Coking (resid upgrading)

When residuum is too heavy for FCC/hydrocracking, delayed coking or fluid
coking thermally cracks it at ~480–520 °C. Products: naphtha, light gas
oil, and petroleum coke (solid carbonaceous material used as fuel or
anode-grade coke after calcination). Captures value from the heaviest
molecules but at lower liquid yields than catalytic routes.

### 5.8 Hydrotreating (finishing)

All product streams are hydrotreated to remove sulfur, nitrogen, oxygen,
halides, and metals before blending or sale. CoMo or NiMo on alumina at
~300–400 °C and 30–80 bar. Essential for meeting fuel specifications
(e.g., ultra-low-sulfur diesel <10 ppm S, gasoline sulfur limits) and for
protecting downstream catalysts.

## 6. Product slate and blending

Refinery economics is a blending optimization: pools of naphtha, reformate,
alkylate, FCC gasoline, hydrocracker naphtha, butane, ethanol, and aromatics
are blended to meet octane, vapor pressure (RVP), sulfur, benzene content,
and distillation-curve specifications for each fuel grade. Octane numbers:

- **RON (research octane number)** and **MON (motor octane number)**;
  commercial gasoline typically 87–93 RON (regular/midgrade/premium).
- Typical pool octanes (approximate, configuration-dependent): straight-run
  naphtha ~40–60 RON, FCC gasoline ~92–95 RON, reformate ~95–100 RON,
  alkylate ~95–97 RON. Values are indicative, not guarantees.
- **Oxygenates** (MTBE historically, ethanol currently) boost octane;
  ethanol mandates vary by jurisdiction (e.g., ~10% in US gasoline under
  RFS, unverified current percentage — check EPA rules).

## 7. Petrochemicals: the steam-cracking chain

The second half of petroleum chemistry is the production of olefins and
aromatics as chemical feedstocks — the "petrochemical chain."

### 7.1 Steam cracking (pyrolysis)

Naphtha, ethane, propane, or gas oil is mixed with steam (steam-to-hydrocarbon
ratio ~0.3–0.5 by mass, unverified — configuration dependent) and heated
rapidly to ~750–900 °C over 0.1–1 s residence time, then quenched. The short
contact time and rapid quench suppress secondary reactions (polymerization,
aromatization) and maximize olefin yield.

    C_nH_{2n+2} → C_2H_4 + C_{n−2}H_{2n}     (primary dehydrogenation/cracking)
    C_nH_{2n+2} → C_3H_6 + C_{n−3}H_{2n}     (propylene-forming path)

Product slate depends on feed: ethane → mostly ethylene (~80 wt% ethylene
yield possible); naphtha → mixed C2/C3 aromatics + C4s; gas oil → more
aromatics and heavier products. Typical naphtha-cracker yields (approximate,
unverified — feed and severity dependent): ~30 wt% ethylene, ~15 wt% propylene,
~15 wt% aromatics (BTX), plus butadiene, pygas, and fuel oil.

Severe conditions favor ethylene; milder conditions favor propylene and
aromatics. Modern "high-severity" vs "high-propylene" operation trades off
these products.

### 7.2 Product recovery

Steam-cracker effluent goes through compression, drying, and cryogenic
fractionation: demethanizer, deethanizer, depropanizer, and debutanizer
columns separate hydrogen, methane, ethylene, propylene, C4 stream
(butadiene, butenes), pygas (C5+ aromatics-rich naphtha), and fuel oil.

### 7.3 Monomers and polymers

- **Ethylene** → polyethylene (HDPE, LDPE/LLDPE), ethylene oxide, ethylene
glycol, vinyl chloride (via EDC), styrene (with benzene), ethanol.
- **Propylene** → polypropylene, acrylonitrile, propylene oxide,
  cumene (→ acetone + phenol), acrylic acid.
- **Butadiene** → synthetic rubber (SBR, polybutadiene, neoprene, ABS).
- **Benzene** → styrene (cumene route), phenol, cyclohexane (→ nylon-6,6),
  alkylbenzene (→ LAB → detergents).
- **Toluene** → benzene (hydrodealkylation), TDI (toluene diisocyanate).
- **Xylenes** → para-xylene → purified terephthalic acid (PTA) → PET resin
  and polyester fiber; ortho-xylene → phthalic anhydride.
- **Methanol** (from natural gas reforming or coal gasification) →
  formaldehyde, acetic acid, MTBE/ETBE, olefins (MTO process).
- **Ammonia** (Haber–Bosch, D074) → fertilizers (urea, ammonium nitrate),
  explosives precursors, nylon.

Polyolefins (polyethylene, polypropylene) account for roughly half of all
plastics produced worldwide (unverified — check PlasticsEurope or equivalent
for current statistics).

**Case-study note — cracker revamp economics.** A naphtha cracker built
in the 1990s for maximum ethylene typically produces ~30 wt% ethylene
and ~15 wt% propylene (A.4). A "high-propylene" revamp — longer residence
time coils, higher steam ratio, revised quench — shifts the slate toward
~18 wt% propylene at the cost of ~8 points of ethylene (A.8). Whether
the revamp pays depends entirely on the ethylene:propylene price spread:
if propylene commands a premium (propylene oxide/PP demand strong), the
shift is profitable; if ethylene is dear (PE/EG demand strong), the old
severity wins. Because the change is made by swapping coil sets and
quench hardware — not rebuilding the furnace — the capital cost is a
fraction of greenfield and payback can be 2–4 years in favorable spreads
(unverified — project-specific). This is the canonical example of
"yield-vector engineering": the same crude, the same furnace, a
different product slate, decided by downstream polymer demand rather
than by the chemistry of cracking itself.

## 8. Refinery process chemistry summary table

| Process | Feed | Catalyst | T (°C) | P (bar) | Key products |
|---|---|---|---|---|---|
| Atmospheric distillation | Crude | none | 350–400 | ~1 | naphtha, kero, diesel, resid |
| Vacuum distillation | resid | none | 350–450 | 0.05–0.1 | VGO, HVGO, VR |
| FCC | VGO/resid | zeolite | 500–550 | ~1 | gasoline, LPG, LCO, coke |
| Hydrocracking | VGO | NiMo/CoMo | 300–450 | 80–200 | diesel, naphtha, jet |
| Catalytic reforming | heavy naphtha | Pt/Re | 480–530 | 10–35 | aromatics, H₂ |
| Alkylation | propylene + iC4 | H₂SO₄/ionic liquid | 0–100 | ~10 | alkylate |
| Isomerization | n-paraffins | Pt/Cl or zeolite | 120–180 | ~20 | iso-paraffins |
| Coking | resid | none | 480–520 | ~2 | naphtha, gas oil, coke |
| Hydrotreating | all streams | CoMo/NiMo | 300–400 | 30–80 | desulfurized products |
| Steam cracking | naphtha/gas | none | 750–900 | ~1 | ethylene, propylene, aromatics |

Temperature and pressure ranges are typical operating envelopes, not fixed
specifications; actual values depend on feed, catalyst, and product slate.

## 9. Yield vectors and product economics

A barrel of crude (42 gal ≈ 159 L) yields approximately (typical modern
refinery, highly variable by crude and configuration — treat as order-of-
magnitude only):

- ~40–50% gasoline-range material (after conversion)
- ~20–30% middle distillates (diesel, jet)
- ~10–20% residual fuel / coke
- ~5–10% LPG and light ends
- refinery losses ~5–10%

These numbers shift dramatically with crude quality: heavy sour crudes
require more conversion capacity and yield less light product unless deep
conversion (resid hydrocracking, coking) is installed.

The refinery margin is driven by the **crack spread** — the difference
between the value of products and the cost of crude plus operating costs.
Conversion units (FCC, hydrocracking, coking) exist to maximize the value
of the barrel, not just volume.

## 10. Environmental and regulatory constraints

- **Sulfur**: gasoline and diesel sulfur limits have tightened globally
  (e.g., 10 ppm S in US/EU diesel; gasoline ~10–80 ppm depending on
  jurisdiction — check current regulations). Hydrotreating capacity is sized
  to meet these specs.
- **Benzene**: aromatics in gasoline are regulated (benzene content limits
  typically <1 vol% in US/EU — verify current limits); reformate benzene
  may require saturation or extraction.
- **Vapor pressure (RVP)**: seasonal and regional limits on gasoline
  volatility to control evaporative emissions.
- **Renewable blending**: ethanol mandates (US ~10% by energy in gasoline,
  unverified — check EPA RFS), biodiesel mandates (various), and emerging
  SAF (sustainable aviation fuel) requirements are reshaping refinery
  economics.
- **CO2 and refinery integration**: refineries are among the largest
  industrial CO2 emitters; hydrogen production for hydrotreating/hydrocracking
  is typically from steam methane reforming (SMR) of natural gas — itself a
  significant CO2 source; CCS and blue/green hydrogen integration are active
  areas (D074).
- **Fugitive emissions and flare**: VOCs, benzene, and SOx from flaring and
  storage are regulated; LDAR (leak detection and repair) programs are
  mandatory in many jurisdictions.

## 11. Refinery safety considerations

Refineries operate at high temperature and pressure with flammable and toxic
materials. Major hazards include:

- **Hydrogen embrittlement and high-pressure H₂ systems** (hydrocracking,
  reforming, hydrotreating)
- **Catalyst regeneration** — FCC regenerator operates with hot catalyst
  and air; runaway temperature excursions can occur if coke burn is not
  controlled
- **Coking/fouling** — heat exchanger fouling reduces heat transfer and
  can cause hot spots
- **Relief systems** — pressure vessels require relief valves sized for
  runaway scenarios
- **Hydrogen sulfide (H₂S)** — toxic, flammable, forms in sour service;
  requires scrubbing and monitoring

This treatise provides only conceptual process chemistry; operational
safety details are covered in D093 and the Safety and Toxicology archive.

**Case-study note — the 2019 Philadelphia refinery explosion.** A
2019 incident at the Philadelphia Energy Solutions refinery began with a
wet-gas compressor in the liquefied hydrocarbon gas (LPG) unit; the
release found an ignition source and produced one of the largest
refinery explosions in US history. The process-chemistry lessons map
directly onto this treatise: (i) light hydrocarbon systems operate far
inside flammable limits, so leak detection, gas monitoring, and
mechanical integrity programs are primary defenses; (ii) compressors
and pumps handling C3/C4 streams are high-energy ignition sources —
seal failures and hot surfaces matter more than storage tanks; (iii)
the incident illustrates why PHA-style reviews treat flammable release
scenarios as credible at every rotating machine, not just at vessels.
The chemistry itself (propane/butylene cracking chemistry of §7) was
not exotic — the hazard was ordinary light ends under pressure, which
is precisely why refinery safety is an engineering discipline applied
to mundane molecules.

## 12. Frontier research and emerging directions

- **Electrified refining**: replacing SMR-derived hydrogen with green
  hydrogen for hydrotreating/hydrocracking; plasma and microwave-assisted
  cracking; electric heating of furnaces.
- **Biorefining**: cellulosic ethanol, renewable diesel (HVO), and SAF
  from biomass, waste oils, and algae; co-processing biofeeds in existing
  units.
- **Chemical recycling**: depolymerization of waste plastics back to
  monomers; catalytic pyrolysis to BTX/olefins; dissolution and
  precipitation (D.PP, self-assembly).
- **Direct air capture integration**: e-fuels (power-to-liquid) combining
  green H₂ and captured CO₂ to make drop-in fuels.
- **Process intensification**: membrane reactors for hydrogen recovery,
  microchannel heat exchangers, oscillatory baffled reactors.
- **AI-driven optimization**: machine learning for crude assay prediction,
  cut-point optimization, and real-time product slate maximization.

**Case-study note — e-fuels and the refinery of 2040.** Power-to-liquid
e-fuels close the carbon loop: green H₂ (D074) + captured CO₂ →
syngas → Fischer–Tropsch or methanol → drop-in gasoline/diesel/jet.
The chemistry is proven (the FT synthesis loop is the same chemistry as
coal-to-liquids, which runs commercially), but the economics are brutal:
~3–4 kWh of electricity per liter of e-fuel (unverified — depends on
route and efficiency), so at $30/MWh power the fuel costs ~$90–120/bbl
energy input alone before capex — versus ~$60–80/bbl for crude. E-fuels
therefore make sense only where (a) carbon mandates or premium niches
pay for them (SAF for aviation is the leading candidate, since
electrification is not an option), or (b) curtailed renewable power is
nearly free. The refinery connection: existing refineries can co-process
e-fuel intermediates or host the FT/methanol synthesis units — the
"refinery" becomes a carbon-management hub rather than a crude
converter. Whether this happens depends on policy, not chemistry.

## 13. Cross-disciplinary connections

- **D071** — reactor engineering provides the framework for all conversion
  processes.
- **D029** — zeolite catalysis and acid catalysis are the scientific basis
  of FCC, reforming, and alkylation.
- **D074** — hydrogen production (SMR, electrolysis), H₂ economy, and the
  future of refinery hydrogen supply.
- **D080** — wastewater treatment from refineries, sour water stripping,
  and effluent management.
- **D036** — industrial chemical technology context for all processes.
- **D037** — polymer chemistry for the downstream polymer chain.
- **D041/D043** — environmental fate and atmospheric chemistry of refinery
  emissions.

## 14. Synthesis

Petroleum and petrochemistry are the two halves of a single industrial
logic: **separate the crude, then convert and upgrade the fractions into
transport fuels and chemical feedstocks.** The chemistry is fundamentally
that of hydrocarbon rearrangement — cracking, isomerization, alkylation,
hydrogenation, dehydrogenation — mediated by zeolite acid catalysis,
noble-metal hydrogenation catalysis, and high-temperature radical
chemistry. The modern refinery is a heat-integrated, hydrogen-intensive,
catalyst-driven machine whose product slate is a continuous optimization
target. The future is electrification, bio-integration, and circular
carbon — but the core conversion chemistry remains.

## 15. Glossary

- **API gravity**: inverse measure of crude oil density; higher = lighter.
- **TBP curve**: true boiling point curve; volatility distribution of crude.
- **FCC**: fluid catalytic cracking; zeolite-catalyzed conversion of VGO
  to gasoline-range products.
- **Hydrocracking**: catalytic cracking in the presence of hydrogen over
  bifunctional catalysts.
- **Catalytic reforming**: conversion of naphthenes and paraffins to
  aromatics and branched paraffins over Pt catalysts.
- **Hydrotreating**: catalytic removal of S, N, O, metals from product
  streams using hydrogen.
- **Steam cracking**: thermal pyrolysis of hydrocarbons with steam to
  produce olefins.
- **Alkylate**: high-octane gasoline blending component from olefin +
  isoparaffin alkylation.
- **Octane number**: measure of gasoline anti-knock quality (RON/MON).
- **VGO**: vacuum gas oil; heavy feed to FCC and hydrocracking.
- **BTX**: benzene, toluene, xylene aromatics.
- **PTA**: purified terephthalic acid; monomer for PET.
- **HVO**: hydrotreated vegetable oil; renewable diesel.
- **SAF**: sustainable aviation fuel.

## 16. Bibliography (foundational, not exhaustive)

- Speight, J. G. *The Chemistry and Technology of Petroleum*, 5th ed.,
  CRC Press.
- Rase, H. F. *Handbook of Commercial Catalysts: Heterogeneous Catalysts*,
  CRC Press.
- Gary, J. H., Handwerk, G. E., Kaiser, M. J. *Petroleum Refining:
  Technology and Economics*, 5th ed., CRC Press.
- FCC: Sadeghbeigi, R. *Fluid Catalytic Cracking Handbook*, Gulf Publishing.
- Zeolite catalysis in FCC: Corma, A. (2003). State of the art and future
  trends in zeolite catalysis. *J. Catal.* 216, 298–309.
- Hydrocracking: Weisz, P. B. et al. reviews on bifunctional catalysis.
- Steam cracking: Sundaram, K. M., Froment, G. F. (1977). Modeling of
  thermal cracking of hydrocarbons. *Chem. Eng. Sci.* 32, 601–613.
- API gravity: API Technical Data Book / ASTM D1250.
- Octane: ASTM D2699 (RON), ASTM D2700 (MON).
- Renewable fuels: IEA Bioenergy / IRENA reports (unverified — check current).

## Appendix A — Worked refinery mass balances

The examples below illustrate how material balances are actually done in
refinery planning. **All numbers are illustrative order-of-magnitude
values** — real yields depend on crude assay, unit configuration, catalyst
selectivity, and operating severity. They are internally consistent enough
to demonstrate the arithmetic; they are not plant data and must not be
quoted as such. Units: 1 barrel (bbl) of crude ≈ 159 L ≈ 42 US gal; for a
medium crude of density ~0.85 g/mL, 1 bbl ≈ 135 kg.

### A.1 From crude barrel to product slate — a simplified balance

Consider a refinery configuration with atmospheric/vacuum distillation,
one FCC unit, one hydrocracker, a catalytic reformer, and hydrotreaters.
Assume an illustrative crude assay giving these volume yields after
fractionation (fractions of the crude barrel):

| Fraction | vol% of crude | bbl per bbl crude |
|---|---|---|
| LPG + light ends | 3 | 0.03 |
| Light + heavy naphtha | 20 | 0.20 |
| Kerosene/jet | 15 | 0.15 |
| Diesel | 17 | 0.17 |
| VGO (vacuum gas oil) | 25 | 0.25 |
| Vacuum residuum | 20 | 0.20 |
| **Total** | **100** | **1.00** |

**Conversion step 1 — FCC on VGO.** Illustrative FCC yield vector per
barrel of VGO feed (typical ranges in published literature; unverified):

- gasoline-range product: ~55 vol%
- LPG (C3/C4 olefins): ~15 vol%
- light cycle oil (diesel-range): ~15 vol%
- coke on catalyst + losses: ~15 vol%

Coke is burned in the regenerator and is not a product; crediting ~5 vol%
as regenerator fuel gas and ~10 vol% as true loss, the liquid product is
~85% of feed. For 0.25 bbl VGO:

    FCC gasoline    = 0.25 × 0.55 = 0.138 bbl
    FCC LPG         = 0.25 × 0.15 = 0.038 bbl
    FCC LCO (diesel-range) = 0.25 × 0.15 = 0.038 bbl
    Coke + losses   = 0.25 × 0.15 ≈ 0.038 bbl

**Conversion step 2 — hydrocracking.** Suppose half the VGO (0.125 bbl)
goes to hydrocracking instead of FCC, at a moderate severity tuned to
middle distillates. Illustrative hydrocracker yields per barrel feed:

- naphtha: ~30 vol%
- diesel/jet-range: ~55 vol%
- LPG + light ends: ~10 vol%
- hydrogen consumed: ~1.5–3 wt% of feed (net, after internal H₂ balance)
- little or no coke

For 0.125 bbl feed:

    HC naphtha   = 0.125 × 0.30 = 0.0375 bbl
    HC distillate = 0.125 × 0.55 = 0.069 bbl
    HC LPG        = 0.125 × 0.10 = 0.0125 bbl

**Finishing step — catalytic reforming.** The combined naphtha pool is
straight-run naphtha (0.20 bbl) plus hydrocracker naphtha (0.0375 bbl) ≈
0.24 bbl sent to reforming. Illustrative reformate yields per barrel
reformate feed:

- reformate (aromatic/iso-paraffin gasoline blendstock): ~65 vol%
- hydrogen: ~3–4 wt% of feed (recovered)
- light ends/LPG byproduct: ~10 vol%
- fuel gas + losses: ~25 vol%

    Reformate   = 0.24 × 0.65 ≈ 0.156 bbl
    Reforming H₂: feed ≈ 0.24 bbl × ~119 kg/bbl (naphtha density ~0.75 kg/L)
                  ≈ 28.6 kg; at ~3.5 wt% H₂ yield ≈ 1.0 kg H₂
    (density ~0.75 for naphtha; unverified — illustrative)

**Blending.** Gasoline pool = reformate + FCC gasoline + alkylate +
blending butane/oxygenates minus light-ends balancing. Illustrative
summary per barrel of crude:

| Product | Approx. bbl | Notes |
|---|---|---|
| Gasoline | ~0.42 | reformate + FCC gasoline + alkylate − RVP balancing |
| Jet fuel | ~0.15 | straight-run kero, hydrotreated |
| Diesel | ~0.30 | straight-run diesel + LCO + hydrocracker distillate |
| Residual fuel / coke | ~0.18 | vacuum resid partially upgraded; remainder fuel oil |
| LPG | ~0.06 | FCC + hydrocracker light ends |
| Refinery fuel gas / losses | ~0.09 | flare, fuel gas, processing losses |
| **Total** | **~1.20** | exceeds 1.0 because conversion adds H₂ mass; \
real balance closes on a mass basis (~135 kg in ≈ ~140 kg out with H₂) |

The volume sum exceeding unity is a real effect: hydrogen added in
hydrotreating/hydrocracking increases mass and hydrocarbon volume
slightly (cracking increases mole number). A rigorous balance is done on
mass, not volume. The table above is illustrative — a real refinery
mass balance would be computed on the TBP assay with a process simulator.

### A.2 Hydrogen balance — the refinery's hidden currency

Hydrogen is consumed by hydrotreating and hydrocracking and produced by
catalytic reforming. Illustrative per-barrel flows:

- Hydrotreater demand: all product streams desulfurized; typical total
  H₂ consumption ~0.5–1.5 wt% of crude → ~0.7–2 kg H₂ per barrel
  (unverified, configuration-dependent).
- Hydrocracker: ~1.5–3 wt% of feed; for 0.125 bbl VGO feed (~14 kg)
  ≈ 0.2–0.4 kg H₂.
- Reforming credit: ~1 kg H₂ per barrel of crude processed through the
  reformer (A.1) — typically less than total hydrotreater demand, so SMR
  make-up hydrogen is normally required.

Deficit is made up by steam methane reforming (SMR), which also supplies
export hydrogen. The refinery H₂ balance is a standard LP constraint in
planning models: maximize liquid yields subject to H₂ availability,
sulfur specs, and octane requirements.

### A.3 Sulfur tracking

If the crude contains ~1.5 wt% sulfur (medium sour), 1 bbl ≈ 135 kg
crude carries ~2.0 kg S. Essentially all of it ends up as H₂S in the
sour-water/gas streams after hydrotreating:

    R-S-R′ + 2 H₂ + (catalyst) → R-H + R′-H + H₂S

~2 kg S → ~2.1 kg H₂S per barrel (adds H mass). The H₂S is stripped and
sent to a Claus unit:

    2 H₂S + O₂ → 2 S + 2 H₂O   (partial combustion + catalytic stages)

recovering elemental sulfur (~2 kg per barrel) — the source of most
refinery sulfur production. This is why hydrotreater hydrogen demand and
Claus capacity are coupled in refinery design.

### A.4 Steam-cracker mass balance — olefin yields

Steam cracking converts naphtha to olefins. Illustrative yield vector
per tonne of naphtha feed at typical severity (published values vary
widely with feed PONA and severity; unverified):

| Product | wt% of feed | kg per tonne |
|---|---|---|
| Ethylene | ~30 | ~300 |
| Propylene | ~15 | ~150 |
| Butadiene | ~5 | ~50 |
| BTX aromatics (pygas) | ~15 | ~150 |
| C5+ pygas/naphtha | ~10 | ~100 |
| Fuel oil | ~10 | ~100 |
| H₂ + methane + light ends | ~15 | ~150 |
| **Total** | **100** | **1000** |

Check against stoichiometry: cracking is endothermic and mole-increasing,
so mass is conserved but volume roughly doubles — the "moles roughly
double" rule of thumb explains why light products dominate the mole
balance even when their mass yield is moderate.

**Downstream check — polymer production.** Polyolefins form by addition
polymerization with no small-molecule byproduct:

    n CH₂=CH₂ → [–CH₂–CH₂–]ₙ   (ethylene → polyethylene)

so 1 tonne ethylene → ~1 tonne polyethylene (neglecting comonomers and
catalyst residues). Similarly propylene → polypropylene. The chain from
1 bbl crude to polymer therefore carries an overall mass yield of order
10–15% for a given polymer grade — the fundamental reason petchem
commodity chains are massive in scale and why feedstock cost dominates
margins.

### A.5 Octane blending calculation

Gasoline blending on an octane-number basis is approximately linear by
volume for RON (not exact — interactions exist; real blenders use
(Boost)/pseudo-component models):

    RON_blend ≈ Σ (vol_i × RON_i) / Σ vol_i

Suppose a gasoline pool of 100 arbitrary volume units:

- FCC gasoline: 30 units, RON 93
- Reformate: 35 units, RON 97
- Alkylate: 20 units, RON 96
- Butane/oxygenate balancing: 15 units, RON ~0–90 (ethanol RON ~109 but
  treated separately in modern specs)

    RON_blend ≈ (30×93 + 35×97 + 20×96 + 15×50)/100
              ≈ (2790 + 3395 + 1920 + 750)/100 ≈ 88.6

If the target is 87 RON regular, the pool clears spec; if premium
(91–93) is required, more reformate/alkylate or ethanol is blended.
Actual refinery LP models optimize this blend simultaneously against
RVP, sulfur, benzene, and distillation-curve constraints — the worked
sum above captures only the octane dimension.

### A.6 Crude characterization worked example — API gravity and TBP

**API gravity.** A crude with specific gravity SG = 0.90 at 60 °F:

    γ_API = 141.5/0.90 − 131.5 = 157.2 − 131.5 = 25.7 °API

That places it near the boundary between light (>31.1) and medium
crudes — a medium-density, likely medium-sulfur stream requiring
hydrotreating but not coking for full upgrading.

**TBP cut-point check.** From an assay TBP curve, suppose cumulative
volume distilled is: 5% at 60 °C (light ends), 20% at 180 °C (naphtha
end), 45% at 350 °C (diesel end), 70% at 540 °C (VGO end), 100% at
>565 °C (resid). The cut table in §4.1 maps directly:

- naphtha ≈ 20% − 5% = 15 vol% (light + heavy combined)
- kero+diesel ≈ 45% − 20% = 25 vol%
- VGO ≈ 70% − 45% = 25 vol%
- resid ≈ 30 vol%

These assay-based numbers replace the assumed values in A.1 — the
method is identical: read cumulative % distilled at each cut point and
difference successive values. The refinery's crude slate is just a
weighted sum of such balances over many assays.

**Why it matters economically.** A 5 °API difference in crude quality
changes the residuum yield by several volume percent per barrel. At
~2 million bbl/day throughput, a 3% swing in resid vs naphtha yield is
~60,000 bbl/day of product value — which is why refineries pay for
crude assays and why assay-based planning models (LP with TBP
pseudo-components) are standard.

### A.7 Hydrodesulfurization stoichiometry — checking the hydrogen bill

The overall HDS reaction for a thiophene-type sulfur compound
(simplified):

    C₄H₄S + 4 H₂ → C₄H₁₀ + H₂S

Per mole of organosulfur removed, ~4 mol H₂ consumed (range 3–6 mol
H₂ per mol S depending on compound class — unverified, feed-dependent).
For a diesel stream containing 500 ppm S by mass: 1 tonne diesel
carries 0.5 kg S ≈ 15.6 mol S. At ~4 mol H₂/mol S:

    H₂ demand ≈ 62 mol ≈ 0.125 kg H₂ per tonne diesel

A 50,000 bbl/day diesel hydrotreater (~7,500 t/day) would need
~940 kg H₂/day for desulfurization alone — a concrete sense of why
hydrogen plants are sized in tonnes per day at refineries. Meeting
10 ppm S spec vs 500 ppm feed removes ~98% of the sulfur; most of the
hydrogen goes to C–S bond hydrogenolysis, with the rest saturating
dienes/aromatics that would otherwise consume catalyst.

### A.8 Steam-cracker severity trade-off — a worked comparison

Severity (temperature + residence time) shifts the product slate.
Illustrative naphtha-cracker yields at two severities (published
ranges; unverified — feed PONA dependent):

| Product | High severity (~850 °C, short τ) | High propylene (~780 °C, longer τ) |
|---|---|---|
| Ethylene | ~33 wt% | ~25 wt% |
| Propylene | ~13 wt% | ~18 wt% |
| Butadiene | ~5 wt% | ~4 wt% |
| BTX aromatics | ~12 wt% | ~18 wt% |
| Fuel oil + losses | ~37 wt% | ~35 wt% |

(Values illustrative; real yields also depend on steam ratio, coil
design, and quench.)

The economics: ethylene and propylene have different prices and
downstream demand. A 8-point swing in ethylene yield on a 100,000
tonne/year cracker is ~8,000 t/yr of product — worth tens of millions
of dollars annually, which is why "high-severity vs high-propylene"
campaigns are planned around forecast olefin spreads. Note also that
higher severity raises fuel-oil and methane make, increasing both
feed cost and CO₂ intensity per tonne of olefin — an environmental
trade-off increasingly priced into cracker economics.

### A.9 Isomerization equilibrium — the thermodynamic ceiling

Catalytic isomerization of n-butane to isobutane:

    n-C₄H₁₀ ⇌ i-C₄H₁₀    (same carbon number → Δn = 0, pressure has no
                         direct equilibrium effect; T is the lever)

With equal moles on both sides, the equilibrium expression reduces to a
ratio of mole fractions. At ~150 °C (typical Pt/chloride-on-alumina
operating point), published equilibrium values put the isobutane fraction
near 60–70 mol% (unverified — check source data; the exact value is
feed-composition dependent because real feeds contain C5+). Taking a
representative K ≈ x_iC4/x_nC4 = 1.8:

    X_eq = K/(1+K) = 1.8/2.8 ≈ 0.64

So even at infinite catalyst activity and residence time, ~64% of the
n-butane feed can isomerize; the remaining 36% is thermodynamically
locked. This is why isomerization units recycle unconverted n-paraffins
and why the unit is described as "equilibrium-limited" (§5.6): rate
constants are fast compared to the approach to equilibrium, so reactor
volume beyond a point buys nothing. Raising temperature shifts K toward
n-paraffin (endothermic isomerization direction, ΔH ≈ +8–10 kJ/mol —
unverified); lowering temperature favors isobutane but slows kinetics and
promotes cracking side reactions. The design sits at the intersection of
the two curves — a textbook case of thermodynamics, not kinetics,
setting the yield ceiling.

### A.10 Hydrotreating vs hydrocracking — the hydrogen/middle-distillate trade

Hydrotreating removes heteroatoms without changing the carbon skeleton
much; hydrocracking breaks C–C bonds and consumes far more H₂. For the
same VGO feed (illustrative):

- Hydrotreating to ULSD spec: H₂ ~1.5–3 wt% of feed, product ≈ feed
  in volume, sulfur → <10 ppm.
- Hydrocracking to diesel/jet: H₂ ~3–5 wt% of feed, ~10–15% volume
  shrinkage to lighter products, near-zero aromatics in naphtha cut.

Choosing hydrocracking over hydrotreating+simple separation converts
heavy gas oil into more valuable middle distillates at the cost of
hydrogen and catalyst (NiMo hydrocracking catalyst ~$10–20k/m³ class,
unverified). The refinery LP resolves this per barrel: hydrocrack VGO
when distillate cracks are strong, hydrotreat and sell fuel oil when
resid values are high. This unit-level decision is the economic heart
of "conversion depth" — every refinery's complexity (number of
hydrocrackers, FCCs, cokers) is a capital bet on the product slate.

### A.11 FCC vs hydrocracker — same VGO barrel, different product

Two ways to convert one barrel of VGO (~130 kg, ~850 kg/m³ density —
unverified, assay-dependent):

- **FCC** (A.1): ~55% gasoline-range, ~15% LPG, ~15% LCO, ~15% coke —
  liquid yield ~85% of feed, hydrogen *produced* indirectly via
  gasoline-blend value but essentially no net H₂ consumption.
- **Hydrocracking** (A.10): ~30% naphtha, ~55% middle distillates,
  ~10% LPG — liquid yield ~95% (little coke), but consumes
  ~3–5 wt% H₂ of feed ≈ 4–6.5 kg H₂ per barrel VGO.

The product-value trade: FCC maximizes gasoline volume and octane;
hydrocracking maximizes middle-distillate (diesel/jet) yield and
quality. The energy trade: FCC's heat comes from burning its own coke
(A.12); hydrocracking's heat comes from hydrogen manufacture — at
~50 kWh/kg H₂ (D074 electrolyzer) or ~250–300 MJ/kg thermal (SMR),
the H₂ bill for 0.125 bbl VGO/day-scale units is a major OPEX item.
A refinery runs both because the optimal split is set by the gasoline:
distillate price ratio and hydrogen availability — exactly the LP
structure described in A.2. The case study is that "conversion" is
never one process; it is a portfolio of conversion options whose
relative value shifts weekly with product markets.

### A.12 FCC regenerator heat balance — coke burn as the energy source

The FCC reactor is endothermic (cracking absorbs heat); the regenerator
is exothermic (coke combustion supplies it). A useful sanity check on
whether a unit is self-sustaining:

- Feed rate to FCC: 50,000 bbl/day VGO ≈ 8,000 t/day ≈ 92 kg/s.
- Heat of cracking ≈ +1.4–1.6 MJ/kg feed (illustrative; published values
  vary with feed and conversion — unverified).
- Heat demand ≈ 92 × 1.5×10⁶ ≈ 138 MW thermal.
- Coke yield ≈ 4 wt% of feed ≈ 3.7 kg/s coke ≈ 0.31 kmol C/s.
  Burning carbon: C + O₂ → CO₂, ΔH ≈ −394 kJ/mol C →
  heat released ≈ 0.31×10³ × 394,000 ≈ 122 MW.

Coke burn supplies ~122 MW against ~138 MW cracking demand — the
remaining ~16 MW comes from hot regenerated catalyst sensible heat and
feed preheat (the classic "catalyst heat balance" of FCC operation). If
coke yield drops below ~4–5 wt% (too clean a feed or too low conversion),
the unit cannot sustain its own heat and feed rate must be cut or
supplementary fuel fired. This is why FCC operators track the
catalyst-to-oil ratio and coke-on-catalyst inventory as closely as they
track conversion: the energy balance *is* the constraint.

### A.13 Delayed coking mass balance — the resid upgrader's arithmetic

Delayed coker: vacuum residuum (~550 °C+) is heated to ~450 °C, flashed
into a coke drum where it cracks over ~16–24 h cycles; lighter products
distill overhead, coke remains. Illustrative yield vector per tonne of
resid feed (configuration dependent; unverified):

| Product | wt% | kg per tonne resid |
|---|---|---|
| Coker naphtha | ~18 | 180 |
| Light gas oil | ~22 | 220 |
| Heavy gas oil | ~20 | 200 |
| LPG + fuel gas | ~15 | 150 |
| Petroleum coke | ~25 | 250 |

Check the carbon balance loosely: residuum is ~85–88 wt% carbon;
products average lower C/H ratio in the light ends and nearly pure
carbon in coke, so the mass closes near 100% with hydrogen redistribution
(not shown here — a rigorous balance needs the full assay). The economic
point: ~25% of the feed leaves as solid coke worth roughly fuel-grade
(or anode-grade after calcination at ~1200–1350 °C, which adds ~$100–200/t
processing cost — unverified). Compared to sending the same resid to
fuel oil at resid prices, the coker wins only if the upgraded liquids
command a sufficient premium — the classic "coke vs liquid" optimization
that drives refinery configuration (coker vs resid hydrocracker vs deep
hydrocracking).

### A.14 Aromatics chain — from pygas to PET bottle resin

Trace the molecular yield through the aromatics chain:

- Steam cracker pygas (~150 kg per tonne naphtha feed, A.4) contains
  ~30–40 wt% BTX (unverified — pygas composition varies).
- BTX recovery → mixed xylenes; para-xylene is ~20–24% of the xylene
  pool (thermodynamic equilibrium among the three isomers is roughly
  24:50:26 o:m:p at ~400 °C — check source data).
- Para-xylene oxidation to PTA:

      C₆H₄(CH₃)₂ + 3O₂ → C₆H₄(COOH)₂ + 2H₂O
      M(p-xylene) = 106.17 g/mol; M(PTA) = 166.13 g/mol
      → 1 t p-xylene → ~1.56 t PTA (molar ratio 166.13/106.17)

- PTA + ethylene glycol → PET:
      n PTA + n HOCH₂CH₂OH → [–OCH₂CH₂OOC–C₆H₄–CO–]ₙ + 2n H₂O
      Per repeat unit: M(PTA)+M(EG)−2M(H₂O) = 166.13+62.07−36.03 = 232.2
      vs inputs 228.2 → polymerization adds no mass loss beyond water;
      ~1 t PTA + ~0.27 t EG → ~1.24 t PET (approximate, unverified —
      depends on EG route and process losses).

So per tonne of naphtha cracked: ~150 kg pygas → ~50 kg BTX → ~12 kg
p-xylene → ~19 kg PTA → ~23 kg PET resin. An overall yield of order
**2% by mass** from naphtha to bottle-grade polymer — the honest number
behind "plastics are cheap but petrochemical chains are enormous." Every
stage loses mass (separation tails, isomer recycle, oxidation byproducts),
which is why aromatics complexes are among the largest capital items in
the petrochemical industry.

### A.15 Alkylation mass balance — where the butylene goes

Alkylation combines light olefins with isobutane/isobutene over acid
catalyst:

    i-C₄H₁₀ + C₃H₆ → C₇H₁₆ (propylene alkylate)   (simplified;
    real alkylate is a C7–C12 branched-paraffin mixture)

For a unit processing 10,000 bbl/day of C3/C4 olefin feed blended with
isobutane (typical olefin:isobutane ratio ~1:10–1:15 molar to suppress
oligomerization — unverified):

- Olefin feed ≈ 10,000 bbl/d × ~5.5 lb/gal ≈ 55,000 lb/d ≈ 25 t/d.
- At ~95% olefin conversion and ~90% selectivity to alkylate
  (illustrative): ~21 t/d alkylate.
- Isobutane consumed ≈ stoichiometric ~2 mol iC4 per mol olefin ≈
  ~30–40 t/d — supplied partly fresh, partly by butane isomerization.
- Acid consumption and HF/ionic-liquid inventory are the hidden costs;
  ionic-liquid units eliminate the HF safety burden but pay solvent
  makeup.

The gasoline blender then values this alkylate at ~95–97 RON with near-
zero aromatics — a compliance asset (benzene/RVP specs) as much as an
octane asset, which is why alkylation capacity is built even in markets
where octane alone would not justify it.

### A.16 Cetane quality — a worked diesel check

Diesel quality is set by cetane number (CN) — ignition delay, the diesel
analog of octane. The standard estimator is the cetane index per
ASTM D4737, which combines distillation recovery temperatures (10%, 50%,
90% volume distilled), density, and sulfur into a CN prediction. The
exact coefficients are tabulated in the standard and are easy to
misremember, so rather than reproduce a formula here, the reliable
operational statement is: **CI rises when the mid-distillate recovery
temperature drops** (lighter, more paraffinic front-end) and falls with
higher density and aromatic content. Worked comparison: two ULSD diesels
of identical density and sulfur, but one with 50% recovery at ~250 °C
(faster, naphthenic/paraffinic front-end typical of hydrocracking) and
one at ~310 °C (aromatic-heavy straight-run): the former scores several
cetane numbers higher and needs no improver; the latter may need
2-ethylhexyl nitrate at ~0.1–0.5 vol% — expensive and a NOx liability.
This illustrates the general refinery lesson: every product specification
is a distillation-curve or composition constraint that maps back to unit
severities and feed selection.

### A.17 Refinery complexity — the cost of conversion capacity

A useful comparative metric is the **complexity index** (a weighted sum
of unit capacities relative to crude distillation = 1.0; the weights are
proprietary — unverified). Typical values: simple "hydroskimming"
refinery ≈ 1–3, medium conversion ≈ 5–8, full-conversion refinery with
hydrocracking and coking ≈ 10–15. The capital cost follows complexity:
a barrel of crude distillation capacity costs on the order of
$1,000–3,000/bbl-day while FCC/hydrocracker capacity adds several times
that per unit of feed (order-of-magnitude; unverified — check current
cost indices). The economics of A.1–A.15 explain why: conversion units
exist to close the gap between residuum value (low) and distillate
value (high). A refinery that only distills captures maybe 40–50% of
crude value; a complex refinery captures 80–90%. The margin difference
— the crack spread — is what pays for the complexity, and it is why
refinery investment is a decades-long bet on product demand and crude
differentials.

### A.18 Takeaway

Refinery mass balances are bookkeeping exercises with three lessons:
(1) conversion units rearrange mass and moles, so volume and mass yields
diverge; (2) hydrogen and sulfur are conserved currencies that couple
otherwise separate units; and (3) every product spec (octane, sulfur,
RVP) is a blend constraint, so optimization happens at the pool level,
not the unit level.


## Appendix B — Additional worked examples and case studies (v0.4)

### B.1 Fenske minimum stages and Underwood minimum reflux — a vacuum naphtha splitter

A C5/C6 splitter under vacuum must separate a light naphtha cut into a
C5-rich overhead and a C6-rich bottoms product. Key relative volatility
between the light key (LK, C5) and heavy key (HK, C6) is α ≈ 2.2
(illustrative for this boiling range at ~0.3 bar — real α varies along
the column and is usually handled by a shortcut with a mean value;
unverified).

**Specification.** Feed F = 100 (mol units), z_LK = z_HK = 0.50.
Overhead must recover 95% of the LK; bottoms must retain 95% of the
HK. Choose D so the balances close:

    LK overhead = 47.5, bottoms = 2.5 → xD_LK = 47.5/D
    HK bottoms = 42.5, overhead = 7.5 → xD_HK = 7.5/D
    D = 47.5 + 7.5 = 55 → xD_LK = 0.864, xD_HK = 0.136
    xB_LK = 2.5/45 = 0.056, xB_HK = 0.944

**Fenske equation** for minimum theoretical stages (total condenser,
reboiler counts as a stage):

    N_min = ln[ (x_LK/x_HK)_D · (x_HK/x_LK)_B ] / ln α
          = ln[ (0.864/0.136) · (0.944/0.056) ] / ln 2.2
          = ln(6.35 × 16.86)/0.788 = ln(107.1)/0.788 ≈ 5.9

So about **6 theoretical stages** are the thermodynamic floor — no
amount of reflux or capital can beat this; it is set purely by
separation difficulty (α) and product purities.

**Underwood minimum reflux** for saturated-liquid feed (q = 1). The
root θ of Σ α_i z_i/(α_i − θ) = 1 − q = 0:

    2.2(0.5)/(2.2 − θ) + 1.0(0.5)/(1.0 − θ) = 0
    → 1.1(1 − θ) + 0.5(2.2 − θ) = 0 → θ = 1.375

Then R_min + 1 = Σ α_i xD_i/(α_i − θ):

    R_min + 1 = 2.2(0.864)/(2.2 − 1.375) + 1.0(0.136)/(1.0 − 1.375)
              = 1.901/0.825 − 0.136/0.375 = 2.304 − 0.363 = 1.941
    R_min ≈ 0.94

A practical column runs at R ≈ 1.3–2 × R_min and needs roughly
N ≈ 8–12 actual trays after tray efficiency (~60–80% for this
service). The economic meaning: the Fenske/Underwood pair brackets the
design — stages bought below N_min are wasted money, reflux above
~2×R_min buys purity you already have at sharply rising reboiler duty.
Every "why does this column have 40 trays?" question in a refinery is
this calculation with a different α profile (and α is never really
constant — the shortcut uses a geometric mean, which is why rigorous
design uses a stage-by-stage or inside-out method).

### B.2 Hydrocracker yield slate — a mass and hydrogen balance

Take a hydrocracker processing 100 t·h⁻¹ of vacuum gas oil (VGO).
Typical product slate (illustrative, unverified — configuration and
catalyst dependent): naphtha 45 t, kerosene/jet 20 t, diesel 25 t,
unconverted bottoms recycle 10 t. Feed sulfur ≈ 2.5 wt%, product
sulfur ≈ 0.05 wt% (ULSD-spec diesel).

**Sulfur balance → hydrogen bill.**

    S removed = 100 × (0.025 − ~0.003) ≈ 2.2 t·h⁻¹
    H₂S formed = 2.2 × M(H₂S)/M(S) = 2.2 × 34.08/32.06 ≈ 2.34 t·h⁻¹
    H₂ to H₂S = 2.34 × 2.016/34.08 ≈ 0.14 t·h⁻¹

Hydrogenation of aromatics/olefins and cracking to lighter products
consumes roughly 1.0–1.5 t·h⁻¹ additional H₂ (typical total hydrocracker
consumption 1.2–1.7 wt% of feed — unverified). Total ≈ 1.3 t·h⁻¹ of
H₂, i.e. ~1.3% of feed. At $1.5–3/kg H₂ (merchant or captured, unverified)
that is $2–4 per barrel of feed processed — small per barrel but
~$60–120k/day at 100 t·h⁻¹ scale, which is why hydrogen availability
(own steam methane reformer vs pipeline) is the binding constraint on
hydrocracker run length, not catalyst.

**Volume/mass note.** Feed density ≈ 0.92 kg·L⁻¹, products ≈ 0.75–0.80
kg·L⁻¹: 100 t of VGO occupies ~109 m³ but yields ~125–130 m³ of
products — a ~15–20% *volume* gain even though mass is conserved
(H₂ adds ~1.3 t of mass). This is the same mass-versus-volume divergence
flagged in A.18's takeaway: hydrocracker "yield" quoted in volume % is
always higher than mass %, and both are quoted relative to feed volume,
which is why yield numbers in the literature seem to exceed 100%.

### B.3 Naphtha reformer — yield and octane uplift arithmetic

Catalytic reforming converts C6–C8 naphthenes/paraffins to aromatics
plus H₂. A unit processing 100 m³·h⁻¹ of heavy naphtha typically yields
~70–78 vol% reformate and ~2–3 wt% H₂ on feed (unverified —severity
dependent). If feed RON ≈ 65 and reformate RON ≈ 97–100, the octane
uplift is the entire economic point: the same hydrocarbon skeleton is
rearranged, not cracked, so carbon is conserved but value per barrel
roughly doubles.

**Blend check** — can the refinery pool hit a target RON of 93.3
(with 10% ethanol, E10, the finished-gasoline RON target ≈ 93–94,
unverified) using three streams, minimizing cost? Streams (kbpd,
illustrative): FCC naphtha RON 92.5, RVP 9.5 psi, cost index 1.0;
reformate RON 98.0, RVP 2.8, cost 1.6; alkylate RON 97.0, RVP 7.5,
cost 2.2. Constraints: Σx = 1, ΣRON·x ≥ 93.3, ΣRVP·x ≤ 9.0 psi,
x ≥ 0.

Try the intuitive answer first — reformate-rich blend x = (0.5 FCC,
0.5 alkylate): RON = 0.5(92.5)+0.5(97) = 94.75 ✓, but cost 1.6.
Can cheap FCC naphtha go higher? RVP binds: with x_FCC = f, remainder
alkylate, RVP = 9.5f + 7.5(1−f) ≤ 9.0 → f ≤ 0.75. At f = 0.75:

    RON = 0.75(92.5) + 0.25(97.0) = 69.375 + 24.25 = 93.63 ≥ 93.3 ✓
    RVP = 0.75(9.5) + 0.25(7.5) = 9.00 psi (at the limit)
    cost = 0.75(1.0) + 0.25(2.2) = 1.30

So the RVP ceiling, not the octane floor, forces reformate out of the
blend — the reformer is economically justified by *octane supply for
the rest of the pool* (and by aromatics feedstock value), not by this
blending LP alone. Real pool optimization adds sulfur/olefin/benzene
caps, oxygenate interactions, and seasonal RVP specs, but the
structure is identical: every product quality spec is a linear
constraint and the optimum sits at a constraint intersection — exactly
as A.18's takeaway predicted ("optimization happens at the pool level").

### B.4 Case study — cracker feed slate: ethane vs naphtha and the propylene gap

A steam cracker producing 800 kt·yr⁻¹ of ethylene faces a feed
choice. On ethane feed, ethylene yield is ~75–80 wt% of feed
(unverified) with only ~2–4% co-product propylene; on full-range
naphtha feed, ethylene yield is ~30–35 wt% but propylene co-product
rises to ~12–16 wt% and aromatics/butadiene add further value
(unverified — depends on severity). Rough mass balances for the same
ethylene output:

    Ethane route: feed ≈ 800/0.78 ≈ 1,030 kt·yr⁻¹;
                  propylene ≈ 1,030 × 0.03 ≈ 31 kt·yr⁻¹
    Naphtha route: feed ≈ 800/0.33 ≈ 2,420 kt·yr⁻¹;
                   propylene ≈ 2,420 × 0.14 ≈ 340 kt·yr⁻¹

The ~310 kt·yr⁻¹ propylene gap must be closed elsewhere: propane
dehydrogenation (PDH), FCC propylene, or ethylene/2-butene metathesis.
At propylene values of $800–1,200/t (unverified), the difference between
feedstocks is worth hundreds of millions per year — which is why
"ethane crackers in a propylene-short world" is a recurring industry
debate, and why metathesis units were built specifically to convert
ethane-cracker ethylene + butenes back into propylene. The mass-balance
lesson is the same one that runs through this treatise: product yields
are not fixed by chemistry alone — they are the output of a feedstock,
a severity (severity raises olefins at the cost of coke and fuel gas,
cf. A.8), and a downstream-value optimization solved jointly.

### B.5 Delay-coker vs solvent deasphalting — resid conversion economics

For a residuum stream of 50 t·h⁻¹, two upgrading routes compete.
Delayed coking (A.13) converts ~75–80 wt% to liquids+gas with ~20–25%
coke make; solvent deasphalting (SDA) rejects asphaltenes physically
with ~no reaction but produces a deasphalted oil needing further
hydrotreating and a ~10–15 wt% asphalt byproduct sold at fuel-oil or
road-base value (illustrative; unverified). Quick comparison per 100 t
of resid feed:

    Coker:   ~78 t liquids (naphtha/diesel/gas oil) + ~22 t petcoke.
             Petcoke value ~$200–400/t (anode-grade higher) → the coke
             is a low-value but storable byproduct; liquids need
             hydrotreating for sulfur.
    SDA:     ~80–85 t deasphalted oil (DAO) + ~12–15 t asphalt +
             ~3–5 t solvent losses. DAO yields good diesel-range
             material after hydrotreating; asphalt is worth less than
             DAO but more than petcoke per tonne.

The decision is not which makes "more" product — SDA conserves more
hydrogen-rich material (no coke formation) but shifts the upgrading
burden downstream (DAO still needs HDS/hydrocracking), while the coker
concentrates the worst material into a solid that is easy to handle
but worth little. In LP terms both are resid-conversion options with
different hydrogen intensity, byproduct credit, and capital intensity —
and both exist in the same modern refinery precisely because the
optimal mix depends on the resid quality (MCR), local hydrogen and
coke prices, and whether an anode-grade coke market is nearby. This is
the frontier of the treatise's theme: refinery "units" are not
independent — they are nodes in a hydrogen-and-carbon network whose
economics is solved globally, not barrel by barrel.

### B.6 Polymer chain yield — from cracker ethylene to LDPE pellet

A refinery/petrochemical complex quotes olefin yields at the cracker,
but the value is realized several steps downstream. Track 1 tonne of
cracker ethylene through to high-pressure LDPE (illustrative yields,
unverified — initiator, recycle, and grade dependent):

    Ethylene → LDPE polymerization: monomer-to-polymer yield ~0.97–0.985
      (small losses to oligomers/recycle vents)
    Polymer pelletizing with additives: ~0.98 of reactor output becomes
      saleable pellet (fines/dust recycled)

Net: ~0.95–0.97 t of LDPE pellet per tonne of ethylene charged — the
"chain yield." The corollary for the complex LP: a kt of ethylene is
worth its polymer value only if the polymerization unit runs; every
percent of yield lost at each step is a percent of ethylene value
stranded. This is why modern complexes integrate the olefin plant and
polyolefin plant on one site — the ethylene/propylene ratio from the
cracker (A.8 severity) is matched to the polymer slate (LDPE/HDPE/PP/
L/LDPE ratios) in a single optimization, and "petrochemical yield"
quoted in company reports is really a chain calculation like this one,
not a single reactor yield.

### B.7 Case study — refinery hydrogen network pinch

Modern conversion refineries are hydrogen networks: the SMR/hydrogen
plant supplies HDS, hydrotreater, and hydrocracker units, and the
hydrogen balance is often the binding constraint on crude slate. Worked
sketch for a medium refinery (illustrative, unverified):

    H₂ demand:  hydrotreaters ~0.8 kt·d⁻¹, hydrocracker ~1.3 kt·d⁻¹,
                reformer off-gas credit ~+0.4 kt·d⁻¹ (recovered)
                → net ~1.7 kt·d⁻¹ H₂ needed
    H₂ supply:  SMR at ~70% on-stream, ~2.0 kt·d⁻¹ capacity → pinch of
                ~0.3–0.5 kt·d⁻¹ during SMR turnaround

The pinch is handled three ways, all visible in the LP: (i) buy
merchant H₂ (pipeline or tube-trailer) at a premium — cheap in small
quantities, ruinous at scale; (ii) swing hydrocracker severity down and
raise FCC severity — trading hydrogen intensity for catalyst/octane that defines the modern
refinery); (iii) run the residue deeper into coking, which *produces*
hydrogen-rich gas that can be reformed — coke making is partly a
hydrogen-generation strategy. Quantitatively, moving 10% of hydrocracker
feed to delayed coking might add ~0.15 kt·d⁻¹ of net H₂ equivalent but
adds petcoke make and loses middle-distillate yield — the LP weighs
those against the cost of a hydrogen plant turnaround. The case-study
lesson generalizes beyond hydrogen: every refinery utility (sulfur
recovery, power, steam) is a network with its own pinch, and the
"optimal" operation is a simultaneous solution, not a sequence of unit
optimizations — the same conclusion as §7's heat-integration logic
applied to mass and hydrogen.
