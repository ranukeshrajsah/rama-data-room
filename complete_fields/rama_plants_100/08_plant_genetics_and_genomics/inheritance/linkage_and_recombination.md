---
title: Linkage and Recombination in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: inheritance
topic: linkage_and_recombination
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/inheritance/linkage_and_recombination.md
---

Linkage describes the tendency of genes located on the same chromosome to be inherited together more often than predicted by Mendel's law of independent assortment. Recombination — the exchange of chromosome segments between homologs during meiosis — breaks up linkage and creates new allele combinations. Together, linkage and recombination determine the **genetic map** of a species: the order and relative distances of loci along chromosomes, measured in **centiMorgans (cM)**, where 1 cM corresponds to 1% recombination frequency (Griffiths et al., *Introduction to Genetic Analysis*; see `mendelian_inheritance_in_plants.md`).

## The mechanism of recombination

Recombination occurs during **prophase I of meiosis**, specifically during the pachytene stage of the first meiotic division:

1. **Synapsis**: homologous chromosomes pair along their length, forming a structure called a **bivalent** (tetrad), held together by the synaptonemal complex.
2. **Double-strand break formation**: the enzyme **SPO11** introduces programmed double-strand breaks in DNA.
3. **Homologous recombination**: breaks are repaired using the homologous chromosome as a template — the **Holliday junction** intermediates are resolved either by crossing over (exchanging flanking markers) or by non-crossover gene conversion.
4. **Chiasmata**: visible crossover points hold bivalents together until anaphase I.

Most recombination events are crossovers, but **gene conversion** — non-reciprocal transfer of small DNA segments — also occurs and is a major source of new mutations at recombination hotspots.

## Mapping functions and genetic distance

Recombination frequency between two loci ranges from 0 (complete linkage) to 50% (unlinked). Because double crossovers can restore parental combinations, observed recombination fraction underestimates true map distance at large separations; mapping functions (Haldane, Kosambi) correct this. One crossover per meiosis per chromosome arm is typical, but rates vary enormously among species, populations, sexes, and genomic regions.

- **Recombination hotspots**: in many plants, crossovers are concentrated in gene-rich, open-chromatin regions near telomeres and depleted in centromeric heterochromatin.
- **Recombination suppression**: large heterochromatic blocks, inversions, and sex chromosomes suppress recombination — explaining why Y-linked genes never recombine with X in species with heteromorphic sex chromosomes (see `non_mendelian_inheritance.md`).

## Linkage groups and linkage maps

All loci on one chromosome form a **linkage group**. A **linkage map** orders loci within a group and measures distances. Historically built from recombination frequencies in testcrosses (two-point, three-point crosses), maps are now constructed from molecular markers — SNPs, SSRs, RFLPs — in segregating populations (see `marker_assisted_selection.md`).

- **Two-point cross**: measures recombination fraction between two loci.
- **Three-point cross**: reveals order and detects double crossovers.
- **Backcross vs. F2 designs**: backcrosses (heterozygote × homozygous recessive) directly reveal gamete types and are preferred for mapping.

## Linkage disequilibrium (LD)

**Linkage disequilibrium** is the non-random association of alleles at different loci in a population — the statistical signature of recent linkage without sufficient recombination to break it up. LD is measured by statistics such as *r*² and *D'*:

- High LD occurs in recently bottlenecked populations, selfing species, and regions of suppressed recombination (e.g., near centromeres).
- LD decay — the decline of LD with physical distance — determines the resolution of **genome-wide association studies (GWAS)**: traits map to narrow intervals only where LD has decayed sufficiently (see `quantitative_genetics.md`, `multi_omics_integration.md`).
- In outcrossing crops with large effective population sizes, LD decays quickly, giving high resolution but requiring very large sample sizes.

## Recombination in plant breeding

Recombination is both a tool and a constraint in breeding:

- **Breaking linkage drag**: undesirable alleles linked to favorable ones (e.g., from wild relatives) can be removed only by recombination; tightly linked blocks resist this, motivating marker-assisted introgression (see `molecular_breeding.md`).
- **Creating variation**: each meiosis generates new allele combinations — the raw material for selection.
- **Controlling recombination**: breeders can manipulate recombination frequency (e.g., by choosing parents with high/low recombination rates, or via *Arabidopsis* mutants like *recq4* that increase crossovers) to accelerate or slow allele shuffling.

## Exceptions and special cases

- **Inversions**: heterozygous inversions suppress recombination within the inverted segment because crossovers produce unbalanced gametes — a mechanism of reproductive isolation between populations.
- **Translocations**: reciprocal chromosome exchanges produce partial sterility and altered linkage groups.
- **Aneuploids and polyploids**: in autopolyploids (e.g., many *Potato*, *Fragaria*), pairing is less precise, so double reduction produces gametes with duplicated alleles and altered segregation ratios (see `polyploidy_and_genome_duplication.md`).

## Recombination rate variation and its consequences

Recombination is not uniform — it varies across the genome, among individuals, and between species:

- **Genomic variation**: recombination concentrates in gene-rich, open-chromatin regions (recombination hotspots) and is suppressed in centromeric heterochromatin, pericentromeric regions, and around inversions. In *Arabidopsis*, crossover number is ~7 per meiosis; in maize ~20–25; in wheat (hexaploid) higher still.
- **Sex differences**: in many species, recombination rates differ between male and female meiosis — mapping populations from reciprocal crosses can reveal sex-specific recombination.
- **Environmental effects**: temperature and stress can alter crossover frequency and distribution — heat stress during meiosis increases recombination in some species.
- **Genetic control**: recombination rate is heritable — quantitative loci (helicase, synaptonemal complex genes) control it; breeders can select for high-recombination parents to accelerate allele shuffling.
- **Hotspot turnover**: recombination hotspots evolve rapidly — PRDM9-like factors (where identified in plants) and chromatin accessibility determine hotspot positions; hotspots are not conserved across species.

## Linkage drag in breeding practice

Linkage drag — the persistence of undesirable alleles linked to favorable ones — is a central practical problem:

- When a favorable allele is introgressed from a wild relative, linked deleterious alleles come along; breaking them requires recombination, which is slow for tightly linked loci.
- Strategies to mitigate: large backcross populations to find rare recombinants, induced recombination (e.g., CRISPR-mediated or radiation-induced), and genomic selection to select for minimal donor background (see `molecular_breeding.md`).
- Inversions suppress recombination over large regions — introgressing traits from within inversions is particularly difficult.

## References

- Griffiths, A.J.F. et al. (2015). *Introduction to Genetic Analysis*, 11th ed. W.H. Freeman — chapters on linkage, recombination, mapping.
- Klug, W.S. et al. (2019). *Essentials of Genetics*, 12th ed. Pearson.
- Hartl, D.L. & Clark, A.G. (2007). *Principles of Population Genetics*, 4th ed. Sinauer — LD, mapping populations.
- Mercer, T.R. & Hughes, J.M. (2012). "Recombination hotspots and plant genome evolution." In *Plant Genome Diversity* (2 vols.), Wiley-Blackwell.
- Sherman, J.D. & Stack, S.M. (1995). "Cytogenetics of recombination." In *Genome Mapping in Plants* — classic review of plant meiosis.
