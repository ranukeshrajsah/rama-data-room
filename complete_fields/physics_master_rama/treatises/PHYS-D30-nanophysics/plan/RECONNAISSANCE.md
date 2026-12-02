---
title: "PHYS-D30 NANOPHYSICS AND MESOSCOPIC PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D30-nanophysics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D30-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (9 installments planned)"
status: "Planning stage — Stage-1 reconnaissance complete; Stage-2 allocation and Stage-3 bibliography drafted in `plan/`."
---
# PHYS-D30 NANOPHYSICS AND MESOSCOPIC PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D30-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (9 installments planned)
**Status:** Planning stage — Stage-1 reconnaissance complete; Stage-2 allocation and Stage-3 bibliography drafted in `plan/`.

## 1. Discipline identity

Nanophysics and mesoscopic physics is the study of physical systems whose characteristic dimensions are small enough that quantum phase coherence, discrete energy spectra, charge quantization, confinement, and device geometry determine observable behavior, yet large enough to contain many atoms and to connect to continuum materials science and electronics. It is therefore not defined merely by an arbitrary size in nanometers; it is defined by the competition between the system length and physically meaningful length scales: de Broglie wavelength, Fermi wavelength, elastic and inelastic mean free path, phase-coherence length, thermal length, Thouless length, localization length, screening length, tunneling length, and characteristic mechanical/thermal/diffusive lengths.

The domain sits at the interface of quantum mechanics, solid-state and condensed-matter physics, nanoscience, device physics, quantum transport, and single-molecule science. Its central objects include low-dimensional electron gases, quantum wells/wires/dots, nanowires and nanotubes, molecular junctions, nanoparticles and nanocrystals, scanning-probe measurements, nanomechanical resonators, nanopores, nanostructured surfaces, and nonequilibrium nanoscale devices. Its unifying question is how a physical system crosses from the microscopic regime, where quantum states are essentially isolated atomic or molecular states, to the macroscopic regime, where statistical averaging erases phase and charge discreteness.

This treatise will treat mesoscopic systems as systems containing enough particles and degrees of freedom to require statistical or ensemble methods, but few enough—or sufficiently phase-coherent and strongly coupled to controllable leads—that individual quantum transitions, interference paths, energy levels, and fluctuations remain experimentally accessible.

## 2. Scope

### 2.1 In scope

- **Length scales and dimensionality:** de Broglie and Fermi wavelengths; mean free paths; inelastic scattering and phase-decoherence lengths; thermal length; Thouless length; localization length; level spacing; charging and capacitance energy; screening lengths; tunneling barriers; elastic and anelastic lengths for nanomechanics.
- **Quantum confinement:** particle-in-a-box models, effective-mass approximation, envelope functions, quantum wells/wires/dots, subbands, valley and spin degeneracy, confinement-induced band-structure changes, surface/interface states, and quantum well states.
- **Mesoscopic transport:** Landauer–Büttiker formalism, scattering matrices, transmission eigenvalues, conductance quantization in quantum point contacts, multi-terminal conductance, shot noise, thermal and quantum noise, weak localization, universal conductance fluctuations, Aharonov–Bohm oscillations, persistent currents, disorder and localization at mesoscopic scales.
- **Coulomb-blockade and single-electron phenomena:** single-electron transistors, orthodox theory, tunneling rates, charge stability diagrams, cotunneling, quantum fluctuations of charge, and interacting mesoscopic systems.
- **Quantum dots and artificial atoms:** few-electron spectroscopy, single-particle and many-body spectra, addition energies, exchange and Hund-rule effects, g-factors and spin–orbit coupling, charge sensing, and exchange coupling between dots; device-level qubit implementation belongs to D24.
- **Correlated mesoscopic phenomena:** Kondo effect in quantum dots, Fano resonances, charge Kondo physics, quantum phase transitions in mesoscopic devices, and strongly correlated transport.
- **Molecular electronics:** Aviram–Ratner molecular rectifier concept, single-molecule junctions, mechanically controllable break junctions, scanning-probe junctions, molecular conductance, level alignment, redox switching, negative differential resistance, thermoelectric response, and molecular-scale transport mechanisms.
- **Low-dimensional nanostructures:** quantum wells, wires, dots; nanowires; graphene, nanotubes, and other low-dimensional materials at the level needed for transport physics; interfaces between dimensionality and device behavior.
- **Nanomechanics and NEMS:** nanoelectromechanical resonators, cantilevers, doubly clamped beams, torsional resonators, atomic force microscopy as force transducer, quality factors, backaction, quantum limits, and coupling to single spins/charges/molecules.
- **Quantum chaos and random-matrix descriptions of nanostructures:** chaotic billiards, stadium/corridor geometries, scars, level statistics, random-matrix theory, universal conductance fluctuations, and the semiclassical correspondence; formal chaos theory remains D49.
- **Scanning-probe physics:** tunneling spectroscopy, atomic-resolution imaging, atomic manipulation, noncontact AFM, Kelvin-probe force microscopy, near-field optical probes, and local spectroscopy as nanoscale physical instruments.
- **Single-molecule science at the physical level:** force spectroscopy, optical trapping/tweezers, FRET, nanopore sensing, DNA nanotechnology physics, molecular motors and molecular-scale thermodynamics where relevant to measurement physics.
- **Nonequilibrium nanoscale thermodynamics:** Landauer-bound experiments, fluctuation theorems applied to nanoscale systems, stochastic thermodynamics of molecular junctions and nanomechanical devices; foundational theory remains D07/D06.
- **Nanofabrication physics:** electron-beam lithography, focused-ion-beam milling/deposition, self-assembly, atomic-layer deposition, etching, thin-film growth, pattern transfer, surface passivation, and the physical limits imposed by resolution, damage, and variability.
- **Plasmonics and nanophotonics at introductory level:** localized surface plasmons, near-field enhancement, plasmon–exciton coupling, nanoantenna concepts, and plasmonic sensing; detailed electrodynamics and quantum optics remain D14/D15.

### 2.2 Out of scope (deferred)

- **Band theory, crystal structure, phonons, defects, bulk semiconductor device physics, and quantum Hall effect fundamentals** → authoritative homes D26/D27. This treatise uses band structure and transport results as inputs and focuses on finite-size, coherence, confinement, and device-geometry effects.
- **Quantum information theory, qubit gate design, error correction, quantum algorithms, and quantum communication protocols** → D24. Quantum-dot spin qubits and other device implementations are discussed only as physical systems and measurement platforms.
- **Biophysical mechanisms of proteins, membranes, DNA replication, neural physics, and biological function** → D38. Optical tweezers and single-molecule force spectroscopy are treated for their physical principles and measurement relevance.
- **General applied engineering, manufacturing process optimization, and device-industry roadmap** → D43. Nanofabrication is covered from the physics of patterning, surfaces, and process-induced disorder.
- **Classical and quantum optical instrument design, laser physics, ultrafast spectroscopy, cavity QED, and quantum optics foundations** → D14/D15/D44. Near-field optical microscopy and plasmonics are introduced only as nanoscale physical probes.
- **Superconducting nanostructures and Josephson-junction physics beyond the mesoscopic transport perspective** → D29 with cross-reference; superconducting qubits and circuits → D24.
- **Macroscopic semiconductor device engineering, compact modeling, and conventional transistor theory** → D13/D43; quantum confinement and nanoscale device phenomena are covered here.
- **General disorder theory, localization scaling, and interacting electron systems in bulk** → D26. Mesoscopic manifestations—finite-size conductance fluctuations, weak/strong localization in small samples, and interacting dots—are covered here.
- **Formal chaos theory, nonlinear dynamics, bifurcations, strange attractors, and KAM theory** → D49. Quantum chaos in nanostructures is covered from the physical and transport perspective.
- **Numerical methods for quantum transport and molecular dynamics** → D42. Algorithms are cited where needed but not developed as the primary subject.
- **General metrology and uncertainty practice** → D04/D41. Measurement uncertainty in nanoscale experiments is discussed only insofar as it affects physical interpretation.

## 3. Branch/subdiscipline map

1. **Historical foundations** — Feynman's 1959 vision, tunneling microscopy, quantum dots, mesoscopic transport, molecular electronics, nanotubes, nanomechanics, and single-molecule science.
2. **Nanoscale length scales and confinement** — de Broglie/Fermi/thermal/thouless/localization/coherence lengths; dimensionality; effective mass; quantum wells, wires, and dots.
3. **Mesoscopic quantum transport** — scattering theory, Landauer–Büttiker formalism, quantized conductance, noise, weak localization, universal conductance fluctuations, Aharonov–Bohm effects, persistent currents.
4. **Single-electron and Coulomb-blockade systems** — tunneling junctions, orthodox theory, single-electron transistors, charge sensing, cotunneling, interacting transport.
5. **Quantum dots and artificial atoms** — few-electron spectra, addition spectra, spectroscopy, g-factors, exchange coupling, charge sensing, Kondo and correlated effects.
6. **Molecular electronics** — single-molecule junctions, break junctions, molecular conductance, redox switching, molecular thermoelectrics, and theoretical models.
7. **Low-dimensional nanostructures** — nanowires, carbon nanotubes, low-dimensional semiconductors, heterostructures, surfaces and interfaces at nanoscale.
8. **Nanomechanics and NEMS** — resonators, quality factors, force and displacement sensing, quantum limits, backaction, optomechanical coupling.
9. **Quantum chaos in nanostructures** — chaotic billiards, scars, random-matrix theory, semiclassical transport, universal statistics.
10. **Scanning-probe and local spectroscopy** — STM, AFM, STS, Kelvin-probe microscopy, near-field optical probes, atomic manipulation.
11. **Single-molecule and nanoscale measurement physics** — force spectroscopy, optical tweezers, FRET, nanopores, DNA nanotechnology physics.
12. **Nonequilibrium nanoscale thermodynamics** — fluctuation theorems, entropy production, Landauer-bound experiments, stochastic molecular transport.
13. **Nanofabrication and surface physics** — lithography, deposition, etching, self-assembly, ALD, FIB, surface/interface effects, disorder and variability.
14. **Nanophotonics and plasmonics (introductory)** — localized plasmons, near fields, nanoantennas, plasmon–matter coupling.
15. **Applications and research frontiers** — quantum sensing, molecular electronics, nanoscale energy conversion, quantum transport devices, and unresolved problems.

## 4. Mathematical prerequisites

**Core mathematics used:** linear algebra and matrix diagonalization; probability and stochastic processes; differential and integral calculus; ordinary and partial differential equations; Fourier analysis; complex analysis; perturbation theory; variational methods; statistical mechanics at the level of ensembles and partition functions; scattering theory; dimensional analysis.

**Domain-specific tools:** scattering matrices and transmission eigenchannels; Green's functions and nonequilibrium Green's functions at conceptual level; master equations and rate equations; Fokker–Planck equations; random-matrix ensembles; WKB and semiclassical approximations; effective-mass and envelope-function approximations; harmonic-oscillator quantization; density-functional and tight-binding results cited as inputs; Monte Carlo and numerical methods cross-referenced to D42.

D03 supplies mathematical foundations; D20 supplies quantum mechanics; D07 supplies statistical mechanics; D26/D27 supply condensed-matter inputs; D42 supplies computational methods.

## 5. Notation conventions (fixed for this treatise)

- Lengths: system size `L`, Fermi wavelength `λ_F = 2π/k_F`, de Broglie wavelength `λ = h/p`, elastic mean free path `l_e`, phase-coherence length `L_φ`, inelastic scattering length `L_in`, thermal length `L_T = sqrt(ħ D / k_B T)`, Thouless length `L_T^Thouless` (context-dependent), localization length `ξ`, tunneling decay length `κ^{-1}`, screening length `λ_s`.
- Conductance: `G = I/V`; conductance quantum `G_0 = 2e²/h` (including spin) or `e²/h` per spin channel as specified; resistance quantum `h/e² ≈ 25.813 kΩ`.
- Energies: `E`, Fermi energy `E_F`, charging energy `E_C = e²/(2C)` or `e²/C` depending on convention, level spacing `ΔE`, thermal energy `k_B T`, bias energy `eV`, tunnel coupling `Γ`, addition energy `μ(N+1)−μ(N)`.
- Quantum dots: electron number `N`, gate voltage `V_g`, gate lever arm `α_g`, addition spectrum `μ(N)`, tunnel couplings `Γ_L`, `Γ_R`, dot capacitance `C`, charging energy `E_C`, level broadening `Γ`, temperature `T`.
- Scattering: scattering matrix `S`, transmission matrix `t`, transmission probability `T_n`, reflection `R_n`, dwell time `τ_d`, density of states `ρ(E)`, local density of states `ρ(r,E)`.
- Mesoscopic observables: conductance `G`, conductance fluctuations `δG`, shot noise `S_I`, diffusion coefficient `D`, Thouless energy `E_Th = ħD/L²`, level spacing `Δ = 1/(ρ(E_F)Ω)`.
- Molecular junctions: coupling to left/right leads `Γ_L`, `Γ_R`, molecular level `ε_0`, gate coupling, voltage drop `V`, transmission `T(E,V)`, Seebeck coefficient `S`, figure of merit `ZT`.
- Nanomechanics: mass `m`, spring constant `k`, resonance frequency `ω_0`, quality factor `Q`, displacement `x`, force `F`, zero-point fluctuation `x_zpf`, measurement imprecision `S_xx`, backaction force `S_FF`, optomechanical coupling `g_0`.
- SI units throughout; temperatures may be expressed in kelvin or `k_B T` in energy units where conventional; voltages in volts; currents in amperes; conductances in siemens or `G_0` units.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D20 Quantum Mechanics | D20 owns Hilbert-space formulation, operators, scattering basics, and single-particle QM. D30 applies those tools to confined, interacting, disordered, and open systems. |
| D26 Condensed Matter Physics | D26 owns bulk many-body theory, magnetism, topology, and generalized interacting-electron physics. D30 owns finite-size, coherence, and geometry-dependent manifestations. |
| D27 Solid State Physics | D27 owns band theory, crystal structure, phonons, defects, surfaces, and semiconductor fundamentals. D30 uses these results and focuses on nanostructures, low-dimensional transport, confinement, and device-scale phenomena. Quantum Hall details remain D27/D29 boundary as specified in BLUEPRINT; only mesoscopic aspects are treated here. |
| D24 Quantum Information Physics | D24 owns qubits, gates, algorithms, error correction, communication, and sensing theory. D30 covers the physical devices and measurement phenomena that may host or enable quantum technologies. |
| D29 Superconductivity & Superfluidity | D29 owns BCS theory and superconducting phases. D30 covers mesoscopic normal-metal and hybrid transport, including Josephson/Andreev phenomena only where they illuminate nanoscale physics; superconducting quantum devices remain D29/D24. |
| D38 Biophysics | D38 owns biomolecular mechanisms and biological function. D30 covers single-molecule measurement physics, nanopore transport physics, DNA-nanotechnology physical principles, and force spectroscopy. |
| D43 Applied Physics | D43 owns engineering implementation and manufacturing optimization. D30 covers the physics of nanofabrication and surface/interface phenomena, not process engineering. |
| D44 AMO Experimental Physics | D44 owns laser cooling, atom interferometry, trapped ions, optical clocks, and AMO instrumentation. D30 uses optical tweezers and near-field probes only for nanoscale measurement physics. |
| D14/D15 Optics | D14/D15 own classical/quantum optics and plasmonics in depth. D30 introduces nanophotonic/plasmonic phenomena only where they enable or measure nanoscale systems. |
| D07 Statistical Mechanics | D07 owns fluctuation theory, ensembles, and nonequilibrium statistical foundations. D30 applies fluctuation theorems and stochastic thermodynamics to nanoscale devices. |
| D49 Nonlinear Dynamics & Chaos | D49 owns chaos theory. D30 covers quantum chaos signatures in nanostructures, random-matrix statistics, scars, and chaotic transport. |
| D42 Computational Physics | D42 owns numerical methods. D30 uses quantum-transport simulations and molecular dynamics only at the conceptual level. |
| D41 Experimental Physics | D41 owns generic experimental methodology. D30 covers nanoscale-specific measurement principles and instruments. |

## 7. Key figures and their canonical contributions (verified)

- **Richard Feynman** — 1959 APS talk *"There's Plenty of Room at the Bottom"*; articulated the possibility of manipulating and controlling matter at nanometer scales.
- **Yuri Aharonov and David Bohm** — 1959 theoretical Aharonov–Bohm effect; physical significance of electromagnetic potentials became experimentally central to mesoscopic rings.
- **Rolf Landauer** — 1957 and 1970 work on conduction as transmission; foundation of the Landauer formula.
- **Markus Büttiker** — multiprobe and four-terminal scattering formalism; reciprocity and nonlinear mesoscopic transport.
- **Yoseph Imry** — *Introduction to Mesoscopic Physics* (1997); mesoscopic coherence and persistent-current theory.
- **Supriyo Datta** — *Electronic Transport in Mesoscopic Systems*; standard scattering-matrix and NEGF textbook.
- **Yuval Nazarov and Yan Blanter** — *Quantum Transport: Introduction to Nanoscience* (2009); modern mesoscopic transport reference.
- **Theo van Houten, Henk van Wees, Carlo Beenakker, Leo Kouwenhoven, Laurens Molenkamp, Wolf-Dietrich Heiss** — quantum point contacts and mesoscopic electron optics.
- **B. J. van Wees, H. van Houten, C. W. J. Beenakker, J. G. Williamson, L. P. Kouwenhoven, D. van der Marel, C. T. Foxon** — 1988 quantized conductance in point contacts.
- **D. A. Wharam, T. J. Thornton, R. Newbury, M. Pepper, H. Ahmed, J. E. F. Frost, D. G. Hasko, D. C. Peacock, D. A. Ritchie, G. A. C. Jones** — 1988 independent observation of quantized ballistic resistance.
- **T. A. Fulton and G. J. Dolan** — 1987 observation of single-electron charging effects in small tunnel junctions.
- **K. K. Likharev and D. V. Averin** — single-electronics theory, orthodox model, and correlated tunneling.
- **Harold Hess, Leo Kouwenhoven, S. Tarucha, L. P. Kouwenhoven, C. M. Marcus, R. M. Westervelt, A. C. Gossard** — quantum dots, few-electron spectroscopy, and chaotic transport experiments.
- **Mark Reed, James Randall, R. Aggarwal, R. Matyi, T. Moore, A. Wetsel** — 1988 observation of discrete states in a zero-dimensional semiconductor nanostructure.
- **Alivisatos, Brus, Bawendi, Ekimov, Murray, Norris** — quantum-dot materials and spectroscopy; Efros–Rosen theoretical review; Alivisatos review.
- **Gerd Binnig and Heinrich Rohrer** — scanning tunneling microscopy; Nobel Prize 1986.
- **G. Binnig, C. F. Quate, Ch. Gerber** — atomic force microscope, 1986.
- **Donald Eigler, Erhard Schweizer, Wolfgang Röder, Andreas Kubetzka** — atomic manipulation and quantum corrals on metal surfaces.
- **Sumio Iijima** — 1991 report of helical microtubules of graphitic carbon (carbon nanotubes).
- **Sander Tans, Cees Dekker, Paul McEuen, Alex Zettl, Richard Smalley groups** — carbon nanotube quantum wires, transistors, and single-electron devices.
- **Avi Aviram and Mark Ratner** — 1974 molecular rectifier proposal.
- **Mark Reed, James Tour, and collaborators** — molecular junction conductance measurements, break junctions, and molecular electronics experiments.
- **Jacob J. Kasianowicz, Eric Brandin, Daniel Branton, and David W. Deamer** — protein nanopore sensing; solid-state nanopore work by Jene A. Golovchenko, Stuart Lindsay, and collaborators.
- **Carlos Bustamante, Steven Block, Michael L. Roukes, Keith Schwab, Tobias Kippenberg, Oskar Painter, Mark Brongersma** — single-molecule force spectroscopy, nanomechanical resonators, cavity optomechanics, and plasmonics.
- **Edward Stone, Boris Altshuler, Patrick Lee, Y. Alhassid, Rodolfo Jalabert** — random-matrix theory, universal conductance fluctuations, and chaotic quantum transport.

*(This roster is a planning aid; final Part 2 attribution and bibliography will use verified primary sources.)*

## 8. Landmark experiments and evidence

- **Feynman 1959** — *"There's Plenty of Room at the Bottom,"* Reviews of Modern Physics 29, 191–196; vision paper rather than experiment.
- **Aharonov–Bohm prediction and experiments** — theoretical 1959; normal-metal ring experiments by Webb, Washburn, Umbach, and Laibowitz (1985) demonstrated `h/e` oscillations in mesoscopic conductance.
- **Landauer formalism** — theoretical foundation from scattering through disordered/mesoscopic systems.
- **Quantized conductance in quantum point contacts** — van Wees et al. 1988 and Wharam et al. 1988 independently observed steps near integer multiples of `2e²/h`.
- **Universal conductance fluctuations** — reproducible sample-specific magnetofingerprints; Washburn/Webb and Stone/Altshuler-Lee-Stone theory; magnitude of order `e²/h`.
- **Weak localization** — negative magnetoresistance from coherent backscattering in disordered mesoscopic conductors.
- **Aharonov–Bohm rings and persistent currents** — phase-coherent oscillations; Levy et al. 1990 measured persistent currents in mesoscopic metal rings.
- **Single-electron charging and Coulomb blockade** — Fulton & Dolan 1987; later single-electron transistors and charge-stability diagrams.
- **Quantum dots** — Reed et al. 1988; Kouwenhoven et al. 1997 excitation spectra; Coulomb-blockade spectroscopy; Kondo effect in dots (Goldhaber-Gordon et al. 1998).
- **Scanning probe microscopy** — Binnig & Rohrer 1982 STM; Binnig, Quate & Gerber 1986 AFM; Eigler atomic positioning and quantum corrals.
- **Carbon nanotubes** — Iijima 1991; Tans et al. 1997/1998; Postma et al. 2001 room-temperature single-electron transistor.
- **Molecular electronics** — Aviram–Ratner 1974 concept; Reed et al. 1997 molecular junction conductance; later break-junction, STM, and single-molecule spectroscopy studies.
- **Nanomechanics/NEMS** — AFM force spectroscopy; nanocantilever resonators; Cleland & Roukes 1996 noise characterization; modern optomechanical resonators reaching quantum regimes.
- **Single-molecule biophysics-adjacent experiments** — optical tweezers, AFM pulling, smFRET, nanopore current blockade; physical methods summarized with biophysics detail deferred to D38.
- **Nonequilibrium nanoscale thermodynamics** — fluctuation-theorem experiments in colloidal systems and molecular junctions; entropy production measurements in single-electron devices.
- **Nanofabrication** — electron-beam lithography, FIB milling/deposition, self-assembly, ALD, soft lithography, plasma/chemical etching, and surface passivation studies.
- **Plasmonics** — localized surface plasmon resonances, near-field enhancement, single-molecule SERS, plasmon–exciton coupling; detailed theory deferred to D14/D15.

## 9. Research literature anchors (planning set)

Tier-1 primary and review anchors include Feynman 1959; Aharonov & Bohm 1959; Landauer 1957/1970; Büttiker 1986/1993; Imry 1997; Datta 1995/2002; Nazarov & Blanter 2009; Beenakker 1997; van Wees et al. 1988; Wharam et al. 1988; Fulton & Dolan 1987; Averin & Likharev 1991; Reed et al. 1988; Kouwenhoven et al. 1997; Marcus et al. 1992; Jalabert et al. 1992; Binnig & Rohrer 1982; Binnig, Quate & Gerber 1986; Eigler & Schweizer 1990; Eigler et al. 1993; Iijima 1991; Tans et al. 1997/1998; Postma et al. 2001; Aviram & Ratner 1974; Reed et al. 1997; Kasianowicz et al. 1996; Rothemund 2006; Seeman 1982; Brus 1984; Murray, Norris & Bawendi 1993; Efros & Rosen 2000; Alivisatos 1996; Cleland & Roukes 1996; Kippenberg & Vahala 2008; Grier 2003; Bustamante et al. 2005; Seifert 2012; Koski et al. 2014; Maier 2007; Xia & Whitesides 1998; George et al. 2010.

A complete verified bibliography of approximately 50 entries is drafted in `plan/BIBLIOGRAPHY.md`.

## 10. Known pitfalls to avoid

- **Equating "nanophysics" with a fixed size threshold.** The defining criterion is physical length-scale competition, not merely L < 100 nm.
- **Conflating ballistic and diffusive transport.** Conductance quantization requires phase coherence and appropriate geometry; disorder can destroy quantization even in small devices.
- **Using `G_0 = 2e²/h` and `e²/h` interchangeably.** State spin/channel degeneracy explicitly.
- **Treating Coulomb blockade as purely classical.** Quantum fluctuations, cotunneling, and Kondo correlations are essential in many devices.
- **Ignoring charging-energy conventions.** `E_C = e²/(2C)` versus `e²/C` varies; always define capacitance network.
- **Overstating quantum-dot "artificial atom" analogy.** Dots have tunable confinement, leads, and interactions; spectra are richer than atomic spectra.
- **Presenting molecular conductance as a single universal value.** It depends on binding geometry, electrode material, solvent, bias, redox state, and contact resistance.
- **Confusing STM topography with true atomic height.** STM signal depends on local density of states and tunneling matrix elements.
- **Treating all conductance fluctuations as noise.** Universal conductance fluctuations are reproducible quantum interference, distinct from temporal noise.
- **Misattributing Aharonov–Bohm effects.** AB phases depend on flux enclosed by interfering paths; two-terminal measurements have phase-rigidity constraints.
- **Overclaiming room-temperature molecular electronics.** Many single-molecule measurements remain cryogenic, ultra-high-vacuum, or specially engineered.
- **Conflating optical tweezer and AFM pulling physics.** Both probe forces but differ in harmonic traps, bandwidth, calibration, and accessible regimes.
- **Presenting plasmonics as purely classical.** Quantum effects, nonlocal response, and strong coupling matter at sub-nanometer gaps.
- **Boundary drift:** quantum-information algorithms → D24; bulk band theory → D27; biomolecular mechanism → D38; fabrication engineering → D43; chaos foundations → D49.

## 11. Completion criteria for this treatise

- All 15 universal parts developed under the corpus template (the requested "~13 parts" is interpreted as the compact blueprint envelope; Parts 13–15 remain separate to preserve mandatory reference, synthesis, and bibliography functions).
- At least 75,000 words delivered across planned installments.
- Hierarchical topic tree with ≥300 meaningful leaves.
- Every important claim tagged with Level A–E epistemic status and S2 source class.
- Bibliography verified; no fabricated citations.
- Cross-domain boundary rulings applied consistently.
- Audit file `audit/PHYS-D30_AUDIT.md` produced after installments complete.
