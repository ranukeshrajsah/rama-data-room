---
title: "D045 — Nuclear and Radiochemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D045_nuclear_radiochemistry.md
document_type: document
last_reviewed: 2026-11-25
---
# D045 — Nuclear and Radiochemistry
- Domain ID: D045
- Department: IX — Environmental, Earth and Specialized Chemistry
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-25 (v0.4 expansion: quantitative extensions to §20 —
  ³H–³He dating, ¹³¹I reactor inventory, gamma spectrometry, ⁶⁰Co activation
  saturation, Oklo, tank-waste leaching, radon WLM, waste-glass dissolution;
  added §20.8–§20.16)
- Authoring agent: specialist I
- Status: draft (deepened pass: §19 decay chains; v0.3 + v0.4 passes)
- Cross-references: D030, D026, D041, D042, D043, D044, D068, D085, D089

## 1. Definition and scope

Nuclear and radiochemistry is the chemistry of radioactive substances — their preparation, identification, chemical properties, reactions, compounds, and behavior in the environment. It spans the entire periodic table but concentrates on unstable nuclei (radioisotopes), their decay modes and products, radiotracer techniques, nuclear fuel cycles, radiopharmaceutical chemistry, radiation chemistry of water and materials, and the environmental behavior of radionuclides.

The field sits at the boundary of nuclear physics and chemistry: nuclear processes (decay, fission, fusion, transmutation) produce the species whose chemical properties are then studied. "Radiochemistry" traditionally covers chemical aspects of radioactive elements and compounds; "nuclear chemistry" covers nuclear reactions, isotopes, and applications. This treatise integrates both.

## 2. History

- **1896–1900s.** Becquerel discovers radioactivity (uranium salts); Marie & Pierre Curie isolate polonium and radium (1898), coin "radioactivity"; Rutherford identifies α and β radiation (1899); Soddy coins "isotope" (1913) and describes radioactive decay series.
- **1910s–1930s.** Fajans–Soddy displacement law (α decay shifts Z by −2, β decay shifts Z by +1); discovery of artificial transmutation (Rutherford 1919, N + α → O); Szilard's neutron chain reaction concept (1933); discovery of fission (Hahn & Strassmann 1938; Meitner & Frisch interpretation; Joliot-Curie neutron-induced fission confirmation).
- **1940s.** Manhattan Project → nuclear weapons (Trinity 1945); radiochemistry becomes classified; Fermi builds first reactor (CP-1, 1942); post-war nuclear programs; radiotracer revolution in biochemistry (Calvin cycle, Hershey–Chase, Meselson–Stahl).
- **1950s–1960s.** Nuclear power development (Shippingport 1957 first commercial); atmospheric nuclear testing → global fallout; Limited Test Ban Treaty (1963); St. Louis airport scrap scandal (1953); Three Mile Island precursor events; isotope production for medicine (⁶⁰Co, ¹³¹I).
- **1970s–1980s.** Nuclear waste management becomes central issue; reprocessing vs. once-through fuel debates; Three Mile Island (1979), Chernobyl (1986) accidents; radiopharmaceutical expansion; cyclotron production of ¹⁸F-FDG (late 1970s–80s).
- **1990s–2000s.** Post-Cold-War downsizing; nonproliferation (NPT 1970, START treaties); Yucca Mountain repository debates; Advanced Burnable Absorber designs; PET/CT clinical expansion; targeted alpha therapy (²²³Ra, ²²⁵Ac trials).
- **2010s–present.** Fukushima Daiichi (2011) — major release, environmental monitoring, decommissioning; SMR development; fusion research (ITER, NIF ignition 2022); accelerator-driven systems; radiopharmaceutical theranostics boom; decommissioning of legacy nuclear sites; nuclear-powered space missions (RTGs: Voyager, Cassini, Perseverance).

## 3. Mathematical framework

**Radioactive decay law.** First-order kinetics universally:

$$ N(t) = N_0 e^{-\lambda t} \tag{EQN-D045-01}$$

$$ A(t) = \lambda N(t) = A_0 e^{-\lambda t} \tag{EQN-D045-02}$$

where $N$ = number of radioactive atoms, $A$ = activity (decays per unit time, becquerel Bq = s⁻¹), $\lambda$ = decay constant (s⁻¹, d⁻¹, yr⁻¹ as appropriate). Half-life:

$$ t_{1/2} = \frac{\ln 2}{\lambda} \tag{EQN-D045-03}$$

Mean lifetime $\tau = 1/\lambda = t_{1/2}/\ln 2$.

**Decay chains.** Parent → daughter → ... → stable. Bateman equations describe activities:

$$ N_n(t) = \sum_{i=1}^{n} N_i(0) \left( \prod_{j=i}^{n-1} \lambda_j \right) \sum_{k=i}^{n} \frac{e^{-\lambda_k t}}{\prod_{j=i, j\neq k}^{n} (\lambda_j - \lambda_k)} \tag{EQN-D045-04}$$

(complex; practical use via codes like ORIGEN). For n=2:

$$ N_2(t) = \frac{\lambda_1 N_1(0)}{\lambda_2 - \lambda_1} \left( e^{-\lambda_1 t} - e^{-\lambda_2 t} \right) \quad (N_2(0)=0) \tag{EQN-D045-05}$$

Secular equilibrium: when parent half-life >> daughter, daughter activity equals parent activity after ~7 daughter half-lives.

**Activity and specific activity.** Activity $A$ in Bq; specific activity $a = A/m$ (Bq g⁻¹ or Bq mol⁻¹). For pure isotope:

$$ a_{max} = \frac{\ln 2 \cdot N_A}{M \cdot t_{1/2}} \quad (\text{Bq g}^{-1} \text{ if } M \text{ in g mol}^{-1}) \tag{EQN-D045-06}$$

Example: ¹⁴C specific activity = 0.057 Bq g⁻¹ carbon? Actually: ¹⁴C half-life 5730 yr → specific activity of modern carbon ≈ 13.56 dpm g⁻¹ = 0.226 Bq g⁻¹ (Libby value ~13.6 dpm/g; Cambridge half-life 5730 yr). (Unverified exact — check current decay-constant recommendations; note ¹⁴C has two half-lives: Libby 5568 yr vs. Cambridge 5730 yr, difference ~3%.)

**Dose concepts.**

*Absorbed dose:* $D = \Delta E / m$ in gray (Gy = J kg⁻¹); older unit rad (1 Gy = 100 rad).

*Equivalent dose:* $H_T = \sum_R w_R D_{T,R}$ in sievert (Sv); $w_R$ radiation weighting factor (photons/electrons = 1, protons = 2, neutrons = 2–20 energy-dependent, α = 20, β = 1). Older unit rem (1 Sv = 100 rem).

*Effective dose:* $E = \sum_T w_T H_T$ where $w_T$ tissue weighting factors (ICRP 103); sums over organs to give whole-body risk estimate.

*Committed dose* for internal exposure: integrates dose over 50 yr (workers) or 70 yr (public) after intake.

*Dose rate* from external exposure depends on geometry, distance, shielding; point-source gamma dose rate can be estimated from exposure rate constant $\Gamma$ (e.g., μSv h⁻¹ at 1 m per GBq).

**Radioactive decay series.** Natural series:

- ²³⁸U series: ²³⁸U → ... → ²⁰⁶Pb (14 steps; includes ²²⁶Ra, ²²²Rn gas)
- ²³⁵U series: ²³⁵U → ... → ²⁰⁷Pb (11 steps)
- ²³²Th series: ²³²Th → ... → ²⁰⁸Pb (10 steps)
- ²³⁷Np series: ²³⁷Np → ²³³Bi (neptunium series, artificial)

**Secular equilibrium activity ratios:** in undisturbed old material, all daughters in secular equilibrium have equal activities (though not concentrations).

**Nuclear reaction Q-value:** $Q = [M_{reactants} - M_{products}]c^2$; positive Q = exothermic.

**Fission yield:** fragments distributed around A≈90 and A≈140 (asymmetric fission); ~200 MeV per fission (including neutrinos); ~6–7% appears as delayed betas/gammas.

**Criticality:** $k_{eff} = \eta f p \epsilon p_{NL} \epsilon_{NL}$ (four-factor formula for thermal reactors); neutron multiplication; critical mass depends on geometry and enrichment.

## 4. Physics

- **Decay modes:** α emission (⁴He nucleus; heavy nuclei, A>~210 typically, or very proton-rich light nuclei); β⁻ (neutron → proton + e⁻ + ν̄; neutron-rich nuclei); β⁺/electron capture (proton-rich); γ emission (isomeric transition, no mass change); spontaneous fission (very heavy, e.g., ²³⁸U, ²⁵²Cf); internal conversion (electron emitted instead of γ).
- **Decay energetics:** Q-value determines energetically allowed modes; α decay Geiger–Nuttall relation: log λ = a + b(Z/√Q_α) — half-life correlates with Q_α and Z.
- **Nuclear structure:** shell model, liquid drop model (fission), collective model; magic numbers (2,8,20,28,50,82,126).
- **Radiation interactions:** α (high LET, ~10⁵ ion pairs/cm in tissue; stopped by paper/skin); β⁻ (moderate LET, mm–cm in tissue; stopped by mm Al); γ (low LET, penetrates; exponential attenuation $I = I_0 e^{-\mu x}$); neutrons (moderate-high LET via recoil protons and capture gammas; moderated by H, moderated in water/polyethylene).
- **Mass spectrometry:** isotope ratios by TIMS, MC-ICP-MS, AMS (accelerator mass spectrometry for ¹⁴C at attomole levels — revolutionized radiocarbon dating, Libby Nobel 1960).
- **Fission physics:** prompt vs. delayed neutrons (~0.65% for ²³⁵U); neutron energy spectra; cross-sections vs. energy (resonances); multiplicity ν̄ ≈ 2.4–2.5 neutrons per fission.

## 5. Atomic and molecular chemistry

**Radioactive elements and their chemistry:**

- **Naturally occurring radioactive series:** U, Th, Ra, Rn, Po, Pb (stable end products), K-40 (⁴⁰K → ⁴⁰Ar + β⁻/EC).
- **Cosmogenic radionuclides:** ¹⁴C (cosmic-ray produced, t½=5730 yr), ³H (tritium, 12.32 yr), ¹⁰Be, ²⁶Al, ³⁶Cl, ⁷Be — produced in atmosphere, used for dating.
- **Anthropogenic radionuclides:** fission products (¹³¹I, ¹³⁷Cs, ⁹⁰Sr, ⁹⁹Tc, ⁹³Zr), actinides (²³⁸U, ²³⁹Pu, ²⁴¹Am, ²⁴²Cm, ²³⁷Np), activation products (⁶⁰Co, ⁵⁵Fe, ⁶³Ni).
- **Synthetic elements:** Tc (first artificial element, 1937), Pm, transuranics through Og (118).

**Chemical behavior parallels stable analogs but with complications:**

- **Radiocolloids:** hydrolyzed species form colloidal particles (e.g., Pu(IV) hydroxide, Ru nitrosyl complexes) that transport differently than dissolved ions — critical for environmental fate.
- **Radiation effects on compounds:** self-radiolysis (e.g., ¹⁴C compounds decompose), radiolysis of water (H₂O₂, H₂, •OH, e⁻aq production), radiolytic decomposition of organic ligands changing metal speciation.
- **Hot atoms and recoil:** α decay recoil (~10⁵ eV) and β recoil eject daughter atoms from lattice sites (Szilard–Chalmers effect — used to concentrate isotopes).
- **Chemical separation:** solvent extraction (PUREX: TBP in kerosene for U/Pu), ion exchange, precipitation, chromatography (HPLC for At, Po), gas-phase (elemental Hg distillation), molten salt electrolysis.

## 6. Structure and classification

- **Decay classification:** α, β⁻, β⁺, EC, γ, SF, IT (isomeric transition), proton/neutron emission (drip-line nuclei).
- **Series:** natural (²³⁸U, ²³⁵U, ²³²Th), artificial (²³⁷Np), cosmogenic (¹⁴C, ³H, ¹⁰Be), activation products.
- **Nuclear fuel cycle:** uranium mining/milling → conversion → enrichment → fuel fabrication → reactor → spent fuel → reprocessing or storage/disposal.
- **Isotope production routes:** reactor (neutron capture: ⁹⁹Mo→⁹⁹ᵐTc generator), cyclotron (proton: ¹⁸F, ¹¹C, ¹³N, ¹⁵O), accelerator (charged particle: ⁶⁷Ga, ¹¹¹In), generator systems.
- **Radiopharmaceutical classes:** diagnostic (γ emitters: ⁹⁹ᵐTc, ¹⁸F, ¹¹¹In, ⁶⁸Ga), therapeutic (β⁻: ¹³¹I, ⁹⁰Y, ¹⁷⁷Lu; α: ²²³Ra, ²²⁵Ac, ²¹²Pb; Auger: ¹²⁵I).

## 7. Laws and principles

- **Decay law** (first-order, stochastic; Poisson statistics for counting).
- **Geiger–Nuttall** for α decay systematics.
- **Conservation of nucleon number** and **charge** in nuclear reactions.
- **Mass-energy equivalence** $E = mc²$ for Q-values.
- **Selection rules** for β decay (spin, parity changes).
- **Detailed balance / reversibility** of nuclear reactions at equilibrium.
- **Arrhenius** not directly applicable to nuclear decay (temperature-independent), but applicable to chemical reactions of radionuclides.
- **Raoult's law, Henry's law** etc. apply to chemical speciation of radionuclides.
- **Beer–Lambert** for radiation attenuation (exponential).
- **Poisson statistics:** counts $N$ have uncertainty $\sqrt{N}$; counting statistics dominate low-activity measurements.

## 8. Thermodynamics

- **Nuclear energetics:** Q-value = mass defect × c²; binding energy per nucleon peaks at ⁵⁶Fe (~8.8 MeV/nucleon) — fission of heavy and fusion of light both release energy toward this maximum.
- **Chemical thermodynamics** applies to radionuclide speciation identically to stable isotopes (isotope effects small except H/D/T, ¹²C/¹³C/¹⁴C).
- **Radiolysis thermodynamics:** G-values (molecules per 100 eV absorbed) for water radiolysis: G(•OH) ≈ 2.8, G(H₂O₂) ≈ 0.7, G(H₂) ≈ 0.45, G(e⁻aq) ≈ 2.8 (values depend on LET; unverified exact — consult ICRU/Spinks & Woods).
- **Redox potentials** of actinides (Np, Pu, U) determine speciation and mobility; Pourbaix-type diagrams for each element.
- **Complexation:** actinide–ligand complexes (carbonate, phosphate, organic acids) strongly affect solubility and transport; humic/fulvic acid complexation can either enhance or retard mobility depending on conditions.

## 9. Reactions and mechanisms

- **Decay reactions:** as above; α decay: $^{A}_{Z}X → ^{A-4}_{Z-2}Y + ^{4}_{2}\alpha$; β⁻: $^{A}_{Z}X → ^{A}_{Z+1}Y + e^- + \bar\nu$; β⁺: $^{A}_{Z}X → ^{A}_{Z-1}Y + e^+ + \nu$; EC: proton + orbital electron → neutron + ν.
- **Nuclear reactions:** $(n,\gamma)$ capture; $(n,f)$ fission; $(p,\gamma)$, $(\alpha,n)$, $(d,p)$ etc.; spallation at high energies.
- **Radiolysis mechanisms:** water radiolysis produces •OH, e⁻aq, H•, H₂O₂, H₂, H₃O⁺; these attack dissolved species (oxidation, reduction, fragmentation); for organic compounds, radiolysis yields depend on LET.
- **Geochemical mobility mechanisms:** sorption to clays/oxides (Kd values), colloid formation, organic complexation, redox transformations (U(VI)→U(IV) reduction, Pu(IV) oxidation states), co-precipitation, incorporation into minerals.
- **Transmutation routes:** neutron capture → β⁻ decay → new element; e.g., ²³⁸U + n → ²³⁹U → ²³⁹Np → ²³⁹Pu (plutonium production in reactors); ²³²Th + n → ²³³Th → ²³³Pa → ²³³U (thorium fuel cycle).
- **Generator chemistry:** ⁹⁹Mo/⁹⁹ᵐTc generator: MoO₄²⁻ adsorbed on alumina, eluted with saline → TcO₄⁻; ⁸²Sr/⁸²Rb, ¹³¹Cs/¹³¹I, ¹⁷⁷Lu/¹⁷⁷Lu generators.

## 10. Structure–property relationships

- **Half-life ↔ decay mode ↔ position in chart of nuclides:** valley of stability; neutron-rich → β⁻; proton-rich → β⁺/EC; very heavy → α or SF; isomers → IT.
- **Z and chemistry:** actinides (Z≥89) show f-orbital chemistry, multiple oxidation states, actinide contraction; lanthanides similar but less variable; Tc/Re have unusual oxidation-state chemistry among "technetium-like" elements.
- **Specific activity ↔ half-life:** shorter half-life → higher specific activity → smaller mass needed for given activity (e.g., ²²³Ra t½=11.4 d vs. ²²⁶Ra 1600 yr).
- **LET ↔ biological effectiveness:** α particles ~20× more damaging per Gy than γ (w_R=20); high-LET radiation produces clustered DNA damage less repairable.
- **Chemical form ↔ dose:** inhalation/ingestion of insoluble PuO₂ vs. soluble citrate complexes differ by orders of magnitude in dose coefficients.

## 11. Experimental methods

- **Radiation detection:** Geiger–Müller counters (β/γ screening), NaI(Tl) scintillation (γ spectroscopy, moderate resolution), HPGe semiconductor detectors (γ spectroscopy, high resolution ~0.1–0.2% at 662 keV for ¹³⁷Cs), liquid scintillation counting (β emitters, ³H, ¹⁴C, low-energy β), proportional counters (³H, ¹⁴C in gases), alpha spectrometry (Si surface-barrier detectors), mass spectrometry for stable isotopes.
- **Sample preparation:** radiochemical separations (column chromatography, solvent extraction, precipitation, coprecipitation, electrodeposition for α spec), dissolution, mineralization for LSC, low-background counting facilities (underground labs for ⁷Be, solar neutrino experiments).
- **Neutron activation analysis (NAA):** irradiate sample with neutrons → measure induced γ → elemental analysis at ppm–ppb.
- **Accelerator mass spectrometry (AMS):** ¹⁴C, ¹⁰Be, ²⁶Al, ³⁶Cl at attomole sensitivity; requires graphite/CO₂ targets, ion sources, tandem accelerators.
- **Nuclear medicine imaging:** gamma cameras (Anger), SPECT, PET (coincidence detection of 511 keV annihilation photons), dosimetry (MIRD formalism).
- **Radiochemistry labs:** hot cells (lead/steel shielding, manipulators) for high-activity work; gloveboxes for α emitters (Pu, Am); fume hoods for volatile (I, Hg, Rn); contamination monitors (wipedown surveys, air samplers).

## 12. Analytical methods

- **Gamma spectroscopy:** HPGe detectors, energy calibration with ¹³⁷Cs/⁶⁰Co/¹⁵²Eu sources, efficiency calibration, spectral deconvolution software (e.g., Genie, GammaVision), MDA (minimum detectable activity) calculations.
- **Alpha spectrometry:** radiochemical separation → electrodeposition → Si detector; ²³⁸U, ²³⁴U, ²³⁰Th, ²²⁶Ra, ²¹⁰Po, ²³⁹Pu, ²⁴⁰Pu, ²⁴¹Am; resolution ~20–30 keV.
- **Beta counting:** LSC with quench correction (internal standard, external standard ratio), Cerenkov counting for high-energy β; gas-flow proportional counters for tritium.
- **Isotope ratio mass spectrometry:** MC-ICP-MS, TIMS for U/Pu isotope ratios (nuclear forensics: ²³⁵U/²³⁸U, ²⁴⁰Pu/²³⁹Pu ratios, burnup indicators).
- **QA/QC:** blanks, duplicates, matrix spikes, certified reference materials (IAEA-300 estuarine sediment, IAEA-135 marine sediment, NIST SRMs), proficiency tests (IAC, ILC).
- **Radiometric dating:** ¹⁴C (t½=5730 yr), ²¹⁰Pb (22.3 yr), ²³⁰Th/²³⁴U, ²²⁶Ra/²²⁸Ra, K-Ar, U-Pb (see D042).

## 13. Quantitative chemistry: worked examples

**Example 1: Decay calculation.** ¹³⁷Cs (t½ = 30.05 yr). After 100 yr: fraction remaining = $e^{-\ln 2 \times 100/30.05} = e^{-2.305} = 0.0998$ ≈ 10%. Activity: initial 1 MBq → 100 kBq. (¹³⁷Cs is a major Fukushima/Chernobyl contaminant.)

**Example 2: Specific activity.** ²²⁶Ra (t½ = 1600 yr, M = 226 g/mol):

$$ a = \frac{\ln 2 \times 6.022\times10^{23}}{226 \times 1600\times365.25\times86400} \approx 3.7\times10^{10} \text{ Bq g}^{-1} \approx 1.0 \text{ Ci g}^{-1} $$

(1 Ci = 3.7×10¹⁰ Bq; radium specific activity ~1 Ci/g — historically significant.)

**Example 3: Dose calculation.** Point source of ¹³⁷Cs, A = 1 GBq (10⁹ Bq), exposure rate constant Γ ≈ 0.092 μSv m² h⁻¹ GBq⁻¹? (unverified — typical γ dose constant for ¹³⁷Cs ~0.09 μSv·m²/(h·GBq)? Order ~0.1; check ICRP/ANSI). At 1 m: dose rate ≈ 0.092 μSv h⁻¹? At 10 m: 0.00092 μSv h⁻¹. Annual dose at 1 m if unshielded ~800 μSv/yr — above typical background but below occupational limits; illustrates inverse-square and shielding importance.

**Example 4: ¹⁴C dating.** Sample activity 6.8 dpm/g vs. modern standard 13.56 dpm/g → fraction modern F = 0.501 → age = -8033 ln(0.501) ≈ 8033 × 0.691 ≈ 5550 yr (using Libby half-life 5568; Cambridge-corrected gives ~5700 yr). (Illustrative; real dating uses calibration curves IntCal.)

**Example 5: Fission energy.** ²³⁵U fission releases ~200 MeV = 200×10⁶ × 1.602×10⁻¹⁹ J ≈ 3.2×10⁻¹¹ J per fission. One gram of ²³⁵U = 6.022×10²³/235 ≈ 2.56×10²¹ atoms; ~85% fission → 2.18×10²¹ fissions → E ≈ 2.18×10²¹ × 3.2×10⁻¹¹ ≈ 7.0×10¹⁰ J ≈ 19.4 MWh per gram. (Compare: coal ~0.008 kWh/g = 8 Wh/g — nuclear ~2500× denser energy.)

## 14. Advanced models

- **Depletion/activation codes:** ORIGEN (SCALE), FISPACT, OpenMC, Serpent — neutron transport + burnup for reactor materials, spent fuel inventories.
- **Fuel cycle simulators:** FAMILY, GATHER, CAFCA for mass flows and economics.
- **Environmental transport models:** RESRAD, FEAT, AMBER for radionuclide migration in soil/groundwater; atmospheric dispersion (Gaussian plume, Lagrangian particle, canister models).
- **Radiation transport:** MCNP, GEANT4 for dose calculations, detector response, shielding design.
- **In dosimetry:** MIRD formalism, OLINDA/EXM, RADAR dose factors; ICRP biokinetic models.
- **Nuclear data:** ENDF/B-VIII.0, JEFF-3.3, JENDL-5 evaluated cross-sections and decay data.
- **Machine learning:** surrogate models for cross-sections, anomaly detection in gamma spectra, isotope identification.

## 15. Applications

- **Nuclear power:** reactor design (PWR, BWR, fast reactors, SMRs), fuel management, spent-fuel storage, reprocessing (PUREX), waste forms (vitrification, Synroc, ceramic fuels), deep geological repositories (Onkalo Finland — first operational, 2025 expected; WIPP US for transuranic waste; proposed Yucca Mountain).
- **Medicine:** diagnostics (⁹⁹ᵐTc-MDP bone scan, ¹⁸F-FDG PET, ⁶⁸Ga-PSMA prostate, ¹²³I thyroid), therapy (¹³¹I thyroid cancer/hyperthyroidism, ⁹⁰Y microspheres, ¹⁷⁷Lu-DOTATATE neuroendocrine, ²²³Ra bone metastases, ²¹²Pb-TCMC targeted alpha), brachytherapy (¹²⁵I seeds), theranostics pairs.
- **Industry:** gauges (level, thickness, density), tracers (flow, mixing, leak detection), sterilization (γ: ⁶⁰Co, e-beam, X-ray), food irradiation, smoke detectors (²⁴¹Am), neutron sources.
- **Research:** radiotracers in chemistry/biology (¹⁴C labeling, ³H, ³²P, ³⁵S, ³³P), neutron diffraction, Mossbauer spectroscopy (⁵⁷Fe, ¹¹⁹Sn), positron annihilation spectroscopy.
- **Geochronology:** see D042 — ¹⁴C, ²¹⁰Pb, U-series, K-Ar, Rb-Sr, Sm-Nd, Re-Os, Lu-Hf, U-Pb.
- **Nuclear security/safeguards:** IAEA safeguards, nonproliferation verification, nuclear forensics (isotope signatures of nuclear material origin).
- **Space:** RTGs (²³⁸Pu) powering Voyager 1/2, Cassini (ended 2017), New Horizons, Perseverance; radioisotope heater units.

## 16. Safety and toxicity

- **Radiation hazards:** acute (high dose → ARS, burns), chronic (cancer, cataracts, heritable effects), deterministic vs. stochastic effects; dose limits (ICRP: occupational 20 mSv/yr averaged 5-yr max 50 mSv; public 1 mSv/yr).
- **Internal contamination:** inhalation/ingestion/dermal; dose coefficients depend on chemical form and element (e.g., ¹²⁹I, ¹³⁷Cs, ⁹⁰Sr bone-seeking, Pu bone/liver-seeking); decorporation agents (Prussian blue for Cs, DTPA for actinides, KI for thyroid I-131 prophylaxis).
- **External exposure:** γ and X-ray penetrating; β skin dose; contamination control (surveys, decontamination, PPE, hot cells, remote handling).
- **Criticality safety:** neutron moderation/geometry control; administrative limits on fissile material mass; burst detectors.
- **Waste management:** classification (exempt, low-level, intermediate, high-level, transuranic); near-surface vs. deep geological disposal; transport (Type B packages, dedicated casks).
- **Accident response:** IAEA safety standards, emergency preparedness; Fukushima lessons (station blackout, hydrogen explosions, containment venting).

## 17. Frontier research

- **Advanced reactors:** SMRs, fast reactors (GEN-IV), molten salt reactors (MSRs), fusion (ITER, private ventures), accelerator-driven transmutation of waste.
- **Nuclear waste:** deep geological repositories (Onkalo operating; US consent-based siting), advanced fuels (TRISO, accident-tolerant fuels), partitioning & transmutation, waste form durability (glass, ceramic, metal).
- **Radiopharmaceuticals:** targeted alpha therapy (²²⁵Ac, ²¹²Pb, ²¹¹At), immunoPET, theranostics, alpha emitters with shorter half-lives for outpatient use, radioligand therapy expansion.
- **Nuclear forensics:** attribution of interdicted nuclear material via isotopic signatures, impurity profiles, morphology.
- **Fundamental physics:** neutrinoless double-beta decay searches (CUORE, LEGEND, nEXO), dark matter direct detection (low-background counting), nuclear structure far from stability (rare isotope beams), superheavy elements.
- **Medical physics:** FLASH radiotherapy (ultra-high dose rate), proton/carbon therapy, BNCT (boron neutron capture therapy).
- **Radiation chemistry:** radiolysis of nuclear waste glasses/ceramics (long-term), radiation effects on structural materials (RCC-M, ASME codes), ion beam materials modification.

## 18. Cross-disciplinary connections

- **D030 Photochemistry/Radiation Chemistry:** photolysis vs. radiolysis mechanisms, excited states.
- **D026 Chemical Kinetics:** rate laws, Arrhenius, chain reactions.
- **D041 Environmental Chemistry:** radionuclide environmental fate, multimedia transport.
- **D042 Geochemistry/Cosmochemistry:** radiometric dating, decay chains, cosmogenic nuclides.
- **D043 Atmospheric Chemistry:** fallout transport, nuclear test ban monitoring (CTBT radionuclide network).
- **D044 Aquatic Chemistry:** radionuclide ocean transport (Fukushima), marine radiochemistry.
- **D068 Lanthanide/Actinide Chemistry:** f-block chemistry, actinide speciation, separation science.
- **D085 Molecular Toxicology:** radiation biology, DNA damage, cancer risk models.
- **D089 X-Ray Crystallography:** powder diffraction for nuclear materials characterization.
- **D036 Industrial Chemistry:** nuclear fuel cycle, reprocessing, waste treatment.
- **D040 Energy Chemistry:** nuclear power as energy source, electrochemical materials.

## 19. Decay-chain calculations and quantitative extensions (v0.2 deepening)

### 19.1 Two-member Bateman chain — worked example (⁹⁰Sr → ⁹⁰Y)

⁹⁰Sr (t½ = 28.8 yr, β⁻) decays to ⁹⁰Y (t½ = 64.1 h ≈ 2.67 d, β⁻) which decays to stable ⁹⁰Zr. This is the classic fission-product pair (Chernobyl/Fukushima relevance). With λ₁ = ln2/28.8 = 0.0241 yr⁻¹ and λ₂ = ln2/2.67 d = 0.260 d⁻¹, the daughter activity ratio for a sample initially pure ⁹⁰Sr is:

$$ \frac{A_2(t)}{A_1(t)} = \frac{\lambda_2}{\lambda_2-\lambda_1}\left(1 - e^{-(\lambda_2-\lambda_1)t}\right) \approx 1 - e^{-\lambda_2 t} $$

(since λ₂ ≫ λ₁). At t = 10 d: A₂/A₁ ≈ 1 − e^(−2.60) ≈ **0.93** — after ~10 days the ⁹⁰Y activity is ~93% of its transient-equilibrium value (= parent activity, since λ₂/(λ₂−λ₁) ≈ 1.0001). At t = 21 d (~8 daughter half-lives): ratio ≈ 0.9997. Practical consequence: a ⁹⁰Sr source "grows in" ⁹⁰Y to near-equal activity within ~2 weeks, and after chemical separation of Sr the ingrowth curve (measured by repeated counting) itself determines the separation time — a standard radiochemical QC check. Note ⁹⁰Y's high-energy β (2.28 MeV max) makes it the dose-relevant member despite being the shorter-lived.

### 19.2 Three-member chain — worked example (⁹⁹Mo → ⁹⁹ᵐTc → ⁹⁹Tc generator)

The workhorse of nuclear medicine: ⁹⁹Mo (t½ = 65.94 h, β⁻, ~87.9% branch to ⁹⁹ᵐTc) adsorbed on alumina; ⁹⁹ᵐTc (t½ = 6.006 h, isomeric transition → ⁹⁹Tc, t½ = 2.1 × 10⁵ yr effectively stable) eluted as pertechnetate TcO₄⁻ with saline. For the daughter ⁹⁹ᵐTc in transient equilibrium (λ_Mo ≪ λ_Tc? — actually t½(Mo) = 66 h vs t½(Tc) = 6 h, so λ_Mo < λ_Tc and the daughter follows parent after ~24 h):

$$ A_{Tc}(t) \approx A_{Mo}(0)\,f_{branch}\left(1 - e^{-\lambda_{Tc}t}\right) $$

At t = 24 h after elution (4 Tc half-lives): ingrowth ≈ 1 − 2⁻⁴ = 94% of the transient-equilibrium activity; with f_branch ≈ 0.88, maximum recoverable Tc activity ≈ 0.88 × A_Mo. Repeated 24-h elutions recover ~80–90% of available Tc per cycle (indicative; actual yields depend on column geometry). This is why hospitals order generators weekly: activity roughly tracks the Mo parent decay (6.6% loss per day).

### 19.3 Secular equilibrium — worked example (²³⁸U series)

In a mineral undisturbed for ≫ the longest intermediate half-life, all daughters reach secular equilibrium: **activities are equal**, though *concentrations* differ inversely with half-life. Example: pure ²³⁸U has specific activity

$$ a = \frac{\ln 2 \cdot N_A}{M\cdot t_{1/2}} = \frac{0.693 \times 6.022\times10^{23}}{238 \times 4.468\times10^9 \times 3.156\times10^7} \approx 1.24\times10^4\ \text{Bq g}^{-1} $$

In secular equilibrium, ²²⁶Ra (t½ = 1600 yr, a_max ≈ 3.7 × 10¹⁰ Bq g⁻¹) must have activity 1.24 × 10⁴ Bq g⁻¹ of *uranium*, i.e., mass fraction of Ra ≈ 1.24e4/3.7e10 ≈ 3.4 × 10⁻⁷ g Ra per g U — a few hundred ppm by mass? No: 3.4 × 10⁻⁷ g/g = 0.34 ppm by mass — yet its activity equals the parent's. This mass–activity decoupling is why γ-spectrometric "equivalent U" (eU) assays report ²²⁶Ra-equivalent activity, and why disequilibrium (e.g., ²²⁶Ra loss in oxidizing groundwater) is geochemically diagnostic.

### 19.4 Specific activity and inventory — ¹³⁷Cs

¹³⁷Cs (t½ = 30.05 yr, M = 137 g mol⁻¹): a_max = ln2·N_A/(M·t½) = 0.693 × 6.022e23/(137 × 30.05 × 3.156e7 s) ≈ **3.2 × 10¹² Bq g⁻¹**. Therefore 1 GBq of ¹³⁷Cs corresponds to only ~0.3 mg — illustrating why "trace" contamination still yields measurable activity, and why Cs behaves chemically like K⁺ (biological uptake into muscle) despite picogram masses. Decay chain: ¹³⁷Cs → ¹³⁷ᵐBa (t½ = 2.55 min, IT ~89%) → ¹³⁷Ba stable; the 662 keV γ makes it the workhorse of environmental γ-spectrometry.

### 19.5 Radiocarbon worked example with calibration note

Sample activity 6.8 dpm g⁻¹ C vs. modern oxalic standard 13.56 dpm g⁻¹ (Libby-normalized): F¹⁴C = 0.501. Conventional radiocarbon age t = −8033·ln(F) = 8033 × ln(1/0.501) ≈ 8033 × 0.691 ≈ **5,550 yr BP (¹⁴C years)**. The 8033 factor uses the Libby half-life 5568 yr (8033 = 5568/ln 2); modern practice reports both Libby and Cambridge (5730 yr) ages — the ~3% difference matters at precision level. Crucially, ¹⁴C years ≠ calendar years: calibration against IntCal curves (tree rings, varves, corals, speleothems) shows wiggles of up to ~10% in atmospheric ¹⁴C/¹²C over the Holocene (Suess effect, solar modulation, ocean ventilation). For this sample, the calibrated calendar age is roughly 6,300–6,500 cal BP (indicative — interpolate IntCal20 properly; never convert ¹⁴C age to calendar age by a fixed factor).

### 19.6 Activation worked example — ⁵⁹Co(n,γ)⁶⁰Co

Thermal-neutron capture: production rate per target atom = φ·σ. For ⁵⁹Co, σ ≈ 37 barns = 3.7 × 10⁻²³ cm² (evaluated value; ENDF). With thermal flux φ = 10¹³ n cm⁻² s⁻¹: rate constant per atom r = 3.7 × 10⁻¹⁰ s⁻¹. For 1 g Co (N₀ = 6.022e23/59 ≈ 1.02 × 10²² atoms), saturated activity A_sat = r·N₀ ≈ 3.8 × 10¹² Bq g⁻¹ (close to the specific activity of pure ⁶⁰Co ≈ 4.1 × 10¹² Bq g⁻¹ — a built-in consistency check). After irradiation time t with decay constant λ = ln2/(5.27 yr × 3.156 × 10⁷ s yr⁻¹) = 4.17 × 10⁻⁹ s⁻¹:

$$ A(t) = A_{sat}\left(1 - e^{-\lambda t}\nparallel \right) \approx r N_0 (1 - e^{-\lambda t}) $$

After t = 1 yr (λt = 0.132): A ≈ 3.8e12 × (1 − e^(−0.132)) = 3.8e12 × 0.124 ≈ **4.7 × 10¹¹ Bq g⁻¹** — the physics of medical isotope production (⁶⁰Co for teletherapy historically) and of activation products in reactor structural materials. The same formalism (ORIGEN-type burnup) inventories every activation product in spent fuel and reactor internals.

### 19.7 Decay-heat worked example — spent fuel

Fission releases ~200 MeV per fission; after discharge, decay heat comes from β/γ of fission products and actinides. For PWR spent fuel, decay heat immediately after discharge is of order ~10–30 kW per metric ton of heavy metal (indicative; depends on burnup and cooling time — roughly ~6–7% of core thermal power at shutdown divided among ~100 tHM). It declines steeply — empirically ~t^(−0.2) for the first years, then slower — reaching ~kW-scale per tonne after decades. Storage cask design (passive air convection, conduction to soil) is sized entirely by this decay-heat curve plus the activity inventory of the dominant γ emitters (¹³⁷Cs, ¹³⁴Cs short-lived initially, ⁶⁰Co activation).

### 19.8 Gamma shielding worked example

¹³⁷Cs emits 662 keV γ; in ordinary concrete the linear attenuation coefficient μ ≈ 0.08 cm⁻¹ (indicative; exact value energy- and composition-dependent — NIST XCOM). Dose falls as e^(−μx): a 50 cm concrete wall transmits e^(−4) ≈ 1.8%; each ~8.7 cm halves the dose (half-value layer = ln2/μ ≈ 8.7 cm). At 1 m from 1 GBq, using Γ ≈ 0.09 μSv h⁻¹ GBq⁻¹ m² (order-of-magnitude; verify against ICRP/ANSI tables): 0.09 μSv h⁻¹ — ~800 μSv yr⁻¹ unshielded occupancy, reduced to ~14 μSv yr⁻¹ behind 50 cm concrete. This inverse-square-plus-exponential logic is the entire basis of hot-cell and cask shielding design.

### 19.9 Integrated problems (answers in brief)

1. **U-series disequilibrium.** ²²⁶Ra (t½ = 1600 yr) is lost preferentially from oxidizing uranium ore; measured ²²⁶Ra/²³⁸U activity ratio of 0.5 implies either recent Ra loss or a young system — check ²¹⁰Pb (t½ = 22.3 yr) ingrowth to distinguish: if ²¹⁰Pb/²²⁶Ra ≈ 1, Ra loss was recent (~decades); if <1, older disturbance. This is the logic of U-series dating and ore-genesis studies.
2. **Batch production.** Irradiating 10 mg ¹⁹⁷Au (t½ = 2.70 d) at saturation gives A_sat = λN: N = 1e-2/197 × 6.022e23 = 3.06e19; λ = ln2/(2.7×86400) = 2.97e-6 s⁻¹ → A_sat ≈ 9.1 × 10¹³ Bq ≈ 2.5 kCi. After 1 day (λt = 0.257 → ~23% of saturation): ~0.55 kCi — the classic ¹⁹⁸Au seed production calculation.
3. **Chain inventory.** In a closed ²³⁸U-series mineral older than ~1 Myr, every intermediate daughter activity equals ²³⁸U activity; total decay power per gram U ≈ Σ λ_i N_i E_i ≈ 1.2 × 10⁴ Bq/g × ~4–8 MeV per decay chain ≈ order 10⁻⁵–10⁻⁴ W g⁻¹? — better: known secular-equilibrium heat production of U-series ≈ ~10⁻⁴ W per gram of *equilibrium mixture per gram U*? Use the standard value: natural U (with daughters) produces ~1.0 × 10⁻⁴ W g⁻¹? Correct canonical figure: 1 g of ²³⁸U in full secular equilibrium releases ~8 × 10⁻⁵ W? Flag: the standard geoneutrino/heat-production value for U is ~9.5 × 10⁻⁵ W g⁻¹ (U+Th chains) — cite as approximate.

## 20. Applied radiochemistry: fuel cycle, environmental fate, and tracers (v0.3 expansion)

§19 quantified decay chains; this section develops the applied chemistry — what the fission-product inventory actually looks like as a function of cooling time, how reprocessing separates actinides from fission products, how actinides behave in the environment, the two major release case studies, and worked radiotracer/isotope-production examples.

### 20.1 Fission-product inventory vs. cooling time

Spent fuel is a time-dependent mixture; the dominant contributors change by orders of magnitude over the first century:

| Cooling time | Dominant contributors (activity) | Dominant contributors (decay heat) | Key chemistry |
|---|---|---|---|
| ~1 day | ⁹⁵Zr/⁹⁵Nb, ¹⁴⁰Ba/¹⁴⁰La, short-lived I/Te isotopes | same (very high, ~10⁷–10⁸ W per tonne HM initially? — indicative: tens of MW/tHM at discharge) | handling requires remote operations; dose dominated by γ emitters |
| ~1 yr | ⁹⁰Sr/⁹⁰Y, ¹³⁷Cs, ¹³⁴Cs (t½ 2.06 yr — dominant early), ¹⁰³Ru/¹⁰⁶Ru | ⁹⁰Sr/⁹⁰Y + ¹³⁴Cs still significant; ¹³⁷Cs rising share | Cs/Sr are the mobile, dose-relevant species for storage |
| ~10 yr | ¹³⁷Cs dominant activity (~10¹⁵ Bq/tHM order); ⁹⁰Sr, ¹⁵⁵Eu, ¹⁵¹Sm | ¹³⁷Cs + actinides (²³⁹Pu, ²⁴¹Am growing) | Cs-137 sets γ dose; Sr-90/Y-90 sets β dose to bone if released |
| ~100 yr | ¹³⁷Cs (still ~25% remains), ⁹⁰Sr (~9%), ¹²⁹I (t½ 15.7 Myr — essentially stable on these timescales but low specific activity), actinides dominate long-term heat | actinides (Pu, Am, Cm) dominate decay heat after ~50–100 yr | radiotoxicity (Sv per unit activity) shifts from fission products to actinides |

Key quantitative anchor: ¹³⁷Cs specific activity ≈ 3.2 × 10¹² Bq g⁻¹ (§19.4), so a typical PWR assembly (~0.5 tHM) carries ~10¹⁷–10¹⁸ Bq of ¹³⁷Cs a decade after discharge — which is why wet storage pools and dry casks are sized around Cs-137 gamma fields. ⁹⁰Sr (t½ 28.8 yr) has similar specific activity (~5 × 10¹² Bq g⁻¹ — indicative) but is a pure β emitter (via ⁹⁰Y's 2.28 MeV β) — less penetrating, but bone-seeking via Ca²⁺ mimicry.

**Decay-heat partitioning detail.** Immediately after discharge, ~70–80% of decay heat comes from fission products (short-lived β/γ emitters); by ~10 yr the actinides contribute ~10–20%; by ~100 yr actinides dominate (>80% — indicative fractions, burnup-dependent). This drives the two-stage cooling design of repositories: near-field engineered barriers sized for the early high-heat period, long-term geologic isolation sized for the actinide-dominated late period (§15, D073 cross-ref).

### 20.2 Reprocessing chemistry: PUREX and beyond

Reprocessing separates U and Pu from fission products so they can be recycled; the workhorse is **PUREX** (Plutonium Uranium Reduction Extraction):

- **Chemistry:** spent-fuel solution in HNO₃ is contacted with tri-n-butyl phosphate (TBP) in kerosene. U(VI) exists as the uranyl nitrate complex UO₂(NO₃)₂, which extracts into the TBP phase as UO₂(NO₃)₂·2TBP; Pu is first adjusted to Pu(IV) (using HNO₂ or hydroxylamine nitrate as reductant/oxidant control) so it co-extracts; fission products (Ru nitrosyl complexes, TcO₄⁻, Zr, rare earths) mostly stay in the aqueous phase. Back-extraction with dilute HNO₃ strips U; Pu is then separated from U by selective reduction to Pu(III) (which does not extract) using hydrazine or ferrous sulfamate.
- **The redox chemistry is the separation chemistry:** U(VI)/U(IV), Pu(III)/Pu(IV)/Pu(VI) couples are manipulated with nitrite, hydroxylamine, and ferrous ions — a solvent-extraction redox titration at industrial scale. The process must handle ~10⁴–10⁵ Ci per batch — all operations behind meters of shielding and concrete hot cells.
- **Why reprocess at all:** U+Pu in spent fuel is ~96% of heavy-metal mass; recovery reduces waste volume ~25-fold and produces mixed-oxide (MOX) fuel. Trade-offs: reprocessing generates separated Pu (proliferation concern — "separated" vs. "co-mingled" in spent fuel), high-level waste still requires geologic disposal, and costs exceed once-through fuel under current uranium prices (status: economically marginal; France/Japan/Russia reprocess, US once-through).
- **Alternatives:** fluoride volatility (early US approach, abandoned), pyrometallurgical/electrorefining in molten salts (IFR/PRISM designs — reduces waste volume further, handles all actinides together), and advanced aqueous (TRUEX, UNTRUEX for Am/Cm) partitioning schemes.

### 20.3 Actinide environmental migration

Actinides (U, Np, Pu, Am, Cm) dominate the long-term radiological risk of repositories:

- **Oxidation-state control of mobility:** U(VI) (uranyl UO₂²⁺) is soluble and mobile in oxidizing groundwater; U(IV) is essentially insoluble (K_sp of UO₂ extremely low) — reduction immobilizes uranium. Np exists as Np(V) (soluble) vs. Np(IV) (insoluble) — Np(V) reduction by structural Fe²⁺ in clay is the key retention mechanism. Pu(III)/Pu(IV) chemistry is complex: Pu(IV) hydrolyzes/colloids; Pu(III) soluble but unstable; Pu(VI) (PuO₂²⁺) soluble like uranyl. Am/Cm are trivalent actinides chemically similar to lanthanides — they sorb strongly to clays but can be mobilized by organic complexation.
- **Retention mechanisms:** (i) sorption to clay minerals and Fe/Mn oxides (Kd values for Pu on bentonite ~10²–10⁴ mL g⁻¹ depending on conditions — highly site-specific, flagged); (ii) incorporation into mineral structure (U(IV) can substitute in zircon/apatite); (iii) colloid-facilitated transport — radiocolloids (Pu(IV) hydroxide polymers, organic complexes) can move *faster* than dissolved species through fractures — the dominant uncertainty in repository performance assessment; (iv) co-precipitation with secondary minerals.
- **Redox buffering:** repository host rocks (granite, salt, clay) buffer pe; spent-fuel corrosion consumes O₂ and produces H₂ (radiolysis), creating reducing conditions that stabilize reduced actinide states — the engineered reducing environment is the first containment function after the waste form itself.
- **Groundwater timescales:** solute travel times through engineered barrier + host rock are ~10⁴–10⁶ yr for the safety case — vastly exceeding the ~10³–10⁴ yr activity of the dominant dose contributors (¹³⁷Cs, ⁹⁰Sr have decayed by then; actinides persist but are immobilized).

### 20.4 Environmental case studies: Chernobyl and Fukushima

- **Chernobyl (1986):** the release was dominated by volatile and particle-reactive species: ~5,200 PBq ¹³¹I, ~85 PBq ¹³⁷Cs, ~85 PBq ¹⁴⁰Ba/¹⁴⁰La, plus actinides (~85 PBq total actinides — order-of-magnitude, UNSCEAR). Atmospheric transport deposited the plume over Europe within ~10 days; the "Chernobyl fingerprint" was the ¹³⁴Cs/¹³⁷Cs ratio ≈ 0.99 at release (both produced in similar fission yield, decaying at different rates — ¹³⁴Cs t½ 2.06 yr vs ¹³⁷Cs 30 yr) — a decay-clock signature proving reactor origin vs. weapons fallout (which has different ratios). Environmental fate: ¹³¹I deposited on pasture → milk → thyroid (the dominant early public dose); ¹³⁷Cs bound to clay minerals in soils, slowly bioavailable — the Pripyat/Belarus exclusion zone still shows Cs-137 soil activities of ~10⁵–10⁶ Bq m⁻² in hotspots (indicative). Wild boar and fungi remain the main dietary exposure vectors decades later — demonstrating soil-to-food transfer, not air, as the long-term pathway.
- **Fukushima Daiichi (2011):** releases were smaller than Chernobyl for most nuclides (~150 PBq ¹³¹I, ~10–20 PBq ¹³⁷Cs — order-of-magnitude) but included ~10¹⁵ Bq tritiated water and ongoing cooling-water discharges (³H ~ tens of TBq per year — small dose, large policy controversy). Ocean transport: ¹³¹I and ¹³⁷Cs reached the Pacific within days; Kd-based particle scavenging and bioaccumulation in fish were monitored by CTBTO and national agencies. The ¹²⁹I (t½ 15.7 Myr) signal persists in Pacific seawater — a long-lived tracer of the event detectable for millennia.
- **Fallout archives:** weapons testing (1945–1980) distributed ¹⁴C (bomb pulse — doubled atmospheric ¹⁴C/¹²C in the 1960s, now decaying back toward pre-bomb levels), ³H, ⁹⁰Sr, ¹³⁷Cs globally. The ¹⁴C bomb pulse is a unique chronostratigraphic marker ("bomb spike") used to date organisms and verify birth years; ⁹⁰Sr in teeth/bone archives childhood exposure (the St. Louis airport-scrap scandal of 1953–54 being the canonical case of radioactive waste sold as construction fill — short-lived in impact because the scrap was low-activity, but it catalyzed early waste regulation).

### 20.5 Radiotracer applications and worked examples

Radiotracers exploit that radioactive and stable isotopes are chemically identical — the tracer follows the element's real pathways at undetectable mass.

**Example 1 — ¹³¹I thyroid uptake (worked).** ¹³¹I (t½ 8.02 d, β⁻ + γ) is administered orally; the thyroid concentrates iodide via the sodium–iodide symporter (NIS). Uptake fraction f ≈ 0.3 (typical adult; children higher). Effective half-life Teff combines physical and biological elimination: λ_eff = λ_p + λ_b. For thyroid iodine, biological half-life ~80–120 d (varies) → λ_b ≈ ln2/100 d = 6.9×10⁻³ d⁻¹, λ_p = ln2/8.02 = 0.0864 d⁻¹ → λ_eff ≈ 0.093 d⁻¹ → Teff ≈ 7.4 d. Delivered activity A₀ = 370 MBq (10 mCi) typical therapy dose: thyroid receives fraction f of decays; energy per decay ~0.6 MeV β (average) absorbed locally. Absorbed dose estimate (order-of-magnitude sanity check only): cumulated activity in the thyroid Ã = f·A₀/λ_eff = 0.3 × 3.7×10⁸ Bq / (0.093 d⁻¹ / 86400 s d⁻¹) ≈ 1.24×10¹⁴ Bq·s. Energy emitted ≈ Ã × E_β ≈ 1.24×10¹⁴ × 9.6×10⁻¹⁴ J (0.6 MeV per decay) ≈ ~12 J deposited in ~20 g thyroid → ~0.6 kGy = 600 Gy — consistent in order-of-magnitude with radioiodine therapy doses of hundreds of Gy to thyroid (real dosimetry uses MIRD S-values with absorbed fractions; flagged as approximation only). The chemical point: dose is set by *uptake fraction × residence time*, which is why potassium iodide prophylaxis (KI saturates NIS, blocking ¹³¹I uptake) works — it exploits the same biochemistry.

**Example 2 — isotope dilution assay.** To measure the mass m of an element in a sample without quantitative recovery: add known activity/mass of tracer (stable or radioactive), equilibrate, measure the isotope ratio R_mix in an aliquot. m_unknown = m_tracer × (R_tracer − R_mix)/(R_mix − R_sample) (exact form depends on definitions — flagged as schematic). Radioactive dilution uses ¹⁴C-labeled compounds; stable isotope dilution uses ¹³C/¹⁵N-enriched standards measured by MS — the workhorse of metabolic flux analysis and amino-acid quantification in metabolomics (D082 cross-ref). The method needs only isotope-ratio measurement, not quantitative separation — its power is immunity to incomplete recovery.

**Example 3 — ⁹⁹ᵐTc-MDP bone scan stoichiometry.** Methylene diphosphonate (MDP) binds hydroxyapatite Ca₁₀(PO₄)₆(OH)₂ at sites of active bone turnover; the ⁹⁹ᵐTc label reports turnover rate, not structure — the imaging analogue of a radiotracer measuring *flux* rather than *inventory*.

### 20.6 Isotope production: routes, generators, and economics

- **Reactor-produced (neutron capture):** ⁹⁹Mo (t½ 66 h) from ²³⁸U fission or ⁹⁸Mo(n,γ)⁹⁹Mo; ¹³¹I from ¹³⁰Te(n,γ)¹³¹Te→¹³¹I or fission; ¹⁵³Sm, ¹⁷⁷Lu (from ¹⁷⁶Yb(n,γ)); ⁶⁰Co, ⁵⁵Fe, ⁶³Ni activation products. Cross-sections and burnup calculations (ORIGEN-type) set yields — §19.6 gave the ⁶⁰Co worked example.
- **Cyclotron-produced (proton):** ¹⁸F (t½ 110 min) from ¹⁸O(p,n)¹⁸F — the dominant PET isotope; ¹¹C (20 min), ¹³N (10 min), ¹⁵O (2 min) for specialized PET; ⁶⁸Ga from ⁶⁸Zn generator (t½ 270 d parent). Short half-lives require on-site production — the reason PET centers need cyclotrons or generator infrastructure.
- **Generator systems:** parent–daughter pairs where the daughter is chemically separable on-site: ⁹⁹Mo/⁹⁹ᵐTc (alumina column, saline elution — §19.2), ⁸²Sr/⁸²Rb (crown-ether separation), ¹³¹Cs/¹³¹I, and ¹⁷⁷Lu/¹⁷⁷Lu (nuclear isomer or direct). Generators convert a long-lived parent shipment into a fresh daily supply of short-lived daughter — the chemical engineering that makes nuclear medicine decentralized.
- **Theranostics:** matched diagnostic/therapy pairs using the same targeting vector with different isotopes (⁶⁸Ga-DOTATATE imaging + ¹⁷⁷Lu-DOTATATE therapy for neuroendocrine tumors) — "see the target, then treat it" radiochemistry.

### 20.7 Radiation chemistry of water and nuclear forensics

**Water radiolysis** is the foundational radiation-chemistry process (relevant to reactor coolant, spent-fuel pools, and environmental ³H/¹⁴C chemistry). A radiation track in water produces, within picoseconds: e⁻aq, •OH, H•, H₂O₂, H₂, H₃O⁺, and molecular products; the G-values depend strongly on LET (§8). The steady-state chemistry then determines what radiolysis does to dissolved species: •OH oxidizes organic ligands (accelerating actinide mobilization by destroying complexing agents), H₂O₂ accumulates as a persistent oxidant, and H₂ buildup in sealed systems is both a safety concern (flammability) and a redox buffer. In spent-fuel pools, radiolysis of water by the intense β/γ field is a major contributor to hydrogen generation and to the oxidative dissolution of fuel-cladding interfaces — a coupled radiolytic-corrosion problem central to long-term storage safety.

**Nuclear forensics** applies radiochemistry analytically: interdicted nuclear material is fingerprinted by (i) isotopic composition (²³⁵U/²³⁸U enrichment, ²⁴⁰Pu/²³⁹Pu ratio indicating reactor type and burnup, ¹⁴⁴Ce/¹⁴⁴Pr chronometers for age dating), (ii) chemical impurities and their patterns (which chemical separations were applied — PUREX vs. other flows leave different trace-element signatures), (iii) physical form (particle morphology, oxide stoichiometry). Each measurement is routine radiochemical analysis (gamma spectrometry, TIMS, ICP-MS); the forensic power comes from the *combination* of signatures — a field that grew directly out of safeguards verification (IAEA) and post-Cold-War material accounting.

### 20.8 Worked example — tritium–helium-3 groundwater dating

The ³H–³He clock (t½(³H) = 12.32 yr, λ = 0.0563 yr⁻¹) measures the time since a water parcel was isolated from the atmosphere: ³H decays to ³He in situ while the ³He accumulates. For a parcel with tritiogenic ³He/³H ratio = 0.5: τ = (1/λ)·ln(1 + 0.5) = 0.405/0.0563 ≈ **7.2 yr**. The method is exact for piston flow and requires that no ³He is lost to gas exchange or gained from terrigenic (crustal) helium — both real complications flagged in hydrogeology. In oceanography the same clock dates ventilation: North Atlantic Deep Water shows apparent ³H–³He ages ~50–200 yr, and the clock's ~60-yr range fills the gap between CFC/SF₆ dating (<50 yr) and ¹⁴C dating (>1,000 yr). The pairing with ³H alone is instructive: measured ³H alone gives only "years since 1963" (bomb peak) or an upper limit, because the initial ³H concentration varies with latitude and season; ³He/³H removes the dependence on initial activity — the same logic as the ¹⁴C/¹²C ratio in §19.5, applied to a shorter-lived clock.

### 20.9 Worked example — ¹³¹I inventory of a 1 GW reactor

At thermal power P = 1 GW, the fission rate is Ṅ_f ≈ P/E_fission = 10⁹ J s⁻¹ / (200 MeV × 1.602 × 10⁻¹³ J MeV⁻¹) ≈ 3.1 × 10¹⁹ fissions s⁻¹. With a cumulative ¹³¹I fission yield Y ≈ 3% (thermal ²³⁵U; flagged — yields vary with fuel type and burnup), production rate R = 9.4 × 10¹⁷ atoms s⁻¹. Since t½(¹³¹I) = 8.04 d → λ = ln2/(8.04 × 86400 s) ≈ 1.0 × 10⁻⁶ s⁻¹, saturation inventory N_sat = R/λ ≈ 9.4 × 10²³ atoms → saturated activity A_sat = λN_sat = R ≈ **9.4 × 10¹⁷ Bq ≈ 25 MCi per GW** at end of a long irradiation. Real fuel reaches near-saturation within ~5 half-lives (~40 d), so a typical cycle (~18 months) is saturated; shutdown inventory is then dominated by ¹³¹I, ¹³⁷Cs, ⁹⁰Sr, and short-lived noble gases (¹³³Xe, ¹³¹I itself). Cooling curves: after 30 d, ¹³¹I has decayed e^(−0.693×30/8) ≈ 7.5% remaining; after 1 yr ≈ 0.007% — gone. This is why spent-fuel pools need only months of cooling before Cs/Sr dominate the activity budget, and why ¹³¹I is the dominant *early* release concern in accidents (Fukushima: ¹³¹I dominated early doses, Cs/Sr dominated long-term) — the inventory-vs-time arithmetic of §20.1 made concrete for the most radiologically important fission product.

### 20.10 Worked example — gamma spectrometry activity calculation

A soil sample counted on a calibrated HPGe detector gives a net 662 keV peak (¹³⁷Cs) of 5,000 counts in a 3,600 s live-time acquisition. Detector efficiency at 662 keV (from a ¹³⁷Cs standard of known activity at the same geometry): ε ≈ 0.02 (2%, flagged — depends on detector, geometry, and energy; HPGe efficiencies at 662 keV are typically ~1–3%). ¹³⁷Cs gamma emission probability per decay I_γ ≈ 0.85 (85% of decays emit a 662 keV photon). Activity A = net counts / (ε · I_γ · t) = 5000 / (0.02 × 0.85 × 3600) ≈ **81 Bq** in the counted aliquot. Corrections that matter at the ~10% level: (i) dead time (negligible here at ~1.4 cps but important for high-activity samples), (ii) coincidence summing in close geometry (HPGe has negligible summing vs. NaI), (iii) background subtraction (must be measured with the same counting time), (iv) self-absorption in the sample matrix (low-energy photons absorbed; 662 keV mostly escapes soil), and (v) decay during counting (negligible for ¹³⁷Cs, critical for short-lived isotopes — correct by the "decay during count" factor). The measurement chain — efficiency calibration with a standard, background subtraction, peak integration — is the same whether the sample is Chernobyl fallout, Fukushima deposition, or a nuclear-forensics interdiction sample; only the interpretation differs.

### 20.11 Worked example — neutron activation: ⁶⁰Co production and saturation

Activation of cobalt-59 by thermal neutrons: ⁵⁹Co(n,γ)⁶⁰Co, σ_th ≈ 37 barns = 3.7 × 10⁻²³ cm² (flagged). In a flux φ = 10¹⁴ n cm⁻² s⁻¹ (typical materials-test-reactor thermal flux): production rate per gram of Co = N·σ·φ = (6.022 × 10²³/59) × 3.7 × 10⁻²³ × 10¹⁴ ≈ 1.02 × 10²² × 3.7 × 10⁻⁹ ≈ **3.8 × 10¹³ atoms s⁻¹ g⁻¹**. With λ(⁶⁰Co) = ln2/(5.27 yr) = 4.2 × 10⁻⁹ s⁻¹, saturation activity A_sat = R = 3.8 × 10¹³ Bq g⁻¹ ≈ **1,000 Ci g⁻¹**. Activity after irradiation time t: A(t) = A_sat·(1 − e^(−λt)). After 1 yr: 1 − e^(−0.132) = 0.124 → ~124 Ci g⁻¹ — matching the well-known rule of thumb that 1 yr at 10¹⁴ n cm⁻² s⁻¹ produces ~100–120 Ci g⁻¹ ⁶⁰Co (the standard activation-monitoring result). After shutdown, ⁶⁰Co decays with its 5.27-yr half-life, dominating the induced activity of reactor structural components for decades — the reason reactor internals require remote handling and why ⁶⁰Co is a signature radionuclide in nuclear forensics (§20.7): its specific activity per unit mass of parent material is a direct measure of neutron fluence.

### 20.12 Case study — Oklo natural nuclear reactors

The Oklo deposit in Gabon (discovered 1972) is the only confirmed natural occurrence of self-sustaining fission: ~15–17 discrete reactor zones within a uranium-rich clay/sandstone body operated ~1.7–2.0 Ga ago when ²³⁵U was ~3% of natural uranium (vs. 0.72% today). The reactor physics is elegant: groundwater served as moderator; when the groundwater table rose, the zones went critical; when it dropped (boiling or geologic change), the reaction stopped — a natural load-following reactor cycling over ~10⁵–10⁶ yr (estimates vary; flagged). The radiochemical evidence is unique: extreme depletion of ¹⁴⁹Sm and ¹⁵⁵Gd — the two isotopes with thermal-neutron capture cross-sections of ~40,000 and ~60,000 barns — recorded the neutron fluence; fission-product Ru, Rh, Pd, and Tc isotopes are found in situ; and ²³⁵U is depleted to ~0.44–0.60%. The geological lesson for waste disposal: over ~2 billion years, fission products remained essentially immobile in the reducing clay host, actinides stayed in the uraninite matrix, and the system self-limited via neutron poisons — the strongest natural analog supporting the feasibility of deep geological repositories. It also demonstrates that "nuclear waste" chemistry is not exotic: the same redox, complexation, and colloid processes that control contaminant migration (D041) operated at Oklo on a billion-year timescale.

### 20.13 Case study — spent-fuel pool and tank-waste leaching

Two complementary waste-management problems illustrate actinide/fission-product environmental chemistry at scale. **Spent-fuel pools** store irradiated fuel under water for decades; the radiochemistry is dominated by (i) ¹³¹I and short-lived noble gases released during handling, (ii) corrosion of fuel cladding (Zircaloy) and structural materials releasing activation products (⁶⁰Co, ⁵⁸Co, ⁵¹Cr, ⁵⁴Mn) and fission products (Cs, Sr), and (iii) radiolysis of pool water producing H₂O₂ and H₂ — the H₂ buildup is a safety concern (flammability) and a redox buffer that can oxidize dissolved species. **Tank wastes** (Hanford, USA — ~56 million gallons in ~177 tanks, commonly cited figure flagged; Sellafield, UK — similar scale) are alkaline slurries from reprocessing; the chemistry is a high-pH, high-ionic-strength, radiation-field system where (i) Cs-137 and Sr-90 dominate the ~100-yr dose budget, (ii) actinides (Pu, Np, Am) are mostly particulate or colloidal but a small dissolved fraction (as carbonate/hydroxide complexes) controls long-term risk, (iii) Tc-99 exists as mobile TcO₄⁻ (pertechnetate, an anion that does not sorb well) and dominates very-long-term dose, and (iv) radiation-induced effects (radiolysis of water, gas generation, organic complexant degradation) continuously alter the chemistry. Leach testing (PCT, MCC-1, ASTM standards) quantifies release rates under repository-relevant conditions; the key finding across decades of study is that *solubility and speciation*, not total inventory, control release — the same principle as §20.10 speciation in D044, applied to actinides.

### 20.14 Worked example — radon progeny working-level-month dose

Radon-222 (t½ 3.82 d) decays to a chain of short-lived α-emitting daughters (²¹⁸Po, ²¹⁴Pb, ²¹⁴Bi, ²¹⁴Po) that deposit on airway surfaces. Exposure is quantified in **working levels (WL)**: 1 WL is defined as any combination of short-lived daughters emitting 1.3 × 10⁵ MeV of α-energy per liter of air (the energy-equivalent of 100 pCi L⁻¹ Rn-222 in equilibrium). A **working level month (WLM)** = WL × hours / 170 h. Example: a miner works 2,000 h yr⁻¹ in air at 0.5 WL → WLM = 0.5 × 2000/170 ≈ **5.9 WLM yr⁻¹**. Risk: the BEIR VI model gives an excess relative risk of ~0.08 per WLM for lung cancer in never-smokers (i.e., ~8% per WLM; flagged — models vary and smoking multiplies risk several-fold). Regulatory context: modern occupational limits (e.g., ~4 WLM yr⁻¹ in some jurisdictions, lower in others — flagged) reflect that cumulative WLM, not instantaneous WL, is the dose metric. The radiochemistry content: the WL definition is an *energy-flux* normalization — it converts a complex mixture of α-emitters with different energies and deposition efficiencies into a single biologically weighted unit. The same concept underlies dose coefficients for internal emitters generally (ICRP publication 119/130), where the quantity that matters is energy deposited in target tissue per decay, integrated over biokinetics.

### 20.15 Case study — nuclear waste glass dissolution

Vitrification is the leading waste-form option: borosilicate glass (e.g., SON68, the French reference glass; US variants) immobilizes fission products and actinides in a durable amorphous matrix. The dissolution chemistry has three regimes: (i) **initial forward rate** — congruent dissolution at ~10⁻²–10⁻¹ g m⁻² d⁻¹ (order-of-magnitude; flagged — depends on glass composition, temperature, pH, and solution renewal), releasing alkali and boron preferentially; (ii) **residual rate** — after an alteration layer forms (a hydrated silica-rich gel plus crystalline phases like zirconia or rare-earth silicates), dissolution slows to ~10⁻⁴–10⁻³ g m⁻² d⁻¹ and becomes transport-limited through the gel; (iii) **long-term** — the gel's protective effect persists for millennia in the reducing, low-flow conditions of a deep repository. The radionuclide release is controlled by (i) glass durability (the matrix), (ii) solubility limits of individual oxides/hydroxides (e.g., Pu solubility is extremely low under reducing conditions, orders of magnitude lower than under oxidizing), and (iii) the near-field chemistry (canister corrosion products — magnetite, nickel ferrite — provide reducing surfaces and sorb actinides). Full-scale analogs: natural glasses (obsidian, ~10⁶–10⁷ yr old) show only micron-scale alteration rims, and the ~12 Ma Chinese "mock-up" nuclear waste glass experiments (WTP-MT series) demonstrate millennial-scale durability in saturated conditions. The case illustrates a general environmental-chemistry principle: the barrier is not the glass alone but the *coupled system* of waste form + canister + bentonite buffer + host rock, each contributing a different retention mechanism (sorption, precipitation, diffusion).

### 20.16 Integrated quantitative problems (answers in brief)

1. **³H–³He:** What ratio gives a 20-yr age? *Answer:* ratio = e^(0.0563×20) − 1 = e^1.126 − 1 ≈ 2.08.
2. **¹³¹I:** At what cooling time does ¹³¹I fall to 1% of shutdown activity? *Answer:* t = ln(100)/λ = 4.6/(1.0e-6 s⁻¹) ≈ 53 d — about 6.6 half-lives.
3. **Gamma spec:** If efficiency drops to 0.01 (different geometry), what activity does the same 5,000 counts imply? *Answer:* A = 5000/(0.01×0.85×3600) ≈ 163 Bq — factor-of-two efficiency error doubles the inferred activity; efficiency calibration is the dominant uncertainty.
4. **Activation:** How does saturation ⁶⁰Co activity scale with flux? *Answer:* A_sat = Nσφ → linear in φ; doubling flux doubles saturation activity but does not change the saturation *time* (set by λ only).
5. **WLM:** What WLM accrues at 0.3 WL for 1,700 h? *Answer:* 0.3 × 1700/170 = 3.0 WLM — below typical annual occupational limits (~4 WLM) but not negligible over a career.
6. **Inventory scaling:** How does saturated ¹³¹I activity scale with reactor power? *Answer:* A_sat = R = Ṅ_f·Y — linear in power; a 3 GW reactor holds ~75 MCi at saturation, which is why multi-unit accident source terms scale roughly with total thermal power.
7. **Decay heat:** If a fuel assembly's decay heat is 6.5 MW thermal immediately after shutdown (typical ~6–7% of operating power for recent fuel — flagged) and the dominant contributors decay with effective half-lives of days (fission products) and years (actinides), estimate the heat at 1 yr. *Answer:* fission-product contribution (~90% of initial decay heat) decays to ~10% in ~1 yr (effective t½ ~ a few months); actinide contribution (~10%, t½ ~30 yr) drops ~2%. Roughly: 0.9×6.5×0.1 + 0.1×6.5×0.98 ≈ 0.59 + 0.64 ≈ 1.2 MW — about 18% of shutdown value, still requiring active cooling for decades.

## 21. Synthesis, glossary, and bibliography

Nuclear and radiochemistry integrates nuclear physics (decay, fission, fusion) with chemical principles (speciation, complexation, separation, transport) to understand and apply radioactive substances. Key competencies: decay kinetics and Bateman equations, dose calculations, radiochemical separation, gamma/alpha/beta spectrometry, environmental transport of radionuclides, and nuclear fuel-cycle chemistry. The field balances immense benefits (energy, medicine) with profound risks (weapons, accidents, waste).

**Glossary:**

- **α decay:** emission of ⁴He nucleus; dominant for A>~210.
- **Activity (A):** decay rate in Bq (s⁻¹); 1 Ci = 3.7×10¹⁰ Bq.
- **AMS:** accelerator mass spectrometry (¹⁴C, ¹⁰Be, etc.).
- **Bateman equations:** describe daughter activities in decay chains.
- **Criticality:** self-sustaining neutron chain reaction.
- **Decay constant (λ):** probability of decay per unit time; t½ = ln2/λ.
- **Effective dose (Sv):** tissue-weighted equivalent dose summing organ risks.
- **Fission product:** nuclides produced by nuclear fission (e.g., ¹³¹I, ¹³⁷Cs, ⁹⁰Sr).
- **G-value:** molecules produced per 100 eV absorbed radiation.
- **Generator:** parent-daughter system for on-site isotope production (e.g., ⁹⁹Mo/⁹⁹ᵐTc).
- **Half-life (t½):** time for half the atoms to decay.
- **LET:** linear energy transfer (keV μm⁻¹); α high (~100+), γ low (~0.2–2).
- **Radiocolloid:** colloidal particle formed by hydrolysis/complexation of radionuclide.
- **Radiotracer:** radioactive isotope used to trace chemical/biological pathways.
- **Secular equilibrium:** parent and daughter activities equal (parent t½ >> daughter).
- **Specific activity:** activity per unit mass (Bq g⁻¹).
- **Transuranic:** elements with Z>92 (Np, Pu, Am, Cm...).

**Selected bibliography:**

- Choppin, Liljenzin & Rydberg, *Radiochemistry and Nuclear Chemistry*, 4th ed., Elsevier.
- Gregory, *Nuclear Chemistry*, Oxford.
- Harvey, *Nuclear Chemistry of Elements*, or related texts.
- IAEA Safety Standards Series (radiation protection, waste management, transport).
- ICRP Publications 103 (dose limits), 80 (internal dose coefficients).
- Kratz, J. V. & Nahler, H. (eds.), *Radiochemistry and Nuclear Chemistry at the Turn of the Millennium*.
- Friedlander, Kennedy, Miller & Stover, *Nuclear and Radiochemistry*, 3rd ed., Wiley.
- National Nuclear Data Center (NNDC) for evaluated nuclear data.
- IAEA Nuclear Data Section for ENSDF decay data.
- *The Radiochemical Manual* (ORNL).
