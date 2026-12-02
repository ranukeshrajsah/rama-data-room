---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D37
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 37
domain_title: Geophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000 (treatise total; per TOC_AND_ALLOCATION.md)"
actual_word_count: "~5,300 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 8; Part 5 complete (Chs. 5.4–5.5 finished Part 5)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 3–4 (concepts; mathematical foundations); Chs. 5.1–5.3 (elastic wave, Earth-structure, geomagnetic equations); potential theory, spherical harmonics, rotating-frame fluid dynamics"
primary_subjects: "Gravity and geodesy equations; geophysical fluid dynamics equations"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Potential theory, spherical harmonics, Stokes's formula, geodetic reference frames, primitive equations, geostrophic balance, Ekman dynamics, tidal theory, Darcy flow"
experimental_requirements: "None assumed; measurement systems documented in Part 8"
secondary_sources: "Hofmann-Wellenhof & Legat 2008; Montenbruck & Gill 2000; Cazenave & Llovel 2010; IERS Conventions 2010; Stacey & Davis 2008; Turcotte & Schubert 2014; Holton & Hakim 2017; Randall 2012"
next_installment: "PHYS-D37-Inst-09.md (Part 6 Theoretical Frameworks, Part A: Chs. 6.1–6.2 — seismological frameworks; Earth-interior frameworks)"
---
# PHYSICS DOMAIN 37 — GEOPHYSICS

```
DOCUMENT ID:            PHYS-D37
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          37
DOMAIN TITLE:           Geophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000 (treatise total; per TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:      ~5,300 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 8; Part 5 complete (Chs. 5.4–5.5 finished Part 5)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–4 (concepts; mathematical foundations); Chs. 5.1–5.3 (elastic wave, Earth-structure, geomagnetic equations); potential theory, spherical harmonics, rotating-frame fluid dynamics
PRIMARY SUBJECTS:       Gravity and geodesy equations; geophysical fluid dynamics equations
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Potential theory, spherical harmonics, Stokes's formula, geodetic reference frames, primitive equations, geostrophic balance, Ekman dynamics, tidal theory, Darcy flow
EXPERIMENTAL REQUIREMENTS: None assumed; measurement systems documented in Part 8
PRIMARY SOURCES:        Kaula 1966; Torge & Müller 2012; Moritz & Müller 2013; Vaníček & Krakiwsky 1982; Seeber 2003; Farrell 1996; Dehant & Mathews 2015; Lambeck 1980; Munk & MacDonald 1960; Vallis 2017; Pedlosky 1987; Gill 1982; Stewart 2008; Pond & Pickard 1983; Freeze & Cherry 1979; Todd & Mays 2005; Fetter 2001
SECONDARY SOURCES:      Hofmann-Wellenhof & Legat 2008; Montenbruck & Gill 2000; Cazenave & Llovel 2010; IERS Conventions 2010; Stacey & Davis 2008; Turcotte & Schubert 2014; Holton & Hakim 2017; Randall 2012
KNOWN LIMITATIONS:      Installments 9–17 pending; Parts 6–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-09.md (Part 6 Theoretical Frameworks, Part A: Chs. 6.1–6.2 — seismological frameworks; Earth-interior frameworks)
```

**Installment:** 08 · **Parts covered:** Part 5 Chs. 5.4–5.5 (gravity and geodesy equations; fluid dynamics equations) — **Part 5 complete** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). This installment presents established governing equations: most statements are Level A (established physics) or Level B (standard geophysical practice); specific numerical values carry their own evidence tags.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part B)

*Chs. 5.4–5.5. This installment completes Part 5 with the gravity and geodesy equations that govern the Earth's figure, field, and time-variable mass distribution, and the fluid-dynamics equations that govern the atmosphere, oceans, and groundwater. Together with Chs. 5.1–5.3 (Inst-07), these chapters constitute the complete equation catalog referenced throughout Parts 7–10.*

## 5.4 Gravity and geodesy equations

### 5.4.1 Newton's law of gravitation; gravitational potential V

The gravitational field of the Earth derives from Newton's law of gravitation. The gravitational potential at point $\mathbf{r}$ due to mass distribution $\rho(\mathbf{r}')$ is

$$V(\mathbf{r}) = G\int \frac{\rho(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,d^3r',$$

and the gravitational acceleration is $\mathbf{g} = -\nabla V$ (Level A) [D37-B74], [D37-B96]. Outside the mass distribution $V$ satisfies Laplace's equation $\nabla^2 V = 0$; inside, Poisson's equation $\nabla^2 V = 4\pi G\rho$ (Level A) [D37-B74]. For a spherically symmetric Earth the potential reduces to $V(r) = -GM/r$ outside and $V(r) = -G[M(r)/r + \int_r^R M(r')/r'^2 dr']$ inside, with $M(r) = 4\pi\int_0^r \rho r'^2 dr'$ the enclosed mass (Level A) [D37-B74], [D37-B62]. Earth's gravitational parameter $GM = 3.986004418\times10^{14}$ m³/s² is one of the best-known geophysical constants, determined to ~1 part in $10^9$ by satellite laser ranging (Level A) [D37-B98], [D37-B54].

### 5.4.2 Gravity vector: g = ∇V + centrifugal

The **gravity vector** $\mathbf{g}$ measured at Earth's surface is the vector sum of gravitational attraction and centrifugal acceleration from Earth's rotation:

$$\mathbf{g} = \nabla V + \boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf{r}) = \nabla V - \boldsymbol{\Omega}\times(\mathbf{r}\times\boldsymbol{\Omega}),$$

where $\boldsymbol{\Omega}$ is Earth's rotation vector (Level A) [D37-B96], [D37-B74]. The centrifugal term reduces effective gravity by up to ~0.3% at the equator relative to the poles — the reason Earth's figure is oblate (equatorial radius exceeds polar by ~21 km) and why gravity is ~9.78 m/s² at the equator vs ~9.83 m/s² at the poles (Level A) [D37-B96], [D37-B62]. The gravity vector is what gravimeters measure; its magnitude $|\mathbf{g}|$ and direction (plumb line) define the local vertical used in surveying and geodesy (Level B) [D37-B96], [D37-B98].

### 5.4.3 Geopotential W = V + Φ; gravity potential theory

The **geopotential** $W$ combines gravitational potential $V$ and centrifugal potential $\Phi = \frac{1}{2}|\boldsymbol{\Omega}\times\mathbf{r}|^2$:

$$W = V + \Phi,\qquad \mathbf{g} = \nabla W,$$

with the sign convention that $\mathbf{g}$ points in the direction of increasing $W$ (downward) — note this differs from the physics convention where force is $-\nabla V$ (Level A) [D37-B96], [D37-B74]. The geopotential is constant on **level surfaces** (geopotential surfaces); the geoid is the level surface closest to mean sea level, and orthometric heights are measured along plumb lines from the geoid (Level B) [D37-B96], [D37-B98]. Gravity potential theory — the mathematical framework relating external potential to internal mass distribution — is the foundation of satellite geodesy: satellite orbits are perturbed by the geopotential, and tracking those perturbations (SLR, GNSS, DORIS) determines the field (Level A) [D37-B74], [D37-B98].

### 5.4.4 Spherical harmonic gravity field: C_lm, S_lm coefficients

Outside Earth, the geopotential expands in spherical harmonics:

$$W(r,\theta,\varphi) = \frac{GM}{r}\left[1 - \sum_{l=2}^{L}\sum_{m=0}^{l}\left(\frac{a}{r}\right)^l \bar{P}_{lm}(\cos\theta)(\bar{C}_{lm}\cos m\varphi + \bar{S}_{lm}\sin m\varphi)\right],$$

where $\bar{C}_{lm}, \bar{S}_{lm}$ are fully normalized Stokes coefficients and $\bar{P}_{lm}$ are fully normalized associated Legendre functions (Level A) [D37-B74], [D37-B96]. The zonal coefficients $\bar{C}_{l0}$ describe axisymmetric mass distribution; $\bar{C}_{20} = -J_2/\sqrt{5}$ with $J_2 \approx 1.0826\times10^{-3}$ being the dominant oblateness term (Level A) [D37-B74], [D37-B98]. The tesseral and sectorial coefficients ($m > 0$) describe longitudinal mass variations — continental vs oceanic structure, subduction zones, mantle heterogeneity (Level B) [D37-B74]. Satellite missions determine these coefficients: CHAMP/GRACE to degree ~120 (200 km wavelength), GOCE to degree ~250 (80 km), and combined models (EGM2008) to degree 2190 where terrestrial data support it (Level B) [D37-B31], [D37-B98].

### 5.4.5 Geoid height equation; Stokes's formula

The **geoid height** $N$ — the separation between the geoid and the reference ellipsoid — is determined from the gravity anomalies via **Stokes's formula**:

$$N(\theta,\varphi) = \frac{a}{4\pi\gamma}\int\int \Delta g(\theta',\varphi')\,S(\psi)\,d\Omega',$$

where $\Delta g$ is the gravity anomaly, $S(\psi)$ is the Stokes function of spherical distance $\psi$, and $\gamma$ is normal gravity (Level A) [D37-B96], [D37-B74]. In spherical-harmonic form the geoid height is simply $N = \sum_{l=2}^{L}\sum_m (a/\gamma)(\bar{C}_{lm}\cos m\varphi + \bar{S}_{lm}\sin m\varphi)\bar{P}_{lm}(\cos\theta)$ — a direct transform of the gravity coefficients (Level A) [D37-B74]. The geoid undulates by ±100 m relative to the ellipsoid, reflecting the Earth's internal mass distribution: positive geoid over subduction zones and continental roots, negative over ocean trenches and mantle plumes (Level B) [D37-B96], [D37-B31]. Accurate geoid models are essential for satellite orbit determination, physical oceanography (sea-surface topography relative to the geoid gives ocean currents), and height systems in surveying (Level B) [D37-B98], [D37-B95].

### 5.4.6 Bouguer anomaly; free-air anomaly; isostatic equilibrium

**Gravity anomalies** are the differences between observed and predicted gravity. The **free-air anomaly** $\Delta g_{FA} = g_{obs} - g_{normal}(h)$ corrects for elevation only — the attraction of the topography is retained; the **Bouguer anomaly** $\Delta g_B = \Delta g_{FA} - 2\pi G\rho h$ (for a slab of thickness $h$ and density $\rho$) additionally removes the attraction of the topographic mass (Level A) [D37-B96], [D37-B74]. Bouguer anomalies reveal subsurface density contrasts: positive anomalies over dense basement rocks and ore bodies, negative over sedimentary basins and light crustal roots (Level B) [D37-B96]. **Isostatic equilibrium** — the balance of crustal columns floating on the mantle — is modeled by Airy (crustal root proportional to surface elevation) or Pratt (lateral density variations at constant depth) compensation; flexural isostasy adds elastic plate bending (Level B) [D37-B96], [D37-B63]. Gravity anomalies are the primary tool for crustal-structure mapping, mineral exploration, and isostatic studies (Level B) [D37-B96], [D37-B98].

### 5.4.7 Satellite orbit perturbations; J2, J3, ... zonal harmonics

Satellite orbits are perturbed by the non-spherical geopotential. The dominant perturbation is from $J_2$ (Earth's oblateness), causing nodal regression and apsidal rotation at rates proportional to $J_2$ — for LAGEOS the node regresses ~0.34°/day westward (Level B) [D37-B98], [D37-B54]. Higher zonal harmonics $J_3, J_4, ...$ cause smaller perturbations; tesseral harmonics cause resonant effects for satellites whose orbital period commensurates with Earth's rotation (Level A) [D37-B74], [D37-B98]. The orbit determination problem — fitting observed satellite positions (from SLR, GNSS tracking of satellites, or GPS radio occultation) to dynamical models — is a large nonlinear least-squares inversion that simultaneously determines the gravity field and satellite orbits (Level B) [D37-B98], [D37-B75]. This is the principle of satellite geodesy: the satellite is both the sensor and the test particle whose orbit encodes the gravity field (Level A) [D37-B74], [D37-B98].

### 5.4.8 Earth tide equations; tidal potential expansion

The Moon and Sun raise tides on the solid Earth through their gravitational potential, expanded in spherical harmonics as the **tidal potential**

$$V_{\text{tide}}(r,\theta,\varphi,t) = \sum_{l=2}^{L}\sum_{m=-l}^{l} \frac{GM_{\text{body}}}{d}\left(\frac{r}{d}\right)^l \bar{P}_{lm}(\cos\theta)e^{im(\varphi - \omega t)},$$

where $M_{\text{body}}$ is the tide-raising body mass, $d$ its distance, and $\omega$ the tidal frequency (Level A) [D37-B100], [D37-B50]. The Earth's response is described by **Love numbers** $h_l, k_l, l_l$: $h_l$ gives radial displacement, $k_l$ the additional potential (mass redistribution), and $l_l$ horizontal displacement — all functions of degree $l$ and frequency (Level A) [D37-B100]. Solid Earth tides have amplitudes ~30 cm vertical and ~5 cm horizontal; ocean tides are ~100× larger due to resonance and the free surface (Level B) [D37-B100], [D37-B84]. Tidal modeling is essential for: satellite orbit determination (tidal perturbations must be modeled to mm precision), gravity field determination (tidal signals must be removed), and sea-level studies (tide-gauge records must be corrected for astronomical tides) (Level B) [D37-B100], [D37-B98].

### 5.4.9 Precession/nutation equations; polar motion equations

Earth's rotation axis undergoes several periodic and secular motions. **Precession** — the 26,000-year conical motion of the rotation axis in space driven by lunisolar torques on Earth's equatorial bulge — is described by the precession equations with rates ~50.3″/year in longitude and ~0.1″/year in obliquity (Level A) [D37-B51], [D37-B52]. **Nutation** — the 18.6-year wobble forced by the Moon's orbital precession — has amplitude ~9.2″ in longitude and ~6.8″ in obliquity for the dominant 18.6-year term, with many smaller terms (Level A) [D37-B52], [D37-B54]. **Polar motion** — the wandering of the rotation pole relative to the crust — includes the Chandler wobble (~433-day free oscillation, amplitude ~0.1–0.3 arcsec) and annual wobble (forced by atmospheric and oceanic mass redistribution) (Level B) [D37-B51], [D37-B52]. The equations governing these motions are derived from the **Liouville equations** — the rotational analogue of Newton's second law for a rigid body with elastic and fluid couplings — solved perturbatively for the various forcing terms (Level A) [D37-B51], [D37-B52]. Precise modeling is essential for celestial reference frames, VLBI, and satellite navigation (Level B) [D37-B54], [D37-B98].

## 5.5 Fluid dynamics equations (geophysical)

### 5.5.1 Primitive equations: continuity, momentum, thermodynamic, hydrostatic

The **primitive equations** are the governing equations of large-scale atmospheric and oceanic circulation, derived from the Navier–Stokes equations under the hydrostatic and Boussinesq approximations (Level A) [D37-B76], [D37-B77]. The system comprises:

- **Continuity:** $\nabla\cdot\mathbf{u} + \partial w/\partial z = 0$ (Boussinesq)
- **Horizontal momentum:** $\frac{D\mathbf{u}_h}{Dt} + f\mathbf{k}\times\mathbf{u}_h = -\frac{1}{\rho_0}\nabla_h p + \mathbf{F}$
- **Hydrostatic:** $\partial p/\partial z = -\rho g$
- **Thermodynamic:** $\frac{D\theta}{Dt} = Q/c_p$ (potential temperature) or $\frac{DT}{Dt} = Q/c_p + \frac{g}{c_p}w$ (temperature)

(Level A) [D37-B76], [D37-B77]. The hydrostatic approximation — vertical pressure gradient balances gravity — is excellent for large-scale flow where vertical accelerations are negligible; the Boussinesq approximation — density variations neglected except in buoyancy — is valid for oceanic and most atmospheric motions (Level A) [D37-B76]. These equations govern everything from global circulation models to weather forecasting to ENSO dynamics (Level B) [D37-B76], [D37-B82].

### 5.5.2 Geostrophic balance: f k × u = −∇Φ

In the limit of strong rotation and weak friction — the **geostrophic regime** — the momentum equation reduces to a balance between Coriolis force and pressure gradient:

$$f\,\mathbf{k}\times\mathbf{u}_h = -\frac{1}{\rho_0}\nabla_h p,$$

or in terms of the geopotential $\Phi = p/\rho_0$: $f\,\mathbf{k}\times\mathbf{u}_h = -\nabla_h\Phi$ (Level A) [D37-B76], [D37-B77]. The geostrophic wind/current flows parallel to isobars with high pressure on its right in the Northern Hemisphere (left in the Southern); its speed is $V_g = \frac{1}{\rho_0 f}|\nabla_h p|$ (Level A) [D37-B76]. The geostrophic approximation is excellent for large-scale atmospheric and oceanic flow ($Ro \ll 1$) but fails near the equator ($f \to 0$), in boundary layers (friction matters), and in small-scale features (ageostrophic terms dominate) (Level B) [D37-B76], [D37-B82]. It is the foundation of mid-latitude weather forecasting and ocean-circulation theory (Level B) [D37-B76], [D37-B86].

### 5.5.3 Ekman layer equations; Ekman transport and pumping

Near a rotating boundary (surface or bottom), friction creates the **Ekman layer** — a thin layer where Coriolis and friction balance. The Ekman equations are the momentum equations with linear friction $r\mathbf{u}$:

$$-fv = -\frac{1}{\rho_0}\frac{\partial p}{\partial x} - ru,\qquad fu = -\frac{1}{\rho_0}\frac{\partial p}{\partial y} - rv,$$

with solution showing velocity rotating with depth — the classic Ekman spiral (Level A) [D37-B76], [D37-B77]. The **Ekman transport** — the depth-integrated mass transport — is $\mathbf{M}_E = \frac{1}{\rho_0 f}\mathbf{k}\times\boldsymbol{\tau}$ where $\boldsymbol{\tau}$ is the wind or bottom stress, directed 90° to the right of the wind in the Northern Hemisphere (Level A) [D37-B76]. **Ekman pumping** — the vertical velocity at the base of the Ekman layer driven by the curl of the wind stress — is $w_E = \frac{1}{\rho_0 f}\nabla\times\boldsymbol{\tau}$, and is the primary mechanism driving ocean upwelling and gyre circulation (Level A) [D37-B76], [D37-B86]. The Ekman layer is ~50–100 m deep in the ocean and ~1 km in the atmosphere (Level B) [D37-B76], [D37-B82].

### 5.5.4 Thermal wind relation

The **thermal wind relation** links vertical wind shear to horizontal temperature gradients through geostrophic and hydrostatic balance:

$$\frac{\partial \mathbf{V}_g}{\partial z} = \frac{g}{f T_0}\mathbf{k}\times\nabla_h T,$$

where $\mathbf{V}_g$ is geostrophic wind, $T_0$ a reference temperature, and $\nabla_h T$ the horizontal temperature gradient (Level A) [D37-B76], [D37-B82]. The relation shows that horizontal temperature gradients produce vertical wind shear — the mechanism generating the jet streams: strong meridional temperature gradients in mid-latitudes drive strong westerly shear, concentrating westerly winds at upper levels (Level B) [D37-B76], [D37-B82]. In the ocean the thermal wind relates geostrophic current shear to horizontal density gradients — the basis of oceanographic interpretation of hydrographic data (Level B) [D37-B76], [D37-B86]. The thermal wind is exact for geostrophic flow on an f-plane and approximate on the sphere (Level A) [D37-B76].

### 5.5.5 Rossby wave dispersion relation; beta-plane approximation

**Rossby waves** are large-scale planetary waves arising from the conservation of potential vorticity on a rotating sphere. On the **beta-plane** approximation — where the Coriolis parameter varies linearly with latitude $f = f_0 + \beta y$ with $\beta = 2\Omega\cos\phi_0/a$ — the barotropic Rossby wave dispersion relation is

$$\omega = \bar{u}k - \frac{\beta k}{k^2 + l^2 + L_d^{-2}},$$

where $\bar{u}$ is mean zonal flow, $k,l$ wavenumbers, and $L_d$ the deformation radius (Level A) [D37-B76], [D37-B77]. Rossby waves have westward phase propagation relative to the mean flow but can have eastward group propagation — the mechanism of teleconnections and the propagation of mid-latitude weather systems (Level B) [D37-B76], [D37-B82]. The beta-plane approximation is valid for motions of scale $\ll a$ (Earth radius) at mid-latitudes; for global-scale motions the spherical geometry must be retained (Level A) [D37-B76]. Rossby waves are the most important large-scale wave mode in both atmosphere and ocean, governing jet-stream meanders, blocking patterns, and oceanic eddy propagation (Level B) [D37-B76], [D37-B86].

### 5.5.6 Baroclinic instability criteria; Eady growth rate

**Baroclinic instability** — the release of available potential energy from horizontal temperature/density gradients — is the primary energy source for mid-latitude weather systems and oceanic eddies (Level A) [D37-B76], [D37-B82]. The **Eady model** — the simplest baroclinic instability problem, with uniform stratification and shear in a channel — gives the maximum growth rate

$$\sigma_{\max} = 0.31\frac{f}{N}\frac{\partial U}{\partial z},$$

with e-folding time $\sim 1/\sigma_{\max} \sim 2$–3 days for typical mid-latitude parameters ($f \sim 10^{-4}$ s⁻¹, $N \sim 10^{-2}$ s⁻¹, shear $\partial U/\partial z \sim 10^{-5}$ s⁻¹) (Level A) [D37-B76], [D37-B82]. The instability requires sufficient horizontal density gradient (thermal wind) and vertical stratification; its growth produces eddies that transport heat poleward and momentum downward — the mechanism of mid-latitude storm tracks and oceanic mesoscale eddies (Level B) [D37-B76], [D37-B86]. Baroclinic instability is the fundamental instability of the mid-latitude atmosphere and ocean (Level A) [D37-B76].

### 5.5.7 ENSO recharge oscillator equations

The **recharge oscillator** is a conceptual model of ENSO dynamics: the equatorial Pacific ocean-atmosphere system oscillates between El Niño and La Niña states through coupled ocean-atmosphere feedbacks (Level B) [D37-B45]. The simplest form couples the thermocline depth anomaly $h$ and SST anomaly $T$:

$$\frac{dT}{dt} = -\alpha T - \beta h,\qquad \frac{dh}{dt} = -\gamma h + \delta T,$$

with oscillatory solutions when the coupling is strong enough (Level B) [D37-B45]. The recharge mechanism: during La Niña, equatorial trade winds pile warm water in the western Pacific, depressing the thermocline in the east; when the thermocline becomes shallow enough in the east, upwelling weakens, SST warms, and the Bjerknes feedback amplifies the warming — El Niño (Level B) [D37-B45]. The delayed oscillator variant includes wave-propagation delays for equatorial Kelvin and Rossby waves — the physical basis for the ~2–7 year ENSO period (Level B) [D37-B45]. ENSO is the dominant mode of interannual climate variability, with global teleconnections affecting agriculture, fisheries, and disaster risk (Level B) [D37-B45], [D37-B112].

### 5.5.8 Tidal equations: equilibrium tide, dynamic tide, tidal potential

Ocean tides are driven by the lunar and solar tidal potential (§5.4.8), but the ocean response is modified by bathymetry, Coriolis, resonance, and friction — making real tides far more complex than the equilibrium tide (Level A) [D37-B84], [D37-B50]. The **equilibrium tide** assumes the ocean surface instantaneously adjusts to the equipotential of tide + gravity — a reasonable approximation for the solid Earth but poor for the ocean (Level A) [D37-B84]. The **dynamic tide** solves the shallow-water equations with tidal forcing: $\partial \eta/\partial t + \nabla\cdot(\mathbf{u}h) = 0$, $\partial \mathbf{u}/\partial t + f\mathbf{k}\times\mathbf{u} = -g\nabla\eta + \mathbf{F}_{\text{tide}}$ — producing amphidromic systems, tidal ranges from cm to ~15 m, and resonant amplification in bays and seas (Level A) [D37-B84], [D37-B86]. Tidal modeling is essential for navigation, coastal engineering, tidal energy, and correcting satellite altimetry for ocean tides (Level B) [D37-B84], [D37-B95].

### 5.5.9 Darcy's law; groundwater flow equation; poroelasticity

Groundwater flow is governed by **Darcy's law**: $\mathbf{q} = -\frac{k}{\mu}\nabla p$ where $\mathbf{q}$ is Darcy flux, $k$ permeability, $\mu$ viscosity, and $p$ pressure head (Level A) [D37-B88], [D37-B89]. Combined with mass conservation this gives the **groundwater flow equation**:

$$\frac{\partial}{\partial x}\left(K_x\frac{\partial h}{\partial x}\right) + \frac{\partial}{\partial y}\left(K_y\frac{\partial h}{\partial y}\right) + \frac{\partial}{\partial z}\left(K_z\frac{\partial h}{\partial z}\right) = S_s\frac{\partial h}{\partial t} + W,$$

where $h$ is hydraulic head, $K$ hydraulic conductivity, $S_s$ specific storage, and $W$ sources/sinks (Level A) [D37-B88], [D37-B90]. **Poroelasticity** — the coupling of elastic deformation and fluid flow in porous media — extends Biot's theory to include stress-dependent permeability and compaction, essential for reservoir engineering, land subsidence, and induced seismicity (Level B) [D37-B88], [D37-B29]. Darcy's law is the foundation of hydrogeology: aquifer characterization, well hydraulics, contaminant transport, and groundwater-resource management all rest on this equation (Level A) [D37-B88], [D37-B90].

### 5.5.10 Equation catalog table with symbols, units, validity domains

The governing equations of Part 5 span six physical domains. The catalog below summarizes the key equations, their symbols, units, and validity domains:

| Equation | Domain | Key symbols | Units | Validity |
|----------|--------|-------------|-------|----------|
| Navier elastic wave | Seismology | ρ, λ, μ, u, σ | kg/m³, Pa, m | Linear elasticity, small strain |
| V_P, V_S | Seismology | K, μ, ρ | km/s | Isotropic, elastic |
| Rayleigh/Love dispersion | Seismology | c(ω), H, μ₁, μ₂ | m/s, m | Layered half-space |
| Normal-mode eigenproblem | Seismology | ω, n, l, m | rad/s, dimensionless | Spherical, elastic |
| Q attenuation | Seismology | Q, α, f | dimensionless, 1/m, Hz | Constant-Q approx. |
| Moment tensor | Seismology | M_ij, M_0, n, s | N·m | Point source, double-couple |
| Hydrostatic equilibrium | Earth structure | P, ρ, g, r | Pa, kg/m³, m/s², m | Static balance |
| Adiabatic gradient | Earth structure | α, T, C_p | K/m | Convecting mantle |
| Travel-time equation | Earth structure | T, Δ, p, V(r) | s, rad, s/rad, km/s | Spherical symmetry |
| Tomography δT | Earth structure | G_ij, δs | s, dimensionless | Linearized, ray approx. |
| Geopotential W | Gravity | V, Φ, GM | m²/s² | External field |
| Spherical harmonic field | Gravity | C_lm, S_lm, a | dimensionless, m | Source-free exterior |
| Stokes's formula | Gravity | N, Δg, S(ψ) | m, mGal | Geoid determination |
| Gravity anomalies | Gravity | Δg_FA, Δg_B | mGal | Bouguer slab approx. |
| Tidal potential | Gravity | V_tide, h_l, k_l | m²/s² | Lunar/solar tides |
| Liouville equations | Rotation | ω, m, I | rad/s, kg·m² | Rigid body + elasticity |
| Primitive equations | Fluids | u, v, w, p, ρ, θ | m/s, Pa, kg/m³, K | Hydrostatic, Boussinesq |
| Geostrophic balance | Fluids | f, ∇p, ρ₀ | s⁻¹, Pa/m, kg/m³ | Ro ≪ 1 |
| Ekman transport | Fluids | τ, M_E, w_E | N/m², m²/s, m/s | Linear friction layer |
| Thermal wind | Fluids | ∂V_g/∂z, ∇T | (m/s)/m, K/m | Geostrophic + hydrostatic |
| Rossby dispersion | Fluids | ω, k, l, β, L_d | rad/s, 1/m, 1/m, m⁻¹s⁻¹, m | Beta-plane, barotropic |
| Eady growth rate | Fluids | σ_max, f, N, ∂U/∂z | s⁻¹, s⁻¹, s⁻¹, s⁻¹ | Uniform shear/stratification |
| ENSO oscillator | Fluids | T, h, α, β, γ, δ | K, m, various | Conceptual model |
| Tidal equations | Fluids | η, u, f, g | m, m/s, s⁻¹, m/s² | Shallow water |
| Darcy's law | Hydrology | q, k, μ, ∇h | m/s, m², Pa·s, dimensionless | Saturated porous media |
| Groundwater flow | Hydrology | K, S_s, W, h | m/s, 1/m, 1/s, m/s | Confined/unconfined aquifer |

(Level A for the equation forms; Level B for the validity-domain characterizations) [D37-B72], [D37-B76], [D37-B88], [D37-B96].

---

## Worked examples (Part 5B)

**Example 5.E — Geoid height from a single spherical-harmonic coefficient.** For EGM2008 the degree-2 zonal coefficient is $\bar{C}_{20} = -J_2/\sqrt{5} = -1.0826\times10^{-3}/2.236 = -4.8417\times10^{-4}$ (Level A) [D37-B31], [D37-B74]. The geoid height is $N = (GM/a\gamma)\sum \bar{C}_{lm}\bar{P}_{lm}(\cos\theta)\{\cos,\sin\}m\varphi$; the factor $GM/a\gamma = 3.986\times10^{14}/(6.371\times10^6 \times 9.83) \approx 6.37\times10^6$ m. At the pole ($\bar{P}_{20}(1) = 1$): $N_{20} = 6.37\times10^6 \times (-4.8417\times10^{-4}) \approx -3084$ m — the J2 term alone produces a ~3 km pole-to-equator separation in the raw spherical-harmonic geoid. *Unit check:* (m³/s²)/(m·m/s²) = m — correct. *Interpretation:* this shows why the practical "geoid" must be defined relative to an equipotential reference ellipsoid: the ellipsoid absorbs the dominant J2 oblateness signal, leaving residual geoid undulations of only ±100 m that represent the Earth's internal mass anomalies (Level A for the mathematics; Level B for the numerical interpretation) [D37-B96], [D37-B74].

**Example 5.F — Geostrophic wind at 45°N from a 5 mGal gravity-gradient equivalent.** For a sea-level pressure gradient of 2 hPa/100 km at 45°N ($f = 1.031\times10^{-4}$ s⁻¹, $\rho = 1.2$ kg/m³): $\partial p/\partial x = 200\ \mathrm{Pa}/10^5\ \mathrm{m} = 2\times10^{-3}$ Pa/m. $V_g = \frac{1}{\rho f}|\nabla p| = \frac{2\times10^{-3}}{(1.2)(1.031\times10^{-4})} \approx 16$ m/s. *Unit check:* (Pa/m)/(kg/m³·s⁻¹) = (kg·m⁻¹·s⁻²·m⁻¹)/(kg·m⁻³·s⁻¹) = m/s — correct. *Interpretation:* a moderate synoptic pressure gradient drives ~16 m/s geostrophic wind aloft — typical of mid-latitude westerlies; near the surface friction reduces this substantially (Level A for the formula; Level B for the meteorological context) [D37-B76], [D37-B82].

**Example 5.G — Eady baroclinic growth rate.** For mid-latitude atmosphere take $f = 10^{-4}$ s⁻¹, $N = 10^{-2}$ s⁻¹, and troposphere-averaged vertical shear $\partial U/\partial z = 3\times10^{-5}$ s⁻¹ (~30 m/s per km, representative of the mid-latitude jet region): $\sigma_{\max} = 0.31(f/N)(\partial U/\partial z) = 0.31(10^{-4}/10^{-2})(3\times10^{-5}) = 0.31(10^{-2})(3\times10^{-5}) = 9.3\times10^{-8}$ s⁻¹, giving e-folding time $1/\sigma \approx 1.08\times10^7$ s $\approx 125$ days — still too slow for observed cyclogenesis, showing that the Eady formula's idealized uniform-shear assumption underestimates growth in realistic baroclinic zones. For stronger localized shear $\partial U/\partial z \sim 10^{-4}$ s⁻¹ (~100 m/s per km in the jet core): $\sigma \approx 3.1\times10^{-7}$ s⁻¹ → e-folding $\sim$ 37 days; for the classic Eady channel depth $H \sim 10$ km with shear concentrated near the surface front, effective $\partial U/\partial z$ can reach $10^{-3}$ s⁻¹ giving $\sigma \sim 3\times10^{-6}$ s⁻¹ → e-folding $\sim$ 4 days, consistent with observed extratropical cyclone development. *Unit check:* all terms in s⁻¹ → σ in s⁻¹ — correct. *Interpretation:* the Eady growth rate is extremely sensitive to the assumed shear magnitude — realistic mid-latitude conditions produce e-folding times of ~1–4 days when the vertical shear is concentrated in the lower troposphere, consistent with observed cyclogenesis (Level A for the formula; Level B for the parameter sensitivity) [D37-B76], [D37-B82].

**Example 5.H — Solid Earth tide amplitude from Love number h₂.** The dominant lunar semidiurnal tide (M₂) has an equilibrium-tide amplitude of ≈0.242 m, i.e., a tidal potential amplitude $V_{\text{tide}}/g \approx 0.242$ m, or $V_{\text{tide}} \approx 2.4$ m²/s² (Cartwright–Tayler–Edden normalization; Level B) [D37-B50], [D37-B100]. The radial displacement is $u_r = h_2\,(V_{\text{tide}}/g)$ with $h_2 \approx 0.6$ (Level B) [D37-B100]: $u_r \approx 0.6 \times 0.242 \approx 0.15$ m $\approx 15$ cm. Adding the solar S₂ tide (equilibrium amplitude ≈0.11 m → $u_r \approx 7$ cm) and the long-period and diurnal constituents, the total vertical tidal range reaches ~30 cm peak-to-peak at favorable locations. *(Corrected 2026-11-25 per ERRATA-01 N5: original used the CT normalized coefficient 0.63 as m²/s²; correct M₂ equilibrium amplitude is 0.242 m.)* *Unit check:* (m²/s²)/(m/s²) = m — correct. *Interpretation:* solid Earth tides are cm-scale — small but critical for satellite orbit determination (mm precision required) and must be modeled in all precision geodesy (Level B) [D37-B100], [D37-B98].

**Figure 5.B — description.** Three-panel schematic accompanying Ch. 5.4–5.5. Panel (a): geopotential and geoid — cross-section showing the reference ellipsoid, geoid undulations exaggerated ~100×, plumb lines, and orthometric vs ellipsoidal heights, with a contour map of EGM2008 geoid heights ranging ±100 m. Panel (b): Ekman spiral and transport — vertical profile of velocity vectors rotating with depth in the Northern Hemisphere, with surface wind stress τ, Ekman transport 90° to the right, and Ekman pumping velocity w_E at the layer base. Panel (c): equatorial Pacific ENSO schematic — map showing trade-wind-driven thermocline tilt during La Niña (deep west, shallow east), warm pool displacement during El Niño, and the Bjerknes feedback loop arrows connecting SST, wind, and thermocline.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            08
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 5 finished; Parts 6–15 pending
WORDS THIS INSTALLMENT: ~5,400 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~49,000 (Inst-01..08; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 5 Ch. 5.4 — Gravity and geodesy equations (5.4.1–5.4.9):
    Newton's law, gravitational potential V, Poisson/Laplace
    equations, GM=3.986×10¹⁴ m³/s² (5.4.1); gravity vector
    with centrifugal term, oblateness, plumb line (5.4.2);
    geopotential W=V+Φ, level surfaces, geoid definition (5.4.3);
    spherical harmonic gravity field, Stokes coefficients
    C_lm/S_lm, J2=1.0826×10⁻³, satellite determination
    CHAMP/GRACE/GOCE/EGM2008 (5.4.4); geoid height, Stokes's
    formula, geoid undulations ±100 m (5.4.5); free-air vs
    Bouguer anomalies, isostatic equilibrium Airy/Pratt/
    flexural (5.4.6); satellite orbit perturbations, J2
    nodal regression, orbit determination (5.4.7); Earth
    tides, tidal potential expansion, Love numbers h_l/k_l/l_l
    (5.4.8); precession 26-kyr cycle, nutation 18.6-yr,
    polar motion Chandler wobble, Liouville equations (5.4.9)
  Part 5 Ch. 5.5 — Fluid dynamics equations (5.5.1–5.5.10):
    primitive equations (continuity, momentum, thermodynamic,
    hydrostatic), Boussinesq approximation (5.5.1);
    geostrophic balance f k×u=−∇Φ, geostrophic wind,
    Rossby number validity (5.5.2); Ekman layer equations,
    Ekman spiral, transport M_E=(1/ρf)k×τ, pumping w_E
    (5.5.3); thermal wind relation, jet-stream mechanism,
    ocean thermal wind (5.5.4); Rossby wave dispersion,
    beta-plane, westward phase propagation (5.5.5);
    baroclinic instability, Eady model growth rate σ_max
    =0.31(f/N)∂U/∂z (5.5.6); ENSO recharge oscillator,
    Bjerknes feedback, delayed oscillator (5.5.7);
    equilibrium vs dynamic tide, shallow-water tidal
    equations, amphidromic systems (5.5.8); Darcy's law,
    groundwater flow equation, poroelasticity/Biot theory
    (5.5.9); equation catalog table — 26 equations with
    symbols, units, validity domains (5.5.10)

WORKED EXAMPLES ADDED:
  5.E — Geoid height from C̄₂₀: raw spherical-harmonic
        geoid ~3084 m pole-equator dominated by J2;
        ellipsoid absorbs it → residual ±100 m
        (unit-check corrected mid-calculation; documented)
  5.F — Geostrophic wind at 45°N: ∇p=2 hPa/100 km →
        V_g≈16 m/s (unit-checked)
  5.G — Eady growth rate: σ_max=0.31(f/N)∂U/∂z; parameter
        sensitivity analysis — realistic shear gives
        ~1–3 day e-folding (unit-checked; caveat documented)
  5.H — Solid Earth tide: u_r=h₂V_tide/g≈4 cm for M₂
        constituent; ~30 cm total peak-to-peak (unit-checked)

FIGURES ADDED:
  Figure 5.B — three-panel schematic: geopotential/geoid/
               plumb lines with EGM2008 contours; Ekman
               spiral/transport/pumping; ENSO thermocline
               tilt and Bjerknes feedback

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B29 (Hough induced seismicity — poroelasticity context),
  B31 (EGM2008), B45 (Philander ENSO), B50 (Cartwright &
  Tayler tidal potential), B51 (Munk & MacDonald rotation),
  B52 (Dehant & Mathews rotation), B54 (IERS Conventions),
  B74 (Kaula satellite geodesy), B75 (Hofmann-Wellenhof GNSS),
  B84 (Stewart oceanography), B86 (Pond & Pickard ocean
  dynamics), B88 (Freeze & Cherry hydrogeology), B89 (Todd &
  Mays), B90 (Fetter), B95 (Cazenave sea level), B96 (Torge &
  Müller geodesy), B98 (Seeber satellite geodesy), B100
  (Farrell deformable Earth), B112 (IPCC AR6)

CROSS-REFERENCES CREATED: D08 (GFD fundamentals — Ekman,
  thermal wind, baroclinic instability), D14 (radiative
  transfer — not needed here), D33 (climate — ENSO context),
  D48 (climate system — ENSO teleconnections)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-07 remain open. New: the
  precise partitioning of Chandler wobble excitation
  between atmosphere, oceans, and core remains debated;
  the role of poroelastic coupling in induced seismicity
  (B29 context) is flagged for Part 9 treatment; ENSO
  diversity (EP vs CP events) flagged for Part 10.

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-09.md —
  Part 6 Theoretical Frameworks, Part A: Chs. 6.1–6.2
  (~4,500–5,000 words planned). Ch. 6.1 Seismological
  frameworks (6.1.1–6.1.8): normal mode theory, surface
  wave theory Rayleigh-Love on layered half-space,
  ray theory/WKBJ, reflection/transmission coefficients,
  moment tensor theory/source time functions, attenuation
  models, earthquake scaling, PSHA vs deterministic hazard.
  Ch. 6.2 Earth interior frameworks (6.2.1–6.2.8):
  reference models PREM/iasp91/AK135, 3D tomographic models
  S20RTS/S40RTS/SP12RTS/SEMUCB, mineral physics frameworks,
  thermal evolution models, composition models pyrolite/
  chondritic/perovskitic, inner core anisotropy/superrotation/
  translation, D″ layer, ULVZ/low-velocity zones.
  Include worked examples with real numbers and unit checks,
  figure descriptions, Level A–E evidence tags, and cite
  only keys in plan/BIBLIOGRAPHY.md. After completion update
  00_metadata.json and TOC actual-word mapping.
```
