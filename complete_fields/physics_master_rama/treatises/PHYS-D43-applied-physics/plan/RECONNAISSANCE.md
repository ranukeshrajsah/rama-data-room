---
title: "PHYS-D43 APPLIED PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D43-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (10 installments planned; blueprint standard tier, §13)"
---
# PHYS-D43 APPLIED PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D43-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (10 installments planned; blueprint standard tier, §13)

## 1. Discipline identity

Applied physics, in the sense used here (DEPARTMENT IX of the corpus), is the discipline that carries established physical laws, material behavior, and engineering-scale models into the physics of real machines, structures, materials processes, sensors, energy systems, vehicles, and engineered products. It is *not* a new fundamental theory: it is the body of knowledge that determines what a material does under stress at 10⁷ cycles, how fast a rotor can spin before its critical speed, what a jet of water does to a pump impeller, which defect a guided ultrasonic wave can see inside a wing skin, how a turbine blade stays alive at 1,400 °C, and how reliably a bridge carries traffic for 100 years. Where D01–D42 supply laws and constitutive models, D43 supplies their *engineering* use: operating conditions, empirical and semi-empirical correlations, testing practice, design codes, failure prediction, and system integration.

The domain therefore has a dual character: (a) *applied mechanics of engineering* — machine design, structural mechanics applications, dynamics/vibration applications, manufacturing physics; and (b) *applied physical instrumentation and system physics* — sensors, NDE, condition monitoring, reliability engineering, energy and transportation physics at the engineering level.

## 2. Scope

**In scope (per BLUEPRINT §3 D43 + Stage-1 directive):**

- **Physics of machines and mechanisms:** kinematics/dynamics of machines; cams, gears, linkages, bearings; vibration isolation; rotordynamics (critical speeds, whirl); gear dynamics (mesh stiffness, sidebands); belt/chain drives; hydraulic/pneumatic systems.
- **Tribology applications:** friction laws; Archard wear; adhesion; lubrication regimes (Stribeck, hydrodynamic, mixed, EHL); contact mechanics applications (Hertz, Cattaneo–Mindlin); surface engineering (coatings, texturing, shot peening).
- **Structural mechanics applications:** stress analysis workflows and FEA usage (boundary detail → D42); fatigue (S–N, ε–N, Coffin–Manson); creep (Larson–Miller); fracture applications (K_I, J-integral); corrosion physics (electrochemistry of metals, passivation, rate laws); wear mechanisms; residual stresses; welding physics (thermal cycles, HAZ); joining (diffusion bonding, brazing, sintering); casting/solidification; forging/extrusion; heat treatment (TTT/CCT); additive manufacturing (melt pools, defects, anisotropy); powder metallurgy; composite/sandwich/adhesive/bolted joints.
- **Dynamics and vibration applications:** modal analysis, ODS, damping treatments, tuned mass dampers; rotating machinery balancing/critical speeds; seismic isolation; wind engineering (vortex shedding, aeroelastic flutter); aeroelasticity; vehicle dynamics (tire models, brakes, suspension kinematics); rail dynamics; rotorcraft dynamics; ships (seakeeping/stability); aircraft structures (pressurization/fatigue); launch-vehicle dynamics (pogo, loads).
- **Sensors and instrumentation applications:** strain gauges (Wheatstone bridge, temperature compensation); piezoelectric sensors (charge amplifiers); fiber-optic sensors (FBG demodulation); MEMS accelerometers/gyroscopes; pressure transducers; flow meters (orifice, Venturi, magnetic, ultrasonic); level sensors; proximity sensors; encoders; thermocouples/RTDs/thermistors; condition monitoring (vibration signatures, bearing fault frequencies); structural health monitoring (guided waves, impedance methods); NDE applications (UT/ET/RT/IRT/AE/XCT at engineering level); leak detection; gas sensing.
- **Energy applications:** turbine engineering (steam blade cooling/corrosion, gas-turbine Brayton-cycle hot section); wind turbines (Betz limit, aeroelasticity, pitch control); tidal/current; hydroelectric turbines (Francis/Kaplan, cavitation); solar thermal receivers; flywheels; pumped hydro; fuel-cell engineering (electrochemistry interface → D39); grid physics applications (power quality → D13/D36 boundary).
- **Transportation physics:** rail (adhesion, curving, wear); automotive (engine cycles, transmission, brakes, aerodynamics); aircraft (loads, structures; aerodynamics → D08/D14); propulsion engineering (jets/rockets → boundary); ships (hydrodynamics → D08/D37); space launch (trajectories → D01/D16); Maglev (linear-motor dynamics, Transrapid-type systems); VTOL; drones (rotors).
- **Manufacturing physics:** machining (chip formation, forces, tool wear, temperatures); grinding (specific energy); forming (yield criteria, springback); casting (solidification, suckage); welding (heat input, distortion); joining; heat treatment; surface engineering (PVD/CVD, shot peening, nitriding); heat exchangers (effectiveness–NTU); pumps (affinity laws, cavitation); compressors (isentropic vs actual work); fans/blowers; process equipment (separation/filtration).
- **Reliability and safety physics:** failure analysis and fractography; fatigue life prediction and cumulative damage (Miner's rule, rainflow counting); probabilistic methods (FORM/SORM, load/resistance factors); inspection planning and risk-based inspection; accident-physics models (Swiss-cheese, defense-in-depth); human factors and error analysis; standards systems (ISO/ASME/ASTM/VDI/IEC); certification physics (airworthiness, ASME BPVC); FRACAS and closed-loop reliability.

**Out of scope (deferred, per BLUEPRINT §4 + Stage-1 boundary rulings):**

- Fundamental mechanics (Newtonian/Euler/analytic formalism, rigid-body theory foundations) → **D01/D02**. D43 uses them as tools.
- Continuum fundamentals: stress/strain tensors, elasticity and plasticity theory, thin-shell theory, micromechanics → **D09**. D43 owns *applications* (stress analysis workflows, failure criteria use, fracture *application* models beyond D09's K_I derivation).
- Materials fundamentals: crystal structure, band theory, phase equilibria fundamentals → **D26/D27/D28**. D43 owns materials *engineering*: heat treatment, welding metallurgy applications, AM process physics, materials selection *application* (Ashby methods are selection practice; material science itself → D26–D28).
- Fluids fundamentals (Navier–Stokes, boundary layers, turbulence theory) → **D08**; D43 covers fluid *equipment* physics (pumps, compressors, fans, heat exchangers).
- Tribology deep theory (fundamental contact/shear-zone theory) → **D09** with materials interface → **D26–D28**; D43 covers tribology as an *engineering discipline* (design equations, Stribeck regimes, bearing life, wear maps) — see boundary note below.
- NDE technique fundamentals / detector physics → **D41**; AMO experimental techniques → **D44**. D43 covers NDE as *engineering practice and defect physics*.
- Medical device physics → **D40**; biomechanics proper → **D38**.
- Energy-systems fundamentals: thermodynamic cycles, reactor physics, plasma physics → **D06/D23/D36**; D43 covers energy *components* (turbines, blades, bearings, generators applications, balance-of-plant physics).
- Computational methods fundamentals (FEA formulation theory, CFD, MD, MC) → **D42**; D43 covers *engineering use* of these tools (FEA workflows, mesh convergence practice, simulation V&V).
- Sensor device physics fundamentals (solid-state device operation, quantum sensing) → **D13/D24/D30**; D43 covers sensor *application and instrumentation physics*.
- Space propulsion fundamentals → **D45**; in-space propulsion → **D45**.
- Quantum/superconducting physics fundamentals → **D20/D24/D29**; D43 covers superconducting *applications* (magnetic bearings, motors, cables — physics of the application only).
- Calibration/metrology fundamentals → **D04**; generic experimental method → **D41**.
- Historical narrative of physics *as science* → SUP-01; D43's history is the history of *engineering-physics practice*.

## 3. Branch/subdiscipline map

1. History of engineering physics practice (craft → steam → scientific management → quality → OR → digital engineering)
2. Machine kinematics and mechanism design
3. Machine dynamics and rotordynamics
4. Gear, bearing, belt/chain, and power-transmission physics
5. Tribology: friction, wear, lubrication, contact mechanics
6. Surface engineering and tribological surface treatments
7. Structural mechanics applications (FEA workflows, stress analysis practice)
8. Fatigue mechanics applications (S–N/ε–N, cumulative damage, life prediction)
9. Creep and high-temperature mechanical applications
10. Fracture mechanics applications (damage tolerance, fail-safe design)
11. Corrosion physics and corrosion engineering applications
12. Welding, joining, casting, forming physics applications
13. Heat treatment and surface-hardening physics
14. Additive manufacturing physics
15. Powder metallurgy and sintering physics
16. Composite, sandwich, adhesive, and bolted joint physics
17. Vibration: modal analysis, damping, isolation, measurement
18. Aeroelasticity and wind engineering
19. Vehicle, rail, rotorcraft, ship, and aircraft dynamics applications
20. Seismic and structural protection physics
21. Sensors and instrumentation application physics
22. Condition monitoring and structural health monitoring
23. NDE/NDT application physics
24. Energy conversion components: turbines, compressors, pumps, fans, heat exchangers
25. Renewable energy applications: wind, hydro, tidal, solar thermal, storage
26. Transportation systems physics (rail, road, air, sea, maglev)
27. Manufacturing process physics (machining, grinding, forming)
28. Reliability engineering physics (failure analysis, probabilistic design, FRACAS)
29. Safety engineering physics and human factors
30. Standards, certification, and regulatory physics

## 4. Mathematical prerequisites

Vectors and tensor notation (D03); ODEs incl. second-order systems, modal decomposition; basic PDE awareness (heat, wave — full treatment D03/D10); Fourier analysis and FFT concepts (vibration spectra); probability and statistics (Weibull, distributions, confidence, regression — D04/D07-light); optimization basics (for topology optimization and design); dimensional analysis (D04); FEA variational formulation *as used* (derivation → D42); electromagnetism at circuit/field level for sensors and motors (D11/D13-light); thermodynamics at cycle level (D06); solid-state materials concepts (D26/D27-light); numerical methods *usage* (D42). D03 supplies the authoritative mathematics; D43 uses it.

## 5. Notation conventions (fixed for this treatise)

- Stress σ (Pa), strain ε (–), elastic modulus E (Pa), Poisson ratio ν (–), yield σ_y, ultimate σ_u, endurance limit S_e (Pa or MPa).
- Fatigue: stress amplitude σ_a, mean σ_m, stress ratio R = σ_min/σ_max, cycles N, life N_f; Paris constants C, m; ΔK in MPa·√m (state units explicitly — ASTM E399 uses MPa√m).
- Fracture: stress intensity K_I (MPa√m), fracture toughness K_Ic; J-integral J (kJ/m² or MJ/m³); energy release rate G (J/m²).
- Creep: Larson–Miller parameter P = T(C + log t_r); Norton exponent n.
- Tribology: coefficient of friction μ (–), Hertz contact pressure p_0 (Pa), contact radius a (m), Archard wear coefficient k (–); Stribeck curve regimes: boundary / mixed / hydrodynamic / EHL.
- Vibration: natural frequency f_n or ω_n (Hz, rad/s), damping ratio ζ (–), transmissibility T (–), mode shape φ(x).
- Rotordynamics: critical speed Ω_c (rpm or rad/s), whirl frequency ratio; Campbell diagram.
- Reliability: Weibull shape β, scale η; MTBF, availability A, failure rate λ (h⁻¹); safety factor n or SF; partial factors γ.
- Sensors: gauge factor GF (–), sensitivity (output/input units), charge sensitivity pC/N.
- Energy: Betz limit 16/27 ≈ 0.593; capacity factor CF (–); affinity laws for pumps/fans; isentropic efficiency η_s (–).
- SI units throughout; mm/N/MPa engineering conventions flagged where used (e.g., Paris-law C in MPa√m units).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D01 owns Newtonian/Euler mechanics fundamentals. D43 applies them to machines (linkages, cams, rotors). No re-derivation of Lagrange/Euler equations. |
| D02 Analytical Mechanics | Canonical formalisms → D02. D43 uses multibody-dynamics *application* results (constraint equations for mechanisms) without developing symplectic structure. |
| D08 Fluid Mechanics | Navier–Stokes, boundary layers, turbulence theory → D08. D43 owns *fluid machinery physics*: pump affinity laws, compressor work, cavitation in rotodynamic machines, heat-exchanger effectiveness, fan laws. |
| D09 Continuum Mechanics | Stress/strain tensors, elasticity/plasticity theory, fracture *theory* (K derivation, J-integral theory), micromechanics → D09. D43 owns *engineering application*: FEA workflows, fatigue-life use, damage-tolerance design, weld residual stress application. |
| D26–D28 Materials Physics | Materials science fundamentals → D26/D27/D28. D43 owns materials *engineering*: heat treatment, welding metallurgy, AM process physics, joining, corrosion engineering, surface treatments. Interface with tribology theory noted (contact physics fundamentals → D09/D26–28). |
| D29 Superconductivity | SC physics (BCS, flux pinning theory, materials) → D29. D43 covers SC *applications*: magnetic bearings, motors, induction heating, cables — physics of the device only. |
| D36 Plasma Physics | Plasma theory → D36. D43 covers fusion-*engineering* hardware physics (first-wall materials, divertor heat loads) at application level only. |
| D37 Geophysics | Environmental loads fundamentals → D37. D43 covers wind/seismic *engineering application* (isolation, vortex shedding, flutter design practice). |
| D38 Biophysics | Biomechanics → D38; medical device physics → D40. D43 treats bio-*adjacent* engineering applications (orthopedic implant materials fatigue, surgical-tool vibration) only at boundary level; deep device physics → D40. |
| D40 Medical Physics | All medical/clinical physics → D40. D43 excludes medical devices except as cross-reference examples of applied-physics methodology. |
| D41 Experimental Physics | Generic experimental method, detector physics, metrology → D41. D43 uses D41 method for testing practice; domain-specific tests (fatigue rigs, ballbar, NDE calibration) stay here at engineering level. |
| D42 Computational Physics | Numerical methods, FEA/CFD/MD theory, V&V foundations → D42. D43 covers engineering *use*: analysis workflows, mesh-practice rules, simulation-informed design — citing D42 for method fundamentals. |
| D13 Electronics | Circuit/device physics → D13. D43 covers sensor *signal-conditioning and instrumentation* physics (bridges, charge amplifiers, ADC chains as systems). |
| D30 Nanophysics | NEMS, quantum device physics → D30. D43 covers MEMS/NEMS *engineering applications* (accelerometers, gyroscopes as components). |
| D45 Accelerator Physics | Beams/accelerators → D45. D43 covers general rotating-machinery electromagnetics (motors/generators) at application level; beam physics excluded. |
| D23 Nuclear Physics | Reactor physics → D23/D36. D43 covers nuclear-*plant* engineering physics (thermal-hydraulics application, materials degradation) only at boundary level. |
| D39 Chemical Physics | Reaction kinetics fundamentals → D39. D43 covers corrosion *electrochemistry at engineering level* (polarization, Tafel, passivity) and fuel-cell stack engineering application. |
| D06 Thermodynamics | Cycle thermodynamics → D06. D43 covers turbine/compressor component-level thermodynamics (stage efficiency, blade cooling) — application, not new cycle theory. |

## 7. Key figures and their canonical contributions (verified)

- **Pre-modern/mechanical craft:** Archimedes (simple machines, screw); medieval clockmakers and millwrights; **Leonardo da Vinci** (notebook sketches of friction and gear teeth — early tribology/mechanism observation).
- **Steam era:** Thomas Newcomen (1712 atmospheric engine); James Watt (separate condenser 1765–69; centrifugal governor — first feedback device in machine control).
- **Mechanism science:** **Franz Reuleaux** — *Theoretische Kinematik* (1875); kinematic chains, inversion of mechanisms; catalog of ~800 mechanisms at Berlin Gewerbeakademie (1882).
- **Machine dynamics/vibration:** Robert Hooke (spring, 1678); **John Irwin Irvine** (1916 simplified critical-speed method); **A. Sommerfeld** (1904 hydrodynamic lubrication theory); **Den Hartog** (*Mechanical Vibrations*, 1928/1956) — first systematic treatment of machine vibration; **J.P. Den Hartog** also on balancing; **Nikolai Jeffcott** (1919 rotor model — the "Jeffcott rotor" used still); **A. Muszynska**, **D. Childs**, **G. Vance** (rotordynamics 20th c.).
- **Scientific management:** **Frederick Winslow Taylor**, *Principles of Scientific Management* (1911); Frank & Lillian Gilbreth (motion study, process charts); Henry Gantt (charts, 1910s).
- **Quality control:** **Walter A. Shewhart** — control charts (1924–25), *Economic Control of Quality of Manufactured Product* (1931); Dodge & Romig (acceptance sampling, 1925); later W. Edwards **Deming** (PDCA, 14 points, *Out of the Crisis* 1986) and Joseph **Juran**; Six Sigma (Motorola, 1980s); Toyota Production System (Ohno — lean manufacturing).
- **Operations research:** WWII OR groups (Blackett's "circus"; Turing's anti-submarine work); postwar simplex method (Dantzig 1947); linear programming, queueing, game theory applications.
- **Tribology:** **Coulomb** (1785 friction law); **Amontons** (1699 friction laws); **Hertz** (1882 contact); **Archard** (1953 adhesive wear law); **Blok** (1937 flash temperature); **Grubin** (1949 EHL); Ertel (1939); **Philip Jost** (1966 UK report coined "tribology"); *Journal of Lubrication Technology*/STLE founding 1964; **Frank Bowden & David Tabor**, *The Friction and Lubrication of Solids* (1950) — modern tribology founding text; **David Tabor** (hardness, friction of metals); **Horace Rigney**, **Ian Hutchings** (*Tribology: Friction and Wear of Engineering Materials*, 1992); **A.Z. Szeri**, **B.J. Hamrock**, **R. Gohar** (EHL texts); **Johnson** (*Contact Mechanics*, 1985); **Popov** (*Contact Mechanics and Friction*).
- **Fatigue:** **Wöhler** (1850s–70s fatigue testing, S–N curves); **Basquin** (1910 stress-life law); **Manson** (1953 strain-life); **Coffin** (1954); **Miner** (1945 cumulative damage); **Paris & Erdogan** (1963 crack-growth law); **S.T. Rolfe & J.M. Barsom** (fracture-safe design tradition); **T.L. Anderson** modern synthesis.
- **Fracture mechanics:** **A.A. Griffith** (1921 energy criterion); **G.R. Irwin** (1957 stress-intensity factor; 1960 "fracture dynamics"); **J. Rice** (J-integral, 1968); **F.A. McClintock**, **J.W. Hutchinson** (elastic-plastic fracture).
- **Creep:** **E.N. da C. Andrade** (creep curves, 1910); **F.H. Norton** (1929 creep law); **Larson & Miller** (1952 parameter); **Manson** (creep-fatigue interaction).
- **Corrosion:** **U.R. Evans** (passivation theory, *Corrosion and Corrosion Control* 1966); **Fontana** (*Corrosion Engineering*, 1986); **Jones** (*Principles and Prevention of Corrosion*, 1996); Wagner–Traud mixed-potential theory (1938).
- **Materials science:** **Sorby** (optical metallurgy, 1860s); **Bain** (TTT diagrams, 1930s); **Avner** (*Introduction to Physical Metallurgy*); **Geisler**, **Callister**, **Dieter** (*Mechanical Metallurgy* 1986), **Ashby** (*Materials Selection*), **Krauss**, **Porter & Easterling**, **Hosford & Caddell**.
- **Welding metallurgy:** **Graville** (HAZ theory); **Easterling**, **Kou**, **Lancaster**, **Grong** (welding physics texts).
- **Machine design education:** **Shigley** (*Mechanical Engineering Design*), **Juvinall & Marshek** (*Fundamentals of Machine Component Design*), **Budynas & Nisbett**, **Norton** (*Machine Design*), **Boresi & Schmidt**, **Ugural & Fenster**, **W. Martin**, **Rothbart**.
- **Structural mechanics:** **Timoshenko** (*History of Strength of Materials* 1953; *Theory of Elasticity* with Goodier), **Love**, **Southwell**, **Roark**; **Sadd** (*Elasticity*); **Megson** (*Aircraft Structures*).
- **FEA/computational engineering:** **Turner, Clough, Martin, Topp** (1956 direct stiffness — NASTRAN era); **Zienkiewicz**, **Bathe**, **Hughes**, **Cook**; **Bendsøe** (topology optimization, 1988–2004).
- **Vibration/dynamics measurement:** **Rayleigh** (*Theory of Sound* 1877); **Newcomb** (*Introduction to Vibration Analysis and Measurement*, 1985); **Rao** (*Mechanical Vibrations*); **Inman** (*Engineering Vibration*).
- **Multibody dynamics:** **Wittenburg** (*Dynamics of Systems of Rigid Bodies*); **Shabana** (*Dynamics of Multibody Systems*); **Hartenberg & Denavit** (1964 kinematic synthesis).
- **Vehicle dynamics:** **Gillespie** (*Fundamentals of Vehicle Dynamics*, 1992); **Genta & Morello**; **W.F. & D.L. Milliken** (*Race Car Vehicle Dynamics*, 1995); **H.B. Pacejka** ("magic formula" tire model, 1989+; *Tire and Vehicle Dynamics* 2012).
- **Rail dynamics:** **Iwnicki** (ed., *Handbook of Railway Vehicle Dynamics*).
- **Aeroelasticity/wind:** **Den Hartog** (galloping 1932, *Mechanical Vibrations*); **Bisplinghoff, Ashley & Halfman** (*Aeroelasticity*, 1955); **Scanlan & Rosenbaum** (vortex-induced vibration); **Simiu & Scanlan**, **Holmes** (*Wind Loading of Structures*); **Dyrbye & Hansen**; **Burton et al.** (*Wind Energy Handbook*).
- **Turbomachinery:** **Cumpsty** (*Compressor Aerodynamics*); **Dixon & Hall** (*Fluid Mechanics and Thermodynamics of Turbomachinery*); **Whitfield & Baines**; **Childs**, **Vance**, **Genta** (rotordynamics).
- **Sensors/instrumentation:** **Fraden** (*Handbook of Modern Sensors*); **Khandpur** (*Industrial Sensors and Controls*); **Dunphy, Garber & McIsaac** (*Fiber Optic Sensors*); **Senturia**, **Maluf & Williams** (MEMS); **Hill & Meltz** (FBG, 1978 patent; 1985 sensing paper); **Randall** (*Vibration-based Condition Monitoring*); **Giurgiutiu**, **Inman & Farrar**, **Worden & Manson** (SHM texts).
- **NDE:** **Krautkramer & Krautkramer** (*Ultrasonic Testing of Materials*); **Rose** (*Ultrasonic Guided Waves in Solid Media*); **Halmshaw** (*Industrial Radiography*); **ASM Handbook Vol. 17** (NDE).
- **Reliability:** **Weibull** (1939/1951 distribution papers); **MIL-HDBK-217** lineage; **Modarres, Rausand & Hoyland**; **O'Connor & Kleyner** (*Practical Reliability Engineering*); **Rausand & Høyland**; **Melchers** (*Structural Reliability Analysis and Prediction*); **Ditlevsen & Madsen**.
- **Standards bodies:** ASTM (fatigue E466/E468, fracture E399, K_IC E1820, ultrasonic C-series, rail/weld standards), ASME (BPVC Sections I–VIII, B31 piping, V&V 10), ISO (9000 quality, 13849 machinery safety, 17359 NDT), VDI (VDI 2230 bolted joints), IEC (functional safety 61508/61511/62061/ISO 26262), IEEE (sensor/measurement standards).
- **Casting/solidification:** **Flemings** (*Solidification Processing*, 1974); **Kurz & Fisher**; **Dantzig & Rappaz**; **Stefanescu**; **Irvine** (*Science and Engineering of Casting Solidification*); **Campbell** (*Complete Casting Handbook*).
- **Manufacturing texts:** **Groover** (*Principles of Modern Manufacturing*); **Kalpakjian & Schmid**; **Schey**; **Hosford & Caddell** (*Metal Forming*); **Dieter**; **Gibson, Rosen & Stucker** (*Additive Manufacturing Technologies*); **DebRoy et al.** (2018 *Prog. Mater. Sci.* AM review); **German** (*Powder Metallurgy*).
- **Heat treatment:** **Krauss**; **Porter & Easterling**; **Thelning**; **Totten & Howes**; **Avner**.
- **Heat transfer/fluid equipment:** **Incropera & DeWitt**; **Kays & London** (*Compact Heat Exchangers*); **Gülich** (*Centrifugal Pumps*); **Cengel & Cimbala** (fluids — boundary D08).
- **Wind energy:** **Burton, Sharpe, Jenkins & Bossanyi** (*Wind Energy Handbook*, 2nd ed. 2011); **Sorensen** (*Renewable Energy*).
- **Maglev:** **Powell & Danby** (linear synchronous motor/maglev foundations); **Gieras et al.** (linear motors); **Schweitzer & Maslen** (magnetic bearings); **Iwnicki** (rail vehicle dynamics incl. magnetic guidance).
- **Composite/sandwich structures:** **Jones** (*Mechanics of Composite Materials*); **Daniel & Ishai**; **Hyer**; **Megson** (aircraft structures); **Librescu & Song** (composite beams); **Adams & Wake**, **Kinloch** (adhesive joints); **Bickford** (bolted joints).
- **Governing standards/references:** **GUM** (JCGM 100:2008); **NIST SP 811**; CODATA 2022; ASTM Annual Book; ASME BPVC; VDI 2230; ISO 13849/IEC 61508.

## 8. Landmark experiments/evidence (engineering-physics level)

- **Wöhler's fatigue tests (1850s–70s):** rotating bending of axles; S–N curve established — founding experimental evidence for fatigue life prediction.
- **Griffith's glass-fiber fracture tests (1921):** energy-balance criterion for brittle fracture.
- **Irwin's crack-tip stress analysis (1957):** K_I linear-elastic fracture mechanics; validated against photoelasticity and compliance tests.
- **Paris & Erdogan crack-growth data (1963):** da/dN = C(ΔK)^m fits on multiple alloys — the foundation of damage-tolerant design.
- **Coffin/Manson strain-life tests (1953–54):** low-cycle fatigue data establishing ε–N relation and Coffin–Manson exponent ≈ −0.6.
- **Evans's passivation studies (1920s–60s):** electrochemical characterization of passive films and pitting.
- **Bowden & Tabor's friction experiments (1930s–50s):** metal friction as adhesion+ploughing of junctions — founding modern tribology.
- **Stribeck's lubrication curve (1902):** friction vs. bearing parameter showing three regimes — basis of bearing design.
- **Herbert's/Deming's QC data (1920s–80s):** control charts, PDCA — statistical evidence for process control.
- **Weibull's strength distribution analyses (1939–51):** weakest-link model for brittle failure scatter.
- **Pacejka's tire measurements (1970s–90s):** force/moment measurement machines establishing the magic-formula tire model.
- **Milliken's vehicle dynamics testing:** skidpad/step-steer instrumentation establishing chassis dynamics vocabulary.
- **Modal testing campaigns:** instrumented impact testing (EMA/OMA) on airframes/bridges — operational modal analysis became standard practice in the 1980s–90s.
- **NDT qualification rounds (e.g., NASA/FAA POD studies, 1990s–2000s):** hit/miss POD vs. flaw size curves driving risk-based inspection.
- **Ballbar/laser-interferometer machine tool calibration:** Renishaw ballbar tests (1980s+) quantifying geometric errors.
- **Fatigue rig standards:** ASTM E466/E468 rotating-bending and axial fatigue test protocols; fracture toughness ASTM E399/E1820.

## 9. Research literature (primary anchors)

Tier-1 primary anchors: Wöhler (1867 collected works), Griffith (1921 *Phil. Trans. R. Soc.*), Irwin (1957 *J. Appl. Mech.*), Paris & Erdogan (1963 *J. Basic Eng.*), Coffin (1954 *Trans. ASME*), Manson NACA TN 2933 (1953), Miner (1945 *J. Appl. Mech.*), Norton (1929 *Trans. ASME*), Larson & Miller (1952 *Trans. ASME*), Hertz (1882 *J. Reine Angew. Math.*), Archard (1953 *J. Appl. Phys.*), Blok (1937 *Proc. IMechE*), Grubin (1949), Stribeck (1902/1903 *Zeitschrift Ver. Dt. Ing.*), Reuleaux (1875/1876), Taylor (1911), Shewhart (1931), Deming (1986), Jost (1966 report), Bowden & Tabor (1950/1958), Basquin (1910), Weibull (1951 *J. Appl. Mech.*), Bendsøe (1989 *Struct. Optim.*), Pacejka (1989 *Vehicle Syst. Dyn.* supplement), Hill & Meltz (1985 *Optics Lett.*), DebRoy et al. (2018 *Prog. Mater. Sci.*), Evans (corrosion monographs), Turner et al. (1956 NACA stiffness paper), Den Hartog (1932 galloping paper), Scanlan (vortex-shedding work 1970s–80s).

Tier-2 texts: see BIBLIOGRAPHY.md (55+ verified entries planned).

## 10. Known pitfalls to avoid

- **Conflating D43 with "engineering handbook" material:** the treatise must explain the *physics* (why S–N curves bend, why da/dN follows Paris, why EHL films form), not merely tabulate design rules.
- **Treating empirical laws as fundamental:** Archard, Paris, Basquin, Larson–Miller, magic-formula coefficients are phenomenological — always flagged Level B/C with validity domains.
- **Safety-factor mystique:** present partial-factor/LRFD probabilistic basis, not just "SF = 2".
- **Tribology boundary:** deep contact/shear theory → D09/D26–28; D43 covers engineering use of friction/wear models, Stribeck regimes, bearing life (ISO 281 / Lundberg–Palmgren) — do not re-derive Hertz from scratch (cite D09/D01).
- **Fatigue definition drift:** distinguish stress-life (Basquin), strain-life (Coffin–Manson), crack-growth (Paris), and Miner's-rule damage accumulation — they apply to different regimes and are not interchangeable.
- **Creep vs stress relaxation vs viscoelasticity:** distinct phenomena; Larson–Miller applies to creep rupture, not stress relaxation.
- **Corrosion ≠ rust:** passivity, galvanic coupling, crevice/pitting, SCC, hydrogen embrittlement are distinct mechanisms.
- **NDE ≠ guarantee:** POD (probability of detection) and coverage fraction must be stated; "inspected" ≠ "flaw-free".
- **Reliability ≠ safety:** MTBF, availability, failure rate are distinct metrics; bathtub curve assumptions matter.
- **FEA is not proof:** mesh convergence, boundary-condition fidelity, material-model validity, and V&V are part of the physics claim (cross-ref D42).
- **Units traps:** Paris-law C depends on units (MPa√m vs ksi√in); always state units; K_IC ~ MPa√m vs ksi√in conversion; Larson–Miller C constant varies by material class.
- **Vehicle dynamics terminology:** understeer/oversteer gradients, slip angle vs slip ratio, weight transfer — define precisely; tire "magic formula" is an empirical fit, not a fundamental law.
- **Maglev/linear-motor boundary:** propulsion fundamentals → D45/D11; D43 covers vehicle-level dynamics and levitation force physics only.
- **Additive manufacturing hype discipline:** defect physics (keyholing, lack of fusion, balling) are real; property claims must cite process-structure-property data.
- **Historical misattribution:** Reuleaux ≠ first kinematician (Hellenistic automata, al-Jazari precede); Taylor ≠ inventor of time study (Gilbreths, Babbage); "tribology" coined 1966 by Jost, not a timeless field name; Jevons? no. Shewhart's charts predate Deming's PDCA by decades.
- **Human factors quantification:** Swiss-cheese and HFACS are heuristic models, not quantitative physics — flag Level C/D appropriately.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50,000 words (target 75,000); hierarchical topic tree delivered in TOC file; bibliography verified real works only; audit file `audit/PHYS-D43_AUDIT.md` signed off before COMPLETE status; metadata `00_metadata.json` updated per installment.
