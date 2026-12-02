---
title: "DOMAIN 27 — MEDICAL VIROLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_027/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
domain: Medical Virology
status: "IN PROGRESS — deepening installment"
scope: "Antiviral pharmacology in mechanism-level detail (all major drug classes with representative agents and resistance), antiviral stewardship, vaccine platform immunology, diagnostic virology in depth (PCR quantification, antigen tests, serology interpretation, viral culture decline), emerging-virus surveillance, and One Health virology."
---
# DOMAIN 27 — MEDICAL VIROLOGY

## DEEPENING INSTALLMENT — PART 004: CLINICAL VIROLOGY — PHARMACOLOGY, DIAGNOSTICS, AND PUBLIC HEALTH

**Domain:** Medical Virology
**Status:** IN PROGRESS — deepening installment
**Scope:** Antiviral pharmacology in mechanism-level detail (all major drug classes with representative agents and resistance), antiviral stewardship, vaccine platform immunology, diagnostic virology in depth (PCR quantification, antigen tests, serology interpretation, viral culture decline), emerging-virus surveillance, and One Health virology.

---


## 4.1 ANTIVIRAL PHARMACOLOGY: MECHANISMS IN DETAIL

Antiviral drugs differ from antibiotics in a fundamental way: viruses are obligate intracellular parasites that use the host cell's machinery for most functions, so the window for selective toxicity is narrower. Successful antivirals target viral proteins or processes with no host equivalent — polymerases, proteases, integrases, entry/fusion machinery, ion channels. The pharmacological principles (absorption, distribution, metabolism, excretion, pharmacodynamics) apply as in all drug classes; what follows is the virological specificity.

### 4.1.1 Nucleoside and nucleotide analogs (chain terminators)

The oldest and largest antiviral class. Nucleoside analogs are modified versions of natural nucleosides (or nucleoside monophosphates, for nucleotide analogs) that are phosphorylated by cellular or viral kinases to their triphosphate forms, then incorporated by the viral polymerase into the growing nucleic acid chain. Once incorporated, they cause chain termination (because they lack a 3′-OH group) or act as chain terminators after incorporation of one or more additional nucleotides. Selectivity arises because viral polymerases incorporate the analogs far more efficiently than host polymerases — the analogs are "prodrugs" that require activation by viral or cell-type-specific kinases.

**Mechanism classes by target:**

- **DNA polymerase inhibitors (herpesviruses, HBV):** Acyclovir (and its prodrugs valacyclovir, famciclovir) is phosphorylated by the viral thymidine kinase (TK) — an enzyme with no mammalian equivalent for this substrate — then by cellular kinases to acyclovir triphosphate, which competes with dGTP and terminates DNA synthesis. Because activation requires viral TK, acyclovir is selectively toxic to HSV/VZV-infected cells — one of the cleanest examples of virus-selective drug design. Ganciclovir similarly targets CMV (phosphorylated by the CMV UL97 kinase) but is more toxic because it also affects cellular polymerases at high concentrations. Cidofovir is a nucleotide analog (already phosphorylated, bypassing the kinase requirement) active against CMV and adenovirus but nephrotoxic. Letermovir inhibits the CMV terminase complex (UL56/UL89) — blocking genome packaging rather than polymerization — a newer mechanism.
- **HBV polymerase inhibitors:** Entecavir and tenofovir (TDF/TDF alafenamide) are nucleos(t)ide analogs that inhibit the HBV reverse transcriptase/pol. Tenofovir alafenamide achieves higher intracellular concentrations with less renal/bone toxicity than TDF. Lamivudine, telbivudine, and adefovir are older alternatives with higher resistance rates. These drugs suppress replication but do not eliminate cccDNA (§3.5.3) — they must be taken for years and resistance can emerge (entecavir resistance requires multiple mutations; tenofovir resistance is rare but reported).
- **HIV reverse transcriptase inhibitors:** Nucleoside RT inhibitors (NRTIs): zidovudine (AZT — the first antiretroviral, 1987), lamivudine (3TC), emtricitabine, abacavir, tenofovir (TDF/TAF), didanosine (ddI — obsolete), zalcitabine (ddC — obsolete), stavudine (d4T — obsolete). NRTIs are triphosphorylated and incorporated by RT, causing chain termination. Because RT lacks proofreading, resistance mutations emerge rapidly if therapy is incomplete — the basis of combination ART (≥3 drugs from ≥2 classes) to prevent resistance.
- **HCV NS5B polymerase inhibitors:** Sofosbuvir is a nucleotide analog that inhibits the HCV NS5B RdRp — chain-terminating the growing RNA strand. Combined with NS5A inhibitors (ledipasvir, velpatasvir, pibrentasvir, daclatasvir) and/or NS3/4A protease inhibitors (simeprevir, grazoprevir, glecaprevir), sofosbuvir-based regimens achieve >95% cure rates for all HCV genotypes in 8–12 weeks — one of the greatest triumphs of modern antivirals.
- **Influenza polymerase inhibitors:** Baloxavir marboxil is a prodrug of baloxavir acid, which inhibits the cap-dependent endonuclease activity of the influenza polymerase (PB2 subunit) — preventing cap-snatching and viral mRNA synthesis. It is active against influenza A and B and has a long half-life (single-dose treatment). Favipiravir and remdesivir are nucleoside/nucleotide analogs that inhibit RdRp — remdesivir was the first approved antiviral for COVID-19 (though its clinical benefit is modest), favipiravir is approved in Japan and used investigationally for other RNA viruses.
- **SARS-CoV-2 polymerase inhibitors:** Nirmatrelvir (with ritonavir boosting — Paxlovid) inhibits the Mpro/3CLpro protease; remdesivir inhibits RdRp; molnupiravir is a mutagenic nucleoside analog that introduces errors into the viral genome (error catastrophe) — a different mechanism: it doesn't terminate the chain but increases the mutation rate beyond viability.

### 4.1.2 Non-nucleoside inhibitors (allosteric)

Non-nucleoside inhibitors bind the target enzyme at sites other than the active site, inducing conformational changes that reduce activity. Examples:

- **Non-nucleoside RT inhibitors (NNRTIs) for HIV:** Nevirapine, efavirenz, etravirine, rilpivirine, doravirine. They bind a hydrophobic pocket near the RT active site (the "NNRTI pocket"). NNRTIs have a low barrier to resistance (single mutations — e.g., K103N for nevirapine/efavirenz) and cannot be used in pre-exposure prophylaxis alone. Efavirenz was a mainstay of first-line ART for years; its neuropsychiatric side effects led to replacement by better-tolerated agents.
- **Non-nucleoside polymerase inhibitors:** Dasabuvir (HCV NS5B non-nucleoside inhibitor) — largely superseded by sofosbuvir-based regimens.

### 4.1.3 Protease inhibitors

Viral proteases are essential for processing polyproteins into functional units. Inhibiting them produces immature, non-infectious virions. The first HIV protease inhibitors (saquinavir, 1995; ritonavir, indinavir) transformed AIDS from a death sentence to a chronic disease. Mechanisms:

- **HIV protease inhibitors:** Atazanavir, darunavir, lopinavir/ritonavir, etc. The ritonavir-boosted regimens use low-dose ritonavir to inhibit CYP3A4 metabolism of the primary protease inhibitor, increasing its half-life — a pharmacokinetic trick unique to HIV therapy.
- **HCV NS3/4A protease inhibitors:** Telaprevir, boceprevir (first-generation, 2011 — high side-effect burden), simeprevir, grazoprevir, glecaprevir, voxilaprevir — used in combination with sofosbuvir and NS5A inhibitors for pan-genotypic cure.
- **SARS-CoV-2 Mpro inhibitors:** Nirmatrelvir (Paxlovid) — the first oral antiviral effective against COVID-19; the viral main protease is highly conserved and essential, making it an excellent target. Ensitrelvir (approved in Japan) is another Mpro inhibitor.

Protease inhibitors share a common mechanism — they are peptidomimetic or non-peptidomimetic molecules that occupy the protease active site — and share common resistance mechanisms: mutations in the protease active site that reduce drug binding while preserving catalytic function (e.g., HIV protease mutations at positions 46, 82, 84; HCV NS3 mutations at positions 155, 156, 168).

### 4.1.4 Integrase inhibitors (HIV)

HIV integrase catalyzes two reactions: 3′-processing (removing two nucleotides from each viral DNA end) and strand transfer (joining viral DNA to host DNA). Integrase strand-transfer inhibitors (INSTIs) — raltegravir (first, 2007), elvitegravir, dolutegravir, bictegravir — bind the integrase-DNA complex and prevent strand transfer, leaving unintegrated linear viral DNA that is degraded or fails to produce virus. INSTIs have a high barrier to resistance (require multiple mutations) and are the preferred third agent in modern ART regimens (with NRTI backbone). Cabotegravir is a long-acting injectable INSTI for PrEP and treatment — enabling monthly or bimonthly dosing. INSTI resistance mutations (e.g., R263K, G140S/Q148H for raltegravir; S153Y for dolutegravir) emerge rarely but are concerning.

### 4.1.5 Entry and fusion inhibitors

- **CCR5 antagonists (HIV):** Maraviroc blocks gp120 binding to CCR5 — effective only against R5-tropic virus (not X4-tropic). Tropism testing is required before use. It does not block CXCR4-tropic virus, so it's not for patients with X4-tropic virus.
- **Fusion inhibitors (HIV):** Enfuvirtide (T-20) is a 36-amino-acid peptide that binds gp41 and prevents the six-helix bundle formation required for membrane fusion. It must be injected twice daily and is used only in salvage therapy — effective but impractical.
- **Attachment inhibitors (HIV):** Ibalizumab is a monoclonal antibody that binds CD4 and prevents gp120 engagement — IV infusion every 2 weeks; used in multidrug-resistant HIV.
- **Post-attachment inhibitors:** Lenacapavir is a capsid inhibitor that blocks HIV capsid assembly and nuclear entry — a new mechanism class. It is administered subcutaneously every 6 months — the longest-acting antiretroviral.
- **Influenza entry:** The M2 ion channel blockers (amantadine, rimantadine) are obsolete due to near-universal resistance (S31N mutation in M2). Neuraminidase inhibitors (oseltamivir, zanamivir, peramivir, laninamivir) block the release of progeny virions from infected cells — preventing spread. Resistance (H275Y in N1, R292K in N2) emerges under drug pressure but is less common than M2 resistance.
- **SARS-CoV-2 entry:** No approved entry inhibitors as of writing, though investigational agents target ACE2 binding or TMPRSS2.

### 4.1.6 Capsid and assembly inhibitors

HIV capsid inhibitors (lenacapavir) bind the capsid protein and prevent proper capsid assembly and nuclear entry — a mechanism distinct from all other ART classes. For picornaviruses, capsid-binding inhibitors (pleconaril — never approved due to modest efficacy; vapendavir investigational) stabilize the capsid and prevent uncoating. For HBV, capsid assembly modulators (CAMs — e.g., bulevirtide is an entry inhibitor; CAMs like lonafarnib-class molecules) misdirect nucleocapsid assembly, preventing pgRNA packaging and cccDNA amplification — an investigational strategy targeting the cccDNA reservoir.

### 4.1.7 Clinical regimen architecture — HIV ART and HCV DAA

Modern antiviral therapy is almost always combination therapy, and the specific regimens illustrate the pharmacological principles:

**HIV ART:** The standard is ≥3 drugs from ≥2 classes to prevent resistance. Current preferred regimens (per DHHS/WHO guidelines) are integrase-inhibitor-based: e.g., bictegravir/tenofovir alafenamide/emtricitabine (Biktarvy — single-tablet regimen), dolutegravir plus two NRTIs (TDF/FTC or TAF/FTC), or dolutegravir plus lamivudine (two-drug regimen — sufficient because dolutegravir's high barrier to resistance). The NRTI backbone provides the "brakes" on viral replication while the INSTI provides the potent third agent. Older regimens (protease-inhibitor-based, NNRTI-based) remain for specific situations (resistance, drug interactions, cost). Key pharmacological issues: drug-drug interactions (rifampin for TB — requires dose adjustment or alternative ART; PPIs reduce absorption of some integrase inhibitors; ritonavir/cobicistat boosting affects many co-medications); renal and bone toxicity of tenofovir disoproxil (mitigated by TAF); abacavir hypersensitivity (HLA-B*5701 screening required — a pharmacogenomic test).

**HCV DAA:** Modern regimens are 8–12 weeks of 2–3 drugs achieving >95% sustained virologic response (SVR — undetectable HCV RNA 12 weeks after treatment completion, equivalent to cure). Examples: glecaprevir/pibrentasvir (pan-genotypic, 8 weeks for treatment-naive without cirrhosis), sofosbuvir/velpatasvir (pan-genotypic), sofosbuvir/ledipasvir (genotypes 1,4,5,6). Prior to DAAs, HCV treatment was pegylated interferon + ribavirin — 48 weeks, ~50% cure, severe side effects. The DAA revolution demonstrates how targeting multiple viral proteins simultaneously (NS5A + NS5B + NS3/4A) achieves cure without the resistance problems of monotherapy.

**HBV therapy:** Nucleos(t)ide analogs — entecavir or tenofovir alafenamide first-line; tenofovir disoproxil where TAF unavailable. Unlike HIV/HCV, HBV treatment is usually lifelong because cccDNA persists. Treatment goals: undetectable HBV DNA, normalization of ALT, HBeAg seroconversion (where applicable), and prevention of cirrhosis/HCC. Pegylated interferon can induce finite treatment courses in select patients but has significant side effects.

**Influenza antivirals:** Oseltamivir (oral), zanamivir (inhaled — contraindicated in asthma/COPD), peramivir (IV — hospital use), baloxavir (single oral dose). Most effective when started within 48 hours of symptom onset in high-risk patients; benefit is modest (~1 day reduction in symptoms, reduced complications in high-risk). Resistance monitoring is essential (H275Y for oseltamivir).

**COVID-19 antivirals:** Nirmatrelvir/ritonavir (Paxlovid — oral, 5 days, within 5 days of symptom onset, high-risk patients; significant drug interactions via CYP3A4 — ritonavir is a potent CYP3A4 inhibitor); remdesivir (IV, 3 days for non-hospitalized or longer for hospitalized); molnupiravir (oral, 5 days — lower efficacy, mutagenic mechanism). Monoclonal antibodies were effective against early variants but are largely obsolete due to immune escape mutations.

### 4.1.8 Pharmacokinetics and pharmacodynamics principles

Antiviral pharmacology follows standard PK/PD principles but with virus-specific considerations:

- **Prodrugs:** Many antivirals are prodrugs requiring activation — acyclovir → acyclovir triphosphate (viral TK + cellular kinases); sofosbuvir → GS-461203 (hydrolysis + phosphorylation); tenofovir alafenamide → tenofovir diphosphate (intracellular); baloxavir marboxil → baloxavir acid (hydrolysis). Prodrug design improves oral bioavailability and reduces toxicity.
- **Tissue penetration:** Antivirals must reach the site of infection — CNS penetration for HSV encephalitis (acyclovir penetrates poorly — high doses needed; foscarnet penetrates better); ocular penetration for herpes keratitis (topical acyclovir); respiratory penetration for influenza.
- **Intracellular activation:** Nucleoside analogs require phosphorylation to triphosphate forms — the rate-limiting step is often the first phosphorylation (by viral or cellular kinases); the triphosphate competes with natural nucleotides at the polymerase active site.
- **Half-life and dosing:** Once-daily dosing is preferred for adherence (dolutegravir, bictegravir, baloxavir single-dose); long-acting formulations (cabotegravir injectable every 2 months for PrEP; lenacapavir every 6 months) are transforming HIV prevention and treatment.
- **Drug interactions:** HIV ART has the most complex interaction profile — CYP3A4, CYP2B6, UGT, P-gp, BCRP interactions are common; the "drug interaction checker" is essential for HIV patients on ART with other medications (statins, PPIs, anticonvulsants, herbal supplements). HCV DAAs also have significant interactions (with acid-reducing agents, statins, certain antibiotics).
- **Resistance and adherence:** The relationship between drug exposure and resistance selection is governed by the "mutant selection window" — drug concentrations must stay above the threshold that prevents resistance emergence. Suboptimal adherence → resistance → treatment failure. This is why ART requires ≥95% adherence and why directly observed therapy was used for early HIV treatment.

### 4.1.9 Polymerase inhibitors — the newest class

Beyond nucleoside analogs, direct-acting polymerase inhibitors target the viral polymerase protein itself:

- **Influenza cap-dependent endonuclease inhibitors:** Baloxavir (above).
- **HCV NS5B non-nucleoside inhibitors:** Dasabuvir, sofosbuvir is nucleoside; the non-nucleoside class (deleobuvir — discontinued) binds the polymerase thumb domain.
- **SARS-CoV-2 RdRp inhibitors:** Remdesivir (nucleotide analog), molnupiravir (mutagen), and investigational agents.
- **HIV RT non-nucleoside inhibitors:** Above.

### 4.1.10 Host-directed and immunomodulatory antivirals

- **Interferons:** Pegylated interferon-alpha was the backbone of HCV therapy before DAAs and is still used for HBV (with nucleos(t)ides) and some arbovirus infections. It has significant side effects (flu-like symptoms, depression, cytopenias).
- **Immunoglobulins:** Pooled IVIG contains neutralizing antibodies — used for some viral infections (e.g., CMV in transplant patients where antivirals fail).
- **Monoclonal antibodies:** Palivizumab (anti-RSV F protein) for RSV prophylaxis in high-risk infants; COVID-19 monoclonals (mostly obsolete due to variants); broadly neutralizing antibodies for HIV in research.
- **Immune modulators:** Thymosin alpha-1, levamisole — limited evidence.

## 4.2 RESISTANCE MECHANISMS

Resistance is the Achilles heel of antiviral therapy. Mechanisms differ by virus and drug class:

- **HIV:** Resistance mutations in RT (M184V for lamivudine/emtricitabine; K103N for NNRTIs; thymidine analog mutations TAMs for AZT/d4T), protease (major mutations at 46/82/84), integrase (rare but emerging). Because HIV RT lacks proofreading and replicates at ~10¹⁰ virions/day in untreated infection, resistance emerges rapidly if drug levels are suboptimal — the basis of the "undetectable = untransmittable" treatment paradigm and the requirement for ≥95% adherence.
- **HCV:** Resistance-associated substitutions (RASs) in NS3/4A (e.g., Q80K for simeprevir), NS5A (e.g., Y93H, L31M — associated with virological failure), and NS5B. Modern pan-genotypic regimens have high barriers to resistance, but NS5A RASs can reduce efficacy in treatment-experienced patients.
- **Influenza:** M2 S31N (amantadine resistance — near-universal); neuraminidase H275Y (oseltamivir resistance — clade 2C H274Y in 2008 H1N1, sporadic since); polymerase mutations for baloxavir (I38 variants — emerging resistance in Japan).
- **HSV/VZV:** TK mutations (thymidine kinase-deficient or altered) confer acyclovir resistance — a concern in immunocompromised patients; foscarnet (a pyrophosphate analog that inhibits DNA polymerase directly, bypassing TK) is the salvage therapy for resistant HSV.
- **CMV:** UL97 mutations confer ganciclovir resistance; UL54 mutations confer cross-resistance to ganciclovir/cidofovir/foscarnet — a growing problem in transplant patients.
- **HBV:** Lamivudine resistance (rtM204V/I — high rates over 5 years); entecavir resistance (requires prior lamivudine resistance plus additional mutations); adefovir resistance (rtA181T/V, rtN236T); tenofovir resistance rare but emerging (rtA194T).
- **SARS-CoV-2:** Spike mutations reduce monoclonal antibody efficacy; RdRp mutations could reduce polymerase inhibitor efficacy (rare so far); Mpro mutations could reduce nirmatrelvir efficacy (emerging but uncommon).
- **HIV broadly:** Cross-resistance within classes is common; multidrug resistance requires salvage regimens with newer agents (lenacapavir, fostemsavir, ibalizumab).

## 4.3 ANTIVIRAL STEWARDSHIP

Antiviral stewardship adapts antibiotic stewardship principles to viral infections:

- **Appropriate indication:** Most viral infections are self-limited; antivirals are indicated for severe disease, high-risk patients, or specific syndromes (influenza within 48 h in high-risk; COVID-19 within 5 days in high-risk; HSV encephalitis; CMV in transplant).
- **Resistance prevention:** Complete courses, combination therapy for HIV/HCV (never monotherapy), therapeutic drug monitoring where appropriate.
- **Avoiding unnecessary use:** Influenza antivirals are overprescribed for uncomplicated illness; oseltamivir has modest benefit and significant side effects (nausea, neuropsychiatric events in children — the "Tamiflu effect" controversy); antibiotics (not antivirals) are the main driver of resistance in bacterial infections, but antiviral overuse contributes to influenza and COVID-19 resistance pressure.
- **Prophylaxis vs treatment:** Antivirals for prophylaxis (acyclovir for HSV/VZV in transplant; oseltamrel for influenza post-exposure; tenofovir/emtricitabine for HIV PrEP) require different risk-benefit analysis than treatment.
- **Access and equity:** Antiviral costs (HIV ART, HCV DAAs, COVID-19 antivirals) create disparities; generic production has reduced costs but access gaps persist in low-income countries.

## 4.4 VACCINE PLATFORMS: IMMUNOLOGICAL DETAIL

Vaccine efficacy depends on inducing the right immune response — neutralizing antibodies for extracellular pathogens, T-cell responses for intracellular pathogens, mucosal immunity for respiratory/enteric infections. Platform choice determines which responses are induced and how quickly the vaccine can be developed.

### 4.4.1 Live attenuated vaccines (LAV)

Mechanism: the vaccine virus replicates in the host, producing a limited infection that stimulates both humoral and cellular immunity — including mucosal IgA if administered orally or intranasally. The immune response is broad and durable because the vaccine mimics natural infection.

- **Attenuation methods:** serial passage in cell culture (measles, mumps, rubella, varicella); animal adaptation then reversion to human use (yellow fever 17D — developed by Theiler through 200+ passages in mouse/egg); codon deoptimization (investigational); targeted gene deletion (investigational).
- **Advantages:** strong, broad, durable immunity; often single-dose; mucosal immunity possible.
- **Disadvantages:** contraindicated in immunocompromised; rare reversion to virulence (OPV-derived poliovirus — the reason OPV is being phased out); requires cold chain.
- **Examples:** MMR, varicella, yellow fever 17D, OPV (being replaced), rotavirus (Rotarix, RotaTeq), nasal influenza (FluMist — live attenuated, contraindicated in immunocompromised and some children).

### 4.4.2 Inactivated/killed vaccines

Mechanism: the virus is chemically inactivated (formalin, β-propiolactone, UV) or killed by heat; the virion structure is preserved but it cannot replicate. Immunity is primarily humoral (antibodies); cellular immunity is weaker.

- **Advantages:** safe for immunocompromised; cannot revert to virulence.
- **Disadvantages:** weaker immunity; requires adjuvants (aluminum salts, MF59, AS03) and multiple doses/boosters; does not induce mucosal immunity as well as LAV.
- **Examples:** injectable polio (IPV — Salk), hepatitis A, rabies (cell culture-derived), Japanese encephalitis (IXIARO — inactivated), whole-cell influenza (discontinued in most countries due to reactogenicity).

### 4.4.3 Subunit and recombinant protein vaccines

Mechanism: purified viral proteins (or recombinant proteins produced in cell culture, yeast, or insect cells) are administered with adjuvants. The immune response targets only the included antigen — safe but narrower.

- **Examples:** hepatitis B (HBsAg produced in yeast — Recombivax, Engerix-B); HPV VLPs (Gardasil, Cervarix — virus-like particles assembled from L1 capsid protein); Shingrix (recombinant gE glycoprotein with AS01B adjuvant — >90% efficacy in older adults); acellular pertussis (not viral but analogous); recombinant rabies (PurA Rabies — for pre-exposure in certain contexts).
- **Advantages:** very safe (no live virus); can be produced without handling live virus; stable.
- **Disadvantages:** requires adjuvants; may require multiple doses; narrower immune response than whole-virus vaccines.

### 4.4.4 Virus-like particles (VLPs)

Mechanism: self-assembling viral capsids without the genome — structurally identical to the virion's protein shell but non-infectious. VLPs are highly immunogenic because they present the antigen in its native conformation at high density, and they cannot replicate or cause disease.

- **Examples:** HPV vaccines (Gardasil 9, Cervarix — L1 VLPs covering 9 or 2 high-risk types); HBV (contains some VLP-like particles in addition to subunit); experimental norovirus, dengue, and RSV VLPs.
- **Advantages:** non-infectious; highly immunogenic; can be produced in yeast, insect cells, or mammalian cells.
- **Disadvantages:** production cost; VLPs for complex viruses (influenza, HIV) are technically challenging.

### 4.4.5 Nucleic acid vaccines

**mRNA vaccines:** lipid-nanoparticle-encapsulated mRNA encoding the viral antigen is delivered to cells; the cells produce the antigen, which is presented to the immune system. The mRNA does not integrate into the genome and is degraded after translation.

- **Mechanism:** the LNP protects the mRNA from degradation, facilitates cellular uptake, and the encoded antigen is produced in situ — mimicking natural infection more closely than subunit vaccines. Both humoral (antibody) and cellular (T-cell) responses are induced.
- **Advantages:** rapid development (sequence-to-vaccine in weeks — demonstrated by COVID-19); no live virus handling; can encode multiple antigens; platform is adaptable to variants.
- **Disadvantages:** cold chain requirements (though improved formulations are stable at standard refrigeration); rare adverse events (myocarditis/pericarditis in young males — ~1 in 50,000); reactogenicity (sore arm, fever, fatigue — common but transient).
- **Examples:** Pfizer-BioNTech and Moderna COVID-19 vaccines (encoded spike protein); RSV vaccines (mRNA-1345 — Moderna); influenza mRNA vaccines in development; CMV mRNA vaccines in trials.

**DNA vaccines:** plasmid DNA encoding the antigen is injected (often with electroporation to enhance uptake); host cells produce the antigen. ZyCoV-D (Zydus Cadila) is the first approved DNA vaccine (COVID-19, India); HPV DNA vaccine (Gardasil-equivalent) approved in India. DNA vaccines are stable at room temperature but have lower immunogenicity than mRNA — often require electroporation or boosting.

### 4.4.6 Viral vector vaccines

Mechanism: a replication-deficient virus (adenovirus, vesicular stomatitis virus, modified vaccinia Ankara) carries the antigen gene into cells; the vector infects cells but cannot replicate, and the antigen is expressed.

- **Examples:** AstraZeneca/Oxford COVID-19 (ChAdOx1 — chimpanzee adenovirus); Johnson & Johnson COVID-19 (Ad26.COV2.S — human adenovirus 26); Sputnik V (heterologous adenovirus 26/5); Ebola vaccine rVSV-ZEBOV (vesicular stomatitis virus vector — first approved Ebola vaccine); Janssen's investigational HIV vaccine (Ad26 mosaic).
- **Advantages:** strong immunogenicity; can induce cellular immunity; single-dose possible.
- **Disadvantages:** pre-existing immunity to the vector (especially human adenoviruses) can reduce efficacy; rare thrombotic thrombocytopenia with thrombosis (TTS) associated with adenoviral COVID-19 vaccines (mechanism: anti-platelet-factor-4 antibodies — rare, ~1 in 100,000); complex manufacturing.

### 4.4.7 Conjugate and other platforms

- **Conjugate vaccines:** bacterial polysaccharides linked to protein carriers — not applicable to viruses (which lack polysaccharide antigens).
- **Virus-vectored and chimeric vaccines:** investigational.
- **Passive immunization:** antibodies (convalescent plasma, monoclonal antibodies, hyperimmune globulin) provide immediate but temporary protection — used for rabies PEP (rabies immunoglobulin), hepatitis B PEP, and historically for RSV (palivizumab is prophylactic monoclonal, not a vaccine).

## 4.5 DIAGNOSTIC VIROLOGY IN DEPTH

### 4.5.1 Molecular diagnostics — PCR and quantitative PCR

Polymerase chain reaction (PCR) is the gold standard for viral detection. Reverse transcription PCR (RT-PCR) detects RNA viruses; real-time PCR (qPCR) quantifies viral load.

- **Mechanism:** primers specific to viral sequences amplify target DNA/RNA; fluorescent probes (TaqMan hydrolysis probes, molecular beacons, SYBR Green) allow real-time quantification. Cycle threshold (Ct) values correlate inversely with viral load — lower Ct = higher viral load.
- **Applications:** diagnosis (HIV RNA for acute infection before seroconversion; HCV RNA for active infection; SARS-CoV-2, influenza, RSV multiplex panels); monitoring (HIV viral load to assess ART efficacy; HBV DNA to assess treatment response; CMV viral load in transplant patients to guide preemptive therapy); resistance testing (genotypic — sequencing RT/protease/integrase for HIV; phenotypic — less common).
- **Limitations:** Ct values are not standardized across platforms; contamination risk (amplicon carryover — mitigated by UNG/dUTP systems); does not distinguish active from latent infection (e.g., HSV PCR positive may reflect latent reactivation vs active disease); cannot detect non-nucleic-acid components.

### 4.5.2 Antigen detection

Rapid antigen tests detect viral proteins (usually nucleocapsid or surface antigens) without amplification.

- **Examples:** SARS-CoV-2 rapid antigen tests (detect nucleocapsid protein — lower sensitivity than PCR, especially early infection; specificity ~95–99%); influenza rapid tests (detect nucleoprotein — sensitivity ~50–70%); RSV antigen tests; rotavirus antigen EIA; hepatitis B surface antigen (HBsAg) rapid tests for screening.
- **Advantages:** fast (15–30 min), cheap, point-of-care, no specialized equipment.
- **Limitations:** lower sensitivity than PCR (misses early/late infection, low viral load); cannot quantify; false negatives in low-prevalence settings can be problematic (positive predictive value drops).

### 4.5.3 Serology — antibody detection and interpretation

Serology detects host antibodies (IgM, IgG, IgA) against viral antigens. Interpretation requires understanding the kinetics of antibody response.

- **Primary infection:** IgM appears first (days to weeks), peaks, then declines over weeks to months; IgG appears later, peaks, and persists for years (or lifelong for some viruses). IgA appears in mucosal infections.
- **Secondary infection (reinfection or reactivation):** IgG rises rapidly (anamnestic response); IgM may be absent or low; IgG avidity is high (mature antibodies bind antigen more strongly).
- **IgM vs IgG interpretation:**
  - IgM positive, IgG negative → recent primary infection (within ~1–3 months).
  - IgM positive, IgG positive → recent infection or reactivation (depends on avidity).
  - IgM negative, IgG positive → past infection or vaccination (past immunity).
  - IgG avidity testing: low-avidity IgG → recent infection; high-avidity IgG → past infection (used to distinguish primary vs reactivation in pregnancy — e.g., rubella, CMV, toxoplasmosis).
- **Applications:** hepatitis B (HBsAg, anti-HBs, anti-HBc — distinguishing acute vs chronic vs resolved vs vaccinated); hepatitis C (anti-HCV screening, HCV RNA for active infection); HIV (4th-generation Ag/Ab combo tests detect p24 antigen and antibodies — earlier detection than antibody-only); EBV (heterophile antibody — Monospot — for infectious mononucleosis; EBV VCA IgM/IgG, EBNA for staging); CMV (IgG avidity for congenital infection); parvovirus B19; measles/mumps/rubella immunity testing.
- **Limitations:** window period (antibodies not yet detectable — PCR needed for early diagnosis); cannot distinguish vaccine-induced from infection-induced immunity for some viruses (e.g., hepatitis B — anti-HBs positive could be vaccine or resolved infection); cross-reactivity (e.g., flavivirus serology — dengue/Zika/WNV cross-react; herpesvirus cross-reactivity).

### 4.5.4 Viral culture — the declining gold standard

Viral culture (growing virus in cell lines) was the historical diagnostic method but has been largely replaced by PCR and antigen tests. It remains useful for: isolates needed for antiviral susceptibility testing (e.g., HSV resistance testing in immunocompromised patients); viruses not detectable by PCR (some enteroviruses, some arboviruses); and surveillance (influenza strain isolation for vaccine selection). Disadvantages: slow (days to weeks), labor-intensive, requires biosafety containment, lower sensitivity than PCR. Cell culture is increasingly used only for surveillance and reference purposes.

### 4.5.5 Other diagnostic methods

- **Histopathology and immunohistochemistry:** tissue biopsy with viral antigen staining (e.g., CMV inclusions, HSV multinucleated cells, HPV koilocytes in cervical cytology).
- **Electron microscopy:** direct visualization of virions — rarely used clinically (too insensitive for routine diagnosis) but definitive for novel viruses.
- **Next-generation sequencing/metagenomics:** unbiased detection of all nucleic acids in a sample — used for outbreak investigation, unexplained illness, and discovery of novel viruses. Clinical mNGS can diagnose infections missed by targeted tests but is expensive and not yet routine.
- **Point-of-care molecular tests:** GeneXpert (Cepheid) — integrated PCR cartridge for HIV, TB, SARS-CoV-2, influenza, RSV — increasingly used in resource-limited settings.

### 4.5.6 Viral load monitoring and treatment response

Quantitative viral load is central to managing chronic viral infections:

- **HIV:** Plasma HIV RNA (viral load) guides ART initiation and monitors response. Suppression to <50 copies/mL (undetectable) within 3–6 months indicates effective therapy and is associated with near-zero transmission risk (U=U — undetectable = untransmittable). Persistent detectable viremia prompts adherence assessment and resistance testing. CD4+ T-cell count tracks immune recovery.
- **HBV:** HBV DNA quantification monitors treatment response (goal: undetectable DNA), guides decisions on treatment duration, and predicts HCC risk (HBV DNA >10⁴ IU/mL is a major risk factor). HBeAg and HBsAg quantification track serological response; HBsAg loss (functional cure) is the ultimate goal.
- **HCV:** HCV RNA confirms active infection (anti-HCV alone does not distinguish active from resolved); SVR12 (undetectable RNA 12 weeks post-treatment) defines cure.
- **CMV:** CMV viral load in transplant patients guides preemptive therapy — rising viral load triggers treatment before clinical disease.
- **BK virus:** BK viral load in urine/blood monitors nephropathy risk in kidney transplant patients.
- **Influenza/COVID-19/RSV:** Viral load has prognostic value but is not routinely used for management decisions.

### 4.5.7 Clinical diagnostic reasoning

Diagnostic virology requires integrating test results with clinical context:

- **Pre-test probability matters:** A positive SARS-CoV-2 antigen test in a patient with classic symptoms during a surge is likely true positive; the same test in an asymptomatic person during low prevalence may be false positive — confirmatory PCR is warranted.
- **Window periods:** HIV antibody tests may be negative during the 2–6 week window before seroconversion — HIV RNA PCR detects infection earlier. Similarly, hepatitis B surface antigen may be negative early in infection before seroconversion.
- **Latency vs active disease:** HSV PCR positivity does not distinguish latent reactivation from active disease — clinical correlation (lesion present, symptoms) is essential. CMV PCR positivity in blood indicates active replication but may be asymptomatic (preemptive therapy threshold).
- **Cross-reactivity:** Flavivirus serology (dengue/Zika/WNV) cross-reacts — plaque reduction neutralization tests (PRNT) are needed for definitive diagnosis. Herpesvirus serology cross-reacts between HSV-1/HSV-2 — type-specific glycoprotein G tests distinguish them.
- **Quantitative vs qualitative:** PCR viral load must be interpreted in clinical context — a "low" viral load may be clinically significant in immunocompromised patients; a "high" viral load in a healthy person may be self-limited.

## 4.6 EMERGING VIRUS SURVEILLANCE

Emerging viruses — those newly appearing in a population or rapidly increasing in incidence — are a growing threat. Surveillance systems detect them early:

- **Syndromic surveillance:** monitoring emergency department visits, pharmacy sales, school absenteeism for unusual patterns — detects outbreaks before laboratory confirmation.
- **Laboratory-based surveillance:** reference laboratories test for known viruses and flag unusual patterns; sentinel surveillance sites (e.g., influenza sentinel GP networks) provide representative sampling.
- **Wastewater surveillance:** detecting viral RNA in sewage provides population-level early warning — demonstrated for SARS-CoV-2, polio, influenza, RSV, mpox. Advantages: unbiased sampling, detects asymptomatic shedding, early warning (days before clinical cases).
- **Genomic surveillance:** sequencing viral genomes to track variants, detect novel strains, and monitor evolution — critical for influenza vaccine strain selection, SARS-CoV-2 variant tracking, and HIV drug resistance surveillance. Global initiatives: GISAID, GenBank, Nextstrain.
- **Animal surveillance:** monitoring animal populations for novel viruses (the majority of emerging viruses are zoonotic) — avian influenza in wild birds and poultry, coronaviruses in bats, henipaviruses in fruit bats.
- **Metagenomic surveillance:** unbiased sequencing of clinical and environmental samples to detect novel viruses before they cause outbreaks — a frontier of pandemic preparedness.
- **International coordination:** the WHO Global Influenza Surveillance and Response System (GISRS), the WHO Hub for Pandemic and Epidemic Intelligence (Berlin), GOARN (Global Outbreak Alert and Response Network), ProMED (Program for Monitoring Emerging Diseases — the listserv that first flagged SARS in 2003), and HealthMap (automated disease outbreak monitoring) provide global early-warning networks. The International Health Regulations (IHR 2005) obligate member states to report public health emergencies of international concern — though compliance is uneven.

**Case studies in surveillance success and failure:** SARS-CoV-2 was identified and its genome sequenced within weeks of the first cases (January 2020), enabling vaccine development in record time — but global surveillance gaps (delayed reporting, limited testing capacity in low-income countries) allowed uncontrolled spread. H5N1 avian influenza has circulated since 1997 with sporadic human cases but no sustained human-to-human transmission — surveillance and culling have prevented a pandemic, though the virus continues to evolve and infect mammals, raising pandemic concerns. The 2014–2016 West Africa Ebola outbreak was detected late (three months after the index case) — a failure of surveillance that cost over 11,000 lives and catalyzed the establishment of the WHO Health Emergencies Programme.

## 4.7 ONE HEALTH VIROLOGY

One Health recognizes that human, animal, and environmental health are interconnected — and that most emerging viruses are zoonotic (jumping from animals to humans). The framework integrates:

- **Human health:** clinical surveillance, diagnostics, treatment, vaccination.
- **Animal health:** veterinary surveillance, livestock vaccination (e.g., avian influenza vaccination in poultry), wildlife monitoring.
- **Environmental health:** ecosystem monitoring, land-use change, climate change impacts on vector distribution, water quality.

**Zoonotic spillover mechanisms:** Most emerging viruses originate in animals — bats (SARS-CoV-1/2, MERS-CoV, Nipah, Ebola, Marburg, rabies), rodents (hantaviruses, Lassa, Junin), primates (HIV-1 from chimpanzees, HIV-2 from sooty mangabeys), birds (influenza A — the natural reservoir is wild waterfowl), mosquitoes (dengue, Zika, West Nile, chikungunya), ticks (TBEV, CCHF, SFTS). Spillover occurs through direct contact, consumption, vector transmission, or environmental contamination.

**Drivers of spillover:** habitat destruction and land-use change (bringing humans into contact with wildlife), intensive livestock farming (amplification hosts), wildlife trade, climate change (expanding vector ranges), and globalization (rapid spread once emerged).

**Prevention strategies:** surveillance at the human-animal interface; vaccination of animal reservoirs where feasible (rabies vaccination of dogs — nearly eliminated human rabies in developed countries; avian influenza vaccination in poultry); biosecurity in farming; wildlife trade regulation; ecosystem conservation; rapid response capabilities (vaccine platforms, antiviral stockpiles).

## 4.8 SYNTHESIS: CLINICAL VIROLOGY IN PERSPECTIVE

The clinical management of viral infections rests on three pillars: **prevention** (vaccines, behavioral measures, vector control), **diagnosis** (molecular, antigen, serological, and emerging methods), and **treatment** (antivirals where available, supportive care otherwise). The mechanistic understanding developed in Part 003 directly informs clinical practice: drug targets are viral proteins essential for replication (polymerases, proteases, integrases, entry machinery); diagnostic targets are viral nucleic acids, proteins, or host antibody responses; vaccine targets are viral antigens that induce protective immunity.

The frontier of clinical virology includes: curing latent infections (HIV, HBV, HSV — the "shock and kill" and gene-editing approaches); universal vaccines (influenza, HIV, dengue — overcoming antigenic diversity); pan-coronavirus vaccines (preparing for the next SARS-like virus); novel antiviral classes (host-directed therapies, capsid inhibitors, assembly modulators); and integrating genomic surveillance into routine clinical practice. The COVID-19 pandemic demonstrated both the power of modern virology (mRNA vaccines developed in weeks, antivirals developed in months) and the persistent challenges (global inequity in access, vaccine hesitancy, variant evolution, long-term sequelae). Medical virology remains one of the most dynamic and consequential fields in medicine — the intersection of molecular biology, immunology, epidemiology, and clinical practice.

---

## SUMMARY TABLES

### Table 4-A: Antiviral drug classes by mechanism and example

| Class | Mechanism | Representative drugs | Target viruses |
|-------|-----------|---------------------|----------------|
| Nucleoside analogs | Chain termination after incorporation | Acyclovir, ganciclovir, sofosbuvir, zidovudine, tenofovir, entecavir, remdesivir | HSV/VZV/CMV, HCV, HIV, HBV, SARS-CoV-2 |
| Nucleotide analogs | Chain termination (pre-phosphorylated) | Cidofovir, tenofovir alafenamide, baloxavir acid | CMV, HBV, influenza |
| NNRTIs | Allosteric RT inhibition | Efavirenz, rilpivirine, doravirine | HIV |
| Protease inhibitors | Block polyprotein processing | Atazanavir, darunavir, glecaprevir, nirmatrelvir | HIV, HCV, SARS-CoV-2 |
| Integrase inhibitors | Block proviral integration | Dolutegravir, bictegravir, cabotegravir | HIV |
| Entry/fusion inhibitors | Block attachment/fusion | Maraviroc, enfuvirtide, ibalizumab, lenacapavir | HIV |
| Neuraminidase inhibitors | Block virion release | Oseltamivir, zanamivir, peramivir | Influenza |
| Polymerase inhibitors (direct) | Inhibit RdRp/endonuclease | Baloxavir, favipiravir | Influenza, RNA viruses |
| Capsid inhibitors | Block capsid assembly/entry | Lenacapavir, pleconaril (investigational) | HIV, picornaviruses |
| Mutagens | Error catastrophe | Molnupiravir | SARS-CoV-2 |
| Host-directed | IFN, immunoglobulins, mAbs | Interferon, IVIG, palivizumab | Various |

### Table 4-B: Vaccine platforms compared

| Platform | Immunogenicity | Safety | Speed | Examples |
|----------|---------------|--------|-------|----------|
| Live attenuated | High (humoral + cellular + mucosal) | Contraindicated in immunocompromised | Moderate | MMR, varicella, YF, OPV, rotavirus |
| Inactivated | Moderate (humoral) | Very safe | Moderate | IPV, hep A, rabies, JE |
| Subunit/recombinant | Moderate (humoral) | Very safe | Moderate | HBV, HPV, Shingrix |
| VLP | High (humoral) | Very safe | Moderate | HPV, norovirus (investigational) |
| mRNA | High (humoral + cellular) | Rare adverse events | Very fast | COVID-19, RSV |
| DNA | Moderate | Very safe | Fast | HPV (India), COVID-19 (India) |
| Viral vector | High (humoral + cellular) | Rare TTS, anti-vector immunity | Moderate | COVID-19 (Ad), Ebola (rVSV) |
| Passive immunization | Immediate, temporary | Variable | Immediate | Rabies IG, convalescent plasma, mAbs |

### Table 4-C: Diagnostic methods compared

| Method | Target | Sensitivity | Speed | Quantitative | Key use |
|--------|--------|-------------|-------|--------------|---------|
| PCR/qPCR | Viral nucleic acid | Highest | Hours | Yes (viral load) | Diagnosis, monitoring, resistance |
| Antigen test | Viral protein | Moderate | Minutes | No | Point-of-care screening |
| Serology (IgM/IgG) | Host antibody | Moderate | Hours | No (semi-quantitative) | Past infection, immunity, staging |
| Viral culture | Live virus | Moderate | Days-weeks | No | Isolation, susceptibility testing |
| Histopathology/IHC | Viral antigen in tissue | Moderate | Days | No | Tissue diagnosis |
| EM | Virion morphology | Low | Hours | No | Novel virus identification |
| mNGS | All nucleic acids | High (unbiased) | Days | Semi-quantitative | Outbreak investigation, diagnosis of exclusion |

### Table 4-D: Latency/persistence mechanisms and cure strategies

| Virus | Latency site | Mechanism | Persistence form | Cure strategy |
|-------|-------------|-----------|-----------------|---------------|
| HSV | Sensory neurons | Episomal, non-integrated | Circular episome | Latency-reversing agents + immune clearance |
| VZV | Dorsal root ganglia | Episomal | Circular episome | Same as HSV |
| HIV | Resting CD4+ T cells | Integrated provirus, transcriptionally silent | Integrated provirus | Kick-and-kill, gene editing, broadly neutralizing antibodies |
| HBV | Hepatocyte nucleus | cccDNA minichromosome | cccDNA | Capsid modulators, siRNAs, immune modulators, gene editing |
| EBV | Memory B cells | Episomal | Latency programs (I/II/III) | Immunotherapy (investigational) |
| CMV | Myeloid/endothelial cells | Episomal | Latent episome | Antivirals for reactivation; cure elusive |
| HTLV-1 | CD4+ T cells | Integrated provirus, clonal | Integrated provirus | No cure; prevention of transmission |

---

## NEXT INSTALLMENT

The domain remains at ~20,000 words of ~75,000 target (~27%). Future installments could add: detailed antiviral pharmacokinetics and drug-drug interactions (especially HIV ART and HCV DAA interactions); expanded vaccine immunology (correlates of protection, adjuvant mechanisms); deeper diagnostic virology (specific assay methodologies, quality control, emerging point-of-care platforms); and expanded epidemiology/outbreak investigation sections. Cross-reference integration with the microorganisms archive (VIR- records) and pharmacology archive (DRUG- records) remains planned for the synthesis phase.
