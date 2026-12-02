---
title: Mendelian Inheritance in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: inheritance
topic: mendelian_inheritance_in_plants
document_type: foundations
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/inheritance/mendelian_inheritance_in_plants.md
---

Mendelian inheritance describes the transmission of traits controlled by discrete loci carried on chromosomes, where alleles segregate and assort independently according to the laws of segregation and independent assortment. These laws, derived by Gregor Mendel from crosses of the garden pea (*Pisum sativum*) in the 1860s, remain the logical foundation of eukaryotic genetics, including plants. Modern plant genetics has refined Mendel's rules — linkage, sex linkage, polyploidy, and cytoplasmic inheritance modify their predictions — but the core mechanism, that homologous chromosomes separate in meiosis and alleles at different loci assort independently, is unchanged (Griffiths et al., *Introduction to Genetic Analysis*).

## The experimental basis: Mendel's crosses

Mendel crossed true-breeding (homozygous) parents differing in single traits — seed shape (round vs. wrinkled), seed color (yellow vs. green), flower color (purple vs. white), pod shape, stem length, and flower position — and followed the offspring over multiple generations. His key observations and interpretations:

- **F1 uniformity.** Crossing round-seeded with wrinkled-seeded peas produced only round-seeded offspring. Mendel deduced that one allele (round) was *dominant* and the other (wrinkled) *recessive*.
- **F2 ratio.** Selfing F1 plants produced offspring in a consistent ~3:1 ratio of dominant to recessive phenotypes, implying that gametes carried only one allele each and that the two alleles segregated during gamete formation.
- **Reappearance of recessives.** The 1/4 recessive F2 plants were true-breeding when selfed, while the 3/4 dominant group could be either true-breeding or heterozygous — resolvable by testcrosses.

Mendel's numerical rigor — counting thousands of seeds rather than relying on qualitative impressions — is why his conclusions, rediscovered in 1900 by de Vries, Correns, and von Tschermak, were immediately persuasive.

## Chromosomal explanation of the laws

The chromosomal theory of inheritance (Sutton, Boveri) explains Mendel's laws mechanistically:

- **Law of segregation.** Homologous chromosomes — each carrying one allele of every locus — separate during anaphase I of meiosis, so each gamete receives exactly one allele. The 3:1 F2 ratio falls out of random fertilization among the four gamete types (R, r from each parent).
- **Law of independent assortment.** Loci on different chromosome pairs assort independently because orientation of each bivalent at metaphase I is random. A dihybrid (AaBb) therefore produces gametes in a 1:1:1:1 ratio and a 9:3:3:1 F2 phenotypic ratio. This independence holds only for loci on different chromosomes or far apart on the same chromosome (see `linkage_and_recombination.md`).

## Pedigrees and crosses in plant populations

Plant genetics uses the same formal vocabulary as animal genetics: **P** (parental), **F1** (first filial), **F2**, and **testcross** — a cross to a homozygous recessive individual that reveals an unknown genotype. Self-pollination is common in many species (see `mendelian_inheritance_in_plants` cross-references in `non_mendelian_inheritance.md` for exceptions). Useful plant-specific conventions:

- Because many crops are self-fertile, inbred lines (homozygous at most loci) are standard experimental material; an F2 population from two inbreds is a standard mapping population.
- Reciprocal crosses detect sex-linked and cytoplasmic effects: differences between ♀A × ♂B and ♀B × ♂A indicate non-Mendelian inheritance.
- In dioecious species (separate male and female plants, e.g., *Salix*, *Cannabis*, *Silene latifolia*) the sex chromosomes are usually heteromorphic (XY in males, XX in females) and follow sex-linked inheritance patterns described by Griffiths et al.

## Dominance is not universal

Mendel's dominant/recessive framework covers only part of allelic interaction. Other patterns common in plants include:

- **Incomplete dominance**: heterozygotes are phenotypically intermediate (e.g., flower color intensity in *Mirabilis jalapa* snapdragon-type crosses, *Antirrhinum*).
- **Codominance**: both alleles expressed (e.g., some seed-protein variants).
- **Multiple alleles**: more than two alleles segregate in a population (e.g., incompatibility loci *S* in *Brassica*, self-incompatibility systems).
- **Epistasis**: one locus masks another (e.g., 9:7 or 12:3:1:4 F2 ratios in pigment and seed traits).
- **Pleiotropy**: one gene affects several traits (e.g., *Arabidopsis* genes controlling flowering time often also affect architecture).

## Worked example: seed color in pea

The classic example, retold in every genetics text (Mendel 1866; Griffiths et al. 12th ed.): the Y/y locus controls cotyledon color. YY and Yy plants produce yellow seeds (yellow allele Y dominant); yy produces green seeds. A YY × yy cross gives all-Yy F1 (yellow). Selfing F1 gives 1 YY : 2 Yy : 1 yy genotypes — a 3:1 yellow:green phenotype ratio. The hidden 1:2:1 genotypic ratio is the signature of segregation and is now routinely scored directly at the DNA level rather than inferred from phenotype (see `quantitative_genetics.md` and `marker_assisted_selection.md`).

## Modern significance

Mendelian segregation is the statistical engine behind plant breeding: each locus segregates independently in gametes (subject to linkage), and selection acts on the resulting phenotypic distributions. The laws also underpin QTL mapping, where marker–trait associations are tested against expected segregation ratios, and the design of crosses for gene introgression (see `molecular_breeding.md`). Deviations from Mendelian ratios — distorted segregation — are common in wide crosses and polyploids and are actively studied because they reveal meiotic drive, selection on gametes, or genomic incompatibilities.

## Beyond the textbook ratios: complications in real plants

Mendel's clean ratios rarely appear exactly in practice, for several reasons:

- **Segregation distortion**: alleles do not always transmit at 50:50 — meiotic drive, gametophytic selection, and zygotic lethality skew ratios. In wide crosses and polyploids, distorted segregation is common and can mislead naive chi-square tests; geneticists test for distortion explicitly rather than assuming Mendelian ratios.
- **Environmental effects on penetrance**: some alleles show incomplete penetrance — the mutant phenotype appears only under certain conditions (temperature, light, nutrition). Penetrance estimates are environment-specific.
- **Expressivity**: even fully penetrant alleles vary in severity — a dwarf allele may produce plants 10–50% shorter depending on background and environment.
- **Epistasis**: gene interactions modify phenotypic ratios — a 9:3:3:1 dihybrid ratio becomes 9:7 or 12:3:1:4 when loci interact; failure to recognize epistasis leads to false rejection of simple models.
- **Polyploid segregation**: in autopolyploids, multiple homologous chromosomes segregate — gametes can carry 0, 1, 2, or more copies of an allele; segregation ratios are complex and depend on chromosome pairing (see `polyploidy_and_genome_duplication.md`).
- **Apomixis**: asexual seed production bypasses meiosis entirely — F1 hybrids are genetically fixed and do not segregate (see `population_genetics/plant_genetic_resources.md`).

## Historical context and modern relevance

Mendel's work was ignored for ~35 years because it lacked a mechanism — the chromosomal theory of inheritance (Sutton 1902, Boveri) provided it, and Morgan's *Drosophila* work confirmed linkage. In plants, the same logic applies: Mendel's laws are not approximations but exact consequences of chromosome segregation — deviations signal linkage, interaction, or non-Mendelian factors worth investigating. Modern plant genetics routinely verifies Mendelian expectations computationally: segregation distortion tests in mapping populations flag regions under selection or meiotic drive, and chi-square goodness-of-fit tests validate marker-trait associations in QTL mapping (see `linkage_and_recombination.md`, `quantitative_genetics.md`).

## References

- Mendel, G. (1866). "Versuche über Pflanzen-Hybriden." *Verhandlungen des naturforschenden Vereines in Brünn* 4: 3–47.
- Griffiths, A.J.F., Wessler, S.R., Carroll, S.B., Doebley, J. (2015). *Introduction to Genetic Analysis*, 11th ed. W.H. Freeman.
- Futuyma, D.J. (2013). *Evolution*, 3rd ed. Sinauer — chapters on Mendelian inheritance and quantitative genetics.
- Klug, W.S. et al. (2019). *Essentials of Genetics*, 12th ed. Pearson — plant examples throughout.
