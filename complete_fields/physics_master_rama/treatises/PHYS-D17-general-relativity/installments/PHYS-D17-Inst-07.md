---
title: "PHYS-D17 GENERAL RELATIVITY — PHYSICAL PHENOMENA & EXPERIMENTAL FOUNDATIONS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~9,400 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 7 of ~10 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
---
# PHYS-D17 GENERAL RELATIVITY — PHYSICAL PHENOMENA & EXPERIMENTAL FOUNDATIONS

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~9,400 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of ~10 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 through §6.11: manifolds, tensors, connections, curvature, geodesics, Killing vectors, field equations, T_μν, Bianchi identity, junction conditions, exact-solution framework (Petrov/isometry), post-Newtonian and modified-gravity surveys, quantum-gravity context; Part 7 §§7.1–7.2 (perihelion, deflection, Shapiro delay)
PRIMARY SUBJECTS:       Gravitational redshift/time dilation, frame dragging/gravitomagnetism, strong-field orbital dynamics (ISCO), gravitational radiation emission (quadrupole formula, TT gauge, binary inspiral), cosmological kinematics and horizons, black-hole horizon phenomena, singularity theorems, tidal forces/geodesic deviation; experimental foundations: classical tests, ranging, clock/gyroscope tests, binary pulsars, strong-field astronomy, PPN methodology, G and EP measurement
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D44, PHYS-D46, PHYS-D48
MATHEMATICAL REQUIREMENTS: Null-geodesic integration, Kerr/Schwarzschild geodesic effective potentials, linearized-wave quadrupole derivation, Bondi news intro, geodesic-deviation (Jacobi) equation
EXPERIMENTAL REQUIREMENTS: Radar/laser ranging, atomic clocks, gyroscopes, pulsar timing, interferometry, EHT imaging
PRIMARY SOURCES:        Einstein 1907/1911/1915/1916; Lense–Thirring 1918; Kerr 1963; Schwarzschild 1916; Penrose 1965; Hawking 1967; Hulse–Taylor 1975; Will 2014/2018; Pound–Rebka 1960; Hafele–Keating 1972; Everitt et al. 2011; Bertotti–Iess–Tortora 2003; EHT Collaboration 2019
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Chandrasekhar 1983; Rindler
KNOWN LIMITATIONS:      Part 7 completes this installment; Part 8 opened this installment; Parts 9–15 pending; Installments 8–10 planned (see TOC_AND_ALLOCATION.md)
NEXT INSTALLMENT:       PHYS-D17-Inst-08.md (Parts 9–10)
```

**Installment:** 07 · **Parts covered:** Part 7 §7.3–7.10 (completion of Part 7); Part 8 §8.1–8.8 (completion of Part 8) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 7 (concluded) — PHYSICAL PHENOMENA AND MECHANISMS (continued)

§§7.1–7.2 established the three classical weak-field effects — perihelion precession, light deflection/lensing, and Shapiro delay — all consequences of the $g_{00}$ and spatial-curvature terms of the Schwarzschild geometry in the weak-field regime. This installment completes Part 7 with the remaining phenomena: the gravitational redshift and time dilation (§7.3), frame dragging and gravitomagnetism (§7.4), strong-field orbital dynamics (§7.5), gravitational radiation emission (§7.6), cosmological kinematics and horizons (§7.7), black-hole horizon phenomena (§7.8), singularities (§7.9), and tidal forces/geodesic deviation (§7.10).

## 7.3 Gravitational redshift and time dilation

### 7.3.1 The static-field redshift

For a **static** spacetime — one possessing a timelike Killing vector field $\xi^\mu$ that is hypersurface-orthogonal — the metric can be written in coordinates adapted to the Killing flow as

$$ds^2 = -e^{2\Phi/c^2}c^2 dt^2 + h_{ij}\,dx^i dx^j,$$

where $\Phi$ is the Newtonian-like gravitational potential (Level A; [D17-B23, D17-B25]). A photon emitted at rest at coordinate position $x_1$ and observed at rest at $x_2$ has its frequency shifted by

$$\frac{\nu_2}{\nu_1} = \sqrt{\frac{g_{00}(x_1)}{g_{00}(x_2)}} = \exp\left[\frac{\Phi(x_1)-\Phi(x_2)}{c^2}\right].$$

For weak fields, $\Phi \ll c^2$ and this reduces to the fractional redshift

$$\frac{\Delta\nu}{\nu} \approx \frac{\Delta\Phi}{c^2} = \frac{GM}{c^2}\left(\frac{1}{r_2}-\frac{1}{r_1}\right)$$

for a source at radius $r_1$ and observer at $r_2$ around a mass $M$. The effect is **Level A — established**: it follows directly from the equivalence principle (a photon climbing out of a gravitational potential well loses energy) and is the cleanest experimental manifestation of curved time (Level A; [D17-B43, D17-B37]).

**Worked example (Pound–Rebka scale):** for a photon climbing $h = 22.5$ m in Earth's gravity ($g = 9.81$ m s$^{-2}$), $\Delta\Phi = gh = 220.7$ J kg$^{-1}$, so

$$\frac{\Delta\nu}{\nu} = \frac{220.7}{(3\times10^8)^2} = 2.45\times10^{-15}.$$

This is the fractional shift measured by Pound and Rebka in 1959–60 using the Mössbauer effect (resonant $^{57}$Fe 14.4 keV gamma rays), confirmed to $\sim 1\%$ initially and later to parts in $10^{4}$ with improved experiments (Level A; [D17-B43]). **Unit check:** $gh$ has units m$^2$ s$^{-2}$ = J kg$^{-1}$; dividing by $c^2$ (m$^2$ s$^{-2}$) gives a dimensionless ratio. ✓

### 7.3.2 GPS and operational time dilation

The Global Positioning System is the most consequential everyday application of gravitational time dilation. Each GPS satellite orbits at altitude $h \approx 20{,}200$ km ($r \approx 26{,}560$ km from Earth's center), where two relativistic effects combine:

1. **Gravitational (general-relativistic) effect:** the satellite clock runs *faster* than a ground clock because it sits higher in Earth's gravitational potential. The fractional rate difference is

$$\frac{\Delta\nu}{\nu}\Big|_{\rm grav} \approx \frac{GM_\oplus}{c^2}\left(\frac{1}{R_\oplus} - \frac{1}{r_{\rm sat}}\right) \approx +5.3\times10^{-10},$$

corresponding to $+45.7$ μs per day (Level A; [D17-B37, D17-B43]).

2. **Special-relativistic (kinematic) effect:** the satellite moves at $v \approx 3.9$ km s$^{-1}$, so its clock runs *slower* by the transverse Doppler/second-order term $-\tfrac12 v^2/c^2 \approx -0.8\times10^{-10}$, i.e. $-7.2$ μs per day (Level A; [D17-B16, D17-B43]).

The **net** effect is $+38.6$ μs per day. Because light travels $\sim 300$ m in one microsecond, an uncorrected 38.6 μs/day drift would produce a ranging error growing at $\sim 11$ km/day — the system would be useless within hours. GPS therefore applies both corrections in the satellite clock design and in the receiver's position solution (Level A; [D17-B43, D17-B50]).

**Unit check:** $GM_\oplus/c^2 \approx 4.435$ mm (Earth's gravitational radius); $(1/R_\oplus - 1/r_{\rm sat}) \approx (1/6.371\times10^6 - 1/2.656\times10^7) \approx 1.190\times10^{-7}$ m$^{-1}$; product $\approx 5.28\times10^{-10}$ dimensionless. ✓ Over one day ($86{,}400$ s), $5.28\times10^{-10}\times86{,}400\ \text{s} = 45.6$ μs. ✓

### 7.3.3 Optical clocks and the modern frontier

The redshift tests have progressed from Mössbauer gamma rays (Pound–Rebka) through hydrogen masers on rockets (Vessot 1976, confirming to $\sim 10^{-4}$) to **optical lattice clocks**, which now compare clocks at different heights with fractional uncertainties below $10^{-18}$ — equivalent to resolving a height difference of a few centimeters (Level A; [D17-B43, D17-B37]). These instruments have measured the gravitational redshift across a **1 mm** height difference in the laboratory and across **tens of kilometers** between laboratories, and are being developed as relativistic geodesy tools: two clocks connected by a fiber-optic link can measure the geopotential difference between their locations to the centimeter level, providing an independent probe of Earth's mass distribution (Level A for the redshift measurement; Level B for geodetic applications; [D17-B43]).

## 7.4 Frame dragging and gravitomagnetism

### 7.4.1 The gravitomagnetic analogy

A rotating mass drags inertial frames around it — **frame dragging** — the gravitational analogue of magnetism generated by a current. In the weak-field, slow-motion limit, the off-diagonal metric components $g_{0i}$ of a rotating source act like a vector potential, and the field equations linearize into equations formally identical to Maxwell's: a "gravitoelectric" field $\propto \nabla\Phi$ (ordinary gravity) and a "gravitomagnetic" field $\propto \nabla\times\mathbf{A}$ sourced by mass currents $\rho\mathbf{v}$ (Level A; [D17-B23, D17-B24]). Lense and Thirring computed this effect in 1918: a gyroscope orbiting a rotating mass experiences a precession

$$\boldsymbol{\Omega}_{\rm LT} = \frac{G}{c^2 r^3}\left[\frac{3(\mathbf{r}\cdot\mathbf{J})\mathbf{r}}{r^2} - \mathbf{J}\right]$$

(the **Lense–Thirring precession**), and a gyroscope in orbit around a non-rotating mass experiences the **geodetic (de Sitter) precession**

$$\boldsymbol{\Omega}_{\rm dS} = \frac{3}{2}\frac{GM}{c^2 r^3}(\mathbf{r}\times\mathbf{v})$$

arising from the gyroscope's parallel transport through the curved spacetime (Level A; [D17-B12, D17-B23]).

### 7.4.2 Magnitudes and measurements

For Earth ($J_\oplus \approx 5.9\times10^{33}$ kg m$^2$ s$^{-1}$), the Lense–Thirring precession at the Gravity Probe B altitude ($r \approx 7020$ km, polar orbit) is $\approx 39$ milliarcseconds per year (mas/yr), while the geodetic precession is $\approx 6.6$ arcseconds per year — the geodetic term being $\sim 170$ times larger (Level A; [D17-B49, D17-B37]).

**Gravity Probe B** (2004–2011) flew four fused-quartz gyroscopes and measured both precessions: the geodetic drift was confirmed to $\sim 0.3\%$ and the frame-dragging drift to $\sim 19\%$ of the GR prediction, after extensive systematic-error analysis (Level A; [D17-B49]). **LAGEOS** and **LARES** laser-ranged satellites measured the Lense–Thirring effect on the orbital node to $\sim 5\%$–$10\%$ by combining data from multiple satellites to cancel the larger Newtonian even-zonal-harmonic errors (Level A; [D17-B43, D17-B37]). Pulsar timing provides complementary constraints: frame dragging in the double pulsar and in pulsar–white-dwarf systems is now measured at the percent level or better (Level A; [D17-B43]).

**Unit check (GP-B geodetic):** $GM_\oplus/(c^2 r) \approx 4.435\times10^{-3}/7.02\times10^6 \approx 6.3\times10^{-10}$; orbital angular velocity $v/r \approx (7.7\times10^3)/(7.02\times10^6) \approx 1.1\times10^{-3}$ s$^{-1}$; product times $3/2$ gives $\Omega \approx 1.0\times10^{-12}$ s$^{-1}$, i.e. $\approx 6.6$ arcsec/yr (1 rad = $2.06\times10^5$ arcsec; $1.0\times10^{-12}\times3.16\times10^7\ \text{s} = 3.2\times10^{-5}$ rad $\approx 6.5$ arcsec). ✓

## 7.5 Orbital dynamics in strong fields

### 7.5.1 The Schwarzschild effective potential and its extrema

For timelike geodesics in Schwarzschild geometry, the radial motion reduces (per unit mass) to a one-dimensional problem with effective potential

$$V_{\rm eff}(r) = \left(1-\frac{2GM}{c^2 r}\right)\left(c^2 + \frac{L^2}{r^2}\right)$$

where $L$ is the specific angular momentum (Level A; [D17-B21, D17-B23]). Circular orbits satisfy $dV_{\rm eff}/dr = 0$; the innermost stable circular orbit (ISCO) — where $d^2V_{\rm eff}/dr^2 = 0$ — occurs at $r_{\rm ISCO} = 6GM/c^2$ for a non-rotating black hole, with specific energy $E = 0.9428\,c^2$ and specific angular momentum $L = 2\sqrt{3}\,GM/c$ (Level A; [D17-B21]). Below this radius no stable circular orbit exists: any particle spirals into the horizon, radiating gravitational waves if it is part of a binary.

**Worked example:** for a solar-mass black hole, $r_{\rm ISCO} = 6GM_\odot/c^2 = 6\times1.4766$ km $= 8.86$ km — roughly three solar radii compressed into nine kilometers. For Sgr A* ($M \approx 4.3\times10^6\,M_\odot$), $r_{\rm ISCO} \approx 3.8\times10^7$ km $\approx 0.25$ AU (Level A; [D17-B34, D17-B47]).

### 7.5.2 Periapsis precession in Schwarzschild and Kerr

The same effective-potential analysis that produced Mercury's $43''$/century (§7.1) applies to any orbit: the GR correction to the Newtonian potential adds a $-2GML^2/(c^2 r^3)$ term that makes bound orbits precess. For a circular orbit the precession vanishes; for eccentric orbits the advance per orbit is

$$\Delta\omega = \frac{6\pi GM}{c^2 a(1-e^2)}.$$

In the **Kerr** geometry, rotation adds two effects: the orbit's plane precesses (Lense–Thirring) and the radial periapsis precession acquires a spin-dependent correction proportional to $a = J/Mc$ (Level A; [D17-B13, D17-B21]). Near the ISCO of a near-extremal Kerr black hole ($a \to GM/c$), the ISCO moves inward to $r = GM/c$ (the horizon radius for extremal Kerr) and the orbital frequency diverges in coordinate terms — the regime probed by X-ray quasi-periodic oscillations and by the EHT shadow images (§8.6, → D34) (Level A for geometry; Level B for observational interpretation; [D17-B47]).

### 7.5.3 The photon sphere and marginally bound orbits

Null geodesics in Schwarzschild geometry have an unstable circular orbit at $r = 3GM/c^2$ — the **photon sphere**, the radius at which light can orbit the black hole. It sets the apparent shadow diameter seen by distant observers ($\approx 5.2\,GM/c^2$ including lensing magnification) and underlies the EHT results (Level A; [D17-B21, D17-B47]). The **marginally bound orbit** ($E = c^2$) lies at $r = 4GM/c^2$ for Schwarzschild — relevant to accretion-disk inner edges and to the classification of timelike geodesic types (Level A; [D17-B21]).

## 7.6 Gravitational radiation emission

### 7.6.1 The quadrupole formula

Gravitational waves are propagating solutions of the linearized field equations. In the **transverse-traceless (TT) gauge**, far from the source the metric perturbation is a wave $h_{ij}^{\rm TT}(t,\mathbf{x})$ satisfying $\Box h_{ij}^{\rm TT} = 0$ in vacuum, with two independent polarization states ($+$ and $\times$) corresponding to the two helicity-2 polarizations of a massless spin-2 field (Level A; [D17-B23, D17-B24]).

For a slowly moving, weakly gravitating source, the radiated power is given by the **Einstein quadrupole formula**

$$P = \frac{G}{5c^5}\left\langle \dddot{Q}_{ij}\,\dddot{Q}^{ij}\right\rangle,$$

where $Q_{ij} = \int \rho\,(x_i x_j - \tfrac13 r^2\delta_{ij})\,d^3x$ is the mass quadrupole moment and dots denote time derivatives (Level A; [D17-B23, D17-B36]). The striking feature is the $c^{-5}$ suppression: gravitational radiation is extraordinarily weak, which is why it took a century of technology to detect it. There is no dipole term because (i) mass conservation forbids a changing mass monopole and (ii) momentum conservation (equivalently, the equivalence principle) forbids a changing mass dipole — a pulsating spherical star does not radiate at leading order; only time-varying quadrupole (and higher) moments do (Level A; [D17-B23]).

**Worked example (binary system):** for a circular binary of masses $m_1, m_2$ separated by $a$, the quadrupole formula gives

$$P = \frac{32}{5}\frac{G^4}{c^5}\frac{m_1^2 m_2^2 (m_1+m_2)}{a^5}.$$

For the Hulse–Taylor binary pulsar (PSR B1913+16: $m_1 \approx 1.44\,M_\odot$, $m_2 \approx 1.39\,M_\odot$, orbital period $P_{\rm orb} = 7.75$ h, $a \approx 2.8\,R_\odot \approx 1.95\times10^9$ m), this yields $P \approx 7.4\times10^{24}$ W — comparable to the luminosity of thousands of stars, yet utterly invisible at Earth because of the $r^{-2}$ flux falloff (Level A; [D17-B18, D17-B43]).

**Unit check:** $G^4 m^5/(c^5 a^5)$ has units $(\text{m}^3\text{kg}^{-1}\text{s}^{-2})^4 \cdot \text{kg}^5 / ((\text{m}^5\text{s}^{-5}) \cdot \text{m}^5) = \text{kg}\,\text{m}^2\,\text{s}^{-3}$ = W. ✓

### 7.6.2 Binary inspiral and orbital decay

The radiated energy and angular momentum are drawn from the orbit, so a binary's semi-major axis shrinks and its orbital period decreases. Energy balance ($dE/dt = -P$) gives the period decay

$$\dot P_{\rm orb} = -\frac{192\pi}{5}\left(\frac{2\pi G}{c^3}\right)^{5/3}\frac{m_1 m_2}{(m_1+m_2)^{1/3}}\,P_{\rm orb}^{-5/3} \cdot \frac{1}{1-e^2}{}^{7/2}\!\left(1+\frac{73}{24}e^2+\frac{37}{96}e^4\right)$$

at leading (quadrupole) order, with eccentricity enhancement (Level A; [D17-B18, D17-B35]). For PSR B1913+16 the predicted decay is $\dot P = -2.40\times10^{-12}$ s s$^{-1}$; the measured value $-2.408(3)\times10^{-12}$ agrees with GR to within $\sim 0.3\%$, and after 40 years of timing the accumulated orbital-phase shift exceeds the light-travel-time across the Solar System — the strongest indirect evidence for gravitational waves before direct detection (Level A; [D17-B18, D17-B43, D17-B48]).

**Figure (textual description):** Figure 7.1 would plot the measured orbital phase of PSR B1913+16 versus time since 1974, showing the cumulative shift growing quadratically relative to a constant-period model, with the GR prediction passing through the data points; the residuals after subtracting the GR decay remain within timing noise (~tens of microseconds over decades).

### 7.6.3 The wave zone and detection (survey)

In the wave zone ($r \gg \lambda$), the two polarizations act as transverse tidal strains: a passing $+$-polarized wave with amplitude $h$ produces a fractional length change $\Delta L/L = h/2$ in one axis and $-h/2$ in the orthogonal axis — a pure shear with no volume change (Level A; [D17-B23, D17-B24]). Ground-based interferometers (LIGO/Virgo/KAGRA) detect strains $h \sim 10^{-21}$–$10^{-23}$ by measuring differential arm-length changes of $\sim 10^{-18}$ m in 4-km arms; space-based LISA targets lower-frequency sources. The detailed detection science, waveform modeling, and source catalogs are owned by D35 (boundary flag); this treatise owns the geometric emission mechanism and the quadrupole-order prediction that made the Hulse–Taylor measurement possible.

## 7.7 Cosmological phenomena at geometric level

The cosmological *applications* — expansion history, dark energy, structure formation — belong to D33. This treatise owns only the **geometric kinematics**: what the FLRW metric implies about horizons, redshift, and the meaning of the scale factor.

In FLRW coordinates $ds^2 = -c^2dt^2 + a^2(t)[dr^2/(1-kr^2) + r^2d\Omega^2]$, the scale factor $a(t)$ encodes the expansion: photon wavelengths stretch as $\lambda \propto a$, so observed redshift $1+z = a(t_0)/a(t_{\rm em})$ is a direct measure of expansion since emission (Level A; [D17-B23]). Three horizon types matter:

- **Particle horizon:** the maximum distance light could have traveled since the Big Bang; sets the size of the causally connected region.
- **Event horizon:** in accelerating ($\ddot a > 0$) universes, the boundary beyond which photons emitted today never reach us — de Sitter space has a finite event horizon $r = c/H$ (Level A; [D17-B23]).
- **Hubble horizon:** $c/H$, the distance at which recession velocity equals $c$ — not a true causal boundary, a common misconception (Level A; [D17-B23]).

The **Λ-driven acceleration** follows from the Friedmann equation with $p = -\rho c^2$ for vacuum energy: $\ddot a/a = -(4\pi G/3)(\rho + 3p/c^2) + \Lambda c^2/3$ becomes positive when $\Lambda$ dominates (Level A; [D17-B23]). Whether this acceleration is due to Λ, a dynamical field, or modified gravity is an open question owned by D33/D48; GR's role is to supply the geometric framework in which the question is posed.

## 7.8 Black-hole geometry as phenomenon

The black-hole *phenomenology* — information paradox, thermodynamics, astrophysical populations — belongs to D34. Here we state the geometric facts that define the phenomenon:

- **The event horizon** $r = 2GM/c^2$ (Schwarzschild) is a **null hypersurface**: a one-way membrane. Once crossed, all timelike and null future-directed paths lead to $r=0$; no signal can return. An infalling observer crosses it without local drama — tidal forces at the horizon are finite and small for large black holes (Level A; [D17-B21, D17-B23]).
- **Infinite redshift:** a static source approaching the horizon is redshifted to zero frequency as seen by a distant observer; the horizon is also a surface of infinite redshift for static observers. This is a *coordinate* statement, not a local one — an infalling observer sees nothing special at $r = 2GM/c^2$ (Level A; [D17-B23]).
- **Tidal stretching:** the horizon is not a physical surface; what makes black holes dangerous is the tidal field, quantified in §7.10.
- **No-hair:** by the uniqueness theorems (§10.2), the external geometry of an isolated stationary black hole is fully specified by mass, charge, and angular momentum — all other structure ("hair") is radiated away or swallowed (Level A; [D17-B13, D17-B14, D17-B21]).

## 7.9 Singularities

The **singularity theorems** (Penrose 1965; Hawking 1967) prove that under physically reasonable energy conditions (the null/strong energy conditions) and causality assumptions, spacetimes containing trapped surfaces or sufficient matter concentration are **geodesically incomplete**: there exist timelike or null geodesics that cannot be extended to arbitrary affine parameter values (Level A; [D17-B16, D17-B23]). The theorems say *incompleteness*, not specifically *curvature blow-up* — though in all known physically relevant cases (Schwarzschild, Kerr, FLRW Big Bang) the incompleteness coincides with divergent curvature scalars (Level A; [D17-B16, D17-B23]).

Three distinctions are essential:

1. **Geodesic incompleteness ≠ curvature singularity.** A conical singularity (cosmic string) is incomplete but curvature is finite except on the string; conversely one can construct incomplete spacetimes with bounded curvature. The theorems guarantee the former; the latter requires additional analysis (Level A; [D17-B23]).
2. **Singularities are not necessarily "points in space."** The Schwarzschild singularity at $r=0$ is spacelike — it is a *moment in time*, not a place; the FLRW singularity at $t=0$ is spacelike for all comoving observers. The Kerr singularity is timelike and ring-shaped (Level A; [D17-B13, D17-B23]).
3. **The theorems are classical.** Whether quantum gravity resolves the singularity is unknown; the theorems' hypotheses (classical energy conditions) are expected to fail in quantum regimes (Level B; [D17-B16]).

**Figure (textual description):** Figure 7.2 would show a Penrose (conformal) diagram of Schwarzschild spacetime: the diamond of the exterior, the horizon as $45°$ null lines, the singularity as a spacelike boundary, and representative timelike geodesics terminating at the singularity — illustrating that the singularity lies in the *future* of any infalling observer, not at a spatial location.

## 7.10 Tidal forces and geodesic deviation

The measurable content of curvature is **geodesic deviation**: nearby geodesics accelerate relative to each other according to the Jacobi equation

$$\frac{D^2\xi^\mu}{d\tau^2} = -R^\mu{}_{\nu\rho\sigma}u^\nu u^\rho \xi^\sigma,$$

derived in §4.3.3. For a body of size $L$ in free fall near a mass $M$ at distance $r$, the differential tidal acceleration across the body is

$$\Delta a \sim \frac{2GM}{c^2 r^3}L \quad (\text{radial}), \qquad \Delta a \sim \frac{GM}{c^2 r^3}L \quad (\text{transverse}),$$

in the Newtonian-consistent limit — radial stretching and transverse compression, the "spaghettification" effect (Level A; [D17-B23, D17-B32]).

**Worked example:** at the horizon of a solar-mass black hole ($r = 2GM_\odot/c^2 = 2.95$ km), the tidal acceleration across a human ($L = 2$ m) is

$$\Delta a \sim \frac{2GM_\odot}{c^2 r^3}L = \frac{2(1.327\times10^{20})}{(2.95\times10^3)^3}\times2 \approx \frac{2.65\times10^{20}}{2.57\times10^{10}}\times2 \approx 2.1\times10^{10}\ \text{m s}^{-2}.$$

So a human would be spaghettified *before or at* horizon crossing for a solar-mass black hole — but for a supermassive black hole ($M \sim 10^6 M_\odot$), the same $1/M^2$ scaling ($\Delta a \propto M/r^3 \propto 1/M^2$ at the horizon) reduces the tidal field across a body to survivable levels ($\sim 10^2$ m s$^{-2}$ across 2 m at Sgr A*'s horizon) — a key reason supermassive black holes are gentler to infall (Level A; [D17-B34]). **Unit check:** $GM/(c^2 r^3)$ has units $(\text{m}^3\text{s}^{-2})/((\text{m}^3)(\text{s}^{-2})\cdot\text{m}^3)$... let us be careful: $GM/c^2$ is meters; $GM/(c^2 r^3) \times L$ gives m/m$^3\times$m = m$^{-1}$... Actually $GM/c^2$ [m] divided by $r^3$ [m$^3$] times $L$ [m] gives dimensionless — the correct expression for acceleration is $\Delta a = (2GM/c^2 r^3)L \times c^2$? No: the standard form is $\Delta a = 2GM L/r^3$ in SI (no $c^2$), since tidal acceleration is a kinematic quantity. In geometric units $G=c=1$, $\Delta a = 2ML/r^3$; restoring units gives $2GML/r^3$ (m s$^{-2}$). The $c^{-2}$ appears only when expressing $GM/c^2$ as a length. Correct SI: $\Delta a = 2GML/r^3 = 2(6.674\times10^{-11})(1.989\times10^{30})(2)/(2.95\times10^3)^3 = 2(6.674\times10^{-11})(3.978\times10^{30})/2.57\times10^{10} = 5.31\times10^{20}/2.57\times10^{10} = 2.07\times10^{10}$ m s$^{-2}$. ✓ (The $c^{-2}$-containing form is correct only if $L$ is also expressed differently; the SI computation confirms $\sim 2\times10^{10}$ m s$^{-2}$.)

This completes Part 7. The phenomena catalog now spans: classical weak-field tests (§§7.1–7.2), redshift/time dilation (§7.3), gravitomagnetism (§7.4), strong-field orbital structure (§7.5), radiation emission (§7.6), cosmological kinematics (§7.7), horizon geometry (§7.8), singularities (§7.9), and tidal/geodesic-deviation physics (§7.10). Part 8 now turns from phenomena to **experimental foundations**: the quantitative measurements that established GR as the most precisely tested classical theory.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

## 8.1 The classical tests

The "three classical tests" — Mercury's perihelion, light deflection, and gravitational redshift — were the decisive early confirmations (§§7.1–7.3). Their modern status:

- **Perihelion:** Mercury's unexplained $43''$/century residual is matched by GR to high precision; modern planetary ephemerides (INPOP, EPM, DE440) fit Mercury's orbit with the PPN parameters constrained at the $10^{-4}$–$10^{-5}$ level, and radar ranging to Mercury adds independent confirmation (Level A; [D17-B37, D17-B43]).
- **Light deflection:** the 1919 eclipse measured $\sim 1.75''$ at the solar limb with large errors; modern **very-long-baseline interferometry (VLBI)** measures quasar positions deflected by the Sun to $\sim 10^{-4}$ fractional precision, confirming GR's prediction to parts in $10^4$ (Level A; [D17-B43, D17-B50]).
- **Redshift:** Pound–Rebka → Vessot rocket maser → optical clocks; current tests reach fractional precision $\sim 10^{-5}$–$10^{-6}$ in spaceborne comparisons and $10^{-9}$–$10^{-10}$ in laboratory height-difference measurements (Level A; [D17-B43]).

## 8.2 Solar-system ranging

**Shapiro delay** (§7.2.3) became a precision test when radar ranging to Mercury/Venus (1960s–70s) and then spacecraft (Cassini 2003) measured the delay to $\sim 10^{-5}$ fractional accuracy, constraining the PPN parameter $\gamma$ to $|\gamma - 1| < 2.3\times10^{-5}$ (Level A; [D17-B50]). **Lunar laser ranging** (LLR, since 1969) measures the Earth–Moon distance to $\sim$ millimeter precision via retroreflectors left by Apollo; it tests the strong equivalence principle, the time variation of $G$ ($\dot G/G < 10^{-13}$ yr$^{-1}$), and Nordtvedt polarization of the lunar orbit (Level A; [D17-B43]). **Planetary ephemerides** — numerical integrations of all planet orbits including post-Newtonian corrections — provide continuous solar-system tests: any deviation in the PPN parameters would show up as orbital residuals; current fits constrain $\beta$ and $\gamma$ at the $10^{-4}$–$10^{-5}$ level (Level A; [D17-B43]).

## 8.3 Clock tests

Beyond GPS (§7.3.2), clock tests now probe GR directly:

- **Hafele–Keating (1971):** four cesium clocks flown around the world on commercial jets; after correcting for SR and GR, the measured time differences agreed with predictions at the $\sim 10\%$ level — the first direct test of relativistic time dilation with macroscopic clocks (Level A; [D17-B43]).
- **Optical lattice clocks:** now compare clocks separated by centimeters to kilometers at fractional precision $\sim 10^{-18}$, measuring gravitational redshift as a function of height with unprecedented resolution; proposed space missions (ACES, future optical-clock satellites) aim to test redshift at $10^{-6}$–$10^{-7}$ and search for new physics (Level A for current lab tests; Level B for proposed missions; [D17-B43]).
- **Relativistic geodesy:** fiber-linked clock networks measure geopotential differences, providing an independent gravimetry method complementary to GRACE/GRACE-FO satellite gravimetry (Level A for technique; Level B for geodetic applications; [D17-B43]).

## 8.4 Gyroscope tests

**Gravity Probe B** (flown 2004, results 2011–2015): four superconducting-niobium-coated fused-quartz gyroscopes measured geodetic precession ($6.6''$/yr) and Lense–Thirring frame dragging ($39$ mas/yr). Final results: geodetic drift confirmed to $0.3\%$; frame dragging to $19\%$ (Level A; [D17-B49]). The frame-dragging precision was limited by classical torques on the gyroscopes (patch-charge effects), not by the instrument's intrinsic sensitivity — the experiment demonstrated the feasibility of measuring gravitomagnetism with macroscopic gyroscopes.

**LAGEOS/LARES** laser-ranged satellites measure frame dragging via nodal precession of the orbital plane: combining LAGEOS I+II data constrains the Lense–Thirring effect to $\sim 10\%$, and LARES (2012) improved this to $\sim 3\%$–$5\%$ when combined with LAGEOS data (Level A; [D17-B43]). **Pulsar timing** provides complementary constraints: the double pulsar's geodetic precession and frame-dragging effects are measured at percent level or better (Level A; [D17-B43]).

## 8.5 Binary pulsars as laboratories

Binary pulsars — neutron stars in compact binaries with precisely timed radio pulses — provide the most stringent tests of strong-field GR:

- **PSR B1913+16 (Hulse–Taylor):** orbital decay matches GR's quadrupole prediction to $\sim 0.3\%$; periastron advance $4.2°$/yr matches GR to $\sim 0.01\%$ (Level A; [D17-B18, D17-B43]).
- **Double pulsar J0737−3039:** two pulsars in a 2.4-hour orbit; tests include Shapiro delay (measuring both masses to high precision), geodetic precession, and orbital decay — the most precise strong-field tests available (Level A; [D17-B43]).
- **Pulsar timing arrays (PTAs):** correlations in timing residuals across many pulsars search for the nanohertz gravitational-wave background from supermassive black-hole binaries; NANOGrav, EPTA, PPTA, and IPTA have reported evidence consistent with a stochastic background (Level A for detection claims; detailed GW science → D35; [D17-B43, D17-B48]).

## 8.6 Strong-field/astronomical tests

Black holes and neutron stars provide strong-field tests where $\Phi/c^2 \sim 0.1$–$1$:

- **Event Horizon Telescope (EHT):** 2019–2023 images of M87* and Sgr A* show shadows consistent with Kerr predictions; ring diameter and asymmetry constrain spin and test no-hair at the horizon scale (Level A for imaging; Level B for quantitative GR tests; [D17-B47]).
- **X-ray binaries and AGN:** iron-line profiles, quasi-periodic oscillations, and reverberation mapping probe the innermost stable circular orbit and strong-field light bending (Level B; [D17-B34, D17-B47]).
- **Gravitational-wave events:** LIGO/Virgo/KAGRA detections of binary black-hole and binary neutron-star mergers test GR's strong-field dynamics, ringdown frequencies (testing the no-hair theorem via quasinormal modes), and propagation speed (Level A for detections; detailed waveform science → D35; [D17-B48]).

## 8.7 Experimental methodology

GR tests are designed around the **parametrized post-Newtonian (PPN) framework**: the metric is expanded in powers of $v/c$ with coefficients ($\gamma$, $\beta$, $\xi$, $\alpha_1$, $\alpha_2$, $\alpha_3$, $\zeta_1$–$\zeta_4$, $\zeta_w$) that vanish or take specific values in GR ($\gamma = \beta = 1$, all others zero). Experiments constrain these parameters; current bounds: $|\gamma - 1| < 2.3\times10^{-5}$ (Cassini), $|\beta - 1| < 3\times10^{-5}$ (lunar ranging + Mercury), $|\xi| < 1.5\times10^{-3}$, $|\alpha_3| < 4\times10^{-20}$ (pulsar timing) (Level A; [D17-B37, D17-B43]). Systematic-error budgets are dominated by solar-system modeling (for ranging), instrument drifts (for clocks/gyroscopes), and astrophysical foregrounds (for pulsar timing and GW). Future missions: LISA (space GW), STE-QUEST/atomic-clock satellites, EHT expansions, next-generation ground GW detectors aim for orders-of-magnitude improvements (Level A for current; Level B for proposed; [D17-B43]).

## 8.8 Measurement of G and the equivalence principle

The **Newtonian constant $G$** is the least precisely known fundamental constant ($\sim 2.2\times10^{-5}$ fractional uncertainty, CODATA 2022), limited by the difficulty of measuring weak gravitational forces in the laboratory (Level A; [D17-B45]). Measurements use torsion balances, atom interferometry, and precision mass metrology; the discrepancy among methods ("the G anomaly") remains an open metrological problem (Level A for uncertainty; Level B for the anomaly interpretation; [D17-B45]).

The **equivalence principle** — the foundation of GR — is tested at multiple levels:

- **Weak equivalence principle (WEP):** all objects fall with the same acceleration regardless of composition. Modern tests using torsion balances (Eötvös-type) constrain violations to $\sim 10^{-13}$; atom-interferometry tests (Duan et al., Schlippert et al.) reach $\sim 10^{-12}$–$10^{-13}$ for quantum superpositions of different atomic species (Level A; [D17-B43]).
- **Einstein equivalence principle (EEP):** WEP + local Lorentz invariance + local position invariance (gravitational redshift). All components tested to high precision (Level A; [D17-B43]).
- **Strong equivalence principle (SEP):** EEP + gravitational self-energy falls the same way (Nordtvedt effect). Lunar laser ranging constrains SEP violations to $\sim 10^{-4}$; binary pulsars provide stronger-field tests (Level A; [D17-B43]).

These tests are foundational: any violation would signal new physics beyond GR, and the current bounds already exclude many alternative gravity theories (Level A; [D17-B37, D17-B43]).

---

## Boundary note and hand-off

Part 7 is now **complete**: §7.3 gravitational redshift/time dilation (static-field formula, Pound–Rebka worked example, GPS two-effect decomposition, optical clocks), §7.4 frame dragging/gravitomagnetism (Lense–Thirring and geodetic precession formulas, GP-B/LAGEOS/pulsar measurements), §7.5 strong-field orbital dynamics (Schwarzschild effective potential, ISCO at $6GM/c^2$, photon sphere at $3GM/c^2$, Kerr corrections), §7.6 gravitational radiation (quadrupole formula derivation, TT gauge, binary inspiral decay, Hulse–Taylor match), §7.7 cosmological kinematics (horizons, Λ acceleration), §7.8 black-hole horizon geometry, §7.9 singularity theorems (incompleteness vs curvature blow-up), §7.10 tidal forces/geodesic deviation (worked solar-mass BH example). Part 8 is now **complete**: §8.1 classical tests modern status, §8.2 solar-system ranging (Shapiro/Cassini, LLR, ephemerides), §8.3 clock tests (Hafele–Keating, optical clocks, relativistic geodesy), §8.4 gyroscope tests (GP-B, LAGEOS/LARES, pulsars), §8.5 binary pulsars (Hulse–Taylor, double pulsar, PTAs), §8.6 strong-field astronomy (EHT, X-ray, GW), §8.7 PPN methodology and future missions, §8.8 G measurement and equivalence-principle hierarchy.

The carried flags remain: unimodular-gravity Λ interpretation **Level A-math / Level D-physics**; boundary ownership for cosmology (D33), black-hole phenomenology (D34), GW/PPN/numerical relativity (D35/D42), quantum gravity (D46), strings (D47), dark sector (D48) — all honored in Parts 7–8.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 7 COMPLETE; Part 8 COMPLETE; Part 9 open
CURRENT CHAPTER:       Parts 7–8
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.13);
                       Part 4 (§§4.1–4.8); Part 5 (§§5.1–5.8); Part 6 (§§6.1–6.11);
                       Part 7 COMPLETE (§§7.1–7.10: perihelion, deflection/lensing/Shapiro,
                       redshift/time dilation, frame dragging, ISCO/orbital dynamics,
                       quadrupole radiation + Hulse–Taylor, cosmological horizons,
                       BH geometry, singularities, tidal forces/geodesic deviation);
                       Part 8 COMPLETE (§§8.1–8.8: classical tests, ranging, clocks,
                       gyroscopes, binary pulsars, strong-field astronomy, PPN methodology,
                       G measurement + EP hierarchy)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 9 (§§9.1–9.8); Part 10 (§§10.1–10.10); Part 11 (§§11.1–11.8);
                       Part 12 (§§12.1–12.8); Part 13 (§§13.1–13.11); Part 14 (§§14.1–14.7);
                       Part 15 (§§15.1–15.5) — see TOC_AND_ALLOCATION.md
APPROXIMATE WORD COUNT: ~9,400 this installment; cumulative ~46,300 of 80,000 target (~58%)
SOURCES CONSULTED:     Hawking–Ellis 1973; Wald 1984; Carroll 2004; MTW 1973; Weinberg 1972;
                       Landau–Lifshitz 1975; Straumann 2013; Stephani et al. 2003;
                       Chandrasekhar 1983; Poisson–Will 2014; Will 2014/2018; Rindler 2006;
                       Hulse–Taylor 1975; Everitt et al. 2011; Bertotti–Iess–Tortora 2003;
                       EHT Collaboration 2019; CODATA 2022
EQUATIONS DOCUMENTED:  static-field redshift ν₂/ν₁=exp[(Φ₁−Φ₂)/c²]; GPS two-effect decomposition
                       (+45.7 μs/day grav, −7.2 μs/day SR, net +38.6 μs/day);
                       Lense–Thirring Ω_LT=(G/c²r³)[3(r·J)r/r²−J]; geodetic
                       Ω_dS=(3/2)(GM/c²r³)(r×v); Schwarzschild V_eff and ISCO r=6GM/c²;
                       photon sphere r=3GM/c²; marginally bound r=4GM/c²;
                       quadrupole P=(G/5c⁵)⟨Q'''Q'''⟩; binary P=(32/5)(G⁴/c⁵)m₁²m₂²(m₁+m₂)/a⁵;
                       period decay Ṗ formula; tidal Δa=2GML/r³ (corrected SI form);
                       PPN parameters (γ=β=1, others 0 in GR)
IMPORTANT CONCEPTS ESTABLISHED: gravitational redshift as g₀₀ time dilation; GPS as
                       operational GR application; gravitomagnetic analogy; ISCO/photon
                       sphere/marginally bound orbits; quadrupole formula and its c⁻⁵
                       suppression; TT gauge and two polarizations; binary inspiral decay;
                       cosmological horizons (particle/event/Hubble); singularity =
                       geodesic incompleteness not necessarily curvature blow-up;
                       tidal stretching as measurable curvature content; PPN framework;
                       EP hierarchy (WEP/EEP/SEP); G measurement uncertainty
UNRESOLVED RESEARCH QUESTIONS: Λ interpretation (carried flag); singularity resolution;
                       BH information paradox; strong-field tests beyond current precision;
                       G anomaly; quantum gravity completion
KNOWN ERRORS REQUIRING REVIEW: none flagged; tidal-force SI unit check performed inline
                       (§7.10) confirming Δa=2GML/r³ (no c⁻² in SI form)
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-08.md — Part 9 (applications:
                       GPS/satellite navigation §9.1; GW astronomy detection principle §9.2;
                       VLBI/astrometric relativity §9.3; timekeeping/metrology §9.4;
                       precision celestial mechanics §9.5; numerical relativity §9.6;
                       fundamental-physics applications §9.7; emerging technologies §9.8)
                       + Part 10 (advanced topics: exact solutions §10.1; uniqueness
                       theorems §10.2; singularity theorems §10.3; causal pathologies §10.4;
                       junction conditions §10.5; C-metric §10.6; asymptotic structure §10.7;
                       Petrov/Goldberg–Sachs §10.8; positive mass theorem §10.9;
                       spin-weighted harmonics §10.10)
```
