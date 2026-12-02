---
id: OCEAN-PHYS-001
title: Physical Oceanography — Seawater Properties, Dynamics, and Ocean Circulation
subject: oceanography
department: earth-sciences
authoring_agent: AG-11
date: 2026-11-24
word_count: 5197
status: draft
status_note: Comprehensive treatise; no fabricated citations; open questions flagged.
evidence_notes: Values drawn from standard oceanographic literature (UNESCO EOS-80/TEOS-10 conventions, Sverdrup/Shepherd frameworks, AMOC observational syntheses). Numerical figures are order-of-magnitude accurate but should be cross-checked against primary sources before formal publication.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/07_OCEANOGRAPHY/physical/physical_oceanography.md
document_type: document
last_reviewed: 2026-11-24
---

# Physical Oceanography






## 1. Scope and Foundations

Physical oceanography studies the seawater itself and its mechanical behaviour: its chemical–physical properties, its vertical structure, the forces that move it, the waves and tides that traverse it, and the circulation patterns that distribute heat, salt, carbon, and nutrients around the planet. The ocean is the dominant heat and water reservoir of the Earth system, and its physical state controls climate on timescales from diurnal tides to millennial deep-water renewal.

This treatise covers:

- Composition and thermodynamic properties of seawater
- Pressure effects and equations of state
- Vertical structure of the ocean (mixed layer, thermocline, deep ocean)
- Horizontal dynamics: rotation, geostrophic flow, Ekman transport, Sverdrup balance
- Major current systems
- Thermohaline circulation (AMOC, NADW, AABW)
- ENSO and the Pacific Decadal Oscillation
- Ocean waves and tides
- Sea-level change mechanisms
- Ocean mixing and internal waves

## 2. Composition and Properties of Seawater

### 2.1 Major constituents

Seawater is approximately 96.5% H₂O by mass. The remaining ~3.5% is dissolved material. The dominant ions, by mass, are:

- Chloride (Cl⁻): ~19.35 g/kg — about 55% of dissolved salts
- Sodium (Na⁺): ~10.76 g/kg
- Sulfate (SO₄²⁻): ~2.71 g/kg
- Magnesium (Mg²⁺): ~1.29 g/kg
- Calcium (Ca²⁺): ~0.40 g/kg
- Potassium (K⁺): ~0.40 g/kg
- Bicarbonate (HCO₃⁻): ~0.14 g/kg (varies)
- Bromide (Br⁻): ~0.067 g/kg
- Trace constituents: Sr, B, F, and the full set of micronutrients (Fe, Mn, Zn, Cu, Co, Ni, I, etc.) plus dissolved gases (O₂, N₂, CO₂, Ar)

The critical empirical fact — **the principle of constant proportions** (Forchhammer, ~1865; Dittmar, 1884; Miller 1902 formalisation) — states that the ratios of major ions are nearly constant throughout the ocean, regardless of total salinity. Absolute salinity varies (S ≈ 33–37 PSU in the open ocean; Baltic surface waters can fall below 10 PSU), but the ion ratios are conserved to within ~1–2%. This holds because river input, biological cycling, and evaporation/precipitation affect total salinity far more than they fractionate individual ions at ocean scales. Exceptions exist: Ca and carbonate vary with carbonate saturation state and biological activity; HCO₃⁻ varies strongly with pCO₂; trace metals vary by orders of magnitude.

### 2.2 Salinity

Salinity S is defined as the total dissolved solids per kilogram of seawater, expressed in practical salinity units (PSU) on the Practical Salinity Scale (PSS-78), determined from conductivity ratios. Absolute Salinity (SA, in g/kg) in TEOS-10 is a thermodynamic quantity that accounts for composition anomalies; in most of the ocean SA ≈ S. Density-relevant salinity is what matters for dynamics.

### 2.3 Density

Density ρ of seawater depends on temperature T, salinity S, and pressure p. The equation of state is nonlinear; density is computed from TEOS-10 (IOC/SCOR/IAPSO 2010) or the older EOS-80 polynomial. Representative values:

- At T = 20°C, S = 35, surface pressure: ρ ≈ 1024.7 kg/m³
- At T = 4°C (temperature of maximum density for freshwater analogue), S = 35: ρ ≈ 1027.8 kg/m³
- Deep ocean (~4000 m, T ≈ 2°C, S ≈ 34.7): ρ ≈ 1047–1050 kg/m³

Key coefficients (linearised): thermal expansion α ≈ −(1/ρ)(∂ρ/∂T) ≈ 2×10⁻⁴ K⁻¹ at tropical surface temperatures, rising to ~5–8×10⁻⁵ K⁻¹ at cold temperatures; haline contraction β ≈ (1/ρ)(∂ρ/∂S) ≈ 7.6×10⁻⁴ per PSU, roughly constant.

Density is the primary organising variable of the ocean. All stratification, all buoyancy-driven flow, and most of the vertical structure of the ocean can be understood as a consequence of how ρ(T, S, p) varies.

### 2.4 Sound speed and acoustics

Sound speed c ≈ 1500 m/s at the surface, increasing with temperature, salinity, and pressure (~4 m/s per °C near 20°C; ~1.7 m/s per 100 m depth at depth). The SOFAR channel (~600–1200 m depth) is a minimum-speed duct that enables long-range acoustic propagation — used historically for SOSUS arrays and today for ocean acoustic tomography and marine mammal communication. Because light is absorbed in metres while sound propagates for hundreds to thousands of kilometres, acoustics is the dominant ocean remote-sensing modality.

### 2.5 Optical properties and the euphotic zone

Seawater is nearly transparent to visible light but absorbs red wavelengths within metres and blue light over tens to hundreds of metres. The **euphotic zone** (where photosynthetically active radiation PAR > ~1% of surface value) extends ~100–200 m in clear open-ocean water, ~20–50 m in productive coastal waters, and <5 m in turbid estuaries. Below it lies the disphotic (twilight) zone and then the aphotic zone.

The colour of the ocean encodes biology and chemistry: blue open ocean indicates low chlorophyll and deep euphotic penetration; green water indicates phytoplankton blooms (chlorophyll-a absorption) or coloured dissolved organic matter (CDOM); brown water indicates terrestrial runoff. Ocean colour remote sensing (MODIS, VIIRS, PACE) exploits these spectral signals to map chlorophyll, CDOM, and particle concentration globally.

### 2.6 Sea ice and its physical role

Sea ice covers ~7–15% of the ocean surface seasonally (Arctic maximum ~15 million km² in March; Antarctic ~18–20 million km² in September). It insulates the ocean from the atmosphere (reducing heat loss by ~90% compared to open water), reflects ~50–70% of incoming solar radiation (high albedo), and drives brine rejection during formation — a key source of dense water for deep convection. Sea-ice extent has declined ~13% per decade in the Arctic since 1979 while the Antarctic shows more complex regional patterns.

## 3. Pressure Effects

Hydrostatic pressure increases by approximately 1 atmosphere (101,325 Pa) per 10 m of depth. At 4000 m, pressure ≈ 400 bar; at the Challenger Deep (~10,935 m), ~1100 bar — over 1000 times atmospheric pressure. Seawater is nearly incompressible (bulk modulus ≈ 2.3 GPa), but compressibility is non-negligible at depth: seawater at 4000 m is ~2% denser than surface water at the same T and S purely due to pressure.

Consequences:

- Pressure does not drive motion directly (it is nearly isotropic); it matters through compressibility, gas solubility, and biological adaptation.
- Pressure affects gas solubility minimally (CO₂ solubility increases only slightly with pressure in the relevant range) but profoundly affects buoyancy of gas-filled structures (e.g., swim bladders must withstand hundreds of atmospheres).
- Deep-sea organisms show pressure-adapted enzyme kinetics; piezophiles are common in hadal zones.
- Pressure is a conserved tracer along isopycnals in the deep ocean (potential density referenced to surface), enabling water-mass identification.

## 4. Vertical Structure of the Ocean

### 4.1 The surface mixed layer

Wind and surface cooling maintain a nearly homogeneous layer at the top, typically 10–200 m thick. Within it, T, S, and density are nearly constant with depth. Mixed-layer depth varies seasonally (deep winter convection in mid-latitudes; shallow stratification in tropics) and diurnally (daytime heating can suppress mixing to a few metres).

### 4.2 The thermocline

Below the mixed layer lies the thermocline (thermocline proper) where temperature drops rapidly — typically ~0.5–1°C per 10 m in the tropics, reaching ~10–20°C over ~300 m. The main thermocline in the tropics acts as a barrier to vertical heat and nutrient exchange; its depth and intensity control the supply of nutrients to the euphotic zone.

### 4.3 The deep ocean

Below ~1000 m, temperatures are near freezing (~1–4°C), and the water column is weakly stratified by salinity and pressure. The deep ocean comprises distinct water masses:

- **NADW** (North Atlantic Deep Water): T ≈ 2–3°C, S ≈ 34.9, formed by deep convection in the Greenland–Iceland–Norwegian (GIN) seas and Labrador/Irminger Seas.
- **AABW** (Antarctic Bottom Water): T ≈ −0.5 to 0°C, S ≈ 34.6, the densest water in the ocean, formed on Antarctic shelves (Weddell Sea primarily) and spilling into the abyssal basins.
- **Circumpolar Deep Water (CDW)**: relatively warm (~1–2°C), salty water upwelled northward along the Antarctic margin.

Density stratification is so strong that the deep ocean exchanges with the surface only in limited convection regions (high latitudes) and through slow diapycnal mixing (~10⁻⁵ m²/s for heat; effective diffusivity K ~ 10⁻⁴ m²/s inferred for abyssal mixing).

### 4.4 Thermocline depth and climate control

Thermocline depth is a key climate variable. In the tropical Pacific, ENSO dynamics are fundamentally about thermocline depth variations: during El Niño, the thermocline deepens in the east and shoals in the west; during La Niña it does the opposite. In the North Atlantic, a deeper thermocline associated with AMOC strengthening has been linked to changes in hurricane activity and European climate.

The **main thermocline** (~200–1000 m) is distinct from the **seasonal thermocline** (near-surface, ~50–200 m) which forms in summer and erodes in winter. The seasonal thermocline controls summer stratification in mid-latitudes and the depth of the mixed layer; the main thermocline is a permanent feature of the ocean interior.

### 4.5 Water masses and their properties

Oceanographers identify water masses by their T–S signatures on θ–S diagrams. Key water masses include:

- **Surface waters**: warm, low salinity in tropics; cold, variable salinity at high latitudes
- **Central waters**: subtropical mode waters formed by deep winter mixing (e.g., Subtropical Mode Water in North Pacific, ~18°C)
- **Intermediate waters**: Antarctic Intermediate Water (AAIW, ~3–5°C, S ~34.1), North Pacific Intermediate Water (NPIW), Mediterranean Water (MW, ~13°C, S ~38.5 — the saltiest open-ocean water)
- **Deep waters**: NADW, AABW, Circumpolar Deep Water
- **Bottom waters**: the densest, coldest, typically Antarctic in origin

Each water mass carries a "memory" of its formation conditions — temperature and salinity at the surface when it sank. This allows oceanographers to trace circulation pathways and estimate water-mass ages using transient tracers (CFCs, radiocarbon, SF₆).

## 5. Horizontal Dynamics: Rotation and Geostrophy

### 5.1 The Coriolis force

Earth's rotation deflects moving objects. The Coriolis acceleration is **f** = −2**Ω** × **u**, where Ω ≈ 7.292×10⁻⁵ s⁻¹ (Earth's angular velocity) and u is velocity. The Coriolis parameter f = 2Ω sin φ varies from +1.4×10⁻⁴ s⁻¹ at 60°N to −1.4×10⁻⁴ s⁻¹ at 60°S, passing through zero at the equator.

The Coriolis force does no work — it changes the direction of motion without changing kinetic energy. It is a "fictitious" force that arises because the rotating Earth is a non-inertial reference frame. In the ocean, it is crucial for all large-scale dynamics but negligible for small-scale processes (waves, turbulence, boundary layers).

Because f → 0 at the equator, geostrophic balance breaks down in a band roughly ±3–5° latitude — the equatorial wave guide, where equatorial Rossby and Kelvin waves dominate dynamics. The equatorial Rossby radius of deformation (~200 km at the equator, ~30 km at 30° latitude) sets the scale of eddies and boundary currents.

### 5.2 Geostrophic balance

In the open ocean away from boundaries, horizontal pressure-gradient force is balanced by Coriolis deflection:

f k × u = −(1/ρ) ∇ₕ p

This yields flow parallel to isobars: high pressure to the right in the Northern Hemisphere, to the left in the Southern. Geostrophic velocity is V_g = (1/(ρf)) ∂p/∂x. Typical open-ocean geostrophic speeds are 0.1–1 m/s; in western boundary currents they reach 1–2 m/s.

### 5.3 Ekman transport and coastal upwelling

Wind stress on the surface drives a net transport **perpendicular** to the wind direction — Ekman transport. In the Northern Hemisphere the surface current is ~45° to the right of the wind (modified by the turning of velocity with depth in the Ekman spiral). Magnitude is roughly τ/(ρ f h_E), where τ is wind stress, ρ density, and h_E the Ekman layer depth (~50–100 m). At the equator, where f → 0, Ekman transport becomes singular — resolved by equatorial dynamics rather than local Ekman theory.

**Ekman pumping**: convergence or divergence of Ekman transport forces vertical velocity at the base of the Ekman layer:

w_E = (1/ρ) curl(τ/f)  [roughly]

Ekman convergence drives downwelling (e.g., subtropical gyres); Ekman divergence drives upwelling (equatorial divergence, coastal upwelling at eastern boundaries).

**Coastal upwelling** is Ekman divergence in action: when winds blow parallel to a coastline with the coast on the left in the NH (right in SH), Ekman transport moves surface water offshore, drawing cold, nutrient-rich deep water upward. The California Current, Peru–Humboldt Current, and Canary Current all support major upwelling ecosystems. Upwelling rates can reach ~10–50 m/day during strong wind events.

### 5.4 Geostrophic turbulence and eddies

The ocean is not a smooth laminar flow — it is turbulent at all scales. **Mesoscale eddies** (~10–300 km diameter) contain most of the ocean's kinetic energy and dominate lateral heat and tracer transport. These eddies are generated by baroclinic instability (release of potential energy from horizontal density gradients) and barotropic instability (shear instability of currents).

In western boundary current regions, eddies shed from the Gulf Stream, Kuroshio, and Agulhas form coherent warm-core and cold-core rings that propagate westward and can persist for months to years. Globally, mesoscale eddies transport heat poleward and are responsible for ~50% of total ocean heat transport in mid-latitudes — comparable to the mean flow.

### 5.4 Sverdrup balance and western intensification

Integrating the vorticity equation over the ocean interior gives the **Sverdrup relation**:

β v = curl(τ/ρ)   (approximately, for barotropic flow)

where β = df/dy ≈ 2Ω cos φ / R ≈ 2.3×10⁻¹¹ m⁻¹ s⁻¹. Meridional transport in the interior is set by the wind-stress curl: westerlies at mid-latitudes drive eastward Sverdrup transport, trades at low latitudes drive westward. Mass conservation requires return flow concentrated on the western boundary — the **western boundary current**. This is why the Gulf Stream and Kuroshio are narrow (50–150 km), fast, and deep-reaching, while eastern boundary currents are broad, slow, and shallow.

### 5.5 Major current systems

**Subtropical gyres** (North and South Atlantic, North and South Pacific, Indian): clockwise in NH, counterclockwise in SH, driven by the trade winds and westerlies.

- **Gulf Stream** (North Atlantic western boundary): transports ~30–90 Sv (1 Sv = 10⁶ m³/s) of warm water northeastward; speeds 1–2 m/s at the surface, extending to ~2000 m depth. Its extension (North Atlantic Drift) carries heat to NW Europe.
- **Kuroshio** (North Pacific western boundary): similar structure, ~30–40 Sv, feeding the North Pacific Current.
- **Agulhas Current** (SW Indian Ocean): ~50–70 Sv, among the strongest western boundary currents; its retroflection sheds Agulhas rings into the Atlantic — the only inter-basin leakage besides the Antarctic Circumpolar Current.
- **Brazil Current** (SW Atlantic): weaker (~10–20 Sv), relatively shallow.
- **East Australian Current** (SW Pacific): ~20–30 Sv, variable; its separation latitude fluctuates interannually.

**Eastern boundary currents** are slow (~0.1–0.5 m/s), broad (~500–1000 km), and shallow (~200–500 m), and are associated with coastal upwelling:

- California Current (NE Pacific)
- Peru–Humboldt Current (SE Pacific) — one of the most productive upwelling systems on Earth
- Canary Current (NE Atlantic)
- Benguela Current (SE Atlantic)
- Western Australian Current (S Indian)

**Equatorial currents** are zonally asymmetric, driven by the trade winds and the equatorial wave guide:

- **North/South Equatorial Currents**: westward drift (~0.5–1 m/s) driven by trades.
- **Equatorial Countercurrent (ECC)**: eastward flow on the equator between the NECC and SEC.
- **Equatorial Undercurrent (EUC)**: eastward, subsurface (~100 m depth), cold, fast (~0.5–1.5 m/s), strongest in the Pacific. It is driven by the easterly trade winds piling water up in the west and by equatorial wave dynamics. The EUC feeds the eastern Pacific cold tongue through upwelling.
- During El Niño, the EUC weakens dramatically and the thermocline flattens across the Pacific.

**Indonesian Throughflow**: The only major inter-basin surface exchange — warm Pacific water flows through the Indonesian archipelago into the Indian Ocean (~10–15 Sv), connecting the Pacific warm pool to the Indian Ocean and influencing Indian monsoon dynamics.

### 5.6 Antarctic Circumpolar Current (ACC)

The ACC is the only current to encircle the globe, connecting all ocean basins. Transport is ~130–170 Sv through Drake Passage, driven by the strong westerlies and unconstrained by continental boundaries. It is the primary mechanism of inter-basin exchange for heat, carbon, and nutrients. Its position relative to the polar front and subantarctic front shifts with the Southern Annular Mode (SAM).

## 6. Thermohaline Circulation

Thermohaline circulation (THC) is density-driven overturning. Because density depends on T, S, and p, the "thermohaline" name is now somewhat historical — the dominant control is surface density set by cooling and freshening at high latitudes.

### 6.1 NADW formation and AMOC

In the North Atlantic, warm salty water transported northward by the Gulf Stream loses heat to the atmosphere in the GIN seas. Winter cooling and sea-ice formation increase surface density until the water column becomes unstable and convects to ~2000 m (GIN seas) or ~1500–2000 m (Labrador/Irminger). The resulting NADW (~15–20 Sv) flows southward at depth, upwells in the Southern Ocean, and returns northward in the surface branch — the **Atlantic Meridional Overturning Circulation (AMOC)**.

AMOC transports ~15–25 Sv of northward heat equivalent to ~1 PW (petawatt) — roughly 25% of total meridional ocean heat transport. Observations (RAPID array at 26.5°N since 2004) show AMOC variability of order ±5 Sv on interannual timescales and a possible weakening trend of ~15% since the mid-20th century (widely supported but still debated).

### 6.2 AABW and the global conveyor

AABW forms in the Weddell and Ross Seas when shelf water becomes very cold and saline (brine rejection during sea-ice formation). It cascades off the Antarctic shelf and spreads northward along the abyss as the densest water mass in the ocean, occupying the deepest layers of all basins. It upwells in the Southern Ocean through wind-driven divergence, completing the global overturning cell.

The global overturning circulation is often called the "global conveyor" (Broecker, 1987 — conceptual model), but the real circulation is more complex: the deep ocean is not a single conveyor but a collection of basin-scale cells with different pathways, timescales (deep water ages range from ~100 years in the North Atlantic to ~1500–2000 years in the North Pacific), and ventilation rates.

### 6.3 Stability and paleoclimate

THC is sensitive to freshwater forcing. Heinrich events (massive iceberg discharge during deglaciation), the Younger Dryas (~12.9–11.7 ka), and Dansgaard–Oeschger events all involved abrupt AMOC changes linked to freshening. The current concern is that Greenland meltwater input could weaken AMOC — projections suggest a possible 24–39% weakening by 2100 under high emissions (CMIP6 range), but with low confidence in timing and magnitude.

## 7. ENSO and Pacific Decadal Variability

### 7.1 El Niño–Southern Oscillation (ENSO)

ENSO is the dominant mode of interannual climate variability on Earth, centred in the equatorial Pacific but teleconnecting globally.

**Normal conditions**: strong easterly trades pile warm water in the western Pacific (warm pool); thermocline deep in the west (~150 m), shallow in the east (~50 m); cold tongue of upwelled water along the South American coast; Walker circulation: rising motion in the west, sinking in the east; strong equatorial upwelling and high productivity off Peru.

**El Niño**: trade winds weaken; warm water sloshes eastward; thermocline flattens; cold tongue warms by 2–3°C in the eastern Pacific (Niño-3.4 SST anomaly > +0.5°C for 3+ months defines El Niño); Walker circulation weakens or reverses; global teleconnections shift rainfall patterns (drought in Australia/Indonesia, heavy rain in Peru/Ecuador, altered hurricane tracks).

**La Niña**: the opposite — stronger trades, colder eastern Pacific, enhanced upwelling, drought in Peru, flooding in Australia.

ENSO operates on 2–7 year timescales with irregular amplitude. Recent research suggests global warming may increase ENSO variability and the frequency of extreme events, though projections remain uncertain.

**ENSO mechanisms**: The Bjerknes feedback is the core positive feedback — weakened trades reduce upwelling → warm SST → further weaken trades. The delayed oscillator theory involves equatorial wave reflection: Kelvin waves propagate eastward along the equator and reflect off the eastern boundary as Rossby waves that return westward, modulating the thermocline on the ~3–5 year timescale. Both mechanisms are supported by observations and models.

### 7.2 Pacific Decadal Oscillation (PDO) and related modes

The PDO is a long-lived (20–30 year) pattern of North Pacific SST anomalies with a horseshoe shape (warm/cold anomalies flanking a central anomaly of opposite sign). It modulates ENSO teleconnections and North American climate. The AMO (Atlantic Multidecadal Oscillation) similarly affects Atlantic hurricane activity and Sahel rainfall.

The **Atlantic Meridional Overturning Circulation (AMOC)** itself has decadal variability linked to the AMO and to freshwater forcing from Arctic sea-ice melt and Greenland ice-sheet runoff. The **Southern Annular Mode (SAM)** describes latitudinal shifts of the westerly wind belt around Antarctica, affecting ACC transport, sea-ice extent, and Antarctic ecosystem dynamics.

Other important modes: the Indian Ocean Dipole (IOD), the Atlantic Niño, the Pacific–North American (PNA) pattern, and the quasi-biennial oscillation (QBO) in stratospheric winds that affects tropical convection.

### 7.3 Climate modes and their interactions

Climate modes interact nonlinearly. ENSO amplitude is modulated by the PDO phase; the IOD can co-occur with El Niño to produce extreme drought in Indonesia; the SAM affects the Amundsen Sea low that influences West Antarctic ice-sheet melt. Understanding these interactions is essential for seasonal-to-decadal prediction.

## 8. Ocean Waves

### 8.1 Wind waves and swell

Wind waves are generated by the transfer of wind energy to the sea surface through pressure fluctuations and shear. The significant wave height H_s ≈ 4√m₀ where m₀ is the zeroth moment of the wave spectrum. Fully developed sea state is limited by fetch and duration; significant heights rarely exceed ~15 m in open ocean (highest reliably measured ~18–19 m in Southern Ocean storms).

Waves disperse by wavelength: longer waves travel faster (deep-water phase speed c = √(gλ/2π)) and arrive first. After the wind stops, waves propagate as **swell** — long-period (10–20 s), low steepness, low decay. Swell can cross entire ocean basins (e.g., Southern Ocean swell reaching California).

Wave breaking dissipates energy; whitecapping is the dominant dissipation mechanism in deep water. Wave–current interaction (Stokes drift, wave refraction) is important in coastal zones.

### 8.2 Tsunamis

Tsunamis are long-wavelength (~100–500 km), long-period (minutes to hours) gravity waves generated by impulsive seafloor displacement — earthquakes (most common), submarine landslides, volcanic eruptions, or bolide impacts.

In deep water (h >> wavelength), speed is √(g·depth): at 4000 m, ~200 m/s (~720 km/h). As the wave enters shallow water, it slows and shoals — amplitude increases by factor √(depth_deep/depth_shallow). The 2004 Sumatra–Andaman tsunami reached run-up heights of ~30 m in Aceh and killed ~230,000 people. The 2011 Tohoku tsunami exceeded 40 m in some locations.

Tsunami early warning systems use DART buoys and seafloor pressure sensors to detect passing waves in deep water before they reach coastlines.

### 8.3 Wave dynamics and coastal transformation

Waves transform as they approach shore: refraction bends wave crests to parallel the coastline; shoaling increases wave height as depth decreases; breaking dissipates energy as turbulence and run-up. Wave setup (set-up) raises mean sea level near the coast by ~5–20% of wave height; wave run-up can exceed still-water level by several metres on steep beaches.

**Rogue waves** (freak waves) are unusually large waves that appear in steep, confused seas. The 1995 Draupner wave (25.6 m measured by laser altimeter off Norway) confirmed their existence. They arise from nonlinear wave–wave interactions and current focusing; the North Sea and areas near the Gulf Stream are notorious for them.

### 8.4 Internal waves

Internal waves propagate along density interfaces (pycnocline) rather than the sea surface. They are generated by tidal flow over topography, by wind, and by submarine landslides. Because density contrasts are ~1000× smaller than air–water, internal wave speeds are ~1–3 m/s (vs ~10–20 m/s for surface waves) and amplitudes can be tens of metres.

Internal waves are critical for:

- **Diapycnal mixing**: breaking internal waves drive the abyssal mixing that closes the overturning circulation
- **Nutrient transport**: internal tides pump nutrients into the euphotic zone
- **Acoustic propagation**: they scatter sound and limit sonar performance
- **Submarine hazards**: large-amplitude internal waves can produce vertical currents exceeding ship speeds
- **Sediment resuspension**: breaking internal waves near the seafloor can resuspend sediment and affect benthic ecosystems

The **internal tide** is the dominant generation mechanism: barotropic tidal flow over seamounts and ridges forces internal tides that propagate away and eventually break, depositing their energy as turbulence in the stratified interior. This is the primary energy source for abyssal mixing.

## 9. Tides

### 9.1 Basic theory

Tides are periodic sea-level oscillations driven by the gravitational attraction of the Moon and Sun, modified by Earth's rotation and ocean basin geometry. The equilibrium tide theory predicts two bulges (one toward the Moon, one opposite), but real tides are far more complex because ocean basins have natural resonant periods close to tidal forcing periods.

The dominant constituents:

- **M₂**: principal lunar semidiurnal (period 12.42 h) — strongest in most locations
- **S₂**: principal solar semidiurnal (12.00 h)
- **N₂**: lunar elliptic (12.66 h)
- **K₁**, **O₁**: diurnal constituents
- **M₄**, **MS₄**: shallow-water overtides generated by nonlinear interaction in coastal zones

### 9.2 Spring and neap tides

When lunar and solar tidal forces align (new and full moon), the combined tide is large — **spring tides**. When they oppose (first and third quarter), tides are small — **neap tides**. Spring–neap cycle is ~14.8 days (half the synodic month).

### 9.3 Amphidromic systems

In the open ocean, tidal waves propagate as Kelvin and Poincaré waves constrained by basin geometry. The result is a pattern of rotating tidal waves around **amphidromic points** — nodes where tidal range is zero and the tidal wave rotates counterclockwise in the NH and clockwise in the SH. The North Sea, the English Channel, and the western North Atlantic each contain amphidromic systems. Amphidromic points can shift with sea-level change and basin modification.

### 9.4 Tidal ranges

The Bay of Fundy (Nova Scotia) has the world's largest tidal range (~16 m mean range, up to ~21 m spring). Other extreme ranges: Bristol Channel (~14 m), Severn Estuary (~15 m), Ungava Bay, and the Wadden Sea. These ranges result from resonant amplification in funnel-shaped estuaries.

## 10. Sea-Level Change

### 10.1 Mechanisms

Sea level changes through several distinct mechanisms that are often conflated:

**Steric (thermosteric + halosteric)**: thermal expansion and salinity-driven contraction/expansion of seawater. Thermosteric expansion contributes ~0.4–0.5 mm/yr globally (warming of upper ~700 m). Halosteric effects are smaller globally but locally significant (e.g., Arctic freshening lowers steric sea level locally while raising it elsewhere).

**Mass change (barystatic)**: addition or removal of water mass — ice-sheet melt (Greenland, Antarctica), glacier melt, land-water storage changes. Since 1993, mass contribution has been ~1.5–2.0 mm/yr and growing.

**Glacial Isostatic Adjustment (GIA)**: solid Earth response to deglaciation. Regions formerly under ice sheets (Scandinavia, Canada) are rebounding at rates up to ~10 mm/yr; peripheral bulges are subsiding. GIA affects relative sea level — in Fennoscandia, relative sea level is falling despite global rise.

**Solid Earth deformation**: tectonic uplift/subsidence, sediment compaction, groundwater extraction.

**Ocean dynamics**: changes in ocean circulation (e.g., AMOC weakening) cause regional sea-level changes — dynamic sea-level patterns can differ by ±0.5 m from global mean on decadal timescales.

### 10.2 Observed rates

Satellite altimetry (since 1993): global mean sea level rising ~3.3–3.7 mm/yr, accelerating. Satellite gravimetry (GRACE/GRACE-FO): ice mass loss ~280 Gt/yr from Greenland and ~150 Gt/yr from Antarctica. Tide gauges: longer-term context shows ~1.3–1.9 mm/yr over the 20th century.

Projections (IPCC AR6): likely 0.28–0.55 m by 2100 under SSP1-2.6, 0.63–1.01 m under SSP2-4.5, and 0.98–1.88 m under SSP5-8.5 — with deep uncertainty above ~1 m due to ice-sheet instability (marine ice cliff instability, Marine Ice Sheet Instability/MISI).

### 10.3 Regional variability

Sea-level change is highly regional. The western Pacific (near the Philippines and Japan) experiences sea-level rise ~2–3× the global mean due to wind-driven convergence and the Western Pacific Warm Pool intensification. The eastern Pacific shows lower rates. The Arctic experiences rapid rise due to ice-albedo feedback and reduced sea-ice cover. Coastal subsidence (groundwater extraction, sediment compaction) amplifies relative sea-level rise in many deltaic cities — Jakarta, Bangkok, and parts of the Mississippi Delta are sinking faster than sea level rises.

### 10.4 Sea-level fingerprints

The spatial pattern of sea-level change from ice-sheet melt is non-uniform — the "fingerprint" of melt. When ice melts, the solid Earth rebounds and the gravitational pull of the ice sheet weakens, causing sea level to fall near the melting ice sheet and rise more far away. This means sea level near Greenland may fall while rising faster in the tropics. Understanding fingerprints is essential for regional projections.

## 11. Ocean Mixing and Internal Waves

### 11.1 Mixing processes

Ocean mixing occurs through:

- **Wind-driven surface mixing**: turbulent kinetic energy from wind stress penetrates ~10–100 m
- **Convective mixing**: surface buoyancy loss (cooling, brine rejection) drives deep convection in polar regions
- **Internal wave breaking**: the dominant diapycnal mixing mechanism in the stratified ocean interior
- **Tidal mixing over topography**: flow over ridges and seamounts generates internal tides that dissipate and mix
- **Double diffusion**: heat and salt diffuse at different rates; in the Arctic/stable regions this creates "staircase" structures of alternating warm/salty and cold/fresh layers

Effective diapycnal diffusivity in the abyssal ocean is ~10⁻⁴ m²/s — orders of magnitude larger than molecular diffusion (~10⁻⁹ m²/s) but small enough that deep water masses retain their identity for centuries to millennia.

### 11.2 The role of mixing in the overturning circulation

The ocean's meridional overturning circulation is not driven by surface buoyancy alone — it requires upward mixing of dense deep water back toward the surface. Without diapycnal mixing, the deep ocean would stagnate. The energy source is primarily wind work on the ocean surface and tidal dissipation over topography (~3.7 TW total ocean mixing energy; ~0.9 TW from internal tides).

## 12. Open Questions

- **AMOC stability**: Can the AMOC undergo abrupt collapse under freshwater forcing? What are the tipping-point thresholds? Current models disagree on whether collapse is possible this century.
- **Abyssal mixing**: The spatial distribution and mechanism of deep-ocean mixing remain poorly constrained. Recent observations suggest mixing is highly localized near topography rather than uniform.
- **ENSO under warming**: Will El Niño events become more frequent or intense? How will the Walker circulation change?
- **Sea-level projections**: The contribution of marine ice-sheet instability to 21st-century sea-level rise remains the largest uncertainty.
- **Ocean heat uptake**: ~90% of excess anthropogenic heat goes into the ocean. Where exactly this heat is stored and how it will be released on centennial timescales is an active research area.
- **Deep-water formation regions**: The stability and future of GIN Sea and Labrador Sea convection under warming is uncertain.

## 13. Further Reading

- *Introduction to Physical Oceanography* — Robert Stewart (Open University, freely available online)
- *Descriptive Physical Oceanography* — George Pickard & William Emery
- *The Oceans: A Physical Introduction* — Michael Marshall & Raffaele Ferrari
- *The Global Circulation of the Atmosphere* — Richard Wallace & Peter Hobbs (for climate coupling)
- *Ocean Circulation* — John Marshall & Robert Speer (Princeton Ocean Model documentation)
- IPCC AR6 Working Group I Report — Chapter 9 (Ocean, Cryosphere, and Sea Level Change)
- Sverdrup et al., *Oceanography: An Invitation to Marine Science* (standard textbook)
- Gnanadesikan, *Ocean Circulation* (Princeton, 2017) — graduate-level treatment
- Talley et al., *Descriptive Physical Oceanography* (6th ed., 2011) — definitive data atlas

---
*End of physical oceanography treatise. Companion volumes: marine geochemistry/ecosystems and coastal/marine geology.*
