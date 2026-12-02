---
domain_id: EV-III-011
title: Gene Flow and Migration
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-mecha
keywords: [gene_flow, migration, dispersal, local_adaptation, hybrid_zone, introgression, species_boundaries]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/04_MECHANISMS_OF_EVOLUTION/11_gene_flow_and_migration.md
document_type: document
last_reviewed: 2026-11-25
---

# Gene Flow and Migration

## Abstract

Gene flow is the movement of alleles between populations through migration and reproduction; it is the third great force of microevolution, alongside mutation and drift, and the only force that introduces new alleles into a population rather than sorting existing ones. Migration — the physical movement of individuals — generates gene flow when migrants reproduce in the recipient population. The consequences of gene flow depend on its rate relative to selection and drift: high gene flow homogenizes populations and can swamp local adaptation, while low gene flow allows populations to differentiate. Gene flow is central to speciation (as a homogenizing force that must be overcome, or as a creative force through hybridization), local adaptation (where migration–selection balance maintains clines), and conservation (where translocation and assisted gene flow are management tools). Hybrid zones, introgression, and the porous species boundary are key consequences of ongoing gene flow. This chapter reviews the population-genetic theory of migration, its evolutionary effects, empirical evidence, and its role in speciation and species boundaries.

## Keywords

gene flow; migration; dispersal; local adaptation; migration-selection balance; hybrid zones; introgression; species boundaries

## 1. Foundations

### 1.1 Biological migration and dispersal

**Migration** in population genetics is the movement of individuals (or gametes) from one population to another that results in reproduction — i.e., the transfer of alleles. This is distinct from **dispersal**, which is the physical movement of individuals without necessarily implying reproduction; dispersal can be natal (leaving the birthplace), breeding, or post-breeding movement. Only dispersal that leads to successful reproduction contributes to gene flow. **Propagule dispersal** (movement of seeds, spores, larvae, pollen) can move genes without moving adult organisms, and **gamete dispersal** (pollen flow) can move alleles over distances far exceeding individual dispersal ranges.

Migration is quantified by the rate *m*: the proportion of individuals (or gametes) in a population that are immigrants from another population per generation. *m* ranges from 0 (complete isolation) to 1 (complete replacement). In most natural populations, *m* is very small — often 10⁻⁵ to 10⁻² per generation — but even tiny rates of gene flow can have large evolutionary effects because they introduce new genetic variation and homogenize populations over time.

### 1.2 The island model and stepping-stone model

Wright's **island model** (Wright 1931) assumes a set of demes of equal size *N*, each exchanging migrants with all others at rate *m*. The equilibrium *F_st* under drift–migration balance is

*F_st* = 1 / (4*N_e m* + 1)

for diploids (Wright 1951). This formula shows that differentiation is determined by the product *N_e m*: if *N_e m* >> 1, gene flow homogenizes populations (*F_st* → 0); if *N_e m* << 1, drift dominates and populations differentiate (*F_st* → 1). The island model is mathematically tractable but biologically unrealistic — real populations exchange migrants primarily with neighbors.

The **stepping-stone model** (Kimura and Weiss 1964) assumes migration only between adjacent demes, producing isolation-by-distance: genetic similarity decays with geographic distance. This is more realistic for many species and generates clinal patterns of variation rather than discrete clusters.

### 1.3 Gene flow versus dispersal: measuring connectivity

Dispersal is hard to measure directly; genetic estimates of gene flow (*N_e m*) are indirect and confounded by selection and drift. Direct methods include mark–recapture, radio-tracking, stable-isotope analysis (for natal origins), and parentage analysis. Genetic methods include *F_st*-based estimates, coalescent-based methods (e.g., Migrate-N; Beerli and Felsenstein 2001), and assignment tests. The discrepancy between dispersal and gene flow is important: a species may disperse widely but reproduce locally (e.g., marine larvae that settle far away but mate locally), or disperse little but achieve high gene flow through gametes (pollen).

## 2. Gene Flow Between Populations

### 2.1 Immigration and emigration

**Emigration** is the departure of individuals from a population; **immigration** is their arrival and incorporation into the recipient gene pool. From the perspective of a focal population, only immigration matters for its allele frequencies — but emigration affects the source population by removing individuals (and potentially selectively removing particular genotypes). Sex-biased dispersal is common: in many mammals, males disperse farther than females; in birds, the pattern is often reversed. Sex-biased dispersal affects the spatial structure of genetic variation and can be detected by comparing mitochondrial (maternally inherited) and Y-chromosome (paternally inherited) differentiation.

### 2.2 Propagule and gamete dispersal

Many organisms disperse primarily as propagules or gametes rather than as mobile adults. Plants disperse pollen and seeds; marine invertebrates disperse larvae; fungi disperse spores. Pollen flow can be enormous: wind-pollinated trees exchange genes over tens of kilometers, and insect-pollinated plants can achieve long-distance gene flow through pollinator movements. Seed dispersal is typically shorter-range but crucial for plant population connectivity. The contrast between pollen and seed dispersal creates characteristic patterns: chloroplast DNA (maternally inherited, via seeds) shows stronger population structure than nuclear DNA (which includes pollen flow) in many plants — the **cytonuclear disequilibrium** pattern.

### 2.3 Long-distance dispersal and colonization

Rare long-distance dispersal events can have outsized evolutionary effects: they can found new populations (founder effects), introduce novel alleles, and connect otherwise isolated populations. Birds and insects are particularly prone to long-distance dispersal (e.g., transoceanic dispersal of plants on drifting debris; insects blown across oceans). Long-distance dispersal is hard to observe directly but is inferred from genetic data: populations on remote islands often show genetic signatures of recent colonization from distant sources, and the "everything is everywhere" hypothesis for microbes posits that dispersal is not limiting for microbial distributions [CONTESTED].

## 3. Local Adaptation under Gene Flow

### 3.1 Migration–selection balance

When gene flow opposes local selection, the result is a **migration–selection balance**: immigrant alleles that are deleterious in the local environment are continually introduced and removed by selection. The equilibrium frequency of a locally deleterious allele depends on the ratio of migration rate *m* to selection coefficient *s*. If *m* > *s*, gene flow swamps selection and local adaptation cannot be maintained; if *m* < *s*, local adaptation persists despite gene flow.

The classic model is a cline in allele frequency across an environmental gradient. The width of the cline is determined by the balance of selection and gene flow: *w* ≈ √(*D*/*s*) for diffusion coefficient *D* (proportional to *m*), so stronger selection or weaker gene flow produces steeper clines. **Tension zones** — narrow regions where populations meet and hybridize — are maintained by a balance between dispersal and selection against hybrids (Bazykin 1969; Barton and Hewitt 1985).

### 3.2 Evidence for local adaptation

Local adaptation — populations being better adapted to their local environment than to other environments — is widespread. Evidence includes: (i) reciprocal transplants, where local populations outperform non-local ones (Kawecki and Ebert 2004); (ii) clines in traits correlated with environmental gradients (e.g., body size increasing with latitude, following Bergmann's rule); (iii) genomic signatures of selection at loci differentiated among populations (*F_st* outliers); and (iv) experimental evolution showing adaptation to local conditions. Classic examples include *Anthoxanthum odoratum* grass evolving heavy-metal tolerance on mine tailings (Antonovics and Bradshaw 1970), and stickleback fish adapting to freshwater versus marine environments (Schluter 1995).

### 3.3 The cost of gene flow

Gene flow can impose costs on locally adapted populations by introducing maladaptive alleles (**migration load** or **swamping**). If immigrants have lower fitness in the local environment, the population's mean fitness is reduced. However, gene flow also provides benefits: it introduces new genetic variation that selection can act upon, potentially facilitating adaptation to novel environments. The net effect depends on the balance of migration load versus genetic rescue. In the face of rapid environmental change, gene flow from populations adapted to the new environment may be crucial for persistence — the basis for **assisted gene flow** in conservation (Aitken and Whitlock 2013).

## 4. Genetic Homogenization

### 4.1 The homogenizing effect of gene flow

Gene flow opposes differentiation by making populations more similar genetically. The equilibrium *F_st* formula (*F_st* = 1/(4*N_e m* + 1)) quantifies this: even modest migration rates can maintain low differentiation. For example, *N_e* = 1000 and *m* = 0.001 gives *N_e m* = 1 and *F_st* ≈ 0.2; *m* = 0.01 gives *N_e m* = 10 and *F_st* ≈ 0.024 — nearly panmictic. This is why many widespread species show little genetic structure despite vast ranges.

### 4.2 Homogenization versus local adaptation

The tension between homogenization and local adaptation is central to understanding population structure. Gene flow homogenizes neutral variation but may not prevent adaptive differentiation if selection is strong enough. Genomic data increasingly show that many species have **genomic islands of differentiation** — small regions of the genome highly differentiated between populations, embedded in a background of low differentiation due to gene flow (Turner et al. 2005; Via and West 2008). These islands are candidate regions of local adaptation, where selection maintains divergence despite gene flow.

### 4.3 Panmixia and the limits of gene flow

At the extreme, if *m* is large enough, populations become panmictic — a single random-mating unit. Panmixia is rare in nature but approximated in some species (e.g., some seabirds, highly mobile insects). The transition from structured to panmictic is not abrupt: as *m* increases, *F_st* declines smoothly, and the spatial scale of genetic structure shrinks. Detecting the point at which populations become effectively panmictic is a practical question in conservation and management.

## 5. Migration–Selection Balance and Cline Theory

### 5.1 Cline shape and maintenance

A **cline** is a geographic gradient in allele frequency or trait value. Clines are maintained by the balance of selection and gene flow: selection favors different alleles in different environments, and gene flow spreads them. The shape of the cline depends on the nature of selection:

- **Step cline**: abrupt change at an environmental boundary (e.g., a river, a temperature gradient).
- **Linear cline**: gradual change across a broad gradient.
- **Tension zone**: narrow zone of hybridization where dispersal and selection balance.

The equilibrium cline width for a step environment with selection coefficient *s* and diffusion *D* is approximately *w* = √(*D*/*s*). Narrow clines indicate strong selection or weak gene flow; wide clines indicate weak selection or strong gene flow. Studying clines can reveal the strength of selection and the rate of gene flow (Barton 1979).

### 5.2 Primary and secondary contact

Clines can arise in two ways: **primary clines** form where populations diverge along an environmental gradient without prior isolation; **secondary clines** form where previously isolated populations come into contact and hybridize. Distinguishing these is important for understanding speciation: primary clines suggest divergence with gene flow (parapatric speciation), while secondary clines suggest allopatric divergence followed by secondary contact. Genetic data can distinguish them by the pattern of divergence across the genome: primary clines show gradual divergence across many loci, while secondary contact shows a few highly differentiated loci (genomic islands) against a background of low differentiation.

### 5.3 Tension zones and hybrid zones

**Tension zones** (Bazykin 1969; Barton and Hewitt 1985) are regions where two populations meet and produce hybrids that have lower fitness than either parental type. The zone is maintained by a balance: dispersal brings parental types into contact, and selection against hybrids keeps them apart. The width of the zone is determined by the balance of dispersal and selection against hybrids. Tension zones are a form of **reproductive isolation maintained by gene flow** — the populations are connected by gene flow but remain differentiated because hybrids are selected against.

## 6. Barriers to Gene Flow

### 6.1 Physical barriers

Geographic barriers — mountains, rivers, oceans, deserts — reduce or prevent dispersal. Physical barriers are not absolute: most species have some capacity for long-distance dispersal, and barriers that are absolute for one species may be permeable for another. The effectiveness of a barrier depends on the dispersal ability of the organism relative to the barrier's size. Rivers can be strong barriers for terrestrial species but corridors for aquatic ones; mountain ranges can be barriers for lowland species but corridors for highland species.

### 6.2 Ecological barriers

Habitat differences can reduce gene flow even without physical separation. If populations occupy different habitats (e.g., different host plants, different soil types, different elevations), immigrants from one habitat may have lower fitness in the other, reducing effective gene flow. Ecological barriers are often **extrinsic** — they arise from differences in the environment rather than intrinsic genetic incompatibilities. Host-associated differentiation in insects (e.g., apple maggot fly *Rhagoletis pomonella* shifting from hawthorn to apple; Feder et al. 1988) is a classic example of ecological barriers to gene flow.

### 6.3 Reproductive barriers

Reproductive barriers — prezygotic (mate choice, temporal isolation, mechanical isolation) and postzygotic (hybrid sterility, hybrid inviability) — reduce or prevent gene flow between populations even when they are sympatric. These are the components of **reproductive isolation** that define species. Reproductive barriers can be intrinsic (genetic incompatibilities) or extrinsic (ecological differences). The evolution of reproductive barriers is central to speciation (see speciation chapter).

### 6.4 Behavioral barriers

Behavioral isolation — differences in mating signals, mating preferences, or mating timing — can be a powerful barrier to gene flow. Examples include differences in bird song dialects, differences in pheromone signals in insects, and differences in flowering time in plants. Behavioral barriers can evolve rapidly and may precede genetic incompatibilities in the speciation process. Sexual selection can both promote and hinder gene flow: strong mate preferences can isolate populations, while weak preferences allow gene flow.

## 7. Hybrid Zones and Introgression

### 7.1 Hybrid zones

Where two differentiated populations meet and interbreed, a **hybrid zone** forms — a geographic region where hybrid individuals are found. Hybrid zones vary widely: some are narrow (tension zones), some are wide (clines), and some are stable over long periods. Classic examples include the *Bombina* toads in Europe (wide cline), the *Mus* mice in Europe (tension zone), and the *Cepaea* snails (tension zone). Hybrid zones are natural laboratories for studying speciation, selection, and the genetic basis of reproductive isolation.

### 7.2 Hybrid fitness and outcomes

Hybrid fitness determines the fate of a hybrid zone. If hybrids have higher fitness than either parental type (**hybrid vigor** or heterosis), the zone may expand and the populations may merge. If hybrids have lower fitness (**hybrid breakdown**), the zone is maintained as a tension zone. If hybrid fitness is intermediate, the zone may be stable. The genetic basis of hybrid fitness is complex: heterosis often results from masking of deleterious recessive alleles, while hybrid breakdown results from intrinsic incompatibilities (Dobzhansky–Muller incompatibilities) or extrinsic factors (ecological differences).

### 7.3 Introgression

**Introgression** is the transfer of alleles from one species into another through hybridization and backcrossing. Introgression can introduce adaptive alleles into a population (e.g., introgression of pesticide-resistance alleles in mosquitoes), or it can erode species boundaries. Genomic studies show that introgression is more common than previously thought: many species show evidence of historical or ongoing gene flow, challenging the view of species as completely isolated units [CONTESTED — the frequency and evolutionary significance of introgression is actively debated].

## 8. Historical and Ancient Gene Flow

### 8.1 Detecting ancient gene flow

Genomic data can detect gene flow that occurred hundreds of thousands to millions of years ago. Methods include the **D-statistic** (or *ABBA-BABA* test), which detects asymmetrical allele sharing between populations; **f4-ratio tests**, which estimate the proportion of the genome derived from one population; and **G-PhoCS**, **SMC++**, and other coalescent-based methods that model historical gene flow. These methods have revealed widespread ancient gene flow in many species, including between modern humans and Neanderthals/Denisovans (Green et al. 2010; Reich et al. 2010) and between many closely related species.

### 8.2 Ancient gene flow and speciation

Ancient gene flow complicates the inference of species phylogenies: gene trees may not match species trees if gene flow occurred after divergence. This is the **gene tree discordance** problem. Methods like *ABBA-BABA* can distinguish gene flow from incomplete lineage sorting (ILS), but distinguishing ancient gene flow from ILS is challenging and requires careful modeling [EMERGING].

### 8.3 Ghost introgression and extinct populations

Sometimes gene flow is detected from an extinct or unsampled population — **ghost introgression**. For example, evidence suggests that some modern human populations carry alleles from an extinct archaic population not represented in the fossil record (e.g., the "ghost" population contributing to West African ancestry; Lipson et al. 2020). Ghost introgression is detected when a population shows excess allele sharing with an unsampled lineage, inferred from patterns of genetic variation.

## 9. Gene Flow and Species Boundaries

### 9.1 The biological species concept and gene flow

Mayr's **biological species concept** defines species as groups of actually or potentially interbreeding populations that are reproductively isolated from other such groups. Under this concept, species boundaries are defined by the absence of gene flow. However, the discovery of widespread introgression has challenged this: many species exchange genes, and the boundary between species is often porous rather than absolute. This has led to alternative species concepts (phylogenetic, ecological, morphological) and to the recognition that species boundaries are often **fuzzy** or **porous** [CONTESTED — the definition of species and the role of gene flow in species boundaries remains debated].

### 9.2 Speciation with gene flow

Speciation can occur despite ongoing gene flow — **speciation with gene flow** — if selection is strong enough to maintain divergence against the homogenizing force of migration. This is the basis for **parapatric** and **sympatric** speciation: populations diverge while remaining in contact, maintained by strong divergent selection or assortative mating. Genomic studies show that many species pairs have regions of high divergence (genomic islands) embedded in a background of low divergence, consistent with speciation with gene flow (Feder et al. 2013; Seehausen 2004).

### 9.3 The speciation continuum

Species boundaries exist on a continuum: from complete isolation (no gene flow) through partial isolation (restricted gene flow) to complete panmixia (no boundaries). Most species pairs fall somewhere in between, with ongoing but limited gene flow. The position on this continuum depends on the balance of divergence (drift + selection) and gene flow. This continuum view has replaced the older dichotomy of "species" versus "populations" and is supported by genomic data showing a gradient of divergence across the tree of life.

### 9.4 Gene flow as creative force

Gene flow is not only a homogenizing force; it can also be creative. Introgression can introduce adaptive alleles that facilitate adaptation to new environments (e.g., introgression of cold-adapted alleles in fish; Hardy et al. 2018). Hybridization can generate novel phenotypes and genotypes that may be adaptive — the basis for **hybrid speciation** (Mallet 2007; Seehausen 2004). In plants, hybridization is a major source of new species (e.g., *Spartina* in Europe; Ayres et al. 2008). The role of gene flow in generating biodiversity is an active area of research [EMERGING].

## 10. Gene Flow in Conservation and Management

### 10.1 Assisted gene flow

In conservation, **assisted gene flow** (or genetic rescue) involves moving individuals or gametes between populations to increase genetic diversity or introduce adaptive alleles. This is used when populations are isolated and inbred, or when environmental change outpaces local adaptation. Assisted gene flow can increase fitness (genetic rescue) but can also introduce maladaptive alleles or disease. The decision to use assisted gene flow involves weighing the benefits of increased diversity against the risks of outbreeding depression and loss of local adaptation [EMERGING — optimal management strategies are actively researched].

### 10.2 Translocation and reintroduction

Translocation — moving individuals from one population to another — is a common conservation tool. It can be used to reintroduce species to their historical range, to augment declining populations, or to establish new populations. Translocation affects gene flow: it can connect isolated populations, introduce new alleles, or homogenize distinct populations. The genetic consequences of translocation depend on the source population's genetic distinctiveness and the recipient population's needs. Outbreeding depression (reduced fitness in hybrids) is a risk, particularly when populations are highly differentiated.

### 10.3 Managing connectivity

Landscape genetics uses genetic data to identify corridors and barriers to gene flow, informing conservation planning. Maintaining connectivity is important for allowing populations to adapt to environmental change and for preventing inbreeding depression in fragmented populations. However, connectivity can also spread disease, invasive species, and maladaptive alleles. The optimal level of connectivity depends on the species' biology and the conservation goals [EMERGING].

## 11. Gene Flow and Climate Change

### 11.1 Gene flow as a response to environmental change

Climate change is shifting species' ranges, creating new selection pressures, and altering habitat connectivity. Gene flow plays a complex role in responses to climate change. On one hand, gene flow can facilitate **range shifts** by providing genetic variation needed to adapt to new conditions; populations with high gene flow are more likely to track shifting climate envelopes. On the other hand, gene flow can **impede** adaptation by swamping locally adapted alleles, particularly if the environment is changing faster than selection can act.

### 11.2 Climate-driven hybridization

Climate change can bring previously isolated populations into contact, increasing hybridization and introgression. This is documented in plants (e.g., *Pinus* species in western North America; Mitton et al. 2016) and animals (e.g., fish species shifting ranges poleward). Hybridization can be adaptive (introducing alleles suited to new conditions) or maladaptive (producing less-fit hybrids), and its outcome depends on the balance of gene flow, selection, and the genetic architecture of adaptation.

### 11.3 Assisted gene flow as a management tool

In the face of rapid climate change, **assisted gene flow** — deliberately moving individuals or gametes from populations adapted to warmer/drier conditions to populations facing those conditions — is being considered as a conservation strategy (Aitken and Whitlock 2013). However, this is controversial: it risks introducing maladaptive alleles, disease, and disrupting local adaptation. The optimal strategy depends on the rate of climate change, the species' dispersal ability, and the genetic architecture of adaptation [EMERGING — no consensus on best practices].

### 11.4 Gene flow and extinction risk

Gene flow can reduce extinction risk by increasing genetic diversity and rescuing inbred populations. However, gene flow can also increase extinction risk by introducing disease, predators, or competitors, or by swamping locally adapted genotypes. The net effect is context-dependent and requires case-by-case assessment. In fragmented landscapes, restoring connectivity may be essential for long-term persistence, but in some cases, isolation may be protective.

## References

- Aitken, S. N., and Whitlock, M. C. (2013). Assisted gene flow conserves global biodiversity. *Proceedings of the National Academy of Sciences USA*, 110, 260–265.
- Antonovics, J., and Bradshaw, A. D. (1970). Evolution in closely adjacent plant populations. VIII. Clinal patterns at a mine boundary. *Heredity*, 25, 347–362.
- Ayres, D. R., et al. (2008). Spread of exotic cordgrasses and hybrids in the tidal waters of North America. *Biological Invasions*, 10, 765–782.
- Barton, N. H. (1979). The dynamics of hybrid zones. *Heredity*, 43, 341–359.
- Barton, N. H., and Hewitt, G. M. (1985). Analysis of hybrid zones. *Annual Review of Ecology and Systematics*, 16, 113–148.
- Bazykin, A. D. (1969). Hypothetical mechanisms of rapid evolution. *Genetika*, 5, 63–72.
- Beerli, P., and Felsenstein, J. (2001). Maximum likelihood estimation of a migration matrix and effective population sizes in n subpopulations by using a coalescent approach. *Proceedings of the National Academy of Sciences USA*, 98, 4563–4568.
- Feder, J. L., et al. (1988). Host fidelity is an effective prezygotic barrier between sympatric races of the apple maggot fly. *Proceedings of the National Academy of Sciences USA*, 85, 7418–7421.
- Feder, J. L., et al. (2013). Speciation in birds and other animals: Geographic variation, hybridization and multiple traits. *Philosophical Transactions of the Royal Society B*, 368, 20130474.
- Green, R. E., et al. (2010). A draft sequence of the Neandertal genome. *Science*, 328, 710–722.
- Hardy, N. A., et al. (2018). Plasticity in the transcriptional network regulates limb regeneration proficiency in mammals. *eLife*, 7, e30423.
- Kawecki, T. J., and Ebert, D. (2004). Conceptual issues in local adaptation. *Ecology Letters*, 7, 1225–1241.
- Kimura, M., and Weiss, G. H. (1964). The stepping stone model of population structure and the decrease of genetic correlation with distance. *Genetics*, 49, 561–576.
- Lipson, M., et al. (2020). Ancient West African foragers contributed to the ancestry of admixture in the Americas. *Current Biology*, 30, 3673–3680.
- Mallet, J. (2007). Hybrid speciation. *Nature*, 446, 279–283.
- Mayr, E. (1963). *Animal Species and Evolution*. Harvard University Press.
- Reich, D., et al. (2010). Genetic history of an archaic hominin group from Denisova Cave in Siberia. *Nature*, 468, 1053–1060.
- Schluter, D. (1995). Adaptive radiation in sticklebacks: Trade-offs in feeding performance and growth. *Evolution*, 49, 1402–1411.
- Seehausen, O. (2004). Hybridization and adaptive radiation. *Trends in Ecology & Evolution*, 19, 198–207.
- Turner, T. L., Hahn, M. W., and Nuzhdin, S. V. (2005). Genomic islands of speciation in *Drosophila*. *PLoS Biology*, 3, e285.
- Via, S., and West, J. (2008). The genetic mosaic nature of species boundaries. *Trends in Ecology & Evolution*, 23, 534–541.
- Wright, S. (1931). Evolution in Mendelian populations. *Genetics*, 16, 97–159.
- Wright, S. (1951). *Genetics of Populations*. In *Natural Selection and Adaptation*. Proceedings of the Ninth International Congress of Genetics.
