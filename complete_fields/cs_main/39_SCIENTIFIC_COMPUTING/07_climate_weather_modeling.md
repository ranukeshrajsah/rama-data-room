---
id: sc-007
title: "Climate and Weather Modeling"
domain: "Scientific Computing"
subdomain: "Atmospheric Science"
abstract: "Numerical weather prediction and climate modeling: atmospheric equations, discretization, data assimilation, parameterization, and the computational infrastructure for forecasting and climate projection."
keywords: ["climate modeling", "weather prediction", "numerical weather prediction", "NWP", "data assimilation", "parameterization", "atmospheric model", "ECMWF"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kalnay, 'Atmospheric Modeling, Data Assimilation and Predictability' (2003)."
  - "ECMWF documentation."
  - "IPCC AR6 (2021)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-003", "sc-005", "sc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/07_climate_weather_modeling.md
document_type: document
last_reviewed: 2026-11-25
---

# Climate and Weather Modeling

## 1. Atmospheric Modeling

### 1.1 Governing Equations

Atmospheric models solve primitive equations:

- **Momentum**: Navier-Stokes with Coriolis, pressure gradient, viscosity.
- **Continuity**: Mass conservation.
- **Thermodynamic**: First law of thermodynamics.
- **Moisture**: Water vapor, cloud, precipitation.

### 1.2 Vertical Coordinate

- **Pressure**: σ-coordinates, hybrid sigma-pressure.
- **Height**: Z-coordinates.
- **Terrain-following**: Eta coordinates.

### 1.3 Discretization

- **Horizontal**: Spectral, finite difference, finite volume.
- **Vertical**: Finite difference, finite volume.
- **Time**: Semi-implicit, semi-Lagrangian.

## 2. Numerical Weather Prediction (NWP)

### 2.1 Forecast Cycle

1. **Data assimilation**: Combine observations with model forecast.
2. **Model integration**: Advance model forward in time.
3. **Post-processing**: Generate forecast products.

### 2.2 Data Assimilation

- **3D-Var**: Three-dimensional variational.
- **4D-Var**: Four-dimensional variational.
- **Ensemble Kalman Filter (EnKF)**: Ensemble-based.
- **Hybrid**: Combine variational and ensemble.

### 2.3 Forecast Skill

- **Deterministic**: Single forecast.
- **Ensemble**: Multiple forecasts for uncertainty.
- **Resolution**: Grid spacing (~1–25 km).

## 3. Climate Modeling

### 3.1 Climate vs Weather

- **Weather**: Short-term (days to weeks), initial conditions matter.
- **Climate**: Long-term (decades to centuries), boundary conditions matter.

### 3.2 Climate Models

- **Atmosphere**: General circulation models (GCMs).
- **Ocean**: Ocean general circulation models (OGCMs).
- **Land**: Land surface models.
- **Ice**: Sea ice, ice sheet models.
- **Coupled**: Earth system models (ESMs).

### 3.3 Radiative Forcing

- **Greenhouse gases**: CO₂, CH₄, N₂O.
- **Aerosols**: Sulfate, black carbon.
- **Solar**: Solar irradiance.

### 3.4 Climate Sensitivity

- **Equilibrium sensitivity**: ECS ~2.5–4°C per doubling CO₂.
- **Transient sensitivity**: TCR ~1.5–2.5°C.

## 4. Parameterization

### 4.1 Sub-grid Processes

Processes smaller than grid spacing:

- **Convection**: Cumulus, deep convection.
- **Clouds**: Microphysics, radiation.
- **Boundary layer**: Turbulent mixing.
- **Orographic**: Gravity wave drag.

### 4.2 Parameterization Schemes

- **Mass-flux**: Convective mass transport.
- **Eddy-diffusivity**: Turbulent diffusion.
- **Bulk**: Simplified microphysics.

## 5. High-Performance Computing

### 5.1 Requirements

- **Resolution**: Higher resolution = more compute.
- **Ensemble**: Multiple simulations.
- **Long integrations**: Decades to centuries.

### 5.2 HPC Infrastructure

- **ECMWF**: Atos supercomputer.
- **NOAA**: Cheyenne, Derecho.
- **Met Office**: Cray XC.

## 6. Observations and Validation

### 6.1 Observations

- **Satellites**: Remote sensing.
- **Radiosondes**: Upper air.
- **Surface**: Weather stations.
- **Ocean**: Buoys, Argo floats.

### 6.2 Validation

- **Reanalysis**: Combine observations with model.
- **Climate indices**: ENSO, NAO.
- **Extreme events**: Heat waves, hurricanes.

## 7. Applications

- **Weather forecasting**: Short-term prediction.
- **Climate projection**: Long-term scenarios.
- **Impact assessment**: Sea level rise, extreme events.
- **Agriculture**: Crop yield prediction.
- **Energy**: Wind, solar resource assessment.

## 8. Challenges

- **Resolution**: Need higher resolution for extremes.
- **Uncertainty**: Model and scenario uncertainty.
- **Clouds**: Cloud parameterization remains uncertain.
- **Ocean-ice coupling**: Complex interactions.
- **Regional downscaling**: Local climate information.

## 9. Machine Learning Integration

- **Data-driven models**: Neural network weather prediction.
- **Post-processing**: ML bias correction.
- **Emulation**: Fast surrogate models.

## 10. Summary

Climate and weather modeling solve atmospheric equations for forecasting and climate projection. NWP combines data assimilation with model integration for short-term forecasts, while climate models simulate long-term behavior with coupled atmosphere-ocean-land-ice systems. Parameterization schemes handle sub-grid processes, and HPC infrastructure enables high-resolution simulations. Challenges include resolution, uncertainty, and cloud representation. Machine learning is increasingly integrated for improved prediction and efficiency.

## 11. The Primitive Equations in Detail

### 11.1 From Navier–Stokes to the atmosphere

Atmospheric motion is governed by the Navier–Stokes equations with modifications for Earth's rotation and stratification. The horizontal momentum equations in pressure coordinates (the standard NWP framework) read

```
∂u/∂t + u·∇u + ω×u = −(1/ρ)∇_p Φ − f k×u + F_u
```

where Φ is the geopotential, f = 2Ω sin φ the Coriolis parameter, ω the absolute vorticity, and F_u represents friction and sub-grid forcing. The vertical momentum equation reduces to **hydrostatic balance**:

```
∂Φ/∂p = −α = −RT/p
```

This is valid because vertical accelerations are tiny compared to gravity — the atmosphere is in near-perfect hydrostatic equilibrium. Eliminating it removes the stiffest timescale (sound waves), allowing timesteps ~10–30 minutes rather than seconds.

### 11.2 The complete system

The primitive equations consist of:
- **Horizontal momentum** (u, v): two prognostic equations.
- **Hydrostatic** (or non-hydrostatic): vertical structure.
- **Continuity**: mass conservation in pressure coordinates, ∇_p·v + ∂ω/∂p = 0.
- **Thermodynamic**: ∂T/∂t + v·∇T − S_p ∂Φ/∂p = Q/c_p, where S_p is the static stability and Q diabatic heating.
- **Moisture**: water vapor, cloud water/ice, precipitation species — often 5–10 additional tracers.
- **Surface**: land surface energy/water budgets, ocean mixed layer or full ocean coupling.

### 11.3 Vertical coordinates

The choice of vertical coordinate matters enormously for terrain-following accuracy:

- **Pressure coordinates**: simplest, but lower boundaries intersect topography awkwardly.
- **Sigma coordinates** (σ = p/p_s): terrain-following, but surfaces of constant σ cut through mountains — causing pressure-gradient errors over steep terrain ("sigma-pressure hybrid" coordinates mitigate this).
- **Eta coordinates**: generalized sigma allowing the top boundary to be a pressure surface while the bottom follows terrain.
- **Height coordinates**: intuitive but poor near topography.

Modern models (e.g., ECMWF IFS, NOAA GFS) use hybrid sigma-pressure coordinates: sigma near the surface transitioning to pressure aloft, with the transition level varying geographically.

## 12. Discretization Choices in NWP

### 12.1 Horizontal discretization

- **Spectral (spherical harmonics)**: ECMWF's IFS historically used spectral transforms — fields expanded in spherical harmonics, nonlinear terms computed in grid space via transforms. Extremely accurate for smooth global fields but struggles with sharp local features and requires polar filtering.
- **Finite difference**: NOAA GFS uses a latitude-longitude grid (or cubed-sphere in newer versions) with centered differences — simple but suffers the pole problem (grid convergence at poles).
- **Finite volume / finite element**: unstructured or cubed-sphere grids (e.g., CAM-SE, MPAS) avoid pole problems and allow local refinement.

### 12.2 Time integration

Atmospheric models are stiff because of fast acoustic and gravity waves. Two strategies:

- **Semi-implicit**: treat fast waves implicitly (unconditionally stable), slow advection explicitly. Allows timesteps set by advection (~minutes) rather than sound (~seconds).
- **Semi-Lagrangian**: compute trajectories backward in time and interpolate — unconditionally stable for advection, allowing timesteps of 30–60 minutes. Introduces interpolation diffusion (numerical damping) that must be controlled.

Modern models combine both: semi-Lagrangian advection + semi-implicit gravity-wave treatment, sometimes with a third "iterated" correction for accuracy.

## 13. Data Assimilation in Depth

### 13.1 The estimation problem

Data assimilation combines a short model forecast (the **background** or **first guess**) with observations to produce an optimal estimate of the current atmospheric state — the **analysis**. Mathematically, this is a Bayesian estimation problem.

### 13.2 Variational methods (3D-Var, 4D-Var)

The cost function minimized is

```
J(x) = ½(x − x_b)ᵀB⁻¹(x − x_b) + ½(H(x) − y)ᵀR⁻¹(H(x) − y)
```

where x is the state vector, x_b the background, B the background-error covariance, y the observations, H the observation operator mapping model state to observed quantities, and R the observation-error covariance. The first term penalizes departure from the forecast; the second penalizes mismatch with observations. **4D-Var** extends this over a time window, using the model itself as a constraint — the analysis at the start of the window is adjusted so that the model trajectory fits all observations in the window. This is the gold standard at ECMWF, producing the analyses that initialize forecasts and reanalyses.

The practical difficulty is computing B⁻¹ — B is enormous (state dimension ~10⁸–10⁹) and its inverse is never formed explicitly. Variational methods sidestep this via control-variable transforms and preconditioning, solving in a reduced space of dominant error modes.

### 13.3 Ensemble methods (EnKF, EnSRF)

The **Ensemble Kalman Filter** runs M (typically 20–100) parallel model forecasts, each with slightly perturbed initial conditions and physics. The ensemble spread estimates the forecast-error covariance implicitly — no B matrix needed. At each assimilation time, the Kalman gain is computed from the ensemble covariance:

```
K = P_f Hᵀ (H P_f Hᵀ + R)⁻¹
```

where P_f is the ensemble forecast covariance. Each ensemble member is then updated toward the observations. The **ensemble square-root filter (EnSRF)** computes the same analysis deterministically without perturbing observations, avoiding sampling noise.

EnKF advantages: flow-dependent covariance (B adapts to the actual forecast errors, unlike climatological B in 3D-Var), natural parallelism, no tangent-linear/adjoint models needed. Disadvantages: sampling error with small ensembles, requires localization (only nearby observations update each grid point) to avoid spurious long-range correlations.

### 13.4 Hybrid and particle methods

Operational centers increasingly use **hybrid EnVar** approaches combining ensemble and variational methods. **Particle filters** handle strongly nonlinear/non-Gaussian problems (e.g., convective-scale data assimilation) but suffer the curse of dimensionality for global models.

## 14. Parameterization in Depth

### 14.1 The closure problem

Grid spacings of 1–25 km cannot resolve individual clouds (10–1000 m), turbulent eddies, or convective updrafts. These sub-grid processes must be **parameterized** — represented by equations for their aggregate effect on resolved variables. This is the dominant source of model uncertainty.

### 14.2 Convection schemes

Cumulus convection transports heat, moisture, and momentum vertically on scales below the grid. Two paradigms:

- **Mass-flux schemes**: represent convection as an ensemble of updraft/downdraft plumes with specified entrainment/detrainment rates; compute their aggregate effect on the grid box. Most operational schemes (e.g., ECMWF's Tiedtke–Bechtold) are mass-flux based.
- **Eddy-diffusivity / adjustment schemes**: treat convection as enhanced vertical diffusion until the atmosphere returns to a statically stable state — simpler but less physical.

The choice dramatically affects climate sensitivity: different convection schemes produce different cloud feedbacks and thus different ECS estimates — one reason climate projections carry such large uncertainty.

### 14.3 Cloud microphysics

Cloud schemes predict the formation and fallout of cloud droplets/ice crystals. Bulk schemes carry a few categories (cloud liquid, rain, ice, snow, graupel) with parameterized conversion rates; bin schemes resolve the full droplet size distribution at much higher cost. Microphysics controls albedo (via cloud optical depth), precipitation, and the water vapor feedback — all critical for climate sensitivity.

### 14.4 Boundary layer and orographic drag

The atmospheric boundary layer (lowest ~1 km) exchanges momentum, heat, and moisture with the surface. Turbulent fluxes are parameterized via similarity theory (Monin–Obukhov) with stability corrections. Mountain waves and gravity-wave drag from unresolved orography are parameterized as a sink of momentum — critical for getting the stratospheric circulation right.

## 15. Climate Modeling: Components and Feedbacks

### 15.1 Earth System Models

A full ESM couples:
- **Atmosphere** (GCM): ~1–100 km resolution, hourly output.
- **Ocean** (OGCM): ~1° resolution, resolves gyres, thermohaline circulation; eddy-permitting versions reach ~0.1°.
- **Sea ice**: thermodynamic (growth/melt) + dynamic (drift, ridging).
- **Land surface**: vegetation, soil moisture, river routing, carbon cycle.
- **Chemistry/aerosols**: reactive gases, aerosol microphysics and radiative effects.
- **Ice sheets** (in some ESMs): Greenland/Antarctic ice sheet dynamics for sea-level projections.

### 15.2 Feedbacks and climate sensitivity

Climate sensitivity is controlled by feedbacks that amplify or damp the direct radiative effect of CO₂:

- **Water vapor feedback** (positive): warming increases atmospheric moisture, which is itself a greenhouse gas — roughly doubles the direct effect.
- **Lapse rate feedback** (sign depends on region): tropical upper-tropospheric warming reduces the effect; surface amplification partially offsets.
- **Cloud feedback** (largest uncertainty): changes in cloud cover, altitude, and optical thickness can be strongly positive or negative; this is the dominant source of ECS spread across models.
- **Albedo feedback** (positive): melting ice/snow exposes darker surfaces, increasing absorption.
- **Ocean heat uptake**: the rate at which the ocean absorbs heat delays surface warming (transient climate response) but doesn't affect equilibrium sensitivity.

Equilibrium climate sensitivity (ECS) — the warming at doubled CO₂ after the system equilibrates — is likely in the range 2.5–4°C based on multiple lines of evidence (instrumental record, paleoclimate, process models, emergent constraints). Transient climate response (TCR) — warming at the time of doubling in a 1%/year CO₂ ramp — is lower (~1.5–2.5°C) because the ocean hasn't equilibrated.

## 16. Verification, Validation, and Prediction

### 16.1 Forecast verification

Deterministic forecasts are verified against observations using metrics like anomaly correlation coefficient (ACC), root-mean-square error (RMSE), and equitable threat score (ETS for precipitation). Ensemble forecasts are verified probabilistically: reliability diagrams, Brier scores, rank histograms (checking whether observations fall uniformly across ensemble members — a flat histogram indicates a well-calibrated ensemble).

### 16.2 Reanalysis

**Reanalysis** combines decades of historical observations with a modern data assimilation system and model to produce a consistent best-estimate of past weather — the foundation for climate trend analysis, model validation, and case studies. Major products: ERA5 (ECMWF, ~31 km), MERRA-2 (NASA), JRA-55 (JMA). Reanalyses are not "pure observations" — they are model-data hybrids whose biases must be understood when used for climate applications.

### 16.3 Predictability limits

Atmospheric predictability is limited by chaos: small initial-condition errors grow exponentially (the butterfly effect), setting a practical limit of ~2 weeks for deterministic skill regardless of resolution or computing power. Beyond that, only statistical/probabilistic prediction (climate, subseasonal) is meaningful — which is why ensemble forecasting and climate modeling are the appropriate tools for longer horizons.

## 17. Machine Learning in Weather and Climate

Recent breakthroughs include **data-driven weather prediction (DDWP)**: neural networks trained on reanalysis data now match or exceed traditional NWP at short lead times (0–10 days) at a fraction of the computational cost. Graph neural networks on cubed-sphere grids (e.g., GraphCast, Pangu-Weather, FourCastNet) learn the atmospheric dynamics directly from data. Applications extend to statistical downscaling, bias correction of climate models, and emulation of expensive physical parameterizations. The field is evolving rapidly; hybrid approaches (ML correcting physics-based models) currently show the most promise for climate applications where extrapolation beyond training data is required.

## 18. Exercises

1. Derive the hydrostatic relation ∂Φ/∂p = −RT/p from the vertical momentum equation by neglecting vertical acceleration.
2. Write the 3D-Var cost function and explain the role of each term; what happens as B → 0 or R → 0?
3. For a Lorenz-63-like chaotic system, estimate the predictability horizon given an initial error growth rate of λ ≈ 0.9/day.
4. Explain why semi-Lagrangian advection allows larger timesteps than semi-implicit schemes and what accuracy is sacrificed.
5. Compute the water vapor feedback factor: if specific humidity increases ~7%/K (Clausius–Clapeyron) and water vapor contributes ~75% of natural greenhouse effect, estimate the amplification of CO₂ forcing.
6. Compare EnKF and 4D-Var for a convective-scale data assimilation problem: which handles nonlinear observation operators better and why?

## 19. Further Reading

- Kalnay, *Atmospheric Modeling, Data Assimilation and Predictability* (2003) — the standard graduate text.
- Holton & Hakim, *An Introduction to Dynamic Meteorology* (5th ed., 2013) — atmospheric dynamics fundamentals.
- Bauer, Thorpe & Brunet, *The Quiet Revolution of Numerical Weather Prediction* (2015) — accessible history and methods review.
- IPCC AR6 Working Group I (2021) — authoritative climate assessment.
- ECMWF Confluence and documentation for operational NWP details.
- Reich & Cotter, *Probabilistic Forecasting and Bayesian Data Assimilation* (2015) — mathematical foundations of DA.

## 20. Glossary of Atmospheric Modeling Terms

- **Primitive equations**: The hydrostatic, simplified Navier–Stokes equations governing large-scale atmospheric motion; the basis of all NWP and climate models.
- **Hydrostatic balance**: The approximation ∂p/∂z = −ρg, valid when vertical accelerations are negligible compared to gravity; eliminates acoustic waves and permits longer timesteps.
- **Data assimilation**: The process of combining model forecasts with observations to produce an optimal estimate of the atmospheric state.
- **Background/first guess**: The model forecast valid at the analysis time, used as the prior in variational assimilation or the forecast ensemble in EnKF.
- **Analysis**: The assimilated best-estimate of the atmospheric state at a given time; initializes forecasts and reanalyses.
- **3D-Var/4D-Var**: Variational data assimilation minimizing a cost function over the state (3D) or over a time window with the model as constraint (4D).
- **Ensemble Kalman Filter (EnKF)**: A sequential DA method using an ensemble of model runs to estimate flow-dependent forecast-error covariance.
- **Localization**: Restricting the influence of observations to nearby grid points in EnKF, suppressing spurious long-range correlations from sampling error.
- **Parameterization**: The representation of sub-grid-scale processes (convection, clouds, turbulence, radiation) by equations for their aggregate effect on resolved variables.
- **Mass-flux scheme**: A convection parameterization representing cumulus transport as an ensemble of updraft/downdraft plumes.
- **Reanalysis**: A consistent best-estimate of past weather produced by assimilating historical observations with a modern model and DA system.
- **Climate sensitivity**: The equilibrium global-mean surface warming per doubling of atmospheric CO₂; ECS ~2.5–4°C, TCR ~1.5–2.5°C.
- **Radiative forcing**: The change in net downward radiative flux at the tropopause due to an imposed perturbation (e.g., doubled CO₂ ≈ +3.7 W/m²); distinct from the surface temperature response.
- **Predictability horizon**: The lead time beyond which forecast skill degrades to climatology; ~2 weeks for deterministic weather, limited by chaos.
- **Spectral transform**: The method of expanding fields in spherical harmonics for horizontal discretization, transforming to grid space for nonlinear products.
- **Cubed-sphere**: A quasi-uniform spherical grid formed by projecting six cube faces onto the sphere; avoids the pole problem of lat-lon grids.
- **Data-driven weather prediction (DDWP)**: Neural-network models trained on reanalysis data that forecast weather directly, bypassing explicit physical equations.
- **Static stability**: The resistance of the atmosphere to vertical displacement, measured by the Brunt–Väisälä frequency; determines whether convection is triggered.
- **Coriolis parameter**: f = 2Ω sin φ, the local rotation rate that deflects moving air; zero at the equator, maximum at the poles.
- **Geopotential**: Φ = gz, the potential energy per unit mass of a pressure surface; its gradient drives horizontal wind via geostrophic balance.
- **Geostrophic balance**: The balance between pressure-gradient force and Coriolis force producing wind parallel to isobars; a good approximation for large-scale mid-latitude flow.
- **Static stability vs. convective instability**: When the environmental lapse rate exceeds the dry adiabatic lapse rate, displaced parcels accelerate upward — the trigger for deep convection.
- **Ensemble spread**: The spread among ensemble members, used as a proxy for forecast uncertainty; calibrated spread yields reliable probabilistic forecasts.
- **Rank histogram**: A verification tool checking whether verifying observations fall uniformly across ensemble-member ranks; flat indicates a well-calibrated ensemble.
