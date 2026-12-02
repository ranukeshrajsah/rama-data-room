---
title: "PHYSICS DOMAIN 38 — BIOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D38
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 38
domain_title: Biophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment target ~7,000–8,000"
actual_word_count: "see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)"
completion_status: "IN PROGRESS — Installment 6 of 9 (see continuity record)"
academic_level: "Postgraduate/research monograph; prerequisites stated where needed"
prerequisite_knowledge: "Parts 1–5 through Chapter 5.7 of this treatise (history, concepts,"
---
# PHYSICS DOMAIN 38 — BIOPHYSICS

```
DOCUMENT ID:            PHYS-D38
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          38
DOMAIN TITLE:           Biophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment target ~7,000–8,000
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 9 (see continuity record)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated where needed
PREREQUISITE KNOWLEDGE: Parts 1–5 through Chapter 5.7 of this treatise (history, concepts,
                        stochastic foundations, Part 4 mathematics, Parts 5.1–5.7
                        equation catalog); statistical mechanics (D07), continuum
                        elasticity (D09), and differential equations (D03)
PRIMARY SUBJECTS:       Molecular biophysics frameworks (energy landscape/funnel
                        theory, thermodynamic hypothesis vs kinetic control,
                        chaperone mechanisms, aggregation frameworks, Rouse/
                        reptation/tube polymer models, nucleic-acid structural
                        models); membrane and electrophysiology frameworks
                        (fluid-mosaic model, Helfrich elasticity and its
                        generalizations, Hodgkin–Huxley framework and Markov
                        descendants, cable theory and Rall dendritic models,
                        quantal release framework, PNP vs constant-field GHK
                        electrodiffusion)
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D09,
                        PHYS-D10, PHYS-D11, PHYS-D19, PHYS-D20, PHYS-D24, PHYS-D25,
                        PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Stochastic processes, master equations, polymer
                        statistics, differential geometry, elasticity theory,
                        Markov chains, continuum electrodiffusion; heavy derivations
                        cross-referenced to D03/D07/D09
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors cited historically
PRIMARY SOURCES:        Bryngelson–Onuchic–Socci–Wolynes 1995; Anfinsen 1958, 1961;
                        Levinthal 1969; Helfrich 1973; Evans & Rawicz 1977;
                        Hodgkin & Huxley 1952; Hodgkin & Rushton 1937; Neher &
                        Sakmann 1976; Gorter & Grendel 1925; Rouse 1953; de Gennes
                        1971; Flory 1971; Marko & Siggia 1995; del Castillo & Katz
                        1954; Fatt & Katz 1952; Bell 1978; Vologodskii 2006;
                        Bialek 2012; Phillips et al. 2012; Nelson 2020
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (D38-B01–B105, including Tier-5 gap-fill
                        additions B79–B105); Creighton; Fersht; Boal; Howard;
                        Alberts et al.; Hille; Jack–Noble–Tsien; Safran; de Gennes;
                        Berg; Morange; Holmes; CODATA
KNOWN LIMITATIONS:      Installments 7–9 pending; Part 6 Chapters 6.3–6.5 still
                        pending (next installment). Part 7 (phenomena) has ~59
                        leaf topics across two sub-installments (Inst-07/08 per
                        plan) — TOC installment numbering in plan/TOC_AND_ALLOCATION.md
                        §Installment plan is stale relative to actual coverage and
                        should be reconciled at next session. Residual Part-2
                        secondary attributions remain flagged for Part-15 tightening.
NEXT INSTALLMENT:       PHYS-D38-Inst-07.md (Part 6 Chapters 6.3–6.5)
```

**Citation convention.** In-text keys such as `[D38-B13]` refer to the numbered entries in `plan/BIBLIOGRAPHY.md`. Evidence levels follow `MASTER_DIRECTIVE.md` §7: A = established law/highly confirmed finding; B = strongly supported theory/model; C = well-supported model with known limitations or restricted domains; D = active framework/hypothesis with partial evidence; E = speculative proposal. Claim tags follow `STANDARDS_ADDENDUM.md` S2. The bibliography's Tier-5 additions (B79–B105) continue to supply primary sources; no new citations outside `plan/BIBLIOGRAPHY.md` are introduced in this installment.

**Installment coverage.** This installment opens **Part 6 — Theoretical Frameworks and Models** and completes Chapters 6.1 (Molecular frameworks, §§6.1.1–6.1.6) and 6.2 (Membrane and electrophysiology frameworks, §§6.2.1–6.2.6). Chapters 6.3–6.5 (cellular/tissue, neural/systems, evolutionary frameworks) are deferred to Installment 07. The pedagogical structure follows the Part 5 discipline: every framework is presented with its postulates, its mathematical form (recalled from Part 4/5 where already derived), its predictions, its experimental support, its limitations, and its scientific status. Two worked examples with real numbers and unit checks are included, plus figure descriptions.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

*Part 5 cataloged the equations of biophysics — the formal expressions that map state variables onto dynamics. Part 6 asks a different question: which *frameworks* — coherent sets of postulates, approximations, and interpretations — make those equations predictive for biological systems? A framework here means a model class (the funnel energy landscape; the fluid-mosaic membrane; the Hodgkin–Huxley gating formalism; the constant-field approximation), not merely an equation. The distinction matters because nearly every equation in Part 5 is correct mathematics wrapped in assumptions, and the biophysical literature's central controversies are usually about whether the assumptions hold. Chapters 6.1–6.2 treat the molecular and membrane/electrophysiology frameworks; Chapters 6.3–6.5 will treat the cellular, neural, and evolutionary frameworks.*

## 6.1 Molecular frameworks

Molecular biophysics is organized around a small number of organizing frameworks that convert the astronomical dimensionality of a biomolecule into a tractable — or at least compressible — description. The energy-landscape framework supplies the thermodynamic map; the polymer-physics frameworks supply the dynamics on that map; the chaperone and aggregation frameworks supply the biological machinery that exploits and defends the map; and the nucleic-acid frameworks extend the same ideas to the information-carrying polymers. What unifies them is the recurring move of *projection*: a high-dimensional molecular system is reduced to a small set of collective coordinates or order parameters on which a tractable free energy or dynamics can be defined — and the scientific content lies in identifying which projection preserves the physics that matters. Each framework is presented below with its assumptions, predictions, evidence, and limits.

### 6.1.1 Energy landscape theory: the funnel model

The **energy landscape** (or free-energy surface) $G(\boldsymbol{x})$ of a biomolecule is the free energy as a function of all conformational coordinates $\boldsymbol{x}$ — in principle $3N-6$ dimensions for $N$ atoms, in practice a few collective coordinates. The foundational result of landscape theory is that a protein's landscape is not a random rugged terrain but a **funnel**: free energy decreases monotonically (on average) as the molecule approaches the native state, because the native fold maximizes the number of favorable intramolecular contacts [D38-B13, D38-B41].

The funnel picture was formulated quantitatively by Bryngelson, Onuchic, Socci, and Wolynes (1995), building on earlier "new view" work and on the polymer glass-transition literature [D38-B13]. The canonical argument: the number of conformations at a given energy grows exponentially with the number of incorrect contacts, while the energy itself decreases with correct contacts; the entropic degeneracy of high-energy states therefore balances the energetic gradient, producing a funnel-shaped basin with the native state at the bottom. Folding is then a biased diffusion down this funnel, not a search through a flat plateau. This resolves Levinthal's paradox [D38-B12] without invoking teleology: the paradox assumed a uniform search space, whereas the funnel concentrates probability mass near the native basin.

**Postulates and mathematical form.** (i) Conformational space is projected onto a small number of order parameters — typically the fraction of native contacts $Q$ (or equivalently the energy $E$); the projection itself is an approximation whose validity is model-dependent [D38-B13, D38-B40]. (ii) The free energy $G(Q) = -k_{\rm B}T\ln P(Q)$ inherits the funnel shape. (iii) Folding kinetics are described by a master equation or Smoluchowski equation on this projected landscape, with a transition state near $Q^\dagger \approx 0.4$–$0.6$ for many two-state folders [D38-B13, D38-B41]. A useful quantitative framing: the projected free energy follows directly from the equilibrium distribution, $G(Q) = -k_{\rm B}T\ln P(Q)$ — the same relation used in Part 3 §3.1.2 and Part 5 §5.1.1 [D38-B41]. If the barrier is $G^\ddagger$, the folding rate is $k_f \approx k_0 e^{-G^\ddagger/k_{\rm B}T}$ with a microscopic attempt frequency $k_0$ of order $10^6$–$10^{12}$ s⁻¹; observed rates of $10^2$–$10^6$ s⁻¹ then imply barriers of only a few $k_{\rm B}T$ — the funnel makes folding a *weakly activated* process rather than an exponentially hopeless search [D38-B13, D38-B41]. **Predictions:** folding rates correlate with the barrier height on the projected landscape; mutational destabilization raises the barrier; downhill folding exists for small/fast folders where the barrier is comparable to $k_{\rm B}T$ [D38-B13]. **Evidence:** experimental folding rates span microseconds to seconds and are consistent with funnel-model barriers of a few $k_{\rm B}T$ for fast folders [D38-B53, D38-B13]. Single-molecule force spectroscopy directly observes the barrier-crossing coordinate [D38-B17, D38-B18]. **Limitations:** the funnel is a *typical-case* construct — real proteins have local minima (intermediates, misfolded traps) that the simple funnel suppresses; intrinsically disordered proteins lack a defined funnel bottom; and the choice of order parameter can create or destroy apparent barriers (Level B–C; see also Markov state models in §10.1.1) [D38-B13, D38-B41].

**Worked Example D38-WE-11 — Rouse relaxation time of a protein-like chain (framework calibration).** The Rouse model [D38-B91] gives the longest relaxation time of a freely jointed chain of $N$ monomers as $\tau_R = \zeta N^2 b^2 / (3\pi^2 k_{\rm B}T)$, where $\zeta$ is the monomer friction coefficient, $b$ the Kuhn/segment length, and $k_{\rm B}T$ thermal energy. Take a 500-residue unfolded polypeptide: $N=500$, $b\approx0.38$ nm (C$_\alpha$–C$_\alpha$ spacing), $\zeta = 6\pi\eta a$ with Stokes radius $a\approx0.5$ nm and $\eta\approx10^{-3}$ Pa·s (water, 310 K) giving $\zeta\approx9.4\times10^{-12}$ kg/s. Then $\tau_R = (9.4\times10^{-12})(500)^2(0.38\times10^{-9})^2 / (3\pi^2 \times 4.28\times10^{-21})$. Numerator: $9.4\times10^{-12}\times2.5\times10^5\times1.44\times10^{-19} = 3.39\times10^{-25}$ J·s. Denominator: $29.6\times4.28\times10^{-21}=1.27\times10^{-19}$ J. $\tau_R \approx 2.7\times10^{-6}$ s $\approx 2.7\ \mu$s. **Unit check:** $\zeta b^2$ has units (kg/s)(m²) = J·s; dividing by $k_{\rm B}T$ (J) gives seconds ✓. **Interpretation:** the *chain* relaxes on microsecond scales, yet typical two-state folding takes microseconds–milliseconds and larger proteins seconds — the gap is the funnel barrier and the fact that Rouse ignores excluded volume and hydrophobic collapse, which the reptation/tube models and landscape theory restore [D38-B91, D38-B92, D38-B93, D38-B41]. This example is Level C: the Rouse estimate is a rigorous bound for an ideal chain but a poor quantitative predictor of real folding, which is precisely why landscape theory — not Rouse dynamics alone — is the operative framework [D38-B91, D38-B13].

**Figure D38-6.1 — Energy landscape funnel and folding pathway.** A schematic free-energy surface $G(Q)$ plotted against the fraction of native contacts $Q$ (horizontal axis, 0→1). The surface descends as a broad funnel from high-energy unfolded conformations ($Q\approx0$, $G$ large positive, entropically degenerate) to the native minimum at $Q=1$. A small activation barrier $G^\ddagger$ of order a few $k_{\rm B}T$ is drawn near $Q^\dagger\approx0.5$, separating the unfolded basin from the native basin; the folding rate is $k_f \propto \exp(-G^\ddagger/k_{\rm B}T)$. Annotated side-panels show: (left) Levinthal's random-search estimate ($\tau\sim$ longer than the age of the universe for exhaustive search) versus the funnel's biased-diffusion estimate (microseconds–seconds); (right) a rugged local minimum (kinetic trap) illustrating where the simple funnel fails — e.g., misfolded oligomers and aggregation-prone intermediates treated in §6.1.4 [D38-B12, D38-B13, D38-B41].

### 6.1.2 Thermodynamic hypothesis versus kinetic control

Anfinsen's **thermodynamic hypothesis** states that the native structure of a protein is the global minimum of its Gibbs free energy under physiological conditions — folding is an equilibrium thermodynamic problem [D38-B8, D38-B9]. The experimental basis: ribonuclease A, fully denatured and stripped of disulfide bonds, refolds spontaneously to full activity when the denaturant is removed and the correct disulfide pairing is allowed [D38-B8]; insulin likewise refolds [D38-B9]. This established that sequence alone determines structure (Anfinsen's dogma, Nobel 1972) and that folding *can* be thermodynamically driven.

The contemporary refinement — and the framework's actual status — is that thermodynamic control and kinetic control are endpoints of a spectrum. For small single-domain proteins the funnel barrier is small enough that equilibrium is reached on experimental timescales, and the thermodynamic hypothesis holds to excellent approximation (Level A for the RNase-class experiments; Level B for generalization) [D38-B8, D38-B13]. For larger proteins, multidomain proteins, and proteins requiring proline isomerization or disulfide formation, folding is often **kinetically controlled**: the observed native state is reached via specific pathways, chaperones, or co-translational constraints, and alternative compact states can persist metastably [D38-B53, D38-B13]. Metastable native states are not violations of the thermodynamic hypothesis — they are local minima separated by barriers large compared to $k_{\rm B}T$ — but they mean the "native state" relevant to biology is frequently a kinetic, not equilibrium, outcome [D38-B13, D38-B45].

The framework's practical content: predict folding from sequence by computing or inferring $G(\boldsymbol{x})$; interpret mutations as perturbations of the funnel slope/barrier; and recognize that *function* often depends on dynamics (conformational selection, allostery) rather than the static minimum alone [D38-B41, D38-B87]. Level B overall; the pure thermodynamic hypothesis is Level A only in its restricted experimental domain [D38-B8, D38-B13]. The distinction matters practically: when a protein's native state is kinetic, mutations that destabilize the *pathway* (rather than the final minimum) can abolish folding without changing equilibrium stability — protein engineers therefore design for kinetic accessibility, not just thermodynamic stability [D38-B53, D38-B45]. The framework also explains why many proteins require "helpers" (chaperones, §6.1.3): the fold is thermodynamically specified but kinetically inaccessible within the cell's lifetime or in the crowded cytoplasm [D38-B45].

### 6.1.3 Chaperone mechanisms: passive cage versus active unfoldase

Molecular chaperones are the cell's folding-quality-control machinery, and biophysics has contributed two distinct mechanistic frameworks for them. **Passive cage models** (e.g., GroEL/GroES in the simplest reading, chaperonins generally, and small heat-shock proteins) propose that confinement in a cavity prevents aggregation and aggregation-prone intermediates by reducing the effective concentration of sticky surfaces and by excluding bulk solvent; folding then proceeds inside the cage under the same landscape rules as in vitro [D38-B41, D38-B45]. **Active unfoldase/ratchet models** propose that chaperones use ATP hydrolysis to do mechanical work — iteratively unfold misfolded substrates, translocate them through narrow pores, or rectify Brownian motion — thereby doing more than passive confinement: they can extract proteins from kinetic traps that would never resolve thermally [D38-B44, D38-B45].

The physical distinction is whether the chaperone changes the *landscape* (passive: removes aggregation channels, effectively renormalizing $G$) or injects energy to move the system *across* barriers (active: powered translocation, threading, or repeated unfolding cycles). Hsp70-type chaperones exemplify the latter in their holdase/unfoldase cycle; GroEL/GroES combines a cage with an ATP-driven allosteric cycle that is plausibly ratcheting [D38-B44, D38-B45]. **Evidence:** single-molecule experiments have directly observed chaperonin-mediated folding/unfolding cycles and measured forces consistent with active mechanisms [D38-B17, D38-B44]. **Limitations:** the boundary between "passive" and "active" is often blurred — even passive confinement biases kinetics — and many chaperone mechanisms remain Level C/D pending direct mechanistic measurements for specific systems [D38-B45]. The frameworks differ in their predictions: passive cages should slow aggregation without changing the equilibrium fold, whereas active unfoldases should rescue proteins that are kinetically trapped and should consume ATP stoichiometrically with rescue events — a prediction confirmed for Hsp70-family and GroEL/GroES systems [D38-B44, D38-B45]. Chaperones are treated further in §10.1 and Part 7 (aggregation frameworks, §6.1.4).

### 6.1.4 Aggregation frameworks: nucleation–polymerization, seeded growth, prion templating

The aggregation of proteins into amyloid fibrils, oligomers, and plaques is described by a family of related kinetic frameworks, all rooted in classical nucleation theory transplanted to protein assembly [D38-B13, D38-B41]. **Nucleation–polymerization (elongation) models** treat fibril formation as a two-step process: a slow, uphill nucleation step (formation of a critical nucleus of misfolded monomers) followed by fast, downhill elongation by monomer addition; the sigmoidal time course of amyloid formation (lag → exponential growth → plateau) is the signature [D38-B41, D38-B53]. The lag time scales inversely with nucleus formation rate and is highly sensitive to seeding — consistent with experiments showing that pre-formed fibril fragments collapse the lag phase [D38-B41].

**Seeded growth and templated conversion** generalize this: a pre-existing aggregate template catalyzes conversion of native monomers into the aggregate conformation, giving autocatalytic kinetics $dm/dt = k_+ m(A - m) - k_- m$-type descriptions where $m$ is monomer and $A$ aggregate mass [D38-B41]. In the simplest two-species (native $N$, aggregate $A$) mean-field description, $dA/dt = k_+ N A - k_- A$ with $N + n_{\rm agg}A \approx$ const., producing the characteristic exponential-then-plateau growth once past the nucleation barrier [D38-B41]. **Prion templating** is the extreme case: the templated conformation is itself infectious and self-propagating, and the prion hypothesis — supported for mammalian PrP and yeast prions — makes the aggregate a heritable conformational state [D38-B41]. **Liquid–liquid phase separation (LLPS)** provides a distinct, increasingly recognized framework: biomolecules (especially intrinsically disordered regions and RNA-binding proteins) demix into membrane-less condensates driven by multivalent weak interactions, described by polymer/field theories of coexistence rather than nucleation barriers [D38-B13, D38-B41]. LLPS differs from aggregation in that the condensed phase remains dynamic and reversible — droplets exchange components with the dilute phase on seconds timescales — and it may serve functional roles (concentrating reactants, organizing signaling) as well as pathological ones (solidifying into amyloid) [D38-B41, D38-B13]. **Evidence:** amyloid kinetics are well reproduced by nucleation–polymerization models with fitted microscopic rates; prion conversion is demonstrated in vitro and in vivo for defined systems; LLPS is observed directly in cells and reconstituted systems [D38-B41]. **Limitations:** oligomer toxicity, fibril polymorphism, and the relationship between in-vitro aggregation kinetics and in-vivo pathology are active problems; the relative contributions of nucleation versus templating versus LLPS in specific diseases remain Level C–D [D38-B41, D38-B13]. A subtlety worth flagging: the nucleation barrier is what makes aggregation slow enough to be biological at all — without it, every unfolded protein would instantly fibrillate — which is why cells invest in chaperones (§6.1.3) and why aggregation diseases often require a seeding event (infection, trauma, or somatic mutation) to initiate [D38-B41, D38-B45]. These frameworks set up Part 7's treatment of protein aggregation phenomena (§7.1.4).

**Figure D38-6.3 — Sigmoidal aggregation kinetics and the nucleation barrier.** A schematic time course of amyloid formation plotting aggregate mass fraction (or thioflavin-T fluorescence) versus time: a long flat lag phase (nucleation-limited), a steep exponential growth phase (elongation-limited), and a plateau as monomer is depleted. Inset shows the free-energy landscape $G(n)$ versus aggregate size $n$: a barrier at the critical nucleus size $n^*$ separates the monomer basin from the fibril basin; adding a seed shifts the curve so the system starts past the barrier, collapsing the lag phase — the physical basis of seeded aggregation and prion transmission [D38-B41].

### 6.1.5 Polymer physics models: Rouse, reptation, and the tube model

The dynamics of biopolymers (DNA, RNA, unfolded proteins, polysaccharides) are described by a hierarchy of polymer-physics frameworks of increasing sophistication [D38-B57, D38-B91, D38-B92, D38-B93]. The **Rouse model** [D38-B91] treats the chain as $N$ beads connected by entropic springs, each bead experiencing Stokes drag $\zeta$ and thermal noise; it predicts a spectrum of relaxation modes with the longest time $\tau_R \propto N^2$ and a diffusion coefficient $D \propto N^{-1}$ for the center of mass. It ignores excluded volume and hydrodynamic interactions — valid only for dilute, short, or theta-solvent chains [D38-B91, D38-B57]. The **reptation/tube model** of de Gennes [D38-B92] applies to *entangled* melts and concentrated solutions: the chain is confined by neighbors to a tube of diameter $a$ and must diffuse along its contour like a snake; this predicts $D \propto N^{-2}$ and longest relaxation time $\tau_{\rm rep} \propto N^3$ — dramatically slower than Rouse — with the tube constraints released by reptation or by constraint release [D38-B92, D38-B57]. Flory's self-avoiding-walk scaling [D38-B93] supplies the equilibrium statics ($R_g \propto N^{3/5}$ in good solvent) that the dynamics models must be consistent with.

**Biological relevance:** DNA and RNA are semiflexible (persistence length $\ell_p \approx 50$ nm for dsDNA, much shorter for ssDNA/RNA), so the worm-like-chain statics [D38-B56, D38-B90] modify the freely-jointed-chain Rouse picture; protein folding landscapes supply the energetics the polymer models lack; and the *in vivo* cytoplasm is a crowded, active medium where standard dilute-solution exponents require correction [D38-B41, D38-B57]. **Worked example WE-11 (§6.1.1)** used the Rouse formula directly; a reptation estimate for the same chain in a melt would replace $\tau_R \propto N^2$ by $\tau_{\rm rep} \propto N^3$ times a microscopic entanglement time, illustrating how confinement changes timescales by orders of magnitude [D38-B92]. **Evidence:** Rouse dynamics are verified for unentangled synthetic polymers; reptation scaling ($D\propto N^{-2}$, $\tau\propto N^3$) is confirmed for entangled polymer melts; biological polymers sit between these limits, requiring worm-like-chain and active-matter corrections [D38-B91, D38-B92, D38-B93]. Level B for synthetic systems, Level C for direct application to cellular biopolymers [D38-B57, D38-B41].

### 6.1.6 Nucleic acid structural models: worm-like chain, supercoiling elasticity, chromatin fiber models

DNA and RNA are modeled as **worm-like chains (WLC)** — semiflexible polymers with bending energy $E = (\kappa_b/2)\int (d\mathbf{t}/ds)^2 ds$ where $\mathbf{t}$ is the tangent vector and the persistence length $\ell_p = \kappa_b/(k_{\rm B}T)$ sets the decay of tangent correlations $\langle \mathbf{t}(s)\cdot\mathbf{t}(0)\rangle = e^{-s/\ell_p}$ [D38-B56, D38-B90]. For dsDNA $\ell_p \approx 50$ nm ($\approx 150$ bp), making it a stiff rod at cellular scales; ssDNA and RNA have $\ell_p$ of order 1–4 nm and are much more flexible [D38-B56]. The WLC force law — interpolated by the Marko–Siggia formula $F \approx (k_{\rm B}T/\ell_p)[1/(4(1-x/L)^2) - 1/4 + x/L]$ where $x$ is extension and $L$ contour length — quantitatively describes single-molecule stretching data [D38-B90, D38-B17, D38-B18].

**Supercoiling and twist elasticity** extend the model: DNA resists twisting with a twist persistence length comparable to $\ell_p$, and torsional stress partitions between twist and writhe (supercoiling), producing plectonemes — interwound structures observed directly in single-molecule experiments [D38-B56, D38-B18]. The twist–stretch coupling makes DNA a mechanochemical transducer relevant to polymerases, topoisomerases, and nucleosome assembly [D38-B56].

**Chromatin fiber models** describe how DNA is packaged: the nucleosome (DNA wrapped ~1.7 turns around a histone octamer, ~147 bp per nucleosome) as a spool; the "beads-on-a-string" 10-nm fiber; and the debated **30-nm fiber** — compaction into a solenoid or zigzag structure that recent in-vivo evidence suggests may be less universal than once assumed, with interdigitated nucleosome arrays and liquid-like chromatin more prevalent in vivo [D38-B45, D38-B56]. **Loop extrusion** by cohesin/condensin complexes is an active-matter-flavored framework in which ATP-driven motor proteins extrude DNA loops until they encounter boundary elements (CTCF/cohesin), progressively organizing the genome into topologically associating domains — increasingly supported by single-molecule biophysics and genomics evidence [D38-B45, D38-B101]. **Evidence:** WLC mechanics are Level A (single-molecule verified); supercoiling elasticity Level B; 30-nm fiber universality Level C–D (contested); loop extrusion Level B–C (strong genomic and mechanistic support, details emerging) [D38-B56, D38-B18, D38-B45, D38-B101]. A further subtlety is that DNA in vivo is never a bare WLC: it is decorated with nucleosomes, bound by architectural proteins, and confined in a crowded nucleus, so effective persistence lengths measured *in vivo* can differ from the bare-molecule value — single-molecule *in vivo* measurements are an active frontier [D38-B45, D38-B56]. RNA adds its own complications: secondary structure (hairpins, pseudoknots) creates local stiffness heterogeneity that the uniform-$\ell_p$ WLC does not capture, and RNA folding landscapes are typically far rougher than protein funnels, making RNA an important test case for landscape theory's limits [D38-B56, D38-B13]. These models connect directly to Part 7's treatment of DNA mechanics, chromatin, and RNA folding (§7.1.6–7.1.9).

## 6.2 Membrane and electrophysiology frameworks

The second half of Part 6 treats the frameworks that organize membrane physics and cellular electrophysiology. These frameworks share a common structure: a geometric/continuum substrate (the fluid mosaic membrane; the cable), a constitutive law (Helfrich elasticity; ionic channel kinetics), and a reduced dynamical description (GHK/P NP transport; Hodgkin–Huxley gating; Rall dendritic trees). Each framework's status — what it predicts, what experiments support it, and where it fails — is given below.

### 6.2.1 The fluid-mosaic model and its physical basis

The **fluid-mosaic model** of Singer and Nicolson (1972) describes the biological membrane as a two-dimensional fluid lipid bilayer in which proteins are laterally mobile — "mosaic" because proteins are dispersed heterogeneously, "fluid" because the lipid matrix (above the gel–fluid transition) permits lateral diffusion [D38-B39, D38-B45]. Its physical basis is the bilayer's liquid-crystalline state: lipids have a polar headgroup and hydrophobic tails that self-assemble into a ~4 nm-thick sheet with hydrophobic interior, and above the main transition temperature $T_m$ the chains are disordered enough for rapid lateral diffusion ($D \sim 1$–$10\ \mu$m²/s for lipids) while remaining a closed barrier [D38-B39, D38-B41]. Proteins insert as transmembrane $\alpha$-helices or $\beta$-barrels and diffuse laterally unless anchored [D38-B45].

The framework's physical content: membrane components are *two-dimensional* thermodynamic objects — the relevant ensemble is a fluctuating surface, not a bulk solid — which is why Helfrich elasticity (§6.2.2) and 2D phase behavior (rafts, curvature-mediated sorting) apply [D38-B14, D38-B58]. The model also predicts the **asymmetry problem**: because the two leaflets can have different compositions, spontaneous curvature $c_0$ arises naturally, and leaflet area differences drive shape changes — a mechanism cells exploit for membrane budding, tubulation, and organelle shaping [D38-B58, D38-B45]. **Evidence:** fluorescence recovery after photobleaching (FRAP) directly measures lipid and protein diffusion consistent with fluidity; single-particle tracking shows anomalous but nonzero mobility; the gel–fluid transition is directly observed in model membranes [D38-B41, D38-B45]. **Limitations:** "fluid mosaic" is a mean-field caricature — real membranes are crowded, compartmentalized by the cytoskeleton (hop-diffusion, corrals), phase-separated into raft-like domains, and asymmetric between leaflets; the simple model must be augmented by the generalizations in §6.2.2 [D38-B41, D38-B45]. Level B as a working framework; Level A for its core claim (bilayer is a fluid barrier) [D38-B39, D38-B14]. The raft hypothesis — that cholesterol- and sphingolipid-rich liquid-ordered domains concentrate signaling proteins — is a Level C extension: such domains are well characterized in model membranes and observed in cellular contexts, but their size, lifetime, and physiological necessity in vivo remain debated [D38-B41, D38-B45].

### 6.2.2 Helfrich elastic theory and its generalizations

The Helfrich Hamiltonian [D38-B14], introduced in Part 5 §5.2.1 as $H = (\kappa/2)\int(2H-c_0)^2 dA + \sigma\int dA + \Delta p\int dV$, is the constitutive law of the fluid-mosaic membrane: it assigns an elastic energy to curvature, treating the bilayer as a fluid surface with bending rigidity $\kappa$, spontaneous curvature $c_0$, tension $\sigma$, and pressure difference $\Delta p$ [D38-B14, D38-B58]. Its physical basis is that bending a bilayer costs energy because the two leaflets must stretch/compress asymmetrically and because the hydrocarbon chains lose conformational freedom; $\kappa \approx 10$–$25\ k_{\rm B}T$ ($\approx 4$–$10\times10^{-20}$ J) for typical lipid bilayers, measured by micropipette aspiration and tether pulling [D38-B15, D38-B58].

**Generalizations** refine the bare Helfrich form for real membranes. **Area-difference elasticity (ADE)** adds a term penalizing the difference between actual and relaxed leaflet areas, coupling bending to leaflet stretching — important for vesicle shape and for understanding how lipid asymmetry drives curvature [D38-B58]. **Monolayer-couple / bilayer-couple models** treat each leaflet as an independent elastic sheet with its own spontaneous curvature, providing a microscopic basis for $c_0$ and for curvature generation by asymmetric lipid insertion (e.g., BAR domains, amphipathic helices) [D38-B58, D38-B45]. **Heterogeneous $\kappa$ and protein-induced curvature** extend the theory to spatially varying rigidity and to curvature-generating proteins that effectively write a position-dependent $c_0(\mathbf{x})$ [D38-B14, D38-B45].

**Evidence:** Helfrich theory quantitatively describes vesicle shapes, tether forces, membrane fluctuations (flicker spectroscopy), and the mechanics of membrane tubes; the bending modulus is directly measured [D38-B15, D38-B58]. **Limitations:** the theory assumes a homogeneous fluid continuum — it fails for highly curved regions approaching molecular dimensions, for gel-phase membranes, and where specific lipid–protein interactions dominate; the Gaussian rigidity term, though a topological constant for closed surfaces, matters for topology changes (pore formation, scission) [D38-B14, D38-B58]. A further generalization worth noting is the **shape equation** obtained by minimizing $H$ over surface deformations: it predicts equilibrium vesicle shapes (spheres, prolate/oblate ellipsoids, stomatocytes) as functions of reduced volume and spontaneous curvature — and these shapes are indeed observed and used to infer $\kappa$ and $c_0$ experimentally [D38-B14, D38-B58]. Level B for the continuum regime; Level C near molecular scales [D38-B14, D38-B15].

**Worked Example D38-WE-12 — Membrane tether force from Helfrich theory.** A membrane tether pulled from a vesicle is a cylindrical tube of radius $r$ and length $L$. Its elastic energy per unit length is $e(r) = \kappa\pi/r + 2\pi\sigma r$ (bending term $\kappa\pi/r$ from $H=1/2r$, plus tension $2\pi\sigma r$ from the tube's surface area per length $2\pi r$) [D38-B14, D38-B58]. Minimizing over $r$: $de/dr = -\kappa\pi/r^2 + 2\pi\sigma = 0 \Rightarrow r^* = \sqrt{\kappa/(2\sigma)}$, and the pulling force is the minimized energy per length $f = e(r^*) = 2\pi\kappa/r^*$ [D38-B14, D38-B58]. Take $\kappa = 20\ k_{\rm B}T = 20\times4.28\times10^{-21} = 8.6\times10^{-20}$ J (310 K) and membrane tension $\sigma = 5\times10^{-5}$ N/m. Then $r^* = \sqrt{8.6\times10^{-20}/(2\times5\times10^{-5})} = \sqrt{8.6\times10^{-16}} = 2.9\times10^{-8}$ m $= 29$ nm, and $f = 2\pi(8.6\times10^{-20})/(2.9\times10^{-8}) = 1.86\times10^{-11}$ N $\approx 19$ pN. **Unit check:** $\kappa$ in J, $\sigma$ in N/m = J/m², so $r^* = \sqrt{J/(J/m^2)} = \sqrt{m^2} = m$ ✓; $f = \kappa/r^*$ has units J/m = N ✓. **Interpretation:** the predicted ~19 pN force and ~29 nm radius are in the range measured by optical-tweezer tether pulling (typically ~5–20 pN for cellular membranes, with radius inferred ~10–40 nm depending on tension) [D38-B15, D38-B17]. The framework's power is that $f$ depends only on $\kappa$ and $\sigma$ — it converts a single force measurement into a bending-modulus measurement, which is exactly how $\kappa$ values in the literature are obtained [D38-B15]. Level B — validated quantitatively for model membranes and many cell types; deviations occur when protein crowding or cytoskeletal attachment modifies the effective tension [D38-B58].

### 6.2.3 Hodgkin–Huxley framework and its descendants

The Hodgkin–Huxley (HH) framework [D38-B5] is the quantitative theory of excitability: membrane voltage $V$ obeys $C_m\,dV/dt = -I_{\rm ion}(V,\{y_i\}) + I_{\rm ext}$, where the ionic current is a sum of voltage-dependent conductances $g_i(V,t) = \bar g_i \prod_k y_{ik}^{p_{ik}}$ and each gating variable $y_{ik}$ relaxes as $dy/dt = \alpha_y(V)(1-y) - \beta_y(V)y$ [D38-B5]. Its physical content is that excitability is a *dynamical* property: the voltage-dependent rates $\alpha(V),\beta(V)$ create a nonlinear feedback (Na⁺ activation regenerates depolarization; K⁺ activation and Na⁺ inactivation terminate it) that produces the all-or-none action potential as a stable limit cycle or excitable trajectory in phase space [D38-B5, D38-B6]. The framework reduced the squid axon to four ODEs that quantitatively reproduce voltage-clamp and propagation data — a Level A theory for the squid giant axon, Level B as a general framework [D38-B5].

**Descendants** generalize HH in three directions. **Markov-state channel models** replace the phenomenological powers $m^3h$, $n^4$ with explicit multi-state kinetics fitted to single-channel recordings — the modern microscopic basis for HH-type behavior [D38-B6, D38-B47]. In a Markov description a channel occupies discrete states $S_i$ with transition rates $k_{ij}(V)$; the macroscopic conductance is $g(V,t) = \gamma \sum_i p_i(t)$ where $p_i$ are state probabilities obeying the master equation $\dot p_i = \sum_j (k_{ji}p_j - k_{ij}p_i)$ — the same master-equation formalism used throughout Part 4 §4.1 [D38-B6, D38-B47]. **Reduced models** (FitzHugh–Nagumo and variants) collapse HH to two variables, exposing the excitable/oscillatory phase structure used for analysis of excitability classes [D38-B5]. **Multi-compartment and network extensions** embed HH kinetics in dendritic trees (§6.2.4) and in populations (Wilson–Cowan, neural fields — Part 5 §5.5, Part 6 Ch. 6.4) [D38-B31, D38-B5]. **Evidence:** HH is among the most quantitatively validated models in biology; Markov models reproduce single-channel statistics that HH averages over [D38-B5, D38-B6]. **Limitations:** HH kinetics are fitted to squid axon at 6.3 °C; other neurons have different channel complements and rates; the framework treats channels as independent two-state-like elements and ignores cooperativity, lipid regulation, and metabolic modulation; it is a voltage-clamp theory that must be extended for calcium dynamics and second messengers [D38-B47, D38-B5]. A deeper limitation is conceptual: HH describes *what* the membrane does phenomenologically but not *why* the channel proteins have those kinetics — the link to structure (the S4 voltage sensor, the selectivity filter) requires the structural and Markov-state programs of modern channel biophysics [D38-B47, D38-B6]. Level A for squid axon, Level B–C elsewhere [D38-B5, D38-B6].

### 6.2.4 Cable theory and Rall's dendritic models

The **cable equation** of Hodgkin & Rushton [D38-B4] — $\lambda^2 \partial^2 V/\partial x^2 = \tau \partial V/\partial t + V - V_{\rm rest}$ with space constant $\lambda = \sqrt{R_m d/4R_i}$ and time constant $\tau = R_m C_m$ — describes how voltage spreads along a uniform cable-like neurite [D38-B4]. Its physical content: axial intracellular current charges the membrane capacitance through ionic leak, producing exponential spatial decay ($e^{-x/\lambda}$) and temporal charging ($e^{-t/\tau}$) of subthreshold signals [D38-B4, D38-B48]. Worked Example WE-10 (Part 5 §5.3.1) computed $\lambda \approx 4.2$ mm and $\tau \approx 1$ ms for the squid giant axon [D38-B4].

**Rall's dendritic models** extend cable theory to the branching geometry of real dendrites. Rall showed that a dendritic tree with appropriate branch diameter ratios ($d_{\rm parent}^{3/2} = \sum d_{\rm daughter}^{3/2}$, the "2/3 rule" related to Murray's law [D38-B30]) can be collapsed to an equivalent cylinder, making analytical solutions possible; more generally, compartmental models discretize the dendrite into isopotential segments connected by axial conductances and solve the resulting ODE system numerically [D38-B48, D38-B49]. The framework's significance: dendrites are not passive cables but *computational elements* — the spatial distribution of synaptic inputs, the filtering by $\lambda$ and $\tau$, and active dendritic conductances (back-propagating action potentials, dendritic spikes) determine whether and how inputs summate to trigger axonal output [D38-B48, D38-B49]. Compartmental modeling makes this concrete: a dendrite is discretized into isopotential compartments connected by axial conductances, each obeying its own cable-like equation with synaptic and active currents injected at specific locations — the resulting ODE system (typically tens to thousands of compartments) is solved numerically and has become the standard tool of computational neurophysiology (methods surveyed in D42) [D38-B48, D38-B49]. The Rall equivalent-cylinder remains valuable analytically because it reduces the branching problem to a single cable when the diameter branching rule holds; deviations from the 2/3 rule produce measurable attenuation asymmetries that compartmental models capture [D38-B48, D38-B30]. **Evidence:** cable theory is Level A for passive spread; Rall's equivalent-cylinder is a useful approximation Level B; full compartmental models are Level B–C depending on parameterization [D38-B4, D38-B48]. **Limitations:** real dendrites are nonuniform, spiny, and actively conduct — the passive cable is a first approximation that must be augmented by active conductance models (§6.2.3) and by the spine-level compartmentalization that dominates synaptic input resistance [D38-B48, D38-B49].

**Figure D38-6.2 — Rall dendritic cable geometry and equivalent cylinder.** A schematic of a bifurcating dendritic tree (left) showing parent and daughter segments with diameters obeying the 2/3-power branching rule, annotated with axial resistance $r_a$, membrane resistance $r_m$, and capacitance $c_m$ per unit length. Arrows indicate electrotonic spread decaying as $e^{-x/\lambda}$ from a synaptic input site. An inset (right) shows Rall's equivalent cylinder: the branched tree collapsed to a single uniform cable of adjusted diameter and length that preserves the input resistance and voltage attenuation, used for analytical solutions of dendritic integration [D38-B4, D38-B30, D38-B48].

### 6.2.5 Quantal release framework: vesicle pools, SNARE zippering, plasticity

Synaptic transmission is described by the **quantal release framework**, established by Fatt & Katz (1952) and del Castillo & Katz (1954) [D38-B95, D38-B96]: the postsynaptic response is composed of discrete packets (quanta), each corresponding to the fusion of a single synaptic vesicle releasing a fixed number of transmitter molecules [D38-B95, D38-B96, D38-B66]. The framework's statistical content: miniature end-plate potentials (mEPSPs) occur spontaneously at rate $\lambda$; evoked release recruits $n$ release-ready vesicles each with probability $p$ of fusion, giving mean quantal content $\bar m = np$ and variance related to $p(1-p)$ — the basis of quantal analysis of synaptic strength and plasticity [D38-B95, D38-B96].

**Quantal statistics** give the framework its quantitative content. If $n$ vesicles are release-ready and each fuses independently with probability $p$, the number of quanta $k$ released is binomially distributed with mean $\bar m = np$ and variance $\sigma_m^2 = np(1-p)$; the coefficient of variation $\sigma_m/\bar m = \sqrt{(1-p)/(np)}$ predicts that evoked EPSP amplitude fluctuations shrink as $n$ grows — a relation verified at the neuromuscular junction where $n$ can reach hundreds and fluctuations are correspondingly small [D38-B95, D38-B96]. Spontaneous mEPSPs provide the single-quantum calibration: their amplitude distribution (typically tens of microvolts at the endplate) sets the unitary quantal size $q$, and $\bar m = {\rm EPSP\ amplitude}/q$ gives the mean quantal content [D38-B95, D38-B96].

**Modern extensions** connect quantal statistics to molecular mechanism. Vesicles cycle through pools — readily releasable pool (RRP), recycling pool, reserve pool — with docking, priming (SNARE complex assembly), and fusion as distinct kinetic steps; the RRP size and release probability $p$ are the biophysical substrates of short-term plasticity (facilitation, depression, augmentation) [D38-B95, D38-B96, D38-B45]. **SNARE zippering** provides the physical mechanism of fusion: synaptobrevin (v-SNARE) on the vesicle and syntaxin/SNAP-25 (t-SNAREs) on the plasma membrane zip together from N- to C-terminus, pulling the membranes into close apposition and driving hemifusion then full fusion — a mechanochemical process powered by the zippering free energy and regulated by synaptotagmin Ca²⁺ sensing [D38-B45, D38-B66]. **Evidence:** quantal analysis is Level A for vertebrate neuromuscular junctions and central synapses; single-vesicle imaging and electrophysiology support the pool/RRP framework; SNARE mechanism is Level B with structural and reconstitution evidence [D38-B95, D38-B96, D38-B45]. **Limitations:** quantal parameters vary across synapse types; the molecular details of priming and the energy source for fusion pore expansion remain active questions; the framework must be extended for non-vesicular (e.g., transporter-mediated) and electrical synapses [D38-B45, D38-B48]. Short-term plasticity itself is a phenomenological layer on top of the quantal framework: facilitation, depression, and augmentation are captured by models with activity-dependent $n$, $p$, or quantal size, but the mapping from those parameters to specific molecular mechanisms (residual Ca²⁺, vesicle pool depletion, receptor desensitization) is an active research area [D38-B48, D38-B49].

### 6.2.6 Electrodiffusion: Poisson–Nernst–Planck versus constant-field (GHK) approximations

The final framework of Part 6 concerns how ions move across membranes and through channels — the bridge between the equilibrium thermodynamics of §5.2 and the dynamical electrophysiology of §6.2.3–6.2.5. Two levels of description exist. The **Poisson–Nernst–Planck (PNP) equations** [D38-B41, D38-B47] are the full continuum theory: ion fluxes obey the Nernst–Planck equation $\mathbf{J}_i = -D_i(\nabla c_i + z_i e c_i \nabla\psi/k_{\rm B}T)$ coupled self-consistently to Poisson's equation for the potential $\psi$ — a nonlinear PDE system that resolves concentration and potential profiles in space and time [D38-B41]. It is the most complete mean-field electrodiffusion theory available.

The **constant-field (Goldman–Hodgkin–Katz) approximation** is the reduced steady-state theory: assuming the electric field is uniform across the membrane (constant $\partial\psi/\partial x$) and integrating the 1D Nernst–Planck equation gives the GHK current/voltage equations of Part 5 §5.2.3 — algebraic relations between fluxes, concentrations, and voltage that require no spatial resolution [D38-B5, D38-B47]. The approximation is exact for a uniform field and independent ions; it fails when concentration polarization, selectivity filters, or time-dependent gating matter — precisely the regimes where PNP or stochastic single-channel models are needed [D38-B47]. A practical hierarchy is therefore: GHK for whole-cell steady-state I–V curves; PNP for resolving concentration/potential profiles across a channel or membrane; and stochastic Markov or Brownian-dynamics descriptions when molecular discreteness matters [D38-B47].

**Evidence:** GHK is Level A as an approximation validated against voltage-clamp data for many cell types; PNP is Level B as the standard continuum tool for channel permeation, but Level C for narrow-selectivity channels where discrete molecular effects (dehydration, knock-on, specific binding) dominate and continuum mean-field breaks down [D38-B47]. **Limitations:** PNP neglects ion–ion correlations and molecular discreteness; GHK assumes constant field and steady state; both treat the membrane as a uniform dielectric slab — real channels have heterogeneous, protein-lined pores requiring PNP-plus or molecular-dynamics/BD approaches (§4.5, D42) [D38-B47, D38-B41]. The choice between them is a modeling decision: GHK for whole-cell steady-state I–V, PNP for resolving permeation profiles, stochastic models for single-channel kinetics [D38-B47].

### Framework status summary for Chapters 6.1–6.2

The twelve frameworks treated above share a common epistemic structure worth summarizing explicitly, since Part 6's purpose is to distinguish established theory from working approximation from active hypothesis.

| Framework | Core postulate | Primary evidence | Dominant limitation | Status |
|---|---|---|---|---|
| Energy landscape funnel (§6.1.1) | $G(Q)$ decreases toward native state | Folding rates, single-molecule pulling | Order-parameter projection; IDPs lack funnels | B (C near traps) |
| Thermodynamic hypothesis (§6.1.2) | Native = global $G$ minimum | Anfinsen renaturation [D38-B8] | Kinetic/metastable states common | A (restricted domain) |
| Chaperone cage/unfoldase (§6.1.3) | Confinement or ATP-driven rescue | Single-molecule chaperonin assays | Passive/active boundary blurred | B–C |
| Aggregation kinetics (§6.1.4) | Nucleation barrier + elongation | Sigmoidal amyloid kinetics | In-vivo relevance uncertain | B (pathology C–D) |
| Rouse/reptation/tube (§6.1.5) | Bead-spring / confined chain | Synthetic polymer scaling | Crowding, semiflexibility | B (synthetic), C (cellular) |
| WLC/supercoiling/chromatin (§6.1.6) | $\ell_p$-controlled polymer elasticity | Single-DNA stretching [D38-B18] | 30-nm fiber universality | A (WLC), C–D (chromatin) |
| Fluid mosaic (§6.2.1) | 2D fluid bilayer + mobile proteins | FRAP, diffusion measurements | Crowding, corrals, rafts | A (core), C (rafts) |
| Helfrich elasticity (§6.2.2) | Curvature energy $\propto \kappa(2H)^2$ | Vesicle shapes, tether forces | Molecular-scale breakdown | B |
| Hodgkin–Huxley (§6.2.3) | Voltage-gated conductance ODEs | Squid axon voltage clamp [D38-B5] | Species/channel generality | A (squid), B–C (general) |
| Cable/Rall dendrites (§6.2.4) | 1D diffusion with leak; equivalent cylinder | Space/time constant measurements | Active dendrites, nonuniformity | A (passive), B–C (full) |
| Quantal release (§6.2.5) | Discrete vesicle fusion packets | mEPSP statistics [D38-B95] | Molecular priming details | A (statistics), B (mechanism) |
| PNP vs GHK (§6.2.6) | Continuum vs constant-field electrodiffusion | Voltage-clamp I–V fits | Molecular discreteness in narrow pores | A (GHK approx.), B–C (PNP) |

This table makes the installment's central methodological point explicit: *a biophysical framework is only as good as the assumptions it carries*, and nearly every framework above is exact within a stated domain and approximate outside it. The treatise's Part 7 will test these frameworks against the actual phenomena they are meant to explain.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        38 — Biophysics
CURRENT DOCUMENT ID:   PHYS-D38
CURRENT PART:          6 IN PROGRESS — Chapters 6.1–6.2 COMPLETE (§§6.1.1–6.2.6);
                       Chapters 6.3–6.5 pending
CURRENT CHAPTER:       Part 6 Chapter 6.2 complete; Chapter 6.3 next
COMPLETED SECTIONS:    Part 1 §§1.1–1.3 (Inst-01); Part 2 §§2.1–2.6 (Inst-01/02);
                       Part 3 §§3.1.1–3.3.7 (Inst-03); Part 4 §§4.1.1–4.5.4
                       (Inst-03/04); Part 5 §§5.1.1–5.7.3 (Inst-04/05); Part 6
                       §§6.1.1–6.1.6 and §§6.2.1–6.2.6 (Inst-06)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see plan/TOC_AND_ALLOCATION.md)
                       Part 6: Chapters 6.3–6.5 (cellular/tissue frameworks;
                       neural/systems frameworks; evolutionary frameworks)
                       Part 7: Chapters 7.1–7.6 (phenomena/mechanisms, ~59 leaves,
                       two installments Inst-07/08 per plan)
                       Parts 8–15: experiments, applications, advanced topics,
                       comparative analysis, open problems, reference archive,
                       synthesis, bibliography
APPROXIMATE WORD COUNT: ~7,000–8,000 words this installment (exact `wc -w` in metadata)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (B01–B105 including Tier-5 gap-fill);
                       Bryngelson–Onuchic–Socci–Wolynes 1995; Anfinsen 1958, 1961;
                       Levinthal 1969; Helfrich 1973; Evans & Rawicz 1977;
                       Hodgkin & Huxley 1952; Hodgkin & Rushton 1937; Neher &
                       Sakmann 1976; Gorter & Grendel 1925; Rouse 1953; de Gennes
                       1971; Flory 1971; Marko & Siggia 1995; del Castillo & Katz
                       1954; Fatt & Katz 1952; Bell 1978; Vologodskii 2006;
                       Bialek 2012; Phillips et al. 2012; Nelson 2020; Alberts et al.;
                       Hille; Jack–Noble–Tsien; Safran; Boal; Howard; Creighton;
                       Fersht; de Gennes; CODATA
IMPORTANT CONCEPTS ESTABLISHED: energy landscape funnel model (Bryngelson–
                       Onuchic–Socci–Wolynes) resolving Levinthal's paradox;
                       thermodynamic vs kinetic control spectrum; chaperone
                       passive-cage vs active-unfoldase dichotomy; aggregation
                       frameworks (nucleation–polymerization, seeded growth,
                       prion templating, LLPS); Rouse/reptation/tube polymer
                       dynamics hierarchy; worm-like-chain DNA mechanics with
                       persistence length ~50 nm; supercoiling and plectonemes;
                       chromatin fiber models and loop extrusion; fluid-mosaic
                       membrane as 2D fluid; Helfrich elasticity with ADE and
                       monolayer-couple generalizations; membrane tether force
                       f = 2πκ/r* (worked example WE-12, ~19 pN); HH framework
                       and Markov-state descendants; Rall equivalent-cylinder
                       dendritic models; quantal release with vesicle pools and
                       SNARE zippering; PNP vs constant-field GHK electrodiffusion
                       hierarchy (worked example WE-11 Rouse time ~2.7 µs)
CROSS-REFERENCES CREATED: PHYS-D03 (differential geometry), PHYS-D04
                       (dimensional analysis), PHYS-D06 (thermodynamics),
                       PHYS-D07 (statistical mechanics, master equations),
                       PHYS-D08 (fluid/low-Reynolds), PHYS-D09 (elasticity),
                       PHYS-D11 (electrodiffusion), PHYS-D19 (molecular physics),
                       PHYS-D20 (quantum), PHYS-D24 (neuromorphic), PHYS-D25
                       (quantum foundations), PHYS-D39 (chemical physics),
                       PHYS-D40 (medical physics), PHYS-D41/D42/D44
                       (experiment/computation), PHYS-D49 (nonlinear dynamics),
                       PHYS-D50 (active matter, complex systems)
UNRESOLVED RESEARCH QUESTIONS: funnel-model validity for IDPs and multi-domain
                       proteins; chaperone passive-vs-active boundary;
                       aggregation kinetics vs in-vivo pathology; reptation
                       exponents in crowded cellular environments; 30-nm fiber
                       universality; loop-extrusion mechanism details; Markov
                       model completeness for channel gating; dendritic active
                       computation beyond cable theory; SNARE fusion energy
                       source; PNP adequacy for narrow-channel selectivity
KNOWN ERRORS REQUIRING REVIEW: TOC installment-plan table in plan/
                       TOC_AND_ALLOCATION.md lists Inst-05 as "Part 6" and Inst-06
                       as "Part 7a" — STALE relative to actual coverage (Inst-05
                       completed Part 5; Inst-06 covers Part 6 Ch. 6.1–6.2 per
                       continuity record). Reconcile numbering at next session.
                       Residual Part-2 secondary-source attributions flagged in
                       Inst-02/03 remain open for Part-15 tightening.
EXACT NEXT GENERATION TASK: Write PHYS-D38-Inst-07.md — Part 6 Chapters 6.3–6.5
                       (6.3 Cellular and tissue frameworks §§6.3.1–6.3.5:
                       cytoskeleton active polymer gel, cell as active gel,
                       ECM fiber-reinforced composite/tensegrity, tissue
                       poroelasticity/Wolff's law, heart as mechanical pump;
                       6.4 Neural and systems frameworks §§6.4.1–6.4.6:
                       Wilson–Cowan/neural field, rate vs temporal coding,
                       SOC vs tuned criticality, connectome-as-graph,
                       Bayesian brain/efficient coding, neuromorphic physics;
                       6.5 Evolutionary biophysics frameworks §§6.5.1–6.5.5:
                       Wright fitness landscape/adaptive dynamics, WBE fractal
                       allometry, biomechanical constraint models, error
                       threshold/quasispecies, reliability-theory senescence);
                       target ~6,500–7,500 words. NOTE: this completes Part 6;
                       Part 7 (phenomena) then opens in Inst-08 — reconcile
                       installment numbering vs the stale TOC table.
```
