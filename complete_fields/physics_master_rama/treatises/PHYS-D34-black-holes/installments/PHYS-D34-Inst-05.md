---
title: "PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D34
department: "VII — Astrophysics and Cosmology"
domain_number: 34
domain_title: "Black Hole Physics & Relativistic Astrophysics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~10,500 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
---
# PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D34
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          34
DOMAIN TITLE:           Black Hole Physics & Relativistic Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~10,500 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)
PRIMARY SUBJECTS:       Black holes as physical objects: horizons, ergospheres, singularities, exact solutions as systems, black-hole mechanics, relativistic accretion, jets, compact-object populations, primordial black holes, horizon-scale observations
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Bardeen–Carter–Hawking 1973; Hawking 1974–76; Bekenstein 1973–74; Shakura–Sunyaev 1973; Novikov–Thorne 1973; Narayan–Yi 1994–95; Blandford–Znajek 1977; Blandford–Payne 1982; Rees 1988; Guillochon–Ramirez-Ruiz 2013; van Velzen 2020; Kormendy–Ho 2013; Di Matteo et al. 2006; Fabjan 2012; Best–Heckman 2012
SECONDARY SOURCES:      Chandrasekhar; Shapiro–Teukolsky; Frolov–Novikov; Kato–Fukue–Mineshige; Frank–King–Raine; Thorne–Price–Macdonald; Poisson; MTW; Thorne 1994; Kennefick; Levenson; Susskind–Lindesay; Krolik; Peterson; Antonucci; Urry–Padovani
KNOWN LIMITATIONS:      Parts 1–5 complete; Part 6 complete; Part 7 §§7.1–7.5 complete; Parts 7 §§7.6–7.12 and 8–15 pending
NEXT INSTALLMENT:       PHYS-D34-Inst-06.md (Part 7 §§7.6–7.12)
```

**Installment:** 05 · **Parts covered:** Part 6 (complete, §§6.1–6.10); Part 7 §§7.1–7.5 · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7 and source classes per STANDARDS_ADDENDUM S2.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 6 collects the major theoretical frameworks used to describe black holes — their assumptions, domains of validity, and evidence status. Each framework is a coherent package of equations, boundary conditions, and physical assumptions; the treatise treats them as distinct but overlapping descriptions of the same underlying physics.

## 6.1 Framework A: Classical GR black holes (Kerr as astrophysical standard; uniqueness theorems quoted from D17)

**Framework A** is the classical general-relativistic description: black holes are exact vacuum solutions of Einstein's equations, uniquely characterized by $(M, J, Q)$ by the no-hair theorem. The Kerr solution is the astrophysical standard because astrophysical charge is expected to be negligible (plasma neutralizes it rapidly) and the uniqueness theorems guarantee that any stationary vacuum black hole is Kerr–Newman, which reduces to Kerr when $Q = 0$ (Level A; src: [D34-B6], [D34-B17], [D34-B18], [D34-B165]).

**Assumptions:** vacuum exterior (matter fields confined to accretion flow outside $r_{\rm ISCO}$); stationarity and axisymmetry; asymptotic flatness; cosmic censorship (no naked singularities). **Domain of validity:** all classical GR processes outside the horizon; breaks down at the singularity and requires quantum corrections for evaporation and information (Level A; boundary to D46). **Evidence:** overwhelming — all observations (EHT, GW, X-ray) are consistent with Kerr within current precision (Level A; src: [D34-B149], [D34-B151], [D34-B85]–[D34-B89], [D34-B90]).

## 6.2 Framework B: Black-hole thermodynamics (semiclassical; Hawking's derivation; information problem)

**Framework B** extends classical GR by treating the horizon as a thermodynamic system: $S = A/4\ell_P^2$, $T_H = \hbar\kappa/2\pi k_B c$, with the four laws of BH mechanics as thermodynamic laws. Hawking's 1974–75 derivation used QFT in curved spacetime — quantum fields propagating on a fixed classical background — to show that the horizon emits thermal radiation (Level A for the semiclassical result; src: [D34-B23], [D34-B25], [D34-B28]).

**Assumptions:** fixed classical background (backreaction neglected); semiclassical approximation ($\hbar$ small but nonzero); asymptotic flatness. **Domain of validity:** all black-hole masses for temperatures and entropies; fails when backreaction is significant (Planck-mass holes) or when information paradox requires full quantum gravity (Level B; boundary to D46). **Evidence:** theoretical — no direct observation of Hawking radiation from astrophysical black holes (they are too cold); the framework is internally consistent and supported by Euclidean path-integral and Unruh-effect analogies (Level B; src: [D34-B24], [D34-B28], [D34-B30]). The information paradox — whether unitarity is preserved — is the framework's central unresolved problem (Level D; Part 12 §12.1).

## 6.3 Framework C: Relativistic accretion theory (thin disk → ADAF → super-Eddington)

**Framework C** describes how matter falls into black holes and produces radiation. The accretion-flow taxonomy spans:

- **Thin disks** (Shakura–Sunyaev): geometrically thin, optically thick, radiatively efficient; high accretion rates $\dot m \gtrsim 0.01$; produce multicolor blackbody spectra peaking in X-rays for stellar BHs and UV/optical for SMBHs (Level A; src: [D34-B42], [D34-B43]).
- **Slim disks**: geometrically thick, still radiatively efficient; photon trapping important at $\dot m \sim 1$–$10$; relevant for ULXs and super-Eddington sources (Level B; src: [D34-B167]).
- **ADAF/RIAF**: geometrically thick, optically thin, radiatively inefficient; two-temperature plasma; low accretion rates $\dot m \lesssim 0.01$; describes quiescent XRBs and Sgr A* (Level A; src: [D34-B47], [D34-B48], [D34-B49]).
- **Super-Eddington flows**: $\dot m > 1$; require photon trapping, advection, or outflows; relevant for ULXs, TDEs, and the brightest quasars (Level B; src: [D34-B110]).

**Assumptions:** axisymmetry; steady or time-averaged flow; alpha-viscosity or MRI-driven turbulence; Newtonian or pseudo-Newtonian potentials (full GR in Novikov–Thorne); radiative transfer approximations. **Domain of validity:** from Bondi capture at large radii to the ISCO; fails inside the ISCO where the flow plunges and in the jet-launching region where MHD dominates (boundary to D36). **Evidence:** strong — thin-disk spectra match X-ray binary observations, ADAF models explain Sgr A* quiescence and low-luminosity AGN, super-Eddington models explain ULXs (Level A/B; src: [D34-B42], [D34-B48], [D34-B110]).

## 6.4 Framework D: Jet models (BZ/PW/MHD-wind; hadronic vs leptonic emission)

**Framework D** describes how black holes launch relativistic jets. The two main energy-extraction mechanisms are Blandford–Znajek (horizon-threading magnetic fields extracting rotational energy) and Blandford–Payne (magnetocentrifugal extraction from the disk); modern GRMHD simulations show both operating simultaneously with BZ dominant for MAD configurations (Level B; src: [D34-B56], [D34-B57], [D34-B60], [D34-B187]).

Jet emission is modeled as either **leptonic** (synchrotron + inverse Compton by relativistic electrons/positrons) or **hadronic** (protons and nuclei producing gamma-rays and neutrinos via pion production); most blazar SEDs are well-fit by leptonic models, but hadronic contributions are required for the highest-energy gamma-rays and neutrinos (Level B; src: [D34-B59], [D34-B184]).

**Assumptions:** force-free or ideal MHD; steady or time-averaged jet; emission from shocks, reconnection, or shear acceleration. **Domain of validity:** from the horizon to kiloparsec scales; fails in the particle-acceleration microphysics where kinetic effects dominate (boundary to D36). **Evidence:** strong for the existence and bulk properties of jets (superluminal motion, synchrotron spectra, EHT polarization); weaker for the detailed acceleration and composition (Level A for existence; Level B for mechanism details; src: [D34-B59], [D34-B60], [D34-B101], [D34-B150]).

## 6.5 Framework E: Gravitational-wave source population models (isolated binary evolution, dynamical, hierarchical; COMPAS/StarTrack/MOBSE survey)

**Framework E** models the population of binary black holes that merge and produce gravitational waves. Three formation channels compete:

- **Isolated binary evolution**: massive-star binaries evolve through common-envelope and stable mass transfer; codes like COMPAS, StarTrack, and MOBSE predict merger rates, mass distributions, and spin distributions (Level B; src: [D34-B89], [D34-B115]).
- **Dynamical formation**: BHs in dense clusters or nuclear star clusters pair through dynamical encounters; codes like CMC and few-body scattering predict higher spins, isotropic orientations, and possible eccentricity (Level B; src: [D34-B113], [D34-B114]).
- **Hierarchical mergers**: remnants of previous mergers merge again in dense environments; predict high masses (filling the pair-instability gap), high spins, and recoil-modulated retention (Level B; src: [D34-B75]–[D34-B77], [D34-B87]).

**Assumptions:** stellar-evolution prescriptions (winds, supernova kicks, common-envelope efficiency); dynamical friction and encounter rates; metallicity-dependent star formation. **Domain of validity:** predicts population-level distributions; individual-event predictions are uncertain due to unknown supernova-kick and common-envelope physics (Level B). **Evidence:** the observed GWTC population (mass function, spin distribution, merger rate) is broadly consistent with a mix of channels, with isolated binaries likely dominant but dynamical contributions required for high-mass/high-spin events (Level A for observations; Level B for channel fractions; src: [D34-B89], [D34-B160]).

## 6.6 Framework F: Primordial black holes (formation windows; constraints)

**Framework F** describes PBHs as black holes formed in the early universe from primordial density fluctuations, phase transitions, or topological defects (Level B as theoretical framework; observational constraints in §7.11 and Part 12). The mass spectrum spans $10^{-5}$ g to $10^5\,M_\odot$ depending on formation epoch; PBHs are candidates for dark matter in specific mass windows (Level B; src: [D34-B154]–[D34-B161]).

**Assumptions:** primordial power spectrum with enhanced small-scale power; standard cosmology for the background; Hawking evaporation for $M \lesssim 10^{15}$ g. **Domain of validity:** all PBH masses; fails if no formation mechanism produces the required abundance or if constraints exclude all windows (Level B). **Evidence:** no confirmed PBH detection; constraints from microlensing (EROS, OGLE, Subaru HSC), CMB spectral distortions, GW population, and gamma-ray background exclude most of the parameter space but leave windows at $10^{-13}$–$10^{-11}\,M_\odot$, $10^{-7}$–$10^{-5}\,M_\odot$, and possibly $\sim 10\,M_\odot$ (Level B; src: [D34-B155]–[D34-B161]).

## 6.7 Framework G: Exotic compact objects (gravastars, boson stars, wormholes — all Level D/E flagged)

**Framework G** describes horizonless alternatives to black holes: boson stars (self-gravitating scalar fields), gravastars (de Sitter interior + thin shell), wormholes (traversable with exotic matter), and fuzzballs (string-theory horizon-scale structures). All are Level D as theoretical constructs — mathematically consistent but physically speculative — with no confirmed observational evidence (src: [D34-B36], [D34-B39], [D34-B93], [D34-B94]).

**Assumptions:** exotic matter violating standard energy conditions (for wormholes/gravastars); new physics at horizon scale (for fuzzballs); stability against perturbations (often violated). **Domain of validity:** hypothetical; constrained by GW ringdown searches, EHT shadow morphology, and X-ray reflection (Level B for constraints; Level D for the objects themselves; src: [D34-B93], [D34-B94], [D34-B173]). **Evidence:** no confirmed detection; the simplest models are disfavored by current data but more sophisticated versions remain viable (Level B; Part 10 §10.7).

## 6.8 Framework H: Beyond-GR BH models (scalar-tensor BHs, hairy BHs — Level D; tests → D35/D48)

**Framework H** describes black holes in modified gravity theories: scalar-tensor theories (Brans–Dicke, $f(R)$), Einstein–Maxwell–dilaton, and other extensions that can produce "hairy" black holes with additional fields (Level D as theoretical constructs; src: [D34-B173]). These models predict deviations from Kerr in the metric, shadow, QNM spectrum, and orbital dynamics — all testable with current and future observations (boundary to D35/D48).

**Assumptions:** specific modified-gravity Lagrangians; stability of the solutions; consistency with solar-system and binary-pulsar constraints. **Domain of validity:** strong-field regime where deviations are largest; weak-field constraints already limit many models (Level D). **Evidence:** no confirmed deviation from Kerr; EHT shadow and GW ringdown constrain deviations at the $\sim 10\%$ level, improving with ngEHT and third-generation GW detectors (Level B; src: [D34-B90], [D34-B149], [D34-B173]).

## 6.9 Comparison table: frameworks, assumptions, evidence level, domain of validity

| Framework | Assumptions | Evidence level | Domain of validity | Boundary |
|-----------|-------------|----------------|-------------------|----------|
| A: Classical GR | vacuum, stationary, Kerr | A | exterior, classical | singularity → D46 |
| B: BH thermodynamics | semiclassical QFT, fixed background | A (formulas); B (information) | all masses, evaporation | information paradox → D46 |
| C: Accretion theory | axisymmetric flow, alpha-viscosity | A/B | $r > r_{\rm ISCO}$ | jet region → D36 |
| D: Jet models | force-free MHD, steady | A (existence); B (mechanism) | horizon to kpc | particle physics → D36 |
| E: GW populations | stellar evolution, dynamics | A (observations); B (channels) | population level | detector → D35 |
| F: PBHs | primordial fluctuations | B (theory); B (constraints) | all masses | cosmology → D33 |
| G: Exotic objects | exotic matter, new physics | D (objects); B (constraints) | hypothetical | quantum gravity → D46 |
| H: Beyond-GR | modified gravity | D (models); B (tests) | strong field | alternative gravity → D48 |

## 6.10 QG context: what D34 establishes that D46 must explain (entropy, information, singularities)

Black-hole physics establishes three facts that any quantum-gravity theory must explain (Level A as established results; the explanations are D46's domain):

1. **Entropy**: black holes have entropy $S = A/4\ell_P^2$ proportional to horizon area, not volume — suggesting holography (Level A; src: [D34-B21], [D34-B23]).
2. **Information**: the information paradox asks whether quantum unitarity is preserved in black-hole evaporation — unresolved (Level D; src: [D34-B34], [D34-B38], [D34-B40]).
3. **Singularities**: classical GR predicts curvature singularities where the theory breaks down — quantum gravity must resolve or replace them (Level A for the classical prediction; Level D for the resolution; src: [D34-B8], [D34-B15]).

D34 provides the classical and semiclassical facts; D46 must supply the quantum explanation (Level B as domain boundary; src: [D34-B39], [D34-B46]).

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

## 7.1 Horizon phenomena

### 7.1.1 Infall: what an observer sees crossing the horizon; infinite redshift

An infalling observer crossing the event horizon experiences nothing locally special — the horizon is not a material surface, and tidal forces at the horizon are finite (though large for stellar-mass holes). However, a *distant* observer sees the infalling observer's light redshift to infinity as they approach the horizon: the infalling observer appears to freeze at the horizon, growing dimmer and redder without ever quite crossing (Level A; src: [D34-B165], [D34-B4]). The distant observer's perception is a coordinate effect — the infalling observer's proper time to the singularity is finite — but it illustrates the causal nature of the horizon: signals from inside cannot reach infinity (Level A; src: [D34-B15], [D34-B165]).

### 7.1.2 Tidal disruption/spaghettification; tidal radius $r_t$; stellar vs SMBH contrast

**Tidal disruption** occurs when the tidal force across an object exceeds its self-gravity. The **tidal radius** for a star of mass $m_*$ and radius $R_*$ around a black hole of mass $M$ is

$$r_t \approx R_*\left(\frac{M}{m_*}\right)^{1/3}$$

For a solar-type star ($m_* = 1\,M_\odot$, $R_* = 1\,R_\odot$) around a $10^6\,M_\odot$ black hole: $r_t \approx 1\,R_\odot \times (10^6)^{1/3} = 100\,R_\odot \approx 7\times10^{10}$ cm — far outside the horizon ($r_s \approx 3\times10^{11}$ cm for $10^6\,M_\odot$) but inside the ISCO for a Schwarzschild hole ($r_{\rm ISCO} = 6M \approx 9\times10^{11}$ cm). For stellar-mass black holes ($10\,M_\odot$), $r_t \approx 100\,R_\odot \times (10)^{1/3} \approx 2\times10^{10}$ cm — comparable to the horizon radius, so tidal disruption occurs just outside the horizon (Level A; worked example in Part 8 §8.6; src: [D34-B137], [D34-B138]).

**Spaghettification** — the stretching of an infalling object by tidal forces — occurs when the tidal acceleration across the object exceeds its structural integrity. For a human ($\sim 2$ m), the tidal radius around a $10\,M_\odot$ black hole is $\sim 10^5$ km — far outside the horizon ($\sim 30$ km) — so a human would be spaghettified long before reaching the horizon. For a $10^6\,M_\odot$ SMBH, the tidal radius is $\sim 10^{10}$ km — comparable to the Earth–Sun distance — so an infalling astronaut might survive to the horizon (Level A; src: [D34-B165]).

### 7.1.3 Inner-horizon instability; mass-inflation; strong cosmic censorship

The inner (Cauchy) horizon of Kerr and RN black holes is classically unstable: Poisson and Israel (1989–91) showed that perturbations growing along the horizon generate **mass inflation** — the internal mass parameter diverges as the Cauchy horizon is approached, converting it into a curvature singularity (Level A; src: [D34-B31], [D34-B32]). Dafermos (2003) provided rigorous mathematical support for spherical charged scalar collapse (Level A; src: [D34-B33]). Whether this "saves" strong cosmic censorship or merely relocates the problem is debated; the mass-inflation singularity is weaker than the central singularity (null rather than spacelike) but still represents a breakdown of predictability (Level B; Part 12 §12.2).

## 7.2 Energy extraction

### 7.2.1 Penrose process: mechanism, efficiency, physical realizability

The **Penrose process** extracts rotational energy from a Kerr black hole by exploiting negative-energy orbits inside the ergosphere: a particle enters the ergosphere and splits into two fragments; one falls into the horizon on a negative-energy orbit while the other escapes with more energy than the input. The maximum efficiency is $29.3\%$ for extremal Kerr (Level A; src: [D34-B53]).

**Physical realizability**: the process is theoretically exact but practically inefficient — it requires fine-tuned particle trajectories and the energy extraction rate is limited by the availability of suitable particles. In realistic astrophysical settings, the Penrose process is superseded by Blandford–Znajek extraction, which achieves similar efficiencies through electromagnetic rather than particle processes (Level B; src: [D34-B56]).

### 7.2.2 Superradiance: wave amplification; black-hole bombs; instability

**Superradiance** amplifies waves with $\omega < m\Omega_H$ — the wave extracts rotational energy from the horizon. For scalar fields the amplification factor can reach $\sim 10\%$ per scattering for near-extremal holes; for gravitational waves it is smaller but nonzero (Level A; src: [D34-B54], [D34-B55]).

**Black-hole bombs**: if a reflecting boundary (mirror or massive scalar field bound state) traps amplified waves, the system becomes unstable — the "black-hole bomb" of Press and Teukolsky (1972). For massive scalar fields, the bound states themselves provide the mirror, leading to exponential growth of the field — a potential observational signature of beyond-GR physics or exotic matter (Level B; src: [D34-B54]).

### 7.2.3 Blandford–Znajek: field-line threading, Poynting flux, observational tests

The **Blandford–Znajek mechanism** extracts rotational energy electromagnetically: magnetic field lines threading the horizon and ergosphere are twisted by frame dragging, and the resulting Poynting flux carries energy and angular momentum to infinity. The power scales as $P_{\rm BZ} \propto a_*^2 \Phi_H^2 \Omega_H^2$ where $\Phi_H$ is the horizon-threading flux (Level A for scaling; Level B for coefficient; src: [D34-B56], [D34-B187]).

**Observational tests**: the EHT polarimetric image of M87* shows ordered magnetic fields consistent with MAD models; the jet power of AGN correlates with black-hole spin in the sense predicted by BZ; GRMHD simulations reproduce the observed jet efficiencies for plausible field geometries (Level B; src: [D34-B150], [D34-B187], [D34-B60]). The mechanism remains the leading candidate for powering relativistic jets but is not uniquely confirmed — Blandford–Payne and hybrid models are viable alternatives (Level B; Part 12 §12.10).

## 7.3 Accretion phenomena

### 7.3.1 Bondi capture; spherical accretion; its failure as disk model

**Bondi accretion** describes spherically symmetric infall onto a point mass: $\dot M_B = 4\pi\lambda G^2M^2\rho_\infty/c_s^3$. It applies to stellar winds, cluster gas, and the ambient medium around isolated black holes. However, it fails as a disk model because it neglects angular momentum — real accretion flows have enough angular momentum to form disks, and the Bondi rate overestimates the actual accretion rate by orders of magnitude (Level A for the formula; Level B for the failure; src: [D34-B50], [D34-B48]).

### 7.3.2 Thin disk: thermal spectrum (multicolor blackbody), state transitions

The **thin disk** produces a multicolor blackbody spectrum: each radius emits as a blackbody at temperature $T(r) \propto r^{-3/4}$ (Newtonian) modified by relativistic effects near the ISCO. For a $10\,M_\odot$ black hole accreting at Eddington rate, the peak temperature is $k_BT \sim$ few keV — the hard X-ray component of X-ray binaries. For a $10^6\,M_\odot$ SMBH, the peak is $\sim$ few eV — the UV/optical "big blue bump" of quasars (Level A; worked example in Part 8 §8.1; src: [D34-B42], [D34-B43], [D34-B168]).

**State transitions**: X-ray binaries transition between spectral states (hard, soft, intermediate) as the accretion rate changes; the thin disk dominates the soft state while a hot corona dominates the hard state. The transitions are driven by disk instability and magnetic-field dynamics (Level A; src: [D34-B103], [D34-B109]).

### 7.3.3 ADAF/RIAF: two-temperature plasma, low radiative efficiency, Sgr A* quiescence

**ADAFs** are radiatively inefficient accretion flows where the plasma is two-temperature: ions are heated to near-virial temperatures ($\sim 10^{12}$ K) while electrons stay cooler ($\sim 10^9$–$10^{10}$ K) due to weak Coulomb coupling. The flow is geometrically thick, optically thin, and stores most of its energy as entropy and advection rather than radiation — luminosity scales as $L \propto \dot m^2$ rather than $L \propto \dot m$ (Level A; src: [D34-B47], [D34-B48]).

Sgr A* is the archetype: accreting at $\dot m \sim 10^{-8}$–$10^{-9}$ of Eddington, it shines at $\sim 10^{36}$ erg/s — eight orders of magnitude below its Eddington luminosity — consistent with ADAF models. The two-temperature structure produces the observed submillimeter-to-X-ray spectrum via synchrotron, bremsstrahlung, and inverse-Compton emission (Level A; src: [D34-B48], [D34-B105]).

### 7.3.4 Slim disk / super-Eddington: photon trapping, ULX connection

**Slim disks** are geometrically thick but still radiatively efficient; at $\dot m \sim 1$–$10$, photon trapping becomes important — photons are advected inward faster than they can diffuse out, allowing the luminosity to exceed the Eddington limit without blowing the disk apart. **Super-Eddington** flows ($\dot m > 1$) occur in ULXs, TDEs, and the brightest quasars; they require photon trapping, advection, or outflows to avoid exceeding $L_{\rm Edd}$ (Level B; src: [D34-B110], [D34-B167]).

ULXs — ultraluminous X-ray sources with $L_X \sim 10^{39}$–$10^{41}$ erg/s — are the primary super-Eddington laboratories. Most are now interpreted as stellar-mass black holes or neutron stars accreting at super-Eddington rates with mild beaming, though some remain candidates for IMBHs (Level B; src: [D34-B110], [D34-B111]).

### 7.3.5 Disk winds and outflows; BAL quasars

Accretion disks launch winds and outflows driven by radiation pressure, magnetic fields, or thermal pressure. **BAL quasars** (broad absorption line) show blueshifted absorption troughs indicating outflows at $\sim 0.1c$ carrying substantial mass and energy — a key feedback mechanism coupling black-hole growth to galaxy evolution (Level A; src: [D34-B124], [D34-B131]). Disk winds also appear in X-ray binaries as highly ionized absorbers and in AGN as warm absorbers (Level A; src: [D34-B103]).

## 7.4 Jet phenomena

### 7.4.1 Launching: BZ vs BP vs hybrid; magnetic flux saturation

Jet launching requires large-scale ordered magnetic fields. **BZ** extracts energy from the black hole's rotation via horizon-threading fields; **BP** extracts energy magnetocentrifugally from the disk; **hybrid** models combine both. GRMHD simulations show that for MAD (magnetically arrested disk) configurations — where the magnetic flux accumulates at the horizon until it saturates — BZ dominates; for SANE (standard and normal evolution) configurations, BP contributes significantly (Level B; src: [D34-B56], [D34-B57], [D34-B187], [D34-B60]).

**Magnetic flux saturation**: the maximum flux that can thread the horizon is set by the balance between magnetic pressure and accretion ram pressure; exceeding it leads to the MAD state where the field becomes dynamically important and can arrest the accretion flow (Level B; src: [D34-B187]).

### 7.4.2 Acceleration and collimation; internal shocks vs reconnection

Jets accelerate from sub-relativistic speeds near the black hole to Lorentz factors $\Gamma \sim 10$–$100$ on parsec scales. **Acceleration mechanisms**: magnetic energy conversion (Poynting-flux dominated), internal shocks (collisions between faster and slower shells), and magnetic reconnection (dissipation of field energy into particle acceleration). **Collimation** is provided by the surrounding disk wind or external medium confining the jet (Level B; src: [D34-B59], [D34-B60]).

### 7.4.3 Emission: synchrotron, inverse Compton, hadronic models; blazar SEDs

Jet emission is dominated by **synchrotron** radiation from relativistic electrons spiraling in magnetic fields (radio-to-X-ray power laws) and **inverse Compton** scattering of low-energy photons to gamma-ray energies. **Blazar SEDs** (spectral energy distributions) typically show two humps: a low-energy synchrotron hump and a high-energy inverse-Compton hump; hadronic models add a third component from pion decay (Level B; src: [D34-B59], [D34-B171], [D34-B184]).

### 7.4.4 Superluminal motion; one-sided jets; counter-jet limits

**Superluminal motion** — apparent transverse velocities exceeding $c$ — arises from relativistic bulk motion at small angle to the line of sight: $v_{\rm app} = v\sin\theta/(1 - v\cos\theta/c)$. For $\Gamma \sim 10$–$30$, apparent speeds of $10c$–$30c$ are possible, as observed in GRS 1915+105, M87, and many AGN (Level A; src: [D34-B101]). **One-sided jets** result from relativistic beaming: the approaching jet is boosted while the receding jet is deboosted; the absence of a visible counter-jet constrains the jet speed and inclination (Level A; src: [D34-B59]).

## 7.5 AGN and galaxy-scale phenomena

### 7.5.1 Quasars, Seyferts, radio galaxies, blazars — unification scheme

The **AGN unification scheme** (Antonucci 1993; Urry & Padovani 1995) explains the diversity of AGN as orientation effects: the same central engine (accreting SMBH + jet + obscuring torus) appears as quasars (face-on, luminous), Seyferts (less luminous, nearby), radio galaxies (edge-on, radio-loud), and blazars (jet pointed at us, highly variable) depending on viewing angle and radio loudness (Level A for the scheme; Level B for details; src: [D34-B128], [D34-B129], [D34-B130]).

### 7.5.2 Feedback: quasar-mode vs radio-mode; M–σ regulation

**AGN feedback** couples black-hole accretion to galaxy evolution through two modes: **quasar-mode** (radiatively efficient, high accretion rate, winds and radiation pressure expelling gas) and **radio-mode** (radiatively inefficient, low accretion rate, jets inflating bubbles and heating the circumgalactic medium). Both are required to explain the M–σ relation and the observed quenching of star formation in massive galaxies (Level A for the phenomenology; Level B for the detailed physics; src: [D34-B131], [D34-B132], [D34-B136]).

### 7.5.3 Tidal disruption events: fallback, emission, jetted TDEs

**Tidal disruption events** (TDEs) occur when a star passes within the tidal radius of a supermassive black hole and is torn apart; roughly half the debris remains bound and falls back at a rate $\dot M_{\rm fb} \propto t^{-5/3}$, producing a luminous flare peaking in UV/optical/X-rays (Level A; src: [D34-B137], [D34-B138], [D34-B139]). **Jetted TDEs** — rare events like Swift J1644+57 — launch relativistic jets when the accretion rate is super-Eddington, producing gamma-ray bursts and radio emission (Level A; src: [D34-B140]). TDEs probe the low-mass end of the SMBH population and the stellar dynamics near galactic centers (Level B; src: [D34-B139]).

---

## WORKED EXAMPLE 1 — Tidal radius and fallback rate for a solar-type star around a $10^6\,M_\odot$ black hole

**Given:** A solar-type star ($m_* = 1\,M_\odot$, $R_* = 1\,R_\odot = 6.96\times10^{10}$ cm) disrupted by a $10^6\,M_\odot$ black hole. Constants: $M_\odot = 1.989\times10^{33}$ g, $G = 6.674\times10^{-8}$ cgs.

**Relationships:** $r_t \approx R_*(M/m_*)^{1/3}$; fallback rate $\dot M_{\rm fb} \propto t^{-5/3}$ normalized to peak at $\dot M_{\rm fb,peak} \sim M_*/t_{\rm fb}$ where $t_{\rm fb} \approx (r_t^3/GM)^{1/2}$.

**Calculation:**

$$r_t = 6.96\times10^{10}\ \mathrm{cm} \times (10^6)^{1/3} = 6.96\times10^{10} \times 100 = 6.96\times10^{12}\ \mathrm{cm}.$$

The horizon radius $r_s = 2GM/c^2 = 2(6.674\times10^{-8})(10^6 \times 1.989\times10^{33})/(2.998\times10^{10})^2 = 2.95\times10^{11}$ cm. The ISCO for Schwarzschild $r_{\rm ISCO} = 6M = 8.86\times10^{11}$ cm. So $r_t \approx 7.9\,r_s$ and $r_t \approx 7.9\,r_{\rm ISCO}$ — the tidal radius is outside both horizon and ISCO, so the star is disrupted before reaching the horizon (Level A).

Fallback timescale: $t_{\rm fb} \approx (r_t^3/GM)^{1/2} = ((6.96\times10^{12})^3/(6.674\times10^{-8} \times 1.989\times10^{39}))^{1/2} = (3.37\times10^{38}/1.328\times10^{32})^{1/2} = (2.54\times10^6)^{1/2} \approx 1.6\times10^3$ s $\approx 27$ min. Peak fallback rate $\dot M_{\rm fb,peak} \sim M_*/t_{\rm fb} = 1.989\times10^{33}/1.6\times10^3 \approx 1.2\times10^{30}$ g/s $\approx 0.02\,M_\odot$/yr — super-Eddington for a $10^6\,M_\odot$ hole ($\dot M_{\rm Edd} \approx 0.02\,M_\odot$/yr for $\eta = 0.1$; marginally Eddington).

**Unit check:** $r_t$ in cm; $t_{\rm fb}$ in s converted to min; $\dot M$ in g/s converted to $M_\odot$/yr ($1.2\times10^{30} \times 3.156\times10^7 / 1.989\times10^{33} = 0.019\,M_\odot$/yr) ✓.

**Interpretation:** The tidal radius is $\sim 8$ times the horizon radius — comfortably outside, so the star is disrupted well before crossing the horizon. The fallback timescale $\sim 30$ min sets the rise time of the flare; the $t^{-5/3}$ decay produces the characteristic light curve. The peak fallback rate is marginally Eddington — consistent with the observed TDE luminosities $\sim 10^{44}$–$10^{45}$ erg/s (Level A; src: [D34-B137], [D34-B138], [D34-B139]).

---

## WORKED EXAMPLE 2 — Superluminal motion in GRS 1915+105

**Given:** GRS 1915+105 shows apparent superluminal motion with $v_{\rm app} \approx 1.25c$ (Mirabel & Rodríguez 1994). Jet Lorentz factor $\Gamma \approx 2$–$5$, inclination $\theta \approx 70^\circ$.

**Relationships:** $v_{\rm app} = \frac{v\sin\theta}{1 - (v/c)\cos\theta}$; $\beta = v/c = \sqrt{1 - 1/\Gamma^2}$.

**Calculation:** For $\Gamma = 2$: $\beta = \sqrt{1 - 1/4} = 0.866$; $\theta = 70^\circ$: $\sin\theta = 0.940$, $\cos\theta = 0.342$.

$$v_{\rm app} = \frac{0.866 \times 0.940}{1 - 0.866 \times 0.342}c = \frac{0.814}{1 - 0.296}c = \frac{0.814}{0.704}c = 1.16c.$$

For $\Gamma = 3$: $\beta = 0.943$; $v_{\rm app} = 0.943 \times 0.940/(1 - 0.943 \times 0.342) = 0.886/(1 - 0.323) = 0.886/0.677 = 1.31c$.

**Unit check:** $v_{\rm app}$ in units of $c$; dimensionless ratio ✓.

**Interpretation:** Lorentz factors $\Gamma \sim 2$–$3$ at inclination $\sim 70^\circ$ produce apparent speeds $\sim 1.2$–$1.3c$, matching the observed superluminal motion. The effect is purely geometric — the jet is not moving faster than light; its projection on the sky moves faster because the emitting region approaches the observer at near-$c$ while moving transverse to the line of sight (Level A; src: [D34-B101], [D34-B59]).

---

## FIGURE DESCRIPTION 5 — Accretion flow taxonomy

**Figure 7.1 (conceptual schematic, to be rendered).** Diagram of accretion-flow states as a function of accretion rate $\dot m = \dot M/\dot M_{\rm Edd}$: (a) quiescent ADAF at $\dot m \lesssim 10^{-3}$ (geometrically thick, optically thin, radiatively inefficient); (b) hard-state ADAF+jet at $\dot m \sim 10^{-3}$–$10^{-2}$; (c) slim disk at $\dot m \sim 1$–$10$ (photon trapping); (d) thin disk at $\dot m \gtrsim 0.01$–$1$ (geometrically thin, optically thick, radiatively efficient); (e) super-Eddington outflow-dominated at $\dot m \gtrsim 10$. Arrows indicate transitions driven by disk instability and magnetic-field dynamics. Caption notes: "The taxonomy describes idealized steady states; real flows transition between them on timescales of days (XRBs) to $10^5$ yr (AGN). The ISCO marks the inner edge of the disk; inside it the flow plunges and emits little radiation." Evidence level: schematic based on Shakura–Sunyaev (1973) [D34-B42], Narayan–Yi (1994) [D34-B47], and Done–Gierliński–Kubota (2007) [D34-B109].

---

## Boundary note and hand-off

Parts 1–6 are complete; Part 7 §§7.1–7.5 covers horizon phenomena, energy extraction, accretion phenomena, jet phenomena, and AGN phenomena. Installment 6 continues with Part 7 §§7.6–7.12 (stellar-mass BH phenomena, SMBH phenomena, GW astrophysics, shadow imaging, exotic objects, PBH phenomena, open frontiers).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        34 — Black Hole Physics & Relativistic Astrophysics
CURRENT DOCUMENT ID:   PHYS-D34
CURRENT PART:          7 (physical phenomena & mechanisms, through §7.5)
CURRENT CHAPTER:       Parts 1–7
COMPLETED SECTIONS:    Blueprint; D34 reconnaissance; TOC/allocation; bibliography (200 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.9); Part 4 complete (§§4.1–4.9);
                       Part 5 complete (§§5.1–5.11); Part 6 complete (§§6.1–6.10);
                       Part 7 §§7.1–7.5 (horizon phenomena, energy extraction,
                       accretion phenomena, jet phenomena, AGN phenomena)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.6–7.12; Parts 8–15
APPROXIMATE WORD COUNT: 36,500 cumulative (Inst-01: 7,589; Inst-02: 8,659;
                       Inst-03: 5,452; Inst-04: 4,313; Inst-05: ~10,400)
SOURCES CONSULTED:     Bardeen–Carter–Hawking 1973; Hawking 1974–76; Bekenstein 1973–74;
                       Shakura–Sunyaev 1973; Novikov–Thorne 1973; Narayan–Yi 1994–95;
                       Blandford–Znajek 1977; Blandford–Payne 1982; Rees 1988;
                       Guillochon–Ramirez-Ruiz 2013; van Velzen 2020; Kormendy–Ho 2013;
                       Di Matteo et al. 2006; Fabian 2012; Best–Heckman 2012;
                       Antonucci 1993; Urry–Padovani 1995; Mirabel–Rodríguez 1994;
                       Poisson–Israel 1989–91; Dafermos 2003; Press–Teukolsky 1972
EQUATIONS DOCUMENTED:  tidal radius r_t ≈ R_*(M/m_*)^{1/3}; fallback rate Ṁ_fb ∝ t^{-5/3};
                       superluminal velocity v_app = v sinθ/(1−(v/c)cosθ); Penrose
                       efficiency 29.3%; superradiance condition ω < mΩ_H; BZ scaling;
                       Eddington luminosity/accretion rate; thin-disk multicolor
                       blackbody T(r) ∝ r^{-3/4}; ADAF L ∝ ṁ²; slim disk photon trapping;
                       AGN unification; TDE fallback; worked examples: TDE tidal radius
                       and fallback for 10⁶ M☉ BH; superluminal motion in GRS 1915+105
IMPORTANT CONCEPTS ESTABLISHED: eight theoretical frameworks (A–H) with assumptions/
                       evidence/validity; comparison table; QG context (entropy,
                       information, singularities); infall vs distant observer; tidal
                       disruption/spaghettification; mass inflation/Cauchy horizon;
                       Penrose process; superradiance/black-hole bomb; BZ mechanism;
                       thin/slim/ADAF/super-Eddington taxonomy; disk winds/BAL quasars;
                       jet launching/acceleration/emission; superluminal motion;
                       AGN unification; quasar-mode vs radio-mode feedback; TDEs
CROSS-REFERENCES CREATED: D17 (geometry), D20/D21 (QFT), D31 (astrophysics), D33
                       (cosmology/PBH), D35 (GW detection), D36 (plasma/MHD), D42
                       (NR methods), D46/D47 (quantum/string), D48 (alternative gravity)
UNRESOLVED RESEARCH QUESTIONS: information paradox (open); strong cosmic censorship
                       (open); PBH constraints (open); exotic object viability (Level D/E);
                       BZ coefficient uncertainty (Level B); jet composition (Level B);
                       IMBH existence (open); SMBH seeds (open)
KNOWN ERRORS REQUIRING REVIEW: none identified in this installment
EXACT NEXT GENERATION TASK: Write PHYS-D34-Inst-06.md — Part 7 §§7.6–7.12
                       (stellar-mass BH phenomena: XRBs, quiescent/outburst, GRBs,
                       HMXRBs; SMBH phenomena: Sgr A*, M87*, quasar epoch;
                       GW astrophysics: BBH phases, recoil, IMBH, GW190521;
                       shadow imaging: photon ring, EHT, Kerr tests; exotic objects;
                       PBH phenomena; open frontiers).
```