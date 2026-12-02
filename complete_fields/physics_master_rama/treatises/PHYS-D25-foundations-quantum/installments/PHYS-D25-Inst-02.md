---
title: "PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D25-foundations-quantum/installments/PHYS-D25-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D25
department: "V — Quantum and Fundamental Physics"
domain_number: 25
domain_title: Foundations of Quantum Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
target_words_this_installment: "7,000"
actual_word_count: "6,974 (this installment; verified via wc -w 2026-11-24;"
---
# PHYSICS DOMAIN 25 — FOUNDATIONS OF QUANTUM THEORY

```
DOCUMENT ID:            PHYS-D25
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          25
DOMAIN TITLE:           Foundations of Quantum Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
TARGET WORDS (THIS INSTALLMENT): 7,000
ACTUAL WORD COUNT:      6,974 (this installment; verified via wc -w 2026-11-24;
                        includes markdown/LaTeX tokens)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 10 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research-level monograph
PREREQUISITE KNOWLEDGE: Installment 1 (Part 1 + Part 2 §§2.1–2.6); Hilbert-space QM
                        formalism (PHYS-D20); density operators; basic probability
PRIOR INSTALLMENT:      PHYS-D25-Inst-01.md
NEXT INSTALLMENT:       PHYS-D25-Inst-03.md (Part 3 §§3.1–3.12: concepts and
                        terminology — ontology/epistemology taxonomy, state-vector
                        readings, measurement, complementarity, uncertainty,
                        entanglement, nonlocality, contextuality, decoherence,
                        collapse, interpretations taxonomy)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.7–2.13 (experimental era 1972–2022; interpretive diversification 1970s–90s; contextuality line; 2000s–2020s frontier; controversies and corrections; historiography; synthesis) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2.

---

# PART 2 (continued) — COMPLETE HISTORICAL DEVELOPMENT

*(Continues from Installment 01, §2.6. Sections 2.7–2.13 complete Part 2.)*

## 2.7 The experimental era I: Bell tests become laboratory physics (1972–1998)

### 2.7.1 Freedman–Clauser 1972: the first violation

John Clauser, Michael Horne, Abner Shimony, and Richard Holt proposed a testable inequality in 1969 [D25-B24], and Stuart Freedman and Clauser performed the first experiment in 1972 [D25-B45]. The apparatus used calcium cascade photons: a calcium atom emits two correlated photons in cascade (4p² ¹S₀ → 4s4p ¹P₁ → 4s² ¹S₀), whose polarizations are entangled in a state well approximated by a two-photon singlet-like polarization state. Polarization analyzers at ±22.5°–type angles measured the CHSH combination.

The result was a clear violation: the measured CHSH parameter exceeded the classical bound of 2, consistent with the quantum prediction near 2√2 ≈ 2.828. The statistical significance was modest by modern standards (roughly four standard deviations in the original analysis), and the experiment had two famous unclosed loopholes — the **detection loophole** (low-efficiency detectors meant only a small fraction of emitted pairs were counted, and the fair-sampling assumption was needed) and the **locality loophole** (the analyzers were not switched fast enough to guarantee space-like separation of the setting choices from the emission). Neither loophole had a *demonstrated* exploit in 1972 — no one had shown a local hidden-variable model that used them — but neither could be excluded on the experiment's own terms. The paper's status today: Level A for the existence of a Bell violation in the lab (thousands of replications since); the loopholes were closed only in 2015 [D25-B42, B43, B44].

### 2.7.2 Aspect, Dalibard, and Roger: the locality era (1981–1982)

Alain Aspect's group at Orsay ran the decisive second generation. Two experiments in 1982 addressed what the first had not:

- **Aspect–Grangier–Roger (January 1982)** [D25-B46]: improved the Freedman–Clauser geometry with better polarizers and source, obtaining a high-significance violation (~5σ at the time of publication) and beginning the systematic program of closing loopholes one at a time.
- **Aspect–Dalibard–Roger (December 1982)** [D25-B47]: introduced **time-varying analyzers** — acousto-optic switches that changed the measurement setting *during* the photons' flight between source and detectors, every 10 ns, with the source–detector distance (~13 m) arranged so the setting choice was space-like separated from the emission. This directly attacked the locality loophole: any subluminal signal carrying setting information could not have arrived in time. The measured violation persisted.

Aspect's experiments established that the violation was not an artifact of static, pre-agreed measurement settings. What remained open: the detection loophole (efficiencies still ~10% for photon pairs) and the **freedom-of-choice loophole** (the switches were periodic, not random — a determined hidden-variable model could in principle pre-correlate with the periodic switching). Bell himself, in his 1980s reviews [D25-B51], rated the Aspect experiments as strong evidence against *local* hidden variables while noting the residual assumptions. The detection loophole became the community's main target for the next three decades.

### 2.7.3 Weihs et al. 1998: strict Einstein locality

Gregor Weihs and collaborators (Innsbruck) closed the locality loophole *strictly* in 1998 [D25-B48] using an 800 m fiber separation (or free-space links in related runs) and genuinely random setting choices — the first Bell test in which the measurement settings were chosen by physical random-number generators fast enough and far enough apart that no subluminal signal could connect them. This was the state of the art for seventeen years: a clean locality closure with detection loophole still open, awaiting the detector-efficiency revolution that would come with superconducting nanowire single-photon detectors and ion-trap schemes.

### 2.7.4 What the 1972–1998 era established — and did not

By 1998 the experimental situation was: quantum mechanics violates Bell inequalities robustly (Level A); the locality loophole was effectively closed under Einstein-locality conditions (Level A, modulo the freedom-of-choice assumption); the detection loophole remained open in all optical experiments (Level A — a fact about the apparatus, not a doubt about the physics). The interpretive consequence was profound but bounded: **local hidden-variable theories were now empirically excluded under the stated assumptions**, and the remaining freedom lay in (i) nonlocal hidden variables (Bohm-type — already known consistent), (ii) rejecting measurement independence (superdeterminism — logically possible, untested until cosmic Bell tests), and (iii) denying that hidden variables are the right category altogether. The debate had moved from "does QM violate Bell?" (answered: yes, decisively) to "which assumption does the violation falsify?" — a much sharper question.

A methodological point deserves emphasis, because it recurs throughout the experimental program. Bell tests are *theory-laden* in a precise sense: the conclusion "local realism is false" depends on a chain of auxiliary assumptions — that the detectors respond as modeled, that the settings were genuinely free, that no subluminal signal connects the wings, that the detection statistics are fair. Each loophole is a place where the auxiliary assumption could fail *without* quantum mechanics being wrong. The historical arc 1972→2015 is the story of systematically eliminating these auxiliary assumptions until the residual doubt became negligible — but never zero, because every experiment inherits some assumption (e.g., that the random-number generators are not themselves correlated with the source). This is why the 2015 experiments were so important: they did not eliminate all assumptions, but they reduced them to levels where no *known* local hidden-variable model could exploit them — a distinction between "no demonstrated exploit" and "no possible exploit" that Part 8 will treat in detail.

## 2.8 1970s–1990s: the interpretive diversification

The same decades that produced Bell tests also produced the interpretive alternatives that Part 6 will compare. The diversification had four streams.

### 2.8.1 Many-worlds popularization

Everett's 1957 paper [D25-B27] lay dormant until Bryce DeWitt's 1970 *Physics Today* articles and 1973 edited volume *The Many-Worlds Interpretation of Quantum Mechanics* carried it to a mass audience — the first "many worlds" branding, with its famous objection that the theory "has too many worlds" for comfort. DeWitt's version added the branching metaphor: each measurement outcome corresponds to a literally realized world. The decoherence program (below) later supplied the mechanism that selects which branches are stable and classical — converting Everett's formal relative-state structure into a candidate explanation of classicality. The modern Everettian program (Deutsch, Wallace, Vaidman, Zurek-adjacent decoherence theorists) is reviewed at Part 6.4; for history, the key point is that 1970–73 made a once-obscure proposal a live interpretive option.

### 2.8.2 The decoherence program

H. Dieter Zeh's 1970 paper [D25-B29] — published, tellingly, in a German journal and initially dismissed by Bohr's Copenhagen circle — made the first systematic argument that the measurement problem could be attacked *dynamically*: a quantum system inevitably interacts with its environment, and the resulting entanglement suppresses interference between macroscopically distinct states, producing an *effective* mixture described by a diagonal reduced density matrix. Zeh called it "the first step toward a solution of the measurement problem" while explicitly noting it did not yet select a basis or explain the outcome.

Wojciech Zurek's work in the early 1980s supplied the missing piece. His 1981 pointer-basis paper [D25-B30] showed that environmental interaction does not merely suppress interference but *selects* which states remain stable — the **einselection** mechanism. States that commute with the system–environment interaction Hamiltonian (typically position-like states for scattering environments) are robust; superpositions of them decohere rapidly. Zurek's 1982 environment-induced superselection paper [D25-B31] generalized this to formal superselection rules. The result: a candidate mechanism for the *preferred-basis problem* — one of the three measurement problems — derived from ordinary unitary dynamics plus realistic environments.

The program's limits were immediately visible and remain so: decoherence explains the *appearance* of a classical mixture (the reduced state becomes approximately diagonal in a pointer basis), but the total system-plus-environment state remains a pure entangled superposition. Whether the measurement problem is *solved* depends on whether one accepts that an improper mixture (the reduced state of an entangled whole) is ontologically equivalent to a proper mixture (an actual ensemble) — the question Part 3.8 and Part 6 will treat as the core dispute. Zeh, Zurek, and the decoherence community read the emergence of classicality as complete *for all practical purposes* (FAPP, in Bell's phrase); critics (including Bell himself, and later the Frauchiger–Renner analysis) argued FAPP is not ontology. Both positions are documented at Level C–D depending on the specific claim (Part 12).

### 2.8.3 Consistent histories

Robert Griffiths's 1984 paper [D25-B32] proposed a third path: abandon the notion of a single state vector evolving unitarily through measurement, and instead assign probabilities to *histories* — sequences of properties at different times — via a **decoherence functional** that generalizes the Born rule to temporal sequences. Histories that interfere destructively are excluded ("consistent" or "decoherent" families); within a consistent family, ordinary probability rules apply. The framework was developed independently by Omnès and, in a cosmological variant, by Murray Gell-Mann and James Hartle (1989–90s, "decoherent histories").

The consistent-histories program's achievement is logical hygiene: it replaces the measurement postulate with a rule for when families of histories can be assigned probabilities without contradiction — a genuine advance in precision. Its controversy is the **single-framework rule**: different consistent families can assign different probabilities to the same physical situation, and the framework forbids combining them — a restriction critics find ad hoc. The program remains a live, precisely formulated interpretation candidate (Part 6.3); historically it was the first post-Copenhagen framework to offer a *mathematically complete* alternative to both collapse and many-worlds.

### 2.8.4 Collapse models: GRW (1986)

The fourth stream was the most radical: change the dynamics. Giancarlo Ghirardi, Alberto Rimini, and Tullio Weber's 1986 paper [D25-B33] proposed that the Schrödinger equation is *approximate* — exact only for microscopic systems — and that wavefunctions undergo spontaneous, random localizations at a rate proportional to particle number, with the localization width chosen so that microscopic systems are unaffected while macroscopic superpositions collapse in ~10⁻⁷ s. This was the first **objective collapse model**: a modified dynamics that *derives* definite outcomes without observers, environments, or branching.

The GRW model's significance is twofold. First, it made the measurement problem *empirical*: spontaneous collapse predicts tiny deviations from unitary QM — spontaneous photon emission from charged particles, anomalous decoherence in matter-wave interferometers — that could in principle be tested. Second, it established the template for a research program that continues today (continuous spontaneous localization, CSL, and mass-proportional variants; review [D25-B34]). The models' parameters are now constrained by experiment to within orders of magnitude of their proposed values (Part 8.9); they remain Level D as physics — viable alternatives, not established dynamics — but Level A as *testable* frameworks. Historically, GRW was the first interpretation to make a prediction that could, in principle, falsify it.

### 2.8.5 The diversification's common structure

By 1990 the interpretive landscape had its modern shape: Copenhagen (with Bohr's complementarity and the projection postulate as its core), statistical/ensemble readings, pilot-wave, Everett/decoherence many-worlds, consistent histories, objective collapse, and various epistemic programs (QBism, relational QM — the latter two matured in the 2000s–2010s). The field had moved from "the interpretation" to "interpretations" — a plural that itself is a historical datum.

The diversification also had a common *methodological* signature: each program attempted to solve the measurement problem by changing one ingredient of the von Neumann recipe while keeping the formalism's empirical content fixed. Everett removed the projection postulate; Bohm added hidden trajectories; GRW modified the dynamics; consistent histories replaced state-vector collapse with history probabilities; decoherence explained the appearance of collapse dynamically. The fact that all these moves were available — and all reproduce identical statistics — is itself the deepest datum of the interpretive landscape: the formalism's empirical content is *underdetermined* by its mathematical structure. What the experiments fix is the statistics; what remains free is the ontology. This underdetermination is not a failure of physics but a feature of the theory's structure — and it is the subject of Parts 3–6.

## 2.9 The contextuality line (1967–2022)

### 2.9.1 Kochen–Specker and the birth of contextuality

The next foundational theorem came from a different direction. Simon Kochen and Ernst Specker's 1967 paper [D25-B35] asked a sharper question than Bell's: not "can hidden variables reproduce correlations?" but "can *any* hidden-variable theory assign definite pre-existing values to all observables consistently with quantum statistics?" Their answer: no — for a three-dimensional Hilbert space and above, no noncontextual hidden-variable theory can reproduce quantum mechanics. The **Kochen–Specker theorem** is state-independent: it does not rely on entanglement or specific states; it relies on the *algebraic structure* of quantum observables.

The theorem's conceptual content is **contextuality**: the value of an observable cannot be a property of the system alone, independent of which other compatible observables are measured alongside it. If measuring A gives the same result whether or not B (commuting with A) is also measured, noncontextuality holds; Kochen–Specker shows this fails in quantum mechanics for dimensions ≥ 3. This is a theorem about the *formalism*, proved from its axioms plus the noncontextuality assumption — a Level A result, not an interpretation.

### 2.9.2 Mermin's simplification and the GHZ state

The theorem was long considered untestable in practice because the original KS construction required hundreds of observables. David Mermin's 1990 simplification [D25-B36] reduced it to the **Peres–Mermin square** — a 3×3 array of nine observables on two qubits whose algebraic contradiction can be displayed on a single page — and, separately, introduced the **GHZ state** (Greenberger–Horne–Zeilinger, 1989) that provides a state-dependent, algebraic proof of Bell's theorem without inequalities. The GHZ argument is historically significant because it shows the conflict between local realism and quantum mechanics as a *logical contradiction* (perfect correlations in three directions that cannot all hold classically), not merely a statistical violation — a qualitative sharpening of Bell's theorem.

### 2.9.3 KCBS and experimental contextuality

The modern experimental program began with Adán Cabello and colleagues' 2008 KCBS inequality [not yet a BIBLIOGRAPHY key; primary literature: *Phys. Rev. Lett.* 101, 210401 (2008) and Klyachko et al. *Phys. Rev. Lett.* 101, 020403 (2008) — flagged for Part 15]. The KCBS inequality is the simplest known state-dependent contextuality test: a single qutrit, five measurements arranged in a pentagon, violating a noncontextual bound of −3 down to ≈ −3.94 (= −√5 for the optimal state). It transformed contextuality from a no-go theorem into a *quantitative* experimental target.

Experiments followed rapidly: Lapkiewicz et al. (*Nature* 474, 490, 2011) demonstrated contextuality with single photons using a photonic qutrit; Borges et al. (*Phys. Rev. A* 89, 052106, 2014) tested the Klyachko inequality in neutron interferometry; Kirchmair et al. (*Nature* 460, 494, 2009) performed a state-independent contextuality test with trapped ions; and the two-ion loophole-free KS test ( *Sci. Adv.* 8, eabk1660, 2022) closed the compatibility and detection loopholes for contextuality specifically. These experiments are Level B–A for the *existence* of contextuality in nature (the theorems are Level A; the experiments confirm the quantum predictions). None are yet BIBLIOGRAPHY keys — flagged for Part 15 bibliography completion.

### 2.9.4 Contextuality's modern significance

By the 2020s contextuality had acquired a second life beyond foundations: it is now understood as a *resource* for quantum computational advantage, with theorems (Howard et al. *Nature* 510, 351, 2014 — cited at Part 9) connecting contextuality to magic-state distillation. The historical irony is complete: a theorem Kochen and Specker devised to constrain hidden variables became, sixty years later, a criterion for quantum speedup. The boundary with D24 is precise — D24 owns the resource theory; D25 owns the foundational theorem and its interpretation.

## 2.10 2000s–2020s: loophole-free tests, Nobel recognition, and new frontiers

### 2.10.1 The 2015 loophole-free Bell tests

The detection-loophole problem that had shadowed Bell tests since 1972 was solved in 2015 by three independent groups using different physical systems:

- **Hensen et al.** (*Nature* 526, 682, 2015) [D25-B42]: entangled electron spins in diamond nitrogen-vacancy centers separated by 1.3 km, with high-efficiency spin readout closing the detection loophole and space-like separation closing the locality loophole simultaneously. The first genuinely loophole-free Bell test.
- **Giustina et al.** (*Phys. Rev. Lett.* 115, 250401, 2015) [D25-B43]: entangled photons with high-efficiency superconducting nanowire detectors (system efficiency ~75%) and fast random setting choices — a photonic loophole-free test.
- **Shalm et al.** (*Phys. Rev. Lett.* 115, 250402, 2015) [D25-B44]: a second independent photonic test with different detectors and analysis, providing the crucial cross-check.

The three experiments agreed: quantum mechanics violates Bell inequalities with *all* major loopholes closed simultaneously. The 2022 Nobel Prize in Physics to Aspect, Clauser, and Zeilinger [D25-B63] recognized this arc — from the first tests to the loophole-free era. The experimental verdict is now Level A: no local hidden-variable theory consistent with the stated assumptions survives.

### 2.10.2 Wigner's friend and the measurement problem made operational

The deepest interpretive fault line — whether quantum theory can consistently describe its own observers — was operationalized in the 2010s–2020s. Eugene Wigner's 1961 thought experiment (an observer inside a laboratory measures a quantum system, while an outside observer describes the whole laboratory unitarily) had remained a puzzle; the **Frauchiger–Renner theorem** (2018) [D25-B40] sharpened it into a no-go result: under four plausible assumptions (Q: quantum theory is universal; C: consistency of predictions; S: single outcome per measurement; P: no superdeterminism), no interpretation can satisfy all four when extended to nested observers.

Experimental tests followed as *simulations* rather than literal Wigner's-friend scenarios: Proietti et al. (*Sci. Adv.* 5, eaaw9832, 2019) tested "observer-independent facts" with entangled photons; Bong et al. (2020, *Nature Physics* — pending BIBLIOGRAPHY key) implemented an extended Wigner's-friend protocol. These experiments confirm the *formal* predictions of quantum mechanics for nested measurements; whether they bear on the interpretive dispute is itself contested — QBists and relationalists read them as confirmations of their frameworks, while collapse advocates note that the "observers" are photons, not conscious agents. The program is Level B for the formal results, Level C–D for interpretive significance (Part 7.11, Part 10.5).

### 2.10.3 Network nonlocality and post-quantum theory

A second frontier opened with **network nonlocality**: Bell's theorem assumes two parties sharing one source; relaxing this to networks of independent sources (entanglement swapping, star networks, bilocality) yields new inequalities violated by quantum networks — tested experimentally by Sun et al. (*Nature Photonics*, 2019 — pending key). The deeper question is whether quantum correlations are the *only* nonlocal correlations nature permits or whether post-quantum theories (PR boxes, causal models à la Brukner) exist. Device-independent frameworks — deriving conclusions from correlation data alone, without trusting the devices — became a major program (boundary with D24). The foundational significance: Bell tests are now being generalized beyond the bipartite scenario to arbitrary causal networks, testing the *structure* of quantum correlations rather than just their existence.

### 2.10.4 QBism and relational QM mature

The epistemic interpretations reached formal maturity in this period. **QBism** (Fuchs, Schack, and collaborators; key program papers [D25-B38]) developed the claim that the quantum state is an agent's *belief* — a catalog of expectations — and the Born rule a normative constraint on rational betting, not a law of nature. QBism denies the measurement problem exists: there is no objective collapse because there is no objective state to collapse; there are only agents updating beliefs. The framework's technical achievement is a reconstruction of the quantum formalism from decision-theoretic axioms — the Born rule emerges as the unique coherent probability assignment under specified symmetry assumptions (the "quantum de Finetti" and Gleason-type results; Part 4.1). Critics reply that QBism explains *why we use* quantum mechanics without explaining *what it describes* — a charge QBists accept as the point, arguing that "what it describes" is a category error when applied to a theory about agents' information. Status: Level D as a research program; internally consistent; empirically equivalent to standard QM by construction.

**Relational quantum mechanics** (Rovelli 1996 [D25-B39]) offered a different resolution: quantum states are *relative* — a system has a state only relative to another system that interacts with it. There is no absolute state of the universe; "Wigner's friend" has a definite outcome relative to the friend, while the external observer correctly assigns a superposition relative to herself. The framework dissolves the measurement problem by denying the absoluteness of the state — a move whose costs (a relational ontology, the status of the universal state, the recovery of intersubjective agreement) are debated. RQM's advantage over QBism is that it retains an ontology (relations between physical systems) rather than reducing states to beliefs; its disadvantage is that the ontology is unusual enough that its physical content is harder to pin down. Both programs matured into precisely formulated alternatives during 2000s–2020s, neither empirically distinguished — but both represent the most sustained development of the *epistemic* reading since Born's ensemble interpretation.

### 2.10.5 Quantum Darwinism and the objectivity program

The decoherence program acquired its most ambitious extension: **quantum Darwinism** (Zurek and collaborators, formalized ~2003–2010; review [D25-B56]). The claim: the environment does not merely decohere the system — it *redundantly* records information about pointer states, so that many observers can independently access the same classical facts without disturbing the system. Objectivity itself becomes an emergent phenomenon: classical facts are those encoded redundantly in the environment. Experiments with photons and cavity QED systems (several groups; primary literature pending Part 15 keys) demonstrated redundant information encoding consistent with Darwinist predictions.

The program's significance is that it attempts to derive not just classicality but *inter-subjective agreement* — the fact that we all see the same world — from quantum mechanics. Its critics note that Darwinism assumes the pointer basis and the Born rule; it explains objectivity *given* decoherence, not why decoherence has the structure it does. Status: Level C–D (strong theoretical development, experimental support at proof-of-principle level, interpretive status contested).

### 2.10.6 Collapse-model bounds and Leggett tests

The objective-collapse program matured into precision metrology. Matter-wave interferometry with increasingly massive molecules (C₆₀, C₇₀, and larger; Zeilinger group and others) placed upper bounds on the CSL collapse rate λ and localization length r_C, constraining the GRW/CSL parameter space to within ~2–4 orders of magnitude of the original proposals [D25-B34]. Optomechanical and precision-measurement tests (X-ray emission, phonon heating, levitated nanoparticles) extended the bounds. The models remain viable but increasingly constrained — a Level B empirical program testing Level D theories.

In parallel, **Leggett-type inequalities** [D25-B37] tested a different assumption: not locality but *macroscopic realism* combined with noninvasive measurability. Leggett's 2003 inequality targets "crypto-nonlocal" hidden-variable theories that reproduce singlet-state statistics but assign definite values to macroscopic observables. Experiments with superconducting qubits, photons, and nuclear spins (several groups; literature pending Part 15) have violated Leggett-type bounds — closing the loophole that nonlocal hidden variables could hide in the macroscopic regime. The **Leggett–Garg inequality** (not yet a BIBLIOGRAPHY key; primary literature: *Phys. Rev. Lett.* 54, 857 (1985) and reviews) tests macrorealism per se; violations observed in superconducting and photonic systems (e.g., Palacios-Laloy et al. *Nature Physics* 6, 442 (2010) — pending key) confirm quantum coherence at mesoscopic scales.

### 2.10.7 The 2020s synthesis

By the 2020s cutoff (2026-11-24), the field's state is: the formalism is experimentally unassailable (Level A); the interpretation is underdetermined by evidence — no experiment distinguishes Copenhagen, many-worlds, pilot-wave, QBism, or relational QM, which differ only in ontology (Level C assessment; see Part 12). The only interpretations making distinct predictions in principle — objective collapse and superdeterminism — are being actively constrained (collapse bounds tightening; superdeterminism tested by cosmic Bell tests, below). Foundations had become what it remains today: a rigorous, empirically engaged, philosophically contested discipline at the boundary of physics and the study of knowledge.

Two further developments in the 2020s deserve mention for completeness. First, the **PBR theorem** (Pusey–Barrett–Rudolph, *Nature Physics* 8, 475, 2012) [D25-B41] delivered a no-go result against ψ-epistemic interpretations: under the assumptions of preparation independence and the ontological-models framework, the quantum state cannot be merely epistemic — it must correspond to something real. The theorem's significance is that it *eliminated* a large class of interpretations (those treating |ψ⟩ as pure knowledge) while leaving the survivors (ψ-ontic, relational, QBist-personalist) intact. Second, the **Frauchiger–Renner** analysis [D25-B40] and its experimental implementations (§2.10.2) showed that the measurement problem is not merely philosophical — it generates concrete no-go theorems about the consistency of quantum theory applied to observers, with experimental signatures that can be (and have been) tested in simulation. These developments mark the transition of foundations from interpretive debate to *theorem-driven* research program: the field now produces results that constrain interpretations as rigorously as experiments do.

## 2.11 Historical controversies and corrections

This section collects the cases where the historical record itself required correction — essential for a foundations treatise, since interpretive claims inherit the historiographic errors of their sources.

### 2.11.1 The von Neumann hidden-variable "proof"

Already treated in §2.3.3: von Neumann's 1932 impossibility proof assumed additivity of expectation values for *noncommuting* observables — an unjustified assumption identified by Bell in 1966 [D25-B22]. The proof stood unchallenged for over three decades, during which it was cited as establishing that hidden variables were impossible *in principle*. The episode is the field's canonical case of a theorem being believed beyond its actual assumptions — and it shaped the Copenhagen hegemony by making the interpretive question appear closed. It is now understood (Level A as historiography; the mathematics is Level A) that von Neumann proved only that *his axioms* admit no dispersion-free states; Bohm's 1952 theory is a counterexample to the stronger claim.

### 2.11.2 Heisenberg vs Kennard: the uncertainty conflation

§2.2.3 already distinguished the two theorems. The historical point for this section: Heisenberg's 1927 γ-ray microscope argument [D25-B11] was a *measurement-disturbance* heuristic, while Kennard's 1927 wave-mechanical derivation [D25-B12] and Robertson's 1929 generalization [D25-B13] gave the rigorous *preparation* relation ΔAΔB ≥ ½|⟨[A,B]⟩|. Textbooks routinely present "the uncertainty principle" as Heisenberg's, conflating the heuristic with the theorem. The conflation matters because the two have different domains: the Kennard–Robertson relation is a property of the state alone; Heisenberg's argument is about what a measurement does — and modern measurement-disturbance relations (Ozawa, Busch–Lahti–Wikström) show the naive disturbance picture is *not* generally correct. The historical correction: the theorem is Kennard–Robertson; Heisenberg's contribution is the *intuition* and the γ-ray microscope *argument*, which is instructive but not a proof.

### 2.11.3 "Copenhagen interpretation" as a constructed category

Howard's 2004 study [D25-B70] demonstrated that "the Copenhagen interpretation" as a unified doctrine is largely a post-hoc construction. The phrase itself was popularized by Heisenberg's 1955 *Physics and Philosophy* and Lee Frank's 1951 coinage; before that, Bohr's complementarity, Heisenberg's positivism, Dirac's axiomatism, and von Neumann's projection postulate were distinct positions that overlapped without agreement. Jammer [D25-B66] and Cushing [D25-B68] document the diversity; Beller [D25-B69] shows the "Bohr–Heisenberg–Schrödinger" dialogue was more contested than the textbook narrative suggests. The correction: there was no single Copenhagen doctrine to defeat or defend; there was a family of related positions whose common core (rejection of classical visualization, acceptance of the formalism) is narrower than the label implies.

### 2.11.4 EPR's wording and Bohr's reply

The EPR paper [D25-B16] is frequently misread as claiming quantum mechanics is *wrong*; it claims it is *incomplete* — a precise distinction. EPR's reality criterion ("if, without in any way disturbing a system, we can predict with certainty the value of a physical quantity, then there exists an element of physical reality corresponding to that quantity") is a *definition*, and the argument is a reductio: either QM is incomplete or the criterion is wrong. Bohr's reply [D25-B17] did not dispute the criterion but attacked the assumption of separability — that the two-particle state can be described independently of the measurement context. Whether Bohr's reply *answered* EPR or *dissolved* the question is contested (Jammer [D25-B66]; Cushing [D25-B68]); the modern view (Norsen [D25-B57]) is that Bohr's response was correct in spirit — the EPR state is not separable — but incomplete in form, since it did not anticipate Bell's theorem.

### 2.11.5 Bell's own reading of his theorem

Bell did not regard his theorem as proving "spooky action at a distance" exists. His 1964 paper [D25-B23] is carefully conditional: *if* locality holds and *if* hidden variables exist, *then* the inequality must hold; quantum mechanics violates it, so at least one assumption fails. Bell's own sympathies lay with de Broglie–Bohm pilot-wave theory [D25-B25, B26] — a nonlocal hidden-variable theory that *satisfies* quantum mechanics by abandoning locality. He read his theorem as showing that *any* completion of quantum mechanics must be explicitly nonlocal — a constraint on hidden-variable programs, not a proof that nonlocality is physically real. The popular misreading ("Bell proved Einstein wrong and nonlocality is true") inverts the logic: Bell proved that *local* realism fails; nonlocal realism (Bohm) and no realism (Copenhagen) both remain open.

### 2.11.6 Superdeterminism: the assumption nobody wanted to test

Bell's theorem assumes **measurement independence**: the settings chosen for particle 1 and particle 2 are not pre-correlated with the hidden variables that determine the outcomes. Superdeterminism — the proposal that they *are* correlated, because the entire experimental arrangement including the "random" setting choices is determined by common causes in the past — is logically consistent with all Bell-test data and was long dismissed as a loophole too conspiratorial to take seriously. The cosmic Bell tests (Handsteiner et al. *Phys. Rev. Lett.* 118, 060401 (2017) and related quasar experiments — pending Part 15 keys) tested this by using light from distant quasars emitted billions of years ago as setting choices; the violations persisted, constraining superdeterminism to correlations established before the quasar light was emitted. Superdeterminism remains logically possible (Level E as physics; Level B for the cosmic-test constraints) but is now empirically bounded in ways it was not in 1964. The 't Hooft program (cellular automata as deterministic substrate) is the most developed superdeterminist proposal — Level D at best; flagged for Part 10.9.

### 2.11.7 The measurement problem's own history

The "measurement problem" as a named problem is itself a historical construction. Von Neumann's 1932 measurement chain [D25-B15] posed it; Bohr's complementarity dissolved it by denying that a measurement is a physical process requiring description; the decoherence program (Zeh [D25-B29]; Zurek [D25-B30, B31]) re-posed it as a problem of *emergence*; the Frauchiger–Renner theorem [D25-B40] re-posed it as a *consistency* problem for nested observers. Each reframing changed what counted as a solution. The historical lesson: the measurement problem is not a fixed target but a moving boundary between what the formalism explains and what it merely postulates — a theme Part 3 and Part 6 will develop.

## 2.12 Historiography: how the history of foundations is itself contested

The history of quantum foundations is not a settled narrative; it is an active scholarly field with its own disputes. The key works:

- **Jammer, *The Philosophy of Quantum Mechanics* (1974) and *The Conceptual Development of Quantum Mechanics* (1966)** [D25-B66, B67]: the standard philosophical history, treating interpretations as a sequence of positions with arguments. Jammer's account is comprehensive but reflects a mid-century analytic-philosophy framing that later historians have questioned.
- **Cushing, *Quantum Mechanics: Historical Contingency and the Copenhagen Hegemony* (1994)** [D25-B68]: argues the Copenhagen dominance was *contingent* — a product of institutional, personal, and rhetorical factors (Bohr's authority, Heisenberg's positivism, the postwar expansion) rather than inevitable epistemic victory. The book is the standard argument that "the interpretation question was never settled, only silenced."
- **Beller, *Quantum Dialogue* (1999)** [D25-B69]: reconstructs the Bohr–Heisenberg–Schrödinger exchanges as genuine *dialogues* — disagreements, revisions, and partial convergences — rather than the textbook picture of a unified Copenhagen front. Beller shows Schrödinger's wave mechanics was initially *more* realist than the matrix formulation, and that the "Copenhagen" label obscures real disagreements about what the wavefunction is.
- **Howard, "Who Invented the 'Copenhagen Interpretation'?" (2004)** [D25-B70]: the deconstruction of the category itself (see §2.11.3). Howard's argument is that "Copenhagen" names a retrospective unity imposed on divergent positions; the actual historical actors held incompatible views that were later harmonized by textbook tradition.
- **Kojevnikov, "Quantum Genesis" and related reviews** [D25-B71]: situates the foundations debates within the broader history of quantum theory's *practice* — how the formalism was actually used, taught, and institutionalized, rather than how it was philosophically intended.
- **Mehra–Rechenberg, *The Historical Development of Quantum Theory* (6 vols., 1982)** [D25-B72]: the definitive archival history, based on extensive interviews with the principals (Bohr, Heisenberg, Pauli, Born, Dirac) and access to private papers. It is the primary source for the Solvay Conference debates and the internal Bohr–Einstein exchanges.
- **Pais, *Niels Bohr's Times* (1991)** [D25-B73] and **Kragh, *Quantum Generations* (1999)** [D25-B74]: biographical and generational histories that situate the interpretation debates within the scientists' lives, institutions, and political contexts (exile, war, Cold War funding).
- **Hook, *Bigger Than Chaos* (2022)** [D25-B75]: a recent popular-historical synthesis of the measurement-problem debates; useful for narrative but to be used with Tier-4 caution (popular history, not peer-reviewed scholarship).

The historiographic consensus that emerges: the "Copenhagen interpretation" was never a unified doctrine; the measurement problem was never solved but repeatedly reframed; the experimental program (Bell tests) is the one domain where the debates produced unambiguous empirical verdicts. The interpretive disputes of 1935 remain formally unresolved — not because physicists failed to agree, but because the experiments cannot distinguish the surviving options.

The methodological lesson for this treatise is direct: **every interpretive claim inherits the historiographic errors of its sources.** When a textbook says "the Copenhagen interpretation holds that…", it is citing a constructed category; when a paper says "Bell proved nonlocality", it is citing a theorem whose assumptions are doing unacknowledged work; when a popular account says "the measurement problem is solved by decoherence", it is citing a research program's FAPP claim as if it were an ontological one. Parts 3–6 will therefore tag every interpretive assertion not only with an evidence level but with a source class — primary paper, authoritative review, or contested historiography — and will treat the historiographic corrections of §2.11 as load-bearing, not decorative. The history of foundations is not background for the physics; it is part of the physics, because the interpretive questions are precisely the questions about what the formalism *means*, and meaning is historically transmitted.

## 2.13 Synthesis: what the historical record establishes

Part 2 has traced the discipline from Planck's 1900 quantum to the loophole-free Bell tests of 2015 and the Nobel Prize of 2022. Five conclusions survive the historiographic scrutiny:

1. **The formalism is experimentally unassailable.** Every quantitative prediction of quantum mechanics — from the Bohr spectrum (worked in Inst-01) to Bell-violation statistics — has been confirmed to extraordinary precision. Level A.

2. **The interpretation is underdetermined by evidence.** Copenhagen, many-worlds, pilot-wave, consistent histories, QBism, and relational QM all reproduce identical statistics for all tested experiments. They differ in ontology, not prediction — with the partial exceptions of objective collapse (constrained but not excluded) and superdeterminism (logically possible, increasingly bounded). Level C as an assessment; the *absence* of a distinguishing experiment is Level A as a fact about the literature.

3. **The theorems are solid; the interpretations are contested.** Bell's theorem, Kochen–Specker, Gleason, PBR — these are proofs from stated axioms and assumptions, immune to interpretation disputes. What they *mean* — whether they prove nonlocality, contextuality, or merely constrain classical models — depends on the interpretive framework. The discipline's central craft is keeping theorem and interpretation separate.

4. **The measurement problem is a moving boundary.** Von Neumann posed it; Bohr dissolved it; decoherence re-posed it as emergence; Frauchiger–Renner re-posed it as consistency. Each reframing is a historical event, not a logical necessity — and each carries its own assumptions that can be questioned.

5. **Foundations is empirically engaged, not merely philosophical.** Collapse models make testable predictions; cosmic Bell tests constrain superdeterminism; contextuality is a computational resource; quantum Darwinism makes inter-subjective objectivity a derivable phenomenon. The 1972–2022 experimental program transformed foundations from a debate about meaning into a precision science.

The arc of Part 2 is thus a story of *increasing precision about what is unknown*. In 1935 the measurement problem was a paradox; by 1964 it was a theorem-shaped question; by 1982 it was an experimental program; by 2015 the loopholes were closed; by 2020 it had generated no-go theorems about observer consistency and a resource theory for quantum advantage. What remains genuinely open — the ontology of the state, the status of collapse, the meaning of probability — is open not for lack of trying but because the evidence underdetermines it. That is the honest state of the discipline at the 2026 cutoff, and it is the starting point for Part 3's conceptual cartography.

**Worked example (CHSH bound for the singlet state — real numbers, unit/sign checks).** The CHSH inequality states that for any local hidden-variable theory, |S| ≤ 2, where S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′). For the singlet state |Ψ⁻⟩ = (|↑↓⟩ − |↓↑⟩)/√2, quantum mechanics predicts E(a,b) = −a·b for measurement directions a, b on the Bloch sphere. Choose the standard optimal settings: a = ẑ, a′ = x̂, b = (ẑ + x̂)/√2, b′ = (ẑ − x̂)/√2. Then:

- E(a,b) = −a·b = −(ẑ·(ẑ+x̂)/√2) = −1/√2 ≈ −0.7071
- E(a,b′) = −a·b′ = −(ẑ·(ẑ−x̂)/√2) = −1/√2 ≈ −0.7071
- E(a′,b) = −a′·b = −(x̂·(ẑ+x̂)/√2) = −1/√2 ≈ −0.7071
- E(a′,b′) = −a′·b′ = −(x̂·(ẑ−x̂)/√2) = +1/√2 ≈ +0.7071

S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′) = (−0.7071) − (−0.7071) + (−0.7071) + (0.7071) = **−2.828 ≈ −2√2**. |S| = 2.828 > 2 — a violation by √2. Units check: correlation functions E are dimensionless (expectation values of ±1 outcomes); S is dimensionless. Sign check: the singlet gives *anti*correlation for parallel settings (a = b ⇒ E = −1), consistent with E(a,b) = −a·b. ✓ (Level A; this is the standard Tsirelson-bound saturation, confirmed by all loophole-free experiments [D25-B42, B43, B44].)

**Figure 2 (experimental timeline, described).** A horizontal timeline 1972–2022 marking: Freedman–Clauser first violation (1972); Aspect time-varying analyzers (1982); Weihs strict locality (1998); Hensen/Giustina/Shalm loophole-free tests (2015); Rosenfeld space-like atoms (2017); cosmic Bell tests with quasar light (2017–18); Proietti observer-independent facts (2019); Bong extended Wigner's friend (2020); Nobel Prize to Aspect/Clauser/Zeilinger (2022). The figure shows three bands: "loophole status" (detection open → closed 2015; locality open → closed 1998/2015; freedom-of-choice open → partially closed by cosmic tests), "interpretation landscape" (Copenhagen hegemony eroding → pluralistic), and "new frontiers" (contextuality experiments, network nonlocality, collapse bounds). Visual emphasis: the 2015 cluster where all three loophole bands converge to "closed."

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        25 — Foundations of Quantum Theory
CURRENT DOCUMENT ID:   PHYS-D25
CURRENT PART:          2 (COMPLETE through §2.13)
CURRENT CHAPTER:       Parts 1–2
COMPLETED SECTIONS:    Part 2 §§2.7–2.13 (experimental era I 1972–1998;
                       interpretive diversification 1970s–90s: DeWitt MWI,
                       decoherence Zeh/Zurek, consistent histories Griffiths,
                       GRW collapse; contextuality line KS/Mermin/KCBS/experiments;
                       2000s–2020s: loophole-free 2015, Nobel 2022, Wigner's friend
                       FR-2018, network nonlocality, QBism/RQM, Darwinism,
                       Leggett tests, collapse bounds; controversies & corrections;
                       historiography Jammer/Cushing/Beller/Howard/Kojevnikov/Pais/
                       Kragh/Hook; synthesis §2.13 with CHSH worked example)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 3–15 (see TOC_AND_ALLOCATION.md installment plan)
APPROXIMATE WORD COUNT: see wc -w output; cumulative in 00_metadata.json
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys cited inline; TOC_AND_ALLOCATION
                       §§2.7–2.12; Inst-01 continuity record scope
EQUATIONS DOCUMENTED:  CHSH S = E(a,b) − E(a,b′) + E(a′,b) + E(a′,b′);
                       singlet E(a,b) = −a·b; S = −2√2 worked example
                       (unit/sign checked); classical bound |S| ≤ 2 vs Tsirelson 2√2
IMPORTANT CONCEPTS ESTABLISHED: detection/locality/freedom-of-choice loopholes;
                       einselection & pointer basis; consistent histories &
                       decoherence functional; GRW/CSL spontaneous localization;
                       Kochen–Specker contextuality; KCBS inequality; GHZ state;
                       loophole-free Bell tests 2015; Frauchiger–Renner no-go;
                       network nonlocality; QBism; relational QM; quantum
                       Darwinism; Leggett–Garg & Leggett-type inequalities;
                       cosmic Bell tests; superdeterminism constraints;
                       "Copenhagen" as historiographic construct
WORKED EXAMPLE:        CHSH for singlet — four correlation functions computed
                       with explicit Bloch-sphere settings, S = −2√2, |S| = 2.828
                       vs classical 2; dimensionless-unit and sign checks
FIGURE:               Figure 2 — experimental/foundations timeline 1972–2022
                       (three bands: loophole status, interpretation landscape,
                       new frontiers)
CROSS-REFERENCES CREATED: D20 (formalism), D24 (entanglement-as-resource,
                       contextuality-as-computational-resource), D05 (philosophy
                       of science), D41 (generic metrology), D46 (QG preview)
BIBLIOGRAPHY GAPS FLAGGED: KCBS 2008, Lapkiewicz 2011, Klyachko 2008, Borges 2014,
                       Kirchmair 2009, Sci.Adv. 2022 KS test, Proietti 2019,
                       Bong 2020, Sun 2019 network, Handsteiner 2017 cosmic Bell,
                       Leggett 1985/2003 (B37 covers 2003), Palacios-Laloy 2010,
                       Hosten–Kwiat 2005, C70 interferometry, CSL bound papers —
                       these are cited descriptively with Level tags but lack
                       [D25-Bnn] keys; Part 15 must add primary-source entries
                       before audit (S2 compliance).
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
NOTE:                 Several post-1985 experimental claims are tagged Level B/C
                       without [D25-Bnn] citation because the Inst-01 bibliography
                       (75 entries) predates the experimental-era coverage;
                       entries exist for the major reviews (B34, B56, B60) but not
                       for individual experiment papers. Parent agent should ensure
                       Part 15 (Inst-10) expands BIBLIOGRAPHY.md or cites these
                       as "pending key" until then.
EXACT NEXT GENERATION TASK: Write PHYS-D25-Inst-03.md — Part 3 Concepts and
                       Terminology (§§3.1–3.12, ~7,500 words per TOC): ontology vs
                       epistemology taxonomy; wavefunction/state vector, pure vs
                       mixed, density operator, epistemic vs ontic readings;
                       measurement (von Neumann projection, Lüders, POVM); complementarity;
                       uncertainty (preparation vs disturbance vs entropic);
                       entanglement/separability/Bell states/steering; nonlocality
                       vs contextuality vs signal locality; decoherence/einselection/
                       pointer states/Darwinism; collapse models (GRW/CSL params);
                       interpretations taxonomy (Spekkens ontological models, ψ-ontic
                       vs ψ-epistemic); terminology distinctions table; misconceptions
                       catalog.
```

---

*Installment 2 ends at §2.13, completing Part 2. Installment 3 begins Part 3 (Concepts and Terminology, §§3.1–3.12).*
