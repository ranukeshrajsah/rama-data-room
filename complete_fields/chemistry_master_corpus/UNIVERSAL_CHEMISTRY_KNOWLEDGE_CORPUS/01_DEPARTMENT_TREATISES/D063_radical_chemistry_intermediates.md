---
title: "D063 — Radical Chemistry and Reactive Intermediates"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D063_radical_chemistry_intermediates.md
document_type: document
last_reviewed: 2026-11-24
---
# D063 — Radical Chemistry and Reactive Intermediates
- Domain ID: D063
- Department: XIII — Advanced Organic and Synthetic Science
- Version: 0.2
- Created: 2026-11-24
- Authoring Agent: M
- Status: draft
- Cross-references: D016, D017, D026, D027, D029, D030, D018, D064

## 1. Definition and scope

Radical chemistry is the study of reactions proceeding through species with
unpaired electrons — carbon-centered radicals (R·), heteroatom-centered
radicals (RO·, RS·, NR·), radical cations and anions, triplet states, and
chain carriers. Reactive intermediates more broadly include carbenes,
nitrenes, carbanions, carbocations, ylides, and biradicals; this domain
emphasizes radicals and other high-energy intermediates that do not fit the
polar (ionic) paradigm of classical organic chemistry.

Scope includes: radical generation and initiation, propagation/termination
kinetics of chain reactions, radical rearrangements and cyclizations,
stereoelectronic requirements, radical-polar crossover, modern methods
(photoredox, electrochemistry, atom-transfer radical addition/polymerization
ATRA/ATRP), and the role of radicals in combustion, atmospheric chemistry,
biochemistry, and polymer chemistry (see D065).

## 2. Historical development

- **Early observations:** Gomberg's triphenylmethyl radical (1900),
  flash photolysis of organic radicals (Norrish, 1930s–50s), and the
  acceptance of radical mechanisms paralleled polymer science (Staudinger
  proposed macromolecules; Mayo/Walling measured chain kinetics).
- **Kharasch era (1930s–1940s):** Morris Kharasch showed peroxide effects
  on HBr addition to alkenes (anti-Markovnikov) and initiated systematic
  radical chemistry; the "Kharasch effect" is a named reaction.
- **Free-radical substitution:** Dow process for phenol (ca. 1920s,
  industrial radical hydroxylation), radical halogenation, and the
  discovery of radical intermediates in pyrolysis.
- **ESR spectroscopy:** Zavoisky (1944) discovered electron spin resonance;
  ESR became the definitive tool for radical detection and characterization
  (hyperfine coupling to nuclei).
- **Modern era:** atom-transfer radical polymerization (ATRP, Matyjaszewski/
  Sawamoto/Miyaura, 1990s), reversible addition–fragmentation chain
  transfer (RAFT, 1998), photoredox catalysis (MacMillan/Yoon, ~2008–2011),
  electrochemical radical generation, and visible-light-initiated
  transformations — radicals are now mainstream synthetic tools rather
  than curiosities.

## 3. Mathematical and physical foundations

### 3.1 Structure and stability
- Carbon radicals are planar or near-planar at the radical center;
  pyramidalization increases with electron-withdrawing substituents
  (α-heteroatom-substituted radicals pyramid). Configurational stability:
  simple alkyl radicals invert rapidly (barrier ~3–6 kcal/mol class;
  verify) — they are generally configurationally labile; persistent/
  stabilized radicals (e.g., triphenylmethyl, nitroxides) can be resolved.
- Radical stabilization energy order (general): tertiary > secondary >
  primary; allylic/benzylic > alkyl; α-heteroatom (O, N, S) radicals are
  stabilized by lone-pair donation; carbonyl α-radicals moderately
  stabilized; perfluoroalkyl radicals stabilized by polar effects.
- Bond dissociation energies (BDE) control radical chemistry:
  C–H ~98–105 kcal/mol (primary ~101, secondary ~98.5, tertiary ~96.5;
  allylic/benzylic lower ~85–90; O–H in water ~119, phenol ~87);
  these are approximate literature values (verify per substrate).

### 3.2 Kinetics of chain reactions
A radical chain has three stages:

- **Initiation:** generation of radicals from initiator (peroxide, AIBN,
  light, electrochemistry, metal reductant) — rate Ri (mol L⁻¹ s⁻¹).
- **Propagation:** radical + substrate → product + new radical; cycle
  continues. Rate of product formation Rp.
- **Termination:** two radicals combine/disproportionate; rate Rt = 2kt[R·]²
  (kt = termination rate constant; factor depends on definition).

Steady-state assumption: d[R·]/dt ≈ 0 → rate of initiation = rate of
termination → Ri = 2kt[R·]² (if initiation produces 2 radicals with
efficiency f). Solving: [R·] = (Ri/2kt)^(1/2), and the kinetic chain
length ν = Rp/Ri (or Rp/Rt at steady state). ν can be 10²–10⁶ in efficient
chains — one initiator radical can produce millions of product molecules.

This framework underlies polymerization kinetics (see D065 for Mayo
equation) and selectivity in radical reactions: the ratio of propagation
rates determines product distribution.

### 3.3 Selectivity — the reactivity–selectivity principle
For radical halogenation, selectivity is governed by relative rates of
hydrogen abstraction × number of equivalent hydrogens. Chlorination is
unselective (reactivity ratios modest); bromination is highly selective
(tertiary >> secondary > primary) because the bromine abstraction step is
endothermic and late-transition-state — Hammond postulate: late TS samples
radical stability. Fluorination is violent/unselective. These selectivity
trends are textbook-established.

### 3.4 Stereoelectronics
- 5-exo-trig radical cyclizations are favored over 6-endo (Beckwith
  guidelines); 6-endo-trig is disfavored for radicals (unlike cations).
- Chair-like transition states in cyclohexyl radical reactions give
  predictable stereochemistry (e.g., axial H abstraction preferences).
- Polar effects: nucleophilic radicals add to electron-poor alkenes;
  electrophilic radicals (e.g., ·CF3, ·CCl3) to electron-rich alkenes.
- Captodative stabilization: radicals bearing both donor and acceptor
  substituents are unusually stable.

## 4. Atomic and molecular structure of intermediates

- **Alkyl radicals:** sp² planar (fast inversion); ESR shows α-hydrogens
  coupling (~22 G for methyl radical; verify); hyperfine coupling to
  13C (~38 G methyl; verify).
- **Vinyl/aryl radicals:** sp², ESR-detectable; vinyl radicals have high
  inversion barriers.
- **Acyl radicals:** RCO· decarboxylate readily (BDE considerations);
  generated from acyl peroxides/anhydrides or by HAT from aldehydes.
- **Nitroxides (R2N–O·):** persistent radicals, ESR triplets (14N I=1);
  used as radical traps and in ATRP/RAFT mediators (TEMPO).
- **Radical cations:** formed by one-electron oxidation (photoinduced
  electron transfer PET, electrochemistry, chemical oxidants); e.g.,
  amine radical cations deprotonate to α-amino radicals — key in
  photoredox α-amino C–H functionalization.
- **Carbenes/nitrenes/ylides:** adjacent intermediate classes — carbenes
  (singlet/triplet), nitrenes, carbonyl ylides; see D027 for fuller
treatment. Brief overlap here because radical-polar and radical-cycloaddition
mechanisms interconvert.

## 5. Classification

- **By generation method:** thermal homolysis (peroxides, AIBN), photolysis
  (direct or sensitized), electrochemical oxidation/reduction, metal-mediated
  (atom transfer, halogen atom transfer), redox (HAT, SET), enzymatic
  (ribonucleotide reductase, cytochrome P450 — see D031/D032).
- **By center:** carbon-centered (most common), oxygen-centered (alkoxy,
  peroxy, phenoxy), nitrogen-centered (aminyl, aminoxyl), sulfur-centered
  (thiyl), phosphorus-centered, halogen atoms (Cl·, Br·), metal-centered.
- **By fate:** chain carriers (propagation), persistent (TEMPO, galvinoxyl,
  triphenylmethyl), transient (most carbon radicals, lifetimes µs–ns).
- **By spin state:** doublet radicals (one unpaired e⁻) dominate; triplet
  biradicals in photochemistry (see D030); quartet in some metal systems.

## 6. Laws and principles

- **BDE thermochemistry:** bond breaking/formation energetics control
  feasibility; endothermic steps have late TSs (Hammond); exothermic
  have early TSs.
- **Hammond postulate:** TS resembles nearer-energy species.
- **Polar effects in radical reactions:** nucleophilic vs electrophilic
  radicals; captodative stabilization.
- **Chain vs non-chain:** most synthetic radical reactions are chains;
  stoichiometric radical reactions (e.g., some photoredox cycles are
  non-chain but catalytic).
- **Spin conservation:** photochemical steps must conserve spin (singlet→
  singlet or triplet→triplet); intersystem crossing allowed but slow.
- **Reversibility:** many radical steps are reversible (addition to C=C,
  HAT); equilibrium concentrations of radical intermediates can be
  estimated by BDE differences.
- **Persistent radical effect:** coupling of persistent radical with
  transient radical drives selective product formation (basis of NMP/ATRP).

## 7. Thermodynamics

- Radical formation BDEs: RO–OR ~37 kcal/mol (peroxides), N≡N in AIBN
  fragmentation ~ weak; O–O cleavage of peroxides is facile (low BDE).
- HAT thermodynamics: X–H + Y· → X· + Y–H favorable when BDE(X–H) >
  BDE(Y–H); e.g., Bu3Sn–H (BDE ~78) donates H to C–Br (~70) exothermically.
- Radical addition to alkenes: exothermic by ~20–40 kcal/mol for typical
  C–C bond formation (~85–90 kcal/mol formed vs ~65 broken π-bond? —
  verify); driving force is strong.
- Termination is diffusion-controlled (~10⁹–10¹⁰ M⁻¹s⁻¹ in solution);
  propagation rates vary widely (10⁵–10⁹ M⁻¹s⁻¹).

## 8. Reactions and mechanisms

### 8.1 Radical generation (initiation)

- **Peroxides:** benzoyl peroxide (BPO), di-tert-butyl peroxide (DTBP),
  lauroyl peroxide; homolyze O–O (~37 kcal/mol) on heating; used in
  polymerization initiation (see D065).
- **AIBN:** azobisisobutyronitrile, decomposes ~65–80 °C with N2 loss →
  2·C(CH3)2CN radicals; standard lab initiator.
- **Light:** direct photolysis of peroxides, alkyl halides (C–X homolysis),
  or photoredox catalysis (see 8.7).
- **Redox:** Fe(II)/H2O2 (Fenton), Ce(IV), Mn(III), electrochemical
  oxidation/reduction, metal hydrides.
- **Atom transfer:** alkyl halides + Cu(I) (ATRP), halogen donors.
- **Enzymatic:** ribonucleotide reductase generates thiyl radicals;
  cytochrome P450 uses Fe(IV)=O (see D031).

### 8.2 Chain propagation reactions

- **Halogenation:** Cl2/hν or NBS; radical chain: X· + RH → HX + R·;
  R· + X2 → RX + X·. Selectivity: Cl unselective, Br selective, I
  endothermic (needs driving force). NBS is low-concentration Br2 source
  for allylic bromination.
- **Anti-Markovnikov HBr addition (Kharasch):** HBr + peroxide → Br· adds
  to less substituted carbon (Br· more stable/nucleophilic addition
  preference), then Br· abstracts H → anti-Markovnikov product. Ionic
  (no peroxide) gives Markovnikov. Demonstrates radical vs ionic
  divergence.
- **Radical cyclization:** 5-exo-trig favored; 6-endo-trig disfavored;
  tandem cyclizations (polyene cyclization radical cascades) used in
  terpene synthesis.
- **Radical addition to C=C/C≡C:** intermolecular and intramolecular;
  polarity-matched pairs.
- **HAT (hydrogen atom transfer):** Bu3SnH/AIBN is the classic reagent
  (Barton–McCombie deoxygenation of alcohols via xanthates); modern
  alternatives: (TMS)3SiH (weaker Sn–H analog, less toxic), SmI2,
  nickel catalysis. HAT from aldehydes gives acyl radicals → decarbonylation
  or functionalization.
- **Rearrangements:** [1,2]-shifts in radicals are rare (unlike cations);
  [1,5]-H shifts common; vinylcyclopropane-cyclopentene rearrangement
  radical analog; ring expansions via radical translocation.
- **Radical-polar crossover:** radical cyclization followed by oxidation
  to cation → nucleophilic capture (e.g., radical cyclization/oxidation/
  trapping sequences in synthesis).
- **Fragmentations:** β-scission of alkoxy radicals (Norrish type I),
  Grob-type fragmentation of radical cations.

### 8.3 C–C bond formation via radicals

- **Atom transfer radical addition (ATRA):** alkyl halide + alkene +
  Cu catalyst → 1,1- or 1,2-adduct.
- **Atom transfer radical cyclization (ATRC):** intramolecular ATRA →
  carbocycles/heterocycles with defined stereochemistry.
- **Radical allylation/allyl transfer:** allylstannanes, allylsilanes in
  presence of radical initiators.
- **Ketyl-olefin coupling:** SmI2-mediated radical cyclizations.
- **Photoredox C–C coupling:** α-amino radical + Michael acceptor;
  radical–radical coupling (often unselective unless one partner is
  persistent).

### 8.4 Oxidation and reduction via radicals

- **Oxidative radical generation:** one-electron oxidation of enolates,
  amines (amine radical cations), carboxylates (Kolbe electrolysis),
  and heteroarenes.
- **Kolbe electrolysis:** carboxylate → radical → dimer → R–R; used in
  synthesis and historically in adipic acid production (DuPont process,
  largely replaced by catalytic oxidation).
- **Barton decarboxylation:** thiohydroxamate esters → radical → HAT or
  coupling (Barton–McCombie, Barton decarboxylation).
- **Radical reduction:** Bu3SnH-mediated dehalogenation, radical
  hydrogenation, radical cyclization with HAT termination.

### 8.5 Radical cycloaddition and pericyclic-adjacent

- **Radical [2+2] cycloaddition:** ketene + alkene photochemical; radical
  pathway for strained cyclobutanes.
- **Radical ene reactions:** ene reaction via radical chain.
- **Biradical pathways:** Paternò–Büchi (carbonyl + alkene → oxetane via
  triplet biradical), [2+2] photocycloadditions.

### 8.6 Biological radicals

- **Ribonucleotide reductase:** thiyl radical abstracts H from ribose;
  essential for DNA synthesis (see D031).
- **Cytochrome P450:** Fe(IV)=O (compound I) hydroxylates C–H; mechanism
  debated (radical rebound vs concerted) — see D032.
- **Photosystem II:** tyrosyl radical, Mn cluster — see D081/D031.
- **Vitamin B12:** 5'-deoxyadenosyl radical initiates rearrangements in
  mutases — see D031.
- **DNA damage:** hydroxyl radical from radiolysis; lipid peroxidation
  radical chains in membranes (see D079).

### 8.7 Mechanistic detail for representative radical reactions

**Kharasch anti-Markovnikov addition — mechanism.** In the presence of
a peroxide (e.g., benzoyl peroxide or DTBP), trace HBr generates Br· by
H-atom abstraction from HBr (peroxide O–O homolysis gives RO·, which
abstracts H from HBr). Propagation cycle: (i) Br· adds to the alkene —
regioselectivity is governed by radical stability: Br· adds to the less
substituted carbon so that the more substituted (more stable) carbon
radical results; (ii) the carbon radical abstracts H from a second HBr
molecule, giving the anti-Markovnikov alkyl bromide and regenerating
Br·. The bromine radical adds anti-Markovnikov because the radical
intermediate stability (3° > 2° > 1°) outweighs the polar
Markovnikov preference that dominates the ionic mechanism. Without
peroxide, HBr adds ionically (carbocation) → Markovnikov. The
peroxide effect is a diagnostic test for radical vs ionic pathways —
the same substrate gives opposite regioisomers under the two
mechanisms.

**NBS allylic/benzylic bromination — mechanism.** N-Bromosuccinimide
is a low-concentration, buffered source of Br2 (it maintains a low
steady-state [Br2] by reaction with trace HBr). Trace radical
initiator (peroxide, AIBN, or light) generates Br·; Br· abstracts an
allylic/benzylic H (weakest C–H bond, BDE ~85–90 vs ~98–105 for
ordinary C–H) giving a resonance-stabilized allylic/benzylic radical;
this radical abstracts Br from NBS (or Br2) → allylic bromide +
succinimide radical → H abstraction regenerates NBS. The low [Br2]
prevents addition across the double bond (ionic bromination) —
selective substitution rather than addition. Wohl–Ziegler
bromination is the named reaction.

**Radical cyclization — Beckwith guidelines worked example.** A
6-heptenyl radical (hex-5-en-1-yl radical generated by Bu3SnH/AIBN
from the corresponding halide) cyclizes: the radical center attacks
the terminal alkene intramolecularly. Two modes compete: 5-exo-trig
(radical attacks the nearer alkene carbon, forming a 5-membered ring
with the radical ending exocyclic — then H abstraction gives
methylcyclopentane derivative) vs 6-endo-trig (attacking the distal
carbon, forming a 6-membered ring with endocyclic radical — gives
cyclohexane derivative). Beckwith's empirical rules: for hexenyl
radicals 5-exo-trig is strongly favored (~10:1 or more; exact ratio
substrate-dependent — verify) because the 5-exo TS is earlier and less
sterically encumbered; 6-endo-trig is disfavored for radicals (unlike
for cations where 6-endo is often preferred). The geometric
requirement is that the forming bond and the breaking π-bond align —
the radical center and alkene must adopt a chair-like envelope
conformation; substituents bias the outcome predictably (Beckwith's
chair TS model with axial/equatorial preferences).

**ATRA mechanism example.** Cu(I)/ligand-catalyzed atom-transfer
radical addition: alkyl halide R–X + Cu(I) → R· + Cu(II)–X (halogen
atom abstraction); R· adds to an electron-deficient alkene (e.g.,
acrylate) → new carbon radical; the new radical abstracts X from
Cu(II)–X → product + Cu(I) regenerated. Net: R–X + CH2=CHCO2R′ →
R–CH2–CHX–CO2R′ (1,2-adduct) or R–CH(X)–CH2–CO2R′ depending on
addition regiochemistry. The Cu catalyst mediates reversible X-atom
transfer keeping radical concentration low — the basis of ATRP when
applied to monomers (see D065).

**Photoredox cycle example.** [Ru(bpy)3]2+ absorbs visible light →
long-lived triplet MLCT excited state *Ru(bpy)3²⁺. The excited state
is simultaneously a much stronger reductant and oxidant than the
ground state: ground-state Ru(III)/Ru(II) ≈ +1.29 V vs SCE, excited
*Ru(III)/*Ru(II) ≈ +0.84 V (excited state oxidizes substrates),
and *Ru(III)/Ru(II) ≈ −0.81 V (excited state reduces substrates) —
approximate literature values, verify. Oxidative quench (electron
donation from *Ru²⁺ to an acceptor) or reductive quench (electron
abstraction by *Ru²⁺ from a donor, e.g., an amine) generates Ru(I)
or Ru(III); subsequent SET events on the ground-state ions generate
the desired radical (e.g., α-amino radical from amine oxidation +
deprotonation, or radical anion from aryl halide reduction). The
catalyst is regenerated each cycle — photoredox is catalytic, often
non-chain, with quantum yields <1 typical for energy-wasting cycles.

### 8.8 Worked kinetic problems

The following worked problems illustrate the steady-state chain
formalism of section 3.2. Rate constants used are illustrative
literature-class values and are flagged (unverified) where exact
numbers are quoted; the methodology is exact.

**Problem 1 — steady-state radical concentration and rate of
polymerization.** For a free-radical polymerization of styrene at
60 °C with AIBN initiation: f = 0.6 (initiator efficiency), kd(AIBN)
= 4.0×10⁻⁵ s⁻¹ (t₁/₂ ≈ 4.8 h at 60 °C — approximate literature
value), [I]₀ = 0.02 M, kp(styrene, 60 °C) ≈ 340 M⁻¹s⁻¹,
kt ≈ 1.5×10⁸ M⁻¹s⁻¹ (diffusion-influenced, approximate).

Ri = 2 f kd [I] = 2 × 0.6 × 4.0×10⁻⁵ × 0.02 = 9.6×10⁻⁷ M s⁻¹.

Steady state: [R·] = (Ri/2kt)^(1/2) = (9.6×10⁻⁷ / 3.0×10⁸)^(1/2)
= (3.2×10⁻¹⁵)^(1/2) = 5.66×10⁻⁸ M.

Rp = kp[M][R·] with [M] ≈ 8.7 M (neat styrene, density ~0.91 g/mL,
MW 104 → ~8.7 M): Rp = 340 × 8.7 × 5.66×10⁻⁸ ≈ 1.67×10⁻⁴ M s⁻¹.
Monomer half-life for first-order decay: t₁/₂ = ln2/(kp[R·]) =
0.693/(340 × 5.66×10⁻⁸) ≈ 0.693/1.92×10⁻⁵ ≈ 3.6×10⁴ s ≈ 10 h —
reasonable for bulk styrene at 60 °C with this initiator loading
(order-of-magnitude consistent with industrial practice; exact rates
vary with inhibitors, temperature control, and conversion effects).

Kinetic chain length ν = Rp/Ri = 1.67×10⁻⁴ / 9.6×10⁻⁷ ≈ 174 — each
initiator-derived radical pair produces ~87 propagation cycles per
radical before termination (ν defined per radical generated; if
Ri counts radical pairs, ν ≈ 87 — convention-dependent; flagged).
This illustrates the enormous amplification of radical chains:
a 0.02 M initiator charge produces polymer at ~10⁻⁴ M/s over hours.

**Problem 2 — HAT thermochemistry.** For Bu3Sn–H (BDE(Sn–H) ≈ 78
kcal/mol) abstracting Br from an alkyl bromide (BDE(C–Br) ≈ 70 for
primary, ~68 secondary): ΔH ≈ BDE(C–Br) − BDE(Sn–H) ≈ 70 − 78 =
−8 kcal/mol — exothermic, fast HAT. For abstraction of a stronger
C–H bond (primary C–H BDE ≈ 101): ΔH ≈ 101 − 78 = +23 kcal/mol —
endothermic, slow; this is why Bu3SnH selectively reduces C–Br/C–I
but not ordinary C–H. The Hammond postulate applies: the exothermic
HAT has an early TS resembling reactants; the endothermic one a late
TS resembling products (radical character developed). Modern tin-free
reagents ((TMS)3SiH, BDE(Si–H) ~90–95) are less exothermic donors —
their use requires more forcing conditions or photocatalytic turnover.

**Problem 3 — selectivity in radical chlorination.** For chlorination
of 2-methylbutane at low conversion, relative reactivity per hydrogen:
3°:2°:1° ≈ 5:4:1 (approximate literature ratios; verify). Molecule
has 1×3° H, 2×2° H, 9×1° H. Product fractions: 3°: 5×1=5;
2°: 4×2=8; 1°: 1×9=9. Total 22 → ~23% tertiary chloride, ~36%
secondary, ~41% primary (statistical mixture — chlorination is
unselective). For bromination the per-H reactivity ratio is much
larger (3°:2°:1° ~ 1600:80:1 class — approximate; verify): fractions
≈ 1600 : 160 : 9 ≈ 91% : 9% : 0.5% — bromination is synthetically
useful precisely because of this selectivity. These ratios are
the quantitative expression of the reactivity–selectivity principle
and the Hammond rationale in section 3.3.

**Problem 4 — radical clock.** The classic clock: 5-hexenyl radical →
cyclopentylmethyl radical (5-exo) with k ≈ 1×10⁵ s⁻¹ at 25 °C
(approximate; the precise value depends on substitution — verify).
If a radical intermediate partitions between cyclization (k_cyc) and
H-atom abstraction by Bu3SnH (k_HAT[Bu3SnH]), the product ratio
cyclized:reduced = k_cyc : k_HAT[Bu3SnH]. With [Bu3SnH] = 0.1 M and
k_HAT ≈ 1×10⁶ M⁻¹s⁻¹ (diffusion-ish, approximate), k_HAT[Bu3SnH] ≈
10⁵ s⁻¹ — comparable to k_cyc → ~50:50 partitioning. This is the
quantitative basis of radical clock probes: by calibrating k_cyc and
varying [H-donor], one measures rates of competing steps (used to
time radical lifetimes in mechanism studies and enzyme radical
intermediates).

**Problem 5 — termination rate and radical lifetime.** Continuing
Problem 1: [R·] ≈ 5.7×10⁻⁸ M. The termination rate
Rt = 2kt[R·]² = 2 × 1.5×10⁸ × (5.7×10⁻⁸)² ≈ 9.7×10⁻⁷ M s⁻¹ — equal to
Ri at steady state (as required: initiation = termination). The mean
lifetime of an individual radical against termination is
τ ≈ 1/(2kt[R·]) = 1/(2×1.5×10⁸×5.7×10⁻⁸) ≈ 0.058 s (the factor of 2
accounts for two radicals consumed per termination event).
Each radical survives ~60 ms and undergoes
ν_p = kp[M]·τ ≈ 340×8.7×0.058 ≈ 170 propagation steps — matching
ν ≈ 174 from Problem 1 (consistency check ✓; the small difference
is rounding). This is the physical picture: a radical chain carrier
lives milliseconds-to-seconds and adds hundreds of monomer units
before termination — the origin of high polymer MW from trace
initiator.

**Problem 6 — ATRP equilibrium and rate law.** In ATRP, the dormant
species P–X (polymer halide) and activator Cu(I) are in equilibrium
with active radical P· + Cu(II)–X:
K_ATRP = [P·][Cu(II)–X]/([P–X][Cu(I)]) — typically 10⁻⁷–10⁻⁹ class
(very small, keeping [P·] ~10⁻⁸–10⁻⁹ M). The polymerization rate
Rp = kp[M][P·] where [P·] = K_ATRP·[P–X][Cu(I)]/[Cu(II)–X]. The
total chain-end concentration [P–X] + [P·] ≈ [I]₀ (each initiator
gives one chain in ATRP), so
Rp = kp·K_ATRP·[M][I]₀·[Cu(I)]/[Cu(II)–X]·(fraction dormant).
The persistent radical effect: Cu(II) accumulates (persistent
radical), shifting equilibrium toward dormant species and giving
first-order kinetics in [M] with low, controlled [P·] — narrow MWD
because all chains grow uniformly (Đ ~1.1 achievable). Rate is
controlled by catalyst ratio [Cu(I)]/[Cu(II)] — the "catalyst
tuning" that makes ATRP a living/controlled process (see D065).

**Problem 7 — Mayo equation link (radical polymerization).** The
number-average DPn in FRP is reduced by chain transfer and
termination. For termination by combination, each dead chain contains
two kinetic chains: DPn ≈ 2ν (ν = kinetic chain length) when
combination dominates; for disproportionation DPn ≈ ν; for pure
chain transfer to agent S, DPn = [M]/([S]·Cs-adjusted) — the Mayo
relation 1/DPn = 1/DPn0 + Cs[S]/[M]. Worked: styrene FRP with
DPn0 ≈ 1000 (no CTA) and Cs = 0.5 for a thiol; to get DPn = 200:
1/200 − 1/1000 = 0.004 = 0.5·[S]/[M] → [S]/[M] = 0.008 → ~0.8 mol%
CTA relative to monomer (illustrative Cs; verify per agent). The
Mayo plot intercept gives DPn0 (termination-limited DP) and slope
gives Cs — this is how chain-transfer constants are measured (see
D065 for the polymerization-side treatment).

### 8.10 Radical–polar crossover and non-chain radical reactions

**Radical–polar crossover mechanism.** A radical intermediate is
oxidized (or reduced) to a cation (or anion) which is then trapped by
a nucleophile — combining radical C–C bond formation with polar
functionalization in one pot. Example sequence: radical cyclization of
a hexenyl radical onto an alkene gives a carbon radical; oxidation
by Fe(III) or photocatalyst gives a tertiary carbocation; water or a
nucleophile traps it → hydroxylated/functionalized cyclic product.
The crossover is the key design element in metallaphotoredox catalysis:
Ni(0) does halogen-atom abstraction to generate an alkyl radical
(ATRA-like), the radical adds to an aryl halide-bound Ni(II) complex,
and reductive elimination gives the coupled product — radical
initiation + polar C–C reductive elimination (dual catalysis;
see D064 for asymmetric variants).

**Kolbe electrolysis mechanism.** Carboxylate RCOO− is oxidized at an
anode (E° ~ +2.2 V vs SCE class for acetate — verify) to the carboxyl
radical RCOO·, which decarboxylates (CO2 loss, very fast ~10⁹ s⁻¹
class) to R·; two R· radicals dimerize → R–R. For acetate: 2 CH3COO− →
C2H6 + 2 CO2 + 2 e− (check balance: 2 C2H3O2− → C2H6 + 2 CO2 + 2 e−;
atoms C:4=2+2, H:6=6, O:4=4, charge −2 = −2 ✓). Kolbe is historically
important (adipic acid via electrolysis of potassium adipate —
industrial process largely replaced by catalytic air oxidation);
modern uses include synthesis of medium-ring compounds via intramolecular
Kolbe and polymer electrode materials.

**Non-chain (stoichiometric/catalytic non-chain) radical reactions.**
Not all radical reactions are chains: photoredox cycles where each
radical is generated and consumed within one catalytic turnover
are non-chain but catalytic (one photocatalyst turnover per product
molecule, not per chain). Radical-radical coupling (e.g., two
α-amino radicals coupling) is non-chain — rate is second order in
radical and requires high radical steady-state or trapping by a
persistent radical partner (nitroxide) to be efficient. The
distinction matters for kinetics: chain reactions have induction/
steady-state/termination profiles; non-chain radical reactions have
simple second-order or catalytic kinetics.

### 8.9 Derivation of the steady-state approximation

For completeness, the steady-state assumption used throughout is
derived here. Let R· be the total radical concentration. The rate
equations are:

- Initiation: Ri = 2 f kd [I] (radical production rate).
- Propagation: does not change [R·] (one radical consumed, one
  produced).
- Termination: Rt = 2 kt [R·]² (factor 2 because each event destroys
  two radicals).
- Chain transfer: does not change [R·] (one radical destroyed, one
  created).

d[R·]/dt = Ri − Rt = Ri − 2kt[R·]².

Setting d[R·]/dt = 0 gives [R·]ss = (Ri/2kt)^(1/2) — the
steady-state radical concentration used in Problem 1. The
approximation is valid when propagation is much faster than
initiation/termination (ν >> 1) so [R·] adjusts quickly to the
balance of the slow steps; it fails during induction periods,
autoacceleration (Trommsdorff — see D065), or when initiator
depletion is fast. The relaxation time to steady state is
τ_ss = 1/(4kt[R·]ss) ≈ 0.03 s for Problem 1 — the radical pool
equilibrates in milliseconds while polymerization proceeds over
hours, justifying the quasi-steady-state treatment.

## 9. Structure–property relationships

- **Radical stability ↔ selectivity:** stable radicals (benzylic,
  allylic, α-heteroatom) form preferentially; this governs halogenation
  and HAT site selectivity.
- **Spin density distribution:** ESR hyperfine coupling maps unpaired
  electron density; predicts reactivity toward HAT/electron transfer.
- **Steric shielding:** bulky substituents (e.g., tri-tert-butyl) can
  kinetically stabilize radicals; persistent radicals for trapping.
- **Polar effects:** EWGs make radicals electrophilic; EDGs nucleophilic;
  matching to substrate polarity gives chemoselectivity.

## 10. Experimental methods

- **ESR/EPR spectroscopy:** definitive radical detection; hyperfine
  coupling to H, N, P, metal nuclei; spin traps (DMPO, PBN) for transient
  radicals; in-situ electrochemical ESR.
- **Laser flash photolysis:** ns–µs kinetics of transient radicals;
  measures absolute rate constants.
- **Product analysis:** GC/GC-MS, LC-MS, NMR for product ratios;
  radical clock probes (calibrated rearrangement rates) for timing.
- **Kinetic methods:** chain-length measurements, Mayo plots for
  polymerization (see D065); clock reactions; radical probe reactions.
- **Computational:** DFT for BDEs, spin densities, TS structures;
  master equation for unimolecular fragmentation.

## 11. Quantitative chemistry

- Rate laws: chain kinetics as in section 3.2; Rp = kp[M][R·] for
  propagation; termination Rt = 2kt[R·]².
- Kinetic chain length ν = Rp/Ri; relates to molecular weight in polymer
  chemistry (see D065).
- Arrhenius parameters for propagation/termination are tabulated in
  polymer literature (verify per monomer).
- Selectivity ratios from relative rate data (e.g., chlorination
  reactivity ratios ~5:4:1 for 3°:2°:1° at room temperature — approximate;
  verify).

## 12. Advanced models and frontier research

- **Photoredox catalysis:** excited-state photocatalyst (Ru(bpy)3²⁺,
  Ir(ppy)3, organic dyes like 4CzIPN) undergoes SET to generate radicals;
  enables mild-condition C–H functionalization, decarboxylative coupling,
  metallaphotoredox (Ni/Ir dual catalysis) — see D046/D099 for computation.
- **Electrochemical radical chemistry:** anodic/cathodic generation;
  redox-neutral C–H functionalization.
- **Controlled radical polymerization:** ATRP, RAFT, NMP — living/
  controlled radical polymerization gives defined MW, low dispersity —
  see D065.
- **Radical enzymes and bioinspired catalysis:** metallaphotoredox,
  biomimetic radical relay.
- **Spin chemistry and magnetochemistry:** radical pairs in photosynthesis,
  magnetic field effects on radical reactions (avalanche — speculative).
- **High-pressure and mechanochemical radical generation.**
- **ML-guided radical reaction prediction** (see D047/D099).

## 13. Applications

- **Polymer chemistry:** radical polymerization is the basis of
  polyethylene, polystyrene, PVC, PMMA, polybutadiene, synthetic rubber —
  see D065/D036.
- **Fine chemical synthesis:** C–C bond formation, deoxygenation,
  decarboxylation, cyclization, C–heteroatom coupling.
- **Medicinal chemistry:** late-stage C–H functionalization via
  photoredox; decarboxylative coupling of amino acids; radical
  cyclizations in natural product synthesis.
- **Materials:** radical initiators for adhesives, coatings, composites;
  radical stabilization in OLED materials; spin labels in EPR.
- **Analytical:** radical probes, EPR imaging, spin trapping for
  mechanism studies.
- **Environmental/health:** combustion radicals, atmospheric radical
  chemistry (see D043), lipid peroxidation, oxidative stress — see D079.
- **Energy:** radical intermediates in combustion engines, plasma
  chemistry, photocatalysis.

## 14. Safety and hazards

- Peroxides and AIBN are shock-sensitive/energetic — handle per
  institutional protocols; old peroxides can detonate on concentration.
- Bu3SnH and tin reagents are toxic; modern tin-free alternatives
  preferred.
- Radical reactions can be exothermic; control temperature and addition
  rates for scale-up.
- Some radical intermediates are mutagenic (e.g., in vivo radicals).
- ESR uses microwave radiation — standard safety precautions.
- No operational detail for explosives or energetic materials provided.

## 15. Frontier and open problems

- Selective C(sp3)–H radical functionalization without directing groups.
- Enantioselective radical reactions (radical-polar crossover with chiral
  Lewis acids; see D064).
- Photoredox flow chemistry for scalable radical synthesis.
- Radical mechanisms in enzymatic catalysis still being elucidated.
- Spin-selective radical reactions (radical pair mechanisms in biology).
- Earth-abundant photocatalysts and redox mediators replacing precious
  metals.

## 16. Cross-disciplinary connections

D016/D017 (organic/physical), D026/D027 (kinetics/mechanisms), D029
(catalysis), D030 (photochemistry — radical photochemistry), D031/D032
(biochemistry/chemical biology), D036 (industrial — combustion, polymers),
D043 (atmospheric radicals), D046 (computational), D064 (asymmetric radical
reactions), D065 (polymerization), D079 (environmental radical chemistry).

## 17. Glossary

- **AIBN:** azobisisobutyronitrile, common radical initiator.
- **ATRA/ATRC:** atom-transfer radical addition/cyclization.
- **ATRP:** atom-transfer radical polymerization.
- **BDE:** bond dissociation energy.
- **Bu3SnH:** tributyltin hydride, classic radical HAT reagent.
- **Captodative effect:** stabilization by combined donor+acceptor.
- **ESR/EPR:** electron spin resonance spectroscopy.
- **HAT:** hydrogen atom transfer.
- **Kharasch effect:** anti-Markovnikov HBr addition with peroxides.
- **Kolbe electrolysis:** anodic decarboxylative dimerization.
- **Persistent radical:** long-lived radical (TEMPO, nitroxides).
- **Photoredox:** light-driven single-electron transfer catalysis.
- **RAFT:** reversible addition–fragmentation chain transfer polymerization.
- **Radical clock:** calibrated radical rearrangement for timing.
- **Spin trap:** molecule trapping transient radicals for ESR detection.

## 18. Major equations and quantitative relations

- Steady-state radical concentration: [R·] = (Ri/2kt)^(1/2).
- Kinetic chain length ν = Rp/Ri.
- Rate of propagation Rp = kp[M][R·].
- Termination Rt = 2kt[R·]² (diffusion-controlled ~10⁹–10¹⁰ M⁻¹s⁻¹).
- HAT thermochemistry: ΔH ≈ BDE(X–H) − BDE(Y–H).
- Hammond postulate relating TS position to thermodynamics.
- Arrhenius equation k = Ae^(−Ea/RT) for elementary steps.
- Mayo equation for chain-length/molecular-weight dependence (see D065).

## 19. Bibliography and canonical sources

Canonical references (authors/titles; editions unverified):

- Fleming, *Molecular Orbitals and Organic Chemical Reactions* (pericyclic/
  radical-adjacent theory).
- March, *Advanced Organic Chemistry* (radical reactions).
- Tedder, *Radicals in Organic Synthesis*.
- Roberts, *Free Radicals in Organic Synthesis*.
- Giese, *Radicals in Organic Synthesis: Formation of C–C Bonds*.
- Fischer & Radom, "Substituent Effects on Bond Dissociation Energies"
  (Acc. Chem. Res. 1988) — BDE compilations.
- Reviews in *Chemical Reviews*, *Angewandte Chemie*, *Journal of the
  American Chemical Society*, *Organic Letters*, *Accounts of Chemical
  Research* for photoredox and ATRP/RAFT.

*End of treatise D063 — draft v0.2. Numerical values marked (unverified)
require literature confirmation before citation.*
