---
title: Molecular Breeding
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: biotechnology
topic: molecular_breeding
document_type: method
biological_scale: population
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/biotechnology/molecular_breeding.md
---

Molecular breeding is the use of molecular markers and genomic tools to improve plant varieties more efficiently than conventional phenotype-based selection. It encompasses marker-assisted selection (MAS), marker-assisted backcrossing (MABC), genomic selection (GS), and genome editing — tools that accelerate breeding by selecting on genotype rather than (or in addition to) phenotype. Molecular breeding has transformed modern crop improvement (Collard & Mackill 2008; see `marker_assisted_selection.md`, `genomic_selection.md`).

## Why molecular breeding

Conventional breeding is limited by:

- **Long generation times**: many crops take years per generation.
- **Expensive phenotyping**: yield, quality, and stress tolerance require multi-environment trials.
- **Late-stage selection**: traits expressed late (e.g., yield) cannot be selected until maturity.
- **Linkage drag**: undesirable alleles linked to favorable ones resist recombination (see `linkage_and_recombination.md`).
- **Complex traits**: polygenic traits are hard to select for directly.

Molecular tools allow:

- **Early selection**: select seedlings for traits expressed later (e.g., disease resistance, quality).
- **Precision**: select for specific alleles rather than correlated phenotypes.
- **Efficiency**: screen thousands of lines cheaply; reduce field trial sizes.
- **Speed**: fewer generations needed; traits can be introgressed precisely.

## Marker-assisted selection (MAS)

Select individuals carrying favorable alleles at marker loci linked to target traits (see `marker_assisted_selection.md` for details). Applications:

- **Disease resistance**: R genes mapped and selected directly — e.g., rust resistance in wheat, blight resistance in potato.
- **Quality traits**: grain protein, oil content, cooking quality — select at seedling stage.
- **Abiotic stress**: drought, salt tolerance QTLs.
- **Male sterility/fertility**: CMS and restorer genes for hybrid seed production (see `cytoplasmic_inheritance.md`).

## Marker-assisted backcrossing (MABC)

Introgress a target allele from a donor into an elite recurrent parent:

1. Cross donor × recurrent parent.
2. Backcross F1 to recurrent parent.
3. In each backcross generation, select individuals carrying the target allele (foreground selection) AND the recurrent parent's genome (background selection with genome-wide markers).
4. After 4–6 backcrosses, recover >99% recurrent genome with the target allele — a near-isogenic line (NIL).

MABC is the standard for introgressing disease resistance and quality traits from wild relatives (see `plant_genetic_resources.md`).

## Genomic selection (GS)

Predict breeding values from genome-wide markers without identifying individual QTLs (see `genomic_selection.md` for details). GS is now standard in maize, wheat, and other major crops — it predicts complex traits (yield, drought tolerance) with high accuracy using thousands of markers.

## Gene editing in breeding

CRISPR/Cas9 introduces precise edits — knockouts of negative regulators, promoter edits for expression tuning, allele replacement (see `gene_editing_crispr_in_plants.md`). Advantages: no linkage drag, no foreign DNA (if marker-free), fast. Used for disease resistance (*MLO* in wheat/barley), yield (*Gn1a* in rice), and quality traits.

## Pyramiding and stacking

- **Gene pyramiding**: combining multiple resistance genes (e.g., multiple rust resistance genes in wheat) for durable resistance — MAS selects for each gene simultaneously.
- **Trait stacking**: combining multiple transgenes or edits in one variety — e.g., herbicide tolerance + insect resistance + disease resistance.

## Speed breeding

- Controlled environments (extended photoperiod, optimal temperature) accelerate generations — e.g., wheat can be bred 4–6 generations/year vs. 1–2 in field.
- Combined with GS and doubled haploids, speed breeding reduces variety development time from ~10 years to ~3–5.

## Doubled haploids (DH) and haploid induction

- DH lines are completely homozygous in one generation — produced by anther culture, ovule culture, or haploid induction crosses (see `plant_tissue_culture.md`).
- DH lines are ideal for QTL mapping, MAS, and GS — they eliminate heterozygosity instantly.
- Haploid inducers (e.g., *Zea mays* Stock 6) produce haploid embryos in vivo via paternal genome elimination.

## Challenges

- **Marker-trait linkage**: markers must be tightly linked to causal variants; recombination can separate them.
- **Genotype × environment**: marker effects may differ across environments; GS models must account for GxE.
- **Cost**: genotyping thousands of lines is expensive; costs declining rapidly.
- **Adoption**: molecular breeding requires infrastructure and expertise — access varies by country and institution.

## From markers to varieties: the breeding pipeline

Molecular breeding integrates into conventional breeding workflows:

1. **Population development**: create segregating populations (F2, RIL, DH, association panels) combining diverse parents.
2. **Phenotyping**: evaluate traits across environments — multi-location trials for GxE.
3. **Genotyping**: SNP arrays or sequencing generate marker data for all individuals.
4. **Association analysis**: GWAS or linkage mapping identifies marker-trait associations — QTLs or candidate genes.
5. **Model training**: for GS, train prediction models on the reference population.
6. **Selection**: apply MAS for known loci or GS for genome-wide prediction.
7. **Validation**: selected lines are tested in field trials across target environments.
8. **Variety release**: superior lines undergo DUS (distinctness, uniformity, stability) testing and registration.

## Speed breeding and rapid cycling

- **Speed breeding**: extended photoperiod (22 h light) and controlled temperature accelerate generations — wheat ~4–6 generations/year vs. 1–2 conventional.
- **Doubled haploids**: DH lines are homozygous instantly — eliminates 6–8 generations of inbreeding.
- **Combined**: speed breeding + DH + GS compresses variety development from ~10 years to ~3–5 years.
- **Limitations**: speed breeding may select for greenhouse-adapted rather than field-adapted traits — final validation must occur in target environments.

## References

- Collard, B.C.Y. & Mackill, D.J. (2008). "Marker-assisted selection: an approach for precision plant breeding in the twenty-first century." *Philosophical Transactions of the Royal Society B* 363: 557–572.
- Moore, S.S. et al. (2019). "The role of molecular breeding in developing climate-resilient crops." *Theoretical and Applied Genetics* 132: 3559–3584.
- Cobb, J.N. et al. (2019). "Speed breeding in major cereal crops." *Nature Plants* 5: 760–766.
- Bernardo, R. (2020). *Breeding for Quantitative Traits in Plants*, 3rd ed. Iowa State University Press.
- Huang, X. et al. (2015). "A map of rice genome variation reveals the origin of cultivated rice." *Nature* 490: 497–501.
