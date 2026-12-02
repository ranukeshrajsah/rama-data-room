---
title: "D028 — Electrochemistry and Electrochemical Interfaces"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D028_electrochemistry_interfaces.md
document_type: document
last_reviewed: 2026-11-24
---
# D028 — Electrochemistry and Electrochemical Interfaces
- Domain ID: D028
- Department: VI — Reaction Chemistry and Chemical Dynamics
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 deepening: additional electrochemical
  case studies — RRDE collection efficiency, Tafel/HER overpotential,
  diffusion-limited discharge, coulometric Karl Fischer, Evans-diagram
  corrosion current)
- Prior: 2026-11-24 (v0.3 expansion: electrochemical case studies —
  chlor-alkali, Hall–Héroult, lead-acid, Li-ion diagnostics, CO₂RR,
  corrosion mixed potential)
- Authoring agent: F (specialist agent F)
- Status: draft
- Cross-references: D004, D005, D021, D023, D026, D027, D029, D040, D073, D074, D075, D080, D086, D090

## 1. Definition and scope

Electrochemistry studies the conversion between chemical and electrical
energy — electron-transfer reactions at electrode–electrolyte interfaces —
and the structure and properties of charged interfaces in general. It
bridges thermodynamics (equilibrium potentials), kinetics (rate of charge
transfer), and interfacial physics (the electrical double layer). The
discipline covers batteries and fuel cells (D073, D074), corrosion (D075),
electroanalysis (D023), electrochemical synthesis, and the fundamental
science of interfaces (D057, D058, D059).

Scope: electrode potentials and thermodynamics; the Nernst equation;
Faradaic and non-Faradaic processes; electrode kinetics (Butler–Volmer,
Tafel); mass transport and diffusion layers; the electrical double layer;
reference electrodes; potentiometry and voltammetry; conductivity;
industrial electrolysis; corrosion fundamentals.

## 2. Historical development

- **1780s–1800s**: Galvani's frog-leg experiments; Volta's pile (1800) —
  first continuous current source; Daniell cell (1836) — first practical
  primary battery.
- **1830s**: Faraday's laws of electrolysis (1834): mass deposited ∝
  charge; equivalent weights.
- **1850s–1870s**: Helmholtz (1853) and later Gouy–Chapman–Stern models of
  the double layer; Kohlrausch's conductivity work (molar conductivity,
  independent migration of ions).
- **1889**: Nernst's equation relating potential to concentrations;
  Nernst also won the 1920 Nobel Prize for work on galvanic cells.
- **1905**: Tafel's empirical equation for electrode kinetics.
- **1920s–1940s**: Butler–Volmer formalism; Frumkin, Heyrovsky
  (dropping mercury electrode, polarography — Nobel 1959 with
  Martin), Randles and Sevcik (circular voltammetry theory).
- **1960s–present**: impedance spectroscopy, scanning probe
  electrochemistry, spectroelectrochemistry (SERS, SHINERS), single-
  molecule electrochemistry, operando characterization; battery science
  explosion.

## 3. Thermodynamics of electrochemical cells

### 3.1 Cell conventions

- **Galvanic (voltaic) cell**: spontaneous reaction; chemical → electrical
  energy; cell potential $E_{\text{cell}} > 0$; anode = oxidation,
  cathode = reduction (by IUPAC convention, anode is always where
  oxidation occurs — in a galvanic cell the anode is the negative
  electrode).
- **Electrolytic cell**: non-spontaneous reaction driven by external
  voltage; electrical → chemical energy; anode = oxidation (positive
  electrode under electrolysis).

Cell potential:
$$E_{\text{cell}} = E_{\text{cathode}} - E_{\text{anode}}$$
(all potentials vs the same reference). Gibbs energy:
$$\Delta G = -nFE_{\text{cell}}$$
with $F = 96485.33$ C mol⁻¹, $n$ electrons transferred. Equilibrium
constant:
$$\ln K = \frac{nFE^\circ}{RT} \quad\Longrightarrow\quad
E^\circ = \frac{RT}{nF}\ln K$$
At equilibrium $E_{\text{cell}} = 0$: a concentration cell develops a
potential until the Nernst-predicted equality of half-cell potentials is
reached.

Standard potentials $E^\circ$ (vs SHE = 0.000 V by definition, all at
25 °C, 1 M / 1 atm activities; values from standard tables):

| Couple | $E^\circ$/V |
|--------|-------------|
| Li⁺/Li | −3.04 |
| Zn²⁺/Zn | −0.76 |
| Fe²⁺/Fe | −0.44 |
| Pb²⁺/Pb | −0.13 |
| 2H⁺/H₂ | 0.00 |
| Cu²⁺/Cu | +0.34 |
| Ag⁺/Ag | +0.80 |
| Fe³⁺/Fe²⁺ | +0.77 |
| Cl₂/Cl⁻ | +1.36 |
| O₂/H₂O | +1.23 (acid), +0.40 (base) |

(Representative textbook values; verify against authoritative tables for
precise figures.)

Example: Daniell cell Zn|Zn²⁺||Cu²⁺|Cu: $E^\circ_{\text{cell}} =
0.34 - (-0.76) = 1.10$ V; $\Delta G^\circ = -2F(1.10) = -212$ kJ mol⁻¹.

### 3.2 The Nernst equation

For a half-reaction $\mathrm{Ox} + ne^- \rightleftharpoons \mathrm{Red}$:

$$E = E^\circ - \frac{RT}{nF}\ln\frac{a_{\text{Red}}}{a_{\text{Ox}}}
= E^\circ - \frac{RT}{nF}\ln Q_{\text{half}}$$

For a full cell with reaction quotient $Q$:

$$E = E^\circ - \frac{RT}{nF}\ln Q
= E^\circ - \frac{0.05916}{n}\log_{10}Q \quad (T = 298.15\ \mathrm{K})$$

The coefficient $2.303RT/F = 0.05916$ V at 25 °C — the famous "59 mV"
rule. The full temperature-dependent form:

$$E(T) = E^\circ(T) - \frac{RT}{nF}\ln Q$$

Applications:
- **Concentration cells**: same electrode both sides; $E = -(RT/nF)\ln
  (c_2/c_1)$ for a single ion; measured EMF gives activities directly.
- **pH dependence**: for O₂/H₂O, $E = 1.229 - 0.0591\,\mathrm{pH}$
  (at p(O₂)=1 atm); every pH unit shifts potential by 59.1 mV — basis of
  pH measurement and Pourbaix diagrams.
- **Nernst–Planck/transport**: concentration at the electrode surface
  differs from bulk during current flow — see §5.

**Worked examples.**

*Concentration cell.* Cu|Cu²⁺(0.10 M)||Cu²⁺(1.00 M)|Cu at 25 °C:
$E = (0.05916/2)\log(1.00/0.10) = 0.02958 \times 1 = 0.0296$ V — the
dilute side is the anode (oxidation), the concentrated side the cathode.

*O₂/H₂O at pH 7, p(O₂) = 0.21 atm.* For O₂ + 4H⁺ + 4e⁻ → 2H₂O,
$Q = 1/(p_{O_2}\,a_{H^+}^4)$; $\log Q = -\log 0.21 - 4\log(10^{-7})
= 0.68 + 28 = 28.68$:
$E = 1.229 - (0.05916/4)(28.68) = 1.229 - 0.424 = 0.805$ V vs SHE —
the familiar ~0.80 V value of the oxygen electrode in air-saturated
neutral water (basis of biological redox potentials, D031).

*Zn²⁺/Zn at $[\mathrm{Zn^{2+}}] = 0.01$ M.* $E = -0.76 -
(0.05916/2)\log(1/0.01) = -0.76 - 0.02958 \times 2 = -0.819$ V vs SHE —
the metal is a stronger reductant at lower ion activity.

### 3.3 Electrolysis and Faraday's laws

- First law: mass $m$ of substance produced at an electrode is
  proportional to charge $Q$ passed: $m = (M/nF)Q$ where $M$ is molar
  mass, $n$ electrons per ion.
- Second law: masses produced at different electrodes are in ratio of
  their chemical equivalents.
- $Q = It$ (C); one mole of electrons = 1 faraday = 96485 C.
  Examples: electrolysis of water (2H₂O → 2H₂ + O₂) needs 2 e⁻ per H₂;
  Al³⁺ + 3e⁻ → Al needs 3 F per mol.
- **Current efficiency** $\eta = m_{\text{actual}}/m_{\text{theoretical}}$;
  side reactions (H₂ evolution during metal deposition) reduce it.
- Decomposition voltage: minimum applied voltage = thermodynamic
  decomposition potential plus overpotentials (§5).

**Worked example.** Electrolysis of aqueous CuSO₄ with inert electrodes
at I = 10.0 A for t = 2.00 h. Charge passed $Q = It = 72000$ C =
0.746 mol e⁻. Cathode: $\mathrm{Cu^{2+} + 2e^- \to Cu}$ → theoretical
Cu = 0.746/2 = 0.373 mol × 63.55 g mol⁻¹ = 23.7 g. If current
efficiency is 90% (some H₂ evolution competes), actual deposit ≈
21.3 g. At the anode $2\mathrm{H_2O} \to \mathrm{O_2} + 4\mathrm{H^+}
+ 4\mathrm{e^-}$: O₂ evolved = 0.746/4 = 0.187 mol → 4.17 L at STP
(22.4 L mol⁻¹). This illustrates why "electrolysis of CuSO₄ solution"
actually plates copper while evolving oxygen — the salt is a spectator.

## 4. Electrode–electrolyte interface: the electrical double layer

At a charged metal–solution interface, charge separation creates an
interfacial region with capacitance — the **double layer**.

### 4.1 Models

- **Helmholtz layer** (1853): compact layer of specifically adsorbed ions
  at distance $d \approx 0.3$–0.5 nm; capacitance $C_H = \varepsilon_0
  \varepsilon_r/d$ — for water ($\varepsilon_r \approx 78$),
  $C_H \approx 10$–50 µF cm⁻² (order of magnitude).
- **Gouy–Chapman diffuse layer**: thermal motion spreads counterions
  over Debye length $\lambda_D = \sqrt{\varepsilon_0\varepsilon_r k_BT/(2N_Ae^2 I)}$;
  for 0.1 M 1:1 electrolyte in water at 25 °C, $\lambda_D \approx 1$ nm.
- **Stern layer**: compact (Helmholtz-like) inner layer + diffuse outer
  layer; total capacitance combines them in series:
  $1/C = 1/C_S + 1/C_{GC}$.
- **Specific adsorption**: ions chemisorb/adsorb in inner Helmholtz plane
  (IHP), affecting potentials of zero charge (PZC) and catalytic activity.
- **Zeta potential** $\zeta$: potential at the slipping plane; governs
  colloid stability (D057) — $\zeta > 30$ mV typically confers stability.

### 4.2 Interfacial thermodynamics

- **Electrocapillary curve**: surface tension $\gamma$ vs applied
  potential $E$ shows a maximum at the **potential of zero charge (PZC)**;
  Lippmann equation: $d\gamma/dE = -\sigma$ (surface charge density).
- Double-layer capacitance typically 10–100 µF cm⁻² for smooth metal
  electrodes (order of magnitude; roughness and adsorption increase it).
- PZC depends on metal, crystal face, and specifically adsorbing species;
  e.g., polycrystalline Au PZC ≈ 0.2–0.5 V vs SHE (range reported,
  (unverified) exact value depends on surface prep).

## 5. Electrode kinetics

### 5.1 Butler–Volmer equation

For a single electron-transfer step Ox + e⁻ ⇌ Red at an electrode,
with overpotential $\eta = E - E_{\text{eq}}$:

$$i = i_0\left[\exp\left(\frac{\alpha_a F\eta}{RT}\right)
- \exp\left(-\frac{\alpha_c F\eta}{RT}\right)\right]$$

- $i$ — current density (A cm⁻² or A m⁻²); $i_0$ — exchange current
  density (A cm⁻²) — the equilibrium rate of forward/backward electron
  transfer.
- $\alpha_a + \alpha_c = 1$ for a one-step one-electron process;
  symmetry factor $\alpha \approx 0.5$ typically.
- At $\eta = 0$: net $i = 0$ but microscopic forward/reverse fluxes are
  equal and equal to $i_0/F$ mol cm⁻² s⁻¹.
- Cathodic ($\eta<0$) and anodic ($\eta>0$) branches describe reduction
  and oxidation respectively.
- $i_0$ is the kinetic fingerprint: fast ET (Pt, ferrocene) gives
  $i_0 \sim 10^{-3}$–$10^{-1}$ A cm⁻²; slow ET gives $i_0 \ll 10^{-6}$
  A cm⁻². Values are system-specific; consult literature.

Large-overpotential (Tafel) limits: for $|\eta|$ large,
$$\eta = a + b\log|i|$$
Tafel slope $b = 2.303RT/(\alpha n F)$: at 25 °C, $b \approx 59.2/(\alpha n)$
mV per decade for a one-electron step — e.g., $b \approx 118$ mV/dec for
$\alpha=0.5$, $n=1$ (and ~60 mV/dec for a two-electron step with
$\alpha=0.5$, $n=2$). Deviation from Tafel linearity signals mechanism
change (multistep ET, film formation, mass transport).

### 5.2 Mass transport and limiting current

Current is limited by how fast species reach the electrode:

- **Diffusion layer**: near the electrode a concentration gradient forms;
  thickness $\delta$ depends on convection. Nernst diffusion-layer model:
  $i_L = nFAD_C/\delta$ for a planar electrode, where $D_C$ is diffusion
  coefficient (~10⁻⁵ cm² s⁻¹ for small ions in water at 25 °C,
  order of magnitude), $C$ bulk concentration, $A$ area.
- **Koutecký–Levich**: mixed kinetic–diffusion control,
  $1/i = 1/i_k + 1/i_L$.
- **Rotating disk electrode (RDE)**: defined hydrodynamics give Levich
  equation $i_L = 0.620\,nFAD^{2/3}\omega^{1/2}\nu^{-1/6}C$ ($\omega$ in
  rad s⁻¹, $\nu$ kinematic viscosity) — standard for extracting
  $k^0$ (standard rate constant) and $\alpha$ from Koutecký–Levich plots.
- **Microelectrodes**: radial diffusion dominates; steady-state sigmoidal
  voltammograms; useful in resistive media and single-entity studies.

### 5.3 Cyclic voltammetry (CV)

Triangular potential scan at a stationary electrode; current vs potential
shows cathodic/anodic peaks for reversible couples. For a reversible,
diffusion-controlled system at 25 °C:

$$i_p = 2.69\times10^5\,n^{3/2}A D^{1/2}C v^{1/2}$$

(Randles–Sevcik equation; $i_p$ in A, $A$ cm², $D$ cm² s⁻¹, $C$ mol cm⁻³,
$v$ V s⁻¹.) Peak separation $\Delta E_p = E_{pa}-E_{pc} \approx 59/n$ mV
for reversible systems; larger separation indicates quasi-reversible or
irreversible kinetics. $E_{1/2} = (E_{pa}+E_{pc})/2$ approximates the
formal potential. Scan-rate dependence: $i_p \propto v^{1/2}$ for
diffusion control, $\propto v$ for surface-confined species.

Mechanistic diagnostics: EC (follow-up chemistry shifts peaks), ECE
(two electron transfers), EE (two independent ETs), catalytic EC′
(current enhancement), adsorption pre/post peaks.

### 5.4 Worked examples

*Butler–Volmer numeric.* $i_0 = 1.0\times10^{-3}$ A cm⁻², $\alpha = 0.5$,
$T = 298$ K, one-electron process. At $\eta = +0.118$ V (anodic):

$$i = i_0\left[e^{\alpha F\eta/RT} - e^{-\alpha F\eta/RT}\right]
= 10^{-3}\left[e^{2.30} - e^{-2.30}\right]
\approx 10^{-3}(9.97 - 0.10) \approx 9.9\times10^{-3}\ \mathrm{A\,cm^{-2}}$$

At this overpotential the anodic branch dominates (~100× i₀), so Tafel
behavior applies: $\eta = b\log(i/i_0)$ with $b \approx 118$ mV/dec —
increasing $\eta$ by one Tafel slope multiplies the net current by ten.

*Randles–Ševčík peak current.* Reversible CV of 1 mM ferricyanide-type
redox couple: $n=1$, $A = 0.0707$ cm² (3 mm diameter disk), $D =
7\times10^{-6}$ cm² s⁻¹, $C = 10^{-6}$ mol cm⁻³ (1 mM), scan rate $v =
0.10$ V s⁻¹:

$$i_p = 2.69\times10^5 \times 1 \times 0.0707 \times
\sqrt{7\times10^{-6}} \times 10^{-6} \times \sqrt{0.10}$$
$$= 2.69\times10^5 \times 0.0707 \times 2.65\times10^{-3} \times
10^{-6} \times 0.316 \approx 1.6\times10^{-5}\ \mathrm{A} \approx 16\ \mu\mathrm{A}$$

Typical of reversible couples at mM concentrations on mm electrodes.
Peak separation should be ≈59 mV for n = 1; a measured 65–70 mV
indicates quasi-reversibility.

*Levich check (RDE).* For the same species on a rotating disk with
$\omega = 100$ rad s⁻¹, $\nu = 0.01$ cm² s⁻¹ (water):
$i_L = 0.620\,nFAD^{2/3}\omega^{1/2}\nu^{-1/6}C$. With
$D^{2/3} = (7\times10^{-6})^{2/3} \approx 3.7\times10^{-4}$ cm^{4/3}
s^{-2/3}, $\omega^{1/2} = 10$, $\nu^{-1/6} = 0.01^{-1/6} \approx 2.15$:

$$i_L \approx 0.620 \times 96485 \times 0.0707 \times
3.7\times10^{-4} \times 10 \times 2.15 \times 10^{-6}
\approx 3.3\times10^{-5}\ \mathrm{A}$$

A plateau current of tens of µA at these conditions is typical;
Koutecký–Levich extrapolation ($1/i$ vs $\omega^{-1/2}$) separates the
kinetic current $i_k$ from $i_L$ and yields $k^0$.

*Charge-transfer resistance.* $R_{ct} = RT/(nFi_0)$: for $i_0 =
10^{-3}$ A cm⁻², n = 1, $R_{ct} = 0.0257/10^{-3} = 25.7\ \Omega\,
\mathrm{cm^2}$ (area-normalized). Slow ET ($i_0 \sim 10^{-9}$) gives
$R_{ct} \sim 25\ \mathrm{M}\Omega\,\mathrm{cm^2}$ — the origin of huge
Tafel overpotentials for reactions like HER on most metals.

## 6. Non-Faradaic processes and interfacial structure

- **Double-layer charging**: $i = C_{dl}\,dE/dt$; capacitive current in
  CV is rectangular background; $C_{dl}$ measured by impedance or
  chronocoulometry.
- **Adsorption**: underpotential deposition (UPD) of monolayers
  (e.g., H on Pt, Cu on Au) reveals surface crystallography; stripping
  peaks quantify adsorbate coverage.
- **Electrochemical impedance spectroscopy (EIS)**: apply small AC
  perturbation, measure impedance $Z(\omega) = Z' + iZ''$; Randles
  circuit (solution resistance $R_s$ + parallel $C_{dl}$/$R_{ct}$ + Warburg
  diffusion element) extracts $R_{ct}$ (charge-transfer resistance,
  related to $i_0$ via $R_{ct} = RT/(nFi_0)$ at equilibrium) and $C_{dl}$.
- **Pseudocapacitance**: faradaic processes that store charge
  reversibly (e.g., RuO₂, MnO₂ in supercapacitors; transition-metal
  oxide battery electrodes).

### 6.1 Double-layer capacitance by chronocoulometry

A potential step into the non-Faradaic region produces a current
$i = C_{dl}\,dE/dt$ that is constant for a linear sweep and decays as
a power law after a step. In **chronocoulometry**, stepping the
potential by ΔE and integrating charge gives

$$Q(t) = Q_{dl} + Q_{ads} + \frac{2nFAD^{1/2}C}{\pi^{1/2}}\,t^{1/2}$$

where $Q_{dl} = C_{dl}\Delta E$ is the double-layer charge,
$Q_{ads}$ accounts for adsorbed intermediates (appears as an
instantaneous offset proportional to coverage), and the $t^{1/2}$
term is diffusion-controlled faradaic charge (Cottrell form,
§14.4). Plotting Q vs $t^{1/2}$ separates interfacial charging from
faradaic processes — a standard diagnostic for distinguishing
adsorption pseudocapacitance (fast, potential-dependent) from true
double-layer capacitance. For a clean Au electrode in 0.1 M
HClO₄ at 25 °C, $C_{dl} \approx 20$–40 µF cm⁻² (roughness-corrected;
order-of-magnitude, face- and electrolyte-dependent).

## 7. Reference electrodes and practical measurements

- **SHE** (standard hydrogen electrode): Pt/H₂(1 atm)/H⁺(1 M), $E=0$ by
  definition; impractical, used only as reference scale.
- **Ag/AgCl**: Ag|AgCl|KCl(sat'd); $E \approx +0.197$ V vs SHE at 25 °C
  (saturated KCl; value depends on KCl concentration — e.g., 3 M KCl
  ~+0.210 V; (unverified) exact figures vary by source).
- **Saturated calomel electrode (SCE)**: Hg/Hg₂Cl₂/KCl(sat); $E \approx
  +0.241$ V vs SHE.
- **pH glass electrode**: $E = E^0 - (2.303RT/F)\,\mathrm{pH}$; Nernstian
  slope 59.16 mV/pH at 25 °C (practical electrodes ~58–59 mV/pH); used
  with reference electrode; calibrated with standard buffers.
- **Ion-selective electrodes (ISE)**: membrane potential follows Nernst
  for target ion: $E = E^0 + (RT/z_iF)\ln a_i$; selectivity coefficients
  $K^{pot}_{i,j}$ quantify interference; applications in environmental
  (D041, D044, D080) and clinical (D035) analysis.

## 8. Solution conductivity

- **Molar conductivity** $\Lambda_m = \kappa/c$ where $\kappa$ is
  conductivity (S m⁻¹ or S cm⁻¹) and $c$ concentration (mol m⁻³ or
  mol L⁻¹); units S cm² mol⁻¹.
- **Kohlrausch's law of independent migration**: at infinite dilution,
  $\Lambda_m^\circ = \lambda_+^\circ + \lambda_-^\circ$ — ions migrate
  independently.
- Strong electrolytes: $\Lambda_m$ decreases linearly with $\sqrt{c}$
  (Kohlrausch square-root law) due to interionic attraction;
  $\Lambda_m = \Lambda_m^\circ - K\sqrt{c}$.
- Weak electrolytes: $\Lambda_m$ rises steeply with dilution (Ostwald
  dilution law); $K_a = c\Lambda_m^2/(\Lambda_m^\circ-\Lambda_m)$ gives
  dissociation constants — historical method for weak acids.
- Applications: water purity (D080), corrosion monitoring, conductometric
  titrations, CO₂/carbonate speciation.

### 8.1 Worked examples

*Ostwald dilution law for a weak acid.* Acetic acid at c = 0.100 mol L⁻¹
has measured molar conductivity $\Lambda_m = 4.6$ S cm² mol⁻¹
(illustrative); limiting value $\Lambda_m^\circ = 390.6$ S cm² mol⁻¹
(H⁺ + CH₃COO⁻). Then

$$K_a = \frac{c\,\Lambda_m^2}{\Lambda_m^\circ(\Lambda_m^\circ - \Lambda_m)}
= \frac{0.100 \times 4.6^2}{390.6 \times 386.0}
\approx 1.4\times10^{-5}$$

— close to the accepted $K_a \approx 1.8\times10^{-5}$ (pKa ≈ 4.75) of
acetic acid; the small discrepancy reflects rounding of the illustrative
$\Lambda_m$ (this is the classic conductometric determination; modern
pKa ≈ 4.75). The degree of
dissociation $\alpha = \Lambda_m/\Lambda_m^\circ = 4.6/390.6 \approx
1.2\%$ — the vast majority of acetic acid is undissociated, which is
why weak electrolytes need the Ostwald treatment rather than Kohlrausch's.

*Debye length.* For a 1:1 electrolyte at ionic strength I (mol L⁻¹),
$\lambda_D \approx 0.304/\sqrt{I}$ nm in water at 25 °C: 0.1 M NaCl →
$\lambda_D \approx 0.96$ nm; seawater (I ≈ 0.7 M) → ≈0.36 nm. The
screening length controls everything from double-layer thickness to
colloid stability (D057) and the range of electrostatic interactions
in proteins (D031).

## 9. Structure–property relations at interfaces

- **Work function** $\Phi$: energy to remove electron from metal to vacuum;
  sets absolute potential scale; varies with crystal face (e.g., poly-
  crystalline Au ~5.1–5.4 eV, (unverified) face-dependent).
- **Overpotential** $\eta$: extra driving force needed beyond thermodynamic
  potential due to slow kinetics; large for H₂/O₂ on most metals
  (except Pt-group); small on Pt (her catalysts).
- **Catalytic activity** correlates with adsorption strength: Sabatier
  principle — optimal intermediate binding (too weak = no activation,
  too strong = poisoning); volcano-plot relations in catalysis (D029).
- **Crystal face effects**: Pt(111) vs Pt(100) show different H-UPD
  charges and ORR activity; single-crystal studies reveal structure
  sensitivity.
- **Solvent window**: water stable ~0–1.23 V vs SHE at pH 0
  (narrower at neutral: −0.41 to +0.82 V at pH 7); nonaqueous solvents
  (MeCN ~−3 to +3 V window) enable wider electrochemistry (D073).

## 10. Applications

- **Batteries/fuel cells**: Li-ion (D073), lead-acid, NiMH, flow
  batteries; electrode materials characterized by CV, EIS, GITT.
- **Electroanalysis**: potentiometry (pH, ISE), voltammetry
  (trace metals, neurotransmitters — D023, D035), coulometry, stripping
  analysis (trace-level preconcentration), amperometric sensors.
- **Electrosynthesis**: chlor-alkali (membrane cells), aluminum
  electrolysis (Hall–Héroult, ~4–5 V cell voltage), organic electrosynthesis
  (paired electrolysis, mediated electrosynthesis — green chemistry D049).
- **Corrosion**: mixed-potential theory; Pourbaix diagrams predict
  immunity/passivity/active corrosion domains (D075).
- **Supercapacitors/electrochromics**: pseudocapacitive oxides,
  conducting-polymer films (D070).
- **Photoelectrochemistry**: semiconductor electrodes for solar fuels
  (D074).

## 11. Safety

- Electrolysis cells can generate H₂/O₂ mixtures (explosion risk) —
  vent properly, avoid ignition sources.
- High currents/voltages: shock hazard, thermal runaway in batteries;
  Li-ion thermal runaway releases toxic gases — handle per manufacturer
  SDS.
- Mercury-containing reference electrodes (SCE) require spill procedures.
- Electroplating baths contain cyanides/heavy metals — standard chemical
  hygiene; never mix oxidizer and reductant half-cells.
- Corrosion products and battery electrolytes (H₂SO₄, HF in some Li
  chemistries) are corrosive — PPE required.

## 12. Frontier research

- Single-entity electrochemistry: stochastic collision of nanoparticles/
  molecules at micro/nanoelectrodes; electrocatalysis at single sites.
- Operando/in situ spectroscopy coupling (ATR-FTIR, Raman, XAS) to
  interfacial intermediates during turnover.
- Beyond-equilibrium electrochemistry: hot-electron-driven reactions,
  plasmonic electrochemistry, electrochemical CO₂ reduction mechanisms.
- Solid-electrolyte interfaces (SEI) in batteries: dynamic structure,
  additives, operando formation.
- Molecular electronics and redox-active monolayers; electrochemical
  control of magnetism and chirality.

## 13. Cross-disciplinary connections

- **D026**: kinetics foundation — Butler–Volmer is interface TST.
- **D004/D005**: thermodynamics of cells, concentration dependence.
- **D023**: electroanalytical methods (this domain's experimental arm).
- **D029**: electrocatalysis is heterogeneous catalysis at electrodes.
- **D073/D074**: batteries, fuel cells, solar fuels.
- **D075**: corrosion and protection.
- **D080**: water conductivity and electrolysis.
- **D086/D090**: mass spec and microscopy of interfaces.

## 14. Additional worked electrochemical problems

This section collects longer multi-step problems that combine the
equations of §3–§8, as encountered in electrochemistry courses and in
the interpretation of real cell data.

### 14.1 Full-cell EMF, ΔG°, and equilibrium constant

Daniell cell Zn|Zn²⁺(0.50 M)||Cu²⁺(0.010 M)|Cu at 25 °C. The cell
reaction is $\mathrm{Zn + Cu^{2+} \to Zn^{2+} + Cu}$ with
$Q = [\mathrm{Zn^{2+}}]/[\mathrm{Cu^{2+}}] = 0.50/0.010 = 50$.

$$E = E^\circ - \frac{0.05916}{2}\log Q
= 1.10 - 0.02958 \times \log 50 = 1.10 - 0.02958 \times 1.699
= 1.10 - 0.050 = 1.05\ \mathrm{V}$$

$$\Delta G = -nFE = -2 \times 96485 \times 1.05
\approx -203\ \mathrm{kJ\,mol^{-1}}$$

The standard equilibrium constant from $E^\circ = 1.10$ V:

$$\log K = \frac{nE^\circ}{0.05916} = \frac{2 \times 1.10}{0.05916}
\approx 37.2 \;\Rightarrow\; K \approx 1.6\times10^{37}$$

— effectively irreversible; the cell runs until Cu²⁺ is essentially
exhausted, which is why the Daniell cell was a practical battery.
Consistency check: at equilibrium $E = 0$ requires $\log Q =
nE^\circ/0.05916 = 37.2$, i.e. $[\mathrm{Zn^{2+}}]/[\mathrm{Cu^{2+}}]
\approx 10^{37}$ — the cell "runs out" of Cu²⁺ long before that ratio
is approached, as expected for a battery discharged to cutoff.

### 14.2 Concentration dependence of a redox couple (Pourbaix-style)

For $\mathrm{Fe^{3+} + e^- \rightleftharpoons Fe^{2+}}$, $E^\circ =
+0.77$ V vs SHE. At equal activities $E = 0.77$ V. If the solution is
mostly Fe²⁺, e.g. $[\mathrm{Fe^{2+}}]/[\mathrm{Fe^{3+}}] = 10$:

$$E = 0.77 - 0.05916\log\frac{[\mathrm{Fe^{2+}}]}{[\mathrm{Fe^{3+}}]}
= 0.77 - 0.05916 \times 1 = 0.711\ \mathrm{V}$$

Each decade of reduction lowers the potential by 59 mV — the origin of
the sloping lines in Pourbaix diagrams for dissolved couples (D075).
For couples involving H⁺ or OH⁻ (e.g., O₂/H₂O, metal oxides), pH adds a
parallel −59.16 mV per pH unit term per proton involved.

### 14.3 pH measurement with a glass electrode

A glass pH electrode responds to H⁺ activity as
$E_{glass} = E^\circ_{glass} - 0.05916\,\mathrm{pH}$ (vs SHE scale);
the measured cell EMF against an Ag/AgCl reference therefore changes by
59.16 mV per pH unit — decreasing EMF as pH increases in the usual
wiring convention. The electrode is calibrated against standard buffers
because $E^\circ_{glass}$ (which includes the internal filling
solution and junction potentials) is not known a priori: a pH 4.00
buffer reads $E_4$ and a pH 7.00 buffer reads $E_7$, and the slope
$(E_4 - E_7)/3$ should be ≈59 mV/pH (a slope of ~58–59 confirms a
healthy electrode; deviation indicates aging or junction problems).
For an unknown reading $E_x$ bracketed by the two buffers:

$$\mathrm{pH}_x = 4.00 + \frac{E_4 - E_x}{(E_4 - E_7)/3}$$

— the two-point calibration eliminates the unknown offset entirely.
Combined glass–reference cells achieve ±0.01–0.02 pH in good practice
and remain the workhorse of environmental and clinical monitoring
(D035, D080).

### 14.4 Chronoamperometry (Cottrell equation)

Stepping a planar electrode to a potential where the redox couple is
fully diffusion-limited gives a current that decays as
$t^{-1/2}$:

$$i(t) = \frac{nFAD^{1/2}C}{\pi^{1/2}t^{1/2}}$$

With $n=1$, $A = 0.0707$ cm², $D = 7\times10^{-6}$ cm² s⁻¹,
$C = 10^{-6}$ mol cm⁻³:

$$i(t) = \frac{96485 \times 0.0707 \times (7\times10^{-6})^{1/2}
\times 10^{-6}}{\sqrt{\pi}\,t^{1/2}}
= \frac{1.81\times10^{-5}}{1.772\,t^{1/2}}
\approx 1.0\times10^{-5}\,t^{-1/2}\ \mathrm{A}$$

So i ≈ 10 µA at t = 1 s, 3.2 µA at 10 s, 1.0 µA at 100 s. Plotting
i vs $t^{-1/2}$ gives a straight line through the origin; its slope
yields $D$ if C is known — this is how diffusion coefficients of
redox-active species are measured. Integration gives the charge passed
$Q = 2\,nFAD^{1/2}C\,t^{1/2}/\pi^{1/2}$, underpinning chronoamperometric
determination of n and D (D023).

### 14.5 Water electrolysis: thermodynamics vs practice

Overall: $2\,\mathrm{H_2O} \to 2\,\mathrm{H_2} + \mathrm{O_2}$. At pH 0
with unit gas pressures, $E^\circ_{cell} = 1.229 - 0.000 = 1.229$ V
(anode O₂/H₂O +1.229 V, cathode H⁺/H₂ 0.000 V), and
$\Delta G^\circ = -nFE = -4 \times 96485 \times 1.229 = -474$ kJ per
2 mol H₂O → **237 kJ mol⁻¹ of H₂** (the Gibbs free energy minimum).

Real electrolyzers run at ~1.8–2.0 V because of activation overpotentials
(HER ~0.05–0.3 V on Pt-group catalysts, OER ~0.3–0.5 V — highly
catalyst-dependent, see D029) plus ohmic losses. At 1.9 V the electrical
energy per mole of H₂ is $2F \times 1.9 = 366$ kJ — about 65% of the
thermodynamic minimum is useful energy, the rest lost as heat; the
electrical efficiency vs the higher heating value of H₂ (286 kJ mol⁻¹)
is ~78%. This voltage penalty is precisely why OER catalysts are a
major research frontier (D073, D074).

### 14.6 Decomposition voltage including overpotentials

For aqueous HCl electrolysis ($2\mathrm{HCl} \to \mathrm{H_2} +
\mathrm{Cl_2}$ at unit activities, 25 °C):

- Cathode: $2\mathrm{H^+} + 2e^- \to \mathrm{H_2}$, $E^\circ_c = 0.000$ V.
- Anode: $2\mathrm{Cl^-} \to \mathrm{Cl_2} + 2e^-$,
  $E^\circ_a = +1.36$ V vs SHE.
- Thermodynamic decomposition voltage: $E_{dec} = E^\circ_a - E^\circ_c
  = 1.36$ V.
- Real cell at practical current density: HER overpotential on Ni
  ~0.1–0.3 V at ~0.5 A cm⁻²; chlorine overpotential on DSA ~0.05–0.1 V;
  ohmic drop across diaphragm + electrolyte ~0.2–0.4 V for a
  concentrated-acid cell. Total cell voltage ≈ 1.8–2.2 V — consistent
  with industrial chlor-alkali practice (§15.1).
- Energy balance check: at 2.0 V, energy per mole of Cl₂ produced
  (2 e⁻ per Cl₂) is $2F \times 2.0 = 386$ kJ mol⁻¹ vs the thermodynamic
  minimum $2F \times 1.36 = 263$ kJ mol⁻¹ → ~68% voltage efficiency;
  the 32% penalty is the irreducible cost of finite-rate electrodes,
  exactly quantified by Butler–Volmer + ohmic terms.

## 15. Electrochemical case studies

This section works through representative industrial and analytical
systems, applying the thermodynamic, kinetic, and interfacial tools of
§3–§8 in the style of Bard & Faulkner problem sets.

### 15.1 Chlor-alkali membrane cell

Production of NaOH + Cl₂ + H₂ from brine:

- Cathode (Ni or Ni-based, hydrogen evolution):
  $2\mathrm{H_2O} + 2e^- \to \mathrm{H_2} + 2\mathrm{OH^-}$
  ($E^\circ \approx -0.83$ V vs SHE at pH 14, 25 °C — computed from
  $E = 0 - 0.05916\,\mathrm{pH} = -0.828$ V).
- Anode (DSA — dimensionally stable anode, Ti/RuO₂–IrO₂):
  $2\mathrm{Cl^-} \to \mathrm{Cl_2} + 2e^-$
  ($E^\circ \approx +1.36$ V vs SHE; overpotential on DSA ~50–100 mV,
  vastly lower than on graphite, which is why DSA displaced graphite
  anodes historically).
- Overall cell voltage: thermodynamic decomposition ≈ 2.2 V plus
  overpotentials and ohmic drop through the Nafion membrane (which
  conducts H⁺/Na⁺ but excludes Cl₂) and brine gaps → practical cell
  voltage ~3.0–3.6 V, current densities ~4–6 kA m⁻² (order-of-magnitude
  ranges; modern cells optimize down toward 3.0 V).
- Faraday bookkeeping: 1 mol e⁻ produces 1 mol OH⁻ (→ 1 mol NaOH with
  co-produced Na⁺), ½ mol H₂, and ½ mol Cl₂. At 500 kA a modern cell
  produces roughly 18 t/day Cl₂-equivalent (order-of-magnitude; verify
  per plant data). Current efficiency ~96–97% — the main loss is
  oxygen evolution at the anode when [Cl⁻] drops, which is why brine is
  kept concentrated and pH-controlled (the membrane prevents Cl₂
  reaching the cathode where it would comproportionate to Cl⁻/OCl⁻).
- Membrane function is interfacial: the perfluorosulfonic acid membrane
  has fixed negative sulfonate groups that exclude anions (Donnan
  exclusion) — Cl₂ crossover is a *selectivity* problem solved by
  membrane chemistry, not by electrode kinetics.

### 15.2 Aluminum electrolysis (Hall–Héroult)

Al₂O₃ dissolved in molten cryolite (Na₃AlF₆) at ~950–970 °C:

- Anode (carbon blocks, consumed): $2\mathrm{O^{2-}} \to \mathrm{O_2} + 4e^-$
  (overall anode reaction produces CO₂ via carbon oxidation in practice:
  $\mathrm{C + 2O^{2-} \to CO_2 + 4e^-}$).
- Cathode (carbon lining): $	frac{4}{3}\mathrm{Al^{3+}} + 4e^- \to
  \tfrac{4}{3}\mathrm{Al}$ (simplified; actual speciation is complex
  fluoroaluminate ions — the bath chemistry is an active research area).
- Cell voltage ~4.0–4.5 V per cell; ~400–500 kA lines; power
  consumption ~13–14 kWh per kg Al (industry benchmark; verify current
  figures) — the dominant energy cost because the thermodynamic
  decomposition potential (~1.7 V for the overall
  $2\mathrm{Al_2O_3} + 3\mathrm{C} \to 4\mathrm{Al} + 3\mathrm{CO_2}$
  is not the limiting factor) is dwarfed by anode overpotential and
  ohmic losses in the resistive cryolite bath.
- Faraday check: 3 mol e⁻ per mol Al → theoretical minimum
  $3 \times 96485 / 26.98$ g = 10.7 kAh per kg; at 95% current
  efficiency and cell voltage 4.2 V, energy ≈ 13.3 kWh/kg — matching
  the industry figure and illustrating why energy efficiency, not
  thermodynamics, drives cell design ( prebaked vs Søderberg anodes,
  point feeders, magnetic compensation).

### 15.3 Lead-acid battery discharge

Cell: Pb anode | H₂SO₄ | PbO₂ cathode. Discharge reactions:

- Anode: $\mathrm{Pb + HSO_4^- \to PbSO_4 + H^+ + 2e^-}$
- Cathode: $\mathrm{PbO_2 + 3H^+ + HSO_4^- + 2e^- \to PbSO_4 + 2H_2O}$
- Overall: $\mathrm{Pb + PbO_2 + 2H_2SO_4 \to 2PbSO_4 + 2H_2O}$

$E^\circ_{cell} \approx 2.05$ V (both electrodes' potentials shift with
acid concentration via the Nernst equation — the cell voltage *falls* as
sulfuric acid is consumed, a convenient state-of-charge indicator).
Capacity: the theoretical specific capacity of the Pb/PbO₂ couple is
~161 Wh kg⁻¹ on the active-material basis (PbO₂ ~249, Pb ~257 Wh kg⁻¹
respectively, per couple mass basis ~161 — textbook value), but
practical batteries achieve ~30–40 Wh kg⁻¹ including case, acid, and
grid. Cycle life is limited by sulfation (large PbSO₄ crystals that
passivate plates — a surface-chemistry failure mode, §9) and grid
corrosion. The chemistry explains both the low cost (Pb is cheap, cells
are simple) and the weight penalty that relegated lead-acid to
starter/SLA duty once Li-ion arrived (D073).

### 15.4 Li-ion diagnostics: CV and EIS of the SEI

A typical Li-ion half-cell (graphite anode vs Li metal):

- First-cycle CV shows large irreversible cathodic peaks below ~0.3 V
  vs Li/Li⁺ — electrolyte reduction forming the **solid electrolyte
  interphase (SEI)**. The SEI is a passivating film: it must conduct
  Li⁺ but block electrons; its formation consumes ~5–10% of first-cycle
  capacity (irreversible loss). Additives (VC, FEC) tune SEI chemistry.
- Steady-state CV of graphite shows staging plateaus (~0.21, ~0.13,
  ~0.09 V vs Li/Li⁺ for LiC₆→LiC₃→LiC₂→LiC ordering — approximate
  values) and ~59 mV/n-type peak separations when reversible.
- EIS of a cycled cell: high-frequency intercept = electrolyte
  resistance; mid-frequency semicircle = SEI + charge-transfer
  resistance $R_{ct}$ (grows with cycling as SEI thickens); low-
  frequency Warburg tail = solid-state Li⁺ diffusion in graphite.
  Tracking $R_{ct}$ and Warburg slope vs cycle number is the standard
  non-destructive degradation diagnostic — a direct application of §6
  impedance methods to a commercial device.
- The Nernstian staging plateaus illustrate §3.2 directly: graphite's
  voltage profile is a sequence of two-phase coexistence plateaus,
  each fixed by the chemical potential of Li in a given Li–C stage
  compound — thermodynamics (D004) expressed as a battery voltage
  curve.

### 15.5 Electrochemical CO₂ reduction (CO₂RR)

CO₂ + 2H⁺ + 2e⁻ → CO + H₂O (CO pathway, $E^\circ \approx -0.52$ V vs
RHE at pH 0); CO₂ + H⁺ + 2e⁻ → HCOOH (formate); deeper reductions to
CH₄, C₂H₄ require 8–12 e⁻ and face competing HER. Key electrochemical
points:

- **Overpotential problem**: practical current densities (≥100 mA
  cm⁻²) require overpotentials of ~0.5–1.0 V beyond thermodynamics —
  the dominant inefficiency of the field. Tafel analysis of CO₂RR
  currents on Cu gives slopes ~120 mV dec⁻¹ for CO production
  (suggesting a one-electron RDS, *COOH formation), vs ~60 mV dec⁻¹
  on some oxide-derived Cu (mechanism debated — flagged as active
  research area).
- **Mechanistic diagnostics via spectroscopy**: in situ/operando
  ATR-FTIR sees adsorbed *CO (ν(C≡O) ~2000–2100 cm⁻¹); Raman and
  XAS track Cu oxidation state under bias; DEMS measures gaseous
  products. Isotope labeling (¹³CO₂) confirms carbon origin.
- **Product selectivity** is a network problem (D027): Cu surfaces
  uniquely stabilize *CO and *CHO intermediates enabling C–C coupling
  to ethylene; Ag/Au give CO; Sn/Bi/In give formate. Each pathway is a
  different branch of the interfacial reaction network, and selectivity
  is tuned by binding energies of intermediates — the Sabatier volcano
  applied at an electrode (D029 §8.1).
- Current status: CO and formate production is approaching
  economic relevance; C₂₊ products remain at low Faradaic efficiency
  (~<60%) and high overpotential — honest assessment: CO₂RR is a
  developing technology, not yet a commodity process.

### 15.6 Corrosion as a mixed-potential problem

Iron corroding in aerated neutral water is the canonical **mixed
potential** case (D075): no external circuit; the metal simultaneously
supports anodic dissolution and cathodic reduction at different surface
sites, and the corrosion potential $E_{corr}$ and corrosion current
$i_{corr}$ are set where the anodic and cathodic partial currents are
equal:

- Anodic (Fe dissolution): $\mathrm{Fe \to Fe^{2+} + 2e^-}$
  ($E^\circ \approx -0.44$ V vs SHE; Tafel slope ~40–60 mV dec⁻¹).
- Cathodic (oxygen reduction, neutral aerated water):
  $\mathrm{O_2 + 2H_2O + 4e^- \to 4OH^-}$
  ($E^\circ \approx +0.40$ V vs SHE at pH 7, p(O₂) = 0.21 atm).
- At $E_{corr}$ (typically ~ −0.6 to −0.7 V vs SHE for iron in
  aerated neutral water — order-of-magnitude), the cathodic current is
  mass-transport-limited by dissolved O₂ (~0.25 mM at 25 °C), which is
  why corrosion rates of iron in water are famously *independent of pH*
  over a wide range: the cathodic branch is pinned at the O₂ diffusion
  limit.
- Evans diagrams plot log partial current vs potential; their
  intersection is $E_{corr}, i_{corr}$. Applying a small cathodic
  overpotential shifts $E_{corr}$ down and slows dissolution;
  sacrificial zinc (more negative $E^\circ$) or impressed current
  (cathodic protection) work by forcing the metal below its
  equilibrium potential — the quantitative basis of corrosion
  engineering.
- Passivity: on stainless steels and aluminum, a thin oxide film
  (passive layer) raises the anodic current's Tafel slope dramatically
  or adds a passive plateau to the Evans diagram; breakdown (pitting)
  occurs where Cl⁻ penetrates the film — the interfacial science of
  §4–§6 applied to materials durability.

### 15.7 Electrochemical ammonia synthesis (context)

Thermodynamically, $\mathrm{N_2 + 3H_2 \to 2NH_3}$ has
$E^\circ_{cell} \approx +0.27$ V as written for the fuel-cell
direction (N₂ reduction coupled to H₂ oxidation — the reactants are
already fuels, so "electrochemical ammonia synthesis" runs the cell
*backward* as electrolysis with an applied voltage ≳ the reversible
potential plus overpotentials). Practical cells need >1.5–2 V and show
Faradaic efficiencies <10% toward NH₃ with the rest going to HER and
nitrogenous byproducts — at laboratory scale only (honest flag:
ambient-condition electrochemical N₂ fixation is a research problem,
not an industrial process; Haber–Bosch remains the industrial route,
see D029 §12). The mechanistic difficulty is breaking the N≡N triple
bond: the first proton-coupled electron transfer to N₂ has a large
activation barrier on all known catalysts — the same challenge
recognized by heterogeneous catalysis (D029).

### 15.8 Kolbe electrolysis and electrosynthetic selectivity

The **Kolbe reaction** — anodic decarboxylation of carboxylates — is
one of the oldest electrosynthetic methods:

- Anode: $\mathrm{RCOO^- \to RCOO^\bullet + e^-}$ then rapid decarboxylation
  $\mathrm{RCOO^\bullet \to R^\bullet + CO_2}$; two R• radicals couple:
  $2\,\mathrm{R^\bullet \to R\!-\!R}$.
- Overall (acetate): $2\,\mathrm{CH_3COO^- \to C_2H_6 + 2CO_2 + 2e^-}$
  — balance check: 2 C₂H₃O₂⁻ → C₂H₆ + 2CO₂ + 2e⁻: atoms C: 4→4, H: 6→6,
  O: 4→4, charge: −2→−2 ✓.
- Mechanistic selectivity: at low current density and high carboxylate
  concentration, radical coupling (Kolbe dimer) dominates; at high
  current density or with certain anions (benzoates), alternative
  pathways (non-Kolbe products, hydroxylation) compete — selectivity is
  controlled by the ratio of radical-radical coupling rate to
  carboxylate oxidation rate at the anode surface, i.e., by interfacial
  radical concentration (a second-order-in-coverage competition, the
  electrochemical analog of the D027 §9.10 branching analysis).
- Modern electrosynthesis generalizes this: paired electrolysis
  (both electrodes make product), mediated electrosynthesis (a
  redox mediator shuttles equivalents, enabling reactions at mild
  potentials), and electrogenerated reagents (e.g., electrogenerated
  bases/acids) — all exploit the fact that electron transfer is a
  reagent-free, precisely dosed oxidant/reductant (green-chemistry
  appeal, D049).

### 15.9 PEM fuel-cell voltage budget

A proton-exchange-membrane fuel cell (H₂/O₂) is a worked example of
summing every voltage loss in §5:

- Reversible (thermoneutral basis differs; reversible EMF at 25 °C,
  1 atm): $E_{rev} = 1.229 - 0.05916\,\mathrm{pH}$ — at pH ~0–1 in the
  membrane and pO₂ = 0.21 (air), the Nernst-corrected EMF is ~1.18–1.23 V.
- Activation losses: ORR on Pt/C has $i_0 \sim 10^{-6}$–$10^{-9}$ A
  cm⁻² (very slow — ORR is notoriously sluggish, ~10⁴× slower than HER
  on Pt) → ~0.2–0.35 V loss at practical current densities (~1 A cm⁻²).
- Ohmic losses: membrane resistance (~0.05–0.1 Ω cm² for ~20–50 µm
  Nafion at full humidity) → ~0.05–0.1 V at 1 A cm⁻²; contact and
  bipolar-plate losses add more.
- Mass transport: at high current, O₂ depletion at cathode →
  concentration overpotential ~0.05–0.15 V.
- Result: practical cell voltage ~0.6–0.7 V at 1 A cm⁻² (vs ~1.25 V
  reversible) — roughly half the free energy becomes heat. This is why
  fuel-cell stacks need ~400–600 cells for automotive voltage and why
  PGM loading reduction (Pt→Pt alloys, Pt-free catalysts — a major
  research frontier) is both a cost and a durability problem.
- Durability links to interfacial chemistry: carbon corrosion at high
  potentials, Pt dissolution/reprecipitation (Ostwald ripening),
  membrane chemical degradation by radicals crossing from cathode to
  anode — all measurable by the EIS/CV diagnostics of §5–§6 over
  thousands of hours.

### 15.10 Amperometric glucose sensing: electrochemistry at work

The amperometric glucose electrode (glucose oxidase immobilized on a
Pt or carbon electrode) applies §5 directly:

- Enzyme reaction: $\mathrm{glucose + O_2 \xrightarrow{GOx}
  gluconolactone + H_2O_2}$; the produced H₂O₂ is oxidized at the
  electrode: $\mathrm{H_2O_2 \to O_2 + 2H^+ + 2e^-}$ at ~+0.6–0.7 V vs
  Ag/AgCl — the measured current is proportional to glucose
  concentration (first-order in [glucose] in the linear range).
- Interference chemistry: at +0.7 V, ascorbic acid and uric acid also
  oxidize — real sensors use lower-potential mediators (ferrocyanide,
  osmium redox polymers) or permselective membranes to reject
  interferents; this is electrochemical selectivity engineering.
- Kinetic regime: at low glucose the current is kinetically limited
  ($i \propto k_{cat}[E]_{surf}[S]/(K_M+[S])$ — an EC′ catalytic
  mechanism, §5.3); at high glucose or poor mass transport it becomes
  diffusion-limited and saturates — the sensor's linear range is set
  by where kinetic and diffusion currents cross (Koutecký–Levich logic
  applied to an enzyme electrode). This single device illustrates the
  full chain: enzyme kinetics (D031) → interfacial ET → diffusion layer
  → analytical readout (D023, D035).

### 15.11 Stripping voltammetry for trace metals

Anodic stripping voltammetry (ASV) is the canonical trace-analysis
application of §3–§6:

- **Preconcentration**: hold the working electrode (Hg film or bismuth
  film on glassy carbon) at a reducing potential for minutes — trace
  metal ions (Pb²⁺, Cd²⁺, Cu²⁺, Hg²⁺) plate out as amalgam/metals,
  enriching the surface by 10²–10³-fold.
- **Stripping**: scan the potential anodically; each metal oxidizes at
  its characteristic potential, producing a peak whose area (charge)
  is proportional to the amount deposited — Faraday's law applied to
  analytical detection. Detection limits reach ~10⁻⁹–10⁻¹¹ M
  (parts-per-trillion) for several metals — among the most sensitive
  electroanalytical methods.
- Diagnostics: peak potential shifts diagnose matrix effects and
  speciation; square-wave or differential pulse waveforms improve
  signal-to-noise and resolution of overlapping peaks (Pb/Cd are ~0.3 V
  apart). Intermetallic compound formation in Hg films (Cu–Zn,
  Cu–Cd intermetallics) can shift stripping peaks — an interfacial
  surface-chemistry complication documented in the ASV literature.
- The method exemplifies the corpus-wide pattern: **thermodynamic
  potential** sets *where* the peak appears (Nernst, speciation),
  **kinetics and mass transport** set *how sharp and how high* it is
  (peak shape → diffusion coefficient via the stripping peak width or
  via chronopotentiometric variants), and **surface chemistry** (film
  composition, adsorption) controls sensitivity and reproducibility.

### 15.12 Photoelectrochemical water splitting

A semiconductor photoelectrode couples the interfacial electrochemistry
of §5 to photophysics (D030):

- Band-edge alignment: for water splitting, the conduction-band edge
  must lie above the H⁺/H₂ potential and the valence-band edge below
  the O₂/H₂O potential (on the vacuum scale / vs RHE). TiO₂ satisfies
  this but absorbs only UV (band gap ~3.2 eV → λ < ~390 nm), wasting
  most of the solar spectrum; visible-light absorbers (Fe₂O₃ ~2.1 eV,
  BiVO₄ ~2.4 eV, Si ~1.1 eV) suffer from poor charge-transport or
  corrosion — the classic materials trade-off of the field (D074).
- Photocurrent onset and fill factor are measured by chopped-light
  linear-sweep voltammetry — the electrochemical signature of
  photogenerated carriers reaching the interface before recombination;
  EIS under illumination separates surface-recombination resistance
  from bulk transport resistance.
- Surface catalysis is the bottleneck: bare semiconductors have huge
  OER overpotentials; depositing NiFeOOH or CoPi OER catalysts and Pt
  HER catalysts on the respective faces recovers most of the loss —
  a concrete instance where the Sabatier/interfacial-kinetics framework
  of D029 is applied at a buried solid–liquid junction.

### 15.13 Rotating ring-disk electrode (RRDE): measuring selectivity directly

The RRDE collects soluble products desorbed from the central disk on a
concentric ring, converting a product-distribution problem into a
current-ratio measurement. The collection efficiency $N$ (fraction of
disk-generated soluble product reaching the ring) is calibrated
experimentally with a reversible redox couple (typically
$[\mathrm{Fe(CN)_6}]^{3-/4-}$); typical $N \approx 0.20$–0.30 at
1600 rpm.

**Worked example — ORR selectivity.** Oxygen reduction can proceed by
the 4-electron path to water or the 2-electron path to peroxide:

$$\mathrm{O_2 + 4H^+ + 4e^- \rightarrow 2H_2O} \qquad
\mathrm{O_2 + 2H^+ + 2e^- \rightarrow H_2O_2}$$

At disk potential −0.8 V vs RHE the disk current density is
$i_D = 200\ \mu\mathrm{A\,cm^{-2}}$; with the ring held at a potential
oxidizing H₂O₂, the ring current is $i_R = 30\ \mu$A cm⁻². The fraction
of current producing peroxide:

$$\frac{i_{\mathrm{H_2O_2}}}{i_D} = \frac{i_R}{N \times i_D}
= \frac{30}{0.25 \times 200} = 0.60$$

→ 60% of the ORR flux goes through the 2-electron peroxide channel,
40% through the 4-electron water channel — a direct, in situ measure
of catalyst selectivity that underpins screening of ORR catalysts for
fuel cells (want 4e⁻) vs H₂O₂ electrosynthesis (want 2e⁻; D074). Note
the mass-transport subtlety: $i_D$ includes both pathways, and the
peroxide yield is defined relative to the *disk* current via the
calibrated N — an error in N propagates linearly into the selectivity
number, which is why RRDE papers always report the calibration.

### 15.14 Tafel kinetics: HER overpotential in numbers

The hydrogen evolution reaction on Pt near equilibrium follows Tafel
behavior: $\eta = b\log_{10}(j/j_0)$ with transfer coefficient
$\alpha \approx 0.5$ giving $b = 2.303RT/(\alpha F) =
2.303 \times 0.0257/0.5 \approx 0.118$ V dec⁻¹ at 298 K.

**Worked example.** Exchange current density $j_0 = 1.0\times10^{-6}$
A cm⁻² (typical for HER on a modest catalyst; Pt is ~$10^{-3}$),
target current density $j = 10$ mA cm⁻² $= 0.010$ A cm⁻²:

$$\eta = \frac{RT}{\alpha F}\ln\frac{j}{j_0} = 0.0514 \times
\ln(10^4) = 0.0514 \times 9.21 = 0.47\ \mathrm{V}$$

A 0.47 V cathodic overpotential is needed to drive 10 mA cm⁻² —
enormous compared to the thermoneutral cell voltage, which is why
catalyst development focuses on raising $j_0$ (more active sites,
better binding) rather than the Tafel slope alone. On a Tafel plot
($\eta$ vs log j) the slope gives α and the intercept at η = 0 gives
$j_0$; deviations from linearity signal mechanism changes (Volmer–
Heyrovsky vs Volmer–Tafel routes) or mass-transport limits — the same
Butler–Volmer framework of §5.1 read in the high-overpotential limit
where the reverse reaction is negligible.

### 15.15 Diffusion-limited discharge: concentration overpotential budget

For a battery electrode discharging at current $i$, the surface
concentration of reactant falls until it hits zero — the diffusion-
limited current is

$$i_L = \frac{nFAD\,C^*}{\delta}$$

Worked example — aqueous cell, electrode area $A = 1$ cm² $=
10^{-4}$ m², $D = 1.0\times10^{-9}$ m² s⁻¹, bulk concentration
$C^* = 0.10$ mol L⁻¹ $= 100$ mol m⁻³, diffusion-layer thickness
$\delta = 10\ \mu$m $= 10^{-5}$ m, n = 1:

$$i_L = \frac{(96485)(10^{-4})(10^{-9})(100)}{10^{-5}}
= 0.097\ \mathrm{A} \approx 97\ \mathrm{mA}$$

Operating above ~97 mA cm⁻² starves the surface of reactant and the
potential collapses (concentration overpotential $\eta_c =
(RT/nF)\ln(1 - i/i_L)$ diverges as $i \to i_L$). Below the limit, the
usable capacity of a well-mixed 10 mL electrolyte reservoir at 0.1 M is
$nFVC = 96485 \times 10^{-5} \times 100 = 96.5$ C ≈ 26.8 mAh — a few
minutes of discharge at 100 mA, illustrating why flow batteries and
excess electrolyte are used when power density demands high current:
the Nernst potential is only the *start*; mass transport sets how long
it lasts.

### 15.16 Coulometric Karl Fischer: charge as a primary measurement

Karl Fischer titration determines water by the reaction
$\mathrm{I_2 + SO_2 + H_2O + RN \rightarrow 2HI + RNSO_3}$ (simplified;
see D021/D025 for the full stoichiometry). In **coulometric** mode the
iodine is generated electrolytically: $\mathrm{2I^- \rightarrow I_2 +
2e^-}$, so 1 mol I₂ corresponds to 2 mol e⁻, and 1 mol H₂O consumes
1 mol I₂.

**Worked example.** Water molar mass 18.015 g mol⁻¹; charge per mg of
water:

$$Q = \frac{2F \times 10^{-3}}{18.015} = \frac{192.97}{18.015}
= 10.71\ \mathrm{C\,mg^{-1}}$$

A 2.5 mg water sample therefore requires $Q = 26.8$ C; at a generation
current of 10 mA the titration takes $t = Q/I = 2680$ s ≈ 45 min.
Coulometry is a *primary* method — no calibration curve needed because
the "reagent" (electrons) is measured absolutely via Faraday's law;
endpoints are detected amperometrically with excess iodine. This is
the same Faraday-law bookkeeping as §3.3 applied analytically: charge
→ moles → mass fraction, with uncertainty dominated by side reactions
(esterification of methanol, ketone/aldehyde interference) rather than
the current measurement itself.

### 15.17 Evans-diagram corrosion: from Tafel lines to penetration rate

Mixed-potential theory (§15.6) becomes quantitative when both partial
reactions are Tafel-like. For iron corroding with oxygen reduction as
the cathode:

- Anodic (Fe dissolution): $i_a = i_{0,a}\exp(\alpha_a F\eta/RT)$,
  $i_{0,a} = 1.0\times10^{-6}$ A cm⁻², $\alpha_a = 0.5$.
- Cathodic (O₂ reduction): $i_c = i_{0,c}\exp(-\alpha_c F\eta/RT)$,
  $i_{0,c} = 1.0\times10^{-3}$ A cm⁻², $\alpha_c = 0.5$.

At $E_{\mathrm{corr}}$ the currents are equal. With $\eta$ measured
from the anodic equilibrium potential and $(\alpha_a + \alpha_c)F/RT =
1/0.0257$ (α sum = 1.0):

$$\eta_{\mathrm{corr}} = \frac{RT}{F}\frac{\ln(i_{0,c}/i_{0,a})}
{\alpha_a + \alpha_c} = 0.0257 \times \ln(10^3) = 0.177\ \mathrm{V}$$

The corrosion potential sits 0.177 V above the Fe/Fe²⁺ equilibrium —
far closer to the cathodic branch because $i_{0,c} \gg i_{0,a}$.
Then:

$$i_{\mathrm{corr}} = i_{0,a}\exp(0.5 \times 0.177/0.0257)
= 10^{-6} \times e^{3.44} = 3.1\times10^{-5}\ \mathrm{A\,cm^{-2}}$$

Penetration rate (CR = $i_{\mathrm{corr}} M/(nF\rho)$, Fe: M = 55.85,
ρ = 7.87 g cm⁻³, n = 2):

$$\mathrm{CR} = \frac{3.1\times10^{-5} \times 55.85}{2 \times 96485
\times 7.87} = 1.14\times10^{-9}\ \mathrm{cm\,s^{-1}}
= 0.36\ \mathrm{mm\,yr^{-1}}$$

— a moderate corrosion rate, typical of unprotected steel in aerated
neutral water. The Evans construction thus converts two measured Tafel
slopes and exchange currents into a lifetime prediction; it fails only
when the mechanism changes (passivation, pitting, scaling), which is
exactly where §15.6's caveats and D075's protection strategies take
over.

### 15.18 Electrolyzer throughput: Faradaic efficiency bookkeeping

For water electrolysis $\mathrm{2H_2O \rightarrow 2H_2 + O_2}$, the
theoretical hydrogen rate follows from charge passed:

$$\dot n_{\mathrm{H_2}} = \frac{I \cdot \mathrm{FE}}{2F}$$

**Worked example.** Alkaline electrolyzer at cell voltage 2.0 V,
current 100 A, Faradaic efficiency 90% (10% of current goes to side
reactions — corrosion, crossover):

- Electron flux: $I/F = 100/96485 = 1.036\times10^{-3}$ mol e⁻ s⁻¹.
- H₂ molar rate: $\dot n = 1.036\times10^{-3} \times 0.90/2 =
  4.67\times10^{-4}$ mol s⁻¹.
- Mass rate: $\times 2.016$ g mol⁻¹ $= 9.4\times10^{-4}$ g s⁻¹
  $= 3.4$ g h⁻¹ ≈ 38 Nm³ per day.
- Energy check: electrical input $P = VI = 200$ W; stored chemical
  power in the H₂ (LHV 120 MJ kg⁻¹): $9.4\times10^{-4}$ g s⁻¹ $\times
  120$ kJ g⁻¹ = 113 J s⁻¹ = 113 W → system efficiency ≈ 113/200 =
  56% — consistent with the ~50–60% HHV efficiency typical of
  commercial alkaline/PEM electrolyzers (D074). The gap between the
  90% Faradaic efficiency and the 56% energy efficiency is entirely
  overpotential: thermodynamics sets the minimum 1.48 V, kinetics and
  ohmic losses set the real ~2.0 V.

### 15.19 Pourbaix boundary calculation: Fe/Fe²⁺ vs Fe(OH)₂

Pourbaix diagrams (§3.2-adjacent, D011/D075) are boundary-line
calculations, each line a Nernst or solubility-product equation. Two
examples for iron in water:

**Redox boundary** Fe²⁺ + 2e⁻ → Fe, $E° = -0.44$ V:
At $[\mathrm{Fe^{2+}}] = 10^{-6}$ M:
$E = -0.44 + (0.0591/2)\log[\mathrm{Fe^{2+}}] = -0.44 + 0.0295
\times (-6) = -0.617$ V vs SHE. Below this potential iron is immune
(cathodic protection works by holding the metal below its immunity
line — the quantitative basis of impressed-current systems, D075).

**Solubility boundary** Fe²⁺ + 2OH⁻ → Fe(OH)₂(s),
$K_{sp} \approx 5\times10^{-17}$ (literature value, approximate):
$[\mathrm{OH^-}] = \sqrt{K_{sp}/[\mathrm{Fe^{2+}}]} =
\sqrt{5\times10^{-17}/10^{-6}} = \sqrt{5\times10^{-11}} =
7.1\times10^{-6}$ M → pOH = 5.15 → **pH ≈ 8.85**. Above this pH,
dissolved Fe²⁺ cannot exceed 10⁻⁶ M — ferrous hydroxide precipitates,
which is why rust staining begins near neutral pH and why aerated
neutral water is corrosive: the soluble-ion activity is pinned low,
driving the anodic dissolution.

These two lines (potential vs pH, at fixed dissolved-metal activity)
partition the diagram into immunity, corrosion, and passivation/
precipitation domains — the same equilibrium bookkeeping as §3.2,
extended with solubility equilibria, and the direct design input for
material selection and cathodic-protection criteria.

### 15.20 Levich equation: diffusion-limited current at a rotating disk

The rotating disk electrode (RDE) imposes a controlled, steady
hydrodynamic boundary layer, giving the Levich equation for the
diffusion-limited current:

$$i_L = 0.62\,nFAD^{2/3}\nu^{-1/6}\omega^{1/2}C^*$$

where $\omega$ is the angular rotation rate (rad s⁻¹), $\nu$ the
kinematic viscosity, and the 0.62 coefficient absorbs the velocity- and
concentration-profile integrals.

**Worked example.** RDE in 0.10 M aqueous electrolyte ($C^* = 100$
mol m⁻³), $D = 1.0\times10^{-9}$ m² s⁻¹, $\nu = 1.0\times10^{-6}$ m²
s⁻¹ (water), disk area $A = 0.196$ cm² $= 1.96\times10^{-5}$ m²,
n = 1, rotation 1500 rpm → $\omega = 2\pi \times 25 = 157$ rad s⁻¹:

- $D^{2/3} = 10^{-6}$; $\nu^{-1/6} = (10^{-6})^{-1/6} = 10$;
  $\omega^{1/2} = 12.53$.
- $i_L = 0.62 \times 96485 \times 1.96\times10^{-5} \times 10^{-6}
  \times 10 \times 12.53 \times 100 = 1.47\times10^{-2}$ A
  $= 14.7$ mA → $75\ \mathrm{mA\,cm^{-2}}$.

Two scaling lessons fall out immediately: $i_L \propto \sqrt{\omega}$
— quadrupling rotation rate only doubles the limiting current (the
classic experimental check that you are diffusion-limited, not
kinetically limited) — and $i_L \propto C^*$ — the current is a direct
concentration probe, which is the basis of amperometric sensing (§15.10,
D023). Levich analysis also separates kinetic from transport control:
plotting $1/i$ vs $1/\sqrt{\omega}$ (Koutecký–Levich) extrapolates to
the kinetic current at infinite rotation, the standard procedure for
extracting electron-transfer rate constants and ORR selectivity (§15.13)
from hydrodynamic data.

### 15.21 Randles circuit: deconvolving EIS into physical processes

A simple faradaic interface is modeled by the Randles equivalent
circuit: solution resistance $R_s$ in series with the parallel
combination of double-layer capacitance $C_{dl}$ and the faradaic
impedance (charge-transfer resistance $R_{ct}$ in series with a
Warburg diffusion element $W$).

**Worked example.** A corroding steel electrode in aerated 0.1 M
NaCl modeled with $R_s = 10\ \Omega$, $R_{ct} = 50\ \Omega$,
$C_{dl} = 20\ \mu$F cm⁻². The semicircle apex (maximum of −Z″ vs Z′)
occurs at the characteristic angular frequency
$\omega_{max} = 1/(R_{ct}C_{dl})$:

$$f_{max} = \frac{1}{2\pi R_{ct}C_{dl}} = \frac{1}{2\pi \times 50
\times 20\times10^{-6}} = 159\ \mathrm{Hz}$$

Interpretation hierarchy: the high-frequency intercept on the real
axis gives $R_s$ (bulk electrolyte, geometry-controlled); the
semicircle diameter gives $R_{ct}$ (kinetics — corrosion rate via
Stern–Geary, D075); the low-frequency Warburg tail gives diffusion
control (mass transport of O₂ to the surface). Doubling rotation or
flow rate shrinks the Warburg tail but leaves the semicircle — the
diagnostic that separates kinetic from transport corrosion. The same
decomposition applied to a Li-ion cell (§15.4) assigns the SEI
resistance to the high-frequency semicircle and charge-transfer to
the mid-frequency one — impedance is the standard non-destructive
"fingerprint" of every interfacial process in this department.

### 15.22 Ultramicroelectrodes: steady-state currents and fast voltammetry

At microelectrodes (radius $r_0 \lesssim 25\ \mu$m) radial diffusion
dominates and the diffusion layer reaches steady state quickly. The
steady-state current at a disk microelectrode:

$$i_{ss} = 4nFDC^* r_0$$

(independent of scan rate or time once steady state is reached).

**Worked example.** A 5 µm-radius Pt disk in 0.10 M ferricyanide
($C^* = 100$ mol m⁻³, $D = 6.5\times10^{-10}$ m² s⁻¹, n = 1):

$$i_{ss} = 4 \times 96485 \times 6.5\times10^{-10} \times 100
\times 5\times10^{-6} = 1.26\times10^{-7}\ \mathrm{A}
= 0.13\ \mu\mathrm{A}$$

Two practical consequences: (i) currents are tiny and *time-invariant*
once the steady-state diffusion cloud forms (~ms), enabling
measurements in resistive media (neural tissue, soils, membranes) where
a macroelectrode's iR drop would be prohibitive; (ii) because the
diffusion layer is only ~$r_0$ thick, the response time is ~µs–ms —
microelectrodes are the standard tool for fast-scan cyclic voltammetry
and for resolving transient species (radicals, intermediates) that
decay before a millimeter electrode can respond (§5.3, D023).

## 16. Glossary (selected)

- **Anode/cathode**: oxidation/reduction electrodes (IUPAC).
- **Standard potential** $E^\circ$: potential at unit activities, vs SHE.
- **Nernst equation**: $E = E^\circ - (RT/nF)\ln Q$.
- **Overpotential** $\eta$: extra potential beyond equilibrium for finite rate.
- **Exchange current density** $i_0$: equilibrium ET rate at electrode.
- **Butler–Volmer**: current-overpotential relation for one-electron ET.
- **Tafel slope** $b$: $d\eta/d\log i$, diagnostic of mechanism.
- **Limiting current** $i_L$: mass-transport-controlled plateau current.
- **Double layer**: charge-separation region at electrode–solution interface.
- **PZC**: potential of zero charge.
- **Zeta potential**: slipping-plane potential (colloid stability).
- **Reference electrode**: stable half-cell for potential measurements.
- **Faraday constant** $F$: 96485.33 C mol⁻¹.
- **Randles–Sevcik**: CV peak-current equation.
- **Koutecký–Levich**: kinetic–diffusion separation in RDE data.
- **Pseudocapacitance**: faradaic charge storage.
- **Membrane cell**: electrolysis cell with ion-selective separator
  (chlor-alkali).
- **Cryolite bath**: molten Na₃AlF₆ electrolyte for Hall–Héroult Al
  electrolysis.
- **Sulfation**: irreversible PbSO₄ crystal growth limiting lead-acid
  cycle life.
- **SEI**: solid electrolyte interphase — passivating Li⁺-conducting
  film formed on first charge of Li-ion anodes.
- **Staging**: ordered Li–C intercalation compounds giving voltage
  plateaus in graphite anodes.
- **CO₂RR**: electrochemical CO₂ reduction; product selectivity set by
  intermediate binding (CO, formate, hydrocarbons).
- **Mixed potential / Evans diagram**: corrosion potential where anodic
  and cathodic partial currents balance.
- **Kolbe reaction**: anodic decarboxylative dimerization of
  carboxylates.
- **Paired electrolysis**: both electrodes produce valuable products.
- **ORR**: oxygen reduction reaction — sluggish 4e⁻ cathodic process,
  limiting fuel-cell efficiency.

## 17. Major equations summary

1. $\Delta G = -nFE_{\text{cell}}$; $E_{\text{cell}} = E_c - E_a$
2. $\ln K = nFE^\circ/RT$
3. Nernst: $E = E^\circ - (RT/nF)\ln Q = E^\circ - (0.05916/n)\log Q$ (25 °C)
4. pH-dependent potential: $E = E^\circ - (0.05916/n)\log Q - 0.05916\,\mathrm{pH}$ terms as applicable
5. Faraday's law: $m = MQ/(nF)$; $Q = It$
6. Butler–Volmer: $i = i_0[e^{\alpha_aF\eta/RT} - e^{-\alpha_cF\eta/RT}]$
7. Tafel: $\eta = a + b\log|i|$, $b = 2.303RT/(\alpha nF) \approx 59.2/(\alpha n)$ mV (25 °C)
8. Diffusion-limited current: $i_L = nFADC/\delta$
9. Levich (RDE): $i_L = 0.620\,nFAD^{2/3}\omega^{1/2}\nu^{-1/6}C$
10. Randles–Sevcik: $i_p = 2.69\times10^5 n^{3/2}AD^{1/2}Cv^{1/2}$ (25 °C)
11. Reversible CV peak separation: $\Delta E_p \approx 59/n$ mV
12. Kohlrausch: $\Lambda_m^\circ = \lambda_+^\circ + \lambda_-^\circ$;
    $\Lambda_m = \Lambda_m^\circ - K\sqrt{c}$
13. Nernst slope: $59.16/n$ mV per decade of activity (25 °C)
14. Debye length: $\lambda_D = \sqrt{\varepsilon_0\varepsilon_rk_BT/(2N_Ae^2I)}$
15. $R_{ct} = RT/(nFi_0)$ at equilibrium
16. Current efficiency: $\eta = m_{actual}/m_{theoretical}$;
    $m = MQ/(nF)$, $Q = It$.
17. Cell voltage budget (fuel cell): $V_{cell} = E_{rev} - \eta_{act}
    - iR_{ohm} - \eta_{conc}$.
18. Mixed potential: $i_{corr}$ where anodic and cathodic partial
    currents are equal; Evans diagram intersection.
19. Stripping charge: $Q_{strip} = nF \times n_{metal\ deposited}$;
    ASV detection limit set by preconcentration factor × noise.

## 18. Bibliography (canonical sources)

- Bard, A. J.; Faulkner, L. R. *Electrochemical Methods: Fundamentals
  and Applications* (2nd ed., Wiley, 2001) — the standard reference.
- Newman, J.; Thomas-Alyea, K. E. *Electrochemical Systems* (3rd ed.,
  Wiley, 2004).
- Bockris, J. O'M.; Reddy, A. K. N. *Modern Electrochemistry*.
- Hamann, C. H.; Hamnett, A.; Vielstich, W. *Electrochemistry*
  (Wiley-VCH).
- Atkins, P.; de Paula, J. *Physical Chemistry* (electrochemistry chapters).
- Pourbaix, M. *Atlas of Electrochemical Equilibria* (NACE, 1974).
- NIST/standard tables for standard potentials (verify values against
  IUPAC or CRC tables).

(Citation details to be verified by bibliography agent AC.)
