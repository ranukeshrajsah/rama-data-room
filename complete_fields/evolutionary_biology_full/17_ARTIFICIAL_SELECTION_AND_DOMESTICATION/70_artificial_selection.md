---
domain_id: EV-XVI-070
title: "Artificial Selection: Principles, Methods, and Limits"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-dom
keywords: [artificial selection, breeding, breeder's equation, quantitative genetics, domestication syndrome, genomic selection, inbreeding]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/17_ARTIFICIAL_SELECTION_AND_DOMESTICATION/70_artificial_selection.md
document_type: document
last_reviewed: 2026-11-25
---

# Artificial Selection: Principles, Methods, and Limits

## Abstract

Artificial selection is the deliberate or incidental application of selective pressure by humans on the genetic variation of another species, and it constitutes the most direct demonstration of evolution's response to selection. Since Darwin's codification of the breeder's craft in *On the Origin of Species* (Darwin 1859) and his systematic treatise on domestication (*The Variation of Animals and Plants under Domestication*, Darwin 1868), selective breeding has provided evolutionary biology with its laboratory for the natural world: the same population-genetic machinery that operates under natural selection — heritability, selection response, genetic correlation — governs it here, with the difference that the selecting agent is intentional and the selection differential can be measured precisely. This chapter reviews the historical origins of artificial selection in breeding practice, the quantitative-genetic foundations that predict response to selection (R = h²S and its multivariate extension), the contrasts among directional, stabilizing, and disruptive breeding strategies, the pervasive problem of inbreeding in closed breeding populations and its management, the recurring "domestication syndrome" of correlated traits, the industrial scale of artificial selection in plants, animals, and microorganisms, the transformation wrought by genomic selection and marker-assisted breeding, and the fundamental limits — genetic, physiological, and economic — that constrain continued response. Throughout, artificial selection is treated not merely as a practical technique but as the experimental analogue that validates and refines theory about adaptation in nature.

## Keywords

artificial selection, selective breeding, breeder's equation, quantitative genetics, heritability, inbreeding, domestication syndrome, marker-assisted selection, genomic selection, mutation-selection balance

## 1. Historical Origins of Artificial Selection

### 1.1 Domestication as the oldest evolutionary experiment

The human-directed modification of animal and plant gene pools predates any scientific understanding of it by millennia. The transition to agriculture — most plausibly in the Fertile Crescent between roughly 12,000 and 10,000 years before present, with independent centers in East Asia, Mesoamerica, the Andes, and Africa (Diamond 1997; Larson et al. 2014) — was in effect the first large-scale application of selective pressure to wild populations. Early cultivators did not understand genetics, but they understood phenotypes: they sowed seed preferentially from plants that produced more, larger, or more palatable yields; they caged and bred animals that were tamer, more productive, or easier to handle. Selection operated, often unconsciously, on exactly the traits that matter for evolution: heritable variation in fitness-relevant characters.

The products of this ancient breeding were profound. Wild maize (teosinte) produces a few kernels encased in a hard, nearly impenetrable glume and a tough rachis that shatters at maturity; domesticated maize produces a cob of hundreds of soft kernels that remain attached. That transformation — achieved over perhaps 9,000 years of cultivation in Mexico (Doebley 2004; Matsuoka et al. 2002) — represents perhaps the largest single change in plant phenotype ever produced by artificial selection. Similarly, wild wheat carries shattering spikelets suited to dispersal; cultivated wheat carries non-shattering spikes suited to harvest. In animals, selection on the wolf produced the dog, and selection on wild ungulates and fowl produced cattle, sheep, goats, pigs, and chickens with reduced aggression, altered growth, and novel coat colors and patterns.

### 1.2 Darwin and the scientific framing of artificial selection

Charles Darwin was uniquely positioned to recognize the significance of breeding because he was himself a pigeon fancier, a dog breeder, and a plant hybridizer before he was a naturalist theorist. In *On the Origin of Species* (1859), the chapter "Variation under Domestication" opened the argument for descent with modification by exhibiting, on the breeder's own terms, selection's power: "Man can act only on external and visible characters: nature cares nothing for appearances, except in so far as they may be useful to any being." The breeder's demonstrable ability to transform pigeon breeds — producing varieties as divergent as the pouter, the fantail, and the carrier, all descended from the rock dove — established that selection alone, acting on existing heritable variation, could generate enormous phenotypic change.

Darwin's later, more systematic treatment, *The Variation of Animals and Plants under Domestication* (1868), catalogued the inherited variations on which selection operates, distinguished "spontaneous" (mutation-driven) from "correlated" variation, and introduced the concept of *pangenesis* — his (now discarded) hypothesis for the inheritance of acquired characteristics — to explain how breeding could work at all. Though pangenesis failed, the book's empirical core was sound and its framing prescient: Darwin recognized that artificial and natural selection are the same process differing chiefly in the agent of selection and in the speed with which breeders could impose it. He wrote that "the power of selection, whether methodical or unconscious ... is so great in the long run" that it could produce "changes of the highest importance to the welfare of each being" (Darwin 1868). The breeder's craft thus became the template for the theory of natural selection: if humans could generate such change in centuries, nature, acting over geological time on every trait of every organism, could generate everything else.

Darwin's insight had a second, subtler consequence. The breeder's ability to select depends on *heritability* — the existence of transmissible differences between individuals. Selection is not magic; it works only on the fraction of phenotypic variation that is both heritable and favorable. This is precisely the insight that later quantitative genetics would formalize.

### 1.3 Mendelian and quantitative genetics: the machinery of response

The rediscovery of Mendel's laws in 1900 and the founding of population genetics by Fisher, Haldane, and Wright in the 1910s–1930s supplied the theory that turned breeding from an art into a science. Fisher's *The Genetical Theory of Natural Selection* (Fisher 1930) unified Darwinian selection with Mendelian inheritance and introduced the *fundamental theorem of natural selection*: the rate of increase in mean fitness equals the additive genetic variance in fitness. Lush's *Animal Breeding Plans* (Lush 1937) translated this theory into breeding practice, introducing concepts such as the heritability estimate, the selection index, and the breeding value — the additive genetic merit of an individual. The mid-century development of BLUP (best linear unbiased prediction) by Henderson and colleagues enabled the accurate prediction of breeding values from sparse records, revolutionizing dairy cattle breeding; progeny-testing schemes in dairy bulls, launched in the 1950s–60s, increased per-cow milk yield at rates far exceeding earlier mass selection.

By the end of the twentieth century, artificial selection had become a quantitative science: breeders no longer simply "picked the best," they estimated breeding values, predicted correlated responses, and managed inbreeding deliberately. The genomic era (Section 7) then transformed prediction once again.

## 2. Selective Breeding Methods

### 2.1 Mass selection

The oldest and simplest method, mass selection, consists of choosing as parents those individuals with the most favorable phenotypes — the fastest pigs, the heaviest wheat ears, the sweetest melons. It is effective when the trait is highly heritable and easily measured on the individual, and it remains the standard method for many crops (particularly self-pollinated species) and for traits measured in the field. Its limitation is that phenotypic superiority conflates breeding value with environmental deviation: an animal that is heavy because it ate well, or a plant that yielded well because it occupied a rich patch of soil, is not necessarily genetically superior. Mass selection captures only the fraction of selection differential transmitted through heritability.

### 2.2 Family-based and pedigree selection

Once pedigrees are recorded, breeders can select on family means, which averages out environmental noise. Selecting entire families, or selecting parents on the average performance of their relatives, increases the accuracy of breeding-value estimation at the cost of reducing effective population size (because family members share genes). This trade-off underlies the design of most modern breeding programs: accuracy versus diversity. Progeny testing — mating a candidate sire to many females and evaluating the offspring — provides the most accurate male evaluation in species with expensive males (cattle, sheep), and was the engine of the dairy cattle revolution.

### 2.3 Selection indices and multitrait selection

Most economically important traits are correlated. Selecting for rapid growth in pigs tends to increase fat deposition; selecting for milk yield tends to decrease fertility. The selection index (Hazel 1943), developed by Lush's student L. N. Hazel, combines multiple correlated traits into a single criterion weighted by their economic values and genetic parameters, maximizing aggregate genetic gain. Modern breeding programs routinely optimize indices over dozens of traits — growth, feed efficiency, meat quality, fertility, health, welfare — balancing antagonistic genetic correlations that constrain simultaneous improvement.

### 2.4 Within-family selection

Selecting the best individuals *within* families (rather than across families) is a method for slowing inbreeding while retaining selection pressure. Because family members share a quarter or more of their genes identical by descent, differences among them are mostly Mendelian sampling — within-family genetic variation that is less confounded by shared environment. Within-family selection sacrifices some accuracy (it ignores between-family differences) in exchange for slower inbreeding accumulation. This is now standard in many closed experimental and conservation breeding programs, and was shown by Robertson to be an effective tool for managing genetic diversity.

### 2.5 Marker-assisted and genomic selection

Marker-assisted selection (MAS) uses molecular markers linked to quantitative trait loci (QTL) to select individuals carrying favorable alleles, particularly valuable early in life, for traits measured late or destructively, or for introgressing specific alleles. Genomic selection (GS), introduced by Meuwissen, Hayes, and Goddard (2001), goes further: a "training" population is genotyped at thousands of markers and phenotyped; a statistical model estimates marker effects; then selection candidates are ranked by genomic estimated breeding values (GEBVs) without phenotypic records. GS has been transformative in dairy cattle (e.g., the widespread adoption of the 50K and later chip arrays, and whole-genome sequence-based prediction), pigs, and several crops, shortening generation intervals and increasing accuracy, especially for traits that are expensive or impossible to measure on the candidate itself. Chapter-level detail on GS methods appears in the genomics literature; the key point for artificial selection is that prediction accuracy — not measurement of the phenotype — became the binding constraint, and genomic information relaxes it.

## 3. Directional, Stabilizing, and Disruptive Selection in Breeding

Artificial selection can be imposed in three qualitative modes, paralleling the modes of natural selection but applied deliberately.

### 3.1 Directional selection

Directional breeding shifts the population mean along one axis — heavier carcass, earlier flowering, more extreme tail feathering. Response per generation is predicted by the breeder's equation, R = h²S, where S is the selection differential (mean of selected parents minus population mean) and h² is the narrow-sense heritability (the regression of offspring on parent, equal to additive genetic variance divided by phenotypic variance; Falconer & Mackay 1996). Directional selection is most effective on traits with high heritability and large phenotypic variance; it depletes additive genetic variance over time, and response asymptotes as favorable alleles fix.

### 3.2 Stabilizing selection

Stabilizing breeding selects *against* extremes, narrowing the distribution around an optimum — uniform egg size for grading, consistent processing quality, uniform plant height for mechanical harvest. It reduces variance rather than shifting the mean. In practice, stabilizing selection is rarely imposed alone; it typically emerges as a by-product of selecting for an optimum, or is explicitly applied to maintain uniformity in commercial products. It is the mirror image of directional selection and illustrates that artificial selection can act on variance as well as mean.

### 3.3 Disruptive selection

Disruptive breeding selects for both extremes simultaneously — very small and very large seeds, for example — often as a first step toward creating distinct lines, or in experiments on sympatric divergence. Because disruptive selection maintains or increases variance, it can, in principle, split a population into divergent groups if the trait is under threshold or frequency-dependent effects. It is less commonly used in commercial breeding than directional or stabilizing selection but is important in experimental evolution (e.g., divergent selection lines in *Drosophila* and mice) and in creating extremes for research.

### 3.4 Correlated response and selection limits

A breeder selects on one trait but the genome responds on all correlated traits. The correlated response in trait Y to selection on trait X is CR_Y = r_A h_X h_Y σ_PY S_X / σ_PX (the standard quantitative-genetic prediction, Falconer & Mackay 1996), where r_A is the genetic correlation. Antagonistic correlations — growth versus reproduction, yield versus stress tolerance — generate "correlated response costs" that constrain long-term gain. The asymptotic limit of selection is set by the exhaustion of additive genetic variance: as favorable alleles reach fixation, h² declines toward zero and response ceases. In practice, the limit is often reached earlier than predicted because of inbreeding depression, because mutation–selection balance replenishes deleterious alleles faster than selection removes them in large populations, and because the breeder's own economic constraints (Section 8) intervene.

## 4. Breeding for Specific Traits

### 4.1 Production traits

The dominant targets of commercial breeding are production traits: growth rate and feed conversion in livestock, milk yield and composition in dairy cattle, egg number and size in poultry, yield and quality in crops. These traits are typically polygenic, moderately heritable (h² ≈ 0.2–0.4 in many livestock traits; higher in some plant traits), and under intense directional selection. The cumulative response has been spectacular — modern broiler chickens reach market weight in roughly half the days required in 1950, and Holstein milk yield per cow has more than tripled since the mid-twentieth century — but the rate of gain has slowed in some traits as genetic variance is depleted and antagonistic correlations accumulate.

### 4.2 Quality and processing traits

Modern breeding increasingly targets traits invisible to the consumer's eye but critical to industry: meat tenderness and intramuscular fat, milk protein and fat percentages, wheat protein content and dough strength, fruit sugar and shelf life. These traits often have lower heritability and require expensive measurement (carcass evaluation, sensory panels, near-infrared spectroscopy), which is precisely where genomic selection and marker-assisted methods have the greatest marginal value.

### 4.3 Fitness, health, and welfare traits

There is growing emphasis on breeding for robustness rather than maximal output: disease resistance, heat tolerance, fertility, longevity, and animal welfare. These traits are often antagonistically correlated with production traits — the fast-growing broiler is more susceptible to leg disorders and ascites — and breeding programs now explicitly weight welfare and health in selection indices. This represents a shift from selecting purely for output to selecting for a balanced phenotype that is both productive and sustainable, a shift with direct evolutionary-ecological parallels to natural selection's trade-offs.

### 4.4 Novel and ornamental traits

Artificial selection is also used for traits with no obvious fitness value: flower color and form in ornamentals, feather patterns in poultry, body shape in dogs and pigeons, coat color in cats and rabbits. These traits are often controlled by few loci of large effect and are subject to intense stabilizing selection once a standard is fixed, or to disruptive selection when multiple distinct breeds are maintained. They demonstrate that selection can shape any heritable trait, including those that would be neutral or deleterious in nature.

## 5. Inbreeding in Breeding Populations

### 5.1 The inbreeding problem

Closed breeding populations — the norm in livestock, poultry, and most crop breeding programs — inevitably accumulate inbreeding because the effective population size (Ne) is small relative to the census size. Inbreeding raises homozygosity, which exposes recessive deleterious alleles to selection (inbreeding depression), reduces heterozygosity at loci under balancing selection, and erodes the additive genetic variance on which future response depends. The rate of inbreeding per generation in an idealized population is approximately ΔF ≈ 1/(2Ne); in real populations with unequal family sizes, selection, and nonrandom mating, the rate is higher. In elite livestock lines, inbreeding rates of 1–3% per generation are common — vastly exceeding the ~0.1% typical of natural populations — and cumulative inbreeding over decades can reach 20–30%.

### 5.2 Inbreeding depression and its management

Inbreeding depression — the reduction in mean fitness (fertility, viability, growth) with increasing homozygosity — has been documented across virtually all domestic species and many crops. Its magnitude depends on the history of purging (selection that removes deleterious recessives) and on the effective population size. Management strategies include: maximizing Ne by equalizing family contributions; rotational breeding and outcrossing to unrelated lines; genomic management to avoid matings that increase homozygosity at deleterious loci; crossbreeding or hybrid systems that exploit heterosis; and cryopreservation of semen, embryos, and seeds to preserve genetic diversity. Marker-assisted management can identify and avoid the most damaging deleterious alleles, effectively slowing the inbreeding clock.

### 5.3 Inbreeding and selection response

Inbreeding interacts with selection in two ways. First, it reduces the additive genetic variance available for selection, slowing response. Second, it increases the accuracy of breeding-value estimation in some contexts (because relatives share more genes) but decreases it in others (because the population becomes more homogeneous). The net effect is usually negative: inbreeding is the principal long-term constraint on sustained artificial selection, and its management is now a central concern of breeding program design.

## 6. The Domestication Syndrome

The "domestication syndrome" (or "domestication package") refers to a recurring constellation of traits that appear across independently domesticated plants and animals: reduced aggression and fearfulness (tameness), altered coat or seed color and pattern, floppy ears, shortened snouts, smaller brains (relative to body size), prolonged juvenile traits (neoteny), altered reproductive cycles, and changes in stress physiology. Belyaev's famous fox experiment (Belyaev 1979) demonstrated that selection for tameness alone — choosing only the least fearful foxes for breeding — produced, within a few dozen generations, not only tame animals but also the full domestication syndrome: floppy ears, piebald coats, curled tails, and altered reproductive timing. This established that the syndrome is not a set of independently selected traits but a correlated response to selection on behavior, likely mediated by the shared neural-hormonal pathways (the "tameness–stress" hypothesis involving the hypothalamic–pituitary–adrenal axis and the selection on the "fight-or-flight" response) that Belyaev and subsequent work (e.g., Trut 1999; Wilkins et al. 2014) have elaborated.

In plants, the syndrome includes loss of natural seed dispersal (non-shattering), loss of seed dormancy, uniform ripening, larger edible parts, and reduced defensive compounds. These traits are often pleiotropically linked — selection on one domestication trait drags others along — which is why the syndrome appears as a package rather than as independently assembled characters. Understanding the genetic architecture of the syndrome — which loci (e.g., the *WARFARER*/*OsLG1* shattering locus in rice, *PROG1* in maize) control which components — is a major focus of domestication genomics (see Chapter on domestication genomics).

## 7. Artificial Selection in Plants, Animals, and Microorganisms

### 7.1 Plants

Plant breeding is the most ancient and still the largest application of artificial selection. The major methods are: mass selection (predominant in self-pollinated crops like wheat and rice); pedigree selection in cross-pollinated species (maize, sunflower); hybrid breeding, which exploits heterosis by crossing inbred lines (dominant in maize, sorghum, and increasingly in rice and vegetables); mutation breeding, which uses radiation or chemicals to induce variation (used for hundreds of crop varieties, e.g., barley 'Golden Promise'); and modern genomic selection, which is rapidly displacing phenotypic selection in maize, wheat, and soybean. The Green Revolution of the 1960s–70s was a deliberate artificial-selection program for dwarf, high-yielding wheat and rice varieties (Borlaug's Norin 10 derivatives; IR8), demonstrating that selection on a few key traits could transform global food supply — at the cost of narrowing genetic diversity and increasing dependence on fertilizer and irrigation.

### 7.2 Animals

Livestock breeding follows the pedigree/progeny-test/BLUP paradigm described above. The most spectacular responses have been in poultry (broilers, layers) and pigs, where intense selection over ~50 generations has produced birds that grow to market weight in weeks rather than months. Cattle breeding has been transformed by progeny testing, genomic selection, and the widespread use of AI (artificial insemination), which allows a single elite bull to sire thousands of offspring and accelerates genetic gain enormously — but also concentrates genetic influence in a few sires, accelerating inbreeding. Aquaculture (salmon, tilapia, shrimp) is now among the fastest-growing breeding sectors, with selection intensities rivaling poultry.

### 7.3 Microorganisms

Artificial selection in microbes is the most rapid and experimentally tractable form. Laboratory evolution experiments — propagating *Escherichia coli*, yeast, or bacteriophage under controlled selective regimes — have demonstrated selection responses over hundreds or thousands of generations in real time (e.g., Lenski's long-term evolution experiment, ongoing since 1988). Industrial applications include selection of yeast strains for fermentation (wine, beer, bread), selection of bacterial strains for enzyme production, antibiotic resistance, and bioremediation, and directed evolution of enzymes and proteins for industrial catalysts. Microbial selection is so fast because generation times are minutes and population sizes are astronomical, making it the purest experimental demonstration of the breeder's equation operating at its theoretical limit.

## 8. Limits of Artificial Selection

### 8.1 Genetic limits

The fundamental limit is the depletion of additive genetic variance. As selection fixes favorable alleles, h² declines and response asymptotes. New variation arises only by mutation (slow, mostly deleterious) or by introgression from other populations (if available). The mutation–selection balance sets a floor: deleterious mutations are continually generated and removed by selection, maintaining a load of genetic damage that selection cannot eliminate. In large populations, mutation–selection balance allows selection to approach the theoretical optimum more closely; in small populations, drift overwhelms selection and the optimum is never reached.

### 8.2 Correlated-response costs

Selection on one trait produces correlated responses in all genetically correlated traits. These costs are often hidden until they become problems: the broiler's leg disorders, the dairy cow's reduced fertility, the high-yielding wheat's susceptibility to drought. Antagonistic pleiotropy — genes that benefit one trait while harming another — is a major constraint on sustained response. Breeding programs manage this through multitrait indices and by periodically reassessing economic weights, but the underlying genetic trade-offs cannot be eliminated, only balanced.

### 8.3 Physiological and developmental limits

Some traits have physiological ceilings: a chicken cannot grow infinitely fast without metabolic or skeletal failure; a wheat plant cannot partition infinitely more carbon to grain without sacrificing stress tolerance. These limits are not strictly genetic — they reflect developmental and physical constraints — but they bound the phenotypes that selection can produce. The "cost of selection" in the form of inbreeding depression and the accumulation of deleterious alleles further constrains response.

### 8.4 Economic and practical limits

Artificial selection is expensive. Phenotyping costs (measuring milk yield, carcass quality, stress tolerance) dominate breeding program budgets; genomic selection reduces but does not eliminate these costs. Generation intervals are fixed by biology; even with AI and embryo transfer, cattle have ~5-year generation intervals. The breeder's own selection intensity is limited by the number of candidates and the accuracy of prediction. And the market limits the value of further gain: once a trait reaches a level where consumers or processors cannot use further improvement, selection pressure on it relaxes. These economic limits are as real as the genetic ones and explain why selection response curves eventually flatten even when genetic variance remains.

## 9. Artificial Selection as a Window on Evolution

Artificial selection is not merely a practical technique; it is the controlled experiment that validates evolutionary theory. The breeder's equation — R = h²S — is the same equation that predicts response to natural selection, with S replaced by the selection differential imposed by the environment. The correlated responses, the inbreeding depression, the domestication syndrome, and the limits of response all mirror processes that operate in nature, albeit at different scales and speeds. Laboratory evolution experiments in microbes have confirmed that the same quantitative-genetic principles govern selection in real time. And the genomic revolution has shown that the same selective sweeps, the same signatures of selection, and the same candidate genes appear in both domesticated and wild populations adapting to new environments.

In this sense, artificial selection is the Rosetta Stone of evolutionary biology: it translates the abstract mathematics of population genetics into observable, measurable, repeatable change. Every breeding program is a test of the theory; every response curve is a measurement of heritability; every inbreeding depression is a demonstration of the cost of homozygosity; and every domestication syndrome is a reminder that selection, whether by human hand or by natural force, shapes organisms through the same genetic machinery. The breeder's craft, practiced for ten thousand years, remains the most direct empirical window we have into the process that produced all of life's diversity.

## 10. Synthesis and Future Directions

Artificial selection has progressed from an unconscious by-product of agriculture to a quantitative science integrated with genomics, and it now stands at the intersection of evolution, agriculture, and biotechnology. The breeder's equation remains the organizing principle, but its inputs — heritability, selection differential, genetic correlations — are now estimated from tens of thousands of markers rather than from pedigree records alone. Genomic selection has shortened generation intervals, increased accuracy, and enabled selection on traits that were previously unmeasurable. Yet the fundamental limits remain: genetic variance is finite, inbreeding accumulates, correlated responses constrain multitrait improvement, and economic realities bound the value of further gain.

Future directions include: integration of genomic selection with gene editing (CRISPR) to introduce novel alleles; selection for climate resilience and sustainability; the use of artificial selection to study evolution itself (e.g., experimental evolution in microbes and model organisms); and the extension of domestication concepts to new species (e.g., algae for biofuels, insects for food). Throughout, the lesson of artificial selection remains the same: selection is a powerful but bounded force, operating on the genetic variation that exists, constrained by the correlations and trade-offs that the genome imposes, and limited ultimately by the same population-genetic principles that govern all of evolution.

The breeder's equation — R = h²S — is thus not just a tool for agriculture; it is a statement about the nature of evolutionary change itself. Artificial selection shows us, in real time and under controlled conditions, exactly how much change a given amount of selection can produce, how fast, and at what cost. It is the proof that evolution is not a metaphor but a measurable, predictable, and repeatable process — one that humans have been harnessing for millennia and that we are only now beginning to understand in its full quantitative depth.

There is also a moral and ecological dimension to artificial selection that evolutionary biology cannot ignore. Every breeding program is a choice about which traits matter, which populations deserve preservation, and how much genetic diversity is worth the cost of slower gain. The narrow gene pools of modern livestock and crops — the product of a century of intense selection — are a warning that selection, even when successful, can be self-limiting. The history of artificial selection is thus not only a story of human ingenuity but also a story of the constraints that evolution imposes on our attempts to reshape life: the breeder can push, but cannot pull; can select, but cannot create; and can win battles, but must respect the genetic architecture that determines what is possible.
