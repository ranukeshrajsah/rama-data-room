---
title: "D043 — Atmospheric Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D043_atmospheric_chemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D043 — Atmospheric Chemistry
- Domain ID: D043
- Department: IX — Environmental, Earth and Specialized Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: quantitative extensions to §20 —
  urban box-model dilution, SO₂ deposition budget, AOD→radiative forcing,
  Great Smog/LA smog/Pinatubo case studies, N₂O₅ uptake and OCS sulfur
  budgets; added §20.9–§20.17)
- Authoring agent: specialist I
- Status: draft (deepened pass: §19 worked examples; v0.3 + v0.4 passes)
- Cross-references: D026, D030, D041, D044, D042, D065, D099

## 1. Definition and scope

Atmospheric chemistry is the study of chemical composition, reactions, and transport in Earth's atmosphere — the gaseous envelope extending from the surface to the exosphere. It encompasses the troposphere (weather, air pollution, greenhouse gases), stratosphere (ozone layer, UV shielding), mesosphere, thermosphere (ionosphere), and the boundary-layer/air-surface exchange processes that couple the atmosphere to land and ocean. The field addresses both natural chemistry (biogenic emissions, lightning NOₓ, stratospheric ozone) and anthropogenic perturbations (fossil-fuel combustion, industrial emissions, CFCs).

Atmospheric chemistry is fundamentally a **chemical kinetics** problem: most atmospheric reactions are radical-chain processes occurring on timescales from microseconds to seasons. The field connects to climate science (radiative forcing), air-quality management, stratospheric ozone policy, and even exoplanet atmospheric characterization.

## 2. History

- **Early observations.** Scheele/Priestley oxygen discovery (1770s); Lavoisier's atmospheric composition work; ozone's discovery (Schönbein, 1840); identification of atmospheric constituents accumulating through 19th century.
- **Pre-1950.** Smog events (Meuse Valley 1930, London Great Smog 1952 — ~4,000–12,000 excess deaths attributed; exact figures debated); recognition of photochemical smog in Los Angeles (1950s, Haagen-Smit identified ozone/oxidant problem ~1951–55).
- **1950s–1960s.** Chapman mechanism for stratospheric ozone proposed (1930; refined post-war). Crutzen (1970) identified catalytic NOₓ ozone destruction in stratosphere (supersonic transport concern). Molina & Rowland (1974) CFC–ozone depletion hypothesis (Nobel 1995 with Crutzen). Aerosol science matured; cloud condensation nuclei (CCN) chemistry advanced.
- **1970s–1980s.** Acid rain chemistry (Schwartz, Likens); CFC phase-out begins (Vienna Convention 1985, Montreal Protocol 1987); stratospheric ozone hole discovered (Farman et al., 1985); satellite observations (TOMS, later OMI, OMPS, TROPOMI) monitor ozone, NO₂, SO₂, CO, aerosols.
- **1990s–2000s.** Tropospheric ozone pollution understood as regional-to-hemispheric problem; Asian pollution transport documented; mercury atmospheric chemistry linked to Minamata Convention; climate–chemistry interactions (aerosol cooling, ozone forcing) quantified in IPCC assessments.
- **2010s–present.** Wildfire smoke events increasingly studied as first-order atmospheric chemistry laboratories (e.g., 2020 western North America fires); COVID-19 emission reductions provided natural experiment on NOₓ/VOC chemistry; methane oxidation and OH budget reassessments; halogen chemistry in polar regions; satellite constellations (TROPOMI, TEMPO, Sentinel-4/5P) provide daily global mapping.

## 3. Mathematical framework

**Photolysis rates.** Rate of photodissociation:

$$ j = \int_{\lambda} \sigma(\lambda) \, \Phi(\lambda) \, I(\lambda) \, d\lambda \tag{EQN-D043-01}$$

where $\sigma$ is absorption cross-section (cm² molecule⁻¹), $\Phi$ quantum yield, $I$ actinic flux (photons cm⁻² s⁻¹ nm⁻¹). $j$ has units s⁻¹. $j$-values are computed with radiative-transfer models (e.g., TUV) accounting for solar zenith angle, altitude, clouds, aerosols, surface albedo.

**Chemical kinetics.** Atmospheric reactions follow rate laws:

$$ \text{rate} = k [A]^{a} [B]^{b} \quad (\text{molecule cm}^{-3} \text{ s}^{-1} \text{ for bimolecular}) \tag{EQN-D043-02}$$

Bimolecular rate coefficient $k$ often temperature-dependent:

$$ k(T) = A e^{-E_a/RT} \tag{EQN-D043-03}$$

Arrhenius parameters tabulated in JPL/IUPAC evaluations. Three-body reactions (e.g., O + O₂ + M → O₃ + M) have effective second-order $k$ depending on pressure:

$$ k_{\text{eff}} = \frac{k_0 [M]}{1 + k_0[M]/k_\infty} F_c^{\left\{1 + [\log_{10}(k_0[M]/k_\infty)]^2\right\}^{-1}} \tag{EQN-D043-04}$$

(Troe expression; $k_0$ low-pressure limit, $k_\infty$ high-pressure limit, $F_c$ broadening factor, $[M]$ air number density.)

**Continuity equation.** For species $i$ with concentration $c_i$:

$$ \frac{\partial c_i}{\partial t} = -\nabla \cdot (\mathbf{u} c_i) + \nabla \cdot (K \nabla c_i) + P_i - L_i \tag{EQN-D043-05}$$

where $\mathbf{u}$ wind velocity, $K$ turbulent diffusivity, $P_i$ chemical production, $L_i$ chemical loss. Solved numerically in 3-D chemistry-transport models (CTMs: GEOS-Chem, WRF-Chem, CMAQ, pTOMCAT).

**Steady-state approximation.** For short-lived radicals (e.g., OH in troposphere, lifetime ~seconds–minutes against CO/VOC):

$$ [\text{OH}]_{ss} = \frac{P_{OH}}{L_{OH}} \tag{EQN-D043-06}$$

where $L_{OH} = \sum_j k_{OH+j} [j]$ summed over all reactants. The OH budget determines tropospheric oxidizing capacity.

**Ozone column and Dobson units.** Ozone column reported in Dobson Units (DU): 1 DU = 2.69 × 10¹⁶ molecules cm⁻². Typical midlatitude total column ~300–350 DU; Antarctic spring minimum ~100–150 DU (ozone hole); Arctic ~350–450 DU.

**Photostationary state (Leighton relationship).** For NO–NO₂–O₃:

$$ [NO_2] j_{NO_2} = k_1 [NO][O_3] \tag{EQN-D043-07}$$

Gives ratio $[NO]/[NO_2] = j_{NO_2}/(k_1[O_3])$; fundamental to ozone–NOₓ–VOC chemistry and air-quality modeling.

## 4. Physics

- **Radiative transfer:** Beer–Lambert absorption $I = I_0 e^{-\tau}$ where $\tau$ optical depth; scattering by aerosols (Mie theory for particles comparable to wavelength; Rayleigh for molecules $\propto \lambda^{-4}$).
- **Photochemistry:** Jablonski diagram; singlet vs. triplet states; quenching; photodissociation, photoionization, photolysis.
- **Aerosol physics:** particle size distributions (log-normal modes: nucleation <30 nm, Aitken 30–100 nm, accumulation 100–1000 nm, coarse >1 μm); coagulation, condensation, evaporation; cloud activation (Köhler theory: critical supersaturation $S_c = \sqrt{\frac{4 A^3}{27 B}}$ where $A$ Kelvin term, $B$ solute term).
- **Boundary-layer meteorology:** Monin–Obukhov similarity theory for surface-layer fluxes; roughness lengths; stable/unstable stratification; entrainment at boundary-layer top.
- **Stratospheric dynamics:** Brewer–Dobson circulation transports air from tropics to poles; polar vortex isolates Antarctic stratosphere enabling ozone-hole chemistry; gravity waves drive residual circulation.
- **Lightning physics:** NOₓ production per flash (~2–7 × 10²⁵ molecules NO per flash; unverified range varies by study), hail/ice nucleation chemistry, wildfires as emission sources.

## 5. Atomic and molecular chemistry

**Major atmospheric species:**

- **Permanent/long-lived:** N₂ (~78%), O₂ (~21%), Ar (~0.93%), CO₂ (~420 ppmv as of 2024), CH₄ (~1900 ppbv), N₂O (~335 ppbv), CFCs, SF₆, H₂.
- **Oxidants:** O₃ (stratospheric ~90% of column; tropospheric pollutant), OH radical ("detergent of the atmosphere"), HO₂, NO₃ radical (nighttime), Cl atoms (stratospheric/polar), Br atoms.
- **Reduced nitrogen:** NH₃/NH₄⁺ (ammonium nitrate/sulfate aerosols), organic nitrogen, HCN.
- **Reduced sulfur:** SO₂/SO₄²⁻ (sulfate aerosol), H₂S, COS (carbonyl sulfide), DMS (dimethyl sulfide, oceanic), CS₂, organosulfur.
- **Halogens:** Cl₂, HCl, HOCl (tropospheric, from sea-salt activation), CFCs/HCFCs/HFCs, CF₃I, CH₃Cl (biogenic), Br species (CH₃Br, halons, VSLS — very-short-lived substances).
- **Volatile organic compounds (VOCs):** isoprene (biogenic, ~largest global VOC), monoterpenes, aromatics (benzene, toluene, xylenes), alkanes, alkenes, oxygenates (methanol, ethanol, acetaldehyde, acetone, MEK), halogenated VOCs.
- **Inorganic gases:** CO (combustion), NO/NO₂/NO₃/N₂O₅ (NOₓ), SO₂, NH₃, H₂S, HF/HCl (volcanic/industrial).
- **Aerosol species:** sulfate (H₂SO₄, (NH₄)₂SO₄, NH₄HSO₄), nitrate (NH₄NO₃), ammonium, sea salt (NaCl, MgCl₂), dust (silicates, carbonates, oxides), black carbon (BC/soot), organic aerosol (primary + secondary), biological particles (pollen, bacteria, fungi).
- **Radicals and intermediates:** OH, HO₂, RO₂, NO₃, Cl, Br, O(¹D), O(³P), excited NO₂.

## 6. Structure and classification

- **By altitude:** troposphere (~0–8–18 km), stratosphere (~12–50 km), mesosphere, thermosphere/ionosphere (>80 km).
- **By lifetime:** long-lived (decades–millennia: CO₂, N₂O, CFCs), medium (weeks–years: CH₄, CO, some VOCs), short (hours–days: SO₂, most VOCs, NOₓ near sources), very short (seconds–minutes: OH, HO₂, RO₂, O₃ tropospheric in some contexts).
- **By source:** biogenic (isoprene, terpenes, DMS, CH₄ wetlands/wet rice, soil NO), pyrogenic (biomass burning, fossil fuel), anthropogenic (industrial, mobile sources), geogenic (volcanic SO₂, dust), oceanic (sea salt, DMS, halogens).
- **By phase:** gases, aerosols (solid/liquid), clouds/fog.
- **By role:** greenhouse gases, ozone precursors, aerosols (direct/indirect radiative effects), acid deposition species.

## 7. Laws and principles

- **Photostationary state** for fast interconverting species (NO–NO₂–O₃).
- **Le Chatelier** applied to gas–particle partitioning (NH₄NO₃ dissociation depends on T, RH).
- **Fick's laws** for molecular diffusion (stratosphere) and turbulent diffusion parameterization (troposphere).
- **Arrhenius kinetics** for rate temperature dependence; three-body falloff curves.
- **Beer–Lambert** for absorption by gases and aerosols.
- **Kirchhoff's law** / detailed balance relating absorption and emission.
- **Mass conservation** for elemental budgets (N, S, C, halogens).
- **Quasi-steady-state approximation** for radicals.

## 8. Thermodynamics

- **Gas-phase equilibria:** O₃ formation/destruction thermodynamics; N₂O₅ ⇌ NO₂ + NO₃ equilibrium; Cl₂O₂ photolysis; equilibrium constants temperature-dependent (van 't Hoff).
- **Gas–particle partitioning:** absorptive partitioning theory (Pankow); $K_p$ partition coefficients scale with $K_{oa}$ and organic aerosol mass; temperature and RH dependence.
- **Aqueous-phase chemistry in aerosols:** aerosol liquid water (ALW) hosts acid-catalyzed reactions (e.g., SO₂ oxidation by H₂O₂ in cloud droplets — major sulfate formation pathway); ionic strength, pH, and solute activities matter.
- **Cloud thermodynamics:** Köhler equation for CCN activation; homogeneous/heterogeneous freezing; Bergeron–Findeisen process (ice grows at expense of liquid water).
- **Nucleation thermodynamics:** classical nucleation theory for new particle formation (NPF); sulfuric acid–ammonia–water ternary nucleation.

## 9. Reactions and mechanisms

**Stratospheric ozone chemistry (Chapman mechanism + catalytic cycles).**

Chapman (1930):
1. O₂ + hν → 2O (λ < 240 nm)
2. O + O₂ + M → O₃ + M
3. O₃ + hν → O₂ + O(¹D or ³P)
4. O + O₃ → 2O₂

Net: 2O₃ → 3O₂.

Catalytic NOₓ cycle (Crutzen):
- NO + O₃ → NO₂ + O₂
- NO₂ + O → NO + O₂
Net: O₃ + O → 2O₂.

ClOx cycle (ozone hole):
- Cl + O₃ → ClO + O₂
- ClO + ClO + M → Cl₂O₂ + M
- Cl₂O₂ + hν → Cl + ClO (or Cl₂O₂ + O → Cl + ClO + O₂)
Net: 2O₃ → 3O₂, with Cl/ClO cycling ~100,000× before removal.

BrOx similarly catalytic; ClO + BrO → Cl + Br + O₂ is particularly efficient.

**Tropospheric ozone formation (VOC–NOₓ chemistry).**
- NO₂ + hν → NO + O(³P); O + O₂ + M → O₃
- HO₂ + NO → OH + NO₂ (converts NO to NO₂ without consuming O₃)
- RO₂ + NO → NO₂ + RO + ... (same)
- Net: VOC + NOₓ + hν → O₃ + products
- Ozone isomerization: O₃ + NO₂ → NO₃ + O₂; NO₃ + NO₂ + M → N₂O₅ + M; N₂O₅ + hν → products (daytime); at night N₂O₅ hydrolyzes on aerosol → HNO₃.

**HOₓ radical chemistry.** OH is primary oxidant; produced by O(¹D) + H₂O → 2OH (stratosphere), by NO₂ photolysis → HONO → OH + NO (morning), by O₃ + alkenes → OH, by H₂O₂ photolysis, by ClO + HO₂ → HOCl + O₂ → OH. OH + CO → CO₂ + H; H + O₂ → HO₂. OH + VOC → RO₂ → HO₂; HO₂ + HO₂ → H₂O₂; H₂O₂ + hν → 2OH (propagation). Termination: OH + NO₂ → HNO₃; HO₂ + NO₂ → HO₂NO₂ (peroxynitric acid, thermally unstable); OH + OH → H₂O₂.

**Sulfur chemistry.** SO₂ + OH → H₂SO₄ (gas phase, minor); SO₂ + H₂O₂ in cloud droplets → H₂SO₄(aq) (major sulfate formation); dimethyl sulfide (DMS) oxidation → SO₂ → sulfate (marine aerosol); volcanic SO₂ → stratospheric sulfate aerosol (cooling).

**Nitrogen chemistry.** NOₓ formation: N₂ + O₂ → 2NO (thermal, Zeldovich mechanism at high T); N₂O from nitrification/denitrification; NH₃ emissions (agriculture, livestock); particulate nitrate formation: NO₂ + OH → HNO₃; NO₂ + NO₃ → N₂O₅ → NH₄NO₃ aerosol.

**Halogen activation.** Sea-salt aerosol: Cl⁻ + OH → Cl + H₂O (tropospheric); Cl + VOC → HCl + products; "chlorine explosion" in polar boundary layer: ClO + BrO + M → BrCl + O₂; BrCl + hν → Br + Cl; chain propagates. Arctic/Antarctic boundary-layer ozone depletion events (Arctic "ozone hole" episodes, discovered 1980s by Barrie et al.).

**Mercury chemistry.** Atmospheric Hg⁰ (elemental, ~6-month lifetime, global transport) oxidized to Hg(II) by Br atoms, OH, O₃ → particle-bound Hg(II) → wet deposition → methylation in sediments → CH₃Hg biomagnification (see D044, D045).

## 10. Structure–property relationships

- **UV absorption ↔ photolysis:** molecules with chromophores in actinic region (200–400 nm) photolyze; cross-section × quantum yield determines j-value. Examples: O₃ (Hartley band 200–310 nm, Chappuis 400–700 nm), NO₂ (visible), HCHO, HONO, alkyl nitrites, CF₃I.
- **Bond strength ↔ lifetime:** C–F very strong (CFCs long-lived); N–O moderate; O–O weak (peroxides photolyze readily); C–H strong but abstracted by OH (rate depends on bond dissociation energy and radical stability).
- **Solubility ↔ wet removal:** highly soluble gases (HNO₃, HCl, NH₃, SO₂) removed by precipitation/cloud processing; insoluble gases (CO, CH₄, CFCs) removed slowly.
- **Reactivity ↔ OH rate coefficient:** OH rate constants span ~10⁻¹⁵ to 10⁻¹⁰ cm³ molecule⁻¹ s⁻¹; isoprene ~1×10⁻¹⁰, methane ~6×10⁻¹⁵, CO ~2×10⁻¹³ (values order-of-magnitude; consult JPL/IUPAC).
- **Vapor pressure ↔ gas–particle partitioning:** semivolatiles (PAHs, some organics) partition based on $K_{oa}$ and aerosol mass.
- **Oxidation state ↔ reactivity:** reduced species (CO, CH₄, H₂S, SO₂, NH₃, reduced N/S) are oxidized; the atmosphere is an oxidizing medium ("detergent" function of OH).

## 11. Experimental methods

- **In situ monitoring:** cavity ring-down spectroscopy (CRDS), laser-induced fluorescence (LIF), chemical ionization mass spectrometry (CIMS), proton-transfer reaction mass spectrometry (PTR-MS) for VOCs, DOAS (differential optical absorption spectroscopy) for trace gases, Fourier-transform IR (FTIR) open-path, aerosol mass spectrometry (AMS), cloud condensation nuclei counters (CCNC), nephelometers/aethalometers for scattering/absorption.
- **Remote sensing:** UV–Vis–NIR spectrometers on satellites (OMI, OMPS, TROPOMI, GOME, SCIAMACHY) retrieve O₃, NO₂, SO₂, HCHO, CO, CH₄, aerosols; lidar (CALIOP) for aerosol vertical profiles; ground-based DOAS/MAX-DOAS networks (NDACC).
- **Balloon sondes:** ozonesondes (ECC electrochemical cells) for vertical O₃ profiles; frost-point hygrometers for stratospheric water vapor.
- **Aircraft campaigns:** NOAA WP-3D, NSF/NCAR C-130, NASA DC-8, EU research aircraft — in situ + remote sensing of pollution plumes, wildfires, stratospheric chemistry.
- **Chamber studies:** smog chambers (e.g., Caltech, EUPHORE, SAPHIR) for controlled VOC–NOₓ–aerosol chemistry; flow tubes for radical kinetics.
- **Laboratory kinetics:** pulsed laser photolysis, discharge flow, supersonic jets for rate coefficients and branching ratios.
- **Field campaigns:** intensive observation periods (IOPs) — e.g., FIREX, KORUS-AQ, AEROMMA, SWIRLnet; aircraft + ground + satellite + models.

## 12. Analytical methods

- **Trace gas quantification:** WMO/GAW (Global Atmosphere Watch) scales; calibration to primary standards (NO, NO₂, O₃, CO, CH₄, CO₂, SF₆, N₂O); measurement precision ~0.1% for major GHGs (WMO X2007/2019 scales), ppbv–pptv for radicals/pollutants.
- **Aerosol composition:** AMS (vaporization + electron impact ionization), FIGAERO-CIMS for OA speciation, offline filters + IC/XRF/OC-EC analysis.
- **Isotopes:** δ¹³C-CH₄, Δ¹⁷O-NO₃, Δ¹⁷O-SO₄, clumped isotopes for source apportionment and formation pathways.
- **Radiative forcing:** stratospheric-adjusted ERF per IPCC AR6; AGGI/metrics (GWP, GTP).
- **Air quality indices:** AQI (US EPA), European AQI; WHO air-quality guidelines (2021 update: PM₂.₅ annual 5 μg m⁻³, PM₁₀ 15 μg m⁻³, NO₂ annual 10 μg m⁻³, O₃ peak-season 60 μg m⁻³).

## 13. Quantitative chemistry: worked examples

**Example 1: Ozone column/Dobson conversion.** A 300 DU column corresponds to $300 \times 2.69 \times 10^{16} = 8.07 \times 10^{18}$ molecules cm⁻². If compressed to STP, this is ~3 mm thickness of pure O₃ (1 DU ≈ 0.01 mm O₃ at STP).

**Example 2: Photostationary state.** Given $j_{NO_2} = 8 \times 10^{-3}$ s⁻¹ (noon), $k_1 = 1.8 \times 10^{-12} e^{-1370/T}$ cm³ molecule⁻¹ s⁻¹; at T=298 K, $k_1 ≈ 1.9 \times 10^{-14}$? (unverified — actual value ≈ 2.0×10⁻¹² e^{-1400/T}; check JPL). For O₃ = 40 ppb at 1 atm, [O₃] ≈ 1.0×10¹² molecule cm⁻³ → [NO]/[NO₂] = j/(k[O₃]) ≈ 8e-3/(2e-12 × 1e12) ≈ 0.4. (Order-of-magnitude illustration; use JPL-evaluated constants.)

**Example 3: First-order loss.** OH lifetime against CH₄: τ = 1/(k[OH]); k ≈ 6.3×10⁻¹⁵ cm³ molecule⁻¹ s⁻¹, [OH] ≈ 1×10⁶ molecule cm⁻³ (global mean; varies 0.5–3×10⁶) → τ ≈ 5×10⁷ s ≈ 1.6 yr? This overestimates lifetime because OH varies; actual CH₄ lifetime ~9–12 yr dominated by tropospheric OH + stratospheric loss. (Illustrates need for spatial averaging.)

**Example 4: Ozone hole catalytic efficiency.** One Cl atom can destroy ~100,000 O₃ molecules before being removed as HCl (order-of-magnitude; actual depends on activation/deactivation cycles). Antarctic ozone depletion requires PSC (polar stratospheric clouds) providing surfaces for Cl activation: ClONO₂ + HCl → Cl₂ + HNO₃ on ice surfaces; Cl₂ + hν → 2Cl.

**Example 5: Radiative forcing.** CO₂ at ~420 ppmv gives ERF ≈ 2.16 W m⁻² (IPCC AR6 best estimate for 1750–2019 forcing ~2.16 W m⁻² for well-mixed GHGs; total anthropogenic ERF ~2.72 W m⁻² including aerosols). 1 ppm CO₂ ≈ 0.005 W m⁻² marginal forcing (approximate; logarithmic dependence).

## 14. Advanced models

- **Chemistry-transport models (CTMs):** GEOS-Chem, WRF-Chem, CMAQ, pTOMCAT, IMAGES, EMAC — couple emissions, chemistry, transport, deposition.
- **Box models:** constrained by observations for process studies (e.g., MCM — Master Chemical Mechanism for VOC oxidation).
- **Radiative-chemistry coupling:** aerosols → radiation → photolysis → chemistry feedbacks.
- **Data assimilation:** satellite + ground observations → model fields (e.g., TEMPO air-quality forecasts, Copernicus Atmosphere Monitoring Service).
- **Machine learning:** neural networks for chemical kinetics emulation, aerosol property prediction, downscaling, inverse modeling for emissions.
- **Earth system models:** full coupling to climate (e.g., CESM, UKESM, IPSL) including atmospheric chemistry modules.

## 15. Applications

- **Air quality management:** emission inventories, airshed modeling, regulatory standards (NAAQS), attainment demonstrations, control strategy evaluation.
- **Ozone layer protection:** Montreal Protocol implementation, Kigali Amendment (2016) extending to HFCs; Ozone Assessment reports (WMO/UNEP quadrennial).
- **Climate policy:** GHG inventories (UNFCCC/IPCC), national communications, carbon budget calculations, MRV (measurement, reporting, verification).
- **Health impact assessment:** concentration–response functions for PM₂.₅, O₃, NO₂; attributable mortality estimates (e.g., WHO ~7 million premature deaths/yr from air pollution — order-of-magnitude estimate, see WHO reports).
- **Weather forecasting:** air-quality forecasts (CAMS, national agencies); smoke/dust transport warnings.
- **Aerosol-cloud-climate research:** indirect effects (Twomey effect: more CCN → smaller droplets → brighter clouds; Albrecht effect: precipitation suppression) remain major uncertainty.

## 16. Safety and toxicity

- **Acute exposure:** high O₃/PM episodes → respiratory irritation, asthma exacerbation; SO₂/NO₂ industrial accidents.
- **Chronic exposure:** PM₂.₅ → cardiovascular/respiratory disease, lung cancer (IARC Group 1); O₃ → respiratory effects; NO₂ → respiratory; SO₂ → respiratory.
- **Vulnerable groups:** children, elderly, asthmatics, outdoor workers.
- **Occupational:** firefighters (wildfire smoke, structural fire toxins), miners (diesel exhaust), industrial workers.
- **Safety protocols:** PPE for hazardous atmospheres (self-contained breathing apparatus), gas detection, confined-space procedures, emergency response plans.

## 17. Frontier research

- **OH budget uncertainty:** global mean OH concentration uncertain ~±20%; recent work suggests possible decline in OH trend (2019–2022 NASA ATom data; unverified); implications for methane lifetime and air quality.
- **Wildfire smoke chemistry:** rapid secondary aerosol formation in smoke plumes; brown carbon; heterogeneous chemistry on fresh smoke particles; interaction with urban pollution.
- **Halogen chemistry in troposphere:** iodine (IO, OIO) chemistry newly recognized in coastal/marine boundary layer; bromine from sea salt and biomass burning.
- **New particle formation:** mechanisms of NPF (sulfuric acid–amine, iodine oxides, extremely low-volatility organics); growth to CCN sizes; climate relevance.
- **Aerosol–cloud interactions:** cloud microphysics parameterization, ice-nucleating particles (INP), marine aerosol–cloud coupling.
- **Methane oxidation:** CH₄ + OH → CH₃ → ... → CO₂; products (HCHO, CO, organic nitrates); halogen-initiated oxidation in marine boundary layer.
- **Stratospheric recovery:** ozone-hole recovery tracking; chlorine/bromine stratospheric budgets; unexpected trends in lower stratospheric ozone.
- **Emerging contaminants in air:** PFAS atmospheric transport, microplastic atmospheric deposition, SVOC/masking of air toxics.
- **COVID-19 atmospheric chemistry:** NOₓ/VOC reductions → O₃ changes (regionally complex); aerosol reductions → radiative effects.

## 18. Cross-disciplinary connections

- **D041 Environmental Chemistry:** fate/transport of air pollutants, multimedia models.
- **D042 Geochemistry/Cosmochemistry:** paleoclimate proxies from ice cores, ancient atmosphere reconstruction.
- **D044 Aquatic Chemistry:** air–sea exchange (CO₂, DMS, Hg), ocean acidification coupling.
- **D045 Nuclear/Radiochemistry:** nuclear fallout aerosols, Chernobyl/Fukushima atmospheric transport.
- **D026 Chemical Kinetics:** fundamental rate theory, master equation, RRKM.
- **D030 Photochemistry:** photolysis mechanisms, excited states.
- **D029 Catalysis/Surface:** aerosol surface chemistry, heterogeneous catalysis.
- **D049 Green Chemistry:** low-emission technologies, atmospheric monitoring.
- **D099 AI/Autonomous Labs:** ML for CTMs, satellite data assimilation, inverse modeling.

## 19. Advanced worked examples: j-values, steady states, and cycle budgets (v0.2 deepening)

### 19.1 Worked j-value calculation (illustrative two-band model)

The photolysis rate j = ∫σ(λ)Φ(λ)I(λ)dλ (EQN-D043-01) is evaluated in practice by summing over wavelength bins. As a transparent illustration, approximate NO₂ photolysis as a single effective band: σ_eff ≈ 5 × 10⁻¹⁹ cm² molecule⁻¹ (near the 398 nm threshold; order-of-magnitude), Φ ≈ 0.95 (NO₂ → NO + O(³P) quantum yield is near unity below ~398 nm; wavelength-dependent — verify against JPL/IUPAC), and a spectrally integrated actinic flux over the absorbing window Δλ ≈ 50 nm of I_eff ≈ 2 × 10¹⁴ photons cm⁻² s⁻¹ nm⁻¹ (clear-sky, solar zenith ~30°, order-of-magnitude):

$$ j_{NO_2} \approx \sigma_{eff}\,\Phi\,I_{eff}\,\Delta\lambda = 5\times10^{-19} \times 0.95 \times 2\times10^{14} \times 50 \approx 4.8\times10^{-3}\ \text{s}^{-1} $$

This is within a factor of ~2 of measured noon j(NO₂) values of ~5–10 × 10⁻³ s⁻¹ (lifetime ~2–3 min) — the discrepancy reflects the crude single-band approximation; real calculations use full σ(λ), Φ(λ) tables in TUV-style models with zenith-angle, altitude, cloud, aerosol, and albedo dependence. Note the strong zenith-angle dependence: at sunrise/sunset j falls by orders of magnitude, which is why photochemistry is a daytime phenomenon and why NO₃/N₂O₅ chemistry dominates at night.

For comparison, representative midday surface j-values (order-of-magnitude, highly variable — flag for verification): j(O₃→O(¹D)) ≈ 2–4 × 10⁻⁵ s⁻¹ (only ~5–10% of O₃ photolysis yields O(¹D); most yields O(³P) + O₂ which reforms O₃), j(HCHO) ≈ 3–5 × 10⁻⁵ s⁻¹, j(HONO) ≈ 1 × 10⁻³ s⁻¹ (very fast — lifetime ~15 min), j(NO₃) ≈ 0.1 s⁻¹ at night (lifetime ~10 s), j(N₂O₅) ≈ 10⁻³–10⁻² s⁻¹ near twilight, dropping to ~0 in full darkness.

### 19.2 Photostationary state — worked example (corrected constants)

The Leighton relationship (EQN-D043-07) sets [NO]/[NO₂] = j(NO₂)/(k₁[O₃]). Use JPL-evaluated k₁ for NO + O₃ → NO₂ + O₂: k₁ = 3.0 × 10⁻¹² exp(−1500/T) cm³ molecule⁻¹ s⁻¹. At T = 298 K: k₁ = 3.0 × 10⁻¹² × e^(−5.03) = 3.0 × 10⁻¹² × 6.5 × 10⁻³ ≈ **2.0 × 10⁻¹⁴** cm³ molecule⁻¹ s⁻¹. For O₃ = 40 ppb at surface pressure (air density n ≈ 2.46 × 10¹⁹ molecule cm⁻³): [O₃] = 40 × 10⁻⁹ × 2.46 × 10¹⁹ ≈ 9.8 × 10¹¹ molecule cm⁻³. Then k₁[O₃] ≈ 0.0196 s⁻¹. With j(NO₂) = 8 × 10⁻³ s⁻¹ (noon):

$$ \frac{[NO]}{[NO_2]} = \frac{8\times10^{-3}}{0.0196} \approx 0.41 $$

Interpretation: at this O₃ level the NO/NO₂ ratio is sub-unity; in cleaner air (lower O₃) NO rises relative to NO₂. The same relation inverts: NO₂ photolysis is the *only* O₃ source in the clean troposphere, so the product j(NO₂)·[NO₂] sets the ozone production rate per unit volume; peroxy radicals (HO₂, RO₂) convert NO → NO₂ *without* consuming O₃, which is the chemical foundation of VOC-limited vs. NOₓ-limited ozone regimes (the "weekend effect").

### 19.3 Steady-state OH budget — worked example

Primary OH production in the remote troposphere runs through O(¹D) + H₂O → 2OH (the O(¹D) channel of O₃ photolysis). Take a column-mean illustrative state: [O₃] = 10¹² molecule cm⁻³, effective j(O₁D) = 1 × 10⁻⁵ s⁻¹ (column-averaged; surface values are higher, polar/winter lower):

$$ P_{OH} = 2\,j(O^1D)\,[O_3] \approx 2 \times 10^{-5} \times 10^{12} = 2\times10^{7}\ \text{molecule cm}^{-3}\text{s}^{-1} \times f_{O^1D} $$

where f ≈ 0.1–0.2 is the fraction of O(¹D) that reacts with H₂O rather than being quenched by N₂/O₂ (the rest returns to O(³P)). With f = 0.15: P_OH ≈ 3 × 10⁶ molecule cm⁻³ s⁻¹ — consistent with modeled global OH production of order 10⁶–10⁷ cm⁻³ s⁻¹ (indicative).

Loss: OH reacts with CO (k ≈ 2.4 × 10⁻¹³ cm³ s⁻¹ at surface pressure, JPL pressure-corrected form k = 1.5 × 10⁻¹³(1 + 0.6·P_atm)), CH₄ (k ≈ 6.3 × 10⁻¹⁵), VOCs (isoprene k ≈ 1 × 10⁻¹⁰, the fastest common reactant), and is terminated by OH + NO₂ → HNO₃. For [CO] = 100 ppb (2.5 × 10¹² cm⁻³), pseudo-first-order loss to CO alone = 2.4 × 10⁻¹³ × 2.5 × 10¹² ≈ 0.6 s⁻¹; adding CH₄, VOCs, and HO₂/NO₂ pathways gives a total first-order loss L_OH ≈ 1–3 s⁻¹. Steady state [OH] = P/L ≈ 3 × 10⁶ / 2 ≈ **1.5 × 10⁶ molecule cm⁻³** — matching the canonical global-mean estimate (~10⁶, range 0.5–3 × 10⁶). This is why OH is called the atmosphere's detergent: its concentration is set by a tight production–loss balance, and small perturbations (water vapor, NOₓ, VOC mix) shift the whole oxidizing capacity.

### 19.4 Methane lifetime worked example

CH₄ + OH → CH₃ + H₂O dominates tropospheric methane loss: k(298 K) ≈ 2.45 × 10⁻¹² exp(−1775/298) ≈ 6.3 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹. Local lifetime τ = 1/(k[OH]): at [OH] = 1.5 × 10⁶ → τ = 1/(6.3 × 10⁻¹⁵ × 1.5 × 10⁶) = 1.06 × 10⁸ s ≈ 3.4 yr. But OH varies by ~factor 5 spatially and seasonally, and stratospheric loss adds ~15–20%: the *global mean* methane lifetime is ~9 yr — the textbook illustration that local steady-state estimates must be integrated over the real [OH] field (3-D models), not evaluated at a mean concentration (Jensen's inequality: ⟨1/[OH]⟩ ≠ 1/⟨[OH]⟩).

### 19.5 VOC oxidation chain — ozone yield worked example

Propene + OH → RO₂ + H₂O (k ≈ 3 × 10⁻¹², among the fastest alkenes). The RO₂ then reacts with NO: RO₂ + NO → NO₂ + HO₂ (or organic nitrate branch, ~10–30% for propene — flagged). Each NO → NO₂ conversion by peroxy radicals is followed by NO₂ photolysis → O₃. Counting the chain for one propene molecule (idealized, no nitrate branch):

1. OH + C₃H₆ → RO₂ + H₂O (consumes OH, produces RO₂)
2. RO₂ + NO → NO₂ + HO₂ (or → carbonyl + HO₂)
3. HO₂ + NO → OH + NO₂ (regenerates OH — chain propagation)
4. Each NO₂ + hν → NO + O → O₃: ~2–3 O₃ per VOC

Net approximate stoichiometry under NOₓ-rich conditions: **~2–5 O₃ per VOC molecule** (the "ozone yield" / O₃-VOC ratio used in airshed modeling; actual values depend on NOₓ level, VOC speciation, and nitrate-forming branches — indicative). This chain arithmetic is why VOC-limited regimes show *decreased* ozone when VOCs drop, while NOₓ-limited regimes show decreased ozone when NOₓ drops — opposite sensitivities, same equations.

### 19.6 Nighttime N₂O₅ chemistry — worked example

NO₃ radical (formed by NO₂ + O₃ → NO₃ + O₂, k ≈ 3.5 × 10⁻¹⁷, slow but steady) reacts NO₃ + NO₂ + M ⇌ N₂O₅ + M. At night N₂O₅ accumulates and is lost by (a) photolysis after sunrise (fast once j rises) and (b) heterogeneous hydrolysis on aerosol:

$$ \mathrm{N_2O_5 + H_2O(aerosol) \rightarrow 2\,HNO_3} $$

Typical night-time [N₂O₅] in polluted regions ~0.1–1 ppb; hydrolysis lifetime on aerosol ~10–60 min depending on aerosol water content and composition (indicative). Nitrate formed this way is a major component of fine particulate matter (NH₄NO₃) and of wet deposition — linking nighttime radical chemistry directly to PM₂.₅ health impacts and to nitrogen deposition budgets (D041 §19).

### 19.7 Ozone column — worked conversion

A 300 DU total column = 300 × 2.69 × 10¹⁶ = 8.07 × 10¹⁸ molecule cm⁻² of O₃. The total air column above is ~2.15 × 10²⁵ molecule cm⁻². If the ozone were spread uniformly through a 10 km-deep stratospheric layer, the equivalent mixing ratio would be:

$$ \chi_{O_3} = \frac{8.07\times10^{18}}{(2.15\times10^{25})(10^5\ \text{cm})}\approx \frac{8.07\times10^{18}}{2.15\times10^{30}} \approx 3.8\times10^{-6} \approx 3.8\ \text{ppm} $$

— the right order for the real stratospheric ozone layer (which is *not* uniform: it peaks ~10–20 ppmv near 25 km). This conversion is how column measurements (Dobson, satellite) connect to chemistry: catalytic cycles act on local number densities, while policy speaks in columns.

### 19.8 Ozone-hole chlorine budget — worked accounting

On PSC surfaces: ClONO₂ + HCl → Cl₂ + HNO₃ activates chlorine; Cl₂ + hν → 2Cl. Each Cl atom cycles: Cl + O₃ → ClO + O₂ (k ~1.2 × 10⁻¹¹); ClO + ClO + M → Cl₂O₂ + M; Cl₂O₂ + hν → Cl + ClO (or + O → Cl + ClO + O₂). Net: 2 O₃ → 3 O₂ per cycle with Cl/ClO conserved. ClO is removed mainly by ClO + NO₂ + M → ClONO₂ (deactivation) or ClO + HO₂ → HOCl → HCl; PSC surfaces both activate (via HCl + ClONO₂) and temporarily sequester HNO₃, shifting the Cl/ClO/ClONO₂ partitioning toward active forms. With cycle times of ~minutes and a polar spring lasting ~2 months, a single Cl atom can destroy on the order of 10⁵ O₃ molecules before deactivation — consistent with observed Antarctic lower-stratospheric ozone loss rates of tens of DU per day during September–October (order-of-magnitude; cf. WMO assessments). Recovery: the Montreal Protocol has driven stratospheric Cl below the ~1980 threshold in mid-latitudes; Antarctic recovery is expected ~2060–2070 (indicative; latest quadrennial assessments govern).

### 19.9 Cycle-budget check — NOₓ and HOₓ coupling

A consistency exercise worth internalizing: global NOₓ emissions ~ 40–60 TgN yr⁻¹ as NOₓ-N (anthropogenic ~60–70% + lightning ~20–30% + soils/biofuel; indicative). Atmospheric NOₓ lifetime ~hours–days near sources, ~1–2 days remote; oxidized to HNO₃ → wet/dry deposition ~ matches emission within uncertainties. HOₓ (OH+HO₂) is not a conserved reservoir — it is produced and destroyed in seconds — but the *integrated* OH reactivity determines the oxidizing capacity that converts emitted CO, CH₄, and VOCs to CO₂ and organic aerosol. These two budgets (NOₓ as a conserved-ish element cycling through HNO₃, HOₓ as a fast radical intermediate) frame essentially all tropospheric air-quality chemistry.

### 19.10 Integrated problems (answers in brief)

1. **Ozone production efficiency.** If j(NO₂) = 8 × 10⁻³ s⁻¹ and [NO₂] = 5 × 10¹⁰ cm⁻³, O₃ production from NO₂ photolysis alone = j[NO₂] ≈ 4 × 10⁸ molecule cm⁻³ s⁻¹ — but subtract O₃ loss to NO (k₁[NO][O₃]) and deposition; net production is typically ~10–50% of the gross term in polluted boundary layers.
2. **Aerosol lifetime.** An accumulation-mode aerosol (D ~ 300 nm) has dry deposition velocity ~0.1 cm s⁻¹ over land; for a 1 km boundary layer, τ ≈ H/v_d ≈ 10⁵ cm / 0.1 = 10⁶ s ≈ 12 days — consistent with observed aerosol lifetimes of ~1–2 weeks and their role as long-range transport vectors.
3. **N₂O₅ vs. NO₃ partitioning.** At 280 K, K_eq for NO₃+NO₂+M⇌N₂O₅ favors N₂O₅; at 298 K equilibrium shifts back — explaining why nitrate aerosol formation is a cold-season/high-latitude phenomenon.

## 20. Mechanism networks and radical coupling (v0.3 expansion)

§9 listed the reaction families; this section assembles them into the *networks* — the coupled radical propagation chains through which emissions become ozone, aerosol, and deposition. The organizing object is the catalytic cycle: a radical is regenerated each pass, so small radical concentrations control large fluxes.

### 20.1 The NOₓ–VOC–ozone network

Tropospheric ozone is not emitted (except stratospheric intrusion) — it is *synthesized* photochemically. The network has three interacting modules:

**(a) NOₓ photolysis module (the O₃ source).** NO₂ + hν (λ < 420 nm) → NO + O(³P); O(³P) + O₂ + M → O₃ + M. Every photon absorbed by NO₂ makes one O₃ — but only if the resulting NO is re-oxidized to NO₂ without consuming O₃. Bare NO + O₃ → NO₂ + O₂ (the "null cycle") returns NO₂ to photolysis and destroys the O₃ just made; net zero. Ozone production therefore requires a *peroxy-radical bridge*.

**(b) HOₓ/ROₓ propagation module (the NO→NO₂ converter).** OH + VOC → RO₂ + H₂O; RO₂ + NO → NO₂ + carbonyl/alkoxy; the alkoxy → HO₂; HO₂ + NO → OH + NO₂. The OH is regenerated — chain propagation. Each cycle converts one NO → NO₂ without touching O₃, so subsequent NO₂ photolysis adds a *net* O₃.

**(c) Termination module (the radical sinks).** OH + NO₂ + M → HNO₃ (removes both HOₓ and NOₓ); HO₂ + NO₂ → HO₂NO₂ (peroxynitric acid, thermally unstable below ~300 K — mostly decomposes back); OH + OH → H₂O₂; RO₂ + RO₂ → peroxides/cross-products → SOA precursors. Termination fixes the ozone production efficiency (OPE): net O₃ per NOₓ oxidized ≈ 3–12 depending on regime (indicative).

**Regime structure — the isopleth diagram.** Plotting O₃ against NOₓ and VOC emissions gives the classic ridge-shaped isopleths: on the VOC-limited side (high NOₓ), ozone increases with VOC and *decreases* with NOₓ (extra NO titrates O₃ via NO + O₃ → NO₂ and suppresses peroxy radical availability); on the NOₓ-limited side (low NOₓ), ozone increases with NOₓ. Most urban cores are VOC-limited; rural/remote areas NOₓ-limited. This bifurcation is why NOₓ-only control can *increase* ozone in VOC-limited regimes — the chemical basis of the weekend effect and of dual VOC/NOₓ control strategies.

**Organic nitrate branch.** RO₂ + NO has two channels: (i) → NO₂ + alkoxy (propagates the chain, makes O₃), (ii) → organic nitrate RONO₂ (terminates the radical chain AND removes NOₓ). For isoprene the nitrate yield is ~10% (range 5–15% across VOCs; flagged — JPL/IUPAC data), for aromatics higher (~30–40% for toluene-type). High-NOₓ urban plumes thus lose radical chains to PANs and nitroaromatics — these are also the SOA precursors: nitrophenols and oligomers measured in urban aerosol are the condensed-phase residue of this same network.

**PAN as a NOₓ reservoir.** Peroxyacetyl nitrate forms by CH₃C(O)O₂ + NO₂ + M ⇌ CH₃C(O)OONO₂ + M. PAN thermally decomposes back to NO₂ + peroxyacetyl within minutes–hours at warm temperatures (lifetime ~30 min at 298 K) but is stable for days in the cold upper troposphere — making it the primary mechanism by which boundary-layer NOₓ is exported to the free troposphere where it sustains ozone production aloft. PAN is the single most important "NOₓ taxi" in the atmosphere.

### 20.2 HOₓ propagation chains and H₂O₂

The HOₓ family (OH + HO₂) is the atmosphere's oxidant engine. Beyond §19.3's budget, the propagation chemistry:

- **CO oxidation:** OH + CO → CO₂ + H; H + O₂ → HO₂ (the H atom pathway converts OH→HO₂, one step).
- **VOC oxidation:** OH + RH → R + H₂O; R + O₂ → RO₂; RO₂ + NO → NO₂ + HO₂ (the alkoxy/HO₂ step). The HO₂ formed converts back to OH via HO₂ + NO → OH + NO₂ — so each VOC molecule processed regenerates one OH: the catalytic nature of the whole network.
- **H₂O₂ production and role:** HO₂ + HO₂ → H₂O₂ + O₂; H₂O₂ + hν → 2OH — a radical *storage* molecule: produced when HOₓ/HO₂ is high (polluted, high-NOₓ where OH is low?), photolyzed back to OH where light is strong. H₂O₂ is the dominant soluble oxidant in cloud droplets and drives aqueous SO₂ oxidation (§20.4).
- **Termination products:** OH + NO₂ → HNO₃ (the dominant HOₓ sink in polluted air); OH + CO → CO₂ is propagation (OH regenerated via H→HO₂→OH with NO). The ratio of propagation to termination events fixes the chain length — the number of VOC/CO molecules oxidized per OH radical — which sets how much ozone and SOA a given radical flux can make.

### 20.3 Nighttime NO₃–N₂O₅ network

After sunset NO₂ photolysis stops, but NO₃ radical forms steadily:

$$ \mathrm{NO_2} + \mathrm{O_3} \rightarrow \mathrm{NO_3} + \mathrm{O_2} \quad (k \approx 3.5\times10^{-17}\ \text{cm}^3\,\text{molecule}^{-1}\,\text{s}^{-1}) $$

NO₃ + NO → 2NO₂ (fast null reaction that suppresses NO₃ where NO is present — so NO₃ chemistry operates only downwind of sources or where NO has been titrated). NO₃'s fates: (i) photolysis at dawn (j(NO₃) ≈ 0.1 s⁻¹ at twilight — lifetime ~10 s); (ii) NO₃ + NO₂ + M ⇌ N₂O₅ + M; (iii) NO₃ + VOC → organic nitrates + HNO₃ (nighttime HNO₃ production). N₂O₅ accumulates overnight and is lost by hydrolysis on aerosol:

$$ \mathrm{N_2O_5} + \mathrm{H_2O(aerosol)} \rightarrow 2\,\mathrm{HNO_3} $$

plus reaction with halides (Cl⁻/Br⁻ in sea-salt aerosol → ClNO₂/BrNO₂ → next-morning radical release). This pathway is responsible for a substantial fraction of secondary inorganic aerosol (NH₄NO₃) nitrate in polluted regions — connecting the night-time radical network directly to PM₂.₅ and N deposition (§19.6, D041).

### 20.4 Sulfate aerosol formation network

Sulfate is the dominant fine-aerosol component globally. The network has three branches:

- **Gas-phase:** SO₂ + OH → HSO₃ → SO₃ → H₂SO₄ (minor, ~10–30% of sulfate depending on region).
- **Aqueous-phase in cloud droplets (major):** SO₂ dissolves as S(IV) (SO₂·H₂O/H₂SO₃ ⇌ H⁺ + HSO₃⁻ ⇌ 2H⁺ + SO₃²⁻); oxidants H₂O₂, O₃, NO₂ convert S(IV)→S(VI):

$$ \mathrm{HSO_3^-} + \mathrm{H_2O_2} \rightarrow \mathrm{SO_4^{2-}} + \mathrm{H^+} + \mathrm{H_2O} \tag{EQN-D043-20}$$

H₂O₂ is the most effective oxidant at typical cloud pH 3–5 (fast, no base catalysis needed); O₃ dominates at higher pH; transition-metal-catalyzed O₂ oxidation (Fe³⁺/Mn²⁺ in aerosol water) matters in polluted air. Check EQN-D043-20: LHS S1 H(1+2)=3? HSO₃⁻ has H1; H₂O₂ has H2 → H3; O: 3+2=5; charge −1. RHS SO₄²⁻ (O4, −2) + H⁺ (H1, +1) + H₂O (H2 O1) → H3, O5, charge −1 ✓. Balanced.

- **Heterogeneous on aerosol:** NO₂ + aerosol → HNO₃/surface nitrate; ClNO₂ formation from sea salt (Cl⁻ + NO₂ → ClNO₂) releases Cl atoms at sunrise — a radical *source* that couples the sulfur, nitrogen, and halogen networks.
- **DMS branch:** marine DMS (CH₃SCH₃) oxidizes via OH/NO₃/BrO → CH₃SO₃H (MSA) + SO₂ → sulfate aerosol; the CLAW hypothesis (DMS→CCN→cloud albedo feedback) remains unproven — recent work finds the DMS–aerosol–cloud link weaker than hypothesized (flagged; status: contested).

### 20.5 Mercury oxidation network

Elemental mercury Hg⁰ (lifetime ~6 months, global circulation) must be oxidized to Hg(II) before deposition:

- **Br-atom pathway (dominant in marine boundary layer):** Br + Hg⁰ → BrHg → + BrO/Br₂ → HgBr₂/HgBr → Hg(II). Bromine atoms come from sea-salt aerosol halogen activation (the same "bromine explosion" chemistry as §20.6/polar ozone): Br⁻ + OH/NO₃/O₃ → Br atoms on aerosol surfaces.
- **OH pathway:** OH + Hg⁰ → HgOH → products (minor globally but important in the free troposphere).
- **O₃ pathway:** O₃ + Hg⁰ (gas phase, slow) and O₃ + Hg⁰ (aqueous, faster) — the aqueous oxidation in cloud/aerosol water is significant for Hg(II) production.
- **Iodine pathway:** newly recognized — IO/I₂O₂ chemistry in coastal air can oxidize Hg⁰ (flagged; research frontier).

Hg(II) then partitions to particles (halide/sulfate association) or dissolves in cloud water → wet deposition → sediment methylation (D041 §20.1) — completing the atmospheric leg of the global mercury cycle that drives Minamata-type exposures far from sources.

### 20.6 Stratospheric Cl/Br networks — the ozone-hole engine in detail

§19.8 gave the ClO dimer cycle budget; the full network has more actors:

- **Activation on PSCs:** ClONO₂ + HCl → Cl₂ + HNO₃ (acid-catalyzed on ice/nitric-acid-trihydrate surfaces); Cl₂ + hν → 2Cl. BrONO₂ + HBr → BrCl + HNO₃ similarly. HNO₃ sequestration on PSCs removes NOₓ, preventing the deactivation reaction ClO + NO₂ → ClONO₂ — this coupling is *essential*: chlorine activation and NOₓ removal are the same surface chemistry.
- **ClO dimer cycle (dominant below ~20 km):** ClO + ClO + M → Cl₂O₂ + M; Cl₂O₂ + hν → Cl + ClO (or Cl₂O₂ + O → Cl + ClO + O₂); Cl + O₃ → ClO + O₂. Net 2O₃ → 3O₂. The Cl₂O₂ photolysis is the rate-limiting step — it requires visible light, which is why maximum ozone loss occurs near the top of the vortex edge where sunlight returns in spring.
- **ClO–BrO cycle:** ClO + BrO → Br + Cl + O₂ (the most efficient single-step cycle); Cl + O₃ → ClO; Br + O₃ → BrO. Net O₃ + O₃ → 3O₂ with one ClO and one BrO consumed per two O₃ — bromine is ~40–60× more efficient per atom than chlorine for ozone loss (flagged; comparative efficiency estimates vary 30–100×).
- **Deactivation:** ClO + NO₂ + M → ClONO₂ (re-forms reservoir); ClO + HO₂ → HOCl + O₂ → HCl via aerosol; ClO + ClO → Cl₂ + O₂ (minor). As the vortex warms in late spring, PSCs evaporate, HNO₃ returns, and chlorine re-sequesters — ending the ozone-loss season.
- **Br sources:** CH₃Br, halons (now controlled), and increasingly *very short-lived substances* (VSLS: brominated solvents, biogenic CHBr₃ from algae) that reach the stratosphere before degrading — a growing research area since VSLS are not covered by the Montreal Protocol's controlled list (flagged).

### 20.7 Worked example — ozone production efficiency

For a polluted plume: VOC reactivity dominated by alkenes/aromatics. Gross O₃ production = P(NO₂ photolysis) + P(peroxy+NO) − L(O₃+NO) − L(deposition). Take [NO₂] = 5 ppb (≈1.2×10¹¹ cm⁻³), j(NO₂) = 8×10⁻³ s⁻¹ → gross O₃ from NO₂ photolysis = 9.6×10⁸ cm⁻³ s⁻¹. The O₃ loss to NO under the same numbers, k₁[NO][O₃] with [NO] = 10 ppb (2.5×10¹¹), [O₃] = 40 ppb (9.8×10¹¹), k₁ = 2×10⁻¹⁴, would be ~4.9×10⁹ cm⁻³ s⁻¹ — exceeding production, which simply means these point values violate the photostationary state (§19.2): PSS constrains [NO]/[NO₂] ≈ j/(k₁[O₃]) ≈ 0.4, so realistic polluted-plume NO and NO₂ cannot both sit at those values simultaneously. Enforcing PSS, net O₃ production is the *peroxy-driven excess* of NO→NO₂ conversions over the null cycle; with peroxy NO-conversion flux ~10% of gross NO₂-photolysis rate, net O₃ ≈ 1×10⁸ cm⁻³ s⁻¹ → over a 6-h photochemical day ≈ 2×10¹² cm⁻³ ≈ 80 ppb — the right order for a polluted afternoon. The lesson (repeated from §19.5): PSS means the *difference* between NO₂-photolysis O₃ production and NO+O₃ loss is the peroxy-driven excess — ozone chemistry is a bookkeeping exercise on radical fluxes, not on gross rates.

### 20.8 Worked example — PAN lifetime vs. transport

PAN lifetime against thermal decomposition follows Arrhenius behavior with E_a ≈ 100–110 kJ mol⁻¹ (JPL-evaluated parameters; flagged — verify before quantitative use). The practical lifetimes: ~30–60 min at 298 K (summer boundary layer), ~hours at 283 K, days at 263 K, and weeks–months at 233 K (−40 °C free troposphere). Free-tropospheric PAN at −40 °C (233 K) persists ~months — long enough for intercontinental transport at jet-stream speeds (~200 m s⁻¹ → ~17,000 km per day). PAN thus carries boundary-layer NOₓ pollution to remote regions (e.g., North American emissions reaching Europe/Asia as PAN) — the mechanism behind "imported" ozone episodes observed far downwind of sources. Check consistency: τ(233 K)/τ(298 K) ≈ e^(10100(1/233−1/298)) ≈ e^(10100×9.4×10⁻⁴) ≈ e^9.5 ≈ 13,000× — consistent with the minutes→months span. (Flagged: use JPL-evaluated Arrhenius parameters for any quantitative work.)

### 20.9 Worked example — urban box-model dilution of a primary pollutant

A well-mixed urban airshed can be approximated as a box of area A and mixing depth H with first-order ventilation. Take a mid-sized city: A = 20 km × 20 km = 4 × 10⁸ m², H = 300 m → volume V = 1.2 × 10¹¹ m³. Annual NOₓ emission E ≈ 2000 t yr⁻¹ = 5.5 t d⁻¹ ≈ 5.5 × 10⁶ g d⁻¹. Assuming a ventilation (residence) time τ ≈ 12 h = 0.5 d, the steady-state mass in the box is M = E·τ = 2.75 × 10⁶ g; mean concentration = M/V = 2.3 × 10⁻⁵ g m⁻³. Expressed as NO₂ (M = 46 g mol⁻¹): 5.0 × 10⁻⁷ mol m⁻³ = 5.0 × 10⁻¹³ mol cm⁻³ → ×6.022 × 10²³ = 3.0 × 10¹¹ molecules cm⁻³. With total air number density ~2.5 × 10¹⁹ molecules cm⁻³, this is ≈ **12 ppb NOₓ** — the right order for an urban annual mean (real urban NO₂ means are ~20–50 ppb; the factor-of-two shortfall reflects the crude single-box assumption and excluded secondary formation). The scaling law is the useful output: concentration ∝ E·τ/V — halving emissions or doubling ventilation halves the burden, which is exactly why urban air-quality planning is expressed in emission inventories and ventilation corridors rather than in concentrations alone.

### 20.10 Worked example — SO₂→sulfate wet and dry deposition budget

For a polluted region emitting 100 t SO₂ d⁻¹ over a 400 km² airshed (A = 4 × 10⁸ m²): dry deposition flux J_dry = v_d·C. With a typical SO₂ deposition velocity v_d ≈ 0.5 cm s⁻¹ = 5 × 10⁻³ m s⁻¹ and mean SO₂ concentration C ≈ 10 µg m⁻³: J_dry = 5 × 10⁻³ × 10 µg m⁻² s⁻¹ = 0.05 µg m⁻² s⁻¹ ≈ 4.3 mg m⁻² d⁻¹ → over the airshed: 4.3 × 10⁻³ g m⁻² d⁻¹ × 4 × 10⁸ m² ≈ **1.7 t SO₂ d⁻¹ dry-deposited** (~2% of emissions — most SO₂ is oxidized to sulfate aerosol first). Wet deposition: with rainfall R = 5 mm d⁻¹ = 5 L m⁻² d⁻¹ and rain sulfate-S ≈ 2 mg L⁻¹ (typical polluted-region value, flagged): flux = 2 × 5 = 10 mg S m⁻² d⁻¹ → as SO₄²⁻ (~3× mass): ~30 mg SO₄ m⁻² d⁻¹ × 4 × 10⁸ m² ≈ **12 t SO₄ d⁻¹** — roughly an order of magnitude larger than dry deposition, which is why sulfate removal is dominated by precipitation scavenging in humid climates. The remaining ~85% of emitted sulfur either deposits downwind outside the airshed or returns via longer-range transport — the basis of transboundary pollution (acid rain) negotiations under the Convention on Long-range Transboundary Air Pollution.

### 20.11 Worked example — aerosol optical depth to radiative forcing

The direct radiative effect of a scattering aerosol layer is approximately linear in aerosol optical depth (AOD): ΔF_TOA ≈ −α·AOD, with α ≈ 20–30 W m⁻² per unit AOD for non-absorbing sulfate aerosol (clear-sky, overhead sun; flagged as a first-order coefficient — the real forcing depends on solar zenith, cloud overlap, and single-scattering albedo). For a regional haze event with AOD = 0.3: ΔF ≈ −25 × 0.3 ≈ **−7.5 W m⁻²** at the top of the atmosphere locally — comparable to the forcing of a doubling of CO₂ (~3.7 W m⁻²) but localized and short-lived. Globally averaged, Pinatubo's stratospheric sulfate veil produced a mean AOD of ~0.1 → ΔF ≈ −2.5 W m⁻², matching the observed global-mean cooling of ~0.3–0.5 °C over the following ~2 years (§20.14). The same linearity is why aerosol–cloud interactions (the indirect effect, where aerosols act as cloud condensation nuclei and increase cloud albedo) dominate the uncertainty in climate sensitivity: AOD→forcing is well constrained, but AOD→cloud response is not, and it contributes most of the spread in IPCC aerosol forcing estimates (AR6 effective radiative forcing from aerosols ≈ −1.1 W m⁻², uncertain by ~±0.5 W m⁻², flagged).

### 20.12 Case study — the Great Smog of London, December 1952

The Great Smog (5–9 December 1952) killed an estimated ~4,000 people in London (estimates range 3,000–12,000 depending on attribution; flagged). Chemically it was a perfect storm: a shallow temperature inversion trapped a mixture of coal smoke and SO₂ from domestic and industrial combustion beneath ~100–200 m of stable air for five days. Peak particulate and SO₂ concentrations reached several hundred µg m⁻³ sustained, with some measurements >1 mg m⁻³ SO₂ (flagged, historical records). The chemistry is instructive: SO₂ emitted under cool, humid, stagnant conditions oxidizes in fog droplets (catalyzed by Mn²⁺/Fe³⁺ and by H₂O₂) to H₂SO₄, generating hygroscopic sulfate aerosol that grows by condensation and coalescence — the same aqueous-phase pathway described in §20.4, here operating at extreme concentration. The aerosol was both the toxicant (deep-lung deposition of acidic sulfate particles, ~50% of deaths attributed to cardiorespiratory causes in the elderly) and the visibility reducer (the "smog" itself, from smoke + fog). The policy consequence was the UK Clean Air Act 1956, which mandated smokeless fuels in urban areas — arguably the most successful air-pollution regulation in history, cutting London's SO₂ and particulate emissions by >80% within a decade and preventing recurrence of smog-mortality events. The case remains the template for "acute exposure event" risk assessment: short duration, extreme concentration, vulnerable population, and a regulatory fix targeting the source rather than the chemistry.

### 20.13 Case study — Los Angeles photochemical smog

Los Angeles smog is the canonical example of *secondary* pollutant formation: the primary emissions (NOₓ from vehicles, VOCs from fuel and solvents) are relatively benign; the hazard is created in situ by sunlight-driven chemistry. The mechanism network (§20.1) operates in VOC-limited regime: NO₂ photolyzes (j ≈ 8 × 10⁻³ s⁻¹) to produce O₃; VOC oxidation produces peroxy radicals (HO₂, RO₂) that convert NO→NO₂ without consuming O₃, so each cycle produces net O₃; isopleth analysis shows LA is on the VOC-sensitive side of the ridge line, meaning VOC controls dominate over NOₓ controls in the basin. Historical ozone peaks reached ~0.5 ppm (500 ppb) in the 1950s–1960s — roughly 3–5× today's peak ~8-hour values of ~0.10–0.15 ppm (flagged, trends vary by site and year). PAN was first identified in LA smog in the 1950s and remains a marker of aged photochemical processing. The quantitative signature is the weekday/weekend effect: weekend NOₓ drops more than VOC (because NOₓ is more traffic-dependent than the VOC mix including solvents), and because LA is VOC-limited, *ozone can paradoxically rise on weekends* — a real observed phenomenon explained quantitatively by isopleth geometry. This regime dependence is why the same emission reduction produces different outcomes in VOC-limited (LA, Houston) vs. NOₓ-limited (rural, downwind) areas — the core lesson of atmospheric chemistry for air-quality management.

### 20.14 Case study — Mount Pinatubo 1991: a stratospheric perturbation experiment

The June 1991 eruption of Mount Pinatubo injected ~15–20 Mt SO₂ (estimates vary; flagged) into the stratosphere at ~18–25 km altitude — roughly 10–50× the annual flux from OCS oxidation (§20.16). The SO₂ oxidized to H₂SO₄ aerosol over weeks–months, producing a global stratospheric aerosol veil with peak AOD ~0.1–0.15 that persisted ~2–3 years. Three distinct chemical consequences are documented: (i) **radiative** — the scattering veil reduced global-mean surface solar flux by ~3–4% and produced ~0.3–0.5 °C global cooling (§20.11), with stratospheric *warming* of ~0.5–1 °C because the aerosol absorbed terrestrial IR; (ii) **heterogeneous ozone chemistry** — the sulfate surfaces provided sites for N₂O₅ hydrolysis and ClONO₂ + HCl reactions that activated chlorine, accelerating ozone loss; mid-latitude stratospheric ozone decreased measurably (~several percent, flagged) and the eruption complicated interpretation of the ongoing ozone-hole recovery; (iii) **dynamical** — the aerosol heating perturbed stratospheric circulation (the Brewer–Dobson circulation strengthened transiently). Pinatubo is the best-observed volcanic perturbation in the satellite era and serves as the empirical anchor for stratospheric aerosol geoengineering proposals — and as the cautionary example that any deliberate injection would replicate the ozone-chemistry side effect, not just the cooling.

### 20.15 Worked example — N₂O₅ heterogeneous uptake on aerosol

N₂O₅ is the nocturnal NOₓ reservoir whose hydrolysis on aerosol surfaces removes nitrogen oxides. The first-order loss rate constant for uptake is k = γ·ω·(A/V)/4, where γ is the uptake coefficient, ω the mean molecular speed, and A/V the aerosol surface area per unit volume. For N₂O₅ (M = 108 g mol⁻¹) at 298 K, ω = √(8RT/πM) ≈ 242 m s⁻¹ = 2.42 × 10⁴ cm s⁻¹. Take polluted-boundary-layer aerosol: 10 µg m⁻³ of sulfuric-acid aerosol at r = 0.1 µm gives particle number n ≈ 1.6 × 10⁹ m⁻³ and surface area A/V ≈ 2.0 × 10⁻⁶ cm⁻¹ (order-of-magnitude; flagged — real A/V depends on size distribution). With γ(N₂O₅ on H₂SO₄) ≈ 0.05 (reported range 0.02–0.1, flagged): k ≈ 0.05 × (2.42 × 10⁴/4) × 2.0 × 10⁻⁶ ≈ **6 × 10⁻⁴ s⁻¹** → lifetime τ ≈ 28 min. Over a 10-h night this removes ~most of the N₂O₅ that forms, converting NO₃ + NO₂ → 2 HNO₃ — the dominant nighttime NOₓ sink in polluted regions. The chemistry matters because it links particle loading to NOₓ lifetime: more aerosol → faster N₂O₅ hydrolysis → shorter NOₓ lifetime → less next-morning O₃ and HNO₃ deposition. This is why aerosol–NOₓ coupling is a first-order term in air-quality models and why reducing sulfate precursor emissions (SO₂) can have non-intuitive effects on nitrate aerosol and ozone.

### 20.16 Worked example — OCS as the stratospheric sulfur budget

Carbonyl sulfide (OCS) is the dominant *natural* source of stratospheric sulfate aerosol: it has no significant tropospheric sink (lifetime ~50–70 yr, mainly stratospheric OH oxidation and ocean uptake), so it mixes uniformly to the stratosphere where it oxidizes to SO₂ then H₂SO₄. The budget check: tropospheric OCS ≈ 0.5 ppb → mass ≈ 0.5 × 10⁻⁹ × (mass of atmosphere ≈ 5.15 × 10¹⁸ kg) × (M_OCS/M_air ≈ 60/29 ≈ 2.07 for mass mixing? more precisely moles: n_OCS = 0.5e-9 × 1.77e20 mol air ≈ 8.9e10 mol ≈ 5.3 × 10¹² g OCS) → ~5 Tg OCS ≈ **~2.6 Tg S**. With a ~60-yr lifetime the implied source ≈ 0.04 Tg S yr⁻¹ — this is far below the ~1 Tg S yr⁻¹ needed to sustain the background stratospheric aerosol layer (~0.3–0.5 Tg S in the stratosphere with ~1-yr residence), indicating that OCS alone under-predicts the background sulfate budget and that additional sources (tropospheric SO₂ injection, volcanic degassing, CS₂ oxidation) contribute substantially. The discrepancy is itself diagnostic: it shows the stratospheric sulfur budget is not closed by OCS alone, and that anthropogenic SO₂ that reaches the stratosphere (mostly via tropical convection) adds a perturbation on top. The Pinatubo comparison (§20.14) puts the scale in perspective: one eruption injected ~15–20 Mt SO₂ ≈ 7–10 Tg S — roughly **200× the annual OCS source** — yet produced only a ~2–3 yr perturbation because stratospheric aerosol residence is ~1 yr and the source is transient.

### 20.17 Integrated quantitative problems (answers in brief)

1. **Box model:** If a city's NOₓ emission doubles but ventilation time halves (e.g., a traffic-management change plus meteorology), what happens to mean concentration? *Answer:* C ∝ E·τ → 2 × 0.5 = unchanged — emission and ventilation effects are degenerate in a single-box model, which is why real air-quality forecasting needs 3-D CTMs.
2. **Deposition:** Using §20.10 parameters, what rainfall rate would make wet deposition equal dry deposition? *Answer:* wet flux per area = R(L/m²/d) × 2 mg/L = 10 mg/m²/d at R=5; dry = 4.3 mg/m²/d → R ≈ 2.2 mm/d — below that, dry deposition dominates in this illustrative case.
3. **AOD forcing:** What AOD gives −3.7 W m⁻² (CO₂-doubling equivalent)? *Answer:* AOD ≈ 3.7/25 ≈ 0.15 — the Pinatubo veil (AOD ~0.1) was ~2/3 of a CO₂-doubling forcing but lasted only ~2 yr.
4. **N₂O₅:** How does k change if aerosol surface area doubles (same γ)? *Answer:* k doubles → τ halves to ~14 min — particle loading controls nighttime NOₓ removal rate linearly.

## 21. Synthesis, glossary, and bibliography

Atmospheric chemistry is the study of a vast, coupled, reacting system spanning molecular radicals to global circulation. Key competencies: photolysis rate calculations, radical chain mechanisms, gas–particle partitioning, aerosol microphysics, and integration into chemical-transport models. The field has achieved major policy successes (ozone layer protection) while confronting persistent challenges (air pollution, climate forcing).

**Glossary:**

- **Aitken mode:** aerosol mode ~30–100 nm diameter.
- **CCN:** cloud condensation nucleus.
- **CFC:** chlorofluorocarbon (long-lived stratospheric ozone depletors).
- **CTM:** chemistry-transport model.
- **DU:** Dobson unit for ozone column (2.69×10¹⁶ molecules cm⁻²).
- **ERF:** effective radiative forcing.
- **GWP/GTP:** global warming potential / global temperature potential.
- **HOₓ:** OH + HO₂ radical family.
- **HNO₃:** nitric acid (major N sink in troposphere).
- **j-value:** photolysis rate coefficient (s⁻¹).
- **N₂O₅:** dinitrogen pentoxide (nighttime NOₓ reservoir).
- **NOₓ:** NO + NO₂ (+ peroxyacyl nitrates sometimes included).
- **PSC:** polar stratospheric cloud (surface for Cl activation).
- **RO₂:** peroxy radical family.
- **SOA:** secondary organic aerosol.
- **VOC:** volatile organic compound.

**Selected bibliography:**

- Seinfeld & Pandis, *Atmospheric Chemistry and Physics*, 3rd ed., Wiley.
- Jacob, D. J., *Introduction to Atmospheric Chemistry*, Princeton.
- Brasseur, G. P. & Solomon, S., *Aeronomy of the Middle Atmosphere*, Springer.
- JPL Publication 19-5 (Burkholder et al., "Chemical Kinetics and Photochemical Data for Use in Atmospheric Studies").
- IUPAC Task Group on Atmospheric Chemical Kinetic Data Evaluations.
- IPCC Assessment Reports (AR6, 2021) for radiative forcing and atmospheric composition.
- WMO/UNEP Scientific Assessment of Ozone Depletion (quadrennial).
- Atkinson et al. IUPAC evaluations of organic reaction kinetics.
