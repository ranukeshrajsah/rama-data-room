---
title: "Fluid Dynamics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/fluid_dynamics.md
document_type: document
last_reviewed: 2026-11-30
---
# Fluid Dynamics — Corpus Notes

> **record_id:** PHYS-ART-FLUID-001
> **record_type:** physics.article
> **topic:** fluid_dynamics
> **subtopic:** navier_stokes_and_applications
> **tags:** navier-stokes, reynolds, turbulence, boundary-layer, bernoulli
> **confidence:** 0.94
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-007]]

## 1. Conservation laws

For an incompressible Newtonian fluid ($\nabla\cdot\vec{v} = 0$):

$$\rho\left(\frac{\partial \vec{v}}{\partial t} + \vec{v}\cdot\nabla\vec{v}\right) = -\nabla P + \mu \nabla^2 \vec{v} + \rho \vec{g}$$

$$\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\vec{v}) = 0, \qquad \nabla\cdot\vec{v} = 0$$

The nonlinear advection term $\vec{v}\cdot\nabla\vec{v}$ is what makes turbulence possible — and what makes Navier–Stokes one of the Clay Millennium problems (global regularity unproven).

## 2. Dimensionless numbers

> **[DERIVED]** Reynolds number $Re = \rho v L / \mu = vL/\nu$ measures inertial vs viscous forces:

- $Re \ll 1$: Stokes flow (creeping, time-reversible, no turbulence) — bacteria, sedimentation
- $Re \sim 10^3$–$10^5$: transitional, boundary layers separate
- $Re \gg 10^5$: fully turbulent — aircraft, rivers, atmosphere

Prandtl number $Pr = \nu/\alpha$ compares momentum vs thermal diffusivity; Mach number $Ma = v/c_s$ compares flow speed to sound speed ($Ma > 1$ = supersonic, shocks form).

> **[APPROXIMATION]** Incompressibility ($Ma \ll 0.3$) fails for gases near sonic speeds; liquids are safely incompressible up to extreme pressures.

## 3. Bernoulli and potential flow

For steady, inviscid, incompressible flow along a streamline:

$$P + \tfrac{1}{2}\rho v^2 + \rho g z = \text{const}$$

> **[APPROXIMATION]** Bernoulli's equation is *not* a law of nature but a property of potential flow — it fails across shocks, in separated flow, and wherever viscosity matters. The " Venturi effect" explanation of lift is a common misuse; real lift comes from circulation (Kutta–Joukowski $L' = \rho v \Gamma$).

## 4. Boundary layers and separation

Prandtl (1904): viscosity matters only in a thin layer near surfaces of thickness $\delta \sim L/\sqrt{Re}$. Flow separates when the adverse pressure gradient overcomes near-wall momentum — the physics of stall, drag, and turbulent wakes.

> **[OPEN QUESTION]** The statistical theory of turbulence (Kolmogorov's $k^{-5/3}$ spectrum is well-verified) lacks a first-principles derivation of intermittency corrections; whether a closed-form regularity proof exists for 3-D Navier–Stokes is unknown.

## 5. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-007]] | PHYS-DS-CONST-007 | physical_constants | k_B (fluid stats) |
| [[cite:PHYS-DS-MAT-001]] | PHYS-DS-MAT-001 | materials | copper (viscosity contrast) |
| [[cite:PHYS-DS-SERIES-NOISE-001]] | PHYS-DS-SERIES-NOISE-001 | charts | turbulence spectrum analog |
| [[cite:PHYS-ART-MECH-001]] | PHYS-ART-MECH-001 | classical_mechanics | continuum limit |
