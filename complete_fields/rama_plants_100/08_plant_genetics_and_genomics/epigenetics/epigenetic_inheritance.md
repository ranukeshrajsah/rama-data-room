---
title: Epigenetic Inheritance in Plants
corpus_id: plants
domain: 08_plant_genetics_and_genomics
subdomain: epigenetics
topic: epigenetic_inheritance
document_type: foundations
biological_scale: multi
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/08_plant_genetics_and_genomics/epigenetics/epigenetic_inheritance.md
---

Epigenetic inheritance in plants is the transmission of gene expression states — mediated by DNA methylation, histone modifications, chromatin structure, and small RNAs — through mitosis (cell division) and sometimes meiosis (generational transmission) without changes to DNA sequence. Plants are exceptional models for epigenetic inheritance because they lack a segregated germline: somatic cells can become gametes, so epigenetic marks acquired during development or in response to environment can potentially be transmitted to progeny. However, most epigenetic marks are reset during gametogenesis and embryogenesis; true transgenerational epigenetic inheritance is debated and limited to specific loci (Buchanan et al.; Paszkowski & Grossniklaus 2011; see `dna_methylation_in_plants.md`, `histone_modifications.md`).

## Mitotic (within-generation) epigenetic inheritance

Within a plant's lifetime, epigenetic states are maintained through cell divisions:

- **DNA methylation maintenance**: MET1 copies CG methylation to daughter strands after replication; CMT3 maintains CHG; CMT2/DRM2 maintain CHH in heterochromatin (see `dna_methylation_in_plants.md`).
- **Histone mark propagation**: PRC2 re-establishes H3K27me3 after replication; histone chaperones deposit modified histones on new nucleosomes.
- **Cell memory**: differentiated cells maintain their identity through stable chromatin states — this is how a leaf cell "remembers" it is a leaf cell and does not revert to stem cell identity.
- **Paramutation**: at loci like maize *b1* and *r1*, one allele heritably converts its homolog to a silenced state via siRNAs — the epigenetic state, not the sequence, is inherited through mitosis and meiosis (see `rna_interference_and_small_rnas.md`).

## Meiotic (transgenerational) epigenetic inheritance

True transgenerational inheritance requires marks to survive meiosis and be re-established in the zygote. Key mechanisms:

### Imprinting (parent-of-origin effects)

- **Genomic imprinting**: alleles expressed differently depending on parental origin, mediated by DNA methylation and histone marks established in gametes.
- Classic plant example: **FIS (Fertilization-Independent Seed)** genes in *Arabidopsis* endosperm — *MEA* (maternally expressed) and *FIS2* (paternally expressed) are imprinted Polycomb components controlling endosperm growth. DME demethylase in the central cell establishes maternal demethylation; male gametes have different methylation patterns.
- Imprinting is erased and re-established each generation — it is not transgenerational epimutation in the usual sense but a programmed reset.

### Transgenerational epimutation

- **Vernalization memory**: *FLC* silencing by H3K27me3 persists through mitosis in the shoot apex — within-generation memory of winter. Whether this memory survives meiosis to the next generation is debated; most evidence suggests it does not (see `epigenetics_of_development.md`).
- **Stress-induced transgenerational effects**: exposure to drought, salt, heat, or pathogens can alter DNA methylation and histone marks; some studies report persistence for 1–3 generations in *Arabidopsis* and crops, but evidence is mixed and many marks are reset (see `environmental_epigenetics.md`).
- **siRNA-mediated transgenerational silencing**: siRNAs can be transmitted through pollen or ovule to silence loci in progeny — e.g., *Arabidopsis* RdDM mutants produce progeny with new methylation patterns. This is the best-supported transgenerational mechanism.

### Reset mechanisms

- **Gamete reprogramming**: DNA methylation is largely erased in the male gametophyte and reset in the central cell; histone marks are largely reset in the zygote.
- **Imprint erasure**: DME-mediated demethylation erases maternal imprints; paternal imprints are protected.
- **Reprogramming barriers**: transposons are re-silenced by RdDM in the zygote; most epialleles revert to the reference state within a few generations.

## Paramutation as a model of epigenetic inheritance

Paramutation — a heritable, sequence-independent conversion of one allele's expression state by another — is the clearest example of epigenetic inheritance:

- Discovered in maize *b1* (Coe 1956): a paramutagenic *B1* allele (highly expressed) converts a paramutable *b1* allele (silenced) into the silenced state; the silenced state is maintained for generations.
- Mechanism: siRNAs produced by the paramutagenic allele move to the paramutable locus, recruiting RdDM and H3K27me3 — creating a self-reinforcing silenced state.
- Paramutation occurs in *Arabidopsis* (e.g., *SUPERMAN*), rice, and other plants; it challenges the Mendelian view that alleles segregate independently.

## Evolutionary significance

- **Epigenetic variation as raw material**: heritable epigenetic variation can produce phenotypic diversity without DNA mutation — potentially important in rapid adaptation and domestication.
- **Transposon control**: epigenetic silencing prevents TE proliferation; loss of epigenetic control in hybrids may contribute to genome instability.
- **Heterosis**: F1 hybrids show altered methylation and histone marks; epigenetic remodeling contributes to hybrid vigor in some systems (see `heterosis` cross-references in `complex_trait_inheritance.md`).

## Honest assessment

- Mitotic epigenetic inheritance is well-established and mechanistically understood.
- Meiotic epigenetic inheritance is limited: imprinting is programmed reset, not transgenerational memory; most epialleles are unstable and revert.
- Claims of transgenerational stress memory in plants require rigorous controls (genetic segregation, epiallele stability) and remain debated.

## Mechanisms of epigenetic reset and maintenance

The plant germline undergoes extensive epigenetic reprogramming — understanding it clarifies what can and cannot be inherited:

- **Male gametophyte**: DNA methylation is largely erased in sperm cells — CG methylation is removed; some marks (e.g., at imprinted loci) are protected.
- **Central cell**: the cell that gives rise to endosperm undergoes DME-mediated demethylation — establishing maternal imprints; this demethylation is essential for endosperm development.
- **Zygote**: after fertilization, the genome is largely reprogrammed — most methylation is reset, histone marks are re-established, and totipotency is restored.
- **Endosperm**: the triploid endosperm retains some parental epigenetic marks — imprinted genes show parent-of-origin expression controlled by methylation and histone marks.
- **RdDM re-silencing**: transposons reactivated during demethylation are re-silenced by RdDM in the zygote — preventing transposon mobilization across generations.

## Evidence for and against transgenerational epigenetic inheritance

- **Supporting evidence**: siRNA-mediated silencing can persist for generations (paramutation); some stress-induced methylation changes reported to persist 1–3 generations; vernalization memory occasionally reported in progeny.
- **Skeptical evidence**: most epialleles revert within 1–3 generations; rigorous controls often fail to reproduce transgenerational effects; maternal effects (via seed coat, endosperm, or small RNAs in gametes) can mimic transgenerational inheritance.
- **Current consensus**: mitotic epigenetic inheritance is well-established; meiotic transgenerational epigenetic inheritance is limited to specific loci (imprinting, paramutation, siRNA-mediated silencing) and remains controversial for stress-induced epimutations.

## References

- Paszkowski, J. & Grossniklaus, U. (2011). "Cell biology. On growth and form: a renaissance for heredity?" *Science* 334: 45–46 — epigenetic inheritance framework.
- Meyer, P. (2015). "Epigenetic inheritance in plants." *Annual Review of Plant Biology* 66: 205–232.
- Pikaard, C.S. & Mittelsten Scheid, O. (2014). "Epigenetic regulation in plants." *Cold Spring Harbor Perspectives in Biology* 6: a019315.
- Coe, E.H. (1956). "A maize mutant showing abnormal transmission of a gene." *Genetics* 41: 191–196 — paramutation discovery.
- Chandler, V.L. (2007). "Paramutation: from maize to mice." *Cell* 128: 641–645.
- Springer, N.M. (2013). "Transgenerational epigenetics in plants." *American Journal of Botany* 100: 45–52.
