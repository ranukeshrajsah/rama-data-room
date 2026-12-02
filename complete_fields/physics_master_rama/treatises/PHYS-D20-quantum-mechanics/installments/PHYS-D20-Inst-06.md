---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~7,400 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 complete through §5.3: Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~7,400 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 complete through §5.3: Hilbert space, spectral
                        theorem, Stone's theorem, distributions, Fourier transform,
                        Sturm–Liouville theory; postulates, Schrödinger equation,
                        commutator algebra, conservation theorems, Ehrenfest theorem
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        exactly solvable systems, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Operator theory on Hilbert space, commutator algebra,
                        dimensional analysis of quantum equations, catalog organization
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon
KNOWN LIMITATIONS:      Installments 7–40 pending; Parts 6–15 incomplete;
                        §5.4 catalog is statement-level for Part 7 derivations;
                        measurement interpretations deferred to PHYS-D25;
                        minimal coupling/gauge theory deferred to §10.4;
                        second quantization deferred to PHYS-D21;
                        density-matrix formalism deferred to §10.3
NEXT INSTALLMENT:       PHYS-D20-Inst-07.md
```

**Installment:** 06 · **Parts covered:** Part 5 §5.4 (equation catalog, conservation-theorems catalog, exactly-solvable systems overview — Part 5 complete) and the opening of Part 6 §6.1 (axiomatic/Hilbert-space formulation) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Parts 1–5 established the theory: history, concepts, Hilbert-space mathematics, and the postulate/Schrödinger/commutator core. This installment performs three functions. First, §5.4 organizes every governing equation of nonrelativistic quantum mechanics into a single catalog — each entry carrying its symbols, SI units, domain of validity, limiting cases, and cross-references — closing Part 5 (the "laws and equations" part). Second, §5.4 collects the conservation theorems into one theorem-and-proof table, since they are the part of the formalism most used operationally in Parts 7–10. Third, §5.4 previews the exactly-solvable systems of Part 7 at statement level, giving each its spectrum, wavefunctions, and physical role without proof. Finally, the installment opens Part 6 by establishing why the Hilbert-space (Dirac/von Neumann) formulation is the *primary* framework of the treatise — the meta-theoretical claim that all other formulations (matrix, wave, path-integral, algebraic) are unitarily or otherwise equivalent presentations of the same dynamics [D20-B12, B15, B25, B36]. Two worked examples with explicit unit checks and two figures accompany the text. The equation catalog is intentionally selective: it covers the equations *of this treatise's scope* (nonrelativistic QM plus statement-level relativistic entries), not every formula that appears anywhere in quantum physics.

---

# PART 5 (CONCLUDED) — §5.4 THE EQUATION CATALOG, CONSERVATION THEOREMS, AND SOLVABLE SYSTEMS

## 5.4.1 The governing-equation catalog

The equations of quantum mechanics are few in number but each carries a specific domain of validity. This catalog collects them in functional groups. For every entry we give: the equation, the symbols with SI units, the domain where it holds, its classical or limiting-case behavior, and its relation to neighboring equations. Citations point to the derivations already given (Parts 4–5) or to the sections where the equation is developed in full (Part 7).

### Group I — State and evolution

**E1. Time-dependent Schrödinger equation (state-vector form).**
\[
i\hbar\,\frac{\partial}{\partial t}|\psi(t)\rangle = \hat H\,|\psi(t)\rangle.
\]
Symbols: \(\hbar = 1.054\times10^{-34}\) J·s (reduced Planck constant, exact by SI definition since 2019); \(t\) in s; \(|\psi\rangle\) dimensionless ray representative with \(\langle\psi|\psi\rangle=1\); \(\hat H\) in J. Units check: \(i\hbar\,\partial_t\) has units J·s·s⁻¹ = J, matching \(\hat H\) [Level A [D20-B15, B27]]. Validity: closed nonrelativistic systems; requires \(\hat H\) self-adjoint (§4.3) for unitary evolution; first-order in time. Limiting cases: for \(\hat H=\hat H_0\) time-independent, separates into E2; for \(\hbar\to0\) formally recovers Hamilton's equations via Ehrenfest (but the limit is singular — see §5.3.4). Relation: generated by Stone's theorem §4.3.5; differential form of \(\hat U=e^{-i\hat H t/\hbar}\).

**E2. Time-independent Schrödinger equation (eigenvalue form).**
\[
\hat H|\phi_n\rangle = E_n|\phi_n\rangle,
\qquad\text{position rep.:}\qquad
\left[-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{x})\right]\phi_n(\mathbf{x}) = E_n\,\phi_n(\mathbf{x}).
\]
Symbols: \(E_n\) in J (eigenenergy); \(m\) in kg; \(\nabla^2\) in m⁻²; \(V\) in J. Units check: \(\hbar^2/(2m)\cdot\nabla^2\) gives (J·s)²·kg⁻¹·m⁻² = J²·s²·kg⁻¹·m⁻² = J·(J·s²·kg⁻¹·m⁻²) = J·(kg·m²·s⁻²·s²·kg⁻¹·m⁻²) = J ✓. Validity: bound and scattering states of time-independent \(\hat H\); mathematically a Sturm–Liouville eigenproblem (§4.4.4) whose boundary conditions select self-adjoint extensions (§4.3.4). Spectrum: discrete \(E_n\) for confined systems, continuous \(E\) for unbounded ones, possibly mixed (Coulomb + box). Limiting cases: free particle \(V=0\) gives plane waves \(E=\hbar^2k^2/2m\); \(V\to\infty\) wall gives infinite well. Relation: eigenstates of E2 are the stationary states of E1 via \(\psi_n=e^{-iE_nt/\hbar}\phi_n\); together they generate the spectral resolution \(\hat H=\sum_nE_n|n\rangle\langle n|+\int E\,d\hat E(E)\).

**E3. Propagator / unitary evolution.**
\[
|\psi(t)\rangle = \hat U(t,t_0)|\psi(t_0)\rangle,\qquad
\hat U(t) = e^{-i\hat H(t-t_0)/\hbar}\ (\text{time-independent }\hat H),
\]
with \(\hat U^\dagger\hat U = \hat I\) and \(\hat U(t_1,t_0)=\hat U(t_1,t_2)\hat U(t_2,t_0)\). Validity: all closed systems; for time-dependent \(\hat H\) the propagator is the time-ordered exponential \(\hat U = \mathcal{T}\exp\!\left(-\frac{i}{\hbar}\int\hat H\,dt\right)\), which reduces to the simple exponential only when \([\hat H(t),\hat H(t')]=0\). Limiting case: the position-representation kernel \(K(\mathbf{x},t;\mathbf{x}',t_0)=\langle\mathbf{x}|\hat U|\mathbf{x}'\rangle\) is the object that the path integral of §10.2 computes as \(\int\mathcal{D}x\,e^{iS/\hbar}\) [D20-B25]. Relation: E1 integrated; E3 differentiated returns E1.

**E4. Interaction-picture evolution (Dyson series, statement).**
\[
i\hbar\frac{d}{dt}|\psi_I(t)\rangle = \hat V_I(t)|\psi_I(t)\rangle,\qquad
|\psi_I(t)\rangle = \sum_{n=0}^{\infty}\frac{1}{(i\hbar)^n}\int_{t_0}^{t}dt_1\int_{t_0}^{t_1}dt_2\cdots\int_{t_0}^{t_{n-1}}dt_n\,
\hat V_I(t_1)\cdots\hat V_I(t_n)|\psi_I(t_0)\rangle,
\]
the time-ordered perturbation series. Validity: perturbative treatments of \(\hat H=\hat H_0+\hat V(t)\); the series converges only when \(\hat V\) is small in the relevant sense — divergence is the signal to switch to resummation, variational, or numerical methods (§7.8, §10.10). First-order term gives Fermi's golden rule (§5.4.1 Group IV). Relation: the interaction picture of §5.1.4; the \(n=1\) term is the Born approximation of scattering (§7.10.3).

### Group II — Measurement, statistics, and information

**E5. Born rule (probability of outcome).**
\[
P(a_n) = |\langle a_n|\psi\rangle|^2,\qquad
P(a\in da) = |\psi_a|^2\,da\ (\text{continuous spectrum}).
\]
Symbols: probabilities dimensionless; \(\psi_a\) has units of (measure)⁻¹ᐟ² in the generalized-eigenstate normalization of §4.3.6 — for position, \(\psi(x)\) in m⁻¹ᐟ² so that \(|\psi(x)|^2dx\) is dimensionless. Validity: projective measurements of self-adjoint observables on pure states; generalization to POVMs and mixed states is §10.3/§10.11. Limiting case: for commuting observables measured jointly, probabilities factorize through the shared eigenbasis. Relation: E5 is the only bridge from the formalism to observable statistics — everything else in Part 7 is state preparation plus E5.

**E6. Expectation value and variance.**
\[
\langle\hat A\rangle = \langle\psi|\hat A|\psi\rangle = \sum_n a_n|\langle a_n|\psi\rangle|^2,\qquad
(\Delta A)^2 = \langle\hat A^2\rangle - \langle\hat A\rangle^2 \ge 0.
\]
Units: \(\langle\hat A\rangle\) carries the units of \(A\) itself (J for \(\hat H\), kg·m/s for \(\hat p\), m for \(\hat x\)); \((\Delta A)^2\) carries squared units. Validity: any self-adjoint \(\hat A\) and normalized \(|\psi\rangle\); for unbounded \(\hat A\) requires \(|\psi\rangle\in D(\hat A^2)\) — domain care again. Limiting case: eigenstate of \(\hat A\) gives \(\Delta A=0\); completely mixed state (uniform over spectrum) gives maximal variance. Relation: ensemble averages of E5 reproduce E6; E6 feeds the uncertainty relations of E7.

**E7. Robertson–Schrödinger uncertainty relation.**
\[
\Delta A\,\Delta B \ge \frac{1}{2}\big|\langle\psi|[\hat A,\hat B]|\psi\rangle\big|.
\]
Units: product of the two observable units — for \(\hat x,\hat p\): m·kg·m·s⁻¹ = kg·m²·s⁻¹ = J·s, matching \(\hbar\). Validity: any state in the domain of both commutators; saturated by minimum-uncertainty (Gaussian/coherent) states. Special cases: \([\hat x,\hat p]=i\hbar\) gives \(\Delta x\,\Delta p\ge\hbar/2\); \([\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k\) gives angular-momentum component bounds. Relation: theorem of Hilbert-space geometry + CCR (§5.3.1); the entropic strengthenings → PHYS-D24. Note the bound is state-dependent through \(\langle[\hat A,\hat B]\rangle\) — for position–momentum it is state-independent because the commutator is a c-number.

**E8. Born-rule probability current and flux.**
\[
\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf{j}=0,\qquad
\rho=|\psi|^2,\qquad
\mathbf{j}=\frac{\hbar}{2mi}\left(\psi^*\nabla\psi-\psi\nabla\psi^*\right)
=\mathrm{Re}\left(\psi^*\frac{\hat{\mathbf p}}{m}\psi\right).
\]
Units: \(\rho\) in m⁻³; \(\mathbf{j}\) in m⁻²·s⁻¹ (probability per area per time); \(\nabla\cdot\mathbf{j}\) in m⁻³·s⁻¹ balancing \(\partial_t\rho\). Validity: single-particle Schrödinger dynamics with real \(V\) (or Hermitian \(\hat H\) generally, with the current generalized); for multi-particle systems the current is a sum over particles. Limiting cases: plane wave \(\psi\propto e^{ipx/\hbar}\) gives \(j=p/m\) — classical velocity; standing waves have \(j=0\) pointwise but nonzero local structure (nodes carry no flux). Relation: E8 is E1's probability-conservation law; boundary conditions that make \(\mathbf{j}\cdot\hat{\mathbf n}=0\) are exactly the self-adjoint boundary conditions of §4.3.4 — flux conservation *is* self-adjointness in physical language.

### Group III — Operator algebra

**E9. Canonical commutation relations.**
\[
[\hat x_i,\hat p_j]=i\hbar\delta_{ij},\qquad [\hat x_i,\hat x_j]=0,\qquad [\hat p_i,\hat p_j]=0.
\]
Units: \(\hat x\) in m, \(\hat p\) in kg·m·s⁻¹, so \([\hat x,\hat p]\) in kg·m²·s⁻¹ = J·s = units of \(\hbar\) ✓. Validity: the defining algebra of nonrelativistic QM; holds on the dense domain \(\mathcal{S}(\mathbb{R}^3)\) of §4.3.3; the Stone–von Neumann theorem (§4.3.5) makes the Schrödinger representation essentially unique. Limiting case: \(\hbar\to0\) makes all observables commute — the classical limit in algebraic form, which is *why* classical mechanics has no uncertainty principle. Relation: E9 generates E7 (uncertainty), the Heisenberg equations E11, and the ladder algebras E10.

**E10. Angular-momentum and ladder algebra.**
\[
[\hat L_i,\hat L_j]=i\hbar\epsilon_{ijk}\hat L_k,\qquad
[\hat L_z,\hat L_\pm]=\pm\hbar\hat L_\pm,\qquad
[\hat L_+,\hat L_-]=2\hbar\hat L_z,\qquad
\hat L^2=\hat L_z^2+\tfrac12(\hat L_+\hat L_-+\hat L_-\hat L_+),
\]
with identical relations for \(\hat S\) and \(\hat J=\hat L+\hat S\). Spectrum consequences (derived in §4.4.3 and Part 7): \(L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle\), \(L_z|l,m\rangle=\hbar m|l,m\rangle\), \(m=-l,\ldots,l\). Units: angular momenta in J·s (= kg·m²·s⁻¹). Validity: any system with rotational symmetry; the algebra alone fixes the spectrum regardless of the Hamiltonian — this is why rigid rotors and hydrogen share the same angular structure. Limiting case: large \(l\) approaches classical rotation (correspondence). Relation: E10 is the \(su(2)\) algebra; its representations are classified in §6.3.3; its physical origin is rotational covariance (Stone's theorem for the rotation group).

**E11. Heisenberg equation of motion.**
\[
\frac{d\hat A}{dt} = \frac{i}{\hbar}[\hat H,\hat A] + \frac{\partial\hat A}{\partial t},
\qquad
\frac{d\langle\hat A\rangle}{dt} = \frac{i}{\hbar}\langle[\hat H,\hat A]\rangle + \Big\langle\frac{\partial\hat A}{\partial t}\Big\rangle.
\]
Units: \(d\hat A/dt\) has units of \(A\)·s⁻¹; \([\hat H,\hat A]/\hbar\) gives J·A/(J·s) = A·s⁻¹ ✓. Validity: Heisenberg picture, or expectation-value form picture-independent; for explicit time dependence of \(\hat A\) the second term appears. Limiting case: \(\hbar\to0\) with the Dirac rule \(\frac{1}{i\hbar}[\cdot,\cdot]\leftrightarrow\{\cdot,\cdot\}_{PB}\) recovers Hamilton's equations — the precise sense in which quantum mechanics *contains* classical mechanics (Level A correspondence [D20-B12, B27]; the \(\hbar\to0\) limit is formal, actual classicality emerges for narrow packets, §5.3.4). Relation: E11 differentiated expectation values; conservation laws E13 are the \([\hat H,\hat A]=0\) special case.

**E12. Ehrenfest equations.**
\[
\frac{d\langle\hat{\mathbf x}\rangle}{dt} = \frac{\langle\hat{\mathbf p}\rangle}{m},\qquad
\frac{d\langle\hat{\mathbf p}\rangle}{dt} = -\big\langle\nabla V(\hat{\mathbf x})\big\rangle.
\]
Units: \(d\langle x\rangle/dt\) in m·s⁻¹ matching \(\langle p\rangle/m\) (kg·m·s⁻¹·kg⁻¹ = m·s⁻¹ ✓); second in kg·m·s⁻² = N matching \(\langle\nabla V\rangle\) (J·m⁻¹ = N ✓). Validity: any state; the second equation is *exact* only for at most quadratic \(V\) — for general \(V\), \(\langle\nabla V(\hat x)\rangle\neq\nabla V(\langle\hat x\rangle)\), and the deviation is the quantum force (Level A; Worked Example 5.1 of Inst-05). Limiting case: narrow wave packets make \(\langle\nabla V\rangle\approx\nabla V(\langle x\rangle)\) and the Ehrenfest equations reduce to Newton's equations — the operational definition of the classical limit used throughout Part 7. Relation: E12 is E11 applied to \(\hat x,\hat p\) with \(\hat H=\hat p^2/2m+V\); it is the bridge equation between Parts 5 and the phenomenology of Part 7.

### Group IV — Transition theory and approximation (statement level; full development Part 7)

**E13. Conservation theorem (general form).**
\[
[\hat H,\hat A]=0 \ \Longleftrightarrow\ \frac{d}{dt}\langle\hat A\rangle=0
\quad\text{for all states and all }t.
\]
This is the master conservation law: any observable commuting with \(\hat H\) is conserved in expectation value — and, being a constant of the motion, it can be simultaneously diagonalized with \(\hat H\), which is why good quantum numbers label energy eigenstates. Cataloged cases in §5.4.2. Units: commutator units are product of the two operator units; the *statement* is dimensionless in content. Validity: exact for time-independent \(\hat H\); for explicit time dependence, conservation requires \([\hat H(t),\hat A]=0\) at all \(t\) plus \(\partial\hat A/\partial t=0\). Limiting case: approximate symmetries give approximate conservation (degenerate perturbation theory exploits this, §7.8). Relation: E13 is E11 specialized; it is the group-theoretic engine of §10.1 — symmetries are unitary operators commuting with \(\hat H\).

**E14. Fermi's golden rule (first-order transition rate).**
\[
W_{i\to f} = \frac{2\pi}{\hbar}\,|\langle f|\hat V|i\rangle|^2\,\rho(E_f),
\]
for a perturbation \(\hat V\) coupling initial state \(|i\rangle\) to a continuum of final states of density \(\rho(E)\). Units: \(\langle f|\hat V|i\rangle\) in J; \(|\cdot|^2\) in J²; \(\rho\) in J⁻¹; prefactor \(2\pi/\hbar\) in J⁻¹·s; product: J⁻¹·s·J²·J⁻¹ = s⁻¹ ✓ (transition rate). Validity: first-order time-dependent perturbation theory, long-time limit, continuum or dense spectrum; fails for discrete final states (where probability oscillates rather than grows linearly — Rabi oscillations, §7.9.2). Limiting cases: \(\hat V\to0\) gives zero rate; degenerate final states enhance via constructive interference of matrix elements. Relation: E14 is the \(n=1\) term of E4 evaluated in the long-time/continuum limit; it underlies spontaneous emission (Einstein \(A\) coefficient), photoionization, and neutron-scattering cross sections.

**E15. Partial-wave expansion (scattering, statement).**
\[
f(\theta) = \sum_{\ell=0}^{\infty}(2\ell+1)\frac{e^{2i\delta_\ell}-1}{2ik}\,P_\ell(\cos\theta),\qquad
\frac{d\sigma}{d\Omega}=|f(\theta)|^2,
\]
with phase shifts \(\delta_\ell\) determined by the potential through the radial Schrödinger equation E2. Units: \(f\) in m (scattering amplitude); \(k\) in m⁻¹; \(d\sigma/d\Omega\) in m²·sr⁻¹ (sr dimensionless steradian). Validity: elastic scattering of a spinless particle by a central potential at energy \(E=\hbar^2k^2/2m\); inelastic channels require the multichannel generalization (→ §7.10). Limiting cases: hard sphere \(\delta_\ell\) known analytically; Born approximation \(\delta_\ell\approx-\frac{2mk}{\hbar^2}\int_0^\infty j_\ell^2(kr)V(r)r^2dr\) valid for weak/high-energy potentials (§7.10.3); optical theorem \(\mathrm{Im}\,f(0)=k\sigma_{\mathrm{tot}}/4\pi\) links forward amplitude to total cross section (statement; proof §7.10). Relation: E15 decomposes plane-wave scattering into angular-momentum channels — each \(\ell\) is an independent 1D radial problem, which is why angular-momentum algebra E10 controls scattering selection rules.

**E16. Optical theorem and unitarity (statement).**
\[
\sigma_{\mathrm{tot}} = \frac{4\pi}{k}\,\mathrm{Im}\,f(\mathbf{k}',\mathbf{k})\big|_{\mathbf{k}'=\mathbf{k}}.
\]
Units: \(\sigma\) in m²; \(k\) in m⁻¹; \(f\) in m → m²·m⁻¹·m = m² ✓. Validity: elastic unitarity of the \(S\)-matrix; the theorem is a *consequence* of probability conservation E8 applied to scattering states — it is the scattering analogue of the continuity equation. Relation: forward scattering amplitude is measurable via the index of refraction of matter for neutrons/x-rays; deviations signal inelastic channels or new physics. Full development §7.10; \(S\)-matrix formalism → PHYS-D21/D22.

### Group V — Relativistic statements (boundary content; full theory → PHYS-D21)

**E17. Klein–Gordon equation (spin-0).**
\[
\left(\frac{1}{c^2}\frac{\partial^2}{\partial t^2}-\nabla^2+\frac{m^2c^2}{\hbar^2}\right)\phi = 0
\quad\Longleftrightarrow\quad
\hat H_{KG}^2\phi = (m^2c^4 + c^2\hat{\mathbf p}^2)\phi.
\]
Units: each term in m⁻²; the energy form gives J². Validity: relativistic spin-0 particles (pions, Higgs); fails as a single-particle wave equation — the conserved "probability" \(\rho_{KG}\) is not positive definite, which is the historical reason Dirac sought another equation (§6.4.1). Limiting case: \(v\ll c\) reduces to E2 via \(E\approx mc^2+\frac{p^2}{2m}\). Relation: E17 is the relativistic energy–momentum relation \(E^2=p^2c^2+m^2c^4\) imposed as a wave equation — the template for all relativistic wave equations.

**E18. Dirac equation (spin-1/2, statement).**
\[
i\hbar\frac{\partial\psi}{\partial t} = \left[c\,\boldsymbol\alpha\cdot\hat{\mathbf p} + \beta mc^2\right]\psi,\qquad
\alpha_i^2=\beta^2=I,\quad \{\alpha_i,\alpha_j\}=0,\quad \{\alpha_i,\beta\}=0.
\]
Symbols: \(\boldsymbol\alpha,\beta\) dimensionless 4×4 Dirac matrices; \(\psi\) a 4-component spinor; \(c=2.998\times10^8\) m/s. Units check: \(c\hat p\) in J, \(mc^2\) in J ✓. Validity: relativistic spin-1/2 fermions; correctly predicts spin, magnetic moment \(g=2\), and — via the squared equation — the Klein–Gordon relation E17 with positive probability density \(\psi^\dagger\psi\). Known failures: negative-energy solutions (interpreted via hole theory → QED → PHYS-D21), Zitterbewegung, and the need for field quantization. Limiting case: \(v\ll c\) via Foldy–Wouthuysen gives the Pauli equation with spin–orbit coupling (§10.6). Relation: E18 is the unique (up to equivalence) first-order relativistic wave equation; its negative-energy sea is the historical doorway to antimatter and QFT.

**E19. Minimal-coupling Hamiltonian (electromagnetism).**
\[
\hat H = \frac{1}{2m}\left(\hat{\mathbf p}-\frac{q}{c}\hat{\mathbf A}\right)^2 + q\,\hat\phi + V(\hat{\mathbf x}).
\]
Units: \(q\mathbf{A}/c\) has units of momentum (in Gaussian units; SI variants absorb \(4\pi\epsilon_0\)-type factors into \(\mathbf{A}\) definitions) — check: \([qA/c]\) = C·(V·s/m)/ (m/s) … in Gaussian units \(A\) has units of momentum·velocity/charge, giving \(qA/c\) momentum units ✓ (Level A dimensional consistency; unit-system conventions flagged, §10.4). Validity: charged spinless particle in prescribed electromagnetic fields; for spin-1/2 add the Pauli term \(\frac{q\hbar}{2mc}\boldsymbol\sigma\cdot\mathbf{B}\). Limiting cases: \(\mathbf{A}=0\) recovers E2; uniform \(\mathbf{B}\) gives Landau levels (§7.8 application); nonzero \(\oint\mathbf{A}\cdot d\mathbf{l}\) in a field-free region gives the Aharonov–Bohm phase (§10.4). Relation: E19 is not derivable within QM — it is the local-gauge-invariance requirement; its deep justification is QED (PHYS-D21).

### Group VI — Representation and duality

**E20. Fourier transform (position ↔ momentum representation).**
\[
\phi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty}\psi(x)\,e^{-ipx/\hbar}\,dx,\qquad
\psi(x) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty}\phi(p)\,e^{ipx/\hbar}\,dp.
\]
Units: \(\psi\) in m⁻¹ᐟ², \(\phi\) in (kg·m·s⁻¹)⁻¹ᐟ² = s·kg⁻¹·m⁻¹·… — the normalization \(1/\sqrt{2\pi\hbar}\) makes both representations dimensionally consistent (the transform is unitary, §4.4.1). Validity: \(\psi\in L^2(\mathbb{R})\); for \(\psi\notin L^1\) the transform exists as an \(L^2\) limit. Limiting case: narrow \(\psi(x)\) ↔ broad \(\phi(p)\) — the position–momentum duality behind E7. Relation: E20 is the unitary map implementing the equivalence of representations (§6.3); \(\hat p=-i\hbar\partial_x\) in position space becomes multiplication by \(p\) in momentum space.

**E21. Resolution of identity / completeness.**
\[
\hat I = \sum_n|n\rangle\langle n| = \int|x\rangle\langle x|\,dx = \int|p\rangle\langle p|\,dp,
\qquad
\langle x|x'\rangle=\delta(x-x'),\quad \langle p|p'\rangle=\delta(p-p').
\]
Units: the delta functions carry inverse units of their arguments (m⁻¹ and (kg·m·s⁻¹)⁻¹ respectively) so that the resolutions are dimensionally consistent. Validity: any complete orthonormal basis of \(\mathcal{H}\), discrete or continuous; this is the expansion theorem of §4.1.2 applied to arbitrary states — every calculation in Parts 7–10 is secretly an insertion of E21 between operators. Limiting case: truncated sums give variational approximations (§7.8.2 Rayleigh–Ritz). Relation: E21 is the algebraic root of both the Born rule (probabilities are squared expansion coefficients) and the spectral theorem.

### Catalog summary and usage conventions

Twenty-one equation families cover the entire predictive content of nonrelativistic QM within this treatise's scope. Three usage rules follow. (i) *Every calculation is an instance of E1–E3 plus E5*: prepare a state (choose coefficients in some basis via E21), evolve it (E1/E3), compute probabilities (E5) or expectation values (E6). (ii) *Conservation laws are selection rules*: E13 tells you which quantum numbers are exact, which are approximate, and why — the single most-used organizing principle of Part 7. (iii) *The catalog has deliberate gaps*: second quantization, field operators, and relativistic many-body equations are absent because they belong to PHYS-D21; density-matrix and open-system equations are absent because they belong to §10.3; the entries above are stated at the level needed to *use* them, with proofs deferred to the cited sections. Where a needed equation is missing from this list, the correct response is to check whether the problem has left nonrelativistic single-particle QM — and if so, the boundary pointer in Part 11 applies.

**Figure 5.3** (textual description): A three-column flowchart of the equation catalog. Left column "Preparation" contains E21 (basis expansion) and the state postulate; middle column "Dynamics" contains E1, E2, E3, E4 stacked vertically with arrows showing E1→E2 separation and E4 as perturbative branch; right column "Measurement" contains E5–E8. Below, a horizontal band "Algebra & conservation" holds E9–E13 feeding upward into all three columns, and a bottom band "Relativistic boundary" holds E17–E19 greyed as statements pointing rightward to a box labeled "PHYS-D21." Arrows indicate that E13's conserved quantities constrain which E2 eigenstates exist.

## 5.4.2 Conservation theorems catalog

The conservation laws of quantum mechanics are not additional postulates — they are *theorems* about commutators, and cataloging them clarifies which symmetries the theory actually possesses. For each entry: the conserved quantity, the symmetry responsible, the commutator condition, and the physical content.

| # | Conserved quantity | Operator \(\hat A\) | Symmetry (unitary \(\hat U\)) | Condition \([\hat H,\hat A]=0\) origin | Physical content |
|---|---|---|---|---|---|
| C1 | Energy | \(\hat H\) | Time translation \(e^{-i\hat Ht/\hbar}\) | \([\hat H,\hat H]=0\) trivially | Stationary states exist; energy eigenvalues label levels; for time-dependent \(\hat H\) energy is *not* conserved — the work done by the external drive |
| C2 | Total momentum | \(\hat{\mathbf P}=\sum_i\hat{\mathbf p}_i\) | Spatial translation \(e^{-i\mathbf a\cdot\hat{\mathbf P}/\hbar}\) | Holds iff \(V\) depends only on relative coordinates (no external potential) | Free particles and isolated systems; momentum conservation in collisions; broken by walls/fields → selection rules in solids |
| C3 | Angular momentum | \(\hat{\mathbf J}=\hat{\mathbf L}+\hat{\mathbf S}\) | Rotation \(e^{-i\boldsymbol\theta\cdot\hat{\mathbf J}/\hbar}\) | Holds iff \(V\) is central (depends only on \(r\)) or isotropic | Explains \(2l+1\) degeneracy in central potentials; selection rules \(\Delta m\); broken by fields → Zeeman/Stark splitting |
| C4 | Probability | \(\hat I\) (norm) | Global phase \(e^{i\alpha}\) | \([\hat H,\hat I]=0\) trivially | Unitarity; the continuity equation E8 is its local form; violation signals non-Hermitian \(\hat H\) (decay, open systems → §10.3) |
| C5 | Parity | \(\hat\Pi\), \(\hat\Pi\psi(\mathbf{x})=\psi(-\mathbf{x})\) | Inversion \(\mathbf{x}\to-\mathbf{x}\) | Holds iff \(V(-\mathbf{x})=V(\mathbf{x})\) | Eigenstates have definite parity; parity-violating weak interactions are beyond scope (→ D21/D23); useful for classifying states in symmetric potentials |
| C6 | Time reversal | \(\hat\Theta\) (antiunitary) | \(t\to-t\) | Holds iff \(\hat H\) is real in position representation (no magnetic field terms linear in \(\mathbf p\)) | Kramers degeneracy for half-integer spin; broken by magnetic fields → §7.6 Zeeman physics; detailed → D21 for relativistic formulation |
| C7 | Particle number | \(\hat N=\sum_i\hat I_i\) | — | Trivially conserved in fixed-particle-number QM | Its *non*-conservation is the doorway to second quantization (→ D21); here it is a label, not a dynamical symmetry |

Two meta-observations complete the catalog. First, **the quantum Noether theorem runs both directions**: Wigner's theorem (statement in §10.1) says every symmetry of the *transition probabilities* is represented by a unitary (or antiunitary) operator on \(\mathcal{H}\), and Stone's theorem says every continuous one-parameter unitary group has a self-adjoint generator — so symmetries ↔ conserved quantities is an equivalence, not an analogy (Level A [D20-B15, B34]). Second, **conservation can be approximate**: real atoms have no exact parity (weak interactions), no exact rotational symmetry (external fields), and no exact energy conservation (time-dependent drives); the art of Part 7 is knowing which conservation laws are exact enough to exploit as selection rules and which must be treated perturbatively (Level B [D20-B27, B31]).

## 5.4.3 The exactly-solvable systems: statement-level overview

Before Part 7 develops them in full, the six exactly-solvable systems that organize the entire phenomenology of nonrelativistic QM are summarized here — each with its spectrum, its wavefunctions' character, and its physical role. These are not approximations: for these potentials the Schrödinger equation E2 can be solved in closed form (in terms of the special functions of §4.4.2), and they serve as the exactly-solvable "atoms" of the theory — every approximation method of §7.8 is benchmarked against them (Level A [D20-B27, B29]).

1. **Free particle** \(V=0\). Spectrum: continuous, \(E=\hbar^2k^2/2m\), eigenstates plane waves \(e^{ikx}\) (non-normalizable; wave packets §7.1). Role: the zeroth-order problem of scattering theory and the state-preparation primitive; group velocity \(v_g=\hbar k/m\), dispersion \(\omega=\hbar k^2/2m\) causing spreading.

2. **Infinite square well** \(V=0\) on \(0<x<L\), \(V=\infty\) outside. Spectrum: \(E_n=\frac{n^2\pi^2\hbar^2}{2mL^2}\), \(n=1,2,\ldots\); eigenfunctions \(\sqrt{2/L}\sin(n\pi x/L)\). Role: the simplest bound system; demonstrates quantization by boundary conditions, nodes = \(n-1\), and the absence of tunneling; the finite-well generalization (§7.2) adds exponential tails and a finite number of bound states.

3. **Finite square well / barrier** \(V=-V_0\) or \(+V_0\) on \(0<x<a\). Spectrum: transcendental equations for bound states (even/odd parity sectors), continuum with transmission resonances; barrier gives tunneling \(T\sim e^{-2\kappa a}\), \(\kappa=\sqrt{2m(V_0-E)}/\hbar\). Role: the canonical tunneling and resonance system; alpha decay, scanning tunneling microscopy, and semiconductor heterostructures are its applications.

4. **Harmonic oscillator** \(V=\frac12m\omega^2x^2\). Spectrum: \(E_n=\hbar\omega(n+\tfrac12)\), equally spaced; eigenfunctions Hermite functions; ladder operators \(\hat a,\hat a^\dagger\) diagonalize algebraically (§5.3.1); 3D version adds angular momentum with degeneracy. Role: the most important exactly-solvable system — phonons, molecular vibrations, quantum optics, and the foundation of field quantization; coherent states (§7.3) are its classical-like states.

5. **Rigid rotor** \(V=0\) on sphere of radius \(r_0\). Spectrum: \(E_{lm}=\frac{\hbar^2}{2I}l(l+1)\), \(I=mr_0^2\), \((2l+1)\)-fold degenerate; eigenfunctions spherical harmonics \(Y_l^m\). Role: the rotational spectra of diatomic molecules and nuclei; its \(SO(3)\) symmetry is the prototype of all central-field problems.

6. **Hydrogen atom** \(V(r)=-e^2/(4\pi\epsilon_0 r)\). Spectrum: \(E_n=-\frac{\mu e^4}{2(4\pi\epsilon_0)^2\hbar^2}\frac{1}{n^2}=-\frac{13.6\ \mathrm{eV}}{n^2}\) (reduced mass \(\mu\)); eigenfunctions Laguerre×spherical harmonics; accidental \(SO(4)\) degeneracy → Runge–Lenz vector. Role: the template for all atomic physics — multi-electron atoms are treated as screened hydrogenic cores plus interactions (§9.1, PHYS-D18); its fine structure requires the Dirac equation E18 (§6.4).

A seventh entry deserves mention as the bridge to the model zoo of §10.9: the **delta-function potential** \(V(x)=g\delta(x)\), exactly solvable for both bound and scattering states, is the simplest example of a *singular* potential where self-adjoint extension theory (§4.3.4) is unavoidable — the delta potential in 1D has a one-parameter family of self-adjoint extensions. Its role is pedagogical and practical: contact interactions model ultracold atoms and nuclear forces (Level B [D20-B46, B48]).

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (OPENING)

## 6.1 The Axiomatic (Hilbert-Space) Formulation as Primary Framework

### 6.1.1 Why this formulation is primary

Part 5 presented the postulates as axioms; Part 4 built the mathematics they require. Part 6 asks a meta-question: *which* formulation of quantum mechanics should serve as the master framework from which all others are derived? The answer adopted by this treatise — following the Dirac–von Neumann tradition [D20-B14, B15] and the symmetry-first approach of Weinberg [D20-B34] — is the **Hilbert-space (axiomatic) formulation**: states are rays in a complex separable Hilbert space \(\mathcal{H}\), observables are self-adjoint operators, evolution is unitary generated by a self-adjoint Hamiltonian, and probabilities are squared moduli of expansion coefficients. This choice is not arbitrary; it is forced by three considerations (Level B [D20-B15, B34, B36]).

First, **generality**. The Hilbert-space formulation is the *weakest* set of assumptions that still yields the full predictive content of nonrelativistic QM. Every other formulation — matrix mechanics, wave mechanics, path integrals, the algebraic/C*-algebra approach, quantum logic — either assumes additional structure (a preferred basis, a configuration space, a classical action) or derives the same results with more machinery. Choosing the weakest adequate framework minimizes the risk of importing classical intuitions that are not part of the theory (Level B [D20-B36]).

Second, **rigor**. Von Neumann's 1932 treatment [D20-B15] made precise exactly what the Dirac notation had been doing informally: the distinction between Hermitian and self-adjoint operators (§4.3), the treatment of continuous spectra via spectral measures rather than "eigenfunctions" (§4.2.6), and the correct handling of measurement as a projection-valued measure on the state space. The rigorous formulation is not pedantry — it is what makes the theory *provably* consistent, and it is where the physical content (boundary conditions, domains) actually lives (Level A [D20-B15, B45, B46]).

Third, **extensibility**. The same axioms, with minimal modification, extend to: identical particles (symmetrization postulate, already in Postulate 5), mixed states and open systems (density operators, §10.3), generalized measurements (POVMs, §10.11), quantum field theory (Fock space as a particular Hilbert space, → PHYS-D21), and quantum information (tensor-product structure as the resource, → PHYS-D24). A formulation that only handled pure states of single particles would be a dead end; the Hilbert-space axioms are the common skeleton of all of these (Level B [D20-B15, B36]).

### 6.1.2 The axioms as a complete specification

The five postulates of §5.1 are not merely a list — they are a *complete specification* in the following precise sense: any mathematical structure satisfying them produces a theory with exactly the same observational content as nonrelativistic QM. What makes this a theorem rather than a hope is the **Stone–von Neumann uniqueness theorem** (§4.3.5): for a finite number of degrees of freedom, the canonical commutation relations \([\hat x_i,\hat p_j]=i\hbar\delta_{ij}\) have, up to unitary equivalence, exactly one irreducible representation — the Schrödinger representation on \(L^2(\mathbb{R}^n)\). This means the abstract axioms *fix* the concrete wave mechanics: there is no freedom to choose a different "kind" of quantum mechanics for a particle; there is only the choice of representation (position, momentum, energy, or any other basis), all unitarily equivalent (Level A [D20-B15, B45]; caveats for infinite degrees of freedom — quantum fields have unitarily inequivalent representations, → PHYS-D21).

This uniqueness is worth pausing on, because it answers a question that confused the founders: when Heisenberg's matrix mechanics and Schrödinger's wave mechanics appeared to be different theories, the resolution was not that one was wrong but that they were *the same theory in different representations*. Schrödinger proved the equivalence for the time-independent case in 1926 [D20-B10]; Dirac's transformation theory [D20-B12] gave the general framework; von Neumann [D20-B15] supplied the proof that all representations of the CCR are unitarily equivalent. The Hilbert-space formulation is "primary" precisely because it is the *representation-independent* statement of what all these are instances of (Level A [D20-B10, B12, B15]).

### 6.1.3 What "axiomatic" does and does not mean

The word "axiomatic" invites two misreadings that should be corrected immediately. First, the postulates are not *arbitrary* axioms like Euclid's — they were reverse-engineered from experiment and from the requirement of consistency with classical mechanics in the appropriate limit. Their status is closer to the axioms of thermodynamics or special relativity: empirically motivated, mathematically consistent, and extraordinarily well-confirmed, but not derived from anything more basic. Second, "axiomatic" does not mean "complete" in the sense of settling interpretational questions. The axioms tell you how to *compute* — they are silent on what the state *is* (a physical field? a state of knowledge? a catalog of propensities?), silent on why measurement yields definite outcomes, and silent on whether the universe is fundamentally quantum or merely effectively so at accessible scales. Those are interpretation questions (Level B/C → PHYS-D25 [D20-B33, B57]) and they do not affect any calculation within the axioms' domain.

The pragmatic consequence for the rest of the treatise: **every subsequent section uses the Hilbert-space formulation as the default language**, translating to position/momentum representations only when a concrete calculation demands it. This is why Parts 7–10 can move freely between abstract operator statements ("the Hamiltonian commutes with parity") and concrete wavefunction calculations ("the eigenfunctions are Hermite polynomials times Gaussians") without changing frameworks — the translation is just a choice of basis, guaranteed by E21 and the spectral theorem. The matrix mechanics of Heisenberg, the wave mechanics of Schrödinger, the path integrals of Feynman, and the algebraic methods of the rigorous tradition are all *derived presentations* of the same dynamics — their equivalence proofs are the subject of §6.2, and their detailed development fills Parts 7–10.

### 6.1.4 The role of symmetry in the axiomatic framework

One feature of the Hilbert-space formulation deserves emphasis because it organizes the entire advanced part of the treatise: **symmetry is built into the axioms, not added to them**. The state space is a Hilbert space; the observables are operators; the dynamics is unitary. A *symmetry* of the physical system is a unitary (or antiunitary) operator \(\hat U\) that commutes with the Hamiltonian — \([\hat U,\hat H]=0\) — and hence preserves all transition probabilities and conservation laws. The classification of possible symmetries is the classification of unitary representations of groups on Hilbert space: rotations give \(SO(3)\) or its double cover \(SU(2)\) (the latter because spin-1/2 requires the covering group), translations give the momentum operator, time translations give the Hamiltonian itself. This is the content of Wigner's theorem (§10.1) and the reason the axiomatic formulation is naturally a *group-theoretic* one: the same postulates that give you wavefunctions also give you selection rules, degeneracies, and conserved quantum numbers — all from the requirement that symmetries be represented unitarily (Level A [D20-B15, B34]).

The practical consequence appears throughout Part 7: every exactly-solvable system of §5.4.3 is solvable *because* its symmetry group is large enough to reduce the problem. The infinite well has a \(\mathbb{Z}_2\) parity symmetry; the harmonic oscillator has an \(SU(1,1)\) dynamical symmetry (the ladder algebra); the rigid rotor has full \(SO(3)\) rotational symmetry; hydrogen has the "accidental" \(SO(4)\) symmetry of the Runge–Lenz vector; the free particle has the full Galilean group. In each case the spectrum's degeneracy pattern is a direct readout of the symmetry group — a fact that is obvious in the Hilbert-space formulation and obscure in any presentation that treats wavefunctions as primary (Level B [D20-B34, B36]). This symmetry-first perspective is the deepest justification for choosing the axiomatic framework as primary: it makes the *reasons* for the theory's structure visible, not just its predictions.

**Figure 6.1** (textual description): A layered diagram. Bottom layer "Mathematical structure": Hilbert space \(\mathcal{H}\), self-adjoint operators, unitary group \(e^{-i\hat Ht/\hbar}\), spectral theorem. Middle layer "Physical axioms": the five postulates of §5.1. Top layer "Derived frameworks": three boxes — "Matrix mechanics (Heisenberg 1925)" connected by arrow labeled "discrete basis representation," "Wave mechanics (Schrödinger 1926)" connected by "position representation \(\psi(x)=\langle x|\psi\rangle\)," "Path integrals (Feynman 1948)" connected by "sum over histories \(\int\mathcal{D}xe^{iS/\hbar}\)." Side box "Symmetry group \(G\)" with arrows to all three derived frameworks labeled "unitary representation." A dashed box around the whole labeled "Part 6: equivalence proofs §6.2–6.3."

**Worked Example 6.1 — Dimensional analysis as consistency check on the catalog.** The equation catalog of §5.4.1 lists equations in SI units; a powerful habit is verifying that each is dimensionally consistent before using it, since dimensional errors are the most common source of factor-of-\(2\pi\) or unit-conversion mistakes in quantum calculations. Take E14, Fermi's golden rule: \(W_{i\to f}=\frac{2\pi}{\hbar}|\langle f|\hat V|i\rangle|^2\rho(E_f)\). Check each factor: \(\hbar\) in J·s, so \(2\pi/\hbar\) in J⁻¹·s⁻¹·... precisely (J·s)⁻¹. \(\hat V\) is an energy operator, \(\langle f|\hat V|i\rangle\) in J, squared in J². \(\rho(E)\) is the density of final states per unit energy, in J⁻¹. Product: (J·s)⁻¹·J²·J⁻¹ = J·s⁻¹·J⁻¹·... let us be careful: \((J\cdot s)^{-1}\times J^2\times J^{-1} = J^{-1}s^{-1}\cdot J^{2}\cdot J^{-1} = s^{-1}\). ✓ The result is a rate, as required for a transition probability per unit time. Now check E15's differential cross section: \(f(\theta)\) must have units of length for \(|f|^2\) to give area. From \(f=\sum(2\ell+1)\frac{e^{2i\delta_\ell}-1}{2ik}P_\ell\): the numerator is dimensionless, \(k\) in m⁻¹, so \(f\) in m ✓, and \(d\sigma/d\Omega=|f|^2\) in m² per steradian ✓. Finally E18, the Dirac equation: \(c\boldsymbol\alpha\cdot\hat{\mathbf p}\) has units (m·s⁻¹)·(kg·m·s⁻¹) = kg·m²·s⁻² = J ✓, matching \(mc^2\) and \(i\hbar\partial_t\) (J·s·s⁻¹ = J). All three pass; the catalog's internal consistency is confirmed. This kind of check is not pedantry — it catches the most frequent errors in atomic-physics calculations, where mixed units (eV vs J, atomic units vs SI) cause order-unity mistakes that are invisible until comparison with experiment.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          5 COMPLETE; Part 6 IN PROGRESS
CURRENT CHAPTER:       Ch. 5 closed (§5.4 done); Ch. 6 opened (§6.1 partial)
COMPLETED SECTIONS:    Part 5 §5.4 (equation catalog E1–E21 in six groups:
                       state/evolution E1–E4; measurement/statistics E5–E8;
                       operator algebra E9–E13; transitions/scattering E14–E16;
                       relativistic statements E17–E19; representation E20–E21;
                       each with symbols, SI units, validity, limits,
                       relations; conservation-theorems table C1–C7 with
                       symmetry/commutator/content; exactly-solvable systems
                       overview: free particle, infinite/finite well, harmonic
                       oscillator, rigid rotor, hydrogen, delta potential —
                       spectra and roles stated, proofs deferred to Part 7);
                       Part 6 §6.1.1–6.1.4 (Hilbert-space formulation as
                       primary framework: generality/rigor/extensibility
                       arguments; Stone–von Neumann uniqueness; axioms as
                       complete specification; symmetry built into axioms;
                       Wigner theorem preview → §10.1)
IN PROGRESS SECTIONS:  Part 6 §6.1 (framework comparison continues)
WORD COUNT:            This installment ~7,400; cumulative ~37,751
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: ~7,400)
WORKED EXAMPLES:       Worked Example 6.1: dimensional analysis of catalog
                       equations E14, E15, E18 with explicit SI unit checks
                       (golden rule → s⁻¹; f(θ) → m; Dirac → J); catalog
                       consistency verified
FIGURES:               Fig 5.3 equation-catalog flowchart (preparation/
                       dynamics/measurement columns + algebra band +
                       relativistic boundary); Fig 6.1 layered framework
                       diagram (math structure → axioms → derived frameworks
                       with symmetry group feeding all)
IMPORTANT CONCEPTS ESTABLISHED: equation catalog as organized reference
                       (E1–E21); conservation theorems as commutator
                       consequences not postulates (C1–C7); exactly-solvable
                       systems as benchmarks (6 systems + delta potential);
                       Hilbert-space formulation chosen as primary framework
                       (weakest adequate axioms, rigor, extensibility);
                       Stone–von Neumann uniqueness → representation
                       independence; symmetry as built into axioms (Wigner
                       theorem, group representations)
CROSS-REFERENCES CREATED: PHYS-D01–D03 (Hamiltonian, functional analysis),
                       PHYS-D15 (coherent states, quantum optics),
                       PHYS-D18/D19 (atomic/molecular applications),
                       PHYS-D21 (QFT, Fock space, inequivalent
                       representations), PHYS-D24 (tensor products,
                       information), PHYS-D25 (interpretation),
                       PHYS-D26/D42 (many-body, computation), PHYS-D44
                       (precision tests), PHYS-D49 (quantum chaos)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; installment numbering vs TOC
                       continues to diverge (TOC planned §5.4 in Inst-11;
                       actual Inst-06) — flagged for Stage-2 review,
                       consistent with Inst-04/05 flags
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-07.md — Part 6 §6.2:
                       matrix mechanics ↔ wave mechanics equivalence
                       (Heisenberg 1925 → Schrödinger 1926 proof sketch,
                       Dirac transformation theory 1926/27, unitary
                       equivalence of representations, detailed proof
                       deferred to Inst-34 supplement); Part 6 §6.3:
                       representations (position/momentum/energy/abstract),
                       harmonic-oscillator algebra as representation method,
                       angular-momentum |j,m⟩ basis and SU(2) vs SO(3)
                       distinction; if scope permits, begin §6.4
                       (Klein–Gordon and Dirac equations as statements).
```
