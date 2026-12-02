---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-02.md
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
actual_word_count: "8,059 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 of 9 (Part 2 complete; Part 3 complete)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum field theory (PHYS-D21), special relativity (PHYS-D16), general relativity foundations (PHYS-D17), quantum mechanics (PHYS-D20), Lie groups and differential geometry (PHYS-D03)"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Veneziano 1968; Nambu 1970/1974; Goto 1971; Nielsen 1972; Ramond 1971; Neveu–Schwarz 1972; Gliozzi–Scherk–Olive 1977; Green–Schwarz 1984; CHSW 1985"
secondary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Zwiebach; Kiritsis; Tong; Witten colloquium; Green 1999 history"
known_limitations: "Installments 3–9 pending; Parts 4–15 incomplete; Part 2 §§2.8–2.10 and Part 3 completed here"
next_installment: "PHYS-D47-Inst-03.md (Part 4 §§4.1–4.6 — mathematical foundations I)"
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
ACTUAL WORD COUNT:      8,059 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 9 (Part 2 complete; Part 3 complete)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum field theory (PHYS-D21), special relativity (PHYS-D16), general relativity foundations (PHYS-D17), quantum mechanics (PHYS-D20), Lie groups and differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Veneziano 1968; Nambu 1970/1974; Goto 1971; Nielsen 1972; Ramond 1971; Neveu–Schwarz 1972; Gliozzi–Scherk–Olive 1977; Green–Schwarz 1984; CHSW 1985
SECONDARY SOURCES:      Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Zwiebach; Kiritsis; Tong; Witten colloquium; Green 1999 history
KNOWN LIMITATIONS:      Installments 3–9 pending; Parts 4–15 incomplete; Part 2 §§2.8–2.10 and Part 3 completed here
NEXT INSTALLMENT:       PHYS-D47-Inst-03.md (Part 4 §§4.1–4.6 — mathematical foundations I)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.8–2.10 (completion of Part 2), Part 3 §§3.1–3.11 (complete) · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT


![PHYS-D47 String Theory and Higher-Dimensional Physics: Open-string excitation spectrum m²=4N/α′](assets/plots/string_spectrum.png) <!-- asset:PHYS-D47-string_spectrum.png -->
## 2.8 2005–2026: swampland, holographic information, toy models, and the amplitudes revolution

The two decades since 2005 transformed string theory's research program in four directions: the attempt to turn the landscape into a constraint (the swampland program); the resolution-in-principle of the black-hole information paradox in solvable holographic models; the birth and maturation of SYK/JT gravity as a laboratory for quantum gravity; and a radical reformulation of scattering amplitudes. Each is treated below; where the status is conjectural it is tagged Level D/E.

### 2.8.1 The swampland program (2005–present)

The landscape counting of §2.7 answered *how many* vacua exist but not *which* are consistent. In 2007 Ooguri and Vafa proposed inverting the question: rather than enumerating string vacua, ask which low-energy effective field theories (EFTs) admit a consistent UV completion in quantum gravity — conjecturing that the answer is a vanishingly small subset of all EFTs, whose complement they called the **swampland** [D47-B24]. The framework proposed two seed conjectures, both still conjectural (Level D/E):

- **The distance conjecture:** as one moves to infinite distance in field space, an infinite tower of states becomes exponentially light, $m \sim M_{\rm Pl}\, e^{-\alpha\,\Delta\phi}$ with $\alpha$ of order unity. This forbids, among other things, arbitrarily large-field inflationary potentials flat enough for eternal inflation.
- **The weak gravity conjecture (WGC):** in any consistent quantum-gravity EFT, gravity must be the weakest force — there must exist a particle whose charge-to-mass ratio exceeds the extremal black-hole bound, so extremal black holes can decay. This implies, for example, that the Standard Model's hypercharge must admit sufficiently light charged states.

Neither conjecture is proven from a non-perturbative definition of string theory (which does not exist), and each has spawned families of variants — the refined distance conjecture, the cobordism conjecture, the no-global-symmetries conjecture, the trans-Planckian censorship conjecture — whose consistency remains active research (Level D; src: [D47-B24][D47-B39][D47-B41]). The swampland program's significance is methodological: it is the first sustained attempt to derive *low-energy* constraints from quantum gravity alone, and a proved conjecture would convert string theory from a theory that accommodates physics into one that excludes it. Its connection to cosmology is direct: the distance and TPC conjectures place sharp constraints on inflationary models, potentially making early-universe cosmology a testing ground for quantum gravity (Level C/D for the logical structure; Level E for near-term falsifiability).

### 2.8.2 The de Sitter controversy (2006–present)

KKLT [D47-B19] had claimed metastable de Sitter vacua via an anti-D3-brane uplift in a warped throat. Beginning in the 2010s, a sustained critique argued the uplift is inconsistent: analyses of anti-brane backreaction in Klebanov–Strassler throats suggested perturbative instability or failure to produce a genuine metastable dS solution, and no-go theorems for dS in broad classes of compactifications accumulated (Level C/D; unresolved — see Part 12 §12.5). The stakes are high: the observed universe accelerates (positive cosmological constant, Level A observationally), so if string theory cannot produce dS vacua, either the landscape program is in trouble or our vacuum is a time-dependent state rather than a stationary dS minimum. Some swampland conjectures actively *predict* the absence of stable dS vacua, making this a direct confrontation between the theory's structure and its phenomenological requirements. Status as of the cutoff: unresolved; KKLT-type constructions are neither ruled out nor established (Level D).

### 2.8.3 Islands and the Page curve (2019–2021)

The black-hole information paradox — whether information falling into a black hole is lost when it evaporates — was sharpened in 2019–2020. Almheiri, Engelhardt, Marolf, and Maxfield showed that the entanglement entropy of Hawking radiation, computed via the Ryu–Takayanagi surface [D47-B30] and its covariant generalization [D47-B31], is modified by the inclusion of an **island**: a region behind the horizon whose generalized entropy contributes to the radiation's entanglement wedge [D47-B26]. The resulting entropy follows the **Page curve** — rising during early evaporation, peaking near the Page time, then decreasing — the signature of unitary evaporation rather than information loss. The same result was reproduced in the exactly solvable Jackiw–Teitelboim (JT) gravity model coupled to matter [D47-B27] and via replica wormholes in the gravitational path integral. Evidence status: Level B for the toy models (JT gravity + bath is a well-defined 2D quantum gravity theory with an explicit Page curve); Level C/D for extrapolation to realistic four-dimensional black holes, where the island prescription's first-principles derivation remains incomplete. The paradox is widely regarded as resolved *in principle* within holographic quantum gravity; whether the resolution survives without supersymmetry, without a holographic boundary, and for astrophysical black holes is open (Level D). Foundational framing of the paradox belongs to D34.

### 2.8.4 SYK, JT gravity, and quantum chaos (2015–present)

In 2015 Kitaev introduced (in unpublished KITP lectures) a toy model of $N$ Majorana fermions with random all-to-all $q$-body interactions — the **SYK model** — as a possible holographic dual to near-extremal black holes [D47-B29]; the condensed-matter precursor is the Sachdev–Ye model of a random quantum Heisenberg magnet with a conformally invariant, gapless ground state [D47-B28]. The SYK model is remarkable for being simultaneously (i) exactly solvable in the large-$N$ limit, (ii) maximally chaotic — its out-of-time-ordered correlator (OTOC) grows as $e^{\lambda_L t}$ with Lyapunov exponent saturating the Maldacena–Shenker–Stanford bound $\lambda_L \le 2\pi k_B T/\hbar$ [D47-B25], and (iii) dual to a two-dimensional dilaton gravity theory — **JT gravity** — whose Schwarzian boundary mode describes near-horizon extremal-black-hole physics [D47-B27]. Stanford and Witten gave a precise fermionic localization of the Schwarzian theory that made the SYK↔JT correspondence quantitative [D47-B27]. JT gravity is additionally solvable as a matrix integral over boundary geometries, connecting holography to random matrix theory. The significance: for the first time, a controlled, non-supersymmetric toy model reproduces the Page curve, the chaos bound saturation, and key features of black-hole microstate counting without appeal to string theory's full machinery — evidence that holographic information dynamics is more universal than string theory itself (Level B for the toy-model facts; Level C for the inference that real black holes behave this way).

### 2.8.5 The amplitudes revolution (2009–present)

Parallel to the holographic developments, a third front transformed how scattering amplitudes are computed. Feynman-diagram methods obscure the amplitude's intrinsic structure — gauge redundancy and spacetime locality are built into the formalism rather than emerging from it. Starting with Witten's twistor-string proposal (2003) and accelerating after 2009, a series of developments revealed that amplitudes possess far simpler, more geometric representations: the **amplituhedron** of Arkani-Hamed and Trnka, a positive-geometry object in momentum-twistor space whose volume equals the planar $\mathcal{N}=4$ super-Yang–Mills amplitude without reference to Feynman diagrams, spacetime, or even quantum mechanics [D47-B32]; the **CHY formalism** of Cachazo, He, and Yuan, expressing tree-level amplitudes of gravity and gauge theory as contour integrals over punctured-sphere moduli space constrained by scattering equations [D47-B33]; and the broader positive-Grassmannian, cluster-algebra, and motivic structures that reorganized our understanding of quantum field theory itself [D47-B67][D47-B73]. These results are Level B as mathematical theorems; their interpretation — whether amplitudes reveal a deeper, non-spatiotemporal formulation of physics — remains Level D/E philosophy.

### 2.8.6 Status summary at the cutoff

As of 2026-11-24, string theory occupies a paradoxical position. Its perturbative and holographic toy-model sectors are the most mathematically developed parts of quantum gravity (Level B); its non-perturbative completion (M-theory) and its connection to our universe (vacuum selection, dS, Standard Model embedding) remain conjectural (Level D/E). The field's center of gravity has shifted from "constructing the theory" to "constraining it": the swampland program, holographic information theory, and amplitudes each ask what quantum gravity *forbids* or *requires*, rather than what it *is*. Whether this constraint-based strategy can compensate for the absence of experimental access is the question Part 12 will confront directly.

## 2.9 Historical controversies and methodological disputes

String theory's history is unusually rich in controversy because the absence of experimental adjudication forces disputes to be settled (or not) by internal consistency and taste. The principal controversies, stated fairly:

**(a) Dual model vs. QCD (1968–1974).** The dual resonance model was proposed as a theory of hadrons and was *displaced* by QCD, which explained the same Regge trajectories as consequences of quark confinement and gluon exchange rather than as fundamental strings. The string was not "wrong" — it correctly predicted linear trajectories and duality — but it was an effective description at hadronic scales, not a fundamental theory; whether the same mathematical structure survives at the Planck scale is what modern string theory asserts and experiment cannot check.

**(b) Rise, fall, and rebirth (1974–1984).** The decade in which string theory lost its problem (hadronic physics was solved by QCD) and nearly died, then was resurrected by anomaly cancellation — evidence both for the power of consistency-driven research and for its fragility. See Green's historical account [D47-B82].

**(c) "Not even wrong" and falsifiability (2000s–present).** Critics (most prominently Smolin and Woit) argue that string theory makes no testable predictions and therefore falls outside empirical science; defenders (Witten, Polchinski) respond that the theory is young, its scale inaccessible, and its internal consistency checks are legitimate evidence. The dispute is about the demarcation of science; Polchinski's landscape review [D47-B41] is the most balanced primary treatment of the predictivity question.

**(d) Landscape vs. uniqueness.** Does the existence of $\sim 10^{100}$ or more vacua [D47-B18][D47-B39][D47-B40] mean string theory has no unique predictions, or that the theory is more like biology (a space of viable solutions) than like Newtonian mechanics (a unique law)? Unresolved; treated in Part 12.

**(e) The anthropic principle.** Even granting the landscape, using observer-selection to explain the cosmological constant or the gauge hierarchy is philosophically contested: it converts a physical question (why these parameters?) into a statistical one. Both positions are Level E as physical claims — the dispute is about methodology, not evidence.

**(f) Holography: discovery or conjecture?** Maldacena's conjecture [D47-B20] is supported by overwhelming internal consistency for the maximally supersymmetric case, but its extension to realistic theories involves uncontrolled approximations; the islands/Page-curve results of §2.8.3 have shifted the debate toward "deep truth" without settling it.

**(g) Mathematical beauty as evidence.** String theory's most persuasive internal arguments are aesthetic-mathematical: the uniqueness of the critical dimension, anomaly cancellation, mirror symmetry, the amplituhedron's positive geometry. Critics argue beauty is not evidence; proponents argue that in a theory with no experimental input, mathematical coherence is the only arbiter. This methodological disagreement underlies most of the others.

## 2.10 Key figures and priority questions

The following table records the principal contributors, their contributions, and the priority questions that survive in the historical record. Dates are publication years of the cited work; bibliography keys resolve to `plan/BIBLIOGRAPHY.md`.

| Figure | Key contribution | Work / citation | Dates |
|---|---|---|---|
| G. Veneziano | Crossing-symmetric dual amplitude | [D47-B1] Nuovo Cimento A 57 (1968) | 1968 |
| Y. Nambu | String action, quantization program; later M-theory matrix ideas | [D47-B2]; matrix theory [D47-B17] | 1970–97 |
| T. Goto | Independent Nambu–Goto action | [D47-B3] Prog. Theor. Phys. 46 (1971) | 1971 |
| H. B. Nielsen | Fermionization precursor; worldsheet path integral | [D47-B4] Nucl. Phys. B 36 (1972) | 1972 |
| P. Ramond | Ramond sector, worldsheet fermions | [D47-B5] Phys. Rev. D 3 (1971) | 1971 |
| A. Neveu, J. H. Schwarz | NS sector, dual pion model | [D47-B6] Nucl. Phys. B 31 (1972) | 1972 |
| F. Gliozzi, J. Scherk, D. Olive | GSO projection → spacetime supersymmetry | [D47-B7] Nucl. Phys. B 122 (1977) | 1977 |
| J. Scherk, J. H. Schwarz | String reinterpretation as quantum gravity | (context; see [D47-B49]) | 1974 |
| M. B. Green, J. H. Schwarz | Anomaly cancellation → first superstring revolution | [D47-B8] Phys. Lett. B 149 (1984) | 1984 |
| P. Candelas, G. Horowitz, A. Strominger, E. Witten | Calabi–Yau compactification | [D47-B9] Nucl. Phys. B 258 (1985) | 1985 |
| T. H. Buscher | T-duality | [D47-B10] Phys. Lett. B 194 (1987) | 1987 |
| C. Montonen, D. Olive | Electric–magnetic duality conjecture | [D47-B11] Phys. Lett. B 72 (1977) | 1977 |
| N. Seiberg, E. Witten | Exact S-duality in $\mathcal{N}=4$ SYM | [D47-B12] Nucl. Phys. B 426 (1994) | 1994 |
| C. Vafa | F-theory | [D47-B13] Nucl. Phys. B 469 (1996) | 1996 |
| J. Polchinski | D-branes as RR-charged solitons | [D47-B14] Phys. Rev. Lett. 75 (1995) | 1995 |
| E. Witten | M-theory conjecture | [D47-B15] Nucl. Phys. B 443 (1995) | 1995 |
| A. Strominger, C. Vafa | Microscopic BH entropy | [D47-B16] Phys. Lett. B 379 (1996) | 1996 |
| T. Banks, W. Fischler, S. H. Shenker, L. Susskind | Matrix theory | [D47-B17] Phys. Rev. D 55 (1997) | 1997 |
| R. Bousso, J. Polchinski | Flux-vacuum counting | [D47-B18] JHEP 0006 (2000) | 2000 |
| S. Kachru, R. Kallosh, A. Linde, S. P. Trivedi | KKLT de Sitter vacua | [D47-B19] Phys. Rev. D 68 (2003) | 2003 |
| J. Maldacena | AdS/CFT conjecture | [D47-B20] ATMP 2 (1998) | 1997–98 |
| S. S. Gubser, I. R. Klebanov, A. M. Polyakov | AdS/CFT correlators | [D47-B21] Phys. Lett. B 428 (1998) | 1998 |
| E. Witten | AdS/CFT dictionary | [D47-B22] ATMP 2 (1998) | 1998 |
| O. Aharony et al. | Comprehensive AdS/CFT review | [D47-B23] Phys. Rep. 323 (2000) | 2000 |
| H. Ooguri, C. Vafa | Swampland conjectures | [D47-B24] Nucl. Phys. B 766 (2007) | 2007 |
| J. Maldacena, S. H. Shenker, D. Stanford | Chaos bound $\lambda_L \le 2\pi k_B T/\hbar$ | [D47-B25] JHEP 08 (2016) | 2016 |
| A. Almheiri et al. | Islands / Page curve | [D47-B26] JHEP 12 (2019) | 2019 |
| D. Stanford, E. Witten | SYK ↔ Schwarzian localization | [D47-B27] JHEP 10 (2017) | 2017 |
| S. Sachdev, J. Ye | Random Heisenberg magnet (SYK precursor) | [D47-B28] Phys. Rev. Lett. 70 (1993) | 1993 |
| A. Kitaev | SYK model | [D47-B29] KITP lectures (2015) | 2015 |
| S. Ryu, T. Takayanagi | Holographic entanglement entropy | [D47-B30] Phys. Rev. Lett. 96 (2006) | 2006 |
| V. E. Hubeny, M. Rangamani, T. Takayanagi | Covariant RT formula | [D47-B31] JHEP 07 (2007) | 2007 |
| N. Arkani-Hamed, J. Trnka | Amplituhedron | [D47-B32] JHEP 10 (2014) | 2014 |
| F. Cachazo, S. He, E. Y. Yuan | CHY scattering equations | [D47-B33] JHEP 07 (2014) | 2014 |
| N. Seiberg | Mirror symmetry precursor (moduli space) | [D47-B34] Nucl. Phys. B 303 (1988) | 1988 |
| E. Witten | Mirror symmetry and topological field theory | [D47-B35] 1998 | 1998 |
| A. Strominger | Black-hole thermodynamics lectures | [D47-B36] arXiv:hep-th/9712251 | 1997 |
| T. Banks | Holographic RG | [D47-B37] arXiv:hep-th/9911068 | 1999 |
| L. Susskind | Holographic principle | [D47-B38] J. Math. Phys. 36 (1995) | 1995 |
| F. Denef, M. R. Douglas | Flux-vacuum statistics | [D47-B39] JHEP 0405 (2004) | 2004 |
| L. Susskind | Anthropic landscape | [D47-B40] arXiv:hep-th/0302219 | 2003 |
| J. Polchinski | Landscape review | [D47-B41] arXiv:hep-th/0603249 | 2006 |

**Priority disputes worth recording.** (i) The Nambu–Goto action: Nambu's 1970 preprint and Goto's 1971 published paper are independent; priority is shared, with Nielsen's contemporaneous path-integral formulation a third route. (ii) The string interpretation of the Veneziano amplitude was reached by Nambu, Nielsen–Susskind, and others within months; the "birth of string theory" is properly dated to 1968–71 as a collective event. (iii) The D-brane: Polchinski's 1995 identification of RR charge is the standard citation, but the Dirichlet boundary condition is older and the dynamical brane was anticipated in 1989 work on open-string instantons — 1995 crystallized rather than invented the concept. (iv) AdS/CFT: the dictionary is a collective construction (Maldacena, Witten, Gubser–Klebanov–Polyakov) built on 't Hooft's large-$N$ limit. (v) The landscape: the counting is Bousso–Polchinski/Denef–Douglas; the *interpretation* as anthropic multiverse is Susskind's — physics and philosophy should not be conflated. Accurate attribution matters for Part 14's synthesis.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Sections 3.1–3.11 complete in this installment.)*

## 3.1 String concepts: worldsheet, tension, and the two kinds of string

A **fundamental string** is a one-dimensional object whose history sweeps a two-dimensional **worldsheet** $X^\mu(\tau,\sigma)$ in spacetime, with $\tau$ a timelike worldsheet coordinate and $\sigma$ a spacelike one. The string is characterized by two parameters: its **length** $\ell_s = \sqrt{\alpha'}$ and its **tension** $T = 1/(2\pi\alpha')$, where $\alpha'$ (the Regge slope parameter, historically) has dimensions of length² (energy⁻² in natural units) (Level B; [D47-B42][D47-B44]). The tension is an energy per unit length — the string's rest mass per unit length — and sets the mass scale of all string excitations.

The dynamics is governed by the **Nambu–Goto action** $S_{\rm NG} = -T\int d\tau\,d\sigma\,\sqrt{-\det(\partial_\alpha X^\mu \partial_\beta X_\mu)}$, the worldsheet area swept out, or equivalently the classically equivalent **Polyakov action** with an auxiliary worldsheet metric (Level B; detailed treatment in Part 4). Two structural facts organize everything that follows:

- **Conformal invariance.** The worldsheet theory is invariant under two-dimensional conformal (Weyl) transformations; this is not a symmetry one imposes but one that is *required* for consistency — it is what eliminates the would-be UV divergences of point-particle QFT and what produces the Virasoro algebra constraining the spectrum (Level B; Part 4 §4.2).
- **Closed vs. open strings.** A **closed string** has $\sigma$ periodic, $\sigma \sim \sigma + 2\pi$ (or $\pi$ conventions); it carries no endpoints and its massless sector contains the graviton. An **open string** has boundaries; its endpoints obey boundary conditions — **Neumann** ($\partial_\sigma X^\mu = 0$, free endpoints) or **Dirichlet** ($X^\mu = $ fixed, endpoints attached to a hypersurface) — and its massless sector contains gauge bosons (Level B; [D47-B42]). The choice of boundary conditions is not arbitrary: it determines which branes the string can end on and which gauge fields it carries (see §3.4).

The worldsheet/target-space distinction (§1.3) bears repeating because it is the source of most conceptual confusion: the *worldsheet* fields $X^\mu(\tau,\sigma)$ are the fundamental dynamical variables; the *target-space* fields — graviton $g_{\mu\nu}$, antisymmetric tensor $B_{\mu\nu}$, dilaton $\Phi$, gauge fields — are the massless modes of the quantized string, i.e., emergent fields in the spacetime the string propagates through. String theory is a quantum field theory *on the worldsheet* whose *target-space* interpretation is a theory of gravity and matter.

## 3.2 String spectrum: massless modes and the massive tower

Quantizing the worldsheet theory produces a discrete spectrum organized by oscillator levels. For the **closed bosonic string** in $D=26$, the mass-shell condition reads

$$\alpha' M^2 = 2(N + \tilde N - 2), \qquad N = \tilde N \ (\text{level matching}),$$

where $N,\tilde N$ are left/right oscillator level numbers and the constant $-2$ is the normal-ordering (zero-point) contribution. The ground state $N=\tilde N=0$ has $M^2 = -4/\alpha' < 0$: the **tachyon**, a fatal instability signaling that the bosonic string is not a viable vacuum (Level B as a mathematical fact; the bosonic theory is used pedagogically and as a warm-up, not as a candidate for nature). The first excited level $N=\tilde N=1$ is massless and contains, in the symmetric traceless sector, the **graviton** $g_{\mu\nu}$; the antisymmetric part gives the **$B$-field**; the trace gives the **dilaton** $\Phi$. This is the automatic-gravity result of §1.2(b): the graviton is unavoidable (Level B).

For the **superstring**, the GSO projection removes the tachyon and produces spacetime supersymmetry; the critical dimension is $D=10$ and the massless sector of Type II theories contains the graviton, dilaton, $B$-field, and their fermionic superpartners, while heterotic theories add a gauge sector (Level B; §2.3–2.4). The **open string** spectrum similarly yields a massless gauge boson at the first level.

Above the massless modes lies an infinite tower of **massive excitations** with $M^2 \sim n/\alpha'$ — string "resonances" spaced by the string scale. Two features matter physically: (i) the tower is the UV completion — virtual exchange of these states softens the high-energy behavior that diverges in point-particle QFT; (ii) it is why the theory is invisible to experiment, since every excitation costs $\sim \ell_s^{-1}$, far beyond accelerator reach (Level B for the mathematics; Level A for inaccessibility, §8.1). At high enough temperature the tower's density of states grows exponentially — the **Hagedorn temperature** $T_H \sim 1/(2\pi\sqrt{\alpha'})$ marks a limiting temperature beyond which the canonical ensemble diverges, interpreted variously as a phase transition to a winding-mode condensate (Level B for the divergence; Level C/D for the interpretation).

## 3.3 Supersymmetry on the worldsheet

Supersymmetry enters string theory at two distinct levels that are easily conflated:

- **Worldsheet supersymmetry** is a symmetry of the two-dimensional theory on the string's trajectory, relating bosonic and fermionic *worldsheet* fields. In the **RNS formalism** (Ramond–Neveu–Schwarz), one adds $D$ Majorana worldsheet fermions $\psi^\mu$ to the $D$ bosonic fields $X^\mu$; the resulting superconformal symmetry produces two sectors — Ramond (R) and Neveu–Schwarz (NS) — distinguished by periodic vs. antiperiodic boundary conditions for $\psi^\mu$ around the string [D47-B5][D47-B6]. The **GSO projection** then removes the tachyon and yields a spacetime-supersymmetric spectrum [D47-B7] (Level B). In the **Green–Schwarz (GS) formalism**, spacetime supersymmetry is made manifest by adding fermionic coordinates $\theta$ to superspace and imposing **κ-symmetry**, a local fermionic gauge symmetry that halves the physical fermionic degrees of freedom [D47-B43]. The two formalisms are related by field redefinition but differ in computational convenience: RNS is better for loop amplitudes and modular invariance; GS is better for manifest spacetime SUSY and for coupling to supergravity backgrounds.
- **Spacetime supersymmetry** is the resulting symmetry of the *target-space* theory — the low-energy supergravity and the string spectrum's boson–fermion degeneracy. It is what protects the massless modes, enables BPS saturation (§3.4), and makes anomaly cancellation possible (§2.3). The amount of spacetime supersymmetry ($\mathcal{N}=1,2,4$ in four dimensions) is fixed by the compactification geometry (§3.7).

The distinction matters because worldsheet SUSY does not *imply* spacetime SUSY automatically — it is the GSO projection plus the critical dimension that conspires to produce it, and only for specific projections does the resulting theory have the desired spacetime supersymmetry. The five consistent ten-dimensional superstring theories are distinguished precisely by which combination of worldsheet sectors and GSO projections they employ (Level B).

## 3.4 Brane concepts: D-branes as non-perturbative solitons

A **D$p$-brane** (Dirichlet $p$-brane) is a $p$-dimensional extended object defined by the locus on which open strings obey Dirichlet boundary conditions in the transverse directions and Neumann conditions along the brane [D47-B14] (Level B). Its properties:

- **Tension and charge.** A D$p$-brane has tension $\tau_p \sim 1/g_s$ (in string units) — it is a *non-perturbative* object, infinitely heavy at weak coupling — and carries Ramond–Ramond charge, making it the source of the RR gauge fields of the supergravity spectrum. The factor $1/g_s$ is the signature of a soliton: its mass diverges as $g_s \to 0$, so it cannot appear in perturbation theory but dominates the strong-coupling spectrum.
- **Worldvolume gauge theory.** Open strings ending on a stack of $N$ coincident D-branes produce a $U(N)$ gauge theory on the brane's $(p+1)$-dimensional worldvolume — the mechanism by which gauge theories are "made of strings" (Level B).
- **BPS saturation.** For supersymmetric configurations, D-branes saturate the Bogomol'nyi–Prasad–Sommerfield bound, so their mass equals their charge and they are stable against decay — what makes them calculable despite being non-perturbative (Level B).
- **Open/closed duality.** A loop of open strings ending on a D-brane is equivalent, by worldsheet duality, to closed-string exchange between two branes — the germ of AdS/CFT (§3.8).

D-branes are the objects that made the duality web explicit: T-duality exchanges Neumann and Dirichlet boundary conditions (a D$p$-brane wrapped on a circle becomes a D$(p-1)$-brane transverse to the T-dual circle), and S-duality exchanges fundamental strings with D1-branes. They are the non-perturbative degrees of freedom without which M-theory's spectrum cannot be organized (Level B perturbatively; Level D for their role in the full non-perturbative theory).

## 3.5 M-theory concepts

**M-theory** is the conjectured eleven-dimensional non-perturbative completion of string theory [D47-B15] (Level D — it has no complete definition). Its known structure:

- **Eleven-dimensional supergravity** is its low-energy limit; the theory contains no fundamental strings but does contain **M2-branes** (2D) and **M5-branes** (5D) as its basic extended objects.
- **Dimensional reduction.** Compactifying M-theory on a circle yields Type IIA string theory with $g_s = (R/\ell_P)^{3/2}$ — the strongly coupled IIA limit is the decompactified 11D theory. D0-branes are Kaluza–Klein modes of the 11D graviton; D2/D4-branes are M2/M5-branes wrapped on the circle (Level B as a reduction of 11D SUGRA; Level D as a statement about full M-theory).
- **Matrix theory** proposes that M-theory in the infinite-momentum frame is exactly the large-$N$ limit of a supersymmetric matrix quantum mechanics describing D0-branes [D47-B17] — a concrete, conjectural non-perturbative definition in a particular limit (Level D).
- **F-theory** is not a separate fundamental theory but a geometric reformulation of non-perturbative Type IIB in which the axio-dilaton varies over the compactification manifold, encoded as the complex structure of an auxiliary elliptic fibration [D47-B13] (Level B as a computational framework; fundamental status Level D).

M-theory is the organizing hypothesis that makes the five superstring theories into limits of one structure; it is also the least understood part of the subject, treated explicitly in Part 12.

## 3.6 Duality concepts

**Duality** is an exact or conjectured equivalence between seemingly different descriptions of the same physics. The principal kinds:

- **T-duality** (perturbative, worldsheet): string theory on a circle of radius $R$ is identical to string theory on a circle of radius $\alpha'/R$, with momentum modes $p = n/R$ exchanged for winding modes $w = mR/\alpha'$ [D47-B10]. It generalizes to tori as an $O(d,d)$ symmetry mixing momentum and winding. Its depth: it shows spacetime geometry is not fundamental — the theory relates a geometry to its "dual" geometry.
- **S-duality** (non-perturbative, coupling inversion): Type IIB at coupling $g_s$ is equivalent to itself at $1/g_s$, with fundamental strings exchanged for D1-branes; heterotic $SO(32)$ is S-dual to Type I. In gauge theory, Seiberg–Witten showed $\mathcal{N}=4$ SYM is self-dual under $g \to 1/g$ with electric–magnetic exchange [D47-B11][D47-B12]. S-duality makes string theory genuinely non-perturbative: it relates strong coupling (inaccessible) to weak coupling (calculable).
- **U-duality**: the combination of T- and S-dualities on toroidal compactifications, forming the exceptional groups $E_{d(d)}(\mathbb{Z})$ — the deepest symmetry of M-theory compactifications (Level B perturbatively; Level D as an exact M-theory symmetry).
- **Mirror symmetry**: two topologically distinct Calabi–Yau manifolds can give identical physics — the $(2,2)$ superconformal field theories on a CY and its mirror are isomorphic, exchanging Hodge numbers $h^{1,1} \leftrightarrow h^{2,1}$ [D47-B34][D47-B35][D47-B54]. It began as a CFT observation (Seiberg) and became a mathematical revolution; whether it is a consequence of worldsheet T-duality or a distinct target-space duality remains Level D.
- **Gauge/gravity duality** (AdS/CFT): a gravity theory in asymptotically AdS spacetime is equivalent to a conformal field theory on its boundary — the subject of §3.8 and the deepest of the dualities.

The dualities are facets of one structure: T-duality is perturbative and exact, S-duality is non-perturbative and partially proven, U-duality combines them, mirror symmetry is a special CFT-visible case, and gauge/gravity duality is the holographic capstone. Their mutual consistency is the strongest evidence for M-theory's existence (Level D).

## 3.7 Compactification concepts

**Compactification** is the procedure by which a higher-dimensional theory yields lower-dimensional physics by curling up the extra dimensions on a compact manifold. The machinery:

- **Kaluza–Klein reduction**: fields on $M_4 \times K$ decompose into KK towers — for each field, a tower of four-dimensional modes with masses $m_n \sim n/R$ for compact size $R$; only massless zero modes survive at low energy.
- **Calabi–Yau compactification**: to preserve $\mathcal{N}=1$ supersymmetry in four dimensions, the six compact dimensions must be a **Calabi–Yau threefold** — a compact Kähler manifold with $SU(3)$ holonomy and vanishing first Chern class, hence Ricci-flat [D47-B9]. Such manifolds have hundreds of continuous **moduli** (metric deformations preserving the Calabi–Yau conditions) appearing as massless scalar fields in four dimensions.
- **Orbifolds**: quotients of tori by discrete groups give exactly solvable compactifications with chiral matter and realistic gauge groups, at the cost of singularities resolved by blow-ups.
- **$G_2$ manifolds**: for M-theory compactified to four dimensions, the seven compact dimensions must have $G_2$ holonomy — the exceptional-group analogue of Calabi–Yau.
- **Fluxes**: quantized field-strengths of the various $p$-form fields threading cycles of the compact manifold; they generate a superpotential stabilizing complex-structure and dilaton moduli, and their quantization produces the vast number of distinct vacua of §2.7 (Level B for the mechanism; Level D for realistic physics).
- **Moduli stabilization**: fixing the moduli — the size and shape of extra dimensions, the string coupling — is the central unsolved problem of string phenomenology: fluxes fix some moduli perturbatively, non-perturbative effects (instantons, gaugino condensation) others, but complete controlled stabilization remains elusive and is the technical heart of the landscape debate.
- **Landscape vs. swampland**: the **landscape** is the set of consistent string vacua (huge, possibly infinite); the **swampland** is the set of EFTs that look consistent but cannot be completed in quantum gravity — conjecturally much larger (§2.8.1). The distinction is conjectural but organizes current research (Level D/E).

## 3.8 Holography concepts

**Holography** is the conjecture that a theory of quantum gravity in a spacetime is equivalent to a non-gravitational theory living on its boundary — most precisely, that the bulk physics of asymptotically Anti-de Sitter (AdS) space is encoded in a conformal field theory (CFT) on the boundary [D47-B20][D47-B38] (Level B for the maximally supersymmetric case; Level C/D beyond).

The key elements of the AdS/CFT dictionary:

- **The 't Hooft limit**: the correspondence is precise in the limit $N \to \infty$ with 't Hooft coupling $\lambda = g_{\rm YM}^2 N$ fixed and large; planar gauge-theory diagrams correspond to classical supergravity in the bulk, and $1/N$ corrections correspond to quantum gravity (string loop) effects [D47-B20][D47-B23].
- **Operator–field correspondence**: each gauge-invariant CFT operator $\mathcal{O}$ is dual to a bulk field $\phi$; CFT correlation functions are computed by the bulk classical action on the field configuration sourced by $\mathcal{O}$ [D47-B21][D47-B22].
- **Ryu–Takayanagi formula**: the entanglement entropy of a boundary region $A$ equals the area of a minimal bulk surface $\gamma_A$ homologous to $A$, divided by $4G_N$ — a direct realization of the Bekenstein–Hawking formula for entanglement [D47-B30][D47-B31].
- **Emergent geometry**: the radial AdS direction is interpreted as a renormalization-group scale of the boundary theory — the holographic RG of [D47-B37][D47-B56] — suggesting spacetime geometry may be a derived, entanglement-encoded structure (Level D for the general claim; Level B for specific dictionary entries).
- **Bounds**: holographic systems saturate the chaos bound $\lambda_L \le 2\pi k_B T/\hbar$ [D47-B25] and conjectured transport bounds (e.g., $\eta/s \ge \hbar/4\pi k_B$) [D47-B62]; tested against quark-gluon plasma data with mixed success (Level C; Part 8).

The holographic principle [D47-B38] is the broader claim that *any* region of space has degrees of freedom bounded by its boundary area — of which AdS/CFT is the only known explicit realization. Whether holography extends to de Sitter space, flat space, or cosmology is a major open problem (Level E; Part 12 §12.9).

## 3.9 Quantum gravity concepts: black holes, information, and emergent spacetime

The concepts through which string theory addresses quantum gravity:

- **Black-hole microstates**: the Bekenstein–Hawking entropy $S = A/(4\ell_P^2)$ [D47-B36] counts the microstates of a black hole; Strominger–Vafa showed that for extremal supersymmetric black holes these microstates are D-brane bound states whose degeneracy reproduces $S$ exactly [D47-B16] (Level B for extremal; Level C/D for non-extremal).
- **Fuzzballs**: the proposal that black holes are not vacuum solutions with horizons but horizonless, string-scale "fuzzball" configurations whose microstates are the individual string states — potentially resolving the information paradox by eliminating the interior. Status: Level D/E.
- **ER=EPR**: the conjecture that entangled particles (EPR) are connected by wormholes (Einstein–Rosen bridges) — entanglement *is* geometry. Status: Level E.
- **Replica wormholes and islands**: the mechanism by which the Page curve is recovered in JT gravity and AdS/CFT (§2.8.3) — replica geometries in the gravitational path integral produce wormhole contributions encoding the purification of the radiation [D47-B26] (Level B in toy models).
- **SYK/JT gravity**: the exactly solvable models of §2.8.4 — maximally chaotic, holographic, supersymmetry-free — that serve as the current laboratory for quantum-gravity information dynamics (Level B as models; Level C for relevance to real black holes).
- **Emergent spacetime**: the program, associated with holography and tensor-network/error-correction ideas, that spacetime geometry and possibly locality itself emerge from quantum entanglement [D47-B24][D47-B38 context]. Level D for the AdS/CFT version; Level E beyond.

The information paradox's foundations (the paradox itself, Page's argument, Hawking's calculation) are treated in D34; this treatise covers only the string-theoretic resolution mechanisms. Status: the paradox is resolved *in principle* in holographic toy models (Level B/C); whether the resolution is unique, complete, and applicable to our universe is open (Level D).

## 3.10 Terminology distinctions

The following table separates concepts that are routinely conflated. Each entry gives the precise distinction and the section where it is developed.

| Term A | Term B | Distinction | Developed in |
|---|---|---|---|
| String | Brane | A string is a 1D object; a D$p$-brane is a $p$-dimensional object defined by Dirichlet boundary conditions for open strings. Branes are non-perturbative ($\tau \sim 1/g_s$); strings are perturbative. | §3.1, §3.4 |
| T-duality | S-duality | T-duality is perturbative, exchanges momentum↔winding, $R \leftrightarrow \alpha'/R$; S-duality is non-perturbative, inverts coupling $g_s \leftrightarrow 1/g_s$, exchanges strings↔branes. | §3.6 |
| Compactification | Dimensional reduction | Compactification is the string-theory procedure (with moduli, fluxes, stabilization); dimensional reduction is the generic Kaluza–Klein field-theory procedure it generalizes. | §3.7 |
| Landscape | Swampland | Landscape = consistent string vacua; swampland = EFTs that cannot be UV-completed in quantum gravity. The distinction is conjectural. | §2.8.1, §3.7 |
| Perturbative | Non-perturbative | Perturbative = genus expansion in $g_s$ (calculable); non-perturbative = D-branes, instantons, strong-coupling limits (inaccessible except via dualities). | §3.4–3.6 |
| Worldsheet | Target space | Worldsheet = the 2D theory on the string's trajectory (fundamental); target space = the emergent spacetime fields (graviton, etc.) obtained by quantization. | §3.1 |
| Heterotic | Type II | Heterotic = closed strings only, gauge sector from 26D bosonic half; Type II = closed+open, gauge sector from D-branes, two chirality choices (IIA/ IIB). | §3.3 |
| M-theory | F-theory | M-theory = conjectured 11D non-perturbative completion; F-theory = geometric reformulation of non-perturbative IIB, not a separate fundamental theory. | §3.5, §3.6 |
| AdS | dS | Anti-de Sitter (negative cosmological constant, holographic boundary) vs. de Sitter (positive, our universe); string theory handles AdS far better than dS. | §3.8, §2.8.2 |
| Boundary | Bulk | In holography, the boundary CFT encodes the bulk gravity; "boundary" and "bulk" refer to the two sides of the duality, not to spatial regions of one theory. | §3.8 |
| Moduli | Parameters | Moduli are massless scalar fields parametrizing the vacuum manifold (must be stabilized); parameters are fixed constants of the low-energy theory. | §3.7 |
| Closed string | Open string | Closed = periodic $\sigma$, carries graviton; open = has boundaries, carries gauge bosons, can end on D-branes. | §3.1 |
| GSO projection | GSO parity | The projection is the operator that removes the tachyon; GSO parity is the conserved quantum number ($\pm 1$) it defines, distinguishing physical from unphysical states. | §3.3 |
| Worldsheet SUSY | Spacetime SUSY | Worldsheet SUSY is a 2D symmetry of the string's trajectory; spacetime SUSY is the resulting 10D/4D symmetry of the target-space theory. They are related but distinct. | §3.3 |
| Mirror symmetry | T-duality | Mirror symmetry exchanges Hodge numbers of CY pairs (a CFT isomorphism); T-duality exchanges momentum/winding on circles. Mirror symmetry is *not* T-duality, though both relate different geometries giving the same physics. | §3.6 |
| Fuzzball | Black hole | A fuzzball is a proposed horizonless string configuration; a black hole is the GR solution with a horizon. The fuzzball program aims to show they are the same object described differently. | §3.9 |
| Island | Entanglement wedge | An island is a bulk region included in the radiation's entanglement wedge; the entanglement wedge is the bulk region dual to a boundary subregion's density matrix. | §2.8.3, §3.9 |
| Page curve | Hawking curve | Page curve = unitary entropy evolution (rise then fall); Hawking curve = monotonic rise to a constant (information loss). The island prescription reproduces the former. | §2.8.3 |
| SYK | JT gravity | SYK = a quantum-mechanical model of $N$ Majorana fermions; JT gravity = a 2D dilaton gravity theory. They are conjectured duals — SYK is the boundary theory, JT the bulk. | §2.8.4, §3.9 |
| Amplitude | S-matrix element | Amplitude = the full scattering amplitude including all loops; S-matrix element = the same object in the interaction picture. The amplitudes program seeks representation-independent formulations of both. | §2.8.5 |
| Conformal invariance | Scale invariance | Conformal invariance = invariance under the full 2D conformal group (infinite-dimensional); scale invariance = invariance under dilations only. The worldsheet requires the former. | §3.1 |
| RR charge | NS-NS charge | RR charge is carried by D-branes (Ramond–Ramond sector); NS-NS charge is carried by fundamental strings and NS5-branes (Neveu–Schwarz sector). S-duality exchanges them. | §3.4, §3.6 |
| Orientifold | Orbifold | Orbifold = quotient by discrete group preserving SUSY partially; orientifold = quotient by a group including worldsheet orientation reversal, producing unoriented strings and O-planes. | §3.7 |
| Kähler | Calabi–Yau | Kähler = a complex manifold with a compatible Riemannian metric (Hermitian + closed Kähler form); Calabi–Yau = Kähler + Ricci-flat + $SU(n)$ holonomy. Every CY is Kähler; not every Kähler manifold is CY. | §3.7 |
| Dilaton | Radion | Dilaton = the string's scalar mode controlling $g_s$; radion = the KK scalar controlling the size of an extra dimension. Both are moduli but with different origins. | §3.1, §3.7 |
| Hagedorn temperature | Deconfinement temperature | Hagedorn = the exponential-density-of-states limit of the string tower; deconfinement = the QCD phase transition temperature. They are analogously named but physically distinct. | §3.2 |

## 3.11 Common misconceptions catalog

The following misconceptions are documented because they recur in both the literature and public discussion; each is corrected with reference to the appropriate section.

1. **"String theory is a theory of hadronic strings."** No — the hadronic dual model of 1968–74 was displaced by QCD; modern string theory concerns Planck-scale fundamental strings (§2.2, §3.1).
2. **"String theory has been experimentally confirmed."** No — no direct detection exists; all evidence is internal consistency and indirect constraints (§1.7, Part 8).
3. **"String theory is a single theory."** No — it is a web of related theories (five 10D superstrings, 11D M-theory, F-theory) conjecturally unified (§2.5, §3.5).
4. **"Extra dimensions are a prediction."** They are a *consequence* of the critical dimension combined with compactification; their size is a modulus, not fixed (§3.7).
5. **"The landscape means string theory predicts anything."** The landscape means the theory *allows* many low-energy physics; whether it *selects* one is open (§2.7–2.8, Part 12).
6. **"M-theory is a completed theory."** No — a conjectured non-perturbative completion known only through its limits (§3.5, Part 12 §12.2).
7. **"AdS/CFT proves string theory describes our universe."** No — AdS/CFT is a duality in asymptotically AdS spacetimes; extension to our dS-like universe is conjectural (§3.8, Part 12 §12.9).
8. **"The information paradox is fully resolved."** It is resolved *in principle* in holographic toy models; applicability to realistic black holes is open (§2.8.3, §3.9).
9. **"Supersymmetry is required by string theory."** Worldsheet supersymmetry is required for consistency, but spacetime supersymmetry can be broken by compactification (§3.3, §3.7).
10. **"Strings are just small loops."** A string is not a small closed loop of ordinary matter; it is a fundamental 1D object whose quantization produces the graviton and all other fields (§3.1–3.2).
11. **"Dualities are symmetries of spacetime."** T-duality is a worldsheet symmetry implying a target-space equivalence; S-duality is a non-perturbative equivalence not visible in spacetime geometry (§3.6).
12. **"The swampland conjectures are proven."** They are conjectures — plausible and internally motivated, but not derived from a non-perturbative definition of quantum gravity (§2.8.1, Level D/E).
13. **"String theory is non-renormalizable like GR."** Perturbative string amplitudes are finite order-by-order (modular invariance eliminates UV divergences); the issue is non-perturbative consistency (§1.2(a), Level B).
14. **"The five superstring theories are five different theories of nature."** They are perturbatively distinct but conjecturally limits of one M-theory; nature selects a vacuum, not a theory (§2.5, §3.5).
15. **"Holography means the universe is a boundary."** Holography says the *information* about a region is encoded on its boundary; it does not say the bulk does not exist (§3.8).

## WORKED EXAMPLE 2 — The mass scale of string excitations

**Given.** Assume the string length equals the Planck length, $\ell_s \approx \ell_P \approx 1.6\times10^{-35}~\mathrm{m}$ (the conventional assumption that the string scale is the quantum-gravity scale; the precise relation $\ell_s = g_s^{1/4}\ell_P$ depends on the string coupling — here we take the simplest case $g_s \sim 1$, Level B as a convention, Level D as a physical assumption). Fundamental constants: $\hbar c = 3.16\times10^{-26}~\mathrm{J\,m}$, $1~\mathrm{GeV} = 1.602\times10^{-10}~\mathrm{J}$, $1~\mathrm{GeV}^{-1} = 1.973\times10^{-16}~\mathrm{m}$ (CODATA 2022).

**Find.** (i) The Regge slope $\alpha'$ in SI and GeV units; (ii) the mass of the first massive level of the closed superstring; (iii) the string tension in SI; (iv) the level spacing $\Delta M^2$; (v) comparison with the LHC center-of-mass energy.

**Governing relations.** $\alpha' = \ell_s^2$; superstring mass-shell condition $\alpha' M^2 = 2(N + \tilde N - a)$ with $a=1$ for the GSO-projected theory; the first massive level has $N+\tilde N = 2$ (e.g., $N=\tilde N=1$ beyond the massless level) giving $\alpha' M^2 = 2$; tension $T = \hbar c/(2\pi\alpha')$ in SI (energy per unit length), or $T = 1/(2\pi\alpha')$ in natural units (energy²).

**Calculation.**
- $\alpha'_{\rm SI} = (1.6\times10^{-35})^2 = 2.56\times10^{-70}~\mathrm{m}^2$.
- In GeV units: $1~\mathrm{m}^2 = (1/1.973\times10^{-16})^2~\mathrm{GeV}^{-2} = 2.57\times10^{31}~\mathrm{GeV}^{-2}$, so $\alpha' = 2.56\times10^{-70} \times 2.57\times10^{31} = 6.6\times10^{-39}~\mathrm{GeV}^{-2}$.
- First massive level: $M^2 = 2/\alpha' = 2/(6.6\times10^{-39}) = 3.0\times10^{38}~\mathrm{GeV}^2$, so $M = 1.7\times10^{19}~\mathrm{GeV}$ — essentially the Planck mass $M_{\rm Pl} = 1.22\times10^{19}~\mathrm{GeV}$. ✓ (The factor-of-order-unity agreement confirms that $\ell_s \sim \ell_P$ implies string excitations at the Planck scale.)
- Level spacing: $\Delta M^2 = 2/\alpha' = 3.0\times10^{38}~\mathrm{GeV}^2$ per level — the tower is enormously spaced; there are no light string excitations above the massless modes.
- Tension SI: $T = 3.16\times10^{-26}/(2\pi \times 2.56\times10^{-70}) = 3.16\times10^{-26}/1.61\times10^{-69} = 1.96\times10^{43}~\mathrm{J/m}$.
- Cross-check in GeV/fm: $1.96\times10^{43}~\mathrm{J/m} \times (1~\mathrm{GeV}/1.602\times10^{-10}~\mathrm{J}) \times (10^{-15}~\mathrm{m/fm}) = 1.96\times10^{43} \times 6.242\times10^{9} \times 10^{-15} = 1.2\times10^{38}~\mathrm{GeV/fm}$ — a factor $\sim 10^{38}$ larger than the hadronic string tension $\sim 0.9~\mathrm{GeV/fm}$ of Worked Example 1, as expected since $T \propto 1/\alpha'$ and $\alpha'$ shrank by $\sim 10^{38}$. ✓
- LHC comparison: the LHC's center-of-mass energy is $\sqrt{s} = 13~\mathrm{TeV} = 1.3\times10^{4}~\mathrm{GeV}$. Ratio: $M_{\rm string}/E_{\rm LHC} = 1.7\times10^{19}/1.3\times10^{4} \approx 1.3\times10^{15}$. Even a future $100~\mathrm{TeV}$ collider falls short by $\sim 10^{14}$.

**Interpretation.** The calculation makes precise why string theory is experimentally elusive: if $\ell_s \sim \ell_P$, the lightest string excitation weighs $\sim 10^{19}~\mathrm{GeV}$, fifteen orders of magnitude above the LHC, and the string tension is $\sim 10^{38}$ times the hadronic value. The only conceivable probes are indirect: KK modes if extra dimensions are much larger than $\ell_P$ (which requires fine-tuning the moduli), cosmic strings from brane dynamics, or deviations from standard cosmology. The unit checks confirm dimensional consistency: $\alpha'$ in m² ↔ GeV⁻² via $(\hbar c)^2$; $T$ in J/m ↔ GeV² via $\hbar c$; $M$ in GeV throughout. The result is Level B as arithmetic; Level D as physics, since $\ell_s = \ell_P$ is an assumption, not a derivation.

## FIGURE DESCRIPTION 2 — The duality web and M-theory

**Figure 3.1 (conceptual diagram, to be rendered).** A central node labeled "M-theory (11D)" with five satellite nodes arranged around it: Type IIA, Type IIB, Type I, heterotic $SO(32)$, heterotic $E_8\times E_8$ — each labeled "10D." Arrows between satellites indicate dualities: T-duality (dashed) connects IIA↔IIB, heterotic $SO(32)$↔heterotic $E_8\times E_8$ (on circles), and Type I↔heterotic $SO(32)$ via S-duality (solid); S-duality loops connect Type IIB to itself and Type I to heterotic $SO(32)$. The central node connects to Type IIA via a vertical arrow labeled "S¹ compactification, $g_s = (R/\ell_P)^{3/2}$" and to Type IIB via a horizontal arrow labeled "T² compactification (F-theory)." A caption reads: "The five perturbatively consistent 10D superstring theories are different limits of a conjectured 11D M-theory; the dualities (T, S, U) are the shadow of this single structure. Status: conjectural (Level D) — the web is supported by overwhelming internal consistency but M-theory lacks a complete non-perturbative definition." Evidence level: schematic of conjectured relations.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          3 (complete); Part 2 complete
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3 complete)
COMPLETED SECTIONS:    Blueprint; D47 reconnaissance; TOC/allocation; bibliography (85 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.10);
                       Part 3 complete (§§3.1–3.11)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~15,000 of 90,000 target (~17%) cumulative
                       (Inst-01 6,941 + Inst-02 8,056 per wc -w)
SOURCES CONSULTED:     [D47-B1]–[D47-B42], [D47-B54]–[D47-B56], [D47-B62], [D47-B67],
                       [D47-B73], [D47-B82]; CODATA 2022 for unit conversions
EQUATIONS DOCUMENTED:  superstring mass-shell α'M²=2(N+Ñ−a); Hagedorn T_H~1/(2π√α');
                       mass-shell worked example (M~1.7e19 GeV at ℓ_s=ℓ_P);
                       KK tower m_n~n/R; GSO projection; duality web relations
                       (T: R↔α'/R, S: g_s↔1/g_s); Calabi–Yau conditions;
                       AdS/CFT 't Hooft limit; RT formula S=A/4G_N;
                       chaos bound λ_L≤2πk_BT/ℏ; Page curve; SW map g→1/g
IMPORTANT CONCEPTS ESTABLISHED: swampland conjectures (distance, weak gravity);
                       de Sitter controversy; islands/Page curve; replica wormholes;
                       SYK model; JT gravity; Schwarzian; amplituhedron; CHY;
                       worldsheet vs spacetime SUSY; RNS vs GS; GSO projection;
                       D-brane tension/charge ~1/g_s; BPS saturation;
                       M2/M5-branes; 11D SUGRA reduction; matrix theory;
                       T/S/U/mirror/gauge-gravity dualities; KK reduction;
                       Calabi–Yau/orbifold/G2 compactification; fluxes;
                       moduli stabilization; landscape vs swampland;
                       holographic RG; emergent spacetime; fuzzballs; ER=EPR;
                       terminology table (20 distinctions); misconceptions catalog (15)
CROSS-REFERENCES CREATED: D17 (GR), D20 (QM), D21 (QFT), D22 (SM), D24 (QI), D26/D27 (condensed matter),
                       D33 (cosmology), D34 (black holes/information paradox), D46 (QG), D48 (dark sector),
                       D49 (chaos), D50 (emergence)
UNRESOLVED RESEARCH QUESTIONS: non-perturbative M-theory definition; landscape predictivity;
                       de Sitter construction; swampland conjecture proofs; island prescription
                       first-principles derivation; dS/CFT and flat-space holography;
                       experimental testability
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-03.md — Part 4 §§4.1–4.6
                       (Mathematical foundations I: differential geometry for strings;
                       2D CFT (Virasoro, Kac–Moody, modular forms, minimal/WZW/Liouville models);
                       superconformal field theory (N=1,2, spectral flow, topological twists);
                       BRST quantization; light-cone vs covariant quantization (D=26/D=10);
                       amplitudes mathematics (genus expansion, vertex operators, OPE, modular
                       invariance, KLT relations)). NOTE: Part 4 estimated ~10,500 words in TOC
                       — will likely span Inst-03 (§§4.1–4.6) and Inst-04 (§§4.7–4.12).
                       TOC installment allocation needs rebalancing: realized installments run
                       ~7,000–7,700 words vs TOC plan of ~13,500 for Inst-01; subsequent
                       installments should be re-planned at ~7,500 words each, which implies
                       the 9-installment plan may extend to ~11–12 installments.
```
