---
title: "D037 — Polymer Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D037_polymer_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D037 — Polymer Chemistry
- Domain ID: D037
- Department: VIII — Industrial and Materials Chemistry
- Version: 0.2
- Created: 2026-11-24
- Revised: 2026-11-24 (deepening pass — kinetics worked examples, property tables)
- Authoring agent: H
- Status: draft
- Cross-references: D016 (organic), D018 (stereochemistry), D065 (polymerization chemistry), D038 (materials), D057 (colloids)

## 1. Definition and Scope

Polymer chemistry is the study of macromolecules — covalently bonded
repeating-unit assemblies with molecular weights typically 10³–10⁷ g·mol⁻¹
— their synthesis, characterization, physical properties and processing.
It is the chemical foundation of plastics, elastomers, fibers, coatings,
adhesives and many functional materials (D038). Polymerization chemistry
(the reaction mechanisms) overlaps D065; this treatise emphasizes the
molecular structure–property relationships and industrial polymer systems.

## 2. Historical Development

Natural polymers (cellulose, natural rubber, silk, wool, shellac) predate
chemistry. The synthetic era began with Charles Goodyear's vulcanization
of natural rubber (1839–1844, sulfur cross-linking). Leo Baekeland's
Bakelite (1907–1909, phenol–formaldehyde condensation) was the first
fully synthetic thermoset. Wallace Carothers at DuPont (1928–1935)
established the theoretical framework — degree of polymerization,
Carothers equation for step-growth — and produced nylon-66 (polyamide,
1935), neoprene and polyester. Polyethylene was discovered independently
by ICI (1933, high-pressure radical) and Ziegler (1953, low-pressure
Ziegler–Natta coordination catalysis). Polystyrene (BASF, 1930s),
PVC (commercial ~1912–1930s), PMMA, PTFE (Plunkett, 1938) followed.
Living polymerization (Szwarc, 1956 anionic) and controlled radical
methods (ATRP, RAFT, NMP — 1990s) completed the mechanistic toolkit.

## 3. Mathematical Framework

**Degree of polymerization** DP = M_n / M_0 (number-average DP).
M_n = number-average molecular weight; M_w = weight-average.
**Polydispersity index** PDI = M_w / M_n (Đ). Ideal living polymerization
gives PDI ≈ 1.0–1.05; conventional radical gives ~1.5–2.0+.
Theoretical limits: for most-probable (Flory) distribution of step-growth
polymers at high conversion, M_w/M_n → 2.0; for ideal living chain-growth
(anionic), M_w/M_n → 1.0 + 1/DP_n ≈ 1.05. Chain transfer broadens
beyond these limits.

**Chain statistics**: random coil radius of gyration
R_g ∝ M^ν; ν = 0.5 ideal (θ solvent), 0.588 good solvent (Flory).
**Viscosity**: Mark–Houwink [η] = K·M^a; a ≈ 0.5–0.8 typical.
**Fox equation** for glass transition of copolymers:
1/Tg = w1/Tg1 + w2/Tg2 (weight-fraction form; composition-dependent).
**Flory–Huggins** χ parameter governs miscibility and swelling;
χ > χ_crit → phase separation.

**Number- vs weight-average worked example**: suppose a sample has two
fractions — 90 wt% at M = 100,000 and 10 wt% at M = 500,000.
M_n = total mass / total moles = 100 g / (90,000g/100,000 + 10,000g/500,000
per 100 g basis) — more directly: take 90 g of the 100k polymer (0.9 mmol... 
units cancel) — n1 = 90/100000 = 9×10⁻⁴ mol, n2 = 10/500000 = 2×10⁻⁵ mol.
M_n = 100 g / (9.2×10⁻⁴ mol) ≈ 108,700 g·mol⁻¹.
M_w = Σw_i M_i = 0.9·100,000 + 0.1·500,000 = 140,000 g·mol⁻¹.
Đ = 140,000/108,700 ≈ 1.29. A small high-MW tail inflates M_w and Đ —
this is why Đ > 2 indicates either very broad distribution or gel.

## 4. Physics of Polymers

Key physical phenomena: entropic elasticity of chains (rubber
thermoelasticity, G = νkT for ideal networks); chain folding/crystallization
(polyethylene orthorhombic unit cell); glass transition (amorphous
disorder at Tg, free volume theory — WLF kinetics near Tg); entanglement
(molecular weight between entanglements M_e); supercoiling and
viscoelasticity (Maxwell/Voigt models; time-temperature superposition).

**WLF equation**: log a_T = −C1(T − Tg)/(C2 + T − Tg), where a_T is the
shift factor for time-temperature superposition and C1 ≈ 17.44,
C2 ≈ 51.6 K are "universal" constants near Tg. This means polymer
relaxation times change ~10× per ~7 K near Tg — the basis of both
processing windows and why Tg is the single most important thermal
parameter for amorphous polymers.

**Crystallization kinetics**: polymer crystallization is nucleation-
controlled (Avrami equation X(t) = 1 − exp(−k t^n)); regime I/II/III
depend on supercooling ΔT = Tm − Tc; slow cooling maximizes
crystallinity, quenching gives amorphous material. HDPE crystallizes
~70–90%, LDPE ~40–50% (branches frustrate folding), iPP ~50–70%
isotactic.

**Entanglement**: chains above M_e (~1–10 kg·mol⁻¹ for commodity
polymers, (unverified)) cannot pass through each other on processing
timescales → rubbery plateau in modulus, melt elasticity (die swell,
sharkskin). Reptation (Doi–Edwards tube model) describes chain motion
through entanglement constraints.

## 5. Atomic and Molecular Basis

Polymer backbone bonding determines class: C–C (polyolefins), C–O
(polyesters, polycarbonates, PEO), C–N (polyamides, polyurethanes,
polyimides), Si–O (silicones, siloxanes). Backbone flexibility (bond
rotation barriers), side-group polarity, and crystallizability control
all properties. Repeat unit examples:

- Polyethylene –(CH2–CH2)– ; polypropylene –(CH2–CH(CH3))–
- PET –(O–CH2–CH2–O–CO–C6H4–CO)– (ethylene terephthalate)
- Nylon-66 –(NH–(CH2)6–NH–CO–(CH2)4–CO)–
- PMMA –(CH2–C(CH3)(COOCH3))–
- PTFE –(CF2–CF2)–
- PVC –(CH2–CHCl)–
- PDMS –(Si(CH3)2–O)– (silicone)
- Polystyrene –(CH2–CH(C6H5))–

## 6. Structure and Classification

- **By architecture**: linear, branched, cross-linked (thermoset),
  graft, block, star, hyperbranched/dendritic, network.
- **By morphology**: amorphous vs. semicrystalline; crystalline
  fraction from WAXS/DSC.
- **By mechanism**: addition (chain-growth) vs. condensation
  (step-growth).
- **By application**: thermoplastics (moldable, recyclable),
  thermosets (rigid networks, not remeltable), elastomers
  (low Tg, flexible chains), fibers (high orientation, crystallinity),
  coatings/adhesives (amorphous, low MW).

## 7. Fundamental Laws

- **Carothers equation** for step-growth: X̄n = (1+r)/(1+r−2rp) where
  r = stoichiometric imbalance ratio, p = extent of reaction.
  At r=1, X̄n = 1/(1−p); need p > 0.99 for high polymer.
- **Flory's gel point** for cross-linking step-growth:
  p_c = 1/(f_avg−1) (idealized, functionality f).
- **Chain-growth kinetics**: steady-state radical concentration,
  rate Rp = kp[M][R•]^1/2·(kd[I]/kt)^1/2-type expressions; termination
  by combination vs disproportionation.
- **Kinetic chain length** ν = rate of propagation / rate of initiation
  ≈ DP_n for long chains without chain transfer; chain transfer to
  solvent/monomer/chain-shortener caps ν regardless of initiator level.
- **QSSA radical concentration**: [R•] = (2f·kd·[I]/kt)^1/2 where f is
  initiator efficiency (fraction of primary radicals that escape the
  solvent cage), kd initiator decomposition rate constant, kt
  termination rate constant — radical polymerization is self-regulating:
  doubling [I] only raises Rp by √2, not ×2.

## 8. Thermodynamics of Polymerization

Most vinyl polymerizations are exothermic (ΔH ≈ −50 to −100 kJ·mol⁻¹
of double bond, e.g. ethylene ~−108 kJ·mol⁻¹ (unverified)); ceiling
temperature exists where ΔG = 0 (Td above which depolymerization wins).
Step-growth polymerizations have small ΔH (~−10 to −20 kJ·mol⁻¹) and
are driven by removal of small molecules (entropy/enthalpy of
condensation) — Le Chatelier applied by removing water.

Ceiling-temperature formalism: for a polymerization with monomer M ⇌
polymer repeating unit P, the ceiling temperature T_c = ΔH/(ΔS + R·ln[M])
for the polymerization direction; above T_c the equilibrium lies toward
monomer. Practical consequence: some monomers (e.g., α-methylstyrene,
ceiling ~300 °C at typical concentrations) cannot be polymerized above
T_c and instead undergoes thermal depolymerization to monomer — this
is the basis of "depolymerizable" resist and recyclable-polymer design.

Entropy consideration: polymerization of a single monomer into a chain
*decreases* translational entropy (many molecules → few chains), so the
−TΔS term is positive and unfavorable at high T; polymerization is
therefore enthalpy-driven and disfavored at high temperature unless
ΔH is large and negative. Step-growth with small-molecule elimination
gains entropy back by producing more molecules of product than
reactants at high conversion (e.g., 2 monomers → 1 polymer + 1 water
still decreases molecule count, but the entropy of mixing/water
removal compensates at melt conditions).

## 9. Reactions and Mechanisms

### 9.0 Step-growth vs chain-growth — the fundamental distinction

| Feature | Step-growth (condensation) | Chain-growth (addition) |
|---|---|---|
| Monomer type | bifunctional (AA+BB or AB) | vinyl/unsaturated (CH2=CHR) |
| Byproduct | small molecule (H2O, MeOH, HCl) | none |
| Mechanism | any two molecules react | active center adds monomer repeatedly |
| MW vs conversion | DP rises steeply only at p > 0.95 (Carothers) | high DP from very low conversion |
| Initiator needed | usually catalyst only | initiator/radical essential |
| Kinetics | second-order in functional groups | first-order in monomer, ~zero in initiator |
| Examples | nylon-66, PET, PC, PU (polyaddition variant) | PE, PP, PS, PVC, PMMA, PTFE |

A common trap: polyurethane formation from diisocyanate + diol is
step-growth in mechanism (functional-group coupling) but produces no
small molecule — "polyaddition" — so no water must be removed, but it
still obeys Carothers-type stoichiometry: NCO and OH must be balanced
and conversion high for high MW.

### 9.1 Step-growth (condensation) polymerization

General: bifunctional monomers A–A + B–B (e.g., adipic acid +
hexamethylenediamine → nylon-66 + 2H2O) or hydroxy acid (e.g.,
6-aminohexanoic acid → nylon-6 + H2O), or A–B monomers (PET from
ethylene glycol + terephthalic acid, or BHET transesterification).

Mechanism: nucleophilic acyl substitution — alcohol/amine attacks
activated carbonyl (ester/amide exchange), tetrahedral intermediate,
elimination of water/alcohol. Industrially run as melt polycondensation
(>250 °C under vacuum to remove water) or solution/solid-state
polycondensation. Carothers equation dictates that stoichiometric balance
and high conversion (>99%) are essential — this is why nylon-66 uses
exactly 1:1 adipic acid:hexamethylenediamine salt.

Industrial detail: nylon-66 is made from the "ADIPAC" salt — adipic acid
+ hexamethylenediamine precipitated as a 1:1 salt to guarantee
stoichiometry, then melt-polymerized at ~280–290 °C under vacuum with
~1–2 h residence; water removal drives p → 0.99+. Nylon-6 is made by
ring-opening polymerization of ε-caprolactam at ~250–260 °C with a
small amount of water/acid initiator. PET is made by melt
transesterification of dimethyl terephthalate + ethylene glycol, or by
direct esterification of terephthalic acid + ethylene glycol at
~280–290 °C under vacuum; BHET oligomer is then polycondensed in a
second, higher-vacuum stage. Polycarbonate is made by interfacial
polymerization of bisphenol-A + phosgene (low T, avoids degradation)
or melt transesterification with diphenyl carbonate.

Stoichiometric imbalance sensitivity (worked): for nylon-66 with
r = 0.98 (2% excess of one monomer) and p = 0.995:
X̄n = (1 + 0.98)/(1 + 0.98 − 2·0.98·0.995) = 1.98/(1.98 − 1.9502) =
1.98/0.0298 ≈ 66 — versus X̄n ≈ 200 at r = 1. This is why industrial
nylon controls monomer ratio to <0.5% and uses end-group titration
plus viscosity to monitor molecular weight.

### 9.2 Chain-growth addition polymerization

General: CH2=CHX → –CH2–CHX–. Three kinetic phases: initiation,
propagation, termination.

**Free-radical** (highest industrial volume): initiators are peroxides
(BPO, dicumyl peroxide), azo compounds (AIBN), persulfates. Mechanism:
initiator → 2R•; R• + CH2=CHX → R–CH2–CHX•; propagation adds monomer;
termination by combination (radical recombination, gives one chain) or
disproportionation (H transfer, gives two chains, one saturated one
unsaturated end). Chain transfer to monomer/solvent/chain limits MW.
Industrially: LDPE (high-pressure radical, 1000–3000 bar, ~200 °C),
PMMA, PS, PVC (suspension), PTFE, PVAc emulsion.

Kinetic detail: under QSSA, Rp = kp[M]·(2fkd[I]/kt)^1/2 — note the
square-root dependence on initiator concentration. Kinetic chain
length ν = Rp/Ri; for pure termination by combination the number-average
DP_n ≈ 2ν, by disproportionation DP_n ≈ ν (because combination gives
one dead chain per two radicals). Autoacceleration (Trommsdorff effect)
occurs when viscosity rises enough to suppress termination more than
propagation — the gel/Norris–Trommsdorff effect is the runaway hazard
in bulk polymerization (§15). Chain-transfer agents (thiols, e.g.,
dodecanethiol) cap MW deliberately via the Mayo equation (§12).

**Anionic** (living): initiators n-BuLi, NaNH2; styrene, dienes, (meth)acrylates. No termination/transfer — all chains grow simultaneously, Poisson distribution of MW, PDI ~1.05. Enables block copolymers by sequential monomer addition. Termination only by deliberate addition of water/alcohol (giving end-functional chains) or coupling agents; requires rigorously dried monomers/solvents because trace water quenches carbanion centers.

**Cationic**: Lewis/Bronsted acids (BF3, AlCl3, H2SO4), isobutylene, vinyl ethers, styrene (with suitable initiators). Termination by β-proton elimination or combination. Living character possible with carefully chosen weakly coordinating counterions (e.g., SbF6−); used for polyisobutylene (PIB — fuel/tire sealants) and butyl rubber.

**Coordination (Ziegler–Natta)**: heterogeneous catalyst — TiCl4 or
TiCl3 on MgCl2 support + organoaluminum cocatalyst (AlEt3). Insert
mechanism: monomer coordinates to Ti active site, migratory insertion
into Ti–C bond. Controls stereochemistry: isotactic vs syndiotactic
polypropylene (first commercial isotactic PP, Natta 1954). Also linear
low-density PE and HDPE (Ziegler's original discovery). Modern
metallocene catalysts (single-site, e.g., Cp2ZrCl2 + MAO) give narrow
MW distributions and precise tacticity control → LLDPE.

### 9.3 Controlled/living radical polymerization

- **ATRP** (atom transfer radical polymerization): Cu(I)/ligand complex
  reversibly caps growing radical with halogen; dormant/active equilibrium
  gives living characteristics with radical tolerance to functional groups.
  Equilibrium: P_n• + X–Cu(II) ⇌ P_n–X + Cu(I); the ratio [P•]/[P–X] is
  set by K_ATRP = [P–X][Cu(I)]/([P•][Cu(II)]) — small K_ATRP (~10⁻⁹–10⁻⁷,
  (unverified), ligand-dependent) keeps radical concentration ~10⁻⁸ M,
  giving slow but controlled growth; the **persistent radical effect**
  (accumulation of Cu(II) deactivator) self-corrects drift.
- **RAFT** (reversible addition–fragmentation chain transfer): thiocarbonyl
  compound (dithiobenzoate etc.) mediates degenerative chain transfer;
  R-group leaving group and Z-group stabilize intermediate radical.
- **NMP** (nitroxide-mediated polymerization): TEMPO-type nitroxide
  traps radical reversibly.
These enable block copolymers, end-functional polymers, PDI ~1.1–1.3.

Comparative kinetics: ATRP rate Rp = kp[M][P•] with [P•] =
K_ATRP·[P–X][Cu(I)]/[Cu(II)]·(1/[X] roughly) — first order in monomer,
zero order in initiator once equilibrium set. RAFT rate is
indistinguishable from conventional radical Rp but MWD is controlled
by the transfer-agent concentration; NMP sits between ATRP and RAFT in
tolerance and rate.

### 9.4 Ring-opening polymerization (ROP)

Ring strain drives polymerization: ε-caprolactam → nylon-6 (anionically
or cationically initiated, high T); ε-caprolactone → PCL; cyclic siloxanes
(D3/D4) → PDMS (acid/base catalyzed ring-opening equilibration);
epoxides → polyethers (polyols for polyurethanes); lactide → PLA
(zwitterionic or metal-catalyzed, biodegradable).

Mechanism families: **cationic** (protonated monomer or Lewis acid,
e.g., BF3·OEt2 for epoxides); **anionic** (alkoxide/amidate initiators,
"living" for ε-caprolactone and lactide — gives narrow MWD);
**coordination/insertion** (metal alkoxides — Sn(Oct)2 for lactide,
zwitterionic for caprolactam); **ROCOP** (ring-opening copolymerization
of cyclic anhydrides + epoxides → polyesters/polycarbonates).

Thermodynamic driver: ring strain — ε-caprolactone ΔH_poly ≈ −29 kJ·mol⁻¹,
lactide → PLA ≈ −20 to −25 kJ·mol⁻¹, D4 → PDMS small but positive driven
by entropy of mixing at high conversion (equilibrium polymerization,
MW controlled by monomer:polymer ratio rather than conversion).
Transesterification side reactions limit PLA molecular weight — hence
industrial PLA uses ROP of lactide with tin catalysts followed by
solid-state polycondensation to push M_n.

### 9.5 Copolymer chemistry

Copolymerization broadens property space beyond homopolymers:

- **Statistical/random copolymers**: monomers distributed randomly
  (e.g., styrene–butadiene rubber SBR, ethylene–propylene rubber EPR);
  composition affects Tg via Fox equation.
- **Alternating copolymers**: strict ABAB sequence (e.g., some
  polyamides from AA+BB monomers at equimolar feed).
- **Gradient copolymers**: composition drifts continuously along chain
  when r1r2 < 1 and feed not at azeotrope — intermediate case.
- **Block copolymers**: long sequences of each monomer — A-b-B, A-b-A-b-B
  (SBS triblock elastomer), A-graft-B; microphase separation gives
  thermoplastic elastomers, surfactants, lithographic templates.
  Synthesized via living methods (anionic sequential addition, ATRP,
  RAFT) or coupling agents.

Block-copolymer microphase detail: diblock A-b-B with volume fraction
f_A ≈ 0.5 and χN > 10.5 (χ = Flory–Huggins interaction parameter,
N = degree of polymerization) phase-separates into lamellae; asymmetric
f_A gives cylinders (f ≈ 0.7 minority) → gyroid → spheres (f ≈ 0.85+).
Domain spacing d ~ N^{2/3}χ^{1/6} — tunable from ~5 nm to microns by
MW and chemistry. This is the basis of block-copolymer lithography
(DSA — directed self-assembly) for sub-10 nm patterning in
semiconductor manufacturing, and of Pluronic/P123-type surfactants
used as mesoporous-silica templates (→ D059).
- **Graft copolymers**: side chains grafted onto backbone (e.g.,
  ABS — acrylonitrile–butadiene–styrene — graft architecture gives
  toughness + rigidity).
- **Cross-linked networks**: vulcanization (sulfur bridges in natural
  rubber, ZnO/stearic acid activation), peroxide cross-linking of PE,
  epoxy curing agents (amines, anhydrides), polyurethane network
  formation.

Reactivity ratios (r1, r2) predict sequence distribution: r1r2 ≈ 1 ideal;
r1r2 < 1 azeotropic composition; r1r2 >> 1 blocky tendency. Determined
by terminal-model kinetics from composition drift experiments.

**Mayo–Lewis equation** (terminal model): for monomers M1, M2,
d[M1]/d[M2] = ([M1]/[M2])·(r1[M1]+[M2])/([M1]+r2[M2]), where
r1 = k11/k12 (rate of M1• adding M1 vs M2) and r2 = k22/k21.
Azeotrope exists when r1·r2 < 1 at feed composition
F1 = (1−r2)/(2−r1−r2). Example: SBR (styrene–butadiene) has
r_styrene ≈ 0.5, r_butadiene ≈ 1.4 (unverified, approximate) →
r1r2 ≈ 0.7 < 1, giving an azeotrope near ~25–30 wt% styrene — the
commercial SBR recipe (~23.5% styrene) sits near this azeotrope so
composition drift is minimal across conversion.

### 9.6 Elastomers

Elastomers require Tg well below service temperature, flexible chains,
and (for useful strength) cross-links preventing flow. Natural rubber
(cis-1,4-polyisoprene) vulcanized with sulfur gives tire rubber;
synthetic equivalents: SBR, polybutadiene (high cis via Ziegler–Natta
or metallocene), EPDM (ethylene–propylene–diene, ozone resistant),
silicone rubber (PDMS, extreme temperature range), fluoroelastomers
(Viton, fuel/chemical resistance). Thermoplastic elastomers (SBS,
TPV) achieve elasticity without vulcanization via physical
cross-links (hard domains that melt on heating).

Vulcanization chemistry detail: natural rubber + sulfur + ZnO +
stearic acid → polysulfide cross-links (–S–S–, –S–, –S_x– bridges)
between allylic positions on polyisoprene chains. Cross-link density
ν (mol·m⁻³) controls modulus: for an ideal phantom network
G = ν·kT (G in Pa when ν in chains·m⁻³ and kT in J); a typical tire
rubber has ν ~10–100 mol·m⁻³ giving G ~0.1–1 MPa. Sulfur content
controls cross-link density: "hard" compounds ~2–3 phr sulfur vs
"soft" ~1 phr. Modern systems use peroxides (dicumyl peroxide),
resins, or dynamic covalent chemistries for recyclability.

Thermoplastic elastomer architecture: SBS triblock = polystyrene end
blocks (hard, Tg ~100 °C) + polybutadiene middle (soft, Tg ~−90 °C);
below PS Tg the PS domains act as physical cross-links; above ~100 °C
the domains melt and the material flows (processable). This gives
elasticity without irreversible vulcanization — the key enabling
feature for TPE recycling.

### 9.7 Other mechanisms

- **Step-growth without small-molecule loss**: polyaddition of diisocyanates
  + diols → polyurethanes (no byproduct, driven by NCO reactivity);
  epoxide + amine → epoxy networks.
- **Addition–condensation hybrids**: polycarbonates from bisphenol-A +
  phosgene (interfacial) or diphenyl carbonate (melt transesterification).
- **Photoinitiated**: acrylate photopolymerization for coatings/3D printing.
- **Enzymatic polymerization**: lipase-catalyzed polyesterification in
  organic solvents (green route, mild conditions, slow).
- **ADMET/acyclic diene metathesis**: Grubbs-catalyzed condensation
  polymerization of α,ω-dienes → unsaturated polymers with precise
  MW (see D065 for mechanism detail).
- **Ionic liquid / deep eutectic monomers**: specialty routes for
  functional polymers with difficult monomers.

## 10. Structure–Property Relationships

| Property | Structural origin |
|---|---|
| Crystallinity | Regular tacticity, linear chains, slow cooling; HDPE high, LDPE low (branches) |
| Tg | Chain rigidity, side groups, plasticizers lower Tg |
| Tensile strength | Crystallinity + orientation + entanglement |
| Elasticity | Low Tg + long flexible chains + cross-links (vulcanization) |
| Barrier | Crystallinity, polarity; PET/EVOH good O2 barrier |
| Solubility | Polarity matching; "like dissolves like" |
| Degradation | Backbone heteroatoms (ester, amide) susceptible to hydrolysis; UV → photooxidation |

### 10.1 Representative commercial polymers (typical values, unverified)

| Polymer | Repeat unit class | Tg (°C) | Tm (°C) | Density (g·cm⁻³) | Typical use |
|---|---|---|---|---|---|
| LDPE | –CH2–CH2– (branched) | ~−110 | ~110–115 | ~0.92 | films, bags |
| HDPE | –CH2–CH2– (linear) | ~−120 | ~130–137 | ~0.95 | bottles, pipe |
| PP (iPP) | –CH2–CHCH3– | ~0 to −10 | ~160–165 | ~0.90 | packaging, auto |
| PS | –CH2–CHPh– | ~100 | amorphous | ~1.05 | foam, packaging |
| PVC (rigid) | –CH2–CHCl– | ~80 | amorphous | ~1.4 | pipe, profiles |
| PET | polyester | ~70–80 | ~250–260 | ~1.38 | bottles, fiber |
| Nylon-66 | polyamide | ~50 | ~260 | ~1.14 | fiber, engineering |
| PC | polycarbonate | ~150 | amorphous | ~1.20 | glazing, engineering |
| PTFE | –CF2–CF2– | ~327 | ~327 | ~2.2 | nonstick, seals |
| PDMS | siloxane | ~−125 | ~−40 (cryst.) | ~0.97 | seals, implants |
| PMMA | –CH2–C(CH3)COOCH3– | ~105 | amorphous | ~1.18 | glazing, lenses |
| PEEK | polyetherketone | ~143 | ~340 | ~1.32 | aerospace |

Notes: Tg/Tm depend on tacticity, crystallinity and measurement method
(DSC at 10 K·min⁻¹ vs DMA); amorphous polymers have no Tm. HDPE vs LDPE
shows how branching alone changes crystallinity (HDPE ~70–90%, LDPE
~40–50%, (unverified)) and hence barrier/mechanical properties.

## 10.5 Polymer Processing (brief)

Polymers are rarely used as synthesized; processing converts resin to
product:

- **Extrusion**: melt through die → pellets, films, fibers, profiles;
  single/twin-screw; most common thermoplastic process.
- **Injection molding**: melt injected into mold cavity → complex
  parts; fast cycle, high tooling cost.
- **Blow molding / thermoforming**: hollow containers, packaging.
- **Film/sheet extrusion**: cast film (optical clarity), blown film
  (bags).
- **Fiber spinning**: melt spinning (PET, nylon), solution spinning
  (acrylics, aramids — Kevlar via wet spinning in sulfuric acid).
- **Calendering**: PVC flexible sheet/film.
- **Compounding**: melt blending with fillers (talc, glass fiber,
  carbon black), plasticizers (phthalates, citrates, bio-based),
  stabilizers (UV absorbers, antioxidants, acid scavengers for PVC),
  flame retardants, colorants. Masterbatch concentrates standardize
  additive delivery.
- **Vulcanization/curing**: rubber cross-linking; thermoset molding
  (compression, transfer, reaction injection molding).

Processing conditions respect thermal stability windows: PVC degrades
~180 °C (needs stabilizers), PET melts ~260 °C but degrades >280 °C,
nylon absorbs moisture (must be dried before processing to avoid
hydrolysis/foaming).

**Melt rheology in processing**: polymer melts are non-Newtonian —
shear-thinning (viscosity drops with shear rate, Carreau model) is
desirable for injection molding (thin walls fill easily) but causes
die swell in extrusion (elastic recoil after die exit). Molecular
weight distribution controls processability: broad MWD → easier
melt processing (low-MW tail lubricates) but lower mechanical
properties; narrow MWD (metallocene/controlled) → higher strength,
harder processing. Long-chain branching (LDPE) gives strain-hardening
melt strength essential for film blowing and foaming.

## 11. Experimental and Analytical Methods

- **GPC/SEC**: molecular weight distribution (vs. polystyrene standards).
  Method detail: dissolved polymer pumped through porous stationary
  phase; larger coils elute first (excluded from pores), smaller
  penetrate and elute later → detector (RI, UV, MALS) gives
  M_n, M_w, Đ = M_w/M_n. Absolute MW requires MALS or viscometry
  detection; PS calibration is approximate for other polymer types.
- **NMR** (¹H, ¹³C): tacticity (mmmm pentad analysis in PP), end groups,
  composition; **FTIR/Raman**: functional groups, crystallinity bands.
- **DSC**: Tg, Tm, crystallinity, melting enthalpy.
- **TGA**: thermal stability, filler content.
- **WAXS/SAXS**: crystallite size, lamellar spacing.
- **Rheometry**: melt viscosity, viscoelasticity; **DMA**: moduli vs T.
- **End-group titration**, **UV-Vis** for chromophores, **MALDI-TOF MS**
  for exact MW of oligomers.
- **Light scattering / viscometry**: absolute M_w and intrinsic viscosity
  for Mark–Houwink calibration.
- **Py-GC/MS**: polymer identification and additive screening;
  **solid-state NMR** for tacticity/crystallinity in insoluble samples;
  **AFM/nanoindentation** for surface and thin-film mechanical properties.

## 12. Quantitative Chemistry

- Carothers equation example: adipic acid + hexamethylenediamine at
  p = 0.995 → X̄n ≈ 200 (DP ~200, M_n ~22,000 for nylon-66 repeat 226).
- Mayo equation for chain transfer: 1/X̄n = 1/X̄n0 + Cs[S]/[M].
  Worked: styrene polymerization with [M] = 8.7 M, no transfer agent,
  X̄n0 = 1000; adding 0.01 M dodecanethiol with Cs = 0.66 (unverified,
  typical for styrene–thiol) gives 1/X̄n = 1/1000 + 0.66·0.01/8.7 ≈
  0.001 + 0.00076 → X̄n ≈ 570 — a 43% MW reduction from 0.01 M transfer
  agent, illustrating why ppm-level control matters.
- Fox equation: blend of PS (Tg 373 K) and PMMA (Tg 378 K) at 50/50 wt%
  → Tg ≈ 375 K (Fox gives 1/Tg = 0.5/373 + 0.5/378 → Tg ≈ 375.4 K).
  Copolymer example: random styrene–acrylonitrile (SAN, Tg_PS ≈ 373 K,
  Tg_PAN ≈ 370 K, Fox) gives Tg ~371 K — nearly composition-independent
  near this pair, which is why SAN is dimensionally stable.

### 12.1 Worked example — radical polymerization rate

Styrene bulk polymerization at 60 °C with AIBN initiator:
[I]₀ = 0.02 mol·L⁻¹, kd(AIBN, 60 °C) ≈ 1.4×10⁻⁵ s⁻¹ (t½ ≈ 14 h,
(unverified — check manufacturer data)), f ≈ 0.7 in styrene,
kp(styrene, 60 °C) ≈ 340 L·mol⁻¹·s⁻¹ (unverified), kt ≈ 2.5×10⁷
L·mol⁻¹·s⁻¹ (unverified).

[R•] = (2f·kd·[I]/kt)^1/2 = (2·0.7·1.4e-5·0.02 / 2.5e7)^1/2
     = (3.92e-7 / 2.5e7)^1/2 = (1.57e-14)^1/2 ≈ 1.25×10⁻⁷ mol·L⁻¹

Rp = kp[M][R•] = 340 × 8.7 × 1.25e-7 ≈ 3.7×10⁻⁴ mol·L⁻¹·s⁻¹
   ≈ 1.3 mol·L⁻¹·h⁻¹

Bulk styrene [M] ≈ 8.7 M → ~15%/h conversion initially. This matches
the familiar result that neat styrene + AIBN at 60 °C gels within
hours — and illustrates why industrial processes use solution or
suspension to control viscosity and the Trommsdorff effect.

### 12.2 Worked example — Mark–Houwink viscosity

Polystyrene in THF (good solvent): [η] = K·M^a with K ≈ 1.1×10⁻⁴ dL·g⁻¹,
a ≈ 0.725 (unverified, theta/good-solvent dependent). For M = 200,000
g·mol⁻¹: [η] = 1.1e-4 × 200000^0.725 = 1.1e-4 × ~7000 ≈ 0.77 dL·g⁻¹ —
the intrinsic viscosity measured by dilute-solution viscometry,
converted to M via a calibration curve. The exponent a distinguishes
coil states: a ≈ 0.5 θ-solvent, ~0.7–0.8 good solvent, ~1.0 rigid rod.

## 13. Advanced Models

- **Flory–Huggins lattice theory** for solution thermodynamics.
- **Tube model / reptation** (Doi–Edwards) for melt rheology.
- **Self-consistent field theory** for block copolymer microphase
  separation (lamellae, cylinders, gyroid, spheres).
- **Kinetic Monte Carlo / PREDICI** for full MWD modeling.
- **Coarse-grained molecular dynamics** ( Martini, etc.) for entangled
  melt dynamics at experimentally relevant timescales.
- **Density functional theory / MD** for tacticity–property relations
  in crystalline polymers (PE, iPP crystal structures).
- **Machine-learned coarse-graining**: mapping atomistic chains to
  bead-spring models for large-scale property prediction.

## 14. Applications

- **Packaging**: PE, PP, PET, PVC films; barrier coextrusions.
- **Fibers/textiles**: PET (polyester), nylon-6/66, acrylic, spandex.
- **Engineering plastics**: PC, PEEK, PSU, PA66 for automotive/electronics.
- **Elastomers**: natural rubber + S vulcanizates; SBR, EPDM, silicone.
- **Adhesives/coatings**: epoxy, polyurethane, acrylic, alkyd.
- **Biomaterials**: PLA, PGA, PCL, medical-grade silicones.
- **Composites**: fiber-reinforced epoxy/PEEK (→ D038).
- **Electronics**: photoresists, encapsulants, insulating films,
  flexible substrates (PI polyimide).
- **Energy**: separators (PP/PE microporous), gel polymer electrolytes,
  binder systems for batteries (→ D040); PV encapsulants (EVA).
- **3D printing**: photopolymer resins (acrylate/methacrylate),
  thermoplastics (ABS, PETG, PA, TPU) in FDM/SLS.

## 15. Safety

Monomers (styrene, vinyl chloride, acrylates) are toxic/sensitizers;
polymerization runaway risk (exothermic, adiabatic temperature rise);
initiator shock sensitivity (peroxides); residual monomer in products;
microplastics environmental concern (D041). Engineering controls:
quench systems, cooling, inhibitor addition.

Quantitative runaway context: bulk polymerization of styrene has
ΔH ≈ −60 to −70 kJ·mol⁻¹ of double bond (unverified); for a 1 L
charge of neat styrene (~8.7 mol) the adiabatic temperature rise is
ΔT_ad ≈ (8.7 × 65,000 J) / (Cp·ρ·V) ≈ 566,000 J / (2 kJ·kg⁻¹·K⁻¹ ×
0.91 kg) ≈ ~300 K — enough to reach decomposition temperatures and
drive secondary reactions. This is why industrial polymerizations run
dilute, with staged initiator addition, and with emergency quench
systems; the Trommsdorff autoacceleration (§9.2) can shorten the
induction-to-runaway window from hours to minutes.

Inhibitors: hydroquinone/MEHQ in monomers (consumed during storage,
requiring re-distillation before use); oxygen as a radical scavenger
must be excluded for controlled polymerization but is added for
storage stability.

## 16. Frontier Research

- **Recyclable/degradable polymers**: vitrimers (dynamic covalent
  networks), PBT-based, polyolefin chemical recycling (→ D049).
- **Single-site catalysis**: precise microstructure control.
- **Conjugated polymers** for electronics/OPV; **conducting polymers**
  (PEDOT:PSS) → D040.
- **Sequence-controlled polymers** via iterative synthesis.
- **Bio-based monomers**: lactic acid → PLA, bio-ethylene, bio-BDO.
- **Depolymerization-on-demand**: poly(phthalaldehyde), poly(acetals)
  designed for chemical recycling to monomer.
- **Machine-learning-guided formulation**: property prediction for
  copolymer composition/property mapping (→ D047/D099).
- **Biohybrid polymers**: genetically encoded sequence control,
  recombinant protein polymers with defined sequence.

## 17. Cross-Disciplinary Connections

D016 organic, D065 polymerization mechanisms (detail), D038 materials,
D057 colloids (emulsion polymerization), D028 electrochemistry
(conducting polymers, batteries — separators), D049 green chemistry
(recycling), D071 process engineering (reactors for polymerization).
Also: D093 safety (exothermic runaway, peroxides), D100 frontier
(depolymerization, vitrimer recycling).

## 18. Synthesis, Glossary, Bibliography

### Major equations

- Step-growth: –COOH + –OH → –COO– + H2O; –COOH + –NH2 → –CONH– + H2O;
  –NCO + –OH → –NHCOO–
- Carothers: X̄n = (1+r)/(1+r−2rp)
- Mayo: 1/X̄n = 1/X̄n0 + Cs[S]/[M]
- Fox: 1/Tg = w1/Tg1 + w2/Tg2
- Mayo–Lewis: d[M1]/d[M2] = ([M1]/[M2])(r1[M1]+[M2])/([M1]+r2[M2])
- Radical QSSA: [R•] = (2f·kd·[I]/kt)^1/2; Rp = kp[M][R•]
- Mark–Houwink: [η] = K·M^a
- Initiation/propagation/termination cycle for radical chain growth.

### Glossary

DP; M_n/M_w; PDI (Đ); tacticity (isotactic/syndiotactic/atactic);
carothers equation; living polymerization; ATRP; RAFT; NMP; ROP;
Ziegler–Natta; metallocene; vitrimer; entanglement; Tg; Tm; WLF;
Flory–Huggins χ; Mark–Houwink; GPC/SEC.

### Bibliography

- Odian, *Principles of Polymerization* (standard textbook).
- Rubinstein & Colby, *Polymer Physics*.
- Matyjaszewski, *Controlled/Living Radical Polymerization*.
- Seymour & Carraher, *Structure-Property Relationships in Polymers*.
- IUPAC recommendations on polymer nomenclature (Purple Book).
