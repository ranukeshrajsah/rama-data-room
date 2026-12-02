---
title: DNA Barcoding and Molecular Identification
corpus_id: plants
domain: 02_taxonomy_and_systematics
subdomain: plant_identification
topic: dna_barcoding_and_molecular_identification
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: review
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/02_taxonomy_and_systematics/plant_identification/dna_barcoding_and_molecular_identification.md
---

**DNA barcoding** is the use of a short, standardized DNA sequence — the "barcode" — to identify an organism by comparison with a reference database. In plants, barcoding uses one or more of several standard markers (rbcL, matK, ITS, trnH-psbA) because no single marker resolves all plant species. Molecular identification extends barcoding to include phylogenetic placement, species delimitation, and detection of hybrids and cryptic species. This document describes the markers, methods, databases, and limitations of molecular plant identification; see `morphological_identification.md`, `identification_keys.md`, `herbarium_comparison_methods.md`, and `identification_uncertainty.md`.

## Standard Plant DNA Barcodes

The Consortium for the Barcode of Life (CBOL) Plant Working Group proposed a core set of markers:

- **rbcL** (ribulose-1,5-bisphosphate carboxylase/oxygenase large subunit): a chloroplast gene with conserved primers and moderate resolution; useful for family- and genus-level identification but often insufficient for species-level discrimination.
- **matK** (maturase K): a chloroplast gene with higher resolution than rbcL; the second core barcode recommended by CBOL.
- **ITS** (internal transcribed spacer of nuclear ribosomal DNA): a nuclear marker with high resolution at species level; widely used in plant barcoding despite challenges with paralogs and concerted evolution.
- **trnH-psbA**: a chloroplast intergenic spacer with universal primers and high variability; proposed as a supplementary barcode.

No single marker resolves all plant species; the standard recommendation is to use **rbcL + matK** as the core barcode, with **ITS** or **trnH-psbA** as supplements for species-level identification. Additional markers (e.g. ndhF, rpoB, atpF-atpH) are used for specific groups.

## How Barcoding Works

1. **Sample collection**: DNA is extracted from fresh, dried, or herbarium material — even old herbarium specimens can yield usable DNA.
2. **PCR amplification**: standard primers amplify the barcode region(s).
3. **Sequencing**: the amplified DNA is sequenced (Sanger or next-generation sequencing).
4. **Database comparison**: the sequence is compared against reference databases (GenBank, BOLD, custom databases) to find the closest match.
5. **Identification**: the closest match above a similarity threshold is the putative identification; phylogenetic analysis may be needed for species-level resolution.

## Reference Databases

- **BOLD Systems** (Barcode of Life Data System): a curated database of barcode sequences linked to voucher specimens and taxonomic identifications.
- **GenBank/NCBI**: the primary nucleotide sequence database; contains barcode sequences but with less curation than BOLD.
- **Custom databases**: regional or taxonomic databases (e.g. the Canadian DNA Barcode Library, the Chinese barcode database) may provide better coverage for local flora.
- **Herbarium-linked databases**: sequences linked to herbarium specimens (e.g. through iDigBio, GBIF) provide traceability.

## Applications

- **Species identification**: rapid identification of unknown specimens, including seeds, pollen, and fragments.
- **Cryptic species discovery**: molecular data reveal species boundaries invisible to morphology.
- **Hybrid detection**: molecular markers reveal hybrid origin and parentage.
- **Forensic and customs applications**: identification of timber, medicinal plants, and CITES-listed species.
- **Biodiversity assessment**: rapid surveys using environmental DNA or bulk samples.
- **Herbarium digitization**: molecular identification of herbarium specimens whose morphology is insufficient.

## Limitations

- **Database incompleteness**: reference databases cover a fraction of plant diversity; many species lack barcode sequences.
- **Marker resolution**: no single marker resolves all species; some groups (e.g. recently diverged species, apomictic complexes) are poorly resolved.
- **Hybridization and introgression**: hybrid species and introgressed populations complicate barcode identification.
- **Paralogs and pseudogenes**: nuclear markers like ITS can have paralogs or pseudogenes that produce misleading sequences.
- **Cost and expertise**: molecular identification requires laboratory facilities and expertise; not available in all field contexts.
- **Specimen quality**: degraded DNA (from old herbarium specimens or processed material) may fail to amplify.

## Integration with Morphology

Molecular identification is most powerful when combined with morphology:

- **Morphology-first**: use morphological characters to narrow to a candidate group, then confirm with DNA.
- **DNA-first**: use DNA to identify the specimen, then verify with morphology — discrepancies may indicate misidentification, hybridization, or new species.
- **Integrative taxonomy**: combine morphological, molecular, ecological, and geographical data for robust species delimitation — see `identification_uncertainty.md`.

## Barcoding in Practice

A typical barcoding workflow:

1. **Sample collection**: collect fresh, dried, or herbarium material — even old herbarium specimens can yield usable DNA.
2. **DNA extraction**: extract genomic DNA using standard protocols.
3. **PCR amplification**: amplify barcode region(s) using standard primers.
4. **Sequencing**: sequence the amplified DNA (Sanger or next-generation).
5. **Database comparison**: compare the sequence against BOLD, GenBank, or custom databases.
6. **Identification**: assign the identification based on the closest match and phylogenetic analysis.

For difficult identifications, multiple markers may be needed; phylogenetic analysis of multiple sequences provides more robust identification than single-marker BLAST searches.

## Barcoding Markers in Detail

The standard plant barcodes have different strengths:

- **rbcL**: conserved primers, moderate resolution — good for family/genus level.
- **matK**: higher resolution than rbcL — better for species level.
- **ITS**: high resolution — good for species level but challenges with paralogs.
- **trnH-psbA**: high variability — good for species level.

No single marker resolves all species; the standard recommendation is rbcL + matK with ITS or trnH-psbA as supplements.

## Molecular Identification Beyond Barcoding

Molecular identification extends beyond barcoding:

- **Phylogenetic placement**: placing specimens in a phylogenetic tree.
- **Species delimitation**: using molecular data to define species boundaries.
- **Hybrid detection**: identifying hybrids and introgressed populations.
- **Population genetics**: studying genetic diversity within and among populations.
- **Forensic applications**: identifying timber, medicinal plants, and CITES-listed species.

Molecular identification is a powerful tool but requires laboratory facilities and expertise; it complements rather than replaces morphological identification.

## DNA Barcoding and Conservation

DNA barcoding aids conservation:

- **Species identification**: rapid identification of unknown specimens.
- **Cryptic species**: revealing species boundaries invisible to morphology.
- **Forensic enforcement**: identifying CITES-listed species.
- **Biodiversity assessment**: rapid surveys using environmental DNA.

DNA barcoding is a powerful conservation tool; it enables rapid, accurate species identification.

## References

- CBOL Plant Working Group. "A DNA barcode for land plants." *PNAS* 106(31): 12794–12797, 2009.
- Hollingsworth, P. M., et al. "Choosing and using a plant DNA barcode." *PLoS ONE* 6(5): e19254, 2011.
- Kress, W. J., and Erickson, D. L. "DNA barcodes: genes, genomics, and bioinformatics." *PNAS* 105(8): 2761–2762, 2008.
- Chase, M. W., et al. "A proposal for a standardised protocol to barcode all land plants." *Botanical Journal of the Linnean Society* 164(3): 310–332, 2010.
- Hebert, P. D. N., et al. "Biological identifications through DNA barcodes." *Proc. R. Soc. B* 270(1512): 313–321, 2003.
