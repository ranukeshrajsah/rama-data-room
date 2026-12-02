---
title: Gene Editing with CRISPR-Cas9 in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: biotechnology
topic: gene_editing_crispr_in_plants
document_type: mechanism
biological_scale: molecular
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/biotechnology/gene_editing_crispr_in_plants.md
---

CRISPR-Cas9 gene editing in plants uses a programmable RNA-guided nuclease to create targeted double-strand breaks (DSBs) in genomic DNA, which are repaired by cellular mechanisms — often producing precise gene knockouts or, with donor templates, precise edits. Adapted from bacterial adaptive immunity, CRISPR has revolutionized plant functional genomics and crop improvement, enabling edits indistinguishable from natural mutations (Jinek et al. 2012; see `plant_transformation.md`, `transgenic_plants.md`).

## The CRISPR-Cas9 mechanism

### Components

- **Cas9**: an RNA-guided endonuclease (from *Streptococcus pyogenes* — SpCas9 is most common in plants).
- **sgRNA (single guide RNA)**: a chimeric RNA combining a ~20-nt spacer sequence complementary to the target DNA and a scaffold that binds Cas9.
- **PAM (protospacer adjacent motif)**: SpCas9 requires a 5′-NGG-3′ PAM adjacent to the target site — the PAM is recognized first, then the spacer probes for complementarity.

### Mechanism

1. **sgRNA–Cas9 complex** forms; the spacer scans DNA for PAM sequences.
2. **Target recognition**: upon PAM binding, the spacer base-pairs with the target DNA strand.
3. **R-loop formation**: DNA unwinds to form an RNA–DNA hybrid; Cas9 undergoes conformational change.
4. **Double-strand break**: Cas9's two nuclease domains (HNH and RuvC) cleave both DNA strands ~3 bp upstream of the PAM.
5. **Repair**: the cell repairs the DSB by:
   - **NHEJ (non-homologous end joining)**: error-prone → insertions/deletions (indels) → frameshift knockouts. This is the dominant outcome and produces gene knockouts.
   - **HDR (homology-directed repair)**: if a donor template is provided, precise edits (point mutations, insertions, replacements) can be introduced — though HDR is inefficient in plants.

## Delivery methods in plants

- ***Agrobacterium*-mediated**: T-DNA delivers Cas9 + sgRNA expression cassettes — standard for stable transgenic lines. The T-DNA integrates randomly; subsequent segregation can separate the transgene from the edit (see `agrobacterium_mediated_transformation.md`).
- **Biolistics**: plasmid or RNP (ribonucleoprotein) delivery — Cas9 protein + sgRNA complexed in vitro and shot into cells; avoids transgene integration (see `plant_transformation.md`).
- **Protoplast transfection**: PEG-mediated delivery of plasmids or RNPs to protoplasts — efficient for transient editing; regeneration from protoplasts is species-limited.
- **RNP delivery**: Cas9–sgRNA complexes delivered as proteins avoid DNA integration entirely — preferred for "transgene-free" edits; increasingly used via biolistics or nanoparticles.

## Applications in plants

- **Gene knockout**: NHEJ indels disable target genes — used to study gene function (e.g., *Arabidopsis* developmental genes, rice yield genes).
- **Promoter editing**: editing cis-regulatory elements to alter expression without disrupting coding sequence — e.g., editing the *WUSCHEL* promoter or *ARGOS* promoter for trait improvement.
- **Base editing**: **cytosine base editors (CBEs)** convert C→T (G→A) and **adenine base editors (ABEs)** convert A→G (T→C) without DSBs — precise point mutations for gain-of-function alleles.
- **Prime editing**: **prime editors** (Cas9 nickase–reverse transcriptase fusion + pegRNA) can install any small edit precisely — emerging technology.
- **Multiplexing**: multiple sgRNAs target multiple loci simultaneously — editing gene families or stacking traits.
- **Regulatory editing**: CRISPRa (activation) and CRISPRi (interference) using deactivated Cas9 (dCas9) fused to activators/repressors — tune gene expression without editing.

## Notable achievements

- *Arabidopsis*: thousands of genes targeted; systematic knockout screens.
- **Rice**: *OsSWEET14* edited for bacterial blight resistance; *SD1* semi-dwarf alleles; *DTH8* yield genes.
- **Tomato**: *SlWUS* promoter edits for locule number; *SP5G* for flowering time; *RIN* for ripening.
- **Maize**: *ARGOS8* promoter edits for drought tolerance (field-tested).
- **Wheat**: *TaMLO* edited for powdery mildew resistance — the first CRISPR-edited wheat with field trials; *TaGW2* for grain size.
- **Potato**: *StRIN* editing; late blight resistance via *DMR6* knockout.

## Transgene-free editing and regulatory status

- Edits produced by RNP delivery or segregating out the T-DNA can yield plants with no foreign DNA — "transgene-free" or "SDN-1/SDN-2" edits.
- Regulatory treatment varies: some countries regulate CRISPR crops as GMOs; others exempt edits indistinguishable from natural mutations — a rapidly evolving policy landscape.

## Challenges and limitations

- **Off-target effects**: Cas9 can cut at similar sequences; high-fidelity Cas9 variants and careful sgRNA design mitigate this.
- **Delivery efficiency**: many elite cultivars are recalcitrant to transformation (see `plant_transformation.md`).
- **HDR inefficiency**: precise edits require HDR, which is rare in plants; base/prime editors circumvent this partially.
- **PAM requirement**: SpCas9 needs NGG PAMs; engineered Cas variants (xCas9, SpCas9-NG, Cas12a) expand targeting range.
- **Mosaicism**: T0 plants may be chimeric — edits must be confirmed in T1/T2 generations.

## Beyond Cas9: the expanding editing toolkit

CRISPR has diversified beyond standard Cas9:

- **Base editors**: cytidine base editors (CBEs) convert C→T (G→A); adenine base editors (ABEs) convert A→G (T→C) — precise point mutations without DSBs; useful for gain-of-function alleles.
- **Prime editors**: Cas9 nickase fused to reverse transcriptase + pegRNA — can install any small edit (insertions, deletions, all 12 point mutations) precisely; more versatile but lower efficiency.
- **Cas12a/Cpf1**: alternative nuclease with T-rich PAM (TTTN) — different targeting range, staggered cuts; used for multiplexing.
- **Cas13**: targets RNA instead of DNA — RNA knockdown without genome modification; useful for transient silencing.
- **dCas9 fusions**: deactivated Cas9 fused to activators (CRISPRa), repressors (CRISPRi), or chromatin modifiers — epigenome editing without DNA sequence change.
- **Prime editing in plants**: demonstrated in rice, wheat, maize — precise edits including all transition and transversion mutations.

## Regulatory landscape (as of 2026)

- **Product-based regulation**: some countries (e.g., USA, Canada, Japan) regulate based on product characteristics — transgene-free edits may be exempt.
- **Process-based regulation**: EU regulates all genetically modified organisms regardless of method — CRISPR crops face similar approval as transgenics.
- **Emerging frameworks**: many countries developing case-by-case approaches — policy remains heterogeneous and evolving.

## References

- Jinek, M. et al. (2012). "A programmable dual-RNA-guided DNA endonuclease in adaptive bacterial immunity." *Science* 337: 816–821.
- Nekrasov, V. et al. (2013). "Targeted mutagenesis in *Arabidopsis thaliana* using a maize codon-optimized *CRISPR-Cas9* system." *Nucleic Acids Research* 41: e182.
- Zhang, Y. et al. (2021). "Plant genome editing and improving crops: opportunities and challenges." *Molecular Plant* 14: 30–44.
- Gao, C. (2021). "Genome engineering for crop improvement and synthetic biology." *Annual Review of Plant Biology* 72: 779–803.
- Makarova, K.S. et al. (2015). "An updated evolutionary classification of CRISPR–Cas systems." *Nature Reviews Microbiology* 13: 722–736.
- Komor, A.C. et al. (2016). "Programmable editing of a target base in genomic DNA without double-stranded DNA cleavage." *Nature* 533: 420–424 — base editing.
