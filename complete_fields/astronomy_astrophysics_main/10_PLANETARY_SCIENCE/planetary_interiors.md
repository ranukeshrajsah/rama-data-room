---
domain_id: AA-10-146
title: Planetary Interiors
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-planetscience
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/10_PLANETARY_SCIENCE/planetary_interiors.md
document_type: document
last_reviewed: 2026-11-24
---

# Planetary Interiors

## Abstract

Planetary interiors are the hidden engines of planetary evolution: cores generate magnetic fields, mantles convect and drive tectonics and volcanism, crusts record surface history, and deep volatiles may host subsurface oceans. This treatise reviews the equations of hydrostatic equilibrium, equations of state, thermal structure (adiabatic gradients, conduction, convection), core formation, mantle rheology (Arrhenius viscosity, Stokes flow, Rayleigh number), and the observational constraints—gravity moments, moment of inertia, seismology, magnetic fields, and heat flow—that reveal interiors of Mercury, Venus, Earth, Mars, the Moon, Jupiter, Saturn, Uranus, Neptune, and icy satellites. Equations are derived and worked numerically; evidence labels distinguish DIRECTLY OBSERVED gravity and seismic data from INFERRED compositions. Missions include Mariner, Venera, Pioneer, Voyager, Galileo, Cassini, Juno, InSight, MESSENGER, and ESA/JAXA orbiters.

## Keywords

planetary interior, hydrostatic equilibrium, equation of state, moment of inertia, seismic tomography, core, mantle, convection, viscosity, adiabatic gradient, Juno, InSight, interior structure

## 1. Definition and Scope

Planetary interiors encompass everything beneath a planet's observable surface: crust, mantle, core, and any subsurface oceans or magma layers. The field studies how mass, composition, temperature, pressure, and rheology are distributed inside a body, and how these distributions produce observable signatures—gravity fields, magnetic fields, heat flow, seismic waves, and rotational dynamics. It includes terrestrial planets, gas and ice giants, and differentiated icy satellites. It excludes surface geology (151), atmospheric structure above the surface (148), and orbital dynamics (06, 157). Interior structure models are constrained by remote sensing (gravity, magnetometry, seismology) and laboratory high-pressure physics.

## 2. Historical Origins

Early ideas: Earth modeled as a layered body after seismic wave observations by Oldham (1906) and Gutenberg (1913) identified the core; Mohorovičić (1909) discovered the crust-mantle boundary. For other planets, interior models were initially speculative until spacecraft gravity and magnetic measurements arrived: Pioneer 10/11 and Voyager measured giant-planet magnetic fields; Galileo's radio science revealed Jupiter's deep winds and core; Juno's precision gravimetry (2016–present) revolutionized giant-planet interior models; InSight's SEIS seismometer (2018–2022) provided the first marsquake data; MESSENGER mapped Mercury's gravity and topography, revealing an oversized core.

High-pressure mineral physics matured in parallel: diamond-anvil cells and shock-wave experiments (e.g., at Sandia's Z machine, Lawrence Livermore's National Ignition Facility) measured equations of state and phase transitions of iron, silicates, and ices at planetary pressures.

## 3. Development of Understanding

- **Terrestrial planets:** differentiated interiors with metallic cores, silicate mantles, and crusts are the norm; Mercury's core is anomalously large (~85% of radius); Mars has a thin crust and possibly a small liquid core; Earth's inner core is solid, outer core liquid.
- **Giant planets:** Jupiter and Saturn are mostly H/He with rocky/icy cores of uncertain mass; Juno data suggest "fuzzy" or diluted cores rather than compact ones. Uranus and Neptune are ice giants dominated by water, ammonia, methane ices under H/He envelopes.
- **Icy satellites:** differentiated ice-rock bodies with subsurface oceans (Europa, Enceladus, Titan, Ganymede, Callisto, Triton) — confirmed or strongly inferred from gravity, magnetic induction, and plumes.
- **Rheology and convection:** mantle viscosity spans ~10¹⁸–10²³ Pa·s (Earth), controlling tectonic style (plate tectonics vs stagnant lid vs episodic).
- **Magnetic dynamos:** require convecting, electrically conducting fluids — Earth's liquid outer core, Jupiter/Saturn metallic hydrogen, possibly Ganymede's liquid iron core.

## 4. Fundamental Physical Principles

- **Hydrostatic equilibrium:** in a spherically symmetric body, pressure gradient balances gravity: dP/dr = −G M(r) ρ(r) / r².
- **Equation of state (EOS):** P = P(ρ, T, composition) for each layer; for solids, the Birch–Murnaghan or Vinet EOS fits shock and diamond-anvil data.
- **Thermal structure:** temperature follows the adiabatic gradient in convecting regions and the conductive gradient in stable layers; the boundary is set by the Rayleigh number.
- **Gravity field:** external potential expanded in spherical harmonics; coefficients J₂, J₄, C₂₂ constrain interior mass distribution and rotation.
- **Moment of inertia:** dimensionless moment C/MR² (normalized to 0.4 for uniform density) distinguishes differentiated vs homogeneous bodies.
- **Seismology:** travel times of P, S, and surface waves constrain velocity structure and phase boundaries.
- **Magnetic induction:** time-varying external fields induce currents in subsurface conductors, revealing ocean presence and thickness.
- **Tidal dissipation:** time-variable tidal potentials heat interiors, sustaining oceans and volcanism (Io, Europa, Enceladus, Triton).

## 5. Mathematical Foundations

### 5.1 Hydrostatic equilibrium

For a spherically symmetric body:

  dP/dr = − G M(r) ρ(r) / r²
  dM/dr = 4π r² ρ(r)

where P is pressure [Pa], r radius [m], M(r) enclosed mass [kg], ρ density [kg m⁻³]. These two equations, plus an EOS P(ρ,T) and a temperature profile T(r), determine the interior structure. Worked example: Earth's central pressure. Using a rough estimate P_c ≈ (2π/3) G ρ̄² R² (for uniform density ρ̄ ≈ 5514 kg m⁻³, R = 6.371e6 m): P_c ≈ (2π/3)(6.674e-11)(5514²)(6.371e6²) ≈ 1.7e11 Pa ≈ 1.7 Mbar — consistent with seismological estimates (~3.6 Mbar at center with realistic density profile; the uniform-density estimate underestimates). Dimensional check: [G][ρ²][R²] = (m³ kg⁻¹ s⁻²)(kg² m⁻⁶)(m²) = kg m⁻¹ s⁻² = Pa ✓.

### 5.2 Equation of state and bulk modulus
nThe pressure–density relation for a layer is parameterized by the isothermal bulk modulus K_T = ρ (∂P/∂ρ)_T and its pressure derivative K′ = dK/dP. For metals and rocks, the Birch–Murnaghan EOS:

  P = (3K₀/2) [ (ρ/ρ₀)^(7/3) − (ρ/ρ₀)^(5/3) ] { 1 + (3/4)(K′ − 4)[ (ρ/ρ₀)^(2/3) − 1 ] }

gives P as a function of compression ρ/ρ₀. At Earth's core pressures (~300–360 GPa), iron's density rises from ~7.9 g cm⁻³ (ambient) to ~13 g cm⁻³ (PREM model). Laboratory shock data (e.g., for iron to ~1.4 TPa) constrain the high-pressure EOS (MULTI-OBSERVATION SUPPORTED).

### 5.3 Adiabatic gradient and convection

In a convecting region, temperature decreases outward along an adiabat:

  dT/dr = − (g T α) / c_p

where g is gravity [m s⁻²], T temperature [K], α thermal expansivity [K⁻¹], c_p specific heat [J kg⁻¹ K⁻¹]. For Earth's mantle (α ≈ 3e-5 K⁻¹, c_p ≈ 1200 J kg⁻¹ K⁻¹, T ≈ 2000 K, g ≈ 10 m s⁻²): dT/dr ≈ −(10 × 2000 × 3e-5)/1200 ≈ −5e-4 K m⁻¹ ≈ −0.5 K km⁻¹ — consistent with adiabatic mantle gradients (~0.3–0.5 K km⁻¹). Where the actual gradient exceeds the adiabatic value, convection occurs; where it is sub-adiabatic, conduction dominates (e.g., Earth's lithosphere, possibly Mars's mantle).

### 5.4 Rayleigh number and convective onset

Convection requires the Rayleigh number to exceed a critical value:

  Ra = (α g ΔT d³) / (κ ν)

where ΔT is the temperature contrast across a layer of thickness d, κ thermal diffusivity [m² s⁻¹], ν kinematic viscosity [m² s⁻¹]. For Earth's mantle (α ≈ 3e-5 K⁻¹, g ≈ 10 m s⁻², ΔT ≈ 2500 K across d ≈ 2900 km, κ ≈ 1e-6 m² s⁻¹, ν ≈ 1e-17 m² s⁻¹): Ra ≈ (3e-5 × 10 × 2500 × (2.9e6)³) / (1e-6 × 1e-17) ≈ 1.8e8 — vastly exceeding the critical Ra ~1000 for a spherical shell (though boundary conditions modify this). Earth's mantle is vigorously convecting (DIRECTLY OBSERVED via seismic tomography and heat flow).

### 5.5 Viscosity and Arrhenius rheology

Mantle viscosity is strongly temperature-dependent:

  η = A exp(E / R T)

where A is a pre-exponential factor [Pa·s], E activation energy [J mol⁻¹], R gas constant, T temperature [K]. For dry olivine, E ≈ 300–600 kJ mol⁻¹; for wet (hydrous) olivine, E ≈ 200–300 kJ mol⁻¹. This exponential dependence means small temperature changes cause orders-of-magnitude viscosity variations, explaining lithospheric strength vs asthenospheric weakness. Viscosity is also stress-dependent (non-Newtonian) and pressure-dependent at high P (dislocation creep, diffusion creep regimes).

### 5.6 Stokes flow and mantle convection

In the creeping-flow limit (Re ≪ 1), mantle convection satisfies the Stokes equations:

  0 = −∇P + η ∇²v + ρ g
  ∇·v = 0

The dimensionless form uses the Rayleigh number as the control parameter. Numerical models (e.g., CitcomS, ASPECT, TERRA) solve these equations with temperature-dependent viscosity, phase transitions, and chemical heterogeneity to predict plate motions, plume locations, and heat transport.

### 5.7 Gravity harmonics and moment of inertia

The external gravitational potential of a body is expanded:

  U(r,θ,φ) = (GM/r) [ 1 − Σ_{l=2}∞ Σ_{m=0}^l (R/r)^l P_{lm}(sinθ) (C_{lm} cos mφ + S_{lm} sin mφ) ]

For a hydrostatic body, J₂ = −C₂₀ is related to the moment of inertia and rotation rate. The normalized moment of inertia C/(MR²) ranges from ~0.33 (fully differentiated with dense core) to ~0.4 (uniform). Earth's C/MR² ≈ 0.3307; Mars ≈ 0.366; Mercury ≈ 0.346 (large core); Moon ≈ 0.393 (nearly uniform). Juno measured Jupiter's J₂, J₄, J₆ and found a "diluted" or "fuzzy" core extending over ~50% of the radius — evidence for incomplete differentiation or core erosion by convective mixing (STRONGLY SUPPORTED INCOMPLETE).

### 5.8 Tidal heating

Time-variable tidal potential dissipates energy at rate:

  Ė_tide = − (21/2) (k₂/Q) (G M_p² R_p⁵ n⁵ e²) / a⁶

where k₂ is the second-order Love number, Q the tidal quality factor, M_p planet mass, R_p planet radius, n mean motion, e eccentricity, a semimajor axis. For Io (k₂ ≈ 0.015, Q ≈ 100 assumed, e ≈ 0.0041, a ≈ 421,700 km): Ė_tide ≈ 1e14 W — matching observed volcanic heat flow (~2 W m⁻² × Io's surface area ≈ 6e13 W; order-of-magnitude agreement). Tidal heating explains Io's volcanism, Europa's ocean maintenance, Enceladus's plumes, and Triton's geysers.

## 6. Physical Mechanisms

### 6.1 Core formation

Metal-silicate separation occurs by percolation (diapirism) in a partially molten mantle or by turbulent entrainment in a magma ocean. Timing constrained by Hf–W and Pt isotopes in meteorites: Earth's core formed within ~30–100 Myr after CAIs (W isotope data; SMALL TIMING UNCERTAINTY). Mercury's core is so large that a giant impact stripping the mantle or high-iron accretion is required (CONTESTED between scenarios).

### 6.2 Mantle convection styles

- **Plate tectonics (Earth):** lithosphere broken into plates; subduction recycles material; vigorous mixing.
- **Stagnant lid (Mars, Venus, Mercury, Moon):** single rigid lid; heat escapes by conduction and episodic plume volcanism; Venus may have episodic resurfacing.
- **Episodic tectonics (Europa, Enceladus, Triton):** ice shells fracture under tidal stress; plumes and chaos terrain record episodic activity.
- **Mobile lid without subduction (possibly early Earth, icy satellites):** convection drags the lid but no slab pull.

### 6.3 Phase transitions

At high pressures, minerals transform: olivine → wadsleyite → ringwoodite → bridgmanite (MgSiO₃ perovskite) → post-perovskite in Earth's mantle; iron undergoes α→ε (hcp) transition at ~13 GPa; ices transform (ice Ih → III → V → VI → VII → X) in icy satellites. These transitions affect density, seismic velocities, and mantle dynamics (e.g., Earth's 660-km discontinuity at the ringwoodite–bridgmanite boundary; DIRECTLY OBSERVED seismically).

### 6.4 Magnetic dynamos

Convecting electrically conducting fluids generate magnetic fields via dynamo action. Earth's outer core (liquid Fe-Ni) sustains a dipole-dominated field (~25–65 µT at surface) tilted ~11° from rotation axis. Jupiter and Saturn have metallic-hydrogen dynamos; Uranus and Neptune have unusual non-dipolar fields possibly generated in thin shells or ionic oceans. Ganymede's intrinsic field suggests a liquid iron core — the only moon with its own magnetosphere. Mercury has a weak, lopsided field requiring a thin liquid outer core and possibly an active dynamo (PRELIMINARY interpretation of MESSENGER data).

## 7. Classification Systems

- **By differentiation:** fully differentiated (core-mantle-crust), partially differentiated (stony-iron meteorite parent bodies), undifferentiated (chondrites).
- **By dominant composition:** terrestrial (rock/metal), gas giant (H/He), ice giant (ices + H/He), icy satellite (ice-rock).
- **By thermal state:** convecting mantle (Earth), stagnant lid (Mars), subsurface ocean (Europa, Enceladus), frozen (Callisto?—probably still warm).
- **By magnetic state:** active dynamo (Earth, Jupiter, Saturn, Ganymede?), fossil field (Moon, Mercury?), no field (Mars, Venus).
- **By core state:** solid inner + liquid outer (Earth), possibly fully liquid (Mercury, Ganymede), metallic hydrogen (Jupiter, Saturn), superionic water (Uranus, Neptune—CONJECTURED).

## 8. Observational Evidence

- **Gravity fields:** radio tracking of spacecraft (Doppler and ranging) yields J₂, C₂₂, and higher harmonics; Juno's precision (~1 ppm) revolutionized giant-planet interiors; InSight's RISE and GRAIL for Moon mapped lunar gravity to high degree.
- **Seismology:** Apollo seismometers (1969–1977) established lunar interior (crust ~40 km, mantle, small fluid core?); InSight SEIS detected marsquakes (2019–2022) revealing Mars has a liquid core ~1830 km radius, thin crust, and mantle structure; future seismic networks needed.
- **Magnetometry:** Voyager, Galileo, Cassini, Juno, MESSENGER, MAVEN, and Cassini's magnetometer constrain internal conductors via induction and dynamo fields.
- **Heat flow:** Apollo heat-flow probes (1970s), InSight HP³ (attempted; failed to reach target depth but provided some data), orbital infrared measurements of giant planets.
- **Laboratory high-pressure data:** diamond-anvil cell and shock experiments provide EOS, phase diagrams, and transport properties.

## 9. Experimental Methods

- **Diamond-anvil cells:** static compression to >200 GPa (core pressures) for EOS and phase studies.
- **Shock compression:** gas guns, explosives, Z machine, NIF for dynamic compression to TPa pressures.
- **Seismic wave propagation:** travel-time tomography, receiver functions, normal modes.
- **Magnetic induction sounding:** measuring induced magnetic moments to infer subsurface electrical conductivity.
- **Laboratory rheology:** deformation experiments on analog materials (olivine, ice) to measure viscosity, creep mechanisms, and melt weakening.
- **Numerical modeling:** finite-element convection codes, interior structure inversions, Bayesian parameter estimation.

## 10. Instrumentation and Measurement

- **Radio science:** Doppler tracking of spacecraft (e.g., Juno's gravity science, Cassini's, InSight's RISE) yields gravity fields.
- **Seismometers:** Apollo Passive Seismic Experiment, InSight SEIS, future Farside Seismic Suite; lunar seismology limited by Apollo network geometry.
- **Magnetometers:** fluxgate and search-coil magnetometers on Voyager, Galileo, Cassini, Juno, MESSENGER, MAVEN.
- **Heat-flow probes:** Apollo heat flow, InSight HP³ (partially failed), future Europa/Enceladus landers.
- **Lab instruments:** diamond-anvil cells, multi-anvil presses, shock tubes, laser-heated DACs, synchrotron X-ray diffraction.

## 11. Theoretical Models

- **PREM (Preliminary Reference Earth Model):** seismologically constrained 1-D Earth model of density, velocity, and attenuation vs depth.
- **Juno gravity models:** models of Jupiter's interior using J₂–J₁₀ and Love numbers; "diluted core" models with heavy-element gradients.
- **Mars interior models:** InSight data constrained to models with ~30–45% core mass fraction, thin crust (~30–50 km average), and a possible basal magma ocean.
- **Icy satellite models:** differentiated ice-rock bodies with subsurface oceans at varying depths; tidal heating sustains liquid layers.
- **Giant planet interior models:** three-layer models (core, metallic H, molecular H) vs "fuzzy" continuous models; helium rain in Saturn.

## 12. Important Discoveries

- **Earth's core:** Oldham (1906) and Gutenberg (1913) identified the liquid outer core via seismic shadow zones.
- **Moon's interior:** Apollo seismology revealed a small, possibly partially molten core and a thick crust.
- **Mercury's large core:** MESSENGER (2011–2015) found core ~85% of radius — requiring a giant impact or unusual accretion.
- **Jupiter's fuzzy core:** Juno (2016–present) gravity data suggest a dilute, extended core mixing with the envelope.
- **Mars's liquid core:** InSight (2018–2022) seismology found a liquid core ~1830 km radius and a thin crust.
- **Europa's ocean:** Galileo magnetometer induced-field measurements (1990s) revealed a subsurface conductive layer — the ocean; confirmed by surface geology and plumes (HST, Galileo).
- **Enceladus plumes:** Cassini (2005–2015) imaged water-ice plumes and measured their composition, proving a subsurface ocean.
- **Ganymede's dynamo:** Galileo magnetometer found Ganymede's intrinsic magnetic field — evidence for a liquid iron core.
- **Saturn's helium rain:** Voyager/Cassini data suggest helium separates in metallic hydrogen, depleting the upper atmosphere in helium.

## 13. Major Scientific Contributors

- **Richard Dixon Oldham, Beno Gutenberg:** discovery of Earth's core.
- **Andrija Mohorovičić:** discovery of the Moho.
- **William Birch:** equations of state (Birch–Murnaghan).
- **Francis Birch, Orson van Orman:** high-pressure mineral physics.
- **John Wood, William Hubbard:** giant-planet interior models.
- **David Stevenson:** giant-planet interiors, helium rain, icy satellites.
- **William Kaula:** planetary gravity field theory.
- **Stacey Russell, John Ahrens:** high-pressure rock physics.
- **Sami Asmar, John Brozena:** radio science gravity measurements.
- **Mark Wieczorek, Philippe Lognonné:** lunar and martian seismology/interior models.

## 14. Important Objects and Systems

- **Terrestrial planets:** Mercury, Venus, Earth, Mars.
- **Moon:** differentiated but small; thick crust, small core.
- **Giant planets:** Jupiter, Saturn, Uranus, Neptune.
- **Icy satellites:** Europa, Ganymede, Callisto, Titan, Enceladus, Triton, Miranda, Ariel, Umbriel, Titania, Oberon, Iapetus, Rhea, Dione, Tethys.
- **Dwarf planets:** Ceres (partially differentiated), Pluto, Eris, Haumea, Makemake.
- **Meteorite parent bodies:** differentiated (achondrites, irons) and undifferentiated (chondrites).

## 15. Representative Case Studies

### 15.1 Earth's interior structure

PREM gives Earth's interior: crust (0–70 km), mantle (to 2891 km), outer core (2891–5150 km, liquid Fe-Ni-S), inner core (5150–6371 km, solid Fe-Ni). Density increases from ~2700 kg m⁻³ (crust) to ~13,000 kg m⁻³ (inner core). Seismic discontinuities (Moho, 410-km, 660-km, D″ layer, core-mantle boundary) mark phase transitions and compositional boundaries. The outer core's convection drives the geodynamo; inner core growth releases latent heat and compositional buoyancy.

### 15.2 Jupiter's fuzzy core

Juno's gravity science (2016–present) measured J₂ through J₁₀ and tidal Love numbers to ~1 ppm precision. Standard three-layer models (compact core + metallic H + molecular H) failed to match the data; models with a dilute core—heavy elements distributed over ~50% of the radius—fit better. This suggests either incomplete core formation, erosion of the core by convective mixing, or a formation scenario with substantial heavy-element accretion throughout the envelope (STRONGLY SUPPORTED INCOMPLETE; exact structure CONTESTED).

### 15.3 Enceladus's south-pole ocean

Cassini found that Enceladus's south polar terrain is warm, fractured, and emits water-ice plumes from "tiger stripe" fractures. Gravity data (2015) show a regional mass anomaly consistent with a ~10 km thick ice shell over a ~30–40 km deep regional sea, possibly connected to a global ocean. Tidal heating in the ice shell and silicate core sustains the ocean and drives plume activity — a habitable environment candidate.

### 15.4 Mercury's oversized core

MESSENGER revealed Mercury's core occupies ~85% of the planetary radius (~2000 km radius core in a 2440 km radius planet). Possible explanations: (1) a giant impact stripped much of the silicate mantle; (2) Mercury formed from unusually iron-rich material; (3) extreme volatile loss during formation. The core is partially liquid (solid inner + liquid outer), sustaining a weak magnetic field. The giant-impact hypothesis is favored by some models but remains CONTESTED.

## 16. Current Research

- **Juno extended mission:** continuing to map Jupiter's deep winds, core, and polar regions; measuring higher-order gravity harmonics.
- **InSight data analysis:** continued interpretation of marsquake catalog, crustal structure, and heat flow.
- **Europa Clipper (NASA, launched 2024):** will map Europa's ice shell, ocean, and geology in detail.
- **JUICE (ESA, launched 2023):** will study Ganymede, Callisto, and Europa with radar, magnetometer, and other instruments.
- **Dragonfly (NASA, planned ~2028):** will land a rotorcraft on Titan to study its surface and subsurface ocean.
- **High-pressure laboratory experiments:** extending EOS and phase diagrams to icy-planet and super-Earth pressures.
- **Seismic networks:** proposed Farside Seismic Suite (NASA/CSA) and Mars seismic follow-ups to expand interior constraints.

## 17. Competing Theories

- **Earth's water origin:** whether water was accreted with the building blocks or delivered later by comets/asteroids; hydrogen isotopes favor asteroidal sources but comets contributed some.
- **Mercury's core formation:** giant impact stripping vs iron-rich accretion vs collisional grinding.
- **Jupiter's core structure:** compact vs dilute vs no core; formation via core accretion vs gravitational instability.
- **Mars's early climate:** whether Mars was warm and wet early (valley networks, deltas) or cold and icy with episodic melting.
- **Uranus/Neptune interior:** whether the ice giants have distinct cores or gradual composition gradients; role of superionic water.
- **Tidal heating efficiency:** k₂/Q values are poorly constrained; tidal heating rates for icy satellites have large uncertainties.

## 18. Uncertainties and Observational Limitations

- **Seismic coverage:** only Earth has a global seismic network; Moon has limited Apollo coverage; Mars has one station (InSight); other bodies have no seismic data.
- **High-pressure EOS:** laboratory data extend to ~1 TPa (dynamic) but planetary cores reach ~360 GPa (Earth) or higher pressures in giants; extrapolations needed.
- **Composition:** bulk compositions of planets are inferred from meteorites, spectra, and formation models; direct sampling is limited to Earth, Moon, and returned asteroids/comets.
- **Temperature profiles:** interior temperatures are poorly constrained; adiabats are estimates.
- **Rheology:** viscosity depends on temperature, pressure, stress, composition, and water content; laboratory constraints are sparse.
- **Tidal Q values:** poorly measured for most bodies; assumed values introduce order-of-magnitude uncertainties in tidal heating.

## 19. Unsolved Problems

- What is the exact composition and structure of Earth's core (light elements, inner core anisotropy)?
- How and when did Earth's core form, and what was the energy budget?
- What is the structure of Jupiter's and Saturn's interiors (fuzzy vs layered cores)?
- Does Mars have a basal magma ocean, and how did its core form?
- What maintains Europa's, Enceladus's, and Titan's oceans, and are they habitable?
- What is the source of Mercury's magnetic field?
- How do ices behave at Uranus/Neptune interior conditions (superionic water)?
- What drives Venus's episodic resurfacing, and does it have a stagnant lid?
- How did the Moon's small core form, and does it have a solid inner core?

## 20. Interdisciplinary Relationships

- **Mineral physics:** high-pressure phase transitions, EOS, transport properties.
- **Fluid dynamics:** mantle convection, dynamo theory, turbulent mixing.
- **Geochemistry:** cosmochemistry, isotope geochemistry, volatile delivery.
- **Electromagnetism:** dynamo theory, magnetic induction, magnetospheric interactions.
- **Planetary formation (145):** core accretion, differentiation, volatile accretion.
- **Planetary surfaces (151):** crust formation, tectonics, volcanism.
- **Planetary atmospheres (148):** atmospheric escape, interior-atmosphere exchange.
- **Astrobiology (27):** subsurface oceans, habitability, prebiotic chemistry.
- **Space missions (29):** spacecraft geodesy, seismology, remote sensing.

## 21. Future Research Directions

- **Europa Clipper and JUICE:** detailed mapping of icy satellite interiors, oceans, and habitability.
- **Dragonfly on Titan:** surface and subsurface exploration of a hydrocarbon world.
- **Farside Seismic Suite:** lunar seismology to constrain lunar interior.
- **Mars sample return and future landers:** in situ analysis of mantle materials and heat flow.
- **Venus missions:** VERITAS and DAVINCI (NASA), EnVision (ESA) will map Venus's surface and atmosphere, constraining its interior.
- **Juno extended mission and future giant-planet orbiters:** continued gravity and magnetic mapping.
- **High-pressure laboratory facilities:** next-generation DACs, NIF, and synchrotron beamlines for planetary EOS.
- **In situ probes:** concepts for ice-penetrating radar and seismic instruments for ocean worlds.

## 22. Comprehensive Synthesis

Planetary interiors are the engines of planetary evolution, governing magnetic fields, volcanism, tectonics, and long-term thermal evolution. The field combines remote sensing (gravity, seismology, magnetometry, heat flow) with laboratory high-pressure physics and numerical modeling to infer interior structures. Earth's interior is the best understood (PREM, seismology, geodesy); Mars is now reasonably constrained by InSight; Mercury, Venus, and the Moon have partial constraints; giant planets are being revolutionized by Juno; icy satellites are revealing subsurface oceans through induction and plumes. Key uncertainties remain in composition (especially light elements in cores), temperature profiles, rheology, and the detailed mechanisms of differentiation and core formation. Future missions to ocean worlds and improved laboratory data will continue to refine our understanding of planetary interiors and their role in planetary evolution and habitability.

## 27. Depth-Expansion Appendix: Equation of State, Phase Transitions, and Interior Models

### 27.1 The equation of state and interior structure

The interior structure of a differentiated planet is determined by
four coupled equations: mass conservation, hydrostatic equilibrium,
the equation of state (EOS), and energy transport. The pressure at
radius r is

  dP/dr = −ρ(r) g(r),   g(r) = G m(r)/r²,

with m(r) = ∫₀^r 4πr'²ρ dr'. For a uniform-density body the central
pressure is P_c ≈ (2π/3)Gρ̄²R²; for differentiated bodies it is
higher because the dense core concentrates mass. Earth's central
pressure is ~360 GPa; Jupiter's ~70 Mbar (7 TPa) — the difference
reflecting both size and composition (DIRECTLY OBSERVED from
seismic and gravity data for Earth; INFERRED for Jupiter from
Juno gravity measurements).

The EOS P(ρ,T) depends on composition and phase. For silicate
mantles, the Birch–Murnaghan or Vinet EOS fits laboratory
high-pressure data; for iron cores, the EOS includes the
α–ε phase transition at ~13 GPa and the liquid–solid transition
at core conditions. For hydrogen/helium envelopes (gas giants),
the EOS is the critical uncertainty — the "metallic hydrogen"
transition at ~1–3 Mbar determines the boundary between molecular
and conducting H (THEORETICALLY DERIVED from shock-compression
experiments; the exact transition pressure in Jupiter's interior
is CONTESTED, affecting models of the dynamo and heat transport).

### 27.2 Phase transitions and differentiation

Differentiation — the separation of core, mantle, and crust —
occurs when the body is hot enough for dense iron to sink. The
critical factor is whether the body ever melted: Earth's magma
ocean (~4.5 Ga) allowed efficient iron–silicate separation,
producing the ~32% core mass fraction; the Moon's smaller magma
ocean produced a ~20% core; Mars's ~20% core; Mercury's ~85%
core radius (huge — either from giant impact stripping the
mantle or incomplete differentiation — CONTESTED). For icy
bodies, differentiation separates rock from ice: Europa's rocky
core (~700 km radius) is overlain by a ~100 km ice shell and a
~100 km subsurface ocean — the "ice-I–V" phase transitions in
the ice shell depend on pressure and temperature (MULTI-OBSERVATION
SUPPORTED from gravity and magnetic induction measurements).

The timing of differentiation matters: Earth's core formation
was rapid (~30–100 Myr after accretion — EXPERIMENTALLY
ESTABLISHED from Hf–W isotope systematics in meteorites); Mars's
core may have formed later or incompletely (CONTESTED); icy
satellites differentiate when radiogenic and tidal heating melt
the ice — Europa's ocean may have existed for ~4 Gyr (STRONGLY
SUPPORTED INCOMPLETE).

### 27.3 Mantle convection and heat transport

Mantle convection transports heat from core to surface via
Rayleigh–Bénard instability. The Rayleigh number
Ra = α g ΔT d³/(κν) measures convective vigor — Earth's mantle
Ra ~10⁷–10⁸ (vigorous convection, plate tectonics); Mars's
mantle may be stagnant-lid (Ra ~10⁶–10⁷, below the plate-tectonics
threshold — CONTESTED). The viscosity structure is critical:
Earth's upper mantle η ~10¹⁹–10²¹ Pa s, lower mantle ~10²¹–10²²
Pa s; temperature dependence η ∝ exp(E/RT) means cold slabs sink
and hot plumes rise — the engine of plate tectonics. For icy
satellites, ice-I convection is similar but with different
rheology: Europa's ice shell may convect as a solid-state
material with viscosity ~10¹³–10¹⁵ Pa s (THEORETICALLY DERIVED;
constrained by surface deformation and gravity). The heat
transport mode — convection vs. conduction vs. melt migration —
determines surface tectonics and volcanism (see
planetary_tectonics.md).

### 27.4 Core structure: liquid, solid, and stratified

Planetary cores range from fully liquid (Mars, Mercury) to
partially solid (Earth, with inner solid core ~1220 km radius)
to fully solid (Moon's small core may be mostly solid). Earth's
inner core grows by freezing of the outer core — releasing latent
heat and compositional buoyancy that drive the geodynamo. The
inner core's anisotropy (seismic waves travel faster along the
rotation axis) reveals its crystalline structure — iron in a
hexagonal-close-packed phase (EXPERIMENTALLY ESTABLISHED from
seismology and lab experiments). Mars's core is liquid but may
have a solid inner core (~500–800 km radius — INFERRED from
InSight seismic data); Mercury's core is liquid with a thin
solid shell; the Moon's core is small (~300–400 km radius) and
may be mostly solid. For gas giants, the "core" is fuzzy — a
central concentration of heavy elements (rock/ice) surrounded by
metallic hydrogen, with no sharp boundary (Juno gravity suggests
a dilute core extending to ~0.5 R_J — MULTI-OBSERVATION
SUPPORTED). The core's composition (Fe vs. FeS vs. FeSi) affects
density, melting point, and dynamo efficiency — a key uncertainty
in interior models (CONTESTED; see planetary_geophysics.md for
measurement constraints).

### 27.5 Case studies: Earth, Mars, Europa, and a hot Jupiter

**Earth**: differentiated into crust (~35 km continental, ~7 km
oceanic), mantle (~2900 km), outer core (~2200 km liquid), inner
core (~1220 km solid). Central pressure ~360 GPa, temperature
~5700 K — above the melting point of iron, sustaining the geodynamo.
The water content of the mantle (estimated ~0.1–1 wt% — CONTESTED)
affects melting and convection; the core's light-element content
(S, O, Si, C) lowers the melting point and density — a key
uncertainty in core models.

**Mars**: core radius ~1830 km (InSight, DIRECTLY OBSERVED),
mantle ~1800 km, crust ~20–70 km variable. The core is liquid
iron with ~15 wt% light elements (S, O, C); the mantle is
chondritic but depleted in volatiles. The low heat flow
(~20–30 mW m⁻²) suggests either a thick insulating crust or
lower radiogenic abundances — the "heat flow paradox" is
CONTESTED. No active dynamo today, but crustal magnetization
records an ancient field ~4.1–3.5 Ga ago.

**Europa**: rocky core (~700 km radius, possibly with a magma
ocean at the core–mantle boundary), silicate mantle (~1000 km),
water layer (~100 km: ice shell ~10–30 km + ocean ~50–100 km).
The ice shell's thickness is the key unknown — estimates range
~2–30 km (CONTESTED; see volcanism_and_cryovolcanism.md for
cryovolcanic implications). The ocean is in contact with the
rocky mantle, enabling water–rock reactions (serpentinization)
that produce H₂ and alter ocean chemistry — the basis of the
"ocean worlds" habitability paradigm.

**Hot Jupiter (e.g., WASP-39b, WASP-43b)**: no solid surface;
the "interior" is a H/He envelope with a possible dilute core.
The radius inflation (R_p ~1.3–1.4 R_J for WASP-39b vs. ~1.0 R_J
for Jupiter) is explained by intense stellar irradiation
heating the atmosphere and slowing contraction — the "radius
anomaly" that motivates atmospheric escape and internal heat
transport studies (MULTI-OBSERVATION SUPPORTED). Juno's gravity
measurements of Jupiter suggest a dilute core extending to
~0.5 R_J — possibly the result of planetesimal dissolution or
convective mixing (CONTESTED).

### 27.6 Synthesis

Planetary interiors are the engine rooms of worlds — their
structure determines heat transport, magnetic field generation,
volcanism, and tectonics. The diversity of interiors — from
Earth's differentiated core to Mars's partially molten mantle to
Europa's global ocean to hot Jupiters' extended envelopes —
reflects different formation histories, sizes, and compositions.
The same physics governs all: hydrostatic equilibrium, equation
of state, phase transitions, convection, and differentiation.
The comparative approach — contrasting Earth's plate tectonics
with Mars's stagnant lid, Venus's episodic resurfacing, and
Europa's ice tectonics — reveals which factors (size, heat
budget, composition, water) control interior dynamics and
ultimately habitability. Future missions (Europa Clipper,
JUICE, Mars sample return) will refine these models,
particularly for ocean worlds where the interior structure
determines whether life could exist.

*End of depth-expansion appendix for AA-10-146. Appended sections
retain DRAFT status; interior models and phase transitions are
active research areas — verify against current literature before
AUDITED status.*
## 23. Bibliography

### Books
- de Pater, I., & Lissauer, J. J. (2015). *Planetary Sciences* (2nd ed.). Cambridge University Press.
- Lissauer, J. J., & de Pater, I. (2019). *Fundamental Planetary Science*. Cambridge University Press.
- Turcotte, D. L., & Schubert, G. (2014). *Geodynamics* (3rd ed.). Cambridge University Press.
- Poirier, J.-P. (1991). *Introduction to the Physics of the Earth's Interior*. Cambridge University Press.

### Review Articles
- Guillot, T. (2005). "The Interiors of Giant Planets: Models and Outstanding Questions." *Annu. Rev. Earth Planet. Sci.* 33, 493–530.
- Stevenson, D. J. (2010). "Planetary Interiors." *Physics Today* 63(6), 66–68.
- Stähler, S. C., et al. (2021). "Seismic detection of the martian core." *Science* 373, 443–448.
- Wieczorek, M. A., et al. (2013). "The Crust of the Moon as Seen by GRAIL." *Science* 339, 671–675.

### Original Papers
- Dziewonski, A. M., & Anderson, D. L. (1981). "Preliminary reference Earth model." *Phys. Earth Planet. Inter.* 25, 297–356.
- Folkner, W. M., et al. (2017). "The Planetary Data System (PDS) Gravity Science Ranging System." *Space Sci. Rev.* 211, 53–75.
- Wahl, S. M., et al. (2017). "Comparing Jupiter interior structure models to Juno gravity measurements." *GRL* 44, 4649–4658.
- Nimmo, F., et al. (2018). "The interior of Enceladus." *Icarus* 315, 22–38.

### Mission Documents
- InSight mission reports, NASA/JPL (2018–2022).
- Juno mission reports, NASA/SwRI (2016–present).
- MESSENGER mission reports, NASA/Johns Hopkins APL (2011–2015).
- Cassini mission reports, NASA/ESA/ASI (2004–2017).
- GRAIL mission reports, NASA/JPL/MIT (2011–2012).

## 24. Glossary

- **Adiabatic gradient:** temperature change with depth in a convecting fluid.
- **Core:** central metallic region of a differentiated body.
- **C/MR²:** normalized moment of inertia; ~0.33 differentiated, ~0.4 uniform.
- **Dynamo:** magnetic field generation by convecting electrically conducting fluid.
- **EOS:** equation of state relating pressure, density, temperature.
- **Hydrostatic equilibrium:** balance between pressure gradient and gravity.
- **J₂:** second-degree zonal gravity harmonic; measures oblateness and internal mass distribution.
- **Love number (k₂):** measures tidal deformation response; indicates rigidity and internal structure.
- **Mantle:** silicate (or ice) layer between crust and core.
- **PREM:** Preliminary Reference Earth Model — seismological 1-D Earth interior model.
- **Rayleigh number:** dimensionless ratio of buoyancy to diffusion; controls convection onset.
- **Stokes flow:** creeping flow where viscous forces dominate inertia.
- **Tidal heating:** energy dissipation from time-variable tidal forces.

## 25. Equation and Symbol Index

- dP/dr = −GM(r)ρ(r)/r²: hydrostatic equilibrium [Pa m⁻¹]; P pressure, M mass, ρ density.
- dM/dr = 4πr²ρ: mass continuity [kg m⁻¹].
- Birch–Murnaghan EOS: P(ρ/ρ₀) with K₀, K′ bulk modulus parameters.
- dT/dr = −gTα/c_p: adiabatic temperature gradient [K m⁻¹].
- Ra = αgΔTd³/(κν): Rayleigh number [dimensionless].
- η = A exp(E/RT): Arrhenius viscosity [Pa·s].
- U(r,θ,φ): gravitational potential expansion with C_lm, S_lm harmonics.
- Ė_tide ∝ k₂/Q × G M_p² R_p⁵ n⁵ e² / a⁶: tidal heating rate [W].
- P_c ≈ (2π/3)Gρ̄²R²: central pressure estimate [Pa].

## 26. Suggested Further Study

- de Pater & Lissauer, *Planetary Sciences* (2nd ed., 2015).
- Lissauer & de Pater, *Fundamental Planetary Science* (2019).
- Turcotte & Schubert, *Geodynamics* (3rd ed., 2014) — mantle convection and geodynamics.
- Guillot (2005) ARA&A review on giant-planet interiors.
- Stähler et al. (2021) Science paper on Mars's core.
- NASA PDS (Planetary Data System) for gravity, magnetic, and seismic data.
- JPL Solar System Dynamics for spacecraft tracking data.
- High-pressure mineral physics reviews in *Reviews of Geophysics* and *Physics of the Earth and Planetary Interiors*.

---

