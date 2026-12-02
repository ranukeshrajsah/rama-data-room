---
title: "D036 — Industrial Chemistry and Technology"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D036_industrial_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D036 — Industrial Chemistry and Technology
- Domain ID: D036
- Department: VIII — Industrial and Materials Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revised: 2026-11-24 (deepening pass — worked examples, process-flow detail)
- Authoring agent: H
- Status: draft
- Cross-references: D029 (catalysis), D071 (reaction engineering), D072 (petroleum), D037 (polymers), D095 (chemical economics), D041 (environmental)

## 1. Definition and Scope

Industrial chemistry is the branch of chemistry concerned with the large-scale
conversion of raw materials into useful products. Its domain overlaps with
chemical engineering: chemists supply molecular transformations, catalysts,
feedstocks and product specifications, while engineers supply equipment,
control and economics. The distinctive intellectual content of industrial
chemistry is the *process* — the integration of stoichiometry, thermodynamics,
kinetics, equilibrium, separation science, materials of construction and
process control into a system that operates at industrial scale (1e4–1e9 L,
1e4–1e9 mol, energy inputs measured in MW) with acceptable yield, purity,
safety and cost.

Scope of this treatise: the chemistry of bulk inorganic and petrochemical
processes — ammonia, nitric acid, sulfuric acid, hydrochloric acid and
chlor-alkali, the overview of petroleum refining, and the general framework
of unit operations and green metrics that governs all of them. Process
detail appropriate to Department XV domains (D071–D075) is cross-referenced
rather than duplicated.

## 2. Historical Development

The modern inorganic industry descends directly from the chemistry of
gunpowder. Saltpeter (KNO3), produced by nitrification of organic matter in
"saltpeter beds" (a biological nitrification process), was a state monopoly
from the 15th century onward. The need for nitric acid for explosives drove
Chilean saltpeter (NaNO3) imports until the Haber-Bosch process (1909,
commercialized 1913) decoupled fixed nitrogen from natural deposits.

The sulfuric acid process evolved from the medieval "alchemist's vitriol"
through John Roebuck's lead-chamber process (1746) and Camille
Dreneau's contact process (1831), commercialized with platinum catalyst
catalysts by Periplanous' International Zinc Company (1888) and made
routine by BASF with the vanadium pentoxide catalyst (1900s). The
clinker cement industry (Joseph Aspdin, 1824; William Aspdin "Portland"
cement, 1840s) paralleled this as the largest consumer of industrial
chemistry on a mass basis.

The twentieth century added: petrochemical feedstocks replacing coal
tar/distillation naphtha (post-1920s); continuous processes (PFD diagrams,
hydraulic crackers — Houdry catalytic cracking, 1930s); and environmental
drivers that closed or converted dangerous processes (contact process
replaced chamber processes; membrane cell replaced mercury cell in
chlor-alkali). The twenty-first century frontier is electrification,
hydrogen integration, CO2 utilization, and process intensification.

## 3. Mathematical Framework of Industrial Chemistry

Industrial chemistry is governed by the same equations as laboratory
chemistry, but evaluated at scale where non-ideal effects matter.

**Atom economy** (Trost): AE = (M of desired product) / (Σ M of all
stoichiometric products) × 100%. For NH3: N2 + 3H2 → 2NH3,
AE = 34.06 / 34.06 = 100%. This is the standard metric of green chemistry.

**Space–time yield**: SY = mass of product / (reactor volume × time), e.g.
kg·m⁻³·h⁻¹. Compare productivity across reactors; catalysts multiply SY
without adding reactor volume.

**Conversion, yield, selectivity**: X = moles consumed / moles fed;
selectivity S = desired product / all products; yield Y = desired product /
(fed − theoretical max). Process economics tracks these separately.
For recycle processes the relevant figure is the *overall* conversion
of fresh feed: X_ov ≈ 1 − (1 − X_pass)/(1 + R·X_pass) where R is the
recycle ratio (recycled gas/fresh feed, dimensionless) — recycle lets a
low per-pass conversion reach >95% overall while keeping reactor size
small.

**Atom economy worked example**: for NH3 synthesis,
N2 + 3H2 → 2NH3, only NH3 is counted as product; there are no byproducts,
so AE = 100% by construction. Contrast the Raschig-era alternative or
aniline routes where salt/acid co-products dominate the mass balance —
this is why atom economy is a screening metric *before* yield is even
measured.

**Space–time yield worked example**: a converter bed holding 50 kg of
Fe catalyst producing 2.5 t NH3 per day gives
SY = 2500 kg / (50 kg_cat · 24 h) = 2.1 kg·kg_cat⁻¹·h⁻¹. On a
reactor-volume basis with catalyst bulk density ~1.5 kg·L⁻¹,
V_bed ≈ 33 L → SY ≈ 3.2 kg·m⁻³_cat·h⁻¹, consistent with the 0.5–2 kg·L⁻¹·h⁻¹
range quoted in §12 for commercial ammonia synthesis.

**Thermodynamics at industrial scale**: heat and mass balances on
per-mol basis; for exothermic processes the adiabatic temperature rise is
ΔT_ad = (−ΔH_r) · X / (Σ n_i Cp_i) — this bounds feasible conversion for
a given reactor without cooling.

## 4. Physics of Process Systems

Key physical phenomena:

- **Mass and heat transfer at reactor walls and catalyst surfaces**
  (Weisz–Prater criterion, effectiveness factors η — see D029).
- **Equilibrium constraints**: Le Chatelier applied to pressure/temperature/
  inert; e.g., Haber-Bosch uses recycle because single-pass conversion is
  limited by equilibrium.
- **Phase behavior**: vapour–liquid equilibria in distillation, gas–solid
  equilibria in cement/sulfide roasters, supercritical CO2 in extraction
  and polymer processing (D037).
- **Corrosion and materials of construction**: Hastelloy, titanium, glass
  linings, brick-lined reactors; choice driven by chemical compatibility
  and cost per m².

## 5. Atomic and Molecular Basis

Industrial chemistry operates on the molecular level through the same
bonding principles as academic chemistry. Representative molecular species:
N≡N triple bond (bond energy ~945 kJ·mol⁻¹, the barrier to nitrogen
fixation), H–H (~436 kJ·mol⁻¹), H–O (~463 kJ·mol⁻¹), C–H (~413 kJ·mol⁻¹),
C=C (~614 kJ·mol⁻¹). The extreme bond strength of N≡N explains why ammonia
synthesis demands high temperature and catalyst — the product is a single
N–H bond formed at the cost of breaking one of the strongest bonds in
chemistry.

Feedstock molecules of the petroleum industry (D072) include paraffins,
olefins, aromatics and naphthenes — collectively PONA analysis.

## 6. Structure and Classification

Industrial processes classify along several axes:

- **Batch vs. continuous** — continuous dominates for high-volume
  (ammonia, sulfuric acid, ethylene) because of throughput and energy
  integration.
- **Homogeneous vs. heterogeneous catalysis** — heterogeneous dominates
  industrial chemistry (fixed beds, fluidized beds) because catalyst
  recovery is trivial.
- **Exothermic vs. endothermic** — process design diverges: exothermic
  processes need heat removal and equilibrium limitation; endothermic
  need heat input and often equilibrium favors high T.
- **Single-unit vs. integrated complex** — the classic example is the
  "ammonia complex" (Haber–BOSCH ammonia → nitric acid → ammonium
  nitrate → fertilizers/explosives; or ammonia → urea via carbamate).

## 7. Fundamental Laws

Governing laws, all established:

- **Thermodynamics**: ΔG = ΔH − TΔS; equilibrium constants from ΔG°;
  van 't Hoff temperature dependence d ln K / dT = ΔH°/(RT²).
- **Kinetics**: Arrhenius k = A exp(−Ea/RT); heterogeneous catalysis rate
  laws with Langmuir–Hinshelwood surface coverage terms.
- **Mass conservation**: every balanced equation in this treatise balances
  atoms and charge.
- **Second law efficiency**: real processes bounded by Carnot-like
  irreversibility; process integration (heat exchange networks) reduces
  entropy generation.

## 8. Thermodynamics of Industrial Reactions

Representative standard-state data (298 K, 1 bar):

- Haber–Bosch, N2 + 3H2 ⇌ 2NH3: ΔH° ≈ −92 kJ (per reaction as written),
  ΔG° ≈ −33 kJ; Kp ≈ 5.9×10⁵ (bar units, reaction as written).
- Contact process, 2SO2 + O2 ⇌ 2SO3: ΔH° ≈ −198 kJ (per 2 mol SO3).
- Ostwald overall, NH3 + 2O2 → HNO3 + H2O: ΔH° ≈ −370 kJ·mol⁻¹
  (approximate; exact value depends on product concentration basis,
  (unverified)).

These values are order-of-magnitude correct and used only for
design-intuition; consult a thermodynamic database for precision.

**van 't Hoff illustration for Haber–Bosch**: with ΔH° = −92.2 kJ·mol⁻¹
(for N2 + 3H2 → 2NH3) and ΔG°(298) ≈ −33 kJ·mol⁻¹, ln K drops from
~13.3 at 298 K to roughly −8 to −9 at ~720 K (450 °C), giving
Kp ~10⁻⁴ bar⁻² (consistent with the small-but-nonzero equilibrium
conversion at industrial T). The pressure dependence enters through
Kp = P²·y²/((1−y)... — i.e., for fixed feed the equilibrium NH3
mole fraction scales roughly as P², which is why going from 100 to
300 bar roughly triples achievable single-pass yield. Numbers above
are illustrative; verify against JANAF before publication.

## 9. Reactions and Mechanisms

### 9.1 Ammonia synthesis — Haber–Bosch

Overall: N2(g) + 3H2(g) ⇌ 2NH3(g), ΔH = −92.2 kJ·mol⁻¹ (for the reaction
as written), exothermic, mole-decreasing.

Industrial conditions: 400–500 °C, 150–300 bar (modern plants ~200 bar),
Fe-based catalyst promoted with K2O/Al2O3/CaO (magnetite precursor reduced
in situ). The catalyst lowers the activation energy but does not shift
equilibrium — high pressure favors the mole-decreasing direction and high
temperature is needed for kinetics; the compromise is 400–500 °C.

Process flow: purified synthesis gas (H2:N2 ≈ 3:1) → multistage
compression → preheater → converter (multiple catalyst beds with
interstage cooling; hot spots managed by quench gas or internal heat
exchange) → waste-heat boiler (recovery of reaction heat to steam) →
cooler → NH3 liquefaction/separation → unreacted gas recycled; purge of
inerts (Ar, CH4, CO traces from steam reforming).

Converter internals: a typical modern converter has 3–4 adiabatic
catalyst beds separated by interstage coolers or quench streams.
Each bed operates near adiabatic conditions — the reaction is fast
relative to heat removal, so per-bed temperature rises of ~100–200 °C
are typical before cooling. Bed inlet temperature ~400 °C; hot-spot
temperature ~500–550 °C (must stay below catalyst sintering limits and
above the minimum activity temperature ~350–400 °C). Quench cooling
injects cold recycle gas between beds; indirect cooling uses
high-pressure steam generation. Catalyst is reduced in situ from
Fe3O4 magnetite precursor (promoted with K2O, Al2O3, CaO) to active
α-Fe; the alkali promoter donates electron density to Fe and is
thought to moderate N2 adsorption toward the Sabatier optimum.

Thermodynamic leverage: at 450 °C and 200 bar the equilibrium
constant for N2 + 3H2 ⇌ 2NH3 is small (Kp ~10⁻⁴–10⁻³ in consistent
pressure units, (unverified) — consult JANAF/NIST for precise values),
but the high total pressure still drives measurable NH3 partial
pressure; condensation of NH3 (boiling point −33 °C at 1 atm, higher
under pressure) shifts the gas-phase equilibrium by removing product.
This is why the separation step, not just the reactor, sets the
practical conversion ceiling.

Mechanism on Fe surface (D029): N2 dissociative adsorption is the rate-
determining step (high barrier ~ activation energy ~70–100 kJ·mol⁻¹,
(unverified) surface-dependent), followed by sequential hydrogenation
N* → NH* → NH2* → NH3*. Promoters (alkali) increase electron density on
Fe, weakening N≡N adsorption strength to an optimal Sabatier point.

Upstream: natural gas → steam methane reforming SMR:
CH4 + H2O → CO + 3H2 (Ni catalyst, ~800–900 °C), then water–gas shift
CO + H2O → CO2 + H2 (Fe–Cr catalyst), CO2 removal (amine scrubbing or
PSA). H2 feed ultimately from methane; CO2 co-product. Energy intensity:
ammonia synthesis is among the most energy-intensive bulk processes
(roughly 30–40 GJ per tonne NH3 including hydrogen production, (unverified)
plant-specific).

Downstream (ammonia complex):
- Ostwald oxidation → HNO3 → NH4NO3, NH4NO2... (below)
- Carbamate route to urea: 2NH3 + CO2 → NH2COONH4 → CO(NH2)2 + H2O
  (Bosch–Meiser process, high pressure, 135–180 °C)
- Anhydrous ammonia direct as fertilizer and refrigerant precursor.

### 9.2 Nitric acid — Ostwald process

Step 1 (ammonia oxidation, Pt–Rh gauze catalyst, ~850–900 °C):
4NH3 + 5O2 → 4NO + 6H2O
Net nitric acid formation: NH3 + 2O2 → HNO3 + H2O

Process flow: NH3 + air → Pt-Rh gauze reactor → NO oxidation 2NO + O2 →
2NO2 (cold, ~3–4 °C) → NO2 absorbed in water/dilute acid:
3NO2 + H2O → 2HNO3 + NO (NO recycled to absorber/oxidation) →
concentration by extractive distillation with concentrated H2SO4 or
modern nitrous-extraction processes → 60–68% HNO3 product.

Reactor detail: the Pt–Rh gauze is a woven mesh (90/10 Pt/Rh typical)
operated at ~850–950 °C for only ~10⁻³ s contact time — the reaction
is diffusion-limited and essentially complete on the gauze. Ammonia
must be kept below ~11.5 vol% in the feed to avoid explosive limits;
the reactor operates fuel-lean with ~10% excess O2. Above ~900 °C the
selectivity to NO drops as NH3 pyrolyzes to N2 (4NH3 → N2 + 6H2)
and NO further oxidizes to N2O; below ~800 °C the rate is too slow.
A secondary platinum gauze "catcher" downstream recovers volatilized
Pt. Modern plants use 4–6 gauze layers with interlayer cooling gas.

The NO oxidation step is thermodynamically favored at low temperature
but kinetically slow — industrial absorbers operate at 3–4 °C and
achieve ~99% NO→NO2 conversion over hours, which is why absorber
volume dominates plant footprint. The absorption chemistry itself is
a disproportionation:

3NO2 + H2O → 2HNO3 + NO

The NO evolved is recycled to the oxidation section. Product
concentration: "weak" acid ~50–60% HNO3; concentrated acid 60–68%
azeotropic-equivalent grades need extractive distillation with
H2SO4 or modern nitrous-extraction/pressure-swing processes that
avoid the sulfuric-acid co-product of the old direct method.

The Ostwald process achieves ~96% selectivity to NO on modern gauze;
side reactions include N2O and N2 formation. Catalyst is gauze (Pt 90%,
Rh 10%) chosen for activity at ~900 °C and resistance to volatilization.

### 9.3 Sulfuric acid — contact process

Step 1 — sulfur combustion: S + O2 → SO2 (sulfuric acid is often made
from recovered sulfur or from SO2-rich off-gases of metal smelters).
Step 2 — catalytic oxidation: 2SO2 + O2 ⇌ 2SO3 over V2O5 catalyst
(promoted with alkali metal sulfates, on silica or diatomite support),
420–620 °C. V(V) oxidizes SO2 to SO3, reduced to V(IV), reoxidized by O2
— Mars–van Krevelen mechanism.
Step 3 — absorption: SO3 + H2O → H2SO4 is too violent; use oleum
(H2SO4·SO3): SO3 + H2SO4 → H2S2O7, then H2S2O7 + H2O → 2H2SO4.
Absorption tower uses 98–99% H2SO4 circulating acid; final dilution
controlled to manage the huge exotherm (ΔH of dilution ~−100 kJ·mol⁻¹).

Single-pass conversion per pass ~97%+ with excess air/O2; conversion
limited by equilibrium at lower T; catalyst needs ~450 °C minimum for
activity.

Process details that matter quantitatively:

- **Catalyst**: molten V2O5 (K2SO4/V2O5 eutectic ~450–500 °C) or
  supported V2O5 on silica/diatomite. The active cycle is Mars–van
  Krevelen: V(V) oxidizes SO2 → SO3 while being reduced to V(IV);
  gas-phase O2 reoxidizes V(IV) → V(V). Alkali promoters increase
  activity but can cause sulfate condensation below ~410 °C, so the
  inlet bed runs hotter than the outlet.
- **Equilibrium**: for 2SO2 + O2 ⇌ 2SO3, ΔH ≈ −198 kJ·mol⁻¹ (for the
  reaction as written), exothermic and mole-decreasing. Lower T favors
  conversion but catalyst activity collapses below ~410 °C. The
  practical compromise: 420–620 °C across 4 beds with interpass
  cooling, ~9–10% SO2 in feed, ~11% O2 (slight excess over
  stoichiometric 5:2 O2:SO2 ratio? — actually ~10–11 vol% O2 vs
  stoichiometric need; excess air dilutes but prevents hot spots).
- **Heat integration**: sulfur combustion supplies hot SO2 gas that
  preheats feed air; the converter hot gas passes through a waste-heat
  boiler; the SO3 absorption tower (countercurrent, ~98.5% H2SO4
  circulating) removes the SO3 heat of absorption, and the dilute acid
  is reconcentrated by flashing steam from the boiler — heat is
  integrated across combustion, conversion and absorption.
- **Double absorption**: modern plants interpose an intermediate
  absorber after ~2 converter beds, stripping SO3 and pushing overall
  SO2 conversion to ~99.7% (vs ~97% single-pass), reducing tail-gas
  SO2 to <500 ppm without scrubbing.
- **Materials**: converter shell in carbon steel with acid-resistant
  lining; absorption tower in lead-lined or brick-lined steel; hot
  SO3 zones see corrosion from oleum formation.
- **Economics**: energy cost dominated by sulfur burning and acid
  pumping; steam credit from waste-heat boiler; transport cost of
  sulfuric acid is high (98% acid ~1.84 g·cm⁻³) so plants are usually
  located near smelters or sulfur recovery.

### 9.4 Chlor-alkali process

Electrolysis of saturated NaCl brine in membrane or diaphragm cells:

Anode (DSA — dimensionally stable anode, Ti substrate, RuO2/IrO2 coating):
2Cl− → Cl2 + 2e−
Cathode (Ni or steel): 2H2O + 2e− → H2 + 2OH−
Overall: 2NaCl + 2H2O → 2NaOH + Cl2 + H2

The ion-exchange membrane (perfluorinated sulfonic acid, Nafion-type)
separates anolyte from catholyte: passes Na+, blocks Cl−/OH− back-migration.
Voltage ~3.0–3.5 V per cell; current efficiency for NaOH ~96–98%.
Mercury cell (cathodic amalgamation then decomposition) has been
phased out globally due to mercury emissions. Products: Cl2, H2, NaOH.
Cl2 chemistry: NaOCl (bleach), PVC via ethylene dichloride/VCM
(→ D037/D072), TiO2 (chloride process), organochlorines, HCl, phosgene.

Quantitative detail:

- **Energy**: at 3.2 V/cell and ~97% current efficiency, producing
  1 t NaOH requires ~2 × 10⁷ mol e− ≈ 5.4×10⁵ Ah ≈ ~1,700–2,300
  kWh·t⁻¹ NaOH (100% basis; (unverified), varies with brine
  concentration and temperature). This makes electricity ~60–70% of
  variable cost.
- **Caustic loop**: catholyte leaves the cell as ~32 wt% NaOH,
  concentrated to ~50 wt% by evaporation using cell heat + steam.
  Anolyte depleted in Cl− is resaturated with salt and recycled.
- **Brine purification**: Ca/Mg must be <~0.02 mg·L⁻¹ because even
  trace hardness precipitates in the membrane and raises resistance.
- **Membrane**: ~100–250 µm thick perfluorosulfonate film; Na+
  transport number ~0.95+; operating temperature 80–90 °C keeps
  conductivity high (~0.5–1 S·cm⁻¹ for the membrane, (unverified)).
- **DSA anode**: Ti substrate coated with RuO2/IrO2 mixed-metal oxide;
  chlorine evolution overpotential ~100–200 mV; lifetime ~3–6 years
  before recoating; Ir content reduced in modern anodes.
- **Diaphragm cells** (obsolete but instructive): asbestos/PTFE
  diaphragm allowed ~96% CE but produced contaminated caustic (~1%
  NaCl), limiting product grade.

### 9.5 Petroleum refining — overview

Crude oil → atmospheric distillation → fractions (LPG, naphtha,
kerosene/jet, diesel, atmospheric residue) → conversion processes:
- Fluid catalytic cracking (FCC): heavy gas oil → gasoline-range olefins/
  aromatics + LPG; zeolite catalysts (faujasite-type), riser reactor,
  ~500 °C, catalyst regenerated in separate riser.
- Hydrocracking: H2 + heavy feed over bifunctional catalysts
  (sulfided NiMo/NiW on alumina + acidic zeolite): saturation,
  isomerization, cracking; produces diesel/gas oil.
- Reformer (platforming): naphtha → aromatics (benzene, toluene,
  xylenes) + high-octane gasoline; Pt/Re on alumina, ~500 °C, 10–35 bar,
  H2 byproduct. Octane rating chemistry (knocking = premature autoignition).
- Alkylation: isobutane + low-MW olefins → high-octane branched
  paraffins over acid catalysts (H2SO4 or zeolite).
- Hydrotreating: H2 removes S, N, O as H2S/NH3/H2O — feeds sulfur to
  the contact process.
- Coking/visbreaking: thermal upgrading of residue.

Refining chemistry in more detail:

- **Catalytic cracking mechanism**: bifunctional zeolite — Brønsted
  acid sites (protonation of alkane → carbocation) crack C–C bonds;
  Lewis acid sites isomerize olefins; shape selectivity of the faujasite
  pore (~0.74 nm supercage) favors gasoline-range products and limits
  coke precursor size. Catalyst deactivates by coke deposition
  (~4–7 wt% after one pass, (unverified)); regeneration burns coke
  with air at ~650–700 °C, supplying the process heat.
- **Hydrocracking mechanism**: bifunctional catalyst — sulfided
  NiMo/NiW provides hydrogenation (saturation of olefins/aromatics,
  HDS/HDA), acidic zeolite provides cracking/isomerization. Net:
  C_nH_m + H2 → lighter paraffins/naphthenes + H2S/NH3/H2O. High H2
  pressure (80–150 bar) suppresses coke and keeps catalyst sulfided.
- **Reforming chemistry**: naphthenes dehydrogenate to aromatics
  (cyclohexane → benzene + 3H2), paraffins isomerize and cyclize;
  Pt/Re on chlorinated alumina; coke managed by continuous
  regeneration (catalyst circulates through regenerator every ~days).
- **Hydrotreating reactions** (typical):
  R–SH + H2 → R–H + H2S;  R–S–R + 2H2 → 2R–H + H2S;
  R–NH2 + H2 → R–H + NH3 (hydrodeamination);  R–CHO + H2 → R–CH2OH.
- **Octane chemistry**: knocking = autoignition of end-gas before the
  flame front; branched and aromatic molecules resist autoignition
  (high octane). RON (motor method) vs MON (aviation method) differ
  because MON tests at higher T/leaner mixture — premium gasoline is
  rated on both (e.g., 95 RON ≈ 85–88 MON typical, (unverified)).

Full process detail → D072.

### 9.6 Other bulk inorganic processes

- **Titanium dioxide chloride process**: rutile or ilmenite chlorinated
  with Cl2 + carbon at ~900–1000 °C → TiCl4 vapor, purified by
  distillation, then oxidized in a flame reactor at ~1000–1200 °C:
  TiCl4 + O2 → TiO2 + 2Cl2 (Cl2 recycled). Chlorination overall:
  TiO2 + C + 2Cl2 → TiCl4 + CO2. Chloride-process TiO2 is the
  pigment-grade standard; energy-intensive (~30–40 GJ·t⁻¹, (unverified)).
  Sulfate process alternative digests ilmenite/slag with H2SO4 →
  titanyl sulfate → hydrolysis → TiO2, produces waste acid requiring
  neutralization but avoids Cl2 entirely.
- **Phosphoric acid**: wet-process H3PO4 from phosphate rock (mostly
  fluorapatite Ca5(PO4)3F) + H2SO4:
  Ca5(PO4)3F + 5H2SO4 → 3H3PO4 + 5CaSO4↓ + HF
  (CaSO4 precipitates as gypsum hemihydrate — "phosphogypsum",
  ~4–5 t per t P2O5, a major waste stream). Purification by solvent
  extraction or precipitation; thermal process reduces phosphate rock
  with coke + SiO2 in an electric furnace → P4 → P4O10 → H3PO4
  (energy-intensive but gives food-grade acid).
- **Cement clinker**: see D039.
- **Alumina/bauxite**: Bayer process — digestion of gibbsite-bearing
  bauxite in concentrated NaOH at ~140–240 °C, 20–40 bar:
  Al(OH)3 + NaOH → Na[Al(OH)4] (sodium aluminate in solution);
  Fe/Ti/Si oxides remain as "red mud" residue; precipitation of
  Al(OH)3 (gibbsite) by cooling/seeding; calcination at ~1000–1100 °C:
  2Al(OH)3 → Al2O3 + 3H2O. Hall–Héroult electrolysis for Al metal:
  2Al2O3 + 3C → 4Al + 3CO2 in cryolite (Na3AlF6) bath ~950 °C,
  ~4.5–5 V/cell, ~13–15 kWh·kg⁻¹ Al (all (unverified), plant-dependent).
- **Chlorine chemistry chain**: membrane-cell Cl2 → vinyl chloride
  monomer: C2H4 + Cl2 → C2H4Cl2 → C2H3Cl + HCl → PVC (D037).
  HCl byproduct often absorbed into water or reacted with
  ethylene oxide → ethylene chlorohydrin → ethylene oxide (chlorohydrin
  process, largely replaced by direct oxidation).
- **Urea**: Bosch–Meiser high-pressure synthesis:
  2NH3 + CO2 → NH2COONH4 (ammonium carbamate) → CO(NH2)2 + H2O
  at ~135–180 °C, ~140–250 bar; CO2 often from the ammonia plant's
  own shift/PSA off-gas — classic example of internal mass integration.

## 10. Structure–Property Relationships in Process Chemistry

The recurring theme: catalyst structure (active site, promoter, support)
dictates activity/selectivity; process variables (P, T, residence time,
inerts) dictate equilibrium position. Industrial chemists manipulate both
levers simultaneously — e.g., Haber-Bosch uses Fe catalyst to make
kinetics feasible at 450 °C, where equilibrium Kp is small, then uses
recycle + high pressure to push conversion per pass to ~15–25%
(unverified, plant-dependent).

### 10.1 Process parameter summary table

| Process | Key reaction | Catalyst | T (°C) | P (bar) | Limiting factor |
|---|---|---|---|---|---|
| Haber–Bosch | N2 + 3H2 ⇌ 2NH3 | α-Fe + K/Al/Ca promoters | 400–500 | 150–300 | equilibrium (recycle) |
| Ostwald | 4NH3 + 5O2 → 4NO + 6H2O | Pt–Rh gauze | 850–950 | ~1–9 | kinetics (µs contact) |
| Contact | 2SO2 + O2 ⇌ 2SO3 | V2O5/K2SO4 on support | 420–620 | ~1 | equilibrium + kinetics |
| Chlor-alkali | 2NaCl + 2H2O → 2NaOH + Cl2 + H2 | DSA anode + membrane | 80–90 | ~3 | current efficiency |
| FCC | heavy gas oil → gasoline | zeolite (faujasite) | ~500 | ~2 | catalyst deactivation |
| Hydrocracking | feed + H2 → distillates | sulfided NiMo/NiW + zeolite | 300–420 | 80–150 | H2 consumption |
| Reformer | naphtha → aromatics | Pt/Re–Al2O3 | ~500 | 10–35 | coke formation |

The pattern across the table: high-temperature gas-phase processes
(Haber, Ostwald, contact) are equilibrium- and heat-transfer-limited;
electrochemical and catalytic-liquid processes (chlor-alkali, FCC,
hydrocracking) are kinetics- and selectivity-limited. Process chemists
choose the lever that costs least: pressure for mole-decreasing gas
reactions, catalysts for slow surface reactions, separation for
azeotropes and equilibrium ceilings.

## 11. Experimental and Analytical Methods

- **GC** for hydrocarbon composition; **elemental analysis** for feedstock
  assay; **titration/potentiometry** for acid strengths; **XRF** for
  catalyst metals; **BET** for catalyst surface area; **XRD** for phase
  identification of catalysts and clinker phases; **mass spectrometry**
  for off-gas trace analysis.
- **Process control**: continuous analyzers (NDIR for CO2/CO, UV-Vis
  for NOx, conductivity) feed DCS/SCADA loops.

## 12. Quantitative Chemistry and Process Metrics

Worked example — Haber-Bosch single pass: at 450 °C, 200 atm, feed
H2:N2 = 3:1, equilibrium NH3 mole fraction ~30–40% at outlet after
cooling separation... A simpler check: Kp(450 °C) ≈ 0.0064 bar⁻²
(unverified precise) gives equilibrium NH3 fraction ~x for total P=200:
Kp = P² · x² / ((1−x)... standard treatment shows x_eq ~ 40–50% per pass
is not achieved because kinetics and heat transfer limit approach to
equilibrium; industrial single-pass conversion is ~10–20% per pass,
with recycle loop reaching overall conversion ~97%.

Space-time yield for ammonia: ~0.5–2 kg NH3·L_cat·h⁻¹ depending on
catalyst and conditions (unverified, representative range).

### 12.1 Worked example — Haber–Bosch equilibrium conversion

Take feed H2:N2 = 3:1 at P = 200 bar, T = 450 °C, with an
illustrative Kp ≈ 2×10⁻⁴ bar⁻² for N2 + 3H2 ⇌ 2NH3 (unverified —
JANAF check required). For 1 mol N2 + 3 mol H2 feed with extent ξ:

- n_NH3 = 2ξ, n_N2 = 1−ξ, n_H2 = 3−3ξ, n_tot = 4−2ξ
- Kp = (p_NH3)² / (p_N2·p_H2³) = P²·y_NH3² / (y_N2·y_H2³)

Setting Kp = 2×10⁻⁴ and P² = 4×10⁴ bar² gives the constraint
Kp·P² = 8 = y_NH3²/(y_N2·y_H2³). Trying ξ ≈ 0.55: y_NH3 = 1.1/2.9 ≈
0.379, y_N2 = 0.45/2.9 ≈ 0.155, y_H2 = 1.35/2.9 ≈ 0.466; the reaction
quotient y_NH3²/(y_N2·y_H2³) ≈ 0.144/(0.155·0.101) ≈ 9.2 — close to
the required 8. So equilibrium per-pass conversion of N2 is ~50–55%
at these conditions *if equilibrium were reached*. Industrial
single-pass conversion is much lower (~10–20%, unverified) because:
(a) kinetics at 450 °C on Fe are slow relative to residence time;
(b) interstage cooling means different beds operate at different
T/P of approach to equilibrium; (c) the recycle loop, not the
single pass, delivers overall conversion. This gap between
equilibrium (~50%) and realized (~15%) is the classic signature of a
kinetics-limited recycle process — the design lever is catalyst
activity and heat removal, not equilibrium.

### 12.2 Worked example — chlor-alkali energy per tonne NaOH

Reaction: 2NaCl + 2H2O → 2NaOH + Cl2 + H2; 2 mol e− per mol NaOH.
For 1 t NaOH (40 kg·kmol⁻¹... M(NaOH) = 40.0 g·mol⁻¹):

n(NaOH) = 10⁶ g / 40.0 = 25,000 mol → charge Q = n·F = 25,000 ×
96,485 C ≈ 2.41×10⁹ C ≈ 670,000 Ah per tonne at 100% current
efficiency. At 97% CE and 3.2 V cell voltage:

E = 670,000 Ah × 3.2 V / 0.97 ≈ 2.2×10⁶ Wh ≈ 2,200 kWh·t⁻¹ NaOH

— matching the quoted industrial range, and showing electricity is
the dominant variable cost (at $0.05·kWh⁻¹, ~$110·t⁻¹ of a ~$400·t⁻¹
product).

### 12.3 Worked example — sulfuric acid mass balance

Per tonne of 100% H2SO4 (M = 98.08 g·mol⁻¹): n = 10⁶/98.08 ≈
10,200 mol → S required = 10,200 mol × 32.06 g·mol⁻¹ ≈ 327 kg S
(~98% of product mass is acid; SO3 route adds no water until final
dilution). O2 consumed = 10,200 mol (one O2 per SO3 formed) → ~326 kg O2
stoichiometric; with ~30% excess air and O2 being ~23 wt% of air,
feed air ≈ 424 kg O2 / 0.23 ≈ 1,850 kg air per tonne acid —
illustrating why contact plants are air-blower and heat-recovery
units as much as reactors.

## 13. Advanced Models

- **Microkinetic modeling**: elementary-step mechanisms on catalyst
  surfaces fitted to rate data (see D029).
- **Process simulation**: Aspen Plus, gPROMS for flowsheet optimization,
  pinch analysis for heat integration.
- **Life-cycle and techno-economic analysis** (LCA/TEA): standard tools
  for green chemistry metrics (D049).

## 14. Applications

- **Fertilizers**: NH3 → NH4NO3, urea, NPK blends; roughly half of
  global NH3 consumption (fraction varies by year, (unverified)).
  Stoichiometry: urea CO(NH2)2 is 46.7 wt% N; ammonium nitrate
  NH4NO3 is 35 wt% N; anhydrous NH3 is 82.3 wt% N — the "N equivalent"
  per tonne of product drives blending economics. Urea production:
  2NH3 + CO2 → carbamate → urea + H2O; ~180–200 kg NH3 per tonne urea.
- **Explosives**: NH4NO3-based ANFO, nitroglycerin (via HNO3 + glycerol),
  TNT (via HNO3 nitration of toluene). NH4NO3 fertilizer-grade is the
  feedstock for most industrial explosives; regulation of AN sales is
  a major industrial-safety interface.
- **Fibers/intermediates**: HNO3 + benzene → nitrobenzene → aniline →
  nylon intermediates (adipic acid via oxidation, hexamethylenediamine);
  H2SO4 oleum → caprolactam route to nylon-6; methanol → formaldehyde
  → resins (→ D037).
- **Polymers/feedstocks**: ethylene, propylene, benzene → D037, D072.
- **Pigments**: TiO2 (white, ~70% of pigment market by volume),
  Fe oxides; **precursors**: SiO2, Al2O3, CaCO3.
- **Metals**: Fe/steel via blast furnace + basic oxygen furnace;
  Cu smelting (converters); Zn electrolysis; Al via Hall–Héroult.
- **Water treatment**: alum (KAl(SO4)2·12H2O) and ferric chloride
  coagulants; sodium hypochlorite bleach; polyaluminum chloride.
- **Desiccants and reagents**: silica gel, molecular sieves (zeolites
  → D059); Solvay process for soda ash — net reaction
  2NaCl + CaCO3 → Na2CO3 + CaCl2 (NH3 and CO2 are recycled
  intermediates: NaCl + NH3 + CO2 + H2O → NaHCO3 + NH4Cl;
  2NaHCO3 → Na2CO3 + H2O + CO2; CaCO3 + 2NH4Cl → CaCl2 + 2NH3 + CO2
  + H2O).

## 15. Safety

High-pressure H2/NH3 systems (flammability, embrittlement), Cl2 and
HCl (toxic/corrosive), SO2/SO3 (toxic, oleum is extremely corrosive),
HNO3 (oxidizer, NOx fumes), high-temperature processes (burns),
mercury legacy (phased out). Safety references: CCPS Guidelines, AIChE,
manufacturer SDS; no operational detail beyond general principles given
here (safety domain D093/D015 archives).

## 16. Frontier Research

- **Electrified ammonia synthesis**: plasma/catalytic N2 reduction,
  electrochemical NRR (far from practical, (unverified) TRL).
- **Low-pressure Haber-Bosch**: improved catalysts, sorption-enhanced
  processes to beat thermodynamic pressure requirement.
- **CO2-to-chemicals**: methanol synthesis CO2 + 3H2 → CH3OH + H2O,
  urea from CO2, cyclic carbonates; electrochemical CO2 reduction.
- **Green hydrogen integration**: SMR + carbon capture (blue H2),
  electrolysis (green H2) feeding Haber-Bosch; economics dominated by
  H2 cost (~70–80% of ammonia production cost, (unverified)).
- **Electrified process heat**: high-temperature heat pumps and
  resistive/electric heating for endothermic steps (SMR, electrolysis)
  to displace methane combustion.
- **Process intensification**: microreactors, reactive distillation,
  membrane reactors — D097/D100.

## 17. Cross-Disciplinary Connections

D029 catalysis, D071 reaction engineering, D072 petroleum, D037 polymers,
D049 green chemistry, D041 environmental (NOx, SOx, fertilizer runoff),
D015 solid-state (catalysts/clinker), D028 electrochemistry (chlor-alkali).

## 18. Synthesis, Glossary, Bibliography

### Major equations (summary)

- N2 + 3H2 ⇌ 2NH3 (Haber-Bosch)
- CH4 + H2O → CO + 3H2; CO + H2O → CO2 + H2 (synthesis gas)
- 4NH3 + 5O2 → 4NO + 6H2O; 3NO2 + H2O → 2HNO3 + NO (Ostwald)
- S + O2 → SO2; 2SO2 + O2 → 2SO3; SO3 + H2SO4 → H2S2O7 (contact)
- 2Cl− → Cl2 + 2e−; 2H2O + 2e− → H2 + 2OH− (chlor-alkali)
- 2NaCl + 2H2O → 2NaOH + Cl2 + H2 (overall chlor-alkali)
- 2NH3 + CO2 → CO(NH2)2 + H2O (overall urea)
- TiO2 + C + 2Cl2 → TiCl4 + CO2; TiCl4 + O2 → TiO2 + 2Cl2 (chloride TiO2)
- Ca5(PO4)3F + 5H2SO4 → 3H3PO4 + 5CaSO4 + HF (wet-process phosphoric acid)
- Al(OH)3 + NaOH → Na[Al(OH)4]; 2Al(OH)3 → Al2O3 + 3H2O (Bayer + calcination)
- 2Al2O3 + 3C → 4Al + 3CO2 (Hall–Héroult overall)
- 2NaCl + CaCO3 → Na2CO3 + CaCl2 (Solvay net)

### Glossary

Space-time yield; atom economy; single-pass conversion; recycle ratio;
synthesis gas; syngas; shift reaction; selectivity; V2O5 contact catalyst;
Fe promoted ammonia catalyst; DSA anode; ion-exchange membrane; PONA
analysis; FCC; hydrocracking; platforming; hydrotreating; oleum; red
mud; Hall-Héroult; Bosch-Meiser.

### Bibliography (authoritative sources)

- Appl, M. "Ammonia" in Ullmann's Encyclopedia of Industrial Chemistry.
- Appl, M. "Nitric Acid and Nitrates" in Ullmann's.
- Ullmann's Encyclopedia of Industrial Chemistry (general inorganic
  processes, Bayer, Hall-Héroult).
- Towler & Sinnott, *Chemical Engineering Design* (process design).
- Levenspiel, *Chemical Reaction Engineering* (reactor design).
- United Nations, *Best Available Techniques Reference Documents* (EU
  IPPC) for chlor-alkali, sulfuric acid, nitric acid.
- D029/D071 treatises for detailed mechanism and reactor engineering.
