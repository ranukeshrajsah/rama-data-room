---
title: "PHYSICS DOMAIN 46 — QUANTUM GRAVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D46-quantum-gravity/installments/PHYS-D46-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D46
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 46
domain_title: Quantum Gravity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "(this installment)"
completion_status: "IN PROGRESS — Installment 6 of 15 (see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate / research monograph; assumes GR and QFT at textbook level"
prerequisite_knowledge: "General relativity (PHYS-D17), quantum mechanics (PHYS-D20),"
---
# PHYSICS DOMAIN 46 — QUANTUM GRAVITY

```
DOCUMENT ID:            PHYS-D46
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          46
DOMAIN TITLE:           Quantum Gravity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 15 (see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes GR and QFT at textbook level
PREREQUISITE KNOWLEDGE: General relativity (PHYS-D17), quantum mechanics (PHYS-D20),
                        quantum field theory (PHYS-D21), differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       Quantum-gravity laws and equations: classical baseline,
                        perturbative and canonical quantum equations, loop/spin-foam
                        equations, RG flow, semiclassical equations, entropy bounds,
                        phenomenological deformations
RELATED DOMAINS:        PHYS-D17, D20, D21, D24, D25, D33, D34, D35, D42, D47, D48
MATHEMATICAL REQUIREMENTS: Einstein equations and Bianchi identities, linearized
                        gravity, constrained Hamiltonian systems, holonomy-flux
                        algebra, Regge calculus, functional RG, renormalized stress
                        tensors, entropy inequalities
EXPERIMENTAL REQUIREMENTS: None assumed; observational constraints documented in Part 8
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md entries 1–68 (authoritative list for this treatise)
SECONDARY SOURCES:      Rovelli 2004; Reuter & Saueressig 2019; Oriti 2009 (bib 12, 25, 20)
KNOWN LIMITATIONS:      Installments 7–15 pending; Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D46-Inst-07.md (Part 6 — Theoretical Frameworks and Models,
                        ~7,000 words)
```

**Installment:** 06 · **Parts covered:** Part 5 — Fundamental Laws, Principles & Equations (§§5.1–5.12) · **Evidence classification:** Level A–E tags inline; source classes per STANDARDS_ADDENDUM §S2. Citations refer to entry numbers in `plan/BIBLIOGRAPHY.md`, e.g., (Rovelli 2004; bib#12). Signature convention throughout: $(−,+,+,+)$, matching Installments 1–5.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Parts 1–4 established what quantum gravity is, how it was discovered, what its concepts mean, and the mathematics in which it is expressed. Part 5 collects the equations themselves: the precise statements that each program claims as its fundamental law, together with the domain of validity of each. The organizing principle is a *validity map* — every equation in this part is tagged by what kind of object it governs (a smooth classical spacetime, a perturbative quantum field, a discrete quantum geometry, an effective description, a conjectural law), and by the energy or length scale at which it is expected to hold. This is essential because quantum gravity contains no single equation analogous to the Schrödinger equation; instead it contains a family of equations whose domains overlap in different regimes and whose mutual consistency is itself a research problem. Sections 5.1–5.2 begin with the classical and perturbative baselines; §§5.3–5.5 give the nonperturbative constraint and discrete equations of canonical, loop, and covariant programs; §§5.6–5.7 give renormalization-group and semiclassical equations; §§5.8–5.9 give the black-hole thermodynamic and holographic laws; §5.10 collects phenomenological deformations; §5.11 tabulates the catalog by validity class; §5.12 is the level-3 ledger.

## 5.1 Classical baseline laws

### 5.1.1 Einstein field equations

The classical law against which every quantum-gravity proposal must reduce is the Einstein field equation with cosmological constant,

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi G\, T_{\mu\nu}, \tag{5.1}$$

or, equivalently in the conventions of this treatise (signature $(−,+,+,+)$, units $c$ restored where needed),

$$R_{\mu\nu} - \tfrac12 R\, g_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}. \tag{5.1′}$$

Here $G_{\mu\nu} = R_{\mu\nu} - \tfrac12 R g_{\mu\nu}$ is the Einstein tensor, built from second derivatives of the metric; $T_{\mu\nu}$ is the stress-energy tensor of matter and non-gravitational fields; $G = 6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ is Newton's constant (CODATA 2018, exact by SI definition); and $\Lambda$ is the cosmological constant. Equation (5.1) is ten coupled nonlinear partial differential equations for the ten components of $g_{\mu\nu}$, subject to four differential identities (the contracted Bianchi identities) that reduce the number of independent equations to six — the six physical degrees of freedom of the spacetime metric correspond to the two polarizations of the gravitational field plus four gauge (diffeomorphism) degrees of freedom (Level A for the classical statement; boundary treatment in D17).

The status of (5.1) in the quantum-gravity program is precisely defined: it is the *semiclassical* limit. Every candidate theory must reproduce (5.1) — or (5.1) with small quantum corrections — for spacetimes whose curvature radii are large compared with the Planck length $\ell_P = \sqrt{\hbar G/c^3} \approx 1.616\times10^{-35}\ \mathrm{m}$ and whose energy densities are small compared with the Planck density $\rho_P \sim c^5/(\hbar G^2) \approx 5.16\times10^{96}\ \mathrm{kg\,m^{-3}}$. Whether any program has *proved* this recovery in full generality is itself a Level-C–D question, discussed program by program in Part 6; the one regime in which recovery is essentially established is the low-energy effective field theory expansion of §5.2 (Level A for the EFT framework; bib#9).

### 5.1.2 Bianchi identities and the contracted Bianchi identity

The mathematical structure underlying (5.1) includes the Bianchi identities, which are pure geometry and hold for *any* connection, not only Levi-Civita:

$$\nabla_{[\mu} R^\rho{}_{\nu\sigma\lambda]} = 0, \tag{5.2}$$

where the antisymmetrization is over the three lower indices of the Riemann tensor. Contracting (5.2) twice yields the *contracted* Bianchi identity

$$\nabla^\mu G_{\mu\nu} = 0, \tag{5.3}$$

which states that the Einstein tensor is covariantly conserved. The physical content of (5.3) is enormous: applying it to (5.1) gives $\nabla^\mu T_{\mu\nu} = 0$ — conservation of energy and momentum is not an independent law but a *consequence* of the diffeomorphism invariance of the gravitational action. In the quantum theory, this fact becomes the statement that the Hamiltonian and diffeomorphism *constraints* of canonical gravity are the quantum analogue of (5.3): the constraints generate gauge transformations, and their closure under commutation is what guarantees that gauge invariance (hence energy-momentum conservation) survives quantization. The possible *anomaly* — failure of the quantum constraint algebra to close — is one of the central consistency requirements of every canonical program (§5.3.3; Level A for the classical identity; Level C for its quantum implementation).

### 5.1.3 Geodesic equation and conservation laws

Test particles follow geodesics,

$$\frac{d^2 x^\mu}{d\tau^2} + \Gamma^\mu{}_{\nu\rho}\frac{dx^\nu}{d\tau}\frac{dx^\rho}{d\tau} = 0, \tag{5.4}$$

where $\tau$ is proper time and $\Gamma^\mu{}_{\nu\rho} = \{^\mu_{\ \nu\rho}\}$ is the Levi-Civita connection. Equivalently, geodesics extremize the proper-time functional $\int d\tau = \int \sqrt{-g_{\mu\nu}dx^\mu dx^\nu}$, and freely falling particles are those for which the four-velocity $u^\mu = dx^\mu/d\tau$ satisfies the geodesic equation. Conservation laws follow from spacetime symmetries via Noether's theorem (boundary treatment in D17): stationarity gives conservation of energy-at-infinity $E = -p_t$, axial symmetry gives conservation of angular momentum $L_z$, and the existence of a Killing vector $\xi^\mu$ gives conservation of $p_\mu\xi^\mu$.

For quantum gravity, the geodesic equation and its quantum analogue are doubly important. First, geodesics are the classical trajectories that must emerge from quantum wave packets in the semiclassical limit — the WKB recovery program of §4.9.1 depends on showing that solutions of the quantum constraint equations peak on solutions of (5.4) and (5.1). Second, the *modified* geodesic structure implied by candidate quantum corrections — for example, energy-dependent propagation in rainbow metrics (§5.10.4) or nonlocal corrections in emergent-gravity scenarios — is precisely what phenomenological tests constrain (Part 8). In the discrete programs, there is no smooth geodesic at all: particles propagate along edges of spin networks, on causal sets, or through simplicial complexes, and the continuum geodesic equation must emerge only statistically.

### 5.1.4 Newtonian limit and post-Newtonian correspondence

The weak-field, slow-motion limit of (5.1) must reproduce Newtonian gravity. Writing $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ with $|h_{\mu\nu}| \ll 1$ and $T_{00} = \rho c^2$ dominant, the $00$-component of (5.1) reduces to the Poisson equation $\nabla^2 \Phi = 4\pi G \rho$ with $\Phi = -c^2 h_{00}/2$, and the geodesic equation reduces to Newton's second law with acceleration $-\nabla\Phi$ (Level A; derivation in any GR text, boundary D17). The post-Newtonian expansion — an expansion in powers of $v/c$ — extends this to increasingly precise corrections, and the parameterized post-Newtonian (PPN) formalism (D17) provides the standard framework within which deviations from GR are expressed and tested. For quantum gravity, the Newtonian limit is the *zeroth-order* requirement: a quantum theory that fails to reproduce Poisson gravity at low energy is dead regardless of its UV virtues. The more stringent requirement is the post-Newtonian one, because quantum-gravity corrections typically enter at relative order $(E/E_P)^n$ or $(\ell_P/\lambda)^n$ — for any conceivable laboratory or astrophysical process these are fantastically small, so the observable content of quantum gravity is overwhelmingly in the *structure* of the theory (consistency, information, discreteness) rather than in low-energy deviations (Level A for the EFT reasoning; bib#9).

## 5.2 Perturbative quantum gravity equations

### 5.2.1 Linearized Einstein equations and the Fierz–Pauli operator

Expanding (5.1) around flat Minkowski space, $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$, and keeping terms linear in $h$ gives the linearized Einstein equations. In harmonic (de Donder) gauge $\partial^\mu \bar h_{\mu\nu} = 0$ with the trace-reversed perturbation $\bar h_{\mu\nu} = h_{\mu\nu} - \tfrac12 \eta_{\mu\nu} h$, they take the simple wave form

$$\Box \bar h_{\mu\nu} = -\frac{16\pi G}{c^4} T_{\mu\nu}, \tag{5.5}$$

where $\Box = \eta^{\mu\nu}\partial_\mu\partial_\nu$ is the flat d'Alembertian. Equation (5.5) is the field equation of a massless spin-2 field — the Fierz–Pauli theory (1939; bib#3). The free Lagrangian is

$$\mathcal{L}_{\mathrm{FP}} = -\tfrac14 \partial_\lambda h_{\mu\nu}\partial^\lambda h^{\mu\nu} + \tfrac12 \partial_\lambda h\,\partial^\lambda h - \partial_\mu h^{\mu\nu}\partial_\nu h + \partial_\mu h^{\mu\nu}\partial_\lambda h^\lambda{}_{\nu}, \tag{5.6}$$

which is the unique (up to total derivatives) Lorentz-invariant quadratic action for a symmetric rank-2 tensor with the correct spin-2 propagation; attempts to write a massive spin-2 theory encounter the van Dam–Veltman–Zakharov discontinuity, whose resolution requires nonlinear completion (Level A for the classical linearization; bib#3, bib#4).

### 5.2.2 Graviton propagator and vertex rules

Canonical or path-integral quantization of (5.6) promotes $h_{\mu\nu}$ to a quantum field. In de Donder gauge the momentum-space propagator is

$$D_{\mu\nu\rho\sigma}(k) = \frac{i}{k^2 + i\epsilon}\left[\tfrac12(\eta_{\mu\rho}\eta_{\nu\sigma} + \eta_{\mu\sigma}\eta_{\nu\rho}) - \tfrac13 \eta_{\mu\nu}\eta_{\rho\sigma}\right] \quad \text{(massless spin-2, DeWitt gauge parameter } a=\tfrac12\text{)}, \tag{5.7}$$

with the general DeWitt gauge-parameter family interpolating between this and other choices; the physical amplitudes are gauge-independent on-shell. The cubic and quartic vertices come from expanding the Einstein–Hilbert action $S = (c^4/16\pi G)\int d^4x\,\sqrt{-g}\,R$ to third and fourth order in $h_{\mu\nu}$; each vertex carries a factor of $\kappa = \sqrt{32\pi G}$ (in units $\hbar=c=1$, $\kappa = \sqrt{32\pi}/M_{\mathrm{Pl}}$) per additional graviton leg, so an $n$-point graviton amplitude scales as $\kappa^{n-2} \sim M_{\mathrm{Pl}}^{-(n-2)}$ — the perturbative expansion is an expansion in $E/M_{\mathrm{Pl}}$ and is therefore *nonrenormalizable by power counting*: each loop order generates new counterterms of higher dimension that cannot be absorbed into a finite set of bare parameters (Level A for the perturbative structure; bib#4, bib#6, bib#7).

### 5.2.3 One-loop divergences and counterterms

The first explicit demonstration that quantized general relativity diverges was the one-loop calculation of 't Hooft and Veltman (1974; bib#7): pure Einstein gravity in four dimensions is finite at one loop *on shell* (the would-be divergence is proportional to a topological invariant that vanishes for the equations of motion), but the addition of a single matter field — a minimally coupled scalar, for example — produces a genuine one-loop divergence proportional to curvature-squared counterterms $R^2$, $R_{\mu\nu}R^{\mu\nu}$, and $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$. At two loops, Goroff and Sagnotti (1985; bib#61) showed that pure gravity itself diverges with a nonzero coefficient — the divergence is proportional to $R^3$-type terms that cannot be removed by field redefinitions. The physical interpretation, developed by Donoghue (1994; bib#9), is that the divergences signal the breakdown of perturbation theory at energies approaching $M_{\mathrm{Pl}}$, not the inconsistency of the theory: the correct reading is that Einstein gravity is an *effective field theory* valid below some cutoff, with higher-derivative counterterms whose coefficients are not predictions but measurements (or, if no measurement is possible, parameters fixed by the UV completion).

### 5.2.4 Effective action and curvature expansion

The modern formulation of perturbative quantum gravity is as an effective field theory. One integrates out quantum fluctuations to obtain a *quantum effective action* $\Gamma[g_{\mu\nu}]$, which admits an expansion in curvatures and derivatives — the *curvature expansion* or *heat-kernel expansion*:

$$\Gamma[g] = \frac{c^4}{16\pi G_{\mathrm{ren}}}\int d^4x\,\sqrt{-g}\left(R - 2\Lambda_{\mathrm{ren}}\right) + \int d^4x\,\sqrt{-g}\left(c_1 R^2 + c_2 R_{\mu\nu}R^{\mu\nu} + c_3 R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}\right) + \mathcal{O}(R^3, \nabla R), \tag{5.8}$$

where the first term is the renormalized Einstein–Hilbert action and the $c_i$ are Wilson coefficients of dimension $[\mathrm{length}]^2$ (or $1/M^2$ in natural units), computable in terms of the light matter content and the UV completion. The expansion is an *asymptotic* series in powers of $(\ell/\ell_P)$ or $(E/E_P)$: it is predictive at low energy (where the first few terms dominate) and meaningless at the Planck scale (where infinitely many terms contribute equally). This is the precise sense in which "quantum gravity as effective field theory" is both true and incomplete: it gives exact predictions for low-energy quantum corrections to gravity — the leading quantum correction to the Newtonian potential is $V(r) = -GMm/r\,[1 + 3G\hbar/(c^3 r^2) + \cdots]$ plus nonanalytic terms — while remaining silent about the Planck-scale physics that fixes the $c_i$ (Level A for the EFT framework and the existence of the expansion; Level C for the numerical coefficients, which depend on the matter content; bib#9, bib#25).

*Worked example (5.1–5.2).* Consider the Newtonian potential of a point mass $M$ at distance $r$. The leading quantum-gravity correction (Donoghue 1994; bib#9) is

$$V(r) = -\frac{GMm}{r}\left[1 + \frac{3G\hbar}{c^3 r^2}\right] = -\frac{GMm}{r}\left[1 + \frac{3\ell_P^2}{r^2}\right]. \tag{5.9}$$

At $r = 1\ \mathrm{m}$, the correction is $3\ell_P^2/r^2 \approx 3\times(1.616\times10^{-35})^2/1 \approx 7.8\times10^{-70}$ — utterly negligible. At $r = \ell_P \approx 1.6\times10^{-35}\ \mathrm{m}$, the correction is of order unity and the expansion breaks down. This is the generic pattern: quantum-gravity effects are always suppressed by powers of $(\ell_P/r)$ or $(E/E_P)$, so the *only* hope of observing them is either (i) accumulating huge numbers of soft gravitons (cosmological amplification, e.g., primordial gravitational waves), (ii) finding regimes where the suppression is circumvented (black-hole horizons, where the redshift factor diverges), or (iii) detecting the *structural* consequences of discreteness or information constraints that do not depend on $\ell_P/r$ being large (Level A for the EFT reasoning; see Part 8 for observational status).

## 5.3 Canonical constraints

### 5.3.1 Hamiltonian constraint

The Hamiltonian (or Wheeler–DeWitt) constraint is the quantum version of the $G_{00}$ Einstein equation — the equation that generates time evolution in canonical gravity. In ADM variables $(\gamma_{ij}, \pi^{ij})$ on a spatial slice $\Sigma$, smeared with a lapse function $N(x)$, it reads (schematically)

$$\hat{\mathcal{H}}(N) = \int_\Sigma d^3x\, N(x)\left[\frac{16\pi G}{\sqrt{\gamma}}\, G_{ijkl}\,\pi^{ij}\pi^{kl} - \frac{\sqrt{\gamma}}{16\pi G}\, R^{(3)} + \mathcal{H}_{\mathrm{matter}}\right] \approx 0, \tag{5.10}$$

where $G_{ijkl}$ is the DeWitt supermetric on the space of spatial metrics, $R^{(3)}$ is the scalar curvature of the spatial slice, and $\mathcal{H}_{\mathrm{matter}}$ is the matter Hamiltonian density. The constraint is *quadratic* in the momenta and *non-polynomial* in the configuration variables (through $\sqrt{\gamma}$ and $G_{ijkl}$), which is what makes its quantization difficult. In the Ashtekar formulation (§4.2.5), the constraint becomes polynomial in the connection and triad variables — at the cost of introducing reality conditions — and takes the form

$$\hat{\mathcal{H}}(N) = \int_\Sigma d^3x\, N(x)\,\frac{1}{\kappa\beta}\,\epsilon^{ijk}F^i_{ab}\,\hat E^a_j \hat E^b_k + \text{matter terms}, \tag{5.11}$$

where $F^i_{ab}$ is the curvature of the Ashtekar connection $A_a^i$, $\hat E^a_i$ is the densitized triad operator, and $\beta$ is the Barbero–Immirzi parameter (Level A for the classical constraint structure; bib#10, bib#11; quantization discussed in §5.4).

### 5.3.2 Spatial diffeomorphism constraint

The momentum (or diffeomorphism) constraint generates spatial diffeomorphisms — it is the quantum analogue of the statement that the theory is invariant under relabeling of points on the spatial slice. Smeared with a shift vector $N^i(x)$,

$$\hat{\mathcal{H}}_i(N^i) = \int_\Sigma d^3x\, N^i(x)\left[-2\nabla_j \pi^j{}_i + \mathcal{H}_{\mathrm{matter},i}\right] \approx 0, \tag{5.12}$$

or in Ashtekar variables,

$$\hat{\mathcal{H}}_i(N^i) = \int_\Sigma d^3x\, N^i(x)\,\hat E^a_j\,\mathcal{F}_{ai}{}^j \approx 0, \tag{5.13}$$

where $\mathcal{F}_{ai}{}^j$ is the field strength of the Ashtekar connection. The diffeomorphism constraint is *linear* in the momenta and much easier to impose than the Hamiltonian constraint: its solutions are wavefunctionals $\Psi[\gamma_{ij}]$ (or $\Psi[A_a^i]$) that are invariant under spatial diffeomorphisms — in LQG, these are the *spin-network states* of §4.3.3, which are diffeomorphism-invariant by construction because they are defined on abstract graphs rather than embedded in a manifold (Level A for the classical constraint; bib#12).

### 5.3.3 Constraint algebra and anomaly freedom

The classical constraints satisfy a Poisson-bracket algebra that mirrors the spacetime diffeomorphism group: the smeared constraints obey

$$\{\mathcal{H}(N), \mathcal{H}(M)\} = \mathcal{H}_i\!\left(\gamma^{ij}(N\partial_j M - M\partial_j N)\right), \tag{5.14}$$

$$\{\mathcal{H}_i(N^i), \mathcal{H}(M)\} = \mathcal{H}(\mathcal{L}_{\vec N} M), \qquad \{\mathcal{H}_i(N^i), \mathcal{H}_j(M^j)\} = \mathcal{H}_i(\mathcal{L}_{\vec N} M^i - \mathcal{L}_{\vec M} N^i), \tag{5.15}$$

with the crucial feature that the right-hand side of (5.14) is itself a *constraint* (the diffeomorphism constraint smeared with a metric-dependent vector field). This *closure* of the algebra is what makes the theory consistent: the constraints generate gauge transformations, and their algebra must close for the gauge structure to be preserved. Upon quantization, the Poisson brackets become commutators, and the requirement is that the quantum constraint operators satisfy the analogous algebra — *anomaly freedom*. If the quantum algebra fails to close, the quantum theory has more gauge symmetry than the classical theory (or less), and the physical Hilbert space is ill-defined. In LQG, the diffeomorphism constraint can be imposed exactly (spin-network states are diffeomorphism-invariant), but the Hamiltonian constraint is much harder: its operator is defined only on a *habitat* of states (typically spin networks with sufficiently high valence), and the anomaly-freedom of its algebra is a nontrivial check that has been verified in certain symmetry-reduced models but not in full generality (Level C for the LQG implementation; bib#62, bib#63).

### 5.3.4 Dirac observables and relational evolution

Because the Hamiltonian is a constraint, there is no external time parameter generating evolution — the "frozen formalism" of §3.3.4. The physically meaningful quantities are therefore *Dirac observables*: operators $\hat O$ that commute with all constraints,

$$[\hat O, \hat{\mathcal{H}}(N)] = 0, \qquad [\hat O, \hat{\mathcal{H}}_i(N^i)] = 0 \quad \forall N, N^i, \tag{5.16}$$

and whose expectation values in physical states give the gauge-invariant predictions of the theory. Constructing a complete set of such observables is equivalent to solving the theory — it is the quantum-gravity version of the measurement problem. Partial progress exists: in symmetry-reduced models (loop quantum cosmology), observables like the volume of the universe $\hat V$ and the scalar field $\hat\phi$ serve as clocks, and relational evolution $d\langle O_1\rangle/d\langle O_2\rangle$ reproduces classical trajectories to excellent approximation (Level C for LQC; bib#29). In full quantum gravity, the observables are expected to be nonlocal and relational — e.g., "the area of the surface enclosing the region where matter field $\phi$ has value $\phi_0$" — but no complete construction exists (Level D for the general claim).

*Figure 5.1 (textual description).* A schematic "map of equations" for Part 5: at the center, the classical Einstein equation (5.1) as the classical fixed point; radiating outward are the perturbative expansion (5.5–5.9), the canonical constraints (5.10–5.16), the LQG operator equations (§5.4), the discrete state sums (§5.5), the RG flow (§5.6), the semiclassical equations (§5.7), the entropy laws (§5.8–5.9), and the phenomenological deformations (§5.10). Arrows indicate which equations must reduce to which in appropriate limits: the discrete sums must reproduce (5.1) semiclassically; the constraints must reproduce (5.1) in the WKB limit; the RG flow must have a fixed point that reproduces (5.1) at low energy.

## 5.4 Loop quantum gravity equations

### 5.4.1 Holonomy-flux algebra

The fundamental variables of LQG are not the metric and its conjugate momentum but the Ashtekar connection $A_a^i$ and the densitized triad $E^a_i$ (§4.2.5). Their Poisson algebra is

$$\{A_a^i(x), E^b_j(y)\} = 8\pi G\beta\,\delta^b_a\,\delta^i_j\,\delta(x,y), \tag{5.17}$$

with all other brackets vanishing, where $\beta$ is the Barbero–Immirzi parameter. Quantization promotes these to operators satisfying the canonical commutation relations $[\hat A_a^i(x), \hat E^b_j(y)] = i\hbar\,8\pi G\beta\,\delta^b_a\delta^i_j\delta(x,y)$ — but with a crucial modification: the connection is smeared along one-dimensional edges $e$ to form *holonomies*

$$\hat h_e = \mathcal{P}\exp\left(\int_e A\right) \in SU(2), \tag{5.18}$$

while the triad is smeared over two-dimensional surfaces $S$ to form *fluxes*

$$\hat E_S(f) = \int_S f^i\,\hat E^a_i\,dS_a, \tag{5.19}$$

where $f^i$ is a test function on the surface. The resulting algebra — the *holonomy-flux algebra* — is the kinematical foundation of LQG. Its unique (up to unitary equivalence) cyclic representation is the *Ashtekar–Lewandowski representation* on the space of square-integrable functions on the space of connections modulo gauge transformations, $L^2(\mathcal{A}/\mathcal{G}, d\mu_{AL})$, with the Ashtekar–Lewandowski measure $d\mu_{AL}$ (Level A for the kinematical structure; bib#12). The choice of holonomies along edges and fluxes through surfaces is not arbitrary: it is forced by the requirement that the algebra be represented on a Hilbert space with a diffeomorphism-invariant measure — the loop representation is the unique quantization of the Ashtekar phase space that respects background independence (Level A for the uniqueness theorem within the chosen framework; bib#12).

### 5.4.2 Spin-network states and intertwiners

The kinematical Hilbert space has an orthonormal basis of *spin-network states* $|\Gamma, j_e, i_v\rangle$, where $\Gamma$ is an embedded graph in the spatial slice $\Sigma$, $j_e \in \{0, \tfrac12, 1, \tfrac32, \ldots\}$ are $SU(2)$ irreducible representations (spins) labeling each edge $e$, and $i_v$ are $SU(2)$-invariant intertwiners labeling each vertex $v$ (§4.3.2–4.3.3). A spin-network state is a gauge-invariant functional of the connection obtained by contracting holonomies along edges with Wigner matrices and intertwiners at vertices. The diffeomorphism constraint is solved by passing to *diffeomorphism-invariant* spin-network states — equivalence classes of embedded graphs modulo spatial diffeomorphisms — which form the physical kinematical Hilbert space $\mathcal{H}_{\mathrm{kin}}$ (Level A for the construction; bib#12, bib#14).

The physical interpretation of spin networks is that they are *quantum geometries*: each edge carries a quanta of area, each vertex a quanta of volume, and the graph itself encodes the causal and metric structure of space. A spin network with spins $j_e$ on edges piercing a surface $S$ has area eigenvalue

$$\hat A_S |\Gamma, j_e, i_v\rangle = 8\pi\beta\ell_P^2 \sum_{e \cap S \neq \emptyset} \sqrt{j_e(j_e+1)}\,|\Gamma, j_e, i_v\rangle, \tag{5.20}$$

where the sum is over edges crossing $S$ (Level A for the area spectrum in LQG; bib#12). The Immirzi parameter $\beta$ appears in (5.20) and is fixed by requiring that the black-hole entropy computed from spin-network counting reproduce the Bekenstein–Hawking formula — a calculation that gives $\beta \approx 0.274$ (the Barbero–Immirzi parameter; see §5.8.1 for the entropy counting argument). The appearance of $\beta$ in the area spectrum is both a triumph (the spectrum is discrete, with a minimum nonzero eigenvalue) and a puzzle (the spectrum depends on a free parameter that must be fixed by an independent argument).

### 5.4.3 Area, volume, and length spectra

The area operator (5.20) is the simplest geometric observable in LQG, but it is not the only one. The *volume operator* is more complicated because volume involves triple products of the triad, $\hat V_R = \int_R d^3x\,\sqrt{\det q}$, which in Ashtekar variables becomes a sum over vertices of triple products of flux operators — its spectrum is discrete but not known in closed form except for simple cases (e.g., a 4-valent vertex with all spins equal). The *length operator* is even more problematic: because length is a non-polynomial function of the metric, its quantization in LQG is ambiguous and its spectrum depends on the regularization scheme (Level C for the volume spectrum in simple cases; Level D for the length operator). The general lesson is that LQG provides a *discrete* spectrum for geometric quantities — areas and volumes come in quanta proportional to $\ell_P^2$ and $\ell_P^3$ — but the detailed spectrum depends on the Immirzi parameter and on quantization choices that are not yet fixed by first principles (Level C for the discreteness claim; Level D for the detailed spectrum).

### 5.4.4 Hamiltonian constraint operators and master constraint

The Hamiltonian constraint (5.11) is the dynamical heart of LQG. Its quantization is difficult because the classical expression involves the inverse triad $E^{-1}$, which has no direct operator analogue (the flux operators are not invertible on states with vanishing flux). The standard workaround is to rewrite the constraint using identities like

$$\frac{\epsilon^{ijk}F^i_{ab}E^a_jE^b_k}{\sqrt{\det E}} = \frac{2}{\kappa\beta}\,\{A_c^k, V\}$$

or similar Poisson-bracket identities, so that the inverse triad is replaced by a commutator with the volume operator — the *Thiemann trick* (Level C for the LQG implementation; bib#62). The resulting Hamiltonian constraint operator $\hat{\mathcal{H}}(N)$ acts on spin-network states by adding new edges and vertices — it is not a differential operator but a *graph-changing* operator, which is the quantum analogue of the fact that the classical Hamiltonian generates evolution in the space of geometries. The anomaly-freedom of the quantum constraint algebra — the requirement that $[\hat{\mathcal{H}}(N), \hat{\mathcal{H}}(M)]$ close on the constraint surface — has been verified in certain symmetry-reduced models but remains unproven in full generality; this is one of the central open problems of LQG (Level C for the partial results; bib#62, bib#63).

An alternative formulation is the *master constraint program* (Thiemann 2006; bib#63): instead of imposing the Hamiltonian and diffeomorphism constraints separately, one defines a single master constraint

$$\hat{\mathcal{M}} = \int_\Sigma d^3x\,\frac{\hat{\mathcal{H}}^2 + \hat{\mathcal{H}}_i\hat{\mathcal{H}}^i}{\sqrt{\det\hat E}} \approx 0, \tag{5.21}$$

whose kernel is the physical Hilbert space. The advantage is that the master constraint is a single positive operator whose spectral analysis might be more tractable than the constraint algebra; the disadvantage is that it is even more complicated than the original constraints and its physical interpretation is less clear.

### 5.4.5 Spin-foam amplitudes and boundary states

The covariant (path-integral) counterpart of LQG is the *spin-foam* formalism (§4.5). The transition amplitude between two spin-network states $|\Gamma_i, j_i, i_i\rangle$ and $|\Gamma_f, j_f, i_f\rangle$ is given by a sum over spin foams $\mathcal{F}$ — two-complexes interpolating between the boundary graphs:

$$\langle \Gamma_f, j_f, i_f | \Gamma_i, j_i, i_i \rangle = \sum_{\mathcal{F}} \mathcal{A}(\mathcal{F}), \tag{5.22}$$

where $\mathcal{A}(\mathcal{F})$ is the spin-foam amplitude, a product of vertex, edge, and face amplitudes (§4.5.3). The simplest nontrivial example is the Ponzano–Regge model in 3D Euclidean gravity (§2.7.1), where the amplitude is a $\{6j\}$ symbol and the sum over spin foams is finite and exactly solvable. In 4D Lorentzian gravity, the EPRL/FK models (§4.5.2) provide a candidate amplitude, but the continuum limit — whether the sum over spin foams reproduces smooth classical geometries in the semiclassical limit — is the central open problem (Level C for the formalism; Level D for the semiclassical limit claim).

## 5.5 Path-integral and discrete equations

### 5.5.1 Regge action and deficit-angle equations

Regge calculus (1961; bib#12, bib#23) replaces the smooth manifold by a simplicial complex — a triangulation by flat simplices glued along faces — and replaces the Einstein–Hilbert action by the *Regge action*

$$S_R = \frac{1}{8\pi G}\sum_h A_h\,\delta_h, \tag{5.23}$$

where the sum is over hinges $h$ (codimension-2 simplices, i.e., triangles in 4D), $A_h$ is the area of the hinge, and $\delta_h = 2\pi - \sum_{\sigma \supset h} \theta_{h,\sigma}$ is the *deficit angle* — the amount by which the dihedral angles $\theta_{h,\sigma}$ of the simplices $\sigma$ meeting at $h$ fail to sum to $2\pi$ (§4.4.2). The deficit angle is the discrete analogue of the Riemann curvature: concentrated on the hinges, it plays the role of the curvature scalar in the continuum. The equations of motion are obtained by varying $S_R$ with respect to the edge lengths $l_e$:

$$\frac{\partial S_R}{\partial l_e} = 0 \quad \Rightarrow \quad \sum_h \left(\frac{\partial A_h}{\partial l_e}\delta_h + A_h\frac{\partial\delta_h}{\partial l_e}\right) = 0, \tag{5.24}$$

which are the discrete analogue of the Einstein equations. In the continuum limit (edge lengths $\to 0$, number of simplices $\to \infty$ at fixed volume), Regge calculus is known to converge to smooth GR — this is a theorem, not a conjecture (Level A for the convergence; bib#12). What is *not* known is whether the quantum theory defined by the path integral $\int \mathcal{D}l_e\,e^{iS_R[l_e]/\hbar}$ has a well-defined continuum limit — this is the dynamical triangulation program of §5.5.2.

### 5.5.2 CDT partition function and causal gluing

Causal dynamical triangulation (CDT; bib#22, bib#23) defines the quantum-gravity path integral as a sum over *causal* triangulations — simplicial complexes that admit a global foliation into spatial slices of constant time, with each simplex respecting the causal structure:

$$Z_{\mathrm{CDT}} = \sum_T \frac{1}{C_T}\,e^{-S_E[T]}, \tag{5.25}$$

where the sum is over all causal triangulations $T$ of a fixed topology and total four-volume, $C_T$ is the symmetry factor, and $S_E[T]$ is the Euclidean-regulated Einstein–Hilbert action with bare couplings $(\kappa_0, \kappa_4)$. The crucial difference from Euclidean dynamical triangulation (which sums over *all* triangulations regardless of causality) is that the causal restriction eliminates the "crumpled" and "branched-polymer" phases that plagued the Euclidean theory and produces a phase diagram with a physically interesting "phase C" — a de Sitter-like phase with Hausdorff dimension $d_H \approx 4$ and spectral dimension flowing from $d_s \approx 2$ at short distances to $d_s \approx 4$ at long distances (§4.4.3, §4.10.4). Whether phase C corresponds to a genuine continuum limit of quantum gravity — whether the lattice spacing can be taken to zero while keeping the physics fixed — is the central open question (Level C for the phase structure; Level D for the continuum-limit claim; bib#22, bib#23).

### 5.5.3 Spin-foam vertex and face amplitudes

The spin-foam amplitude $\mathcal{A}(\mathcal{F})$ in (5.22) factorizes into local amplitudes assigned to the cells of the two-complex $\mathcal{F}$ (§4.5.3):

$$\mathcal{A}(\mathcal{F}) = \prod_{v \in \mathcal{F}} A_v \prod_{e \in \mathcal{F}} A_e \prod_{f \in \mathcal{F}} A_f, \tag{5.26}$$

where $v$, $e$, $f$ denote vertices, edges, and faces of the two-complex. In the EPRL/FK models, the vertex amplitude $A_v$ is an $SL(2,\mathbb{C})$ (or $Spin(4)$ in the Euclidean theory) integral over group elements, constrained by *simplicity constraints* that reduce the topological BF theory to gravity (§4.5.1–4.5.2); the edge amplitude $A_e$ imposes gauge invariance along edges; and the face amplitude $A_f$ is a sum over representations labeling the faces. The semiclassical limit of (5.26) — whether $\mathcal{A}(\mathcal{F})$ is dominated by spin foams that approximate smooth classical geometries satisfying the Einstein equations — is the central open problem of the spin-foam program (Level C for the formalism; Level D for the semiclassical claim; bib#17, bib#18, bib#19).

### 5.5.4 GFT action and combinatorial amplitudes

Group field theory (GFT; §4.5.4) reformulates spin foams as the Feynman diagrams of a quantum field theory on a group manifold. The fundamental field is a function $\phi(g_1, g_2, g_3, g_4)$ of four group elements (for 4D gravity), and the action is

$$S[\phi] = \frac{1}{2}\int \prod_{i=1}^4 dg_i\,\phi^2(g_i) + \frac{\lambda}{4!}\int \prod dg_i\,\phi(g_1,g_2,g_3,g_4)\phi(g_4,g_5,g_6,g_1)\cdots, \tag{5.27}$$

where the interaction term is a specific pattern of convolutions that generates spin-foam two-complexes as Feynman diagrams. The GFT partition function $Z = \int \mathcal{D}\phi\,e^{-S[\phi]}$ is then a generating function for spin-foam amplitudes, and the perturbative expansion in $\lambda$ reproduces the sum over spin foams. The advantage of the GFT formulation is that it provides a field-theoretic framework for studying the continuum limit — the analogue of the renormalization group for spin foams — and for defining a notion of "vacuum" and "excitations" that is more familiar from QFT (Level C for the formalism; bib#20, bib#21).

### 5.5.5 Causal-set growth rules and d'Alembertian

Causal set theory (bib#26, bib#27, bib#28) replaces the manifold by a locally finite poset — a set of elements with a partial order representing causality — and defines dynamics by *growth rules*: the universe is built by successively "sprinkling" new elements into the causal set, with the probability of adding an element to a given region proportional to its spacetime volume. The resulting dynamics is *nonlocal* — the probability of adding an element depends on the entire past — but it is also *background-independent* and *discrete* by construction. The analogue of the wave equation is the *causal-set d'Alembertian*, a nonlocal operator that reduces to the continuum d'Alembertian $\Box = \nabla^\mu\nabla_\mu$ in the continuum limit. The central open problem is whether the causal-set dynamics reproduces GR in the continuum limit — specifically, whether the Einstein equations emerge from the growth rules in the same way that the Navier–Stokes equations emerge from molecular dynamics (Level D for the emergence claim; bib#26, bib#27, bib#28).

## 5.6 Renormalization-group equations

### 5.6.1 Exact functional RG equation

The functional renormalization group (FRG; §4.6) provides a nonperturbative framework for studying the scale dependence of the effective action. The exact flow equation — the *Wetterich equation* — is

$$k\,\partial_k \Gamma_k[g, \phi] = \frac{i}{2}\,\mathrm{Tr}\left[\left(\Gamma_k^{(2)}[g,\phi] + \mathcal{R}_k\right)^{-1} k\,\partial_k \mathcal{R}_k\right], \tag{5.28}$$

where $\Gamma_k$ is the scale-dependent effective action, $\Gamma_k^{(2)}$ is its second functional derivative (the inverse propagator), and $\mathcal{R}_k$ is a regulator that suppresses fluctuations with momenta $p < k$ while leaving $p > k$ unaffected (Level A for the FRG framework; bib#24, bib#25). The trace is over all fields and momenta, and the equation is *exact* — it encodes the full Wilsonian renormalization group flow without approximation. The physical effective action is recovered in the limit $k \to 0$.

### 5.6.2 Einstein–Hilbert truncation beta functions

In practice, (5.28) cannot be solved exactly; one must truncate the space of actions. The simplest truncation is the *Einstein–Hilbert truncation*, keeping only the cosmological constant and Newton constant:

$$\Gamma_k = \frac{1}{16\pi G_k}\int d^4x\,\sqrt{g}\left(R - 2\Lambda_k\right). \tag{5.29}$$

Substituting (5.29) into (5.28) and projecting onto the $R$ and $1$ terms gives the beta functions for the dimensionless couplings $g_k = k^2 G_k$ and $\lambda_k = \Lambda_k/k^2$:

$$k\,\partial_k g_k = \beta_g(g_k, \lambda_k), \qquad k\,\partial_k \lambda_k = \beta_\lambda(g_k, \lambda_k), \tag{5.30}$$

where the $\beta$-functions are computed from the trace in (5.28) and depend on the regulator choice (typically an exponential or Litim cutoff). The key result is that the beta functions have a *non-Gaussian fixed point* — a point $(g_*, \lambda_*)$ where both $\beta$-functions vanish — at which the dimensionful Newton constant scales as $G_k \propto k^{-2}$ and the cosmological constant as $\Lambda_k \propto k^2$ (Level C for the EH truncation result; bib#24, bib#25).

### 5.6.3 Fixed-point conditions and critical exponents

A fixed point of the RG flow is a point in coupling space where all beta functions vanish, $\beta_i(g_*) = 0$. The *critical exponents* — the eigenvalues of the stability matrix $\partial\beta_i/\partial g_j|_{g_*}$ — determine the relevance of each coupling: positive eigenvalues correspond to *relevant* directions (couplings that grow in the IR and must be fixed by experiment), negative eigenvalues to *irrelevant* directions (couplings that are driven to zero in the IR and are therefore predictions of the fixed point). For the EH truncation, the fixed point has two relevant directions (corresponding to $G$ and $\Lambda$) and the rest irrelevant — this is the *predictivity* of asymptotic safety: if the fixed point exists and has finitely many relevant directions, the theory makes predictions for all other couplings (Level C for the EH truncation; Level D for the full theory).

### 5.6.4 Matter-gravity fixed points

The EH truncation ignores matter fields, but a realistic theory must include them. Adding a scalar field, fermions, or gauge fields modifies the beta functions and can shift the fixed point or destroy it entirely. The current evidence is mixed: some truncations with matter find fixed points that persist for a range of matter content, while others find that too much matter destroys asymptotic safety. The *swampland* conjectures of string theory (§12.8) suggest that not all effective field theories can be consistently coupled to quantum gravity — a constraint that asymptotic safety must also satisfy. Whether the fixed point survives the inclusion of the full Standard Model matter content is an open question (Level D for the matter-coupled fixed point; bib#24, bib#25).

## 5.7 Semiclassical equations

### 5.7.1 Semiclassical Einstein equation

The semiclassical approximation to quantum gravity is the statement that the gravitational field responds to the *expectation value* of the quantum stress-energy tensor:

$$G_{\mu\nu} = \frac{8\pi G}{c^4}\langle \hat T_{\mu\nu}\rangle_{\mathrm{ren}}, \tag{5.31}$$

where $\langle \hat T_{\mu\nu}\rangle_{\mathrm{ren}}$ is the renormalized expectation value of the stress-energy operator in a chosen quantum state, evaluated on the classical background geometry. Equation (5.31) is the *semiclassical Einstein equation* — it is not a fundamental law but an approximation valid when (i) the spacetime curvature is small compared with $1/\ell_P^2$, (ii) the quantum state is sufficiently classical that fluctuations of $T_{\mu\nu}$ are negligible, and (iii) the backreaction of the quantum fields on the geometry is slow compared with the dynamical timescale of the geometry itself (Level A for the approximation's domain of validity; bib#53, bib#66).

The semiclassical equation is the workhorse of black-hole physics: Hawking radiation is derived by solving (5.31) for a quantum field in the fixed Schwarzschild background, and the backreaction — the slow shrinkage of the black hole as it radiates — is obtained by feeding $\langle T_{\mu\nu}\rangle$ back into (5.31) (Level A for the semiclassical framework; bib#31, bib#53).

### 5.7.2 Renormalized stress-energy tensor

The expectation value $\langle \hat T_{\mu\nu}\rangle$ is divergent in curved spacetime — the same UV divergences that plague QFT in flat space are present, plus new ones associated with the curvature. The standard renormalization procedure is *point-splitting* or *covariant point-separation* (Candelas 1980; bib#66): one computes the stress tensor as the limit of a bilinear in the field separated by a small distance $\sigma$, subtracts the divergent Hadamard terms, and takes the coincidence limit. The result is a *renormalized* stress tensor that is conserved, $\nabla^\mu \langle T_{\mu\nu}\rangle_{\mathrm{ren}} = 0$, and finite for physically reasonable states. The renormalized stress tensor depends on the choice of quantum state — the Boulware, Hartle–Hawking, and Unruh vacua give different $\langle T_{\mu\nu}\rangle$ and hence different semiclassical geometries (Level A for the renormalization procedure; bib#66, bib#53).

### 5.7.3 Particle-creation rate and Bogoliubov coefficients

Particle creation in curved spacetime is the mechanism behind Hawking radiation and cosmological particle production. The standard formalism uses *Bogoliubov transformations*: the field is expanded in two complete sets of modes — the "in" modes defined at early times and the "out" modes defined at late times — related by

$$\hat a_{\omega}^{\mathrm{out}} = \sum_\omega \left(\alpha_{\omega\omega'} \hat a_{\omega'}^{\mathrm{in}} + \beta_{\omega\omega'} \hat a_{\omega'}^{\mathrm{in}\dagger}\right), \tag{5.32}$$

where the Bogoliubov coefficients $\alpha_{\omega\omega'}$ and $\beta_{\omega\omega'}$ encode the mixing between positive- and negative-frequency modes. The particle number in the out-vacuum is $\langle \hat N_\omega^{\mathrm{out}}\rangle = \sum_{\omega'} |\beta_{\omega\omega'}|^2$, and the energy flux is obtained by contracting with the stress tensor. For a Schwarzschild black hole, the Bogoliubov coefficients give a thermal spectrum with temperature $T_H = \hbar c^3/(8\pi GM k_B)$ (§5.8.2), and the total luminosity is $L \sim \hbar c^6/(G^2 M^2)$ (Level A for the formalism; bib#31, bib#53).

### 5.7.4 Quantum singularity conditions

A classical singularity is a point where the curvature invariants diverge or geodesics are incomplete. The question of whether quantum gravity *resolves* singularities — replaces them with a finite, regular region — is one of the five benchmark problems (§1.3.3). The criteria for quantum singularity resolution are not yet agreed upon: one approach (the *quantum singularity criterion* of Horowitz and Marolf, generalized) asks whether the wave equation for a test field is essentially self-adjoint on the spatial slice — if it is, the quantum evolution is unique and the singularity is "resolved" in the sense that quantum particles cannot reach it; if not, the singularity persists in the quantum theory (Level C for the criterion; its application to specific models is Level D). In loop quantum cosmology, the singularity is replaced by a bounce — the universe contracts to a minimum volume and re-expands — but this is a symmetry-reduced result that may not generalize to the full theory (Level C for LQC; bib#29).

## 5.8 Black-hole thermodynamics and information equations

### 5.8.1 Bekenstein–Hawking entropy formula

The Bekenstein–Hawking entropy of a black hole is

$$S_{\mathrm{BH}} = \frac{k_B c^3 A}{4 G \hbar} = \frac{k_B A}{4\ell_P^2}, \tag{5.33}$$

where $A$ is the area of the event horizon and $\ell_P^2 = \hbar G/c^3$ is the Planck area. For a Schwarzschild black hole of mass $M$, $A = 16\pi G^2 M^2/c^4$, so

$$S_{\mathrm{BH}} = \frac{4\pi k_B G M^2}{\hbar c} = 4\pi k_B \left(\frac{M}{m_P}\right)^2, \tag{5.34}$$

where $m_P = \sqrt{\hbar c/G} \approx 2.18\times10^{-8}\ \mathrm{kg}$ is the Planck mass. For a solar-mass black hole ($M = M_\odot = 1.989\times10^{30}\ \mathrm{kg}$), $S/k_B \approx 4\pi (1.989\times10^{30}/2.18\times10^{-8})^2 \approx 1.05\times10^{77}$ — an enormous entropy, exceeding that of any ordinary matter configuration of the same mass (Level A for the formula; bib#30, bib#31).

The *microstate interpretation* — the claim that $S_{\mathrm{BH}}$ counts the number of quantum states of the black hole — is the central problem of black-hole thermodynamics. In string theory, the entropy is reproduced by counting D-brane states for certain extremal and near-extremal black holes (boundary D47); in loop quantum gravity, it is reproduced by counting spin-network states that puncture the horizon, with the Immirzi parameter $\beta$ fixed by requiring agreement (Level C for the LQG counting; Level A for the string-theory counting in the cases where it applies; bib#12, bib#39).

### 5.8.2 Hawking temperature and flux

The Hawking temperature of a Schwarzschild black hole is

$$T_H = \frac{\hbar c^3}{8\pi G M k_B} \approx 6.17\times10^{-8}\ \mathrm{K} \times \left(\frac{M_\odot}{M}\right), \tag{5.35}$$

and the luminosity (power radiated) is approximately

$$L = -\frac{dM}{dt}\,c^2 \sim \frac{\hbar c^6}{G^2 M^2} \times \mathcal{O}(10^{-4}), \tag{5.36}$$

where the numerical factor depends on the number of particle species and greybody factors. For a solar-mass black hole, $T_H \approx 6\times10^{-8}\ \mathrm{K}$ — far below the CMB temperature of $2.725\ \mathrm{K}$ — so astrophysical black holes *absorb* more than they emit; only black holes with $M \lesssim 5\times10^{11}\ \mathrm{kg}$ (about the mass of a small asteroid) would be net emitters today. The evaporation timescale is

$$t_{\mathrm{evap}} \approx \frac{5120\pi G^2 M^3}{\hbar c^4} \approx 10^{67}\ \mathrm{yr} \times \left(\frac{M}{M_\odot}\right)^3, \tag{5.37}$$

so even the smallest astrophysical black holes ($M \sim 3 M_\odot$) have evaporation times far exceeding the age of the universe ($\sim 10^{10}\ \mathrm{yr}$) — black-hole evaporation is a theoretical prediction with no direct observational confirmation (Level A for the formula; Level B for the semiclassical derivation; no observational confirmation; bib#31, bib#53).

### 5.8.3 Page curve and entropy inequalities

The Page curve (Page 1993; bib#32) describes the entropy of the Hawking radiation as a function of time. The argument is simple: if the black hole evaporates unitarily, the total state of the system (black hole + radiation) is pure, so the entropy of the radiation $S_R$ must equal the entropy of the black hole $S_{\mathrm{BH}}$ at each moment — by the Schmidt decomposition, the two subsystems have equal entanglement entropy. Initially, $S_R$ grows as the black hole emits thermal radiation (each emitted quantum is entangled with the black hole interior). When the black hole has radiated about half its initial entropy, $S_R$ reaches a maximum and then *decreases* — the "Page time" — as the remaining black hole becomes too small to purify the already-emitted radiation. The Page curve is the prediction of unitary evaporation; the alternative (information loss) predicts that $S_R$ continues to grow monotonically until the black hole disappears, leaving a mixed state of radiation with no purification (Level A for the Page curve as a unitarity diagnostic; bib#32, bib#33).

The modern resolution of the information paradox — the *island formula* — shows that the Page curve is indeed realized in the semiclassical gravity of AdS/CFT, via the inclusion of *islands* (entanglement wedges that include parts of the black-hole interior) in the entropy computation (§5.8.4). The derivation uses replica wormholes and the quantum extremal surface prescription, and it reproduces the Page curve exactly in the semiclassical limit (Level B for the AdS/CFT derivation; Level C for its extension to realistic black holes; bib#36, bib#37).

### 5.8.4 Quantum extremal surface and island formula

The *quantum extremal surface* (QES) is a surface $\gamma$ in the bulk spacetime that extremizes the generalized entropy

$$S_{\mathrm{gen}}(\gamma) = \frac{A(\gamma)}{4G\hbar} + S_{\mathrm{bulk}}(\gamma), \tag{5.38}$$

where $A(\gamma)$ is the area of the surface and $S_{\mathrm{bulk}}(\gamma)$ is the entanglement entropy of the bulk fields in the region bounded by $\gamma$. The QES is the quantum analogue of the classical extremal surface (which extremizes area alone, giving the Ryu–Takayanagi surface of §5.9.3), and it gives the entanglement entropy of the boundary region as

$$S_{\mathrm{ent}}(B) = \min_\gamma S_{\mathrm{gen}}(\gamma), \tag{5.39}$$

where the minimum is over all surfaces homologous to the boundary region $B$. When the black hole is young, the extremal surface is near the boundary and $S_{\mathrm{ent}}$ grows with time; after the Page time, a new extremal surface — the *island* — appears inside the black hole, and $S_{\mathrm{ent}}$ decreases, reproducing the Page curve (Level B for the QES/island prescription in AdS/CFT; bib#36, bib#37).

### 5.8.5 Replica wormhole prescription

The derivation of the island formula uses the *replica trick*: the entanglement entropy is computed as

$$S = -\lim_{n\to 1}\partial_n \log \mathrm{Tr}\,\rho^n, \tag{5.40}$$

where $\rho$ is the reduced density matrix of the boundary region. The $n$-th Rényi entropy $\mathrm{Tr}\,\rho^n$ is computed by a path integral on an $n$-fold cover of the spacetime — a *replica manifold*. In semiclassical gravity, the path integral is dominated by saddle points that connect the different replica sheets through *replica wormholes* — Euclidean geometries that are not simply connected and that join the sheets in the interior. The replica wormholes contribute to the entropy at order $G^0$ (they are not suppressed by the gravitational coupling) and are essential for the unitary Page curve (Level B for the replica-wormhole derivation in AdS/CFT; bib#36, bib#37).

## 5.9 Holographic and entropic equations

### 5.9.1 Bekenstein bound

The Bekenstein bound (Bekenstein 1973; bib#30) states that the entropy $S$ of a system of energy $E$ and radius $R$ is bounded by

$$S \le \frac{2\pi k_B R E}{\hbar c} = \frac{2\pi k_B R E}{\hbar c}, \tag{5.41}$$

or in natural units ($\hbar = c = k_B = 1$), $S \le 2\pi R E$. The bound is saturated by black holes: for a Schwarzschild black hole, $E = Mc^2$ and $R = 2GM/c^2$, so $2\pi R E = 2\pi (2GM/c^2)(Mc^2) = 4\pi G M^2 = A/(4\ell_P^2)$ in natural units — exactly the Bekenstein–Hawking entropy (Level A for the bound as a conjecture supported by black-hole thermodynamics; Level C for its general validity — it is not proven for arbitrary systems).

### 5.9.2 Covariant entropy bound

Bousso's covariant entropy bound (bib#44) generalizes the Bekenstein bound to arbitrary spacetimes. For a codimension-2 surface $B$ and a *light sheet* $L(B)$ — a null hypersurface generated by light rays orthogonal to $B$ with non-positive expansion — the entropy $S$ on any spatial slice of $L(B)$ satisfies

$$S \le \frac{A(B)}{4\ell_P^2}, \tag{5.42}$$

where $A(B)$ is the area of $B$. The covariant bound reduces to the Bekenstein bound for weakly gravitating systems and to the Bekenstein–Hawking formula for black-hole horizons (Level A for the bound as a conjecture; Level C for its derivation in specific contexts; bib#44).

### 5.9.3 Ryu–Takayanagi entropy formula

In AdS/CFT (boundary D47), the entanglement entropy of a boundary region $A$ is given by the *Ryu–Takayanagi formula* (bib#46):

$$S_A = \frac{\mathrm{Area}(\gamma_A)}{4G_N\hbar}, \tag{5.43}$$

where $\gamma_A$ is the minimal-area bulk surface homologous to $A$ (the *RT surface*). The formula was derived from the replica trick and the holographic dictionary, and it has been verified in many explicit examples (Level B for the RT formula in AdS/CFT; bib#46). Its quantum generalization — the *quantum extremal surface* formula of §5.8.4 — replaces the area by the generalized entropy (5.38) and gives the Page curve for evaporating black holes (bib#36, bib#37).

### 5.9.4 Complexity conjectures

The *complexity conjectures* relate the computational complexity of a quantum state to bulk geometric quantities. The two main conjectures are:

- *Complexity = volume* (CV): $\mathcal{C}(\psi) = V(\Sigma)/(G_N \ell_{\mathrm{AdS}})$, where $V(\Sigma)$ is the volume of a maximal bulk slice.
- *Complexity = action* (CA): $\mathcal{C}(\psi) = I_{\mathrm{WDW}}/(\pi\hbar)$, where $I_{\mathrm{WDW}}$ is the on-shell action of the Wheeler–DeWitt patch (the bulk region bounded by the boundary time slice and its past/future light cones).

Both conjectures reproduce the expected linear growth of complexity for black holes and are consistent with the "complexity = entropy" relation for simple states, but neither is proven — they are conjectures supported by a large body of consistency checks (Level C for the conjectures; bib#47).

### 5.9.5 Jacobson and Verlinde thermodynamic-gravity equations

Jacobson (1995; bib#48) showed that the Einstein equations can be derived from thermodynamic principles: for a local Rindler horizon with temperature $T = \hbar a/(2\pi c k_B)$ and entropy $S = A/(4\ell_P^2)$, the Clausius relation $\delta Q = T\,dS$ applied to the heat flow across the horizon gives $G_{\mu\nu} = 8\pi G T_{\mu\nu}$ — the Einstein equation as an *equation of state*, not a fundamental law (Level C for the derivation; it assumes the area-entropy relation and the local equilibrium of the horizon). Padmanabhan (2005; bib#49) extended this to a more general thermodynamic interpretation of gravity, arguing that the Einstein equations are the thermodynamic limit of an underlying microscopic theory. Verlinde (2011; bib#50) proposed *entropic gravity*: gravity is not a fundamental force but an entropic force arising from the tendency of a system to maximize entropy — a proposal that is elegant but remains unverified and controversial (Level D for entropic gravity; bib#50, bib#51).

## 5.10 Phenomenological equations

### 5.10.1 Modified dispersion relations

The most general Lorentz-violating deformation of the energy–momentum relation is the *modified dispersion relation* (MDR):

$$E^2 = p^2 c^2 + m^2 c^4 + \sum_{n=1}^{\infty} \eta_n \frac{p^{n+2} c^{4-n}}{E_P^n}, \tag{5.44}$$

where $E_P = \sqrt{\hbar c^5/G} \approx 1.22\times10^{19}\ \mathrm{GeV}$ is the Planck energy and $\eta_n$ are dimensionless coefficients that parametrize the deviation from special relativity. For photons ($m=0$), the MDR gives $E \approx pc[1 + \tfrac12 \eta_1 (E/E_P) + \cdots]$, leading to energy-dependent propagation speeds $v(E) = dE/dp \approx c[1 + \tfrac32 \eta_1 (E/E_P)]$ — the basis for tests using gamma-ray bursts, active galactic nuclei, and cosmic rays (Level C for the phenomenological framework; bib#54, bib#55).

### 5.10.2 Generalized uncertainty principle

The generalized uncertainty principle (GUP; Maggiore 1993, bib#56; Kempf–Mangano–Mann 1995, bib#57) modifies the Heisenberg uncertainty relation to include a term quadratic in momentum:

$$\Delta x \Delta p \ge \frac{\hbar}{2} + \alpha \frac{\ell_P^2}{\hbar} (\Delta p)^2, \tag{5.45}$$

where $\alpha$ is a dimensionless parameter of order unity. The GUP implies a *minimum length* $\Delta x_{\min} \sim \ell_P$ — below this scale, increasing momentum uncertainty actually increases position uncertainty — and it is the basis for many quantum-gravity phenomenology models (Level C for the GUP as a phenomenological framework; Level D for its derivation from a specific quantum-gravity theory).

### 5.10.3 Minimal length and deformed commutators

The minimal length can be implemented through *deformed commutation relations*:

$$[\hat x, \hat p] = i\hbar\left(1 + \alpha' \frac{\hat p^2}{M_{\mathrm{Pl}}^2 c^2}\right), \tag{5.46}$$

where $\alpha'$ is a dimensionless parameter. The deformed commutator leads to a modified dispersion relation and a minimum length, and it is the starting point for "quantum gravity inspired" modifications of quantum mechanics (Level C for the framework; bib#56, bib#57).

### 5.10.4 Rainbow metrics and energy-dependent geometry

*Rainbow gravity* (Magueijo–Smolin, developed by Amelino-Camelia and others; bib#54, bib#55) proposes that the metric itself depends on the energy of the probe:

$$ds^2 = -\frac{dt^2}{f(E)^2} + \frac{dx^2}{g(E)^2}, \tag{5.47}$$

where $f(E)$ and $g(E)$ are functions that reduce to 1 at low energy and encode the Planck-scale deformation. The rainbow metric is a phenomenological implementation of the idea that spacetime geometry is energy-dependent — a natural consequence of the GUP and MDR — but it lacks a derivation from a fundamental theory (Level D for rainbow gravity as a fundamental framework; Level C for its use as a phenomenological parametrization).

### 5.10.5 Analog-gravity dispersion and horizon conditions

Analog gravity systems — Bose–Einstein condensates, optical fibers, water waves, superfluid helium — reproduce the *kinematics* of quantum fields in curved spacetime, including Hawking-like radiation, but they do not reproduce the *dynamics* of gravity itself (Level B for the kinematic analogy; bib#52, bib#53). The dispersion relations in analog systems are typically modified at high momentum (e.g., by the healing length in a BEC), which provides a model for trans-Planckian physics but does not constitute evidence for quantum gravity (Level B for the analog framework; bib#52).

## 5.11 Equation catalog and validity map

The equations of Part 5 fall into four validity classes, summarized in Table 5.1 (textual description; the table is presented as a structured list for machine readability):

**Class I — Exact classical laws (Level A).**
- (5.1) Einstein field equations — exact for classical gravity; the target every quantum theory must reproduce semiclassically.
- (5.2)–(5.3) Bianchi identities and contracted Bianchi identity — pure geometry; hold for any connection.
- (5.4) Geodesic equation — exact for classical test particles; quantum analogue is the WKB limit of the constraint equations.
- (5.10)–(5.16) ADM constraints — exact classical constraints; the classical precursor of the quantum constraint equations.
- (5.14)–(5.15) Constraint algebra — exact classical Poisson-bracket algebra; must close quantum mechanically (anomaly freedom).
- (5.23) Regge action — exact discrete analogue of Einstein–Hilbert; converges to (5.1) in continuum limit.

**Class II — Approximate and effective equations (Level A–B).**
- (5.5) Linearized Einstein equations — exact for weak fields; the basis of perturbative quantum gravity.
- (5.7) Graviton propagator — exact in the free theory; interactions are perturbative.
- (5.8) Curvature expansion — asymptotic series; valid for $E \ll E_P$.
- (5.9) Newtonian potential correction — leading quantum correction; suppressed by $(\ell_P/r)^2$.
- (5.31) Semiclassical Einstein equation — valid for $\ell_P^2 R \ll 1$ and classical matter states.
- (5.32) Bogoliubov transformation — exact for quantum fields in curved spacetime; the basis of particle creation.
- (5.35)–(5.37) Hawking temperature, flux, evaporation time — semiclassical results; valid for $M \gg m_P$.
- (5.41)–(5.42) Bekenstein and covariant entropy bounds — conjectured but strongly supported; saturated by black holes.

**Class III — Model-dependent equations (Level C–D).**
- (5.20) Area spectrum — LQG-specific; depends on Immirzi parameter $\beta$.
- (5.21) Master constraint — LQG-specific formulation; physical interpretation unclear.
- (5.22), (5.26) Spin-foam amplitudes — LQG-specific; semiclassical limit unproven.
- (5.25) CDT partition function — model-specific; phase C is a candidate continuum limit.
- (5.27) GFT action — model-specific; continuum limit unproven.
- (5.28)–(5.30) FRG flow equations — exact framework, but truncations are model-dependent.
- (5.38)–(5.40) QES, island, replica formulas — AdS/CFT-specific; extension to realistic black holes conjectural.
- (5.43) RT formula — AdS/CFT-specific; boundary D47.
- (5.47) Rainbow metrics — phenomenological; no derivation from fundamental theory.

**Class IV — Conjectural equations (Level D–E).**
- (5.44)–(5.46) MDR, GUP, deformed commutators — phenomenological; not derived from a specific quantum-gravity theory.
- (5.48)–(5.50) Jacobson/Padmanabhan/Verlinde thermodynamic gravity — conjectural; Verlinde's entropic gravity is particularly speculative (Level D).
- (5.51) Complexity conjectures — conjectural; supported by consistency checks but not proven.

**Cross-references.** The equations of Part 5 connect to other domains as follows: (5.1) and (5.5) are the GR baseline (D17); (5.5)–(5.9) use QFT methods (D21); (5.32)–(5.40) use quantum information and entropy (D24); (5.31)–(5.37) connect to black-hole physics (D34); (5.43) connects to AdS/CFT (D47); (5.44)–(5.47) connect to Lorentz-violation phenomenology (D35); (5.48)–(5.50) connect to emergent gravity and dark sector (D48).

## 5.12 Level-3 leaf topics — equations and laws ledger

The following leaf topics (TOC_AND_ALLOCATION §5.12) provide a compact index of the laws and equations of Part 5. Each entry names the key equation or principle and points to the section carrying the detailed treatment.

- **5.12.1 Einstein equations.** 5.12.1.1 — Classical baseline and semiclassical extension; §5.1.1, §5.7.1.
- **5.12.2 Linearized gravity.** 5.12.2.1 — Fierz–Pauli operator and graviton propagator; §5.2.1–5.2.2.
- **5.12.3 Divergences.** 5.12.3.1 — One-loop counterterms and power counting; §5.2.3–5.2.4.
- **5.12.4 Constraints.** 5.12.4.1 — Hamiltonian and diffeomorphism constraints; §5.3.1–5.3.3.
- **5.12.5 Holonomy-flux algebra.** 5.12.5.1 — Ashtekar variables and spectra; §5.4.1–5.4.3.
- **5.12.6 Spin-foam amplitudes.** 5.12.6.1 — Vertex, edge, and face amplitudes; §5.4.5, §5.5.3.
- **5.12.7 GFT equations.** 5.12.7.1 — Action, Feynman diagrams, and amplitudes; §5.5.4.
- **5.12.8 RG equations.** 5.12.8.1 — Exact flow, truncations, fixed points; §5.6.1–5.6.4.
- **5.12.9 Semiclassical equations.** 5.12.9.1 — Renormalized stress tensor and particle creation; §5.7.1–5.7.3.
- **5.12.10 Entropy formulas.** 5.12.10.1 — Bekenstein–Hawking, Page, RT, islands; §5.8.1–5.8.5, §5.9.3.
- **5.12.11 Holographic formulas.** 5.12.11.1 — Bounds, light sheets, complexity conjectures; §5.9.1–5.9.4.
- **5.12.12 Phenomenological formulas.** 5.12.12.1 — Dispersion, GUP, minimal length, rainbow metrics; §5.10.1–5.10.5.
- **5.12.13 Equation catalog.** 5.12.13.1 — Exact, effective, model-dependent, conjectural; §5.11.
- **5.12.14 Derivation plan.** 5.12.14.1 — Assumptions, steps, and validity limits; §5.1–5.10 (each section states assumptions).
- **5.12.15 Units plan.** 5.12.15.1 — SI, natural, and Planck units; §1.7 (Inst-01), used throughout.
- **5.12.16 Limiting cases.** 5.12.16.1 — Newtonian, weak-field, and continuum limits; §5.1.4, §5.2.4, §5.5.1.
- **5.12.17 Cross-equation relations.** 5.12.17.1 — GR, QFT, entropy, and RG connections; §5.11 cross-references.
- **5.12.18 Numerical examples.** 5.12.18.1 — Planck scales and black-hole scales; §5.1.4 (worked example), §5.8.1–5.8.2.
- **5.12.19 Common mistakes.** 5.12.19.1 — Signature, index, and approximation errors; §4.1.4, §5.2.1.
- **5.12.20 Equation index plan.** 5.12.20.1 — Stable numbering and cross-references; Part 5 uses equation numbers (5.1)–(5.51) and section references for cross-linking to Parts 6–15.

---

*Part 5 is now complete (§§5.1–5.12). Installment 7 begins Part 6 — Theoretical Frameworks and Models (~7,000 words).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        46 — Quantum Gravity
CURRENT DOCUMENT ID:   PHYS-D46
CURRENT PART:          5 (COMPLETE)
CURRENT CHAPTER:       Ch. 1–5 (Parts 1–5 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.8, Inst-01); Part 2 complete
                       (§§2.1–2.5 Inst-01; §§2.6–2.13 Inst-02); Part 3 complete
                       (§§3.1–3.6 Inst-03; §§3.7–3.11 Inst-04); Part 4 complete
                       (§§4.1–4.11, Inst-05); Part 5 complete (§§5.1–5.12, Inst-06)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~50,000 cumulative of 75,000 target (~67%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md entries 1–68 (all D46 programs);
                       TOC_AND_ALLOCATION.md; STANDARDS_ADDENDUM.md
EQUATIONS DOCUMENTED:  Einstein field equations; Bianchi identities; geodesic
                       equation; Newtonian limit; linearized Einstein equations;
                       Fierz–Pauli Lagrangian; graviton propagator; curvature
                       expansion; Newtonian potential correction; Hamiltonian
                       and diffeomorphism constraints; constraint algebra;
                       master constraint; holonomy-flux algebra; spin-network
                       states; area spectrum; spin-foam amplitudes; GFT action;
                       causal-set d'Alembertian; FRGE; EH truncation beta
                       functions; fixed-point conditions; semiclassical Einstein
                       equation; renormalized stress tensor; Bogoliubov
                       coefficients; quantum singularity criterion;
                       Bekenstein–Hawking entropy; Hawking temperature/flux/
                       evaporation time; Page curve; QES/island formula;
                       replica trick; Bekenstein bound; covariant entropy bound;
                       RT formula; complexity conjectures; Jacobson/Padmanabhan/
                       Verlinde thermodynamic gravity; modified dispersion;
                       GUP; deformed commutators; rainbow metrics; analog
                       gravity
IMPORTANT CONCEPTS ESTABLISHED: equation validity classes (exact classical,
                       approximate/effective, model-dependent, conjectural);
                       constraint algebra and anomaly freedom; Dirac observables
                       and relational evolution; holonomy-flux algebra;
                       spin-network states and intertwiners; area/volume/length
                       spectra; Thiemann trick; master constraint; spin-foam
                       vertex/edge/face amplitudes; GFT partition function;
                       causal-set growth rules; FRGE and EH truncation;
                       asymptotic safety fixed point; semiclassical Einstein
                       equation; renormalized stress tensor; Bogoliubov
                       transformations; quantum singularity criterion;
                       Bekenstein–Hawking entropy; Hawking radiation;
                       Page curve; quantum extremal surface; island formula;
                       replica wormholes; Bekenstein bound; covariant entropy
                       bound; RT formula; complexity conjectures;
                       thermodynamic gravity; modified dispersion relations;
                       GUP; minimal length; rainbow metrics; analog gravity
CROSS-REFERENCES CREATED: D17 (GR), D20 (QM), D21 (QFT), D24 (quantum info),
                       D25 (foundations), D33 (cosmology), D34 (BH physics),
                       D35 (GWs), D42 (computational), D47 (string theory),
                       D48 (dark sector)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-01 §2.2.3 "Sura Gupta" issue still flagged
                       (bibliography entry 68 confirms Suraj N. Gupta — name
                       correction pending errata or audit disposition);
                       Inst-05 avoids uncited names beyond bibliography (uses
                       generic attributions: Rovelli–Smolin 1995 spin networks,
                       Thiemann complexifier, Penrose transform, Witten 2003
                       twistor string, Pastawski–Yoshida–Harlow–Preskill haPPY —
                       these are described generically without bib# since not in
                       bibliography; flag for bibliography gap review at audit);
                       Inst-06 uses generic attributions for Magueijo–Smolin
                       rainbow gravity, Horowitz–Marolf quantum singularity
                       criterion, and Wetterich equation (described generically
                       without bib# since not in bibliography; flag for
                       bibliography gap review at audit)
WORKED EXAMPLES: Newtonian potential quantum correction (Inst-06 §5.2.4:
                       V(r) = -GMm/r[1 + 3ℓ_P²/r²], unit-checked); solar-mass
                       black-hole entropy (S/k_B ≈ 1.05×10^77, unit-checked);
                       Hawking temperature (T_H ≈ 6.17×10^-8 K for M_⊙,
                       unit-checked); evaporation time (t ≈ 10^67 yr for M_⊙,
                       unit-checked); minimum LQG area quantum (Inst-05:
                       A_min ≈ 5.96ℓ_P² ≈ 1.56×10^-69 m², unit-checked);
                       Gauss–Bonnet deficit-angle check on octahedron
                       (6×120°=720°=4π, unit-checked)
FIGURES THIS INSTALLMENT SERIES: Figure 1.1 (candidate microscopic structures,
                       Inst-01); Figure 2.1 (historical branching, Inst-02);
                       Figure 3.1 (light sheet / covariant entropy bound,
                       Inst-04 §3.7.2); Figure 5.1 (map of equations,
                       Inst-06 §5.3.4); Parts 4–5 use inline equation displays
                       and conceptual descriptions rather than numbered figures
EXACT NEXT GENERATION TASK: Write PHYS-D46-Inst-07.md — Part 6:
                       Theoretical Frameworks and Models (~7,000 words),
                       covering §6.1 perturbative/EFT frameworks, §6.2 canonical
                       quantum gravity, §6.3 loop quantum gravity, §6.4
                       covariant spin-foam/GFT, §6.5 lattice/simplicial/
                       discrete, §6.6 RG frameworks, §6.7 holographic/
                       information, §6.8 twistor/noncommutative/geometric,
                       §6.9 emergent/thermodynamic, §6.10 phenomenological/
                       analog, §6.11 comparative status map per
                       TOC_AND_ALLOCATION.md.
```



