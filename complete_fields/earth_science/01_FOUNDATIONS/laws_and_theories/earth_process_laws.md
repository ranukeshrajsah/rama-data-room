---
id: ES-FOUND-005
title: "Process Laws: Seismology, Glaciology, Sediment Transport, Soils, Sea Level, and Climate Feedbacks"
department: Earth Sciences
authoring_agent: AG-W2C
date: 2026-11-24
status: first_pass
evidence_notes: |
  First-pass encyclopedia of quantitative process laws used in seismology,
  glaciology, sedimentology/geomorphology, soil physics, sea-level science,
  biogeochemistry, and climate dynamics. Each entry gives the mathematical
  form, assumptions, applications, and evidence status.
corpus_id: earth_science
corpus_path: complete_fields/earth_science/01_FOUNDATIONS/laws_and_theories/earth_process_laws.md
document_type: document
last_reviewed: 2026-11-24
---

# Process Laws in Earth Science






## Scope

This file collects the quantitative, process-specific laws that operationalize
geological and geophysical hypotheses: seismic wave propagation and
scattering, earthquake scaling, glacier flow, sediment transport, landscape
evolution, soil-water retention, sea-level response, carbon cycling, and
climate feedbacks. These laws are distinct from the universal principles
of `physical_chemical_laws.md` and the geological principles of
`geological_principles_and_laws.md`.

---

## 1. Seismic Wave Theory

### 1.1 Snell's law for seismic waves
- **Expression**: At a boundary between media with wave velocities v₁ and
  v₂:

  \[
  \frac{\sin i}{\sin r} = \frac{v_1}{v_2}
  \]

  where i is the angle of incidence and r is the angle of refraction,
  both measured from the normal to the interface. This is identical in
  form to optical Snell's law but applies to P-waves, S-waves, and
  surface waves in heterogeneous elastic media.
- **Applications**: Seismic refraction and reflection surveys,
  travel-time tomography, locating earthquake hypocenters, imaging
  subsurface structure.
- **Assumptions**: Planar interfaces at local scale; homogeneous layers;
  frequencies much lower than interface roughness wavelength.
- **Evidence status**: Established (exact for piecewise-homogeneous
  elastic media).

### 1.2 Acoustic impedance contrast
- **Expression**: Acoustic impedance Z = ρv, where ρ is density (kg m⁻³)
  and v is wave velocity (m s⁻¹). Z has units of kg m⁻² s⁻¹ (Rayl ×10⁶).
  Reflection and transmission coefficients at a normal-incidence
  interface between media 1 and 2:

  \[
  R = \frac{Z_2 - Z_1}{Z_2 + Z_1}, \qquad T = \frac{2Z_1}{Z_1 + Z_2}
  \]

  where R is the pressure reflection coefficient (dimensionless), T is
  the transmission coefficient. For oblique incidence, Zoeppritz
equations govern partitioned P-SV and SH energy.
- **Applications**: Seismic stratigraphy, amplitude-versus-offset (AVO)
  analysis, hydrocarbon exploration, crustal imaging.
- **Evidence status**: Established (exact within elastic theory).

### 1.3 Seismic attenuation
- **Expression**: Amplitude decays exponentially with distance and time:

  \[
  A(r, t) = A_0 \frac{1}{r} e^{-\alpha r} e^{-\omega t / Q}
  \]

  where r is distance (m), α is the absorption coefficient (m⁻¹), ω is
  angular frequency (s⁻¹), Q is the quality factor (dimensionless), and
  A₀ is initial amplitude. Q = 2π × (energy stored)/(energy lost per
  cycle) — high Q means low attenuation.
- **Applications**: Estimating anelastic structure of the mantle and
  crust, constraining temperature and melt fraction, ground-motion
  prediction.
- **Limitations**: Q is frequency-dependent; scattering vs. intrinsic
  absorption are difficult to separate.
- **Evidence status**: Established framework; Q values are empirical.

---

## 2. Earthquake Scaling Laws

### 2.1 Gutenberg–Richter frequency-magnitude relation
- **Expression**: The cumulative number of earthquakes N with magnitude
  ≥ M in a region per unit time:

  \[
  \log_{10} N(\geq M) = a - bM
  \]

  or equivalently N(M) = 10^(a−bM). Here M is local magnitude (or
  moment magnitude M_w), a is a region-specific constant, and b is
  typically ~1.0 globally (independent of region, scale, or fault type
  within uncertainty).
- **Physical origin**: Emergent from self-similar fault scaling and
  critical dynamics — no single physical mechanism is universally
  accepted.
- **Applications**: Seismic hazard assessment, maximum expected
  earthquake estimation, earthquake statistics.
- **Limitations**: Magnitude saturation (M_w preferred over M_L),
  incompleteness at small magnitudes, deviations at very large M
  (characteristic earthquakes), temporal clustering.
- **Evidence status**: Established empirical law.

### 2.2 Omori's law (aftershock decay)
- **Expression**: The rate of aftershocks n(t) decays as:

  \[
  n(t) = \frac{K}{(t + c)^p}
  \]

  where K is a productivity constant, c is a small time offset (s or
  days), p is typically ~1.0 (range 0.8–1.5), and t is time since the
  mainshock.
- **Applications**: Aftershock forecasting, seismic hazard updates after
  mainshocks, earthquake clustering models.
- **Evidence status**: Established empirical law; mechanism (stress
  redistribution, rate-and-state friction) partially understood.

### 2.3 Seismic moment and moment magnitude
- **Expression**: Scalar seismic moment:

  \[
  M_0 = \mu A D
  \]

  where μ is shear modulus (Pa, ~3×10¹⁰ Pa for crust), A is rupture area
  (m²), and D is average slip (m). Moment magnitude:

  \[
  M_w = \frac{2}{3} \log_{10} M_0 - 6.07
  \]

  with M₀ in N·m.
- **Physical origin**: M₀ measures the total elastic energy released —
  more physically fundamental than amplitude-based magnitudes.
- **Applications**: Earthquake size characterization, stress drop
  estimation, tsunami warning (M_w correlates with seafloor
  displacement).
- **Evidence status**: Established.

### 2.4 Stress drop scaling
- **Expression**: Static stress drop:

  \[
  \Delta \sigma = C \mu \frac{D}{L}
  \]

  where L is characteristic rupture dimension (m), C is a geometric
  constant (~1–10 depending on fault geometry and assumed crack model).
  Typical crustal stress drops: 0.1–10 MPa.
- **Evidence status**: Established as a measurable quantity; values
  are empirical and model-dependent.

---

## 3. Glacier and Ice Sheet Flow Laws

### 3.1 Glen's flow law
- **Origin/history**: J.F. Glen (1955), from laboratory deformation
  experiments on ice.
- **Expression**: Strain rate ε̇ (s⁻¹) as a function of stress τ (Pa):

  \[
  \dot{\epsilon} = A \tau^n
  \]

  where A is a temperature-dependent rate factor (Pa⁻ⁿ s⁻¹) and n ≈ 3
  for ice (range 2–4). Temperature dependence is captured in A via
  an Arrhenius relation: A = A₀ exp(−Q/RT), where Q ≈ 60–115 kJ mol⁻¹
  is activation energy, R = 8.314 J mol⁻¹ K⁻¹.
- **Applications**: Ice-sheet modeling, glacier velocity prediction,
  ice-core interpretation.
- **Limitations**: n and A vary with ice fabric, temperature, and
  stress regime; anisotropic ice requires tensor formulation.
- **Evidence status**: Established (laboratory + field validated).

### 3.2 Shallow ice approximation
- **Expression**: For ice thickness h (m), surface slope ∇h, and ice
  viscosity η (Pa·s):

  \[
  \mathbf{q} = -2 \frac{\rho_i g h^3}{5 A} (\nabla h)^2 \nabla h
  \]

  where ρ_i ≈ 917 kg m⁻³ is ice density, g ≈ 9.81 m s⁻², and the
  factor accounts for Glen's law integration through the thickness.
  This assumes horizontal stress dominates over vertical.
- **Applications**: Ice-sheet flow modeling, glacier mass balance,
  sea-level projections.
- **Limitations**: Fails near grounding lines, ice streams, and
  steep terrain where longitudinal stresses matter.
- **Evidence status**: Established approximation; widely used.

### 3.3 Shallow shelf / membrane stress approximation
- **Expression**: For floating ice shelves, the depth-averaged momentum
  balance includes membrane stresses:

  \[
  \nabla \cdot (2 \eta \dot{\boldsymbol{\epsilon}} h) - \rho_i g h \nabla z_b = \boldsymbol{\tau}_a - \boldsymbol{\tau}_w
  \]

  where η is effective viscosity, ε̇ is strain rate tensor, z_b is bed
  elevation, τ_a is air stress, τ_w is water stress.
- **Applications**: Ice-shelf stability, calving, buttressing of
  grounded ice.
- **Evidence status**: Established framework; rheology and boundary
  conditions remain uncertain.

---

## 4. Sediment Transport Laws

### 4.1 Exner equation
- **Origin/history**: Exner (1925), building on earlier sediment
  continuity concepts.
- **Expression**: Conservation of sediment mass:

  \[
  \frac{\partial \eta_b}{\partial t} + \frac{1}{1 - \lambda_p} \nabla \cdot \mathbf{q}_s = 0
  \]

  where η_b is bed elevation change (m), λ_p is bed porosity
  (dimensionless, ~0.3–0.5), and **q**_s is volumetric sediment flux
  per unit width (m² s⁻¹).
- **Assumptions**: Sediment density uniform; no bedrock erosion term;
  bed porosity constant.
- **Applications**: River aggradation/degradation, coastal evolution,
  reservoir sedimentation, delta progradation.
- **Evidence status**: Established (exact conservation statement).

### 4.2 Stream power law
- **Expression**: River incision rate as a function of stream power:

  \[
  \frac{\partial z}{\partial t} = -K A^m S^n + U
  \]

  where z is elevation (m), K is erodibility (units depend on m, n),
  A is drainage area (km² or m² — proxy for discharge), S is channel
  slope (m m⁻¹), and U is rock uplift rate (m s⁻¹). Common values:
  m/n ≈ 0.5, n ≈ 1.
- **Physical origin**: Incision rate proportional to available energy
  for sediment transport; area scaling reflects discharge scaling.
- **Applications**: Landscape evolution modeling, tectonic uplift
  estimation from river profiles, knickpoint migration.
- **Limitations**: Threshold effects (no incision below critical
  stream power), sediment supply effects, detachment vs. transport
  limited regimes.
- **Evidence status**: Established empirical law; widely calibrated.

### 4.3 Bagnold bedload transport
- **Expression**: immersed-weight sediment transport rate:

  \[
  q_* = \frac{q_s}{(s - 1) g d} \propto \left(\tau_* - \tau_{*c}\right)^{3/2}
  \]

  where q_s is volumetric transport rate per unit width (m² s⁻¹),
  s = ρ_s/ρ is submerged specific gravity (~1.65 for quartz), g is
  gravity (m s⁻²), d is grain size (m), τ_* = τ/((ρ_s − ρ)gd) is the
  Shields stress, and τ_{*c} is the critical Shields stress (~0.03–0.06
  for turbulent flow).
- **Applications**: Bedload transport in rivers, coastal sediment
  movement, aeolian transport analog.
- **Evidence status**: Established empirical law; coefficients are
  site-specific.

### 4.4 Meyer-Peter Müller (1948)
- **Expression**: Bedload transport rate:

  \[
  q_* = 8 (\tau_* - \tau_{*c})^{3/2}
  \]

  where τ_{*c} ≈ 0.047. This is the most widely used bedload formula
  in river engineering.
- **Evidence status**: Established empirical relation from flume
  experiments.

### 4.5 Engelund-Hansen (1967)
- **Expression**: Total load (bedload + suspended load):

  \[
  q_* = 0.05 C_f^{-1} \theta^{5/2}
  \]

  where θ is the dimensionless shear stress (Shields parameter), and
  C_f is a friction factor. Applies to dune-covered beds in sand-bed
  rivers.
- **Evidence status**: Established empirical relation.

---

## 5. Soil-Water Retention

### 5.1 Van Genuchten model
- **Origin/history**: M.Th. van Genuchten (1980).
- **Expression**: Volumetric water content θ (m³ m⁻³) as function of
  matric potential ψ (m, head units) or pressure head h (m):

  \[
  \theta(h) = \theta_r + \frac{\theta_s - \theta_r}{\left[1 + |\alpha h|^n\right]^{1 - 1/n}}
  \]

  where θ_r is residual water content, θ_s is saturated water content,
  α (m⁻¹) and n (dimensionless) are soil-specific fitting parameters.
- **Assumptions**: S-shaped retention curve; homogeneous soil; equilibrium
  conditions.
- **Applications**: Unsaturated flow modeling (Richards equation),
  infiltration, groundwater recharge, vadose zone transport.
- **Evidence status**: Established empirical model; parameters are
  site-specific.

### 5.2 Richards equation
- **Expression**: Flow in unsaturated porous media:

  \[
  \frac{\partial \theta}{\partial t} = \nabla \cdot \left[K(\theta) \nabla (\psi + z)\right]
  \]

  where K(θ) is unsaturated hydraulic conductivity (m s⁻¹, function of
  water content), ψ is matric potential head (m), and z is elevation
  head (m).
- **Evidence status**: Established (extension of Darcy's law to
  unsaturated flow).

---

## 6. Sea-Level Response

### 6.1 Equilibrium vs. nonequilibrium response
- **Concept**: Sea level responds to forcings (ice melt, thermal
  expansion, tectonics) on different timescales. "Equilibrium" response
  assumes the ocean adjusts instantly to the forcing; "nonequilibrium"
  response acknowledges that ocean dynamics, ice-sheet dynamics, and
  solid-Earth deformation take time.
- **Expression (equilibrium sea level)**: For a change in ocean basin
  volume V_basin and ocean volume V_ocean:

  \[
  \Delta \text{SL} = \frac{\Delta V_{\text{ocean}} - \Delta V_{\text{basin}}}{A_{\text{ocean}}}
  \]

  where A_ocean is ocean surface area.
- **GIA correction**: Observed sea-level rise includes a GIA component
  (rebound changes basin volume) that must be subtracted to isolate
  climate-driven components.
- **Evidence status**: Established framework; quantitative projections
  are model-dependent.

---

## 7. Carbon Cycle Principles

### 7.1 Reservoir-flux framework
- **Concept**: The carbon cycle is governed by fluxes F_i (Pg C yr⁻¹)
  among reservoirs R_i (Pg C). At quasi-steady state:

  \[
  \frac{dR_i}{dt} = \sum_j F_{j \to i} - \sum_j F_{i \to j}
  \]

  Atmosphere-ocean exchange is parameterized by gas-exchange velocity
  k (m d⁻¹): F = k·A·(C_surface − C_equilibrium).
- **Reservoir sizes** (approximate, pre-industrial):
  atmosphere ~600 Pg C, ocean ~38,000 Pg C, land vegetation ~550 Pg C,
  soils ~1,500 Pg C, sediments/rocks ~10⁷–10⁸ Pg C.
- **Human perturbation**: Fossil fuel combustion and land-use change add
  ~10 Pg C yr⁻¹ to the atmosphere; ~25% is absorbed by the ocean,
  ~30% by land.
- **Evidence status**: Established observational framework; flux
  estimates have uncertainties of 10–20%.

### 7.2 Ocean carbonate chemistry
- **Expression**: CO₂ dissolution:

  \[
  \text{CO}_2 + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3
  \rightleftharpoons \text{H}^+ + \text{HCO}_3^- \rightleftharpoons 2\text{H}^+ + \text{CO}_3^{2-}
  \]

  Ocean acidification: rising atmospheric CO₂ lowers surface-ocean pH
  by ~0.1 units since pre-industrial (pH 8.2 → 8.1).
- **Evidence status**: Established chemistry; biological impacts are
  active research.

---

## 8. Climate Feedback Theory

### 8.1 Feedback framework
- **Expression**: Climate response to forcing F (W m⁻²):

  \[
  \Delta T = \frac{F}{\lambda}
  \]

  where λ is the climate feedback parameter (W m⁻² K⁻¹). λ = λ₀ + Σλ_i
  where λ_i are individual feedback contributions (water vapor, ice
  albedo, clouds, lapse rate, surface albedo). If Σλ_i < 0, feedbacks
  are net positive (destabilizing).
- **Key feedbacks**:
  - Water vapor: + (warmer air holds more moisture, a greenhouse gas)
  - Ice-albedo: + (less ice → less reflection → more absorption)
  - Cloud: uncertain sign (high clouds warm, low clouds cool)
  - Lapse rate: − (tropical upper troposphere warms faster, reducing
    greenhouse effect)
  - Surface albedo (vegetation): uncertain sign
- **Evidence status**: Established framework; individual feedback
  magnitudes are model-dependent but water vapor and lapse rate are
  well constrained.

### 8.2 Climate sensitivity
- **Expression**: Equilibrium climate sensitivity (ECS):

  \[
  \text{ECS} = \frac{F_{2\times CO_2}}{-\lambda}
  \]

  where F₂ₓCO₂ ≈ 3.7 W m⁻² is the radiative forcing for doubled CO₂.
  Current best estimate: 2.5–4.0 K (likely range), with ~66% confidence
  interval.
- **Evidence status**: Established concept; ECS value remains uncertain
  (IPCC AR6 assessment).

---

## Cross-Cutting Relationships

| Law | Relates to | Key connection |
|---|---|---|
| Snell's law | Impedance contrast | Wave kinematics → boundary conditions |
| Gutenberg–Richter | Omori, seismic moment | Frequency-magnitude → aftershock decay → energy release |
| Glen's law | Shallow ice approximation | Constitutive law → integrated flow |
| Exner equation | Stream power, Meyer-Peter Müller | Conservation → transport formula → incision |
| Van Genuchten | Richards equation | Retention curve → flow equation |
| Equilibrium sea level | GIA | Forcing → isostatic correction |
| Carbon cycle | Climate feedbacks | Reservoir dynamics → radiative forcing |

---

## Open Questions

1. What controls the spatial and temporal variability of the
   Gutenberg–Richter b-value, and can it be predicted from fault-zone
   properties?
2. How do fracture networks in crystalline bedrock modify effective
   permeability and flow laws at the catchment scale?
3. What is the role of subglacial hydrology in regulating ice-sheet
   sliding velocity and marine ice-cliff instability?
4. Can sediment transport formulas be unified across gravel-bed,
   sand-bed, and mixed-load regimes, or are regime-specific calibrations
   fundamentally required?
5. What are the cloud feedbacks' true magnitude and sign, and how can
   they be constrained by observations?
6. How will ocean acidification interact with warming and deoxygenation
   to affect marine calcifiers and the biological carbon pump?

## Further Reading

- Aki, K. & Richards, P.G. (2002). *Quantitative Seismology*, 2nd ed.
  — wave theory, scaling laws, moment tensor.
- Kanamori, H. (1977). "The energy release in great earthquakes."
  *J. Geophys. Res.* — seismic moment and magnitude.
- Utsu, T. (1961). "A statistical study on the occurrence of aftershocks."
  *Geophys. Mag.* — Omori's law modern form.
- Paterson, W.S.B. (1994). *The Physics of Glaciers*, 3rd ed. — Glen's
  law, ice rheology.
Cuffey, K.M. & Paterson, W.S.B. (2010). *The Physics of Glaciers*,
  4th ed. — ice-sheet dynamics.
- Simons, M. & Dietrich, W.E. (2004). "Experimental stratigraphic
  forward modeling." *SEPM J. Sed. Res.* — Exner and landscape evolution.
Howard, A.D. (1994). "A detachment-limited model of drainage basin
  evolution." *Water Resour. Res.* — stream power law.
- van Genuchten, M.Th. (1980). "A closed-form equation for predicting
  the hydraulic conductivity of unsaturated soils." *Soil Sci. Soc. Am.
  J.* — van Genuchten model.
NRC (2011). *Climate Stabilization Targets* — climate feedbacks and
  sensitivity.
- IPCC AR6 (2021). *Climate Change 2021: The Physical Science Basis* —
  sea level, carbon cycle, feedbacks.
