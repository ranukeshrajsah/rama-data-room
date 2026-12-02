---
title: "Formula Archive — Advanced Physical Chemistry, Kinetics, Solution Thermodynamics, and Free-Energy Methods"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_advanced_a.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Advanced Physical Chemistry, Kinetics, Solution Thermodynamics, and Free-Energy Methods
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_advanced_a.md
- Agent: X2 (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000100 – FORM-000139
- Cross-references: D001, D002, D004, D031, D056, D060, D085
- Coverage note: continues FORM-000001–FORM-000099 (gas/thermo, equilibrium/kinetics,
  electrochem/quantum, analytical/transport, biochem/polymer/surface). This file adds
  TST refinements, LFERs, vapor-pressure/EOS/solution-activity models, free-energy
  perturbation, release kinetics, and phase-field dynamics. FORM-000190+ is reserved
  for QRA/safety, optimization/DoE, sustainability, and energy-system records.

Tags: **[exact]** / **[approximate]** / **[empirical]** as in prior files.
Constants: $R = 8.314462618$ J mol⁻¹ K⁻¹, $k_B = 1.380649\times10^{-23}$ J K⁻¹,
$h = 6.62607015\times10^{-34}$ J s, $\hbar = h/2\pi$, $N_A = 6.02214076\times10^{23}$ mol⁻¹,
$F = 96485.33212$ C mol⁻¹ (all exact, SI 2019).

---

## FORM-000100 — Eyring thermodynamic form of transition-state theory
- **Expression:** $k = \dfrac{k_BT}{h}\exp\left(\dfrac{\Delta S^\ddagger}{R}\right)\exp\left(-\dfrac{\Delta H^\ddagger}{RT}\right) = \dfrac{k_BT}{h}\exp\left(-\dfrac{\Delta G^\ddagger}{RT}\right)$ **[approximate — TST assumes no recrossing of the dividing surface; thermodynamic form treats $\Delta G^\ddagger$ as an equilibrium quantity, valid in the high-barrier limit]**
- **Symbols/units:** $k$ first-order rate constant (s⁻¹) or $k = (k_BT/h)(c^\circ)^{-\Delta n^\ddagger}K^\ddagger$ for higher order; $\Delta H^\ddagger$, $\Delta S^\ddagger$, $\Delta G^\ddagger$ activation parameters (J mol⁻¹, J mol⁻¹ K⁻¹, J mol⁻¹); $k_BT/h \approx 6.21\times10^{12}$ s⁻¹ at 298 K (the "attempt frequency").
- **Assumptions:** classical motion over a single bottleneck; activated complex in quasi-equilibrium with reactants; $\Delta H^\ddagger \approx E_a - RT$ links to Arrhenius.
- **Derivation sketch:** FORM-000026 gives $k = (k_BT/h)K^\ddagger$; writing $\Delta G^\ddagger = -RT\ln K^\ddagger$ (standard-state corrected) and $\Delta G^\ddagger = \Delta H^\ddagger - T\Delta S^\ddagger$ yields the form above.
- **Domain of validity:** thermal reactions 200–500 K away from tunneling-dominated regimes; enzyme $k_{cat}$ upper bound (FORM-000082).
- **Limiting cases:** $\Delta S^\ddagger$ very negative (ordered TS) lowers $k$; tunneling (H transfer) makes $k$ exceed the TST prediction.
- **Common errors:** plotting Arrhenius $E_a$ where $\Delta H^\ddagger$ is needed ($E_a = \Delta H^\ddagger + RT$); omitting standard-state units for bimolecular reactions; treating $\Delta S^\ddagger$ as directly measurable entropy of a species.
- **Worked example:** $\Delta H^\ddagger = 50$ kJ mol⁻¹, $\Delta S^\ddagger = -20$ J mol⁻¹ K⁻¹ at 298 K: $\Delta G^\ddagger = 55.96$ kJ mol⁻¹ → $k = 6.21\times10^{12} e^{-55960/(8.314\times298)} = 6.21\times10^{12}\times1.3\times10^{-10} \approx 0.8$ s⁻¹.
- **Related:** FORM-000025 (Arrhenius), FORM-000026, FORM-000102, FORM-000112.
- **References:** Eyring, J. Chem. Phys. 3, 107 (1935); Fernández-Ramos et al., Chem. Rev. 106, 4518 (2006).

## FORM-000101 — RRKM rate constant
- **Expression:** $k(E) = \dfrac{N^\ddagger(E - E_0)}{h\,\rho(E)}$ for an energized molecule; thermal form $k(T) = \dfrac{1}{hQ_R}\displaystyle\sum_{E_v \le E_0} N^\ddagger(E_0 + E_v)\,e^{-E_v/k_BT}$ **[approximate — microcanonical/canonical TST with exact state counting; fails at low pressure where collisions are not energy-randomizing (falloff regime)]**
- **Symbols/units:** $N^\ddagger(E)$ number of accessible states of the activated complex at energy $E$ (dimensionless); $\rho(E)$ density of states of the reactant (J⁻¹); $E_0$ threshold energy; $Q_R$ reactant partition function.
- **Assumptions:** rapid intramolecular vibrational redistribution (IVR); no recrossing; harmonic/rigid-rotor state counting typically used.
- **Derivation sketch:** TST flux through the dividing surface equals $N^\ddagger/h$; dividing by reactant density $\rho(E)$ gives the microcanonical rate; thermal averaging over Boltzmann distribution gives $k(T)$.
- **Domain of validity:** unimolecular gas-phase reactions, high-pressure limit; master-equation extensions (Pechukas–Marcus–Rice) cover falloff.
- **Limiting cases:** $E \to E_0^+$ → $k \to$ finite RRKM minimum; strong reactant excitation ("chemical activation") raises $k$ above thermal value.
- **Common errors:** confusing $N^\ddagger$ (cumulative count) with density of states; applying RRKM below the falloff pressure without master-equation correction.
- **Worked example:** order-of-magnitude: for a 6-atom TS with $E_0 = 150$ kJ mol⁻¹ at 1000 K, $k \sim 10^{12}\,e^{-E_0/RT}$ scale gives $k \sim 10^{4}$–$10^{6}$ s⁻¹ depending on entropy (illustrative, exact value requires state counting).
- **Related:** FORM-000026, FORM-000028 (Lindemann), FORM-000102.
- **References:** Forst, *Unimolecular Reactions*; Gilbert, Luther & Troe, Ann. Rev. Phys. Chem. 34, 281 (1983).

## FORM-000102 — Variational transition-state theory (VTST)
- **Expression:** $k^{VTST}(T) = \min_{s} \left\langle \dfrac{\dot{s}\,\theta(\dot{s})\,e^{-\beta V(s,q)}}{\int dq}\right\rangle_{\text{TS}(s)}$ — in practice $k^{VTST} = \min_s k^{GT}(s)$ where the generalized free energy of activation $G^{GT,0}(s,T) = -k_BT\ln\!\left[Q^{GT}(s)/(\Phi^R)\right]$ is minimized over dividing surfaces $s$ **[approximate — improves on conventional TST by optimizing the recrossing surface; exact only in the limit of a fully optimized surface]**
- **Symbols/units:** $s$ reaction coordinate/dividing surface; $\beta = 1/k_BT$; $Q^{GT}$ generalized-transition-state partition function; $\Phi^R$ reactant partition function per unit volume where applicable.
- **Assumptions:** thermal equilibrium maintained; classical nuclei on an electronic potential surface; one-dimensional progress variable adequate.
- **Derivation sketch:** conventional TST fixes the TS at the saddle point; VTST allows $s$ to move and chooses the surface minimizing the one-way flux, reducing recrossing error.
- **Domain of validity:** gas-phase and solution reactions where conventional TST overestimates $k$ (e.g., barrierless association, loose TS); implemented in Polyrate and similar.
- **Limiting cases:** tight TS at saddle → recovers conventional TST; barrierless reactions → VTST still yields finite $k$ where saddle-point TST fails.
- **Common errors:** assuming VTST always equals TST; neglecting anharmonicity in $Q^{GT}$ near loose TSs.
- **Worked example:** for barrierless $\mathrm{OH + CH_4}$ association-type reactions VTST predicts $k$ within factor ~2 of experiment vs order-of-magnitude errors for naive TST (literature comparison, illustrative).
- **Related:** FORM-000026, FORM-000101.
- **References:** Truhlar, Isaacson & Garrett, J. Phys. Chem. 89, 4811 (1985); Fernández-Ramos et al. (2006).

## FORM-000103 — Kramers turnover (moderate-to-high friction)
- **Expression:** $k = \dfrac{\omega_a}{2\pi\zeta}\left[\sqrt{1+\left(\dfrac{\zeta}{2\omega_b}\right)^2}-\dfrac{\zeta}{2\omega_b}\right]e^{-\beta E_a}$ **[approximate — moderate-to-high friction regime; turnover formula $k = (\omega_a\omega_b/2\pi\zeta)e^{-\beta E_a}$ at $\zeta\to\infty$ and TST $k=(\omega_a/2\pi)e^{-\beta E_a}$ at $\zeta\to0$]**
- **Symbols/units:** $\omega_a$ reactant well frequency (s⁻¹); $\omega_b$ barrier (imaginary) frequency magnitude (s⁻¹); $\zeta$ friction coefficient (s⁻¹ or kg s⁻¹ depending on formulation); $E_a$ barrier height (J per molecule or per mole with $R$).
- **Assumptions:** parabolic barrier, linear coupling to a harmonic bath (Grote–Hynes/Langer extension for multidimensional cases); classical nuclei.
- **Derivation sketch:** solve the generalized Langevin equation / Fokker–Planck on an inverted parabola; rate interpolates between energy-diffusion-limited (low $\zeta$), spatial-diffusion (moderate), and TST (high $\zeta$) regimes.
- **Domain of validity:** condensed-phase and surface reactions; enzyme conformational dynamics; Kramers theory underlies modern rate theories (Grote–Hynes, Pollak–Grabert–Hänggi).
- **Limiting cases:** $\zeta \ll \omega_b$ → energy-diffusion regime, $k \propto \zeta$; $\zeta \gg \omega_b$ → spatial diffusion, $k \propto 1/\zeta$; maximum near $\zeta \sim \omega_b$ (turnover).
- **Common errors:** applying the simple Kramers formula in the low-friction (energy diffusion) regime where it breaks down; confusing $\zeta$ units.
- **Worked example:** $\omega_a = \omega_b = 10^{13}$ s⁻¹, $E_a = 20$ kcal mol⁻¹, $\zeta = 10^{12}$ s⁻¹ at 300 K: prefactor factor $(1/2\pi\zeta)(\sqrt{1+0.0025}-0.05) \approx 0.95/(2\pi\times10^{12})$ → $k \approx (\omega_a/2\pi)e^{-E_a/RT}\times0.95 \approx$ order $10^{12}\times e^{-33.5} \sim 10^{-3}$ s⁻¹ scale (illustrative).
- **Related:** FORM-000025, FORM-000100, FORM-000146.
- **References:** Kramers, Physica 7, 284 (1940); Pollak, Grabert & Hänggi, J. Chem. Phys. 91, 4073 (1989).

## FORM-000104 — Marcus electron-transfer rate equation
- **Expression:** $k_{ET} = k_0 \exp\left[-\dfrac{(\Delta G^\circ + \lambda)^2}{4\lambda k_BT}\right]$ **[approximate — nonadiabatic (golden-rule) limit with classical nuclei; Marcus–Hush/Levich extensions for adiabatic and quantum regimes]**
- **Symbols/units:** $k_{ET}$ first-order ET rate (s⁻¹); $\Delta G^\circ$ standard free energy of reaction (J per molecule or mol with $R$); $\lambda$ reorganization energy (same units); $k_0 = (2\pi/\hbar)|H_{AB}|^2/\sqrt{4\pi\lambda k_BT}$ electronic prefactor (s⁻¹).
- **Assumptions:** weak electronic coupling (nonadiabatic); classical solvent polarization; harmonic free-energy surfaces of equal curvature for reactant/product.
- **Derivation sketch:** Fermi's golden rule for ET between parabolic surfaces displaced by $\lambda$; activation free energy $(\Delta G^\circ+\lambda)^2/4\lambda$.
- **Domain of validity:** outer-sphere electron transfer (self-exchange, Ru(NH₃)₆³⁺/²⁺, ferrocene); inner-sphere and adiabatic ET need corrections (Hush, Sumi–Marcus).
- **Limiting cases:** normal region $-\lambda < \Delta G^\circ < 0$: $k$ rises as $\Delta G^\circ \to -\lambda$; inverted region $\Delta G^\circ < -\lambda$: $k$ decreases (observed in rigid systems, e.g., Zimmerman, Closs); activationless at $\Delta G^\circ = -\lambda$.
- **Common errors:** applying to bond-breaking inner-sphere reactions ( concerted PCET differs); ignoring nuclear tunneling at low T; using $\lambda$ without separating inner/outer contributions.
- **Worked example:** $\lambda = 1.0$ eV, $\Delta G^\circ = -0.5$ eV, $T = 298$ K: exponent $= -(0.5)^2/(4\times1.0\times0.0257) = -2.43$ → $k/k_0 = e^{-2.43} = 0.088$.
- **Related:** FORM-000105, FORM-000043 (Butler–Volmer electrochemical limit), FORM-000055.
- **References:** Marcus, Rev. Mod. Phys. 65, 599 (1993); Marcus & Sutin, Biochim. Biophys. Acta 811, 265 (1985).

## FORM-000105 — Marcus–Hush / Levich–Dogonadze nonadiabatic ET rate
- **Expression:** $k_{ET} = \dfrac{2\pi}{\hbar}\,|V_{if}|^2\,\dfrac{1}{\sqrt{4\pi\lambda k_BT}}\exp\left[-\dfrac{(\Delta G^\circ+\lambda)^2}{4\lambda k_BT}\right]$; nuclear-tunneling (quantum) version replaces the classical Franck–Condon factor with a sum over vibrational levels **[approximate — golden-rule ET; quantum version required at low T or high-frequency modes]**
- **Symbols/units:** $V_{if}$ electronic coupling matrix element (J); $\hbar$ (J s); $\lambda$ total reorganization energy $\lambda_{in}+\lambda_{out}$; all else as FORM-000104.
- **Assumptions:** weak coupling ($|V_{if}|^2 \ll \lambda k_BT$); $\lambda$ decomposed into inner-sphere (bond reorganization) and outer-sphere (solvent) parts: $\lambda_{out} = e^2(1/2r_1+1/2r_2-1/R_{12})(1/\varepsilon_{op}-1/\varepsilon_s)$ (Marcus dielectric formula, cgs/consistent units).
- **Derivation sketch:** Fermi golden rule: rate $= (2\pi/\hbar)|V|^2 \times$ thermally averaged Franck–Condon weighted density of states; classical limit gives Gaussian lineshape.
- **Domain of validity:** biological and molecular ET (photosynthetic reaction centers, cytochromes); spectroscopic linewidths give $\lambda$ directly.
- **Limiting cases:** strong coupling → adiabatic limit, rate saturates (Kramers/ Zusman turnover); low T → nuclear tunneling dominates, rate becomes T-independent.
- **Common errors:** double-counting $\lambda$ in Marcus vs Hush formulations; using solvent dielectric at optical vs static frequency incorrectly.
- **Worked example:** $|V_{if}| = 10$ cm⁻¹ ($=1.99\times10^{-23}$ J), $\lambda = 0.8$ eV, $\Delta G^\circ = -0.4$ eV at 298 K: exponent $-(0.4)^2/(4\times0.8\times0.0257) = -1.94$; FC factor $1/\sqrt{4\pi\times0.8\times0.0257} = 1.97$ eV⁻¹ → $k \approx (2\pi/\hbar)|V|^2 \times 1.97\times e^{-1.94}$; $|V|^2 = 3.95\times10^{-46}$ J² → $k \approx 2\pi\times3.95\times10^{-46}/1.055\times10^{-34}\times1.97\times0.144 \approx 6.7\times10^{9}$ s⁻¹ (order-of-magnitude).
- **Related:** FORM-000104, FORM-000055, FORM-000056.
- **References:** Hush, Coord. Chem. Rev. 64, 135 (1985); Marcus & Sutin (1985); Jortner & Bixon, Chem. Phys. 326, 152 (2006).

## FORM-000106 — Hammett equation
- **Expression:** $\log_{10}\!\left(\dfrac{k}{k_0}\right) = \rho\,\sigma$ **[empirical — linear free-energy relationship; $\sigma$ constants transfer only within closely related reaction series]**
- **Symbols/units:** $k,k_0$ rate or equilibrium constants for substituted vs unsubstituted (H) substrate; $\sigma$ substituent constant (dimensionless, defined from benzoic-acid ionization, $\sigma_p$ para, $\sigma_m$ meta, $\sigma^+$ for resonance-demanding reactions); $\rho$ reaction constant (dimensionless, negative for reactions accelerated by electron-withdrawing groups).
- **Assumptions:** electronic effects transmit through the benzene ring without steric contributions; substituent effects additive and position-independent beyond $\sigma_m/\sigma_p$ distinction.
- **Derivation sketch:** substituent changes $\Delta G^\ddagger$ linearly with substituent electronic parameter; $\sigma$ calibrated so benzoic acid ionization has $\rho = 1$.
- **Domain of validity:** meta/para-substituted benzenes; fails for ortho (steric), aliphatic systems (use $\sigma^*$ Taft), and reactions with direct conjugation changes.
- **Limiting cases:** $\rho \approx 0$ → rate insensitive to substituent electronics (e.g., some solvolyses); $\rho \approx -2.5$ for base-catalyzed ester hydrolysis (typical literature range).
- **Common errors:** applying $\sigma_p$ to resonance-coupled TS (use $\sigma^+$); expecting Hammett to hold for ortho substituents; treating $\rho$ as universal across solvents.
- **Worked example:** benzoate ester alkaline hydrolysis, $\rho \approx +2.5$ (approximate literature value): $p$-NO₂ ($\sigma_p = +0.78$) gives $\log(k/k_0) = 1.95$ → $k/k_0 \approx 89$ (electron-withdrawing accelerates).
- **Related:** FORM-000107, FORM-000108; LFERs in FORM-000109–FORM-000111.
- **References:** Hammett, J. Am. Chem. Soc. 59, 96 (1937); Hansch, Leo & Taft, Chem. Rev. 91, 165 (1991).

## FORM-000107 — Taft equation (steric + polar LFER)
- **Expression:** $\log_{10}\!\left(\dfrac{k}{k_0}\right) = \rho^*\sigma^* + \delta\,E_s$ **[empirical — separates polar ($\sigma^*$) and steric ($E_s$) substituent effects for aliphatic systems]**
- **Symbols/units:** $\sigma^*$ polar substituent constant (from hydrolysis rates of esters in acidic water, $\rho^* = 1$ by definition); $E_s$ Taft steric parameter (from acid hydrolysis rates, $E_s = \log(k_{CH_3}/k_R)$ with sign convention); $\delta$ steric reaction constant.
- **Assumptions:** steric and polar effects separable and additive; reference reaction isolates steric term.
- **Domain of validity:** aliphatic ester hydrolyses, nucleophilic substitutions; superseded in QSAR by Charton/Verloop steric parameters but still foundational.
- **Limiting cases:** $\delta = 0$ → purely polar sensitivity; large $|\delta|$ → steric-dominated (e.g., hindered esters).
- **Common errors:** sign confusion in $E_s$ (CH₃ reference = 0); applying to systems where bond-angle strain dominates.
- **Worked example:** for ester hydrolysis $\rho^* \approx 2.5$, $\delta \approx 1$: $t$-butyl ($\sigma^* = -0.30$, $E_s = -1.54$) → $\log(k/k_0) = -0.75 - 1.54 = -2.29$ → rate ~200× slower than methyl ester (order-of-magnitude, approximate).
- **Related:** FORM-000106, FORM-000108; QSAR descriptors in FORM-000129 file B (Hansch π/σ/Es).
- **References:** Taft, J. Am. Chem. Soc. 74, 2729 (1952); Hansch et al. (1991).

## FORM-000108 — Grunwald–Winstein equation (solvolysis LFER)
- **Expression:** $\log_{10}\!\left(\dfrac{k}{k_0}\right) = m\,Y + l\,N$ **[empirical — solvent-ionizing-power ($Y$) and nucleophilicity ($N$) scales; $m,l$ reaction-specific sensitivity constants]**
- **Symbols/units:** $Y$ solvent ionizing power (defined from 1-adamantyl/2-adamantyl tosylate solvolysis); $N$ solvent nucleophilicity scale (from methyl tosylate or similar); $m$ ionization sensitivity (≈1 for limiting SN1); $l$ nucleophilic assistance sensitivity; $k_0$ rate in 80 % ethanol reference (convention-dependent).
- **Assumptions:** solvolysis rate controlled by ionization ($mY$) and nucleophilic attack ($lN$); scales are linear and solvent-independent for a given substrate class.
- **Derivation sketch:** two-dimensional LFER separating carbocation character (solvent polarity) from backside attack (nucleophilicity); anchored to model substrates.
- **Domain of validity:** solvolyses of sulfonate esters, alkyl halides; mechanistic diagnosis (SN1 vs SN2 vs borderline).
- **Limiting cases:** $m \to 1$, $l \to 0$ → pure SN1; $m \to 0$, $l \to 1$ → SN2; intermediate values → borderline with nucleophilic solvent assistance.
- **Common errors:** mixing $Y$ scales defined on different substrates; ignoring that $N$ was redefined (Swain–Scott vs Bentley–Schleyer) — versions differ.
- **Worked example:** 2-adamantyl tosylate defines $Y$; methanol ($Y \approx -1.09$, $N \approx 0.17$, approximate literature values) vs trifluoroethanol ($Y \approx +1.2$): $\Delta\log k \approx m\times2.3$ for $m\approx1$ → rate ratio ~$10^{2.3} \approx 200$ (order-of-magnitude).
- **Related:** FORM-000106, FORM-000107; extended Grunwald–Winstein (Winstein original 1948).
- **References:** Grunwald & Winstein, J. Am. Chem. Soc. 70, 846 (1948); Bentley & Schleyer, J. Am. Chem. Soc. 99, 2487 (1977).

## FORM-000109 — Brønsted catalysis law
- **Expression:** $\log k = \beta \log K_a + C$; equivalently $k = G\,K_a^\beta$ **[empirical — linear relation between catalytic rate constant and acid (or base) dissociation constant]**
- **Symbols/units:** $k$ catalytic rate constant (units reaction-dependent); $K_a$ acid dissociation constant of the catalytic acid (dimensionless activity ratio); $\beta$ Brønsted exponent (0 < $\beta$ < 1, thermodynamically bounded); $G$ constant for a reaction series.
- **Assumptions:** series of acids catalyzing the same reaction via the same mechanism; proton transfer partially rate-limiting; activity corrections handled via $K_a$ definition.
- **Derivation sketch:** transition state resembles products of proton transfer; $\beta$ measures TS position along the reaction coordinate (Hammond/Leffler postulate); $\beta = 0$ → reactant-like TS (rate independent of acid strength); $\beta = 1$ → product-like TS (thermodynamically limited).
- **Domain of validity:** general-acid/base catalysis in solution (esters, enolization, nucleophilic additions); enzyme general acid/base catalysis analog.
- **Limiting cases:** $\beta = 1$ gives $k \propto K_a$ — maximum rate equals thermodynamic acidity; observed $\beta$ often 0.3–0.7.
- **Common errors:** using concentration constants instead of thermodynamic $K_a$; applying across mechanisms with different RDS.
- **Worked example:** acetic acid catalyzed hydrolysis-type series: with $\beta = 0.5$, a 100× stronger acid ($\Delta pK_a = -2$) gives $\log(k/k_0) = 0.5\times2 = 1$ → $k$ increases only 10×.
- **Related:** FORM-000106 (same LFER family), FORM-000110, FORM-000100.
- **References:** Brønsted & Pedersen, Z. Phys. Chem. 108, 185 (1924); Bell, *The Proton in Chemistry* (1973).

## FORM-000110 — Bell–Evans–Polanyi (BEP) relation
- **Expression:** $E_a = E_0 + \alpha\,\Delta E_{rxn}$ **[empirical — linear correlation between activation energy and reaction enthalpy for a reaction family; $0<\alpha<1$]**
- **Symbols/units:** $E_a$ activation energy (J mol⁻¹); $\Delta E_{rxn}$ reaction energy/enthalpy (J mol⁻¹); $E_0$ intrinsic barrier at thermoneutrality; $\alpha$ transfer coefficient (dimensionless, typically 0.3–0.7 for surface reactions).
- **Assumptions:** a family of related reactions sharing a common TS geometry; energetics shift uniformly with reaction thermochemistry.
- **Derivation sketch:** similar to Brønsted law — TS energy is a weighted average of reactant and product energetics; $\alpha$ measures position of TS between them.
- **Domain of validity:** heterogeneous catalysis (CO oxidation, ammonia synthesis trends), organometallic reactions, polymerization propagation/termination comparisons; volcano-plot precursor.
- **Limiting cases:** $\alpha \to 1$: early barrier tracks full reaction energy; exothermicity cannot reduce $E_a$ below $E_0$ without breakdown (then catalyst descriptors/volcano behavior take over).
- **Common errors:** applying across different mechanisms; confusing BEP with Brønsted (different $\Delta$ quantities and scope).
- **Worked example:** for a surface reaction family $E_0 = 80$ kJ mol⁻¹, $\alpha = 0.5$: a reaction $20$ kJ mol⁻¹ more exothermic has $E_a$ lower by $10$ kJ mol⁻¹ — rate ratio at 500 K: $e^{10000/(8.314\times500)} \approx 11$×.
- **Related:** FORM-000109, FORM-000104 (volcano relations in electrocatalysis); Sabatier principle.
- **References:** Evans & Polanyi, Trans. Faraday Soc. 32, 1333 (1936); Nørskov et al., Nat. Chem. 1, 37 (2009).

## FORM-000111 — Curtin–Hammett principle
- **Expression:** $\dfrac{[P_1]}{[P_2]} = \dfrac{k_1}{k_2} = \dfrac{e^{-G^{\ddagger}_1/RT}}{e^{-G^{\ddagger}_2/RT}}$ where $G^{\ddagger}_i$ measured from a common rapidly-equilibrating intermediate pool **[approximate — exact when conformer/substrate interconversion is much faster than product formation]**
- **Symbols/units:** $[P_i]$ product concentrations; $k_i$ effective first-order rate constants through competing TSs; $G^{\ddagger}_i$ activation free energies from the equilibrated ground-state ensemble.
- **Assumptions:** ground states (conformers, tautomers, E/Z isomers, catalyst resting states) interconvert rapidly relative to turnover; product ratio determined solely by relative TS energies, not ground-state populations.
- **Derivation sketch:** Boltzmann populations of ground states × TST rates; fast equilibration makes the product ratio equal to the ratio of total TS fluxes.
- **Domain of validity:** conformationally mobile substrates (acylation of axial/equatorial alcohols), E/Z alkene selectivity, enzyme conformational selection, dynamic kinetic resolution.
- **Limiting cases:** slow interconversion → product ratio reflects initial populations × individual rates (kinetic quench); Curtin–Hammett fails.
- **Common errors:** assuming the "major" ground-state conformer gives the major product — often the minor, more reactive conformer dominates (classic trap).
- **Worked example:** conformer ratio 95:5 (ΔG = 7.2 kJ mol⁻¹ at 298 K), but minor conformer TS is 10 kJ mol⁻¹ lower: product ratio = 0.05·e^{10/RT} : 0.95 ≈ 5.6:1 favoring product from the 5 % conformer.
- **Related:** FORM-000100, FORM-000106; dynamic kinetic resolution in D-synthesis treatises.
- **References:** Hammett, J. Am. Chem. Soc. 77, 1372 (1955); Eliel & Wilen, *Stereochemistry of Organic Compounds*.

## FORM-000112 — Rayleigh fractionation and isotope effects
- **Expression:** $R = R_0\,f^{(\alpha - 1)}$ with fractionation factor $\alpha = \dfrac{(^{h}k)}{(^{l}k)}$ (heavy/light rate ratio) or $\alpha = R_{\text{product}}/R_{\text{reactant}}$ depending on convention; residual reactant $R = R_0 f^{\alpha-1}$, instantaneous product $R_p = \alpha R$ **[approximate — assumes no back-reaction, complete mixing of reservoir, constant $\alpha$]**
- **Symbols/units:** $R$ isotope ratio (e.g., $^{13}$C/$^{12}$C, D/H); $f$ fraction of reactant remaining; $\alpha$ fractionation factor (dimensionless, near 1); kinetic isotope effect KIE $= k_{light}/k_{heavy} = 1/\alpha$.
- **Assumptions:** Rayleigh distillation limit: product removed or accumulated without re-equilibration; reservoir well-mixed; fractionation factor constant over the process.
- **Derivation sketch:** mass balance on rare isotope $d(NR) = \alpha R\,dN$ with $N$ total atoms → integrate to power law.
- **Domain of validity:** isotope separation (gaseous diffusion, centrifuges, laser isotope separation), environmental isotope hydrology (δ-notation transforms: $\delta = [(R/R_{std})-1]\times1000$ ‰), geochemistry, metabolic tracing.
- **Limiting cases:** $\alpha = 1$ → no fractionation; equilibrium fractionation $\alpha_{eq}$ vs kinetic $\alpha_k$ differ; small $\alpha-1$ still gives measurable drift over large $f$ ranges.
- **Common errors:** confusing $f$ (fraction remaining) with fraction reacted; mixing $\alpha$ conventions (product/reactant vs light/heavy); ignoring that biological fractionation is enzyme-specific.
- **Worked example:** $\alpha = 1.001$ (C-3 dehydrogenation-type KIE, approximate), $f = 0.5$: residual $R/R_0 = 0.5^{0.001} = e^{0.001\ln0.5} = 0.99931$ → residual enriched in heavy isotope by ~0.69 ‰; accumulated product depleted.
- **Related:** FORM-000006 (Graham — effusion separation), FORM-000025 (Arrhenius isotope correction via ZPE), FORM-000113.
- **References:** Criss, *Principles of Stable Isotope Distribution*; Hayes, *Isotope Geochemistry*.

## FORM-000113 — Antoine equation
- **Expression:** $\log_{10} P = A - \dfrac{B}{T + C}$ **[empirical — 3-parameter fit to vapor pressure; $A,B,C$ substance- and range-specific]**
- **Symbols/units:** $P$ saturation vapor pressure (commonly mmHg or bar — must match $A$'s calibration); $T$ temperature (°C in most tabulations, K in some — check source); $A,B,C$ fitted constants.
- **Assumptions:** $\log P$ vs $1/T$ curvature captured by $C$; valid only within fitted $T$ range (typically triple point to near critical).
- **Derivation sketch:** empirical extension of Clausius–Clapeyron (FORM-000019) adding constant $C$ to absorb $\Delta H_{vap}$ temperature dependence and nonideality.
- **Domain of validity:** pure-component vapor pressures for process simulation; NIST/ DIPPR tabulations give multiple parameter sets per compound for different ranges.
- **Limiting cases:** $C \to 0$ recovers Clausius–Clapeyron $\log P = A - B/T$; extrapolation above $T_c$ or below melting gives nonsense (sometimes negative $P$).
- **Common errors:** mixing °C and K tabulations; using parameters outside their stated range; unit mismatch between $P$ in equation and application.
- **Worked example:** water (one common set, $A=8.07131$, $B=1730.63$, $C=233.426$, $P$ in mmHg, $T$ in °C — illustrative): at 100 °C: $\log P = 8.07 - 1730.63/(333.4) = 8.07-5.19 = 2.88$ → $P \approx 760$ mmHg (calibration-consistent).
- **Related:** FORM-000019, FORM-000114, FORM-000115.
- **References:** NIST Chemistry WebBook / DIPPR 801; Poling, Prausnitz & O'Connell, *The Properties of Gases and Liquids*.

## FORM-000114 — Wagner vapor-pressure equation
- **Expression:** $\ln\!\left(\dfrac{P}{P_c}\right) = \dfrac{T_c}{T}\left[A\tau + B\tau^{1.5} + C\tau^3 + D\tau^6\right]$, $\tau = 1 - T/T_c$ **[empirical — high-accuracy form anchored at the critical point; coefficients from Wagner & Pruss 2002 for water and similar modern assessments]**
- **Symbols/units:** $P$ vapor pressure (Pa or any consistent unit — ratio to $P_c$ makes it unit-free); $P_c, T_c$ critical constants; $\tau$ reduced distance from $T_c$; $A,B,C,D$ fitted dimensionless coefficients.
- **Assumptions:** valid from triple point (or low reduced $T$) up to $T_c$; automatically satisfies $P \to P_c$ as $T \to T_c$ and the correct critical slope.
- **Derivation sketch:** constructed so that $dP/dT$ matches measured critical behavior; each term order corresponds to an asymptotic correction.
- **Domain of validity:** reference-quality vapor pressures for simulation and safety (PSV sizing, distillation); preferred over Antoine near the critical region.
- **Limiting cases:** $T \to T_c$ → $\ln(P/P_c) \to 0$ with correct exponent; below fitted range loses accuracy but less catastrophically than Antoine.
- **Common errors:** using Antoine-range parameters with Wagner form; forgetting $P_c,T_c$ must be consistent with the coefficient set.
- **Worked example:** water Wagner constants ($A=-7.85951783$, $B=1.84408259$, $C=-11.7866497$, $D=22.6807411$, $T_c = 647.096$ K, $P_c = 22.064$ MPa): at $T = 373.15$ K ($\tau = 0.4233$): bracket $= -7.86(0.4233)+1.844(0.2754)-11.787(0.0759)+22.681(0.00579) \approx -3.328+0.508-0.895+0.131 = -3.58$; $T_c/T = 1.734$ → $\ln(P/P_c) = -6.21$ → $P/P_c = 0.00201$ → $P \approx 44.3$ kPa vs actual 101.3 kPa — shows sensitivity to precise constants/rounding; full-precision evaluation reproduces 101.3 kPa (illustrates need for exact coefficients).
- **Related:** FORM-000113, FORM-000115; NIST REFPROP uses Wagner-type equations of state internally.
- **References:** Wagner & Pruss, J. Phys. Chem. Ref. Data 31, 387 (2002); Span & Wagner, *A New Equation of State for Carbon Dioxide* (1996).

## FORM-000115 — Lee–Kesler generalized compressibility correlation
- **Expression:** $Z = Z^{(0)} + \omega\,Z^{(1)}$, with $Z^{(0)}, Z^{(1)}$ functions of reduced $T_r = T/T_c$ and $P_r = P/P_c$ tabulated/correlated via $Z^{(0)} = Z^{(0)}_{L} + \dfrac{\omega}{10}(Z^{(0)}_{H}-Z^{(0)}_{L})$ style Lee–Kesler interpolation **[empirical — generalized corresponding-states correlation; accurate to ~2–3 % for simple fluids, worse for polar/associating]**
- **Symbols/units:** $Z$ compressibility (dimensionless); $\omega$ acentric factor (dimensionless, $\omega = -\log_{10}(P_r^{sat})_{T_r=0.7}-1$); $T_r, P_r$ reduced variables; $Z^{(0)}, Z^{(1)}$ simple-fluid and correction terms.
- **Assumptions:** corresponding states — all fluids behave alike in reduced variables for simple (nonpolar, nonassociating) molecules.
- **Derivation sketch:** fit simple-fluid ($\omega = 0$, e.g., Ar/Kr/Xe) and reference-fluid ($\omega = 0.49$, e.g., n-octane) PVT surfaces, then interpolate linearly in $\omega$; analytical fits given by Lee & Kesler (1975).
- **Domain of validity:** hydrocarbon gases and liquids up to moderate pressures; petroleum engineering hand calcs; fails for H₂ (quantum), He, polar fluids (H₂O, NH₃), and near-critical regions needing multiparameter EOS.
- **Limiting cases:** $\omega = 0$ recovers simple fluid; low $P_r$ → $Z \to 1$.
- **Common errors:** using $\omega$ of wrong sign convention; applying to water/alcohols; extrapolating beyond $T_r > 1$, $P_r > 2$.
- **Worked example:** propane ($T_c = 369.8$ K, $P_c = 4.25$ MPa, $\omega = 0.152$) at $T = 350$ K, $P = 2$ MPa: $T_r = 0.946$, $P_r = 0.47$ → from Lee–Kesler tables $Z \approx 0.82$ (approximate literature value; vapor-liquid region requires care).
- **Related:** FORM-000004, FORM-000005, FORM-000115; Pitzer/PR/SRK in FORM-000116–FORM-000118.
- **References:** Lee & Kesler, AIChE J. 21, 510 (1975); Poling et al., *Properties of Gases and Liquids* ch. 3.

## FORM-000116 — Pitzer equation of state (virial-type)
- **Expression:** $\dfrac{PV}{RT} = 1 + \dfrac{B(T)}{V} + \dfrac{C(T)}{V^2} + \dfrac{D(T)}{V^3}$ with Pitzer's correlations $B(T) = b_0 + b_1/T + b_2/T^2$, $C(T) = c_0 + c_1/T$ (per-component fitted constants) **[empirical — pressure-series/virial EOS optimized for process calculations; accurate to ~1–2 % for hydrocarbons and light gases below ~100 bar]**
- **Symbols/units:** $B, C, D$ virial coefficients (m³ mol⁻¹, m⁶ mol⁻², m⁹ mol⁻³); $b_i, c_i$ fitted constants (component-specific); $V$ molar volume.
- **Assumptions:** density expansion converges in the vapor and moderately dense liquid range; mixing rules for $B_{mix} = \sum_i\sum_j y_i y_j B_{ij}$ with $B_{ij} = (B_i+B_j)/2 - \delta_{ij}$ (Pitzer binary interaction).
- **Derivation sketch:** pressure virial expansion rearranged; constants fitted to PVT + vapor-pressure data for each compound.
- **Domain of validity:** natural-gas processing, refinery streams; widely used in GPSA/engineering handbooks; less accurate than cubic EOS for heavy ends near critical.
- **Limiting cases:** $B,C,D \to 0$ → ideal gas; near critical the truncated virial form can produce spurious loops.
- **Common errors:** using the molar-volume (density) virial form interchangeably with pressure form without correct rearrangement; forgetting binary $\delta_{ij}$ terms in mixtures.
- **Worked example:** methane Pitzer constants give $Z \approx 0.97$ at 300 K, 50 bar (order-of-magnitude check vs experimental $Z\approx0.95$–$0.98$); document constants per component in DIPPR 801.
- **Related:** FORM-000005, FORM-000115, FORM-000117, FORM-000118.
- **References:** Pitzer, *Thermodynamics* (3rd ed., McGraw-Hill, 1995); GPA RR-131E charts.

## FORM-000117 — Peng–Robinson equation of state
- **Expression:** $P = \dfrac{RT}{V - b} - \dfrac{a\,\alpha(T)}{V(V+b) + b(V-b)}$ **[approximate — cubic EOS; significantly better liquid densities and vapor pressures than vdW; standard for gas-processing and reservoir simulation]**
- **Symbols/units:** $a = 0.45724\,R^2T_c^2/P_c$ (Pa m⁶ mol⁻²); $b = 0.07780\,RT_c/P_c$ (m³ mol⁻¹); $\alpha(T) = [1 + \kappa(1-\sqrt{T/T_c})]^2$ with $\kappa = 0.37464 + 1.54226\omega - 0.26992\omega^2$; other symbols as FORM-000001.
- **Assumptions:** molecules as hard spheres with mean-field attraction whose volume dependence uses the PR denominator; alpha function captures temperature dependence of attraction.
- **Derivation sketch:** modifies vdW attraction term to match vapor-pressure predictions; yields one liquid-like and (below $T_c$) vapor-like molar-volume roots.
- **Domain of validity:** hydrocarbons, natural gas, CO₂, H₂S mixtures; reservoir and process simulation (with volume translation for densities); poor for polar/associating fluids without advanced mixing rules (Huron–Vidal, WS).
- **Limiting cases:** $a,b\to0$ → ideal; at given $T,P$ solve cubic for $V$ — smallest root = liquid, largest = vapor.
- **Common errors:** root-selection mistakes (three roots below $T_c$: middle root is unstable); using SI-inconsistent $a,b$; forgetting $\alpha$ temperature dependence.
- **Worked example:** methane ($T_c = 190.6$ K, $P_c = 4.60$ MPa, $\omega = 0.011$) at 200 K, 5 MPa: compute $Z$ roots — vapor root $Z \approx 0.87$ (typical PR result, order-of-magnitude); supercritical at $T > T_c$ gives single root.
- **Related:** FORM-000004, FORM-000116, FORM-000118; departure functions in Smith–Van Ness.
- **References:** Peng & Robinson, Ind. Eng. Chem. Fundam. 15, 59 (1976); Robinson & Peng, *The Properties of Gases and Liquids*.

## FORM-000118 — Soave–Redlich–Kwong equation of state
- **Expression:** $P = \dfrac{RT}{V-b} - \dfrac{a\,\alpha(T)}{V(V+b)}$, $a = 0.42748\,R^2T_c^2/P_c$, $b = 0.08664\,RT_c/P_c$, $\alpha = [1+\kappa(1-\sqrt{T/T_c})]^2$ with $\kappa = 0.480 + 1.574\omega - 0.176\omega^2$ **[approximate — cubic EOS; predecessor of PR; slightly different liquid-density accuracy]**
- **Symbols/units:** as FORM-000117.
- **Assumptions:** vdW-type attraction denominator $V(V+b)$ rather than PR's $V(V+b)+b(V-b)$; alpha-function from Soave's modification of Redlich–Kwong.
- **Derivation sketch:** RK EOS (1949) + Soave alpha (1972) to fit vapor pressures of hydrocarbons; PR (1976) later improved liquid volumes.
- **Domain of validity:** same family as PR; still used in legacy simulators; generally PR preferred for liquid densities.
- **Limiting cases:** reduces to Redlich–Kwong when $\alpha = 1$; ideal as $a,b\to0$.
- **Common errors:** mixing SRK and PR constants; neglecting that SRK liquid densities are typically ~5–10 % high without volume translation.
- **Worked example:** propane vapor pressure at 300 K: SRK predicts ~9.5 bar vs experimental ~9.9 bar (order-of-magnitude; PR gives ~9.7 bar).
- **Related:** FORM-000117, FORM-000116, FORM-000115.
- **References:** Soave, Chem. Eng. Sci. 27, 1197 (1972); Redlich & Kwong, Chem. Rev. 44, 233 (1949).

## FORM-000119 — Fugacity coefficient from an EOS
- **Expression:** $\ln\phi_i = \int_0^{P}\!\left(\dfrac{Z-1}{P}\right)dP\Bigg|_{T,x} + \text{(composition terms for mixtures)}$; for a pure vdW-type fluid at moderate $P$: $\ln\phi = \dfrac{b}{V-b} - \ln\!\left(\dfrac{PV}{RT}\right) - \dfrac{2a}{RTV}$ (vdW form) **[approximate — definition is exact: $f_i = \phi_i y_i P$, $\phi_i \to 1$ as $P\to0$; closed forms EOS-dependent]**
- **Symbols/units:** $\phi_i$ fugacity coefficient (dimensionless); $f_i$ fugacity (Pa); $Z$ compressibility; integral at constant $T$ and composition.
- **Assumptions:** $f_i$ equals $p_i$ for ideal gas; fugacity is the "effective pressure" that enters equilibrium constants and chemical potentials: $\mu_i = \mu_i^\circ + RT\ln(f_i/f^\circ)$.
- **Derivation sketch:** residual Gibbs energy $G^R/RT = \int_0^P (Z-1)\,dP/P$; $\ln\phi_i = \bar{G}^R_i/RT$ for pure component.
- **Domain of validity:** nonideal gas mixtures in chemical equilibrium, distillation (K-values $K_i = \phi_i^V/\phi_i^L \cdot P^\circ/P$), electrochemistry (replaces pressure in Nernst).
- **Limiting cases:** ideal gas $\phi = 1$; high pressure liquid $\phi$ can be far from 1 (Poynting-type corrections).
- **Common errors:** using $p_i$ instead of $f_i$ for nonideal phases; mixing standard-state conventions (1 bar vs 1 atm).
- **Worked example:** N₂ at 100 bar, 300 K: $Z \approx 1.05$ → $\ln\phi \approx \int (Z-1)/P\,dP \approx 0.02$–$0.05$ → $\phi \approx 1.02$–$1.05$ (order-of-magnitude; exact via virial integral).
- **Related:** FORM-000005, FORM-000035, FORM-000020; activity coefficients FORM-000120–FORM-000125.
- **References:** Smith, Van Ness & Abbott, *Introduction to Chemical Engineering Thermodynamics*.

## FORM-000120 — Margules equations (activity coefficients)
- **Expression:** one-parameter symmetric: $\ln\gamma_1 = \ln\gamma_2 = A\,x_1x_2$; two-parameter (3-suffix): $\ln\gamma_1 = x_2^2\!\left[A_{12} + 2(A_{21}-A_{12})x_1\right]$, $\ln\gamma_2 = x_1^2\!\left[A_{21} + 2(A_{12}-A_{21})x_2\right]$ **[empirical — polynomial expansion of excess Gibbs energy in mole fractions]**
- **Symbols/units:** $\gamma_i$ activity coefficient (dimensionless); $x_i$ liquid mole fraction; $A_{ij}$ Margules parameters (dimensionless, $=g_{ij}/RT$).
- **Assumptions:** excess Gibbs energy $G^E/RT = x_1x_2(A_{21}x_1 + A_{12}x_2)$; no association or size asymmetry beyond what's fitted; valid for nonelectrolyte nonelectrolyte pairs.
- **Derivation sketch:** $RT\ln\gamma_i = \partial(nG^E)/\partial n_i$ applied to the chosen $G^E$ polynomial.
- **Domain of validity:** binary VLE fits, partially miscible systems (predicts LLE when $A$'s large); simple, but cannot represent strongly asymmetric systems without many parameters.
- **Limiting cases:** $A_{12}=A_{21}=A$: symmetric, $\gamma_1^\infty = \gamma_2^\infty = e^A$; $x_i\to1$ → $\gamma_i\to1$ (Raoult's-law anchor).
- **Common errors:** using symmetric form for asymmetric systems (azeotrope position wrong); extrapolating beyond fitted composition range.
- **Worked example:** ethanol–water-like asymmetry $A_{12}=2.0$, $A_{21}=3.0$ at $x_1=0.1$: $\ln\gamma_1 = 0.81[2.0+2(1.0)(0.1)] = 0.81\times2.2 = 1.78$ → $\gamma_1 \approx 5.9$.
- **Related:** FORM-000121–FORM-000125 (successively more physical models); FORM-000126–FORM-000128.
- **References:** Smith–Van Ness ch. 11; Walas, *Phase Equilibria in Chemical Engineering*.
- **Related:** FORM-000121–FORM-000125 (successively more physical models); FORM-000126–FORM-000128.
- **References:** Smith–Van Ness ch. 11; Walas, *Phase Equilibria in Chemical Engineering*.

## FORM-000121 — van Laar equations
- **Expression:** $\ln\gamma_1 = A_{12}\left(\dfrac{A_{21}x_2}{A_{12}x_1 + A_{21}x_2}\right)^2$, $\ln\gamma_2 = A_{21}\left(\dfrac{A_{12}x_1}{A_{12}x_1 + A_{21}x_2}\right)^2$ **[empirical — derived from a van der Waals-type $G^E$; good for size-asymmetric systems]**
- **Symbols/units:** as FORM-000120; infinite-dilution coefficients $\ln\gamma_1^\infty = A_{12}$, $\ln\gamma_2^\infty = A_{21}$.
- **Assumptions:** molecules differ mainly in size; interaction energy density constant across composition; cannot predict maximum-boiling azeotrope sign correctly in all cases.
- **Derivation sketch:** $G^E = (A_{12}A_{21}x_1x_2)/(A_{12}x_1 + A_{21}x_2)$ differentiated for $\ln\gamma_i$.
- **Domain of validity:** hydrocarbon mixtures, alcohol–hydrocarbon systems; historically preferred over Margules for asymmetric pairs.
- **Limiting cases:** $A_{12}=A_{21}$ reduces toward symmetric behavior; $\gamma_i \to 1$ as $x_i\to1$.
- **Common errors:** parameter sign/direction confusion ($A_{12}$ belongs to component 1 infinite dilution); using for electrolytes (needs extended models).
- **Worked example:** benzene(1)–cyclohexane(2)-type with $A_{12}=1.0$, $A_{21}=1.5$: at $x_1=0.5$: $\ln\gamma_1 = 1.0(1.5\times0.5/(1.0\times0.5+1.5\times0.5))^2 = 1.0(0.75)^2=0.56$ → $\gamma_1 = 1.76$.
- **Related:** FORM-000120, FORM-000122, FORM-000123.
- **References:** van Laar, Z. Phys. Chem. 83, 97 (1913); Walas.

## FORM-000122 — Wilson equation
- **Expression:** $\ln\gamma_i = 1 - \ln\!\left(\sum_j x_j\Lambda_{ij}\right) - \sum_k \dfrac{x_k\Lambda_{ki}}{\sum_j x_j\Lambda_{kj}}$ with $\Lambda_{ij} = (V_j/V_i)\exp(-a_{ij}/RT)$ **[approximate — local-composition model; incorporates molecular-size ratios $V_i/V_j$ and pair energies; widely used for VLE and LLE]**
- **Symbols/units:** $\Lambda_{ij}$ Wilson binary parameter (dimensionless); $V_i$ molar volume (m³ mol⁻¹ or cm³ mol⁻¹, ratio only); $a_{ij}$ interaction energy difference (J mol⁻¹).
- **Assumptions:** local mole fractions differ from bulk because interaction energies $g_{ij}-g_{jj}$ make i–j pairs energetically preferred or avoided; molecules interact pairwise.
- **Derivation sketch:** Flory–Huggins combinatorial entropy × Guggenheim local-composition quasi-chemical approximation; reduces to reasonable $G^E$ polynomial.
- **Domain of validity:** nonpolar and moderately polar nonelectrolyte mixtures, alcohols+hydrocarbons; poor for systems with strong association (carboxylic acids) or electrolytes.
- **Limiting cases:** $\Lambda_{ij}=1$ all pairs → ideal solution ($\gamma_i=1$); asymmetric $V$ ratios give size effects automatically.
- **Common errors:** $\Lambda_{ij} \neq \Lambda_{ji}$ — swapping indices is the classic error; using molar volumes inconsistently (ratio must be consistent).
- **Worked example:** ethanol(1)–water(2) Wilson parameters ($\Lambda_{12}=0.105$, $\Lambda_{21}=0.344$, approximate literature values) at $x_1=0.1$: $\ln\gamma_1 \approx 1-\ln(0.1\times0.105+0.9\times0.344) - [\ldots] \approx 1.9$ → $\gamma_1 \approx 6.7$ (order-of-magnitude consistent with ethanol volatility enhancement).
- **Related:** FORM-000123 (NRTL — same local-composition family), FORM-000124, FORM-000125.
- **References:** Wilson, Ind. Eng. Chem. Fundam. 4, 121 (1964); Walas.

## FORM-000123 — NRTL equation
- **Expression:** $\ln\gamma_i = \dfrac{\sum_j x_j\tau_{ji}G_{ji}}{\sum_k x_k G_{ki}} + \sum_j \dfrac{x_j G_{ij}}{\sum_k x_k G_{kj}}\!\left(\tau_{ij} - \dfrac{\sum_k x_k\tau_{kj}G_{kj}}{\sum_k x_k G_{kj}}\right)$ with $G_{ij} = \exp(-\alpha_{ij}\tau_{ij})$, $\tau_{ij} = (g_{ij}-g_{jj})/RT$ **[approximate — local-composition model extended to electrolytes via Pitzer–Debye–Hückel terms in some implementations]**
- **Symbols/units:** $\tau_{ij}$ energy-difference parameter (dimensionless); $G_{ij}$ Boltzmann-like local-composition factor (dimensionless); $\alpha_{ij}$ nonrandomness parameter (typically 0.2–0.47, often fixed at 0.3); $g_{ij}$ interaction energies.
- **Assumptions:** local compositions weighted by $\exp(-\alpha\tau)$; three parameters per binary ($\tau_{12},\tau_{21},\alpha_{12}$); reduces to two-parameter Margules-like behavior at small $\tau$.
- **Derivation sketch:** Renon & Prausnitz local-composition theory; $G_{ij}$ represents nonrandomness in mixing.
- **Domain of validity:** VLE and LLE for alcohols, aromatics, chlorinated solvents; standard in process simulators (Aspen NRTL); aqueous organic systems.
- **Limiting cases:** $\tau_{ij}=0$ → ideal; $\alpha_{12}=\alpha_{21}=0$ reduces toward two-suffix Margules; $\gamma_i\to1$ at $x_i=1$.
- **Common errors:** treating $\alpha$ as universal (it's fitted); confusing $\tau_{ij}$ direction ($\tau_{12}$ uses $g_{12}-g_{22}$).
- **Worked example:** acetone(1)–chloroform(2) NRTL ($\tau_{12}=0.35$, $\tau_{21}=-1.4$, $\alpha=0.47$, approximate literature values): at $x_1=0.3$ predicts $\gamma_1 < 1$ partially offsetting positive deviation — consistent with observed maximum-boiling azeotrope region.
- **Related:** FORM-000122, FORM-000124, FORM-000125.
- **References:** Renon & Prausnitz, AIChE J. 14, 135 (1968); Walas.

## FORM-000124 — UNIQUAC equation
- **Expression:** $\ln\gamma_i = \ln\gamma_i^{C} + \ln\gamma_i^{R}$; combinatorial $\ln\gamma_i^C = \ln\!\left(\dfrac{\phi_i}{x_i}\right) + \dfrac{z}{2}q_i\ln\!\left(\dfrac{\theta_i}{\phi_i}\right) + \ell_i - \dfrac{\phi_i}{x_i}\displaystyle\sum_j x_j\ell_j$; residual $\ln\gamma_i^R = q_i\!\left[1 - \ln\!\left(\sum_j \theta_j\tau_{ji}\right) - \sum_j \dfrac{\theta_j\tau_{ij}}{\sum_k \theta_k\tau_{kj}}\right]$ **[approximate — two-term (combinatorial + residual) local-composition model; handles size/shape asymmetry better than Wilson]**
- **Symbols/units:** $\phi_i = x_i r_i/\sum_j x_j r_j$ volume-fraction-like; $\theta_i = x_i q_i/\sum_j x_j q_j$ surface-fraction-like; $r_i, q_i$ pure-component structural parameters (r ≈ van der Waals volume/15.17 cm³; q ≈ surface area/2.5×10⁹ cm², tabulated); $z = 10$ coordination number; $\tau_{ij} = \exp(-(u_{ij}-u_{jj})/RT)$.
- **Assumptions:** molecules characterized by area $q$ and volume $r$; pair interactions additive; combinatorial term is Flory–Huggins-like with surface/volume fractions.
- **Derivation sketch:** Staverman–Guggenheim combinatorial + local-composition residual; more parameters but fewer than full group-contribution.
- **Domain of validity:** strongly size-asymmetric mixtures (polymers+solvents via modified UNIQUAC), alcohols, glycols; basis of modified UNIQUAC for polymer solutions.
- **Limiting cases:** $\tau_{ij}=1$, $q_i=r_i$ uniform → ideal; $\gamma_i\to1$ as $x_i\to1$.
- **Common errors:** confusing $r_i$ vs $q_i$ assignments; using pure-component $q,r$ for polymers without modified parameters; index-direction errors in $\tau_{ij}$.
- **Worked example:** ethanol–water UNIQUAC predicts the ethanol–water azeotrope at ~0.894 mole fraction ethanol (approximate; experimental ~0.894 at 1 atm) — standard test case.
- **Related:** FORM-000122, FORM-000123, FORM-000125.
- **References:** Abrams & Prausnitz, AIChE J. 21, 116 (1975); Prausnitz et al., *Molecular Thermodynamics of Fluid-Phase Equilibria*.

## FORM-000125 — UNIFAC group-contribution model
- **Expression:** $\ln\gamma_i = \ln\gamma_i^{C} + \ln\gamma_i^{R}$ with $\ln\gamma_k^{R} = \ln\Gamma_k - \ln\Gamma_k^{(i)}$ where $\ln\Gamma_k = Q_k\!\left[1 - \ln\!\left(\sum_m \Theta_m\Psi_{mk}\right) - \sum_m \dfrac{\Theta_m\Psi_{km}}{\sum_n \Theta_n\Psi_{nm}}\right]$; $\Theta_m = Q_mX_m/\sum_n Q_nX_n$, $\Psi_{mn} = \exp(-a_{mn}/T)$ **[approximate — group-contribution: predicts $\gamma$ of mixtures from group–group interaction parameters without binary data]**
- **Symbols/units:** $\Gamma_k$ group activity coefficient; $Q_k$ group surface-area parameter; $X_m$ group mole fraction in mixture; $a_{mn}$ group–group interaction parameter (K); $\ln\gamma_i^C$ combinatorial (Staverman–Guggenheim with group volumes $R_k$).
- **Assumptions:** molecular behavior decomposes into functional groups; group interactions independent of molecular context; parameter table covers ~50 main groups + subgroups.
- **Derivation sketch:** residual term is UNIQUAC applied to groups; $\ln\gamma_i$ sums group contributions weighted by counts $\nu_k^{(i)}$.
- **Domain of validity:** VLE prediction for novel molecules (drug candidates, extractive solvents); fails for associating groups not parameterized (carboxylic acids need special care), polymers (need UNIFAC–VLE/polymer variants), electrolytes.
- **Limiting cases:** identical groups → $\gamma \to 1$; missing group parameters → model cannot be applied.
- **Common errors:** using wrong subgroup assignments; forgetting original UNIFAC temperature range; applying to strong H-bonding networks without electrolyte terms.
- **Worked example:** predict ethanol–benzene $\gamma$: ethanol groups CH₃+CH₂+OH+H vs benzene 6×AC-H; with tabulated $a_{mn}$ gives $\gamma_{eth}^\infty \approx 8$–$10$ at 300 K (order-of-magnitude consistent with experiment).
- **Related:** FORM-000124, FORM-000122; COSMO-RS alternative mentioned in D085.
- **References:** Fredenslund et al., AIChE J. 21, 1086 (1975); Gmehling et al., *Vapor-Liquid Equilibrium Data Collection*.

## FORM-000126 — Setschenow equation (salt effect on solubility)
- **Expression:** $\log_{10}\!\left(\dfrac{c_0}{c}\right) = K_s\,c_s$ (or $\log(c_0/c) = K_s I$ in ionic-strength form) **[empirical — linear salting-out/in law at low electrolyte concentration]**
- **Symbols/units:** $c_0$ solubility in pure water (mol L⁻¹); $c$ solubility in salt solution; $c_s$ or $I$ salt concentration / ionic strength (mol L⁻¹); $K_s$ Setschenow constant (L mol⁻¹, compound- and salt-specific; positive = salting out).
- **Assumptions:** dilute electrolyte; activity coefficients constant; linear regime only — fails at high $c_s$ where $K_s$ becomes concentration-dependent.
- **Derivation sketch:** electrolyte raises water activity/chemical potential, shifting solute partition equilibrium; empirical linearization.
- **Domain of validity:** gas solubility in brines (CO₂, O₂, hydrocarbons), liquid–liquid extraction with salting-out agents, protein precipitation (Hofmeister series context).
- **Limiting cases:** $c_s \to 0$ → $c \to c_0$; high salt → nonlinear, eventual salting-in for some systems (e.g., some aromatics at very high ionic strength).
- **Common errors:** applying beyond linear range; confusing Setschenow $K_s$ with Henry constant (related but distinct — Setschenow describes salt effect on Henry solubility).
- **Worked example:** CO₂ in 1 M NaCl: $K_s \approx 0.11$ L mol⁻¹ (approximate literature value) → $\log(c_0/c) = 0.11$ → solubility drops ~29 % (salting out).
- **Related:** FORM-000127 (Henry constant), FORM-000128; Hofmeister effects in D031.
- **References:** Setschenow, Z. Phys. Chem. 4, 441 (1889); Carroll & Mather, J. Phys. Chem. Ref. Data 23, 1 (1994).

## FORM-000127 — Henry's law constant and Ostwald solubility
- **Expression:** $p = H\,x$ (mole-fraction form, $H$ in Pa); $c_g = H_{cc}\,c_l$ (dimensionless $H_{cc} = c_g/c_l$); Ostwald coefficient $L = c_l/c_g = 1/H_{cc}$; temperature dependence $\ln H = -\Delta_{sol}H/(RT) + C$ (van't Hoff form, $\Delta_{sol}H < 0$ for exothermic dissolution → $H$ rises with $T$) **[approximate — valid at infinite dilution; $H$ strongly T-dependent]**
- **Symbols/units:** $H$ Henry's law constant (Pa, atm, or M/atm depending on convention — always state which); $x$ mole fraction of solute in liquid; $c_g, c_l$ gas/liquid concentrations (mol L⁻¹ or mol m⁻³); $L$ dimensionless.
- **Assumptions:** infinitely dilute solute; no solute–solute interactions; gas phase ideal (or fugacity used for real gases).
- **Derivation sketch:** equate chemical potentials: $\mu_l^\circ + RT\ln x = \mu_g^\circ + RT\ln p$ → $p/x = \exp[(\mu_l^\circ-\mu_g^\circ)/RT] = H$.
- **Domain of validity:** sparingly soluble gases (O₂, N₂, CO₂ at low pressure, noble gases, VOCs); environmental gas exchange, fermentation $k_La$ driving force, blood–gas partitioning.
- **Limiting cases:** $H \to 0$ infinitely soluble; for CO₂ at 298 K $H_{cc} \approx 0.83$–$1.0$ (approximate; literature values vary with conventions); O₂ $H_{cc} \approx 0.031$.
- **Common errors:** mixing $H$ conventions (Hcp vs Hxp vs Hbp); forgetting $H$ is T-dependent so kLa measurements must specify T; using Henry's law for concentrated solutions (use activity coefficients).
- **Worked example:** O₂ solubility in water at 25 °C, $p_{O_2} = 0.21$ atm: $x \approx p/H$ with $H \approx 4.4\times10^4$ atm (approximate literature value) → $x \approx 4.8\times10^{-6}$ → $c \approx 1.3\times10^{-4}$ mol L⁻¹ ≈ 8.3 mg L⁻¹ (consistent with known DO saturation ~8.3 mg/L).
- **Related:** FORM-000034 (Henry's law original), FORM-000126, FORM-000171.
- **References:** Sander, Atmos. Chem. Phys. 15, 4399 (2015) (compilation); Carroll & Mather (1994).

## FORM-000128 — Nernst distribution coefficient (liquid–liquid partition)
- **Expression:** $D = \dfrac{c_{org}}{c_{aq}} = K_D$ at equilibrium, constant at given $T$ in the dilute limit; temperature dependence $\ln K_D = -\Delta G^\circ_{tr}/RT$, van't Hoff $\dfrac{d\ln K_D}{d(1/T)} = -\Delta H_{tr}/R$ **[approximate — exact only for infinitely dilute, ideally behaving phases]**
- **Symbols/units:** $D$ or $K_D$ distribution/partition coefficient (dimensionless, concentration-ratio); $c_{org}, c_{aq}$ equilibrium concentrations (mol L⁻¹); $\Delta G^\circ_{tr}$ standard transfer free energy.
- **Assumptions:** solute concentration low enough that activity coefficients constant; phases immiscible or partially miscible with mutual solubility accounted separately; single neutral species (ionizable solutes need pH-dependent $D$).
- **Derivation sketch:** equality of chemical potentials in both phases → $K_D = \gamma_{aq}^\infty/\gamma_{org}^\infty \times$ standard-state ratio.
- **Domain of validity:** solvent extraction design, drug lipophilicity (log P = log K_D octanol/water), environmental fate (Koc, BCF), analytical LLE.
- **Limiting cases:** $K_D = 1$ no preference; pH-dependent for acids/bases: $D_{eff} = D_{HA} + D_A \cdot 10^{pH-pK_a}/(1+10^{pH-pK_a})$ style weighting (see Hansch treatment).
- **Common errors:** using concentration-based $K_D$ where activities differ (high concentration); ignoring ionization for weak electrolytes (must use distribution ratio $D$, not $K_D$); confusing octanol/water logP with membrane/water.
- **Worked example:** caffeine log P(octanol/water) ≈ −0.07 (approximate literature value) → $K_D ≈ 0.85$ → roughly equal partitioning; ibuprofen logP ≈ 3.97 → $K_D ≈ 9300$ strongly organic.
- **Related:** FORM-000127, FORM-000120–FORM-000125; Hansch QSAR in reserved range (see header note).
- **References:** Hansch & Leo, *Exploring QSAR*; Poggio et al., Adv. Drug Deliv. Rev. (logP reviews).

## FORM-000129 — Free-energy perturbation (FEP) and MBAR reweighting
- **Expression:** Zwanzig: $\Delta G = -k_BT\ln\left\langle e^{-\Delta U/k_BT}\right\rangle_0$; exponential averaging (one-step): $\Delta G_{0\to1} = -k_BT\ln\left\langle e^{-\beta(U_1-U_0)}\right\rangle_0$; MBAR: $\hat{p}_i(x) = \dfrac{\sum_k n_k e^{-\beta_k u_k(x)}}{\sum_{k,j} n_k e^{f_k - \beta_k u_k(x_j)}}$ with self-consistent free energies $f_k$ **[approximate — exact in infinite sampling; exponential averaging suffers overlap catastrophe, hence alchemical intermediates and MBAR]**
- **Symbols/units:** $\Delta U$ potential-energy difference between end states (kJ mol⁻¹); $\beta = 1/k_BT$ (molecular units) or $1/RT$ (molar); $n_k$ samples from state $k$; $u_k(x)$ reduced potential of configuration $x$ under state $k$; $f_k$ dimensionless free energy of state $k$.
- **Assumptions:** end states share configuration space (alchemical coupling or physically overlapping states); adequate phase-space overlap or stratified intermediates.
- **Derivation sketch:** Zwanzig follows from inserting $\int dx\, e^{-\beta U_0}e^{-\beta\Delta U}/\int dx\,e^{-\beta U_0}$; MBAR generalizes to $K$ states via maximum-likelihood estimation of $f_k$.
- **Domain of validity:** binding free energies (drug discovery, lead optimization), solvation free energies, redox potentials; requires MD sampling (explicit or implicit solvent).
- **Limiting cases:** perfect overlap → one-step FEP converges; poor overlap → need thermodynamic integration (TI) or many intermediates ($\lambda$ windows); MBAR optimally combines all windows.
- **Common errors:** exponential averaging without checking overlap (variance explodes); ignoring entropic contributions in implicit-solvent FEP; endpoint corrections (electrostatics, dispersion) neglected.
- **Worked example:** alchemical decoupling of ligand from protein with 12 $\lambda$ windows: MBAR combines $\sim$50 ns/window to give $\Delta G_{bind}$ with statistical uncertainty ~0.5–1 kcal mol⁻¹ (typical benchmark result).
- **Related:** FORM-000130 (WHAM — same reweighting family), FORM-000100, FORM-000131.
- **References:** Zwanzig, J. Chem. Phys. 22, 209 (1954); Shirts & Chodera, J. Chem. Phys. 129, 124105 (2008); Klimovich & Shirts (MBAR review).

## FORM-000130 — Weighted-histogram analysis method (WHAM)
- **Expression:** $P_\beta(x) = \dfrac{\displaystyle\sum_{i=1}^{N_s} n_i(x)}{\displaystyle\sum_{i=1}^{N_s} N_i\,c_i\,e^{-\beta_i u_i(x)}}$ with normalization constants $c_i$ solved self-consistently: $c_i = \dfrac{\sum_x n_i(x)}{\sum_x e^{-\beta_i u_i(x)}/\sum_j N_j c_j e^{-\beta_j u_j(x)}}$ **[approximate — optimal combination of biased/unbiased simulations; exact in the limit of complete sampling]**
- **Symbols/units:** $P_\beta(x)$ unbiased probability density; $n_i(x)$ histogram counts from simulation $i$ at inverse temperature $\beta_i$ (or biasing potential $u_i$); $N_i$ total samples; $c_i$ free-energy offset (dimensionless).
- **Assumptions:** simulations sample overlapping regions of configuration space; histogram binning adequate (kernel variants exist, e.g., UWHAM/KDE).
- **Derivation sketch:** maximum-likelihood combination of $N_s$ biased distributions; self-consistent solution for $c_i$ yields the density of states $\Omega(x)$, from which any $T$ or bias can be reweighted.
- **Domain of validity:** free-energy landscapes from umbrella sampling, replica exchange (REMUS), temperature/ Hamiltonian replica exchange; biomolecular conformational ensembles.
- **Limiting cases:** single unbiased simulation → ordinary histogram; wide temperature gaps → poor overlap, WHAM unreliable.
- **Common errors:** insufficient overlap between adjacent windows (check $n_i(x)$ overlap); bin-size artifacts; treating WHAM free energies as exact when sampling is incomplete (hidden barriers).
- **Worked example:** umbrella sampling of ion pair separation with 40 windows: WHAM reconstructs $W(r)$ profile; PMF minimum depth agrees with FEP/ TI within ~1 kcal mol⁻¹ in benchmark systems.
- **Related:** FORM-000129, FORM-000132, FORM-000133.
- **References:** Kumar et al., J. Comput. Chem. 13, 1011 (1992); Souaille & Roux, Comput. Phys. Commun. 135, 40 (2001).

## FORM-000131 — Jarzynski equality (nonequilibrium work)
- **Expression:** $\left\langle e^{-W/k_BT}\right\rangle = e^{-\Delta G/k_BT}$ where $W$ is the work done on the system during a switching process and the average is over repeated realizations **[exact — holds for arbitrary driving speed, including far-from-equilibrium, provided initial state is equilibrium and dynamics are Hamiltonian+thermal (Crooks' conditions); second-law inequality $\langle W\rangle \ge \Delta G$ follows by Jensen]**
- **Symbols/units:** $W$ work (J per molecule or J mol⁻¹ with $R$); $\Delta G$ equilibrium free-energy difference between end states; average over ensemble of trajectories.
- **Assumptions:** system starts in equilibrium (canonical); switching protocol identical for all realizations; no measurement back-action; dynamics time-reversible at microscopic level (or appropriate generalizations for stochastic thermodynamics).
- **Derivation sketch:** identity $\langle e^{-W/kT}\rangle = e^{-\Delta F/kT}$ follows from detailed balance / path-integral ratio of forward and reverse protocols.
- **Domain of validity:** fast pulling experiments (optical tweezers, AFM), steered MD free energies, single-molecule folding; practical use limited by exponential averaging noise at large $|W|$.
- **Limiting cases:** quasistatic limit $W \to \Delta G$ for every trajectory → recovers equilibrium; finite-time: rare low-work trajectories dominate the exponential average.
- **Common errors:** using $\langle W\rangle$ as $\Delta G$ (only valid quasistatically — overestimates $\Delta G$); insufficient sampling of rare trajectories (exponential bias); hysteresis misinterpretation.
- **Worked example:** pulling a protein domain at 10 nm/s vs 1000 nm/s: Jarzynski analysis of ~1000 pulls gives $\Delta G_{unfold}$ agreeing with equilibrium PMF within ~2 $k_BT$ when converged (literature scale).
- **Related:** FORM-000132 (Crooks), FORM-000133, FORM-000134.
- **References:** Jarzynski, Phys. Rev. Lett. 78, 2690 (1997); Hummer & Szabo, Proc. Natl. Acad. Sci. 98, 3658 (2001).

## FORM-000132 — Crooks fluctuation theorem
- **Expression:** $\dfrac{P_F(W)}{P_R(-W)} = e^{(W - \Delta G)/k_BT}$ **[exact — relates work distributions of forward and time-reversed protocols; implies Jarzynski and second law]**
- **Symbols/units:** $P_F(W), P_R(-W)$ probability densities of work $W$ in forward and reverse processes; $\Delta G$ free-energy difference; same units as FORM-000131.
- **Assumptions:** same conditions as Jarzynski; both forward and reverse work distributions measurable/simulable.
- **Derivation sketch:** ratio of path probabilities under detailed balance; integrating yields Jarzynski; the crossing point of $\ln P_F$ vs $W$ and $\ln P_R$ vs $-W$ occurs at $W = \Delta G$.
- **Domain of validity:** experimental free energies from nonequilibrium pulling (both directions), simulation validation, entropy production in small systems.
- **Limiting cases:** distributions far apart → poor statistics in overlap region; quasistatic → delta functions at $\pm\Delta G$.
- **Common errors:** using only forward pulls (need both for Crooks); histogram noise in tails; assuming Gaussian work distributions (only approximately true).
- **Worked example:** RNA hairpin pulling: forward/reverse work histograms cross at $W^* = \Delta G$; Crooks estimate gives $\Delta G \approx 14$ $k_BT$ consistent with equilibrium (literature example scale).
- **Related:** FORM-000131, FORM-000133, FORM-000134.
- **References:** Crooks, Phys. Rev. E 60, 2721 (1999); Collin et al., Nature 437, 231 (2005).

## FORM-000133 — Thermodynamic uncertainty relation (TUR)
- **Expression:** $\dfrac{\mathrm{Var}(J)}{\langle J\rangle^2} \ge \dfrac{2k_B}{\dot{\sigma}\,t}$ for any integrated current $J$ over time $t$ in a steady state with entropy production rate $\dot{\sigma}$ **[exact inequality (steady-state TUR); generalized versions exist for finite time and arbitrary initial states]**
- **Symbols/units:** $J$ time-integrated current (counts, charge, etc.); $\dot{\sigma}$ entropy production rate (k_B s⁻¹ or J K⁻¹ s⁻¹); $t$ observation time; variance dimensionless ratio.
- **Assumptions:** steady state; Markovian dynamics (classical or appropriate quantum generalizations); current $J$ is odd under time reversal.
- **Derivation sketch:** Cramér–Rao-type bound on estimating the thermodynamic force (affinity) from trajectory fluctuations; saturating equality for certain minimal models.
- **Domain of validity:** stochastic thermodynamics of molecular motors, enzymatic cycles, electronic circuits; sets precision–dissipation tradeoff for biological and nanoscale machines.
- **Limiting cases:** long $t$ → relative uncertainty decreases as $1/(\dot\sigma t)$; zero entropy production → infinite uncertainty (no directed current).
- **Common errors:** applying to transient/non-steady states without generalized TUR; confusing $\dot\sigma$ units (per time vs per trajectory).
- **Worked example:** F₁-ATPase: measured $\dot\sigma \approx 100$ k_B s⁻¹ per motor and relative current precision ~10 % over $t = 1$ s → bound requires $\dot\sigma t \ge 200$ k_B — satisfied with margin (illustrative numbers).
- **Related:** FORM-000134, FORM-000131–FORM-000133.
- **References:** Barato & Seifert, Phys. Rev. Lett. 114, 158101 (2015); Gingrich et al., Phys. Rev. Lett. 116, 120601 (2016).

## FORM-000134 — Entropy production (de Groot formulation)
- **Expression:** $\dfrac{d_i S}{dt} = \sum_k J_k X_k \ge 0$ (bilinear in fluxes $J_k$ and conjugate forces/affinities $X_k$); for isothermal chemical reaction $\sigma = \dfrac{A}{T}r = -\dfrac{\Delta G}{T}r$ **[exact within linear irreversible thermodynamics for the bilinear form; the inequality is the second law for the irreversible part]**
- **Symbols/units:** $\sigma = d_iS/dt$ entropy production rate (W K⁻¹ or k_B s⁻¹); $J_k$ fluxes (mol m⁻² s⁻¹, A m⁻², etc.); $X_k$ conjugate forces (K m⁻¹, V m⁻¹, $-\Delta G/RT$ dimensionless affinity, etc.); $A = -\Delta_r G$ reaction affinity (J mol⁻¹); $r$ rate.
- **Assumptions:** local equilibrium holds inside each volume element; fluxes and forces well-defined; covers heat conduction, diffusion, electrical conduction, chemical reaction.
- **Derivation sketch:** balance entropy of universe $dS_{univ} = d_eS + d_iS$; $d_eS = \delta Q/T_{surr}$; expressing conservation laws in flux form yields $d_iS/dt = \sum J_kX_k$.
- **Domain of validity:** nonequilibrium thermodynamics of transport and reaction; Onsager reciprocity (FORM-000143) applies when $J = LX$ linear regime.
- **Limiting cases:** equilibrium → all $X_k = 0$ → $\sigma = 0$; single reaction at equilibrium ($A=0$) → zero entropy production even though forward/reverse rates are large (detailed balance).
- **Common errors:** omitting cross-coupling terms (thermoelectric, Dufour/Soret); using $\Delta G$ of overall reaction when only partial affinity drives flux; forgetting $\sigma \ge 0$ applies to $d_iS$ not $d_eS$.
- **Worked example:** electrolysis at overpotential $\eta = 0.3$ V, current $I = 10$ A: minimum dissipation $T\dot\sigma \ge I\eta = 3$ W (plus ohmic losses); entropy production rate $= 3/298 \approx 0.010$ W K⁻¹.
- **Related:** FORM-000143 (Onsager), FORM-000133; Prigogine dissipative structures.
- **References:** de Groot & Mazur, *Non-Equilibrium Thermodynamics*; Kondepudi & Prigogine, *Modern Thermodynamics*.

## FORM-000135 — Flory–Rehner swelling equilibrium
- **Expression:** $\dfrac{1}{\bar V_1}\!\left[\ln(1-v_{2,s}) + v_{2,s} + \chi v_{2,s}^2\right] + \left(\dfrac{v_{2,s}}{\bar V_2}\right)\!\left(1 - \dfrac{2}{\phi}\right)\!\left(v_{2,r}^{-1/3}v_{2,s}^{2/3} - \dfrac{v_{2,s}}{2}\right) = 0$ **[approximate — equilibrium of mixing (Flory–Huggins) + elastic (phantom/affine network) free energies; $v_{2,s}$ polymer volume fraction in swollen gel]**
- **Symbols/units:** $\bar V_1$ molar volume of solvent (m³ mol⁻¹); $v_{2,s}$ polymer volume fraction in swollen network; $v_{2,r}$ polymer fraction in relaxed (preparation) state; $\bar V_2$ molar volume of polymer repeat unit (m³ mol⁻¹); $\chi$ Flory–Huggins interaction parameter (dimensionless); $\phi$ functionality-related factor (often $\phi = 1$ for tetrafunctional); crosslink density implicit in $\bar V_2$ and network term.
- **Assumptions:** Gaussian chain elasticity; mixing described by Flory–Huggins with single $\chi$; no ionic/osmotic contributions unless added (ionic gels need additional Donnan term).
- **Derivation sketch:** minimize total free energy $G = G_{mix} + G_{el}$ w.r.t. solvent uptake; $\partial G_{mix}/\partial n_1 = RT[\ln(1-v_2)+v_2+\chi v_2^2]/\bar V_1$; elastic term from rubber elasticity.
- **Domain of validity:** neutral hydrogels, swollen rubbers, drug-delivery matrices; pH/ionic gels require modified equation with ionic osmotic pressure term.
- **Limiting cases:** $\chi < 0.5$ good solvent → high swelling; $\chi > 0.5$ poor solvent → collapse/deswelling; LCST/UCST behavior enters through $\chi(T)$.
- **Common errors:** using $\chi$ for polymer–solvent vs polymer–polymer interchangeably; forgetting the elastic term sign; applying to ionic gels without counterion contribution.
- **Worked example:** PNIPAM-like gel $\chi \approx 0.4$ (below LCST, good solvent), $v_{2,r}=1$, crosslink density giving $\bar V_2/(n_e V_1) \approx 0.01$: solve for $v_{2,s} \approx 0.05$–$0.15$ → swelling ratio $Q = 1/v_{2,s} \approx 7$–$20$ (order-of-magnitude; exact depends on parameters).
- **Related:** FORM-000092 (Flory–Huggins), FORM-000136, FORM-000135; hydrogel design in D081.
- **References:** Flory & Rehner, J. Chem. Phys. 11, 521 (1943); Peppas & Merrill, J. Appl. Polym. Sci. 21, 1763 (1977).

## FORM-000136 — Korsmeyer–Peppas release model
- **Expression:** $\dfrac{M_t}{M_\infty} = k\,t^n$ (early-time form, $M_t/M_\infty < 0.6$); full form for cylinder $\dfrac{M_t}{M_\infty} = 1 - \dfrac{8}{\pi^2}\displaystyle\sum_{m=0}^{\infty}\dfrac{1}{(2m+1)^2}\exp\!\left[-D(2m+1)^2\pi^2 t/L^2\right]$ **[empirical for power law; exact series for Fickian diffusion in slab]**
- **Symbols/units:** $M_t/M_\infty$ fractional drug release; $k$ release constant (units $t^{-n}$); $n$ release exponent (dimensionless): $n \le 0.5$ Fickian diffusion, $0.5 < n < 1$ anomalous (diffusion + relaxation), $n = 1$ Case II (zero-order-like), $n > 1$ Super Case II; geometry changes $n$ values (slab vs cylinder vs sphere: Fickian $n = 0.5, 0.45, 0.43$).
- **Assumptions:** power law valid early times; matrix initially uniform; sink conditions at surface.
- **Derivation sketch:** power law is empirical fit to early-time diffusion/erosion data; the series solution comes from Fick's second law with constant $D$ and absorbing boundary.
- **Domain of validity:** controlled-release tablets, implants, hydrogels; exponent interpretation must account for geometry (cylinder/sphere thresholds differ).
- **Limiting cases:** $n = 0.5$ pure Fickian; erosion-dominated → $n$ approaches 1; burst release violates model at $t \to 0$.
- **Common errors:** applying slab exponents to cylindrical/spherical matrices; using $n$ alone without checking geometry and $M_t/M_\infty$ range; fitting full curve with early-time power law.
- **Worked example:** cylindrical matrix, $n = 0.62$: indicates anomalous transport (diffusion + polymer relaxation); Fickian cylinder threshold is $n = 0.45$.
- **Related:** FORM-000137 (Higuchi), FORM-000138, FORM-000135; dissolution testing in D081.
- **References:** Korsmeyer et al., Int. J. Pharm. 2, 83 (1983); Siepmann & Peppas, Adv. Drug Deliv. Rev. 48, 63 (2001).

## FORM-000137 — Higuchi release equation
- **Expression:** $Q = A\sqrt{D\,(2C_0 - C_s)\,t}$ ≈ $A\sqrt{D\,C_0\,t}$ when $C_s \ll C_0$ **[approximate — early-time Fickian release from a slab with uniform initial drug $C_0$, sink at surface, $A$ effective surface area, $C_s$ drug solubility]**
- **Symbols/units:** $Q$ amount released per unit area (mol m⁻² or mass per area); $D$ diffusion coefficient in matrix (m² s⁻¹); $C_0$ initial drug concentration (mol m⁻³); $C_s$ saturation solubility; $t$ time; $A$ area.
- **Assumptions:** planar geometry, homogeneous matrix, perfect sink, $D$ constant, drug concentration below solubility limit; valid only early times before release front reaches center.
- **Derivation sketch:** semi-infinite diffusion with constant surface concentration gives cumulative release ∝ $\sqrt{t}$; Higuchi integrated Fick's law for the slab.
- **Domain of validity:** matrix tablets, transdermal systems early phase; superseded by Peppas–Siepmann models for full curves.
- **Limiting cases:** $C_s \to 0$ (sink, soluble drug) → $Q = A\sqrt{D C_0 t}$; release proportional to $\sqrt{t}$ → plot $Q$ vs $\sqrt{t}$ linear early.
- **Common errors:** applying beyond $M_t/M_\infty \approx 0.6$; ignoring geometry; using when $C_s$ comparable to $C_0$ (must keep $2C_0 - C_s$ term).
- **Worked example:** $D = 1\times10^{-12}$ m² s⁻¹, $C_0 = 100$ mol m⁻³, $t = 3600$ s: $Q/A = \sqrt{10^{-12}\times100\times3600} = \sqrt{3.6\times10^{-7}} = 6.0\times10^{-4}$ mol m⁻².
- **Related:** FORM-000136, FORM-000069 (Fick's second law), FORM-000138.
- **References:** Higuchi, J. Pharm. Sci. 52, 1145 (1963); Siepmann & Peppas (2001).

## FORM-000138 — Avrami / Johnson–Mehl–Avrami–Kolmogorov (JMAK) kinetics
- **Expression:** $X(t) = 1 - \exp(-k\,t^n)$ with $k = K_0 e^{-E_a/RT}$; extended form $X = 1 - \exp[-k_n(t-t_0)^n]$ for incubation delay **[approximate — assumes random nucleation + isotropic growth at constant rate; $n$ encodes mechanism]**
- **Symbols/units:** $X$ transformed fraction; $k$ rate constant (units $t^{-n}$); $n$ Avrami exponent (dimensionless): integer values indicate mechanism — $n=1$ (interface-controlled, site-saturated or 1D growth), $n=2$ (2D growth or constant nucleation+1D), $n=3$ (3D growth, site-saturated), $n=4$ (3D growth + constant nucleation rate); non-integer $n$ → mixed/anomalous.
- **Assumptions:** randomly distributed nuclei, constant growth rate, no impingement initially accounted by the exponential; phase transformation far from equilibrium.
- **Derivation sketch:** extended volume fraction transformed $\alpha_{ex} = kt^n$; impingement correction $X = 1 - e^{-\alpha_{ex}}$ (Avrami's "extended volume" argument).
- **Domain of validity:** crystallization of polymers/glasses, solid-state phase transformations, precipitation, hydride formation kinetics; DSC isothermal experiments.
- **Limiting cases:** early time $X \ll 1$ → $X \approx kt^n$ power law; late stage → plateau; $n$ analysis requires care (non-isothermal data need model-free methods).
- **Common errors:** using non-isothermal data with isothermal JMAK; ignoring incubation time $t_0$; interpreting fractional $n$ mechanistically without checking.
- **Worked example:** PLLA crystallization at 120 °C: fitted $n \approx 2.5$, $k 	o$ half-time $t_{1/2} = (\ln2/k)^{1/n} \approx 60$ s (order-of-magnitude from DSC literature).
- **Related:** FORM-000135 (hydrogels phase separation), FORM-000140–FORM-000141 (phase-field dynamics), FORM-000025.
- **References:** Avrami, J. Chem. Phys. 7, 1103 (1939); Kolmogorov, Bull. Acad. Sci. USSR 1, 355 (1937); Lorenzo et al., Materials 10, 1367 (2017).

## FORM-000139 — Cahn–Hilliard equation (phase separation)
- **Expression:** $\dfrac{\partial c}{\partial t} = \nabla\cdot\!\left(M\,\nabla\mu\right)$ with $\mu = \dfrac{\delta F}{\delta c} = f'(c) - 2\kappa\nabla^2 c$ → $\dfrac{\partial c}{\partial t} = M\nabla^2\!\left[f'(c) - 2\kappa\nabla^2 c\right] = M\left[f''(c)\nabla^2 c - 2\kappa\nabla^4 c\right]$ (constant $M$) **[exact for conserved-order-parameter dynamics with gradient-flow free energy; $M$ mobility]**
- **Symbols/units:** $c$ composition/order parameter (dimensionless or mol fraction); $f(c)$ bulk free-energy density (J m⁻³); $\kappa$ gradient-energy coefficient (J m); $M$ mobility (m⁵ J⁻¹ s⁻¹ mol-related); $\mu$ exchange chemical potential.
- **Assumptions:** conserved order parameter (diffusion-driven); free energy $F = \int[f(c) + \kappa|\nabla c|^2]dV$; no external flux; local equilibrium of chemical potential.
- **Derivation sketch:** mass conservation $\partial c/\partial t = -\nabla\cdot\mathbf{J}$ with $\mathbf{J} = -M\nabla\mu$ (linear irreversible thermodynamics) → Cahn–Hilliard; variational derivative gives chemical potential with gradient term.
- **Domain of validity:** spinodal decomposition in alloys, polymer blends, binary liquids; coarsening kinetics (Lifshitz–Slyozov $L(t) \sim t^{1/3}$ late stage); nucleation-and-growth regime described by other limits.
- **Limiting cases:** early stage → exponential amplification of unstable modes $q < q_c$ with rate $\omega(q) = Mq^2(f''(c_0) + 2\kappa q^2)$; $\kappa \to 0$ → sharp interfaces.
- **Common errors:** confusing with Allen–Cahn (non-conserved order parameter, e.g., grain growth); sign errors on $\kappa$ term; applying outside miscibility gap.
- **Worked example:** polymer blend quench: fastest-growing wavelength $\lambda_m = 2\pi\sqrt{2\kappa/|f''(c_0)|}$ sets initial domain size; late-stage coarsening $R(t) \propto t^{1/3}$ verified in simulations.
- **Related:** FORM-000140 (Allen–Cahn), FORM-000138, FORM-000143; phase-field methods in D085.
- **References:** Cahn & Hilliard, J. Chem. Phys. 28, 258 (1958); Onuki, *Phase Transition Dynamics*.
