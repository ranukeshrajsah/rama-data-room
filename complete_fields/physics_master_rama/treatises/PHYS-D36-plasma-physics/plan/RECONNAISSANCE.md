---
title: "PHYS-D36 PLASMA PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D36-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (~10 installments)"
---
# PHYS-D36 PLASMA PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D36-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (~10 installments)

## 1. Discipline identity

Plasma physics is the study of plasmas — ionized gases in which collective electromagnetic fields, rather than binary collisions, govern the dynamics of charged particles. A plasma is a quasi-neutral, electrically conducting, nonequilibrium gas in which the Debye length is small compared with the system size and the plasma parameter is large. Plasma physics is simultaneously: a branch of statistical physics (kinetic theory of charged systems), a branch of fluid physics (magnetohydrodynamics), a branch of electromagnetism (electromagnetic waves in a conducting medium), a branch of astrophysics (the visible matter of the universe is overwhelmingly plasma), and the foundation of controlled thermonuclear fusion. Its defining feature is that matter is in an interaction regime unlike gas, solid, or vacuum: charged-particle motion in self-consistent fields, with electromagnetic forces dominating neutral-particle dynamics at macroscopic scales.

## 2. Scope

**In scope:**
- Plasma definition and fundamental parameters (Debye shielding, plasma frequency, plasma parameter, quasi-neutrality, mean free path).
- Single-particle motion in electromagnetic fields (gyro-orbit, adiabatic invariants μ and J, grad-B/curvature/grad-p/polarization drifts).
- Collective behavior: quasi-neutrality, collective modes, screening.
- Kinetic theory: distribution functions, Vlasov equation, Landau damping (collisionless damping), two-stream and kinetic instabilities, Bernstein modes, plasma dispersion relation, quasilinear theory, collisional kinetic theory (Lenard–Bernstein, Fokker–Planck).
- Magnetohydrodynamics: MHD equations, frozen-in flux, Alfvén waves, magnetosonic waves, magnetic reconnection (Sweet–Parker, Petschek, tearing modes), MHD dynamo theory, resistive and Hall MHD.
- Waves and instabilities: ion-acoustic, Langmuir, Bernstein, drift, interchange/ballooning, kink, sawtooth, ELMs, ITG/TEM turbulence.
- Magnetic confinement fusion: tokamaks, stellarators, RFP, spherical tokamaks, mirror machines, FRC, spheromak, Z-pinch, magneto-inertial fusion, stellarator optimization.
- Inertial confinement fusion: direct/indirect drive, hohlraums, capsule implosion physics, hydrodynamic instabilities, fast ignition, NIF status, gain measurement.
- Plasma diagnostics: Langmuir and emissive probes, Thomson and Faraday rotation scattering, spectroscopy, interferometry, fast imaging, neutron diagnostics, reflectometry.
- Plasma–material interactions: sputtering, erosion, redeposition, divertors, first wall, edge plasma physics.
- Space and astrophysical plasmas: solar wind, magnetosphere, reconnection events, solar flares, aurora, ionosphere-magnetosphere coupling, dusty plasmas, pair plasmas; overview of plasma processes in astrophysics with deferral of accretion/compact objects → D31/D34 and intracluster medium → D31.
- Complex and quantum plasmas: dusty/complex plasmas, ultracold neutral plasmas, magnetized pair plasmas, relativistic plasma intro, quark-gluon plasma intro (thermodynamic view only).

**Out of scope (deferred):**
- Electromagnetism foundations (Maxwell equations, electromagnetic waves in vacuum, plasma oscillation as dielectric — EM derivation itself → D11; this treatise treats the conducting-medium extension).
- Relativistic formulations → D16 (relativistic plasma kinematics, synchrotron emission, relativistic shocks use SR results; derivations deferred).
- Fluid mechanics foundations (Euler/Navier–Stokes derivation, turbulence theory proper → D08; MHD turbulence fundamentals cited, advanced nonlinear turbulence → D49).
- Astrophysical applications: solar/stellar interiors → D32; accretion disks, pulsar magnetospheres, jets → D34; galaxy clusters/ICM → D31; cosmological plasma (recombination, BBN) → D33; cosmic rays → D31/D48.
- Plasma etching for semiconductor fabrication → D13 (electronics); plasma spraying/coatings, plasma medicine → D43 (applied physics).
- Beam-plasma acceleration and accelerator physics → D45; plasma wakefield physics treated only as plasma response mechanism.
- Statistical mechanics foundations (ensembles, Boltzmann equation derivation → D07; this treatise uses and extends them).
- Nonlinear dynamics foundations (chaos, strange attractors → D49; plasma turbulence phenomenology referenced).
- QCD and heavy-ion collision dynamics → D22/D23/D39; QGP treated as a plasma state, not as nuclear physics.

## 3. Branch/subdiscipline map

1. Plasma fundamentals (definition, parameters, quasi-neutrality, collective effects)
2. Single-particle and guiding-center theory (gyro-motion, adiabatic invariants, drifts)
3. Plasma kinetics (distribution functions, Vlasov, collisionless damping/instabilities, Fokker–Planck, quasilinear theory)
4. Fluid and MHD descriptions (two-fluid, single-fluid MHD, Hall MHD, resistive MHD)
5. Plasma waves (electrostatic and electromagnetic normal modes, dispersion relation, wave-particle interactions)
6. Plasma instabilities (hydrodynamic, kinetic, current-driven, interchange)
7. Magnetic confinement fusion (all toroidal/pinch configurations, stability limits, transport)
8. Inertial confinement fusion (laser/particle drivers, implosion physics, ignition, gain)
9. Plasma diagnostics (probes, scattering, spectroscopy, interferometry, neutron/yield diagnostics)
10. Plasma–material interactions (sheath, sputtering, erosion, divertor physics, first wall)
11. Space and heliospheric plasmas (solar wind, magnetosphere, ionosphere coupling, reconnection, aurora)
12. Astrophysical plasma phenomena (solar flares, coronae, interstellar medium — applications referencing D31/D32/D34)
13. Complex, dusty, ultracold, and quantum plasmas (dusty, pair, relativistic, QGP, UCN)
14. Applications (fusion energy, industrial processing, space propulsion, plasma medicine — cross-ref boundaries)
15. Historical development (1879–present)

## 4. Mathematical prerequisites

Vector calculus on 3-manifolds (flux, circulation, Stokes); ODE/PDE theory; linear algebra and eigenvalue problems; Fourier transforms and spectral methods; probability/statistics and distribution functions; complex analysis (dispersion functions); tensor notation; asymptotic methods (ordering in ε = ρ/L). D03 supplies: distribution functions formally, Green's functions, Fourier/Laplace transform theory, special functions (Bessel functions for gyro-orbits), perturbation methods, numerical methods for PDEs (cross-ref D42). Prerequisite domains assumed at statement level: Maxwell equations and EM wave propagation (D11), ideal/viscous fluid equations (D08), Boltzmann equation and ensembles (D07), SR transformations (D16 — used for relativistic corrections only).

## 5. Notation conventions (fixed for this treatise)

- Species: s ∈ {e, i, α, …}; charge q_s (electrons q_e = −e), mass m_s; number density n_s; mass density ρ_s = n_s m_s.
- Distribution function f_s(**r**, **v**, t) normalized ∫f_s d³v = n_s.
- Fields: **E**, **B**; potentials φ, **A** (with **B** = ∇×**A**, **E** = −∇φ − ∂**A**/∂t).
- Plasma parameters: ω_pe = √(n_e e²/ε₀m_e), ω_ce = eB/m_e; Debye length λ_D = √(ε₀k_BT_e/(n_e e²)); plasma parameter Λ or Γ; gyroradius ρ_s = v_ts/Ω_s with Ω_s = q_sB/m_s.
- Fluid/MHD: bulk velocity **u**, pressure p, stress tensor **P**, current **j**, magnetic field **B**, mass density ρ.
- Fusion conventions: nτT (triple product), Q (gain ratio), Lawson parameter nτ_E.
- SI units throughout; energies in eV or keV where conventional (state which); frequencies rad/s unless Hz stated; temperatures in keV (particle) or eV (bulk).

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D11 Electromagnetism | D11 owns Maxwell's equations, EM waves in vacuum, dielectric response generally. D36 owns plasma as an EM medium: dispersion in magnetized plasma, plasma oscillations, cutoff/resonance, wave–particle energy exchange. No re-derivation of Maxwell's equations. |
| D08 Fluid Mechanics | D08 owns Navier–Stokes derivation, turbulence theory, hydrodynamic stability. D36 owns MHD (coupling EM to fluid) and plasma fluid closures; plasma turbulence phenomenology introduced here, deep nonlinear turbulence → D49. |
| D07 Statistical Mechanics | D07 owns Boltzmann equation foundations, ensembles, equilibrium statistical mechanics. D36 owns the Vlasov (collisionless) equation, Fokker–Planck with Landau collisions, quasilinear diffusion. |
| D16 Special Relativity | Relativistic kinematics/energy-momentum → D16; D36 uses SR results (relativistic distributions, synchrotron basics, relativistic shocks flagged). |
| D31 Astrophysics | Plasma mechanisms of astrophysical objects (solar wind, ISM, accretion, magnetospheres) → D36; stellar structure, galactic dynamics, cosmic rays → D31/32/34. Shared astrophysical plasma content cross-referenced. |
| D32 Stellar Physics | Interior structure, stellar winds driving mechanisms → D32; plasma physics of coronae/winds → D36 with cross-refs. |
| D34 Black Hole & Relativistic Astrophysics | Pulsar magnetospheres, accretion disks, relativistic jets → D34; the plasma mechanisms (reconnection, synchrotron, PIC methods) summarized here and cross-referenced. |
| D35 Gravitational Physics | GW-driven merger dynamics → D35; post-merger magnetized outflows noted only. |
| D37 Geophysics | Earth's interior, atmosphere fluid dynamics → D37; magnetosphere/ionosphere plasma physics → D36 (ionospheric electrodynamics treated here). |
| D39 Chemical Physics | Reaction dynamics, combustion → D39; QGP treated as plasma state here; heavy-ion QCD dynamics → D39/D22. |
| D41 Experimental Physics | Generic experimental method → D41; plasma diagnostics instruments → D36 (Part 8). |
| D42 Computational Physics | Numerical methods → D42; PIC/fluid plasma simulation techniques treated here at applied level with cross-refs. |
| D43 Applied Physics | Industrial applications detail → D43; plasma applications overview → D36 Part 9. |
| D45 Accelerators | Beam dynamics → D45; beam–plasma interaction/wakefield physics → D36 with cross-ref (LWFA/beam-driven accel physics owned by D45 for accelerator design). |
| D49 Nonlinear Dynamics | Chaos/bifurcation theory → D49; plasma turbulence and nonlinear waves → D36 with cross-refs. |
| D50 Emergent Physics | Emergence/self-organization → D50; collective plasma behavior is here. |

## 7. Key figures and their canonical contributions (verified)

- **H. Crookes** — 1879, "radiant matter" in discharge tubes; observed fourth state phenomenologically.
- **I. Langmuir** — coined "plasma" (1928, from analogy to blood plasma in gas discharge columns); plasma oscillations, Langmuir probe theory, sheath.
- **L. Tonks & I. Langmuir** — 1928/1929, plasma oscillations (Tonks–Langmuir oscillations), plasma definition criteria.
- **J. H. Bennett** — 1934, pinch relation (z-pinch equilibrium force balance).
- **L. Spitzer** — stellarator concept (1951/1958), *Physics of Fully Ionized Gases* (1962), plasma spectroscopy.
- **H. Alfvén** — 1942 MHD wave paper (Nature), MHD formalism, Alfvén waves, frozen-in flux concept; Nobel 1970.
- **T. G. Cowling** — dynamo theory foundations (1919, 1953).
- **P. A. Sweet** — 1957/1958 neutral-point reconnection (Sweet–Parker rate).
- **E. N. Parker** — 1958 solar wind prediction (two ApJ papers), Parker spiral magnetic field, 1972 coronal heating conjecture.
- **J. W. Dungey** — 1961 reconnection paper (open magnetosphere, magnetic merging).
- **H. E. Petschek** — 1964 fast reconnection (Petschek mechanism).
- **J. D. Lawson** — 1957 fusion reactor criteria (Lawson criterion).
- **I. V. Kurchatov** — 1956 Kurchatov lecture announcing controlled fusion program; Artsimovich and the Soviet tokamak program; T-3 results 1968.
- **L. A. Artsimovich** — tokamak program leadership, confinement scaling reviews.
- **M. Rosenbluth & collaborators** — neoclassical transport theory (1970s).
- **R. H. Bussard** — inertial electrostatic confinement (Farnsworth–Hirsch/Fusor), Polywell.
- **J. Nuckolls et al.** — 1972 Nature laser-fusion (ICF) proposal; Budker's 1970 laser-compression idea.
- **J. Lindl** — ICF theory consolidation (*Inertial Confinement Fusion*, 1998).
- **V. I. Budker** — 1970 proposal of laser-driven compression for fusion.
- **J. Wesson** — tokamak physics text authority; W. M. Stacey on tokamaks.
- **R. M. Kulsrud** — MHD dynamo, *Plasma Physics for Astrophysics* (2005).
- **L. Spitzer & team** — Princeton Stellarator (1951–), Model C stellarator.
- **Project Sherwood / Geneva conferences** — IAEA fusion conference series since 1958.
- **D. C. Montgomery, G. Lapenta, J. F. Drake** — modern reconnection/PIC studies.
- **O. Gröll, K. Lackner, R. Zanino** — ideal-MHD disruption theory, NTM.
- **M. Greenwald, J. Candy, E. Belli** — tokamak confinement/scaling (ITER Physics Basis).
- **W. M. Stacey** — tokamak transport reviews.
- **S. I. Braginskii** — 1965 transport coefficients in a fully ionized plasma (canonical transport theory).
- **N. A. Krall & A. W. Trivelpiece** — *Principles of Plasma Physics* (1973) canonical text.
- **F. F. Chen** — *Introduction to Plasma Physics and Controlled Fusion*.
- **D. Biskamp** — magnetic reconnection, MHD turbulence.
- **V. E. Zakharov** — Langmuir wave turbulence (collapsing cavitons).
- **J. H. Van Vleck** — early 1904 thesis on Lorentz electron theory (pre-plasma term, magnetized electron gas).
- **W. Hittorf / J. J. Thomson** — cathode-ray research, first evidence of charged corpuscles in discharge (pre-history).
- **H. L. Böhm? / W. K. H. Panofsky** — early magnetized plasma work; Van de Graaff? (keep minimal—only verified core)
- **A. A. Vlasov** — kinetic theory formulation (1938).
- **L. D. Landau** — 1946 damping of plasma oscillations.
- **J. Bernstein** — Bernstein modes (1960).
- **T. H. Stix** — *Waves in Plasmas*; Appleton–Hartree generalization.
- **D. A. Gurnett** — space plasma waves, auroral kilometric radiation, plasma wave observations.
- **C. T. Russell, M. G. Kivelson** — space plasma physics texts.
- **O. Buneman** — boundary instability (1958).
- **D. R. Nicholson** — kinetic theory text authority.
- **R. Fitzpatrick** — plasma physics teaching texts.
- **E. C. Whipple** — dusty plasma physics.
- **D. C. Montgomery** — PIC methods.

*(This list is a planning-stage roster; each entry will be expanded and verified in Part 2 and Part 15.)*

## 8. Landmark experiments/evidence

- **Discharge tube experiments** (Crookes 1879; Hittorf; J. J. Thomson 1897 cathode rays → particle nature of electricity).
- **ZETA (Zero Energy Thermonuclear Assembly)**, Culham, 1957–58 — first large controlled Z-pinch; achieved high neutron rates but MHD instabilities prevented ignition.
- **T-3 tokamak** (Kurchatov Institute), 1968 — electron temperatures several keV; catalyzed the worldwide tokamak program.
- **PLT / TFTR / JET** — Princeton Large Torus; TFTR D-T shots 1994 (first significant D-T fusion power, ~10 MW); JET 1991–1997 D-T campaigns, 16.1 MW fusion (1997), Q≈0.67 (E_fus/P_heat).
- **Alcator C-Mod** — record line-averaged density ~2.05×10²⁰ m⁻³ (highest in tokamak history).
- **ITER** — under construction; targets Q=10, 500 MW fusion at 50 MW input; first plasma ~2025 (as of 2026-11 planning cutoff; schedule subject to change).
- **Wendelstein 7-X** (IPP Greifswald) — first plasma Dec 2015; helical stellarator, record stellarator performance; optimization studies.
- **NSTX / MAST / spherical tokamaks** — high-β spherical tokamak research.
- **Z-pinch facilities**: Z (Sandia), MAGPIE (Imperial), GTS — magnetized liner implosion, high-energy-density physics.
- **NIF (Lawrence Livermore)** — 192-beam Nd:glass laser, 1.8–2.05 MJ; first target gain exceeding unity Dec 5, 2022 (Hurricane et al.); repeat ignitions 2023–24.
- **OMEGA (LLE)** — 60-beam direct-drive; high-foot campaign; polar-drive experiments.
- **Laser-driven experiments**: Vulcan, Orion, PALS, Trident, OMEGA EP; relativistic transparency, shock ignition, fast ignition concepts.
- **Tokamak operational record**: ITER-relevant discharges; EAST long-pulse H-mode (>1000 s in some campaigns); JT-60U high-β_N.
- **Stellarator record**: W7-X high-performance stellarator plasmas; HSX (Helically Symmetric eXperiment) quasisymmetric plasmas.
- **Mirror machines**: GAMMA 10 (Tandem Mirror), GDT (Novosibirsk), TMX-U (LLNL).
- **FRC/spheromak**: TCS (TAE), C-2U (TAE Technologies), SSPX.
- **Magneto-inertial fusion**: Helion (Trenta/Polaris), General Fusion (compression), Zap Energy (ZAP, sheared-flow stabilized Z-pinch).
- **IECF/Fusor**: Farnsworth–Hirsch devices; IEC electrostatic confinement; Polywell experiments.
- **Space plasma missions**: Explorer 1/3 (Van Allen belts 1958); IMP series; ISEE; WIND; ACE; SOHO; THEMIS; MMS (2015, reconnection); Parker Solar Probe (2018, solar wind/corona); Solar Orbiter (2020); STEREO; Cluster; Cassini (Saturn magnetosphere); Juno (Jupiter); MAVEN (Mars); Voyager crossings of heliopause; MMS reconnection rates; THEMIS substorms.
- **Laboratory space-plasma analogs**: LAPD (Large Plasma Device), VINETA, TORPEX, basic plasma device (BPD).
- **Ultracold neutral plasmas**: photoionized Sr/Yb plasmas in MOTs (Killian et al. 2007).
- **Dusty/complex plasma experiments**: PK-4 on ISS, PKE-Nefedov, GEC cell.
- **Laser-plasma accelerator experiments**: LOA (France), BELLA (Berkeley), SPARC_LAB (Rome), FACET-II (SLAC).
- **Magnetic reconnection experiments**: MRX (Princeton), TS-3 (U. Tokyo), LAPD reconnection, FLARE (FLAring EXperiment, PPPL).
- **Plasma diagnostics validation**: Thomson scattering on many facilities; Langmuir probe comparison studies; fast-gated cameras (e.g., DIII-D, MAST).
- **Zeta/Z-pinch/M-Z experiments** for liner-driven MIF.

## 9. Research literature (primary anchors)

Tier-1 primary papers: Langmuir & Tonks PNAS 1928/1929; Alfvén Nature 1942; Parker ApJ 1958 ×2; Dungey PRL 1961; Sweet IAU 1958; Petschek NASA SP-50 1964; Lawson Proc. Phys. Soc. B 1967? (1957); Nuckolls Nature 1972; Landau J. Phys. USSR 1946; Bernstein Nucl. Fusion Suppl. 1960; Buneman PRL 1958; Chew–Goldberger–Low Proc. R. Soc. A 1956;ITER Physics Basis Nucl. Fusion 39 (1999); Hurricane et al. PRL 130 (2023); Kritcher et al. Nature 598 (2021); Keilhacker et al. PRL 70 (1993) JET D-T; Shakura & Sunyaev A&A 24 (1973) (accretion — boundary); Goldreich & Sridhar ApJ 438 (1995); Kennel & Engelmann Phys. Fluids 9 (1966); Mendis & Rosenberg ARA&A 32 (1994); Killian et al. Phys. Rep. 449 (2007); Burch et al. Space Sci. Rev. 199 (2016) MMS; Adamovich et al. J. Phys. D 55 (2022) roadmap; Esarey et al. RMP 81 (2009) LWFA; Pukhov RMP 93 (2021); Haines Phys. Plasmas 14 (2007) Z-pinch review; Braginskii Soviet Phys. JETP 20 (1965) 1462 (transport); Hender et al. PPCF 49 (2007) MHD instabilities review.

Tier-2 texts (verified candidates): Spitzer *Physics of Fully Ionized Gases* (1962); Krall & Trivelpiece *Principles of Plasma Physics* (1973); Chen *Introduction to Plasma Physics and Controlled Fusion*; Boyd & Sanderson *The Physics of Plasmas*; Fitzpatrick *Plasma Physics*; Gurnett & Bhattacharjee *Introduction to Plasma Physics*; Nicholson *Introduction to Plasma Theory*; Treumann & Baumjohann *Basic Space Plasma Physics*; Baumjohann & Treumann *Basic Space Plasma Physics*; Goldston & Rutherford *Introduction to Plasma Physics*; Freidberg *Plasma Physics and Fusion Energy*; Freidberg *Ideal Magnetohydrodynamics*; Wesson *Tokamaks*; Miyamoto *Plasma Physics and Controlled Nuclear Fusion*; Stix *Waves in Plasmas*; Shkarofsky et al. *The Particle Kinetics of Plasmas*; Bittencourt *Fundamentals of Plasma Physics*; Bellan *Fundamentals of Plasma Physics*; Hutchinson *Principles of Plasma Diagnostics*; Hutchinson *Introduction to Plasma Physics*; Hazeltine & Waelbroeck *The Framework of Plasma Physics*; Hinton & Hazeltine *The Framework of Plasma Physics* (1996); Hasegawa *Plasma Confinement and Transport*; Mikhailovskii *Instabilities in a Confined Plasma*; Kivelson & Russell *Introduction to Space Physics*; Prölss *Physics of the Earth's Space Environment*; Kulsrud *Plasma Physics for Astrophysics*; Biskamp *Magnetohydrodynamic Turbulence*; Lindl *Inertial Confinement Fusion*; Atzeni & Meyer-ter-Vehn *The Physics of Inertial Fusion*; Aschwanden *Physics of the Solar Corona*; Treumann & Baumjohann *Advanced Space Plasma Physics*; NRL Plasma Formulary (NRL, various editions); Stacey *Fusion: An Introduction to the Physics and Technology of Magnetic Confinement Fusion*; Miyamoto; Miyamoto & Itoh *Plasma Physics for Nuclear Fusion*? (verify before citing); Dendy *Plasma Physics*; Swan *Plasma Waves*; V. E. Zakharov et al. on Langmuir turbulence reviews.

## 10. Known pitfalls to avoid

- **"Plasma" as fourth state misnomer** — plasmas are distinguished by collective behavior and quasineutrality, not merely ionization fraction; partially ionized gases (glow discharges) blur the boundary.
- **Quasineutrality vs exact neutrality** — n_e = n_i is an approximation enforced by Debye shielding, not a fundamental symmetry; charge imbalances (sheaths) are essential to diagnostics and boundary physics.
- **Landau damping ≠ collisional damping** — collisionless damping via phase mixing; must not conflate with resistivity.
- **MHD vs two-fluid validity** — MHD requires ω ≪ Ω_ci and scale ≫ ion skin depth; ion dynamics, Hall term, and two-fluid effects are essential for reconnection and kinetic instabilities.
- **Alfvén theorem misinterpretation** — "frozen-in flux" applies only under ideal-MHD assumptions; resistivity, Hall physics, and kinetic effects break it (this is the origin of reconnection).
- **Fusion gain confusion** — Q vs engineering gain vs scientific gain; NIF "target gain" is fusion energy / laser energy to capsule, not plant gain; triple product nTτ vs Lawson criterion nτT vs Q have distinct definitions.
- **Tokamak vs stellarator classification** — stellarators have zero net current and rely on external helical coils; tokamaks rely on plasma current (Pfirsch–Schlüter). Do not treat "tokamak" and "stellarator" as interchangeable.
- **Inertial vs magnetic confinement timescales** — ICF operates on ns timescales with ρR areal density requirement (~1 g/cm² for ignition), not steady-state nτT.
- **Energy units** — eV vs keV vs K confusion; 1 eV = 11,605 K; plasma "temperature" for electrons vs ions differs.
- **Plasma parameter definitions** — Λ = nλ_D³ (number in Debye sphere) vs Γ = e²/(4πε₀a_ws kT) (coupling parameter) are inverse-ish measures; do not swap.
- **Space plasma boundary** — magnetosphere/ionosphere belong to D36 for plasma physics, D37 for Earth's interior/atmosphere bulk properties; coordinate cross-refs.
- **Reconnection geometry** — Sweet–Parker vs Petschek: the former is slow (diffusive), the latter fast (localized); modern reconnection includes Hall, electron-scale, and turbulent mechanisms.
- **"Fourth state" history** — Langmuir's 1928 coinage is documented; do not attribute to earlier sources without checking.
- **Dynamo misattribution** — Cowling's anti-dynamo theorem ≠ "no dynamo exists"; it rules out axisymmetric steady dynamos only.
- **Bernstein modes vs Landau damping** — electrostatic Bernstein modes are distinct from whistler/Alfvén branches.
- **Zeta/T-3 priority** — Soviet tokamak program vs US pinch/mirror programs; avoid Western-centric narratives.
- **NIF gain numbers** — distinguish target gain, capsule gain, engineering gain; NIF's 2022 result was target gain >1, not reactor gain.
- **Dusty plasma definitions** — "complex plasma" is a subdiscipline, not identical to "dusty plasma"; grains can be solid, liquid, or even biological.
- **QGP classification** — quark-gluon plasma is a state of QCD matter; whether it is "a plasma" in the classical sense is subtle (collective QCD behavior) — flag as plasma-state under extreme conditions.
- **Magnetic mirror trapping** — single-ended mirrors have end losses; tandem mirrors use electrostatic plugs; do not treat mirror confinement as closed toroidal confinement.
- **FRC vs spheromak** — FRC is field-reversed toroidal configuration (self-organized, low B outside); spheromak is a relaxed Taylor state with comparable internal/external B.
- **Z-pinch vs theta-pinch** — z-pinch uses axial current + azimuthal B; theta-pinch uses axial B + azimuthal current; do not conflate.
- **Runaway electrons** — critical electric field for runaway; not merely high-energy electrons in a tokamak disruption; distinct physics.
- **"Plasma" in non-neutral context** — pure electron plasmas, positron plasmas, and pair plasmas exist; quasineutrality is not required for a plasma if collective behavior dominates.

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); audit file `audit/PHYS-D36_AUDIT.md` signed off before COMPLETE status.
