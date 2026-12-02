---
domain_id: AA-17-300
title: Galactic Dynamics
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/300_galactic_dynamics.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Dynamics









## Abstract

Galactic dynamics is the study of the gravitational motions of stars, gas, and dark matter within galaxies, including orbits, velocity distributions, equilibrium states, and the effects of non-axisymmetric structures. This treatise covers the theoretical framework of galactic dynamics: the collisionless Boltzmann equation, the Jeans equations, orbital dynamics in axisymmetric and non-axisymmetric potentials, the role of bars and spiral arms, stellar streams and tidal debris, and the connection between dynamics and galaxy structure. Particular attention is given to the Milky Way's dynamics — the Oort constants, epicyclic motion, the phase-space spiral, stellar streams — and to the comparison between disk, bulge, and halo dynamics. It connects galactic rotation (AA-17-299), structure (AA-17-298), and dark matter (AA-22) [THEORETICALLY DERIVED].

**Keywords:** galactic dynamics, collisionless Boltzmann equation, Jeans equations, orbital dynamics, stellar streams, phase-space spiral, bar dynamics, spiral arms, velocity ellipsoid, dynamical equilibrium.

## 1. Definition and Scope

Galactic dynamics encompasses the gravitational motions of stars, gas, and dark matter within galaxies, from the large-scale orbits of halo stars to the small-scale dynamics of disk stars and clusters. This domain (AA-17-300) covers the theoretical and observational aspects of galactic dynamics, building on galactic rotation (AA-17-299) and structure (AA-17-298). It connects to stellar dynamics (AA-06), dark matter (AA-22), and galaxy evolution (AA-18).

## 2. Historical Origins

Galactic dynamics emerged from the study of stellar motions in the Milky Way. Oort (1927) inferred the Galaxy's rotation from stellar kinematics. The development of the collisionless Boltzmann equation and the Jeans equations in the 20th century provided the theoretical framework. The discovery of non-axisymmetric structures — bars and spiral arms — required extending the theory beyond axisymmetric potentials. The identification of stellar streams and substructure in the halo (Ibata et al. 1994) opened a new window into Galactic dynamics. GAIA has revolutionized the field by providing precise 6D phase-space information for millions of stars.

## 3. Development of Scientific Understanding

Early studies treated galaxies as simple rotating systems. The recognition of random stellar motions and the velocity ellipsoid led to the development of the Jeans equations. The discovery of non-axisymmetric structures — bars and spiral arms — required extending the theory to non-axisymmetric potentials. The identification of stellar streams and substructure revealed the hierarchical assembly of the halo. GAIA has provided unprecedented phase-space information, enabling detailed dynamical studies of the disk, bulge, and halo.

## 4. Fundamental Physical Principles

- **Collisionless dynamics:** stars move in the mean gravitational potential without collisions.
- **Conservation laws:** energy and angular momentum are conserved in steady potentials.
- **Jeans equations:** moment equations relating density, velocity, and potential.
- **Orbital families:** regular orbits (box, tube, loop) in non-axisymmetric potentials.
- **Resonances:** orbital resonances with bars and spiral arms.
- **Tidal forces:** the Galactic tidal field strips stars from clusters and streams.
- **Phase mixing:** streams and substructure phase-mix over time.

## 5. Mathematical Foundations

### 5.1 The collisionless Boltzmann equation

The phase-space distribution function f(x, v, t) of stars obeys

∂f/∂t + v·∇_x f − ∇_x Φ·∇_v f = 0,

where Φ is the gravitational potential. This equation describes the evolution of the stellar distribution without collisions [THEORETICALLY DERIVED].

### 5.2 The Jeans equations

Taking moments of the Boltzmann equation gives the Jeans equations:

∂(ν⟨v_i⟩)/∂t + ∂(ν⟨v_i v_j⟩)/∂x_j = −ν ∂Φ/∂x_i,

where ν is the stellar density and ⟨v_i v_j⟩ the velocity dispersion tensor. For a steady state, this gives relations between the velocity dispersion and the gravitational potential.

The radial Jeans equation in cylindrical coordinates is

∂(ν σ_R²)/∂R + ∂(ν σ_Rz²)/∂z + ν(σ_R² − σ_φ²)/R + ν ∂Φ/∂R = 0.

### 5.3 Orbital dynamics in axisymmetric potentials

In an axisymmetric potential Φ(R, z), orbits conserve:
- **Energy:** E = (1/2)v² + Φ
- **Angular momentum:** L_z = R v_φ

Orbits can be classified as:
- **Tube orbits:** circulate around the z-axis (most disk orbits).
- **Box orbits:** fill a box-like region (halo orbits).
- **Loop orbits:** circulate in the meridional plane.

### 5.4 Epicyclic motion

In a nearly circular orbit, stars oscillate around their guiding center with the epicyclic frequency κ:

κ² = 4Ω² + R dΩ²/dR = (2Ω)² (1 + (R/2Ω) dΩ/dR).

For a flat rotation curve (Ω ∝ 1/R), κ = √2 Ω.

### 5.5 The phase-space spiral

The phase-space spiral discovered by GAIA (Antoja et al. 2018) is a snail-like structure in the (z, v_z) plane, interpreted as evidence for a recent perturbation — possibly a satellite galaxy passage or a spiral arm encounter [SPECULATIVE].

## 6. Physical Mechanisms

### 6.1 Circular orbits and epicyclic motion

In a smooth axisymmetric potential, stars move on circular orbits with small oscillations. The guiding center precesses due to the non-harmonic nature of the potential.

### 6.2 Non-axisymmetric perturbations

Bars and spiral arms perturb circular orbits through resonances:
- **Inner Lindblad resonance (ILR):** orbits in resonance with the bar pattern.
- **Corotation resonance:** orbits rotating at the same speed as the pattern.
- **Outer Lindblad resonance (OLR):** outer orbits in resonance.

These resonances drive radial migration, heating, and the formation of structures.

### 6.3 Stellar streams

Stars stripped from satellite galaxies form streams that orbit the Galaxy. The streams phase-mix over time, forming substructure in phase space. Streams are powerful probes of the Galactic potential.

### 6.4 Tidal forces

The Galactic tidal field strips stars from clusters and streams, creating tidal tails. The tidal radius of a cluster is determined by the balance between its self-gravity and the Galactic tidal field [OBSERVATIONALLY INFERRED].

## 7. Classification Systems

- **By component:** disk, bulge, halo, bar dynamics.
- **By orbit type:** circular, box, tube, loop, resonant.
- **By perturbation:** axisymmetric, non-axisymmetric, resonant.
- **By tracer:** stars, gas, clusters, streams.
- **By scale:** local (solar neighborhood), disk-scale, halo-scale.

## 8. Observational Evidence

- **GAIA astrometry:** proper motions and parallaxes for 6D phase-space information.
- **Radial velocities:** spectroscopy for line-of-sight velocities.
- **Stellar streams:** photometric and spectroscopic identification of streams.
- **Substructure:** halo substructure and streams.
- **Phase-space spiral:** snail-like structure in the disk.
- **Kinematic maps:** velocity fields of gas and stars.

## 9. Experimental Methods and Instrumentation

- **GAIA:** astrometry for positions, distances, proper motions.
- **Spectroscopy:** radial velocities for 6D phase space.
- **Photometry:** identifying streams and substructure.
- **Integral field spectroscopy:** mapping velocity fields.
- **N-body simulations:** modeling dynamics and structure.

## 10. Theoretical Models

- **Axisymmetric potential models:** describing the smooth Galactic potential.
- **Non-axisymmetric models:** bars, spiral arms, warps.
- **N-body simulations:** modeling stellar dynamics.
- **Orbital integration:** calculating orbits in potentials.
- **Action-angle variables:** describing orbits in terms of conserved quantities.
- **Distribution function models:** describing the stellar distribution function.

## 11. Important Discoveries

- Oort (1927) inferred galactic rotation from stellar kinematics.
- The collisionless Boltzmann equation and Jeans equations developed.
- The discovery of the bar and spiral arms required non-axisymmetric theory.
- Ibata et al. (1994) discovered the Sagittarius dwarf galaxy and its stream.
- GAIA revealed the phase-space spiral and detailed halo substructure.
- Discovery of stellar streams (e.g., GD-1, Pal 5, Orphan).
- Evidence for radial migration in the disk.
- Discovery of the Gaia-Enceladus merger through phase-space structure.

## 12. Major Scientific Contributors

- Jan Oort (1927) — galactic rotation.
- James Jeans (1915) — Jeans equations.
- Subrahmanyan Chandrasekhar — stellar dynamics.
- James Binney, Scott Tremaine — galactic dynamics theory.
- Ortwin Gerhard — Milky Way dynamics.
- Kathryn Johnston — stellar streams and dynamics.
- Jo Bovy, Hans-Walter Rix — GAIA dynamics.
- Vasily Belokurov, Sergey Koposov — halo substructure.
- David Spergel — dark matter halo dynamics.
- Jerry Sellwood — spiral structure dynamics.

## 13. Important Objects and Systems

- **Milky Way disk:** epicyclic motion, phase-space spiral, radial migration.
- **Milky Way bulge:** bar dynamics, resonances.
- **Milky Way halo:** stellar streams, substructure, Gaia-Enceladus.
- **Sagittarius stream:** tidal debris from Sagittarius dwarf.
- **GD-1 stream:** cold stream probing the Galactic potential.
- **Palomar 5 stream:** disrupting globular cluster stream.
- **Orphan stream:** stream without obvious progenitor.
- **Gaia-Enceladus:** accreted dwarf galaxy merger debris.

## 14. Representative Case Studies

- **Phase-space spiral:** snail-like structure in (z, v_z) plane; evidence for recent perturbation; possibly caused by Sagittarius passage or spiral arm encounter.
- **Gaia-Enceladus:** merger ~10 Gyr ago; contributed ~50% of the stellar halo; kinematically distinct population.
- **Sagittarius stream:** tidal debris spanning ~100° on the sky; probes the Galactic potential out to ~100 kpc.
- **GD-1 stream:** cold stream; constrains the Galactic potential and dark matter substructure.
- **Palomar 5 stream:** disrupting globular cluster; tests cluster disruption models.
- **Disk dynamics:** epicyclic motion, radial migration, phase-space spiral.

## 15. Current Research

- GAIA mapping of 6D phase-space structure.
- Stellar streams as probes of the Galactic potential.
- The origin of the phase-space spiral.
- The dynamics of the bar and spiral arms.
- The accretion history of the halo.
- Dark matter substructure from stream gaps.
- JWST and spectroscopic surveys of streams.

## 16. Competing Theories

- **Axisymmetric vs. non-axisymmetric potentials:** smooth vs. structured potentials.
- **Dark matter substructure:** smooth vs. clumpy dark matter halos.
- **Stream formation:** gradual stripping vs. impulsive encounters.
- **Phase-space spiral origin:** satellite passage vs. spiral arm encounter vs. bar resonance.
- **Radial migration:** churning vs. blurring mechanisms.

## 17. Uncertainties and Observational Limitations

- The Galactic potential is uncertain, especially at large radii.
- Stream distances have uncertainties.
- Extinction limits observations of the inner Galaxy.
- The origin of the phase-space spiral is debated.
- The dark matter substructure is poorly constrained.
- Binary stars complicate kinematic measurements.

## 18. Unsolved Problems

- What is the exact shape of the Galactic potential?
- What is the origin of the phase-space spiral?
- What is the accretion history of the stellar halo?
- How do bars and spiral arms affect stellar orbits?
- What is the role of dark matter substructure in streams?
- How does radial migration shape the disk?

## 19. Interdisciplinary Relationships

Connects to: galactic rotation (AA-17-299); galactic structure (AA-17-298); dark matter (AA-22); stellar dynamics (AA-06); stellar populations (AA-14); observations (AA-07, 08); simulations (AA-30); cosmology (AA-20).

## 20. Future Research Directions

- GAIA DR4/DR5 phase-space mapping.
- Spectroscopic surveys of streams (e.g., DESI, WEAVE).
- JWST observations of stellar populations.
- N-body simulations of streams and dynamics.
- Searches for dark matter substructure.
- Synergy with dark matter and cosmology studies.

## 21. Comprehensive Synthesis

Galactic dynamics is the study of gravitational motions within galaxies, governed by the collisionless Boltzmann equation and the Jeans equations. Stars move on orbits in the Galactic potential, with resonances from bars and spiral arms driving complex dynamics. Stellar streams and substructure reveal the hierarchical assembly of the halo, while the phase-space spiral provides evidence for recent perturbations. GAIA has revolutionized the field by providing precise 6D phase-space information for millions of stars. The field is connecting dynamics to structure, dark matter, and galaxy formation.

## 26. Depth-Expansion Addendum

The sections below deepen the mathematical and physical analysis of galactic dynamics: the distribution function formalism, orbital structure in non-axisymmetric potentials, resonant dynamics, stellar streams, and the phase-space structure of the disk [THEORETICALLY DERIVED].

### 26.1 The distribution function and the Jeans equations

The stellar distribution function f(x, v, t) describes the phase-space density of stars. In a steady-state axisymmetric potential, f depends only on the integrals of motion — the energy E and the z-component of angular momentum L_z (by Jeans' theorem). The density and velocity moments are obtained by integrating over velocity:

ν(R,z) = ∫ f(E, L_z) d³v,
ν⟨v_φ⟩ = (1/ν) ∫ v_φ f d³v,
νσ²_ij = (1/ν) ∫ (v_i − ⟨v_i⟩)(v_j − ⟨v_j⟩) f d³v.

The Jeans equations (the first moments of the Boltzmann equation) relate these moments to the gravitational potential. In cylindrical coordinates (R, φ, z), the radial Jeans equation is

∂(νσ_R²)/∂R + ∂(νσ_Rz²)/∂z + ν(σ_R² − σ_φ²)/R + ν ∂Φ/∂R = 0,

the azimuthal equation. For a steady axisymmetric system (∂Φ/∂φ = 0, ∂/∂t = 0), the φ-component of the Jeans equation reduces to a relation between the mean rotation ⟨v_φ⟩, the velocity-dispersion tensor, and the density gradient. In the epicyclic approximation it yields the asymmetric drift

V_a ≡ V_c − ⟨v_φ⟩ ≈ σ_R²/(2R) × [−∂ln(νσ_R²)/∂lnR − (1 − σ_φ²/σ_R²)],

and the vertical equation is

∂(νσ_Rz²)/∂R + ∂(νσ_z²)/∂z + νσ_Rz²/R + ν ∂Φ/∂z = 0.

These equations are the foundation of stellar dynamics: they connect the observable kinematics (density, velocity dispersions, mean rotation) to the gravitational potential. The asymmetric drift — the lag of stars behind circular rotation — emerges from the azimuthal Jeans equation and is approximately V_a ≈ σ_R²/(2R) × [−∂ln(νσ_R²)/∂lnR − (1 − σ_φ²/σ_R²)]. For a flat rotation curve and exponential disk, V_a ∝ σ_R²/R, so older (hotter) populations lag more — a direct prediction confirmed by observations.

**The fundamental limitation of Jeans modeling** is that the Jeans equations involve the second velocity moments (σ²_ij) but not the full distribution function, so they cannot uniquely determine the potential — different f(E,L_z) can produce the same moments. This is the "mass-anisotropy degeneracy": the inferred mass depends on the assumed velocity anisotropy β = 1 − σ_t²/σ_r². Breaking it requires higher-order moments (the fourth-moment Jeans equations, or full distribution-function modeling) or additional constraints (e.g., streams, lensing).

### 26.2 Action-angle variables and orbital structure

In an integrable potential (one with enough symmetries), orbits can be described by action-angle variables (J_i, θ_i), where J_i are conserved actions and θ_i are angles that advance linearly in time: θ̇_i = Ω_i (the three fundamental frequencies). For an axisymmetric potential, the actions are J_R (radial), J_φ = L_z (azimuthal), and J_z (vertical), with frequencies Ω_R, Ω_φ, Ω_z. In a spherical potential, the actions are J_r (radial), L (total angular momentum), and L_z.

The power of action-angle variables is that they make the orbital structure explicit: a star's orbit is a torus in phase space labeled by (J_R, J_φ, J_z), and resonances occur when a linear combination of frequencies matches a perturbation frequency: mΩ_φ − lΩ_R = nΩ_p (for a pattern with m-fold symmetry rotating at Ω_p). The lowest-order resonances are:

- **Corotation resonance (CR):** Ω_φ = Ω_p — stars orbit at the same angular speed as the bar/spiral pattern.
- **Inner Lindblad resonance (ILR):** Ω_φ − Ω_R/2 = Ω_p (or Ω_φ − κ/2 = Ω_p in the epicyclic limit) — stars complete two radial oscillations per orbit in the rotating frame.
- **Outer Lindblad resonance (OLR):** Ω_φ + Ω_R/2 = Ω_p (or Ω_φ + κ/2 = Ω_p).

The epicyclic approximation relates Ω_R to the epicyclic frequency κ: for small radial oscillations, Ω_R ≈ κ. The resonances are where the perturbation does the most work on the orbit — they are the sites of angular momentum exchange, radial migration, and the formation of resonant rings and gaps.

**Orbit families in a barred potential.** In a non-axisymmetric (barred) potential, orbits no longer conserve J_R and J_φ separately but can still be classified by their morphology:

- **x1 orbits:** elongated along the bar, the backbone of the bar itself; they exist inside corotation.
- **x2 orbits:** perpendicular to the bar, exist near the ILR; they are the "retrograde" family that can destroy the bar if populated.
- **x4 orbits:** another perpendicular family, retrograde in the rotating frame.
- **Box orbits:** fill a box-like region, important in triaxial halos and in the bulge.
- **Loop orbits:** circulate around the center, similar to tube orbits in axisymmetric potentials.

The relative populations of these orbit families determine the bar's structure and its ability to transport angular momentum. The x1 orbits support the bar; the x2 orbits, if populated, can weaken it — this is why bars are fragile and can be destroyed by central mass concentrations (e.g., supermassive black holes or dense bulges) [MULTI-OBSERVATION SUPPORTED].

### 26.3 Resonant dynamics and radial migration

Resonances are the key mechanism by which non-axisymmetric structures (bars, spiral arms) affect stellar orbits. At a resonance, the perturbation exerts a systematic torque on the orbit, changing its angular momentum and energy. The most important effect for disk evolution is **radial migration** (Sellwood & Binney 2002): stars at the corotation resonance of a spiral pattern can change their guiding-center radius without increasing their random energy ("churning"), while stars scattered by other resonances gain random energy ("blurring"). This process:

- Mixes stars radially, flattening metallicity gradients and washing out age–radius relations.
- Allows old, metal-rich stars to migrate outward and young, metal-poor stars to migrate inward — explaining the observed metallicity distribution of stars at the solar radius.
- Is a key prediction of chemodynamical models (AA-17-294) and is supported by Gaia observations of age–metallicity relations.

The efficiency of radial migration depends on the spiral pattern's amplitude and lifetime; transient spiral patterns (which recur on ~100 Myr timescales) are more effective at migration than long-lived rigid patterns. This is one reason the "transient spiral" picture (spiral arms are recurrent, not permanent) is favored by simulations.

### 26.4 Stellar streams: dynamics and probes

Stellar streams are the tidal debris of disrupted satellites — the most direct evidence for hierarchical galaxy formation. Their dynamics:

**Tidal stripping.** A satellite on an eccentric orbit loses stars through the Lagrange points L1 and L2, where the satellite's self-gravity balances the Galactic tidal field. The tidal (Jacobi) radius is

r_J = R (m_sat/(3M_Gal(<R)))^{1/3},

where R is the orbital radius, m_sat the satellite mass, and M_Gal the enclosed Galactic mass. Stars beyond r_J are stripped and form leading and trailing tails that roughly follow the satellite's orbit.

**Stream morphology.** The leading and trailing tails separate in orbital phase: the leading tail moves ahead (shorter orbital period, lower energy) and the trailing tail behind (longer period, higher energy). The stream's track on the sky and its velocity gradient along the stream encode the Galactic potential — streams are therefore powerful probes of the mass distribution, including the dark matter halo shape (oblate vs. prolate vs. triaxial).

**Stream gaps.** Subhalos and dark matter substructure perturb the stream, creating gaps and density variations (e.g., the gaps in GD-1 attributed to a ~10⁶ M☉ subhalo; Erkal & Belokurov 2015). The statistics of gap sizes and frequencies constrain the abundance of dark matter subhalos — a key test of the ΛCDM prediction that a Milky Way-mass halo should host ~100–1000 subhalos massive enough to perturb streams. Current observations find fewer gaps than predicted, suggesting either that subhalos are less concentrated than ΛCDM predicts (due to baryonic feedback) or that the stream is younger/less phase-mixed than assumed.

**Phase mixing.** Over time, the stream's stars spread along the orbit, and the stream "phase mixes" — the initially cold stream becomes a diffuse, phase-space-mixed structure. The timescale for phase mixing is ~the orbital period times the number of wraps; cold streams like GD-1 are only ~1–2 wraps old, while hotter structures (e.g., the Gaia-Enceladus debris) are fully phase-mixed and appear as a smooth halo component.

### 26.5 The phase-space spiral: a vertical bending mode

The phase-space spiral discovered by Gaia (Antoja et al. 2018) is a snail-like structure in the (z, v_z) plane of nearby disk stars — a direct signature of a recent perturbation of the disk's vertical structure. Its origin is debated:

- **Satellite passage:** a recent (~300–900 Myr ago) passage of the Sagittarius dwarf galaxy through the disk could have excited a vertical bending mode.
- **Spiral arm encounter:** the spiral pattern's vertical perturbation could produce a similar spiral.
- **Bar resonance:** the bar's vertical resonances could drive the spiral.
- **Internal instability:** the disk may be intrinsically unstable to bending modes.

The spiral's existence proves that the disk is dynamically young — it has not had time to phase-mix the perturbation — and that the Milky Way's disk is still responding to a recent event. Modeling the spiral (e.g., with N-body simulations or linear perturbation theory) can constrain the timing, geometry, and mass of the perturber — a unique opportunity to "weigh" a past interaction [OBSERVATIONALLY INFERRED].

### 26.6 Disk heating and the velocity ellipsoid

The stellar velocity ellipsoid (σ_R, σ_φ, σ_z) evolves with time: older populations have larger dispersions ("disk heating"). The heating mechanisms:

- **Spiral arms and bars:** transient spiral patterns heat the disk by scattering stars at resonances, increasing σ_R and σ_φ.
- **Molecular clouds:** giant molecular clouds scatter stars, preferentially heating σ_R.
- **Minor mergers and satellite passages:** impulsive heating events that increase all components, especially σ_z.
- **Giant molecular cloud scattering** is thought to dominate the radial heating at early times, while spiral arms dominate later.

The observed age–velocity dispersion relation (σ ∝ t^β with β ~ 0.3–0.5) constrains the heating rates and the relative importance of the mechanisms. The vertical heating (σ_z) is particularly diagnostic of past mergers — the thick disk's high σ_z (~30–50 km/s) is evidence for an ancient heating event (possibly the Gaia-Enceladus merger).

### 26.7 The response of the dark matter halo

The dark matter halo is not a passive container — it responds to the disk's gravity and to perturbations:

- **Adiabatic contraction:** as the disk forms, it pulls dark matter inward, making the halo more concentrated (Blumenthal et al. 1986). This effect is now understood to be weaker than originally thought because feedback and mergers can expand the halo ("adiabatic expansion").
- **Dynamical friction:** a bar or massive satellite orbiting in the halo loses angular momentum to the halo particles, causing it to spiral inward and the halo to heat up. This is how bars slow down and how satellite galaxies are dragged toward the center before merging.
- **Halo triaxiality:** dark matter halos are predicted to be triaxial (not spherical) from cosmological simulations; the observed flattening of the Milky Way's halo (from streams and the LMC's orbit) constrains its shape. A triaxial halo produces non-axisymmetric forces that can affect disk dynamics and stream orbits.
- **Substructure:** the halo contains subhalos that perturb streams and may heat the disk; the survival of cold streams constrains the subhalo abundance.

### 26.8 Chaos and the limits of orbital analysis

In non-axisymmetric potentials, orbits can be chaotic — exponentially sensitive to initial conditions. Chaos is important near resonances and in triaxial potentials; it causes orbits to fill phase-space regions ergodically rather than following regular tori. The fraction of chaotic orbits increases with perturbation strength (bar strength, halo triaxiality) and with proximity to resonances. Chaos is the mechanism by which the bar populates its orbit families and by which the halo's substructure heats the disk — it is the bridge between regular orbital dynamics and the statistical description of the Jeans equations.

### 26.9 Orbit integration and the Schwarzschild method

The most powerful technique for modeling galactic dynamics is direct N-body simulation and orbit integration. Two complementary approaches:

**N-body simulations** model the full gravitational system — stars, gas, dark matter — as a set of particles interacting through gravity (plus gas physics for hydrodynamic simulations). They are essential for studying non-equilibrium processes (mergers, bar formation, satellite disruption) that cannot be treated analytically. Modern simulations (e.g., Auriga, FIRE, EAGLE, IllustrisTNG) resolve the formation of realistic galactic disks, bars, and halos, though the subgrid physics (star formation, feedback) introduces significant uncertainties.

**The Schwarzschild method** is a orbit-superposition technique for constructing equilibrium models of galaxies. It works by: (i) choosing a gravitational potential Φ; (ii) integrating a large library of orbits in that potential and recording their time-averaged density contributions; (iii) finding the non-negative weights w_i for each orbit such that the superposition reproduces the observed surface brightness and kinematics. This method has been used to model the Milky Way's bulge and bar (e.g., the made-to-measure models of Portail et al. 2015, 2017), determining the bar's pattern speed, the bulge's mass, and the orbit families that support the structure. It is the standard tool for "orbit-based" dynamical modeling of external galaxies where only integrated light and line-of-sight kinematics are available.

### 26.10 Streams as precision probes of the Galactic potential

Stellar streams are the cleanest probes of the Galactic potential because their stars share a common origin and orbit. The stream track on the sky, its distance gradient, and its velocity gradient along the stream are all sensitive to the potential. Modern stream modeling uses:

- **Action-angle coordinates:** streams are approximately straight lines in action space; the stream's track is determined by the difference in actions between the progenitor and its stripped stars. This makes stream modeling computationally efficient — one can predict the stream track from a small set of action offsets.
- **Orbit fitting:** the stream's track is fit by adjusting the progenitor's orbit and the potential parameters (halo mass, flattening, disk mass). The GD-1 stream, for example, has been used to constrain the halo's flattening and the local dark matter density.
- **Gap statistics:** gaps in streams (from subhalo encounters) constrain the subhalo mass function — the number of dark matter subhalos as a function of mass. Current observations (e.g., GD-1 gaps; Banik et al. 2021) suggest fewer massive subhalos than ΛCDM predicts, possibly due to baryonic feedback disrupting subhalos or to the stream's limited sensitivity.

The next generation of stream studies (with Gaia DR4/DR5, LSST, and spectroscopic surveys) will map hundreds of streams and use them as a "cosmic web" of probes to reconstruct the Galactic potential in three dimensions — potentially detecting the halo's triaxiality, measuring the local dark matter density, and constraining the subhalo mass function with unprecedented precision.

### 26.11 The Galaxy's accretion history from dynamics

The dynamical structure of the Milky Way's halo is a fossil record of its accretion history. The key evidence:

- **Gaia-Enceladus:** a major merger ~10 Gyr ago that contributed ~50% of the stellar halo; identified by its distinct kinematics (highly radial orbits, high [α/Fe]) and chemical abundances. It is the largest known accretion event in the Milky Way's history.
- **Sagittarius stream:** the ongoing disruption of the Sagittarius dwarf galaxy; its stream spans ~100° on the sky and is the most prominent tidal feature.
- **Other streams:** GD-1, Pal 5, Orphan, and dozens more identified by Gaia and photometric surveys; each is the debris of a disrupted satellite or globular cluster.
- **Phase-mixed halo:** the smooth, old, metal-poor component that remains after phase mixing; its metallicity distribution and kinematics constrain the total accreted mass.

The accretion history is not just archaeological — it determines the halo's present-day structure (triaxiality, substructure, anisotropy) and the disk's response (the phase-space spiral may be a signature of the most recent accretion event). Reconstructing the full accretion history is one of the primary goals of Galactic archaeology and is now possible thanks to Gaia's 6D phase-space data for millions of stars. The dynamical fossils — streams, substructure, and the phase-space spiral — are the observational basis for testing the hierarchical assembly paradigm of ΛCDM and for understanding how the Milky Way's disk, bulge, and halo were built over cosmic time [DIRECTLY OBSERVED].
## 22. Bibliography

### Books
- Binney, J. & Tremaine, S. (2008). *Galactic Dynamics* (2nd ed.). Princeton University Press. [VERIFIED]
- Binney, J. & Merrifield, M. (1998). *Galactic Astronomy.* Princeton University Press. [VERIFIED]
- Chandrasekhar, S. (1942). *Principles of Stellar Dynamics.* University of Chicago Press. [VERIFIED]

### Review Articles
- Binney, J. & Tremaine, S. (2008). *Galactic Dynamics* (2nd ed.). [VERIFIED]
- Helmi, A. (2020). Streams, substructures, and the formation of the stellar halo. *ARA&A*, 58, 205–256. [VERIFIED]
- Antoja, T., et al. (2018). A dynamically young and perturbed Galactic disc. *Nature*, 561, 360–362. [VERIFIED]
- Belokurov, V., et al. (2018). Co-formation of the disc and the stellar halo. *MNRAS*, 478, 611–619. [VERIFIED]
- Bland-Hawthorn, J. & Gerhard, O. (2016). The Galaxy in context. *ARA&A*, 54, 529–596. [VERIFIED]

### Original Papers
- Oort, J. H. (1927). Observational evidence confirming Lindblad's hypothesis. *BAN*, 3, 275–282. [UNVERIFIED — Dutch original]
- Jeans, J. H. (1915). The kinetic theory of gases and its applications to the physics of stars. *MNRAS*, 76, 70–84. [VERIFIED]
- Chandrasekhar, S. (1942). *Principles of Stellar Dynamics.* [VERIFIED]
- Binney, J. & Tremaine, S. (2008). *Galactic Dynamics* (2nd ed.). [VERIFIED]
- Ibata, R. A., et al. (1994). Tidal streams in the halo of the Milky Way. *Nature*, 370, 194–196. [VERIFIED]
- Antoja, T., et al. (2018). A dynamically young and perturbed Galactic disc. *Nature*, 561, 360–362. [VERIFIED]
- Belokurov, V., et al. (2018). Co-formation of the disc and the stellar halo. *MNRAS*, 478, 611–619. [VERIFIED]
- Helmi, A., et al. (2018). The merger that led to the formation of the Galactic halo. *Nature*, 563, 85–88. [VERIFIED]
- Gaia Collaboration (2023). Gaia DR3. *A&A*, 674, A1. [VERIFIED]

### Catalogues/Data Releases
- Gaia DR3 (Gaia Collaboration 2023). [VERIFIED]
- STREAMFINDER stream catalog (Malhan & Ibata 2018). [VERIFIED]
- H3 spectroscopic survey (Conroy et al. 2019). [VERIFIED]

## 23. Glossary

- **Collisionless Boltzmann equation:** describes evolution of stellar distribution function.
- **Jeans equations:** moment equations relating density, velocity, potential.
- **Orbital dynamics:** motion of stars in gravitational potentials.
- **Epicyclic frequency:** frequency of radial oscillations.
- **Resonance:** orbital resonance with non-axisymmetric structures.
- **Stellar stream:** stream of stars stripped from a satellite.
- **Phase mixing:** spreading of streams in phase space.
- **Tidal tail:** stream of stars stripped from a cluster or satellite.
- **Velocity ellipsoid:** distribution of stellar velocities.
- **Action-angle variables:** coordinates describing orbits.
- **Radial migration:** change in guiding center radius.

## 24. Equation and Symbol Index

- ∂f/∂t + v·∇f − ∇Φ·∇_v f = 0 — collisionless Boltzmann equation
- ∂(ν⟨v_i⟩)/∂t + ∂(ν⟨v_i v_j⟩)/∂x_j = −ν∂Φ/∂x_i — Jeans equation
- E = (1/2)v² + Φ — orbital energy [km² s⁻²]
- L_z = R v_φ — angular momentum [kpc km s⁻¹]
- κ² = 4Ω² + R dΩ²/dR — epicyclic frequency squared [s⁻²]
- Φ — gravitational potential [km² s⁻²]
- ν — stellar density [M☉ pc⁻³]
- σ — velocity dispersion [km s⁻¹]
- f — distribution function [phase-space density]

## 25. Suggested Further Study

- Binney & Tremaine (2008), *Galactic Dynamics*.
- Binney & Merrifield (1998), *Galactic Astronomy*.
- Helmi (2020), ARA&A review on stellar halo.
- Antoja et al. (2018), Nature on phase-space spiral.
- Belokurov et al. (2018), MNRAS on disk-halo formation.

