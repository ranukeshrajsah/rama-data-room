---
domain_id: MB-IV-017
title: "General Virology"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: microbio-agent-17
keywords: [virus, virology, viral structure, viral genome, replication, tropism, latency, persistence, taxonomy]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: microbiology
corpus_path: complete_fields/microbiology_full/05_VIROLOGY/017_general_virology.md
document_type: document
last_reviewed: 2026-11-25
---

# General Virology

## Abstract

Virology is the study of viruses—obligate intracellular parasites that occupy a unique position between chemistry and life. This chapter introduces the defining features of viruses: their acellular nature, extreme genomic and structural diversity, and dependence on host cellular machinery for replication. We survey the major lines of evidence for viral origins, the international framework for viral classification, the structural vocabulary of capsids, envelopes, and accessory proteins, and the full spectrum of viral genomes from single-stranded DNA to double-stranded segmented RNA. We then examine viral host range and tropism, the canonical steps of the viral replication cycle, the strategies viruses use for persistence and latency, routes of transmission, and the evolutionary dynamics that generate viral diversity. Together these foundations support the organism-specific chapters of the Virology section (e.g., respiratory, enteric, and chronic viral infections).

## Keywords

virus, virion, capsid, nucleocapsid, envelope, genome, replication cycle, tropism, latency, persistence, virome, classification, taxonomy

## 1. Definition and Nature of Viruses

A virus is an obligate intracellular parasite composed of nucleic acid—DNA or RNA, single- or double-stranded—encapsidated within a protein shell called the capsid, and in many cases surrounded by a lipid envelope derived from a host membrane. The complete particle is the **virion**, which is largely inert outside a host cell and contains no metabolic machinery of its own: no ribosomes, no ATP-generating systems, and typically no enzymes beyond those packaged specifically for replication initiation.

This acellular status is the defining property that makes virus classification conceptually difficult. Viruses cannot be placed unambiguously on a "living/non-living" axis: they replicate and evolve, but they do not metabolize, grow by binary fission, or maintain homeostasis. [ESTABLISHED] The question is best treated as a spectrum: viroids (bare RNA molecules, such as the potato spindle tuber viroid) and satellite RNAs occupy the lowest level of biological complexity; viruses with compact genomes form the middle; large DNA viruses (e.g., *Poxviridae*, *Mimiviridae*) approach, and in the case of the giant *Mimivirus* and *Pithovirus*, in some respects exceed, cellular complexity.

Modern virology treats viruses not merely as pathogens but as pervasive biological entities. The **virome**—the totality of viruses in an environment or host—has been estimated to outnumber cellular life by orders of magnitude, with roughly 10^31 viral particles estimated in the biosphere. Bacteriophages alone dominate the ocean and gut microbiomes, where they regulate bacterial populations and drive horizontal gene transfer. [ESTABLISHED]

## 2. Viral Origins and Evolution

Three broad hypotheses explain viral origins, none of which is mutually exclusive, and evidence supports different scenarios for different virus groups. [ESTABLISHED]

**The "escape" hypothesis (regressive/devolutionary origin)** proposes that viruses derive from fragments of cellular genomes—plasmids, transposons, or cellular genes—that acquired the ability to move between cells. Support comes from viruses whose genes show clear homology to cellular genes (e.g., DNA polymerases, helicases) and from satellite viruses and plasmids that bridge the boundary.

**The "escape" hypothesis in its protovirus form** is often combined with the view that many viral proteins have cellular homologs acquired by horizontal gene transfer after divergence, making direct ancestry hard to prove.

**The "virus-first" hypothesis** holds that viruses predate cellular life, evolving in a prebiotic RNA world. Support is circumstantial but significant: RNA viruses dominate the deepest branches of phylogenetic trees; many modern RNA viruses lack proofreading and retain high mutation rates reminiscent of early replicators; and ribozymes with virus-like properties exist.

**The "cells-first" (symbiotic) hypothesis** suggests viruses arose from mobile genetic elements within early cells—transposons or plasmids that gained protein coats. [ESTABLISHED]

Whichever scenario applies to a given lineage, viruses are now recognized as ancient and deeply integrated into cellular evolution. Endogenous retroviral elements (ERVs) constitute roughly 8% of the human genome; they are fossil records of ancient infections and some have been co-opted for essential functions, including the syncytin proteins required for placental development. [ESTABLISHED] This co-option illustrates that host–virus interactions are often mutualistic after long-term evolution, a theme explored further in chapters on endogenous retroviruses and viral immunology.

## 3. Viral Classification

Because viruses lack a universal cellular ancestor and vary enormously in genome chemistry and replication strategy, classification is necessarily polythetic: taxa are defined by multiple convergent characters rather than a single phylogenetic tree. [ESTABLISHED]

The **International Committee on Taxonomy of Viruses (ICTV)** maintains the authoritative taxonomy. Since 2019, the ICTV has moved toward a **binomial nomenclature** (genus + species epithet, e.g., *Human alphaherpesvirus 1* for HSV-1), abandoning the older alphanumeric species names. The hierarchy runs: realm → kingdom → phylum → class → order → family → genus → species. [ESTABLISHED]

Key classification criteria include:

- **Genome type**: dsDNA, ssDNA, dsRNA, +ssRNA, -ssRNA, and reverse-transcribing (RT) genomes.
- **Capsid architecture**: icosahedral, helical, complex, or combinations thereof.
- **Envelope presence** and its acquisition strategy.
- **Replication site** and strategy: nuclear vs. cytoplasmic; use of host vs. virally encoded polymerases; rolling-circle vs. theta replication for DNA viruses.
- **Gene content and sequence homology**: increasingly decisive as metagenomic data accumulate.

Metagenomics has transformed viral taxonomy: the discovery of thousands of previously unknown phages and eukaryotic viruses has expanded the tree of life dramatically and revealed vast "dark matter" viral diversity. [EMERGING] Cross-references: `015_virus_taxonomy.md` for the detailed taxonomic framework; `016_virus_discovery.md` for methods of viral detection.

## 4. Viral Morphology

Viral morphology refers to the three-dimensional arrangement of proteins and nucleic acid in the virion. Despite enormous diversity, all known viruses fall into a small number of structural archetypes.

**Helical symmetry**: capsid proteins (often called **capsomers** or coat proteins) polymerize into a tube around the nucleic acid. The classic example is tobacco mosaic virus (TMV), whose rod-shaped virion was the first virus ever visualized (by Dmitri Ivanovsky in 1892 as a filterable agent, and structurally characterized by Wendell Stanley in 1935). [HISTORICAL] Many negative-sense RNA viruses (e.g., influenza, rabies) use helical nucleocapsids, often in combination with an envelope.

**Icosahedral symmetry**: capsomers arrange on a quasi-spherical 20-faced polyhedron built from hexons and pentons. This is the most common architecture; adenoviruses, poliovirus, and herpesviruses all show icosahedral cores. The icosahedron is geometrically efficient and minimizes the number of distinct protein-protein interfaces needed. [ESTABLISHED]

**Complex symmetry**: bacteriophages exhibit elaborate structures—an icosahedral head, a helical tail with a contractile sheath, and tail fibers for host recognition. Poxviruses have brick-shaped virions with internal membranes and lateral bodies. Some giant viruses (*Mimivirus*) have unusual capsomere arrangements and internal membranes. [ESTABLISHED]

**Envelopes**: roughly half of all viruses are enveloped; the envelope is a host-derived lipid bilayer studded with viral glycoproteins that mediate attachment and fusion. Enveloped viruses are typically pleomorphic; non-enveloped (naked) viruses are more uniform and generally more resistant to desiccation and detergents.

**Accessory structures**: tegument proteins (herpesviruses), viroplasm inclusions during assembly, and surface projections (spikes) contribute to virion complexity. Spike glycoproteins—such as the SARS-CoV-2 spike, HIV Env, and influenza hemagglutinin—are the primary determinants of cell tropism and are major vaccine targets. [ESTABLISHED]

## 5. Viral Size and Structure

Viral particles span roughly two orders of magnitude, from the smallest (~17 nm parvoviruses and circoviruses) to giant viruses exceeding 400 nm (*Pithovirus*, *Mollivirus*). Most human-pathogenic viruses fall between 20 and 300 nm—small enough to pass through 0.2–0.45 µm filters, the property that first distinguished them from bacteria. [ESTABLISHED]

Structural studies by **cryo-electron microscopy (cryo-EM)** and **cryo-electron tomography (cryo-ET)** have revolutionized virology. The first atomic-resolution structure of a virus (satellite tobacco necrosis virus) was obtained by Harrison and Olson in 1978 by X-ray crystallography; modern cryo-EM now routinely resolves entire virions and even immature assembly intermediates to near-atomic detail. [ESTABLISHED]

The virion can be conceptualized in layers: the **capsid** (protein shell), the **nucleocapsid** (capsid plus packaged genome, sometimes with associated proteins forming a ribonucleoprotein complex), and in enveloped viruses the **envelope** with its embedded glycoproteins. Many viruses package additional proteins inside the capsid—polymerases, transcriptases, or host-derived factors—that are delivered directly into the cell upon entry. [ESTABLISHED]

## 6. Viral Genomes

Viral genomes are extraordinarily diverse, violating almost every rule that applies to cellular genomes. [ESTABLISHED]

**Chemical diversity**: viruses use DNA or RNA, single- or double-stranded. No known virus uses both simultaneously, and ssRNA genomes may be positive-sense, negative-sense, or ambisense.

**Size range**: from ~1.7 kb circular ssDNA (circoviruses, anelloviruses) to ~2.5 Mb dsDNA (some giant viruses), and ~7.5 kb (hepatitis delta virus, a defective satellite) to ~31 kb ssRNA (coronaviruses, the largest known RNA genomes).

**Structural features**: genomes may be linear, circular, segmented, or have complex terminal structures (e.g., inverted terminal repeats in adenoviruses, covalently attached terminal proteins in parvoviruses, 5′ caps and 3′ poly(A) tails in picornaviruses, or segmented RNA with conserved ends in influenza). Some RNA viruses have segmented genomes packaged in the same or separate virions.

**Information density**: viral genomes are compact. Many overlap reading frames, use alternative splicing (herpesviruses), frameshift signals (retroviruses, coronaviruses), or encode multifunctional proteins. The coding density often exceeds 90%.

**Mutation rates**: RNA viruses, especially those lacking proofreading exonucleases, mutate at rates 10^5–10^6 times higher than DNA viruses. This high mutation rate, combined with large population sizes, drives rapid adaptation, immune escape, and drug resistance. [ESTABLISHED] Some large DNA viruses (e.g., poxviruses) encode their own proofreading polymerases, reducing mutation rates.

## 7. DNA Viruses

DNA viruses are broadly divided into those that replicate in the nucleus and use host or virally encoded DNA polymerases, and a few that replicate in the cytoplasm.

**Nuclear-replicating DNA viruses** include:
- **Parvoviridae**: smallest DNA viruses (~5 kb ssDNA); depend on host DNA polymerase; cause fifth disease, aplastic crisis.
- **Papillomaviridae**: circular dsDNA; cause warts and cervical cancer.
- **Adenoviridae**: linear dsDNA with protein-primed replication; cause respiratory, ocular, and gastrointestinal infections.
- **Herpesviridae**: large dsDNA (120–230 kb) with complex capsid and tegument; establish lifelong latency; include HSV-1/2, VZV, EBV, CMV, HHV-6/7/8.
- **Poxviridae**: large dsDNA replicating in cytoplasm with virally encoded transcription and replication machinery; include vaccinia, variola (smallpox), monkeypox, molluscum contagiosum.

**Reverse-transcribing DNA viruses**: Hepadnaviridae (hepatitis B virus) replicate via an RNA intermediate using a reverse transcriptase packaged in the virion. [ESTABLISHED]

## 8. RNA Viruses

RNA viruses are the most numerous and diverse viral group, and most replicate in the cytoplasm using virally encoded RNA-dependent RNA polymerases (RdRp), since host cells lack this enzyme.

**Positive-sense ssRNA viruses (+ssRNA)**: the genome serves directly as mRNA. Upon entry, host ribosomes translate the incoming genome. Examples include picornaviruses (polio, rhinovirus), flaviviruses (dengue, Zika, West Nile), coronaviruses (SARS-CoV-2), togaviruses (rubella, chikungunya), and caliciviruses (norovirus). Many encode a single large polyprotein cleaved by viral proteases. [ESTABLISHED]

**Negative-sense ssRNA viruses (−ssRNA)**: the genome is complementary to mRNA and cannot be translated directly. They must carry an RdRp in the virion to synthesize positive-sense transcripts. Examples include orthomyxoviruses (influenza), paramyxoviruses (measles, mumps, RSV, Nipah, Hendra), rhabdoviruses (rabies), filoviruses (Ebola, Marburg), and arenaviruses (Lassa fever). Many are segmented. [ESTABLISHED]

**Double-stranded RNA viruses (dsRNA)**: genomes are segmented and typically never fully exposed as dsRNA; replication is conservative. Examples include reoviruses (which cause gastroenteritis and respiratory illness) and rotaviruses (major cause of infant diarrhea). dsRNA triggers strong innate immune responses via RIG-I/MDA5 and PKR. [ESTABLISHED]

**Ambisense viruses**: some viruses (e.g., arenaviruses, bunyaviruses) encode genes in both orientations on the same strand, using separate transcription strategies for each region. [ESTABLISHED]

**Retroviruses**: ssRNA (+sense) that reverse-transcribes into dsDNA, which integrates into the host genome as a provirus. HIV-1 is the best-known example; foamy viruses are non-pathogenic retroviruses of primates. [ESTABLISHED]

## 9. Single-Stranded Viruses

Single-stranded genomes dominate viral diversity. **ssDNA viruses** are all small and mostly replicate via a double-stranded replicative form: parvoviruses use host DNA polymerase and require dividing cells; circoviruses and anelloviruses (e.g., torque teno virus) have circular genomes and rolling-circle replication. [ESTABLISHED]

**ssRNA viruses** split into +sense and −sense classes as described above. A key feature of +sense genomes is that naked RNA is often infectious—transfection of purified genome can initiate infection. −sense genomes are not infectious without the packaged polymerase. Ambisense and multipartite strategies blur these categories. Some ssRNA viruses (e.g., influenza) package each genome segment in separate or shared nucleocapsids, enabling reassortment between co-infecting strains—critical for influenza pandemics. [ESTABLISHED]

## 10. Double-Stranded Viruses

Double-stranded genomes come in DNA and RNA forms. **dsDNA viruses** are the largest and most structurally complex group: herpesviruses, poxviruses, adenoviruses, papillomaviruses, and the giant mimiviruses. They often encode many genes for immune evasion, nucleotide metabolism, and host manipulation. Some (e.g., bacteriophages λ, T4) are models for gene regulation and recombination. [ESTABLISHED]

**dsRNA viruses** are few but important: reoviruses, rotaviruses, and some insect and plant viruses. Their dsRNA genomes trigger potent interferon responses; rotavirus, despite triggering immunity, is a leading cause of severe infant diarrhea worldwide, with vaccines (Rotarix, RotaTeq) dramatically reducing mortality. [ESTABLISHED]

Some viruses use **dsDNA intermediates** without being classically "dsDNA viruses": hepadnaviruses (HBV) have a partially dsDNA genome that is completed to dsDNA in the nucleus, then transcribed into RNA which is reverse-transcribed in the cytoplasm—a complex replication cycle bridging DNA and RNA worlds. [ESTABLISHED]

## 11. Positive-Sense and Negative-Sense RNA Viruses

The sense of an RNA genome determines its replication logic. **Positive-sense** genomes are mRNA-like: the virion delivers a molecule that host ribosomes can translate immediately, but the virus must prevent premature translation of replication genes until the proper time (often via proteolytic processing or internal ribosome entry sites, IRES). **Negative-sense** genomes require a virion-packaged RdRp to make positive-sense mRNA; this ensures that incoming genomes are not translated inappropriately and allows regulation of transcription. [ESTABLISHED]

The distinction has profound consequences: +sense RNA is often infectious as naked RNA (e.g., poliovirus RNA transfects cells efficiently), whereas −sense RNA is infectious only within a virion. −sense viruses also tend to replicate in the cytoplasm and have segmented genomes more often, facilitating reassortment and antigenic shift (influenza) or drift. Both senses face the same fundamental problem: RdRp lacks proofreading, so mutation rates are enormous, driving rapid evolution. [ESTABLISHED]

**Ambisense** genomes (arenaviruses, bunyaviruses, some rhabdoviruses) encode genes in both orientations; the virus uses a cap-snatching or primer mechanism to initiate transcription in each direction, often with intergenic regions that terminate transcription. This strategy allows compact genomes but complicates regulation. [ESTABLISHED]

## 12. Segmented Genomes

Many RNA viruses divide their genome into multiple segments, each typically encoding one or a few proteins. Segmentation occurs in influenza (8 segments), rotavirus (11 segments), reoviruses (10–12 segments), bunyaviruses (3 segments), arenaviruses (2 segments), and many plant viruses. [ESTABLISHED]

Segmentation has several consequences:

- **Reassortment**: co-infection of a cell by two strains allows segments to be shuffled, producing novel combinations. Influenza antigenic shift—responsible for pandemics—arises when segments from animal and human viruses reassort. [ESTABLISHED]
- **Packaging constraints**: segments must be selectively packaged; influenza uses packaging signals in non-coding regions. Errors in packaging can produce defective interfering particles.
- **Regulation**: different segments can be transcribed at different rates, allowing temporal control of gene expression.
- **Genetic robustness**: small segment sizes may facilitate replication by limiting the length of RNA that must be synthesized without errors.

Segmentation is less common in DNA viruses, though some (e.g., some bacteriophages, geminiviruses in plants) show multipartite genomes. [ESTABLISHED]

## 13. Enveloped and Non-Enveloped Viruses

The envelope is a lipid bilayer acquired from host membranes—usually plasma membrane, endoplasmic reticulum, Golgi, or nuclear envelope—during budding. It contains viral glycoproteins that mediate attachment and fusion. Enveloped viruses include influenza, HIV, herpesviruses, coronaviruses, and many others. [ESTABLISHED]

**Entry**: enveloped viruses typically fuse their envelope with a host membrane (plasma membrane or endosomal membrane), releasing the nucleocapsid into the cytoplasm. Fusion is triggered by low pH (endosomal entry, e.g., influenza) or by receptor binding (plasma membrane fusion, e.g., HIV). Non-enveloped viruses enter by endocytosis or direct membrane penetration, then uncoat in endosomes or cytoplasm. [ESTABLISHED]

**Stability**: envelopes are sensitive to detergents, ether, and desiccation; non-enveloped viruses resist these and survive longer in the environment. This affects transmission routes: enveloped viruses often require close contact or respiratory droplets; non-enveloped viruses (norovirus, poliovirus, adenovirus) are robust in water and food. [ESTABLISHED]

**Budding**: enveloped viruses acquire their envelope by budding through cellular membranes; the site determines envelope composition. Non-enveloped viruses are released by cell lysis or exocytosis.

**Vaccine implications**: envelope proteins are the primary vaccine targets for enveloped viruses (influenza HA, SARS-CoV-2 spike, HIV Env), while capsid proteins are targets for non-enveloped viruses (polio capsid, HPV L1). [ESTABLISHED]

## 14. Viral Host Range and Tropism

**Host range** is the set of species a virus can infect; **tropism** is the specific cell types or tissues it targets within a host. Host range is determined by receptor compatibility, intracellular factors required for replication, and immune evasion. Most viruses have narrow host ranges (e.g., rabies primarily mammals; many bacteriophages are species-specific), but some have broad ranges (rabies can infect all mammals; West Nile virus infects birds, humans, horses). [ESTABLISHED]

**Tropism** is determined by: (1) expression of entry receptors on target cells (e.g., CD4+CCR5 for HIV; ACE2 for SARS-CoV-2; sialic acid for influenza); (2) intracellular factors needed for replication (e.g., RNA editing enzymes, specific tRNAs); (3) immune privilege of certain tissues (e.g., CNS, eye); and (4) tissue-specific promoters or miRNAs. [ESTABLISHED]

Some viruses show **dual tropism** for neurons and immune cells (HIV infects CD4 T cells and macrophages), or for epithelial and endothelial cells (dengue). Understanding tropism is critical for predicting pathogenesis, designing vaccines, and understanding zoonotic spillover. [ESTABLISHED]

## 15. Viral Replication Cycles

The viral replication cycle is the sequence of steps by which a virus enters a cell, commandeers its machinery, produces progeny, and exits. The canonical cycle includes:

1. **Attachment/adsorption**: viral surface proteins bind specific host receptors. This is often reversible and may involve multiple receptors (e.g., HIV: CD4 then CCR5/CXCR4).
2. **Penetration/entry**: membrane fusion, endocytosis, or injection of genome (bacteriophages).
3. **Uncoating**: release of the genome from the capsid, often triggered by low pH, proteases, or receptor interactions.
4. **Gene expression**: transcription of mRNA and translation of proteins. DNA viruses often use host RNA polymerase (or virally encoded polymerase); RNA viruses use virally encoded RdRp or RT.
5. **Genome replication**: synthesis of progeny genomes. DNA viruses may use host or viral DNA polymerases; RNA viruses use RdRp; retroviruses use RT.
6. **Assembly/morphogenesis**: packaging of genomes into capsids, often at specific cellular sites (nucleus for DNA viruses, cytoplasm for most RNA viruses).
7. **Release/egress**: cell lysis (non-enveloped viruses) or budding (enveloped viruses). Some viruses (e.g., HIV) bud without killing the cell, establishing persistent infection.

Variations exist: some viruses replicate entirely in the nucleus (herpesviruses), others entirely in cytoplasm (most RNA viruses), and some use both (retroviruses: reverse transcription in cytoplasm, integration in nucleus). Bacteriophages may inject DNA directly, skipping uncoating. [ESTABLISHED]

## 16. Viral Persistence

**Persistence** is the continued presence of virus in a host beyond the acute phase, often without overt disease. Persistent infections are common and may be:

- **Chronic**: continuous low-level replication (e.g., hepatitis B and C, HIV without treatment).
- **Latent**: virus is dormant with minimal or no gene expression, reactivating under stress or immunosuppression (e.g., herpesviruses).
- **Slow**: prolonged incubation and progressive disease (e.g., measles virus causing subacute sclerosing panencephalitis; JC virus causing PML in immunocompromised).

Persistence is favored by immune evasion strategies: antigenic variation (HIV, hepatitis C), latency (herpesviruses), integration into host genome (retroviruses, hepadnaviruses), and infection of immunologically privileged sites (CNS, eye). Persistent infections are reservoirs for transmission and complicate eradication. [ESTABLISHED]

## 17. Viral Latency

Latency is a specific form of persistence where the virus is transcriptionally silent or minimally active, with the genome maintained as episomal DNA or integrated provirus. Upon reactivation, virus resumes productive replication. [ESTABLISHED]

**Herpesviruses** are the paradigm: HSV-1/2 establish latency in sensory neurons (trigeminal and sacral ganglia), VZV in dorsal root ganglia, EBV in memory B cells, CMV in myeloid cells. Latent genomes are maintained as circular episomes with limited transcription—typically only latency-associated transcripts (LATs)—that suppress apoptosis and immune recognition. Reactivation is triggered by stress, UV exposure, immunosuppression, or hormonal changes. [ESTABLISHED]

**Retroviruses** establish latency as integrated proviruses; HIV latency in resting memory CD4 T cells is the major barrier to cure. [ESTABLISHED]

**Latency mechanisms** include epigenetic silencing (histone modification, DNA methylation), sequestration in immunologically privileged sites, and expression of latency-maintenance factors. Understanding latency is essential for designing therapies that eliminate or control persistent viruses. [ESTABLISHED]

## 18. Viral Transmission

Viruses transmit via diverse routes, often determining epidemiology and control strategies:

- **Respiratory droplets/aerosols**: influenza, SARS-CoV-2, measles, RSV, rhinovirus.
- **Fecal-oral**: poliovirus, norovirus, rotavirus, hepatitis A.
- **Blood/blood products**: HIV, hepatitis B and C, West Nile virus.
- **Sexual contact**: HIV, HPV, herpesviruses, hepatitis B.
- **Vector-borne (arthropod)**: dengue, Zika, West Nile, yellow fever, chikungunya (mosquitoes); typhus (lice/fleas); various viruses via ticks.
- **Zoonotic/spillover**: rabies (animal bites), Nipah (bats to pigs/humans), Ebola (bats/primates), SARS-CoV-2 (likely bats via intermediate host).
- **Vertical (mother-to-child)**: HIV, hepatitis B, rubella, cytomegalovirus.
- **Direct contact**: poxviruses (skin contact), herpesviruses (skin/mucosa).
- **Iatrogenic**: blood transfusions, organ transplantation, contaminated needles.

Transmission efficiency depends on viral load, shedding duration, stability in environment, and host behavior. Non-enveloped viruses often transmit via contaminated water/food; enveloped viruses often require close contact. [ESTABLISHED]

## 19. Viral Evolution

Viruses evolve rapidly due to high mutation rates, large population sizes, short generation times, and frequent recombination/reassortment. [ESTABLISHED]

**Mutation**: error-prone RdRp and RT generate point mutations; most are deleterious, but some confer immune escape, drug resistance, or altered tropism. RNA viruses exist as **quasispecies**—clouds of related variants—allowing rapid adaptation.

**Recombination/reassortment**: segmented viruses (influenza) reassort segments; non-segmented viruses may recombine during replication, creating chimeras (e.g., SARS-CoV-2 variants). Recombination can generate novel pathogens.

**Selection pressures**: host immunity (antibodies, T cells), antiviral drugs, and environmental changes drive selection. Antigenic drift (point mutations) and shift (reassortment) in influenza illustrate this. [ESTABLISHED]

**Host-driven evolution**: viruses adapt to new hosts (zoonosis), new vectors, and new environments. Cross-species transmission is a major source of emerging infections (SARS, MERS, HIV, Ebola, SARS-CoV-2). [ESTABLISHED]

**Co-evolution**: long-term host–virus co-evolution shapes both genomes. Endogenous retroviral elements are remnants of ancient infections; some are now essential host genes. Viruses also evolve to modulate host immunity, sometimes beneficially (e.g., bacteriophages regulating bacterial populations). [ESTABLISHED]

**Viral emergence**: deforestation, climate change, globalization, and antibiotic use create opportunities for viral spillover and spread. Surveillance and genomic epidemiology are critical for predicting and controlling emerging viruses. [EMERGING]

## Summary

General virology provides the conceptual framework for understanding viruses as diverse, ancient, and pervasive biological entities. Their acellular nature, genomic and structural variety, obligate intracellular replication, and capacity for persistence and rapid evolution make them both fascinating subjects of basic research and major challenges to global health. The principles outlined here underpin all subsequent chapters on specific virus families and diseases.

## Cross-References

- `016_virus_discovery.md` — methods of viral detection and isolation
- `018_viral_taxonomy.md` — detailed classification system
- `019_viral_structure.md` — capsid architecture and assembly
- `020_viral_genomes.md` — genome types and replication strategies
- `021_viral_replication.md` — detailed replication cycles
- `022_viral_pathogenesis.md` — mechanisms of disease
- `023_viral_immunity.md` — host immune responses
- `024_viral_evolution.md` — molecular evolution and emergence
- `025_viral_transmission.md` — epidemiology and spread
