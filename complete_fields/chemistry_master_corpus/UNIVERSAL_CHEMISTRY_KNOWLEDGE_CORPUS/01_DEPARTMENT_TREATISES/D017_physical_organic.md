---
title: "D017 — Physical Organic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D017_physical_organic.md
document_type: document
last_reviewed: 2026-11-24
---
# D017 — Physical Organic Chemistry
- Domain ID: D017
- Department: IV — Organic Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: specialist D
- Updated: 2026-11-24 (v0.4 expansion pass: added §12a–12b worked problems — two-substituent Hammett additivity, full Eyring ΔH‡/ΔS‡ decomposition, ZPE-based KIE estimate with tunneling caveat, secondary/SIE/EIE isotope effects, acid–base free-energy cycle with pKa ladder, ΔΔG‡ temperature-dependent selectivity, Grunwald–Winstein solvent estimate, cyclobutene electrocyclic stereospecificity, Curtin–Hammett minor-conformer numerics, effective-molarity entropy bookkeeping, kinetic-vs-thermodynamic control calculation)
- Status: draft
- Cross-references: D016, D018, D026, D027, D046, D047, D051, D054

## 1. Definition and Scope

Physical organic chemistry is the branch of organic chemistry that applies
physical methods and physical theories — thermodynamics, kinetics,
quantum mechanics, spectroscopy — to explain and predict the structure and
reactivity of organic molecules. Where "general" organic chemistry (D016)
enumerates what reactions organic molecules undergo, physical organic
chemistry asks why: how electron density is distributed, how substituents
modulate reactivity, how much energy separates reactants from products, and
how fast reactions proceed. Its tools span pKa scales, Hammett-type
substituent constants, solvent parameter scales, kinetic isotope effects,
linear free-energy relationships (LFERs), and increasingly quantum
chemical computation (D046). This treatise covers acidity/basicity,
electronic and steric substituent effects, thermodynamic and kinetic
frameworks for organic reactions, solvent effects, pericyclic theory at the
level of selection rules, and the methodology of mechanistic studies.

## 2. History

The field crystallized in the early 20th century from several streams:
Arrhenius and van't Hoff supplied thermodynamics and kinetics; the Brønsted
definition of acids/bases (1923, J. N. Brønsted) and the Lewis definition
(1923, G. N. Lewis) gave conceptual frameworks; the Ingold school
(Hughes–Ingold, University College London, ~1920s–1940s) established
mechanistic organic chemistry through kinetic studies of SN1/SN2/E1/E2.
Hammett's σ constants (1935–1938) and later Taft steric/electronic
parameters (1952) quantified substituent effects — the "linear free energy
relationship" (LFER) program. Howard Simmons and Paul Morton studied
hydroboration stereochemistry; Saul Winstein developed the ion-pair
mechanism of solvolysis; George Olah characterized carbocations
spectroscopically (Nobel 1994). Woodward–Hoffmann orbital symmetry rules
(1965) provided a quantum-mechanical basis for pericyclic reactions.
Modern physical organic chemistry integrates computation, ultrafast
spectroscopy, and machine learning.

## 3. Acids and Bases in Organic Chemistry

### 3.1 Definitions

- **Brønsted–Lowry**: an acid donates a proton (H⁺); a base accepts it.
  Every acid has a conjugate base. In water, the autoionization constant
  Kw = [H⁺][OH⁻] = 10⁻¹⁴ at 25 °C defines pH = −log[H⁺].
- **Lewis**: an acid accepts an electron pair; a base donates one. This
  encompasses Brønsted acids (H⁺ is the prototypical Lewis acid) plus
  species without transferable protons: BF₃, AlCl₃, carbocations, metal
  cations. Nucleophiles are Lewis bases; electrophiles are Lewis acids.
- **Borderline cases**: species like water, alcohols act as both acids and
  bases (amphiprotic).

### 3.2 pKa scales and thermodynamic acidity

The acid dissociation constant Ka for HA ⇌ H⁺ + A⁻ is related to the
standard free energy by ΔG° = 2.303RT·pKa (at 298 K, 2.303RT ≈ 5.71 kJ
mol⁻¹ per pKa unit, i.e., a difference of 5.71 kJ/mol per unit pKa). pKa is
therefore a direct measure of thermodynamic acidity. Representative gas-phase
and solution values (solution pKa in water unless noted; approximate values
from standard tables — verify against a current pKa compilation such as the
Bordwell or Evans pKa tables before quoting precisely):

- HI −10, HBr −9, HCl −7 (strong mineral acids, effectively fully ionized)
- H₃O⁺ −1.7
- Protonated alcohols/ethers ~ −2 to −3 (conjugate acids)
- Carboxylic acids ~4–5 (acetic acid 4.76)
- Phenol ~10 (10.0)
- Protonated amines (anilinium) ~4.6
- Thiols ~10–11
- Water 15.7; alcohols ~16–18
- Ammonium ~9.25; aliphatic amines as bases: conjugate acid pKa 10–11
- Terminal alkyne ~25
- Dihydrogen ~35
- Methane >50 (essentially non-acidic in water)

Two factors control acidity: (i) **stability of the conjugate base**
— charge delocalization (carboxylate, phenoxide, enolate) dramatically
lowers pKa; (ii) **polarizability and electronegativity of the atom bearing
the proton**, and (iii) **solvent** — pKa is solvent-dependent; DMSO pKa
values (Bordwell scale) often differ by several units from water values and
are often more diagnostic of intrinsic acidity because DMSO poorly
solvates anions.

**Acidity ladders**: carbon acid acidity increases with the number of
electron-withdrawing/stabilizing groups on the conjugate base:
CH₃–CO–CH₃ (acetone α-H) pKa ~19–20; CH₃–CO–CH₂–CO–CH₃ (β-dicarbonyl)
pKa ~9–11 (acetylacetone ~9); nitroalkanes ~10–17; malonic ester ~13
(two ester groups); cyanide-stabilized carbanions similar. This acidity
ladder underlies enolate, malonate, and nitroalkane chemistry.

### 3.3 Basicity

Basicity is governed by the stability of the conjugate acid and by steric
accessibility of the lone pair. Key trends:

- **Inductive effect**: electron-donating alkyl groups increase basicity:
  in water the order for simple amines is roughly (CH₃)₂NH > CH₃NH₂ >
  (CH₃)₃N ~ NH₃ — the tertiary amine is less basic than expected because
  solvation of the conjugate acid is hindered (in gas phase the order is
  reversed: more alkyl groups → more basic, since solvation is absent).
  This is a classic example of solvation overriding intrinsic basicity.
- **Resonance**: aniline (pKaH ~4.6) is far less basic than cyclohexylamine
  (~10.6) because the lone pair delocalizes into the ring; pyridine is a
  weak base (pKaH ~5.2) with the lone pair in an sp² orbital not part of
  the aromatic sextet.
- **Hybridization**: lone pair in higher s-character orbital is more
  tightly held: basicity order amine (sp³ N) > imine/aniline-type (sp² N)
  in many solvents.
- **Steric effects**: hindered bases (e.g., tert-butoxide, LDA, DBU) are
  used to force kinetic enolate formation or Hofmann elimination.

### 3.4 Acid–base equilibria and the leveling effect

In a given solvent, bases stronger than the solvent's conjugate base are
"leveled": e.g., in water, NaNH₂ produces NH₃, not NH₂⁻ — all stronger
bases give the same effective base, OH⁻ or NH₃. This is why organolithium
and Grignard reagents must be handled in ethereal solvents and why pKa
comparisons across solvents require care.

### 3.5 Predicting acid–base equilibria quantitatively

For HA + B⁻ ⇌ A⁻ + HB, the equilibrium constant is
K = 10^(pKa(HA) − pKa(HB)) — i.e., the equilibrium favors the side with
the weaker acid (higher pKa). Rule of thumb: a gap of ~3 pKa units gives
K ≈ 10³ (>99.9% conversion at equal concentrations); gaps smaller than
~2 units give incomplete conversion that must be driven by excess reagent
or product removal.

Worked examples (aqueous pKa values):

- Can ethoxide (EtO⁻, conjugate acid EtOH pKa ≈ 16) deprotonate
  acetone α-H (pKa ≈ 19–20)? K = 10^(19.5−16) ≈ 10^3.5 ≈ 3×10³ —
  formally favorable, so a measurable enolate concentration exists;
  this is why ethoxide-catalyzed aldol condensations work. However the
  equilibrium is fully reversible and the enolate is quenched by the
  solvent's own proton (proton transfer to/from ethanol is
  diffusion-controlled, ~10¹⁰ M⁻¹s⁻¹). For irreversible, quantitative
  enolate formation, LDA is used: diisopropylamine pKa ≈ 36 (DMSO
  scale) vs acetone ≈ 26.5 (DMSO scale) gives K ~ 10^9 — effectively
  complete and not subject to back-reaction on synthetic timescales.
- Can hydroxide (H₂O pKa 15.7) deprotonate a terminal alkyne
  (pKa ≈ 25)? K = 10^(25−15.7) ≈ 10^9.3 — strongly favorable;
  NaOH/NaOEt cleanly generates alkynyl anions. Conversely, water
  CANNOT deprotonate an alcohol significantly (pKa gap ~0–2) —
  alcohols are only weakly acidic in water (that's why NaOH in water
  gives only a small [RO⁻]).
- Phenol (pKa 10) vs carbonic acid H₂CO₃ (pKa1 ≈ 6.4): carbonate/
  bicarbonate deprotonates phenol favorably (K ≈ 10^3.6); this underlies
  the classic test distinguishing phenols from carboxylic acids and
  explains why phenoxide is stable to CO₂ while carboxylates are not.
- In DMSO (Bordwell scale) absolute pKa values shift by several units
  (e.g., water pKa in DMSO ≈ 32 vs 15.7 in water) but **relative
  orderings of similar acids are largely preserved** — the leveling
  principle means only the solvent's own basicity ceiling changes.
  DMSO is valued because its poor anion solvation makes measured pKa
  closer to "intrinsic" acidity.

## 4. Substituent Effects and Linear Free-Energy Relationships

### 4.1 Electronic effects

- **Inductive effect (–I/+I)**: transmission of charge through σ bonds;
  electronegative atoms/groups withdraw electron density (–I: NO₂, CN, CF₃,
  halogens, carbonyls). Decays rapidly with distance (~1/r dependence in
  simple models).
- **Field effect**: through-space dipole interaction; important for
  conformationally fixed systems.
- **Resonance (mesomeric) effects (±M)**: π donation or withdrawal.
  +M donors: –OH, –OR, –NR₂, –O⁻, halogens (lone-pair donation); –M
  acceptors: –NO₂, –CN, –CHO, –COR, –COOR, –SO₂R. Ortho/para directors
  in electrophilic aromatic substitution directly reflect these effects.

### 4.2 Hammett equation

For reactions whose rate or equilibrium is sensitive to substituent
electronics without steric complications (meta and para positions):

log(k/k₀) = ρσ  (rates)   or   log(K/K₀) = ρσ  (equilibria)

where k₀ is the unsubstituted (H) rate constant, σ is the substituent
constant (defined from benzoic acid ionization, ρ = 1 for that reaction at
25 °C in water), and ρ is the reaction constant measuring sensitivity.
σ values: NO₂ +0.78; CN +0.66; Cl +0.23; H 0; CH₃ −0.17; OCH₃ −0.27
(meta) / −0.12 (para); N(CH₃)₂ strongly negative. σ⁺ constants apply to
reactions involving cationic intermediates (electrophilic aromatic
substitution); σ⁻ to those involving anionic intermediates (nucleophilic
aromatic substitution). Hammett plots diagnose mechanism: a good linear
correlation with ρ consistent with the proposed intermediate supports the
mechanism; deviations indicate steric effects, neighboring-group
participation, or a change of mechanism (e.g., SN1 vs SN2 boundaries).

### 4.3 Taft steric parameter (Es)

Taft's equation separates steric from electronic effects for aliphatic
systems:

log(k/k₀) = ρ*σ* + δEs

σ* measures polar (inductive/resonance) effects relative to CH₃; Es is a
steric scale derived from hydrolysis rates of esters RCOOR′ where R is
the substituent. Bulky groups (tert-butyl Es ≈ −1.54; isopropyl ≈ −0.47;
methyl = 0 by definition) retard reactions at hindered centers. Combined
with Charton's ν or molar-refractivity steric descriptors, LFERs remain
useful though modern computational approaches (D046) often supersede them.

### 4.4 Worked LFER examples

**Hammett rate prediction.** The base-catalyzed hydrolysis of
substituted ethyl benzoates in water at 25 °C has ρ ≈ +2.5
(approximate literature value — verify against a compilation). For the
p-NO₂ derivative (σ = +0.78):

log(k/k₀) = 2.5 × 0.78 = 1.95 → k/k₀ ≈ 89.

The p-methyl derivative (σ = −0.17): log(k/k₀) = −0.43 → k/k₀ ≈ 0.38.
A substituent changes the rate by more than two orders of magnitude — and
the sign of ρ tells you the mechanism: ρ > 0 means electron-withdrawing
groups accelerate, consistent with rate-determining attack of OH⁻ on a
carbonyl whose positive charge is developed in the transition state
(acyl-oxygen cleavage mechanism). For acid-catalyzed ester hydrolysis
ρ ≈ +0.1 to −0.2, reflecting different rate-determining steps.

**σ⁺ example — solvolysis.** Solvolysis of cumyl chlorides
(ArC(CH₃)₂Cl) in aqueous ethanol is the defining σ⁺ reaction: ionization
to a benzylic cation is assisted by π-donation from substituents. Using
σ⁺ values (p-OMe σ⁺ ≈ −0.78; m-NO₂ σ⁺ ≈ +0.73) and a representative
ρ⁺ ≈ −1.0 for illustration:

- p-OMe: log(k/k₀) = (−1.0)(−0.78) = +0.78 → k/k₀ ≈ 6 (faster than
  unsubstituted cumyl chloride).
- m-NO₂: log(k/k₀) = (−1.0)(+0.73) = −0.73 → k/k₀ ≈ 0.19 (slower).

Thus substituent position changes the rate ~30-fold across this pair.
For this reaction the tabulated ρ⁺ is actually much more negative
(ρ⁺ ≈ −4 to −5 in some solvent systems), so real rate spreads reach
10⁴–10⁵ — always use the ρ for the specific reaction/solvent rather
than a generic value.

**σ⁻ example — nucleophilic aromatic substitution.** For SNAr of
p-nitro-substituted aryl fluorides with piperidine, electron-withdrawing
groups accelerate because the Meisenheimer anion intermediate is
stabilized; σ⁻ constants apply and ρ is negative. The leaving-group order
F > Cl > Br > I (opposite SN2) is explained: addition to form the
anionic σ-complex is rate-limiting, and F's strong −I effect stabilizes
the intermediate despite C–F being the strongest C–X bond.

**Dual-parameter (extended) Hammett.** For ortho-substituted benzoic
acids where sterics matter, Charton or Taft dual substituent-parameter
equations add a steric term: log(K/K₀) = ρIσI + ρRσR + δEs (Charton
1971). Modern practice often replaces these with computed descriptors
or machine learning, but the conceptual separation — electronics vs
sterics — remains the organizing idea.

### 4.5 Additional scales

- **Swain–Scott n**, **Edwards EWG/X**, **Hansen acidity/basicity
  parameters** for solvents (see §5).
- **pKa tables** as the most-used LFER-like scale in synthesis.
- Modern **quantitative structure–activity/property relationship
  (QSAR/QSPR)** methods and machine-learning models (D047) extend
  Hammett-type thinking.

### 4.6 Extended LFERs and additional worked problems

**Yukawa–Tsuno equation.** For reactions where resonance and inductive
effects contribute unequally (e.g., electrophilic aromatic substitution,
where the intermediate is a delocalized cation), the single-parameter
Hammett equation is extended:

log(k/k₀) = ρ[σ + r(σ⁺ − σ)]

where r measures the resonance demand of the reaction (r ≈ 1 for full
conjugation to the reaction center, r ≈ 0 for pure inductive). The
Yukawa–Tsuno treatment interpolates between σ (inductive-dominated) and
σ⁺ (resonance-dominated) constants and is still used for diazonium
couplings, EAS, and solvolyses. Its existence shows an important
meta-point: single-parameter LFERs are approximations, and deviations
from linearity are themselves mechanistic information.

**Brønsted catalysis law.** For acid- or base-catalyzed reactions the
rate depends on catalyst strength:

log k = α log K + C   (general acid/base catalysis)

where k is the catalytic rate constant, K the catalyst's acidity/basicity
constant, and α the Brønsted exponent ("slope"). α ≈ 1 means the proton
is essentially fully transferred in the rate-determining step (the
catalyst's conjugate base is fully formed — a "proton-transfer" TS);
α ≈ 0 means the catalyst acts only electrostatically and bonding change
is small; intermediate α indicates partial proton transfer. Brønsted
plots on phosphate buffers, carboxylates, and amine buffers were the
experimental basis for concluding that many enzymatic and solution
proton transfers proceed through pre-association and concerted
multi-coordinate TSs (D081).

**Steric Taft problem.** For hydrolysis of esters RCOOR′, Taft's Es
scale was defined so that log(k/k₀) isolates steric bulk. Consider two
acyl groups: acetyl (CH₃) vs pivaloyl (t-Bu). Es(t-Bu) ≈ −1.54 means
the t-Bu ester hydrolyzes ~10^1.5 ≈ 30 times slower for a given ρ*
sensitivity — and the retardation is even larger for nucleophilic
attack at the carbonyl carbon because approach is blocked along the
C=O axis. Practical consequence: pivaloyl (Piv) and pivalate esters are
used as sterically hindered protecting groups and as acyl-transfer
blocking groups in peptide chemistry (D020) precisely because their
steric bulk suppresses nucleophilic acyl substitution.

**σ-constant subtleties.** σ values depend on position: for –OCH₃,
σm = +0.12 (electron-withdrawing inductively through σ framework) but
σp = −0.27 (net donating by resonance at para). This sign reversal is
the quantitative statement of "methoxy is −I but +M": at meta position
only the inductive effect reaches, at para the resonance donation
dominates. Halogens show the same pattern with weaker resonance
(σp(Cl) = +0.23 — still net withdrawing overall but o/p-directing in
EAS because σ⁺ captures the resonance donation in the cationic TS).
Choosing σ vs σ⁺ vs σ⁻ is therefore a mechanistic decision, not a
bookkeeping one.

**Multiple regression caution.** When a reaction is sensitive to both
sterics and electronics, single-parameter plots curve. The remedy is
the dual-parameter Charton equation or direct computation (D046).
A worked diagnostic: if a Hammett plot of solvolysis rates for
ortho-substituted cumyl chlorides is nonlinear while meta/para is
linear, steric crowding at the ortho position is implicated —
ortho effects resist simple LFER treatment and are why σ constants
are tabulated mainly for meta/para.

## 5. Solvent Effects

Solvent influences reactions through: (i) dielectric constant ε, which
stabilizes charged intermediates and transition states; (ii) hydrogen-bond
donor/acceptor ability; (iii) polarity and polarizability; (iv)
nucleophilicity/basicity of the solvent itself.

- **SN1 vs SN2**: SN1 rates increase sharply with solvent polarity
  (dielectric) because the transition state is more charged than reactants;
  polar protic solvents (water, alcohols) favor SN1 but solvate nucleophiles,
  slowing SN2. Polar aprotic solvents (DMSO, DMF, acetone, acetonitrile)
  accelerate SN2 by leaving anions "naked" and reactive.
- **Eliminations vs substitutions**: E2 is favored by strong, bulky bases
  and polar aprotic solvents; heat favors elimination (entropy of forming
  two or three particles).
- **Grignard/organolithium**: require ethereal solvents (THF, Et₂O);
  protic solvents destroy the carbanion equivalents.
- **Hughes–Ingold solvent classification**: protic/aprotic ×
  nucleophilic/non-nucleophilic remains a useful first approximation,
  refined by scales such as Gutmann's donor number (DN) and acceptor
  number (AN), Kamlet–Taft α/β/π* parameters, and Hansen parameters
  (δD dispersion, δP polarity, δH H-bonding).

### 5.1 Worked solvent-parameter example

The Kamlet–Taft linear solvent-energy relationship treats solvent effects
as additive contributions:

XYZ = XYZ° + sπ*π* + aα + bβ

where π* measures solvent polarizability/polarity, α hydrogen-bond
donor acidity, β hydrogen-bond acceptor basicity, and s, a, b are
solute-specific sensitivity coefficients. For a concrete comparison,
moving an anionic reaction from methanol (α ≈ 0.98, β ≈ 0.66,
π* ≈ 0.60 — approximate Kamlet–Taft values, verify against tables) to
DMSO (α ≈ 0.00, β ≈ 0.76, π* ≈ 1.00) changes both polarity (π* rises)
and H-bond donation (α drops to zero), which is exactly why DMSO
accelerates SN2: the anionic nucleophile is no longer H-bonded/solvated.
"polar aprotic solvents leave anions naked" is the physical-organic
translation of "β-basicity remains high while α-acidity vanishes."

Gutmann donor numbers give a complementary single-parameter view: DN
for THF ≈ 20, DMSO ≈ 29.8, DMF ≈ 26.6, HMPA ≈ 38 (approximate, kcal/mol
scale from SbCl₅ adduct formation — verify). Higher DN = stronger Lewis
basicity toward hard cations, but DN does not directly measure anion
solvation — hence two solvents with similar DN can differ enormously in
SN2 rates; always check H-bond donor ability (α or protic/aprotic
character) for anion reactions.

### 5.2 Additional solvent case studies

**Solvolysis rate vs dielectric — the Grunwald–Winstein equation.**
Solvolysis of tert-butyl chloride was historically parameterized by
log(k/k₀) = m·Y, where Y is a solvent ionizing-power scale (Y = 0 for
ethanol by definition; water Y ≈ +3.5, HFIP/water mixtures much higher)
and m measures substrate sensitivity (m ≈ 1 for t-BuCl by definition;
more sensitive substrates have m > 1). The equation separates solvent
ionizing power from nucleophilicity — SN1-type substrates respond
essentially to Y, while nucleophile capture responds to a separate
nucleophilicity parameter N. Modern usage extends this to
log(k/k₀) = l·N + m·Y + c, the "extended Grunwald–Winstein" treatment,
which is still the standard for dissecting solvent effects on solvolysis
and related ionization reactions.

**Why THF vs Et₂O for organometallics.** Both are ethereal and aprotic,
but THF's higher Gutmann DN (~20 vs ~17 for Et₂O, approximate) and its
ability to chelate Mg/Li through two oxygen atoms make it the solvent of
choice for Grignard formation from hindered halides and for many
organolithium reactions — ether solvents are Lewis bases toward the
metal cation, and stronger coordination stabilizes the organometallic
while keeping the carbanion equivalent "naked" enough to react. Adding
HMPA (DN ≈ 38) to THF accelerates SN2 dramatically by further stripping
Li⁺/cation solvation from the nucleophile — the "naked anion" effect —
at the cost of also stabilizing cations and possibly promoting SET
(single-electron transfer) pathways that change mechanism entirely.

**Solvent effects on pericyclic reactions.** Diels–Alder rates are
relatively solvent-insensitive because the TS has little charge
separation, but polar solvents accelerate DA reactions bearing
polar substituents modestly (rate enhancements ~2–10× from hexane to
acetonitrile for polar dienophiles — order-of-magnitude only). By
contrast, reactions with large charge development in the TS —
e.g., Menshutkin quaternization of amines by alkyl halides — accelerate
by orders of magnitude in polar solvents because the TS is much more
dipolar than reactants (Δμ‡ > 0). The general diagnostic: compute or
estimate Δμ between ground state and TS; solvents with high ε and
appropriate α/β stabilize that TS preferentially.

## 6. Thermodynamics and Kinetics of Organic Reactions

### 6.1 Thermodynamic framework

ΔG° = ΔH° − TΔS° determines equilibrium position; ΔG‡ determines rate.
Organic reactions are classified by whether they are under kinetic or
thermodynamic control:

- **Kinetic control**: product ratio reflects relative rates; typical at
  low temperature, irreversible conditions, short times. Example: bulky
  base gives Hofmann (less substituted) alkene via less hindered E2
  transition state even though Zaitsev alkene is more stable.
- **Thermodynamic control**: equilibration allowed (e.g., via reversible
  addition or acid-catalyzed isomerization); more stable product dominates
  — typically the more substituted (Zaitsev) alkene.

The **Curtin–Hammett principle**: when conformers or intermediates
interconvert rapidly relative to product formation, product ratio is
determined by the relative free energies of the competing transition
states, not by the populations of the starting conformers/intermediates.
This is why product ratios often don't track ground-state stability.

### 6.2 Kinetic tools

- **Rate laws** diagnose molecularity: first order (unimolecular, often
  involves intermediate), second order (bimolecular concerted), fractional
  or complex orders (chain processes, pre-equilibria).
- **Activation parameters**: Eyring equation k = (kBT/h)·exp(ΔS‡/R)·
  exp(−ΔH‡/RT) gives ΔH‡ and ΔS‡. Large negative ΔS‡ suggests an ordered,
  bimolecular transition state; near-zero or positive ΔS‡ suggests
  unimolecular or dissociative processes.
- **Kinetic isotope effects (KIE)**: replacing H with D changes rates.
  Primary KIE kH/kD up to ~6–8 at 25 °C for C–H bond cleavage in the
  rate-determining step (maximum ~6.5–7 for semiclassical limits at room
  temperature; tunneling can exceed). Secondary KIEs (α, β) reveal hybridization
  changes at adjacent atoms. KIEs are among the strongest mechanistic probes.
- **Hammett/Brønsted catalysis laws**, salt effects (ionic strength),
  pressure effects (ΔV‡ via activation volume), and solvent isotope
  effects complete the experimental toolkit.

### 6.2.1 Worked kinetic examples

**Arrhenius activation energy from two temperatures.** For a reaction
with k(298 K) = 2.0×10⁻⁴ s⁻¹ and k(318 K) = 4.0×10⁻³ s⁻¹:

ln(k₂/k₁) = −Ea/R (1/T₂ − 1/T₁)
ln(20) = 3.00 = −Ea/8.314 × (1/318 − 1/298)
(1/318 − 1/298) = −2.108×10⁻⁴ K⁻¹
Ea = 3.00 × 8.314 / 2.108×10⁻⁴ ≈ 118 kJ/mol (≈28 kcal/mol — typical
for a moderately slow organic reaction; verify arithmetic for any
published use).

**Eyring analysis.** From k(298 K) = 2.0×10⁻⁴ s⁻¹:
kBT/h = (1.381×10⁻²³ × 298)/(6.626×10⁻³⁴) ≈ 6.2×10¹² s⁻¹.
ΔG‡ = RT ln(kBT/(hk)) = 8.314×298 × ln(6.2×10¹²/2.0×10⁻⁴)
= 2478 × ln(3.1×10¹⁶) ≈ 2478 × 37.97 ≈ 94 kJ/mol.
Repeating at 318 K (k = 4.0×10⁻³) gives ΔG‡₂ ≈ 92 kJ/mol. Fitting
ΔG‡ = ΔH‡ − TΔS‡ to the two points yields ΔH‡ ≈ 119 kJ/mol and
ΔS‡ ≈ +85 J mol⁻¹ K⁻¹. The positive activation entropy suggests a loose
or dissociative transition state (bond breaking ahead of bond making,
consistent with SN1/E1-type or late-TS character) — contrasting with a
concerted bimolecular reaction, which typically shows ΔS‡ ≈ −80 to
−150 J mol⁻¹ K⁻¹. This is the standard way activation parameters are
used mechanistically: ΔH‡ tracks bond changes, ΔS‡ tracks molecularity
and solvent organization (with the caveat that solvation contributions
can be large and sign-defying, so interpretation is qualitative).

**Primary KIE estimate.** The maximum semiclassical primary KIE at
298 K is set by the zero-point-energy difference of the cleaved bond.
C–H stretch ≈ 2900–3000 cm⁻¹, C–D ≈ 2100–2200 cm⁻¹; ΔZPE ≈
½hc(ν̃CH − ν̃CD) ≈ ½ × (3000−2100) cm⁻¹ × 11.96 J mol⁻¹ per cm⁻¹ ≈
5.4 kJ/mol (approximate). If the C–H bond is fully cleaved in the TS,
kH/kD ≈ exp(5400/(8.314×298)) ≈ exp(2.18) ≈ 8.8; with typical TS
bond-order ~50%, observed maxima ~6–7 at 25 °C — matching the rule of
thumb quoted above. Observed kH/kD >> 8–10, or strong temperature
dependence, signals hydrogen tunneling (important in enzyme catalysis
and in reactions of light atoms; Swain–Schaad exponent analysis
distinguishes tunneling regimes — see D026/D030/D081).

### 6.3 The Hammond postulate and Bell–Evans–Polanyi

For an exothermic step, the transition state resembles reactants; for an
endothermic step it resembles products. The BEP principle relates activation
energy to reaction enthalpy for families of related reactions — the
qualitative basis of LFERs.

### 6.4 Worked kinetic-control problems

**Product-ratio from competing rates (Curtin–Hammett check).** Suppose
two conformers A and B of a substrate interconvert rapidly
(k_conf >> k_rxn) and lead to products P_A and P_B through TSs of
ΔG‡ differing by ΔΔG‡ = 6 kJ/mol. Even if A is 100× more populated than
B, the product ratio is P_A/P_B = exp(−ΔΔG‡/RT) where ΔΔG‡ is measured
from the *lower-energy conformer*: P_A/P_B ≈ exp(6000/2478) ≈ 11:1 in
favor of the path through the lower TS — populations are irrelevant
when equilibration is fast. This is why product ratios report TS free
energies, not ground-state stabilities, and why measuring product
ratios at two temperatures (van't Hoff/Eyring on the ratio) extracts
ΔΔH‡ and ΔΔS‡ — the standard route to "why is this diastereomer major."

**Temperature dependence of selectivity.** If ΔΔG‡ = ΔΔH‡ − TΔΔS‡,
product ratios drift with temperature: for a reaction with
ΔΔH‡ = −10 kJ/mol and ΔΔS‡ = −30 J mol⁻¹K⁻¹ (both negative — enthalpy-
favored but entropy-disfavored selectivity), lowering temperature
increases selectivity (ΔΔG‡ becomes more negative); raising temperature
erodes it and can even invert the major product if ΔΔS‡ dominates at
high T. This is the quantitative basis for running stereoselective
reactions cold and for "entropy-controlled" selectivity in some
organocatalytic reactions (D064).

## 7. Mechanistic Theory of the Core Reaction Types

Mechanisms are conventionally drawn with curved arrows: a full arrow (→)
shows movement of an electron pair; a half arrow (⇢) shows single-electron
movement. Key archetypes:

### 7.1 Polar/ionic mechanisms

- **SN2**: concerted backside attack; nucleophile approaches 180° opposite
  the leaving group; trigonal-bipyramidal transition state; inversion of
  configuration (Walden inversion). Second order; favored by primary
  substrates, strong nucleophiles, polar aprotic solvents; blocked by β
  branching (sterics).
- **SN1**: stepwise ionization to carbocation then nucleophile capture;
  first order; racemization with slight excess inversion (ion pairs);
  favored by tertiary/benzylic/allylic substrates and polar protic
  solvents; rearrangements common (Wagner–Meerwein shifts).
  - **Winstein ion-pair mechanism**: solvolysis kinetics of
    2-adamantyl, 2-norbornyl, and related systems revealed that the
    "free" carbocation is an idealization. The mechanism proceeds
    through successive ion-pair stages: (1) a **solvent-separated ion
    pair** or intimate ion pair [R⁺ X⁻] formed on departure of X⁻;
    (2) the leaving group partially blocks the front face, so nucleophile
    attack occurs preferentially from the backside → net inversion even
    in "SN1" reactions; (3) solvent molecules separate the ions
    progressively; (4) fully solvated "free" carbocation. Evidence:
    added common-ion (salt) effects suppress solvolysis rates;
    stereochemistry is inverted rather than perfectly racemic; product
    ratios depend on nucleophile concentration in ways inconsistent with
    a truly free intermediate. Special cases: the 2-norbornyl cation is
    a **nonclassical carbocation** — a bridged structure where the
    2° cation is delocalized over C1–C6 (σ-bridged, "protonated
    norbornadiene"-like description) — explaining its unexpectedly high
    solvolysis rate and the equivalence of 2- and 1-substituted products.
    Olah's superacid NMR studies (1970s) directly observed long-lived
    carbocations (tert-butyl, norbornyl) in FSO₃H–SbF₅ media, confirming
    their structures and the reality of hydride/alkyl shifts.
- **E2**: concerted anti-periplanar (or syn in special cases) H and leaving
  group removal; second order; Zaitsev product usually major with small
  bases, Hofmann with bulky bases; stereospecific anti requirement in
  cyclic systems.
- **E1**: carbocation intermediate; first order; Zaitsev product;
  rearrangements possible.
- **Nucleophilic acyl substitution**: addition to C=O then elimination of
  leaving group; tetrahedral intermediate; order reflects nucleophile and
  leaving-group ability; acid chlorides > anhydrides > esters > amides in
  reactivity (also matching leaving-group ability of Cl⁻ > RCOO⁻ > RO⁻ >
  NR₂⁻).
- **Electrophilic aromatic substitution**: arenium-ion (σ-complex)
  intermediate; two steps; directing effects from substituent ±M/±I.

### 7.2 Pericyclic theory

Woodward–Hoffmann rules relate reaction feasibility to orbital symmetry:
electron count (4n vs 4n+2), topology (suprafacial vs antarafacial), and
conditions (thermal vs photochemical). Selection rules (details in D018,
D030): [4+2] cycloadditions (Diels–Alder) are thermally allowed
suprafacial–suprafacial; [2+2] cycloadditions are thermally forbidden
suprafacial–suprafacial but allowed photochemically or stepwise via diradical;
electrocyclic ring openings/closings rotate conrotatory for 4n electrons and
disrotatory for 4n+2; sigmatropic [1,5]-H shifts are suprafacially allowed
thermally, [1,3]-H shifts require antarafacial geometry (impractical for H,
so proceed via other mechanisms). Frontier molecular orbital (FMO) analysis
and aromatic transition-state theory provide the intuitive framework; see
D030 for photochemical aspects and D051 for group-theoretic treatments.

### 7.3 Radical mechanisms

Homolytic bond cleavage generates radicals; chain reactions proceed via
initiation, propagation, termination. Selectivity follows bond strengths
(3° > 2° > 1° C–H for abstraction) and polar effects ( nucleophilic vs
electrophilic radicals). See D063.

### 7.4 Organometallic reaction dynamics

Oxidative addition, migratory insertion, β-hydride elimination, and
reductive elimination are the microscopic steps of transition-metal
catalysis (D013/D067/D029). Their kinetics and stereochemistry are core
physical-organal topics in modern synthesis. Representative kinetic
patterns: oxidative addition to Pd(0) is often rate-determining and
accelerated by electron-rich, bulky phosphine ligands (rate order can
span orders of magnitude with ligand electronics — quantified by
Tolman electronic parameter ν and cone angle θ); migratory insertion
(CO insertion into M–R) is usually fast; β-hydride elimination requires
a syn-coplanar C–H/C–M arrangement and competes with productive
reductive elimination — suppressing β-H elimination (using methyl or
aryl groups, or cationic complexes) is a standard catalyst-design
problem in cross-coupling. Kinetic studies (rate laws showing first
order in [ArX] and [Pd], saturation kinetics in [phosphine], negative
activation volumes for associative steps) are the experimental basis
for the accepted catalytic cycles; DFT-computed free-energy profiles
now routinely accompany such studies (D046).

### 7.5 Worked pericyclic example — electrocyclic ring opening

**Problem**: predict the stereochemistry of the thermal ring opening of
trans-3,4-dimethylcyclobutene.

**Analysis**: electrocyclic ring opening of a cyclobutene is a 4-electron
(4n, n = 1) process → **conrotatory** under thermal conditions
(disrotatory under photochemical conditions). Conrotation means both
ring termini rotate in the same sense (both clockwise or both
counterclockwise). In trans-3,4-dimethylcyclobutene the two methyl
groups are on opposite faces; under conrotation both rotate outward in
the same direction, so both end up on the same side of the newly formed
diene π system → the product is the (2E,4E)-isomer of 2,4-hexadiene.
(Cis-3,4-dimethylcyclobutene instead gives the (E,Z) diene — the classic
experimental confirmation of the conrotatory selection rule is the
correlation between cyclobutene geometry and hexadiene geometry, first
demonstrated by Woodward and Hoffmann; verify exact E/Z assignments
against a pericyclic textbook, e.g., Fleming, before assessment use.)
The method — count electrons, apply con/disrotation, trace each
substituent through the rotation — generalizes to all electrocyclic
reactions.

**Diels–Alder stereochemical bookkeeping**: for cyclopentadiene +
maleic anhydride, the endo rule places the anhydride under the diene
π system in the transition state (secondary orbital overlap with C2/C3
of the diene) → endo-norbornene-5,6-dicarboxylic anhydride is the
kinetic product; it isomerizes to the more stable exo product on
heating/acid. Substituent stereochemistry on the dienophile is retained
(cis substituents stay cis — suprafacial on both partners); E,E-1,4-
disubstituted dienes give trans-4,5-disubstituted cyclohexenes while
E,Z dienes give cis — the basis of stereospecificity in D018.

### 7.6 Additional mechanism case studies — carbonyl chemistry

**α-Halogenation: acid vs base catalysis.** Halogenation of ketones
proceeds through the enol/enolate. Under acid catalysis the rate-determining
enolization is acid-catalyzed and the halogenation step (enol + X₂) is
fast; under base catalysis the enolate is formed reversibly and its
reaction with X₂ is rate-determining. The mechanistic signature is the
rate law: acid-catalyzed α-halogenation is zero-order in [X₂]
(rate = k[ketone][H⁺]) because enol formation limits; base-catalyzed is
first order in both base and halogen. Consequence: acid-catalyzed
halogenation of unsymmetrical ketones can stop at mono-halo (each
halogen makes the remaining α-H more acidic, so base catalysis drives
polyhalogenation to completion — methyl ketones give CHX₃ under basic
conditions, then haloform cleavage if X = I/Br). This is a clean example
of how rate-determining-step analysis predicts product distributions.

**Cyanohydrin formation — equilibrium control.**
R₂C=O + HCN ⇌ R₂C(OH)CN. For aldehydes K ≈ 10²–10³ (favorable); for
most ketones K ≈ 10⁻¹–10¹ (marginal); for diaryl/sterically hindered
ketones K << 1 (cyanohydrin too unstable — loses HCN). The equilibrium
is shifted by CN⁻ concentration and by trapping the alkoxide (e.g.,
TMSCN adds irreversibly in the presence of Lewis acid). The lesson:
some "named reactions" are really equilibrium processes whose success
depends on mass action — Le Chatelier engineering (excess reagent,
removal of product) is a legitimate mechanistic strategy.

**Imine/enamine formation.** Carbonyl + amine ⇌ iminium → carbinolamine
→ imine + H₂O. The mechanism under acid catalysis: protonate carbonyl
O → amine N attacks → proton transfers → OH leaves as water → deprotonate
imine N. Enamines form when the carbonyl partner is an aldehyde/ketone
and the amine is secondary (no N–H to lose): the product is the
nucleophilic β-carbon (enamine) rather than the iminium. Acid catalysis
is required but must be mild: too much acid protonates the amine
(reactant) more than the carbonyl, shutting the reaction down — the
optimal pH window (~pH 4–6 for many imine formations) is a quantitative
competition between two protonation equilibria, analyzable by pKa.

**Acetal formation kinetics.** The rate-determining step is generally
formation of the oxocarbenium ion (loss of water from the hemiacetal),
so acid catalysis accelerates both formation and hydrolysis; the overall
equilibrium is controlled by water activity. orthoesters (HC(OEt)₃)
exchange with ketals under acid — a thermodynamic sink useful for
shifting unfavorable equilibria (transketalization).

**Why amides resist hydrolysis.** Amide C=O is planar and resonance-
stabilized (~80 kJ/mol partial double-bond character; C–N rotation
barrier ~60–100 kJ/mol for simple amides — measured by NMR, see §9.1).
Nucleophilic attack forms a tetrahedral intermediate that must expel
NR₂⁻, a strong base (conjugate acid pKaH ~35–38) — unfavorable without
acid catalysis to protonate the nitrogen first. Base hydrolysis works
because OH⁻ is a strong nucleophile and the tetrahedral intermediate can
collapse by expelling amide anion whose basicity is partially
offsetting; the overall reaction is slow but thermodynamically favorable
— kinetic vs thermodynamic stability is the whole story of peptide
stability in biology (D031/D081).

### 7.7 Second pericyclic worked example — the ene reaction and [2+2]

**Ene reaction.** An alkene with an allylic H ("ene") reacts with a
enophile (e.g., maleic anhydride, singlet oxygen, formaldehyde) in a
concerted six-electron process: the allylic C–H σ bond, the ene C=C π
bond, and the enophile π bond reorganize so that H transfers to the
enophile terminus and a new σ bond forms at the other terminus — net
hydroalkylation. Example: propene + maleic anhydride → allyl-succinic
anhydride. Regiochemistry places the new bond at the less hindered ene
terminus; stereochemistry is suprafacial on both partners. The ene
reaction is the pericyclic cousin of the Diels–Alder used when no
conjugated diene is available — and it explains the ene-type steps in
oxidations by singlet oxygen and in some terpene cyclizations
(D020).

**[2+2] cycloaddition — why it needs photochemistry.** Two alkenes
cannot cycloadd thermally in a suprafacial–suprafacial geometry because
the terminal orbital phases mismatch (4 electrons = 4n → thermally
forbidden). Photochemical excitation promotes one alkene to its π* state;
the new HOMO–LUMO pairing is now symmetry-allowed → cyclobutane forms.
This is the physical basis of Paternò–Büchi (carbonyl + alkene →
oxetane) and of photodimerization side reactions that plague samples
exposed to UV — a practical warning: photochemical [2+2] is also how
thymine dimers form in DNA, the lesion repaired by photolyase
(D020/D030). Thermal [2+2] does occur stepwise through diradical or
zwitterionic intermediates when one partner is electron-rich and the
other electron-poor (ketene + imine → β-lactam, the Staudinger
reaction — a workhorse of β-lactam antibiotic synthesis, D020).

## 8. Isotope Effects and Tunneling

Primary KIEs probe C–H bond cleavage; secondary α/β KIEs probe changes in
hybridization or hyperconjugation at adjacent centers; equilibrium isotope
effects (EIEs) report on ground-state changes. Tunneling contributions are
detected by anomalously large KIEs (kH/kD >> semiclassical limit),
Swain–Schaad relations, and temperature dependence of KIE — important in
enzymology (D081) and in light-atom transfer reactions (D030).

### 8.1 Worked isotope-effect and mechanistic problems

**Secondary α-deuterium KIE.** When the carbon bearing the reacting
center changes hybridization sp³ → sp² (as in SN1 ionization or enol
formation), the α-C–H bonds experience a change in hyperconjugative
stabilization: sp² carbocations are stabilized by adjacent C–H σ
donation, so the C–D bond (with lower zero-point energy and weaker
hyperconjugation per bond) is slightly *less* stabilizing → kH/kD > 1
(normal secondary KIE ~1.1–1.4 per D). Conversely sp² → sp³ changes in
enolate protonation give inverse KIEs (<1). These modest effects are
mechanistically diagnostic: an α-D KIE near 1.2 supports rate-determining
carbocation character; a KIE near 1.0 argues for concerted transfer with
no hybridization change.

**Equilibrium isotope effect on keto–enol tautomerization.** The enol
form has an O–H bond where the keto form has a C–H bond at the α
position. Because O–H/ O–D ZPE differences exceed C–H/C–D differences,
the deuterated keto form is relatively stabilized → the equilibrium
isotope effect favors keto-d8 slightly over enol-d7. EIEs of this type
(~1.1–1.4 per site) let NMR measure tautomeric position isotopically —
the same physics behind the deuterium-labeling tricks used to prove
enzyme mechanisms (D081).

**Primary KIE diagnostic for C–H cleavage.** A reaction showing
kH/kD ≈ 6–8 at 25 °C with modest temperature dependence is consistent
with semiclassical H-transfer in the rate-determining step. kH/kD > 10,
or a KIE that *increases* at lower temperature, is the signature of
tunneling (the lighter isotope tunnels more). Swain–Schaad analysis —
comparing kH/kT vs kD/kT exponents — discriminates tunneling models;
this is how enzymatic H-transfers (e.g., in alcohol dehydrogenase,
D081) are shown to involve deep tunneling even at physiological
temperature.

**Solvent isotope effect (SIE).** Replacing H₂O with D₂O changes rates
of proton-transfer steps. A normal SIE kH₂O/kD₂O ≈ 2–5 indicates a
proton is in flight in the rate-determining step (general-acid or
solvent-assisted mechanism); SIE ≈ 1 argues the proton transfers after
the RDS. SIEs combined with KIEs and Brønsted α values triangulate the
position of proton transfer in the transition state — the classic
physical-organic toolkit for general acid/base catalysis.

## 9. Spectroscopic and Computational Methods

- **NMR**: chemical shifts and coupling constants report electronic
environment and conformation; dynamic NMR measures exchange rates and
  barriers (coalescence method).
- **UV–Vis**: rates of fast reactions via stopped-flow; Hammett-type
  studies on excited states.
- **IR/Raman**: bond strengths via stretching frequencies.
- **Mass spectrometry**: isotope patterns, fragmentation mechanisms
  (D086).
- **Computational chemistry**: ab initio, DFT, and semiempirical methods
  locate transition states, compute KIEs (via Bigeleisen–Mayer theory),
  and predict substituent effects; modern ML potentials approach
  chemical accuracy (D046). Solvent models (implicit/explicit) are
  essential for quantitative predictions.

### 9.1 Worked dynamic-NMR example

Amine inversion (R–NH₂ ⇌ planar TS ⇌ S) can be followed by variable-
temperature NMR when the two nitrogen substituents are different and
the molecule is configurationally stable enough. Near the **coalescence
temperature** Tc, the two exchanging signals merge; the exchange rate
at coalescence is approximately k_c ≈ π·Δν/√2, where Δν is the chemical-
shift separation (in Hz) between the two sites in the slow-exchange
limit. For two signals separated by Δν = 100 Hz, k_c ≈ 222 s⁻¹; using
Eyring, ΔG‡ at Tc follows from k_c = (kBTc/h)exp(−ΔG‡/RTc). This is
how barriers of 20–100 kJ/mol are measured — the same method quantifies
amide C–N rotation barriers (~60–100 kJ/mol for hindered amides, much
lower for simple acetamide), cyclohexane ring-flip rates, and
atropisomer racemization. Below Tc the spectrum shows two signals;
above Tc one averaged signal — the temperature at which averaging sets
in is a direct measure of the barrier height.

### 9.2 Computational worked example — DFT free-energy profile

A typical modern physical-organic study computes the full reaction
profile at one level of theory (e.g., ωB97X-D/def2-TZVP with an implicit
solvent such as SMD-water or SMD-toluene) and checks convergence:
ΔG‡ should vary by <1–2 kcal/mol across functionals and basis sets
before mechanistic conclusions are drawn. For a two-step SN1 solvolysis,
the computed profile reports ΔG‡₁ (ionization), ΔG‡₂ (capture), and the
intermediate's lifetime — short-lived intermediates (barrier < ~2–3
kcal/mol to recombination) are not truly "free" and will show
 Curtin–Hammett-type partitioning rather than independent product
capture. KIEs computed from the same structures via Bigeleisen–Mayer
(quasi-harmonic ZPE + tunneling corrections such as Wigner or Eckart)
provide an independent mechanistic check: a computed kH/kD matching
experiment supports the TS structure; mismatch flags a wrong mechanism.
Benchmarks against experiment (solvolysis rates, KIEs, product ratios)
— not absolute energies — are what make computed mechanisms credible
(D046).

### 9.3 Vibrational and IR isotope shifts

Isotopic substitution shifts vibrational frequencies by approximately
the inverse square root of reduced mass: ν̃_D/ν̃_H ≈ √(μ_H/μ_D) ≈ 1/√2
for X–H vs X–D stretches. For an O–H stretch at ~3600 cm⁻¹ the O–D
counterpart appears at ~2630 cm⁻¹; C–H (~3000) → C–D (~2200). These
shifts let IR/Raman identify which bonds bear exchangeable or
isotopically labeled atoms — the experimental basis of deuterium-
exchange studies that map which positions are acidic (α to carbonyl,
allylic, benzylic) and which are configurationally stable.

### 8.2 Isotope effects beyond C–H cleavage

Heavy-atom isotope effects (¹³C, ¹⁵N, ¹⁸O) are smaller (~1.01–1.10) but
report directly on which bonds change bonding order in the TS: a ¹³C
KIE at the carbonyl carbon of ~1.02–1.04 indicates substantial
C–O bond cleavage/formation at that position in the rate-determining
step — the basis of ¹³C KIE studies that locate the RDS in enzyme
mechanisms and in SN1/SN2 boundary cases (heavy-atom KIEs are measured
by NMR at natural abundance or by isotope-ratio mass spectrometry).
Equilibrium heavy-atom isotope effects similarly report ground-state
bond-order changes. Combined with H/D KIEs, heavy-atom KIEs give a
bond-by-bond picture of the transition state — one of the most
quantitative mechanistic tools available (D086/D026).

## 10. Applications

Physical organic principles underpin: drug design (pKa optimization for
absorption, metabolic stability — D033/D034), catalyst design (organocatalysis,
phase-transfer, asymmetric catalysis — D064), polymer chemistry
(degradation and stabilization mechanisms — D037/D065), environmental
fate of organic pollutants (hydrolysis rates — D041/D079), and the design
of reaction conditions in industry (D036).

## 11. Frontier Research

Machine-learned interatomic potentials for transition-state prediction;
real-time mechanistic observation by ultrafast spectroscopy and
cryo-EM; non-covalent interaction quantification (NCI plots, energy
decomposition); solvent-free and mechanochemical reactivity (D096);
photoinduced and electrochemical mechanisms (D030); and the growing
use of automated experimentation/self-driving labs (D099).

## 12. Cross-Disciplinary Links

D016 (general organic), D018 (stereochemistry — stereoselectivity is a
kinetic phenomenon), D019 (retrosynthesis uses reactivity principles),
D026/D027/D054 (kinetics, mechanisms, TST), D030 (photochemistry),
D046/D047 (computation, cheminformatics), D051 (symmetry), D081 (enzyme
mechanisms as evolved physical-organic systems).

## 12a. Additional Worked Problems — Kinetics, Free Energies, and Isotope Effects

### 12a.1 Hammett analysis with two substituents — additive model and its limits

For the acid-catalyzed hydrolysis of substituted ethyl benzoates,
log(k/k₀) = ρσ with ρ ≈ +2.5 (acid catalysis, positive charge develops
in the TS; approximate literature value — verify per substrate). For a
disubstituted benzoate with NO₂ at C4 (σ_p = +0.78) and CH₃ at C3
(σ_m = +0.07), the additive model predicts
log(k/k₀) = 2.5(0.78 + 0.07) = 2.5 × 0.85 = 2.13 → k/k₀ ≈ 135.
The nitro group dominates; the meta methyl contributes only ~20% in
log space. **When additivity fails**: substituents that communicate
through resonance with the reaction center (e.g., para NO₂ in reactions
where the TS bears negative charge, or ortho groups with direct
steric interaction) show non-additive ρ behavior — the Yukawa–Tsuno
extension log(k/k₀) = ρσ + rΔσ⁺ handles resonance-demand variation
(§4.6), and ortho effects need Taft Es corrections rather than σ.
Practical check: if the doubly-substituted compound's measured k deviates
by >0.3 log units from the additive prediction, suspect resonance or
steric coupling and switch to a two-parameter treatment.

### 12a.2 Eyring equation — full free-energy decomposition

For a reaction with k = 3.2 × 10⁻⁴ s⁻¹ at 298 K, estimate ΔH‡ and ΔS‡
from two temperatures: k₂₉₈ = 3.2×10⁻⁴, k₃₁₈ = 1.6×10⁻³ s⁻¹.

- Eyring: k = (k_BT/h)·exp(ΔS‡/R)·exp(−ΔH‡/RT). Ratio form eliminates
  ΔS‡: ln(k₂/k₁) = −(ΔH‡/R)(1/T₂ − 1/T₁).
  ln(1.6×10⁻³/3.2×10⁻⁴) = ln 5 = 1.609.
  1/T₂ − 1/T₁ = 1/318 − 1/298 = (298−318)/(318×298) = −20/94764
  = −2.110×10⁻⁴ K⁻¹.
  ΔH‡ = −R·ln(k₂/k₁)/(1/T₂ − 1/T₁) = −(8.314)(1.609)/(−2.110×10⁻⁴)
  = 13.38/2.110×10⁻⁴ ≈ 6.34×10⁴ J/mol ≈ 63 kJ/mol (approximate —
  Eyring ΔH‡ ≈ Ea − RT).
- ΔG‡(298) = −RT ln(kh/k_BT) = −(8.314×298)·ln(3.2×10⁻⁴ × 6.626×10⁻³⁴
  /(1.381×10⁻²³×298)) = −2478·ln(5.16×10⁻¹⁶) = −2478×(−35.20)
  ≈ 87.2 kJ/mol.
- ΔS‡ = (ΔH‡ − ΔG‡)/T = (63.4 − 87.2)×10³/298 = −79.9 J mol⁻¹ K⁻¹.
  Large negative ΔS‡ indicates a highly ordered TS — bimolecular
  association or extensive solvation ordering — consistent with an
  SN2-type or cyclization TS (D026/D027 for full TST context).
- Sanity check: kBT/h at 298 K = 6.21×10¹² s⁻¹ (the "attempt frequency"
  ceiling); a barrier of ~87 kJ/mol gives k/kBT/h ~ 5×10⁻¹⁶ — every
  collision succeeds once in ~10¹⁵ attempts, typical for organic
  reactions at ambient temperature.

### 12a.3 Isotope effect from zero-point energies — explicit estimate

For C–H vs C–D cleavage, a rough estimate from vibrational frequencies:
the C–H stretch ~3000 cm⁻¹ contributes ZPE ≈ ½hcν̃ ≈ 17.9 kJ/mol;
C–D stretch ~2200 cm⁻¹ → ZPE ≈ 13.1 kJ/mol. If the TS has largely lost
the stretching mode (imaginary frequency replaces it), the difference
in activation barriers is approximately the ZPE difference,
ΔΔG‡ ≈ 4.8 kJ/mol → k_H/k_D = exp(4800/(8.314×298)) ≈ exp(1.94) ≈ 7.
Observed primary KIEs at 25 °C are typically 3–8 for C–H/C–D — the
estimate brackets the real range (verify per system; secondary KIEs are
much smaller, ~0.7–1.4). **Tunneling caveat**: for light H transfer at
low temperature, observed KIEs can exceed the semiclassical ceiling
(~7 at 298 K) — values of 10–50 signal tunneling contributions, and
the Bigeleisen–Mayer formalism underestimates them; Bell tunneling or
instanton methods are required (D030-adjacent physics, D026).

### 12a.4 Secondary isotope effects and equilibrium isotope effects

- **α-secondary deuterium KIE**: replacing β- or α-H by D *adjacent* to
  the reacting center without breaking the C–H bond gives KIE ~0.7–0.9
  per D (inverse) when the TS is more crowded/electron-rich at that
  carbon (sp²→sp³ rehybridization reduces out-of-plane bending force
  constants); normal values >1 occur when the TS has looser bending.
  Practical use: α-D KIEs diagnose whether the reacting carbon changes
  hybridization in the rate-determining step — e.g., a normal α-D KIE
  in an SN1 solvolysis confirms carbocation character developing at
  that carbon.
- **Solvent isotope effect (SIE)**: k_H2O/k_D2O for reactions involving
  proton transfer is often 2–5 for specific-acid catalysis and near
  1–1.5 for reactions where water is only a spectator — the magnitude
  diagnoses whether O–H(D) bond cleavage occurs in or before the TS.
  For general-base catalysis the SIE inverts (k_D2O/k_H2O > 1) because
  D2O stabilizes the charged TS differently — a classic mechanistic
  discriminator (compare D030 photochemistry and D026).
- **Equilibrium isotope effect (EIE)**: for A–H + B ⇌ A + B–H, the
  equilibrium constant shifts slightly with isotopes (K_H/K_D ~1.0–1.4);
  fractionation factors α(C–H) ~1.0–1.2 are used in geochemistry and in
  interpreting NMR of deuterated solvents — relevant when D₂O or d₆-DMSO
  is the NMR solvent and residual proton signals are quantified.

### 12a.5 Acid–base free-energy cycle worked problem

Question: what is the equilibrium constant for hydroxide deprotonating
acetone,
CH₃COCH₃ + OH⁻ ⇌ CH₃COCH₂⁻ + H₂O,
and what does it imply for base choice?

- pKa values (water scale, ~25 °C, approximate — verify per solvent):
  acetone α-H ≈ 19–20; water = 15.7.
- Proton donor on the reactant side: acetone (pKa ~19.2). Proton
  donor on the product side: water (pKa 15.7). Equilibrium favors the
  side bearing the weaker acid (higher pKa) remaining protonated —
  here that is the reactant side (acetone, 19.2 > water, 15.7).
- K = 10^(pKa(product-side acid) − pKa(reactant-side acid))
  = 10^(15.7 − 19.2) = 10^−3.5 ≈ 3×10⁻⁴ — unfavorable. Hydroxide is a
  *stronger* base than the acetone enolate (its conjugate acid, water,
  has the lower pKa), so the equilibrium lies to the left. This is why
  ketone enolate formation requires alkoxide/amide/hydride bases whose
  conjugate acids have pKa comfortably above ~20 (NaOMe/MeOH gives only
  partial conversion; LDA, NaHMDS, NaH are used — D016 §11a.2).
- Favorable contrast: phenol + NaOH → phenoxide + H₂O. Proton donor on
  the left: phenol (pKa 10.0); on the right: water (15.7). Weaker acid
  (water) is on the product side → K = 10^(15.7 − 10.0) = 10^5.7
  ≈ 5×10⁵ — quantitative, which is why NaOH cleanly generates
  phenoxide. For ethanol (pKa 15.9): K = 10^(15.7 − 15.9) ≈ 0.6 —
  unfavorable; NaH or NaNH₂ is required. The ladder from D016 §6b.4
  is exactly this calculation iterated across substrates.

## 12b. Additional Worked Problems — Selectivity, Solvent Polarity, and Pericyclic Selection

### 12b.1 Temperature-dependent selectivity from ΔΔG‡

For two competing pathways giving products P1 and P2 with
ΔΔG‡ = G‡(P2) − G‡(P1) = +8.0 kJ/mol at 298 K (P1 major),
the product ratio is
[P1]/[P2] = exp(ΔΔG‡/RT) = exp(8000/(8.314×298)) = exp(3.23) ≈ 25:1.
At 348 K (refluxing toluene): ratio = exp(8000/(8.314×348)) =
exp(2.76) ≈ 15.8:1 — higher temperature *narrows* the ratio because the enthalpic
gap contributes less to ΔG‡ as T rises. If instead the selectivity were
entropy-driven (the major pathway having the looser TS), warming could
invert the trend — the sign of d ln(P1/P2)/d(1/T) reveals which.
Measure product ratios at two temperatures and extract ΔΔH‡ and ΔΔS‡
from a plot of ln(P1/P2) vs 1/T (the same Eyring/Arrhenius treatment
applied to a *ratio* rather than a rate). This is how asymmetric
catalysis selectivities are deconvoluted into enthalpic (steric/H-bond)
and entropic (organization) contributions (D018 §6b).

### 12b.2 Solvent polarity — quantitative Grunwald–Winstein-style estimate

For an SN1 solvolysis, rate enhancement on going from 80% EtOH to 50%
EtOH/H₂O is typically 10²–10⁴ (more water stabilizes the developing
carbocation better). Using the Grunwald–Winstein relation
log(k/k₀) = m·Y + l·N (Y = ionizing power, N = nucleophilicity;
m ≈ 1 for a substrate that develops full carbocation character —
tri-tert-butyl systems give m ~0.9–1.0, secondary systems m ~0.5–0.7;
approximate literature ranges, verify per substrate). If water has
Y ≈ −3.5 vs 80% EtOH Y ≈ +2.5 (Y scale relative to 80% EtOH = 0 —
verify sign conventions in the literature before applying), the log
rate shift is ~6 units → k ratio ~10⁶ for m = 1 — clearly exaggerated;
the practical range reflects that real substrates never reach m = 1.
The pedagogical point: solvent scales are *calibrated* on model
reactions and extrapolation requires care; qualitative use (more polar
protic solvent accelerates ionization) is safe, quantitative use needs
the actual Y/N values for the chosen solvent pair.

### 12b.3 Pericyclic selection rule — worked electrocyclic problem

Thermal electrocyclic ring opening of cyclobutene → butadiene:
4 π electrons = 4n (n=1) → **conrotatory** opening, the two termini
rotating in the same sense. Substituent geometry in the ring maps
uniquely onto diene geometry: for cis-3,4-dimethylcyclobutene the
outward conrotatory mode is sterically favored and gives the
(E,Z)-hexadiene; for trans-3,4-dimethylcyclobutene the favored
conrotatory sense gives the (E,E)-hexadiene while the alternative
sense would give (Z,Z) — trace the rotation explicitly before
assigning E/Z, since the mapping is a common exam trap (verify
against Fleming or Anslyn & Dougherty worked diagrams). This is a
stereospecificity proof: the reaction is suprafacial on the σ bond,
and the Woodward–Hoffmann rule fixes the geometry — no achiral or chiral
reagent can change the outcome; only photochemical (antarafacial for
4n) conditions invert it. Quantitative anchor: thermal barrier for
cyclobutene opening ~ 33 kcal/mol (Ea ≈ 138 kJ/mol — verify); the
conrotatory TS is ~ orbital-symmetry-allowed, essentially barrierless
in the π framework once σ begins to break; photochemical ring closure
of butadiene proceeds disrotatory under the same rules — a 4n system
photochemically allowed where thermal is forbidden (and vice versa for
6π systems: thermal disrotatory, photochemical conrotatory).

### 12b.4 Curtin–Hammett worked problem with numbers

Two conformers A and B of a substrate interconvert rapidly (ΔG° = +4
kJ/mol favoring A; K = [A]/[B] ≈ exp(4000/RT) ≈ 5.0 at 298 K).
A gives product P_A via TS_A; B gives P_B via TS_B. Suppose
G‡(TS_A from A) − G‡(TS_B from B) relative to a common zero: take
TS_A at +80 kJ/mol and TS_B at +76 kJ/mol (both measured from the
more stable conformer A). Product ratio under Curtin–Hammett:
[P_B]/[P_A] = exp(−(G‡_B_eff − G‡_A_eff)/RT) where the effective
barriers already include conformer populations. Since B is 4 kJ/mol
above A, its *effective* TS energy is 76 + 4 = 80 kJ/mol — equal to
TS_A → products form in ~1:1 ratio despite the 5:1 conformer
population! This is the classic counterintuitive result: the minor
conformer can give the major product when its TS is lower. The
corollary used constantly in synthesis (D018 §8a): product ratios
depend on TS energies relative to the *ground-state manifold*, not on
which conformer is more populated — verify conformer equilibration is
fast (NMR coalescence or computed barriers < ~20 kJ/mol) before
applying the rule.

### 12b.5 Entropy bookkeeping for intramolecular vs bimolecular steps

A unimolecular cyclization avoids the translational entropy loss of
bringing two molecules together (TΔS° for association ≈ −40 to −60
J mol⁻¹ K⁻¹ at 1 M standard state; at 298 K this is a TΔS penalty of
~12–18 kJ/mol for bimolecular association — approximate range).
Effective molarity argument: for a 5-exo-trig cyclization with
k_intra = 10⁵ s⁻¹ and the corresponding bimolecular rate k_inter =
1 M⁻¹ s⁻¹, the effective molarity EM = k_intra/k_inter = 10⁵ M —
the intramolecular reaction behaves as if the nucleophile were
present at 100,000 M. This explains why macrocyclizations need
high-dilution conditions (to suppress intermolecular oligomerization)
and why 5/6-membered rings form under conditions where acyclic
analogues barely react (D019 §5, D020 macrocycle biosynthesis).

### 12b.6 Kinetic vs thermodynamic control — a decision calculation

Worked example: reversible formation of two alkene isomers where the
thermodynamic product is more stable by ΔΔG° = −12 kJ/mol, giving
K = exp(12000/(8.314×298)) ≈ 130 at 298 K — at full equilibration the
thermodynamic product dominates ~99:1. Under kinetic control
(irreversible capture — low temperature, fast quench) the ratio is set
by ΔΔG‡ instead: if the kinetic TS lies 6 kJ/mol lower, the kinetic
product forms ~exp(6000/RT) ≈ 11:1. The experimental discriminator is
temperature and time: if the product ratio drifts toward the
thermodynamic product on standing or warming, the reaction is
reversible and the observed ratio is a Curtin–Hammett/thermodynamic
mixture; if the ratio is frozen at formation, it is kinetic. The same
logic governs Zaitsev/Hofmann ratios under E1 vs E2 conditions
(D016 §6b.1) and asymmetric hydrogenation where product inhibition can
erode ee over long reaction times — selectivity engineering is barrier
engineering, not equilibrium engineering.

## 13. Glossary (selected)

- **pKa** — acid dissociation constant logarithm; thermodynamic acidity.
- **Hammett σ/ρ** — substituent constant / reaction sensitivity.
- **Taft σ*, Es** — polar and steric substituent scales.
- **LFER** — linear free-energy relationship.
- **KIE** — kinetic isotope effect.
- **Curtin–Hammett** — product ratio from TS energies under fast equilibration.
- **Hammond postulate** — TS resembles nearer-energy species.
- **SN1/SN2/E1/E2** — substitution/elimination mechanism labels.
- **Leveling effect** — solvent limits achievable base strength.
- **Solvation** — solvent stabilization of ions/dipoles; controls many rates.

## 14. Major Equations

- ΔG° = −RT ln K; pKa relation ΔG° = 2.303RT·pKa.
- Hammett: log(k/k₀) = ρσ; Taft: log(k/k₀) = ρ*σ* + δEs.
- Eyring: k = (kBT/h) exp(ΔS‡/R) exp(−ΔH‡/RT).
- Arrhenius: k = A exp(−Ea/RT) (D026).
- Bigeleisen–Mayer KIE expression (isotope partition functions).
- Woodward–Hoffmann selection rules (4n vs 4n+2; suprafacial/antarafacial).

## 15. Bibliography (selected)

- Anslyn & Dougherty, *Modern Physical Organic Chemistry*, UC Press, 2006.
- Lowry & Richardson, *Mechanism and Theory in Organic Chemistry*.
- March's *Advanced Organic Chemistry* (Smith & March) — mechanism chapters.
- Hammett, L. P. *The Treatment of Chemical Reactions* (1970) — LFERs.
- Taft, R. W., *J. Phys. Chem.* 1952 (steric parameter).
- Fleming, *Pericyclic Reactions*; Fleming, *Molecular Orbitals and Organic Chemical Reactions* — Woodward–Hoffmann.
- Bordwell pKa tables; Evans pKa table ( compilations, verify current editions).
- IUPAC Gold Book — definitions of acidity/basicity scales.
