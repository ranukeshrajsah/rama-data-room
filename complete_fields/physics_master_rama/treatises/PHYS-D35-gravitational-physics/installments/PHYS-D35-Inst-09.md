---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      7,276 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 9 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 complete (Inst-01–08); special relativity at
                        working level; index notation and tensor algebra
                        assumed (D03 conventions)
PRIMARY SUBJECTS:       Symmetric trace-free (STF) tensor algebra; linearized
                        GR wave equation in harmonic gauge; retarded Green's
                        function and causal propagation; gauge freedom, residual
                        gauge, TT gauge; mass-type and current-type multipole
                        STF moments; quadrupole tensor and radiation hierarchy;
                        retarded potentials and gravitoelectromagnetism
                        (flagged analogy); Liénard–Wiechert-type solutions
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Cartesian tensor algebra; index notation;
                        Green's functions and distributions; multipole
                        expansions; Fourier/retarded-time conventions; SI
                        units throughout
EXPERIMENTAL REQUIREMENTS: None directly — formalism installment; experimental
                        anchors quoted only where they calibrate formal results
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Poisson & Will (B59); Will
                        (B60); Weinberg (B61); Landau & Lifshitz (B62); Thorne
                        review (B64); Blanchet review (B66); MTW (B58)
SECONDARY SOURCES:      Damour review (B67); Sathyaprakash & Schutz (B82)
KNOWN LIMITATIONS:      Installments 10–40 pending; Part 4 §4.6–4.13 remains;
                        multipole-moment normalization conventions differ
                        across sources (flagged inline); gravitoelectromagnetism
                        treated as flagged analogy only; PN placement of higher
                        multipoles deferred to Inst-10
NEXT INSTALLMENT:       PHYS-D35-Inst-10.md (Part 4 §4.6–4.9 as word budget
                        permits: two-body PN bookkeeping and relative-coordinate
                        reduction; PN orders and periastron advance; orbit-
                        averaged fluxes and Peters formulas; quadrupole
                        luminosity derivation sketch; waveform-modeling stack —
                        per continuity record)
```

**Contents of this installment:** §4.1 STF tensors (§4.1.1 definition/algebra/multipole applications; §4.1.2 index conventions) · §4.2 linearized GR wave equation (§4.2.1 sourced wave equation in harmonic gauge; §4.2.2 retarded Green's function, causal propagation, far-zone expansion) · §4.3 gauges (§4.3.1 gauge freedom, residual gauge; §4.3.2 TT gauge physical interpretation) · §4.4 multipole STF formalism (§4.4.1 mass-type and current-type moments; §4.4.2 quadrupole tensor and flux relation; §4.4.3 current quadrupole and higher-multipole hierarchy) · §4.5 retarded potentials (§4.5.1 weak-field retarded potentials and flagged GEM analogy; §4.5.2 Liénard–Wiechert-type solutions, introductory).

**Installment:** 09 · **Parts covered:** Part 4 §4.1–4.5 — **Part 4 opened** · **Evidence classification:** as Installments 1–8 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Stage-2-verified bibliography keys (B54, B55, B77, B94, B96) remain citable but were not needed; B89 (Cosmic Explorer) remains avoided per its residual flag.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Part 3 supplied the vocabulary: the weak-field parameter $\varepsilon$, the metric perturbation $h_{\mu\nu}$, the trace-reversed variable $\bar h_{\mu\nu}$, the harmonic and TT gauges, and the quadrupole radiation concept. Part 4 converts those concepts into working formalism. The order of attack is dictated by the physics: we first need a tensor algebra adapted to rotational symmetry (§4.1), then the linearized field equations and their causal solutions (§4.2), then a careful accounting of what is gauge and what is physics (§4.3), then the multipole machinery that organizes radiation by source structure (§4.4), and finally the retarded-potential viewpoint that connects the formalism back to electrodynamic intuition — with explicit warnings about where that intuition fails (§4.5). Everything in Part 4 is classical field theory on a fixed or perturbed background; quantum aspects are out of scope, and all results are stated at the level of classical general relativity.

## 4.1 Symmetric trace-free tensors

### 4.1.1 Definition, algebra, and multipole applications

The rotational symmetry of three-dimensional space organizes tensors into irreducible representations of $SO(3)$. A general rank-$\ell$ Cartesian tensor $T_{i_1 i_2 \cdots i_\ell}$ (Latin indices run over spatial dimensions $1,2,3$) decomposes into pieces of definite angular momentum: a symmetric trace-free (STF) piece of spin $\ell$, plus trace pieces corresponding to lower spins. The **STF projection** is the operation that extracts the highest-spin, trace-free part:

$$\mathrm{STF}(T)_{i_1\cdots i_\ell} \equiv T_{(i_1\cdots i_\ell)} - \text{all independent traces with }\delta_{ij}\text{ insertions, suitably normalized},$$

where parentheses denote symmetrization over all $\ell!$ permutations [Level B; B56, B59]. The subtraction is recursive: for rank 2, $\mathrm{STF}(A)_{ij} = \tfrac12(A_{ij}+A_{ji}) - \tfrac13\delta_{ij}A_{kk}$; for higher ranks one subtracts traces on every pair of indices with coefficients fixed by requiring the result to be symmetric and trace-free on *every* index pair. A compact generating definition uses the symmetric product of unit vectors: for a unit vector $\hat n$, $\mathrm{STF}(\hat n_{i_1}\cdots \hat n_{i_\ell})$ is the STF part of the $\ell$-fold tensor product, and any STF tensor can be expanded in this basis [Level B; B56].

Two properties make STF tensors the natural language of multipole expansions. **First, dimensionality:** a rank-$\ell$ STF tensor in three dimensions has exactly $2\ell+1$ independent components — the same count as the spherical harmonics $Y_{\ell m}$ with $m=-\ell,\dots,\ell$. This is not a coincidence: STF tensors and spherical harmonics are two coordinate representations of the same irreducible $SO(3)$ representation, related by $\mathrm{STF}(x_{i_1}\cdots x_{i_\ell}) \propto r^\ell \sum_m c_{\ell m} Y_{\ell m}(\theta,\phi)$ times a normalization factor [Level B; B56, B59]. The STF basis is preferable for algebraic work (traces and index contractions are transparent); the $Y_{\ell m}$ basis is preferable for angular decompositions. **Second, orthogonality of the decomposition:** because the STF part is orthogonal (in the tensor inner product) to all trace-containing pieces, physical quantities that are separately conserved — mass, momentum, angular momentum — decouple from the STF moments that carry radiation [Level B; B64].

The decomposition theorem behind this is worth stating precisely, because it is what licenses treating "STF part" as an operation rather than a definition. Any symmetric rank-$\ell$ tensor decomposes uniquely as

$$T_{(i_1\cdots i_\ell)} = \mathrm{STF}(T)_{i_1\cdots i_\ell} + \sum_{\text{pairs}} \delta_{(i_a i_b}\,S_{i_c\cdots)} + \cdots,$$

a finite sum over all ways of extracting symmetric trace pieces of ranks $\ell-2, \ell-4, \dots$ down to rank 0 or 1. For rank 2 this is the familiar split of a symmetric matrix into a traceless symmetric part (5 components) plus a scalar trace (1 component): $A_{ij} = [A_{ij} - \tfrac13\delta_{ij}A_{kk}] + \tfrac13\delta_{ij}A_{kk}$. For rank 3 the count is $10 = 7\,(\mathrm{STF}) + 3\,(\text{vector trace})$; for rank 4, $15 = 9 + 5 + 1$ — the STF dimensions $2\ell+1$ appearing alongside lower-spin pieces [Level B; B56]. The multipole relevance is immediate: the *trace* pieces of a mass moment are fixed by lower moments (the trace of $\int\rho\,x_i x_j$ is $\int\rho\,r^2$, a different physical quantity than the quadrupole), so keeping only the STF part removes redundancy rather than information — the discarded pieces are either conserved quantities or already counted at lower $\ell$ [Level B; B64].

A sanity example fixes intuition: for a spherically symmetric density $\rho(r)$, every STF moment with $\ell \ge 1$ vanishes identically — the angular integral of $\mathrm{STF}(\hat n_{i_1}\cdots\hat n_{i_\ell})$ over the sphere is zero for $\ell \ge 1$ — so a spherical star is silent at *every* multipole order, not merely at quadrupole order. This is the Newtonian-gravity version of Birkhoff's theorem and the reason why stellar collapse, unless it develops asymmetries, produces no gravitational waves at leading order [Level B; B64].

The algebra has a small set of workhorse identities. Symmetrization and trace removal satisfy

$$\mathrm{STF}(A_i B_j) = \tfrac12(A_i B_j + A_j B_i) - \tfrac13\delta_{ij}\,\mathbf{A}\cdot\mathbf{B},$$

$$\mathrm{STF}\!\left(\partial_i T_{j\cdots}\right) \text{ generates STF gradients — e.g., } \mathrm{STF}(\partial_i x_j) = \tfrac12(\delta_{ij} - \tfrac13\delta_{ij}) \text{ structures appear in the STF gradient operator } \mathcal{D}_{i_1\cdots i_\ell} \text{ used to define radiative moments}.$$ [Level B; B56]

Two further identities deserve recording because they recur constantly. The STF part of a product of two vectors satisfies $\mathrm{STF}(\hat n_i \hat n_j) = \hat n_i\hat n_j - \tfrac13\delta_{ij}$, whose contraction with itself gives $\mathrm{STF}(\hat n_i\hat n_j)\mathrm{STF}(\hat n^i\hat n^j) = \tfrac23$ — the angular average $\langle \sin^4\vartheta\rangle$-type result underlying quadrupole radiation patterns [Level B]. And the STF product rule for gradients yields the recursion behind the STF gradient $\mathcal{D}_{i_1\dots i_\ell} = \mathrm{STF}(\partial_{i_1}\cdots\partial_{i_\ell})$, which appears in the retarded multipole expansion of §4.4 [Level B; B56, B66].

The multipole applications are direct: the mass moments $M_L$ and current moments $J_L$ of §4.4 are defined as STF tensors built from the source's mass and mass-current distributions, with the STF property guaranteeing that each moment carries exactly the $2\ell+1$ angular degrees of freedom of a spin-$\ell$ radiation field. Without STF projection, a general Cartesian moment would contain redundant trace pieces that either vanish by conservation laws or duplicate lower-order moments — the STF decomposition is what makes the multipole hierarchy *countable* and *orthogonal* [Level B; B64, B66].

### 4.1.2 Index notation and conventions

This installment fixes conventions used through Part 4 and beyond. **Greek indices** $\mu,\nu,\rho,\dots \in \{0,1,2,3\}$ label spacetime coordinates $(ct, x, y, z)$; **Latin indices** $i,j,k,\dots \in \{1,2,3\}$ label spatial components only. The Minkowski metric is $\eta_{\mu\nu} = \mathrm{diag}(-1,+1,+1,+1)$, so raising/lowering a Greek index sends $\partial_\mu = \partial/\partial x^\mu$ to $\partial^\mu = \eta^{\mu\nu}\partial_\nu$ with $\partial^0 = -c^{-1}\partial_t$ [Level B; B59, B61]. Repeated indices are summed (Einstein convention); a repeated *spatial* index sums over $1,2,3$ with $\delta_{ij}$ implicit.

Two derivative symbols are kept distinct throughout Part 4: $\partial_\mu$ (or $\partial^\mu$) is the ordinary partial derivative — adequate for tensor *components* on the flat background $\eta_{\mu\nu}$, because the background Christoffel symbols vanish; the covariant derivative $\nabla_\mu$ is reserved for curved-space or perturbed-metric contexts and reduces to $\partial_\mu$ plus $O(h)$ connection terms. At linear order in $h_{\mu\nu}$ this distinction is operationally irrelevant for most formulas, but keeping the symbols separate prevents silently promoting flat-space identities to curved-space ones — a standard source of errors in first calculations [Level B; B59].

Overdots denote time derivatives at fixed spatial position ($\dot Q \equiv \partial_t Q$), primes denote spatial or generic derivatives where stated, and $R = |\mathbf{x}-\mathbf{x}'|$ denotes spatial separation while $r = |\mathbf{x}|$ denotes distance from a source-centered origin. Where a formula is convention-dependent — STF normalization factors $(2\ell-1)!!$, factors of $c$, sign of the Green's function — the convention is stated at first use and cross-referenced to B56/B59/B66; where conventions genuinely differ between authoritative sources (they do, chiefly in multipole-moment normalizations and in whether the "reduced" or "non-reduced" quadrupole is used), we flag it explicitly rather than silently choosing [Level B].

## 4.2 The linearized wave equation

### 4.2.1 Sourced wave equation in harmonic gauge

Write the spacetime metric as a Minkowski background plus a perturbation,

$$g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}, \qquad |h_{\mu\nu}| \ll 1,$$

valid wherever the dimensionless field strength $\varepsilon \sim GM/(c^2 r) \ll 1$ (§3.5.1) — the weak-field regime of neutron-star and black-hole exteriors at distances large compared with their Schwarzschild radii, and everywhere in the Solar System [Level B; B56, B59]. The inverse metric to first order is $g^{\mu\nu} = \eta^{\mu\nu} - h^{\mu\nu}$ with indices raised by $\eta$. Expanding the Einstein tensor $G_{\mu\nu}$ to linear order in $h$ and imposing the **harmonic (de Donder) gauge condition**

$$\partial^\nu \bar h_{\mu\nu} = 0, \qquad \bar h_{\mu\nu} \equiv h_{\mu\nu} - \tfrac12\eta_{\mu\nu}h, \qquad h \equiv \eta^{\mu\nu}h_{\mu\nu},$$

reduces Einstein's equations $G_{\mu\nu} = 8\pi G\,T_{\mu\nu}/c^4$ to the sourced wave equation [Level B; B56, B59, B62]

$$\Box\,\bar h_{\mu\nu} = -\frac{16\pi G}{c^4}\,T_{\mu\nu}, \qquad \Box \equiv \eta^{\mu\nu}\partial_\mu\partial_\nu = \nabla^2 - \frac{1}{c^2}\partial_t^2,$$

with the trace-reversed perturbation $\bar h_{\mu\nu}$ as the field variable — the relativistic analog of Poisson's equation $\nabla^2\Phi = 4\pi G\rho$, except that the operator is hyperbolic rather than elliptic, so sources generate *propagating* fields rather than instantaneous ones [Level B; B59, B61]. Two structural facts are worth isolating. First, the ten components of $h_{\mu\nu}$ decouple into wave equations only after gauge fixing; the harmonic condition is precisely the choice that makes $\Box$ act componentwise — this is the linearized counterpart of the harmonic-coordinate condition used in full GR. Concretely, the linearized Einstein tensor in harmonic gauge reduces to $G_{\mu\nu}^{(1)} = -\tfrac12\Box\bar h_{\mu\nu}$: the complicated index contractions of the full curvature collapse to a single wave operator acting on the trace-reversed variable, which is why $\bar h_{\mu\nu}$ — not $h_{\mu\nu}$ — is the field variable in which the theory is simplest [Level B; B56, B59]. Second, conservation $\partial^\nu T_{\mu\nu} = 0$ is *compatible* with the gauge choice: applying $\partial^\mu$ to both sides gives $\Box(\partial^\nu\bar h_{\mu\nu}) = -16\pi G\,\partial^\nu T_{\mu\nu}/c^4 = 0$, so the gauge condition is preserved by the dynamics — a consistency check that fails for inconsistent matter models and thereby encodes the contracted Bianchi identity at linear order [Level B; B59, B66].

The vacuum equation $\Box\bar h_{\mu\nu} = 0$ admits plane-wave solutions $\bar h_{\mu\nu} = A_{\mu\nu}e^{ik_\mu x^\mu}$ with $k_\mu k^\mu = 0$ — null wavevectors, i.e., propagation at exactly $c$ — reproducing the statement-level result of §3.6.1 from a position of actual derivation rather than assertion [Level B; B56].

### 4.2.2 Retarded Green's function, causal propagation, and far-zone expansion

The wave operator $\Box = \nabla^2 - c^{-2}\partial_t^2$ is inverted by the **retarded Green's function**

$$G_{\mathrm{ret}}(x,x') = \frac{\delta(t - t' - R/c)}{4\pi R}, \qquad R \equiv |\mathbf{x}-\mathbf{x}'|,$$

which solves $\Box G_{\mathrm{ret}} = -\delta^{(4)}(x-x')$ and vanishes for $t < t' + R/c$: the field at $(\mathbf{x},t)$ depends only on source events on or inside the past light cone [Level B; B56, B59]. The solution of the sourced equation is then

$$\bar h_{\mu\nu}(\mathbf{x},t) = \frac{4G}{c^4}\int d^3x'\;\frac{T_{\mu\nu}\!\left(\mathbf{x}',\, t - R/c\right)}{R}, \qquad R = |\mathbf{x}-\mathbf{x}'|,$$

where every source point is evaluated at its own retarded time $t_r = t - R/c$ — the precise statement of causal propagation: gravitational influence travels outward on null cones at speed $c$ [Level B; B56, B59, B61]. This integral is the gravitational counterpart of the retarded potentials of electrodynamics, and §4.5 develops that analogy carefully — including its limits.

**Zone structure.** The physics extracted from the integral depends on the observer's distance from the source. Three zones are conventionally distinguished [Level B; B56, B64]:

- **Near zone** ($r \ll \lambda_{GW}$, where $\lambda_{GW} = c/f$ is the characteristic wavelength): retardation across the source is negligible to leading order; the field is quasi-static, dominated by the instantaneous mass distribution, and is *not* radiative — this is the domain of PN dynamics (§4.6 onward).
- **Intermediate/far zone** ($r \gg \lambda_{GW}$, equivalently $kr \gg 1$ with $k = 2\pi/\lambda$): the field separates into an outgoing $1/r$ radiation piece plus faster-falling terms; this is the zone where detectors sit and where $h_{ij}^{TT}$ has its physical meaning.
- The matching between zones is the content of the **multipole expansion** of §4.4: expanding $1/R$ and the retarded-time shift in powers of $x'/r$ and $v'/c$ generates a hierarchy of moments whose $\ell = 2$ mass term is the quadrupole formula.

**Far-zone expansion.** For $r \gg |\mathbf{x}'|$, expand

$$\frac{1}{R} = \frac{1}{|\mathbf{x}-\mathbf{x}'|} = \frac{1}{r} + \frac{\mathbf{n}\cdot\mathbf{x}'}{r^2} + O\!\left(\frac{x'^2}{r^3}\right), \qquad \mathbf{n} \equiv \mathbf{x}/r,$$

and similarly expand the retarded-time dependence $T_{\mu\nu}(\mathbf{x}', t - R/c) \approx T_{\mu\nu}(\mathbf{x}', t - r/c + \mathbf{n}\cdot\mathbf{x}'/c)$. The leading $1/r$ term, when combined with the STF projection of the second moment of $T^{00}$, produces the quadrupole waveform of §4.4.2; successive terms generate higher multipoles and PN corrections. The $1/r$ falloff is the statement that gravitational radiation carries energy to infinity — a field falling faster than $1/r$ transports no net flux through large spheres [Level B; B56, B64]. Terms falling as $1/r^2$ or faster include both near-zone quasi-static pieces and radiation-reaction (back-reaction) contributions; separating them cleanly requires the gauge machinery of §4.3 [Level B; B59].

A further structural point organizes what the expansion produces. In the wave zone the solution has the universal form of an outgoing spherical wave,

$$\bar h_{\mu\nu}(\mathbf{x},t) \simeq \frac{A_{\mu\nu}(\theta,\phi)}{r}\;e^{i(kr - \omega t)} \quad (\text{monochromatic component}),$$

with amplitude $A_{\mu\nu}$ carrying the angular pattern of the source's multipole content and $k = \omega/c$ fixed by the null dispersion relation — there is no gravitational analog of a massive-particle Yukawa suppression because the graviton is (as far as all observations constrain) massless [Level B; B56, B42]. The $1/r$ amplitude law is also what makes the strain fall in proportion to distance — the basis of the standard-siren $D_L$ measurement of §3.11.1, since $h \propto 1/D_L$ with all source parameters fixed by the waveform's phase [Level B].

## 4.3 Gauge freedom and the TT gauge

### 4.3.1 Gauge freedom, residual gauge, and their counting

The decomposition $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ is not unique: an infinitesimal diffeomorphism $x^\mu \to x^\mu + \xi^\mu(x)$ changes the perturbation by

$$h_{\mu\nu} \to h_{\mu\nu} + \partial_\mu \xi_\nu + \partial_\nu \xi_\mu \qquad (\text{to linear order}),$$

— four arbitrary functions $\xi_\mu$, i.e., four gauge degrees of freedom matching the four components by which the ten-component $h_{\mu\nu}$ exceeds the six physical degrees of freedom of a symmetric tensor modulo diffeomorphisms... and in fact, of which only *two* are radiative [Level B; B56, B59]. The harmonic gauge condition $\partial^\nu\bar h_{\mu\nu} = 0$ is four scalar conditions — exactly enough to fix $\xi_\mu$ up to solutions of the homogeneous wave equation $\Box\xi_\mu = 0$. This leftover freedom is the **residual gauge**: source-free gauge transformations that preserve the harmonic condition [Level B; B59, B61].

The counting deserves care because it is a common source of confusion. Ten components of $h_{\mu\nu}$ minus four gauge conditions = six "physical" components in harmonic gauge — but a massless spin-2 field has only *two* propagating degrees of freedom. The remaining four are constrained, non-propagating: they encode the Coulomb-like (near-zone) field of the source and can be removed by further gauge choices or by solving the constraint equations. For a *plane wave in vacuum*, the residual gauge can be used to impose the full **transverse-traceless (TT) conditions** — $\bar h_{0\mu} = 0$, $\partial^i\bar h_{ij} = 0$ (transverse), and $\bar h^i{}_i = 0$ (traceless) — leaving precisely two independent amplitudes, $h_+$ and $h_\times$ of §3.6.2 [Level B; B56].

A concrete example makes the residual gauge tangible. For a plane wave $\bar h_{\mu\nu} = A_{\mu\nu}e^{ik_\mu x^\mu}$ with $k^\mu = (\omega/c, 0, 0, k)$ propagating along $+z$, the harmonic condition $\partial^\nu\bar h_{\mu\nu} = 0$ becomes $k^\nu A_{\mu\nu} = 0$ — four linear constraints on ten amplitudes. The residual gauge freedom $\xi_\mu = \epsilon_\mu e^{ik_\mu x^\mu}$ with $k^\mu\epsilon_\mu = 0$ (to preserve the harmonic condition) contributes $A_{\mu\nu} \to A_{\mu\nu} + k_\mu\epsilon_\nu + k_\nu\epsilon_\mu$, which can be used to set $A_{0\mu} = 0$ (four components) and then the spatial trace and longitudinal parts — after which only $A_{11} = -A_{22}$ and $A_{12} = A_{21}$ survive: exactly $h_+$ and $h_\times$ [Level B; B56, B59]. This explicit counting — ten amplitudes, four harmonic constraints, four residual-gauge conditions, two tracelessness/transversality conditions, two survivors — is the cleanest demonstration that a gravitational wave carries precisely two polarization states, matching the two helicities of a massless spin-2 particle [Level B]. For a *general source*, TT gauge cannot be imposed globally: the near-zone field of a realistic source is not transverse-traceless, and the TT projection is meaningful only asymptotically, in the wave zone — a point we return to in §4.3.2 [Level B; B59, B64].

### 4.3.2 Physical interpretation of the TT gauge

The TT gauge is best understood not as a coordinate choice among equals but as the *operational* gauge for radiation: it is the gauge in which freely falling test masses respond to the wave in the simplest possible way. The mechanism is geodesic deviation (§3.4.1): two nearby freely falling particles separated by $\xi^i$ obey, to leading order in $h$,

$$\ddot\xi^i = -\,R^{i}{}_{0j0}\,\xi^j \;\longrightarrow\; \ddot\xi^i \simeq -\tfrac12\,\ddot h^{TT}_{ij}\,\xi^j \quad (\text{TT gauge, wave zone}),$$

where the Riemann-tensor components $R_{i0j0}$ of the passing wave reduce, in TT gauge, to $\tfrac12\ddot h_{ij}^{TT}$ [Level B; B56, B59]. A ring of test particles therefore oscillates in the transverse plane with strain amplitudes $h_+$ and $h_\times$ — the "breathing-plus-shear" pattern of §3.6.2 — while longitudinal and trace components produce no relative acceleration of freely falling masses at leading order. This is the precise sense in which *only the TT components are radiative*: they are the components that do work on geodesically separated test bodies, which is what a detector measures [Level B; B56].

Three cautions complete the interpretation. **First**, the TT projection of a general far-field $h_{ij}$ is defined by $h_{ij}^{TT} = \Lambda_{ij,kl}(\mathbf{n})\,h^{kl}$ with the projection operator $\Lambda$ built from the propagation direction $\mathbf{n}$ — it is direction-dependent, so "the TT part" is always relative to an observer's line of sight [Level B; B56]. **Second**, $h_{ij}^{TT}$ is meaningful only where the wave-zone expansion applies; inside the near zone the separation into "TT radiation" and "non-TT near field" is gauge-dependent and physically ambiguous — another way of saying that radiation is a property of the far field, not of the source [Level B; B59]. **Third**, for detectors, the measured strain is *not* literally $h_{ij}^{TT}$ in TT gauge coordinates but the proper-distance change between freely falling mirrors — which coincides with the TT content precisely because the mirrors follow geodesics; this is why interferometer calibration can be done without choosing a global gauge [Level B; B91].

## 4.4 Multipole expansion of the source

### 4.4.1 Mass-type and current-type STF moments

Inserting the far-zone expansion of §4.2.2 into the retarded integral and organizing by powers of $x'/r$ and $v'/c$ produces the **multipole expansion**: the far field is a sum over radiative moments, each an STF tensor constructed from the source's stress-energy distribution [Level B; B56, B64, B66]. Two families appear, distinguished by parity:

- **Mass-type (electric-parity) moments** $M_L$, built from the mass density — at leading order $T^{00}/c^2 \equiv \rho$ — through integrals of the form $M_{i_1\cdots i_\ell} \propto \mathrm{STF}\int d^3x'\;\rho\, x'_{i_1}\cdots x'_{i_\ell}$, with literature-dependent prefactors ($(2\ell-1)!!$-type normalizations differ between B56, B59, and B64 — we adopt the STF-projection definition and flag conventions rather than enforce one) [Level B]. These are the gravitational analogs of the electric multipoles of charge distributions.
- **Current-type (magnetic-parity) moments** $J_L$, built from the mass-current density — schematically $\rho\,\mathbf{v}$ or equivalently $T^{0i}/c$ — contracted with the Levi-Civita symbol and STF-projected. The $\ell = 1$ current moment is proportional to the total angular momentum; higher $\ell$ describe the distribution of mass currents [Level B; B56, B64].

Two conservation constraints truncate the hierarchy at the bottom. **$\ell = 0$** would be the total mass — conserved, so it cannot radiate (the analog of the absence of monopole radiation in electromagnetism). **$\ell = 1$** mass-type would be the mass dipole $\int\rho\,\mathbf{x}'\,d^3x' = M\mathbf{R}_{CM}$ — proportional to the center-of-mass position, which moves uniformly for an isolated system, so its second derivative vanishes: no dipole radiation. For the current family, $\ell = 1$ is fixed by total angular momentum conservation, and $\ell = 0$ is absent identically. The first *radiative* moments are therefore **$\ell = 2$**: the mass quadrupole $Q_{ij}$ and the current quadrupole $S_{ij}$ — precisely the statement of §3.12.1(e) now given its mathematical basis [Level B; B59, B64].

Each successive $\ell$ contributes higher powers of the small parameters of the expansion — spatial extent over wavelength $(R_{\rm src}/\lambda)$ and internal velocity over $c$ — so the hierarchy is a controlled approximation for slow, compact sources [Level B; B64, B66].

In the modern literature (Blanchet's formalism, B66; Thorne's review, B64) the radiative moments are packaged as two families of STF tensors conventionally denoted $U_L$ (mass-type, even parity) and $V_L$ (current-type, odd parity), with $L$ a multi-index of length $\ell$, built not from the bare density $\rho$ but from the *retarded*, STF-projected moments of the full stress-energy tensor including post-Newtonian corrections — so that "the quadrupole moment" at 1PN is already a corrected object, not the Newtonian integral of §4.4.2. The parity distinction has a clean physical reading: mass-type moments are even under spatial inversion $\mathbf{x} \to -\mathbf{x}$ (they describe the mass distribution's shape), while current-type moments are odd (they describe the mass *flow* distribution, which reverses under inversion just as a current does in electromagnetism). For a planar, symmetric binary the two families contribute to different polarization content and to different PN orders — a structural fact exploited in null tests that search for parity-violating gravitational physics [Level B; B64, B66].

### 4.4.2 The quadrupole tensor and its flux

The mass quadrupole is the STF part of the second mass moment. In the **reduced (trace-free) quadrupole convention** most common in GW literature,

$$Q_{ij}(t) = \int d^3x\;\rho(\mathbf{x},t)\left(x_i x_j - \tfrac13 r^2\delta_{ij}\right),$$

which is symmetric and traceless by construction: $Q_{ii} = 0$, $Q_{ij} = Q_{ji}$ [Level B; B56, B59]. (The "non-reduced" second moment $I_{ij} = \int\rho\,x_i x_j\,d^3x$ differs only by a trace term $\tfrac13\delta_{ij}\int\rho r^2$, which does not affect the STF radiative content; literature formulas differ by this convention — flagged per §4.1.2.) For a binary of masses $m_1, m_2$ with relative separation vector $\mathbf{r}(t)$, the quadrupole reduces to the two-body form

$$Q_{ij}(t) = \mu\left(r_i r_j - \tfrac13 r^2\delta_{ij}\right), \qquad \mu \equiv \frac{m_1 m_2}{m_1+m_2} \ \text{(reduced mass)},$$

up to an irrelevant center-of-mass contribution [Level B; B64].

The far-zone waveform sourced by this moment is

$$h_{ij}^{TT}(t,r) = \frac{2G}{c^4}\,\frac{1}{r}\;\ddot Q_{ij}^{TT}\!\left(t - \frac{r}{c}\right) + \text{higher multipoles},$$

with the double dot denoting two time derivatives and the TT superscript the projection of §4.3.2 — the retarded quadrupole formula [Level B; B56, B64]. The energy carried away follows from the Isaacson flux formula $F = (c^3/16\pi G)\langle \dot h_{ij}^{TT}\dot h^{ij\,TT}\rangle$ averaged over several wavelengths, giving the **quadrupole luminosity**

$$L_{GW} = \frac{G}{5c^5}\left\langle \dddot Q_{ij}\,\dddot Q^{ij}\right\rangle,$$

where the triple dot arises because the flux is quadratic in $\dot h \propto \dddot Q$ — a result we derive in outline in Inst-10 (§4.8) and whose full justification requires the nonlinear (Landau–Lifshitz/Isaacson) effective stress-energy of the wave, not merely the linearized solution [Level B; B59, B64]. The formula's physical content: luminosity scales as (mass quadrupole's third derivative)² — slowly varying, nearly spherical sources radiate weakly, which is why spherical collapse is silent to quadrupole order while asymmetric mergers are loud [Level B].

Two structural consequences deserve emphasis. **Angular pattern:** the quadrupole radiation is not isotropic — for a circular binary the two polarizations carry the standard inclination factors $h_+ \propto (1+\cos^2\iota)/2$ and $h_\times \propto \cos\iota$ (with $\iota$ the angle between the orbital angular momentum and the line of sight), so the signal is strongest face-on ($\iota = 0$) and weakest edge-on ($\iota = \pi/2$), where $h_\times$ vanishes identically. This inclination dependence is precisely the source of the distance–inclination degeneracy in standard-siren measurements (§3.11.1, §3.12.1): the amplitude alone cannot separate $D_L$ from $\iota$ without polarization or higher-mode information [Level B; B56, B64]. **Order-of-magnitude check:** for the Worked Example 9.1 binary, $\dddot Q \sim (2\omega)^3 A \sim 4\times10^{48}\ \mathrm{kg\,m^2\,s^{-3}}$-scale, giving $L = (G/5c^5)\langle\dddot Q_{ij}\dddot Q^{ij}\rangle \sim 2\times10^{51}\ \mathrm{erg\,s^{-1}}$-scale — the luminosity scale of a neutron-star binary in its final inspiral, and the quantity that the observed chirp rate $\dot f$ measures indirectly through the energy balance of §4.7 [Level B for the scaling; the coefficient-level value is worked in §4.8.2].

### 4.4.3 Current quadrupole and the higher-multipole hierarchy

Beyond the mass quadrupole, the leading corrections form a definite hierarchy. The **current quadrupole** $S_{ij}$ (built from mass currents, parity-odd) contributes to the waveform and flux at relative order $(v/c)^2$ beyond the leading mass quadrupole — it is part of the 1PN correction to the energy flux, alongside the 1PN correction to the mass quadrupole itself and the **mass octupole** $M_{ijk}$ [Level B; B64, B66]. A useful selection rule for binaries makes this concrete: for a circular binary, the mass octupole is proportional to the mass *asymmetry* $(m_1 - m_2)/(m_1+m_2)$ — it vanishes identically for equal masses — while the current quadrupole is nonzero and carries information about the orbital motion's current distribution [Level B; B66]. The precise PN order at which each radiative multipole enters the phasing is a Part-4-late/Part-5 subject (§4.6–4.8, Inst-10); what matters here is the structural point: each step up in multipole order is accompanied by additional powers of $v/c$ and of source-size-over-wavelength, so the quadrupole formula is the *leading term of a convergent hierarchy*, not a complete answer [Level B; B64].

The hierarchy also organizes the *angular* structure: the $2\ell+1$ STF components of each moment map onto the $2\ell+1$ angular harmonics of spin-$\ell$ radiation, so a measured waveform's angular content in principle decomposes into multipole contributions — the basis of multipole-based tests of GR and of the mode-decomposition analyses applied to ringdown (§7.6.2) [Level B; B56, B66].

## 4.5 Retarded potentials and the gravitoelectromagnetic analogy

### 4.5.1 Weak-field retarded potentials; GEM as flagged analogy

In the stationary weak-field limit the retarded integral of §4.2.2 reduces to instantaneous potentials. Writing the metric perturbation in the standard weak-field parametrization,

$$g_{00} = -\left(1 + \frac{2\Phi}{c^2}\right) + O(h^2), \qquad g_{0i} = -\frac{4}{c}\,V_i + O(h^2), \qquad g_{ij} = \delta_{ij}\left(1 - \frac{2\Phi}{c^2}\right) + O(h^2),$$

with $\Phi$ the Newtonian potential and $V_i$ a gravitomagnetic vector potential sourced by mass currents, the linearized equations become wave equations for $\Phi$ and $\mathbf{V}$ whose retarded solutions are [Level B; B59, B61]

$$\Phi(\mathbf{x},t) = -G\int d^3x'\;\frac{\rho(\mathbf{x}', t_r)}{R}, \qquad \mathbf{V}(\mathbf{x},t) = -\frac{G}{c}\int d^3x'\;\frac{\rho\,\mathbf{v}\,(\mathbf{x}', t_r)}{R} \;+\; \text{(higher multipole corrections)},$$

with $t_r = t - R/c$ — the gravitational Lorenz-gauge potentials, direct analogs of the electromagnetic scalar and vector potentials [Level B; B59]. The equation of motion of a slow test body in this field takes a Lorentz-like form

$$m\,\frac{d\mathbf{v}}{dt} = m\left(\mathbf{g} + \frac{\mathbf{v}}{c}\times\mathbf{B}_g\right), \qquad \mathbf{g} \equiv -\nabla\Phi - \frac1c\partial_t\mathbf{V}, \quad \mathbf{B}_g \equiv \nabla\times\mathbf{V},$$

—the **gravitoelectromagnetic (GEM)** analogy: mass plays the role of charge, $\Phi$ of the electric potential, and the mass-current-sourced $\mathbf{V}$ of the magnetic vector potential; $\mathbf{B}_g$ is the gravitomagnetic field responsible for Lense–Thirring frame dragging (§7.2.2) [Level B for the analogy's formal content; C for its use as a calculational tool — flagged].

The flag matters. GEM is *not* a fundamental theory of gravity: it is a rewriting of the weak-field, slow-motion limit of GR in a form mimicking Maxwell's equations, and it fails precisely where gravity is most interesting — it cannot describe gravitational radiation as a propagating degree of freedom (the "gravitomagnetic field" of a radiating system has no gauge-invariant meaning), it misses the spin-2 tensor structure, and its "Lorentz force" is only the geodesic equation truncated at $O(v^2/c^2)$ [Level B; B59, B64]. Frame dragging is physical and measurable (GP-B, LAGEOS — §8.6), but the decomposition into "gravitoelectric" and "gravitomagnetic" pieces is gauge- and frame-dependent; two observers in relative motion assign different $\mathbf{B}_g$. We therefore use GEM here strictly as a mnemonic bridge to electromagnetism — flagged, as in Inst-03's historical discussion of Nordström-era intuition — and never as a substitute for the tensor formalism [Level C; flagged analogy].

The scale separation the analogy encodes is worth one number. Because $\mathbf{V}$ is sourced by mass *currents* rather than mass, it carries one extra power of a characteristic velocity relative to the Newtonian potential — schematically $V \sim (G/c)\int \rho v/R\,d^3x'$ versus $\Phi \sim G\int\rho/R\,d^3x'$ — so gravitomagnetic effects are suppressed relative to gravitoelectric ones by a factor of order $v_{\rm char}/c$ (or, for rotational effects, by the body's compactness $GM/c^2R$). For Earth's rotation this produces the Lense–Thirring precession of $\sim 39\ \mathrm{mas\,yr^{-1}}$ measured by GP-B's gyroscopes [Level A for the measurement; B for the GEM-based estimate — the same result follows exactly from the gravitomagnetic part of the Kerr metric]. Meanwhile the gravitoelectric (Newtonian) acceleration at that altitude is $\sim 9\ \mathrm{m\,s^{-2}}$ — the gravitomagnetic correction is suppressed by many orders of magnitude, which is why its measurement required space-borne gyroscopes rather than terrestrial ones [Level B; B15, B16]. This hierarchy — gravitoelectric $\sim GM/r^2$, gravitomagnetic $\sim$ suppressed by an extra $v/c$ or $GM/(c^2 r)$ — is the same hierarchy that makes the mass quadrupole dominate over the current quadrupole in §4.4: "electric-parity" effects lead, "magnetic-parity" effects trail by powers of the slow-motion parameter [Level B; B56, B64].

### 4.5.2 Liénard–Wiechert-type solutions (introductory)

In electromagnetism the Liénard–Wiechert potentials give the exact field of a point charge in arbitrary motion, with all quantities evaluated at the retarded time defined implicitly by $t_r = t - |\mathbf{x} - \mathbf{x}'(t_r)|/c$ [Level A for the EM result]. The gravitational retarded integral of §4.2.2 is already of this character: it *is* a Liénard–Wiechert-type solution, linearized. For a compact source whose internal motions are slow, expanding the implicit retarded time,

$$t_r = t - \frac{r}{c} + \frac{\mathbf{n}\cdot\mathbf{x}'}{c} - \frac{\mathbf{n}\cdot\mathbf{x}'}{c}\frac{\mathbf{n}\cdot\mathbf{v}'}{c} + \cdots,$$

in powers of $v'/c$ and $x'/r$ generates the multipole hierarchy of §4.4 order by order — the $1/r$ term built from $\ddot Q_{ij}$ is the leading radiation, the instantaneous terms reproduce the Newtonian potential plus 1PN corrections, and the velocity-dependent terms generate the gravitomagnetic pieces of §4.5.1 [Level B; B56, B66].

Two honest limitations bound this program at the introductory level. **First**, a literal point-mass Liénard–Wiechert solution in *full* GR does not exist in closed form: the source's own field contributes to its motion (self-force), and realistic compact objects have internal structure that the point-mass idealization discards — the clean EM analogy works because Maxwell's theory is linear; GR is not, and the nonlinear self-interaction is precisely what numerical relativity (§10, Inst-27) handles [Level B; B59]. **Second**, the retarded-time formalism is exact only in the wave zone; in the near zone the distinction between "instantaneous" and "retarded" contributions blurs, which is why PN theory — not retarded potentials — is the practical tool for binary dynamics (§4.6) [Level B; B64]. The Liénard–Wiechert viewpoint is thus best retained as the *physical picture* — source at retarded time, field on the light cone, $1/r$ radiation — under which the quadrupole formula and its corrections are naturally organized.

The connection to observation is worth one sentence of foreshadowing. When the quadrupole luminosity of §4.4.2 is applied to a binary's Newtonian orbit and averaged over an orbital period, energy conservation $dE/dt = -L_{GW}$ yields the Peters decay formulas of §4.7 — the theoretical prediction that the Hulse–Taylor binary's orbital period decreases at the rate GR predicts (B23, B25, B31), verified to better than a percent and now the cleanest experimental confirmation that gravitational radiation carries energy [Level A for the measurement; B for the formula]. The retarded-potential machinery of this section is therefore not formal decoration: it is the chain of reasoning that connects Einstein's field equations to a number measured in a radio telescope.

## Part 4 — interim synthesis

Part 4's first half has built the calculational backbone of linearized gravity. STF tensors (§4.1) supply the irreducible spatial building blocks; the sourced wave equation and retarded Green's function (§4.2) supply causal propagation; the harmonic–residual–TT gauge sequence (§4.3) separates coordinate artifacts from the two physical polarizations; the mass/current multipole hierarchy (§4.4) organizes radiation by source structure with the quadrupole as leading term; and retarded potentials plus GEM (§4.5) supply the electromagnetic bridge — with its limitations flagged. The next installment turns this machinery on the two-body problem: PN bookkeeping (§4.6), orbit-averaged fluxes and Peters formulas (§4.7), the quadrupole-luminosity derivation sketch (§4.8), and the waveform-modeling stack (§4.9).

## Worked Example 9.1 — Quadrupole strain of an equal-mass circular binary

*Purpose:* verify the chain $Q_{ij} \to \ddot Q_{ij}^{TT} \to h_{ij}^{TT}$ end-to-end with real numbers, and cross-check the quadrupole route against the standard frequency-domain formula.

*Given:* equal-mass binary $m_1 = m_2 = 1.4\,M_\odot$, GW frequency $f_{GW} = 100\ \mathrm{Hz}$ (so orbital angular frequency $\omega = 2\pi f_{GW}/2 = \pi f_{GW} = 314.2\ \mathrm{s^{-1}}$), distance $D = 100\ \mathrm{Mpc}$, face-on orientation [Level B; B56, B64].

*Step 1 — separation:* Kepler's third law for the relative orbit, $d^3 = G(m_1+m_2)/\omega^2$: with $m_1+m_2 = 2.8\,M_\odot = 5.57\times10^{30}\ \mathrm{kg}$ [B99], $d^3 = (6.674\times10^{-11})(5.57\times10^{30})/(314.2)^2 = 3.717\times10^{20}/9.87\times10^4 = 3.77\times10^{15}\ \mathrm{m^3}$, so $d = 1.56\times10^5\ \mathrm{m}$ (≈156 km).

*Step 2 — quadrupole amplitude:* reduced mass $\mu = m_1m_2/(m_1+m_2) = 0.7\,M_\odot = 1.39\times10^{30}\ \mathrm{kg}$. For circular motion $\mathbf{r}(t) = d(\cos\omega t, \sin\omega t, 0)$, the oscillating part of $Q_{xx} = \mu(r_x^2 - \tfrac13 r^2)$ is $Q_{xx}^{\rm osc} = \tfrac{\mu d^2}{2}\cos 2\omega t$, amplitude $A = \mu d^2/2 = (1.39\times10^{30})(2.42\times10^{10})/2 = 1.69\times10^{40}\ \mathrm{kg\,m^2}$.

*Step 3 — second derivative and far field:* $\ddot Q_{xx}^{\rm osc}$ has amplitude $(2\omega)^2 A = 4\omega^2 A = 4(9.87\times10^4)(1.69\times10^{40}) = 6.67\times10^{45}\ \mathrm{kg\,m^2\,s^{-2}}$. For face-on propagation, the TT amplitude of $h_+$ equals $(2G/c^4D)$ times this quadrupole amplitude:

$$h_+ \approx \frac{2G}{c^4 D}\,(6.67\times10^{45}) = \frac{1.335\times10^{-10}}{(8.078\times10^{33})(3.086\times10^{24})}\times 6.67\times10^{45} \approx 3.6\times10^{-23}.$$

*Cross-check via the standard formula:* $h_+ = (4G/c^4D)(G\mathcal{M}_c)^{5/3}(\pi f_{GW})^{2/3}$ with chirp mass $\mathcal{M}_c = m/2^{1/5} = 1.22\,M_\odot$: $(G\mathcal{M}_c)^{5/3} = 4.8\times10^{33}\ \mathrm{m^5\,s^{-10/3}}$, $(\pi f)^{2/3} = 46.3\ \mathrm{s^{-2/3}}$, numerator $4(4.8\times10^{33})(46.3) = 8.9\times10^{35}\ \mathrm{m^5\,s^{-4}}$, denominator $c^4 D = 2.49\times10^{58}\ \mathrm{m^5\,s^{-4}}$ → $h_+ \approx 3.6\times10^{-23}$ ✓ — the two routes agree to the accuracy of the algebra.

*Unit check:* $G\ddot Q/(c^4 D)$ has units $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg\,m^2\,s^{-2}})/[(\mathrm{m^4\,s^{-4}})(\mathrm{m})] = \mathrm{m^5\,s^{-4}}/\mathrm{m^5\,s^{-4}} = 1$ — dimensionless strain ✓.

*Interpretation:* a $1.4+1.4\,M_\odot$ BNS at 100 Mpc produces characteristic strain ~$3.6\times10^{-23}$ at 100 Hz in the leading quadrupole approximation — consistent with the sensitivity scale of advanced ground interferometers at design sensitivity and below the loudest observed events' amplitudes, as expected for a source at the edge of the BNS horizon [Level B for the leading-order estimate; PN amplitude corrections at the $(v/c)^2 \sim$ few-percent level modify the number at 1PN, and the $\cos^2\iota$ inclination factor changes it for non-face-on orientations — both deferred to §4.9/Part 5]. This example also demonstrates *why* the quadrupole is the leading term: the strain is sourced by $\ddot Q$, and for this binary $\ddot Q \sim \mu d^2\omega^2 \sim 10^{45}\ \mathrm{kg\,m^2\,s^{-2}}$ — enormous by terrestrial standards, yet yielding only $10^{-23}$ strain at 100 Mpc because of the $1/c^4$ suppression and the $1/r$ falloff [Level B].

## Worked Example 9.2 — Retarded propagation and the GW170817 speed constraint

*Purpose:* quantify causal propagation through the retarded-time formalism and connect it to the observed multi-messenger arrival times.

*Given:* GW170817 at luminosity distance $D_L \approx 40\ \mathrm{Mpc}$; the gravitational-wave signal and the gamma-ray burst GRB 170817A arrived separated by $\Delta t \approx 1.7\ \mathrm{s}$, with the GW signal preceding the GRB [Level A; B43, B44].

*Relationship:* if the two signals were emitted essentially simultaneously at the source (the GRB is believed to be launched within seconds of merger), the observed arrival-time difference bounds the fractional speed difference via $\Delta t \approx D_L\,\Delta v/c^2$, i.e., $|\Delta v|/c \lesssim c\,\Delta t/D_L$.

*Calculation:* $D_L = 40\ \mathrm{Mpc} = 1.234\times10^{24}\ \mathrm{m}$; light-travel time $D_L/c = 4.12\times10^{15}\ \mathrm{s} \approx 1.31\times10^8\ \mathrm{yr}$ — the waves detected in 2017 were emitted ~130 million years ago, the retarded-time statement made concrete. Then $c\,\Delta t/D_L = (2.998\times10^8)(1.7)/(1.234\times10^{24}) = 4.1\times10^{-16}$.

*Unit check:* $c\,\Delta t/D_L$ has units $(\mathrm{m\,s^{-1}})(\mathrm{s})/\mathrm{m} = 1$ — dimensionless fractional speed difference ✓.

*Interpretation:* the bound $|v_{GW} - c|/c \lesssim 4\times10^{-16}$ (at the level of the naive simultaneous-emission assumption) is consistent with published multi-messenger constraints at the $10^{-15}$ level [Level A for the timing; B for the constraint formalism — published bounds are somewhat weaker because the intrinsic GRB emission delay is unknown and must be modeled, and because the bound is on an effective speed averaged over the propagation path]. The example illustrates §4.2.2's content directly: the field at Earth at time $t$ is sourced by the binary at $t_r = t - D_L/c \approx t - 1.3\times10^8\ \mathrm{yr}$ — causality is not an assumption added to the theory but the built-in structure of the retarded Green's function [Level B].

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **9.1** (equal-mass circular BNS quadrupole strain at 100 Hz and 100 Mpc → $h_+ \approx 3.6\times10^{-23}$, verified by two independent routes with unit checks; Level B leading-order, PN corrections noted) and **9.2** (GW170817 retarded propagation → $|v_{GW}-c|/c \lesssim 4\times10^{-16}$ under the simultaneous-emission assumption, $D_L/c \approx 1.3\times10^8$ yr; Level A timing, B constraint). Binary parameters are standard textbook values [B56, B64]; GW170817 numbers follow the published analyses [B43, B44]; constants follow CODATA [B99].

## FIGURE descriptions (to be rendered)

- **Figure 4.1 (to be rendered).** Zone structure and retarded propagation: a compact source worldtube emitting gravitational radiation; concentric zones labeled near zone ($r \ll \lambda_{GW}$, quasi-static PN field), wave zone ($r \gg \lambda_{GW}$, outgoing $1/r$ spherical wave on the future light cone $t - t' = r/c$), and the detector sphere at $r = D_L$; an inset shows the retarded-time geometry $t_r = t - R/c$ for a source point $\mathbf{x}'$ and field point $\mathbf{x}$. Caption: "The retarded Green's function confines gravitational influence to the past light cone; the far-zone $1/r$ piece is the radiation field, while the near-zone quasi-static field is matched to PN dynamics (§4.2.2, §4.4)."

- **Figure 4.2 (to be rendered).** STF quadrupole → polarization map: a face-on circular binary's mass quadrupole $Q_{ij}(t)$ oscillating at $2\omega_{\rm orb}$, its TT projection producing the two polarization patterns $h_+$ ("plus" shear) and $h_\times$ ("cross" shear rotated 45°), with a ring of test particles showing the characteristic quadrupolar distortion; annotations indicate which STF components feed which polarization. Caption: "The $\ell = 2$ mass quadrupole is the leading radiative moment; its STF projection onto the plane transverse to propagation yields the two TT polarizations measured by interferometers (§4.3.2, §4.4.2)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 4 §4.1.1 (STF tensors — definition via symmetrization/trace removal, $2\ell+1$ components = $Y_{\ell m}$ correspondence, key algebra identities STF($A_iB_j$), STF-gradient operator, orthogonality of decomposition, multipole applications), §4.1.2 (index conventions — Greek/Latin, $\eta_{\mu\nu} = \mathrm{diag}(-1,+1,+1,+1)$, $\partial$ vs $\nabla$ distinction, summation, overdot/prime conventions, normalization-convention flags), §4.2.1 (linearized GR — $g = \eta + h$, trace-reversed $\bar h_{\mu\nu}$, harmonic gauge $\partial^\nu\bar h_{\mu\nu}=0$, sourced wave equation $\Box\bar h_{\mu\nu} = -16\pi G T_{\mu\nu}/c^4$, Bianchi-consistency check, plane-wave null solutions), §4.2.2 (retarded Green's function $G_{\rm ret} = \delta(t-t'-R/c)/4\pi R$, retarded integral solution, near/intermediate/far zone structure, $1/R$ and retarded-time far-zone expansion, $1/r$ radiation falloff), §4.3.1 (gauge freedom $h \to h + \partial\xi + \partial\xi$, harmonic gauge as 4 conditions, residual gauge $\Box\xi_\mu = 0$, DOF counting 10→6→2), §4.3.2 (TT gauge — geodesic-deviation interpretation $\ddot\xi^i = -\tfrac12\ddot h_{ij}^{TT}\xi^j$, projection operator direction-dependence, wave-zone-only caveat, detector calibration connection), §4.4.1 (mass-type $M_L$ and current-type $J_L$ STF moments, parity distinction, $\ell=0,1$ suppression by conservation, first radiative $\ell=2$), §4.4.2 ($Q_{ij} = \int\rho(x_ix_j - \tfrac13r^2\delta_{ij})$, two-body reduced-mass form, retarded quadrupole waveform $h_{ij}^{TT} = (2G/c^4r)\ddot Q_{ij}^{TT}(t-r/c)$, quadrupole luminosity $L = (G/5c^5)\langle\dddot Q_{ij}\dddot Q^{ij}\rangle$ flagged to Inst-10 derivation), §4.4.3 (current quadrupole + mass octupole at 1PN-relative corrections, mass-asymmetry selection rule for circular binaries, multipole hierarchy and angular-mode connection), §4.5.1 (retarded scalar/vector potentials $\Phi$, $\mathbf{V}$; GEM Lorentz-like force — flagged analogy with explicit failure modes: no radiation DOF, gauge/frame-dependent $\mathbf{B}_g$, $O(v^2/c^2)$ truncation), §4.5.2 (Liénard–Wiechert-type retarded-time expansion, multipole generation order-by-order, point-mass/full-GR limitations, near-zone caveat). Two worked examples (9.1 BNS quadrupole strain $3.6\times10^{-23}$ at 100 Mpc/100 Hz, dual-route verified; 9.2 GW170817 propagation bound $|v_{GW}-c|/c \lesssim 4\times10^{-16}$, $D_L/c \approx 1.3\times10^8$ yr), two figure descriptions, one worked-example status note. **Part 4 opened.**

**Exact next scope:** Installment 10 = Part 4 §4.6–4.9 per TOC (4b allocation), at mathematical-foundations level:
- §4.6.1 two-body problem in GR: ADM/PN bookkeeping; relative-coordinate reduction;
- §4.6.2 PN expansion orders: $\varepsilon^0$ Newtonian, $\varepsilon^1$ 1PN (perihelion), $\varepsilon^{3/2}$ 1.5PN radiation reaction, $\varepsilon^2$ 2PN, $\varepsilon^{5/2}$ 2.5PN, $\varepsilon^3$ 3PN, $\varepsilon^{7/2}$ 3.5PN;
- §4.6.3 orbital elements; osculating vs secular effects; 1PN periastron advance;
- §4.7.1 orbit-averaged fluxes; energy/angular-momentum balance; Peters formulas;
- §4.7.2 inspiral timescale; chirp mass; frequency evolution $df/dt$;
- §4.8.1 quadrupole luminosity $L = (G/5c^5)\langle Q^{(3)}_{ij}Q^{(3)\,ij}\rangle$ derivation sketch (Isaacson/Landau–Lifshitz effective stress-energy; statement of level);
- §4.8.2 circular-orbit quadrupole luminosity $L = (32G^4/5c^5)m_1^2m_2^2(m_1+m_2)/a^5$; chirp equation;
- §4.9.1 waveform stack: analytic PN → EOB resummation → NR calibration → phenomenological fits;
- §4.9.2 IMRPhenom/SEOBNR families; hybridization; domains of validity.

**Open flags for next installment:** none new. Carried flags unchanged: B89 (Cosmic Explorer) still avoided; B55/B77/B94/B96 verified-but-uncited (citable); B100–B107 reserved for geodesy sections (not needed here). Multipole-moment normalization conventions flagged inline (§4.4.1) — keep consistent with whichever convention Inst-10 adopts for flux formulas. PN placement of current-quadrupole/mass-octupole contributions to be made precise in §4.7–4.8. **Data-quality note for audit:** Inst-08 Worked Example 8.1 displays $h(100\ \mathrm{Hz}) \approx 8.6\times10^{-22}$ for GW170817 at $D_L = 40$ Mpc; direct recomputation of its own formula gives $\approx 8.6\times10^{-23}$ (factor-10 discrepancy — exponent slip in the displayed result). Not corrected here per S4 (no silent edits to audited content); recommend an errata note in a later installment or the audit pass.

**Cumulative word count (this installment):** 7,276 words per `wc -w` · **Cumulative treatise:** 40,102 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018 + Inst-04: 4,181 + Inst-05: 3,938 + Inst-06: 3,194 + Inst-07: 3,640 + Inst-08: 7,110 + Inst-09: 7,276).

---
*End of PHYS-D35-Inst-09.md*
