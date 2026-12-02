---
title: "D029 — Catalysis and Surface Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D029_catalysis_surface_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D029 — Catalysis and Surface Chemistry
- Domain ID: D029
- Department: VI — Reaction Chemistry and Chemical Dynamics
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 deepening: additional quantitative case
  studies — Haber equilibrium/recycle design, WGS/PROX, sintering
  kinetics, LH rate maximum, particle-size/dispersion effects)
- Prior: 2026-11-24 (v0.3 expansion: industrial catalytic process
  case studies — Haber–Bosch, Contact, FCC, methanol, SCR, HDS,
  Fischer–Tropsch, polymerization, asymmetric hydrogenation, TWC)
- Authoring agent: F (specialist agent F)
- Status: draft
- Cross-references: D017, D026, D027, D028, D031, D036, D037, D046, D049, D057, D058, D059, D064, D067, D071, D073, D074, D081, D090

## 1. Definition and scope

A **catalyst** is a substance that increases the rate of a chemical reaction
without being consumed in the overall stoichiometry. Catalysts act by
providing an alternative reaction pathway with lower activation free
energy $\Delta G^\ddagger$ (D026 §3.3); they do not change the equilibrium
constant $K$ or the thermodynamics of reactants and products — a catalyst
accelerates both forward and reverse rates equally. A **catalytic cycle**
regenerates the active form of the catalyst after each turnover.

**Surface chemistry** is the study of the structure, energetics, and
reactivity of interfaces — primarily solid–gas and solid–liquid — where
the majority of industrial catalysis occurs. It encompasses adsorption,
surface structure and reconstruction, surface reactions, and the
characterization of surfaces at atomic resolution.

Scope: adsorption equilibria and isotherms; surface structure; elementary
steps of heterogeneous catalysis (adsorption, surface diffusion, surface
reaction, desorption); kinetic models (Langmuir–Hinshelwood, Eley–Rideal,
Mars–van Krevelen); homogeneous and enzymatic catalysis (introductory);
characterization methods; catalyst preparation, deactivation, and design.

## 2. Historical development

- **1835**: Berzelius coined "catalysis" (from Greek *katalysis*,
  dissolution) for substances that accelerate reactions without being
  consumed.
- **1890s**: Wilhelm Ostwald founded physical chemistry of catalysis;
  Arrhenius applied kinetics to catalytic reactions.
- **1912**: Sabatier's principle — optimal catalysis at intermediate
  adsorption strength (from his work on hydrogenation catalysts).
- **1920s–1930s**: Langmuir adsorption isotherm; Brunauer–Emmett–Teller
  (BET) surface area method (1938); Taylor's recognition that only a
  fraction of catalyst surface is active ("active sites", 1925).
- **1940s–1950s**: Horiuti–Polanyi mechanism for ammonia synthesis;
  Balandin's multiplet theory; Somorjai's single-crystal surface
  studies (beginning ~1960).
- **1960s–1970s**: organometallic homogeneous catalysis revolution —
  Wilkinson's catalyst (1965), Ziegler–Natta (Nobel 1963), Heck
  reaction (Nobel 2010 with Suzuki, Negishi).
- **1980s–present**: single-atom catalysis, operando spectroscopy,
  computational catalysis (DFT surface science), enzyme mechanism
  elucidation at atomic resolution; Nobel Prizes: Ertl (2007, surface
  chemistry), Knowles/Noyori/Sharpless (2001, asymmetric catalysis),
  List/MacMillan (2021, organocatalysis).

## 3. Thermodynamic and kinetic foundations

### 3.1 What catalysis does and does not do

- Catalysts lower the **activation barrier** by stabilizing the transition
  state relative to reactants (or by providing a lower-energy pathway);
  they do not change $\Delta G^\circ$ or $K$.
- Both forward and reverse rates increase by the same factor.
- Catalyst appears in the mechanism but not in the overall stoichiometry;
  it may be regenerated in a different form (oxidation state, protonation,
  coordination) that reverts each cycle.
- True catalysis requires the catalyst to be regenerated faster than it
  deactivates; if decomposition is significant, the species is an
  **initiator** or **reagent**, not a catalyst.

### 3.2 Catalytic rate enhancement

The rate enhancement factor is
$$\frac{k_{\mathrm{cat}}}{k_{\mathrm{uncat}}} =
\exp\left(\frac{\Delta G^\ddagger_{\mathrm{uncat}} -
\Delta G^\ddagger_{\mathrm{cat}}}{RT}\right)$$
A barrier reduction of ~23 kJ mol⁻¹ at 298 K gives a 10⁴-fold rate
increase; ~57 kJ mol⁻¹ gives 10¹⁰-fold. Enzymes achieve the largest
known accelerations (~10¹⁷–10²⁰ for some reactions — e.g., orotidine
5′-phosphate decarboxylase accelerates decarboxylation by ~10¹⁷-fold
(over 10⁶ over the uncatalyzed rate in solution) — commonly cited
figure, verify in literature).

### 3.3 Turnover metrics

- **Turnover number (TON)**: moles of product per mole of catalyst over
  the catalyst lifetime (dimensionless, cumulative).
- **Turnover frequency (TOF)**: moles of product per mole of active site
  per unit time (s⁻¹ or h⁻¹). Typical heterogeneous TOFs: 10⁻²–10⁶ s⁻¹
  depending on reaction; industrial catalysts often quoted per gram per
  hour (space-time yield).
- **Site-time yield / contact time**: for flow reactors, WHSV
  (weight hourly space velocity, h⁻¹).

### 3.4 Worked turnover example

A supported catalyst operating at TOF = 0.1 s⁻¹ per active site
continuously for one year accumulates
TON = 0.1 × 3.15×10⁷ s ≈ 3.2×10⁶ turnovers per site per year — the
reason industrial catalysts must survive millions of turnovers and why
deactivation (§11) is an economic as well as a scientific problem.
Conversely, a lab catalyst at TOF = 10⁻³ s⁻¹ needs ~11 days for the
same TON — illustrating the enormous TOF spread between laboratory and
industrial catalysis (10⁻²–10⁶ s⁻¹ across systems, order-of-magnitude).

## 4. Adsorption and surface thermodynamics

### 4.1 Physisorption vs chemisorption

| Property | Physisorption | Chemisorption |
|----------|---------------|---------------|
| Bonding | van der Waals, dispersion | Chemical bond formation |
| Enthalpy | 5–40 kJ mol⁻¹ | 40–800 kJ mol⁻¹ (typical chemisorption range; some references give 40–400) |
| Specificity | Non-specific | Specific to surface sites |
| Activation | Usually none | Often activated |
| Temperature range | Low T | Higher T possible |
| Reversibility | Easily reversible | Often irreversible |
| Layers | Multilayer possible | Monolayer (chemisorption saturates) |

Physisorption precedes chemisorption in most catalytic sequences and is
responsible for bringing reactants to the surface.

### 4.2 Adsorption isotherms

For adsorption A(g) + S ⇌ A·S with equilibrium constant $K_{ads}$ and
fractional coverage $\theta$ (0–1):

**Langmuir isotherm** (monolayer, uniform sites, no interactions):
$$\theta = \frac{K_P P}{1 + K_P P} = \frac{K_C C}{1 + K_C C}$$
- Low pressure: $\theta \approx KP$ (Henry's law region).
- High pressure: $\theta \to 1$ (saturation).
- $K$ related to adsorption enthalpy: $K = K_0 e^{\Delta H_{ads}/RT}
  \cdot(\text{entropy factor})$; adsorption is exothermic
  ($\Delta H_{ads} < 0$), so $K$ decreases with T.

**BET isotherm** (multilayer, used for surface area):
$$\frac{P/P_0}{V(1-P/P_0)} = \frac{1}{V_m c} + \frac{c-1}{V_m c}\frac{P}{P_0}$$
where $V_m$ is monolayer capacity; BET surface area
$a_s = V_m N_A \sigma / V_{mol}$ with $\sigma$ molecular cross-section
(N₂: 0.162 nm² at 77 K). Valid in range $0.05 < P/P_0 < 0.35$.

**Freundlich isotherm** (heterogeneous surfaces, empirical):
$q = kP^{1/n}$ — log–log linear; does not saturate.

**Temkin isotherm**: accounts for adsorbate–adsorbate interactions
(linearly decreasing heat of adsorption with coverage).

### 4.3 Worked adsorption examples

*Langmuir.* CO chemisorption on a Pt(111)-type surface with
$K = 50$ atm⁻¹: at P(CO) = 0.02 atm, $KP = 1$ → $\theta = 1/2$ —
half coverage; at P = 0.20 atm, $KP = 10$ → $\theta = 10/11 \approx
0.91$; at P = 2 atm, $\theta \approx 0.99$. The isotherm saturates at
monolayer coverage — the basis of self-limiting growth in ALD (§10) and
of site-blocking in poisoned catalysts.

*BET surface area.* A BET plot of N₂ adsorption at 77 K gives slope
$s = 0.150$ and intercept $i = 0.0020$ (with uptake $V$ in cm³ STP per
g). Since $s + i = 1/V_m$:

$$V_m = \frac{1}{s + i} = \frac{1}{0.152} = 6.58\ \mathrm{cm^3\,g^{-1}}
\;(\mathrm{STP})$$

Moles of N₂ in monolayer: $6.58/22414 = 2.94\times10^{-4}$ mol g⁻¹.
With molecular cross-section $\sigma = 0.162$ nm²:

$$a_s = 2.94\times10^{-4} \times 6.022\times10^{23} \times
0.162\times10^{-18}\ \mathrm{m^2} \approx 29\ \mathrm{m^2\,g^{-1}}$$

— an illustrative value (typical BET areas are 100–1000 m² g⁻¹ for
porous oxides/carbon; §9.1); the calculation chain — uptake → monolayer
moles → area via σ — is the standard procedure.

### 4.4 Surface structure

- **Surface energy**: unsatisfied bonds make surfaces higher in energy
  than bulk; equilibrium crystal shapes minimize surface energy
  (Wulff construction).
- **Coordination number**: surface atoms have fewer neighbors (lower
  coordination) than bulk → higher reactivity. Steps, kinks, and defects
  have even lower coordination and are often the active sites.
- **Reconstruction**: surfaces rearrange to minimize energy (e.g.,
  Si(111) 7×7, Pt(100) hex reconstruction); adsorbates can lift or
  induce reconstructions.
- **Adsorbate structures**: overlayer periodicities (e.g., O on Pt(111)
  forms (2×2)), ordered vs disordered layers, island growth vs layer-by-
  layer growth (Frank–Volmer vs Stranski–Krastanov vs Volmer–Weber modes).
- **Single-atom and cluster catalysis**: isolated metal atoms on oxide/
  carbon supports maximize atom efficiency; size effects on activity
  (volcano relations, e.g., CO oxidation on Au clusters peaks at ~2–3 nm
  — order-of-magnitude; verify specifics).

## 5. Elementary steps of heterogeneous catalysis

A generic catalytic cycle on a surface:

1. **External diffusion**: reactant transport from bulk gas/liquid to the
   catalyst particle surface.
2. **Internal (pore) diffusion**: transport within porous catalyst to
   active sites (Weisz–Prater criterion assesses pore-diffusion
   limitation).
3. **Adsorption**: reactant binds to surface site (Langmuir or dissociative
   chemisorption).
4. **Surface diffusion**: adsorbates migrate to encounter reactive
   partners (hopping mechanism; activation energy ~20–100 kJ mol⁻¹
   depending on adsorbate/substrate).
5. **Surface reaction**: bond breaking/forming on the surface — the
   catalytic step that lowers $\Delta G^\ddagger$.
6. **Product desorption**: products leave the surface; if desorption is
   slow, product poisoning occurs.
7. **External transport** of products away.

The overall rate may be controlled by any step; diagnostics include
activation energy (surface-reaction control gives high $E_a$ ~50–200
kJ mol⁻¹; diffusion control gives low apparent $E_a$ ~10–25 kJ mol⁻¹,
e.g., ~RT-dependent liquid diffusion ~15–20 kJ mol⁻¹), pressure dependence
(Langmuir saturation → zero-order in reactant pressure), and isotopic
labeling (H/D exchange reveals reversible adsorption steps).

### 5.1 Langmuir–Hinshelwood (LH) mechanism

Both reactants adsorb, then react on the surface:
$$A + * \rightleftharpoons A*;\quad B + * \rightleftharpoons B*;\quad
A* + B* \to P* + *;\quad P* \rightleftharpoons P + *$$

Rate for irreversible surface reaction with adsorption equilibria:
$$r = \frac{k K_A K_B P_A P_B}{(1 + K_A P_A + K_B P_B + \cdots)^2}$$

The squared denominator reflects the need for two adjacent free sites;
rate shows maximum at intermediate coverage (Sabatier volcano in
coverage space). If adsorption of one reactant is much stronger, it
poisons the surface and rate decreases at high pressure (competitive
adsorption).

### 5.2 Eley–Rideal (ER) mechanism

One reactant adsorbs; the other reacts directly from the gas/liquid phase:
$$r = \frac{k K_A P_A P_B}{1 + K_A P_A}$$
First order in gas-phase reactant B always; first order in adsorbed A at
low coverage, zero order at saturation. ER applies when one reactant
cannot adsorb (e.g., H₂ + adsorbed O on some surfaces; hydrogenation
reactions where gas-phase H₂ reacts with adsorbed organic).

### 5.3 Mars–van Krevelen mechanism

Lattice oxygen of the catalyst oxidizes the reactant; the catalyst is
reoxidized by gas-phase oxidant in a separate step:
$$\text{Reactant} + O_{\text{lattice}} \to \text{Products} + \text{vacancy};
\quad \text{vacancy} + O_2 \to O_{\text{lattice}}$$
Common in oxidation catalysis (V₂O₅ for SO₂→SO₃, Mo/Bi for acrolein,
perovskite oxides for CO/VOC oxidation). Rate often independent of gas-
phase O₂ pressure at high conversion.

### 5.4 Spillover and reverse spillover

Adsorbed species migrate from one surface phase to another (e.g., H from
metal to oxide support). Spillover dramatically increases effective
catalyst area and creates new active sites; observed in Pt/Al₂O₃
hydrogenation and Fischer–Tropsch synthesis.

### 5.5 Worked rate-law examples

Consider A + B → P with adsorption equilibria, $k = 1$ (arbitrary units),
$K_A = K_B = 10$ atm⁻¹.

*LH mechanism*: $r = kK_AK_BP_AP_B/(1 + K_AP_A + K_BP_B)^2$.
At P_A = P_B = 0.05 atm: KP = 0.5 for each → numerator
$= 100 \times 0.0025 = 0.25$, denominator $= (1+0.5+0.5)^2 = 4$ →
$r = 0.0625$ (arbitrary). Doubling both pressures to 0.10 atm: numerator
$= 100 \times 0.01 = 1$, denominator $= (1+1+1)^2 = 9$ → $r = 0.111$ —
rate rises less than proportionally and saturates.

*Poisoning regime.* If A adsorbs much more strongly ($K_AP_A \gg 1 +
K_BP_B$), the denominator ≈ $(K_AP_A)^2$ and
$r \approx kK_BP_B/(K_AP_A)$: rate becomes **first order in B and
inverse in A** — excess A blocks sites. This explains why CO poisons
hydrogenation catalysts and why promoters that weaken A adsorption can
dramatically raise rates (the Sabatier volcano in coverage space).

*ER mechanism*: $r = kK_AP_AP_B/(1+K_AP_A)$. If A is saturated
($K_AP_A \gg 1$), $r \approx kP_B$ — zero order in A, first order in
gas-phase B. The two mechanisms are distinguished experimentally by
changing P_A at fixed P_B: LH shows saturation-then-decline, ER shows a
plateau. Isotopic labeling (H/D) further separates them because ER
involves direct gas-phase attack on adsorbed species.

## 6. Homogeneous catalysis

Homogeneous catalysts operate in the same phase as reactants (typically
solution), enabling precise mechanistic study by NMR, UV-Vis, kinetics.

### 6.1 Mechanistic steps (coordination catalysis)

Detailed in D027 §6.8: oxidative addition, migratory insertion,
β-hydride elimination, reductive elimination, ligand exchange,
transmetalation, carbometallation, migratory insertion of CO/alkene.

### 6.2 Catalyst classes

- **Transition-metal complexes**: Wilkinson's catalyst
  RhCl(PPh₃)₃ for hydrogenation; Vaska's complex IrCl(CO)(PPh₃)₂ for
  oxidative addition; Grubbs Ru carbenes for olefin metathesis; Pd
  phosphine complexes for cross-coupling (Heck, Suzuki, Negishi,
  Stille); Sharpless asymmetric dihydroxylation (Os), Noyori asymmetric
  hydrogenation (Ru/BINAP), Knowles DIPAMP-Rh hydrogenation.
- **Organocatalysts**: small organic molecules (proline, MacMillan
  imidazolidinones, phase-transfer catalysts, N-heterocyclic carbenes)
  catalyze via covalent intermediates (enamine/iminium catalysis) or
  noncovalent interactions (hydrogen bonding, ion pairing).
- **Enzymes**: biological catalysts — Michaelis–Menten kinetics,
  extraordinary selectivity (chemo-, regio-, stereo-); see D031/D081.
- **Acid/base catalysis**: Brønsted acids (H₂SO₄, p-TsOH, triflic acid),
  Lewis acids (AlCl₃, BF₃, Sc(OTf)₃), organocatalytic acids; mechanisms
  in D027 §6.7.

### 6.3 Homogeneous vs heterogeneous trade-offs

| Property | Homogeneous | Heterogeneous |
|----------|-------------|---------------|
| Mechanistic characterization | Excellent (all species observable) | Hard (surface intermediates often unobservable) |
| Separation/recycling | Difficult (requires distillation/precipitation) | Easy (filtration) |
| Selectivity control | Precise (ligand tuning) | Shape/selectivity via supports and promoters |
| Stability | Air/moisture sensitive often | Robust to harsh conditions |
| Scale-up | Limited by catalyst cost/leaching | Continuous-flow capable |
| Industrial use | Fine chemicals, pharma | Bulk chemicals, petroleum refining |

### 6.4 Worked example: the Wilkinson hydrogenation cycle

For $\mathrm{RhCl(PPh_3)_3}$-catalyzed hydrogenation of an alkene
$\mathrm{RCH{=}CHR'} + \mathrm{H_2} \to \mathrm{RCH_2CH_2R'}$:

1. **Oxidative addition**: Rh(I) (16 e⁻, square planar) + H₂ → Rh(III)
   dihydride (18 e⁻). This is often turnover-limiting for unhindered
   alkenes; rate depends on H₂ pressure.
2. **Alkene coordination/dissociation**: a PPh₃ ligand dissociates to
   open a site; the alkene binds η².
3. **Migratory insertion**: a hydride migrates onto the coordinated
   alkene, forming a Rh–alkyl bond (formally insertion of alkene into
   Rh–H).
4. **Reductive elimination**: the second hydride and alkyl couple and
   leave as alkane; Rh(I) is regenerated, closing the cycle.

Oxidation-state bookkeeping: Rh goes +1 → +3 → +1; the catalyst is
regenerated each turnover (TON accumulates). Rate laws for such cycles
often have the form $r = k[\mathrm{cat}][\mathrm{H_2}][\mathrm{alkene}]/
(1 + K[\mathrm{alkene}])$ — saturation in alkene because coordination is
a pre-equilibrium. Replacing PPh₃ with a chiral diphosphine (BINAP,
DIPAMP) creates a chiral environment and gives asymmetric hydrogenation —
the basis of industrial synthesis of L-DOPA and related pharmaceuticals
(Knowles, Noyori — Nobel 2001). The same elementary-step vocabulary
applies to Heck/Suzuki cross-couplings (Pd: oxidative addition →
transmetalation or migratory insertion → reductive elimination) and to
Grubbs metathesis (Ru carbene + alkene → metallacyclobutane → new alkene
+ new carbene, Chauvin mechanism).

## 7. Enzymatic catalysis (introductory)

- Michaelis–Menten: $v = V_{\max}[S]/(K_M+[S])$; $V_{\max} =
k_{\mathrm{cat}}[E]_0$; $k_{\mathrm{cat}}$ up to ~10⁷ s⁻¹
  (carbonic anhydrase ~10⁶ s⁻¹, triose phosphate isomerase ~10³ s⁻¹ —
  order-of-magnitude values; verify).
- Catalytic proficiency $k_{\mathrm{cat}}/K_M$ approaches diffusion
  limit ~10⁹–10¹⁰ M⁻¹ s⁻¹ for perfect enzymes.
- Rate enhancement mechanisms: proximity and orientation, transition-
  state stabilization (strain/distortion, desolvation), general acid–base
  catalysis, covalent catalysis (serine protease acyl-enzyme intermediate,
  cysteine proteases, thiamine-dependent enzymes), metal ion catalysis
  (Zn²⁺ in carbonic anhydrase, Mg²⁺ in kinases), cofactor chemistry
  (NAD⁺, FAD, PLP, TPP, biotin, SAM).
- Enzyme kinetics beyond MM: cooperativity (Hill equation
  $v = V_{\max}[S]^n/(K_{1/2}^n+[S]^n)$), allosteric regulation,
  ping-pong bi-bi mechanisms, substrate inhibition, product inhibition.
- Detailed treatment in D031 (biochemistry) and D081 (enzymology).

## 8. Structure–property relationships in catalysis

- **Sabatier principle**: optimal binding strength of intermediates —
  too weak = no activation, too strong = site blocking. Manifested as
  volcano plots of activity vs descriptor (e.g., CO adsorption energy
  for CO oxidation; d-band center for metal surfaces; ligand bite
  angle/Tolman electronic parameter for homogeneous catalysts).
- **Ensemble vs ensemble effect**: reactions requiring specific
  ensembles of adjacent sites (e.g., methanation needs Ni ensembles;
  sulfur poisoning destroys ensembles — ensemble effect explains why
  dilute alloys can be more sulfur-resistant).
- **Ligand effects** (homogeneous): electron-donating/withdrawing
  phosphines tune metal electron density; bulky ligands control
  coordination number and selectivity (e.g., Buchwald–Hartwig ligand
  design).
- **Shape selectivity** (zeolites): pore size constraints reactant
  access and product egress; e.g., ZSM-5 (MFI topology, ~5.5 Å pores)
  selectively cracks larger alkanes to gasoline-range products while
  larger-pore zeolites give different product distributions. (Pore
  dimensions approximate; verify per zeolite type.)
- **Promoters**: small amounts of second component dramatically alter
  activity/selectivity (e.g., K promoter on Fe for NH₃ synthesis;
  Re promoter on Pt for naphtha reforming — order-of-magnitude
  effects; verify specific compositions).
- **Support effects**: metal-support interactions (SMSI — strong
  metal–support interaction, e.g., TiO₂ on Pt at high T), bifunctional
  catalysis (acid sites + metal sites cooperate).

### 8.1 Worked descriptor example: the Sabatier volcano

For CO oxidation, activity vs CO adsorption enthalpy forms a volcano:
metals that bind CO too weakly (e.g., bulk Au — CO barely activates) sit
on the left branch where the rate is limited by surface coverage; metals
that bind CO too strongly sit on the right branch where sites are
poisoned and O₂ cannot adsorb. Maximum activity occurs at intermediate
binding — for CO oxidation on Au, finely divided clusters (~2–3 nm,
order-of-magnitude; size optimum varies with support and conditions)
outperform both bulk Au and very small clusters. The same logic applied
to the **d-band center** of transition metals: a d-band center closer to
the Fermi level strengthens adsorbate binding; catalyst design then
amounts to tuning the descriptor (alloying, strain, ligand environment)
onto the volcano peak. For homogeneous catalysts the analogous tunables
are ligand electron richness (Tolman electronic parameter) and bite
angle — see D064 for asymmetric variants.

## 9. Characterization methods

### 9.1 Surface area and porosity

- **BET** N₂ adsorption at 77 K → surface area (m² g⁻¹). Typical
  values: activated carbon 500–1500, γ-Al₂O₃ 100–300, zeolites
  300–800, Pt/C catalysts 100–800 (metal surface area much smaller,
  measured by chemisorption). (Order-of-magnitude typical ranges.)
- **BJH/DFT pore size distribution** from adsorption isotherms.
- **Mercury porosimetry** for large pores.

### 9.2 Surface structure and composition

- **XRD**: bulk phase identification; cannot detect amorphous surface
  layers or small nanoparticles well.
- **TEM/HRTEM**: particle size, morphology, lattice fringes;
  aberration-corrected TEM resolves single atoms.
- **XPS/ESCA**: surface elemental composition and oxidation states
  (probing depth ~1–10 nm); chemical shifts diagnose species.
- **LEED/AES/STM**: ultrahigh-vacuum single-crystal surface structure;
  STM images individual atoms/molecules.
- **DRIFTS**: adsorbate vibrational spectra under reaction conditions
  (operando); identifies intermediates (e.g., formate, carbonate on Cu
  for CO₂ reduction).
- **TPD (temperature-programmed desorption)**: desorption energy →
  adsorption strength distribution; distinguishes site types.
- **TPR/TPO**: temperature-programmed reduction/oxidation → oxidation
  state and reducibility.
- **Chemisorption**: H₂ or CO pulse chemisorption measures metal
  dispersion (fraction of surface atoms): $D = H/M_{surf}/H/M_{total}$
  where H/M is H/M chemisorption ratio.
- **EXAFS/XANES**: local coordination environment and oxidation state
  under operando conditions.
- **Isotope labeling**: ¹³C, ²H, ¹⁸O tracing of mechanism (e.g.,
  distinguishes LH vs ER in hydrogenation).

### 9.3 Kinetic and operando methods

- **Steady-state kinetics**: rate vs P, T, conversion → rate law,
  apparent $E_a$, reaction orders.
- **Transient kinetics**: isotopic transients (SSITKA — steady-state
  isotopic transient kinetic analysis) identify rate-determining steps
  and surface intermediates.
- **Operando spectroscopy**: simultaneous reaction + characterization
  (XAS, IR, Raman, XRD under working conditions).
- **Microkinetic modeling**: elementary-step mechanism fitted to
  experimental rate data; identifies RDS and dominant pathways.

## 10. Catalyst preparation and engineering

- **Impregnation**: metal salt solution absorbed into support, then
  reduced/calcined.
- **Co-precipitation**: simultaneous precipitation of components.
- **Sol-gel**: alkoxide hydrolysis/condensation → homogeneous mixed
  oxides.
- **Atomic layer deposition (ALD)**: self-limiting monolayer growth —
  precise thickness control for ultrathin films and single-atom
  catalysts.
- **Electrodeposition/photodeposition**: metal deposition on supports.
- **Coking/fouling control**: regenerate by oxidation (burn off carbon)
  or solvent washing.
- **Pelletization/extrusion**: shaped catalysts for fixed-bed reactors;
  washcoat on monolith supports (automotive catalytic converters —
  Pd/Rh/Pt on cordierite honeycomb).
- **Green chemistry context**: catalysis is principle 9 of the 12
  principles of green chemistry — atom economy maximized by avoiding
  stoichiometric reagents.

## 11. Catalyst deactivation

- **Poisoning**: irreversible strong chemisorption of contaminants
  (S, Cl, Pb on Pt; As on Ag for ethylene oxide). Selective poisoning
  can improve selectivity.
- **Sintering**: particle growth by atomic migration/coalescence at high
  T → loss of surface area; mitigated by stabilizers (e.g., La₂O₃ on
  Ni/Al₂O₃ steam reforming catalysts).
- **Fouling/coking**: carbonaceous deposits block sites; common in
  hydrocarbon processing; regenerated by controlled oxidation.
- **Attrition**: mechanical breakdown in fluidized beds.
- **Oxidation/reduction state changes**: phase transformations under
  reaction atmosphere (e.g., spinel formation in three-way catalysts).
- **Vapor-solid reactions**: volatile species transport metal away
  (e.g., RuO₄ volatilization in some oxidations).

## 12. Industrial catalytic process case studies

The processes below are the largest-volume applications of catalysis on
earth. For each, the interest is in *which* elementary steps control
the rate, *which* promoter/support choices are mechanistically
motivated, and *what* deactivates the working catalyst.

### 12.1 Haber–Bosch ammonia synthesis

$\tfrac12\mathrm{N_2} + \tfrac32\mathrm{H_2} \rightleftharpoons
\mathrm{NH_3}$, $\Delta H^\circ \approx -92$ kJ mol⁻¹. $K_p$ falls
steeply with temperature, yet the reaction needs ~400–500 °C and
~150–300 atm (typical modern conditions; verify per plant) to proceed
at industrial rates — the defining thermodynamic–kinetic compromise of
the process: low T would maximize yield but makes N≡N activation too
slow.

- **Mechanism**: dissociative N₂ adsorption on Fe is the crucial step.
  The **Horiuti–Polanyi mechanism** proposes stepwise hydrogenation:
  N₂ adsorbs and dissociates on adjacent Fe sites → adsorbed N atoms;
  successive H additions give NH, NH₂, NH₃. Rate is approximately
  first order in N₂ pressure and inhibited by NH₃ (product adsorption
  blocks sites) — consistent with dissociative adsorption being
  rate-determining (detailed Temkin-type rate expressions in the
  literature).
- **Catalyst**: magnetite (Fe₃O₄) reduced in situ to α-Fe with
  promoters: **Al₂O₃** (structural, prevents sintering), **K₂O/CaO**
  (electronic — alkali donors weaken N binding toward the Sabatier
  optimum; unmodified Fe binds N too strongly), sometimes SiO₂. A
  textbook volcano-plot case (§8.1).
- **Reactor engineering**: adiabatic beds with interstage cooling; the
  exotherm self-heats the bed (kinetically beneficial, hazardous if
  runaway — the Semenov analysis of D026 §6.6 applies). Waste heat is
  recovered for the upstream steam reforming.
- **Deactivation**: sulfur/chlorine poisoning, carbon deposition, and
  thermal sintering over years; regeneration is limited — catalyst is
  typically replaced on multi-year cycles.

### 12.2 Contact process: SO₂ → SO₃

$\tfrac12\mathrm{O_2} + \mathrm{SO_2} \rightleftharpoons \mathrm{SO_3}$,
$\Delta H^\circ \approx -99$ kJ mol⁻¹. Thermodynamic optimum is low T
and high P, but kinetics requires ~400–450 °C — again Sabatier, now on
V₂O₅.

- **Mechanism**: Mars–van Krevelen (§5.3) — adsorbed SO₂ reacts with
  lattice oxygen of V₂O₅ to give adsorbed SO₃ and a reduced V(IV)
  surface; gas-phase O₂ reoxidizes it in a fast second step. Rate is
  nearly zero order in O₂ at high conversion and shows product
  inhibition by SO₃.
- **Catalyst**: V₂O₅ (~6–10 wt%) on porous silica/diatomaceous earth
  with alkali promoters (K₂SO₄, Cs₂SO₄ — several-fold activity gain by
  modifying V=O site acidity; optimal alkali/V ratio is a classic
  promoter-optimization problem).
- **Heat integration**: 4–5 adiabatic beds with interstage cooling and
  SO₃ absorption between beds; per-pass conversion is equilibrium-
  limited (~97% with recycle) — a thermodynamic ceiling, not a
  kinetic one.
- **Deactivation**: minor relative to the equilibrium constraint;
  V₂O₅ volatilization as oxysulfate complexes and over-oxidation are
  the known side issues.

### 12.3 Fluid catalytic cracking (FCC)

FCC converts vacuum gas oil into gasoline-range olefins and aromatics —
the largest-volume catalytic process by feed throughput.

- **Catalyst**: zeolite **USY/REY** (rare-earth-exchanged ultrastable Y,
  FAU topology, ~7.4 Å pores) in a silica–alumina matrix, plus ZSM-5
  additive for secondary cracking.
- **Mechanism**: **bifunctional** — Brønsted acid sites protonate
  alkanes to carbocations; β-scission cracks C–C bonds; hydride
  transfer and isomerization reshape the product slate. The
  carbocation chemistry is the same family as E1 mechanisms
  (D027 §6.2) occurring inside zeolite pores.
- **Shape selectivity** (§8): only molecules small enough to enter the
  pores react intracrystallinely; product molecules must escape before
  over-cracking; the product distribution is set by pore-mouth +
  intracrystalline reactions — molecular-sieve selectivity in
  industrial form.
- **Deactivation**: coke deposition blocks acid sites within minutes;
  the process is *designed* around it — catalyst is fluidized,
  contacted ~5 s, then regenerated in a riser by burning coke with
  air. Deactivation/regeneration is the operating mode, not a failure.

### 12.4 Methanol synthesis

$\tfrac12\mathrm{CO_2} + \tfrac32\mathrm{H_2} \rightleftharpoons
\mathrm{CH_3OH} + \mathrm{H_2O}$ and the CO route, ~50–100 atm,
200–280 °C.

- **Catalyst**: Cu/ZnO/Al₂O₃ — Cu is the active phase dispersed on
  ZnO (partially reduced under reaction conditions; whether ZnO is
  structural promoter, electronic modifier, or hydrogen spillover
  source is debated — honest flag).
- **Mechanism**: adsorbed CO/CO₂ hydrogenation through formate and
  methoxy intermediates (HCOO*, CH₃O* seen by operando IR); the RDS
  is debated between H₂ dissociation on Cu and hydrogenation of
  adsorbed CO₂/formate — an open question in the literature.
- **Selectivity**: methanol vs methane vs higher alcohols vs CO
  (reverse water–gas shift); Cu uniquely gives methanol because it
  binds CO weakly enough to avoid methanation yet strongly enough to
  hydrogenate — Sabatier again.
- **Deactivation**: sulfur poisoning is severe; sintering above
  ~280 °C.

### 12.5 Selective catalytic reduction of NOx (SCR)

Power-plant and diesel exhaust: NOx + NH₃ → N₂ + H₂O (simplified) on
vanadia or Cu-zeolite catalysts at ~200–450 °C.

- **Mechanism**: adsorbed NH₃ on V⁵⁺–OH Brønsted sites or Cu²⁺ Lewis
  sites is activated; NO/NO₂ oxidizes it stepwise through nitrosamide/
  hyponitrite-type intermediates to N₂ + H₂O. Operando IR/XAS detect
  adsorbed NH₃, NH₄⁺, nitrite/nitrate under working conditions.
- **Catalysts**: V₂O₅–WO₃/TiO₂ for high-temperature flue gas;
  Cu-zeolites (Cu-SSZ-13, Cu-SAPO-34) for mobile diesel where
  hydrothermal stability and low-T activity are required — Cu sites
  survive exhaust aging that destroys V₂O₅/TiO₂.
- **Deactivation**: alkali poisoning (K/Na from fuel ash blocks acid
  sites), ammonium bisulfate fouling at low T, sintering.
- **Selectivity**: excess NH₃ causes slip or N₂O formation; dosing is
  a stoichiometric control problem as much as a catalytic one.

### 12.6 Hydrodesulfurization (HDS)

Removal of sulfur from petroleum fractions: organosulfur + H₂ →
hydrocarbon + H₂S.

- **Catalyst**: CoMo/Al₂O₃ or NiMo/Al₂O₃ — the active phase is
  **CoMoS/NiMoS**: MoS₂-like slabs with promoter atoms at edge sites;
  sulfur vacancies activate H₂ and adsorb the organosulfur compound.
- **Structure sensitivity**: activity tracks MoS₂ edge-site density —
  a rare industrial case where edge-vs-basal-plane site counting
  directly predicts activity.
- **Deep HDS**: 4,6-dimethyldibenzothiophene is the hardest sulfur
  compound (sterically hindered); the catalyst must hydrogenolyze
  C–S *and* pre-saturate the aromatic ring — this single molecule
  drives catalyst design for ultra-low-sulfur diesel.
- **Deactivation**: coke, metal deposition (Ni/V porphyrins from
  crude), H₂S inhibition.

### 12.7 Fischer–Tropsch synthesis

Syngas (CO + H₂) → hydrocarbons + H₂O on Fe or Co.

- **Mechanism**: CO dissociates on the metal; adsorbed C/CHx species
  build chains. The carbide-vs-CO-insertion mechanistic debate is a
  longstanding literature controversy — flagged honestly.
- **Catalysts**: Fe (cheap, olefin-rich, WGS-active) vs Co (stable,
  wax-selective); promoters (K → olefins; Cu/Mn structural).
- **Selectivity**: Anderson–Schulz–Flory distribution — chain length
  set by growth/termination rate ratio; diesel-range product needs
  wax-selective conditions or post-processing.
- **Deactivation**: carbon deposition on Fe is severe; wax fouling
  requires periodic solvent washing.

### 12.8 Olefin polymerization: Ziegler–Natta and metallocenes

$n/2\,\mathrm{CH_2{=}CHR} \to [-\mathrm{CH_2}\text{-}\mathrm{CH}
(\mathrm{R})-]_n$ — the most successful catalysis invention of the
20th century (~200 Mt/yr polyolefins).

- **Ziegler–Natta**: TiCl₄/MgCl₂ + AlEt₃; **Cossee mechanism** —
  monomer coordinates to a vacant site on the Ti–C bond, 1,2-insertion
  extends the chain; chain transfer to AlEt₃ or β-H elimination
  regenerates the active species. Isotactic polypropylene arises from
  the chiral Cl arrangement on the TiCl₃ surface — stereochemistry
  encoded in the crystal lattice.
- **Metallocenes**: Cp₂ZrCl₂/MAO — well-defined single-site
  homogeneous analogs; ligand design (bridged metallocenes, C₂-
  symmetric → isotactic, Cs-symmetric → syndiotactic) gives rational
  control of tacticity — the cleanest example of ligand stereochemistry
  → polymer microstructure.
- **Deactivation**: residual Cl/Al scavenging; thermal stability limits
  processing temperature; H₂ chain-transfer controls MW.

### 12.9 Asymmetric hydrogenation (homogeneous case study)

BINAP-Ru or DIPAMP-Rh for enantioselective C=C/C=O hydrogenation.

- **Mechanism** (BINAP-Ru): Ru cycles through oxidation states via
  heterolytic H₂ cleavage (Ru(II) dihydride ↔ Ru(IV) tetrahydride);
  the chiral diphosphine presents one enantioface to the hydride.
  >99% ee corresponds to a single favored TS by
  $\Delta\Delta G^\ddagger \approx RT\ln(99) \approx 11.4$ kJ mol⁻¹.
- **Industrial landmark**: Knowles' DIPAMP-Rh L-DOPA process (first
  industrial asymmetric hydrogenation); Noyori's BINAP-Ru
  (Nobel 2001 with Knowles and Sharpless).
- **Trade-off**: exquisite selectivity but homogeneous separation
  cost; immobilized variants suffer leaching/mass transfer — why
  large-volume asymmetric processes often prefer resolution or
  biocatalysis.

### 12.10 Automotive three-way catalyst

Pt/Rh/Pd on cordierite monolith washcoat (γ-Al₂O₃ + CeO₂–ZrO₂
oxygen-storage components):

- **Three simultaneous reactions**: CO/HC oxidation + NOx reduction
  on the same washcoat at ~400–800 °C.
- **Oxygen storage**: CeO₂/ZrO₂ stores/releases O₂ via Ce⁴⁺/Ce³⁺,
  buffering local O₂ fluctuations — an interfacial reservoir function.
- **Ensemble-specific sites**: Rh is the NOx specialist (dissociates
  NO), Pt/Pd handle oxidation — metals are not interchangeable; the
  clearest industrial example of ensemble-specific site function.
- **Deactivation**: PGM sintering above ~800 °C, P/S poisoning from
  fuel/oil, washcoat aging.

### 12.11 Ostwald process: NH₃ → NO → HNO₃

The first industrial heterogeneous catalyst at scale (Pt gauze, 1902):

$$4\,\mathrm{NH_3} + 5\,\mathrm{O_2} \to 4\,\mathrm{NO} + 6\,\mathrm{H_2O}$$

- **Catalyst**: Pt–Rh gauze (~90/10) woven into screens; the gauze
  geometry maximizes surface area and gas contact at ~850–900 °C.
- **Mechanism**: NH₃ adsorbs and dehydrogenates stepwise on Pt to
  NH₂/NH adatoms; reaction with adsorbed O proceeds through
  nitrosamide intermediates to NO. Rate is first order in NH₃ at low
  conversion, inhibited by products at high conversion — consistent
  with NH₃ activation being rate-determining.
- **Selectivity problem**: NH₃ can over-oxidize to N₂ (undesired) or
  reduce NO back; the ~96–98% NO selectivity of optimized gauzes is a
  kinetic competition between NO desorption and further surface
  reaction — the classic example of *desorption-limited selectivity*
  (§5 step 6: if NO desorbs before further reaction, selectivity is
  high).
- **Deactivation**: Pt loss by volatile PtO₂ at high T and by Pt
  alloying with reactor steel; gauze is periodically replaced — a
  rare industrial catalyst consumed by design (Pt recovery recycles
  most of the metal).

### 12.12 Catalytic reforming of naphtha

Conversion of C₆–C₁₂ paraffins/naphthenes into high-octane aromatics
and branched paraffins for gasoline:

- **Catalyst**: Pt or Pt–Re (0.3–0.6 wt% Pt) on chlorinated γ-Al₂O₃ —
  the classic **bifunctional** catalyst: metal sites (Pt) do
  dehydrogenation/hydrogenation, acid sites (chlorinated alumina)
  do isomerization and cyclization. Re promoter suppresses coke
  formation and sintering.
- **Chemistry**: n-heptane → isoheptanes (acid-catalyzed skeletal
  rearrangement) → toluene (dehydrogenation/cyclization on Pt);
  aromatics give the high research octane numbers.
- **Kinetic coupling**: the two site types must cooperate — molecules
  spill over between metal and acid sites (spillover, §5.4); the
  balance of metal/acid activity sets the product slate, which is why
  catalyst "acidity" is tuned by chloride content.
- **Deactivation**: coke is severe (aromatic feeds); periodic
  regeneration by burning coke; Pt sintering at high T.

### 12.13 Ethylene epoxidation on silver

$\mathrm{C_2H_4 + \tfrac12 O_2 \to C_2H_4O}$ — the smallest-molecule
heterogeneous oxidation, on Ag:

- **Mechanism**: O₂ dissociatively adsorbs on Ag; ethylene co-adsorbs;
  surface reaction proceeds through an oxametallacycle or via
  atomic-O insertion — the detailed mechanism (epoxide-forming
  transition state vs oxametallacycle intermediate) has been debated
  for decades and remains an active operando-spectroscopy question
  (honest flag).
- **Promoters**: Cs, Re, S are added in ppm–% levels; they tune the
  balance between epoxidation and total oxidation to CO₂ — the
  classic promoter-as-selectivity-agent case (§3.3 turnover +
  selectivity trade-off).
- **Deactivation**: chlorine-containing feedstocks poison Ag
  irreversibly; hot spots cause sintering — reactor design (cooling
  tubes) is as important as catalyst choice.
- **Significance**: ethylene oxide is a ~20 Mt/yr intermediate for
  ethylene glycol, surfactants, and sterilants — a niche product that
  became a pillar of the chemical industry because Ag epoxidation
  works where no other catalyst does.

### 12.14 Deacon process: HCl oxidation

$4\,\mathrm{HCl} + \mathrm{O_2} \to 2\,\mathrm{Cl_2} + 2\,\mathrm{H_2O}$,
on CuCl₂ — the textbook Mars–van Krevelen (§5.3) industrial case:

- **Mechanism**: CuCl₂ oxidizes HCl to Cl₂ while being reduced to CuCl;
  gas-phase O₂ reoxidizes CuCl back to CuCl₂. The two half-reactions
  are spatially separated in a fluidized bed — oxidation zone and
  chlorination zone — which is why the process uses *two* reactor
  sections or a circulating bed.
- **Equilibrium problem**: the reaction is thermodynamically
  unfavorable at low T and high Cl₂ pressure — equilibrium conversion
  is only ~80% per pass even at ~400–450 °C; recycle of unreacted HCl
  is essential. The catalyst's job is to approach the equilibrium
  ceiling fast enough for throughput.
- **Deactivation**: CuCl₂ volatilization as CuCl at high T and
  sintering; the process is being displaced by electrochemical and
  oxychlorination routes in some plants — an example of catalysis
  competing with electrochemistry (D028) on cost and energy grounds.

### 12.15 Wacker process: ethylene → acetaldehyde (homogeneous)

The archetypal homogeneous industrial redox catalyst:

$$\mathrm{C_2H_4 + \tfrac12 O_2 \to CH_3CHO}$$

- **Catalyst**: PdCl₂/CuCl₂ in aqueous solution. Pd(II) coordinates
  ethylene and water, then hydroxypalladation inserts OH across the
  C=C; β-hydride elimination gives acetaldehyde and Pd(0). The
  critical step — reoxidation of Pd(0) back to Pd(II) — is done by
  Cu(II), which is itself reoxidized by O₂ (a two-metal redox relay:
  Pd catalyzes the organic chemistry, Cu catalyzes the reoxidation).
- **Mechanistic elegance**: the catalyst is never consumed (Pd cycles
  oxidation states +2/0, Cu cycles +2/+1); this is homogeneous
  catalysis at its purest — every intermediate observable by
  spectroscopy, mechanism confirmed by isotope labeling and kinetics.
- **Deactivation**: Pd precipitation as metal (Pd black) when Cu(II)
  reoxidation is too slow; chloride concentration is a critical
  variable (high [Cl⁻] stabilizes Pd(II) chloro complexes but slows
  nucleophilic attack).
- **Legacy**: the Wacker chemistry is the conceptual ancestor of
  modern Pd-catalyzed oxidation chemistry (Wacker-type allylic
  oxidations, Tsuji–Trost allylation chemistry) — homogeneous
  catalysis providing the mechanistic vocabulary that heterogeneous
  systems later borrowed.

### 12.16 High-pressure LDPE: radical polymerization catalysis

Low-density polyethylene is made by free-radical polymerization at
~1000–3000 atm and ~150–300 °C with peroxide initiators — a
"catalytic" process where the initiator is consumed but the radical
chain propagates through thousands of monomer additions per radical:

- **Mechanism**: peroxide initiator → two alkoxy radicals
  (initiation); radical adds to ethylene (propagation, ~10³–10⁴
  additions per chain); termination by combination or disproportionation
  (D027 §6.6). The high pressure is needed because propagation has a
  negative activation volume (bimolecular addition) and to keep
  ethylene dense enough for practical rates — a rare case where
  *pressure itself* is the catalytic variable.
- **Selectivity**: short-chain branching arises from intramolecular
  chain transfer (backbiting) — the mechanism of branching is
  literally the same radical chemistry as D027 §6.6, giving LDPE its
  characteristic low crystallinity.
- **Initiator vs catalyst**: strictly, peroxides are *initiators* (not
  catalysts) because they are consumed; the "catalytic" aspect is the
  chain mechanism itself — each radical performs thousands of
  turnovers before termination. TON is enormous (~10³–10⁴ monomer
  units per radical) but the initiator is single-use, distinguishing
  this from true catalytic cycles.
- **Safety-relevant kinetics**: runaway polymerization is a classic
  thermal-explosion hazard (§6.6, D026) — concentrated monomer +
  initiator + heat can accelerate catastrophically; industrial
  practice uses inhibitors (oxygen, hydroquinone), emergency
  quench systems, and strict temperature control. This is the
  canonical example taught in process-safety courses (D071, D093).

### 12.17 Comparative summary of the industrial case studies

| Process | Catalyst class | Key mechanism | Dominant deactivation |
|---------|---------------|---------------|----------------------|
| Haber–Bosch | Fe + alkali/alumina promoters | Horiuti–Polanyi dissociative N₂ | S/Cl poisoning, sintering |
| Contact | V₂O₅/alkali on silica | Mars–van Krevelen | V volatilization |
| FCC | USY zeolite + ZSM-5 | Carbocation β-scission | Coke (designed-in regeneration) |
| Methanol | Cu/ZnO/Al₂O₃ | Formate/methoxy hydrogenation | S poisoning, sintering |
| SCR | V₂O₅-WO₃/TiO₂ or Cu-zeolite | NH₃ activation + NO oxidation | Alkali poisoning |
| HDS | CoMoS/NiMoS edge sites | C–S hydrogenolysis | Coke, metal deposition |
| Fischer–Tropsch | Fe or Co | Carbide/CO-insertion chain growth | Carbon deposition, wax |
| Polyolefins | TiCl₃/MgCl₂ or metallocene | Cossee 1,2-insertion | Residue scavenging |
| Asym. hydrogenation | Ru/BINAP, Rh/DIPAMP | Chiral-pocket hydride delivery | Catalyst separation |
| TWC | Pt/Rh/Pd on cordierite | Ensemble-specific redox sites | Sintering, P/S poisoning |
| Ostwald NO | Pt–Rh gauze | NH₃ dehydrogenation + O insertion | Pt volatilization/alloying |
| Reforming | Pt–Re/Cl-Al₂O₃ | Bifunctional metal+acid | Coke, sintering |
| Ethylene epoxidation | Ag + Cs/Re/S | O₂ dissociation + C₂H₄ co-adsorption | Cl poisoning |
| Deacon | CuCl₂ fluidized bed | MvK redox shuttle | Volatilization |
| Wacker | PdCl₂/CuCl₂ homogeneous | Pd(II)/Pd(0) + Cu(II)/Cu(I) relay | Pd precipitation |
| LDPE | Peroxide initiators | Radical chain polymerization | Thermal runaway (safety) |

Reading the table column-wise reveals the design logic of industrial
catalysis: every process pairs a *rate-controlling elementary step*
with a *deactivation mode* that dictates reactor configuration
(fluidized bed for FCC regeneration, fixed bed with interstage cooling
for exothermic reactions, homogeneous recycle for Wacker-type
systems). The catalyst is never optimized for activity alone —
activity, selectivity, stability, and separability are jointly
constrained, which is why industrial catalysts look the way they do.

### 12.18 Ammonia synthesis: the equilibrium ceiling and recycle design

Haber–Bosch is equilibrium-limited, so reactor design starts from
$K_p$ for $\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$. Taking
$K_p(500\ ^\circ\mathrm{C}) \approx 3\times10^{-5}$ bar⁻² (approximate
literature value; $K_p$ falls steeply with T because ΔH° ≈ −92 kJ
mol⁻¹), feed 1 N₂ : 3 H₂, total P = 200 bar, extent ξ per 1 mol N₂
feed: total moles = 4 − 2ξ, mole fractions
$y_{NH_3} = 2\xi/(4-2\xi)$, $y_{N_2} = (1-\xi)/(4-2\xi)$,
$y_{H_2} = 3(1-\xi)/(4-2\xi)$.

Try ξ = 0.35: $y_{NH_3} = 0.212$, $y_{N_2} = 0.197$, $y_{H_2} = 0.591$
→ $p_{NH_3} = 42.4$, $p_{N_2} = 39.4$, $p_{H_2} = 118.2$ bar →
$K_p = 42.4^2/(39.4 \times 118.2^3) \approx 2.8\times10^{-5}$ bar⁻² ≈
target. **Single-pass N₂ conversion ≈ 35%, outlet ≈ 21 mol% NH₃.**

Design consequences, all visible in real plants (§12.1):

- Only ~35% converts per pass → the unreacted ~65% must be recycled,
  which is why the loop contains a separator (refrigerated NH₃
  liquefaction) and why compressor power dominates plant energy use.
- Thermodynamics favors low T/high P; kinetics requires high T for
  Fe catalyst activity — the operating point (~400–500 °C, 150–300
  bar) is the compromise. Lowering to 400 °C raises equilibrium yield
  but halves the rate; the catalyst's job is to make the compromise
  tolerable.
- Real feeds contain ~1–2% inerts (Ar from air-derived H₂, CH₄ slip),
  which dilute $p_{N_2}$/$p_{H_2}$ and lower the achievable yield —
  another reason recycle purity matters.

### 12.19 Water–gas shift and preferential oxidation (PROX)

**WGS**: $\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}$,
ΔH° ≈ −41 kJ mol⁻¹ — exothermic, so low T favors conversion but slows
kinetics; industrial practice uses two stages (high-T Fe/Cr shift at
~350 °C, then low-T Cu/ZnO/Al₂O₃ at ~200 °C) with interstage cooling —
the classic equilibrium-vs-rate compromise again. Equilibrium constant
$K(200\ ^\circ\mathrm{C}) \approx \exp(41000/(8.314\times473))
\approx 4\times10^4$, so thermodynamics is not limiting; the catalyst
kinetics are.

**PROX** (preferential oxidation of CO in H₂-rich syngas for PEMFC
feed, D073/D074): feed ~1–2% CO in ~40–60% H₂ with a slight O₂ excess
(O₂/CO ≈ 1.05–1.2). Two competing oxidations compete for adsorbed O₂:

$$\mathrm{2CO + O_2 \rightarrow 2CO_2} \quad (\text{wanted})$$
$$\mathrm{2H_2 + O_2 \rightarrow 2H_2O} \quad (\text{H}_2\text{ loss})$$

Selectivity is a surface-chemistry problem: on Au/CeO₂ the CO oxidation
proceeds via CO adsorbed on Au reacting with lattice oxygen spilled
from ceria (a Mars–van Krevelen variant, §5.3), while H₂ oxidation
requires O₂ dissociation on metallic sites — choosing a support/metal
combination where CO activation is facile but H₂ activation is
suppressed gives >99% CO conversion with <1% H₂ loss. The economic
constraint is stark: every 1% of H₂ burned is ~1% of fuel value lost,
so PROX catalysts are optimized for *selectivity*, not activity —
the inverse priority of most of §12.

### 12.20 Sintering and deactivation: a quantitative Arrhenius treatment

Supported catalysts lose surface area by particle sintering — surface
diffusion, vapor transport, or Ostwald ripening. For surface-diffusion
coarsening the cubic law applies:

$$d^3 - d_0^3 = K t, \qquad K = K_0 e^{-Q/RT}$$

**Worked example.** γ-Al₂O₃-supported catalyst, $d_0 = 5$ nm,
$Q \approx 200$ kJ mol⁻¹ (typical for surface-diffusion sintering;
order-of-magnitude). At 800 °C (1073 K), suppose 100 h gives
$d = 20$ nm → $K_{800} = (20^3 - 5^3)/100 = (8000-125)/100 =
78.8$ nm³ h⁻¹.

At 600 °C (873 K), same $K_0$:
$K_{600}/K_{800} = \exp[-(Q/R)(1/873 - 1/1073)] =
\exp[-24055 \times (1.1455-0.9320)\times10^{-3}] =
\exp[-24055 \times 2.135\times10^{-4}] = e^{-5.14} = 0.0059$

→ $K_{600} = 0.46$ nm³ h⁻¹ → after the same 100 h,
$d^3 = 125 + 46 = 171$ → $d = 5.5$ nm: **essentially no sintering**.

Two lessons: (i) sintering is brutally temperature-sensitive — 200 °C
of headroom changes the rate by ~170×, which is why regeneration is
run as hot as the support tolerates but no hotter; (ii) surface area
scales as $1/d$, so the 800 °C treatment cost a factor of 4 in area
(and roughly 4× in active-site count for structure-insensitive
reactions) — deactivation is not just "fouling," it is geometry.
This Arrhenius deactivation budget is exactly what §11 asks engineers
to model when setting catalyst lifetime and regeneration cycles.

### 12.21 Langmuir–Hinshelwood kinetics: the rate maximum in numbers

For a bimolecular LH reaction $\mathrm{A + B \rightarrow P}$ with both
reactants adsorbed:

$$r = \frac{k K_A P_A K_B P_B}{(1 + K_A P_A + K_B P_B)^2}$$

At fixed $P_B$, $r$ vs $P_A$ is not monotonic — it passes through a
maximum (the Sabatier volcano in kinetic form, §8.1). Worked numbers:
$K_A = 2.0$ bar⁻¹, $K_B = 1.0$ bar⁻¹, $P_B = 1.0$ bar, $k = 1$ (units
chosen for clarity). Then
$r \propto x/(2 + x)^2$ with $x = K_A P_A$:

$$\frac{d}{dx}\left[\frac{x}{(2+x)^2}\right] =
\frac{(2+x)^2 - 2x(2+x)}{(2+x)^4} = \frac{2 - x}{(2+x)^3} = 0
\Rightarrow x = 2$$

So maximum rate at $K_A P_A = 2$ → $P_A = 1.0$ bar: beyond this,
increasing A pressure *lowers* the rate because A saturates the surface
and crowds out B (denominator grows faster than numerator). At
$P_A = 1$ bar: $r_{max} \propto 2/16 = 0.125$; at $P_A = 4$ bar
($x=8$): $r \propto 8/100 = 0.080$ — 36% lower despite 4× more reactant.

This single equation explains three industrial behaviors at once: why
syngas processes run at intermediate, not maximal, partial pressures;
why promoters that *weaken* A adsorption (e.g., alkali on Fe for NH₃,
which lowers N₂ binding) can increase rate; and why the Sabatier
descriptor (§8.1) is not a metaphor but a fitted version of exactly
this coverage competition.

### 12.22 Particle size and dispersion: structure sensitivity in numbers

For spherical particles of diameter $d$, the fraction of atoms in the
surface monolayer is approximately $f_{surf} \approx 4\delta/d$ with
monolayer thickness $\delta \approx 0.2$ nm for metals:

- $d = 3$ nm → $f \approx 0.27$; $d = 10$ nm → $f \approx 0.08$;
  $d = 50$ nm → $f \approx 0.016$.

Per gram of metal, the 3 nm catalyst exposes ~3.4× more surface atoms
than the 10 nm one. **If TOF per surface site were constant**,
smaller particles would always win — but TOF is structure-sensitive:
ammonia synthesis on Fe requires B5 ensembles (steps/defects spanning
several atoms, §12.1), which are rarer on very small particles, so
rate *per surface atom* falls as $d$ shrinks below ~5 nm; the optimum
balances $f_{surf}$ against ensemble probability — a non-monotonic
size effect. For CO oxidation on Pt the opposite holds: the reaction
needs only isolated sites and rate per site *rises* on small particles
(perimeter/edge sites bind O₂ more weakly — Sabatier again). The
practical rule: report TOF per surface atom (from chemisorption
uptake, §9.1), never per gram, and always state particle size — the
two numbers differ by the $4\delta/d$ factor and disagree about which
catalyst is "better."

### 12.23 Site counting: from BET area to mol of active sites

TOF calculations (§3.3–3.4) require knowing how many sites exist. For a
supported metal catalyst:

$$n_{sites} = \frac{S_{BET} \times D \times w}{\sigma_{site}}$$

with BET area $S_{BET}$ (m² g⁻¹ catalyst), metal mass fraction $w$,
dispersion $D$ (fraction of metal atoms surface-exposed), and atomic
cross-section $\sigma_{site}$ (m² atom⁻¹).

**Worked example.** Pt/Al₂O₃: $S_{BET} = 100$ m² g⁻¹ catalyst; Pt
loading 1 wt% ($w = 0.01$), dispersion $D = 0.30$; Pt atomic
cross-section $\sigma \approx 8.9\times10^{-20}$ m² atom⁻¹
(literature value for Pt(111)-like surfaces).

- Pt mass per g catalyst = 0.01 g → moles Pt $= 0.01/195.08 =
  5.13\times10^{-5}$ mol → total Pt atoms $= 3.09\times10^{19}$.
- Surface Pt atoms $= 0.30 \times 3.09\times10^{19} =
  9.3\times10^{18}$ per g catalyst.
- Geometric check: surface Pt area $= 9.3\times10^{18} \times
  8.9\times10^{-20} = 0.83$ m² per g catalyst — i.e., ~0.8% of the
  100 m² g⁻¹ support area is Pt, consistent with 1 wt% well-dispersed
  metal.
- Moles of surface sites $= 9.3\times10^{18}/6.022\times10^{23} =
  1.54\times10^{-5}$ mol g⁻¹.

If the measured rate is $r = 15.4\ \mu$mol g⁻¹ s⁻¹, then
$\mathrm{TOF} = 15.4/15.4 = 1.0$ s⁻¹ — one turnover per site per
second on average. This chain (BET → dispersion → site count → TOF)
is the bookkeeping behind every TOF table in the catalysis literature;
skip any link and the "activity" numbers are incomparable across
catalysts with different loadings and dispersions.

### 12.24 Arrhenius temperature dependence of TOF: apparent activation energy

TOF inherits Arrhenius behavior from the rate-determining step(s):
$\mathrm{TOF} = A e^{-E_a/RT}$. A useful rule of thumb for
high-temperature catalysis: the rate roughly **doubles every 80–100 K**.
Derivation: the doubling interval
$\Delta T = \ln 2 \cdot RT^2/E_a$; for $E_a = 80$ kJ mol⁻¹ at
T = 1073 K (800 °C), $\Delta T = 0.693 \times 8.314 \times
1073^2/80000 \approx 83$ K.

**Worked comparison** — same catalyst at 700 °C vs 800 °C, $E_a =
80$ kJ mol⁻¹: rate ratio
$= \exp[(80000/8.314)(1/973 - 1/1073)] = \exp[9623 \times 2.135
\times10^{-4}] = e^{2.05} = 7.8$ — an 80 K increase gives nearly an
order-of-magnitude gain. This is why industrial reactors run as hot
as catalyst stability allows (§12.20 sintering trade-off): every
degree of temperature is worth ~9% more rate near 800 °C, and the
heat-integration/recycle design of §12.1–12.5 exists to capture that
exponential while managing the exponential decay of catalyst
lifetime. Apparent $E_a$ values well below the intrinsic barrier
(typically measured 40–120 kJ mol⁻¹ depending on regime) signal
diffusion or adsorption limitations rather than the chemical step
itself — diagnostic value in its own right.

### 12.25 Turnover number vs turnover frequency: lifetime bookkeeping

TON and TOF answer different questions (§3.3): TOF is the *rate*
(molecules converted per site per second); TON is the *cumulative*
count over the catalyst's life (molecules per site). They are linked
by the deactivation profile: $\mathrm{TON}_{total} = \int_0^{t_{life}}
\mathrm{TOF}(t)\,dt$.

**Worked example.** A fixed-bed catalyst with 5.13×10⁻⁴ mol Pt sites
(from §12.23 bookkeeping) runs for one year at average TOF = 1.0
s⁻¹:

- Product formed $= 5.13\times10^{-4}$ mol sites $\times 1.0$
  s⁻¹ $\times 3.156\times10^7$ s = 1.62×10⁴ mol product.
- $\mathrm{TON} = 1.62\times10^4/5.13\times10^{-4} = 3.2\times10^7$
  turnovers per site over the year.
- For a plant making 100,000 t yr⁻¹ NH₃ ($1.76\times10^9$ mol), the
  required active-site inventory is $1.76\times10^9/(3.2\times10^7)
  = 55$ mol of sites — the link between molecular TOF and industrial
  catalyst inventory that reactor designers actually use.

The deactivation-aware version matters: if TOF decays exponentially,
$\mathrm{TOF}(t) = \mathrm{TOF}_0 e^{-t/\tau}$, then
$\mathrm{TON}_{\infty} = \mathrm{TOF}_0 \tau$ — total productivity is
set by the *initial* TOF times the *deactivation time constant*, not by
the instantaneous rate at mid-life. This is why §11's deactivation
kinetics and §3.3's TOF definitions must be read together: a catalyst
with half the TOF but twice the lifetime delivers the same TON.

### 12.26 Poisoning arithmetic: site blocking vs throughput

Catalyst poisons (S, Cl, P, Pb, Hg — §11) act by occupying sites; the
quantitative question is whether poison throughput exceeds site count
over the catalyst lifetime.

**Worked example.** Fixed-bed hydrogenation catalyst with
$1.5\times10^{-5}$ mol surface sites per gram (§12.23 numbers). Feed
gas contains 0.5 ppm H₂S by volume; total gas throughput over the
catalyst lifetime is $2.0\times10^{6}$ mol. Poison delivered:
$0.5\times10^{-6} \times 2.0\times10^6 = 1.0$ mol H₂S — versus
$1.5\times10^{-5}$ mol sites per gram: **one mole of poison per gram
of catalyst would block every site ~67,000 times over**. Even at
0.5 ppm, cumulative sulfur exposure vastly exceeds site inventory —
which is why poison *removal* (ZnO guard beds, hydrodesulfurization
upstream of the reactor) is standard practice rather than relying on
catalyst tolerance. The design calculation is simply:
$\text{poison capacity} = n_{sites} \times \text{tolerance per site}$
versus $\text{poison throughput} = C_{poison} \times \text{total feed}$;
whichever is smaller wins, and in practice poison throughput is almost
always the binding constraint.

## 13. Applications

- **Petroleum refining** (D072): fluid catalytic cracking (FCC — zeolite
  catalysts), hydrodesulfurization (CoMo/Al₂O₃), catalytic reforming
  (Pt-Re/Al₂O₃), hydrotreating.
- **Heterogeneous catalysis**: Haber–Bosch NH₃ synthesis (Fe/K₂O/
  Al₂O₃/SiO₂ promoters, ~400–500 °C, ~150–300 atm — verify conditions),
  Contact process SO₃ (V₂O₅), Ostwald NO (Pt-Rh gauze), methanol
  synthesis (Cu/ZnO/Al₂O₃), selective catalytic reduction of NOx
  (SCR, NH₃ on V₂O₅-WO₃/TiO₂ or Cu-zeolite).
- **Homogeneous catalysis**: fine chemical synthesis, asymmetric
  hydrogenation (pharma), olefin metathesis (polymers, pharmaceuticals),
  cross-coupling (medicinal chemistry — Suzuki, Heck dominate).
- **Enzymatic**: industrial biocatalysis — glucose isomerase for HFCS,
  lipases for biodiesel, transaminases for chiral amines.
- **Electrocatalysis**: HER/OER/ORR catalysts for water splitting and
  fuel cells (D073, D074); CO₂ reduction electrocatalysts.
- **Environmental**: automotive three-way catalysts (TWC — oxidizes CO/
  HC, reduces NOx over Pt/Rh/Pd), photocatalytic air/water purification.

## 14. Safety

- Many catalysts are pyrophoric (Raney Ni, supported noble metals) or
  contain toxic metals (Pt-group, Pd, Ni carbonyl intermediates);
  handle under inert atmosphere where required.
- Hydrogenation catalysts + H₂: explosion risk if air present.
- High-pressure reactors (Haber–Bosch ~150–300 atm) require engineered
  safety systems.
- Zeolite and oxide dusts: respiratory hazard — use fume hoods, PPE.
- Catalytic converter substrates operate at >500 °C; thermal hazards.
- Regeneration burns (coke combustion) are exothermic — temperature
  control required.

## 15. Frontier research

- **Single-atom catalysis**: isolated metal atoms maximize utilization;
  characterization challenges (distinguish true single atoms from
  clusters) addressed by AC-STEM, XAFS, CO-DRIFTS.
- **Operando/in operando characterization**: watch catalysts work under
  realistic conditions; discovered that working surfaces differ from
  ex situ surfaces (e.g., reconstructed Pt under CO oxidation).
- **Machine-learned interatomic potentials** for surface reactions and
  microkinetic modeling at scale.
- **Dynamic restructuring**: catalysts evolve under reaction conditions
  (oxide↔metal transitions, segregation, leaching); operando studies
  reveal "working catalyst" ≠ "as-prepared catalyst".
- **Photo- and electrocatalysis convergence**: solar fuels, CO₂
  valorization, N₂ reduction under ambient conditions (still
  challenging, (unverified) practical yields remain low).
- **Enzyme-inspired catalysts**: artificial metalloenzymes, molecular
  catalysts mimicking enzyme active sites.
- **Plastic upcycling**: catalytic hydrogenolysis/depolymerization of
  waste polymers (D037).

## 16. Cross-disciplinary connections

- **D026**: kinetics foundation (rate laws, TST for surface reactions).
- **D027**: mechanisms — catalytic cycles are mechanism archetypes.
- **D028**: electrocatalysis at interfaces.
- **D057/D058/D059**: colloid, surface, and adsorption science foundations.
- **D031/D081**: enzymatic catalysis.
- **D046**: computational catalysis (DFT, microkinetic modeling).
- **D049**: green chemistry (catalysis principle).
- **D071/D072**: reaction engineering and petroleum chemistry.
- **D073/D074**: energy applications.
- **D090**: surface analysis techniques (XPS, STM, AFM).

## 17. Glossary (selected)

- **Catalyst**: substance accelerating reaction without net consumption.
- **Active site**: specific surface/atomic location where catalysis occurs.
- **Adsorption**: binding of gas/liquid species to a surface.
- **Physisorption / chemisorption**: weak van der Waals vs chemical bonding.
- **Isotherm**: equilibrium adsorption vs pressure at constant T.
- **Langmuir isotherm**: monolayer adsorption with uniform sites.
- **BET surface area**: monolayer capacity → total surface area.
- **TOF**: turnover frequency, product per active site per time.
- **TON**: turnover number, cumulative product per catalyst.
- **LH mechanism**: Langmuir–Hinshelwood (both reactants adsorbed).
- **ER mechanism**: Eley–Rideal (one reactant from gas phase).
- **Mars–van Krevelen**: lattice-oxygen redox mechanism.
- **Sabatier principle**: optimal intermediate adsorption strength.
- **Volcano plot**: activity vs descriptor showing maximum at optimum.
- **Shape selectivity**: pore-size control of reactant/product access.
- **Promoter**: additive enhancing activity/selectivity/stability.
- **Support**: high-area material dispersing active metal.
- **Dispersion**: fraction of metal atoms exposed at surface.
- **Deactivation**: loss of activity via poisoning/sintering/fouling.
- **Operando**: characterization under working reaction conditions.
- **Spillover**: migration of adsorbate between surface phases.
- **Mars–van Krevelen**: lattice-oxygen redox mechanism (V₂O₅ SO₂
  oxidation, perovskite VOC oxidation).
- **Horiuti–Polanyi mechanism**: stepwise surface hydrogenation of N₂
  on Fe in Haber–Bosch.
- **Cossee mechanism**: 1,2-insertion of olefin into M–C bond in
  Ziegler–Natta polymerization.
- **Shape selectivity**: pore-confinement control of reactant/product
  access in zeolites (reactant, product, or transition-state shape
  selectivity).
- **Bifunctional catalyst**: cooperating metal + acid sites (naphtha
  reforming, some cracking systems).
- **Oxygen storage capacity**: CeO₂/ZrO₂ reversible O₂ storage in
  three-way catalysts.
- **Persistent deactivation**: poisoning/sintering/fouling modes vs
  regenerable deactivation.
- **Asymmetric induction**: chiral environment biasing one enantiomeric
  pathway (ee from ΔΔG‡).

## 18. Major equations summary

1. Rate enhancement: $k_{cat}/k_{uncat} = \exp[(\Delta G^\ddagger_{uncat} - \Delta G^\ddagger_{cat})/RT]$
2. Langmuir isotherm: $\theta = KP/(1+KP)$
3. BET: $P/[V(1-P/P_0)] = 1/(V_m c) + [(c-1)/(V_m c)](P/P_0)$
4. LH rate: $r = kK_AK_BP_AP_B/(1+K_AP_A+K_BP_B)^2$
5. ER rate: $r = kK_AP_AP_B/(1+K_AP_A)$
6. TOF = mol product/(mol active site·s); TON = mol product/mol catalyst
7. Michaelis–Menten: $v = V_{max}[S]/(K_M+[S])$; $V_{max} = k_{cat}[E]_0$
8. Hill equation: $v = V_{max}[S]^n/(K_{1/2}^n+[S]^n)$
9. Dispersion: $D = (H/M)_{surf}/(H/M)_{total}$
10. Arrhenius apparent $E_a$: low $E_a$ (~10–25 kJ/mol) → diffusion control; high (~50–200) → surface reaction control
11. Weisz–Prater criterion for pore diffusion: $\Phi = r_{obs}L^2/(D_{eff}C_s) < 1$ → no pore limitation (approximate; verify exact form)
12. Sabatier: activity maximized at intermediate adsorption enthalpy $\Delta H_{ads}$
13. Haber rate (Temkin form): $r \approx k P_{N_2} (1-\theta_{NH_3})^\alpha$ —
    N₂-dissociation limited, product-inhibited
14. Anderson–Schulz–Flory: $w_n \propto (1-\alpha)\alpha^{n-1}$ for
    hydrocarbon chain-length distribution (α = growth probability)
15. Enantioselectivity: $ee = (e^{\Delta\Delta G^\ddagger/RT}-1)/
    (e^{\Delta\Delta G^\ddagger/RT}+1)$; 99% ee ⇔ ΔΔG‡ ≈ 11.4 kJ/mol at 298 K

## 19. Bibliography (canonical sources)

- Somorjai, G. A. *Introduction to Surface Chemistry and Catalysis*
  (Wiley, 1994).
- Thomas, J. M.; Thomas, W. J. *Principles and Practice of Heterogeneous
  Catalysis* (Wiley-VCH).
- Ertl, G.; Knözinger, H.; Weitkamp, J. (eds.) *Handbook of
  Heterogeneous Catalysis* (Wiley-VCH, 1997/2008).
- Chorkendorff, I.; Niemantsverdriet, J. W. *Concepts of Modern
  Catalysis and Kinetics* (Wiley-VCH, 2003).
- Crabtree, R. H. *The Organometallic Chemistry of the Transition
  Metals* (homogeneous catalysis mechanisms).
- Anastas, P. T.; Warner, J. C. *Green Chemistry: Theory and Practice*
  (catalysis principle).
- Gates, B. C.; et al. reviews on single-atom catalysis.
- IUPAC Gold Book definitions for catalysis terms.

(Citation details to be verified by bibliography agent AC.)
