---
title: "PHYSICS DOMAIN 47 — STRING THEORY & HIGHER-DIMENSIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D47-string-theory/installments/PHYS-D47-Inst-01.md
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
actual_word_count: "6,941 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 9 (see continuity record)"
academic_level: "Research-level monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum field theory (PHYS-D21), special relativity (PHYS-D16), general relativity foundations (PHYS-D17), quantum mechanics (PHYS-D20), Lie groups and differential geometry (PHYS-D03)"
primary_subjects: "String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50"
mathematical_requirements: "Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes"
experimental_requirements: "None assumed; constraints documented in Part 8"
primary_sources: "Veneziano 1968; Nambu 1970/1974; Goto 1971; Nielsen 1972; Ramond 1971; Neveu–Schwarz 1972; Gliozzi–Scherk–Olive 1977; Green–Schwarz 1984; CHSW 1985"
secondary_sources: "Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Zwiebach; Kiritsis; Tong; Witten colloquium; Green 1999 history"
known_limitations: "Installments 2–9 pending; Parts 2–15 incomplete; Part 2 history stops at §2.7 (2005)"
next_installment: "PHYS-D47-Inst-02.md (Part 2 §§2.8–2.10 + Part 3 — adjusted; see continuity record)"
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
ACTUAL WORD COUNT:      6,941 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 9 (see continuity record)
ACADEMIC LEVEL:         Research-level monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum field theory (PHYS-D21), special relativity (PHYS-D16), general relativity foundations (PHYS-D17), quantum mechanics (PHYS-D20), Lie groups and differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       String theory, superstring theory, D-branes, M-theory, F-theory, dualities, compactification, AdS/CFT, holography, string phenomenology
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D24, PHYS-D25, PHYS-D26, PHYS-D33, PHYS-D34, PHYS-D46, PHYS-D48, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Conformal field theory, differential geometry (Riemannian/Kähler), representation theory, superalgebras, scattering amplitudes
EXPERIMENTAL REQUIREMENTS: None assumed; constraints documented in Part 8
PRIMARY SOURCES:        Veneziano 1968; Nambu 1970/1974; Goto 1971; Nielsen 1972; Ramond 1971; Neveu–Schwarz 1972; Gliozzi–Scherk–Olive 1977; Green–Schwarz 1984; CHSW 1985
SECONDARY SOURCES:      Polchinski String Theory; Becker–Becker–Schwarz; Green–Schwarz–Witten; Zwiebach; Kiritsis; Tong; Witten colloquium; Green 1999 history
KNOWN LIMITATIONS:      Installments 2–9 pending; Parts 2–15 incomplete; Part 2 history stops at §2.7 (2005)
NEXT INSTALLMENT:       PHYS-D47-Inst-02.md (Part 2 §§2.8–2.10 + Part 3 — adjusted; see continuity record)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.7 (through the landscape era, 2005) · **Evidence classification:** claims marked with evidence levels (A–E) and source classes per STANDARDS_ADDENDUM S2; bibliography citations use keys [D47-Bnn] resolving to `plan/BIBLIOGRAPHY.md`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D47 String Theory and Higher-Dimensional Physics: Open-string excitation spectrum m²=4N/α′](assets/plots/string_spectrum.png) <!-- asset:PHYS-D47-string_spectrum.png -->
## 1.1 Formal definition

**String theory** is a framework of quantum physics in which the fundamental constituents of matter and force are modeled as one-dimensional extended objects — *strings* — rather than as point particles, with the theory formulated perturbatively as a two-dimensional conformal field theory on the string's worldsheet and conjectured to admit a unique non-perturbative completion, **M-theory**, in which point particles, strings, and higher-dimensional extended objects (branes) appear as different sectors of a single structure.

**What string theory is.** A perturbatively consistent quantum theory of relativistic extended objects, formulated on a two-dimensional worldsheet. Its critical bosonic version requires 26 spacetime dimensions; its supersymmetric versions require 10. Its massless excitation spectrum contains, among other fields, a massless spin-2 graviton — so that general relativity emerges automatically as the low-energy effective theory of closed-string dynamics (Level B; established as a mathematical fact of the perturbative spectrum, see Part 3 §3.2). Beyond perturbation theory, the theory contains non-perturbative extended objects — D-branes and their higher-dimensional cousins — whose dynamics organizes the duality structure that suggests the existence of a deeper, still-undefined theory (Level D; src: [D47-B14][D47-B15][D47-B49]).

**What string theory is not.** It is *not* a confirmed theory of nature: no direct experimental detection of strings, extra dimensions, or string-scale physics exists as of the research cutoff, and the characteristic energy scale ($\ell_s^{-1}$, typically of order the Planck scale) is far above the reach of current accelerators (Level A for the experimental status; see Part 8). It is *not* a single theory but a web of related theories — bosonic string, five perturbatively consistent superstring theories in ten dimensions, eleven-dimensional M-theory, twelve-dimensional F-theory — whose precise relationship is partially conjectural (Level D). It is *not* unique in its predictions: the space of consistent vacua is enormous (the "landscape"), and whether the theory makes unique, falsifiable low-energy predictions is an open question (Level D/E; src: [D47-B39][D47-B40][D47-B41]).

**Etymology.** The name *string theory* is a historical fossil. The theory began in 1968 not as a theory of fundamental strings but as a phenomenological model of hadronic resonances: the **dual resonance model** of Gabriele Veneziano [D47-B1], an amplitude exhibiting crossing symmetry and linear Regge trajectories — the empirical fact that hadronic states of spin $J$ lie on trajectories $J = \alpha(0) + \alpha' m^2$ with a universal slope $\alpha' \approx 0.9~\mathrm{GeV}^{-2}$. When Nambu, Nielsen, and Goto showed that this amplitude could be represented as the quantum mechanics of a one-dimensional relativistic object — a *string* — the name was born. When QCD supplanted the dual model as the theory of strong interactions (1973–74), the string was "rescued" by being reinterpreted as a fundamental, Planck-scale object rather than a hadronic-scale composite (see §2.2). The word *string* thus commemorates the hadronic era even though the modern theory concerns strings at scales $\sim 10^{19}$ times smaller than the hadronic ones it was invented for — a point that Part 2 will make precise.

## 1.2 The case for strings

The motivation for string theory rests on a set of structural facts about point-particle quantum field theory (QFT) and gravity, each of which strings address in a distinctive way:

**(a) Ultraviolet finiteness of perturbative amplitudes.** In ordinary QFT, loop diagrams diverge at short distances and must be renormalized; gravity is non-renormalizable by power counting, so its ultraviolet completion is unknown (Level A). In perturbative string theory, the would-be short-distance divergences of point particles are softened by the finite spatial extent $\ell_s$ of the string: modular invariance of the worldsheet theory eliminates the UV divergences that plague point-particle amplitudes, and the genus expansion produces finite answers order by order (Level B; the precise statement and its proof are technical results of conformal field theory, developed in Part 4). This is the strongest *theoretical* argument for strings as a UV completion of gravity — but it is a statement about perturbation theory, not a proof that the theory is finite non-perturbatively (Level B for perturbative finiteness; Level D for the full non-perturbative completion).

**(b) Automatic gravity.** The closed-string spectrum contains a massless spin-2 excitation that couples to the stress-energy tensor exactly as the graviton does; there is no freedom to remove it. Consequently, any consistent closed-string vacuum contains a dynamical metric obeying (at long wavelengths) Einstein's equations — gravity is not added to string theory but *required* by it (Level B). This inverts the usual logic of quantum gravity: rather than quantizing GR, string theory predicts GR as an effective field theory.

**(c) Gauge structure from geometry.** Open strings ending on D-branes carry gauge fields confined to the brane worldvolume; the gauge groups and matter content of low-energy physics become questions of compactification geometry rather than postulated inputs (Level B for the mechanism; Level C for whether realistic gauge sectors can be engineered — Part 6 §6.7).

**(d) Duality and unification.** T-duality, S-duality, U-duality, and mirror symmetry relate seemingly distinct string theories and vacua; the five perturbatively consistent ten-dimensional superstring theories are conjecturally different limits of a single eleven-dimensional theory (Level D for the unification conjecture; the individual dualities have strong perturbative evidence, Level B).

**(e) Black-hole microphysics.** String theory provided the first microscopic counting of black-hole entropy: Strominger and Vafa (1996) reproduced the Bekenstein–Hawking entropy of extremal black holes by counting D-brane bound states [D47-B16] (Level B for the extremal, supersymmetric case; generalizations remain approximate).

**The honest counterweight.** None of (a)–(e) constitutes experimental evidence. The theory's defining scale is inaccessible, its vacuum structure is not unique, and its most ambitious claims (M-theory, the landscape, emergent spacetime) are conjectures. This treatise treats string theory as what it is: the most developed candidate for a consistent quantum theory of gravity and the most mathematically rich unification program in physics — while maintaining the epistemic discipline of tagging every claim Level A–E.

It is also worth stating plainly what string theory does *not* claim to solve. It does not explain why the cosmological constant has its observed value (the de Sitter problem, Level D/E); it does not uniquely determine the Standard Model's parameters; it does not yet have a complete non-perturbative definition; and it does not, as of 2026, make a single confirmed prediction that distinguishes it from other quantum-gravity proposals. The case for strings is an argument from consistency and unification, not from confirmation — and the strength of that argument is precisely what Parts 12 and 14 will evaluate.

## 1.3 Objects of study

The discipline's objects, in order of increasing abstraction:

1. **Fundamental strings** — one-dimensional extended objects sweeping a two-dimensional worldsheet $X^\mu(\tau,\sigma)$ in spacetime; closed (loops) or open (with boundary conditions at ends); bosonic or supersymmetric; characterized by tension $T = 1/(2\pi\alpha')$ and length scale $\ell_s = \sqrt{\alpha'}$.
2. **The string spectrum** — the tower of states obtained by quantizing the worldsheet theory: massless modes (graviton, dilaton, antisymmetric tensor, gauge bosons) plus an infinite tower of massive excitations spaced by $\sim \ell_s^{-1}$.
3. **D-branes** — non-perturbative, solitonic extended objects on which open strings can end; D$p$-branes have $p$ spatial dimensions, carry Ramond–Ramond charge, and support gauge theories on their worldvolumes (Level B; [D47-B14]).
4. **M-branes and M-theory** — the conjectured eleven-dimensional parent theory containing M2- and M5-branes, whose dimensional reductions yield the ten-dimensional string theories (Level D; [D47-B15][D47-B17]).
5. **Worldsheet conformal field theory** — the two-dimensional quantum field theory governing string propagation; the mathematical engine of the entire subject (Virasoro algebra, Kac–Moody algebras, modular invariance; Part 4).
6. **Target-space effective actions** — the higher-dimensional supergravity and field-theory descriptions obtained by integrating out massive string modes; the bridge between string theory and phenomenology.
7. **Dualities** — exact or conjectured equivalences: T-duality (perturbative, worldsheet), S-duality (non-perturbative, coupling inversion), U-duality (combined), mirror symmetry (topological), gauge/gravity duality (AdS/CFT).
8. **Compactified vacua** — string theory in lower dimensions via compactification on Calabi–Yau manifolds, orbifolds, $G_2$ manifolds, with fluxes and moduli stabilization; the arena of string phenomenology and the landscape.
9. **Holographic structures** — the conjectured equivalence between gravitational theories in asymptotically AdS spacetimes and conformal field theories on their boundaries; entanglement, complexity, and emergent spacetime (Level D/B depending on regime; [D47-B20][D47-B23]).

Explicitly *not* objects: point particles as fundamental constituents (the premise of the theory is their absence); hadronic strings as physical objects (historical role only); and effective field theories below the string scale *as fundamental* — they are derived approximations.

A useful organizing distinction, used throughout this treatise, separates three layers of description that are often conflated. The **worldsheet** description is the fundamental one: a two-dimensional quantum field theory on the string's trajectory through spacetime, where the target-space fields $X^\mu(\tau,\sigma)$ are the dynamical variables. The **target-space** description is the emergent one: fields living in the spacetime in which the string propagates — the graviton, dilaton, gauge fields — obtained by quantizing the worldsheet theory and identifying its massless modes. The **effective field theory** description is the low-energy approximation: supergravity or ordinary field theory obtained by integrating out all massive string modes, valid at energies far below $\ell_s^{-1}$. String theory proper lives at the first two levels; the third is what experiments can probe and what phenomenology must confront.

## 1.4 Central questions

- **Is string theory the correct ultraviolet completion of quantum gravity?** Its perturbative finiteness and automatic consistency make it the leading candidate, but non-perturbative consistency and experimental confirmation are absent (Level D).
- **Does string theory uniquely determine low-energy physics?** The landscape suggests an astronomical number of vacua; whether a unique or predictive vacuum exists is unresolved (Level D/E).
- **What is M-theory?** The conjectured non-perturbative completion is known only through its limits: 11D supergravity, matrix theory, and the web of dualities (Level D).
- **Can the landscape be made predictive?** Swampland conjectures attempt to constrain consistent vacua from below (Level D); their status varies conjecture by conjecture (Part 12).
- **Does holography reveal how spacetime emerges?** The AdS/CFT correspondence and its descendants suggest spacetime geometry may be a derived, entanglement-encoded structure (Level B for specific supersymmetric cases; Level D for general emergence claims).
- **Can any of this be tested?** Indirect constraints (collider limits on extra dimensions, cosmological bounds, precision tests) exist; a direct positive signal would be revolutionary and is not currently expected (Level A for the constraints' existence; Level E for near-term prospects).

These questions are not independent. A positive answer to the first (string theory is the UV completion) would strongly suggest the second is *no* — the landscape implies non-uniqueness — which in turn forces the third question (what selects our vacuum?) into the anthropic or dynamical-stabilization arena. The interlocking structure means progress on any one question constrains the others: a proof that M-theory exists would constrain the landscape; a swampland theorem ruling out dS vacua would constrain cosmology; a collider discovery of extra dimensions would constrain compactification. The treatise's Part 12 organizes these dependencies explicitly.

## 1.5 Boundaries of the discipline

Per the reconnaissance boundary rulings, this treatise owns: perturbative and non-perturbative string theory; supergravity at the string scale; D-branes; M/F-theory; dualities; compactification; moduli stabilization; landscape and swampland; AdS/CFT and holography; string black-hole microstate counting; SYK/JT toy models; and string phenomenology and extra dimensions.

It defers: classical GR foundations to **D17**; QFT foundations (canonical/path-integral quantization, renormalization, gauge theory formalism) to **D21**; quantum information foundations to **D24**; condensed-matter theory proper to **D26/D27**; cosmology proper to **D33**; black-hole thermodynamics and the information paradox foundations to **D34**; alternative quantum-gravity programs to **D46**; dark-sector evidence to **D48**; classical chaos to **D49**; emergence proper to **D50**; Standard Model and BSM particle physics to **D22**; and accelerator design to **D45**. Cross-domain claims are cited, not re-derived.

## 1.6 Subdisciplines and disciplinary character

String theory is unusual among physics disciplines in being simultaneously:

- **A candidate fundamental theory** — the only known framework combining quantum mechanics, gravity, and gauge forces in a perturbatively consistent package.
- **A mathematical research program** — its internal consistency requirements have generated major mathematics: mirror symmetry, the amplituhedron, cluster algebras, geometric Langlands connections (Level A that these connections exist; Level C/D for their depth).
- **A theoretical physics laboratory** — holography has become a tool for strongly coupled systems, from quark-gluon plasma to strange metals to quantum information (Level C/D depending on application).
- **A historical case study** — its rise, fall, and rebirth (1968 dual model → 1974 QCD displacement → 1984 anomaly-cancellation revival → 1995 duality/M-theory revolution → 1997 holographic revolution → 2000s landscape → 2019–20 information-paradox developments) is among the most dramatic paradigm cycles in modern physics.

Its position at the intersection of quantum field theory (D21), general relativity (D17), and pure mathematics gives it a unique methodological character: progress is driven as much by internal consistency and mathematical beauty as by experimental input — which is precisely why the epistemic tagging discipline of this corpus matters. Two consequences follow for how this treatise proceeds. First, because no experiment adjudicates between candidate vacua, the theory's internal consistency checks — anomaly cancellation, modular invariance, finiteness, duality matching — play the role that experiments play in other domains; they are treated here with the same rigor as experimental evidence but tagged as theoretical consistency results (Level B), not empirical confirmation. Second, because the field spans physics and mathematics so deeply, this treatise gives equal weight to the mathematical structures (conformal field theory, Calabi–Yau geometry, integrable systems, amplitudes) and to their physical interpretation; where a mathematical result lacks a physical interpretation, that gap is flagged explicitly rather than papered over.

## 1.7 Epistemic status map

The following classification previews the claim-tagging used throughout:

- **Level A — Established:** experimental constraints on extra dimensions and string resonances (null results); the historical record; mathematical theorems (e.g., modular invariance of the partition function as a mathematical statement).
- **Level B — Strongly supported:** perturbative finiteness of string amplitudes; the five consistent 10D superstring theories' perturbative consistency; anomaly cancellation; the closed-string graviton; Strominger–Vafa extremal entropy counting; AdS/CFT for the maximally supersymmetric case (as a conjecture with overwhelming internal consistency evidence).
- **Level C — Well-supported with limits:** AdS/CFT applications to QCD-like theories; holographic transport bounds (e.g., $\eta/s \ge \hbar/4\pi k_B$) tested against quark-gluon plasma; KKLT-type flux vacua as mathematical constructions.
- **Level D — Active frameworks/partial evidence:** M-theory as non-perturbative completion; the duality web; landscape statistics; swampland conjectures; emergent-spacetime programs; SYK/JT as models of holography.
- **Level E — Speculative:** anthropic landscape reasoning; near-term experimental discovery prospects; fuzzball completeness; dS/CFT and flat-space holography.

This map is the contract for the rest of the treatise: every major claim will carry its level and source class.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Sections 2.1–2.7 in this installment; §§2.8–2.10 in Installment 2.)*

## 2.1 Prehistory: dual resonance models, Regge trajectories, and hadron spectroscopy

String theory's prehistory is hadronic physics in the 1960s. The experimental landscape: cosmic-ray and bubble-chamber experiments revealed a proliferation of "resonances" — unstable hadronic states — which the quark model of Gell-Mann and Zweig (1964) organized into flavor multiplets but could not dynamically explain. Two empirical regularities stood out:

**Regge trajectories.** Analysis of scattering amplitudes showed that hadronic states of spin $J$ and mass $m$ lie on approximately linear trajectories,

$$J = \alpha(0) + \alpha' m^2,$$

with a universal slope $\alpha' \approx 0.85$–$0.95~\mathrm{GeV}^{-2}$ (Level A; established hadron phenomenology). This linearity is the defining empirical signature that the dual resonance model would later explain: it is precisely the spectrum of a relativistic string, whose rotation produces a Regge trajectory with slope set by the string tension. The physical picture is direct: a rotating string of tension $T$ has angular momentum and energy related by $J = E^2/(2\pi T)$, which rearranges to a linear $J$–$m^2$ relation — the Regge trajectory is the string's classical spectrum made quantum.

**Duality.** Hadronic scattering amplitudes exhibited "duality": the $s$-channel (resonance formation) and $t$-channel (exchange) descriptions were not independent approximations to be added, but two representations of a single amplitude — each finite in the other's domain of divergence. This suggested a deeper, crossing-symmetric structure that no local quantum field theory of point particles could supply.

The intellectual context: in 1967–68, particle physics was in crisis. The bootstrap program of Chew attempted to derive all hadrons self-consistently; quarks were considered possibly mere bookkeeping devices (Gell-Mann's "quark" name was partly a joke). The dual resonance model offered a concrete mathematical realization of bootstrap-like self-consistency — and accidentally invented a theory of quantum gravity.

## 2.2 1968–1974: the Veneziano amplitude and the birth of the string

**Veneziano (1968).** Gabriele Veneziano wrote down an explicit amplitude for the scattering of four pions (or, more precisely, for the process $\pi + \pi \to \pi + \pi$ in a zero-width approximation) that exhibited all the required properties: crossing symmetry, Regge behavior in the $s$ and $t$ channels, and the duality property — the amplitude is simultaneously the sum of $s$-channel poles *and* the sum of $t$-channel poles, without double counting [D47-B1]:

$$A(s,t) = -g^2 \frac{\Gamma(-\alpha(s))\,\Gamma(-\alpha(t))}{\Gamma(-\alpha(s)-\alpha(t))},$$

where $\alpha(s) = \alpha(0) + \alpha' s$ is the Regge trajectory and $\Gamma$ is the Euler gamma function. The gamma-function structure is the mathematical fingerprint of a string: it is precisely the amplitude of a relativistic string whose ends carry the external quantum numbers. This was the birth of string theory — though nobody yet knew it was a string theory.

**The string interpretation (1970–71).** Within two years, three independent groups recognized that the Veneziano amplitude admits a representation as the quantum mechanics of a one-dimensional extended object:

- **Nambu (1970)** — first to propose the relativistic string action and the quantization program [D47-B2].
- **Goto (1971)** — independently formulated the geometric action now called the Nambu–Goto action [D47-B3].
- **Nielsen and Susskind (1970)** — developed the light-cone quantization and identified the string spectrum; Susskind coined the term "string theory" in this context (Level A for the priority; see §2.10 for attribution disputes).

The **Nambu–Goto action** is the worldsheet area:

$$S_{\rm NG} = -T \int d\tau\,d\sigma \sqrt{-\det(\partial_\alpha X^\mu \partial_\beta X_\mu)},$$

with $T$ the string tension. Its classical solutions — rotating strings, open and closed configurations — reproduce Regge trajectories with slope $\alpha' = 1/(2\pi T)$, converting the phenomenological $\alpha'$ into a physical tension.

**Ramond (1971) and Neveu–Schwarz (1971).** Pierre Ramond incorporated fermions into the dual model by adding worldsheet fermions, producing the Ramond sector [D47-B5]. André Neveu and John Schwarz developed the Neveu–Schwarz sector with antiperiodic worldsheet fermions and bosonic vertex operators [D47-B6]. Together these became the **RNS formalism** — the precursor of the modern superstring. Their amplitudes still suffered from the bosonic string's diseases: a tachyonic ground state and no spacetime supersymmetry.

**Scherk and Schwarz (1974).** Joël Scherk and John Schwarz made the pivotal reinterpretation: the massless modes of the closed string include a spin-2 graviton and a spin-0 dilaton — so the "string" was not a model of hadrons but a candidate theory of *all* fundamental interactions including gravity [D47-B8 context; see also [D47-B49]]. The string scale was no longer $\sim 1$ fm but $\sim \ell_P$. This reinterpretation is the conceptual hinge on which the entire modern theory turns — string theory was born as hadron physics and reborn as quantum gravity.

**The hadronic crisis.** Meanwhile, QCD was taking over strong-interaction physics: asymptotic freedom (Gross–Wilczek, Politzer, 1973) and deep-inelastic scattering experiments established quarks and gluons as the correct degrees of freedom. The dual resonance model, as a theory of hadrons, was effectively dead by 1974. String theory survived only through the Scherk–Schwarz reinterpretation — a survival that looked, for a decade, like a theory without a problem to solve.

## 2.3 1974–1984: supersymmetry enters strings

The decade 1974–84 was string theory's "dark age" — a period of consolidation with few practitioners, but crucial developments:

**Worldsheet supersymmetry and the GSO projection (1977).** Gliozzi, Scherk, and Olive showed that a consistent projection of the RNS spectrum — the **GSO projection**, named for the authors' initials — removes the tachyon and, remarkably, produces equal numbers of bosons and fermions at every mass level [D47-B7]. This is *spacetime* supersymmetry emerging from a worldsheet construction: the projected theory is a supersymmetric string theory. The five consistent ten-dimensional superstring theories (Type I, IIA, IIB, heterotic $SO(32)$, heterotic $E_8 \times E_8$) descend from this construction.

**Anomaly cancellation (1984).** The decisive event of the decade: Green and Schwarz proved that the gauge and gravitational anomalies of ten-dimensional supergravity — which had threatened to make the theory inconsistent — cancel in the heterotic string via a mechanism involving the Green–Schwarz counterterm [D47-B8]. Simultaneously, they showed that anomaly cancellation requires the gauge group to be either $SO(32)$ or $E_8 \times E_8$ — precisely the two heterotic strings. This was the first superstring revolution: a theory that had seemed to have no reason to exist was now *forced* to exist by consistency requirements, with its gauge groups determined by mathematics rather than chosen by hand.

**Heterotic strings (1984–85).** The heterotic construction combined the 26-dimensional bosonic string (with its $E_8 \times E_8$ or $SO(32)$ current algebra from compactified dimensions) with the 10-dimensional superstring, producing a theory whose low-energy limit is ten-dimensional supergravity coupled to a realistic gauge sector. This was the first string construction that looked like it might contain the Standard Model.

**Why the "dark age" mattered.** Between 1974 and 1984 the number of active string theorists shrank to a small community — perhaps a few dozen worldwide — sustained by a handful of groups (Caltech, Princeton, Paris, CERN theory divisions, and a few others). Yet the period was not idle: the RNS formalism was completed, the GSO projection discovered, the critical dimension $D=10$ established for superstrings, and the anomaly-cancellation mechanism found. The lesson the history teaches is that theoretical consistency can sustain a research program through decades without experimental input — but also that such programs live or die by internal coherence, since no external arbiter exists. When anomaly cancellation succeeded in 1984, the field exploded from dozens to hundreds of researchers within a year; when the moduli problem proved intractable in the late 1980s, interest contracted again. The field's boom-bust cycle is itself a datum for the sociology and methodology of frontier physics, treated further in §2.9.

## 2.4 1984–1995: compactification and the first superstring revolution

**Calabi–Yau compactification (CHSW, 1985).** The central technical breakthrough: Candelas, Horowitz, Strominger, and Witten showed that compactifying the heterotic string on a **Calabi–Yau threefold** — a compact six-dimensional Kähler manifold with $SU(3)$ holonomy, Ricci-flat — breaks the ten-dimensional supersymmetry to $\mathcal{N}=1$ in four dimensions and can yield chiral matter in the right representations [D47-B9]. This connected string theory to algebraic geometry in an essential way: the number of generations of fermions became a topological invariant (half the Euler characteristic of the manifold, for the standard embedding), and the Yukawa couplings became periods of the holomorphic three-form. String phenomenology was born — and so was the **moduli problem**: Calabi–Yau manifolds come with continuous families of metrics (moduli), and nothing in the perturbative theory fixed their values.

**Orbifolds and Kaluza–Klein reduction.** Parallel to the Calabi–Yau program, orbifold compactifications — quotienting a torus by a discrete symmetry group — provided simpler, exactly solvable models with realistic gauge groups and chiral matter. The mechanism is instructive: a toroidal compactification preserves too much supersymmetry (the resulting 4D theory is typically non-chiral and unrealistic), but quotienting by a discrete group $\Gamma$ breaks supersymmetry partially while retaining exact solvability — string amplitudes on orbifolds are computable by projecting onto $\Gamma$-invariant states and adding twisted-sector contributions from strings closed only up to a group element. The orbifold program produced explicit three-generation models with gauge groups close to the Standard Model, and its techniques (twisted sectors, discrete torsion, blow-ups relating orbifolds to smooth Calabi–Yau manifolds) became standard tools of string phenomenology. The older Kaluza–Klein idea (compactify on circles, recover lower-dimensional physics via harmonic expansion) was generalized to the string context: every compact dimension produces a tower of Kaluza–Klein modes with masses $\sim 1/R$, and string theory's consistency conditions (modular invariance, anomaly cancellation) constrain the allowed compactifications far more severely than field theory does.

**Early model building and its limits.** The mid-1980s saw the first attempts to connect string compactifications to observed physics: searches for vacua reproducing the Standard Model gauge group $SU(3) \times SU(2) \times U(1)$, three fermion generations, and reasonable Yukawa couplings. Some orbifold and Calabi–Yau models came remarkably close — correct gauge groups, plausible spectra — but none reproduced all Standard Model parameters, and all suffered from the unsolved moduli problem: the compactification geometry was not uniquely determined, so the predictions were not unique either. This tension — string theory's capacity to *contain* realistic physics versus its inability to *select* it — is the seed of the landscape debate that Part 2 §2.7–2.9 and Part 12 will trace.

**The moduli problem.** The crisis of the late 1980s: string theory had no mechanism to fix the size and shape of the compact dimensions, nor the string coupling $g_s$. The theory predicted a vast landscape of vacua differing in these parameters, with no principle selecting among them — a problem that would fester for two decades and eventually explode into the landscape/swampland debates of §2.7–2.8.

**The first superstring revolution's legacy.** By 1990, string theory had: a perturbatively consistent framework; five candidate 10D theories; a plausible route to 4D physics with realistic gauge groups; and a deep connection to mathematics (Calabi–Yau geometry, modular forms, representation theory). What it lacked: experimental confirmation, a non-perturbative definition, a solution to the moduli problem, and any understanding of whether the five theories were related. These gaps define the next two decades.

## 2.5 1989–1995: the duality revolution and the M-theory conjecture

The years 1989–95 transformed string theory's conception of itself, replacing the picture of five unrelated perturbative theories with that of a single, deeper structure glimpsed through a web of equivalences.

**T-duality (Buscher, 1987).** Thomas Buscher showed that string theory compactified on a circle of radius $R$ is *identical* to string theory compactified on a circle of radius $\alpha'/R$ — with momentum modes exchanged for winding modes and the string coupling inverted appropriately [D47-B10]. This is a perturbative, worldsheet-level duality: it follows from the fact that the string worldsheet cannot distinguish a compact dimension of radius $R$ from one of radius $\alpha'/R$, because the string has both momentum (quantized as $n/R$) and winding (quantized as $wR/\alpha'$) modes whose spectra are exchanged under $R \leftrightarrow \alpha'/R$. T-duality generalized to tori and other backgrounds becomes part of the larger **O(d,d) symmetry** of toroidal compactifications. Its profound implication: spacetime geometry itself is not fundamental — the theory has a symmetry that mixes geometry with its dual.

**S-duality (Montonen–Olive 1977 → Seiberg–Witten 1994).** A second, deeper kind of duality was anticipated by Montonen and Olive, who conjectured that certain supersymmetric gauge theories possess an electric–magnetic duality exchanging electrically charged particles with magnetic monopoles and strong coupling with weak [D47-B11]. Seiberg and Witten made this precise for $\mathcal{N}=4$ supersymmetric Yang–Mills theory, proving (in effect) that the theory at coupling $g$ is equivalent to itself at coupling $1/g$ with electric and magnetic excitations exchanged [D47-B12]. In string theory, S-duality relates the Type IIB string at coupling $g_s$ to itself at coupling $1/g_s$, with fundamental strings exchanged for D1-branes (Dirichlet strings) — a relation that could only be stated once D-branes were understood (see §2.6).

**String–string duality and the web.** By the early 1990s, evidence accumulated that the five superstring theories were not independent: heterotic $SO(32)$ on a circle of radius $R$ is T-dual to heterotic $E_8 \times E_8$ on a circle of radius $\alpha'/R$; Type IIA and Type IIB are T-dual on a circle; Type IIB is S-dual to itself; heterotic $SO(32)$ is S-dual to Type I. These relations formed a **duality web** — a network of equivalences suggesting that all five theories are different limits of a single underlying structure.

**M-theory (Witten, 1995).** Edward Witten's 1995 paper "String theory dynamics in various dimensions" made the conjecture explicit: the strong-coupling limit of Type IIA string theory is an eleven-dimensional theory whose low-energy limit is 11D supergravity, and the duality web is the shadow of this single parent theory [D47-B15]. The name *M-theory* was deliberately left ambiguous ("M" for membrane, magic, mystery, mother, or Witten's own joke about the missing mother of all theories). M-theory contains M2- and M5-branes as its fundamental extended objects; the strings of the perturbative theories are various compactifications or limits of these. The evidence was circumstantial but compelling: the BPS-saturated spectrum of 11D supergravity matched the D-brane spectrum of Type IIA in the strong-coupling limit, and the duality web closed only if such a parent existed. The status of M-theory remains, to this day, that of a **conjectured** non-perturbative completion — supported by an enormous web of consistency checks but lacking a complete definition (Level D).

**F-theory (Vafa, 1996).** Cumrun Vafa's F-theory provided a geometric reformulation of non-perturbative Type IIB string theory: a twelve-dimensional theory (with two dimensions compactified on a torus whose complex structure encodes the IIB axio-dilaton) in which the $(p,q)$-string bound states of S-duality become geometric objects [D47-B13]. F-theory is less a fundamental theory than a powerful organizing framework for non-perturbative string vacua, and it became central to flux compactifications and the landscape program.

**Matrix theory (BFSS, 1997).** Banks, Fischler, Shenker, and Susskind proposed that M-theory in the infinite-momentum frame is exactly described by a supersymmetric quantum-mechanical matrix model — the large-$N$ limit of $U(N)$ matrix quantum mechanics, whose degrees of freedom are D0-branes [D47-B17]. This gave the first concrete (if conjectural) non-perturbative definition of M-theory in a particular limit, and connected string theory to random matrix theory — a connection that would resurface decades later in SYK/JT gravity (§2.8).

## 2.6 1995–1998: D-branes, black-hole entropy, and the holographic principle

**D-branes (Polchinski, 1995).** Joseph Polchinski's paper "Dirichlet branes and Ramond–Ramond charges" identified the long-sought non-perturbative objects of string theory [D47-B14]. Open strings can satisfy two kinds of boundary conditions at their endpoints: Neumann (free to move) or Dirichlet (fixed in space). A D$p$-brane is the hypersurface on which open strings obey Dirichlet conditions in the transverse directions — a $p$-dimensional extended object. Polchinski showed that D-branes carry Ramond–Ramond charge, making them the sources of the RR gauge fields that had appeared in the supergravity spectrum but had no known microscopic origin. This was the missing piece of the duality web: D-branes are the non-perturbative states that S-duality and T-duality had been exchanging, and their tensions and charges are fixed by BPS arguments — making them calculable despite being non-perturbative.

**Strominger–Vafa (1996).** The first quantitative success of the non-perturbative theory: Andrew Strominger and Cumrun Vafa counted the microstates of a class of extremal black holes — BPS-saturated bound states of D-branes wrapping cycles of a Calabi–Yau — and reproduced the Bekenstein–Hawking entropy exactly [D47-B16]. For the five-dimensional black hole obtained from Type IIB on $K3 \times T^2$ (or equivalently Type IIA on $K3 \times S^1$), the counting reduces to a protected index that can be computed exactly, yielding $S = 2\pi\sqrt{Q_1 Q_5 n}$ — matching the supergravity result. This was the first derivation of black-hole entropy from a microscopic theory, and it transformed black holes from thermodynamic curiosities into windows on quantum gravity. The result is Level B for the extremal, supersymmetric case; its extension to non-extremal, astrophysical black holes remains incomplete (see §2.8 and Part 12).

**The holographic principle (Susskind, 't Hooft, 1993–95).** Independently of the D-brane developments, a conceptual revolution was brewing. Gerard 't Hooft argued that the number of degrees of freedom in a region of space scales with its *area*, not its volume — because any attempt to pack more entropy into a region collapses it into a black hole [context: D34 owns black-hole thermodynamics foundations]. Leonard Susskind generalized this into the **holographic principle**: the maximum entropy in a region is bounded by the area of its boundary in Planck units, $S \le A/(4\ell_P^2)$, suggesting that the fundamental degrees of freedom of quantum gravity live on boundaries, not in bulk volumes [D47-B38]. The principle was motivated by black-hole thermodynamics but stated as a general constraint on any quantum theory of gravity.

**AdS/CFT (Maldacena, 1997–98).** Juan Maldacena's conjecture provided the concrete realization: Type IIB string theory on $AdS_5 \times S^5$ (the near-horizon geometry of a stack of $N$ D3-branes) is exactly equivalent to $\mathcal{N}=4$ supersymmetric Yang–Mills theory in four dimensions, in the large-$N$, large-'t Hooft-coupling limit [D47-B20]. Witten supplied the dictionary between bulk and boundary operators; Gubser, Klebanov, and Polyakov computed correlation functions from supergravity [D47-B21][D47-B22]; Aharony, Gubser, Maldacena, Ooguri, and Oz wrote the comprehensive review that established the field [D47-B23]. The correspondence was quickly recognized as the first explicit realization of the holographic principle — and as a potential tool for strongly coupled gauge theories, since the gauge theory at strong coupling maps to weakly coupled classical supergravity. The status: a conjecture with overwhelming internal consistency evidence for the maximally supersymmetric case (Level B), with generalizations to less symmetric theories conjectural (Level C/D).

## 2.7 1999–2005: flux vacua and the landscape era

**Holographic applications proliferate (1999–2003).** The AdS/CFT correspondence rapidly became a computational tool beyond its original domain: holographic models of quark-gluon plasma (the celebrated $\eta/s = \hbar/4\pi k_B$ bound of Kovtun–Son–Starinets, 2005), holographic superconductors, strange-metal models for condensed matter, and the holographic renormalization-group program (Banks; de Boer–Verlinde–Verlinde) that recast the radial direction of AdS as a renormalization-group scale [D47-B37][D47-B56][D47-B57]. These applications are treated at the interface level here; the condensed-matter theory proper belongs to D26/D27.

**The moduli problem returns with a vengeance: flux compactifications.** The 2000s brought a partial resolution to the moduli problem — and a new crisis. Type IIB string theory admits *fluxes*: quantized field-strengths of the Ramond–Ramond and Neveu–Schwarz form fields threading the compactification manifold. These fluxes generate a superpotential (the Gukov–Vafa–Witten superpotential) that can stabilize the complex-structure and dilaton moduli, while non-perturbative effects (Euclidean D3-brane instantons, gaugino condensation on D7-branes) can stabilize the Kähler moduli. Bousso and Polchinski showed that the four-form flux on a Calabi–Yau orientifold is quantized in units that produce an enormous number of distinct vacua — of order $10^{100}$ or more — each with different flux quantum numbers and hence different low-energy physics [D47-B18]. The stabilization mechanism was made explicit by Kachru, Kallosh, Linde, and Trivedi (KKLT, 2003), who constructed metastable de Sitter vacua by combining flux stabilization with an anti-D3-brane uplift [D47-B19].

**The landscape.** The flux-vacua counting, combined with the statistical methods of Denef and Douglas [D47-B39], led Susskind to articulate the **string landscape**: the theory does not have a unique vacuum but an exponentially large (possibly infinite) set of metastable vacua, each corresponding to a different four-dimensional universe with different particle physics, cosmological constant, and coupling constants [D47-B40][D47-B41]. This was both a triumph — string theory had a mechanism for producing diverse low-energy physics — and a crisis: if the theory allows essentially all possible low-energy physics, it predicts nothing specific. The anthropic principle became a proposed selection mechanism (Level E; the argument that we observe a vacuum compatible with our existence is not a physical derivation but a selection effect), igniting a controversy that continues to the present (§2.9).

**The de Sitter problem emerges.** KKLT's construction of metastable de Sitter vacua — essential for matching the observed accelerating universe — immediately attracted scrutiny. The uplift mechanism relies on anti-D3-branes in a warped throat, and questions about its consistency (whether the uplift truly produces a metastable dS vacuum or destabilizes the compactification) remain debated [D47-B19 context]. This tension between the landscape's apparent need for dS vacua and string theory's difficulty in constructing them consistently is one of the central open problems of the field (Part 12).

---

## WORKED EXAMPLE 1 — The string length scale from the Regge slope

**Given.** The hadronic Regge slope $\alpha' \approx 0.9~\mathrm{GeV}^{-2}$ (Level A; established hadron phenomenology, §2.1).

**Find.** The corresponding string length $\ell_s = \sqrt{\alpha'}$ in SI units, and the string tension $T = 1/(2\pi\alpha')$.

**Governing relations.** $\ell_s^2 = \alpha'$; in SI units the tension is $T = \hbar c/(2\pi\alpha')$ (the natural-units formula $T = 1/(2\pi\alpha')$ is in energy² units and requires the $\hbar c$ conversion); $1~\mathrm{GeV}^{-1} = 1.973\times10^{-16}~\mathrm{m}$, $\hbar c = 3.16\times10^{-26}~\mathrm{J\,m}$ (CODATA 2022).

**Unit conversion.** $1~\mathrm{GeV}^{-2} = (1.973\times10^{-16}~\mathrm{m})^2 = 3.893\times10^{-32}~\mathrm{m}^2$.

**Calculation.**
- $\alpha' = 0.9 \times 3.893\times10^{-32} = 3.50\times10^{-32}~\mathrm{m}^2$.
- $\ell_s = \sqrt{3.50\times10^{-32}} = 1.87\times10^{-16}~\mathrm{m} \approx 0.187~\mathrm{fm}$ — the proton radius scale, as expected for a hadronic string.
- $T = \hbar c/(2\pi\alpha') = 3.16\times10^{-26}/(2\pi \times 3.50\times10^{-32}) = 3.16\times10^{-26}/2.20\times10^{-31} = 1.44\times10^{5}~\mathrm{J/m}$.
- Cross-check in GeV/fm: $1.44\times10^{5}~\mathrm{J/m} \times (1~\mathrm{GeV}/1.602\times10^{-10}~\mathrm{J}) \times (10^{-15}~\mathrm{m/fm}) = 1.44\times10^{5} \times 6.242\times10^{9} \times 10^{-15} = 0.90~\mathrm{GeV/fm}$.
- Cross-check in natural units: $T = 1/(2\pi \times 0.9~\mathrm{GeV}^{-2}) = 0.177~\mathrm{GeV}^2 = (0.421~\mathrm{GeV})^2$, the standard hadronic string tension $\approx (420~\mathrm{MeV})^2$ (Level A; hadron phenomenology). All three routes agree.

**Interpretation.** For the *hadronic* dual model, $\ell_s \sim 0.2$ fm — the scale of the strong interaction. For *fundamental* string theory, the same formulas apply with $\ell_s$ pushed to the Planck scale $\ell_P \approx 1.6\times10^{-35}$ m, giving $\alpha' \sim 2.6\times10^{-70}~\mathrm{m}^2$ and $T \sim 2\times10^{43}~\mathrm{J/m}$ — a tension $\sim 10^{38}$ times larger than the hadronic one. The unit check confirms dimensional consistency: $\alpha'$ has units of length² (or energy⁻²), $\ell_s$ of length, $T$ of energy/length = force, and the $\hbar c$ factor is what converts the natural-units energy² tension into SI energy-per-length. The Regge-slope-to-string-length conversion is the bridge between the 1968 phenomenology and the modern theory.

## FIGURE DESCRIPTION 1 — Duality in the Veneziano amplitude

**Figure 2.1 (conceptual diagram, to be rendered).** Two panels showing the same four-point amplitude in two channels. *Left panel (s-channel):* two incoming open strings (horizontal lines) merge at a vertex into an intermediate string propagating vertically, then split into two outgoing strings — representing the sum over $s$-channel resonances $\alpha(s) = n$. *Right panel (t-channel):* the same topology rotated 90°, with the intermediate string propagating horizontally — representing the sum over $t$-channel exchanges. A caption states: "The Veneziano amplitude $A(s,t) \propto \Gamma(-\alpha(s))\Gamma(-\alpha(t))/\Gamma(-\alpha(s)-\alpha(t))$ is simultaneously the $s$-channel and $t$-channel expansion; the absence of double poles in the product is the stringy generalization of crossing symmetry. Worldsheet picture: a single strip with vertex operators at four boundary points; the two channels are two different ways of slicing the same worldsheet." Evidence level: schematic; exact for the tree-level open-string amplitude.

---

*Installment 1 ends at §2.7. Installment 2 continues Part 2 (§§2.8–2.10: swampland program, islands/Page curve, SYK/JT, amplitudes revolution, de Sitter controversy, historical controversies, key figures table) and completes Part 3 (Fundamental Concepts and Terminology, §§3.1–3.11).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        47 — String Theory & Higher-Dimensional Physics
CURRENT DOCUMENT ID:   PHYS-D47
CURRENT PART:          2 (through §2.7)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D47 reconnaissance; TOC/allocation; bibliography (85 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.7
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.8–2.10; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 of 90,000 target (~8%)
SOURCES CONSULTED:     [D47-B1]–[D47-B23], [D47-B37]–[D47-B41]; CODATA 2022 for unit conversions
EQUATIONS DOCUMENTED:  Veneziano amplitude; Nambu–Goto action (verbal); Regge trajectory J=α(0)+α'm²;
                       T=1/(2πα'); ℓ_s=√α' (worked example); ℓ_P≈1.6e-35 m; S≤A/4ℓ_P² (holographic bound)
IMPORTANT CONCEPTS ESTABLISHED: dual resonance model; Regge trajectories; duality (s↔t);
                       Nambu–Goto/Polyakov action; RNS formalism; GSO projection;
                       spacetime supersymmetry from worldsheet SUSY; anomaly cancellation;
                       heterotic strings; Calabi–Yau compactification; moduli problem;
                       T-duality; S-duality; U-duality (previewed); M-theory conjecture;
                       F-theory; matrix theory; D-branes; RR charge; BPS states;
                       Strominger–Vafa entropy; holographic principle; AdS/CFT;
                       flux compactifications; KKLT; landscape; de Sitter problem
CROSS-REFERENCES CREATED: D17 (GR), D20 (QM), D21 (QFT), D22 (SM), D24 (QI), D26/D27 (condensed matter),
                       D33 (cosmology), D34 (black holes), D46 (QG), D48 (dark sector),
                       D49 (chaos), D50 (emergence)
UNRESOLVED RESEARCH QUESTIONS: non-perturbative M-theory definition; landscape predictivity;
                       de Sitter construction; experimental testability
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D47-Inst-02.md — Part 2 §§2.8–2.10
                       (2005–2026: swampland program [Ooguri–Vafa 2007, B24];
                       islands/Page curve [Almheiri et al. 2019, B26]; SYK/JT gravity
                       [Sachdev–Ye 1993, Kitaev 2015, Stanford–Witten 2017, B27–B29];
                       amplitudes revolution [amplituhedron B32, CHY B33];
                       de Sitter controversy; §2.9 historical controversies
                       (dual model vs QCD, rise/fall/rebirth, "not even wrong",
                       landscape vs uniqueness, anthropic reasoning, falsifiability);
                       §2.10 key figures table with priority disputes)
                       then Part 3 complete (§§3.1–3.11: string/branes/M-theory/duality/
                       compactification/holography/QG concepts, terminology table,
                       misconceptions catalog).
                       NOTE: realized installment size ~7,000 words vs TOC plan of ~13,500;
                       TOC installment allocation to be rebalanced (Part 2 split across
                       Inst-01/Inst-02; subsequent installments may shift by one).
```
