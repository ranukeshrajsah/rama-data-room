---
title: "PHYS-D09 CONTINUUM MECHANICS & ELASTICITY — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24"
---
# PHYS-D09 CONTINUUM MECHANICS & ELASTICITY — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24
**Part allocation deviation from BLUEPRINT §13:** Parts 7 and 10 +750/+2,250 relative to blueprint; Parts 8, 9, 11–15 slightly reduced to compensate — justified because D09's phenomena/advanced breadth (plasticity, fracture, shells, micromechanics) exceeds the standard profile and its comparative/reference share is thinner than D01's.

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D09-Inst-01.md | Front matter, metadata, Part 1 (Intro/Scope), Part 2 Part A (ancient→Cauchy 1822) | 1, 2a | ~9,000 |
| 02 | PHYS-D09-Inst-02.md | Part 2 Part B (1822–1900: Green, Lamé, Kelvin, Saint-Venant, Kirchhoff, Love) | 2b | ~8,000 |
| 03 | PHYS-D09-Inst-03.md | Part 2 Part C (1900–today: Eshelby, Griffith→Irwin→Rice, plasticity schools, modern) + Part 3 Concepts | 2c, 3 | ~11,000 |
| 04 | PHYS-D09-Inst-04.md | Part 4 Mathematical Foundations + Part 5 Laws/Equations (balance laws, stress objectivity) | 4, 5 | ~13,000 |
| 05 | PHYS-D09-Inst-05.md | Part 6 Theoretical Frameworks (linear elasticity, hyperelasticity, anisotropy, thermoelasticity intro) | 6 | ~9,000 |
| 06 | PHYS-D09-Inst-06.md | Part 7 Phenomena I — elastostatics solutions, torsion, plane problems, contact | 7a | ~9,000 |
| 07 | PHYS-D09-Inst-07.md | Part 7 Phenomena II — elastodynamics, plasticity, viscoelasticity, fracture, plates/shells | 7b | ~9,000 |
| 08 | PHYS-D09-Inst-08.md | Part 7 Phenomena III — micromechanics/composites, biomechanics-adjacent; Part 8 Experiments | 7c, 8 | ~8,000 |
| 09 | PHYS-D09-Inst-09.md | Parts 9–15 (applications, advanced, comparative, open problems, reference archive, synthesis, bibliography) | 9–15 | ~14,500 |

## Chapter architecture (15-part template instantiated)

### Part 1 — Introduction, Scope & Definition (~4,500 w)
- 1.1 Formal definition; etymology (Latin *continuum* + Greek *mekhane*); continuum hypothesis stated precisely
- 1.2 Objects of study: deformable bodies, fields (ρ, **u**, **v**, σ, E), length-scale assumptions, separation of scales
- 1.3 Central questions: how does matter deform, transmit force, dissipate energy, fail?
- 1.4 Boundaries: vs D08 (fluids), D10 (waves), D27 (microscopic), D42 (numerics); what is *not* continuum (discrete systems, quantum media)
- 1.5 Branches/subdisciplines map; why continuum mechanics is the workhorse of engineering and geophysics
- 1.6 Contemporary relevance: soft robotics, biomaterials, additive manufacturing, multiscale modeling

### Part 2 — Historical Development (~6,750 w)
- 2.1 Antiquity & Renaissance: Galileo's *Discorsi* (1638) beam arguments, two-books scaling
- 2.2 18th century: Mariotte, Parent, Coulomb 1773 elasticity memoir, Coulomb 1784 torsion, Euler beam theory, Bernoulli
- 2.3 Early 19th century molecular era: Navier 1821/1827, Poisson 1829 (ratio controversy), Fresnel 1822 transverse waves, Cauchy 1822 stress tensor and linear equations
- 2.4 Green–Lamé–Stokes generation: Green 1839 energy, Stokes 1845, Lamé 1852 treatise, Beltrami stress functions
- 2.5 Geometric/energetic turn: Kelvin, Rankine, Rayleigh 1877 energy methods; Saint-Venant 1855 torsion and semi-inverse methods; Neumann problem
- 2.6 Plates & shells: Kirchhoff 1850 plate theory; Love; Reissner–Mindlin shear correction; von Kármán nonlinearity
- 2.7 20th century: Love's treatise editions; Eshelby 1957/1970; Hill 1950 plasticity; Griffith 1921 → Irwin 1957 → Rice 1968 fracture trilogy; Prandtl/Reuss slip-line and flow theory; Perzyna viscoplasticity; Ziegler foundations; finite-element era
- 2.8 Modern frontiers: phase-field fracture (Francfort–Marigo 1998, Bourdin), strain-gradient and micromorphic theories, crystal plasticity, data-driven mechanics, computational homogenization
- 2.9 Historical controversies & misattributions: Navier's wrong molecular model/right equations; Poisson's 1/4 vs empirical ν; priority disputes (Cauchy vs. Navier; Green vs. Kirchhoff energy); historical myths corrected

### Part 3 — Fundamental Concepts & Terminology (~8,250 w)
- 3.1 Continuum hypothesis: assumptions, length-scale criteria, when it fails
- 3.2 Configuration, motion, displacement: material vs spatial descriptions
- 3.3 Deformation gradient F; polar decomposition (R, U, V); principal stretches
- 3.4 Strain measures: Green–Lagrange, Almansi, Hencky/logarithmic, small strain; engineering vs tensorial shear strain
- 3.5 Rate quantities: velocity gradient L, rate-of-deformation D, spin W; objective rates (Jaumann, Truesdell, convected)
- 3.6 Stress: traction, Cauchy stress, principal stresses, Mohr's circle, stress objectivity
- 3.7 Stress measures: first/second Piola; when each is used
- 3.8 Boundary conditions: displacement vs traction; essential vs natural; mixed problems
- 3.9 Material symmetry classes: isotropic, orthotropic, monoclinic, transversely isotropic, cubic, triclinic; crystal systems (32 classes → 11 Laue classes)
- 3.10 Energy concepts: strain energy density, complementary energy, dissipation, free energy
- 3.11 Terminology distinctions: stress vs strain vs stiffness vs compliance; engineering shear strain vs tensorial; first vs second Piola; Cauchy vs nominal stress; G (energy release rate) vs G (shear modulus)
- 3.12 Common misconceptions catalog (ν = 0.5 "incompressible"; stress concentration ≠ K; yield ≠ failure; etc.)

### Part 4 — Mathematical Foundations (~8,250 w)
- 4.1 Tensor algebra & index notation (cross-ref D03): dyads, double contractions, determinant/Jacobian identities
- 4.2 Multivariable calculus in continuum form: divergence/gradient theorems, Reynolds transport theorem, localization
- 4.3 Curvilinear coordinates for continua: cylindrical/spherical strain-displacement; cylindrical/spherical stress resultants (statement level)
- 4.4 Variational calculus of fields: functionals of fields, Euler–Lagrange for continua, Dirichlet/Neumann energy principles
- 4.5 PDE classification in elasticity: elliptic (equilibrium), hyperbolic (wave), parabolic (diffusion-like); well-posedness; uniqueness theorems (Kirchhoff, Clapeyron)
- 4.6 Complex variable methods for 2D problems: Muskhelishvili potentials, Kolosov–Muskhelishvili stress functions (statement level)
- 4.7 Fourier/spectral methods for continua; separation of variables; special functions (Bessel, Legendre) for cylinders/spheres
- 4.8 Green's functions for elasticity (Kelvin solution, Mindlin solution) — statement level, derivation → D03
- 4.9 Homogenization & multiscale math: two-scale expansion, representative volume element, Hill–Mandel condition (statement level)
- 4.10 Numerical formulation preview: weak form, Galerkin method statement — implementation → D42

### Part 5 — Fundamental Laws, Principles & Equations (~8,250 w)
- 5.1 Balance of mass: global→local; continuity equation; incompressibility limit
- 5.2 Balance of linear momentum: Cauchy equation σ_ij,j + ρb_i = ρv̇_i; derivation from Newton's second law for continua
- 5.3 Balance of angular momentum → symmetry of Cauchy stress; couple-stress generalizations flagged
- 5.4 Balance of energy: first law for continua; internal energy, heat flux q, mechanical power; Clausius–Duhem inequality statement
- 5.5 Objectivity/frame indifference: Noll's axioms; constitutive restrictions
- 5.6 Constitutive equation taxonomy: elastic (hyperelastic, Cauchy elastic), viscous, plastic, viscoelastic, damage; thermodynamic admissibility
- 5.7 Linear elastic constitutive law: generalized Hooke's law; stiffness/compliance tensors; isotropic reduction to λ, μ, E, ν, K
- 5.8 Hyperelasticity: strain energy W(F); Neo-Hookean, Mooney–Rivlin, Ogden models; incompressibility constraint
- 5.9 Field equation catalog: Navier–Cauchy equation, elastodynamic equation, heat-conduction-like parabolic limits; each with symbols/units/validity
- 5.10 Equation index table with domains of validity and limiting cases

### Part 6 — Theoretical Frameworks & Models (~6,750 w)
- 6.1 Small-strain linear elasticity framework (domain of validity, assumptions)
- 6.2 Finite-strain hyperelastic framework (objectivity, polyconvexity, existence)
- 6.3 Anisotropic elasticity framework (symmetry groups, Voigt notation, crystal classes)
- 6.4 Thermoelasticity framework (thermal expansion, Duhamel–Neumann; statement level)
- 6.5 Incremental vs deformation plasticity frameworks; viscoplasticity framework (Perzyna)
- 6.6 Damage & fracture frameworks: energy release, cohesive zone, phase-field
- 6.7 Shell/plate frameworks: Kirchhoff–Love, Reissner–Mindlin, von Kármán
- 6.8 Micromechanical frameworks: Eshelby, self-consistent, homogenization, laminate theory
- 6.9 Model hierarchy: rigid body → linear elastic → finite elastic → elasto-plastic → viscoelastic → damage/fracture; when each fails

### Part 7 — Physical Phenomena & Mechanisms (~7,500 w, three installments)
- 7.1 Uniaxial tension/compression: stress-strain curves, necking intro, Young's modulus measurement
- 7.2 Torsion of circular shafts; torsion of thin-walled open sections (Prandtl stress function)
- 7.3 Bending of beams: Euler–Bernoulli, Timoshenko correction; stress distribution; deflection
- 7.4 Plane problems: Airy stress function; Flamant solution; wedge problems; stress concentrations (Kirsch hole, Inglis crack intro)
- 7.5 Axisymmetric problems: Lamé thick cylinder; spherical cavity; pressurized shells
- 7.6 Contact mechanics: Hertz theory derivation sketch; pressure distribution; adhesion (JKR/DMT preview); rough contact
- 7.7 Elastodynamic waves: P/SV/SH decomposition; wave speeds vs elastic constants; Rayleigh surface waves; Love waves intro → D10 boundary
- 7.8 Resonance & vibration of continua: normal modes of rods/beams/plates; quality factor
- 7.9 Plasticity phenomena: yield under multiaxial stress; necking; Lüders bands; Bauschinger effect; strain hardening
- 7.10 Slip-line fields & limit analysis: Prandtl punch, indentation, slip-line theory
- 7.11 Viscoelastic phenomena: creep, stress relaxation, hysteresis, damping; time-temperature superposition
- 7.12 Fracture phenomena: Griffith energy argument; crack-tip stress fields (r^(-1/2)); stable vs unstable crack growth; fatigue
- 7.13 Plate & shell phenomena: bending stiffness, membrane stretching, wrinkling, buckling (column→shell)
- 7.14 Micromechanical phenomena: stress concentration around inclusions/voids (Eshelby); anisotropic effective properties; laminate failure
- 7.15 Biomechanics-adjacent: soft tissue elasticity, arterial wall, indentation testing, hydrogel mechanics (intro → D38)

### Part 8 — Experimental Foundations & Measurement (~5,250 w)
- 8.1 Historical experiments: Galileo's tests, Regnault/Value ν measurements, Cagniard wave-speed tests, Hertz contact experiments, Griffith fiber tests
- 8.2 Mechanical testing: tension/compression/torsion/bending machines; extensometry; strain gauges
- 8.3 Full-field methods: photoelasticity, digital image correlation (DIC), moiré interferometry, speckle
- 8.4 Microscale/nanoscale: nanoindentation (Oliver–Pharr), micro-pillar compression, Brillouin microscopy, synchrotron X-ray diffraction strain mapping, in-situ SEM/TEM
- 8.5 Dynamic testing: split-Hopkinson bar, resonant ultrasound spectroscopy, laser ultrasonics, vibration-based modulus
- 8.6 Fracture testing: compact tension, double-cantilever beam, compliance calibration, fracture toughness standards (ASTM E399 etc.)
- 8.7 Uncertainty, calibration, and reproducibility in mechanical testing (cross-ref D04)

### Part 9 — Applications & Technological Implementations (~4,500 w)
- 9.1 Structural engineering: buildings, bridges, pressure vessels, aerospace structures (stress analysis workflow)
- 9.2 Mechanical design: shafts, springs, gears; fatigue life; creep design
- 9.3 Geophysics/earth science: elastic Earth models, seismic wave speeds, glacial isostasy (→ D37)
- 9.4 Materials & manufacturing: forming, rolling, drawing; composite fabrication; additive manufacturing residual stress
- 9.5 Biomechanical devices: implants, prosthetics, surgical planning, soft robotics (→ D38)
- 9.6 MEMS/NEMS: thin-film elasticity, stiction, reliability (→ D30)
- 9.7 Future: programmable/architected materials, 4D printing, metamaterials mechanics (cross-ref D30)

### Part 10 — Advanced & Specialized Topics (~7,500 w)
- 10.1 Finite-strain elasticity: polyconvexity, Baker–Ericksen inequalities, cavitation
- 10.2 Anisotropic & crystal elasticity: 21 independent constants max; symmetry reductions; Eshelby anisotropic Green's function
- 10.3 Incremental plasticity: flow rules, hardening laws (isotropic/kinematic), consistency condition
- 10.4 Viscoplasticity & rate dependence: Perzyna model, overstress, creep
- 10.5 Advanced fracture: HRR crack-tip fields, J-integral derivation & applications, cohesive zone models, phase-field fracture
- 10.6 Shell theory advanced: nonlinear buckling, imperfection sensitivity (Koiter), large-deflection plates
- 10.7 Micromechanics advanced: Eshelby tensor derivations, Mori–Tanaka, self-consistent schemes, computational homogenization
- 10.8 Size effects: strain-gradient plasticity, Cosserat/micropolar media, dislocation-based models
- 10.9 Data-driven & inverse problems: parameter identification, Bayesian calibration of constitutive laws
- 10.10 Multiscale modeling: atomistic→continuum bridging; QC/FE² methods (formulation level → D42)

### Part 11 — Comparative Analysis (~1,500 w)
- 11.1 vs D01 (rigid vs deformable limit), D08 (incompressible viscous vs elastic), D10 (bulk vs surface waves), D27 (continuum vs lattice), D28 (mechanics vs characterization), D37/D38 (earth/biological applications), D42 (formulations vs implementation)
- 11.2 Shared mathematical structures: conservation-law archetype, variational structure, tensor formalism
- 11.3 Mathematical analogy vs physical equivalence warnings (elastic waves vs sound; stress vs pressure; damage vs fracture)

### Part 12 — Open Problems & Research Frontiers (~1,500 w)
- 12.1 Constitutive modeling of complex materials (polymers, biological tissue, architected metamaterials)
- 12.2 Predictive fracture across scales; fatigue life prediction
- 12.3 Size effects and nonlocality: when does continuum break down?
- 12.4 Data-driven mechanics & AI-augmented constitutive discovery
- 12.5 Extreme conditions: high strain rate, high temperature, radiation damage
- 12.6 Open mathematical questions: existence for finite elasticity, uniqueness for plasticity, phase-field Γ-convergence

### Part 13 — Reference & Technical Archive (~2,250 w)
- 13.1 Glossary (~250 terms)
- 13.2 Equation index (all major equations with symbols/units/validity)
- 13.3 Symbol index
- 13.4 Elastic constants tables (common materials: metals, polymers, ceramics, tissues — with sources)
- 13.5 Conversion tables (stress units, modulus units, fracture toughness units)
- 13.6 Historical timeline; scientist table; landmark publications
- 13.7 Mathematical identities used (tensor identities, Mohr circle relations)

### Part 14 — Critical Scientific Synthesis (~1,125 w)
- Strengths: universality of balance laws, predictive power, engineering maturity
- Limitations: continuum assumption bounds, phenomenological constitutive laws, scale bridging challenges
- Assessment of theoretical vs empirical status of each subfield
- Likely future directions

### Part 15 — Bibliography (~1,125 w)
- Annotated tiered bibliography per plan/BIBLIOGRAPHY.md; converted to formal citations in final installment.

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 4,500 |
| 2 | 6,750 |
| 3 | 8,250 |
| 4 | 8,250 |
| 5 | 8,250 |
| 6 | 6,750 |
| 7 | 7,500 |
| 8 | 5,250 |
| 9 | 4,500 |
| 10 | 7,500 |
| 11 | 1,500 |
| 12 | 1,500 |
| 13 | 2,250 |
| 14 | 1,125 |
| 15 | 1,125 |
| **Total** | **75,000** |

## Hierarchical topic tree (S1)

- **D09 Continuum Mechanics & Elasticity**
  - P1 Scope → 1.1 Definition → 1.1.1 Continuum hypothesis; 1.1.2 Length-scale criteria
  - P2 History → 2.3 Early 19th c. → 2.3.1 Navier 1821 molecular theory → 2.3.1.1 Constitutive assumptions; 2.3.1.2 Why equations survived
  - P3 Concepts → 3.4 Strain → 3.4.1 Green–Lagrange → 3.4.1.1 Objectivity proof; 3.4.1.2 Small-strain limit
  - P4 Math → 4.5 PDE classification → 4.5.1 Elliptic/hyperbolic → 4.5.1.1 Navier equation type; 4.5.1.2 Wave equation type
  - P5 Laws → 5.2 Momentum → 5.2.1 Cauchy equation → 5.2.1.1 Localization; 5.2.1.2 Traction BCs
  - P6 Frameworks → 6.2 Finite-strain → 6.2.1 Polyconvexity → 6.2.1.1 Ball's theorem; 6.2.1.2 Cavitation
  - P7 Phenomena → 7.12 Fracture → 7.12.1 Griffith → 7.12.1.1 Energy argument; 7.12.1.2 Experiments → 7.12.1.2.1 Glass fibers
  - P10 Advanced → 10.5 Fracture → 10.5.1 J-integral → 10.5.1.1 Path independence; 10.5.1.2 Eshelby stress
  - (Full tree continues through all parts at the section level; installments carry the full nesting.)

## Actual coverage log (updated per installment)

| Inst | File | Actual words (wc -w) | Actual coverage | Cumulative |
|------|------|---------------------|-----------------|------------|
| 01 | PHYS-D09-Inst-01.md | 4,193 | Parts 1, 2a | 4,193 |
| 02 | PHYS-D09-Inst-02.md | 5,338 | Part 2b + Part 2c complete + Part 3 §§3.1–3.8 | 9,531 |
| 03 | PHYS-D09-Inst-03.md | 7,086 | Part 3 §§3.9–3.12 + Part 4 §§4.1–4.5 | 16,617 |
| 04 | PHYS-D09-Inst-04.md | 7,596 | Part 4 §§4.6–4.10 + Part 5 §§5.1–5.3 | 24,213 |
| 05 | PHYS-D09-Inst-05.md | 7,137 | Part 5 §§5.4–5.10 + Part 6 §6.1 (+§6.2 preview) | 31,350 |
| 06 | PHYS-D09-Inst-06.md | 9,368 | Part 5 §§5.4–5.10, Part 6 §§6.1–6.9 complete, Part 7 preamble + §7.1–7.2 | 40,718 |

Note: actual installment-to-part mapping deviated from the plan table above because Part 5 and Part 6 each spanned installment boundaries differently than estimated. Coverage is tracked by section in 00_metadata.json `sections_completed`; the plan table remains the *target* allocation. Remaining to cover: Part 7 §§7.3–7.15 (~6,300 w planned), Part 8 (~5,250), Parts 9–15 (~19,500) — cumulative target 75,000; projected installments: Inst-07 (Part 7a remainder), Inst-08 (Part 7b+c + Part 8), Inst-09+ (Parts 9–15, may require splitting into Inst-09 and Inst-10).
| 07 | PHYS-D09-Inst-07.md | 5,770 | Part 7 §§7.3–7.8 | 46,488 |
| 08 | PHYS-D09-Inst-08.md | 5,275 | Part 7 §§7.9–7.12 | 51,763 |
| 09 | PHYS-D09-Inst-09.md | 5,808 | Part 7 §§7.13–7.15 (Part 7 complete) + Part 8 §§8.1–8.4 | 57,571 |
| 10 | PHYS-D09-Inst-10.md | 5,643 | Part 8 §§8.5–8.7 (Part 8 complete) + Part 9 §§9.1–9.7 (Part 9 complete) | 63,214 |
| 11 | PHYS-D09-Inst-11.md | 7,693 | Part 10 §§10.1–10.10 (Part 10 complete) | 70,907 |
| 12 | PHYS-D09-Inst-12.md | 8,268 | Parts 11–15 (all remaining parts) — ALL PARTS 1–15 COMPLETE | 79,175 |
