---
title: Agrobacterium-Mediated Transformation
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: biotechnology
topic: agrobacterium_mediated_transformation
document_type: mechanism
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/biotechnology/agrobacterium_mediated_transformation.md
---

Agrobacterium-mediated transformation is the natural gene-transfer system of the soil bacterium *Agrobacterium tumefaciens*, which causes crown gall disease by inserting a segment of its tumor-inducing (Ti) plasmid — the **T-DNA** — into the genome of susceptible plant cells. Scientists have harnessed this system for plant genetic engineering: replacing the T-DNA's native genes with genes of interest and using disarmed (non-oncogenic) *Agrobacterium* strains to deliver transgenes. It is the most widely used plant transformation method, producing the vast majority of transgenic plants (Gelvin 2003; see `plant_transformation.md`, `transgenic_plants.md`).

## The natural system: crown gall biology

- **Agrobacterium tumefaciens** lives in soil and infects wounded plant tissues (stem, root, leaf). The bacterium senses plant phenolic compounds (acetosyringone, acetophenone) released at wound sites.
- The Ti plasmid contains two regions: **virulence (vir) genes** required for T-DNA transfer, and the **T-DNA** itself — bordered by 25-bp direct repeats (left and right borders, RB/LB).
- **T-DNA genes**: *iaaM/iaaH* (auxin synthesis), *ipt* (cytokinin synthesis), and *nos/ocs* (opine synthesis). The resulting hormone imbalance causes uncontrolled plant cell division (gall), and the plant produces **opines** (amino acid derivatives) that only the bacterium can catabolize — a niche the bacterium monopolizes.

## Mechanism of T-DNA transfer

T-DNA transfer is a type IV secretion system (T4SS) process mechanistically related to bacterial conjugation:

1. **Signal perception**: plant wound phenolics activate the *Agrobacterium* two-component system **VirA/VirG**, inducing expression of all *vir* genes.
2. **T-DNA processing**: **VirD1/VirD2** endonuclease nicks the T-DNA at the border sequences, producing a single-stranded T-DNA (T-strand). VirD2 covalently attaches to the 5′ end of the T-strand and contains a nuclear localization signal (NLS).
3. **Transfer complex**: VirD4 (coupling protein) + VirB4–VirB11 (T4SS channel) transfer the T-strand into the plant cell; VirE2 (single-stranded DNA-binding protein) coats the T-strand protecting it from nucleases and facilitating nuclear import.
4. **Nuclear import**: VirD2 and VirE2 NLSs direct the T-complex to the plant nucleus.
5. **Integration**: the T-strand is converted to double-stranded DNA and integrated into the plant genome by **non-homologous end joining (NHEJ)** — resulting in random integration sites (see `plant_transformation.md`).

## Engineered T-DNA for plant transformation

The Ti plasmid has been engineered for plant genetic engineering:

- **Disarmed vectors**: oncogenes (*iaaM/iaaH/ipt*) removed; T-DNA retains only borders and cloning sites.
- **Binary vector system**: the T-DNA is cloned into a small **binary vector** (in *E. coli*); a disarmed Ti plasmid (pTi) lacking T-DNA but retaining *vir* genes lives in the same *Agrobacterium* cell (or is co-introduced) and supplies transfer machinery **in trans**.
- **Selectable markers**: nptII (kanamycin), hptII (hygromycin), bar (glufosinate) on the T-DNA allow selection of transformed cells.
- **Promoters**: strong constitutive promoters (CaMV 35S, maize Ubi1), tissue-specific promoters, or inducible systems drive transgene expression.

## Host range and limitations

- **Dicots**: most susceptible — *Nicotiana* (tobacco) is the classic model; *Arabidopsis* (floral dip), tomato, potato, soybean, cotton, canola all transform efficiently.
- **Monocots**: generally recalcitrant — cereals (maize, wheat, rice) have lower efficiency; rice is transformable via *Agrobacterium* with embryogenic callus; many other monocots remain difficult.
- **Mechanistic basis of host range**: differences in wound phenolic profiles, T-DNA nuclear import efficiency, and plant defense responses.

## Optimization strategies

- **Co-cultivation**: explants and *Agrobacterium* are co-cultivated for 2–5 days on medium with acetosyringone (phenolic inducer) and low antibiotic levels.
- **Explants**: leaf discs, cotyledons, hypocotyls, embryogenic callus — genotype and explant type strongly affect efficiency.
- **Agrobacterium strain**: different strains (GV3101, LBA4404, AGL1, EHA105) have different virulence and host range.
- **Antibiotics**: post-co-cultivation antibiotics (cefotaxime, timentin) kill residual *Agrobacterium*.
- **Selection**: transformed cells are selected on antibiotic-containing medium; untransformed cells die.

## Applications and impact

- **Transgenic crops**: the vast majority of commercial GM crops (herbicide-tolerant soybeans, insect-resistant Bt cotton/maize, virus-resistant papaya) were produced via *Agrobacterium*.
- **Functional genomics**: gene knockout/overexpression, RNAi, CRISPR delivery — *Agrobacterium* delivers CRISPR components (see `gene_editing_crispr_in_plants.md`).
- **Synthetic biology**: multigene pathways and complex traits via T-DNA carrying multiple genes.

## Alternative and emerging methods

- **Biolistics**: alternative for monocots and organelle transformation (see `plant_transformation.md`).
- **Nanoparticle-mediated T-DNA delivery**: emerging — DNA-coated nanoparticles or polymers can deliver T-DNA or CRISPR RNPs without *Agrobacterium*.
- **Direct T-DNA transfer**: in vitro reconstituted T4SS machinery can transfer T-DNA to protoplasts.

## References

- Gelvin, S.B. (2003). "Agrobacterium-mediated plant transformation: the biology behind the "gene-jockeying" tool." *Microbiology and Molecular Biology Reviews* 67: 16–37.
- Zupan, J. & Zambryski, P. (1997). "Transfer of T-DNA from Agrobacterium to the plant nucleus." *Journal of Plant Research* 110: 249–263.
- Gelvin, S.B. (2012). "Plant transformation by Agrobacterium tumefaciens: biology and biotechnology." In *Agrobacterium: From Biology to Biotechnology*.
- Lacroix, B. et al. (2006). "A DNA-guided genome editing using the Natronobacterium gregoryi Argonaute." *Nature* — alternative to Cas9.
- Păcurar et al. (2011). "Agrobacterium-mediated transformation of plants: twenty years after." *BioTechnologia* 22: 269–284.
- Hwang, H.-H. et al. (2017). "Surpassing nature: genomic editing of crop plants via CRISPR/Cas systems." *Trends in Biotechnology* 35: 710–722.
