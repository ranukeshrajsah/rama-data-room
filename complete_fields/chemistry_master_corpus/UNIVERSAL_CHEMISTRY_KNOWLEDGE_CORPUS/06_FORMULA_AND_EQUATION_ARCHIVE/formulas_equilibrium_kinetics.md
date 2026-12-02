---
title: "Formula Archive — Chemical Equilibrium and Kinetics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_equilibrium_kinetics.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Chemical Equilibrium and Kinetics
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_equilibrium_kinetics.md
- Agent: X (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000020 – FORM-000039
- Cross-references: D002, D004, D005, D026, D027

Tags as in formulas_gas_thermo.md: **[exact]**, **[approximate]**, **[empirical]**.

---







## FORM-000020 — Equilibrium constant from thermodynamics
- **Expression:** $\Delta_r G^\circ = -RT\ln K$ **[exact]**
- **Symbols/units:** $\Delta_r G^\circ$ standard Gibbs energy of reaction (J mol⁻¹); $R$ (J mol⁻¹ K⁻¹); $T$ (K); $K$ dimensionless (defined via activities relative to standard state).
- **Assumptions:** reaction at equilibrium; all species' chemical potentials expressed via activities $a_i = \gamma_i c_i/c^\circ$ or fugacities.
- **Derivation sketch:** at equilibrium $\sum \nu_i \mu_i = 0$; write $\mu_i = \mu_i^\circ + RT\ln a_i$; separate standard and reaction-quotient parts → $\Delta_r G = \Delta_r G^\circ + RT\ln Q$; equilibrium sets $Q = K$, $\Delta_r G = 0$.
- **Domain of validity:** any reaction at constant $T,P$; $K$ depends only on $T$ (and standard-state convention).
- **Limiting cases:** $\Delta_r G^\circ \ll 0$ → $K \gg 1$ (product-favored); $K \approx 1$ means $\Delta_r G^\circ \approx 0$ — not "no reaction" but balanced standard driving force.
- **Common errors:** mixing $K_c$, $K_p$, $K_x$ without converting via $\Delta n_g$; using concentrations without activity coefficients for nonideal solutions.
- **Worked example:** $\Delta_r G^\circ = -10.0$ kJ mol⁻¹ at 298 K → $K = \exp(10000/(8.314 \times 298)) = \exp(4.04) = 56.7$.
- **Related:** FORM-000021 (van't Hoff), FORM-000022 (reaction quotient), FORM-000013.
- **References:** Atkins; standard texts.

## FORM-000021 — van 't Hoff equation
- **Expression:** $\dfrac{d\ln K}{dT} = \dfrac{\Delta_r H^\circ}{RT^2}$; integrated (const $\Delta H^\circ$): $\ln\dfrac{K_2}{K_1} = -\dfrac{\Delta_r H^\circ}{R}\left(\dfrac{1}{T_2}-\dfrac{1}{T_1}\right)$ **[exact differential form; integrated form approximate if $\Delta C_P \neq 0$]**
- **Symbols/units:** $K$ dimensionless; $\Delta_r H^\circ$ (J mol⁻¹); $T$ (K).
- **Assumptions:** thermodynamic $K$ (activities); standard enthalpy weakly $T$-dependent over interval.
- **Derivation sketch:** Gibbs–Helmholtz equation applied to $\Delta_r G^\circ = -RT\ln K$: $\partial(\Delta G^\circ/T)/\partial T = -\Delta H^\circ/T^2$ → substitute.
- **Domain of validity:** temperature dependence of any equilibrium constant; endothermic reactions ($\Delta H > 0$) have $K$ increase with $T$.
- **Limiting cases:** $\Delta H^\circ = 0$ → $K$ temperature-independent; large $|\Delta H|$ → steep van't Hoff plot (linear in $1/T$ only if $\Delta C_P \approx 0$).
- **Common errors:** plotting $\ln K$ vs $T$ instead of $1/T$; using $K_c$ with units inside the log (must use dimensionless $K$); forgetting sign: exothermic reactions lose $K$ when heated.
- **Worked example:** esterification $K_{298} = 4.0$, $\Delta H^\circ \approx -3.0$ kJ mol⁻¹ (small; (unverified) illustrative): at 318 K, $\ln(K_2/4) = (3000/8.314)(1/318 - 1/298)$ → compute: $1/318-1/298 = -2.11\times10^{-4}$ → $\ln(K_2/4) = +0.076$ → $K_2 \approx 4.3$? Recheck sign: for exothermic, heating decreases K. $\Delta H = -3000$: $-\Delta H/R = +361$; $(1/T_2 - 1/T_1) = -2.11e-4$; product = $-0.076$ → $K_2 = 4e^{-0.076} = 3.7$. K decreases — correct.
- **Related:** FORM-000020, FORM-000017 (Kirchhoff gives $T$-dependence of $\Delta H$ for refined treatment).
- **References:** standard texts; van't Hoff 1884.

## FORM-000022 — Reaction quotient and spontaneity criterion
- **Expression:** $Q = \prod_i a_i^{\nu_i}$; $\Delta_r G = \Delta_r G^\circ + RT\ln Q$; spontaneous direction: $\Delta_r G < 0$ **[exact]**
- **Symbols/units:** $Q$ dimensionless; $a_i$ activities.
- **Assumptions:** ideal-dilute or activity-corrected concentrations; $\Delta_r G^\circ$ at same $T,P$.
- **Derivation sketch:** same chemical-potential bookkeeping as FORM-000020 evaluated away from equilibrium.
- **Domain of validity:** any reaction mixture; $Q$ vs $K$ comparison predicts direction (Le Chatelier restated quantitatively).
- **Limiting cases:** $Q \to 0$ (pure reactants) → $\Delta_r G \to -\infty$ for $K > 0$; $Q \gg K$ → reverse reaction spontaneous.
- **Common errors:** computing $Q$ with partial pressures in atm while $K_p$ was defined dimensionless (standard pressure 1 bar must be implicit); solids/liquids pure phases have $a = 1$ — do not include them.
- **Worked example:** for $\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$ with $p_{NH_3} = 10$ bar, $p_{N_2} = p_{H_2} = 30$ bar, $K_p = 1.6\times10^{-4}$ bar⁻²-ish convention: $Q_p = p_{NH_3}^2/(p_{N_2}p_{H_2}^3)$ with standard-state-normalized pressures; compare $Q$ vs $K$ consistently.
- **Related:** FORM-000020, FORM-000021.
- **References:** standard texts.

## FORM-000023 — Rate law and rate of reaction
- **Expression:** $r = \dfrac{1}{V}\dfrac{d\xi}{dt} = k\prod_i c_i^{\,|\nu_i|}$ (empirical orders); for elementary step $r = k\prod_i a_i^{\nu_i}$ with molecularity = order **[exact definition of $r$; rate law empirical unless elementary]**
- **Symbols/units:** $r$ reaction rate (mol L⁻¹ s⁻¹ or mol m⁻³ s⁻¹); $k$ rate constant (units depend on order, e.g., L mol⁻¹ s⁻¹ for second order); $c_i$ concentration.
- **Assumptions:** homogeneous closed system, isothermal; rate law determined experimentally or derived from mechanism.
- **Derivation sketch:** rate = (1/V)(d extent/dt); for elementary reactions derived from collision/TST arguments; complex reactions give effective orders.
- **Domain of validity:** dilute solutions/gases; orders can be fractional, zero, or negative (inhibition, autocatalysis).
- **Limiting cases:** zeroth order → rate independent of $c$ (saturated catalyst/enzyme); first order → exponential decay; second order → $1/c$ linear in $t$.
- **Common errors:** confusing reaction rate with disappearance rate of a reactant (divide by $|\nu_i|$); units of $k$ change with order and with concentration units (mol L⁻¹ vs mol m⁻³).
- **Worked example:** $2A \to P$, $-d[A]/dt = 2k[A]^2$; if $k = 0.05$ L mol⁻¹ s⁻¹ and $[A]_0 = 1.0$ M: $1/[A] = 1/[A]_0 + 2kt$ → reaches half at $t_{1/2} = 1/(2k[A]_0) = 10$ s.
- **Related:** FORM-000024–000028.
- **References:** Laidler, *Chemical Kinetics*.

## FORM-000024 — Integrated rate laws and half-lives
- **Expression:** zeroth: $[A] = [A]_0 - k't$; first: $\ln[A] = \ln[A]_0 - k_1 t$, $t_{1/2} = \ln 2/k_1$; second: $1/[A] - 1/[A]_0 = k_2 t$ (for $2A\to$ products with rate $= k[A]^2$), $t_{1/2} = 1/(k_2[A]_0)$ **[exact given the rate law]**
- **Symbols/units:** $k$ units: mol L⁻¹ s⁻¹ (0th), s⁻¹ (1st), L mol⁻¹ s⁻¹ (2nd); $t_{1/2}$ (s).
- **Assumptions:** single rate-determining step with constant order over the run; isothermal, constant volume.
- **Derivation sketch:** separate variables in $-d[A]/dt = k[A]^n$ and integrate.
- **Domain of validity:** diagnostics — linearity of $\ln[A]$ vs $t$ ⇒ first order, $1/[A]$ vs $t$ ⇒ second, $[A]$ vs $t$ ⇒ zero.
- **Limiting cases:** first-order half-life independent of $[A]_0$; second-order half-life doubles each half-life.
- **Common errors:** using disappearance rate $-d[A]/dt$ directly as $k[A]^n$ when stoichiometry includes a factor of 2; forcing one integrated form on multi-step mechanisms.
- **Worked example:** radioactive/first-order decay analogy: $^{14}$C $k = 1.21\times10^{-4}$ yr⁻¹ → $t_{1/2} = 5730$ yr (consistent with known value).
- **Related:** FORM-000023, FORM-000026.
- **References:** standard texts.

## FORM-000025 — Arrhenius equation
- **Expression:** $k = A\exp\left(-\dfrac{E_a}{RT}\right)$; linearized $\ln k = \ln A - E_a/(RT)$ **[empirical/approximate — excellent fit over moderate $T$ ranges; exact only for elementary barrier crossing in TST limit]**
- **Symbols/units:** $k$ rate constant (any consistent units); $A$ pre-exponential factor (same units as $k$); $E_a$ activation energy (J mol⁻¹); $R$; $T$ (K).
- **Assumptions:** single effective barrier; $A$ and $E_a$ temperature-independent over fitted range.
- **Derivation sketch:** transition-state theory gives $k = (k_BT/h)e^{\Delta S^\ddagger/RT}e^{-\Delta H^\ddagger/RT}$; Arrhenius form emerges with $E_a \approx \Delta H^\ddagger + RT$ for condensed phases.
- **Domain of validity:** most thermal reactions 200–500 K spans; fails for tunneling-dominated (low-T H transfer) or complex mechanisms (curved Arrhenius plots).
- **Limiting cases:** $T \to \infty$ → $k \to A$ (ceiling); $E_a = 0$ → $k = A$ temperature-independent.
- **Common errors:** reporting $E_a$ in kJ vs J inconsistently; interpreting $A$ as "collision frequency" (it bundles entropy and transmission); using $\log_{10}$ slope $-E_a/(2.303R)$ correctly requires care.
- **Worked example:** $k_{298} = 1.0\times10^{-3}$ s⁻¹, $E_a = 80$ kJ mol⁻¹, $A = 1.0\times10^{10}$ s⁻¹: at 318 K, $k = 10^{10}\exp(-80000/(8.314\times318)) = 10^{10}\exp(-30.27) \approx 7.1\times10^{-4}$? Recompute: $80000/(8.314 \times 318) = 30.26$; $e^{-30.26} = 7.3\times10^{-14}$ → $k \approx 7.3\times10^{-4}$? That gives $k$ decreasing — error: $A e^{-E_a/RT}$ at 298: $80000/(8.314\times298)=32.29$, $e^{-32.29}=9.4\times10^{-15}$, $k_{298} = 9.4\times10^{-5}$, not $10^{-3}$. Fix inputs: take $A = 10^{11}$, then $k_{298} = 9.4\times10^{-4}$, and at 318: $k = 10^{11}e^{-30.26} = 7.3\times10^{-3}$ — roughly 8× increase per 20 K. (illustrative values)
- **Related:** FORM-000026 (Eyring), FORM-000027 (collision theory).
- **References:** Laidler; Eyring 1935.

## FORM-000026 — Eyring (transition-state theory) rate equation
- **Expression:** $k = \kappa\,\dfrac{k_BT}{h}\,\exp\left(-\dfrac{\Delta G^{\ddagger}}{RT}\right) = \kappa\,\dfrac{k_BT}{h}\,K^\ddagger$ **[approximate/exact within TST; $\kappa$ transmission coefficient ≈ 1 assumed]**
- **Symbols/units:** $k_B = 1.380649\times10^{-23}$ J K⁻¹ (exact); $h = 6.62607015\times10^{-34}$ J s (exact); $k_BT/h$ has units s⁻¹; $\Delta G^{\ddagger}$ (J mol⁻¹); $\kappa$ dimensionless.
- **Assumptions:** quasi-equilibrium between reactants and activated complex; crossing is irreversible; classical motion over barrier top; $\kappa$ accounts for recrossing/tunneling.
- **Derivation sketch:** treat activated complex as a species in equilibrium with reactants; its concentration times universal frequency $k_BT/h$ gives rate.
- **Domain of validity:** broad for thermal reactions; breaks down for barrierless reactions, deep tunneling, or non-adiabatic electron transfer.
- **Limiting cases:** $\Delta G^{\ddagger} = 0$ → $k \approx k_BT/h \sim 6\times10^{12}$ s⁻¹ at 300 K — the "diffusion limit" scale; enzymatic $k_{cat}$ rarely exceeds ~$10^7$ s⁻¹ due to other constraints.
- **Common errors:** forgetting the $T$ prefactor (unlike Arrhenius); confusing $\Delta G^{\ddagger}$ with $E_a$ (related by $E_a \approx \Delta H^{\ddagger} + RT$); units: use molar $\Delta G$ with $R$, molecular with $k_B$.
- **Worked example:** $\Delta G^{\ddagger} = 75$ kJ mol⁻¹ at 298 K, $\kappa = 1$: $k = (1.38\times10^{-23}\times298/6.63\times10^{-34})\exp(-75000/(8.314\times298))$. Prefactor $= 6.21\times10^{12}$ s⁻¹; exponent $= -30.27$ → $k \approx 4.5\times10^{-1}$? Compute: $e^{-30.27} = 7.2\times10^{-14}$; $k \approx 4.5\times10^{-1}$ s⁻¹? $6.21\times10^{12} \times 7.2\times10^{-14} = 0.447$ s⁻¹. Reasonable for a moderately slow reaction.
- **Related:** FORM-000025, FORM-000027; enzyme kinetics in formulas_biochem_polymer_surface.md.
- **References:** Eyring, J. Chem. Phys. 3, 107 (1935); standard texts.

## FORM-000027 — Collision-theory rate constant
- **Expression:** $k = p\,Z\,e^{-E_a/(RT)}$ with collision frequency $Z = \sigma\bar{c}_{rel}\,N_A$ (for identical molecules factor 1/2) **[approximate — hard-sphere, central-force model]**
- **Symbols/units:** $\sigma$ reaction cross-section (m²); $\bar{c}_{rel} = \sqrt{8k_BT/(\pi\mu)}$ mean relative speed (m s⁻¹); $\mu$ reduced mass; $p$ steric/probability factor (dimensionless, $\le 1$ typically).
- **Assumptions:** hard-sphere trajectories; every collision with energy $> E_a$ and correct orientation reacts.
- **Derivation sketch:** collision rate per unit volume × fraction of collisions exceeding $E_a$ (Maxwell tail) × steric factor.
- **Domain of validity:** gas-phase atom-diatom and simple bimolecular reactions; poor for solution reactions (solvent cage, orientational constraints absorbed into $p$).
- **Limiting cases:** $p \to 1$ overestimates rates for complex molecules (real $p \ll 1$); gives $A$-factor interpretation for Arrhenius.
- **Common errors:** omitting the 1/2 for identical reactants; confusing cross-section $\sigma$ with molecular diameter.
- **Worked example:** order-of-magnitude check for H + H₂: $\sigma \sim 10^{-19}$ m², $\bar{c}_{rel} \sim 3000$ m s⁻¹ → $Z \sim 3\times10^{-16}$ m³ molecule⁻¹ s⁻¹ ≈ $1.8\times10^{8}$ L mol⁻¹ s⁻¹ × $N_A$-conversion… (keep as order-of-magnitude illustration; exact $Z$ conventions vary by textbook — flagged (unverified) for precise use).
- **Related:** FORM-000025, FORM-000026.
- **References:** Laidler; standard texts.

## FORM-000028 — Lindemann–Hinshelwood unimolecular mechanism
- **Expression:** $k_{uni} = \dfrac{k_1 k_2 [M]}{k_{-1}[M] + k_2}$ → high-pressure limit $k_\infty = k_1k_2/k_{-1}$, low-pressure $k_0 = k_1k_2[M]/k_{-1}$ **[exact for the two-step mechanism; $k_{uni}$ pressure-dependent]**
- **Symbols/units:** $k_1,k_{-1}$ activation/deactivation second-order constants (L mol⁻¹ s⁻¹ or m³ mol⁻¹ s⁻¹); $k_2$ unimolecular decomposition (s⁻¹); $[M]$ collider concentration.
- **Assumptions:** excited intermediate $A^*$ in steady state; collisional activation/deactivation.
- **Derivation sketch:** steady-state on $[A^*]$: $d[A^*]/dt = k_1[A][M] - k_{-1}[A^*][M] - k_2[A^*] = 0$; rate $= k_2[A^*]$.
- **Domain of validity:** thermal unimolecular decompositions (e.g., cyclobutane ring opening, (CH₃)₃COOH decarboxylation) at intermediate pressures.
- **Limiting cases:** $[M] \to \infty$ → $k_{uni} \to k_\infty$ (first-order); $[M] \to 0$ → $k_{uni} \propto [M]$ (second-order overall).
- **Common errors:** fitting a single Arrhenius $k$ across pressure regimes; confusing $k_2$ (energy-specific microcanonical rate) with observed rate.
- **Worked example:** for a decomposition with $k_\infty = 1$ s⁻¹ and low-pressure half-pressure $[M]_{1/2} = k_2/k_{-1}$; at $[M] = [M]_{1/2}$, $k_{uni} = k_\infty/2 = 0.5$ s⁻¹.
- **Related:** FORM-000023, FORM-000030 (steady-state generalization).
- **References:** Laidler; standard texts.

## FORM-000029 — Equilibrium constant in terms of $K_c$, $K_p$, $K_x$
- **Expression:** $K_p = K_c(RT)^{\Delta n_g}$; $K_x = K_p/P^{\Delta n_g}$; $K_c = K_x (c_{tot})^{\Delta n_g}$ where $\Delta n_g = \sum \nu_i(\text{gas products}) - \sum \nu_i(\text{gas reactants})$ **[exact conversions; requires all gases or consistent standard states]**
- **Symbols/units:** $K_c$ (depends on concentration units — state them!); $K_p$ (dimensionless with standard pressure implicit, or pressure units if legacy); $K_x$ dimensionless; $c_{tot}$ total molar concentration (mol L⁻¹ or mol m⁻³).
- **Assumptions:** ideal gas mixture; $\Delta n_g$ counts only gaseous species; pure condensed phases omitted.
- **Derivation sketch:** substitute $p_i = y_i P = c_i RT$ into thermodynamic $K$.
- **Domain of validity:** gas-phase equilibria; for reactions with $\Delta n_g = 0$, all forms coincide numerically (in consistent units).
- **Limiting cases:** $\Delta n_g = 0$ → $K_p = K_c$; pure solids/liquids have $a = 1$ and drop out.
- **Common errors:** applying $\Delta n_g$ conversions to heterogeneous equilibria including solids; using atm vs bar standard states inconsistently (1 atm = 1.01325 bar → factor 1.01325$^{\Delta n}$).
- **Worked example:** $\mathrm{N_2O_4 \rightleftharpoons 2NO_2}$, $\Delta n_g = +1$: $K_p = K_c(RT)$; at 298 K, $RT = 0.08206 \times 298 = 24.45$ L atm mol⁻¹ — a large numerical conversion factor.
- **Related:** FORM-000020, FORM-000022.
- **References:** standard texts.

## FORM-000030 — Steady-state (Bodenstein) approximation
- **Expression:** $\dfrac{d[\text{intermediate}]}{dt} \approx 0 \Rightarrow [I] = \dfrac{\text{formation rate}}{\text{consumption rate coefficients}}$; rate law then $r = \dfrac{k_1k_2[A][B]}{k_{-1}[C] + k_2}$-type expressions **[approximate — valid when intermediate is consumed much faster than formed]**
- **Symbols/units:** concentrations (mol L⁻¹); $k$ units per order.
- **Assumptions:** reactive intermediate low concentration, short lifetime; step after RDS often rate-determining for product formation.
- **Derivation sketch:** set intermediate balance to zero, solve algebraically, substitute into product-formation rate.
- **Domain of validity:** chain reactions, enzyme mechanisms, atmospheric chemistry; fails if intermediate accumulates (pre-equilibrium then applies instead).
- **Limiting cases:** if $k_{-1}[C] \gg k_2$ → pre-equilibrium limit; if $k_2 \gg k_{-1}[C]$ → every activation leads to product.
- **Common errors:** applying SSA to a species that is actually the major product; applying pre-equilibrium and SSA simultaneously without checking consistency.
- **Worked example:** mechanism $A \xrightleftharpoons[k_{-1}]{k_1} I \xrightarrow{k_2} P$ with $[A]$ in excess: SSA gives $r = k_1k_2[A]/(k_{-1}+k_2)$ (unimolecular decay of I).
- **Related:** FORM-000028, FORM-000023.
- **References:** Laidler; standard texts.

## FORM-000031 — Pre-equilibrium approximation
- **Expression:** fast steps equilibrate: $K_{fast} = \dfrac{[\text{intermediate}]}{[\text{reactants}]}$; slow step rate $r = k_{slow}[\text{intermediate}]\cdots$ **[approximate — requires $k_{fast} \gg k_{slow}$]**
- **Symbols/units:** as FORM-000030.
- **Assumptions:** first step(s) much faster than rate-determining step; equilibrium maintained.
- **Derivation sketch:** set equilibrium constant for fast step, express intermediate concentration, insert into slow-step rate.
- **Domain of validity:** mechanisms with a clearly separated timescale; e.g., acid-catalyzed reactions where protonation pre-equilibrates.
- **Limiting cases:** reduces to equilibrium-constant-weighted rate law; observed order can differ from molecularity.
- **Common errors:** assuming pre-equilibrium when the "fast" step is actually rate-limiting; mixing SSA and pre-equilibrium inconsistently.
- **Worked example:** $\mathrm{A + H^+ \rightleftharpoons AH^+}$ (fast, $K$), $\mathrm{AH^+ \to P}$ (slow, $k$): $r = kK[A][H^+]/(1 + K[H^+])$ — saturates at high $[H^+]$ (Michaelis-like behavior).
- **Related:** FORM-000030, FORM-000020.
- **References:** standard texts.

## FORM-000032 — van 't Hoff factor and colligative equilibrium (osmotic pressure)
- **Expression:** $\Pi = i\,c\,RT$ (van 't Hoff osmotic pressure, dilute limit); freezing point $\Delta T_f = -K_f\,m$ with $m$ molality and $i$ van 't Hoff factor; $K_f = R T_f^2 M_{solvent}/\Delta_{fus}H$ (cryoscopic constant) **[approximate — dilute solutions only]**
- **Symbols/units:** $\Pi$ osmotic pressure (Pa); $c$ molar concentration (mol m⁻³ or mol L⁻¹ — state units!); $i$ dimensionless; $m$ molality (mol kg⁻¹); $K_f$ (K kg mol⁻¹); $M_{solvent}$ (kg mol⁻¹); $\Delta_{fus}H$ (J mol⁻¹).
- **Assumptions:** ideal dilute solution; solute nonvolatile; solvent activity ≈ mole fraction; $i$ accounts for dissociation (NaCl → 2, but < 2 in reality due to ion pairing).
- **Derivation sketch:** osmotic pressure from solvent chemical potential equality: $\mu_{solvent}(P+\Pi) = \mu_{solvent}^*(P) + RT\ln x_{solvent}$; expand → $\Pi V = -RT\ln x_{solvent} \approx n_{solute}RT$.
- **Domain of validity:** dilute solutions ($<$ ~0.1 M for quantitative work); polymer solutions need Flory–Huggins correction (see biochem/polymer file).
- **Limiting cases:** $i \to 1$ for nonelectrolytes; concentrated solutions → activity coefficients essential; $\Delta T_f$ small relative to $T_f$.
- **Common errors:** using molarity instead of molality for freezing-point work (temperature dependence); forgetting $i$ for electrolytes (or applying full $i$ to concentrated solutions where it's smaller); confusing osmotic pressure with vapor-pressure lowering.
- **Worked example:** 0.10 m NaCl, $i \approx 1.9$ (realistic): $\Delta T_f = -1.86 \times 0.10 \times 1.9 = -0.35$ K (cryoscopic constant of water 1.86 K kg mol⁻¹).
- **Related:** FORM-000016 (Clapeyron underlies $K_f$), Raoult's law (FORM-000033).
- **References:** Atkins; standard texts.

## FORM-000033 — Raoult's law and vapor-pressure lowering
- **Expression:** $p_A = x_A p_A^*$ (solvent vapor pressure over solution); $\Delta P = x_{solute}p_A^* \approx (n_{solute}/n_{solvent})p_A^*$ for dilute solutions **[approximate — ideal solution]**
- **Symbols/units:** $p_A$ (Pa); $x_A$ solvent mole fraction; $p_A^*$ pure solvent vapor pressure.
- **Assumptions:** ideal solution (similar intermolecular forces); nonvolatile solute.
- **Derivation sketch:** solvent chemical potential $\mu_A = \mu_A^* + RT\ln x_A$; equilibrium with vapor gives Raoult form.
- **Domain of validity:** ideally dilute or ideally mixed solutions; fails for strongly nonideal (e.g., ethanol–water shows positive deviation).
- **Limiting cases:** $x_A \to 1$ → pure solvent; Henry's law is the solute-side analog for dilute solutes: $p_B = x_B H_B$.
- **Common errors:** applying Raoult's law to the solute in concentrated solutions (use Henry's law); ignoring that real solutions need activity coefficients $a_A = \gamma_A x_A$.
- **Worked example:** 10 g urea ($M = 60$ g mol⁻¹) in 90 g water at 25 °C ($p^* = 3.17$ kPa): $x_{water} = (90/18)/(90/18 + 10/60) = 5/5.167 = 0.968$ → $p = 0.968 \times 3.17 = 3.07$ kPa.
- **Related:** FORM-000032, FORM-000019.
- **References:** standard texts.

## FORM-000034 — Henry's law
- **Expression:** $p_B = x_B H_B$ (or $c_B = k_H p_B$); $H_B$ or $k_H$ system- and $T$-dependent **[approximate — dilute solute limit]**
- **Symbols/units:** $p_B$ partial pressure (Pa); $x_B$ mole fraction in liquid; $H_B$ Henry's-law constant (Pa); $c_B$ concentration (mol m⁻³); $k_H$ inverse constant.
- **Assumptions:** solute infinitely dilute; no solute–solute interactions; gas behaves ideally.
- **Derivation sketch:** linear response of solubility to pressure in the $x_B \to 0$ limit; slope is a measurable constant.
- **Domain of validity:** gas solubility (O₂ in water, CO₂ in soda), trace pollutants; temperature dependence often via van't Hoff-type $\ln k_H$ vs $1/T$.
- **Limiting cases:** as $x_B$ grows, real solubility curves bend away; $k_H$ for O₂ ≈ $1.3\times10^{-3}$ mol L⁻¹ atm⁻¹ at 298 K (approximate literature value).
- **Common errors:** using Henry's law for concentrated gas mixtures; confusing $k_H$ conventions (some texts define $p = k_H x$, others $c = k_H p$ — always state convention).
- **Worked example:** dissolved O₂ at air saturation: $p_{O_2} = 0.21$ atm → $c = 1.3\times10^{-3} \times 0.21 = 2.7\times10^{-4}$ mol L⁻¹ ≈ 8.7 mg L⁻¹ (consistent with known ~8.7 mg L⁻¹ DO).
- **Related:** FORM-000033, FORM-000032.
- **References:** standard texts; Sander compilation of Henry constants.

## FORM-000035 — Equilibrium in solution: activity and standard states
- **Expression:** $a_i = \gamma_i \dfrac{c_i}{c^\circ}$ (or $\gamma_i x_i$ for mole-fraction scale); $\mu_i = \mu_i^\circ + RT\ln a_i$ **[exact thermodynamic definition; $\gamma_i$ empirical/approximate]**
- **Symbols/units:** $a_i$ dimensionless; $\gamma_i$ activity coefficient (→ 1 as $c \to 0$); $c^\circ = 1$ mol L⁻¹ (or mol dm⁻³) standard concentration.
- **Assumptions:** standard state is hypothetical 1 M ideal solution (or specified); $\gamma$ encapsulates all nonideality.
- **Derivation sketch:** definition of chemical potential in solution; $\gamma$ measured by osmotic/EMF/solubility methods.
- **Domain of validity:** any solution equilibrium; essential for pH, complexation, biochemical equilibria.
- **Limiting cases:** infinite dilution → $\gamma \to 1$ (Henry's-law standard state alternative); pure liquid → $a \to 1$.
- **Common errors:** using concentrations as activities for 1 M solutions of electrolytes (γ can be ~0.8 for 1:1, much less for higher charges); forgetting standard-state convention changes $K$ numerically.
- **Worked example:** for 0.1 M HCl, $\gamma_{HCl} \approx 0.8$ (approximate) → $a_{H^+} \approx 0.08$, pH contribution differs from $-\log c$ by ~0.1 unit.
- **Related:** FORM-000020, FORM-000022, FORM-000034.
- **References:** standard texts; Pitzer models for electrolyte γ.

## FORM-000036 — Gibbs phase rule
- **Expression:** $F = C - P + 2$ (general); reduced $F = C - P + 1$ at fixed $T$ or fixed $P$ **[exact — counting degrees of freedom]**
- **Symbols/units:** $F$ degrees of freedom; $C$ components; $P$ phases (dimensionless counts).
- **Assumptions:** equilibrium among phases; only $T,P$ as field variables; no external fields/reactions constrained.
- **Derivation sketch:** each phase contributes $C-1$ composition variables + $T,P$; each equilibrium condition (equality of chemical potentials) removes one DOF.
- **Domain of validity:** heterogeneous equilibria; with chemical reactions, each independent reaction reduces $F$ by 1 (extended phase rule).
- **Limiting cases:** single phase pure substance: $F = 2$ ($T,P$ free); two-phase pure substance: $F = 1$ (vapor-pressure curve); three phases: $F = 0$ (triple point, invariant).
- **Common errors:** counting a miscibility gap as separate components; forgetting reaction constraint in reacting systems (e.g., CaCO₃ decomposition).
- **Worked example:** water triple point: $C = 1$, $P = 3$ → $F = 0$ — unique $T,P$ (273.16 K, 611.657 Pa by definition pre-2019; exact values per ITS-90).
- **Related:** FORM-000016, FORM-000019.
- **References:** Callen; standard texts.

## FORM-000037 — Reaction cross-section and rate from molecular flux (gas phase)
- **Expression:** $r = Z_{AB}\,\sigma_{AB}\,e^{-E_a/RT}$ per unit volume for bimolecular gas reaction; $Z_{AB} = \sigma_{coll}\bar{c}_{rel}N_A[A][B]$ **[approximate — collision-theory form; overlaps FORM-000027]**
- **Symbols/units:** $\sigma_{AB}$ reaction cross-section (m²); concentrations in consistent units; rate in mol m⁻³ s⁻¹.
- **Assumptions:** hard-sphere; reaction probability embedded in $\sigma_{AB}$ or energy factor.
- **Derivation sketch:** collision frequency per volume × reactive fraction.
- **Domain of validity:** gas-phase kinetics; atmospheric and combustion chemistry.
- **Limiting cases:** $\sigma_{AB} \ll \sigma_{coll}$ reflects steric/electronic constraints.
- **Common errors:** confusing transport cross-section with reaction cross-section; unit consistency between $m^3$ and $L$.
- **Worked example:** order-of-magnitude: for $A + B$ at 1 atm, 300 K, $\sigma_{coll} \sim 4\times10^{-19}$ m² gives collision rates ~$10^9$–$10^{10}$ L mol⁻¹ s⁻¹ scale; observed $k$ often $10^2$–$10^6$ L mol⁻¹ s⁻¹ → efficiency ~$10^{-4}$–$10^{-8}$.
- **Related:** FORM-000027, FORM-000025.
- **References:** Laidler; atmospheric kinetics reviews.

## FORM-000038 — Chain-reaction steady-state (H₂ + Br₂ type)
- **Expression:** $\dfrac{d[\mathrm{Br}]}{dt} = 0$ in $\mathrm{Br_2 \rightleftharpoons 2Br}$ photolysis/thermal initiation + termination $\mathrm{2Br \to Br_2}$ gives $[\mathrm{Br}] \propto [\mathrm{Br_2}]^{1/2}I^{1/2}$ and rate $\propto [\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$ **[approximate — mechanism-specific steady-state result]**
- **Symbols/units:** $[\mathrm{Br}]$ atom concentration (mol L⁻¹); $I$ photolysis/intensity or initiation rate; overall rate (mol L⁻¹ s⁻¹).
- **Assumptions:** chain carriers at steady state; initiation rate constant; termination second-order in Br.
- **Derivation sketch:** SSA on Br atoms: initiation $R_i$ balances $2k_t[\mathrm{Br}]^2$ → $[\mathrm{Br}] = (R_i/2k_t)^{1/2}$; propagation rate $k_p[\mathrm{H_2}][\mathrm{Br}]$.
- **Domain of validity:** radical chain reactions (H₂/Br₂, H₂/Cl₂ with inhibition); explains half-order dependences that confuse naive rate laws.
- **Limiting cases:** high initiation → higher Br coverage → faster rate; inhibitor (e.g., O₂ for H₂/Br₂) consumes Br → rate depression (negative order in inhibitor).
- **Common errors:** assuming rate must be integer order; neglecting that chain length $\nu = r_{propagation}/R_i$ can be $\sim 10^5$–$10^7$.
- **Worked example:** classic Bodenstein result: $r = k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}/(1 + k'[\mathrm{HBr}]/[\mathrm{Br_2}])$-type denominator captures product inhibition (approximate form; see Laidler for exact mechanism-derived expression).
- **Related:** FORM-000030, FORM-000023.
- **References:** Laidler, *Chemical Kinetics*; Bodenstein 1913–1917.

## FORM-000039 — Temperature dependence of equilibrium constant via $\Delta C_P$ (extended van't Hoff)
- **Expression:** $\dfrac{d\ln K}{d(1/T)} = -\dfrac{\Delta_r H^\circ(T)}{R}$ with $\Delta_r H^\circ(T)$ from Kirchhoff integration; exact form $\dfrac{\partial \ln K}{\partial T} = \dfrac{\Delta_r H^\circ}{RT^2}$ always holds **[exact derivative; requires $\Delta H^\circ(T)$ for wide ranges]**
- **Symbols/units:** as FORM-000021 plus $\Delta C_P$ (J K⁻¹ mol⁻¹).
- **Assumptions:** $\Delta C_P$ approximately constant or modeled; heat-capacity data available.
- **Derivation sketch:** same Gibbs–Helmholtz route; integrate numerically or with polynomial $C_P(T)$ fits.
- **Domain of validity:** wide-temperature-range equilibrium modeling (e.g., combustion, geochemistry); reduces to FORM-000021 when $\Delta C_P \approx 0$.
- **Limiting cases:** $\Delta C_P = 0$ → linear van't Hoff plot; nonzero $\Delta C_P$ → curvature in $\ln K$ vs $1/T$.
- **Common errors:** extrapolating a two-point van't Hoff fit far beyond the measurement range; ignoring heat-capacity changes near phase transitions.
- **Worked example:** for a reaction with $\Delta C_P = +20$ J K⁻¹ mol⁻¹, $\Delta H_{298} = 50$ kJ mol⁻¹: at 500 K, $\Delta H \approx 50 + 20(500-298)/1000 = 54.0$ kJ mol⁻¹ → corrected $\ln K$ differs from constant-$\Delta H$ extrapolation by ~8 %.
- **Related:** FORM-000021, FORM-000017.
- **References:** standard texts; NIST-JANAF for $C_P(T)$ polynomials.

## Cross-file notes
- $K$ is always dimensionless in thermodynamic formulas; $K_c$, $K_p$, $K_x$ conversions are in FORM-000029.
- Rate constants carry order-dependent units — always state concentration units (mol L⁻¹ vs mol m⁻³) alongside $k$.
- Electrochemical Nernst/Butler–Volmer forms appear in formulas_electrochem_quantum.md; transport/analytical forms in formulas_analytical_transport.md.
