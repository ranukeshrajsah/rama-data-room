---
title: "PHYS-D09 CONTINUUM MECHANICS & ELASTICITY — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D09-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (~9 installments)"
blueprint_slot: "Department II — Classical & Continuum Physics; Domain 09"
---
# PHYS-D09 CONTINUUM MECHANICS & ELASTICITY — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D09-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (~9 installments)
**Blueprint slot:** Department II — Classical & Continuum Physics; Domain 09

## 1. Discipline identity

Continuum mechanics is the study of material bodies modeled as continuous media: fields of mass density, displacement/velocity, deformation, and stress distributed over space and time, governed by balance laws (mass, momentum, angular momentum, energy) coupled to constitutive equations that encode material response. Elasticity is the subtheory governing bodies that store elastic strain energy and return to reference shape on unloading. Continuum mechanics is the mathematical and physical foundation of solid mechanics, structural mechanics, geophysics, biomechanics, and a large share of engineering practice.

## 2. Scope

**In scope:** kinematics of continuous media (motion maps, deformation gradient, strain measures — Green–Lagrange, Almansi, small-strain, principal stretches); stress theory (Cauchy stress tensor, traction, equilibrium equations, Piola stress measures); conservation/balance laws (mass, linear momentum, angular momentum, energy — first and second law); constitutive theory (frame indifference, material symmetry, isotropic/anisotropic linear elasticity, hyperelasticity, crystal elasticity classes); elastostatics and elastodynamics at the level of the Navier/Cauchy equations and basic wave solutions; linear and nonlinear plasticity (yield criteria — Tresca, von Mises, Drucker–Prager; flow rules — associated/nonassociated; hardening); viscoelasticity (Maxwell, Kelvin–Voigt, standard linear solid, Boltzmann superposition); fracture mechanics (Griffith energy criterion, stress intensity factors, J-integral, crack-tip fields); thin plates and shells (Kirchhoff–Love plate theory, membrane and bending shell theory); contact mechanics (Hertz theory and successors); micromechanics of heterogeneous media and composites (Eshelby inclusion theory, Mori–Tanaka, homogenization); biomechanics applications at the level of soft tissue mechanics and soft matter elasticity (introductory — full treatment → D38); experimental methods for measuring mechanical response; foundational history from Galileo to the modern era.

**Out of scope (deferred):**
- Full elastodynamic wave propagation (seismology-grade, guided waves, anisotropic wavefronts) → **D10** (D09 derives the governing equations and basic P/SV/SH wave solutions; D10 owns acoustic and wave-mechanics elaboration).
- Turbulent and nonequilibrium fluid continuum → **D08**; D09 uses D08-light (continuum hypothesis, divergence theorem, Navier–Stokes analogy) only.
- Microscopic derivation of elastic constants from interatomic potentials / lattice dynamics → **D27** (D09 states crystal-symmetry classes and the Voigt scheme; quantum bonding → D19/D27).
- Materials processing, phase diagrams, detailed materials characterization databases → **D28**.
- Computational methods in depth (FEM, XFEM, peridynamics algorithms) → **D42** (D09 presents the mathematical formulations; D42 owns numerical implementation).
- Geophysical-scale deformation (plate tectonics, mantle convection) → **D37** (D09 owns the constitutive/balance-law toolkit).
- Biomechanical systems, physiology, soft-matter chemistry → **D38**; D09 covers tissue-scale elastic/plastic models only.
- Relativistic continuum mechanics (relativistic hydrodynamics, elasticity in GR) → **D16**/**D17**.
- Thermodynamic foundations of dissipation (entropy production inequalities) → **D06/D07** (D09 uses Clausius–Duhem and Coleman–Noll style results as stated tools).

## 3. Branch/subdiscipline map

1. Kinematics of continuous media (motion, displacement, deformation gradient, strain tensors, rate-of-deformation, convected vs spatial descriptions, polar decomposition)
2. Stress theory (traction, Cauchy stress tensor, stress objectivity, principal stresses, equilibrium)
3. Balance laws (mass, momentum, angular momentum, energy; local/global forms; Reynolds transport theorem)
4. Constitutive equations (axioms, objectivity, symmetry; linear elasticity; hyperelasticity; anisotropy; crystal classes; thermodynamic restrictions)
5. Elastostatics (Navier equation, Galerkin vector, potentials, Saint-Venant torsion, plane problems, Michell solution, Airy stress function)
6. Elastodynamics (Cauchy wave equation, P/SV/SH waves, Rayleigh/Love/Sommerfeld surface waves, resonance)
7. Plasticity (yield criteria, flow theory, hardening/softening, limit analysis, slip-line fields, incremental vs deformation theory)
8. Viscoelasticity (spring–dashpot models, Boltzmann superposition, correspondence principle, relaxation spectrum)
9. Fracture mechanics (Griffith, Irwin stress intensity, crack-tip singular fields, J-integral, cohesive zone, fatigue crack growth)
10. Thin plates & shells (Kirchhoff plate theory, von Kármán nonlinear plate, membrane theory, Love–Kirchhoff shell equations, buckling)
11. Contact mechanics (Hertz, adhesive contact JKR/DMT, contact of rough surfaces, fracture-contact coupling)
12. Micromechanics & composites (Eshelby tensor, dilute and concentrated suspensions, homogenization, laminate theory, failure of composites)
13. Biomechanics-adjacent elasticity (soft tissue models, arterial wall models, indentation tests — introductory)
14. Experimental methods (tension/compression/bending/torsion testing, digital image correlation, nanoindentation, acoustic resonance, high-strain-rate testing)
15. Historical development (Galileo → Coulomb → Navier/Poisson/Lamé → Cauchy → Green → Kelvin → Kirchhoff → Love → Eshelby → Griffith → Irwin → modern)

## 4. Mathematical prerequisites

Multivariable calculus; vector and tensor algebra; index notation and Einstein summation (D03); divergence/gradient theorems in 3D; ordinary and partial differential equations (elliptic/hyperbolic); calculus of variations and minimization of functionals (D02); Fourier transforms; complex analysis for 2D elasticity potentials; basic eigenvalue theory for principal stresses; energy methods (Dirichlet/Neumann, Rayleigh–Ritz, Galerkin — statement level; implementation → D42). D03 supplies Green's functions, special functions (Bessel for cylinders, spherical harmonics), and tensor calculus formalism.

## 5. Notation conventions (fixed for this treatise)

- Reference configuration X (material/Lagrangian coordinates); current configuration x (spatial/Eulerian coordinates).
- Motion map χ(X,t); displacement u = x − X (or u(x,t) in spatial form).
- Deformation gradient F = ∂x/∂X; J = det F; Green–Lagrange strain E = ½(FᵀF − I); Almansi strain e = ½(I − F⁻ᵀF⁻¹); small strain ε = ½(∇u + ∇uᵀ).
- Stress: Cauchy σ (true/spatial stress, symmetric); first Piola P = JσF⁻ᵀ; second Piola S = JF⁻¹σF⁻ᵀ (symmetric).
- Vectors bold (**u**, **t**, **b**); tensors upright bold or with indices σ_ij; principal quantities with circumflex (σ̂₁ ≥ σ̂₂ ≥ σ̂₃).
- Elastic constants: Lamé λ, μ; Young's modulus E, Poisson's ratio ν, bulk modulus K, shear modulus G (= μ).
- SI units throughout: Pa = N/m² for stress; m for displacement; s for time; J for energy; J/m² for fracture energy release rate G (distinct from shear modulus — flag).
- Index convention: i,j,k ∈ {1,2,3}; ∂/∂X_i = ∂_i; σ_ij,j ≡ ∂σ_ij/∂x_j.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D01 Classical Mechanics | D01 covers rigid bodies and hydrostatics; all deformable-media content lives in D09. D09 cites D01 for particle/rigid-body limits only. |
| D02 Analytical Mechanics | Lagrangian/Hamiltonian frameworks assumed as tools; D09's variational principles are continuum field versions (statement level). |
| D03 Mathematical Physics | PDE/Green's function/special-function results cited as tools; proofs → D03. |
| D04 Measurement | D09 states physical quantities; metrology → D04. |
| D06 Thermodynamics | Clausius–Duhem inequality and free-energy formulations used as stated results; entropy/thermodynamic foundations → D06. |
| D08 Fluid Mechanics | Continuum hypothesis, Reynolds transport, divergence theorem assumed; Navier–Stokes and turbulence → D08. Incompressible Newtonian limit of momentum equation acknowledged as boundary case. |
| D10 Acoustics & Wave Mechanics | D09 derives elastodynamic equations and bulk/surface wave solutions; guided waves, seismological wave propagation, dispersion engineering → D10. |
| D27 Solid State Physics | Lattice dynamics, phonons, first-principles elasticity, crystal bonding → D27; D09 treats crystals as anisotropic continua with symmetry-derived constant sets. |
| D28 Materials Physics | Materials databases, characterization protocols, phase-property maps → D28; D09 owns mechanics of materials models. |
| D37 Geophysics | Mantle/crust/lithosphere applications, plate tectonics, earthquake source mechanics → D37 (D09 owns elastic/plastic constitutive toolkit). |
| D38 Biophysics | D09 covers tissue-scale elasticity/viscoelasticity models and soft-matter mechanics; physiology, cells, biomolecular mechanics → D38. |
| D42 Computational Physics | D09 presents strong/weak-form PDEs and variational formulations; FEM/XFEM/peridynamics implementation, solvers, code → D42. |
| D49 Nonlinear Dynamics | Dynamic bifurcation, chaos in continua → D49 (D09 covers elastic wave chaos only at preview level). |
| D17 GR | Relativistic elasticity and gravitational-wave source mechanics → D17/D35; D09 Newtonian only. |

## 7. Key figures and canonical contributions (verified)

- Ancient/pre-modern: Galileo *Discorsi* (1638) — beam bending proportionality, strength of materials; Mariotte, Parent, Coulomb predecessors in beam theory.
- 18th c.: Coulomb 1773 — "Essai sur laapplication de la théorie des moments aux problèmes de statique regardés relatifs à l'architecture" (first elasticity theory); Coulomb's torsion memoir (1784); Euler beam theory.
- Early 19th c.: Navier 1821 — first elasticity memoir, molecular hypothesis; 1827 — displacement-based formulation; Cauchy 1822 — stress tensor, linear elasticity equations; Poisson 1829 — ratio 1/4 controversy; Fresnel 1822 — transverse waves in solids.
- Mid 19th c.: Lamé 1852 *Leçons sur la théorie mathématique de l'élasticité des corps solides*; Green 1839 — strain energy, Green's strain; Stokes 1845; Kelvin (Thomson) — energy methods, ether models; Rankine; Saint-Venant 1855 — torsion, semi-inverse methods; Neumann.
- Late 19th c.: Kirchhoff 1850 — plate theory; Beltrami 1892 — stress functions; Morera 1892; Clebsch; Rayleigh 1877/1888 — energy methods, thin shell approximations.
- 20th c.: Love *A Treatise on the Elasticity of a Solid Body* (1892–1927 editions); Eshelby 1957/1970 — inclusion problem, energy-momentum tensor; Hill 1950 — plasticity theory; Koiter — shell stability; Hutchinson — crack-tip fields; Rice 1968 — J-integral; Griffith 1921 — fracture energy; Irwin 1957 — stress intensity factors; Barenblatt — cohesive zone; Prandtl/Reuss — slip-line and flow theories; Perzyna — viscoplasticity; Ziegler — plasticity foundations; Hill — uniqueness and bifurcation; Nemat-Nasser — micromechanics; Hill–Mandel homogenization.
- Modern frontier: phase-field fracture (Francfort–Marigo 1998, Bourdin), strain-gradient/plasticity size effects, finite-strain crystal plasticity, data-driven mechanics, multiscale modeling.

## 8. Landmark experiments/evidence

- Galileo's beam-breaking observations and two-books scaling argument (semi-quantitative).
- Coulomb's torsion experiments; Navier's molecular-theory era tests.
- Regnault/Value 1857–58 — discrepancy with Poisson's 1/4; resolved by Reuss/Clapeyron → ν ≈ 1/4–1/3 empirical range; modern: ν measured across materials (metals ~0.3, rubber ~0.5, auxetics negative).
- Cagniard–de la Rive experiments 1850s — transverse wave speed confirmation.
- Hertz 1882 contact experiments (glass on glass/lens).
- Griffith 1913–1921 glass-fiber strength tests → fracture energy concept.
- Irwin 1950s — photoelastic crack-tip field visualization; K-calibration tests.
- Modern: digital image correlation (DIC), in-situ SEM/TEM straining, nanoindentation, Brillouin microscopy, synchrotron diffraction strain mapping, high-rate Kolsky-bar testing.

## 9. Research literature (primary anchors)

Tier-1 primary: Galileo *Discorsi* (1638); Coulomb 1773 memoir + 1784 torsion; Navier 1821/1827 elasticity memoirs; Cauchy 1822 ("De la pression ou tension dans un corps solide"); Poisson 1829 ratio paper; Lamé 1852 treatise; Green 1839 "On the mathematical theory of the balance and motions of fluid substances of variable density"; Stokes 1845; Kirchhoff 1850 plate memoir; Love 1892 treatise; Griffith 1921 Phil. Trans. R. Soc. A; Irwin 1957 J. Appl. Phys.; Eshelby 1957 Proc. R. Soc. A; Eshelby 1970 "Energy relations and the energy-momentum tensor"; Hill 1950 Phil. Mag.; Rice 1968 J. Appl. Mech. J-integral; Prandtl 1921 slip-line; Reuss 1930 flow theory; Perzyna 1963/1966 viscoplasticity; Ziegler 1959/1983 plasticity; Koiter 1969 stability; Hutchinson 1974 crack-tip fields; Rice & Rosengren 1968 HRR fields; Francfort & Marigo 1998 phase-field; Hill & Mandel homogenization papers.
Tier-2 texts (candidate set, verified real): Landau & Lifshitz *Theory of Elasticity* (Course vol. 7); Sadd *Elasticity: Theory, Applications, and Numerics*; Fung *Foundations of Solid Mechanics*; Gurtin, Fried & Anand *The Mechanics and Thermodynamics of Continua*; Gurtin *An Introduction to Continuum Mechanics*; Holzapfel *Nonlinear Solid Mechanics*; Bower *Applied Mechanics of Solids*; Tadmor & Miller *Modeling Materials*; Freund & Suresh *Thin Film Materials*; Barenblatt *The Mathematical Theory of Equilibrium Cracks*; Rice *Mechanics of Elastic Fracture*; Hills, Kelly & Dai *Mechanics of Elastic Composites*; Nemat-Nasser & Hori *Micromechanics*; Bigoni *Nonlinear Solid Mechanics*; Maugin *Continuum Mechanics Through the Twentieth Century*; Truesdell & Noll *The Non-Linear Field Theories of Mechanics*; Malvern *Introduction to the Mechanics of a Continuous Medium*; Timoshenko & Goodier *Theory of Elasticity*; Timoshenko *Theory of Plates and Shells*; Johnson *Contact Mechanics*; Kachanov *Fundamentals of the Theory of Plasticity*; Lubliner *Plastic Theory*; Bower *Applied Mechanics of Solids*; Dorfmann & Ogden *Nonlinear Continuum Mechanics*; Ogden *Non-Linear Elastic Deformations*; Reddy *An Introduction to Continuum Mechanics*; Lai, Rubin & Krempl *Introduction to Continuum Mechanics*; Fung *Biomechanics: Mechanical Properties of Living Tissues*; Humphrey *Cardiovascular Solid Mechanics*; Treloar *The Physics of Rubber Elasticity*; Hibbeler *Mechanics of Materials* (engineering bridge); Asaro & Lubarda *Mechanics of Solids and Materials*; Dieter *Mechanical Metallurgy*; Hosford & Caddell *Metal Forming*.
Tier-3 reviews/institutional: IUTAM congress volumes; *Journal of the Mechanics and Physics of Solids*, *International Journal of Solids and Structures*, *Journal of Elasticity*, *Archive for Rational Mechanics and Analysis*; CODATA elastic constants tables; NIST materials data; Eshelby biography resources.

## 10. Known pitfalls to avoid

- Cauchy stress symmetry vs. non-symmetric stress in couple-stress/micropolar theories — distinguish scope.
- First vs. second Piola stress misuse; S is symmetric but not a "true" spatial stress — flag conventions.
- Small-strain vs. finite-strain boundary; Green strain needed for rigid-body invariance.
- "Strain" vs. "stress" vs. "compliance"/"stiffness" matrix inversion conventions (Voigt notation order must be stated).
- Poisson's ratio: isotropic bounds −1 ≤ ν ≤ 0.5; "incompressible" ν = 0.5 is a limit, not literal.
- Fracture: energy release rate G vs. shear modulus G notation collision — disambiguate.
- J-integral path-independence requires conditions; J ≠ G under finite deformation without Eshelby correction.
- Plasticity: yield function ≠ flow rule; associated flow gives normality; deformation vs. incremental theory distinction.
- Viscoelasticity: Boltzmann superposition assumes linearity; time-temperature superposition is empirical.
- Shell theory: Kirchhoff (normals remain normal) vs. Mindlin (shear deformation) — declare which is used.
- Historical: Navier's molecular hypothesis was wrong yet his equations were right; Poisson's 1/4 ratio was empirical guesswork; Kirchhoff's plate theory predates a rigorous derivation — flag.
- Micromechanics: Eshelby result is for ellipsoidal inclusions in infinite matrix — not general.
- "Stress concentration" and "stress intensity" are different concepts (elastic field vs. singular crack field).

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75,000); hierarchical topic tree (S1) in TOC; Level A–E + S2 source-class tags inline; bibliography with ≥45 verified entries; audit file `audit/PHYS-D09_AUDIT.md` signed off before COMPLETE status.
