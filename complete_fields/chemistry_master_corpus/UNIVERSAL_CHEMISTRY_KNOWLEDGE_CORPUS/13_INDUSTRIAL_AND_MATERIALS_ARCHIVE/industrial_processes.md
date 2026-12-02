---
title: "Industrial and Materials Archive — Major Chemical Processes"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/13_INDUSTRIAL_AND_MATERIALS_ARCHIVE/industrial_processes.md
document_type: document
last_reviewed: 2026-11-24
---
# Industrial and Materials Archive — Major Chemical Processes
- Archive ID: PROC-
- Authoring agent: F2
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Scope: industrial chemical processes — unit operations, reactors,
  catalysts, feedstocks/products, energy intensity, environmental and
  safety notes; links to treatises D036, D071–D075 and related archives
- Companions: `materials_classes.md` (DATA- records),
  `18_CHEMICAL_KNOWLEDGE_GRAPH/nodes.tsv` (PROC- seeds 000001–000004)
- Scientific-integrity note: all temperatures, pressures, selectivities and
  yields in this file are representative ranges or typical industry values
  marked `(unverified)` unless they are well-established thermodynamic or
  stoichiometric facts. Process details vary with catalyst generation and
  plant vintage. No operational detail for hazardous synthesis is given.

<!-- APPEND -->






## A. Ammonia, nitric acid and sulfuric acid — the acid/ammonia backbone

### PROC-000001 — Haber–Bosch process (ammonia synthesis)

- **Name/aliases:** Haber process; Haber–Bosch; ammonia synthesis
- **Status:** established (graph seed PROC-000001; implements RXN-000003;
  CAT-000001 iron catalyst)
- **Chemistry:** N₂(g) + 3H₂(g) ⇌ 2NH₃(g), ΔH° ≈ −92 kJ/mol NH₃.
  Industrial conditions: ~400–500 °C, ~150–300 bar (20–30 MPa), Fe-based
  catalyst (promoted magnetite, K₂O–CaO–Al₂O₃ promoters), inert atmosphere.
  Yield per pass ~10–20 % (unverified); unreacted gas recycled. Thermodynamic
  analysis: low temperature favours equilibrium but slows kinetics;
  pressure favours volume reduction.
- **Feedstocks:** N₂ from air separation, H₂ from steam methane reforming
  (typically reformer + shift + PSA; historically coal gasification).
- **Products:** Anhydrous liquid NH₃ (~80 % of world ammonia goes to
  fertilizer via urea/ammonium nitrate/ammonium phosphate — D076).
- **Energy intensity:** very high — among the largest single industrial
  energy consumers (~1–2 % of world energy use, unverified); CO₂ from H₂
  production is the dominant footprint.
- **Environmental/safety:** high-pressure flammable/toxic gas; NH₃ is
  corrosive and acutely toxic at high concentration; CO₂ emissions tied to
  H₂ source. Green-ammonia variants use electrolytic H₂ (links D074).
- **Cross-references:** D036, D071, D074, D076, D029 (catalysis),
  RXN-000003, CAT-000001.

### PROC-000004 — Ostwald process (nitric acid manufacture)

- **Name/aliases:** Ostwald; ammonia catalytic oxidation + NO absorption;
  variants: single-pressure, dual-pressure, triple-pressure (high-pressure)
  plants; "nitric acid variants" record at end of this section
- **Status:** established (graph seed PROC-000004; implements RXN-000004;
  CAT-000002 Pt–Rh gauze)
- **Chemistry:** 4NH₃ + 5O₂ → 4NO + 6H₂O over Pt–Rh (90:10 wt%) gauze at
  ~850–950 °C, near-atmospheric pressure; NO oxidized to NO₂
  (2NO + O₂ → 2NO₂) then absorbed in water:
  3NO₂ + H₂O → 2HNO₃ + NO (absorbed NO recycled). Overall:
  NH₃ + 2O₂ → HNO₃ + H₂O. Selectivity to NO ~95–98 % (unverified);
  Pt loss as PtO₂ volatile (recovered downstream).
- **Feedstocks:** NH₃ (from PROC-000001), air.
- **Products:** HNO₃ (~50–68 wt%); major uses: NH₄NO₃/Ca(NO₃)₂ fertilizers,
  explosives (nitrates), nitroaromatics, adipic/caprolactam routes.
- **Energy intensity:** strongly exothermic oxidation; net energy input
  mainly for compression (dual/triple pressure) and NO₂ absorption cooling.
- **Environmental/safety:** NOx emissions (acid rain, ozone), NH₃ slip;
  Pt-Rh is precious/expensive; high-temperature explosion hazard in NH₃/O₂
  mixtures. See D043 atmospheric NOx chemistry.
- **Cross-references:** D036, D071, D041–D043, CMP-000037, RXN-000004,
  CAT-000002.

### PROC-000002 — Contact process (sulfuric acid manufacture)

- **Name/aliases:** Contact process; lead-chamber (historical); wet/dry
  sulfuric acid; oleum plants
- **Status:** established (graph seed PROC-000002; implements RXN-000021;
  CAT-000004 V₂O₅)
- **Chemistry:** S + O₂ → SO₂ (~1000 °C in sulfur burner); 2SO₂ + O₂ ⇌ 2SO₃
  over V₂O₅/K₂SO₄ on silica or diatomaceous support at ~420–450 °C
  (multi-pass adiabatic beds with intercooling), near-atmospheric pressure;
  SO₃ absorbed into 98–99 % H₂SO₄ to form oleum (H₂S₂O₇) then diluted:
  SO₃ + H₂O → H₂SO₄ (must NOT absorb gas directly into water — mist). Overall
  ~99+ % conversion per pass with recycle (unverified).
- **Feedstocks:** elemental S (Frasch/mineral), H₂S (from refineries —
  Claus tail gas can feed burners), metal-sulfide smelter off-gas.
- **Products:** H₂SO₄ (~largest-volume chemical); uses: phosphate
  fertilizer acidulation, pickling, organics sulfonation/nitration medium,
  lead-acid batteries, TiO₂ pigment (sulfate process).
- **Energy intensity:** moderate; exothermic overall; heat recovery from
  SO₂/SO₃ converters significant.
- **Environmental/safety:** SO₂/SO₃ acute irritants; acid mist; catalyst
  deactivation by As/Bi/halides in feed gas; wet SO₂ emission controls
  (scrubbers). Historical lead-chamber process used toxic Pb — obsolete.
- **Cross-references:** D036, D071, D041, D043, CMP-000036, RXN-000021,
  CAT-000004.

### PROC-000032 — Nitric acid manufacture variants and concentration

- **Name/aliases:** dual-pressure / triple-pressure Ostwald trains;
  weak-acid (50–60 %) vs concentrated (68 %) HNO₃; fuming nitric acid;
  "fuming" HNO₃ contains dissolved NO₂ (>90 %, red-brown)
- **Status:** established engineering variants
- **Chemistry:** same catalytic oxidation as PROC-000004; differences are
  absorption train design — low-pressure (≤6 bar) tail gas re-oxidation vs
  medium (~10 bar) vs high-pressure (~50 bar) absorption improving NOx
  capture to >99.7 % (unverified). Concentration to 68 % by azeotropic/
  extractive distillation (e.g., with H₂SO₄ or Mg(NO₃)₂ dehydrating agents);
  fuming acid by distilling concentrated acid with concentrated H₂SO₄.
- **Feedstocks/products:** as PROC-000004.
- **Energy intensity:** higher pressure = better absorption efficiency but
  higher compression energy; trade-off documented in D071.
- **Environmental/safety:** higher-pressure trains reduce NOx stack
  emissions; concentrated/fuming HNO₃ are strong oxidizers, severe contact
  and inhalation hazards, incompatible with organics.
- **Cross-references:** PROC-000004, D036, D071, D093.

## B. Refining and petrochemicals

### PROC-000005 — Solvay process (soda ash)

- **Name/aliases:** ammonia–soda process; Solvay–Leblanc (historical
  predecessor, chlorine waste)
- **Status:** established
- **Chemistry:** brine + NH₃ + CO₂ → NaHCO₃↓ + NH₄Cl; overall:
  2NaCl + CaCO₃ → Na₂CO₃ + CaCl₂. Steps: saturate brine with NH₃, bubble
  CO₂ (forms NaHCO₃ + NH₄Cl), filter NaHCO₃, calcine 2NaHCO₃ → Na₂CO₃ +
  CO₂ + H₂O; regenerate NH₃ from NH₄Cl with Ca(OH)₂; CaCl₂ waste with
  limestone. Cold (~10–15 °C) carbonation favours NaHCO₃ precipitation
  (unverified conditions).
- **Feedstocks:** NaCl brine, limestone (CaCO₃), NH₃, CO₂ (often from
  ammonia plant or lime kiln).
- **Products:** Na₂CO₃ (soda ash); glass, detergents, pulp/paper, water
  softening. Smaller NaHCO₃ stream (baking soda) possible.
- **Energy intensity:** moderate — mainly kiln and refrigeration load.
- **Environmental/safety:** CaCl₂-rich saline waste (high-TDS effluent) —
  modern plants discharge to sea or recover salt; NH₃ handling toxic;
  largely displaced by natural Na₂CO₃ (trona) mining in the US.
- **Cross-references:** D036, D039, D076, D080, CMP-000030, CMP-000034.

### PROC-000006 — Steam methane reforming (SMR)

- **Name/aliases:** steam reforming; SMR; methane steam reforming
- **Status:** established
- **Chemistry:** CH₄ + H₂O ⇌ CO + 3H₂, ΔH° ≈ +206 kJ/mol, over Ni/Al₂O₃
  catalyst at ~800–1000 °C, ~20–30 bar (unverified); followed in-plant by
  water-gas shift (PROC-000007) to convert CO→CO₂+H₂. Typical plant:
  desulfurized natural gas + steam; product "synthesis gas" H₂:CO ≈ 3:1.
- **Feedstocks:** natural gas (CH₄), steam (often waste-heat raised).
- **Products:** H₂ (for ammonia, refining, methanol), syngas for
  Fischer–Tropsch, CO for chemicals.
- **Energy intensity:** endothermic — fired tubular reformer; dominant
  energy input of the hydrogen economy; ~70–75 % of world H₂ from SMR
  (unverified).
- **Environmental/safety:** largest industrial CO₂ source per unit H₂
  (~9–12 t CO₂/t H₂ before CCS, unverified); sulphur poisoning of Ni
  catalyst (feed hydrotreating needed); hot H₂ embrittlement in steels.
- **Cross-references:** D036, D071, D074, PROC-000007, CMP-000005,
  CMP-000019, CMP-000002.

### PROC-000007 — Water-gas shift (WGS)

- **Name/aliases:** WGS; shift reaction; high-temperature shift (HTS) +
  low-temperature shift (LTS)
- **Status:** established
- **Chemistry:** CO + H₂O ⇌ CO₂ + H₂, ΔH° ≈ −41 kJ/mol. Two-stage:
  HTS over Fe₃O₄/Cr₂O₃ at ~350–450 °C; LTS over Cu/ZnO/Al₂O₃ at
  ~200–250 °C (unverified). Overall converts syngas CO to CO₂, raising
  H₂ yield; product gas then PSA/amine-treated for pure H₂ or methanol
  feed. Reverse WGS is a CO₂-utilization route (unverified economics).
- **Feedstocks:** syngas from SMR/partial oxidation/Fischer–Tropsch loops.
- **Products:** H₂-rich gas; CO₂ (captured or vented).
- **Energy intensity:** exothermic — heat integration critical.
- **Environmental/safety:** CO is toxic; Cu catalyst sensitive to S/Cl
  poisons; high-temperature shift tolerates S better.
- **Cross-references:** D036, D071, D074, PROC-000006, CMP-000019,
  CMP-000018, CMP-000002.

### PROC-000008 — Steam cracking

- **Name/aliases:** steam pyrolysis; olefins plant; ethylene/propylene
  cracker
- **Status:** established
- **Chemistry:** C₂–C₄+ hydrocarbons + steam at ~750–900 °C,
  ~0.2–0.4 MPa (2–4 bar), residence ~0.1–0.5 s (unverified) over
  no added catalyst (radical mechanism); endothermic C–C/C–H scission.
  Typical yields per pass: ethylene ~25–35 wt%, propylene ~12–18 wt%
  from naphtha/gas oil (unverified; varies with feed). Co-products:
  pyrolysis gasoline (BTX-rich), C₄ stream, fuel oil.
- **Feedstocks:** ethane/propane (gas crackers), naphtha, gas oil.
- **Products:** ethylene, propylene (polymer feedstocks), BTX,
  butadiene, fuel by-products.
- **Energy intensity:** among the most energy-intensive petrochemical
  units (fired coils); coke deposition limits run length (~weeks–months).
- **Environmental/safety:** high-T radiant tubes; ethylene/propylene
  flammable; coke fouling; emissions control on quench/fuel systems.
- **Cross-references:** D036, D072, D071, D026, D027, CMP-000007,
  CMP-000009, D037.

### PROC-000009 — Fluid catalytic cracking (FCC)

- **Name/aliases:** FCC; cat cracker; fluidized-bed catalytic cracking
- **Status:** established
- **Chemistry:** heavy gas oil/vacuum gas oil cracked over zeolite
  catalyst (USY/REY with ZSM-5 additives, rare-earth promoted) fluidized
  by feed vapor at ~500–550 °C, ~0.2–0.3 MPa; catalyst circulated to
  regenerator where coke burns off at ~700 °C returning hot catalyst.
  Products: gasoline-range olefins/aromatics, LPG, cycle oil, coke on
  catalyst. Feed conversion ~70–80 % per pass (unverified); gasoline
  yield maximized by catalyst/reactor design (riser, downer variants).
- **Feedstocks:** vacuum gas oil, resid fractions, some bio-oils
  (co-processing).
- **Products:** transportation fuels, LPG, petrochemical olefins
  (propylene via ZSM-5/maximize propylene variants).
- **Energy intensity:** large but self-integrated (regenerator heat
  supplies endothermic cracking).
- **Environmental/safety:** NOx/SOx/CO from regenerator combustion;
  catalyst attrition (aluminosilicate dust); high-temperature erosive
  service; flammable hydrocarbon inventory.
- **Cross-references:** D036, D072, D071, D029, D038 (zeolites),
  CMP-000009.

### PROC-000010 — Hydrocracking

- **Name/aliases:** hydrocracking; catalytic hydrocracking; mild
  hydrocracking (MHC)
- **Status:** established
- **Chemistry:** heavy feed + H₂ over bifunctional catalyst (sulfided
  NiMo/CoMo on alumina + acidic zeolite, e.g., USY, in one or two beds)
  at ~300–420 °C, ~10–20 MPa (100–200 bar) (unverified). Two functions:
  metal sites hydrogenate aromatics/crack intermediates; acid sites
  isomerize/crack. High H₂ consumption; near-complete S/N removal.
  Products: naphtha, kerosene, diesel, lube base stocks — high-quality
  middle distillates.
- **Feedstocks:** vacuum gas oil, deasphalted resid, heavy coker gas oil.
- **Products:** diesel/gasoline blending components, jet fuel, lube oils,
  hydrocracker naphtha (high-octane, low-S).
- **Energy intensity:** high — compression of large H₂ recycle; severe
  service (H₂ embrittlement, metal dusting).
- **Environmental/safety:** H₂S/NH₃-rich high-pressure gas (toxicity,
  embrittlement); catalyst sulfiding hazards; high-pressure flammable
  inventory.
- **Cross-references:** D036, D072, D071, D075, PROC-000013, D029.

### PROC-000011 — Catalytic reforming (CCR)

- **Name/aliases:** continuous catalytic reforming; CCR Platforming;
  semi-regenerative reforming (historical)
- **Status:** established
- **Chemistry:** naphtha (C₆–C₁₂) → aromatics + high-octane isoparaffins
  over Pt/Al₂O₃ + chloride (or Pt–Sn) at ~480–530 °C, ~0.5–1.5 MPa;
  catalyst continuously regenerated (coke burn-off) in CCR units.
  Endothermic net; H₂ co-produced. Research octane number gains
  (RON ~95–100 on reformate, unverified).
- **Feedstocks:** straight-run naphtha from crude distillation.
- **Products:** reformate (high-octane gasoline blending), BTX aromatics
  (benzene, toluene, xylenes — feeds D016/D019 and PTA PROC-000020),
  hydrogen.
- **Energy intensity:** moderate; fired heater + compressor recycle.
- **Environmental/safety:** Pt supply criticality; chloride corrosion
  management; H₂ embrittlement; benzene handling (carcinogen — D085).
- **Cross-references:** D036, D072, D071, CMP-000009, CMP-000028,
  PROC-000020.

### PROC-000012 — Alkylation (motor gasoline)

- **Name/aliases:** HF alkylation; H₂SO₄ alkylation; alkylate production
- **Status:** established
- **Chemistry:** isobutane + C₃–C₅ olefins (propylene/butenes) → C₇–C₉
  branched paraffins via carbocation chemistry over either concentrated
  H₂SO₄ (~95–98 wt%, ~4–10 °C) or anhydrous HF (~20–40 °C)
  (unverified conditions). Alkylate has very high octane, zero aromatics,
  near-zero volatility (RVP-friendly).
- **Feedstocks:** isobutane and light olefins from FCC gas plant.
- **Products:** alkylate gasoline component.
- **Energy intensity:** low chemical energy; refrigeration/cooling for
  acid alkylation; HF units consume little energy but are severe-safety
  (see below).
- **Environmental/safety:** HF alkylation carries catastrophic-release
  hazard (mitigated by water curtain/emergency systems); acid sludge/
  spent acid waste from H₂SO₄ units; modern solid-acid/ionic-liquid
  alkylation under development (D050).
- **Cross-references:** D036, D072, D071, D093, D085.

### PROC-000013 — Hydrodesulfurization (HDS)

- **Name/aliases:** HDS; hydrotreating; hydrofining; desulfurization of
  middle distillates
- **Status:** established
- **Chemistry:** organosulfur compounds (thiophenes, sulfides) + H₂ over
  sulfided CoMo/Al₂O₃ or NiMo/Al₂O₃ catalyst at ~300–380 °C, ~2–5 MPa
  (unverified). Overall: R–S–R′ + 2H₂ → R–H + R′–H + H₂S; aromatic S
  harder (needs higher T/P). Deep-HDS for ULSD reaches <10 ppm S
  (regulatory; unverified). Co-hydrotreating removes N (HDN) and
  saturates aromatics.
- **Feedstocks:** naphtha, kerosene/jet, diesel, VGO; hydrocracker feed.
- **Products:** ultra-low-sulfur fuels, clean feed to FCC/reformers.
- **Energy intensity:** moderate; H₂ consumption significant.
- **Environmental/safety:** H₂S generation (toxic, corrosive — Claus
  unit downstream, PROC-000016); spent catalyst handling (Mo/Co/Ni
  toxic metals); hydrogen service corrosion.
- **Cross-references:** D036, D072, D071, D075, PROC-000016, D041.

## C. Inorganic bulk chemicals

### PROC-000014 — Bayer process (alumina from bauxite)

- **Name/aliases:** Bayer digestion; alumina refinery
- **Status:** established
- **Chemistry:** bauxite (gibbsite Al(OH)₃, boehmite, diaspore +
  Fe/Si/Ti oxides) digested in concentrated NaOH at ~140–280 °C,
  ~2–3 MPa (unverified): Al(OH)₃ + NaOH → Na[Al(OH)₄]; sodium
  aluminate liquor clarified; seeded precipitation of Al(OH)₃ at
  ~50–60 °C; calcination ~1000 °C: 2Al(OH)₃ → Al₂O₃ + 3H₂O. Red mud
  (Fe oxides, Ti, Si, ~2–4 t per t Al₂O₃, unverified) is the main waste.
- **Feedstocks:** bauxite ore, NaOH, lime (desilication), energy.
- **Products:** metallurgical-grade Al₂O₃ → Hall–Héroult (PROC-000015);
  some chemical-grade Al₂O₃.
- **Energy intensity:** very high — calcination (~50–60 % of energy)
  and digestion heating; ~13–15 GJ/t Al₂O₃ (unverified).
- **Environmental/safety:** red-mud alkaline tailings (pH ~10–12,
  heavy metals); NaOH handling; high-pressure caustic service.
- **Cross-references:** D036, D038, D039, D093, CMP-000040, PROC-000015.

### PROC-000015 — Hall–Héroult process (aluminium electrolysis)

- **Name/aliases:** Hall–Héroult; aluminium smelting; prebake cells
- **Status:** established
- **Chemistry:** Al₂O₃ dissolved in cryolite Na₃AlF₆ (mp ~1000 °C) at
  ~950–970 °C; electrolysis at ~4–4.5 V, ~150–350 kA per cell
  (unverified): cathode Al³⁺ + 3e⁻ → Al (liquid, tapped); anode
  C + 2O²⁻ → CO₂ + 4e⁻ (carbon anodes consumed ~0.4–0.5 kg/kg Al,
  unverified). Overall: 2Al₂O₃ + 3C → 4Al + 3CO₂. Energy demand
  ~13–16 MWh/t Al (unverified); ~95 % of primary Al via this route.
- **Feedstocks:** Al₂O₃ (PROC-000014), cryolite/AlF₃ bath, carbon
  anodes (petroleum coke + pitch).
- **Products:** primary aluminium ingots/alloys.
- **Energy intensity:** extreme — among the largest electricity users
  per tonne of product; hydro-powered smelters common.
- **Environmental/safety:** perfluorocarbon (CF₄, C₂F₆) emissions from
  anode effects (potent GHGs); fluoride/alumina dust; molten metal and
  cryolite hazards; anode CO₂. See D094 regulation notes.
- **Cross-references:** D036, D071, D028, D038, D041, PROC-000014,
  CMP-000040.

### PROC-000016 — Claus process (sulfur recovery)

- **Name/aliases:** Claus sulfur recovery unit (SRU); modified Claus
- **Status:** established
- **Chemistry:** H₂S-rich acid gas treated: partial oxidation
  2H₂S + 3O₂ → 2SO₂ + 2H₂O (thermal stage ~1000–1200 °C), then catalytic
  stages (Fe₂O₃/Al₂O₃ or TiO₂ at ~200–350 °C): SO₂ + 2H₂S → 3S + 2H₂O
  repeated over 2–4 converter beds; tail gas (unconverted H₂S/SO₂)
  polished by SCOT (H₂ reduction + amine) or other tail-gas units.
  Overall ~95–99 % S recovery (unverified).
- **Feedstocks:** H₂S from amine regenerator gas, hydrotreater off-gas,
  sour-water stripper gas.
- **Products:** molten sulfur (~99.9 %); clean tail gas.
- **Energy intensity:** low-moderate; furnace heat largely recovered.
- **Environmental/safety:** H₂S acutely toxic (olfactory paralysis);
  SO₂ emissions; sulfur fires; tail-gas incineration needed for
  residual H₂S. Links D041/D093.
- **Cross-references:** D036, D071, D041, D093, PROC-000013, D011.

### PROC-000017 — Merox process (mercaptan removal)

- **Name/aliases:** Merox; sweetening (vs hydrotreating); UOP Merox;
  caustic-merox
- **Status:** established
- **Chemistry:** oxidative sweetening of LPG/jet/naphtha: mercaptans
  (RSH) converted to disulfides using air/oxygen over supported cobalt
  phthalocyanine catalyst in caustic solution:
  2RSH + ½O₂ → RSSR + H₂O (base-catalyzed, cobalt phthalocyanine
  homogeneous catalyst, ~30–45 °C, ~0.3–1 MPa unverified); or
  non-caustic variants. Disulfides separated or hydrogenated downstream.
- **Feedstocks:** sour LPG, kerosene, naphtha, gasoline-range streams.
- **Products:** sweetened (low-mercaptan) fuels; spent caustic/disulfide
  stream.
- **Energy intensity:** very low — mild conditions.
- **Environmental/safety:** mercaptans foul air (odor) but low acute
  toxicity; caustic handling; spent caustic regeneration/disposal.
- **Cross-references:** D036, D072, D071, D011, D029 (catalysis).

## D. Organic bulk/commodity chemistry

### PROC-000018 — Ethylene oxide (EO) production

- **Name/aliases:** EO process; ethylene oxidation; shell process
- **Status:** established
- **Chemistry:** C₂H₄ + ½O₂ → C₂H₄O over Ag/α-Al₂O₃ catalyst (with
  alkali promoters) at ~200–300 °C, ~1–3 MPa (unverified); highly
  exothermic — heat removal and short contact time control selectivity
  (~80–90 % to EO, rest CO₂/CO + H₂O). Gas-phase fixed-bed or
  fluidized-bed reactors.
- **Feedstocks:** ethylene (PROC-000008), oxygen/air.
- **Products:** EO → ethylene glycol (antifreeze, PET feed), EO
  surfactants/ethoxylates, ethanolamines.
- **Energy intensity:** moderate; heat integration important.
- **Environmental/safety:** EO is a carcinogen, extremely flammable,
  explosive decomposition risk; strict containment. See D085/D093.
- **Cross-references:** D036, D072, D071, D016, CMP-000007, D038.

### PROC-000019 — Cumene process (phenol/acetone)

- **Name/aliases:** cumene hydroperoxide route; Hock rearrangement
  process; phenol–acetone process
- **Status:** established
- **Chemistry:** benzene + propylene → cumene over solid acid
  (zeolite or AlCl₃ historically) Friedel–Crafts alkylation at
  ~150–250 °C, ~2–3 MPa (unverified); cumene air-oxidized to cumene
  hydroperoxide (CHP) at ~90–130 °C over basic catalyst; acid cleavage
  (Hock): CHP → phenol + acetone (~50–70 % phenol selectivity,
  unverified). By-product acetone co-produced in ~0.6–0.7 t/t phenol.
- **Feedstocks:** benzene (from reformate/steam cracking), propylene.
- **Products:** phenol (→ Bisphenol-A, phenolic resins, caprolactam),
  acetone (solvent, methyl methacrylate, bisphenol-A).
- **Energy intensity:** moderate; oxidation section air-blower energy.
- **Environmental/safety:** cumene/CHP thermal decomposition hazard;
  acid cleavage corrosive; benzene carcinogen handling.
- **Cross-references:** D036, D072, D071, D016, D019, D027.

### PROC-000020 — Purified terephthalic acid (PTA)

- **Name/aliases:** PTA; Amoco oxidation process; terephthalic acid
  manufacture
- **Status:** established
- **Chemistry:** p-xylene + air oxidized to terephthalic acid over
  Co/Mn/Br catalyst system in acetic acid solvent at ~150–200 °C,
  ~1.5–2 MPa (unverified); crude terephthalic acid purified by
  dissolution/hydrogenation/filtration → PTA >99.9 %. Overall selectivity
  ~95 %+ (unverified). Main product feed for PET (with ethylene glycol,
  PROC-000018 chain).
- **Feedstocks:** p-xylene (from reformate BTX loop), acetic acid,
  air.
- **Products:** PTA → PET resin, polyester fiber/film.
- **Energy intensity:** moderate; solvent recovery loop.
- **Environmental/safety:** acetic acid solvent emissions; cobalt/manganese
  catalyst handling; flammable xylene/acetic acid mixtures.
- **Cross-references:** D036, D072, D071, D016, PROC-000018, D037.

### PROC-000021 — Adipic acid (KA oil route)

- **Name/aliases:** adipic acid manufacture; cyclohexane oxidation;
  KA oil process
- **Status:** established
- **Chemistry:** cyclohexane oxidized (air, cobalt naphthenate catalyst,
  ~150–160 °C, ~0.8–1 MPa, unverified) first to cyclohexanol/cyclohexanone
  mixture ("KA oil"); KA oil further oxidized with nitric acid
  (Mn/Cu catalyst, ~50–60 °C) → adipic acid + N₂O (nitrous oxide — potent
  GHG/byproduct ~0.3–0.6 t/t adipic acid, unverified). Alternative
  butadiene hydrocyanation route exists (avoids N₂O).
- **Feedstocks:** cyclohexane (from benzene hydrogenation), air, HNO₃.
- **Products:** adipic acid → nylon-6,6 salt → polyamide fibres/engineering
  plastics.
- **Energy intensity:** moderate; HNO₃ supply links to Ostwald process.
- **Environmental/safety:** N₂O abatement (thermal/catalytic decomposition)
  is major compliance item; nitric acid oxidation hazardous; cyclohexane
  flammable.
- **Cross-references:** D036, D072, D071, D016, PROC-000004, PROC-000018.

### PROC-000022 — Caprolactam (nylon-6 monomer)

- **Name/aliases:** caprolactam manufacture; cyclohexane→caprolactam;
  SNIA/VSK process family; Sumitomo process
- **Status:** established
- **Chemistry:** cyclohexane oxidized to cyclohexanone/KA oil
  (as PROC-000021); cyclohexanone converted to caprolactam via
  cyclohexanone oxime (NH₂OH·HCl or hydroxylamine sulfate, ~90 °C) then
  Beckmann rearrangement in oleum/sulfuric acid (~100–120 °C) —
  1 eq caprolactam per eq oxime; newer routes: TOX (ammoximation of
  cyclohexanone with NH₃/H₂O₂, Sumitomo/Axens) reduce NH₂OH waste.
  Polymerization: ring-opening of ε-caprolactam → nylon-6.
- **Feedstocks:** cyclohexane, NH₃ (or NH₂OH), H₂O₂ or oleum.
- **Products:** ε-caprolactam → nylon-6 fibre/engineering plastic;
  co-product ammonium sulfate (legacy oxime route) — large salt waste.
- **Energy intensity:** moderate; multi-step, solvent-heavy historically.
- **Environmental/safety:** oleum handling corrosive; NH₃ toxicity;
  ammonium sulfate waste stream; newer TOX route greener (D049 metrics).
- **Cross-references:** D036, D072, D071, D016, D037, PROC-000021,
  D027.

### PROC-000023 — PVC suspension polymerization

- **Name/aliases:** PVC-S; suspension PVC; s-PVC; bulk PVC (minor)
- **Status:** established
- **Chemistry:** vinyl chloride monomer (VCM) polymerized by free-radical
  mechanism (peroxide initiators) in water suspension at ~40–70 °C,
  ~0.5–1 MPa (unverified); droplets ~50–200 µm stabilized by suspending
  agents; reaction exothermic — cooling and agitation critical; PVC
  particles ~100 µm average. K-value ~57–66 grades.
- **Feedstocks:** VCM (from ethylene oxychlorination — direct
  chlorination + oxychlorination balance: C₂H₄ + Cl₂ → C₂H₃Cl + HCl;
  C₂H₄ + 2HCl + ½O₂ → C₂H₃Cl + H₂O), water, initiators.
- **Products:** PVC resin (suspension ~80 % of PVC, unverified) → pipe,
  fittings, profile, flooring, cable.
- **Energy intensity:** moderate; monomer recovery loop energy.
- **Environmental/safety:** VCM is a carcinogen — closed-loop handling,
  residual monomer stripping required; HCl off-gas; PVC end-of-life
  issues (D079) — mechanical/chemical recycling routes emerging.
- **Cross-references:** D036, D072, D071, D037, D065, D079, D016.

### PROC-000024 — LDPE autoclave polymerization

- **Name/aliases:** high-pressure LDPE; autoclave process; ICI process
- **Status:** established
- **Chemistry:** ethylene + radical initiator (O₂ or peroxide) at
  ~2000–3000 bar, ~150–300 °C (unverified) in stirred autoclave;
  free-radical polymerization with extensive chain transfer → highly
  branched LDPE (density 0.910–0.940 g/cm³). Tubular-reactor variant
  similar chemistry with axial temperature profile.
- **Feedstocks:** ethylene, initiator, ethylene recycle.
- **Products:** LDPE film/bottles/coatings — low-density, flexible,
  good clarity.
- **Energy intensity:** very high — extreme pressure compression.
- **Environmental/safety:** high-pressure flammable gas service;
  initiator handling; recycle separation energy.
- **Cross-references:** D036, D071, D037, D065, CMP-000007, D016.

### PROC-000025 — HDPE Ziegler–Natta/Ni polymerization

- **Name/aliases:** HDPE process; Ziegler process; Phillips process;
  slurry polymerization; gas-phase UNIPOL HDPE
- **Status:** established
- **Chemistry:** ethylene homopolymerized at low pressure (~0.1–4 MPa)
  and moderate T (~70–110 °C, unverified) with heterogeneous catalysts:
  TiCl₄/MgCl₂ supported Ziegler–Natta (Al-alkyl cocatalyst) or Cr/SiO₂
  Phillips catalyst → linear HDPE (density 0.941–0.965 g/cm³, high
  crystallinity ~70–90 %, unverified). Slurry process in hydrocarbon
  diluent; gas-phase fluidized-bed avoids diluent.
- **Feedstocks:** ethylene, catalyst system, hydrogen (MW control).
- **Products:** HDPE bottles/pipe/film — high stiffness, chemical
  resistance.
- **Energy intensity:** low-moderate (low pressure).
- **Environmental/safety:** catalyst residues (Ti/Cr) control; solvent
  recovery in slurry plants; flammable ethylene.
- **Cross-references:** D036, D071, D037, D065, D038, CMP-000007.

### PROC-000026 — LLDPE (UNIPOL/solution processes)

- **Name/aliases:** linear low-density polyethylene; UNIPOL-II;
  solution-process LLDPE (Sclairtech); LLDPE film grade
- **Status:** established
- **Chemistry:** ethylene copolymerized with 1-butene/1-hexene/1-octene
  (5–12 mol% comonomer, unverified) over constrained-geometry
  metallocene or Ziegler–Natta catalysts in gas-phase fluidized bed
  (~80–100 °C, ~2 MPa, unverified) or solution loop; short-chain
  branching from comonomer → density ~0.910–0.940 g/cm³ with linear
  backbone — superior puncture/tear vs LDPE.
- **Feedstocks:** ethylene, α-olefin comonomer (from ethylene
  oligomerization or imported), catalyst.
- **Products:** LLDPE stretch/food/bag film, rotomolding.
- **Energy intensity:** low-moderate.
- **Environmental/safety:** similar to HDPE; metallocene catalyst
  handling (pyrophoric cocatalysts historically — MAO).
- **Cross-references:** D036, D071, D037, D065, CMP-000007, D016.

### PROC-000027 — Methanol synthesis

- **Name/aliases:** methanol process; Lurgi low-pressure; ICI methanol
- **Status:** established
- **Chemistry:** syngas (CO + CO₂ + H₂, H₂/(CO+CO₂) ~2.05, unverified) over
  Cu/ZnO/Al₂O₃ catalyst at ~220–280 °C, ~5–10 MPa (unverified);
  CO₂-hydrogenation route dominant on modern plants:
  CO₂ + 3H₂ → CH₃OH + H₂O (ΔH ≈ −49 kJ/mol); CO route:
  CO + 2H₂ → CH₃OH (ΔH ≈ −90 kJ/mol). ~99 % per-pass conversion with
  recycle; methanol-to-olefins (MTO) is major downstream use.
- **Feedstocks:** syngas from SMR (PROC-000006) or coal gasification.
- **Products:** methanol → formaldehyde, MTBE/MTG, acetic acid, MTO
  olefins, marine fuel blending.
- **Energy intensity:** high — syngas generation dominates; ~0.5–0.7 GJ/t
  methanol process heat (unverified).
- **Environmental/safety:** CO/CO₂/H₂ toxic/flammable; methanol toxic
  (blindness hazard); Cu catalyst sintering/cl in feed.
- **Cross-references:** D036, D071, D072, D074, PROC-000006,
  CMP-000011.

### PROC-000028 — Fischer–Tropsch synthesis

- **Name/aliases:** FT synthesis; SASOL process; GTL (gas-to-liquids);
  CTL; BTL
- **Status:** established (commercial niche; e.g., Sasol, Shell Pearl GTL)
- **Chemistry:** syngas (H₂:CO ≈ 2:1) over Fe or Co catalyst
  (promoted, often slurry or fixed bed) at ~200–350 °C, ~2–5 MPa
  (unverified); polymerization-growth mechanism: nCO + 2nH₂ →
  (CH₂)ₙ + nH₂O; broad product slate C₁–C₅₀+ waxy hydrocarbons; Co
  favours high wax selectivity, Fe favours olefins/oxygenates;
  product upgraded by hydrocracking/isomerization to diesel/jet/naphtha.
- **Feedstocks:** syngas from natural gas (GTL), coal (CTL), biomass
  (BTL).
- **Products:** synthetic diesel/jet, naphtha, waxes, some chemicals.
- **Energy intensity:** very high — syngas step + FT + upgrading;
  economics depend on gas price and carbon pricing.
- **Environmental/safety:** CO/flammable gas service; wax handling;
  high capital cost; lifecycle GHG advantage vs crude only with clean
  syngas (unverified).
- **Cross-references:** D036, D071, D072, D074, PROC-000006,
  PROC-000010, D029.

### PROC-000029 — Partial oxidation / gasification

- **Name/aliases:** partial oxidation (POX); entrained-flow gasification;
  Shell gasifier;Texaco gasifier; autothermal reforming (ATR);
  combined reforming
- **Status:** established
- **Chemistry:** heavy oil/resid/coal + O₂ (not air, to avoid N₂) +
  steam at ~1200–1600 °C, ~2–8 MPa (unverified) → syngas (CO + H₂) +
  CO₂; non-catalytic flame/partial-combustion chemistry, no catalyst;
  slag/vitrified ash tapped; raw syngas quench-cooled then shifted
  (PROC-000007) and cleaned (COS hydrolysis, acid gas removal).
  Used for GTL/CTL feed and hydrogen.
- **Feedstocks:** resid, coal, petcoke, biomass slurries.
- **Products:** syngas → H₂, FT liquids, chemicals.
- **Energy intensity:** high but partially self-sustaining (partial
  combustion provides heat).
- **Environmental/safety:** high-T refractory service; slag handling;
  H₂S/CO/CO₂-rich gas; oxygen plant integration; heavy-metal ash.
- **Cross-references:** D036, D071, D072, D074, PROC-000006,
  PROC-000028, D041.

### PROC-000030 — Amine carbon capture (post-combustion)

- **Name/aliases:** amine scrubbing; MEA/Piperazine CO₂ capture;
  post-combustion capture (PCC); solvent-based capture
- **Status:** established (commercial pilots; some large projects)
- **Chemistry:** flue gas (~4–15 % CO₂) contacted countercurrently with
  aqueous amine (30 wt% MEA typical, or hindered amines/
  piperazine blends) at ~40 °C: RNH₂ + CO₂ + H₂O ⇌ RNH₃⁺ + HCO₃⁻;
  rich solvent regenerated by steam stripping at ~120 °C releasing
  ~95 %+ CO₂ (unverified capture ~90 %). Energy penalty ~15–30 % of
  plant output (unverified) mainly reboiler steam.
- **Feedstocks:** flue gas from power plants, cement, steel, refinery
  heaters.
- **Products:** concentrated CO₂ stream for storage/utilization (CCUS).
- **Energy intensity:** high parasitic load — key deployment barrier.
- **Environmental/safety:** amine degradation products (nitrosamines,
  ammonia slip); solvent emissions; CO₂ compression/storage safety.
- **Cross-references:** D036, D071, D041, D074, D049, D093.

### PROC-000031 — Calcium-looping carbon capture (CaL)

- **Name/aliases:** calcium looping; CaO/CaCO₃ cycle; sorbent-based
  looping capture
- **Status:** pilot/demonstration scale (several MWth pilots;
  commercial status evolving — mark preliminary)
- **Chemistry:** two reactors: carbonation at ~600–700 °C:
  CaO + CO₂ → CaCO₃ (ΔH ≈ −178 kJ/mol); calcination at ~850–950 °C
  driven by oxyfuel/solar heat: CaCO₃ → CaO + CO₂. Net energy cost
  lower than amine in principle if calcination heat is
  waste/renewable-supplied (unverified). Sorbent deactivation via
  sintering mitigated by sorbent additives/doping.
- **Feedstocks:** limestone (cheap, abundant), flue gas CO₂.
- **Products:** concentrated CO₂; CaO loop (steady state).
- **Energy intensity:** high-temperature heat demand; benefits when
  paired with cement kilns or oxyfuel systems.
- **Environmental/safety:** solids handling at high T; attrition;
  limestone supply logistics; less chemical hazard than amines.
- **Cross-references:** D036, D071, D041, D074, D039, PROC-000030,
  D096 (mechanochemistry angle for sorbent prep — emerging).

## E. Chlor-alkali history note and misc.

### PROC-000003 — Chlor-alkali process (NaOH/Cl₂/H₂)

- **Name/aliases:** chlor-alkali electrolysis; membrane cell;
  diaphragm cell (historical); mercury cell (historical/phased out)
- **Status:** established (graph seed PROC-000003; implements RXN-000016)
- **Chemistry:** 2NaCl + 2H₂O → 2NaOH + H₂ + Cl₂ by brine electrolysis.
  Modern dominant technology: membrane cell (~1980s onward) — cation-
  exchange membrane (Nafion-type, perfluorosulfonic acid) separates
  anolyte (~26–30 % NaCl, produces Cl₂ at anode and H⁺) from catholyte
  (dilute NaOH ~10–33 %, H₂ at cathode); ~3.0–3.3 V cell voltage
  (unverified). Historical: diaphragm cells (asbestos → polymer diaphragm,
  contaminated NaOH with NaCl) and mercury cells (Hg cathode amalgam —
  environmental mercury emissions drove phase-out; UNEP Minamata
  Convention). Energy ~2.2–2.4 MWh/t Cl₂ (unverified).
- **Feedstocks:** saturated NaCl brine (often from Solvay-type salt or
  natural brine), electricity.
- **Products:** NaOH (caustic soda), Cl₂, H₂ — all major commodity
  chemicals; downstream PVC, solvents, bleach, alumina digestion
  (PROC-000014), pulp.
- **Energy intensity:** high — among the largest electricity consumers
  of chemical industry.
- **Environmental/safety:** Cl₂ and H₂ flammable/toxic co-product;
  membrane fouling by Ca/Mg (pre-filtration needed); historical Hg
  cells banned in most jurisdictions (D094); asbestos diaphragm legacy.
- **Cross-references:** D036, D071, D028, D038, D094, RXN-000016,
  PROC-000005, PROC-000023.

## F. Remaining process records

### PROC-000033 — Wacker oxidation

- **Name/aliases:** Wacker process; ethylene→acetaldehyde; PdCl₂/CuCl₂
  oxidation
- **Status:** established (industrial; also textbook benchmark for
  homogeneous catalysis, D029)
- **Chemistry:** C₂H₄ + ½O₂ → CH₃CHO over PdCl₂/CuCl₂ in aqueous
  acetic acid/water at ~100–120 °C (unverified). Pd(II) oxidizes ethylene
  to acetaldehyde and is reduced to Pd(0); CuCl₂ reoxidizes Pd(0);
  Cu(I) reoxidized by O₂. Selectivity >95 % (unverified).
- **Feedstocks:** ethylene, O₂, water.
- **Products:** acetaldehyde → acetic acid (historically), pyridine,
  n-butanol routes.
- **Energy intensity:** low (mild conditions); O₂ air-blower only.
- **Environmental/safety:** Pd catalyst cost/precious-metal inventory;
  chloride corrosion; acetaldehyde flammable/toxic.
- **Cross-references:** D036, D029, D067, D016, CMP-000012.

### PROC-000034 — Ethylene oxychlorination / VCM manufacture

- **Name/aliases:** oxychlorination; ethylene dichloride (EDC) cracking;
  VCM process; balanced-chlorine PVC route
- **Status:** established
- **Chemistry:** two-step balanced process: (1) direct chlorination
  C₂H₄ + Cl₂ → C₂H₄Cl₂; (2) oxychlorination C₂H₄ + 2HCl + ½O₂ →
  C₂H₄Cl₂ + H₂O over CuCl₂ catalyst on alumina at ~200–260 °C,
  ~0.1–0.5 MPa (unverified) — reuses HCl from cracking; (3) EDC
  cracking at ~500 °C: C₂H₄Cl₂ → C₂H₃Cl + HCl. Net: C₂H₄ + Cl₂ →
  C₂H₃Cl + HCl (HCl recycled to step 2 → net zero HCl waste).
- **Feedstocks:** ethylene, chlorine (from PROC-000003), air.
- **Products:** VCM → PVC (PROC-000023); by-product EDC for solvents.
- **Energy intensity:** moderate — high-T cracking furnaces.
- **Environmental/safety:** VCM carcinogen closed-loop; Cl₂/HCl
  corrosive; Cu catalyst chloride handling; chlorinated-organics
  end-of-life concerns (D079).
- **Cross-references:** D036, D072, D071, PROC-000003, PROC-000023,
  D079, D016.

---

## Process comparison notes (Contact vs Ostwald, requested)

Both are catalytic gas-phase oxidations producing a strong acid from a
gas precursor, but differ fundamentally:

| Aspect | Contact (H₂SO₄) | Ostwald (HNO₃) |
|--------|-----------------|----------------|
| Overall | S + 1.5O₂ → H₂SO₄ (via SO₂→SO₃) | NH₃ + 2O₂ → HNO₃ + H₂O (via NO→NO₂) |
| Catalyst | V₂O₅ on silica/diatomite | Pt–Rh gauze (~90:10) |
| Key challenge | SO₂ oxidation equilibrium limited at low T; needs multi-pass + heat removal | NH₃ oxidation selectivity (NO vs N₂); Pt loss; NOx absorption efficiency |
| Absorption step | SO₃ into oleum (not water — mist) | NO₂ into water with NO recycle |
| Conditions | ~420–450 °C, ~atmospheric | ~850–950 °C oxidation, absorption at 1–50 bar variants |
| Emissions concern | SO₂/SO₃ acid mist | NOx (worse for smog/ozone, D043) |
| Feedstock link | sulfur/H₂S (PROC-000016 Claus) | ammonia (PROC-000001 Haber–Bosch) |

Both are among the highest-volume chemical processes and exemplify the
thermodynamic-kinetic trade-off central to reaction engineering (D071):
exothermic oxidation needs heat removal yet low temperature favours
equilibrium conversion — solved by adiabatic bed sequences with
intercooling (Contact) or rapid quench + separate absorption (Ostwald).
