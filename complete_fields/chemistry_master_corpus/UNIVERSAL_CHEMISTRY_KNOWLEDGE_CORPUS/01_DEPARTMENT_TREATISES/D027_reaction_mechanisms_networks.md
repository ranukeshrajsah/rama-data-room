---
title: "D027 — Reaction Mechanisms and Reaction Networks"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D027_reaction_mechanisms_networks.md
document_type: document
last_reviewed: 2026-11-24
---
# D027 — Reaction Mechanisms and Reaction Networks
- Domain ID: D027
- Department: VI — Reaction Chemistry and Chemical Dynamics
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 deepening: additional worked network
  analyses — Curtin–Hammett numerics, flux-control coefficients,
  SN1 ion-pair network, metabolic control analysis, stiffness)
- Prior: 2026-11-24 (v0.3 expansion: SNAr/benzyne mechanisms,
  radical clocks and atom-transfer polymerization, photoredox cycles,
  oscillatory/autocatalytic/metabolic network analysis)
- Authoring agent: F (specialist agent F)
- Status: draft
- Cross-references: D016, D017, D018, D026, D028, D029, D030, D031, D032, D043, D046, D049, D054, D063, D064, D071, D081, D082

## 1. Definition and scope

A **reaction mechanism** is the sequence of elementary steps — molecular
events each involving a small number of molecules — by which an overall
chemical transformation occurs. The mechanism is a hypothesis about the
atomic and electronic rearrangements that connect reactants to products,
and about the intermediates and transition states traversed. A mechanism
must be consistent with all kinetic, stereochemical, isotopic,
spectroscopic, and computational evidence; it is never "proven" in the
deductive sense but is established by convergent evidence and predictive
power.

A **reaction network** is the set of coupled elementary reactions — often
hundreds or thousands of steps — that describe a complex chemical system
such as combustion, atmospheric chemistry, metabolic pathways, or polymer
formation. Networks are analyzed by stoichiometric analysis, steady-state
kinetics, sensitivity analysis, and (for biological systems) flux balance
analysis (see D082).

Scope: how mechanisms are hypothesized, tested, and refined; the major
mechanistic families (substitution, elimination, addition, pericyclic,
electron transfer, radical chain, acid–base, organometallic); linear free
energy relationships; network theory and analysis.

## 2. Historical development

- **1850s–1890s**: Van't Hoff and Arrhenius kinetics; Guldberg–Waage mass
  action; early recognition that rate laws reveal mechanism.
- **1900s–1920s**: Bodenstein's chain mechanism for H₂–Cl₂; notions of
  reactive intermediates.
- **1930s**: Ingold's systematic classification of nucleophilic
  substitution (SN1/SN2) and elimination (E1/E2) in aliphatic chemistry;
  Hughes–Ingold studies of solvent effects.
- **1940s–1950s**: Hammett equation (1937) and linear free energy
  relationships; Curtin–Hammett principle; isotope effects as mechanistic
  probes (Bigeleisen theory of KIEs, 1949).
- **1960s–1970s**: Woodward–Hoffmann pericyclic selection rules (1965),
  Fukui frontier molecular orbital theory; Marcus electron-transfer theory
  (Nobel 1992); mechanistic organometallic chemistry (Wilkinson, Vaska);
  enzymatic mechanisms (Jencks "circe effect", Knowles).
- **1980s–present**: femtosecond observation of transition states
  (Zewail); computational transition state location (Gaussian era);
  automated network generation (RMG software); systems-level metabolic
  network analysis (FBA, fluxomics).

## 3. Mathematical foundations

### 3.1 Elementary steps and rate laws

An **elementary step** is a single molecular event; its molecularity equals
the number of reactant molecules and its rate law follows directly:

- Unimolecular: $A \to$ products; $r = k[A]$.
- Bimolecular: $A + B \to$ products; $r = k[A][B]$ (or $k[A]^2$ if A = B).
- Termolecular: rare, requires three-body collisions.

A **mechanism** is a set of elementary steps whose stoichiometric sum gives
the overall reaction. Intermediates appear on both sides and cancel in the
sum. The mechanism's predicted rate law is derived via steady-state or
pre-equilibrium approximations applied to intermediates.

### 3.2 Deriving rate laws — worked patterns

**Two-step with intermediate (A ⇌ I → P):**
- If step 1 is fast equilibrium ($K_1 = k_1/k_{-1}$) and step 2 slow:
  $[I] = K_1[A]$, $r = k_2[I] = k_2K_1[A]$ → first order in A. Effective
  $k_{\mathrm{obs}} = k_2K_1$.
- If step 1 is slow (irreversible) and step 2 fast: $r = k_1[A]$.
- General steady state: $k_{\mathrm{obs}} = k_1k_2/(k_{-1}+k_2)$;
  limiting behaviors: $k_2 \ll k_{-1}$ → $k_{\mathrm{obs}} \approx
  (k_1k_2/k_{-1})$ (pre-equilibrium); $k_2 \gg k_{-1}$ →
  $k_{\mathrm{obs}} \approx k_1$ (step 1 rate-limiting).

**Parallel pathways:** when a reactant can react via two independent routes,
rates add: $k_{\mathrm{obs}} = k_a + k_b$. Competition experiments exploit
this (e.g., nucleophile competition in SN1 solvolysis).

**Steady-state networks:** for a mechanism with intermediates
$\mathbf{I}$, solve $d\mathbf{I}/dt = 0$ (linear system when steps are
first-order in intermediates) and substitute into product formation rates.
For nonlinear steps (e.g., radical termination ∝ [R]²), solve
self-consistently.

### 3.3 Kinetic vs thermodynamic control

- **Kinetic control**: product ratio reflects relative rates of formation
  when interconversion between products is slow on the reaction timescale.
- **Thermodynamic control**: product ratio reflects equilibrium when
  products interconvert rapidly.
- Classic case: sulfonation of toluene — at low T kinetic product is
  *ortho* (faster formation); at high T or long time the *para* product
  dominates (more stable). Demonstrates that the major product need not be
  the most stable.

### 3.4 Curtin–Hammett principle

When conformers/intermediates interconvert rapidly compared with their
rates of reaction, the product ratio is determined by the free-energy
differences of the competing transition states, **not** by the ground-state
populations of the conformers:

$$\frac{[P_1]}{[P_2]} = \frac{k_1}{k_2} = \frac{e^{-G_{\mathrm{TS}1}^\ddagger/RT}}{e^{-G_{\mathrm{TS}2}^\ddagger/RT}}$$

The minor conformer can give the major product if its TS is lower. This is
the basis of much stereoselectivity analysis.

## 4. Physical picture: the potential energy surface

Mechanism = topology of the PES. A mechanism diagram plots energy vs a
composite reaction coordinate: reactant valley → TS1 → intermediate well →
TS2 → product valley. Each well corresponds to an intermediate; each
saddle to an elementary step's TS. Multiple mechanisms correspond to
different routes over the same PES; the observed products reflect the
lowest accessible pathways under the conditions.

Key features:
- **Intermediates** are true minima (positive curvature in all directions).
- **Transition states** have exactly one imaginary frequency.
- **Enthalpy vs entropy control**: at low T, enthalpic differences
  dominate ($\Delta G^\ddagger \approx \Delta H^\ddagger$); at high T,
  entropic terms ($-T\Delta S^\ddagger$) dominate — bimolecular steps are
  penalized entropically (loss of translational freedom, $\Delta S^\ddagger
  < 0$, typically −50 to −150 J mol⁻¹ K⁻¹ for association in solution).

## 5. Atomic/molecular basis: reactive intermediates

- **Carbocations**: trigonal planar (classical) or bridged/nonclassical
  (norbornyl, β-silyl); stabilized by alkyl, aryl, oxygen/nitrogen lone
  pairs; undergo rearrangement (1,2-hydride/alkyl shifts) faster than they
  are trapped — rearrangement products diagnose carbocation intermediates.
- **Carbanions/enolates**: pyramidal or planar; stabilized by
  electron-withdrawing groups (pKa of conjugate acid as stability index).
- **Radicals**: carbon-centered (primary/secondary/tertiary stability
  order), stabilized by resonance (allylic, benzylic) and captodative
  effects; lifetime depends on medium — ms–s in solution at low
  concentration, persistent at high dilution or with bulky groups.
- **Carbenes/nitrenes**: singlet (paired, electrophilic, concerted
  insertion/cyclopropanation) vs triplet (diradical, stepwise H-abstraction
  → racemization); substituent and medium control spin state.
- **Ion pairs**: intimate → solvent-separated → free; their fate
  determines stereochemistry (inversion vs racemization vs retention).

## 6. The principal mechanistic families

### 6.1 Nucleophilic substitution at saturated carbon

- **SN2**: concerted, backside attack, Walden inversion, second-order
  kinetics ($k[\text{RX}][\text{Nu}]$), sensitive to sterics at α-carbon
  (methyl > primary > secondary >> tertiary), nucleophilicity order in
  protic solvents: RS⁻ > I⁻ > Br⁻ > Cl⁻ > F⁻ (polarizability); in aprotic
  solvents F⁻ becomes strongest (less solvation). Leaving group ability
  tracks conjugate-acid pKa.
- **SN1**: stepwise via carbocation, first-order kinetics, racemization
  (with partial inversion via ion-pair return), rearrangements common;
  favored by tertiary substrates, polar protic solvents, good leaving
  groups (tosylate, triflate).
- **Borderline/SN1/SN2 spectrum**: secondary substrates show mixed
  kinetics and nucleophile-dependent ionization; solvent nucleophilicity
  (Swain–Scott $n$ parameter) and ionizing power (Winstein $Y$) quantify.

### 6.2 Elimination

- **E2**: concerted anti-periplanar H/C–LG departure, second-order,
  stereospecific (anti); bulky base favors Hofmann product (less
  substituted alkene); Zaitsev product from small bases.
- **E1**: carbocation intermediate, first-order, same rearrangement
  signature as SN1; competes with SN1.
- **E1cb**: carbanion intermediate when α-H is acidic (carbonyl, nitro);
  isotope effect on C–H cleavage; common in aldol condensations.
- Substitution vs elimination partition depends on base strength,
  temperature (elimination has higher $E_a$ → favored at high T), and
  substrate class.

### 6.3 Carbonyl addition and acyl substitution

- Nucleophilic addition to C=O: tetrahedral intermediate; acid catalysis
  via protonated carbonyl; cyanohydrin, bisulfite, organometallic
  additions.
- Acyl substitution (ester/amide hydrolysis): addition–elimination;
  leaving group departure from tetrahedral intermediate; acyl–O vs alkyl–O
  cleavage distinguished by isotopic labeling.
- Enamine/iminium catalysis (organocatalysis): covalent catalysis via
  iminium ion activation of carbonyls (MacMillan, List — Nobel 2021).

### 6.4 Pericyclic reactions (concerted, no intermediates)

Electrocyclic reactions, cycloadditions ([2+2], [4+2] Diels–Alder,
[3+2]), sigmatropic shifts ([1,5]-H, Cope, Claisen), ene reactions.
Selection rules governed by orbital symmetry:

- **Woodward–Hoffmann rules**: thermal pericyclic reactions proceed via
  Hückel (4n+2) aromatic or Möbius (4n) antiaromatic TS topology as
  appropriate; photochemical reactions invert the rules (one electron
  promoted).
- **Frontier molecular orbital (FMO) theory** (Fukui): the interaction
  between HOMO of one component and LUMO of the other determines allowedness;
  secondary orbital interactions explain stereoselectivity (endo rule in
  Diels–Alder).
- Diels–Alder: suprafacial–suprafacial [4+2], thermally allowed;
  stereospecific (cis principle), often endo-selective kinetically.
- [2+2] cycloaddition: thermally forbidden suprafacial–suprafacial;
  occurs photochemically or via stepwise diradical/zwitterion pathways
  (ketene + alkene is an exception — orthogonal π systems permit thermal
  [2+2]).

### 6.5 Electron transfer

- **Outer-sphere**: reactants do not share a bridging ligand; rate governed
  by donor–acceptor coupling and reorganization.
- **Inner-sphere**: bridged precursor complex; atom transfer accompanies
  electron transfer.
- **Marcus theory**: for outer-sphere ET,
  $$\Delta G^\ddagger = \frac{(\Delta G^\circ + \lambda)^2}{4\lambda}$$
  where $\lambda$ is the **reorganization energy** (inner-sphere +
  solvent). Rate:
  $$k_{ET} = \kappa\,\nu\,e^{-\Delta G^\ddagger/RT},\qquad
  \nu = \frac{2\pi}{h}H_{AB}^2\frac{1}{\sqrt{4\pi\lambda k_BT}}
  \exp\left(-\frac{\lambda}{4k_BT}\right)$$
  (nonadiabatic/semiclassical form). Predicts the **inverted region**:
  for very exergonic reactions ($-\Delta G^\circ > \lambda$), rate
  decreases again — verified experimentally in flash-quench and
  electrochemical studies. Self-exchange rates span ~10⁰–10⁵ M⁻¹ s⁻¹
  depending on solvent reorganization (ferrocenium ~10⁵ M⁻¹ s⁻¹ in MeCN,
  Co(NH₃)₆³⁺/²⁺ slow ~10⁻⁶ M⁻¹ s⁻¹ — orders-of-magnitude differences
  illustrate λ control).
- **Proton-coupled electron transfer (PCET)**: concerted or stepwise ET +
  PT; extremely fast when intramolecular (H-bonded donor–acceptor);
  mechanism revealed by KIEs and pH-rate profiles.

### 6.6 Radical chain and non-chain radical mechanisms

- Chain: initiation/propagation/termination (D026 §6.4). Selectivity
  determined by relative propagation rate constants; e.g., chlorination of
  methane is unselective (~1:3.8 primary:secondary statistics corrected by
  reactivity ratios ~5:1 for Cl• vs Br• ~1600:1 — bromination is far more
  selective because its propagation is more endothermic/late-TS).
- Non-chain: homolysis induced by light, peroxides, or redox initiators;
  cage recombination (~10⁻¹⁰–10⁻⁹ s solvent cage) vs escape; cage effect
  measured by scavenger studies.
- Radical clock: unimolecular radical rearrangement with known
  $k$ as internal clock measures competition rates — e.g., 5-hexenyl
  radical cyclization $k \approx 10^5$–$10^6$ s⁻¹ at 25 °C (values depend
  on conditions; (unverified) exact figure varies by source).

### 6.7 Acid–base mechanisms

- **Specific acid/base catalysis**: rate depends on [H⁺] or [OH⁻] itself
  (pre-equilibrium protonation).
- **General acid/base catalysis**: rate depends on buffer species;
  Brønsted relation:
  $$k_{\mathrm{obs}} = k_0 + k_{HA}[HA] + k_{A^-}[A^-]$$
  General-acid catalysis of enolization, hydrolysis etc. is common.
- **Proton transfer rates**: diffusion-limited for favorable thermodynamics,
  $k \sim 10^{10}$–$10^{11}$ M⁻¹ s⁻¹ (Kresge's work); Marcus-type theory
  for proton transfer (Solvent + inner-sphere reorganization, analogous to
  ET). Eigen–Weller mechanism for excited-state proton transfer:
  encounter complex → proton transfer → separation.
- **pH-rate profiles**: log k vs pH reveals speciation of catalytic acid
  forms; sigmoidal breaks identify pKa values of catalytic groups.

### 6.8 Organometallic catalytic cycles

The elementary steps of coordination catalysis:

1. **Oxidative addition**: M(0) or M(II) inserts into σ bond; increases
   metal oxidation state by 2, coordination number by 2.
2. **Migratory insertion**: alkyl/aryl migrates to coordinated alkene/CO;
   forms M–C bond and new C–C bond.
3. **β-Hydride elimination**: syn-coplanar requirement; reverse of insertion.
4. **Reductive elimination**: two ligands couple, oxidation state drops 2;
   often the product-forming step.
5. **Ligand association/dissociation**, **oxidative addition of H₂**,
   **hydrogenolysis**, **transmetalation** (cross-coupling), **
   carbometallation**.

Examples: Wilkinson's catalyst RhCl(PPh₃)₃ hydrogenation (oxidative
addition of H₂, migratory insertion of alkene, reductive elimination of
alkane); Ziegler–Natta TiCl₄/AlEt₃ ethylene/propylene polymerization
(cossee mechanism); Heck/Suzuki/Negishi cross-couplings (oxidative
addition → transmetalation/migratory insertion → β-H elimination or
reductive elimination); Grubbs Ru carbene olefin metathesis (Chauvin
mechanism — metallacyclobutane intermediate); hydroformylation (Co/Rh,
migratory insertion of alkene into M–H then CO insertion then H₂
hydrogenolysis).

### 6.9 Enzymatic mechanisms (introductory)

Michaelis–Menten kinetics:
$$v = \frac{V_{\max}[S]}{K_M+[S]},\qquad V_{\max}=k_{\mathrm{cat}}[E]_0$$
$K_M$ approximates the dissociation constant of ES when $k_{\mathrm{cat}}
\ll k_{-1}$; $k_{\mathrm{cat}}/K_M$ is the second-order rate constant for
reaction at low [S]. Enzymes achieve rate accelerations up to ~10¹⁷–10²⁰
over uncatalyzed reactions by combining proximity/orientation, transition-
state stabilization (strain, desolvation), acid–base catalysis, covalent
catalysis (covalent intermediates, e.g., serine proteases), and metal
cofactor chemistry. Detailed treatment in D031/D081.

### 6.10 Worked mechanism case studies

#### 6.10.1 The acetaldehyde chain — deriving the 3/2-order rate law

Thermal decomposition of acetaldehyde, $\mathrm{CH_3CHO} \to
\mathrm{CH_4} + \mathrm{CO}$, shows the classic chain signature: rate
$\propto [\mathrm{CH_3CHO}]^{3/2}$ (and pressure-dependent orders in its
oxidative variants). The Rice–Herzfeld mechanism explains it:

- Initiation (unimolecular homolysis): $\mathrm{CH_3CHO} \to
  \mathrm{CH_3^\bullet} + \mathrm{CHO^\bullet}$, rate
  $R_i = k_i[\mathrm{CH_3CHO}]$.
- Propagation: $\mathrm{CH_3^\bullet} + \mathrm{CH_3CHO} \to
  \mathrm{CH_4} + \mathrm{CH_3CO^\bullet}$; then
  $\mathrm{CH_3CO^\bullet} \to \mathrm{CH_3^\bullet} + \mathrm{CO}$
  (the acyl radical decarbonylates rapidly).
- Termination: $2\,\mathrm{CH_3^\bullet} \to \mathrm{C_2H_6}$ or wall
  quenching, rate $k_t[\mathrm{CH_3^\bullet}]^2$.

Steady state on methyl radicals: radical production $R_i$ balances
termination, $[\mathrm{CH_3^\bullet}] \approx (k_i[\mathrm{CH_3CHO}]/
k_t)^{1/2}$. Product (methane) formation runs through the propagation
step: $r_{\mathrm{CH_4}} = k_p[\mathrm{CH_3^\bullet}][\mathrm{CH_3CHO}]
\propto [\mathrm{CH_3CHO}]^{1/2}[\mathrm{CH_3CHO}] =
[\mathrm{CH_3CHO}]^{3/2}$. **The 3/2 order is direct evidence for a
chain mechanism with unimolecular initiation** — no concerted or simple
stepwise mechanism produces a fractional order.

#### 6.10.2 SN1/SN2 diagnostic decision procedure

Given an observed rate law and product profile, the substitution
mechanism is constrained as follows:

| Observation | Interpretation |
|---|---|
| $r = k[\mathrm{RX}][\mathrm{Nu}^-]$, complete inversion | SN2 — concerted backside attack |
| $r = k[\mathrm{RX}]$, racemization + rearranged products | SN1 — free carbocation |
| $r = k[\mathrm{RX}]$, partial racemization + some inversion | Borderline SN1 — solvent-separated/ion-pair intermediates |
| Rate independent of [Nu] but nucleophile identity changes products | SN1 with nucleophile trapping of carbocation |
| Primary KIE on C–H(D) at α-carbon, second-order rate | E2 (concerted elimination) or SN2 with significant C–H rehybridization |
| Rearrangement (1,2-hydride/alkyl shift) in products | Carbocation intermediate (SN1/E1) — rearrangement is faster than capture |

Example: solvolysis of optically active 2-bromooctane in aqueous ethanol
gives mostly racemic alcohol plus rearranged olefins and a small amount
of inverted product — the fingerprint of an ion-pair mechanism in which
some carbocation returns to inverted configuration before escaping.
Contrast with methyl bromide + hydroxide: clean second-order kinetics,
strict inversion — textbook SN2.

#### 6.10.3 E1cb and carbonyl condensation

When the α-proton of a carbonyl compound is sufficiently acidic (pKa ≈
10–20 for simple ketones/esters in water), base can remove it before
the leaving group departs, giving an **E1cb** (carbanion/enolate
intermediate) mechanism. In aldol condensation:

1. $\mathrm{CH_3COCH_3 + OH^- \rightleftharpoons CH_2=C(O^-)CH_3 + H_2O}$
   (fast pre-equilibrium; enolate formation).
2. Enolate attacks a second carbonyl: $\mathrm{CH_2=C(O^-)CH_3 +
   R_2C=O \to}$ alkoxide of a $\beta$-hydroxy carbonyl.
3. Proton transfers and dehydration give the α,β-unsaturated carbonyl.

Diagnostic: deuterium at the α-position gives a primary KIE if enolate
formation is rate-limiting; the reaction is accelerated by general base
catalysis and retarded by competing water; and the product skeleton
retains both carbonyl carbons — distinguishing it from acyl-substitution
pathways. Enzymatic analogs appear in D081 (aldolase, triose phosphate
isomerase).

#### 6.10.4 Pericyclic case study: Diels–Alder stereospecificity

The thermal [4+2] cycloaddition of (E,E)-1,4-dimethyl-1,3-butadiene with
maleic anhydride proceeds suprafacially on both components: both diene
substituents end up cis on the newly formed cyclohexene ring, and the
anhydride retains its cis geometry — the **cis principle**. This is
predicted by FMO theory: interaction between the diene HOMO and the
dienophile LUMO is symmetry-allowed (both suprafacial), and secondary
orbital overlap between the diene termini and the anhydride carbonyl π
system favors the **endo** transition state kinetically even though the
exo product is often more stable — a kinetic-vs-thermodynamic control
example in action (§3.3). Excitation inverts the orbital occupancy and
hence the selection rules (D030 §5).

#### 6.10.5 SNAr mechanism: the Meisenheimer complex

Nucleophilic aromatic substitution at an sp² carbon proceeds by a
two-step **addition–elimination** mechanism that is mechanistically
unrelated to SN2 (no concerted backside attack is geometrically
possible):

1. **Addition**: the nucleophile attacks the ipso carbon, generating a
   resonance-stabilized anionic σ-adduct — the **Meisenheimer complex**
   (arenide). For p-nitrochlorobenzene + methoxide:
   $$\mathrm{O_2N\!-\!C_6H_4\!-\!Cl + CH_3O^- \to
   [\,O_2N\!-\!C_6H_4(\!\cdot\!CH_3O)\!-\!Cl\,]^-}$$
   with negative charge delocalized onto the nitro group and ring
   carbons (the nitro group is essential — it stabilizes the anionic
   intermediate and is what makes SNAr feasible at all).
2. **Elimination**: chloride leaves, restoring aromaticity — the driving
   force for step 2.

Rate law: $r = k_{\mathrm{add}}[\mathrm{ArX}][\mathrm{Nu}^-]$ under
conditions where addition is rate-limiting (typical when the Meisenheimer
complex is high-energy); when the complex accumulates, saturation
kinetics appear, $r = k_{\mathrm{elim}}[\text{complex}]$, and the observed
order in nucleophile falls below one. Kinetic evidence: second-order
kinetics, absence of C–H primary KIEs (the C–H bonds are untouched),
UV-Vis/NMR detection of the colored Meisenheimer intermediate, and
strong acceleration by electron-withdrawing groups ortho/para to the
leaving group (Hammett ρ values around +2 to +4 — among the largest
known, consistent with development of a full negative charge in the TS).

**Contrast — the benzyne (elimination–addition) pathway**: aryl halides
*without* activating EWGs cannot stabilize a Meisenheimer complex; under
strong base (NaNH₂/NH₃) they instead undergo elimination of HX to a
**benzyne** intermediate, then nucleophilic addition to the strained
triple bond. Diagnostics: nucleophile attacks both positions of the
benzyne giving mixtures (e.g., mixtures of positional isomers from
chlorobenzene + NaNH₂), no dependence on EWGs, and isotopic labeling at
the former ipso carbon shows scrambling. The SNAr vs benzyne
distinction is a standard mechanism-decision problem (§7) and a real
selectivity issue in aromatic chemistry.

#### 6.10.6 Radical clocks and atom-transfer polymerization

The **radical clock** is a unimolecular radical rearrangement of known
rate constant $k_{\mathrm{clock}}$ used as an internal stopwatch to
measure the rate of a competing bimolecular trapping step. Classic
example: the 5-hexenyl radical cyclizes to the cyclopentylmethyl radical
with $k \approx 10^5$–$10^6$ s⁻¹ at 25 °C ((unverified) — values vary
with conditions; consult literature for precise figures). If the radical
is generated in the presence of a trap T at concentration [T], the
product ratio gives

$$k_{\mathrm{trap}} = k_{\mathrm{clock}}\frac{[\text{trap product}]}
{[\text{clock product}]}\cdot\frac{1}{[T]}$$

— converting product ratios into absolute bimolecular rate constants
without any time-resolved measurement. This method established many
radical rate constants (Giese, Ingold) that underlie modern radical
chemistry and controlled polymerization design.

**Atom-transfer radical polymerization (ATRP)** is a catalytic radical
polymerization mechanism: a Cu(I) complex abstracts a halogen atom from
an alkyl halide initiator RX, generating R• and a persistent Cu(II)–X
deactivator. The key mechanistic feature is the **persistent radical
effect**: termination products (dead chains and Cu(II)) accumulate and
suppress further termination, giving "living" characteristics — chains
grow uniformly and can be chain-extended to block copolymers. The
activation/deactivation equilibrium

$$\mathrm{P_n^\bullet + X\!-\!Cu^{II}L_m \rightleftharpoons
P_n\!-\!X + Cu^IL_m}$$

must lie far toward the dormant side for control; the choice of ligand
on Cu (bipyridine, PMDETA, TPMA) tunes both the equilibrium constant
and the deactivation rate, which directly controls dispersity
(Đ = M_w/M_n) of the product. Mechanistically, ATRP exemplifies catalysis
by a **reversible-activation equilibrium** — the same logic appears in
RAFT (reversible addition–fragmentation chain transfer, where a
dithioester mediates degenerative chain transfer) and other degenerative
transfer polymerizations. Industrial relevance: block copolymers for
lithography, thermoplastic elastomers, drug delivery (D037, D065).

#### 6.10.7 Photoredox catalysis: oxidative vs reductive quenching

Visible-light photoredox catalysis (D030) cycles a transition-metal or
organic chromophore through excited-state electron transfer:

- **Oxidative quenching**: excited *Cat accepts an electron* from a
  donor (or donates to an acceptor), becoming oxidized; the oxidized
  catalyst is then reduced back by a sacrificial or substrate
  reductant. Net: substrate oxidized, catalyst regenerated.
- **Reductive quenching**: *Cat donates an electron* to an acceptor
  (or accepts from a donor), becoming reduced; re-oxidation closes the
  cycle. Net: substrate reduced.
- **Dual catalysis**: the photoredox cycle generates a radical ion or
  open-shell intermediate that is intercepted by a second catalyst
  (e.g., Ni cross-coupling, organocatalytic enamine activation) — the
  two catalysts handle orthogonal steps (radical generation vs bond
  construction).

Kinetic requirements: excited-state lifetime must exceed the quenching
event ($k_q[Q] \gg 1/\tau_0$), and the Rehm–Weller free energy of ET
must be favorable (Marcus analysis, §8.3, applies directly). Typical
photoredox catalysts: Ir(ppy)₃, [Ir(dF(CF₃)ppy)₂(dtbbpy)]⁺,
Ru(bpy)₃²⁺, 4CzIPN (organic). The mechanism explains both the mild
conditions (room temperature, visible light) and the functional-group
tolerance of modern photoredox synthesis (D019, D049).

### 6.11 C–H activation and carbene/nitrene transfer

Two mechanistic families deserve explicit mention because they dominate
modern methodology development:

- **C–H activation**: direct functionalization of a C–H bond without
  prefunctionalization. Mechanisms include oxidative addition of the
  C–H bond to a low-valent metal (concerted metalation–deprotonation,
  σ-bond metathesis for early metals/d⁰ complexes, 1,2-insertion into
  M–X), followed by functionalization (reductive elimination with R–X
  partner, migratory insertion, or protonolysis). Selectivity is
  governed by a combination of bond dissociation energies (primary >
  secondary > tertiary C–H weaker; benzylic/allylic weakest ~85–90
  kcal mol⁻¹ class values), steric accessibility, and directing-group
  chelation that positions the metal adjacent to the target C–H.
  Mechanistic diagnostics: KIEs (k_H/k_D 2–7 for cleavage in the RDS),
  H/D exchange labeling (reversibility of C–H activation), and
  stoichiometric vs catalytic behavior (many early systems required
  stoichiometric metal — the field's transition to catalysis was a
  mechanism-driven advance).
- **Carbene and nitrene transfer**: metal-carbenes (from diazo
  compounds or N-tosylhydrazones) and metal-nitrenes (from
  azides/phosphinimides) undergo three canonical fates — X–H insertion
  (into C–H, O–H, N–H bonds), cyclopropanation of alkenes, and ylide
  formation (with heteroatom nucleophiles) — plus C–H amination for
  nitrenes. Diastereoselectivity is typically controlled by the metal's
  chiral ligand environment (Rh₂(II) carboxylate dimers are the
  workhorse for enantioselective cyclopropanation and C–H
  functionalization; dirhodium tetracarboxylates — e.g., Rh₂(S-DOSP)₄ —
  set the modern benchmark). The mechanism parallels the organic
  carbene/nitrene chemistry of §5 but with metal coordination
  controlling spin state and steric approach.

Both families illustrate the general principle of §6: modern synthetic
methodology advances by identifying a new elementary step (C–H
oxidative addition, metal-carbene transfer) and then engineering the
catalyst environment to make it turnover-determining rather than
stoichiometric.

## 7. Mechanistic evidence — how mechanisms are established

A mechanism must account for:

1. **Rate law**: orders and rate constant magnitude; elementary steps must
   reproduce observed kinetics under steady-state analysis.
2. **Kinetic isotope effects**: primary KIE ($k_H/k_D$ 2–8) indicates C–H
   (or O–H/N–H) bond cleavage in/near the RDS; absence of KIE rules out
   bond cleavage at the RDS; equilibrium isotope effects on product ratios
   diagnose pre-equilibria.
3. **Stereochemistry**: retention/inversion/racemization patterns;
   anti vs syn elimination; suprafacial vs antarafacial pericyclic
   geometry. Walden inversion cycle historically anchored SN2.
4. **Crossover experiments**: isotopic crossover between two substrate
   molecules distinguishes intra- vs intermolecular mechanisms.
5. **Intermediate trapping**: direct observation (UV-Vis, EPR, NMR,
   MS, femtochemistry) or trapping with nucleophiles/scavengers.
6. **Product distribution and rearrangements**: carbocation rearrangement
   fingerprints, hydride shifts, ring expansions.
7. **pH, solvent, substituent effects**: Hammett ρ values, Brønsted β,
   solvent isotope effects (k_H2O/k_D2O).
8. **Computational verification**: located TSs must reproduce rate
   constants (TST) and isotope effects (Bigeleisen–Mayer) — modern
   mechanisms are routinely confirmed computationally.

## 8. Linear free energy relationships (LFERs)

Empirical correlations between rate/equilibrium constants of related
reactions and substituent/reactivity parameters. Theoretical basis:
Brønsted relation $eta = \partial\log k/\partial\log K_a$ and the
**Bell–Evans–Polanyi principle**: for a family of reactions, the change
in activation energy is proportional to the change in reaction energy,
$\Delta E_a = \alpha\,\Delta E_r$ with $0<\alpha<1$ (α ≈ 0.5 for many
families).

### 8.1 Hammett equation

$$\log\frac{k}{k_0} = \rho\sigma \quad\text{(rate version)};
\qquad \log\frac{K}{K_0} = \rho\sigma \quad\text{(equilibrium version)}$$

- $\sigma$: substituent constant, defined from ionization of benzoic
  acids in water at 25 °C ($\sigma = \log(K/K_0)$ for m-substituted
  benzoic acid relative to benzoic acid). σ > 0 = electron-withdrawing
  (–NO₂ +0.78, –CN +0.66, –CF₃ +0.43); σ < 0 = electron-donating
  (–OCH₃ −0.27, –CH₃ −0.17); σ = 0 for –H.
- $\rho$: reaction constant measuring sensitivity to electronic effects.
  Positive ρ: rate enhanced by EWG (e.g., base-catalyzed ester hydrolysis
  ρ ≈ +2.5; SN2 of benzoates ρ ≈ +2.0). Negative ρ: rate enhanced by EDG
  (acid-catalyzed ester hydrolysis ρ ≈ −0.2 to −1.0; electrophilic
  aromatic substitution ρ for σ+ scale can be negative-large).
- **σ+ scale** (Brown–Okamoto): for reactions with direct conjugation to
  reaction center (e.g., solvolysis of cumyl chlorides); σ− scale for
  reactions where negative charge develops adjacent to substituent.
- Hammett plots diagnose mechanism: a break from linearity or change in
  ρ at certain substituents signals a mechanism change.

**Worked example.** Base-catalyzed hydrolysis (saponification) of
substituted ethyl benzoates has $\rho \approx +2.5$. For the
p-nitro derivative ($\sigma_{para} = +0.78$):

$$\log(k/k_0) = 2.5 \times 0.78 = 1.95 \;\Rightarrow\;
k/k_0 = 10^{1.95} \approx 89$$

— the p-NO₂ ester hydrolyzes ~90 times faster than ethyl benzoate,
because the electron-withdrawing group stabilizes the developing
negative charge on the alkoxide oxygen in the tetrahedral TS (and is
conjugated through the ring, so the reaction follows the standard σ
scale). The m-NO₂ ester ($\sigma_m = +0.71$) gives $k/k_0 =
10^{1.78} \approx 60$; the p-methoxy ester ($\sigma = -0.27$) gives
$k/k_0 = 10^{-0.675} \approx 0.21$, i.e. ~5 times slower. (Hammett ρ
values and σ constants are classical; exact figures vary slightly by
conditions — consult original tabulations for precision.)

If instead the same ester hydrolyzed by an **acid-catalyzed** pathway,
the relevant TS has positive charge development near the reaction
center and ρ is near zero to slightly negative — plotting both datasets
against one σ axis gives two different slopes, itself evidence of two
mechanisms.

### 8.2 Other LFERs

- **Taft equation**: separates polar ($\rho^*\sigma^*$), steric ($\delta
  E_s$), and resonance ($\psi h$) contributions: $\log(k/k_0) =
  \rho^*\sigma^* + \delta E_s$.
- **Grunwald–Winstein**: $\log(k/k_0) = mY + lN$ — solvent ionizing power
  $Y$ and nucleophilicity $N$.
- **Brønsted α/β**: catalysis by acids/bases.
- **Swain–Scott nucleophilicity**: $n$ scale from solvolysis rates.
- **Charton steric parameter**, **Hansch hydrophobic** (biochemistry).

### 8.3 Marcus theory (quantitative)

See §6.5. The Marcus parabola: $\Delta G^\ddagger = (\Delta G^\circ+
\lambda)^2/4\lambda$. Applications: electron transfer in proteins
(bleomycin, photosynthesis reaction centers — D031/D032), electrochemical
kinetics (D028), PCET, and OLED/organic electronics charge transfer.

**Worked example.** Take a bimolecular outer-sphere electron transfer
with $\Delta G^\circ = -40$ kJ mol⁻¹ and reorganization energy
$\lambda = 80$ kJ mol⁻¹ at 298 K:

$$\Delta G^\ddagger = \frac{(\Delta G^\circ + \lambda)^2}{4\lambda}
= \frac{(-40 + 80)^2}{4 \times 80} = \frac{1600}{320} = 5.0\ \mathrm{kJ\,mol^{-1}}$$

—a small barrier, so $k_{ET}$ approaches the adiabatic/diffusion
limit (~10¹⁰ M⁻¹ s⁻¹ in fluid solution). Now scan $\Delta G^\circ$:

| $\Delta G^\circ$ / kJ mol⁻¹ | $\Delta G^\ddagger$ / kJ mol⁻¹ |
|---|---|
| −20 | (−20+80)²/320 = 11.3 |
| −40 | 5.0 |
| −60 | (20)²/320 = 1.25 |
| −100 | (−20)²/320 = 1.25 |
| −160 | (−80)²/320 = 20.0 |

The barrier falls to zero at $\Delta G^\circ = -\lambda = -80$ kJ mol⁻¹
(the activationless point) and **rises again for more exergonic
reactions** — the Marcus inverted region. This counterintuitive
prediction (more driving force → slower ET) was verified
experimentally and is a triumph of the theory; it also sets design
rules for photosensitizers and electron donors in photoredox catalysis
(D030).

## 9. Reaction networks

### 9.1 Structure

A network = set of species {S_i} and elementary reactions {R_j} with
stoichiometric coefficients $\nu_{ij}$. The **stoichiometric matrix**
$\mathbf{N}$ (species × reactions) encodes the network; its left null
space gives conservation laws (elements, charge, conserved cofactors);
its right null space gives steady-state flux distributions.

### 9.2 Kinetic modeling

- Mass-action kinetics: $d[S_i]/dt = \sum_j \nu_{ij}k_j\prod_l[S_l]^{|\nu_{lj}|}$.
- Steady state for intermediates (QSSA) or rapid-equilibrium approximations
  reduce dimensionality.
- **Sensitivity analysis**: which $k_j$ most affects observables
  ($\partial \ln y/\partial \ln k_j$); guides mechanism refinement.
- **Stiffness**: networks with timescales spanning ns–years are stiff;
  implicit solvers (CVODE, LSODA) required.

### 9.3 Network motifs

- **Chains and cycles**: autocatalysis (product catalyzes its own
  formation, e.g., formose reaction, some polymerizations).
- **Feed-forward/feedback inhibition**: enzyme regulation (D081).
- **Branch points**: product-determining steps; chemoselectivity and
  regioselectivity are network-level questions.
- **Metabolic networks**: genome-scale models with ~10³ reactions,
  analyzed by flux balance analysis assuming steady state and optimality
  of a biomass objective (D082).

### 9.4 Atmospheric and combustion examples

- Tropospheric oxidation networks: OH-initiated chains, NOx/VOC coupling;
  hundreds of species, thousands of reactions; constrained by measured
  rate constants (IUPAC/JPL evaluations).
- Combustion: hydrocarbon oxidation mechanisms (GRI-Mech for CH₄,
  ~53 species/325 reactions; larger mechanisms ~1000+ species for
  practical fuels); generated algorithmically by RMG.

### 9.5 Case study: the Chapman ozone mechanism

A minimal but instructive network — stratospheric ozone chemistry
(D043):

1. $\mathrm{O_3} + h\nu \to \mathrm{O_2} + \mathrm{O(^3P)}$ (photolysis;
   the Chapman cycle's null cycle)
2. $\mathrm{O(^3P)} + \mathrm{O_2} + M \to \mathrm{O_3} + M$
   (reformation — steps 1+2 sum to nothing)
3. $\mathrm{O_3} + \mathrm{O(^3P)} \to 2\,\mathrm{O_2}$

Net of 1+2+3: $2\,\mathrm{O_3} \to 3\,\mathrm{O_2}$ — ozone destruction.
The Chapman mechanism alone predicts too little ozone loss, which
historically revealed missing catalytic cycles. The dominant catalytic
cycle is NOx-mediated:

- $\mathrm{NO} + \mathrm{O_3} \to \mathrm{NO_2} + \mathrm{O_2}$
- $\mathrm{NO_2} + \mathrm{O(^3P)} \to \mathrm{NO} + \mathrm{O_2}$

Net: $\mathrm{O_3} + \mathrm{O(^3P)} \to 2\,\mathrm{O_2}$ — identical to
Chapman's step 3, but NO is regenerated, so a single NO molecule
catalyzes many ozone destructions (a **catalytic network motif**: the
catalyst appears on both sides and cancels in the stoichiometric sum).
This is exactly the network structure analyzed by steady-state kinetics:
$[\mathrm{NO}]$ is set by the balance of production (N₂O₅, N₂O
photolysis, lightning) and loss (OH + NO₂ → HNO₃), and sensitivity
analysis shows ozone loss is most sensitive to the
$\mathrm{NO + O_3}$ rate constant — which is why JPL/IUPAC evaluations
of that single rate coefficient carry disproportionate weight in
atmospheric models. The same catalytic-cycle logic underlies the
ClOx/BrOx ozone-depletion cycles (D043, D045).

### 9.6 Worked example: steady state in a linear two-intermediate chain

For the network A → I₁ → I₂ → P with first-order steps $k_1, k_2, k_3$
(and no reverse steps), steady state on intermediates gives:

$$\frac{d[I_1]}{dt} = k_1[A] - k_2[I_1] = 0 \Rightarrow [I_1] = \frac{k_1}{k_2}[A]$$
$$\frac{d[I_2]}{dt} = k_2[I_1] - k_3[I_2] = 0 \Rightarrow [I_2] = \frac{k_2}{k_3}[I_1] = \frac{k_1}{k_3}[A]$$

Product formation rate $r_P = k_3[I_2] = k_1[A]$ — the overall rate
equals the **first** step's rate regardless of $k_2, k_3$: the slowest
early step controls flux (the network analog of the rate-determining
step). If instead step 2 were slowest ($k_2 \ll k_1, k_3$), then $[I_1]$
accumulates until its consumption matches production and the same
algebra gives $r_P \approx k_2[I_1]_{ss}$ — the steady-state flux is
set by the smallest effective rate constant along the path. This
"weakest link" principle is the foundation of metabolic control
analysis and of catalyst design: improving the RDS step helps;
improving already-fast steps does not.

### 9.7 Oscillatory networks

The kinetic theory of oscillating reactions (D026 §6.7) has a direct
network-level formulation. In stoichiometric-matrix terms, an
oscillator is a network whose positive steady state becomes unstable
through a **Hopf bifurcation**: the Jacobian
$J_{ij} = \partial \dot S_i/\partial S_j$ evaluated at steady state
acquires a pair of complex-conjugate eigenvalues with positive real
part, and trajectories are attracted to a stable limit cycle.

Diagnostic signatures in data:

- **Period and amplitude** roughly independent of initial conditions
  (limit-cycle property — perturbations decay back to the same orbit).
- **Phase resetting**: a perturbation shifts the oscillation phase but
  not its period — exploited in cardiac pacemaker and circadian-clock
  models.
- **Excitability**: in the subcritical regime the same network shows a
  stable steady state that fires a single large excursion after a
  supra-threshold kick — the FitzHugh–Nagumo caricature of nerve
  spikes and of Belousov's excitable disks.

The Field–Körös–Noyes analysis of the BZ reaction showed that
oscillation requires the interplay of a fast autocatalytic branch
(production of the activator X in the Oregonator) and a slow negative
feedback (reduction of the catalyst), with timescale separation of
roughly two orders of magnitude. Stoichiometric network analysis
(Feinberg's **deficiency theory**) provides algebraic criteria —
network deficiency, conservation laws, and kinetic complexity — that
predict whether a given topology *can* admit oscillations or multiple
steady states before any rate constants are chosen.

### 9.8 Autocatalytic and self-organization networks

- **Autocatalysis**: species catalyze their own formation. In matrix
  form the simplest motif is a reaction whose rate depends on its own
  product: $\mathrm{A + P \to 2P}$, $r = k[A][P]$. Network consequences:
  sigmoidal conversion curves with induction periods, sensitivity of the
  timing to initial catalyst concentration, and (in open systems)
  bistability — the same autocatalytic core appears in prion aggregation
  models, crystallization, and the formose reaction (the base-catalyzed
  condensation of formaldehyde to sugars, which produces complex
  product distributions through a large autocatalytic network).
- **Cross-catalysis and mutual catalysis**: two species each catalyze
  the other's formation ($\mathrm{A \to B}$, $\mathrm{B \to A}$ with
  mutual rate enhancement) — the core of hypercycle models in origin-of-
  life theory and of synthetic genetic oscillators (repressilator,
  D032/D082).
- **Gray–Scott model**: the canonical reaction–diffusion system
  $\mathrm{A + 2X \to 3X}$, $\mathrm{X \to B}$ with feed of A and washout
  of B exhibits stationary patterns, spots, stripes, and spatiotemporal
  chaos depending on feed/kill rates — used as a minimal model for
  pattern formation, Turing instabilities, and (phenomenologically)
  biological patterning.
- **Turing patterns**: reaction–diffusion networks with differential
  diffusivities can destabilize uniform steady states into stationary
  spatial patterns; the BZ system is the experimental chemical paradigm
  (spots, stripes, spirals observed on Petri dishes).

### 9.9 Metabolic network analysis (extended)

Genome-scale metabolic networks (~10³ reactions, ~10³ metabolites in
model organisms) are analyzed by several complementary formalisms:

- **Flux balance analysis (FBA)**: assume steady state
  ($\mathbf{N}\mathbf{v} = 0$), thermodynamic feasibility ($v_i \ge 0$
  for irreversible steps), and optimize a linear objective (biomass
  production). FBA predicts flux distributions without kinetic
  parameters but cannot predict metabolite concentrations or dynamics.
- **Elementary modes / extreme pathways**: the convex cone of feasible
  steady-state flux vectors decomposes into minimal functional units
  (pathways). Every observed flux distribution is a non-negative
  combination of elementary modes; enumerating them reveals all
  network capabilities and redundancies (e.g., alternative routes for
  NADH reoxidation).
- **Metabolic control analysis (MCA)**: sensitivity of a system flux or
  metabolite concentration to each enzyme's activity, quantified by
  **elasticities** and **control coefficients** ($C_i^J =
  \partial\ln J/\partial\ln v_i$, summation theorems $\sum C_i^J = 1$).
  MCA rigorously defines the rate-determining step for networks —
  control is generally *distributed*, not localized, a key result
  correcting the single-RDS intuition of §3.2.
- **Kinetic vs stoichiometric models**: dynamic models (ODEs of mass
  action or Michaelis–Menten rate laws) give concentrations and
  timecourses but require many parameters; hybrid approaches (e.g.,
  ORACLE, MOMENT) bridge the gap. Large-scale kinetic models of
  central carbon metabolism now routinely reproduce experimental
  isotope-labeling data.

These tools transfer directly to chemical manufacturing networks
(D071): a plant flowsheet is a stoichiometric network with kinetic
rate laws, and FBA-style analysis identifies bottleneck reactions and
redundant pathways for process intensification.

### 9.10 Worked example: branching selectivity in a radical mini-network

Consider a branched oxidation scheme (schematic, coefficients
illustrative):

- Initiation: $\mathrm{RH + O_2 \xrightarrow{k_i} R^\bullet + HO_2^\bullet}$
  (rate $R_i = k_i[\mathrm{RH}][\mathrm{O_2}]$)
- Propagation 1 (chain transfer): $\mathrm{R^\bullet + O_2 \to ROO^\bullet}$
  ($k_1$); propagation 2: $\mathrm{ROO^\bullet + RH \to ROOH + R^\bullet}$
  ($k_2$) — regenerates R•, so each cycle consumes one RH and one O₂.
- Branching side reaction: $\mathrm{ROO^\bullet \to RO^\bullet + O}$
  ($k_b$); $\mathrm{RO^\bullet + RH \to ROH + R^\bullet}$ ($k_3$) —
  produces an extra R•, i.e. branching.
- Termination: $2\,\mathrm{R^\bullet} \to \mathrm{R_2}$ ($k_t$);
  $\mathrm{R^\bullet + ROO^\bullet \to ROOR}$ ($k_t'$).

Apply steady state to the two carriers R• and ROO•. With
$[\mathrm{RH}] = 1.0$ M, $[\mathrm{O_2}] = 0.21$ M (air-equivalent), and
hypothetical constants $k_i = 10^{-4}$, $k_1 = 10^{6}$, $k_2 = 1.0$,
$k_b = 0.05$, $k_3 = 10^{3}$, $k_t = 10^{9}$, $k_t' = 10^{9}$
(M⁻¹ s⁻¹ units throughout except where noted):

Steady state on ROO•:
$$k_1[\mathrm{O_2}][R^\bullet] = k_2[\mathrm{RH}][ROO^\bullet]
+ k_b[ROO^\bullet]$$
$k_1[\mathrm{O_2}] = 2.1\times10^{5}$ s⁻¹ per unit [R•]; denominator
$k_2[\mathrm{RH}] + k_b = 1.05$ s⁻¹ →
$[ROO^\bullet] = 2.1\times10^{5}/1.05\,[R^\bullet] \approx
2.0\times10^{5}[R^\bullet]$ — ROO• dominates the radical pool because
its consumption ($\sim$1 s⁻¹) is far slower than its formation
($\sim$10⁵ s⁻¹·[R•]). This is the usual situation in autoxidation:
the peroxy radical is the persistent, low-concentration-but-long-lived
carrier.

Carrier balance on R•: production from initiation and ROO• chemistry
($k_2[\mathrm{RH}][ROO^\bullet] + k_3[\mathrm{RO^\bullet}][\mathrm{RH}]$
— the latter itself produces R• via the branching path, net branching
term $(k_b/k_{-b})$-like amplification) balanced by termination
$2k_t[R^\bullet]^2 + k_t'[R^\bullet][ROO^\bullet]$. Substituting
$[ROO^\bullet] \approx 2\times10^{5}[R^\bullet]$ makes the
cross-termination term dominant: effective termination rate
$\approx k_t'[R^\bullet]^2 \times 2\times10^{5}$. The radical
concentration then follows $[R^\bullet]_{ss} \approx
(R_i/2\times10^{14})^{1/2}$ — tiny, but the *product formation rate*
$r_{\mathrm{ROOH}} = k_2[\mathrm{RH}][ROO^\bullet]$ can be substantial
because the ROO• pool is large. The branching parameter
$k_b/(k_2[\mathrm{RH}]) \approx 0.05$ means ~5% of ROO• events divert to
the RO• channel — small per event, but it is what makes the chain
"branched" and sensitizes the overall rate to temperature through the
Arrhenius T-dependence of $k_b$ relative to $k_2$.

The exercise illustrates the general network lesson of §9.6: flux is
controlled by the *slow* interconversion steps ($k_2$, $k_b$), while
fast equilibrating steps ($k_1$) only set intermediate concentrations.
Sensitivity analysis of real mechanisms (CHEMKIN, RMG) formalizes
exactly this bookkeeping across hundreds of steps.

### 9.11 Curtin–Hammett in numbers: when the minor conformer wins

Setup: substrate exists as conformers A (population 90%) and B (10%),
interconverting rapidly (Curtin–Hammett condition: conformer
interconversion $\gg$ product formation). Each conformer gives a
different product through its own transition state:

- A → P_A: $\Delta G^{\ddagger} = 80$ kJ mol⁻¹
- B → P_B: $\Delta G^{\ddagger} = 70$ kJ mol⁻¹ (lower barrier despite
  B being the *minor* conformer — e.g., B places a leaving group axial
  while A holds it equatorial)

Product ratio (relative rates, $RT = 8.314 \times 298 = 2.478$ kJ
mol⁻¹):

$$\frac{[P_A]}{[P_B]} = \frac{0.90\,e^{-80/2.478}}{0.10\,
e^{-70/2.478}} = 9 \times e^{-10/2.478} = 9 \times e^{-4.04}
= 9 \times 0.0176 = 0.158$$

So P_B is formed at ~86% selectivity even though conformer B is only
10% of the population. The 10 kJ mol⁻¹ barrier advantage
($\Delta\Delta G^{\ddagger}$) translates to a factor $e^{4.04} \approx
57$ in rate, overwhelming the 9:1 population deficit. This is the
quantitative statement of Curtin–Hammett (§3.4): **product ratios are
governed by transition-state energies, not ground-state populations**,
provided conformers equilibrate faster than they react. The corollary
— lowering the barrier of the minor-conformer pathway (better leaving
group orientation, neighboring-group assistance) can flip selectivity
entirely, which is exactly how enzyme active sites and chiral catalysts
achieve high selectivity from substrates that are conformationally
heterogeneous.

### 9.12 Flux control coefficients in a linear pathway

For the consecutive irreversible scheme
$\mathrm{S \xrightarrow{k_1} I \xrightarrow{k_2} P}$ at steady state,
the pathway flux is $J = k_1[S] = k_2[I]$. The flux control coefficient
of step $i$ is the fractional response of flux to a fractional change
in that step's rate constant:

$$C_i^J = \frac{\partial \ln J}{\partial \ln k_i}$$

For this two-step linear chain the coefficients can be derived exactly:
steady state gives $[I] = k_1[S]/k_2$, and since $J = k_2[I]$ depends
on both constants through the constraint that I accumulates, one finds
$C_1 = k_2/(k_1+k_2)$, $C_2 = k_1/(k_1+k_2)$ — note they sum to 1
(the **summation theorem** of metabolic control analysis).

Worked numbers: $k_1 = 0.020$ s⁻¹, $k_2 = 0.050$ s⁻¹ →
$C_1 = 0.050/0.070 = 0.714$, $C_2 = 0.020/0.070 = 0.286$.
Interpretation: a 1% increase in $k_1$ raises flux by 0.71%; the same
1% increase in $k_2$ raises it only 0.29%. Step 1 "controls" flux, but
step 2 is not negligible — distributed control is the norm.

**Sensitivity test**: increase $k_2$ tenfold ($0.50$ s⁻¹):
$C_1 = 0.50/0.52 = 0.962$, $C_2 = 0.038$. Flux is now ~96% controlled
by step 1 — the classic "rate-limiting step" limit. Conversely doubling
$k_1$ raises flux only modestly because control shifts toward step 2.
This is why simply "making the slow step faster" has diminishing
returns: once one step dominates the control coefficients, further
acceleration of other steps barely moves the flux. Metabolic engineers
use exactly this arithmetic to identify which enzyme to overexpress —
the one with the largest $C_i^J$, not necessarily the slowest
$k_{cat}$ (§9.9, D081).

### 9.13 The SN1 ion-pair network: why rate law and product law decouple

The $\mathrm{S_N1}$ mechanism is best written as a *network* of
equilibria and steps, not a single elementary reaction:

$$\mathrm{R\!-\!X} \;\xrightleftharpoons[k_{-1}]{k_1}\;
\underbrace{\mathrm{R^+X^-}}_{\text{contact ion pair}} \;\xrightleftharpoons{}
\underbrace{\mathrm{R^+||X^-}}_{\text{solvent-separated}} \;\xrightleftharpoons{}
\underbrace{\mathrm{R^+ + X^-}}_{\text{free ions}} \;\xrightarrow{k_n}
\mathrm{ROH/ROEt}$$

Three kinetic consequences fall directly out of the network topology:

1. **Rate law**: if ionization ($k_1$) is rate-determining and every
   ion pair eventually yields product, $r = k_1[\mathrm{RX}]$ —
   independent of nucleophile identity and concentration. Experiment
   confirms: solvolysis rates of t-butyl halides are unchanged by
   adding azide or other good nucleophiles.
2. **Product distribution**: products form at the *product-determining
   step* — capture of the ion pair by solvent/nucleophile — so the
   ROH:ROEt ratio depends on relative nucleophilicity and solvent
   composition, *not* on the rate law. Rearranged products (from
   hydride/alkyl shifts in the carbocation) likewise reflect ion-pair
   dynamics before solvent escape.
3. **Common-ion and salt effects**: added $\mathrm{X^-}$ suppresses
   ionization through the reverse steps (mass-action on the equilibria),
   lowering $k_{obs}$ — a network-level prediction testable by kinetics.

This rate/product decoupling is the cleanest experimental demonstration
that a "mechanism" is a network with multiple timescales: the
rate-determining transition state and the product-determining
intermediate need not coincide, and confusing them is the most common
error in mechanism assignment (D017, D063).

### 9.14 Metabolic control analysis: elasticities in numbers

Elasticity coefficient: $\varepsilon_S^v = (\partial \ln v/\partial \ln
S)$ — how sensitively a step responds to its substrate. For a
Michaelis–Menten step, $v = V_{\max}[S]/(K_m + [S])$ gives
$\varepsilon_S^v = K_m/(K_m + [S])$: it approaches 1 at
$[S] \ll K_m$ (unsaturated, first-order-like) and 0 at
$[S] \gg K_m$ (saturated, zero-order-like).

Worked pathway: two-step chain, step 1 unsaturated ($\varepsilon \approx
1$, first-order in S), step 2 saturated ($[S]_2 \gg K_m$, $\varepsilon
\approx 0$). The flux response to an external signal acting on step 1:

$$\frac{d\ln J}{d\ln S} = C_1^J \varepsilon_1 + C_2^J \varepsilon_2$$

With $C_1 = 0.714$, $C_2 = 0.286$, $\varepsilon_1 = 1.0$,
$\varepsilon_2 = 0.05$: response $= 0.714 + 0.014 = 0.73$. So a 10%
increase in substrate S raises pathway flux ~7.3% — less than the
10% naive expectation, because part of the signal is buffered by the
saturated downstream step. This is the quantitative content of
"rate-limiting" thinking: flux sensitivity is a *product* of control
and elasticity, and both must be computed (summation and connectivity
theorems of MCA; D031, D081).

### 9.15 Timescale separation and network stiffness

Reaction networks spanning fast equilibria and slow chemistry are
*stiff*: e.g., proton transfer $k \sim 10^{10}$ M⁻¹ s⁻¹ vs bond
isomerization $k \sim 10^{-2}$ s⁻¹ — a timescale ratio of $10^{12}$.
Numerical consequence: explicit integrators require step sizes
$\Delta t \lesssim 1/k_{\max} \sim 10^{-10}$ s, making a 1-hour
simulation need ~$10^{13}$ steps — impossible. Implicit or quasi-
steady-state reduction (project out the fast modes, keep the slow
manifold) is mandatory; this is why QSSA (§6.2 of D026) and
enzyme-kinetic reductions exist. The same separation underlies the
photochemical two-timescale problem (D030 §12.6): a femtosecond
excitation feeding hour-long thermal follow-up is the extreme case of
stiffness, handled identically by mode elimination. Diagnostic: a
network is stiff when its Jacobian eigenvalues span many orders of
magnitude; the slowest eigenvalue sets the observable dynamics, the
fastest sets the required timestep.

### 9.16 Steady-state vs pre-equilibrium: a numerical comparison

Mechanism: $\mathrm{A \xrightleftharpoons[k_r]{k_f} I \xrightarrow{k} P}$
with $k_f = 100$ s⁻¹, $k_r = 10$ s⁻¹, $k = 1.0$ s⁻¹, $[A] \approx$ const
(excess A, pseudo-first-order).

**Pre-equilibrium approximation** (assumes $k_r \gg k$): the first step
equilibrates with $K = k_f/k_r = 10$, so $[I] = 10[A]$ and
$J = k[I] = 10[A]$.

**Steady-state approximation** (only assumes $d[I]/dt \approx 0$):
$k_f[A] = (k_r + k)[I] \Rightarrow [I] = \dfrac{100}{10+1}[A] = 9.09[A]$,
giving $J = 9.09[A]$ — a **9% underestimate** of the pre-equilibrium
value.

The discrepancy arises because the drain $k = 1$ s⁻¹ is 10% of the
reverse rate $k_r = 10$ s⁻¹ — not negligible, so the "equilibrium" is
pulled off balance. As $k$ decreases the two converge: at $k = 0.01$
s⁻¹, QSSA gives $[I] = 100/10.01 = 9.99[A]$ vs equilibrium $10[A]$
(0.1% error). **Rule of thumb**: pre-equilibrium requires
$k_{\mathrm{forward\ out\ of\ I}} \ll k_{\mathrm{back}}$ — i.e., the
intermediate returns to reactants much faster than it proceeds to
product. When in doubt, use QSSA: it is valid whenever the intermediate
is consumed slowly relative to its formation *and* relaxation
($k_r + k \gg$ observable rate), a weaker condition than full
equilibration.

### 9.17 Ester hydrolysis: a pH-rate profile as a mechanism diagnostic

For ester hydrolysis the observed first-order rate constant is a sum of
parallel channels:

$$k_{\mathrm{obs}} = k_w + k_H[\mathrm{H^+}]$$

where $k_w$ is the water (neutral) attack channel and $k_H$ the
specific-acid-catalyzed channel. Hypothetical but typical values:
$k_w = 1.0\times10^{-5}$ s⁻¹ (t½ ≈ 19 h at 25 °C), $k_H = 0.10$
M⁻¹ s⁻¹.

- **pH 2** ($[\mathrm{H^+}] = 10^{-2}$ M): $k_{\mathrm{obs}} =
  10^{-5} + 10^{-3} = 1.01\times10^{-3}$ s⁻¹ → t½ ≈ 11 min.
- **pH 5**: $k_{\mathrm{obs}} = 10^{-5} + 10^{-6} = 1.1\times10^{-5}$
  s⁻¹ → t½ ≈ 17.5 h.
- **pH 7**: $k_{\mathrm{obs}} \approx 10^{-5}$ s⁻¹ → t½ ≈ 19 h —
  pH-independent plateau.

The rate–pH profile has slope −1 at low pH (acid catalysis) and slope 0
at neutral pH (water attack). The **mechanism switches** at the
crossover $[\mathrm{H^+}] = k_w/k_H = 10^{-4}$ M (pH 4): below it,
protonated ester is attacked; above it, hydroxide/water attack
dominates. This is the experimental logic of specific-acid catalysis:
a log(rate) vs pH plot with slope −1 *proves* the catalyst is H⁺
itself (not a general acid, which would show buffer-dependent
behavior — the distinction worked out in D005 §catalysis and D017).
The same additivity-of-parallel-paths formalism governs every
pH-rate profile in enzymology (§6.9, D081).

### 9.18 Discriminating mechanisms from kinetic data: consecutive vs parallel

Two candidate mechanisms for A → P with observed intermediate I:

- **Consecutive**: $\mathrm{A \to I \to P}$, $k_1 = 0.02$, $k_2 = 0.05$
  s⁻¹ → $[I]$ rises to max 0.218 M at t = 30.5 s then falls
  (D026 §17.9).
- **Parallel**: $\mathrm{A \to I}$ ($k_a = 0.02$) and $\mathrm{A \to P}$
  ($k_b = 0.03$) independently, with I stable → $[I](t) =
  (k_a/(k_a+k_b))[A]_0(1 - e^{-(k_a+k_b)t}) = 0.40(1-e^{-0.05t})$,
  monotonically approaching 0.40 M with no maximum.

**Discrimination**: at t = 20 s, consecutive gives
$[I] = 0.667(e^{-0.4} - e^{-1.0}) = 0.667(0.670-0.368) = 0.201$ M;
parallel gives $0.40(1-e^{-1.0}) = 0.253$ M. At t = 60 s: consecutive
$[I] = 0.667(e^{-1.2}-e^{-3.0}) = 0.667(0.301-0.0498) = 0.168$ M
(*decreasing*); parallel $[I] = 0.40(1-e^{-3}) = 0.380$ M
(*still increasing*). A single late-time measurement of whether [I] is
rising or falling distinguishes the topologies — the qualitative
difference (maximum vs plateau) is more robust than any single rate
constant. This is the network-analogue of model selection in §11: fit
both ODE systems, compare residuals, and prefer the simpler topology
consistent with the data (Occam via kinetics).

### 9.19 Rate-law order ≠ molecularity: a pre-equilibrium counterexample

A rate law $r = k_{\mathrm{obs}}[\mathrm{A}][\mathrm{B}]$ looks
bimolecular, but consider the mechanism
$\mathrm{A + B \rightleftharpoons I} \xrightarrow{k} \mathrm{P}$ with
fast pre-equilibrium ($K = [I]/([A][B])$) and slow product formation:

$$r = k[I] = kK[A][B]$$

The observed rate law is second order overall — yet the rate-determining
step is *unimolecular* in I (one molecule decomposes). The molecularity
of the RDS is read from the *elementary step*, not the empirical rate
law; the orders of A and B in $r$ reflect their stoichiometry in the
*equilibrium* that forms I, not collisions in the RDS. Conversely, a
truly bimolecular RDS $\mathrm{A + B \to TS \to P}$ gives the same
rate law. Kinetic orders alone cannot distinguish these — only
additional evidence (KIE on each reactant, solvent/pressure effects,
computed barriers) can. This is why mechanism assignment always
combines rate law + isotope effects + LFERs + computation rather than
any single observable (§7); the rate law is a constraint on the network
topology, not a photograph of it.

## 10. Structure–property relationships in mechanisms

- **Leaving group ability** ∝ conjugate-acid pKa (weaker base leaves
  better): pKa(HOTs) ≈ −2.8 vs pKa(H₂O) ≈ 15.7 → tosylate >> water as LG.
- **Nucleophilicity** in protic solvents tracks polarizability and basicity;
  in aprotic solvents tracks basicity more strongly (solvation controls).
- **Steric accessibility**: buried carbons react slowly (SN2 at neopentyl
  ~10⁵ times slower than at n-butyl — order-of-magnitude estimate,
  (unverified) exact factor varies).
- **Conformational effects**: anti-periplanar requirement for E2;
  chair-like TSs in cyclohexanes; Curtin–Hammett population–reactivity
  decoupling.
- **Electronic effects**: substituent constants (Hammett) predict rate
  changes quantitatively when mechanism is unchanged.

## 11. Experimental and computational methods

(Methods summarized in D026 §10; mechanism-specific additions below.)

- **Isotopic labeling**: ¹³C, ¹⁵N, ¹⁸O, D tracers; MS and NMR locate
  atoms in products; crossover experiments (mix labeled/unlabeled).
- **KIE measurements**: intermolecular (competition) and intramolecular
  (product ratio) methods; temperature dependence gives ZPE/entropy of TS.
- **Fast spectroscopy**: stopped-flow, flash photolysis, EPR for radicals,
  time-resolved IR for intermediates; femtosecond methods resolve TSs.
- **Crystallography**: enzyme–inhibitor and intermediate complexes
  (transition-state analogs) reveal geometry.
- **Computational**: DFT/QM TS location + IRC; ab initio MD for dynamics;
  Marcus parameters from electronic coupling calculations; machine-learned
  PESs for complex networks.

## 12. Advanced mechanistic concepts

- **Dynamic effects**: recrossing, nonequilibrium effects, nonstatistical
  dynamics — TST fails when trajectories recross the barrier or when
  intramolecular vibrational energy redistribution (IVR) is slow
  (small molecules, low pressures).
- **Non-adiabatic chemistry**: reactions crossing electronic surfaces
  (avoided crossings, conical intersections in photochemistry).
- **Ambimodal dynamics**: single TS leading to multiple products via
  bifurcations on the PES downstream of the saddle (observed in
  terpenoid and some pericyclic reactions).
- **Mechanochemical mechanisms**: force-induced reactivity (D096).
- **Electrochemical mechanisms**: EC, ECE, EE mechanisms in cyclic
  voltammetry (D028).

## 13. Applications

- Rational catalyst design (D029): modifying ligand electronics/sterics
  tunes each elementary step.
- Drug design: mechanism-based enzyme inhibitors (e.g., penicillin
  acyl-enzyme trap, omeprazole acid activation), covalent inhibitors.
- Polymerization control: living/controlled radical polymerization
  mechanisms enable block copolymers (D065).
- Atmospheric and combustion modeling for emissions and fire safety.
- Metabolic engineering: rewiring networks by enzyme choice (D082).

## 14. Safety

- Mechanistic studies often involve pyrophoric organometallics, toxic
  gases (CO, NOₓ, PH₃), peroxide-forming solvents, and cryogens; handle
  per institutional chemical hygiene (D093).
- Radical initiators (AIBN, peroxides) require cold storage and careful
  handling; runaway polymerization risk in concentrated monomer solutions.
- No operational detail for hazardous synthesis; reference authoritative
  safety sources for specific compounds.

## 15. Frontier research

- Direct observation of transition states and bond making/breaking
  (attosecond science, ultrafast electron diffraction).
- Mechanism elucidation by automated self-driving labs combining
  microfluidic synthesis, inline analytics, and ML (D099).
- Dynamic and nonequilibrium effects beyond TST in enzymatic and
  materials chemistry.
- Quantum tunneling in enzymatic H-transfer at physiological
  temperatures.
- Network-level design: de novo pathway design for chemical manufacturing
  and CO₂ utilization.

## 16. Cross-disciplinary connections

- **D026**: kinetics foundations (rate laws, TST).
- **D017**: physical organic tools (Hammett, LFERs, solvent effects).
- **D018**: stereochemical consequences of mechanism.
- **D028**: electrochemical mechanisms (ECE etc.).
- **D029**: catalytic cycles are mechanisms by definition.
- **D030**: photochemical mechanisms (Norrish, pericyclic photochemistry).
- **D063**: radical mechanisms in depth.
- **D064**: asymmetric catalysis mechanisms.
- **D071/D082**: reaction engineering and metabolic networks.
- **D054/D055**: molecular dynamics and ultrafast spectroscopy.

## 17. Glossary (selected)

- **Elementary step**: single molecular event; molecularity = reactant count.
- **Mechanism**: proposed sequence of elementary steps for an overall reaction.
- **Intermediate**: species formed and consumed within the mechanism.
- **Transition state**: saddle-point configuration (see D026).
- **Rate-determining step**: slowest step controlling overall rate.
- **Pre-equilibrium / steady-state**: approximations for intermediates.
- **KIE**: kinetic isotope effect.
- **Hammett equation**: $\log(k/k_0)=\rho\sigma$.
- **Curtin–Hammett**: product ratio set by TS energies, not ground-state populations.
- **LFER**: linear free energy relationship.
- **Reorganization energy** $\lambda$: Marcus parameter for ET/PT barriers.
- **Reaction network**: coupled set of elementary reactions.
- **Stoichiometric matrix**: species × reaction coefficient matrix.
- **FMO theory**: frontier molecular orbital analysis of pericyclic allowedness.
- **QSSA**: quasi-steady-state approximation for intermediates.
- **Radical clock**: unimolecular timer for measuring radical reaction rates.
- **Meisenheimer complex**: anionic σ-adduct intermediate in SNAr
  addition–elimination at aromatic carbon.
- **Benzyne mechanism**: elimination–addition route to aryl substitution
  via strained aryne intermediate.
- **Persistent radical effect**: accumulation of persistent radical
  species suppresses termination — enables living radical polymerizations.
- **ATRP**: atom-transfer radical polymerization; reversible halogen
  abstraction by metal complex controls radical concentration.
- **Photoredox quenching**: oxidative vs reductive excited-state electron
  transfer cycles in photocatalysis.
- **Limit cycle**: closed periodic orbit in phase space — the
  mathematical signature of a chemical oscillator.
- **Hopf bifurcation**: parameter-driven onset of oscillation when a
  steady state loses stability.
- **Stoichiometric network analysis / deficiency theory**: algebraic
  criteria (Feinberg) predicting multiple steady states and oscillations
  from network topology.
- **Flux balance analysis (FBA)**: steady-state optimization of
  metabolic/chemical networks without kinetic parameters.
- **Metabolic control analysis**: distributed control coefficients for
  network flux sensitivity.
- **Elementary mode**: minimal steady-state flux vector generating a
  functional pathway in a reaction network.
- **Gray–Scott model**: canonical activator–substrate reaction–
  diffusion system producing Turing-like patterns.

## 18. Major equations summary

1. Elementary rate laws: $r=k[A]^m[B]^n$ (molecularity = m+n for elementary)
2. Two-step QSSA: $k_{\mathrm{obs}} = k_1k_2/(k_{-1}+k_2)$
3. Pre-equilibrium: $k_{\mathrm{obs}} = k_2K_1$ (K₁ = k₁/k₋₁)
4. Parallel rates: $k_{\mathrm{obs}} = k_a+k_b$; competition ratio $k_a/k_b = [P_a]/[P_b]$
5. Curtin–Hammett: $[P_1]/[P_2] = e^{-(G_{TS1}^\ddagger-G_{TS2}^\ddagger)/RT}$
6. Hammett: $\log(k/k_0) = \rho\sigma$; Taft: $\log(k/k_0)=\rho^*\sigma^*+\delta E_s$
7. Grunwald–Winstein: $\log(k/k_0) = mY + lN$
8. Marcus: $\Delta G^\ddagger = (\Delta G^\circ+\lambda)^2/4\lambda$;
   $k_{ET} = \kappa\nu e^{-\Delta G^\ddagger/RT}$
9. Michaelis–Menten: $v = V_{\max}[S]/(K_M+[S])$; $V_{\max}=k_{\mathrm{cat}}[E]_0$
10. Bell–Evans–Polanyi: $\Delta E_a = \alpha\Delta E_r$, $0<\alpha<1$
11. Network ODE: $d[S_i]/dt = \sum_j \nu_{ij}k_j\prod_l[S_l]^{|\nu_{lj}|}$
12. Bigeleisen–Mayer KIE: $k_L/k_H = \frac{\nu_L^\ddagger}{\nu_H^\ddagger}\prod_i\frac{u_{iH}}{u_{iL}}\frac{\sinh(u_{iL}/2)}{\sinh(u_{iH}/2)}\times\mathrm{EXC, ZPE\ factors}$
    (full expression in transition-state theory texts)
13. SNAr rate: $r = k_{\mathrm{add}}[\mathrm{ArX}][\mathrm{Nu}^-]$
    (addition-limited); saturation kinetics when Meisenheimer complex
    accumulates.
14. Radical-clock trap rate: $k_{\mathrm{trap}} = k_{\mathrm{clock}}
    \times([\text{trap}]/[\text{clock}])/ [T]$.
15. Oscillator stability: Hopf bifurcation when Jacobian eigenvalues
    cross the imaginary axis; limit-cycle period/amplitude from
    nonlinear integration.
16. Autocatalytic motif: $r = k[A][P]$ for A + P → 2P; logistic
    conversion with induction period.
17. FBA constraint set: $\mathbf{N}\mathbf{v} = 0$, $v_i \ge 0$
    (irreversible), optimize linear objective.
18. MCA summation theorems: $\sum_i C_i^J = 1$,
    $\sum_i C_i^X = 0$ for intermediate concentrations.

## 19. Bibliography (canonical sources)

- March, J. *Advanced Organic Chemistry* (mechanism chapters; standard
  reference for substitution/elimination/pericyclic mechanisms).
- Anslyn, E. V.; Dougherty, D. A. *Modern Physical Organic Chemistry*
  (LFERs, physical organic methods).
- Carey, F. A.; Sundberg, R. J. *Advanced Organic Chemistry* Part A
  (mechanisms, stereochemistry).
- Ingold, C. K. *Structure and Mechanism in Organic Chemistry* (classic).
- Hammett, L. P. *Physical Organic Chemistry* (1940) — original LFER source.
- Woodward, R. B.; Hoffmann, R. *The Conservation of Orbital Symmetry*
  (1970).
- Fukui, K. *Frontier Orbitals and Organic Chemical Reactions* (1982).
- Marcus, R. A. reviews on electron transfer; Marcus theory Nobel lecture (1993).
- Knowles, J. R. reviews on enzyme mechanisms.
- RMG software documentation (reaction mechanism generation).

(Citation details to be verified by bibliography agent AC.)
