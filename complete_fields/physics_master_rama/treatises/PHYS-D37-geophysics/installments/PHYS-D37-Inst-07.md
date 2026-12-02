---
title: "PHYSICS DOMAIN 37 — GEOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D37-geophysics/installments/PHYS-D37-Inst-07.md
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
actual_word_count: "~5,400 (this installment; wc -w 2026-11-24)"
completion_status: "IN PROGRESS — Installment 7; Part 5 Part A complete (Chs. 5.1–5.3; Chs. 5.4–5.5 scheduled Inst-08)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
primary_subjects: "Fundamental laws and equations of seismology, Earth structure, and geomagnetism"
related_domains: "PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48"
mathematical_requirements: "Elasticity theory, wave equations, spherical harmonics, potential theory, magnetohydrodynamics, travel-time theory, tomography, spherical harmonic gravity field"
experimental_requirements: "None assumed; measurement systems documented in Part 8"
secondary_sources: "Jaeger et al. 1979; Richter 1958; Bolt 1982; Karato 2008; Turcotte & Schubert 2014; Davies 1999; Nolet 2008; Langel 1987 (geomagnetic field models via D37-B105)"
next_installment: "PHYS-D37-Inst-08.md (Part 5 Chs. 5.4–5.5 complete Part 5: gravity/geodesy equations; fluid dynamics equations — plus Part 6 Chs. 6.1–6.2 if space permits)"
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
ACTUAL WORD COUNT:      ~5,400 (this installment; wc -w 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 7; Part 5 Part A complete (Chs. 5.1–5.3; Chs. 5.4–5.5 scheduled Inst-08)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–4 (seismology and Earth-interior concepts; coordinate calculus, tensors, PDEs, transforms, inverse problems, numerical methods); continuum mechanics; electromagnetism; magnetohydrodynamics at first-year graduate level
PRIMARY SUBJECTS:       Fundamental laws and equations of seismology, Earth structure, and geomagnetism
RELATED DOMAINS:        PHYS-D08, D09, D10, D11, D14, D16, D17, D35, D36, D39, D42, D44, D48
MATHEMATICAL REQUIREMENTS: Elasticity theory, wave equations, spherical harmonics, potential theory, magnetohydrodynamics, travel-time theory, tomography, spherical harmonic gravity field
EXPERIMENTAL REQUIREMENTS: None assumed; measurement systems documented in Part 8
PRIMARY SOURCES:        Aki & Richards 2002; Dahlen & Tromp 1998; Shearer 2019; Bullen 1963; Gutenberg 1959; Jeffreys 1976; Stacey & Davis 2008; Lowrie 2020; Stein & Wysession 2022; Jacobs 1975; Merrill et al. 1998; Kaula 1966; Torge & Müller 2012; Dehant & Mathews 2015; Farrell 1996; Moritz & Müller 2013
SECONDARY SOURCES:      Jaeger et al. 1979; Richter 1958; Bolt 1982; Karato 2008; Turcotte & Schubert 2014; Davies 1999; Nolet 2008; Langel 1987 (geomagnetic field models via D37-B105)
KNOWN LIMITATIONS:      Installments 8–12 pending; Parts 5 (partial), 6–15 incomplete; planetary-seismology bibliography gap remains flagged; entries B07, B13, B32, B33, B35 remain "(verify)"-flagged and are not needed for this installment
NEXT INSTALLMENT:       PHYS-D37-Inst-08.md (Part 5 Chs. 5.4–5.5 complete Part 5: gravity/geodesy equations; fluid dynamics equations — plus Part 6 Chs. 6.1–6.2 if space permits)
```

**Installment:** 07 · **Parts covered:** Part 5 Chs. 5.1–5.3 (elastic wave equations; Earth structure equations; geomagnetic equations) — **Part 5 Part A** · **Evidence classification:** Levels A–E applied inline; citations use [D37-Bnn] keys mapped to `plan/BIBLIOGRAPHY.md` (research cutoff 2026-11-24). This installment presents established governing equations: most statements are Level A (established physics) or Level B (standard geophysical practice); specific numerical values and model parameters carry their own evidence tags.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part A)

*Chs. 5.1–5.3. Part 5 is the equation catalog of geophysics: the governing laws that Part 4's mathematical machinery operates on and that Parts 7–10 apply to specific phenomena. This installment covers the elastic wave equations that govern seismic propagation, the Earth-structure equations that constrain the planet's interior, and the geomagnetic equations that describe the Earth's magnetic field and its generation. Chs. 5.4–5.5 (gravity/geodesy and fluid dynamics) follow in Inst-08.*

## 5.1 Elastic wave equations

### 5.1.1 Navier's equation for elastic media; stress-strain relation

The fundamental equation of elastic wave propagation is **Navier's equation**, derived from Newton's second law applied to a continuous elastic medium:

$$\rho\frac{\partial^2 \mathbf{u}}{\partial t^2} = \nabla\cdot\boldsymbol{\sigma} + \mathbf{f},$$

where $\mathbf{u}$ is displacement, $\boldsymbol{\sigma}$ is the stress tensor, $\rho$ is density, and $\mathbf{f}$ is body force (Level A) [D37-B72], [D37-B69]. For a linear elastic medium the stress-strain relation (Hooke's law) is $\sigma_{ij} = c_{ijkl}\,\varepsilon_{kl}$ with strain $\varepsilon_{kl} = \frac{1}{2}(\partial u_k/\partial x_l + \partial u_l/\partial x_k)$ and stiffness tensor $c_{ijkl}$; for an isotropic medium this reduces to $\sigma_{ij} = \lambda\,\varepsilon_{kk}\delta_{ij} + 2\mu\,\varepsilon_{ij}$ with Lamé parameters $\lambda$ and $\mu$ (Level A) [D37-B55], [D37-B72]. Substituting into Navier's equation gives the displacement form

$$\rho\frac{\partial^2 \mathbf{u}}{\partial t^2} = (\lambda + \mu)\nabla(\nabla\cdot\mathbf{u}) + \mu\nabla^2\mathbf{u} + \mathbf{f},$$

which separates into compressional (P) and shear (S) components through the Helmholtz decomposition $\mathbf{u} = \nabla\phi + \nabla\times\mathbf{A}$ (Level A) [D37-B72], [D37-B69]. This equation is the foundation of all seismic wave theory: every travel-time curve, synthetic seismogram, and full-waveform inversion is ultimately a solution (exact or approximate) of Navier's equation in a heterogeneous, anelastic, rotating Earth (Level A) [D37-B72], [D37-B71].

### 5.1.2 P-wave equation; S-wave equation; wave speeds V_p, V_s

The Helmholtz decomposition separates Navier's equation into two independent wave equations. For the compressional potential $\phi$:

$$\frac{\partial^2 \phi}{\partial t^2} = V_P^2 \nabla^2 \phi,\qquad V_P = \sqrt{\frac{\lambda + 2\mu}{\rho}},$$

and for the shear vector potential $\mathbf{A}$:

$$\frac{\partial^2 \mathbf{A}}{\partial t^2} = V_S^2 \nabla^2 \mathbf{A},\qquad V_S = \sqrt{\frac{\mu}{\rho}},$$

(Level A) [D37-B72], [D37-B69]. The P-wave speed $V_P$ involves both Lamé parameters and is always greater than $V_S$; their ratio is bounded by $V_P/V_S \le \sqrt{3}$ for $\lambda \ge 0$ and approaches $\sqrt{3}$ for $\lambda = 0$ (Level A) [D37-B72]. In terms of bulk modulus $K = \lambda + 2\mu/3$ and shear modulus $\mu$: $V_P = \sqrt{(K + 4\mu/3)/\rho}$, $V_S = \sqrt{\mu/\rho}$ (Level A) [D37-B55], [D37-B72]. These relations are the foundation of seismology's ability to infer Earth composition: measured $V_P$, $V_S$ profiles constrain $K$, $\mu$, and $\rho$, which in turn constrain mineralogy and temperature through equations of state (Level B) [D37-B65], [D37-B63]. The Poisson ratio $\nu = \lambda/[2(\lambda+\mu)]$ summarizes the compressibility–rigidity balance; typical mantle values $\nu \approx 0.25$–0.28 correspond to $V_P/V_S \approx 1.7$–1.8 (Level B) [D37-B55], [D37-B69].

### 5.1.3 Rayleigh and Love wave dispersion relations

Surface waves are guided waves trapped near the free surface, with energy decaying exponentially with depth. **Rayleigh waves** have elliptical particle motion in the vertical propagation plane (retrograde ellipticity at the surface) and exist for any Poisson ratio; their phase velocity $c_R$ is the root of the Rayleigh secular function, approximately $c_R \approx 0.92 V_S$ for $\nu = 0.25$ (Level A) [D37-B72], [D37-B69]. **Love waves** are horizontally polarized SH waves trapped in a low-velocity layer over a half-space, with dispersion relation determined by the layer thickness $H$ and velocity contrast: the fundamental mode satisfies $\tan(\omega H \sqrt{1/c^2 - 1/V_{S1}^2}) = \mu_2\sqrt{1/V_{S1}^2 - 1/c^2}/(\mu_1\sqrt{1/c^2 - 1/V_{S2}^2})$ where $V_{S1}, V_{S2}$ are layer and half-space shear velocities (Level A) [D37-B72], [D37-B69]. Both wave types are **dispersive**: different frequencies travel at different phase velocities, with longer periods sampling deeper structure — the basis of surface-wave tomography, which inverts dispersion curves for crustal and upper-mantle shear-velocity structure (Level B) [D37-B73], [D37-B26]. The dispersion relations are transcendental equations requiring numerical solution for realistic layered models (Level A) [D37-B72], [D37-B73].

### 5.1.4 Free oscillation eigenvalue equations; mode classification

Free oscillations are the normal modes of the whole Earth — standing waves with discrete frequencies that are solutions of Navier's equation with stress-free boundary conditions (Level A) [D37-B71], [D37-B57]. The eigenvalue problem for a spherically symmetric Earth separates into **spheroidal modes** ${}_nS_l$ (radial and spheroidal-tangential displacement, period range ~20 min to ~1 hr) and **toroidal modes** ${}_nT_l$ (purely toroidal shear, no radial motion, periods ~20 min to ~1 hr) (Level A) [D37-B71]. The eigenfrequencies ${}_n\omega_l$ are determined by the radial profiles of $\rho$, $V_P$, $V_S$ through a coupled system of ordinary differential equations in radius — the **radial eigenvalue problem** — with the angular dependence given by spherical harmonics $Y_l^m$ (Level A) [D37-B71], [D37-B57]. Mode classification by radial order $n$ (number of radial nodes) and angular degree $l$ (number of nodal lines on the sphere) produces a dense spectrum: the fundamental mode ${}_0S_2$ (the "football" mode) has period ~54 min (Level A) [D37-B71]. Earth rotation and ellipticity split each mode into $2l+1$ singlets with frequency shifts proportional to $m\Omega$ — the basis of normal-mode splitting analysis for deep-Earth structure (Level B) [D37-B71], [D37-B52].

### 5.1.5 Attenuation: complex moduli, Q factor, dispersion relation

Real Earth materials are anelastic, not perfectly elastic: wave amplitude decays with distance and time due to internal friction, scattering, and partial melting (Level A) [D37-B68], [D37-B72]. The simplest model replaces the elastic moduli with complex moduli $\mu \to \mu(1 + i/Q)$ where $Q$ is the quality factor — the ratio of stored to dissipated energy per cycle (Level A) [D37-B72], [D37-B68]. For a plane wave the attenuation coefficient is $\alpha = \pi f/(Q V)$ (amplitude decay per unit length) or equivalently $A(x) = A_0 \exp(-\pi f x/(Q V))$ (Level A) [D37-B72]. The **constant-Q model** — $Q$ independent of frequency — is the standard approximation for the Earth's mantle, with $Q_P \approx 300$–500 and $Q_S \approx 100$–200 in the upper mantle, increasing to $Q_S \approx 500$–1000 in the lower mantle (Level B) [D37-B68], [D37-B69]. Attenuation is necessarily accompanied by **velocity dispersion** (causality requirement): higher frequencies travel slightly faster, with the Kramers–Kronig relations linking the real and imaginary parts of the modulus (Level A) [D37-B72], [D37-B68]. Scattering by small-scale heterogeneity contributes an additional apparent attenuation that is frequency-dependent and distinct from intrinsic absorption — separating the two is an active research problem (Level B) [D37-B68], [D37-B73].

### 5.1.6 Moment tensor equation; point-source representation

An earthquake source is represented mathematically as a **moment tensor** $M_{ij}$ — a symmetric second-rank tensor describing the equivalent forces and couples exerted on the medium (Level A) [D37-B72], [D37-B69]. For a point shear dislocation on a fault with area $A$, slip $D$, and shear modulus $\mu$: $M_{ij} = M_0 (n_i s_j + n_j s_i)$ where $\mathbf{n}$ is the fault normal, $\mathbf{s}$ the slip direction, and scalar seismic moment $M_0 = \mu A D$ (Level A) [D37-B72], [D37-B69]. The **double-couple** mechanism — $M_{ij} = M_0(n_i s_j + n_j s_i)$ with $\mathbf{n} \perp \mathbf{s}$ — is the standard model for tectonic earthquakes, representing slip on a planar fault (Level A) [D37-B72]. More general sources (isotropic, compensated linear vector dipole, CLVD) account for volume changes, tensile cracks, and complex rupture processes (Level B) [D37-B72], [D37-B69]. The moment tensor is determined by **waveform inversion**: fitting synthetic seismograms computed for trial moment tensors to observed records, a nonlinear inverse problem solved by grid search or linearized inversion (Level B) [D37-B72], [D37-B41]. The scalar seismic moment $M_0$ is the fundamental measure of earthquake size, related to moment magnitude by $M_w = (2/3)\log_{10} M_0 - 6.07$ (with $M_0$ in N·m) (Level A) [D37-B24], [D37-B69].

### 5.1.7 Energy partition; radiation patterns

The energy radiated by an earthquake partitions between P, S, and surface waves according to the source mechanism and propagation path (Level A) [D37-B72], [D37-B69]. For a double-couple source, the far-field P-wave displacement is proportional to $\sin 2\theta \cos\phi$ and S-wave to $\cos 2\theta \cos\phi$ in spherical coordinates centered on the fault — the **radiation patterns** that produce the characteristic four-lobed amplitude distributions on focal-mechanism beachballs (Level A) [D37-B72]. The energy partition depends on the takeoff angle and velocity structure: typically ~10% of radiated energy goes into P waves, ~65% into S waves, and ~25% into surface waves for shallow continental earthquakes, but the partition varies strongly with depth and mechanism (Level B) [D37-B72], [D37-B69]. The **stress drop** $\Delta\sigma = C \mu D / L$ (where $C$ is a geometric constant ~2–7, $D$ slip, $L$ fault dimension) controls the high-frequency content of the spectrum and is a key parameter in ground-motion prediction (Level B) [D37-B72], [D37-B69]. Radiation patterns are essential for understanding why some azimuths record large amplitudes while others are nodal — the basis of amplitude-based location and magnitude determination (Level B) [D37-B69].

## 5.2 Earth structure equations

### 5.2.1 Hydrostatic equilibrium: dP/dr = −ρg

The pressure distribution inside the Earth is governed by **hydrostatic equilibrium**, the balance between pressure gradient and gravity:

$$\frac{dP}{dr} = -\rho(r) g(r),$$

where $P$ is pressure, $\rho$ density, and $g(r) = G M(r)/r^2$ is gravitational acceleration at radius $r$ (Level A) [D37-B62], [D37-B58]. This equation, integrated from the surface ($P = 0$) to the center, gives the pressure profile $P(r) = \int_r^{R} \rho g\,dr'$ — approximately $P_{\text{CMB}} \approx 136$ GPa at the core–mantle boundary and $P_{\text{center}} \approx 364$ GPa at Earth's center (Level B, PREM values) [D37-B21], [D37-B62]. Hydrostatic equilibrium assumes the Earth is in static balance — valid for the fluid outer core and a good approximation for the solid mantle on geological timescales, but violated locally by dynamic topography, subduction, and convection (Level B) [D37-B63], [D37-B64]. The equation is the starting point for all Earth-model construction: combined with an equation of state $\rho = \rho(P,T)$ and temperature profile $T(r)$, it determines the density and pressure structure that seismic velocities must be consistent with (Level A) [D37-B21], [D37-B63].

### 5.2.2 Adiabatic temperature gradient

The temperature increase with depth in the convecting mantle is governed by the **adiabatic gradient** — the temperature change required to keep a parcel of mantle material at constant entropy as pressure increases:

$$\left(\frac{dT}{dr}\right)_{\text{ad}} = \frac{\alpha g T}{C_p},$$

where $\alpha$ is the thermal expansivity, $g$ gravity, $T$ temperature, and $C_p$ specific heat at constant pressure (Level A) [D37-B63], [D37-B62]. In the lower mantle this gives $\Gamma_{\text{ad}} \approx 0.3$–0.5 K/km, increasing temperature from ~1900 K at the top of the lower mantle to ~2600 K at the CMB (Level B, PREM values) [D37-B21], [D37-B63]. In the upper mantle the adiabatic gradient is ~0.5 K/km but the actual gradient is superadiabatic due to the thermal boundary layer at the lithosphere–asthenosphere boundary (Level B) [D37-B63], [D37-B64]. The adiabatic gradient is essential for distinguishing thermal boundary layers (where heat is conducted) from the convecting interior (where heat is advected) — the basis of mantle-convection theory (Level B) [D37-B63], [D37-B64]. Deviations from adiabaticity — subadiabatic in downwellings, superadiabatic in upwellings — drive the buoyancy forces that power convection (Level A) [D37-B63], [D37-B64].

### 5.2.3 Seismic velocity relations: V_p, V_s, bulk/shear moduli, Poisson's ratio

The seismic velocities $V_P$ and $V_S$ are related to the elastic moduli and density by $V_P = \sqrt{(K + 4\mu/3)/\rho}$ and $V_S = \sqrt{\mu/\rho}$ (Level A) [D37-B72]. Inverting these gives $\mu = \rho V_S^2$ and $K = \rho V_P^2 - 4\mu/3 = \rho(V_P^2 - 4V_S^2/3)$ (Level A) [D37-B72]. The **Poisson ratio** $\nu = (3K - 2\mu)/(2(3K + \mu)) = (V_P^2 - 2V_S^2)/(2(V_P^2 - V_S^2))$ measures the ratio of transverse to axial strain under uniaxial stress; typical mantle values $\nu \approx 0.25$–0.30 indicate a material that is neither incompressible ($\nu = 0.5$) nor cork-like ($\nu = 0$) (Level A) [D37-B55], [D37-B69]. These relations allow seismology to probe composition: e.g., the observed $V_P/V_S$ ratio in the lower mantle constrains the Fe content of bridgmanite and ferropericlase, while anomalies in the upper mantle constrain melt fraction and hydration (Level B) [D37-B65], [D37-B63]. The relations assume elastic isotropy; anisotropic media require the full stiffness tensor and produce direction-dependent velocities (Level A) [D37-B72], [D37-B73].

### 5.2.4 PREM governing equations; density profile

The **Preliminary Reference Earth Model (PREM)** is the standard spherically symmetric model of Earth's interior, providing radial profiles of density $\rho(r)$, $V_P(r)$, $V_S(r)$, pressure $P(r)$, temperature $T(r)$, and attenuation $Q(r)$ (Level B) [D37-B21]. PREM was constructed by simultaneously fitting: (i) normal-mode eigenfrequencies (free oscillations); (ii) travel-time data (body-wave and surface-wave); (iii) mass and moment-of-inertia constraints; (iv) tidal Love numbers; and (v) attenuation measurements — a multi-objective inversion for a laterally averaged Earth (Level B) [D37-B21], [D37-B71]. The density profile ranges from $\rho \approx 2.2$–2.9 g/cm³ in the crust and upper mantle, increasing to $\rho \approx 5.5$ g/cm³ at the CMB, jumping to $\rho \approx 9.9$ g/cm³ in the outer core, and reaching $\rho \approx 13.1$ g/cm³ at Earth's center (Level B, PREM values) [D37-B21]. The velocity profiles show the major discontinuities: Moho at ~35 km (continental) / ~7 km (oceanic), 410 and 660 km phase transitions in the transition zone, D″ at the base of the mantle, and the inner-core boundary at ~5150 km radius (Level B) [D37-B21], [D37-B69]. PREM is the reference against which all 3D heterogeneity is measured — tomographic models report perturbations relative to PREM (Level B) [D37-B38], [D37-B73].

### 5.2.5 Travel-time equation; ray parameter p = dT/dΔ

In a spherically symmetric Earth the travel time $T$ from source to receiver at epicentral distance $\Delta$ is determined by the velocity profile $V(r)$ through the ray parameter $p = dT/d\Delta = r\sin i/V$, which is conserved along the ray (Level A) [D37-B69], [D37-B71]. The travel time and distance are given by the integrals

$$T(p) = 2\int_{r_{\text{turn}}}^{R} \frac{\eta(r)}{\sqrt{\eta^2(r) - p^2}}\,\frac{dr}{r},\qquad \Delta(p) = 2\int_{r_{\text{turn}}}^{R} \frac{p}{\sqrt{\eta^2(r) - p^2}}\,\frac{dr}{r},$$

where $\eta(r) = r/V(r)$ is the spherical-earth factor and $r_{\text{turn}}$ is the turning-point radius where $\eta(r_{\text{turn}}) = p$ (Level A) [D37-B69], [D37-B71]. These integrals relate the observed travel-time curve $T(\Delta)$ to the velocity structure $V(r)$ — the foundation of the Herglotz–Wiechert inversion (§5.2.6) and of all travel-time tomography (§5.2.7) (Level A) [D37-B69], [D37-B73]. The ray parameter $p$ has units of s/radian (or s/km if $\Delta$ is in distance) and controls which depth range a ray samples: small $p$ (steep rays) sample deep structure, large $p$ (grazing rays) sample shallow structure (Level A) [D37-B69].

### 5.2.6 Herglotz–Wiechert inversion; tau-p transform

The **Herglotz–Wiechert inversion** is the classical method for determining the velocity profile $V(r)$ from the travel-time curve $T(\Delta)$: differentiating the travel-time equations with respect to $p$ yields the velocity at the turning point directly,

$$V(r_{\text{turn}}) = \left[\frac{1}{p}\frac{d\Delta}{dp}\right]_{r_{\text{turn}}}^{-1} \cdot \frac{1}{r_{\text{turn}}},$$

more precisely $V = \sqrt{\left(\frac{d\Delta}{dp}\right)^2 + \frac{1}{p^2}}/\left(\frac{d\Delta}{dp}\right)$ evaluated at the turning point (Level A) [D37-B69], [D37-B71]. The method requires the travel-time curve to be a single-valued function of distance — a condition violated in the presence of velocity inversions (low-velocity zones) or triplications, where multiple arrivals coexist and the inversion becomes ambiguous (Level A) [D37-B69], [D37-B71]. The **tau-p transform** ($\tau = T - p\Delta$) is the practical implementation: it converts the travel-time curve into intercept time vs ray parameter, linearizing the problem and making it robust to noise; the tau-p domain is also the natural representation for receiver-function and migration analysis (Level B) [D37-B69], [D37-B73]. Modern practice uses the tau-p transform for initial model building before full travel-time or waveform tomography (Level B) [D37-B73], [D37-B69].

### 5.2.7 Tomography equations: travel-time residual, Frechet derivatives

Seismic tomography linearizes the travel-time equation around a reference model $V_0$: the observed travel-time residual $\delta T = T_{\text{obs}} - T_{\text{calc}}(V_0)$ is related to velocity perturbations $\delta V$ by

$$\delta T = \int_{\text{ray}} \frac{\delta V}{V_0^2}\,ds = \int_{\text{ray}} s_0\,\delta s\,ds,$$

where $s_0 = 1/V_0$ is reference slowness and the integral is along the unperturbed ray path (Level A) [D37-B73], [D37-B69]. Discretizing the Earth into cells and the data into rays gives the linear system $\delta\mathbf{T} = \mathbf{G}\,\delta\mathbf{s}$ where $G_{ij}$ is the path length of ray $i$ through cell $j$ — the **Frechet derivative** matrix (Level A) [D37-B73]. The inversion for $\delta\mathbf{s}$ proceeds by damped least squares (§4.4.2), with regularization controlling smoothness; iterative ray tracing through the updated model accounts for ray-path perturbations (Level B) [D37-B73], [D37-B69]. Modern **adjoint tomography** computes the gradient $\nabla\Phi$ via two wavefield simulations (§4.4.3) instead of explicit Frechet derivatives, enabling full-waveform inversion at global scale (Level B) [D37-B39], [D37-B41]. The resolution of tomographic models is limited by ray coverage: well-sampled regions (subduction zones, mid-ocean ridges) achieve ~100 km resolution, while poorly sampled regions (southern hemisphere, deep lower mantle) have resolution of ~1000 km or worse (Level B) [D37-B38], [D37-B73].

## 5.3 Geomagnetic equations

### 5.3.1 Gauss's law for magnetism: ∇·B = 0

The geomagnetic field obeys **Gauss's law for magnetism**, $\nabla\cdot\mathbf{B} = 0$ — there are no magnetic monopoles, so field lines are continuous and closed (Level A) [D37-B60], [D37-B61]. This constraint means the field can be expressed as the curl of a vector potential $\mathbf{B} = \nabla\times\mathbf{A}$ or, in current-free regions (the mantle, crust, and atmosphere above the core), as the gradient of a scalar potential $\mathbf{B} = -\nabla V$ (§5.3.2) (Level A) [D37-B60], [D37-B74]. The divergence-free condition is exact for the geomagnetic field — unlike the gravity field, which has sources (mass), the magnetic field's only sources are electric currents confined to the core and crust (Level A) [D37-B60], [D37-B61]. This mathematical property is what makes spherical-harmonic analysis of the geomagnetic field so clean: the field is fully described by the scalar potential $V$, expandable in spherical harmonics with coefficients determined by surface observations (Level A) [D37-B60], [D37-B74].

### 5.3.2 Scalar potential representation: B = −∇V

In the electrically insulating mantle and at the Earth's surface, $\nabla\times\mathbf{B} = 0$ (no currents), so the field derives from a scalar potential: $\mathbf{B} = -\nabla V$ with $\nabla^2 V = 0$ (Laplace's equation) in the source-free region (Level A) [D37-B60], [D37-B74]. The potential is expanded in spherical harmonics:

$$V(r,\theta,\varphi) = a\sum_{l=1}^{L}\sum_{m=0}^{l}\left(\frac{a}{r}\right)^{l+1}\left[g_l^m\cos(m\varphi) + h_l^m\sin(m\varphi)\right]P_l^m(\cos\theta),$$

where $a$ is Earth's radius, $g_l^m$ and $h_l^m$ are the Gauss coefficients, $P_l^m$ are associated Legendre functions, and $L$ is the truncation degree (Level A) [D37-B60], [D37-B74]. The coefficients are determined by least-squares fitting to observations of the three field components $X$ (north), $Y$ (east), $Z$ (down) at magnetic observatories and satellites (Level B) [D37-B105], [D37-B120]. The dipole terms ($l=1$) dominate: $g_1^0 \approx -29,500$ nT describes the axial dipole, while higher degrees describe the non-dipole field (Level B) [D37-B105], [D37-B60]. The potential representation is the foundation of all geomagnetic field models — IGRF, WMM, and research models — which provide the reference field for navigation, space-weather forecasting, and paleomagnetic studies (Level B) [D37-B105], [D37-B106].

### 5.3.3 Spherical harmonic expansion of geomagnetic field

The spherical-harmonic expansion separates the geomagnetic field into degrees $l$ (spatial scale) and orders $m$ (azimuthal structure): degree $l$ corresponds to wavelength $\sim 2\pi a/(l+1/2)$, so $l=1$ is the dipole (wavelength ~40,000 km), $l=2$ quadrupole (~20,000 km), etc. (Level A) [D37-B60], [D37-B74]. The energy in each degree $W_l = \sum_m [(g_l^m)^2 + (h_l^m)^2]$ typically decreases with $l$ as a power law $W_l \propto l^{-\nu}$ with $\nu \approx 2$–3 for the core field, indicating a turbulent dynamo spectrum (Level B) [D37-B60], [D37-B61]. The crustal field contributes significantly at degrees $l > 15$ ($\lambda < 2500$ km), where satellite and airborne surveys resolve magnetic anomalies from crustal rocks — the basis of crustal magnetic anomaly interpretation (§7.4.9) (Level B) [D37-B61], [D37-B105]. The spherical-harmonic framework also separates **internal** (core+crust) and **external** (ionospheric/magnetospheric) sources through the radial dependence: internal sources produce fields decaying as $r^{-(l+1)}$, external sources as $r^l$ — allowing clean separation of the main field from external disturbances (Level A) [D37-B60], [D37-B74].

### 5.3.4 Geodynamo induction equation: ∂B/∂t = ∇×(u×B) + η∇²B

The geomagnetic field is generated by the **geodynamo** — the self-sustaining magnetic field produced by the motion of electrically conducting fluid in Earth's liquid outer core (Level A) [D37-B60], [D37-B61]. The governing equation is the **induction equation**, derived from Maxwell's equations and Ohm's law in a moving conductor:

$$\frac{\partial\mathbf{B}}{\partial t} = \nabla\times(\mathbf{u}\times\mathbf{B}) + \eta\nabla^2\mathbf{B},$$

where $\mathbf{u}$ is the fluid velocity, $\eta = 1/(\mu_0\sigma)$ is the magnetic diffusivity, and $\sigma$ is the electrical conductivity (Level A) [D37-B60], [D37-B61]. The first term on the right is the **advection/stretching** term — fluid motion amplifies and reorganizes the field; the second is the **diffusion** term — magnetic field decays through ohmic dissipation (Level A) [D37-B60], [D37-B61]. The magnetic Reynolds number $Rm = UL/\eta$ measures the ratio of advection to diffusion: for the outer core $U \sim 10^{-4}$–$10^{-3}$ m/s, $L \sim 10^6$ m, $\eta \sim 1$–2 m²/s, giving $Rm \sim 100$–1000 — strongly supercritical, meaning advection dominates and dynamo action is efficient (Level B) [D37-B60], [D37-B61]. The induction equation is mathematically analogous to the vorticity equation in fluid dynamics — both describe the interplay of advection and diffusion — which is why geodynamo theory borrows heavily from turbulence theory (Level A) [D37-B60], [D37-B76].

### 5.3.5 Cowling's anti-dynamo theorem; Parker dynamo wave

**Cowling's anti-dynamo theorem** (1934) states that a steady, axisymmetric magnetic field cannot be maintained by dynamo action — at least one of the field or flow must break axisymmetry (Level A) [D37-B60]. This theorem is proved by considering the induction equation in cylindrical coordinates and showing that the poloidal and toroidal field components cannot sustain each other without non-axisymmetric structure (Level A) [D37-B60]. The resolution is that Earth's dynamo is inherently **non-axisymmetric**: the flow in the outer core is turbulent and three-dimensional, and the field it generates has significant non-axisymmetric components (Level B) [D37-B60], [D37-B61]. The **Parker dynamo wave** is the simplest model of dynamo action: differential rotation (the $\Omega$-effect) shears poloidal field into toroidal field, while helical convection (the $\alpha$-effect) regenerates poloidal field from toroidal — producing oscillatory, migrating dynamo waves analogous to sunspot cycles (Level B) [D37-B60], [D37-B61]. Mean-field dynamo theory formalizes this through the $\alpha$-$\Omega$ decomposition, but the real geodynamo is more complex — requiring full magnetohydrodynamic (MHD) simulations to capture (Level B) [D37-B60], [D37-B61].

### 5.3.6 Secular variation equation; jerks

The geomagnetic field changes slowly with time — **secular variation** — primarily due to fluid motion at the core–mantle boundary (CMB) (Level A) [D37-B60], [D37-B61]. The secular variation is described by the time derivative of the Gauss coefficients $\dot{g}_l^m, \dot{h}_l^m$, which are determined by the radial magnetic field at the CMB through the **secular variation equation**:

$$\dot{g}_l^m = -\frac{2l+1}{a} \int_{\text{CMB}} B_r\,Y_l^m\,d\Omega \cdot \frac{1}{\mu_0} \cdot \frac{1}{l+1},$$

schematically relating the surface field change to the CMB field and its advection by core flow (Level A for the structure; Level B for the exact coefficients) [D37-B60], [D37-B74]. The dominant secular variation is **westward drift** — the non-dipole field pattern drifts westward at ~0.2°/year, interpreted as advection of field structure by core flow (Level B) [D37-B60], [D37-B61]. **Geomagnetic jerks** are abrupt changes in the secular-variation rate — sudden accelerations or decelerations of field change — first identified in 1970 and now recognized as a global phenomenon recurring every ~2–3 years (Level B) [D37-B60], [D37-B121]. Jerks are thought to originate from hydromagnetic waves or flow accelerations at the top of the core, and their study is an active area of geomagnetic research (Level B) [D37-B60], [D37-B121]. Secular variation is the primary observable constraint on core flow — geomagnetic data assimilation uses surface field observations to infer CMB flow patterns (Level B) [D37-B60], [D37-B61].

### 5.3.7 Paleomagnetic inclination formula: tan I = 2 tan λ

The inclination $I$ of the geomagnetic field — the angle between the field vector and the horizontal plane — depends on geographic latitude $\lambda$ through the **dipole formula**

$$\tan I = 2\tan\lambda,$$

for a centered axial dipole field (Level A) [D37-B60], [D37-B61]. This relation is the foundation of paleomagnetism: when rocks acquire a **remanent magnetization** aligned with the ambient field at the time of formation, they record the paleolatitude — the latitude at which the rock formed — through the inclination of the remanence (Level B) [D37-B61], [D37-B60]. The factor of 2 arises from the radial dependence of the dipole field: $B_r \propto 2\cos\theta/r^3$ and $B_\theta \propto \sin\theta/r^3$, giving $\tan I = B_r/(-B_\theta) = 2\cot\theta = 2\tan\lambda$ (Level A) [D37-B60]. Deviations from the dipole formula — the **virtual geomagnetic pole (VGP)** scatter — record non-dipole field structure and secular variation; averaged over thousands of samples the VGP converges to the true paleomagnetic pole (Level B) [D37-B61]. The inclination formula is used to reconstruct continental positions: matching paleomagnetic inclinations between now-separated continents constrains their relative latitudes at the time of magnetization — a key test of continental drift and plate tectonics (Level B) [D37-B10], [D37-B61].

---

## Worked examples (Part 5A)

**Example 5.A — PREM pressure at the core–mantle boundary.** Integrating hydrostatic equilibrium $dP/dr = -\rho g$ through the mantle with mean density $\bar\rho \approx 4.5$ g/cm³ and $g \approx 10$ m/s² over the mantle thickness $h \approx 2900$ km: $P_{\text{CMB}} \approx \bar\rho g h = (4500\ \mathrm{kg/m^3})(10\ \mathrm{m/s^2})(2.9\times10^6\ \mathrm{m}) \approx 1.3\times10^{11}\ \mathrm{Pa} = 130$ GPa. *Unit check:* kg/m³·m/s²·m = kg/(m·s²) = Pa — correct. *Interpretation:* the simple estimate gives ~130 GPa vs PREM's 136 GPa — within 5% — confirming that hydrostatic equilibrium plus a reasonable density profile reproduces the pressure structure; the difference reflects the actual density stratification (Level A for the equation; Level B for the numerical agreement) [D37-B21], [D37-B62].

**Example 5.B — Geodynamo magnetic Reynolds number.** For the outer core: characteristic velocity $U \sim 5\times10^{-4}$ m/s (from geomagnetic secular variation and core-flow models), length scale $L \sim 2\times10^6$ m (outer-core thickness), magnetic diffusivity $\eta = 1/(\mu_0\sigma)$ with $\sigma \approx 3\times10^5$ S/m (liquid iron alloy at core conditions): $\eta = 1/[(4\pi\times10^{-7})(3\times10^5)] \approx 2.65$ m²/s. Then $Rm = UL/\eta = (5\times10^{-4})(2\times10^6)/2.65 \approx 380$. *Unit check:* m/s·m / (m²/s) dimensionless — correct. *Interpretation:* $Rm \gg 1$ confirms the outer core is a highly supercritical dynamo — advection dominates diffusion by nearly three orders of magnitude — consistent with efficient field generation and the observed geomagnetic field strength of ~25–65 µT at the surface (Level B for the parameter values; Level A for the definition) [D37-B60], [D37-B61].

**Example 5.C — Paleomagnetic inclination at 30°N paleolatitude.** For a rock that formed at paleolatitude $\lambda = 30°$N: $\tan I = 2\tan 30° = 2(0.5774) = 1.1547$ → $I = \arctan(1.1547) \approx 49.1°$. *Unit check:* angle in degrees — correct. *Interpretation:* a rock now at the equator but with remanent inclination $I \approx 49°$ must have formed at ~30°N paleolatitude — the basis of apparent-polar-wander and continental-drift reconstruction (Level A for the formula; Level B for the application) [D37-B61], [D37-B10].

**Example 5.D — Ray parameter for a P-wave turning at 600 km depth.** For a ray turning at radius $r_t = 6371 - 600 = 5771$ km with velocity there $V \approx 10.5$ km/s: $\eta_t = r_t/V_t = 5771/10.5 \approx 550$ s. A ray with $p = 500$ s/rad turns slightly deeper; the travel-time integral gives $T$ of order $5$–$6\times10^{2}$ s at $\Delta \approx 60°$ for typical mantle velocities (consistent with observed teleseismic P arrivals of ~9–10 min. *(Corrected 2026-11-25 per ERRATA-01 N4: original "T ≈ 400 s … ~8–9 min" was internally inconsistent.)* *Unit check:* $\eta = r/V$ in km/(km/s) = s; $p$ in s/rad (radians dimensionless) — consistent. *Interpretation:* the ray parameter directly controls sampling depth — this is why different epicentral distances probe different mantle layers (Level A) [D37-B69], [D37-B71].

**Figure 5.A — description.** Three-panel schematic accompanying Ch. 5.1–5.3. Panel (a): Earth cross-section showing P and S ray paths through the mantle and core, with the S-wave shadow zone (~103°–143°) and P-wave shadow zone (~105°–140°) labeled, and turning points marked for rays sampling the upper, transition-zone, and lower mantle. Panel (b): geodynamo schematic — cutaway of Earth's outer core showing helical convection (α-effect) and differential rotation (Ω-effect) generating toroidal and poloidal field components, with field lines emerging at the surface as the dipole field. Panel (c): spherical-harmonic degree spectrum — bar chart of geomagnetic energy $W_l$ vs degree $l$ showing the steep decline from dipole dominance at $l=1$ to crustal-field dominance at $l>15$, with a power-law fit $W_l \propto l^{-2.5}$ for the core field.

---

## SESSION CONTINUITY RECORD

```
DOCUMENT ID:            PHYS-D37
INSTALLMENT:            07
DATE:                   2026-11-24
STATUS:                 COMPLETE — Part 5 Part A finished; Part 5 partial
WORDS THIS INSTALLMENT: ~5,500 (wc -w 2026-11-24)
CUMULATIVE WORDS:       ~43,500 (Inst-01..07; recorded in 00_metadata.json)

SECTION COVERAGE THIS INSTALLMENT:
  Part 5 Ch. 5.1 — Elastic wave equations (5.1.1–5.1.7):
    Navier's equation, stress-strain relation, Hooke's law,
    Lamé parameters, Helmholtz decomposition (5.1.1);
    P-wave and S-wave equations, V_P=√((λ+2μ)/ρ),
    V_S=√(μ/ρ), bulk/shear moduli, Poisson ratio (5.1.2);
    Rayleigh wave secular function, Love wave dispersion
    relation, surface-wave dispersion and tomography
    (5.1.3); free-oscillation eigenvalue problem, spheroidal
    vs toroidal modes, mode classification by n and l,
    mode splitting by rotation/ellipticity (5.1.4);
    attenuation, complex moduli, Q factor, constant-Q
    model, velocity dispersion/Kramers–Kronig, scattering
    vs absorption (5.1.5); moment tensor, double-couple
    mechanism, scalar seismic moment, M_w relation,
    waveform inversion, CLVD/isotropic components (5.1.6);
    energy partition P/S/surface waves, radiation patterns,
    stress drop, amplitude variations with azimuth (5.1.7)
  Part 5 Ch. 5.2 — Earth structure equations (5.2.1–5.2.7):
    hydrostatic equilibrium dP/dr=−ρg, pressure profile,
    PREM pressure values at CMB and center (5.2.1);
    adiabatic temperature gradient, thermal boundary layers,
    superadiabatic vs adiabatic regimes (5.2.2);
    seismic velocity–modulus relations, Poisson ratio,
    composition constraints from V_P/V_S (5.2.3);
    PREM construction, multi-objective inversion, density
    and velocity profiles, reference-model role (5.2.4);
    travel-time equation, ray parameter p=dT/dΔ, spherical-
    earth factor η=r/V, turning points (5.2.5);
    Herglotz–Wiechert inversion, tau-p transform, velocity
    inversions and triplications limitations (5.2.6);
    tomography equations, travel-time residual, Frechet
    derivatives, damped least squares, adjoint tomography,
    resolution limits (5.2.7)
  Part 5 Ch. 5.3 — Geomagnetic equations (5.3.1–5.3.7):
    Gauss's law ∇·B=0, no magnetic monopoles, current-free
    regions (5.3.1); scalar potential B=−∇V, Laplace equation,
    spherical harmonic expansion with Gauss coefficients
    g_l^m, h_l^m (5.3.2); spherical harmonic degree spectrum,
    internal vs external source separation, crustal field
    at high degrees (5.3.3); geodynamo induction equation
    ∂B/∂t=∇×(u×B)+η∇²B, magnetic Reynolds number, advection
    vs diffusion (5.3.4); Cowling's anti-dynamo theorem,
    axisymmetry breaking, Parker dynamo wave, α-Ω mechanism,
    mean-field theory (5.3.5); secular variation equation,
    westward drift, geomagnetic jerks, core-flow
    inference from surface data (5.3.6); paleomagnetic
    inclination tan I=2tan λ, virtual geomagnetic pole,
    continental-drift reconstruction (5.3.7)

WORKED EXAMPLES ADDED:
  5.A — PREM pressure at CMB: P≈ρgh≈130 GPa vs PREM 136 GPa
        (within 5%; hydrostatic equilibrium validated)
  5.B — Geodynamo magnetic Reynolds number: Rm≈380 for
        U=5×10⁻⁴ m/s, L=2×10⁶ m, η≈2.65 m²/s — strongly
        supercritical dynamo confirmed
  5.C — Paleomagnetic inclination: λ=30°N → I≈49.1° —
        basis of apparent-polar-wander reconstruction
  5.D — Ray parameter: η=r/V≈550 s at 600 km depth turning
        point; p controls sampling depth (A for math, B for
        numerical values)

FIGURES ADDED:
  Figure 5.A — three-panel schematic: P/S ray paths with
               shadow zones and turning points; geodynamo
               α-Ω mechanism; geomagnetic spherical-harmonic
               degree spectrum

NEW BIBLIOGRAPHY KEYS FIRST CITED IN THIS INSTALLMENT:
  B10 (Wegener), B11 (Holmes — via geodynamics context),
  B21 (Dziewonski & Anderson PREM), B24 (Abe & Kanamori
  M_w), B55 (Jaeger), B58 (Gutenberg Physics of Earth's
  Interior), B61 (Merrill et al.), B105 (IGRF), B106 (WMM),
  B120 (BGS observatories), B121 (NOAA NCEI) — several
  already cited in prior installments (B21, B24, B38, B39,
  B40, B41, B52, B55, B57, B60, B61, B62, B63, B64, B65,
  B68, B69, B71, B72, B73, B74, B76, B96, B105)

CROSS-REFERENCES CREATED: D11 (electromagnetism — induction
equation), D36 (space physics — geomagnetic storms), D17
(GR — none needed here)

UNRESOLVED RESEARCH QUESTIONS (carried + new):
  All carried questions from Inst-06 remain open. New:
  geomagnetic jerk triggering mechanism remains debated
  (hydromagnetic waves vs core-flow acceleration); the
  exact composition of the outer core (light-element
  budget) is flagged for Part 10 treatment; the separation
  of scattering vs intrinsic attenuation in Q models is
  an active research problem.

KNOWN ERRORS REQUIRING REVIEW: none

EXACT NEXT GENERATION TASK: Write PHYS-D37-Inst-08.md —
  Part 5 Chs. 5.4–5.5 completing Part 5 (~4,500–5,000 words
  planned; 18 leaf topics). Ch. 5.4 Gravity and geodesy
  equations (5.4.1–5.4.9): Newton's law, gravitational
  potential, gravity vector with centrifugal term,
  geopotential W=V+Φ, spherical harmonic gravity field
  C_lm/S_lm, geoid height/Stokes's formula, Bouguer/free-air
  anomalies/isostatic equilibrium, satellite orbit
  perturbations/J2, Earth tide equations/tidal potential,
  precession/nutation/polar motion equations. Ch. 5.5 Fluid
  dynamics equations (5.5.1–5.5.10): primitive equations,
  geostrophic balance, Ekman layer/transport/pumping,
  thermal wind, Rossby wave dispersion/beta-plane,
  baroclinic instability/Eady growth, ENSO recharge
  oscillator, tidal equations, Darcy's law/groundwater/
  poroelasticity, equation catalog table. Include worked
  examples with real numbers and unit checks, figure
  descriptions, Level A–E evidence tags, and cite only keys
  in plan/BIBLIOGRAPHY.md. After completion update
  00_metadata.json and TOC actual-word mapping.
```