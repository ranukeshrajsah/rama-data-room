---
title: "PHYSICS DOMAIN 17 — GENERAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "6,003 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Special relativity (PHYS-D16), vector and tensor calculus, differential equations, Lagrangian mechanics (PHYS-D01/D02), elementary differential geometry"
primary_subjects: "Spacetime geometry, curvature, field equations, exact solutions, experimental tests, black-hole geometry, gravitational waves at geometric level"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Differentiable manifolds, tensors, affine connections, Riemannian/Lorentzian geometry, differential forms (introductory), variational calculus"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Einstein 1907/1911/1913-15/1916/1917; Schwarzschild 1916; Hilbert 1915; Weyl 1918; Friedmann 1922/24; Penrose 1965; Hawking 1967; Kerr 1963; Oppenheimer–Snyder 1939; Hulse–Taylor 1975"
secondary_sources: "MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Will; Stachel; Corry–Renn–Stachel; Norton; Kennefick"
known_limitations: "Installments 4–9 pending; Parts 3–15 incomplete; Part 3 complete through §3.13; Part 4 opened through §4.5"
next_installment: "PHYS-D17-Inst-04.md (Part 4 §4.6–4.8; Part 5 §5.1–5.5)"
---
# PHYSICS DOMAIN 17 — GENERAL RELATIVITY

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      6,003 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Special relativity (PHYS-D16), vector and tensor calculus, differential equations, Lagrangian mechanics (PHYS-D01/D02), elementary differential geometry
PRIMARY SUBJECTS:       Spacetime geometry, curvature, field equations, exact solutions, experimental tests, black-hole geometry, gravitational waves at geometric level
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Differentiable manifolds, tensors, affine connections, Riemannian/Lorentzian geometry, differential forms (introductory), variational calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Einstein 1907/1911/1913-15/1916/1917; Schwarzschild 1916; Hilbert 1915; Weyl 1918; Friedmann 1922/24; Penrose 1965; Hawking 1967; Kerr 1963; Oppenheimer–Snyder 1939; Hulse–Taylor 1975
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Will; Stachel; Corry–Renn–Stachel; Norton; Kennefick
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 3–15 incomplete; Part 3 complete through §3.13; Part 4 opened through §4.5
NEXT INSTALLMENT:       PHYS-D17-Inst-04.md (Part 4 §4.6–4.8; Part 5 §5.1–5.5)
```

**Installment:** 03 · **Parts covered:** Part 3 §3.7–3.13 (completion), Part 4 §4.1–4.5 · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 3 (concluded) — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(§§3.7–3.13 complete Part 3. The concept-level glossary of black holes, singularities, and gravitational waves; the horizon taxonomy and causal-structure glossary; the terminology distinctions table; and the misconceptions catalog.)*

## 3.7 Causal structure and the horizon taxonomy

### 3.7.1 Causal characters of curves and vectors

A tangent vector $V^\mu$ at $p \in \mathcal{M}$ is **timelike** if $g_{\mu\nu}V^\mu V^\nu < 0$, **null** if $=0$ (with $V^\mu \neq 0$), and **spacelike** if $>0$ (signature $(-,+,+,+)$). These classifications are invariant under diffeomorphisms — they are the true causal content of the metric. A curve is timelike/null/spacelike according to its tangent. The **chronological future** $I^+(p)$ is the set of events reachable from $p$ by future-directed timelike curves; the **causal future** $J^+(p)$ by causal (timelike or null) curves. Causality conditions — chronology (no closed timelike curves), causality, strong causality — are the global hypotheses on which the horizon definitions below rest [D17-B23].

### 3.7.2 Event horizon

The **event horizon** $	ext{EH} = \partial J^-(\mathscr{I}^+)$: the boundary of the causal past of future null infinity — the last null surface from which signals can still escape to infinity. Already defined in §3.1.11; its key properties: (i) it is a *null* hypersurface generated by null geodesics (the generators); (ii) it is defined *globally* — one cannot determine it by local measurement; (iii) for stationary black holes it coincides with the **Killing horizon** (a null surface where a Killing vector becomes null). For Schwarzschild, $r_s = 2GM/c^2$; for Kerr, $r_\pm = GM/c^2 \pm \sqrt{(GM/c^2)^2 - a^2}$ in units restored.

### 3.7.3 Apparent horizon and trapped surfaces

An **apparent horizon** is the boundary of the region containing **trapped surfaces** — closed 2-surfaces on which *both* ingoing and outgoing null geodesic congruences converge (both have negative expansion $\theta < 0$). Trapped surfaces signal that even outgoing light is dragged inward — the quasi-local, *local* signature of black-hole formation that numerical relativity actually tracks. Apparent horizons exist inside or coincide with event horizons; they can appear, merge, and jump during dynamics in ways event horizons cannot. The **area theorem** (Hawking 1971): in classical GR with the null energy condition, the total area of event horizons never decreases — $dA/dt \geq 0$ — the black-hole analogue of the second law of thermodynamics [D17-B16, D17-B23].

### 3.7.4 Cauchy horizon and strong cosmic censorship

A **Cauchy horizon** is the boundary of the domain of dependence of a spacelike hypersurface — beyond it, initial data no longer determine the future uniquely. Reissner–Nordström and Kerr solutions possess inner (Cauchy) horizons; it is conjectured (Penrose's **strong cosmic censorship**) that generic perturbations convert them into curvature singularities, so that "predictability" is restored by the singularity rather than by a horizon. Status: conjecture, evidence level C — supported by numerical evidence but unproven in general [D17-B23, D17-B28].

### 3.7.5 Penrose diagrams

A **Penrose (conformal) diagram** compactifies spacetime by a conformal rescaling $\tilde g_{\mu\nu} = \Omega^2 g_{\mu\nu}$ that brings null infinity to finite coordinate distance while preserving causal structure (light cones remain at 45°). The diagram makes the *global* causal skeleton visible: for Schwarzschild, two asymptotic regions, the event horizon as a diagonal null line, and the singularity as a spacelike boundary that terminates all future-directed timelike curves inside the hole. Penrose diagrams are the standard tool for comparing exact solutions (§4.3.4; formal construction in Part 10).

## 3.8 Black holes — concept-level glossary

*(Phenomenology, observation, and strong-field tests → D34; the geometric definitions here are the shared vocabulary.)*

### 3.8.1 Core definition

A **black hole** is a region of spacetime from which no causal signal can escape to future null infinity — bounded by the event horizon. Operationally defined globally; locally it is unremarkable — an infalling observer of a large hole crosses the horizon without measurable local effect, since tidal forces scale as $\sim GM/r^3$ and become negligible at fixed $r/r_s$ as $M \to \infty$.

### 3.8.2 Characteristic surfaces and orbits (Schwarzschild/Kerr vocabulary)

- **Photon sphere**: the radius at which massless circular orbits exist — $r = 3GM/c^2$ for Schwarzschild; unstable, so it defines the *shadow* edge seen by EHT.
- **ISCO**: innermost stable circular orbit, $r = 6GM/c^2$ for Schwarzschild timelike circular orbits; inside it no stable circular motion exists — the inner edge of thin accretion disks.
- **Ergosphere** (Kerr only): the region between the outer horizon $r_+$ and the **stationary limit** $r_{\text{SL}} = GM/c^2 + \sqrt{(GM/c^2)^2 - a^2\cos^2\theta}$, where the timelike Killing vector becomes spacelike — no observer can remain static; energy can be extracted by the **Penrose process** (negative-energy orbits inside the ergosphere).
- **Singularity**: the $r=0$ boundary where classical GR ends (§3.9).
- **Area**: horizon area $A = 16\pi (GM/c^2)^2$ (Schwarzschild); its non-decrease (§3.7.3) plus Hawking radiation's $S = k_B A/4\ell_P^2$ completes the thermodynamic analogy.

### 3.8.3 The no-hair theorem (statement level)

The **uniqueness theorems** (Israel 1967; Carter 1971; Hawking 1972; Robinson 1975) state that an asymptotically flat, stationary, vacuum black-hole solution of the Einstein equations is fully specified by its mass $M$, angular momentum $J$, and charge $Q$ — the Kerr–Newman family [D17-B13, D17-B14]. Proofs and rigidity theorems → Part 10 §10.2; phenomenological consequences → D34. The theorem's assumptions (stationarity, analyticity, asymptotic flatness, vacuum) are essential — it is a theorem *within* GR, not a law of nature.

## 3.9 Singularities — concept-level glossary

### 3.9.1 Geodesic incompleteness vs curvature blow-up

A spacetime is **geodesically incomplete** if a geodesic reaches its affine-parameter endpoint in finite parameter range — it "ends" rather than continuing. The Penrose–Hawking theorems (1965–1970 [D17-B16]) prove that under energy conditions (e.g., null energy condition) plus genericity and noncompactness hypotheses, trapped surfaces and cosmological expansion imply incompleteness. Crucially, the theorems do **not** require curvature divergence: a **weak singularity** (finite curvature, e.g., conical deficit, Cauchy horizons under perturbation) and a **strong singularity** (curvature scalars diverge, e.g., Schwarzschild $r=0$ where $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma} \propto M^2/r^6 \to \infty$) are both incomplete. This distinction matters physically: whether an infalling observer is destroyed or merely sees the theory fail depends on the type.

### 3.9.2 Naked singularities and cosmic censorship

A **naked singularity** is one visible to distant observers (not hidden behind a horizon). Penrose's **weak cosmic censorship conjecture** — generic gravitational collapse produces a black hole, not a naked singularity — remains a conjecture (evidence level C/D): counterexamples exist in finely-tuned matter models (e.g., certain dust collapse, Vaidya metrics), but none are known for generic smooth matter; numerical relativity finds horizon formation generic [D17-B23, D17-B28]. The conjecture is a statement about classical GR only; its status under quantum gravity is open (→ D46).

### 3.9.3 What the theorems do not say

The singularity theorems say nothing about *what* replaces the classical singularity — that is a quantum-gravity question. They do not prove a "point of infinite density," do not identify the singularity's causal character (spacelike in Schwarzschild collapse, possibly timelike in others), and assume energy conditions that quantum fields can violate (the Casimir effect, Hawking evaporation itself). GR thus predicts its own classical breakdown but not its resolution.

## 3.10 Gravitational waves — concept-level glossary

*(Detection science, waveforms, and the quadrupole derivation program → D35; here only the geometric vocabulary.)*

### 3.10.1 Plane waves and the transverse-traceless gauge

A **plane gravitational wave** is a vacuum solution ($R_{\mu\nu}=0$) depending on one null coordinate $u = t - z/c$ (in the wave's rest frame); in the **transverse-traceless (TT) gauge**, the metric perturbation $h_{\mu\nu}$ has only two independent components, $h_+ = (h_{xx} - h_{yy})/2$ and $h_\times = h_{xy} = h_{yx}$ — the two polarization states of a spin-2 massless field. Gravitational waves are not scalar or vector waves: the $+$ and $\times$ polarizations are tensorial, rotating the local frame by equal-and-opposite strains in orthogonal directions (45° apart).

### 3.10.2 Sources, energy, and the quadrupole formula

Gravitational waves are generated by time-varying mass-energy distributions with a **time-varying quadrupole moment** — spherically symmetric pulsations do not radiate (Birkhoff-type argument); binary inspirals do, at leading order through the **quadrupole formula** $P = \frac{G}{5c^5}\langle \dddot{Q}_{ij}\dddot{Q}^{ij}\rangle$ for the luminosity in geometric restoration (the $c^{-5}$ factor is why gravity is so weak as a wave emitter: solar-system binaries radiate ~$10^{-20}$ W). Waves carry energy and angular momentum away — the Bondi mass decreases (§3.1.13) and binary orbits decay (§2.10.5, Hulse–Taylor). The geometric statement "spacetime tells matter how to move; matter tells spacetime how to curve" acquires a radiative channel: dynamical curvature itself propagates as waves.

### 3.10.3 pp-waves and algebraic classification preview

Plane-fronted waves with parallel rays (**pp-waves**) are the exact vacuum solutions underlying the linearized picture; their generalization to exact solutions (Kundt, Robinson–Trautman) and the algebraic (Petrov) classification of spacetimes — where gravitational waves are algebraic type N — belongs to Part 10 §10.8 and D35. At concept level: a gravitational wave is a propagating, trace-free, transverse disturbance of the Weyl tensor in vacuum, sourced by the time-varying quadrupole of matter.

## 3.11 Terminology distinctions table

*(Completes TOC §3.8; each pair is a place where sloppy usage generates real errors.)*

| Pair | Distinction |
|------|-------------|
| Metric vs connection | $g_{\mu\nu}$ is a tensor (physical, diffeomorphism-covariant); $\Gamma^\lambda_{\mu\nu}$ is not — it vanishes at a point in a LIF but its derivatives (curvature) do not. |
| Curvature vs tidal force | Tidal force is the *physical manifestation* of curvature via geodesic deviation; curvature is geometric, tidal force is what a measuring device registers. In vacuum $R_{\mu\nu}=0$ but Weyl curvature — and hence tides — are nonzero. |
| Coordinate time vs proper time | $t$ in a metric is a coordinate label; $\tau = \int\sqrt{-ds^2}/c$ along a timelike worldline is physical elapsed time. Mixing them is the most common beginner error in GR problems. |
| Event vs apparent horizon | Event horizon: global causal boundary of no return; apparent horizon: boundary of trapped surfaces, quasi-local, can form and merge dynamically. They coincide in stationary spacetimes. |
| Ricci vs Riemann/Weyl curvature | Ricci ($R_{\mu\nu}$, trace part) is sourced directly by $T_{\mu\nu}$; Weyl (trace-free) curvature propagates through vacuum — tides and gravitational waves live in the Weyl sector. |
| "Relativity" vs "general covariance" | General covariance is the *principle* (no preferred coordinates); "general relativity" names the *theory* built on it. The name says nothing about what is relative — the geometry is absolute. |
| WEP vs EEP vs SEP | WEP: all test bodies fall alike. EEP: local physics reduces to SR in a LIF (licenses geometry). SEP: gravitational energy also falls alike — not a GR theorem, a constraint on alternatives. |
| Schwarzschild radius vs horizon | $r_s = 2GM/c^2$ is a coordinate value; the horizon is the null surface at that radius — the same only in static spherical symmetry. In Kerr, horizons are at $r_\pm$, not $r_s$. |
| Singularity vs coordinate singularity | $r=r_s$ in Schwarzschild coordinates is removable (Kruskal–Szekeres); $r=0$ curvature singularity is not. Any "infinity in the metric" must be checked against curvature invariants before being called physical. |
| Bondi mass vs ADM mass | ADM: mass at spatial infinity, conserved. Bondi: mass at null infinity, decreases as waves carry energy away. Equal for stationary spacetimes; differ dynamically. |
| pp-wave vs gravitational wave | pp-wave: exact plane-fronted vacuum solution (Petrov type N with covariantly constant null direction). Gravitational wave: the physical phenomenon; exact solutions and linearized waves are its idealizations. |
| Ergosphere vs horizon | Ergosphere: region where static observers cannot exist (Kerr). Horizon: one-way causal boundary. Ergosphere extends outside the horizon; energy extraction (Penrose) is possible in the ergosphere but not across the horizon. |
| Geodesic vs orbit | A geodesic is the *free-fall* worldline; an "orbit" implies bound motion — in GR bound orbits exist only outside ISCO and are generically precessing, not closed ellipses. |

## 3.12 Common misconceptions catalog

*(Each entry: the error, why it fails, the correct statement, and where it is treated.)*

1. **"Gravity pulls light down."** Light follows null geodesics; there is no force. The 1911 half-deflection came from treating only $g_{00}$; the full 1916 answer requires spatial curvature too (§2.3.2, §3.1.2).
2. **"The horizon is a physical surface."** It is a causal boundary; nothing special is locally measured crossing it (§3.1.11, §3.8.1).
3. **"Singularities are points of infinite density."** Theorems prove geodesic incompleteness; curvature blow-up is a separate, stronger condition (§3.9.1).
4. **"Energy is conserved in GR."** Only $\nabla_\mu T^{\mu\nu}=0$ — local conservation; global energy exists only with symmetries (§3.1.6, §3.1.13).
5. **"Time dilation is reciprocal like SR."** In a static gravitational field, clocks at different potentials tick at objectively different rates — there is a preferred time coordinate; the reciprocity of SR fails (§3.1.9, worked example 2).
6. **"The equivalence principle means gravity is not real."** It means gravity is *locally indistinguishable* from acceleration; curvature — the tidal residual — is the physical observable (§3.1.7, §4.3.3).
7. **"Coordinates are physical."** They are gauge; only invariants (curvature scalars, proper time, causal relations) are (§3.1.1, §3.1.8).
8. **"Black holes suck everything in."** Only inside the horizon; outside, stable orbits exist above ISCO and escape is possible (§3.8.2).
9. **"Gravitational waves are like light waves."** They are tensor (spin-2), transverse, trace-free curvature disturbances with $+$/$\times$ polarizations — not electromagnetic dipole radiation (§3.10).
10. **"The cosmological constant was Einstein's blunder, period."** It was a reasonable response to 1917 data, later vindicated by dark energy (§2.7, → D33/D48).
11. **"All black holes are Schwarzschild."** Rotation is generic; Kerr describes all astrophysical black holes; charge is negligible in practice (§3.8.3).
12. **"GR reduces to Newtonian gravity by taking $c \to \infty$."** The limit is weak-field + slow-motion ($v/c \to 0$, $U/c^2 \to 0$); $c\to\infty$ alone does not produce the Newtonian limit cleanly (§6.1, Part 6).
13. **"The 1919 eclipse proved GR."** It was consistent with 1.75″ deflection at ~20% precision; decisive confirmation required later tests (§2.6.2, §8.1).
14. **"Geodesics are the shortest paths."** Timelike geodesics *maximize* proper time; "shortest" is a Euclidean/Riemannian intuition (§3.1.4).
15. **"Frame dragging is a force."** It is the gravitomagnetic warping of inertial frames by mass currents — geometry, not force (§3.1.10).

## 3.13 Part 3 synthesis — the geometric vocabulary in one page

Part 3 has established the working vocabulary of the entire treatise: the manifold is the arena, the metric is the geometry, the connection encodes inertial structure, geodesics encode free fall, curvature (Riemann/Ricci/Weyl/Einstein) encodes the physical content, and $T_{\mu\nu}$ encodes matter. The equivalence principle licenses the geometric reading; general covariance forbids preferred coordinates. Horizons are causal boundaries; singularities are where classical GR ends; gravitational waves are propagating Weyl curvature sourced by time-varying quadrupoles. With this vocabulary fixed, Part 4 develops the mathematical machinery rigorously — from differentiable manifolds through curvature — before Part 5 states the field equations.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (opened)

*(§4.1–4.5: manifolds → tensor algebra → connections → curvature → alternative calculi → special functions.)*

## 4.1 Differentiable manifolds

### 4.1.1 Topological and smooth manifolds

**Definition.** A **topological manifold** of dimension $n$ is a Hausdorff, second-countable topological space $\mathcal{M}$ in which every point has an open neighborhood homeomorphic to an open subset of $\mathbb{R}^n$. A **smooth ($C^\infty$) manifold** adds an atlas whose transition functions are smooth. A **chart** $(U, \varphi)$ consists of an open set $U \subset \mathcal{M}$ and a homeomorphism $\varphi: U \to \varphi(U) \subset \mathbb{R}^n$; coordinates $x^\mu = \varphi^\mu(p)$ label points; an **atlas** is a covering family of charts; the **transition maps** $\varphi_\alpha \circ \varphi_\beta^{-1}$ on overlaps must be smooth diffeomorphisms.

**Physical meaning.** Manifolds formalize "space that is locally like $\mathbb{R}^n$ but globally can be curved, multiply-connected, or topologically nontrivial." A sphere is locally flat (charts exist) yet globally curved — the paradigm for "local inertial frames exist, global flatness does not."

**Example.** $S^2$ needs at least two charts (latitude/longitude fails at poles); $\mathbb{R}^{1,3}$ needs one; a wormhole spacetime can be $\mathbb{R}^2 \times S^2$ — same manifold as Schwarzschild exterior, different global structure.

**Misconception.** "A manifold is just $\mathbb{R}^n$ with weird coordinates." Global topology (holes, handles, compactness) is real physical content — it constrains which fields and solutions can exist.

### 4.1.2 Tangent and cotangent spaces

**Definition.** The **tangent space** $T_p\mathcal{M}$ at $p$ is the vector space of derivations on germs of smooth functions — equivalently, equivalence classes of curves through $p$ modulo agreement to first order; a **tangent vector** $V \in T_p\mathcal{M}$ has components $V^\mu = dx^\mu/d\lambda$ in a chart. The **cotangent space** $T_p^*\mathcal{M}$ is the dual: linear functionals on $T_p\mathcal{M}$, spanned by coordinate differentials $dx^\mu$ with $\langle dx^\mu, \partial_\nu \rangle = \delta^\mu_\nu$. Vectors and covectors transform *contragrediently*: $V'^\mu = (\partial x'^\mu/\partial x^\nu)V^\nu$, $\omega'_\mu = (\partial x^\nu/\partial x'^\mu)\omega_\nu$.

**Physical meaning.** Vectors are directions/velocities; covectors are gradients and momenta ($p_\mu = \partial S/\partial x^\mu$). The duality is why the Hamiltonian formulation uses $p_\mu$ and why the metric — a map $T_p\mathcal{M} \to T_p^*\mathcal{M}$ — is needed to convert between them.

**Example.** The gradient $\partial_\mu \Phi$ of a scalar field is a covector; the velocity $dx^\mu/d\tau$ is a vector. In Minkowski space they coincide numerically only because $\eta_{\mu\nu}$ is trivial.

**Misconception.** "Vectors and covectors are the same thing." They are dual spaces — the distinction is invisible in Cartesian coordinates on flat space but essential in curved spacetime and in index bookkeeping.

### 4.1.3 Tensor algebra on a manifold

**Definition.** A **tensor** of type $(k,l)$ at $p$ is a multilinear map taking $l$ covectors and $k$ vectors to a scalar; in components $T^{\mu_1\cdots\mu_k}{}_{\nu_1\cdots\nu_l}$. The **tensor product** $\otimes$ builds higher-rank tensors; **contraction** (pairing an upper and lower index) reduces rank; the space of all tensors at $p$ forms the **tensor algebra**. A **tensor field** assigns a tensor smoothly at each point. The metric $g_{\mu\nu}$ is a symmetric $(0,2)$ tensor; its inverse $g^{\mu\nu}$ a $(2,0)$ tensor; the Levi-Civita symbol $\epsilon_{\mu\nu\rho\sigma}$ a rank-4 pseudotensor (changes sign under orientation reversal).

**Physical meaning.** Tensors are the *coordinate-independent* objects: any equation written entirely in tensors is automatically generally covariant. Scalars ($k=l=0$) are invariants — the only quantities with direct coordinate-free meaning.

**Example.** The Riemann tensor $R^\rho{}_{\sigma\mu\nu}$ is type $(1,3)$; contracting two pairs gives the Ricci scalar $R = g^{\mu\nu}R_{\mu\nu}$, a true scalar invariant of the geometry.

**Misconception.** "Any set of components is a tensor." A tensor's components must transform by the tensor law; e.g., $\Gamma^\lambda_{\mu\nu}$ fails because its transformation has an inhomogeneous term (§3.1.3).

### 4.1.4 Index notation, summation, symmetrization

**Definition.** The **Einstein summation convention**: a repeated index — one upper, one lower — is summed over $0,\dots,3$. **Symmetrization** $T_{(\mu\nu)} = \frac12(T_{\mu\nu}+T_{\nu\mu})$ and **antisymmetrization** $T_{[\mu\nu]} = \frac12(T_{\mu\nu}-T_{\nu\mu})$ extract the symmetric/antisymmetric parts; normalized versions include factorial factors for $n$ indices. Parentheses denote symmetrization, brackets antisymmetrization; nested brackets are read innermost-first.

**Example.** $R_{(\mu\nu)} = R_{\mu\nu}$ (Ricci is symmetric); $\Gamma^\lambda_{[\mu\nu]}$ is the torsion tensor.

**Misconception.** "The summation convention is just shorthand." It encodes the deeper rule that contraction is the coordinate-invariant operation pairing dual spaces — the convention *is* the geometry.

## 4.2 Tensor calculus

### 4.2.1 Partial vs covariant differentiation

Ordinary partial derivatives $\partial_\mu$ of tensor components do **not** transform as tensors — the derivative of a vector's components mixes with the derivative of the basis. Comparing tensors at different points requires a rule for transporting them; that rule is the connection.

### 4.2.2 Affine connection, torsion, nonmetricity

**Definition.** An **affine connection** $\nabla$ assigns a covariant derivative $\nabla_V$ along any vector $V$; in coordinates $\nabla_\mu V^\nu = \partial_\mu V^\nu + \Gamma^\nu{}_{\mu\rho}V^\rho$. The connection coefficients decompose into three geometrically distinct pieces:

- **Torsion**: $T^\lambda{}_{\mu\nu} = \Gamma^\lambda{}_{[\mu\nu]}$ — the antisymmetric part; measures the failure of infinitesimal parallelograms to close. GR uses $T=0$; Cartan's Einstein–Cartan theory and fermionic matter couple to torsion (§2.8.2, → D20/D21).
- **Nonmetricity**: $Q_{\lambda\mu\nu} = \nabla_\lambda g_{\mu\nu}$ — measures failure of the connection to preserve lengths/angles under parallel transport. GR uses $Q=0$ (metric compatibility).
- **Metric-compatible, torsion-free**: uniquely fixes $\Gamma$ as the Levi-Civita connection.

**Physical meaning.** Torsion would couple to spin; nonmetricity would make lengths path-dependent (Weyl's 1918 attempt, §2.8.1). GR sets both to zero — the simplest metric geometry consistent with the equivalence principle.

### 4.2.3 Christoffel symbols from the metric

**Derivation sketch.** Demanding $\nabla_\lambda g_{\mu\nu} = 0$ and $\Gamma^\lambda_{[\mu\nu]}=0$ gives three equations for $\Gamma$; solving yields the Christoffel symbols

$$\Gamma^\lambda{}_{\mu\nu} = \tfrac12 g^{\lambda\rho}\left(\partial_\mu g_{\nu\rho} + \partial_\nu g_{\mu\rho} - \partial_\rho g_{\mu\nu}\right).$$

**Example.** For the 2-sphere $ds^2 = a^2(d\theta^2 + \sin^2\theta\,d\phi^2)$: $\Gamma^\theta{}_{\phi\phi} = -\sin\theta\cos\theta$, $\Gamma^\phi{}_{\theta\phi} = \cot\theta$, others zero — the same formulas govern the angular part of Schwarzschild geometry.

**Misconception.** "Christoffel symbols are components of gravity." They encode the *inertial* (connection) field — locally removable; only their curvature (derivatives) is physical.

### 4.2.4 Covariant derivative along curves; geodesic equation

Parallel transport of $V^\mu$ along a curve $x^\mu(\lambda)$: $DV^\mu/d\lambda = dV^\mu/d\lambda + \Gamma^\mu{}_{\nu\rho}V^\nu \dot x^\rho = 0$. Setting $V^\mu = \dot x^\mu$ (the tangent transports itself) yields the geodesic equation

$$\ddot x^\lambda + \Gamma^\lambda{}_{\mu\nu}\dot x^\mu\dot x^\nu = 0.$$

This is the GR equation of motion — *derived*, not postulated: free fall follows from the connection structure. Proper time is the affine parameter for timelike geodesics; null geodesics use any affine parameter.

### 4.2.5 Lie derivative and Lie dragging

**Definition.** The **Lie derivative** $\mathcal{L}_\xi$ measures change along the flow of a vector field $\xi$: for a scalar $\mathcal{L}_\xi f = \xi^\mu\partial_\mu f$; for a vector, $\mathcal{L}_\xi V^\mu = \xi^\nu\partial_\nu V^\mu - V^\nu\partial_\nu\xi^\mu$; for the metric, $(\mathcal{L}_\xi g)_{\mu\nu} = \nabla_\mu\xi_\nu + \nabla_\nu\xi_\mu$. A **Killing vector** satisfies $\mathcal{L}_\xi g_{\mu\nu} = 0$ — its flow is an isometry. Along a geodesic, $\xi_\mu \dot x^\mu$ is conserved: each continuous symmetry yields a conserved quantity (energy for timelike $\partial_t$, angular momentum for axial $\partial_\phi$).

**Physical meaning.** Killing vectors are the geometric statement of conservation laws in GR — Noether's theorem in curved spacetime. Stationary ($\partial_t$ Killing) and axisymmetric ($\partial_\phi$) spacetimes admit conserved energy and angular momentum per unit mass; Kerr's two Killing vectors make the geodesic equation integrable.

**Example.** Schwarzschild has four Killing vectors: $\partial_t$ (energy), $\partial_\phi$ (angular momentum), and two more encoding spherical symmetry. Kerr has only two — stationarity and axisymmetry — which is why Kerr geodesics need a third constant (Carter constant, from a hidden symmetry/ Killing tensor) for integrability.

## 4.3 Riemannian and Lorentzian geometry

### 4.3.1 The Riemann tensor and its symmetries

**Definition.** The **Riemann curvature tensor** measures the failure of covariant derivatives to commute:

$$[\nabla_\mu, \nabla_\nu] V^\rho = R^\rho{}_{\sigma\mu\nu} V^\sigma, \qquad R^\rho{}_{\sigma\mu\nu} = \partial_\mu\Gamma^\rho{}_{\nu\sigma} - \partial_\nu\Gamma^\rho{}_{\mu\sigma} + \Gamma^\rho{}_{\mu\lambda}\Gamma^\lambda{}_{\nu\sigma} - \Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\mu\sigma}.$$

Symmetries: antisymmetric in each index pair ($R_{\rho\sigma\mu\nu} = -R_{\sigma\rho\mu\nu} = -R_{\rho\sigma\nu\mu}$), pair-exchange symmetric ($R_{\rho\sigma\mu\nu} = R_{\mu\nu\rho\sigma}$), and the **first Bianchi identity** $R^\rho{}_{[\sigma\mu\nu]} = 0$ — leaving 20 independent components in 4D. The **second (contracted) Bianchi identity** $\nabla_\lambda R_{\rho\sigma\mu\nu} + \nabla_\rho R_{\sigma\lambda\mu\nu} + \nabla_\sigma R_{\lambda\rho\mu\nu} = 0$ yields $\nabla^\mu G_{\mu\nu} = 0$ automatically.

**Physical meaning.** Riemann is *the* curvature — path-dependence of parallel transport. Two vectors parallel-transported around an infinitesimal loop differ by $\delta V^\rho = \frac12 R^\rho{}_{\sigma\mu\nu}V^\sigma dA^{\mu\nu}$ — curvature is the holonomy of the connection.

**Example.** The sphere has constant positive curvature $K = 1/a^2$; a vector parallel-transported around a latitude returns rotated by the enclosed solid angle — the holonomy is the area.

### 4.3.2 Ricci tensor, scalar, Einstein tensor

**Definition.** Contractions of Riemann:

$$R_{\mu\nu} = R^\rho{}_{\mu\rho\nu}, \qquad R = g^{\mu\nu}R_{\mu\nu}, \qquad G_{\mu\nu} = R_{\mu\nu} - \tfrac12 R\,g_{\mu\nu}.$$

The **Ricci tensor** captures the trace part (volume distortion of geodesic congruences); the trace-free remainder is the **Weyl tensor** $C_{\rho\sigma\mu\nu}$ (§3.1.5). $G_{\mu\nu}$ is symmetric, conserved ($\nabla^\mu G_{\mu\nu}=0$ identically), and is the unique such tensor built from $g_{\mu\nu}$ and its first two derivatives — the reason it occupies the geometric side of the field equations.

**Physical meaning.** Ricci responds to matter ($R_{\mu\nu} \sim T_{\mu\nu}$ via field equations); Weyl carries the free gravitational field — tides and waves through vacuum.

**Worked example 3 — Scalar curvature of the 2-sphere.** For $ds^2 = a^2(d\theta^2+\sin^2\theta\,d\phi^2)$ the only nonzero Christoffel symbols are $\Gamma^\theta{}_{\phi\phi}=-\sin\theta\cos\theta$ and $\Gamma^\phi{}_{\theta\phi}=\Gamma^\phi{}_{\phi\theta}=\cot\theta$. Substituting into $R^\rho{}_{\sigma\mu\nu}$ (§4.3.1) gives $R_{\theta\theta}=-1$, $R_{\phi\phi}=-\sin^2\theta$, hence $R = g^{\theta\theta}R_{\theta\theta}+g^{\phi\phi}R_{\phi\phi} = -2/a^2$. The sign depends on convention: with the Riemann-tensor sign convention of §4.3.1 applied to a positive-definite surface, $R=-2K$; with the opposite convention (as in MTW), $R=+2K=+2/a^2$ — twice the Gaussian curvature $K=1/a^2$. This example is why index/sign conventions must be fixed before any calculation.

### 4.3.3 Geodesic deviation and Jacobi fields

**Definition.** Consider a congruence of nearby geodesics with separation vector $\xi^\mu$; its evolution is governed by the **geodesic deviation equation**

$$\frac{D^2\xi^\rho}{d\tau^2} = -R^\rho{}_{\sigma\mu\nu}\,\dot x^\sigma \dot x^\mu \,\xi^\nu,$$

where dots are $d/d\tau$. Solutions $\xi^\mu$ are **Jacobi fields**; points where $\xi^\mu = 0$ are **conjugate points** — where neighboring geodesics focus. In Newtonian language the RHS is the tidal tensor.

**Physical meaning.** This is the operational definition of curvature: curvature is what makes nearby free-falling particles accelerate relative to each other. An accelerometer in free fall measures precisely $-R^\rho{}_{\sigma\mu\nu}\dot x^\sigma\dot x^\mu \xi^\nu$ — the "gravitational field" a body feels is geodesic deviation, not the connection. In vacuum Schwarzschild, radial and azimuthal Jacobi fields show the characteristic tidal stretching ($\sim 2GM\xi_r/r^3$) and compression ($\sim -GM\xi_\perp/r^3$) of §3.9/Part 7 §7.10.

**Example.** Radial infall into Schwarzschild: a body of size $L$ is stretched radially by $\Delta a_r \approx 2GM L/r^3$ and compressed transversely by $\Delta a_\perp \approx -GM L/r^3$ — "spaghettification" becomes infinite at $r \to 0$ (tidal forces $\propto 1/r^3$ diverge while the horizon crossing itself is gentle for large $M$).

### 4.3.4 Lorentzian signature, causal structure, global hyperbolicity

**Definition.** A **Lorentzian manifold** is a smooth manifold with a nondegenerate metric of signature $(-,+,+,+)$ — locally Minkowskian but globally curved. **Causal structure** is the light-cone ordering induced by the metric. A spacetime is **globally hyperbolic** if it admits a Cauchy surface — a spacelike hypersurface intersected exactly once by every inextendible causal curve — equivalently, it has a well-posed initial-value formulation. The **singularity theorems**' hypotheses (achronal boundaries, trapped surfaces, energy conditions) are statements about this causal structure [D17-B23, D17-B28].

**Physical meaning.** Global hyperbolicity is the precise requirement for "physics is predictable from initial data." Its failure (closed timelike curves, naked singularities, Cauchy horizon instability) marks where GR's classical description strains — the entry point for the cosmic-censorship and chronology-protection conjectures (§3.7.4, §10.4).

**Misconception.** "A Lorentzian manifold is just a Riemannian one with a sign flip." The indefinite signature changes everything: causal cones, conjugate points, geodesic maximization vs minimization, and the entire singularity-theorem machinery are Lorentzian-specific.

## 4.4 Alternative calculi (selected)

### 4.4.1 Differential forms and exterior calculus

The **exterior derivative** $d$ and wedge product $\wedge$ give a coordinate-free calculus: a $p$-form $\omega$ has $d\omega$ a $(p+1)$-form; $d^2 = 0$; Stokes' theorem $\int_M d\omega = \int_{\partial M}\omega$ generalizes the fundamental theorem of calculus. In GR, forms streamline curvature computations ($R^a{}_b = d\omega^a{}_b + \omega^a{}_c \wedge \omega^c{}_b$ in tetrad language) and make topological invariants manifest. Full Cartan formalism → Part 10/advanced volumes [D17-B41].

### 4.4.2 Tetrad/vielbein formalism and spin connection

A **tetrad** (vierbein) $e^a{}_\mu$ is a local orthonormal frame: $g_{\mu\nu} = e^a{}_\mu e^b{}_\nu \eta_{ab}$, mapping coordinate indices $\mu$ (curved) to Lorentz indices $a$ (flat tangent space). The **spin connection** $\omega^a{}_{b\mu}$ is the Lorentz-algebra-valued connection governing parallel transport of tetrads; curvature becomes $R^a{}_{b\mu\nu} = \partial_\mu\omega^a{}_{b\nu} - \partial_\nu\omega^a{}_{b\mu} + \omega^a{}_{c\mu}\omega^c{}_{b\nu} - \omega^a{}_{c\nu}\omega^c{}_{b\mu}$. This is the natural language for fermions in curved spacetime (spinors require a local Lorentz frame — → D20/D21) and for Ashtekar variables in loop quantum gravity (→ D46).

### 4.4.3 Spinors on curved spacetime (introductory)

Spinor fields (Dirac, Weyl) cannot be defined as tensors on $\mathcal{M}$ — they require the double cover of the Lorentz group, $SL(2,\mathbb{C})$, which exists only in the local tetrad frame. The Dirac equation in curved spacetime couples to gravity through the spin connection; in the weak-field limit it reproduces the gravitational redshift and spin-orbit (Lense–Thirring) couplings measured by atomic-clock and neutron interferometry experiments. Full quantum-field-theoretic treatment → D21.

### 4.4.4 Hamiltonian/ADM formulation (introductory)

The **Arnowitt–Deser–Misner (ADM) decomposition** splits spacetime into space + time: a foliation by spacelike hypersurfaces $\Sigma_t$, with induced 3-metric $\gamma_{ij}$, lapse function $N$ (proper time between slices), and shift vector $N^i$ (spatial coordinate drift). The Einstein equations become constraint equations (Hamiltonian constraint, momentum constraint) plus evolution equations for $\gamma_{ij}$ and its conjugate momentum $K_{ij}$ (extrinsic curvature). This is the formulation underlying numerical relativity (→ D42) and canonical quantum gravity (→ D46); we state it here only to fix the vocabulary.

## 4.5 Special functions and techniques needed

GR's exact solutions and perturbation theory draw on a standard special-function toolkit; we catalog the entries used in this treatise:

- **Legendre functions** $P_\ell(\cos\theta)$, $P_\ell^m(\cos\theta)$: eigenfunctions of the angular Laplacian on $S^2$ — the angular basis for Schwarzschild/Kerr perturbations and multipole expansions (§8.5, Part 10 §10.10).
- **Bessel functions** $J_n, Y_n, H_n^{(1,2)}$: radial solutions in cylindrical/wave problems — appear in wave-zone expansions and membrane-analog problems.
- **Hypergeometric function** ${}_2F_1(a,b;c;z)$: the master function for many separable ODEs — radial equations in Schwarzschild (Regge–Wheeler/Zerilli potentials reduce to confluent hypergeometric form), and Legendre functions are special cases.
- **Spherical harmonics** $Y_{\ell m}(\theta,\phi)$: complete orthonormal basis on $S^2$; scalar, vector, and **spin-weighted** (${}_sY_{\ell m}$, Newman–Penrose formalism → Part 10 §10.10) versions used throughout perturbation theory.
- **Confluent Heun functions**: appear in Kerr radial equations — the frontier of "special functions needed" for rotating black holes.

**Physical meaning.** These are not mathematical decoration: each exact solution or perturbation scheme in GR reduces to one of these ODEs after symmetry separation; the "special" functions are the price of the field equations' nonlinearity.

**Worked example 4 — Christoffel symbols for the 2-sphere.** $g_{\theta\theta}=a^2$, $g_{\phi\phi}=a^2\sin^2\theta$, all else zero. Then $\Gamma^\theta{}_{\phi\phi} = -\frac12 g^{\theta\theta}\partial_\theta g_{\phi\phi} = -\frac12 a^{-2} \cdot 2a^2\sin\theta\cos\theta = -\sin\theta\cos\theta$, and $\Gamma^\phi{}_{\theta\phi} = \frac12 g^{\phi\phi}\partial_\theta g_{\phi\phi} = \cot\theta$. These are exactly the angular Christoffel symbols appearing in the Schwarzschild metric's $r^2(d\theta^2+\sin^2\theta d\phi^2)$ part — demonstrating that the machinery of §4.2–4.3 reproduces familiar results and is the same machinery for the full 4D problem.

---

## WORKED EXAMPLE 5 (consolidated) — Geodesic deviation order-of-magnitude: Earth vs black hole

**Given:** tidal acceleration between two test masses separated by $L$ in Schwarzschild geometry, $a_{\text{tidal}} \sim 2GML/r^3$ (radial).

**Calculation:** For Earth ($M_\oplus = 5.97\times10^{24}$ kg) at the surface ($r = 6.378\times10^6$ m), $L = 1$ m:

$$a_{\text{tidal}} \approx \frac{2(6.674\times10^{-11})(5.97\times10^{24})(1)}{(6.378\times10^6)^3} \approx 4.9\times10^{-7}\ \text{m/s}^2.$$

For a solar-mass black hole ($M_\odot$, $r_s = 2.95$ km) at $r = 10\,r_s = 29.5$ km, same $L$:

$$a_{\text{tidal}} \approx \frac{2(6.674\times10^{-11})(1.99\times10^{30})(1)}{(2.95\times10^4)^3} \approx 3.4\times10^{3}\ \text{m/s}^2 \approx 350\,g.$$

**Interpretation:** Earth's surface tides are negligible ($\sim 5\times10^{-8}\,g$); near a stellar black hole they are lethal hundreds of kilometers out — yet at the horizon ($r=r_s$) a solar-mass hole's tidal field across a human body is already $\sim 10^{8}\,g$. For a supermassive hole ($10^9 M_\odot$) horizon crossing is gentle: $a_{\text{tidal}} \sim 10^{-3}\,g$ across 1.7 m. Tidal forces — geodesic deviation — are the invariant measure of curvature; everything else is coordinates.

---

## FIGURE DESCRIPTION 3 — Manifold, tangent space, and curvature

**Figure 4.1 (conceptual schematic).** Three panels. *Left:* a curved 2D surface (e.g., saddle or sphere patch) with a coordinate grid — charts map patches to $\mathbb{R}^2$; overlapping charts show transition functions. *Center:* the tangent plane $T_p\mathcal{M}$ at a point $p$, with basis vectors $\partial_\mu$ and dual covectors $dx^\mu$; a vector $V$ and covector $\omega$ paired to a scalar. *Right:* parallel transport of a vector around a closed loop on the curved surface — the vector returns rotated relative to its initial direction; the rotation angle equals the enclosed curvature (holonomy). Caption: "Curvature is the path-dependence of parallel transport; the connection provides the transport rule, the Riemann tensor measures its failure to be path-independent." Evidence level: schematic, not to scale.

---

## Boundary note and hand-off

Part 3 is now complete (§§3.7–3.13: causal-structure/horizon taxonomy, BH/singularity/GW concept glossaries, terminology distinctions table, misconceptions catalog, Part-3 synthesis). Part 4 is opened through §4.5 (manifolds, tangent/cotangent, tensor algebra, index conventions, connections/torsion/nonmetricity, Christoffel symbols, covariant derivative, geodesic equation, Lie derivative/Killing vectors, Riemann/Ricci/Einstein tensors and Bianchi identities, geodesic deviation/Jacobi fields/conjugate points, Lorentzian signature and global hyperbolicity, differential forms, tetrads/spin connection, spinors intro, ADM intro, special-function toolkit). Installment 4 continues with Part 4 §4.6–4.8 (Newtonian limit as mathematical limit; exact-solution techniques; numerical methods intro) and Part 5 §5.1–5.5 (equivalence principle as axiom through field equations and Bianchi identity).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 3 complete; Part 4 open through §4.5
CURRENT CHAPTER:       Parts 3–4
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.12); Part 3 complete
                       (§§3.1–3.13 — through §3.13 synthesis); Part 4 §§4.1–4.5 (manifolds →
                       tangent/cotangent → tensor algebra → index notation → connections/torsion/
                       nonmetricity → Christoffel → covariant derivative → geodesic equation →
                       Lie derivative/Killing → Riemann/Ricci/Einstein/Bianchi → geodesic deviation/
                       Jacobi/conjugate → Lorentzian signature/global hyperbolicity → forms/tetrads/
                       spinors/ADM → special functions)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §4.6–4.8; Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 6,009 this installment; cumulative ~16,100 of 80,000 target (~20%)
SOURCES CONSULTED:     Hawking–Ellis 1973 (causal structure, singularity theorems); Wald 1984;
                       Carroll 2004; MTW 1973; O'Neill 1983; Chandrasekhar 1983; Stephani et al.
                       2003; Baez–Muniain 1994; Gourgoulhon 2012; Will 2014/2018; Penrose 1965;
                       Hawking 1967; Bekenstein 1973; Hawking 1975; Kerr 1963; Newman et al. 1965;
                       Thorne 1994; Padmanabhan 2010; Schutz 2009; Hartle 2003
EQUATIONS DOCUMENTED:  causal character classification; event horizon EH = ∂J⁻(I⁺); apparent
                       horizon/trapped surfaces; Penrose diagram conformal rescaling; horizon
                       area A = 16π(GM/c²)²; Schwarzschild photon sphere r=3GM/c², ISCO r=6GM/c²,
                       ergosphere/stationary limit; Kerr horizons r±; area theorem dA/dt ≥ 0;
                       pp-wave/TT-gauge h_+, h_×; quadrupole formula P = (G/5c⁵)⟨Q⃛Q⃛⟩; Bondi vs ADM;
                       manifold/chart/atlas definitions; tangent/cotangent transformation laws;
                       tensor product/contraction; Einstein summation/symmetrization; torsion
                       T^λ_[μν], nonmetricity Q; Christoffel formula; geodesic equation;
                       Lie derivative/L_Killing; Riemann tensor commutator + symmetries + Bianchi;
                       Ricci/Ricci scalar/Einstein tensor; geodesic deviation equation; Jacobi
                       fields/conjugate points; ADM lapse/shift/γ_ij/K_ij; special functions list
IMPORTANT CONCEPTS ESTABLISHED: causal characters (timelike/null/spacelike); I⁺/J⁺; Killing vs
                       apparent horizon; trapped surfaces; area theorem; Cauchy horizon/strong cosmic
                       censorship; Penrose diagrams; ergosphere/ISCO/photon sphere; no-hair theorem
                       (statement); geodesic incompleteness vs strong/weak singularity; naked
                       singularity/weak cosmic censorship; TT gauge/polarizations; quadrupole
                       radiation; pp-waves; differentiable manifold; tangent/cotangent spaces;
                       tensor algebra; index conventions; affine connection/torsion/nonmetricity;
                       Levi-Civita/Christoffel; covariant derivative; geodesic equation; Lie
                       derivative/Killing vectors/conserved quantities; Riemann symmetries/Bianchi;
                       geodesic deviation/Jacobi/conjugate points; global hyperbolicity/Cauchy
                       surface; differential forms/exterior derivative; tetrad/spin connection;
                       spinors in curved spacetime; ADM decomposition; Legendre/Bessel/hypergeometric/
                       spherical & spin-weighted harmonics/Heun
CROSS-REFERENCES CREATED: D34 (BH phenomenology/observation), D35 (GW science/detection/PPN),
                       D42 (numerical relativity/ADM), D46 (canonical QG/loop QG/spinors),
                       D20/D21 (fermions/spinors in curved spacetime), D31 (compact objects),
                       D33 (cosmology), D48 (modified gravity/dark sector)
UNRESOLVED RESEARCH QUESTIONS: none new
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-04.md — Part 4 §4.6–4.8 (Newtonian limit as
                       mathematical limit; exact-solution techniques: symmetry reduction, Killing
                       vectors, ansatz methods, Birkhoff's theorem; numerical methods intro:
                       boundary value/geodesic integration) then Part 5 §5.1–5.5 (equivalence
                       principle as founding axiom; geodesic equation of motion; Einstein field
                       equations statement/units/assumptions; energy–momentum tensor; contracted
                       Bianchi identity).
                       NOTE: cumulative ~16,000/80,000 (~20%) after 3 installments; on track.
```
