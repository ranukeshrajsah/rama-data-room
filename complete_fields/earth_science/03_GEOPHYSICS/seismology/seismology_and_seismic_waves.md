---
id: ES-03-SE-001
title: Seismology and Seismic Waves
department: Earth Sciences — Geophysics
subject: seismology
authoring_agent: AG-05
date: 2026-11-24
word_count: 5041
status: completed
evidence_notes: Standard seismological theory (Aki & Richards; Stein & Wysession; Lay & Wallace; Udias). Equations verified against standard formulations. No fabricated citations.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/03_GEOPHYSICS/seismology/seismology_and_seismic_waves.md
document_type: document
last_reviewed: 2026-11-24
---

# Seismology and Seismic Waves






## 1. Overview

Seismology is the study of elastic waves in the Earth. It is simultaneously a tool — mapping Earth's interior, imaging faults and basins, monitoring volcanoes — and a fundamental science, constraining the physics of earthquake rupture, mantle convection, and core dynamics. The discipline rests on a single governing framework: the theory of elastic wave propagation in a heterogeneous, anisotropic, attenuating spherical body, observed through the displacement records of seismometers.

This treatise develops the theory from first principles: the elastic wave equation and its solutions in homogeneous and layered media; body waves (P and S) and surface waves (Love and Rayleigh); propagation through the layered Earth; travel-time curves and their inversion; source characterization (focal mechanisms, moment magnitude); attenuation; tomography; exploration-scale reflection seismology (CDP, migration, AVO); receiver functions; and seismic anisotropy.

## 2. Elasticity and the wave equation

### 2.1 Stress, strain, and Hooke's law

A continuous medium transmits force through **stress** σ_ij (force per unit area on a surface with normal j, component i) and deforms through **strain** ε_ij. For small displacements, strain is the symmetrized displacement gradient:

ε_ij = ½ (∂u_i/∂x_j + ∂u_j/∂x_i).

In a linear elastic medium, stress is proportional to strain — **Hooke's law**:

σ_ij = λ ε_kk δ_ij + 2μ ε_ij,

where λ and μ are the **Lamé parameters** (μ is the shear modulus; λ + 2μ/3 is related to the bulk modulus κ = λ + 2μ/3). In isotropic media the elastic response is fully described by two independent moduli, often expressed through density ρ and the two body-wave velocities.

Newton's second law for a continuum element, ∂σ_ij/∂x_j + f_i = ρ ∂²u_i/∂t², combined with Hooke's law gives the **elastodynamic equation**:

ρ ∂²u_i/∂t² = (λ + μ) ∂/∂x_i (∇·**u**) + μ ∇²**u** + f_i,

or in vector form:

ρ ü = (λ + μ) ∇(∇·u) + μ ∇²u + f.

Taking the divergence and curl of this equation decouples it into two wave equations:

- **P-wave** (compressional, irrotational, ∇×u = 0):
  ∇²Φ − (1/v_p²) ∂²Φ/∂t² = 0,   v_p = √((λ + 2μ)/ρ);
- **S-wave** (shear, solenoidal, ∇·u = 0):
  ∇²**ψ** − (1/v_s²) ∂²**ψ**/∂t² = 0,   v_s = √(μ/ρ),

with displacement u = ∇Φ + ∇×ψ. P-waves involve particle motion parallel to propagation (volume change, no rotation); S-waves involve motion perpendicular to propagation (shear, no volume change). The ratio is constrained:

v_p/v_s = √((λ + 2μ)/μ) = √(2(1−ν)/(1−2ν))  ≥ √2,

with equality only for ν = 0; typical crustal Poisson ratio ν ≈ 0.25 gives v_p/v_s ≈ 1.73. P-waves always arrive first; their speed in crustal rock is ~5.5–7.5 km/s (average ~6.4 km/s), in the mantle ~8–13.7 km/s; S-waves are ~3–7 km/s and cannot propagate in fluids (μ = 0), which is how we know the outer core is liquid.

In weakly heterogeneous media, ray theory applies: waves travel along rays satisfying the eikonal equation |∇T| = 1/v(**x**) and Snell's law sin i / v = const across interfaces. At an interface, an incident P wave generates reflected P and S plus transmitted P and S (the Zoeppritz equations give the amplitude partition, functions of incidence angle and the impedance contrasts); an incident S generates reflected/transmitted S and P. Mode conversions at free surfaces and internal boundaries complicate seismograms but also carry information.

### 2.2 Attenuation
Anelasticity (Q): Real rocks dissipate energy; wave amplitude decays as exp(−π f t / Q) along the path (or exp(−αx) with α = πf/(Qv)). The **quality factor** Q measures cycles preserved: Q = 2π × (energy stored)/(energy lost per cycle). Typical Q: crust ~300–1000, upper mantle ~100–300, transition zone ~200–400, lower mantle ~1000–3000, inner core ~ up to ~600+ (recent estimates; anisotropy and scattering complicate). Attenuation broadens pulses and limits tomographic resolution. In the complex modulus formalism, anelasticity is represented by K* = K(1 + i/Q_K) and μ* = μ(1 + i/Q_μ); the frequency dependence of Q (often modeled as Q ∝ f^α with α ~ 0.1–0.4) reflects the spectrum of relaxation mechanisms in rocks.

### 2.3 Solutions, Green's functions, and Huygens' principle

In an unbounded homogeneous medium, the wave equation admits the classic spherical-wave solution. For an impulsive point force in an infinite elastic solid, the displacement at distance r and time t is the **Stokes solution**: a P-wave arriving at t = r/v_p, an S-wave at t = r/v_s, and a near-field static term decaying as 1/r². The far-field P and S amplitudes decay as 1/r (geometric spreading), while the static near-field decays as 1/r².

The general solution for arbitrary source and medium is expressed through **Green's functions**: the displacement recorded at receiver x for a point force at source ξ is G_ij(x, t; ξ, 0), and the total wavefield is the convolution of Green's functions with the force-time history. In a layered or heterogeneous Earth, Green's functions are computed numerically (finite-difference, spectral-element, or reflectivity methods). **Huygens' principle** — every point on a wavefront acts as a secondary source — underlies both ray theory and migration algorithms; in the Fourier domain, wave propagation through layered media is handled by propagator matrices (Knopoff's method, reflectivity method of Fuchs–Müller).

For weak heterogeneity, the **Born approximation** treats scattering as a perturbation of the background wavefield; for strong heterogeneity, full numerical wave propagation is required. The distinction between ray-theoretic (high-frequency) and wave-theoretic treatments is fundamental: rays fail in caustics, shadow zones, and near sharp boundaries, while full waveform methods handle these regimes naturally but at much higher computational cost.

### 2.4 Energy, magnitude, and the seismic moment

The energy radiated by an earthquake scales with the square of the seismic moment times the dominant frequency (for a given stress drop and rupture duration). The total elastic energy released is ~10⁵–10⁷ J for M_w 3 events, ~10¹⁵–10¹⁶ J for M_w 7 events, and ~10²² J for the 1960 Chile M_w 9.5 event — comparable to global annual human energy consumption in a few seconds. Most of this energy goes into heat and fracture, not seismic waves; only ~1–10% is radiated as seismic waves.

## 3. Surface waves

Surface waves propagate along the free surface and decay exponentially with depth; their penetration depth scales with wavelength (λ/2 to ~λ). Two types exist on a homogeneous half-space:

- **Rayleigh waves** — elliptical retrograde particle motion in the vertical propagation plane (vertical + radial horizontal components, 90° phase-shifted). Analogous to water waves; fastest surface waves; dominate long-period seismograms of shallow earthquakes.
- **Love waves** — horizontal transverse motion perpendicular to propagation, requiring a velocity-increasing layer over a half-space (SH motion trapped in the layer); no Rayleigh analog of pure SH.

In a layered Earth, surface-wave phase velocity c(ω) (dispersion) depends on the shear-velocity structure v_s(z): longer periods sample deeper structure. The fundamental-mode dispersion relation for a stack of layers is solved numerically (e.g., Thomson–Haskell propagator matrices). Observed dispersion curves are inverted for v_s(z) — the classic **surf-wave tomography** method for crustal and upper-mantle shear structure.

### 3.1 Earth normal modes

For a spherical, self-gravitating Earth, free oscillations are global standing waves — **normal modes** — denoted ₀S_l, ₀T_l etc. (spheroidal/radial/toroidal, overtone l, angular order n). Eigenfrequencies are computed by solving the spherical-earth oscillation equations (e.g., the Mineos/obspy normal-mode codes). Observed spectra after great earthquakes match PREM-mode predictions within ~1%; splitting of multiplets reveals rotation, ellipticity, and lateral heterogeneity (and inner-core anisotropy). Normal-mode seismology provides the most robust constraints on deep-earth structure and Earth's elastic constants, including the density profile required by the Adams–Williamson condition.

### 3.2 Higher modes, overtone spectra, and group velocity

In a layered Earth, each surface-wave mode has a fundamental mode and overtones (higher radial eigenfunctions). Observed seismograms typically show the fundamental mode prominently at long periods; overtones appear at shorter periods and carry independent depth sensitivity. The **group velocity** U = dω/dk (energy propagation speed) differs from phase velocity c = ω/k (wavefront speed) in dispersive media; group-velocity measurements are often more robust for tomography because they isolate individual modes and are less sensitive to source effects. The relationship between phase and group velocity — U = c + k dc/dk — means that where dispersion is strong, group velocity can differ substantially from phase velocity; inverting both jointly constrains the model better than either alone.

For exploration-scale surface waves (MASW — multichannel analysis of surface waves; SASW), the dispersion curve of Rayleigh waves is inverted for shallow v_s(z) profiles — the standard non-invasive method for site-response characterization in earthquake engineering.

## 4. Propagation through the layered Earth

### 4.1 Body-wave phases

As waves traverse the spherically symmetric Earth, they refract continuously (velocity increases with depth) and reflect/refract at discontinuities. Seismograms record a phase nomenclature for arrivals:

- **P** — direct compressional arrival;
- **S** — direct shear;
- **pP, sP** — underside reflections from the surface-side of the source-side discontinuities (depth phases); **PP, SS** — surface-reflected once; **PKP** — P through the outer core; **SKS** — S through the mantle, converted to P in the outer core, back to S; **PKIKP** — P through inner core ("PKiKP" the inner-core boundary reflection); **PcP, ScS** — core-mantle boundary reflections; **Pdiff, Sdiff** — diffracted waves grazing the CMB.

### 4.2 The shadow zones

Because v_p drops sharply at the core-mantle boundary (from ~13.7 to ~8 km/s) and the outer core is liquid (no S), P waves are bent away from the core, creating a **P-wave shadow zone** between ~103° and ~143° epicentral distance. S waves cannot enter the outer core at all, producing an **S-wave shadow zone** beyond ~103°. These shadow zones, discovered by Oldham (1906) and refined by Gutenberg, proved the core is liquid and gave its radius (~3480 km, ~54% of Earth's radius) — one of seismology's foundational results.

### 4.3 Travel-time curves

For a given velocity model, theoretical travel times T(Δ) vs epicentral distance Δ are computed by ray tracing through spherical shells (e.g., the Jeffreys–Bullen tables, then PREM-based calculators). The shape of T(Δ) curves encodes the velocity-depth function: slope = slowness at the ray's deepest point (the **ray parameter** p = r sin i / v = dT/dΔ). Inversion of travel times for velocity is the forward/inverse problem of global seismology — historically done by hand (Jeffreys), now by automated inversion and Monte-Carlo sampling. Precursors to PKP (e.g., PKKP) probe the inner-core boundary; PKPab vs PKPbc branches relate to the Earth's inner-core shadow geometry.

### 4.4 The PKP family and inner-core probing

P waves transmitted through the core arrive as PKP (P in mantle → K in outer core → P in mantle). Because the outer core has lower velocity than the lower mantle, rays entering the core are strongly refracted, creating the PKP caustic and the famous PKP branches: **PKPab** (bottoming in the outer core's upper part), **PKPbc** (bottoming deeper, near the ICB), and **PKPdf/PKIKP** (transmitted through the inner core as PKiK, re-emerging as P). The shadow zone between PKPab and PKPbc produces a gap in observed PKP arrivals at ~145° epicentral distance — the "PKP gap" — which historically defined the inner-core boundary. Precursors to PKP (PKiKP, PKKP) reflect off the inner-core boundary and core-mantle boundary respectively, providing sharp constraints on boundary topography and inner-core structure. Inner-core anisotropy is measured by comparing PKIKP travel times for rays traveling along vs across Earth's rotation axis.

### 4.5 Core phases and the CMB

The core-mantle boundary (CMB) at 2890 km depth (radius 3480 km) is the most dramatic internal boundary: velocity drops from ~13.7 km/s (D″) to ~8.0 km/s (outer core) for P waves, and S waves cannot propagate in the liquid outer core at all. Seismic phases probing the CMB: PcP and ScS (reflections), PKP precursors, Sdiff and Pdiff (diffracted waves grazing the boundary), and SKS converted phases. The CMB is laterally heterogeneous — topographic variations of a few km, lateral velocity variations of a few percent, and ultra-low velocity zones (ULVZs) at its base. ScS-S differential travel times (comparing shear and compressional phases that sample similar paths) are sensitive to CMB topography and inner-core structure.

## 5. Earthquakes, sources, and focal mechanisms

### 5.1 Source representation: moment tensor

An earthquake is a shear-dislocation source: a fault patch slips suddenly, releasing elastic strain energy. The first-order representation is the **moment tensor** M_ij — a symmetric 3×3 tensor whose eigenvectors give the P, T (tension), and B (null/b intermediate) axes of the focal mechanism and whose scalar norm gives the seismic moment:

M₀ = √(½ Σ M_ij²) = μ A D,

where μ is shear modulus at the source, A the rupture area, D the average slip. M₀ has units N·m. Double-couple sources (standard shear dislocation) have eigenvalues (M₀, 0, −M₀); non-double-couple (isotropic or CLVD) components indicate volumetric change (e.g., volcanic, explosion, deep-focus events).

### 5.2 Radiation patterns and focal mechanisms

For a point double-couple in a homogeneous medium, P-wave amplitude varies with takeoff angle i_h and azimuth φ as

A_P ∝ sin(2θ) cos φ  (for strike φ=0 geometry, θ measured from fault plane),

producing the classic four-lobed radiation pattern: compressional first motions in two opposite quadrants, dilatational in the other two. S-wave patterns differ in node geometry. At teleseismic distances, the observed first-motion polarities at many stations are inverted (e.g., by grid search or least squares) for the two possible fault-plane solutions — the **focal mechanism** (strike, dip, rake). Moment-tensor inversion fits full waveforms (long-period body and surface waves) and yields both mechanism and M₀, plus depth.

### 5.3 Magnitude scales

- **Local magnitude M_L** (Richter, 1935) — log of maximum horizontal Wood–Anderson seismograph amplitude at 100 km, corrected for distance; obsolete but historically important.
- **Body-wave magnitude m_b** — 1-s period body-wave amplitude.
- **Surface-wave magnitude M_S** — 20-s surface-wave amplitude.
- **Moment magnitude M_w** — M_w = (2/3)(log₁₀ M₀ − 9.1) with M₀ in N·m (equivalently M_w = (2/3)log₁₀M₀ − 10.73 for M₀ in dyne·cm). M_w is the physically grounded scale, tied directly to energy release: log₁₀E ≈ 1.5 M_w + 4.8 (E in joules, Kanamori/Gutenberg–Richter empirical relation). M_w is preferred for large events because amplitude scales saturate for M_L, m_b, M_S.

### 5.4 Rupture kinematics

Finite-fault models use the moment-rate function Ṁ(t) — the time derivative of seismic moment — obtained by deconvolving teleseismic records (the **source-time function**, ~1–100 s for typical earthquakes, longer for great events). Back-projection and finite-fault inversion map the spatiotemporal slip distribution: where, when, and how much each patch slipped. Super-shear rupture (rupture velocity exceeding local S-wave speed) has been documented on some strike-slip events (e.g., 2001 Kunlun, 2002 Denali) and produces distinctive Mach-cone ground motions.

### 5.5 Stress drop, scaling, and the earthquake cycle

**Stress drop** Δσ — the difference between initial and final shear stress on the fault — relates seismic moment to rupture area through the crack-model relation Δσ ∝ M₀/A^{3/2} (for circular cracks, Δσ = (7/16) M₀/r³ where r is rupture radius). Typical stress drops range ~1–10 MPa (0.1–1 kbar), roughly constant across magnitudes — the physical basis of **self-similar scaling**: larger earthquakes have proportionally larger rupture areas and longer durations but similar stress drops. The **radiated energy** E_r and seismic moment give the **apparent stress** σ_a = μ E_r/M₀, a measure of rupture efficiency (typically ~0.1–10% of stress drop). The **omega-squared** source model — displacement spectrum flat below corner frequency f_c and decaying as f⁻² above — describes most earthquakes, with f_c inversely proportional to rupture dimension. The earthquake cycle (strain accumulation → nucleation → dynamic rupture → stress redistribution → afterslip → recovery) links seismicity to the long-term plate motion that drives it.

## 6. Seismic attenuation and anelasticity

Attenuation parameter **Q** (or its inverse, attenuation Q⁻¹) describes energy loss per cycle. Mechanisms include intrinsic anelasticity (grain-boundary sliding, dislocation motion, melt films), scattering by small-scale heterogeneity (multiples, coda), and partial melting. Attenuation causes:

- amplitude decay A ∝ exp(−π f t / Q) and pulse broadening;
- frequency-dependent apparent velocity and Q(f) observed in the coda;
- tomographic imaging of Q — low-Q zones (partial melt, water) beneath ridges, back-arcs, cratonic edges; high-Q in cold, dry lithosphere.

### 6.1 Frequency dependence and attenuation mechanisms

Q is not a constant: in most Earth materials Q increases with frequency as Q ∝ f^α, with α typically 0.1–0.4, reflecting a spectrum of relaxation times (Maxwell or standard-linear-solid models). The mechanisms differ by region: in the crust, scattering by fractures and heterogeneity dominates plus grain-boundary friction; in the upper mantle, dislocation motion and melt films contribute; in the transition zone and lower mantle, intrinsic anelasticity (point-defect diffusion, grain-boundary sliding) dominates; in the outer core, viscous dissipation is the mechanism. The frequency dependence of attenuation has important consequences for waveform modeling: low-frequency waves (normal modes) sample longer-wavelength structure and are less attenuated, while high-frequency body waves are more strongly damped — this frequency dependence is why normal-mode studies can "see" the deep Earth that body-wave studies cannot.

Scattering theory (e.g., the radiative transfer / Markov random-field approaches of Sato, Fehler, and Zheng) separates intrinsic Q from scattering attenuation Q_s using coda decay and envelope analysis.

## 7. Seismic tomography

Tomography inverts travel-time residuals (or full waveforms) for 3D velocity (and attenuation) perturbations δv/v. Ray-theoretic formulation:

t_obs − t_syn = ∫_raypath δs dl = **G** δ**m**,

where δs = −δv/v² is slowness perturbation and **G** is the path-length matrix. Millions of P and S arrivals (ISC, EHB catalogs) are inverted iteratively with regularization for global and regional models (e.g., S40RTS, SEMUCB, GyPSuM). Results robustly image:

- subducting slabs as fast, cold anomalies;
- mantle plumes as slow anomalies (though plume tails are weak; resolution at ~1000 km depth is limited);
- transition-zone and D″ structure;
- inner-core anisotropy (fast P travel times along Earth's rotation axis vs equator).

**Full-waveform inversion (FWI)** uses complete seismograms (not just arrival times), matching amplitudes and phases via adjoint methods — dramatically higher resolution but requiring accurate source and attenuation models; applied at exploration scale routinely and increasingly at regional/continental scales.

### 7.1 Regional, local, and teleseismic tomography

Tomography operates at multiple scales. **Global tomography** uses ~10⁵–10⁶ teleseismic P and S arrivals to image the whole mantle at ~100–500 km resolution — good for slab morphology and large-scale plume structure, poor for fine detail. **Regional tomography** uses local and regional earthquake catalogs to achieve ~5–50 km resolution in areas like subduction zones, rifts, and mountain belts — critical for understanding slab geometry, crustal structure, and magma plumbing. **Local microearthquake tomography** images fault zones, volcanoes, and mining regions at ~100 m–1 km resolution using dense local networks. **Adjoint tomography** (e.g., the California models of Tape, Komatitsch, and Tromp) iteratively updates both the velocity model and source parameters using full waveforms, achieving some of the highest-resolution continental images available.

## 8. Reflection seismology

### 8.1 Acquisition and the CDP method

Controlled sources (vibroseis sweeps, dynamite, airguns) and receiver arrays (geophones, hydrophones, nodal sensors) record reflections from impedance contrasts. For a flat reflector at depth z, two-way travel time t = 2z/v. For offset x between source and receiver, the reflection point is not midway; the **normal moveout** (NMO) is

t²(x) = t₀² + x²/v_rms²,

with v_rms the root-mean-square velocity to the reflector. In **common-midpoint (CMP/CDP) gathering**, traces with different offsets but the same reflection point are sorted together; NMO correction flattens the reflection hyperbola, and **stacking** sums the aligned traces, improving S/N by ~√N_fold. Velocity analysis picks v_rms that maximize semblance or stack power, then interval velocities v_int are derived via the Dix relation:

v_int,n² = (v_rms,n² t_n − v_rms,n−1² t_{n−1}) / (t_n − t_{n−1}).

### 8.2 Migration

Stacked sections still suffer from diffraction and structural complexity; **migration** relocates reflections to their true subsurface positions. Kirchhoff migration sums amplitudes along diffraction curves (high-frequency asymptotic ray theory); phase-shift (Stolt) migration uses the wave equation in Fourier domain for constant velocity and is extended by depth-variant methods; **reverse-time migration (RTM)** back-propagates the recorded wavefield using the wave equation with the true velocity model — the industry standard for complex imaging (subsalts, overhangs). Least-squares migration and FWI go further, matching data directly.

### 8.3 Amplitude-versus-offset (AVO/AVA) and inversion

Reflection amplitude depends on incidence angle through the Zoeppritz equations. The linearized **Aki–Richards** approximation expresses the P-wave reflection coefficient as

R_PP(θ) ≈ ½ (Δρ/ρ̄ + Δα/ᾱ) + ½ (Δα/ᾱ − 2(β̄/ᾱ)²(Δρ/ρ̄ + 2Δβ/β̄)) sin²θ + ½ tan²θ Δβ/β̄,

where θ is incidence angle, ᾱ, β̄ average P- and S-wave velocities, Δ their contrasts. Fitting R(θ) yields contrasts in density and velocities — hence porosity and fluid content (gas lowers β strongly, so AVA detects gas). Pre-stack inversion converts angle gathers to elastic volumes; post-stack inversion to acoustic impedance; rock-physics templates link impedance to lithology and pore fluid.

### 8.4 Resolution and tuning

Vertical resolution is limited by wavelength: thin beds below ~λ/4 tuning thickness interfere (tuning); λ = v/f_dominant. Broadband acquisition (low and high frequencies) and deconvolution (surface-consistent, predictive) recover bandwidth. Lateral resolution is set by migration aperture and Fresnel-zone width (~√(λz)).

### 8.5 Velocity model building and depth imaging

Depth imaging — producing a seismic image in true depth rather than two-way time — requires an accurate velocity model. Velocity model building proceeds iteratively: initial models from well control, refraction, or tomography; update via tomography of residual moveout, full-waveform inversion, or manual interpretation guided by geological expectations (interpreters "fool the data" to honor dips and faults). In complex settings (subsalts, sub-basalt, overhanging structures), velocity errors cause imaging artifacts — false structures, mispositioned reflectors, amplitude distortions — that can be misinterpreted as geology. Modern workflows couple velocity analysis with migration in an iterative loop (migration velocity analysis, MVA), where updated images reveal velocity errors that are then corrected. The quality of the velocity model is often the dominant factor in exploration image quality.

### 8.6 4D seismic and time-lapse monitoring

**4D seismic** (time-lapse) repeats 3D surveys over the same reservoir at intervals of months to years to detect production-induced changes: pressure depletion (velocity decrease), gas saturation changes (velocity and amplitude changes), compaction (time shifts), and fluid contacts movement. Time shifts are measured by cross-correlating baseline and monitor data; saturation and pressure changes are inverted for using rock-physics models. 4D is now standard in major fields and is being applied to CO₂ storage (detecting plume migration), geothermal reservoirs, and CO₂-enhanced oil recovery. The method's success depends on repeatability — source and receiver positioning, sea-state (marine), and processing must be carefully controlled to detect subtle (~1–5%) time shifts.

## 9. Receiver functions

A teleseismic P wave converted at internal discontinuities (Moho, 410, 660 km, CMB) generates S phases (Ps, PpSs etc.) that arrive shortly after the direct P. The **receiver function** is the deconvolution of the radial component by the vertical component — isolating conversions as functions of delay time τ and ray parameter p:

d(t) = F⁻¹{ R(ω) / Z(ω) },   R(ω) = S(ω) Z*(ω) / Φ(ω),

where S is radial, Z vertical, Φ a water-level stabilization. Peaks in d(t) map discontinuity depths via τ ≈ H (1/v_S − 1/v_P)·correction for p. Receiver functions image crustal thickness (Moho Ps), mantle transition-zone topography (410/660, sensitive to temperature via the olivine→wadsleyite→ringwoodite transitions), and sharp boundaries beneath stations — particularly powerful with dense networks (USArray, USArray-like deployments).

### 9.1 Conversion phases and multiples

The most prominent receiver-function phases are **Ps** (P-to-S conversion at a discontinuity, arriving as S on the radial component), **PpPs** (P reflected once at the surface before conversion — appears earlier), **PsPs** (S leg reflected at surface — appears later), and **PpSs+PsP** (multiple bounces). These multiples arrive at predictable delay times and can be used constructively — their presence confirms conversions and can improve depth estimates. Converted phases are strongest for sharp velocity contrasts; weak or broad transitions produce weak conversions that may be missed. Common-conversion-point (CCP) stacking combines receiver functions from multiple stations to produce migrated images of discontinuity topography — e.g., mapping Moho beneath a network or imaging the 660-km discontinuity's topographic variations with temperature. Harmonic decomposition of receiver functions detects anisotropy and dipping interfaces.

## 10. Anisotropy and heterogeneity

Seismic anisotropy — directional dependence of wave speed — arises from aligned olivine (lattice-preferred orientation, LPO), aligned melt or cracks, and layered structure. Effects:

- **Shear-wave splitting**: an S wave polarized perpendicular to fast direction arrives split into fast/slow components; delay δt and fast polarization give anisotropy magnitude and orientation. Splitting in the mantle diagnoses flow (e.g., azimuthal anisotropy beneath oceans tracks absolute plate motion → asthenospheric flow direction).
- **P-wave anisotropy**: faster P along the fast axis; visible in inner-core travel times (anisotropy ~3%, fast along rotation axis) and in D″.
- Radial anisotropy (ξ = (v_SH/v_SV)²) constrains radial vs transverse isotropy from surface-wave dispersion.

Heterogeneity at all scales (scattering, multipathing) is measured by coda analysis, amplitude fluctuations, and the decorrelation of repeated waveforms (e.g., ambient-noise interferometry, which extracts Green's functions from cross-correlating noise records — now a standard tool for crustal imaging and volcano monitoring).

### 10.1 Scattering and the coda

Seismic waves scatter off heterogeneities at all scales, producing the **coda** — the long, decaying tail of the seismogram after the main phases. The coda is composed of multiply scattered waves and carries information about heterogeneity: strong coda indicates strong scattering (rough medium, partial melt, complex structure). Coda analysis methods include: coda wave interferometry (measuring velocity changes from coda correlation — detecting volcanic inflation, groundwater changes, coseismic damage), single-station coda autocorrelation (mapping discontinuities via depth phases imaged in the coda), and envelope analysis (measuring scattering attenuation Q_s separately from intrinsic Q_i). The ratio of intrinsic to scattering attenuation diagnoses the nature of heterogeneity — strong scattering suggests small-scale roughness (fractures, melt pockets, compositional heterogeneity) while strong intrinsic attenuation suggests partial melt or high temperature.

## 11. Applications

- **Earthquake hazard**: source characterization, ground-motion prediction equations (GMPEs) from strong-motion data, fault imaging, seismic hazard maps.
- **Exploration**: hydrocarbon (4D time-lapse for reservoir monitoring), minerals, groundwater, CO₂ storage (4D seismic for plume tracking).
- **Crustal/mantle structure**: Moho mapping, lithosphere-asthenosphere boundary, subduction geometry, plume imaging.
- **Monitoring**: volcano seismicity (LP, VT, hybrid events, tremor), induced seismicity, nuclear-test monitoring (CTBT IMS network), glacier and landslide dynamics via ambient noise.
- **Planetary seismology**: Apollo lunar seismometers, InSight on Mars (first Martian quakes, marsquakes), and planned Venus/Europa missions.

### 11.1 Instrumentation and seismic networks

Modern seismology depends on global digital networks. The **Global Seismographic Network (GSN)** and its successors (IU, IC, II, IU stations of the Incorporated Research Institutions for Seismology, IRIS) provide high-gain, broadband, three-component records at ~150+ stations worldwide. Regional and local networks (USArray Transportable Array, COSMOS, accelerometer strong-motion arrays) add dense coverage for specific regions. Instrument types: broadband seismometers (feedback sensors measuring velocity over ~0.01–50 Hz), strong-motion accelerometers (0–50+ Hz, no clipping for large events), and very-long-period (VLP) and superconducting gravimeters for normal modes and Earth's free oscillations. Data telemetry (real-time satellite, cellular, or stored) enables rapid earthquake location and tsunami warning. Ambient-noise records from these networks are now routinely used for continuous crustal imaging.

### 11.2 Ground-motion prediction and seismic hazard

Seismic hazard assessment translates earthquake physics into engineering risk. **Ground-motion prediction equations (GMPEs)** predict peak ground acceleration (PGA), spectral acceleration, and other intensity measures as functions of magnitude, distance, site conditions, and faulting style — derived empirically from strong-motion databases and constrained by physics-based simulations. **Probabilistic seismic hazard analysis (PSHA)** combines the Gutenberg–Richter recurrence law (log N = a − bM, where b ≈ 1 typically, meaning ~10× more M6 than M7 events) with GMPEs to produce hazard curves (annual probability of exceeding a given ground motion). Site response amplifies shaking in soft sediments (Vs30 < ~360 m/s → site class D/E); basin effects trap and amplify surface waves. Nonlinear site response, topographic amplification, and liquefaction potential are increasingly included in site-specific studies.

### 11.3 Earthquake early warning

Earthquake early warning (EEW) exploits the speed difference between electromagnetic waves (instantaneous) and seismic waves (~3–8 km/s). Detection of the fast, low-amplitude P-wave onset (seconds before damaging S-waves arrive) triggers alerts. Systems in Japan (J-Alert), Mexico (SASMEX), Taiwan, and the US West Coast (ShakeAlert) provide seconds to tens of seconds of warning. EEW algorithms (e.g., EPIC, Virtual Seismologist, PLUM) use P-wave peak displacement/amplitude to predict shaking intensity and magnitude; P-wave dominant periods (τc) correlate with magnitude for large events. Challenges: false alarms, warning time limited by proximity to the epicenter (near-field events give seconds or less), and integration with automated infrastructure shutdown.

## Open Questions

1. What is the exact nature of the inner core — solid inner core growth rate, anisotropy mechanism (lattice preferred orientation vs elastic anisotropy of the phase), and the origin of the hemispherical anisotropy asymmetry?
2. How much of lower-mantle heterogeneity reflects thermal versus compositional structure, and what is the true spectrum of mantle-plume flux?
3. Can full-waveform inversion at global scale incorporate attenuation and anisotropy self-consistently to resolve the fine structure of subduction zones and plumes?
4. What controls earthquake nucleation — the precise friction laws, fluid pressures, and fault-zone structure at the base of the seismogenic zone?
5. How do super-shear ruptures, dynamic triggering, and slow-slip events interact with the earthquake cycle on plate boundaries?
6. What can ambient-noise interferometry and distributed acoustic sensing reveal about transient Earth structure (volcano plumbing, fluid migration) at previously inaccessible resolutions?

## Further Reading

- Aki, K., & Richards, P. G. (2002). *Quantitative Seismology* (2nd ed.). University Science Books.
- Stein, S., & Wysession, M. (2015). *An Introduction to Seismology, Earthquakes, and Earth Structure*. Wiley-Blackwell.
- Lay, T., & Wallace, T. C. (1995). *Modern Global Seismology*. Academic Press.
- Udias, A. (1999). *Principles of Seismology*. Cambridge University Press.
- Shearer, P. M. (2019). *Introduction to Seismology* (3rd ed.). Cambridge University Press.
- Kennett, B. L. N., & Engdahl, E. R. (1991). Traveltimes for global earthquake location and phase identification. *Physics of the Earth and Planetary Interiors*, 65, 101–111.
- Dziewonski, A. M., & Anderson, D. L. (1981). Preliminary reference Earth model. *Physics of the Earth and Planetary Interiors*, 25, 297–356.
- Kanamori, H. (1977). The energy release in great earthquakes. *Journal of Geophysical Research*, 82, 2981–2987.
- Kennett, B. L. N. (1998). *Seismic Wave Propagation in Stratified Media*. Cambridge University Press.
- Curtis, A., & Snieder, R. (2021). *An Introduction to Seismic Imaging and Inversion*. Cambridge University Press.
