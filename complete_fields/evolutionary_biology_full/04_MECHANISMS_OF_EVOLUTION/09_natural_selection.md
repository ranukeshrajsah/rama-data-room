---
domain_id: EV-III-009
title: Natural Selection
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mecha
keywords: [natural_selection, fitness, directional_selection, stabilizing_selection, balancing_selection, purifying_selection, McDonald-Kreitman]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/04_MECHANISMS_OF_EVOLUTION/09_natural_selection.md
document_type: document
last_reviewed: 2026-11-25
---

# Natural Selection

## Abstract

Natural selection is the differential reproduction of heritable variants: individuals (or genomes) that possess alleles conferring higher reproductive success in a given environment contribute more offspring, and allele frequencies change accordingly. Formalized by Darwin (1859) and given population-genetic foundations by Fisher (1930), Haldane (1932), and Wright (1931), selection is now understood as a change in allele frequency driven by viability, fecundity, mating success, or survival differences among genotypes. This chapter reviews the requirements for selection (variation, inheritance, differential reproductive success), the modes of selection (directional, stabilizing, disruptive, and balancing — the latter encompassing heterozygote advantage, frequency dependence, and density dependence), positive versus negative (purifying) selection, and selection acting on multiple traits under trade-offs. We introduce selection coefficients and fitness landscapes, describe methods for detecting selection in genomic data (the McDonald–Kreitman test, Fst outliers, genome scans), and examine the limits of adaptation: constraint, drift-selection balance, and the costs of adaptation. Selection is the only mechanism that produces adaptation; all others change allele frequencies without direction.

## Keywords

natural selection; fitness; heritability; directional/stabilizing/disruptive selection; balancing selection; purifying selection; selection coefficient; genomic scans

## 1. Foundations and Historical Development

### 1.1 From Darwin to population genetics

The concept of natural selection crystallized in Darwin's *On the Origin of Species* (Darwin 1859). Darwin's argument required only three observations: (i) populations produce more offspring than can survive; (ii) individuals vary; (iii) much of that variation is heritable. The inevitable consequence is that "heritable" variants associated with greater survival and reproduction increase in frequency — a "descent with modification" driven by a struggle for existence. Wallace (1858) independently formulated the same mechanism, and the joint Darwin–Wallace presentation at the Linnean Society remains the canonical co-discovery event.

What Darwin lacked was a theory of inheritance. The rediscovery of Mendelian genetics (de Vries 1901–1903) seemed briefly to contradict evolution, and the "biometricians versus Mendelians" controversy (e.g., Weldon, Pearson versus Bateson) was resolved only when population genetics provided the quantitative bridge. Fisher's *The Genetical Theory of Natural Selection* (Fisher 1930), Haldane's series of papers (Haldane 1924, 1932) and Wright's *Evolution in Mendelian Populations* (Wright 1931, 1932) showed mathematically that Mendelian segregation and continuous variation are compatible and that allele frequencies under selection follow predictable dynamics. This "modern synthesis" (Huxley 1942) placed selection within a genetic framework in which fitness becomes a function of genotype.

### 1.2 Requirements for selection to operate

Selection requires three conditions, formalized in most textbooks:

1. **Variation**: individuals within a population differ in a trait or trait complex.
2. **Heritability**: some of that variation is transmitted to offspring — it has a genetic component. Phenotypic variation that is purely environmental generates no evolutionary response (Falconer and Mackay 1996).
3. **Differential reproductive success**: the heritable variation is associated with differences in survival, mating, or fecundity in the prevailing environment.

If any condition fails — no variation, no inheritance, or no fitness differences — the trait cannot evolve by selection (though it may still evolve by drift or mutation). The breeder's equation, *R* = *h²S*, summarizes this logic: the response to selection *R* equals the heritability *h²* of the trait times the selection differential *S* (the covariance between trait value and relative fitness).

A subtler requirement is **variation among the units of selection**. Selection operates on whatever entities differ in fitness and reproduce with fidelity to their type. Genes, genotypes, individuals, kin groups, and (contentiously) groups can all be units of selection under the appropriate conditions (Hamilton 1964; Wilson 1975; Okasha 2006). Multilevel selection theory makes explicit that selection at one level can oppose selection at another; the "levels of selection" problem remains a live area [CONTESTED].

### 1.3 Direction of change and the fundamental theorem

Fisher's fundamental theorem of natural selection states that the rate of increase in mean fitness of a population equals the additive genetic variance in fitness at that moment (Fisher 1930). This is exact only under restrictive conditions — it does not imply that mean fitness always increases, because as allele frequencies change, the environment (including other loci) changes, and because fitness is measured relative to a reference. The theorem is best read as a statement about the immediate response to selection at a single time point, not a law guaranteeing monotonic progress (Grafen 2003; Ewens 1989).

## 2. Fitness and Reproductive Success

### 2.1 Absolute versus relative fitness

**Absolute fitness** *W* of a genotype is its expected contribution to the next generation: the product of survival to reproductive age and expected offspring number, averaged over the genotype's environment. **Relative fitness** *w* = *W*/*W̄* scales fitness by the population mean, so that *w̄* = 1 and fitness can be expressed as a deviation from 1. Most population-genetic models use relative fitness; the absolute scale matters only for questions about population growth rate.

Fitness is a property of genotype *in context*: the same allele can raise or lower fitness depending on the genetic background, the ecological environment, and the frequencies of competing genotypes (see §5). This context-dependence is why "fitness" is operationally defined as reproductive success in the current environment and period, not as an intrinsic property of a trait.

### 2.2 Measuring fitness

Empirically, fitness components are measured as viability (*v*), fecundity (*m*), mating success, and longevity. Lifetime reproductive success — often approximated by the number of surviving offspring produced per individual — is the usual composite measure (Clutton-Brock 1988). In wild populations, mark–recapture, parentage analysis (e.g., via microsatellites or SNP genotyping), and long-term demographic studies (e.g., the Soay sheep of St Kilda; Clutton-Brock and Pemberton 2004) provide estimates of individual fitness. A key methodological problem is that fitness components are often correlated and trade off: survival early in life may trade against fecundity later, and vice versa. Studies that measure only one component can misestimate selection gradients badly (Kingsolver et al. 2001).

### 2.3 Selection coefficients

For a biallelic locus with alleles *A* (frequency *p*) and *a* (frequency *q* = 1 − *p*), fitnesses are conventionally assigned *w_AA*, *w_Aa*, *w_aa*. After dividing by *w_aa*, one writes *w_AA* = 1 + *s*, *w_Aa* = 1 + *hs*, *w_aa* = 1, where *s* is the **selection coefficient** against *aa* and *h* is the **dominance coefficient** (*h* = 0: *A* fully dominant; *h* = 0.5: additive; *h* = 1: *A* fully recessive).

The per-generation change in allele frequency is approximately

Δ*p* ≈ *spq*[*p*(*h* + (1 − 2*h*)*q*) + *q*²(1 − *h*) ... ]

More precisely, with mean fitness *w̄* = *p²w_AA* + 2*pq* *w_Aa* + *q²w_aa*:

Δ*p* = *pq*(*p*(*w_AA* − *w_Aa*) + *q*(*w_Aa* − *w_aa*)) / *w̄*.

Small *s* (< 0.01) characterize most documented selection on standing variation; *s* values of order 0.1–1 occur during sweeps of strongly advantageous mutations (Hahn 2018). For additive fitness (*w_AA* = 1 + 2*s*, *w_Aa* = 1 + *s*, *w_aa* = 1), the deterministic dynamics are logistic-like: Δ*p* ≈ *spq* for rare alleles.

## 3. Modes of Selection on Quantitative Traits

Most traits are continuous and influenced by many loci. The effect of selection on the distribution of a trait is conventionally classified (Fisher 1930; Endler 1986):

### 3.1 Directional selection

Directional selection favors one extreme of the trait distribution, shifting the mean. Classic examples include Darwin's finch beak depth during droughts on Daphne Major, where large-beaked birds survived better because they could crack the hard seeds that remained (Grant and Grant 2002). Industrial melanism in *Biston betularia* (Kettlewell 1955) is the canonical case: dark moths were favored on soot-darkened trees. Directional selection can also act on behaviors and life-history traits.

### 3.2 Stabilizing selection

Stabilizing (or normalizing) selection favors intermediate values and reduces variance. Human birth weight is the textbook example: very small and very large infants have elevated mortality, so intermediate birth weights are favored (Karn and Penrose 1951). Stabilizing selection is pervasive in morphology because development is canalized; it maintains phenotypic optima but erodes additive variance, which is replenished by mutation and migration.

### 3.3 Disruptive selection

Disruptive (diversifying) selection favors both extremes over intermediates. The classic demonstration is Darwin's finches where intermediate beak sizes were disfavored when seed types were bimodally distributed (Grant and Grant 2002). Disruptive selection is one route to speciation if it is accompanied by assortative mating (Dieckmann and Doebeli 1999), though [CONTESTED] whether speciation by disruptive selection alone is common remains debated.

### 3.4 Correlational selection and multivariate selection

When two traits are genetically correlated, selection on one induces a correlated response in the other. Lande's (1979) multivariate breeder's equation, **Δz̄** = **Gβ**, gives the response vector: the additive genetic covariance matrix **G** times the selection gradient vector **β** (the partial regression of relative fitness on each trait). Because **G** is rarely diagonal, traits can evolve in directions of least genetic resistance, and standing genetic correlations can channel evolution along "lines of least resistance" (Schluter 1996). Sexual selection often imposes strong correlational selection between display traits and preferences (Lande 1981).

## 4. Balancing Selection

Balancing selection maintains polymorphism by opposing directional change. Its major mechanisms:

### 4.1 Heterozygote advantage (overdominance)

If the heterozygote has higher fitness than either homozygote (*w_Aa* > *w_AA*, *w_aa*), an equilibrium polymorphism is maintained. The textbook case is sickle-cell trait: *Hb^S* causes anemia in homozygotes but confers resistance to *Plasmodium falciparum* malaria in heterozygotes (Allison 1954). Heterozygote advantage is rare relative to other forms of balancing selection but real.

### 4.2 Frequency-dependent selection

Fitness depends on the frequency of competing types. **Negative frequency dependence** — rare types are favored — arises from predator search images (apostatic selection; Allen 1989), host–parasite coevolution (the Red Queen hypothesis; Van Valen 1973; Hamilton 1980), and rare-type advantage in sexual selection (rare male morphs in side-blotched lizards; Sinervo and Lively 1996). **Positive frequency dependence** — common types are favored — produces positive feedback, exemplified by banded morphs in *Cepaea* snails (favoring crypsis via apostatic learning reversed) and conformity in human cultural traits. Negative frequency dependence is the more common and better-documented evolutionary stabilizer of polymorphism.

### 4.3 Density-dependent selection

Fitness declines with population density (or rises with rarity). Resource competition makes fecundity and survival density-dependent; this is a near-universal feature of populations (Roughgarden 1971) and interacts with drift because effective population size tracks census size. At equilibrium densities, density dependence can maintain genetic variation that directional selection would otherwise erode — a form of balancing effect distinct from genotype-by-environment interactions (Levene 1953).

### 4.4 Spatially and temporally varying selection

When environments vary across space or time and gene flow is limited, different alleles are favored in different places or seasons, and migration prevents local fixation — a spatial mosaic of opposing selection. Temporally fluctuating selection (e.g., seed masting years favoring different beak sizes in Darwin's finches; Grant and Grant 2002) similarly maintains variation. This is arguably the most common real-world form of "balancing" because it does not require within-population heterozygote superiority [EMERGING as primary explanation for much observed polymorphism].

### 4.5 Other forms

Sexual selection can maintain polymorphism via negative frequency-dependent female preferences (Kirkpatrick and Ryan 1991); antagonistic pleiotropy across sexes can produce intralocus sexual conflict that maintains variation (Rice 1984); and mutation–selection balance at mutation–selection equilibrium produces a standing load of deleterious alleles (§6).

## 5. Positive versus Negative (Purifying) Selection

**Positive selection** favors a new or rare advantageous allele: *s* > 0 for the favored type, producing directional change. It leaves signatures of reduced diversity (selective sweeps), skewed site-frequency spectra, and elevated *dN/dS* in proteins (Hahn 2018; Nielsen 2005).

**Negative or purifying selection** removes deleterious alleles: most mutations are deleterious, and selection keeps them rare. The strength of purifying selection determines how efficiently selection can remove deleterious variation, quantified by *N_e s*. When *N_e s* >> 1, deleterious alleles are efficiently purged; when *N_e s* ≈ 1 or less, nearly-neutral alleles behave stochastically (see drift chapter). Purifying selection is the dominant force shaping genome evolution: the ratio of nonsynonymous to synonymous substitution rates (*ω* = *dN/dS*) is typically << 1 across most of the genome, with episodic *ω* > 1 on positively selected branches (Yang and Nielsen 2002).

The distinction matters because "selection" in genomic scans conflates both: positive sweeps and purifying constraint both produce low diversity, but with opposite interpretations. Methods like *dN/dS* specifically detect positive selection on proteins, while background selection (BGS; Charlesworth et al. 1993) and purifying selection reduce diversity genome-wide and must be modeled to avoid false positives.

## 6. Selection on Multiple Traits and Constraints

### 6.1 Trade-offs and antagonistic pleiotropy

A **trade-off** exists when improving fitness in one context or for one trait reduces fitness in another. Classic examples: energy allocation between reproduction and survival (Williams 1966); allocation to growth versus defense; male allocation to mating effort versus parental effort. Trade-offs are invoked to explain life-history variation (Stearns 1992) and the maintenance of genetic variation (mutation–selection balance can produce stable polymorphism if selection fluctuates, or if antagonistic pleiotropy maintains alleles with opposing effects in different environments — a mechanism for balancing selection; e.g., antagonistic pleiotropy across temperatures in *Drosophila*).

### 6.2 Genetic correlations and constraint

Because **G** is rarely diagonal, selection on one trait produces correlated responses in others — sometimes beneficial (facilitating adaptation) and sometimes harmful (constraint). "Lines of least resistance" (Schluter 1996) describe how evolution proceeds fastest along directions of high additive genetic variance. Constraint also arises from **developmental and physical limits**: beak depth cannot exceed biomechanical limits, metabolic rates have physiological ceilings, and morphological integration channels variation (Gould and Lewontin 1979's critique that many traits are "spandrels" — byproducts rather than adaptations — remains influential though [CONTESTED]).

### 6.3 Selection and changing environments

Selection is always relative to an environment that itself changes — seasonally, over decades (anthropogenic change), and over evolutionary time (coevolution, niche construction). Rapid environmental change can outpace adaptation: populations may evolve too slowly to track shifting optima, suffer extinction, or adapt via phenotypic plasticity first, with genetic assimilation following (West-Eberhard 2003; Price et al. 2003). The contemporary-evolution literature documents rapid adaptive responses to climate change, pollution, and harvest (e.g., fisheries-induced evolution; Darimont et al. 2009; Hendry et al. 2008), though the limits of such responses — and whether evolution can rescue populations fast enough — remain active research questions [EMERGING].

## 7. Detecting Selection in Genomic Data

### 7.1 The McDonald–Kreitman test

McDonald and Kreitman (1991) compare polymorphism within species to divergence between species at the same loci. The logic: under neutrality, the ratio of nonsynonymous to synonymous polymorphisms should equal the ratio of nonsynonymous to synonymous fixations/divergence. An excess of nonsynonymous divergence relative to polymorphism indicates adaptive protein evolution. The test statistic uses a 2×2 contingency table (synonymous/nonsynonymous × polymorphic/divergent) and is now extended to multiple populations and codon models (e.g., asymptotic MK; Murga-Moreno et al. 2019). The MK framework underlies most evidence that positive selection is pervasive in protein-coding genes.

### 7.2 Fst outliers and genome scans

**Fst** measures population differentiation: *F_st* = (*H_T* − *H_S*)/*H_T*, where *H_T* is expected heterozygosity in the total population and *H_S* the average within subpopulations (Wright 1949). Loci with unusually high *F_st* relative to the genome-wide distribution are candidate targets of **local adaptation** — divergent selection between environments — though drift, bottlenecks, and ascertainment bias can also produce outliers [CONTESTED in many empirical applications]. Outlier-detection methods (e.g., BayeScan, pcadapt, OutFLANK; Foll and Gaggiotti 2008; Lotterhos 2012) control false-positive rates using the neutral expectation of *F_st*.

### 7.3 Selective sweep signatures and *dN/dS*

A hard selective sweep reduces linked neutral diversity in a region around the selected site, producing a characteristic trough in nucleotide diversity (*π*) and skewed site-frequency spectra (negative Tajima's *D*). Sweep-detection methods (SweeD, SweepFinder; Pavlidis et al. 2013; Nielsen et al. 2005) scan genomes for such patterns. Soft sweeps from standing variation or recurrent mutation produce weaker, more complex signals. For proteins, *dN/dS* (or *ω*) estimates the ratio of nonsynonymous to synonymous substitution rates; *ω* > 1 indicates positive selection, *ω* < 1 purifying, *ω* ≈ 1 neutrality (Yang and Nielsen 2002). Branch-site and REL models detect episodic selection on specific lineages or sites.

### 7.4 Caveats

All these methods are confounded by demography (population size changes, bottlenecks, structure), recombination rate variation, background selection, and the joint effects of drift and selection. Robust inference requires explicit null models incorporating demography (e.g., ∂a∂i; Gutenkunst et al. 2009; fastsimcoal; Excoffier et al. 2013) and is an active area of methodological development [EMERGING].

## 8. Limits and Trade-offs of Adaptation

### 8.1 Constraint and evolutionary lag

Not all conceivable adaptations are reachable. Genetic variation may be absent (mutation–selection balance limits standing deleterious variation; beneficial mutations are rare), **G** may channel evolution along constrained paths, and pleiotropic effects can make otherwise-beneficial alleles costly. Evolutionary lag — the gap between current trait values and the current optimum — is common when environments change faster than selection can act, and can be measured as the response lag in quantitative-genetic models (Chevin 2013).

### 8.2 Costs of adaptation

Adaptation is not free. Alleles that increase fitness in one environment often decrease it in another (antagonistic pleiotropy); populations adapted to one niche can lose fitness in others (specialization cost; Fry 2003); and evolved resistance to one stressor can increase susceptibility to another (cross-resistance trade-offs; e.g., pesticide resistance in insects often carries fitness costs in pesticide-free environments — though costs erode under selection; Roush and McKenzie 1985; [CONTESTED] magnitude). Migration can swamp local adaptation (§ gene flow chapter).

### 8.3 Drift–selection balance

Selection is efficient only when *N_e s* is large. In small populations or for weakly selected alleles, drift dominates and allele frequencies random-walk, reducing the efficacy of adaptation. This is the central theme of the next chapter: the efficacy of selection is governed by the product *N_e s*, and below ~1, selection becomes nearly ineffective. Balancing selection can maintain variation, but the equilibrium diversity under mutation–selection–balance or drift–mutation–balance sets the raw material available to selection.

### 8.4 Is adaptation the rule or the exception?

Genomic data increasingly suggest that most molecular evolution is dominated by drift and purifying selection rather than positive selection: only a small fraction of amino-acid substitutions are adaptive (Eyre-Walker 2006; [CONTESTED] estimates range widely), though adaptive substitutions may contribute disproportionately to phenotypic divergence. The debate over how much of the genome and phenome is "adaptive" (the adaptationist program critique; Gould and Lewontin 1979) continues, now reframed in genomic terms [CONTESTED].

## References

- Allison, A. C. (1954). The sickle-cell trait and resistance to malaria. *British Medical Journal*, 1, 290–292.
- Allen, J. A. (1989). Mechanisms of predation may constrain the reproductive output of tropical birds. *Proceedings of the National Academy of Sciences USA*, 86, 743–746.
- Charlesworth, B., Morgan, M. T., and Charlesworth, D. (1993). The effect of deleterious mutations on neutral molecular variation. *Genetics*, 134, 1289–1303.
- Chevin, L.-M. (2013). Genetic drift, variable effective population size and evolution in changing environments. *Proceedings of the Royal Society B*, 280, 20131049.
- Clutton-Brock, T. H., and Pemberton, J. M. (2004). Soay sheep: Dynamics and selection in a free-living ungulate population. *Cambridge University Press*.
- Clutton-Brock, T. H. (1988). *Reproductive Success*. University of Chicago Press.
- Darwin, C. (1859). *On the Origin of Species*. John Murray.
- Darimont, C. T., et al. (2009). Human predators outpace the capacity of prey populations to adapt. *Science*, 326, 735–737.
- de Vries, H. (1901–1903). *Die Mutationstheorie*. Veit & Comp.
- Dieckmann, U., and Doebeli, M. (1999). On the origin of species by sympatric speciation. *Nature*, 400, 354–357.
- Endler, J. A. (1986). *Natural Selection in the Wild*. Princeton University Press.
- Ewens, W. J. (1989). *An Introduction to Mathematical Population Genetics*. Springer.
- Excoffier, L., et al. (2013). Robust demographic inference from genomic and SNP data. *PLoS Genetics*, 9, e1003905.
- Falconer, D. S., and Mackay, T. F. C. (1996). *Introduction to Quantitative Genetics* (4th ed.). Longman.
- Fisher, R. A. (1930). *The Genetical Theory of Natural Selection*. Clarendon Press.
- Foll, M., and Gaggiotti, O. E. (2008). A genome-scan method to identify selected loci appropriate for both dominant and codominant markers. *Genetics*, 180, 977–993.
- Fry, J. D. (2003). How does ecology affect the adaptation of Drosophila? *Trends in Ecology & Evolution*, 18, 472–480.
- Grafen, A. (2003). Fisher's fundamental theorem of natural selection. *Journal of Mathematical Biology*, 47, 145–158.
- Grant, P. R., and Grant, B. R. (2002). Unpredictable evolution in a 30-year study of Darwin's finches. *Science*, 296, 707–711.
- Gould, S. J., and Lewontin, R. C. (1979). The spandrels of San Marco and the Panglossian paradigm. *Proceedings of the Royal Society B*, 205, 581–598.
- Grant, P. R. and Grant, B. R. (1995). *Evolutionary Dynamics of a Natural Population: The Large Beak of Darwin's Finches*. Princeton University Press.
- Gutenkunst, R. N., et al. (2009). Inferring the joint demographic history of multiple populations from multidimensional SNP frequency data. *PLoS Genetics*, 5, e1000695.
- Haldane, J. B. S. (1924). A mathematical theory of natural and artificial selection. *Proceedings of the Cambridge Philosophical Society*, 23, 19–41.
- Haldane, J. B. S. (1932). A note on Fisher's theory of the correlation between relatives on the supposition of random mating. *Annals of Eugenics*, 6, 445–452.
- Hahn, M. W. (2018). Molecular population genetics. *Nature Reviews Genetics*, 19, 407–420.
- Hamilton, W. D. (1964). The genetical evolution of social behaviour I. *Journal of Theoretical Biology*, 7, 1–16.
- Hamilton, W. D. (1980). Sex versus non-sex versus parasite. *Oikos*, 35, 282–290.
- Hendry, A. P., et al. (2008). Human influences on rates of phenotypic change in wild animal populations. *Molecular Ecology*, 17, 20–29.
- Huxley, J. S. (1942). *Evolution: The Modern Synthesis*. Allen & Unwin.
- Karn, M. N., and Penrose, C. B. (1951). Birth weight and gestation time in relation to maternal age, parity and infant survival. *Annals of Eugenics*, 16, 147–164.
- Kettlewell, H. B. D. (1955). Selection experiments on industrial melanism in Lepidoptera. *Heredity*, 9, 323–342.
- Kirkpatrick, M., and Ryan, M. J. (1991). The evolution of mate choice and reproductive strategies. *Nature*, 350, 33–38.
- Kingsolver, J. G., et al. (2001). The strength of phenotypic selection in natural populations. *American Naturalist*, 157, 245–261.
- Lande, R. (1979). Quantitative genetic analysis of multivariate evolution. *Evolution*, 33, 402–416.
- Lande, R. (1981). Models of speciation by sexual selection on polygenic traits. *Proceedings of the National Academy of Sciences USA*, 78, 3721–3725.
- Levene, H. (1953). Genetic equilibrium when more than one ecological niche is available. *American Naturalist*, 87, 331–333.
- Lotterhos, K. E. (2012). The advantages and limitations of "outlier loci" approaches in landscape genomics. *Conservation Biology*, 26, 798–808.
- McDonald, J. H., and Kreitman, M. (1991). Adaptive protein evolution at the Adh locus in Drosophila. *Nature*, 351, 652–654.
- Murga-Moreno, J., et al. (2019). Testing for differences in selective constraints and adaptation along lineages. *Molecular Biology and Evolution*, 36, 1770–1787.
- Nielsen, R. (2005). Molecular signatures of natural selection. *Annual Review of Genetics*, 39, 197–218.
- Nielsen, R., et al. (2005). A scan for positively selected genes in the genomes of humans and chimpanzees. *PLoS Biology*, 3, e170.
- Okasha, S. (2006). *Evolution and the Levels of Selection*. Oxford University Press.
- Pavlidis, P., et al. (2013). SweeD: Likelihood-based detection of selective sweeps in whole genome data. *Bioinformatics*, 29, 1508–1512.
- Price, T. D., Qvarnström, A., and Irwin, D. E. (2003). The role of phenotypic plasticity in driving genetic evolution. *Proceedings of the Royal Society B*, 270, 1433–1440.
- Rice, W. R. (1984). Sex chromosomes and the evolution of sexual dimorphism. *Evolution*, 38, 735–742.
- Roush, R. T., and McKenzie, J. A. (1985). Ecological genetics of insecticide and acaricide resistance. *Annual Review of Entomology*, 30, 371–396.
- Roughgarden, J. (1971). *Theory of Population Genetics and Evolutionary Ecology*. Prentice-Hall.
- Schluter, D. (1996). Adaptive radiation along genetic lines of least resistance. *Evolution*, 50, 1766–1775.
- Sinervo, B., and Lively, C. M. (1996). The rock-paper-scissors game and the evolution of alternative male strategies. *Nature*, 380, 240–243.
- Stearns, S. C. (1992). *The Evolution of Life Histories*. Oxford University Press.
- Van Valen, L. (1973). A new evolutionary law. *Evolutionary Theory*, 1, 1–30.
- Wallace, A. R. (1858). On the tendency of varieties to depart indefinitely from the original type. *Journal of the Proceedings of the Linnean Society*, 3, 53–62.
- Weldon, W. F. R. (1901). *Mitscherlich's Law of the Chemical Correlation of Growth*. Biometrika.
- West-Eberhard, M. J. (2003). *Developmental Plasticity and Evolution*. Oxford University Press.
- Williams, G. C. (1966). *Adaptation and Natural Selection*. Princeton University Press.
- Wilson, D. S. (1975). A theory of group selection. *Proceedings of the National Academy of Sciences USA*, 72, 143–146.
- Wright, S. (1931). Evolution in Mendelian populations. *Genetics*, 16, 97–159.
- Wright, S. (1932). The roles of mutation, inbreeding, crossbreeding and selection in evolution. *Proceedings of the Sixth International Congress of Genetics*, 1, 356–366.
- Wright, S. (1949). *Adaptation and Selection*. In *Genetics, Paleontology, and Evolution*. Princeton University Press.
- Yang, Z., and Nielsen, R. (2002). Codon-substitution models for detecting molecular adaptation at individual sites along specific lineages. *Molecular Biology and Evolution*, 19, 908–917.
- Eyre-Walker, A. (2006). The genomic rate of adaptive evolution. *Trends in Ecology & Evolution*, 21, 569–575.
