---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-16.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 2.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "3,840 (wc -w, this installment; cumulative 81,028 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 16 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Parts 1–9 complete"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      3,840 (wc -w, this installment; cumulative 81,028 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 16 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–9 complete
PRIMARY SUBJECTS        Advanced topics: integrable systems, Painlevé transcendents/isomonodromy, inverse problems, spectral geometry, microlocal analysis, advanced asymptotics, singular perturbation, catastrophe theory, elliptic functions/modular forms, open research programs
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Research-level PDE/spectral/asymptotic theory; Riemann–Hilbert methods awareness
EXPERIMENTAL REQUIREMENTS: None (methods discipline)
PRIMARY SOURCES        Painlevé 1900; Milnor 1963; Hörmander; Olver 1974; Bender–Orszag; Ablowitz–Clarkson; Calogero–Degasperis; Drazin–Johnson; Andrews–Askey–Roy; DLMF; Courant–Hilbert; Bateman project
SECONDARY SOURCES      Arfken; Boas; Riley; Morse–Feshbach; Evans; John; Strauss; Reed–Simon; Titchmarsh; Ladyzhenskaya; Temam; Whittaker history; Dieudonné
KNOWN LIMITATIONS:      Installments 17–30 pending; Part 3 residual (§3.8) optional pending audit; Parts 11–15 pending; several topics at statement/intro level by design (research-frontier chapter); bibliography gaps flagged for resurgence, Arnold catastrophe theory, metrology
NEXT INSTALLMENT:       PHYS-D03-Inst-17.md (Parts 11+12 — Ch. 20 comparative analysis + Ch. 21 open problems)
```

**Installment:** 16 · **Parts covered:** Part 10 Ch. 19 — advanced & specialized topics (§19.1–19.10) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2; research-frontier claims explicitly flagged Level C/D.

**Editorial note on method.** Chapter 19 is the research-frontier chapter — the topics where mathematical physics is still being made. Each section states the problem, the established results, and the open frontier; Level C/D epistemic tags mark claims that are active research rather than settled theory. The organizing thread: the same structures that solved the classical problems (spectral theory, integrability, asymptotics, geometry) reappear at research depth — inverse problems ask what spectra/images determine, spectral geometry asks what geometry spectra remember, microlocal analysis asks where singularities propagate, and integrable systems ask which nonlinear equations are secretly linear. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 10 — ADVANCED & SPECIALIZED TOPICS

# Chapter 19 — Advanced & Specialized Topics

## 19.1 Integrable systems: the exactly solvable nonlinear frontier

**The claim.** A nonlinear PDE is **integrable** if it can be solved exactly by a nonlinear analogue of Fourier analysis — the inverse scattering transform (IST). The mechanism (Lax, 1968): write the equation as a compatibility condition [L,A] = L_t for a Lax pair of operators; the spectrum of L is conserved (isospectral flow), and the scattering data of L evolve by simple phase factors — the nonlinear Fourier transform diagonalizes the dynamics. For KdV u_t + 6uu_x + u_xxx = 0 the Lax pair is L = −∂² + u, A = −4∂³ + 3(u∂ + ∂u); for NLS iψ_t + ψ_xx + 2|ψ|²ψ = 0 similarly (→ D49). Level A [D03-B42], [D03-B45], [D03-B48].

**Solitons.** The IST's output: solutions decompose into solitons (stable localized waves — the KdV one-soliton u = (c/2)sech²(√c(x−ct)/2), the NLS bright soliton ψ = ηsech(η(x−2ξt))e^{i(ξx+(η²−ξ²)t)}) plus radiation. Solitons are the particles of integrable field theory — they survive collisions with only phase shifts (the defining property → D49). Level A [D03-B42], [D03-B45].

**Painlevé property.** The integrability detector (§8.13): equations whose solutions have no movable branch points are integrable — the six Painlevé equations are the ODE prototypes; PDE analogues (the "integrable" PDEs) pass the Painlevé test (all solutions single-valued around movable singularities). The conjecture that Painlevé property ⟺ integrability is established for wide classes but not proven in full generality (Level C for the general statement; Level A for the test's utility [D03-B05], [D03-B42]).

**Where it stands.** IST is complete for 1+1-dimensional integrable systems; the classification of integrable PDEs is an active program (the Sato theory, Drinfeld–Sokolov hierarchies, discrete integrable systems — beyond our bibliography's depth); applications range from water waves (KdV was derived for shallow water → D49) to optical fibers (NLS → D49/D14) to Bose–Einstein condensates (Gross–Pitaevskii ≈ NLS → D20/D26). → D49 owns the physics.

## 19.2 Painlevé transcendents and isomonodromic deformations

**The transcendents.** Defined in §8.13; here at research level: the Painlevé equations PI–PVI have solutions (the Painlevé transcendents) that are *new* special functions — not expressible in terms of previously known functions, with connection formulas relating asymptotics at different singular points (the 20th-century analogue of Bessel's connection formulas, developed by Its–Kapaev–Novokshenov — **bibliography gap**: no dedicated monograph in BIBLIOGRAPHY; DLMF covers special functions but not the Painlevé connection theory; flag for Part 15). Level A for existence/classification [D03-B05], [D03-B14], [D03-B42].

**Isomonodromic deformations.** The deep structure: the Painlevé equations describe deformations of linear systems ∂_zΨ = A(z,t)Ψ with *fixed monodromy* (the singularities' monodromy data don't change as t varies) — "isomonodromic" = same monodromy. This is the Riemann–Hilbert problem in inverse-scattering form: the Painlevé transcendents are the tau-functions of isomonodromic families, and they appear as scaling limits of integrable PDE solutions (KdV → PII in the small-dispersion limit; sine-Gordon → PIII; Painlevé I as the KdV tritronquée solution's equation). The conjectural picture — Painlevé transcendents as the "special functions of integrable systems" — is supported by extensive evidence but the full theory is research-level (Level C/D for the broad claims; Level A for the specific connections [D03-B42], [D03-B45]).

**Physical appearances.** Random-matrix theory (gap probabilities in Gaussian ensembles are Painlevé transcendents — the sine-kernel determinant solves PII, the hard-edge solves PIII, the soft-edge solves PII → D26-adjacent); orthogonal-polynomial asymptotics (the Freud weights → PII-type); and the two-dimensional Ising model (its correlation functions are Painlevé VI → D26-adjacent). The transcendents are the "atoms" of integrable structure — wherever integrability appears, they are the irreducible functions. → D49/D26 for physics.

## 19.3 Inverse problems: Calderón, Gel'fand, and the uniqueness–stability frontier

**The problem class.** Forward problems map cause → effect (sources → fields, potentials → scattering); inverse problems reverse the map — recover the cause from measurements. They are *the* canonical ill-posed problems of Hadamard's triad (§4.2): solutions may not exist, may not be unique, and are unstable under data perturbations — the Calderón problem's stability is only logarithmic ( exponentially ill-posed), which is why EIT/CT need regularization (→ D41). Level A [D03-B27], [D03-B15].

**Calderón problem.** Recover the conductivity γ(x) inside a domain from the Dirichlet-to-Neumann map Λ_γ: u|_∂Ω → ∂_n u|_∂Ω (boundary voltage → boundary current measurements). Calderón's 1980 result: γ is uniquely determined in dimensions ≥ 3 (for smooth γ) — the DN map determines the conductivity uniquely; the proof uses complex geometrical optics solutions (exponentially growing solutions e^{ζ·x} with ζ·ζ = 0) — a masterpiece of PDE technique. Stability is logarithmic: errors in boundary data amplify exponentially in the interior — the fundamental limit of EIT (→ D41). Level A for the mathematics (Calderón 1980; the modern literature is vast — our bibliography covers the framework via [D03-B27], [D03-B15]; specific papers not in bibliography — flag as gap for the detailed treatment). Level A for uniqueness; Level A for logarithmic stability (standard result).

**Gel'fand inverse spectral problem.** Recover the potential q(x) in −u″ + qu = λu from the spectral data (eigenvalues + norming constants, or two spectra). Gel'fand–Levitan–Marchenko theory solves it for the half-line/full-line Schrödinger operator — the spectral data determine the potential uniquely (Borg–Marchenko theorem: two spectra determine the potential). The inverse problem underlies the Gel'fand–Levitan equation of quantum scattering → D20. Level A [D03-B13], [D03-B30].

**The open frontier.** Uniqueness in low regularity (L^p potentials, singular potentials — the Calderón problem for merely bounded measurable conductivities was resolved affirmatively in 2013 by Haberman–Tataru for Lipschitz γ, and the L^∞ case is still open — Level A for the state of the art as of cutoff, though the specific papers postdate our bibliography — flag as research-frontier with appropriate epistemic care); inverse problems for nonlinear equations; and the deep question of *what spectral/geometric data determine what* — the meta-question of spectral geometry (§19.4). → D41 owns the applications.

## 19.4 Spectral geometry: "Can one hear the shape of a drum?"

**Kac's question.** In 1966 Mark Kac asked: do the eigenfrequencies of a drum determine its shape? The eigenvalues of −∇² on a domain with Dirichlet BCs are the drum's tones; the question is whether the spectrum determines the domain. The answer is **no in general** — Gordon–Webb–Wolpert (1992) constructed isospectral non-isometric planar domains (drums that sound identical but have different shapes — "You can't hear the shape of a drum" is the famous paper title); but the spectrum *does* determine a great deal: the Weyl law gives the area (§16.6), the heat-kernel expansion gives perimeter and curvature integrals, and for special classes (simply connected, analytic) the question remains partially open. Level A [D03-B13], [D03-B30], [D03-B31].

**The heat-kernel connection.** The small-time asymptotics of Tr(e^{tΔ}) = Σe^{−λ_n t} encode geometric invariants: Tr ~ (4πt)^{−n/2}[Vol + (√π/2)t·Area(∂Ω) + t²·(curvature integral) + ⋯] — *the spectrum's high-energy limit is a generating function for geometric data*. The inverse spectral problem asks which coefficients are determined by the spectrum and which require more data — an active research area connecting spectral theory to geometry (→ D17-adjacent). Level A [D03-B13], [D03-B30].

**Where it stands.** Spectral geometry is a living field: the heat-kernel coefficients, the wave-trace invariants (Singularity of Tr(cos(t√Δ)) at t = length of closed geodesics — the lengths of periodic orbits are audible in the spectrum!), and inverse spectral theory for surfaces/graphs are all active. The periodic-orbit connection — the Selberg trace formula for hyperbolic surfaces relates the spectrum to closed geodesics — is one of the deepest results connecting spectral theory and geometry (→ D17/D20-adjacent; Level A for existence [D03-B13]).

## 19.5 Microlocal analysis (introductory)

**The idea.** Classical analysis asks about functions; microlocal analysis (Hörmander's school [D03-B15]) asks about functions *and their singularities in phase space* — the wavefront set WF(u) ⊂ T*X records not just where u is singular but *in which directions* (which frequencies/covectors). The propagation-of-singularities theorem: for a hyperbolic operator P, WF(u) propagates along the bicharacteristics of the principal symbol — *singularities travel along rays*, the microlocal version of the domain-of-dependence theorem (§5.4, §16.4). Level A [D03-B15].

**Pseudodifferential operators.** The ΨDOs generalize differential operators: an operator with symbol a(x,ξ) acts by a(x,D)u = ∫∫e^{i(x−y)·ξ}a(x,ξ)u(y)dydξ/(2π)^n — they form an algebra closed under composition (the symbolic calculus: σ(AB) ~ Σ(∂_ξ^α a)(D_x^α b)/α! — the asymptotic expansion that makes ΨDO theory work); they include all differential operators, their parametrices (approximate inverses — the machinery behind elliptic regularity), and the Fourier integral operators that solve hyperbolic problems. Level A [D03-B15].

**Why it matters.** Microlocal analysis is the rigorous language for: propagation of singularities (why waves focus at caustics — the wavefront set detects them), the uncertainty principle (a function and its Fourier transform can't both be localized — the wavefront-set version), spectral asymptotics (the Szegő/heat-kernel expansions are microlocal), and quantum chaos (the quantum ergodicity theorem — eigenfunctions of chaotic systems equidistribute in phase space, QUE being the stronger conjecture → D20). Level A [D03-B15]; Level B for the physics connections.

## 19.6 Advanced asymptotics: beyond WKB

**Uniform asymptotics beyond simple turning points.** The Langer approximation (§9.6) handles *simple* turning points (Airy). When turning points coalesce — double wells (two turning points merge), or higher-order degeneracies — the local model is no longer Airy but higher catastrophes: the **Pearcey integral** ∫e^{i(x⁴+tx²+sx)}dx for the cusp catastrophe, the **elliptic umbilic** for the next degeneration — the diffraction integrals of catastrophe theory (§19.8) are the uniform approximations for coalescing saddles. The uniform asymptotic expansion must remain valid through the coalescence — the error analysis is substantially harder (Olver's theory covers many cases; the general theory is research-level). Level A [D03-B24], [D03-B23]; Level C for the most general uniform theories.

**Hyperasymptotics and resurgence.** The optimal-truncation error of §9.11 is itself exponentially small — and can be computed by *hyperasymptotics* (successive exponential improvements beyond all algebraic orders) or by **resurgence** (Écalle's theory: the late coefficients of one asymptotic series are governed by the early coefficients of others, organized by Borel-plane singularities — the alien derivatives connect them). Resurgence has been made rigorous for model problems and integrable systems; the general theory and its physics applications are active research (Level C/D — flagged; bibliography gap for a dedicated resurgence reference noted in Inst-09). Level C for the broad claims; Level A for the underlying Stokes phenomenon [D03-B24].

## 19.7 Singular perturbation theory: rigorous status and homogenization

**Boundary layers made rigorous.** The formal matched asymptotics of §9.7–9.8 has been placed on rigorous footing for wide classes: Prandtl's boundary-layer equations have existence/uniqueness results (Oleinik's school — weak solutions for favorable pressure gradients; the general case remains subtle — Level B for the state of the art, classical references [D03-B23]); viscous shock profiles (the Navier–Stokes analogue — traveling-wave solutions connecting shocks exist and are stable under conditions → D08); and the vanishing-viscosity limit (Navier–Stokes → Euler as ν → 0 — the rigorous justification of the inviscid approximation is a major open problem in the field, related to but distinct from the Millennium regularity problem). Level A for the framework [D03-B23], [D03-B46], [D03-B47]; Level C for the frontier status.

**Homogenization.** For PDEs with rapidly oscillating coefficients (period ε ≪ L), the **homogenization theorem** (periodic case — Bensoussan–Lions–Papanicolaou, not in bibliography; the mathematical framework is standard — Level A for the result's existence): the solution converges to the solution of an effective equation with homogenized coefficients — the cell problem on the periodicity cell determines the effective tensor. Applications: composite materials (effective conductivity/elasticity → D26), porous media flow (Darcy's law as homogenized Stokes → D36-adjacent), and metamaterials (transformation optics → D26/D14). Level A for the theorem's existence; Level B for the specific references (bibliography gap — no dedicated homogenization monograph; Bender–Orszag covers the formal side).

## 19.8 Catastrophe theory (Thom)

**Elementary catastrophes.** René Thom's catastrophe theory (1970s) classifies the generic singularities of smooth functions/mappings: the **elementary catastrophes** are the stable unfoldings of degenerate critical points — fold (A₂), cusp (A₃), swallowtail (A₄), butterfly (A₅), and the umbilics (D₄⁻, D₄⁺, E₆, E₇, E₈) — each with a universal normal form (the cusp: V(x) = x⁴ + ax² + bx; the swallowtail adds x⁵ terms). The classification theorem: any generic one-parameter family of functions has only these singularities — *the catastrophes are the atoms of singularity theory*, as unavoidable as the particles of physics. Level A for the classification (Thom 1972; Milnor's Morse Theory [D03-B44] is the adjacent mathematics — **bibliography gap**: no dedicated catastrophe-theory reference; Arnold's *Catastrophe Theory* is the standard but absent — flag for Part 15).

**Caustics and diffraction catastrophes.** The physical content: caustics (the focusing surfaces of geometric optics, §16.4) are catastrophe sets — the fold caustic is the generic rainbow/cusp, the cusp caustic the higher focusing; the diffraction pattern near a caustic is given by the corresponding **diffraction catastrophe integral** (the Pearcey integral for the cusp, the swallowtail integral for A₄ — §19.6's coalescing saddles are exactly these integrals). The classification predicts which caustics are stable under perturbation — only the elementary ones survive, which is why rainbows and cusps are generic while higher catastrophes are rare. Level A [D03-B44], [D03-B23], [D03-B24]; Level B for the physics mapping → D14.

## 19.9 Elliptic functions and modular forms at research level

**The functions.** Chapter 8 introduced elliptic functions (§8.12); at research level: the Jacobi theta functions θ₁..θ₄ satisfy the Riemann quartic identity and transform under the modular group SL(2,ℤ) — τ → (aτ+b)/(cτ+d) — making elliptic functions the functions of **modular forms**, the theory of which (Dedekind η, Eisenstein series, the j-invariant) is one of the deepest in mathematics. The connection to physics: integrable systems (finite-gap solutions are theta-function quotients — Its–Matveev formula), string theory (the modular invariance of the partition function is a consistency requirement → D21), and arithmetic geometry (elliptic curves — Wiles's proof of Fermat's Last Theorem uses modularity → pure mathematics, noted for completeness only). Level A for the mathematics [D03-B07], [D03-B14], [D03-B43]; Level B for the physics connections → D21/D26.

**Theta functions and solitons.** The finite-gap solutions of integrable PDEs are written as theta-function ratios on the Jacobian of an algebraic curve — the spectral curve of the Lax operator determines the solution's complexity (genus = number of gaps = number of solitons); the Its–Matveev formula is the explicit formula. This is the modern synthesis of Ch. 8's elliptic functions with Ch. 19's integrability — the functions that solve the most general finite-gap potentials. Level A [D03-B42], [D03-B48].

## 19.10 Open mathematical-physics research programs

**The Millennium problems relevant to physics.** (i) **Navier–Stokes existence and smoothness** — do smooth initial data for the 3D Navier–Stokes equations remain smooth for all time? Equivalent to ruling out blow-up of the Leray–Hopf weak solutions (§5B); the regularity theory has partial results (Ladyzhenskaya–Prodi–Serrin criteria — if certain norms are controlled, regularity follows) but the full problem is open — Level A for the problem statement [D03-B46], [D03-B47], [D03-B53]. (ii) **Yang–Mills mass gap** — prove that quantum Yang–Mills theory has a mass gap (the vacuum is separated from the spectrum by a positive energy); equivalent to showing the quantum field has no massless excitations — the Clay formulation; the classical equations (§14.7) are understood, the quantum theory is not — Level A for the problem [D03-B53]. (iii) **Quantum unique ergodicity** — do eigenfunctions of ergodic quantum systems equidistribute in phase space? QUE is proven for arithmetic surfaces (Queffélec/Lindenstrauss) but open for general chaotic systems — the mathematical statement of "quantum chaos" (→ D20). Level A for the problem; Level C for current status details.

**Other active programs.** Singular limits of dispersive PDEs (the zero-dispersion/semiclassical limits — the Lax–Levermore theory for KdV → D49); special-function theory gaps (connection formulas for higher Painlevé/transcendental functions — the Riemann–Hilbert methods are advancing but incomplete); inverse problems at low regularity (§19.3); and the mathematics of quantum information (entanglement entropy as a geometric quantity — the replica trick's mathematical status is an active program → D20/D21). Level B–C for these frontier items.

**The meta-question.** What do these programs share? They are all places where the *classical* machinery (spectral theory, asymptotics, integrability) meets *quantum or nonlinear* reality and the classical tools are insufficient — the open problems of mathematical physics are precisely the boundaries of the frameworks of Part 6. The discipline's health is measured by how these boundaries move. Level B for the framing.

---

## SESSION CONTINUITY RECORD (Installment 16)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          10 — Advanced & Specialized Topics
                       (Ch. 19 — complete this installment)
CURRENT CHAPTER:       Ch. 19 — Advanced & Specialized Topics (COMPLETE)
COMPLETED SECTIONS:    §19.1 integrable systems — Lax pairs
                       [L,A]=L_t isospectral, IST as nonlinear
                       Fourier, KdV Lax pair explicit, solitons
                       (KdV sech², NLS bright), Painlevé property
                       as detector, classification program/
                       Sato/Drinfeld–Sokolov beyond bibliography;
                       §19.2 Painlevé transcendents research
                       level — isomonodromic deformations,
                       Riemann–Hilbert, scaling limits (KdV→PII,
                       sG→PIII), random-matrix appearances
                       (sine/hard/soft edge →D26), Ising PVI;
                       bibliography gap flagged (no dedicated
                       Its–Kapaev–Novokshenov); §19.3 inverse
                       problems — Hadamard ill-posedness,
                       Calderón DN map uniqueness (Calderón
                       1980, CGO solutions, logarithmic
                       stability), Gel'fand–Levitan/Marchenko,
                       Borg–Marchenko two-spectra theorem,
                       low-regularity frontier (Haberman–Tataru
                       Lipschitz 2013, L∞ open — bibliography
                       gap for specific papers); §19.4 spectral
                       geometry — Kac 1966, Gordon–Webb–
                       Wolpert 1992 isospectral drums, heat-
                       kernel coefficients (Vol/Area/curvature),
                       wave-trace/periodic-orbit connection,
                       Selberg trace formula; §19.5 microlocal
                       intro — wavefront sets WF(u)⊂T*X,
                       propagation along bicharacteristics,
                       ΨDOs + symbolic calculus, parametrices,
                       Fourier integral operators, quantum
                       ergodicity →D20; §19.6 advanced
                       asymptotics — coalescing turning points
                       (Pearcey/cusp integrals), hyperasymptotics
                       + resurgence (Écalle, Level C/D, gap
                       flagged); §19.7 singular perturbation
                       rigorous status — Prandtl existence
                       (Oleinik), viscous shock profiles,
                       vanishing-viscosity→Euler open,
                       homogenization cell problem (Bensoussan
                       gap flagged); §19.8 catastrophe theory —
                       Thom elementary catastrophes A₂–E₈,
                       universal unfoldings, caustics=catastrophe
                       sets, diffraction catastrophe integrals,
                       Milnor [B44] adjacent, Arnold gap flagged;
                       §19.9 elliptic/modular research level —
                       theta functions θ₁..₄, SL(2,ℤ) modular
                       group, Dedekind η/Eisenstein/j-invariant,
                       finite-gap Its–Matveev theta quotients,
                       string modular invariance →D21;
                       §19.10 open programs — NS regularity
                       (Ladyzhenskaya–Prodi–Serrin criteria),
                       YM mass gap (Clay), QUE (Lindenstrauss
                       arithmetic surfaces), dispersive singular
                       limits (Lax–Levermore), special-function
                       gaps, quantum info math; meta-question
                       framing.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 11 Ch.20 comparative analysis
                       (§20.1–20.x: vs D01,D02,D08,D10,D14,
                       D16,D17,D20,D21,D26,D42,D49 — table+prose,
                       what D03 owns vs cites); Part 12 Ch.21
                       open problems (§21.x: NS regularity, YM
                       mass gap, inverse uniqueness low
                       regularity, QUE, dispersive singular
                       limits, special-function gaps,
                       millennium problems physics-relevant);
                       Part 13 Ch.22 reference archive (~150-
                       term glossary, equation index, special-
                       function index, symbol index, constants
                       table, timeline, key scientists, DLMF
                       cross-ref map, unit conventions); Part
                       14 Ch.23 critical synthesis; Part 15
                       Ch.24 bibliography (annotated tiered).
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 3,840 (wc -w); cumulative
                       81,028 of 80,000 target — target reached;
                       remaining Parts 11–15 are synthesis/
                       reference/bibliography (~7k allocated)
SOURCES CONSULTED:     Painlevé 1900 [B05]; Milnor 1963 [B44];
                       Hörmander [B15]; Olver 1974 [B24];
                       Bender–Orszag [B23]; Ablowitz–Clarkson
                       [B42]; Calogero–Degasperis [B48];
                       Drazin–Johnson [B45]; Andrews–Askey–Roy
                       [B43]; DLMF [B51]; Courant–Hilbert [B06];
                       Bateman project [B14]; Whittaker–Watson
                       [B07]; Evans [B27]; John [B28]; Strauss
                       [B29]; Reed–Simon [B30]; Titchmarsh [B13];
                       Coddington–Levinson [B17]; Ladyzhenskaya
                       [B46]; Temam [B47]; Clay problems [B53];
                       Whittaker history [B56]; Dieudonné [B57]
EQUATIONS DOCUMENTED:  Lax pair [L,A]=L_t; KdV L=−∂²+u,
                       A=−4∂³+3(u∂+∂u); KdV soliton (c/2)sech²
                       (√c(x−ct)/2); NLS bright soliton; Painlevé
                       property; Calderón DN map Λ_γ;
                       CGO solutions e^{ζ·x}, ζ·ζ=0; Gel'fand–
                       Levitan/Marchenko; Borg–Marchenko;
                       heat-kernel Tr(e^{tΔ})~(4πt)^{−n/2}[Vol+
                       (√π/2)t·Area+⋯]; wave-trace/closed
                       geodesics; WF(u)⊂T*X propagation;
                       ΨDO symbol calculus σ(AB)~Σ∂_ξ^αa D^αb/
                       α!; catastrophe normal forms x⁴+ax²+bx
                       (cusp), x⁵+⋯ (swallowtail); theta
                       SL(2,ℤ) modular; Its–Matveev; open
                       problems statements.
IMPORTANT CONCEPTS ESTABLISHED: integrability = Lax/isopsectral
                       + IST nonlinear Fourier; solitons as
                       particles; Painlevé property as
                       integrability detector; isomonodromic
                       deformations; Painlevé transcendents
                       as integrable special functions;
                       inverse problems = ill-posed, Calderón
                       uniqueness + log stability, Gel'fand
                       spectral inverse; spectral geometry —
                       Kac's question answered no (GWW 1992),
                       heat-kernel geometric invariants,
                       periodic-orbit/trace connections;
                       microlocal analysis — wavefront sets,
                       bicharacteristic propagation, ΨDO
                       calculus; advanced asymptotics —
                       coalescing saddles/Pearcey, hyper-
                       asymptotics/resurgence; singular
                       perturbation rigorous status +
                       homogenization cell problem;
                       catastrophe theory elementary
                       catastrophes/caustics/diffraction
                       integrals; elliptic/modular research
                       level; open programs NS/YM/QUE/
                       dispersive limits.
UNRESOLVED RESEARCH QUESTIONS: (all carried + elaborated)
                       NS regularity (Millennium); YM mass gap
                       (Millennium); Calderón L∞ uniqueness;
                       inverse spectral low regularity; QUE
                       general chaotic systems; dispersive
                       singular limits; special-function
                       connection formulas; quantum info math;
                       resurgence full theory; bibliography
                       gaps: Its–Kapaev–Novokshenov,
                       Arnold catastrophe theory, Bensoussan
                       homogenization, metrology references,
                       dedicated resurgence text — FIVE gaps
                       flagged for Part 15 bibliography note.
KNOWN ERRORS REQUIRING REVIEW: none in Inst-16; earlier
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-17.md —
                       Parts 11+12: Ch.20 comparative analysis
                       (D03 vs D01 classical mechanics, D02
                       theoretical mechanics, D08 fluids,
                       D10 acoustics, D14/D15 optics/photonics,
                       D16 relativity, D17 GR, D20 QM, D21 QFT,
                       D26 condensed matter, D42 computation,
                       D49 nonlinear waves — table + prose on
                       what D03 owns vs cites) + Ch.21 open
                       problems (the frontier list consolidated:
                       NS regularity, YM mass gap, inverse
                       uniqueness, QUE, dispersive limits,
                       special-function gaps, millennium
                       physics problems). Target ~3.5k words.
                       Then Inst-18: Parts 13+14+15 (reference
                       archive ~150-term glossary/equation
                       index/special-function index/symbol
                       index/constants/timeline/scientists/
                       DLMF map/units; critical synthesis;
                       annotated bibliography + bibliography-
                       gap statement). Then status →
                       installments_complete_audit_pending.
```