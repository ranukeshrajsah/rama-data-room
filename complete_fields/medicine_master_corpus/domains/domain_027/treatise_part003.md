---
title: "DOMAIN 27 — MEDICAL VIROLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_027/treatise_part003.md
document_type: treatise
last_reviewed: 2026-11-30
domain: Medical Virology
status: "IN PROGRESS — deepening installment"
scope: "Molecular and cellular mechanics of the viral replication cycle — entry, fusion, uncoating, genome replication per Baltimore class, assembly and release, latency mechanisms, oncogenesis, and viral immune evasion. This installment takes Chapters 2–5 of the master hierarchy to mechanistic depth; clinical application follows in Part 004."
---
# DOMAIN 27 — MEDICAL VIROLOGY

## DEEPENING INSTALLMENT — PART 003: VIRAL REPLICATION MECHANISMS IN DEPTH

**Domain:** Medical Virology
**Status:** IN PROGRESS — deepening installment
**Scope:** Molecular and cellular mechanics of the viral replication cycle — entry, fusion, uncoating, genome replication per Baltimore class, assembly and release, latency mechanisms, oncogenesis, and viral immune evasion. This installment takes Chapters 2–5 of the master hierarchy to mechanistic depth; clinical application follows in Part 004.

---

## 3.1 ENTRY: ATTACHMENT, RECEPTORS, AND THE MEMBRANE BARRIER

A virus must first solve the problem of the cell membrane — a phospholipid bilayer studded with proteins that is impermeable to everything larger than a few hundred daltons, and which a 20-nm-to-300-nm virion cannot cross by diffusion. Viruses solve it with receptor-mediated attachment followed by one of a small repertoire of entry strategies.

### 3.1.1 Receptor engagement

Attachment is almost always mediated by a specific viral protein — a "spike," fiber, or capsid protrusion — binding a host cell surface molecule. The receptor is rarely arbitrary; it is typically a protein the cell needs for its own function, which is why viral tropism is limited: a virus can only infect cells that display the receptor. Classic examples:

- **CD4 + CCR5/CXCR4** for HIV — the binding of gp120 to CD4 induces conformational changes that expose the co-receptor binding site. CCR5-tropic (R5) viruses predominate early in infection; CXCR4-tropic (X4) variants emerge later and are associated with faster progression. The CCR5-Δ32 deletion — a 32-base-pair deletion in the CCR5 gene present in ~10% of Europeans of Northern descent — confers near-complete resistance to HIV infection, and the CCR5 antagonist maraviroc exploits this biology therapeutically.
- **CD46, CD55 (DAF), CD21 (complement receptor 2)** for many picornaviruses and adenoviruses.
- **ICAM-1, VCAM-1** for rhinoviruses; **sialic acid** for influenza (via hemagglutinin), parainfluenza, mumps.
- **PVR (CD155)** for poliovirus — the receptor identified only in 1998; its normal function in axon guidance explains why poliovirus invades the nervous system.
- **ACE2** for SARS-CoV-2 (with TMPRSS2 as a priming protease); **DPP4** for MERS-CoV.
- **Hepatocyte-specific receptors** (NTCP for HBV; scavenger receptor B1 and claudin-1/OCLN for HCV) restrict these viruses to the liver.

Receptor binding is rarely sufficient for entry — most viruses need a second event: proteolytic priming, endocytosis, or co-receptor engagement. Entry is therefore a sequence of conformational changes, each of which is a potential drug target (see Part 004 on entry inhibitors).

### 3.1.2 Entry strategies by genome and structure

**Direct fusion at the plasma membrane.** Some enveloped viruses fuse directly with the cell surface membrane without endocytosis. Paramyxoviruses (measles, mumps, RSV, parainfluenza) use their fusion (F) protein, which is activated by the attachment protein (H, HN, or G) binding its receptor; the F protein then undergoes a dramatic irreversible conformational change — exposing a hydrophobic fusion peptide that inserts into the target membrane, then pulling the two membranes together through a hairpin intermediate — driven by the energy released as the protein refolds into its post-fusion six-helix bundle (the same structural motif as class I viral fusion proteins generally). HIV uses gp41 after gp120 engagement; the gp41 six-helix bundle is the target of the fusion-inhibitor class (enfuvirtide, the only licensed fusion inhibitor).

**pH-dependent endocytosis.** Many viruses enter via clathrin-mediated endocytosis and fuse with the endosomal membrane only after acidification. Influenza is the canonical example: hemagglutinin binds sialic acid, the virion is endocytosed, and at endosomal pH ~5 the M2 ion channel (an H+ channel formed by a tetramer of the M2 protein) allows protons to enter the virion, triggering HA to refold into its fusion conformation. The M2 blockers (amantadine, rimantadine — now largely obsolete due to resistance) were the first specific antivirals precisely because they blocked this step. Vesicular stomatitis virus, flaviviruses, and many others use the same logic with different machinery.

**Clathrin-independent endocytosis and macropinocytosis.** Some viruses (e.g., certain adenoviruses, HPV) use caveolin-mediated or clathrin-independent pathways; some (e.g., picornaviruses under certain conditions) trigger macropinocytosis.

**Non-enveloped entry — pore formation or capsid disassembly at the membrane.** Non-enveloped viruses cannot fuse; they either form a pore through which the genome is injected, or deliver the intact capsid to the cytoplasm. Adenovirus binds CAR/integrins, is endocytosed, and lyses the endosome via the penton-base protein to escape; poliovirus forms a pore at the plasma membrane (the "channel" formed by the capsid itself) through which the RNA genome is extruded — one of the few viruses that injects its genome without entering a vesicle. Reoviruses use a core particle that remains cytoplasmic and transcribes within it (see §3.3.3).

### 3.1.3 The endosomal escape problem

Endocytosis is a two-edged sword: the endosome matures toward lysosomal degradation, so the virus must escape before destruction. Enveloped viruses fuse at the appropriate pH; non-enveloped viruses must lyse or permeabilize the endosomal membrane. Adenovirus achieves this with the viral protease cleaving capsid proteins and penton base disrupting the membrane; picornaviruses use their capsid proteins similarly. Failure of escape routes is a recognized antiviral strategy — compounds that trap virions in endosomes or prevent membrane disruption are an active research area.

## 3.2 UNCOATING: RELEASE OF THE GENOMIC PAYLOAD

Uncoating is the dissociation of the capsid to release the genome into a compartment where replication can occur — usually the cytoplasm for RNA viruses, the nucleus for DNA viruses (with the exceptions of poxviruses and asfarviruses, which replicate entirely in the cytoplasm).

For many RNA viruses uncoating begins at or shortly after entry: the capsid is partially or fully disassembled by receptor engagement, low pH, protease cleavage, or cellular chaperones. Picornavirus uncoating produces the characteristic "A particle" — an emptied, expanded capsid — while the RNA genome is released through a pore. For DNA viruses, the capsid often remains largely intact during transport to the nucleus: adenovirus delivers its DNA-protein complex through the nuclear pore; herpesvirus capsids dock at nuclear pore complexes and inject the DNA (with some tegument proteins) into the nucleus while the capsid shell remains outside or is disassembled at the pore. This "genome delivery without capsid entry" strategy minimizes exposure of viral nucleic acid to cytosolic innate sensors.

The distinction matters for drug design: drugs that stabilize the capsid (capsid assembly inhibitors such as lenacapavir for HIV, and investigational picornavirus capsid stabilizers like pleconaril) exploit the requirement that the capsid must both assemble correctly and disassemble correctly — a metastable equilibrium that small molecules can freeze.

## 3.3 GENOME REPLICATION BY BALTIMORE CLASS

Baltimore's classification (Part 001, §2) groups viruses by the form of their genome and the pathway to mRNA. Each class has a distinct enzymatic toolkit, which determines both the viral proteins a cell must provide (none, for most viruses — they encode their own polymerases) and the antiviral drug targets available.

### 3.3.1 Class I — double-stranded DNA viruses

Replication is semiconservative and uses a viral DNA polymerase, though cellular machinery does much of the work. Two sub-strategies dominate:

- **Theta replication with defined origins.** Adenovirus, HPV, and polyomaviruses initiate at specific origins recognized by viral proteins (adenovirus E1A/E1B activate cellular machinery; HPV E1/E2 form the origin-recognition complex). Replication proceeds bidirectionally from origins, producing concatemeric intermediates resolved into unit genomes.
- **Replication with displacement loops.** Herpesviruses and poxviruses use a more complex scheme. Herpesvirus DNA replication initiates at origins within repeat regions (oriS, oriL) by the viral helicase-primase complex (UL5/UL8/UL52); leading-strand synthesis displaces the parental strand, which circularizes to form a "D-loop," allowing lagging-strand synthesis to begin — producing long concatemeric "head-to-tail" repeats that are cleaved into unit genomes at packaging. This concatemeric structure is exploited diagnostically: HSV PCR can detect junction fragments, and the terminal repeats are important for latency establishment (§3.5).

Key drug targets: viral DNA polymerases (acyclovir and related nucleoside analogs — see Part 004), and terminase complexes for genome packaging (letermovir for CMV).

### 3.3.2 Class II — single-stranded DNA viruses

Only one human pathogen matters clinically: parvovirus B19. Its genome is a linear ssDNA that is converted to a dsDNA replicative form (RF) in the nucleus using cellular DNA polymerase — the virus encodes only a small set of proteins including NS1 (a nickase/helicase essential for RF replication) and the capsid proteins VP1/VP2. The RF then serves as template for progeny ssDNA synthesis, which is packaged into capsids as it is made (or the RF is transcribed to produce the needed proteins). Because parvovirus depends almost entirely on cellular DNA synthesis machinery, it preferentially infects rapidly dividing cells — erythroid progenitors (causing aplastic crisis in sickle-cell disease), fetal myocardium, and explains tropism for bone marrow. There are no specific antivirals; treatment is supportive.

### 3.3.3 Class III — double-stranded RNA viruses

Rotavirus is the major human example; reoviruses in the Type III secretion family also use dsRNA genomes. The genome never exists as naked dsRNA in the cytoplasm — it is packaged within a double-layered capsid (inner core + outer shell for rotavirus) that contains the RdRp. Transcription occurs within the partially uncoated core: the outer capsid proteins VP7 and VP4 are removed (VP4 is cleaved by trypsin in the gut — this is why rotavirus infectivity requires intestinal proteases), the inner core (VP6) transcribes each of the 11 dsRNA segments to produce capped mRNAs that are extruded through channels in the core and translated in the cytoplasm. Newly synthesized +ssRNAs are packaged into assembling cores, and minus strands are synthesized on the +ssRNA template inside the core — the dsRNA genome is never exposed to cytosolic sensors. This compartmentalization is a general immune-evasion strategy (§3.7). Assembly produces immature double-shelled particles that mature as they traffic through the ER (rotavirus acquires its outer envelope-derived membrane from ER membranes).

### 3.3.4 Class IV — positive-sense single-stranded RNA viruses

The largest and most diverse class: picornaviruses, flaviviruses, coronaviruses, togaviruses, retroviruses (mechanistically distinct — see §3.3.7), and many others. The +ssRNA genome is itself mRNA: upon entry, cellular ribosomes translate it directly. Three sub-strategies for genome replication exist:

- **Polyprotein strategy (picornaviruses, flaviviruses, coronaviruses).** The genome is translated as one or two giant polyproteins, which are cleaved by viral proteases (and host proteases) into functional units — proteases, polymerases, helicases, structural proteins. This strategy is economical (one mRNA serves as both genome and transcriptome) but makes the viral proteases essential and highly druggable: HCV NS3/4A protease inhibitors, SARS-CoV-2 Mpro (3CLpro) inhibitors (nirmatrelvir), and HIV protease inhibitors all exploit it. The +RNA is copied to a −RNA intermediate by the viral RdRp; the −RNA is then copied back to many +RNA genomes (antigenome strategy). Coronaviruses add complexity: a −1 ribosomal frameshift produces pp1ab from the same mRNA as pp1a, and a complex nested set of subgenomic mRNAs (produced by discontinuous transcription — the RdRp "jumps" between transcription-regulating sequences) allows expression of structural genes located distally on the genome.
- **Subgenomic RNA strategy (togaviruses, some others).** The genome is translated first into nonstructural proteins; a −RNA intermediate then serves as template for both full-length +RNA genomes and shorter subgenomic mRNAs encoding structural proteins.
- **Retroviral exception.** Retroviruses are +ssRNA but reverse-transcribe their genome into DNA before integration (§3.3.7) — they are Baltimore class VI.

Host-cell requirements are minimal — the genome is immediately translatable — which is why +ssRNA viruses dominate the emerging-virus lists: a single RNA molecule delivered to cytoplasm can bootstrap an entire infection.

### 3.3.5 Class V — negative-sense single-stranded RNA viruses

Influenza, paramyxoviruses, rhabdoviruses, filoviruses, bunyaviruses, and arenaviruses. The genome cannot be translated directly — it must first be copied into +RNA (mRNA or antigenome) by a virion-associated RdRp. This creates a fundamental packaging constraint: the RdRp must be present inside the incoming particle (virions therefore package the polymerase complex), and the genome is always encapsidated with nucleoprotein (NP) in ribonucleoprotein (RNP) complexes that serve as the transcription/replication substrate.

Two genomic architectures exist. Non-segmented −ssRNA viruses (paramyxoviruses, rhabdoviruses, filoviruses) produce a single antigenome intermediate from which all mRNAs are transcribed. Segmented −ssRNA viruses (influenza: 8 segments; bunyaviruses: 3; arenaviruses: 2) transcribe each segment into a separate mRNA. Segmentation enables reassortment — two different strains coinfecting one cell can swap segments, producing novel genotypes overnight. This is the mechanism of influenza antigenic shift (1957 H2N2, 1968 H3N2, 2009 H1N1 pandemics) and of the extreme diversity of bunyaviruses.

Transcription is sequential and cap-dependent: the RdRp binds the 5′ leader promoter, and for influenza it "steals" capped primers from host mRNAs (cap-snatching — the endonuclease activity of PB2/PB1 cleaves host mRNAs and the cap is appended to viral mRNAs). This makes the polymerase complex a rich drug target: polymerase inhibitors (baloxavir — cap-dependent endonuclease inhibitor; favipiravir, remdesivir — nucleoside analogs of the RdRp) are the newest antiviral class.

### 3.3.6 Class VI — reverse-transcribing viruses (retroviruses)

Retroviruses carry +ssRNA genomes but replicate through a DNA intermediate. The virion packages two copies of the +ssRNA genome plus the reverse transcriptase (RT) enzyme and integrase. After entry and uncoating, RT performs three enzymatic activities: RNA-dependent DNA polymerase (synthesizing −DNA on the RNA template), RNase H (degrading the RNA strand of the RNA-DNA hybrid), and DNA-dependent DNA polymerase (completing the double-stranded DNA provirus). RT lacks proofreading — its error rate (~1 error per 10⁴ bases) is the molecular basis of HIV's extraordinary mutation rate and drug-resistance evolution (§Part 004).

The resulting linear dsDNA (with long terminal repeats, LTRs, at each end) is imported into the nucleus and integrated into a host chromosome by the viral integrase, which is assisted by the pre-integration complex. Once integrated, the provirus is transcribed by cellular RNA polymerase II using the LTR promoters — the provirus becomes a permanent (latently or actively transcribed) part of the host genome. Integration is the basis of HIV persistence (the latent reservoir), the transforming potential of HTLV-1 (integration near proto-oncogenes), and the oncogenicity of HBV-like hepadnaviruses is actually via a different mechanism (§3.6). Antiretroviral drugs target every step: nucleoside/nucleotide RT inhibitors, non-nucleoside RT inhibitors (bind the RT allosterically), protease inhibitors, integrase inhibitors, entry inhibitors, and capsid inhibitors.

### 3.3.7 Class VII — reverse-transcribing DNA viruses (hepadnaviruses)

HBV is the sole human example and uses the most convoluted replication cycle known. The virion contains a partially double-stranded circular DNA genome (~3.2 kb) associated with the viral polymerase protein. Upon entry into the hepatocyte, the nucleocapsid delivers the genome to the nucleus, where it is converted to a covalently closed circular DNA (cccDNA) molecule — a minichromosome that persists in the nucleus and serves as the transcriptional template for all viral RNAs. This cccDNA is the molecular basis of HBV persistence: it is not integrated into the host genome (though integration events do occur and contribute to oncogenesis), it is not affected by most antivirals, and it has a long half-life in non-dividing hepatocytes — which is why HBV cure is so difficult.

All viral mRNAs are transcribed from cccDNA by cellular Pol II and exported to the cytoplasm. The 3.5-kb pregenomic RNA (pgRNA) is packaged into assembling nucleocapsids along with the viral polymerase; inside the capsid, RT converts pgRNA into −DNA, then the incomplete +DNA strand, producing the characteristic relaxed-circular DNA. Mature nucleocapsids are either enveloped and secreted as virions, or recycled back to the nucleus to amplify cccDNA — a futile-cycle amplification that maintains the reservoir. Replication is therefore entirely RNA-mediated at the transcriptional level but DNA-mediated at the genome level — hence "reverse-transcribing DNA virus." Drug targets: the polymerase/RT (nucleoside analogs: entecavir, tenofovir — the backbone of HBV therapy), and cccDNA itself remains undruggable.

## 3.4 ASSEMBLY AND RELEASE

Three quantitative parameters govern infection dynamics: **burst size** (progeny virions released per infected cell — typically 10²–10⁴ for lytic viruses; much lower for persistent viruses), **multiplicity of infection (MOI)** (virions per cell — determines whether infection is synchronous or asynchronous and whether defective interfering particles accumulate), and **generation time** (time from infection to release of progeny — hours for picornaviruses, days for herpesviruses). These parameters determine epidemic growth rates, the effectiveness of antiviral timing, and the kinetics of viral load in blood.

Once genomes and structural proteins are synthesized, virions must be assembled and released. Strategies fall into three broad patterns:

**Budding (enveloped viruses).** The nucleocapsid migrates to a cellular membrane — usually the plasma membrane, but for herpesviruses the nuclear and cytoplasmic membranes during nuclear egress, and for influenza the plasma membrane after M1/NEP-mediated nuclear export. Viral glycoproteins have been trafficked through the secretory pathway to that membrane; the nucleocapsid buds through it, acquiring an envelope studded with the viral glycoproteins. Budding can occur at the cell surface (HIV, influenza, paramyxoviruses — without immediately lysing the cell) or into intracellular vesicles that are then secreted (coronaviruses bud into ERGIC/Golgi-derived vesicles; the vesicle fuses with the plasma membrane to release the virion — this is why coronaviruses acquire host membrane lipids and some host proteins). The ESCRT machinery (endosomal sorting complexes required for transport) is hijacked by many viruses for the membrane-scission step of budding — HIV's p6 protein recruits ESCRT via TSG101/ALIX; this is the target of the maturation-inhibitor class.

**Cell lysis (non-enveloped viruses and some enveloped).** Picornaviruses, adenoviruses, reoviruses, and parvoviruses accumulate large numbers of progeny and lyse the cell — often via the viral protease or specific lysis proteins (adenovirus death protein ADP; poliovirus 2B/3A disrupt membranes). Lysis releases a burst of virions but kills the host cell — a trade-off that shapes pathogenesis (localized cytolysis vs. persistent shedding).

**Cell-to-cell spread (non-lytic).** Many viruses spread directly between adjacent cells without entering the extracellular space — HIV virological synapses, HSV in epithelial sheets, vaccinia actin-based motility. This evades neutralizing antibodies (which only work extracellularly) and is a major reason antibody monotherapy fails for HIV.

**Persistent/semi-continuous release.** Hepatitis viruses, herpesviruses, and HIV establish persistent infections where virions are released continuously or in periodic bursts over months to decades — the clinical basis of chronic viral disease.

## 3.5 LATENCY: THE HIDDEN GENOME

Latency is the capacity of certain viruses to persist in a non-replicating or minimally replicating state within host cells for months to decades, with the potential to reactivate. It is a defining feature of the herpesviruses, HIV, HBV, and HTLV-1, and the central obstacle to viral cure.

### 3.5.1 HSV latency — the neuronal episome

Herpes simplex virus establishes latency in sensory neurons of dorsal root and trigeminal ganglia. After initial lytic infection of epithelial cells, virions travel retrogradely along axons (dynein-mediated transport of the capsid) to the neuronal cell body. In the neuron, the viral genome circularizes and is maintained as an **episome** — a circular, non-integrated, chromatin-associated DNA molecule that replicates passively with the cell (using host DNA polymerase machinery during neuronal cell division — though neurons are largely post-mitotic, so the episome is essentially stable for life). The lytic genes are silenced; only the LAT (latency-associated transcript) locus is actively transcribed — an 8-kb primary transcript that is spliced into multiple non-coding RNAs (LATs) that inhibit apoptosis and promote neuronal survival, stabilizing the latent state.

Reactivation is triggered by stress, UV, fever, immunosuppression, or nerve damage: the LAT-silenced lytic gene program is reactivated by stress-activated cellular transcription factors (e.g., AP-1, NF-κB, c-Jun), producing infectious virus that travels anterogradely down the axon to the skin. The latency-reactivation cycle is why HSV causes recurrent cold sores and genital ulcers, and why daily suppressive acyclovir (which inhibits lytic replication but does not affect the episome) reduces but does not eliminate recurrences. The episome persists as a nuclear minichromosome — the target of investigational latency-reversing agents (HDAC inhibitors, bromodomain inhibitors) that aim to force reactivation followed by immune clearance ("shock and kill").

### 3.5.2 HIV latency — the resting CD4+ T-cell reservoir

HIV establishes latency primarily in resting memory CD4+ T cells — long-lived cells that circulate for years and do not divide. The mechanism: when an activated CD4+ T cell is infected, the pre-integration complex can enter the nucleus; if the cell returns to quiescence before transcription begins, the integrated provirus remains transcriptionally silent because the host cell lacks the activated transcriptional environment (NF-κB, p-TEFb) required for Tat-driven HIV transcription. The provirus is not mutated — it is intact and replication-competent — but dormant, invisible to both antiretroviral drugs (which target active replication) and immune surveillance (no viral proteins expressed to present as antigens).

This reservoir is the barrier to HIV cure: even with perfectly suppressive ART, the latent provirus persists, and stopping ART leads to rebound viremia within weeks. Strategies to eliminate it include: "kick and kill" (latency-reversing agents to force reactivation, then immune clearance), gene editing (excising proviral DNA), and immune-based approaches (broadly neutralizing antibodies, therapeutic vaccines). As of the time of writing, no cure has been achieved; two cases (Berlin/London patients, who received CCR5-Δ32 stem-cell transplants for cancer) have been cured of HIV — proof of concept that reservoir elimination is possible in principle.

### 3.5.3 HBV persistence — cccDNA

HBV's persistence mechanism is the cccDNA minichromosome in hepatocyte nuclei (§3.3.7). cccDNA is extraordinarily stable — its half-life in non-dividing hepatocytes is estimated at months to years, and because hepatocytes turn over slowly (~1% per day in adults), cccDNA can persist for decades. Nucleos(t)ide analogs (entecavir, tenofovir) suppress viral replication but do not eliminate cccDNA — they only prevent new virion production; infected hepatocytes can be cleared by immune-mediated killing or liver regeneration, but the reservoir persists. This is why HBV treatment is typically lifelong and why "functional cure" (loss of HBsAg, undetectable HBV DNA without treatment) is rare but possible. Cure strategies in development target cccDNA directly (gene editing, capsid assembly modulators that block pgRNA packaging, immune modulators like siRNAs against viral mRNAs and TLR agonists that activate innate immunity).

### 3.5.4 Other latency/persistence models

- **VZV** reactivates from dorsal root ganglia to cause shingles — same neuronal latency mechanism as HSV but with a much longer latency period (decades).
- **EBV** persists in memory B cells as an episome expressing a limited latency program (EBNA1, LMP1/2 in latency III; EBNA3 family; different programs in different cell types) — the basis of infectious mononucleosis, PTLD in transplant recipients, and oncogenesis.
- **CMV** persists in myeloid cells and endothelial cells with periodic reactivation.
- **HTLV-1** integrates into T-cell chromosomes and persists clonally — the basis of adult T-cell leukemia.
- **Adenovirus** can persist in lymphoid tissue; **BK virus** in renal tubular cells (reactivating in immunosuppression to cause nephropathy).

## 3.6 ONCOGENIC VIRUSES: MECHANISMS OF VIRAL CANCER

Approximately 15–20% of human cancers have a viral etiology. Oncogenic viruses do not carry classical oncogenes; instead they produce proteins that dysregulate cell-cycle control, inhibit apoptosis, and drive genomic instability. The mechanisms are specific to each virus:

### 3.6.1 HPV — E6 and E7 oncoproteins

High-risk HPV types (16, 18, 31, 33, 45, etc.) cause cervical, anal, oropharyngeal, vulvar, vaginal, and penile cancers. The E6 and E7 oncoproteins are the oncogenic drivers:

- **E7** binds and degrades the retinoblastoma protein (pRB) via the ubiquitin-proteasome pathway (E7 recruits the E3 ligase complex containing Cullin-2). pRB normally sequesters the E2F transcription factors; its degradation releases E2F, driving uncontrolled S-phase entry and proliferation. E7 also binds and inhibits the p21 and p27 CDK inhibitors, further removing cell-cycle brakes.
- **E6** binds the p53 tumor suppressor via the E6AP ubiquitin ligase, targeting p53 for degradation — eliminating the cell's primary response to DNA damage and oncogenic stress. E6 also activates telomerase (hTERT) and interferes with apoptosis pathways.

Together E6/E7 transform cervical epithelial cells: E7 drives proliferation, E6 prevents the resulting genomic instability from triggering p53-mediated arrest or apoptosis. The E2 protein normally represses E6/E7 transcription; loss of E2 function (common when HPV DNA integrates into the host genome, disrupting the E2 open reading frame) leads to constitutive E6/E7 expression — integration is a key step in carcinogenesis. HPV-associated cancers require persistent infection (years to decades) because most infections are cleared by cell-mediated immunity; only ~10% of persistent infections progress, and progression takes 10–20 years on average. The HPV vaccine prevents infection entirely — the most effective cancer-prevention vaccine ever developed.

### 3.6.2 EBV — LMP1, EBNA, and B-cell transformation

Epstein-Barr virus is associated with Burkitt lymphoma, nasopharyngeal carcinoma, Hodgkin lymphoma, and post-transplant lymphoproliferative disorder (PTLD). EBV infects B cells and establishes different latency programs depending on the cellular context:

- **Latency III (immunoblasts):** expresses all EBV latency genes — EBNA1–6, LMP1, LMP2 — plus the viral miRNAs. This program drives B-cell proliferation and is the target of immune control (cytotoxic T cells recognize EBV antigens). In immunocompromised hosts (transplant recipients, HIV patients), failure of T-cell control allows uncontrolled proliferation → PTLD.
- **Latency II (Hodgkin lymphoma, nasopharyngeal carcinoma):** expresses EBNA1, LMP1, LMP2, and EBERs but not EBNA3 family or EBNA2 — a more restricted program.
- **Latency I (Burkitt lymphoma):** expresses only EBNA1 (needed for episome maintenance) — the other latency genes are silenced; Burkitt lymphoma arises when c-Myc is dysregulated by chromosomal translocation (t(8;14) placing c-Myc under IgH enhancer control) in an EBV-infected B cell.

**LMP1** is the primary oncogenic driver: it is a constitutively active mimic of the CD40 receptor, engaging TRAF and NF-κB signaling to deliver continuous survival and proliferation signals independent of antigen. **EBNA2** is a transcriptional activator that upregulates c-Myc and other growth genes. **EBNA3C** cooperates in cell-cycle dysregulation. **EBERs** (EBV-encoded small RNAs) and viral miRNAs modulate host gene expression. In nasopharyngeal carcinoma, the mechanism is less clear — EBV infection of epithelial cells with a restricted latency program, combined with environmental cofactors (nitrosamines from preserved foods, HLA susceptibility alleles).

### 3.6.3 HBV — integration and HBx

HBV causes hepatocellular carcinoma through multiple mechanisms: (1) chronic inflammation and cirrhosis (the dominant pathway — decades of immune-mediated hepatocyte turnover selects for p53 and other mutations); (2) integration of HBV DNA fragments into the host genome, which can disrupt tumor suppressors or activate oncogenes near integration sites; (3) the HBx protein, a small regulatory protein that transactivates viral and cellular promoters, interferes with p53, and promotes genomic instability. The relative contribution of each pathway is debated; integration and HBx are likely cofactors rather than sole causes. HBV vaccination prevents the chronic infection that drives most HCC.

### 3.6.4 HTLV-1 — Tax and clonal proliferation

HTLV-1 infects CD4+ T cells and causes adult T-cell leukemia/lymphoma (ATLL) in ~5% of carriers after a latency of 20–50 years. The Tax protein is the oncogenic driver: it transactivates viral and cellular promoters (via NF-κB, CREB pathways), inhibits p53, and dysregulates the cell cycle. HTLV-1 integration into the T-cell genome is clonal — each infected cell carries the provirus at a specific site — and ATLL arises when a clone acquires additional mutations. Tax is also immunosuppressive, contributing to HTLV-1-associated myelopathy (HAM/TSP) — a progressive neuroinflammatory disease. Unlike HIV, HTLV-1 does not cause AIDS but causes leukemia and neurological disease; transmission is primarily through breast milk, blood transfusion, and sexual contact.

### 3.6.5 Other oncogenic viruses

- **Kaposi sarcoma herpesvirus (HHV-8/KSHV):** causes Kaposi sarcoma (especially in HIV/AIDS), primary effusion lymphoma, and Castleman disease. Its latency-associated nuclear antigen (LANA) maintains the episome; viral miRNAs and the K1/K15 signaling proteins drive angiogenesis and proliferation. KSHV is necessary but not sufficient — co-factors include HIV immunosuppression (loss of immune control) and host genetic susceptibility.
- **Merkel cell polyomavirus (MCPyV):** integrated into the host genome in ~80% of Merkel cell carcinomas; the large T antigen inactivates pRB and p53 pathways. Most people are infected asymptomatically; cancer arises in rare immunosuppressed individuals.
- **SV40** (simian virus 40): a polyomavirus that contaminated early polio vaccines; its large T antigen inactivates pRB/p53. Epidemiological evidence for human cancer causation is weak, but SV40-like sequences are found in some human tumors — a continuing but unresolved question.
- **Hepatitis C virus:** causes HCC via chronic inflammation and cirrhosis (no direct oncogenic protein identified, though core protein may have oncogenic properties).
- **Human papillomavirus types not covered by the vaccine** (e.g., some types in the alpha genus) contribute to a minority of cancers.

## 3.7 VIRAL IMMUNE EVASION: THE ARMS RACE AT THE MOLECULAR LEVEL

The host immune system has evolved multiple layers of antiviral defense; viruses have evolved countermeasures for nearly every one. Understanding immune evasion is essential to understanding viral pathogenesis and to designing effective vaccines and immunotherapies.

### 3.7.1 Evasion of innate immunity

**Interferon antagonism.** The interferon (IFN) system is the first line of defense — viral infection triggers pattern recognition receptors (TLRs, RIG-I/MDA5, cGAS-STING) that induce type I interferons, which establish an "antiviral state" in neighboring cells. Nearly every successful virus encodes IFN antagonists:

- Influenza NS1 binds double-stranded RNA and inhibits RIG-I activation; it also sequesters TRIM25 (the RIG-I ubiquitin ligase).
- Hepatitis C NS3/4A cleaves MAVS and TRIF (key adaptor proteins in the RIG-I and TLR3 pathways); NS5A inhibits PKR.
- HIV Vpu downregulates BST-2/tetherin (which retains budding virions on the cell surface); Vif degrades APOBEC3G/3F (cytidine deaminases that hypermutate viral DNA); Nef downregulates MHC-I (reducing CD8 T-cell recognition).
- Herpesviruses encode multiple IFN antagonists: HSV ICP0 degrades certain host proteins; CMV encodes a decoy receptor (UL144) for TNF, and proteins that interfere with NK cell activation.
- SARS-CoV-2 ORF6 blocks IFN signaling by sequestering IRF3; ORF3b inhibits interferon production; NSP1 blocks host translation.

**Natural killer cell evasion.** NK cells kill cells that have lost MHC-I expression ("missing self" recognition) — a strategy viruses use to hide from CD8 T cells but that exposes them to NK cells. Viruses counter by encoding MHC-I homologs (CMV UL18) that engage inhibitory NK receptors, or by producing ligands that activate NK inhibitory pathways.

**Complement evasion.** Many viruses encode complement regulatory proteins or incorporate host complement regulators into their envelopes.

### 3.7.2 Evasion of adaptive immunity

**Antigenic variation.** The most spectacular evasion: influenza's antigenic drift/shift (§3.3.5); HIV's extreme mutation rate producing escape variants under immune and drug pressure; HCV's hypervariable region 1; trypanosome VSG switching (not viral but analogous). These generate viral quasi-species — clouds of related variants — from which escape mutants are selected.

**Latency and persistence.** Latent viruses (HSV, HIV, EBV, VZV) express few or no viral proteins, rendering them invisible to immune surveillance — the basis of lifelong persistence.

**MHC downregulation.** Many viruses reduce MHC-I surface expression to avoid CD8 T-cell recognition: HIV Nef, adenovirus E3-19K, CMV US2/US3/US6/US11 proteins retain or degrade MHC-I. This creates selective pressure for NK cells, which viruses then counter as above — an ongoing molecular arms race.

**Immunosuppression.** Some viruses directly suppress immune function: HIV destroys CD4+ T cells; measles causes a transient but profound immunosuppression ("immune amnesia" — measles deletes memory B cells, causing increased susceptibility to other infections for months); HTLV-1 Tax and HBV proteins modulate immune signaling.

**Molecular mimicry and decoys.** Viruses produce proteins that mimic host molecules (viroceptors, virokines) or decoy ligands that misdirect immune responses.

### 3.7.3 Implications for therapy and vaccines

Immune evasion explains several clinical phenomena: why HIV cannot be cleared by immune responses alone; why influenza vaccines must be reformulated annually; why HCV reinfection is possible after cure; why immunocompromised patients suffer severe disease from viruses that are benign in healthy hosts (CMV, EBV-PTLD, BK virus); and why therapeutic vaccines and broadly neutralizing antibodies are the frontier of HIV cure research. Vaccine design must overcome evasion — modern vaccines target conserved epitopes (the "Achilles heel" approach) or use platforms that induce broad responses (mRNA vaccines).

---

## 3.8 TEMPORAL DYNAMICS AND THE ECLIPSE PERIOD

The replication cycle is not continuous but phased: attachment and entry occur within minutes; uncoating within the first hour; the **eclipse period** — the interval between entry and the first appearance of progeny virions — ranges from ~4 hours (picornaviruses, some +ssRNA viruses) to ~12–24 hours (herpesviruses, poxviruses) and even longer for complex viruses. The eclipse period is when only viral components (not intact virions) are detectable — the basis of the classical one-step growth curve used since Ellis and Delbrück's 1939 phage experiments, and still used to characterize viral kinetics today. The duration of eclipse reflects the complexity of the replication program: simple +ssRNA viruses with small genomes replicate fastest; complex DNA viruses with large genomes and multiple regulatory layers take longest. For therapy, the eclipse period defines the window in which antivirals are most effective — before progeny virus is released and spreads.

## 3.9 REPLICATION COMPARTMENTS AND HOST-CELL REMODELING

Viruses do not replicate in the open cytoplasm; they remodel the cell into specialized compartments that concentrate viral and host factors while excluding innate sensors. The best-characterized examples:

- **Picornavirus replication organelles:** enterovirus and rhinovirus infection induces membrane rearrangements — vesicles derived from ER and Golgi membranes — that concentrate RdRp, template RNA, and lipids needed for replication. These "replication organelles" are physically separated from cytosolic innate sensors; the viral proteins 3A and 3AB remodel membranes, and the organelles acquire autophagosome-like features. Blocking organelle formation is an antiviral strategy.
- **Coronaviravirus double-membrane vesicles (DMVs):** coronaviruses induce ER-derived double-membrane vesicles that house the replication-transcription complex — protecting dsRNA replication intermediates from RIG-I/MDA5 detection. The viral nonstructural proteins (nsp3, nsp4, nsp6) drive DMV formation. DMVs also serve as the scaffold for the large coronavirus transcriptome.
- **Hepatitis C "membranous web":** HCV NS4B and NS5A remodel ER membranes into a specialized compartment containing the replication complex; the web sequesters dsRNA intermediates and concentrates NS5B polymerase.
- **Herpesvirus nuclear replication compartments:** HSV induces the formation of replication compartments within the nucleus — subnuclear domains where viral DNA synthesis is concentrated and where host chromatin is reorganized. These compartments also serve as sites of capsid assembly.
- **Poxvirus factories:** poxviruses replicate entirely in the cytoplasm and induce the formation of large "viral factories" — electron-dense cytoplasmic regions where genome replication, transcription, and assembly occur in a defined spatial sequence.
- **Flavivirus replication complexes** similarly associate with ER membranes.

This compartmentalization is a universal immune-evasion strategy: dsRNA intermediates, viral RNA/DNA, and nascent proteins are physically sequestered from pattern-recognition receptors. It also explains why drugs targeting viral proteins that mediate membrane remodeling (e.g., HCV NS5A inhibitors that disrupt the membranous web) are effective — they attack the replication architecture itself.

## 3.10 HOST-CELL SHUTOFF AND RESOURCE APPROPRIATION

Viruses must commandeer the host cell's machinery: ribosomes, nucleotides, membranes, energy. Many encode "host shutoff" proteins that degrade or inhibit host processes:

- **Herpes simplex virus** induces host protein synthesis shutoff via the vhs (virion host shutoff) protein (UL41), an endoribonuclease that degrades host mRNA — freeing ribosomes for viral translation.
- **Influenza NS1** inhibits host mRNA processing and export (blocking the cellular cleavage/polyadenylation machinery), while cap-snatching deprives host mRNAs of their 5′ caps.
- **Poliovirus 2A protease** cleaves eIF4G, the cap-binding translation initiation factor — shutting down host cap-dependent translation while viral RNA (which has an internal ribosome entry site, IRES) continues to be translated.
- **SARS-CoV-2 NSP1** blocks host mRNA translation by binding the ribosomal entry channel.
- **HIV Vpu/Nef** downregulate surface receptors and modulate intracellular trafficking.

Host shutoff serves two purposes: it diverts resources to viral replication and it suppresses expression of host antiviral proteins. It also explains the rapid cytopathic effect of many lytic viruses — the cell is effectively starved of its own gene products.

## 3.11 SUMMARY OF MECHANISTIC PRINCIPLES

| Step | Key mechanisms | Drug/vaccine targets |
|------|---------------|---------------------|
| Attachment | Receptor binding (CD4/CCR5, ACE2, sialic acid, integrins) | Entry inhibitors (maraviroc, enfuvirtide, COVID-19 entry blockers) |
| Fusion/entry | pH-dependent endosomal fusion, direct fusion, pore formation | Fusion inhibitors, endosomal escape blockers |
| Uncoating | Capsid disassembly, genome release | Capsid stabilizers (lenacapavir, pleconaril class) |
| Replication | DNA pol, RdRp, RT, integrase — per Baltimore class | Nucleoside analogs, polymerase inhibitors, integrase inhibitors |
| Transcription/translation | Polyprotein cleavage, subgenomic RNAs, cap-snatching | Protease inhibitors, polymerase inhibitors |
| Assembly | Capsid self-assembly, genome packaging | Assembly inhibitors, terminase inhibitors |
| Budding/release | ESCRT hijacking, membrane scission | Maturation inhibitors |
| Latency | Episomes (HSV), provirus (HIV), cccDNA (HBV) | Latency-reversing agents, gene editing |
| Oncogenesis | E6/E7, LMP1/EBNA, Tax, integration | Prevention (vaccines), targeted therapy |
| Immune evasion | IFN antagonism, antigenic variation, MHC downregulation | Broadly neutralizing antibodies, conserved-epitope vaccines |

---

## NEXT INSTALLMENT

Part 004 will cover clinical virology in depth: antiviral pharmacology (mechanism classes with representative drugs, pharmacokinetics, resistance mutations), antiviral stewardship, vaccine platform immunology and examples, diagnostic methods in detail (PCR quantification, antigen tests, serology interpretation, viral culture decline), emerging-virus surveillance, and One Health virology.
