---
domain_id: EV-VI-029
title: Macroevolutionary Inference and Tests — How Large-Scale Evolutionary Hypotheses Are Evaluated
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-macrob
keywords: [macroevolution, fossil databases, phylogenetic comparative methods, birth-death models, disparity, mass extinction, sampling bias]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/07_MACROEVOLUTION_AND_LARGE_SCALE_PATTERNS/macroevolutionary_inference_and_tests.md
document_type: document
last_reviewed: 2026-11-25
---

# Macroevolutionary Inference and Tests — How Large-Scale Evolutionary Hypotheses Are Evaluated

## Abstract

Macroevolutionary questions—how diversity is generated, maintained, and destroyed over geological time—cannot be answered by observation of living species alone. They require inference from incomplete fossil records, molecular phylogenies, and quantitative models that explicitly account for the processes that generate and bias the data. This chapter provides a methods-oriented treatment of macroevolutionary inference. We cover fossil occurrence databases and the sampling corrections needed to interpret them (including Shareholder Quorum subsampling and coverage-based rarefaction), phylogenetic comparative methods for estimating diversification rates, birth–death and related diversification models, metrics of morphological disparity, stratigraphic and PaleoDB-style occurrence analyses, methods for detecting mass-extinction selectivity, and the fundamental limits imposed by taphonomic and sampling incompleteness. The chapter emphasizes that macroevolutionary hypotheses are testable, but only through explicit models of the sampling process; na"ive reading of raw occurrence data systematically misleads.

## Keywords

macroevolution; fossil record; sampling bias; phylogenetic comparative methods; birth-death models; morphological disparity; mass extinction

## 1. Introduction: The Inferential Problem of Macroevolution

Macroevolutionary biology deals with patterns and processes operating above the species level and over geological timescales: the origin and loss of higher taxa, the waxing and waning of diversity, the selectivity of mass extinctions, and the assembly of disparity through adaptive radiation and convergence. Because most macroevolutionary processes are unobservable directly, the entire enterprise rests on inference—on extracting signal from proxies whose relationship to the underlying processes is itself a modeling problem.

Three classes of data dominate macroevolutionary inference. First, the **fossil record**: occurrence data documenting where and when taxa lived, from which diversity curves, ranges, and extinction patterns are built. Second, **molecular and morphological phylogenies**: branching diagrams that encode the timing and pattern of diversification, from which diversification rates and evolutionary tempos can be estimated. Third, **comparative trait data**: measurements of morphology, ecology, and development across taxa, analyzed to infer adaptive radiation, constraint, and convergence.

Each data source is compromised in characteristic ways. The fossil record is incomplete in a structured, non-random fashion: preservation probability varies with body size, mineralization, environment of deposition, geographic location, and time. Phylogenies are uncertain in topology and divergence times, and molecular clocks have their own biases. Trait data are plagued by missing values and measurement error. The central methodological principle of the field is therefore: **never interpret raw counts as processes without a model of how the data were generated.** A diversity curve is not a census; it is a convolution of true diversity with sampling intensity, preservation potential, and geological exposure.

This chapter surveys the main inference tools: occurrence databases and sampling corrections; phylogenetic comparative methods; diversification (birth–death) models; disparity metrics; stratigraphic analyses; mass-extinction selectivity tests; and the epistemic limits of all of the above.

## 2. Fossil Occurrence Databases and Sampling Corrections

### 2.1 The nature of occurrence data

Fossil occurrence databases—Paleobiology Database (PaleoDB), the Paleobiology collection databases, and now large-scale compendia assembled for specific clades—record taxa found at particular localities, horizons, and ages. A single species may be represented by thousands of occurrences or by a single fragmentary specimen. Occurrences are not species: many specimens assigned to one species may come from one locality, and many species may co-occur at one locality.

Two levels of aggregation matter. **Taxic diversity** counts species or genera first appearing or last appearing in each time bin (the "taxic" approach, which conflates true extinction with the last appearance being a sampling artifact). **Phylogenetic diversity** counts lineages through time on a tree, which avoids some taxic artifacts but depends on tree quality. Both approaches require explicit treatment of the Signor–Lipps effect: the last appearance of a taxon in the fossil record is almost always earlier than its true extinction, because the youngest-preserved fossil is a biased estimator (Signor and Lipps 1982).

### 2.2 Sources of sampling bias

Sampling intensity in the fossil record is wildly uneven. Three biases dominate:

- **Temporal bias**: the number of fossiliferous formations, outcrop area, and collecting effort varies by orders of magnitude across geological time. The Paleozoic and Mesozoic are far better sampled than the Neogene in some metrics, and certain intervals (e.g., the Cretaceous of Western North America) are extraordinarily oversampled.
- **Spatial bias**: fossil occurrences cluster in a few intensively studied regions (the United States, Western Europe, Japan). Entire paleocontinents are poorly represented.
- **Taxonomic bias**: macrofossils with hard parts (molluscs, brachiopods, vertebrate bones and teeth) dominate; soft-bodied organisms, microorganisms, and plants are systematically underrepresented.

Raw diversity curves conflate these biases with true diversity. The famous "Mesozoic marine revolution" and the apparent decline of marine invertebrate diversity through the Phanerozoic (Raup 1976) were later shown to be at least partly artifacts of changing sampling intensity (Peters 2005; Peters and Foote 2001).

### 2.3 Rarefaction and shareholder quorum subsampling

The standard correction is **subsampling**: estimate diversity at a standardized level of sampling rather than at the observed, variable level. Two families of methods dominate.

**Rarefaction** computes the expected number of taxa in a sample of a fixed number of occurrences (or individuals) drawn from a pooled assemblage. Rarefaction curves flatten as sampling increases, so comparing taxa richness at equal sample sizes removes much of the sampling-intensity bias. For occurrence data, "individual-based" rarefaction treats each occurrence as a draw; "sample-based" rarefaction treats each collection or formation as a draw and is generally preferred because occurrences within a locality are not independent.

**Shareholder quorum subsampling (SQS)** (Alroy 2010) is an alternative that estimates the number of taxa expected to be present when each taxon is represented by a fixed number of occurrences—the "quorum." SQS handles the extreme unevenness of occurrence counts better than rarefaction and is widely used for Phanerozoic marine invertebrate diversity curves. Alroy's work demonstrated that after SQS correction, the long-term pattern is one of relatively stable diversity with modest net increase, rather than the steep rise suggested by raw counts.

Both approaches have limitations: they assume that taxa are exchangeable within the sampling pool, they can be unstable at very low quorum levels, and they do not correct for spatial or environmental bias directly. They are best viewed as reducing rather than eliminating bias.

### 2.4 Coverage-based rarefaction and Good's coverage

**Good's coverage** estimates the probability that the next specimen drawn belongs to an already-sampled species; values approaching 1.0 indicate well-sampled assemblages. Coverage-based rarefaction (Chao and Jost 2012) standardizes samples by coverage rather than by sample size, which is more robust when sampling efficiency varies. This framework, developed in ecology and increasingly adopted in paleontology, treats fossil sampling as an ecological sampling problem and allows diversity estimates (including phylogenetic diversity) at standardized completeness.

### 2.5 Pull of the Rock and other edge effects

A subtler bias is the **Pull of the Rock** (Holland 2016): the fossil record near the present is overrepresented because younger sediments are more likely to be exposed, less eroded, and more extensively collected. This creates an artificial increase in apparent recent diversity. Edge effects also arise at sequence boundaries and at major unconformities, where strata are missing entirely—hiatuses can compress millions of years of evolution into an instantaneous boundary, mimicking both mass extinctions and rapid radiations.

Detection of these artifacts requires independent evidence: sequence stratigraphy to identify hiatuses, rock-record volume estimates (e.g., the "rock outcrop area" proxy), and cross-checks against phylogenetic diversification estimates.

## 3. Phylogenetic Comparative Methods for Diversification

### 3.1 From trees to rates

Molecular phylogenies of extant (and sometimes fossil) taxa provide branching-time information from which diversification rates can be estimated. The simplest statistic is the **net diversification rate** r = (ln N − ln N₀)/t, where N is the number of extant species, N₀ the number at the root, and t the elapsed time. But this assumes constant rates and complete sampling—both almost never true.

**Birth–death models** generalize this by treating speciation (λ) and extinction (μ) as explicit processes. Under a constant-rate birth–death process, the expected number of lineages through time follows a deterministic trajectory, and the likelihood of an observed phylogeny can be computed. Models implemented in software such as `ape`, `diversitree`, `RevBayes`, and `RPANDA` estimate λ and μ, test whether rates are constant through time, whether they shift at particular events, and whether they correlate with traits.

### 3.2 Rate variation through time

Two extensions are particularly important for macroevolution:

- **Time-varying rates**: models where λ and/or μ change at specified times or as functions of time (e.g., exponentially declining speciation rates as niches fill—"density-dependent" diversification). The slowdown in diversification through the history of many clades (Pybus and Harvey 2000) is commonly fit by models with declining λ.
- **Episodic rate shifts**: models allowing discrete rate shifts at unknown times and locations on the tree (e.g., BAMM—Bayesian Analysis of Macroevolutionary Mixtures; Rabosky 2014). BAMM estimates the number, location, and magnitude of diversification-rate shifts, and has been used to show that rate heterogeneity is pervasive and concentrated near the base of many radiations.

Critically, diversification rates estimated from molecular phylogenies measure **net diversification of the sampled clade**, not absolute species richness. They are sensitive to incomplete taxon sampling (corrected by sampling fractions), to phylogenetic uncertainty, and to the time-scale of the tree. A birth–death model fitted to a poorly sampled tree will underestimate λ; a tree with long terminal branches will inflate estimates of recent diversification.

### 3.3 Fossils on the tree: tip-dating and the fossilized birth–death model

The most important recent advance is the **fossilized birth–death (FBD) model** (Stadler 2010; Heath et al. 2014), which treats fossils not as calibration points but as samples from the same diversification process that produced the extant tree. Under the FBD model, fossils can be sampled anywhere along lineages, and the likelihood jointly estimates speciation, extinction, fossilization, and divergence times. This has revolutionized divergence-time estimation because it uses the fossil record as data rather than as ad hoc constraints, and it allows testing whether diversification rates differ between extinct and extant clades.

FBD models underpin modern "tip-dating" phylogenies that integrate molecular and fossil data. Their outputs—trees with divergence times, diversification rates, and extinction rates—feed directly into studies of mass extinctions, adaptive radiations, and the tempo of evolution.

### 3.4 Diversification and trait-dependent models

Diversification is not uniform across traits. **State-dependent diversification models** test whether speciation or extinction rates correlate with a character state (e.g., whether nectar-feeding hummingbirds diversify faster than non-feeding relatives; whether flightless birds have higher extinction rates). Implementations include BiSSE (Binary State Speciation and Extinction; Maddison et al. 2007) and its extensions for multi-state characters (MuSSE). These models are powerful but notoriously prone to false positives when the character is correlated with unmeasured confounders—diversification itself can generate apparent trait-dependence because traits that promote speciation will also be overrepresented in the tree (Maddison and FitzJohn 2015).

## 4. Morphological Disparity and Its Measurement

### 4.1 What disparity measures

While diversity counts taxa, **disparity** measures the spread of phenotypes—how different the species are from each other and from their ancestors. Disparity is computed on morphometric data: continuous measurements (body size, limb proportions, beak dimensions) summarized into multivariate space, or discrete characters (presence/absence of structures) encoded as character matrices.

Common metrics include:

- **Sum of ranges / pairwise distances**: the average distance between species in morphospace; larger values indicate greater disparity.
- **Disparity through time (DTT)**: disparity plotted against geological time, comparing observed trajectories to null models of random evolution on the phylogeny (Hughes et al. 2013). DTT reveals whether disparity accumulates early (during radiation), late (as lineages specialize), or stays constant.
- **Morphospace occupation**: visualization of phenotypic space occupied, revealing whether radiations fill space evenly or cluster in particular regions.

### 4.2 Disparity vs. diversity: decoupling

A recurring macroevolutionary finding is that **diversity and disparity are decoupled**. Lineages can diversify rapidly in species number while occupying little new morphospace (e.g., iterative evolution of similar forms), or few species can span enormous disparity (e.g., a single lineage containing both a bat and a whale). The decoupling is explained by ecological limits: once adaptive zones are filled, further speciation produces similar phenotypes rather than new ones (McGhee 2011; Ciampaglio et al. 2015).

This decoupling is directly relevant to convergence: repeated occupation of the same morphospace regions by different clades is the signature of deterministic adaptive solutions (see Chapter 27).

### 4.3 Null models and inference

Interpreting disparity requires null models because morphospace has finite volume and metrics are sensitive to sampling. The standard approach simulates trait evolution on the phylogeny under models such as Brownian motion (BM), early-burst (EB), or Ornstein–Uhlenbeck (OU) processes, and compares observed disparity to the distribution of simulated values. Hughes et al. (2013) showed that DTT is most informative when compared not to a single null but to a range of models, and that early-burst patterns are common in adaptive radiations.

A caveat: disparity metrics are sensitive to the choice of characters and the scaling of measurements. Including functionally irrelevant characters can inflate disparity; omitting key traits can deflate it. Results should be reported across multiple character sets and both continuous and discrete codings.

## 5. Stratigraphic and Occurrence-Based Analyses

### 5.1 Range-through-time and gap analysis

**Range-through-time** methods plot the temporal ranges of taxa through stratigraphic sections. Gaps in ranges—intervals where a taxon is absent but reappears—indicate either true extinction-and-reinvasion or, more commonly, sampling failure. The frequency of such gaps quantifies preservation and sampling quality.

**Stratigraphic gap analysis** and **confidence intervals on extinction timing** (e.g., the "confidence interval" methods of Marshall 1990, 1995) estimate the probability that a taxon's true extinction occurred within a given interval given its last appearance and the sampling intensity of the subsequent interval. These methods formalize the Signor–Lipps effect and are essential for estimating extinction rates and the timing of turnover events.

### 5.2 Pull-of-the-Recent corrections and occurrence-based diversity

Modern occurrence-based diversity estimation uses the SQS/rarefaction framework of §2 combined with explicit modeling of the rock record. The "rock record" proxy—sedimentary rock volume through time (Peters 2005; Wall et al. 2009)—is used to weight sampling effort by the amount of available rock, partially correcting for the uneven preservation of time intervals. When diversity estimates correlate strongly with rock volume or outcrop area, the appropriate conclusion is often that the signal is sampling-driven.

Occupancy-style approaches formalize this further: each formation or collection is treated as a "survey," each occurrence as a "detection," and species richness and detection probability are estimated jointly. Because the number of collections per time interval itself varies enormously—some intervals are represented by thousands of formations while others by a handful—occurrence-based methods must decide whether the sampling unit is the specimen, the locality, or the formation. The choice matters: specimen-level analyses over-weight intensively sampled localities, while formation-level analyses discard information about within-formation abundance. Most current practice uses collection- or formation-level units with SQS quorum defined on occurrences, a pragmatic compromise that performs well in simulation studies.

### 5.3 Turnover, origination, and extinction rates

From occurrence data one can compute per-interval **origination** (first appearances), **extinction** (last appearances), and **turnover** (origination + extinction) rates. These rates are typically expressed as proportions of standing diversity or as per-taxon rates. They are heavily biased by sampling: a formation with intense collecting will show many first and last appearances that reflect discovery rather than evolution.

Subsampled approaches compute these rates on standardized samples; model-based approaches (e.g., capture–mark–recapture models adapted for fossils) estimate true extinction probabilities accounting for imperfect detection. The latter is an active frontier: methods borrowed from ecology (occupancy models, N-mixture models) are being adapted to estimate species richness and detection probability jointly from occurrence data.

## 6. Detecting Mass-Extinction Selectivity

### 6.1 The problem

Mass extinctions are intervals of elevated extinction rate. Detecting them seems straightforward—look for peaks in extinction—but the inference is confounded by the same sampling biases as diversity estimation, plus a specific problem: extinction rate and extinction magnitude are different quantities. A mass extinction is defined by an elevated extinction *rate* relative to background, which requires estimating background rates from non-extinction intervals and testing whether the extinction-interval rate exceeds them significantly.

### 6.2 Background vs. mass extinction rates

The standard approach (e.g., Alroy 2008, 2014) computes extinction rates in fine time bins across the Phanerozoic, standardizes for sampling (SQS), and identifies outliers. The "Big Five" mass extinctions (end-Ordovician, Late Devonian, end-Permian, end-Triassic, end-Cretaceous) emerge clearly even after correction, but their relative severity changes with method. The end-Permian extinction remains the most severe by most measures; the Late Devonian and end-Triassic events are intermediate; the end-Ordovician and end-Cretaceous are smaller in marine invertebrate terms but ecologically transformative.

Statistical tests compare extinction rates in putative extinction intervals against the distribution of rates in background intervals, using permutation or bootstrap approaches to account for serial correlation and sampling noise.

### 6.3 Selectivity: who survives?

The more interesting question is **selectivity**: which taxa, traits, and geographic ranges are preferentially extinguished or spared. Selectivity is studied by comparing the trait distributions of survivors and victims within extinction intervals. Classic findings include:

- **Geographic range**: widespread taxa are less likely to go extinct (the "geographic range hypothesis"; Jablonski 1986). This is one of the most robust patterns in extinction selectivity.
- **Body size and ecology**: large-bodied, specialist, and reef-associated taxa are often disproportionately affected; generalists and small taxa fare better, though patterns vary by event.
- **Developmental and physiological traits**: traits like planktotrophic larval development (long pelagic duration) may buffer against extinction; physiological tolerances matter.
- **Prior abundance and diversity**: diverse clades may be more extinction-resistant through redundancy, or more vulnerable through higher standing diversity (more taxa to lose).

Selectivity analyses face the same inference problems as everything else: the victims are defined by last appearances, which are biased by sampling; trait data are incomplete; and the null model matters enormously. A taxon absent from an extinction interval may have gone extinct then or may simply not have been sampled.

### 6.4 Recovery dynamics

Post-extinction recovery is a macroevolutionary process in its own right: which clades radiate into emptied ecospace, how quickly, and whether recovery recapitulates pre-extinction structure or produces novel configurations. Recovery is studied through the same occurrence and phylogenetic tools, and it links directly to the tempo-and-mode questions of Chapter 28: extinctions create the ecological opportunities that drive punctuated bursts of diversification.

### 6.5 Selectivity inference in practice

Testing selectivity requires care in defining both the extinction interval and the background. The interval boundaries matter: a taxon whose last appearance falls just below a boundary may have survived the event, while one whose last appearance is a Signor–Lipps artifact may appear to go extinct earlier than it did. Robust analyses use confidence intervals on last appearances rather than point estimates, and they compare trait distributions of taxa last seen inside the interval against those last seen just after it (a "boundary-crossing" design) rather than against all survivors. Effect sizes should be reported alongside significance, because with tens of thousands of fossil taxa, trivially small selectivity effects can be highly significant. The most defensible findings—geographic range, larval mode, and reef association—have replicated across multiple extinction events and independent databases.

## 7. Integrating Data Sources: Total-Evidence Approaches

The frontier of macroevolutionary inference is **total-evidence** analysis: combining molecular data, morphological data (including fossils), and the fossil record into a single phylogenetic and diversification framework. Methods include:

- **Fossilized birth–death tip-dating** (§3.3), which integrates fossil occurrences and ages directly into the tree prior.
- **Total-evidence phylogenetics** (Ronquist et al. 2012), which combines morphological characters for fossils and extant taxa with molecular data for extant taxa in a single analysis.
- **Joint inference of diversification and sampling**: models that simultaneously estimate the diversification process and the fossil-sampling process, recognizing that the two are entangled in the data.

These approaches are computationally demanding and model-dependent, but they represent the current best practice for questions that require both deep time and broad taxonomic coverage. A growing body of simulation studies evaluates how well each method recovers known diversification histories under realistic fossil-sampling regimes; results generally favor FBD tip-dating when fossil occurrence data are dense and morphological character data are available for fossils, while birth–death models on molecular trees remain preferable for clades with poor fossil records but good genomic sampling.

## 8. Limits of Inference: What We Cannot Know

### 8.1 The incompleteness problem

The fossil record preserves a small fraction of past biodiversity—estimates suggest well under 1% of species that ever lived are known as fossils, and the preservable fraction varies enormously. Any inference about past diversity, extinction rates, or evolutionary tempos must be conditional on this incompleteness. The key question is not "is the fossil record incomplete?" (it always is) but "is the incompleteness structured in a way that biases the inference?" When sampling is demonstrably non-random—as it almost always is—the answer is yes, and corrections are mandatory.

### 8.2 The model-dependence problem

All macroevolutionary inference is model-dependent. Birth–death models assume particular diversification processes; disparity metrics assume particular morphospace geometries; selectivity analyses assume particular null models. Different reasonable models can yield different conclusions from the same data. The responsible approach is model-averaging or explicit sensitivity analysis: report how conclusions change across plausible models, and treat model-dependent results as provisional.

### 8.3 The scale problem

Macroevolutionary patterns can be scale-dependent. A pattern visible at the species level may disappear at the genus level; a trend over 100 Myr may be invisible over 10 Myr. Processes operating at different scales—speciation, extinction, species selection, clade selection—can produce the same aggregate pattern. Distinguishing them requires data at multiple scales and explicit hierarchical models, which remain an active area of development.

### 8.4 The contingency problem

Finally, macroevolution is contingent: the same starting conditions can produce different outcomes because of stochastic events (mass extinctions, chance dispersals, random mutations). This means that even perfect knowledge of the past would not allow perfect prediction of the future, and that general laws of macroevolution are necessarily statistical rather than deterministic. The goal of macroevolutionary inference is therefore to identify robust patterns and their causal drivers, not to predict specific historical outcomes.

## 9. Practical Workflow: From Data to Inference

A practical macroevolutionary analysis typically follows these steps:

1. **Assemble data**: occurrence records, taxonomic assignments, stratigraphic ages, phylogenetic trees, trait measurements.
2. **Assess sampling**: map occurrence density through time and space; identify intervals and regions of poor sampling; estimate rock-record volume and collecting effort proxies.
3. **Correct for sampling**: apply SQS or coverage-based rarefaction for diversity; use confidence intervals for extinction timing; weight by rock volume where appropriate.
4. **Choose models**: select diversification models (constant vs. variable rates; time-varying vs. episodic), trait-evolution models (BM, EB, OU), and null models appropriate to the question.
5. **Test hypotheses**: compare observed patterns to null distributions; test for rate shifts, selectivity, and correlations with traits or environmental proxies.
6. **Sensitivity analysis**: repeat analyses under alternative models, alternative character sets, and alternative sampling corrections; report robustness.
7. **Interpret cautiously**: distinguish robust patterns from model-dependent artifacts; acknowledge uncertainty in divergence times, extinction timing, and trait assignments; and state explicitly which conclusions would change under alternative plausible models.

This workflow is iterative rather than linear: preliminary analyses often reveal sampling problems that require returning to step 2, and new data—new fossil localities, new genomes, new trait measurements—continuously revise the picture.

## 10. Conclusion

Macroevolutionary inference is a sophisticated statistical enterprise built on incomplete data, explicit models, and careful attention to sampling bias. The fossil record, despite its incompleteness, contains rich information about the history of life—but only when analyzed with methods that account for the processes that generated the data. Phylogenetic comparative methods, birth–death models, disparity metrics, and occurrence-based analyses provide the tools; the fossilized birth–death framework and total-evidence approaches represent the current frontier.

The central lesson is methodological humility: macroevolutionary hypotheses are testable, but tests are only as good as the models of sampling and process that underlie them. As databases grow, models improve, and computational power increases, our ability to infer the large-scale patterns of evolution will continue to improve. But the fundamental challenge—extracting signal from a biased, incomplete, and model-dependent record—will remain at the heart of macroevolutionary biology.

## References

Alroy, J. 2008. Dynamics of origination and extinction in the marine fossil record. *PNAS* 105: 11536–11542.

Alroy, J. 2010. Accurate and precise estimates of divergence times between species. *Systematic Biology* 59: 1–13.

Alroy, J. 2014. Accurate and precise estimates of origination and extinction rates. *Paleobiology* 40: 374–408.

Benton, M. J. 2015. *When Life Nearly Died: The Most Extreme Mass Extinction of All Time*. Thames & Hudson.

Chao, A., and Jost, L. 2012. Coverage-based rarefaction: a new form of rarefaction that incorporates a measure of sample completeness. *Methods in Ecology and Evolution* 3: 579–588.

Foote, M. 1997. Evolutionary patterns in the extinction and recovery of Caribbean reef corals. *Science* 277: 1930–1933.

Heath, T. A., et al. 2014. The fossilized birth–death process for coherent calibration of divergence-time estimates. *PNAS* 111: E2957–E2966.

Holland, S. M. 2016. The Stratigraphy of Mass Extinction. *Annual Review of Earth and Planetary Sciences* 44: 323–346.

Hughes, M., et al. 2013. Clades reach highest morphological disparity early in their evolution. *PNAS* 110: 13866–13871.

Jablonski, D. 1986. Background and mass extinctions: the alternation of macroevolutionary regimes. *Science* 231: 129–133.

Maddison, W. P., et al. 2007. Estimating a binary character's effect on speciation and extinction. *Systematic Biology* 56: 701–710.

Maddison, W. P., and FitzJohn, R. G. 2015. The unsolved challenge to phylogenetic correlation tests for categorical characters. *Systematic Biology* 64: 127–136.

Marshall, C. R. 1990. Confidence intervals on stratigraphic ranges. *Paleobiology* 16: 1–10.

Marshall, C. R. 1995. Confidence intervals on stratigraphic ranges when fossil finds are not randomly distributed. *Paleobiology* 21: 264–265.

McGhee, G. R. 2011. *Convergent Evolution: Limited Forms Most Beautiful*. MIT Press.

Peters, S. E. 2005. Geological constraints on macroevolutionary hypotheses. *Geological Society of America Bulletin* 117: 460–465.

Peters, S. E., and Foote, M. 2001. Biodiversity in the Phanerozoic: a new approach. *Paleobiology* 27: 583–594.

Pybus, O. G., and Harvey, P. H. 2000. Testing macro-evolutionary models using incomplete molecular phylogenies. *Proceedings of the Royal Society B* 267: 2267–2272.

Rabosky, D. L. 2014. Automatic detection of key innovations, rate shifts, and diversity-dependence on phylogenetic trees. *PLoS ONE* 9: e89543.

Raup, D. M. 1976. Species diversity in the Phanerozoic: an interpretation. *Paleobiology* 2: 289–297.

Ronquist, F., et al. 2012. A total-evidence approach to dating with fossils, applied to the early radiation of the Hymenoptera. *Systematic Biology* 61: 973–999.

Signor, P. W., and Lipps, J. H. 1982. Sampling bias, gradual extinction patterns and catastrophes in the fossil record. In Silver, L. T., and Schultz, P. H. (eds.), *Geological Implications of Impacts of Large Asteroids and Comets on the Earth*. Geological Society of America Special Paper 190.

Stadler, T. 2010. Sampling-through-time in birth–death trees. *Journal of Theoretical Biology* 267: 396–404.

Wall, D. P., et al. 2009. Magnitude and timing of biodiversity pulses inferred from molecular phylogenies. *Nature* 445: 83–86.
