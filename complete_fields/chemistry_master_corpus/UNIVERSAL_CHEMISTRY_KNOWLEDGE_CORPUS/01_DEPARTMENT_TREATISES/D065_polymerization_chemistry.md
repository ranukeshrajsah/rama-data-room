---
title: "D065 — Polymerization Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D065_polymerization_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D065 — Polymerization Chemistry
- Domain ID: D065
- Department: XIII — Advanced Organic and Synthetic Science
- Version: 0.2
- Created: 2026-11-24
- Authoring agent: M
- Status: draft
- Cross-references: D016, D026, D027, D029, D036, D037, D038, D046, D063, D064, D070

## 1. Definition and scope

Polymerization chemistry is the study of reactions that convert monomer
molecules into macromolecules — chains, networks, and branched structures
of high molecular weight. The domain covers polymerization mechanisms
(chain-growth vs step-growth), kinetics and molecular-weight control,
thermodynamics (ceiling temperature, equilibrium polymerization),
industrial processes, characterization, and the relationship between
polymer structure and properties.

Scope includes: free-radical polymerization (FRP), anionic/cationic
polymerization, coordination polymerization (Ziegler–Natta,
metallocene, late-metal catalysts), ring-opening polymerization
(ROP) of cyclic monomers, condensation/step-growth polymerization
(polyesters, polyamides, polycarbonates, polyurethanes), living and
controlled polymerizations (ATRP, RAFT, NMP — cross-reference D063),
polymer characterization, and the kinetics mathematics (Mayo equation,
kinetic chain length, dispersity).

Polymer chemistry interfaces heavily with materials science (D037, D038,
D070), chemical engineering (D071), industrial chemistry (D036), and
computational chemistry (D046).

## 2. Historical development

- **Prehistory:** Natural polymers (rubber, cellulose, silk, wool, gutta-
  percha) used for millennia; Staudinger proposed the macromolecular
  concept (1920, Nobel 1953) — "rubber is not an aggregate of small
  molecules but a giant molecule."
- **First synthetics:** Baekeland's Bakelite (1907, first synthetic
  plastic — step-growth phenol-formaldehyde); Goodyear's vulcanization
  (1839–44, sulfur crosslinking of natural rubber).
- **Nylon era (1930s–40s):** Carothers at DuPont established step-growth
  polymerization theory (functionality, Carothers equation) and invented
  nylon-6,6 and neoprene; Flory developed the statistical theory of
  polymerization (gelation, molecular weight distributions).
- **Polyolefin revolution (1950s):** Ziegler's TiCl4/AlEt3 catalyst
  (1953–54) enabled stereospecific polymerization of propylene to
  isotactic polypropylene (Nobel 1963 with Natta); polyethylene at
  low pressure transformed the industry.
- **Radical era:** polystyrene, PMMA, PVC, polybutadiene via free-radical
  processes; peroxide initiators; chain-transfer agents.
- **Living/controlled era (1980s–90s):** anionic living polymerization
  (Szwarc, 1956), group-transfer polymerization (Webster, 1980s), ATRP
  (Matyjaszewski/Sawamoto/Miyaura, 1995–97), RAFT (Moad/Rizzardo/Thang,
  1998) — precise MW and low dispersity achieved.
- **Modern era:** metallocene catalysts (Kaminsky, 1980s–90s), single-site
  catalysts, stereoselective polymerization, controlled radical
  polymerization, sustainable/biodegradable polymers, polymerization
  in flow, computational polymer design.

## 3. Mathematical and physical foundations

### 3.1 Chain-growth vs step-growth kinetics

**Chain-growth (addition) polymerization:** active center (radical,
cation, anion, metal-alkyl) adds monomer in a repeating cycle. Three
fates for the active center: propagation, termination, chain transfer.

Rate of polymerization:

Rp = kp [M] [active centers]

where kp = propagation rate constant, [M] = monomer concentration.
For free-radical polymerization with initiator decomposition:

Ri = 2 f kd [I]   (f = initiator efficiency, kd = decomposition rate constant)

At steady state: [R·] = (Ri/2kt)^(1/2), giving

Rp = kp (f kd/kt)^(1/2) [I]^(1/2) [M]

— first order in monomer, half order in initiator (classic FRP rate law).

**Kinetic chain length** ν: number of monomer molecules consumed per
radical generated. For FRP:

ν = Rp/Ri = kp[M][R·] / (2kt[R·]²) = kp[M]/(2kt[R·])

Number-average degree of polymerization:

DPn = Rp/Rt where Rt = termination rate; or more practically via chain-
transfer and initiation accounting.

**Mayo equation** (chain-length distribution control by chain transfer
and termination):

1/DPn = 1/DPn0 + Cs[S]/[M] + Ct[I]/[M] + ... 

where DPn0 = kinetic chain length contribution, Cs = chain-transfer
constant to solvent/transfer agent S, Ct = chain-transfer to initiator.
The Mayo equation relates reciprocal number-average degree of polymerization
to concentrations of chain-transfer agents — the basis for molecular-
weight control in FRP. Chain transfer to monomer and polymer also occur.

**Step-growth (condensation) polymerization:** any two molecules with
functional groups can react; no active center; molecular weight builds
slowly; Carothers equation gives DPn at extent of reaction p:

DPn = 1/(1−p)  (for AA + BB stoichiometric balance, or AA alone)

for bifunctional monomers; gelation occurs when average functionality
f_avg > 2 (Carothers gel point: p_c = 2/f_avg). Flory's more accurate
gel-point theory gives different p_c for branched systems.

### 3.2 Thermodynamics of polymerization

- **Ceiling temperature (Tc):** for reversible (equilibrium) polymerizations,
  above Tc depolymerization dominates; Tc = ΔHp/(ΔSp + R ln[M]) — depends
  on monomer concentration. Ceiling temperatures: α-methylstyrene low
  (~61 °C at 1 atm? verify), most vinyl monomers very high.
- **Ring-opening polymerization:** thermodynamically driven by ring
  strain relief; ceiling/copolymerization behavior differs from vinyl
  polymerization.
- **Condensation polymerization:** water/alcohol elimination; equilibrium
  controlled by Le Chatelier — remove water to drive forward.
- **Entropy vs enthalpy:** most vinyl polymerizations are exothermic
  (ΔHp ~ −10 to −20 kcal/mol); some monomers (e.g., certain cyclic
  monomers) are entropy-driven.

### 3.3 Molecular weight distributions

- **Most probable (Flory/Schulz–Zimm) distribution** for ideal step-
  growth and some chain-growth: Mw/Mn ≈ 2 (for high conversion step-
  growth, Đ = 2). Radical polymerization typically gives Đ ~1.5–2.0;
  living polymerization can give Đ ~1.01–1.1.
- **Đ (dispersity)** = Mw/Mn = weight-average/number-average molecular
  weight; Đ = 1 for monodisperse.
- **Degree of polymerization (DP)** = number of monomer units;
  Mn = DPn × M0 (monomer MW) + end groups.

## 4. Atomic and molecular structure

- **Monomer structure determines polymer microstructure:** substituted
  vinyl monomers CH2=CHR give head-to-tail vs head-to-head placement;
  tacticity (isotactic, syndiotactic, atactic) arises from stereochemistry
  of addition — controlled by catalyst (metallocenes give highly
  stereoregular polymers).
- **Chain ends:** initiator fragment, unsaturated end (disproportionation),
  saturated end (combination), transfer-agent fragment.
- **Branching/crosslinking:** chain transfer to polymer causes long-
  chain branching (LDPE); divinyl monomers cause crosslinking (gel);
  controlled crosslink density gives elastomers.
- **Copolymerization:** random, alternating, block, graft — determined
  by relative reactivity ratios r1, r2 = kp12/kp11 etc.; Mayo–Lewis
  equation describes composition drift.

## 5. Classification

### 5.1 By mechanism

- **Free-radical chain-growth:** FRP of styrene, (meth)acrylates,
  vinyl chloride, butadiene, ethylene (high pressure), fluorinated
  monomers.
- **Ionic chain-growth:** anionic (living; styrene, dienes, methacrylates
  with additives), cationic (vinyl ethers, isobutylene, styrene with
  Lewis acids).
- **Coordination chain-growth:** Ziegler–Natta (TiCl4/AlR3),
  metallocene single-site (Cp2ZrCl2/MAO), late-metal (Ni, Pd, Co
  diimine — "Brookhart catalysts" for branched polyethylene).
- **Ring-opening:** cyclic ethers (THF, epoxides → polyethers), cyclic
  esters/lactones (caprolactone, lactide → polyesters), cyclic
  siloxanes, cyclic carbonates, N-carboxyanhydrides (amino acids →
  polypeptides), cyclic phosphazenes.
- **Step-growth:** polycondensation (polyesters, polyamides, poly-
  carbonates, phenol-formaldehyde, urea-formaldehyde), polyaddition
  (polyurethanes from diisocyanates + diols/amines), polycondensation
  with transesterification/interchange.
- **Controlled/living radical:** ATRP, RAFT, NMP, degenerative transfer
  (MADIX/RAFT-like).

### 5.2 By monomer type

- **Vinyl monomers:** ethylene, propylene, styrene, vinyl chloride,
  acrylates, methacrylates, acrylonitrile, vinyl acetate, fluorinated
  olefins.
- **Diene monomers:** butadiene, isoprene, chloroprene — elastomers.
- **Heterocyclic monomers:** epoxides, lactones, lactides, cyclic
  siloxanes, cyclic carbonates.
- **AB monomers:** amino acids (nylon-6 via caprolactam), hydroxy acids
  (PET), diacids+diols.

## 6. Laws and principles

- **Carothers equation:** DPn = 1/(1−p) for stoichiometric bifunctional
  step-growth; high MW requires very high conversion (>99% for DP~100).
- **Flory gel point:** branching coefficient α; gelation when α(f_w−1) ≥ 1.
- **Mayo equation:** chain-transfer control of MW.
- **Kinetic chain length:** ν = propagation rate/initiation rate.
- **Reactivity ratios (Mayo–Lewis):** copolymer composition vs feed.
- **Penultimate unit effect:** last-but-one monomer unit affects
  propagation (minor for most systems).
- **Q–e scheme:** Alfrey–Price Q/e values semi-quantitatively predict
  radical copolymerization reactivity (e = polarity, Q = resonance).
- **Chain transfer:** to monomer, solvent, initiator, polymer, chain-
  transfer agent (CTA); CS values tabulated.
- **Inhibition/retardation:** inhibitors (oxygen, hydroquinone),
  retarders; induction period before polymerization.
- ** Trommsdorff effect (gel effect):** autoacceleration at high
  conversion due to diffusion-controlled termination — important in
  FRP.

## 7. Thermodynamics

- Vinyl polymerizations: exothermic ΔHp ~ −10 to −20 kcal/mol per
  monomer (approximate; varies); ceiling temperatures for equilibrium
  monomers (α-methylstyrene Tc ~61 °C at standard conditions — verify;
  most monomers Tc very high).
- Step-growth: condensation equilibrium; remove small molecule to
  drive; polycondensation often needs high temperature (>200 °C).
- ROP: driven by ring strain; small rings (3-, 4-membered) polymerize
  readily; large rings may have low Tc.
- Copolymerization thermodynamics: composition depends on ΔG of
  incorporation; azeotropic composition where r1·r2 = 1.

## 8. Reactions and mechanisms

### 8.1 Free-radical polymerization (FRP)

Initiation: initiator homolysis (peroxide/AIBN) → primary radical adds
to monomer → propagating radical.

Propagation: R–M· + M → R–M–M· (repeats; kp).

Termination: combination (R· + R· → R–R) or disproportionation
(→ alkane + alkene); kt.

Chain transfer: radical abstracts H/atom from solvent/S/CTA/monomer/
polymer → dead chain + new radical (which may reinitiate or terminate).

Inhibition: radical scavengers (O2, hydroquinone, DPPH).

Process: bulk, solution, suspension, emulsion polymerization —
emulsion uses surfactant micelles; particle nucleation mechanisms
(micellar, homogeneous, coagulative).

**Mechanistic detail.** Initiation has two substeps: (i) initiator
homolysis I₂ → 2 R· (rate kd[I], each radical pair gives efficiency
f of chains that actually start — cage recombination and solvent
cage escape reduce f below 1); (ii) primary radical adds to monomer
M → monomer radical R–M·. Propagation: the radical adds monomer
repeatedly; for vinyl monomers CH2=CHR the regiochemistry (head-to-
tail vs head-to-head) depends on the stability of the intermediate
radical — head-to-tail (radical on the substituted carbon, benzylic/
tertiary-like) is strongly favored for styrene, acrylates, and
methacrylates, giving the regular microstructure of commercial
polymers. Termination: two radical chains meet and either combine
(σ-bond formation, dead chain with combined MW) or disproportionate
(H transfer → one saturated, one unsaturated chain end). Combination
dominates for styrene-type radicals at low T; disproportionation
increases with T and for methacrylates. Chain transfer to monomer
gives an unsaturated chain end and a new monomer radical (keeps chain
count constant, lowers DPn); transfer to solvent/CTA gives dead chain
+ new radical (lowers DPn, keeps radical count constant); transfer to
polymer gives long-chain branching (LDPE mechanism). The Trommsdorff
(Norrish–Trommsdorff) effect: at high conversion the viscosity rises,
diffusion slows, termination (diffusion-controlled) slows more than
propagation, [R·] rises, and rate autoaccelerates — industrial FRP
must manage this exothermic runaway. The gel/Trommsdorff interplay and
the [I]^(1/2)[M] rate law are the quantitative backbone of FRP
engineering (see section 11 worked examples).

### 8.2 Anionic polymerization

Initiator: organolithium (n-BuLi), sodium naphthalenide; monomers:
styrene, dienes, methacrylates (with additives to prevent side
reactions). Living: no inherent termination; chain ends persist;
molecular weight controlled by [M]/[I]; block copolymers via
sequential monomer addition; narrow dispersity (Đ ~1.05–1.2).

Termination modes (if forced): protonation, reaction with impurities;
"living" requires rigorous purity (water/O2 kill chains).

### 8.3 Cationic polymerization

Initiator: protonic acids (H2SO4, CF3SO3H), Lewis acids (BF3, AlCl3,
TiCl4) + cocatalyst; monomers: vinyl ethers, isobutylene, styrene
(with strong acids). Living variants possible with controlled
initiation/termination. Mechanism: carbocation propagation;
β-H elimination or nucleophilic capture terminates.

### 8.4 Coordination polymerization

- **Ziegler–Natta:** TiCl4/AlEt3 (or TiCl3) heterogeneous catalysts;
  stereospecific isotactic polypropylene, high-density polyethylene;
  Cossee mechanism (monomer inserts into M–C bond via coordination).
- **Metallocene catalysts:** Cp2ZrCl2, Cp2TiCl2 + methylaluminoxane
  (MAO); single-site, highly stereoselective (isotactic/syndiotactic/
  hemiisotactic polypropylene, narrow MWD, controlled comonomer
  incorporation); Kaminsky catalysts; bridged metallocenes (EBI etc.)
  for stereocontrol.
- **Late-metal catalysts:** Ni, Pd α-diimine catalysts (Brookhart) —
  produce branched polyethylene with controlled branching; Co catalysts
  for alternating copolymerization.
- **Mechanism:** Cossee–Arlman insertion; chain walking; β-H transfer
  for chain termination/transfer; living variants (e.g., some Ni/Pd
  catalysts give living polymerization).

### 8.5 Ring-opening polymerization (ROP)

- **Cyclic ethers:** THF → poly(THF) via cationic/anionic; epoxides
  (ethylene oxide, propylene oxide) → polyethers via anionic (with
  alkoxide initiators, e.g., KOH) or coordination.
- **Cyclic esters/lactones:** ε-caprolactone → polycaprolactone
  (biodegradable polyester); lactide → polylactide (PLA, biodegradable);
  initiated by alcohols/metal alkoxides; Sn(Oct)2 is common catalyst.
- **N-carboxyanhydrides (NCAs):** amino acid NCAs → polypeptides
  (biopolymers).
- **Cyclic siloxanes:** octamethylcyclotetrasiloxane → PDMS
  (silicone rubber) via anionic/cationic ROP.
- **Cyclic carbonates:** trimethylene carbonate → polycarbonates.
- **Phosphazenes:** hexachlorocyclotriphosphazene → polyphosphazenes.
- **Mechanism:** acyl-oxygen or alkyl-oxygen cleavage depending on
  monomer/catalyst; backbiting and transesterification can broaden MWD.

**ROP mechanism detail.** ROP proceeds by nucleophilic attack of the
initiator (alcohol → alkoxide, amine → amidate, or metal alkoxide)
on the cyclic monomer's electrophilic carbon (ester carbonyl for
lactones, less-hindered carbon for cyclic ethers). The ring opens to
a new alkoxide/alkyl chain end that attacks the next monomer — the
active center stays at the chain end (like ionic polymerization but
without the extreme moisture sensitivity of carbanion/carbocation
ends; coordination catalysts like Sn(Oct)2 and Al complexes are
more tolerant). Living character depends on suppression of
transesterification (chain–chain acyl exchange broadens MWD) and
backbiting (intramolecular attack forming cyclic oligomers).
Thermodynamics: ROP of strained rings (epoxides, caprolactone,
cyclosiloxanes) is exothermic and essentially irreversible;
equilibrium monomers (some cyclic carbonates, THF at high T) show
ceiling-temperature behavior analogous to vinyl polymerization.
Stereocontrol: chiral catalysts or chiral initiators give isotactic/
syndiotactic polyesters (e.g., stereoselective ROP of lactide gives
crystalline PLLA vs atactic PDLLA — important for mechanical
properties of biodegradable polymers).

### 8.6 Condensation/step-growth polymerization

- **Polyesterification:** diacid + diol → polyester + water (PET from
  terephthalic acid + ethylene glycol; polycarbonate from bisphenol A +
  phosgene or diphenyl carbonate). Needs high conversion; molecular
  weight control via stoichiometry and end-capping.
- **Polyamidation:** diacid + diamine → polyamide + water (nylon-6,6;
  nylon-6,6 from adipic acid + hexamethylenediamine; nylon-6 from
  caprolactam via ring-opening). Aramid fibers (Kevlar, Nomex) from
  aromatic diamines + diacids.
- **Polyurethanes:** diisocyanate + diol/polyol → polyurethane
  (no small molecule eliminated — polyaddition); flexible foams, elastomers,
  coatings.
- **Phenol-formaldehyde, urea-formaldehyde, melamine-formaldehyde:**
  thermosetting resins; crosslinked networks.
- **Polyimides:** dianhydride + diamine → polyamic acid → imidization;
  high-temperature polymers (Kapton).
- **Polyacetals, polysulfones, polyetherketones (PEEK):** high-
  performance engineering thermoplastics.
- **Transesterification/interchange:** PET recycling via glycolysis/
  methanolysis; polyurethane recycling via glycolysis.

### 8.7 Controlled/living radical polymerization

- **ATRP:** alkyl halide initiator + Cu(I)/ligand catalyst; reversible
  activation/deactivation (halogen atom transfer); narrow MWD (Đ~1.1),
  block copolymers, end-group fidelity; Cu catalyst must be removed.
- **RAFT:** thiocarbonylthio chain-transfer agent; degenerative chain
  transfer equilibrates chain lengths; no metal catalyst; broad monomer
  scope.
- **NMP:** nitroxide-mediated (TEMPO) polymerization; alkoxyamine
  initiators; narrow MWD; requires higher temperatures.
- **MADIX/degenerative transfer:** xanthate-mediated (industrial,
  e.g., nitroxide-free RAFT variant).

### 8.8 Specialty polymerizations

- **Olefin metathesis polymerization:** ROMP (ring-opening metathesis
  polymerization of norbornene/cyclooctene with Grubbs catalysts) →
  polynorbornene, polycyclooctene; ADMET (acyclic diene metathesis
  polymerization) → precise polymers; ROMP of strained cyclic olefins
  is thermodynamically driven.
- **Group-transfer polymerization (GTP):** organosilicon radicals
  transfer silyl groups; methacrylate polymerization.
- **Ziegler–Natta copolymerization:** ethylene-propylene rubber (EPR),
  EPDM terpolymers.
- **Bio-based/renewable polymers:** PLA, PHB (polyhydroxybutyrate —
  bacterial polyester), bio-PE from bio-ethanol, furan-based polymers.
- **Conjugated polymers:** polythiophene, PEDOT:PSS (see D070/D061),
  polyfluorene — synthesized by oxidative or transition-metal-catalyzed
  polymerization; semiconducting properties.
- **Supramolecular/self-healing polymers:** non-covalent interactions
  (H-bonds, metal coordination, host–guest) confer self-healing.

## 9. Structure–property relationships

- **Molecular weight:** Mn/Mw vs mechanical properties; entanglement
  threshold; higher MW → higher tensile strength/viscosity until plateau.
- **Dispersity (Đ):** narrow MWD gives better mechanical consistency,
  optical properties, and processability; broad MWD can improve
  processability but reduce uniformity.
- **Tacticity:** isotactic PP is crystalline (high mp, stiff); atactic
  PP is amorphous (soft, low mp); syndiotactic intermediate — tacticity
  controls crystallinity and properties.
- **Branching:** LDPE branched → low density, flexible; HDPE linear →
  high density, stiff; long-chain branching affects rheology.
- **Crosslink density:** elastomers (low crosslink → reversible
  deformation), thermosets (high crosslink → rigid, infusible).
- **Crystallinity:** determined by tacticity, regularity, comonomer
  content, thermal history; controls opacity, barrier, mechanical
  properties.
- **End groups/defects:** influence thermal stability, reactivity,
  color.
- **Copolymer sequence:** random vs block vs graft determines phase
  separation, mechanical properties, optical properties.

## 10. Experimental methods

- **Molecular weight:** GPC/SEC (size-exclusion chromatography) with
  multi-angle light scattering (MALS) or viscometry detection —
  standard for Mn, Mw, Đ.
- **NMR:** tacticity (13C NMR), composition, end groups; solid-state
  NMR for insoluble polymers.
- **Thermal analysis:** DSC (glass transition Tg, melting Tm,
  crystallinity), TGA (thermal stability), TMA/DMTA (mechanical).
- **Rheology:** melt viscosity, viscoelasticity, processability.
- **Spectroscopy:** FTIR, UV-vis (conjugated polymers), Raman.
- **Microscopy:** SEM/TEM/AFM for morphology, phase separation,
  nanostructure.
- **Mechanical testing:** tensile, impact, hardness, fatigue.
- **Kinetic studies:** dilatometry, IR/Raman monitoring of monomer
  consumption, in situ spectroscopy.

## 11. Quantitative chemistry

- Mayo equation: 1/DPn = 1/DPn0 + Σ Cs[S]/[M] (+ termination terms).
- Kinetic chain length ν = Rp/Ri = kp[M]/(2kt[R·]).
- Rate laws: Rp = kp[M][active]; FRP Rp ∝ [M][I]^(1/2).
- Carothers: DPn = 1/(1−p); gel point p_c = 2/f_avg (Carothers) or
  Flory's statistical p_c.
- Mayo–Lewis copolymer equation: d[M1]/d[M2] = ([M1]/[M2])·(r1[M1]+[M2])/(r1[M2]+[M1])·... (standard form).
- Reactivity ratios r1, r2; Q–e scheme.
- Ceiling temperature Tc = ΔHp/(ΔSp + R ln[M]).
- Arrhenius parameters for kp, kt, kd (tabulated per monomer/initiator).
- Chain-transfer constants Cs.
- Flory distribution: Mw/Mn = 1 + p → 2 at high conversion for
  step-growth.

### 11.1 Worked quantitative examples

**Example 1 — FRP rate law and initiator efficiency.** Bulk styrene
polymerization at 60 °C with AIBN ([I] = 0.02 M, kd ≈ 4×10⁻⁵ s⁻¹,
f ≈ 0.6, kp ≈ 340 M⁻¹s⁻¹, kt ≈ 1.5×10⁸ M⁻¹s⁻¹ — illustrative
literature-class values, flagged): Ri = 2fkd[I] = 9.6×10⁻⁷ M s⁻¹;
[R·] = (Ri/2kt)^(1/2) ≈ 5.7×10⁻⁸ M; Rp = kp[M][R·] ≈ 1.7×10⁻⁴ M s⁻¹.
The square-root dependence on [I] is diagnostic: doubling initiator
increases rate only by √2 ≈ 1.41× — verified experimentally for FRP.
Initiator efficiency f < 1 because geminate radical pairs recombine
in the solvent cage; f decreases at high viscosity (Trommsdorff)
because cage escape is hindered — a subtlety the steady-state
treatment glosses over.

**Example 2 — Mayo equation for molecular-weight control.** In FRP of
styrene with a chain-transfer agent (e.g., a thiol RSH, Cs ≈ 0.5–1.5
class for styrene — verify per agent),
1/DPn = 1/DPn0 + Cs·[S]/[M]. Suppose without CTA, DPn0 ≈ 2000
(illustrative). To target DPn = 100 (Mn ≈ 10,400 for styrene,
M0 = 104): 1/100 = 1/2000 + Cs·[S]/[M] → 0.01 − 0.0005 = Cs·[S]/[M]
→ [S]/[M] = 0.0095/Cs. For Cs = 1.0 → [S]/[M] = 0.0095, i.e., ~1 mol%
thiol relative to monomer. The Mayo plot (1/DPn vs [S]/[M]) gives a
straight line: slope = Cs, intercept = 1/DPn0 — this is how chain-
transfer constants are measured experimentally (GPC for DPn + known
[S]/[M]). Chain transfer to monomer (Cs for styrene ~0.00006 — very
small, verify) sets the intercept limit; solvent transfer
(e.g., toluene Cs ~0.0002–0.001 class) is usually negligible except
at high solvent fractions. The Mayo equation is the workhorse of
industrial MW control in FRP — it converts a molecular-weight target
into a reagent charge.

**Example 3 — Carothers equation and stoichiometric control.** For
a step-growth polyester from a diacid + diol (e.g., adipic acid +
hexamethylene glycol analog for nylon-6,6-type chemistry; or
terephthalic acid + ethylene glycol for PET): DPn = 1/(1−p) for
perfectly balanced bifunctional monomers. To reach DPn = 100
(Mn ≈ 19,200 for PET repeat unit 192): p = 1 − 1/100 = 0.99 → 99%
of functional groups must react. For DPn = 200 → p = 0.995. The
practical difficulty: achieving >99% conversion of BOTH functional
groups requires removing water (Le Chatelier) and near-perfect
stoichiometric balance — a 1% imbalance in monomer ratio caps DPn at
~50 even at complete conversion of the limiting reagent (Carothers'
stoichiometric imbalance correction: DPn = (1+r)/(1+r−2rp) for
r ≤ 1 ratio of functional groups — standard form). This is why
industrial polycondensation uses exact stoichiometry control,
vacuum finishing, and often chain extenders/end-cappers.

**Example 4 — gel point: Carothers vs Flory.** Carothers' criterion
for gelation is p_c·(f_avg − 1) = 1 for the simplest counting
convention, giving p_c = 1/(f_avg − 1); an equivalent form
p_c = 2/f_avg applies when f_avg counts functional groups averaged
over all monomer molecules including difunctional ones — the two
conventions give different numbers for the same recipe and both are
quoted in the literature (for a pure trifunctional monomer f = 3:
1/(f−1) = 1/2, while 2/f = 2/3 — flagged as convention-dependent).
Flory's statistical treatment for RA_f + RB_2 step-growth gives
the more accurate criterion α(f_w − 1) ≥ 1, where α is the branching
coefficient (probability that a functional group leads to another
branch point) and f_w the weight-average functionality — for
stoichiometric RA3 + RB2 systems gel occurs near p ≈ 0.7–0.8,
within ~10–20% of the Carothers estimate (flagged; use Flory for
design work). Past p_c the system is an insoluble network —
thermosets (epoxy, phenolic, unsaturated polyester with divinyl
monomer) are formulated to gel; elastomers are kept below gel
point with controlled crosslink density.

**Example 5 — ceiling temperature.** For an equilibrium (ceiling)
polymerization, at the ceiling temperature the Gibbs free energy of
polymerization is zero; solving ΔG_p = 0 gives the standard form
Tc = ΔHp/(ΔSp° + R ln[M]), with the sign convention that exothermic
polymerization (ΔHp < 0) yields a finite ceiling. For
α-methylstyrene, Tc ≈ 61 °C at ~1 atm monomer (approximate
literature value — verify; it is the textbook example of a low
ceiling temperature because the polymer is sterically strained and
ΔSp is small). Polystyrene has a
very high ceiling (depolymerization negligible below ~300 °C at
atmospheric pressure — the ceiling rises with [M] because the
R ln[M] term: higher monomer concentration stabilizes polymer).
Depolymerization becomes significant on heating — relevant to
recycling (pyrolysis of PMMA → MMA monomer recovery is practiced
industrially because PMMA's ceiling is low enough for clean
depolymerization — verify temperatures).

**Example 6 — Mayo–Lewis copolymer composition.** For a binary
copolymerization with reactivity ratios r1 = kp11/kp12 and
r2 = kp22/kp21, the instantaneous copolymer composition F1 relates
to monomer feed f1 by the Mayo–Lewis equation:
F1 = (r1 f1² + f1 f2)/(r1 f1² + 2 f1 f2 + r2 f2²).
Worked example: styrene (M1)–acrylonitrile (M2) has r1 ≈ 0.4,
r2 ≈ 0.04 class (verify per source — SAN copolymer). At feed
f1 = 0.5: F1 = (0.4×0.25 + 0.25)/(0.4×0.25 + 0.5 + 0.04×0.25) =
(0.1+0.25)/(0.1+0.5+0.01) = 0.35/0.61 ≈ 0.57 — the copolymer is
enriched in styrene relative to feed. An azeotrope (F1 = f1) occurs
when r1·r2 < 1 and f1 = (1−r2)/(2−r1−r2): here (1−0.04)/(2−0.44) =
0.96/1.56 ≈ 0.615 — at 61.5 mol% styrene feed the copolymer has the
same composition as feed (no drift). This is why industrial SAN is
made near the azeotropic composition — constant composition
throughout the reactor. Reactivity-ratio product r1·r2 < 1 →
tendency toward alternation; >1 → blocky; ≈1 → random (ideal).

**Example 7 — kinetic chain length and DPn in FRP.** ν = Rp/Ri
= kp[M]/(2kt[R·]) — number of propagation steps per radical
generated. For the styrene example above (Problem 1 of D063 or
recompute): ν ≈ 174 propagation events per radical pair initiation.
The number-average DPn is related to ν by the fraction of chains
that terminate by combination vs disproportionation vs transfer:
DPn ≈ ν·(combination factor ~2 if all combination) minus transfer
corrections — a chain that combines two radical chains gives a
polymer molecule with ~2ν monomer units; disproportionation gives
~ν per molecule. Chain transfer reduces DPn below ν — this is the
microscopic origin of the Mayo equation. Đ for ideal FRP ≈ 1.5–2.0
consistent with most-probable-ish distributions broadened by
combination.

**Example 8 — living anionic polymerization MW control.** For a
living anionic polymerization of styrene with n-BuLi initiator:
every initiator molecule creates exactly one living chain (no
termination). DPn = [M]₀/[I]₀ × conversion. Worked: [styrene]₀ =
1.0 M, [n-BuLi] = 1.0×10⁻³ M → theoretical DPn = 1000 at 100%
conversion → Mn ≈ 1000×104 + Bu end group ≈ 104,000 g/mol. At
50% conversion DPn = 500. This linear [M]/[I] control is unique to
living systems — impossible in FRP where termination/transfer make
DPn only statistically related to initiator charge. Sequential
addition of a second monomer (e.g., butadiene after styrene)
gives a block copolymer with the second block grown onto the living
chain ends — the basis of commercial SEBS thermoplastic elastomers
(polystyrene-block-polybutadiene-block-polystyrene).

**Example 9 — ROP of ε-caprolactone.** Ring-opening polymerization
of ε-caprolactone (7-membered lactone) with Sn(Oct)2/ROH initiator:
the alcohol initiator's alkoxide attacks the lactone carbonyl →
tetrahedral intermediate → ring opens by acyl–oxygen cleavage →
new alkoxide chain end → propagates. Thermodynamically driven by
relief of ring strain (caprolactone is a 7-membered ring —
moderately strained; exact strain energy flagged unverified).
Molecular weight controlled by [M]/[ROH];
Đ ~1.1–1.3 typical for well-controlled ROP. PCL is biodegradable —
used in sutures and drug-delivery matrices. The mechanism
(acyl-oxygen vs alkyl-oxygen cleavage) depends on catalyst: Sn(Oct)2
and alkoxides give acyl-oxygen cleavage; strong bases can give
transesterification/backbiting that broadens MWD.

**Example 10 — dispersity diagnostics.** Đ = Mw/Mn measured by GPC.
Ideal living/controlled systems: Đ → 1.01–1.1; conventional FRP:
Đ ~1.5–2.0 (broader due to continuous initiation/termination over
conversion); ideal step-growth at full conversion: Đ → 2.0 (Flory
most-probable distribution). A Đ much greater than 2 signals
problems: branching, gelation microgels, or bimodal MWD from
mixed mechanisms — GPC chromatograms should be inspected for
shoulders/tails, not just the Đ number. MALS detection gives absolute
MW without calibration standards — essential for novel polymers
lacking narrow-standard equivalents.

## 12. Advanced models and frontier research

- **Single-site and stereoselective catalysts:** metallocenes give
  precise tacticity control; post-metallocene catalysts (Fe, Co,
  rare-earth) expand scope.
- **Living anionic/coordination polymerization:** block copolymers
  with precise MW; functional end groups.
- **Controlled radical polymerization:** ATRP, RAFT, NMP give narrow
  MWD; sequence-controlled polymers via iterative synthesis.
- **Sequence-controlled polymers:** iterative synthesis, solid-phase
  polymerization, dynamic covalent chemistry — mimicking proteins.
- **Bio-based and biodegradable polymers:** PLA, PHB, PBS, starch-
  based, lignin-based; circular economy.
- **Supramolecular polymers:** non-covalent assembly; self-healing;
  stimuli-responsive.
- **Conjugated and semiconducting polymers:** OPV, OLED, thermoelectric;
  donor–acceptor design.
- **Polymerization in flow:** continuous processing, better heat
  transfer, safety.
- **Computational polymer design:** DFT for propagation, MD for
  properties, ML for property prediction.
- **Recyclable/depolymerizable polymers:** chemically recyclable
  polyesters, vitrimers (covalent adaptable networks).
- **Polymerization mechanisms by computation:** microkinetic modeling,
  QM/MM for stereoselectivity.
- **Enzyme-catalyzed polymerization:** PHA synthase, bacterial
  polyesters; in vitro enzymatic ROP.

## 13. Applications

- **Commodity plastics:** polyethylene (LDPE, HDPE, LLDPE), polypropylene,
  PVC, polystyrene, PET, PMMA — packaging, construction, consumer goods.
- **Engineering plastics:** polycarbonate, nylon, PEEK, polysulfone,
  polyimide — aerospace, automotive, electronics.
- **Elastomers:** natural rubber, SBR, BR, EPDM, silicone — tires,
  seals, hoses.
- **Fibers:** polyester, nylon, aramid, acrylic — textiles, ropes,
  composites.
- **Coatings/adhesives:** acrylics, polyurethanes, epoxy, alkyd —
  paints, varnishes, glues.
- **Biodegradable/medical:** PLA, PCL, PGA, PHB — sutures, drug
  delivery, tissue engineering.
- **Electronic materials:** PEDOT:PSS, polythiophene, polyfluorene —
  OLEDs, solar cells, transistors.
- **Membranes:** reverse osmosis, gas separation, dialysis.
- **Composites:** fiber-reinforced polymers (carbon fiber/epoxy,
  glass fiber/polyester).
- **Specialty:** hydrogels, shape-memory polymers, self-healing,
  stimuli-responsive.

## 14. Safety and hazards

- **Monomer toxicity:** styrene (possible carcinogen), vinyl chloride
  (carcinogen — strict exposure limits), acrylonitrile (toxic),
  isocyanates (respiratory sensitizer), formaldehyde (carcinogen).
- **Initiators/peroxides:** shock-sensitive, thermal decomposition
  risk; handle per protocols.
- **High-pressure polymerization:** ethylene/propene at high pressure;
  explosion risk; industrial safety critical.
- **Polymerization runaway:** exothermic reactions can runaway;
  need cooling, inhibitor addition, emergency protocols.
- **Residual monomers:** can migrate from plastics; regulatory limits
  for food contact.
- **Microplastics/environmental:** persistent pollution; see D079/D041.
- **Biodegradable polymers:** degradation products may have their own
  environmental impact.
- No operational detail for hazardous polymerization processes
  provided; industrial processes under engineering controls.

## 15. Frontier and open problems

- **Sustainable polymers:** bio-based feedstocks, biodegradable,
  recyclable, circular economy.
- **Sequence-controlled polymers:** precise sequence control for
  biomimetic materials.
- **Self-healing/vitrimers:** recyclable crosslinked polymers.
- **Conjugated polymers for energy:** OPV, OLED, thermoelectrics.
- **Polymerization mechanism elucidation:** computation, in situ
  spectroscopy.
- **Controlled radical polymerization at industrial scale:** reducing
  catalyst residues, improving processability.
- **Polymer–protein interactions:** biocompatibility, drug delivery.
- **Microplastic mitigation:** degradation mechanisms, environmental
  fate.

## 16. Cross-disciplinary connections

D016/D017 (organic/physical organic), D026/D027 (kinetics/mechanisms),
D029 (catalysis), D036 (industrial chemistry), D037 (polymer chemistry
general — this domain deepens mechanism/kinetics), D038 (materials),
D046 (computational), D049 (green chemistry), D063 (radical chemistry —
ATRP/RAFT/NMP), D064 (asymmetric polymerization), D070 (functional
materials), D071 (reaction engineering), D079 (environmental
microplastics), D092 (education).

## 17. Glossary

- **ATRP:** atom-transfer radical polymerization.
- **Carothers equation:** DPn = 1/(1−p) for step-growth.
- **Ceiling temperature:** Tc above which depolymerization dominates.
- **Chain transfer:** radical transfer to solvent/S/CTA/monomer/polymer.
- **Đ (dispersity):** Mw/Mn; 1 = monodisperse.
- **DPn:** number-average degree of polymerization.
- **Flory gel point:** statistical gelation criterion for branched systems.
- **FRP:** free-radical polymerization.
- **GPC/SEC:** gel-permeation/size-exclusion chromatography.
- **Kinetic chain length:** ν = Rp/Ri.
- **Living polymerization:** chains remain active; narrow MWD.
- **Mayo equation:** 1/DPn vs [transfer agent]/[monomer] relation.
- **Metallocene:** single-site stereoselective olefin polymerization catalyst.
- **NMP:** nitroxide-mediated polymerization.
- **RAFT:** reversible addition–fragmentation chain transfer.
- **ROP:** ring-opening polymerization.
- **Tacticity:** isotactic/syndiotactic/atactic stereoregularity.
- **Trommsdorff effect:** autoacceleration in FRP at high conversion.
- **Ziegler–Natta:** TiCl4/AlR3 heterogeneous olefin polymerization catalyst.

## 18. Major equations and quantitative relations

- Rp = kp[M][active centers]; FRP Rp = kp(f kd/kt)^(1/2)[I]^(1/2)[M].
- Kinetic chain length ν = Rp/Ri.
- Mayo equation: 1/DPn = 1/DPn0 + Cs[S]/[M] + ...
- Carothers: DPn = 1/(1−p).
- Flory gel point: α(f_w−1) ≥ 1.
- Mayo–Lewis copolymer composition equation.
- Reactivity ratios r1, r2; Q–e scheme.
- Ceiling temperature Tc = ΔHp/(ΔSp + R ln[M]).
- Flory most-probable distribution Mw/Mn → 2.
- Arrhenius parameters for kp, kt, kd, Cs.

## 19. Bibliography and canonical sources

Canonical references (authors/titles; editions unverified):

- Odian, *Principles of Polymerization* (standard textbook).
- Flory, *Principles of Polymer Chemistry* (foundational).
- Carothers' original papers on nylon (JACS, 1929–1931).
- Ziegler & Natta papers on stereospecific polymerization (1950s).
- Matyjaszewski reviews on ATRP; Moad/Rizzardo/Thang on RAFT.
- Kaminsky reviews on metallocene catalysts.
- Young & Lovell, *Introduction to Polymers*.
- Reviews in *Progress in Polymer Science*, *Macromolecules*,
  *Journal of the American Chemical Society*, *Angewandte Chemie*.
- IUPAC recommendations on polymer nomenclature ("Purple Book").

*End of treatise D065 — draft v0.2. Numerical values marked (unverified)
require literature confirmation before citation.*
