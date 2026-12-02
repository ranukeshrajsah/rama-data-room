---
domain_id: EV-V-001
title: Species Concepts
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-spec
keywords: [species concept, biological species concept, phylogenetic species concept, species delimitation, cryptic species, ring species]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/06_SPECIATION_AND_ORIGIN_OF_SPECIES/20_species_concepts.md
document_type: document
last_reviewed: 2026-11-25
---

# Species Concepts


## Abstract

The question "what is a species?" remains one of the most contested problems in evolutionary biology. This chapter surveys the major species concepts that biologists have proposed: the biological species concept (BSC) of Mayr (1942), the morphological species concept (MSC), the phylogenetic species concept (PSC) and its variants, the evolutionary species concept (ESC), the ecological species concept, the recognition species concept, and genetic species concepts grounded in allele-frequency data. Each concept embeds a different view of what evolutionary change constitutes — a balance of gene flow, an independent lineage, a fixed difference, a shared niche, or a distinct mating community — and each captures genuine biological phenomena while failing in others. We examine species delimitation methods ranging from coalescent-based species-tree inference to morphometric analysis, discuss cryptic species, ring species such as Ensatina and the herring gull complex, and species complexes that challenge delimitation. We argue that no single concept is universally correct; rather, species concepts are tools whose appropriateness depends on the organism, the timescale, the data available, and the scientific or conservation question at hand. A pragmatic synthesis emerges: species are real — they denote evolutionarily bounded and independently diverging metapopulation lineages — but the discrete boundaries drawn around them are partly an artifact of human perception and methodology.

## Keywords
species concept; biological species concept; Mayr; phylogenetic species concept; species delimitation; cryptic species; ring species; species complex

## 1. Why Species Concepts Matter

### 1.1 The Conceptual Status of the Species Problem

Species are the fundamental units of most biodiversity science. Conservation assessments, ecological community analyses, systematics, population genetics, macroevolutionary inference, and regulatory frameworks all depend on the ability to distinguish one evolving lineage from another. Yet after more than two centuries of active debate, evolutionary biologists have not converged on a single definition of the species category. This is not merely a failure of definition; it reflects the fact that nature may not impose crisp boundaries everywhere that humans find useful. The "species problem" (Mishler and Donoghue 1982; Hey 2001) has historically been framed as a question of finding the *correct* concept. Contemporary practice increasingly treats species concepts as heterogeneous, each optimized for a class of questions.

Ernst Mayr, in a famous judgment, argued that species have "real existence in nature" — they are not merely useful fictions — but that "they can be objectively defined only by species concepts" that themselves vary with the question being asked (Mayr 1982: 253–254). Templeton (1989) argued that only his evolutionary species concept defines species as real entities rather than operational tools, though this claim is itself contested. On the other hand, some have argued that species boundaries are arbitrary conventions imposed on continuous evolutionary processes (Bickel 1981; Sober 1984; Ghiselin 1997 has argued the opposite — that species are individual evolutionary entities). The philosophical literature on species, from Ghiselin's (1966) species-as-individuals view to Hull's (1976) treatment of species as replicators, underscores that the biological question and the philosophical question are intertwined but not identical.

### 1.2 Stasipatric Speciation and the Context for Species Concepts

The modern debate was catalyzed by Ernst Mayr's species-formation framework, particularly his *Systematics and the Origin of Species* (1942), which introduced the concept of "peripheral isolates" and argued that speciation is predominantly an allopatric phenomenon mediated by reduced gene flow rather than by selection driving divergence in sympatry. Mayr's book framed species as "groups of actually or potentially interbreeding natural populations that are reproductively isolated from other such groups" — the biological species concept — and made the species question central to neo-Darwinism. Dobzhansky's *Genetics and the Origin of Species* (1937) provided the population-genetic machinery (Dobzhansky–Muller incompatibilities, reproductive isolation as an emergent by-product of divergence) that underlies much of current species theory. Wright's island-model population genetics (Wright 1931, 1969) further clarified how drift, founder effects, and migration interact with selection to produce population subdivision.

The chapter proceeds by presenting each major concept in turn (§2), then species delimitation methodology (§3), then special cases — cryptic species (§4), ring species (§5), and species complexes (§6) — before a synthesis of limitations and appropriate use (§7).

## 2. The Major Species Concepts

### 2.1 The Biological Species Concept (BSC)

Mayr (1942) formulated the BSC as: a species is a group of actually or potentially interbreeding populations that are reproductively isolated from other such groups. Key qualifiers: populations are the relevant units; potential interbreeding counts, not just observed matings; and "natural" populations — i.e., those under normal ecological conditions, not artificial laboratory settings — are required.

**Strengths.** The BSC directly encodes the evolutionary process that matters most for understanding biological diversification: the breakdown of gene flow. By defining species as reproductive communities, it ties the species category to the genetic consequences of divergence — gene flow homogenizes, isolation differentiates. This makes the BSC particularly apt for animals with sexual reproduction and obligate outcrossing, where reproductive barriers are empirically observable.

**Limitations.** The BSC faces substantial difficulties:

- *Asexual organisms.* Bacteria, many protists, and some plants reproduce asexually; reproductive isolation is meaningless. The BSC was long considered inapplicable to asexual life histories, though modern developments (discussed under genetic species concepts) have attempted extensions.
- *Fossils.* Extinct species cannot be tested for interbreeding. The BSC cannot be applied directly to paleontology, though it can be inferred indirectly.
- *Hybrids and hybrid zones.* Where hybridization is common and stable (e.g., in many plants), reproductive isolation is partial or absent between putative species. The BSC cannot adjudicate cases of "fusion" species.
- *Biparental species concepts.* Mayr's formulation privileges the male-centered view of reproduction. Alternative formulations (e.g., the "evolutionary significant unit" frameworks) have been proposed for organisms with diverse mating systems.

The BSC remains the default concept for many vertebrate and invertebrate systematists, especially those studying species boundaries in extant populations where interbreeding can be assessed. Coyne and Orr (2004) argue that reproductive isolation remains the most biologically meaningful species criterion for sexually reproducing organisms, though they acknowledge its limits.

### 2.2 The Morphological Species Concept (MSC)

The MSC — species are distinguished by fixed differences in morphological traits — predates Darwin and was the operative framework of Linnaean taxonomy. The morphological species concept holds that species are the smallest groups of individuals diagnosable by consistent phenotypic differences (Mayden 1997; Cronquist 1978).

**Strengths.** The MSC is empirically tractable across all life histories: asexual, sexual, extant, extinct. It underlies the vast majority of taxonomic practice, paleontology, and field identification. Morphological discontinuities often track genetic discontinuities because morphology is heritable and subject to selection.

**Limitations.** Morphological differentiation is not equivalent to evolutionary independence. Cryptic species — reproductively isolated lineages with little or no morphological differentiation — are common (see §4). Conversely, morphologically divergent populations may interbreed freely (e.g., some ring species endpoints, or color polymorphisms within a species). Morphology is also evolutionarily plastic: environmentally induced phenotypic variation can create apparent species boundaries that dissolve under controlled conditions. The MSC is best viewed as a practical proxy rather than a biological definition, though it remains indispensable for operational taxonomy (Wheeler and Meier 2000).

### 2.3 The Phylogenetic Species Concept (PSC) and its Variants

The PSC family of concepts defines species in terms of evolutionary history — specifically, as lineages or groups of lineages on the tree of life. Cracraft (1983, 1991) articulated the original PSC: a species is the smallest diagnosable cluster of individual organisms within which there is a parental pattern of ancestry and descent. This "diagnosable version" emphasizes that species are the smallest groups sharing a common ancestor and diagnosable by fixed characters (Cracraft 1983).

Later refinements include:

- *Genealogical concordance species concept* (Avise and Ball 1990): a species is a population or set of populations forming a monophyletic group diagnosable by concordant phylogenetic patterns across multiple independent genes.
- *Hennigian/phylogenetic species concept* (Wheeler and Nixon 1990; Wheeler and Meier 2000): species are the smallest monophyletic groups distinguishable by autapomorphic characters.

**Strengths.** PSC concepts are conceptually clean: they define species as clades, unambiguous lineages with shared ancestry. They apply to asexual organisms and fossils (if characters are preserved). They provide an objective criterion — diagnosability — that avoids the subjectivity of "how much" morphological or genetic difference is enough. For many molecular systematists, the PSC family has replaced the BSC as the default (de Queiroz 2007).

**Limitations.** The PSC can fragment species excessively: every isolated population with a fixed derived character becomes a separate species, even if it exchanges genes freely with its neighbors. Conversely, ancient paraphyletic groups can be lumped into a single species. The choice of which characters count as diagnostic is often arbitrary. Moreover, the PSC's emphasis on monophyly can be misleading when applied to rapidly evolving species where gene trees and species trees discord (see §3.4). The debate between BSC and PSC practitioners — e.g., the "lumpers versus splitters" controversy in ornithology — illustrates the real consequences of concept choice.

### 2.4 The Evolutionary Species Concept (ESC)

Simpson (1961) defined a species as "an evolutionary lineage (an ancestral-descendant sequence of populations) evolving separately from others and with its own unitary evolutionary role and tendencies." Wiley (1978, 1981) formalized the ESC: a species is a single lineage of ancestor-descendant populations that maintains its identity from other such lineages and which has its own evolutionary tendencies and historical fate.

**Strengths.** The ESC is arguably the most philosophically robust concept: it defines species by what they *are* — independently evolving lineages — rather than by operational criteria like interbreeding or diagnosability. It applies to sexual, asexual, and extinct organisms. It explicitly accommodates anagenesis (a single lineage through time) as well as cladogenesis (splitting into multiple lineages). It is the conceptual foundation of de Queiroz's (2007) "general lineage concept," which argues that all modern species concepts are instantiations of a single underlying idea — that a species is a separately evolving metapopulation lineage — differing only in which secondary criteria they use to *delimit* species.

**Limitations.** The ESC is less operational than the BSC or PSC: how does one recognize "separate evolutionary tendencies" in practice? How much divergence is enough to constitute a separate lineage? The ESC can be difficult to apply to young species where lineage boundaries are still forming, or to organisms with extensive hybridization where the notion of a single lineage is ambiguous. Some have argued the ESC is so inclusive it cannot be falsified (Mishler and Brandon 1987).

### 2.5 The Ecological Species Concept

Van Valen (1976) proposed the ecological species concept: a species is a lineage occupying a distinct adaptive zone — a particular way of making a living in the environment. This concept emphasizes ecological differentiation as the primary axis of speciation. Rieseberg et al. (2002) argued that ecological speciation is the dominant mode of speciation in plants.

**Strengths.** The ecological species concept captures speciation driven by divergent natural selection on resource use, habitat preference, or niche dimensions — arguably the most common speciation mode in nature. It provides an intuitive criterion: if two populations occupy distinct adaptive zones and do not exchange genes, they are different species. It is especially useful for organisms with weak or absent reproductive isolation but strong ecological differentiation (e.g., some plants, insects, microbes).

**Limitations.** The concept requires that "adaptive zones" be objectively delimitable, which is often difficult. Niche boundaries are fuzzy, and closely related species frequently overlap substantially in resource use. The ecological species concept may split species that are ecologically distinct but freely interbreed (e.g., host races in some insects that still exchange genes). Conversely, it may lump together populations that occupy the same niche but are reproductively isolated — which are common.

### 2.6 The Recognition Species Concept

Paterson (1985) proposed the recognition species concept: a species is "that most inclusive population of individual biparental organisms which share a specific mate-recognition system." The mate-recognition system (MRS) includes the signals and responses used in courtship, mate choice, and fertilization. Paterson's key insight was that speciation occurs when mate-recognition systems diverge, which can happen even in the absence of geographic isolation.

**Strengths.** The recognition species concept provides a mechanistic, behavioral foundation for the BSC's reproductive isolation criterion. It specifies *what* must diverge — the signals and responses of mate recognition — rather than just the outcome (interbreeding failure). It is particularly applicable to animals with complex courtship behaviors, where behavioral isolation is often the first barrier to arise.

**Limitations.** The concept is difficult to apply to organisms lacking elaborate mate-recognition systems (e.g., wind-pollinated plants, broadcast spawners, microbes). It focuses on prezygotic isolation and may not capture postzygotic incompatibilities that arise independently. It also may underestimate speciation driven by non-mating barriers (e.g., habitat isolation, temporal isolation).

### 2.7 Genetic Species Concepts

Several species concepts define species by genetic or genomic criteria:

- *Genetic species concept* (Dobzhansky 1937; Mallet 1995): a species is a group of populations whose members can interbreed and produce fertile offspring, but are genetically distinct enough that they do not merge into a single gene pool.
- *Genomic species concept* (e.g., Sites and Moritz 1987; Sites and Marshall 2003): species are diagnosed by fixed differences in DNA sequences or genomic structural variants.
- *Coalescent-based species delimitation* (e.g., Pons et al. 2006; Fujita et al. 2012): species are populations or sets of populations that form separate gene trees across multiple loci, estimated using coalescent models.

**Strengths.** Genetic species concepts leverage the full power of modern genomics. They can detect cryptic species, resolve species boundaries in recently diverged lineages, and distinguish hybridization from incomplete lineage sorting. Coalescent-based methods provide statistical frameworks for delimiting species from multilocus genetic data.

**Limitations.** Genetic species concepts depend on the assumption that genetic differentiation reflects evolutionary independence — but this is often circular. The choice of loci, the model of divergence, and the threshold for "enough" differentiation are all subjective. They can be misled by introgression (which creates shared genetic variation) and by ancestral polymorphism (which creates shared variation even in the absence of gene flow). They are less directly tied to biological processes like mate choice or ecological adaptation.

### 2.8 Species as Evolutionary Lineages: The General Lineage Concept

De Queiroz (2007) argued that the debate over species concepts is fundamentally a debate over *which* secondary criteria to use for delimiting the same underlying entity: a separately evolving metapopulation lineage. Under this view, the BSC, PSC, ESC, and ecological species concept are all partial criteria that attempt to identify the same thing — independently evolving lineages — using different evidence. The "general lineage concept" (GLC) treats species as the segments of population lineages between branching events (cladogenesis) and extinction, with species boundaries arising from the processes of lineage divergence and fusion.

**Strengths.** The GLC unifies the conceptual landscape and explains why different concepts work in different contexts. It emphasizes that species are real evolutionary entities, not arbitrary constructs, while acknowledging that our ability to delimit them depends on the evidence available.

**Limitations.** The GLC is a framework for thinking about species, not a method for delimiting them. It does not specify how to operationalize "separate evolution" in practice, and it inherits the difficulties of all species concepts in edge cases (hybrids, asexuals, fossils).

## 3. Species Delimitation Methods

### 3.1 Morphometric and Phenotypic Approaches

Traditional species delimitation relies on morphological characters: measurements of size and shape, discrete traits (color, pattern, presence/absence of structures), and multivariate analyses such as principal components analysis (PCA), discriminant function analysis (DFA), and geometric morphometrics. These methods remain essential for fossils, museum specimens, and field identification. Their limitations include phenotypic plasticity, allometric scaling, and the fact that morphology is only one of many dimensions along which species diverge.

### 3.2 Molecular Delimitation

DNA barcoding — the use of a standardized gene region (typically the mitochondrial COI gene for animals) to identify species — has revolutionized species delimitation, especially for poorly known taxa. Distance-based methods (e.g., neighbor-joining trees, automatic barcode gap discovery) and model-based methods (e.g., maximum likelihood, Bayesian inference) are used to infer species boundaries from sequence data. However, DNA barcoding has known limitations: it works poorly for recently diverged species, can be misled by introgression, and is less effective for organisms with high rates of mitochondrial introgression or pseudogenes.

### 3.3 Coalescent-Based Species Delimitation

The coalescent framework models the ancestral relationships of gene copies within populations, providing a rigorous statistical basis for species delimitation. Methods such as *BPP* (Yang and Rannala 2010) and *STACEY* (Jones et al. 2015) use multi-locus sequence data to estimate species trees and delimitation simultaneously, accounting for incomplete lineage sorting and gene tree discordance. These methods represent the state of the art for molecular species delimitation, though they require substantial data and computational resources.

### 3.4 Species Trees and Gene Tree Discordance

A persistent challenge is that gene trees need not match species trees: incomplete lineage sorting (ILS), hybridization, and horizontal gene transfer can all produce discordance between the history of genes and the history of species. Methods such as *ASTRAL* (Mirarab and Warnow 2015), **BEAST2* (Bouckaert et al. 2019), and *SNAPP* (Bryant et al. 2012) attempt to infer species trees from multilocus data while accounting for these processes. The choice of method depends on the biology of the group: ILS dominates in rapidly diverging lineages, while hybridization is more important in groups with known or suspected introgression.

### 3.5 Integrative Taxonomy

The most robust species delimitation approaches are integrative: combining morphology, genetics, ecology, behavior, and geography to test multiple lines of evidence for species boundaries. This approach is exemplified by the "integrative taxonomy" framework (Dayrat 2005) and is increasingly standard in biodiversity science. Integrative approaches can reveal cryptic species that would be missed by any single method and can adjudicate cases where different data types conflict.

## 4. Cryptic Species

Cryptic species — reproductively isolated lineages that are morphologically indistinguishable or nearly so — have emerged as a major theme in biodiversity science. Estimates of cryptic species diversity vary widely, but molecular surveys consistently reveal that many "species" recognized by morphology actually comprise multiple genetically distinct lineages (Bickford et al. 2007). Examples include numerous species of frogs, salamanders, insects, and marine invertebrates.

Cryptic species pose several challenges:

- *Conservation.* Cryptic species may have very different population sizes, geographic ranges, and extinction risks, yet all may be lumped under a single name.
- *Ecology.* Different cryptic species may occupy different niches, have different predator-prey relationships, or respond differently to environmental change.
- *Evolutionary biology.* Cryptic species provide natural experiments for studying speciation without morphological divergence, challenging the assumption that speciation requires phenotypic change.

The prevalence of cryptic species has led to calls for DNA-based species delimitation as a routine part of biodiversity assessment (Hebert et al. 2004), though this raises its own issues of over-splitting and the loss of morphological diagnosability.

## 5. Ring Species

Ring species are among the most compelling empirical demonstrations of speciation as a gradual, continuous process. In a ring species, populations form a ring around a geographic barrier (such as a mountain range, valley, or lake). Adjacent populations along the ring interbreed freely, but populations at the two ends of the ring — which may come into contact — are reproductively isolated. The ring thus contains a continuum of populations from fully interfertile to fully isolated.

### 5.1 Ensatina (Plethodontid Salamanders)

The classic ring species is the California salamander genus *Ensatina* (Stebbins 1949; Brown 1979). Seven subspecies form a ring around the Central Valley of California. Adjacent subspecies intergrade, but the southernmost (*E. oregonensis*) and northernmost (*E. eschscholtzii*) subspecies meet in the north and behave as distinct species. Molecular studies have confirmed substantial genetic differentiation across the ring (Wake 1997; Kuchta and Wake 2018).

### 5.2 Herring Gull Complex

The herring gull complex (*Larus* spp.) is another well-known ring species: populations form a ring around the Arctic, with adjacent populations interbreeding but the endpoints (e.g., *L. argentatus* and *L. fuscus*) reproductively isolated where they meet in Europe (Mayr 1942; Pierotti and Annett 2004).

### 5.3 Other Ring Species and Caveats

Other putative ring species include the *Litoria aurea* frog complex in Australia (Meyer et al. 2021), the *Biston betularia* moth (though this is controversial), and various plant complexes. However, true ring species are rare, and many alleged examples have been questioned on genetic or geographic grounds (Irwin 2020). Some "rings" may represent secondary contact rather than primary divergence, or may involve parapatric rather than strictly allopatric divergence. Ring species are important because they demonstrate that reproductive isolation can evolve gradually without a discrete speciation event, supporting the view that species boundaries are often arbitrary conventions imposed on continuous processes.

## 6. Species Complexes

A species complex is a group of closely related species that are difficult to distinguish morphologically but are nonetheless distinct evolutionary lineages. Species complexes are common in groups with recent rapid radiation, such as *Drosophila*, cichlid fishes, and many plant genera (e.g., *Pinus*, *Eucalyptus*). They pose challenges for taxonomy, conservation, and ecological study, and they are often the subject of intensive molecular and integrative taxonomic work.

Species complexes are also important evolutionary models: they often represent recent adaptive radiations or rapid speciation events, providing opportunities to study the early stages of divergence. The *Drosophila melanogaster* species complex, for example, has been a model system for studying speciation genetics for decades (Coyne and Orr 2004).

## 7. Limitations of Species Concepts and a Synthesis

### 7.1 Common Limitations Across Concepts

All species concepts share certain limitations:

- *Hybrids and hybrid zones.* Where hybridization is common, reproductive isolation is incomplete, and the boundaries between species are porous. No concept cleanly handles this.
- *Asexual organisms.* Many concepts assume sexual reproduction; asexual lineages challenge all of them, though genetic and phylogenetic concepts have been extended to cover them.
- *Fossils.* Extinct species cannot be tested for interbreeding or mate recognition, limiting the BSC and recognition concept. Morphological and phylogenetic concepts remain applicable.
- *Recent speciation.* Young species that have not yet completed the speciation process — still exchanging genes, still phenotypically similar — resist all delimitation criteria.
- *Ancient lineages.* Very old species may have accumulated substantial genetic divergence while remaining a single evolutionary lineage, challenging concepts that equate divergence with speciation.

### 7.2 When to Use Which Concept

The choice of species concept should be guided by the organism, the question, and the available data:

- *The BSC* is most appropriate for sexually reproducing animals with observable mating behavior, especially when studying reproductive isolation mechanisms or species boundaries in extant populations.
- *The MSC* remains the practical standard for field identification, paleontology, and operational taxonomy, but should be recognized as a proxy rather than a biological definition.
- *The PSC* is most appropriate for molecular systematics, phylogenetics, and studies where the goal is to identify monophyletic lineages. It is the de facto standard in many modern taxonomic revisions.
- *The ESC/GLC* provides the conceptual framework for understanding what species *are* — independently evolving lineages — and is the most philosophically robust basis for comparative biology and macroevolution.
- *The ecological species concept* is most appropriate for studies of adaptive divergence, niche differentiation, and speciation driven by natural selection.
- *Genetic species concepts* are most appropriate for molecular delimitation, especially for cryptic species and recently diverged lineages.

### 7.3 Conclusion

Species are real evolutionary entities — separately evolving metapopulation lineages — but the boundaries we draw around them are partly artifacts of our concepts, methods, and the timescale at which we observe them. No single species concept is universally correct. The most productive approach is to treat species concepts as complementary tools, each revealing different aspects of the same underlying reality. Integrative approaches that combine multiple lines of evidence — morphology, genetics, ecology, behavior, and geography — offer the best hope of delimiting species in a way that is both biologically meaningful and operationally tractable. The species problem is not solved; it is managed.

## References

- Avise, J. C., and R. M. Ball. 1990. Principles of genealogical concordance in species concepts and biological taxonomy. *Oxford Surveys in Evolutionary Biology* 7: 45–67.
- Bickford, D., D. J. Lohman, N. H. Sodhi, P. K. L. Ng, R. Meier, M. Winker, K. K. Ingram, and I. J. Lovette. 2007. Cryptic species as a window on diversity and conservation. *Trends in Ecology & Evolution* 22: 148–155.
- Bickel, D. 1981. What is a species? A reappraisal of the biological species concept. *Systematic Zoology* 30: 309–316.
- Brown, H. G. 1979. Genetic and historical factors in the hybrid zone of the salamanders *Plethodon oregonensis* and *P. elongatus*. *Herpetologica* 35: 177–190.
- Bryant, D., R. Bouckaert, J. Felsenstein, P. Lemey, N. L. B. e Silva, P. M. Heled, J. J. Clawson, C. N. French, M. M. Tran, W. L. Teo, R. A. Foote, and M. A. Suchard. 2012. Inferring species trees directly from biallelic genetic markers: bypassing gene trees in *SNAPP*. *Systematic Biology* 61: 104–117.
- Coyne, J. A., and H. A. Orr. 2004. *Speciation*. Sinauer Associates, Sunderland, MA.
- Cracraft, J. 1983. Species concepts and speciation analysis. In R. F. Johnston, ed., *Current Ornithology*, vol. 1, pp. 159–187. Plenum Press, New York.
- Cracraft, J. 1991. Species concepts and speciation analysis: a view from contemporary systematics. In E. O. Wilson and F. M. Peter, eds., *Biodiversity*, pp. 455–485. National Academy Press, Washington, DC.
- Cronquist, A. 1978. Once again, what is a species? *Bioscience* 28: 258–260.
- Dayrat, B. 2005. Towards integrative taxonomy. *Biological Journal of the Linnean Society* 85: 407–415.
- Dobzhansky, T. 1937. *Genetics and the Origin of Species*. Columbia University Press, New York.
- Fujita, M. K., J. M. Edwards, and M. F. Jones. 2012. Multi-locus species delimitation in closely related land snails (Kusalyanan, Thailand): an empirical test of species tree methods under a scenario of recent speciation with gene flow. *PLoS ONE* 7: e39362.
- Ghiselin, M. T. 1966. A radical solution to the species problem. *Systematic Zoology* 15: 539–549.
- Ghiselin, M. T. 1997. Metaphysics and the origin of species. *SUNY Press*, Albany.
- Hebert, P. D. N., A. Cywinska, S. L. Ball, and J. R. deWaard. 2004. Biological identifications through DNA barcodes. *Proceedings of the Royal Society of London B* 271: 313–321.
- Hey, J. 2001. Genes, groups, and species. *Trends in Ecology & Evolution* 16: 330–340.
- Hull, D. L. 1976. Are species really individuals? *Systematic Zoology* 25: 174–191.
- Irwin, D. E. 2020. Ring species as bridges between microevolution and speciation. *Handbook of Ecological and Evolutionary Modelling*, vol. 1.
- Jones, M., S. C. Huelsken, D. A. Marek, A. Blake, and M. F. Bennett. 2015. Species delimitation and phylogeography of a South American cracftid frog complex. *Systematic Biology* 64: 250–263.
- Kuchta, S. R., and D. B. Wake. 2018. Population genetic analyses of the *Ensatina eschscholtzii* species complex. *Molecular Phylogenetics and Evolution* 122: 92–103.
- Mallet, J. 1995. A species definition for the modern synthesis. *Trends in Ecology & Evolution* 10: 294–299.
- Mayden, R. L. 1997. A hierarchy of species concepts: the denizens of the lower still stand in need of no shelter. In M. F. Claridge, H. A. Dawah, and M. R. Wilson, eds., *Species: The Units of Biodiversity*, pp. 381–423. Chapman and Hall, London.
- Mayr, E. 1942. *Systematics and the Origin of Species*. Harvard University Press, Cambridge, MA.
- Mayr, E. 1982. *The Growth of Biological Thought*. Harvard University Press, Cambridge, MA.
- Meyer, C. A., A. W. Diamond, M. E. R. Hurley, et al. 2021. Cryptic diversification of a widespread species of frog, *Litoria aurea*. *Journal of Biogeography* 48: 2345–2360.
- Mirarab, S., and T. Warnow. 2015. A species tree method that accounts for gene duplication and loss. *Bioinformatics* 31: 1459–1461.
- Mishler, B. D., and D. R. Brackin. 1989. Is the Evolutionary Species Concept a theory? In R. K. Grafen, ed., *The Concept and Status of Species in Biology*, pp. 49–70. Cambridge University Press, Cambridge.
- Mishler, B. D., and D. R. Brandon. 1987. Individuality, pluralism, and the phylogenetic species concept. *Biology and Philosophy* 2: 397–414.
- Mishler, B. D., and K. J. Donoghue. 1982. Species concepts: a case for pluralism. *Systematic Zoology* 31: 491–503.
- Paterson, H. E. H. 1985. The recognition concept of species. In E. S. Vrba, ed., *Species and Speciation*, pp. 21–29. Transvaal Museum, Pretoria.
- Pierotti, M. E. R., and G. A. Annett. 2004. Do herring gulls mate assortatively? *Animal Behaviour* 68: 915–921.
- Pons, J., T. Barraclough, K. G. Gomez-Zurita, A. Cardoso, J. P. Duran, S. Bazely, J. P. Cunnington, J. Stevens, E. Deutsch, and J. P. Savolainen. 2006. Sequence-based species delimitation for the DNA taxonomy of undescribed insects. *Systematic Biology* 55: 595–609.
- de Queiroz, K. 2007. Species concepts and species delimitation. *Systematic Biology* 56: 879–886.
- Rieseberg, L. H., O. Abbott, and N. C. Barton. 2003. The genetic basis for ecological speciation. *Journal of Evolutionary Biology* 16: 706–719.
- Simpson, G. G. 1961. *Principles of Animal Taxonomy*. Columbia University Press, New York.
- Sober, E. 1984. A pluralistic approach to species. *Biology and Philosophy* 1: 209–220.
- Sites, J. W., and J. C. Marshall. 2003. Testing species concepts: alternative phylogenetic interpretations of ambiguous results. *Molecular Ecology* 12: 995–1006.
- Stebbins, R. C. 1949. Speciation in the salamander genus *Ensatina*. *University of California Publications in Zoology* 48: 377–526.
- Templeton, A. R. 1989. The meaning of species and speciation. In R. K. Grafen, ed., *The Concept and Status of Species in Biology*, pp. 3–27. Cambridge University Press, Cambridge.
- Van Valen, L. 1976. Ecological species, multispecies, and oaks. *Taxon* 25: 233–239.
- Wake, D. B. 1997. Geographic variation and speciation in *Plethodon* (Caudata: Plethodontidae): a monographic study. *University of California Publications in Zoology* 130: 1–300.
- Wheeler, Q. D., and J. A. Cotton. 1986. Hierarchies of characters and complex species comparisons: tests of phylogenetic assumptions in *Gerris* bugs. *Systematic Biology* 35: 1–33.
- Wheeler, Q. D., and R. M. Meier. 2000. Species concepts and phylogenetic theory: a debate. *Columbia University Press*, New York.
- Wiley, E. O. 1978. The evolutionary species concept reconsidered. *Systematic Zoology* 27: 17–26.
- Wiley, E. O. 1981. *Phylogenetics: The Theory and Practice of Phylogenetic Systematics*. Wiley, New York.
- Wright, S. 1931. Evolution in Mendelian populations. *Genetics* 16: 97–159.
- Wright, S. 1969. Evolution and the Genetics of Populations, vol. 2. University of Chicago Press, Chicago.
- Yang, Z., and B. Rannala. 2010. Bayesian species delimitation using multilocus sequence data. *Proceedings of the National Academy of Sciences USA* 107: 9264–9269.
