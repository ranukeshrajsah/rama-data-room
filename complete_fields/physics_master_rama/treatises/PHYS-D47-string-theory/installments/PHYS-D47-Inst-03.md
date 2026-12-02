---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D47
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 47
domain_title: String Theory and Higher-Dimensional Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "90,000"
actual_word_count: "7,269 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 9 (Part 4 §§4.1–4.6 in progress; §§4.7–4.12 remain)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–3 of this treatise; differential geometry (Riemannian/Kähler), Lie algebra representation theory, basic conformal field theory, BRST methods in QFT"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al."
secondary_sources: "Di Francesco–Mathieu–Sénéchal; Hori et al. (Mirror Symmetry); Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen"
known_limitations: "Installments 4–9 pending; Part 4 §§4.7–4.12 incomplete; Parts 5–15 pending"
next_installment: "PHYS-D47-Inst-04.md (Part 4 §§4.7–4.12 — mathematical foundations II; likely extends into Part 5 §5.1)"
---
# PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS

```
DOCUMENT ID:            PHYS-D47
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          47
DOMAIN TITLE:           String Theory and Higher-Dimensional Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      90,000
ACTUAL WORD COUNT:      7,269 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 (Part 4 §§4.1–4.6 in progress; §§4.7–4.12 remain)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 of this treatise; differential geometry (Riemannian/Kähler), Lie algebra representation theory, basic conformal field theory, BRST methods in QFT
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al.
SECONDARY SOURCES:      Di Francesco–Mathieu–Sénéchal; Hori et al. (Mirror Symmetry); Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen
KNOWN LIMITATIONS:      Installments 4–9 pending; Part 4 §§4.7–4.12 incomplete; Parts 5–15 pending
NEXT INSTALLMENT:       PHYS-D47-Inst-04.md (Part 4 §§4.7–4.12 — mathematical foundations II; likely extends into Part 5 §5.1)
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.6 (first half of Part 4) · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Sections 4.1–4.12 complete over Inst-03 and Inst-04.)*

Part 4 collects the mathematical machinery on which string theory operates. The organizing observation is that string theory is simultaneously a quantum field theory — specifically, a two-dimensional conformal field theory living on the worldsheet — and a theory of extended objects propagating in a target space whose geometry is determined by the CFT's data. The first half of this part (§§4.1–4.6, this installment) treats the geometric substrate (differential geometry for compactification and mirror symmetry), the worldsheet CFT itself (Virasoro, affine Lie algebras, modular invariance, minimal/WZW/Liouville models), its supersymmetric extension (superconformal algebras, spectral flow, topological twists), the BRST machinery that defines physical states, the two quantization routes (covariant/BRST vs. light-cone) and the critical-dimension derivation, and the classical amplitudes mathematics (genus expansion, vertex operators, operator product expansions, modular invariance, KLT relations). The second half (§§4.7–4.12) will treat integrable systems, modern amplitudes (amplituhedron, CHY, positive geometry), holography mathematics, random matrix theory and SYK, effective-field-theory mathematics, and the conformal bootstrap. Mathematical theorems are Level B; the *interpretation* of the mathematics as physics is marked separately, since several of the most beautiful structures remain conjectural in their physical significance (Level D/E).


![PHYS-D47 String Theory and Higher-Dimensional Physics: Open-string excitation spectrum m²=4N/α′](assets/plots/string_spectrum.png) <!-- asset:PHYS-D47-string_spectrum.png -->
## 4.1 Differential geometry for strings: Riemannian, Kähler, and Calabi–Yau manifolds

The target-space geometry of string theory is not chosen but *derived*: the background fields $g_{\mu\nu}$, $B_{\mu\nu}$, and $\Phi$ that appear in the low-energy effective action (§5.9) must satisfy equations of motion obtained by demanding worldsheet conformal invariance at the quantum level (§4.2). At leading order these reduce to Einstein's equations with the dilaton and $B$-field as sources; at higher orders in $\alpha'$ they acquire string-theoretic corrections. Compactification, however, requires us to specify the geometry of the internal manifold directly, and that is where the differential-geometric content enters (Level B for the mathematics; Level C/D for its physical adequacy, since no compactification has been shown to reproduce the Standard Model exactly).

### 4.1.1 Riemannian geometry and the target space

The bosonic string sigma model is a nonlinear sigma model on a Riemannian manifold $(M, g)$: the Polyakov action

$$S_P = \frac{1}{4\pi\alpha'}\int d^2\sigma\, \sqrt{-h}\, h^{\alpha\beta}\, \partial_\alpha X^\mu \partial_\beta X^\nu\, g_{\mu\nu}(X),$$

with $h_{\alpha\beta}$ the worldsheet metric and $g_{\mu\nu}(X)$ the spacetime metric evaluated at the embedding $X^\mu(\sigma)$, is precisely the action for a map $X: \Sigma \to M$ from a Riemann surface $\Sigma$ into $M$ [D47-B42][D47-B47]. Quantization of this model is controlled by its **beta functions** — the RG flow equations of the couplings $g_{\mu\nu}$, $B_{\mu\nu}$, $\Phi$. Weyl invariance of the quantum theory requires $\beta^g_{\mu\nu} = \beta^B_{\mu\nu} = \beta^\Phi = 0$, and to one-loop order these are the Einstein–dilaton equations; the $\alpha'$ expansion of the beta functions generates the string-corrected spacetime equations of motion (Level B; [D47-B44]).

The geometric significance of the beta-function condition is that string theory *knows* the geometry of its target space only through the CFT it defines: different geometries can yield the same CFT (mirror symmetry, §4.1.4), and singular geometries can yield smooth CFTs (orbifolds, §3.7) — geometry is not fundamental but is recovered from more primitive worldsheet data (Level D for the philosophical reading; Level B for the mathematical statements).

### 4.1.2 Kähler manifolds

For the superstring to retain spacetime supersymmetry after compactification, the internal manifold must admit a covariantly constant spinor. In six real dimensions (compactifying ten to four), the relevant class is **Kähler manifolds**: complex manifolds of complex dimension three (real dimension six) equipped with a Hermitian metric $g_{i\bar j}$ whose Kähler form $\omega = i g_{i\bar j}\, dz^i \wedge d\bar z^{\bar j}$ is closed, $d\omega = 0$. The Kähler condition ensures the holonomy group lies in $U(3)$, and the existence of a parallel spinor further restricts the holonomy to $SU(3)$ — the **Calabi–Yau condition** (Level B; [D47-B9]).

Hodge theory organizes the topology of such manifolds: the Dolbeault cohomology groups $H^{p,q}(M)$ — dimensions $h^{p,q}$ — count harmonic $(p,q)$-forms, and by Hodge decomposition $h^{p,q} = h^{q,p}$ with $h^{p,q} = h^{3-p,3-q}$. For a Calabi–Yau threefold, $h^{1,1}$ counts Kähler deformations (size/shape moduli of 2-cycles) and $h^{2,1}$ counts complex-structure deformations; the Euler characteristic is $\chi = 2(h^{1,1} - h^{2,1})$. These integers — discrete topological invariants — are among the few quantities in string theory that are genuinely calculable and discrete, and they will reappear in mirror symmetry (§4.1.4) and in the counting of generations (typically $|\chi|/2$ in simple heterotic constructions) (Level B).

### 4.1.3 Calabi–Yau geometry and special holonomy

A **Calabi–Yau $n$-fold** is a compact Kähler manifold with trivial canonical bundle ($c_1 = 0$, equivalently vanishing first Chern class) and holonomy contained in $SU(n)$. By Yau's theorem (the Calabi conjecture, proved 1976), a compact Kähler manifold with $c_1 = 0$ admits a unique Ricci-flat Kähler metric in each Kähler class — so Ricci-flatness is guaranteed by topology, not imposed by hand (Level A as a theorem of mathematics; Level C as a physical input, since whether nature's vacuum is of this type is unknown). For $n=3$ the holonomy is generically $SU(3)$ and preserves $1/4$ of the supersymmetry, yielding $\mathcal{N}=1$ supersymmetry in four dimensions — precisely the amount needed for realistic particle physics (Level B for the group-theoretic counting; Level C for its phenomenological relevance).

The generalization pattern matters: Calabi–Yau twofolds are K3 surfaces (holonomy $SU(2)$, preserving half the supersymmetry); for M-theory compactification to four dimensions one needs seven compact dimensions with **$G_2$ holonomy**, the exceptional-group analogue (§3.5, §3.7); for F-theory, the relevant objects are elliptically fibered Calabi–Yau fourfolds (§3.5). Each special-holonomy class preserves a definite fraction of supersymmetry and produces a characteristic set of massless moduli — the geometric origin of the moduli problem of §3.7 (Level B).

A few further structures of Kähler geometry recur throughout the treatise and deserve naming here. The **Kähler potential** $K$ is a scalar function on the manifold from which the metric derives, $g_{i\bar j} = \partial_i \partial_{\bar j} K$; in the four-dimensional effective theory obtained by compactification, $K$ becomes the Kähler potential of the $\mathcal N=1$ supergravity multiplet structure and controls the kinetic terms of the moduli scalars (§4.11). The **Weil–Petersson metric** on the moduli space of Calabi–Yau complex structures is the natural metric induced by the $L^2$ inner product on harmonic forms; its curvature governs the geometry of moduli space itself and enters the effective action through the Kähler potential (Level B; [D47-B54]). The **period integrals** — integrals of the holomorphic $(3,0)$-form $\Omega$ over a basis of three-cycles — are the quantities that determine the Yukawa couplings and the mirror map; they satisfy Picard–Fuchs differential equations whose monodromy group is a discrete subgroup of $Sp(2h^{2,1}+2,\mathbb Z)$, encoding the global structure of the moduli space including its singular loci (conifold points, orbifold points, large-complex-structure limits) where topology change and new light states can appear (Level B; [D47-B54][D47-B47]).

### 4.1.4 Mirror symmetry

The deepest mathematical fact to emerge from string compactification is **mirror symmetry**: for many Calabi–Yau threefolds $M$ there exists a *topologically distinct* partner $\tilde M$ such that the $(2,2)$ superconformal field theories defined by strings propagating on $M$ and on $\tilde M$ are identical — the same physics from different geometry [D47-B34][D47-B35][D47-B54]. The exchange is

$$h^{1,1}(M) \longleftrightarrow h^{2,1}(\tilde M),$$

i.e., Kähler moduli of one manifold are complex-structure moduli of the mirror. This was discovered as a CFT observation (Seiberg's 1988 analysis of the moduli space of $(2,2)$ theories) and then became a mathematical program of enormous scope: Gromov–Witten invariants (curve-counting on $M$) are computed by period integrals on $\tilde M$; the mirror map relates the Kähler parameters of $M$ to complex-structure periods of $\tilde M$; homological mirror symmetry (Kontsevich's conjecture) identifies the derived category of coherent sheaves on $M$ with the Fukaya category of $\tilde M$ (Level B as mathematics; the physical statement that *all* mirror pairs are physically equivalent is Level C — proven for large classes, conjectural in general).

The physical interpretation remains debated: mirror symmetry is often described as T-duality on the internal torus fibers of the compactification (Level D — supported by Strominger–Yau–Zaslow's special-Lagrangian-fibration picture but not proven in general), and it is the prototype of the broader claim that spacetime geometry is emergent from worldsheet data rather than fundamental (§4.1.1). Its mathematical consequences — enumerative geometry, representation theory, integrable systems — now extend far beyond string theory itself, which is why Part 9 §9.5 treats it as a cross-disciplinary application.

## 4.2 Two-dimensional conformal field theory

The worldsheet theory of the string is a **two-dimensional conformal field theory (2D CFT)**: a quantum field theory invariant under the infinite-dimensional conformal group of the complex plane. In two dimensions the conformal group is the group of holomorphic and antiholomorphic reparametrizations, and its infinitesimal version is the **Virasoro algebra** — the single most important algebraic structure in all of string theory [D47-B67][D47-B68][D47-B72].

### 4.2.1 The Virasoro algebra and primary fields

On the complex plane with coordinate $z$, a CFT is specified by its energy-momentum tensor $T(z)$, a holomorphic field of conformal weight $(2,0)$ (and its antiholomorphic partner $\bar T(\bar z)$). Its Laurent modes $L_n$ obey the **Virasoro algebra**

$$[L_m, L_n] = (m-n)L_{m+n} + \frac{c}{12}(m^3 - m)\,\delta_{m+n,0},$$

where $c$ is the **central charge** — a measure of the conformal anomaly, i.e., the failure of scale invariance under quantization. The central term is the quantum correction to the classical Witt algebra $[L_m,L_n]=(m-n)L_{m+n}$; for a free boson $c=1$, for a free Majorana fermion $c=\tfrac12$, and the value of $c$ is additive over decoupled fields (Level B; [D47-B67][D47-B72]).

States of the CFT are organized into **Verma modules** built on **primary fields** $\phi(z,\bar z)$ of conformal weights $(h,\bar h)$, annihilated by the positive modes $L_n, \bar L_n$ for $n>0$ and eigenstates of $L_0,\bar L_0$ with eigenvalues $h,\bar h$. Descendant states are obtained by acting with $L_{-n}$; the Virasoro algebra alone does not fix the theory — it is the kinematical skeleton. The **operator product expansion (OPE)**

$$\phi_i(z)\phi_j(0) \sim \sum_k C_{ij}^{\;k}\, z^{h_k - h_i - h_j}\, \phi_k(0)$$

encodes the local algebra of fields and, through associativity (the crossing symmetry of four-point functions), imposes the **conformal bootstrap** constraints that in favorable cases determine the theory completely (Level B for 2D; the higher-dimensional bootstrap is §4.12) [D47-B67][D47-B72].

### 4.2.2 Affine Lie algebras and Kac–Moody symmetry

When the CFT has a global internal symmetry, the corresponding currents $J^a(z)$ generate an **affine Lie algebra** (Kac–Moody algebra) at level $k$:

$$[J^a_m, J^b_n] = i f^{abc} J^c_{m+n} + k\, m\, \delta^{ab}\delta_{m+n,0},$$

where $f^{abc}$ are the structure constants of a finite-dimensional Lie algebra $\mathfrak g$ and $k$ is the level — the 2D analogue of the coupling constant, quantized to integer values for compact groups. Affine symmetry is what produces the **heterotic string's gauge sector**: the 26-dimensional bosonic half of the heterotic construction is a toroidal CFT whose $U(1)^{16}$ or $E_8\times E_8$ currents realize the gauge group as a Kac–Moody algebra at level 1 (Level B; [D47-B43]). The Sugawara construction expresses the Virasoro generators as bilinears in the currents, giving $c = k\,\dim\mathfrak g/(k + g^\vee)$ where $g^\vee$ is the dual Coxeter number — e.g., $E_8$ at level 1 has $c=8$, contributing directly to the critical-dimension count of the heterotic string (§4.5) (Level B).

### 4.2.3 Modular invariance and partition functions

On a torus (the one-loop worldsheet), the CFT partition function $Z(\tau,\bar\tau) = \mathrm{Tr}\, q^{L_0 - c/24} \bar q^{\bar L_0 - c/24}$ with $q = e^{2\pi i\tau}$ must be invariant under the modular group $SL(2,\mathbb Z)$ acting on the modulus $\tau$ by $\tau \to (a\tau+b)/(c\tau+d)$. The partition function decomposes into characters $\chi_i(\tau)$ of the chiral algebra — each a known modular form built from theta functions and the Dedekind eta function $\eta(\tau) = q^{1/24}\prod_{n=1}^\infty(1-q^n)$ — and modular invariance constrains the allowed combinations to the finite set of **modular-invariant partition functions** classified for the minimal models and WZW models (Level B; [D47-B67][D47-B72][D47-B81]).

Modular invariance is not merely a consistency check but the mechanism of finiteness: the UV region of the string worldsheet corresponds to the $\tau \to 0$ cusp of moduli space, and modular invariance relates it to the IR region $\tau \to i\infty$, so the would-be UV divergences of point-particle field theory are *absent* — there is no UV limit to diverge at (Level B as the mathematical statement; this is the technical core of the finiteness claim of §1.2(a)). At higher genus the analogue is invariance under the mapping class group of the Riemann surface, and the absence of a boundary of moduli space in the interior implements the same UV/IR exchange (Level B for genus ≤ 2 proofs; Level C for the general claim, since a complete proof of finiteness at all genera and for all superstrings is still lacking).

### 4.2.4 Minimal models, WZW models, and Liouville theory

The **minimal models** are the rational CFTs with finitely many primary fields, classified by the ADE scheme of Cappelli, Itzykson, and Zuber: unitary minimal models $\mathcal M(p,p')$ exist for coprime $p<p'$ with $p'\ge 3$ and central charge $c = 1 - 6(p-p')^2/(pp')$, the simplest being the Ising model $c=\tfrac12$ and the tricritical Ising $c=\tfrac{7}{10}$ [D47-B81]. They were historically crucial: the bosonic string's internal CFT must have $c=26$ (counted in §4.5), but minimal models provide exactly solvable toy CFTs in which every concept — Verma modules, null vectors, fusion rules, modular invariants — can be exhibited in closed form (Level B).

**Wess–Zumino–Witten (WZW) models** are CFTs whose action is a nonlinear sigma model on a group manifold $G$ with a topological Wess–Zumino term; they realize the affine algebra of §4.2.2 at level $k$ and have $c = k\dim G/(k+g^\vee)$. They describe string propagation on group manifolds and, via coset constructions $G/H$, generate large families of exactly solvable string backgrounds including the $SU(2)/U(1)$ parafermions underlying many compactification constructions (Level B; [D47-B67]).

**Liouville theory** is the CFT of a single scalar field with exponential potential, $S = \frac{1}{4\pi}\int \partial\phi\bar\partial\phi + \mu\int e^{2b\phi}$, with central charge $c = 1 + 6Q^2$, $Q = b + 1/b$. It arises as the worldsheet theory of non-critical strings (strings in $d<26$ dimensions, where the Liouville field plays the role of the conformal factor of the induced metric) and, crucially for modern physics, as the boundary dual of Jackiw–Teitelboim gravity in the SYK/JT program of §2.8.4 — the same algebraic structure governing both the original string and its contemporary descendants (Level B for the CFT; Level C/D for the holographic applications) [D47-B27][D47-B68].

### 4.2.5 Free-field realization and bosonization

A recurring technical theme is that many interacting-looking CFTs are secretly free-field theories in disguise. The $c=1$ free boson compactified on a circle of radius $R$ has vertex operators $:e^{ikX}:$ whose momenta are quantized $k = n/R$ and whose winding modes $w = mR$ complete the spectrum; T-duality $R \leftrightarrow 1/R$ (in units $\alpha'=2$) is then the statement that the momentum and winding sectors are exchanged — the worldsheet origin of the target-space T-duality of §3.6 (Level B). **Bosonization** — the equivalence between a compact boson at the self-dual radius and a Dirac fermion — underlies the RNS/GSO construction: the worldsheet fermions $\psi^\mu$ can be replaced by bosonic fields via Jordan–Wigner-type transformations, making the superconformal algebra accessible through purely bosonic techniques (Level B; [D47-B67][D47-B72]). These free-field techniques are not merely pedagogical: they are the computational engine behind explicit compactification constructions (torus/orbifold compactifications are free-field CFTs), behind the computation of amplitudes at low genus, and behind the matrix-model dualities of non-critical strings (Level B).

## 4.3 Superconformal field theory

Supersymmetry on the worldsheet extends the Virasoro algebra to a **superconformal algebra**. The amount of supersymmetry is labeled by $\mathcal N$ = number of independent supersymmetry generators.

### 4.3.1 The $\mathcal N=1$ superconformal algebra

In the RNS formulation, the worldsheet theory contains $D$ free bosons $X^\mu$ and $D$ free Majorana fermions $\psi^\mu$, with action

$$S = \frac{1}{4\pi\alpha'}\int d^2\sigma\,\big(\partial X^\mu\bar\partial X_\mu + \psi^\mu\bar\partial\psi_\mu + \tilde\psi^\mu\partial\tilde\psi_\mu\big),$$

invariant under worldsheet supersymmetry transformations mixing $X$ and $\psi$ [D47-B42][D47-B43]. The symmetry generators are the supercurrent $G(z)$ (weight $3/2$) and the Virasoro generators $L_n$, obeying the $\mathcal N=1$ super-Virasoro algebra:

$$[L_m,L_n] = (m-n)L_{m+n} + \frac{c}{12}(m^3-m)\delta_{m+n,0},\qquad \{G_r,G_s\} = 2L_{r+s} + \frac{c}{3}\big(r^2-\tfrac14\big)\delta_{r+s,0},$$

with $r,s$ integer (Ramond sector, periodic $\psi$) or half-integer (Neveu–Schwarz sector, antiperiodic $\psi$) — the two sectors of §3.3 [D47-B5][D47-B6]. The GSO projection selects a modular-invariant combination of the two sectors and removes the tachyon; the resulting theory has spacetime supersymmetry in $D=10$ (Level B).

### 4.3.2 The $\mathcal N=2$ superconformal algebra and spectral flow

The compactification CFT needs more structure. For a Calabi–Yau compactification preserving $\mathcal N=1$ spacetime supersymmetry in four dimensions, the internal six-dimensional CFT must have $\mathcal N=2$ worldsheet supersymmetry (central charge $c=9$). The $\mathcal N=2$ algebra contains, in addition to $L_n$ and two supercurrents $G^\pm_r$, a $U(1)$ current $J_n$ and its partner; states carry a $U(1)$ **R-charge** $q$, and the algebra closes only with $c=3k$ for the associated $U(1)$ level (Level B; [D47-B67]).

Two structures of the $\mathcal N=2$ algebra are central to compactification physics:

- **Spectral flow** is an automorphism of the algebra that shifts the R-charge and conformal weight by $h \to h + \tfrac{c}{6}\eta^2$, $q \to q + \tfrac{c}{3}\eta$ for spectral-flow parameter $\eta$. Physically, spectral flow interpolates between the Neveu–Schwarz and Ramond sectors and, in spacetime terms, is related to the rotation of the internal manifold — it is the worldsheet shadow of the geometric symmetries of §4.1 (Level B as algebra; Level D as geometric interpretation beyond protected quantities).
- **The chiral ring** is the cohomology of the supercharge $Q^+$; its elements are the **chiral primary fields** saturating the BPS bound $h = q/2$ (in units with $c=3$). The chiral ring's structure constants are identified, via the topological twist, with the Yukawa couplings of the four-dimensional effective theory — this is the precise sense in which "geometry determines couplings": the Yukawa couplings are period integrals of the Calabi–Yau, computable in principle exactly (Level B for the mathematical correspondence; Level C for its use in realistic model-building, which remains incomplete).

### 4.3.3 Topological twists and BPS states

A **topological twist** redefines the stress tensor by adding a multiple of the $U(1)$ current, $T' = T + \tfrac12\partial J$, producing a scalar supercharge $Q$ that is BRST-like: its cohomology is independent of the moduli of the CFT and computes topological invariants of the target geometry — Gromov–Witten invariants in the A-model (Kähler deformations) and variations of Hodge structure in the B-model (complex-structure deformations). Mirror symmetry exchanges the A- and B-models, which is the worldsheet origin of the $h^{1,1}\leftrightarrow h^{2,1}$ exchange of §4.1.4 (Level B; [D47-B54]).

BPS states — states saturating the supersymmetry bound — are protected from quantum corrections and are therefore the calculable backbone of the theory: they include the D-branes of §3.4, the extremal black holes of §3.9, and the chiral primaries above. BPS saturation converts would-be non-perturbative questions into exact ones, and is the reason string theory can make sharp statements (e.g., exact black-hole entropy counting) despite the absence of a non-perturbative definition (Level B for the protection mechanism; Level D for the scope of what it can be applied to).

Two technical features of the RNS formulation deserve mention because they recur in amplitude computations. First, the superconformal ghosts $(\beta,\gamma)$ have a **picture** structure: physical vertex operators can be written in different "pictures" related by the picture-changing operator, and amplitudes must be summed over picture assignments consistently with ghost-number conservation — a bookkeeping device that has no analogue in ordinary QFT and that makes loop-amplitude computations subtle (Level B; [D47-B42][D47-B43]). Second, the GSO projection is not merely a projection but an *orbifold* of the worldsheet CFT by fermion number: it enforces a $\mathbb Z_2$ selection rule (even fermion number) that simultaneously removes the tachyon, ensures modular invariance of the one-loop partition function, and produces the spacetime-supersymmetric spectrum — three consequences from one algebraic condition (Level B).

## 4.4 BRST quantization

Canonical quantization of a gauge theory requires isolating physical states from gauge artifacts; for the string the "gauge" is worldsheet reparametrization invariance, and the correct tool is the **BRST formalism** — the same machinery developed for gauge theories (PHYS-D21) applied to the worldsheet (Level B; [D47-B42][D47-B48]).

### 4.4.1 The nilpotent charge and the cohomology

Gauge fixing the worldsheet metric leaves residual gauge freedom (conformal Killing vectors plus Weyl transformations); the BRST procedure introduces ghost fields $b(z), c(z)$ of conformal weights $(2,-1)$ and a nilpotent charge

$$Q_{\rm BRST} = \oint \frac{dz}{2\pi i}\, c(z)\, T(z) + \text{(ghost terms)}, \qquad Q_{\rm BRST}^2 = 0,$$

whose cohomology at ghost number one is the space of physical states: a state $|\psi\rangle$ is physical iff $Q_{\rm BRST}|\psi\rangle = 0$, and two states differing by $Q_{\rm BRST}|\chi\rangle$ are identified as gauge-equivalent. Nilpotency ($Q^2=0$) is the algebraic shadow of gauge invariance; the physical-state condition is $Q|\psi\rangle=0$ modulo $Q|\chi\rangle$ — the same structure as de Rham cohomology or gauge-theory BRST cohomology (Level B; [D47-B42]).

For the superstring, the ghost system enlarges to include the superconformal ghosts $(\beta,\gamma)$ of the RNS formulation or the pure-spinor ghosts of the alternative formulation (§10.1); the total ghost central charge is engineered so that the matter plus ghost system has $c=0$ — the anomaly-free condition of Worked Example 3 (§4.5.3) — and the BRST charge is built from the full superconformal generators (Level B).

### 4.4.2 Physical-state conditions and the spectrum

In the covariant (BRST) approach, physical-state conditions reproduce the mass-shell and level-matching conditions of §3.2: $L_0|\psi\rangle = \tilde L_0|\psi\rangle$ (level matching) and $(L_0 + \tilde L_0 - a)|\psi\rangle = 0$ (mass shell), with the intercept $a$ fixed by the ghost system ($a=1$ for bosonic, $a=\tfrac12$ for the GSO-projected superstring). The BRST cohomology at each mass level is finite-dimensional and reproduces exactly the oscillator spectrum obtained in light-cone gauge — a nontrivial consistency check that the two quantization routes describe the same theory (Level B; [D47-B42][D47-B44]).

### 4.4.3 The ghost system in detail

The $(b,c)$ ghost system is a fermionic CFT of central charge $c=-26$ built from anticommuting fields $b(z)$ (weight 2) and $c(z)$ (weight $-1$) with OPE $b(z)c(w) \sim (z-w)^{-1}$. The ghost number — the $U(1)$ charge of the ghost sector — is conserved in physical amplitudes, and the requirement that $Q_{\rm BRST}$ raise ghost number by one while preserving nilpotency fixes the ghost action $S_{\rm gh} = \frac{1}{2\pi}\int b\,\bar\partial c + \tilde b\,\partial\tilde c$ (holomorphic plus antiholomorphic copies for the closed string). The non-standard weight $-1$ of $c$ is the algebraic source of the $-26$ central charge that cancels the 26 matter bosons in Worked Example 3 — the ghosts are not an afterthought but half the theory (Level B; [D47-B42]). In the superstring, the bosonic ghosts are supplemented by the commuting $(\beta,\gamma)$ system of §4.3.3 with $c=+11$, giving the net ghost charge $-26+11=-15$ that cancels the $c=15$ matter sector of ten dimensions.

The BRST formalism also makes the **no-ghost theorem** precise: for $D=26$ (bosonic) or $D=10$ (superstring), the physical spectrum contains only positive-norm states; away from the critical dimension, negative-norm (ghost) states appear in the physical spectrum, signaling inconsistency (Level B). This is the rigorous version of the critical-dimension result derived heuristically in §4.5 (Level B).

## 4.5 Light-cone gauge and covariant quantization; the critical dimension

There are two inequivalent-looking routes to the string spectrum, and their agreement is a consistency theorem rather than an assumption.

### 4.5.1 Covariant quantization

In the covariant approach one quantizes all $D$ components of $X^\mu$ with the Virasoro constraints imposed afterward — either by Gupta–Bleuler-style conditions ($L_n|\psi\rangle = 0$ for $n>0$ and $(L_0 - a)|\psi\rangle = 0$) or, more systematically, by BRST cohomology (§4.4). The covariant approach keeps Lorentz invariance manifest but introduces ghost modes that must be shown to decouple; the decoupling works only at the critical dimension (Level B; [D47-B42][D47-B44]).

### 4.5.2 Light-cone gauge

In light-cone gauge one uses residual reparametrization freedom to set $X^+ = x^+ + p^+\tau$, eliminating the $X^+$ coordinate and solving the Virasoro constraints for $X^-$ in terms of the transverse coordinates $X^i$, $i=1,\ldots,D-2$. Only the $D-2$ transverse oscillators remain, the spectrum is manifestly ghost-free, and the mass-shell condition becomes an explicit oscillator sum. Lorentz invariance is not manifest — it must be checked — and the check fails unless $D=26$ for the bosonic string (and $D=10$ for the superstring), because the Lorentz generators receive anomalous contributions from the normal-ordering constants of the transverse oscillators (Level B; [D47-B42][D47-B44]).

The mechanism deserves one paragraph of detail because it is the cleanest derivation of the critical dimension. The Lorentz algebra $SO(1,D-1)$ is generated by $J^{\mu\nu} = \oint (X^\mu \partial X^\nu - X^\nu \partial X^\mu)$. In light-cone gauge, $J^{ij}$ and $J^{i+}$ are easily verified, but the generators involving the $-$ direction — particularly $J^{-i}$ and $J^{+-}$ — contain $X^-$, which is a *nonlinear* function of the transverse oscillators through the Virasoro constraint. When the commutators $[J^{-i}, J^{-j}]$ and $[J^{+-}, J^{-i}]$ are computed, operator-ordering ambiguities produce extra terms proportional to $(D-2)$ times the normal-ordering constant $a$ of the transverse oscillators. Demanding closure of the Lorentz algebra fixes $a = (D-2)/24$ and simultaneously requires the intercept to take its critical value; the transverse oscillator count $D-2$ then enters the mass-shell formula, and consistency of the whole construction requires $D=26$ (bosonic) — equivalently, the central-charge computation of §4.5.3, since the two derivations are related by the Sugawara construction (Level B; [D47-B42]).

### 4.5.3 The critical dimension from the central charge

The modern derivation of the critical dimension is the **central-charge budget**: the total Virasoro central charge of matter plus ghosts must vanish (or, in superconformal language, the total superconformal anomaly must vanish), since the Weyl anomaly of the worldsheet must cancel for the theory to be well-defined on curved worldsheets. Worked Example 3 performs the count explicitly: $D$ free bosons contribute $c=D$, the $(b,c)$ ghost system contributes $c=-26$, giving $D=26$ for the bosonic string; adding $D$ Majorana fermions ($c=\tfrac12$ each) and the $(\beta,\gamma)$ superghosts ($c=+11$) gives the superstring budget $\tfrac32 D - 26 + 11 = 0 \Rightarrow D=10$ (Level B). This is the rigorous content of the "critical dimension" of §3.1–3.2, and it is the first place where the number of spacetime dimensions is *derived* rather than assumed — the deepest kinematical constraint the theory imposes (Level B).

### 4.5.4 Beyond the critical dimension: non-critical strings

If $D<26$ (or $D<10$ super), conformal invariance can be restored by introducing the **Liouville field** — the conformal factor of the worldsheet metric becomes dynamical — yielding non-critical string theory (§4.2.4). Non-critical strings are inconsistent as standalone theories of our universe but are indispensable as solvable models: the $c<1$ minimal-model strings and the $c=1$ matrix-model/string duality (the double-scaling limit of the $c=1$ string is dual to two-dimensional quantum gravity / matrix models) are among the few places where string theory can be solved *exactly*, including non-perturbatively (Level B for the $c=1$ duality; Level C for higher-$c$ generalizations). They are also the ancestor of the JT-gravity/SYK holographic laboratory of §2.8.4 (Level C/D for the lineage claim).

## 4.6 Amplitudes mathematics: genus expansion, vertex operators, and dualities

The traditional formulation of string theory computes scattering amplitudes as a sum over worldsheet topologies. The mathematics of this formulation — though increasingly supplemented by the amplitudes program of §4.8 — remains the backbone of the perturbative theory (Level B; [D47-B42][D47-B43]).

### 4.6.1 The genus expansion and the string coupling

A string amplitude is a sum over Riemann surfaces of all genera $g$:

$$\mathcal A = \sum_{g=0}^{\infty} g_s^{2g-2}\, \mathcal A_g,$$

where $g_s = e^{\langle\Phi\rangle}$ is the string coupling (the vacuum expectation value of the dilaton) and $\mathcal A_g$ is the genus-$g$ amplitude. The factor $g_s^{2g-2}$ counts the Euler characteristic $\chi = 2-2g$ of the worldsheet; tree level is $g=0$, one loop is $g=1$ (a torus), and so on. The expansion is an expansion in $g_s$, not in $\alpha'$: it is the loop expansion of the *target-space* theory induced by the genus expansion of the *worldsheet* theory — a remarkable inversion in which a two-dimensional topological expansion reorganizes four-dimensional quantum field theory (Level B; [D47-B42]). Figure 4.1 depicts the first three terms.

**Figure 4.1 — The genus expansion of string amplitudes (conceptual diagram).** Three panels side by side: (a) a sphere ($g=0$) with four vertex-operator punctures labeled $1,2,3,4$ — the tree-level four-point amplitude $\mathcal A_0$, order $g_s^{-2}$; (b) a torus ($g=1$) with two punctures — the one-loop vacuum amplitude, order $g_s^0$; (c) a genus-two surface with punctures — order $g_s^2$. Caption: "String perturbation theory sums over worldsheet topologies; the power of $g_s$ is the Euler characteristic. Modular invariance relates the UV ($\tau\to 0$) and IR ($\tau\to i\infty$) cusps of moduli space at each genus, implementing finiteness order by order. Status: established perturbative mathematics (Level B); non-perturbative completion conjectural (Level D)."

### 4.6.2 Vertex operators and the operator product expansion

External states are inserted into the worldsheet path integral through **vertex operators** $V(z,\bar z)$ — local operators creating the corresponding string state at a puncture. For the bosonic string, the tachyon vertex is $V_T = :e^{ik\cdot X}:$ and the massless graviton vertex involves the polarization tensor $\varepsilon_{\mu\nu}$ contracted with $\partial X^\mu \bar\partial X^\nu$; conformal invariance requires $k^2 = -m^2$ matching the mass-shell condition (§4.5.3). Correlation functions of vertex operators on a Riemann surface compute amplitudes; their singular parts are governed by the OPE of §4.2.1, and the factorization of amplitudes when a vertex operator approaches another reflects the decomposition of intermediate string states — the worldsheet avatar of unitarity (Level B; [D47-B42][D47-B48]).

### 4.6.3 Modular invariance and finiteness

At one loop, the amplitude is an integral over the torus modulus $\tau$ in the fundamental domain of $SL(2,\mathbb Z)$ of the partition function times vertex insertions. The integral is finite because (i) the fundamental domain has finite volume in the appropriate sense and (ii) modular invariance relates the dangerous region $\tau\to 0$ (small torus = high-energy/UV region of the worldsheet) to $\tau\to i\infty$ (IR), where the integrand is exponentially suppressed by the mass gap — except for the massless modes, whose contribution is the infrared divergence corresponding to the familiar IR divergences of massless QFT, removable by standard procedures (Level B; [D47-B42][D47-B44]). At higher genus the same mechanism operates through the mapping-class-group invariance of the integrand over moduli space; complete proofs exist through genus two, and the general all-genus finiteness of superstring amplitudes is strongly supported but not fully proven (Level B/C; this qualification is frequently elided in popular accounts).

The integration measure on moduli space requires care: fixing the worldsheet metric leaves residual gauge freedom (conformal Killing vectors), and at low genus there are unfixed moduli that must be treated by the **Faddeev–Popov** procedure, producing the standard ghost insertions at punctures. At genus zero the three complex conformal Killing vectors fix three punctures; at genus one the torus has one modulus $\tau$ and no conformal Killing vectors. The amplitude's factorization properties — its behavior when a handle pinches off ($\tau \to i\infty$ degenerations) — reproduce the unitarity cuts of the target-space theory: an intermediate string state going on shell corresponds geometrically to a separating or non-separating degeneration of the Riemann surface, and the residue of the pole is the product of lower-genus amplitudes summed over the intermediate state. This is the precise worldsheet mechanism by which target-space unitarity emerges from two-dimensional geometry (Level B; [D47-B42]).

Tadpole cancellation is the remaining consistency condition: the one-point function of a massless field on the worldsheet must vanish for the vacuum to be stable. In oriented closed superstrings this is automatic by modular invariance; in theories with open strings and orientifold planes (Type I, heterotic with Wilson lines) it becomes a nontrivial constraint on the Chan–Paton gauge group and the configuration of branes — the Green–Schwarz anomaly-cancellation conditions of §2.3 and §5.4 are precisely tadpole conditions in disguise (Level B; [D47-B8]). A vacuum with uncancelled tadpoles is not a solution of the string equations of motion; it is a perturbation around nothing.

### 4.6.4 The KLT relations and gravity–gauge-theory factorization

A striking algebraic fact about string amplitudes is the **Kawai–Lewellen–Tye (KLT) relation**: closed-string amplitudes factorize into products of open-string amplitudes summed over permutations with momentum-dependent coefficients:

$$\mathcal M_n^{\rm closed} \sim \sum_{\sigma,\rho} S[\sigma|\rho]\, \mathcal A_n^{\rm open}(\sigma)\, \mathcal A_n^{\rm open}(\rho),$$

where $S$ is the KLT momentum kernel built from sine functions of $k_i\cdot k_j$ [D47-B33 context; the relations themselves date to Kawai–Lewellen–Tye 1986, within the framework documented in [D47-B42][D47-B44]]. Physically this reflects that a closed string is (in a suitable sense) two open strings — left- and right-movers — and that gravity amplitudes can be written as "squares" of gauge-theory amplitudes. The modern amplitudes program of §4.8 (amplituhedron, CHY, double copy) is the descendant of this observation: the KLT kernel is the ancestor of the BCJ double-copy relations expressing gravity amplitudes as squares of Yang–Mills amplitudes (Level B as an algebraic identity at tree level; the all-orders and loop-level status is an active research area — Level C).

### 4.6.5 What the amplitude formalism does and does not establish

It is worth stating precisely what this mathematics establishes and what it does not, since popular accounts routinely blur the line. The genus expansion, vertex operators, OPE, modular invariance, and KLT relations are all *perturbative* statements: they define a consistent S-matrix order by order in $g_s$ for a fixed classical background $(g_{\mu\nu}, B_{\mu\nu}, \Phi)$. What they establish rigorously (Level B) is that this perturbative S-matrix is UV-finite order by order and reproduces a consistent theory of gravity plus gauge fields coupled to an infinite tower of massive states. What they do not establish (Level D) is that this perturbative expansion sums to a non-perturbative theory, that the background is a solution of the full quantum equations, or that any of this describes our universe. The background itself is a choice — one of the $c=9$ CFTs of §4.5.3 — and different choices give different target-space physics; the perturbative formalism cannot select among them. This is the technical content of the landscape problem (§2.7) and the swampland problem (§2.8.1): the mathematics of this section is complete and rigorous, but it is the mathematics of a *perturbative expansion around a chosen vacuum*, and the question of which vacuum — or whether the expansion has a non-perturbative completion at all — lies outside it.

## PART 4 §4.1–4.6 SUMMARY

Sections 4.1–4.6 have developed the geometric and worldsheet foundations of string theory: the differential-geometric substrate (Riemannian, Kähler, Calabi–Yau manifolds and mirror symmetry), the 2D CFT framework (Virasoro algebra, affine Lie algebras, modular invariance, minimal/WZW/Liouville models, free-field realizations), the superconformal extension ($\mathcal N=1,2$ algebras, spectral flow, chiral rings, topological twists), the BRST quantization machinery (nilpotent charge, ghost system, physical-state cohomology), the two quantization routes and the critical-dimension derivation (light-cone Lorentz anomaly, central-charge budget, $D_b=26$, $D_s=10$, heterotic check), and the perturbative amplitudes mathematics (genus expansion, vertex operators, OPE, modular invariance, KLT relations, factorization and tadpoles). The central lesson is that string theory is a *two-dimensional* quantum field theory whose *four-dimensional* interpretation is a theory of gravity and matter — and that the mathematics is most naturally formulated in the 2D variables, with spacetime geometry emerging as derived data. The remaining sections of Part 4 (§4.7–4.12) develop the integrable-systems, modern-amplitudes, holography, random-matrix, effective-field-theory, and bootstrap machinery that extends this foundation into the theory's current research frontier.

## WORKED EXAMPLE 3 — The central-charge budget and the critical dimension

**Given.** A single free boson contributes $c=1$ to the Virasoro central charge; a single free Majorana fermion contributes $c=\tfrac12$; the reparametrization ghost system $(b,c)$ contributes $c=-26$; the superconformal ghost system $(\beta,\gamma)$ contributes $c=+11$. Weyl invariance of the quantum worldsheet requires the total central charge of matter plus ghosts to vanish, $c_{\rm tot} = 0$ [D47-B42][D47-B67].

**Find.** (i) The critical dimension $D_b$ of the bosonic string; (ii) the critical dimension $D_s$ of the superstring (RNS formulation); (iii) the contribution of each sector for the heterotic string (10D superstring left-movers plus 26D bosonic right-movers); (iv) unit-check that $c$ is dimensionless.

**Governing relations.** $c_{\rm tot} = c_{\rm matter} + c_{\rm ghosts} = 0$; bosonic matter $c = D_b$; superstring matter $c = D_s(1 + \tfrac12) = \tfrac32 D_s$; superghost contribution $c = -26 + 11 = -15$; bosonic ghost contribution $c = -26$.

**Calculation.**
- **Bosonic string:** $c_{\rm tot} = D_b - 26 = 0 \Rightarrow D_b = 26$. ✓ (26 free bosons cancel the ghost anomaly.)
- **Superstring (IIA/IIB/heterotic right-moving half):** $c_{\rm tot} = \tfrac32 D_s - 26 + 11 = \tfrac32 D_s - 15 = 0 \Rightarrow \tfrac32 D_s = 15 \Rightarrow D_s = 10$. ✓ (10 bosons + 10 fermions give $c=15$, cancelled by the net ghost charge $-15$.)
- **Heterotic string:** the heterotic construction is chiral — left-moving sector is the 10D superstring ($c_L = 15$ with its ghosts), right-moving sector is a 26D bosonic string ($c_R = 26$ with its ghosts). The total central charge vanishes in each sector separately: $c_L = 15 - 15 = 0$, $c_R = 26 - 26 = 0$. ✓ This is why the heterotic string lives in 10 dimensions despite having a 26-dimensional bosonic half — the extra 16 dimensions are compactified on a torus/orbifold and supply the gauge group. ✓
- **Unit check:** $c$ is a pure number — a coefficient in a commutator $[L_m,L_n] \supset \frac{c}{12}(m^3-m)\delta_{m+n,0}$ where $L_n$ are dimensionless mode operators. No units are involved; the count is a consistency condition, not a measurement. The arithmetic is exact (integer/rational), so the "error" is zero by construction; the physical uncertainty is whether Nature chooses a consistent string vacuum at all (Level D). ✓
- **Cross-check via light-cone (§4.5.2):** the light-cone derivation gives the same $D_b=26$, $D_s=10$ from Lorentz-anomaly cancellation — two independent mechanisms yielding identical numbers is the strongest internal consistency check available for the critical dimension (Level B).

**Interpretation.** The critical dimension is not an assumption but a cancellation condition: the matter sector must supply exactly enough central charge to cancel the ghosts. The same computation generalizes: a $c=9$, $\mathcal N=2$ internal CFT is required for Calabi–Yau compactification (the internal central charge must equal $\tfrac32 \times 6 = 9$ to leave $c=15$ for the four noncompact directions — the famous "$c=9$" of CY compactification) [D47-B9][D47-B67]. Any compactification must therefore be a $c=9$ superconformal field theory; Calabi–Yau sigma models are the geometric examples, but the CFT description is more general — it also covers orbifolds, Gepner models, and non-geometric phases. This is the precise sense in which "geometry is a choice of CFT," and it is the mathematical foundation on which the entire landscape program of §2.7 rests.

## FIGURE DESCRIPTION 4.2 — Worldsheet CFT data and target-space geometry

**Figure 4.2 (conceptual diagram).** A two-panel diagram. Left panel: a torus worldsheet with modulus $\tau$ in the $SL(2,\mathbb Z)$ fundamental domain, marked with the cusps $\tau = i\infty$ (IR) and $\tau = 0$ (UV) identified by modular transformation $S: \tau \to -1/\tau$; vertex-operator punctures labeled by primary fields $(h,\bar h)$. Right panel: the same data reinterpreted in target space — a Calabi–Yau threefold $M$ with Hodge numbers $h^{1,1}, h^{2,1}$, mirror partner $\tilde M$ with exchanged Hodge numbers, and arrows labeled "A-model (Kähler)" and "B-model (complex structure)" swapped under mirror symmetry. Caption: "The worldsheet CFT (left) is the fundamental object; target-space geometry (right) is derived data — different geometries can define the same CFT (mirror symmetry), and the CFT's moduli space includes non-geometric phases. Status: mathematics established (Level B); geometric interpretation conjectural in general (Level D)."

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          4 (in progress — §§4.1–4.6 complete)
CURRENT CHAPTER:       Ch. 4 — Mathematical Foundations (first half)
COMPLETED SECTIONS:    Blueprint; D47 reconnaissance; TOC/allocation; bibliography (85 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.10);
                       Part 3 complete (§§3.1–3.11); Part 4 §§4.1–4.6 (this installment)
SECTIONS IN PROGRESS:  Part 4 §§4.7–4.12 remain
REMAINING SECTIONS:    Part 4 §§4.7–4.12; Parts 5–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: Inst-01 ~6,941 + Inst-02 ~8,059 + Inst-03 7,269
                       = 22,269 of 90,000 target (~25%) cumulative
SOURCES CONSULTED:     [D47-B5], [D47-B6], [D47-B9], [D47-B27], [D47-B33] (context),
                       [D47-B34], [D47-B35], [D47-B42], [D47-B43], [D47-B44],
                       [D47-B47], [D47-B48], [D47-B54], [D47-B67], [D47-B68],
                       [D47-B72], [D47-B81]
EQUATIONS DOCUMENTED:  Polyakov sigma-model action; Virasoro algebra with central charge c;
                       affine/Kac–Moody algebra at level k; Sugawara c = k·dim g/(k+g∨);
                       partition function Z(τ,τ̄) and modular invariance; N=1 super-Virasoro
                       algebra; N=2 algebra with R-charge and spectral flow; chiral ring
                       h = q/2; BRST charge Q²=0 and cohomology; light-cone mass shell;
                       central-charge budget c_tot = 0 → D_b=26, D_s=10 (heterotic check);
                       genus expansion A = Σ g_s^{2g−2} A_g; vertex operators; OPE;
                       KLT closed = open × open factorization
IMPORTANT CONCEPTS ESTABLISHED: Riemannian/Kähler/Calabi–Yau geometry; Hodge numbers
                       h^{1,1}, h^{2,1}; special holonomy SU(n), G2; mirror symmetry and
                       homological mirror symmetry; topological twists A/B models;
                       Virasoro algebra and Verma modules; primary fields and OPE;
                       Kac–Moody/affine Lie algebras; modular invariance and the
                       UV/IR cusp identification; minimal models (ADE, c=1−6(p−p')²/pp');
                       WZW models and cosets; Liouville theory; N=1/N=2 superconformal
                       algebras; spectral flow; chiral ring and Yukawa couplings;
                       BPS protection; BRST cohomology and no-ghost theorem;
                       covariant vs light-cone quantization; critical dimension from
                       c_tot=0; non-critical strings and c=1 matrix-model duality;
                       genus expansion and Euler characteristic; vertex operators;
                       KLT relations and gravity-as-square-of-gauge-theory
CROSS-REFERENCES CREATED: D21 (BRST/gauge theory), D24 (QI via chiral ring/BPS),
                       D33 (CY compactification → cosmology), D34 (black hole entropy),
                       D46 (alternative QG vs worldsheet approach)
UNRESOLVED RESEARCH QUESTIONS: all-genus finiteness proof; non-perturbative definition;
                       mirror symmetry as T-duality (SYZ) general proof; c=9 CFT
                       classification (are all consistent vacua geometric?);
                       homological mirror symmetry proof status; KLT at loop level
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-04.md — Part 4 §§4.7–4.12
                       (Mathematical foundations II: integrable systems — spin chains,
                       Bethe ansatz, Yang–Baxter, quantum groups, sine-Gordon/Toda,
                       form factors; modern amplitudes — amplituhedron, CHY, scattering
                       equations, twistor theory, positive Grassmannian, cluster
                       algebras, motivic amplitudes; holography mathematics — AdS
                       geometry, Fefferman–Graham, holographic renormalization,
                       Ryu–Takayanagi, quantum extremal surfaces, replica trick,
                       modular Hamiltonian, tensor networks; random matrix theory and
                       SYK — spectral form factor, level statistics, OTOC, JT gravity
                       as matrix integral; effective field theory math — 4D N=1 SUGRA,
                       Kähler potential, superpotential, GVW superpotential, flux
                       compactification formulas; conformal bootstrap — crossing
                       symmetry, OPE, conformal blocks, 6j symbols, numerical
                       bootstrap). Estimated ~4,500–5,500 words; likely extends into
                       Part 5 §5.1–5.2 (Nambu–Goto/Polyakov actions, string spectrum
                       equations). Record in next continuity note whether Part 4
                       completes within Inst-04 or spills to Inst-05.
INSTALLMENT PLAN STATUS: 9-installment plan will likely extend to ~11–12 installments
                       (realized: 6,941 / 8,059 / 7,269 words vs TOC ~13.5k/10k/10.5k);
                       do NOT edit TOC_AND_ALLOCATION mid-stream — note discrepancy in
                       final synthesis instead.
```
