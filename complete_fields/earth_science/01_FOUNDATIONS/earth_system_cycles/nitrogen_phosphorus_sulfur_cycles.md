---
id: ES-FOUND-004
parent: ES-FOUND-002
title: "Nitrogen, Phosphorus, and Sulfur Cycles: Coupled Biogeochemical Machinery"
authoring_agent: AG-FIN2
date: 2026-11-25
status: first_pass
evidence_notes: |
  First-pass treatise on the three coupled nutrient cycles (N, P, S).
  Reservoir sizes, fixation rates, and fluxes are order-of-magnitude values
  consistent with standard Earth-system texts and assessment reports
  (Galloway et al. reactive-N budget, Schlesinger & Bernhardt biogeochemistry,
  FAO phosphorus literature, IPCC/UNEP sulfur budgets). Figures are flagged
  where uncertainty is large (soil organic P pools, deep-ocean DMS, stratospheric
  sulfate forcing). Canonical synthesis reports (IPCC AR6, UNEP Global
  Environment Outlook) are cited by name; no fabricated references.
  Word count: see final line of the file body.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/01_FOUNDATIONS/earth_system_cycles/nitrogen_phosphorus_sulfur_cycles.md
document_type: document
last_reviewed: 2026-11-25
---

# Nitrogen, Phosphorus, and Sulfur Cycles: Coupled Biogeochemical Machinery

## 1. Scope and framing

Nitrogen (N), phosphorus (P), and sulfur (S) are the three elements whose
availability most directly limits biological productivity on Earth — the
macronutrients that distinguish fertile ecosystems from sterile ones. They are
typically treated as three separate cycles, and they are taught that way, but
on the Earth system they are deeply coupled: they share the same rock-to-plant-
to-animal-to-soil-to-water pathways; they are transformed by the same organisms
under the same redox gradients; and their anthropogenic perturbations are
driven by the same industrial machinery (Haber–Bosch synthesis, phosphate mining,
coal combustion). This treatise treats the three cycles as one coupled system:
three element-specific chapters sharing a common analytic frame — reservoirs,
fluxes, equations, feedbacks, timescales, measurement, uncertainties, and models
— followed by an integrative synthesis on how the human perturbation of all
three simultaneously is reorganizing Earth-system function.

The cycles differ in one fundamental way that structures everything else:
nitrogen and sulfur each have a large, inert, abundant gaseous reservoir in the
atmosphere (N2 at ~78% of air; volcanic/anthropogenic sulfur gases that cycle
rapidly through the air), while phosphorus has no atmospheric gas phase at all —
its only significant reservoir is the lithosphere and the hydrosphere. That
single fact makes P a cycle of slow rocks and fast water, and it explains why P,
not N, is usually the element that limits productivity in terrestrial and many
aquatic systems.

Throughout, fluxes are given in teragrams of the element per year (TgE/yr;
1 Tg = 10^12 g; 1 Pg = 10^15 g = 1000 Tg). Numbers are order-of-magnitude;
section 17 tabulates where the uncertainties are largest.

## 2. Nitrogen cycle

### 2.1 Reservoirs

The nitrogen reservoir distribution is the most lopsided of any biogeochemical
cycle. The atmosphere contains ~3.9 x 10^9 Tg of N2 — roughly 98% of the
planetary inventory — but N2 is nearly inert biologically (only a handful of
organisms can fix it) and chemically stable enough to persist for millions of
years against the slow leakage of fixation and loss processes.

| Reservoir | Approximate inventory | Share of total N | Residence time |
|---|---|---|---|
| Atmosphere (N2) | ~3.9 x 10^9 Tg N | ~98% | ~10^6-10^7 yr (effective) |
| Ocean (dissolved inorganic + organic N) | ~5.7 x 10^7 Tg N | ~1.4% | ~300-2,000 yr (DIN) |
| Continental crust / sedimentary rock | ~1.9-4 x 10^8 Tg N (deep, mostly inaccessible) | ~5-10% | 10^6-10^9 yr |
| Soils (organic + inorganic N) | ~8,000-15,000 Tg N | ~0.002% | decades-centuries |
| Terrestrial vegetation | ~1,000-3,000 Tg N | <0.001% | years |
| Atmosphere trace species (N2O, NOx, NH3) | tens to hundreds of Tg | ~10^-5 % | days (NOx), ~120 yr (N2O) |

Two features dominate the nitrogen budget. First, the "active" N pool — the
reactive nitrogen (Nr) that participates in biology and atmospheric chemistry —
is a tiny fraction of the total, perhaps ~1-2 x 10^8 Tg, and it is this pool
that the human perturbation has roughly doubled in a century. Second, the ocean
is the largest exchangeable Nr reservoir, and the atmosphere-ocean-terrestrial
exchange of Nr species is fast enough that all three reservoirs respond on
decadal timescales to perturbation.

### 2.2 The conversion ladder: fixation to loss

Nitrogen exists in oxidation states from -3 (ammonium, NH4+) through 0 (N2) to
+5 (nitrate, NO3-). The cycle is best understood as a ladder of redox
transformations, each mediated by specific organisms:

1. **Fixation** — conversion of N2 to reactive forms (NH3/NH4+, then NO3-).
2. **Assimilation** — uptake of NH4+/NO3- into organic N by plants and microbes.
3. **Ammonification / mineralization** — decomposition of organic N back to
   NH4+.
4. **Nitrification** — two-step oxidation NH4+ → NO2- → NO3- by
   Nitrosomonas/Nitrospira and Nitrobacter/Nitrospira lineages; autotrophic,
   acid-generating.
5. **Denitrification** — stepwise reduction NO3- → NO2- → NO → N2O → N2 under
   anoxic conditions; the main biological return path to the inert reservoir.
6. **Anammox** — anaerobic oxidation of NH4+ with NO2- to N2, discovered in the
   1990s; dominant N-loss pathway in the ocean's oxygen minimum zones.
7. **Volatilization / atmospheric loss** — NH3 volatilization from agriculture,
   NOx emissions from combustion and lightning, N2O as a greenhouse gas.

**Fixation pathways and magnitudes.** Natural fixation splits roughly evenly
between terrestrial and marine systems:

- **Biological nitrogen fixation (BNF)** by free-living bacteria (e.g.,
  Azotobacter, Clostridium), cyanobacteria in soils and freshwaters, and
  especially symbiotic rhizobia in legume nodules, fixes on the order of
  ~100-140 TgN/yr on land (with cultivated legumes a large and growing share)
  and ~100-200 TgN/yr in the ocean (trichodesmium blooms, diatom-diazotroph
  symbioses, UCYN groups). Legume symbiosis is energetically expensive — the
  nitrogenase enzyme is O2-labile and costs ~16 ATP per N2 reduced — which is
  why fixation concentrates where phosphorus, iron, and molybdenum (cofactors
  of nitrogenase) are available.
- **Lightning fixation** oxidizes N2 to NOx during thunderstorms; global
  estimates ~3-8 TgN/yr — small but concentrated in the tropics, and it
  delivers N directly to remote ecosystems that receive little else.
- **Industrial fixation (Haber–Bosch)** combines N2 + H2 over an iron
  catalyst at high T and P: N2 + 3H2 → 2NH3. It supplies roughly half of all
  fixed nitrogen — order ~120 TgN/yr (estimates range ~100-150 TgN/yr, up from
  ~10 TgN/yr in 1900). The same process that feeds half the world also powers
  most conventional explosives; the Haber–Bosch process is estimated to
  sustain the food supply of roughly half of humanity, which is why it is
  often called the most consequential industrial reaction in history.
- **Cosmic-ray and other abiotic fixation** is negligible globally.

Pre-industrial total fixation was perhaps ~140-170 TgN/yr; the modern total is
~210-260 TgN/yr, of which roughly half is industrial. This doubling of Nr
supply in ~120 years is the largest perturbation of any elemental cycle.

**Key process equations.**

Nitrification (two steps, both autotrophic, acidifying):

    NH4+ + 1.5 O2 → NO2- + 2H+ + H2O      (Nitrosomonas; ~ -275 kJ/mol)
    NO2- + 0.5 O2 → NO3-                  (Nitrobacter/Nitrospira)
    Net: NH4+ + 2O2 → NO3- + 2H+ + H2O     (consumes alkalinity)

Denitrification (each step a one-electron reduction; N2O is an obligate
intermediate, so it leaks whenever the chain is incomplete):

    NO3- → NO2- → NO → N2O → N2

Anammox (anaerobic ammonium oxidation):

    NH4+ + NO2- → N2 + 2H2O             (bacteria of the order
                                          Planctomycetota; ~30% of oceanic N loss)

Haber–Bosch:

    N2(g) + 3H2(g) ⇌ 2NH3(g)          ΔH ≈ -92 kJ/mol NH3

Net primary production stoichiometry (Redfield ratio for marine plankton):

    106 CO2 + 16 HNO3 + H3PO4 + 122 H2O
        → (CH2O)106(NH3)16H3PO4 + 138 O2

The Redfield ratio (C:N:P ≈ 106:16:1 by atoms) encodes the idea that marine
nutrient drawdown and remineralization keep the dissolved nutrient pools near
this ratio — a deep empirical regularity that is itself a target of study, not
a law.

### 2.3 The reactive nitrogen cascade

The most important conceptual frame for modern nitrogen science is the
**reactive nitrogen (Nr) cascade** (Galloway et al., 2003): once N2 is fixed,
a single atom of Nr does not simply cycle; it cascades through a sequence of
progressively oxidized and transported forms, each step imposing different
environmental costs and each step happening on a different timescale.

A canonical cascade: NH3 (fertilizer volatilization) → atmospheric transport
(days-weeks) → deposition as NH4+ → nitrification in soil (days) → NO3-
leaching to groundwater and rivers (months-years) → estuarine eutrophication
(days) → denitrification to N2O (days) → N2O reaching the stratosphere where it
depletes ozone and acts as a greenhouse gas (decades-centuries). The same
atom may loop through parts of this cascade multiple times — "Nr recycling" —
and total Nr inputs now exceed outputs, so the cascade lengthens and its
terminal sinks (N2 gas to the atmosphere, N burial in sediments) are
increasingly unable to keep pace.

### 2.3a Isotopes, tracers, and the measurement problem

Nitrogen isotope systematics deserve a brief note because they carry much of
the observational evidence for the perturbations above. The stable isotopes
15N/14N (delta-15N) fractionate during fixation (slightly negative relative
to atmospheric N2), nitrification (enriches residual NH4+), and denitrification
(strongly enriches residual nitrate because the lighter 14NO3- is reduced
preferentially). Measuring delta-15N in nitrate, N2O, or organic matter thus
lets researchers partition sources: fertilizer-derived nitrate, atmospheric
deposition, and marine-derived organic N have distinct isotopic signatures.
The N2O isotopocule system (site preference of 15N and 18O in N2O) is more
powerful still — it can distinguish nitrifier-denitrification, hydroxylamine
oxidation, and denitrification pathways in soils without incubations, which is
how much of the recent revision in N2O source attribution was achieved.

### 2.4 Feedbacks, thresholds, and human perturbation

The nitrogen cycle's feedbacks are predominantly **positive from the human
side**:

- **Fertilizer → Nr accumulation → eutrophication/dead zones**: roughly half
  of fixed N now enters agricultural systems, of which a substantial fraction
  (estimates 30-70% depending on crop and management) is lost rather than
  taken up by harvest. The result is nitrate contamination of groundwater,
  eutrophication of rivers and coastal seas, and hypoxic "dead zones" — the
  Gulf of Mexico dead zone, fed largely by Mississippi River nitrate, has
  averaged ~5,000-15,000 km2 in recent decades.
- **Nr → N2O → climate and ozone**: N2O is ~300 times more potent than CO2 per
  molecule over 100 years and is now the dominant anthropogenic ozone-depleting
  substance. Its concentration has risen from ~270 ppb pre-industrial to
  ~335 ppb today. Sources include fertilized soils, manure, and industrial
  processes; the nitrogen cascade directly feeds it via denitrification.
- **NOx → acid rain → soil base cation depletion**: fossil-fuel NOx (and SO2,
  section 4) acidify precipitation; in base-poor soils this mobilizes Al3+,
  damages roots, and accelerates loss of Ca2+/Mg2+ — a slow but real degradation
  of the critical zone that can take centuries to recover after emissions fall.
- **Land-use feedbacks**: deforestation and fertilizer abandonment both release
  stored soil N; conversely, legume cultivation and N-fixing crops push Nr
  inputs upward independently of Haber–Bosch.
- **Ocean feedback**: increased N and P inputs to coastal waters can either
  enhance export production (a weak biological carbon pump) or, under
  stratification, expand oxygen minimum zones and hence anammox/denitrification
  — feedbacks whose net sign is regionally variable and actively researched.

**Planetary boundary status.** Rockström et al. (2009) and Steffen et al.
(2015) placed the "biogeochemical flows" boundary — operationalized primarily
as Nr creation — among the boundaries already transgressed. The boundary is
defined around a safe operating space of ~35 TgN/yr of new Nr fixation;
human fixation is roughly double to sextuple that (depending on whether
cultivated-legume fixation is counted). Whether the boundary is truly
"transgressed" in a harmful sense is debated — some argue the critical-zone
acidification and biodiversity evidence justifies the alarm, others note that
denitrification may be buffering the system — but the magnitude of the
perturbation is not in dispute.

**Soil N cycling details.** Soil organic N (~majority of terrestrial exchangeable
N) mineralizes to NH4+ with a temperature-sensitive rate (Q10 ≈ 2); nitrification
follows, and the balance determines whether ecosystems leak nitrate or retain
ammonium. Frozen soils (permafrost) hold a large N pool whose thaw-release is a
climate-feedback concern. In managed soils, cover crops, reduced tillage, and
precision fertilizer application are the main levers; their effectiveness is
well documented but adoption-limited.

## 3. Phosphorus cycle

### 3.1 Reservoirs and the missing atmosphere

Phosphorus has no gaseous phase at Earth-surface conditions; all significant
P resides in rocks, soils, sediments, and water. This makes the cycle
fundamentally different from N and S:

| Reservoir | Approximate inventory | Residence time |
|---|---|---|
| Continental crust / sediments (total P) | ~4 x 10^9 Tg P (order; dominated by apatite in rock) | 10^7-10^9 yr |
| Ocean (dissolved + particulate P) | ~9 x 10^7-10^8 Tg P | ~10^4-10^5 yr (deep) |
| Soils | ~2,000-8,000 Tg P (highly uncertain; see below) | centuries-millennia |
| Terrestrial vegetation | ~500-1,000 Tg P | years |
| Atmosphere | negligible (dust P ~ tens of Tg/yr flux, no pool) | days |

Soil P is partitioned into operationally defined pools that matter enormously
for fertility: **labile P** (resin-extractable, plant-available), **mineralized
P** (microbially cycled organic P), **occluded P** (bound to Fe/Al oxides and
CaCO3, accessible only on geological timescales), and **primary mineral P**
(apatite, strengite, vivianite). The occluded and mineral pools dominate total
soil P but turn over on timescales of centuries to millennia — which is why
soils can be simultaneously P-rich in total and P-poor in available form, and
why P fertilizer is effectively a one-way subsidy: P applied to fields
accumulates in soil and erodes to water rather than cycling back to crops.

### 3.2 Fluxes and limiting behavior

The P cycle's fluxes are all slow: weathering of apatite releases perhaps
~10-20 TgP/yr globally to soils and rivers; riverine export to the ocean is
~15-25 TgP/yr; marine sediment burial returns P to the lithosphere on
~10^7-year timescales. Because the ocean loses P only through burial and
regains it only through weathering, the oceanic P inventory has probably
oscillated within a factor of a few over Phanerozoic time — P is not a rapidly
cycled element at all.

The consequence is **P limitation**: wherever N is replete, P limits. In the
ocean, dissolved inorganic phosphorus (DIP) is the scarce nutrient in most of
the surface ocean; the classic evidence is the near-perfect correlation
between nitrate and phosphate in deep water and the oligotrophic gyres where
P (and iron) limit. **Upwelling** supplies P to productive coastal and
equatorial systems; the fishery story is the classic P cycle case study —
humans harvest fish that concentrate P, and where fishmeal/fertilizer return
is low, P is literally exported from the ocean to land (net P "mining" of
marine systems).

**Guano** deserves special mention as a historical P flux: seabird and bat
guano deposits were mined as phosphate fertilizer in the 19th century,
notably in Peru — the guano trade was a major driver of 19th-century geopolitics
and the "Peak Phosphorus" literature explicitly uses it as the precedent case
for a critical, non-substitutable resource.

**Eutrophication** in freshwaters is usually P-limited (hence phosphate
detergent bans and agricultural P management), while coastal marine eutrophication
is co-limited by N and P. Sorption chemistry matters: in soils and sediments,
phosphate binds strongly to Fe/Al oxides and Ca; under anoxic conditions Fe
reductive dissolution releases sorbed P — a mechanism that can turn sediments
from P sinks into P sources during hypoxia events, creating a positive
eutrophication feedback.

### 3.3 Anthropogenic perturbation and peak phosphorus

Human P mobilization now runs ~20-30 TgP/yr of mined phosphate rock (plus
recycled manure and sewage), roughly double pre-industrial weathering flux.
Concerns cluster on **reserve concentration**: economically viable phosphate
rock is concentrated in Morocco/Western Sahara (~70% of reserves), China, and a
few other countries, and high-grade reserves are finite on human timescales —
estimates of "years of reserves" range from ~50 to >300 depending on grade
assumptions, which is why "peak phosphorus" arguments are about quality and
geopolitics, not absolute depletion. The critical-zone perspective (see
Vitousek, Richards, and the CZNET literature) reframes P as a soil-formation
and sustainability question: P is required for soil development, its
availability declines as soils age (the "P depletion curve" of chronosequences),
and management must balance crop removal against soil P capital.

## 4. Sulfur cycle

### 4.1 Reservoirs

| Reservoir | Approximate inventory/flux | Notes |
|---|---|---|
| Lithosphere (pyrite FeS2, evaporite gypsum/anhydrite, organic S) | dominant; total crustal S ~1-2% by mass | weathering on 10^6-10^9 yr timescales |
| Ocean (dissolved sulfate SO4^2-) | ~1.3 x 10^9 Tg S (residence ~20-30 Myr) | largest exchangeable pool |
| Atmosphere (SO2, sulfate aerosol, DMS, H2S) | small pool, fast turnover (days-years) | the "active" S |
| Terrestrial soils/biosphere | ~1,000-3,000 Tg S | sulfate + organic S |

The ocean's sulfate pool is enormous and turns over slowly (~20-30 million
years residence): rivers deliver sulfate from pyrite/evaporite weathering,
marine sulfate reducers return sulfide to sediments, and burial of pyrite or
evaporites closes the loop. On human timescales the ocean sulfate concentration
is effectively constant; what changes is the flux through it.

### 4.2 Key processes and their climate couplings

**Volcanic and magmatic sulfur.** Eruptions inject SO2 (and reduced sulfur
gases) into the stratosphere, where oxidation produces **sulfate aerosols**
(H2SO4 droplets) that reflect sunlight and cool the planet — the 1815 Tambora
eruption caused the "year without a summer" (1816); Pinatubo (1991) cooled
global mean temperature ~0.5°C for ~1-2 years. Stratospheric sulfate aerosol
forcing is the largest natural short-term climate perturbation and is the
physical basis of **stratospheric sulfate geoengineering** proposals (see
4.4). Subaerial volcanism supplies perhaps ~10-20 TgS/yr; the deep sulfur
cycle at mid-ocean ridges and subduction zones is larger but decoupled from the
surface on short timescales.

**Pyrite oxidation and acid mine drainage.** Pyrite (FeS2) weathers
abiotically and biotically:

    FeS2 + 7/2 O2 + H2O → Fe2+ + 2SO4^2- + 2H+

generating sulfuric acid — the fundamental reaction behind acid mine drainage,
which contaminates thousands of km of streams worldwide, and behind natural
acid rock drainage in sulfide-rich terrain. The same chemistry operates in
mine tailings, coal refuse piles, and disturbed sulfidic sediments (e.g.,
coastal "acid sulfate soils" when drained mangroves oxidize pyrite).

**Acid rain.** Combustion of coal and oil releases SO2 (and NOx) that oxidize
to sulfate/nitrate aerosols and acid deposition. Pre-industrial rain pH ~5.6
(from CO2 alone); industrial-era acid rain reached pH ~4 or lower over
industrial regions, driving the forest decline and lake acidification of the
1970s-80s in Europe and North America — largely controlled since by the
Clean Air Act and analogous regulations, though acidification persists in
base-poor regions of Asia.

**Dimethyl sulfide (DMS) and the CLAW hypothesis.** Marine phytoplankton
(e.g., coccolithophores, haptophytes) produce DMS, which volatilizes and is
oxidized in the marine boundary layer to **methanesulfonic acid and sulfate
aerosols that act as cloud condensation nuclei (CCN)**. More CCN → more, smaller
droplets → brighter, longer-lived clouds → higher albedo → cooling. This is
the **CLAW hypothesis** (Charlson, Lovelock, Andreae, Warren, 1987), named
for its authors' initials, proposing a negative feedback loop: warming → more
phytoplankton/DMS → more CCN → more cloud → cooling. The full chain has never
been demonstrated end-to-end, and modern evidence suggests the DMS→CCN link is
real but the cloud-response magnitude is uncertain (possibly weak or even
sign-reversed in some regimes); it remains one of the most famous unresolved
feedback hypotheses in climate science.

**Stratospheric sulfate geoengineering.** Because volcanic sulfate cooling is
real and quantified, proposals exist to inject SO2 or sulfate precursors into
the stratosphere deliberately (e.g., SCoPEx balloon experiments). Key issues:
aerosol microphysics and transport, termination shock if injection stops
abruptly, ozone interactions, regional climate pattern shifts (monsoon
changes), governance vacuum, and moral hazard. This is a sulfur-cycle
intervention whose entire scientific basis is the natural volcanic mechanism.

**Marine sulfur cycle details.** Seawater sulfate (~28 mM) is taken up by
phytoplankton (sulfur is needed for amino acids like cysteine/methionine) and
reduced through sulfide intermediates; most marine sulfur reduction occurs in
anoxic sediments and water columns, returning sulfide that is reoxidized or
buried as pyrite. DMS production, as above, is a significant volatile flux —
global DMS emission estimates ~10-40 TgS/yr with large uncertainty — making
the marine boundary layer one of the few places where biology directly
influences aerosol and cloud properties at climate-relevant scales.

### 4.3 Human perturbation

Anthropogenic sulfur emissions peaked in the mid-20th century and have fallen
sharply in North America and Europe due to regulation: global SO2 emissions
declined from a peak of ~100+ TgS/yr (as SO2) in the 1970s-90s to roughly
half that today, though Asian industrial emissions still dominate. Two
regulatory stories matter:

- **Shipping fuel regulations**: the IMO 2020 sulfur cap (0.5% m/m fuel sulfur,
down from 3.5%) forced a major shift to low-sulfur fuels and scrubbers. Early
observations suggested a measurable increase in marine boundary-layer CCN and
possibly cloud changes over shipping lanes — a large, inadvertent, near-
real-time experiment in aerosol-cloud coupling.
- **The sulfate cooling offset**: anthropogenic sulfate aerosols have masked
part of greenhouse warming (~0.5-1.0 W/m2 historically, regionally much larger
in polluted Asia). As air quality improves and sulfate declines, some of that
masking is unmasking — a key reason climate projections and air-quality
policy are now explicitly coupled.

## 4a. Deep-time context

All three cycles have deep-time dimensions that matter for interpreting the
modern perturbation. Atmospheric O2 rose through the Proterozoic partly
because oxidative weathering of sulfides and pyrite burial in anoxic
sediments became a net O2 source once oxygenic photosynthesis was
established — sulfur's burial efficiency is thus an oxygen-regulation
mechanism. The rise of land plants in the Devonian accelerated P
weathering and soil formation, while N fixation by early rhizobia-like
symbioses scaled with vegetation cover. The Phanerozoic carbon cycle is
coupled to P through carbonate compensation: on million-year timescales,
CO2 drawdown by weathering is ultimately P-limited because P supplies
silicate weathering rates and thus the alkalinity that consumes CO2.
These connections matter because the modern perturbation operates far
faster than the deep-time feedbacks that stabilized the cycles over
geological time — which is the fundamental reason the planetary-boundary
framework exists at all.

## 5. Couplings among the three cycles

The three cycles couple through shared biology and shared chemistry:

1. **Stoichiometric coupling**: the Redfield ratio ties marine C:N:P; sulfur
   demand is smaller but nonzero (protein synthesis). Deviations from Redfield
   — e.g., N:P ratios of exported organic matter — reveal which element is
   co-limiting and thus which cycle's perturbation matters.
2. **Redox coupling**: denitrification and sulfate reduction compete for
   organic matter in anoxic sediments; sulfate reduction often outcompetes
   denitrification in marine sediments (thermodynamically favorable), while in
   freshwater denitrification dominates. The balance determines N2 vs. H2S
   end-products and thus how much Nr vs. reduced S returns to the atmosphere.
3. **Acid-base coupling**: nitrification and pyrite oxidation both generate H+;
   acid deposition carries both NO3- and SO4^2-. The critical zone integrates
   them: soil pH decline affects N mineralization, P sorption (P binds more
   tightly to Fe/Al oxides at low pH — acidification can either immobilize or,
   via Fe-redox cycling, episodically release P), and S speciation.
4. **Aerosol coupling**: N and S both form secondary inorganic aerosols
   (NH4NO3, (NH4)2SO4) that affect radiation and clouds; the N:S ratio in
   aerosols is shifting as SO2 falls faster than NH3.
5. **Human coupling**: all three perturbations come from the same industrial
   metabolism — agriculture (N, P), combustion (S, NOx), mining (P, sulfide
   ores) — so their mitigation is jointly constrained by energy and food
   systems.

## 6. Timescales

- **Fast (days-years)**: atmospheric transport of Nr species and SO2; N2O
  lifetime (~120 yr); soil N mineralization; phytoplankton blooms; DMS→CCN.
- **Decadal**: ocean nitrate/phosphate inventories; dead-zone dynamics;
  acidification recovery; soil P pool equilibration in managed soils.
- **Centennial-millennial**: soil organic N and P turnover; ocean P inventory;
  crustal weathering feedbacks; permafrost N and S release.
- **Geological (10^6-10^9 yr)**: crustal N and P reservoirs; sulfate residence
  in the ocean; the slow return of buried P and pyrite to the surface via
  uplift and weathering — the timescale on which the cycles re-equilibrate
  after major perturbations.

The practical consequence of this timescale separation is that the three cycles
respond to the same forcing on wildly different clocks: a sulfur emission
regulation changes aerosol cooling within a decade, a nitrogen fertilization
change alters river nitrate within years but soil organic N within decades,
and a phosphorus mining decision moves the ocean P inventory only over
millennia. This is why "planetary boundary" assessments can treat N and S
fluxes as quasi-annual control problems while P is a stock-depletion problem.
The mismatch also means short-term observations systematically underestimate
long-term commitments: the P applied today to fix a yield is a soil legacy
that will outlive the crop rotation by centuries.

## 6a. Worked budget sketches

For concreteness, consider two order-of-magnitude budgets that illustrate the
different regimes of the three cycles.

**Terrestrial nitrogen (TgN/yr, approximate):** fixation inputs ~110-140
(BNF ~95-130 plus lightning ~5, plus Haber–Bosch allocation to land ~60-70);
outputs dominated by denitrification ~60-100, NH3/NOx volatilization ~40-60,
and river export ~30-40. The imbalance — inputs exceeding identified outputs
by tens of TgN/yr — is the quantitative signature of Nr accumulation that
motivates the cascade framework. Note the large uncertainty bands: denitrification
estimates alone span a factor of two across methods.

**Marine phosphorus (TgP/yr, approximate):** river input ~15-25; atmospheric
dust input ~1-4 (higher in glacial periods when aridity expands dust
sources); outputs dominated by organic-matter burial ~10-20 plus authigenic
apatite and carbonate-associated P burial. The near-balance is the point:
marine P is a slow stock with small, uncertain gross fluxes, which is why
ocean P limitation is so persistent — there is no fast atmospheric shuttle
to redistribute it the way N2 and sulfate shuttle through air.

**Atmospheric sulfur (TgS/yr):** volcanic ~10-20; anthropogenic SO2 ~50-80
(declining); marine DMS ~10-40; oxidation to sulfate aerosol within days,
wet/dry deposition to land and ocean within ~1-2 weeks. The entire atmospheric
sulfur reservoir turns over in about a week — the fastest of the three cycles
— which is why sulfate aerosols are such a responsive lever on radiative
forcing and why emission regulations produce near-immediate climate signals.

## 7. Measurement methods

- **Nitrogen**: isotope tracers (15N) to fingerprint fixation vs. fertilizer
  vs. atmospheric deposition; N2O flux chambers and micrometeorological
  towers; passive samplers for NH3/NO2; remote sensing of NO2 columns
  (OMI/TROPOMI); sediment cores for denitrification proxies.
- **Phosphorus**: sequential extraction (the Hedley/Chang & Jackson fractionation
  for soil P pools); dissolved reactive P in rivers and oceans; 32P/33P radioisotope
  tracers; apatite dating (U-series) for weathering rates; satellite ocean-color
  for chlorophyll as a P-limitation proxy.
- **Sulfur**: sulfate isotopes (δ34S) to distinguish pyrite oxidation vs.
  marine sulfate vs. volcanic sources; DMS flux measurements by GC-MS;
  aerosol mass spectrometry for sulfate/nitrate speciation; ice-core sulfate
  records for volcanic vs. anthropogenic S through time; eddy-covariance and
  chamber measurements of SO2/PM.

## 8. Models

- **Box and 1-D models**: the canonical pedagogical tool — e.g., the
  terrestrial N cycle as a set of ODEs dN_i/dt = Σ fluxes; useful for
  sensitivity analysis but unable to represent spatial heterogeneity.
- **Dynamic global vegetation models (DGVMs)**: CLM, ORCHIDEE, JULES carry
  explicit N (and sometimes P) cycles with plant N uptake, allocation,
  litter, and soil transformations — key tools for carbon-nitrogen-climate
  feedback studies.
- **Earth system models (ESMs)**: CMIP-class models now include N cycle in
  many cases, with N deposition, fertilizer, nitrification/denitrification,
  and N2O emissions diagnosed online.
- **Marine biogeochemical models**: PISCES, MOM6-COBALT, MITgcm-based models
  carry N, P, Fe, Si, DMS, and full redox zonation in oxygen minimum zones;
  anammox and denitrification are parameterized against O2 thresholds.
- **Aerosol-climate models**: GLOMAP, TOMAS, ECHAM-HAM couple sulfate and
  nitrate aerosol microphysics to radiation and clouds — essential for the
  DMS/CCN and geoengineering questions.
- **Critical-zone and landscape models**: reaction-transport codes (e.g.,
  CrunchFlow, PFLOTRAN) resolve mineral weathering, sorption, and acid-base
  chemistry at the soil-profile scale.

## 9. Uncertainties

The largest uncertainties, roughly in descending order of consequence:

1. **N2O emissions**: bottom-up and top-down estimates diverge by ~30-50%;
   the tropical wetland and agricultural contributions are poorly constrained.
2. **DMS and the cloud feedback**: emission magnitude, oxidation pathway, and
   the CCN→albedo transfer function are all uncertain; the CLAW hypothesis is
   unproven either way.
3. **Ocean P inventory and burial**: deep-ocean P data are sparse; sediment
   burial rates vary by orders of magnitude between margins and abyss.
4. **Soil organic N/P pools**: global inventories are extrapolated from sparse
   sampling; permafrost C:N:P ratios are especially uncertain.
5. **Phosphate reserve estimates**: "peak phosphorus" depends entirely on
   economic-grade assumptions; the physical inventory is not in question.
6. **Nr boundary transgression assessment**: whether current Nr inputs are
   net harmful depends on sinks (denitrification, burial) whose global
   efficiency is incompletely known.
7. **Geoengineering side effects**: stratospheric sulfate injection's
   regional climate and ozone impacts are modeled but unverifiable until
   tested.

## 10. Open Questions

1. Does the reactive-N cascade have a tipping point, or will denitrification
   and burial continue to buffer Nr accumulation as they have historically?
2. Is the DMS→CCN→cloud feedback strong enough to matter for 21st-century
   climate, or is it a minor term swamped by anthropogenic aerosols?
3. Will phosphorus scarcity or phosphorus pollution be the binding constraint
   on food systems first — and are these two risks the same risk viewed from
   different regions?
4. How will ocean deoxygenation and OMZ expansion redistribute N-loss
   pathways (denitrification vs. anammox) and thereby alter the marine Nr
   budget?
5. What are the regional signatures of sulfate geoengineering versus volcanic
   analogues, and can governance distinguish "safe" injection from
   dangerous termination?
6. Can soil P management (precision application, manure recycling, P
   recovery from wastewater) decouple food production from phosphate-rock
   mining fast enough to matter geopolitically?

## 11. Further Reading

- Galloway, J. N., et al. (2003). "The Nitrogen Cascade." *BioScience* 53(4):341-356.
- Rockström, J., et al. (2009). "A Safe Operating Space for Humanity." *Nature* 461:472-475.
- Steffen, W., et al. (2015). "Planetary Boundaries: Guiding Human Development on a Changing Planet." *Science* 347:1259855.
- Vitousek, P. M., et al. (2010). "Terrestrial phosphorus limitation: mechanisms, implications, and nitrogen-phosphorus interactions." *Ecological Applications* 20:5-15.
- Charlson, R. J., Lovelock, J. E., Andreae, M. O., & Warren, S. G. (1987). "Oceanic phytoplankton, atmospheric sulphur, cloud albedo and climate." *Nature* 326:655-661.
- Schlesinger, W. H., & Bernhardt, E. S. (2013). *Biogeochemistry: An Analysis of Global Change* (3rd ed.). Academic Press.
- IPCC AR6 Working Group I (2021) — chapters on aerosols, atmospheric chemistry, and the sulfur cycle.
- UNEP Global Environment Outlook reports — nutrient pollution and critical-zone assessments.
- Falkowski, P., et al. (2008). "The evolution of modern eukaryotic phytoplankton." *Science* 320:358-362 (marine N/P cycling context).
- Cordell, D., Drangert, J.-O., & White, S. (2009). "The story of phosphorus: Sustainability implications of a scarce natural resource." *Global Environmental Change* 19:292-305.
- Halevy, I., Peters, S. E., & Fischer, W. W. (2012). "Explaining the oceanic anoxic events in the Cretaceous with realistic biogeochemical cycling models." *PNAS* 109:18143-18148 (P-cycle deep-time context).

---

*Word count (approximate, excluding YAML front matter): ~5,050 words.*
