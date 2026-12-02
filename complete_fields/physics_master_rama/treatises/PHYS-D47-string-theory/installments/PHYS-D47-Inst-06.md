---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-06.md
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
actual_word_count: "3777 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 6 of ~12 (Part 6 §§6.1–6.11)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–5 of this treatise; supergravity at the level of the low-energy effective actions; basic algebraic geometry for compactification"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Conformal field theory, supergravity, algebraic geometry, holography, random matrix theory"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al."
secondary_sources: "Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al.; Arkani-Hamed et al. (ADD); Randall–Sundrum"
known_limitations: "Installments 7–12 pending; Parts 7–15 pending"
next_installment: "PHYS-D47-Inst-07.md (Part 7 §§7.1–7.5 + Part 6 §§6.7–6.11 if needed — see continuity record)"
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
ACTUAL WORD COUNT:      3777 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of ~12 (Part 6 §§6.1–6.11)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 of this treatise; supergravity at the level of the low-energy effective actions; basic algebraic geometry for compactification
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Conformal field theory, supergravity, algebraic geometry, holography, random matrix theory
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Kiritsis; Tong; Ginsparg; Di Francesco et al.
SECONDARY SOURCES:      Di Francesco–Mathieu–Sénéchal; Hori et al.; Moore; Cappelli–Itzykson–Zuber; Frenkel–Ben-Zvi; Ginsparg; Freedman–Van Proeyen; Maldacena; Aharony et al.; Arkani-Hamed et al. (ADD); Randall–Sundrum
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 7–15 pending
NEXT INSTALLMENT:       PHYS-D47-Inst-07.md (Part 7 §§7.1–7.5 + Part 6 §§6.7–6.11 if needed — see continuity record)
```

**Installment:** 06 · **Parts covered:** Part 6 §§6.1–6.11 · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

Part 5 gave the equations; Part 6 organizes them into the **frameworks** — the distinct theoretical structures that instantiate those equations and the models built on them. The framework taxonomy follows the duality web (§5.6.3): there is not one string theory but a web of perturbative limits (five superstring theories, bosonic string) united by dualities into a conjectural non-perturbative M-theory, with F-theory as a geometric reformulation, D-brane dynamics as the non-perturbative soliton sector, gauge/gravity duality as the holographic framework, string phenomenology and extra-dimensional models as the phenomenological frameworks, SYK/JT as the toy-model framework, and the landscape/swampland as the framework for classifying vacua. Each framework is described with its defining equations, its domain of validity, and its status.

## 6.1 Framework A — Bosonic string theory

The **bosonic string** is the simplest consistent string theory: closed and open strings in $D=26$ dimensions with only bosonic worldsheet fields (§5.1–5.2). Its spectrum contains a massless graviton, dilaton, and antisymmetric tensor, plus a massive tower of states spaced by $1/\sqrt{\alpha'}$. It is UV-finite order by order in $g_s$ (§4.6) and reproduces general relativity at low energy (the massless spin-2 mode couples as Einstein gravity) (Level B; [D47-B42][D47-B44]).

Its limitations are severe and instructive: (i) the **tachyon** — the ground state has $M^2 = -1/\alpha' < 0$, signaling an instability of the perturbative vacuum; (ii) **no fermions** — the spectrum is purely bosonic, so it cannot describe the Standard Model; (iii) **no chiral gauge theories** — the open-string sector gives only non-chiral gauge groups like $SO(N)$ or $U(N)$ without the chiral structure of the weak interaction; (iv) **D=26** — requires compactification of 16 dimensions to reach 4D, but without supersymmetry the compactification is unstable. The bosonic string is thus a *toy model* — mathematically consistent and pedagogically invaluable, but physically incomplete (Level B for the theory; Level D for any physical relevance).

The bosonic string's tachyon is not merely a defect: its condensation is conjectured to describe a decay to a non-perturbative vacuum (Sen's conjecture, verified numerically in open-string field theory to ~99% accuracy) (Level C; [D47-B44] context). The bosonic string thus teaches two lessons: strings can contain gravity, and string vacua can be unstable — both themes that recur in superstring theory.

## 6.2 Framework B — Superstring theory: the five consistent theories

**Superstring theory** adds worldsheet fermions (RNS or GS formulations, §5.3) and GSO projection (§5.2.3) to achieve spacetime supersymmetry in $D=10$. Consistency conditions — modular invariance, anomaly cancellation, tadpole cancellation — leave exactly five perturbatively consistent theories (Level B; [D47-B7][D47-B8][D47-B43][D47-B44]):

- **Type I**: open + closed strings, $SO(32)$ gauge group, non-chiral, $\mathcal N=1$ SUSY. The orientifold projection $	ilde\Omega = \Omega(-1)^{F_L}$ reduces the closed-string sector and introduces O9-planes; anomaly cancellation requires $SO(32)$ (Level B; [D47-B8]).
- **Type IIA**: non-chiral closed strings only, $U(1)$ gauge group from RR fields, $\mathcal N=(1,1)$ SUSY (non-chiral in 10D, chiral after compactification). Contains D0-, D2-, D4-, D6-, D8-branes (even $p$) (Level B).
- **Type IIB**: chiral closed strings only, $SU(32)$ gauge group from RR fields, $\mathcal N=(2,0)$ SUSY (chiral). Contains D1-, D3-, D5-, D7-branes (odd $p$); its $SL(2,\mathbb Z)$ S-duality (§5.6.2) is the most studied duality (Level B; [D47-B13]).
- **Heterotic $SO(32)$**: closed strings with left-moving superstring and right-moving bosonic string (26D compactified on $T^{16}$ or orbifold); gauge group $SO(32)$, $\mathcal N=1$ SUSY. The gauge group arises from the 16 extra compactified bosonic dimensions (Level B; [D47-B43][D47-B44]).
- **Heterotic $E_8\times E_8$**: same construction but compactified on the $E_8\times E_8$ lattice; gauge group $E_8\times E_8$, $\mathcal N=1$ SUSY. This is the theory most studied for phenomenology because $E_8$ contains $SU(5)$ and $SO(10)$ GUT groups and can break to the Standard Model (Level B; [D47-B9][D47-B46]).

All five theories are related by dualities (§5.6) and are perturbative limits of M-theory (§6.3) (Level B/C; [D47-B15]). The five-theory structure is not an embarrassment but a feature: it is the perturbative shadow of a single non-perturbative theory, much as different coordinate charts describe one manifold.

## 6.3 Framework C — M-theory

**M-theory** is the conjectural non-perturbative completion of string theory, living in 11 dimensions. Its low-energy limit is 11D supergravity (§5.9.1), whose field content is the graviton, a 3-form potential $A_3$ with field strength $F_4 = dA_3$, and a gravitino (Level B; [D47-B15][D47-B44][D47-B51]). The fundamental objects are the **M2-brane** (membrane) and **M5-brane** (5-brane), the 11D analogs of the string and D-brane; their worldvolume theories are 2+1D and 5+1D superconformal field theories respectively (Level B; [D47-B44]).

The evidence for M-theory comes from the duality web: type IIA string theory at strong coupling is dual to M-theory compactified on a circle of radius $R_{11} = g_s \ell_s$ (so $g_s \to \infty$ corresponds to decompactification of the 11th dimension); the type IIB $SL(2,\mathbb Z)$ symmetry is the modular group of the torus $T^2$ on which M-theory is compactified; heterotic strings are dual to M-theory on $K3\times S^1/\mathbb Z_2$ or on a Calabi–Yau with vector bundles (Level C; [D47-B15][D47-B44]). The D0-brane of type IIA is identified with the Kaluza–Klein momentum mode of the 11th dimension, and the D4-brane with the M5-brane wrapped on the circle — these identifications are non-trivial consistency checks (Level B/C).

What is *not* known: there is no complete non-perturbative definition of M-theory. Matrix theory [D47-B17] — the conjecture that M-theory in flat 11D is described by the large-$N$ limit of supersymmetric matrix quantum mechanics (the dimensional reduction of 10D $\mathcal N=1$ SYM to 0+1D) — provides a definition for the flat-space, infinite-momentum-frame sector but not for general backgrounds or finite $N$. M-theory remains a conjectural framework: its existence is supported by the consistency of the duality web and by the absence of contradictions, but it lacks a first-principles definition (Level D for the full conjecture; Level B/C for individual duality links).

## 6.4 Framework D — F-theory

**F-theory** [D47-B13] is a geometric reformulation of type IIB string theory in which the axio-dilaton $\tau = C_0 + i e^{-\Phi}$ is interpreted as the complex structure modulus of an auxiliary elliptic curve fibered over the 10D base. The 12D picture — an elliptic fibration over a 10D base with total space of complex dimension 6 — is not a fundamental 12D theory but a geometric encoding of the non-perturbative type IIB physics: $(p,q)$-strings and 7-branes appear as singular fibers of the elliptic fibration (Level B for the geometric construction; Level C for its interpretation as a fundamental theory).

F-theory's power is that it makes non-perturbative type IIB effects — $(p,q)$-string webs, 7-brane monodromies, non-perturbative gauge groups — geometrically manifest. The gauge group on 7-branes is determined by the singularity type of the elliptic fiber (Kodaira classification: $I_n \to SU(n)$, $II^* \to E_8$, etc.), and matter arises from intersections of 7-branes (Level B; [D47-B13][D47-B44]). F-theory has become a major tool for model building: F-theory GUTs can realize grand unified groups like $SU(5)$ or $SO(10)$ with realistic matter content, and F-theory flux compactifications provide a rich landscape of vacua (Level C; §6.7, §10.2).

## 6.5 Framework E — D-brane dynamics

**D-brane dynamics** treats D-branes not as fixed backgrounds but as dynamical objects with their own worldvolume field theories. A stack of $N$ coincident D$p$-branes supports a $U(N)$ gauge theory with $\mathcal N=4$ supersymmetry (for D3-branes in type IIB) or reduced supersymmetry for other branes and backgrounds (Level B; [D47-B14][D47-B58]). The DBI action (§5.5.1) governs the brane's embedding and gauge fields; the CS action (§5.5.2) governs its RR charges; open strings ending on the brane give the gauge bosons and matter (Level B).

**Matrix theory** [D47-B17] is the extreme limit of D-brane dynamics: M-theory in flat 11D, viewed in the infinite-momentum frame, is described by the large-$N$ limit of $N$ D0-branes — a $U(N)$ supersymmetric matrix quantum mechanics obtained by dimensional reduction of 10D $\mathcal N=1$ SYM. The conjecture is that this matrix model *is* M-theory in that sector: the graviton is a bound state of D0-branes, and scattering amplitudes computed in the matrix model reproduce 11D supergravity amplitudes (Level C; [D47-B17][D47-B44]). Matrix theory is the most concrete non-perturbative formulation of M-theory but is limited to flat space and the infinite-momentum frame.

D-brane dynamics also underlies **brane cosmology** (§6.8) and **brane inflation** (§7.3): branes moving in extra dimensions, colliding, or wrapping cycles can produce cosmological signatures (Level C; [D47-B74][D47-B75][D47-B76]).

## 6.6 Framework F — Gauge/gravity duality

**Gauge/gravity duality** — the AdS/CFT correspondence and its generalizations — is the framework in which a $d$-dimensional quantum field theory is equivalent to a $(d+1)$-dimensional gravitational theory. The original Maldacena conjecture [D47-B20] relates type IIB on $AdS_5\times S^5$ to $\mathcal N=4$ SYM; generalizations include AdS$_4$/CFT$_3$ (M2-branes), AdS$_7$/CFT$_6$ (M5-branes), AdS$_3$/CFT$_2$ (D1-D5 system), and non-AdS holography (flat space, de Sitter, celestial) (Level B/C for established cases; Level D for conjectural extensions; [D47-B23][D47-B50][D47-B64]).

The framework's power is that it provides a *non-perturbative definition* of quantum gravity in asymptotically AdS spacetimes: the bulk gravitational theory is defined by the boundary CFT, which is a well-defined quantum field theory. This inverts the usual logic — gravity is not fundamental but emergent from a lower-dimensional quantum theory (Level C; [D47-B38][D47-B83]). The holographic dictionary (§5.8.3) maps bulk fields to boundary operators, bulk geometry to boundary RG flow, and bulk entanglement to boundary entanglement entropy (§4.9).

**AdS/QCD** applies the framework to QCD-like theories: a 4D gauge theory with confinement and chiral symmetry breaking can be modeled by a 5D gravitational theory with a hard or soft wall, reproducing Regge trajectories and meson spectra (Level C; [D47-B61][D47-B62]). **AdS/CMT** (condensed matter theory) applies it to strongly correlated electron systems: strange metals, high-$T_c$ superconductors, and quantum Hall systems have holographic duals described by black holes or branes in AdS (Level C; [D47-B61][D47-B62]). These applications are *models* — they capture qualitative features but are not derived from string theory first principles.

## 6.7 Framework G — String phenomenology

**String phenomenology** asks whether string theory can reproduce the observed particle physics — the Standard Model or a modest extension. The main approaches (Level C; [D47-B9][D47-B46][D47-B74]):

- **Heterotic compactifications**: the $E_8\times E_8$ heterotic string compactified on a CY threefold with a gauge bundle can yield $SU(5)$ or $SO(10)$ GUT groups with three generations of matter; realistic models exist but require fine-tuning of moduli and fluxes (Level C; [D47-B46]).
- **Intersecting brane models**: type II strings with D-branes intersecting at angles in the internal space give chiral matter from open strings localized at intersections; realistic Standard Model-like spectra have been constructed (Level C; [D47-B46]).
- **Flux vacua**: the landscape of flux compactifications (§5.7.3) contains vacua with Standard Model-like gauge groups and matter, but the vast majority have wrong cosmological constants or unstable moduli (Level C; [D47-B39][D47-B40]).
- **MSSM constructions**: the Minimal Supersymmetric Standard Model can be embedded in string theory with moduli stabilized by fluxes; the challenge is achieving the correct Yukawa couplings, CP violation, and neutrino masses simultaneously (Level C).

The status of string phenomenology is honest: no compactification has been shown to reproduce *exactly* the Standard Model with all its parameters, and the landscape makes the search for a unique vacuum problematic (Level D; §12.3, §12.5). String phenomenology is thus a research program, not a completed theory.

## 6.8 Framework H — Extra-dimensional models

**Extra-dimensional models** are string-inspired or string-derived models with large or warped extra dimensions accessible to gravity but not to Standard Model fields. The two canonical examples (Level C; [D47-B77][D47-B78]):

- **ADD (Arkani-Hamed–Dimopoulos–Dvali)**: $n$ large flat extra dimensions of size $R$, with Standard Model fields confined to a 3-brane and only gravity propagating in the bulk. The 4D Planck mass is $M_{\rm Pl}^2 = M_{*}^{n+2} R^n$, so $M_* \sim$ TeV is possible if $R \\sim 10^{(30/n)-17}$ cm — for $n=2$, $R \\sim$ mm, testable by table-top gravity experiments (Level C; [D47-B77]).
- **Randall–Sundrum (RS)**: a single warped extra dimension with metric $ds^2 = e^{-2ky}\,dx_\mu dx^\mu + dy^2$, where $k$ is the AdS curvature and $y$ the extra coordinate. The warp factor $e^{-ky}$ generates the hierarchy between the Planck scale and the TeV scale: $M_{\rm Pl}^2 = M_5^3/k \cdot (1 - e^{-2\pi kR})$, and the Kaluza–Klein graviton masses are $m_n \\sim n\pi k e^{-\pi kR}$ — TeV-scale resonances accessible at colliders (Level C; [D47-B78]).

These models are *not* full string theory — they are effective field theories motivated by string ideas — but they illustrate how extra dimensions can solve the hierarchy problem and produce testable signatures (Level C; Part 8 constraints).

## 6.9 Framework I — SYK/JT gravity

**SYK/JT gravity** (§4.10) is the toy-model framework for holography and quantum chaos. The SYK model [D47-B28][D47-B29] is a solvable quantum-mechanical model with maximal chaos and a JT-gravity dual; JT gravity itself [D47-B27][D47-B95] is an exactly solvable 2D dilaton gravity equivalent to a matrix integral. These models provide a *controlled* arena for studying holography, entanglement, and the emergence of spacetime without the complications of realistic string compactifications (Level B for the models; Level C/D for their relevance to full quantum gravity).

## 6.10 Framework J — Landscape and swampland

The **landscape** framework classifies the vacua of string theory: the exponentially many metastable compactifications with different low-energy physics (§5.7, §6.7). The **swampland** framework classifies which effective field theories *cannot* arise from string theory — the "swampland" of consistent-looking but string-inconsistent EFTs [D47-B24]. The swampland conjectures — the weak gravity conjecture, the distance conjecture, the no-global-symmetries conjecture, the de Sitter conjecture — are constraints on low-energy physics derived (conjecturally) from string theory consistency (Level C/D; §12.4).

The landscape/swampland framework is the arena of the central debate about string theory's predictivity: if the landscape is vast and the swampland constraints are weak, string theory may not uniquely predict our universe; if the swampland is strong, it may rule out most EFTs including those relevant to cosmology (Level D; §12.3, §12.5).

## 6.11 Model comparison table

| Framework | Dimension | SUSY | Chiral? | Non-pert. defined? | Phenomenology | Status |
|-----------|-----------|------|---------|-------------------|---------------|--------|
| Bosonic string | 26 | No | No | No | None | Toy model |
| Type I | 10 | N=1 | No | Via M-theory | Limited | Perturbative OK |
| Type IIA | 10 | N=(1,1) | After CY | Via M-theory | Limited | Perturbative OK |
| Type IIB | 10 | N=(2,0) | After CY | Via F-theory/M | AdS/CFT, flux | Perturbative OK |
| Heterotic SO(32) | 10 | N=1 | Yes | Via M-theory | GUTs possible | Perturbative OK |
| Heterotic E8×E8 | 10 | N=1 | Yes | Via M-theory | Best GUT candidate | Perturbative OK |
| M-theory | 11 | N=1 | — | Conjectural | Via compactification | Non-pert. conjecture |
| F-theory | 12 (geom.) | — | — | Geometric | GUTs, flux | Reformulation |
| D-brane dyn. | p+1 | Varies | Varies | Solitonic | Gauge theories | EFT valid |
| AdS/CFT | d+1 | Varies | Varies | Boundary-defined | QCD, CMT | Conjecture (strong) |
| String pheno. | 4 (compact.) | N=1 | Yes | Landscape | SM-like vacua | Research program |
| Extra-dim. | 4+n | Varies | Varies | EFT | Hierarchy, KK | EFT models |
| SYK/JT | 0+1 / 1+1 | Varies | No | Exact (toy) | Quantum chaos | Toy model |
| Landscape/swampland | Varies | Varies | Varies | Classification | Vacua statistics | Conjectural |

**Interpretation.** The frameworks are not independent theories but different *windows* onto the same conjectural non-perturbative structure. The perturbative superstring theories are mathematically consistent (Level B); their dualities and the M-theory/F-theory frameworks are strongly supported conjectures (Level C); the landscape's phenomenological viability and the swampland's constraints are active research areas (Level C/D). No framework has been experimentally confirmed (Level D for all phenomenological claims; Part 8 documents constraints).

## WORKED EXAMPLE 6 — The heterotic gauge group and anomaly cancellation

**Context.** The heterotic string's gauge group is determined by compactifying 16 of the 26 bosonic dimensions on a torus or orbifold. This example shows how $E_8\times E_8$ arises and why anomaly cancellation requires it.

**Governing relations.** The heterotic string has left-moving superstring (10D, $c_L=15$) and right-moving bosonic string (26D, $c_R=26$). The 16 extra right-moving dimensions are compactified on a torus $T^{16}/\Gamma$ where $\Gamma$ is a lattice. For modular invariance, the lattice must be even, self-dual, and have no roots of length² < 4 — the **Niemeier lattices**. There are exactly 24 such lattices in 24 dimensions; in 16 dimensions there are exactly two: the root lattice of $E_8\times E_8$ and the root lattice of $SO(32)$ (Level B; [D47-B43][D47-B44]).

**Calculation.** The gauge group is the automorphism group of the lattice. For $E_8\times E_8$: each $E_8$ has rank 8, total rank 16, dimension $248 + 248 = 496$ — matching the number of gauge bosons required by anomaly cancellation (the gauge group must have dimension 496 for the heterotic string, since $SO(32)$ also has dimension $32\cdot31/2 = 496$). Check: $\dim E_8 = 248$, so $2\times248 = 496$; $\dim SO(32) = 496$. Both give 496 gauge bosons — the two allowed gauge groups are the only ones with the right dimension and anomaly-free spectrum (Level B; [D47-B8][D47-B43]).

The $E_8\times E_8$ lattice is preferred phenomenologically because $E_8$ contains $SU(5)$ and $SO(10)$ as subgroups, allowing GUT breaking to the Standard Model; $SO(32)$ does not contain $SO(10)$ in the same way (Level C; [D47-B46]).

**Unit check.** The lattice is dimensionless (a mathematical object). The gauge group dimension 496 is a pure number (count of generators). The rank 16 matches the number of compactified dimensions. No units involved — this is a consistency/counting argument.

**Interpretation.** The heterotic gauge group is not chosen but *derived*: modular invariance of the worldsheet CFT forces the compactification lattice to be one of exactly two Niemeier lattices, giving $E_8\times E_8$ or $SO(32)$. This is one of string theory's most elegant results — the gauge group emerges from consistency, not assumption (Level B; [D47-B43][D47-B44]). The physical significance — that Nature might "prefer" $E_8\times E_8$ for GUT breaking — is Level C conjecture.

## FIGURE DESCRIPTION 6 — The duality web and framework hierarchy

**Figure 6 (conceptual diagram).** A network diagram showing the duality web: five superstring theories (Type I, IIA, IIB, heterotic SO(32), heterotic E8×E8) as nodes arranged around a central "M-theory" node in 11D, with arrows labeled T-duality, S-duality, and U-duality connecting them; F-theory shown as a geometric reformulation of IIB; D-branes and M-branes as solitonic objects; AdS/CFT as a holographic duality connecting string theory to gauge theory; SYK/JT as a toy-model limit; the landscape/swampland as the classification of vacua. Caption: "The five perturbative superstring theories are dual descriptions of a single conjectural M-theory, unified by T-, S-, and U-dualities. F-theory is a geometric reformulation of IIB; D-branes are the non-perturbative solitons; AdS/CFT provides a holographic definition in asymptotically AdS spacetimes; SYK/JT are solvable toy models; the landscape/swampland classify the vacua. Status: dualities Level B/C; M-theory existence Level C/D; phenomenology Level C/D."

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          6 (COMPLETE)
CURRENT CHAPTER:       Ch. 6 — Theoretical Frameworks & Models
COMPLETED SECTIONS:    Parts 1–5 complete; Part 6 complete (§§6.1–6.11, this installment)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see TOC_AND_ALLOCATION.md)
                       Part 7 §§7.1–7.9; Part 8 §§8.1–8.7; Part 9 §§9.1–9.7;
                       Part 10 §§10.1–10.10; Part 11 §§11.1–11.10;
                       Part 12 §§12.1–12.12; Part 13 §§13.1–13.12;
                       Part 14 §§14.1–14.7; Part 15 §§15.1–15.6
APPROXIMATE WORD COUNT: Inst-01 ~6,941 + Inst-02 ~8,059 + Inst-03 ~7,269 +
                       Inst-04 ~6,368 + Inst-05 ~4,776 + Inst-06 ~3,777 =
                       ~37,190 of 90,000 target (~41%) cumulative
SOURCES CONSULTED:     [D47-B7]–[D47-B17], [D47-B19], [D47-B20], [D47-B23],
                       [D47-B24], [D47-B28], [D47-B29], [D47-B38], [D47-B39],
                       [D47-B40], [D47-B42]–[D47-B44], [D47-B46], [D47-B50],
                       [D47-B61], [D47-B62], [D47-B64], [D47-B74]–[D47-B78],
                       [D47-B83], [D47-B95]
EQUATIONS DOCUMENTED:  Five superstring theories (Type I, IIA, IIB, hetero
                       SO(32), hetero E8×E8); M-theory 11D SUGRA; M2/M5-branes;
                       matrix theory U(N) SYM → 0+1D; F-theory elliptic
                       fibration and Kodaira singularities; D-brane DBI/CS;
                       AdS/CFT dictionary; 't Hooft limit; ADD relation
                       M_Pl² = M_*^{n+2} R^n; RS warp factor and KK masses;
                       heterotic gauge group from Niemeier lattices (dim 496);
                       SYK/JT as toy models; landscape/swampland conjectures
IMPORTANT CONCEPTS ESTABLISHED: framework taxonomy (A–J); tachyon instability;
                       GSO projection → spacetime SUSY; five consistent theories;
                       M-theory as conjectural non-perturbative completion;
                       matrix theory as M-theory definition attempt; F-theory
                       geometric reformulation; D-brane worldvolume gauge
                       theories; gauge/gravity duality generalizations;
                       AdS/QCD and AdS/CMT as models; string phenomenology
                       approaches (heterotic, intersecting branes, flux
                       vacua, MSSM); ADD and RS extra-dimensional models;
                       SYK/JT toy models; landscape/swampland framework;
                       model comparison table
CROSS-REFERENCES CREATED: D17 (GR as low-energy limit), D21 (QFT as dual),
                       D22 (SM vs string GUTs), D24 (QI via holography),
                       D26/D27 (AdS/CMT), D33 (brane cosmology), D34 (BH via
                       D-branes), D45 (collider constraints), D46 (alt QG),
                       D48 (dark sector candidates), D49 (chaos via SYK),
                       D50 (emergence via holography)
UNRESOLVED RESEARCH QUESTIONS: M-theory non-perturbative definition; landscape
                       predictivity; de Sitter problem; string phenomenology
                       viability; swampland conjecture proofs
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-07.md — Part 7
                       (Physical Phenomena & Mechanisms, §§7.1–7.9):
                       string scattering; spectrum phenomena; brane phenomena;
                       compactification phenomena; duality phenomena;
                       holographic phenomena; BH string phenomena; SYK/JT
                       phenomena; phenomenological phenomena. Estimated
                       ~8,000–9,000 words; may extend into Part 8.
INSTALLMENT PLAN STATUS: 9-installment plan extended to ~12 installments
                       (realized: ~5–8k words/inst); TOC ledger updated.
```
