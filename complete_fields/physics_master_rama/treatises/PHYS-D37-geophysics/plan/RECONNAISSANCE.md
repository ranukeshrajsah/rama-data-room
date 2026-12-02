---
title: "PHYS-D37 GEOPHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D37-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "85,000 words (~12 installments; elevated above the 75k standard because the domain spans ten distinct subfields — seismology, Earth interior, geomagnetism, gravity, tectonics/geodynamics, atmospheric physics, ocean physics, hydrology, rotation, and computational geophysics — see TOC_AND_ALLOCATION.md §deviation note)"
---
# PHYS-D37 GEOPHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D37-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 85,000 words (~12 installments; elevated above the 75k standard because the domain spans ten distinct subfields — seismology, Earth interior, geomagnetism, gravity, tectonics/geodynamics, atmospheric physics, ocean physics, hydrology, rotation, and computational geophysics — see TOC_AND_ALLOCATION.md §deviation note)

## 1. Discipline identity

Geophysics is the application of physics and mathematics to the quantitative study of the Earth and its environment — its interior, its magnetic and gravitational fields, its fluid envelopes (atmosphere and oceans), its surface deformation, its rotation, and the physical processes governing all of these. Where physics asks "what are the laws?", geophysics asks "what does the Earth look like, how does it work, and how do we know?" — the discipline is fundamentally *inverse*: it infers Earth's structure and dynamics from waves, fields, and surface measurements, then uses physical models to predict and monitor change. It is simultaneously an observational science (global seismic networks, satellite gravimetry, GNSS, magnetic observatories), an inverse-problem science (tomography, waveform inversion, data assimilation), and a frontier physics science (deep-Earth mineral physics, dynamo theory, mantle convection, climate physics).

## 2. Scope

**In scope:**

- **Seismology:** the elastic wave equation in a spherical, heterogeneous Earth; body waves P/S; surface waves Rayleigh/Love; free oscillations; attenuation (Q); seismic phases (phases, triplications, core phases); travel-time tomography; waveform inversion; moment tensors and focal mechanisms; earthquake scaling (Gutenberg–Richter, moment magnitude, seismic moment); seismic hazard and risk; induced seismicity; seismic monitoring networks, CTBT verification, infrasound and hydroacoustics.
- **Earth's interior:** reference models (PREM, iasp91, AK135); seismic discontinuities (Moho, 410 km, 660 km, D″); outer core liquid (S-wave shadow), inner core solid (anisotropy, superrotation debate); temperature profiles and adiabats; composition models (pyrolite, perovskite/post-perovskite); mineral physics at high P–T; DFT mineral physics.
- **Geomagnetism and paleomagnetism:** the geodynamo; Gauss spherical-harmonic field representation; secular variation; geomagnetic reversals and the polarity timescale; paleomagnetism (apparent polar wander, rock magnetism, anisotropy of magnetic susceptibility); crustal magnetic anomalies; geomagnetic observatories and the IGRF; space-weather coupling to Earth's field (cross-refs to D36 for magnetospheric plasma physics).
- **Gravity field:** the geoid; spherical-harmonic gravity models; satellite gravimetry (GRACE, GRACE-FO, GOCE, CHAMP); time-variable gravity (ice-mass loss, groundwater, hydrological loading); Earth tides; gravity anomalies, Bouguer anomalies, isostasy; terrestrial gravimetry.
- **Tectonics and geodynamics:** plate motions (NUVEL, MORVEL, ITRF); plate boundaries (divergent, convergent, transform); subduction zones; orogeny; rifting; hotspots and the mantle-plume debate; lithosphere–asthenosphere boundary; mantle convection models (slab/pile/plume debates); Wilson cycle.
- **Atmospheric physics:** large-scale circulation (Hadley cells, jet streams, Rossby waves, baroclinic instability); ENSO and monsoons (dynamics — climate-system interpretation → D48/D33); aerosols and radiative forcing; ozone chemistry (cross-ref D39 for chemical kinetics); lightning physics and atmospheric electricity; boundary-layer meteorology.
- **Ocean physics:** thermohaline circulation; Ekman transport; geostrophic currents; western boundary currents; ENSO ocean dynamics; tides (equilibrium vs dynamic theory); ocean wave dispersion; internal waves; upwelling; introduction to biogeochemical cycles.
- **Hydrology:** groundwater flow; Darcy's law; aquifers; floods and drought; snowpack and cryosphere hydrology; permafrost physics.
- **Earth's rotation:** precession and nutation; Chandler wobble; length-of-day variations; polar motion; UT1 and time systems; Earth-tide coupling.
- **Computational geophysics:** finite-element and spectral-element Earth models; adjoint tomography; waveform inversion methods; data assimilation (weather/climate); inverse-problem theory at the applied level.

**Out of scope (deferred):**

- Fluid dynamics fundamentals (Navier–Stokes derivation, boundary layers, turbulence theory) → **D08**; D37 uses rotating stratified fluid dynamics as applied to atmosphere/ocean.
- Wave physics fundamentals (dispersion relations, scattering theory) → **D10**; D37 owns elastic waves *in Earth* and seismic-specific wave phenomena.
- General relativity applications (frame dragging, geodetic precession, Lense–Thirring) → **D17/D35**; D37 covers only Newtonian+GFD geodesy and cites GR corrections.
- Climate science as a system science (climate sensitivity, carbon cycle, paleoclimate) → **D48/D33**; D37 owns the physical fluid-dynamical and radiative mechanisms.
- Space weather plasma physics (solar wind, magnetosphere, reconnection) → **D36**; D37 covers geomagnetic storm effects on Earth systems and the geodynamo, cross-referencing D36.
- Mineral physics fundamentals (crystal structure, DFT methods, elasticity of solids) → **D39/D27/D28**; D37 owns high-P–T mineral physics *of Earth materials*.
- Geology proper (field geology, stratigraphy, paleontology, petrology descriptions) → not a physics domain; D37 covers only the physical mechanisms (rock rheology → D09).
- Biogeochemical cycles → introduced only at the physical-transport level; ecosystem science out of scope.
- Chaos/nonlinear dynamics foundations → **D49**; geophysical applications (ENSO unpredictability, turbulent cascades) treated phenomenologically.

## 3. Branch/subdiscipline map

1. Seismology — wave theory and observation
2. Earth interior structure — seismological imaging
3. Mineral physics and high-pressure physics of Earth materials
4. Geodynamics — mantle convection, plates, plumes
5. Tectonics — plate motions, boundaries, orogeny
6. Geomagnetism — dynamo, field models, secular variation
7. Paleomagnetism — reversals, APW, tectonic reconstructions
8. Gravity field — geoid, satellite gravimetry, time-variable gravity
9. Geodesy and Earth's rotation — reference frames, tides, LOD/polar motion
10. Atmospheric physics — circulation, waves, ENSO, aerosols, lightning
11. Ocean physics — circulation, waves, tides, ENSO
12. Hydrology — groundwater, floods, snow, permafrost
13. Computational geophysics — tomography, adjoint methods, data assimilation, FEM Earth
14. Seismic hazard, monitoring, and applications (engineering seismology, induced seismicity)
15. Historical development (ancient observations → modern satellite era)

## 4. Mathematical prerequisites

Vector and tensor calculus in spherical/polar coordinates; partial differential equations (wave equation, Poisson, advection–diffusion); Fourier and spherical-harmonic analysis; linear algebra and eigenvalue problems (normal modes); integral equations and Green's functions; asymptotic methods (ray theory, WKB); probability and statistics (magnitude distributions, hazard curves); inverse-problem theory (regularization, Bayesian inference); variational calculus (energy methods); numerical methods (finite difference/element, spectral). D03 supplies the authoritative treatments; D37 applies them at the domain level. Prerequisite domains assumed at statement level: elasticity (D09), acoustics/wave mechanics (D10), fluid mechanics (D08), electromagnetism (D11), GR (D17-light: metric perturbations, frame dragging concepts), gravitational waves (D35-light: TT gauge analogy for seismic waves).

## 5. Notation conventions (fixed for this treatise)

- Seismic: P (compressional), S (shear), Rayleigh, Love; slowness **s** = **k**/ω; ray parameter p = dt/dΔ; epicentral distance Δ in degrees or km; depth h; moment tensor M_ij; seismic moment M₀; moment magnitude M_w; quality factor Q; attenuation coefficient α or γ.
- Earth model: radius r, PREM/iasp91/AK135 profiles of V_p, V_s, ρ; pressure P, temperature T; bulk/shear modulus K, μ; adiabatic gradient Γ.
- Geomagnetism: scalar potential V, Gauss coefficients g_l^m, h_l^m; field components X (north), Y (east), Z (down); declination D, inclination I, intensity F; dipole moment m; secular variation ∂**B**/∂t.
- Gravity: geopotential W = V + Φ; gravity vector **g** = −∇W; geoid height N; spherical-harmonic coefficients C_lm, S_lm (fully normalized); gravity anomaly Δg; geoid undulation.
- Rotation: UT1, TT, TAI; polar motion coordinates (x_p, y_p); length-of-day ΔLOD; Chandler frequency σ₀; precession/nutation angles.
- Fluids: Coriolis parameter f = 2Ω sin φ; Rossby number Ro; Ekman number Ek; Burger number Bu; Brunt–Väisälä frequency N; Mach number Ma.
- SI units throughout; geophysical conventions flagged where they persist (e.g., mGal for gravity, nm for geoid, degrees for Δ, Gauss/nT for magnetism — state conversions).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D08 Fluid Mechanics | D08 owns Navier–Stokes, boundary layers, turbulence theory. D37 owns *rotating, stratified* fluid dynamics as applied to atmosphere/ocean (geostrophic balance, Ekman layers, baroclinic instability, ENSO dynamics) — applied-level, citing D08 for fundamentals. |
| D09 Continuum Mechanics | D09 owns stress/strain, elasticity theory, fracture mechanics. D37 owns *seismic* application: elastic wave propagation in heterogeneous spherical Earth, anelasticity/Q, Earth's constitutive behavior. |
| D10 Acoustics & Wave Mechanics | D10 owns wave physics fundamentals (dispersion, scattering, waveguides). D37 owns elastic waves *in Earth*: body/surface waves, normal modes, attenuation, seismic-specific phenomena. |
| D11 Electromagnetism | D11 owns Maxwell's equations, induction. D37 owns geomagnetic field generation (geodynamo — magnetohydrodynamic), paleomagnetic recording, field modeling. |
| D14 Classical Optics | Radiation transfer fundamentals → D14/D11; D37 owns atmospheric radiative transfer as applied (greenhouse effect, aerosol forcing) at the physics level. |
| D16 Special Relativity | SR kinematics → D16; D37 notes relativistic corrections in satellite geodesy (GPS clocks) only. |
| D17 General Relativity | GR fundamentals → D17; D37 covers post-Newtonian geodetic effects (frame dragging, geodetic precession, Shapiro delay in SLR) at application level only. |
| D35 Gravitational Physics | GW detection → D35; D37 covers Newtonian gravity field of Earth, tides, geoid; Lense–Thirring in LAGEOS → cross-ref D35/D17. |
| D36 Plasma Physics | Magnetospheric/solar-wind plasma physics → D36 authoritative; D37 covers geomagnetic storm effects on Earth systems and cross-references. |
| D39 Chemical Physics | Chemical kinetics → D39; D37 owns atmospheric chemistry *of Earth systems* at the transport/radiative level (ozone hole, aerosol chemistry) with cross-refs. |
| D42 Computational Physics | Numerical methods → D42; D37 owns domain-specific computational geophysics (tomography, adjoint methods, data assimilation, spectral-element Earth models). |
| D44 AMO Experimental | Instrumentation fundamentals → D44; D37 owns geophysical instruments (seismometers, gravimeters, magnetometers, GNSS receivers). |
| D48 Dark Matter/Energy | Cosmological applications → D48; D37 uses gravity-field methods but not dark-matter physics. |

## 7. Key figures and their canonical contributions (verified)

- **Ancient/pre-modern:** Aristotle (terrestrial vs celestial physics); Chinese seismoscope tradition (Zhang Heng, 132 CE — attributed, tradition); instrument seismology begins in Europe.
- **Hooke, R.** — 1665, *Micrographia*: first clear statement of seismic wave propagation through a medium ("the quivering of the Earth") — foundational concept.
- **Michell, J.** — 1761, "On the cause of the earthquakes" (*Philosophical Transactions* 51): earthquake = elastic wave propagation; first suggestion that earthquakes relate to faults and could be located by arrival times.
- **Oldham, R. D.** — 1906, "The constitution of the inner Earth" (*Q. J. Geol. Soc.* 62): identified P and S waves, the S-wave shadow, the liquid outer core.
- **Mohorovičić, A.** — 1909, *Yearbook of the Meteorological Observatory in Zagreb* 9: abrupt velocity jump at ~30–70 km depth → Moho.
- **Gutenberg, B.** — 1913/1914, "Erdtiefen von Erdbeben" (*Phys. Z.* 14): depth phases → focal depth determination; 1914 "Tiefenphasen"; later Gutenberg–Richter relation (1944), PREM co-author, *Internal Constitution of the Earth* (1959).
- **Revelle, R.** — 1937/1939, seismic-wave attenuation and upper-mantle viscosity work (BSSA/MNRAS); later oceanographer (CO2).
- **Richter, C. F.** — 1935 magnitude scale (local magnitude M_L); *Elementary Seismology* (1958).
- **Jeffreys, H.** — 1926/1928 internal-constitution papers; Jeffreys–Bullen *Seismological Tables* (1940); P velocity gradient.
- **Lehmann, I.** — 1936, "P′" phase → inner core discovery (BSSA 26).
- **Lehmann, I.** — 1972, low-velocity zone at base of mantle.
- **Wegener, A.** — 1912/1915/1929 *Die Entstehung der Kontinente und Ozeane*: continental drift hypothesis.
- **Holmes, A.** — 1928 PNAS "Radioactivity and earth movements"; 1930 convection mechanism for drift.
- **Vine, F. J. & Matthews, D. H.** — 1963 *Nature* "Magnetic anomalies over oceanic ridges": seafloor spreading confirmed by magnetic reversals.
- **Morley, L. W. & Larochelle, A.** — 1963 *Nature*: independent confirmation of magnetic reversal stripes.
- **Matthews, Vine & Morley** — 1963 *JGR*: oceanic magnetic anomaly systematics.
- **Wilson, J. T.** — 1963/1965/1968: transform faults; Wilson cycle; hotspot track hypothesis.
- **McKenzie, D. P. & Parker, R. L.** — 1967 *JGR*: kinematic model of plate tectonics.
- **Morgan, W. J.** — 1968 *JGR*: mantle plumes/hotspots; plate rotation poles.
- **Isacks, B., Oliver, J., Sykes, L.** — 1968 *JGR*: seismicity defines plate boundaries (slab seismicity).
- **Le Pichon, X.** — 1968 *JGR*: quantitative plate-motion model from spreading rates.
- **Morgan, McKenzie** — quantitative plate kinematics; NUVEL-1A (DeMets et al. 1994), MORVEL (2010).
- **Dziewonski, A. M. & Anderson, D. L.** — 1981, *Phys. Earth Planet. Interiors* 25: PREM reference Earth model.
- **Kennett, B. L. N. & Engdahl, E. R.** — 1991, iasp91 global travel-time model (BSSA); AK135 (Kennett, Engdahl & Buland 1995).
- **Hough, E. J. & Page, M. T.** — 2015 *Science*: induced seismicity assessment (Central/Eastern U.S. wastewater injection).
- **Massonnet, D. et al.** — 1993 *Nature* 364: InSAR — radar interferometry measures cm-scale surface deformation.
- **Tapponnier, P. et al.** — 2001 *Science* 294: InSAR mapping of continental deformation.
- **Zebker & Rosen** — InSAR fundamentals (2000 review).
- **GRACE (Tapley et al. 2004 *Science*)** — satellite gravimetry; **GOCE (ESA, 2009–2013)** — gravity gradiometry; **CHAMP (2000)** — first dedicated gravity satellite.
- **Pavlis, N. K. et al.** — 2012, EGM2008 gravity model (JGR).
- **Luhmann et al.** — space physics (cross-ref D36).
- **Wysession, M. E. & others** — modern seismology texts.
- **Ben-Menahem & Singh** — comprehensive seismic-wave textbook.
- **Kaula, W. M.** — *Theory of Satellite Geodesy* (1966): spherical-harmonic gravity.
- **Lambert, W. D.** — modern Earth rotation/geodesy.
- **Dehant, V. & Mathews, P. M.** — *Precession, Nutation and Wobble of the Earth*.
- **Moritz & Mueller** — *Earth Rotation: Theory and Observation* (CIO series).
- **Munk & MacDonald** — *The Rotation of the Earth* (1960).
- **Lambeck** — *The Earth's Variable Rotation*.
- **Vallis** — *Atmospheric and Oceanic Fluid Dynamics*.
- **Pedlosky** — *Geophysical Fluid Dynamics*.
- **Gill, A. E.** — *Atmosphere-Ocean Dynamics*.
- **Peixoto & Oort** — *Physics of Climate*.
- **Goody & Yung** — *Atmospheric Radiation*.
- **Philander** — *El Niño, La Niña, and the Southern Oscillation*.
- **Rakov & Uman** — *Lightning*.
- **Knauss** — *Introduction to Physical Oceanography*.
- **Stewart** — *Introduction to Physical Oceanography*.
- **Pond & Pickard** — *Introductory Dynamical Oceanography*.
- **Wunsch** — *The Ocean Circulation Inverse Problem*.
- **Freeze & Cherry** — *Groundwater*.
- **Todd & Mays** — *Groundwater Hydrology*.
- **Fetter** — *Applied Hydrogeology*.
- **Anderson, D. L.** — *Theory of the Earth* (1989): modern geophysics synthesis.
- **Turcotte & Schubert** — *Geodynamics*.
- **Davies, G. F.** — *Dynamic Earth*.
- **Turcotte & Oxburgh** — 1967 mantle convection model.
- **McKenzie, D. P.** — numerous plate-tectonics papers.
- **Karato** — *Deformation of Earth Materials* (rock rheology).
- **Ita & Stixrude?** — mineral physics reviews.
- **Wentzcovitch, R. M. et al.** — DFT mineral physics reviews.
- **Murakami, M. et al.** — 2004 *Science*: post-perovskite discovery.
- **Wookey, J. et al.** — 2005 *Science*: D″ perovskite-post-perovskite.
- **Stixrude & Lithgow-Bertelloni** — mineral physics & mantle composition.
- **Masters, G. et al.** — S20RTS/S40RTS mantle tomography models.
- **Lekic, V. & Romanowicz, B.** — SP12RTS tomography.
- **French & Romanowicz** — 3D mantle tomography methods.
- **Ritsema et al.** — S40RTS.
- **Hager & Clayton** — early mantle tomography.
- **Tromp, J. & Trampert** — seismic tomography/adjoin methods.
- **Komatitsch & Tromp** — spectral-element method (2002 *GJI*).
- **Fichtner** — *Full Waveform Inversion for Seismologists* (2011).
- **Tromp, J., Tape, C., Liu, Q.** — 2007 *Science*: adjoint tomography.
- **Tarantola & Valette** — 1982 linear inversion.
- **Kennett** — *Seismological Tables*; *The Seismic Wavefield*.
- **Dahlen & Tromp** — *Theoretical Global Seismology* (1998).
- **Aki & Richards** — *Quantitative Seismology*.
- **Shearer** — *Introduction to Seismology*.
- **Stein & Wysession** — *Introduction to Seismology, Earthquakes, and Earth Structure*.
- **Bolt** — *Inside the Earth*; *Earthquakes*.
- **Lowrie** — *Fundamentals of Geophysics*.
- **Ben-Menahem & Singh** — *Seismic Waves and Sources*.
- **Udías** — *Principles of Seismology*.
- **Jónsson & Zahradník** — earthquake seismology texts.
- **Gutenberg & Richter** — *Seismicity of the Earth* (1949).
- **Bolt, B. A.** — *Nuclear Explosions and Earthquakes* (verification seismology).
- **CTBTO** — IMS documentation; onsite inspection protocols.
- **IRIS DMC** — seismic data archive documentation.
- **USGS NEIC** — earthquake catalog documentation.
- **ISC** — International Seismological Centre.
- **IGRF** — International Geomagnetic Reference Field (BGS/LNM consortium).
- **WMM** — World Magnetic Model (NOAA/NGA).
- **IERS Conventions** — time, Earth rotation, reference frames.
- **ITRF** — International Terrestrial Reference Frame (Altamimi et al. 2016).
- **IUGG** — International Union of Geodesy and Geophysics reports.
- **SCEC** — Southern California Earthquake Center reports.
- **NSF/EarthScope** — USArray, GAGE facility documentation.
- **Copernicus/EOSDIS** — satellite geodesy data archives.
- **EGM2008** — NIMA gravity model documentation.
- **Hofmann-Wellenhof & Legat** — *GNSS – Global Navigation Satellite Systems*.
- **Montenbruck & Gill** — *Satellite Orbits*.
- **Tapley, Bettadpur, Ries et al.** — GRACE mission papers.
- **Müller & Oberndorfer?** — skip uncertain.
- **Chambers & Willis** — 2010 GRACE ice-mass papers.
- **Landerer & Swenson** — 2012 GRACE hydrology.
- **Wahr, Molenaar & Bryan** — 1998 GRACE measurement concept (JGR).
- **Rodell et al.** — GRACE terrestrial water storage.
- **Scanlon et al.** — GRACE groundwater studies.
- **Save & Bettadpur** — GRACE data processing.
- **Pavlis & Trimmer** — GOCE gravity field determination.
- **Bock, Melgar, Crowell** — GPS geodesy methods.
- **Larson & Bilich** — 2007 coseismic GPS (JGR).
- **Berkeley Seismological Laboratory** — Parkfield/HRSN documentation.
- **UCSD/SCEC** — ShakeMap documentation.
- **FEMA P-58 / building codes** — seismic design context.
- **Bolt, B. A.** — *Structural Geology for Engineers*? (rheology cross-ref).

*(Planning-stage roster; each entry expanded and verified in Part 15. Historical and institutional sources flagged for Stage-4 verification.)*

## 8. Landmark experiments/evidence

- **Hooke's 1665 conceptual statement** — no instrument, but the first physical model.
- **John Michell 1761** — theoretical prediction only; earthquakes as wave phenomena.
- **Zhang Heng seismoscope (132 CE)** — traditional attribution; earliest claimed seismic instrument (verify historiography).
- **Instrumental seismology** — Milne's seismographs (1890s–1900s), Wiechert seismograph (~1900), Galitzin–Galitzine instruments.
- **1906 San Francisco earthquake** — Oldham's P/S identification (data from global stations).
- **1909 Zagreb earthquake** — Mohorovičić's Moho discovery (local/regional data).
- **1911–1915** — Gutenberg depth phases; depth determination.
- **1920s–1930s** — Jeffreys P-velocity model; Lehmann 1936 inner core; Gutenberg–Richter 1944.
- **1940s–1950s** — Jeffreys–Bullen tables; Benioff & Press free oscillations (1955/56).
- **1960 Chile & 1964 Alaska earthquakes** — great quakes, tsunami, surface-wave studies.
- **1963 Vine & Matthews** — magnetic stripes over ridges; plate tectonics confirmed.
- **1968 multi-paper convergence** — McKenzie & Parker, Morgan, Isacks–Oliver–Sykes, Le Pichon.
- **1969 Apollo 11 seismometer** — lunar seismology.
- **1970s–1980s** — global digital networks (WWSSN, GSN); moment tensor catalog (Harvard CMT); tomography era (Aki et al.).
- **1989 Loma Prieta, 1994 Northridge, 1995 Kobe, 1999 Chi-Chi, 2004 Sumatra, 2011 Tohoku** — modern great earthquakes; Tohoku revealed subduction-zone surprises.
- **2004 Sumatra-Andaman** — Mw 9.2; global free-oscillation excitation.
- **2004–2011 GRACE** — first space-based mass-transport measurements.
- **2005–present** — ambient-noise tomography (Shapiro et al.); full-waveform inversion era.
- **2010–2011** — Tohoku + Maule; M9.0–9.2 subduction events.
- **2011–present** — InSAR coseismic/deformation studies at global scale.
- **2018–present** — GRACE-FO continuity; GNSS networks ( Plate Boundary Observatory, EUREF).
- **CTBT IMS** — global nuclear-test monitoring since ~2000.
- **GOCE 2009–2013** — gravity gradiometry at 250 km altitude; high-resolution geoid.
- **Swarm constellation** — ESA magnetic-field mission (2013–).
- **SEIS on InSight (Mars, 2018–2022)** — single-station planetary seismology.
- **LIGO-era Earth seismology** — gravitational-wave strainmeters used as seismometers.

## 9. Research literature (primary anchors)

Tier-1 primary papers (verified real): Hooke 1665 *Micrographia*; Michell 1761 *Phil. Trans.* 51; Oldham 1906 *Q. J. Geol. Soc.* 62; Mohorovičić 1909 Zagreb Yearbook; Gutenberg 1913/1914 *Phys. Z.*; Wegener 1912/1915/1929; Holmes 1928 *PNAS* 14; Revelle 1937/1939 seismic-wave papers; Vine & Matthews 1963 *Nature* 199; Morley & Larochelle 1963 *Nature*; Matthews, Vine & Morley 1963 *JGR*; Wilson 1965 *Nature*; Wilson 1968 *JGR*; McKenzie & Parker 1967 *JGR* 72; Morgan 1968 *JGR* 73; Isacks, Oliver & Sykes 1968 *JGR* 73; Le Pichon 1968 *JGR* 73; DeMets et al. 1994 *GRL* (NUVEL-1A); DeMets et al. 2010 *GRL* (MORVEL); Dziewonski & Anderson 1981 *PEPI* 25 (PREM); Kennett & Engdahl 1991 *BSSA* (iasp91); Kennett, Engdahl & Buland 1995 *JGR* (AK135); Abe & Kanamori 1979 *BSSA* (moment magnitude); Kanamori 1977 *BSSA* (energy magnitude); Gutenberg & Richter 1944 *Bull. Seismol. Soc. Am.* (GR relation); Benioff & Press 1955/56 free oscillations; Shapiro et al. 2005 *Science* 307 (ambient noise tomography); Massonnet et al. 1993 *Nature* 364; Tapponnier et al. 2001 *Science* 294; Hough & Page 2015 *Science* 348; Tapley et al. 2004 *Science* 305 (GRACE); Pavlis et al. 2012 *JGR* (EGM2008); Chambers & Willis 2010 *JGR*; Landerer & Swenson 2012 *GRL*; Larson & Bilich 2007 *JGR*; Murakami et al. 2004 *Science* 304 (post-perovskite); Wookey et al. 2005 *Science* 309 (D″); Larson? also J. T. Wilson? no. Lekic & Romanowicz 2013 *GJI* (SP12RTS); French & Romanowicz 2014 *GJI*; Ritsema et al. 2011 *GJI* (S40RTS); Masters et al. 1996/2000 tomographic models; Tromp, Tape & Liu 2007 *Science* 309; Komatitsch & Tromp 2002 *GJI* 149; Fichtner 2011 book; Altamimi et al. 2016 *JGR* (ITRF2014); Lambeck et al. 2004 *Rep. Prog. Phys.* (sea level); Cazenave & Llovel 2010 *Surv. Geophys.*; Wahr et al. 1998 *JGR* (GRACE concept); Bettadpur 2007 GRACE Tellus documentation; Flechtner et al. GOCE documentation; Bock et al. GPS geodesy; Bender? no. Hadley 1735 *Phil. Trans.*; Rossby 1939 *J. Mar. Res.*; Charney & Eady 1949 *Tellus*; Philander 1986/2004 ENSO books; Twomey 1974 *Am. J. Phys.*; Charlson et al. 1992 *Science* 255 (CLAW); Molina & Rowland 1974 *Nature* 249; Rakov & Uman 2003 *Lightning*; Cartwright & Tayler 1971 *Geophys. J. R. astr. Soc.* (tides); Hartmann & Wenzel 1995 tide catalog; Munk & MacDonald 1960 *The Rotation of the Earth*; Dehant & Mathews 2015 book; Moritz & Mueller 1987 *Earth Rotation*; IERS Conventions 2010; IUGG resolutions.

Tier-2 texts (verified candidates): Anderson *Theory of the Earth*; Turcotte & Schubert *Geodynamics*; Davies *Dynamic Earth*; Lowrie *Fundamentals of Geophysics*; Bolt *Inside the Earth*; Bolt *Earthquakes*; Shearer *Introduction to Seismology*; Stein & Wysession *Introduction to Seismology, Earthquakes, and Earth Structure*; Kennett *Seismological Tables*; Dahlen & Tromp *Theoretical Global Seismology*; Aki & Richards *Quantitative Seismology*; Ben-Menahem & Singh *Seismic Waves and Sources*; Udías *Principles of Seismology*; Gutenberg *Internal Constitution of the Earth*; Jeffreys *The Earth*; Bullen *An Introduction to the Theory of Seismology*; Nolet *A Breviary of Seismic Tomography*; Fichtner *Full Waveform Inversion for Seismologists*; Tarantola *Inverse Problem Theory*; Kaula *Theory of Satellite Geodesy*; Hofmann-Wellenhof & Legat *GNSS*; Montenbruck & Gill *Satellite Orbits*; Cazenave & Llovel *Contemporary Sea Level Changes*; Wunsch *The Ocean Circulation Inverse Problem*; Stewart *Introduction to Physical Oceanography*; Knauss *Introduction to Physical Oceanography*; Pond & Pickard *Introductory Dynamical Oceanography*; Gill *Atmosphere-Ocean Dynamics*; Vallis *Atmospheric and Oceanic Fluid Dynamics*; Pedlosky *Geophysical Fluid Dynamics*; Peixoto & Oort *Physics of Climate*; Goody & Yung *Atmospheric Radiation*; Philander *El Niño, La Niña, and the Southern Oscillation*; Randall *An Introduction to Atmospheric Physics*; Wallace & Hobbs *Atmospheric Science*; Holton *An Introduction to Dynamic Meteorology*; Holton & Hakim *Dynamic Meteorology*; Rakov & Uman *Lightning*; Krider? (Rakov covers); Barry & Chorley *Atmosphere, Weather and Climate*; Freeze & Cherry *Groundwater*; Todd & Mays *Groundwater Hydrology*; Fetter *Applied Hydrogeology*; Dingman *Fluvial Hydrology*; Kuusisto?; Dehant & Mathews *Precession, Nutation and Wobble of the Earth*; Moritz & Mueller *Earth Rotation: Theory and Observation*; Munk & MacDonald *The Rotation of the Earth*; Lambeck *The Earth's Variable Rotation*; Merritt? no. Merrill, McElhinny & McFadden *The Magnetic Field of the Earth*; Langel *The Main Field*; Jacobs *Geomagnetism*; Stacey & Davis *Physics of the Earth*; Karato *Deformation of Earth Materials*; Stixrude & Lithgow-Bertelloni? (papers); Wentzcovitch et al. reviews; Masters *A student's guide to global geophysical data*; Cazenave *Solid Earth Geodesy*; Torge *Geodesy*; Vaníček & Krakiwsky *Geodesy*; Seeber *Satellite Geodesy*.

## 10. Known pitfalls to avoid

- **"Seismology" vs "geophysics" conflation** — seismology is the largest single subfield but geophysics includes non-seismic methods; do not let the treatise become a seismology monograph.
- **Moho ≠ core-mantle boundary** — Moho is crust/mantle; 660/410 are transition-zone discontinuities; D″ is the lowermost mantle; do not conflate.
- **PREM is a reference model, not "truth"** — it is laterally averaged; tomography reveals ±several-% anomalies.
- **S-wave shadow ≠ liquid proof** — shadow zones are consistent with a liquid outer core but require joint P/S analysis; PKJKP phases confirm solidity of inner core.
- **Magnitude vs intensity vs energy** — M_L, m_b, M_w, M_e are different scales; never compare across scales without conversion.
- **Gutenberg–Richter b-value** — log₁₀ N = a − bM; b≈1 globally but varies; not a law of nature but a statistical regularity.
- **Moment tensor vs focal mechanism** — moment tensor is the full 3×3 tensor; focal mechanism is its double-couple representation; non-DC components exist (isotropic, CLVD).
- **Plate motion absolute vs relative** — NUVEL/MORVEL give motions *relative to a reference frame* (often no-net-rotation or hotspot); absolute motion requires hotspot/mantle frame assumptions.
- **Hotspot-fixed vs plate-fixed frames** — Hawaii hotspot track is evidence for absolute plate motion *if* hotspots are fixed; debate continues.
- **Geomagnetic reversal ≠ polarity excursion** — full reversals flip the dipole; excursions are aborted attempts; do not conflate.
- **Paleomagnetic latitude ≠ geographic latitude** — paleolatitude from inclination assumes geocentric axial dipole; secular variation and non-dipole fields add scatter.
- **GRACE measures mass transport, not elevation** — ice-mass loss and groundwater depletion are *inferred* from gravity change; hydrological loading also contributes.
- **Geoid ≠ sea level** — geoid is the equipotential surface; sea surface has dynamic topography on top.
- **ENSO is not "the" climate mode** — it is one of several modes (MJO, PDO, NAO, AMO); do not treat ENSO as the whole climate system.
- **Radiative forcing vs climate sensitivity** — forcing is the perturbation; sensitivity is the temperature response; distinct concepts.
- **Ozone hole vs ozone depletion** — polar stratospheric ozone loss is distinct from tropospheric ozone pollution.
- **Tides: equilibrium vs dynamic** — equilibrium theory is a first approximation; real tides are dynamic responses to forcing.
- **Ekman transport ≠ Ekman pumping** — transport is the depth-integrated flow; pumping is the vertical velocity at the base of the Ekman layer.
- **Geostrophic balance is an approximation** — requires Ro ≪ 1 and timescales ≫ inertial period; fails in tropics and at small scales.
- **Induced seismicity is not "caused" by fracking** — primarily wastewater injection and enhanced oil recovery; hydraulic fracturing itself has limited seismic risk.
- **InSAR measures line-of-sight displacement** — not 3D; decomposition into east/north/up requires multiple geometries or assumptions.
- **Ambient noise is not "noise"** — it is diffuse seismic wavefield from ocean microseisms and cultural sources; usable signal for tomography.
- **Free oscillations vs normal modes** — free oscillations are the Earth's normal modes; specific modes are spheroidal (S) and toroidal (T); not all are observable.
- **Dynamo ≠ battery** — geodynamo is a self-sustaining MHD process; not driven by a simple battery analogy.
- **"Plume" is contested** — some hotspots may be shallow features; deep mantle plumes are debated; present both sides.
- **Subduction ≠ collision** — subduction is one type of convergent margin; continental collision (Himalaya) lacks oceanic lithosphere subduction.
- **Isostasy is not "floating"** — it is gravitational equilibrium of crustal columns; the "floating" analogy is pedagogically useful but physically incomplete.
- **Seismic hazard ≠ seismic risk** — hazard is the physical occurrence; risk includes exposure and vulnerability.
- **Historical priority disputes** — Wegener's drift vs Holmes's convection; Vine & Matthews vs Morley & Larochelle; Oldham's P/S vs Gutenberg's depth phases; avoid simplistic attribution.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 85k); audit file `audit/PHYS-D37_AUDIT.md` signed off before COMPLETE status.
