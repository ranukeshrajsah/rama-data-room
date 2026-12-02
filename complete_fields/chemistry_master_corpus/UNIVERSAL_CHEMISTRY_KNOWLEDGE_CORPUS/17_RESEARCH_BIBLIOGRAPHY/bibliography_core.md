---
title: "Research Bibliography — Canonical Source List"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/17_RESEARCH_BIBLIOGRAPHY/bibliography_core.md
document_type: document
last_reviewed: 2026-11-24
---
# Research Bibliography — Canonical Source List

- Archive: 17_RESEARCH_BIBLIOGRAPHY
- Authoring agent: AC
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- Companion file: `bibliography_by_domain.md` (per-department source mapping)

Purpose: a curated, canonical list of authoritative chemistry sources that
agents writing treatises, records, and archives in this corpus should consult
and cite. Every source below is real and well-known; URLs were chosen for
stability. Items whose current location or access terms are less certain are
marked `(unverified)` or `(verify access)`.

---







## 1. IUPAC recommendations

The International Union of Pure and Applied Chemistry (IUPAC) publishes the
definitive nomenclature and terminology standards. Prefer IUPAC recommendations
whenever a corpus entry involves naming, symbols, or definitions.

| Source | Covers | URL | Access notes |
|--------|--------|-----|--------------|
| IUPAC Gold Book (Compendium of Chemical Terminology) | Authoritative definitions of chemical terms; online and print editions | https://goldbook.iupac.org | Free online; current edition ~3.0.2/3.0.3 (verify which release is latest) |
| IUPAC Blue Books (analytical chemistry nomenclature) | Terminology, symbols, and conventions for analytical chemistry | https://iupac.org/what-we-do/books/blue-books/ | Individual chapters published in Pure Appl. Chem.; some free, some paywalled |
| IUPAC Red Book (nomenclature of inorganic chemistry) | Systematic inorganic nomenclature | https://iupac.org/what-we-do/books/red-books/ | "Nomenclature of Inorganic Chemistry" (RSC, 2005 recommended version; earlier 1990 ed. also cited) |
| IUPAC Green Book (quantities, units and symbols in physical chemistry) | Physical quantities, symbols, units, standard constants | https://iupac.org/what-we-do/books/green-books/ | "Quantities, Units and Symbols in Physical Chemistry" 3rd ed. (IUPAC/RSC); 2nd ed. widely mirrored |
| IUPAC Orange Book (analytical nomenclature: spectroscopy, MS, surface analysis) | Nomenclature and symbols for optical/analytical methods | https://iupac.org/what-we-do/books/orange-books/ | "Nomenclature of Spectroscopic Methods" (IUPAC/Springer; 3rd ed. 2020) |
| IUPAC Purple Book (polymer nomenclature) | IUPAC recommendations on polymer and polymer-related terminology | https://iupac.org/what-we-do/books/purple-books/ | Macromolecular Symposia / Pure Appl. Chem. recommendations |
| IUPAC Gold Book — online "Compendium" PDF | Full print-equivalent text | https://goldbook.iupac.org/terms/view/ (per-term) | Free per-term access |
| IUPAC Project / technical reports (Pure and Applied Chemistry) | Provisional and definitive recommendations on specialized topics | https://www.degruyter.com/journal/key/pac | PAC is the official IUPAC journal; older issues free |
| IUPAC stereochemistry recommendations | CIP rules, sequence rule, descriptors (R/S, E/Z, syn/anti) | https://iupac.org/what-we-do/books/ | Published as Pure Appl. Chem. recommendations; see also Gold Book entries for R/S, E/Z |

Notes: IUPAC changed naming conventions over editions (e.g., aluminum→aluminium
IUPAC spelling, "tin" conventions); follow the Green/Blue/Red Books for the
corpus's canonical spellings. The Gold Book is a **terminology** authority —
use it for definitions, not for measured values.

## 2. NIST / standard reference data

| Source | Covers | URL | Access notes |
|--------|--------|-----|--------------|
| NIST Chemistry WebBook | Thermochemistry, phase-change, IR/Raman/UV-Vis spectra (gas phase), mass spec, ion energetics for ~thousands of small molecules | https://webbook.nist.gov/chemistry/ | Free; no account; covers ~10,000 species (verify current count) |
| NIST Standard Reference Database 69: NIST Chemistry WebBook (programmatic) | Same as above, machine-readable | https://webbook.nist.gov/chemistry/ | Bulk download available |
| JANAF Thermochemical Tables (NIST SRD 13) | Gibbs energy, enthalpy, entropy, heat capacity of substances over temperature ranges | https://janaf.nist.gov/ | Free tables; now hosted by NIST (verify current URL — historically kinetics.nist.gov/janaf) |
| CCCBDB (NIST Computational Chemistry Comparison and Benchmark Database) | Calculated vibrational frequencies, geometries, heats of formation, enthalpies; experimental + computed comparisons | https://cccbdb.nist.gov/ | Free; covers ~2,000 species |
| NIST Atomic Spectra Database | Atomic energy levels, transition wavelengths, oscillator strengths | https://physics.nist.gov/asd | Free (ASD); successor of older Atomic Energy Levels |
| NIST X-ray Photoelectron Spectroscopy Database (SRD 20) | Core-level binding energies (XPS/ESCA) | https://srdata.nist.gov/xps/ | Free |
| NIST REFPROP (SRD 23) | Thermophysical properties of pure fluids and mixtures | https://www.nist.gov/srd/nist-standard-reference-database-23 | Free for U.S. government / academic users via registration; commercial license otherwise |
| NIST SRD 101 / other SRDs (e.g., SRD 69, SRD 13, SRD 106) | Various thermophysical/property databases | https://www.nist.gov/srd | Most SRDs have a fee or license — check per-database |
| CODATA / NIST fundamental constants | CODATA recommended values of fundamental physical constants (e, h, k_B, N_A, …) | https://physics.nist.gov/cuu/Constants/ | Free; values updated every 4 years (CODATA 2022 latest at time of writing — verify) |
| NIST Mass Spectral Library | EI mass spectra reference library | https://chemdata.nist.gov/ | Free via NIST webbook for common spectra; full NIST MS library requires license |
| NIST WebBook Thermophysical Properties (TRC/TDE) | Enthalpy of formation, vapor pressure, etc. | https://webbook.nist.gov/chemistry/ | See WebBook entry above |

## 3. Chemical databases

| Source | Covers | URL | Access notes |
|--------|--------|-----|--------------|
| PubChem (NIH/NCBI) | Compound structures, properties, bioactivity, literature links; >100M substances | https://pubchem.ncbi.nlm.nih.gov | Free; PUG REST API; CID is the primary identifier |
| ChemSpider (RSC) | Structures, properties, spectra links, commercial availability; ~100M structures | https://www.chemspider.com | Free; requires free registration for full features |
| ChEBI (EMBL-EBI) | Chemical entities of biological interest; ontology with roles | https://www.ebi.ac.uk/chebi | Free; OBO/OWL ontology available |
| ChEMBL (EMBL-EBI) | Bioactive molecules, drug discovery data, assays, targets | https://www.ebi.ac.uk/chembl | Free; API available |
| PDB (Protein Data Bank, RCSB / wwPDB) | 3D structures of proteins, nucleic acids, complexes | https://www.rcsb.org | Free; mmCIF/PDB formats; validation reports |
| CCDC (Cambridge Crystallographic Data Centre) | Organic/inorganic small-molecule crystal structures (CSD) | https://www.ccdc.cam.ac.uk | CSD access is subscription-based; CCDC deposition free; some free access via IUCr journals |
| COD (Crystallography Open Database) | Open-access crystal structures | https://www.crystallography.net/cod | Free |
| ICSD (FIZ Karlsruhe / NIST) | Inorganic Crystal Structure Database | https://icsd.fiz-karlsruhe.de | Subscription-based |
| Reaxys (Elsevier) | Curated reaction/compound/property database from literature | https://www.elsevier.com/products/reaxys | Subscription; description only — do not cite raw Reaxys data without institutional access |
| SciFinder (CAS / ACS) | Chemical abstracts and reactions; CAS Registry numbers | https://www.cas.org/solutions/scifinder | Subscription; CAS RN lookup is a key authority for identifiers |
| DrugBank | Drug and drug-target data | https://go.drugbank.com | Free for academic use; commercial license otherwise |
| BindingDB | Binding affinities of small molecules to proteins | https://www.bindingdb.org | Free |
| KEGG | Pathways, compounds, reactions, organisms | https://www.kegg.jp | Academic free; commercial license |
| HMDB (Human Metabolome Database) | Metabolites, pathways, concentrations | https://hmdb.ca | Free |
| ChEBI / ChEMBL / PubChem PUG-REST / PDB REST APIs | Programmatic access | https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest, https://www.ebi.ac.uk/chembl/api/data/docs | See each DB's API docs |
| NIST WebBook / CCCBDB (already listed) | | | |
| Materials Project (LBNL) | Computed materials properties (band gaps, formation energies, structures) | https://materialsproject.org | Free API + web |
| AFLOW / OQMD | Computed materials databases | https://aflowlib.org, https://oqmd.org | Free |
| NOMAD / Materials Cloud | Computational materials data repository | https://nomad-lab.eu, https://materialscloud.org | Free |

## 4. Journals (primary literature)

Treatises should cite foundational and current papers. Journal names below are
the canonical venues; specific papers should be cited by DOI/author-year when
authoring.

### General / multidisciplinary
- *Nature*, *Science* — landmark discoveries (Nobel-level results).
- *Proceedings of the National Academy of Sciences* (PNAS).

### American Chemical Society (ACS) family
| Journal | Focus |
|---------|-------|
| *Journal of the American Chemical Society* (JACS) | Flagship; all chemistry |
| *Journal of Physical Chemistry A/B/C* | Physical, surfaces/interfaces, physical organic |
| *Journal of Chemical Theory and Computation* (JCTC) | Computational/theoretical |
| *Journal of Chemical Education* | Chemical education |
| *Inorganic Chemistry*, *Organometallics*, *Organics Letters* | Inorganic / organometallic / organic |
| *Analytical Chemistry*, *Journal of Proteome Research*, *Environmental Science & Technology* | Analytical / proteomics / environmental |
| *Accounts of Chemical Research*, *Chemical Reviews* | Reviews |
| *Langmuir* | Surfaces, colloids, interfaces |
| *Journal of Medicinal Chemistry*, *Journal of Natural Products*, *Biochemistry*, *Journal of Biological Chemistry* (JBC) | Medicinal / natural products / biochem |
| *Macromolecules*, *Nano Letters* | Polymers / nanoscience |
| *Industrial & Engineering Chemistry Research*, *Energy & Fuels* | Industrial / energy |

### Royal Society of Chemistry (RSC)
| Journal | Focus |
|---------|-------|
| *Chemical Science* | Multidisciplinary, open access |
| *Chemical Communications (ChemComm)* | Communications |
| *Chemical Society Reviews* | Reviews |
| *Physical Chemistry Chemical Physics* (PCCP) | Physical chemistry |
| *Journal of Materials Chemistry A/B/C*, *Nanoscale* | Materials |
| *Analyst*, *Analytical Methods* | Analytical |
| *Green Chemistry* | Sustainable chemistry |
| *Dalton Transactions* | Inorganic/coordination |
| *Organic & Biomolecular Chemistry* | Organic |
| *Environmental Science: Processes & Impacts* | Environmental |

### Wiley / Wiley-VCH
| Journal | Focus |
|---------|-------|
| *Angewandte Chemie International Edition* (Angew. Chem. Int. Ed.) | Flagship; communications |
| *Chemistry – A European Journal*, *ChemistryOpen*, *ChemPhotoChem* | General / open / photochemistry |
| *Advanced Materials*, *Advanced Energy Materials*, *Advanced Functional Materials* | Materials |
| *ChemPhysChem*, *ChemElectroChem*, *ChemSusChem* | Physical / electrochem / sustainable |
| *Journal of Computational Chemistry* | Computational |
| *Liebig's Annalen / European Journal of Organic Chemistry* | Organic |

### Elsevier / Cell Press / Springer / Springer Nature / OUP / AAAS / ACS already covered
| Journal | Publisher | Focus |
|---------|-----------|-------|
| *Cell*, *Chem*, *Chem Catalysis*, *Joule*, *Matter*, *iScience* | Elsevier/Cell Press | Multidisciplinary, energy, materials |
| *Trends in Chemistry*, *Trends in Biochemical Sciences*, *Trends in Pharmacological Sciences* | Cell Press | Reviews |
| *Nature Chemistry*, *Nature Materials*, *Nature Catalysis*, *Nature Energy*, *Nature Reviews Chemistry* | Springer Nature | High-impact specialized |
| *Angew. Chem.* (already above) | Wiley-VCH | |
| *Accounts of Chemical Research* | ACS | Reviews |
| *European Journal of Medicinal Chemistry* | Elsevier | Medicinal |
| *Bioorganic & Medicinal Chemistry*, *Bioorganic & Medicinal Chemistry Letters* | Elsevier | Medicinal |
| *Journal of Organometallic Chemistry*, *Journal of Molecular Structure*, *Computational and Theoretical Chemistry* | Elsevier | Inorganic / structure / comp-chem |
| *Tetrahedron*, *Tetrahedron Letters*, *Organic Letters* (ACS) | Elsevier/ACS | Organic |
| *Journal of Colloid and Interface Science* | Elsevier | Colloid/interface |
| *Water Research*, *Environmental Pollution*, *Science of the Total Environment* | Elsevier | Environmental |
| *Analytica Chimica Acta*, *Talanta*, *Microchemical Journal* | Elsevier | Analytical |
| *Polymer*, *European Polymer Journal* | Elsevier | Polymers |
| *Chemical Engineering Journal*, *Chemical Engineering Science*, *Industrial & Engineering Chemistry Research* | Elsevier/ACS | Chemical engineering |
| *Physical Review Letters*, *Physical Review B/E*, *Journal of Chemical Physics* | APS/AIP | Physics/physical chem |
| *Journal of the American Chemical Society* | ACS | (already listed) |
| *Chemical Reviews* | ACS | Reviews |
| *Organic Syntheses* | ACS/Wiley | Verified synthetic procedures |
| *Zeitschrift für Physikalische Chemie*, *Monatshefte für Chemie* | Wiley/BGK | European physical/organo |
| *Pure and Applied Chemistry* (PAC) | De Gruyter for IUPAC | IUPAC recommendations |
| *Topics in Current Chemistry* | Springer | Reviews/monographs |
| *Comprehensive Organic Synthesis*, *Comprehensive Inorganic Chemistry* | Elsevier | Multi-volume handbooks |

## 5. Textbooks / reference works (canonical monographs)

For treatises, standard graduate/undergraduate texts are acceptable secondary
sources when no primary source is needed.

| Work | Authors | Covers |
|------|---------|--------|
| *Physical Chemistry* | Atkins & de Paula | Physical chemistry (thermo, kinetics, QM, electrochem) |
| *Physical Chemistry* | McQuarrie & Simon | Physical chemistry |
| *Quantum Chemistry* | Levine | Quantum mechanics for chemistry |
| *Molecular Quantum Mechanics* | Atkins & Friedman | Quantum chemistry |
| *Statistical Mechanics* | McQuarrie | Statistical thermodynamics |
| *Chemical Principles* | Atkins & Jones / Tro | General chemistry |
| *General Chemistry* | Ebbing & Gammon / Brown LeMay | General chemistry |
| *Inorganic Chemistry* | Miessler, Fischer & Tarr / Shriver & Atkins | Inorganic (coordination, organometallic, solid state) |
| *Organometallics* | Spessard & Miessler / Crabtree | Organometallic |
| *Organic Chemistry* | Clayden / McMurry / Carey & Sundberg | Organic |
| *March's Advanced Organic Chemistry* | Smith | Organic reaction mechanisms/reference |
| *Name Reactions* | March / Namyslowski | Named reactions |
| *Spectrometric Identification of Organic Compounds* | Silverstein | Spectroscopy interpretation |
| *Spectroscopy* | Hollas / Banwell & McCash | Molecular spectroscopy |
| *Instrumental Methods of Analysis* | Skoog / Willard | Analytical chemistry |
| *Quantitative Chemical Analysis* | Harris | Analytical chemistry |
| *Biochemistry* | Berg, Tymoczko & Stryer / Lehninger | Biochemistry |
| *Biochemistry* | Voet & Voet | Biochemistry |
| *Enzyme Kinetics* | Segel | Enzyme kinetics |
| *Physical Chemistry of Surfaces* | Adamson & Gast | Surface chemistry |
| *Principles of Colloid and Surface Chemistry* | Hiemenz & Rajagopalan | Colloid chemistry |
| *Polymer Chemistry* | Paul C. Hiemenz & Lodge / Odian | Polymer chemistry |
| *Introduction to Materials Science* | Shackelford | Materials |
| *Corrosion Engineering* | Fontana / Jones | Corrosion |
| *Green Chemistry* | Anastas & Warner / Clark & Breyer | Green chemistry |
| *Chemistry of the Elements* | Greenwood & Earnshaw | Inorganic reference |
| *Concise Inorganic Chemistry* | J.D. Lee | Inorganic reference |
| *CRC Handbook of Chemistry and Physics* | CRC (annual) | Standard data tables |
| *Handbook of Chemistry and Physics* | same as CRC | |
| *Lange's Handbook of Chemistry* | CRC | Industrial/standard data |
| *Perry's Chemical Engineers' Handbook* | Perry / Green & Southard | Chemical engineering |
| *Marks' Standard Handbook for Mechanical Engineers* | relevant chapters | Engineering reference |
| *Smith's Organic Chemistry* | Smith | Organic |
| *Streiwieser & Heathcock Introduction to Organic Chemistry* | | Organic |
| *Advanced Organic Chemistry* (5th ed.) | March | Organic mechanisms |
| *Comprehensive Organic Synthesis* | Trost & Fleming (eds.) | Multi-volume synthesis reference |
| *Comprehensive Heterocyclic Chemistry* | Katritzky (ed.) | Heterocyclic reference |
| *Comprehensive Coordination Chemistry* | J.A. McCleverty & T.J. Meyer (eds.) | Coordination |
| *Comprehensive Organometallic Chemistry* | Wilkinson (ed.) | Organometallic |
| *Encyclopedia of Inorganic Chemistry* | King (ed.) | Inorganic reference |
| *Encyclopedia of Organic Chemistry* | John Wiley | Organic reference |
| *Kirk-Othmer Encyclopedia of Chemical Technology* | Wiley | Industrial/chemical technology |
| *Merck Index* | Merck & Co. | Chemical/compound reference |
| *Handbook of Analytical Chemistry* | Laitinen | Analytical |
| *Vogel's Textbook of Quantitative Chemical Analysis* | Mendham et al. | Analytical |
| *Spectrometric Data: Infrared, Mass, NMR, UV* | various | Spectral compilations |
| *SDBSWeb (Spectral Database for Organic Compounds)* | AIST Japan | Free spectra (IR, MS, NMR, Raman) — see §7 |

## 6. Publishers / platforms

| Publisher | Role | URL | Notes |
|-----------|------|-----|-------|
| ACS Publications | JACS, JPC, JCTC, etc. | https://pubs.acs.org | Institutional/individual subscription; some open access |
| RSC Publishing | RSC journals + books | https://pubs.rsc.org | Subscription; some open access (Chem. Sci.) |
| Wiley / Wiley-VCH | Angew., Chem. Eur. J., materials | https://chemistry-europe.onlinelibrary.wiley.com | Subscription; some OA |
| Elsevier / ScienceDirect | Cell Press, most Elsevier journals | https://www.sciencedirect.com | Subscription; many hybrid OA articles |
| Springer Nature | Nature-family, Topics in Chemistry | https://link.springer.com | Subscription; Nature Chemistry often OA |
| Oxford University Press | Limited chemistry titles; chemistry-adjacent fields (chemical ecology, etc.) | https://academic.oup.com | Verify title list before citing an OUP journal — OUP's core chemistry output is small compared with ACS/RSC/Wiley/Elsevier |
| De Gruyter | *Pure and Applied Chemistry* (IUPAC) | https://www.degruyter.com/journal/key/pac | Mixed OA/subscription |
| AIP Publishing | *Journal of Chemical Physics*, *Review of Scientific Instruments*, *Structural Chemistry* | https://pubs.aip.org | Subscription |
| American Physical Society (APS) | *Physical Review* family | https://journals.aps.org | Subscription; PRX/PRL partially OA |
| IOP Publishing | *Journal of Physics: Condensed Matter*, *Environmental Research Letters* | https://iopscience.iop.org | Mixed |
| Taylor & Francis | *Journal of Inclusion Phenomena*, *Journal of Thermal Analysis* | https://www.tandfonline.com | Subscription |
| MDPI | *Molecules*, *International Journal of Molecular Sciences*, *Catalysts*, *Inorganics*, *Organics* | https://www.mdpi.com | Open access (CC-BY); peer-reviewed but check journal impact |
| Frontiers | *Frontiers in Chemistry* and section journals | https://www.frontiersin.org | Open access |
| PLOS | *PLOS ONE* (multidisciplinary), *PLOS Chemistry* (defunct?) | https://journals.plos.org | Open access; PLOS Chemistry ceased — verify |
| arXiv / ChemRxiv | Preprints in physics/chemistry | https://arxiv.org, https://chemrxiv.org | Free preprints; not peer-reviewed — cite as preprint |
| bioRxiv / medRxiv | Biology/medicine preprints (relevant for biochem) | https://www.biorxiv.org | Preprints |

## 7. Open-access resources and free databases

| Resource | Covers | URL | Notes |
|----------|--------|-----|-------|
| LibreTexts Chemistry | Open textbooks (general, organic, inorganic, analytical, physical, biochem) | https://chem.libretexts.org | Free; CC-licensed; quality varies — cross-check |
| NIST Chemistry WebBook | (see §2) | https://webbook.nist.gov | Free |
| IUPAC Gold Book online | (see §1) | https://goldbook.iupac.org | Free |
| NIST CCCBDB | (see §2) | https://cccbdb.nist.gov | Free |
| PubChem | (see §3) | https://pubchem.ncbi.nlm.nih.gov | Free |
| ChEBI | (see §3) | https://www.ebi.ac.uk/chebi | Free |
| RSC "ChemSpider" | (see §3) | https://www.chemspider.com | Free w/ registration |
| COD | (see §3) | https://www.crystallography.net/cod | Free |
| Materials Project | (see §3) | https://materialsproject.org | Free |
| NOMAD | (see §3) | https://nomad-lab.eu | Free |
| SDBSWeb (AIST) | IR, Raman, MS, NMR spectra for organic compounds | https://sdbs.db.aist.go.jp | Free (Japanese/English); covers ~30,000 compounds — verify count |
| NIST WebBook spectra | IR/Raman/UV-Vis/MS for small molecules | https://webbook.nist.gov | Free |
| PDB | (see §3) | https://www.rcsb.org | Free |
| AlphaFold Protein Structure Database | Predicted protein structures | https://alphafold.ebi.ac.uk | Free |
| UniProt | Protein sequences and annotations | https://www.uniprot.org | Free |
| KEGG / Reactome / BioCyc / MetaCyc | Pathways and metabolism | https://www.kegg.jp, https://reactome.org, https://biocyc.org | Free academic |
| ChEMBL / BindingDB / DrugBank | Bioactivity | https://www.ebi.ac.uk/chembl | Free/academic |
| EPA CompTox Chemicals Dashboard | Chemical structures, toxicity, exposure data | https://comptox.epa.gov/dashboard | Free |
| EPA ECOTOX | Ecotoxicology data | https://cfpub.epa.gov/ecotox | Free |
| WHO/FAO JMPR & IPCS | Pesticide residues / chemical safety evaluations | https://www.who.int/teams/environment-climate-change-and-health/chemical-safety-and-health | Free reports |
| OECD (e.g., Test Guidelines, QSAR Toolbox) | Chemical testing, hazard assessment | https://www.oecd.org/chemicalsafety | Free |
| IUPAC Solubility Data Series | Aqueous solubility of organic/nonelectrolytes | https://www.iupac.org/publications/solubility-data-series | Some volumes paywalled |
| IUPAC-NIST Solubility Database | (joint project) | https://srdata.nist.gov/solubility | Free subset |
| NIST Standard Reference Data (SRD) portal | Index of all NIST databases | https://www.nist.gov/srd | See §2 |
| Cambridge Structural Database (open subset) | Some CSD entries open | https://www.ccdc.cam.ac.uk | Mostly subscription |
| ChemSpider SyntheticPages | Practical organic synthesis procedures (open) | https://www.chemspider.com | Free |
| Organic Syntheses (ACS) | Verified practical procedures | https://www.orgsyn.org | Free (older volumes); new content OA |
| MIT OpenCourseWare Chemistry | Course materials | https://ocw.mit.edu | Free |
| Khan Academy Chemistry | Introductory | https://www.khanacademy.org/science/chemistry | Free; not a research source |
| Wikidata / Wikipedia | Quick lookups; not authoritative | https://www.wikidata.org | Use only for discovery, never as a cited source |
| ChemSpider / PubChem / ChEBI cross-links | Interoperability | | Use to map identifiers (CID ↔ InChIKey ↔ CAS RN ↔ ChEBI ID) |

## 8. Regulatory, standards, and safety bodies

| Body / Document | Covers | URL | Notes |
|-----------------|--------|-----|-------|
| UN GHS (Globally Harmonized System of Classification and Labelling of Chemicals) | Hazard classification, pictograms, H/P-statements, SDS format | https://unece.org/transport/dangerous-goods/guidelines-implementation-ghs-publishing | UN official; Purple Book / GHS Rev. series |
| OSHA Hazard Communication Standard (29 CFR 1910.1200) | SDS requirements, labeling, hazard communication in U.S. workplace | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1200 | Free; incorporates GHS |
| OSHA Chemical Safety / Process Safety | Lab/process safety | https://www.osha.gov/chemical | Free |
| EPA regulations (TSCA, FIFRA, CWA, CAA, RCRA) | Chemical control, pesticides, water/air, waste | https://www.epa.gov/laws-regulations | Free; check current CFR text (eCFR) |
| EU REACH (EC 1907/2006) | Registration, evaluation, authorization, restriction of chemicals in EU | https://echa.europa.eu/regulations/reach | Free; ECHA guidance docs |
| EU CLP Regulation (EC 1272/2008) | EU implementation of GHS | https://echa.europa.eu/regulations/clp | Free |
| ECHA (European Chemicals Agency) | REACH/CLP implementation, dossiers, guidance | https://echa.europa.eu | Free |
| NTP (National Toxicology Program) | Carcinogenicity, reproductive/toxicology studies | https://ntp.niehs.nih.gov | Free reports |
| IARC (International Agency for Research on Cancer, WHO) | Carcinogen classifications (Group 1, 2A, 2B, 3) | https://www.iarc.who.int | Free monographs |
| ATSDR Toxicological Profiles | Toxicology of hazardous substances | https://www.atsdr.cdc.gov | Free |
| WHO Environmental Health Criteria | Chemical risk assessments | https://www.who.int/publications | Free |
| IPCS (International Programme on Chemical Safety) | Joint FAO/WHO chemical safety | https://www.who.int/teams/environment-climate-change-and-health/chemical-safety-and-health | Free |
| OECD Guidelines for Testing of Chemicals | Standardized test methods | https://www.oecd.org/chemicalsafety/testing | Free |
| ISO standards (e.g., ISO 17025 labs, ISO 15189 medical labs, ISO 3696 water) | Quality/technical standards | https://www.iso.org | Many paywalled; some free previews |
| ASTM International (formerly ASTM) | Materials/chemical test methods | https://www.astm.org | Subscription |
| NIST/SEMATECH e-Handbook of Statistical Methods | Data analysis methods | https://www.itl.nist.gov/div898/handbook | Free |
| CRC Handbook / Merck Index | (see §5) | | |
| DOT / IATA / IMDG dangerous goods | Transport of hazardous chemicals | https://www.phmsa.dot.gov, https://www.iata.org | Free guidance |
| NFPA 45 / NFPA 30 / NFPA 704 | Fire/lab safety codes | https://www.nfpa.org | Standards; some free access via NFPA LiNK |
| Prudent Practices in the Laboratory (National Academies) | Lab safety best practices | https://nap.nationalacademies.org | Free PDF (older editions) |
| Bretherick's Handbook of Reactive Chemical Hazards | Reactive hazards | https://www.sciencedirect.com/book/9780080523408 | Subscription |
| Sax's Dangerous Properties of Industrial Materials | Hazards of industrial chemicals | https://www.wiley.com | Subscription |
| Merck Index (already §5) | Physical data, hazards | | |
| Sigma-Aldrich / manufacturer SDSs | Safety data sheets for specific chemicals | https://www.sigmaaldrich.com | Free SDS lookup; manufacturer-specific data — cite as such |

## 9. Historical sources

| Source | Covers |
|--------|--------|
| *A History of Chemistry* — J.R. Partington (4 vols.) | Comprehensive history of chemistry |
| *The History of Chemistry* — E.J. Holmyard | Concise history |
| *A Short History of Nearly Everything* — Bill Bryson | Popular; not scholarly — avoid as sole source |
| *The Periodic Table* — Primo Levi | Literary; historical context |
| *The Chemical History of a Candle* — Michael Faraday | Classic lectures |
| *The Sceptical Chymist* — Robert Boyle | Primary source |
| *Traité élémentaire de chimie* — Antoine Lavoisier | Primary source (1789) |
| *Elements of Chemistry* — Robert Boyle / various | Primary sources |
| *The Origins of Chemistry* — John Buckingham? | (verify) |
| Nobel Prize official site (chemistry prizes, lectures) | https://www.nobelprize.org/prizes/lists/yearly/ — laureate lectures are authoritative first-person accounts |
| *History of Chemistry* journal (Taylor & Francis) | Specialist history journal |
| *Ambix* (journal of history of alchemy/chemistry) | Specialist |
| *Annals of Science* | History of science |
| *Isis* (journal of history of science) | History of science |
| WebElements / Wikipedia (discovery dates) | Discovery attributions — cross-check with Nobel records |

## 10. Specialized / frontier resources

| Source | Covers |
|--------|--------|
| *Chemical Reviews* (ACS) | Authoritative reviews |
| *Accounts of Chemical Research* (ACS) | Research profiles |
| *Chemical Society Reviews* (RSC) | Reviews |
| *Nature Reviews Chemistry* (Springer) | Reviews |
| *Trends in Chemistry* (Cell Press) | Reviews |
| *Angewandte Chemie* communications | Cutting-edge |
| *Journal of the American Chemical Society* communications | Cutting-edge |
| Nobel lectures (chemistry) | Historical/primary |
| IUPAC Technical Reports / Provisional Recommendations (Pure Appl. Chem.) | Current IUPAC positions |
| NIST/JANAF/CCCBDB (see §2) | Standard data |
| CODATA constants (see §2) | Fundamental constants |
| IUPAC Solubility Data Series | Solubility data |
| IUPAC-NIST Solubility Database | Solubility |
| Dortmund Data Bank (DDB) | Thermophysical property data (subscription) |
| TRC Thermodynamic Tables (NIST) | Thermodynamic data |
| Barin thermochemical database | Metallurgical thermochemistry (subscription) |
| FactSage | Metallurgical/oxide thermodynamics (subscription) |
| Materials Project / AFLOW / OQMD | Computed materials |
| NOMAD | Computational materials archive |
| ChemSpider SyntheticPages | Synthetic procedures |
| Organic Syntheses | Verified syntheses |
| Reaxys / SciFinder (see §3) | Literature-derived data (subscription) |
| Beilstein / Gmelin (now Reaxys/SciFinder) | Historical literature |

## 11. Citation and metadata standards

| Standard | Purpose |
|----------|---------|
| DOI (Digital Object Identifier) | Persistent link to papers, datasets, books |
| ISBN | Books |
| ISSN | Journals |
| CAS Registry Number | Chemical substances |
| InChI / InChIKey | Molecular structure identifier |
| SMILES | Molecular structure (line notation) |
| ChEBI ID | Biological chemical entity |
| PubChem CID | PubChem compound |
| PDB ID | Protein/nucleic acid structure |
| CSD refcode | Crystal structure |
| ICSD collection code | Inorganic crystal |
| IUPAC name + common name | Nomenclature |
| R/S, E/Z, syn/anti descriptors | Stereochemistry |
| Hill system | Molecular formula ordering |
| SI units | All quantities |
| CODATA recommended values | Fundamental constants |
| Green Book symbols | Physical chemistry notation |
| Blue Book conventions | Analytical chemistry notation |
| Red Book rules | Inorganic nomenclature |

---

## How agents should cite sources in the corpus

CONVENTIONS.md requires every numeric value to carry units, conditions, and a
source/status note. For bibliography-style citations inside treatises, use the
following conventions:

### Inline citation style
- Use author–year for papers and books: `(Atkins & de Paula, 2014)`.
- For databases and web resources, cite the resource name and version or
  access date: `(NIST Chemistry WebBook, accessed 2026-11-24)`.
- For IUPAC recommendations, cite the specific recommendation: `(IUPAC Gold
  Book, "gold book" entry, accessed 2026-11-24)` or `(IUPAC Red Book, 2005)`.
- For regulations, cite the regulation number: `(29 CFR 1910.1200)` or
  `(REACH Regulation (EC) No 1907/2006)`.

### Bibliography record format (per PAPER- / DATA- identifier)
When creating a bibliography entry for a specific paper, dataset, or standard,
use a consistent record format:

```
### PAPER-000001 — Author et al. (Year), Title, Journal, DOI
- Title: ...
- Authors: ...
- Year: ...
- Journal/Publisher: ...
- DOI: ...
- URL: ...
- Accessed: YYYY-MM-DD
- Type: primary / review / standard / database / preprint
- Relevance: <1-line summary of what it supports in the corpus>
- Status: verified / unverified / superseded
```

For books/standards, replace `DOI` with `ISBN` or `standard number` as
appropriate.

### Linking to corpus identifiers
- Every factual claim that relies on a specific source should carry a
  `PAPER-`, `DATA-`, or `SPEC-` identifier when available, or a direct
  author–year/DOI citation otherwise.
- Numeric constants should cite CODATA or NIST WebBook explicitly.
- Thermodynamic data should cite JANAF or NIST WebBook explicitly.
- Spectral data should cite NIST WebBook, SDBSWeb, or the original literature.
- Biological activity should cite ChEMBL, PubChem, or the original paper.
- Regulatory/safety claims should cite the regulation or SDS directly.

### What NOT to cite
- Wikipedia, general web pages, AI-generated summaries, or unverified blogs.
- Preprints (ChemRxiv, arXiv) unless explicitly labeled as such.
- Secondary sources when a primary source is available.
- Outdated editions of standards when a current edition exists.

### Verification rules
- Always check that a DOI resolves before citing it.
- Verify CAS Registry Numbers via PubChem or SciFinder before recording them.
- Verify IUPAC names against the current Blue/Red/Gold Books.
- Verify constants against the latest CODATA release.
- If a value is uncertain, mark `(unverified)` per CONVENTIONS.md.

---

## Uncertain / needs verification
- OUP chemistry title list — OUP's chemistry portfolio is limited; verify before
  citing an OUP journal.
- PLOS Chemistry status — journal ceased publication; verify successor venue.
- Current edition numbers for IUPAC color books — verify against iupac.org.
- NIST WebBook species count — varies by update; verify current total.
- SDBSWeb compound count — verify current coverage.
- All URLs should be re-checked periodically; institutional access may vary.
