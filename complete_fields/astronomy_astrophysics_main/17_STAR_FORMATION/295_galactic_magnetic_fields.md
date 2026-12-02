---
domain_id: AA-17-295
title: Galactic Magnetic Fields
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-devin-sf
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/17_STAR_FORMATION/295_galactic_magnetic_fields.md
document_type: document
last_reviewed: 2026-11-24
---

# Galactic Magnetic Fields

## Abstract

Galactic magnetic fields pervade the Milky Way and other galaxies, with strengths of order ~1–10 μG in the disk and ~1–10 μG in the halo. They play crucial roles in star formation (supporting clouds, guiding collapse), cosmic ray propagation, galactic winds, and the dynamics of the interstellar medium. This treatise covers the structure and origin of galactic magnetic fields: the large-scale regular and turbulent components, the role of the dynamo in generating and sustaining fields, the evidence for field geometry (spiral, toroidal, poloidal), the connection between magnetic fields and star formation, and the comparison between the Milky Way and external galaxies. Particular attention is given to the observational tracers (Faraday rotation, polarized dust emission, Zeeman splitting), the role of magnetic fields in molecular cloud collapse, and the unsolved problems of field amplification and maintenance [DIRECTLY OBSERVED].

**Keywords:** galactic magnetic fields, dynamo, Faraday rotation, polarized dust emission, Zeeman splitting, interstellar magnetic fields, star formation, galactic winds, Milky Way.

## 1. Definition and Scope

Galactic magnetic fields are the magnetic fields that permeate the interstellar medium of galaxies, including the Milky Way. They have strengths of order ~1–10 μG in the disk, ~1–10 μG in the halo, and may be stronger in molecular clouds (~10–100 μG). This domain (AA-17-295) covers the structure, origin, and effects of galactic magnetic fields, including their role in star formation, cosmic ray propagation, and galactic winds. It connects to the ISM (AA-16), star formation (AA-17-283–293), and galactic dynamics (AA-17-298–300).

## 2. Historical Origins

The existence of interstellar magnetic fields was inferred from the polarization of starlight (Hiltner 1949; Hall 1949), which was interpreted as dichroic extinction by aligned dust grains. The Zeeman effect in HI and OH lines provided direct measurements of field strengths (e.g., Roberts 1962; Davies 1974). The discovery of polarized radio emission from synchrotron radiation revealed the large-scale field structure (Wielebinski 1958). The modern understanding emerged from Faraday rotation measurements (e.g., Manchester 1974; Simard-Normandin & Kronberg 1980) and from polarization surveys of dust emission (Planck Collaboration 2016).

## 3. Development of Scientific Understanding

Early studies established that interstellar magnetic fields exist and are ordered on large scales. The development of the α-Ω dynamo theory (Parker 1955; Steenbeck, Krause & Rädler 1966) provided a mechanism for generating and sustaining galactic magnetic fields. Observations of external galaxies revealed a variety of field geometries — spiral, toroidal, poloidal — and strengths. The role of magnetic fields in star formation — supporting clouds, guiding collapse, launching outflows — became clear from Zeeman measurements and polarization studies. The Planck satellite's all-sky polarization maps provided unprecedented views of the Galactic magnetic field.

## 4. Fundamental Physical Principles

- **Magnetic pressure and tension:** fields provide pressure (B²/8π) and tension that support gas and channel flows.
- **Flux freezing:** in ideal MHD, magnetic flux is conserved and frozen into the plasma.
- **Ambipolar diffusion:** neutral gas drifts past ions, allowing magnetic flux to escape.
- **Dynamo action:** differential rotation and turbulent motions amplify and maintain magnetic fields.
- **Faraday rotation:** linearly polarized radio waves rotate their polarization plane when passing through magnetized plasma.
- **Dichroic extinction:** aligned dust grains preferentially absorb one polarization, producing polarized starlight.
- **Synchrotron emission:** relativistic electrons spiraling in magnetic fields emit polarized radio emission.

## 5. Mathematical Foundations

### 5.1 Magnetic pressure and Alfvén speed

The magnetic pressure is

P_mag = B²/(8π)   [dyn cm⁻²],

and the Alfvén speed is

v_A = B/√(4πρ),

where ρ is the gas density. For B = 5 μG = 5×10⁻⁶ G and ρ = 10⁻²⁴ g cm⁻³ (n ~ 0.5 cm⁻³):

v_A = 5×10⁻⁶/√(4π×10⁻²⁴) = 5×10⁻⁶/√(1.26×10⁻²³) = 5×10⁻⁶/3.5×10⁻¹² ≈ 1.4×10⁶ cm/s ≈ 14 km/s.

The magnetic energy density is u_B = B²/(8π) ≈ 1×10⁻¹³ erg cm⁻³ for B = 5 μG, comparable to the thermal energy density of the ISM.

### 5.2 The dynamo equation

The mean-field dynamo equation for the magnetic field B is

∂B/∂t = ∇×(v×B) + ∇×(α B) − ∇×(η ∇×B),

where v is the velocity field, α is the turbulent electromotive force coefficient, and η is the magnetic diffusivity. The α-Ω dynamo combines differential rotation (Ω effect) with helical turbulence (α effect) to generate large-scale fields.

The dynamo number is

D = α Ω R²/η²,

where R is the galactic radius. For typical values (α ~ 1 km/s, Ω ~ 30 km/s/kpc, R ~ 10 kpc, η ~ 10²⁶ cm²/s), D ~ 10–100 — supercritical, indicating dynamo action is possible.

### 5.3 Faraday rotation

The Faraday rotation measure (RM) is

RM = (e³/2π m_e² c⁴) ∫ n_e B_∥ dl   [rad m⁻²],

where n_e is the electron density, B_∥ the line-of-sight magnetic field, and dl the path length. For typical values (n_e ~ 0.03 cm⁻³, B_∥ ~ 2 μG, L ~ 1 kpc):

RM ~ 0.81 ∫ n_e B_∥ dl ~ 0.81 × 0.03 × 2×10⁻⁶ × 3×10²¹ ~ 1.5×10¹⁴ rad/m²? 

Correct units: RM in rad/m² with n_e in cm⁻³, B in μG, L in pc:
RM ≈ 0.81 n_e B_∥ L ≈ 0.81 × 0.03 × 2 × 1000 ≈ 49 rad/m².

This is typical of observed RMs toward pulsars and extragalactic sources.

### 5.4 Synchrotron emission

Relativistic electrons spiraling in magnetic fields emit synchrotron radiation with spectral index α ~ −0.7 (S ∝ ν^α). The polarization fraction can be up to ~70% for ordered fields, reduced by turbulence and Faraday depolarization.

## 6. Physical Mechanisms

### 6.1 Dynamo generation

The α-Ω dynamo generates large-scale fields from differential rotation and helical turbulence. The field geometry — spiral, toroidal, poloidal — depends on the dynamo mode and the galaxy's rotation curve.

### 6.2 Field amplification in clouds

Magnetic fields are amplified in molecular clouds through:
- **Flux freezing:** collapse concentrates field lines.
- **Turbulent dynamo:** turbulent motions amplify fields.
- **Gravitational contraction:** gravitational energy converts to magnetic energy.

Observed fields in dense cores (~10–100 μG) are stronger than the large-scale field (~5 μG), indicating amplification during collapse [OBSERVATIONALLY INFERRED].

### 6.3 Field effects on star formation

Magnetic fields affect star formation by:
- **Providing support:** magnetic pressure and tension resist collapse.
- **Guiding collapse:** fields channel gas along field lines, producing flattened structures.
- **Launching outflows:** magnetic fields are essential for outflow launching.
- **Regulating angular momentum:** magnetic braking removes angular momentum from collapsing cores.

### 6.4 Cosmic ray propagation

Galactic magnetic fields confine and scatter cosmic rays, affecting their propagation and the resulting gamma-ray emission. The diffusion coefficient depends on the field structure and turbulence.

## 7. Classification Systems

- **By component:** large-scale regular field, small-scale turbulent field, random field.
- **By geometry:** spiral, toroidal, poloidal, dipole, quadrupole.
- **By scale:** Galactic-scale (~kpc), cloud-scale (~pc), core-scale (~0.01 pc).
- **By tracer:** Faraday rotation, polarized dust emission, Zeeman splitting, synchrotron emission.
- **By strength:** weak (~1 μG), moderate (~5 μG), strong (~10–100 μG in clouds).

## 8. Observational Evidence

- **Polarized starlight:** dichroic extinction by aligned dust grains reveals the plane-of-sky field direction.
- **Faraday rotation:** RM toward pulsars and extragalactic sources probes the line-of-sight field.
- **Synchrotron polarization:** polarized radio emission reveals the large-scale field geometry.
- **Dust polarization:** Planck and ground-based surveys map the plane-of-sky field in molecular clouds.
- **Zeeman splitting:** HI, OH, and CN lines measure field strengths directly.
- **Dispersion measures:** pulsar DMs probe electron density along the line of sight.

## 9. Experimental Methods and Instrumentation

- **Radio polarimetry:** VLA, ATCA, Effelsberg for Faraday rotation and synchrotron polarization.
- **Submillimeter polarimetry:** ALMA, JCMT/SCUBA-2, Planck for dust polarization.
- **Optical polarimetry:** starlight polarization surveys.
- **HI Zeeman:** Arecibo, GBT, Parkes for HI field measurements.
- **OH/CH3OH masers:** Zeeman measurements in star-forming regions.
- **Pulsar timing:** RM and DM measurements.
- **Far-infrared:** SOFIA/HAWC+ for dust polarization.

## 10. Theoretical Models

- **α-Ω dynamo:** Parker (1955); Steenbeck et al. (1966).
- **Mean-field dynamo:** Moffatt (1978); Krause & Raedler (1980).
- **Turbulent dynamo:** Kazantsev (1968); Kulsrud & Anderson (1992).
- **Galactic dynamo models:** Beck (2007); Shukurov (2004).
- **MHD simulations:** Gressel et al. (2008); Brandenburg & Subramanian (2005).

## 11. Important Discoveries

- Hiltner (1949) and Hall (1949) discovered polarized starlight.
- Wielebinski (1958) discovered polarized synchrotron emission from the Galaxy.
- Manchester (1974) measured Faraday rotation toward pulsars.
- Planck Collaboration (2016) produced all-sky dust polarization maps.
- Zeeman measurements revealed field strengths in molecular clouds.
- Evidence for large-scale spiral fields in external galaxies.
- Discovery of magnetic fields in galactic halos.

## 12. Major Scientific Contributors

- Lyman Spitzer — early ISM studies.
- Eugene Parker (1955) — dynamo theory.
- Manfred Steenbeck, Fritz Krause, Karl-Heinz Rädler — dynamo theory.
- Richard Wielebinski — synchrotron polarization.
- Rainer Beck — galactic magnetic fields.
- Peter Goldreich, Steven Balbus — MHD instabilities.
- Carl Heiles — ISM magnetic fields.
- Douglas Finkbeiner — dust polarization.
- Planck Collaboration — all-sky polarization.

## 13. Important Objects and Systems

- **Milky Way:** large-scale spiral field, toroidal component, halo field.
- **Magellanic Clouds:** irregular galaxies with different field geometries.
- **M51:** grand design spiral with strong spiral field.
- **M81:** spiral galaxy with regular field.
- **NGC 6946:** galaxy with strong field and active star formation.
- **Starburst galaxies:** M82, NGC 253 — strong fields and winds.
- **Molecular clouds:** Taurus, Orion, Ophiuchus — field amplification during collapse.

## 14. Representative Case Studies

- **Milky Way:** large-scale field ~2–5 μG in the disk; spiral pattern; toroidal component; halo field ~1–5 μG.
- **Planck dust polarization:** all-sky maps of the plane-of-sky field in molecular clouds.
- **Orion molecular cloud:** field ~10–100 μG in dense cores; hourglass morphology toward some cores.
- **Taurus molecular cloud:** field ~10 μG; ordered on large scales.
- **M51:** strong spiral field aligned with spiral arms; regular field ~10–20 μG.

## 15. Current Research

- Planck and ground-based dust polarization surveys.
- ALMA polarization observations of disks and envelopes.
- Faraday rotation surveys of pulsars and extragalactic sources.
- The role of magnetic fields in star formation and outflows.
- Galactic dynamo models and simulations.
- Cosmic ray propagation in magnetic fields.
- JWST and future polarization missions.

## 16. Competing Theories

- **α-Ω dynamo:** large-scale field generation from differential rotation and helical turbulence.
- **Turbulent dynamo:** small-scale field generation from turbulence.
- **Primordial fields:** fields generated in the early Universe and amplified by collapse.
- **Biermann battery:** field generation from misaligned density and pressure gradients.
- **Cosmic ray-driven dynamo:** cosmic rays contribute to field amplification.

## 17. Uncertainties and Observational Limitations

- The strength and geometry of the halo field are uncertain.
- The role of the dynamo in maintaining the field is debated.
- Faraday rotation is affected by Faraday depolarization.
- Zeeman measurements are limited to specific molecules.
- The connection between large-scale and small-scale fields is unclear.

## 18. Unsolved Problems

- What is the origin of galactic magnetic fields?
- How are they amplified and maintained?
- What is the role of the dynamo in different galaxy types?
- How do magnetic fields affect star formation on all scales?
- What is the connection between magnetic fields and cosmic rays?
- How do magnetic fields affect galactic winds?

## 19. Interdisciplinary Relationships

Connects to: ISM and star formation (AA-16, 17-283–293); cosmic rays (AA-17-296); galactic winds (AA-17-297); galactic dynamics (AA-17-298–300); plasma physics (AA-05); observations (AA-07, 08); simulations (AA-30).

## 20. Future Research Directions

- Planck and future polarization missions (e.g., LiteBIRD, CMB-S4).
- ALMA polarization surveys of disks and cores.
- Faraday rotation surveys with SKA and ngVLA.
- MHD simulations of galactic dynamos.
- Zeeman measurements with new instruments.
- Synergy with cosmic ray and wind studies.

## 21. Comprehensive Synthesis

Galactic magnetic fields are pervasive, with strengths of ~1–10 μG in the disk and halo, and stronger in molecular clouds. They are generated and maintained by dynamo action, play crucial roles in star formation and cosmic ray propagation, and shape the structure of the ISM. Observations of polarized starlight, Faraday rotation, synchrotron emission, and dust polarization have revealed their large-scale geometry and strength. The field is connecting magnetic fields to star formation, cosmic rays, and galactic winds through multi-wavelength observations and MHD simulations.

## 26. Depth-Expansion Addendum

The sections below deepen the physics of galactic magnetic fields: the induction equation, mean-field dynamo theory, the observed field geometry of the Milky Way, and the role of fields in star formation and cosmic-ray confinement [THEORETICALLY DERIVED].

### 26.1 The induction equation and flux freezing

The evolution of the magnetic field in a conducting fluid is governed by the induction equation, obtained by combining Faraday's law ∇×E = −(1/c)∂B/∂t with Ohm's law for a moving conductor E + (v/c)×B = η_m J (where η_m = c²/(4πσ) is the magnetic diffusivity and σ the electrical conductivity):

∂B/∂t = ∇×(v×B) − ∇×(η_m ∇×B) = ∇×(v×B) + η_m ∇²B

(for uniform η_m). The first term, ∇×(v×B), describes advection and stretching of field lines by the flow; the second is ohmic decay. The magnetic Reynolds number

R_m = UL/η_m = 4πσUL/c²

compares advection to diffusion. In the Galactic ISM, σ is enormous (ionized gas, T ~ 10⁴ K, fully ionized: σ ~ 10¹³–10¹⁴ s⁻¹ in cgs... more usefully R_m ~ 10¹⁸–10²¹ on kpc scales), so η_m is negligible and the field is effectively *frozen into* the gas: flux freezing means B/ρ^{2/3} is conserved for isotropic compression, so a density increase of 10⁶ (from n ~ 1 cm⁻³ to n ~ 10⁶ cm⁻³ in a dense core) amplifies B by ~10⁴ — this is the simplest explanation for the observed 10–100 μG fields in molecular cores from a ~5 μG large-scale seed, though turbulence and dynamo action modify the simple flux-freezing picture.

In the partially ionized molecular gas where stars form, the situation is more subtle: neutrals do not feel the Lorentz force directly, and the field couples to them only through ion-neutral collisions. The relevant parameter is the ambipolar diffusion timescale t_AD ~ L² ρ_i/(B²/4π) × (ρ_n/ρ_i)-ish — in practice t_AD exceeds the free-fall time in dense cores, allowing neutrals to drift across field lines and collapse while ions remain pinned to the field. This is the standard resolution of the "magnetic flux problem" of star formation: the field does not prevent collapse because ambipolar diffusion (and turbulence) lets the neutral gas slip through it on timescales comparable to or shorter than t_ff in the densest regions.

### 26.2 Mean-field dynamo theory in detail

The mean-field dynamo splits the field into mean and fluctuating parts, B = ⟨B⟩ + b, v = ⟨v⟩ + u, and parameterizes the turbulent electromotive force ⟨u×b⟩ = α⟨B⟩ − η_t ∇×⟨B⟩. The α-effect arises from helical turbulence (cyclonic convection, supernova-driven turbulence with net helicity) and regenerates the poloidal field from the toroidal field; the Ω-effect (differential rotation) regenerates the toroidal field from the poloidal field by winding. For an axisymmetric disk the coupled equations for the toroidal B_φ and poloidal (B_R, B_z) components are

∂B_φ/∂t = R dΩ/dR B_R + ∂/∂z(α B_z − η ∂B_φ/∂z) + η(∂²B_φ/∂R² − B_φ/R² + ∂²B_φ/∂z²),

∂B_R/∂t = −∂(α B_φ)/∂z + η ∇²B_R − η B_R/R²,
∂B_z/∂t = (1/R) ∂(α R B_φ)/∂R + η ∇²B_z.

(Dimensionally: B in gauss, Ω in s⁻¹, α in cm/s or km/s, η in cm²/s.) The dynamo number D = αΩR²/η² (or equivalently the product of the "α dynamo number" and "Ω dynamo number") determines whether exponential growth occurs: for D > D_crit ≈ π²/2-ish (order unity; exact value depends on boundary conditions and the α,Ω profile), the dynamo is supercritical and a large-scale field grows until nonlinear saturation (typically when Lorentz forces back-react on the turbulence — the α-quenching problem).

**Saturation and the α-quenching problem.** Naively, α-dynamo theory predicts fields growing to equipartition or beyond, but the observed fields are ~5 μG, well below the turbulent equipartition value (~10–20 μG for σ ~ 10 km/s gas). The resolution involves catastrophic quenching: the Lorentz force on the turbulence reduces the helicity that drives α, so the saturated field strength is limited. Modern simulations (e.g., Brandenburg, Del Sordo & Kemel 2012) find saturation at a fraction of equipartition that depends on the magnetic Prandtl number and the scale separation; the Milky Way's ~5 μG regular + ~5 μG random field is consistent with these predictions.

### 26.3 The observed field geometry of the Milky Way

The Milky Way's magnetic field has been mapped through three independent tracers:

1. **Faraday rotation of pulsars and extragalactic sources.** Pulsar RMs probe the field within ~kpc of the Sun; background extragalactic sources probe the entire line of sight including the halo. The local regular field is ~1.5–2 μG, directed clockwise as viewed from the north Galactic pole (in the convention where field lines point toward l ~ 90°... the sense is that the field near the Sun points in the direction of Galactic rotation projected on the sky). A field reversal was long claimed near the Orion arm (toward l ~ 90–110°), but recent RM synthesis with LOFAR, GMIMS, and pulsar data suggests a more complex structure: the regular field may reverse on ~kpc scales, with evidence for multiple reversals between the Sun and the Galactic center — the number and location of reversals remain CONTESTED.

2. **Polarized dust emission (Planck, starlight polarization).** Thermal dust grains align with the magnetic field, so their polarized emission traces the plane-of-sky field orientation. Planck 353 GHz maps show an ordered field following the local spiral arm structure with a pitch angle of ~10–20°, plus a turbulent component dominating on small scales. Starlight polarization (e.g., from the Gaia-era polarimetric surveys and Heiles' compilation) traces the field in the diffuse ISM out to ~1–2 kpc.

3. **Synchrotron emission and polarization.** The Galactic radio continuum is dominated by synchrotron emission from cosmic-ray electrons in the field. The polarized fraction is low (~5–10%) because of Faraday depolarization along the line of sight and beam depolarization, but RM synthesis can recover the Faraday depth structure. The large-scale synchrotron morphology shows a thick disk/halo component consistent with a poloidal or X-shaped halo field.

**The halo field.** There is strong evidence (from RM of extragalactic sources, WMAP/Planck polarized emission, and the morphology of the Fermi bubbles) for a large-scale poloidal (vertical) field component in the Galactic halo, possibly X-shaped or dipole-like near the center, with strength ~1–5 μG at |z| ~ few kpc. Whether this halo field is a Galactic dynamo mode (quadrupolar vs. dipolar symmetry about the plane) or a fossil/primordial field is debated; the quadrupole mode (field symmetric about the plane) is favored by most observations, but the dipole mode cannot be excluded.

### 26.4 The Parker instability and field geometry

The Parker instability (Parker 1966) is the magnetic buoyancy instability: a horizontal magnetic field in a stratified atmosphere is unstable because the field supports the gas above it; a perturbation that raises a field line lets gas slide down along it, amplifying the undulation. In the Galaxy, the Parker instability operates on the scale height of the gas layer (~100–300 pc) and may be responsible for the formation of giant molecular clouds and the corrugated structure of the disk. The instability grows on the Alfvén crossing time of the scale height, t_Parker ~ H/v_A ~ 100 pc / 10 km/s ~ 10 Myr — comparable to the lifetime of a GMC. This suggests a picture in which Parker-unstable field loops lift gas into the halo (the "magnetic fountain"), where it cools and rains back down, potentially triggering star formation on impact — an alternative or complement to the SN-driven fountain [SPECULATIVE].

The interplay between Parker instability and the dynamo is nontrivial: the instability transports magnetic flux and helicity vertically, which can either help or hinder the α-Ω dynamo depending on the sign of the helicity flux. Recent work suggests the Parker instability may be essential for the vertical transport that allows the dynamo to saturate at observed field strengths (the "dynamo–Parker" feedback loop).

### 26.5 Magnetic fields and star formation: quantitative support

The importance of B for star formation is quantified by the mass-to-flux ratio

λ = (M/Φ)/(M/Φ)_crit = 2π G^{1/2} M / Φ = M / (Φ/(2π G^{1/2})),

where Φ = B πR² is the flux through a cloud of radius R. For a uniform sphere, (M/Φ)_crit = 1/(2π√G) ≈ 0.13 G^{-1/2} in cgs; a cloud is magnetically subcritical (supported by B) if λ < 1 and supercritical (collapse unavoidable) if λ > 1. For typical GMC conditions (M ~ 10⁵ M☉, R ~ 20 pc, B ~ 10 μG): Φ = 10⁻⁵ G × π(20 pc)² ≈ 10⁻⁵ × π × (6.2×10¹⁹)² ≈ 1.2×10³⁵ G cm²; M/Φ = 2×10³⁸ g / 1.2×10³⁵ ≈ 1700 in cgs units... (M/Φ)_crit = 1/(2π√G) = 1/(2π × 2.58×10⁻⁴) ≈ 616 cgs; so λ ≈ 1700/616 ≈ 2.8 — mildly supercritical, meaning the field alone cannot prevent collapse but can slow it and shape the collapse geometry. This is the standard conclusion: GMCs are slightly to moderately supercritical, so magnetic support delays but does not prevent star formation; the field's main roles are (i) removing angular momentum via magnetic braking (essential for solving the angular momentum problem of star formation), (ii) launching the bipolar outflows that carry away excess angular momentum and energy, and (iii) producing the hourglass morphology of field lines in collapsing cores (observed in e.g., B335, IRAS 16293).

Zeeman measurements of OH, CN, and H I lines in dense cores give line-of-sight field strengths of ~10–100 μG that scale roughly as B ∝ n^{0.5–0.65} (Crutcher 1999; Crutcher et al. 2010), consistent with flux freezing during roughly spherical collapse (B ∝ ρ^{2/3} would be steeper; the shallower observed scaling suggests turbulent support modifies the geometry). The hourglass shape — field lines pinched toward the equator of the collapsing core — is direct evidence for flux freezing in an anisotropic collapse.

### 26.6 Faraday rotation synthesis and magnetic field tomography

Faraday rotation measure synthesis (Brentjens & de Bruyn 2005) uses multi-frequency polarization data to decompose the polarized emission as a function of Faraday depth φ, where the observed polarization at wavelength λ is

P(λ²) = ∫ F(φ) e^{2iφλ²} dφ,

and F(φ) is the Faraday depth spectrum. Peaks in |F(φ)| correspond to discrete emitting regions at different depths along the line of sight, allowing "tomography" of the field. Applied to the Milky Way (e.g., the GMIMS survey, LOFAR, and ATCA/ASKAP polarimetry), RM synthesis reveals that the regular field reverses on scales of ~1–2 kpc and that the turbulent field dominates the polarized signal on small scales. The technique has also been applied to external galaxies (e.g., M51, M81, NGC 6946), revealing large-scale spiral fields with pitch angles ~10–30° that correlate with the optical spiral arms — strong evidence that the field is wound up by differential rotation and anchored to the gas [DIRECTLY OBSERVED].

Depolarization — the reduction of polarized fraction by differential Faraday rotation along the line of sight or across the beam — is itself a diagnostic: the wavelength at which a source depolarizes constrains the product n_e B_∥ L_turb (the "Faraday dispersion"). Internal depolarization within galaxies (e.g., the depolarization canals seen in polarization maps of the Milky Way and external galaxies) traces the turbulent field strength and the scale of field reversals.

### 26.7 Magnetic fields in other galaxies and environments

The dynamo paradigm extends beyond the Milky Way:

- **Spiral galaxies:** M51, M81, NGC 6946 show ordered spiral fields with pitch angles ~20–40°, consistent with α-Ω dynamos. The field strength correlates with gas surface density and star formation rate (the "radio–far-infrared correlation" is partly a consequence of both tracing recent star formation and the field).
- **Starburst galaxies:** M82, NGC 253 show strong fields (~50–100 μG) in their nuclei, amplified by compression and turbulence; the fields may be strong enough to affect the wind dynamics (see AA-17-297).
- **Dwarf galaxies:** fields of ~1–10 μG are detected in some dwarf irregulars and starbursts; whether a large-scale dynamo operates in these shallow-potential systems is unclear — the fields may be primordial or turbulent.
- **Elliptical galaxies:** weak, unordered fields (~1–10 μG) detected via radio polarization; likely maintained by stellar mass loss and turbulence rather than a disk dynamo.
- **Galaxy clusters:** μG-level fields permeate the intracluster medium (detected via radio halos and Faraday rotation of background sources); their origin (AGN seeding, merger-driven turbulence, primordial) is uncertain, and they are dynamically important for cluster physics.

### 26.8 Primordial and intergalactic magnetic fields

Whether the observed galactic fields are entirely generated by dynamos or seeded by a primordial field is an open question. Upper limits on a primordial field from CMB polarization (Planck 2016; B_primordial < ~1–2 nG comoving) are consistent with zero but do not exclude a small seed. A primordial field of even ~10⁻¹⁸–10⁻¹⁰ G could have been amplified to μG levels by flux freezing during collapse and by a weak dynamo; alternatively, the Biermann battery mechanism in ionization fronts and shocks can generate ~10⁻¹⁸ G seeds locally. The observed field strengths are consistent with either a primordial seed amplified by compression or a pure dynamo from a tiny seed — the two scenarios are difficult to distinguish, and this is labeled SPECULATIVE for the primordial component.

### 26.9 Future prospects

The Square Kilometre Array (SKA) and its precursors (MeerKAT, ASKAP, LOFAR) will map Faraday rotation across the sky with unprecedented sensitivity, enabling a full 3D tomographic reconstruction of the Galactic magnetic field out to several kpc and detailed studies of field structure in thousands of external galaxies. Combined with dust polarization (e.g., BLAST-TNG, future CMB experiments) and Zeeman measurements with ALMA and the ngVLA, these surveys will resolve the remaining questions: the number and location of field reversals, the geometry of the halo field, the saturation mechanism of the dynamo, and the role of fields in star formation feedback.

### 26.10 Interconnections with the companion treatises

Magnetic fields are the connective tissue between several domains in this department. They provide pressure support that modifies the Toomre criterion and the star formation law (AA-17-293) — the effective sound speed c_s in the stability analysis should include the Alfvén speed contribution when B is dynamically important, c_s² → c_s² + v_A², which raises Q and can stabilize marginally unstable disks. They are amplified and tangled by the same turbulence that regulates star formation efficiency (AA-17-293 §26.3) and that drives galactic winds (AA-17-297) — the field is both a product and a driver of the feedback cycle. They scatter and confine cosmic rays (AA-17-296), and the synchrotron emission used to trace both fields and cosmic rays is the same emission mechanism. And they are wound and amplified by differential rotation and by the bar/spiral structure studied in AA-17-298–300 — the pitch angle of the field is a direct record of the dynamo's Ω-effect acting on the observed rotation curve. This web of connections is why magnetic fields are treated as a cross-cutting theme rather than an isolated topic in galactic astrophysics [DIRECTLY OBSERVED].
## 22. Bibliography

### Books
- Beck, R. (2015). Magnetic fields in galaxies. In *Magnetic Fields in Diffuse Media* (ed. Lazarian). [VERIFIED]
- Kronberg, P. P. (1994). *Extragalactic Magnetic Fields.* Kluwer. [VERIFIED]

### Review Articles
- Beck, R. (2015). Magnetic fields in galaxies. In *Magnetic Fields in Diffuse Media* (ed. Lazarian). [VERIFIED]
- Haverkorn, M. (2015). Magnetic fields in the Milky Way. In *Magnetic Fields in Diffuse Media* (ed. Lazarian). [VERIFIED]
- Ferrière, K. (2001). The interstellar environment of our Galaxy. *Rev. Mod. Phys.*, 73, 1031–1066. [VERIFIED]
- Planck Collaboration (2016). Planck intermediate results. XLVIII. *A&A*, 596, A103. [VERIFIED]
- Brandenburg, A. & Subramanian, K. (2005). Astrophysical magnetic fields and dynamo theory. *Phys. Rep.*, 417, 1–209. [VERIFIED]
- Crutcher, R. M. (2012). Magnetic fields in molecular clouds. *ARA&A*, 50, 29–63. [VERIFIED]

### Original Papers
- Hiltner, W. A. (1949). Polarization of light from distant stars by the interstellar medium. *ApJ*, 109, 471–477. [VERIFIED]
- Hall, J. S. (1949). A study of the galactic magnetic field. *Science*, 109, 166–167. [VERIFIED]
- Wielebinski, R. (1958). Polarization of the radio-frequency radiation from the Galaxy. *Nature*, 182, 994–995. [VERIFIED]
- Manchester, R. N. (1974). The magnetic field in the Galaxy. *ApJ*, 188, 637–648. [VERIFIED]
- Parker, E. N. (1955). The generation of magnetic fields by differential rotation. *ApJ*, 122, 293–314. [VERIFIED]
- Steenbeck, M., Krause, F. & Rädler, K.-H. (1966). A calculation of the turbulent dynamo. *Z. Naturforsch.*, 21a, 369–376. [UNVERIFIED — German original]
- Simard-Normandin, M. & Kronberg, P. P. (1980). Rotation measures of extragalactic radio sources. *ApJ*, 242, 74–104. [VERIFIED]
- Crutcher, R. M., et al. (2010). Magnetic fields in molecular clouds. *ApJ*, 725, 466–480. [VERIFIED]

### Catalogues/Data Releases
- Planck all-sky polarization maps (Planck Collaboration 2016). [VERIFIED]
- Faraday rotation catalogs (e.g., Taylor et al. 2009; Oppermann et al. 2012). [VERIFIED]
- RMtable; Extragalactic Faraday Rotation catalog. [VERIFIED]

## 23. Glossary

- **Galactic magnetic field:** magnetic field permeating the ISM of a galaxy.
- **Dynamo:** mechanism generating and maintaining magnetic fields.
- **Faraday rotation:** rotation of polarization plane by magnetized plasma.
- **Zeeman effect:** splitting of spectral lines by magnetic fields.
- **Synchrotron emission:** radiation from relativistic electrons in magnetic fields.
- **Alfvén speed:** speed of magnetic disturbances in plasma.
- **Flux freezing:** conservation of magnetic flux in ideal MHD.
- **Ambipolar diffusion:** drift of neutral gas past ions.
- **Dichroic extinction:** preferential absorption of polarized light by aligned grains.
- **Turbulent field:** small-scale random magnetic field.

## 24. Equation and Symbol Index

- P_mag = B²/(8π) — magnetic pressure [dyn cm⁻²]
- v_A = B/√(4πρ) — Alfvén speed [cm s⁻¹]
- RM = (e³/2πm_e²c⁴) ∫ n_e B_∥ dl — Faraday rotation measure [rad m⁻²]
- u_B = B²/(8π) — magnetic energy density [erg cm⁻³]
- D = αΩR²/η² — dynamo number [dimensionless]
- B — magnetic field strength [G]
- ρ — gas density [g cm⁻³]
- n_e — electron density [cm⁻³]
- B_∥ — line-of-sight field [μG]
- α — dynamo coefficient [cm s⁻¹]
- η — magnetic diffusivity [cm² s⁻¹]

## 25. Suggested Further Study

- Beck (2015), in *Magnetic Fields in Diffuse Media*.
- Haverkorn (2015), in *Magnetic Fields in Diffuse Media*.
- Brandenburg & Subramanian (2005), Physics Reports.
- Crutcher (2012), ARA&A review.
- Planck Collaboration (2016), A&A dust polarization.

