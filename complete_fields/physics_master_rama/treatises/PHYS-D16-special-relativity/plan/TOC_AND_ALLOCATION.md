---
title: "PHYS-D16 SPECIAL RELATIVITY — TABLE OF CONTENTS & WORD ALLOCATION"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D16-special-relativity/plan/TOC_AND_ALLOCATION.md
document_type: treatise
last_reviewed: 2026-11-30
target: "75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24"
department: "IV — Modern Physics and Relativity | **Prerequisites:** D01, D03, D11 (statements may be cited, not re-derived)"
---
# PHYS-D16 SPECIAL RELATIVITY — TABLE OF CONTENTS & WORD ALLOCATION

**Target:** 75,000 words | **Installments planned:** 9 | **Research cutoff:** 2026-11-24
**Department:** IV — Modern Physics and Relativity | **Prerequisites:** D01, D03, D11 (statements may be cited, not re-derived)

## Installment plan

| Inst | File | Contents | Parts covered | Est. words |
|------|------|----------|---------------|------------|
| 01 | PHYS-D16-Inst-01.md | Front matter; Part 1; Part 2 §§2.1–2.6 (pre-relativity crisis: ether, Maxwell, Michelson–Morley, Lorentz) | 1, 2a | ~9,500 → **actual 4,401** |
| 02 | PHYS-D16-Inst-02.md | Part 2 §§2.7–2.11 (Einstein 1905, Minkowski, reception) + Part 3 Concepts | 2b, 3 | ~10,500 → **actual 6,151** |
| 03 | PHYS-D16-Inst-03.md | Part 4 Math Foundations + Part 5 Laws/Equations | 4, 5 | ~12,000 → **actual 7,986** |
| 04 | PHYS-D16-Inst-04.md | Part 6 Theoretical Frameworks (postulate approach, Lorentz approach, geometric, k-calculus, axiomatic) | 6 | ~8,500 → **actual 7,057** |
| 05 | PHYS-D16-Inst-05.md | Part 7 kinematics (§§7.1–7.6: simultaneity, dilation, contraction, Lorentz, Doppler, aberration, Thomas) — §7.7–7.12 moved to Inst-06 per continuity record | 7a | ~9,500 → **actual 8,737** |
| 06 | PHYS-D16-Inst-06.md | Part 7 cont. (§§7.7–7.12: 4-momentum/dynamics, EM field transformations, continuum, thermodynamics, causality, cross-checks) | 7b | ~9,500 → **actual 6,251** |
| 07 | PHYS-D16-Inst-07.md | Part 8 Experimental Foundations & Measurement | 8 | ~6,500 → **actual 5,061** |
| 08 | PHYS-D16-Inst-08.md | Part 9 Applications + Part 10 Advanced Topics | 9, 10 | ~8,500 → **actual 6,383** |
| 09 | PHYS-D16-Inst-09.md | Parts 11–15 (comparative, open problems, reference archive, synthesis, bibliography) | 11–15 | ~9,000 → **actual 10,070** |

*Actual-word mapping (verified by `wc -w`, 2026-11-24): Inst-01 = 4,401 · Inst-02 = 6,151 · Inst-03 = 7,986 · Inst-04 = 7,057 · Inst-05 = 8,737 · Inst-06 = 6,251 · Inst-07 = 5,061 · Inst-08 = 6,383 · Inst-09 = 10,070 · cumulative = 62,097 of 75,000 (~83%). **TREATISE COMPLETE — all 15 parts covered; status installments_complete_audit_pending.** Installments ran below plan estimates; remaining budget suggests either larger final installments or a possible 10th installment for Parts 11–15 if Part 7–10 coverage requires it — decided at writing time.*

*Note: filenames follow the corpus convention `PHYS-Dnn-Inst-k.md`; the Inst-01 label above is a planning typo corrected in-line — all files are `PHYS-D16-Inst-01.md` … `PHYS-D16-Inst-09.md`.*

## Hierarchical topic tree (S1: domain → part → chapter → section → subtopic)

```
PHYS-D16 Special Relativity
├── PART 1 — INTRODUCTION, SCOPE & DEFINITION (~4,500 w)
│   ├── 1.1 Identity of the discipline
│   │   ├── 1.1.1 Etymology: "special" (restricted to inertial frames) vs "general"
│   │   ├── 1.1.2 SR as kinematic + dynamical theory of flat spacetime
│   │   ├── 1.1.3 Minkowski spacetime as the stage
│   ├── 1.2 Objects of investigation
│   │   ├── 1.2.1 Events, worldlines, particles, fields
│   │   ├── 1.2.2 Inertial observers and frames
│   │   ├── 1.2.3 Signal propagation (light cones)
│   ├── 1.3 Central questions
│   │   ├── 1.3.1 How do measurements transform between inertial frames?
│   │   ├── 1.3.2 What is invariant? (c, interval, rest mass)
│   │   ├── 1.3.3 How do conservation laws generalize to 4-vectors?
│   │   ├── 1.3.4 What does covariance require of electromagnetism?
│   ├── 1.4 Boundaries of the discipline
│   │   ├── 1.4.1 Inertial frames only; accelerated frames → flag GR/non-inertial preview
│   │   ├── 1.4.2 Flat spacetime; curvature → D17
│   │   ├── 1.4.3 Classical (non-quantum) domain; QM interfaces → D20/D21
│   │   ├── 1.4.4 No gravitational fields; Newtonian gravity permitted only as test-particle motion
│   ├── 1.5 Relationship to neighboring fields
│   │   ├── 1.5.1 D01 classical mechanics (v≪c limit)
│   │   ├── 1.5.2 D11 electromagnetism (covariance requirement)
│   │   ├── 1.5.3 D17 GR (flat-spacetime foundation)
│   │   ├── 1.5.4 D20/D21 QM/QFT (covariant wave equations preview)
│   ├── 1.6 Branches and subdisciplines overview
│   └── 1.7 Contemporary relevance (GPS, accelerators, particle physics substrate)
│
├── PART 2 — COMPLETE HISTORICAL DEVELOPMENT (~7,500 w)
│   ├── 2.1 Pre-relativity physics: Newtonian absolute space/time; Galilean relativity
│   │   ├── 2.1.1 Galileo's ship thought experiment (1632)
│   │   ├── 2.1.2 Newton's absolute time and space (Principia 1687)
│   │   ├── 2.1.3 Absolute simultaneity as the Newtonian default
│   ├── 2.2 The luminiferous ether
│   │   ├── 2.2.1 Young–Fresnel–Maxwell ether: elastic medium for light
│   │   ├── 2.2.2 Maxwell's equations (1865) and the predicted wave speed c
│   │   ├── 2.2.3 Ether drag theories: Fresnel partial drag, Stokes, Lorentz
│   │   ├── 2.2.4 Ether as preferred frame: electromagnetic aether vs mechanical aether
│   ├── 2.3 The Michelson–Morley experiment and successors
│   │   ├── 2.3.1 Michelson–Morley (1887): null result, null analysis of fringe shift
│   │   ├── 2.3.2 Morley–Miller (1904–05), Kennedy–Thorndike (1932)
│   │   ├── 2.3.3 Modern null experiments: laser interferometry (Brillet–Hall 1979)
│   ├── 2.4 Lorentz's electron theory
│   │   ├── 2.4.1 Lorentz's theory of electrons (1892–1904)
│   │   ├── 2.4.2 Lorentz–FitzGerald contraction (1889 hypothesis)
│   │   ├── 2.4.3 Lorentz transformation as group property (Poincaré noted in 1905)
│   │   ├── 2.4.4 "Local time" and the Lorentz–Larmor–Poincaré program
│   ├── 2.5 Poincaré's contributions
│   │   ├── 2.5.1 "La dynamique de l'électron" (1905)
│   │   ├── 2.5.2 "Sur la dynamique de l'électron" (1906): four-vectors, Lorentz group
│   │   ├── 2.5.3 Poincaré–Einstein priority questions (historiography)
│   ├── 2.6 Einstein's 1905 papers
│   │   ├── 2.6.1 "Zur Elektrodynamik bewegter Körper" (Ann. Phys. 17:891, 1905)
│   │   ├── 2.6.1a Postulates: principle of relativity + constancy of c; operational simultaneity
│   │   ├── 2.6.1b Derivation of Lorentz transformation; addition of velocities; Doppler
│   │   ├── 2.6.2 "Ist die Trägheit eines Körpers von seinem Energieinhalt abhängig?" (Ann. Phys. 18:639, 1905)
│   │   ├── 2.6.3 Einstein's operational approach vs Lorentz's dynamical approach
│   ├── 2.7 Minkowski's geometric reformulation
│   │   ├── 2.7.1 "Raum und Zeit" (1908): spacetime, light cone
│   │   ├── 2.7.2 "Die Grundgleichungen" (1908–09): covariant electrodynamics
│   │   ├── 2.7.3 Einstein's initial resistance and later adoption
│   ├── 2.8 Reception and development (1905–1920s)
│   │   ├── 2.8.1 Kaufmann/Bucherer mass–velocity experiments
│   │   ├── 2.8.2 Experimental confirmations: Ives–Stilwell, Rossi–Hall
│   │   ├── 2.8.3 Popular reception; "dethroning of time" debates
│   │   ├── 2.8.4 Einstein–Minkowski–Hilbert–Noether reception networks
│   ├── 2.9 Historical controversies and misattributions
│   │   ├── 2.9.1 Einstein–Lorentz–Poincaré priority (fair attribution)
│   │   ├── 2.9.2 "Einstein alone" myth vs collaborative development
│   │   ├── 2.9.3 Ether debates: Lorentz's 1927 lecture, Einstein's shifting stance
│   └── 2.10 Modern historical scholarship
│
├── PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY (~9,000 w)
│   ├── 3.1 Spacetime concepts
│   │   ├── 3.1.1 Event; worldline; world-tube
│   │   ├── 3.1.2 Inertial frame; Lorentz frame; comoving frame
│   │   ├── 3.1.3 Simultaneity as frame-dependent convention
│   │   ├── 3.1.4 Proper time τ along a worldline
│   ├── 3.2 Kinematic quantities
│   │   ├── 3.2.1 Coordinate velocity vs proper velocity
│   │   ├── 3.2.2 Rapidity φ; β; γ
│   │   ├── 3.2.3 Relativistic velocity addition
│   │   ├── 3.2.4 Time dilation; length contraction; Lorentz factor
│   ├── 3.3 Dynamical quantities
│   │   ├── 3.3.1 Rest mass m (invariant); relativistic mass debate
│   │   ├── 3.3.2 Energy E; kinetic energy relativistic; rest energy mc²
│   │   ├── 3.3.3 Momentum **p** = γm**v**; 4-momentum p^μ
│   │   ├── 3.3.4 Force: Minkowski force vs Newtonian force; dp/dτ
│   ├── 3.4 Geometric concepts
│   │   ├── 3.4.1 Minkowski metric η_{μν}; interval ds²; signature conventions
│   │   ├── 3.4.2 Light cone; causal structure; timelike/null/spacelike
│   │   ├── 3.4.3 Lorentz group O(1,3); proper orthochronous subgroup SO⁺(1,3)
│   │   ├── 3.4.4 Lorentz invariants: p², s², E² − p²c²
│   ├── 3.5 Electromagnetic concepts in SR
│   │   ├── 3.5.1 4-potential A^μ; electromagnetic field tensor F^{μν}
│   │   ├── 3.5.2 Electric/magnetic fields as components of a tensor
│   ├── 3.6 Terminology distinctions
│   │   ├── 3.6.1 Time dilation vs gravitational redshift (→ D17)
│   │   ├── 3.6.2 Length contraction vs Lorentz–FitzGerald "real" contraction (historical)
│   │   ├── 3.6.3 Relativistic mass vs invariant mass (convention table)
│   │   ├── 3.6.4 Coordinate time t vs proper time τ
│   │   └── 3.6.5 Common misconceptions catalog (≥20 entries)
│
├── PART 4 — MATHEMATICAL FOUNDATIONS (~9,000 w)
│   ├── 4.1 4-vector notation and Minkowski metric
│   │   ├── 4.1.1 Index notation; raising/lowering; Einstein summation
│   │   ├── 4.1.2 Metric signature (+ − − −) and conversion from (− + + +)
│   │   ├── 4.1.3 Inner products and invariants
│   ├── 4.2 Lorentz transformations
│   │   ├── 4.2.1 Boost matrices Λ^μ_{\ ν}(β); composition; Wigner rotation
│   │   ├── 4.2.2 General Lorentz transformation; rotations; parity; time reversal
│   │   ├── 4.2.3 Rapidity: additive composition; rapidity plane
│   ├── 4.3 Group theory of the Lorentz group
│   │   ├── 4.3.1 O(1,3) structure; connected components; SO⁺(1,3)
│   │   ├── 4.3.2 Lie algebra so(1,3); boost and rotation generators
│   │   ├── 4.3.3 Casimir invariants; relation to mass and spin (spin → preview)
│   ├── 4.4 Spacetime diagrams as mathematical objects
│   │   ├── 4.4.1 Light-cone coordinates (u = ct − x, v = ct + x)
│   │   ├── 4.4.2 Lorentz transformations as hyperbolic rotations in (u,v)
│   │   ├── 4.4.3 Worldline geometry; rapidity as hyperbolic angle
│   ├── 4.5 Relativistic dynamics mathematics
│   │   ├── 4.5.1 4-velocity normalization u^μ u_μ = c²; proper-time derivative
│   │   ├── 4.5.2 4-momentum conservation; invariant mass of systems
│   │   ├── 4.5.3 Two-body kinematics; CM frame; Mandelstam-style invariants (intro, → D22)
│   ├── 4.6 Electromagnetic tensor calculus
│   │   ├── 4.6.1 F^{μν} construction from potentials; Maxwell equations covariant form
│   │   ├── 4.6.2 Field transformations as Lorentz transformation of a tensor
│   ├── 4.7 Calculus needs
│   │   ├── 4.7.1 Hyperbolic functions; rapidity calculus
│   │   ├── 4.7.2 ODEs for accelerated motion (hyperbolic motion, Rindler — preview)
│   └── 4.8 Numerical methods intro → defer to D42
│
├── PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (~9,000 w)
│   ├── 5.1 The two postulates
│   │   ├── 5.1.1 Principle of relativity (inertial frames indistinguishable)
│   │   ├── 5.1.2 Constancy of the speed of light in vacuum
│   ├── 5.2 Transformation laws
│   │   ├── 5.2.1 Lorentz transformation equations (boost along x)
│   │   ├── 5.2.2 Velocity addition formula; aberration formula
│   ├── 5.3 Kinematic laws
│   │   ├── 5.3.1 Time dilation Δt = γΔτ
│   │   ├── 5.3.2 Length contraction L = L₀/γ
│   │   ├── 5.3.3 Relativity of simultaneity Δt' = γ(vΔx/c²)
│   │   ├── 5.3.4 Relativistic Doppler (longitudinal + transverse)
│   │   ├── 5.3.5 Aberration; headlight effect; Terrell rotation
│   ├── 5.4 Dynamic laws
│   │   ├── 5.4.1 4-momentum p^μ = (E/c, **p**); E = γmc²; **p** = γm**v**
│   │   ├── 5.4.2 Energy–momentum relation E² = p²c² + m²c⁴
│   │   ├── 5.4.3 Conservation laws: ∂_μ T^{μν} = 0 → particle level
│   │   ├── 5.4.4 Minkowski force F^μ = dp^μ/dτ; dp^μ/dt = **F**
│   │   ├── 5.4.5 Relativistic Lagrangian ℒ = −mc²√(1−v²/c²)
│   │   ├── 5.4.6 Relativistic kinetic energy; work-energy theorem relativistic form
│   ├── 5.5 Electrodynamic laws
│   │   ├── 5.5.1 Covariant Maxwell equations ∂_μ F^{μν} = μ₀J^ν; ∂_[μ F_{νρ]} = 0
│   │   ├── 5.5.2 Field transformation laws E', B'
│   │   ├── 5.5.3 Lorentz force 4-vector form dp^μ/dτ = qF^{μν}u_ν
│   ├── 5.6 Equation catalog
│   │   ├── 5.6.1 Catalog table: name, equation, symbols, units, validity, level tag
│   │   └── 5.6.2 Newtonian limit verification for each law
│
├── PART 6 — THEORETICAL FRAMEWORKS & MODELS (~7,500 w)
│   ├── 6.1 Postulate-based kinematics (Einstein 1905)
│   │   ├── 6.1.1 Operational simultaneity via light signals
│   │   ├── 6.1.2 Derivation of Lorentz transformation from postulates
│   ├── 6.2 Lorentz–Poincaré dynamical approach
│   │   ├── 6.2.1 Ether + Lorentz transformations as dynamical contraction
│   │   ├── 6.2.2 Why Lorentz's theory failed as a fundamental theory (contraction undetectable, group property noted by Poincaré)
│   ├── 6.3 Minkowski geometric framework
│   │   ├── 6.3.1 Spacetime as 4-dim pseudo-Euclidean manifold
│   │   ├── 6.3.2 Worldlines as geodesics of flat spacetime
│   │   ├── 6.3.3 Principle of relativity as geometric symmetry
│   ├── 6.4 4-vector / tensor formalism
│   │   ├── 6.4.1 Manifestly covariant formulation
│   │   ├── 6.4.2 Relation to modern field theory language (→ D21)
│   ├── 6.5 k-calculus (Bondi)
│   │   ├── 6.5.1 Radar method; k-factor; Doppler + radar combined
│   │   ├── 6.5.2 Comparison with standard formalism
│   ├── 6.6 Pedagogical alternative formulations
│   │   ├── 6.6.1 Bohm's axiomatic/operational approach
│   │   ├── 6.6.2 Diagrammatic approach (Taylor–Wheeler)
│   │   ├── 6.6.3 Algebraic/geometric (hyperbolic) approach (Ungar rapidity)
│   ├── 6.7 Framework comparison table
│   │   └── Postulates, variables, strengths, weaknesses, target audience
│
├── PART 7 — PHYSICAL PHENOMENA & MECHANISMS (~10,000 w, two installments)
│   ├── 7.1 Relativity of simultaneity
│   │   ├── 7.1.1 Einstein train platform; train–platform scenario
│   │   ├── 7.1.2 And–or logic; simultaneity as convention
│   ├── 7.2 Time dilation
│   │   ├── 7.2.1 Light-clock derivation; general clock argument
│   │   ├── 7.2.2 Proper time maximization (Minkowski inequality statement)
│   │   ├── 7.2.3 Twin paradox resolution (acceleration asymmetry; Rindler preview)
│   ├── 7.3 Length contraction
│   │   ├── 7.3.1 Rod-and-gauge derivation; relativity-of-simultaneity necessity
│   │   ├── 7.3.2 Penrose–Terrell rotation; visual appearance vs measurement
│   │   ├── 7.3.3 What is contracted: simultaneity-defined length only
│   ├── 7.4 Lorentz transformation and velocity addition
│   │   ├── 7.4.1 Inverse and composition; Wigner rotation (Thomas precession link)
│   │   ├── 7.4.2 c as speed limit: proof that no massive signal exceeds c
│   ├── 7.5 Doppler effect and aberration
│   │   ├── 7.5.1 Longitudinal Doppler; transverse Doppler; relativistic formula
│   │   ├── 7.5.2 Aberration; headlight effect; Terrell–Penrose rotation
│   ├── 7.6 Thomas precession
│   │   ├── 7.6.1 Rotating-frame spin-orbit coupling intro; factor ½ correction
│   ├── 7.7 Relativistic dynamics
│   │   ├── 7.7.1 4-momentum; rest energy; kinetic energy expansion (post-Newtonian series)
│   │   ├── 7.7.2 Mass–energy equivalence E = mc² interpretation
│   │   ├── 7.7.3 Collisions: elastic, inelastic, pair production threshold; CM frame
│   │   ├── 7.7.4 Energy–momentum conservation as the fundamental law
│   ├── 7.8 Electrodynamics in SR
│   │   ├── 7.8.1 Field transformations E', B'; unification of E and B
│   │   ├── 7.8.2 Covariance of Maxwell's equations; Lorentz force 4-vector
│   │   ├── 7.8.3 Relativistic particle Lagrangian; charged-particle motion
│   │   ├── 7.8.4 Radiation covariance preview (→ D12)
│   ├── 7.9 Relativistic continuum (introductory)
│   │   ├── 7.9.1 Perfect-fluid stress-energy tensor T^{μν} = (ρ+P/c²)u^μu^ν − Pg^{μν}
│   │   ├── 7.9.1a Continuity + Euler equations relativistic form
│   │   ├── 7.9.2 Newtonian limit recovery
│   ├── 7.10 Relativistic thermodynamics (debates)
│   │   ├── 7.10.1 Planck–Ott vs Einstein–Landsberg temperature transformations
│   │   ├── 7.10.2 Modern consensus: thermodynamics frame-independent at equilibrium
│   ├── 7.11 Causality and superluminal phenomena
│   │   ├── 7.11.1 No-signaling proof from Lorentz invariance
│   │   ├── 7.11.2 Apparent superluminal motion in jets (kinematic explanation; → D34)
│   ├── 7.12 Pedagogical cross-checks
│   │   └── Re-derivation of key results via 3 alternative frameworks
│
├── PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT (~6,000 w)
│   ├── 8.1 Ether-drift experiments
│   │   ├── 8.1.1 Michelson–Morley (1887); Morley–Miller; modern laser versions
│   │   ├── 8.1.2 Kennedy–Thorndike (1932); Ives–Stilwell (1938/1941)
│   ├── 8.2 Time dilation tests
│   │   ├── 8.2.1 Muon decay: Rossi–Hall (1941); Frisch–Smith (1963)
│   │   ├── 8.2.2 Hafele–Keating (1971); GPS operational corrections (Ashby review)
│   │   ├── 8.2.3 Optical-clock transport tests (Chou et al. 2010); modern clock comparisons
│   ├── 8.3 Mass–energy equivalence tests
│   │   ├── 8.3.1 Kaufmann/Bucherer mass–velocity experiments
│   │   ├── 8.3.2 Annihilation e⁺e⁻ → γγ; mass defect applications (→ D23)
│   ├── 8.4 Relativistic dynamics tests
│   │   ├── 8.4.1 Accelerator confirmation of E² = p²c² + m²c⁴ (PDG)
│   │   ├── 8.4.2 Synchrotron radiation as SR test
│   ├── 8.5 Modern Lorentz-invariance tests
│   │   ├── 8.5.1 Optical cavity tests (Hermann et al. 2009; Tobar et al.)
│   │   ├── 8.5.2 Modern Ives–Stilwell-type laser spectroscopy (Botermann et al. 2014)
│   │   ├── 8.5.3 SME (Standard-Model Extension) constraints — preview → D25/D46
│   ├── 8.6 Experimental methodology
│   │   ├── 8.6.1 Clock comparisons; systematic uncertainties; reproducibility
│
├── PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS (~5,250 w)
│   ├── 9.1 Particle accelerators and colliders
│   │   ├── 9.1.1 Relativistic beam dynamics (kinematic level; engineering → D45)
│   │   ├── 9.1.2 Threshold energies; collider kinematics
│   ├── 9.2 Astrophysics and space science
│   │   ├── 9.2.1 GPS and relativistic navigation
│   │   ├── 9.2.2 Relativistic jets and apparent superluminal motion (kinematic level)
│   │   ├── 9.2.3 Cosmic-ray physics; GZK cutoff context
│   ├── 9.3 Medical and industrial applications
│   │   ├── 9.3.1 Medical accelerators (radiotherapy physics → D40)
│   │   ├── 9.3.2 Nuclear industry mass–energy applications
│   ├── 9.4 Technology substrate
│   │   ├── 9.4.1 All particle physics experiments rely on SR kinematics
│   │   ├── 9.4.2 Precision timing and frequency standards
│
├── PART 10 — ADVANCED & SPECIALIZED TOPICS (~6,000 w)
│   ├── 10.1 Accelerated motion and Rindler coordinates (intro)
│   │   ├── 10.1.1 Hyperbolic motion; Rindler horizon preview → D17
│   ├── 10.2 Advanced kinematics
│   │   ├── 10.2.1 Thomas precession derivation; Wigner rotation
│   │   ├── 10.2.2 Relativistic aberration and celestial sphere distortion
│   ├── 10.3 Stress-energy tensor and relativistic continuum (advanced)
│   │   ├── 10.3.1 T^{μν} for dust, perfect fluid, EM field
│   │   ├── 10.3.2 Conservation laws and their physical meaning
│   ├── 10.4 Tachyons and FTL speculation (Level E)
│   │   ├── 10.4.1 Tachyon kinematics; causal paradoxes; reinterpretation principle
│   │   ├── 10.4.2 Why tachyons are almost certainly unphysical (experimental + theoretical)
│   ├── 10.5 Mathematical extensions
│   │   ├── 10.5.1 Lorentz group representation theory preview (spinors → D20/D21)
│   │   ├── 10.5.2 Conformal group SO(2,4) intro (→ D21)
│   ├── 10.6 Quantum interfaces (preview only)
│   │   └── Klein–Gordon/Dirac equations as covariant wave equations; spin-statistics preview
│
├── PART 11 — COMPARATIVE ANALYSIS & SCIENTIFIC RELATIONSHIPS (~2,250 w)
│   ├── 11.1 SR vs classical mechanics (D01): Galilean limit; where classical fails
│   ├── 11.2 SR vs electromagnetism (D11/D12): Maxwell's equations as the forcing function
│   ├── 11.3 SR vs general relativity (D17): flat vs curved; what GR adds
│   ├── 11.4 SR vs quantum mechanics/QFT (D20/D21): classical covariance vs quantized fields
│   ├── 11.5 SR vs statistical mechanics (D07): relativistic gases
│   ├── 11.6 SR vs cosmology (D33): kinematic vs metric redshift
│
├── PART 12 — OPEN PROBLEMS & RESEARCH FRONTIERS (~2,250 w)
│   ├── 12.1 Precision tests of Lorentz invariance (SME parameters)
│   ├── 12.2 Relativistic thermodynamics: nonequilibrium formulation
│   ├── 12.3 Quantum-gravity-induced Lorentz violation (→ D46)
│   ├── 12.4 Tachyon/FTL status (speculative; Level E)
│   ├── 12.5 Interface questions: classical-quantum boundary in SR
│
├── PART 13 — REFERENCE & TECHNICAL ARCHIVE (~3,000 w)
│   ├── 13.1 Glossary (~150 terms)
│   ├── 13.2 Equation index
│   ├── 13.3 Symbol index
│   ├── 13.4 Physical constants (c, m_e, etc. — CODATA 2022)
│   ├── 13.5 SI units and conversions
│   ├── 13.6 Mathematical identities (rapidities, Lorentz invariants)
│   ├── 13.7 Experimental reference tables (key experiments, dates, results)
│   ├── 13.8 Historical timeline (1887–present)
│   ├── 13.9 Important scientists table
│   ├── 13.10 Landmark publications list
│   ├── 13.11 Recommended textbooks
│
├── PART 14 — CRITICAL SCIENTIFIC SYNTHESIS (~1,500 w)
│
└── PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE (~2,250 w)
    └── Tiered, annotated, verified bibliography
```

## Word-allocation summary

| Part | Words |
|------|-------|
| 1 | 4,500 |
| 2 | 7,500 |
| 3 | 9,000 |
| 4 | 9,000 |
| 5 | 9,000 |
| 6 | 7,500 |
| 7 | 10,000 |
| 8 | 6,000 |
| 9 | 5,250 |
| 10 | 6,000 |
| 11 | 2,250 |
| 12 | 2,250 |
| 13 | 3,000 |
| 14 | 1,500 |
| 15 | 2,250 |
| **Total** | **75,000** |

## Notes on allocation adjustments

- Part 7 bumped to 10,000 (kinematics + dynamics + EM in SR is the heart of the discipline; exceeds the standard 10% by 2,500 — offset from Parts 1 and 11).
- Part 2 kept at 7,500 (history is rich but bounded; standard 10%).
- Part 10 at 6,000 standard 8%; includes Rindler, tachyons (Level E clearly flagged), representation preview.
- Installment count: 9 (D01 used 12 at ~6k each; D16's denser math justifies fewer, larger installments).
