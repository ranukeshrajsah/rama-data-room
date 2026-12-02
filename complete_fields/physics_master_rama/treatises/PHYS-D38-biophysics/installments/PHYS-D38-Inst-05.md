---
title: "PHYSICS DOMAIN 38 — BIOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D38
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 38
domain_title: Biophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment target ~7,000–8,000"
actual_word_count: "see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)"
completion_status: "IN PROGRESS — Installment 5 of 9 (see continuity record)"
academic_level: "Postgraduate/research monograph; prerequisites stated where needed"
prerequisite_knowledge: "Parts 1–5 through Chapter 5.1 of this treatise (history, concepts,"
---
# PHYSICS DOMAIN 38 — BIOPHYSICS

```
DOCUMENT ID:            PHYS-D38
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          38
DOMAIN TITLE:           Biophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment target ~7,000–8,000
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 9 (see continuity record)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated where needed
PREREQUISITE KNOWLEDGE: Parts 1–5 through Chapter 5.1 of this treatise (history, concepts,
                        stochastic foundations, Part 4 mathematics, molecular biophysics
                        equations); differential equations, thermodynamics, and continuum
                        mechanics at the level of D03/D06/D07/D09
PRIMARY SUBJECTS:       Membrane and transport equations (Helfrich, Nernst, GHK,
                        Poisson–Nernst–Planck, single-channel statistics, osmotic pressure);
                        electrophysiology equations (cable equation, Hodgkin–Huxley
                        system, space/time constants, FitzHugh–Nagumo, quantal release);
                        mechanics and biomechanics equations (Hookean elasticity, Hill
                        muscle model, Poiseuille flow, Murray's law, Froude/Strouhal
                        numbers, allometric scaling); neural dynamics and information
                        equations (Wilson–Cowan, integrate-and-fire, Shannon information,
                        avalanches, synaptic plasticity); evolutionary biophysics equations
                        (fitness landscapes, error catastrophe, Gompertz aging); Part 5
                        equation catalog and cross-reference index
RELATED DOMAINS:        PHYS-D03, PHYS-D04, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D09,
                        PHYS-D10, PHYS-D11, PHYS-D19, PHYS-D20, PHYS-D24, PHYS-D25,
                        PHYS-D39, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: ODEs, PDEs, Markov chains, probability theory, elasticity
                        tensors, information theory; heavy derivations cross-referenced
                        to D03/D07/D09
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors cited historically
PRIMARY SOURCES:        Hodgkin & Huxley 1952; Hodgkin & Huxley 1954; Hill 1910;
                        Adair 1925; Monod–Wyman–Changeux 1965; Koshland–Némethy–Filmer
                        1966; Turing 1952; Shannon 1948; Marko & Siggia 1995; Rouse 1953;
                        de Gennes 1971; Flory 1971; Huxley & Niedergerke/Hanson 1954;
                        Fatt & Katz 1952; del Castillo & Katz 1954; Békésy 1955–57;
                        Berg & Purcell 1970; Bell 1978; Jarzynski 1997; Crooks 1999;
                        Einstein 1905–06; Langevin 1908; Smoluchowski 1916; Kramers 1940;
                        Onsager 1931
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (D38-B01–B105, including Tier-5 gap-fill
                        additions B79–B105); Bialek; Phillips et al.; Nelson; Boal;
                        Howard; Hille; Jack–Noble–Tsien; Alberts et al.; Vologodskii;
                        Safran; Fung; Schmidt-Nielsen; de Gennes; Creighton; Fersht;
                        Denny & Yount; Berg (Random Walks); Schrodinger; Gerstner &
                        Kistler; Buzsáki; Katz; Spudich; Schliwa; CODATA
KNOWN LIMITATIONS:      Installments 6–9 pending; Parts 5–15 incomplete (Part 5 now
                        COMPLETE §§5.1.1–5.7.3). Tier-5 bibliography additions (B79–B105)
                        now supply the primary sources flagged in Installments 02–04
                        (Hill 1910, Adair 1925, MWC 1965, Turing 1952, Shannon 1948,
                        Marko–Siggia 1995, Rouse 1953, de Gennes 1971, Flory 1971,
                        Huxley & Hanson 1954, quantal-release papers, Békésy,
                        optogenetics, active-matter reviews, quantum-biology review);
                        a small residual flag list remains in Part 2/3 records.
NEXT INSTALLMENT:       PHYS-D38-Inst-06.md (Part 6 Chapters 6.1–6.2)
```

**Citation convention.** In-text keys such as `[D38-B05]` refer to the numbered entries in `plan/BIBLIOGRAPHY.md`. Evidence levels follow `MASTER_DIRECTIVE.md` §7: A = established law/highly confirmed finding; B = strongly supported theory/model; C = well-supported model with restrictions; D = active framework/hypothesis with partial evidence; E = speculative proposal. Claim tags follow `STANDARDS_ADDENDUM.md` S2. The bibliography's Tier-5 additions (B79–B105) now resolve most of the primary-source gaps flagged in earlier installments; residual gaps are listed in the continuity record.

**Installment coverage.** This installment completes **Part 5 — Fundamental Laws, Principles & Equations**: Chapters 5.2–5.6 supply the remaining equation catalog (membrane/transport, electrophysiology, mechanics/biomechanics, neural dynamics/information, evolutionary biophysics), and Chapter 5.7 closes Part 5 with the master equation index, dimensionless-group table, and limiting-case table. Chapter 5.1 was completed in Installment 04; Part 6 opens in Installment 06.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (continued)

*Part 5 Chapter 5.1 (molecular biophysics equations) was completed in Installment 04. The chapters below supply the remaining equation catalog: the transport equations that set cellular electrochemistry, the electrophysiology equations that generate neural signaling, the mechanics equations that generate movement, the neural-information equations that generate computation, and the evolutionary equations that generate adaptation. Every equation is stated with symbols, units, assumptions, and domain of validity; two worked examples with real numbers and unit checks are included, plus figure descriptions for the transport and electrophysiology subsections.*

## 5.2 Membrane and transport equations

### 5.2.1 Helfrich Hamiltonian: $H = \frac{\kappa}{2}\int (2H - c_0)^2\,dA + \sigma\int dA + \Delta p\int dV$

The Helfrich Hamiltonian (Helfrich 1973; Evans & Rawicz 1977) is the elastic energy functional of a lipid bilayer treated as a smooth two-dimensional surface [D38-B14, D38-B15]. In full form

$$H = \frac{\kappa}{2}\int (2H - c_0)^2\,dA + \kappa_G\int K\,dA + \sigma\int dA + \Delta p\int dV,$$

where $H=(c_1+c_2)/2$ is the mean curvature, $K=c_1c_2$ the Gaussian curvature, $c_0$ the spontaneous curvature (leaflet asymmetry), $\kappa$ the bending rigidity, $\kappa_G$ the Gaussian rigidity, $\sigma$ the surface tension, and $\Delta p$ the transmembrane pressure difference [D38-B58, D38-B14]. Symbols: $\kappa$ in J (typically $\approx10$–$25\ k_{\rm B}T$); $c_0,c_1,c_2$ in nm⁻¹; $\sigma$ in N/m; $\Delta p$ in Pa [D38-B70].

The bending term penalizes curvature deviation from the spontaneous shape; by the Gauss–Bonnet theorem the Gaussian term is a topological constant for closed surfaces of fixed genus, so it drops out of the shape equation for simple vesicles [D38-B58]. **Assumptions:** membrane is a continuum fluid with no shear modulus (valid above the gel–fluid transition); small curvature; leaflets slide freely. **Validity:** excellent for vesicles, tethers, and micron-scale deformations; fails at molecular scales where protein scaffolding dominates (BAR domains, ESCRT spirals) and near phase boundaries where $\kappa$ diverges or vanishes. Level A mathematics (Euler–Lagrange shape equation) applied at Level B to lipid bilayers [D38-B14, D38-B15, D38-B58].

### 5.2.2 Nernst equation: $E_{\rm ion} = (RT/zF)\ln([\mathrm{ion}]_{\rm out}/[\mathrm{ion}]_{\rm in})$

The **Nernst equation** gives the equilibrium (reversal) potential of a single permeant ion — the membrane voltage at which electrical and chemical driving forces balance:

$$E_{\rm ion} = \frac{RT}{zF}\ln\frac{[\mathrm{ion}]_{\rm out}}{[\mathrm{ion}]_{\rm in}},$$

where $R=8.314$ J/(mol·K), $T$ the temperature, $z$ the valence, $F=96{,}485$ C/mol, and concentrations in any consistent units (the ratio is dimensionless) [D38-B41, D38-B47]. Symbols: $E_{\rm ion}$ in V (or mV); at physiological temperature $RT/F\approx26.7$ mV (310 K) or $25.7$ mV (298 K), giving the convenient form $E_{\rm ion}\approx(26.7/z)\ln([\mathrm{ion}]_{\rm out}/[\mathrm{ion}]_{\rm in})$ mV [D38-B70].

**Derivation sketch:** at equilibrium the electrochemical potential is uniform, $\mu_{\rm out}=\mu_{\rm in}$. With $\mu=\mu^\circ+RT\ln c+zF\psi$, equating across the membrane and solving for $\psi_{\rm in}-\psi_{\rm out}$ gives the Nernst potential [D38-B41, D38-B47]. **Assumptions:** the ion is the only permeant species; concentrations are bulk values. **Validity:** Level A thermodynamics; in real cells it is an idealization because membranes are never permeable to a single ion — the GHK equation (§5.2.3) generalizes it [D38-B47]. **Limiting cases:** for $z=+1$ cations with $[\mathrm{ion}]_{\rm out}>[\mathrm{ion}]_{\rm in}$, $E>0$; for anions the sign flips because $z<0$. **Biological values:** squid giant axon $E_{\rm K}\approx-75$ to $-80$ mV, $E_{\rm Na}\approx+50$ to $+60$ mV, $E_{\rm Cl}\approx-50$ to $-70$ mV [D38-B5, D38-B47].

### 5.2.3 Goldman–Hodgkin–Katz voltage equation

The **Goldman–Hodgkin–Katz (GHK) equation** gives the steady-state membrane potential when several ions are permeant simultaneously. Under the constant-field assumption (uniform field across the membrane), integrating the Nernst–Planck flux and imposing zero net current gives, for monovalent ions,

$$V_m = \frac{RT}{F}\ln\frac{P_{\rm K}[\mathrm{K}]_{\rm out} + P_{\rm Na}[\mathrm{Na}]_{\rm out} + P_{\rm Cl}[\mathrm{Cl}]_{\rm in}}{P_{\rm K}[\mathrm{K}]_{\rm in} + P_{\rm Na}[\mathrm{Na}]_{\rm in} + P_{\rm Cl}[\mathrm{Cl}]_{\rm out}},$$

with $P_i$ the relative permeability of ion $i$ [D38-B5, D38-B47]. Note the **inverted** chloride terms: because Cl⁻ has charge −1, its inside/outside concentrations enter swapped relative to cations. For general valence each term carries a factor $P_i z_i^2$ in a slightly different arrangement; the monovalent form covers most physiological use [D38-B47].

**Worked Example D38-WE-9 — GHK resting potential of the squid giant axon.** Standard squid-axon values: $[\mathrm{K}]_{\rm in}=400$, $[\mathrm{K}]_{\rm out}=20$, $[\mathrm{Na}]_{\rm in}=50$, $[\mathrm{Na}]_{\rm out}=440$, $[\mathrm{Cl}]_{\rm in}=40$, $[\mathrm{Cl}]_{\rm out}=560$ mM; permeability ratios $P_{\rm K}:P_{\rm Na}:P_{\rm Cl}=1:0.04:0.45$ [D38-B5, D38-B47]. Numerator: $1(20)+0.04(440)+0.45(40)=20+17.6+18.0=55.6$ mM. Denominator: $1(400)+0.04(50)+0.45(560)=400+2.0+252=654$ mM. Ratio $=0.0850$; $V_m=26.7\ \mathrm{mV}\times\ln(0.0850)=26.7\times(-2.465)=-65.8$ mV, matching the measured resting potential ($\approx-65$ mV) [D38-B5]. **Unit check:** $RT/F$ has units J/C = V; $V_m=-0.0658$ V = $-65.8$ mV ✓. Level A given measured permeabilities and the constant-field approximation; it fails during the action potential where channels gate nonlinearly, and it does not include the active transport maintaining the gradients [D38-B5, D38-B47].

### 5.2.4 Poisson–Nernst–Planck equation for ion transport

The **Poisson–Nernst–Planck (PNP) equations** couple electrodiffusion to the self-consistent electric field — the continuum description of ionic transport through channels and across membranes. For ion species $i$ with concentration $c_i(\mathbf{x},t)$ and valence $z_i$:

$$\frac{\partial c_i}{\partial t} = \nabla\cdot\left[D_i\left(\nabla c_i + \frac{z_i e}{k_{\rm B}T}c_i\nabla\psi\right)\right],\qquad \nabla^2\psi = -\frac{e}{\varepsilon}\sum_i z_i c_i,$$

where $D_i$ is the diffusion coefficient, $e$ the elementary charge, $\varepsilon$ the permittivity, and $\psi$ the electric potential [D38-B41, D38-B47]. The first equation is the Nernst–Planck flux (drift by the field $-\nabla\psi$ plus diffusion); the second is Poisson's equation closing the field self-consistently [D38-B41]. Symbols: $c_i$ in mM or number density; $D_i$ in m²/s; $\psi$ in V; the thermal voltage $k_{\rm B}T/e \approx 26.7$ mV at 310 K [D38-B70].

**Assumptions:** continuum concentrations (valid for channels wider than a few hydration shells); ions move independently (no ion–ion correlations beyond mean field); solvent is a dielectric continuum. **Validity:** Level B–C — PNP is the standard tool for ion-channel permeation and membrane transport, but it neglects discrete molecular effects (dehydration barriers, knock-on mechanisms, specific ion–protein interactions) that dominate selectivity in narrow channels [D38-B47]. The PNP equations reduce to Nernst–Planck in 1D for a constant field (recovering GHK) and to pure diffusion when $\nabla\psi=0$ [D38-B41]. See D11 (electrodiffusion) and D39 (electrochemistry); biophysics uses the 1D steady-state form for channel flux calculations [D38-B47].

### 5.2.5 Single-channel current statistics: $I = \gamma(V - E_{\rm rev})$ and open probability

A single ion channel is a stochastic switch between conducting (open) and non-conducting states. When open it carries current

$$I = \gamma(V - E_{\rm rev}),$$

where $\gamma$ is the single-channel conductance (pS; typically 10–300 pS), $V$ the membrane voltage, and $E_{\rm rev}$ the reversal potential ($\approx E_{\rm ion}$ for selective channels) [D38-B6, D38-B47]. Symbols: $I$ in pA (pS×mV = pA); $\gamma$ in pS; voltages in mV [D38-B70].

The **open probability** $P_o(V)$ is the fraction of time the channel is open; for a two-state channel with rates $\alpha(V)$ (opening) and $\beta(V)$ (closing), $P_o=\alpha/(\alpha+\beta)$ at steady state. The macroscopic current is $I_{\rm macro}=N\gamma P_o(V)(V-E_{\rm rev})$, with $N$ the channel count — the bridge between single-channel statistics and whole-cell currents [D38-B6, D38-B47]. **Assumptions:** independent channels; single conductance when open; ohmic open state (fails for inward rectifiers). **Validity:** Level A for two-state descriptions of many channels; Level B–C for Markov-state models with 3–10 states fitted to single-channel data [D38-B47]. This framework underlies Hodgkin–Huxley: the $m^3h$ and $n^4$ gating variables are macroscopic fits to what are now known to be Markov-state channel kinetics [D38-B5, D38-B6].

### 5.2.6 Osmotic pressure (van 't Hoff): $\Pi = icRT$

The **van 't Hoff equation** gives the osmotic pressure of an ideal dilute solution:

$$\Pi = i\,c\,R\,T,$$

where $i$ is the van 't Hoff factor (particles per formula unit: $i=2$ for NaCl, $i=1$ for glucose), $c$ the molar concentration, $R$ the gas constant, and $T$ the temperature [D38-B41]. Symbols: $\Pi$ in Pa; $c$ in mol/m³ for SI ($R=8.314$ J/(mol·K)) [D38-B70]. At 310 K, physiological osmolarity $\approx300$ mOsm gives $\Pi\approx300\times8.314\times310\approx7.7\times10^5$ Pa $\approx7.6$ atm — the scale of osmotic forces cells must withstand [D38-B41].

**Assumptions:** ideal dilute solution; solute impermeant to the membrane; temperature constant. **Validity:** Level A thermodynamics for dilute solutions; fails for concentrated solutions (activity coefficients), permeant solutes, and macromolecular crowding [D38-B41, D38-B57]. **Biological role:** osmotic pressure drives water flux through aquaporins and sets cell volume, balanced by the Na⁺/K⁺-ATPase and ion channels in steady state — the "osmotic catastrophe" is prevented by selective permeability [D38-B41, D38-B47]. The Donnan equilibrium (charged impermeant macromolecules inside the cell) modifies the simple result and is treated in Part 7 [D38-B41].

**Figure D38-5.2 — Membrane transport equations: geometry and flux.** A three-panel schematic. Left: lipid bilayer cross-section showing the electrical double layer, the Nernst–Planck flux components (diffusive $-D\nabla c$ and drift $-zcD\nabla\psi/k_{\rm B}T$), and the transmembrane potential $\psi$ dropping across the ~4 nm hydrophobic core. Center: single-channel I–V curve for a K⁺ channel: Ohmic line $I=\gamma(V-E_{\rm K})$ crossing zero at $E_{\rm K}=-80$ mV, slope $\gamma$ annotated (e.g., 20 pS). Right: osmotic-balance cartoon — a cell with impermeant anions at intracellular osmolarity equal to extracellular 300 mOsm, with aquaporin water channels and the Na⁺/K⁺ pump maintaining the gradient [D38-B41, D38-B47, D38-B70].

## 5.2→5.3 transition note

**The membrane equations of §5.2 set the boundary conditions — ionic gradients, permeabilities, osmotic balance — that the electrophysiology equations of §5.3 exploit to generate signals.**

## 5.3 Electrophysiology equations

### 5.3.1 Cable equation: $\lambda^2\partial^2 V/\partial x^2 = \tau\,\partial V/\partial t + V - V_{\rm rest}$

The cable equation (Hodgkin & Rushton 1937) describes voltage spread along a one-dimensional cable-like structure — dendrite, axon, muscle fiber — with axial current, membrane capacitance, and ionic leak [D38-B4]. In its standard passive form

$$\lambda^2\frac{\partial^2 V}{\partial x^2} = \tau\frac{\partial V}{\partial t} + V - V_{\rm rest},$$

where the **space constant** $\lambda=\sqrt{R_md/(4R_i)}$ ($R_m$ specific membrane resistance in Ω·cm², $d$ fiber diameter in cm, $R_i$ intracellular resistivity in Ω·cm) sets the exponential decay length of a steady-state voltage perturbation, and the **time constant** $\tau=R_mC_m$ ($C_m$ specific membrane capacitance in F/cm², typically $\approx1\ \mu$F/cm²) sets the charging time [D38-B4, D38-B48]. Units: $\lambda$ in cm or mm; $\tau$ in ms [D38-B70].

**Worked Example D38-WE-10 — Cable constants of the squid giant axon.** Take $d=0.05$ cm (0.5 mm diameter), $R_m=1000\ \Omega\cdot\mathrm{cm}^2$, $C_m=1\ \mu$F/cm² $=10^{-6}$ F/cm², $R_i=70\ \Omega\cdot$cm. Then $\lambda=\sqrt{R_md/(4R_i)}=\sqrt{1000\times0.05/(4\times70)}=\sqrt{0.1786}=0.423$ cm $=4.23$ mm, and $\tau=R_mC_m=10^{-3}$ s $=1$ ms. **Unit check:** $R_md/R_i$ has units cm², so $\lambda$ is in cm ✓. These values are consistent with measurements ($\lambda\sim$ several mm, $\tau\sim$1 ms) [D38-B4, D38-B48]. $\lambda$ sets how far a subthreshold potential spreads ($V(x)\propto e^{-x/\lambda}$); $\tau$ sets the membrane charging rate. **Assumptions:** uniform cable; linear passive membrane; isopotential across the cross-section (valid when $d\ll\lambda$). **Validity:** Level A within assumptions; real neurons require the Hodgkin–Huxley treatment or compartmental models [D38-B4, D38-B48].

### 5.3.2 Hodgkin–Huxley equations: $C_m\,dV/dt = -I_{\rm ion} + I_{\rm ext}$

The Hodgkin–Huxley equations (Hodgkin & Huxley 1952) couple membrane voltage to ionic currents and gating variables. The membrane equation is

$$C_m\frac{dV}{dt} = -g_{\rm Na}m^3h(V - E_{\rm Na}) - g_{\rm K}n^4(V - E_{\rm K}) - g_L(V - E_L) + I_{\rm ext},$$

with gating variables obeying first-order kinetics $dy/dt=\alpha_y(V)(1-y)-\beta_y(V)y$ for $y\in\{m,h,n\}$ [D38-B5]. Symbols: $C_m$ in $\mu$F/cm²; $g$ in mS/cm²; voltages in mV; $I_{\rm ext}$ in $\mu$A/cm²; $\alpha,\beta$ in ms⁻¹ [D38-B70]. The $m^3h$ and $n^4$ powers encode cooperative gating: Na⁺ activation requires three independent subunits, inactivation one; K⁺ activation requires four — phenomenological fits to voltage-clamp data that modern Markov models replace with explicit state transitions [D38-B5, D38-B6].

**Assumptions:** uniform isopotential patch (space-clamped); Ohmic currents with voltage-independent reversal potentials; independent Markovian gating; no intracellular calcium dynamics. **Validity:** Level A for the squid giant axon — it predicted the action-potential shape, threshold, refractory period, and velocity before they were fully measured; Level B–C for other excitable cells, where parameters must be refit and additional currents (Ca²⁺, A-type K⁺, hyperpolarization-activated) added [D38-B5, D38-B48]. HH is the most successful mathematical model in biophysics — four ODEs with measurable parameters replacing a complex biological phenomenon [D38-B5].

### 5.3.3 Space constant $\lambda$ and time constant $\tau$ definitions

The **space constant** $\lambda=\sqrt{R_md/(4R_i)}$ and **time constant** $\tau=R_mC_m$ are the two characteristic scales of the cable equation: $\lambda$ (length, cm or mm) sets the spatial decay of a steady-state voltage perturbation; $\tau$ (time, ms) sets the membrane charging/discharging rate [D38-B4, D38-B48].

These constants are measurable physiological quantities, not just mathematical conveniences: $\lambda$ is measured by injecting current and recording voltage decay with distance; $\tau$ by the voltage response to a current step [D38-B48]. In myelinated axons the myelin sheath raises $R_m$ dramatically, effectively increasing $\lambda$ and enabling saltatory conduction at speeds up to ~100 m/s [D38-B5, D38-B48]. In dendrites $\lambda$ is small (~100–500 $\mu$m) because thin processes have high axial resistance, making dendrites electrically compact — voltage signals attenuate with distance from the soma [D38-B48]. The constants are Level A definitions; specific values are Level B measurements [D38-B4, D38-B48].

### 5.3.4 FitzHugh–Nagumo reduction; excitable vs oscillatory regimes

The **FitzHugh–Nagumo (FHN) model** is a two-variable reduction of Hodgkin–Huxley that captures the essential excitable dynamics with minimal complexity [D38-B5, D38-B50]. The equations are

$$\frac{dv}{dt} = v - \frac{v^3}{3} - w + I_{\rm ext},\qquad \frac{dw}{dt} = \epsilon(v + a - bw),$$

where $v$ is a voltage-like variable, $w$ a recovery variable, $\epsilon\ll1$ a timescale-separation parameter, and $a,b$ shape parameters [D38-B50]. The cubic $v-v^3/3$ provides nonlinear excitability (threshold, refractory period); the slow variable $w$ provides recovery [D38-B50].

The FHN model exhibits two regimes: **excitable** (a stable fixed point with a threshold; supra-threshold perturbations produce a large excursion before returning) and **oscillatory** (a stable limit cycle; the system fires repetitively without input). The transition occurs at a Hopf bifurcation as parameters vary [D38-B50]. Level B as a qualitative model — it reproduces the phase-plane topology of HH but not quantitative predictions — and Level A as mathematical analysis of excitable media [D38-B50]. FHN is the standard teaching tool for action potentials, excitable-media waves, and oscillation onset [D38-B50, D38-B41].

### 5.3.5 Synaptic transmission equations: quantal release and postsynaptic current kinetics

Chemical synaptic transmission converts a presynaptic action potential into a postsynaptic current via vesicle release. The **quantal hypothesis** (Fatt & Katz 1952; del Castillo & Katz 1954) states that neurotransmitter is released in discrete packets (quanta), each producing a miniature postsynaptic potential; the evoked response is the sum of $n$ quanta, with $n$ Poisson-distributed according to calcium influx [D38-B17, D38-B19].

The postsynaptic current is often modeled as a sum of exponential decays:

$$I_{\rm syn}(t) = \sum_k g_k P_o(t - t_k)(V - E_k),$$

where $g_k$ is the conductance of synapse type $k$, $P_o$ its open probability (often $P_o(t)=e^{-t/\tau_{\rm decay}}(1-e^{-t/\tau_{\rm rise}})$ for AMPA receptors), $t_k$ presynaptic spike times, and $E_k$ the reversal potential [D38-B19, D38-B48]. A single vesicle release gives miniature current amplitude $i_{\rm mEPSC}=\gamma_{\rm single}P_o(V-E_k)$ with $\gamma_{\rm single}\approx10$–$20$ pS for AMPA receptors [D38-B6, D38-B47].

**Assumptions:** independent release sites; instantaneous fusion relative to channel gating; negligible desensitization (or separately modeled). **Validity:** Level A for the quantal framework (directly observed in miniature end-plate potentials); Level B–C for specific kinetic forms, which vary by receptor and synapse [D38-B19, D38-B48]. The framework connects single-channel statistics (§5.2.5) to network-level synaptic integration and is the physical basis of neural computation treated in Part 7 [D38-B19, D38-B62].

**Figure D38-5.3 — Hodgkin–Huxley phase portrait and action potential.** A two-panel schematic. Left: phase-plane portrait in the $V$–$n$ plane (FitzHugh–Nagumo reduction) showing the nullclines, the stable resting state at $(V_{\rm rest}, n_{\rm rest})\approx(-65, 0.3)$ mV, the threshold separatrix, and a large excursion trajectory for the action potential; arrows show flow direction. Right: voltage trace $V(t)$ showing the all-or-none action potential rising from $-65$ mV to $+40$ mV in ~1 ms, with gating variables $h$ and $n$ overlaid (fast $m$ activation, slow $h$ inactivation, delayed $n$ activation) [D38-B5, D38-B48, D38-B50].

## 5.4 Mechanics and biomechanics equations

### 5.4.1 Hookean elasticity: $\sigma = C:\varepsilon$; Young's modulus, Poisson ratio

The general linear elastic constitutive relation is

$$\sigma_{ij} = C_{ijkl}\varepsilon_{kl},$$

where $\sigma_{ij}$ is the stress tensor, $\varepsilon_{kl}=\tfrac12(\partial u_k/\partial x_l+\partial u_l/\partial x_k)$ the strain tensor, and $C_{ijkl}$ the fourth-rank elasticity tensor [D38-B9, D38-B59]. For an isotropic material, $C_{ijkl}$ reduces to Young's modulus $E$ and Poisson's ratio $\nu$: uniaxial stress–strain is $\sigma=E\varepsilon$ with lateral contraction $\varepsilon_{\rm lateral}=-\nu\varepsilon_{\rm axial}$ [D38-B9, D38-B59].

Symbols: $\sigma$ in Pa (kPa for soft tissue); $E$ in Pa; $\nu$ dimensionless (~0.5 for incompressible tissue); $C_{ijkl}$ in Pa [D38-B70]. **Assumptions:** linear response (small strains, typically $\varepsilon<1\%$); isotropy (rarely true — see §4.4.1); elasticity (no viscous/plastic terms — real tissue is viscoelastic) [D38-B59, D38-B63]. **Validity:** Level A continuum mechanics (D09); Level C for biological tissue, where nonlinearity, anisotropy, and viscoelasticity are often essential [D38-B9, D38-B59]. Young's moduli span ~$10^6$ in biology: ~1 kPa for brain to ~1 GPa for bone — reflecting hierarchical composite structure [D38-B59].

### 5.4.2 Muscle models: Hill force–velocity equation; cross-bridge kinetics

The **Hill equation** (Hill 1938) describes the force–velocity relation of contracting muscle:

$$(P + a)(v + b) = (P_0 + a)b = \text{constant},$$

where $P$ is the load, $v$ the shortening velocity, $P_0$ the isometric (zero-velocity) force, and $a$, $b$ empirical constants [D38-B29, D38-B33]. The curve gives maximum velocity $v_{\rm max}=bP_0/a$ at zero load and maximum force $P_0$ at zero velocity [D38-B29]. Symbols: $P$ in N or kPa·mm²; $v$ in lengths/s or m/s [D38-B70].

**Physical interpretation:** the Hill equation is a phenomenological fit to the observation that muscle force decreases hyperbolically with shortening velocity. The modern explanation is the **cross-bridge cycle**: myosin heads bind actin, undergo a power stroke, and detach; cross-bridge cycling rate is load-limited, producing the force–velocity relation [D38-B44, D38-B54]. The Huxley 1957 cross-bridge model makes this quantitative with explicit rate constants; the sliding-filament mechanism (Huxley & Niedergerke; Huxley & Hanson 1954) established that contraction occurs by actin–myosin sliding, not filament shortening [D38-B94]. **Assumptions:** steady-state contraction; uniform sarcomere length; temperature-dependent constants. **Validity:** Level A as an empirical law; Level B as a consequence of cross-bridge kinetics; Level C for specific parameter values, which vary by muscle type, temperature, and fatigue [D38-B29, D38-B54].

### 5.4.3 Poiseuille flow: $Q = \pi R^4\Delta P/(8\eta L)$; Murray's law: $r_{\rm parent}^3 = \sum r_{\rm daughter}^3$

**Poiseuille's law** gives the volumetric flow rate through a cylindrical tube of radius $R$ and length $L$ under pressure gradient $\Delta P$:

$$Q = \frac{\pi R^4 \Delta P}{8\eta L},$$

where $\eta$ is the dynamic viscosity [D38-B8, D38-B43]. The $R^4$ dependence is critical: doubling the radius increases flow 16-fold, which is why vascular trees must branch precisely. Symbols: $Q$ in m³/s; $\eta$ in Pa·s (blood $\approx3$–$4$ mPa·s, water $1$ mPa·s at 20 °C) [D38-B70]. **Assumptions:** laminar flow ($Re\ll2300$); Newtonian fluid (blood is non-Newtonian at low shear); rigid tube; fully developed flow. **Validity:** Level A for Newtonian fluids in rigid tubes; Level B–C for blood, where the Fahraeus–Lindqvist effect and vessel compliance require corrections [D38-B8, D38-B43].

**Murray's law** states that optimal vascular branching minimizes pumping cost plus blood-volume maintenance cost:

$$r_{\rm parent}^3 = \sum_i r_{\rm daughter,i}^3,$$

or $r_p^3=r_1^3+r_2^3$ for a single bifurcation [D38-B30, D38-B63]. **Derivation:** minimize total power $P=Q\Delta P+k\pi r^2L$ subject to flow conservation and Poiseuille's law; the optimum gives the cubic relation [D38-B30]. Murray's law predicts a symmetric branching ratio $r_d/r_p\approx2^{-1/3}\approx0.79$, consistent with measured arterial geometry [D38-B30, D38-B63]. Level B as a design principle — real trees deviate due to pulsatility, non-Newtonian effects, and developmental constraints — but it captures the essential physics of optimal transport networks [D38-B30].

### 5.4.4 Froude number $Fr = v/\sqrt{gL}$; Strouhal number $St = fL/v$

Two dimensionless numbers govern animal locomotion. The **Froude number** $Fr=v/\sqrt{gL}$ compares inertial to gravitational forces; dynamically similar gaits occur at the same $Fr$, so larger animals move faster ($v\propto\sqrt L$) for the same gait [D38-B60, D38-B64]. The **Strouhal number** $St=fL/v$ ($f$ = tail/wingbeat frequency, $L$ = characteristic length) measures oscillation-to-advection ratio; efficient undulatory propulsion occurs at $St\approx0.2$–$0.4$ across fish, birds, and insects — a remarkable universality [D38-B37, D38-B60].

Symbols: dimensionless; $v$ in m/s; $g=9.81$ m/s²; $L$ in m; $f$ in Hz [D38-B70]. **Assumptions:** the identified forces dominate; systems are dynamically similar across scales. **Validity:** Level B scaling laws — they organize locomotion data successfully but are not exact; species deviate for ecological and anatomical reasons [D38-B60, D38-B64]. The Strouhal universality is Level C: the vortex-shedding synchronization mechanism is still being elucidated [D38-B37, D38-B65].

### 5.4.5 Allometric scaling laws: Kleiber's law $B \propto M^{3/4}$; WBE fractal model

**Kleiber's law** states that metabolic rate $B$ scales with body mass $M$ as $B\propto M^{3/4}$ across 27 orders of magnitude, from bacteria to whales [D38-B64]. The **West–Brown–Enquist (WBE) model** derives this exponent from fractal resource-distribution networks: if metabolism is limited by delivery through a space-filling fractal network (vascular, respiratory) optimized for minimal dissipation, then $B\propto M^{3/4}$ follows [D38-B65].

**Derivation sketch:** assume $k$ network levels with $N_i=\gamma^i$ vessels of radius $r_i=\beta^i$; volume-filling requires $\gamma\beta^3=1$; minimizing transport cost gives $\beta=\gamma^{-1/3}$; the delivery rate through terminal vessels yields $B\propto M^{3/(d+1)}$ where $d$ is network dimension — for $d=3$, $B\propto M^{3/4}$ [D38-B65]. Level C as theory — the assumptions (fractal geometry, optimized network, area-preserving branching) are only approximately satisfied — but Level A as an empirical regularity [D38-B64, D38-B65]. The WBE model extends to lifespan $\propto M^{1/4}$ and heart rate $\propto M^{-1/4}$ and remains a central framework in evolutionary biophysics [D38-B65, D38-B61].

### 5.4.6 Wave equation for sound/hearing; cochlear traveling wave dispersion

Sound propagation in biological media obeys the wave equation $\partial^2 p/\partial t^2=c^2\nabla^2 p$ with $c=\sqrt{K/\rho}$ (bulk modulus over density) — for water $c\approx1480$ m/s, for air $c\approx343$ m/s [D38-B10]. The **cochlea** exploits a dispersive traveling wave: basilar-membrane stiffness decreases from base to apex, so different frequencies peak at different positions — the place code [D38-B31, D38-B104].

Békésy's experiments (1940s–1960s; Nobel 1961) showed the traveling wave propagates from base to apex with amplitude peaking at the characteristic frequency, and that it is **nonlinear** — sharpened by outer-hair-cell electromotility, providing frequency selectivity beyond passive mechanics [D38-B104]. The passive traveling wave is Level A (Békésy's measurements are definitive); active amplification is Level B (supported by otoacoustic emissions) [D38-B104, D38-B59]. The cochlea is a mechanical Fourier analyzer — a remarkable example of physics enabling sensory function [D38-B104].

## 5.5 Neural dynamics and information equations

### 5.5.1 Wilson–Cowan rate equations; mean-field neural populations

The **Wilson–Cowan equations** describe the average firing rate of excitatory ($E$) and inhibitory ($I$) neuron populations:

$$\tau_E\frac{dE}{dt} = -E + S_e(w_{EE}E - w_{EI}I + P_E),\qquad \tau_I\frac{dI}{dt} = -I + S_i(w_{IE}E - w_{II}I + P_I),$$

where $S_e,S_i$ are sigmoid activation functions, $w_{ij}$ synaptic weights, $P$ external inputs, $\tau$ time constants [D38-B31]. Symbols: $E,I$ firing rates (Hz); $\tau$ in ms [D38-B70]. The sigmoid $S(x)=1/(1+e^{-x})$ or $S(x)=\max(0,x)$ captures neural threshold nonlinearity [D38-B31, D38-B50].

**Assumptions:** identical neurons within each population; firing rates are the relevant variable; instantaneous or simply delayed synapses; deterministic (stochastic extensions needed for fluctuations). **Validity:** Level B mean-field — captures population phenomena (bistability, oscillations, cortical traveling waves) but fails when single-spike timing matters or correlations are strong [D38-B31, D38-B50]. Wilson–Cowan is the foundation of neural field theory, which extends it to spatially extended cortex [D38-B50, D38-B62].

### 5.5.2 Leaky integrate-and-fire and conductance-based neuron models

The **leaky integrate-and-fire (LIF) model** is the simplest spiking neuron model: the membrane potential obeys

$$\tau_m\frac{dV}{dt} = -(V - E_L) + R\,I(t),$$

with a hard threshold $V_{\rm th}$: when $V$ reaches $V_{\rm th}$, a spike is emitted and $V$ resets to $V_{\rm reset}$ [D38-B50]. Symbols: $\tau_m=R_mC_m$ in ms; $V$ in mV; $I$ in nA/pA [D38-B70]. LIF ignores detailed ionic currents but captures threshold-and-reset dynamics; it is the workhorse of large-scale computational neuroscience [D38-B50].

**Conductance-based models** replace the simple leak with voltage-dependent synaptic conductances:

$$C_m\frac{dV}{dt} = -g_L(V - E_L) - \sum_s g_s(t)(V - E_s) + I(t),$$

where $g_s(t)$ are synaptic conductances with spike-triggered kinetics (e.g., $g_s(t)=\bar g_s\sum_k\alpha(t-t_k)$) [D38-B50, D38-B62]. These capture shunting inhibition, reversal potentials, and dendritic integration better than current-based LIF, at higher computational cost [D38-B50]. **Validity:** Level B for LIF (qualitative spike timing); Level B–C for conductance-based models (quantitative for specific cell types) [D38-B50].

### 5.5.3 Shannon information: $H(X) = -\sum p(x)\log p(x)$; mutual information $I(X;Y)$

Shannon's entropy $H(X)=-\sum_x p(x)\log_2 p(x)$ (bits) measures the uncertainty of a discrete variable; the mutual information $I(X;Y)=H(X)-H(X|Y)=\sum_{x,y}p(x,y)\log[p(x,y)/(p(x)p(y))]$ measures the reduction in uncertainty about $X$ gained by observing $Y$ [D38-B89]. In neural coding, $I(\text{stimulus};\text{response})$ quantifies information carried about a stimulus; the **information rate** (bits/s) sets a coding-efficiency bound [D38-B62, D38-B50].

For continuous variables, differential entropy $h(X)=-\int p(x)\log p(x)\,dx$ can be negative and is not coordinate-invariant; mutual information remains well-defined and non-negative [D38-B89]. **Assumptions:** stationary stimulus/response distributions; memoryless coding (for rate calculations). **Validity:** Level A as mathematics (Shannon 1948); Level C–D as a description of neural coding — whether the brain "uses" information efficiently, and whether information measures capture the relevant code, is an active research area [D38-B62, D38-B50]. The framework underlies efficient-coding theories (Barlow, Attneave) and Bayesian brain hypotheses [D38-B62].

### 5.5.4 Neural avalanche statistics: power-law size distribution $P(s) \propto s^{-\tau}$

**Neural avalanches** are cascades of neural activity propagating through cortical networks; their size distribution follows a power law $P(s)\propto s^{-\tau}$ with exponent $\tau\approx1.5$ (near the mean-field branching-process prediction $\tau=3/2$) [D38-B33]. Beggs & Plenz (2003) showed that cortical slice recordings exhibit avalanche statistics consistent with a system at **self-organized criticality** — a state where the branching ratio is tuned to unity, producing scale-free activity [D38-B33].

The power-law distribution implies no characteristic avalanche size — activity occurs at all scales from single spikes to network-wide events. **Assumptions:** locally connected networks with balanced excitation/inhibition; synaptic depression provides the slow negative feedback tuning the system to criticality; avalanches defined by thresholded activity above baseline [D38-B33, D38-B50]. **Validity:** Level B as an empirical regularity (replicated across species and regions); Level C–D as evidence for criticality — alternative explanations (homeostatic tuned criticality, or power-law statistics of weakly coupled processes) are actively debated [D38-B33, D38-B62]. Whether criticality is functionally advantageous is unresolved [D38-B33].

### 5.5.5 Connectionist dynamics: synaptic plasticity rules (STDP, Hebbian) — phenomenological level

**Hebbian plasticity** states that synapses strengthen when pre- and postsynaptic neurons are co-active; mathematically, $\Delta w\propto x_{\rm pre}x_{\rm post}$ [D38-B50, D38-B62]. **Spike-timing-dependent plasticity (STDP)** refines this: the sign and magnitude of $\Delta w$ depend on the timing $\Delta t=t_{\rm post}-t_{\rm pre}$, with causal timing ($\Delta t>0$) producing potentiation and anti-causal timing depression [D38-B50]:

$$\Delta w(\Delta t) = \begin{cases} A_+ e^{-\Delta t/\tau_+} & \Delta t > 0 \\ -A_- e^{\Delta t/\tau_-} & \Delta t < 0 \end{cases}$$

with $\tau_+\approx\tau_-\approx20$ ms [D38-B50]. **Physical basis:** NMDA-receptor coincidence detection (requiring pre- and postsynaptic depolarization to relieve Mg²⁺ block), calcium-dependent signaling (CaMKII, calcineurin), and AMPA-receptor trafficking [D38-B62]. **Validity:** Level B as a phenomenological rule; Level C as a complete theory — real synapses show metaplasticity, heterosynaptic effects, and structural plasticity that simple STDP misses [D38-B50, D38-B62].

## 5.6 Evolutionary biophysics equations

### 5.6.1 Fitness landscape formalism: $W(x) = \exp(-U(x)/k_{\rm B}T)$-analog; adaptive dynamics

The **fitness landscape** maps genotype or phenotype $x$ to reproductive success $W(x)$; populations evolve by climbing it via mutation and selection [D38-B61, D38-B65]. The physics analogy treats $-\ln W(x)$ as an effective potential $U(x)$, with mutation as diffusion and selection as drift — a formal analogy, not literal thermodynamics [D38-B61].

**Adaptive dynamics** describes long-term evolutionary dynamics in trait space: the **canonical equation** $\dot{x}=k\cdot\partial s(x,y)/\partial y|_{y=x}$ gives the trait-evolution rate, where $s(x,y)$ is the invasion fitness of a rare mutant $y$ in resident $x$ [D38-B61]. Level C as theory — assumes rare mutations, small trait effects, ecological equilibrium — but has generated testable predictions about evolutionary branching and speciation [D38-B61]. Specific fitness landscapes are Level C–D and difficult to measure directly [D38-B61, D38-B65].

### 5.6.2 Mutation–selection balance; error catastrophe (Eigen) — physics framing

The **mutation–selection balance** describes the equilibrium frequency of deleterious mutations: at mutation rate $\mu$ per genome per generation and selection coefficient $s$, the mutation load is $L\approx\mu/s$ for rare deleterious alleles [D38-B61]. The **error catastrophe** (Eigen 1971) states that if the mutation rate exceeds a threshold — roughly one error per genome per replication, i.e., $Lq>1$ for genome length $L$ and per-site error rate $q$ — the population cannot maintain the master sequence and collapses into a quasispecies cloud of mutants [D38-B61].

**Physics framing:** the quasispecies model is mathematically identical to a directed polymer in a random medium or a noisy Hopfield network — the genome is the ground state, mutations are thermal noise, selection is the energy landscape [D38-B61, D38-B49]. The error threshold $q_c\approx\ln\sigma/L$ ($\sigma$ = selective advantage of the master sequence) is Level B as theory; biological relevance is Level C — RNA viruses operate near the threshold (explaining high mutation rates and drug resistance), while DNA organisms have proofreading and repair pushing them far below it [D38-B61]. Quasispecies physics connects evolution to disordered systems and spin glasses [D38-B49, D38-B61].

### 5.6.3 Reliability theory of aging: hazard function $h(t)$, Gompertz law $\mu(t) \propto e^{\gamma t}$

The **Gompertz law** describes the empirical regularity that human mortality rate increases exponentially with age: $\mu(t)=Ae^{\gamma t}$, with $A\approx10^{-5}$ yr⁻¹ and $\gamma\approx0.08$–$0.10$ yr⁻¹ (doubling time ~7–9 years), holding well from age ~30 to ~85 across populations [D38-B61, D38-B65].

**Reliability-theory interpretation:** if an organism is a system of $N$ redundant components failing independently, and death occurs when a critical fraction fails, the system hazard rate rises with age as components are depleted — a mechanical analogy to wear-out failure [D38-B61]. **Candidate mechanisms:** accumulation of molecular damage (protein oxidation, DNA lesions, telomere shortening), loss of proteostasis, mitochondrial dysfunction — consistent with the framework but not unified into a predictive theory [D38-B61, D38-B65]. **Validity:** Level A as an empirical law; Level C–D as explanation — the Gompertz law is observed but its microscopic origin remains a deep open problem [D38-B61]. Its near-universality across species suggests a deep physical constraint on aging [D38-B65].

### 5.6.4 Allometric constraints on locomotion: cost of transport scaling

The **cost of transport (COT)** — energy per unit mass per unit distance — scales with body size and locomotor mode. For running mammals COT $\propto M^{-1/6}$ approximately; for swimming fish COT has a minimum at intermediate speeds; for flying birds COT $\propto M^{1/3}$ approximately [D38-B60, D38-B64]. These relations arise from the balance of inertial/gravitational forces (Froude number), muscle mechanics (Hill equation), and hydrodynamic drag [D38-B60].

**Physical derivation:** for running, cost is dominated by supporting weight and accelerating/decelerating limbs; scaling exponents are constrained by the requirement that muscle stress and strain stay constant across sizes [D38-B60, D38-B64]. For swimming, cost is dominated by drag $\propto\rho v^2L^2$; balancing against muscle power $\propto M$ gives COT $\propto v^2/M^{1/3}$ for geometrically similar animals [D38-B60]. **Validity:** Level B as empirical scaling; Level C as theory — exponents depend on gait, muscle architecture, and environment [D38-B60, D38-B65]. The framework explains why large animals prefer walking, why flight is expensive, and why migration routes exploit tailwinds [D38-B60, D38-B64].

### 5.6.5 Reaction–diffusion morphogenesis (Turing) — biological patterning

Turing's 1952 reaction–diffusion model showed that coupled chemical reactions with different diffusion rates can spontaneously generate spatial patterns from a homogeneous state — the **Turing instability** [D38-B88]. The minimal model is two species: an activator $A$ promoting its own production and an inhibitor $B$ suppressing $A$; with $D_B\gg D_A$ (inhibitor diffuses faster), the homogeneous steady state becomes unstable to spatial perturbations with wavelength $\lambda\sim\sqrt{D_B/k}$ ($k$ a reaction rate) [D38-B88].

**Applicability:** Turing patterns have been invoked for animal-coat spots and stripes (leopard, zebra), digit patterning, hair-follicle spacing, and fish pigment patterns [D38-B41, D38-B88]. **Evidence status:** the mathematics is Level A; biological applications are Level C–D — Turing patterns have been reproduced in synthetic chemical systems (CIMA reaction, in-vitro protein patterning) and some biological contexts, but many developmental patterns are now known to be controlled by gene-regulatory networks and positional information rather than pure reaction–diffusion [D38-B41, D38-B88]. The Turing mechanism remains a candidate for *some* patterns but is not a universal morphogenesis theory; it connects to D49 and D50 [D38-B88, D38-B41].

*Note: §5.6.5 is the second treatment of Turing morphogenesis in this treatise — §4.2.1 develops the instability mathematics; this section catalogues the equation and its evidence status within Part 5's equation-indexing role.*

## 5.7 Equation catalog and cross-reference index

### 5.7.1 Master equation index

The following table catalogs the governing equations introduced in Parts 3–5 with symbols, units, assumptions, evidence level, and section home. Derivations are in the cited sections.

| # | Equation | Symbols (units) | Key assumption | Level | Home |
|---|----------|-----------------|----------------|-------|------|
| E1 | $G(x) = -k_{\rm B}T\ln P(x)$ | $G$ (J) | equilibrium, sufficient statistics | A (def) / B–C | §5.1.1 |
| E2 | Detailed balance $P_i k_{i\to j} = P_j k_{j\to i}$ | $P$, $k$ (s⁻¹) | equilibrium, Markov | A | §5.1.2, §4.3.1 |
| E3 | Jarzynski $\langle e^{-W/k_{\rm B}T}\rangle = e^{-\Delta F/k_{\rm B}T}$ | $W$, $\Delta F$ (J) | classical, time-symmetric | A / B–C | §5.1.3 |
| E4 | Crooks $P_F(W)/P_R(-W) = e^{(W-\Delta F)/k_{\rm B}T}$ | prob. density | same as E3 | A / B–C | §5.1.3 |
| E5 | Bell $k(F) = k_0 e^{Fx_b/k_{\rm B}T}$ | $k$ (s⁻¹), $F$ (pN), $x_b$ (nm) | single barrier | B | §5.1.4 |
| E6 | Marko–Siggia $F = (k_{\rm B}T/A)[(1-z/L)^{-2}/4 - 1/4 + z/L]$ | $F$ (pN), $A,L,z$ (nm) | ideal WLC | A/B | §5.1.5 |
| E7 | $A = \kappa/(k_{\rm B}T)$ | $A$ (nm), $\kappa$ (pN·nm) | semiflexible polymer | B | §5.1.6 |
| E8 | Helfrich $H = (\kappa/2)\int(2H-c_0)^2dA + \sigma\int dA + \Delta p\int dV$ | $\kappa$ (J), $c_0$ (nm⁻¹), $\sigma$ (N/m) | continuum, small curvature | A/B | §5.2.1 |
| E9 | Nernst $E_{\rm ion} = (RT/zF)\ln([\mathrm{ion}]_{\rm out}/[\mathrm{ion}]_{\rm in})$ | $E$ (V), $c$ (mM) | single permeant ion | A | §5.2.2 |
| E10 | GHK $V_m = (RT/F)\ln(\text{num}/\text{den})$ | $V_m$ (V) | constant field | A/B | §5.2.3 |
| E11 | PNP $\partial c_i/\partial t = \nabla\cdot[D_i(\nabla c_i + z_i e c_i\nabla\psi/k_{\rm B}T)]$ | $c_i$ (mM), $D_i$ (m²/s) | continuum, independent ions | B–C | §5.2.4 |
| E12 | Channel $I = \gamma(V - E_{\rm rev})$ | $I$ (pA), $\gamma$ (pS) | ohmic open state | A/B | §5.2.5 |
| E13 | van 't Hoff $\Pi = icRT$ | $\Pi$ (Pa), $c$ (mol/m³) | ideal dilute, semipermeable | A | §5.2.6 |
| E14 | Cable $\lambda^2 V_{xx} = \tau V_t + V - V_{\rm rest}$ | $\lambda$ (cm), $\tau$ (ms) | uniform passive cable | A | §5.3.1 |
| E15 | HH $C_m dV/dt = -\sum g_i m_i^{p_i}h_i^{q_i}(V-E_i) + I_{\rm ext}$ | $C_m$ ($\mu$F/cm²), $g$ (mS/cm²) | isopotential patch | A (squid)/B–C | §5.3.2 |
| E16 | $\lambda = \sqrt{R_m d/(4R_i)}$, $\tau = R_m C_m$ | $R_m$ (Ω·cm²), $d$ (cm) | uniform cable | A | §5.3.3 |
| E17 | FHN $\dot v = v - v^3/3 - w + I$, $\dot w = \epsilon(v+a-bw)$ | $v$, $w$ | 2-variable reduction | B | §5.3.4 |
| E18 | Quantal $I_{\rm syn} = \sum_k g_k P_o(t-t_k)(V-E_k)$ | $g$ (nS) | independent release sites | A/B–C | §5.3.5 |
| E19 | Hooke $\sigma_{ij} = C_{ijkl}\varepsilon_{kl}$ | $\sigma$ (Pa) | linear, small strain | A/C | §5.4.1 |
| E20 | Hill $(P+a)(v+b) = (P_0+a)b$ | $P$ (kPa·mm²), $v$ (L₀/s) | steady-state, uniform sarcomeres | A/B | §5.4.2 |
| E21 | Poiseuille $Q = \pi R^4\Delta P/(8\eta L)$ | $\eta$ (Pa·s) | laminar, Newtonian, rigid | A/B–C | §5.4.3 |
| E22 | Murray $r_p^3 = \sum r_{d,i}^3$ | $r$ (mm) | optimal transport | B | §5.4.3 |
| E23 | Froude $Fr = v/\sqrt{gL}$ | dimensionless | dynamic similarity | B | §5.4.4 |
| E24 | Strouhal $St = fL/v$ | dimensionless | oscillatory propulsion | B–C | §5.4.4 |
| E25 | Kleiber $B \propto M^{3/4}$ | $B$ (W), $M$ (kg) | empirical allometry | A/C | §5.4.5 |
| E26 | WBE $B \propto M^{3/(d+1)}$ | $d$ = network dim. | fractal network, optimized | C | §5.4.5 |
| E27 | Wave $\partial^2 p/\partial t^2 = c^2\nabla^2 p$ | $p$ (Pa), $c$ (m/s) | linear acoustics | A | §5.4.6 |
| E28 | Wilson–Cowan $\tau dE/dt = -E + S(wE - wI + P)$ | $E,I$ (Hz) | mean-field, rate coding | B | §5.5.1 |
| E29 | LIF $\tau_m dV/dt = -(V-E_L) + RI(t)$, spike at $V_{\rm th}$ | $\tau_m$ (ms) | threshold-reset | B | §5.5.2 |
| E30 | Conductance $C_m dV/dt = -\sum g_s(t)(V-E_s) + I(t)$ | $g_s$ (nS) | voltage-dependent synapses | B–C | §5.5.2 |
| E31 | Shannon $H(X) = -\sum p\log_2 p$; MI $I(X;Y)=H(X)-H(X|Y)$ | bits | stationary, memoryless | A/C–D | §5.5.3 |
| E32 | Avalanche $P(s) \propto s^{-\tau}$, $\tau \approx 1.5$ | $s$ | critical branching | B/C–D | §5.5.4 |
| E33 | STDP $\Delta w(\Delta t) = A_\pm e^{-\lvert\Delta t\rvert/\tau_\pm}$ | $\Delta t$ (ms) | NMDA coincidence | B | §5.5.5 |
| E34 | Fitness $W(x)$; canonical eq. $\dot x = k\,\partial s/\partial y|_{y=x}$ | trait $x$ | rare mutations, eco. eq. | C | §5.6.1 |
| E35 | Error catastrophe $q_c \approx \ln\sigma/L$ | $q$, $L$ | quasispecies | B/C | §5.6.2 |
| E36 | Gompertz $\mu(t) = Ae^{\gamma t}$, $\gamma\approx0.08$–$0.10$ yr⁻¹ | $\mu$ (yr⁻¹) | empirical mortality law | A/C–D | §5.6.3 |
| E37 | COT $= \dot E/(Mg v)$ | dimensionless | steady locomotion | B–C | §5.6.4 |
| E38 | Turing $\partial c/\partial t = D\nabla^2 c + f(c)$, instability for $D_B\gg D_A$ | $D$ (m²/s) | activator–inhibitor | A/C–D | §5.6.5 |
| E39 | Langevin $\gamma\dot x = -\nabla U + \xi(t)$ | $\gamma$ (kg/s) | overdamped | A | §4.1.2 |
| E40 | Fokker–Planck $\partial P/\partial t = \nabla\cdot[D\nabla P + (D/k_{\rm B}T)P\nabla U]$ | prob. density | Markov, continuous | A | §4.1.2 |
| E41 | Kramers $k = (\omega_A\omega_B/2\pi\gamma)e^{-\Delta U/k_{\rm B}T}$ | $k$ (s⁻¹) | moderate-high barrier | B | §4.1.3 |
| E42 | Einstein $D = k_{\rm B}T/\gamma$ | $D$ (m²/s) | equilibrium, linear response | A | §4.1.2, §4.3.4 |
| E43 | FDT $S(\omega) = (2k_{\rm B}T/\omega)\,\mathrm{Im}\,\chi(\omega)$ | spectral density | classical equilibrium | A/C–D | §4.3.4 |
| E44 | Shannon rate $R = I(X;Y)/\Delta t$; entropy rate $h$ | bits/s | stationary process | A/C–D | §4.3.5, §5.5.3 |
| E45 | Diffusion-limited $k_D = 4\pi(D_A+D_B)R$ | $k_D$ (m³/s) | spherical sinks, dilute | A/B | §4.1.4 |
| E46 | Berg–Purcell sensing limit (see §3.3.4) | $\delta c/c$ | diffusion-limited | B | §3.3.4 |
| E47 | Master equation $\dot P_i = \sum_j(P_j k_{j\to i} - P_i k_{i\to j})$ | $P_i$, $k$ (s⁻¹) | Markov, discrete | A | §4.1.1 |
| E48 | Rouse $\zeta\dot{\mathbf r}_n = k(\mathbf r_{n+1}-2\mathbf r_n+\mathbf r_{n-1}) + \xi_n$ | $\zeta$ (kg/s), $k$ (N/m) | phantom chain | C | §4.2.5 |
| E49 | Reptation $\tau_{\rm rep} \propto N^3$, $D \propto N^{-2}$ | $N$ | entangled melt | C–D | §4.2.5 |
| E50 | Hill binding $\theta = [L]^n/(K_{1/2}^n + [L]^n)$ | $n$ (Hill coeff.) | phenomenological fit | A/B | §4.2.4 |

### 5.7.2 Dimensionless-group table

The following dimensionless numbers organize biophysical phenomena by the dominant force or timescale balance — the biophysicist's first diagnostic tools.

| Group | Definition | Physical meaning | Typical regime |
|-------|-----------|------------------|----------------|
| Reynolds $Re = \rho v L/\eta$ | inertia/viscosity | $Re\ll1$: Stokes; $Re\gg1$: inertial | cells $10^{-4}$–$10^{-2}$; fish $10^2$–$10^4$ |
| Péclet $Pe = vL/D$ | advection/diffusion | $Pe\ll1$: diffusion; $Pe\gg1$: advection | cell signaling $\sim1$–$10$; chemotaxis $\sim10^2$ |
| Froude $Fr = v/\sqrt{gL}$ | inertia/gravity | $Fr\sim1$: walk/run transition | terrestrial locomotion $\sim0.5$–$2$ |
| Strouhal $St = fL/v$ | oscillation/advection | $St\approx0.2$–$0.4$: efficient propulsion | fish, birds, insects (universal) |
| Deborah $De = \tau_{\rm relax}/\tau_{\rm obs}$ | relaxation/observation | $De\gg1$: elastic; $De\ll1$: viscous | cell rheology $\sim0.1$–$10$ |
| Capillary $Ca = \eta v/\gamma$ | viscous/capillary | $Ca\ll1$: surface-tension; $Ca\gg1$: viscous | blebbing $\sim0.01$; microfluidics $\sim0.1$ |
| Womersley $Wo = L\sqrt{\omega\rho/\eta}$ | unsteady/viscous | $Wo\gg1$: pulsatile; $Wo\ll1$: quasi-steady | arteries $\sim1$–$10$; capillaries $\ll1$ |
| Damköhler $Da = kL/v$ or $kL^2/D$ | reaction/transport | $Da\gg1$: reaction-dominated; $Da\ll1$: transport-limited | enzyme kinetics $\sim0.1$–$10$ |
| Knudsen $Kn = \lambda/L$ | molecular/continuum | $Kn\ll1$: continuum; $Kn\sim1$: molecular | ion channels $\sim0.1$–$1$ |

### 5.7.3 Limiting-case analysis table

The following table identifies when each major model breaks down and what replaces it — the practitioner's guide to model selection.

| Model | Valid regime | Breakdown condition | Replacement |
|-------|-------------|--------------------|-------------|
| Nernst equation | Single permeant ion, equilibrium | Multiple permeant ions | GHK equation |
| GHK equation | Multiple ions, constant field, steady state | Voltage-gated channels, active transport | HH equations, PNP |
| PNP equations | Continuum ion transport | Narrow channels, ion correlations, dehydration | Brownian dynamics, Markov models |
| Cable equation | Passive, uniform, 1D | Active channels, 3D geometry, branching | HH equations, compartmental models |
| Hodgkin–Huxley | Squid axon, space-clamped | Other cell types, dendrites, Ca²⁺ dynamics | Multi-compartment models, Markov channels |
| FitzHugh–Nagumo | Qualitative excitability | Quantitative predictions | Full HH or reduced variants |
| Hookean elasticity | Small strains, linear material | Large deformations, tissue | Hyperelastic, viscoelastic models |
| Hill muscle model | Steady-state, uniform sarcomeres | Dynamic contractions, fatigue | Huxley cross-bridge, multiscale models |
| Poiseuille flow | Laminar, Newtonian, rigid | Turbulent, non-Newtonian, compliant | Navier–Stokes, Fahraeus–Lindqvist |
| Murray's law | Steady flow, optimal design | Pulsatile flow, developmental constraints | WBE fractal models |
| Wilson–Cowan | Mean-field, rate coding | Spike timing, correlations, dendrites | Spiking networks, neural fields |
| LIF model | Threshold-reset dynamics | Adaptation, resonance, dendrites | Izhikevich, conductance-based |
| Shannon information | Stationary, memoryless coding | Temporal/population coding, adaptation | Info rate, transfer entropy |
| Neural avalanches | Critical branching, local connectivity | Structured connectivity, inhibition | SOC variants, tuned criticality |
| STDP | NMDA coincidence detection | Metaplasticity, heterosynaptic, structural | Calcium-based models |
| Fitness landscape | Rare mutations, smooth landscape | Rugged landscapes, epistasis | Quasispecies, adaptive dynamics |
| Error catastrophe | RNA-like replication, high mutation | DNA proofreading, repair | Mutational meltdown models |
| Gompertz law | Human aging, ages 30–85 | Very old age, non-human species | Reliability theory, damage models |
| Cost of transport | Steady locomotion, similar animals | Gait transitions, environment | Dynamic similarity, muscle models |
| Turing patterns | Activator–inhibitor, specific ranges | Multiple morphogens, gene regulation | Multi-species RD, mechanochemical |
| WBE allometry | Fractal networks, optimized | Non-fractal anatomy, temperature | Extended WBE, network theory |
| Helfrich membrane | Fluid bilayer, small curvature | Protein scaffolding, phase boundaries | Atomistic simulations, phase-field |
| Bell bond rupture | Single barrier, linear coupling | Multi-step unbinding, catch bonds | Bell–Evans–Ritchie, force-dependent Kramers |
| WLC force law | Ideal WLC, $z/L<0.9$ | Full extension, sequence flexibility | Extensible WLC, atomistic DNA |
| Jarzynski/Crooks | Classical, time-symmetric, equilibrated | Quantum, feedback, memory | Quantum Jarzynski, info thermodynamics |

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        38 — Biophysics
CURRENT DOCUMENT ID:   PHYS-D38
CURRENT PART:          5 (COMPLETE: §§5.1.1–5.7.3); Part 6 pending
CURRENT CHAPTER:       Part 5 all chapters complete; Part 6 Chapter 6.1 next
COMPLETED SECTIONS:    Part 1 §§1.1–1.3 (Inst-01); Part 2 §§2.1–2.6 (Inst-01/02);
                       Part 3 §§3.1.1–3.3.7 (Inst-03); Part 4 §§4.1.1–4.5.4
                       (Inst-03/04); Part 5 §§5.1.1–5.1.6 (Inst-04); Part 5
                       §§5.2.1–5.2.6, §§5.3.1–5.3.5, §§5.4.1–5.4.6,
                       §§5.5.1–5.5.5, §§5.6.1–5.6.5, §§5.7.1–5.7.3 (Inst-05)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see plan/TOC_AND_ALLOCATION.md)
                       Part 6: Chapters 6.1–6.5 (theoretical frameworks)
                       Part 7: Chapters 7.1–7.x (phenomena/mechanisms, ~59 leaves,
                       two installments Inst-06/07 per plan)
                       Parts 8–15: experiments, applications, advanced topics,
                       comparative analysis, open problems, reference archive,
                       synthesis, bibliography
APPROXIMATE WORD COUNT: ~8,000 words this installment (exact `wc -w` in metadata)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (now B01–B105 including Tier-5 gap-fill);
                       Hodgkin & Huxley 1952; Hodgkin & Huxley 1954; Hill 1910;
                       Adair 1925; Monod–Wyman–Changeux 1965; Koshland–Némethy–
                       Filmer 1966; Turing 1952; Shannon 1948; Marko & Siggia 1995;
                       Rouse 1953; de Gennes 1971; Flory 1971; Huxley & Niedergerke
                       1954; Huxley & Hanson 1954; Fatt & Katz 1952; del Castillo
                       & Katz 1954; Békésy 1955–57; Berg & Purcell 1970; Bell 1978;
                       Jarzynski 1997; Crooks 1999; Einstein 1905–06; Langevin 1908;
                       Smoluchowski 1916; Kramers 1940; Onsager 1931; Kleiber 1932;
                       West–Brown–Enquist 1997; Wilson & Cowan 1972; Beggs &
                       Plenz 2003; Attwell & Laughlin 2001; Bialek; Phillips et al.;
                       Nelson; Boal; Howard; Hille; Jack–Noble–Tsien; Alberts et al.;
                       Vologodskii; Safran; Fung; Schmidt-Nielsen; de Gennes;
                       Creighton; Fersht; Denny & Yount; Berg (Random Walks);
                       Schrodinger; Gerstner & Kistler; Buzsáki; Katz; Spudich;
                       Schliwa; Ramaswamy 2010; Marchetti et al. 2013; Vicsek &
                       Zafeiris 2012; Lambert et al. 2013; CODATA 2022
EQUATIONS DOCUMENTED:  Helfrich Hamiltonian; Nernst equation; GHK voltage equation;
                       Poisson–Nernst–Planck equations; single-channel current
                       I = γ(V − E_rev); van 't Hoff osmotic pressure Π = icRT;
                       cable equation with space/time constants; Hodgkin–Huxley
                       membrane equation with gating variables; FitzHugh–Nagumo
                       reduction; quantal synaptic transmission; Hookean elasticity
                       σ = C:ε; Hill force–velocity equation; Poiseuille flow;
                       Murray's law; Froude and Strouhal numbers; Kleiber's law and
                       WBE fractal model; acoustic wave equation and cochlear
                       traveling wave; Wilson–Cowan rate equations; leaky
                       integrate-and-fire and conductance-based neuron models;
                       Shannon entropy and mutual information; neural avalanche
                       power-law statistics; STDP learning rule; fitness landscape
                       formalism and adaptive dynamics canonical equation;
                       mutation–selection balance and Eigen error catastrophe;
                       Gompertz mortality law; cost of transport scaling;
                       Turing reaction–diffusion morphogenesis
                       (worked examples D38-WE-9 GHK resting potential, D38-WE-10
                       cable constants; unit checks throughout; Figure D38-5.2
                       membrane transport; Figure D38-5.3 HH phase portrait)
IMPORTANT CONCEPTS ESTABLISHED: membrane transport theory (Nernst, GHK, PNP,
                       single-channel statistics, osmotic pressure); cable theory
                       with measurable space/time constants; Hodgkin–Huxley as
                       quantitative ion-channel kinetics; FitzHugh–Nagumo as
                       minimal excitable system; quantal synaptic release;
                       muscle as cross-bridge machine with Hill phenomenology;
                       vascular optimization via Murray's law; locomotion scaling
                       via Froude/Strouhal; metabolic allometry via WBE fractal
                       networks; cochlear traveling wave as mechanical Fourier
                       analyzer; Wilson–Cowan mean-field neural populations;
                       LIF/conductance-based spiking models; Shannon information
                       in neural coding; neural avalanches and criticality;
                       STDP as NMDA-mediated coincidence detection; fitness
                       landscapes and adaptive dynamics; error catastrophe and
                       quasispecies physics; Gompertz aging and reliability
                       theory; locomotion cost scaling; Turing morphogenesis
                       with proper evidence-level caveats
CROSS-REFERENCES CREATED: PHYS-D03 (differential geometry, PDEs), PHYS-D04
                       (dimensional analysis), PHYS-D06 (thermodynamics),
                       PHYS-D07 (statistical mechanics), PHYS-D08 (fluid
                       mechanics), PHYS-D09 (elasticity), PHYS-D10 (acoustics),
                       PHYS-D11 (electromagnetism of dielectrics), PHYS-D19
                       (molecular physics), PHYS-D20 (quantum mechanics),
                       PHYS-D24 (neuromorphic), PHYS-D25 (quantum interpretations),
                       PHYS-D39 (chemical physics, electrochemistry),
                       PHYS-D40 (medical physics), PHYS-D41/D42/D44 (experiment/
                       computation), PHYS-D49 (nonlinear dynamics, Turing),
                       PHYS-D50 (complex systems, criticality)
UNRESOLVED RESEARCH QUESTIONS: PNP adequacy for narrow-channel selectivity;
                       HH generalization to non-squid neurons; dendritic
                       computation beyond cable theory; neural coding (rate vs
                       temporal vs population); criticality vs tuned criticality;
                       STDP completeness for learning; fitness-landscape
                       measurability; error-catastrophe relevance to DNA
                       organisms; Gompertz mechanism; WBE model universality;
                       Turing mechanism universality in development; quantum
                       biology functional relevance
KNOWN ERRORS REQUIRING REVIEW: bibliography gap flags from Installments 02–04
                       are now RESOLVED by Tier-5 additions B79–B105 (Hill 1910,
                       Adair 1925, MWC 1965, Turing 1952, Shannon 1948,
                       Marko–Siggia 1995, Rouse 1953, de Gennes 1971, Flory 1971,
                       Huxley & Niedergerke/Hanson 1954, Fatt & Katz 1952, del
                       Castillo & Katz 1954, Békésy 1955–57, Einstein 1905–06,
                       Langevin 1908, Smoluchowski 1916, Kramers 1940, Onsager
                       1931, Kleiber 1932, WBE 1997, Wilson & Cowan 1972,
                       Beggs & Plenz 2003, Attwell & Laughlin 2001, optogenetics
                       Zemelman 2002/Boyden 2005, active-matter reviews
                       Ramaswamy 2010/Marchetti 2013/Vicsek-Zafeiris 2012,
                       quantum-biology review Lambert 2013, Koshland Némethy
                       Filmer 1966). Residual flags remaining: a few Part-2
                       secondary-source attributions (e.g., specific review
                       citations for optogenetics history, quantum-biology
                       primary experiments) may need tightening at Part-15
                       bibliography expansion.
EXACT NEXT GENERATION TASK: Write PHYS-D38-Inst-06.md — Part 6 Chapters 6.1–6.2
                       (Molecular frameworks §§6.1.1–6.1.6: energy landscape
                       theory, thermodynamic hypothesis, chaperone mechanisms,
                       aggregation frameworks, polymer physics models, nucleic
                       acid structural models; Membrane and electrophysiology
                       frameworks §§6.2.1–6.2.6: fluid-mosaic model, Helfrich
                       elastic theory generalizations, HH framework descendants,
                       cable theory and Rall dendritic models, quantal release
                       framework, electrodiffusion PNP vs GHK); target
                       ~6,500–7,500 words.
```
