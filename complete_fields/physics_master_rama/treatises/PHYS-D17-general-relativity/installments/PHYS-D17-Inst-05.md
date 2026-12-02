---
title: "PHYSICS DOMAIN 17 — GENERAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,020 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 through §5.5: manifolds, tensors, connections, curvature, geodesics, Killing vectors, field equations, energy–momentum tensor, Bianchi identity; variational calculus"
primary_subjects: "Junction conditions (Israel formalism), Palatini/tetrad/scalar-tensor/f(R) formulations, equation catalog, theoretical frameworks of GR"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Distribution theory (delta-function sources), hypersurface geometry, alternative variational principles"
experimental_requirements: None assumed
primary_sources: "Einstein 1907/1915/1916/1917; Hilbert 1915; Brans–Dicke 1961; Dirac action formalism"
secondary_sources: "MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Israel 1966"
known_limitations: "Installments 6–9 pending; Parts 6–15 incomplete; Part 5 now complete through §5.8; Part 6 opened through §6.5"
next_installment: "PHYS-D17-Inst-06.md (Part 6 §6.6–6.11; then Part 7 §7.1 onward)"
---
# PHYSICS DOMAIN 17 — GENERAL RELATIVITY

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,020 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 through §5.5: manifolds, tensors, connections, curvature, geodesics, Killing vectors, field equations, energy–momentum tensor, Bianchi identity; variational calculus
PRIMARY SUBJECTS:       Junction conditions (Israel formalism), Palatini/tetrad/scalar-tensor/f(R) formulations, equation catalog, theoretical frameworks of GR
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Distribution theory (delta-function sources), hypersurface geometry, alternative variational principles
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Einstein 1907/1915/1916/1917; Hilbert 1915; Brans–Dicke 1961; Dirac action formalism
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Stephani et al.; Poisson–Will; Will; Israel 1966
KNOWN LIMITATIONS:      Installments 6–9 pending; Parts 6–15 incomplete; Part 5 now complete through §5.8; Part 6 opened through §6.5
NEXT INSTALLMENT:       PHYS-D17-Inst-06.md (Part 6 §6.6–6.11; then Part 7 §7.1 onward)
```

**Installment:** 05 · **Parts covered:** Part 5 §5.6–5.8 (completion of Part 5); Part 6 §6.1–6.5 (opened) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7. Units: SI primary; geometric units $G = c = 1$ flagged where used.

---

# PART 5 (concluded) — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (continued)

*(§§5.6–5.8 close Part 5. We have now established the field equations, their sources, and their consistency identity. What remains is the theory's *interface discipline*: how solutions are glued across surfaces, how the same physics looks in other variational and field-theoretic dress, and the consolidated catalog of the laws themselves. Part 5 has now covered the full arc — founding axiom → equation of motion → field equations → matter sources → conservation identity → junction conditions → alternative formulations → equation catalog.)*

## 5.6 Junction conditions (Israel formalism)

The Einstein equations are second-order partial differential equations in the metric. That means the metric and its first derivatives should be continuous wherever the sources are smooth — but a discontinuity in the matter content (a surface layer of charge, a domain wall, the surface of a star idealized as sharp) can force a discontinuity in second derivatives, and hence in curvature. The **junction conditions** are the precise rules for matching two solutions of the field equations across a hypersurface [D17-B23, D17-B24, D17-B33].

### 5.6.1 The matching problem

Suppose spacetime is divided by a three-dimensional hypersurface $\Sigma$ into two regions $\mathcal{M}^+$ and $\mathcal{M}^-$, with metrics $g^+_{\mu\nu}$ and $g^-_{\mu\nu}$ solving the field equations on their respective sides, and with matter fields possibly discontinuous across $\Sigma$. We ask: under what conditions do these two spacetimes form a single, physically acceptable spacetime? The answer must (i) make the combined geometry a well-defined manifold, and (ii) account for any matter concentrated *on* $\Sigma$ itself.

The formal answer was given by Israel [D17-B33] building on earlier work of Taub and of Lichnerowicz; the modern statement is the **Israel junction conditions** (Level A; [D17-B23, D17-B24]).

### 5.6.2 Hypersurface geometry: first and second fundamental forms

Let $\Sigma$ be described implicitly by $\Phi(x^\mu) = 0$, with unit normal $n_\mu = \partial_\mu\Phi/|\partial\Phi|$ (spacelike normal for a timelike hypersurface, timelike normal for a spacelike one — the sign conventions differ and are a standard source of error). The intrinsic geometry of $\Sigma$ is carried by the **induced metric** (first fundamental form)

$$h_{ab} = g_{\mu\nu}\,e^\mu_a e^\nu_b,$$

where $e^\mu_a = \partial x^\mu/\partial y^a$ are the tangent vectors to $\Sigma$ in coordinates $y^a$ ($a = 1,2,3$). The extrinsic geometry — how $\Sigma$ is bent inside the ambient spacetime — is carried by the **extrinsic curvature** (second fundamental form)

$$K_{ab} = e^\mu_a e^\nu_b \nabla_\mu n_\nu = -h_{a}{}^c h_{b}{}^d \nabla_c n_d,$$

with a sign convention depending on the choice of normal orientation. The extrinsic curvature measures the rate at which the normal vector changes along the surface — equivalently, the normal derivative of the metric across $\Sigma$.

### 5.6.3 The jump conditions

Write $[X] \equiv X^+ - X^-$ for the discontinuity of any quantity across $\Sigma$. The junction conditions are:

1. **Continuity of the induced metric:** $[h_{ab}] = 0$. The intrinsic geometry of $\Sigma$ must be the same whether computed from the $+$ or $-$ side — otherwise the surface would have two different three-geometries, which is meaningless. In Gaussian normal coordinates this is automatic if the coordinates are chosen continuously.
2. **Jump in extrinsic curvature sourced by surface stress-energy:**

$$[K_{ab}] - h_{ab}[K] = -8\pi G\, S_{ab}$$

(in units $c = 1$; with $c$ restored, $8\pi G/c^4$ replaces $8\pi G$ and $S_{ab}$ carries units of energy per unit area). Here $S_{ab}$ is the **surface stress-energy tensor** of matter confined to $\Sigma$ — the distributional limit of $T_{\mu\nu}$ when a thin layer of matter is squeezed onto the hypersurface.

3. **No delta-function curvature:** equivalently, the field equations must not produce terms proportional to $\delta(\Phi)$ on either side unless exactly balanced by the surface $S_{ab}$ in condition 2. A metric that is continuous but whose normal derivative jumps *without* surface matter would violate the field equations — such a spacetime is not a solution.

The derivation proceeds by writing the Einstein tensor distributionally: the Riemann tensor contains a term proportional to $\delta(\Phi)$ built from $[K_{ab}]$, the Einstein tensor inherits it, and matching coefficients of $\delta(\Phi)$ on both sides of the field equations yields condition 2 (Level A; [D17-B23, D17-B24]).

The structure of the result is worth unpacking. The left side of the jump condition is a *geometric* quantity — a combination of extrinsic curvatures that measures how the two sides' embeddings of $\Sigma$ differ. The right side is a *matter* quantity — the surface stress-energy. The equation is therefore the precise distributional analogue of the bulk field equations: just as $G_{\mu\nu}$ in the bulk equals $8\pi G\,T_{\mu\nu}/c^4$ in the volume, the *jump* of the extrinsic curvature on the boundary equals $8\pi G\,S_{ab}/c^4$ on the surface. The factor structure differs (extrinsic rather than intrinsic curvature, because the delta-function lives in the normal derivative) but the logic is identical: geometry responds to matter, and the response is fixed by a tensor equation (Level A; [D17-B23]).

### 5.6.4 Surface stress-energy and its meaning

The surface tensor $S_{ab}$ decomposes under the $3+1$ split of $\Sigma$ into a surface energy density $\sigma_S$, surface pressures/stresses $\Pi_{ab}$, and surface currents. The decomposition parallels the volume decomposition of $T_{\mu\nu}$ but lives entirely on the three-dimensional surface: a static spherical shell has only $S_{\tau\tau} = \sigma_S c^2$ (rest-mass energy per unit area, times $c^2$) and isotropic surface pressure $S_{\theta\theta} = S_{\phi\phi} = \mathcal{P}$; a domain wall has tension equal and opposite to its energy density in the wall directions, a null-dust shell has only one nonzero component, and so on (Level A; [D17-B23, D17-B24]).

Two physical consequences deserve emphasis. First, **the thin-shell limit is a controlled idealization**: a star or planet whose thickness is negligible compared to the scales of interest can be modeled as a shell, with interior and exterior vacuum (or matter) solutions glued by the junction conditions — this is how the Oppenheimer–Snyder collapse model [D17-B20], the Einstein–Straus Swiss-cheese cosmology, and many cosmological domain-wall models are constructed. Second, **the conditions are two-way**: given interior and exterior metrics, the junction conditions *predict* the surface stress-energy required for consistency, which can be compared with the physical properties of the shell — a nontrivial consistency check on any thin-shell model (Level A; [D17-B23, D17-B33]).

### 5.6.5 Worked examples and standard applications

**Static spherical shell in Schwarzschild spacetime.** The canonical example: a spherical shell of radius $R$ and total mass $M$ separates a Minkowski interior ($g^-_{\mu\nu} = \eta_{\mu\nu}$) from a Schwarzschild exterior of the same mass,

$$ds_-^2 = -c^2dt^2 + dr^2 + r^2d\Omega^2, \qquad ds_+^2 = -\left(1-\frac{2GM}{c^2r}\right)c^2dt^2 + \left(1-\frac{2GM}{c^2r}\right)^{-1}dr^2 + r^2d\Omega^2.$$

The induced metrics agree on $\Sigma$ at $r = R$ provided the time coordinates are related by a constant rescaling (the gravitational redshift between interior and exterior clocks is precisely this matching factor). Computing $K_{ab}$ on both sides and applying the junction condition yields the surface stress-energy $S_{\tau\tau} = \sigma c^2$ with $\sigma = M/(4\pi R^2)$ — the shell's rest-mass energy per unit area — *plus* a surface pressure term $\mathcal{P}$ that enforces equilibrium against the shell's own gravity. In Newtonian language $\mathcal{P}$ is small; in GR it is essential — a pressureless shell would not be in equilibrium, it would collapse (Level A; [D17-B23, D17-B33]).

**Domain walls and cosmology.** A domain wall — a two-dimensional defect with $S_{ab}$ having equal and opposite energy density and tension in the wall's spatial directions — sources an extrinsic-curvature jump that produces the repulsive gravitational effect responsible for domain-wall-driven inflationary scenarios (→ D33). The junction conditions are the rigorous version of the statement "the wall curves space on both sides."

**Collapsing shells and black-hole formation.** The Oppenheimer–Snyder model [D17-B20] is, at heart, a junction-condition problem: a uniform-density star is matched at each instant to a time-dependent exterior (which, by Birkhoff's theorem §4.7.3, is Schwarzschild). The junction conditions applied to the *time-dependent* matching reproduce the collapse dynamics and show that the exterior remains Schwarzschild throughout — the formal justification of Birkhoff's theorem's physical content (Level A; [D17-B23]).

**Brane-world junctions.** In braneworld scenarios (a 3-brane embedded in a higher-dimensional bulk → D47), the Israel conditions generalize to relate the brane's stress-energy to the jump in the bulk extrinsic curvature — the same mathematics with one extra dimension. Flagged as a D47 boundary, not developed here.

### 5.6.6 Caveats

- The formalism assumes $\Sigma$ is non-null (timelike or spacelike). Null junction conditions exist (Barrabès–Israel) but require a different decomposition — flagged as an advanced topic → Part 10.
- The conditions guarantee that the *equations* are satisfied distributionally; they do not guarantee the resulting spacetime is physically reasonable (energy conditions on $S_{ab}$ must be checked separately).
- For timelike shells there is a well-known subtlety: the sign of the pressure term in the junction condition can be counterintuitive — a positive surface tension *reduces* the effective gravitational mass contribution in some conventions; the sign conventions of $[K_{ab}]$ must be stated explicitly in any calculation (Level A; [D17-B24]).

**Worked example 5.6 — Surface stress-energy of a thin shell: dimensional check.**

**Given:** a spherical thin shell of surface mass density $\sigma = 10^4$ kg m⁻² (roughly a 1 cm layer of iron-density material) at areal radius $R$.

**Required:** the units and order of magnitude of the surface stress-energy component $S_{\tau\tau}$ and of the extrinsic-curvature jump it sources.

**Units:** $S_{ab}$ is defined by the junction condition $[K_{ab}] - h_{ab}[K] = -(8\pi G/c^4)S_{ab}$. $K_{ab}$ has units of inverse length (it is a derivative of the normal along the surface); hence $[K]$ has units m⁻¹. Therefore

$$[S_{ab}] = \frac{c^4}{G}\,[K] \quad\Rightarrow\quad \left[\frac{c^4}{G}\right] = \frac{\text{m}^4\text{s}^{-4}}{\text{m}^3\text{kg}^{-1}\text{s}^{-2}} = \frac{\text{kg}}{\text{m}\,\text{s}^2} = \text{J m}^{-2}.$$

So $S_{ab}$ has units of **energy per unit area** (J m⁻²), and $S_{\tau\tau} = \sigma c^2$ for a nonrelativistic shell: with $\sigma = 10^4$ kg m⁻², $S_{\tau\tau} = 10^4 \times (3.00\times10^8)^2 = 9.0\times10^{20}$ J m⁻². (Level A; [D17-B23, D17-B24].)

**Interpretation:** the shell's surface stress-energy is enormous in SI terms but the factor $G/c^4 = 8.26\times10^{-45}$ m J⁻¹ makes the *geometric* response tiny: $8\pi G\,S_{\tau\tau}/c^4 \approx 1.9\times10^{-22}$ m⁻¹ — a curvature scale of order $10^{22}$ m, utterly negligible locally. Yet integrated over a compact shell it produces the Schwarzschild mass $M = 4\pi R^2\sigma$ — for $R = 10^6$ m (a thousand-kilometer shell) this gives $M \approx 1.3\times10^{17}$ kg, and the exterior is Schwarzschild to the extent the shell is thin (Level A; [D17-B22, D17-B23]).

## 5.7 Alternative formulations at survey level

The Einstein field equations admit several mathematically distinct but physically related formulations. None changes the classical physics — they are the same theory in different variables — but each illuminates a different aspect and each has become the starting point of a distinct research program (tests and phenomenology of the modifications → D35/D48; full canonical treatments → D46) (Level A; [D17-B22, D17-B24]).

### 5.7.1 The Palatini formulation

In the standard (metric) formulation, the Einstein–Hilbert action is varied with respect to the metric $g_{\mu\nu}$ alone, with the connection taken to be the Levi-Civita connection $\{\cdot\}$. In the **Palatini formulation** [D17-B25], the metric and the connection $\Gamma^\lambda{}_{\mu\nu}$ are varied *independently*:

$$S[g, \Gamma] = \frac{c^3}{16\pi G}\int R(\Gamma, g)\sqrt{-g}\,d^4x + S_{\text{m}}[g, \psi],$$

where $R(\Gamma,g) = g^{\mu\nu}R_{\mu\nu}(\Gamma)$ and $R_{\mu\nu}(\Gamma)$ is built from $\Gamma$ alone, not assumed to be Levi-Civita. Varying with respect to $\Gamma$ gives an algebraic equation whose solution — for matter actions that do not couple to the connection — is precisely the Levi-Civita connection of $g_{\mu\nu}$; substituting back reduces the Palatini action to the Einstein–Hilbert action, and varying with respect to $g$ then gives the Einstein equations. The Palatini route therefore *derives* metric compatibility rather than assuming it — a satisfying consistency check and the natural starting point for **Palatini $f(R)$ gravity**, where the equivalence fails because $f(R)$'s connection equation no longer forces Levi-Civita compatibility (Level A; [D17-B24, D17-B25]).

### 5.7.2 The tetrad/Cartan formulation

The tetrad (vierbein) formulation — already introduced geometrically in §4.4.2 — rewrites GR as a gauge theory of the Lorentz group: at each point one introduces an orthonormal frame $e^a{}_\mu$ with $g_{\mu\nu} = e^a{}_\mu e^b{}_\nu \eta_{ab}$, and the gravitational field is carried by the spin connection $\omega^{ab}{}_\mu$ rather than by $g_{\mu\nu}$ directly. The field equations become Cartan's structure equations; spinors couple naturally to $\omega$ (§4.4.3). This formulation is not a different theory — it is the same GR written in variables adapted to fermions and to the gauge-theoretic reading of gravity — but it is the *only* formulation in which spin-$1/2$ matter couples consistently without additional structure, which is why it is the standard language of supergravity and of the gauge-theoretic approach to quantum gravity (→ D21, D46) (Level A; [D17-B22, D17-B24, D17-B41]).

### 5.7.3 Scalar-tensor theories: Brans–Dicke and generalizations

The simplest nontrivial modification of GR replaces the constant $G$ by a spacetime-dependent scalar field $\phi$ that couples to curvature. The **Brans–Dicke action** is

$$S = \int d^4x\,\sqrt{-g}\left[\phi\,R - \frac{\omega}{\phi}(\nabla\phi)^2 + \mathcal{L}_m\right],$$

with $\phi$ playing the role of $1/G$ (dimensionally $\phi \sim G^{-1}$ up to conventions) and $\omega$ a dimensionless coupling constant. In the limit $\omega \to \infty$ the scalar is frozen and the theory reduces to GR with $G = 1/\phi$; Solar-System tests constrain $\omega \gtrsim 4\times10^4$ (Level A; [D17-B37]). The field equations acquire a scalar-field equation of motion alongside the metric equations: the trace of the metric equation yields a wave equation for $\phi$ sourced by the trace of $T_{\mu\nu}$, so the local value of $G$ can vary where matter density varies — in the Solar System, where $\omega$ is huge, the variation is suppressed below detection (Level A; [D17-B36]).

Brans–Dicke theory is historically important twice over: it was the first serious rival to GR (contemporary with Nordström's scalar theory, §2.3.4), and it is the prototype of the **scalar-tensor class**. Every metric $f(R)$ theory is conformally equivalent to a scalar-tensor theory (the conformal factor is the scalar), and inflationary models universally use scalar fields non-minimally coupled to curvature (→ D33). Two frames must be distinguished: the **Jordan frame**, where matter couples minimally to $g_{\mu\nu}$ and $G$ varies; and the **Einstein frame**, obtained by a conformal rescaling $\tilde{g}_{\mu\nu} = \phi\,g_{\mu\nu}$, where the gravitational sector looks like GR plus a scalar field but matter couples non-minimally. The frames are mathematically equivalent but physically distinct readings — which frame is "physical" is a genuine interpretive question flagged for Part 12 (Level C; [D17-B24]).

### 5.7.4 $f(R)$ and higher-curvature modifications

A second class replaces the Einstein–Hilbert Lagrangian density $R$ by a function $f(R)$:

$$S = \frac{c^3}{16\pi G}\int f(R)\sqrt{-g}\,d^4x + S_m.$$

For $f(R) = R$ this is GR; for $f(R) = R - 2\Lambda$ it is GR with cosmological constant. General $f(R)$ introduces a propagating scalar degree of freedom (the "scalaron") and generically suffers from the **Ostrogradsky instability** — higher-derivative theories carry negative-energy ghosts unless their structure is carefully constrained — which severely restricts the viable models (Level C; [D17-B24]). The observational program of testing $f(R)$ and scalar-tensor theories against Solar-System and cosmological data is the domain of D35/D48; here we note only that the mathematical machinery — conformal transformations, the equivalent scalar-tensor form, junction conditions for distributional curvature — is the same toolkit developed in §§5.6–5.7 (Level A; [D17-B36]).

### 5.7.5 Unimodular gravity and the status of Λ

A related and instructive case is **unimodular gravity**: restrict the metric variation to traceless variations $\delta g_{\mu\nu}$ with $g^{\mu\nu}\delta g_{\mu\nu} = 0$ (equivalently, fix $\det g = -1$ by a restricted diffeomorphism group). The field equations become $G_{\mu\nu} - \frac{1}{4}Rg_{\mu\nu} = \frac{8\pi G}{c^4}(T_{\mu\nu} - \frac{1}{4}Tg_{\mu\nu})$; taking the trace and using the Bianchi identity shows that the trace part of $G_{\mu\nu}$ is an *integration constant* that reappears as an effective $\Lambda$. Unimodular gravity is therefore the cleanest mathematical realization of the "Λ as integration constant" reading flagged since §5.3.4: in this formulation $\Lambda$ is literally a constant of integration, not a coupling parameter, and it is immune to radiative corrections in a way the standard $\Lambda$ term is not (Level A-math; the physical significance of this immunity — whether it resolves or merely relocates the cosmological-constant problem — is Level D; [D17-B22, D17-B27]).

### 5.7.6 Boundary flags

A survey-level boundary map, to be honored in Parts 9–12: alternative formulations **of** GR (Palatini, tetrad, unimodular) are this treatise's business; **modifications of** GR (Brans–Dicke parameter space, $f(R)$ models, massive gravity, MOND) are tested against data under D35/D48 and cited here only at the level needed to define the landscape. The status of $\Lambda$ in all these formulations carries a standing flag from earlier installments: **as a mathematical object** $\Lambda$ is unambiguously an integration constant of the field equations (Level A-math; [D17-B22, D17-B27]); **as a physical field** its identification with vacuum energy, and the associated cosmological-constant problem, is an open physics question (Level D; → Part 12).

## 5.8 Equation catalog

The following table consolidates every fundamental equation of Part 5 with its symbols, units, and domain of validity. It is the quick-reference layer over §§5.1–5.7; full derivations and discussions remain in the cited sections.

| # | Equation | Content | Units (SI) | Domain / caveats | Section |
|---|----------|---------|-----------|------------------|---------|
| E1 | $ds^2 = g_{\mu\nu}dx^\mu dx^\nu$ | Spacetime interval | m² | Lorentzian signature $(+,-,-,-)$ or $(-,+,+,+)$ by convention | §3.1, §4.1 |
| E2 | $\ddot{x}^\mu + \Gamma^\mu{}_{\nu\rho}\dot{x}^\nu\dot{x}^\rho = 0$ | Geodesic equation (affine param.) | — | Timelike ($d\tau$) or null ($\lambda$) | §5.2 |
| E3 | $\nabla_\mu G^{\mu\nu} = 0$ | Contracted Bianchi identity | — | Identity for *any* metric | §5.5 |
| E4 | $\nabla_\mu T^{\mu\nu} = 0$ | Local conservation | — | Theorem of E4+E3; no global energy | §5.4.4 |
| E5 | $G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}$ | Einstein field equations | $[G_{\mu\nu}] = \text{m}^{-2}$ | Classical, $\Lambda$ = integration constant or effective $T_{\mu\nu}$ | §5.3 |
| E6 | $T_{\mu\nu} = (\rho + p/c^2)u_\mu u_\nu + p\,g_{\mu\nu}$ | Perfect fluid (SI form) | J m⁻³ | Idealization; dissipative corrections → higher order | §5.4.1 |
| E7 | $R_{\mu\nu} = 0$ | Vacuum field equations | m⁻² | $T_{\mu\nu}=0$, $\Lambda=0$ | §5.3.4 |
| E8 | $\nabla^2\Phi = 4\pi G\rho$ | Newtonian limit | s⁻² | $\Phi/c^2 \ll 1$, slow motion | §4.6 |
| E9 | $[K_{ab}] - h_{ab}[K] = -\frac{8\pi G}{c^4}S_{ab}$ | Israel junction conditions | m⁻¹ = (m J⁻¹)·(J m⁻²) | Non-null hypersurface; $S_{ab}$ in J m⁻² | §5.6 |
| E10 | $S = \frac{c^3}{16\pi G}\int (R - 2\Lambda)\sqrt{-g}\,d^4x + S_m$ | Einstein–Hilbert action | J | $c^3/16\pi G$ fixes units; boundary terms assumed | §5.3.3 |
| E11 | $S = \int \sqrt{-g}[\phi R - \frac{\omega}{\phi}(\nabla\phi)^2]d^4x + S_m$ | Brans–Dicke | J | $\omega \to \infty$ recovers GR | §5.7.3 |

**Units check on E5 (worked example 5.8).** $G_{\mu\nu}$ has dimensions of inverse length squared (curvature). On the right, $G/c^4$ has units $(\text{m}^3\text{kg}^{-1}\text{s}^{-2})/(\text{m}^4\text{s}^{-4}) = \text{s}^2/(\text{kg}\cdot\text{m})$, and $T_{\mu\nu}$ has units of energy density J m⁻³ = kg m⁻¹ s⁻². The product is $\text{s}^2/(\text{kg}\cdot\text{m}) \times \text{kg}\,\text{m}^{-1}\text{s}^{-2} = \text{m}^{-2}$. ✓ Dimensionally consistent (Level A; [D17-B23]).

**Magnitude check:** for ordinary matter $\rho = 10^3$ kg m⁻³ (water), $T_{00} = \rho c^2 \approx 9.0\times10^{19}$ J m⁻³, giving $8\pi G T_{00}/c^4 \approx 1.7\times10^{-26}$ m⁻² — a curvature radius of order $10^{13}$ m for terrestrial densities. Gravity is an *enormously* weak interaction per unit mass-energy: it takes $\sim 10^{30}$ kg (a solar mass compressed to stellar densities, or a planetary mass at astronomical distances) to produce order-unity curvature. This is the quantitative reason GR effects are tiny in the lab and large only for compact astrophysical objects (Level A; [D17-B43]).

**Reading the catalog.** Three features of the table deserve comment. First, the equations are not independent postulates but a hierarchy: E1 (geometry) + E2 (kinematics) + E5 (dynamics) are the core; E3–E4 are theorems *of* E5; E6–E7 are specializations; E8–E9 are limits and interface conditions; E10–E11 are reformulations. Second, the units column is not decoration: the $c^4/G$ factor in E5 is why gravitational effects are so weak, and the $c^4/G$ factor in E9 is why thin shells are such clean idealizations — the same smallness that makes GR hard to test also makes its distributional limits well-behaved. Third, every row carries a domain caveat: none of these equations is "the" law of gravity in isolation; each is a statement *within* a specified approximation, source model, or geometric setting. Treating E5 as universally valid without its classicality caveat is the most common category error in popular presentations (Level A; [D17-B22, D17-B24]).

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (opened)

Part 6 asks a different question from Parts 3–5: not *what are the equations* but *what are the frameworks* — the logically distinct theoretical structures within which gravitational physics is done, how they relate to each other as limits and generalizations, and which observational domain each governs. We open with the three nested frameworks (Newtonian, special-relativistic, general-relativistic), then examine how Einstein himself reached the field equations, and how gravity looks as a field theory on flat spacetime.

## 6.1 Framework A: Newtonian gravity (the recovered limit)

Newtonian gravity — owned in full by D01, summarized here for the comparison — is a **force theory on absolute space and absolute time**: space is a fixed Euclidean arena $\mathbb{E}^3$, time is a universal parameter $t$, and gravity is an instantaneous inverse-square force

$$\mathbf{F} = -\frac{GMm}{r^2}\hat{\mathbf{r}}, \qquad \nabla^2\Phi = 4\pi G\rho,$$

with $\Phi$ the gravitational potential (Level A; [D17-B22]). Its structural features, stated for contrast with GR:

- **Absolute structures:** space and time exist independently of matter; there is no feedback from matter to geometry.
- **Instantaneous action:** the potential responds to the source distribution at each instant — formally infinite propagation speed, though in practice the error is negligible for slow systems.
- **Galilean invariance:** the laws are invariant under Galilean transformations; there is no invariant speed.
- **Linear superposition:** potentials add; the theory is linear in $\Phi$ for fixed sources (though the two-body problem is nonlinear in the masses).

Newtonian gravity is not wrong — it is the $\epsilon \to 0$ limit of GR (§4.6.5) — but it is *incomplete* in three precise ways that GR repairs: no finite propagation speed (no gravitational radiation), no coupling of gravity to light (no bending, no Shapiro delay), and no frame-dependent effects (no perihelion precession beyond Newtonian perturbations, no gravitomagnetism). Every one of these deficits is now measured (Level A; [D17-B37, D17-B43]).

The framework's deepest structural assumption is worth stating because GR overturns it: Newtonian gravity treats space and time as a fixed container *independent of* the matter inside. In GR the container itself is a dynamical field — the Newtonian potential $\Phi$ is revealed to be (a limit of) the time-time component of a tensor field that also curves space. Newtonian gravity is therefore not a rival theory but the *linearized shadow* of GR: keep only $g_{00}$, keep only $\Phi/c^2 \ll 1$, and GR collapses to Poisson + Newton's second law (§4.6). The residual physics GR adds — light deflection, perihelion precession, frame dragging, gravitational waves — are all the *tensorial* completions of what Newtonian gravity approximated (Level A; [D17-B22, D17-B24]).

## 6.2 Framework B: Special relativity (the flat limit)

Special relativity — owned by D16 — is the framework of **flat Lorentzian spacetime**: the metric is the constant Minkowski metric $\eta_{\mu\nu}$, spacetime is a single affine space $\mathbb{R}^{1,3}$, and the symmetry group is the Poincaré group (Lorentz transformations + translations). Gravity is absent; there is no spacetime curvature. Its structural features:

- **Finite invariant speed:** $c$ is the same in all inertial frames; simultaneity is relative; time dilation and length contraction are kinematic.
- **Energy–momentum unification:** mass and energy are aspects of a single four-vector $p^\mu$; $E = mc^2$ in the rest frame.
- **Field equations on flat space:** Maxwell's equations (and, formally, any linear field theory) live naturally here — the template GR ultimately generalizes.
- **No gravity:** free particles move in straight lines (Minkowski geodesics = straight lines); there is no equivalence principle because there is no gravitational field to be equivalent to acceleration.

SR is recovered from GR in two distinct senses: (i) as the *tangent-space* theory — at every point of a curved spacetime, in a sufficiently small neighborhood, physics is SR (§3.2.2, the local Lorentz invariance of EEP); and (ii) as the *global* theory of an exactly flat solution ($R_{\mu\nu} = 0$ with $T_{\mu\nu} = 0$ everywhere admits Minkowski space, and linearized gravity is a field theory *on* Minkowski space, §6.5) (Level A; [D17-B23]).

The conceptual importance of SR for GR is disproportionate to its role as a "limit": SR supplies the *local* symmetry that the equivalence principle requires, and it supplies the template for how a relativistic field theory is written — Lagrangian density, stress-energy tensor, gauge invariance. GR is, in a precise sense, "SR made local": the Lorentz group is promoted to a local (spacetime-dependent) symmetry, and the connection that implements local Lorentz invariance is the gravitational field. This is the deepest structural reading of the theory and the reason GR is the template for all subsequent gauge theories of fundamental interactions (Level A; [D17-B22, D17-B23]).

## 6.3 Framework C: General relativity proper

GR is the framework in which **spacetime geometry is dynamical**: the metric $g_{\mu\nu}$ is a field on a four-dimensional manifold, determined by the matter content through the Einstein equations, and matter moves on the geodesics of that geometry. Its postulates, in their cleanest modern form (Level A; [D17-B22, D17-B23]):

1. **Spacetime is a Lorentzian manifold** $(\mathcal{M}, g)$ — a smooth four-manifold with a metric of signature $(+,-,-,-)$ (or the opposite, by convention).
2. **The equivalence principle holds** — locally, physics is SR; freely falling frames are local inertial frames; this forces the connection to be metric-compatible and torsion-free (the Levi-Civita connection) and forces free particles onto geodesics.
3. **The field equations** $G_{\mu\nu} + \Lambda g_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ determine $g_{\mu\nu}$ from $T_{\mu\nu}$.
4. **General covariance** — the laws take the same tensorial form in all coordinate systems; coordinates are labels, not physics.

The interpretive content is what distinguishes GR from a mere field theory: gravity is not a force added to spacetime but the *manifestation of spacetime curvature*. The three frameworks form a strict hierarchy of generality:

### 6.3.1 What "dynamical geometry" means operationally

The claim "spacetime is dynamical" has a precise operational content: the metric $g_{\mu\nu}$ is not a fixed background but a solution of field equations sourced by $T_{\mu\nu}$. Remove the matter and the geometry changes; add matter and it changes differently. There is no absolute standard of length or time against which the geometry could be measured — only the geometry itself, which is why operational definitions of distance and duration in GR are *intrinsic* (proper time along a worldline, proper distance along a spacelike path) rather than coordinate-based (§3.1.4). The Newtonian absolute structures — rigid rods, universal clocks — survive only as approximations valid when $\Phi/c^2 \ll 1$.

### 6.3.2 The role of $\Lambda$ in the framework

Within framework C, $\Lambda$ sits at a peculiar position: it is simultaneously (a) a term in the geometric side of the field equations, (b) an integration constant of the vacuum equations, and (c) physically indistinguishable from a perfect fluid with $p = -\rho$ (§5.4.1). The interpretive question — is $\Lambda$ geometry, vacuum energy, or a free parameter fixed by observation — is not settled by the classical theory and carries the standing flag **Level A-math / Level D-physics**: the mathematics is unambiguous (the constant exists and is observable through its effect on expansion), the physics of *why* it has its observed value is open (§5.7.5, Part 12) (Level A-math; [D17-B22, D17-B27]).

| Feature | Newtonian | Special Relativistic | General Relativistic |
|---|---|---|---|
| Spacetime | Absolute $\mathbb{E}^3 \times \mathbb{R}$ | Flat $\mathbb{R}^{1,3}$ | Curved Lorentzian manifold |
| Metric | Euclidean + universal $t$ | Constant $\eta_{\mu\nu}$ | Dynamical $g_{\mu\nu}(x)$ |
| Symmetry group | Galilean | Poincaré | Diffeomorphism group |
| Gravity | Instantaneous force | Absent | Curvature of spacetime |
| Light | Unaffected by gravity | Straight lines at $c$ | Null geodesics, deflected |
| Conservation | Global energy/momentum | Global 4-momentum | Local $\nabla_\mu T^{\mu\nu}=0$ only |
| Radiation | None | EM only | EM + gravitational waves |
| Domain of validity | $\Phi/c^2 \ll 1$, $v \ll c$ | Flat spacetime, any $v < c$ | All classical regimes |

(Level A; [D17-B22, D17-B23, D17-B24].)

### 6.3.3 How to use the hierarchy

The nested structure is not merely historical — it is a *computational* hierarchy. Every GR calculation begins by identifying which framework governs the regime of interest and then systematically correcting upward: Newtonian dynamics for the orbit, post-Newtonian corrections for Mercury-class precision, full GR for compact objects. The post-Newtonian expansion (§6.7, → D35) is precisely the systematic interpolation between frameworks A and C, order by order in $v/c$ and $\Phi/c^2$. Conversely, every Newtonian or SR result used inside GR must be checked against the hierarchy's edge cases: Newtonian energy conservation fails globally in GR (§5.4.4), SR's global inertial frames fail in curved spacetime, and both fail outright where $\Phi/c^2 \sim 1$. The frameworks are thus best understood not as separate theories but as *regimes of one theory* — GR — each with a controlled domain of validity and a systematic expansion connecting it to its neighbors (Level A; [D17-B22, D17-B36]).

## 6.4 The equivalence-principle heuristic route vs the field-equation route

Historically and conceptually, GR can be reached by two distinct routes, and Einstein himself traveled both (Level A; [D17-B22, D17-B54]).

**The heuristic route** starts from the equivalence principle: if gravity is locally indistinguishable from acceleration, then gravitational effects must be describable by the *geometry* of spacetime — the metric must encode gravity, and free particles must follow its geodesics. This route fixes the *kinematics* (what spacetime is, how matter moves) but does not by itself fix the *dynamics* (how matter determines geometry). Einstein's "Entwurf" theory of 1913 [D17-B04] was precisely this incomplete stage: a metric theory with a wrong field equation, built on the equivalence principle plus a scalar-curvature guess that failed the Mercury test.

**The field-equation route** adds the dynamical postulate: the curvature of spacetime is sourced by the energy–momentum tensor through $G_{\mu\nu} \propto T_{\mu\nu}$ — a generalization of Poisson's equation $\nabla^2\Phi = 4\pi G\rho$ to a tensorial, generally covariant setting. The November 1915 breakthrough [D17-B02, D17-B03] was finding the correct tensorial generalization — essentially the Einstein tensor, whose divergence-free property (§5.5) guarantees consistency with matter conservation.

The two routes are complementary, not competing: the equivalence principle explains *why* the theory must be geometric; the field equations specify *which* geometry. Modern formulations sometimes reverse the emphasis — starting from the action principle (the field-equation route) and deriving the equivalence principle as a consequence of the theory's local Lorentz invariance — but the logical content is the same (Level A; [D17-B22]).

A third, quieter route deserves mention because it shaped the theory's mathematical culture: the **geometric/axiomatic route**, associated with Hilbert's November 1915 submission [D17-B09] and with the tradition from Weyl's *Raum, Zeit, Materie* [D17-B10] onward. Here GR is presented as a piece of mathematics first — a generally covariant field theory on a Lorentzian manifold — and the physics is read off afterward. This route produced the structural theorems (Birkhoff, the singularity theorems, the no-hair theorem) that the heuristic route could not have guessed, and it is the route followed by most modern textbooks. The three routes converge on the same theory; they differ in which features they make most visible (Level A; [D17-B22, D17-B51]).

**Worked example 6.1 — Comparing frameworks on a concrete problem.**

**Given:** a photon grazing the Sun's limb ($R_\odot = 6.96\times10^8$ m, $M_\odot = 1.989\times10^{30}$ kg).

**Newtonian prediction:** if light were a particle of speed $c$, Newtonian mechanics would predict a deflection $\Delta\theta_N = 2GM_\odot/(c^2 R_\odot) = 2(6.674\times10^{-11})(1.989\times10^{30})/[(3.00\times10^8)^2(6.96\times10^8)] = 4.25\times10^{-6}$ rad — but this is a *particle* calculation; Newtonian gravity has no consistent description of light at all, since light has no mass and the theory's force law $F = GMm/r^2$ is undefined for $m = 0$ (Level A; [D17-B22]).

**GR prediction:** solving the null geodesic equation in Schwarzschild geometry (§7.2) gives $\Delta\theta_{GR} = 4GM_\odot/(c^2 R_\odot) = 8.49\times10^{-6}$ rad $= 1.75''$ — exactly twice the naive Newtonian value, because GR bends *both* space and time (the $g_{rr}$ and $g_{00}$ components each contribute half the deflection).

**Unit check:** $GM/(c^2 R)$ is dimensionless (the standard weak-field parameter), so the result is an angle in radians — correct.

**Observation:** Eddington's 1919 eclipse measured $1.61'' \pm 0.40''$, consistent with GR at the ~10% level; modern VLBI measures the solar deflection to parts in $10^5$ (Level A; [D17-B11, D17-B37]). The factor of two — space curvature plus time curvature — is the cleanest single demonstration that GR is not "Newtonian gravity plus corrections" but a genuinely different geometric theory (Level A; [D17-B23]).

## 6.5 Linearized framework: gravity as a field on Minkowski space

A fourth framework sits inside GR but is conceptually distinct: **linearized gravity** treats $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ as a small perturbation propagating on a fixed Minkowski background (§4.6). In this framework:

- Gravity is a **massless spin-2 field** $h_{\mu\nu}$ on flat spacetime — the classical precursor of the graviton (quantum treatment → D20/D21);
- The field equations become a linear wave equation $\Box \bar{h}_{\mu\nu} = -(16\pi G/c^4)T_{\mu\nu}$ in harmonic gauge, with $\bar{h}_{\mu\nu} = h_{\mu\nu} - \frac{1}{2}\eta_{\mu\nu}h$ the trace-reversed perturbation;
- Gravitational radiation appears naturally as the radiative sector — the two transverse-traceless polarizations;
- The framework is **not self-consistent beyond linear order** — $h$ gravitates, so the nonlinear terms of §4.6 are essential for any strong-field problem; linearized gravity is a controlled approximation, not a separate theory.

### 6.5.1 The trace-reversed wave equation

In the **harmonic (de Donder) gauge** $\partial_\mu \bar{h}^{\mu\nu} = 0$, the linearized Einstein equations reduce to the manifestly hyperbolic system

$$\Box\,\bar{h}_{\mu\nu} = -\frac{16\pi G}{c^4}T_{\mu\nu},$$

where $\Box = -\frac{1}{c^2}\partial_t^2 + \nabla^2$ is the flat-space d'Alembertian and $\bar{h}_{\mu\nu} = h_{\mu\nu} - \frac{1}{2}\eta_{\mu\nu}h$ with $h = \eta^{\mu\nu}h_{\mu\nu}$. This is exactly the wave equation of electromagnetism with a spin-2 source — gravity propagates at $c$ in this framework, a prediction that was historically contested (Einstein himself doubted gravitational waves for years) but is now confirmed to extraordinary precision by binary-pulsar orbital decay and direct detection (Level A; [D17-B17, D17-B18, D17-B48]).

### 6.5.2 Gauge structure and the two polarizations

The linearized theory retains a residual gauge freedom: infinitesimal transformations $h_{\mu\nu} \to h_{\mu\nu} - \partial_\mu\xi_\nu - \partial_\nu\xi_\mu$ preserving the harmonic gauge. In the **transverse-traceless (TT) gauge** appropriate for radiation, $h_{\mu\nu}$ has only two independent components — the $+$ and $\times$ polarizations — propagating at $c$. This is the linearized shadow of the full theory's statement that gravitational waves have two physical degrees of freedom (§4.8.2); the nonlinear theory adds self-interaction but not new polarizations in four dimensions (Level A; [D17-B23, D17-B24]).

### 6.5.3 The quadrupole formula and its domain

The framework's crown result is the **quadrupole formula**: for a slowly moving, weakly gravitating source, the radiated power is

$$P = \frac{G}{5c^5}\left\langle \dddot{Q}_{ij}\dddot{Q}_{ij} \right\rangle,$$

where $Q_{ij} = \int \rho\,(x_i x_j - \frac{1}{3}\delta_{ij}r^2)d^3x$ is the mass quadrupole moment and overdots are time derivatives. The formula makes precise why gravitational radiation is so weak: it is proportional to $G/c^5 \approx 10^{-52}$ in SI units, suppressed by *five* powers of $c$ relative to electromagnetism — a binary pulsar radiates ~$10^{24}$ W yet its orbital decay is measured over *years* (Level A; [D17-B17, D17-B48]). The quadrupole formula is derived at linearized level; its nonlinear completion (tails, memory, higher multipoles) belongs to D35.

### 6.5.4 Where the framework breaks

Linearized gravity fails wherever $h_{\mu\nu} \sim 1$: near compact objects, in cosmology, in the strong-field merger regime. It also fails to capture the theory's deepest structural feature — that the "background" Minkowski metric is itself a solution that can be deformed; there is no absolute split between "background" and "perturbation" in full GR. The framework is thus an *instrument*, not an ontology: it is how we compute radiation, post-Newtonian corrections, and quantum-gravitational perturbation theory, but it is not a candidate fundamental theory (Level A; [D17-B22, D17-B24]).

This is the framework in which the quadrupole formula for gravitational-wave emission is derived (§7.6), the framework of post-Newtonian expansions (§6.7), and the framework that makes contact with quantum field theory — the graviton is the quantum of $h_{\mu\nu}$ (Level A; [D17-B23, D17-B24]). Its limitations are sharp: it cannot describe black holes, cosmology, or any $\Phi/c^2 \sim 1$ regime; for those, the full nonlinear theory of §6.3 is required.

---

## FIGURE DESCRIPTION 5 — The three frameworks as nested approximations

**Figure 6.1 (nested-limit diagram).** Three concentric ovals (or a Venn-like nesting) labeled from innermost to outermost: **Newtonian gravity** (smallest region, labeled "$v \ll c$, $\Phi/c^2 \ll 1$, static fields"), **Special relativity** (middle region, labeled "flat spacetime, any $v < c$"), **General relativity** (largest region, labeled "curved Lorentzian manifold, all classical regimes"). Arrows: Newtonian ⊂ GR (labeled "weak-field slow-motion limit §4.6"); SR ⊂ GR (labeled "zero-curvature limit and tangent-space limit §6.2"); a dashed arrow from Newtonian to SR labeled "SR adds finite $c$, loses absolute time; GR adds curvature". A side box lists what each framework *cannot* do: Newtonian — no light bending, no radiation, no perihelion precession; SR — no gravity at all; GR — breaks down at $\Phi/c^2 \sim 1$ singularities and requires quantum completion (→ D46). Caption: "The frameworks are not rivals but successive generalizations: each contains the previous as a controlled limit, and each repairs specific failures of its predecessor." Evidence level: schematic; not to scale.

---

## Boundary note and hand-off

Part 5 is now complete: §5.6 junction conditions (Israel formalism — matching conditions, surface stress-energy, worked thin-shell example), §5.7 alternative formulations (Palatini, tetrad/Cartan, Brans–Dicke scalar-tensor, $f(R)$, unimodular gravity — each flagged with domain ownership and the standing Λ flag **Level A-math / Level D-physics**), and §5.8 the consolidated equation catalog E1–E11 with units checks and magnitude estimates. Part 6 is opened through §6.5: we have mapped the three nested frameworks (Newtonian, SR, GR), distinguished the heuristic, field-equation, and geometric/axiomatic routes to GR, worked a concrete three-framework comparison (solar-limb light deflection), and introduced linearized gravity as the spin-2 field framework with its wave equation, TT gauge, and quadrupole formula.

Remaining in Part 6 (§6.6–6.11): exact-solution framework (isometry groups, Petrov types), post-Newtonian framework (survey, → D35), cosmological framework (→ D33), alternative/modified-gravity survey (→ D35/D48), the frameworks comparison table, and the quantum-gravity context. Then Part 7 (physical phenomena) opens with Mercury's perihelion precession.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          Part 5 COMPLETE; Part 6 open through §6.5
CURRENT CHAPTER:       Parts 5–6
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 (§§1.1–1.7); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.13);
                       Part 4 (§§4.1–4.8); Part 5 COMPLETE (§§5.1–5.8: EP → geodesics → field eqs →
                       T_μν → Bianchi → junction conditions → alternative formulations → catalog)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §6.6–6.11; Parts 7–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,020 this installment; cumulative ~29,841 of 80,000 target (~37%)
SOURCES CONSULTED:     Hawking–Ellis 1973; Wald 1984; Carroll 2004; MTW 1973; Landau–Lifshitz 1975;
                       Straumann 2013; Stephani et al. 2003; Poisson–Will 2014; Will 2018;
                       Israel 1966 (junction conditions, via textbooks); Brans–Dicke 1961;
                       Baez–Muniain 1994 (tetrad/spinor); Einstein 1907/1913-15/1915/1916/1917;
                       Corry–Renn–Stachel 1997; Norton 1993 (historical route analysis)
EQUATIONS DOCUMENTED:  Israel junction conditions [h_ab]=0 and [K_ab]−h_ab[K]=−(8πG/c⁴)S_ab;
                       surface stress-energy S_ab (J m⁻²); Einstein–Hilbert action (SI);
                       vacuum R_μν=0; Brans–Dicke action with ω parameter;
                       f(R) action; linearized wave equation □h̄_μν=−(16πG/c⁴)T_μν (harmonic gauge);
                       Newtonian force/potential pair; equation catalog E1–E11 with units;
                       magnitude check 8πGT_00/c⁴ ≈ 1.7×10⁻²⁶ m⁻² for ρ=10³ kg m⁻³
IMPORTANT CONCEPTS ESTABLISHED: junction conditions / thin shells / surface stress-energy;
                       first and second fundamental forms; distributional field equations;
                       Palatini vs metric formulation; tetrad/Cartan gauge-theoretic reading;
                       scalar-tensor class (Brans–Dicke ω→∞ limit); f(R) and Ostrogradsky
                       instability; Λ dual interpretation flagged (Level A-math / Level D-physics);
                       framework hierarchy Newtonian ⊂ GR, SR ⊂ GR; heuristic vs field-equation
                       route (Entwurf as intermediate); linearized gravity as spin-2 field;
                       graviton as quantum of h_μν
CROSS-REFERENCES CREATED: D01 (Newtonian gravity), D16 (SR proper), D20/D21 (graviton/QFT),
                       D33 (cosmological scalar fields, inflation), D35 (PPN, modified-gravity
                       tests), D42 (numerical GR junction/thin-shell codes), D46 (canonical QG,
                       tetrad gravity), D47 (brane junctions), D48 (f(R), scalar-tensor, dark sector)
UNRESOLVED RESEARCH QUESTIONS: Λ as integration constant vs physical field (carried flag);
                       whether Palatini f(R) survives Solar-System constraints; quantum status of h_μν
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-06.md — complete Part 6 §6.6–6.11
                       (exact-solution framework: isometry groups/Petrov classification;
                       post-Newtonian framework survey → D35; cosmological framework → D33;
                       alternative/modified gravity survey → D35/D48; frameworks comparison
                       table; quantum-gravity context → D46), then open Part 7 §7.1
                       (Mercury perihelion mechanism) if scope permits.
                       NOTE: cumulative ~29,841/80,000 (~37%) after 5 installments; on track.
                       TOC projected ~85,500 nominal; actual pacing is running ahead of
                       the per-installment word ceilings — Part 7–9 may each fit in a
                       single installment, allowing later installments to compress Parts
                       11–15 without loss of coverage.
```
