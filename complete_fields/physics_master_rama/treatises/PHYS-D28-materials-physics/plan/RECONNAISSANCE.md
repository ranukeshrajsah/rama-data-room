---
title: "PHYS-D28 MATERIALS PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D28-materials-physics/plan/RECONNAISSANCE.md
document_type: treatise
last_reviewed: 2026-11-30
document_id: PHYS-D28-RECON
version: "1.0 — 2026-11-24"
target_treatise_length: "75,000 words (standard 75k allocation, Blueprint §13)"
department: "VI — Condensed Matter and Materials Physics"
---
# PHYS-D28 MATERIALS PHYSICS — STAGE 1 DOMAIN RECONNAISSANCE

**DOCUMENT ID:** PHYS-D28-RECON
**VERSION:** 1.0 — 2026-11-24
**Target treatise length:** 75,000 words (standard 75k allocation, Blueprint §13)
**Department:** VI — Condensed Matter and Materials Physics

## 1. Discipline identity

Materials Physics is the discipline that explains why materials have the properties they do — structure at every scale (atoms, defects, phases, microstructure, microarchitecture) determines properties (mechanical, thermal, electrical, magnetic, optical, chemical) through physical laws — and that applies this understanding to the discovery, design, processing, and lifecycle of materials. It sits at the intersection of condensed-matter physics, solid-state physics, continuum mechanics, and physical chemistry, and it is the bridge from fundamental physics to materials engineering.

The central intellectual program is the **structure–property relation**: bonding and symmetry set crystal chemistry; defects and microstructure set mechanical behavior; band structure sets transport; interfaces set functional response. A secondary program is **phase stability and transformation** (phase diagrams, CALPHAD, precipitation), and a third is **characterization** — the experimental science of seeing structure (XRD, TEM/STEM, AFM, spectroscopy, scattering, tomography).

Materials Physics is not materials *engineering* (D43 Applied Physics owns applied/technological implementations) nor condensed-matter *theory* (D26/D27 own the underlying many-body and band-structure physics). D28 owns the materials-level synthesis: how those physics results aggregate into classes of materials and enable materials design.

## 2. Scope

**In scope:**
- History: metallurgy (Bessemer 1856, Siemens–Martin, Bessemer process; Hall–Héroult aluminum 1886; Thomas converter; open-hearth); phase equilibria science (Gibbs phase rule 1876; van't Hoff; platinum-metallurgist tradition — Remy, Charlotte; Le Chatelier); polymorphism (carbon; Ostwald rule of stages); solid solutions and Hume-Rothery rules; precipitation hardening (Wilm 1906; age hardening — Guinier & Preston 1938); grain-size strengthening (Hall–Petch 1951/1953); quasicrystals (Shechtman 1984; Nobel 2011); high-entropy alloys (Yeh 2004); metallic glasses (Turnbull/Klement 1960; Duwez splat quenching 1960–64); graphene (Novoselov & Geim 2004; Nobel 2010); perovskite photovoltaics (Miyasaka/Grätzel 2009; Kojima 2009); MXenes (Naguib/Gogotsi 2011).
- Materials characterization: X-ray diffraction (Bragg, powder, Rietveld), TEM/STEM (diffraction, imaging, EDS/EELS), AFM/STM, surface spectroscopy (XPS, UPS, AES, SIMS), vibrational spectroscopy (Raman, IR), neutron and synchrotron scattering, tomography/3D microstructure (serial sectioning, X-ray CT, atom probe), mechanical testing (tensile, hardness, creep, fatigue, fracture — initiation only; continuum fracture mechanics → D09), thermal analysis (DSC/DTA/TGA).
- Structure–property relations: bonding → properties; crystal chemistry; point defects, dislocations (intro), grain boundaries, phases, interfaces, microstructure; phase diagrams and CALPHAD (Gibbs energy, lever rule, Scheil solidification); Hall–Petch, solid-solution, precipitation, work-hardening, grain-boundary strengthening; creep and fatigue phenomenology (deep mechanics → D09).
- Metals and alloys: crystal structures (FCC/BCC/HCP, intermetallics); alloy design; steels and cast irons; superalloys; shape-memory alloys (Nitinol); magnetic alloys (soft/hard); radiation-resistant materials.
- Ceramics and glasses: ionic/covalent bonding; sintering; fracture toughness; glass structure and glass transition; metallic glasses (amorphous metals); glass-ceramics.
- Polymers: chain statistics (random walk, Flory–Huggins → D39 link), glass transition, viscoelasticity (mechanical framework → D09/D10), crystallinity, rubber elasticity, blends and composites intro.
- Composites: rule of mixtures, fiber/matrix, laminates, cellular solids (Gibson & Ashby foams).
- Functional materials: piezoelectrics, ferroelectrics, pyroelectrics, magnetostrictive, thermoelectric, photovoltaic (perovskites, Si), photocatalytic, shape-memory, smart/active materials, magnetocaloric, dielectric materials.
- High-entropy and complex concentrated alloys; metallic glasses; 2D materials (graphene, TMDs, MXenes — introduction; deep nanophysics → D30).
- Biomaterials (introductory only → D38 Biophysics owns biophysical mechanisms).
- Materials databases and informatics: Materials Project, AFLOW, OQMD, NOMAD, JARVIS; ML for materials (feature engineering, property prediction, generative design — methods → D42).
- Sustainability and critical materials: life-cycle thinking, critical raw materials (Li, Co, rare earths), recycling, corrosion degradation.

**Out of scope (deferred):**
- Band theory, phonons, electronic structure formalism → **D27 Solid State Physics** (D28 uses results; does not rederive).
- Many-body theory, magnetism theory, topological phases, strongly correlated systems → **D26 Condensed Matter Physics**.
- Continuum mechanics, elasticity, fracture mechanics, viscoelasticity theory → **D09** (D28 gives materials-level empirical relations: Hall–Petch, creep laws as materials phenomena; D09 owns tensorial stress/strain constitutive frameworks).
- Nanoscale quantum confinement, mesoscopic transport, quantum dots/wires → **D30 Nanophysics** (D28 covers graphene/TMD/MXene *materials* at intro level).
- Chemical reaction dynamics, catalysis mechanisms, solvation → **D39 Chemical Physics**.
- MD/DFT simulation methods → **D42 Computational Physics** (D28 covers materials *applications* of databases/ML).
- Applied engineering design, manufacturing processes detail, device physics → **D43 Applied Physics** (D28 covers the physics enabling them).
- Superconducting materials → **D29**; semiconductor device physics → D27/D43.
- Biomolecular materials mechanisms → **D38 Biophysics**.
- Corrosion electrochemistry detail → D39/D43 boundary; D28 covers corrosion *physics* (passivation, stress-corrosion) intro.

## 3. Branch/subdiscipline map

1. History of materials science (metallurgy → physical metallurgy → materials science unification)
2. Fundamental concepts & terminology (structure hierarchy, bonding, defects, phases)
3. Mathematical foundations (crystallography group theory intro, thermodynamics of solutions, kinetics — Arrhenius, Fick; statistics of polymers; diffraction math)
4. Laws & equations (Bragg's law, phase rule, lever rule, Hall–Petch, Nernst/Arrhenius, rule of mixtures, Vegard's law, Clausius–Clapeyron for phase boundaries, Landau free energy preview)
5. Theoretical frameworks (crystal chemistry, phase-equilibria thermodynamics, solidification theory, defect theory, micromechanics, glass-transition theories — free volume/Kauzmann/VFT, materials informatics)
6. Phenomena & mechanisms (strengthening mechanisms, phase transformations, sintering, diffusion, creep, fatigue initiation, functional couplings)
7. Characterization science (diffraction, microscopy, spectroscopy, scattering, thermal analysis, tomography)
8. Applications (structural materials, functional devices, energy materials, biomedical intro)
9. Advanced topics (HEAs, metallic glasses, quasicrystals, 2D materials, metastable phases, extreme environments)
10. Cross-domain relationships, open problems, reference archive, synthesis, bibliography

## 4. Mathematical prerequisites

Algebra, trigonometry, calculus of one and several variables, vectors and tensors (intro), ordinary and partial differential equations (diffusion equation, wave), basic probability/statistics, complex numbers (optics/diffraction), elementary group theory (crystallographic point groups — definitions and counting only), thermodynamics (Gibbs free energy, chemical potentials — D06 prerequisite). D03 supplies variational methods, group theory depth; D06 supplies thermodynamic formalism; D07 supplies statistical mechanics; D20/D27 supply quantum basis of bonding/band theory.

## 5. Notation conventions (fixed for this treatise)

- Crystal structures: Pearson symbols; lattice parameters *a, b, c*, angles α, β, γ; Miller indices (hkl), directions [uvw], planes (hkl); reciprocal lattice **G** = h**a*** + k**b*** + l**c***.
- Thermodynamics: *G* Gibbs free energy, *g* molar Gibbs energy, μᵢ chemical potential, *a*ᵢ activity, *X*ᵢ mole fraction, *f*ᵢ activity coefficient, *k* Boltzmann constant (1.380649×10⁻²³ J/K exact), *R* gas constant 8.314462618 J/(mol·K).
- Kinetics: *D* diffusion coefficient (m²/s), *Q* activation energy (J/mol), *k* rate constant (s⁻¹), *τ* relaxation time.
- Mechanical: σ stress (Pa), ε strain, *E* Young's modulus (Pa), ν Poisson ratio, *K*ᵢ stress intensity factor (MPa·√m), *H* hardness, *d* grain size (m).
- Materials constants cited with units and, where applicable, uncertainty: lattice parameters ±0.001 Å typical; properties with stated temperature and test conditions.

## 6. Neighboring domains and boundary rulings

| Neighbor | Boundary ruling |
|---|---|
| D26 Condensed Matter | D26 owns many-body theory, magnetism, topology, correlations; D28 owns materials-level structure–property synthesis. |
| D27 Solid State Physics | D27 owns band theory, phonons, defects quantum mechanics, semiconductor physics; D28 uses band structures and defect energetics as inputs. |
| D09 Continuum Mechanics | D09 owns stress/strain tensors, elasticity, fracture mechanics, viscoelasticity theory; D28 owns materials-level empirical strengthening laws (Hall–Petch etc.) and their microstructural origins. |
| D30 Nanophysics | D30 owns quantum confinement/mesoscopic physics; D28 covers graphene/TMD/MXene as *materials* (synthesis, properties, applications) at introductory level. |
| D39 Chemical Physics | D39 owns reaction dynamics, catalysis, solvation; D28 covers materials chemistry at equilibrium/kinetics level. |
| D42 Computational Physics | D42 owns simulation methods (MD, DFT algorithms, HPC); D28 covers materials databases and ML *applications*. |
| D43 Applied Physics | D43 owns device/engineering implementation; D28 owns the physics of the materials themselves. |
| D38 Biophysics | D38 owns biomolecular mechanisms; D28 covers biomaterials (biocompatibility, implants) intro only. |
| D29 Superconductivity | Superconducting materials → D29; D28 notes superconducting alloys only in alloy-design context. |
| D49 Nonlinear Dynamics | Glass-transition/nonlinear relaxation frontiers cross-ref; D28 treats VFT phenomenology. |

## 7. Key figures and their canonical contributions (verified)

- **Ancient/medieval:** Damascus steel (pattern-welded carbon steel, ~3rd c. CE tradition); Chinese cast iron (Han dynasty, ~5th c. BCE–1st c. CE); Bessemer's ancestors: Huntsman crucible steel (1740s), Cort puddling (1784).
- **19th century:** Bessemer (1856 converter steel); Siemens–Martin open-hearth (1860s); Hall–Héroult aluminum process (1886, independently); Gibbs phase rule (1876–78); van't Hoff chemical thermodynamics (1880s); Osmond & Le Chatelier (French physical metallurgy, 1880s–90s); Roberts-Austen diffusion studies (1890s).
- **20th century:** Hume-Rothery (electron concentration rules, 1920s–40s); Wilm (age hardening, 1906); Guinier & Preston (precipitate clusters, 1938); Hall (1951) & Petch (1953) grain-size strengthening; Orowan (dislocation theory, 1934–40s); Taylor/Frank dislocations (1934); Zener/Cahn grain growth; Polanyi/Turnbull nucleation theory (1940s–50s); Turnbull & Klement (metallic glass concept, 1958–60); Duwez (splat quenching, 1960); Shechtman (quasicrystal, 1982; Nobel 2011); Tsai/Yeh (HEA, 2004); Novoselov & Geim (graphene, 2004; Nobel 2010); Kojima et al. (perovskite solar, 2009); Naguib et al. (MXenes, 2011); Jain et al. (Materials Project, 2013).

## 8. Landmark experiments/evidence

- Bessemer converter trials (1855–56); Hall–Héroult electrolysis (1886).
- Guinier's small-angle X-ray scattering (SAXS) of age-hardened Al–Cu (1938).
- Hall–Petch data on iron and steel grain sizes (1951–53).
- Turnbull/Klement nucleation-rate measurements in undercooled liquids.
- Shechtman's electron diffraction patterns (1982) — 10-fold symmetry; initial rejection/controversy resolved by 1987.
- Novoselov & Geim micromechanical exfoliation + quantum Hall effect in graphene (2004–05).
- Kojima et al. 3.8% efficient perovskite DSSC (2009); rapid rise to >25% certified.
- Modern characterization milestones: aberration-corrected STEM (~2008), atom probe tomography (3D near-atomic), synchrotron X-ray PDF analysis, cryo-EM of materials.

## 9. Research literature (primary anchors)

Tier-1 primary: Gibbs (1876–78 phase rule papers); Wilm German patent 1906 (DRP 148259); Guinier & Preston (J. Physique Radium 1938); Petch J. Iron Steel Inst. 174 (1953); Hall Proc. Phys. Soc. B 64 (1951); Shechtman et al. Phys. Rev. Lett. 53 (1984); Yeh et al. Adv. Eng. Mater. 6 (2004); Novoselov et al. Science 306 (2004); Kojima et al. JACS 131 (2009); Jain et al. APL Materials 1 (2011? no — 011002, 2013); Naguib et al. Adv. Mater. 23 (2011).
Tier-2 texts: Callister; Shackelford; Askeland & Phulé; Ashby & Jones (Engineering Materials 1 & 2); Kittel; Ashcroft & Mermin; Barsoum; Jones (ceramics); Hull & Bacon; Hertzberg; Lawn; Sperling; Strobl; Gibson & Ashby; Porter & Easterling; Cahn (Phase Equilibria and Phase Diagrams); Marder.
Tier-3 databases/reviews: Materials Project; AFLOW; OQMD; NOMAD; JARVIS; Miracle & Senkov Acta Mater. 2017; Takeuchi et al. Nat. Commun. 2017; Green, Ho-Baillie & Snaith Nat. Mater. 2014 (perovskites); Geim & Novoselov Nat. Mater. 2007 (graphene review); NIST databases.

## 10. Known pitfalls to avoid

- Confusing strength (stress at failure) with toughness (energy to failure) and hardness (indentation resistance) — these are distinct materials properties.
- Treating Hall–Petch as universal — it breaks down at nanoscale grain sizes (inverse Hall–Petch); flag as Level B with domain limits.
- Hall–Héroult history: both patented 1886 independently; earlier attempts by others (Bunsen, Deville) — avoid sole-credit myth.
- Shechtman controversy: his 1982 observation was rejected by establishment; validated by independent groups (Blech, Gratias, Cahn) — present as resolved controversy.
- "Metallic glass" = amorphous metal, not a glass-ceramic or oxide glass.
- Hume-Rothery rules are guidelines, not laws — many exceptions; Level C.
- Perovskite solar cell stability is the unsolved problem — efficiency ≠ durability; do not oversell.
- High-entropy alloy "four core effects" are a framework, not established laws — present as working hypotheses (Level C/D).
- Ostwald's rule of stages is empirical, with many exceptions (e.g., direct stable-phase formation common) — Level B/C.
- Vegard's law, rule of mixtures, lever rule — mark as approximations/models.
- Do not fabricate numerical values; cite property values with conditions (temperature, processing, test method).

## 11. Completion criteria for this treatise

All 15 parts developed; ≥50k words (target 75k); hierarchical topic tree ≥3 levels per S1; claim tags per S2; audit file `audit/PHYS-D28_AUDIT.md` signed off before COMPLETE status; `00_metadata.json` kept current per S3.
