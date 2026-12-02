---
title: Plant Transformation
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: biotechnology
topic: plant_transformation
document_type: method
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/biotechnology/plant_transformation.md
---

Plant transformation is the introduction of foreign DNA (transgenes) into plant cells, producing genetically modified plants. The two dominant methods are **Agrobacterium-mediated transformation** — exploiting the natural T-DNA transfer system of *Agrobacterium tumefaciens* — and **biolistics (gene gun)** — physical DNA delivery by bombarding cells with DNA-coated particles. Transformation enables transgenic crops, functional genomics, synthetic biology, and molecular breeding tools (Buchanan et al.; Gelvin 2003; see `agrobacterium_mediated_transformation.md`, `transgenic_plants.md`).

## Why plant transformation is difficult

- **Cell wall**: the rigid cell wall blocks most DNA uptake methods.
- **Nuclear targeting**: DNA must reach the nucleus; cytoplasmic DNA is degraded.
- **Silencing**: plants silence foreign DNA via RNAi and methylation — transgenes are often epigenetically silenced.
- **Regeneration**: transformed cells must regenerate whole plants — tissue culture bottleneck.

## Agrobacterium-mediated transformation

The most widely used method — detailed in `agrobacterium_mediated_transformation.md`. Brief overview:

- *Agrobacterium tumefaciens* naturally transfers a segment of its Ti plasmid (T-DNA) into plant cells; scientists replaced T-DNA genes with genes of interest.
- Works in many dicots and some monocots; efficient, low-copy integration, minimal rearrangement.
- Limitations: host range restrictions (many monocots recalcitrant), requires tissue culture, transfer size limits (~50 kb practical, though larger possible).

## Biolistics (gene gun)

- **Mechanism**: DNA is precipitated onto gold or tungsten microparticles (~1 μm), accelerated by a helium pulse or gunpowder shockwave, and shot into target tissue at high velocity — particles penetrate cell walls and membranes, releasing DNA into cells.
- **Advantages**: works in species recalcitrant to *Agrobacterium* (many cereals — maize, wheat, rice); can transform organelles (chloroplasts, mitochondria); delivers RNA, proteins, and CRISPR ribonucleoproteins directly.
- **Disadvantages**: high copy-number integration (multi-copy insertions → silencing, instability); DNA fragmentation and rearrangement; tissue damage; less precise integration than *Agrobacterium*.
- **Applications**: transient expression assays (protoplasts, leaves), stable transformation of cereals, chloroplast transformation (see `transgenic_plants.md`), CRISPR RNP delivery (see `gene_editing_crispr_in_plants.md`).

## Protoplast transformation

- Plant cells are treated with cellulase/pectinase to digest cell walls, releasing **protoplasts** — wall-less cells that take up DNA directly (PEG-mediated or electroporation).
- Used for transient assays, CRISPR editing, and species where tissue culture regeneration is feasible from protoplasts (e.g., *Arabidopsis*, rice, potato).
- Regenerating whole plants from protoplasts is difficult in most species; often used for transient expression or transient editing.

## Viral vectors

- **Viral vectors** deliver genes via plant viruses — e.g., tobacco mosaic virus (TMV), potato virus X (PVX), bean pod mottle virus.
- Advantages: high expression levels, no tissue culture needed (infiltration of leaves), useful for transient expression and virus-induced gene silencing (VIGS).
- Limitations: transient (not heritable unless integrated), insert size limits, plant defense responses.
- **VIGS**: virus-induced gene silencing — viral vectors carrying gene fragments silence homologous endogenous genes; widely used for functional genomics in non-model species (see `rna_interference_and_small_rnas.md`).

## Selectable and screenable markers

- **Selection markers**: antibiotic resistance (nptII kanamycin, hptII hygromycin, bar glufosinate) or herbicide resistance (EPSPS glyphosate) allow selecting transformed cells on medium.
- **Screenable markers**: GUS (β-glucuronidase), GFP, luciferase — visualize transformation without selection.
- **Marker-free transformation**: methods to remove selection markers — co-transformation with separate T-DNAs, site-specific recombination (Cre/loxP), or marker excision via homologous recombination — increasingly important for public acceptance (see `transgenic_plants.md`).

## Transformation efficiency and quality

- **Efficiency** varies enormously: from <1% in recalcitrant species to >50% in tobacco and *Arabidopsis*.
- **Copy number**: *Agrobacterium* typically produces 1–3 copies; biolistics produces many copies → silencing risk.
- **Position effects**: integration site affects expression — surrounding chromatin, enhancers, and silencers matter; matrix attachment regions (MARs) can stabilize expression.
- **Genotype dependence**: transformation efficiency is strongly genotype-specific — many elite cultivars are recalcitrant while amenable lines exist.

## Modern alternatives and advances

- **Floral dip**: *Arabidopsis* transformation by dipping flower buds in *Agrobacterium* suspension — no tissue culture; produces transgenic seeds directly.
- **Pollen tube pathway**: DNA delivered through pollen tubes — used in some cereals.
- **Nanoparticle delivery**: emerging methods using DNA-coated nanoparticles, cell-penetrating peptides, or clay nanosheets — especially for CRISPR RNP delivery.
- **Oligonucleotide-mediated mutagenesis**: delivering donor DNA or ssODNs for precise editing without double-strand breaks.

## Transformation efficiency: factors and optimization

Transformation efficiency varies by orders of magnitude and depends on multiple factors:

- **Explant type**: embryogenic callus, leaf discs, cotyledons, and meristems differ in competence — embryogenic tissues are most responsive because they contain dividing cells capable of regeneration.
- **Genotype**: transformation competence is strongly genotype-dependent — many elite cultivars are recalcitrant while amenable genotypes exist; breeders often transform a model genotype then introgress traits.
- **Pre-treatment**: pre-culturing explants, wounding, and osmotic treatment (mannitol/sorbitol) improve *Agrobacterium* attachment and T-DNA transfer.
- **Co-cultivation conditions**: temperature (typically 22–25°C), duration (2–5 days), acetosyringone concentration, and medium composition all affect efficiency.
- **Selection pressure**: antibiotic concentration must kill untransformed cells without harming transformed ones — too high kills everything, too low allows escapes.
- **Post-selection regeneration**: transformed cells must regenerate — callus induction medium, then shoot/organ induction medium with appropriate auxin:cytokinin ratios (see `plant_tissue_culture.md`).

## Chimera avoidance and transgene stability

- **Chimeras**: transformed cells may not contribute to the germline — T0 plants can be chimeric; screening multiple shoots and confirming T1 segregation avoids chimeras.
- **Silencing**: transgenes are often silenced by RNAi and methylation — use matrix attachment regions (MARs), insulators, or site-specific integration to stabilize expression.
- **Copy number**: multi-copy insertions increase silencing risk — Southern blot or digital PCR quantifies copy number; single-copy lines preferred.
- **Position effects**: integration site affects expression — T-DNA tends to integrate in gene-rich, open chromatin regions; biolistics integrates more randomly including heterochromatin.

## References

- Gelvin, S.B. (2003). "Agrobacterium-mediated plant transformation: the biology behind the "gene-jockeying" tool." *Microbiology and Molecular Biology Reviews* 67: 16–37.
- Buchanan, B.B., Gruissem, W., Jones, R.L. (2015). *Biochemistry & Molecular Biology of Plants*, 2nd ed. Wiley-Blackwell.
- Sanford, J.C. et al. (1992). "Optimized biolistic process for DNA delivery to plant cells." *Methods in Enzymology* 217: 483–509.
- Krichevsky, A. et al. (2010). "Viral vectors for plant expression and their applications." *Annual Review of Phytopathology* 48: 697–724.
- Zhang, Y. et al. (2021). "Plant genome editing and improving crops: opportunities and challenges." *Molecular Plant* 14: 30–44.
