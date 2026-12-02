---
title: "Formula Archive — Gas Laws and Thermodynamics"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_gas_thermo.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Gas Laws and Thermodynamics
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_gas_thermo.md
- Agent: X (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000001 – FORM-000019
- Cross-references: D001, D002, D004, D056

Conventions for all records: expressions are LaTeX; units are SI unless noted;
each record is tagged **[exact]** (follows from definitions/first principles),
**[approximate]** (valid under stated assumptions), or **[empirical]** (fitted
form, coefficients system-dependent). Numeric constants used in worked
examples carry conditions.

---

## FORM-000001 — Ideal gas equation of state
- **Expression:** $PV = nRT$ **[approximate — exact only for a hypothetical ideal gas]**
- **Symbols/units:** $P$ pressure (Pa); $V$ volume (m³); $n$ amount of substance (mol); $R = 8.314462618\ldots$ J mol⁻¹ K⁻¹ (exact, SI 2019); $T$ thermodynamic temperature (K).
- **Assumptions:** point particles, no intermolecular forces, volume of molecules negligible vs. container; equivalently $Z \equiv PV/(nRT) = 1$.
- **Derivation sketch:** combine Boyle's and Charles's empirical laws, or derive from kinetic theory: $P = \tfrac{1}{3}nm\overline{c^2}/V$ with $\tfrac{1}{2}m\overline{c^2} = \tfrac{3}{2}k_BT$ gives $PV = Nk_BT = nRT$.
- **Domain of validity:** dilute gases at low pressure and/or high temperature; air at ambient conditions to ~0.1 %.
- **Limiting cases:** $P \to 0$ recovers ideality for any gas; high $P$ or low $T$ requires real-gas EOS.
- **Common errors:** using $R = 0.08206$ L atm mol⁻¹ K⁻¹ without unit conversion; mixing Celsius and Kelvin; forgetting $n$ is moles not molecules (use $k_B$ with $N$).
- **Worked example:** $n = 2.00$ mol N₂ at $T = 300$ K in $V = 0.0500$ m³: $P = nRT/V = 2(8.314)(300)/0.05 = 9.98\times10^4$ Pa ≈ 0.986 atm.
- **Related:** FORM-000004 (van der Waals), FORM-000007 (compressibility), FORM-000010 (kinetic-theory pressure).
- **References:** Atkins & de Paula, *Physical Chemistry* (ideal-gas chapter); CODATA 2018 for $R$.

## FORM-000002 — Boyle's law / Charles's law / Gay-Lussac's law
- **Expression:** $PV = \text{const}$ (isothermal); $V/T = \text{const}$; $P/T = \text{const}$ (isochoric) **[approximate — special cases of FORM-000001]**
- **Symbols/units:** as FORM-000001.
- **Assumptions:** fixed amount of ideal gas; Charles requires absolute temperature.
- **Derivation sketch:** direct specializations of $PV = nRT$ holding one variable fixed.
- **Domain of validity:** same as ideal gas; historically established for air/N₂ at modest conditions.
- **Limiting cases:** at high pressure or near condensation, all three fail qualitatively.
- **Common errors:** extrapolating $V \to 0$ at $T = 0\,°$C — Charles's law predicts zero volume at 0 K only for an ideal gas; real gases liquefy first.
- **Worked example:** gas at $P_1 = 1.00$ atm, $V_1 = 2.00$ L compressed isothermally to $V_2 = 0.500$ L → $P_2 = P_1V_1/V_2 = 4.00$ atm.
- **Related:** FORM-000001; FORM-000006 (Graham's law, kinetic-theory consequence).
- **References:** standard physical chemistry texts; original Boyle 1662, Charles ~1787.

## FORM-000003 — Avogadro's law and molar volume
- **Expression:** $V/n = \text{const}$ at fixed $P,T$; $V_m \equiv V/n = RT/P$; at STP (273.15 K, 10⁵ Pa) $V_m = 22.711$ L mol⁻¹ **[exact given ideal gas]**
- **Symbols/units:** $V_m$ molar volume (m³ mol⁻¹ or L mol⁻¹).
- **Assumptions:** ideal gas; equal $P,T$.
- **Derivation sketch:** from FORM-000001 with $P,T$ fixed.
- **Domain of validity:** dilute gases. Note IUPAC STP is now 10⁵ Pa (not 1 atm) — a frequent source of the 22.4 vs 22.7 L discrepancy.
- **Limiting cases:** real gases deviate at high $P$ (attractive forces) — e.g., CO₂ at 1 atm/273 K is ~2 % off.
- **Common errors:** using legacy STP (1 atm, 273.15 K → 22.414 L mol⁻¹) in IUPAC contexts; equating "molar volume" of solids/liquids with gas value.
- **Worked example:** $V_m$ of He at 1 atm, 298 K: $RT/P = 8.314(298)/101325 = 0.02445$ m³ mol⁻¹ = 24.45 L mol⁻¹.
- **Related:** FORM-000001, FORM-000009 (Dalton).
- **References:** IUPAC Green Book; Atkins.

## FORM-000004 — van der Waals equation of state
- **Expression:** $\left(P + \dfrac{a n^2}{V^2}\right)(V - nb) = nRT$ **[approximate — cubic EOS]**
- **Symbols/units:** $a$ (Pa m⁶ mol⁻²) measures attractive forces; $b$ (m³ mol⁻¹) excludes volume; other symbols as FORM-000001.
- **Assumptions:** molecules are hard spheres of excluded volume $b$ with mean-field attraction $a$; uniform attraction throughout gas.
- **Derivation sketch:** mean-field correction: attraction lowers pressure by $an^2/V^2$; finite molecular volume reduces free volume to $V - nb$.
- **Domain of validity:** moderately nonideal gases; works to ~10–20 % up to a few tens of bar away from critical point; fails near critical and for strongly polar/associating fluids.
- **Limiting cases:** $a,b \to 0$ → ideal gas; low density ($V \gg nb$) → $P \approx nRT/(V-nb) - an^2/V^2$ (virial truncated at second order).
- **Common errors:** using molar $V_m$: then write $(P + a/V_m^2)(V_m - b) = RT$ — mixing $n$-based and molar forms is the classic mistake.
- **Worked example:** 1 mol CO₂ ($a = 0.364$ Pa m⁶ mol⁻², $b = 4.27\times10^{-5}$ m³ mol⁻¹) at 300 K, $V = 0.03$ m³: $P = RT/(V-b) - a/V^2 = 249.4/0.02996 - 0.404 \approx 8.32$ kPa vs. ideal 8.31 kPa (nearly ideal here; check near-critical cases for visible deviation).
- **Related:** FORM-000007, FORM-000008, FORM-000019 (Clausius-Clapeyron).
- **References:** van der Waals 1873; constants tabulated in Reid, Prausnitz & Poling, *The Properties of Gases and Liquids*.

## FORM-000005 — Compressibility factor and virial expansion
- **Expression:** $Z \equiv \dfrac{PV}{nRT} = 1 + \dfrac{B(T)}{V_m} + \dfrac{C(T)}{V_m^2} + \cdots$ **[exact definition; expansion converges only at low density]**
- **Symbols/units:** $Z$ dimensionless; $B$ second virial coefficient (m³ mol⁻¹); $C$ third (m⁶ mol⁻²); $V_m$ molar volume.
- **Assumptions:** series in density; $B(T)$ embodies pair interactions (repulsive core + attractive tail), $C$ three-body terms.
- **Derivation sketch:** cluster expansion of the partition function / Mayer $f$-functions (statistical mechanics).
- **Domain of validity:** gas phase below ~tens of bar; $B(T)$ measurable by $PVT$, Joule–Thomson, or acoustic methods.
- **Limiting cases:** $V_m \to \infty$ → $Z \to 1$; Boyle temperature $T_B$ where $B = 0$ (N₂ ≈ 327 K, CO₂ ≈ 1100 K (unverified exact value varies by source)); below $T_B$, $Z < 1$ at moderate density.
- **Common errors:** quoting $B$ in wrong units; assuming $Z > 1$ always means repulsion-dominated (true only at high $T$ or high density).
- **Worked example:** for Ar at 300 K, $B \approx -0.016$ m³ mol⁻¹ (approximate literature value); at $V_m = 0.1$ m³ mol⁻¹: $Z = 1 - 0.16 = 0.84$.
- **Related:** FORM-000004 (vdW gives $B = b - a/RT$), FORM-000006.
- **References:** Hirschfelder, Curtiss & Bird; Dymond & Smith, *The Virial Coefficients of Pure Gases and Mixtures*.

## FORM-000006 — Graham's law of effusion
- **Expression:** $\dfrac{r_1}{r_2} = \sqrt{\dfrac{M_2}{M_1}}$ for rates $r$ of effusion through a small orifice **[approximate — kinetic-theory derivation]**
- **Symbols/units:** $r$ molar or molecular effusion rate; $M$ molar mass (kg mol⁻¹) or molecular mass — ratio is unit-consistent either way.
- **Assumptions:** molecular flow (orifice smaller than mean free path), no intermolecular collisions during transit, Maxwell–Boltzmann speeds.
- **Derivation sketch:** effusion rate $\propto$ mean speed $\bar{c} = \sqrt{8RT/(\pi M)}$ times impingement flux; ratio eliminates constants.
- **Domain of validity:** Knudsen regime; isotopic separation (U-235 enrichment) exploits tiny mass differences.
- **Limiting cases:** viscous (hydrodynamic) flow through larger pores → Graham's law fails completely; diffusion (not effusion) of gases through porous media follows different scaling.
- **Common errors:** applying to diffusion through a membrane (that's Fick's-law territory); confusing effusion with osmosis.
- **Worked example:** H₂ ($M = 2.016$) vs N₂ ($28.014$): $r_{H_2}/r_{N_2} = \sqrt{28.014/2.016} = 3.73$.
- **Related:** FORM-000010, FORM-000011; Fick's laws in formulas_analytical_transport.md.
- **References:** kinetic theory texts; enrichment literature.

## FORM-000007 — Pressure from kinetic theory
- **Expression:** $P = \dfrac{1}{3}\,\dfrac{N m \overline{c^2}}{V} = \dfrac{1}{3}\rho\,\overline{c^2}$ **[exact within classical kinetic theory]**
- **Symbols/units:** $N$ molecules; $m$ molecular mass (kg); $\overline{c^2}$ mean-square speed (m² s⁻²); $\rho$ mass density (kg m⁻³); $P$ in Pa.
- **Assumptions:** classical point particles, elastic collisions with walls, isotropic velocities.
- **Derivation sketch:** momentum transfer per wall collision $2m v_x$; flux of molecules onto wall integrated over Maxwell distribution gives factor 1/3.
- **Domain of validity:** dilute classical gas; quantum gases require Fermi/Bose statistics (e.g., ³He/⁴He at low T).
- **Limiting cases:** combining with $\overline{\varepsilon} = \tfrac{3}{2}k_BT$ yields FORM-000001; diatomic gases need rotational energy added to $\overline{\varepsilon}$ but $P$ relation to $T$ unchanged.
- **Common errors:** forgetting that $\overline{c^2} \neq \bar{c}^2$; confusing mean speed, rms speed, and most-probable speed.
- **Worked example:** air at 300 K, 1 atm: $\rho \approx 1.18$ kg m⁻³, $\bar{c} \approx 470$ m s⁻¹ → $P = \tfrac{1}{3}(1.18)(470^2) \approx 8.7\times10^4$ Pa (rms slightly higher; consistent order).
- **Related:** FORM-000001, FORM-000010–000012.
- **References:** Reif, *Fundamentals of Statistical and Thermal Physics*.

## FORM-000008 — Joule–Thomson coefficient
- **Expression:** $\mu_{JT} \equiv \left(\dfrac{\partial T}{\partial P}\right)_H$ **[exact thermodynamic definition; sign and magnitude EOS-dependent]**
- **Symbols/units:** $\mu_{JT}$ in K Pa⁻¹ (or K atm⁻¹); $H$ enthalpy.
- **Assumptions:** throttling process: steady flow, adiabatic, no work → $H$ constant.
- **Derivation sketch:** from $dH = C_P\,dT + [V - T(\partial V/\partial T)_P]dP = 0$ → $\mu_{JT} = (1/C_P)[T(\partial V/\partial T)_P - V]/C_P$ form: $\mu_{JT} = \frac{1}{C_P}\left[T\left(\frac{\partial V}{\partial T}\right)_P - V\right]$.
- **Domain of validity:** real gases; cooling/heating on expansion through porous plug or valve.
- **Limiting cases:** ideal gas $\mu_{JT} = 0$; inversion temperature separates cooling ($\mu > 0$) from heating regions — critical for gas liquefaction (Linde process).
- **Common errors:** assuming expansion always cools (real gas above inversion T heats); confusing with adiabatic free expansion of ideal gas ($\Delta T = 0$).
- **Worked example:** N₂ at 300 K, 1 atm has $\mu_{JT} \approx +0.19$ K atm⁻¹ (approximate literature value) → throttling 100 atm → 1 atm cools roughly tens of K (nonlinear in practice).
- **Related:** FORM-000004, FORM-000005; liquefaction in D002.
- **References:** standard thermodynamics texts.

## FORM-000009 — Dalton's law of partial pressures
- **Expression:** $P_{\text{tot}} = \sum_i p_i$, with $p_i = y_i P_{\text{tot}} = \dfrac{n_i}{n_{\text{tot}}}RT/V$ **[exact for ideal-gas mixtures; approximate for real mixtures at low pressure]**
- **Symbols/units:** $p_i$ partial pressure (Pa); $y_i$ mole fraction (dimensionless).
- **Assumptions:** each component behaves ideally and independently.
- **Derivation sketch:** each species contributes its own kinetic-theory momentum flux; pressures add linearly.
- **Domain of validity:** gas mixtures at low pressure; fails for associating mixtures (e.g., HF oligomers) and near condensation.
- **Limiting cases:** pure component → $p_i = P$; equimolar binary → $y_i = 0.5$.
- **Common errors:** using mass fraction instead of mole fraction; applying to non-ideal mixtures without fugacity correction ($f_i = \phi_i y_i P$).
- **Worked example:** dry air ≈ 78.08 % N₂, 20.95 % O₂, 0.93 % Ar, 0.04 % CO₂ by moles at 1 atm → $p_{O_2} = 0.2095$ atm = 21.2 kPa.
- **Related:** FORM-000001; fugacity in electrochem/thermo treatises.
- **References:** Atkins; standard texts.

## FORM-000010 — Mean free path
- **Expression:** $\lambda = \dfrac{1}{\sqrt{2}\,\pi d^2 n}$ where $n = N/V$ number density **[approximate — hard-sphere model]**
- **Symbols/units:** $\lambda$ (m); $d$ collision diameter (m); $n$ (m⁻³). Equivalent form $\lambda = k_BT/(\sqrt{2}\pi d^2 P)$.
- **Assumptions:** hard-sphere molecules, random motion; $\sqrt{2}$ accounts for relative motion of both partners.
- **Derivation sketch:** mean distance traveled between collisions from flux $\times$ collision cross-section $\sigma = \pi d^2$.
- **Domain of validity:** dilute gas; $\lambda$ determines Knudsen vs continuum regime ($\text{Kn} = \lambda/L$).
- **Limiting cases:** $P \to 0$ → $\lambda \to \infty$ (molecular flow); dense liquid → mean free path concept breaks down.
- **Common errors:** omitting $\sqrt{2}$; confusing with intermolecular spacing.
- **Worked example:** air at 298 K, 1 atm, $d \approx 3.7\times10^{-10}$ m → $\lambda \approx 68$ nm (order-of-magnitude result; (unverified) precise value depends on chosen $d$).
- **Related:** FORM-000006, FORM-000007; Knudsen number.
- **References:** Reif; kinetic theory texts.

## FORM-000011 — Maxwell–Boltzmann speed distribution
- **Expression:** $f(c) = 4\pi\left(\dfrac{m}{2\pi k_BT}\right)^{3/2} c^2 \exp\left(-\dfrac{mc^2}{2k_BT}\right)$ **[exact within classical statistical mechanics]**
- **Symbols/units:** $f(c)$ probability density (s m⁻¹); $c$ speed (m s⁻¹); $m$ molecular mass; $k_B = 1.380649\times10^{-23}$ J K⁻¹ (exact).
- **Assumptions:** classical distinguishable particles, no interactions; 3D translational motion only.
- **Derivation sketch:** Boltzmann factor $e^{-\varepsilon/kT}$ times phase-space volume $4\pi c^2 dc$.
- **Domain of validity:** classical gases; fails for light gases at cryogenic T (H₂, He below ~100 K need quantum statistics).
- **Limiting cases / characteristic speeds:** most probable $c^* = \sqrt{2k_BT/m}$; mean $\bar{c} = \sqrt{8k_BT/(\pi m)}$; rms $c_{rms} = \sqrt{3k_BT/m}$; ordering $c^* < \bar{c} < c_{rms}$.
- **Common errors:** confusing the three speeds; forgetting the distribution is over speeds, not velocity components.
- **Worked example:** N₂ at 300 K: $c_{rms} = \sqrt{3(1.38\times10^{-23})(300)/(4.65\times10^{-26})} \approx 517$ m s⁻¹; $\bar{c} \approx 475$ m s⁻¹.
- **Related:** FORM-000006, FORM-000007, FORM-000010.
- **References:** Reif; standard texts.

## FORM-000012 — Internal energy and enthalpy of ideal gas
- **Expression:** $U = U(T)$ only; $H = U + PV = U + nRT$ → $(\partial H/\partial P)_T = 0$ **[exact for ideal gas]**
- **Symbols/units:** $U$ internal energy (J); $H$ enthalpy (J); $C_V = (\partial U/\partial T)_V$, $C_P = (\partial H/\partial T)_P$ (J K⁻¹).
- **Assumptions:** no intermolecular potential energy; only translational/rotational/vibrational contributions.
- **Derivation sketch:** equipartition: monatomic $U = \tfrac{3}{2}nRT$; linear rigid rotor adds $nRT$; vibrations add per-mode $nRT$ (classical) — quantum corrections at low T.
- **Domain of validity:** ideal gas; relation $C_P - C_V = nR$ (Mayer's relation) exact for ideal gas.
- **Limiting cases:** monatomic gas $C_V = \tfrac{3}{2}R$, $C_P = \tfrac{5}{2}R$, $\gamma = C_P/C_V = 5/3$; diatomic (room T) $\gamma = 7/5 = 1.4$.
- **Common errors:** assuming $C_P = C_V$; forgetting $\gamma$ enters adiabatic relations $PV^\gamma = \text{const}$, $TV^{\gamma-1} = \text{const}$.
- **Worked example:** adiabatic compression of air ($\gamma = 1.4$) from $V_1 = 1$ L to $V_2 = 0.5$ L: $T_2 = T_1(V_1/V_2)^{\gamma-1} = 300(2)^{0.4} \approx 396$ K.
- **Related:** FORM-000001, FORM-000008; first law in D004.
- **References:** Atkins; standard texts.

## FORM-000013 — Gibbs, Helmholtz, and enthalpy defining relations
- **Expression:** $G = H - TS$; $A = U - TS$; $H = U + PV$; total differentials $dG = -SdT + VdP + \sum_i \mu_i dn_i$, $dA = -SdT - PdV + \sum_i\mu_i dn_i$, $dH = TdS + VdP + \sum_i\mu_i dn_i$ **[exact — thermodynamic definitions]**
- **Symbols/units:** $G$ Gibbs energy, $A$ Helmholtz energy, $H$ enthalpy, $S$ entropy, $T$ (K), $P$ (Pa), $V$ (m³), $\mu_i$ chemical potential (J mol⁻¹), $n_i$ (mol).
- **Assumptions:** closed/simple compressible system; $P$–$V$ work only.
- **Derivation sketch:** Legendre transforms of $U(S,V)$; each potential trades one natural variable for its conjugate.
- **Domain of validity:** universal equilibrium thermodynamics; $G$ minimized at const $T,P$ — the workhorse of chemical equilibrium.
- **Limiting cases:** at constant $T,V$ minimize $A$; constant $S,P$ minimize enthalpy (rarely used); isolated system maximize $S$.
- **Common errors:** treating $G$ as "free energy available for any work" (only non-expansion work at const $T,P$); dropping the $\sum \mu_i dn_i$ term in open systems.
- **Worked example:** spontaneity check for isothermal expansion of ideal gas: $\Delta G = nRT\ln(V_2/V_1)$; doubling volume of 1 mol at 298 K → $\Delta G = 8.314(298)\ln 2 = +1.72$ kJ mol⁻¹ (non-spontaneous as written; reverse spontaneous).
- **Related:** FORM-000014–000016; equilibrium constants in formulas_equilibrium_kinetics.md.
- **References:** Callen, *Thermodynamics and an Introduction to Thermostatistics*.

## FORM-000014 — Maxwell relations
- **Expression:** $\left(\dfrac{\partial T}{\partial V}\right)_S = -\left(\dfrac{\partial P}{\partial S}\right)_V$; $\left(\dfrac{\partial T}{\partial P}\right)_S = \left(\dfrac{\partial V}{\partial S}\right)_P$; $\left(\dfrac{\partial S}{\partial V}\right)_T = \left(\dfrac{\partial P}{\partial T}\right)_V$; $\left(\dfrac{\partial S}{\partial P}\right)_T = -\left(\dfrac{\partial V}{\partial T}\right)_P$ **[exact — equality of mixed partials of thermodynamic potentials]**
- **Symbols/units:** all terms dimensionally consistent (e.g., Pa K⁻¹, m³ K⁻¹).
- **Assumptions:** state functions exist (exact differentials); simple compressible system.
- **Derivation sketch:** $dG$, $dA$, $dH$, $dU$ are exact → mixed second derivatives commute; equate them.
- **Domain of validity:** all equilibrium thermodynamics; key for converting unmeasurable derivatives (e.g., $(\partial S/\partial V)_T$) into measurable ones.
- **Limiting cases:** for ideal gas, $(\partial P/\partial T)_V = nR/V$ → $(\partial S/\partial V)_T = nR/V$ → integrate to Sackur–Tetrode.
- **Common errors:** mixing subscripts; using these outside equilibrium (irreversible processes have no state functions).
- **Worked example:** for ideal gas, $(\partial S/\partial P)_T = -nR/P$ → $S(T,P) = S_0 - nR\ln(P/P_0)$ at fixed T.
- **Related:** FORM-000013, FORM-000016.
- **References:** Callen; standard texts.

## FORM-000015 — Thermodynamic equation of state (generalized)
- **Expression:** $\left(\dfrac{\partial U}{\partial V}\right)_T = T\left(\dfrac{\partial P}{\partial T}\right)_V - P$ **[exact]**
- **Symbols/units:** internal-energy pressure derivative (J m⁻³ = Pa); RHS terms in Pa.
- **Assumptions:** single-component simple compressible system at equilibrium.
- **Derivation sketch:** from $dU = TdS - PdV$ and Maxwell relation $(\partial S/\partial V)_T = (\partial P/\partial T)_V$.
- **Domain of validity:** any fluid with a known EOS; essential for residual/internal energy and departure functions.
- **Limiting cases:** ideal gas $(\partial U/\partial V)_T = 0$; vdW gas gives $(\partial U/\partial V)_T = -a/V_m^2$ (attractive energy density).
- **Common errors:** confusing $(\partial U/\partial V)_T$ with $-P$ (they differ by the thermal-pressure term).
- **Worked example:** vdW gas: $(\partial U/\partial V)_T = -a/V_m^2$; for CO₂ at $V_m = 0.05$ m³ mol⁻¹ → $-0.364/0.0025 = -146$ kJ m⁻³ contribution scale — illustrates cohesive energy density.
- **Related:** FORM-000004, FORM-000014.
- **References:** standard texts (Smith, Van Ness & Abbott).

## FORM-000016 — Clapeyron equation
- **Expression:** $\dfrac{dP}{dT} = \dfrac{\Delta S}{\Delta V} = \dfrac{\Delta H_{\text{tr}}}{T\,\Delta V_{\text{tr}}}$ **[exact along a first-order phase boundary]**
- **Symbols/units:** slope of coexistence curve (Pa K⁻¹); $\Delta H_{\text{tr}}$ latent heat (J mol⁻¹); $\Delta V_{\text{tr}}$ molar volume change (m³ mol⁻¹); $T$ (K).
- **Assumptions:** two phases in equilibrium; transition reversible; single component or fixed composition.
- **Derivation sketch:** $dG_\alpha = dG_\beta$ along boundary → $-S_\alpha dT + V_\alpha dP = -S_\beta dT + V_\beta dP$ → rearrange.
- **Domain of validity:** any first-order boundary (fusion, vaporization, solid–solid); breaks at critical point where $\Delta V, \Delta H \to 0$.
- **Limiting cases:** sublimation line of CO₂ is steep ($\Delta V$ large); ice–water line has negative slope because $V_{ice} > V_{water}$ → $\Delta V_{fus} < 0$.
- **Common errors:** applying to second-order transitions (no latent heat); forgetting sign conventions.
- **Worked example:** water at 273.15 K: $\Delta H_{fus} = 6.01$ kJ mol⁻¹, $\Delta V_{fus} = -1.63\times10^{-6}$ m³ mol⁻¹ → $dP/dT = 6010/(273.15 \times -1.63\times10^{-6}) \approx -1.35\times10^7$ Pa K⁻¹ ≈ −13.5 MPa K⁻¹, consistent with −0.0074 K atm⁻¹ melting-point depression.
- **Related:** FORM-000019 (Clausius–Clapeyron), FORM-000017.
- **References:** Callen; standard texts.

## FORM-000017 — Kirchhoff's law
- **Expression:** $\dfrac{d\Delta_r H}{dT} = \Delta_r C_P$; integrated: $\Delta_r H(T_2) = \Delta_r H(T_1) + \int_{T_1}^{T_2}\Delta_r C_P\,dT$ **[exact]**
- **Symbols/units:** $\Delta_r C_P = \sum \nu_i C_{P,i}$ (J K⁻¹); $\Delta_r H$ (J mol⁻¹ or J).
- **Assumptions:** $C_P$ values known over range; no phase transitions crossed without adjusting $\Delta H$ for them.
- **Derivation sketch:** $H$ is a state function; $dH = C_P dT$ at const $P$; difference of reactants/products.
- **Domain of validity:** any reaction; standard for correcting calorimetric data (e.g., bomb calorimetry at constant V uses $\Delta U$ and $\Delta C_V$ analog).
- **Limiting cases:** if $\Delta C_P = 0$ (rare) $\Delta H$ temperature-independent; often approximated $\Delta C_P \approx 0$ over narrow ranges.
- **Common errors:** using $C_V$ instead of $C_P$ for solution/solution-phase reactions at constant pressure; ignoring phase changes within interval.
- **Worked example:** estimate $\Delta H$ of a reaction at 400 K given $\Delta H_{298} = -100$ kJ mol⁻¹ and $\Delta C_P \approx +10$ J K⁻¹ mol⁻¹ (assumed constant): $\Delta H_{400} = -100 + 10(400-298)/1000 = -99.0$ kJ mol⁻¹.
- **Related:** FORM-000013, Hess's law (reaction archive).
- **References:** standard texts.

## FORM-000018 — Hess's law (statement as working equation)
- **Expression:** $\Delta_r H = \sum_i \nu_i \Delta_f H_i$ (elements in standard state have $\Delta_f H = 0$ by definition) **[exact — consequence of $H$ being a state function]**
- **Symbols/units:** $\Delta_f H_i$ standard enthalpy of formation (J mol⁻¹); $\nu_i$ stoichiometric coefficients (positive products, negative reactants).
- **Assumptions:** all species at same standard state (usually 1 bar, specified T); elements in reference states.
- **Derivation sketch:** construct Hess cycle: reactants → elements → products; enthalpy is path-independent.
- **Domain of validity:** standard enthalpies of any reaction at a defined T; analogous Hess laws hold for $G$, $U$, $S$ (with care for entropy of mixing).
- **Limiting cases:** combustion of graphite vs diamond differ only through different $\Delta_f H$ of the allotropes.
- **Common errors:** using non-standard-state enthalpies; forgetting that $\Delta_f H$ depends on the chosen elemental reference states.
- **Worked example:** $\Delta_c H$ of methane: $\mathrm{CH_4 + 2O_2 \to CO_2 + 2H_2O(l)}$ → $[-393.5 + 2(-285.8)] - [-74.8 + 0] = -890.3$ kJ mol⁻¹ (standard values at 298.15 K).
- **Related:** FORM-000013, FORM-000017.
- **References:** standard texts; NIST Chemistry WebBook / Chase NIST-JANAF tables for values.

## FORM-000019 — Clausius–Clapeyron equation
- **Expression:** $\ln\dfrac{P_2}{P_1} = -\dfrac{\Delta_{vap}H}{R}\left(\dfrac{1}{T_2} - \dfrac{1}{T_1}\right)$, assuming $\Delta H_{vap}$ constant and $V_{gas} \gg V_{liq}$ **[approximate — integrated Clapeyron]**
- **Symbols/units:** $P$ vapor pressure (Pa or consistent units); $\Delta_{vap}H$ molar enthalpy of vaporization (J mol⁻¹); $T$ (K).
- **Assumptions:** ideal vapor, negligible liquid volume, constant $\Delta H_{vap}$ over the interval.
- **Derivation sketch:** start from FORM-000016; set $\Delta V \approx V_{gas} = RT/P$; integrate $d\ln P/dT = \Delta H_{vap}/(RT^2)$.
- **Domain of validity:** vapor-pressure curves away from the critical point; good to ~10–20 K spans.
- **Limiting cases:** near critical point fails ($\Delta H_{vap} \to 0$ anyway); for sublimation use $\Delta_{sub}H$.
- **Common errors:** using $\log_{10}$ with the $R$ form (must use $\ln$ or adjust constant to 2.303R); mixing units for $P$ inconsistently (ratio makes units cancel — only the ratio matters).
- **Worked example:** water: $\Delta H_{vap} = 44.0$ kJ mol⁻¹ at 373 K; estimate $P$ at 363 K given $P(373) = 1$ atm: $\ln(P_2/1) = -(44000/8.314)(1/363 - 1/373) = -0.389$ → $P_2 \approx 0.68$ atm (experimental ≈ 0.68 atm; good).
- **Related:** FORM-000016; vapor-pressure data in constants archive.
- **References:** standard texts.

## Cross-file notes
- Dimensional analysis: every expression above is dimensionally consistent in SI; worked examples state units explicitly.
- Constants used ($R$, $k_B$) are exact SI-defined; $a,b$ values are species-dependent and flagged where approximate.
- Boundary coverage: equilibrium/kinetic formulas continue in formulas_equilibrium_kinetics.md; transport/analytical formulas in formulas_analytical_transport.md.
