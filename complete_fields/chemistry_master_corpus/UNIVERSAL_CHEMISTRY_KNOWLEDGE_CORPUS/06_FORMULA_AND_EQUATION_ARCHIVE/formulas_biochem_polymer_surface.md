---
title: "Formula Archive — Biochemistry, Polymer, and Surface Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_biochem_polymer_surface.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Biochemistry, Polymer, and Surface Chemistry
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_biochem_polymer_surface.md
- Agent: X (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000080 – FORM-000099
- Cross-references: D031, D037, D056–D060, D065, D081

Tags as in formulas_gas_thermo.md: **[exact]**, **[approximate]**, **[empirical]**.
Constants: $R = 8.314462618$ J mol⁻¹ K⁻¹, $k_B = 1.380649\times10^{-23}$ J K⁻¹, $N_A = 6.02214076\times10^{23}$ mol⁻¹.

---

## FORM-000080 — Michaelis–Menten equation
- **Expression:** $v = \dfrac{v_{max}[S]}{K_M + [S]}$; equivalently $v = \dfrac{k_{cat}[E]_t[S]}{K_M + [S]}$ with $v_{max} = k_{cat}[E]_t$ **[approximate — steady-state + rapid-equilibrium limit of a two-step mechanism; exact only under stated assumptions]**
- **Symbols/units:** $v$ reaction velocity (mol L⁻¹ s⁻¹); $[S]$ substrate concentration (mol L⁻¹); $[E]_t$ total enzyme (mol L⁻¹); $K_M$ Michaelis constant (mol L⁻¹); $k_{cat}$ turnover number (s⁻¹); $v_{max}$ (mol L⁻¹ s⁻¹).
- **Assumptions:** $[S] \gg [E]_t$ (pseudo-first-order in enzyme); steady state on ES complex; single substrate, single product, no product inhibition; initial-rate conditions.
- **Derivation sketch:** mechanism $E + S \xrightleftharpoons[k_{-1}]{k_1} ES \xrightarrow{k_2} E + P$; SSA on $[ES]$: $[ES] = [E]_t[S]/(K_M + [S])$ with $K_M = (k_{-1}+k_2)/k_1$.
- **Domain of validity:** initial rates of single-substrate enzymes; basis of enzyme kinetics. Deviations: substrate inhibition ($v$ falls at high $[S]$), cooperativity (sigmoidal), ordered mechanisms.
- **Limiting cases:** $[S] \ll K_M$ → $v \approx (v_{max}/K_M)[S]$ (first order in $S$); $[S] \gg K_M$ → $v \to v_{max}$ (zero order); $K_M = [S]$ at $v = v_{max}/2$ by definition.
- **Common errors:** confusing $K_M$ with $K_S$ (dissociation constant) — equal only when $k_2 \ll k_{-1}$ (rapid equilibrium); measuring rates past ~10 % substrate depletion violates initial-rate assumption; units of $k_{cat}$ vs $k_{cat}/K_M$.
- **Worked example:** $k_{cat} = 1000$ s⁻¹, $[E]_t = 1\times10^{-9}$ M, $K_M = 5\times10^{-4}$ M, $[S] = 10^{-3}$ M: $v_{max} = 10^{-6}$ M s⁻¹; $v = 10^{-6} \times 10^{-3}/(5\times10^{-4}+10^{-3}) = 6.7\times10^{-7}$ M s⁻¹.
- **Related:** FORM-000081, FORM-000082, FORM-000026 (TST gives $k_{cat}$ ceiling).
- **References:** Cornish-Bowden, *Fundamentals of Enzyme Kinetics*; Segel.

## FORM-000081 — Lineweaver–Burk and other linearizations
- **Expression:** $\dfrac{1}{v} = \dfrac{K_M}{v_{max}}\dfrac{1}{[S]} + \dfrac{1}{v_{max}}$ (double-reciprocal); Eadie–Hofstee: $v = V_{max} - K_M(v/[S])$; Hanes–Woolf: $[S]/v = K_M/v_{max} + [S]/v_{max}$ **[exact rearrangements of FORM-000080; statistically biased for fitting — use nonlinear regression]**
- **Symbols/units:** as FORM-000080; reciprocal axes carry inverted units.
- **Assumptions:** Michaelis–Menten behavior holds; errors in $v$ dominate (uniform absolute error → reciprocal plot overweights low-$[S]$ points).
- **Derivation sketch:** algebraically rearrange FORM-000080.
- **Domain of validity:** historical/diagnostic plotting; modern practice prefers direct nonlinear fit.
- **Limiting cases:** $1/[S] \to 0$ → $1/v_{max}$ intercept; slope/intercept ratio = $K_M$.
- **Common errors:** fitting unweighted Lineweaver–Burk data (heteroscedasticity biases $K_M$, $v_{max}$); extrapolating beyond measured range.
- **Worked example:** data giving slope 2.0 min·µM/(µM·min)-type units and intercept 0.2 → $v_{max} = 5$ µM min⁻¹, $K_M = $ slope/intercept $= 10$ µM (illustrative).
- **Related:** FORM-000080, FORM-000082.
- **References:** Cornish-Bowden; enzyme kinetics texts.

## FORM-000082 — Catalytic efficiency and specificity constant
- **Expression:** $\dfrac{k_{cat}}{K_M}$ (units M⁻¹ s⁻¹) — second-order rate constant for productive encounter at low $[S]$; diffusion limit $\sim 10^8$–$10^9$ M⁻¹ s⁻¹ **[exact definition; limit approximate/empirical]**
- **Symbols/units:** $k_{cat}$ (s⁻¹); $K_M$ (M); ratio (M⁻¹ s⁻¹).
- **Assumptions:** low-substrate regime where $v = (k_{cat}/K_M)[E][S]$.
- **Derivation sketch:** from FORM-000080 low-$[S]$ limit: $v/[E] = (k_{cat}/K_M)[S]$.
- **Domain of validity:** comparing enzyme "perfection"; $(k_{cat}/K_M)_{max} \approx k_1$ association-limited.
- **Limiting cases:** enzymes approaching diffusion limit (TIM, catalase, carbonic anhydrase ~$10^8$ M⁻¹ s⁻¹ scale); most enzymes far below.
- **Common errors:** comparing $k_{cat}$ alone across enzymes with different $K_M$; units M⁻¹ s⁻¹ vs µM⁻¹ s⁻¹ confusion (×10⁶).
- **Worked example:** carbonic anhydrase $k_{cat}/K_M \approx 8.3\times10^7$ M⁻¹ s⁻¹ (approximate literature value) — near diffusion limit.
- **Related:** FORM-000080, FORM-000078.
- **References:** enzyme kinetics texts; BARROL database (unverified current URL).

## FORM-000083 — Hill equation (cooperative binding)
- **Expression:** $Y = \dfrac{[L]^n}{K_d^n + [L]^n}$ (fractional saturation); sigmoidal when $n > 1$ **[empirical — phenomenological fit; physical basis in Adair/Monod–Wyman–Changeux models]**
- **Symbols/units:** $Y$ fraction bound (dimensionless); $[L]$ ligand concentration (M); $K_d$ apparent dissociation constant (M); $n$ Hill coefficient (dimensionless, can be <1 for negative cooperativity or heterogeneity).
- **Assumptions:** symmetric sites or effective cooperativity; identical macroscopic behavior.
- **Derivation sketch:** generalization of Langmuir binding (FORM-000088 analog for proteins) with interaction exponent; $n$ fitted.
- **Domain of validity:** hemoglobin O₂ binding ($n \approx 2.8$ apparent), allosteric enzymes, cooperative ion binding.
- **Limiting cases:** $n = 1$ → hyperbolic (Michaelis-like); $n > 1$ → sigmoidal switch-like response; $n < 1$ → negative cooperativity/heterogeneity.
- **Common errors:** interpreting $n$ as literal number of sites (it is an empirical cooperativity index); using Hill equation for heterogeneous populations (apparent $n < 1$ can mean mixture).
- **Worked example:** hemoglobin: $P_{50} \approx 26.6$ Torr at pH 7.4, 37 °C (approximate literature value); Hill $n \approx 2.7$–2.8.
- **Related:** FORM-000080 (allosteric enzymes), FORM-000088.
- **References:** standard biochemistry texts; Wyman & Gill binding monograph.

## FORM-000084 — Enzyme inhibition patterns (competitive/noncompetitive/uncompetitive)
- **Expression:** competitive: $K_M^{app} = K_M(1 + [I]/K_I)$, $v_{max}$ unchanged; noncompetitive: $v_{max}^{app} = v_{max}/(1+[I]/K_I)$, $K_M$ unchanged; uncompetitive: both $v_{max}$ and $K_M$ scale by $1/(1+[I]/K_I)$; mixed: general form **[exact within steady-state mechanism analysis]**
- **Symbols/units:** $[I]$ inhibitor concentration (M); $K_I$ inhibition constant (M); apparent parameters.
- **Assumptions:** single inhibitor binding site (or specific mechanism); reversible inhibition; initial rates.
- **Derivation sketch:** derive rate law including EI (and ESI for uncompetitive) complexes via steady state; Lineweaver–Burk patterns distinguish mechanisms.
- **Domain of validity:** reversible inhibition diagnostics; drug design (competitive inhibitors mimic substrate).
- **Limiting cases:** $[I] \to 0$ → uninhibited; saturating $[I]$ → $v \to 0$ for all types (except partial inhibition).
- **Common errors:** diagnosing mechanism from a single $[S]$ rate instead of pattern across $[S]$; confusing $K_I$ with $IC_{50}$ (related but not identical — Cheng–Prusoff: $K_i = IC_{50}/(1 + [S]/K_M)$ for competitive).
- **Worked example:** competitive inhibitor with $K_I = 1$ µM, $[I] = 10$ µM, $[S] = K_M$ → $K_M^{app} = 11K_M$ → apparent $v$ at $[S]=K_M$ drops to ~1/6 of uninhibited value.
- **Related:** FORM-000080, FORM-000081.
- **References:** Cornish-Bowden; enzyme kinetics texts.

## FORM-000085 — Polymer number- and weight-average molar masses
- **Expression:** $M_n = \dfrac{\sum N_i M_i}{\sum N_i}$ (number average); $M_w = \dfrac{\sum N_i M_i^2}{\sum N_i M_i}$ (weight average); dispersity $\Đ = M_w/M_n \ge 1$; for ideal living/step-growth without cyclization $\Đ \to 1 + p$ or $\Đ \approx 2$ (Flory distribution) **[exact definitions; Đ=2 result approximate for ideal step-growth]**
- **Symbols/units:** $N_i$ number of molecules of molar mass $M_i$ (g mol⁻¹ or kg mol⁻¹); $M_n, M_w$ same units; $\Đ$ dimensionless.
- **Assumptions:** $M_i$ distribution measured (e.g., by SEC/GPC, MALDI); definitions assume all species counted.
- **Derivation sketch:** $M_n$ = total mass/total moles; $M_w$ = mass-weighted average (light scattering measures $M_w$-related, refractive-index increments).
- **Domain of validity:** polymer characterization; $\Đ$ indicates control (living → ~1.05–1.3; free radical → 1.5–2+; branched can be higher).
- **Limiting cases:** monodisperse → $M_w = M_n$, $\Đ = 1$; broad distribution → $M_w \gg M_n$.
- **Common errors:** reporting SEC "molar mass" without calibration standards caveats (PS-calibrated vs absolute MALS); confusing $M_n$ from end-group NMR with $M_w$ from light scattering.
- **Worked example:** mixture 90 mol of $M = 10^4$ + 10 mol of $M = 10^5$ g mol⁻¹: $M_n = (90\times10^4 + 10\times10^5)/100 = 1.9\times10^4$; $M_w = (90\times10^8 + 10\times10^{10})/(90\times10^4+10\times10^5) = (9\times10^9+10^{11})/(1.9\times10^6) \approx 5.7\times10^4$ → $\Đ \approx 3.0$.
- **Related:** FORM-000086, FORM-000087.
- **References:** Odian, *Principles of Polymerization*; polymer characterization texts.

## FORM-000086 — Degree of polymerization and chain statistics
- **Expression:** $DP_n = M_n/M_0$ (number-average DP); $DP_w = M_w/M_0$; end-to-end distance $\langle R^2\rangle^{1/2} = b\sqrt{DP}$ for freely jointed chain ($b$ Kuhn length); $\langle R^2\rangle = C_\infty n l^2$ with characteristic ratio $C_\infty$ **[exact definitions; random-coil statistics approximate (excluded volume, stiffness)]**
- **Symbols/units:** $M_0$ repeat-unit molar mass (g mol⁻¹); $DP$ dimensionless; $b$ Kuhn length (nm); $l$ bond length; $C_\infty$ dimensionless (~4–10 typical vinyl polymers).
- **Assumptions:** Gaussian chain statistics (theta conditions or melt); excluded volume neglected.
- **Derivation sketch:** random walk of $DP$ steps → $\langle R^2\rangle \propto DP$; stiffness absorbed into $b$ or $C_\infty$.
- **Domain of validity:** unperturbed chain dimensions in theta solvent/melt; good solvent → swollen coil $R \propto DP^{0.588}$ (Flory exponent, empirical/theoretical).
- **Limiting cases:** rod-like polymer → $R \propto DP$; branched → different scaling.
- **Common errors:** confusing contour length $L = DP \times l$ with end-to-end distance (factor $\sqrt{DP}$ smaller for coils); ignoring excluded volume in good solvents.
- **Worked example:** PS $M_n = 10^5$ g mol⁻¹, $M_0 = 104$ → $DP_n \approx 960$; $b_{PS} \approx 1.8$ nm (approximate literature) → $R \approx 1.8\sqrt{960} \approx 56$ nm coil size.
- **Related:** FORM-000085, FORM-000087, FORM-000091.
- **References:** Rubinstein & Colby, *Polymer Physics*.

## FORM-000087 — Fox equation and glass transition of mixtures
- **Expression:** $\dfrac{1}{T_g} = \dfrac{w_1}{T_{g1}} + \dfrac{w_2}{T_{g2}}$ (weight fractions $w_i$) **[empirical — good for miscible polymer blends and polymer–plasticizer]**
- **Symbols/units:** $T_g$ glass-transition temperature (K); $w_i$ weight fractions (dimensionless).
- **Assumptions:** miscible components; free-volume additivity picture underlies it.
- **Derivation sketch:** empirical fit motivated by free-volume theory; Gordon–Taylor equation $T_g = (w_1T_{g1} + k w_2T_{g2})/(w_1 + kw_2)$ generalizes with interaction parameter $k$.
- **Domain of validity:** miscible blends, plasticized polymers, copolymers (with composition-weighted $T_g$ of blocks); fails for immiscible blends (single $T_g$ absent — two transitions observed).
- **Limiting cases:** pure components → own $T_g$; plasticizer ($T_{g2} \ll T_{g1}$) depresses $T_g$ strongly.
- **Common errors:** using mole fractions instead of weight fractions; applying to phase-separated systems; $T_g$ measurement-method dependence (DSC vs DMA differ by ~5–10 K).
- **Worked example:** PS ($T_g = 373$ K) + 10 wt% plasticizer with $T_{g2} = 200$ K: $1/T_g = 0.9/373 + 0.1/200$ → $T_g \approx 345$ K ≈ 72 °C (illustrative).
- **Related:** FORM-000085, FORM-000086.
- **References:** polymer textbooks; Fox 1956.

## FORM-000088 — Langmuir adsorption isotherm
- **Expression:** $\theta = \dfrac{Kp}{1 + Kp}$ or $\Gamma = \dfrac{\Gamma_{max}Kp}{1+Kp}$; linear Henry limit $\theta \approx Kp$ at low $p$ **[approximate — ideal monolayer, uniform sites, no interactions]**
- **Symbols/units:** $\theta$ fractional coverage (dimensionless); $\Gamma$ adsorbed amount (mol m⁻² or mol g⁻¹ — state basis); $\Gamma_{max}$ monolayer capacity; $K$ adsorption equilibrium constant ((Pa)⁻¹ or (mol L⁻¹)⁻¹ depending on $p$ convention); $p$ pressure (Pa) or $c$ concentration (mol L⁻¹).
- **Assumptions:** monolayer only; identical independent sites; adsorption enthalpy independent of coverage; ideal gas or dilute solution.
- **Derivation sketch:** equilibrium $A_{gas} + S \rightleftharpoons AS$ with $K = [AS]/([A][S])$; site balance $[S]_{tot} = [S] + [AS]$ → solve.
- **Domain of validity:** surface coverage estimation, catalyst characterization (BET builds on it), gas sensing.
- **Limiting cases:** $Kp \ll 1$ → linear (Henry); $Kp \gg 1$ → saturation $\theta \to 1$; $K \propto e^{-\Delta H_{ads}/RT}$ temperature dependence (exothermic → $K$ falls with $T$).
- **Common errors:** applying beyond monolayer (multilayer → BET); ignoring that real surfaces are heterogeneous (Temkin/Freundlich better); units of $K$ must match $p$ vs $c$.
- **Worked example:** CO on Pt at 300 K, $K = 10$ atm⁻¹ (illustrative): at $p = 0.1$ atm, $\theta = 1/(1+10) = 0.09$ — mostly empty; at 1 atm, $\theta = 0.91$.
- **Related:** FORM-000089, FORM-000090, FORM-000020.
- **References:** Adamson & Gast, *Physical Chemistry of Surfaces*.

## FORM-000089 — BET isotherm (multilayer)
- **Expression:** $\dfrac{p/p_0}{V(1 - p/p_0)} = \dfrac{1}{V_m c} + \dfrac{c-1}{V_m c}\dfrac{p}{p_0}$ (linear form for $p/p_0 < \sim 0.3$) with $c = \exp[(E_1 - E_L)/RT]$ **[approximate — extends Langmuir to multilayer; BET plot empirical-linear region]**
- **Symbols/units:** $p/p_0$ relative pressure (dimensionless); $V$ adsorbed volume (cm³ g⁻¹ STP or mol g⁻¹); $V_m$ monolayer capacity; $c$ BET constant (dimensionless, typically 50–300); $E_1$ first-layer, $E_L$ liquid-layer adsorption energies.
- **Assumptions:** multilayer adsorption with liquid-like layers beyond first; uniform surface; $p/p_0$ range 0.05–0.3 for valid linear fit.
- **Derivation sketch:** Langmuir-like first layer + unrestricted multilayer buildup; statistical derivation gives the linearized equation.
- **Domain of validity:** surface area measurement (BET area), pore characterization with BJH/Dollimore–Heal methods.
- **Limiting cases:** $p/p_0 \to 0$ → Langmuir-like monolayer; $c \gg 1$ typical; micropore filling violates BET assumptions (use Dubinin–Radushkevich instead).
- **Common errors:** fitting outside 0.05–0.3 range (curvature biases area); reporting "BET area" for microporous carbons where monolayer concept fails; forgetting outgassing pretreatment.
- **Worked example:** slope $s = (c-1)/(V_m c)$, intercept $i = 1/(V_m c)$ → $V_m = 1/(s+i)$; typical BET areas: activated carbon 500–1500 m² g⁻¹, silica gel ~300–800 m² g⁻¹ (approximate ranges).
- **Related:** FORM-000088, FORM-000090.
- **References:** Brunauer, Emmett & Teller 1938; surface characterization texts.

## FORM-000090 — Freundlich isotherm (empirical)
- **Expression:** $q = K_F c^{1/n}$ (or $\Gamma = K p^{1/n}$) **[empirical — no theoretical basis; fits heterogeneous surfaces and multilayer data]**
- **Symbols/units:** $q$ adsorbed amount (mol g⁻¹ or mg g⁻¹); $c$ or $p$ equilibrium concentration/pressure; $K_F$ Freundlich constant (units depend on $n$); $n$ heterogeneity exponent (dimensionless, typically 1–10; $1/n < 1$ common).
- **Assumptions:** exponentially distributed site energies / surface heterogeneity (one justification); valid over limited concentration range.
- **Derivation sketch:** integrate Langmuir isotherm over a distribution of adsorption energies → power law.
- **Domain of validity:** environmental adsorption (pesticides, dyes on soils/activated carbon), wastewater treatment design.
- **Limiting cases:** $n \to \infty$ → very heterogeneous; $n = 1$ → linear Henry-like; fails at very low and very high concentrations (must plateau or hit monolayer).
- **Common errors:** extrapolating beyond fitted range (Freundlich never saturates — unphysical at high $c$); treating $K_F$ as transferable across conditions.
- **Worked example:** atrazine on soil: $K_F \approx 1$–$10$ (L kg⁻¹)^{1/n}-type units, $1/n \approx 0.5$–0.9 (illustrative ranges; values system-specific — consult literature).
- **Related:** FORM-000088, FORM-000089.
- **References:** Adamson & Gast; environmental chemistry texts.

## FORM-000091 — Mark–Houwink equation (intrinsic viscosity)
- **Expression:** $[\eta] = K_{MH} M^a$ **[empirical — polymer–solvent specific; $K_{MH}, a$ tabulated per system]**
- **Symbols/units:** $[\eta]$ intrinsic viscosity (dL g⁻¹ or mL g⁻¹ — state units); $M$ molar mass (g mol⁻¹); $K_{MH}$ units carry the rest; $a$ exponent (dimensionless).
- **Assumptions:** dilute polymer solution; viscometry at finite dilution extrapolated to $c \to 0$.
- **Derivation sketch:** $[\eta] = \lim_{c\to0}(\eta_{sp}/c)$ where $\eta_{sp} = (\eta - \eta_0)/\eta_0$; scaling with coil size gives power law in $M$.
- **Domain of validity:** molecular-weight determination by dilute-solution viscometry; $a$ indicates solvent quality: $a \approx 0.5$ theta, $\approx 0.7$–0.8 good solvent, $\approx 1$ rod-like.
- **Limiting cases:** theta solvent → $a = 0.5$; rigid rod → $a \approx 1.8$? For rigid rods $[\eta] \propto M$ (a=1 in some conventions — check per-system); branched polymers deviate.
- **Common errors:** mixing units of $[\eta]$ (dL vs mL vs Pa s conventions); using wrong $K_{MH}$ for different solvent/temperature; forgetting concentration units in $\eta_{sp}/c$.
- **Worked example:** PS in THF at 25 °C: $K_{MH} \approx 1.1\times10^{-4}$ dL g⁻¹ (mol g⁻¹)$^{-a}$-type, $a \approx 0.72$ (approximate literature values — verify per source); $M = 10^5$ → $[\eta] \approx 0.46$ dL g⁻¹.
- **Related:** FORM-000085, FORM-000086.
- **References:** polymer characterization texts; literature compilations of $K_{MH},a$.

## FORM-000092 — Flory–Huggins interaction parameter
- **Expression:** $\dfrac{\Delta G_{mix}}{k_BT} = n_1\ln\phi_1 + n_2\ln\phi_2 + \chi n_1\phi_2$ (lattice model); $\chi = \dfrac{z\Delta w}{k_BT}$ where $\Delta w$ exchange energy **[approximate — mean-field lattice theory; fails near critical/concentrated regimes]**
- **Symbols/units:** $\Delta G_{mix}$ free energy of mixing (J); $n_i$ moles or sites of component $i$; $\phi_i$ volume fraction; $\chi$ Flory interaction parameter (dimensionless, $T$-dependent); $z$ coordination number (~6–12); $\Delta w$ exchange energy per contact (J).
- **Assumptions:** incompressible mixture; lattice sites randomly occupied; only nearest-neighbor interactions; mean-field (no correlations).
- **Derivation sketch:** count arrangements (combinatorial entropy) + pairwise contact energies → free energy expression.
- **Domain of validity:** polymer solutions, blends; predicts miscibility ($\chi < \chi_{crit} \approx 1/2 + 1/\sqrt{DP}$ for polymer–solvent) and phase diagrams.
- **Limiting cases:** $\chi < 0.5$ good solvent (expanded coil); $\chi = 0.5$ theta; $\chi > 0.5$ poor solvent (coil collapse, precipitation).
- **Common errors:** treating $\chi$ as universal constant (it is system- and $T$-specific); mean-field fails quantitatively near critical point (Ising-like fluctuations).
- **Worked example:** PS–cyclohexane theta temperature ≈ 307 K (34.5 °C, approximate literature); at theta, effective $\chi \approx 0.5$.
- **Related:** FORM-000086, FORM-000087, FORM-000091.
- **References:** Rubinstein & Colby; Flory 1942/1953.

## FORM-000093 — Laplace pressure and Young–Laplace equation
- **Expression:** $\Delta P = \gamma\left(\dfrac{1}{R_1} + \dfrac{1}{R_2}\right)$; sphere: $\Delta P = 2\gamma/R$; cylinder: $\Delta P = \gamma/R$ **[exact — mechanical equilibrium of curved interface]**
- **Symbols/units:** $\Delta P$ pressure difference across interface (Pa); $\gamma$ surface tension (N m⁻¹ = J m⁻²); $R_1, R_2$ principal radii of curvature (m); sign: higher pressure on concave side.
- **Assumptions:** static interface; uniform $\gamma$; continuum.
- **Derivation sketch:** force balance on curved surface element; work to expand area $dA$ against pressure $\Delta P\,dV$.
- **Domain of validity:** droplets, bubbles (note: soap bubble has two surfaces → $\Delta P = 4\gamma/R$), capillary rise, emulsions.
- **Limiting cases:** flat interface → $\Delta P = 0$; small droplets have huge $\Delta P$ → higher vapor pressure (Kelvin equation connects).
- **Common errors:** forgetting factor of 2 for soap films (two surfaces); sign confusion (pressure higher inside droplet); using diameter instead of radius.
- **Worked example:** water droplet $R = 1$ µm, $\gamma = 0.072$ N m⁻¹ (25 °C): $\Delta P = 2(0.072)/10^{-6} = 1.44\times10^5$ Pa ≈ 1.4 bar — significant for nanodroplets/emulsions.
- **Related:** FORM-000094, FORM-000095; colloid chemistry.
- **References:** Adamson & Gast; de Gennes.

## FORM-000094 — Young's equation and contact angle
- **Expression:** $\gamma_{sv} = \gamma_{sl} + \gamma_{lv}\cos\theta$ → $\cos\theta = \dfrac{\gamma_{sv}-\gamma_{sl}}{\gamma_{lv}}$ **[exact for ideal smooth homogeneous surface in equilibrium; apparent angles on rough surfaces need Wenzel/Cassie forms]**
- **Symbols/units:** $\gamma_{sv}, \gamma_{sl}, \gamma_{lv}$ interfacial tensions (N m⁻¹); $\theta$ equilibrium contact angle (degrees or rad).
- **Assumptions:** smooth, chemically homogeneous, rigid surface; three phases meet at contact line; equilibrium (no hysteresis).
- **Derivation sketch:** horizontal force balance along surface at contact line.
- **Domain of validity:** wettability, coatings, flotation, self-cleaning surfaces; Young angle is the ideal reference.
- **Limiting cases:** $\theta < 90°$ hydrophilic; $\theta > 90°$ hydrophobic; $\theta \to 180°$ superhydrophobic (requires roughness + low surface energy).
- **Common errors:** confusing advancing/receding angles with equilibrium $\theta$ (hysteresis); applying Young to rough surfaces directly (use Wenzel $\cos\theta^* = r\cos\theta$ or Cassie–Baxter $\cos\theta^* = f_1\cos\theta_1 + f_2\cos\theta_2$).
- **Worked example:** water on clean glass: $\theta \approx 0$–20° (hydrophilic); on PTFE: $\theta \approx 108°$ (hydrophobic, approximate literature values).
- **Related:** FORM-000093; Wenzel/Cassie in D058.
- **References:** Adamson & Gast; surface science texts.

## FORM-000095 — Gibbs adsorption equation
- **Expression:** $-d\gamma = \sum_i \Gamma_i\,d\mu_i$; for single surfactant at dilute limit: $\Gamma = -\dfrac{1}{RT}\dfrac{d\gamma}{d\ln c}$ **[exact thermodynamic relation; integrated forms approximate]**
- **Symbols/units:** $\gamma$ surface tension (N m⁻¹); $\Gamma_i$ surface excess concentration (mol m⁻²); $\mu_i$ chemical potential (J mol⁻¹); $c$ bulk concentration.
- **Assumptions:** equilibrium adsorption; Gibbs dividing surface; dilute solution ($\mu = \mu^\circ + RT\ln c$).
- **Derivation sketch:** combine surface excess definition with $dG = -SdT + VdP + \gamma dA + \sum \mu_i dn_i$ at const $T,P$.
- **Domain of validity:** surfactant adsorption at air–water and solid–liquid interfaces; determines $\Gamma_{max}$ and adsorption free energy.
- **Limiting cases:** no adsorption ($\Gamma = 0$) → $d\gamma = 0$; strong surfactant → $\gamma$ drops steeply then plateaus near CMC.
- **Common errors:** confusing surface excess $\Gamma$ with total adsorbed amount (differ by dividing-surface convention); applying dilute-solution form at high ionic strength/concentration.
- **Worked example:** SDS below CMC (~8 mM): slope $d\gamma/d\ln c \approx -10$ mN m⁻¹ per decade scale (illustrative) → $\Gamma \approx 10\times10^{-3}/(8.314\times298) \approx 4\times10^{-6}$ mol m⁻² → area/molecule $\approx 1/(\Gamma N_A) \approx 40$ Å² — consistent with SDS headgroup area scale.
- **Related:** FORM-000088 (Langmuir fit to $\Gamma$ vs $c$), FORM-000093.
- **References:** Adamson & Gast; surface thermodynamics texts.

## FORM-000096 — Surface tension temperature dependence and Eötvös rule
- **Expression:** $\gamma(V/V_0)^{2/3} = k(t_c - t)$ (Eötvös); practical $\gamma(T) \approx \gamma_0[1 - b(T - T_0)]$ **[empirical — linear-in-$T$ adequate over moderate ranges]**
- **Symbols/units:** $\gamma$ (N m⁻¹); $t, t_c$ temperature in Celsius and critical temperature; $V$ molar volume; $k$ Eötvös constant (system-specific, relates to $z$ and entropy).
- **Assumptions:** liquid range below $T_c$; Eötvös assumes corresponding-states scaling.
- **Derivation sketch:** surface entropy argument: $d\gamma/dT = -s_{surface}$ → approximately constant surface entropy.
- **Domain of validity:** pure liquids; fails near critical point where $\gamma \propto (1 - T/T_c)^{1.26}$ (empirical critical exponent).
- **Limiting cases:** $T \to T_c$ → $\gamma \to 0$; $T \to 0$ → maximum $\gamma$.
- **Common errors:** linear extrapolation to $T_c$ gives wrong $T_c$ estimate; confusing surface tension with surface energy (equal only at 0 K).
- **Worked example:** water $\gamma = 72.0$ mN m⁻¹ at 25 °C, $59.9$ at 50 °C (approximate literature) → slope ≈ −0.48 mN m⁻¹ K⁻¹.
- **Related:** FORM-000093.
- **References:** Adamson & Gast; physical chemistry texts.

## FORM-000097 — Micelle critical concentration and mass-action model
- **Expression:** closed-association model: $K = \dfrac{[M_n]}{[M_1]^n}$; mass balance $c = [M_1] + n[M_n]$; sharp transition at CMC when $n$ large **[approximate — ideal mass-action; real micelles polydisperse, CMC definition operational]**
- **Symbols/units:** $K$ equilibrium constant (units depend on $n$ convention); $[M_1]$ monomer concentration (mol L⁻¹); $[M_n]$ micelle concentration; $n$ aggregation number (dimensionless, e.g., SDS ~$n \approx 62$ approximate literature).
- **Assumptions:** single dominant micelle size; ideal solution; sharp monomer–micelle equilibrium.
- **Derivation sketch:** equilibrium between monomers and $n$-mer; solve mass balance → sharp rise in micelle fraction near CMC.
- **Domain of validity:** surfactant science; CMC marks onset of micellization (surface tension minimum, conductivity break, dye solubilization).
- **Limiting cases:** ionic strength screens headgroup repulsion → CMC decreases with salt; temperature can raise or lower CMC depending on headgroup hydration.
- **Common errors:** treating CMC as sharp thermodynamic constant (it is method-dependent by ~10–20 %); confusing aggregation number with degree of polymerization.
- **Worked example:** SDS CMC ≈ 8.2 mM in pure water at 25 °C (approximate literature value); adding 0.5 M NaCl drops CMC to ~1–2 mM scale (illustrative).
- **Related:** FORM-000095, FORM-000088.
- **References:** surfactant science texts (Rosen, *Surfactants and Interfacial Phenomena*).

## FORM-000098 — Osmotic pressure of polymer solutions (Flory–Huggins / van't Hoff limits)
- **Expression:** dilute: $\Pi = RT(c/M_n + A_2 c^2 + \cdots)$ (virial expansion); Flory–Huggins lattice: $\Pi = -\dfrac{RT}{V_1}\left[\ln(1-\phi_2) + \phi_2\left(1 - \dfrac{1}{x}\right) + \chi\phi_2^2\right]$ where $x = V_2/V_1$ **[virial exact-in-principle empirical coefficients; FH approximate mean-field]**
- **Symbols/units:** $\Pi$ osmotic pressure (Pa); $c$ polymer mass concentration (g mL⁻¹ or kg m⁻³ — state); $M_n$ number-average molar mass (g mol⁻¹); $A_2$ second virial coefficient (mol mL g⁻² or mol kg⁻¹ g⁻¹ — state units); $\phi_2$ polymer volume fraction; $V_1$ solvent molar volume (m³ mol⁻¹); $\chi$ interaction parameter; $x$ polymer/solvent molar-volume ratio.
- **Assumptions:** dilute virial: polymer coils noninteracting except pairwise; FH: incompressible lattice, mean-field.
- **Derivation sketch:** solvent chemical potential in solution vs pure → osmotic pressure via $\Pi V_1 = -RT\ln a_1$.
- **Domain of validity:** membrane osmometry, light-scattering-adjacent measurements, polymer solution thermodynamics; $A_2$ relates to solvent quality (zero at theta).
- **Limiting cases:** theta solvent → $A_2 \approx 0$; good solvent $A_2 > 0$; poor solvent $A_2 < 0$ (phase separation possible).
- **Common errors:** using $M_w$ where $M_n$ required (osmotic pressure counts molecules → $M_n$); neglecting $A_2$ at moderate concentrations; units of $A_2$ vary wildly across literature.
- **Worked example:** 1 g dL⁻¹ PS ($M_n = 10^5$) in theta solvent: $\Pi = RT(c/M_n) = 8.314 \times 298 \times (10\,\text{kg m}^{-3}/10^5)$? Careful units: $c/M_n$ in mol m⁻³: $c = 10$ kg m⁻³ = $10^4$ g m⁻³; $M_n = 10^5$ g mol⁻¹ → $c/M_n = 0.1$ mol m⁻³ → $\Pi = 8.314\times298\times0.1 = 248$ Pa. (illustrative)
- **Related:** FORM-000032 (dilute solute limit), FORM-000085, FORM-000092.
- **References:** Rubinstein & Colby; Flory.

## FORM-000099 — Protein folding stability (two-state ΔG)
- **Expression:** $K_{eq} = \dfrac{[U]}{[N]} = \exp\left(-\dfrac{\Delta G_{folding}}{RT}\right)$; $\Delta G_{folding} = \Delta H - T\Delta S$; near $T_m$, $\Delta G \approx 0$ and $\Delta G(T) \approx \Delta H_m(1 - T/T_m) + \Delta C_p[\cdots]$ **[exact thermodynamic form; ΔCp corrections approximate]**
- **Symbols/units:** $K_{eq}$ dimensionless; $[U],[N]$ unfolded/native concentrations (M); $\Delta G_{folding}$ (J mol⁻¹ or kcal mol⁻¹ — state!); $\Delta H_m, \Delta S_m$ at melting; $\Delta C_p$ heat-capacity change (J K⁻¹ mol⁻¹); $T_m$ midpoint temperature (K).
- **Assumptions:** two-state folding (single cooperative transition); equilibrium measurements (chemical/thermal denaturation).
- **Derivation sketch:** $\Delta G = -RT\ln K$ with $K$ from folded fraction; $T_m$ where $[U] = [N]$ → $\Delta G = 0$.
- **Domain of validity:** small single-domain proteins; fails for multi-state folders, intrinsically disordered proteins.
- **Limiting cases:** $\Delta C_p \approx 0$ → linear $\Delta G(T)$; stability maximum at intermediate $T$ when $\Delta C_p < 0$ (cold and heat denaturation).
- **Common errors:** assuming $\Delta G$ temperature-independent (it is not — $\Delta G = \Delta H - T\Delta S$); reporting $\Delta G$ at one $T$ as "stability" without conditions.
- **Worked example:** protein with $T_m = 350$ K, $\Delta H_m = 400$ kJ mol⁻¹: at 300 K, $\Delta G \approx 400(1 - 300/350) = 57$ kJ mol⁻¹ (if $\Delta C_p \approx 0$) → $K_{eq} = e^{-57000/(8.314\times300)} = e^{-22.8} \approx 1.3\times10^{-10}$ → essentially fully folded. (illustrative)
- **Related:** FORM-000020, FORM-000083; protein science in D031.
- **References:** Fersht, *Structure and Mechanism in Protein Science*.

## Cross-file notes
- Enzyme kinetics assumes Michaelis–Menten unless cooperativity/inhibition patterns indicate otherwise.
- Polymer molar-mass averages are measurement-dependent (SEC calibration vs absolute detection); always record method.
- Surface formulas use N m⁻¹ = J m⁻² interchangeably — dimensionally identical but state which is used.
- Archive complete at FORM-000099. Total records across files: 99.
