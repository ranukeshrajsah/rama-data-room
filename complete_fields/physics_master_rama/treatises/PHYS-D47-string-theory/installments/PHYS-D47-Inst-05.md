---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-05.md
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
actual_word_count: "4,776 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of ~12 (Part 5 §§5.1–5.10)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–4 of this treatise; classical field theory and general relativity at the level of supergravity actions; differential geometry (forms, bundles, characteristic classes)"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Classical field theory, supergravity actions, differential forms, characteristic classes, anomaly polynomials"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al."
secondary_sources: "Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al."
known_limitations: "Installments 6–12 pending; Parts 6–15 pending"
next_installment: "PHYS-D47-Inst-06.md (Part 6 §§6.1–6.6 — Theoretical frameworks I)"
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
ACTUAL WORD COUNT:      4,776 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of ~12 (Part 5 §§5.1–5.10)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–4 of this treatise; classical field theory and general relativity at the level of supergravity actions; differential geometry (forms, bundles, characteristic classes)
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Classical field theory, supergravity actions, differential forms, characteristic classes, anomaly polynomials
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al.
SECONDARY SOURCES:      Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al.
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 6–15 pending
NEXT INSTALLMENT:       PHYS-D47-Inst-06.md (Part 6 §§6.1–6.6 — Theoretical frameworks I)
```

**Installment:** 05 · **Parts covered:** Part 5 §§5.1–5.10 · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 4 developed the mathematical machinery; Part 5 collects the *physical laws* — the equations that define string theory's dynamics, consistency conditions, and dualities. The organizing principle is that string theory is not a single theory but a web of equations linked by dualities (§6.6 frameworks, §3.6 concepts). This installment states each law precisely, notes its derivation status, and — where the equation is central — provides a worked example or explicit unit check. Equation numbers are informal (E5.x.y) for reference in Part 13.

## 5.1 The Nambu–Goto and Polyakov actions

### 5.1.1 Nambu–Goto action

The **Nambu–Goto action** [D47-B2][D47-B3] is the worldsheet area of the string embedded in target spacetime:

$$S_{\rm NG} = -T \int d^2\sigma\, \sqrt{-\det(\partial_a X^\mu \partial_b X^\nu g_{\mu\nu}(X))} = -T \int d^2\sigma\, \sqrt{-\det h_{ab}},$$

where $h_{ab} = \partial_a X^\mu \partial_b X^\nu g_{\mu\nu}$ is the induced worldsheet metric, $T = 1/(2\pi\alpha')$ is the string tension, and $\alpha' = \ell_s^2$ is the Regge slope parameter (§3.1). The action is reparametrization-invariant (worldsheet diffeomorphism invariance) but not manifestly Weyl-invariant because the metric is induced, not independent (Level B; [D47-B42][D47-B44]).

### 5.1.2 Polyakov action and Weyl invariance

The **Polyakov action** introduces an independent worldsheet metric $\gamma_{ab}$:

$$S_P = -\frac{1}{4\pi\alpha'} \int d^2\sigma\, \sqrt{-\gamma}\, \gamma^{ab} \partial_a X^\mu \partial_b X^\nu g_{\mu\nu}(X) + \frac{1}{4\pi\alpha'} \int d^2\sigma\, \epsilon^{ab} B_{\mu\nu}(X) \partial_a X^\mu \partial_b X^\nu.$$

The equations of motion for $\gamma_{ab}$ set it equal to the induced metric $h_{ab}$ (on-shell), reducing $S_P$ to $S_{\rm NG}$ (Level B). The crucial advantage is **manifest Weyl invariance**: under $\gamma_{ab} \to e^{2\omega}\gamma_{ab}$, the action is invariant classically; quantum mechanically, Weyl invariance requires the beta functions to vanish (§5.2), which is the origin of the spacetime equations of motion (§5.9). The $B$-field term is the antisymmetric tensor coupling; its field strength $H = dB$ is the NS-NS three-form flux of §5.7 (Level B; [D47-B42][D47-B44]).

### 5.1.3 Worldsheet equations of motion and conformal invariance

Varying $S_P$ with respect to $X^\mu$ gives the worldsheet EOM

$$\partial_a\left(\sqrt{-\gamma}\gamma^{ab}\partial_b X^\nu g_{\mu\nu}\right) + \sqrt{-\gamma}\gamma^{ab}\partial_a X^\rho \partial_b X^\sigma \Gamma^\nu_{\rho\sigma} g_{\mu\nu} - \frac12 \epsilon^{ab} H_{\mu\rho\sigma}\partial_a X^\rho \partial_b X^\sigma = 0,$$

which in conformal gauge $\gamma_{ab} = e^{2\phi}\eta_{ab}$ reduces to $\partial^a\partial_a X^\mu + \Gamma^\mu_{\rho\sigma}\partial_a X^\rho \partial^a X^\sigma = 0$ (Level B). The residual gauge freedom — conformal (Weyl + diffeomorphism) transformations — is the worldsheet conformal symmetry that makes the theory a 2D CFT (§4.2). Conformal invariance is the *fundamental* consistency condition: its quantum violation is measured by the beta functions $\beta^g_{\mu\nu}$, $\beta^B_{\mu\nu}$, $\beta^\Phi$ (§5.9), and setting them to zero yields the target-space equations of motion (Level B; [D47-B42][D47-B44]).

## 5.2 The string spectrum equations

### 5.2.1 The mass formula

The physical-state conditions from BRST quantization (§4.4) or light-cone gauge (§4.5) yield the **mass-shell condition**

$$\alpha' M^2 = N + \tilde N - a,$$

where $N$ ($\tilde N$) is the level of left-moving (right-moving) oscillators, and $a$ is the normal-ordering constant ($a=1$ for the bosonic string, $a=\tfrac12$ for the superstring in the NS sector, $a=0$ in the R sector). **Level matching** for closed strings requires $N = \tilde N$ (Level B; [D47-B42][D47-B43][D47-B44]).

The massless sector ($N=\tilde N=0$ for the bosonic string gives $M^2 = -a/\alpha' < 0$ — the tachyon; for the superstring with GSO projection the tachyon is removed and $M^2=0$) contains the graviton $g_{\mu\nu}$, dilaton $\Phi$, and antisymmetric tensor $B_{\mu\nu}$ for closed strings, plus gauge bosons for open strings (Level B; §3.2).

### 5.2.2 The critical dimension

The requirement of conformal/Weyl invariance — equivalently, the vanishing of the total central charge $c_{\rm tot} = 0$ or the cancellation of the conformal anomaly — fixes the critical dimension: $D=26$ for the bosonic string, $D=10$ for the superstring (Level B; worked example 3 in Inst-03). This is not an assumption but a consistency condition; non-critical strings ($D<26$ or $D<10$) exist but require a Liouville/dilaton background that breaks Poincaré invariance (§4.5.4).

### 5.2.3 The GSO projection

The **Gliozzi–Scherk–Olive (GSO) projection** [D47-B7] removes the tachyon and achieves spacetime supersymmetry by projecting onto states with even worldsheet fermion number (NS sector) and a specific chirality (R sector). The projected spectrum is supersymmetric: for every bosonic state there is a fermionic partner at the same mass level (Level B; [D47-B7][D47-B42][D47-B43]). The GSO projection is the worldsheet mechanism that produces spacetime supersymmetry — a remarkable result: supersymmetry is not imposed but *emerges* from consistency.

## 5.3 Superstring equations

### 5.3.1 RNS formulation

The **Ramond–Neveu–Schwarz (RNS) action** adds $D$ Majorana–Weyl worldsheet fermions $\psi^\mu$ to the bosonic Polyakov action:

$$S_{\rm RNS} = -\frac{1}{4\pi\alpha'} \int d^2\sigma\,\sqrt{-\gamma}\left[\gamma^{ab}\partial_a X^\mu \partial_b X_\mu - i \bar\psi^\mu \rho^a \partial_a \psi_\mu\right],$$

where $\rho^a$ are 2D Dirac matrices. The action has worldsheet supersymmetry (SUSY); after GSO projection it yields spacetime SUSY (Level B; [D47-B5][D47-B6][D47-B7][D47-B42]).

### 5.3.2 GS formulation and kappa symmetry

The **Green–Schwarz (GS) action** makes spacetime supersymmetry manifest by using $D=10$ Majorana–Weyl spinors $\theta^A$ ($A=1,2$) as worldsheet fields:

$$S_{\rm GS} = -\frac{1}{4\pi\alpha'} \int d^2\sigma\, \Pi^\mu_{+a} \Pi^{\nu\,a}_- \eta_{\mu\nu} + \text{Wess–Zumino term},$$

where $\Pi^\mu = \partial X^\mu - i\bar\theta \Gamma^\mu \partial\theta$ are supersymmetric invariants. The action has a local **kappa symmetry** — a fermionic gauge symmetry that removes half the $\theta$'s, leaving the correct 8 physical fermionic degrees of freedom (Level B; [D47-B43][D47-B44]). Kappa symmetry is the GS analog of Weyl invariance; its anomaly cancellation is the Green–Schwarz mechanism (§5.4).

### 5.3.3 The five consistent superstring theories

Consistency conditions — modular invariance, anomaly cancellation, tadpole cancellation — leave exactly five perturbatively consistent 10D superstring theories [D47-B15 context]: Type I (open+closed, $SO(32)$ gauge group), Type IIA (non-chiral closed), Type IIB (chiral closed), heterotic $SO(32)$, and heterotic $E_8\times E_8$ (Level B; §6.2). All five are related by dualities (§5.6) to a conjectural 11D theory — M-theory (§6.3).

## 5.4 Anomaly cancellation

### 5.4.1 The Green–Schwarz mechanism

In 1984, Green and Schwarz discovered that the gauge and gravitational anomalies of type I superstring theory cancel if and only if the gauge group is $SO(32)$ (or $E_8\times E_8$ for the heterotic string) [D47-B8]. The mechanism works because the anomalous diagrams factorize into a product of a "universal" anomaly factor and a group-theory factor; for the right gauge group the total anomaly vanishes identically. This was the trigger of the first superstring revolution (Level B; [D47-B8][D47-B82]).

The anomaly cancellation is deeply connected to modular invariance of the one-loop amplitude: the same factorization that makes the anomaly cancel is what makes the torus amplitude modular invariant (§4.6.3). Anomaly cancellation, tadpole cancellation, and modular invariance are three faces of the same consistency condition (Level B; [D47-B42][D47-B43]).

### 5.4.2 Factorization and the anomaly polynomial

The anomaly is computed from the 12-form polynomial $I_{12}$ built from Pontryagin classes $p_i$ and Chern classes $c_i$ of the tangent and gauge bundles. For type I, $I_{12} = X_4 \otimes X_8$ factorizes, and the Green–Schwarz term $S_{\rm GS} \sim \int B\wedge X_8$ cancels the anomaly when $X_4$ is exact — which happens for $SO(32)$ and $E_8\times E_8$ (Level B; [D47-B43][D47-B51]).

## 5.5 D-brane equations

### 5.5.1 Dirichlet boundary conditions and the DBI action

A **Dp-brane** is a $(p+1)$-dimensional object on which open strings can end with Dirichlet boundary conditions in the transverse directions. Its low-energy dynamics are governed by the **Dirac–Born–Infeld (DBI) action**

$$S_{\rm DBI} = -T_p \int d^{p+1}\xi\, e^{-\Phi} \sqrt{-\det\left(g_{ab} + B_{ab} + 2\pi\alpha' F_{ab}\right)},$$

where $T_p = 1/((2\pi)^p \alpha'^{(p+1)/2} g_s)$ is the brane tension, $g_{ab}$ and $B_{ab}$ are the pullbacks of the bulk metric and $B$-field, and $F_{ab}$ is the $U(1)$ gauge field on the brane (Level B; [D47-B14][D47-B58][D47-B60]). The DBI action is the open-string analog of the Nambu–Goto action: it is the volume of the brane worldvolume with the gauge field contributing to the induced metric.

### 5.5.2 Chern–Simons action and RR charge

D-branes couple to Ramond–Ramond (RR) fields via the **Chern–Simons action**

$$S_{\rm CS} = T_p \int_{\mathcal W_{p+1}} \sum_q C_q \wedge e^{2\pi\alpha' F + B} \wedge \sqrt{\frac{\hat A(R)}{\hat A(R_T)}},$$

where $C_q$ are the RR potentials, $F$ the brane gauge field, $B$ the NS-NS field, and $\hat A$ the Dirac genus encoding curvature corrections (Level B; [D47-B14][D47-B60]). The brane's RR charge is quantized: $\int_{\mathcal W_{p+1}} F_{p+2} \in \mathbb Z$, and the charge is classified not by de Rham cohomology but by **K-theory** — the stable classification of RR charges is $K(X)$ for type II and $KR(X)$ for type I, reflecting the non-perturbative nature of D-brane charges (Level B; [D47-B14][D47-B60]).

### 5.5.3 Open strings on branes and gauge theories

Open strings ending on a stack of $N$ coincident D-branes give rise to a $U(N)$ gauge theory on the brane worldvolume (Level B; [D47-B14][D47-B58]). This is the microscopic origin of gauge/gravity duality: a stack of $N$ D3-branes has a $U(N)$ $\mathcal N=4$ SYM theory on its worldvolume, and in the near-horizon limit this is dual to type IIB string theory on $AdS_5\times S^5$ (§5.8; Level B for the D-brane construction, Level C for the duality conjecture).

## 5.6 Duality equations

### 5.6.1 T-duality

**T-duality** [D47-B10] relates a string theory compactified on a circle of radius $R$ to one compactified on radius $\alpha'/R$: the momentum modes $p = n/R$ of the first are the winding modes $w = mR/\alpha'$ of the second. For the bosonic string on $S^1$,

$$R \leftrightarrow \frac{\alpha'}{R}, \qquad n \leftrightarrow w, \qquad g_{\mu\nu} \leftrightarrow \tilde g_{\mu\nu}$$

with the metric components transforming as $g_{xx} \to \alpha'/R^2$, $B_{x\mu} \leftrightarrow g_{x\mu}$ (Level B; [D47-B10][D47-B42]). T-duality is a *perturbative* duality — it relates weakly coupled strings to weakly coupled strings — and is proven at the worldsheet level by Buscher's path-integral derivation (gauging the shift symmetry of the circle coordinate) (Level B; [D47-B10]).

T-duality generalizes to T-folds (non-geometric backgrounds where the transition functions involve T-duality), to chains of T-dualities generating U-duality (§5.6.3), and to the mirror symmetry of Calabi–Yau manifolds (§4.1.4, §5.7) — mirror symmetry is T-duality fiberwise on the SYZ torus fibration (Level C for the SYZ conjecture's full proof; [D47-B34][D47-B35][D47-B54]).

### 5.6.2 S-duality

**S-duality** relates a theory at coupling $g_s$ to one at coupling $1/g_s$, exchanging electric and magnetic degrees of freedom. For type IIB string theory, S-duality is the $SL(2,\mathbb Z)$ symmetry of the axio-dilaton $\tau = C_0 + i e^{-\Phi}$:

$$\tau \to \frac{a\tau + b}{c\tau + d}, \qquad \begin{pmatrix}a&b\\c&d\end{pmatrix} \in SL(2,\mathbb Z),$$

which sends $g_s = e^{\phi} \to 1/g_s$ under $S: \tau\to -1/\tau$ and shifts the axion under $T: \tau\to\tau+1$ (Level B; [D47-B11][D47-B12][D47-B13]). S-duality is a *non-perturbative* duality — it relates strong to weak coupling — and its evidence comes from the Montonen–Olive conjecture in gauge theory [D47-B11], Seiberg–Witten theory [D47-B12], and the consistency of type IIB amplitudes under $SL(2,\mathbb Z)$ (Level B/C; [D47-B13][D47-B44]).

### 5.6.3 U-duality and the duality web

**U-duality** is the combination of T- and S-dualities acting on the toroidal compactification of M-theory or type II strings; for compactification on $T^d$, the U-duality group is $E_{d(d)}(\mathbb Z)$ (the exceptional group of the appropriate dimension) (Level B; [D47-B15][D47-B44]). The **duality web** — the network of T-, S-, and U-dualities connecting the five superstring theories and 11D supergravity — is the central organizing principle of non-perturbative string theory (Level B as a web of conjectured dualities; Level C for individual links, which are supported by overwhelming but not complete evidence; see Figure 2 in Inst-02).

## 5.7 Compactification equations

### 5.7.1 Kaluza–Klein reduction

**Kaluza–Klein reduction** decomposes a $D$-dimensional field into Kaluza–Klein modes on a compact internal manifold $M$ of dimension $d = D - D_{\rm eff}$. For a scalar field $\phi$, the expansion $\phi(x,y) = \sum_n \phi_n(x) Y_n(y)$ with $Y_n$ eigenfunctions of the Laplacian on $M$ yields an effective $D_{\rm eff}$-dimensional theory with a tower of massive modes of mass $m_n^2 = \lambda_n / R^2$ (for a circle of radius $R$) plus massless zero modes (Level B; [D47-B42][D47-B44]). The zero modes include the graviton, gauge fields (from isometries of $M$), and scalars (moduli) — the low-energy effective theory.

### 5.7.2 Calabi–Yau conditions

For $\mathcal N=1$ supersymmetry in 4D, the internal manifold must be a **Calabi–Yau threefold**: a compact Kähler manifold with vanishing first Chern class $c_1(M) = 0$, equivalently Ricci-flat Kähler metric with $SU(3)$ holonomy (Yau's theorem [D47-B99]; Level B). The conditions are $R_{i\bar\jmath} = 0$ (Ricci-flatness), $J$ Kähler form closed ($dJ=0$), and a nowhere-vanishing holomorphic $(3,0)$-form $\Omega$ (Level B; [D47-B9][D47-B44]). These conditions ensure that the supersymmetry variations of the gravitino vanish, preserving $\mathcal N=1$ SUSY in 4D (Level B; [D47-B9]).

### 5.7.3 Flux quantization and the GVW superpotential

Flux compactifications turn on background field strengths $H_3$ (NS-NS) and $F_p$ (RR) through the internal manifold, quantized as $\int_{\Sigma_p} F_p \in \mathbb Z$ and $\int_{\Sigma_3} H_3 \in \mathbb Z$ (Level B; Dirac quantization). The fluxes generate the **Gukov–Vafa–Witten superpotential** [D47-B89]

$$W_{\rm GVW} = \int_M \Omega \wedge (F_3 - \tau H_3) + \text{corrections},$$

which depends on complex-structure moduli and the axio-dilaton $\tau$ but not on Kähler moduli (Level B; §4.11.2). The critical points of $W_{\rm GVW}$ stabilize the complex-structure sector at exponentially many discrete points — the landscape of vacua (§6.10).

### 5.7.4 Moduli stabilization: KKLT and the scalar potential

The **KKLT mechanism** [D47-B19] stabilizes all moduli in two stages: fluxes fix complex-structure moduli and axio-dilaton via $W_{\rm GVW}$, producing a supersymmetric AdS$_4$ vacuum; non-perturbative effects ($W \supset A e^{-aT}$ from gaugino condensation or instantons) then fix the Kähler moduli, and an anti-D3-brane uplift produces a metastable de Sitter vacuum (Level C; the de Sitter uplift's consistency with swampland conjectures is contested — §12.5). The 4D $\mathcal N=1$ supergravity scalar potential governing this is

$$V = e^{K/M_{\rm Pl}^2}\left(K^{i\bar\jmath}D_iW\overline{D_jW} - \frac{3}{M_{\rm Pl}^2}|W|^2\right) + \frac12 {\rm Re}(f_{ab})^{-1}D^aD^b$$

(Level B; [D47-B51][D47-B53]; §4.11.1). The no-scale structure ensures the potential vanishes along certain directions at tree level, allowing the two-stage stabilization.

## 5.8 AdS/CFT equations

### 5.8.1 The Maldacena conjecture

The **AdS/CFT correspondence** [D47-B20][D47-B21][D47-B22] conjectures that type IIB string theory on $AdS_5 \times S^5$ (with $N$ units of RR 5-form flux) is dual to $\mathcal N=4$ $SU(N)$ super-Yang–Mills theory on the 4D boundary. The precise statement: the string theory partition function on $AdS_5\times S^5$ with boundary conditions $\phi_0$ equals the CFT generating functional $\langle e^{\int \phi_0 \mathcal O}\rangle$ (Level C for the full conjecture; Level B for the supergravity limit and for the matching of spectra and correlation functions in the large-$N$, large-$\lambda$ limit; [D47-B20][D47-B23][D47-B50]).

### 5.8.2 The 't Hooft limit and planar expansion

The duality is most precise in the **'t Hooft limit** [D47-B88]: $N\to\infty$ with $\lambda = g_{\rm YM}^2 N$ fixed. In this limit, only planar (genus-zero) Feynman diagrams survive on the gauge-theory side, and the string theory side reduces to classical supergravity when $\lambda \gg 1$ (since $g_s = \lambda/(4\pi N) \to 0$ and $\ell_s/R \sim \lambda^{-1/4} \to 0$). The double expansion is

$$\text{CFT: } \sum_{g=0}^\infty N^{-2g} F_g(\lambda), \qquad \text{String: } \sum_{g=0}^\infty g_s^{2g-2} \mathcal A_g(\alpha'/R^2)$$

with the identification $N^2 \sim 1/G_N$ and $\lambda \sim (R/\ell_s)^4$ (Level B; [D47-B20][D47-B23]).

### 5.8.3 The holographic dictionary

The dictionary maps bulk fields to boundary operators: a bulk field $\phi$ of mass $m$ dual to a boundary operator $\mathcal O$ of dimension $\Delta$ via $m^2 \ell^2 = \Delta(\Delta - d)$ for $AdS_{d+1}$; the boundary value $\phi_0$ is the source for $\mathcal O$; the on-shell bulk action is the generating functional; the bulk stress tensor is dual to the boundary stress tensor (Level B for the classical dictionary; Level C for quantum corrections; [D47-B23][D47-B50][D47-B64]).

### 5.8.4 The Ryu–Takayanagi formula and islands

The entanglement entropy of a boundary region $A$ is given by the **Ryu–Takayanagi formula** [D47-B30]

$$S_A = \frac{\mathrm{Area}(\gamma_A)}{4G_N},$$

with $\gamma_A$ the minimal-area bulk surface homologous to $A$; the covariant generalization uses extremal surfaces [D47-B31]. The quantum refinement is the **quantum extremal surface (QES) formula** [D47-B26][D47-B93][D47-B94]:

$$S_A = \min_{\gamma_A}\left[\frac{\mathrm{Area}(\gamma_A)}{4G_N} + S_{\rm bulk}(\gamma_A)\right].$$

For an evaporating black hole, the QES formula produces the **island formula**: after the Page time, the entanglement entropy of the Hawking radiation includes a contribution from an "island" region inside the black hole, yielding the Page curve — entropy rising then falling — rather than monotonic growth (Level B for the formula; Level C/D for whether it fully resolves the information paradox; §12.6). The **Page curve** itself is the expected entropy profile $S(t)$ of Hawking radiation: rising linearly during evaporation, peaking at the Page time $t_{\rm Page} \sim M^2$ (in Planck units), then falling to zero as the black hole evaporates (Level B for the definition; Level C for the island derivation's completeness).

## 5.9 Effective action equations

### 5.9.1 The 10D/11D supergravity actions

The low-energy effective actions of string theory are supergravity theories. The **10D type II supergravity** action (in string frame) is schematically

$$S = \frac{1}{2\kappa_{10}^2}\int d^{10}x \sqrt{-G}\, e^{-2\Phi}\left(R + 4(\partial\Phi)^2 - \frac{1}{12}H^2\right) + \text{RR terms} + \text{fermions},$$

and the **11D supergravity** action (M-theory's low-energy limit) is

$$S_{11} = \frac{1}{2\kappa_{11}^2}\int d^{11}x \sqrt{-g}\left(R - \frac{1}{2\cdot 4!}F_4^2\right) + \frac{1}{6}\int A_3\wedge F_4\wedge F_4,$$

where $F_4 = dA_3$ is the M-theory 4-form field strength (Level B; [D47-B44][D47-B51]). These actions are obtained by requiring worldsheet conformal invariance to all orders in $\alpha'$ (giving the $\alpha'$-corrected effective action) and are the starting point for compactification (§5.7) and holography (§5.8).

### 5.9.2 The beta functions and spacetime equations of motion

The vanishing of the worldsheet beta functions — the condition for conformal invariance at the quantum level — yields the target-space equations of motion. To lowest order in $\alpha'$:

$$\beta^g_{\mu\nu} = \alpha' R_{\mu\nu} + 2\alpha'\nabla_\mu\nabla_\nu\Phi - \frac{\alpha'}{4}H_{\mu\rho\sigma}H_\nu^{\ \rho\sigma} + \mathcal O(\alpha'^2) = 0,$$

$$\beta^B_{\mu\nu} = -\alpha'\nabla^\rho H_{\rho\mu\nu} + 2\alpha'\nabla^\rho\Phi H_{\rho\mu\nu} + \mathcal O(\alpha'^2) = 0,$$

$$\beta^\Phi = \frac{D-26}{6\alpha'} - \alpha'\left(R + 4\nabla^2\Phi - 4(\nabla\Phi)^2 - \frac{1}{12}H^2\right) + \mathcal O(\alpha'^2) = 0.$$

For $D=26$ (bosonic) or $D=10$ (superstring), the leading term vanishes and the equations reduce to the supergravity equations of motion (Level B; [D47-B42][D47-B44]). The beta functions are the *fundamental* equations of string theory: they define which background fields $(g_{\mu\nu}, B_{\mu\nu}, \Phi)$ are consistent string vacua. Higher-order $\alpha'$ corrections are known to finite order (through $\alpha'^3$ for type II) but not completely (Level B/C; [D47-B44]).

### 5.9.3 The 4D N=1 supergravity action

The low-energy effective theory after CY compactification is 4D N=1 supergravity, whose matter sector is specified by the Kähler potential $K$, superpotential $W$, and gauge kinetic functions $f_{ab}$ (§4.11.1). The scalar potential and gauge couplings are determined by these functions, which in turn are computed from the CY geometry and fluxes (Level B; [D47-B46][D47-B51]).

## 5.10 Equation catalog

The following table collects the major equations of string theory with their symbols, units, and validity domains. (Full index in Part 13.)

| Eq | Name | Key symbols | Units | Validity |
|----|------|-------------|-------|----------|
| E5.1.1 | Nambu–Goto | $T = 1/2\pi\alpha'$, $h_{ab}$ | $T$: energy/length; $\alpha'$: length² | Classical worldsheet |
| E5.1.2 | Polyakov | $\gamma_{ab}$, $B_{\mu\nu}$ | dimensionless $\gamma$ | Classical + quantum (Weyl) |
| E5.2.1 | Mass formula | $\alpha' M^2 = N + \tilde N - a$ | $\alpha'M^2$ dimensionless | Perturbative spectrum |
| E5.2.2 | Critical dim | $c_{\rm tot} = 0 \Rightarrow D=26/10$ | $c$ dimensionless | Perturbative consistency |
| E5.3.1 | RNS action | $\psi^\mu$, $\rho^a$ | worldsheet fields | Perturbative superstring |
| E5.4.1 | GS anomaly | $I_{12} = X_4 X_8$ | characteristic classes | One-loop consistency |
| E5.5.1 | DBI action | $T_p$, $F_{ab}$ | $T_p$: energy/vol; $F$: field strength | D-brane EFT |
| E5.5.2 | CS action | $C_q$, $\hat A(R)$ | RR potentials | D-brane EFT |
| E5.6.1 | T-duality | $R \leftrightarrow \alpha'/R$ | $R$: length | Perturbative duality |
| E5.6.2 | S-duality | $\tau \to -1/\tau$ | $\tau$ dimensionless | Non-perturbative conjecture |
| E5.7.2 | CY conditions | $c_1=0$, $SU(3)$ holonomy | geometric | Compactification |
| E5.7.3 | GVW superpotential | $W = \int \Omega\wedge(F_3-\tau H_3)$ | superpotential | Flux compactification |
| E5.7.4 | KKLT potential | $V = e^K(K^{i\bar\jmath}D_iW\overline{D_jW} - 3|W|^2)$ | potential | 4D N=1 SUGRA |
| E5.8.1 | Maldacena | $Z_{\rm string} = Z_{\rm CFT}$ | partition functions | AdS/CFT conjecture |
| E5.8.2 | 't Hooft | $\lambda = g_{\rm YM}^2 N$ | dimensionless | Large-$N$ limit |
| E5.8.4 | RT formula | $S_A = \mathrm{Area}/4G_N$ | entropy | Classical bulk limit |
| E5.8.4 | QES formula | $S_A = \min[\mathrm{Area}/4G_N + S_{\rm bulk}]$ | entropy | Semiclassical bulk |
| E5.9.1 | 11D SUGRA | $F_4 = dA_3$ | field strength | M-theory EFT |
| E5.9.2 | Beta functions | $\beta^g, \beta^B, \beta^\Phi$ | RG flow | Worldsheet consistency |

## PART 5 SUMMARY

Part 5 has collected the fundamental equations of string theory: the worldsheet actions (Nambu–Goto, Polyakov, RNS, GS), the spectrum equations (mass formula, level matching, GSO projection, critical dimension), the consistency conditions (anomaly cancellation, modular invariance, tadpole cancellation), the brane dynamics (DBI, CS, RR charge quantization), the duality equations (T, S, U, mirror), the compactification equations (KK reduction, CY conditions, flux quantization, GVW superpotential, KKLT stabilization), the holographic equations (Maldacena conjecture, 't Hooft limit, dictionary, RT/QES formulas, Page curve), the effective actions (10D/11D supergravity, beta functions, 4D N=1 SUGRA), and the equation catalog. The equations are the "laws" of string theory; Part 6 will organize them into the theoretical frameworks and models that instantiate them.

## WORKED EXAMPLE 5 — The 't Hooft limit and the string coupling

**Context.** The AdS/CFT duality is most precise in the 't Hooft limit $N\to\infty$, $\lambda = g_{\rm YM}^2 N$ fixed. This example computes the string coupling and curvature radius in terms of gauge-theory parameters and checks the supergravity limit.

**Governing relations.** For $N$ D3-branes, the gauge theory is $SU(N)$ $\mathcal N=4$ SYM with 't Hooft coupling $\lambda = g_{\rm YM}^2 N$. The AdS$_5\times S^5$ radius $R$ and string coupling $g_s$ are related to $\lambda$ and $N$ by [D47-B20][D47-B23]

$$\frac{R^4}{\ell_s^4} = \lambda, \qquad g_s = \frac{\lambda}{4\pi N}, \qquad \frac{R}{\ell_P} = \frac{R}{g_s^{1/4}\ell_s} \sim N^{1/4} \lambda^{1/16}$$

where $\ell_P$ is the 10D Planck length and $\ell_s = \sqrt{\alpha'}$.

**Calculation.** Take $\lambda = 100$ (moderately strong coupling) and $N = 10^4$. Then
- $R^4/\ell_s^4 = 100 \Rightarrow R/\ell_s = 100^{1/4} = \sqrt{10} \approx 3.16$. The string length is smaller than the AdS radius by a factor $\sim 3$, so $\alpha'$ corrections are suppressed by $(\ell_s/R)^2 \sim 0.1$ — the supergravity approximation is marginally good.
- $g_s = 100/(4\pi \times 10^4) = 100/(1.257\times10^5) \approx 7.96\times10^{-4}$. The string coupling is small, so string-loop corrections ($g_s^2 \sim 6.3\times10^{-7}$) are negligible — classical supergravity is an excellent approximation.
- $R/\ell_P = N^{1/4}\lambda^{1/16} = 10 \times 100^{1/16} = 10 \times e^{\ln 100/16} = 10 \times e^{4.605/16} = 10 \times e^{0.288} = 10 \times 1.334 = 13.3$. The AdS radius is $\sim 13$ Planck lengths, so the curvature is small compared to Planck scale — the supergravity approximation is self-consistent.

**Unit check.** $\lambda = g_{\rm YM}^2 N$ is dimensionless ($g_{\rm YM}$ is dimensionless in 4D). $R^4/\ell_s^4$ is dimensionless (ratio of lengths to the fourth power). $g_s$ is dimensionless. $R/\ell_P$ is dimensionless. All quantities are dimensionless ratios — no units to check beyond confirming each is a ratio of like quantities. The numerical values are consistent: $\lambda=100$ gives $R/\ell_s \approx 3.16$, $g_s \approx 8\times10^{-4}$, $R/\ell_P \approx 13$.

**Interpretation.** The 't Hooft limit with large $\lambda$ and large $N$ makes the string theory classical (small $g_s$) and weakly curved (large $R/\ell_s$, $R/\ell_P$), so supergravity is a good approximation. This is why AdS/CFT is tractable: the strongly-coupled gauge theory maps to weakly-coupled gravity. The converse — weakly-coupled gauge theory ($\lambda \ll 1$) maps to strongly-coupled string theory — is the regime where direct computation is hard but integrability (§4.7) provides exact results. The duality thus provides a *computational* bridge between regimes that are individually intractable (Level B for the dictionary; Level C for the full conjecture).

## FIGURE DESCRIPTION 5 — The beta functions and the landscape of vacua

**Figure 5 (conceptual diagram).** A two-panel diagram. Left panel: the renormalization-group flow of the worldsheet beta functions — a schematic "flow diagram" in the space of background fields $(g_{\mu\nu}, B_{\mu\nu}, \Phi)$ with fixed points (conformal field theories) marked as zeros of $\beta^g, \beta^B, \beta^\Phi$, and arrows showing the RG flow toward/away from fixed points; the critical dimension $D=26$ or $D=10$ is the condition for the fixed points to exist in flat space. Right panel: the landscape of vacua — a schematic potential $V(\phi)$ in moduli space with exponentially many metastable minima (flux vacua) at different heights, the KKLT mechanism shown as a two-step stabilization (fluxes fix complex structure, instantons fix Kähler moduli, anti-D3 uplifts to de Sitter), and the swampland region labeled "inconsistent vacua." Caption: "The beta functions define the consistent string vacua as fixed points of the worldsheet RG flow (left); compactification with fluxes produces an exponentially large landscape of metastable vacua (right), whose consistency is constrained by swampland conjectures. Status: beta functions and flux quantization Level B; landscape statistics Level B/C; de Sitter uplift Level C/D."

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          5 (COMPLETE)
CURRENT CHAPTER:       Ch. 5 — Fundamental Laws, Principles & Equations
COMPLETED SECTIONS:    Parts 1–4 complete; Part 5 complete (§§5.1–5.10, this installment)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see TOC_AND_ALLOCATION.md)
                       Part 6 §§6.1–6.11; Part 7 §§7.1–7.9; Part 8 §§8.1–8.7;
                       Part 9 §§9.1–9.7; Part 10 §§10.1–10.10;
                       Part 11 §§11.1–11.10; Part 12 §§12.1–12.12;
                       Part 13 §§13.1–13.12; Part 14 §§14.1–14.7; Part 15 §§15.1–15.6
APPROXIMATE WORD COUNT: Inst-01 ~6,941 + Inst-02 ~8,059 + Inst-03 ~7,269 +
                       Inst-04 ~6,368 + Inst-05 ~4,776 = ~33,413 of 90,000
                       target (~37%) cumulative
SOURCES CONSULTED:     [D47-B2], [D47-B3], [D47-B5]–[D47-B15], [D47-B19]–[D47-B23],
                       [D47-B26], [D47-B30], [D47-B31], [D47-B34], [D47-B35],
                       [D47-B42]–[D47-B44], [D47-B46], [D47-B50], [D47-B51],
                       [D47-B53], [D47-B54], [D47-B58], [D47-B60], [D47-B63],
                       [D47-B64], [D47-B82], [D47-B88]–[D47-B90], [D47-B93],
                       [D47-B94], [D47-B99]
EQUATIONS DOCUMENTED:  Nambu–Goto action; Polyakov action with B-field;
                       worldsheet EOM in conformal gauge; mass formula
                       α′M² = N + Ñ − a; level matching; GSO projection;
                       RNS action; GS action with kappa symmetry; five
                       superstring theories; Green–Schwarz anomaly mechanism
                       (I₁₂ = X₄X₈); DBI action; Chern–Simons action with
                       Â(R) corrections; RR charge quantization via K-theory;
                       T-duality R ↔ α′/R; S-duality SL(2,Z) on τ; U-duality
                       E_{d(d)}(Z); KK reduction; CY conditions (c₁=0, SU(3)
                       holonomy); GVW superpotential; KKLT two-stage
                       stabilization; 10D/11D supergravity actions; beta
                       functions β^g, β^B, β^Φ; Maldacena conjecture;
                       't Hooft limit λ = g_YM²N; dictionary m²ℓ² = Δ(Δ−d);
                       RT formula; QES formula; island formula; Page curve;
                       4D N=1 SUGRA scalar potential
IMPORTANT CONCEPTS ESTABLISHED: Weyl invariance as fundamental consistency;
                       conformal invariance → beta functions → spacetime EOM;
                       tachyon removal via GSO; spacetime SUSY from worldsheet
                       SUSY; anomaly cancellation selects gauge groups;
                       D-branes as RR-charged solitons with DBI/CS dynamics;
                       K-theory classification of RR charges; T/S/U-duality
                       web; flux quantization; GVW superpotential; no-scale
                       structure; KKLT/LVS stabilization; 't Hooft limit and
                       planar expansion; holographic dictionary; RT/QES/island
                       formulas; Page curve; JT gravity matrix integral
CROSS-REFERENCES CREATED: D17 (beta functions → Einstein equations),
                       D21 (anomaly cancellation ↔ QFT anomalies), D24 (QI
                       via entanglement/islands), D26/D27 (AdS/CMT via
                       supergravity), D33 (flux vacua → cosmology), D34 (BH
                       info via Page curve), D46 (alternative QG vs string
                       landscape), D49 (chaos via MSS bound), D50 (emergence
                       via holographic RG)
UNRESOLVED RESEARCH QUESTIONS: all of Part 12; non-perturbative M-theory;
                       de Sitter consistency; island completeness; landscape
                       predictivity
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-06.md — Part 6
                       (Theoretical Frameworks & Models, §§6.1–6.11):
                       bosonic string; five superstring theories; M-theory;
                       F-theory; D-brane dynamics; gauge/gravity duality;
                       string phenomenology; extra-dimensional models
                       (ADD, RS); SYK/JT; landscape/swampland; model
                       comparison table. Estimated ~8,000–9,000 words.
INSTALLMENT PLAN STATUS: 9-installment plan extended to ~12 installments
                       (realized: ~7k words/inst); do NOT edit
                       TOC_AND_ALLOCATION mid-stream — ledger updated instead.
```
