---
title: "D001 — General Chemistry and Fundamental Principles"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D001_general_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D001 — General Chemistry and Fundamental Principles

- Domain ID: D001
- Department: I — Foundations and General Chemistry
- Version: 0.2
- Created: 2026-11-24
- Authoring agent: A
- Status: draft
- Cross-references: D002, D003, D004, D005, D006, D016

## 1. Definition and Scope

General chemistry is the introductory, unifying discipline of chemical science. It treats matter, its composition and structure, the changes it undergoes, and the energy exchanges accompanying those changes, using a common quantitative language of atoms, moles, equations, and thermodynamic state functions. Its scope spans: the atomic and molecular picture of matter; stoichiometry and the mole concept; chemical bonding at the introductory level; states of matter and phase behavior; gas laws; solutions; acid–base and redox chemistry; chemical kinetics at a phenomenological level; and the periodic organization of the elements. General chemistry is deliberately the "horizontal" layer of the corpus: it assumes no prior specialization and provides the vocabulary, units, and working models that all other departments presuppose. It overlaps D002–D005 (physical, theoretical, thermodynamic, and equilibrium chemistry) and touches every later department.

## 2. Historical Development

The discipline's ancestry is ancient: metallurgy, dyeing, brewing, and glassmaking encoded empirical chemical knowledge for millennia without a theoretical frame. The modern foundations are 18th–19th century:

- **Lavoisier (1770s–1780s):** quantitative combustion experiments established conservation of mass, named oxygen/hydrogen, and founded stoichiometry ("rien ne se perd, rien ne se crée").
- **Dalton (1803–1808):** atomic theory — elements as indivisible atoms of characteristic mass, compounds as fixed combinations; law of multiple proportions; first relative atomic weights.
- **Avogadro (1811):** equal volumes of gases at equal T and p contain equal numbers of molecules; hypothesis of diatomic elemental gases.
- **Gay-Lussac (1808):** law of combining volumes; Berzelius's dualistic and later electrochemical theories; Cannizzaro's 1858 revival of Avogadro's hypothesis enabled consistent atomic weights.
- **Mendeleev (1869):** periodic table from atomic weights and valence periodicity — predicted missing elements (eka-aluminum → gallium, 1875).
- **van 't Hoff and Arrhenius (1880s):** osmotic pressure/thermodynamics of solutions; ionization theory of electrolytes.
- **Lewis (1916, 1923):** electron-pair (covalent) bonding; Lewis acid–base definition.
- **Pauling (1930s–1960s):** electronegativity scale, resonance, hybridization — the conceptual toolkit of introductory bonding.

The 20th century layered quantum mechanics (see D006–D009) beneath the classical models; general chemistry retains classical approximations where they remain predictive and transparent.

## 3. Mathematical Foundations

General chemistry is inseparable from elementary quantitative tools:

- **Dimensional analysis:** all quantities carry units; conversion factors must be dimensionally consistent. SI base units relevant here: kilogram (kg), metre (m), second (s), kelvin (K), mole (mol), ampere (A), candela (cd), with derived units joule J = kg·m²·s⁻², pascal Pa = J·m⁻³ = N·m⁻².
- **SI constants (exact since the 2019 SI redefinition):**
  - Avogadro constant N_A = 6.02214076 × 10²³ mol⁻¹ (exact)
  - Boltzmann constant k_B = 1.380649 × 10⁻²³ J·K⁻¹ (exact)
  - Planck constant h = 6.62607015 × 10⁻³⁴ J·s (exact)
  - elementary charge e = 1.602176634 × 10⁻¹⁹ C (exact)
  - molar gas constant R = N_A·k_B = 8.314462618… J·mol⁻¹·K⁻¹ (exact)
  - Faraday constant F = N_A·e = 96 485.33212… C·mol⁻¹
  These values are SI-defining and carry no uncertainty.
- **Significant figures and uncertainty:** propagation of uncertainty (first-order): for z = x·y, (Δz/z)² ≈ (Δx/x)² + (Δy/y)²; for sums, absolute errors add: Δz ≈ Δx + Δy. Report results to justified precision only.
  *Example:* a 25.00 ± 0.05 mL pipette delivers 25.00 ± 0.05 mL of 0.1000 ± 0.0002 M solution. Moles n = cV = 2.500 × 10⁻³ mol with relative uncertainty √[(0.0002/0.1000)² + (0.05/25.00)²] = √(4×10⁻⁶ + 4×10⁻⁶) = 2.8×10⁻³, so n = 2.500(7)×10⁻³ mol — the uncertainty is dominated by volumetric glassware, a recurring theme in quantitative work (D021/D025).
- **Algebra and calculus:** rates as derivatives (d[A]/dt), equilibrium constants as products/quotients, logarithmic scales for pH and pK.
- **Statistics:** the mole bridges microscopic counting to macroscopic mass; probability underlies gas behavior and radioactive decay. A mole of any substance contains N_A entities; a mole of photons is called an einstein (obsolete but still encountered in older photochemistry literature).
- **Logarithmic thinking:** chemistry is full of decadal scales — pH, pK_a, pK_w, pOH, pE, and absorbance A = −log₁₀(I/I₀) — because equilibrium constants span hundreds of orders of magnitude. Fluency in log↔linear conversion is assumed throughout the corpus.

## 4. Physical Foundations

- **Matter and phases:** solid, liquid, gas, plasma; phase diagrams (p–T), triple and critical points. Phase rule f = c − p + 2 (for non-reactive systems at fixed external field) underlies later phase-chemistry work.
- **Energy:** first law ΔU = q + w (chemistry sign convention: w = work done ON the system); enthalpy H = U + pV introduced for constant-pressure processes; exothermic (ΔH < 0) vs endothermic.
- **Kinetic theory of gases:** pressure arises from molecular momentum transfer; ideal-gas model neglects molecular volume and intermolecular forces.
- **Electromagnetism and light:** electronic transitions, spectra, and photochemistry rest on E = hν; bond energies relate to bond dissociation enthalpies.
- **Atomic physics:** Bohr/Rutherford/Sommerfeld models historically; modern quantum description deferred to D006–D009.
- **Solution phenomena:** colligative properties (Raoult, Henry, van't Hoff factor) arise from entropy of mixing.

## 5. Atomic and Molecular Foundations

- **Atomic structure (elementary):** nucleus of protons (charge +e) and neutrons; electrons in quantized orbitals described by n, l, m_l, m_s. Atomic number Z defines the element; mass number A = Z + N. Isotopes have identical chemistry, different mass — the basis of isotope labeling and mass spectrometry (D086). *Isotope abundance note:* most elements occur as isotopic mixtures; chlorine is ~75.76% ³⁵Cl and ~24.24% ³⁷Cl (CIAAW standard values), giving the fractional standard atomic weight 35.45. The electron mass (9.109×10⁻³¹ kg) is ~1/1836 of the proton mass — small enough that chemical molar masses are dominated by nucleons, but the difference is what mass spectrometry resolves.
- **Molar mass:** relative atomic masses from IUPAC/CIAAW standard atomic weights (interval or conventional values for elements with natural variation, e.g., Li [6.938, 6.997]); molar mass M in g·mol⁻¹. For a compound, M = Σ ν_i·A_r,i over all atoms; molar mass is extensive per mole and connects every mass↔mole conversion in the corpus.
- **Chemical bond (elementary):** atoms rearrange electrons to achieve noble-gas configuration; bond order (single/double/triple), bond length, bond energy (dissociation enthalpy at 298.15 K, 1 bar — tabulated values carry their own reference conditions). Representative bond dissociation enthalpies at 298 K: C–H (in CH₄) ≈ 439, C–C ≈ 348, C=C ≈ 614, C≡C ≈ 839, O–H (in H₂O) ≈ 498, N≡N ≈ 945 kJ·mol⁻¹ (average values; exact values depend on the molecule — see D009 and bond-energy tables).
- **Molecule vs compound vs mixture:** molecule = smallest unit retaining composition and properties (H₂O, O₂, CH₄, but also single atoms of noble gases); compound = substance of fixed elemental composition (H₂O, NaCl); mixture = physically combined substances retaining component properties.
- **Molarity and amount of substance:** n = m/M; the mole is the SI unit of amount of substance, defined by N_A entities. Equivalent weight (historical but still used in redox and acid–base titration): equivalent = mole divided by valence (n-factor); normality N = n_eq/V.

## 6. Structure and Classification

General chemistry organizes matter by several orthogonal schemes:

- **By composition:** elements, compounds, mixtures (homogeneous/heterogeneous).
- **By state:** solid/liquid/gas (plasma and BEC noted for completeness).
- **By bonding character:** ionic (metal + nonmetal, large electronegativity difference Δχ ≳ 2), covalent (shared pairs, polar vs nonpolar by symmetry and Δχ), metallic (delocalized electrons in lattices). These are idealizations; real bonding is a continuum (see D009). Practical diagnostic: ionic compounds are typically crystalline solids with high melting points that conduct when molten or dissolved; molecular covalent substances are often volatile molecular solids/liquids/gases; metals are lustrous, malleable conductors.
- **By intermolecular forces** (governing condensed-phase behavior): London dispersion (present in all substances, ∝ polarizability, dominant for nonpolar molecules like CH₄, I₂, hydrocarbons); dipole–dipole (polar molecules like HCl, acetone); hydrogen bonding (H bonded to N, O, or F — anomalously strong, responsible for water's properties and DNA/protein structure); ion–dipole and ion–ion (solutions of electrolytes). The boiling-point trend within a homologous series rises with molar mass because polarizability grows with electron count — methane CH₄ boils at −161.5 °C, ethane at −88.6 °C, propane at −42.1 °C, a clean demonstration of dispersion-force scaling (values standard, NIST).
- **By reaction type:** combination, decomposition, single/double displacement, combustion, acid–base, redox.
- **By acid–base class:** Arrhenius (H⁺/OH⁻ producers), Brønsted–Lowry (proton donors/acceptors), Lewis (electron-pair donors/acceptors). The Lewis definition subsumes the others.
- **By electrolyte strength:** strong (fully dissociated: HCl, NaOH, most soluble salts), weak (partial equilibrium: CH₃COOH, NH₃).

## 7. Laws and Principles

1. **Law of conservation of mass** (Lavoisier): in a closed system, mass is invariant in chemical change. (Modern caveat: mass-energy equivalence; nuclear reactions convert mass to energy — see D045.)
2. **Law of definite proportions** (Proust): a compound has fixed elemental composition by mass.
3. **Law of multiple proportions** (Dalton): when two elements form multiple compounds, the masses of one element per fixed mass of the other are in ratios of small whole numbers.
4. **Avogadro's hypothesis**: equal gas volumes at same T, p contain equal molecule counts → molar volume V_m. At 273.15 K and 1 bar (standard state), V_m° = RT/p° = 22.711 L·mol⁻¹ for an ideal gas (computed from exact constants; the older STP of 1 atm gives 22.414 L·mol⁻¹).
5. **Dalton's law of partial pressures:** p_total = Σ p_i; p_i = x_i·p_total for ideal gas mixtures.
6. **Henry's law:** p_i = k_H·x_i for sparingly soluble gases.
7. **Raoult's law:** p_A = x_A·p_A* for ideal solutions.
8. **Le Chatelier's principle:** a system at equilibrium perturbed by T, p, or concentration shifts to partially counteract the change. (Heuristic, not a law of nature; equilibrium mathematics is in D004/D005.)
9. **Hess's law of constant heat summation:** ΔH for a reaction is path-independent → standard enthalpies of formation can be tabulated and combined.
10. **Arrhenius equation:** k = A·exp(−E_a/RT), the phenomenological basis of temperature-dependent rates (quantum justification in D054).
11. **Faraday's laws of electrolysis** (preview of D028): mass deposited ∝ charge passed; 1 mol of electrons (1 F = 96 485.33 C) deposits M/n grams of an ion of charge n and molar mass M.
12. **Boyle–Charles combined form** (for a fixed amount of ideal gas): pV/T = constant → p₁V₁/T₁ = p₂V₂/T₂. This single relation solves most introductory gas problems without invoking nRT explicitly.
13. **Charles's law consequence:** at constant pressure all ideal gases share the same fractional volume expansion per kelvin, α = 1/273.15 K⁻¹ ≈ 3.661×10⁻³ K⁻¹ — an early quantitative hint that gases have a common molecular scale (the absolute-zero intercept).

*Worked example — Dalton's law:* a gas mixture at 300 K contains n(N₂) = 0.60 mol and n(O₂) = 0.40 mol in V = 10.0 L. Total n = 1.00 mol → p_tot = nRT/V = (1.00)(8.314462618)(300)/(10.0×10⁻³) = 249,434 Pa ≈ 2.494 bar. Mole fractions x(N₂) = 0.60, x(O₂) = 0.40 → p(N₂) = 1.496 bar, p(O₂) = 0.998 bar. Partial pressures add to 2.494 bar, as required. At 273.15 K and 1 bar this same mixture would occupy V = nRT/p = 22.71 L.

## 8. Thermodynamics (Introductory)

- **State functions:** U, H, S, G depend only on state, not path. q and w are path functions.
- **First law:** ΔU = q + w; for constant-pressure work w = −pΔV, giving ΔH = q_p.
- **Second law:** entropy S of an isolated system never decreases; ΔS_univ ≥ 0. Spontaneity is governed by Gibbs free energy at constant T, p:
  $$\Delta G = \Delta H - T\Delta S$$
  with ΔG < 0 spontaneous, ΔG = 0 equilibrium, ΔG > 0 non-spontaneous (under stated conditions). At standard state ΔG° relates to equilibrium constant:
  $$\Delta G° = -RT\ln K$$
- **Standard states:** pure substance at 1 bar, 1 mol·L⁻¹ ideal solution (IUPAC 1982 recommendation), 298.15 K reference for tabulated ΔH_f°, S°, ΔG_f°.
- **Hess's law** enables formation-enthalpy bookkeeping:
  $$\Delta_r H = \sum_i \nu_i\, \Delta_f H_i°$$
  where ν_i are stoichiometric coefficients (negative for reactants).

*Worked example — spontaneity and the equilibrium constant:* consider a reaction with Δ_rH° = −120 kJ·mol⁻¹ and Δ_rS° = −100 J·mol⁻¹·K⁻¹ (exothermic but entropy-decreasing, e.g., gas-phase association). At 298.15 K:

$$\Delta_r G° = \Delta_r H° - T\Delta_r S° = -120\,\text{kJ} - 298.15(−0.100\,\text{kJ·K}^{-1}) = -90.2\,\text{kJ·mol}^{-1}$$

Spontaneous (ΔG° < 0), and the equilibrium constant is

$$\ln K = -\Delta_r G°/RT = 90\,200/(8.314462618 \times 298.15) = 36.39 \;\Rightarrow\; K \approx 5.8\times10^{15}$$

i.e., essentially complete conversion under standard conditions. The crossover temperature where ΔG° = 0 is T* = ΔH°/ΔS° = 1200 K: above ~1200 K the −TΔS term (positive contribution since ΔS < 0) dominates and the reaction becomes non-spontaneous — the same balance that makes Haber–Bosch run hot (high T favors kinetics but costs equilibrium yield; see D005 §15).

## 9. Reactions and Mechanisms (Introductory)

- **Balancing equations:** atom and charge conservation; electron balance for half-reactions.
- **Oxidation states:** bookkeeping rules (free element = 0; monatomic ion = its charge; H = +1 except metal hydrides −1; O = −2 except peroxides −1; F always −1; sum = overall charge). Oxidation state changes flag redox sites.
- **Half-reaction balancing example:** balance MnO₄⁻ + Fe²⁺ + H⁺ → Mn²⁺ + Fe³⁺ + H₂O in acid. Reduction: MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O (Mn +7 → +2, 5 e⁻). Oxidation: Fe²⁺ → Fe³⁺ + e⁻, ×5. Sum: MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O — atoms and charge (+4 each side) balance. In base, balance O with H₂O and H with OH⁻; e.g., Cl₂ + 2 OH⁻ → Cl⁻ + ClO⁻ + H₂O (disproportionation, Cl 0 → −1 and +1).
- **Stoichiometry:** convert mass↔moles↔particles↔gas volume using N_A, M, and V_m. Limiting reagent and percent yield:
  $$\%\,\text{yield} = \frac{n_{\text{actual}}}{n_{\text{theoretical}}} \times 100$$
- **Reaction types:**
  - Combustion: C_xH_y + (x + y/4) O₂ → x CO₂ + (y/2) H₂O (complete); CO and soot for incomplete combustion.
  - Acid–base neutralization: HX + MOH → MX + H₂O; net ionic H⁺ + OH⁻ → H₂O.
  - Redox: electron transfer; oxidation number bookkeeping; half-reaction method in acid or base.
  - Precipitation: metathesis driven by insoluble product (K_sp threshold). *Example:* mixing equimolar AgNO₃ and NaCl gives AgCl(s) because K_sp(AgCl) ≈ 1.8×10⁻¹⁰ ≪ [Ag⁺][Cl⁻] at typical concentrations; the net ionic equation Ag⁺ + Cl⁻ → AgCl(s) shows spectator ions (Na⁺, NO₃⁻) cancel.
  - Complexation/double displacement: e.g., formation of deep-blue [Cu(NH₃)₄]²⁺ when NH₃ is added to Cu²⁺ solutions — qualitative analysis classics (full coordination-equilibrium treatment in D012/D005).
  - Decomposition: thermal (CaCO₃ → CaO + CO₂ above ~840 °C, unverified onset temperature), electrolytic (2 H₂O → 2 H₂ + O₂ with Pt electrodes), and photochemical (AgCl darkening — historically attributed to photoreduction; full photochemistry in D030).
- **Balancing practice beyond atoms:** ionic equations balance atoms AND charge separately; half-reactions split redox into oxidation (loss of e⁻) and reduction (gain of e⁻) balanced by electron count, then recombined.
- **Mechanism at introductory level:** collision theory (rate ∝ collision frequency × orientation × energy factor exp(−E_a/RT)); catalysis lowers E_a without changing ΔG.
- **Rate laws (phenomenological):** rate = k[A]^m[B]^n; integrated forms for zeroth/first/second order; half-life t_1/2 = ln2/k (first order).

*Worked example — stoichiometry and percent yield:* combustion of propane, C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O, M(C₃H₈) = 44.10 g·mol⁻¹. Starting with 22.0 g C₃H₈ (0.499 mol) and excess O₂: theoretical CO₂ = 3 × 0.499 = 1.50 mol → at 273.15 K, 1 bar, V = n·V_m° = 1.50 × 22.711 = 34.0 L (gas volumes scale directly with mole ratios — Gay-Lussac). If 40.5 g CO₂ is actually collected (M = 44.01 g·mol⁻¹ → 0.920 mol), percent yield = 0.920/1.50 × 100% = 61.3%. Mass check: 0.499 mol C₃H₈ (22.0 g) + O₂ consumed 2.49 mol (79.9 g) = 101.9 g reactants → 1.50 mol CO₂ (66.0 g) + 1.996 mol H₂O (35.9 g) = 101.9 g — conservation of mass verified to the precision of the inputs.

*Worked example — limiting reagent:* for N₂ + 3 H₂ → 2 NH₃, mixing 10.0 g N₂ (M = 28.01 → 0.357 mol) with 10.0 g H₂ (M = 2.016 → 4.96 mol): N₂ needs 3 × 0.357 = 1.07 mol H₂ but 4.96 mol is available → N₂ limits. Theoretical NH₃ = 2 × 0.357 = 0.714 mol = 12.2 g (M = 17.03). H₂ in excess by (4.96 − 1.07)/3 = 1.30 mol N₂-equivalent — about 3.6× the needed amount.

## 10. Structure–Property Relationships

- Atomic radius, ionization energy, electron affinity, electronegativity vary periodically (quantitative trends derived from quantum mechanics in D006–D009; here used qualitatively).
- Bond polarity → dipole moment → intermolecular forces (London dispersion ∝ polarizability, dipole–dipole, H-bonding) → boiling point trends.
- Ionic character → solubility and lattice energies (Born–Haber cycle); lattice energy U_L estimated by Born–Landé equation (see D004/D009 for detail). Lattice energies span roughly 600–3900 kJ·mol⁻¹ across common salts (e.g., NaCl ≈ 786, MgO ≈ 3795 kJ·mol⁻¹, Kapustinskii/Born–Landé estimates — approximate values, verify against JANAF/NIST before precision use).
- Periodic trends quantified: first ionization energies rise left→right and fall top→bottom (exceptions at half-filled/filled subshells, e.g., Be→B and N→O drops); electron affinity is most exothermic for halogens and chalcogens (Cl ≈ −349 kJ·mol⁻¹, O ≈ −141 kJ·mol⁻¹ — standard values); electronegativity (Pauling) ranges F = 3.98 to Cs = 0.79. Atomic radii contract across periods and expand down groups.
- Molarity/concentration and stoichiometry determine reaction extents and yields.
- pH and pK_a predict acid strength; K_w = 10⁻¹⁴ at 298.15 K anchors the pH scale (temperature-dependent; see D005).
- **Frameworks for solutions:** ionic solutions (electrolytes), molecular solutions (nonelectrolytes — sugars, alcohols), mixed solvents, and colligative phenomena (vapor-pressure lowering Δp = x_solute·p*, boiling-point elevation ΔT_b = K_b·m, freezing-point depression ΔT_f = K_f·m, osmotic pressure Π = cRT for dilute solutions; K_b and K_f are solvent ebullioscopic/cryoscopic constants — e.g., water K_f = 1.86 K·kg·mol⁻¹, K_b = 0.512 K·kg·mol⁻¹).
- **Everyday calibrations:** water's anomalous density maximum at 3.98 °C (ice floats), blood buffering near pH 7.4, atmospheric O₂ ~21% enabling combustion, refrigerant phase diagrams, and battery voltage–composition relations all instantiate general-chemistry principles at system scale.

## 11. Experimental Methods (Foundational)

- **Gravimetry:** precipitate, filter, wash, dry, weigh; quantitative when stoichiometry of precipitate is known. Example: chloride determination by AgNO₃ precipitation — 1 mol Cl⁻ → 1 mol AgCl (M = 143.32 g·mol⁻¹); %Cl = m(AgCl) × (35.45/143.32)/m(sample) × 100.
- **Titrimetry:** standardized titrant to endpoint (indicator or instrumental); burette reading to ±0.02 mL typical. Titrant standardization is itself a stoichiometric exercise: e.g., standardizing ~0.1 M NaOH against potassium hydrogen phthalate (KHP, primary standard, M = 204.22 g·mol⁻¹) to phenolphthalein endpoint — 1 mol KHP ≡ 1 mol NaOH.
- **Volumetric glassware:** volumetric flask/pipette uncertainty typically ±0.1–0.4% (Class A tolerances, ASTM E694/E287).
- **Calibration:** balance calibration with certified weights; temperature control ±0.1 K for thermochemical work. Calibration curves (A vs c) must be linear over the working range; correlation coefficient alone is an insufficient validation metric (D025).
- **Gas measurement:** eudiometer/wet-gas methods for O₂ and H₂ collection over water (correct for water vapor pressure via p_H₂O tables); gas burettes for reaction stoichiometry.
- **Safety infrastructure:** fume hoods, eyewash/safety shower, SDS review, incompatible-chemical segregation (see Section 16).

## 12. Analytical Methods (Introductory)

- **pH measurement:** glass electrode vs SHE reference; operational definition pH = −log₁₀ a_H+; buffers resist pH change (Henderson–Hasselbalch approximation pH ≈ pK_a + log([A⁻]/[HA]), valid for dilute solutions).
- **Conductometry:** strong electrolytes show high κ; weak show low κ rising with dilution.
- **Spectrophotometry (Beer's law):** A = ε·b·c; ε molar absorptivity in L·mol⁻¹·cm⁻¹; linear range limited by stray light and polychromaticity (detailed in D088).
- **Qualitative tests:** flame tests, precipitate colors, gas evolution — historically central, now largely superseded by spectroscopy and chromatography.

*Worked example — pH of a strong and a weak acid:* (a) 0.0100 M HCl at 298.15 K is fully dissociated: [H⁺] = 0.0100 mol·L⁻¹ → pH = −log(1.00×10⁻²) = 2.00; [OH⁻] = K_w/[H⁺] = 10⁻¹² mol·L⁻¹. (b) 0.100 M acetic acid, pK_a = 4.76 (K_a = 1.74×10⁻⁵): since K_a ≪ c, [H⁺] ≈ √(K_a·c) = √(1.74×10⁻⁶) = 1.32×10⁻³ mol·L⁻¹ → pH = 2.88. The weak acid is ~75× less acidic than the same-concentration strong acid — the entire point of pK_a bookkeeping. Degree of dissociation α = 1.32×10⁻³/0.100 = 1.3%, consistent with the √(K_a/c) approximation.

*Worked example — buffer:* a solution containing 0.10 mol·L⁻¹ each of CH₃COOH (pK_a = 4.76) and CH₃COO⁻ has pH ≈ 4.76 + log(1) = 4.76. Adding strong base converts HA → A⁻: after neutralizing 0.010 mol·L⁻¹ of the acid, the ratio becomes (0.11)/(0.09) = 1.22 → pH = 4.76 + log(1.22) = 4.85 — a shift of only 0.09 pH units for addition of a strong base that would swing pure water by ~12 units. Full treatment (including activity corrections and exact charge balance) is in D005.

## 13. Quantitative Chemistry

- **The mole triangle:** n = m/M = N/N_A = V(gas)/V_m = c·V(solution).
- **Concentration units:** molarity c = n/V (mol·L⁻¹), molality m = n/kg solvent (temperature-independent), mole fraction x_i = n_i/Σn_j, mass fraction w_i.
- **Dilution:** c₁V₁ = c₂V₂ for mole-conserving dilution.
- **Gas stoichiometry:** V_i/V_j = ν_i/ν_j at same T, p (Gay-Lussac).
- **Empirical and molecular formulas:** percent composition → empirical formula → molecular formula via molar mass.
- **Equivalence point vs endpoint; titration curves:** strong acid–strong base inflection near pH 7; weak acid–strong base equivalence pH > 7.

*Worked examples — the mole triangle in practice:*
- **Molarity:** dissolve 4.00 g NaOH (M = 39.997 g·mol⁻¹) in water and dilute to 250.0 mL → n = 0.1000 mol → c = n/V = 0.4000 mol·L⁻¹.
- **Dilution:** to prepare 1.00 L of 0.0500 M HCl from a 12.0 M stock: c₁V₁ = c₂V₂ → V₁ = (0.0500 × 1.00)/12.0 = 4.17×10⁻³ L = 4.17 mL of stock into the volumetric flask, then dilute to the mark.
- **Gas stoichiometry:** 2 H₂ + O₂ → 2 H₂O; burning 22.4 L H₂ at 273.15 K, 1 bar consumes 11.2 L O₂ and produces 22.4 L water vapor at the same T, p — volumes track mole ratios exactly for ideal gases (Avogadro's law). At 298.15 K the same amounts occupy 24.5 L each instead.
- **Empirical → molecular formula:** elemental analysis gives 40.0% C, 6.7% H, 53.3% O by mass. Per 100 g: n(C) = 40.0/12.011 = 3.33 mol; n(H) = 6.7/1.008 = 6.65 mol; n(O) = 53.3/15.999 = 3.33 mol. Divide by the smallest (3.33): C : H : O = 1 : 2 : 1 → empirical formula CH₂O (M_emp = 30.03 g·mol⁻¹). If the measured molar mass is 180.2 g·mol⁻¹, multiplier = 180.2/30.03 = 6.0 → molecular formula C₆H₁₂O₆ (glucose/fructose/etc. — isomers share the molecular formula; structure is D016's domain).
- **Titration curve sketch:** for 25.00 mL of 0.1000 M acetic acid titrated with 0.1000 M NaOH: equivalence at V_b = 25.00 mL (n_acid = n_base). At half-equivalence (12.50 mL) pH = pK_a = 4.76; at equivalence the solution is 0.0500 M acetate → acetate is a weak base: [OH⁻] = √(K_b·c) with K_b = K_w/K_a → pH ≈ 8.73 (approximation valid for dilute solution; exact value via charge balance, D005); the steep jump region spans roughly pH 8–11, giving a wide indicator choice window (phenolphthalein). For strong acid–strong base the equivalence pH = 7.00 and the jump is ~4 pH units wide near the endpoint.

## 14. Advanced Models (Pointers)

- Quantum mechanical bonding, MO theory → D007/D009; statistical thermodynamics → D052; exact quantum chemistry → D003/D046.
- Debye–Hückel and Pitzer activity models → D056; full phase diagrams → D056/D015.
- Computational determination of pK_a, reaction energies → D046/D047.

## 15. Applications

Stoichiometry and thermochemistry underpin: chemical manufacturing yield calculations; analytical assay (pharma content, environmental monitoring); battery and fuel-cell energetics (ΔG ↔ electrical work, D028/D073); food chemistry formulation; forensic and clinical chemistry (D035); materials synthesis; and carbon-footprint accounting in green chemistry metrics (atom economy, E-factor — D049). Every industrial chemical process begins as a mole calculation: raw-material charges, theoretical yield, and atom-economy figures all derive from the same balanced-equation bookkeeping. General chemistry is also the entry gate of chemical education and the conceptual substrate of the entire corpus.

## 16. Safety

- Read SDS before handling; GHS hazard pictograms and H/P statements are the international standard (UN GHS; see D093).
- General lab hazards: corrosives (acids/bases), oxidizers (peroxides, nitrates, KMnO₄), flammables, toxic gases (H₂S, CO, Cl₂), pressurized systems.
- Never mix incompatible classes (e.g., oxidizers with organics/reductants); add acid to water, never water to concentrated acid.
- Engineering controls (fume hoods, ventilation) precede PPE; PPE (goggles, gloves, lab coat) is the last line, not the only line.
- Emergency response: eyewash/safety shower within 10 s reach; know routes to exits; report all incidents. Detailed protocols belong to D093 and institutional EHS manuals; this treatise deliberately gives no synthesis or handling recipes for hazardous materials.

## 17. Frontier Research

At the frontier, "general chemistry" questions reappear at sophistication: exact treatment of condensed-phase thermodynamics, machine-learned force fields, data-driven periodic trends (D047/D099), and high-throughput experimentation (D099). Two developing threads deserve note: (a) **reproducibility infrastructure** — electronic lab notebooks, FAIR data principles, and automated literature extraction are turning the traditional general-chemistry curriculum into a data-literacy curriculum; (b) **beyond-equilibrium and driven chemistry** — photocatalysis, electrochemistry, and plasma chemistry push systems far from equilibrium where simple ΔG reasoning must be augmented by kinetic network analysis (D054/D071/D097). The pedagogical core — atoms, moles, equations, energy — remains the field's universal grammar.

## 18. Cross-Disciplinary Connections

Physics (quantum mechanics, thermodynamics), mathematics (ODEs for kinetics, statistics), biology (biochemistry presupposes pH, redox, thermodynamics), engineering (reaction engineering), materials science, environmental science, medicine. General chemistry is the shared prerequisite of nearly every STEM discipline. Cross-refs throughout this treatise: atomic structure and quantum mechanics → D006–D009; gas/liquid thermodynamics and kinetics → D002/D026; equilibrium mathematics → D004/D005; solution nonideality → D056; surface and colloid phenomena → D057–D059.

## 19. Synthesis, Glossary, and Bibliography

**Synthesis.** General chemistry is the compression of Dalton–Lavoisier–Lewis into a predictive toolkit: conservation laws fix what must balance, thermodynamics fixes what can happen, kinetics fixes how fast, and the periodic table fixes with what. Every later department refines one or more of these pillars.

**Glossary (selected).**
- Atom: smallest unit of an element retaining its chemical identity.
- Mole: amount containing N_A = 6.02214076×10²³ entities (SI definition).
- Molar mass M: mass per mole, g·mol⁻¹; numerically equal to relative molecular mass.
- Stoichiometry: quantitative relation among reactants/products via balanced equation.
- Enthalpy H = U + pV: heat content at constant pressure; ΔH in J or J·mol⁻¹.
- Gibbs free energy G = H − TS: spontaneity criterion at constant T, p.
- Entropy S: measure of dispersal of energy/matter; J·K⁻¹.
- pH = −log₁₀ a(H⁺): operational acidity scale.
- pK_a = −log₁₀ K_a: acid strength index.
- Electronegativity χ: tendency to attract bonding electrons (Pauling scale dimensionless).
- Oxidation state: formal charge assigned by electron-bookkeeping rules.
- Colligative property: depends on solute particle count, not identity.
- Catalyst: substance lowering activation energy without being consumed.
- Limiting reagent: reactant fully consumed first, capping product yield.
- Standard state: 1 bar gas, 1 mol·L⁻¹ solute, pure condensed phase, 298.15 K convention.
- Hydrate: crystalline compound containing water of crystallization, e.g., CuSO₄·5H₂O; water mass is part of the formula mass.
- Empirical formula: simplest whole-number atom ratio; molecular formula: actual atom counts (integer multiple of empirical).
- Oxidation state / oxidation number: formal charge bookkeeping for redox classification.
- Spectator ion: ion present but unchanged in net ionic equation.
- Percent yield: actual/theoretical × 100%; atom economy (mass of desired product/total reactant mass) — the green-chemistry complement (D049).
- Half-life t_1/2: time for concentration to halve; first-order t_1/2 = ln2/k is concentration-independent.
- Equivalent: amount reacting with 1 mol of H⁺, OH⁻, or electrons (n-factor = valence); normality N = equivalents/L.
- Colligative property: vapor-pressure lowering, boiling-point elevation, freezing-point depression, osmotic pressure — depend on particle count, not solute identity.
- Buffer: conjugate acid–base pair mixture resisting pH change.

**Bibliography (representative, authoritative).**
- Brown, LeMay, Bursten, Murphy, Woodward, *Chemistry: The Central Science*, 15th ed., Pearson — standard general-chemistry text.
- Chang, *Chemistry*, 13th ed., McGraw-Hill — alternative standard text.
- Atkins, de Paula, Keeler, *Atkins' Physical Chemistry*, 12th ed., Oxford — bridges to D002.
- IUPAC, *Compendium of Chemical Terminology* (Gold Book), 2nd ed. (1997), online 2019 — authoritative nomenclature/definitions.
- IUPAC Green Book, *Quantities, Units and Symbols in Physical Chemistry* (2007) — symbols, units, standard states.
- CODATA 2018/2022 recommended values (NIST) — exact SI constants used throughout.
- Lavoisier, *Traité Élémentaire de Chimie* (1789) — historical primary source.
- Dalton, *A New System of Chemical Philosophy* (1808–1827) — atomic theory primary source.
- Housecroft & Sharpe, *Inorganic Chemistry*, 6th ed., Pearson — for bonding/inorganic extensions.
- Note: specific tabulated enthalpies, pK_a values, and bond energies are taken from standard compilations (NIST-JANAF, CRC Handbook); this treatise quotes only order-of-magnitude or well-established representative values and marks anything uncertain `(unverified)`.
