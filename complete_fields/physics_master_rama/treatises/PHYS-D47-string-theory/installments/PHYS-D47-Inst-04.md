---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-04.md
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
actual_word_count: "6,368 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of ~12 (Part 4 §§4.7–4.12; Part 4 completes)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–3 of this treatise; Lie algebra and representation theory; integrable systems basics; general relativity at the level of asymptotically AdS geometries"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Conformal field theory, differential geometry, representation theory, integrable systems, amplitudes, random matrix theory"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al.; Arkani-Hamed & Trnka; Cachazo–He–Yuan; Kitaev; Saad–Shenker–Stanford"
secondary_sources: "Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al."
known_limitations: "Installments 5–12 pending; Parts 5–15 pending"
next_installment: "PHYS-D47-Inst-05.md (Part 5 — Fundamental laws, principles & equations, §§5.1–5.10)"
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
ACTUAL WORD COUNT:      6,368 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of ~12 (Part 4 §§4.7–4.12; Part 4 completes)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 of this treatise; Lie algebra and representation theory; integrable systems basics; general relativity at the level of asymptotically AdS geometries
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Conformal field theory, differential geometry, representation theory, integrable systems, amplitudes, random matrix theory
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al.; Arkani-Hamed & Trnka; Cachazo–He–Yuan; Kitaev; Saad–Shenker–Stanford
SECONDARY SOURCES:      Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al.
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 5–15 pending
NEXT INSTALLMENT:       PHYS-D47-Inst-05.md (Part 5 — Fundamental laws, principles & equations, §§5.1–5.10)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.7–4.12 (completion of Part 4) · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 4 (continued) — MATHEMATICAL FOUNDATIONS (second half)

The first half of Part 4 (§§4.1–4.6, Inst-03) built the worldsheet CFT and the classical amplitude formalism. This installment completes Part 4 with the six advanced mathematical pillars that carry string theory from perturbative formalism to modern research frontiers: integrable systems (the algebraic machinery behind exact results in AdS/CFT), the modern amplitudes program (amplituhedron, CHY, positive geometry), the mathematics of holography (Fefferman–Graham, Ryu–Takayanagi, replica trick, tensor networks), random matrix theory and the SYK/JT gravity connection, the effective-field-theory mathematics of flux compactification, and the numerical conformal bootstrap. As in §§4.1–4.6, mathematical theorems are Level B; physical interpretations are marked separately.

## 4.7 Integrable systems: spin chains, Bethe ansatz, and Yang–Baxter

### 4.7.1 Why integrability appears in string theory

Integrability — the existence of infinitely many conserved charges rendering a quantum field theory exactly solvable — entered string theory through two doors. First, the worldsheet CFT of §4.2 is itself integrable in a precise sense: two-dimensional conformal field theories are constrained by Virasoro symmetry, and many are exactly solvable by the Bethe-ansatz-like technology of affine Lie algebras. Second, and more strikingly, the planar ($N\to\infty$) limit of $\mathcal N=4$ super-Yang–Mills theory — the gauge theory dual to type IIB string theory on $AdS_5\times S^5$ via Maldacena's conjecture [D47-B20][D47-B23] — was discovered to be integrable: an infinite tower of conserved charges exists, organized by a Yangian algebra, and the anomalous dimensions of gauge-invariant operators are determined exactly by a quantum spectral curve derived from a nested Bethe ansatz (Level B for the algebraic structure as verified by thousands of perturbative checks; the all-orders proof is not available, so Level B/C for completeness claims; [D47-B63] for the AdS/CFT integrability review context).

The physical significance is direct: integrability converts the $1/N$ expansion of the gauge theory — equivalently the genus expansion of string theory via holography — into an *exact* problem in many cases, providing the most precise quantitative bridge between a non-gravitational quantum theory and a gravitational one. It is also the technical foundation of the quantum spectral curve and thermodynamic Bethe ansatz (TBA) machinery treated in §10.6.

### 4.7.2 The Yang–Baxter equation and quantum groups

The algebraic heart of integrability is the **Yang–Baxter equation** (YBE):

$$R_{12}(u_1-u_2)\,R_{13}(u_1-u_3)\,R_{23}(u_2-u_3) = R_{23}(u_2-u_3)\,R_{13}(u_1-u_3)\,R_{12}(u_1-u_2),$$

an equation in $\mathrm{End}(V_1\otimes V_2\otimes V_3)$ for a spectral-parameter-dependent $R$-matrix $R(u)$. Solutions of the YBE define **quantum groups** — deformations $U_q(\mathfrak g)$ of universal enveloping algebras, where the deformation parameter $q = e^{i\pi/\kappa}$ or $q=e^{-\hbar}$ depends on convention. Drinfeld and Jimbo showed that quantum affine algebras $U_q(\widehat{\mathfrak g})$ govern the symmetries of integrable two-dimensional quantum field theories and of the Bethe ansatz (Level B; standard results, see [D47-B68] for the underlying algebraic framework).

The role in AdS/CFT is concrete: the planar $\mathcal N=4$ SYM dilatation operator is equivalent to the Hamiltonian of an integrable spin chain — specifically, in the $\mathfrak{su}(2)$ sector, to the Heisenberg XXX spin chain of length $L$ equal to the operator length, with 't Hooft coupling $\lambda = g_{\rm YM}^2 N$ playing the role of the inverse Planck constant of the spin chain (Level B; the mapping is perturbatively verified to high orders). The spectral problem — finding anomalous dimensions — becomes the problem of finding Bethe roots of the Bethe ansatz equations.

### 4.7.3 The Bethe ansatz and the spectral problem

The Bethe ansatz solves the spectral problem of an integrable spin chain by positing that eigenstates are superpositions of plane waves with momenta determined self-consistently. For the Heisenberg XXX chain of length $L$ with $M$ down-spins (magnons), the Bethe equations read

$$\left(\frac{u_j + i/2}{u_j - i/2}\right)^L = \prod_{k\neq j} \frac{u_j - u_k + i}{u_j - u_k - i}, \qquad j = 1,\dots,M,$$

and the energy (anomalous dimension, in the SYM dictionary) is $E = \sum_j \frac{1}{u_j^2 + 1/4}$ up to normalization conventions (Level B). For $\mathcal N=4$ SYM the full chain is a *nested* Bethe ansatz on $\mathfrak{su}(2|2)$ — a supersymmetric, centrally-extended algebra — with Bethe roots organized into four "levels" corresponding to the nested structure; solving it reproduces anomalous dimensions to any desired order in $\lambda$ and, via the quantum spectral curve formulation, non-perturbatively in the planar limit (Level B/C; [D47-B63]).

The finite-temperature generalization is the **thermodynamic Bethe ansatz (TBA)**: in the limit of large $L$, the discrete Bethe roots condense into density functions $\rho(u)$ satisfying integral equations obtained by minimizing the free energy; excited states correspond to "holes" in the root distribution. TBA equations were derived for planar $\mathcal N=4$ SYM and its string-theory dual, providing a non-perturbative-in-$\lambda$ (though still planar) determination of the spectrum. The AdS/CFT integrability program — spin chain, nested Bethe ansatz, TBA, quantum spectral curve, and the Y-system — is arguably the most quantitatively successful application of holography: predictions for anomalous dimensions have been verified against explicit gauge-theory perturbation theory to five or more loops (Level B; [D47-B63]).

### 4.7.4 Integrable QFT: sine-Gordon, Toda, and form factors

The same machinery solves continuum integrable field theories. The paradigms are the **sine-Gordon model** — $\mathcal L = \frac12(\partial\phi)^2 + \frac{m^2}{\beta^2}(\cos\beta\phi - 1)$ — and the **affine Toda field theories** associated with simply-laced Lie algebras $\mathfrak g^{(1)}$. Their exact $S$-matrices are known (factorized, no particle production), and correlation functions can be computed via the **form-factor bootstrap**: insert a complete set of intermediate multi-particle states between operators and use the exact $S$-matrix to sum the resulting form factors (Level B; standard results).

Why does this matter for string theory? Three connections. First, the worldsheet theories of string compactifications include many integrable models — the $c=1$ non-critical string is dual to $c=1$ matrix quantum mechanics (a free-fermion integrable system), and the sine-Gordon model describes compactifications of the bosonic string on a circle at the self-dual radius. Second, the $AdS_3/CFT_2$ correspondence involves worldsheet theories that are integrable WZW-type models. Third, integrability provides a *solvable toy arena* for holographic phenomena: $T\bar T$-deformations, quantum spectral curves, and exact $S$-matrices mirror the structure of the full AdS/CFT integrability (Level B; [D47-B67][D47-B68]).

### 4.7.5 Quantum groups as symmetry of the worldsheet

On the worldsheet itself, quantum groups appear as the algebraic structure underlying the *fusion rules* and *braiding* of CFT primary fields. The braid group action on conformal blocks is governed by the quantum group $U_q(\mathfrak g)$ associated with the WZW model at level $k$, with $q$ a root of unity for rational CFTs; the Verlinde formula for fusion coefficients is a consequence of modular tensor category structure (Level B; [D47-B68][D47-B69]). This is the mathematical sense in which string theory "sees" quantum groups: not as an added ingredient but as the intrinsic algebra of the worldsheet CFT.

## 4.8 Modern amplitudes mathematics

### 4.8.1 The amplituhedron and positive geometry

The perturbative amplitudes of §4.6 are organized by a striking geometric structure discovered by Arkani-Hamed and Trnka: the **amplituhedron** $\\mathcal A_{n,k,L}$, a polytope-like object in a Grassmannian whose *volume* (in a natural measure) computes the $n$-point N$^k$MHV superamplitude of planar $\mathcal N=4$ SYM at loop order $L$ [D47-B32]. The amplituhedron is defined not by Feynman diagrams but by positivity conditions — sign constraints on ordered minors (Plücker coordinates) of a $k\times n$ matrix — and its boundary structure reproduces the factorization and unitarity properties of the amplitude. This is a genuine reformulation: the amplitude is a geometric invariant of a positive geometry, and no reference to spacetime, Lagrangians, or Feynman graphs is needed (Level B for the mathematical equivalence, verified in extensive computations; the physical interpretation — that amplitudes are fundamentally geometric rather than dynamical — is Level D conjecture).

The broader program this belongs to is **positive geometry**: the idea that scattering amplitudes are volumes of positive geometries, with the amplituhedron the flagship example. Related structures include the *momentum amplituhedron* and the *orthogonal Grassmannian* formulation. Whether positive geometry extends beyond planar $\mathcal N=4$ SYM to general quantum field theories and gravity is an open research question (Level D; [D47-B32]).

### 4.8.2 The CHY formalism and scattering equations

A parallel reformulation emerged from work of Cachazo, He, and Yuan: scattering amplitudes of a wide class of theories — Yang–Mills, gravity, and their extensions — can be written as contour integrals over the moduli space of $n$ punctured spheres localizing on solutions of the **scattering equations** [D47-B33]:

$$\sum_{j\neq i} \frac{k_i\cdot k_j}{z_i - z_j} = 0, \qquad i = 1,\dots,n,$$

where $z_i$ are points on $\mathbb{CP}^1$ (the Riemann sphere) and $k_i$ are null momenta satisfying momentum conservation $\sum_i k_i = 0$ and $k_i^2 = 0$. The number of solutions is $(n-3)!$ for generic kinematics, and each solution contributes a rational function of the $z_i$'s and polarizations; the sum over solutions gives the amplitude. For gravity the CHY integrand is the product of two Parke–Taylor-like factors (reflecting the KLT double-copy structure of §4.6.4); for Yang–Mills it is a single Pfaffian. The formalism has been proven to reproduce correct amplitudes in numerous cases and provides a manifestly $S_n$-symmetric (permutation-invariant) representation with no Feynman diagrams (Level B; [D47-B33]).

The deep connection to string theory is that the CHY equations are the saddle-point equations of a *worldsheet-like* path integral on a sphere — the scattering equations are precisely the conditions for a map from the punctured sphere to momentum space to be a critical point of the worldsheet action in the *ambitwistor* limit $\alpha'\to\infty$. This led directly to **ambitwistor string theory** (§10.1): a chiral, infinite-tension limit of the conventional string whose worldsheet theory is a conformal field theory of free fields on the space of null geodesics (ambitwistor space), reproducing CHY amplitudes from a genuine string-like worldsheet action (Level B for the construction; its extension to loops and to a full non-perturbative theory is Level C/D).

### 4.8.3 Twistor theory, the positive Grassmannian, and related structures

The twistor program of Penrose — representing massless fields and scattering amplitudes in twistor space $\mathbb{CP}^3$ — underlies much of the modern amplitudes program. Massless momenta are points in twistor space; amplitudes become contour integrals over curves in twistor space. The *twistor string* of Witten (2003) proposed a string theory whose target space is twistor space, yielding N$^k$MHV amplitudes as its tree-level amplitudes — a remarkable result, though the theory's consistency at loop level and its interpretation as a fundamental theory remain unresolved (Level C; the twistor-string proposal is treated further in §10.1).

The **positive Grassmannian** $G_{>0}(k,n)$ — the part of the Grassmannian where all ordered minors are positive — is the combinatorial skeleton of the amplituhedron and of the *amplituhedron's* boundary stratification. Its cells are indexed by *plabic graphs* (planar bicolored graphs) and, conjecturally and in many verified cases, by *cluster algebras* (Level B/C). Cluster algebras, introduced by Fomin and Zelevinsky, are commutative algebras generated by iterated mutations of a seed; their *cluster variables* have positive Laurent polynomial expressions, and this positivity is believed to underlie the positivity of amplitudes (Level C; this connection is the content of the "cluster adjacency" conjecture, verified in many cases but not proven in general).

### 4.8.4 Motivic amplitudes, tropical geometry, and the number-theoretic frontier

Beyond rational functions, amplitudes have been found to contain **polylogarithms** and, at high multiplicity and loop order, **multiple polylogarithms** whose arguments are algebraic numbers. The systematic study of these functions led to the theory of **motivic amplitudes**: amplitudes as periods of mixed Tate motives, organized by a Hopf algebra of motivic iterated integrals (Level B for the mathematical framework; the physical significance — that amplitudes are periods and hence constrained by arithmetic geometry — is Level C/D conjecture). The *cosmic Galois group* — the Galois group of the motivic fundamental group of $\mathbb{CP}^1\setminus\{0,1,\infty\}$ — acts on amplitudes, and its appearance in physics remains mysterious (Level D).

**Tropical geometry** enters through the *tropical Grassmannian* and *tropical scattering equations*: in certain limits, the CHY equations degenerate to piecewise-linear (tropical) equations whose solutions are indexed by *tropical curves* — dual to Feynman diagrams (Level B/C; [D47-B32][D47-B33] context). The connection suggests that Feynman diagrams themselves are the tropical (degenerate) shadow of a deeper positive-geometric object — the amplituhedron — and that the UV structure of quantum field theory is encoded in the combinatorics of positive geometry rather than in local Lagrangian dynamics.

### 4.8.5 Celestial amplitudes

A recent development (2017–present) recasts scattering amplitudes in a *celestial* basis: instead of plane-wave states labeled by momentum, one expands in states transforming under the Lorentz group as conformal primaries on the celestial sphere $S^2$ (the boundary of null infinity). Celestial amplitudes are Mellin transforms of momentum-space amplitudes and are conjectured to satisfy a two-dimensional conformal field theory structure on the celestial sphere — the "celestial holography" program [D47-B38 context; the celestial CFT is an active research area]. Whether this yields a genuine holographic duality for asymptotically flat spacetimes — complementing AdS/CFT for asymptotically AdS spacetimes — is a major open question (Level D; see §12.9).

## 4.9 Holography mathematics

### 4.9.1 Anti-de Sitter geometry and the Fefferman–Graham expansion

The geometric foundation of AdS/CFT is the **Fefferman–Graham (FG) expansion**: any asymptotically locally AdS spacetime admits a coordinate system $(z, x^\mu)$ near the conformal boundary $z=0$ in which the metric takes the form

$$ds^2 = \frac{\ell^2}{z^2}\left(dz^2 + g_{\mu\nu}(z,x)\,dx^\mu dx^\nu\right),$$

with $g_{\mu\nu}(z,x) = g_{\mu\nu}^{(0)}(x) + z^2 g_{\mu\nu}^{(2)}(x) + z^4 g_{\mu\nu}^{(4)}(x) + \cdots$ — an even-power expansion in $z$ whose coefficients are determined locally by the boundary metric $g_{\mu\nu}^{(0)}$ and its curvature, except for a *non-local* term at order $z^{d}$ (for boundary dimension $d$) that encodes the state of the bulk [D47-B98 for the Fefferman–Graham ambient construction; Level B].

The FG expansion is the mathematical bridge between bulk geometry and boundary data: the boundary metric $g_{\mu\nu}^{(0)}$ is the source for the boundary stress tensor $T_{\mu\nu}$, and the coefficient $g_{\mu\nu}^{(d)}$ is the *vev* of $T_{\mu\nu}$ in the dual CFT. Einstein's equations in the bulk become recursion relations determining the lower-order coefficients and a constraint equation (the "holographic Ward identity") at order $z^d$ equivalent to conservation of the boundary stress tensor (Level B; [D47-B37][D47-B56]).

### 4.9.2 Holographic renormalization

Bulk gravitational actions are divergent near the AdS boundary ($z\to0$), mirroring the UV divergences of the dual field theory. **Holographic renormalization** — developed by de Boer, Verlinde, and Verlinde and by Skenderis — systematically removes these divergences by adding covariant counterterms on a regulated boundary $z=\epsilon$ and taking $\epsilon\to0$ [D47-B90; Level B]. The counterterms are local functionals of the induced boundary metric and curvatures; after subtraction, the renormalized on-shell bulk action equals the generating functional of connected correlation functions of the boundary CFT. This is the precise sense in which "the bulk action is the boundary partition function" (Level B; [D47-B37][D47-B50][D47-B56]).

The procedure also yields the **holographic RG flow**: radial evolution in the bulk (changing the cutoff $z=\epsilon$) corresponds to RG flow in the boundary theory. Domain-wall solutions interpolating between two AdS vacua describe renormalization-group flows between two fixed points, with the radial direction playing the role of the RG scale [D47-B37][D47-B56]. This is the geometric realization of the holographic principle: a $d$-dimensional quantum field theory is encoded in a $(d+1)$-dimensional gravitational theory, with the extra dimension being the RG scale.

### 4.9.3 The Ryu–Takayanagi formula and quantum extremal surfaces

The most important holographic *formula* for entanglement is the **Ryu–Takayanagi (RT) formula** [D47-B30]: for a boundary region $A$, the entanglement entropy is

$$S_A = \frac{\mathrm{Area}(\gamma_A)}{4G_N},$$

where $\gamma_A$ is the minimal-area bulk surface homologous to $A$ (anchored on $\partial A$) and $G_N$ is the bulk Newton constant. The covariant generalization (Hubeny–Rangamani–Takayanagi) replaces minimal area with extremal area on a Cauchy slice [D47-B31]. The RT formula is *derived* in the classical bulk limit from the replica trick: the $n$-fold replica of the boundary path integral is dual to a bulk geometry with a conical deficit of angle $2\pi n$ at the bulk surface $\gamma_A$; the entanglement entropy $S_A = -\partial_n \log Z_n|_{n=1}$ is then the area of the fixed-point surface [D47-B30][D47-B31; Level B for the classical derivation].

The modern refinement is the **quantum extremal surface (QES)** formula [D47-B26][D47-B93][D47-B94]: in the semiclassical limit, the entanglement entropy is

$$S_A = \min_{\gamma_A} \left[\frac{\mathrm{Area}(\gamma_A)}{4G_N} + S_{\rm bulk}(\gamma_A)\right],$$

where $S_{\rm bulk}(\gamma_A)$ is the entanglement entropy of bulk quantum fields across $\gamma_A$. The QES formula was the key ingredient in the island resolution of the black hole information paradox (§7.7): for an evaporating black hole, the entanglement entropy of the Hawking radiation is computed by an extremal surface that, after the Page time, jumps to include an "island" region inside the black hole, producing the Page curve — entropy rising then falling — rather than the monotonic growth of Hawking's calculation (Level B for the formula; Level C/D for whether it fully resolves the paradox, since the derivation assumes the replica trick and semiclassical gravity; see §12.6).

### 4.9.4 The replica trick and modular Hamiltonian

The **replica trick** computes entanglement entropy as $S_A = -\mathrm{Tr}\,\rho_A \log \rho_A = -\partial_n \mathrm{Tr}\,\rho_A^n\big|_{n=1}$, where $\mathrm{Tr}\,\rho_A^n = Z_n/Z_1^n$ is the ratio of partition functions on the $n$-fold replicated manifold with branch cuts along $A$. In CFT this is evaluated by twist-field correlation functions; in holography it maps to the bulk conical-deficit geometry of §4.9.3 (Level B; [D47-B26][D47-B30][D47-B93][D47-B94]).

The **modular Hamiltonian** $K_A = -\log\rho_A$ generates the modular flow — the one-parameter family of unitaries implementing the "thermal" evolution with respect to the reduced density matrix $\rho_A$. For a ball-shaped region in a CFT vacuum, $K_A$ is local and geometric: it is the integral of the stress tensor weighted by a specific function, and its holographic dual is related to the bulk generator of translations along the RT surface (Level B for the CFT side; the bulk interpretation is Level C; [D47-B80] context).

### 4.9.5 Tensor networks and holographic codes

The **MERA (multiscale entanglement renormalization ansatz)** tensor network — a hierarchical network of disentanglers and isometries implementing real-space RG — provides a discrete toy model of holography: its geometry is a discrete version of a hyperbolic (AdS-like) space, and the entanglement entropy of boundary regions obeys an RT-like formula with the minimal surface replaced by a minimal cut through the network (Level B for the tensor-network mathematics; Level D for the claim that it captures essential features of quantum gravity). Related constructions include **holographic quantum error-correcting codes** (Almheiri–Dong–Harlow and predecessors), in which the bulk Hilbert space is encoded redundantly in the boundary via a quantum error-correcting code whose "logical operators" are bulk operators and whose "physical operators" are boundary operators — providing a precise algebraic implementation of the idea that bulk locality is emergent from boundary entanglement (Level B for the code construction; Level D for its physical interpretation).

### 4.9.6 Complexity and the holographic dictionary beyond entropy

Beyond entanglement entropy, holography has been extended to **complexity**: the conjecture that the computational complexity of the boundary state equals the volume of a maximal bulk Cauchy slice ("complexity = volume") or the action of a Wheeler–DeWitt patch ("complexity = action") [D47-B80 context; Level D]. This is motivated by the black hole interior: the interior grows linearly for a long time, and complexity is the only known quantity that grows linearly indefinitely (entanglement entropy saturates). The complexity conjectures remain conjectural — there is no first-principles derivation — but they have proven remarkably consistent across examples (Level C; [D47-B80]).

## 4.10 Random matrix theory and SYK

### 4.10.1 Random matrix theory and quantum chaos

**Random matrix theory (RMT)** — the statistical theory of eigenvalues of random Hermitian matrices — entered string theory through two routes. First, the spectral statistics of quantum chaotic systems (energy levels exhibiting Wigner–Dyson statistics) are universal and described by RMT; black holes, as maximally chaotic quantum systems, are expected to exhibit RMT statistics in their microstate spectra (Level B for the RMT mathematics; Level C for the black hole application). Second, JT gravity was shown by Saad, Shenker, and Stanford to be *exactly* equivalent to a double-scaled matrix integral — a random matrix theory with a specific potential — making RMT the exact non-perturbative definition of a toy model of quantum gravity [D47-B95; Level B].

The **spectral form factor** $g(t) = |Z(\beta + it)|^2 / |Z(\beta)|^2$ — the Fourier transform of the spectral two-point function — is the diagnostic: for chaotic systems it exhibits a "dip-ramp-plateau" structure: an early-time decay (slope), a linear ramp (from the spectral form factor's connection to the pair correlation of energy levels), and a late-time plateau (Level B; this structure is observed in SYK, JT gravity, and — via AdS/CFT — in the dual CFTs). The ramp is the hallmark of quantum chaos and is connected to the **out-of-time-ordered correlator (OTOC)** $\langle W(t) V W(t) V\rangle$ whose early-time growth $\sim e^{\lambda_L t}$ defines the quantum Lyapunov exponent $\lambda_L$ (Level B; [D47-B25][D47-B27]).

### 4.10.2 The SYK model

The **Sachdev–Ye–Kitaev (SYK) model** [D47-B28][D47-B29] is a quantum-mechanical model of $N$ Majorana fermions $\psi_i$ with random $q$-body interactions:

$$H_{\rm SYK} = \sum_{1\le i_1<\cdots<i_q\le N} J_{i_1\cdots i_q}\, \psi_{i_1}\psi_{i_2}\cdots\psi_{i_q},$$

with $J$'s drawn from a Gaussian distribution of variance $\sim N^{1-q}$. In the large-$N$ limit with $q\ge 4$ fixed, the model is solvable by a Schwinger–Dyson/resummed-ladder technique: it has an emergent conformal symmetry in the infrared, a maximal Lyapunov exponent $\lambda_L = 2\pi T/\hbar$ saturating the Maldacena–Shenker–Stanford bound [D47-B25], and a holographic dual described by a nearly-$AdS_2$ bulk with a dilaton — precisely JT gravity in a suitable limit (Level B; [D47-B27][D47-B92]).

SYK is significant for string theory because it provides the *simplest known* holographic system: a quantum-mechanical (0+1-dimensional) model whose gravitational dual is two-dimensional dilaton gravity, computable exactly in the large-$N$ limit. It serves as a laboratory for holography, quantum chaos, and the emergence of spacetime from entanglement, without the complications of higher-dimensional gravity (Level B for the model; Level C/D for how much of full holography it captures).

### 4.10.3 JT gravity as a matrix integral

**Jackiw–Teitelboim (JT) gravity** is a two-dimensional dilaton gravity theory with action

$$I_{\rm JT} = -\frac{1}{16\pi G}\int d^2x\,\sqrt{-g}\,\phi\,(R + 2/\ell^2) + \text{boundary terms},$$

where $\phi$ is the dilaton and $\ell$ the AdS$_2$ radius. Stanford and Witten showed that JT gravity on a disk with fixed boundary length is equivalent to the Schwarzian theory — the boundary effective theory of a particle moving on $SL(2,\mathbb R)/U(1)$ — and that its partition function is a matrix integral over the eigenvalues of a random Hermitian matrix with an infinite series of multi-trace deformations fixed by topological recursion [D47-B27; Level B]. Saad–Shenker–Stanford extended this to a full non-perturbative definition: JT gravity (with the appropriate ensemble over boundary conditions) *is* a double-scaled matrix integral, and all correlation functions are computable exactly [D47-B95; Level B].

This is the closest string theory has come to a *non-perturbatively defined* theory of quantum gravity — albeit in two dimensions, without propagating gravitons, and without matter. It demonstrates that the matrix-integral techniques underlying non-perturbative string theory (the old matrix-model approach of the 1990s, revived in the double-scaling limit) can produce an exact quantum theory of gravity in a toy setting (Level B; the extrapolation to realistic quantum gravity is Level D).

## 4.11 Effective field theory mathematics: 4D N=1 supergravity and flux compactification

### 4.11.1 4D N=1 supergravity

The low-energy effective theory of a string compactification to four dimensions with $\mathcal N=1$ supersymmetry is **4D N=1 supergravity**, whose matter sector is specified by three functions of the chiral superfields $\Phi^i$: the **Kähler potential** $K(\Phi,\bar\Phi)$, the **superpotential** $W(\Phi)$, and the gauge kinetic functions $f_{ab}(\Phi)$. The scalar potential is

$$V = e^{K/M_{\rm Pl}^2}\left(K^{i\bar\jmath} D_i W \overline{D_j W} - \frac{3}{M_{\rm Pl}^2}|W|^2\right) + \frac{1}{2}{\rm Re}(f_{ab})^{-1} D^a D^b,$$

where $D_i W = \partial_i W + (\partial_i K/M_{\rm Pl}^2) W$ is the Kähler-covariant derivative (Level B; [D47-B51][D47-B53]). The geometric data of the compactification — Calabi–Yau metric, complex structure, Kähler moduli, and fluxes — enter through $K$, $W$, and $f_{ab}$: for a CY compactification, $K$ is (at tree level) $-\ln\int_M \Omega\wedge\bar\Omega - \ln\int_M J\wedge J\wedge J$, $W$ receives perturbative and non-perturbative corrections, and the gauge kinetic functions depend on the dilaton and Kähler moduli (Level B; [D47-B44][D47-B46]).

The scalar potential's structure — a sum of F-term and D-term contributions with the characteristic $-3|W|^2$ no-scale cancellation — is the mathematical foundation of moduli stabilization and the landscape program (§6.10, §7.4). The no-scale structure $K^{i\bar\jmath}\partial_i K \partial_{\bar\jmath}K = 3$ for the volume modulus ensures that the potential vanishes along certain directions at tree level, allowing fluxes to stabilize complex-structure moduli while leaving Kähler moduli to be fixed by non-perturbative effects (KKLT; Level B; [D47-B19]).

### 4.11.2 Flux compactification and the GVW superpotential

**Flux compactification** turns on background field strengths — NS-NS $H$-flux and RR $F_p$-fluxes — through the internal manifold. The fluxes are quantized: $\int_{\Sigma_p} F_p \in \mathbb Z$ and $\int_{\Sigma_3} H \in \mathbb Z$, with $\Sigma_p$ cycles of the internal manifold (Level B; Dirac quantization). They generate a superpotential for the complex-structure moduli: the **Gukov–Vafa–Witten (GVW) superpotential** [D47-B89]

$$W_{\rm GVW} = \int_M \Omega \wedge \left(F_3 - \tau H_3\right) + \cdots,$$

where $\Omega$ is the holomorphic three-form of the Calabi–Yau, $\tau = C_0 + i e^{-\phi}$ is the axio-dilaton, and the ellipsis denotes higher-order and $\alpha'$ corrections. The GVW superpotential depends only on complex-structure moduli and the axio-dilaton — not on Kähler moduli — and its critical points stabilize the complex-structure sector at exponentially many discrete points in moduli space (Level B; the number of vacua is estimated by Denef–Douglas statistics [D47-B39]).

The resulting picture — a vast "landscape" of metastable vacua with different low-energy physics — is the mathematical content of the landscape program (§6.10, §2.7). The effective field theory mathematics of §4.11 is thus not merely technical: it is the language in which the central phenomenological question of string theory — whether the theory uniquely predicts our universe or admits an enormous landscape — is posed (Level B for the EFT; Level D for the landscape interpretation's physical significance).

### 4.11.3 Moduli stabilization: KKLT and beyond

The **KKLT mechanism** [D47-B19] stabilizes all moduli in two stages: (i) fluxes fix complex-structure moduli and the axio-dilaton via $W_{\rm GVW}$, generating a supersymmetric AdS$_4$ vacuum with negative cosmological constant; (ii) non-perturbative effects (gaugino condensation or Euclidean D3-brane instantons) generate a superpotential for the Kähler moduli $W \supset A e^{-aT}$, lifting the no-scale degeneracy and producing a metastable de Sitter vacuum after adding an anti-D3-brane uplift (Level C; the de Sitter uplift's consistency with the swampland conjectures is contested — see §12.5, §10.7). Alternative stabilization mechanisms include the Large Volume Scenario (LVS), which uses $\alpha'$ corrections to stabilize the volume modulus at exponentially large values, and the Kähler uplifting of flux compactifications. The EFT mathematics of moduli stabilization is the subject of active research and of the de Sitter controversy (§12.5).

## 4.12 Conformal bootstrap

### 4.12.1 Crossing symmetry and the bootstrap equations

The **conformal bootstrap** is a program to determine a conformal field theory — or prove its non-existence — from consistency conditions alone, without a Lagrangian. The fundamental equation is **crossing symmetry**: the four-point function of identical scalar primaries $\phi$ can be expanded in two channels,

$$\sum_{\mathcal O} C_{\phi\phi\mathcal O}^2\, \mathcal F_{\Delta,\ell}(u,v) = \sum_{\mathcal O} C_{\phi\phi\mathcal O}^2\, \mathcal F_{\Delta,\ell}(v,u),$$

where $u,v$ are conformal cross-ratios, $\mathcal F_{\Delta,\ell}$ are **conformal blocks** (determined entirely by conformal symmetry as functions of the exchanged operator's dimension $\Delta$ and spin $\ell$), and $C_{\phi\phi\mathcal O}$ are OPE coefficients (Level B; [D47-B68] for CFT foundations). The bootstrap equations are the statement that the same correlator has two consistent OPE expansions — a self-consistency condition that constrains the allowed spectrum $\{\Delta,\ell,C\}$.

The modern **numerical bootstrap** (Rattazzi–Rychkov–Tonni–Vichi and successors) turns crossing symmetry into an infinite set of *semidefinite programming* constraints: positivity of the OPE coefficients (unitarity) combined with crossing symmetry yields rigorous bounds on operator dimensions and OPE coefficients. The most famous result: in 3D, the Ising CFT's leading scalar dimension is pinned to $\Delta_\sigma \approx 0.5181489$ with rigorous error bars, matching the best lattice and Monte Carlo determinations (Level B; [D47-B68] context).

### 4.12.2 Conformal blocks and the 6j symbol

Conformal blocks $\mathcal F_{\Delta,\ell}(u,v)$ are eigenfunctions of the quadratic Casimir of the conformal group and are determined by the representation theory of $SO(d+1,1)$. In two dimensions they factorize into holomorphic and antiholomorphic parts and are related to hypergeometric functions; in higher dimensions they are more complicated but still exactly known as series expansions. The **6j symbols** of the conformal group — Racah–Wigner coefficients for the fusion of three representations — govern the crossing of conformal blocks and appear in the bootstrap equations' kernel (Level B; [D47-B68][D47-B69]).

For string theory, the bootstrap is relevant in two ways. First, the worldsheet CFTs of §4.2 must satisfy the bootstrap's consistency conditions — crossing symmetry and modular invariance are the worldsheet analogues of the bootstrap's OPE consistency — and the classification of consistent 2D CFTs (rational CFTs, minimal models) is a solved bootstrap problem in two dimensions (Level B). Second, the *boundary* CFTs of AdS/CFT — the duals of string theories on AdS backgrounds — are higher-dimensional CFTs to which the numerical bootstrap applies; bootstrap bounds on CFT data constrain which CFTs can have holographic duals (Level C; this connection is explored in the literature on the "holographic bootstrap").

### 4.12.3 The bootstrap and the swampland

The bootstrap's relevance to the landscape/swampland program (§6.10, §12.4) is indirect but potentially powerful: if the swampland conjectures (e.g., the weak gravity conjecture, the distance conjecture) can be proven as consequences of CFT consistency conditions — as has been argued for certain cases — then the bootstrap would provide a non-perturbative proof of swampland constraints, elevating them from conjecture to theorem (Level D; this is an active research direction, not an established result).

## PART 4 SUMMARY

Part 4 has now covered all twelve sections of the mathematical foundations: differential geometry (§4.1), 2D CFT (§4.2), superconformal field theory (§4.3), BRST quantization (§4.4), quantization and the critical dimension (§4.5), classical amplitude mathematics (§4.6), integrable systems (§4.7), modern amplitudes (§4.8), holography mathematics (§4.9), random matrix theory and SYK (§4.10), effective field theory mathematics (§4.11), and the conformal bootstrap (§4.12). The cumulative message is that string theory's mathematical structure is extraordinarily rich and internally consistent — but that the *physical interpretation* of much of this structure (the landscape, the de Sitter vacuum, the non-perturbative completion) remains at Level C/D. Part 5 turns to the fundamental equations and laws that organize this mathematics into physical principles.

## WORKED EXAMPLE 4 — The SYK Lyapunov exponent and the chaos bound

**Context.** The Maldacena–Shenker–Stanford (MSS) bound [D47-B25] states that any quantum system with a holographic dual must have a Lyapunov exponent $\lambda_L \le 2\pi T/\hbar$ at temperature $T$. The SYK model saturates this bound. This example verifies the saturation and its physical meaning.

**Governing relations.** The SYK Hamiltonian $H = \sum J_{i_1\cdots i_q} \psi_{i_1}\cdots\psi_{i_q}$ with Gaussian $J$'s of variance $\langle J^2\rangle = (q-1)!\, J^2 / N^{q-1}$. In the large-$N$ limit, the Schwinger–Dyson equations for the two-point function $G(\tau)$ and self-energy $\Sigma(\tau)$ are

$$G(\tau) = \frac{1}{-i\omega_n - \Sigma(\tau)}, \qquad \Sigma(\tau) = J^2 G(\tau)^{q-1}$$

in imaginary time (Euclidean), with the conformal solution $G(\tau) \propto [\sin(\pi\tau/\beta)]^{-2\Delta}$ where $\Delta = 1/q$ and $\beta = 1/(k_B T)$ (Level B; [D47-B27][D47-B92]).

**Calculation.** The OTOC $C(t) = -\langle [W(t),V(0)]^2\rangle_\beta / \langle W(0)^2\rangle_\beta \langle V(0)^2\rangle_\beta$ grows as $C(t) \sim e^{\lambda_L t}$ with $\lambda_L = 2\pi/\beta = 2\pi k_B T/\hbar$ in units where $\hbar = k_B = 1$; restoring units, $\lambda_L = 2\pi k_B T/\hbar$ — exactly the MSS bound [D47-B25]. The saturation is verified by the ladder-diagram resummation: the OTOC is a geometric series of ladder diagrams whose kernel has eigenvalue $1$ at the chaos exponent; solving the eigenvalue equation yields $\lambda_L = 2\pi T$ (Level B; [D47-B27][D47-B92]).

**Unit check.** $\lambda_L$ has dimensions of inverse time (rate). $2\pi k_B T/\hbar$: $k_B T$ has units of energy (Joules), $\hbar$ has units of J·s, so $k_B T/\hbar$ has units of s$^{-1}$ — correct. Numerically, at $T = 1$ K: $\lambda_L = 2\pi \times (1.381\times10^{-23}\,\mathrm{J/K} \times 1\,\mathrm{K}) / (1.055\times10^{-34}\,\mathrm{J\,s}) = 2\pi \times 1.309\times10^{11}\,\mathrm{s^{-1}} = 8.22\times10^{11}\,\mathrm{s^{-1}}$. At $T = 300$ K (room temperature): $\lambda_L = 2.47\times10^{14}\,\mathrm{s^{-1}}$, corresponding to a chaos time $t_* = \lambda_L^{-1} \approx 4$ fs. The MSS bound is a *rate* bound: no quantum system with a holographic dual can scramble information faster than $\sim e^{2\pi k_B T t/\hbar}$.

**Interpretation.** The saturation of the MSS bound by SYK is the strongest evidence that SYK is dual to a gravitational theory (JT gravity): black holes are expected to be maximally chaotic, and SYK's saturation of the bound is the holographic signature of a black-hole-like dual. The bound itself is derived from unitarity, analyticity, and the large-$N$ limit — it is a theorem about large-$N$ quantum systems, not an assumption (Level B; [D47-B25]). The physical significance — that quantum gravity implies maximal chaos — is Level C/D conjecture.

## FIGURE DESCRIPTION 4.3 — Integrability, amplitudes, and holography: the modern mathematical architecture

**Figure 4.3 (conceptual diagram).** A three-panel diagram summarizing the advanced mathematical structures of Part 4. Left panel: integrability — a spin chain of length $L$ with Bethe roots $u_j$ on the complex plane, arrows indicating the Yang–Baxter equation $R_{12}R_{13}R_{23} = R_{23}R_{13}R_{12}$, and a spectral curve schematic. Center panel: amplitudes — the amplituhedron as a positive polytope in $G(k,n)$ with boundary strata labeled by lower-point amplitudes; the CHY scattering equations as points $z_i$ on a sphere; cluster-algebra mutation arrows. Right panel: holography — an AdS$_{d+1}$ bulk with a boundary CFT$_d$, the RT surface $\gamma_A$ anchored on boundary region $A$, the QES formula $S_A = \min[\mathrm{Area}/4G_N + S_{\rm bulk}]$, and a tensor-network (MERA) lattice approximating the bulk geometry. Caption: "The three pillars of modern string-theory mathematics — integrability (exact solvability), amplitudes (positive geometry), and holography (bulk–boundary duality) — are connected: integrability solves the planar AdS/CFT spectral problem, amplitudes reformulate scattering without Feynman diagrams, and holography encodes bulk gravity in boundary quantum mechanics. Status: mathematics Level B; physical interpretation Level C/D."

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          4 (COMPLETE)
CURRENT CHAPTER:       Ch. 4 — Mathematical Foundations (complete, §§4.1–4.12)
COMPLETED SECTIONS:    Parts 1–3 complete (§§1.1–1.7, §§2.1–2.10, §§3.1–3.11);
                       Part 4 complete (§§4.1–4.12 over Inst-03–Inst-04)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see TOC_AND_ALLOCATION.md)
                       Part 5 §§5.1–5.10; Part 6 §§6.1–6.11; Part 7 §§7.1–7.9;
                       Part 8 §§8.1–8.7; Part 9 §§9.1–9.7; Part 10 §§10.1–10.10;
                       Part 11 §§11.1–11.10; Part 12 §§12.1–12.12;
                       Part 13 §§13.1–13.12; Part 14 §§14.1–14.7; Part 15 §§15.1–15.6
APPROXIMATE WORD COUNT: Inst-01 ~6,941 + Inst-02 ~8,059 + Inst-03 ~7,269 +
                       Inst-04 ~6,368 = ~28,637 of 90,000 target (~32%) cumulative
SOURCES CONSULTED:     [D47-B19], [D47-B20], [D47-B23], [D47-B25]–[D47-B28],
                       [D47-B30], [D47-B31], [D47-B32], [D47-B33], [D47-B37],
                       [D47-B38] (context), [D47-B39], [D47-B44], [D47-B46],
                       [D47-B50], [D47-B51], [D47-B53], [D47-B56], [D47-B63],
                       [D47-B67]–[D47-B69], [D47-B80], [D47-B89]–[D47-B95],
                       [D47-B98]–[D47-B102] (context)
EQUATIONS DOCUMENTED:  Yang–Baxter equation; Bethe equations for XXX chain;
                       nested Bethe ansatz on su(2|2); sine-Gordon Lagrangian;
                       GVW superpotential W = ∫ Ω∧(F₃ − τH₃); KKLT superpotential
                       W ⊃ A e^{−aT}; Fefferman–Graham metric expansion;
                       Ryu–Takayanagi S_A = Area(γ_A)/4G_N; quantum extremal
                       surface formula; SYK Hamiltonian and Schwinger–Dyson
                       equations; conformal block crossing equation; JT gravity
                       action; MSS chaos bound λ_L = 2πk_BT/ℏ with numerical
                       evaluation at T=1K and T=300K
IMPORTANT CONCEPTS ESTABLISHED: integrable spin chains; Bethe ansatz and TBA;
                       quantum groups U_q(g) and Drinfeld–Jimbo; Yangian symmetry;
                       sine-Gordon/Toda integrable QFT; form factors;
                       amplituhedron and positive geometry; CHY scattering
                       equations and ambitwistor strings; twistor strings;
                       positive Grassmannian and cluster algebras; motivic
                       amplitudes and cosmic Galois group; tropical geometry;
                       celestial amplitudes; Fefferman–Graham expansion;
                       holographic renormalization; RT formula and covariant
                       generalization; quantum extremal surfaces and islands;
                       replica trick and modular Hamiltonian; MERA tensor
                       networks and holographic QECC; complexity=volume/action;
                       random matrix theory and spectral form factor; SYK model
                       and MSS chaos bound; JT gravity as matrix integral;
                       4D N=1 supergravity (Kähler potential, superpotential,
                       D-terms); flux compactification and GVW superpotential;
                       KKLT/LVS moduli stabilization; conformal bootstrap and
                       numerical bootstrap; conformal blocks and 6j symbols
CROSS-REFERENCES CREATED: D21 (QFT/beta function context), D24 (QI via QECC
                       and tensor networks), D26/D27 (AdS/CMT via SYK/JT),
                       D33 (cosmology via flux vacua), D34 (BH info via islands),
                       D46 (alternative QG vs JT gravity), D49 (chaos via MSS
                       bound), D50 (emergence via tensor networks)
UNRESOLVED RESEARCH QUESTIONS: non-perturbative M-theory definition; landscape
                       predictivity; de Sitter construction consistency with
                       swampland; whether islands fully resolve information
                       paradox; whether positive geometry extends beyond planar
                       N=4 SYM; whether celestial CFT is a genuine flat-space
                       holography; whether bootstrap can prove swampland
                       conjectures; whether JT gravity teaches anything about
                       realistic 4D quantum gravity
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-05.md — Part 5
                       (Fundamental Laws, Principles & Equations, §§5.1–5.10):
                       Nambu–Goto and Polyakov actions; string spectrum
                       equations and critical dimension; superstring equations
                       (RNS, GS, kappa symmetry); anomaly cancellation;
                       D-brane equations (DBI, CS, RR charge quantization);
                       duality equations (T, S, U, mirror); compactification
                       equations (KK reduction, CY conditions, flux
                       quantization, KKLT, GVW); AdS/CFT equations (Maldacena
                       conjecture, 't Hooft limit, RT formula, island formula,
                       Page curve); effective action equations (10D/11D
                       supergravity); equation catalog table. Estimated
                       ~8,000–9,000 words.
INSTALLMENT PLAN STATUS: 9-installment plan extended to ~12 installments
                       (realized: ~7k words/inst vs TOC estimates); do NOT edit
                       TOC_AND_ALLOCATION mid-stream — note discrepancy in
                       final synthesis instead.
```
