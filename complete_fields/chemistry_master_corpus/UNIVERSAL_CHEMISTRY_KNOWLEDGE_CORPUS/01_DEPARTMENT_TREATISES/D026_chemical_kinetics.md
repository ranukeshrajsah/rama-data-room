---
title: "D026 — Chemical Kinetics and Reaction Dynamics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D026_chemical_kinetics.md
document_type: document
last_reviewed: 2026-11-24
---
# D026 — Chemical Kinetics and Reaction Dynamics
- Domain ID: D026
- Department: VI — Reaction Chemistry and Chemical Dynamics
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 deepening: additional worked kinetics
  problems — integrated rate laws, fractional-order determination,
  enzyme inhibition, isotope effects, diffusion limit, induction/QSSA)
- Prior: 2026-11-24 (v0.3 expansion: complex reaction schemes,
  chain branching/explosion limits, and oscillatory/excitable kinetics)
- Authoring agent: F (specialist agent F)
- Status: draft
- Cross-references: D002, D004, D005, D017, D021, D027, D031, D043, D046, D052, D054, D055, D071, D081


## 1. Definition and scope

Chemical kinetics is the study of the rates, mechanisms, and dynamics of
chemical reactions — how fast reactants are consumed, what intermediate
states are traversed, and which atomic rearrangements occur along the path
from reactants to products. Where thermodynamics (D004) tells us whether a
reaction can occur, kinetics tells us whether it will occur on a laboratory
timescale and through which pathway. Reaction dynamics is the microscopic
companion: it concerns the time-resolved motion of nuclei and electrons
during a collision or along a potential energy surface, often on femtosecond
to millisecond timescales.

The central quantitative object is the **rate law**: an empirical relation
between the reaction rate and the activities (or concentrations) of the
species involved. The rate constant $k$, extracted from the rate law, is the
kinetic analog of the equilibrium constant $K$: $k$ encodes the probability
per unit time that a suitably energized, correctly oriented encounter
produces reaction, whereas $K$ encodes the thermodynamic driving force.
Neither is derivable from the other; together they constrain the transition
state energy via the Eyring equation.

Scope: homogeneous gas-, solution-, and surface-phase kinetics; elementary
reaction steps; chain mechanisms; transition state theory and its
extensions; experimental methods for measuring fast kinetics; connection
to thermodynamics, spectroscopy, and computation.

## 2. Historical development

- **18th–19th century.** Early observations (Berthollet, Wilhelmy 1850 for
  sucrose inversion) established that reaction rates depend on concentration
  and temperature. Wilhelmy's polarimetry-based rate measurements for
  sucrose + water → glucose + fructose are often cited as the first
  quantitative chemical kinetics study.
- **1864–1879.** Guldberg and Waage formalized the law of mass action,
  $v \propto [A]^a[B]^b$, borrowing the notation of equilibrium.
- **1884.** Van't Hoff showed the temperature dependence of rate constants
  parallels that of equilibrium constants, foreshadowing the thermodynamic
  interpretation of activation parameters.
- **1890s.** Arrhenius proposed the exponential temperature dependence
  $k = A\exp(-E_a/RT)$, motivated by the notion that only molecules with
  energy above a threshold react. The Arrhenius equation remains the default
  engineering description of temperature-dependent rates.
- **1912–1918.** Bodenstein measured atomic hydrogen chain reactions and
  developed the steady-state approximation; Ostwald and Nernst founded
  homogeneous catalysis kinetics.
- **1930s.** Eyring, Polanyi, and Wigner developed transition state theory
  (TST), providing the first statistical-mechanical expression for $k$.
  Evans and Polanyi independently described the potential energy surface
  and reaction coordinate.
- **1950s–1960s.** Norrish and Porter developed flash photolysis;
  Norrish–Rideal and Benson described radical chain kinetics in detail.
- **1970s–present.** Molecular beam and crossed-beam experiments
  (Lee, Zare, Bernstein), femtosecond laser spectroscopy (Zewail, Nobel
  Prize 1999), and ab initio TST (Truhlar, Fernández-Ramos) extended
  kinetics into the ultrafast and fully quantum regimes.

## 3. Mathematical foundations

### 3.1 Reaction rates and rate laws

For a reaction $aA + bB \to$ products, the **extent of reaction** $\xi$ is
defined by $n_i = n_{i,0} + \nu_i \xi$, where $\nu_i$ is the stoichiometric
coefficient (negative for reactants). The reaction rate is

$$r = \frac{1}{V}\frac{d\xi}{dt} = \frac{1}{\nu_i}\frac{1}{V}\frac{dn_i}{dt}
= \frac{1}{\nu_i}\frac{dc_i}{dt}$$

with units mol L⁻¹ s⁻¹ (or mol m⁻³ s⁻¹ in SI). For the reactant A:

$$-\frac{dc_A}{dt} = a\,r$$

The empirical **rate law** (differential form) is

$$r = k\,[A]^{x}[B]^{y}[C]^{z}\cdots$$

where $x, y, z$ are the **partial orders** and $x+y+z+\cdots$ is the
**overall order** $n$. The **rate constant** $k$ has units that depend on
order: (mol L⁻¹)¹⁻ⁿ s⁻¹, i.e. s⁻¹ for first order, L mol⁻¹ s⁻¹ for second
order. Partial orders are determined experimentally (initial rates, isolated
method, Ogg's method); they need not equal stoichiometric coefficients and
may be fractional or zero — e.g. the decomposition of acetaldehyde,
$\mathrm{CH_3CHO} \to \mathrm{CH_4} + \mathrm{CO}$, has rate
$k[\mathrm{CH_3CHO}]^{3/2}[\mathrm{O_2}]^{1/2}$ in its chain regime
(orders reflect the mechanism, not the balanced equation).

For a **single reactant** A with order $n$, the rate law integrates to:

- Zeroth order: $[A] = [A]_0 - kt$; $t_{1/2} = [A]_0/2k$ (zero-order $k$ in mol L⁻¹ s⁻¹).
- First order: $\ln[A] = \ln[A]_0 - kt$ or $[A] = [A]_0 e^{-kt}$; $t_{1/2} = \ln 2/k \approx 0.693/k$ (independent of $[A]_0$); $k$ in s⁻¹.
- Second order (equal initial conc.): $1/[A] = 1/[A]_0 + kt$; $t_{1/2} = 1/(k[A]_0)$; $k$ in L mol⁻¹ s⁻¹.
- Second order (A + B, $[A]_0 \neq [B]_0$):
  $\ln\dfrac{[B]/[B]_0}{[A]/[A]_0} = ([B]_0-[A]_0)kt$.

The integrated forms are primary diagnostics: a plot of $\ln[A]$ vs $t$
linear → first order; $1/[A]$ vs $t$ linear → second order; $[A]$ vs $t$
linear → zeroth order. Half-life dependence on initial concentration
distinguishes order when data are limited.

### 3.2 The Arrhenius equation

$$k = A\,e^{-E_a/RT} = A\,e^{-E_a/(RT)}$$

- $A$ — **pre-exponential (frequency) factor**, units of $k$; interpreted
  (collision theory) as the frequency of suitably oriented encounters.
- $E_a$ — **activation energy**, J mol⁻¹; the minimum energy the reacting
  system must possess along the reaction coordinate.
- $R = 8.314$ J mol⁻¹ K⁻¹; $T$ in kelvin.

Linear form: $\ln k = \ln A - E_a/(RT)$. A plot of $\ln k$ vs $1/T$ gives
slope $-E_a/R$ and intercept $\ln A$. Two-temperature form:

$$\ln\frac{k_2}{k_1} = -\frac{E_a}{R}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)$$

A widely used rule of thumb (van't Hoff/Arrhenius): rates roughly double
for each 10 K increase near room temperature when $E_a \approx 50$–60
kJ mol⁻¹.

**Collision theory** (hard-sphere model) writes

$$k = P\,Z\,e^{-E_a/RT},\qquad Z = \sigma\sqrt{\frac{8k_BT}{\pi\mu}}$$

where $Z$ is the collision frequency per unit concentration, $\sigma$ the
reaction cross-section, $\mu$ the reduced mass, and $P$ the steric
probability factor (often ≪ 1, e.g. $10^{-4}$–$10^{-6}$ for many organic
reactions — evidence that collision theory alone under-predicts selectivity;
TST supersedes it).

### 3.3 Transition state theory (Eyring equation)

TST assumes a quasi-equilibrium between reactants and an activated complex
at the top of the barrier:

$$k = \kappa\,\frac{k_BT}{h}\,\frac{Q^\ddagger}{Q_A Q_B\cdots}\,e^{-\Delta E_0^\ddagger/RT}$$

More practically,

$$k = \kappa\,\frac{k_BT}{h}\,e^{\Delta S^\ddagger/R}\,e^{-\Delta H^\ddagger/RT}$$

- $k_B = 1.381\times10^{-23}$ J K⁻¹, $h = 6.626\times10^{-34}$ J s,
  $\kappa$ = transmission coefficient (~1 for heavy-atom motion; <1 when
  tunneling is significant).
- At 298.15 K, $k_BT/h \approx 6.21\times10^{12}$ s⁻¹.
- $\Delta H^\ddagger$ and $\Delta S^\ddagger$ are obtained from the
  temperature dependence: $\ln(k/T) = \ln(k_B/h) + \Delta S^\ddagger/R
  - \Delta H^\ddagger/(RT)$ (Eyring plot). For solution reactions,
  $E_a \approx \Delta H^\ddagger + RT$ for unimolecular steps and
  $E_a \approx \Delta H^\ddagger + 2RT$ for bimolecular steps.
- $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$ relates to
  $k$ at temperature $T$: $k = (k_BT/h)e^{-\Delta G^\ddagger/RT}$.
  A barrier of $\Delta G^\ddagger = 80$ kJ mol⁻¹ at 298 K gives
  $k \sim 1$ s⁻¹; each ~5.7 kJ mol⁻¹ increase in $\Delta G^\ddagger$
  reduces $k$ by a factor of 10 at room temperature.

**Tunneling.** For light particles (H, D, e⁻) at low temperature or narrow
barriers, the Wigner correction $\kappa = 1 + \frac{1}{24}\left(\frac{h\nu^\ddagger}{k_BT}\right)^2$
and more elaborate Bell/Eckart treatments show tunneling can dominate below
the "crossover temperature" $T_c = \hbar\omega^\ddagger/(2\pi k_B)$.

**Kinetic isotope effects.** Replacing H with D lowers zero-point energy in
the reactant more than in the symmetric TS, giving primary KIEs
$k_H/k_D$ typically 2–8 for C–H cleavage at 298 K (maximum ~6.9 at 298 K
for complete loss of the stretching ZPE in the TS — the Swain–Schaad
relation $k_H/k_T \approx (k_H/k_D)^{1.44}$ provides a consistency check).
KIEs are mechanistic probes (see D027).

## 4. Physical picture and microscopic foundations

A reaction proceeds on a **potential energy surface (PES)** spanned by all
nuclear coordinates. The minimum-energy path connects reactant and product
valleys through a first-order saddle point — the **transition state** —
characterized by one imaginary vibrational frequency (the reaction
coordinate). TST replaces the complicated recrossing dynamics of the
barrier region with a single statistical flux through the dividing surface.

The **reaction coordinate** is a collective nuclear motion (e.g., C–C bond
formation, proton transfer, conformational change). For reactions in
solution, solvent reorganization contributes to $\Delta G^\ddagger$;
Marcus-type solvent reorganization theory (see D027) describes electron and
proton transfer barriers as largely solvent-controlled.

**Energy flow.** In the gas phase, reactants must collide with energy above
the barrier along the reaction coordinate and correct orientation. In
solution, the solvent cage (~10⁻¹¹–10⁻¹² s lifetime at room temperature)
traps geminate pairs, enabling secondary encounters that dominate for
radical and ion-pair mechanisms.

## 5. Atomic and molecular basis of rates

- **Molecularity**: number of molecules in an *elementary* step.
  Unimolecular (A → products), bimolecular (A + B → products), termolecular
  (rare; e.g., NO + O₂ recombination requires a third body M for energy
  removal: NO + O₂ + M → NO₂ + O + M).
- **Order** (empirical) vs **molecularity** (mechanistic): order = sum of
  partial orders; for an elementary step order = molecularity, but overall
  reactions routinely show orders differing from stoichiometry because the
  rate law reflects only the slowest steps.
- **Rate-determining step (RDS)**: the slowest elementary step in a
  sequential mechanism; steps before it equilibrate rapidly (pre-equilibrium),
  steps after it are fast. When two steps have comparable rates the concept
  blurs and steady-state treatment of all intermediates is required.
- **Intermediates** (local PES minima, finite lifetime) vs **transition
  states** (saddle points, no minimum). Distinguishing them is the core of
  mechanistic kinetics (D027).

## 6. Laws and relations

### 6.1 Rate law and its determination

Initial-rate method: measure $r_0$ at $t=0$ for several concentrations with
each varied independently. $\log(r_0) = \log k + x\log[A] + y\log[B]$ —
regression yields orders. Isolated method (Ogg): vary one reactant at a time
with others constant. For reversible reactions, the **net rate** is

$$r = r_f - r_r = k_f\prod[A_i]^{x_i} - k_r\prod[B_j]^{y_j}$$

At equilibrium $r_f = r_r$, giving the crucial relation

$$\frac{k_f}{k_r} = K_c \quad\text{(for elementary steps; }K_c\text{ in }c^\circ\text{-based units)}$$

For a multistep mechanism this generalizes to $K = \prod_i K_i$ with each
step's $k_f/k_r = K_i$.

### 6.2 Steady-state and pre-equilibrium approximations

For intermediate I in A ⇌ I → P:

- **Pre-equilibrium** (fast first step): $[I]/[A] = k_1/k_{-1}$, then
  $r = k_2[I] = (k_1k_2/k_{-1})[A]$ — effective $k = k_1k_2/k_{-1}$.
- **Steady state** ($d[I]/dt \approx 0$): for A → I → P with $k_1, k_{-1},
  k_2$:
  $$r = \frac{k_1k_2[A] - k_{-1}k_{-2}[P]}{k_{-1}+k_2}$$
  In the irreversible limit, $k_{\mathrm{obs}} = k_1k_2/(k_{-1}+k_2)$.
  The steady-state approximation underlies Michaelis–Menten enzyme kinetics
  and Lindemann unimolecular decomposition.

### 6.3 Lindemann mechanism (unimolecular reactions)

For A → products observed as first order at high pressure but second order
at low pressure:

$$A + A \xrightleftharpoons[k_{-1}]{k_1} A^* + A,\qquad A^* \xrightarrow{k_2} P$$

Applying steady state to energized $A^*$:

$$k_{\mathrm{obs}} = \frac{k_1k_2[A]}{k_{-1}[A]+k_2}$$

High $[A]$: $k_2 \gg k_{-1}[A]$ fails → $k_{\mathrm{obs}} \to k_1k_2/(k_{-1}[A])\cdot[A] = k_1k_2/k_{-1}$... more precisely $k_{\mathrm{obs}} \approx k_2$ when $k_{-1}[A] \gg k_2$ (termolecular-looking second order at low pressure: $r = k_1k_2[A]^2/k_{-1}$). The Lindemann falloff curve ($k_{\mathrm{obs}}$ vs pressure) is the classic signature of unimolecular reactions; RRKM/master-equation theory (see §9) refines it statistically.

### 6.4 Chain reactions

Three stages:

- **Initiation**: production of chain carriers (radicals), e.g.
  $\mathrm{Cl_2} \xrightarrow{h\nu} 2\,\mathrm{Cl^\bullet}$.
- **Propagation**: carrier regenerates itself while converting reactant,
  e.g. $\mathrm{Cl^\bullet} + \mathrm{H_2} \to \mathrm{HCl} + \mathrm{H^\bullet}$;
  $\mathrm{H^\bullet} + \mathrm{Cl_2} \to \mathrm{HCl} + \mathrm{Cl^\bullet}$.
- **Termination**: carriers destroyed on walls or by recombination,
  e.g. $2\,\mathrm{Cl^\bullet} \to \mathrm{Cl_2}$ or wall quenching.

Steady-state on carriers gives rate laws like $r \propto [\mathrm{Cl_2}]^{1/2}[\mathrm{H_2}]$ for H₂ + Cl₂ (third-body initiation makes the order depend on mechanism details). **Inhibition** occurs when a species consumes carriers without propagating (e.g., O₂ inhibiting H₂–Cl₂ chains by H• + O₂ → HO₂•).

### 6.5 Complex reaction schemes: consecutive, parallel, reversible

Real reactions rarely consist of a single step. Three canonical topologies
organize most kinetic schemes (network theory formalizes this in D027 §9):

**Consecutive reactions** A → I → P with first-order steps $k_1, k_2$:

$$[A](t) = [A]_0 e^{-k_1 t},\qquad
[I](t) = [A]_0\frac{k_1}{k_2-k_1}\left(e^{-k_1 t}-e^{-k_2 t}\right)$$

The intermediate concentration passes through a maximum at
$t_{\max} = \ln(k_2/k_1)/(k_2-k_1)$, with
$[I]_{\max} = [A]_0\,(k_1/k_2)^{k_2/(k_2-k_1)}$ (for $k_1\neq k_2$;
for $k_1=k_2=k$, $[I]=k[A]_0 t e^{-kt}$, a gamma-shaped curve).
Product formation $r_P = k_2[I]$ is therefore sigmoidal — slow at first
(no intermediate yet), fastest near $[I]_{\max}$, then declining as
reactant depletes. Consecutive schemes are the kinetic signature of
**induction periods** observed in radical polymerizations, enzyme
multi-step turnovers, and radiolysis spur chemistry. Reversible
consecutive schemes A ⇌ I ⇌ P reduce to coupled linear ODEs solvable by
eigenvalues; the slowest relaxation eigenvalue controls the long-time
approach to equilibrium.

**Parallel reactions** A → P₁ and A → P₂ with rates $k_1, k_2$: the
product ratio is constant, $[P_1]/[P_2] = k_1/k_2$, independent of
conversion — the basis of **product-determining branching** in mechanism
(D027). If the parallel paths have different orders (e.g., P₁ from a
bimolecular step, P₂ from a unimolecular step), the ratio drifts with
concentration and temperature, and the "kinetic vs thermodynamic
product" problem of §13 becomes quantitative.

**Competing first-order + second-order consumption of a common
intermediate** underlies selectivity in enzyme networks (D031) and
combustion models: for intermediate I consumed by two paths,
$\mathrm{selectivity} = k_1[	ext{path 1 species}]/k_2[\text{path 2
species}]$ — controlling selectivity means tuning one rate constant or
the concentration of the competing partner.

### 6.6 Branching and explosion limits

**Chain branching** occurs when a propagation step produces *more* than
one chain carrier (or a carrier plus a species that regenerates a
carrier). The archetype is hydrogen–oxygen combustion:

- Initiation: $	frac12\mathrm{H_2} + \mathrm{M} \to \mathrm{H^\bullet} + \mathrm{M}$
  (or $	frac12\mathrm{H_2} + \mathrm{O_2} \to \mathrm{OH^\bullet} + \mathrm{O^\bullet}$).
- Propagation: $\mathrm{H^\bullet} + \mathrm{O_2} \to \mathrm{OH^\bullet} + \mathrm{O^\bullet}$;
  $\mathrm{H^\bullet} + \mathrm{O_2} + \mathrm{M} \to \mathrm{HO_2^\bullet} + \mathrm{M}$
  (HO₂• is relatively unreactive — a chain-terminating reservoir);
  $\mathrm{OH^\bullet} + \mathrm{H_2} \to \mathrm{H_2O} + \mathrm{H^\bullet}$;
  $\mathrm{O^\bullet} + \mathrm{H_2} \to \mathrm{OH^\bullet} + \mathrm{H^\bullet}$.
- Termination: $\mathrm{H^\bullet} + \mathrm{OH^\bullet} + \mathrm{M} \to
  \mathrm{H_2O} + \mathrm{M}$; $\mathrm{H^\bullet} + \mathrm{H^\bullet} +
  \mathrm{M} \to \mathrm{H_2} + \mathrm{M}$; wall quenching.

For the net reaction $2\mathrm{H_2} + \mathrm{O_2} \to 2\mathrm{H_2O}$,
chain branching competes with termination. Semenov's treatment: the
radical population grows when the branching rate exceeds termination,
giving an **explosion** — a runaway radical avalanche. Mixtures of H₂
and O₂ exhibit **lower and upper explosion limits** as functions of
pressure and temperature: at low pressure, wall termination removes
radicals faster than branching produces them (below the lower limit);
at very high pressure, termolecular termination dominates (above the
upper limit). Hydrocarbon–air mixtures (CH₄, C₃H₈) show the same
phenomenology with fuel-dependent limits — the physical basis of
gas-explosion safety engineering (D071, D093). The critical condition
for thermal explosion (non-chain, purely thermal runaway) is the
balance between heat generation $q_{gen} \propto k(T)e^{-E_a/RT}
[T-T_0]$ and heat loss $q_{loss} \propto (T - T_{coolant})$: the
Semenov criterion yields a critical temperature above which no steady
state exists, and an induction time that diverges near the boundary —
the quantitative basis of runaway-reaction assessment in process safety
(D071).

**Branching networks and selectivity**: combustion and atmospheric
oxidation networks (D027 §9.4, D043) contain hundreds of branching
points where radical fate decides product identity. Sensitivity
analysis on such networks typically finds that the largest sensitivities
concentrate on a handful of branching/propagation steps — which is why
a few measured rate constants dominate model uncertainty.

### 6.7 Oscillatory and excitable reactions

Far from equilibrium, kinetic networks can display **sustained
oscillations** — periodic concentration changes with no external
driver — when autocatalysis and negative feedback are both present.
Requirements (roughly): an open or flow system, at least two coupled
intermediates with timescale separation, autocatalytic production of an
activator, and inhibitory feedback. Closed systems eventually reach
equilibrium and oscillations die out (or persist for many cycles if the
equilibrium is only weakly attracting — e.g., the Briggs–Rauscher system
oscillates for tens of minutes in a closed beaker before exhausting).

- **Belousov–Zhabotinsky (BZ) reaction**: oxidation of malonic acid by
  bromate, catalyzed by Ce³⁺/Ce⁴⁺ or Fe(phen)₃²⁺/³⁺. The
  Field–Körös–Noyes (FKN) mechanism (1974) reduced it to a few key
  steps: bromate oxidizes bromide to bromine (producing Br⁻
  autocatalytically suppressed by malonic acid); the metal catalyst
  oscillates between reduced and oxidized states on a slow timescale.
  The celebrated **Oregonator** model (Field–Noyes, 1972) is a
  three-variable reduction:
  $$\mathrm{A + Y \xrightarrow{k_1} X + P};\quad
  \mathrm{X + Y \xrightarrow{k_2} 2P};\quad
  \mathrm{A + X \xrightarrow{k_3, k_4} 2X + Z};\quad
  \mathrm{2X \xrightarrow{k_5} A + Z};\quad
  \mathrm{Z \xrightarrow{k_6} fY}$$
  with $f \approx 1$ a stoichiometric factor and X the autocatalytic
  intermediate. The model reproduces relaxation oscillations — slow
  induction, fast switch, refractory period — analogous to nerve
  action potentials. Spatial BZ systems form **target patterns and
  spiral waves** (Belousov's disks, Zhabotinsky's propagating waves);
  excitable-media models (FitzHugh–Nagumo equations) describe wave
  propagation and are used as phenomenological models of cardiac tissue
  and neural excitation (D031, D032).
- **Briggs–Rauscher reaction**: iodate + hydrogen peroxide + malonic
  acid + Mn²⁺ + malonic acid, with luminol/phenolphthalein indicators —
  produces vivid color and chemiluminescence oscillations (~40–60 s
  period) in closed systems.
- **Other oscillators**: Bray–Liebhafsky (iodate–H₂O₂–malonic acid),
  phosphite–iodate (clock), glucose oxidase–peroxidase (enzymatic
  oscillator), CO oxidation on Pt surfaces (heterogeneous
  oscillations — see D029), electrodissolution of metals
  (electrochemical oscillators — D028).
- **Theoretical tools**: linear stability analysis of steady states
  (eigenvalues with positive real part → instability → oscillation via
  Hopf bifurcation); stoichiometric network analysis and **deficiency
  theory** (Feinberg) classify which network topologies admit
  multiple steady states and oscillations; limit-cycle analysis
  (Poincaré maps) quantifies period and amplitude.

Oscillating reactions matter beyond chemistry pedagogy: they are the
simplest experimental realizations of **dissipative structures**
(Prigogine) and inform models of biological rhythms, glycolytic
oscillations in yeast, circadian clocks, and synthetic biology
oscillators (D032, D082).

## 7. Thermodynamic connections

- $k_f/k_r = K_c$ for an elementary step; for overall reactions
  $\prod (k_{f,i}/k_{r,i})$ along the path gives $K$. The **equilibrium
  constant is the ratio of forward to reverse rate constants** — a kinetic
  restatement of thermodynamics.
- **Activation parameters** are state functions of the TS: $\Delta G^\ddagger,
  \Delta H^\ddagger, \Delta S^\ddagger$ obey the same thermodynamic
  relations as ordinary quantities (e.g., $\Delta G^\ddagger = -RT\ln K^\ddagger$,
  where $K^\ddagger$ is the quasi-equilibrium constant for TS formation).
- **Compensation effect**: empirical linear correlation
  $\ln A = a + bE_a$ (or $\Delta H^\ddagger$ vs $\Delta S^\ddagger$) observed
  across reaction families — often an artifact of comparing reactions with
  different molecularity; flagged as a caution in data analysis.
- Kinetics does not determine equilibrium yield; a fast reaction with
  $K<1$ still gives little product. Conversely slow reactions may be
  driven by Le Chatelier (D004, D005).

## 8. Reactions, mechanisms, and examples

- **SN1 solvolysis**: rate $= k[	ext{RX}]$ (first order, independent of
  nucleophile); mechanism R–X → R⁺ + X⁻ (RDS) then fast capture.
- **SN2**: rate $= k[	ext{RX}][\text{Nu}^-]$; concerted backside attack,
  inversion of configuration.
- **Ester hydrolysis (base-catalyzed)**: rate $= k[	ext{ester}][\text{OH}^-]$;
  acyl-oxygen cleavage proven by $^{18}$O labeling.
- **Enzyme catalysis**: Michaelis–Menten $v = V_{\max}[S]/(K_M+[S])$;
  $V_{\max} = k_{\mathrm{cat}}[E]_0$. Typical $k_{\mathrm{cat}}$ values
  $10^2$–$10^7$ s⁻¹; catalytic proficiency $k_{\mathrm{cat}}/K_M$ approaches
  $10^8$–$10^9$ M⁻¹ s⁻¹, the diffusion limit (see D031, D081).
- **Combustion/chain oxidation**: hydrocarbon oxidation shows complex
  networks with hundreds of elementary steps; rate laws extracted by
  sensitivity analysis (CHEMKIN-type mechanisms).

## 9. Structure–property and mechanistic relations

- **Steric effects**: ortho substituents retard bimolecular attack;
  Taft steric parameter $E_s$ and Charton's $\nu$ quantify steric bulk in
  LFERs (D027).
- **Conjugation and resonance** stabilize TSs or intermediates: allylic
  and benzylic systems react faster via delocalized TSs.
- **Ring strain**: cyclopropane/cyclobutane ring-opening barriers are low
  (~115 kJ mol⁻¹ for cyclopropane isomerization, (unverified) textbook
  value) due to angle strain release.
- **Leaving group ability** correlates with conjugate-acid pKa (better
  leaving groups are weaker bases), a thermodynamic–kinetic correlation
  exploited in mechanism design.
- **Solvent polarity**: rates of charge-separated TSs accelerate in polar
  solvents; Grunwald–Winstein $m$ parameter quantifies solvent ionizing
  power (D017).

## 10. Experimental methods

- **Conventional (minutes–hours)**: titration, spectrophotometry
  (Beer–Lambert monitoring of a colored species), conductimetry, pH
  electrodes, dilatometry, polarimetry (historical).
- **Stopped-flow** (dead time ~1–5 ms, some designs ~0.1 ms): rapid mixing
  of two reactant streams followed by optical detection; workhorse for
  inorganic/organic solution kinetics, e.g., complex formation, electron
  transfer.
- **Flash photolysis** (Norrish–Porter): nanosecond laser pulse creates
  transient intermediates; time-resolved UV-Vis/IR absorption follows their
  decay; basis of many radical and excited-state studies.
- **Temperature jump (T-jump)**: rapid heating ( joule discharge, ~10⁶ K/s)
  perturbs equilibrium; relaxation kinetics give forward+reverse rates;
  dead times ~1 µs.
- **Pressure jump / ultrasonic relaxation**: pressure or sound waves
  perturb equilibria; measures fast proton transfers and conformational
  changes (ns–µs).
- **NMR line-shape analysis**: exchange between sites broadens/coalesces
  resonances; gives rates $10^{-2}$–$10^4$ s⁻¹ via the Gutowsky–Holm
  equations; 2D EXSY extends to slower exchanges.
- **Quenching methods**: Stern–Volmer $I_0/I = 1 + k_q\tau_0[Q]$ gives
  quenching rate constants $k_q$; diffusion-limited $k_q \approx
  10^{10}$ M⁻¹ s⁻¹ sets the scale for bimolecular solution encounters.
- **Molecular beams / crossed beams**: state-to-state reaction dynamics,
  angular distributions, energy partitioning (see D054).
- **Ultrafast spectroscopy**: femtosecond pump–probe (transient absorption,
  time-resolved IR/Raman, photoelectron spectroscopy) resolves bond
  making/breaking in real time (see D055).
- **Computational**: ab initio and DFT transition states (imaginary
  frequency check), variational TST, RPMD (ring-polymer MD for tunneling),
  master-equation RRKM for unimolecular falloff (see D046).

## 11. Analytical and quantitative aspects

- Error propagation: rate constants from slope/intercept of linear fits;
  orders from log–log slopes carry larger uncertainty than $k$.
- Activation parameters from Eyring/Arrhenius plots are correlated;
  reporting should include the temperature range and number of points.
- Units discipline: all concentrations in mol L⁻¹ (or mol m⁻³ SI); $k$ units
  must be stated with the order.
- **Isokinetic temperature**: the isokinetic relationship $T_{\mathrm{iso}}$
  where $\ln A$ vs $E_a$ plots intersect; interpretation debated.
- Validation: measure rates at ≥3 temperatures; check mass balance and
  product identity; exclude catalysis by trace metals (clean glassware,
  chelators).

## 12. Advanced models

- **Variational TST**: move the dividing surface to minimize the computed
  rate; essential for loose TSs (radical recombination, ion–molecule
  reactions).
- **RRKM / master equation**: statistical treatment of unimolecular
  reactions including collisional energy transfer; predicts falloff curves.
- **Kramers' theory**: Brownian-dynamics treatment of barrier crossing in
  solution; turnover between energy-diffusion and spatial-diffusion regimes.
- **Nonadiabatic TST / surface hopping**: for reactions involving curve
  crossings (electron transfer, photochemistry, ISC).
- **Machine-learned potentials**: neural-network PESs + TST enable kinetics
  of systems intractable for ab initio methods (emerging, (unverified)
  maturity for quantitative rates).

## 13. Applications

- Reactor design and safety (D071): runaway reaction assessment relies on
  measured $E_a$, adiabatic induction times.
- Shelf-life prediction for pharmaceuticals and polymers (Arrhenius
  extrapolation; accelerated aging).
- Atmospheric chemistry (D043): rate coefficients for radical reactions
  parameterized as $k(T) = A(T/300)^n e^{-E_a/RT}$ in chemical transport
  models.
- Enzyme engineering and drug design (D031, D081).
- Combustion modeling (hundreds of species/mechanisms in CHEMKIN).
- Corrosion and electrochemical kinetics feed into D028.

## 14. Safety

- Kinetic measurements of hazardous reactions must be performed in
  classified fume hoods with appropriate shielding; exothermic reactions
  can accelerate catastrophically ($\dot T \propto E_a e^{-E_a/RT}$
  feedback — thermal runaway).
- Chain reactions (peroxides, acetylene chemistry) require inhibition and
  dilution controls; never concentrate peroxidizable solvents.
- Laser photolysis and high-power lamps require eye/skin protection;
  UV generates ozone in air.
- Toxics handling: many mechanistic probes (radicals, heavy metals)
  require standard chemical hygiene (see D093).

## 15. Frontier research

- Femtosecond-to-attosecond resolution of TS passage and proton-coupled
  electron transfer.
- Quantum tunneling control: heavy-atom tunneling in enzymatic H-transfer
  and in [1,5]-H shifts observed at cryogenic temperatures.
- Non-equilibrium and driven chemical systems: dissipative structures,
  oscillating reactions (Belousov–Zhabotinsky), reaction networks far from
  equilibrium.
- Data-driven kinetics: automated microfluidic kinetic screening
  (self-driving labs, D099).
- Quantum effects on rates at low temperature (below crossover,
  tunneling-dominated regimes in interstellar chemistry, D042).

## 16. Cross-disciplinary connections

- **D002/D004**: activation parameters vs thermodynamic quantities.
- **D052**: statistical mechanics foundation of TST (partition functions).
- **D054**: molecular reaction dynamics — TST is its statistical limit.
- **D017**: physical organic interpretation of rates (Hammett, LFERs).
- **D081/D031**: enzyme kinetics specialization.
- **D046**: computational kinetics (ab initio TST, MD).
- **D028**: electrochemical kinetics (Butler–Volmer is an interface
  analog of TST).

## 17. Worked kinetics problems

This section works through representative problems of the kind encountered
in physical chemistry courses and research. Numerical data are
illustrative/textbook-style values chosen for internal consistency;
constants are stated where used.

### 17.1 Determining order and rate constant from concentration–time data

Consider the decomposition A → products monitored by absorbance.
Hypothetical data constructed to be consistent at the stated precision:

| t / s | 0 | 100 | 200 | 300 | 400 |
|-------|------|------|------|------|------|
| [A] / mol L⁻¹ | 0.500 | 0.389 | 0.303 | 0.236 | 0.184 |

Successive concentration ratios are 0.778, 0.779, 0.779, 0.780 — constant
within rounding → **first order** (a second-order reaction would show a
doubling of half-life; a zeroth-order reaction linear decay).

$$k = -\frac{\ln([A]/[A]_0)}{t} = -\frac{\ln(0.778)}{100} = 2.5\times10^{-3}\ \mathrm{s^{-1}}$$

Check at t = 400 s: $\ln([A]_0/[A]) = \ln(0.500/0.184) = \ln 2.717 = 0.999
\approx kt = 1.0$ → $[A] = 0.500\,e^{-1.0} = 0.184$ mol L⁻¹ ✓.

Half-life: $t_{1/2} = \ln 2/k = 0.693/2.5\times10^{-3} = 277$ s;
after three half-lives (831 s) $[A] \approx 0.500/8 = 0.063$ mol L⁻¹.

**Contrast — second order** (A + A → P, equal initial concentrations,
$[A]_0 = 0.200$ mol L⁻¹, $k = 0.050$ L mol⁻¹ s⁻¹):
$1/[A] = 5.00 + 0.050t$; at t = 100 s, $[A] = 1/(5+5) = 0.100$ mol L⁻¹
(half consumed — consistent with $t_{1/2} = 1/(k[A]_0) = 100$ s); at
t = 400 s, $[A] = 1/25 = 0.040$ mol L⁻¹. Note the half-life has doubled
relative to the first interval's implicit first-order value — the classic
order diagnostic.

**A + B with unequal initial concentrations.** Let $[A]_0 = 0.100$ M,
$[B]_0 = 0.200$ M, $k = 0.020$ L mol⁻¹ s⁻¹, 1:1 stoichiometry so
$[A] = [A]_0 - x$, $[B] = [B]_0 - x$:

$$\ln\!\left(\frac{[B]/[B]_0}{[A]/[A]_0}\right) = ([B]_0 - [A]_0)\,k\,t$$

At t = 200 s the right side is $0.100 \times 0.020 \times 200 = 0.400$, so
the log term equals $e^{0.400} = 1.492$:

$$(0.200 - x)\,(0.100) = 1.492\,(0.200)\,(0.100 - x)$$
$$0.0200 - 0.100x = 0.0298 - 0.2984x \;\Rightarrow\; x = 0.0495\ \mathrm{M}$$

Thus $[A] = 0.0505$ M, $[B] = 0.1505$ M at 200 s (~50% of A consumed).
Sanity check: initial rate $r_0 = k[A]_0[B]_0 = 4.0\times10^{-4}$ mol
L⁻¹ s⁻¹; average rate over 200 s $= 0.0495/200 = 2.5\times10^{-4}$ mol
L⁻¹ s⁻¹ — lower, consistent with declining reactant concentrations.

### 17.2 Arrhenius analysis worked example

Suppose $k(298\ \mathrm{K}) = 2.0\times10^{-5}$ s⁻¹ and
$k(318\ \mathrm{K}) = 8.0\times10^{-5}$ s⁻¹ (hypothetical, consistent).

$$\ln\frac{k_2}{k_1} = \ln 4 = 1.386$$

$$\frac{1}{T_1} - \frac{1}{T_2} = \frac{T_2 - T_1}{T_1T_2}
= \frac{20}{298 \times 318} = 2.11\times10^{-4}\ \mathrm{K^{-1}}$$

$$E_a = R\,\frac{\ln(k_2/k_1)}{1/T_1 - 1/T_2}
= 8.314 \times \frac{1.386}{2.11\times10^{-4}} = 5.46\times10^{4}\ \mathrm{J\,mol^{-1}}
\approx 55\ \mathrm{kJ\,mol^{-1}}$$

$$A = k_1 e^{E_a/RT_1} = 2.0\times10^{-5}\,
\exp\!\left(\frac{54600}{8.314 \times 298}\right)
= 2.0\times10^{-5} \times 3.75\times10^{9}
\approx 7.5\times10^{4}\ \mathrm{s^{-1}}$$

Prediction at 338 K:
$\ln(k_3/k_1) = (E_a/R)(1/298 - 1/338) = 6566 \times 3.97\times10^{-4}
= 2.61$ → $k_3 = 2.0\times10^{-5} e^{2.61} = 2.7\times10^{-4}$ s⁻¹.
Rule-of-thumb check: $E_a \approx 55$ kJ mol⁻¹ gives roughly a doubling
of rate per 10 K — the data show ×4 per 20 K, consistent.

### 17.3 Eyring analysis worked example

Suppose $k(298\ \mathrm{K}) = 1.0\times10^{5}$ s⁻¹ and
$k(318\ \mathrm{K}) = 4.0\times10^{5}$ s⁻¹ (chosen to give clean values).

$$\Delta H^\ddagger = R\,
\frac{\ln(k_2/T_2) - \ln(k_1/T_1)}{1/T_1 - 1/T_2}$$

$$\ln\!\left(\frac{k_2/T_2}{k_1/T_1}\right)
= \ln\!\left(4 \times \frac{298}{318}\right) = \ln 3.748 = 1.321$$

$$\Delta H^\ddagger = 8.314 \times \frac{1.321}{2.11\times10^{-4}}
\approx 52\ \mathrm{kJ\,mol^{-1}}$$

$$\Delta G^\ddagger(298) = RT\ln\!\left(\frac{k_BT/h}{k}\right)
= 8.314 \times 298 \times \ln\!\left(\frac{6.21\times10^{12}}{1.0\times10^{5}}\right)
= 2478 \times 17.95 \approx 44.5\ \mathrm{kJ\,mol^{-1}}$$

$$\Delta S^\ddagger = \frac{\Delta H^\ddagger - \Delta G^\ddagger}{T}
= \frac{52 - 44.5}{298} \approx +0.025\ \mathrm{kJ\,K^{-1}\,mol^{-1}}
\approx +25\ \mathrm{J\,K^{-1}\,mol^{-1}}$$

A modestly positive $\Delta S^\ddagger$ is typical of a unimolecular
reaction whose transition state is slightly looser than the reactant.
For a unimolecular step $E_a \approx \Delta H^\ddagger + RT
\approx 52 + 2.5 = 54.5$ kJ mol⁻¹ — consistent with the Arrhenius $E_a$
found in §17.2, illustrating the $E_a$–$\Delta H^\ddagger$ relation.

**Barrier scaling rule**: since $k \propto e^{-\Delta G^\ddagger/RT}$,
each additional $RT\ln 10 = 5.71$ kJ mol⁻¹ of barrier lowers $k$ by a
factor of 10 at 298 K. Slowing a reaction from $10^{5}$ to $10^{-5}$
s⁻¹ therefore requires $\Delta\Delta G^\ddagger \approx 57$ kJ mol⁻¹ —
the origin of enzyme catalytic proficiency (§13, D029 §3.2).

### 17.4 Lindemann falloff worked example

Mechanism: $A + M \xrightleftharpoons[k_{-1}]{k_1} A^* + M$, then
$A^* \xrightarrow{k_2} P$, with $k_1 = 10^{-3}$ L mol⁻¹ s⁻¹,
$k_{-1} = 10^{6}$ L mol⁻¹ s⁻¹, $k_2 = 10^{4}$ s⁻¹. The crossover
concentration is $[M]^* = k_2/k_{-1} = 10^{-2}$ mol L⁻¹.

Pseudo-first-order coefficient in A:
$k_{\mathrm{obs}} = k_1k_2[M]/(k_{-1}[M] + k_2)$.

- **Low pressure**, $[M] = 10^{-4}$ M: $k_{-1}[M] = 100 \ll k_2$ →
  $k_{\mathrm{obs}} \approx k_1[M] = 10^{-7}$ s⁻¹. Rate
  $r = k_1[A][M]$ is **second order** — activation requires a
  bimolecular collision.
- **High pressure**, $[M] = 1$ M: $k_{-1}[M] = 10^{6} \gg k_2$ →
  $k_{\mathrm{obs}} \approx k_1k_2/k_{-1} = 10^{-5}$ s⁻¹, independent of
  $[M]$ — **first order**, because A* is equilibrated and only its
  unimolecular decay is rate-limiting.
- **Crossover**, $[M] = 10^{-2}$ M: $k_{-1}[M] = k_2 = 10^{4}$ →
  $k_{\mathrm{obs}} = (10^{-3} \times 10^{4} \times 10^{-2})/(2\times10^{4})
  = 0.1/2\times10^{4} = 5\times10^{-6}$ s⁻¹, midway between the two
  limiting behaviors.

Real falloff curves are fitted by RRKM/master-equation theory rather
than this two-parameter form, but the Lindemann limits correctly
predict the observed pressure dependence: apparent second order at low
pressure transitioning to first order at high pressure.

### 17.5 Chain-reaction quantum yield estimate (H₂ + Cl₂)

Mechanism: initiation $\mathrm{Cl_2} + h\nu \to 2\,\mathrm{Cl^\bullet}$
(radical generation rate $R_i \approx 2I_{\mathrm{abs}}$, where
$I_{\mathrm{abs}}$ is the absorbed photon flux in mol L⁻¹ s⁻¹);
propagation $\mathrm{Cl^\bullet} + \mathrm{H_2} \to \mathrm{HCl} +
\mathrm{H^\bullet}$ and $\mathrm{H^\bullet} + \mathrm{Cl_2} \to
\mathrm{HCl} + \mathrm{Cl^\bullet}$; termination $2\,\mathrm{Cl^\bullet}
\to \mathrm{Cl_2}$ (or wall quenching).

Steady state on Cl•: radical production $R_i$ balances termination
$2k_t[\mathrm{Cl^\bullet}]^2$, giving
$[\mathrm{Cl^\bullet}] = (R_i/2k_t)^{1/2}$.

Each propagation cycle produces 2 HCl and regenerates one Cl•, so at
steady state $r_{\mathrm{HCl}} = 2k_{p1}[\mathrm{Cl^\bullet}][\mathrm{H_2}]$.

Illustrative order-of-magnitude values (gas-phase constants should be
taken from JPL/IUPAC evaluations; the point is the scaling):
$k_{p1} \approx 10^{9}$ L mol⁻¹ s⁻¹, $k_t \approx 10^{10}$ L mol⁻¹ s⁻¹,
$I_{\mathrm{abs}} = 10^{-9}$ mol photons L⁻¹ s⁻¹, $[\mathrm{H_2}] =
10^{-4}$ M.

$[\mathrm{Cl^\bullet}] = (2\times10^{-9}/2\times10^{10})^{1/2}
= (10^{-19})^{1/2} \approx 3\times10^{-10}$ M

$r_{\mathrm{HCl}} = 2 \times 10^{9} \times 10^{-4} \times
3\times10^{-10} \approx 6\times10^{-5}$ mol L⁻¹ s⁻¹

$$\Phi_{\mathrm{HCl}} = \frac{r_{\mathrm{HCl}}}{I_{\mathrm{abs}}}
\approx \frac{6\times10^{-5}}{10^{-9}} \approx 6\times10^{4}$$

Chain length ~3×10⁴–10⁵ cycles per photon — the same order as
experimental values (10⁵–10⁶ depending on pressure and wall conditions;
see D030 §3.2). Two diagnostic signatures: $r \propto I^{1/2}$ (rate
scales as square root of light intensity because $[\mathrm{Cl^\bullet}]
\propto I^{1/2}$), and strong inhibition by O₂ via
$\mathrm{H^\bullet} + \mathrm{O_2} \to \mathrm{HO_2^\bullet}$, which
removes carriers without propagating the chain.

### 17.6 Reversible-reaction relaxation (T-jump connection)

For an elementary reversible step $A \rightleftharpoons P$, setting
$r_f = r_r$ at equilibrium gives $k_f/k_r = [P]_{eq}/[A]_{eq} = K_c$.
Near equilibrium the approach is exponential with the **relaxation
rate** $k_{\mathrm{obs}} = k_f + k_r$:

$$[A](t) - [A]_{eq} = ([A]_0 - [A]_{eq})\,e^{-(k_f+k_r)t}$$

This is the basis of temperature-jump kinetics (§10): a fast T or
pressure perturbation displaces the equilibrium, and the measured
relaxation gives $k_f + k_r$ directly; combined with the independently
measured equilibrium constant $K_c = k_f/k_r$, both rate constants are
separated — a method unavailable from approach-to-equilibrium alone.

### 17.7 Initial-rates method worked example

For a reaction A + B → P, measure initial rates at t ≈ 0 while varying
one reactant at a time:

| Run | [A]₀ / M | [B]₀ / M | r₀ / M s⁻¹ |
|-----|----------|----------|------------|
| 1 | 0.10 | 0.10 | 4.0×10⁻⁴ |
| 2 | 0.20 | 0.10 | 8.0×10⁻⁴ |
| 3 | 0.10 | 0.20 | 1.6×10⁻³ |

Doubling A at fixed B doubles r₀ → first order in A. Doubling B at
fixed A quadruples r₀ → second order in B. Overall third order:

$$r = k[A][B]^2,\qquad k = \frac{4.0\times10^{-4}}{0.10 \times 0.10^2}
= 0.40\ \mathrm{L^2\,mol^{-2}\,s^{-1}}$$

Check run 3: $0.40 \times 0.10 \times 0.04 = 1.6\times10^{-3}$ ✓.
Units of $k$ follow from order: (L mol⁻¹)² s⁻¹. Initial-rate methods
avoid the complications of product inhibition and reversibility that
plague integrated-law fitting late in a reaction.

### 17.8 Michaelis–Menten worked example

For an enzyme-catalyzed reaction $v = V_{\max}[S]/(K_M + [S])$, suppose
$V_{\max} = 2.0\times10^{-6}$ M s⁻¹ and $K_M = 0.50$ mM (illustrative).

- At [S] = K_M = 0.50 mM: $v = V_{\max}/2 = 1.0\times10^{-6}$ M s⁻¹ —
  half-saturation by definition.
- At [S] = 0.10 mM: $v = 2.0\times10^{-6} \times 0.10/(0.60)
  = 3.3\times10^{-7}$ M s⁻¹ — first-order regime ($v \approx
  (V_{\max}/K_M)[S]$, slope = $k_{cat}/K_M$).
- At [S] = 5.0 mM: $v = 2.0\times10^{-6} \times 5.0/5.5
  = 1.8\times10^{-6}$ M s⁻¹ — approaching zero-order saturation.

If [E]₀ = 10 nM and $k_{cat} = 200$ s⁻¹, then $V_{\max} = k_{cat}[E]_0
= 2.0\times10^{-6}$ M s⁻¹ ✓. Catalytic proficiency
$k_{cat}/K_M = 200/(5.0\times10^{-4}) = 4\times10^{5}$ M⁻¹ s⁻¹ — well
below the diffusion limit (~10⁹–10¹⁰ M⁻¹ s⁻¹), indicating a moderately
efficient enzyme. Lineweaver–Burk (1/v vs 1/[S]) linearization gives
intercept $1/V_{\max}$ and slope $K_M/V_{\max}$, but modern practice
prefers direct nonlinear fitting because the double-reciprocal plot
distorts error weighting.

### 17.9 Consecutive-reaction kinetics (A → I → P)

Consider $\mathrm{A \xrightarrow{k_1} I \xrightarrow{k_2} P}$ with
$[A]_0 = 1.0$ M, $k_1 = 0.020$ s⁻¹, $k_2 = 0.050$ s⁻¹ (hypothetical but
internally consistent).

- $[A](t) = e^{-0.020t}$; half-life of A = $\ln2/0.020 = 34.7$ s.
- Intermediate profile:
  $$[I](t) = \frac{0.020}{0.030}\left(e^{-0.020t} - e^{-0.050t}\right)
  = 0.667\left(e^{-0.020t} - e^{-0.050t}\right)$$
  Maximum at $t_{\max} = \ln(0.050/0.020)/(0.050-0.020)
  = \ln 2.5/0.030 = 0.916/0.030 = 30.5$ s, giving
  $[I]_{\max} = 0.667(e^{-0.611} - e^{-1.527}) = 0.667(0.543 - 0.217)
  = 0.218$ M — only ~22% of the material accumulates as intermediate
  because $k_2 > k_1$: step 1 is rate-limiting and I is consumed faster
  than produced.
- Check conservation: $[A]+[I]+[P] = 0.543 + 0.218 + 0.239 = 1.00$ M ✓
  (at t = 30.5 s, $[P] = 1 - 0.543 - 0.218 = 0.239$ M).
- If $k_2$ were the *smaller* rate constant (say $k_2 = 0.005$ s⁻¹,
  $k_1 = 0.020$), step 2 would be rate-limiting and I would accumulate to
  a higher maximum — the classic diagnostic that the slow step of a
  consecutive scheme, not the first step, controls the steady flux
  (D027 §9.6 "weakest link" principle).

### 17.10 Autocatalytic (logistic) kinetics

For autocatalysis $\mathrm{A + P \xrightarrow{k} 2P}$ with initial
$[A]_0 = 1.0$ M, $[P]_0 = 0.001$ M, rate $r = k[A][P]$ and
$[A]+[P] = 1.001$ M constant (each event converts one A to one P):

$$\frac{d[P]}{dt} = k[P](1.001 - [P])$$

This integrates to the logistic solution
$[P](t) = \frac{[A]_0[P]_0 e^{k[A]_0 t}}{[A]_0 + [P]_0(e^{k[A]_0 t}-1)}
\approx \frac{[P]_0 e^{k[A]_0 t}}{1 + [P]_0(e^{k[A]_0 t}-1)}$.

With $k = 2.0$ M⁻¹ s⁻¹: the exponential growth constant is
$k[A]_0 = 2.0$ s⁻¹. At early times $[P] \approx 0.001 e^{2t}$:
- t = 1 s: [P] ≈ 0.0074 M; t = 3 s: [P] ≈ 0.040 M — the accelerating
  phase (small P gives few encounters).
- The **inflection point** occurs at $[P] = [A]_0/2 ≈ 0.50$ M, at
  $t_{1/2} = \ln([A]_0/[P]_0)/(k[A]_0) = \ln(1000)/2.0 = 3.45$ s;
  maximum rate $r_{\max} = k[A]_0^2/4 = 0.50$ M s⁻¹.
- Autocatalysis produces an **induction/lag phase** followed by a sharp
  acceleration — the kinetic signature shared by chain polymerization
  gel effects, crystallization, prion-like aggregation, and the Oregonator
  oscillator (§6.7). In closed systems autocatalysis cannot exceed
  $[P] = [A]_0 + [P]_0$; in open (flow) systems it can sustain steady
  states impossible in closed vessels.

### 17.11 Branching vs termination: an explosion-limit estimate

Toy model of radical chain branching: carrier R produced at rate $R_i$;
branching step produces 2 carriers per event with pseudo-first-order
rate constant $k_b$; termination consumes carriers with rate
$k_t[R]^2$. Carrier balance:

$$\frac{d[R]}{dt} = R_i + k_b[R][\mathrm{O_2}] - k_t[R]^2$$

Taking $k_b[\mathrm{O_2}] = \beta$ and steady state:
$$k_t[R]^2 - \beta[R] - R_i = 0
\Rightarrow [R] = \frac{\beta + \sqrt{\beta^2 + 4k_tR_i}}{2k_t}$$

- **No branching** ($\beta = 0$): $[R] = (R_i/k_t)^{1/2}$ — the §17.5
  steady radical concentration.
- **Branching dominates** ($\beta^2 \gg 4k_tR_i$): $[R] \approx
  \beta/k_t$ and product rate $r_P \propto [R]$ grows ~exponentially in
  time during the induction phase — the radical population runs away
  until a reactant is depleted (explosion) or temperature/pressure
  changes the balance.
- **Critical condition**: the boundary between controlled burning and
  explosion is set by whether termination can keep pace: roughly when
  the branching frequency $\beta$ exceeds the effective termination
  frequency $k_t[R]_{ss}$. Lower explosion limit: at low [O₂]/pressure,
  $\beta$ is small and wall + termolecular termination wins; raising
  temperature increases all rate constants but branching (with higher
  $E_a$ for the branching step) grows faster — the origin of the
  temperature dependence of explosion limits.

These simplified balances capture why explosion-limit diagrams
(pressure–composition–temperature envelopes) are measured empirically
for fuel–oxidizer systems and used directly in process-hazard analysis
(D071, D093); the full kinetic treatment requires the complete reaction
network of §6.5–6.7 and sensitivity analysis.

### 17.12 Reversible first-order relaxation

For $\mathrm{A \xrightleftharpoons[k_r]{k_f} P}$ with $k_f = 0.10$ s⁻¹,
$k_r = 0.030$ s⁻¹, $[A]_0 = 1.0$ M, $[P]_0 = 0$, total
$C = [A]+[P] = 1.0$ M:

Equilibrium: $[P]_{eq}/[A]_{eq} = k_f/k_r = K_c = 3.33$, so
$[P]_{eq} = 1.0 \times 3.33/4.33 = 0.769$ M, $[A]_{eq} = 0.231$ M.

Relaxation rate: $k_{\mathrm{obs}} = k_f + k_r = 0.13$ s⁻¹, giving
relaxation time $\tau = 1/k_{\mathrm{obs}} = 7.7$ s. The approach:

$$[P](t) = 0.769\left(1 - e^{-0.13t}\right)$$

At t = 7.7 s (one τ): [P] = 0.769(1 − e⁻¹) = 0.769 × 0.632 = 0.486 M;
at t = 2τ = 15.4 s: [P] = 0.769(1 − e⁻²) = 0.665 M; at 3τ: 0.730 M.

**Separating forward and reverse rates.** If a T-jump or relaxation
experiment gives only $k_{\mathrm{obs}} = 0.13$ s⁻¹, the individual
constants require an independent measurement of the equilibrium
constant: $k_f = K_c/(1+K_c)\cdot k_{\mathrm{obs}}$... more precisely
$k_f = K_c k_r$ and $k_f + k_r = k_{\mathrm{obs}}$ give
$k_r = k_{\mathrm{obs}}/(1+K_c) = 0.13/4.33 = 0.030$ s⁻¹ and
$k_f = K_c k_r = 0.100$ s⁻¹ ✓ — consistent by construction, but this
algebra is exactly how relaxation data + equilibrium data decompose
into microscopic rate constants.

### 17.13 Parallel-path product ratios and temperature drift

Suppose reactant A forms products P₁ (unimolecular, $k_1 = 0.010$ s⁻¹)
and P₂ (bimolecular in B, $k_2 = 0.50$ L mol⁻¹ s⁻¹) with [B] = 0.20 M.
Effective rates: $r_1 = 0.010[A]$; $r_2 = 0.50 \times 0.20 [A] =
0.10[A]$ → ratio $[P_1]/[P_2] = 0.010/0.10 = 0.10$: 91% P₂, 9% P₁.

Now vary [B]: at [B] = 0.02 M, $r_2 = 0.010[A]$, ratio = 1 → 50:50
selectivity. **Product distribution is a kinetic, not thermodynamic,
variable** — it depends on [B] and on the temperature dependence of the
two $k$'s. If P₂ has the higher $E_a$ (Arrhenius slopes differ), raising
T shifts selectivity toward P₂ even at fixed composition — the basis of
kinetic vs thermodynamic product control discussed in D027 §3.3.

### 17.14 Second-order integrated rate law: a complete worked example

For $\mathrm{2A \rightarrow P}$ with rate law $r = k[A]^2$ (rate defined
on A consumption, $r = -d[A]/dt$) and $k = 0.020$ L mol⁻¹ s⁻¹,
$[A]_0 = 0.50$ M:

Integrated form: $\frac{1}{[A]} - \frac{1}{[A]_0} = k t$, i.e.
$[A](t) = \dfrac{[A]_0}{1 + k[A]_0 t}$.

- **Half-life**: $t_{1/2} = 1/(k[A]_0) = 1/(0.020 \times 0.50) =
  100$ s. Note the contrast with first order (§17.12-style relaxation):
  here $t_{1/2}$ depends on $[A]_0$ — a second-order half-life is
  *not* a constant of the reaction, it is a constant of the
  experiment. Doubling the initial concentration halves the half-life.
- **90% conversion**: $[A] = 0.050$ M at $t = (1/k)(1/[A] - 1/[A]_0)
  = (1/0.020)(20 - 2) = 900$ s = 9 half-lives worth of *concentration*
  depletion (each successive half-life takes twice as long: 100, 200,
  400, ... s — the arithmetic series that produces 900 s total for
  1 → 0.05 M).
- **Units check**: $k[A]$ must have units s⁻¹ for $1 + k[A]_0 t$ to be
  dimensionless → $k$ carries L mol⁻¹ s⁻¹. For a general rate law
  $r = k[A]^a[B]^b$, the units of $k$ are
  $(\mathrm{mol\,L^{-1}})^{1-a-b}\,\mathrm{s^{-1}}$ — the *overall* order
  $a+b$, not the stoichiometric coefficients, sets the units. This is
  the most common bookkeeping error in kinetics problems: writing the
  rate law from the balanced equation ("second order because 2A")
  rather than from experiment. The reaction $2A \rightarrow P$ could
  equally well be first order in A if the mechanism is unimolecular
  and the second A is a spectator in the rate-determining step.

### 17.15 Determining a full rate law with fractional orders

Experimental design: measure initial rates $r_0 = -d[A]/dt$ at $t \approx
0$ (so product inhibition and reverse reaction are negligible), varying
one reactant at a time.

**Data set (hypothetical, internally consistent):**

| Run | [A] (M) | [B] (M) | $r_0$ (M s⁻¹) |
|-----|---------|---------|---------------|
| 1   | 0.10    | 0.10    | $2.00\times10^{-3}$ |
| 2   | 0.20    | 0.10    | $8.00\times10^{-3}$ |
| 3   | 0.40    | 0.10    | $3.20\times10^{-2}$ |
| 4   | 0.10    | 0.20    | $2.83\times10^{-3}$ |
| 5   | 0.10    | 0.40    | $4.00\times10^{-3}$ |

- **Order in A** (runs 1→3, [B] fixed): doubling [A] multiplies $r_0$ by
  exactly 4 → order $a = \log_2(4) = 2$.
- **Order in B** (runs 1, 4, 5): doubling [B] multiplies $r_0$ by
  $\sqrt{2} \approx 1.41$ → order $b = 0.5$.
- **Rate law**: $r = k[A]^2[B]^{1/2}$, overall order 2.5.
- **Rate constant**: from run 1, $k = 2.00\times10^{-3}/(0.10^2 \times
  0.10^{0.5}) = 2.00\times10^{-3}/(0.01 \times 0.3162) = 0.632$.
  Units: $k$ must satisfy $[k][\mathrm{M}]^{2.5} = \mathrm{M\,s^{-1}}$,
  so $k = 0.632\ \mathrm{M^{-1.5}\,s^{-1}}$ (equivalently
  $\mathrm{L^{1.5}\,mol^{-1.5}\,s^{-1}}$).
- **Prediction check**: at $[A]=0.30$, $[B]=0.25$ M,
  $r = 0.632 \times 0.09 \times 0.5 = 2.84\times10^{-2}$ M s⁻¹ — the
  same functional form reproduces all five runs to within rounding,
  which is the internal-consistency test every rate law must pass.

The fractional order 0.5 is mechanistically diagnostic: it is the
signature of a chain mechanism with termination second order in
radicals (§6.4, §17.5) or of a pre-equilibrium dissociation feeding a
rate-determining step. Rate laws are thus not just fitting devices —
their orders constrain the mechanism space before any spectroscopy is
done.

### 17.16 Enzyme kinetics: competitive vs noncompetitive inhibition

Working enzyme: $V_{\max} = 100$ µmol min⁻¹ (per mg), $K_m = 5.0$ mM,
substrate $[S] = 10$ mM, inhibitor $[I] = 10$ mM, inhibition constant
$K_i = 2.0$ mM.

**Uninhibited**: $v_0 = V_{\max}[S]/(K_m + [S]) = 100 \times
10/(5+10) = 66.7$ µmol min⁻¹.

**Competitive inhibition** (I and S bind the same site):
$v = V_{\max}[S]/\big(K_m(1 + [I]/K_i) + [S]\big)$. Apparent
$K_m^{\mathrm{app}} = 5.0 \times (1 + 10/2.0) = 30$ mM.
$v = 100 \times 10/(30+10) = 25.0$ µmol min⁻¹ — a 62% drop at this
[S]. But at high [S], S outcompetes I: as $[S] \rightarrow \infty$,
$v \rightarrow V_{\max}$ again. On a Lineweaver–Burk plot the lines for
different [I] intersect on the $1/v$ axis — $V_{\max}$ unchanged,
$slope$ increased by $(1+[I]/K_i)$.

**Noncompetitive inhibition** (I binds a site distinct from the active
site, equally well to E and ES):
$v = V_{\max}[S]/\big((K_m + [S])(1 + [I]/K_i)\big) = 66.7/6 = 11.1$
µmol min⁻¹ — an 83% drop, and *no* substrate concentration rescues the
rate because both numerator pathways are scaled by the same factor.
$V_{\max}^{\mathrm{app}} = V_{\max}/(1+[I]/K_i) = 16.7$ µmol min⁻¹.

**Uncompetitive inhibition** (I binds only ES): $K_m$ and $V_{\max}$
both divided by $(1+[I]/K_i)$; parallel lines on the LB plot — included
here for completeness since it is the diagnostic that distinguishes the
three mechanisms experimentally. Real inhibitors often show mixed
behavior; the classification is a kinetic fingerprint of where the
inhibitor binds relative to the catalytic cycle (D081).

### 17.17 Kinetic isotope effects: a ZPE worked estimate

Primary KIE: C–H bond cleavage in the rate-determining step. Approximate
the activation free-energy difference by the zero-point-energy change
of the broken bond (§4 of D026 / D054):

- Reactant C–H stretch ≈ 3000 cm⁻¹; the corresponding C–D stretch
  scales by $1/\sqrt{2}$ ≈ 2121 cm⁻¹ (frequency ∝ $1/\sqrt{\mu}$, and
  $\mu_{CH} \approx 1$ vs $\mu_{CD} \approx 2$ amu for the stretching
  mode). At the transition state the bond is largely broken, so the TS
  retains little of this ZPE.
- $\Delta \Delta G^{\ddagger} \approx \tfrac{1}{2}hc(\tilde\nu_{CH} -
  \tilde\nu_{CD}) = \tfrac{1}{2}(11.96\ \mathrm{J\,cm\,mol^{-1}})(3000 -
  2121) \approx 5.3$ kJ mol⁻¹.
- $\mathrm{KIE} = k_H/k_D = \exp(\Delta\Delta G^{\ddagger}/RT) =
  \exp(5300/(8.314 \times 298)) = \exp(2.14) \approx 8.5$.

This overestimates slightly — real primary KIEs at 298 K are typically
2–7 because the TS retains some C–H/C–D ZPE — but it is the correct
order of magnitude and the correct mechanism: KIEs are direct,
quantitative evidence for bond cleavage in the RDS. Secondary KIEs
(α-deuterium, remote) are much smaller (1.05–1.4) and arise from
hybridization changes ($sp^3 \rightarrow sp^2$ raises out-of-plane
bending frequencies). Temperature dependence: $\ln \mathrm{KIE} =
\Delta E_a/RT$ decreases with T; at 350 K the same 5.3 kJ mol⁻¹ gives
$\exp(5300/2910) = 6.2$ — KIEs shrink toward unity as temperature
rises, which is why KIE measurements are run cold where practical.

### 17.18 The diffusion-controlled ceiling

Fastest possible bimolecular rate: when every encounter reacts, the rate
is set by how fast the two species diffuse together (Smoluchowski):

$$k_{\mathrm{diff}} = 4\pi N_A (D_A + D_B)(r_A + r_B)$$

For small molecules in water at 298 K, $D \approx 1\times10^{-9}$
m² s⁻¹ each and encounter distance $r_A + r_B \approx 4\times10^{-10}$
m:

$$k_{\mathrm{diff}} = 4\pi(6.022\times10^{23})(2\times10^{-9})(4\times
10^{-10}) = 6.1\times10^{6}\ \mathrm{m^3\,mol^{-1}\,s^{-1}}
= 6.1\times10^{9}\ \mathrm{L\,mol^{-1}\,s^{-1}}$$

Observed diffusion-limited rates (proton transfer to water, some radical
recombination in solution) reach $10^9$–$10^{10}$ M⁻¹ s⁻¹ — the ceiling.
The Collins–Kimball correction combines the two resistances in series:

$$\frac{1}{k_{\mathrm{obs}}} = \frac{1}{k_{\mathrm{diff}}} +
\frac{1}{k_{\mathrm{act}}}$$

so $k_{\mathrm{obs}} \le \min(k_{\mathrm{diff}}, k_{\mathrm{act}})$, and
for slow reactions $k_{\mathrm{obs}} \approx k_{\mathrm{act}}$ —
chemistry, not transport, controls. The practical consequence: any
measured rate constant above ~$10^{10}$ M⁻¹ s⁻¹ signals either a
measurement artifact or a mechanism faster than 3D diffusion (e.g.,
Förster energy transfer or electron tunneling, which do not require
molecular contact). This is why fluorescence-quenching rate constants
can exceed the diffusion limit — a classic exam-level diagnostic that
the quenching is not collisional.

### 17.19 Induction periods and the validity window of QSSA

The steady-state approximation (§6.2) fails at short times: for
$\mathrm{A \xrightarrow{k} I \xrightarrow{k} P}$ with $k = 0.10$ s⁻¹,
$[A]_0 = 1.0$ M, $[I]_0 = [P]_0 = 0$, the exact solution is
$[I](t) = kt\,e^{-kt}$ (degenerate equal-$k$ case) while QSSA predicts
$[I] \approx [A] = e^{-kt}$. At $t = 1$ s: exact $[I] = 0.10 e^{-0.1}
= 0.090$ M vs QSSA 0.905 M — a factor-of-10 error. The QSSA becomes
valid only after the transient dies out, roughly for $t \gg
1/(k_1 + k_2) = 5$ s, and only if $k_2 \gg k_1$ (intermediate consumed
fast). **Induction time** is the mirror-image concept: in chain
reactions and autocatalysis (§17.10) the product curve has a lag
before accelerating — mathematically the time for the intermediate/
radical pool to build from its seed concentration to its steady-state
value. For radical chains the induction time scales as
$\tau_{\mathrm{ind}} \sim 1/(k_t[R]_i)$ where $[R]_i$ is the initial
radical concentration — extremely sensitive to initiator purity,
which is why "inhibited" monomers stored for years can polymerize
explosively on first use: trace inhibitor is consumed during storage,
leaving the accumulated monomer primed for rapid initiation (D029 §11,
D093).

### 17.20 Temperature-dependent selectivity between parallel paths

Two parallel first-order channels consume A: A → P₁ with $k_1(298) =
1.0\times10^{-3}$ s⁻¹ and $E_{a,1} = 80$ kJ mol⁻¹; A → P₂ with
$k_2(298) = 5.0\times10^{-3}$ s⁻¹ and $E_{a,2} = 50$ kJ mol⁻¹.

At 298 K the product ratio is fixed by the rate constants:
$[P_1]/[P_2] = k_1/k_2 = 0.20$ → 16.7% P₁, 83.3% P₂.

Extrapolate each $k$ to 350 K via
$k(T_2) = k(T_1)\exp\!\left[-\frac{E_a}{R}\left(\frac{1}{T_2} -
\frac{1}{T_1}\right)\right]$ with $1/350 - 1/298 = -4.987\times10^{-4}$
K⁻¹:

- $k_1(350) = 10^{-3}\exp[+80000/8.314 \times 4.987\times10^{-4}]
  = 10^{-3}\exp(4.80) = 0.121$ s⁻¹.
- $k_2(350) = 5\times10^{-3}\exp[+50000/8.314 \times 4.987\times10^{-4}]
  = 5\times10^{-3}\exp(3.00) = 0.101$ s⁻¹.

New ratio: $[P_1]/[P_2] = 0.121/0.101 = 1.20$ → 54.6% P₁, 45.4% P₂.

The selectivity **flips** between 298 and 350 K even though neither
pathway changes mechanism: the channel with the larger $E_a$ is more
temperature-sensitive (its Arrhenius slope is steeper), so heating
redistributes flux toward it. This is the quantitative basis of kinetic
vs thermodynamic control (D027 §3.3): the product ratio tracks
$k_1/k_2(T) = (A_1/A_2)\exp[-(E_{a,1}-E_{a,2})/RT]$, and when the two
$E_a$'s differ, there exists a crossover temperature where the major
product changes identity — a design variable exploited in pyrolysis,
cracking, and enzyme-catalyzed reactions run at different temperatures.

### 17.21 Product inhibition in reversible Michaelis–Menten kinetics

For $\mathrm{E + S \rightleftharpoons ES \rightleftharpoons E + P}$ with
product binding ($K_i = 5$ mM) and $V_{\max} = 80$ µmol min⁻¹,
$K_m = 4$ mM, $[S] = 8$ mM, $[P] = 6$ mM (hypothetical values,
internally consistent):

The Haldane-modified rate law for product inhibition:
$v = V_{\max}[S]/\big(K_m(1 + [P]/K_i) + [S]\big)$.

- Apparent $K_m^{\mathrm{app}} = 4(1 + 6/5) = 8.8$ mM.
- $v = 80 \times 8/(8.8 + 8) = 37.9$ µmol min⁻¹.
- Compare uninhibited-at-this-[S] rate $v_0 = 80 \times 8/12 = 53.3$
  µmol min⁻¹ → product accumulation alone cuts the rate ~29% — the
  kinetic reason batch enzyme processes slow down as product builds,
  and why industrial processes use continuous removal of product
  (membrane reactors, in-situ precipitation).
- The full reversible-MM treatment also requires the Haldane relation
  $K_m = (k_{-1}+k_{cat})/k_1$, $V_{\max} = k_{cat}[E]_t$ and the
  equilibrium constraint $K_{eq} = k_{cat}K_m/(k_{-1}K_i)$-type
  bookkeeping (see D081 for the complete derivation); the simple
  inhibition form above captures the dominant qualitative effect.

### 17.22 Half-life bookkeeping across reaction orders

A diagnostic that distinguishes orders experimentally without fitting
full curves: measure $t_{1/2}$ at two different initial concentrations.

- First order: $t_{1/2} = \ln 2/k$ — **independent** of $[A]_0$.
- Second order ($r = k[A]^2$): $t_{1/2} = 1/(k[A]_0)$ — halves when
  $[A]_0$ doubles (§17.14).
- Zero order: $t_{1/2} = [A]_0/(2k)$ — proportional to $[A]_0$.
- Fractional $n$: $t_{1/2} = (2^{n-1}-1)/\big((n-1)k[A]_0^{n-1}\big)$
  for $n \neq 1$.

Example: a decomposition with $t_{1/2} = 200$ s at $[A]_0 = 0.40$ M and
$t_{1/2} = 400$ s at $[A]_0 = 0.20$ M. The doubling of $t_{1/2}$ upon
halving $[A]_0$ indicates second order: $k = 1/(t_{1/2}[A]_0) =
1/(200 \times 0.40) = 1/80 = 0.0125$ L mol⁻¹ s⁻¹. At $[A]_0 = 1.0$ M the
predicted $t_{1/2} = 1/(0.0125 \times 1.0) = 80$ s — a falsifiable
prediction that distinguishes second order from any other model.

## 18. Glossary (selected)

- **Activation energy** $E_a$: minimum energy for reaction along the
  coordinate; Arrhenius parameter, J mol⁻¹.
- **Pre-exponential factor** $A$: frequency factor in Arrhenius equation.
- **Rate constant** $k$: proportionality constant in rate law; units depend
  on order.
- **Order**: exponent of concentration dependence; partial (per reactant)
  vs overall.
- **Molecularity**: number of molecules in an elementary step.
- **Transition state / activated complex**: saddle-point configuration;
  highest point on the minimum-energy path.
- **Rate-determining step**: slowest step controlling overall rate.
- **Steady-state approximation**: $d[\text{intermediate}]/dt \approx 0$.
- **Half-life** $t_{1/2}$: time for concentration to halve.
- **Elementary step**: single molecular event as written.
- **Chain reaction**: self-propagating sequence via reactive intermediates.
- **KIE**: kinetic isotope effect, $k_{\text{light}}/k_{\text{heavy}}$.
- **Diffusion-controlled limit**: maximum bimolecular rate ~10¹⁰ M⁻¹ s⁻¹.
- **Consecutive reaction**: A → I → P scheme; intermediate peaks then decays.
- **Parallel reaction**: competing pathways from a common reactant;
  product ratio set by relative rate constants.
- **Autocatalysis**: product catalyzes its own formation; logistic kinetics,
  induction period, sigmoidal conversion curve.
- **Chain branching**: propagation step generating >1 carrier; leads to
  radical explosion when branching exceeds termination.
- **Explosion limits**: pressure/temperature/composition boundaries between
  controlled reaction and runaway (thermal or chain explosion).
- **Oscillating reaction**: sustained periodic concentration changes in a
  far-from-equilibrium open system (BZ, Briggs–Rauscher).
- **Relaxation oscillator**: slow buildup + fast switch dynamics; the
  Oregonator/FitzHugh–Nagumo caricature of excitable media.
- **Semenov criterion**: heat-generation vs heat-loss balance determining
  thermal explosion onset.
- **Excitable medium**: system with stable rest state that fires a
  propagating pulse after supra-threshold perturbation (BZ disks, nerve
  analogs).

## 19. Major equations summary

1. Rate law: $r = k\prod_i [A_i]^{x_i}$
2. First-order integrated: $\ln[A] = \ln[A]_0 - kt$; $t_{1/2} = \ln2/k$
3. Second-order (equal): $1/[A] = 1/[A]_0 + kt$
4. Arrhenius: $k = A e^{-E_a/RT}$; $\ln k = \ln A - E_a/(RT)$
5. Two-temperature: $\ln(k_2/k_1) = -(E_a/R)(1/T_2 - 1/T_1)$
6. Collision theory: $k = P\sigma\sqrt{8k_BT/\pi\mu}\,e^{-E_a/RT}$
7. Eyring: $k = \kappa(k_BT/h)e^{\Delta S^\ddagger/R}e^{-\Delta H^\ddagger/RT}$
8. $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$;
   $k = (k_BT/h)e^{-\Delta G^\ddagger/RT}$
9. Equilibrium link: $k_f/k_r = K_c$ (elementary step)
10. Lindemann: $k_{\mathrm{obs}} = k_1k_2[A]/(k_{-1}[A]+k_2)$
11. Stern–Volmer: $I_0/I = 1 + k_q\tau_0[Q]$
12. KIE max: $k_H/k_D \le \exp[(ZPE_{C-H}-ZPE_{TS})/RT]$ (Swain–Schaad)
13. Diffusion limit estimate: $k_d \approx 8RT/(3\eta) \times 10^{-3}$
    in appropriate units (~7×10⁹ M⁻¹ s⁻¹ for small molecules in water at
    25 °C, order-of-magnitude).
14. Consecutive A→I→P: $[I](t) = [A]_0\frac{k_1}{k_2-k_1}
    (e^{-k_1t}-e^{-k_2t})$; $t_{\max} = \ln(k_2/k_1)/(k_2-k_1)$.
15. Parallel products: $[P_1]/[P_2] = k_1/k_2$ (constant for equal-order
    first-order paths).
16. Autocatalysis A+P→2P: $d[P]/dt = k[A]_0[P](1-[P]/([A]_0+[P]_0))$;
    logistic growth, inflection at half conversion.
17. Branching steady state: $k_t[R]^2 - \beta[R] - R_i = 0$ with
    $\beta = k_b[\mathrm{O_2}]$; runaway when $\beta > k_t[R]_{ss}$.
18. Reversible first-order relaxation: $k_{\mathrm{obs}} = k_f + k_r$;
    $x(t) = x_{eq}(1-e^{-(k_f+k_r)t})$.
19. Excitable/oscillatory criterion: autocatalysis + delayed negative
    feedback + far-from-equilibrium conditions (open system or slow
    exhaustion); Hopf bifurcation at instability onset.

## 20. Bibliography (canonical sources)

- Laidler, K. J. *Chemical Kinetics* (3rd ed., Harper & Row, 1987).
- Espenson, J. H. *Chemical Kinetics and Reaction Mechanisms* (2nd ed.,
  McGraw-Hill, 1995).
- Steinfeld, Francisco, Hase. *Chemical Kinetics and Dynamics* (2nd ed.,
  Prentice Hall, 1999).
- Eyring, H.; Lin, S. H.; Lin, S. M. *Basic Chemical Kinetics* (Wiley, 1980).
- Atkins, P.; de Paula, J. *Physical Chemistry* (chapters on reaction
  kinetics; standard reference).
- Laidler, K. J.; Meiser, J. H. *Physical Chemistry* (reaction dynamics
  chapters).
- Zewail, A. H. *Femtochemistry* (Nobel lecture / reviews, 2000).
- Truhlar, D. G.; Garrett, B. C.; Klippenstein, S. J. *Current Status of
  Transition-State Theory*, J. Phys. Chem. 100 (1996) 12771–12800.
- Fernández-Ramos, A.; et al. *Variational Transition State Theory with
  Multidimensional Tunneling*, Chem. Rev. 106 (2006) 4518–4584.

(Full citation verification deferred to archive agent AC; page-level details
marked where memory is uncertain.)
