---
title: Transcription and RNA Processing in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: molecular_biology
topic: transcription_and_rna_processing
document_type: foundations
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/molecular_biology/transcription_and_rna_processing.md
---

Transcription in plants converts genomic DNA into RNA through three nuclear RNA polymerases — Pol I (rRNAs), Pol II (mRNAs and most ncRNAs), and Pol III (tRNAs, 5S rRNA, small RNAs) — followed by extensive processing: 5′ capping, splicing, 3′ polyadenylation, and editing. Plant-specific features include alternative splicing, RNA editing in organelles, and regulatory layers involving chromatin state and noncoding RNAs (Buchanan et al.; Rhoads & Fedoroff, *Model Systems in Plant Biology*).

## RNA polymerases and promoters

- **Pol II** transcribes protein-coding genes and most regulatory RNAs. Promoters contain the **TATA box** (~−25 bp upstream of transcription start) and upstream elements; the **TBP–TAF** complex assembles at the core promoter. Plants also have **TATA-less promoters** common in housekeeping genes.
- **Pol I** transcribes the 45S rRNA precursor (18S–5.8S–25S) in the nucleolus; the **UBF** transcription factor binds the upstream control element (UCE).
- **Pol III** transcribes tRNAs, 5S rRNA, and U6 snRNA using internal promoter elements (Box A, Box B for tRNA; A-box, C-box for 5S).

## Transcription initiation and elongation

Pol II initiation requires **general transcription factors** (TFIIA–H) and gene-specific **transcription factors** (activators/repressors) binding cis-regulatory elements. Plants have unusually large families of transcription factors — over 2,000 in *Arabidopsis* (~10% of genes) — organized into families such as MYB, bHLH, MADS-box, AP2/ERF, WRKY, NAC, and bZIP. MADS-box factors are especially important in plant development (e.g., *AGAMOUS* in flower identity, *SEPALLATA* in floral meristem).

During elongation, Pol II can **pause or arrest** — a regulatory step exploited by developmental genes; **pause-release factors** (e.g., P-TEFb analogs) promote productive elongation. Chromatin remodelers and histone modifications modulate accessibility (see `gene_regulation_and_transcription_factors.md`).

## Pre-mRNA processing: capping, splicing, polyadenylation

- **5′ capping**: a 7-methylguanosine cap is added to the first nucleotide, protecting mRNA from exonucleases and recruiting translation initiation factors.
- **Splicing**: introns are removed by the **spliceosome**, a complex of snRNAs (U1, U2, U4/U5/U6) and ~150 proteins. Plants have many intron-containing genes (~30% of *Arabidopsis* genes) and exhibit **alternative splicing** — alternative 5′/3′ splice sites, exon skipping, intron retention — generating multiple isoforms from one gene. Alternative splicing is especially prevalent in plants and is regulated by **SR proteins** and **hnRNPs**.
- **3′ polyadenylation**: cleavage at the **poly(A) signal** (AAUAAA) and addition of a poly(A) tail by poly(A) polymerase; alternative polyadenylation produces transcripts with different 3′ UTRs affecting stability and localization.

## RNA editing in plant organelles

Plant **mitochondrial and chloroplast RNAs undergo C-to-U and U-to-C editing** — post-transcriptional deamination correcting genomic C to U (or U to C) to produce functional transcripts. Editing is mediated by **PPR (pentatricopeptide repeat) proteins**, which recognize specific RNA sequences. Most editing sites correct otherwise deleterious genomic mutations; incomplete editing produces dysfunctional proteins. C-to-U editing is common in land plant mitochondria and chloroplasts; U-to-C editing occurs in some lineages. This is a plant-specific layer of gene regulation absent from animals (see `chloroplast_genome.md`, `mitochondrial_genome_in_plants.md`).

## Nonsense-mediated decay and quality control

Plant cells monitor RNA quality: **nonsense-mediated decay (NMD)** degrades transcripts with premature stop codons, often triggered by alternative splicing or editing errors. The **exosome** degrades aberrant RNAs; defects cause developmental abnormalities.

## Regulation layers

- **Transcriptional regulation**: the dominant control — transcription factors, chromatin state, and cis-elements (see `gene_regulation_and_transcription_factors.md`).
- **Post-transcriptional**: alternative splicing, RNA editing, RNA stability (ARE-mediated decay), and small RNA silencing (see `rna_interference_and_small_rnas.md`).
- **Translational regulation**: uORFs (upstream open reading frames), RNA-binding proteins, and ribosome loading modulate protein synthesis independently of mRNA abundance.

## Alternative splicing in plants: functional significance

Plant alternative splicing is unusually prevalent and functionally important:

- **Prevalence**: ~30–60% of multi-exon *Arabidopsis* genes produce multiple isoforms — higher than animals; intron retention is a common plant-specific mode.
- **Regulation**: SR proteins and hnRNPs control splice site selection; spliceosome components are developmentally regulated — different tissues have different spliceosome compositions.
- **Functional consequences**: alternative isoforms can produce different proteins, alter stability, change localization, or introduce premature stop codons triggering NMD — one gene effectively encodes multiple functions.
- **Stress responses**: alternative splicing changes rapidly under stress — heat, salt, drought, and pathogen attack induce specific isoform switches; some splice variants are stress-protective.
- **Developmental regulation**: flowering time, meristem identity, and organ development involve splice isoform switches — e.g., *FCA* autoregulation involves alternative splicing.
- **Evolutionary role**: alternative splicing generates proteome diversity without genome expansion — a key mechanism of plant evolution.

## RNA editing: mechanism and significance

Organellar RNA editing is a plant-specific post-transcriptional modification:

- **Chemistry**: cytidine deaminases convert C→U; adenosine deaminases convert A→I (read as G); U→C editing occurs in some lineages.
- **PPR proteins**: pentatricopeptide repeat proteins recognize specific RNA sequences and recruit editing machinery — each PPR protein targets one or a few editing sites.
- **Function**: most editing corrects genomic mutations that would produce nonfunctional proteins — the genome is "wrong" but editing fixes the RNA; some editing creates protein diversity.
- **Incomplete editing**: not all transcripts are fully edited — partially edited transcripts produce dysfunctional proteins; editing efficiency varies with tissue and condition.
- **Evolutionary origin**: editing likely evolved as a mutation-tolerance mechanism — allows genomes to accumulate mutations that would be lethal without correction.

## References

- Buchanan, B.B., Gruissem, W., Jones, R.L. (2015). *Biochemistry & Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Rhoads, R.E. & Fedoroff, N.V. (1992). *Plant Molecular Biology: A Practical Approach*. IRL Press.
- Arabidopsis Genome Initiative (2000). "Analysis of the genome sequence of the flowering plant *Arabidopsis thaliana*." *Nature* 408: 796–815.
- Reddy, A.S.N. (2007). "Alternative splicing of pre-messenger RNAs in plants in the genomic era." *Annual Review of Plant Biology* 58: 677–701.
- Takenaka, M. et al. (2013). "RNA editing in plants and its machinery." *Biochimica et Biophysica Acta* 1829: 510–516.
- He, Y. et al. (2008). "The transcription factor WRKY70 regulates vascular cell division and is conserved in angiosperms." *Development* 135: 61–69.
