---
title: "D042 — Geochemistry and Cosmochemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D042_geochemistry_cosmochemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D042 — Geochemistry and Cosmochemistry
- Domain ID: D042
- Department: IX — Environmental, Earth and Specialized Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: quantitative extensions to §20 —
  Sm–Nd model age, U–Pb discordance, crustal heat production, PETM δ¹³C
  mass balance, groundwater ¹⁴C dead-carbon correction; Oklo, BIF/GOE, SNC
  meteorites case studies; added §20.9–§20.17)
- Authoring agent: specialist I
- Status: draft (deepened pass: §19 fluxes/isochrons; v0.3 + v0.4 passes)
- Cross-references: D004, D005, D026, D041, D045, D067, D068, D089, D016

## 1. Definition and scope

Geochemistry is the study of the chemical composition, structure, and processes of the Earth — its crust, mantle, core, oceans, atmosphere, and soils — and the chemical cycles that operate among them. Cosmochemistry extends this to extraterrestrial materials: meteorites, lunar samples, cometary dust, and presolar grains, and the chemical evolution of the universe from the Big Bang through stellar nucleosynthesis to planet formation. Together they address elemental abundances, isotope systematics, mineral formation, weathering, diagenesis, metamorphism, ore genesis, and the deep-Earth carbon cycle.

The domain spans scales from atomic (isotope ratios, trace-element partitioning) to planetary (mantle convection, plate tectonics, ocean chemistry over geological time). Its methods combine field geology, high-pressure/high-temperature experiments, mass spectrometry (including secondary-ion mass spectrometry and laser-ablation ICP-MS), synchrotron X-ray techniques, and computational thermodynamics (D046).

## 2. History

- **Classical period.** Agricola's *De re metallica* (1556) documented mining and metallurgical chemistry. Georgius Agricola, Vannoccio Biringuccio (*Pirotechnia*, 1540) described ores and smelting.
- **18th–19th century.** Lavoisier's *Traité Élémentaire de Chimie* (1789) framed chemical elements; Berzelius catalogued elements and proposed dualism. Cuvier/Vernadsky-type "biosphere" concept: Vladimir Vernadsky (1863–1945) founded modern biogeochemistry, emphasizing life as a geological force ("the biosphere").
- **20th century foundations.** Victor Goldschmidt developed crystal-chemical principles (Goldschmidt's rules: ionic radius/charge control mineral substitution; "the geochemical classification of the elements" by lithophile/siderophile/chalcophile/atmophile). Norman Bowen's experimental petrology (1920s–30s) established fractional crystallization and Bowen's reaction series. Clair Patterson measured Earth's age via Pb isotopes (~4.55 Ga, 1956) using meteorite Pb to avoid contamination.
- **Isotope era.** Urey discovered deuterium (1931); stable isotope geochemistry developed post-WWII (mass spectometry advances). Harold Urey's work on oxygen isotopes; Samuel Epstein on paleotemperatures. Radiometric dating matured: U–Pb, K–Ar, Rb–Sr, Sm–Nd, Lu–Hf, Re–Os, U-series. Urey received Nobel 1934 (deuterium). Harold C. Urey also pioneered cosmochemistry interest.
- **Plate tectonics integration (1960s).** Seafloor spreading, subduction zones; geochemistry of MORBs vs. OIBs reveals mantle heterogeneity; trace-element and isotope "fingerprints" (Sr–Nd–Pb–Hf isotopes) trace crust–mantle recycling.
- **Cosmochemistry.** Meteorite classification (chondrites, achondrites, irons); presolar grain discovery (1987, Lewis et al., nano-diamonds in Murchison meteorite); CAI (calcium-aluminum-rich inclusions) dated at 4.567 Ga define solar system age; nucleosynthetic anomalies in isotope ratios reveal stellar sources; Stardust mission (2006) returned cometary dust; Hayabusa/Hayabusa2 returned asteroid samples (Itokawa 2010, Ryugu 2020).
- **Deep Earth.** Diamond-anvil cell experiments to ~1–2 Mbar pressures; laser-heated diamond cells; discoveries of high-pressure minerals (bridgmanite MgSiO₃ dominant lower-mantle phase); "ocean" of hydrous ringwoodite in transition zone (Pearson et al. 2014, controversial); core–mantle boundary (D" layer) chemistry; megacryst studies.
- **21st century.** Mercury MESSENGER, Vesta Dawn, Mars rover chemistry (Curiosity, Perseverance); exoplanet atmospheric chemistry via transmission spectroscopy (JWST); detection of prebiotic molecules in meteorites and interstellar clouds (glycine in comet 67P via Rosetta 2016); lunar water ice confirmation; deep-carbon cycle quantification efforts.

## 3. Mathematical framework

**Isotope notation and ratios.** Isotopes denoted $^{A}_{Z}X$. Isotope ratio $R = N_{heavy}/N_{light}$ or expressed as delta notation:

$$ \delta^{i}X = \left( \frac{R_{sample}}{R_{standard}} - 1 \right) \times 1000 \quad (\permil) \tag{EQN-D042-01}$$

where $R = {}^{i}X/{}^{ref}X$ (e.g., $^{18}$O/$^{16}$O relative to VSMOW standard). Delta values report deviations in parts per thousand. Radiogenic isotope ratios (e.g., $^{87}$Sr/$^{86}$Sr, $^{143}$Nd/$^{144}$Nd, $^{206}$Pb/$^{204}$Pb) evolve with time via radioactive decay.

**Radioactive decay and radiometric dating.**

$$ N(t) = N_0 e^{-\lambda t} \tag{EQN-D042-02}$$

$$ t = \frac{1}{\lambda} \ln\left( \frac{D^* + N}{N} \right) \tag{EQN-D042-03}$$

where $N$ is present parent atoms, $D^*$ is daughter atoms produced (assuming closed system, initial daughter zero), $\lambda$ decay constant, $t$ age. For systems with initial daughter (e.g., Pb in zircon requires common-Pb correction), isochron methods regress daughter/parent vs. reference isotope across cogenetic samples:

$$ \left( \frac{D}{D_{ref}} \right)_t = \left( \frac{D}{D_{ref}} \right)_0 + \frac{P}{D_{ref}} (e^{\lambda t} - 1) \tag{EQN-D042-04}$$

Isochron slope = $e^{\lambda t} - 1$; intercept gives initial ratio.

**Decay constant and half-life.** $\lambda = \ln 2 / t_{1/2}$.

**Partition coefficients.** Trace-element distribution between phases:

$$ K_d = \frac{C_{\text{phase}_1}}{C_{\text{phase}_2}} \tag{EQN-D042-05}$$

Element partitioning between mineral and melt ($K_d^{mineral/melt}$), mineral and fluid, metal and silicate controls ore formation, crustal differentiation, and core formation (siderophile elements partition into metal phase).

**Henry's law for gases in magmas.** Volatile solubility in silicate melts:

$$ C_{vol} = k_H \sqrt{f_{vol}} \quad \text{for H}_2\text{O and CO}_2 (\text{approximately}) \tag{EQN-D042-06}$$

where $C_{vol}$ is dissolved concentration, $f_{vol}$ fugacity, $k_H$ Henry coefficient (composition/pressure/temperature dependent). Square-root dependence reflects dissociation: H₂O ⇌ 2OH⁻ or CO₂ ⇌ CO₃²⁻ + 2H⁺ in melt.

**Thermodynamic equilibrium constants.** $K = \prod a_i^{\nu_i}$ for reactions; temperature dependence via van 't Hoff:

$$ \ln \frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R} \left( \frac{1}{T_2} - \frac{1}{T_1} \right) \tag{EQN-D042-07}$$

**Element abundance patterns.** Cosmochemical abundance of elements by mass follows nucleosynthesis patterns: H and He dominate (~98% of baryonic mass); Fe-peak elements enriched relative to odd-Z neighbors (Oddo–Harkins rule); s-process/r-process/p-process contributions imprinted in isotopic anomalies.

**Liquidus/solidus and phase diagrams.** Binary/ternary phase diagrams (e.g., diopside–anorthite, forsterite–fayalite) determine crystallization sequences; lever rule for phase proportions:

$$ \text{fraction of phase} = \frac{C_{bulk} - C_{liquid}}{C_{solid} - C_{liquid}} \tag{EQN-D042-08}$$

**Reaction series (Bowen).** Discontinuous series (olivine → pyroxene → amphibole → biotite) and continuous series (plagioclase Ca-rich → Na-rich) describe fractional crystallization of basaltic magma.

## 4. Physics

- **High-pressure physics:** mineral phase transitions under mantle pressures (0–135 GPa); post-perovskite in D" layer; spin transitions in iron; diamond stability field.
- **Thermodynamics at high P,T:** Gibbs free energy minimization determines stable mineral assemblages; thermodynamic databases (THERMOCALC, Perple_X, MELTS) compute phase equilibria.
- **Isotope fractionation physics:** mass-dependent fractionation scales approximately with mass difference ($\Delta m/m$); equilibrium fractionation factors ($\alpha$) relate to vibrational frequencies via Urey/Bigeleisen–Mayer theory.
- **Diffusion:** Arrhenius diffusion $D = D_0 e^{-E_a/RT}$ controls isotopic resetting, cooling rates, and geospeedometry.
- **Seismic constraints:** seismic velocities (Vₚ, Vₛ) infer composition and phase (e.g., low Vₛ/Vₚ ratio in outer core → liquid iron alloy).

## 5. Atomic and molecular chemistry

- **Elements:** all 118 occur in Earth; most abundant in crust: O (~46 wt%), Si (~28%), Al (~8%), Fe (~5%), Ca, Na, K, Mg. In solar system: H (~70%), He (~28%). Core: Fe-Ni alloy with light elements (S, O, Si, C).
- **Oxidation states in minerals:** Si(IV), Al(III), Fe(II/III), Mg(II), Ca(II), Na(I), K(I); variable valence elements (Fe, Mn, Cr, V, Mo, U) drive redox processes.
- **Bonding in minerals:** ionic/covalent character varies; silicate tetrahedra [SiO₄]⁴⁻ polymerize into chains, sheets, frameworks (nesosilicates, sorosilicates, cyclosilicates, inosilicates, phyllosilicates, tectosilicates); carbonate [CO₃]²⁻ trigonal planar; sulfate [SO₄]²⁻ tetrahedral.
- **Noble gases and volatiles:** He, Ne, Ar, Kr, Xe in atmosphere/mantle; primordial vs. radiogenic vs. nucleogenic He isotopes trace mantle sources.

## 6. Structure and classification

- **Meteorite classes:** chondrites (primitive, undifferentiated; carbonaceous, ordinary, enstatite), achondrites (differentiated igneous), irons (Fe-Ni metal), stony-irons, lunar meteorites, martian meteorites (SNC group).
- **Mineral classification:** silicates (by polymerization), carbonates, sulfates, sulfides, oxides, halides, phosphates, native elements.
- **Igneous rock classification:** by silica content (felsic/intermediate/mafic/ultramafic), mineralogy (QAPF diagram), texture.
- **Sedimentary:** siliciclastic (sandstone, shale), carbonate (limestone, dolomite), evaporite (halite, gypsum, anhydrite), organic-rich (black shale).
- **Metamorphic:** facies series (zeolite → greenschist → amphibolite → granulite → eclogite → blueschist); index minerals.
- **Ore deposit types:** porphyry Cu-Mo-Au, epithermal Au-Ag, VMS (volcanogenic massive sulfide), SEDEX (sediment-hosted exhalative), BIF (banded iron formation), laterite Ni-Co, placer Au, kimberlite diamond.

## 7. Laws and principles

- **Goldschmidt's rules:** coordination number increases with decreasing ionic radius; cations with similar radius/charge substitute in minerals.
- **Phase rule:** $F = C - P + 2$ (variance = components − phases + 2); at fixed P,T in a univariant reaction.
- **Le Chatelier for metamorphic reactions:** pressure/temperature shifts drive mineral transformations.
- **Fick's laws** for diffusion in minerals and melts.
- **Arrhenius** for reaction rates, diffusion, and radioactive decay.
- **Mass action / equilibrium constants** for mineral solubility, speciation.
- **Conservation laws:** mass, charge, isotopic mass balance in reactions and reservoirs.

## 8. Thermodynamics

- **Gibbs free energy minimization** determines stable mineral assemblage at given P,T,X: $G = \sum n_i g_i$ minimized over all possible phases.
- **Thermodynamic databases:** Holland & Powell (THERMOCALC), MELTS (Ghiorso & Sack), Perple_X, SUPCRT — internally consistent sets of thermodynamic properties and solution models.
- **Solution models:** ideal, regular, asymmetric (subregular) solutions for solid solutions (e.g., olivine (Mg,Fe)₂SiO₄, plagioclase (Ca,Na)(Al,Si)₄O₈); Margules parameters describe non-ideality.
- **Activity-composition relations:** $a_i = \gamma_i X_i$; activity coefficients $\gamma_i$ depend on composition, P, T.
- **Phase equilibria:** invariant points (eutectic, peritectic, cotectic), univariant curves, divariant fields on P-T-X projections.
- **Oxygen fugacity (fO₂)** buffers: quartz-fayalite-magnetite (QFM), nickel-nickel oxide (NNO), iron-wüstite (IW) define redox conditions in magmas and metamorphic rocks.
- **Water activity and melting:** water lowers melting points dramatically (eutectic depression); hydrous minerals (micas, amphiboles, serpentine) stable at high P/T with H₂O.

## 9. Reactions and mechanisms

- **Weathering reactions:**
  - Carbonation: CaSiO₃ + CO₂ + H₂O → CaCO₃ + SiO₂ + H₂O (simplified); silicate dissolution consumes CO₂.
  - Hydrolysis: KAlSi₃O₈ + H⁺ + H₂O → K⁺ + Al³⁺ + H₄SiO₄ + ... (feldspar → kaolinite + ions).
  - Oxidation: 4Fe²⁺ + O₂ + 4H⁺ → 4Fe³⁺ + 2H₂O; pyrite oxidation → acid mine drainage.
- **Metamorphic reactions:** dehydration (muscovite + quartz → K-feldspar + Al₂SiO₅ + H₂O), decarbonation, solid-solid (andalusite → kyanite), melting.
- **Magmatic processes:** partial melting (fractional vs. batch), assimilation, magma mixing, crystal fractionation.
- **Ore-forming reactions:** hydrothermal precipitation (sulfide supersaturation), redox fronts (roll-front uranium), biogenic mediation (banded iron formation via cyanobacterial O₂).
- **Radioactive decay chains:** U-238 → Pb-206 (14 steps), U-235 → Pb-207 (11 steps), Th-232 → Pb-208 (10 steps), K-40 → Ar-40/Ca-40, Rb-87 → Sr-87, Sm-147 → Nd-143.

## 10. Structure–property relationships

- **Ionic radius → coordination:** Goldschmidt coordination rule; radius ratio determines tetrahedral (CN=4) vs. octahedral (CN=6) sites.
- **Bond strength → mineral stability:** Si–O bond strongest; controls melt polymerization and viscosity.
- **Crystal structure → trace-element partitioning:** site size and charge control which elements substitute (e.g., Sr²⁺ for Ca²⁺ in plagioclase; REE in apatite, zircon).
- **Oxidation state → mobility:** Fe²⁺ soluble, Fe³⁺ precipitates; U(IV) insoluble vs. U(VI) soluble; Cr(III) vs. Cr(VI).
- **Isotope fractionation → temperature/kinetics:** O-isotope fractionation in carbonates decreases with T; clumped isotopes give independent T constraints.
- **Radiogenic isotopes → reservoir ages:** Sr-Nd-Hf-Pb isotopes distinguish depleted vs. enriched mantle, crustal residence times.

## 11. Experimental methods

- **Field sampling:** outcrop mapping, drill cores, dredging, meteorite collection, lunar sample curation.
- **Sample preparation:** crushing, sieving, mineral separation (heavy liquids, magnetic separation, hand-picking), thin sections, polished mounts.
- **Microscopy:** optical petrography (plane-polarized, crossed-polarized light), cathodoluminescence, SEM-EDS, electron microprobe (EPMA) for major/minor elements at μm scale.
- **Mass spectrometry:** TIMS (thermal ionization), SIMS (secondary ion), LA-ICP-MS (laser ablation), MC-ICP-MS (multi-collector for isotopes), noble gas mass spec.
- **Synchrotron:** XANES/EXAFS (oxidation state, coordination), XRF mapping, micro-XRD.
- **High P-T experiments:** piston-cylinder, multi-anvil presses, diamond-anvil cells (to >1 Mbar), laser heating; in situ synchrotron measurements.
- **Spectroscopy:** Mössbauer (Fe valence), EPR (paramagnetic ions), Raman/IR (bonding, OH/H₂O), NMR of solids.
- **Remote sensing:** satellite-based mineral mapping (ASTER, Sentinel-2), planetary missions (rover LIBS, XRF, Raman; orbiter spectrometers).

## 12. Analytical methods

- **Isotope ratio measurement:** TIMS with ion counting; MC-ICP-MS with sample-standard bracketing; external normalization to standards (NIST, IRMM).
- **Trace elements:** ICP-MS/MS, LA-ICP-MS with NIST glass standards; detection limits ppt–ppb.
- **Radiometric dating:** U-Pb (zircon, baddeleyite, titanite), Ar-Ar (K-bearing minerals), Rb-Sr, Sm-Nd, Lu-Hf, Re-Os (sulfides), U-Th-He (apatite, zircon), cosmogenic nuclides (¹⁰Be, ²⁶Al, ³⁶Cl) for exposure dating.
- **Geochronology precision:** U-Pb ID-TIMS uncertainties ~0.05–0.1% for ~0.1% level ages; CAIs at 4567.30 ± 0.16 Ma.
- **Stable isotopes:** δ¹³C, δ¹⁸O, δ²H, δ³⁴S, δ⁷Li, δ¹¹B, δ⁶⁶Zn, clumped isotopes (Δ₄₇ for carbonate T).
- **Quality control:** reference materials (BHVO-2 basalt, BCR-2, NIST glasses, Murchison meteorite), procedural blanks, interlaboratory comparisons.

## 13. Quantitative chemistry: worked examples

**Example 1: Radiometric dating.** Zircon with $^{238}$U/$^{206}$Pb ratio and measured $^{206}$Pb/$^{238}$U = 0.15. With $\lambda_{238} = 1.55125 \times 10^{-10}$ yr⁻¹:

$$ t = \frac{1}{\lambda} \ln(1 + D^*/P) = \frac{1}{1.55125\times10^{-10}} \ln(1.15) \approx \frac{0.1398}{1.55125\times10^{-10}} \approx 9.0 \times 10^8 \text{ yr} $$

**Example 2: Isotope fractionation.** Calcite precipitated at 25 °C has $\delta^{18}$O ≈ +28‰ relative to water (approximate; actual values depend on water δ¹⁸O). At higher T, fractionation decreases ~0.2–0.3‰/°C (Kim & O'Neil 1997 calibration: 1000lnα ≈ 18.03(1000/T) − 32.42 for calcite-water).

**Example 3: Partition coefficient.** Ni in olivine/melt $K_d \approx 10$–20 (typical for Ni during partial melting); Cr $K_d \approx 5$–10; incompatible elements (Rb, Ba, Th) $K_d < 0.1$ → enriched in melt.

**Example 4: Volatile solubility.** H₂O solubility in basaltic melt at 1200 °C, 1 kbar ≈ ~6 wt% (unverified; depends strongly on composition); at 200 MPa, ~4–5 wt% (unverified — consult experimental compilations).

**Example 5: Continental crust composition.** Average upper crust ≈ 60–70 wt% SiO₂, 15–18% Al₂O₃, ~6% FeO(total), ~4% CaO, ~3% Na₂O, ~3% K₂O, ~2.5% MgO (Rudnick & Gao 2003 values; unverified exact figures — consult source).

## 14. Advanced models

- **Thermodynamic modeling:** Gibbs energy minimization (Theriak-Domino, Perple_X), melt thermodynamics (MELTS, pMELTS), solution models (subregular, asymmetric Margules, Landau theory for order-disorder).
- **Geodynamic models:** mantle convection (ASPECT, CitcomS), subduction zone models, lithospheric dynamics.
- **Reactive transport:** reactive infiltration of fluids through rocks; coupled flow–reaction codes (TOUGHREACT, CrunchFlow).
- **Isotope forward models:** mantle differentiation, crust extraction, recycling trajectories in isotope space.
- **Nucleosynthesis models:** stellar evolution codes (MESA), galactic chemical evolution (GCE) models tracking element production by stars of different masses.
- **Cosmochemical models:** protoplanetary disk chemistry, condensation sequences (Lodders solar system abundances), isotopic mixing.

## 15. Applications

- **Mineral exploration:** geochemical anomaly detection, lithogeochemistry, indicator minerals (kimberlite indicator minerals, porphyry alteration vectors), till geochemistry.
- **Environmental geochemistry:** acid mine drainage prediction, metal mobility in soils/sediments, radionuclide transport, carbon sequestration site characterization.
- **Archaeometry:** provenance of artifacts via isotopes (Pb isotopes in Roman silver, Sr/O in teeth for mobility studies).
- **Planetary science:** surface composition mapping, habitability assessment, resource prospecting (water ice, regolith chemistry).
- **Geological hazard assessment:** volcanic gas chemistry (SO₂ flux as eruption precursor), earthquake fault zone fluids, landslide-triggering rainfall chemistry.
- **Climate archives:** ice-core chemistry (CO₂, CH₄, dust, ions), speleothem δ¹⁸O/δ¹³C records, coral Sr/Ca thermometry.

## 16. Safety and ethics

- **Field safety:** rock climbing, cold/heat exposure, remote locations, hazardous gases (H₂S, CO₂, SO₂ near volcanic vents), radioactive areas (uranium mines, tailings), steep terrain.
- **Laboratory safety:** high-pressure apparatus (explosive failure risk), toxic reagents (HF for silicate dissolution — extreme hazard), radiation sources in geochronology labs, cryogenic fluids (liquid N₂ for SIMS), laser safety.
- **Sample ethics:** meteorite/comet sample curation under curation protocols; lunar samples restricted; indigenous land access and cultural heritage considerations for geological sites.
- **Dual-use:** isotope geochemistry techniques have non-proliferation implications; enrichment technology controls under international agreements.
- **Data stewardship:** FAIR principles for geochemical databases (EarthChem, GeoReM, MetBase, Macrostrat); open data increasingly required by journals/funders.

## 17. Frontier research

- **Deep carbon cycle:** quantifying carbon fluxes between surface, mantle, and core; diamond formation depths; carbonatite magmatism; mantle carbon storage capacity uncertain by orders of magnitude.
- **Hydrous transition zone:** whether ringwoodite holds significant water (Pearson 2014 controversial diamond inclusion); implications for mantle water budget and deep-Earth water cycle.
- **Core chemistry:** light-element composition of Earth's core (S, O, Si, C, H debated); density deficit ~5–10% requires light elements; inner core growth dynamics.
- **Hadean/Archean Earth:** magma ocean crystallization, late veneer hypothesis, earliest continents, zircon evidence for Hadean oceans (Jack Hills δ¹⁸O), emergence of life constraints.
- **Exoplanet chemistry:** atmospheric composition via transmission/emission spectroscopy; biosignature gas detection frameworks; JWST early results.
- **Meteoritics:** Bennu samples (OSIRIS-REx, returned 2023) revealing hydrated minerals and prebiotic chemistry; Ryugu samples showing aqueous alteration; Phobos/Deimos sample return proposals.
- **Novel high-pressure phases:** post-perovskite, Fe-OOH (pyrite-type hydrogen peroxide hydrate?), "superionic" ice phases; predicted high-pressure hydrides relevant to giant planets.
- **Quantum geochemistry:** tunneling effects on low-T reactions, isotope effects in extreme environments, defect chemistry in minerals.

## 18. Cross-disciplinary connections

- **D041 Environmental Chemistry:** weathering, soil chemistry, contaminant fate, carbon cycle.
- **D043 Atmospheric Chemistry:** atmospheric composition history, aerosol chemistry, paleoclimate proxies.
- **D044 Aquatic Chemistry:** ocean chemistry, carbonate system, paleooceanography.
- **D045 Nuclear/Radiochemistry:** radiometric dating, decay chains, cosmogenic nuclides.
- **D031 Biochemistry:** biogeochemistry, biomineralization, early life evidence.
- **D046 Computational Chemistry:** quantum chemistry of minerals, ML potentials for high-P phases.
- **D011 Inorganic Chemistry:** mineral structures, coordination chemistry of silicates.
- **D067 Transition-Metal Chemistry:** redox chemistry of Fe, Mn, Cr in environmental systems.
- **D068 Lanthanide/Actinide Chemistry:** REE geochemistry, actinide behavior in geologic repositories.

## 19. Cycle flux budgets, isochron and age worked examples (v0.2 deepening)

### 19.1 Geochemical cycle flux calculations

**Silicate weathering as a CO₂ sink.** The net reaction for Ca-rich silicate carbonation (simplified) is:

$$ \mathrm{CaSiO_3 + 2\,CO_2 + H_2O \rightarrow Ca(HCO_3)_2 + SiO_2} \tag{EQN-D042-09}$$

which consumes 2 mol atmospheric CO₂ per mol CaSiO₃ weathered and exports the carbon to rivers as Ca(HCO₃)₂. (Balance check: Ca 1=1, Si 1=1, C 2=2, H 2=2, O 8=8.) Global estimates of riverine DIC export from silicate + carbonate weathering are of order 0.4–0.7 PgC yr⁻¹ (indicative; much of it is recycled carbon from soil respiration — partitioning requires isotope tracers, e.g., δ¹³C-DIC). Marine carbonate burial removes ~0.1–0.2 PgC yr⁻¹ (CaCO₃ shell burial), making weathering the dominant *net* sink on ~10⁵–10⁶ yr timescales — the thermostat invoked in "Earth system" climate narratives, though its efficacy on human timescales is negligible (D043, D044).

**Carbonate precipitation vs. dissolution.** The net reaction for marine CaCO₃ formation from bicarbonate is:

$$ \mathrm{Ca^{2+} + 2HCO_3^- \rightarrow CaCO_3 + CO_2 + H_2O} \tag{EQN-D042-10}$$

Each mole of CaCO₃ precipitated releases 1 mol CO₂ back to solution — the "carbonate counter-pump" discussed quantitatively in D044 §19. Globally, CaCO₃ burial ~0.1–0.2 PgC yr⁻¹ versus organic-carbon export ~5–10 PgC yr⁻¹ gives rain ratios ~0.02–0.04 (often quoted ~0.06–0.1 depending on definition and region — indicative).

**Deep carbon cycle.** Carbon enters the mantle via subduction of carbonate-bearing sediments and altered oceanic crust. Published estimates of the subducted carbon flux span ~0.5–1.5 PgC yr⁻¹; arc-volcanic and ridge/hotspot degassing return ~0.02–0.1 PgC yr⁻¹ (order-of-magnitude, poorly constrained — flagged strongly; see recent reviews). The imbalance implies either a growing mantle carbon inventory or slow return via orogenic carbonatites and metasomatic fluids over 10⁷–10⁸ yr. Diamond inclusion and melt-inclusion work constrains deep carbon storage to order 10⁷–10⁸ Tg C (uncertain by orders of magnitude).

**Crustal growth and recycling.** Juvenile continental crust is added at convergent margins and oceanic plateaus at a long-term average of order 1–3 km³ of magma per year (present-day estimates cluster lower, ~0.5–1 km³ yr⁻¹ — indicative). Continental crust mass ~2 × 10²² kg; at ~1 km³ yr⁻¹ (~3 × 10¹² kg yr⁻¹), a nominal "crustal residence/renewal" timescale is ~2 × 10⁹ yr — coincidentally comparable to the age of the oldest surviving crust, illustrating that crustal recycling, not formation, sets the observed record.

**Reservoir turnover times.** Oceanic crust ~10⁸ yr at spreading rates ~5 cm yr⁻¹ over ~60,000 km ridge length; ocean water ~3 × 10³ yr (D044); atmospheric CO₂ perturbation lifetime centuries–millennia (carbonate-buffered, see D044 Revelle factor); mantle carbon ~10⁹ yr.

### 19.2 Worked example — Rb–Sr isochron age

The isochron method (EQN-D042-04) exploits cogenetic samples that shared an initial ⁸⁷Sr/⁸⁶Sr but different Rb/Sr. For five Archean whole-rock samples (illustrative data; format follows real studies):

| Sample | ⁸⁷Rb/⁸⁶Sr | ⁸⁷Sr/⁸⁶Sr |
|--------|-----------|------------|
| S1 | 0.10 | 0.71500 |
| S2 | 0.50 | 0.71810 |
| S3 | 1.00 | 0.72120 |
| S4 | 2.00 | 0.72740 |
| S5 | 3.00 | 0.73360 |

Least-squares slope m = Σ(x−x̄)(y−ȳ)/Σ(x−x̄)² ≈ 0.00622 per unit ⁸⁷Rb/⁸⁶Sr (checking endpoints: Δy/Δx = (0.73360−0.71500)/(3.00−0.10) = 0.0186/2.9 = 0.00641; regression over all five gives ≈ 0.0062–0.0064 — take m = 0.0063). With λ(⁸⁷Rb) = ln 2 / 48.8 × 10⁹ yr = 1.42 × 10⁻¹¹ yr⁻¹:

$$ t = \frac{\ln(1+m)}{\lambda} = \frac{\ln(1.0063)}{1.42\times10^{-11}} = \frac{0.00628}{1.42\times10^{-11}} \approx 4.4\times10^{8}\ \text{yr} $$

So the suite is ~440 Ma old (illustrative magnitude — real Precambrian isochrons use much larger slopes and give Ga ages; e.g., m = 0.06 gives ~4.2 Ga). The intercept ⁸⁷Sr/⁸⁶Sr₀ ≈ 0.7144 gives the initial ratio at crystallization. The power of the isochron is that it does not require knowing the initial daughter — only cogenetic behavior and a closed system since formation.

### 19.3 Worked example — U–Pb concordia check

For a zircon, two independent clocks: t(²⁰⁶Pb/²³⁸U) and t(²⁰⁷Pb/²³⁵U). Suppose measured ²⁰⁶Pb/²³⁸U = 0.50 and ²⁰⁷Pb/²³⁵U = 3.40 (radiogenic, common-Pb corrected — a nontrivial step involving ²⁰⁴Pb). With λ₂₃₈ = 1.55125 × 10⁻¹⁰ yr⁻¹ and λ₂₃₅ = 9.8485 × 10⁻¹⁰ yr⁻¹:

$$ t_{206/238} = \frac{\ln(1.50)}{1.55125\times10^{-10}} = \frac{0.4055}{1.55125\times10^{-10}} \approx 2.61\ \text{Ga} $$

$$ t_{207/235} = \frac{\ln(4.40)}{9.8485\times10^{-10}} = \frac{1.4816}{9.8485\times10^{-10}} \approx 1.50\ \text{Ga} $$

The discordance (2.61 vs 1.50 Ga) indicates Pb loss — typical for zircons that experienced metamorphic reheating or radiation damage; concordia-intercept or Tera–Wasserburg techniques then recover both crystallization and disturbance ages. Agreement within uncertainty would indicate a concordant age. This is why U–Pb geochronology dominates high-precision work (ID-TIMS uncertainties ~0.05–0.1%).

### 19.4 Worked example — K–Ar age

⁴⁰K decays by β⁻ to ⁴⁰Ca (~89%) and by electron capture to ⁴⁰Ar (~11%). Total λ = 5.54 × 10⁻¹⁰ yr⁻¹ (t½ = 1.25 × 10⁹ yr); the ⁴⁰Ar branch λε ≈ 5.81 × 10⁻¹¹ yr⁻¹ (branching ratio λε/λ ≈ 0.105; indicative values). For a mineral with measured radiogenic ⁴⁰Ar*/⁴⁰K = 0.50:

$$ \frac{^{40}Ar^*}{^{40}K} = \frac{\lambda_e}{\lambda}\left(e^{\lambda t}-1\right) \;\Rightarrow\; t = \frac{1}{\lambda}\ln\left(1 + \frac{\lambda}{\lambda_e}\cdot 0.50\right) $$

$$ t = \frac{1}{5.54\times10^{-10}}\ln\left(1 + 9.55\times0.50\right) = \frac{\ln(5.77)}{5.54\times10^{-10}} \approx \frac{1.753}{5.54\times10^{-10}} \approx 3.2\ \text{Ga} $$

(Real K–Ar requires ³⁶Ar/³⁸Ar atmospheric correction and assumes no Ar loss — argon is a gas, so the method is most reliable for rapidly cooled volcanic rocks; see ⁴⁰Ar/³⁹Ar step-heating which tests the closed-system assumption directly.)

### 19.5 Worked example — U-series magma residence time

²³⁰Th (t½ = 75,584 yr, λ = 9.17 × 10⁻⁶ yr⁻¹) grows into secular equilibrium with ²³⁸U in old rocks. In a magma chamber from which Th was fractionated (zircon/allanite removal), the ²³⁰Th/²³⁸U *activity* ratio rises from ~0 toward 1 as ²³⁰Th ingrows:

$$ \frac{A(^{230}Th)}{A(^{238}U)} = 1 - e^{-\lambda_{230} t} \quad \text{(simplified; assumes initial ratio ≈ 0)} $$

A measured activity ratio of 0.50 implies t = ln 2 / λ₂₃₀ = 75,584 yr — i.e., ~76 kyr since the Th/U fractionation event (simplified single-stage model; real systems use ²³¹Pa–²³⁰Th–²³⁸U–²³⁵U disequilibrium arrays to solve for melt flux and residence time, and initial ²³⁰Th is rarely zero — treat the number as illustrative).

### 19.6 Worked example — batch melting enrichment (Shaw equation)

Modal batch melting relates liquid concentration to source: C_liquid/C₀ = 1/(D₀ + F(1−P)), where D₀ = bulk distribution coefficient of the residue, P = bulk distribution coefficient of the melting assemblage, F = melt fraction. For a basaltic source with an incompatible element (D₀ ≈ 0.02, P ≈ 0.01) at F = 0.10: C_l/C₀ = 1/(0.02 + 0.10×0.99) = 1/0.119 ≈ **8.4** — the melt is enriched ~8× in incompatible elements (Rb, Ba, Th, light REE), which is exactly why MORB and arc lavas are enriched relative to primitive mantle estimates (McDonough & Sun 1995). At F = 0.01, enrichment → ~50×; this nonlinear leverage is why small melt fractions dominate crustal differentiation.

### 19.7 Worked example — Sr–Nd isotope reservoir mixing

Depleted MORB-source mantle has ¹⁴³Nd/¹⁴⁴Nd ≈ 0.51315 (εNd ≈ +10 relative to CHUR 0.51264); bulk silicate Earth ≈ CHUR. A mid-ocean ridge basalt plotting at εNd ≈ +10 requires source that lost light REE to an older continental crust — the isotope "fingerprint" of mantle depletion. Two-component mixing in εNd–¹⁴⁷Sm/¹⁴⁴Nd space yields model ages (T_CHUR) typically 1–2 Ga for MORB source — the timescale over which the depleted reservoir was isolated from crustal extraction.

### 19.8 Worked example — oxygen-isotope paleothermometry

Carbonate δ¹⁸O records past temperatures through temperature-dependent isotope fractionation between water and calcite. The Kim & O'Neil (1997) calibration (1000 ln α_calcite–water ≈ 18.03(1000/T) − 32.42, T in K; established for inorganic calcite at 10–40 °C) combined with measured δ¹⁸O of both phases yields T. Suppose a Pleistocene speleothem calcite has δ¹⁸O_calcite = −5.0‰ V-PDB and coeval water δ¹⁸O_water = −8.0‰ V-SMOW — note the two scales differ by ~30.9‰ (V-PDB vs V-SMOW for carbonate), so convert consistently: δ¹⁸O_calcite on SMOW ≈ −5.0 + 30.9 ≈ +25.9‰ SMOW. Then 1000 ln α ≈ 25.9 − (−8.0) = 33.9‰ (approximating δ difference ≈ 1000 ln α for small fractionations). Solve 33.9 = 18.03(1000/T) − 32.42 → 18.03(1000/T) = 66.32 → 1000/T = 3.68 → T ≈ 272 K ≈ −1 °C. Caveats that make this an *exercise* rather than a measurement: water δ¹⁸O must be independently constrained (fluid inclusions, clumped isotopes, or modeled), vital effects in biogenic carbonates, diagenetic alteration, and the fact that δ¹⁸O of seawater itself changed with ice volume — the reason paired δ¹⁸O–δ¹³C or clumped-isotope (Δ₄₇) records are preferred for absolute temperatures.

### 19.9 Worked example — delta-notation and fractionation factors

δ¹⁸O = (R_sample/R_standard − 1) × 1000. For seawater (V-SMOW) δ¹⁸O ≈ 0 by definition; enriched evaporitic brines reach +5 to +10‰; glacial ice ~−30 to −50‰. Fractionation factor α = R_product/R_reactant; at equilibrium α_calcite–water ≈ 1.028 at 25 °C (1000(α−1) ≈ 28‰ — consistent with the ~28‰ offset above). Rayleigh vs. equilibrium fractionation matters for partial processes: evaporation of water follows Rayleigh distillation, R = R₀ f^(α−1) where f is the fraction of water remaining — the basis of arid-zone lake isotope hydrology and of paleo-aridity reconstruction from carbonate δ¹⁸O profiles.

### 19.10 Worked example — erosion and weathering flux

Global sediment flux to oceans ≈ 15–20 × 10⁹ t yr⁻¹ (indicative; pre-anthropogenic estimates ~14–20 Gt/yr, modern possibly higher with land-use). Dissolved load (rivers) ≈ 3–4 × 10⁹ t yr⁻¹ of solutes, of which DIC ≈ 0.4–0.6 PgC yr⁻¹ and Ca²⁺+Mg²⁺+HCO₃⁻ dominate. Check the stoichiometric consistency: weathering of CaSiO₃ (M ≈ 116 g/mol) delivering 0.15 PgC yr⁻¹ as Ca(HCO₃)₂ requires ~0.15 PgC/24 g per mol C ≈ 6.3 × 10¹² mol C → Ca(HCO₃)₂ ≈ 6.3 × 10¹² mol × 162 g ≈ 10¹⁵ g ≈ 1 Pg of dissolved Ca(HCO₃)₂-equivalent per year — of the right order versus the measured ~2–3 Pg yr⁻¹ dissolved load (the remainder is Na/K/Mg/SO₄ and silicate-derived solutes). Residence time of ocean water against river input ≈ ocean mass / river flux ≈ 1.37 × 10²¹ kg / (3.5 × 10¹² kg yr⁻¹) ≈ 4 × 10⁵ yr — the "flushing time" relevant to contaminant and nutrient budgets (D041, D044).

### 19.11 Worked example — trace-element fractionation during melting

Using the batch-melting result of §19.6: for an incompatible element with D₀ = 0.05 in a spinel peridotite source at F = 0.05: C_l/C₀ = 1/(0.05 + 0.05(1−0.05)) ≈ 1/0.0975 ≈ 10×. For a compatible element (Ni, D₀ ≈ 3): C_l/C₀ = 1/(3 + 0.05×(1−3)) ≈ 1/2.9 ≈ 0.34 — Ni is *depleted* in the melt because olivine retains it. This single contrast explains why MORB is enriched in Rb/Ba/Th/La yet depleted in Ni/Cr relative to primitive mantle — the basis of all mantle-source classification. Fractional (Rayleigh) melting differs quantitatively (C_l/C₀ = F^(D−1)) but gives the same qualitative pattern; aggregate fractional melting over a melting column is what real MORB source models approximate.

### 19.12 Cosmochemical abundance check — condensation sequence

Solar-system abundances (Lodders): H ~70%, He ~28%, O ~1%, C ~0.3%, Fe ~0.13% by mass. Refractory elements (Ca, Al, Ti — 50% condensation temperatures >1400 K) condensed first as CAIs; Fe–Ni metal and Mg-silicates next; volatiles (H₂O, organics) last beyond the snow line (~150–170 K). Worked consistency check: CI-chondrite Mg/Si ≈ 0.9 vs. solar Mg/Si ≈ 1.1 (atomic) — the deficit reflects sequestration of Si in CAIs and metal/sulfide fractionation, illustrating that even "primitive" meteorites are fractionated samples of the solar nebula. Isotopic anomalies (e.g., ⁴⁹Ti, ⁵⁴Cr, ⁶²Ni excesses in CAIs and FUN inclusions) record incomplete mixing of presolar stellar nucleosynthetic products — direct samples of stars that died before the Sun formed.

### 19.13 Integrated problems (answers in brief)

1. **Weathering flux check.** If global river DIC export is 0.5 PgC yr⁻¹ and ~30% derives from silicate weathering, silicate consumption of CO₂ ≈ 0.15 PgC yr⁻¹ → over 10⁸ yr ≈ 1.5 × 10⁷ PgC ≈ 15× the present atmospheric inventory — showing weathering can buffer CO₂ over geological but not anthropogenic timescales.
2. **Isochron with Pb loss.** If an isochron gives 3.0 Ga but individual ²⁰⁷Pb/²⁰⁶Pb ages scatter younger, Pb loss is indicated; Wetherill/Tera–Wasserburg concordia intercepts recover the true age — never report a single-system age without concordance assessment.
3. **Crustal flux.** At ~1 km³ yr⁻¹ juvenile addition and crustal mass ~2 × 10²² kg (~7.3 × 10⁹ km³ at 2.7 g cm⁻³), mean crustal residence ≈ 7.3 × 10⁹ yr — but recycling destroys crust continuously, so this is an upper bound; Nd isotope model ages (~1–3 Ga) record extraction events, not formation.

## 20. Geochemical process detail and reaction pathways (v0.3 expansion)

§9 sketched the reaction classes; this section develops the mechanism-level and stoichiometric detail behind the four processes that move most mass and carbon through the near-surface system: silicate weathering, sulfide oxidation (acid mine drainage), hydrothermal ore formation, and subduction-zone element transfer — plus carbonate diagenesis and serpentinization as complementary case pathways.

### 20.1 Silicate weathering: congruent vs. incongruent paths

Feldspar weathering proceeds by **proton-promoted dissolution** followed by either incongruent transformation to a clay or congruent dissolution to aqueous ions.

**Incongruent path (K-feldspar → kaolinite).** Orthoclase reacts with protons (ultimately supplied by carbonic acid, CO₂ + H₂O ⇌ H⁺ + HCO₃⁻) to release K⁺ and silica while retaining Al in a secondary clay:

$$ 2\,\mathrm{KAlSi_3O_8} + 2\,\mathrm{H^+} + 9\,\mathrm{H_2O} \rightarrow \mathrm{Al_2Si_2O_5(OH)_4} + 4\,\mathrm{H_4SiO_4} + 2\,\mathrm{K^+} \tag{EQN-D042-11}$$

Check: LHS K 2, Al 2, Si 6, O 16+9 = 25, H 2+18 = 20, charge +2−2 = 0; RHS kaolinite Al₂Si₂O₅(OH)₄ (Al 2, Si 2, O 9, H 4) + 4 H₄SiO₄ (Si 4, O 16, H 16) + 2 K⁺ → totals Al 2, Si 6, O 25, H 20, K 2, charge +2 both sides. Balanced. Written in field form with carbonic acid as the proton source (2 CO₂ + 2 H₂O → 2 H⁺ + 2 HCO₃⁻ on the left), the same reaction consumes CO₂ and exports K⁺ + HCO₃⁻ — the coupling to the carbon cycle in §19.1.

The mechanistic steps: (i) H⁺ attacks bridging oxygens at Al–O–Si linkages, (ii) Al coordination increases then detaches as Al(OH)₂⁺/Al³⁺ intermediate, (iii) silica is released as silicic acid H₄SiO₄ (aq), (iv) Al and Si reprecipitate as kaolinite/gibbsite depending on pH. Rate law is approximately first-order in H⁺ at pH < ~4–5 (proton-promoted) and nearly pH-independent (transport-limited) at circumneutral pH — which is why silicate weathering consumes protons generated by CO₂ and why it proceeds even in "non-acidic" waters on geological timescales. The incongruent path *retains* Al and part of Si in the solid — this is why lateritic soils and bauxites are Al-rich residues.

**Congruent path (anorthite → dissolved Ca²⁺ + kaolinite).** Ca-rich plagioclase retains all Si and Al in the secondary clay while exporting Ca²⁺ and alkalinity:

$$ \mathrm{CaAl_2Si_2O_8} + 2\,\mathrm{CO_2} + 3\,\mathrm{H_2O} \rightarrow \mathrm{Ca^{2+}} + 2\,\mathrm{HCO_3^-} + \mathrm{Al_2Si_2O_5(OH)_4} \tag{EQN-D042-11b}$$

Check: LHS Ca 1, Al 2, Si 2, O 8+4+3 = 15, H 6, C 2; RHS Ca²⁺ + 2 HCO₃⁻ (C 2, O 6, H 2) + kaolinite (Al 2, Si 2, O 9, H 4) → O 15, H 6, charge 0 both sides. Balanced — no free silica is released because anorthite's Si and Al are exactly conserved in kaolinite. This is why Ca-plagioclase weathering is the dominant riverine source of Ca²⁺ and DIC alkalinity (§19.1).

**Silicate vs. carbonate weathering balance.** Carbonate weathering (CaCO₃ + CO₂ + H₂O → Ca²⁺ + 2HCO₃⁻) consumes 1 mol CO₂ per mol CaCO₃ but returns it when marine carbonate precipitates — near-zero net over long timescales. Silicate weathering (above) permanently transfers CO₂ carbon into dissolved HCO₃⁻ exported to oceans, where it either accumulates as DIC or is buried as CaCO₃ (net consumption ~2 CO₂ per Ca silicate → CaCO₃ overall if buried). This asymmetry is the mechanistic basis of the "silicate thermostat."

### 20.2 Sulfide oxidation and acid mine drainage: rates and neutralization

Pyrite (FeS₂) oxidation is the dominant source of acidic drainage from mine wastes and sulfide-bearing rock:

**Abiotic/chemical step (rate-limiting at low pH):**

$$ 4\,\mathrm{FeS_2} + 14\,\mathrm{O_2} + 4\,\mathrm{H_2O} \rightarrow 4\,\mathrm{Fe^{2+}} + 8\,\mathrm{SO_4^{2-}} + 8\,\mathrm{H^+} \tag{EQN-D042-12}$$

Check: LHS Fe4 S8 O(28+4)=32 H8; RHS Fe4, SO₄²⁻ ×8 → S8 O32, 8H⁺ H8. Charge: RHS 4(+2)+8(−2)+8(+1) = 8−16+8 = 0 ✓. Balanced.

**Fe²⁺ oxidation — the two-regime problem.** Below ~pH 4, abiotic Fe²⁺ oxidation by O₂ is extremely slow (rate ∝ [OH⁻]² or [H⁺]⁻², i.e., increases ~100× per pH unit — the classic Singer–Stumm rate law, indicative coefficient); above pH ~5 it becomes rapid. At near-neutral pH, Fe(II)-oxidizing bacteria (Gallionella, Leptothrix) accelerate oxidation by ~10⁵–10⁶-fold — this is why mine drainage stays acidic only when neutralization capacity is exhausted and why constructed wetlands/microbial treatment work.

**Fe³⁺ as oxidant (the self-propagating cycle):**

$$ \mathrm{Fe^{2+}} + \tfrac{1}{4}\mathrm{O_2} + \mathrm{H^+} \rightarrow \mathrm{Fe^{3+}} + \tfrac{1}{2}\mathrm{H_2O} \tag{EQN-D042-13}$$

$$ \mathrm{FeS_2} + 14\,\mathrm{Fe^{3+}} + 8\,\mathrm{H_2O} \rightarrow 15\,\mathrm{Fe^{2+}} + 2\,\mathrm{SO_4^{2-}} + 16\,\mathrm{H^+} \tag{EQN-D042-14}$$

(EQN-D042-14 check: LHS Fe 1+14 = 15, S2, charge +42; RHS 15(+2)=+30, 2(−2)=−4, 16(+1)=+16 → +30−4+16 = +42 ✓; O8 both sides via 8H₂O→16H⁺+8O? LHS O8, RHS 2SO₄ = O8 ✓ H16 both ✓.) The net effect: once Fe³⁺ forms, it oxidizes pyrite *abiotically and fast*, regenerating Fe²⁺ which is reoxidized by O₂ — a catalytic cycle that sustains acid generation long after mining stops (century-scale AMD at abandoned sites).

**Neutralization by carbonates:**

$$ \mathrm{CaCO_3} + \mathrm{H_2SO_4} \rightarrow \mathrm{CaSO_4} + \mathrm{H_2O} + \mathrm{CO_2} \tag{EQN-D042-15}$$

Each mole of calcite neutralizes 2 mol H⁺; limestone drains and anoxic limestone drains exploit this. The "acidity" of AMD is set by the balance between sulfide-sulfur oxidation rate (∝ surface area, O₂ availability) and carbonate dissolution rate (∝ flow, armoring). Metal removal then follows pH-dependent hydrolysis/precipitation: Fe(OH)₃ precipitates above ~pH 3–4, Al(OH)₃ above ~pH 4–5, Mn(OH)₂ above ~pH 8–9 — the staged precipitation is exploited in active AMD treatment plants.

### 20.3 Hydrothermal ore formation: transport and precipitation

Porphyry Cu–Mo–Au and epithermal systems illustrate **fluid–rock reaction chemistry**:

- **Transport:** most ore metals travel as chloride complexes in hot, saline, slightly acidic brines: CuCl₂⁻, CuCl₃²⁻, Au(HS)₂⁻, PbCl⁺/PbCl₂(aq), ZnCl⁺. Solubility rises steeply with temperature and salinity ("salting in" by Cl⁻); the retrograde-solubility window is what causes precipitation when fluids cool or depressurize.
- **Precipitation triggers:** (i) **boiling/phase separation** — vapor loss reduces Cl⁻ activity and concentrates metals into a shrinking liquid → sulfide saturation; (ii) **fluid mixing** with cooler meteoric water → dilution + cooling; (iii) **wall-rock reaction** — reaction with carbonates/anhydrite consumes H⁺ and raises pH, destabilizing metal-chloride complexes; (iv) **sulfide supply** — pyrite/anhydrite buffers sulfur fugacity; precipitation of chalcopyrite (CuFeS₂), bornite (Cu₅FeS₄), molybdenite (MoS₂), and native Au follows the reaction e.g.:

$$ \mathrm{Cu^{2+}} + \mathrm{Fe^{2+}} + 2\,\mathrm{H_2S} \rightarrow \mathrm{CuFeS_2} + 4\,\mathrm{H^+} \tag{EQN-D042-16}$$

Check: LHS Cu 1, Fe 1, S 2, H 4, charge +4; RHS CuFeS₂ (neutral) + 4 H⁺ → charge +4, H 4. Balanced — the redox-neutral sulfide precipitation. (In the real fluid the copper arrives as CuCl₂⁻/CuCl₃²⁻ and Fe as FeCl⁺/Fe²⁺; writing the fully complexed form requires tracking Cl⁻ and H⁺ bookkeeping explicitly — the simplified ionic form captures the stoichiometry of sulfide saturation.)

- **Alteration zonation** maps the chemistry outward from the intrusion: potassic (K-feldspar/biotite) → phyllic (sericite + pyrite) → argillic (clay) → propylitic (chlorite/epidote/calcite). Each zone records a different fluid–rock reaction front; ore metals precipitate where conditions cross solubility thresholds — the geochemical expression of coupled transport–reaction models (TOUGHREACT-type, §14).

### 20.4 Subduction-zone element transfer

Subduction carries oceanic crust + sediment through the mantle wedge; key chemistry:

- **Dehydration:** hydrous minerals stable at shallow depth (smectite, serpentine, chlorite, lawsonite, amphibole) release H₂O at increasing P–T; the released fluid is H₂O-rich with dissolved Cl, S, alkalis, LILE (large-ion lithophile elements: Rb, Cs, Ba, Pb), and some LREE. Antigorite breakdown and lawsonite/eclogite dehydration are the main fluid sources at arc depths (120–200 km).
- **Element selectivity:** fluid-mobile elements (B, As, Sb, Pb, LILE, U to a degree) partition into the fluid (bulk D_fluid/melt or D_mineral/fluid < 1); fluid-immobile elements (Nb, Ta, Ti, HREE, Zr, Hf — the "high-field-strength elements") stay in the residual slab and are absent from arc lavas. This partition contrast is the chemical definition of "slab-derived" vs. "mantle-wedge" contributions in arc magmas.
- **Redox and oxidation state:** subduction zones are net oxidizing environments for arc magmas — sulfate-bearing fluids and oxidized slab components drive high fO₂ (above NNO), stabilizing Fe³⁺ and mobilizing chalcophile metals as sulfide complexes; the resulting magmas are water-rich, oxidized, and metal-fertile (porphyry Cu fertility correlates with high water content and high fO₂ — both subduction signatures).
- **Melting:** slab-derived aqueous fluid lowers the peridotite solidus (water-undersaturated melting begins ~50–100 °C lower than dry) and fluxes incompatible elements into the wedge; sediment melts (adakites) add a slab-melt component with distinctive REE patterns (high Sr/Y, low Y — slab signature).

### 20.5 Carbonate diagenesis and dolomitization

- **Calcite vs. aragonite:** aragonite is the high-T/biogenic polymorph; its transformation to calcite (aragonite → calcite) is kinetically hindered at low T, so aragonitic shells can persist in sediments for millions of years. Neomorphism (inversion) and recrystallization record burial history and fluid composition via δ¹⁸O/δ¹³C.
- **Dolomitization:** CaMg(CO₃)₂ formation from calcite + Mg²⁺:

$$ 2\,\mathrm{CaCO_3} + \mathrm{Mg^{2+}} \rightarrow \mathrm{CaMg(CO_3)_2} + \mathrm{Ca^{2+}} \tag{EQN-D042-17}$$

(atoms: Ca2 Mg1 C2 O6 both sides ✓; charge +2 both ✓). Despite favorable thermodynamics at elevated T, dolomitization is famously slow below ~50–60 °C ("dolomite problem") — the kinetics require Mg dehydration at the mineral surface or microbial catalysis (sulfate-reducing/d fermentative consortia can drive low-T dolomitization). Fluid flow and Mg/Ca ratio of pore waters control extent; isotopically, dolomite δ¹⁸O is depleted relative to coeval calcite by several ‰ because it forms at higher T and/or from different fluids.

- **Marl/micrite diagenesis:** micritic calcite (coccolith/foram debris) neomorphs to microspar; cementation by meteoric or burial fluids adds sparry calcite with depleted δ¹⁸O — a diagenetic overprint distinguishable from primary marine values, which is why petrographic screening precedes any paleoceanographic isotope measurement (§12, §19.8).

### 20.6 Serpentinization: hydration of ultramafic rock

Hydration of olivine/pyroxene in the mantle wedge and oceanic lithosphere produces serpentine + magnetite + H₂ — a reaction with major consequences for abiotic methane and hydrogen economies:

$$ 2\,\mathrm{Mg_2SiO_4} + 3\,\mathrm{H_2O} \rightarrow \mathrm{Mg_3Si_2O_5(OH)_4} + \mathrm{Mg(OH)_2} \tag{EQN-D042-18}$$

Check: LHS Mg4 Si2 O(8+3)=11 H6; RHS serpentine Mg₃Si₂O₅(OH)₄ = Mg3 Si2 O9 H4 + brucite Mg(OH)₂ = Mg1 O2 H2 → totals Mg4 Si2 O11 H6 ✓. Balanced.

The reaction is **exothermic** (~230–280 kJ per mol olivine, indicative) and produces strongly alkaline fluids (pH 10–12) rich in dissolved H₂ and CH₄ (when Fischer–Tropsch-type or Sabatier-type abiotic synthesis occurs: CO₂ + 4H₂ → CH₄ + 2H₂O, thermodynamically favorable at serpentinization conditions). Oceanic serpentinization at mid-ocean ridges and in ophiolites supports chemosynthetic ecosystems and is a candidate mechanism for prebiotic organic synthesis (Lost City hydrothermal field, Mid-Atlantic Ridge). The same reaction buffers deep carbon: serpentinization consumes CO₂ to form carbonate + methane, and carbonate veins in serpentinized peridotite are direct evidence of CO₂–rock reaction at depth.

### 20.7 Worked example — acid mine drainage neutralization budget

A seep discharges 50 L min⁻¹ of AMD at pH 3.0 ([H⁺] = 10⁻³ mol L⁻¹) plus acidity from hydrolyzable metals. Acidity load: 50 × 10⁻³ = 0.05 mol min⁻¹ = **3.0 mol H⁺ h⁻¹** ≈ 150 mol H⁺ day⁻¹. Each mole of CaCO₃ neutralizes 2 mol H⁺ (EQN-D042-15), so limestone requirement ≈ 75 mol CaCO₃ day⁻¹ ≈ 7.5 kg day⁻¹ (M = 100.09 g mol⁻¹). If measured acidity also includes Al³⁺/Fe³⁺ hydrolysis acidity (each mole Al³⁺ → Al(OH)₃ consumes ~3 mol H⁺ equivalent; Fe³⁺ ~3), the true acidity may be 2–4× the free-H⁺ term — titration to pH ~8.3 vs. hot acidity vs. cold acidity distinguish these contributions; this is the stoichiometric basis of AMD treatment design.

### 20.8 Worked example — weathering proton balance for a catchment

Riverine alkalinity export is a direct measure of net proton consumption by weathering. For a 1000 km² catchment exporting 2 × 10⁷ mol HCO₃⁻ yr⁻¹ of alkalinity (illustrative; typical mid-latitude catchments export ~10⁶–10⁷ mol km⁻² yr⁻¹): each mole of exported HCO₃⁻ represents ~1 equivalent of alkalinity and ~1 mol of weathered carbon (mostly from CO₂, partly from soil-respired CO₂ — isotope tracers partition these). If 70% derives from silicate weathering and 30% from carbonate weathering (typical for silicate-dominated terrains): silicate-derived CO₂ consumption ≈ 1.4 × 10⁷ mol C yr⁻¹ × 12 g mol⁻¹ ≈ 1.7 × 10⁸ g ≈ **0.17 Tg C yr⁻¹** for this catchment = ~170 kg C km⁻² yr⁻¹. Compare the global silicate-weathering sink of ~0.05–0.15 PgC yr⁻¹ (§19.1) spread over ~1–1.5 × 10⁸ km² of exposed land gives ~700–1000 kg C km⁻² yr⁻¹ as an upper bound on the land-mean (lower once oceanic and deep-sink terms are netted out — the budget is only closed within factor-of-two uncertainties). The catchment figure (170 kg C km⁻² yr⁻¹) is the same order — the modest difference reflects that catchments vary by an order of magnitude with lithology and climate. This closure check confirms that catchment-scale alkalinity budgets integrate to the global silicate-weathering CO₂ sink of §19.1.

### 20.9 Worked example — Sm–Nd model age

The ¹⁴⁷Sm→¹⁴³Nd decay system (λ = 6.54 × 10⁻¹² yr⁻¹, t½ ≈ 1.06 × 10¹¹ yr) provides model ages for crustal differentiation. Using CHUR (chondritic uniform reservoir) reference values — ¹⁴³Nd/¹⁴⁴Nd = 0.512638, ¹⁴⁷Sm/¹⁴⁴Nd = 0.1967 (DePaolo 1981 values; flagged as canonical references) — a sample with ε_Nd = −5 (typical LREE-enriched upper-crustal or sediment value) gives Δ(¹⁴³Nd/¹⁴⁴Nd) = 0.512638 × 5 × 10⁻⁴ = 2.56 × 10⁻⁴. Assuming the sample's present-day ¹⁴⁷Sm/¹⁴⁴Nd ≈ CHUR (the standard simplification; real model ages require measured Sm/Nd and an assumed initial ratio): T = (1/λ)·ln[1 + ΔR/(¹⁴⁷Sm/¹⁴⁴Nd)] ≈ (2.56 × 10⁻⁴)/(0.1967 × 6.54 × 10⁻¹²) ≈ 2.0 × 10⁸ yr ≈ **2.0 Ga**. Interpretation: a negative ε_Nd means the sample is *less* radiogenic than CHUR — i.e., its Sm/Nd was lower than chondritic when it formed — consistent with extraction of a melt (which preferentially removes Nd over Sm) from a reservoir near 2 Ga ago. The same arithmetic inverted for ε_Nd = +5 gives the same magnitude of positive age but implies an enriched-melt or depleted-mantle source. Model ages are thus *model* ages: they measure time since the sample's Sm/Nd fractionated from the assumed reservoir, not a crystallization or deposition age — a distinction that drives much of the interpretation in isotope geology.

### 20.10 Worked example — U–Pb discordance in zircon

A zircon crystal yields a ²⁰⁶Pb/²³⁸U age of 1.80 Ga and a ²⁰⁷Pb/²⁰⁶Pb age of 2.50 Ga. Percent discordance is conventionally reported as 100 × (1 − t_206/238/t_207/206) = 100 × (1 − 1.80/2.50) = **28%**. Since ²⁰⁷Pb/²⁰⁶Pb is insensitive to recent Pb loss (both Pb isotopes are lost proportionally), the ²⁰⁷Pb/²⁰⁶Pb age approximates the original crystallization age (~2.5 Ga), while the younger ²⁰⁶Pb/²³⁸U age records partial Pb loss during a later thermal event at ~1.8 Ga — the classic discordia pattern (§19.3). The quantitative point: Pb loss is diffusive and thermally activated, so zircon's extremely refractory structure and high closure temperature (~900 °C for Pb diffusion in zircon) mean that even 28% discordance implies a *significant* reheating event — metamorphism, hydrothermal fluid flow, or tectonic burial sufficient to partially reset the U–Pb clock. In provenance studies (detrital zircons in sediments), the youngest concordant grain cluster dates deposition while older discordant grains date source terranes — the same arithmetic, different geological question. U–Th–He and (U-Th)/He thermochronology extends this logic to lower closure temperatures (~60–80 °C for apatite), filling in the cooling history between crystallization and surface exposure.

### 20.11 Worked example — crustal heat production and surface heat flow

Radiogenic heat production in the crust is the integral of U, Th, and K decay heat. A first-principles estimate: for a rock of density ~2700 kg m⁻³, heat production per unit mass from U-238 (~51.7 MeV per chain decay, t½ 4.47 × 10⁹ yr), Th-232 (~42.7 MeV, t½ 1.41 × 10¹⁰ yr), and K-40 (~0.7 MeV avg per decay, t½ 1.25 × 10⁹ yr, 0.0117% of natural K) works out to roughly **0.28 µW m⁻³ per ppm U, ~0.08 µW m⁻³ per ppm Th, and ~0.10 µW m⁻³ per wt% K** (order-of-magnitude coefficients derived from decay data; published compilations agree within ~30% — flagged). For a typical upper-continental-crust composition (U ≈ 2.8 ppm, Th ≈ 10.5 ppm, K ≈ 2.6 wt%; Rudnick & Gao 2003 values, flagged): A ≈ 0.78 + 0.84 + 0.26 ≈ **1.9 µW m⁻³**. Integrated over a 30-km seismically defined crust this gives ~57 mW m⁻² — already comparable to total observed continental surface heat flow (~60–80 mW m⁻²). The resolution is that heat production is strongly depth-dependent: U, Th, and K are lithophile and concentrated in the upper crust, so the lower crust contributes little, and the effective "hot" layer is ~10–15 km thick. The budget check is instructive: heat flow = crustal radiogenic production + mantle contribution (~30 mW m⁻² globally averaged, higher at ridges, lower in cratons), and the mismatch between a uniform-crust assumption and observations is precisely what reveals crustal differentiation — the same incompatible-element physics that drives §20.4 subduction signatures.

### 20.12 Worked example — δ¹³C mass balance for the PETM carbon release

The Paleocene–Eocene Thermal Maximum (~56 Ma) shows a negative carbon-isotope excursion of roughly −2 to −5‰ in marine and terrestrial records. A simple two-reservoir mass balance tests what magnitude and isotopic composition of carbon input is required. Take the exogenic carbon reservoir (atmosphere + ocean + biosphere) at ~40,000 Pg C with initial δ¹³C ≈ 0‰ (relative, illustrative). Adding M Pg C of source material with δ_source = −30‰ (a fossil-fuel-like or marine-DIC-like value): new δ = (40,000 × 0 + M × (−30))/(40,000 + M). Setting the observed excursion to −3‰: −3 = −30M/(40,000 + M) → 40,000 + M = 10M → M = 40,000/9 ≈ 4,400 Pg C. A methane-clathrate source (δ¹³C ≈ −60‰) would need only ~2,200 Pg C for the same excursion; a terrestrial-organic source (δ ≈ −25‰) would need ~5,300 Pg C. The exercise shows why isotope mass balance alone cannot uniquely identify the PETM trigger — volcanogenic CO₂ (δ ≈ −5‰) would require implausibly large masses (~25,000+ Pg C, i.e., essentially the entire crustal carbon budget), which *excludes* a purely magmatic explanation and points to a light-carbon source: methane clathrates, permafrost carbon, or massive terrestrial biomass oxidation remain the viable candidates. This is the canonical example of how a single isotope ratio turns "how much carbon?" into "what kind of carbon?" — the quantitative backbone of paleoclimate carbon-cycle studies.

### 20.13 Worked example — ¹⁴C groundwater age with dead-carbon correction

Radiocarbon dating of dissolved inorganic carbon (DIC) in groundwater gives an *apparent* age that must be corrected for dead (¹⁴C-free) carbon dissolved from carbonate aquifer minerals. Suppose a well yields DIC at 25% modern carbon (pMC). The uncorrected Libby-style age is t_app = −8033·ln(0.25) = 8033 × 1.386 ≈ **11,100 yr**. But if petrographic and δ¹³C evidence indicates that ~20% of the DIC comes from dissolution of ¹⁴C-dead limestone (a typical correction magnitude, flagged), the biogenic fraction's true activity is F_true = 0.25/(1 − 0.20) = 0.3125 pMC → corrected age = −8033·ln(0.3125) ≈ **9,300 yr** — a ~16% downward revision. The correction matters enormously for resource management: an 11,000-yr-old water is effectively fossil and non-renewable on human timescales, while 9,300 yr is similarly old — but in shallower systems the same fractional dead-carbon input can shift ages by millennia. The rigorous correction (the "Peng model" and its successors) uses the δ¹³C of DIC and of the carbonate endmember to partition sources isotope-by-isotope, rather than assuming a fixed dead fraction. The method also underpins ocean ventilation studies: deep Pacific waters show apparent ¹⁴C ages of ~1,000–2,000 yr despite the fact that much of that "age" reflects mixing of old water masses rather than simple isolation — another reminder that radiocarbon measures *mean transit time weighted by mixing*, not a simple stopwatch.

### 20.14 Case study — Oklo: Earth's natural nuclear reactors

The Oklo uranium deposit in Gabon, discovered in 1972 when French operators noticed anomalously low ²³⁵U in ore feed, is the only known natural occurrence of sustained nuclear fission. The reactors operated ~1.7–2.0 Ga ago in the Francevillian basin, when natural uranium was still enriched enough in ²³⁵U (~3% vs. today's 0.72%) to go critical with moderation by groundwater. Petrographic and isotopic evidence identifies ~15–17 discrete reactor zones within the deposit, each a few meters across, that operated intermittently over ~100,000–900,000 years (estimates vary widely, flagged). The geochemistry is extraordinary: fission produced live ²³⁵U depletion (~0.44–0.60% remaining vs. 0.72% natural), accumulated fission products (Ru, Rh, Pd, Tc isotopes), and — critically — extreme depletion of ¹⁴⁹Sm and ¹⁵⁵Gd, the two isotopes with huge thermal-neutron capture cross-sections (~40,000 and ~60,000 barns respectively) that acted as in-situ neutron poisons and thus recorded the reactor's neutron fluence. The Oklo zones function as natural analogues for spent-nuclear-fuel repositories: they demonstrate that over billion-year timescales, fission products remain largely immobile in reducing clay-rich host rocks, actinides stay in the uranium-oxide matrix, and the system self-limits via neutron poisons — evidence cited (with appropriate caveats) in repository safety cases. For radiochemistry (D045) the deposit is also the empirical calibration point for neutron-capture cross-sections and for understanding how redox fronts control actinide mobility in geological time.

### 20.15 Case study — banded iron formations and the Great Oxidation Event

Banded iron formations (BIFs) — alternating mm-scale layers of iron oxides (hematite, magnetite) and silica deposited ~3.8–1.8 Ga — are the largest redox archive in Earth history and a core geochemical case study. Before ~2.4 Ga, the ocean contained dissolved Fe²⁺ (the Archean ocean was anoxic and ferruginous, with Fe²⁺ concentrations possibly ~0.5–1 mM in deep waters, flagged); Fe²⁺ is soluble under reducing conditions but precipitates as Fe(III) oxides the moment it encounters O₂. BIF deposition required an oxidant source: either locally produced O₂ from oxygenic photosynthesis (cyanobacteria), or — for the older ~3.8–2.5 Ga BIFs — anoxygenic photosynthesis using Fe²⁺ itself as the electron donor (photoferrotrophy), which oxidizes Fe²⁺ without producing O₂. The Great Oxidation Event (~2.4–2.0 Ga) marks the transition: after this interval BIFs become rare because the ocean's Fe²⁺ reservoir was exhausted by prior deposition, and the atmosphere accumulated O₂. Isotope systematics sharpen the story: δ⁵⁶Fe values in BIFs record the extent of partial Fe²⁺ oxidation (Rayleigh fractionation during precipitation), mass-independent sulfur isotope anomalies (MIF-S) in pre-2.4 Ga sulfides record the absence of an ozone shield (UV photolysis of SO₂), and the co-occurrence of organic carbon burial (which consumes O₂ via oxidation of reduced carbon) with BIF deposition shows the coupled C–Fe–S redox budget. The GOE is thus not a single event but a protracted (~200–400 Myr) redox reorganization driven by the balance of O₂ production (oxygenic photosynthesis), O₂ consumption (weathering of reduced crust, oxidation of volcanic gases, respiration), and the size of the reduced surface reservoir — a planetary-scale geochemical budget that D041/D042 both draw on.

### 20.16 Case study — SNC meteorites: isotopic proof of a Martian origin

The shergottite–nakhlite–chassignite (SNC) meteorites, falling to Earth over the past ~150 years, were proven to be martian samples by isotope geochemistry before any Mars mission returned material. Three independent isotopic fingerprints established the link: (i) **oxygen isotopes** — SNCs define a distinct slope-~0.5 line in the three-isotope O diagram offset from Earth, requiring a different parent-body oxygen reservoir; (ii) **nitrogen and noble gases** — trapped gases in maskelynite and shock melt inclusions match the Viking lander measurements of the Martian atmosphere (¹⁵N/¹⁴N, ³⁶Ar/³⁸Ar, etc.) far better than any terrestrial or asteroidal reservoir; (iii) **Cr and Sm–Nd systematics** — the meteorites show the same ~+0.3‰ ¹⁷O anomaly relative to Earth that was later confirmed by Curiosity's SAM instrument on Mars itself, plus a depleted-mantle Sm–Nd signature consistent with early crust formation on Mars. The ejection mechanism (impact cratering on Mars, launch at >5 km s⁻¹ without vaporizing the samples, ~1–20 Myr transit times recorded by cosmogenic nuclides like ¹⁰Be, ²¹Ne, ³⁶Cl) makes SNCs natural "sample-return" missions. The geochemical lesson: isotope ratios are the only viable fingerprint for planetary provenance — mineralogy and texture can be mimicked, but a Δ¹⁷O offset of ~0.3‰ is effectively a planetary ID card. This is why the Curiosity and Perseverance missions carry precision isotope instruments (SAM, SuperCam) — to perform the same comparisons on freshly acquired Martian samples.

### 20.17 Integrated quantitative problems (answers in brief)

1. **Sm–Nd:** Using §20.9 parameters, what ε_Nd gives a 1.0 Ga model age? *Answer:* ΔR = λT·(¹⁴⁷Sm/¹⁴⁴Nd) = 6.54e-12 × 1e9 × 0.1967 = 1.29e-3 → ε ≈ 1.29e-3/0.512638 × 10⁴ ≈ +25 ε units — far more radiogenic than any terrestrial reservoir, illustrating why model ages of depleted mantle sources saturate quickly and why the system is most sensitive to ancient (>1 Ga) events.
2. **Heat production:** If heat production is concentrated in the upper 15 km at 1.9 µW m⁻³ and the lower 20 km contributes only 0.2 µW m⁻³, what crustal heat-flow contribution results? *Answer:* (1.9 × 15 + 0.2 × 20) × 10³ m ≈ 28.5 + 4 = ~32.5 mW m⁻² — consistent with observed continental heat flow minus a ~30 mW m⁻² mantle contribution.
3. **¹⁴C correction:** A well shows 10 pMC; if dead-carbon fraction is 50%, what is the corrected age? *Answer:* F_true = 0.10/0.50 = 0.20 → t = −8033·ln(0.20) ≈ 12,900 yr vs. apparent −8033·ln(0.10) ≈ 18,500 yr — dead carbon makes groundwater look ~5,600 yr older than it is.
4. **PETM:** What source δ¹³C would be needed to produce a −3‰ excursion with only 1,500 Pg C added? *Answer:* −3 = M(δ_s − 0)/(40,000 + M) → −3 × 41,500 = 1,500·δ_s → δ_s ≈ −83‰ — more depleted than any known terrestrial carbon reservoir, effectively excluding small-mass scenarios and requiring either a very light source (clathrate methane ~ −60‰ gives ~2,500 Pg C) or a larger release.

## 21. Synthesis, glossary, and bibliography

Geochemistry and cosmochemistry integrate physics, chemistry, and geology to understand Earth and the universe's material evolution. Core competencies: isotope systematics, thermodynamic modeling, trace-element partitioning, radiometric dating, and high-pressure experimental methods. The field is inherently interdisciplinary and data-intensive, with databases and open science increasingly central.

**Glossary:**

- **Achondrite:** differentiated meteorite lacking chondrules.
- **CAI:** calcium-aluminum-rich inclusion; oldest solar system solids (~4.567 Ga).
- **Chondrite:** primitive undifferentiated meteorite containing chondrules.
- **Clumped isotopes:** rare isotope pairs in same molecule (e.g., ¹³C¹⁸O¹⁸O) providing independent T constraints.
- **Delta notation (δ):** isotope ratio deviation from standard in per mil.
- **Fractional crystallization:** sequential crystal removal changing melt composition.
- **Isochron:** linear array in isotope ratio-ratio plot yielding age and initial ratio.
- **LILE/HFSE:** large-ion lithophile elements / high-field-strength elements — incompatibility indices.
- **Lodders:** solar system elemental abundance compilation.
- **MORB/OIB:** mid-ocean ridge basalt / ocean-island basalt — distinct mantle sources.
- **Partial melting:** incomplete melting producing melt enriched in incompatible elements.
- **Partition coefficient ($K_d$):** concentration ratio between phases at equilibrium.
- **Presolar grain:** stardust grain predating solar system, found in meteorites.
- **REE:** rare-earth elements (lanthanides + Y, Sc).

**Selected bibliography:**

- White, W. M., *Geochemistry*, Wiley-Blackwell.
- Faure, G. & Mensing, T., *Isotopes: Principles and Applications*, 3rd ed., Wiley.
- Rollinson, H., *Using Geochemical Data*, Cambridge.
- Klein, C. & Philpotts, A., *Earth Materials*, Cambridge.
- Lodders, K., *Solar System Abundances of the Elements*, Springer.
- Holland & Powell thermodynamic datasets (J. Metamorphic Geol. updates).
- McDonough & Sun (1995) "The composition of the Earth" (Chem. Geol.) for primitive mantle estimates.
- Rudnick & Gao (2003) "Composition of the continental crust" (Treatise on Geochemistry).
- NEWS (Noble gas groups), IUPAC isotope reporting guidelines.
