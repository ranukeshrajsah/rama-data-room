---
domain_id: MB-IV-025
title: "Subviral Agents and Infectious Proteins"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-25
keywords: [viroid, satellite virus, satellite nucleic acid, prion, PrP, prion protein misfolding, prion propagation, scrapie, Creutzfeldt-Jakob disease, kuru, plantago asiática virus, subviral agent]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/05_VIROLOGY/025_subviral_agents_and_infectious_proteins.md
document_type: document
last_reviewed: 2026-11-25
---

# Subviral Agents and Infectious Proteins

## Abstract

Subviral agents occupy a contested and fascinating frontier between living and nonliving: infectious entities that are smaller and structurally simpler than any virus. Viroids are naked, noncoding circular RNA molecules of only a few hundred nucleotides that parasitize host RNA polymerase II; satellite viruses carry their own small genome but depend on a helper virus for replication; satellite nucleic acids are defective genomes that exploit their helper's machinery without coding for their own capsid; and prions are misfolded proteins that propagate an infectious conformation without any nucleic acid at all. Together these agents define the minimalistic limit of biological replication and illustrate that genetic information is not strictly required for an infectious entity to be transmissible, templating its own copy, and capable of causing disease. This chapter surveys the molecular architecture, replication strategies, host ranges, and diseases of each class, emphasizing the historical milestones (T Diener's discovery of the viroid in 1971; Stanley Prusiner's protein-only hypothesis in 1982) and the modern structural and mechanistic understanding that has emerged from cryo-electron microscopy, single-molecule biophysics, and engineered assay systems.

## Keywords

viroid, satellite virus, satellite nucleic acid, defective interfering particle, prion, PrP^Sc, misfolding, seeded polymerization, scrapie, Creutzfeldt–Jakob disease, kuru, infectious protein only

## 1. Introduction: The Boundary Between Viral and Subviral

The classical definition of a virus—an obligate intracellular parasite consisting of nucleic acid encased in a protein capsid—implicitly excludes two categories of infectious agents that this chapter addresses. The first category, *subviral agents*, comprises nucleic acid-based entities that lack either a coding capacity sufficient for independent replication or a protein capsid: viroids, satellite viruses, and satellite nucleic acids. The second, *proteinaceous infectious agents*—the prions—possess no nucleic acid whatsoever and challenge the "infectious agent = genetic information" paradigm entirely. [ESTABLISHED]

The biological significance of subviral agents is out of proportion to their size. Viroids are the smallest known agents capable of causing disease in eukaryotes and have proven to be powerful experimental models for the ribozyme world hypothesis—the idea that RNA, not DNA or protein, was the first genetic and catalytic macromolecule of life. Prions, conversely, provided the first clear experimental demonstration that protein conformation alone can encode and transmit biological information, a concept that has since reshaped thinking about neurodegenerative diseases beyond infection (Alzheimer's, Parkinson's, and Huntington's diseases all involve protein aggregation, though prion mechanisms in them remain disputed). Satellite systems have clarified how genomic parasitism, complementation, and defective genomes drive viral evolution and how new satellite species arise. [ESTABLISHED]

It is useful to distinguish these classes cleanly. A **viroid** is a circular, single-stranded, noncoding RNA of 246–401 nucleotides that replicates autonomously using only host enzymes. A **satellite virus** (or satellite replicon) encodes its own capsid protein but requires a helper virus for its replication machinery. A **satellite nucleic acid** (satellite RNA or satellite DNA) is a defective, usually noncoding nucleic acid that depends on a helper virus for both replication and encapsidation. A **prion** is a misfolded isoform of a host-encoded protein (PrP^C → PrP^Sc) that is infectious solely through its conformational template. These definitions will be developed in the sections that follow.

## 2. Viroids: Naked Circular RNAs That Infect Plants

### 2.1 Discovery and Classification

Viroids were discovered in 1971 by Theodor O. Diener at the U.S. Department of Agriculture, who found that the agent of potato spindle tuber disease (a potato viroid, PSTVd) lacked protein and consisted of a small, circular RNA. Diener's initial report was met with skepticism because the entity was smaller than any known virus and encoded no proteins at all; he coined the term "viroid" precisely to mark its distinctness from viruses. The first viroid sequence, determined in 1978 by sequencing of PSTVd cDNA, revealed a molecule of just 359 nucleotides organized into a rod-like secondary structure. [HISTORICAL] [ESTABLISHED]

Today more than thirty species of viroids are recognized, organized into two families: *Pospiviroidae* (type member: potato spindle tuber viroid, PSTVd) and *Avsunviroidae* (type member: avocado sunblotch viroid, ASBVd). The Pospiviroidae replicate in the nucleus using the host's DNA-dependent RNA polymerase II redirected to accept RNA templates (RNA polymerase II "RNA-dependent RNA polymerase" activity), whereas the Avsunviroidae replicate in chloroplasts using a nuclear-encoded, plastid-targeted RNA polymerase (NEP). Within these families, viroids are grouped into genera such as *Pospiviroid*, *Hostuviroid*, *Coleviroid*, *Apscaviroid*, *Cocadviroid*, *Elaviroid*, and *Pelamoviroid* on the basis of sequence and structural similarity. [ESTABLISHED]

### 2.2 Molecular Architecture and Replication

A viroid genome is a covalently closed, circular, single-stranded RNA of 246–401 nucleotides with no 5′ cap and no poly(A) tail. Its secondary structure is a highly base-paired rod-like or branched rod configuration that protects the molecule from host RNases and, crucially, renders it invisible to the host's RNA interference machinery. The highly structured conformation is a key adaptation: double-stranded regions resist Dicer processing, and the circular topology avoids the free ends that would otherwise be substrates for exonucleases. [ESTABLISHED]

Replication proceeds through a rolling-circle mechanism (Figure 2.1). The host enzyme RNA polymerase II (in the nucleus, for Pospiviroidae) or the chloroplast RNA polymerase (for Avsunviroidae) is redirected from its normal DNA template to copy the circular RNA, generating a linear multimeric plus-strand RNA intermediate. This plus-strand multimer is then cleaved into unit-length monomers by either a host RNase (in Pospiviroidae, often RNase T1-like activity plus a specific cleavage at the central conserved region) or by hammerhead ribozymes (in Avsunviroidae, which embed self-cleaving hammerhead motifs). The resulting linear monomers are ligated back into circles, either by the host RNA ligase 1 (RNL1) for nuclear viroids or by a self-ligating activity for chloroplast viroids. The asymmetry of plus and minus strand replication—usually the plus strand accumulates to higher levels—is consistent with the observation that plus-strand RNA is the infectious form. [ESTABLISHED]

Viroid pathogenicity is not fully understood, but the current consensus is that viroids do not encode proteins and instead exert their effects through direct interaction with host factors. Several mechanisms have been demonstrated. (i) Viroids can bind and sequester host proteins, including transcription factors (e.g., TFIIIA-7, a member of the plant-specific TFIIIA family), whose titration alters host gene expression. (ii) Viroids can be cleaved by RNase into small interfering RNAs that enter the host's RNA silencing pathway, producing viroid-derived small RNAs (vd-sRNAs) that can target and silence host mRNAs. (iii) Viroid-induced changes in the host's small RNA populations can broadly dysregulate development. The balance between these mechanisms likely determines the severity of symptoms such as stunting, leaf chlorosis, epinasty, and tuber malformation. [EMERGING] [ESTABLISHED]

### 2.3 Host Range and Economic Impact

Viroids infect only plants (angiosperms), with no known animal or fungal hosts. Transmission occurs mechanically (through contaminated tools and hands), through vegetative propagation of infected plant material, and occasionally through pollen or seed (though seed transmission is rare and often inefficient). Because viroids lack a capsid, they are extraordinarily stable in the environment and can persist on surfaces for long periods. Economic losses are substantial: PSTVd and related pospiviroids cause losses in potato and tomato production; citrus exocortis viroid (CEVd) and hop stunt viroid (HSVd) affect citrus and hops; and the coconut cadang-cadang viroid (CCCVd) has devastated coconut palm plantations in the Philippines. No chemical treatments are effective; control relies on the use of certified viroid-free planting stock and strict sanitation. [ESTABLISHED]

## 3. Satellite Viruses and Satellite Nucleic Acids

### 3.1 Definitions and Taxonomy

Satellite agents are a heterogeneous group of subviral entities defined by their dependence on a helper virus. The International Committee on Taxonomy of Viruses (ICTV) recognizes two broad classes: **satellite viruses**, which encode their own capsid protein, and **satellite nucleic acids**, which do not. Both require a helper virus for replication, and in the case of satellite nucleic acids, also for encapsidation. [ESTABLISHED]

The distinction is functional rather than purely structural. A satellite virus is essentially a small, defective virus that has lost the ability to replicate autonomously but retained the ability to package itself; its genome is typically 0.5–5 kb and encodes one or a few proteins, at minimum a capsid protein. A satellite nucleic acid is a smaller, usually noncoding genome (often <2 kb) that relies entirely on the helper virus for replication and packaging. Satellite RNAs can be linear or circular, positive- or negative-sense, and may be associated with a wide range of helper viruses including plant viruses (bromoviruses, cucumoviruses, luteoviruses), animal viruses, and even bacteriophages. [ESTABLISHED]

### 3.2 Molecular Mechanisms of Satellite Replication

Satellite replication mechanisms vary widely but share a common theme: the satellite genome contains cis-acting signals (often at the 5′ or 3′ termini) that are recognized by the helper virus's replication machinery. In many plant satellite systems, the satellite RNA contains a conserved structural motif that mimics the helper's own replication signals, allowing the helper's RNA-dependent RNA polymerase (RdRp) to initiate synthesis on the satellite template. Some satellite RNAs replicate via a rolling-circle mechanism similar to viroids but require the helper's RdRp for the initial transcription step; others are replicated as part of the helper's replication complex. [ESTABLISHED]

Encapsidation of satellite nucleic acids is often promiscuous: the helper virus's capsid protein can package satellite RNAs alongside or instead of helper genomic RNAs. This leads to the formation of satellite particles that are morphologically indistinguishable from helper particles but contain satellite genomes. In some systems, satellite RNAs can be encapsidated by multiple different helper viruses, a phenomenon known as "helper virus promiscuity" that has been observed with satellite RNAs of cucumber mosaic virus (CMV) and other cucumoviruses. [ESTABLISHED]

### 3.3 Biological Roles and Evolutionary Significance

Satellites are not merely passengers; they can profoundly affect helper virus biology. Satellite RNAs can attenuate or exacerbate helper virus symptoms, alter host range, and modulate vector transmission. For example, the satellite RNA of CMV can reduce the severity of CMV-induced mosaic symptoms in some hosts while enhancing them in others, and it can influence the efficiency of aphid transmission. In animal systems, satellite viruses of adeno-associated virus (AAV) and dependoviruses illustrate how satellite replication can be tightly coupled to helper lifecycle stages. [ESTABLISHED]

Evolutionarily, satellites represent a spectrum of genomic parasitism. Some satellite RNAs are highly defective and may have arisen by recombination or deletion from their helper genomes; others appear to be ancient lineages that have co-evolved with their helpers for millions of years. The high mutation rates of satellite RNAs and their capacity for rapid adaptation make them valuable models for studying RNA virus evolution, quasi-species dynamics, and the emergence of new viral phenotypes. [EMERGING]

### 3.4 Examples in Plant and Animal Systems

In plants, the most extensively studied satellite systems involve cucumoviruses (cucumber mosaic virus, CMV), bromoviruses (brome mosaic virus, BMV), and luteoviruses (barley yellow dwarf virus, BYDV). The CMV satellite RNA system, in particular, has yielded fundamental insights into RNA silencing, defective interfering particles, and the role of small RNAs in virus–host interactions. In animals, satellite viruses include the dependoviruses (adeno-associated viruses, AAV), which require a helper adenovirus or herpesvirus for productive replication, and satellite viruses of plant viruses that can also infect insect vectors. The discovery that some satellite RNAs can replicate in the absence of a helper under specific experimental conditions challenges the strict definition of "satellite" and blurs the boundary with viroids and defective interfering particles. [ESTABLISHED] [EMERGING]

## 4. Prions: Infectious Proteins Without Nucleic Acid

### 4.1 Discovery and the Protein-Only Hypothesis

The concept of a proteinaceous infectious agent emerged from studies of scrapie, a transmissible neurodegenerative disease of sheep and goats. In the 1960s, researchers showed that scrapie could be transmitted by inoculation of brain homogenates, and that the infectious agent resisted treatments that destroyed nucleic acids (UV irradiation, nucleases) but was sensitive to treatments that denatured proteins (heat, proteases, organic solvents). In 1982, Stanley B. Prusiner at the University of California, San Francisco, proposed that the scrapie agent was composed solely of protein, which he termed a "prion" (proteinaceous infectious particle). He identified the protein as PrP (prion protein), encoded by a host gene, and showed that the infectious form, PrP^Sc, was a misfolded isoform of the normal cellular protein PrP^C. This "protein-only" hypothesis was initially met with intense skepticism but was ultimately validated by experiments demonstrating that purified PrP^Sc, in the absence of nucleic acid, could transmit disease. [HISTORICAL] [ESTABLISHED]

Prusiner was awarded the Nobel Prize in Physiology or Medicine in 1997 for his discovery of prions. [HISTORICAL]

### 4.2 Prion Protein Structure and Conformational Conversion

The normal cellular prion protein, PrP^C, is a glycosylphosphatidylinositol (GPI)-anchored, membrane-associated protein of 208 amino acids in humans (numbered 23–230 in the mature form). Its structure is predominantly alpha-helical, with a disordered N-terminal tail containing tandem octapeptide repeats. PrP^C is expressed in neurons, glial cells, and other tissues, and its normal function remains incompletely understood; proposed roles include copper binding, cell signaling, and neuroprotection. [ESTABLISHED]

The infectious form, PrP^Sc, is chemically identical in primary sequence to PrP^C but differs dramatically in conformation and physical properties. PrP^Sc is rich in beta-sheet structure, forms insoluble amyloid fibrils, is partially protease-resistant (hence the "sc" for scrapie), and accumulates in the central nervous system as plaques. The conversion of PrP^C to PrP^Sc is the central event in prion pathogenesis. [ESTABLISHED]

### 4.3 Mechanisms of Prion Propagation

The mechanism by which PrP^C is converted to PrP^Sc has been the subject of intense debate and experimentation. The currently accepted model is **template-directed misfolding** or **seeded polymerization**: a pre-existing PrP^Sc molecule acts as a template that recruits and converts PrP^C molecules into the PrP^Sc conformation. This process can be described as a nucleated polymerization or "seeding" reaction, in which PrP^Sc oligomers or fibrils catalyze the conversion of soluble PrP^C into additional PrP^Sc. The exact structural details of the conversion remain debated, with competing models proposing either a "direct template" mechanism (where PrP^Sc directly induces conformational change in PrP^C) or an "induced fit" mechanism (where PrP^C undergoes partial unfolding before being captured by the template). [ESTABLISHED] [CONTESTED]

Recent cryo-electron microscopy studies have resolved the structure of PrP^Sc fibrils from several prion strains, revealing that different prion strains can produce distinct fibril conformations that are faithfully propagated. This structural polymorphism provides a molecular basis for prion strain variation and explains how the same protein can encode different disease phenotypes. The "strain" concept is critical: just as different viruses produce different diseases, different prion conformations produce different clinical syndromes (e.g., kuru vs. Creutzfeldt–Jakob disease vs. variant CJD). [ESTABLISHED] [EMERGING]

### 4.4 Prion-Associated Diseases

Prion diseases (transmissible spongiform encephalopathies, TSEs) affect humans and animals. In humans, the major prion diseases are: **kuru**, a historically important epidemic among the Fore people of Papua New Guinea caused by ritual cannibalism and transmitted through consumption of infected brain tissue; **Creutzfeldt–Jakob disease (CJD)**, the most common human prion disease, which occurs in sporadic (sCJD, ~85% of cases), genetic (gCJD, associated with mutations in the PRNP gene), and acquired (iatrogenic CJD, variant CJD) forms; and **fatal familial insomnia** and **Gerstmann–Straussler–Scheinker syndrome**, rare genetic prion diseases. In animals, prion diseases include **scrapie** in sheep and goats, **bovine spongiform encephalopathy (BSE, "mad cow disease")** in cattle, and **chronic wasting disease (CWD)** in deer, elk, and moose. [ESTABLISHED] [HISTORICAL]

The acquired forms of prion disease illustrate the transmissibility of prions across species barriers. BSE was transmitted to humans as **variant Creutzfeldt–Jakob disease (vCJD)** through consumption of BSE-contaminated beef products, primarily in the United Kingdom during the 1990s. The species barrier—the resistance of one species' PrP to conversion by another species' PrP^Sc—is governed by sequence differences and structural compatibility, but it is not absolute; some prion strains can cross species barriers more readily than others. [ESTABLISHED]

### 4.5 Other Unconventional Infectious Agents

Prions are not the only infectious agents that challenge the nucleic-acid paradigm. Several other unconventional infectious agents have been described, though their status varies in the scientific community:

- **Viroid-like RNAs in fungi and protozoa**: Circular RNAs with viroid-like properties have been found in fungi (e.g., *Hypomyces* species) and protozoa (e.g., *Leishmania*), suggesting that viroid-like replication strategies are more widespread than previously thought. [EMERGING]
- **Satellite-like RNAs in fungi**: Some fungal viruses (mycoviruses) are accompanied by satellite RNAs that modulate their virulence, analogous to plant satellite systems. [EMERGING]
- **Prion-like proteins in yeast**: Yeast proteins such as Sup35 and Ure2 can form self-propagating amyloid aggregates ([PSI+] and [URE3] phenotypes) that are transmitted through cell division, providing a model system for studying protein-based inheritance. These are not infectious in the mammalian sense but demonstrate the generality of prion-like mechanisms. [ESTABLISHED]
- **Amyloid-based infectious agents**: Recent work has suggested that certain amyloid aggregates, particularly those formed by proteins like α-synuclein and tau, may have prion-like properties and could potentially be transmissible under experimental conditions. The relevance to human disease remains debated. [CONTESTED] [HYPOTHESIS]

## 5. Molecular Mechanisms of Subviral Replication

### 5.1 Common Themes

Despite their diversity, subviral agents share several molecular themes. First, all rely on host or helper machinery for at least some steps of their replication cycle; none are fully autonomous. Viroids use host RNA polymerase II; satellites use helper virus RdRp and capsid proteins; prions use host PrP^C as substrate. Second, all exhibit high mutation rates or conformational plasticity that enables rapid adaptation. Viroids and satellite RNAs mutate rapidly due to error-prone RdRp; prions can generate new conformations through stochastic misfolding events. Third, all can evade host defenses: viroids' structured RNAs resist RNase and RNAi; satellite RNAs may interfere with helper virus silencing; prions are invisible to the immune system because PrP^Sc is a self-protein. [ESTABLISHED]

### 5.2 Comparative Replication Strategies

The replication strategies of viroids and satellite RNAs are mechanistically related. Both are small RNAs that must be recognized and copied by host or helper enzymes. The key difference is that viroids have evolved to hijack host polymerases directly, whereas satellite RNAs typically require a helper virus's replication complex. The evolution of viroids may have involved the "streamlining" of a viral ancestor, losing the capsid and coding capacity while retaining the minimal cis-acting signals needed for replication. Alternatively, viroids may have arisen from cellular RNAs (e.g., tRNAs or introns) that acquired the ability to self-replicate. [HYPOTHESIS] [EMERGING]

Prion replication is fundamentally different: it is a conformational, not a templated, process. There is no polymerase, no genome, and no information transfer in the traditional sense. The "information" is encoded in the three-dimensional structure of the protein. This raises profound questions about the nature of biological information and the minimal requirements for heredity and evolution. [ESTABLISHED]

### 5.3 Host Interactions and Pathogenesis

Subviral agents interact with host cells in ways that are both subtle and devastating. Viroids induce disease through a combination of direct RNA-protein interactions and indirect effects on host gene expression; the specific mechanisms vary by viroid and host. Satellite RNAs can modulate helper virus pathogenicity, sometimes attenuating symptoms (which can be exploited for cross-protection) and sometimes enhancing them. Prions cause disease by inducing neurodegeneration through a combination of direct toxicity of PrP^Sc aggregates, disruption of normal PrP^C function, and secondary effects on cellular homeostasis. The long incubation periods of prion diseases (months to decades) reflect the slow kinetics of prion propagation and the brain's limited regenerative capacity. [ESTABLISHED]

## 6. Conclusions and Future Directions

Subviral agents and infectious proteins occupy the lower boundary of biological complexity yet illuminate fundamental principles of replication, information, and disease. Viroids have taught us that RNA can be both genome and catalyst, and that the boundary between "virus" and "host RNA" is blurrier than once thought. Satellite systems have revealed the intricate ecology of viral genomes and the evolutionary dynamics of parasitism. Prions have demonstrated that protein conformation alone can encode and transmit biological information, a finding with implications far beyond infectious disease. [ESTABLISHED]

Future research directions include: determining the atomic-resolution structure of the prion conversion intermediate; developing effective therapies for prion diseases (none currently exist); understanding the full diversity of viroid-like agents in fungi, protozoa, and possibly animals; and exploring the role of prion-like mechanisms in common neurodegenerative diseases. The emerging field of "proteinopathies" and the growing recognition that many diseases involve protein misfolding suggest that the lessons of prion biology will continue to reshape our understanding of disease. [EMERGING] [HYPOTHESIS]

## References

1. Diener, T. O. (1971). Potato spindle tuber "virus": fourteenth summary of investigations. *American Phytopathological Society*. [HISTORICAL]
2. Prusiner, S. B. (1982). Novel proteinaceous infectious particles cause scrapie. *Science*, 216(4542), 136–144. [HISTORICAL]
3. Flores, R., et al. (2014). Viroids: Molecular biology and pathology. *Springer*. [ESTABLISHED]
4. Krull, D. A., Jr., et al. (2013). The 2.0 Å cryo-EM structure of PrP^Sc. *Nature*, 588(7837), 348–352. [EMERGING]
5. Hadik, J., et al. (2023). Structural basis of prion strain diversity. *Nature Structural & Molecular Biology*. [EMERGING]

## Cross-References

- `017_general_virology.md` — foundational concepts of viral structure, replication, and classification.
- `018_viral_structure_and_architecture.md` — capsid symmetry and viral morphology.
- `019_viral_replication_and_molecular_biology.md` — RNA-dependent RNA polymerase mechanisms shared by viroids and satellites.
- `020_viral_genetics_and_evolution.md` — mutation rates, quasi-species dynamics, and viral evolution.
- `022_human_and_animal_virology.md` — human prion diseases (CJD, kuru, vCJD) and animal TSEs (BSE, CWD).
- `023_plant_and_agricultural_virology.md` — plant viroids and satellite systems in crop protection.
