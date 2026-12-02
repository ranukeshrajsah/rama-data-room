---
title: Single-Cell and Spatial Omics in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: omics
topic: single_cell_and_spatial_omics
document_type: method
biological_scale: cellular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/omics/single_cell_and_spatial_omics.md
---

Single-cell and spatial omics resolve gene expression at cellular resolution — profiling individual cells (single-cell RNA-seq, scRNA-seq) and mapping expression to tissue locations (spatial transcriptomics). These technologies reveal cell-type-specific gene expression, developmental trajectories, and tissue organization invisible to bulk omics — transforming our understanding of plant development, immunity, and metabolism (see `transcriptomics.md`, `multi_omics_integration.md`).

## Single-cell RNA sequencing (scRNA-seq)

- **Principle**: dissociate tissue into single cells, capture each cell's mRNA with barcoded primers, sequence, and computationally cluster cells by expression profile.
- **Platforms**: 10x Genomics Chromium (droplet-based, most common), Smart-seq2 (full-length, plate-based), inDrop, sci-RNA-seq3 (combinatorial indexing — high-throughput).
- **Plant challenges**: cell walls must be digested (cellulase, pectinase) — harsh digestion can damage cells and alter expression; protoplasts are fragile; some tissues (xylem, sclerenchyma) resist protoplasting.
- **Applications**: cell-type atlases, developmental trajectories, rare cell identification, stress responses.

## Spatial transcriptomics

- **Principle**: capture mRNA from tissue sections on spatially barcoded arrays — each spot records expression with coordinates.
- **Platforms**: 10x Visium, Slide-seq, Stereo-seq (high-resolution), MERFISH/seqFISH (imaging-based, single-molecule resolution).
- **Plant applications**: root cell types along developmental gradients, leaf developmental zones, floral organ patterning, pathogen infection fronts.
- **Resolution**: spot-based methods average ~10–100 cells per spot; imaging-based methods achieve single-cell or subcellular resolution.

## Integrating single-cell and spatial

- **Mapping**: single-cell data provides cell-type identities; spatial data provides locations — combined, they reveal where each cell type is and what it expresses.
- **Deconvolution**: spatial spots containing multiple cell types are deconvolved using single-cell reference profiles.
- **Trajectory inference**: single-cell pseudotime analysis reveals developmental paths — e.g., stem cell → differentiated cell transitions.

## Key findings in plants

- **Root atlases**: scRNA-seq of *Arabidopsis* root revealed ~20+ cell types and their marker genes — the foundational plant cell atlas (Denyer et al. 2019; Shahan et al. 2022).
- **Shoot apical meristem**: single-cell resolution of stem cell niches and differentiation trajectories.
- **Leaf development**: spatial gradients of gene expression along the leaf base-to-tip axis.
- **Floral development**: cell-type-specific expression in floral organs.
- **Stress responses**: cell-type-specific stress responses — e.g., different cell types respond differently to drought or pathogen.
- **Symbiosis**: single-cell resolution of root–microbe interactions — rhizobial infection, mycorrhizal association.

## Other single-cell omics

- **Single-cell ATAC-seq**: chromatin accessibility per cell — reveals regulatory states.
- **Single-cell proteomics**: emerging — mass cytometry (CyTOF) and imaging mass cytometry for proteins.
- **Single-cell metabolomics**: technically challenging — emerging methods.

## Challenges

- **Protoplasting artifacts**: enzymatic digestion alters gene expression — stress response genes induced; nuclei isolation (snRNA-seq) avoids this but loses cytoplasmic RNA.
- **Cell wall**: digestion efficiency varies by tissue and species.
- **Low RNA content**: plant cells have less RNA than animal cells — sensitivity challenges.
- **Large cells**: some plant cells are very large (trichomes, pollen tubes) — may be missed or damaged.
- **Data analysis**: clustering, annotation, and trajectory inference require careful computational analysis.
- **Cost**: single-cell experiments are expensive — typically tens to hundreds of samples.

## Applications

- **Developmental biology**: cell fate specification, differentiation trajectories, organogenesis.
- **Stress physiology**: cell-type-specific stress responses.
- **Immunity**: immune cell types, infection responses at cellular resolution.
- **Breeding**: identifying cell-type-specific expression of agronomic traits.
- **Synthetic biology**: cell-type-specific expression for targeted engineering.

## From data to cell-type knowledge

Single-cell and spatial data are most powerful when integrated with other information:

- **Marker gene validation**: computationally defined clusters must be annotated — marker genes are validated by in situ hybridization, reporter lines (e.g., *GFP* fusions), or mutant phenotypes. A cluster labeled "xylem" by marker expression should show *IRX*/*VND* genes and lignified secondary walls.
- **Trajectory inference caveats**: pseudotime algorithms infer developmental ordering but cannot prove it — inferred trajectories must be validated by lineage tracing, clonal analysis, or time-course sampling.
- **Spatial validation**: spatial transcriptomics spot assignments should be checked against known anatomy — marker genes for specific cell layers confirm spatial registration.
- **Integration with genetics**: cell-type-specific eQTLs and GWAS hits reveal which cell types drive trait variation — e.g., root cell-type-specific drought response genes.

## Technical advances on the horizon

- **Single-cell multi-omics**: simultaneous RNA + ATAC + protein measurement in the same cell — beginning to emerge in animal systems, adapting to plants.
- **Spatial multi-omics**: combining spatial transcriptomics with metabolite imaging (MALDI-MSI) — resolving biochemical heterogeneity across tissues.
- **Long-read single-cell**: full-length transcript isoforms per cell — resolving alternative splicing at single-cell resolution.
- **In situ sequencing**: sequencing RNA directly in tissue sections without dissociation — preserving spatial context perfectly.
- **Higher throughput**: droplet-based methods now process tens of thousands of cells per experiment — enabling population-scale single-cell atlases.

## References

- Denyer, T. et al. (2019). "Single-cell transcriptomic analysis of the *Arabidopsis* root." *The Plant Cell* 31: 542–565.
- Shahan, R. et al. (2022). "A single-cell Arabidopsis root atlas reveals developmental trajectories." *Nature* — comprehensive root atlas.
- Jean-Baptiste, K. et al. (2019). "In planta single-cell RNA sequencing." *Nature Methods* 16: 87–89.
- Liu, Y. et al. (2021). "Single-cell transcriptomics of the *Arabidopsis* root." *Molecular Plant* — reviews.
- Ryu, K.H. et al. (2019). "Single-cell RNA sequencing in plants." *Trends in Plant Science* 24: 306–317.
