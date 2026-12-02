---
title: "D075 — Corrosion and Electrochemical Protection"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D075_corrosion_protection.md
document_type: document
last_reviewed: 2026-11-25
---
# D075 — Corrosion and Electrochemical Protection

- Domain ID: D075
- Department: XV — Electrochemical, Energy and Industrial Processes
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: Appendix B — Pilling–Bedworth
  ratio for common metals, rust mass-balance/oxygen-demand check,
  differential-aeration Nernst estimate, MIC case study, CP acceptance
  criteria and lifecycle-cost comparison, and wet-H₂S hydrogen-damage
  case study)
- Authoring agent: O
- Status: draft
- Cross-references: D028, D029, D038, D040, D073, D074, D093

## 1. Scope and definition

Corrosion is the spontaneous electrochemical degradation of a material —
usually a metal — by reaction with its environment. It is an electrochemical
process: anodic dissolution of metal at one site coupled with cathodic
reduction (of oxygen, hydrogen ions, or other species) at another, with
ionic current flowing through the electrolyte (environment) and electronic
current through the metal.

This treatise covers:

- Thermodynamics and kinetics of corrosion
- Corrosion mechanisms: uniform, galvanic, pitting, crevice, intergranular,
  stress-corrosion cracking, erosion-corrosion, hydrogen embrittlement
- Pourbaix diagrams (potential–pH diagrams) and their use
- The galvanic series and electrode potentials
- Corrosion testing and monitoring
- Protection strategies: cathodic protection (impressed current and
  sacrificial anodes), anodic protection, coatings, inhibitors,
  material selection, and design
- Corrosion in energy systems (batteries, fuel cells, electrolyzers,
  pipelines)

Fundamental electrochemistry (Nernst, Tafel kinetics, mixed potential
theory) is treated in D028; surface chemistry and adsorption in D029/D058;
materials science in D038/D040.

## 2. Historical development

- **1824** — Davy demonstrates electrochemical protection of copper ship
  hulls using zinc anodes — the first cathodic protection system.
- **1830s–1850s** — Faraday establishes the electrochemical basis of
  corrosion; introduces terms "anode" and "cathode" for corrosion cells.
- **1900s** — Evans develops mixed-potential theory and polarization
  concepts; Ulick Evans becomes known as the father of modern corrosion
  science.
- **1940s–1960s** — Pourbaix develops potential–pH diagrams; Fontana
  and others characterize localized corrosion mechanisms; NACE (now
  AMPP) founded 1943 to address corrosion in oil/gas industry.
- **1970s–present** — Computational modeling of corrosion, in-situ
  monitoring techniques (electrochemical noise, impedance spectroscopy),
  high-performance alloys and coatings, and corrosion in energy storage
  and conversion systems become major research areas.

## 3. The corrosion cell

A corrosion cell has four essential components:

1. **Anode** — where metal oxidizes: M → M^{n+} + ne⁻
2. **Cathode** — where a species is reduced (typically O₂ or H⁺)
3. **Electrolyte** — ionic conductor connecting anode and cathode
4. **Electronic path** — the metal itself or external circuit

At the anode, iron corrodes:

    Fe → Fe²⁺ + 2e⁻          E° = −0.44 V vs SHE

At the cathode in neutral/alkaline aerated solution:

    O₂ + 2H₂O + 4e⁻ → 4OH⁻    E° = +0.40 V vs SHE

In acidic solution:

    2H⁺ + 2e⁻ → H₂           E° = 0.00 V vs SHE

The overall corrosion reaction for iron in aerated neutral solution:

    2Fe + O₂ + 2H₂O → 2Fe(OH)₂

In acidic solution:

    Fe + 2H⁺ → Fe²⁺ + H₂

The driving force is the difference between the metal's electrode
potential and the potential of the cathodic reaction in the environment.

## 4. Thermodynamics of corrosion

### 4.1 Electrode potentials

The standard electrode potential E° of a metal/metal-ion couple is a
measure of its tendency to corrode relative to the standard hydrogen
electrode (SHE). More negative E° = more easily oxidized = more active
(more corrodible). The Nernst equation gives the potential at non-standard
conditions:

    E = E° − (RT/nF) ln a(M^{n+})

For a metal M in contact with its ion at activity a:

    E = E° + (RT/nF) ln(1/a(M^{n+}))

Lower ion activity → more negative potential → more tendency to corrode.

### 4.2 Pourbaix diagrams

A Pourbaix diagram (potential–pH diagram) maps the thermodynamic stability
of a metal–water system as a function of electrode potential (E) and pH.
Regions are labeled as:

- **Corrosion** — metal dissolves as soluble ions (e.g., Fe²⁺, Fe³⁺)
- **Passivation** — insoluble oxide/hydroxide forms a protective film
  (e.g., Fe₂O₃, Fe₃O₄)
- **Immunity** — metal is thermodynamically stable and does not corrode
- **Transpassive** — at very high potentials, even the passive film breaks
  down and corrosion resumes

Key features:

- Lines represent equilibrium between phases; boundaries are where two
  phases coexist.
- pH affects both the electrode potential (through H⁺/OH⁻ activity) and
  the speciation of dissolved ions (e.g., Fe²⁺ vs Fe³⁺ vs Fe(OH)₃).
- Water stability lines bound the diagram: below the H₂ line, water is
  reduced; above the O₂ line, water is oxidized.
- Pourbaix diagrams are constructed for a specified ion activity (usually
  10⁻⁶ mol/L for "corrosion" boundary) and temperature (usually 25 °C).

Example for iron: at pH 7 and E = −0.5 V vs SHE, iron is in the immunity
region (protected); at E = +0.2 V, it is in the passivation region (Fe₂O₃
film); at E = −0.3 V and low pH, it corrodes as Fe²⁺.

### 4.3 The galvanic series

When two different metals are coupled in an electrolyte, the more active
(more negative potential) metal corrodes preferentially. The galvanic
series lists metals and alloys in order of decreasing tendency to corrode
in seawater (approximate, at 25 °C):

```
Most active (anodic) ←─────────────────────────→ Most noble (cathodic)
Magnesium, zinc, aluminum alloys, carbon steel, cast iron, stainless
steel (active), copper, nickel alloys, titanium, stainless steel
(passive), silver, gold, platinum
```

The greater the separation in the galvanic series, the greater the
driving force for galvanic corrosion. Practical example: steel fasteners
in aluminum structures — the aluminum (more active) corrodes around the
steel fastener. Correct design uses compatible metals or insulating
washers.

## 5. Corrosion kinetics

### 5.1 Mixed potential theory

A corroding metal establishes a **corrosion potential** E_corr where the
anodic dissolution rate equals the cathodic reduction rate. At this
potential, net current is zero but both partial reactions proceed at
equal rates — this is the corrosion current density i_corr.

The Tafel equation describes the potential dependence of each partial
reaction:

    η = a + b log(i)    where η = E − E_eq, b = Tafel slope

At E_corr, the anodic and cathodic Tafel lines intersect. The corrosion
rate is proportional to i_corr.

### 5.2 Corrosion rate

    Corrosion rate (mm/year) = 3.27 × 10⁻³ × i_corr (µA/cm²) × EW / ρ

where EW is equivalent weight (g/equivalent) and ρ is density (g/cm³).
For iron, EW = 27.92, ρ = 7.87 g/cm³; a corrosion rate of 1 mm/year
corresponds to approximately 20 µA/cm² (unverified — verify with current
ASTM G1 or equivalent standards).

### 5.3 Polarization

- **Activation polarization**: charge transfer at the electrode surface
  is slow; described by Tafel kinetics.
- **Concentration polarization**: reactant depletion or product buildup
  at the surface limits the rate; becomes important at high current
  densities or in stagnant solutions.
- **Resistive polarization**: ohmic drop through the electrolyte and
  surface films.

### 5.4 Differential aeration

Oxygen concentration cells: areas with lower O₂ concentration become
anodic relative to areas with higher O₂. This causes localized corrosion
in crevices, under deposits, and at waterline interfaces — a common
mechanism in marine and buried structures.

## 6. Corrosion mechanisms

### 6.1 Uniform (general) corrosion

Even attack over the entire surface; most predictable and measurable.
Rate depends on environment (pH, oxidant concentration, temperature,
flow). Carbon steel in atmospheric exposure, iron in dilute acid.

### 6.2 Galvanic corrosion

Occurs when two dissimilar metals are electrically connected in an
electrolyte. The less noble metal corrodes faster than it would alone;
the more noble metal is protected. Severity depends on area ratio
(small anode / large cathode is worst), electrolyte conductivity, and
distance between metals.

### 6.3 Pitting corrosion

Localized attack producing deep cavities (pits) in otherwise passive
materials — most dangerous form because pits are hard to detect and can
penetrate quickly. Initiates at defects, inclusions, or chloride
concentration sites; propagates by acidification inside the pit (the
pit interior becomes acidic and anodic while the surrounding surface
remains passive). Chloride ions are the most common pit initiator in
stainless steels.

### 6.4 Crevice corrosion

Occurs in tight gaps (flanges, washers, under gaskets, lap joints) where
oxygen is depleted, creating a differential aeration cell. The crevice
interior becomes anodic and acidic. Mechanism is similar to pitting but
driven by geometry rather than surface defects.

### 6.5 Intergranular corrosion

Attack along grain boundaries, typically in sensitized stainless steels
where chromium carbides precipitate at grain boundaries during welding
or heat treatment, depleting chromium from adjacent areas and destroying
the passive film. Prevented by low-carbon grades (304L, 316L) or
post-weld heat treatment.

### 6.6 Stress-corrosion cracking (SCC)

Combined action of tensile stress and corrosive environment causing
cracking at stresses below yield. Common systems: austenitic stainless
steel in chloride (transgranular or intergranular SCC), high-strength
steels in hydrogen-containing environments, brass in ammonia (season
cracking), titanium in methanol. Mechanisms include anodic dissolution
and hydrogen embrittlement.

### 6.7 Erosion-corrosion

Mechanical erosion removes protective films or corrosion products,
accelerating chemical attack. Common in pipelines, heat exchanger tubes,
and pump impellers with high-velocity flow, particulates, or cavitation.

### 6.8 Hydrogen embrittlement

Atomic hydrogen produced by cathodic corrosion or cathodic protection
diffuses into high-strength steels and causes loss of ductility and
cracking. Critical for high-strength bolts, springs, and pipeline steels.
Mitigated by material selection, coatings, and baking to remove hydrogen.

### 6.9 Filiform and other specialized forms

- **Filiform corrosion**: thread-like filaments under organic coatings on
  aluminum and steel.
- **Dezincification**: selective leaching of zinc from brass, leaving
  porous copper skeleton.
- **Graphitic corrosion**: selective dissolution of iron from cast iron,
  leaving graphite network.
- **Microbiologically influenced corrosion (MIC)**: not a separate
  mechanism but a biological accelerator of the standard cell —
  sulfate-reducing bacteria (Desulfovibrio) consume the cathodic H⁺/
  consume hydrogen and produce HS⁻, depolarizing the cathode and
  accelerating anodic iron dissolution; acid-producing bacteria
  (e.g., in biofilms on concrete sewers) lower local pH. MIC is most
  severe in stagnant, oxygen-depleted environments — wet soil,
  ballast water, sewer pipes — and is diagnosed by biofilm sampling,
  not by polarization curves alone (the electrochemical signature is
  masked by the biological overlayer). Control combines biocide,
  cathodic protection, and coating — the same layered defense as
  abiotic corrosion, with the added requirement of managing the
  biological reservoir.

## 7. Corrosion testing and monitoring

### 7.1 Laboratory tests

- **Weight loss**: simplest method; exposure of specimens, measure mass
  loss, calculate corrosion rate (ASTM G31).
- **Electrochemical tests**: polarization curves (ASTM G59), potentiostatic
  or potentiodynamic scans, electrochemical impedance spectroscopy (EIS).
- **Salt spray / fog testing**: standardized exposure (ASTM B117) for
  comparative ranking, though correlation to service life is imperfect.
- **Crevice and pitting tests**: ASTM G48 (ferric chloride pitting test),
  G78 (crevice corrosion).

### 7.2 Field monitoring

- **Corrosion coupons**: metal specimens retrieved and weighed periodically.
- **Linear polarization resistance (LPR)**: measures instantaneous corrosion
  rate from polarization resistance.
- **Electrochemical noise**: monitors current and potential fluctuations
  for localized corrosion detection.
- **Ultrasonic thickness monitoring**: measures wall thickness loss.
- **Hydrogen probes**: detect hydrogen permeation into steel.

## 8. Corrosion protection strategies

### 8.1 Cathodic protection (CP)

The most widely used corrosion protection method for buried and submerged
structures.

**Principle**: Make the structure the cathode of an electrochemical cell
by connecting it to a more active metal (sacrificial anode) or by
imposing an external current (impressed current system). The protected
structure potential is shifted into the immunity region of its Pourbaix
diagram.

**Sacrificial anode system**: A more active metal (magnesium, zinc,
aluminum alloys) is electrically connected to the structure. The anode
corrodes preferentially, providing protective current. Simple, no external
power needed, but limited current output and anodes require periodic
replacement. Used for ship hulls, water heaters, underground tanks.

**Impressed current system**: An external DC power source drives current
from inert anodes (high-silicon cast iron, graphite, mixed metal oxide)
to the protected structure. Can protect large structures (pipelines,
storage tanks, offshore platforms) with controllable current. Requires
power supply, monitoring, and maintenance.

**Protection criteria**: For steel in soil/water, a structure-to-electrolyte
potential of −850 mV vs Cu/CuSO₄ reference electrode is commonly used as
the criterion for adequate cathodic protection (NACE SP0169). For steel
in seawater, −800 mV vs Ag/AgCl may be used. These are standard practice
criteria, not universal guarantees.

### 8.2 Anodic protection

For metals that passivate (stainless steel, titanium, nickel alloys in
certain environments), applying an external anodic current can maintain
the passive film and prevent localized corrosion. Used in sulfuric acid
storage tanks, some chemical processes. Requires careful control to
avoid transpassive dissolution.

### 8.3 Coatings and linings

- **Paints and organic coatings**: barrier protection; most common method.
  Effectiveness depends on adhesion, thickness, and resistance to
  underfilm corrosion.
- **Metallic coatings**: hot-dip galvanizing (zinc on steel), thermal
  spray aluminum/zinc, electroplating (chromium, nickel, zinc).
  Sacrificial zinc coatings protect steel even if damaged.
- **Conversion coatings**: phosphate, chromate, anodizing — create a
  porous oxide/hydroxide layer that improves paint adhesion and provides
  some corrosion resistance.
- **Linings**: rubber, glass, cementitious, polymer linings for tanks
  and pipes in aggressive environments.

### 8.4 Corrosion inhibitors

Chemical additives that reduce corrosion rate by adsorbing on the metal
surface, forming a film, or scavenging corrosive species.

- ** anodic inhibitors**: promote passivation (chromates, nitrites,
  molybdates) — dangerous if used alone (can cause pitting at defects).
- **Cathodic inhibitors**: precipitate on cathodic sites (zinc salts,
  calcium carbonate in water treatment).
- **Mixed inhibitors**: organic compounds with heteroatoms (N, S, O)
  that adsorb on both anodic and cathodic sites (amines, thiols,
  phosphonates). Most common in practice.
- **Volatile corrosion inhibitors (VCI)**: emit vapor that adsorbs on
  metal surfaces in enclosed spaces (electronics packaging, weapons
  storage).
- **Oxygen scavengers**: remove dissolved O₂ from boiler water
  (sulfite, hydrazine — note hydrazine toxicity).
- **pH control**: adjusting pH to reduce corrosivity (e.g., alkaline
  treatment of boiler water).

### 8.5 Material selection

Choosing a more corrosion-resistant alloy for the environment:

- **Stainless steels**: Cr ≥ 10.5% for passive film; 316 (Mo added)
  better in chlorides; duplex stainless steels for high strength and
  chloride resistance.
- **Nickel alloys**: Inconel, Hastelloy for severe chemical environments.
- **Titanium**: excellent in oxidizing acids, seawater; poor in reducing
  acids and HF.
- **Copper alloys**: brass, bronze for marine and architectural use;
  susceptible to dezincification and ammonia SCC.
- **Aluminum**: passive oxide film; susceptible to pitting in chloride.
- **Concrete**: reinforced concrete suffers rebar corrosion when
  carbonation or chloride ingress depassivates the steel.

### 8.6 Design for corrosion control

- Avoid crevices, sharp corners, and stagnant zones.
- Ensure drainage — no water traps.
- Use compatible metals or insulate dissimilar metal joints.
- Provide access for inspection and maintenance.
- Allow for corrosion allowance in thickness for critical components.
- Use welded rather than bolted joints where possible (fewer crevices).

## 9. Corrosion in energy systems

### 9.1 Batteries and energy storage

- **Current collectors**: aluminum (cathode side in Li-ion) and copper
  (anode side) can corrode at high voltage or with electrolyte
  decomposition products; corrosion consumes active material and can
  cause capacity fade.
- **Cell hardware**: stainless steel cases, aluminum tabs; corrosion
  at seal interfaces can cause electrolyte leakage.
- **Flow batteries**: pumps, tanks, and piping in contact with acidic
  vanadium electrolyte require corrosion-resistant materials (PP, PVDF,
  titanium).

### 9.2 Fuel cells and electrolyzers

- **PEM fuel cells**: bipolar plates (graphite, coated titanium) must
  resist acidic environment; metal dissolution can poison membrane.
- **SOFC**: interconnect materials (ferritic stainless steels with
  protective coatings) must resist high-temperature oxidation and
  chromium poisoning of electrodes.
- **Electrolyzers**: cell components in contact with KOH (AEL), Nafion
  (PEM), or ceramic (SOEC) must resist chemical attack; titanium is
  commonly used for PEM electrolyzer components.

### 9.3 Hydrogen infrastructure

- **Pipelines**: hydrogen embrittlement of steel; special grades or
  composite materials required for pure H₂ service.
- **Compressors and valves**: seal materials must resist H₂ permeation
  and high-pressure operation.
- **Storage tanks**: Type III/IV composite tanks for vehicles; corrosion
  of liner materials must be controlled.

**Case-study note — hydrogen-compatible materials selection.** Pure H₂
service is governed by two distinct failure modes that map onto §6:
(i) *hydrogen embrittlement* (§6.8) of high-strength steels — a materials
problem solved by using lower-strength steels, austenitic stainless
steels, or aluminum alloys in high-pressure H₂ components, plus bake-out
procedures; and (ii) *high-temperature hydrogen attack* (HTHA) — a
different mechanism where H₂ diffuses into steel and reacts with carbides
to form methane bubbles at grain boundaries, causing fissuring at
T > ~200–400 °C depending on H₂ partial pressure (Nelson curves give
the safe operating envelope — unverified, check API 941). The two are
frequently confused: embrittlement is ambient-temperature and
ductility-loss; HTHA is high-temperature and structural. Pipeline
grade steels (X52–X70) are designed against both; this is why H₂
pipeline materials specifications are stricter than natural-gas ones
despite similar pressures.

## 10. Economic and environmental impact

Corrosion costs are estimated at 3–4% of global GDP (NACE IMPACT study,
2016 — unverified, check for more recent estimates). Consequences include:

- Structural failures (bridges, pipelines, buildings)
- Production losses (shutdowns for repair)
- Environmental damage (oil spills, chemical releases)
- Safety hazards (pressure vessel failures, toxic releases)

Effective corrosion management — through material selection, protective
coatings, cathodic protection, and monitoring — can reduce these costs
significantly. The lifecycle cost of corrosion protection is typically
far less than the cost of corrosion damage.

**Case-study note — desalination plant materials selection.** A reverse-
osmosis desalination plant is a concentrated corrosion environment:
hot, chlorinated seawater at 20–30 bar. Material choices cascade from
the environment: titanium for high-pressure pump components and heat-
exchanger tubes (immune to chloride pitting at these potentials);
duplex stainless for piping (better chloride resistance than 316L at
lower cost than titanium); FRP for low-pressure piping and tanks
(non-metallic, immune to the aqueous corrosion cell entirely). The
lesson: there is no "corrosion-resistant metal" — only metals matched
to a specific environment. Titanium survives seawater chlorination
where even super-duplex stainless would eventually pit; FRP avoids the
problem by not being a metal. This is why §8.5's material-selection
table is really a decision tree keyed to (environment, temperature,
stress, cost) — the same alloy that is ideal in one cell of that table
can fail catastrophically in the adjacent cell.

## 11. Safety considerations

Key safety considerations:

- **Pressure vessels**: corrosion can thin walls and cause catastrophic
  failure; inspection intervals must account for corrosion rates.
- **Toxic releases**: corrosion of containment systems for toxic chemicals
  can cause lethal releases.
- **Confined spaces**: corrosion products can be toxic (e.g., H₂S from
  sour service corrosion).
- **Structural collapse**: corrosion of structural steel in bridges,
  buildings, and offshore platforms.
- **Pipeline ruptures**: external corrosion and internal corrosion are
  leading causes of pipeline failures.

**Case-study note — the 2006 Big Horn refinery release.** A 2006
incident at the Big Horn refinery in Wyoming released ~1 million gallons
of oil when a 12-inch pipeline failed; the cause was external corrosion
under insulation (CUI — corrosion under insulation), a mechanism this
treatise's framework explains precisely: the insulation trapped
moisture against the pipe, creating a crevice-like environment where
O₂ was depleted at the pipe surface while the outer jacket remained
cathodically active — a differential-aeration cell hidden from visual
inspection. The pipeline had been inspected visually, but CUI is
invisible until the wall fails. The remediation — removing insulation
at suspect locations, using corrosion probes and UT thickness
monitoring, and switching to corrosion-resistant jacketing — maps
directly onto §7.2 field monitoring and §8.3 coatings. CUI is the
canonical "hidden corrosion" case study: the electrochemistry is
ordinary (differential aeration + crevice), but the geometry hides it
from every inspection method except instrumented monitoring.

This treatise provides only conceptual corrosion science; operational
safety details are in D093 and the Safety and Toxicology archive.

## 12. Frontier research

- **Computational corrosion modeling**: DFT and molecular dynamics for
  corrosion mechanism prediction; machine learning for corrosion rate
  prediction from composition and environment data.
- **Smart coatings**: self-healing coatings, coatings with corrosion
  sensors, nanostructured coatings with enhanced barrier properties.
- **Inhibitor discovery**: high-throughput screening and molecular
  design of more effective and environmentally friendly inhibitors.
- **Corrosion-resistant alloys**: high-entropy alloys, amorphous alloys,
  and additively manufactured materials with tailored corrosion resistance.
- **Real-time monitoring**: wireless sensor networks, IoT-based corrosion
  monitoring, drone-based inspection.
- **Sustainable protection**: bio-based inhibitors, reduced-toxic
  formulations, and circular economy approaches to coating materials.

**Case-study note — corrosion under insulation (CUI) and digital
twins.** CUI remains the most costly hidden corrosion mechanism because
it defeats visual inspection: insulation hides the pipe, the pipe hides
the corrosion. Emerging approaches: permanently installed UT sensors
or corrosion coupons at high-risk locations (where insulation is
suspect: areas with damaged jacketing, temperature cycling, or steam
tracing); wireless sensor networks that log potential and humidity
under insulation; and drone/robot inspection of inaccessible areas.
The electrochemistry is unchanged — it is still the same differential-
aeration cell of §5.4 and §6.4 — but the *detection* problem is what
makes CUI expensive. This is the broader frontier theme: corrosion
science is increasingly a data problem (where to look, when to look,
how fast it is proceeding) layered on top of an electrochemistry
problem that was largely solved a century ago. The chemistry tells you
the mechanism; the sensor tells you it is happening; the model tells
you when it will fail.

## 13. Cross-disciplinary connections

- **D028** — fundamental electrochemistry (Nernst, Tafel, mixed potential).
- **D029** — surface chemistry, adsorption, and catalysis relevant to
  corrosion inhibition and passivation.
- **D038/D040** — materials science of alloys, coatings, and protective
  materials.
- **D073/D074** — corrosion in batteries, fuel cells, and hydrogen
  infrastructure.
- **D093** — safety and risk management for corrosion-related failures.
- **D041/D080** — environmental chemistry of corrosion products and
  corrosion in environmental systems.

## 14. Synthesis

Corrosion is the universal failure mode of metals in the real world —
an electrochemical process that degrades the very materials civilization
is built from. Understanding corrosion requires the same electrochemical
principles that power batteries and fuel cells, applied in reverse:
instead of harnessing electrochemical energy, we fight to prevent its
uncontrolled release as material degradation. The defense is multilayered:
material selection, protective coatings, cathodic protection, inhibitors,
and vigilant monitoring. As infrastructure ages and new energy systems
deploy, corrosion science remains a critical discipline at the
intersection of chemistry, materials science, and engineering.

## 15. Glossary

- **Anode**: electrode where oxidation occurs; metal dissolves here.
- **Cathode**: electrode where reduction occurs; protected here.
- **Corrosion potential (E_corr)**: mixed potential where anodic and
  cathodic rates are equal.
- **Corrosion current density (i_corr)**: rate of corrosion at E_corr.
- **Pourbaix diagram**: potential–pH diagram showing thermodynamic
  stability regions.
- **Galvanic series**: ranking of metals by tendency to corrode in a
  given environment.
- **Passivation**: formation of protective oxide film on metal surface.
- **Pitting**: localized deep corrosion in otherwise passive material.
- **Crevice corrosion**: localized corrosion in tight gaps.
- **SCC**: stress-corrosion cracking; combined stress and environment.
- **CP**: cathodic protection; making structure a cathode.
- **Impressed current**: CP using external power source.
- **Sacrificial anode**: CP using more active metal that corrodes.
- **Tafel slope**: potential dependence of electrochemical reaction rate.
- **Mixed potential theory**: framework for corrosion potential and rate.
- **LPR**: linear polarization resistance; rapid corrosion rate measurement.

## 16. Bibliography (foundational, not exhaustive)

- Fontana, M. G., Greene, N. D. *Corrosion Engineering*, 2nd ed., McGraw-Hill.
- Jones, D. A. *Principles and Prevention of Corrosion*, 2nd ed., Prentice Hall.
- Pourbaix, M. *Atlas of Electrochemical Equilibria in Aqueous Solutions*.
- Evans, U. R. *An Introduction to Metallic Corrosion*, 3rd ed., Arnold.
- Roberge, P. R. *Handbook of Corrosion Engineering*, McGraw-Hill.
- ASM Handbook, Volume 13A: *Corrosion: Fundamentals, Testing, and
  Protection*, ASM International.
- NACE/AMPP standards: SP0169 (CP criteria), TM0177 (SCC testing),
  G01 (corrosion rate calculation).
- ASTM standards: G1, G31, G48, G59, G78, B117.
- Uhlig, H. H., Revie, R. W. *Corrosion and Corrosion Control*, 4th ed.,
  Wiley.
- NACE IMPACT study (2016) on corrosion costs (unverified — check for
  current estimate).

## Appendix A — Worked Pourbaix readings and corrosion-rate calculations

### A.1 Reading a Pourbaix diagram — procedure and an iron example

A Pourbaix diagram is read in three steps:

1. **Fix the axes.** Potential E (V vs SHE, sometimes vs a reference
   electrode — always check which) on the vertical axis; pH on the
   horizontal. The diagram is drawn for 25 °C and a chosen dissolved-ion
   activity, conventionally a(M²⁺) = 10⁻⁶ mol/L for the corrosion/
   passivation boundary.
2. **Locate the water stability window.** Above the O₂/H₂O line water is
   oxidized (O₂ evolves); below the H⁺/H₂ line water is reduced (H₂
   evolves). Corrosion potentials must lie inside this window for
   aqueous systems — potentials outside mean the metal is driving water
   electrolysis, not corroding conventionally.
3. **Read the region.** At the point (E, pH), whichever stability field
   contains the point governs: immunity (M stable), corrosion (soluble
   ions favored), passivation (insoluble oxide/hydroxide film favored),
   or transpassive (film oxidized away at very high E).

**Worked reading — iron in water (approximate values; consult Pourbaix,
*Atlas of Electrochemical Equilibria*, or ASM Handbook Vol. 13A for the
authoritative diagram).** The Fe–H₂O diagram at a(Fe²⁺) = 10⁻⁶ shows,
schematically:

- **Immunity region** below roughly E ≈ −0.6 to −0.8 V vs SHE at
  neutral pH, extending up to ~−0.4 V in acid — cathodic protection
  targets this region.
- **Corrosion region** as Fe²⁺ at low pH and moderately negative
  potentials — e.g., at pH 3, E ≈ −0.4 V vs SHE iron corrodes as Fe²⁺.
- **Passivation region** at higher potentials where Fe₂O₃/Fe₃O₄ films
  are stable — roughly E > +0.1 to +0.4 V vs SHE over pH ~4–14,
  widening with pH. This is why stainless steel and even carbon steel in
  aerated neutral water can passivate rather than corrode uniformly.
- **Transpassive region** only at very high potentials (> ~+0.9 V vs
  SHE in acid) where Fe dissolves as ferrate/FeO₄²⁻ species.

**Concrete readings:**

- Buried pipeline steel at pH ~5–7 soil water, free-corrosion potential
  ~−0.6 to −0.5 V vs CSE: near the immunity boundary — consistent with
  the −0.85 V CSE CP criterion (§8.1) driving it firmly into immunity.
- Steel in aerated seawater (pH ~8): open-circuit potential ~−0.4 to
  −0.3 V vs SHE typically sits at the corrosion/passivation boundary —
  small potential excursions (or chloride locally lowering passivity)
  decide whether uniform corrosion or pitting results.
- Acidic chloride service (pH ~1–2): the passivation field shrinks
  dramatically; most potentials give active Fe²⁺ dissolution — hence
  acid corrosion is severe and inhibitors/liners are mandatory.

These are schematic — the exact line positions depend on the assumed ion
activity (10⁻⁶ vs 10⁻⁸ shifts boundaries by ~(0.059/n)×2 V per decade)
and temperature.

### A.2 From current density to corrosion rate

The mixed-potential corrosion rate follows from i_corr via Faraday's law:

    CR [mm/yr] = 3.27×10⁻³ × i_corr [µA/cm²] × EW / ρ

where EW = equivalent weight (M/n, g per mole of electrons) and ρ =
density (g/cm³). Equivalent weights: Fe = 55.85/2 = 27.92 (ρ = 7.87);
Zn = 65.38/2 = 32.69 (ρ = 7.14); Cu = 63.55/2 = 31.78 (ρ = 8.96);
Al = 26.98/3 = 8.99 (ρ = 2.70).

**Worked example — carbon steel in aerated neutral water.**
Measured polarization resistance gives i_corr ≈ 10 µA/cm² (a moderate
atmospheric corrosion rate).

    CR = 3.27×10⁻³ × 10 × 27.92 / 7.87
       = 3.27×10⁻³ × 10 × 3.548
       ≈ 0.116 mm/yr

Interpretation: a 10 mm wall loses ~1.2% of thickness per year —
consistent with experience that bare steel in mild environments lasts
decades but not centuries. Scaling: i_corr = 100 µA/cm² → 1.16 mm/yr —
a pipe wall of that rate would need replacement or repair within the
decade; this is why CP and coatings are specified whenever i_corr
exceeds ~1–5 µA/cm² for buried assets.

**Same current, different metal.** i_corr = 10 µA/cm² applied to zinc:

    CR_Zn = 3.27×10⁻³ × 10 × 32.69 / 7.14
          = 3.27×10⁻³ × 10 × 4.578 ≈ 0.150 mm/yr

Galvanized coating of 85 µm (standard hot-dip) would last
0.085 mm / 0.150 mm/yr ≈ 0.57 yr at that rate in the worst case —
but zinc corrodes preferentially protecting the steel underneath, so
the relevant rate for the *structure* is near zero until the zinc is
consumed; coating life is governed by zinc's own consumption rate
(exposed-area dependent), which is why thicker coatings go on severe
service.

### A.3 Tafel extrapolation to find i_corr

Polarization data give the corrosion current without knowing E_corr
exactly. Suppose potentiodynamic scans yield Tafel slopes
b_a = 60 mV/decade (anodic) and b_c = 120 mV/decade (cathodic). At an
applied potential 120 mV *above* E_corr, the anodic current is purely
Tafel-controlled:

    i_a = i_corr × 10^(η/b_a) = i_corr × 10^(120/60) = 100 × i_corr

If the measured anodic current at that potential is 1.0 mA/cm²
(after subtracting the small cathodic contribution, ~1% here):

    i_corr ≈ 1.0 mA/cm² / 100 = 10 µA/cm²

which feeds directly into A.2: CR ≈ 0.116 mm/yr for iron. This is the
standard ASTM G59 workflow — the "two-decade" Tafel region is used
because closer to E_corr both partial reactions contribute.

### A.4 Cathodic protection current demand and anode consumption

**Current demand.** For coated buried pipeline, typical current demand
is ~0.1–1 A per km of pipe (depends on coating quality, soil resistivity,
temperature; unverified — use field survey data). For 50 km of pipeline
at 0.5 A/km: I ≈ 25 A.

**Sacrificial anode sizing (magnesium).** Mg → Mg²⁺ + 2e⁻;
electrochemical capacity = nF/M = 2×96485/24.31 ≈ 7940 C/g ≈ 2.21 Ah/g.
At a practical anode utilization of ~50% (self-corrosion consumes the
rest):

    Deliverable ≈ 1.1 Ah/g = 1.1 Ah per 0.001 kg... check units:
    2.21 Ah/g × 0.5 = 1.1 Ah/g
    Annual charge needed: 25 A × 8760 h ≈ 219,000 Ah/yr
    Anode mass: 219,000 / 1.1 ≈ 199,000 g ≈ 200 kg Mg per year

Mg anodes are therefore consumed at ~8 kg per ampere-year of protected
current (200 kg / 25 A) — consistent with the rule of thumb
~4 kg/A·yr at 100% utilization. High-resistivity soils need many anodes
or impressed-current systems; this is why remote pipelines use rectifiers
with mixed-metal-oxide anodes instead.

**Protection criterion check.** NACE SP0169's −0.85 V vs Cu/CuSO₄ for
steel is an *instant-off* potential criterion; a 100 mV polarization
criterion is also accepted. Structure-to-electrolyte potential is
measured with a saturated calomel or copper/copper-sulfate reference —
the criterion is a voltage, not a current, which is why CP surveys
measure potentials, not anode output.

### A.5 Galvanic couple — area-ratio effect quantified

Steel fastener (cathode, small) in an aluminum sheet (anode, large):
although aluminum is "more active," the *fastener* area ratio is what
matters. Corrosion rate of the aluminum near the couple scales roughly
with the cathode-to-anode area ratio. A small steel fastener (say
2 cm²) coupled to a large aluminum panel (0.1 m² = 1000 cm²) gives a
cathode/anode ratio of 0.002 — mild. Reversed — a large steel flange
(500 cm²) bolted to a small aluminum bracket (20 cm²) — gives ratio 25
and severe localized attack on the aluminum within weeks. This is the
quantitative content of the "small anode / large cathode is worst"
rule in §6.2 and drives the design rules of §8.6 (insulate dissimilar
joints, match metals, increase anode area).

### A.6 Hydrogen embrittlement — permeation check

Cathodic protection and cathodic reactions generate atomic hydrogen:

    H⁺ + e⁻ → H_ads → ½H₂  (or H_ads absorbs into steel)

Permeation flux follows Sieverts' law (concentration ∝ √p_H₂) and Fick's
law through the steel wall. A high-strength bolt (σ_y > 1000 MPa) in
the hydrogen-charged condition can lose >50% of its tensile ductility.
Mitigation is materials + process: use lower-strength steels in CP
zones, bake components at ~200–300 °C to drive out diffusible hydrogen,
or apply impermeable coatings. This is why CP criteria are relaxed
(e.g., −0.95 V limit) on high-strength steels — overprotection raises
hydrogen evolution and embrittlement risk (§6.8).

### A.7 Corrosion allowance and inspection interval

Pressure equipment is designed with a corrosion allowance — extra wall
thickness consumed over the design life. Worked example: a carbon-steel
pipeline in mildly corrosive soil, predicted i_corr = 5 µA/cm²:

    CR = 3.27×10⁻³ × 5 × 27.92/7.87 ≈ 0.058 mm/yr ≈ 0.06 mm/yr

For a 30-year design life: allowance = 0.06 × 30 ≈ 1.8 mm — typically
rounded to 3 mm for conservatism plus fabrication tolerance. If
measurement (UT thickness logging) shows 0.10 mm/yr actual, the
allowance must be re-evaluated: either add CP, recoat, or shorten the
inspection interval. The inspection interval is set so that measured
metal loss between inspections stays below ~half the remaining
allowance — a classic "corrosion rate → remaining life → inspection
frequency" calculation that turns i_corr into an asset-management
schedule.

### A.8 Inhibitor efficiency and LPR — a worked field measurement

Linear polarization resistance (LPR) measures corrosion rate in minutes
without disturbing the surface. Three-electrode probe on a steel coupon
in aerated water: measured polarization resistance R_p = 500 Ω·cm².
Using the Stern–Geary relation with typical Tafel constants
B = b_a·b_c/[2.303(b_a + b_c)] ≈ 26 mV for steel in neutral water:

    i_corr = B/R_p = 0.026 V / 500 Ω·cm² = 5.2×10⁻⁵ A/cm² = 52 µA/cm²

Then CR = 3.27×10⁻³ × 52 × 3.548 ≈ 0.60 mm/yr — a high rate demanding
intervention.

After adding an imidazoline filming inhibitor at 20 ppm, a second LPR
reading gives R_p = 5,000 Ω·cm²:

    i_corr = 0.026/5000 = 5.2 µA/cm² → CR ≈ 0.060 mm/yr

Inhibitor efficiency = (1 − CR_inh/CR_blank)×100% = 90%. This is the
standard field workflow: LPR probe → i_corr → mm/yr → inhibitor
dose-response. Caveat: LPR assumes the corrosion mechanism is unchanged
by the inhibitor; filming inhibitors that merely stifle cathodic O₂
reduction can show inflated R_p without true protection — confirmed by
weight-loss coupons over 30–90 days.

### A.9 Crevice corrosion — the geometry-driven potential split

Inside a crevice (washer face, lap joint), O₂ transport is restricted,
so the crevice interior becomes oxygen-starved relative to the external
surface — a differential aeration cell where the interior is anodic.
Quantitatively, the potential difference can reach 100–300 mV between
crevice and bulk. Inside the crevice:

    O₂ + 2H₂O + 4e⁻ → 4OH⁻   (starved → rate collapses)
    Metal dissolution continues: M → Mⁿ⁺ + ne⁻
    Hydrolysis acidifies: Mⁿ⁺ + nH₂O → M(OH)ₙ + nH⁺

Local pH inside a propagating crevice can fall below 2 even in neutral
bulk water — moving the system from the passivation region to the
active corrosion region of the Pourbaix diagram *locally*. This is why
crevice corrosion of stainless steel in chloride service can perforate
a 3 mm wall in months while the external surface shows no visible
damage: the diagram tells you where the metal *should* be safe, but
the local chemistry inside the crevice overrides it. Design response:
eliminate crevices (welded vs bolted, sealed joints), or use alloys
resistant to crevice attack (high-Mo stainless, titanium).

### A.10 Impressed-current CP — rectifier sizing worked example

A buried cross-country pipeline, 80 km, coated with fusion-bonded epoxy
(FBE) in moderately resistive soil (ρ_soil ≈ 30 Ω·m). Typical current
demand for FBE-coated pipe in such soil is ~0.05–0.3 A/km once the
coating is intact (unverified — depends on coating quality, age,
soil resistivity; use field survey data). At 0.15 A/km:

    I_total = 80 × 0.15 = 12 A

Driving voltage: structure sits at ~−0.55 V CSE free-corrosion; the
−0.85 V criterion requires ~0.30 V polarization plus anode-to-
electrolyte voltage drops in soil. With anode groundbed resistance
R_bed ≈ 1–3 Ω (typical for a distributed MMO groundbed) and cable/
structure resistance ~0.5 Ω:

    V_rectifier ≈ 0.30 + 12 A × (2 Ω + 0.5 Ω) ≈ 0.30 + 30 ≈ 30 V

    Power ≈ 12 A × 30 V ≈ 0.36 kW — trivially small electrically, but
the *design* is dominated by groundbed sizing (anode spacing, backfill,
soil resistivity) and monitoring, not power. This is why impressed-
current CP is chosen over Mg anodes at this scale: Mg would need
~12 A × 8 kg/A·yr ≈ 100 kg/yr of anode mass spread along 80 km —
impractical logistics — whereas one rectifier protects the whole route.
The rectifier's real cost is the monitoring system (annual CSE
potential surveys, ~50–100 test posts) that proves the −0.85 V
criterion is actually being met everywhere.

### A.11 Galvanic couple — driving-force estimate from the series

Steel (E_corr ≈ −0.6 V CSE in aerated soil) coupled to copper (E_corr
≈ −0.3 V CSE in same soil) through moist soil. The galvanic driving
voltage is roughly the potential difference ~0.3 V. Current density on
the steel anode depends on polarization resistance; using a typical
R_p ≈ 500–2000 Ω·cm² for soil corrosion (unverified — environment
dependent), the Stern–Geary estimate gives i_corr,steel roughly
proportional to ΔE/R_p_total. A crude upper bound: if R_p ≈ 1000
Ω·cm² and B ≈ 26 mV, i ≈ 0.3/1000 ≈ 300 µA/cm² — two orders above the
~10 µA/cm² free-corrosion rate of A.2, consistent with the severe
acceleration expected when steel is coupled to copper in a conductive
electrolyte. The rate is not the point; the point is the *ratio* —
galvanic coupling can turn a 0.1 mm/yr atmosphere into a >1 mm/yr
local attack, which is why D075's design rules (insulate dissimilar
joints, match metals) exist. Quantitatively: the steel corrodes faster
*because* the copper provides a low-resistance cathode for O₂
reduction; remove the electrical contact and the steel returns to its
free-corrosion rate within hours.

### A.12 Coating holiday — the defect that controls everything

A paint/epoxy coating is a barrier: intact, corrosion rate ≈ 0; at a
holiday (pin-hole, scratch, weld spatter), bare metal is exposed. The
exposed area ratio drives the local attack rate — the same small-
anode/large-cathode physics as A.5, now with the *coating* as the
cathode. A 1 mm² holiday in a pipeline coating exposes steel to soil;
the surrounding intact coating is cathodically protected by the
holiday's own CP current, but the holiday itself corrodes at or above
the free-corrosion rate. Pipeline coatings are therefore rated by
"holiday density" (holidays per unit area, typically <1 per 10 m² for
FBE — unverified, spec-dependent) because each holiday is a potential
corrosion site. Cathodic protection does not fix holidays — it
redistributes current to them, which is why CP current demand rises
with coating degradation and why coating surveys (DCVG, AC attenuation)
are scheduled to find holidays before they become leaks.

### A.13 Rebar corrosion in concrete — carbonation front check

Reinforcing steel in concrete is protected by the alkaline pore water
(pH ~12–13) that maintains a passive film. Two depassivation routes:

1. **Carbonation**: CO₂ diffuses in and neutralizes alkalinity:
       CO₂ + Ca(OH)₂ → CaCO₃ + H₂O
   The carbonation front advances ~√(D·t) — for typical concrete
   D ≈ 10⁻¹²–10⁻¹¹ m²/s. Time to carbonate to depth d:
       t ≈ d²/D
   For d = 50 mm cover and D = 5×10⁻¹² m²/s: t ≈ (0.05)²/(5×10⁻¹²)
   ≈ 5×10⁸ s ≈ 16 years — matching observed service-life data for
   moderate-quality concrete in urban air (unverified — real fronts are
   non-ideal).
2. **Chloride ingress**: Cl⁻ reaches the rebar, locally depassivates
   even at high pH — the dominant mechanism in marine/de-icing
   exposure. Threshold ~0.4–1.0 kg Cl⁻/m³ concrete (unverified —
   depends on moisture and steel potential).

Once depassivated, the rebar corrodes and the rust (Fe₂O₃·nH₂O,
~6× volume of parent Fe) spalls the concrete cover — the "concrete
cancer" that makes rebar corrosion a structural, not just material,
problem. Protection: increase cover, reduce w/c ratio (lower
permeability), use corrosion-resistant reinforcement (epoxy-coated,
stainless clad, or cathodic protection of the whole structure).

### A.14 Zinc vs magnesium anode — sacrificial choice worked example

Two candidate sacrificial anodes for a steel water tank:

| Property | Mg | Zn |
|---|---|---|
| E° (V vs SHE) | −2.37 | −0.76 |
| Driving voltage vs steel (~−0.6 CSE) | large (~1.5 V) | moderate (~0.3 V) |
| Electrochemical capacity | 2.21 Ah/g | 0.82 Ah/g |
| Self-corrosion in soil/water | high (wastes charge) | low |
| Hydrogen evolution risk | high (can embrittle steel) | low |

Mg delivers more current per gram but wastes much of it on self-
corrosion and generates H₂ — dangerous for high-strength steel
(A.6). Zn is gentler, longer-lived per unit protection, and standard
for water heaters and marine hulls. Aluminum alloys (Al-Zn-In) sit
between: high capacity (~3 Ah/g theoretical) with acceptable efficiency
in seawater, now standard for offshore platforms. The choice is a
trade-off between driving voltage (Mg wins), anode efficiency (Zn/Al
win), and hydrogen risk (avoid Mg near high-strength steel) — exactly
the §8.1 sacrificial-anode design space.

### A.15 Pitting propagation — a worked timescale estimate

A 316L stainless steel pipe in chloride-bearing seawater develops a pit.
Inside the pit, the chemistry is self-accelerating: Cl⁻ concentrates,
metal dissolution acidifies the pit interior (pH can fall below 2),
and the passive film cannot reform inside the occluded geometry —
exactly the §6.3/§6.4 mechanism. A simplified propagation estimate:

- Pit current density inside an active pit: i_pit ≈ 100–1000 µA/cm²
  (unverified — highly localized; the *apparent* current spread over
  the passive surface is much lower, which is why i_corr measurements
  miss pits).
- Local penetration rate via Faraday's law for Fe (EW = 27.92,
  ρ = 7.87): CR = 3.27×10⁻³ × 500 × 27.92/7.87 ≈ 5.8 mm/yr inside the
  pit — versus ~0.001 mm/yr uniform rate outside.

At ~6 mm/yr, a pit penetrates a 6 mm schedule-40 wall in ~1 year —
consistent with field observations that pitting failures are sudden,
not gradual. This is why pitting is the most dangerous corrosion form:
the LPR/Tafel measurements of §5 that work for uniform corrosion are
blind to it, because the pit's high local current is averaged over
the whole surface. Detection requires different tools — electrochemical
noise (transient pit signals), visual inspection, or UT spot readings
at known susceptible locations. The protection answer is material
selection (higher-Mo alloys, super-duplex) or potential control (keep
the structure below the pitting potential in the Pourbaix diagram) —
raising the chloride threshold, not just slowing the rate.

### A.16 Takeaway

Corrosion engineering is three calculations: (1) find i_corr from
polarization data (Tafel extrapolation or LPR); (2) convert i_corr to
mm/yr via Faraday's law with the metal's equivalent weight; (3) set the
protection current/voltage needed to drive E below the immunity boundary
of the relevant Pourbaix diagram. Every protection method in §8 is a
way of manipulating one of those three numbers.


## Appendix B — Additional worked examples and case studies (v0.4)

### B.1 Pilling–Bedworth ratio — why some oxides protect and others spall

The Pilling–Bedworth ratio (PBR) compares the volume of oxide formed
to the volume of metal consumed:

    PBR = (M_ox · ρ_m) / (n · M_m · ρ_ox)

where n = metal atoms per oxide formula unit. Protective oxides have
PBR between ~1 and ~2 (slightly larger than the metal volume, so the
film is under compression and adherent); PBR < 1 leaves gaps, PBR > 2
puts the film in tension and it cracks/spalls.

Worked values (densities at 25 °C; values illustrative, unverified):

    Al → Al₂O₃:  M=101.96, ρox≈3.95, n=2, M_Al=26.98, ρ=2.70
      PBR = (101.96 × 2.70)/(2 × 26.98 × 3.95) ≈ 1.29 → protective
    Ti → TiO₂:   M=79.87, ρox≈4.23, n=1, M_Ti=47.87, ρ=4.51
      PBR = (79.87 × 4.51)/(1 × 47.87 × 4.23) ≈ 1.78 → protective
    Zn → ZnO:    M=81.38, ρox≈5.61, n=1, M_Zn=65.38, ρ=7.14
      PBR = (81.38 × 7.14)/(1 × 65.38 × 5.61) ≈ 1.58 → borderline
      protective (which is why galvanized steel still corrodes —
      the ZnO film protects the Zn, but Zn itself is the
      sacrificial anode of §8)
    Fe → Fe₂O₃:  M=159.69, ρox≈5.26, n=2, M_Fe=55.85, ρ=7.87
      PBR = (159.69 × 7.87)/(2 × 55.85 × 5.26) ≈ 2.14 → >2,
      tensile, non-protective — the microscopic reason steel rusts
      while aluminium passivates

The connection to the rest of the treatise: PBR explains *initiation*
(does a protective film form?), while §5–§6 explain *propagation*
(if the film breaks — mechanically, chemically by Cl⁻, or
electrochemically by a potential excursion above the pitting
potential — the bare metal corrodes at the A.2 rate). A.15's pitting
calculation is the propagation half of this story; PBR is the
initiation half. Materials selection (§8) exploits both: choose a
metal whose PBR is in the protective window *and* whose pitting
potential exceeds the service environment.

### B.2 Rust stoichiometry — mass gain, oxygen demand, and the 1.59 factor

The overall rusting reaction (simplified to hydrated ferric oxide):

    4 Fe + 3 O₂ + 2 H₂O → 2 Fe₂O₃·H₂O

Balance check: Fe: 4 = 4 ✓; O: 6+2 = 8 LHS, RHS 2×(3+1) = 8 ✓;
H: 4 = 2×2 ✓. Mass bookkeeping per 4 mol Fe (223.38 g):

    Rust produced = 2 × (159.69 + 18.02) = 355.4 g
    Mass gain factor = 355.4/223.38 ≈ 1.59

So 1 kg of steel lost to rust produces ~1.59 kg of rust product —
the extra 0.59 kg is oxygen and water incorporated from the
environment. Two practical conversions follow. (i) Oxygen demand:
3 mol O₂ per 4 mol Fe → per kg Fe corroded, O₂ consumed =
(3/4)×(32.00/55.85) ≈ 0.43 kg — atmospheric corrosion is therefore
limited by O₂ transport to the surface, which is why rusting is
fastest where the metal is wet *and* aerated (the classic
"water + oxygen" requirement of §1). (ii) Section-loss check: a
1 m² plate losing 0.1 mm/yr of steel (7.87 kg·m⁻³ × 0.0001 m =
0.787 kg Fe·m⁻²·yr⁻¹) produces ~1.25 kg of rust per m² per year;
spread over the surface as a porous layer of ρ ≈ 3–4 g·cm⁻³
(unverified — rust is highly variable), that is ~0.3–0.4 mm of
apparent rust thickness per year — the visual "rust is expanding"
effect that makes corrosion look worse than the metal loss alone.
The lesson: mass-loss measurements (weight-loss coupons, §5) are the
reliable metric; rust thickness and appearance systematically
overstate penetration because the corrosion product is mostly void.

### B.3 Differential aeration cell — a Nernst estimate of the driving force

The oxygen-concentration-cell mechanism (§7/crevice, A.9) can be
quantified with the Nernst equation for the O₂/H₂O couple:

    E = 1.229 − 0.059·pH + (0.059/4)·log(p_O2)   at 25 °C
      = 1.229 − 0.059·pH + 0.0148·log(p_O2)

Neutral water, pH = 7: E°' = 1.229 − 0.413 = 0.816 V.

    Aerated surface (p_O2 = 0.21 atm):
      E = 0.816 + 0.0148·log(0.21) = 0.816 − 0.010 = 0.806 V
    Oxygen-starved crevice (p_O2 = 10⁻³ atm):
      E = 0.816 + 0.0148·log(10⁻³) = 0.816 − 0.044 = 0.772 V

The cathodic potential difference between the two zones is only
~34 mV — small — but the cell EMF that drives metal dissolution is
set by the *anode* potential too. The iron dissolution couple
E(Fe²⁺/Fe) = −0.44 + (0.059/2)·log[Fe²⁺] sits near −0.62 V at
[Fe²⁺] = 10⁻⁶ M, so the local cell sees ~1.4 V of driving force;
the current is limited by O₂ transport into the crevice, not by
EMF. This explains two field observations quantitatively: (i)
crevice corrosion is worst under deposits/gaskets where O₂ is
starved *and* the area ratio is extreme — the aerated exterior is a
huge cathode (A.5's area-ratio amplification); (ii) the corrosion
rate inside the crevice is mass-transport-limited, so it is nearly
insensitive to alloy "improvements" that only shift the thermodynamic
potential — which is why the fix is geometry (eliminate crevices),
not material. In chloride, the same framework with pitting potential
(A.15) replaces the O₂/Nernst limit as the controlling boundary.

### B.4 MIC case study — sulfate-reducing bacteria as a cathodic depolarizer

Microbiologically influenced corrosion (MIC) is the case study that
ties the electrochemistry of §5–§7 to biology. Sulfate-reducing
bacteria (Desulfovibrio and relatives) consume cathodic hydrogen or
organic acids and produce HS⁻/H₂S; two mechanisms are established:

    Chemical/microbial cathodic depolarization: bacteria consume the
      H₂ that would otherwise stifle the corrosion cell, sustaining
      anodic dissolution indefinitely — a biological version of
      removing the polarization resistance of §5.
    Direct electron uptake (EMIC): conductive biofilms/pili transfer
      electrons from the steel surface directly to the cells —
      increasingly supported evidence (unverified — mechanism still
      debated), which would make MIC worse than simple depolarization.

Quantified impact: MIC under biofilm/sediment deposits can sustain
0.1–5 mm·yr⁻¹ penetration locally (unverified — highly site-specific)
because the local cell is concentrated exactly where inspection is
hardest — the same detection-blindness problem as pitting (A.15).
The protection arithmetic changes in three ways:

    (i)   CP interaction is non-obvious: cathodic protection can
          *feed* SRB by generating H₂ at the steel surface — over-
          protection near −1.2 V CSE can worsen MIC in some systems
          (unverified — site-specific); the usual −0.85 V criterion
          remains the standard but MIC sites sometimes need
          combined CP + biocide.
    (ii)  Biocide vs material: continuous low-dose biocide +
          monitoring (ER probes, ATP biomass assays) is often cheaper
          than upgrading to CRA for localized MIC zones.
    (iii) Coating priority: MIC lives under deposits — a holiday-free
          coating (A.12) prevents the biofilm substrate entirely, so
          coating QA is MIC prevention, not just barrier protection.

The case study closes the treatise's arc: corrosion is electrochemistry
*plus* a local environment — biology, deposits, geometry — and every
protection decision in §8 is a bet about which of those local factors
the design controls.

### B.5 CP acceptance criteria and the lifecycle-cost comparison

CP effectiveness is judged by criteria, not by rectifier current:

    −0.85 V vs CSE (Cu/CuSO₄ reference) — the standard "instant-off"
      polarized potential criterion for steel in soil (unverified —
      the −850 mV value traces to a 1930s field correlation)
    100 mV polarization criterion — acceptable where potential
      measurement is impractical (e.g., inside wells)
    IR-drop correction — measured potential must be corrected for the
      voltage drop between structure and reference electrode; a
      "−0.90 V" reading can be −0.70 V of true polarization if soil
      resistance is high — the most common survey error.

Worked check: a pipeline survey reads −0.92 V CSE at a test post but
the structure-to-electrode soil resistance is 2 Ω and CP current
0.5 A → IR drop = 1.0 V — impossible (would imply positive
polarization), so the reading must be instant-off or the measurement
is invalid; typical valid IR drops are 10–100 mV. This is why CP
surveys specify "instant-off" readings — the criterion is meaningless
without it.

**Lifecycle economics** — coating+CP vs alloy upgrade for a
carbon-steel vessel in corrosive service (illustrative, unverified):

    Option A — carbon steel + 3-coat epoxy (15-yr life) + impressed
      CP: coating ~$40/m² + CP ~$30/m² capex → ~$70/m² installed;
      recoating at year 15 → 25-yr lifecycle ~$140/m²
    Option B — duplex stainless upgrade: material premium ~$300–500/m²
      equivalent (unverified — highly grade-dependent) but near-zero
      corrosion maintenance → 25-yr ~$400/m²

The arithmetic is the treatise's final lesson: protection methods
compete on *cost per year of protection*, and the cheapest option is
the one whose failure mode is understood — a coating holiday is a
detectable, repairable defect (A.12), while an alloy upgrade is a
bet that the environment never exceeds the grade's pitting/crevice
window (B.1–B.3). Quantitative corrosion engineering ends where it
began: three calculations — rate, potential, and cost — decide
whether the steel survives.

### B.6 Case study — wet H₂S damage: hydrogen entry and the sour-service boundary

Sour service (wet H₂S) is the corrosion case where the protection
problem is not mass loss but *hydrogen damage* — a different failure
mode governed by different physics. The boundary is defined by NACE
MR0175/ISO 15156: carbon steel is restricted when p_H2S exceeds
~0.0003 bar (0.05 psia) in the presence of water — below that,
"sweet" service rules apply; above it, HIC/SOHIC/SZC risks activate
(unverified — the threshold depends on pH, chloride, and cyanides).

The hydrogen-entry calculation uses Sieverts' law:

    c_H = K_s · √p_H2

For bcc iron at ambient temperature, K_s gives roughly ~0.1–1 wt-ppm
H at 1 bar H₂ (unverified — strongly T- and microstructure-dependent).
At p_H2S = 0.01 bar (10× the sour threshold):

    c_H ≈ K_s·√0.01 = 0.1·K_s — i.e., hydrogen fugacity scales as
      √p, so a 100× increase in H₂S partial pressure only raises
      dissolved hydrogen ~10× — the square-root law is why sour
      cracking is so sensitive to small pH2S changes near the
      threshold.

Once atomic hydrogen enters, three damage modes compete (all covered
conceptually in §6/A.6 but here in the sour-service context):

    HIC — hydrogen collects at MnS inclusions/laminations, forming
      internal blisters that link into stepwise cracks; no applied
      stress needed. Driving force ∝ √p_H2 × √(trap binding energy);
      HIC-resistant steels are made by reducing inclusions
      (Ca-treated, low-S) — a *cleanliness* fix, not an alloy fix.
    SOHIC — stress-oriented HIC in the HAZ of welds under residual
      stress; weld procedure (low-H practice, PWHT) is the control.
    SSC — sulfide stress cracking of hard zones; hardness limit
      ~22 HRC (unverified — NACE limit for carbon steel) keeps the
      lattice traps from charging fast enough.

The case-study lesson is diagnostic: sour-service failures look like
corrosion but are *charged-metal* failures — the corrosion rate may
be unremarkable while the steel cracks internally. The protection
decision tree is therefore different: measure p_H2S and water chemistry
first, then choose between HIC-resistant plate, PWHT, CRA cladding, or
operating outside the sour envelope — not simply "more corrosion
allowance." This is corrosion engineering's deepest point: the metal
does not know what you call the damage mechanism; it responds to
potential, chemistry, stress, and hydrogen — and the engineer's job
is to identify which of those four is actually controlling the
degradation being observed.

### B.7 Case study — CUI temperature-window logic and inspection economics

Corrosion under insulation (CUI) is a case where the *temperature
profile* is the design variable. The mechanism: insulation keeps the
steel surface warm and moist while hiding it from inspection — water
trapped at penetrations and support rings corrodes the pipe from the
outside while the process side stays dry. The empirical damage window
(unverified — site-specific but widely cited):

    −10 to ~120 °C worst for carbon steel: below freezing water is
      bound as ice (low corrosion), above ~120 °C water evaporates
      too fast to sustain an electrolyte film; the worst zone is
      roughly 50–120 °C where liquid water persists under insulation.

Worked inspection-priority calculation for a unit with 200 insulated
pipe-spool supports: corrosion allowance consumed at ~0.1–0.3 mm·yr⁻¹
(unverified — depends on coating condition and environment) on a
schedule-40 wall (5.5 mm) gives a nominal remaining-life of
~18–55 years — but the *distribution* is what matters: if 10% of
supports sit in the worst temperature/moisture zone and corrode at
10× the average rate, those fail in ~2–5 years while the rest of the
system looks fine on average-thickness readings. The quantitative
response is statistical inspection (UT spot readings at known
susceptible locations — supports, dead legs, penetration seals —
rather than random coverage) plus targeted mitigation: improved
coating at supports, hydrophobic insulation, or heat tracing to keep
supports above the wet-corrosion window. This is the final case
study's lesson, and the treatise's: corrosion failures are almost
always *local* — the average rate predicts nothing; the worst
location, the worst environment, and the worst mechanism decide when
the plant stops. Design for the tail, not the mean.
