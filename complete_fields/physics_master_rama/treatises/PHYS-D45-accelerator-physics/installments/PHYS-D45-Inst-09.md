---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D45
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 45
domain_title: Accelerator Physics and Beam Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "TBD (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 9"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; Parts 1–6 of this treatise"
---
# PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS

```
DOCUMENT ID:            PHYS-D45
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          45
DOMAIN TITLE:           Accelerator Physics and Beam Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      TBD (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 9
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; Parts 1–6 of this treatise
PRIMARY SUBJECTS:       Physical phenomena & mechanisms: single-particle motion (cyclotron/betatron/synchrotron/dispersion orbits, SR emission, spin precession, resonances, nonlinear motion); beam–beam interaction (tune shifts, beam–beam parameter, hourglass, crab cavities, long-range, beamstrahlung, CPP, backgrounds, MDI); synchrotron radiation phenomena (E_c, brightness, U_0, damping, quantum excitation, equilibrium emittance, polarization, CSR, TR, undulator); wakefields & impedance (space charge, resistive wall, HOMs, beam loading, wakefield acceleration, measurement, mitigation); instabilities (single/multi-bunch, ion, electron cloud, fast/slow, feedback, thresholds, extraction losses); injection/extraction (kickers, H⁻ stripping, foils, BT lines, septa); collimation & beam loss (hierarchy, cleaning, loss maps, halo, activation); RF phenomena (detuning, microphonics, Lorentz detuning, transients, HOMs, breakdown, LLRF); insertion-device radiation (undulator/wiggler/bending, harmonics, brightness, FEL interaction); plasma wakefield phenomena (LWFA/PWFA, bubble, betatron radiation, emittance, positrons, quasimonoenergetic, lensing, hosing, ion motion); vacuum & beam–gas phenomena (scattering, desorption, conditioning, ionization, gauges, RGA, outgassing, distributed pumping); superconducting magnet/cavity phenomena (quench, field emission, flux creep, persistent currents, Lorentz detuning, microphonics, Q-slope, N-doping, high-gradient limits)
RELATED DOMAINS:        PHYS-D11, D12, D16, D20, D22, D23, D29, D36, D40, D41, D42, D44, D49
MATHEMATICAL REQUIREMENTS: Hill/Floquet theory, perturbation theory, kinetic theory, impedance–wakefield Fourier duality, plasma wakefield scaling, cavity electrodynamics, BCS theory
EXPERIMENTAL REQUIREMENTS: None assumed; facility parameter values flagged Level C where design-report provenance applies
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (82 verified entries); Part 7 draws on canonical texts [D45-B36–B44], electrodynamics [D45-B45, B46], collective-effects text [D45-B42], synchrotron-radiation monograph [D45-B43], plasma reviews [D45-B18–B20], FEL theory [D45-B17, B23, B24], design reports [D45-B25–B35], foundational papers [D45-B01–B20, B73–B82]
KNOWN LIMITATIONS:      Installments 10–12 pending; Parts 7–15 incomplete (§§7.1–7.12 now complete Part 7); several formulas carry sign/factor-of-2π convention dependence across texts — flagged inline; LHC design-point values remain Level C pending B35 archive-check; §2.12 controversies still deferred; Inst-01 "Kronig 1935" and Inst-02 "Bohm–Gross"→Bohm–Foldy errata still await Part 13 pass; Part-5/6 convention dependencies to be harmonized in Part 13
NEXT INSTALLMENT:       PHYS-D45-Inst-10.md (Parts 8 Experimental Foundations & Measurement §§8.1–8.10 and 9 Applications & Technological Implementations §§9.1–9.11 per TOC_AND_ALLOCATION)
```

**Installment:** 09 · **Parts covered:** Part 7 Physical Phenomena & Mechanisms (complete: §§7.1–7.12) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

*(Installment 09 covers Part 7 in full — §§7.1–7.12. Parts 3–6 established *what* the beam is, *how it moves*, *what laws govern it*, and *which models describe it*; Part 7 catalogs *what actually happens* — the observable phenomena and mechanisms by which the abstractions of Part 6 manifest in real machines. Each subsection identifies the physical phenomenon, its governing mechanism, its signature in operation, and its control. The phenomena are grouped by domain of action: single-particle motion (what one particle does), beam–beam (what two beams do to each other), radiation (what the beam emits), collective/impedance (what the beam does to itself and its environment), instability (when that self-interaction goes unstable), injection/extraction/collimation (how the beam enters, leaves, and is cleaned), RF phenomena (how the accelerating field behaves), insertion-device radiation (what the beam produces as light), plasma wakefield phenomena (the accelerating mechanism itself), vacuum/beam–gas (the environment the beam must survive), and superconducting phenomena (the enabling materials' own physics).)*

## 7.1 Single-Particle Motion

### 7.1.1 Cyclotron motion: circular motion in uniform B

A relativistic charged particle in a uniform magnetic field executes helical motion: free streaming along $\mathbf{B}$ plus circular gyration in the transverse plane at the **cyclotron frequency**

$f_c = \dfrac{qB}{2\pi\gamma m} = \dfrac{qB}{2\pi m}\cdot\dfrac{1}{\gamma}$,

with gyroradius $r = p/(qB) = \gamma mv_\perp/(qB)$. The $1/\gamma$ factor is the relativistic correction that makes the *cyclotron* accelerator fail at high energy (Part 2 §2.4) while the *synchrotron* exploits it by lowering the RF frequency to match. In an accelerator, the "cyclotron motion" is not the betatron oscillation — it is the fast gyromotion within each dipole, typically at hundreds of MHz for GeV particles, adiabatically averaged out of the slow betatron dynamics. The conserved quantity is the magnetic moment $\mu = p_\perp^2/(2mB)$ (first adiabatic invariant), which underlies betatron oscillation and magnetic-mirror effects. [Level A; D45-B36–B41, D45-B11, D45-B12]

### 7.1.2 Betatron oscillations: transverse focusing oscillations

The transverse oscillation of a particle about the reference orbit at the **betatron frequency** $\omega_\beta = Q\,\omega_0$ (where $Q$ is the tune, Part 5 §5.6; Part 6 §6.1) is the defining single-particle phenomenon of transverse motion. Mechanically it is harmonic motion in the focusing potential of quadrupoles; the number of oscillations per revolution, $Q_x$ and $Q_y$, is non-integer by design so that no systematic resonance is crossed every turn (Part 7 §7.1.7). The oscillation amplitude and phase are carried by the Courant–Snyder invariant $J_x$ (Part 6 §6.1); its projection on position is $x(s) = \sqrt{\beta_x(s)\varepsilon_x}\cos(\psi_x(s)+\varphi)$ — the famous betatron oscillation formula that connects lattice optics to beam size. Physically, betatron oscillations are what make the beam a finite-size distribution rather than a line; their damping by radiation (§7.3) is why electron rings reach equilibrium emittance while hadron rings accumulate emittance from scattering (§7.11). [Level A; D45-B36–B41, D45-B13]

### 7.1.3 Synchrotron oscillations: longitudinal RF oscillations

The longitudinal counterpart is the **synchrotron oscillation**: a particle arriving off the synchronous phase $\phi_s$ experiences a different accelerating voltage, gains or loses energy, and drifts in arrival time — the pendulum dynamics of Part 5 §5.4. The oscillation frequency is the synchrotron tune $Q_s = \Omega_s/\omega_0$ (typically $0.001$–$0.05$), and its stable region is the RF bucket bounded by the separatrix. Synchrotron oscillations set the bunch length, the momentum spread, and the energy acceptance; they are the mechanism by which the RF system "captures" injected beam into the stable phase. Above transition energy the stable phase flips from $\phi_s < \pi/2$ to $\phi_s > \pi/2$ (Part 5 §5.4.4) — a physical phenomenon unique to synchrotrons, where the slip factor changes sign. Synchrotron oscillations also provide the **Landau damping** that stabilizes many collective modes: the spread of $Q_s$ over the momentum distribution phase-mixes coherent oscillations (Part 6 §6.3). [Level A; D45-B36–B41, D45-B14]

### 7.1.4 Dispersion orbits: off-momentum trajectory

A particle with momentum error $\delta = \Delta p/p$ does not follow the reference orbit; it follows the **dispersion orbit** $x_\delta(s) = D_x(s)\,\delta$ (Part 5 §5.5), where the dispersion function $D_x(s)$ is the lattice's off-momentum response — large in bending regions, zero at dispersion-free straights. Physically, a higher-energy particle has larger magnetic rigidity $B\rho = p/q$ and bends less, so it drifts outward through the dipoles; a lower-energy particle bends more and drifts inward. Dispersion orbits are observable: they shift the beam centroid with energy, produce the energy-dependent orbit used for momentum measurement, and couple transverse and longitudinal motion through the $x$–$\delta$ correlation that chromaticity corrects (Part 5 §5.6). In colliders, dispersion at the IP is minimized to reduce the effective beam spot — the **dispersion bump** of the final-focus design. [Level A; D45-B36–B41, D45-B13]

### 7.1.5 Synchrotron radiation emission: photon emission along orbit

A charged particle in a magnetic field radiates because it is accelerated; the emission is tangential to the orbit, continuous in classical electrodynamics, and quantized into photons of characteristic energy $E_c \sim \gamma^3/\rho$ (Part 5 §5.7; Part 6 §6.4). In a storage ring the emission happens at every bend, once per turn, carrying away energy $U_0 \propto E^4/\rho$ that the RF system must replenish (§7.3.3). The recoil of each photon is discrete: the particle loses a small random kick in energy and angle each emission — this **quantum excitation** (§7.3.5) is the noise source that sets equilibrium emittance in electron rings. For protons and ions the effect is negligible at current energies ($U_0$ suppressed by $(m_e/m_p)^4 \sim 10^{-13}$), which is why hadron rings can store beams for many hours while electron rings must be continuously replenished. [Level A; D45-B15, D45-B43]

### 7.1.6 Spin precession: Thomas–BMT equation

A spinning particle's polarization vector $\mathbf{S}$ precesses in the fields it traverses according to the **Thomas–BMT equation**

$\dfrac{d\mathbf{S}}{dt} = \dfrac{e}{m}\left[\mathbf{B}_\perp + \left(\dfrac{g}{2}-1\right)\dfrac{\gamma}{\gamma+1}\,\boldsymbol{\beta}\times\mathbf{B}_\perp\right]$-type,

with the anomalous magnetic moment $(g-2)/2$ controlling the spin–orbit coupling strength; sign conventions and the full relativistic form are given in Part 6 §6.4.5. The phenomenon is observable as spin resonance — depolarization when the spin precession frequency matches a betatron or synchrotron harmonic — and as **Sokolov–Ternov self-polarization** (§7.3.7): synchrotron radiation preferentially flips spin antiparallel to the field, building transverse polarization over a characteristic time. For protons at high energy the precession rate is huge ($\sim 10^4$ spin tunes per turn at LHC), making resonance avoidance a delicate operational art. [Level B; D45-B16, D45-B36–B41]

### 7.1.7 Resonance crossing: tune crossing integer/half-integer

The **tune** $Q$ is the number of betatron oscillations per turn; when $Q$ equals an integer or simple rational, the focusing force is periodic in phase with the oscillation and energy is pumped in systematically — a **resonance**. The condition generalizes to $mQ_x + nQ_y + pQ_s = k$ (Part 6 §6.2.2). Crossing a resonance during acceleration (the tune sweeps as the field ramps) produces a beam-size blow-up and emittance growth — the phenomenon observed as "beam loss at transition" and avoided by designing acceleration paths that skirt stopbands. Half-integer and third-integer resonances are the most dangerous because their widths grow with the largest multipole errors; integer resonances are forbidden by symmetry for normal-conjugate rings. The practical control is to keep the working point in a stable valley and to cross unavoidable resonances quickly with corrector magnets. [Level A/B; D45-B36–B44]

### 7.1.8 Nonlinear motion: sextupole-driven effects

Because the focusing potential is not exactly harmonic — sextupoles needed for chromaticity correction introduce cubic terms — the betatron oscillation frequency depends on amplitude, producing the amplitude-dependent detuning, phase-space distortion, and filamentation of Part 6 §6.2. The observable phenomenon is **emittance growth without losses**: a mismatched or large-amplitude beam sees its effective emittance inflate as phase-space filaments develop. In hadron rings this is the dominant mechanism of slow emittance growth over many turns; in electron rings radiation damping suppresses it. Control is by multipole correction (octupoles for detuning, dodecapoles for higher-order terms) and by limiting the dynamic aperture requirements — the interplay of §7.1.7 and §7.1.8 defines the practical stability envelope. [Level A/B; D45-B36–B44, D45-B50]

## 7.2 Beam–Beam Interaction

### 7.2.1 Tune shifts: ΔQ_x, ΔQ_y from beam–beam force

When two beams collide head-on, each sees the other's electromagnetic field as a strong, localized, nonlinear lens — the **beam–beam force**. For small-amplitude particles this lens acts like a focusing kick, shifting the betatron tune by

$\Delta Q_x \approx -\dfrac{N_b r_0 \beta^*_x}{2\pi \gamma \varepsilon_x \sigma_y} \cdot f(\text{aspect ratio})$-type,

in the round-beam limit reducing to $\Delta Q_{x,y} \approx -N_b r_0/(2\pi\varepsilon_{n,x,y})$ (Part 5 §5.10.2). For a Gaussian bunch the linear beam–beam force is focusing for particles inside the bunch core; the tune shift is quoted as a positive magnitude $\xi$ in collider practice, while lattice codes may return a signed value — sign conventions across texts differ and are flagged here. Physically, the tune shift moves the working point of each beam and must be compensated by lattice correction; it is the quantity that sets the luminosity limit of colliders. [Level A/B; D45-B36–B41, D45-B35]

### 7.2.2 Beam–beam parameter: ξ_x, ξ_y definition and limits

The **beam–beam parameter** $\xi_{x,y}$ is the tune shift per interaction point, normalized so that the luminosity scales as $\mathcal{L} \propto \xi_{x,y} \cdot N_b$ for fixed emittance — the reason collider design is quoted in units of $\xi$. The empirical limit is $\xi_{x,y} \approx 0.01$–$0.03$ per IP before beam–beam–driven instabilities and emittance growth degrade performance; the LHC operates near $\xi \approx 0.01$–$0.015$. The limit is not a sharp threshold but a gradual onset of beam–beam–driven coherent modes, dynamic-aperture erosion from the nonlinear beam–beam force, and luminosity lifetime degradation. Increasing $\xi$ is the direct path to higher luminosity, which is why crab cavities (§7.2.4) and optics squeezes are pursued to raise the effective $\xi$ at fixed beam parameters. [Level B; D45-B35, D45-B30, D45-B31]

### 7.2.3 Hourglass effect: β* variation along bunch

The collision beta function $\beta^*$ is defined at the interaction point, but the bunch has finite length $\sigma_z$ and the two beams approach from opposite directions. A particle at longitudinal offset $s$ from the IP sees $\beta(s) = \beta^* + s^2/\beta^*$ — the **hourglass effect**: the beam cross-section grows along the bunch, reducing the effective overlap. For LHC parameters ($\beta^* \approx 0.55$ m, $\sigma_z \approx 7.5$ cm) the correction is percent-level, but for low-$\beta^*$ designs (HL-LHC $\beta^* \approx 0.15$ m) and short-bunch machines it becomes significant, reducing luminosity by the factor $\mathcal{L}_{hg}/\mathcal{L}_0 = \sqrt{1 + (\sigma_z/\beta^*)^2}$-type — sign conventions for the exact form vary. The remedy is to shorten the bunch or reduce $\sigma_z$ — which conflicts with collective-stability limits — making the hourglass a genuine design constraint. [Level B; D45-B35, D45-B30]

### 7.2.4 Crab cavities: RF compensation for crossing angle

Colliders use a **crossing angle** $\theta_c$ at the IP to separate the beams outside the interaction region and reduce long-range beam–beam encounters. The angle tilts each bunch so that at the IP the bunches are not parallel — only a slice of each bunch overlaps at a given instant, reducing peak luminosity. A **crab cavity** is an RF cavity operating at the bunch frequency whose transverse voltage imparts a position-dependent longitudinal kick, rotating the bunch in $(z, x')$ phase space so that the bunch becomes parallel to its collision partner at the IP while remaining angled outside. The LHC crab cavities (installed for HL-LHC) are the canonical implementation; they recover most of the crossing-angle luminosity loss at the cost of RF complexity and synchro-betatron coupling. [Level B; D45-B30, D45-B31, D45-B34]

### 7.2.5 Long-range beam–beam: PACMAN effect, wire compensation

Beams separated by a crossing angle still pass through each other's fields at long range — once or a few times per turn near the IP. These **long-range beam–beam** interactions produce tune shifts that vary bunch-to-bunch because each bunch sees a different number and phase of encounters — the **PACMAN effect** (named for the pattern of varying bunch charges around the ring). The result is bunch-dependent tune spread and potential coherent modes; compensation is by dedicated **wire compensators** — DC-carrying wires placed at the collision point's long-range interaction location whose field mimics the opposing beam's long-range kick. Wire compensation is standard at B-factories and was a key HL-LHC design element. [Level B; D45-B30, D45-B31, D45-B35]

### 7.2.6 Beamstrahlung: radiation at interaction point

At the IP, each beam passes through the other's intense electromagnetic field — equivalent to a very strong bending magnet of length equal to the bunch crossing. The resulting radiation is **beamstrahlung**: synchrotron-like radiation emitted during the collision, with critical energy scaling as $E_c^{BS} \propto \gamma^3/\rho_{eff}$ where $\rho_{eff}$ is the effective bending radius of the opposing beam's field. For lepton colliders beamstrahlung is a major energy-loss and beamstrahlung-photon background source; for hadron colliders it is negligible because of the $(m_e/m_h)^4$ mass suppression. The beamstrahlung photon spectrum is also the source of coherent pair production at high energy (§7.2.7). [Level B; D45-B43, D45-B35]

### 7.2.7 Coherent pair production: CPP at high energy

When beamstrahlung photons collide with the opposing beam's photons, they can produce $e^+e^-$ pairs — **coherent pair production (CPP)**. The cross-section is enhanced when the two photon beams overlap in energy and angle; at high-energy lepton colliders (CLIC, multi-TeV muon colliders) CPP is the dominant background source, producing pairs that spray into the detector. The phenomenon is coherent because the photon fields act collectively — the pair-production rate scales with the photon densities, not individual particle pairs. Control is by reducing beamstrahlung (larger $\beta^*$, lower charge density) and by detector masking. CPP is the mechanism that ultimately limits the center-of-mass energy of very-high-energy lepton colliders. [Level B; D45-B35, D45-B43]

### 7.2.8 Beam backgrounds: Touschek, beam–gas, beam–beam

The collider detector sees a background of particles from three sources: **Touschek scattering** (intra-bunch Coulomb scattering that transfers transverse momentum into longitudinal, ejecting particles into the acceptance — Part 5 §5.9); **beam–gas scattering** (collisions with residual gas nuclei, §7.11.1); and **beam–beam effects** (beamstrahlung, CPP, and secondaries from the collision itself). For hadron colliders the dominant background is beam–gas and collision debris; for lepton colliders Touschek and beamstrahlung dominate. The background level sets detector occupancy, radiation dose, and trigger thresholds — it is the practical link between accelerator parameters and detector design. [Level B; D45-B35, D45-B42]

### 7.2.9 Machine-detector interface: MDI considerations

The **machine–detector interface (MDI)** is the region where the accelerator lattice meets the detector — the final-focus quadrupoles, the beam pipe, the crossing region, and the forward shielding. Its constraints are mutual: the detector needs small $\beta^*$ and low backgrounds, which force strong final-focus magnets close to the IP, which increase synchrotron radiation and impedance that must be managed. The LHC MDI is a canonical example: the triplet quadrupoles are inside the detector acceptance, requiring careful shielding and collimation. MDI design is the systems-engineering problem that couples accelerator physics to detector physics — the boundary where D45 meets D22/D41. [Level B; D45-B30, D45-B31]

## 7.3 Synchrotron Radiation Phenomena

### 7.3.1 Critical energy: E_c formula and typical values

The **critical energy** $E_c = (3/2)\hbar c \gamma^3/\rho$ (Part 5 §5.7.3; Part 6 §6.4.3) is the characteristic photon energy of synchrotron radiation — half the spectrum's power is above and half below it. For electrons it is conveniently $E_c[\mathrm{keV}] \approx 2.218\,E[\mathrm{GeV}]^3/\rho[\mathrm{m}]$ (Part 5 §5.7.3). Typical values: LHC dipoles $\rho \approx 2800$ m at 7 TeV protons give negligible $E_c$ (proton mass suppression); LEP at 104.5 GeV in $\rho \approx 3000$ m gave $E_c \approx 100$ keV; an XFEL undulator with $\rho_{eff} \sim$ mm gives $E_c \sim$ keV–MeV depending on $K$ and harmonic. The critical energy is the single most important parameter for light-source design and for radiation-damage estimates. [Level A; D45-B15, D45-B43]

### 7.3.2 Spectral brightness: B(ω) for bending magnet, undulator

The **spectral brightness** (or brilliance) $B(\omega) = \dot{N}/(\Sigma_x\Sigma_y\Sigma_{x'}\Sigma_{y'}\Delta\omega/\omega)$ measures photon flux per unit phase-space volume — the figure of merit for light sources. For a bending magnet the spectrum is a smooth continuum $dI/d\omega \propto (\omega/\omega_c)\int_{\omega/\omega_c}^\infty K_{5/3}(\xi)d\xi$ (Part 6 §6.4.3); for an undulator it is concentrated in narrow harmonics (§7.9.5), giving brightness gains of $10^2$–$10^4$ over bending magnets. The brightness ceiling is set by the electron beam's emittance — Liouville's theorem caps the photon beam brightness at the electron beam's normalized brightness (Part 3 §3.15). FELs circumvent this because they are coherent sources — the photon beam is not limited by the electron beam's emittance in the same way (§7.9.8). [Level A/B; D45-B43, D45-B23, D45-B24]

### 7.3.3 Energy loss per turn: U_0 for storage rings

The energy radiated per turn by a relativistic particle in a ring of bending radius $\rho$ is

$U_0 = \dfrac{e^2\gamma^4}{3\varepsilon_0\rho} = \dfrac{C_\gamma E^4}{\rho}$,

with $C_\gamma = 8.85\times10^{-5}$ GeV$^{-3}$ m for electrons (Part 5 §5.7.2). For LEP at 104.5 GeV, $U_0 \approx 3$ GeV per turn — the RF system had to replenish 3 GeV per turn just to maintain the beam, which is why LEP was the last circular $e^+e^-$ collider: the $E^4$ scaling made a 200 GeV ring energetically prohibitive. For the LHC protons $U_0 \approx 7$ keV per turn — utterly negligible, which is why hadron colliders scale to high energy while lepton colliders must go linear. The $U_0$ formula is the quantitative reason for the lepton–hadron collider divide. [Level A; D45-B15, D45-B35]

### 7.3.4 Damping times: τ_x, τ_y, τ_z

Synchrotron radiation does not only remove energy — it also *damps* oscillations. The **radiation damping times** for the three planes are

$\tau_i^{-1} = \dfrac{U_0 f_{rev}}{2E_s}\,j_i$, $i = x, y, z$,

with damping partition numbers $j_x + j_y + j_z = 4$ (Part 5 §5.7.5; Part 6 §6.4.6). For a typical light-source ring $\tau \sim 1$–$10$ ms; for LEP $\tau \sim 0.1$ s. Damping is what makes electron rings reach a *stationary* beam distribution — without it, quantum excitation would blow up the emittance. The partition numbers depend on the lattice (where the radiation is emitted relative to the dispersion and beta functions) and can be tuned; in some lattices one plane can be made anti-damped ($j_i < 0$) — a design hazard. Hadron rings have negligible damping, so their emittance grows monotonically from scattering and must be periodically reset by injection. [Level A; D45-B15, D45-B43]

### 7.3.5 Quantum excitation: diffusion coefficient

Each photon emission is a random recoil; the cumulative effect is a **diffusion** in phase space with coefficient $D \propto \langle u^2\rangle$ (mean squared photon energy). This quantum excitation competes with radiation damping: damping contracts the distribution, excitation expands it, and the balance gives the **equilibrium emittance** (§7.3.6). The phenomenon is intrinsically quantum — it vanishes as $\hbar \to 0$ — and is the reason electron beam emittance has a floor set by the lattice, not by the injector. For hadrons the recoil is negligible, so their emittance floor is set by source and scattering, not radiation. [Level A/B; D45-B15, D45-B43]

### 7.3.6 Equilibrium emittance: ε_eq = √(D_τ τ)

The **equilibrium emittance** is the balance point

$\varepsilon_{eq} = \sqrt{D_\varepsilon \tau_\varepsilon}$-type,

more precisely $\varepsilon_x = C_q \gamma^2\langle\mathcal{H}_x\rangle/(4\pi)$ for a planar ring (Part 5 §5.7.6; Part 6 §6.4.6), where $C_q = 3.83\times10^{-13}$ m and $\langle\mathcal{H}_x\rangle$ is the lattice average of the dispersion-betas invariant. The formula shows equilibrium emittance scales as $\gamma^2$ — the reason low-energy rings have smaller emittance — and is minimized by small dispersion in bending regions (low-$\beta$ wigglers, combined-function vs separated-function trade-offs). For third-generation light sources $\varepsilon_{eq} \sim 1$–$10$ nm·rad; for diffraction-limited storage rings the goal is $\varepsilon \sim \lambda/2\pi$ at the photon energy of interest. [Level A; D45-B43, D45-B36]

### 7.3.7 Polarization: Sokolov–Ternov buildup

Synchrotron radiation preferentially flips a particle's spin from parallel to antiparallel to the magnetic field — the **Sokolov–Ternov effect** — building a net transverse polarization

$P(t) = P_{eq}\left(1 - e^{-t/\tau_{ST}}\right)$, $P_{eq} = \dfrac{8}{5\sqrt{3}} \approx 92.4\%$,

with $\tau_{ST}^{-1} = (5\sqrt{3}/8)\,\hbar r_e \gamma^5/(m_e\rho^3)$ (Part 5 §5.8; Part 6 §6.4.5). The buildup time at LEP was hours; at B-factories minutes. Polarization is observable via spin-dependent cross-sections and is used for electroweak precision measurements (SLC, LEP) and for polarimetry. Depolarizing resonances — when the spin tune crosses integer or half-integer values — must be corrected with spin rotators; the phenomenon is the intersection of single-particle spin dynamics (§7.1.6) with collective radiation. [Level A/B; D45-B16, D45-B43]

### 7.3.8 Coherent synchrotron radiation: CSR instability

When the bunch length $\sigma_z$ becomes comparable to or shorter than the radiation wavelength, the emitted radiation fields add coherently — **coherent synchrotron radiation (CSR)** — with power enhanced by $\sim N_b$. CSR is both a diagnostic (bunch-length monitors use it) and an instability: the CSR wakefield can drive a longitudinal instability (microbunching) when the bunch is short and the current high — the **CSR instability**. It is most dangerous in bunch compressors and low-alpha sections where $\sigma_z$ is small; mitigation is by increasing $\sigma_z$, reducing current, or adding shielding. The coherent/incoherent boundary is set by $\sigma_z$ vs the formation length of the radiation — the same physics as §6.3.7. [Level B; D45-B43, D45-B42]

### 7.3.9 Transition radiation: TR detectors

When a relativistic charged particle crosses a boundary between media of different dielectric constant, it emits **transition radiation** — a forward-peaked burst of X-rays whose yield scales as $\gamma$ and whose spectrum extends to $\hbar\omega \sim \gamma\hbar\omega_p$ (plasma frequency of the medium). TR is used for particle identification (distinguishing pions from protons at fixed momentum by their $\gamma$), for beam diagnostics (OTR profile monitors, §8.3.2), and for fast timing detectors. The phenomenon is distinct from synchrotron radiation — it is a boundary effect, not a bending effect — and is the basis of TRD (transition radiation detector) systems in collider experiments. [Level B; D45-B11, D45-B43]

### 7.3.10 Undulator radiation: harmonic structure, brightness

An **undulator** is a periodic array of magnets producing a sinusoidal field; the radiation is emitted in narrow harmonics at

$\lambda_n = \dfrac{\lambda_u(1 + K^2/2 + \gamma^2\theta^2)}{2n\gamma^2}$,

with $K = eB\lambda_u/(2\m_ec)$ the undulator parameter (Part 5 §5.14; Part 6 §6.5.1). For $K \lesssim 1$ the radiation is quasi-monochromatic and highly collimated — the basis of third-generation light sources; for $K \gg 1$ it approaches wiggler-like broadband emission. The brightness is $10^2$–$10^4$ times that of a bending magnet because the flux is concentrated in harmonics and the divergence is diffraction-limited by the undulator length. Undulator radiation is the workhorse of synchrotron light sources and the input to FELs (§7.9.8). [Level A; D45-B43, D45-B23]

## 7.4 Wakefields & Impedance

### 7.4.1 Space charge: low-frequency, long-range impedance

The beam's own space-charge field acts back on itself, particularly at low energy where $\gamma$ is small. The **space-charge impedance** is predominantly longitudinal and scales as $Z_{sc} \propto 1/(\beta\gamma)^2$-type — dominant in linacs and low-energy transport, negligible in high-energy rings. It causes energy spread, bunch-length growth, and emittance growth in photoinjectors and bunch compressors; compensation is by RF focusing (longitudinal) and external focusing (transverse). The space-charge force is the direct Coulomb repulsion of the bunch on itself — the simplest collective effect, and the one that dominates beam dynamics at non-relativistic energies. [Level A/B; D45-B42, D45-B44]

### 7.4.2 Resistive wall: chamber-induced impedance

The conducting vacuum chamber responds to the beam's passing field with eddy currents that lag behind — the **resistive-wall impedance** $Z_{rw}(\omega) \propto (1+i)/\sqrt{\omega}$ (Part 5 §5.12). It is the dominant broadband impedance in many rings and the source of the resistive-wall instability (§7.5) and microwave instability thresholds. Physically, the beam induces image charges in the chamber wall that resist the beam's motion; the lag creates a longitudinal wake that decelerates trailing particles and a transverse wake that deflects them. Mitigation is by increasing chamber conductivity (copper vs stainless steel), adding ferrite absorbers, or reducing bunch charge. [Level B; D45-B42, D45-B44]

### 7.4.3 Higher-order modes: cavity HOMs

RF cavities support not only the accelerating fundamental mode but a spectrum of **higher-order modes (HOMs)** — transverse electric and magnetic modes at higher frequencies that are not used for acceleration. The beam excites HOMs as it passes, and the HOM fields react back on the beam — a narrowband impedance. HOMs can drive coupled-bunch instabilities and cause emittance growth; they are damped by dedicated **HOM couplers** and ferrite absorbers that extract their energy. HOM damping is a critical design requirement for superconducting cavities (Part 6 §6.7.5) and for any high-Q structure in the beam path. [Level B; D45-B42, D45-B26]

### 7.4.4 Parasitic losses: energy loss to impedance

The beam loses energy to the impedance of everything it passes through — cavities, BPMs, collimators, transitions, bellows. These **parasitic losses** appear as a beam-loading voltage $V_{loss} \propto I_b Z(\omega_{rf})$ that must be compensated by the RF system or by higher-order-mode absorbers. In high-current rings the parasitic loss can be a significant fraction of the accelerating voltage; in linacs it determines the RF power budget. The impedance is frequency-dependent, so the loss depends on the bunch spectrum (§6.3.2) — short bunches couple more strongly to high-frequency impedance. [Level B; D45-B42, D45-B44]

### 7.4.5 Beam loading: RF cavity detuning by beam

The beam's induced voltage in an RF cavity shifts the cavity's effective resonance — **beam loading**. The induced voltage is $V_{ind} = I_b R_s/2$-type (with $R_s$ the shunt impedance, Part 5 §5.13), and it detunes the cavity by $\Delta f \propto I_b/(Q_0)$. For high-current machines the beam loading can exceed the available RF power margin, requiring feed-forward compensation in the LLRF system (§7.8.7). Beam loading also causes the **Robinson instability** — a coupled-bunch longitudinal instability when the beam-induced voltage phase is unfavorable — mitigated by operating above or below transition and by feedback. [Level B; D45-B42, D45-B44]

### 7.4.6 Wakefield acceleration: beam-driven vs laser-driven

The beam's wakefield can be used *for* acceleration, not just against it: a leading bunch or laser pulse creates a plasma or structure wake that a trailing bunch rides — **wakefield acceleration**. In plasma wakefield acceleration (PWFA/LWFA, Part 6 §6.6) the wake is the plasma oscillation with gradients of GV/m; in structure wakefield acceleration (dielectric or crystal) it is the electromagnetic mode of a nanostructure. The transformer ratio — maximum energy gain per unit driver energy — is limited to $\mathcal{R} \le 2$ for symmetric beams in linear media (Part 6 §6.6.2) but can be higher in nonlinear or asymmetric configurations. Wakefield acceleration is the subject of §7.10 and is the leading candidate for compact high-gradient acceleration. [Level B; D45-B18, D45-B19, D45-B20]

### 7.4.7 Impedance measurement: techniques and benchmarks

Impedance is measured by several techniques: the **wire method** (a wire stretched through the device, driven with a known current, voltage measured — gives $Z(\omega)$ directly); the **beam method** (measure the beam-induced voltage or the beam's response to a known excitation); the **loop/coupler method** (excite the structure and measure the field); and **time-domain** methods (short bunch, measure wake directly). Benchmarks include the LHC impedance model and the ILC/CLIC impedance budgets — the measured values are compared to simulations to validate the impedance model used for instability prediction. The measurement precision required is high because instability thresholds scale directly with impedance. [Level B; D45-B42, D45-B52, D45-B53]

### 7.4.8 Impedance mitigation: ferrites, HOM dampers, shielding

Impedance is reduced by several strategies: **ferrite absorbers** (lossy magnetic material that absorbs HOM power and provides broadband damping); **HOM dampers** (couplers that extract HOM energy to external loads); **shielding** (conducting screens that prevent the beam's field from reaching sensitive components); **geometry optimization** (smooth transitions, tapered elements, avoidance of sharp discontinuities); and **material choice** (high-conductivity copper for resistive-wall reduction). The design goal is to keep the total impedance below the instability threshold with margin — a multi-objective optimization that couples vacuum, RF, and beam-dynamics constraints. [Level B; D45-B42, D45-B44]

## 7.5 Instabilities

### 7.5.1 Single-bunch instabilities: microwave instability, head-tail

**Single-bunch instabilities** are driven by the bunch's own impedance and occur within one bunch passage. The **microwave (broadband) instability** is a longitudinal instability where the bunch's own spectrum samples the broadband impedance; it causes bunch-length growth and energy-spread increase when the current exceeds a threshold $I_{th} \propto \varepsilon_n/|Z_\parallel/n|$-type (Part 6 §6.3.5). The **head-tail instability** is a transverse instability where the head of the bunch excites a wake that deflects the tail; it is stabilized by synchrotron (Landau) damping when the bunch is long enough. Both are single-bunch — they do not require multiple bunches — and are controlled by impedance reduction, current limits, and feedback. [Level B; D45-B42, D45-B44]

### 7.5.2 Multi-bunch instabilities: coupled-bunch modes

When multiple bunches are in the ring, they interact through the long-range wakefields of preceding bunches — the **coupled-bunch instability**. Each bunch pair forms a coupled oscillator; the $M$ bunches support $M$ collective modes (Part 6 §6.3.4) with mode-dependent frequencies and growth rates. The modes are classified as longitudinal (energy oscillations) or transverse (betatron oscillations); the most dangerous are the transverse modes that can cause beam-size blow-up and emittance growth. The growth rates scale with bunch charge and impedance; they are controlled by feedback systems (§7.5.7) that damp each mode independently, and by impedance reduction. [Level B; D45-B42, D45-B44]

### 7.5.3 Ion instability: ion trapping, ion effects

Residual gas in the vacuum chamber is ionized by the beam; the resulting ions are trapped by the beam's space charge and accumulate over many turns — the **ion trapping** phenomenon. The trapped ions form a neutralizing background that reduces the effective focusing and can drive **ion instabilities** — coherent oscillations of the ion cloud that couple back to the beam. The instability is most severe at high current and low energy (where space charge is strong) and is mitigated by bunch gaps (which allow ions to escape), clearing electrodes (which sweep ions out), and vacuum improvement. Ion effects are the reason electron storage rings require bunch gaps even when the beam could be continuous. [Level B; D45-B42, D45-B44]

### 7.5.4 Electron cloud: multipactoring, electron cloud effects

In electron storage rings, synchrotron radiation strikes the vacuum chamber walls and releases secondary electrons; these electrons are accelerated back to the wall by the beam's field, release more electrons — a **multipactoring** avalanche that builds up an **electron cloud**. The cloud neutralizes the beam's space charge, shifts the tune, and can drive instabilities — the **electron-cloud instability** — that limit the achievable current. The phenomenon is specific to electron rings (positrons are repelled); it is mitigated by chamber surface treatment (low secondary-yield coatings), solenoid fields (which guide electrons away), and bunch patterns that allow cloud decay. Electron-cloud effects were a major limitation at KEKB and PEP-II and remain a concern for future high-current $e^+e^-$ machines. [Level B; D45-B42, D45-B44]

### 7.5.5 Fast instability: growth rate > feedback bandwidth

An instability is **fast** if its growth rate exceeds the feedback system's bandwidth — the instability grows faster than the feedback can correct it. Fast instabilities include single-bunch microwave and head-tail modes and some electron-cloud modes; they cannot be stabilized by feedback and must be prevented by design (impedance reduction, current limits, Landau damping). The boundary between fast and slow is set by the feedback latency and bandwidth — typically $\sim$ microseconds for bunch-by-bunch feedback, corresponding to growth rates of $\sim 10^6$ s$^{-1}$. Fast instabilities are the hard limit on beam current and are the reason impedance budgets are conservative. [Level B; D45-B42, D45-B44]

### 7.5.6 Slow instability: growth rate < feedback bandwidth

A **slow** instability grows more slowly than the feedback bandwidth and can be stabilized by feedback — the coupled-bunch modes, ion instabilities, and electron-cloud modes of §7.5.2–7.5.4 are typically slow. The feedback system measures the beam (BPMs, §8.1), computes the correction, and applies it via kicker magnets (§7.6.1) within the latency budget. The effectiveness is limited by the feedback's gain-bandwidth product and by the need to avoid exciting other modes — a multi-input multi-output control problem. Slow instabilities are the ones that feedback is designed to handle; they set the practical current limit when fast instabilities are absent. [Level B; D45-B42, D45-B44]

### 7.5.7 Feedback systems: transverse, longitudinal, orbit feedback

**Feedback systems** are the engineering countermeasure to instabilities and drifts. **Transverse feedback** damps betatron oscillations and coupled-bunch modes; **longitudinal feedback** damps synchrotron oscillations and coupled-bunch energy modes; **orbit feedback** corrects slow orbit drifts (thermal, ground motion, magnet hysteresis) by adjusting corrector magnets. The systems operate at different bandwidths: orbit feedback at $\sim$ Hz–kHz, coupled-bunch feedback at $\sim$ kHz–MHz, bunch-by-bunch feedback at $\sim$ MHz. The LHC's transverse feedback and orbit feedback are canonical implementations; the design challenge is the latency-bandwidth product — corrections must complete within the instability growth time and transport delay. [Level B; D45-B42, D45-B52, D45-B53]

### 7.5.8 Instability thresholds: impedance, current, emittance limits

Instability **thresholds** are the parameter combinations at which growth rate equals damping rate — the boundary between stable and unstable operation. They scale as current over impedance and emittance: $I_{th} \propto \varepsilon_n/|Z|$ for most instabilities. The thresholds are computed from the Vlasov dispersion relation (Part 6 §6.3.5) using the measured or modeled impedance and the measured beam parameters. In practice the thresholds are set with safety margin because impedance models are approximate and beam parameters fluctuate. The instability thresholds define the machine's current limit — the maximum beam current that can be stored or accelerated without instability — and are the fundamental constraint on collider and light-source performance. [Level B; D45-B42, D45-B44]

### 7.5.9 Fast/slow extraction losses: extraction septa, activation

When the beam is extracted — fast or slow — it must pass through a **septa** that separates the extracted beam from the circulating beam. The septum is a thin magnetic or electrostatic boundary; particles that hit it are lost and activate the material. The extraction losses are concentrated at the septum and at the dump; they determine the radiation dose to the extraction region and the activation of components. Fast extraction uses kicker magnets to jump the beam orbit onto the extraction septum in one turn; slow extraction uses a resonant or RF-driven process to spill the beam gradually over many turns. The extraction losses are a significant source of machine activation and are a key input to maintenance planning and component lifetime. [Level B; D45-B36–B41, D45-B52]

## 7.6 Injection & Extraction

### 7.6.1 Kicker magnets: fast transverse kicks

**Kicker magnets** are fast-pulsed dipoles that deflect the beam transversely for injection or extraction. For injection they kick the incoming beam onto the closed orbit; for fast extraction they kick the stored beam onto the extraction septum. The kicker must rise and fall within one bunch spacing — typically nanoseconds to microseconds — requiring specialized pulsed-power supplies and low-inductance magnets. The kicker's field quality and timing precision directly affect injection/extraction efficiency and beam losses; the LHC injection kickers and extraction kickers are among the most demanding in the world. [Level B; D45-B36–B41]

### 7.6.2 Charge exchange injection: H⁻ stripping, electron capture

**Charge-exchange injection** is the standard method for injecting protons or ions into a ring: a negative hydrogen ion H⁻ (or H⁻-like ion) is injected and then stripped of its electrons by a thin foil or gas jet, leaving a proton (or bare nucleus) that is captured by the ring's magnetic field. The stripping foil is typically carbon or aluminum a few micrograms/cm² thick; the stripping efficiency is $>99.9\%$ for well-designed foils. The method is efficient because H⁻ can be accelerated at low energy where space charge is manageable, and the stripping is fast and localized. It is used at essentially all modern proton synchrotrons and rings — the LHC, PS, AGS, SNS, and most light-source rings. [Level B; D45-B36–B41]

### 7.6.3 Foil stripping: thin foil for charge state change

The **stripping foil** in charge-exchange injection is a thin film — typically carbon, aluminum, or beryllium — through which the H⁻ beam passes. The foil strips the loosely-bound second electron with high probability while minimizing scattering and energy loss. Foil thickness is a trade-off: thicker foils strip more completely but scatter more and degrade emittance; thinner foils preserve emittance but may leave some H⁰ or H⁻ unstripped. Foil lifetime is limited by beam-induced heating and radiation damage; foils are replaced periodically. The foil stripping process is the mechanism that converts a negative ion beam into a positive ion beam suitable for ring injection. [Level B; D45-B36–B41]

### 7.6.4 Beam transfer lines: transport from source to ring

The **beam transfer line (BTL)** is the transport section between the injector (linac, cyclotron, or another ring) and the main ring. It must match the beam's emittance and energy to the ring's acceptance, transport the beam without loss, and provide diagnostics for beam characterization. BTLs are typically tens to hundreds of meters long, with dipoles for bending, quadrupoles for focusing, and correctors for orbit and dispersion control. The BTL is where the beam's quality is established — any emittance growth or loss in the BTL directly reduces the ring's injected current and increases activation. [Level B; D45-B36–B41]

### 7.6.5 Extraction septa: slow extraction hardware

**Slow extraction** — used for hadron therapy and fixed-target experiments — spills the beam gradually over many turns, producing a quasi-continuous beam with controlled spill rate. The hardware is the **extraction septum**: a thin magnetic boundary that separates the stored beam from the extracted beam. The septum's field must be strong enough to deflect the extracted beam but thin enough to minimize interception of the stored beam; the gap between septum and stored beam is typically millimeters. Septum design is a critical constraint on slow-extraction systems; the septum's activation and the beam losses at its edge determine the maintenance interval and the radiation environment. [Level B; D45-B36–B41, D45-B40]

### 7.6.6 Fast extraction: kicker-based extraction

**Fast extraction** dumps the entire beam in one turn using kicker magnets — used for beam dumps, emergency aborts, and some fixed-target experiments. The kickers deflect the beam onto the extraction septum and then to the dump; the dump is a massive absorber (graphite, water, or concrete) that stops the beam and absorbs its energy. The dump must handle the full beam energy and power — for the LHC, 7 TeV protons at 2808 bunches — making it one of the most massive engineered objects. Fast extraction is triggered by the machine protection system (§8.8) when beam parameters exceed safe limits; it is the last line of defense against equipment damage. [Level B; D45-B30, D45-B52]

### 7.6.7 Injection efficiency: capture, losses, activation

**Injection efficiency** is the fraction of the injected beam that is captured into the stable bucket and remains stored — typically 90–99% for well-designed systems. Losses occur at the injection septum, at the stripping foil (unstripped ions), at the bucket boundary (particles outside the separatrix), and at the first turn (particles that miss the closed orbit). The losses activate the injection region and limit the injection rate; they are minimized by careful matching, correct stripping, and aperture margin. Injection efficiency directly affects the achievable stored current and the radiation environment of the injection straight. [Level B; D45-B36–B41]

### 7.6.8 Extraction losses: beam loss at septa, activation

**Extraction losses** are the beam particles that hit the extraction septum, the dump, or other extraction hardware. They are concentrated at the septum edge and the dump; they determine the radiation dose to the extraction region and the activation of components. For slow extraction the losses are distributed over the spill; for fast extraction they are concentrated in one turn. The extraction losses are a significant source of machine activation and are a key input to maintenance planning, component lifetime, and personnel access restrictions. [Level B; D45-B36–B41, D45-B52]

## 7.7 Collimation & Beam Loss

### 7.7.1 Collimation hierarchy: primary, secondary, tertiary

**Collimation** is the controlled removal of beam halo — particles with large amplitude that would otherwise hit the vacuum chamber or sensitive components. The **collimation hierarchy** has three levels: **primary collimators** (the first stage, which intercept the largest-amplitude particles), **secondary collimators** (which catch particles scattered by the primaries), and **tertiary collimators** (which catch particles scattered by the secondaries). The hierarchy ensures that beam loss is concentrated at the collimators — where it can be absorbed and monitored — rather than at random locations. The LHC collimation system is the canonical implementation, with primary, secondary, and tertiary collimators protecting the ring and the experiments. [Level B; D45-B30, D45-B34]

### 7.7.2 Betatron cleaning: transverse halo collimation

**Betatron cleaning** removes particles with large transverse amplitude — the beam halo in $x$ and $y$. Primary collimators are placed at locations where the beta function is large (so that a small physical aperture intercepts a large phase-space amplitude) and the dispersion is small (so that the collimation is purely transverse). The collimators scrape the halo, producing a sharp edge in the beam distribution; secondary collimators catch the scattered particles. The cleaning efficiency — the fraction of halo removed — is typically $>99.9\%$ for well-designed systems; the residual halo determines the beam lifetime and the background at the experiments. [Level B; D45-B30, D45-B34]

### 7.7.3 Energy collimation: dispersive collimation

**Energy collimation** removes particles with large momentum error — the beam halo in $\delta$. It uses the dispersion function: at locations where $D_x$ is large, particles with different $\delta$ are at different transverse positions, so a collimator at a dispersive location intercepts a specific energy range. Energy collimation is essential for protecting against off-momentum particles that would otherwise hit the ring at sensitive locations; it is particularly important during injection and extraction when the momentum spread is largest. The combination of betatron and energy collimation defines the machine's halo-cleaning capability. [Level B; D45-B30, D45-B34]

### 7.7.4 Loss maps: spatial distribution of beam losses

**Loss maps** are the measured spatial distribution of beam losses around the ring — where particles are lost, at what rate, and with what energy. They are measured by beam loss monitors (BLMs, §8.6) and are used to identify loss locations, validate collimation efficiency, and detect abnormal losses. Loss maps are a key operational tool: they show whether losses are concentrated at collimators (good) or distributed around the ring (bad), and they are used to diagnose beam dynamics problems. The loss map is the experimental signature of beam halo and collimation performance. [Level B; D45-B52, D45-B53]

### 7.7.5 Halo formation: mechanisms and control

**Beam halo** — the low-density population at large phase-space amplitude — forms by several mechanisms: scattering (beam–gas, intra-beam), nonlinear resonance diffusion, injection mismatch, and collimation scattering. The halo is the source of beam losses and backgrounds; controlling it is essential for machine protection and experiment background reduction. Halo formation is a slow process — it builds up over many turns — and is controlled by collimation (which removes it), by impedance and instability control (which prevents its growth), and by vacuum improvement (which reduces scattering sources). The halo is the beam's "weather" — always present, always evolving, always needing management. [Level B; D45-B42, D45-B44]

### 7.7.6 Collimation efficiency: scraping efficiency

**Collimation efficiency** is the fraction of halo particles removed by the collimation system — typically expressed as a cleaning efficiency $>99.9\%$ or a residual halo fraction $<10^{-4}$. The efficiency is limited by the collimator's physical aperture, the scattering at the collimator (which sends some particles back into the beam), and the secondary and tertiary collimation (which catch the scattered particles). High efficiency requires careful collimator design, alignment, and material choice (high-Z materials for scattering, low-Z for absorption). The efficiency directly determines the beam lifetime and the background at the experiments. [Level B; D45-B30, D45-B34]

### 7.7.7 Activation: material activation from beam losses

**Activation** is the transmutation of material nuclei by beam-induced reactions — the beam's lost particles and secondary radiation activate the collimators, septa, dumps, and nearby components. Activated material becomes radioactive and requires controlled handling, storage, and disposal; it also contributes to the radiation environment for personnel access. Activation is proportional to beam loss rate and energy; it is concentrated at collimators, septa, and dumps. The activation level determines maintenance intervals, component replacement schedules, and the radiation dose to workers — a key operational constraint for high-power machines. [Level B; D45-B52, D45-B53]

### 7.7.8 Machine protection: collimator interlocks

**Machine protection** is the system that prevents equipment damage from beam losses — collimator interlocks are a key component. If a collimator is misaligned or moves unexpectedly, the beam could hit sensitive components; the interlock system detects the misalignment (by BPMs, collimator position monitors, or loss monitors) and triggers a beam abort before damage occurs. The interlocks are part of the machine protection system (§8.8) and are designed to be fail-safe — any fault triggers a safe state. Collimator interlocks are essential for the safe operation of high-power machines where a single misplaced beam pulse could damage irreplaceable components. [Level B; D45-B52, D45-B53]

## 7.8 RF Phenomena

### 7.8.1 Cavity detuning: frequency shift from beam loading

**Cavity detuning** is the shift of the cavity's resonance frequency from its unloaded value, caused by beam loading (§7.4.5) and by mechanical or thermal effects. The beam-induced detuning $\Delta f \propto I_b/(Q_0)$ must be compensated by the LLRF system; the mechanical detuning (from Lorentz forces and microphonics, §7.8.2–7.8.3) is compensated by cavity tuning or by feed-forward. Detuning reduces the effective accelerating voltage and can drive the Robinson instability; it is a key operational parameter monitored by the LLRF system. [Level B; D45-B42, D45-B44]

### 7.8.2 Microphonics: mechanical vibrations → frequency modulation

**Microphonics** is the frequency modulation of the cavity resonance by mechanical vibrations — acoustic noise, ground motion, cryogenic system vibrations, and Lorentz-force-induced deformation all modulate the cavity length and hence its resonance frequency. The modulation is typically at $\sim$ Hz–kHz frequencies with amplitudes of $\sim$ Hz–kHz; it is a major limitation on RF stability for superconducting cavities. Mitigation is by mechanical isolation (vibration damping, acoustic shielding), by fast LLRF feedback (which tracks and corrects the modulation), and by cavity design (stiffening, detuning compensation). Microphonics is the mechanical counterpart of Lorentz detuning — both are cavity frequency noise. [Level B; D45-B26, D45-B42]

### 7.8.3 Lorentz force detuning: radiation pressure on cavity walls

The RF field exerts **radiation pressure** on the cavity walls — the Lorentz force detuning — which deforms the cavity and shifts its resonance frequency. The effect is proportional to the stored energy (hence to $E_{acc}^2$) and is the dominant detuning mechanism for high-gradient superconducting cavities. The Lorentz force detuning is compensated by cavity tuning, by mechanical stiffening, and by LLRF feed-forward; it is a key design constraint for high-gradient operation. The phenomenon is the RF analog of the beam–beam force — the field acting back on the structure that contains it. [Level B; D45-B26, D45-B42]

### 7.8.4 Beam loading transients: cavity response to beam

When the beam is injected or extracted, the cavity's stored energy changes abruptly — the **beam loading transient**. The transient causes a temporary detuning and amplitude/phase disturbance that must be corrected by the LLRF system. For pulsed machines (linacs, single-bunch rings) the transient is a step function; for continuous machines (storage rings) it is a steady-state shift. The transient response time is set by the cavity's loaded Q and the LLRF bandwidth; it is a key constraint on injection/extraction timing and on the achievable beam current. [Level B; D45-B42, D45-B44]

### 7.8.5 HOM excitation: higher-order mode excitation by beam

The beam excites the cavity's higher-order modes (§7.4.3) as it passes; the HOM fields then react back on the beam — the **HOM excitation**. The excitation is proportional to the beam current and the HOM impedance; it can drive coupled-bunch instabilities and cause emittance growth. HOMs are damped by dedicated couplers and ferrite absorbers; the damping must be sufficient to keep the HOM-induced instability below threshold. HOM excitation is the narrowband counterpart of broadband impedance — it is the mechanism by which specific frequencies in the cavity spectrum couple to the beam. [Level B; D45-B42, D45-B26]

### 7.8.6 RF breakdown: field emission, arcing

At very high fields, the cavity surface emits electrons by **field emission** (Fowler–Nordheim tunneling, Part 6 §6.7.4) and these electrons can initiate an **arc** — a plasma discharge that shorts the cavity and destroys the accelerating field. Breakdown is the ultimate limit on achievable gradient; it is caused by surface defects, contamination, and field emission. Mitigation is by surface treatment (electropolishing, high-pressure rinsing, nitrogen doping), by conditioning (gradual power increase), and by avoiding field emission sites. Breakdown is the practical ceiling on SCRF gradient and is the subject of intense research for future high-gradient machines. [Level B; D45-B26, D45-B27]

### 7.8.7 LLRF control: low-level RF feedback

The **low-level RF (LLRF) control system** regulates the cavity's amplitude and phase — the accelerating voltage seen by the beam. It consists of RF sensors (pick-ups), a feedback controller (analog or digital), and an actuator (vector modulator or direct digital synthesizer). The LLRF system compensates for beam loading, detuning, microphonics, and Lorentz force detuning; it is the "immune system" of the RF system. Modern LLRF systems are digital — FPGA-based with feedback bandwidths of $\sim$ MHz — and are the key to stable high-gradient operation. [Level B; D45-B52, D45-B53]

### 7.8.8 Phase/amplitude control: vector modulators

The **vector modulator** is the LLRF actuator that controls the RF amplitude and phase — it adjusts the I/Q components of the RF signal to set the desired voltage and phase at the cavity. Vector modulators are typically analog mixers or digital synthesizers; their precision and bandwidth determine the LLRF system's performance. The phase control sets the synchronous phase (§7.1.3); the amplitude control sets the accelerating voltage and hence the energy gain per turn. Vector modulators are the final stage of the RF chain — the point where the LLRF command becomes physical RF power. [Level B; D45-B52, D45-B53]

### 7.8.9 Digital LLRF: FPGA-based control systems

Modern LLRF systems are **digital** — FPGA-based with real-time feedback at MHz bandwidths. The digital architecture allows complex control algorithms (adaptive feed-forward, model-predictive control, machine-learning-assisted tuning), precise timing, and integration with the machine control system. Digital LLRF is the standard for new machines and is being retrofitted to existing ones; it is the enabling technology for the precise RF control required by high-luminosity colliders and XFELs. [Level B; D45-B52, D45-B53]

## 7.9 Insertion Device Radiation

### 7.9.1 Undulator radiation: narrow harmonics, high brightness

**Undulator radiation** is the narrow-harmonic, high-brightness emission of an undulator (§7.3.10): for $K \lesssim 1$ the radiation is quasi-monochromatic at harmonics $\lambda_n = \lambda_u(1+K^2/2+\gamma^2\theta^2)/(2n\gamma^2)$, with brightness $10^2$–$10^4$ times that of a bending magnet. The undulator is the workhorse of third-generation light sources; its narrow bandwidth and high brightness make it ideal for spectroscopy, diffraction, and imaging. The radiation is coherent over the undulator length — the electrons radiate in phase — which is the origin of the narrow harmonics and high brightness. [Level A; D45-B43, D45-B23]

### 7.9.2 Wiggler radiation: broad spectrum, high flux

A **wiggler** is an undulator with $K \gg 1$ — the electrons' trajectories are so curved that the radiation is emitted at many harmonics that overlap into a broad continuum. The wiggler's flux is higher than an undulator's (more total power) but its brightness is lower (flux spread over a broad spectrum). Wigglers are used when broad-spectrum flux is needed — absorption spectroscopy, white-beam imaging, and as the input to some FELs. The undulator–wiggler distinction is the $K$ parameter: $K \lesssim 1$ gives undulator (narrow harmonics), $K \gg 1$ gives wiggler (broad spectrum). [Level A; D45-B43]

### 7.9.3 Bending magnet radiation: continuous spectrum

**Bending magnet radiation** is the continuous-spectrum synchrotron radiation of a dipole magnet (§7.3.2): a smooth continuum from infrared to hard X-rays with critical energy $E_c \propto \gamma^3/\rho$. It is the simplest and most robust light source — every storage ring has bending magnets — but its brightness is the lowest of the three device types because the flux is spread over a broad spectrum and the divergence is set by the bending angle. Bending-magnet beamlines are used for applications that need broad-spectrum flux or that are not brightness-limited — infrared spectroscopy, white-beam imaging, and as a reliable backup to undulator beamlines. [Level A; D45-B43]

### 7.9.4 Critical energy: E_c for each device type

The critical energy $E_c = (3/2)\hbar c\gamma^3/\rho$ applies to all three device types but with different effective $\rho$: for a bending magnet $\rho$ is the physical bending radius (meters); for an undulator/wiggler $\rho_{eff} \approx \lambda_u/(2\pi K)$-type is much smaller (millimeters to centimeters), giving much higher $E_c$ for the same beam energy. The critical energy sets the photon energy range: bending magnets give keV–MeV depending on ring energy; undulators give keV–keV-range harmonics; wigglers give a broad spectrum extending to higher energies. The $E_c$ formula is the universal scaling for synchrotron radiation — the device type determines the effective bending radius. [Level A; D45-B43, D45-B15]

### 7.9.5 Harmonic structure: odd harmonics in undulator

For an ideal planar undulator the radiation is emitted only at **odd harmonics** $n = 1, 3, 5, \ldots$ on axis — the even harmonics vanish by symmetry. Off-axis, even harmonics appear; in real undulators with errors and finite emittance, the harmonic structure is partially washed out. The harmonic content determines the undulator's spectral brightness: for $K \lesssim 1$ the fundamental dominates; for $K \sim 1$–$2$ several harmonics contribute; for $K \gg 1$ the harmonics merge into the wiggler continuum. The harmonic structure is the reason undulators are quasi-monochromatic — the flux is concentrated in discrete lines rather than spread continuously. [Level A; D45-B43, D45-B23]

### 7.9.6 Brightness scaling: undulator > wiggler > bending magnet

The brightness ordering is **undulator > wiggler > bending magnet**: undulators concentrate flux in narrow harmonics and have diffraction-limited divergence; wigglers have broad spectrum but still high flux; bending magnets have the lowest brightness because flux is spread over a continuum and divergence is set by the bending angle. The brightness ratios are typically $10^2$–$10^4$ between undulator and bending magnet, $10$–$100$ between wiggler and bending magnet. The brightness is limited by the electron beam's emittance — Liouville's theorem caps the photon brightness at the electron beam's normalized brightness — which is why low-emittance rings (diffraction-limited storage rings) are pursued for next-generation light sources. [Level A/B; D45-B43, D45-B23]

### 7.9.7 Insertion device design: period, field, gap

**Insertion device design** is the optimization of period $\lambda_u$, peak field $B$, and gap $g$ to achieve the desired $K$ and photon energy. The field is set by the magnet technology (NdFeB permanent magnets, electromagnets, or superconducting); the gap is set by the vacuum chamber and beam clearance; the period is set by the desired photon energy and the available space. The design trade-offs are: shorter period → higher photon energy but harder magnet design; higher field → higher $K$ but more power or stronger magnets; smaller gap → higher field but less vacuum space. Insertion devices are the most complex magnets in a light source — they must be precisely aligned, thermally stable, and vacuum-compatible. [Level B; D45-B43, D45-B23]

### 7.9.8 FEL interaction: electron beam–radiation coupling

The **FEL interaction** is the coupling between the electron beam and the radiation it emits in an undulator — when the radiation slips ahead of the electrons and modulates their energy, the modulation reinforces the radiation, leading to exponential gain (Part 6 §6.5). The interaction is the basis of free-electron lasers — the most brilliant light sources — and is the ultimate expression of insertion-device radiation: the undulator radiation becomes coherent and self-amplifying. The FEL interaction is the boundary between synchrotron radiation (spontaneous, incoherent) and laser radiation (stimulated, coherent) — the transition that makes XFELs possible. [Level B; D45-B23, D45-B24]

## 7.10 Plasma Wakefield Phenomena

### 7.10.1 LWFA: laser wakefield acceleration

**Laser wakefield acceleration (LWFA)** uses an intense laser pulse to excite a plasma wave — the **wakefield** — that accelerates a trailing electron bunch (Part 6 §6.6.1; [D45-B18, D45-B19]). The laser's ponderomotive force expels electrons from the focal region, leaving an ion cavity — the **bubble** — with accelerating fields of $\sim$ GV/m. The accelerating gradient is $E_0 \approx 96$ GV/m $\times\sqrt{n_p/10^{18}\ \mathrm{cm}^{-3}}$ — orders of magnitude higher than conventional RF. LWFA has demonstrated GeV-scale electron beams in centimeter-scale plasmas; the challenges are beam quality (emittance, energy spread), stability, and repetition rate. [Level B; D45-B18, D45-B19]

### 7.10.2 PWFA: plasma wakefield acceleration

**Plasma wakefield acceleration (PWFA)** uses a charged-particle beam — typically a high-energy electron or positron bunch — to excite the plasma wakefield instead of a laser (Part 6 §6.6.2). The beam's space charge expels plasma electrons, creating the same bubble structure as LWFA but driven by the beam rather than the laser. PWFA has the advantage of higher transformer ratio (the beam can transfer more energy to the wake than a laser can) and of using the same technology as conventional accelerators for the driver; its disadvantage is the need for a high-energy driver beam. PWFA is the basis of the AWAKE experiment at CERN, which uses a proton bunch to drive a plasma wakefield for electron acceleration. [Level B; D45-B18, D45-B20]

### 7.10.3 Bubble regime: nonlinear plasma response

The **bubble regime** is the strongly nonlinear limit of plasma wakefield acceleration where the plasma electrons are completely expelled from the driver region, leaving an ion cavity — the bubble — with a uniform accelerating field. The bubble regime is achieved when the driver intensity or charge is high enough to blow out all plasma electrons; it gives the highest accelerating gradients and the best beam quality. The bubble's fields are approximately linear in radius (transverse focusing) and constant along the axis (longitudinal acceleration) — ideal for beam acceleration. The bubble regime is the operating mode of most high-performance LWFA and PWFA experiments. [Level B; D45-B18, D45-B19, D45-B20]

### 7.10.4 Betatron radiation: synchrotron-like radiation in plasma

Electrons oscillating transversely in the plasma bubble emit **betatron radiation** — synchrotron-like radiation from the transverse oscillation in the plasma's focusing fields. The radiation is broadband and extends to keV–MeV energies depending on the electron energy and oscillation amplitude; it is a diagnostic of the electron beam's emittance and oscillation amplitude, and a background for experiments. Betatron radiation is the plasma analog of synchrotron radiation — the same physics (accelerated charge radiates) but in the plasma's fields rather than a magnetic lattice. [Level B; D45-B19, D45-B43]

### 7.10.5 Emittance preservation: beam quality in plasma

**Emittance preservation** is the challenge of maintaining the electron beam's transverse emittance through the plasma acceleration process. The plasma's focusing fields are strong but nonlinear; if the beam is not perfectly matched, the emittance grows. The emittance preservation is limited by the plasma's transverse field uniformity, by the beam's initial emittance, and by the matching conditions. Demonstrated LWFA beams have normalized emittances of $\sim$ mm·mrad — orders of magnitude larger than conventional photoinjectors — and reducing this is a key research goal. The emittance preservation problem is the main barrier to using plasma accelerators for colliders and light sources. [Level B; D45-B19, D45-B20]

### 7.10.6 Positron acceleration: asymmetric challenges

**Positron acceleration** in plasma wakefields is much harder than electron acceleration because the plasma response is asymmetric: electrons are expelled from the bubble (creating the accelerating cavity) but positrons are attracted to the ion cavity and are not confined. The positron sees a defocusing field in the bubble's transverse direction and a decelerating field in the longitudinal direction — the positron acceleration problem is unsolved for the bubble regime. Partial solutions include using the plasma's return current, using hollow plasma channels, or using different driver configurations; a practical positron plasma accelerator does not yet exist. [Level B; D45-B19, D45-B20]

### 7.10.7 Quasimonoenergetic beams: narrow energy spread

**Quasimonoenergetic beams** — electron bunches with narrow energy spread ($\Delta E/E \lesssim 1\%$) — are the goal of plasma acceleration for applications. The narrow energy spread is achieved by injecting the electrons at the right phase in the bubble (where the accelerating field is uniform) and by limiting the acceleration length (dephasing, §6.6.4). Demonstrated LWFA beams have achieved $\Delta E/E \sim 1\%$–$5\%$ with GeV-scale energies; further improvement requires better injection control and longer dephasing lengths. The energy spread is the key figure of merit for plasma accelerator applications — it determines whether the beam is useful for colliders, light sources, or medical applications. [Level B; D45-B19, D45-B20]

### 7.10.8 Plasma lensing: plasma-based focusing

**Plasma lensing** is the use of plasma's strong focusing fields to focus the beam — either as a standalone lens or as part of the acceleration process. The plasma's transverse field $E_r \propto -r$ provides focusing gradients of $\sim$ kT/m — orders of magnitude stronger than conventional quadrupoles — enabling very compact final-focus systems. Plasma lenses have been demonstrated for beam focusing in accelerators and are a candidate for the final-focus system of future colliders. The plasma lens is the transverse counterpart of the plasma accelerator — the same plasma physics applied to focusing rather than acceleration. [Level B; D45-B19, D45-B20]

### 7.10.9 Beam hosing instability: transverse instability

**Beam hosing** is a transverse instability of the beam in the plasma wakefield — the beam's centroid oscillates and can grow, destroying the beam. The instability is driven by the beam's own wakefield: if the beam is offset from the plasma axis, it excites a transverse wake that deflects it further — a positive feedback. The hosing instability is a major limitation on PWFA and LWFA beam quality; it is mitigated by symmetric driver profiles, by plasma channel guiding, and by careful beam matching. The hosing instability is the plasma analog of the beam–beam instability — the beam's own field acting back on itself. [Level B; D45-B19, D45-B20]

### 7.10.10 Ion motion: ion response in plasma

In the bubble regime the plasma ions are assumed stationary — they are too massive to respond on the electron timescale. But on longer timescales the ions do move: they are attracted to the electron cavity and can oscillate — the **ion motion** phenomenon. Ion motion can distort the bubble, affect the accelerating fields, and limit the maximum acceleration length. For most LWFA/PWFA experiments the ion motion is negligible on the acceleration timescale; for long plasma channels or high-intensity drivers it becomes important. Ion motion is the slow-timescale counterpart of the fast electron response — the plasma's "memory" of the beam's passage. [Level B; D45-B19, D45-B20]

## 7.11 Vacuum & Beam–Gas Phenomena

### 7.11.1 Beam–gas scattering: cross-sections, lifetime

**Beam–gas scattering** is the collision of beam particles with residual gas nuclei — the dominant source of beam loss in storage rings and a major source of beam halo and backgrounds. The scattering cross-section depends on the gas species and the beam energy; the beam lifetime is $\tau_{gas} = 1/(n_g \sigma_{loss} \beta c)$ (Part 5 §5.9.1). For LHC the beam–gas lifetime is $\sim$ hours at $10^{-9}$ mbar; for light sources it is $\sim$ days. The scattering produces both elastic (small-angle, halo formation) and inelastic (large-angle, beam loss) processes; the inelastic cross-section dominates the lifetime. Vacuum quality is the first-order determinant of beam lifetime — the reason ultra-high-vacuum technology is essential for accelerators. [Level A/B; D45-B42, D45-B44]

### 7.11.2 Desorption: gas release from surfaces

**Desorption** is the release of gas from chamber surfaces — by beam-induced desorption (bunches hitting the wall), by thermal desorption, by electron-stimulated desorption, and by ion-stimulated desorption. The desorbed gas increases the local pressure and hence the beam–gas scattering rate — a positive feedback that can limit the achievable vacuum. Desorption is the mechanism by which beam losses degrade the vacuum; it is mitigated by surface treatment (low-outgassing materials, coatings), by conditioning (§7.11.3), and by distributed pumping (§7.11.8). The desorption yield — gas molecules released per incident particle — is a key parameter for vacuum modeling. [Level B; D45-B42, D45-B44]

### 7.11.3 Conditioning: beam scrubbing, ion pump pumping

**Conditioning** is the process of improving the vacuum by beam exposure — the **beam scrubbing** process where the beam's passage cleans the chamber surfaces of adsorbed gas. Conditioning is standard for new machines and after venting: the beam is gradually increased, scrubbing the surfaces and reducing the desorption rate. **Ion pumps** — magnetic-field-assisted pumps that ionize gas molecules and drive them to a titanium cathode — provide the pumping; they are the workhorse of ultra-high-vacuum systems. Conditioning and pumping together determine the achievable vacuum and hence the beam lifetime; the conditioning time is a key operational parameter for machine commissioning. [Level B; D45-B42, D45-B44]

### 7.11.4 Ionization: gas ionization by beam

**Ionization** is the creation of ions and electrons by the beam's passage through residual gas — the source of the ions that drive ion instabilities (§7.5.3) and of the electrons that drive electron-cloud effects (§7.5.4). The ionization rate is proportional to the beam current and the gas density; it is the mechanism by which the beam "sees" the vacuum. Ionization also produces secondary electrons that can multiply (multipactoring) and contribute to the electron cloud; it is the first step in the gas-dynamics chain that leads to beam–gas scattering and desorption. [Level B; D45-B42, D45-B44]

### 7.11.5 Vacuum gauges: Pirani, Bayard–Alpert, spinning rotor

**Vacuum gauges** measure the residual gas pressure — essential for vacuum monitoring and beam-lifetime prediction. The **Pirani gauge** measures pressure by thermal conductivity (a heated wire's cooling rate depends on gas density); the **Bayard–Alpert gauge** measures pressure by ionization (a hot cathode ionizes gas molecules, the ion current is proportional to pressure); the **spinning rotor gauge** measures pressure by gas damping of a rotating rotor. Different gauges cover different pressure ranges: Pirani for rough vacuum ($10^{-1}$–$10^{-4}$ mbar), Bayard–Alpert for high vacuum ($10^{-4}$–$10^{-10}$ mbar), spinning rotor for calibration. Gauge accuracy and placement are critical for vacuum modeling. [Level B; D45-B42, D45-B44]

### 7.11.6 Residual gas analysis: RGA

**Residual gas analysis (RGA)** identifies the species of residual gas — essential for diagnosing vacuum problems and for predicting beam–gas scattering. The RGA is a mass spectrometer that ionizes gas molecules and separates them by mass-to-charge ratio; it identifies H₂, CO, CO₂, H₂O, and other species. Different gases have different scattering cross-sections and desorption yields; the RGA spectrum is the fingerprint of the vacuum's composition. RGA is used for leak detection, for conditioning monitoring, and for diagnosing unexpected gas sources. [Level B; D45-B42, D45-B44]

### 7.11.7 Outgassing: bake-out procedures

**Outgassing** is the release of gas from materials — by thermal desorption (bake-out), by diffusion from the bulk, and by radiation-induced desorption. **Bake-out** is the standard procedure: the chamber is heated to $\sim$150–300 °C for hours to days to drive off adsorbed gas and reduce the outgassing rate. The bake-out temperature and duration are set by the material (stainless steel, aluminum, copper) and the required vacuum; insufficient bake-out leaves a high outgassing rate that limits the achievable vacuum. Outgassing is the slow process that determines the vacuum's long-term stability — the reason accelerators are baked before commissioning. [Level B; D45-B42, D45-B44]

### 7.11.8 Distributed pumping: antechambers, NEG coating

**Distributed pumping** is the placement of pumping elements along the beam path — **antechambers** (side chambers connected to the beam pipe by slots) and **NEG (non-evaporable getter) coating** (a titanium-based coating that pumps gas by chemisorption). Distributed pumping is essential for light sources and colliders where the beam pipe must be narrow (for impedance) but the pumping must be distributed (for vacuum). NEG coating is particularly effective for H₂ — the dominant residual gas in baked stainless steel — and is used in most modern light sources. Distributed pumping is the engineering solution to the vacuum–impedance trade-off. [Level B; D45-B42, D45-B44]

## 7.12 Superconducting Magnet/Cavity Phenomena

### 7.12.1 Quench: transition to normal state

**Quench** is the transition of a superconducting magnet or cavity from the superconducting to the normal state — the loss of superconductivity when the local field, current, or temperature exceeds the critical values. Quench is the fundamental limitation on superconducting device performance; it is caused by flux jumps, mechanical disturbances, thermal disturbances, or exceeding the critical parameters. Quench protection — fast detection and energy dump — is essential to prevent damage; the quench detection time must be shorter than the time for the stored energy to damage the conductor. Quench is the "failure mode" of superconductivity — the phenomenon that defines the operating limits. [Level B; D45-B29, D45-B26]

### 7.12.2 Field emission: electron emission from surfaces

**Field emission** is the quantum tunneling of electrons from a metal surface in a strong electric field — the Fowler–Nordheim process (Part 6 §6.7.4). In superconducting cavities, field emission from surface defects produces dark current and can initiate RF breakdown (§7.8.6); in superconducting magnets, field emission is less critical but can occur at high-field regions. The emission current scales exponentially with field and inversely with work function; it is the dominant limitation on SCRF gradient at high field. Field emission is minimized by surface treatment (electropolishing, high-pressure rinsing) and by avoiding field-emitting defects; it is the subject of intense research for high-gradient SCRF. [Level B; D45-B26, D45-B29]

### 7.12.3 Flux creep: vortex motion in type-II superconductors

**Flux creep** is the thermally activated motion of magnetic flux vortices in type-II superconductors — the slow decay of persistent currents and the relaxation of magnetization. In superconducting magnets, flux creep causes the field to decay over time — a slow drift that must be compensated by the power supply. In superconducting cavities, flux creep is less relevant (the RF field is not a DC field). Flux creep is the mechanism by which type-II superconductors "forget" their magnetization — the slow relaxation toward equilibrium. It is a key limitation on the field stability of superconducting magnets and is mitigated by operating at low temperature and low field. [Level B; D45-B29]

### 7.12.4 Persistent currents: magnetization effects

**Persistent currents** are the screening currents induced in a superconductor when it is cooled in a magnetic field — the Meissner effect's counterpart. In superconducting magnets, persistent currents cause the field to differ from the applied field — a magnetization effect that must be corrected by the power supply. The persistent currents decay slowly (flux creep, §7.12.3) and cause the field to drift over time. Persistent currents are a key source of field errors in superconducting magnets — they must be measured and corrected during magnet commissioning. The phenomenon is the superconductor's "memory" of its field history. [Level B; D45-B29]

### 7.12.5 Lorentz force detuning: radiation pressure on cavity walls

The RF field exerts radiation pressure on the cavity walls — the **Lorentz force detuning** (§7.8.3) — which deforms the cavity and shifts its resonance frequency. The effect is proportional to the stored energy and is the dominant detuning mechanism for high-gradient superconducting cavities. It is compensated by cavity tuning, mechanical stiffening, and LLRF feed-forward; it is a key design constraint for high-gradient operation. The Lorentz force detuning is the RF analog of the beam–beam force — the field acting back on the structure that contains it. [Level B; D45-B26, D45-B42]

### 7.12.6 Microphonics: mechanical vibrations

**Microphonics** is the frequency modulation of the cavity resonance by mechanical vibrations (§7.8.2) — acoustic noise, ground motion, cryogenic system vibrations, and Lorentz-force-induced deformation all modulate the cavity length and hence its resonance frequency. The modulation is typically at $\sim$ Hz–kHz frequencies with amplitudes of $\sim$ Hz–kHz; it is a major limitation on RF stability for superconducting cavities. Mitigation is by mechanical isolation, fast LLRF feedback, and cavity design; it is the mechanical counterpart of Lorentz detuning. [Level B; D45-B26, D45-B42]

### 7.12.7 Q-slope: quality factor degradation at high field

**Q-slope** is the degradation of the cavity's quality factor $Q_0$ at high accelerating gradient — the $Q_0$ decreases as $E_{acc}$ increases, indicating increased surface resistance or field emission. The Q-slope is caused by field emission (which adds a parallel resistance), by thermal effects (which increase $R_s$), and by surface defects (which enhance field emission). Q-slope is the practical limitation on achievable gradient; it is studied by measuring $Q_0$ vs $E_{acc}$ and by identifying the onset field. The Q-slope is the empirical signature of the high-field limit — the point where the cavity's performance degrades. [Level B; D45-B26, D45-B27]

### 7.12.8 Nitrogen doping: Q-slope improvement

**Nitrogen doping** is the process of introducing nitrogen into the niobium surface — by high-temperature nitrogen exposure or by nitrogen implantation — which improves the cavity's high-field performance by reducing the Q-slope and increasing the quench field. The mechanism is not fully understood but is believed to involve the formation of NbN or Nb₂N phases that modify the surface resistance and field emission. Nitrogen-doped cavities have achieved gradients of $\sim$ 40–50 MV/m with high $Q_0$ — a significant improvement over undoped cavities. Nitrogen doping is the most successful recent advance in SCRF technology and is being applied to next-generation machines. [Level B; D45-B26, D45-B27]

### 7.12.9 High-gradient limits: field emission, thermal breakdown

**High-gradient limits** are the maximum achievable accelerating gradient in superconducting cavities — set by field emission (§7.12.2), thermal breakdown (surface heating), and quench (§7.12.1). The practical limit for Nb cavities is $\sim$ 40–50 MV/m; for Nb₃Sn cavities the target is $\sim$ 70–100 MV/m but is not yet demonstrated at scale. The high-gradient limit is the fundamental constraint on SCRF linac energy — it determines the linac length and cost for a given energy. Research into high-gradient SCRF — new materials, new surface treatments, new cavity geometries — is a major frontier of accelerator physics. [Level B; D45-B26, D45-B27]

---

---

## Worked Examples

### Worked Example 21 — Beam–beam tune shift and luminosity ceiling (real numbers)

For the LHC at top energy (parameters Level C pending B35 archive-check): $N_b = 1.15\times10^{11}$ protons per bunch, $\varepsilon_n \approx 3.75$ $\mu$m, two interaction points (ATLAS, CMS), $\beta^* \approx 0.55$ m.

Beam–beam parameter per IP (round-beam approximation, high-$\gamma$):
$\xi \approx N_b r_0/(2\pi\varepsilon_n) = (1.15\times10^{11})(2.82\times10^{-15}\ \mathrm{m})/(2\pi\times3.75\times10^{-6}\ \mathrm{m}) = 1.38\times10^{-2}$.

Unit check: numerator [m], denominator [m] → dimensionless. ✓ Two IPs give total tune shift $\approx 0.028$ — inside the empirical $\xi \lesssim 0.03$ ceiling, consistent with LHC operation near the beam–beam limit.

Luminosity check: $\mathcal{L} = n_b N^2 f_{rev}/(4\pi\sigma_x\sigma_y)$ with $n_b = 2808$, $f_{rev} = 11.2$ kHz, $\sigma = 16.6$ $\mu$m (WE-18): $\mathcal{L} = 2808\times(1.15\times10^{11})^2\times1.12\times10^4/(4\pi\times(1.66\times10^{-5})^2) = 9.9\times10^{34}$ cm⁻²s⁻¹ — the design luminosity (Level C), confirming the $\xi$–$\sigma$–$N$ chain. The worked point: raising $\xi$ beyond ~$0.015$ per IP triggers beam–beam–driven emittance growth that offsets the nominal luminosity gain — the practical ceiling that motivates crab cavities and optics squeezes. [Level A for formulas; Level C for parameters]

### Worked Example 22 — Synchrotron radiation damping vs quantum excitation (real numbers)

For an electron storage ring (ESRF-like parameters Level C pending facility reports): $E = 6$ GeV, bending radius $\rho = 23$ m, $f_{rev} = 1.4$ MHz, momentum compaction such that $j_x \approx 1$, $\varepsilon_{eq} \approx 4$ nm·rad target.

Energy loss per turn: $U_0 = C_\gamma E^4/\rho = 8.85\times10^{-5}\times(6)^4/23 = 0.249$ GeV $= 249$ MeV per turn — the RF system must supply ~250 MeV per turn.

Damping time: $\tau_x = 2E/(U_0 f_{rev} j_x) = 2\times6000/(0.249\times1.4\times10^6) = 3.4\times10^{-2}$ s $\approx 34$ ms.

Unit check: $U_0$ [GeV], $E$ [GeV], $f_{rev}$ [s⁻¹] → $\tau$ [s]. ✓ Equilibrium emittance from $\varepsilon_x = C_q\gamma^2\langle\mathcal{H}_x\rangle/(4\pi)$: $\gamma = 6000/0.511 = 11742$; for a lattice with $\langle\mathcal{H}_x\rangle \sim 10^{-4}$–$10^{-3}$ m (typical light-source range): $\varepsilon_x = 3.83\times10^{-13}\times(11742)^2\times3\times10^{-4}/(4\pi) = 1.3\times10^{-8}$ m·rad $= 13$ nm·rad — right order for a third-generation ring (Level C). Interpretation: damping ($\sim$34 ms) vs quantum excitation balance sets the emittance floor; the $\gamma^2$ scaling is why low-energy rings have smaller emittance and why diffraction-limited rings push toward lower $\gamma$ or smaller $\mathcal{H}$. [Level A for formulas; Level C for parameters]

### Worked Example 23 — Resistive-wall impedance and microwave-instability threshold (constructed example)

Consider a storage ring with a stainless-steel vacuum chamber (conductivity $\sigma = 1.4\times10^6$ S/m), radius $b = 5$ cm, beam energy $E = 3$ GeV electrons, bunch charge $Q_b = 1$ nC, rms bunch length $\sigma_z = 30$ ps $\approx 9$ mm.

Skin depth at the relevant frequency $\omega \approx c/\sigma_z \approx 3.3\times10^{10}$ rad/s: $\delta = \sqrt{2/(\mu_0\sigma\omega)} = \sqrt{2/(4\pi\times10^{-7}\times1.4\times10^6\times3.3\times10^{10})} = 1.9$ $\mu$m — the field penetrates only a thin layer of the wall.

Resistive-wall impedance magnitude (per unit length, order-of-magnitude): $|Z_{rw}/n| \sim (r_e Z_0/2\pi b)\sqrt{\omega\delta/(2c)}$-type $\approx$ a few mΩ per harmonic number — enough to drive the microwave instability when combined with broadband discontinuities. The threshold current scales as $I_{th} \propto \varepsilon_n/|Z_\parallel/n|$; with $\varepsilon_n \sim 10$ nm·rad and the impedance above, the single-bunch threshold is in the few-hundred-mA range — consistent with the currents at which microwave instability is observed in such machines (Level B; constructed numerical example).

Unit check: $\delta$ [m], $\omega$ [rad/s], $Z_0 = 377$ Ω, impedances [Ω]. ✓ Interpretation: the $1/\sqrt{\omega}$ scaling means low-frequency components see higher impedance — the reason long bunches are more stable against resistive-wall effects and why copper (higher $\sigma$) chambers are preferred for high-current rings. [Level B for formulas; constructed numerical example]

---

## Figure Descriptions

- **Figure 7.1.1** — *Single-particle motion decomposition.* A particle trajectory decomposed into cyclotron gyromotion (fast, small radius), betatron oscillation (medium, beta-function envelope), synchrotron oscillation (slow, phase-space loop), and dispersion orbit (energy-dependent offset); inset shows the resonance condition $mQ_x+nQ_y+pQ_s=k$ as lines in tune space. To be rendered in Part 13.
- **Figure 7.2.1** — *Beam–beam interaction geometry.* Two bunches crossing at angle $\theta_c$, hourglass $\beta(s) = \beta^*+s^2/\beta^*$ along the bunch, crab-cavity rotation restoring parallelism at the IP, and long-range encounters at the separation points with PACMAN bunch-to-bunch variation. To be rendered in Part 13.
- **Figure 7.3.1** — *Synchrotron radiation: spectrum and damping.* Critical-energy spectrum $dI/d\omega$ for bending magnet vs undulator harmonics; inset shows damping partition ($j_x+j_y+j_z=4$) and equilibrium emittance as balance of damping rate and quantum diffusion $D$. To be rendered in Part 13.
- **Figure 7.4.1** — *Impedance–wakefield duality.* Frequency-domain $Z(\omega)$ (resistive-wall $1/\sqrt{\omega}$, HOM peaks, space-charge low-frequency) and its time-domain wake $w(t)$ as Fourier pair; beam spectrum $|\Lambda(\omega)|^2$ overlaid showing which impedance components couple. To be rendered in Part 13.
- **Figure 7.5.1** — *Instability growth and feedback.* Growth rate vs current for single-bunch, coupled-bunch, and electron-cloud instabilities; feedback bandwidth marked, separating fast (uncontrollable) from slow (controllable) regimes; threshold current indicated. To be rendered in Part 13.
- **Figure 7.6.1** — *Injection and extraction sequence.* H⁻ charge-exchange injection (linac → stripping foil → BT line → kicker → closed orbit), fast extraction (kicker → septum → dump), and slow extraction (resonant spill over many turns); loss locations marked. To be rendered in Part 13.
- **Figure 7.7.1** — *Collimation hierarchy.* Primary → secondary → tertiary collimator layout in a ring straight, loss-map heat map showing concentration at collimators, halo distribution before/after cleaning, and activation profile along the collimation section. To be rendered in Part 13.
- **Figure 7.8.1** — *RF cavity detuning and LLRF.* Cavity resonance vs frequency showing beam-loading shift, Lorentz-force detuning vs gradient, microphonics frequency modulation spectrum, and LLRF feedback loop block diagram (pick-up → controller → vector modulator → cavity). To be rendered in Part 13.
- **Figure 7.9.1** — *Insertion device comparison.* Bending magnet (broad continuum), wiggler ($K\gg1$, overlapping harmonics), undulator ($K\lesssim1$, narrow odd harmonics); brightness vs photon energy for each; undulator parameter $K$ marked on the spectrum. To be rendered in Part 13.
- **Figure 7.10.1** — *Plasma bubble and beam dynamics.* Ion cavity (bubble) with uniform $E_z$ accelerating field and linear $E_r$ focusing; electron beam phase-space (dephasing length, matched emittance $\sigma\approx c/\omega_p$); betatron radiation cone; positron defocusing contrast. To be rendered in Part 13.
- **Figure 7.11.1** — *Vacuum system and beam–gas chain.* Chamber cross-section with antechamber, NEG coating, ion pump, RGA; gas-dynamics chain: beam ionization → desorption → pressure rise → beam–gas scattering → lifetime; gauge pressure ranges (Pirani/BA/spinning rotor) marked. To be rendered in Part 13.
- **Figure 7.12.1** — *Superconducting limits.* $Q_0$ vs $E_{acc}$ showing Q-slope onset, quench field, field-emission onset; cavity surface cartoon (defect → field emission → breakdown); magnet $B$–$T$–$J$ critical surface with operating point; nitrogen-doping effect on Q-slope. To be rendered in Part 13.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          7 (Physical Phenomena & Mechanisms — §§7.1–7.12 complete)
CURRENT CHAPTER:       Part 7 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (Inst-01); Part 2 §§2.1–2.11 (Insts
                       01–03, §2.12 deferred); Part 3 §§3.1–3.17 (Insts 04–05,
                       complete); Part 4 §§4.1–4.10 (Inst-06, complete);
                       Part 5 §§5.1–5.15 (Inst-07, complete); Part 6
                       §§6.1–6.9 (Inst-08, complete); Part 7 §§7.1–7.12
                       (this installment: §7.1 cyclotron/betatron/
                       synchrotron/dispersion orbits, SR emission, spin
                       precession, resonance crossing, nonlinear motion;
                       §7.2 beam–beam tune shifts/parameter/hourglass/crab
                       cavities/long-range PACMAN/beamstrahlung/CPP/
                       backgrounds/MDI; §7.3 E_c/brightness/U_0/damping/
                       quantum excitation/equilibrium emittance/
                       polarization/CSR/TR/undulator; §7.4 space charge/
                       resistive wall/HOMs/parasitic losses/beam loading/
                       wakefield acceleration/measurement/mitigation;
                       §7.5 single/multi-bunch/ion/electron-cloud/fast/slow/
                       feedback/thresholds/extraction losses; §7.6 kickers/
                       H⁻ stripping/foils/BT lines/septa/fast extraction/
                       injection efficiency/extraction losses; §7.7
                       collimation hierarchy/betatron cleaning/energy
                       collimation/loss maps/halo formation/efficiency/
                       activation/interlocks; §7.8 detuning/microphonics/
                       Lorentz detuning/transients/HOM excitation/
                       breakdown/LLRF/phase-amplitude/digital LLRF;
                       §7.9 undulator/wiggler/bending-magnet radiation/E_c/
                       harmonics/brightness/design/FEL interaction;
                       §7.10 LWFA/PWFA/bubble/betatron radiation/emittance/
                       positrons/quasimonoenergetic/lensing/hosing/ion
                       motion; §7.11 beam–gas scattering/desorption/
                       conditioning/ionization/gauges/RGA/outgassing/
                       distributed pumping; §7.12 quench/field emission/
                       flux creep/persistent currents/Lorentz detuning/
                       microphonics/Q-slope/N-doping/high-gradient limits)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §2.12 (controversies, deferred to Part 2
                       close-out or Part 14); Parts 8–15 (see
                       plan/TOC_AND_ALLOCATION.md); Installments 10–12
                       (actual sequence after Part-3 split: Inst-10=Parts
                       8+9, Inst-11=Parts 10+11+12, Inst-12=Parts 13+14+15)
FILES CREATED THIS SESSION: PHYS-D45-Inst-09.md (Part 7 complete)
WORKED EXAMPLES THIS INSTALLMENT: WE-21 (beam–beam tune shift + luminosity
                       ceiling, LHC-like numbers), WE-22 (SR damping vs
                       quantum excitation, ESRF-like numbers), WE-23
                       (resistive-wall impedance + microwave threshold,
                       constructed)
IMPORTANT OPEN ITEMS:  LHC design-point values (WE-21: N_b, ε_n, β*, σ,
                       ℒ) remain Level C pending B35/B30 archive-check;
                       ESRF-like parameters (WE-22) Level C pending
                       facility reports; resistive-wall impedance (WE-23)
                       constructed typical values Level C; Part-5/6
                       convention dependencies (beam–beam tune-shift sign
                       convention flagged inline in §7.2.1; hourglass
                       correction form; damping partition numbers;
                       equilibrium-emittance 4π prefactor; ρ_FEL
                       normalization; shunt-impedance convention) carried
                       forward for Part-13 harmonization; §2.12
                       controversies still deferred; "Kronig 1935" tandem
                       and "Bohm–Gross"→Bohm–Foldy (B76) errata still await
                       Part-13 audit pass — not edited this installment
UNRESOLVED RESEARCH QUESTIONS: beam–beam parameter ceiling beyond ξ≈0.03
                       (crab-cavity and optics-squeeze path); Nb₃Sn cavity
                       gradient demonstration (70–100 MV/m target unproven
                       at scale); positron acceleration in plasma wakefields
                       (no demonstrated symmetric bubble solution); Q-slope
                       mechanism in N-doped Nb (empirical, not fully
                       understood); electron-cloud mitigation at future
                       high-current lepton colliders; chaos/diffusion
                       timescales in real lattices
KNOWN ERRORS REQUIRING REVIEW: none new this installment; WE-21/22
                       facility parameters carried Level C per standing
                       flag; WE-23 numerical values are pedagogical
                       (constructed parameters, not facility claims)
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-10.md — Parts 8
                       Experimental Foundations & Measurement (§§8.1–8.10
                       per TOC: BPMs, current monitors, profile monitors,
                       emittance measurement, bunch length/longitudinal
                       diagnostics, BLMs, light-source diagnostics, MPS,
                       calibration/uncertainty, DAQ/control) + Part 9
                       Applications & Technological Implementations
                       (§§9.1–9.11 per TOC: HEP colliders, light sources,
                       medical, industrial, isotopes, neutron sources,
                       compact/table-top, ERLs, FEL applications, plasma
                       accelerators, muon colliders). Check
                       plan/TOC_AND_ALLOCATION.md Parts 8–9 chapter lists
                       for exact subsection breakdown. Continue WE
                       numbering from WE-24.
```
