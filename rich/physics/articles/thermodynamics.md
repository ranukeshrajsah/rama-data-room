---
title: "Thermodynamics — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/thermodynamics.md
document_type: document
last_reviewed: 2026-11-30
---
# Thermodynamics — Corpus Notes

> **record_id:** PHYS-ART-THERMO-001
> **record_type:** physics.article
> **topic:** thermodynamics
> **subtopic:** classical_and_statistical
> **tags:** thermodynamics, entropy, ensembles, blackbody, heat
> **confidence:** 0.97
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-002]], [[cite:PHYS-DS-CONST-007]]

## 1. Zeroth and first laws

> **[VERIFIED LAW]** Thermal equilibrium is transitive (zeroth law), enabling empirical temperature $T$ and the ideal-gas law $PV = nRT$ with $R = N_A k_B \approx 8.314\ \mathrm{J\,mol^{-1}K^{-1}}$.

> **[VERIFIED LAW]** First law: $dU = \delta Q - \delta W$ (sign convention: $W$ done *by* system). For quasi-static processes $\delta W = P\,dV$. Internal energy $U$ is a state function; $Q$ and $W$ are path-dependent — a distinction that trips parsers and students alike.

For an ideal gas, $U = U(T)$ only (Joule's law), so $dU = n C_V dT$ with $C_V$ the molar heat capacity at constant volume, and $C_P - C_V = R$ (Mayer's relation). For a monatomic ideal gas $C_V = \tfrac{3}{2}R$, $C_P = \tfrac{5}{2}R$, $\gamma = C_P/C_V = 5/3$.

## 2. Second law and entropy

Clausius and Kelvin–Planck statements are equivalent. Entropy:

$$dS = \frac{\delta Q_{\mathrm{rev}}}{T}, \qquad \Delta S_{\mathrm{univ}} \geq 0$$

> **[VERIFIED LAW]** For an isolated system, entropy never decreases — statistical mechanics derives this from $S = k_B \ln \Omega$ (Boltzmann) with $\Omega$ the number of microstates. [[cite:PHYS-DS-CONST-007]]

> **[APPROXIMATION]** The "entropy of the universe always increases" slogan fails for *local* open systems: a refrigerator decreases the entropy of its contents by exporting heat to the hot reservoir, at the cost of work input. Entropy decreases locally all the time; it increases globally.

## 3. Carnot efficiency and heat engines

> **[DERIVED]** The maximum efficiency of any heat engine operating between reservoirs $T_h$ and $T_c$ (absolute temperatures) is the Carnot efficiency:

$$\eta_{\mathrm{Carnot}} = 1 - \frac{T_c}{T_h}$$

Real engines fall short due to irreversibility (finite-$\Delta T$ heat transfer, friction, turbulence). Practical limits: modern combined-cycle plants reach ~60% of Carnot; automotive Otto cycles ~25–35%.

## 4. Blackbody radiation — a historical derivation chain

Classical Rayleigh–Jeans law predicts spectral radiance $B_\nu \propto \nu^2 T$, which diverges at high frequency — the **ultraviolet catastrophe**.

> **[CONTESTED]** Whether Planck's 1900 quantization hypothesis ($E = h\nu$) was a "discovery" or an ad-hoc mathematical device is a genuine historiographic dispute; Planck himself initially treated it as bookkeeping. [[cite:PHYS-ART-QM-001]]

> **[VERIFIED LAW]** Planck's law (verified to high precision, e.g., by COBE FIRAS):

$$B_\nu(T) = \frac{2h\nu^3}{c^2}\,\frac{1}{e^{h\nu/k_B T} - 1}$$

Wien's displacement law follows: $\lambda_{\max} T = 2.897771955\times10^{-3}\ \mathrm{m\,K}$. Series data: [[cite:PHYS-DS-SERIES-BB-001]]; rendered spectrum `assets/plots/blackbody_spectrum.png`.

## 5. Thermodynamic potentials and identities

$$dU = T\,dS - P\,dV, \qquad dH = T\,dS + V\,dP \;(H = U + PV)$$

$$dF = -S\,dT - P\,dV, \qquad dG = -S\,dT + V\,dP \;(F = U - TS,\; G = H - TS)$$

Maxwell relations (e.g., $\left(\partial T/\partial V\right)_S = -\left(\partial P/\partial S\right)_V$) are exact consequences of $d^2F = d^2U$ equality of mixed partials — a pure mathematical identity, experimentally confirmed indirectly.

> **[DERIVED]** The Gibbs phase rule $F = C - P + 2$ counts intensive degrees of freedom; at the triple point of water ($273.16\ \mathrm{K}$, $611.657\ \mathrm{Pa}$) $F = 0$ — a verified, reproducible fixed point used for temperature calibration.

## 6. Statistical ensembles

| Ensemble | Fixed quantities | Potential |
|---|---|---|
| Microcanonical | $N, V, E$ | $S = k_B \ln \Omega$ |
| Canonical | $N, V, T$ | $F = -k_B T \ln Z$ |
| Grand canonical | $\mu, V, T$ | $\Omega_G = -k_B T \ln \Xi$ |

> **[APPROXIMATION]** Ensemble equivalence holds in the thermodynamic limit ($N \to \infty$). For nanoscale systems — single-molecule pulls, quantum dots — fluctuations between ensembles do *not* vanish, and the choice of ensemble changes predictions. This is a real boundary condition, not pedantry.

## 7. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-002]] | PHYS-DS-CONST-002 | physical_constants | Planck constant (exact) |
| [[cite:PHYS-DS-CONST-007]] | PHYS-DS-CONST-007 | physical_constants | Boltzmann constant (exact) |
| [[cite:PHYS-DS-SERIES-BB-001]] | PHYS-DS-SERIES-BB-001 | charts | blackbody series |
| [[cite:PHYS-DS-CIRC-ROW-000]] | PHYS-DS-CIRC-ROW-000 | circuit_measurement | RC bench row |
| [[cite:PHYS-ART-QM-001]] | PHYS-ART-QM-001 | quantum_mechanics | interpretation disputes |
