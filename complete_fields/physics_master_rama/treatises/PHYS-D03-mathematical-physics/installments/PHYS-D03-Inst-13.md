---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 2.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "3,063 (wc -w, this installment; cumulative 68,578 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 13 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Parts 1–5 complete (full Part-4 machinery + equation archive)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      3,063 (wc -w, this installment; cumulative 68,578 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 13 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–5 complete (full Part-4 machinery + equation archive)
PRIMARY SUBJECTS        Theoretical frameworks: operator/spectral, symmetry/group, variational, geometric, asymptotic, integrable, distributional; framework comparison
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: Operator theory, group theory, variational principles, differential geometry, asymptotics, integrable systems, rigged Hilbert spaces
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES        Stone; Reed–Simon; Kato; Courant–Hilbert; Lie; Olver; de Rham; Kobayashi–Nomizu; Gel'fand–Shilov; Schwartz; Calogero–Degasperis; Ablowitz–Clarkson
SECONDARY SOURCES      Arfken; Boas; Riley; Morse–Feshbach; Evans; Varadarajan; Hall; Sternberg; Bender–Orszag; Olver 1974; Drazin–Johnson
KNOWN LIMITATIONS:      Installments 14–30 pending; Part 3 residual (§3.8) optional pending audit; Parts 7–15 pending; integrable/distributional frameworks at statement level (full development → Ch. 19)
NEXT INSTALLMENT:       PHYS-D03-Inst-14.md (Part 7 Ch. 16 — problem archetypes: oscillation, transport, diffusion, waves, scattering, eigenvalues, boundary layers, turning points, resonances, multiscale, worked catalog)
```

**Installment:** 13 · **Parts covered:** Part 6 Ch. 15 — theoretical frameworks (§15.1–15.8): operator-theoretic, symmetry/group, variational, geometric, asymptotic, integrable, distributional/rigged-Hilbert frameworks + comparison table · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Parts 4–5 supplied the *tools* (analysis, special functions, asymptotics, functional analysis, symmetry, geometry) and the *objects* (the equation archive). Part 6 asks the reflexive question: *through which conceptual frameworks do these tools and objects cohere into physics?* Each chapter of Part 4 can be read as a framework — spectral theory, group theory, variational principles, geometry, asymptotics, integrability, distributions — and this chapter compares them: what each framework *predicts*, where it *fails*, and why physics uses all of them simultaneously rather than choosing one. The unifying claim, developed below: the frameworks are not competitors but *different coordinate systems on the same territory* — the equation of a physical system can be attacked from any of them, and the deepest results (Noether's theorem, the spectral theorem, IST) live at their intersections. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

# Chapter 15 — Theoretical Frameworks

## 15.1 The operator-theoretic framework

**Physics as spectral problem.** The deepest single idea of 20th-century mathematical physics: a physical system's states form a Hilbert space H, its observables/dynamics are self-adjoint operators on H, and *measurable quantities are spectral data* — eigenvalues of the Hamiltonian, resonances of the resolvent, thresholds of the continuous spectrum. Stationary states solve the eigenvalue equation Hψ = Eψ; time evolution is the unitary group e^{−iHt/ℏ} (Stone's theorem: every strongly continuous one-parameter unitary group has a self-adjoint generator — *the mathematical reason quantum dynamics exists*); perturbations are handled by resolvent expansions (the Born series of scattering theory → D20). Level A [D03-B30], [D03-B31], [D03-B32].

**What it predicts.** Discrete spectra for bound systems (atoms, nuclei, hadrons → D18/D19/D20); continuous spectra for scattering states; spectral widths = decay rates (resonances as complex eigenvalues of analytically continued Hamiltonians — the Feshbach/optical-model structure); sum rules and sum rules' violations as diagnostics. The framework's reach extends beyond quantum mechanics: normal-mode problems of acoustics/structures (§16.1), stability problems of fluids (§16.10), and the stability of equilibria in field theory are all spectral problems — *anything linear and time-translation-invariant is a spectral problem*. Level A [D03-B30], [D03-B13], [D03-B22].

**Where it strains.** Nonlinear systems have no spectral theorem — Navier–Stokes, Yang–Mills, general relativity are operator equations but not spectral problems in the linear sense; the framework must be supplemented by semigroup theory (for dissipative/parabolic problems — the Hille–Yosida theory, Level A [D03-B27]) or by nonlinear semigroup/mild-solution methods (Leray–Hopf, §5B). Level A for the statement.

## 15.2 The symmetry/group framework

**Groups generate equations.** Chapter 11 established the machinery; this framework's claim is that *symmetry is not a property of solutions but a generator of the equations themselves*: requiring an equation to be invariant under a group constrains its form (the most general Poincaré-invariant scalar field equation is the Klein–Gordon equation; the most general Lorentz-invariant vector equation is Maxwell's/Proca's). Selection rules, conserved currents (Noether → Ch. 12), and multiplet structure are all representation-theoretic consequences. Level A [D03-B33], [D03-B34], [D03-B25], [D03-B50].

**What it predicts.** Degeneracies (irreps are degenerate by symmetry — the (2l+1) of spherical harmonics, the 2j+1 of angular momentum); forbidden transitions (selection rules from representation theory — angular momentum Δl = ±1 for dipole transitions → D19); multiplet masses (Gell-Mann–Okubo formulas from SU(3) breaking → D19); and the very existence of gauge fields (local symmetry *requires* connection fields — the gauge principle → D21). Level A [D03-B33], [D03-B49], [D03-B50].

**Where it strains.** Most physical systems have only *approximate* symmetry — broken by perturbations, boundaries, or the vacuum itself (spontaneous symmetry breaking → D19/D21); the framework then needs perturbation theory around the symmetric limit, and the interesting physics lives in the breaking pattern, not the symmetric point. Level A.

## 15.3 The variational framework

**Laws as critical points.** Hamilton's principle (Ch. 12) makes mechanics and field theory variational: the physical path/field extremizes the action. The framework's power: (i) it generates the equations (EL equations) rather than postulating them; (ii) it makes conservation laws automatic (Noether); (iii) it connects to statistical mechanics (the partition function is a path integral — Euclidean action → D02); (iv) it supplies the direct methods (Tonelli) that produce weak solutions where classical ones fail (§5B, §12.3). Level A [D03-B40], [D03-B22].

**What it predicts.** The EL equations themselves (wave equation from the scalar-field action, Dirac equation from the Dirac action → D20/D21); conservation laws from symmetries; the existence of minimizers for coercive convex problems (direct methods); and — via the Euclidean path integral — the connection between quantum mechanics and statistical mechanics (the Wick rotation t → −iτ maps e^{iS/ℏ} to e^{−S_E/ℏ}, the Boltzmann weight → D02). Level A [D03-B40], [D03-B30].

**Where it strains.** Not all equations of physics are variational — dissipative systems (Navier–Stokes with viscosity, Fokker–Planck) have no action principle in the conservative sense; they require *dissipative* variational principles (Onsager–Machlup, GENERIC — beyond our bibliography's scope, Level C); and even when an action exists, the stationary point may be a saddle, not a minimum — the path integral is an oscillatory (Fresnel) integral requiring contour prescriptions (the iε prescription → D21). Level A for the limitations' existence; Level C for the advanced variational formulations.

## 15.4 The geometric framework

**Fields as sections, gauge as connection.** Chapter 13 supplied the machinery; this framework's claim: *physical fields are geometric objects on manifolds* — the electromagnetic potential is a connection 1-form on a U(1)-bundle, the metric is a tensor field, matter fields are sections of vector/spinor bundles, and curvature is the field strength. The framework unifies apparently different forces: gravity = curvature of spacetime (→ D17), electromagnetism = curvature of a line bundle, Yang–Mills = curvature of a principal bundle (→ D21). Level A [D03-B39], [D03-B36], [D03-B35].

**What it predicts.** The Bianchi identities (dF = 0 → ∇·B = 0, the homogeneous Maxwell equations — a geometric identity, not a dynamical assumption); topological quantization (Chern numbers → integer charges, monopoles → D11/D21); the equivalence principle (free fall = geodesic motion → D17); and the classification of possible field theories by bundle type. Level A [D03-B39], [D03-B36].

**Where it strains.** The framework is most powerful where the physics is already geometric (GR, gauge theory) but adds little where the geometry is incidental (most condensed-matter problems are effectively Euclidean); and it can obscure the computational content — geometric formulations are often less practical for explicit calculation than component methods (the reason both coexist in the literature). Level B for this assessment (expert consensus).

## 15.5 The asymptotic framework

**Multiscale physics.** Chapter 9 supplied the machinery; this framework's claim: *most of physics lives in asymptotic regimes* — ℏ small (semiclassical → D20), ε small (boundary layers, homogenization → D26), k large (geometric optics), Re large (boundary layers → D08), and the art is choosing and justifying the right asymptotic expansion. The framework is not an approximation scheme but a *theory of approximation* — with error control (§9.11) making it rigorous. Level A [D03-B23], [D03-B24].

**What it predicts.** The WKB quantization rules (Bohr–Sommerfeld → spectra approximately); the geometric-optics limit of waves (rays, caustics → D14); the boundary-layer structure of high-Re flows (→ D08); the homogenized equations of composite media (→ D26); and the connection formulas that link asymptotic regimes (Airy connections → tunneling → D20). Level A [D03-B23], [D03-B24].

**Where it strains.** Asymptotics fails at caustics, turning-point coalescence, and resonances — precisely where the interesting physics often lives (quantum chaos, scarred wavefunctions → D20); the framework needs uniform approximations (Langer, Pearcey → §19.6) and, at the deepest level, the exact methods of integrability (§15.6) or numerics (→ D42). Level A.

## 15.6 The integrable framework

**Exactly solvable nonlinear systems.** Chapter 19 develops this fully; at framework level: certain nonlinear PDEs (KdV, NLS, sine-Gordon, Toda, KP) possess *integrability* — Lax pairs L_t = [L,A] making the spectral problem isospectral, infinite conservation laws, soliton solutions, and the inverse scattering transform (IST) as a nonlinear Fourier transform. The framework's claim: *integrability is the nonlinear analogue of spectral theory* — the IST diagonalizes the nonlinear evolution in scattering data, exactly as Fourier diagonalizes linear translation-invariant problems (§7.1). Level A [D03-B42], [D03-B45], [D03-B48].

**What it predicts.** Solitons (stable localized solutions — the KdV soliton u = (c/2)sech²(√c(x−ct)/2) is the canonical example); finite-gap solutions (elliptic-function potentials → §8.12); the Painlevé property as an integrability detector (§8.13); and the deep connections between integrable systems, random matrices, and orthogonal polynomials (→ D26). Level A [D03-B42], [D03-B45].

**Where it strains.** Integrability is *rare* — most nonlinear PDEs are not integrable (the generic case is turbulence/chaos); the framework applies to idealized 1+1-dimensional systems, and real physical systems are perturbed away from integrability — the framework is a benchmark against which non-integrable behavior is measured, not a general-purpose tool. Level A.

## 15.7 The distributional/rigged-Hilbert-space framework

**Gelfand triples.** Quantum mechanics uses generalized eigenfunctions — plane waves e^{ikx}, delta-normalized scattering states — that are not in L². The **rigged Hilbert space** (Gelfand triple) Φ ⊂ H ⊂ Φ′ formalizes this: Φ = test functions (Schwartz space), H = L², Φ′ = tempered distributions; the generalized eigenvectors of a self-adjoint operator with continuous spectrum live in Φ′, and the spectral resolution is a *rigged* spectral theorem — the rigorous version of "plane waves are eigenfunctions of momentum." Level A [D03-B11], [D03-B30], [D03-B31].

**What it predicts.** The proper treatment of continuous spectra (scattering states are distributions, not L² functions); the rigged version of the spectral theorem; and the framework underlying axiomatic quantum field theory (field operators are operator-valued distributions — the Wightman axioms → D21). Level A [D03-B11], [D03-B30].

**Where it strains.** The framework is technically demanding and mostly invisible in applications — physicists use plane waves without worrying about rigging; its value is foundational (it makes the formalism *correct*) rather than computational. Level B for this assessment.

## 15.8 The comparison: what each framework predicts and where it fails

| Framework | Core claim | Predicts | Fails/strains for |
|---|---|---|---|
| Operator/spectral (§15.1) | Physics = spectral data of self-adjoint ops | Discrete spectra, resonances, sum rules | Nonlinear systems (NS, YM, GR) |
| Symmetry/group (§15.2) | Symmetry generates equations + selection rules | Degeneracies, multiplets, conservation laws | Broken/approximate symmetry physics |
| Variational (§15.3) | Laws = critical points of functionals | EL equations, Noether charges, weak solutions | Dissipative systems (no action) |
| Geometric (§15.4) | Fields = sections; gauge = connection | Topological quantization, Bianchi IDs | Computationally incidental geometry |
| Asymptotic (§15.5) | Physics lives in small-parameter regimes | WKB spectra, rays, boundary layers | Caustics, resonances, chaos |
| Integrable (§15.6) | Some nonlinear systems are exactly solvable | Solitons, finite-gap, IST | Generic nonlinear PDEs (most systems) |
| Distributional/RHS (§15.7) | Generalized eigenvectors rigorize continua | Continuous spectra, QFT foundations | Computationally invisible |

The table's lesson: *no framework is complete, and the interesting physics lives at their intersections* — quantum mechanics is operator theory + symmetry + distributions; general relativity is geometry + variational principle + (asymptotic) weak-field limits; integrable systems are spectral theory + geometry + asymptotics simultaneously. The mature practitioner reads a problem and asks "which framework makes this tractable?" — often the answer is a combination, and the frameworks of Part 4 are the shared vocabulary that makes the combination possible. Level A for the table's content; Level B for the interpretive framing.

**Worked example 15.1 — the infinite square well in three frameworks.** The 1D infinite well V = 0 on [0,L], ∞ outside, particle mass m — solved three ways:

*Operator/spectral:* H = −(ℏ²/2m)d²/dx² with Dirichlet BCs is self-adjoint with compact resolvent; eigenvalues E_n = n²π²ℏ²/(2mL²), eigenfunctions √(2/L)sin(nπx/L) — the spectral theorem's discrete output (§10.5). *Units:* ℏ²/(mL²) has units (J·s)²/(kg·m²) = J ✓.

*Variational:* extremize J[ψ] = ∫₀^L (ℏ²/2m)|ψ′|²dx subject to ∫|ψ|²dx = 1 — the Rayleigh quotient minimized by the ground state; EL equation gives −(ℏ²/2m)ψ″ = Eψ with the same eigenvalues — *the eigenvalue problem IS a variational problem* (the min-max principle: E_n = min over n-dim subspaces of max Rayleigh quotient — the rigorous content of "ground state minimizes energy").

*Asymptotic:* for large n, WKB quantization ∮pdx = nπℏ gives ∫₀^L √(2mE)dx = nπℏ → E_n = n²π²ℏ²/(2mL²) — *exact*, because the infinite well's action is linear in E and WKB is exact for infinite square wells (no turning-point corrections — the walls are infinitely steep). The three frameworks agree exactly — the unity of Part 6 demonstrated on the simplest nontrivial system. Level A [D03-B30], [D03-B40], [D03-B23].

**Figure 15.1 (described).** A "framework wheel" diagram: seven spokes radiating from a central hub labeled "equation of mathematical physics," each spoke a framework (operator/spectral, symmetry/group, variational, geometric, asymptotic, integrable, distributional) with its core claim and canonical example annotated; overlapping regions between adjacent spokes marked with the intersection results (operator∩symmetry = angular momentum theory; variational∩symmetry = Noether; asymptotic∩integrable = soliton limits; geometric∩variational = Einstein equations from the Hilbert action). The figure visualizes §15.8's thesis: the frameworks are coordinate systems on shared territory, and the deepest physics lives in the overlaps.

---

## SESSION CONTINUITY RECORD (Installment 13)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          6 — Theoretical Frameworks & Models
                       (Ch. 15 — complete this installment)
CURRENT CHAPTER:       Ch. 15 — Theoretical Frameworks (COMPLETE)
COMPLETED SECTIONS:    §15.1 operator-theoretic framework —
                       physics as spectral problem, Hψ=Eψ,
                       Stone's theorem unitary groups,
                       resolvent/Born series →D20, predicts
                       discrete/continuous spectra + resonance
                       widths, strains on nonlinear systems
                       (semigroup/mild solutions needed);
                       §15.2 symmetry/group framework — groups
                       generate equations (Poincaré→KG,
                       Lorentz→Maxwell/Proca), predicts
                       degeneracies/selection rules/multiplets/
                       gauge fields, strains on broken symmetry;
                       §15.3 variational framework — EL
guations from actions, Noether automatic, direct methods,
                       predicts conservation laws + weak
                       solutions + QM/stat-mech connection
                       (Wick rotation), strains on dissipative
                       systems (no action) + saddle-point
                       path integrals; §15.4 geometric
                       framework — fields as sections, gauge
                       as connection, predicts Bianchi IDs/
                       topological quantization/equivalence
                       principle, strains on computationally
                       incidental geometry; §15.5 asymptotic
                       framework — multiscale physics as
                       theory of approximation with error
                       control, predicts WKB spectra/rays/
                       boundary layers/homogenization,
                       strains at caustics/resonances/chaos;
                       §15.6 integrable framework — Lax pairs/
                       isospectral flows/IST as nonlinear
                       Fourier transform, predicts solitons/
                       finite-gap/Painlevé property, strains
                       on generic nonlinear PDEs; §15.7
                       distributional/RHS framework — Gelfand
                       triple Φ⊂H⊂Φ′, generalized eigenvectors,
                       rigged spectral theorem, QFT
                       foundations →D21, strains on
                       computational invisibility; §15.8
                       comparison table (7 frameworks ×
                       predicts/fails) + intersection thesis +
                       Worked 15.1 infinite well in 3
                       frameworks (spectral/variational/
                       asymptotic all give E_n=n²π²ℏ²/2mL²
                       exactly) + Figure 15.1 framework-wheel
                       description.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 Ch.16 problem archetypes COMPLETE
                       SCOPE (§16.1–16.11): oscillatory phenomena
                       (normal modes, eigenfunction expansions,
                       spectral decomposition); transport
                       (characteristics, domain of dependence,
                       finite propagation); diffusion (smoothing,
                       maximum principle, long-time asymptotics,
                       heat kernel); wave phenomena (d'Alembert,
                       Huygens + even-dim failure, geometric
                       optics, caustics); scattering (far-field,
                       radiation condition, Born approx →D20);
                       eigenvalue phenomena (Sturm oscillation,
                       nodal counts, Weyl law); boundary-layer
                       phenomena (matched asymptotics, Prandtl →
                       D08); turning-point/connection phenomena
                       (Airy transitions, WKB connections,
                       tunneling →D20); resonance phenomena
                       (Green's poles, quasi-normal modes,
                       width/lifetime); singular-perturbation/
                       multiscale (distinguished limits, secular
                       terms, homogenization →D26); worked-
                       example catalog 8–12 canonical problems
                       with all equations and checks.
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 3,063 (wc -w); cumulative
                       68,578 of 80,000 target
SOURCES CONSULTED:     Stone [B31]; Reed–Simon [B30]; Kato [B32];
                       Titchmarsh [B13]; Courant–Hilbert [B06];
                       Lie [B04]; Olver Lie [B25]; Ovsiannikov
                       [B26]; Gelfand–Fomin [B40]; de Rham [B38];
                       Kobayashi–Nomizu [B39]; Nakahara [B36];
                       Frankel [B35]; Gel'fand–Shilov [B11];
                       Schwartz [B10]; Calogero–Degasperis [B48];
                       Ablowitz–Clarkson [B42]; Drazin–Johnson
                       [B45]; Bender–Orszag [B23]; Olver 1974
                       [B24]; Varadarajan [B33]; Hall [B34];
                       Sternberg [B50]; Gilmore [B49]; Arfken
                       [B19]; Boas [B20]; Morse–Feshbach [B22];
                       Evans [B27]
EQUATIONS DOCUMENTED:  Hψ=Eψ; U(t)=e^{−iHt/ℏ} Stone's theorem;
                       Lax pair L_t=[L,A]; soliton u=(c/2)sech²
                       (√c(x−ct)/2); Gelfand triple Φ⊂H⊂Φ′;
                       Weyl/semiclassical frameworks as
                       statements; infinite-well E_n=n²π²ℏ²/
                       (2mL²) via 3 frameworks.
IMPORTANT CONCEPTS ESTABLISHED: physics= spectral problem;
                       observables=self-adjoint operators;
                       groups generate equations + selection
                       rules; variational laws + Noether;
                       geometric fields/gauge=connection;
                       asymptotics = theory of approximation;
                       integrability = nonlinear spectral
                       theory; Gelfand triple for continuous
                       spectra; frameworks as coordinate
                       systems — deepest physics at intersections
                       (QM=operator+symmetry+distributions;
                       GR=geometry+variational+asymptotics;
                       integrable=spectral+geometry+
                       asymptotics).
UNRESOLVED RESEARCH QUESTIONS: (carried) Navier–Stokes 3D
                       regularity; Yang–Mills mass gap;
                       Calderón stability; inverse spectral
                       problems; low-regularity well-posedness;
                       quantum unique ergodicity; resurgence
                       bibliography gap.
KNOWN ERRORS REQUIRING REVIEW: none in Inst-13; earlier
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-14.md —
                       Part 7 Ch. 16 PROBLEM ARCHETYPES
                       (§16.1–16.11): the "phenomena" of
                       mathematical physics as canonical problem
                       types — oscillatory (normal modes/
                       eigenfunction expansions/spectral
                       decomposition of ICs), transport
                       (characteristics/domain of dependence/
                       finite speed), diffusion (smoothing/
                       maximum principle/long-time asymptotics/
                       heat kernel), wave (d'Alembert/Huygens
                       odd-dim only/geometric optics/caustics),
                       scattering (far-field/radiation condition/
                       Born →D20), eigenvalue (Sturm oscillation/
                       nodal counts/Weyl law N(λ)~λ^{n/2}),
                       boundary layers (matched asymptotics/
                       Prandtl →D08), turning points (Airy/
                       WKB connections/tunneling →D20),
                       resonances (Green's poles/quasi-normal
                       modes/width=ℏ/lifetime), singular-
                       perturbation/multiscale (distinguished
                       limits/secular terms/homogenization
                       →D26), worked-example catalog 8–12
                       problems with all equations and unit
                       checks. Target ~5.5k words; this is the
                       applied-synthesis chapter — heavy on
                       worked examples with real numbers.
                       Then Parts 8–9 (Ch.17–18) in Inst-15.
```