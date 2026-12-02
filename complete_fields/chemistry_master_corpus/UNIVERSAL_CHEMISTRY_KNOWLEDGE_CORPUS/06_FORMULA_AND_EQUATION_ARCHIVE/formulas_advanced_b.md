---
title: "Formula Archive — Transport, Reaction Engineering, Bioreaction Kinetics, Unit Operations, Thermodynamic Cycles, Statistical Methods, and Safety/QRA"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_advanced_b.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Transport, Reaction Engineering, Bioreaction Kinetics, Unit Operations, Thermodynamic Cycles, Statistical Methods, and Safety/QRA
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_advanced_b.md
- Agent: X2 (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000140 – FORM-000189
- Cross-references: D004, D031, D056, D060, D085, D086
- Coverage note: continues FORM-000001–FORM-000139. This file covers stochastic and
  multicomponent transport, bioreaction and reactor engineering, separation unit
  operations, ideal thermodynamic cycles, heat-exchanger methods, enzyme/kinetic
  models, reliability/safety (LOPA/SIL/Weibull), and statistical design-of-experiments
  formulas. FORM-000190+ is reserved for consequence/QRA modeling, sustainability
  (LCA/TEA), and energy-system/electrical grid records.

Tags: **[exact]** / **[approximate]** / **[empirical]** as in prior files.
Constants: $R = 8.314462618$ J mol⁻¹ K⁻¹, $k_B = 1.380649\times10^{-23}$ J K⁻¹,
$F = 96485.33212$ C mol⁻¹ (all exact, SI 2019).

---

## FORM-000140 — Allen–Cahn equation (non-conserved order parameter)
- **Expression:** $\dfrac{\partial \phi}{\partial t} = -L\,\dfrac{\delta F}{\delta \phi} = L\!\left(\varepsilon^2\nabla^2\phi - f'(\phi)\right)$ **[approximate — time-dependent Ginzburg–Landau dynamics for non-conserved order parameter; exact within gradient-flow assumption]**
- **Symbols/units:** $\phi$ order parameter (dimensionless, e.g., phase field, orientation); $F = \int[f(\phi) + \frac{\varepsilon^2}{2}|\nabla\phi|^2]dV$ free energy; $f(\phi) = \frac{1}{4}(\phi^2-1)^2$ typical double-well; $L$ kinetic coefficient (mobility); $\varepsilon$ interface-width parameter.
- **Assumptions:** order parameter relaxes locally without conservation law; no-flux or Dirichlet boundaries; isotropic mobility.
- **Derivation sketch:** gradient flow $\partial_t\phi = -L\,\delta F/\delta\phi$; variational derivative of $F$ yields the screened Allen–Cahn form.
- **Domain of validity:** grain growth, solidification with dilute impurity, phase-field crystal growth, orientation fields; contrast Cahn–Hilliard (conserved, diffusive).
- **Limiting cases:** flat interface → tanh profile of width $\sim\varepsilon$; curvature-driven motion $v \propto \kappa$ (mean curvature); $\varepsilon \to 0$ → sharp-interface limit.
- **Common errors:** confusing with Cahn–Hilliard (mass conservation vs non-conservation); wrong sign of $L$ gives anti-diffusion; using it for composition fields that must conserve mass.
- **Worked example:** grain boundary motion: curvature $\kappa$ drives interface velocity $v = L\sigma\kappa$ (Turnbull coefficient); typical $v \sim$ nm/s–µm/s scale in simulations.
- **Related:** FORM-000139, FORM-000138; phase-field methods in D085.
- **References:** Allen & Cahn, Acta Metall. 27, 1085 (1979); Wang, *Phase Field Methods*.

## FORM-000141 — Stefan–Maxwell equations (multicomponent diffusion)
- **Expression:** $-\nabla x_i = \sum_{j\neq i}\dfrac{x_i x_j}{\mathcal{D}_{ij}}\!\left(\mathbf{v}_i - \mathbf{v}_j\right) + \dfrac{x_i}{P}\!\left(\nabla P - \rho\mathbf{g}\right) + \dfrac{x_i}{RT}\!\left(\nabla_{T,P}\mu_i^{res} + \sum_j x_j\nabla_{T,P}\mu_j^{res}\right)$ **[approximate — exact within the Stefan–Maxwell assumptions of pairwise friction; reduces to Fick/Maxwell–Stefan diffusion in limits]**
- **Symbols/units:** $x_i$ mole fraction; $\mathcal{D}_{ij}$ binary Maxwell–Stefan diffusivity (m² s⁻¹); $\mathbf{v}_i$ species velocity (m s⁻¹); $P$ pressure (Pa); $\mu_i^{res}$ residual chemical potential; $\rho\mathbf{g}$ body force.
- **Assumptions:** dilute-to-moderate multicomponent gas (or liquid with activity corrections); momentum transfer dominated by pairwise drag $\propto x_ix_j(\mathbf{v}_i-\mathbf{v}_j)/\mathcal{D}_{ij}$; no thermal diffusion unless Soret term added.
- **Derivation sketch:** generalized Fick's law for $N$ species: driving force (mole-fraction gradient) balanced by pairwise friction; summing over $j$ with constraint $\sum x_i\mathbf{v}_i = \mathbf{v}_{mix}$ closes the system.
- **Domain of validity:** multicomponent gas diffusion (combustion, separations, fuel cells), liquid mixtures via modified diffusivities; basis of dusty-gas model (FORM-000142) and membrane reactor design.
- **Limiting cases:** binary at constant $P$, ideal → reduces to $-\nabla x_1 = \dfrac{x_1x_2}{\mathcal{D}_{12}}(\mathbf{v}_1-\mathbf{v}_2)$; equimolar counter-diffusion → Fick's law with $\mathcal{D}_{12}$.
- **Common errors:** confusing $\mathcal{D}_{ij}$ (Maxwell–Stefan) with Fick diffusivity $D_{im}$ (they differ by thermodynamic factor $\Gamma$); sign errors in velocity differences; forgetting pressure-gradient term in membrane flows.
- **Worked example:** O₂–N₂–CO₂ ternary mixture in a fuel-cell cathode channel: solve 2 independent Stefan–Maxwell equations (third dependent) with $\mathcal{D}_{ij} \sim 2$–$3\times10^{-5}$ m² s⁻¹ at 350 K.
- **Related:** FORM-000068–FORM-000069 (Fick), FORM-000142, FORM-000071; Taylor & Krishna, *Multicomponent Mass Transfer*.
- **References:** Taylor & Krishna (1993); Krishna & Wesselingh, AIChE J. 43, 444 (1997).

## FORM-000142 — Dusty-gas model (porous media)
- **Expression:** $-\dfrac{1}{P}\nabla p_i = \dfrac{x_i\mathbf{v}_i - x_i\mathbf{v}}{\mathcal{D}_{i,mix}} + \sum_{j\neq i}\dfrac{x_i\mathbf{v}_i - x_j\mathbf{v}_j}{\mathcal{D}_{ij}} + \dfrac{x_i\mathbf{v}_i}{\mathcal{D}_{iK}}$ **[approximate — adds Knudsen diffusion $\mathcal{D}_{iK}$ and Darcy viscous flow to Stefan–Maxwell; valid for porous catalysts, membranes, packed beds]**
- **Symbols/units:** $\mathcal{D}_{iK} = \dfrac{d_p}{3}\sqrt{\dfrac{8RT}{\pi M_i}}\dfrac{\varepsilon}{\tau}$ Knudsen diffusivity (m² s⁻¹); $d_p$ pore diameter (m); $\varepsilon$ porosity; $\tau$ tortuosity; $\mathbf{v}$ molar-average velocity; $\mathcal{D}_{i,mix}$ mixture diffusivity.
- **Assumptions:** porous medium modeled as "dust" particles stationary in the gas; pore-size distribution narrow enough for single $d_p$; combined molecular+Knudsen via $1/\mathcal{D}_{i,eff} = 1/\mathcal{D}_{i,mix} + 1/\mathcal{D}_{iK}$ (Bosanquet form).
- **Derivation sketch:** extend Stefan–Maxwell with (i) momentum loss to stationary dust → viscous (Darcy) term and (ii) molecule–wall collisions → Knudsen diffusion; dusty-gas reduces to Stefan–Maxwell when $d_p \to \infty$.
- **Domain of validity:** diffusion in catalyst pellets, membrane pores, soil gas transport, hydrogen permeation through metal foils (with Sieverts' law boundary).
- **Limiting cases:** $d_p \gg \lambda$ → molecular diffusion dominates; $d_p \ll \lambda$ → Knudsen $\propto \sqrt{T/M}$ dominates (Graham-like scaling); high $P$ → viscous flow $\propto d_p^2P/\mu$.
- **Common errors:** using pore diameter vs particle diameter inconsistently; forgetting porosity–tortuosity factors; applying to continuum (nonporous) media.
- **Worked example:** H₂ through 10 nm pores at 300 K: $\mathcal{D}_{H_2,K} \approx (10^{-8}/3)\sqrt{8\times8.314\times300/(\pi\times0.002)} \approx 3.3\times10^{-6}\times\varepsilon/\tau$ m² s⁻¹ — Knudsen-dominated at low pressure.
- **Related:** FORM-000141, FORM-000010 (mean free path), FORM-000006; membrane transport in D085.
- **References:** Scott & Dullien, AIChE J. 17, 1377 (1971); Krishna, Chem. Soc. Rev. 41, 3099 (2012).

## FORM-000143 — Onsager reciprocal relations
- **Expression:** $J_i = \sum_j L_{ij}X_j$ with $L_{ij} = L_{ji}$ (reciprocity); entropy production $\sigma = \sum_i J_iX_i = \sum_{ij}L_{ij}X_iX_j \ge 0$ requires $L$ positive semidefinite **[exact within linear irreversible thermodynamics (near equilibrium, local equilibrium); fails far from equilibrium]**
- **Symbols/units:** $J_i$ thermodynamic fluxes (heat flux, diffusion flux, current); $X_j$ conjugate forces (e.g., $-\nabla(1/T)$, $\nabla(\mu/T)$, $\nabla(\phi/T)$, reaction affinity $A/T$); $L_{ij}$ phenomenological coefficients.
- **Assumptions:** linear response regime: fluxes proportional to forces; microscopic reversibility (detailed balance) of underlying dynamics; local equilibrium.
- **Derivation sketch:** Onsager (1931) from microscopic reversibility + fluctuation theory; Casimir extension for variables with different time-reversal parity ($L_{ij} = -L_{ji}$ for odd variables).
- **Domain of validity:** coupled transport — thermoelectricity (Seebeck/Peltier), Soret/Dufour, electro-osmosis/streaming potential, electrokinetic coupling in membranes; NOT valid for far-from-equilibrium pattern formation (Prigogine regime).
- **Limiting cases:** uncoupled → diagonal $L$; strong coupling → Onsager efficiency bound $ZT \le$ limits for thermoelectrics.
- **Common errors:** applying reciprocity to nonlinear regimes; confusing flux-force pairs (e.g., heat flux conjugate to $\nabla(1/T)$ not $\nabla T$); violating positive semidefiniteness of $L$.
- **Worked example:** thermocouple Seebeck coefficient $S = L_{12}/(TL_{11})$; Peltier $\Pi = L_{12}/L_{22}$; Kelvin relation $\Pi = ST$ is a direct consequence of $L_{12}=L_{21}$.
- **Related:** FORM-000134, FORM-000144; nonequilibrium thermodynamics in D056.
- **References:** Onsager, Phys. Rev. 37, 405 (1931); de Groot & Mazur; Callen, *Thermodynamics and an Introduction to Thermostatistics* ch. 21.

## FORM-000144 — Green–Kubo and Einstein relations
- **Expression:** Green–Kubo: $L_{ij} = \dfrac{1}{k_BT}\displaystyle\int_0^\infty \left\langle \delta J_i(t)\,\delta J_j(0)\right\rangle_{eq}\,dt$ (transport coefficients from equilibrium fluctuations); Einstein: $D = \lim_{t\to\infty}\dfrac{\langle [x(t)-x(0)]^2\rangle}{2dt}$ (1D), $\sigma = q^2 D/(k_BT)$ (Nernst–Einstein) **[exact within linear response; practical convergence limited by correlation time]**
- **Symbols/units:** $L_{ij}$ transport coefficients; $J_i$ microscopic fluxes (heat current, stress, particle current); $D$ diffusion coefficient (m² s⁻¹); $\sigma$ electrical conductivity (S m⁻¹); $q$ charge.
- **Assumptions:** equilibrium fluctuations sample the same dynamics as nonequilibrium transport; correlation functions decay; thermodynamic limit for self-averaging.
- **Derivation sketch:** linear response relates flux to force; fluctuation–dissipation theorem equates response to equilibrium correlation integral; Einstein relation is the $D$–mobility analog $D = \mu k_BT$.
- **Domain of validity:** computing transport properties from MD (viscosity, thermal conductivity, diffusion, ionic conductivity); validation of simulation force fields; mode-coupling theory benchmarks.
- **Limiting cases:** dilute gas → Boltzmann/enrichment results; long-time tail in 2D fluids; glassy systems → correlations don't decay (breakdown).
- **Common errors:** insufficient correlation time (underestimates $L$); finite-size effects in periodic MD; confusing self-diffusion with collective/transport diffusion.
- **Worked example:** SPC/E water: Green–Kubo integral of stress autocorrelation gives $\eta \approx 0.7$ mPa·s at 298 K (close to experiment 0.85; illustrates ~10 % force-field error); $D$ from MSD ≈ $2.3\times10^{-9}$ m² s⁻¹.
- **Related:** FORM-000070 (Stokes–Einstein/Einstein–Smoluchowski), FORM-000143; MD transport in D085.
- **References:** Hansen & McDonald, *Theory of Simple Liquids*; Kubo, Rep. Prog. Phys. 29, 255 (1966).

## FORM-000145 — Fokker–Planck and Kramers–Moyal equations
- **Expression:** Fokker–Planck: $\dfrac{\partial P(x,t)}{\partial t} = -\dfrac{\partial}{\partial x}\!\left[A(x,t)P\right] + \dfrac{1}{2}\dfrac{\partial^2}{\partial x^2}\!\left[B(x,t)P\right]$; Kramers–Moyal: $\dfrac{\partial P}{\partial t} = \displaystyle\sum_{n=1}^{\infty}\dfrac{(-1)^n}{n!}\dfrac{\partial^n}{\partial x^n}\!\left[M^{(n)}(x)P\right]$ with jump moments $M^{(n)} = \lim_{\Delta t\to0}\langle(\Delta x)^n\rangle/\Delta t$ **[exact for continuous Markov processes (FP = KM truncated at n=2); KM general covers jump processes]**
- **Symbols/units:** $P(x,t)$ probability density; $A(x,t)$ drift (deterministic force / mobility × force); $B(x,t) = 2D(x)$ diffusion (Itô) or $D$ (Stratonovich — convention matters); $M^{(n)}$ jump moments (units $x^n$/time).
- **Assumptions:** Markovian dynamics (memoryless); $\Delta x$ moments finite; FP valid when jumps are infinitesimal (Lévy–Khintchine conditions — Pauli master equation is the discrete analog).
- **Derivation sketch:** Chapman–Kolmogorov equation expanded in moments of transition probability; Pawula theorem: if any $M^{(n)}$ with $n>2$ is nonzero, generally all are — justifying truncation only at n=2 for diffusion processes.
- **Domain of validity:** Brownian motion, protein folding landscapes, chemical reaction coordinates, option pricing (Black–Scholes is FP), active matter; quantum generalization = Caldeira–Leggett.
- **Limiting cases:** $B=0$ → Liouville/continuity equation (deterministic); constant $A,B$ → Ornstein–Uhlenbeck if $A=-\gamma x$; equilibrium → Boltzmann stationary solution $P_{eq} \propto e^{-U/k_BT}$.
- **Common errors:** Itô vs Stratonovich drift ambiguity (physical systems usually Stratonovich); ignoring multiplicative noise ($B$ depends on $x$); applying FP to non-Markovian (fractional) dynamics.
- **Worked example:** Smoluchowski equation for Brownian particle in potential $U(x)$: $\partial_t P = D\,\partial_x[P' + (U'/k_BT)P]$; relaxation time in harmonic well $\tau = \gamma/k$.
- **Related:** FORM-000070, FORM-000103 (Kramers turnover — FP in phase space), FORM-000144; Gardiner, *Handbook of Stochastic Methods*.
- **References:** Gardiner (2009); Risken, *The Fokker–Planck Equation*; van Kampen, *Stochastic Processes in Physics and Chemistry*.

## FORM-000146 — Gillespie stochastic simulation algorithm (SSA)
- **Expression:** (a) draw $r_1,r_2 \sim U(0,1)$; (b) $\tau = \dfrac{1}{a_0}\ln\dfrac{1}{r_1}$, $a_0 = \sum_j a_j$ total propensity; (c) choose reaction $j$ with probability $a_j/a_0$ via cumulative sum and $r_2$; (d) update state $\mathbf{X} \leftarrow \mathbf{X} + \boldsymbol{\nu}_j$ **[exact for well-mixed Markov jump processes — generates exact trajectories of the chemical master equation]**
- **Symbols/units:** $a_j$ propensity of reaction $j$ (s⁻¹), e.g., mass-action $a_j = c_j\prod_i X_i^{s_{ij}}$ with stochastic rate constant $c_j = k_j/V^{m-1}$ (units depend on molecularity $m$); $\mathbf{X}$ molecular population vector; $\boldsymbol{\nu}_j$ stoichiometric change; $\tau$ time to next reaction.
- **Assumptions:** well-mixed reactor; reactions as Markovian jumps; propensities depend only on current state (mass action or Michaelis–Menten propensities for enzymes).
- **Derivation sketch:** exact solution of CME: waiting time to next event is exponential with rate $a_0$; reaction choice proportional to $a_j$ — direct sampling of the master equation without time discretization.
- **Domain of validity:** gene regulatory networks, intracellular biochemistry, small-volume reactors, noise-driven phenomena; becomes inefficient when molecule numbers are large ($a_0$ huge → many tiny steps).
- **Limiting cases:** large populations → approaches deterministic rate equations (law of large numbers); $X_i$ continuous limit → chemical Langevin equation.
- **Common errors:** propensity units wrong for bimolecular reactions ($c = k/V$); forgetting volume conversion between stochastic ($k_{mol}$) and deterministic ($k$) rate constants; applying SSA to spatially extended systems (need spatial SSA / RDME).
- **Worked example:** $\emptyset \to X$ ($c_1 = 10$ s⁻¹), $X \to \emptyset$ ($c_2 = 0.1$ s⁻¹), start $X=0$: next reaction is birth with $	au = \ln(1/r_1)/10$; steady-state mean $\langle X\rangle = 100$ with Poisson fluctuations $\sigma = 10$.
- **Related:** FORM-000147 (tau-leaping — approximate speedup), FORM-000145; Gillespie, J. Phys. Chem. 81, 2340 (1977).
- **References:** Gillespie, J. Chem. Phys. 115, 1716 (2001) (review); Anderson, J. Phys. Chem. B 112, 9989 (2008).

## FORM-000147 — Tau-leaping (approximate SSA)
- **Expression:** over leap $\tau$: $\Delta X_i = \displaystyle\sum_j \nu_{ij}\,P(a_j\tau)$ with $P$ Poisson (or binomial for bounded reactions); leap size chosen by constraint $\tau \le \min\left\{\epsilon\,a_0/\max|\nu a'|,\ \min_i X_i/|\text{consumption rate}|ight\}$ **[approximate — explicit approximation to SSA; exact only in $\tau\to0$ limit; negative populations possible if constraints violated]**
- **Symbols/units:** $a_j$ propensities evaluated at start of leap (frozen during $\tau$); $\epsilon$ accuracy parameter (typically 0.01–0.1, relative change tolerance); Poisson random variables approximate multinomial event counts.
- **Assumptions:** propensities ~constant over leap; leap small enough that state doesn't change much; leap size bounded by both accuracy and non-negativity constraints.
- **Derivation sketch:** CME transition probabilities over finite $\tau$ approximated by independent Poisson counts with rates $a_j\tau$; rigorous bound from Cao et al. on propensity variation.
- **Domain of validity:** large molecule-number systems where SSA is too slow (metabolic networks, epidemic models); adaptive tau-leaping (SATL) adjusts $\tau$ per state.
- **Limiting cases:** $\tau \to dt_{SSA}$ → exact SSA; $\tau$ too large → inaccurate propensities, possible negative populations, lost rare events.
- **Common errors:** fixed $\tau$ without state-dependent bounds; using normal approximation to Poisson at small counts; ignoring stiffness (explicit leaps unstable for fast reversible reactions — need implicit methods).
- **Worked example:** glycolysis model with ~10⁴ molecules: tau-leap with $\epsilon = 0.05$ runs ~50–500× faster than SSA with <1 % error in means (typical reported speedups).
- **Related:** FORM-000146, FORM-000145; Cao, Gillespie & Petzold, J. Chem. Phys. 122, 014116 (2005).
- **References:** Gillespie, J. Chem. Phys. 125, 024109 (2006); Cao et al. (2006); Sandelin et al., Bioinformatics 23, 446 (2007).

## FORM-000148 — Monod growth kinetics
- **Expression:** $\mu = \dfrac{\mu_{max}S}{K_S + S}$ **[approximate — Michaelis–Menten form for microbial growth on single limiting substrate; exact within Monod's assumptions]**
- **Symbols/units:** $\mu$ specific growth rate (h⁻¹); $\mu_{max}$ maximum specific growth rate (h⁻¹); $S$ limiting-substrate concentration (mol L⁻¹ or g L⁻¹); $K_S$ half-saturation constant (same units as $S$).
- **Assumptions:** single limiting substrate; steady-state growth; $\mu$ depends only on $S$; no maintenance term (extensions: $\mu = \mu_{max}S/(K_S+S) - m_s$).
- **Derivation sketch:** empirical saturation analogous to enzyme kinetics; can be derived from chemostat balance or assumed Monod mechanism; Lineweaver–Burk linearization $1/\mu = (K_S/\mu_{max})(1/S) + 1/\mu_{max}$.
- **Domain of validity:** aerobic/anaerobic bacterial growth, yeast, fungi on defined media; bioreactor design, wastewater treatment (ASM models), fermentation optimization.
- **Limiting cases:** $S \gg K_S$ → $\mu \to \mu_{max}$; $S \ll K_S$ → first-order $\mu \approx (\mu_{max}/K_S)S$; $K_S$ operationally where $\mu = \mu_{max}/2$.
- **Common errors:** confusing $K_S$ with $K_M$ of uptake enzyme (related but distinct); using in batch with product inhibition unaccounted; units mixing (g/L vs mol/L).
- **Worked example:** E. coli on glucose: $\mu_{max} \approx 0.9$ h⁻¹ (doubling ~46 min), $K_S \approx 0.1$ g L⁻¹ → at $S = 0.5$ g L⁻¹: $\mu = 0.9\times0.5/0.6 = 0.75$ h⁻¹.
- **Related:** FORM-000080 (Michaelis–Menten analogy), FORM-000149 (chemostat), FORM-000172 (inhibition).
- **References:** Monod, *Recherches sur la croissance des cultures bactériennes* (1942); Bailey & Ollis, *Biochemical Engineering Fundamentals*.

## FORM-000149 — Chemostat mass balances
- **Expression:** biomass: $\dfrac{dX}{dt} = (\mu - D)X - D X_d$ (with death optional); substrate: $\dfrac{dS}{dt} = D(S_{in} - S) - \dfrac{\mu X}{Y_{X/S}}$; steady state: $D = \mu(S^*)$ and $X^* = Y_{X/S}(S_{in} - S^*)$ **[approximate — ideal chemostat assumes perfect mixing, no wall growth, constant $Y_{X/S}$, sterile feed]**
- **Symbols/units:** $X$ biomass concentration (g L⁻¹); $S$ substrate; $D = F/V$ dilution rate (h⁻¹); $S_{in}$ feed substrate; $Y_{X/S}$ yield coefficient (g biomass g⁻¹ substrate); $D_c = \mu_{max}S_{in}/(K_S+S_{in})$ critical dilution rate for washout.
- **Assumptions:** continuous stirred tank at steady state; cells grow only on limiting substrate; product formation often $q_p = \alpha\mu + \beta$ (Luedeking–Piret, FORM-000150); no maintenance in basic form.
- **Derivation sketch:** CSTR balances with growth term $\mu X$ and outflow $DX$; setting derivatives to zero gives the two algebraic equations; washout occurs when $D > D_c$.
- **Domain of validity:** continuous fermentation (yeast, bacteria, mammalian cells with modifications), activated-sludge wastewater, chemostat experiments for kinetics; perfusion bioreactors.
- **Limiting cases:** $D \to 0$ batch-like; $D \to D_c^-$ → $X \to$ low, $S \to S_{in}$; above $D_c$ washout ($X=0$); productivity $DX$ max at intermediate $D$.
- **Common errors:** using batch Monod without dilution term; ignoring maintenance $m_s$ (significant at low $S$); assuming $Y$ constant across $D$ (often declines at high growth rates).
- **Worked example:** $\mu_{max}=1.0$ h⁻¹, $K_S=0.05$ g/L, $S_{in}=10$ g/L, $Y=0.5$: $D_c = 1.0\times10/10.05 = 0.995$ h⁻¹; at $D=0.5$: $S^* = K_SD/(\mu_{max}-D) = 0.05\times0.5/0.5=0.05$ g/L; $X^* = 0.5\times(10-0.05)=4.97$ g/L; productivity $DX=2.49$ g L⁻¹ h⁻¹.
- **Related:** FORM-000148, FORM-000150, FORM-000151; Bailey & Ollis ch. 9.
- **References:** Herbert et al., *A Theoretical Study on Contiguous Cultures of Micro-organisms* (1956); Monod chemostat theory.

## FORM-000150 — Luedeking–Piret equation (growth-associated product formation)
- **Expression:** $\dfrac{dP}{dt} = \alpha\,\dfrac{dX}{dt} + \beta X$; integrated: $P - P_0 = \alpha(X - X_0) + \beta\int_0^t X\,dt$ **[approximate — product formation has growth-associated ($\alpha$, non-growth-associated $\beta$) contributions; exact for the assumed linear model]**
- **Symbols/units:** $P$ product concentration (g L⁻¹); $X$ biomass; $\alpha$ growth-associated product yield coefficient (g product g⁻¹ biomass formed, dimensionless); $\beta$ non-growth-associated specific production rate (g product g⁻¹ biomass h⁻¹); integral term is biomass–time (g L⁻¹ h).
- **Assumptions:** product formation rate is linear in both growth rate and biomass concentration; constants $\alpha,\beta$ independent of growth phase and conditions (often only approximately true).
- **Derivation sketch:** empirical decomposition of specific production rate $q_p = \alpha\mu + \beta$; integrate over batch/chemostat history.
- **Domain of validity:** primary metabolites (ethanol, organic acids), some secondary metabolites; widely used for fermentation mass balances and chemostat product prediction.
- **Limiting cases:** $\beta = 0$ → product strictly proportional to biomass formed (growth-associated, e.g., biomass itself); $\alpha = 0$ → product formation continues without growth (stationary-phase antibiotics partially).
- **Common errors:** fitting $\alpha$ with wrong units (per biomass vs per substrate); assuming $\alpha,\beta$ constant when product inhibition changes them; confusing with Leudeking–Piret vs mixed-growth models.
- **Worked example:** penicillin-type secondary metabolite: $\alpha \approx 0$, $\beta > 0$ → production mainly non-growth-associated → favors fed-batch/chemostat strategies decoupling growth from production.
- **Related:** FORM-000149, FORM-000148; Bailey & Ollis ch. 9–10.
- **References:** Luedeking & Piret, J. Biochem. Eng. 1, 431 (1959); Shuler & Kargi, *Bioprocess Engineering*.

## FORM-000151 — Generalized effectiveness factor for catalyst pellets
- **Expression:** Thiele modulus $\phi = L\sqrt{\dfrac{k}{D_{eff}}}$ (first-order, characteristic length $L$); slab: $\eta = \dfrac{\tanh\phi}{\phi}$; sphere: $\eta = \dfrac{3}{\phi}\!\left(\dfrac{1}{\tanh\phi} - \dfrac{1}{\phi}\right)$; cylinder analogous with Bessel functions; generalized $\eta = \dfrac{\text{actual rate}}{\text{rate at surface conditions}}$ for arbitrary kinetics via numerical solution **[exact for first-order kinetics in stated geometries; approximate/general for other kinetics — use generalized Thiele modulus $\phi_g = L\sqrt{r_{obs,s}/(D_{eff}C_s)}$]**
- **Symbols/units:** $\eta$ effectiveness factor (dimensionless, 0–1); $L$ characteristic length ($V_p/S_p$: slab half-thickness, cylinder radius/2, sphere radius/3); $k$ rate constant (s⁻¹); $D_{eff}$ effective diffusivity in pores (m² s⁻¹, includes $\varepsilon/\tau$); $\phi$ Thiele modulus (dimensionless).
- **Assumptions:** isothermal pellet, no external mass/heat transfer limitation (combine with Biot number), first-order or generalized kinetics, constant $D_{eff}$.
- **Derivation sketch:** solve $D_{eff}\nabla^2 C = r(C)$ inside pellet with surface concentration $C_s$; $\eta = \int r\,dV/(r_s V_p)$.
- **Domain of validity:** heterogeneous catalysis design, immobilized enzymes; dictates whether rate controlled by kinetics ($\eta\to1$), pore diffusion ($\eta\to 1/\phi$), or film transfer.
- **Limiting cases:** $\phi \ll 1$ → $\eta \approx 1$ (kinetic control); $\phi \gg 1$ → $\eta \approx 1/\phi$ (diffusion control, only outer shell active); sphere vs slab differ mainly in $\phi$ definition via $L$.
- **Common errors:** using wrong $L$ for geometry (sphere $L = R/3$, not $R$); ignoring $D_{eff}$ vs molecular $D$; applying first-order formula to nth-order without generalized modulus.
- **Worked example:** sphere $R = 1$ mm, $k = 1$ s⁻¹, $D_{eff} = 1\times10^{-6}$ m² s⁻¹: $L = R/3$, $\phi = (3.3\times10^{-4})\sqrt{1/10^{-6}} = 0.33$ → $\eta \approx 0.97$ kinetic control; at $k=100$ s⁻¹: $\phi = 3.3$ → $\eta \approx 0.28$ strong diffusion limitation.
- **Related:** FORM-000152 (Weisz–Prater — practical diagnostic), FORM-000153 (Biot), FORM-000068.
- **References:** Thiele, Ind. Eng. Chem. 31, 916 (1939); Fogler, *Elements of Chemical Reaction Engineering* ch. 12.

## FORM-000152 — Weisz–Prater criterion
- **Expression:** $\Phi = \eta\,\phi^2 = \dfrac{r_{obs}\,L^2}{D_{eff}\,C_s}$ (observable Thiele modulus squared) — diffusion limitations negligible if $\Phi \ll 1$ (threshold ~0.3–1 for first-order, geometry/order dependent) **[exact diagnostic criterion; $r_{obs}$ measured rate avoids needing $k$]**
- **Symbols/units:** $r_{obs}$ observed rate per pellet volume (mol m⁻³ s⁻¹); $L$ characteristic length; $D_{eff}$ effective diffusivity; $C_s$ surface concentration; $\Phi$ dimensionless.
- **Assumptions:** measured rate and surface conditions known; $D_{eff}$ estimated; criterion conservative — $\Phi < 0.3$ (n=1) guarantees $\eta > 0.95$.
- **Derivation sketch:** $\Phi = \eta\phi^2$ combines observable rate with Thiele modulus; since $\eta\phi^2 = r_{obs}L^2/(D_{eff}C_s)$ needs no kinetic model, it diagnoses diffusion control from experiment alone.
- **Domain of validity:** catalyst screening, lab reactor data interpretation; determines whether measured "rate" is intrinsic or diffusion-masked.
- **Limiting cases:** $\Phi \to 0$ kinetic regime; $\Phi \gg 1$ strong pore-diffusion control ($\eta \approx 1/\phi$, so $\Phi \approx \phi$ large); intermediate → must compute $\eta$.
- **Common errors:** using bulk instead of surface concentration; wrong $L$; applying threshold without checking reaction order; ignoring external film (check Biot first).
- **Worked example:** measured $r_{obs} = 0.5$ mol m⁻³ s⁻¹, $L = 3\times10^{-4}$ m, $D_{eff}=10^{-6}$, $C_s = 10$ mol m⁻³: $\Phi = 0.5\times9\times10^{-8}/(10^{-6}\times10) = 4.5\times10^{-3} \ll 1$ → no pore-diffusion limitation.
- **Related:** FORM-000151, FORM-000153; Fogler ch. 12.
- **References:** Weisz & Prater, Adv. Catal. 6, 143 (1954); Fogler.

## FORM-000153 — Biot and Hatta numbers (mass transfer with reaction)
- **Expression:** Biot for mass: $Bi_m = \dfrac{k_c\,L}{D_{eff}}$ (external film vs internal diffusion); $Bi_m \gg 1$ → internal diffusion important, $Bi_m \ll 1$ → film controls; Hatta: $Ha = \sqrt{\dfrac{2Dk_2C_{A,b}}{k_L^2C_{A,b}}}$ simplified $Ha = \sqrt{\dfrac{Dk_2}{k_L^2}}$ for pseudo-first-order — $Ha > 3$ fast reaction (film), $Ha < 0.3$ slow (bulk), intermediate → penetration theory regime **[approximate — dimensionless criteria for reactor regime diagnosis]**
- **Symbols/units:** $k_c$ external mass-transfer coefficient (m s⁻¹); $k_L$ liquid-side coefficient (m s⁻¹); $D$ diffusivity; $k_2$ second-order rate constant; $C_{A,b}$ bulk concentration; $L$ particle/tank dimension.
- **Assumptions:** well-defined film or penetration-theory mass transfer; reaction in liquid bulk or film; dilute systems.
- **Derivation sketch:** ratio of characteristic transport rates (external convection vs internal diffusion for Biot; reaction rate vs diffusion-across-film rate for Hatta); Hatta derived by comparing reaction-diffusion length $\sqrt{D/k}$ to film thickness $D/k_L$.
- **Domain of validity:** gas–liquid reactors (absorption with reaction, hydrogenation), slurry reactors, trickle beds; combined with effectiveness factor for complete regime map.
- **Limiting cases:** $Ha \to \infty$ instantaneous reaction at interface; $Ha \to 0$ reaction too slow to affect mass transfer; $Bi_m \to \infty$ surface concentration = bulk.
- **Common errors:** mixing $k_L$ and $k_c$ conventions (gas-side vs liquid-side); using Hatta for solid-catalyzed reactions (need Weisz–Prater instead); wrong characteristic length.
- **Worked example:** CO₂ absorption with fast reaction in NaOH: $Ha \approx 10$–$30$ → reaction confined to film, enhancement factor $E = Ha/\tanh Ha \approx Ha$ → absorption rate ~$10$–$30$× physical absorption.
- **Related:** FORM-000154 (penetration theory), FORM-000151, FORM-000152; Fogler ch. 12, Treybal.
- **References:** Hatta, Technol. Japan 8, 1 (1958); Astarita, Mason & Gunn, *Mass Transfer with Chemical Reaction*.

## FORM-000154 — Penetration and surface-renewal theory
- **Expression:** Higbie penetration: $k_L = 2\sqrt{\dfrac{D}{\pi t_e}}$ for exposure time $t_e$; surface renewal (Danckwerts): $k_L = \sqrt{D s}$ with $s$ surface renewal rate (s⁻¹); penetration depth $\delta = \sqrt{\pi D t_e}$ **[approximate — models unsteady diffusion into periodically renewed surface elements; exact within assumptions]**
- **Symbols/units:** $k_L$ liquid-film mass-transfer coefficient (m s⁻¹); $D$ molecular diffusivity (m² s⁻¹); $t_e$ exposure time (s); $s$ fractional surface renewal rate (s⁻¹); $\delta$ penetration depth (m).
- **Assumptions:** surface elements age independently with exponential renewal distribution (Danckwerts); or fixed exposure time (Higbie); semi-infinite liquid depth during exposure; no reaction in film (or use Hatta enhancement).
- **Derivation sketch:** unsteady Fickian diffusion into a slab initially at $C_b$ with surface at $C_i$: flux $j(t) = (C_i-C_b)\sqrt{D/(\pi t)}$; average over exposure distribution gives $k_L$.
- **Domain of validity:** gas absorption, stripping, liquid–liquid extraction, wetted-wall columns; explains why $k_L \propto D^{1/2}$ (vs film theory $\propto D$) — key experimental discriminator.
- **Limiting cases:** $s \to 0$ stagnant film → film theory; short exposure → high $k_L$; $D \to 0$ → no transfer.
- **Common errors:** using film-theory $k_L = D/\delta$ for agitated systems (underpredicts D-dependence); confusing $t_e$ with total contact time; ignoring reaction enhancement (multiply by $E$ from Hatta).
- **Worked example:** CO₂ in water $D = 2\times10^{-9}$ m² s⁻¹, $s = 0.05$ s⁻¹: $k_L = \sqrt{2\times10^{-9}\times0.05} = 1.0\times10^{-5}$ m s⁻¹ — typical packed-column value.
- **Related:** FORM-000153, FORM-000171 (kLa), FORM-000069; Treybal, *Mass-Transfer Operations*.
- **References:** Higbie, Trans. AIChE 25, 183 (1935); Danckwerts, Trans. Inst. Chem. Eng. 32, 210 (1954).

## FORM-000155 — McCabe–Thiele graphical method
- **Expression:** operating line: $y_{n+1} = \dfrac{R}{R+1}x_n + \dfrac{x_D}{R+1}$ (rectifying) and $y_{m+1} = \dfrac{L'}{V'}x_m - \dfrac{B}{V'}x_B$ (stripping); stages counted by stepping between equilibrium curve $y^*(x)$ and operating lines; minimum reflux when operating line touches/pinches equilibrium curve; $N_{min}$ from Fenske at total reflux **[graphical-exact for binary/idealized multicomponent with constant molal overflow; approximate for real systems]**
- **Symbols/units:** $x,y$ mole fractions of more volatile component (LK) in liquid/vapor; $R = L/D$ reflux ratio; $x_D, x_B$ distillate/bottoms compositions; $L',V'$ stripping-section flows; stages dimensionless (theoretical plates).
- **Assumptions:** constant molal overflow (CMO) — latent heats equal; equilibrium curve known (from VLE data or relative volatility $\alpha$); total condenser; no feed thermal condition complications beyond q-line.
- **Derivation sketch:** stage-by-stage material balance around top/bottom of column gives the two straight operating lines intersecting on the q-line; equilibrium relation $y = y^*(x)$ closes the step-off.
- **Domain of validity:** binary distillation design, shortcut column sizing; multicomponent via key-component approximation or simulation refinement.
- **Limiting cases:** total reflux ($R\to\infty$) → operating line = diagonal, minimum stages; minimum reflux → pinch point, infinite stages; feed quality $q$ shifts q-line slope $q/(q-1)$.
- **Common errors:** using mass fractions instead of mole fractions; forgetting reboiler/condenser count conventions (partial vs total reboiler); neglecting feed thermal quality.
- **Worked example:** benzene–toluene, $\alpha \approx 2.4$, $x_D=0.95$, $x_B=0.05$, $R=2$: McCabe–Thiele gives ~$N \approx 11$ theoretical stages + reboiler (order-of-magnitude from standard textbook example).
- **Related:** FORM-000156 (FUG shortcut), FORM-000157 (Kremser), FORM-000158; separation in D056.
- **References:** McCabe, Smith & Harriott, *Unit Operations of Chemical Engineering*; Geankoplis.

## FORM-000156 — Fenske–Underwood–Gilliland (FUG) shortcut
- **Expression:** Fenske: $N_{min} = \dfrac{\ln\!\left[\left(\dfrac{x_{LK}}{x_{HK}}\right)_D\left(\dfrac{x_{HK}}{x_{LK}}\right)_B\right]}{\ln\alpha_{avg}}$; Underwood: solve $\sum_i \dfrac{\alpha_i x_{i,F}}{\alpha_i - \theta} = 1 - q$ for $\theta$, then $R_{min} = \sum_i \dfrac{\alpha_i x_{i,D}}{\alpha_i - \theta} - 1$; Gilliland: $\dfrac{N - N_{min}}{N + 1} = \dfrac{1}{1 + \exp\!\left[\dfrac{1+54.4X}{11+117.2X}\!\left(\dfrac{R - R_{min}}{R + 1}\right)\right]}$ with $X = (R - R_{min})/(R+1)$ **[empirical — Fenske/Underwood are exact under assumptions; Gilliland correlation is fitted, ~±7 %]**
- **Symbols/units:** $\alpha_i$ relative volatility of component $i$ vs HK reference; $x_{i,F},x_{i,D},x_{i,B}$ feed/distillate/bottoms mole fractions; $q$ feed thermal quality; $\theta$ Underwood root; $R, R_{min}$ reflux ratios; $N, N_{min}$ stages.
- **Assumptions:** constant relative volatilities; sharp splits for LK/HK; CMO; Gilliland fitted to graphical solutions.
- **Derivation sketch:** Fenske from total-reflux stage balances; Underwood from pinch-point analysis; Gilliland correlates the McCabe–Thiele result.
- **Domain of validity:** preliminary multicomponent column design (petroleum fractionation, air separation); refine with simulation.
- **Limiting cases:** $R \to R_{min}$ → $N \to \infty$; $R \to \infty$ → $N \to N_{min}$; nonideal $\alpha$ varying with composition breaks accuracy.
- **Common errors:** wrong $\alpha$ reference component in Underwood sum; forgetting $q$ definition ($q=1$ saturated liquid, $q=0$ saturated vapor); using Gilliland outside fitted range.
- **Worked example:** debutanizer with 5 components: Fenske gives $N_{min} \approx 12$; Underwood $R_{min} \approx 1.8$; at $R = 3$: Gilliland $N \approx 20$–$25$ stages (order-of-magnitude typical).
- **Related:** FORM-000155, FORM-000157, FORM-000158; Ludwig, *Applied Process Design*.
- **References:** Fenske (1932); Underwood, Chem. Eng. Prog. 44, 603 (1948); Gilliland & Erwin, Ind. Eng. Chem. 32, 1220 (1940); Sinnott & Towler.

## FORM-000157 — Kremser equation (absorber/stripper)
- **Expression:** absorber (fraction absorbed): $\dfrac{y_{N+1}-y_1}{y_{N+1}-y_1^*} = \dfrac{A^{N+1}-A}{A^{N+1}-1}$ with absorption factor $A = L/(mV)$; equivalently fraction not absorbed $= \dfrac{A-1}{A^{N+1}-1}$ for $A\neq1$ (and $N/(N+1)$ for $A=1$); stripper analogous with stripping factor $S = mV/L$ **[approximate — assumes constant flows, linear equilibrium $y^* = mx$, constant $A$ or $S$ over stages]**
- **Symbols/units:** $y$ vapor mole fraction solute; $x$ liquid; $N$ theoretical stages; $L,V$ molar flows; $m$ Henry/equilibrium slope ($y = mx$); $A$ absorption factor (dimensionless); fraction absorbed dimensionless.
- **Assumptions:** dilute solute, constant $L,V$ (no solvent evaporation), linear equilibrium, isothermal; stage-wise equilibrium.
- **Derivation sketch:** stage-by-stage balance gives geometric series in $A$; summing yields Kremser closed form.
- **Domain of validity:** gas absorption (NH₃, SO₂, H₂S), stripping (VOC removal), NH₃ recovery; quick column screening before simulation.
- **Limiting cases:** $A \gg 1$ → nearly complete absorption in few stages; $A \ll 1$ → poor absorption regardless of $N$; $A=1$ → $N/(N+1)$ absorbed (slow approach).
- **Common errors:** using $A$ vs $S$ incorrectly for stripper; non-constant $m$ (chemical absorption, high loading) invalidates; confusing $N$ with actual trays (need efficiency).
- **Worked example:** NH₃ absorption, $A = 1.2$, $N = 5$: fraction absorbed $= (1.2^6 - 1.2)/(1.2^6 - 1) = (2.986-1.2)/(2.986-1) = 1.786/1.986 = 0.899$ → ~90 % absorbed.
- **Related:** FORM-000127 (Henry constant → $m$), FORM-000155–FORM-000156; Treybal, *Mass-Transfer Operations*.
- **References:** Kremser (1930); Treybal; McCabe–Smith–Harriott.

## FORM-000158 — HTU/NTU method
- **Expression:** $N_{OG} = \displaystyle\int_{y_1}^{y_2}\dfrac{dy}{y - y^*}$; height: $Z = H_{OG}\,N_{OG}$ with $H_{OG} = H_G + \lambda H_L$ ($\lambda = mV/L$ stripping factor inverse) **[approximate — exact for linear equilibrium and constant HTU; HTU correlations empirical]**
- **Symbols/units:** $N_{OG}$ number of overall gas-phase transfer units (dimensionless); $H_{OG}, H_G, H_L$ heights (m); $y,y^*$ gas mole fraction and equilibrium value; $Z$ packed height.
- **Assumptions:** dilute, linear equilibrium, constant molar flows, HTU constant over column; plug flow of both phases with axial dispersion neglected.
- **Derivation sketch:** differential balance $d(Gy) = k_y a (y^*-y)dZ$ rearranged to $dZ = G\,dy/[k_y a(y-y^*)]$ → $Z = H_{OG}N_{OG}$.
- **Domain of validity:** absorber/stripper/extractor packed-column design, air stripping, humidification; alternative to Kremser stage method for packed beds.
- **Limiting cases:** $y^* \to 0$ (irreversible) → $N_{OG} = \ln(y_2/y_1)$; $m \to 0$ → $H_{OG} \to H_G$; near-pinch ($y \to y^*$) → $N_{OG} \to \infty$.
- **Common errors:** mixing $H_{OG}$ with $H_{OL}$ (overall liquid basis); forgetting $\lambda$ factor in $H_{OG} = H_G + \lambda H_L$ vs $H_{OL} = H_L + H_G/\lambda$; using NTU for tray columns (need stages).
- **Worked example:** SO₂ scrubber: $N_{OG} \approx 8$, $H_{OG} = 0.6$ m → $Z = 4.8$ m packed height (order-of-magnitude typical).
- **Related:** FORM-000157, FORM-000154, FORM-000155; Treybal; Ludwig.
- **References:** Treybal, *Mass-Transfer Operations* ch. 6; McCabe–Smith–Harriott.

## FORM-000159 — Souders–Brown flooding correlation
- **Expression:** $\sqrt{\dfrac{\rho_G}{\rho_L - \rho_G}}\,u_G = C\left(\dfrac{\sigma}{\mu_L}\right)^{0.2}\!\left(\dfrac{\rho_L}{\rho_G}\right)^{-0.5}\!\left(\dfrac{L}{G}\right)^{0.5}\!\left(\dfrac{a}{\varepsilon}\right)^{-1}$ (capacity factor $C_{SB} = u_G\sqrt{\rho_G/(\rho_L-\rho_G)}$ correlated with flow parameter $FP = (L/G)\sqrt{\rho_G/\rho_L}$) **[empirical — generalized pressure-drop correlation for packed-column flooding; C_SB chart values ~0.2–0.4 ft/s typical]**
- **Symbols/units:** $u_G$ superficial gas velocity (m s⁻¹); $\rho_G,\rho_L$ densities (kg m⁻³); $\sigma$ surface tension (N m⁻¹); $\mu_L$ viscosity (Pa s); $L/G$ mass flow ratio; $a$ packing surface area (m² m⁻³); $\varepsilon$ void fraction; $C_{SB}$ capacity factor (m s⁻¹).
- **Assumptions:** random packing; flooding defined as excessive pressure drop/liquid holdup; capacity factor constant at flood for given packing and system.
- **Derivation sketch:** dimensional analysis + experimental data collapse onto capacity-factor vs flow-parameter chart; generalized form by Kister & Gill.
- **Domain of validity:** packed distillation/absorption column sizing, pressure-drop checks, revamp flooding diagnosis; not for trays (use Souders–Brown tray form) or structured packing without corrections.
- **Limiting cases:** high $L/G$ → lower allowable $u_G$; low surface tension → higher capacity; near-critical densities → $\rho_L - \rho_G \to 0$ singular.
- **Common errors:** using ft/s units with SI constants; ignoring liquid density in capacity factor; applying at weeping/loading conditions, not just flood.
- **Worked example:** air–water at 1 atm, $L/G = 1$, $25$ mm Pall rings: $C_{SB} \approx 0.09$–$0.12$ m s⁻¹ (approximate chart value) → flooding $u_G \approx C_{SB}\sqrt{(\rho_L-\rho_G)/\rho_G} \approx 0.1\times\sqrt{1000/1.2} \approx 2.9$ m s⁻¹ (order-of-magnitude; real systems flood lower due to maldistribution).
- **Related:** FORM-000158, FORM-000155; Kister, *Distillation Design*.
- **References:** Souders & Brown, Ind. Eng. Chem. 24, 519 (1932); Kister & Gill, Chem. Eng. Prog. Symp. Ser. 49 (1959); Kister *Distillation Design* (1992).

## FORM-000160 — Fan affinity laws
- **Expression:** $\dfrac{Q_2}{Q_1} = \dfrac{N_2}{N_1}$, $\dfrac{H_2}{H_1} = \left(\dfrac{N_2}{N_1}\right)^2$, $\dfrac{P_2}{P_1} = \left(\dfrac{N_2}{N_1}\right)^3$ **[exact for geometrically similar fans at homologous points (same specific speed); approximately valid over ~±20 % speed changes]**
- **Symbols/units:** $Q$ volumetric flow (m³ s⁻¹); $H$ head or pressure rise (Pa or m); $P$ power (W); $N$ rotational speed (rpm or s⁻¹).
- **Assumptions:** geometrically similar impeller, turbulent regime, negligible Mach effects, homologous operating point (same point on curve).
- **Derivation sketch:** dimensionless groups $Q/(ND^3)$, $H/(N^2D^2)$, $P/(\rho N^3D^5)$ constant at homologous points; for fixed $D$ and fluid gives the three laws.
- **Domain of validity:** fan/pump speed changes, impeller trim, scale-up checks; NOT valid across regimes (stall, choke, laminar) or for compressible flow near Mach 1.
- **Limiting cases:** constant speed + changed system resistance → moves along curve, not affinity; affinity only for speed changes.
- **Common errors:** applying to system curve intersection without solving new duty point; forgetting density correction for gas at different pressure; using for positive-displacement machines (different laws).
- **Worked example:** fan at 1450 rpm delivers 10 m³/s at 500 Pa, 5 kW; at 1740 rpm (+20 %): $Q = 12$ m³/s, $H = 720$ Pa, $P = 8.64$ kW — must recheck against system curve.
- **Related:** FORM-000161 (efficiency definitions), FORM-000160; pump affinity in hydraulic texts.
- **References:** Dickson, *Fan Handbook*; Çengel & Cimbeblak, *Fluid Mechanics*.

## FORM-000161 — Polytropic and isentropic efficiency
- **Expression:** isentropic efficiency $\eta_s = \dfrac{w_s}{w_{actual}} = \dfrac{h_2^s - h_1}{h_2 - h_1}$ (compressor); turbine $\eta_s = \dfrac{h_1 - h_2}{h_1 - h_2^s}$; polytropic efficiency $\eta_p = \dfrac{\text{isentropic work for }dP}{\text{actual work for }dP}$ differential form $\eta_p = \dfrac{(\gamma-1)/\gamma}{(n-1)/n}$ related via $\dfrac{n}{n-1} = \eta_p\dfrac{\gamma}{\gamma-1}$ **[approximate — $\eta_p$ constant along machine, $\eta_s$ varies with pressure ratio]**
- **Symbols/units:** $h$ specific enthalpy (J kg⁻¹); $w$ specific work (J kg⁻¹); $\gamma = c_p/c_v$; $n$ polytropic exponent; subscripts $s$ = isentropic.
- **Assumptions:** steady flow, adiabatic machine, calorically perfect gas for closed-form $n$–$\gamma$–$\eta_p$ relation; real gas needs departure-function integration.
- **Derivation sketch:** polytropic efficiency defined differentially (small stage); integrating along machine gives isentropic efficiency varying with pressure ratio; for perfect gas yields analytic relation.
- **Domain of validity:** compressor/turbine performance maps, off-design calculations, gas turbine cycle analysis; steam turbines use isentropic or polytropic (Mollier) methods.
- **Limiting cases:** $\eta_p = 1$ → isentropic; $n = \gamma$ → isothermal (impossible adiabatic); $n = 1$ → isothermal limit.
- **Common errors:** using $\eta_s$ formula for turbine vs compressor interchangeably; applying perfect-gas $n$ relation to real gases near critical; confusing polytropic efficiency with mechanical efficiency.
- **Worked example:** compressor $\pi = 10$, $\eta_p = 0.85$, air $\gamma = 1.4$: $(n-1)/n = (\gamma-1)/(\gamma\eta_p) = 0.4/1.19 = 0.336$ → $n = 1.507$; $T_{2s}/T_1 = \pi^{(n-1)/n} = 10^{0.336} = 2.17$ → $T_2 = 1 + (2.17-1)/0.85 = 2.376$ (times $T_1$).
- **Related:** FORM-000160, FORM-000161; compressor maps in D056/D085.
- **References:** Çengel & Boles, *Thermodynamics: An Engineering Approach*; ASME PTC 10 performance test codes.

## FORM-000162 — Carnot cycle efficiency
- **Expression:** $\eta_{Carnot} = 1 - \dfrac{T_C}{T_H}$ **[exact upper bound for heat engines between two reservoirs; unattainable in practice due to finite-rate heat transfer]**
- **Symbols/units:** $T_H, T_C$ absolute temperatures of hot/cold reservoirs (K); $\eta$ dimensionless (also = $W/Q_H = 1 + Q_C/Q_H$ with signed heats).
- **Assumptions:** reversible operation: isothermal heat addition/rejection at $T_H, T_C$, isentropic compression/expansion; all processes quasi-static.
- **Derivation sketch:** Clausius equality $\oint dQ/T = 0$ for reversible cycle → $Q_H/T_H = -Q_C/T_C$ → efficiency bound; equals entropy balance of reservoirs.
- **Domain of validity:** benchmark for all heat engines, refrigerators ($COP_{Carnot} = T_C/(T_H-T_C)$), heat pumps; real cycles compared via second-law efficiency.
- **Limiting cases:** $T_C \to 0$ → $\eta \to 1$ (unreachable — third law); $T_C \to T_H$ → $\eta \to 0$; actual engines reach 40–60 % of Carnot.
- **Common errors:** using Celsius temperatures; expecting real engines to approach Carnot (irreversibilities: friction, finite $\Delta T$, mixing); confusing with Stirling/Ericsson (also Carnot only if regenerative/reversible).
- **Worked example:** steam plant $T_H = 600$ K (superheated steam), $T_C = 300$ K (condenser): $\eta_{Carnot} = 0.50$; real Rankine cycle achieves $\eta \approx 0.35$–$0.40$ → second-law efficiency ~75 %.
- **Related:** FORM-000163–FORM-000166 (real cycles), FORM-000167–FORM-000169; Cengel & Boles ch. 12.
- **References:** Carnot (1824); standard thermodynamics texts.

## FORM-000163 — Otto cycle efficiency
- **Expression:** $\eta_{Otto} = 1 - \dfrac{1}{r^{\gamma-1}}$ with compression ratio $r = V_1/V_2$ **[exact for cold air-standard Otto cycle (isentropic compression/expansion, constant-volume heat addition/rejection); real engines deviate]**
- **Symbols/units:** $r$ compression ratio (dimensionless); $\gamma = c_p/c_v$ of working fluid (≈1.4 air, higher for fuel-rich); $\eta$ thermal efficiency.
- **Assumptions:** air-standard: working fluid is air with constant $c_p,c_v$; heat addition at constant volume; no heat/pressure losses; fuel treated as energy input only.
- **Derivation sketch:** $\eta = 1 - Q_C/Q_H$; isentropic relations give $T_3/T_2 = 1 + q_{in}/(c_vT_2)$ and heat rejection $Q_C = c_v(T_4-T_1)$; with $T_4/T_1 = r^{\gamma-1}$ → formula.
- **Domain of validity:** spark-ignition engine analysis, compression-ratio effects, knocking limits; real SI engines achieve ~25–35 % brake efficiency vs Otto ideal ~50–60 %.
- **Limiting cases:** $r \to 1$ → $\eta \to 0$; $r$ high → $\eta$ rises but end-gas temperature rises (knock, NOx); over-expansion (Atkinson) decouples.
- **Common errors:** using $\gamma$ of exhaust gases instead of air; forgetting real cycles have heat transfer during compression/expansion; confusing with Diesel (different heat-addition process).
- **Worked example:** $r = 10$, $\gamma = 1.35$: $\eta = 1 - 10^{-0.35} = 1 - 0.447 = 0.553$ → ideal 55.3 %; real ~30 %.
- **Related:** FORM-000164 (Diesel), FORM-000165 (Brayton), FORM-000162; Heywood, *Internal Combustion Engine Fundamentals*.
- **References:** Heywood (1988); Çengel & Boles ch. 9.

## FORM-000164 — Diesel cycle efficiency
- **Expression:** $\eta_{Diesel} = 1 - \dfrac{1}{r^{\gamma-1}}\cdot\dfrac{\rho^{\gamma}-1}{\gamma(\rho-1)}$ with cutoff ratio $\rho = V_3/V_2$ **[exact for air-standard Diesel (heat addition at constant pressure); always less efficient than Otto at same $r$]**
- **Symbols/units:** $r$ compression ratio; $\rho$ cutoff ratio (dimensionless, $\rho > 1$); $\gamma$ working-fluid ratio.
- **Assumptions:** air-standard; fuel injected and burns at constant pressure (diffusion combustion); same isentropic compression/expansion as Otto.
- **Derivation sketch:** heat added at constant pressure $Q_H = c_p(T_3-T_2)$; isentropic relations with $V_3/V_2 = \rho$ give the efficiency formula; compare Otto at same $r$: Diesel lower because combustion occurs during expansion.
- **Domain of validity:** compression-ignition engine analysis, fuel-composition effects on $\rho$; dual-fuel and HCCI engines deviate.
- **Limiting cases:** $\rho \to 1$ → approaches Otto at same $r$ (infinitesimal fuel); higher $\rho$ (more fuel per cycle) → lower $\eta$; higher $r$ compensates.
- **Common errors:** using Otto formula for Diesel; confusing cutoff ratio with compression ratio; ignoring that real Diesel $r$ is higher (16–22 vs Otto 8–12) partly compensating.
- **Worked example:** $r = 18$, $\rho = 2.5$, $\gamma = 1.35$: $\eta = 1 - 18^{-0.35}\times(2.5^{1.35}-1)/(1.35\times1.5) = 1 - 0.375\times(3.39-1)/2.025 = 1 - 0.375\times1.181 = 1-0.443 = 0.557$.
- **Related:** FORM-000163, FORM-000162; Heywood.
- **References:** Heywood (1988); Çengel & Boles.

## FORM-000165 — Brayton cycle efficiency
- **Expression:** $\eta_{Brayton} = 1 - \dfrac{1}{r_p^{(\gamma-1)/\gamma}}$ with pressure ratio $r_p = P_2/P_1$; with component efficiencies: $\eta = 1 - \dfrac{T_4 - T_1}{\eta_c\eta_t(T_3 - T_2)}$ **[exact for ideal Brayton (isentropic compression/turbine, constant-pressure heat addition/rejection); real gas-turbine analysis uses polytropic efficiencies]**
- **Symbols/units:** $r_p$ compressor pressure ratio; $T_1$ ambient, $T_2$ compressor exit, $T_3$ turbine inlet (K); $\eta_c,\eta_t$ component efficiencies.
- **Assumptions:** air-standard, constant $c_p$; heat addition at constant pressure; working fluid same through compressor and turbine.
- **Derivation sketch:** isentropic relations $T_2/T_1 = r_p^{(\gamma-1)/\gamma}$, $T_4/T_3 = r_p^{-(\gamma-1)/\gamma}$; $\eta = 1 - Q_C/Q_H = 1 - c_p(T_4-T_1)/c_p(T_3-T_2)$.
- **Domain of validity:** gas turbine/jet engine preliminary design, combined-cycle analysis; real engines add regenerator, intercooling, reheat, cooling bleed.
- **Limiting cases:** $r_p \to 1$ → $\eta \to 0$; optimal $r_p$ exists when component inefficiencies included (efficiency peaks then declines); reheating increases work but lowers $\eta$ at fixed $r_p$.
- **Common errors:** using Otto/Diesel formulas; ignoring that $\eta$ peaks at moderate $r_p$ for real machines (~15–25); confusing pressure ratio with temperature ratio.
- **Worked example:** $r_p = 15$, $\gamma = 1.4$: $\eta = 1 - 15^{-0.286} = 1 - 0.463 = 0.537$ ideal; real simple-cycle GT ~35–40 %.
- **Related:** FORM-000161 (component efficiency), FORM-000162, FORM-000166; Çengel & Boles ch. 9.
- **References:** Çengel & Boles; Cohen, Rogers & Saravanamuttoo, *Gas Turbine Theory*.

## FORM-000166 — Rankine cycle efficiency
- **Expression:** $\eta_{Rankine} = 1 - \dfrac{h_4 - h_1}{h_3 - h_2}$ with pump work $h_2 - h_1 \approx v_f(P_2-P_1)$ (incompressible); turbine: $h_3 - h_4 = \eta_t(h_3 - h_4^s)$; boiler: $Q_{in} = h_3 - h_2$; condensate at $h_1 = h_f(P_{cond})$ **[approximate — exact given steam-table properties; real analysis iterative]**
- **Symbols/units:** $h$ specific enthalpy (kJ kg⁻¹); $v_f$ saturated-liquid specific volume (m³ kg⁻¹); $P$ pressure (kPa/MPa); subscripts: 1 pump inlet, 2 boiler inlet, 3 turbine inlet, 4 condenser outlet.
- **Assumptions:** steady flow, negligible KE/PE changes; turbine expansion may be wet (superheat to avoid); pump treated as isentropic incompressible; no pressure drops in boiler/condenser.
- **Derivation sketch:** $\eta = W_{net}/Q_{in} = [(h_3-h_4)-(h_2-h_1)]/(h_3-h_2)$; steam tables give all $h$ values; reheat/regeneration modify cycle.
- **Domain of validity:** steam power plants, waste-heat recovery, concentrated solar power; ORC (organic Rankine) for low-temperature heat.
- **Limiting cases:** no pump work → $\eta \approx 1 - (h_4-h_1)/(h_3-h_1)$; superheat raises $\eta$ and dryness at exhaust; extraction steam for feedwater heating (regenerative) improves $\eta$ ~5–10 points.
- **Common errors:** using ideal-gas formulas for steam; neglecting pump work sign; ignoring turbine exhaust wetness (erosion limit ~10–12 % moisture); confusing with Brayton (gas vs vapor cycle).
- **Worked example:** 10 MPa/500 °C steam, condenser 10 kPa: from steam tables $h_3 \approx 3375$ kJ/kg, $h_4^s \approx 2140$, with $\eta_t = 0.85$: $h_4 \approx 3375 - 0.85\times1235 = 2325$; pump $\Delta h \approx 10$ kJ/kg; $\eta \approx (3375-2325-10)/(3375-10-191) \approx 1040/3174 \approx 0.328$ (order-of-magnitude typical ~33 %).
- **Related:** FORM-000162, FORM-000165, FORM-000161; Çengel & Boles ch. 10.
- **References:** Çengel & Boles; steam tables (IAPWS-IF97).

## FORM-000167 — Pinch analysis
- **Expression:** composite curves: $\sum \dot Q_{hot}(T)$ and $\sum \dot Q_{cold}(T)$ shifted by minimum approach $\Delta T_{min}$; pinch point where curves closest; energy targets: $Q_{H,min} = \dot Q_{hot}$ above pinch, $Q_{C,min} = \dot Q_{cold}$ below pinch; grand composite curve gives process-utility interface **[graphical-exact for constant $\Delta T_{min}$ and no stream splitting; approximate when $\Delta T_{min}$ varies or phase changes]**
- **Symbols/units:** $\dot Q$ heat flow (kW or kJ h⁻¹); $T$ temperature; $\Delta T_{min}$ minimum approach temperature (K or °C); shifted temperatures $T^*_{hot} = T_{hot} - \Delta T_{min}/2$, $T^*_{cold} = T_{cold} + \Delta T_{min}/2$.
- **Assumptions:** heat capacity flow rates $\dot m c_p$ constant over temperature intervals (or piecewise for phase change); no stream splitting in basic method; utilities available at specified levels.
- **Derivation sketch:** construct hot composite (all hot streams released heat cascaded) and cold composite (all cold streams absorb); shift by $\Delta T_{min}/2$ each; closest approach defines pinch; heat cascaded down temperature levels must balance.
- **Domain of validity:** heat-exchanger network synthesis (HEN), utility targeting, cogeneration placement; process integration for new plants and revamps.
- **Limiting cases:** $\Delta T_{min} \to 0$ → max heat recovery (unrealistic); $\Delta T_{min}$ large → more utility; pinch divides process into heat sink (above) and heat source (below) — no heat transfer across pinch at optimum.
- **Common errors:** wrong $\Delta T_{min}$ for each exchanger type; ignoring phase-change streams as isothermal (infinite $\dot m c_p$); using pinch targets without network design (pinch ≠ automatically feasible design).
- **Worked example:** crude unit with 5 hot + 4 cold streams: pinch at 110 °C shifted, $Q_{H,min} = 12$ MW, $Q_{C,min} = 8$ MW vs original utility 25 MW + 21 MW → saves ~13 MW fuel (order-of-magnitude typical crude-unit result).
- **Related:** FORM-000168 (ε-NTU), FORM-000169 (LMTD); Linnhoff & Hindmarsh, Chem. Eng. Sci. 38, 745 (1983).
- **References:** Linnhoff & Flower, AIChE J. 24, 369 (1978); Kemp, *Pinch Analysis and Process Integration*.

## FORM-000168 — Heat-exchanger effectiveness–NTU method
- **Expression:** $\varepsilon = \dfrac{Q_{actual}}{Q_{max}} = \dfrac{C_c(T_{c,out}-T_{c,in})}{C_{min}(T_{h,in}-T_{c,in})}$; NTU $= \dfrac{UA}{C_{min}}$; CSTR-type relation for balanced flow $\varepsilon = \dfrac{NTU}{1+NTU}$; countercurrent: $\varepsilon = \dfrac{1-\exp[-NTU(1-C_r)]}{1-C_r\exp[-NTU(1-C_r)]}$ with $C_r = C_{min}/C_{max}$ **[exact for constant $U$, no phase change, specified flow arrangement; ε–NTU avoids needing LMTD/exit temps]**
- **Symbols/units:** $\varepsilon$ effectiveness (0–1); $Q$ heat duty (W); $C = \dot m c_p$ heat-capacity rate (W K⁻¹); $U$ overall coefficient (W m⁻² K⁻¹); $A$ area; $NTU$ dimensionless; $C_{min},C_{max}$ smaller/larger capacity rates.
- **Assumptions:** constant $U$ and $C$ along exchanger; no heat loss; no phase change in basic form (condensation needs modified treatment); steady state.
- **Derivation sketch:** integrate differential heat balance along exchanger length for each flow arrangement (parallel, countercurrent, crossflow with corrections); $Q_{max} = C_{min}(T_{h,in}-T_{c,in})$ is thermodynamic limit.
- **Domain of validity:** HX sizing and rating when outlet temperatures unknown; heat-exchanger network simulation; refrigeration evaporators/condensers.
- **Limiting cases:** $NTU \to \infty$ → $\varepsilon \to 1$ (perfect exchanger); $C_r \to 1$ balanced → $\varepsilon = NTU/(1+NTU)$; $C_r \to 0$ (one fluid isothermal, e.g., condensing vapor) → same form.
- **Common errors:** using wrong $C_{min}$ in NTU; applying countercurrent formula to cocurrent; forgetting phase-change modification; confusing $\varepsilon$ with LMTD correction factor $F$.
- **Worked example:** oil cooler, $C_h = 5$ kW/K, $C_c = 10$ kW/K → $C_{min} = 5$, $C_r = 0.5$, $UA = 3$ kW/K → $NTU = 0.6$ → countercurrent $\varepsilon = [1-e^{-0.6\times0.5}]/[1-0.5e^{-0.3}] = [1-0.741]/[1-0.370] = 0.259/0.630 = 0.411$.
- **Related:** FORM-000169 (LMTD — equivalent alternative), FORM-000167; Çengel & Boles ch. 11.
- **References:** Kays & London, *Compact Heat Exchangers*; Çengel & Boles.

## FORM-000169 — Log-mean temperature difference (LMTD) and correction factor
- **Expression:** $\Delta T_{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$; $Q = UA\,F\,\Delta T_{lm}$ with $F$ correction factor for non-countercurrent flow (1.0 countercurrent, <1 for cocurrent/crossflow; charts or formulas) **[exact for constant $U$, no phase change; LMTD = NTU method reformulated]**
- **Symbols/units:** $\Delta T_1,\Delta T_2$ terminal temperature differences (K); $\Delta T_{lm}$ log-mean (K); $U$ overall coefficient; $A$ area; $F$ LMTD correction factor (dimensionless, 0–1).
- **Assumptions:** constant $U$ along exchanger; linear $T$–$Q$ profiles (constant $C$); cocurrent/countercurrent/crossflow patterns covered by $F$ correlations.
- **Derivation sketch:** integrate $dQ = U\,dA\,\Delta T$ with linear temperature profiles → logarithmic mean of terminal differences; for other flow patterns integrate numerically or use $F$ charts.
- **Domain of validity:** HX rating (known terminal temps → compute $UA$), preliminary design; standard in process design texts.
- **Limiting cases:** $\Delta T_1 = \Delta T_2$ → $\Delta T_{lm} = \Delta T$ (arithmetic=log mean); $\Delta T_2 \to 0$ (temperature cross) → cocurrent impossible; countercurrent allows $\Delta T_2 < 0$ locally but terminals must be positive.
- **Common errors:** using arithmetic mean instead of log mean (overpredicts for large $\Delta T$ ratios); forgetting $F$ for crossflow (shell-and-tube typically $F \approx 0.8$–$0.95$); applying when phase change occurs (use ε-NTU or modified LMTD).
- **Worked example:** $\Delta T_1 = 80$ K, $\Delta T_2 = 20$ K: $\Delta T_{lm} = 60/\ln 4 = 43.3$ K vs arithmetic 50 K — 13 % overestimate if arithmetic used.
- **Related:** FORM-000168, FORM-000167; Kern, *Process Heat Transfer*.
- **References:** Kern (1950); Çengel & Boles ch. 11.

## FORM-000170 — Agitation power number and mixing correlations
- **Expression:** $P = N_p\,\rho\,N^3 D^5$ with power number $N_p = \dfrac{P}{\rho N^3 D^5}$ function of Reynolds number $Re = \rho N D^2/\mu$ and geometry (curve per impeller); turbulent limit $N_p$ constant (e.g., Rushton turbine $N_p \approx 5$–$6$, pitched-blade $\approx 1.5$–$3$, marine propeller $\approx 0.3$–$0.5$ — approximate literature ranges) **[empirical — chart-based; Np depends on baffling, impeller type, Re regime]**
- **Symbols/units:** $P$ shaft power (W); $N$ rotational speed (s⁻¹ or rpm/60); $D$ impeller diameter (m); $\rho$ fluid density (kg m⁻³); $\mu$ viscosity (Pa s); $N_p$ dimensionless power number; $Re$ impeller Reynolds number.
- **Assumptions:** Newtonian fluid, baffled tank (standard geometry correlations); laminar ($Re < 10$), transition, turbulent ($Re > 10^4$) regimes have different $N_p$–$Re$ curves.
- **Derivation sketch:** dimensional analysis: $P = f(\rho,\mu,N,D)$ → $N_p = \Phi(Re, \text{geometry})$; experimental curves per impeller type.
- **Domain of validity:** stirred-tank design, scale-up (maintain $N_p$ and tip speed $\pi ND$ or $P/V$ constant), power cost estimation; non-Newtonian needs Metzner–Otto generalized approach.
- **Limiting cases:** $Re \to \infty$ → $N_p$ plateau (turbulent); $Re \to 0$ → $N_p \propto 1/Re$ (laminar, $P \propto \mu N^2D^3$); unbaffled → lower $N_p$ but poor mixing.
- **Common errors:** using rpm without converting to s⁻¹; wrong $D$ (impeller vs tank); applying water calibration to viscous/Non-Newtonian without correction; ignoring gassing (power drops ~50–80 % at high aeration).
- **Worked example:** Rushton $D = 0.5$ m, $N = 3$ s⁻¹ (180 rpm), water $\rho=1000$: $P = 5\times1000\times27\times0.03125 = 4.2$ kW for $N_p=5$; for 1 m³ tank → $P/V = 4.2$ kW/m³ typical turbulent mixing.
- **Related:** FORM-000170; mixing in D056, biochemical reactors in D031.
- **References:** Rushton, Middleton & Halliday (1950); Paul, Atiemo-Obeng & Kresta (2004); McCabe–Smith–Harriott.

## FORM-000171 — Volumetric mass transfer coefficient kLa, OTR, OUR
- **Expression:** $k_La$ (s⁻¹) lumped coefficient; oxygen transfer rate $OTR = k_La\,(C^* - C_L)$ (mol L⁻¹ s⁻¹ or mg L⁻¹ h⁻¹); oxygen uptake rate $OUR = q_{O_2}X$ (specific rate × biomass); steady state requires $OTR = OUR$ → $C_L = C^* - OUR/(k_La)$; critical dissolved oxygen $C_{crit}$ below which growth limited **[approximate — kLa empirically correlated with agitation/aeration; OTR=OUR balance exact at steady state]**
- **Symbols/units:** $k_L$ film coefficient (m s⁻¹), $a$ interfacial area per volume (m² m⁻³) → $k_La$ (s⁻¹); $C^*$ saturation DO at operating $p_{O_2}$ (mg L⁻¹ or mol m⁻³); $C_L$ actual DO; $q_{O_2}$ specific oxygen uptake (mol g⁻¹ h⁻¹); $X$ biomass (g L⁻¹).
- **Assumptions:** well-mixed liquid, uniform $k_La$, $C^*$ corrected for pressure/temperature/salinity; gas phase composition ~constant (low conversion) or needs integration.
- **Derivation sketch:** two-film theory gives $N = k_L(C^*-C_L)$; multiplying by area/volume gives $OTR = k_La\Delta C$; bioreactor balance $dC_L/dt = OTR - OUR - kLa... $ at steady state $OTR = OUR$.
- **Domain of validity:** aerobic fermentation, activated sludge, cell culture; kLa correlations: $k_La = K(P/V)^\alpha v_s^\beta$ (van't Riet form, $\alpha\approx0.4$, $\beta\approx0.5$ for water — approximate).
- **Limiting cases:** $C_L \to C^*$ oxygen excess; $C_L \to 0$ mass-transfer-limited (OUR capped at $k_LaC^*$); $k_La \to 0$ anaerobic.
- **Common errors:** using $C^*$ at air saturation without correcting for headspace pressure/DO probe calibration; forgetting $k_La$ temperature correction (~1.024^ΔT); mixing units (mg/L vs mol/m³) between OTR and OUR.
- **Worked example:** yeast fermentation, $k_La = 150$ h⁻¹, $C^* = 7.5$ mg/L, desired $OUR = 100$ mg L⁻¹ h⁻¹: required $C_L = 7.5 - 100/150 = 6.83$ mg/L → 91 % saturation needed — tight but feasible; if $OUR = 1200$: impossible ($C_L < 0$) → need more aeration.
- **Related:** FORM-000127 (Henry → $C^*$), FORM-000154 (penetration → $k_L$), FORM-000149; Shuler & Kargi ch. 8.
- **References:** van't Riet, Ind. Eng. Chem. Process Des. Dev. 18, 357 (1979); Bailey & Ollis; Doran, *Bioprocess Engineering Principles*.

## FORM-000172 — Andrews substrate inhibition
- **Expression:** $\mu = \dfrac{\mu_{max}S}{K_S + S + S^2/K_I}$ **[approximate — Monod extended with substrate-inhibition term; exact within assumed mechanism]**
- **Symbols/units:** $K_I$ substrate inhibition constant (same units as $S$); $\mu_{max}, K_S$ as FORM-000148; $S$ substrate concentration.
- **Assumptions:** substrate binds enzyme at inhibitory site at high $S$; inhibition purely competitive with growth substrate; single limiting substrate.
- **Derivation sketch:** two-binding-site mechanism: $E + S \rightleftharpoons ES$ (productive) and $ES + S \rightleftharpoons ES_2$ (inactive); rapid equilibrium gives denominator $K_S + S + S^2/K_I$.
- **Domain of validity:** growth on toxic substrates (phenol, methanol, hydrocarbons, ammonia), some enzyme kinetics analog; chemostat washout analysis modified (substrate inhibition can cause washout at high $S_{in}$ or multiple steady states).
- **Limiting cases:** $S \ll \sqrt{K_S K_I}$ → Monod; $S \gg K_I$ → $\mu \approx \mu_{max}K_I/S \to 0$; maximum growth at $S^* = \sqrt{K_SK_I}$ with $\mu_{opt} = \mu_{max}/(1+2\sqrt{K_S/K_I})$.
- **Common errors:** fitting Monod to inhibited data (underestimates $\mu_{max}$); ignoring that chemostat may have stable+unstable steady states; confusing with product inhibition.
- **Worked example:** phenol-degrading bacterium, $K_S = 0.05$ g/L, $K_I = 0.5$ g/L: optimum $S^* = \sqrt{0.025} = 0.158$ g/L, $\mu_{opt} = \mu_{max}/(1+2\sqrt{0.1}) = 0.76\mu_{max}$.
- **Related:** FORM-000148, FORM-000149; Edwards et al., Biotechnol. Bioeng. 24, 683 (1982).
- **References:** Andrews, Biotechnol. Bioeng. 10, 707 (1968); Bailey & Ollis.

## FORM-000173 — Diauxic growth (two-substrate Monod)
- **Expression:** sequential Monod kinetics: $\mu = \mu_{max,1}\dfrac{S_1}{K_{S1}+S_1}$ while $S_1 > 0$ (carbon catabolite repression of $S_2$); after $S_1$ depleted, lag phase then $\mu = \mu_{max,2}\dfrac{S_2}{K_{S2}+S_2}$; total substrate balance $\dfrac{dS_i}{dt} = -\mu X/Y_{X/S_i}$ **[approximate — assumes complete catabolite repression and no simultaneous utilization; co-utilization requires extended models]**
- **Symbols/units:** as FORM-000148/000149; $S_1, S_2$ preferred and secondary substrates (e.g., glucose then lactose); lag time $t_{lag}$ between phases.
- **Assumptions:** strict diauxie (no simultaneous growth on both); repression lifts only when $S_1 \approx 0$; yield coefficients substrate-specific.
- **Derivation sketch:** two sequential Monod phases coupled by substrate exhaustion; biomass balance continuous through lag; models E. coli glucose–lactose, yeast glucose–maltose.
- **Domain of validity:** batch/ fed-batch on mixed sugars (lignocellulosic hydrolysates glucose+xylose), cheese/ dairy fermentations; important for industrial sugar mixtures where simultaneous utilization is engineered.
- **Limiting cases:** $K_{S1} \ll S_1$ throughout phase 1 → $\mu \approx \mu_{max,1}$; removing repression (mutants) → co-consumption, faster total time.
- **Common errors:** modeling mixed-sugar batch as single Monod (misfits both phases); ignoring lag phase duration; assuming yields additive without checking ATP balances.
- **Worked example:** E. coli on 10 g/L glucose + 10 g/L lactose: glucose consumed in ~5 h at $\mu \approx 0.8$ h⁻¹, lag ~1 h, then lactose phase ~6 h → total ~12 h vs simultaneous-utilization mutant ~8 h (illustrative).
- **Related:** FORM-000148, FORM-000149; Froehlich et al., Mol. Syst. Biol. reviews on catabolite repression.
- **References:** Monod (1949); Nam et al., Nat. Rev. Microbiol. 8, 714 (2010).

## FORM-000174 — Energy charge
- **Expression:** $EC = \dfrac{[ATP] + 0.5[ADP]}{[ATP] + [ADP] + [AMP]}$ **[exact definition; ranges 0 (all AMP) to 1 (all ATP); typically 0.8–0.95 in growing cells, <0.5 stressed]**
- **Symbols/units:** $[ATP],[ADP],[AMP]$ adenylate concentrations (mol L⁻¹); EC dimensionless.
- **Assumptions:** adenylate pool conserved on relevant timescale (no synthesis/degradation during measurement); phosphorylation potential linked via adenylate kinase equilibrium.
- **Derivation sketch:** Atkinson's measure of energy status — high-energy phosphate bonds weighted by phosphoanhydride count (ATP=2 equivalents, ADP=1, AMP=0) normalized by total adenylates.
- **Domain of validity:** microbial physiology, stress response, bioprocess monitoring; EC correlates with growth rate, viability, and regulation of biosynthetic enzymes (PFK, etc.).
- **Limiting cases:** EC = 1 → all ATP (impossible in practice); EC = 0.5 → ADP dominates; sudden EC drop triggers stringent response.
- **Common errors:** computing from total adenylates without measuring all three species; confusing with phosphorylation potential $\Delta G_{ATP}$ (different quantity); ignoring compartmentation (mitochondria vs cytosol).
- **Worked example:** typical exponentially growing E. coli: [ATP] ≈ 3 mM, [ADP] ≈ 0.8 mM, [AMP] ≈ 0.1 mM → EC = (3+0.4)/(3+0.8+0.1) = 3.4/3.9 = 0.87.
- **Related:** FORM-000175 (adenylate kinase equilibrium links EC components); Lehninger.
- **References:** Atkinson, Biochemistry 7, 4030 (1968); Yancey et al., J. Exp. Biol. 217, 187 (2014).

## FORM-000175 — Adenylate kinase equilibrium and adenylate pool relations
- **Expression:** $2ADP \rightleftharpoons ATP + AMP$, $K_{eq} = \dfrac{[ATP][AMP]}{[ADP]^2} \approx 0.44$–$1.0$ (literature values ~0.44–0.5 in muscle/cytosol at 298 K, pH 7 — value depends on Mg²⁺ and ionic strength); combined with energy charge gives $[ADP] = \dfrac{[ATP]}{K_{eq}[AMP]}$ and ratio relations $\dfrac{[ATP]}{[ADP]} = K_{eq}\dfrac{[ADP]}{[AMP]}$ **[approximate — equilibrium constant measurement-dependent; relation exact given equilibrium assumption]**
- **Symbols/units:** $K_{eq}$ dimensionless (concentration ratio at equilibrium, standard-state corrected); all species mol L⁻¹.
- **Assumptions:** adenylate kinase at equilibrium (rapid, ubiquitous); Mg²⁺ complexes accounted via apparent constants.
- **Derivation sketch:** adenylate kinase buffers ADP — small changes in ATP/AMP produce large ADP swings; used to derive EC vs [ATP]/[ADP] relations and to compute missing adenylate from two measured species.
- **Domain of validity:** bioenergetics, exercise physiology, metabolic control analysis of energy metabolism; links energy charge, phosphorylation potential, and adenylate ratios.
- **Limiting cases:** $K_{eq}=1$ → $[ATP][AMP]=[ADP]^2$ geometric mean; measured K depends on pH/Mg²⁺ (report conditions).
- **Common errors:** assuming $K_{eq}=1$ without checking conditions; ignoring adenylate kinase isoforms (cytosolic vs mitochondrial); confusing total vs free adenylates.
- **Worked example:** given [ATP]=2 mM, [AMP]=0.05 mM, $K_{eq}=0.44$: $[ADP] = \sqrt{[ATP][AMP]/K_{eq}} = \sqrt{0.1/0.44} = 0.48$ mM → EC = (2+0.24)/(2+0.48+0.05) = 2.24/2.53 = 0.89.
- **Related:** FORM-000174, FORM-000176 (phosphorylation potential/ΔG'°); Lehninger ch. on energy charge.
- **References:** Atkinson & Walton, J. Am. Chem. Soc. 89, 5012 (1967); Veech et al., J. Biol. Chem. 244, 6538 (1969).

## FORM-000176 — Nernst equation for biochemical couples and transformed ΔG'°
- **Expression:** $E' = E'^\circ - \dfrac{RT}{nF}\ln\!\left(\dfrac{a_{red}}{a_{ox}}\right)$ at specified pH (biochemical standard state, $a_{H^+}=10^{-7}$ M); transformed Gibbs energy $\Delta_r G'^\circ = -nF\Delta E'^\circ$; general transformed: $\Delta_r G' = \Delta_r G'^\circ + RT\ln Q'$ with $Q'$ in transformed activities **[exact within biochemical standard-state conventions; $E'^\circ$ tabulated at pH 7, 298 K, $I=0.25$ M typically]**
- **Symbols/units:** $E'^\circ$ standard reduction potential at pH 7 (V); $n$ electrons; $F$ Faraday constant; $a$ activities of reduced/oxidized species; $Q'$ reaction quotient excluding $H^+$ explicitly (transformed); $\Delta_rG'^\circ$ J mol⁻¹.
- **Assumptions:** biochemical standard state: pH 7 (not 0), specified ionic strength (~0.25 M), specified Mg²⁺ where relevant; biochemical half-reactions written with H⁺/H₂O balanced at pH 7.
- **Derivation sketch:** Legendre transform of $G$ w.r.t. $H^+$ (and Mg²⁺, ligands for fully transformed) removes pH-dependent terms → transformed potentials $E'^\circ$ tabulated directly comparable at pH 7.
- **Domain of validity:** bioenergetics — electron transport chain couples (NAD⁺/NADH $E'^\circ \approx -0.32$ V, O₂/H₂O $+0.815$ V), photosynthesis, fermentation balances, enzyme redox potentials.
- **Limiting cases:** pH 0 standard → $E^\circ$ values differ by $0.059\,pH/n$ per pH unit for couples involving H⁺; biochemical couples without H⁺ (e.g., quinone pools) have $E'^\circ = E^\circ$.
- **Common errors:** mixing $E^\circ$ (pH 0) with $E'^\circ$ (pH 7) tables; forgetting $n$ for couples like NAD⁺/NADH ($n=2$); using concentrations instead of activities for charged species.
- **Worked example:** NADH → O₂ electron transfer: $\Delta E'^\circ = 0.815 - (-0.32) = 1.135$ V → $\Delta_rG'^\circ = -2\times96485\times1.135 = -219$ kJ mol⁻¹ (per 2 e⁻ transferred; ~3 ATP equivalents at $\Delta G_{ATP} \approx -50$ kJ/mol).
- **Related:** FORM-000041 (chemical Nernst), FORM-000042, FORM-000080 (enzyme kinetics); Lehninger ch. 14, Alberty *Thermodynamics of Biochemical Reactions*.
- **References:** Alberty, *Thermodynamics of Biochemical Reactions*; Lehninger.

## FORM-000177 — Adair equation (stepwise ligand binding)
- **Expression:** $\bar Y = \dfrac{\sum_{i=1}^{n} i\,K_1K_2\cdots K_i\,p^i}{1 + \sum_{i=1}^{n} K_1K_2\cdots K_i\,p^i}$ for $n$ identical sites with intrinsic stepwise constants $K_i$ **[exact statistical-mechanical form for independent/stepwise binding; $K_i$ include statistical factors]**
- **Symbols/units:** $\bar Y$ mean ligand molecules bound per protein (0–n); $p$ ligand partial pressure or free concentration (units consistent with $K_i^{-1}$); $K_i$ stepwise association constants (units $p^{-1}$); $n$ number of binding sites.
- **Assumptions:** binding sites equivalent within each step; no interaction beyond what's in $K_i$ (interaction shows as $K_i$ trend); ligand activity ideal.
- **Derivation sketch:** grand-canonical partition function over occupancy states $i = 0..n$: $Z = \sum_i (K_1\cdots K_i)p^i$; $\bar Y = (p/Z)\,dZ/dp$ or $\partial\ln Z/\partial\ln p$.
- **Domain of validity:** hemoglobin (4 sites, Adair's original 1925 analysis), multi-site proteins, metal-binding; basis for comparing with simpler models.
- **Limiting cases:** all $K_i = K$ equal → reduces to single-site Hill n=1 form; $K_i$ increasing with $i$ → positive cooperativity; decreasing → negative cooperativity/heterogeneity.
- **Common errors:** confusing microscopic vs macroscopic constants ($K_i$ Adair = macroscopic stepwise; statistical factors of 4,3,2,1 built in); fitting Hill to Adair data blindly; units of $K_i$ when $p$ is concentration vs pressure.
- **Worked example:** hemoglobin Adair constants (approximate, from literature fits at pH 7.4, 298 K): successive $K_i$ show overall positive cooperativity; equivalent analysis gives Hill $n_H \approx 2.7$–$3.0$ in physiological range.
- **Related:** FORM-000083 (Hill equation — approximation), FORM-000178 (MWC), FORM-000128.
- **References:** Adair, J. Biol. Chem. 63, 529 (1925); Perutz & Imai, Nature 216, 681 (1967).

## FORM-000178 — Monod–Wyman–Changeux (MWC) model
- **Expression:** $\bar Y = \dfrac{\alpha(1+\alpha)^{n-1}}{L + (1+\alpha)^n}$ for symmetric concerted model: $\alpha = c/K_R$ (ligand/active-site dissociation constant), $L = [T_0]/[R_0]$ allosteric constant (T = tense/inactive, R = relaxed/active) **[approximate — assumes concerted (all-or-none) transitions and identical subunits; exact within MWC assumptions]**
- **Symbols/units:** $\bar Y$ saturation; $\alpha$ reduced ligand concentration ($= [L]/K_R$); $L$ allosteric constant (dimensionless, typically large for T-favored enzymes); $n$ number of identical subunits.
- **Assumptions:** subunits identical and change concertedly between T and R states; ligand binds only R state with dissociation constant $K_R$; T state nonbinding; rapid equilibrium.
- **Derivation sketch:** statistical weights of all microstates: R-state with $i$ ligands has weight $(1+\alpha)^n$-type terms, T-state contributes $L$; summing gives $\bar Y$ expression; sigmoid arises when $L \gg 1$.
- **Domain of validity:** allosteric enzymes (aspartate transcarbamoylase, phosphofructokinase, hemoglobin as classic case), regulatory proteins; contrast Koshland–Némethy–Filmer (sequential) model.
- **Limiting cases:** $L \to 0$ → hyperbolic Michaelis (always R); $L \to \infty$ → enzyme inactive unless ligand binds (paradox resolved by $\alpha$); cooperativity emerges from $L$ large.
- **Common errors:** applying to enzymes with evidence of sequential (KNF) mechanism; ignoring effector ligands (MWC extended for heterotropic effectors); confusing $K_R$ with observed $K_{0.5}$.
- **Worked example:** ATCase: $L \approx 1000$–$10^5$ (large), $n = 12$ (catalytic trimers with regulatory dimers); substrate binding shifts T→R giving sigmoidal kinetics with $n_H \approx 2$–$3$ apparent.
- **Related:** FORM-000083 (Hill — MWC reduces to Hill-like sigmoid), FORM-000177 (Adair — MWC is constrained Adair); Changeux & Edelstein reviews.
- **References:** Monod, Wyman & Changeux, J. Mol. Biol. 12, 88 (1965); Changeux & Edelstein, Science 174, 692 (1971).

## FORM-000179 — Haldane relationships (enzyme kinetic constraints)
- **Expression:** for ordered bi-bi mechanism: $K_{eq} = \dfrac{V_f K_{iq}K_b}{V_r K_{ia}K_p}$ (example form); general: $K_{eq} = \dfrac{\prod K_{m,products}}{\prod K_{m,substrates}}\times\dfrac{V_f/V_r \text{ ratios}}$ — kinetic parameters of forward and reverse reactions are thermodynamically linked **[exact — follows from detailed balance/thermodynamic cycle; Haldane relations connect measurable kinetics to $K_{eq}$]**
- **Symbols/units:** $K_{eq}$ equilibrium constant; $V_f, V_r$ forward/reverse $V_{max}$; $K_{ia}, K_{ib}, K_{iq}, K_{ip}$ inhibition/dissociation constants for substrates/products; all in consistent concentration units.
- **Assumptions:** mechanism known (ordered bi-bi, ping-pong, random, etc.); initial-rate kinetics valid; no channeling or alternative pathways.
- **Derivation sketch:** thermodynamic cycle: going forward then reverse must return to start with net zero free energy; each kinetic step contributes its equilibrium constant; product of forward/reverse step constants = 1 → relation among measurable parameters.
- **Domain of validity:** validating kinetic mechanism assignments, computing unmeasurable constants (e.g., $K_{iq}$ from $K_{eq}$), checking consistency of kinetic data; essential in enzyme mechanism elucidation.
- **Limiting cases:** ping-pong bi-bi has different Haldane form than ordered bi-bi — wrong mechanism gives wrong relation; iso-mechanisms have characteristic patterns.
- **Common errors:** using wrong mechanism's Haldane equation; mixing $K_m$ vs $K_i$ constants; forgetting units consistency (dimensionless $K_{eq}$ needs standard states).
- **Worked example:** malate dehydrogenase ordered bi-bi: measured $K_{eq} \approx 2.4\times10^{-5}$ M at pH 7; Haldane predicts $K_{ip}$ (product inhibition constant) consistent with NADH binding — used to verify ordered mechanism.
- **Related:** FORM-000080–FORM-000084 (enzyme kinetics), FORM-000176 (ΔG'° link); Cleland's rules in enzyme kinetics texts.
- **References:** Cleland, Methods Enzymol. 63, 103 (1979); Cornish-Bowden, *Fundamentals of Enzyme Kinetics*.

## FORM-000180 — King–Altman method (steady-state enzyme distributions)
- **Expression:** fraction of enzyme in state $E_i$: $[E_i]/[E_t] = \dfrac{\text{sum of numerator terms for }E_i}{\text{sum of all numerator terms}}$ where each numerator term is a product of rate constants along spanning paths leading to $E_i$; distribution diagram: nodes = enzyme forms, arrows = steps with rate constants, each term = directed spanning tree feeding into the node **[exact for any sequential mechanism at steady state]**
- **Symbols/units:** $[E_i]$ concentration of enzyme form $i$; $[E_t]$ total; rate constants $k_i$ (s⁻¹) or $k_i/K$ pseudo-first-order; numerator terms dimensionless products.
- **Assumptions:** enzyme steady state ($d[E_i]/dt = 0$ for all forms); conservation $\sum[E_i]=[E_t]$; mechanism linear in enzyme forms (no branching into parallel pathways unless included).
- **Derivation sketch:** solve linear steady-state equations via Cramer's rule / matrix-tree theorem; King–Altman provides graphical recipe avoiding algebra for complex mechanisms (up to ~10+ forms).
- **Domain of validity:** multi-substrate enzyme mechanisms (ordered bi-bi, random bi-bi, ping-pong), allosteric models, transport cycles; derives rate equations without assuming rapid equilibrium.
- **Limiting cases:** rapid-equilibrium limits recover Michaelis forms; dead-end complexes appear as extra nodes; iso mechanisms give characteristic rate-equation patterns.
- **Common errors:** missing spanning paths (incomplete diagram); confusing $k$ vs $k/K$ terms for bimolecular steps; applying to mechanisms with enzyme oligomers requiring subunit treatment.
- **Worked example:** ordered bi-bi (Theorell–Chance limit): King–Altman yields $v = \dfrac{V_f ab}{K_{ia}K_b + K_b a + K_b b + ab + \text{product terms}}$ — the classic ordered bi-bi rate equation.
- **Related:** FORM-000030 (steady-state approx — related), FORM-000179 (Haldane), FORM-000080; Cleland (1963) rules.
- **References:** King & Altman, J. Biol. Chem. 180, 55 (1949); Cleland, Biochim. Biophys. Acta 67, 173 (1963).

## FORM-000181 — Flux balance analysis (FBA)
- **Expression:** $\max_{\mathbf{v}}\ \mathbf{c}^T\mathbf{v}$ subject to $\mathbf{S}\mathbf{v} = \mathbf{0}$, $\mathbf{v}_{min} \le \mathbf{v} \le \mathbf{v}_{max}$ **[exact linear program — steady-state mass balance $\mathbf{Sv}=0$ is an approximation (quasi-steady-state metabolite concentrations)]**
- **Symbols/units:** $\mathbf{v}$ flux vector (mmol gDW⁻¹ h⁻¹); $\mathbf{S}$ stoichiometric matrix (rows = metabolites, cols = reactions); $\mathbf{c}$ objective coefficients (e.g., biomass reaction); bounds encode enzyme capacity, thermodynamics, nutrient uptake.
- **Assumptions:** metabolic steady state (no metabolite accumulation); fluxes bounded by capacity constraints; objective (usually biomass) represents fitness/productivity; no regulation dynamics, thermodynamic feasibility beyond bounds.
- **Derivation sketch:** LP formulation: stoichiometric constraints are linear equalities; optimization is a linear program solvable by simplex/interior-point; flux variability analysis (FVA) explores solution space.
- **Domain of validity:** genome-scale metabolic models (E. coli, yeast, human Recon), strain design (OptKnock/OptGene), media optimization, essential gene prediction; gap-filling (GapFill/FASTCORE).
- **Limiting cases:** single optimum often non-unique (alternate optima — use FVA); infeasible when bounds contradict (dead-end metabolites need exchange reactions); thermodynamic infeasibility possible (loops) — add thermodynamic constraints (TMFA, loopless FBA).
- **Common errors:** not checking flux variability (reporting one of many optima); missing exchange/demand reactions; using FBA for dynamic questions (need dFBA or kinetic models); biomass objective inappropriate for product optimization (use product flux).
- **Worked example:** E. coli iJO1366 (~2000 reactions): FBA predicts growth rate ~0.9 h⁻¹ on glucose minimal medium matching experiment within ~10 %; essential gene predictions ~80 % precision vs transposon data.
- **Related:** FORM-000182 (MCA — kinetic analog), FORM-000146 (stochastic kinetics); Orth et al., Annu. Rev. Biophys. 39, 67 (2010); Feist & Palsson, Nat. Rev. Genet. 11, 40 (2010).
- **References:** Varma & Palsson, Nat. Biotechnol. 12, 994 (1994); Orth et al. (2010).

## FORM-000182 — Metabolic control analysis (MCA) coefficients
- **Expression:** flux control coefficient $C_i^J = \dfrac{\partial \ln J}{\partial \ln E_i}$ (sensitivity of steady-state flux $J$ to enzyme level $E_i$); elasticity $\varepsilon_S^v = \dfrac{\partial \ln v}{\partial \ln S}$; summation theorems $\sum_i C_i^J = 1$ (flux) and $\sum_i C_i^J = 0$ (intermediate); connectivity $\sum_i C_i^J\varepsilon_x^i = 0$ **[exact within MCA framework (infinitesimal changes at steady state); matrix method: $C = -\mathbf{v}\cdot(\mathbf{K}\cdot\mathbf{\varepsilon})^{-1}$]**
- **Symbols/units:** $C_i^J$ dimensionless control coefficient; $\varepsilon$ elasticities (dimensionless, local rate sensitivities); $J$ steady-state pathway flux; $E_i$ enzyme concentration; $x$ intermediate metabolite.
- **Assumptions:** steady state maintained after perturbation; small (infinitesimal) changes; pathway topology known; elasticities measurable or modelable.
- **Derivation sketch:** implicit differentiation of steady-state rate equations $v_{in} = v_{out}$; control coefficients from inverse of elasticity-weighted stoichiometric matrix (matrix method of Westerhoff/Savageau).
- **Domain of validity:** identifying rate-limiting steps (rarely single — control usually distributed), metabolic engineering targets, drug target ranking (which enzyme controls flux), systems biology interpretation.
- **Limiting cases:** single rate-limiting step → $C \approx 1$ for that enzyme, others ~0; distributed control → several $C$'s share sum = 1; negative control coefficients possible (activation/inhibition loops).
- **Common errors:** assuming "rate-limiting enzyme" has $C=1$ (usually $C<0.5$ distributed); confusing control coefficient with elasticity; applying to non-steady-state or saturated measurements.
- **Worked example:** E. coli glycolysis: phosphofructokinase $C \approx 0.3$–$0.5$ at high glucose, hexokinase control increases at low glucose — control shifts with conditions; overexpression of single enzyme gives sub-proportional flux gain.
- **Related:** FORM-000181 (FBA — steady state without kinetics), FORM-000080; Fell & Sauro, Prog. Biophys. Mol. Biol. 54, 309 (1990).
- **References:** Heinrich & Rapoport, Eur. J. Biochem. 42, 225 (1974); Fell & Sauro (1990); Kacser & Burns, Symp. Soc. Exp. Biol. 27, 65 (1973).

## FORM-000183 — Weibull survival analysis and bathtub curve
- **Expression:** $S(t) = \exp\!\left[-\left(\dfrac{t}{\eta}\right)^\beta\right]$, hazard $h(t) = \dfrac{\beta}{\eta}\left(\dfrac{t}{\eta}\right)^{\beta-1}$; mean time to failure $MTTF = \eta\,\Gamma(1+1/\beta)$ **[empirical — 2-parameter flexible lifetime distribution; β<1 decreasing hazard (infant mortality), β=1 exponential, β>1 increasing hazard (wear-out); bathtub curve = mixture of three regimes]**
- **Symbols/units:** $S(t)$ survival probability (0–1); $t$ time; $\eta$ scale parameter (characteristic life, same units as $t$); $\beta$ shape parameter (dimensionless); $h(t)$ hazard rate (t⁻¹).
- **Assumptions:** failure times independent and identically distributed; single failure mode per fit (mixtures for bathtub); right-censoring handled by likelihood.
- **Derivation sketch:** weakest-link model: product lifetime = minimum of $n$ component lifetimes → Weibull emerges from extreme-value statistics; hazard power-law form chosen for flexibility.
- **Domain of validity:** reliability engineering (electronics, mechanical, pharmaceutical shelf-life, corrosion), equipment maintenance scheduling, warranty analysis; β analysis reveals failure regime.
- **Limiting cases:** $\beta = 1$ → exponential $S = e^{-t/\eta}$, memoryless; $\beta = 3.6$ approximates normal; $\beta < 1$ → early failures dominate (burn-in needed).
- **Common errors:** fitting bathtub curve with single Weibull (need competing-risk mixture); ignoring censored data in MLE; confusing $\eta$ with MTBF (equal only at β=1).
- **Worked example:** LED driver lifetime: fitted $\beta = 2.8$, $\eta = 50,000$ h → $S(30,000\text{ h}) = \exp[-(0.6)^{2.8}] = \exp(-0.257) = 0.77$ → 77 % survive 30 kh; wear-out regime.
- **Related:** FORM-000183; reliability in D056, safety metrics FORM-000184–000189.
- **References:** Weibull (1951); Rausand & Hoyland, *System Reliability Theory*; O'Connor & Kleyner.

## FORM-000184 — LOPA / SIL / IPL risk reduction framework
- **Expression:** required risk reduction $RRF = \dfrac{f_i \cdot f_p}{PFD_{avg,req}}$ where initiating-event frequency $f_i$ (yr⁻¹) × conditional probability of failure on demand without safeguards $f_p$ must be reduced below tolerable frequency $FT$; $PFD_{avg}$ from $1 - PFD = \prod_{IPL}(1-PFD_{IPL})$; SIL levels: SIL1 $10^{-2}$–$10^{-1}$, SIL2 $10^{-3}$–$10^{-2}$, SIL3 $10^{-4}$–$10^{-3}$, SIL4 $10^{-5}$–$10^{-4}$ (PFD_avg ranges per IEC 61508/61511) **[semi-quantitative — LOPA is a screening method; exact numbers depend on corporate risk criteria]**
- **Symbols/units:** $f_i$ initiating cause frequency (yr⁻¹); $f_p$ probability of failure given initiating event; $PFD_{avg}$ probability of failure on demand (average unavailability); $FT$ tolerable frequency; IPL = independent protection layer with $PFD_{IPL}$ typically 0.01–0.1.
- **Assumptions:** IPLs truly independent (no common cause); demand rate low enough for PFD_avg framework; initiating events enumerable and frequencies known.
- **Derivation sketch:** risk = $f_i \times f_p \times PFD_{SIS}$; setting risk ≤ tolerable target gives required $PFD_{SIS}$ = RRF; map RRF to SIL via IEC table.
- **Domain of validity:** process safety layer analysis (oil & gas, chemicals, power); SIS specification (IEC 61511); alternative to full QRA for screening.
- **Limiting cases:** multiple IPLs multiply $PFD$s; common-cause failure breaks independence (use beta-factor); high-demand mode uses PFH instead of PFD.
- **Common errors:** counting non-independent safeguards as separate IPLs; using generic failure frequencies without plant-specific data; SIL4 rarely justified economically; confusing LOPA with HAZOP (LOPA quantifies HAZOP scenarios).
- **Worked example:** reactor overpressure scenario: $f_i = 0.1$/yr (control valve failure), $f_p = 0.5$ (no relief consequence), tolerable $10^{-5}$/yr → required $PFD_{SIS} = 10^{-5}/(0.1\times0.5) = 2\times10^{-4}$ → SIL3 (range $10^{-4}$–$10^{-3}$); with BPCS as IPL (PFD 0.1) and relief valve (0.01): unmitigated $5\times10^{-2}$/yr → residual $5\times10^{-5}$/yr still above target → need SIS.
- **Related:** FORM-000184–000189 (safety block), FORM-000183 (reliability); IEC 61508/61511, CCPS LOPA guidelines.
- **References:** CCPS, *Layer of Protection Analysis* (2001); IEC 61511; Goble & Cheddie, *Safety Instrumented Systems Verification*.

## FORM-000185 — SIS reliability: PFD_avg for MooN voted architecture
- **Expression:** for 1oo1: $PFD_{avg} \approx \lambda_{DU}\cdot(t_{proof}/2 + MRT)$; for 1oo2 (two channels, either trips): $PFD_{avg} \approx ((\lambda_{DU})^2\cdot(t_{proof}/2+MRT)^2)/3 + \beta\lambda_{DU}(t_{proof}/2+MRT)$ with common-cause factor $\beta$; general MooN via Markov models or approximations **[approximate — assumes rare failures, perfect proof tests, constant failure rates; Markov/exact methods for higher accuracy]**
- **Symbols/units:** $\lambda_{DU}$ dangerous-undetected failure rate (hr⁻¹); $t_{proof}$ proof-test interval (hr); $MRT$ mean repair time (hr); $\beta$ common-cause factor (0–1, typically 0.02–0.1 for diverse channels); $PFD_{avg}$ dimensionless.
- **Assumptions:** failures independent except modeled CCF; proof tests perfect and complete; repair restores "as good as new"; demand frequency ≪ proof-test frequency.
- **Derivation sketch:** unavailability = probability channel failed-undetected at random time: for single channel $\approx \lambda_{DU}\times$ mean downtime ($t_{proof}/2 + MRT$); for voted groups, combine independent-channel unavailability (order statistics) plus CCF term.
- **Domain of validity:** SIS design per IEC 61508 route 1H/2H, exSILentia/SILver calculations, MooN voting logic selection (1oo1, 1oo2, 2oo2, 2oo3, 1oo2D diagnostics).
- **Limiting cases:** proof-test interval → ∞ → PFD grows linearly; diagnostics (1oo2D) shift DU→DD detected failures, reducing effective $\lambda_{DU}$; 2oo3 tolerates one failure but has spurious-trip risk.
- **Common errors:** ignoring common-cause (underestimates 1oo2 by ~10×); using $t_{proof}/2$ without MRT; assuming perfect proof test coverage (partial stroke testing needed for valves); confusing MooN notation (M = channels needed to trip).
- **Worked example:** SIS with $\lambda_{DU} = 5\times10^{-7}$/hr per channel, proof test 8760 hr/yr, MRT = 8 hr, $\beta = 0.05$: 1oo1: $PFD \approx 5\times10^{-7}\times(4380+8) = 2.2\times10^{-3}$ → SIL2; 1oo2 with CCF: independent term ~$((2.2\times10^{-3})^2)/3 \approx 1.6\times10^{-6}$ + CCF $0.05\times2.2\times10^{-3} = 1.1\times10^{-4}$ → ~$1.1\times10^{-4}$ → SIL3.
- **Related:** FORM-000184, FORM-000183; ISA TR84, IEC 61508-6.
- **References:** ISA TR84.00.02; Goble & Cheddie; exida SERH reliability data.

## FORM-000186 — Coded-factor response surface model
- **Expression:** $y = \beta_0 + \sum_i\beta_i x_i + \sum_{i<j}\beta_{ij}x_ix_j + \sum_i\beta_{ii}x_i^2 + \varepsilon$ with coded factors $x_i = 2(X_i - X_{i,center})/(X_{i,high}-X_{i,low}) \in [-1,+1]$; full factorial $2^k$ estimates main + interaction effects; resolution III/IV/V fractional factorials alias effects; Plackett–Burman for screening many factors **[empirical — linear model in coded space; quadratic terms need central-composite/Box–Behnken augmentation]**
- **Symbols/units:** $y$ response; $x_i$ coded factor (dimensionless); $\beta$ regression coefficients; $X_i$ natural units; $\varepsilon$ residual error; design matrix $X$ orthogonal for balanced designs.
- **Assumptions:** response smooth and approximately quadratic in factor range; effects independent/additive beyond modeled terms; homoscedastic normal errors; randomization to avoid drift bias.
- **Derivation sketch:** least-squares regression $\hat\beta = (X^TX)^{-1}X^Ty$; for orthogonal designs $X^TX$ diagonal → coefficients = effects/2 directly; ANOVA partitions variance.
- **Domain of validity:** process optimization, formulation development, analytical method robustness; screening (fractional/Plackett–Burman) → characterization (CCD) → optimization workflows per ICH Q8/QbD.
- **Limiting cases:** $k$ factors, full factorial needs $2^k$ runs (k=5 → 32); resolution V needed to de-alias two-factor interactions; CCD adds axial points $\pm\alpha$ for curvature.
- **Common errors:** using resolution III screening design then interpreting aliased interactions as real; not randomizing run order; ignoring lack-of-fit test; coding factors incorrectly (must recenter).
- **Worked example:** tablet formulation, 3 factors (granulation time, binder conc, drying temp): full $2^3 = 8$ runs + center points; ANOVA shows binder main effect dominant ($\beta_2$ largest), time×temp interaction significant → response surface shows optimum region.
- **Related:** FORM-000187 (CCD/BB designs), FORM-000188 (desirability), FORM-000189 (Scheffé); ICH Q8/QbD, Box & Wilson (1951).
- **References:** Box, Hunter & Hunter, *Statistics for Experimenters*; Montgomery, *Design and Analysis of Experiments*.

## FORM-000187 — Central composite and Box–Behnken designs
- **Expression:** CCD: factorial points ($2^k$ or fraction) + axial points at $\pm\alpha$ on each axis + center points; axial $\alpha = (2^k)^{1/4}$ for rotatability (k factors, full factorial) or chosen for orthogonality; Box–Behnken: points at edge midpoints of cube faces + center, no axial (safer for constrained regions) **[exact design constructions; response modeled by full quadratic in both]**
- **Symbols/units:** $\alpha$ axial distance in coded units (dimensionless, typical 1.4–2.4); runs count: CCD $2^k + 2k + n_c$ (k=3 → 15+centers); BB $2k(k-1)+n_c$ (k=3 → 12+centers); $n_c$ center replicates (3–5) for pure-error estimate.
- **Assumptions:** quadratic response adequate in region; factors can reach axial extremes (CCD) — check feasibility; rotatability desirable for uniform prediction variance.
- **Derivation sketch:** CCD extends factorial with star points enabling estimation of pure quadratic terms $\beta_{ii}$; BB uses only edge midpoints — avoids factor combinations at corners.
- **Domain of validity:** response-surface optimization after screening; formulation/process optimization with 3–7 factors; ICH QbD design-space definition.
- **Limiting cases:** $\alpha$ too small → poor curvature estimation; too large → outside feasible region or poor prediction at center; insufficient center points → no pure-error df.
- **Common errors:** using CCD axial points beyond equipment limits; too few center replicates; not checking lack-of-fit; assuming rotatable without verifying $\alpha$.
- **Worked example:** k=3 CCD with $\alpha = 1.682$ (rotatable): 8 factorial + 6 axial + 5 center = 19 runs estimates full quadratic (10 params) with df for lack-of-fit.
- **Related:** FORM-000186, FORM-000188, FORM-000189; Box & Wilson (1951); Myers, Montgomery & Anderson-Lewis.
- **References:** Box & Wilson, J. Roy. Stat. Soc. B 13, 1 (1951); Myers, Montgomery & Anderson-Cook, *Response Surface Methodology*.

## FORM-000188 — Desirability function for multi-response optimization
- **Expression:** individual desirability $d_i$: for target $T_i$ with lower $L_i$/upper $U_i$: $d_i = 0$ outside bounds; $d_i = \left(\dfrac{y_i - L_i}{T_i - L_i}\right)^{r}$ for $L_i \le y_i \le T_i$ (maximize-type below target) or mirrored forms; overall $D = \left(\prod_i d_i^{w_i}\right)^{1/\sum w_i}$ with weights $w_i$ **[empirical — heuristic composite; $r,s,t$ shape parameters control stringency near targets]**
- **Symbols/units:** $y_i$ response values; $L_i,U_i,T_i$ lower/upper/target specs; $w_i$ importance weights; $D$ overall desirability (0–1); shape exponents $r,s,t$ (typically 1, or >1 for stricter near-target).
- **Assumptions:** responses independent or correlation handled separately; targets/weights defined by stakeholders; desirability surface smooth enough for optimization.
- **Derivation sketch:** Derringer–Suich (1980): map each response to [0,1] desirability via piecewise functions; geometric mean ensures any $d_i = 0$ → $D = 0$ (no trade-off allowed to violate hard constraints).
- **Domain of validity:** multi-objective process optimization (yield + purity + cost), formulation balancing, QbD design-space definition; converts constrained multi-response to single objective for RSM.
- **Limiting cases:** all $d_i = 1$ → perfect; one response at bound → $D = 0$; equal weights $w_i=1$ → geometric mean.
- **Common errors:** setting targets unreachable (D never approaches 1); ignoring response correlations in desirability surface; using arithmetic mean (allows compensation — geometric prevents it); weights not reflecting true priorities.
- **Worked example:** tablet: maximize hardness $d_1$, minimize friability $d_2$, target dissolution $d_3$: at candidate point $(d_1,d_2,d_3) = (0.8,0.9,0.7)$ with equal weights: $D = (0.8\times0.9\times0.7)^{1/3} = 0.504^{1/3} = 0.796$.
- **Related:** FORM-000186–FORM-000187 (RSM designs producing responses), FORM-000189; Derringer & Suich, Chem. Eng. Prog. 76, 74 (1980).
- **References:** Derringer & Suich (1980); Myers et al. ch. on multiple responses.

## FORM-000189 — Scheffé mixture model
- **Expression:** $y = \sum_{i=1}^{q}\beta_i x_i + \sum_{i<j}\beta_{ij}x_ix_j + \sum_{i<j<k}\beta_{ijk}x_ix_jx_k + \cdots$ with constraint $\sum_{i=1}^{q}x_i = 1$, $x_i \ge 0$; special cubic adds three-way terms; coefficients $\beta_i$ = response at pure component $i$ vertex, $\beta_{ij}$ = curvature along $i$–$j$ edge **[exact polynomial on simplex; interpretation differs from RSM — no intercept, no squared terms]**
- **Symbols/units:** $x_i$ component fraction (0–1, sum = 1); $q$ number of mixture components; $\beta$ model coefficients (response units); $y$ response (e.g., tensile strength, flavor score).
- **Assumptions:** response smooth over simplex; mixture effects captured by low-order polynomial; components truly blended (no reactions during measurement); designs: simplex-lattice, simplex-centroid.
- **Derivation sketch:** polynomial restricted to simplex $\sum x_i = 1$ → drop intercept and pure squares (redundant); simplex-lattice design places points at rational fractions (e.g., {1,0,0}, {0.5,0.5,0}, {1/3,1/3,1/3}).
- **Domain of validity:** formulation optimization (food, polymers, cosmetics, alloys), fuel blending, concrete mix design; distinct from RSM because factors are compositional.
- **Limiting cases:** $q=2$ → quadratic in one variable; $\beta_{ij} > 0$ → synergistic (response above linear interpolation); $\beta_{ij} < 0$ → antagonistic; three-way terms capture ternary interactions.
- **Common errors:** using RSM interpretation of coefficients; including intercept (redundant under constraint); designs outside simplex; ignoring that $x_i$ are fractions not independent factors.
- **Worked example:** polymer blend of 3 resins: simplex-centroid design (7 points: 3 vertices + 3 edge centers + centroid); fitted quadratic model predicts max tensile strength at ~60/20/20 blend; validation run confirms within 5 %.
- **Related:** FORM-000186 (RSM contrast), FORM-000188; Cornell, *Experiments with Mixtures*; Scheffé (1958).
- **References:** Scheffé, J. Roy. Stat. Soc. B 20, 344 (1958); Cornell (2002).
