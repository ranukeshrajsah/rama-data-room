---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "3,065 (this installment, wc -w; cumulative ~25,633)"
completion_status: "IN PROGRESS — Installment 5 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01 (Newtonian mechanics); Part 4 toolkit (variational calculus, ODE/PDE, geometry, Lie theory); Part 5 §§5.1–5.4 (Inst-04)"
primary_subjects: "Noether's theorem, canonical transformations and generating functions, Hamilton–Jacobi theory"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49"
mathematical_requirements: "Variational symmetries, Legendre transforms, first-order PDEs (method of characteristics), separation of variables"
experimental_requirements: None assumed
primary_sources: "Noether (1918); Hamilton (1833–35); Jacobi (1866); Poisson (1811); Lagrange (1788)"
known_limitations: "Installments 6+ pending; Parts 5 (§5.8–5.9 pending), 6–15 incomplete"
next_installment: "PHYS-D02-Inst-06.md (Part 5 §§5.8–5.9 complete + Part 6 opening)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      3,065 (this installment, wc -w; cumulative ~25,633)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01 (Newtonian mechanics); Part 4 toolkit (variational calculus, ODE/PDE, geometry, Lie theory); Part 5 §§5.1–5.4 (Inst-04)
PRIMARY SUBJECTS:       Noether's theorem, canonical transformations and generating functions, Hamilton–Jacobi theory
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Variational symmetries, Legendre transforms, first-order PDEs (method of characteristics), separation of variables
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Noether (1918); Hamilton (1833–35); Jacobi (1866); Poisson (1811); Lagrange (1788)
SECONDARY SOURCES:      Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Gelfand–Fomin (2000); Hand–Finch (1998); Fasano–Marmi (2006); Whittaker (1937); Sudarshan–Mukunda (1974); Lanczos (1970)
KNOWN LIMITATIONS:      Installments 6+ pending; Parts 5 (§5.8–5.9 pending), 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-06.md (Part 5 §§5.8–5.9 complete + Part 6 opening)
```

**Installment:** 05 · **Parts covered:** Part 5 §§5.5–5.7 (Noether's theorem; canonical transformations; Hamilton–Jacobi equation) — Part 5 continues in next installment — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (continued)

*Inst-04 established §§5.1–5.4. This installment treats §§5.5–5.7; §§5.8–5.9 close Part 5 next installment.*

## 5.5 Noether's theorem

### 5.5.1 Statement: continuous symmetry ↔ conserved quantity

**Emmy Noether's theorem** (1918) is the deepest single result of analytical mechanics: every continuous symmetry of the action functional corresponds to a conserved quantity, and conversely (Level A; src: Noether 1918 [D02-B9]; modern expositions in [D02-B31], [D02-B32], Gelfand–Fomin [D02-B33]).

**Lagrangian form.** Let $q^i(t)\mapsto q^i(t)+\epsilon\,\eta^i(q,t)$ be a one-parameter family of transformations ($\epsilon$ infinitesimal) under which the action is invariant: $\delta S=0$ for solutions, i.e., the variation of $L$ is a total time derivative,
$$\delta L=\frac{\partial L}{\partial q^i}\eta^i+\frac{\partial L}{\partial\dot q^i}\dot\eta^i=\frac{d}{dt}\Lambda(q,\dot q,t).$$
Then the quantity
$$I=\frac{\partial L}{\partial\dot q^i}\,\eta^i-\Lambda=\text{const along solutions}\tag{NT-L}$$
is conserved (Level A; src: [D02-B9]; [D02-B33]; the sign conventions vary — the content is the correspondence). For a *variational symmetry* (the equations of motion are invariant, allowing $\Lambda\neq0$) the conserved current includes the $\Lambda$ term; for a *geometric symmetry* ($\delta L=0$ strictly) it reduces to $I=p_i\eta^i$ (Level A; src: [D02-B9]; → D21 for the field-theoretic generalization).

**Hamiltonian form.** If $H$ is invariant under a canonical transformation generated by an infinitesimal Hamiltonian vector field $X_G$ — i.e., $\{G,H\}=0$ — then $G$ is conserved: $dG/dt=\{G,H\}=0$. The correspondence runs: symmetry generator $G$ ↔ conserved charge $G$ (Level A; src: [D02-B31]; [D02-B32]). The Hamiltonian form is cleaner because it needs no total-derivative caveat: on phase space, symmetries *are* conserved quantities.

**Geometric form.** For a Lie group $G$ acting on $Q$ and lifting to $T^*Q$, the **momentum map** $J:T^*Q\to\mathfrak{g}^*$ collects the Noether charges: $J_\
u=\langle J,\nu\rangle$ for $\nu\in\mathfrak{g}$, and $dJ_\nu/dt=\{J_\nu,H\}=0$ when $H$ is $G$-invariant (Level A; src: [D02-B31]; [D02-B32]). Noether's theorem is thus the statement that *momentum maps are conserved* — symmetry and conservation are two faces of one geometric object (Level A; src: [D02-B32]).

### 5.5.2 Examples

- **Time translation** $t\to t+\epsilon$: for autonomous systems ($\partial_t L=0$, equivalently $\partial_t H=0$), the conserved charge is the energy $H$ (or $h$ in Lagrangian form). If $L$ changes by a total derivative under $t$-translation, the conserved quantity is modified accordingly (Level A; src: [D02-B21]; [D02-B22]; [D02-B9]).
- **Space translation** $\mathbf{r}\to\mathbf{r}+\boldsymbol{\epsilon}$: invariance of $L$ under rigid translations gives conservation of total linear momentum $\mathbf{P}$ (Level A; src: [D02-B21]; [D02-B22]).
- **Rotation** $\mathbf{r}\to R(\epsilon)\mathbf{r}$: invariance under rotations about an axis gives conservation of angular momentum about that axis; for isotropic systems all three components are conserved, and their brackets close as $\mathfrak{so}(3)$ — the Lie-algebra structure of rotations (Level A; src: [D02-B21]; [D02-B29]).
- **Galilean boost** $\mathbf{r}\to\mathbf{r}+\mathbf{V}t$: gives the conserved quantity $M\mathbf{R}_{\rm cm}-\mathbf{P}t$ — the statement that the center of mass moves uniformly (Level A; src: [D02-B29]; Sudarshan–Mukunda's treatment).
- **Internal symmetries:** cyclic coordinates (§5.2.5) are the simplest case — translation in $q^i$ gives $p_i$ conserved; this includes angular coordinates ($\varphi$ cyclic ⇒ $p_\varphi=L_z$ conserved for central forces) (Level A; src: [D02-B21]).

### 5.5.3 Noether charges and momentum maps

Collecting the charges for a symmetry group $G$ of dimension $r$ yields $r$ conserved functions $J_1,\dots,J_r$ — the components of the momentum map. Their mutual Poisson brackets reproduce the Lie algebra structure: $\{J_a,J_b\}=c_{ab}^{\phantom{ab}c}J_c$ with $c_{ab}^{\phantom{ab}c}$ the structure constants of $\mathfrak{g}$ (Level A; src: [D02-B31]; [D02-B32]). This is why angular momentum components fail to commute: $\{L_x,L_y\}=L_z$ — they generate rotations *of each other*. When the symmetry group is abelian ($c_{ab}^c=0$), all charges are in involution and can serve as action variables (Level A; src: [D02-B40]; [D02-B32]).

### 5.5.4 Limitations

- **Discrete symmetries** (parity, time reversal, lattice translations) do not generate conserved quantities via Noether's theorem — they yield selection rules and spectral constraints instead (Level A; src: [D02-B9]; → D20 for the quantum version).
- **Approximate symmetries** yield approximately conserved quantities with bounded drift — the adiabatic-invariant connection (§5.8.5, §10.4.3) (Level A; src: Landau–Lifshitz [D02-B22]).
- **Dissipative systems** have no action principle and hence no Noether charges in the strict sense; energy is *not* conserved for $L=T-V$ with friction (Rayleigh dissipation lies outside the variational framework; §10.8.3) (Level A; src: [D02-B31]; [D02-B21]).
- **Non-Noether conservation laws** exist — constants of motion not associated with any symmetry (e.g., certain hidden symmetries; §10.8.5, Level C pending §10.8.5 development).
- **Field-theoretic subtlety:** for local (gauge) symmetries, Noether's theorem yields *identities* (Bianchi-type) rather than conservation laws unless boundary terms are controlled — the origin of gauge-theory subtleties (Level A; src: [D02-B9]; → D21).

### 5.5.5 Connection to gauge theories

Noether's second theorem (1918, same paper): invariance under a *local* (gauge) symmetry group depending on arbitrary functions yields *differential identities* among the field equations, not independent conservation laws. This is the classical root of gauge redundancy: the "conservation law" associated with gauge symmetry is automatically satisfied (Level A; src: [D02-B9]; → D21). In mechanics the analogue is the Lagrangian gauge freedom of §5.2.4 — different $L$'s, same physics — and the Dirac constraints of §3.6, which are the Hamiltonian shadow of gauge symmetry (Level A; src: [D02-B10]; [D02-B11]).

## 5.6 Canonical transformations

### 5.6.1 Definition: symplectic maps

A transformation $(q,p)\mapsto(Q,P)$ on phase space is **canonical** if it preserves the fundamental Poisson brackets:
$$\{Q^i,Q^j\}_{q,p}=0,\qquad \{P_i,P_j\}_{q,p}=0,\qquad \{Q^i,P_j\}_{q,p}=\delta^i_j,\tag{CT}$$
or equivalently preserves the symplectic form $\omega=dq^i\wedge dp_i=dQ^i\wedge dP_i$. Canonical transformations form an infinite-dimensional group — the **symplectic group** of canonical diffeomorphisms — vastly larger than point transformations $Q=Q(q)$ (Level A; src: [D02-B21]; [D02-B31]; [D02-B39]).

**Why they matter.** Hamilton's equations retain their form in any canonical coordinates: $\dot Q^i=\partial K/\partial P_i$, $\dot P_i=-\partial K/\partial Q^i$ with $K$ the transformed Hamiltonian. Thus canonical transformations are the *changes of variables* of Hamiltonian mechanics — the tool for simplifying $H$ (separating variables, removing periodic terms, normal forms) without leaving the Hamiltonian framework (Level A; src: [D02-B21]; [D02-B31]).

### 5.6.2 Generating functions F₁–F₄

Every (local) canonical transformation derives from a **generating function** — a function of *mixed* old/new variables whose differential encodes the transformation. The four standard types (Level A; src: [D02-B21]; [D02-B31]; [D02-B55]):

- **Type 1:** $F_1(q,Q,t)$: $p_i=\partial F_1/\partial q^i$, $P_i=-\partial F_1/\partial Q^i$, $K=H+\partial F_1/\partial t$.
- **Type 2:** $F_2(q,P,t)$: $p_i=\partial F_2/\partial q^i$, $Q^i=\partial F_2/\partial P_i$, $K=H+\partial F_2/\partial t$.
- **Type 3:** $F_3(p,Q,t)$: $q^i=-\partial F_3/\partial p_i$, $P_i=-\partial F_3/\partial Q^i$, $K=H+\partial F_3/\partial t$.
- **Type 4:** $F_4(p,P,t)$: $q^i=-\partial F_4/\partial p_i$, $Q^i=\partial F_4/\partial P_i$, $K=H+\partial F_4/\partial t$.

Each type exists only where the relevant mixed-variable Hessian is nonsingular (e.g., type 2 requires $\det(\partial^2 F_2/\partial q^i\partial P_j)\neq0$); globally one patches types — the generating-function atlas on Lagrangian submanifolds (§4.3.6, Weinstein 1971 [D02-B50]) (Level A; src: [D02-B31]; [D02-B50]).

The type-2 function is the workhorse: $F_2(q,P)$ generates a canonical transformation to mixed coordinates $(q,P)$ — old coordinates, new momenta — exactly the variables in which separation of variables and perturbation theory operate (§5.7, §10.1) (Level A; src: [D02-B21]; [D02-B43]).

### 5.6.3 How canonical transformations simplify Hamiltonians

The strategy: choose $F$ so that the new Hamiltonian $K(Q,P)$ is *simpler* than $H(q,p)$ — fewer coordinates, separated variables, or time-independent form. Canonical transformations cannot change the *physics* (they are relabelings), but they can expose structure: cyclic coordinates reveal conserved momenta; action–angle variables (§5.8) trivialize integrable Hamiltonians to $K=H(I)$ with $\dot\varphi_i=\partial H/\partial I_i$ (Level A; src: [D02-B21]; [D02-B31]; [D02-B40]). The art is finding the right $F$ — historically done by ansatz (separation of variables) or by perturbative construction (§10.1) (Level A; src: [D02-B43]; [D02-B18]).

### 5.6.4 Extended generating functions; contact transformations

In extended phase space $(q,p,t,-H)$, canonical transformations may mix $t$ with the other variables — **contact transformations** — preserving the contact form $pdq-Hdt$ rather than the symplectic form alone. They include time rescalings and the addition of a total time derivative to $H$; the covariant formulation is the natural arena for relativistic and field-theoretic mechanics (Level A; src: [D02-B21]; [D02-B31]; → D17/D21).

### 5.6.5 Inverse and composition

Canonical transformations form a group: the inverse of a canonical transformation is canonical (generated by $-F$ with arguments swapped), and the composition of two canonical transformations is canonical — generated by a *composite* generating function constructed by eliminating intermediate variables (a Legendre-transform-type operation on the generating functions) (Level A; src: [D02-B21]; [D02-B31]). The group structure underlies the Lie-series formulation of perturbation theory: a canonical transformation generated by $G$ exponentiated as $e^{\epsilon\{\cdot,G\}}$ is an *infinitesimal* canonical transformation — the seed of Deprit's method (§10.1.1) (Level A; src: [D02-B18]; [D02-B19]; [D02-B43]).

## 5.7 Hamilton–Jacobi equation

### 5.7.1 Derivation

Hamilton's program (§5.3.3): find a function $S(q,\alpha,t)$ whose differential generates the motion. Requiring the transformation to constants $(\alpha_i,\beta_i)$ to be canonical with $K=0$ (so the new variables are *constants* — the ultimate simplification) yields, from the type-2 generating function relations $p_i=\partial S/\partial q^i$ and $K=H+\partial S/\partial t=0$:
$$\frac{\partial S}{\partial t}+H\left(q^1,\dots,q^n,\frac{\partial S}{\partial q^1},\dots,\frac{\partial S}{\partial q^n},t\right)=0.\tag{HJ}$$
This is the **Hamilton–Jacobi equation** — a first-order PDE for $S$ (Level A; src: Hamilton 1833–35 [D02-B3, B4]; Jacobi 1866 [D02-B5]; [D02-B21]; [D02-B55]).

The logic: if $S$ solves (HJ), then $p_i=\partial S/\partial q^i$ defines a *complete integral* whose level sets foliate phase space by invariant tori; trajectories are recovered algebraically via $\beta_i=\partial S/\partial\alpha_i$ (with sign) — no ODE integration needed (Level A; src: [D02-B5]; [D02-B21]).

### 5.7.2 Complete integral and separation constants

A **complete integral** of (HJ) is a solution $S(q,\alpha_1,\dots,\alpha_n,t)$ depending on $n$ independent constants $\alpha_i$ such that
$$\det\left(\frac{\partial^2 S}{\partial q^i\,\partial\alpha_j}\right)\neq0,$$
i.e., the map $(q,\partial_q S)\mapsto\alpha$ is locally invertible — the constants genuinely label distinct solutions (Level A; src: Jacobi 1866 [D02-B5]; [D02-B21]; [D02-B55]). The $\alpha_i$ are the new momenta (constants of the motion); their conjugate variables $\beta_i$ are constants of the *coordinates*, fixed by initial conditions. The completeness condition is what fails at **caustics** — points where the projection of the Lagrangian submanifold $\{(q,\partial_q S)\}$ to $Q$ degenerates; there the HJ description must be patched (Level A; src: [D02-B21]; [D02-B50]; → D20 for the WKB analogue).

### 5.7.3 Hamilton's characteristic function W

For **time-independent** $H(q,p)$, separate $S=W(q,\alpha)+E\,t$ (taking $\alpha_n=E$ or an independent energy constant). Then (HJ) reduces to the **characteristic equation**
$$H\left(q,\frac{\partial W}{\partial q}\right)=E,\tag{HJc}$$
a first-order PDE for Hamilton's characteristic function $W$ — the time-independent principal function, equal to the abbreviated action along the path (§5.1.2; Level A; src: [D02-B5]; [D02-B21]). The conjugate momenta are $\alpha_i=\partial W/\partial\beta_i$ relations via the complete-integral structure of $W(q,\alpha)$; the trajectory is recovered from $\partial W/\partial\alpha_i=t-t_i$ (Level A; src: [D02-B21]; [D02-B55]).

### 5.7.4 Separation of variables

The practical route to a complete integral: seek coordinates in which (HJc) separates as a sum of single-variable functions,
$$W(q,\alpha)=\sum_i W_i(q^i;\alpha_1,\dots,\alpha_i),\qquad H=\sum_i h_i(q^i,W_i',\alpha),$$
reducing the PDE to $n$ ODEs (quadratures) — one per degree of freedom (Level A; src: Jacobi 1866 [D02-B5]; [D02-B21]; [D02-B55]). The conditions for separability are restrictive: they require the Hamiltonian to admit $n$ independent constants in involution — i.e., integrability (Level A; src: [D02-B40]; §5.8.3). Not every integrable system separates in *known* coordinates; the classification of separable systems is the **Stackel problem** (§5.7.5, §10.5.3) (Level A; src: [D02-B40]; [D02-B41]).

### 5.7.5 Orthogonal curvilinear coordinates; Stackel systems

For a natural Hamiltonian $H=\frac{1}{2m}g^{ij}p_ip_j+V(q)$ in **orthogonal curvilinear coordinates** ($g_{ij}=h_i^2\delta_{ij}$ diagonal), (HJc) separates when the potential satisfies the **Stackel condition** — essentially that $V$ be a sum of single-coordinate terms in the scaled variables. The eleven orthogonal coordinate systems in which the Laplacian separates (Cartesian, cylindrical, spherical, ellipsoidal, etc.) yield the classical separable mechanical systems: harmonic oscillator, Kepler, and the Euler–Poinsot top among them (Level A; src: [D02-B5]; [D02-B21]; [D02-B40]). Stackel systems are the maximally separable class; more general separability (additive, multiplicative, subgroup separation) is classified in the modern literature (Level A; src: [D02-B40]; [D02-B41]).

### 5.7.6 Connection to quantum mechanics

Setting $S\to i\hbar\ln\psi$ in (HJ) and expanding in powers of $\hbar$ yields the **WKB approximation** to the Schrödinger equation; the classical trajectories are the characteristics of the quantum wave equation, and the Bohr–Sommerfeld quantization condition $\oint p\,dq=(k+\tfrac12)h$ emerges from single-valuedness of $\psi$ (Level A as formal correspondence; full WKB justification → D20; src: [D02-B5]; [D02-B21]; [D02-B22]). The HJ equation is thus the classical backbone of semiclassical quantum mechanics — the $\hbar\to0$ limit of quantum theory is Hamilton–Jacobi theory (Level A; src: [D02-B21]; [D02-B22]; → D20).

---

## Worked Example 5.3 — Harmonic oscillator via Hamilton–Jacobi

We solve the one-dimensional harmonic oscillator by separation of variables in the HJ equation, computing the action variable explicitly.

**System.** $H=\frac{p^2}{2m}+\frac12 m\omega^2x^2$, $m=0.500\,\mathrm{kg}$, $\omega=4.00\,\mathrm{rad/s}$ (i.e., $\omega^2=16.0\,\mathrm{s^{-2}}$).

**HJ equation.** $\partial S/\partial t+\frac{1}{2m}(\partial S/\partial x)^2+\frac12 m\omega^2x^2=0$. Separate $S=W(x,E)+Et$:
$$\frac{dW}{dx}=p=\pm\sqrt{2m(E-\tfrac12 m\omega^2x^2)}=\pm\sqrt{2mE-m^2\omega^2x^2}.$$
Integrate over a full period (turning points $x=\pm A$, $A=\sqrt{2E/(m\omega^2)}$):
$$J=\oint p\,dx=\int_{-A}^{A}\sqrt{2mE-m^2\omega^2x^2}\,dx\cdot 2\ (\text{round trip}).$$
Standard integral: $\oint p\,dx=\pi\cdot(2E/\omega)=2\pi E/\omega$. Let us verify by direct computation: write $p=m\omega\sqrt{A^2-x^2}$ with $A=\sqrt{2E/(m\omega^2)}$; then $\int_{-A}^{A}m\omega\sqrt{A^2-x^2}dx=m\omega\cdot\frac{\pi A^2}{2}=\frac{\pi m\omega}{2}\cdot\frac{2E}{m\omega^2}=\frac{\pi E}{\omega}$; doubled for the return trip gives $J=\frac{2\pi E}{\omega}$.

**Numerical.** For amplitude $A=0.0500\,\mathrm{m}$: $E=\frac12 m\omega^2A^2=\frac12(0.500)(16.0)(0.0025)=0.0100\,\mathrm{J}$. Then
$$J=\frac{2\pi(0.0100)}{4.00}=0.01571\,\mathrm{J\cdot s}.$$
**Unit check:** $[E/\omega]=\mathrm{J}/(\mathrm{rad/s})=\mathrm{J\cdot s}$ (radian dimensionless) = action ✓. Also $J=\pi m\omega A^2=\pi(0.500)(4.00)(0.0025)=0.015708\,\mathrm{J\cdot s}$ — identical, since $E=\frac12m\omega^2A^2$ gives $2\pi E/\omega=\pi m\omega A^2$ ✓.

**Frequency.** $\omega_J=dE/dJ=\omega=4.00\,\mathrm{rad/s}$ — amplitude-independent, as expected for the harmonic oscillator (Level A; src: [D02-B21]; [D02-B22]). This is the computation that generalizes to $n$ dimensions and underlies Bohr–Sommerfeld quantization $J=(k+\frac12)h$ (→ D20; Level A; src: [D02-B5]).

---

## Figure 5.2 — Schematic: Hamilton–Jacobi characteristic curves and wavefronts

**Description for the plate/figure file.** A two-panel figure. *Left panel:* configuration space $Q$ (drawn as a 2D plane) with a family of **wavefronts** — level curves of Hamilton's characteristic function $W(q,\alpha)=\text{const}$ — drawn as nested closed curves around a stable equilibrium, and a set of orthogonal **characteristic curves** (rays/trajectories) crossing them at right angles; the rays are the classical paths, the wavefronts are surfaces of constant action; caustics marked where neighboring rays cross (the boundary of the region covered by a single complete integral). *Right panel:* the corresponding phase-space picture — a 2-torus foliated by invariant tori labeled by action $I$, with angle $\varphi$ running around each torus; caption notes that HJ theory builds the foliation by wavefronts in $Q$ while action–angle theory builds it directly in phase space, and the two are related by the Legendre transform $p_i=\partial W/\partial q^i$. Intended to connect the PDE picture (HJ) with the geometric picture (tori), which is the conceptual bridge to §5.8.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-05.md (Part 5 §§5.5–5.7)
VERSION:              1.4
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 5 §5.5 Noether's theorem — Lagrangian form (δL=dΛ/dt ⇒
      I=pᵢηⁱ−Λ conserved), Hamiltonian form ({G,H}=0 ⇒ Ġ=0),
      geometric/momentum-map form; examples time/space/rotation/
      boost/cyclic; Noether charges & Lie-algebra brackets
      {J_a,J_b}=c^c_ab J_c; limitations (discrete, approximate,
      dissipative, non-Noether, local/gauge); gauge-theory link
      (Noether's second theorem → D21)
  Part 5 §5.6 Canonical transformations — definition via preserved
      fundamental brackets {Qⁱ,Qʲ}=0, {Pᵢ,Pⱼ}=0, {Qⁱ,Pⱼ}=δⁱⱼ;
      symplectic-group structure; generating functions F1–F4 with
      explicit relations (type-2 mixed variables q,P); simplification
      strategy; extended/contact transformations; inverse &
      composition; Lie-series seed for Deprit method
  Part 5 §5.7 Hamilton–Jacobi equation — derivation ∂S/∂t+
      H(q,∂S/∂q,t)=0; complete integral & nondegeneracy
      det(∂²S/∂q∂α)≠0; characteristic function W(q,α) with
      H(q,∂W/∂q)=E; separation of variables; orthogonal curvilinear
      coordinates & Stackel systems; caustics; WKB/Bohr–Sommerfeld
      quantum link → D20
REMAINING SECTIONS:    Part 5 §5.8 action–angle variables (I_i=∮p dq,
                       φ_i, ω_i=∂H/∂I_i, Liouville–Arnold, resonances,
                       adiabatic invariance, construction via W) and
                       §5.9 equation catalog; Parts 6–15 per TOC.
APPROXIMATE WORD COUNT: ~25,633 cumulative (~38% of 75,000 target)
SOURCES CONSULTED:     Noether 1918; Hamilton 1833–35; Jacobi 1866;
                       Poisson 1811; Lagrange 1788; Dirac 1950/1964;
                       Ostrogradsky 1850; Liouville (1849/1855);
                       Routh 1860–77; Poincaré 1892–99; KAM originals
                       (Kolmogorov 1954; Arnold 1963; Moser 1962);
                       Hori 1966; Deprit 1969; Whittaker 1937;
                       Goldstein–Poole–Safko 2002; Landau–Lifshitz 1976;
                       Arnold 1989; Abraham–Marsden 1978; Marsden–Ratiu
                       1999; Gelfand–Fomin 2000; Sudarthan–Mukunda
                       1974; Hand–Finch 1998; Fasano–Marmi 2006;
                       Cushman–Bates 1997; McDuff–Salamon 1998;
                       Lichtenberg–Lieberman 1992; Weinstein 1971;
                       Lanczos 1970; plan/BIBLIOGRAPHY.md [D02-B1–B55]
EQUATIONS DOCUMENTED:  Noether Lagrangian charge I=pᵢηⁱ−Λ; Noether
                       Hamiltonian form {G,H}=0⇒Ġ=0; momentum-map
                       brackets {J_a,J_b}=c^c_ab J_c; canonical-map
                       conditions {Qⁱ,Qʲ}=0, {Pᵢ,Pⱼ}=0,
                       {Qⁱ,Pⱼ}=δⁱⱼ; generating-function relations for
                       F1(q,Q), F2(q,P), F3(p,Q), F4(p,P) with
                       K=H+∂F/∂t; Hamilton–Jacobi equation
                       ∂S/∂t+H(q,∂S/∂q,t)=0; complete-integral
                       nondegeneracy det(∂²S/∂qⁱ∂αⱼ)≠0; characteristic
                       equation H(q,∂W/∂q)=E; action variable
                       J=∮p dq=2πE/ω (oscillator worked example)
IMPORTANT CONCEPTS ESTABLISHED: symmetry↔conservation correspondence
                       (three equivalent forms); Noether charges as
                       momentum-map components; Lie-algebra structure of
                       charges; limitations of Noether's theorem;
                       Noether's second theorem & gauge theories;
                       canonical transformations as symplectic maps;
                       F1–F4 generating functions & mixed variables;
                       contact/extended transformations; HJ equation &
                       complete integrals; separation constants αᵢ;
                       characteristic function W; Stackel separability;
                       caustics & WKB connection
CROSS-REFERENCES CREATED: D01, D03, D04, D11 (gauge), D16/D17
                       (relativity/contact), D20 (quantization, WKB,
                       Bohr–Sommerfeld), D21 (gauge theory, field
                       Noether), D31/D35 (celestial separability),
                       D42 (canonical perturbation numerics), D49
                       (KAM/chaos boundary)
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried); non-Noether conservation laws deferred
                       to §10.8.5; Stackel classification details → §10.5.3.
KNOWN ERRORS REQUIRING REVIEW: none new. Bibliography note: Liouville
                       volume-theorem primary attribution (1838) —
                       carried flag from Inst-04 for Part 15 audit.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-06.md — Part 5
                       §§5.8–5.9 COMPLETE then open Part 6. §5.8:
                       action variables I_i=∮p_i dq^i over independent
                       cycles; angle variables φ_i canonical conjugates;
                       ω_i=∂H/∂I_i; Liouville–Arnold theorem (statement
                       + hypotheses: n independent involutive integrals
                       ⇒ motion on Lagrangian torus T^n); resonance
                       conditions k·ω=0; adiabatic invariance
                       (Born–Einstein 1916 result — action variables are
                       adiabatic invariants); construction of angle
                       variables via Hamilton's characteristic function
                       W; §5.9 equation catalog: table of all fundamental
                       equations (EL, Hamilton, Legendre, Poisson,
                       Liouville, Noether, HJ, action–angle, canonical
                       transformations, Dirac–Bergmann) with symbols,
                       units, assumptions, validity domains, limits.
                       Include ≥1 worked example (suggest Kepler
                       action variables I_r=−GMm/√(−2E), I_θ=L,
                       I_φ=L_z with numbers, or pendulum small-oscillation
                       I=E/ω) and ≥1 textual figure (action–angle torus
                       or HJ wavefronts already used Fig 5.2 — use a
                       resonance web / torus foliation figure).
```
