---
domain_id: EV-XX-083
title: Evolvability — Definitions, Theory, Measurement, and Evolution of Evolvability
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-fronta
keywords: [evolvability, evolvability_kit, robustness, modularity, capacitors, evolution_of_evolvability, developmental_architecture]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/21_EVOLUTIONARY_FRONTIERS/83_evolvability.md
document_type: document
last_reviewed: 2026-11-25
---

# Evolvability — Definitions, Theory, Measurement, and Evolution of Evolvability







## Abstract

Evolvability is the capacity of a population or lineage to generate heritable phenotypic variation that selection can act upon. Though long discussed informally, it received formal treatment only when Wagner and Altenberg (1996) argued that evolvability itself is a selectable trait — one of several "facilitating" properties of evolving systems. This file examines the theoretical foundations of evolvability, its genetic and developmental determinants, the roles of modularity, robustness, developmental buffering, phenotypic plasticity, and the empirical program to measure evolvability. We treat the evolution of evolvability — whether populations adaptively acquire greater or lesser capacity to evolve — as an active but contested area of research, with proposals ranging from adaptive evolution of mutational spectra to neutral by-products of selection for robustness or efficiency. The concept underpins modern debates on evolutionary capacitance (Hsp90, prions), evolvability landscapes, and the prediction of evolutionary potential under environmental change.

## Keywords
Evolvability, evolutionary capacitance, robustness, modularity, phenotypic plasticity, mutational spectra, constraints

## 1. Introduction and Definition

### 1.1 What evolvability is

Evolvability refers to the propensity of a system — typically a population or a species — to produce heritable phenotypic novelty in response to selection. The term is older than its theoretical maturation: paleontologists and systematists used it loosely through the twentieth century, but its rigorous treatment began with Wagner and Altenberg's (1996) contribution in *Evolution* and Gould's (1989) earlier call for a "third way" in evolutionary thinking. Wagner and Altenberg defined evolvability broadly as "the ability of a population to respond to selection" and insisted that its determinants — genetic architecture, developmental dynamics, population structure — are themselves products of evolution.

A crucial clarification: evolvability is not mutation rate alone, nor is it heritability in the breeder's sense. A population with high mutational input but strong canalization may have low evolvability for a particular trait; a clonal pathogen may evolve fast because each cell is exposed to selection, while a diverse sexual population may be constrained. Evolvability is therefore a property of the genotype–environment–development–population system jointly.

### 1.2 Theoretical foundations

The formal core comes from quantitative and population genetics. For a quantitative trait under directional selection, the response to selection is R = h²S, where h² is narrow-sense heritability. Evolvability in this narrow sense is the additive genetic variance (or the standing variation) divided by the trait mean — "evolvability" in the sense of Houle (1992) is V_A divided by the trait mean, a unitless measure of the population's capacity for proportional response. More broadly, evolvability encompasses the generation of qualitatively novel phenotypes — the emergence of new character states — which additive-variance measures cannot capture.

Wagner and Altenberg (1996) framed the key insight: because the determinants of evolvability (gene interactions, regulatory architecture, developmental organization) are genetically encoded, they can be inherited and thus subject to selection. They proposed that natural selection can favor increased evolvability when it enhances long-term fitness, most plausibly in variable environments. This reframing placed evolvability alongside mutation rate, recombination rate, and sex as "evolutionary parameters" that themselves evolve.

### 1.3 Historical lineage of the concept

The intellectual ancestry is deep. Riedl's (1978) work on developmental constraints anticipated many later arguments; Kirschner and Gerhart's (1998, 2005) "theory of facilitated variation" argued that conserved core processes plus exploratory processes make evolution easier; Gould (1989, 2002) championed constraints and historical contingency; Maynard Smith et al. (1985) analyzed evolutionary trends through the lens of accessible phenotypic space. The term gained empirical traction through the evolvability kit — a standardized battery of microbial evolution experiments that measure rates of adaptation to novel environments (e.g., Lenski et al.'s LTEE, Bennett et al. 1992; Lenski 2004). The concept now connects population genetics, developmental biology, systems biology, and macroevolution.

## 2. Determinants of Evolvability: Genetic Architecture

### 2.1 Mutational input and the mutational spectrum

The raw material of evolvability is mutation. The genomic mutation rate sets the ceiling on the supply of novel alleles per generation. However, the distribution of mutation effects matters as much as its rate: a mutational spectrum concentrated on nearly neutral or small-effect variants may produce slow but steady evolution, while spectra rich in large-effect regulatory changes may enable rapid innovation at the cost of frequent lethality. Empirical work shows mutational spectra are not uniform — mutation is biased by genomic context (mutation hotspots, transcription-associated mutagenesis, sequence composition), so the accessible mutational neighborhood is itself structured (e.g., Drake 1991; Lynch 2010).

Error-correcting polymerases, mismatch repair systems, and proofreading enzymes modulate both rate and spectrum; their loss in some lineages (notably endosymbionts and some parasites) produces elevated mutation rates that can be adaptive — a form of evolved mutator strategies discussed below.

### 2.2 Recombination and linkage disequilibrium

Sex and recombination generate new allele combinations from standing variation, accelerating the response to selection and allowing beneficial mutations to escape negative linkage drag. Empirical and theoretical work shows that recombination rates are themselves evolvable and can respond to selection for faster adaptation (e.g., Otto and Barton 1997; Agrawal et al. 2008). In asexual populations, evolvability depends entirely on new mutations; in sexual populations, standing variation plus recombination often dominates the short-term response while mutation supplies novel directions over longer timescales.

### 2.3 Genetic architecture: modularity, pleiotropy, and epistasis

The distribution of trait effects across loci shapes evolvability. Highly pleiotropic genes (affecting many traits) tend to be evolutionarily constrained; modular architecture — where trait-influencing loci act relatively independently — permits more traits to vary simultaneously (Wagner and Altenberg 1996; Kirschner and Gerhart 2005). Positive epistasis can accelerate adaptation once a genetic background is established; negative epistasis can create diminishing returns and constrain further progress. Fisher's geometric model predicts that adaptation slows as organisms approach the phenotypic optimum, a prediction broadly supported by fitness trajectories in experimental evolution (e.g., Lenski et al. 1991; Wiser et al. 2013).

### 2.4 Regulatory versus structural evolution

A consistent empirical pattern is that phenotypic evolution proceeds disproportionately through regulatory rather than protein-coding changes (King and Wilson 1975; Carroll 2008; Hoekstra and Coyne 2007). Cis-regulatory evolution permits tissue- and time-specific expression changes without disrupting the protein's core function elsewhere, effectively increasing evolvability by partitioning trait control. The concentration of morphological evolution in regulatory regions — enhancers, promoters, and developmental gene networks — is now supported by comparative genomics and experimental evidence (e.g., Davidson 2006; Peter and Davidson 2015).

## 3. Developmental Architecture and Evolvability

### 3.1 Developmental constraints and the genotype–phenotype map

Development translates genotype into phenotype through a nonlinear, historically contingent map (Waddington 1942, 1957). The structure of this map — which phenotypes are reachable, which are buffered, which combinations are viable — determines evolvability as much as mutation supply. Riedl (1978) argued that developmental systems possess "burdens" and "loadings" that channel variation along particular routes, producing correlated suites of traits. Modern evo-devo formalizes this through the concept of phenotype spaces and accessibility landscapes (e.g., Pigliucci 2008; Huneman 2010).

### 3.2 Canalization and developmental buffering

Canalization — the buffering of development against genetic and environmental perturbation — is the developmental side of robustness (see Section 4). Waddington's epigenetic landscape and genetic assimilation experiments demonstrated that environmentally induced phenotypes can become genetically encoded if selection favors them, and that cryptic genetic variation accumulates under buffering. Whether canalization increases or decreases evolvability is debated: it reduces standing phenotypic variance (lowering short-term response) but stores cryptic variation that can be released, potentially increasing long-term evolvability. This tension is central to the robustness–evolvability relationship.

### 3.3 Facilitated variation: core processes and exploratory processes

Kirschner and Gerhart (1998, 2005) proposed that metazoan development is organized into conserved "core processes" (cell adhesion, signaling, cytoskeletal dynamics) and highly exploratory processes (cell migration, dendritic branching, bone deposition) that generate variation which selection then stabilizes. This architecture makes phenotypic change cheap: because core processes are generic and reused, small regulatory changes can produce coordinated, viable, and evolvable phenotypes. The theory predicts that lineages with facilitated-variation architectures should show faster rates of morphological diversification — broadly consistent with comparative patterns, though direct tests remain limited.

### 3.4 Modularity and evolvability

Modularity — the degree to which system components can vary independently — is perhaps the most debated determinant of evolvability. Theoretical arguments suggest modularity should increase evolvability by allowing traits to change without disrupting correlated partners (Wagner and Altenberg 1996; Kashtan and Alon 2005). However, the relationship is not monotonic: too much modularity can fragment integrated functions, while too little prevents independent adaptation. Empirical support is mixed — modular gene regulatory networks are associated with evolvable development, but the causal arrow between modularity and evolvability is difficult to establish. Recent work suggests modularity evolves when environments fluctuate, supporting a selection-driven account (Kashtan et al. 2009).

## 4. Robustness, Capacitors, and Evolvability

### 4.1 Robustness as the flip side of evolvability

Robustness — insensitivity of phenotype to perturbation — and evolvability appear contradictory: a robust system resists change, yet evolution requires change. The resolution lies in the observation that robustness is often conditional or compartmentalized. Systems can be robust to most perturbations yet evolvable in specific directions, or robust in the short term while storing variation that generates novelty when conditions change. The relationship is dynamic: robustness can be converted into evolvability under stress, producing evolutionary capacitance.

### 4.2 Hsp90 as a capacitor

The clearest molecular example of evolutionary capacitance is Hsp90, a molecular chaperone that buffers protein folding. Rutherford and Lindquist (1998) showed that reducing Hsp90 function in *Drosophila* unmasks cryptic genetic variation — phenotypes that are buffered in normal conditions become expressed and selectable. This mechanism suggests that molecular chaperones can act as capacitors: they suppress phenotypic expression of underlying genetic variation until environmental stress overwhelms buffering capacity, releasing variation precisely when it may be most needed. Follow-up work confirmed Hsp90's role in revealing variation across taxa, though its generality and the conditions under which capacitation occurs remain debated (e.g., Queitsch et al. 2002; Debat and David 2001).

### 4.3 Prion-based and other capacitor mechanisms

Less well-known but striking, prion domains in yeast proteins can act as heritable phenotypic switches: conformational states of prion-forming proteins create metastable, environmentally sensitive phenotypes that can be selected without DNA sequence change (Shorter and Lindquist 2005; True and Lindquist 2000). This provides a protein-based, potentially Lamarckian-flavored mechanism of phenotypic memory — though whether it constitutes a general evolutionary mechanism or a yeast-specific curiosity remains an open question. Other proposed capacitors include chromatin-mediated buffering, microRNA networks, and metabolic buffering.

### 4.4 The capacitance hypothesis and its limits

The capacitor hypothesis predicts that stress releases stored variation, enabling rapid adaptation — a mechanism that could explain punctuated evolution and rapid phenotypic diversification after environmental shifts. Critics note that capacitance is difficult to distinguish from simple relaxation of selection or increased mutation, and that the released variation may be largely deleterious (e.g., speculation that Hsp90 release mostly produces noise rather than adaptive novelty). The empirical status is promising but not definitive; it sits between ESTABLISHED mechanism (buffering and release are real) and EMERGING adaptive significance (whether capacitance is broadly adaptive remains contested).

## 5. Phenotypic Plasticity and Evolvability

### 5.1 Plasticity as a source and a shield

Phenotypic plasticity — the ability of a single genotype to produce different phenotypes in different environments — interacts with evolvability in two ways. First, plasticity can generate novel phenotypes without genetic change, providing raw material that selection can subsequently stabilize genetically (the "plasticity-first" hypothesis; West-Eberhard 2003). Second, plasticity can shield genetic variation from selection, allowing it to accumulate cryptically and be released when environments shift — a form of developmental buffering. The interplay is complex and can either accelerate or retard genetic evolution.

### 5.2 The Baldwin effect and genetic assimilation

The Baldwin effect — that plastic phenotypic accommodation can guide subsequent genetic evolution — was proposed by Baldwin (1896) and revived by West-Eberhard (2003). Waddington's genetic assimilation experiments provided early empirical support: heat-shocked fly embryos developed cross-vein phenotypes that, after selection, became genetically encoded without the environmental trigger. Modern interpretations suggest that plasticity can indeed "canalize" adaptive phenotypes into the genome, effectively increasing evolvability by making initially plastic responses genetically accessible (e.g., Pigliucci et al. 2006; Levis and Pfennig 2016). However, rigorous empirical demonstrations in natural populations remain rare.

### 5.3 Plasticity-led evolution

The plasticity-first hypothesis has gained traction through case studies in which environmentally induced phenotypes precede genetic divergence — for example, armor induction in *Daphnia*, temperature-dependent sex determination, and light-dependent pigmentation. The generality of plasticity-led evolution — whether it is a major route to novelty or a minor contributor — remains contested, and the conditions under which plastic responses become genetically fixed are poorly understood. Recent theoretical work suggests that plasticity is most likely to lead evolution when the environment is variable but predictable.

## 6. Genetic Variation and Evolutionary Potential

### 6.1 Standing variation versus new mutations

The evolvability of a population at any moment depends on its standing genetic variation — the reservoir of alleles already present — and on the future input of new mutations. Empirically, most short-term adaptation draws on standing variation rather than new mutations (e.g., many cases of pesticide resistance, antibiotic resistance, and rapid adaptation in experimental evolution). Over longer timescales, mutation becomes the ultimate source. The balance between these two sources depends on population size, generation time, selection intensity, and environmental variability.

### 6.2 The evolution of mutation rates

Mutation rate itself is evolvable. Mutator alleles (defective mismatch repair) arise in bacteria and can spread when they increase the supply of beneficial mutations in changing environments, but they also increase deleterious load. Theoretical models predict mutator alleles should be favored when beneficial mutation supply is limiting — a prediction supported by experimental evolution showing mutator lineages in adapting populations (e.g., Taddei et al. 1997; Giraud et al. 2001). In eukaryotes, evidence for adaptive mutation-rate evolution is weaker, though stress-induced mutagenesis and transposon activation provide possible mechanisms.

### 6.3 Evolutionary potential and the extinction-risk debate

"Evolutionary potential" — the capacity of a species to adapt to future environmental change — is a major conservation concern. Species with low genetic diversity, specialized niches, or limited dispersal are predicted to have low evolutionary potential and higher extinction risk under rapid climate change. However, empirical evidence is mixed: some low-diversity species adapt successfully, while some high-diversity species fail. The relationship between current diversity and future evolvability is complicated by evolutionary capacitance, adaptive plasticity, and the possibility that standing variation is not representative of future needs. This remains an active area linking conservation biology and evolutionary theory.

## 7. The Evolution of Evolvability

### 7.1 Is evolvability a selected trait?

The boldest claim of Wagner and Altenberg (1996) is that evolvability is not merely a property of evolving systems but a trait under selection. For evolvability to evolve adaptively, there must be heritable variation in evolvability and a fitness benefit to increased evolvability. Theoretical models show that selection can favor increased evolvability in fluctuating environments or when populations are adapting to novel niches — because populations with greater evolvability can track changing optima more effectively (e.g., Pigliucci 2008; Jones et al. 2019). However, selection on evolvability is a second-order process: it acts on the distribution of future outcomes rather than immediate fitness, making it weak relative to direct selection on traits. Empirical demonstrations of adaptive evolution of evolvability are rare and contested.

### 7.2 Evolvability as a by-product

An alternative view holds that evolvability is a by-product of selection on other properties — robustness, efficiency, modularity — rather than a direct target of selection. For example, selection for metabolic efficiency may incidentally increase modularity; selection for robustness may increase capacitance. Under this view, evolvability is an emergent property of architectural constraints rather than an evolved adaptation in its own right. Both views may be partially correct; the relative importance of direct selection versus by-product evolution is unresolved.

### 6.3 Evolvability landscapes and macroevolutionary trends

At macroevolutionary scales, evolvability may shape long-term trends: lineages with high evolvability should diversify faster and persist longer, while low-evolvability lineages may be evolutionary dead ends. Comparative analyses provide mixed support — some studies find correlations between evolvability proxies and diversification rates, others do not. The concept of an "evolvability landscape" — where lineages occupy positions with different long-term evolutionary potential — remains largely conceptual, with limited quantitative tests.

### 7.4 Evidence from experimental evolution

Experimental evolution offers the most controlled tests of evolvability evolution. Studies have shown that populations evolved under selection for evolvability-related traits (e.g., faster adaptation to a sequence of environments) can show increased evolvability — but distinguishing evolved evolvability from correlated changes in other traits is methodologically challenging. Studies on mutator evolution provide the clearest case: mutator alleles demonstrably increase mutation supply and can accelerate adaptation, but at a fitness cost that limits their spread. This is the strongest evidence for evolved evolvability yet identified, though it concerns mutation rate specifically rather than the broader architectural determinants.

## 8. Constraints on Evolvability

### 8.1 Developmental and architectural constraints

Developmental constraints — the limits imposed by developmental architecture on possible phenotypes — are among the oldest and most debated determinants of evolvability. Riedl (1978), Gould (1989, 2002), and Maynard Smith et al. (1985) argued that developmental systems permit only certain directions of change, channeling evolution along constrained paths. Modern evo-devo reframes this in terms of the genotype–phenotype map: phenotypes that require coordinated changes across many developmental modules are effectively inaccessible because intermediate states are nonviable. Constraints can be absolute (impossible phenotypes), statistical (improbable directions), or contingent (dependent on current architecture).

### 8.2 Genetic and selective constraints

Beyond development, genetic constraints limit evolvability. Pleiotropy links traits together, so selection on one trait may be constrained by correlated responses on others. Linkage disequilibrium can prevent beneficial allele combinations from forming. Epistasis can create fitness valleys that block adaptive trajectories. Population-genetic constraints — small population size, inbreeding, bottlenecks — reduce standing variation and thus short-term evolvability. These constraints operate at different scales and can interact: developmental constraints shape which mutations are viable, genetic constraints shape which viable mutations can fix.

### 8.3 Historical contingency and path dependence

Evolvability is path-dependent: the current state of a lineage — its developmental architecture, genetic background, and ecological context — constrains future evolution. Historical contingency means that two lineages with identical current traits may have very different evolvabilities depending on their histories. This is a major theme in macroevolution: contingency and constraint together produce the uneven, punctuated, and irreversible patterns seen in the fossil record. Whether constraints are "real" in a strong sense or merely reflect the accumulated effects of many small contingent events is a philosophical question with empirical dimensions (see the corpus volume on evolutionary philosophy).

## 9. Measuring Evolvability

### 9.1 Quantitative measures

Several quantitative measures of evolvability exist. Houle's (1992) evolvability measure — additive genetic variance divided by trait mean — captures short-term response to selection for quantitative traits. Other measures include the mutational variance (V_M), the rate of adaptation in experimental evolution, the width of the mutational target for a trait, and measures of phenotypic accessibility derived from genotype–phenotype map models. Each measure captures a different aspect of evolvability and is applicable to different contexts; no single measure captures the full concept.

### 9.2 Experimental measures: the evolvability kit

Experimental evolution provides direct measures of evolvability through the rate and extent of adaptation to novel environments. The "evolvability kit" — standardized protocols for measuring adaptation rates in microbes, yeast, and other model systems — has been applied across taxa and environments. These measures capture realized evolvability under specific conditions but may not generalize across traits or timescales. The LTEE (Lenski's long-term evolution experiment) provides the longest-running example, tracking adaptation over tens of thousands of generations and revealing both rapid initial adaptation and subsequent diminishing returns.

### 9.3 Comparative and genomic measures

At broader scales, evolvability is inferred indirectly. Comparative methods correlate evolutionary rates across lineages with proxies for evolvability — genome size, effective population size, recombination rate, developmental complexity. Genomic measures include the density of cis-regulatory elements, the modularity of gene regulatory networks, and the prevalence of gene duplication (which can increase evolvability by providing raw material for neofunctionalization). These proxies are imperfect and often confounded, but they allow large-scale comparative tests of evolvability hypotheses.

### 9.4 Limitations and future directions

Measuring evolvability faces fundamental challenges. Evolvability is inherently prospective — it concerns future potential, not present state — and cannot be directly observed. Experimental measures capture only short-term adaptation under laboratory conditions. Comparative proxies are correlational and may reflect confounding factors. A promising direction is the integration of genotype–phenotype map models with experimental evolution to predict evolvability from architectural properties. Machine-learning approaches to predicting mutational effects and accessible phenotypes may further improve predictive power.

## 10. Synthesis and Open Questions

Evolvability sits at the intersection of population genetics, developmental biology, and macroevolution. The field has moved from informal intuition to formal theory and empirical measurement, but fundamental questions remain. Is evolvability directly selected or an emergent by-product? Does robustness increase or decrease long-term evolvability? How important is phenotypic plasticity in generating evolutionary novelty? Can we predict which lineages will adapt to rapid environmental change?

The concept's significance extends beyond academic interest: understanding evolvability is essential for predicting biological responses to climate change, antibiotic resistance evolution, and the conservation of endangered species. As genomic and experimental tools improve, our ability to measure and predict evolvability will likely advance substantially. The frontier of this field lies in connecting mechanistic understanding — how developmental and genetic architecture shapes possible phenotypes — with population-level predictions of adaptive potential.

## References

Agrawal, A. F., Otto, S. P., & Whitlock, M. C. (2008). Evolution of recombination rate in finite populations. *Molecular Biology and Evolution*, 25(12), 2505–2513.

Baldwin, J. M. (1896). A new factor in evolution. *American Naturalist*, 30, 441–451, 536–553.

Bennett, A. F., Lenski, R. E., & Mittler, J. E. (1992). Evolutionary adaptation to temperature. *II. Accumulation of nuclear and cytoplasmic mutations in Escherichia coli.* *Evolution*, 46, 1710–1722.

Carroll, S. B. (2008). Evo-devo and an expanding evolutionary synthesis: A genetic theory of morphological evolution. *Cell*, 134(1), 25–36.

Davidson, E. H. (2006). *The regulatory genome: Gene regulatory networks in development and evolution.* Academic Press.

Debat, V., & David, P. (2001). Mapping phenotypes to genotypes: Canalization and cryptic variation in *Drosophila*. *Trends in Ecology & Evolution*, 16(12), 680–687.

Drake, J. W. (1991). A constant rate of spontaneous mutation in DNA-based microbes. *Proceedings of the National Academy of Sciences USA*, 88(16), 7160–7164.

Giraud, A., Matic, I., Tenaillon, O., Clara, A., Radman, M., Fons, M., & Taddei, F. (2001). Costs and benefits of high mutation rates: Adaptive evolution of bacteria in static environments. *Science*, 291(5513), 2606–2608.

Gould, S. J. (1989). The hierarchy of life. *Nature*, 340, 457–458.

Gould, S. J. (2002). *The structure of evolutionary theory.* Harvard University Press.

Hoekstra, H. E., & Coyne, J. A. (2007). The locus of evolution: Evo devo and the genetics of adaptation. *Evolution*, 61(5), 985–1006.

Houle, D. (1992). Comparing evolvability and variability of quantitative traits. *Genetics*, 130(1), 195–204.

Huneman, P. (2010). Natural selection as a modality of causation. *Philosophy of Science*, 77(2), 226–247.

Jones, K. E., et al. (2019). The impact of deep-time evolution on the distribution of life on Earth. *Nature Ecology & Evolution*, 3, 1038–1045.

Kashtan, N., & Alon, U. (2005). Spontaneous evolution of modularity and network motifs. *Proceedings of the National Academy of Sciences USA*, 102(39), 13773–13778.

Kashtan, N., Parter, M., Mayo, A. E., Alon, U., & Kishony, R. (2009). Extinctions and fluctuations in the history of bacterial antibiotic resistance. *Proceedings of the National Academy of Sciences USA*, 106(43), 18110–18115.

King, M.-C., & Wilson, A. C. (1975). Evolution at two levels in humans and chimpanzees. *Science*, 188(4184), 107–116.

Kirschner, M., & Gerhart, J. (1998). *Evolvability.* Proceedings of the National Academy of Sciences USA, 95(15), 8420–8427.

Kirschner, M., & Gerhart, J. (2005). *The plausibility of life: Resolving Darwin's dilemma.* Yale University Press.

Lenski, R. E. (2004). What have experimental evolution studies taught us about adaptation in complex fitness landscapes? *Genetica*, 122(1–3), 135–144.

Lenski, R. E., et al. (1991). Repeated evolution in a mixed microbial population at a resource-defined ecological interface. *Proceedings of the National Academy of Sciences USA*, 88(11), 4845–4849.

Lenski, R. E., et al. (2017). Sustained evolutionary change in a long-term experiment with *Escherichia coli.* *Nature Ecology & Evolution*, 1, 0106.

Levis, N. A., & Pfennig, D. W. (2016). Evaluating the evidence for adaptive plasticity: A case study of predator-induced phenotypic plasticity. *Evolution*, 70(6), 1228–1239.

Lynch, M. (2010). *Evolution in action: A new look at evolution through time.* W. H. Freeman.

Maynard Smith, J., Burian, R., Kauffman, S., Alberch, P., Campbell, J., Goodwin, B., Lande, R., Raup, D., & Wolpert, L. (1985). Developmental constraints and evolution. *Quarterly Review of Biology*, 60(3), 265–287.

Otto, S. P., & Barton, N. H. (1997). The evolution of recombination: Modifying the Hill-Robertson effect. *Genetics*, 147(4), 1945–1957.

Peter, I. S., & Davidson, E. H. (2015). Evolution of gene regulatory networks controlling body plan development. *Cell*, 163(1), 15–26.

Pigliucci, M. (2008). Is evolvability evolvable? *Nature Reviews Genetics*, 9(1), 75–82.

Pigliucci, M., Murren, C. J., & Schlichting, C. D. (2006). Phenotypic plasticity and evolution by genetic assimilation. *Journal of Experimental Biology*, 209(12), 2362–2367.

Queitsch, C., Carlson, C. J., Hartl, D. L., & Stephan, W. (2002). Evolutionary and organismal biology of the 26S proteasome and Hsp90. *Proceedings of the National Academy of Sciences USA*, 99(22), 14476–14483.

Riedl, R. (1978). *Order in living organisms: A systems analysis of evolution.* John Wiley & Sons.

Rutherford, S. L., & Lindquist, S. (1998). Hsp90 as a capacitor for morphological evolution. *Nature*, 396(6709), 336–342.

Shorter, J., & Lindquist, S. (2005). Prions as adaptive conduits of memory and inheritance. *Nature Reviews Genetics*, 6(5), 435–450.

Taddei, F., Radman, M., Smith, B. T., Toupance, B., Gouyon, P. H., & Godelle, B. (1997). Role of mutator alleles in adaptive evolution. *Nature*, 387(6634), 700–702.

True, H. L., & Lindquist, S. L. (2000). A yeast prion provides a mechanism for genetic variation and phenotypic diversity. *Nature*, 407(6803), 477–483.

Waddington, C. H. (1942). Canalization of development and the inheritance of acquired characters. *Nature*, 150, 563–565.

Waddington, C. H. (1957). *The strategy of the genes.* George Allen & Unwin.

Wagner, G. P., & Altenberg, L. (1996). Perspective: complex adaptations and the evolution of evolvability. *Evolution*, 50(3), 967–976.

West-Eberhard, M. J. (2003). *Developmental plasticity and evolution.* Oxford University Press.

Wiser, M. J., Ribeck, N., & Lenski, R. E. (2013). Long-term dynamics of adaptation in asexual populations. *Science*, 342(6164), 1364–1367.
