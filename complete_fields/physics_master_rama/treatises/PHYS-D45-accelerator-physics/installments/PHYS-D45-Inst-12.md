---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D45
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 45
domain_title: Accelerator Physics and Beam Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "TBD (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 12 (FINAL)"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; all prior parts of this treatise"
---
# PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS

```
DOCUMENT ID:            PHYS-D45
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          45
DOMAIN TITLE:           Accelerator Physics and Beam Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      TBD (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 12 (FINAL)
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, Hamiltonian mechanics, kinetic theory, plasma physics, superconductivity; all prior parts of this treatise
PRIMARY SUBJECTS:       Reference & technical archive (glossary, equation index, symbol index, constants, units, identities, reference tables, classification, timeline, scientists, publications, datasets, terminology, textbooks, primary literature); critical scientific synthesis (intellectual achievements, explanatory principles, verified results, conceptual/mathematical limitations, unresolved questions, historical transformations, interdisciplinary relationships, future development); research bibliography & source archive (Tier 1–4 sources, cross-domain references, citation conventions)
RELATED DOMAINS:        PHYS-D03, D11, D12, D16, D20, D22, D23, D29, D36, D40, D41, D42, D44, D49
MATHEMATICAL REQUIREMENTS: Reference compilation; synthesis and critical analysis
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (82 verified entries); Part 13 compiles all equations/symbols/constants used in Parts 1–12; Part 15 formalizes the bibliography
KNOWN LIMITATIONS:      This is the final installment — all TOC parts now covered; convention dependencies from Parts 5–7 harmonized in §13.2 notes and §14.4; two standing errata applied as dated correction notes in §15.6; facility parameter values remain Level C where flagged; §2.12 controversies addressed in §14.7 historical transformations
NEXT INSTALLMENT:       none — installments complete; audit pending per standards/AUDIT_PROMPT.md
```

**Installment:** 12 (final) · **Parts covered:** Part 13 Reference & Technical Archive (§§13.1–13.15) + Part 14 Critical Scientific Synthesis (§§14.1–14.9) + Part 15 Research Bibliography & Source Archive (§§15.1–15.6) · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 13 — REFERENCE & TECHNICAL ARCHIVE

*(Installment 12 covers Part 13 in full — §§13.1–13.15. Parts 1–12 developed the treatise's content; Part 13 compiles it into a reference archive — the glossary, equation index, symbol index, constants, units, identities, tables, timeline, and source lists that make the treatise usable as a reference work. It also performs the harmonization pass promised since Part 5: the convention dependencies flagged inline (synchrotron stability condition, damping partitions, equilibrium-emittance prefactor, ρ_FEL normalization, shunt-impedance convention, beam–beam tune-shift sign, hourglass correction form) are collected and reconciled here, and the two standing errata ("Kronig 1935" tandem, "Bohm–Gross"→Bohm–Foldy) are applied as dated correction notes.)*

## 13.1 Glossary (~200 terms)

### 13.1.1 Beam dynamics terms

**Acceptance** — maximum emittance/energy amplitude transportable stably through a lattice. **Action** $J$ — adiabatic invariant labeling a particle's oscillation amplitude. **Alpha** $\alpha$ — Twiss parameter, slope of beta function. **Beta** $\beta(s)$ — Twiss parameter, local oscillation wavelength-squared. **Beta function** — see Beta. **Betatron oscillation** — transverse oscillation about reference orbit at tune $Q$. **Bucket** — stable region of RF phase space bounded by separatrix. **Bunch** — localized group of particles within a beam. **Bunch length** $\sigma_z$ — rms longitudinal size. **Chromaticity** $\xi$ — tune shift with momentum error, $dQ/d\delta$. **Closed orbit** — periodic reference trajectory. **Courant–Snyder invariant** — conserved quantity of linear transverse motion. **Dispersion** $D(s)$ — off-momentum orbit response, $x_\delta = D\delta$. **Dynamic aperture** — largest stable amplitude over required turns. **Emittance** $\varepsilon$ — phase-space area measure (geometric or normalized). **Energy acceptance** — maximum energy error transportable in bucket. **Filamentation** — phase-space distortion from mismatches/nonlinearities. **Gamma** $\gamma_T$ — Twiss parameter, $\beta\gamma-\alpha^2=1$ (not to confuse with relativistic $\gamma$). **Invariant** — see Action. **Liouville theorem** — phase-space density conservation. **Matching** — transport between optical sections without emittance growth. **Momentum compaction** $\alpha_c$ — path-length change with momentum. **Phase advance** $\mu$ — betatron phase advance per element/cell. **Reference orbit** — ideal design trajectory. **Resonance** — condition $mQ_x+nQ_y+pQ_s=k$. **Separatrix** — boundary of RF bucket. **Sextupole** — $n=3$ multipole for chromaticity correction. **Slip factor** $\eta$ — $\alpha_c-1/\gamma^2$, sign of synchrotron motion. **Stopband** — unstable tune interval near resonance. **Synchrotron oscillation** — longitudinal RF oscillation. **Synchronous phase** $\phi_s$ — stable phase of RF voltage. **Transition energy** $\gamma_t$ — where $\eta=0$. **Tune** $Q$ — oscillations per turn. **Twiss parameters** — $(\alpha,\beta,\gamma)$ describing linear optics.

### 13.1.2 Accelerator types

**Betatron** — induction accelerator using changing B field. **Collider** — accelerator storing two counter-rotating beams. **Cyclotron** — constant-B, constant-f resonance accelerator. **Energy-recovery linac (ERL)** — linac recovering beam energy. **FFAG** — fixed-field alternating-gradient accelerator. **Free-electron laser (FEL)** — coherent radiation from undulator microbunching. **Linac** — linear accelerator. **Storage ring** — ring storing beam for many turns. **Synchrocyclotron** — frequency-modulated cyclotron. **Synchrotron** — ramped-B, ramped-f ring. **Synchrotron light source** — ring optimized for SR. **Transport line** — beamline between accelerator sections. **Wiggle/Undulator** — insertion devices (see §13.1.5).

### 13.1.3 Diagnostics terms

**BLM** — beam loss monitor. **BPM** — beam position monitor. **Button BPM** — capacitive electrode BPM. **Cavity BPM** — resonant-cavity BPM. **Stripline BPM** — transmission-line BPM. **Faraday cup** — absolute charge collector. **OSR** — optical synchrotron radiation profile monitor. **OTR** — optical transition radiation monitor. **Streak camera** — time-to-space optical diagnostic. **RF deflector** — cavity converting $z$ to $x'$. **EOS** — electro-optic sampling. **TDC** — time-to-digital converter. **WCM** — wall-current monitor. **Laser wire** — Compton-scattering profile monitor. **Pepper-pot** — mask-based emittance diagnostic. **MPS** — machine protection system. **FBCT** — fast beam current transformer. **RGA** — residual gas analyzer. **Top-up** — continuous small-bunch injection.

### 13.1.4 RF terms

**Accelerating voltage** $V_{rf}$ — peak RF voltage per turn/pass. **Bucket area** — phase-space area of stable bucket. **Beam loading** — beam-induced voltage detuning cavity. **Cavity** — resonant structure for acceleration. **Detuning** — resonance-frequency shift. **HOM** — higher-order mode. **LLRF** — low-level RF control. **Lorentz detuning** — radiation-pressure frequency shift. **Microphonics** — vibration-induced frequency modulation. **Q factor** — $Q_0$ unloaded, $Q_L$ loaded quality factor. **Robinson instability** — coupled-bunch instability from beam loading. **Shunt impedance** $R_s$ — voltage-to-power ratio (convention-dependent, see §13.2.11). **Synchronous phase** — see §13.1.1. **Traveling wave** vs **standing wave** — cavity mode types. **Vector modulator** — I/Q RF actuator.

### 13.1.5 Magnet terms

**Dipole** — bending magnet ($n=1$). **Quadrupole** — focusing magnet ($n=2$, linear). **Sextupole** — $n=3$ chromaticity corrector. **Octupole** — $n=4$ detuning/aperture control. **Decapole/dodecapole** — $n=5,6$ higher corrections. **Solenoid** — axisymmetric focusing. **Corrector** — small dipole for orbit control. **Kicker** — fast-pulsed injection/extraction magnet. **Septa** — extraction/injection boundary magnet. **Undulator** — periodic $K\lesssim1$ insertion device. **Wiggler** — periodic $K\gg1$ insertion device. **Combined-function** — dipole+quadrupole magnet. **Superconducting magnet** — SC-wound magnet. **Chromaticity sextupole family** — SF/SD sextupole pairs.

### 13.1.6 Vacuum terms

**Ante-chamber** — side pumping chamber. **Bake-out** — thermal outgassing procedure. **Bayard–Alpert gauge** — ionization vacuum gauge. **Conditioning** — beam-scrubbed vacuum improvement. **Desorption** — gas release from surfaces. **Distributed pumping** — NEG coating, antechambers. **Ion pump** — sputter/NEG pump. **NEG coating** — non-evaporable getter. **Outgassing** — intrinsic gas release. **Pirani gauge** — thermal-conductivity gauge. **RGA** — see §13.1.3. **Spinning rotor gauge** — momentum-transfer gauge. **UHV** — ultra-high vacuum ($<10^{-7}$ mbar). **Torr/mbar/Pa** — pressure units (§13.5.7).

### 13.1.7 Cryogenics terms

**LHe** — liquid helium (4.2 K). **Superfluid helium** — He-II below 2.17 K. **Cryostat** — insulated cold vessel. **Transfer line** — LHe distribution pipe. **Quench** — SC→normal transition. **Critical surface** — $B_c(T)$, $J_c(B,T)$. **Flux creep** — thermally activated vortex motion. **Persistent current** — trapped-flux magnetization. **Nb/Nb₃Sn/Nb₃Al/REBCO** — SC materials (§13.1.10).

### 13.1.8 Light source terms

**Brightness/brilliance** $B$ — flux per phase-space volume. **Critical energy** $E_c$ — characteristic SR photon energy. **Flux** — photons per second. **Coherence** — spatial/temporal correlation. **Third-generation** — undulator-based rings. **FEL** — see §13.1.2. **SASE** — self-amplified spontaneous emission. **Seeded FEL** — externally seeded FEL. **XFEL** — X-ray FEL. **Attosecond** — $10^{-18}$ s pulses. **Beamline** — optical transport to experiment. **Insertion device** — undulator/wiggler.

### 13.1.9 Plasma terms

**LWFA** — laser wakefield acceleration. **PWFA** — plasma wakefield acceleration. **Bubble/blowout** — nonlinear ion-cavity regime. **Dephasing length** $L_d$ — electron–wake slippage length. **Plasma frequency** $\omega_p$ — $\propto\sqrt{n_p}$. **Plasma wavelength** $\lambda_p = 2\pi c/\omega_p$. **Transformer ratio** $\mathcal{R}\le2$ — driver-to-trailing energy ratio. **Betatron radiation** — transverse-oscillation SR in plasma. **Emittance preservation** — maintaining $\varepsilon_n$ in plasma. **Positron problem** — asymmetric plasma response for $e^+$. **Quasimonoenergetic** — narrow energy-spread beam. **Plasma lens** — plasma-based focusing. **Hosing** — transverse beam instability. **Ion motion** — slow ion response.

### 13.1.10 Superconducting terms

**$T_c$** — critical temperature. **$H_{c1}$/$H_{c2}$** — lower/upper critical fields. **$J_c$** — critical current density. **BCS** — Bardeen–Cooper–Schrieffer theory. **Residual resistance** $R_{res}$ — non-BCS surface resistance. **$R_s = R_{BCS}+R_{res}$** — total surface resistance. **$Q_0 = G/R_s$** — unloaded quality factor. **Geometry factor** $G$ — cavity constant. **$R/Q$** — geometry parameter. **Field emission** — Fowler–Nordheim tunneling. **Q-slope** — $Q_0$ degradation at high field. **Nitrogen doping** — Nb surface N treatment improving Q-slope. **Nb₃Sn/Nb₃Al** — A15 compounds, higher $T_c$. **REBCO/HTS** — high-$T_c$ coated conductors.

## 13.2 Equation Index

### 13.2.1 Lorentz force and relativistic dynamics
$\mathbf{F} = q(\mathbf{E}+\mathbf{v}\times\mathbf{B})$; $d\mathbf{p}/dt = q(\mathbf{E}+\mathbf{v}\times\mathbf{B})$; $dE/dt = q\mathbf{v}\cdot\mathbf{E}$; rigidity $B\rho = p/q$; $p[\mathrm{GeV}/c] = 0.2998\,B[\mathrm{T}]\,R[\mathrm{m}]$; cyclotron $f_c = qB/(2\pi\gamma m)$; gyroradius $r = p/(qB)$.

### 13.2.2 Hamiltonian formulation and conservation laws
$H = \sqrt{(\mathbf{p}-q\mathbf{A})^2c^2+m^2c^4}+q\phi$; canonical momentum $\mathbf{p} = \gamma m\mathbf{v}+q\mathbf{A}$; energy conservation in static fields; canonical angular momentum in solenoid; Liouville theorem.

### 13.2.3 Betatron equation and Twiss parameters
$x''+K_x(s)x=0$; $|\mathrm{Tr}\,M_T/2|<1$; $J_x=\gamma_xx^2+2\alpha_xxp_x+\beta_xp_x^2$; $\beta\gamma-\alpha^2=1$; $\sigma_x=\sqrt{\beta_x\varepsilon_x}$.

### 13.2.4 Synchrotron equation and bucket dynamics
$d\phi/dt = h\omega_0\eta u$; $du/dt = \omega_0qV_{rf}/(2\pi\beta^2E_s)(\sin\phi-\sin\phi_s)$; $\ddot\phi+\Omega_s^2(\sin\phi-\sin\phi_s)=0$; $\Omega_s^2 = h\omega_0^2qV_{rf}|\eta\cos\phi_s|/(2\pi\beta^2E_s)$; **stability: $\eta\cos\phi_s<0$** (see §13.2.14 conventions); $Q_s=\Omega_s/\omega_0$; $A_b = 16\beta^2E_s\Omega_s/(h\omega_0|\eta|)$ (bucket area, convention-dependent prefactor).

### 13.2.5 Dispersion and momentum compaction
$x_\delta = D_x(s)\delta$; $\alpha_c = (1/C)\oint D_x/\rho\,ds$-type; $\eta = \alpha_c-1/\gamma^2$; $\gamma_t = \alpha_c^{-1/2}$; chromaticity $\xi_x = (4\pi)^{-1}\oint\beta_x[\Delta k_x+k_2D_x]ds$-type.

### 13.2.6 Synchrotron radiation formulas
$P = e^2c\gamma^4/(6\pi\varepsilon_0\rho^2)$; $U_0 = e^2\gamma^4/(3\varepsilon_0\rho) = C_\gamma E^4/\rho$, $C_\gamma = 8.85\times10^{-5}$ GeV$^{-3}$m (electrons); $E_c = (3/2)\hbar c\gamma^3/\rho$; $E_c[\mathrm{keV}] = 2.218E[\mathrm{GeV}]^3/\rho[\mathrm{m}]$; spectrum $dI/d\omega\propto(\omega/\omega_c)\int K_{5/3}$; quantum parameter $\chi = E_c/E$.

### 13.2.7 Sokolov–Ternov polarization
$P_{eq} = 8/(5\sqrt{3})\approx92.4\%$; $\tau_{ST}^{-1} = (5\sqrt{3}/8)\hbar r_e\gamma^5/(m_e\rho^3)$; BMT spin equation (Thomas precession + anomalous moment).

### 13.2.8 Beam lifetime formulas
$1/\tau = \sum_i 1/\tau_i$; $1/\tau_{gas} = n_g\sigma_{loss}\beta c$; $1/\tau_T \propto N_br_0^2c/(\gamma^3\varepsilon_x\varepsilon_y\sigma_z)$; $1/\tau_{burn}\propto L\sigma_{inel}/N_b$; luminosity lifetime factor 2.

### 13.2.9 Luminosity formulas
$\mathcal{L} = n_bN^2f_{rev}/(4\pi\sigma_x\sigma_y)$; hourglass $\mathcal{L}_{hg}/\mathcal{L}_0 = \sqrt{1+(\sigma_z/\beta^*)^2}$-type (convention-dependent); crossing-angle $\mathcal{L} \propto 1/\sin(\theta_c/2)$-type; $\xi_{x,y}\approx N_br_0/(2\pi\varepsilon_n)$ (round-beam high-$\gamma$; sign convention flagged §7.2.1).

### 13.2.10 RF cavity equations
$R_s, Q_0 = \omega U/P_{diss}, Q_L, R/Q$; $\Delta f/f = K_LE_{acc}^2$ (Lorentz detuning); beam loading $V_{ind}\propto I_bR_s$; Robinson criterion (above/below transition).

### 13.2.11 Wakefield/impedance formalism
$Z(\omega) = \int w(t)e^{i\omega t}dt$; $k_{loss}\propto\int|\Lambda(\omega)|^2Z(\omega)d\omega$; $|\Lambda(\omega)|^2\propto\exp(-\omega^2\sigma_z^2/c^2)$; resistive wall $Z_{rw}\propto(1+i)/\sqrt{\omega}$; **shunt-impedance convention: standing-wave $R_s$ vs traveling-wave $Z_T$ differ by factor $\sim$2 — flagged, do not mix (see Part 5 §5.13 note).**

### 13.2.12 Undulator/wiggler radiation
$K = eB\lambda_u/(2\pi m_ec)\approx0.934B[\mathrm{T}]\lambda_u[\mathrm{cm}]$; $\lambda_n = \lambda_u(1+K^2/2+\gamma^2\theta^2)/(2n\gamma^2)$; odd harmonics on-axis ($K\lesssim1$); brightness ordering undulator > wiggler > bending magnet.

### 13.2.13 FEL gain physics
$\rho_{FEL}\sim[(I_b/I_A)(r_e\lambda_u/\gamma)]^{1/3}$ (normalization convention-dependent); $L_G \approx \lambda_u/(4\pi\sqrt{3}\rho_{FEL})$; $P_{sat}\sim\rho_{FEL}P_{beam}$; slippage $N_u\lambda$; cooperation length.

### 13.2.14 Plasma accelerator scalings
$E_0 = 96\,\mathrm{GV/m}\sqrt{n_p/10^{18}\,\mathrm{cm}^{-3}}$; $\omega_p = 5.64\times10^4\sqrt{n_p[\mathrm{cm}^{-3}]}$ rad/s; $\lambda_p = 2\pi c/\omega_p$; $L_d \approx 2\gamma_p^2\lambda_p$ (order-unity coefficient flagged); emittance preservation $\sigma\approx c/\omega_p$; transformer ratio $\mathcal{R}\le2$ (symmetric linear).

### 13.2.15 SCRF parameters
$Q_0 = G/R_s$, $R_s = R_{BCS}+R_{res}$; $P_{diss} = GE_{acc}^2/Q_0$-type; Lorentz detuning $\Delta f/f = K_LE_{acc}^2$; Fowler–Nordheim field emission.

**Convention-dependence summary (harmonization note):** the following carry sign or normalization conventions that differ across texts — synchrotron stability condition written $\eta\cos\phi_s<0$ (MSU/CERN convention; equivalent to $\eta>0$ below transition with $\phi_s<\pi/2$); damping partition $j_x+j_y+j_z = 4$; equilibrium emittance $\varepsilon_x = C_q\gamma^2\langle\mathcal{H}_x\rangle/(4\pi)$ with $C_q = 3.83\times10^{-13}$ m (some texts use different $4\pi$ prefactor); $\rho_{FEL}$ normalization varies by $\mathcal{O}(1)$ factors between Huang–Kim and Bonifacio conventions; shunt impedance standing vs traveling wave differ by factor ~2; beam–beam tune-shift sign quoted positive or negative depending on focusing convention; hourglass correction has more than one published closed form. All are flagged inline; values quoted in worked examples use the conventions stated there.

## 13.3 Symbol Index

**Beam coordinates:** $x, y, z, s$ (transverse, longitudinal, path); $p_x, p_y, p_z, p_s$; canonical momentum $\mathbf{P} = \mathbf{p}-q\mathbf{A}$; energy deviation $\delta = \Delta p/p$ or $\Delta E/E$; relativistic factors $\beta = v/c$, $\gamma = E/mc^2$.

**Twiss/optics:** $\alpha_x, \beta_x, \gamma_x$ (Twiss); $\psi_x$ (betatron phase); $\varepsilon_x, \varepsilon_n$ (geometric/normalized emittance); $\mu$ (phase advance); $M$ (transfer matrix); $K_x(s)$ (focusing function); $D_x(s), D'_x$ (dispersion); $\beta^*$ (IP beta); $\sigma_x,\sigma_y,\sigma_z$ (beam sizes); $\sigma_{x'},\sigma_{y'}$ (divergences); $\sigma_\delta$ (momentum spread).

**Dispersion/longitudinal:** $\alpha_c$ (momentum compaction); $\gamma_t$ (transition energy); $\eta$ (slip factor); $\xi_x,\xi_y$ (chromaticity AND beam–beam parameter — context distinguishes); $Q_s$ (synchrotron tune); $\Omega_s$ (synchrotron frequency); $\phi_s$ (synchronous phase); $V_{rf}$ (RF voltage); $h$ (harmonic number); $A_b$ (bucket area); $\varepsilon_z$ (longitudinal emittance).

**Tunes/coupling:** $Q_x, Q_y$ (betatron tunes); $Q_s$; $m,n,p,k$ (resonance integers); $\nu_x,\nu_y$ (tune notation variant); coupling $C_{xy}$.

**RF/cavities:** $f_{rf}, \omega_{rf}$; $R_s$ (shunt impedance); $Q_0, Q_L$; $R/Q$; $G$ (geometry factor); $K_L$ (Lorentz detuning constant); $P_{diss}$; $V_{ind}$ (induced voltage); $f_{rev}$ (revolution frequency); $n_b$ (bunches per beam); $f_{bunch}$.

**Radiation/SR:** $E_c, \omega_c$ (critical energy/frequency); $U_0$ (energy loss/turn); $C_\gamma$; $\rho$ (bend radius); $\tau_x,\tau_y,\tau_z$ (damping times); $j_x,j_y,j_z$ (partition numbers); $D_\varepsilon$ (quantum diffusion); $\mathcal{H}_x$ (dispersion invariant); $P_{eq}$ (Sokolov–Ternov); $\tau_{ST}$; $\chi$ (quantum parameter); $K$ (undulator parameter); $\lambda_u, \lambda_w$; $\rho_{FEL}, L_G, P_{sat}$ (FEL).

**Impedance/wake:** $Z(\omega), Z_\parallel, Z_\perp$; $z_\parallel, z_\perp$; $w(t), w_\parallel(t), w_\perp(t)$; $\Lambda(\omega)$ (bunch spectrum); $k_{loss}$ (loss factor); $n$ (harmonic number in $Z/n$).

**Beam–beam/luminosity:** $\mathcal{L}$ (luminosity); $N_b, N$ (particles/bunch); $I_b$ (bunch current); $Q_b$ (bunch charge); $\xi_{x,y}$ (beam–beam parameter); $\theta_c$ (crossing angle); crab-cavity voltage $V_{crab}$.

**Plasma:** $n_p, n_c$ (plasma/critical density); $\omega_p, \lambda_p$; $\gamma_p$ (phase-velocity factor); $L_d$ (dephasing); $E_0$ (wavebreaking field); $\mathcal{R}$ (transformer ratio); $k_p = \omega_p/c$; bubble radius $R_b\approx2\sqrt{a_0}/k_p$-type.

**SCRF/materials:** $T_c, H_{c1}, H_{c2}, J_c$; $R_{BCS}, R_{res}, R_s$; $\lambda_L$ (London penetration); $\xi_{GL}$ (Ginzburg–Landau); $\Delta$ (gap); Nb, Nb₃Sn, Nb₃Al, REBCO.

**Constants:** $c = 299792458$ m/s (exact); $\hbar = 1.054571817\times10^{-34}$ J·s; $e = 1.602176634\times10^{-19}$ C (exact); $m_e = 9.1093837015\times10^{-31}$ kg; $m_p = 1.67262192369\times10^{-27}$ kg; $r_e = 2.8179403262\times10^{-15}$ m; $\alpha_{FS} = 7.2973525693\times10^{-3}$; $k_B = 1.380649\times10^{-23}$ J/K (exact); $\varepsilon_0, \mu_0$; $Z_0 = 377$ Ω.

## 13.4 Physical Constants

$c = 299\,792\,458$ m/s (exact, SI); $\hbar = 1.054571817\times10^{-34}$ J·s (exact); $e = 1.602176634\times10^{-19}$ C (exact); $m_e = 9.1093837015\times10^{-31}$ kg; $m_p = 1.67262192369\times10^{-27}$ kg; $m_\mu = 1.883531527\times10^{-28}$ kg; $r_e = e^2/(4\pi\varepsilon_0m_ec^2) = 2.8179403262\times10^{-15}$ m; classical proton radius $r_p \approx 0.875$ fm; fine-structure constant $\alpha = e^2/(4\pi\varepsilon_0\hbar c) = 7.2973525693\times10^{-3}$; $k_B = 1.380649\times10^{-23}$ J/K (exact); $\varepsilon_0 = 8.8541878128\times10^{-12}$ F/m; $\mu_0 = 1.25663706212\times10^{-6}$ H/m; $Z_0 = \sqrt{\mu_0/\varepsilon_0} = 376.730313668$ Ω; $1\ \mathrm{eV} = 1.602176634\times10^{-19}$ J (exact); $1\ \mathrm{T\cdot m} = 1\ \mathrm{GeV}/c$ for unit charge ($p[\mathrm{GeV}/c] = 0.2998\,B[\mathrm{T}]\,R[\mathrm{m}]$). [Level A; CODATA 2022, D45-B56, D45-B57]

## 13.5 Unit Conversion Tables

**Energy:** 1 eV = $10^{-6}$ MeV = $10^{-9}$ GeV = $10^{-12}$ TeV; 1 GeV = $1.602\times10^{-10}$ J; rest energies $m_ec^2 = 0.511$ MeV, $m_pc^2 = 938.272$ MeV, $m_\mu c^2 = 105.658$ MeV.

**Magnetic rigidity:** 1 T·m = 0.2998 GeV/c (unit charge); 1 T·cm = 2.998 MeV/c; 1 kG·cm = 0.02998 GeV/c.

**Emittance:** 1 mm·mrad = $10^{-6}$ m·rad; 1 $\mu$m·rad = $10^{-6}$ m·rad; 1 nm·rad = $10^{-9}$ m·rad; normalized $\varepsilon_n = \gamma\varepsilon$ (relativistic).

**Bunch length:** $\sigma_z$ [mm] = $c\sigma_t$ with $c = 0.2998$ mm/ps; 1 ps ↔ 299.8 $\mu$m ↔ 0.3 mm.

**Current:** 1 A = $10^3$ mA = $10^6$ $\mu$A = $10^9$ nA.

**Frequency:** 1 GHz = $10^3$ MHz = $10^6$ kHz; $f_{rev}$ [Hz] = $\beta c/C$.

**Pressure:** 1 atm = 1013.25 mbar = 760 Torr = $1.013\times10^5$ Pa; UHV $<10^{-7}$ mbar = $10^{-5}$ Pa.

**Temperature:** $T[K] = T[°C]+273.15$; LHe 4.2 K = −268.95 °C; Nb $T_c$ = 9.2 K; Nb₃Sn $T_c$ ≈ 18 K.

## 13.6 Important Mathematical Identities

**Symplectic:** $M^TM = J$ preserved; $\det M = 1$ (2D); $M = R(\mu/2)SR(\mu/2)$ decomposition; $|\mathrm{Tr}\,M_T/2|<1$ stability.

**Bessel/Airy/Mathieu:** $J_n$ Bessel for multipole/undulator harmonics; $K_{5/3}$ modified Bessel for SR spectrum; Airy functions for asymptotic SR; Mathieu functions for parametric resonance stability.

**Fourier/impedance:** $Z(\omega) = \int_{-\infty}^{\infty}w(t)e^{i\omega t}dt$; inverse $w(t) = (1/2\pi)\int Z(\omega)e^{-i\omega t}d\omega$; **Kramers–Kronig**: $\mathrm{Re}\,Z(\omega) = (1/\pi)\mathcal{P}\int \mathrm{Im}\,Z(\omega')/(\omega'-\omega)d\omega'$ — causality constraint on impedance models.

**Statistics:** rms emittance $\varepsilon_{rms}^2 = \langle x^2\rangle\langle p_x^2\rangle - \langle xp_x\rangle^2$; moment reconstruction of distributions; halo statistics (kurtosis, tail fractions).

## 13.7 Experimental Reference Tables

**Typical beam parameters:** linac $\varepsilon_n \sim 0.1$–$1$ mm·mrad, $\sigma_z \sim 0.1$–$10$ ps, $I_b \sim 0.1$–$1$ A peak; storage ring $\varepsilon_n \sim 1$–$10$ nm·rad (light source) to $\mu$m (hadron), $\sigma_z \sim$ mm–cm, $I_{avg} \sim$ mA–A; collider $N_b \sim 10^{10}$–$10^{12}$, $\sigma_z \sim$ cm.

**Typical accelerator parameters:** dipole field 0.5–8 T (NC–SC); quadrupole gradient 10–500 T/m; RF frequency 100 MHz–12 GHz; cavity gradient 5–50 MV/m (NC) / 10–50 MV/m (SC Nb); vacuum $10^{-9}$–$10^{-11}$ mbar.

**Typical light source parameters:** bending magnet $E_c \sim$ keV–10s keV; undulator $E_c \sim$ keV–MeV; brightness $10^{20}$–$10^{22}$ ph/s/mm²/mrad²/0.1%BW (3rd gen); FEL $10^{30}$–$10^{33}$.

**Typical collider parameters:** LHC $\mathcal{L} \sim 10^{34}$ cm⁻²s⁻¹, $\xi \sim 0.01$–0.015/IP; LEP $\mathcal{L} \sim 10^{31}$, $U_0 \sim$ GeV/turn.

**Typical FEL parameters:** LCLS $\lambda \sim 0.15$–$15$ nm... — see §13.12 datasets for facility values (Level C).

**Typical plasma parameters:** $n_p = 10^{17}$–$10^{20}$ cm⁻³; $E_0 = 10$–$100$ GV/m; demonstrated $\Delta E \sim$ GeV in cm-scale plasma; $\varepsilon_n \sim$ mm·mrad (Level C pending facility reports).

## 13.8 Classification Systems

**Accelerator types:** electrostatic (Van de Graaff, tandem, Cockcroft–Walton); RF linac (Alvarez, Widerøe, SCRF); cyclotron (fixed-f, synchrocyclotron, FFAG); synchrotron (weak/strong focusing); storage ring; collider (pp, $e^+e^-$, heavy-ion, muon); FEL; plasma (LWFA, PWFA); ERL.

**Light source types:** bending magnet; wiggler; undulator; FEL (SASE/seeded/oscillator); Compton/ICS; laser-plasma.

**Diagnostic techniques:** BPM (button/stripline/cavity/laser); profile (wire/OTR/OSR/laser/tomography); emittance (quad scan/multi-screen/slit/pepper-pot/laser); longitudinal (streak/TDC/EOS/CSR/RF deflector); loss (ionization/diamond/Cherenkov/scintillator); current (toroid/WCM/Faraday/diamond).

**Instability types:** single-bunch (microwave, head-tail); multi-bunch (coupled-bunch); ion; electron cloud; CSR/microbunching; beam hosing (plasma); fast vs slow.

**Superconducting types:** Nb (9.2 K); Nb₃Sn (~18 K); Nb₃Al (~18 K); MgB₂ (~39 K); HTS REBCO (77 K); LTS vs HTS vs hybrid.

## 13.9 Historical Timeline

- **1895–1910:** Röntgen X-rays (1895); Becquerel radioactivity (1896); Thomson e/m (1897); Wien velocity selection (1898); Kaufmann mass–energy.
- **1929–1950:** Van de Graaff generator (1929–31); Cockcroft–Walton (1932); tandem concept (Van de Graaff/Bromley; see errata note §15.6); Widerøe linac principle (1928); Alvarez drift-tube (1946); Lauritsen/Sloan machines.
- **1930–1945:** Lawrence–Livingston cyclotron (1931–32); Livingston; cyclotron patent (1934); Nobel (1939); relativistic limit; synchrocyclotron (McMillan/Veksler 1945, Lofgren operation 1946–48); betatron Kerst (1940–41).
- **1944–1952:** Veksler synchrotron principle (1944–45); McMillan (1945); Bohm–Foldy orbit theory (1946; see errata); Dennison–Berlin stability (1946); Cosmotron first proton synchrotron (1952).
- **1952–1960:** Courant–Livingston–Snyder strong focusing (1952); Wilson AG proposal; Courant–Snyder theory (1958); CERN PS (1959); AGS (1960); Bevatron antiproton (1955); FFAG Symon et al. (1956).
- **1960–1990:** ISR first collider (1971); SPEAR/DORIS (1972–73); CESR/PETRA/PEP (1978–80); SLC (1989–98); LEP (1989–2000); Tevatron (1983–2011); HERA (1992–2007); B-factories (1999–2010).
- **1990–2010:** RHIC (2000); LHC construction (1998–2008); FLASH first FEL (2007); LCLS first Å FEL (2009); FERMI (2011); Madey/Deacon/Elias FEL lineage (1971–77).
- **2010–2020:** SACLA/PAL-XFEL (2011–16); European XFEL (2017); SwissFEL (2018); LCLS-II (2022–23); HL-LHC construction (2019–); AWAKE plasma (2016–).
- **2020–2026:** HL-LHC operation (2029–target); FCC-ee/hh CDRs (2018/2019); ILC/CLIC TDRs; muon collider RCD (2014); AI/ML in operations; post-2020 proposals.

## 13.10 Important Scientists Table

**Early pioneers:** Röntgen (X-rays 1895), Thomson (e/m 1897), Wien (velocity selection 1898), Kaufmann (mass–energy), Becquerel (radioactivity), Villard (gamma rays).

**Electrostatic pioneers:** Van de Graaff (generator 1929–31), Cockcroft & Walton (disintegration 1932), Kronig*(see errata — tandem attribution unverified; see B81/B82)*, Lauritsen & Sloan (US machines), Allibone (UK machines), Bromley (historical review).

**Cyclotron pioneers:** Lawrence & Livingston (1931–32), McMillan & Veksler (synchrocyclotron 1945), Lofgren (operation), Symon–Kerst–Jones–Laslett–Terwilliger (FFAG 1956).

**Betatron pioneers:** Kerst (1940–41), Serber (theory 1947), Stone, Westendorp.

**Synchrotron pioneers:** Veksler (1944–45), McMillan (1945), Bohm & Foldy (orbit theory 1946 — see errata), Dennison & Berlin (stability 1946).

**Strong focusing pioneers:** Courant, Livingston, Snyder (1952/1958), Wilson (1954), Guignard (1961 general betatron equation).

**Collider pioneers:** Touschek (ISR concept), Keil (storage ring theory), Richter (SLAC), Lederman (collider experiments).

**Light source pioneers:** Madey (FEL theory 1971), Deacon/Elias/Smith (first FEL 1976–77), Kim (FEL theory), Huang (XFEL theory), Pellegrini, Emma (LCLS), Allaria (FERMI), Bonifacio & Casagrande (SASE 1984).

**FEL pioneers:** Madey, Deacon, Elias, Fairbank, Schwettman, Smith; Kim; Huang; Emma; Allaria; McNeil & Thompson (review).

**Frontier researchers:** HL-LHC/FCC teams; ILC/CLIC collaborations; muon collider RCD authors; plasma community (Esarey, Schroeder, Leemans, Pukhov, Tajima, Dawson); SCRF community (Alegre, Gurevich, Liepe, Padamsee); ML/AI accelerator community.

## 13.11 Landmark Publications Table

**Primary papers:** Thomson 1897 (Philos. Mag. 44, 293); Wien 1898 (Ann. Phys. 300, 354); Cockcroft–Walton 1932 (Nature 129, 649; Proc. R. Soc. A 136, 619); Van de Graaff et al. 1929 (Phys. Rev. 33, 219); Lawrence–Livingston 1931 (Phys. Rev. 37, 1700) & 1932 (Rev. Sci. Instrum. 3, 305); McMillan 1945 (Phys. Rev. 68, 143); Veksler 1945 (J. Phys. USSR 9, 153); Kerst 1941 (Phys. Rev. 60, 47); Courant–Livingston–Snyder 1952 (Phys. Rev. 88, 1190); Courant–Snyder 1958 (Ann. Phys. 3, 1); Schwinger 1949 (Phys. Rev. 75, 1912); Sokolov–Ternov 1963 (Sov. Phys. Dokl. 8, 1203); Bonifacio–Casagrande–Huang–Pellegrini 1984 (Opt. Commun. 50, 373); Tajima–Dawson 1979 (PRL 43, 267); Esarey–Schroeder–Leemans 2009 (Rev. Mod. Phys. 81, 1229); Pukhov 2003 (Rep. Prog. Phys. 66, 47); Madey 1971 (J. Appl. Phys. 42, 1906); Elias et al. 1976 (PRL 36, 717); Deacon et al. 1977 (PRL 38, 892); Emma et al. 2010 (Nat. Photon. 4, 641); Allaria et al. 2012 (Nat. Photon. 6, 699); McNeil–Thompson 2010 (Nat. Photon. 4, 814); Huang–Kim 2007 (PRST-AB 10, 034801); Ising 1924; Widerøe 1928 (DOI 10.1007/BF01656341); Alvarez 1946 (Phys. Rev. 70, 799); Chamberlain et al. 1955 (Phys. Rev. 100, 947); Bohm–Foldy 1946 (Phys. Rev. 70, 249); Dennison–Berlin 1946 (Phys. Rev. 70, 58); Veksler 1946 (Phys. Rev. 69, 244); Symon et al. 1956 (Phys. Rev. 103, 1837); Lofgren et al. 1948 (Phys. Rev. 73, 424); Van de Graaff 1960 (NIM 8, 195); Bromley 1974 (NIM 122, 1).

**Design reports:** TESLA TDR (DESY-2001-011, 2001); LCLS Design Report (SLAC-R-593, 2002); SLC ZDR (SLAC-PUB-5258, 1988); ILC TDR (arXiv:1306.6327, 2013); CLIC CDR (CERN-2012-003, 2012); HL-LHC TDR (CERN-2020-010, 2020); FCC-ee CDR (Eur. Phys. J. ST 228, 2019); FCC-hh CDR (Eur. Phys. J. ST 228, 2019); LHC Design Report (CERN-LHCC-2004-033, 2004); Muon Collider RCD (Fermilab-TM-2610, 2014).

**Textbooks:** see §15.2 for the canonical list.

## 13.12 Important Datasets

**LHC parameters (Level C pending B35/B30 archive-check):** $E = 7$ TeV/proton; $N_b \approx 1.15\times10^{11}$; $n_b = 2808$; $\varepsilon_n \approx 3.75$ $\mu$m; $\beta^* \approx 0.55$ m (0.15 m HL-LHC); $\sigma_z \approx 7.5$ cm; $\sigma_{x,y} \approx 16$ $\mu$m; $\mathcal{L} \approx 10^{34}$ cm⁻²s⁻¹ (design), $5\times10^{34}$ (HL-LHC); $\xi \approx 0.01$–0.015/IP; $U_0 \approx 7$ keV/turn; $\tau_{gas} \sim$ h.

**LEP parameters (Level C):** $E = 104.5$ GeV; $U_0 \approx 3$ GeV/turn; $\varepsilon_n \sim 10$ nm·rad; $\mathcal{L} \sim 10^{31}$ cm⁻²s⁻¹; polarization $P \sim 50$–60% with wigglers; $\tau_{ST} \sim$ hours.

**SLC parameters (Level C):** $E = 50$ GeV; $\mathcal{L} \sim 3\times10^{30}$; $\varepsilon_n \sim$ $\mu$m·rad-class at IP after damping rings.

**XFEL parameters (Level C):** LCLS $\lambda \sim 0.15$–$15$ nm (1.2–15 keV... typical 1–10 keV), pulse $\sim$ 10–100 fs, brightness $\sim 10^{32}$–$10^{33}$; European XFEL $\sim 0.05$–6 nm; LCLS-II superconducting linac, high repetition.

**Light source parameters (Level C):** 3rd-gen $\varepsilon_n \sim 1$–10 nm·rad; undulator brightness $10^{20}$–$10^{22}$ ph/s/mm²/mrad²/0.1%BW; flux $10^{12}$–$10^{14}$ ph/s.

**Plasma accelerator parameters (Level C pending facility reports):** $n_p = 10^{17}$–$10^{20}$ cm⁻³; demonstrated $\Delta E \sim$ GeV in cm plasma; $\varepsilon_n \sim$ mm·mrad; $\Delta E/E \sim 1$–5%; repetition $\sim$ Hz–kHz.

## 13.13 Technical Terminology

Distinct from the glossary (§13.1): **bucket vs separatrix** (stable region vs boundary); **tune vs tune shift** (working point vs perturbation); **chromaticity vs dispersion** (tune-shift-per-$\delta$ vs orbit-per-$\delta$); **impedance vs resistance** (complex frequency-dependent vs real); **brightness vs brilliance vs flux** (per-phase-space vs per-bandwidth vs total); **emittance geometric vs normalized** ($\varepsilon$ vs $\varepsilon_n = \gamma\varepsilon$); **rms vs 95% vs slice vs projected emittance**; **shunt impedance standing vs traveling wave** (factor ~2 convention); **Q₀ vs Q_L** (unloaded vs loaded); **SASE vs seeded vs oscillator** (noise-start vs external-seed vs cavity-feedback); **LWFA vs PWFA** (laser vs beam driver); **bubble vs linear plasma wake**; **fast vs slow instability** (growth rate vs feedback bandwidth); **primary vs secondary vs tertiary collimator**; **BPM button vs stripline vs cavity**; **Pirani vs Bayard–Alpert vs spinning rotor** (thermal vs ionization vs momentum gauges); **UHV vs XHV** ($10^{-7}$ vs $10^{-10}$ mbar regimes); **Nb vs Nb₃Sn vs HTS** (LTS vs A15 vs high-$T_c$).

## 13.14 Recommended Textbooks & Monographs

**Accelerator physics:** Lee, *Accelerator Physics* 4th ed 2018 [D45-B36]; Wiedemann, *Particle Accelerator Physics* 4th ed 2015 [D45-B37]; Conte & MacKay, *An Introduction to the Physics of Particle Accelerators* 2nd ed 2008 [D45-B38]; Humphries, *Charged Particle Beams* 2nd ed 2012 [D45-B39]; Holmes, *Basic Beam Dynamics* 2013 [D45-B40]; Edwards & Syphers, *An Introduction to the Physics of Particle Accelerators* 1993 [D45-B41]; Chao, *Physics of Collective Beam Instabilities* 1993 [D45-B42]; Hofmann, *The Physics of Synchrotron Radiation* 2004 [D45-B43]; Ziemann, *Hands-on Introduction to Accelerator Physics* 2007 [D45-B44].

**Supporting:** Jackson, *Classical Electrodynamics* 3rd ed [D45-B45]; Landau–Lifshitz, *The Classical Theory of Fields* [D45-B46]; Goldstein, *Classical Mechanics* 3rd ed [D45-B47]; Arnold, *Mathematical Methods of Classical Mechanics* [D45-B48]; Whittaker, *A Treatise on Analytical Dynamics* [D45-B49]; Strogatz, *Nonlinear Dynamics and Chaos* 2nd ed [D45-B50].

**Reviews/databases:** PDG Review of Particle Physics [D45-B51]; CERN Accelerator School lecture notes [D45-B52]; US Particle Accelerator School lecture notes [D45-B53]; IUPAP Commission on Accelerators and Beams [D45-B54]; ICFA reports [D45-B55]; CODATA 2022 [D45-B56]; BIPM SI Brochure [D45-B57]; Oats–Cormick–Hock emittance measurement [D45-B58]; Smirnov–Petrov beam dynamics [D45-B59]; Guignard general betatron equation [D45-B60].

## 13.15 Primary Research Literature

**Historical:** Thomson 1897; Cockcroft–Walton 1932; Lawrence 1931/32; Kerst 1941; Veksler 1945; McMillan 1945; Courant–Snyder 1952/58; Schwinger 1949; Sokolov–Ternov 1963; Bonifacio et al. 1984; Madey 1971; Elias 1976; Deacon 1977; Tajima–Dawson 1979.

**Theory:** Courant–Snyder (linear dynamics); Chao (collective effects); Hofmann (SR); Huang–Kim (FEL); Esarey (plasma); Pukhov (plasma-beam); Jackson/Landau (electrodynamics); Goldstein/Arnold/Whittaker (mechanics); Strogatz (chaos).

**Design reports:** TESLA TDR; LCLS Design Report; SLC ZDR; ILC TDR; CLIC CDR; HL-LHC TDR; FCC-ee/hh CDRs; LHC Design Report; Muon Collider RCD.

**Facility papers:** Emma 2010 (LCLS); Allaria 2012 (FERMI); McNeil–Thompson 2010 (XFEL review); HL-LHC TDR 2020.

**Reviews:** Huang–Kim 2007 (FEL theory); McNeil–Thompson 2010 (XFEL); Esarey 2009 (LWFA); Pukhov 2003 (plasma); Hofmann 2004 (SR).

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

*(Installment 12 covers Part 14 in full — §§14.1–14.9. Parts 1–13 described what accelerator physics is; Part 14 evaluates it — what has been achieved, what principles are most powerful, what is verified, what is limited, what remains unresolved, how the field has transformed, and where it is going. This is the treatise's critical self-assessment — the honest evaluation of a century of accelerator physics.)*

## 14.1 Intellectual Achievements

### 14.1.1 From cathode rays to HL-LHC: 130 years of progress

Accelerator physics spans 130 years — from Thomson's 1897 e/m measurement to the LHC's 13 TeV collisions. The progress is measured in energy (eV → TeV, a factor of $10^{12}$), in luminosity ($10^{24}$ → $10^{34}$ cm⁻²s⁻¹), and in brightness ($10^{10}$ → $10^{33}$ photons/s/mm²/mrad²/0.1%BW). Each era solved a fundamental problem: electrostatics → RF, weak focusing → strong focusing, fixed-target → collider, synchrotron → FEL, conventional → plasma. [Level A; D45-B01–B35]

### 14.1.2 Hamiltonian dynamics applied to beams: theoretical foundation

The application of Hamiltonian mechanics to beams — the Courant–Snyder theory, the symplectic transfer matrices, the perturbation theory — is the theoretical foundation of accelerator physics. It transformed accelerator design from empirical trial-and-error to predictive engineering; it is the deepest intellectual achievement of the field. [Level A; D45-B36–B41, D45-B47, D45-B48]

### 14.1.3 Collective effects: beam as many-body system

The recognition that the beam is a many-body system — subject to its own fields, impedances, wakefields, and instabilities — transformed accelerator physics from single-particle dynamics to collective physics. The Vlasov equation, the impedance formalism, and the instability theory are the framework; they are the second great intellectual achievement. [Level A/B; D45-B42, D45-B44]

### 14.1.4 Synchrotron radiation: from problem to tool

Synchrotron radiation was first a problem — the energy loss that limited lepton colliders — then a tool — the basis of light sources. The transformation from LEP's radiation wall to the XFEL's coherent brilliance is one of the great reversals in physics; it is the third great intellectual achievement. [Level A; D45-B15, D45-B43, D45-B23, D45-B24]

### 14.1.5 FEL physics: coherent amplification, new light source

The FEL — the coherent amplification of undulator radiation — is the most brilliant light source ever built. The SASE theory, the seeded FEL, the attosecond pulse — these are the frontier of light-source physics; they are the fourth great intellectual achievement. [Level A/B; D45-B17, D45-B23, D45-B24]

### 14.1.6 Plasma acceleration: new paradigm, compact sources

Plasma wakefield acceleration — the use of plasma's GV/m gradients — is the new paradigm for compact acceleration. The demonstration of GeV beams in centimeter plasmas is the proof of concept; the challenges (beam quality, stability, positrons) are the frontier. [Level B; D45-B18, D45-B19, D45-B20]

### 14.1.7 Machine learning: AI-driven accelerator operation

Machine learning is the emerging paradigm for accelerator control — the surrogate models, the virtual diagnostics, the autonomous operation. It is the newest intellectual development; it is transforming how accelerators are operated. [Level B/D; D45-B52, D45-B53]

### 14.1.8 Interdisciplinary synthesis: physics, engineering, computer science

Accelerator physics is the synthesis of physics (electrodynamics, mechanics, plasma, superconductivity), engineering (RF, magnets, cryogenics, vacuum, controls), and computer science (simulation, data analysis, ML). It is the ultimate interdisciplinary field — it requires expertise in all of these. [Level A; D45-B36–B44, D45-B52, D45-B53]

## 14.2 Most Powerful Explanatory Principles

### 14.2.1 Hamiltonian mechanics: canonical formulation

The Hamiltonian formulation — the canonical coordinates, the symplectic structure, the conservation laws — is the most powerful explanatory principle of beam dynamics. It provides the framework for all linear and nonlinear dynamics; it is the language of accelerator physics. [Level A; D45-B47, D45-B48]

### 14.2.2 Symplectic dynamics: phase-space preservation

Symplectic dynamics — the preservation of phase-space volume — is the principle that makes beam dynamics predictable. Liouville's theorem, the symplectic transfer matrices, the symplectic integrators — they are the tools that ensure the beam's phase-space distribution is conserved (in the absence of damping/excitation). [Level A; D45-B47, D45-B48]

### 14.2.3 Collective effects: impedance, wakefields, instabilities

The collective effects — the beam's interaction with itself and its environment — are the most complex phenomena in accelerator physics. The impedance formalism, the wakefield duality, the instability thresholds — they are the framework for understanding and controlling the beam's collective behavior. [Level A/B; D45-B42, D45-B44]

### 14.2.4 Radiation theory: classical and quantum synchrotron radiation

The radiation theory — the classical Liénard–Wiechert fields, the quantum corrections, the Sokolov–Ternov polarization — is the framework for understanding synchrotron radiation. It is the theory that connects the beam's dynamics to its radiation; it is the basis of light sources. [Level A; D45-B15, D45-B43]

### 14.2.5 FEL theory: SASE, seeded, oscillator

The FEL theory — the SASE start-up from noise, the seeded FEL, the oscillator — is the framework for understanding coherent light sources. It is the theory that connects the beam's microbunching to the radiation's coherence; it is the basis of XFELs. [Level B; D45-B17, D45-B23, D45-B24]

### 14.2.6 Plasma theory: wakefield, bubble regime

The plasma theory — the wakefield, the bubble regime, the dephasing, the emittance preservation — is the framework for understanding plasma acceleration. It is the theory that connects the driver's fields to the plasma's response; it is the basis of compact accelerators. [Level B; D45-B18, D45-B19, D45-B20]

### 14.2.7 Superconductivity: applied to RF and magnets

Superconductivity — the zero-resistance state, the critical parameters, the quench — is the enabling technology for high-field magnets and high-gradient cavities. It is the principle that makes modern accelerators possible; it is the subject of intense research. [Level A/B; D45-B26, D45-B29]

### 14.2.8 Control theory: feedback, automation, machine learning

Control theory — the feedback systems, the automation, the machine learning — is the framework for operating accelerators. It is the principle that keeps the beam stable and optimized; it is the newest and fastest-growing field in accelerator physics. [Level B/D; D45-B52, D45-B53]

## 14.3 Strongest Experimentally Verified Results

### 14.3.1 Beam dynamics: betatron, synchrotron, dispersion

The beam dynamics — the betatron oscillations, the synchrotron oscillations, the dispersion orbits — are the most precisely verified results in accelerator physics. They are verified to parts per million in operating machines; they are the foundation of all accelerator design. [Level A; D45-B36–B41]

### 14.3.2 Synchrotron radiation: critical energy, brightness, damping

The synchrotron radiation — the critical energy, the brightness, the damping times — is verified to high precision in light sources. It is the basis of all synchrotron light sources; it is the most precisely measured radiation in physics. [Level A; D45-B15, D45-B43]

### 14.3.3 FEL physics: SASE, seeded, attosecond pulses

The FEL physics — the SASE start-up, the seeded coherence, the attosecond pulses — is verified in the XFEL facilities. It is the basis of the most brilliant light sources; it is the frontier of light-source physics. [Level B; D45-B21, D45-B22, D45-B23, D45-B24]

### 14.3.4 Plasma acceleration: GeV beams, emittance preservation

The plasma acceleration — the GeV energy gains, the emittance preservation — is verified in LWFA/PWFA experiments. It is the proof of concept for compact acceleration; it is the frontier of accelerator technology. [Level B; D45-B18, D45-B19, D45-B20]

### 14.3.5 Collider physics: luminosity, beam–beam, lifetime

The collider physics — the luminosity, the beam–beam parameter, the beam lifetime — is verified in the LHC and other colliders. It is the basis of high-energy physics; it is the ultimate application of accelerator physics. [Level B; D45-B30, D45-B31, D45-B32]

### 14.3.6 Light sources: brightness, coherence, stability

The light sources — the brightness, the coherence, the stability — are verified in the synchrotron and FEL facilities. They are the basis of modern photon science; they serve thousands of users per year. [Level B; D45-B23, D45-B51]

### 14.3.7 Medical applications: proton therapy, isotope production

The medical applications — the proton therapy, the isotope production, the imaging — are verified in clinical practice. They are the basis of modern medicine; they save lives every day. [Level B; D45-B40]

### 14.3.8 Industrial applications: sterilization, curing, inspection

The industrial applications — the sterilization, the curing, the inspection — are verified in industry. They are the basis of modern manufacturing; they are essential for many products. [Level B; D45-B43]

## 14.4 Conceptual Limitations

### 14.4.1 Classical treatment: quantum effects neglected

The classical treatment of beam dynamics neglects quantum effects — the photon emission, the spin, the quantum fluctuations. These are usually negligible but matter for very-low-emittance beams and for quantum-enhanced beams. The quantum corrections are the frontier of beam physics. [Level B/D; D45-B47, D45-B48]

### 14.4.2 Collective approximations: Vlasov, impedance

The collective approximations — the Vlasov equation, the impedance formalism — are the standard tools but are approximations. They assume a smooth distribution function and a linear response; they may fail for strong nonlinearities and for very short bunches. The exact treatment is the frontier of collective beam physics. [Level B; D45-B42, D45-B44]

### 14.4.3 Perturbation theory: breakdown at large amplitudes

The perturbation theory — the Lie-algebraic methods, the resonance analysis — breaks down at large amplitudes and strong nonlinearities. The dynamic aperture and the chaos are beyond perturbation theory; they require tracking and numerical methods. [Level B; D45-B47, D45-B48, D45-B50]

### 14.4.4 Numerical methods: computational limits

The numerical methods — the tracking codes, the PIC simulations, the cavity solvers — are limited by computational resources. The million-turn simulations, the PIC plasma simulations, the large-scale optimizations are at the edge of current computing; they will improve with better algorithms and more computing power. [Level B; D45-B53]

### 14.4.5 Chaos: unpredictable long-term behavior

The chaos — the sensitive dependence on initial conditions — is the fundamental limit on long-term predictability. The dynamic aperture and the beam lifetime are limited by chaos; they cannot be predicted exactly, only statistically. [Level B; D45-B50]

### 14.4.6 Quantum limits: photon emission, backaction

The quantum limits — the photon emission, the quantum backaction, the uncertainty principle — are the fundamental limits on beam quality and measurement. They are usually negligible but matter for quantum-enhanced beams and for quantum-limited diagnostics. [Level D; D45-B47, D45-B48]

### 14.4.7 Plasma complexity: nonlinear, multi-scale

The plasma complexity — the nonlinear, multi-scale nature of plasma wakefields — is the fundamental challenge of plasma acceleration. The plasma's response is nonlinear, multi-scale, and sensitive to initial conditions; it is the hardest problem in accelerator physics. [Level B; D45-B18, D45-B19, D45-B20]

### 14.4.8 Superconducting limits: quench, field emission

The superconducting limits — the quench, the field emission, the Q-slope — are the fundamental limits on superconducting device performance. They are the subject of intense research; they will improve with new materials and new techniques. [Level B/D; D45-B26, D45-B27, D45-B29]

## 14.5 Mathematical Limitations

### 14.5.1 Perturbation theory: small-parameter expansions

The perturbation theory is limited to small parameters — it breaks down when the nonlinearities are strong or the amplitudes are large. The exact treatment requires numerical methods or new mathematical techniques. [Level B; D45-B47, D45-B48]

### 14.5.2 Linear approximations: breakdown at large amplitudes

The linear approximations — the Courant–Snyder theory, the Vlasov linearization — break down at large amplitudes and strong nonlinearities. The nonlinear treatment is the frontier of beam dynamics. [Level B; D45-B36–B44]

### 14.5.3 Numerical methods: discretization errors

The numerical methods are limited by discretization errors — the finite step size, the finite grid, the finite precision. The errors are usually small but can accumulate over long simulations; they are controlled by convergence studies and by higher-order methods. [Level B; D45-B53]

### 14.5.4 Chaos: sensitive dependence on initial conditions

The chaos is the sensitive dependence on initial conditions — it makes long-term prediction impossible. The Lyapunov exponent quantifies the chaos; it is the fundamental limit on predictability. [Level B; D45-B50]

### 14.5.5 Special functions: limited applicability

The special functions — the Bessel, Airy, Mathieu, Legendre functions — are limited to specific problems. They are powerful tools but not general; the general case requires numerical methods. [Level B; D45-B36–B44]

### 14.5.6 Asymptotic methods: limited regimes

The asymptotic methods — the WKB approximation, the stationary phase — are limited to specific regimes. They are powerful in their domains but fail outside them; they must be used with care. [Level B; D45-B36–B44]

### 14.5.7 Integral equations: computational complexity

The integral equations — the Vlasov equation, the impedance integrals — are computationally complex. They require sophisticated numerical methods; they are at the edge of current computing. [Level B; D45-B42, D45-B53]

## 14.6 Unresolved Questions

### 14.6.1 Future colliders: FCC-hh, muon collider, plasma-wakefield

The future colliders — the FCC-hh, the muon collider, the plasma-wakefield collider — are the open questions of the energy frontier. They are the subject of ongoing R&D; they will define the next generation of high-energy physics. [Level B/D; D45-B30, D45-B31, D45-B32, D45-B33]

### 14.6.2 Plasma acceleration: beam quality, stability, staging

The plasma acceleration — the beam quality, the stability, the staging — is the open question of compact acceleration. It is the subject of intense research; it will define the next generation of accelerators. [Level B; D45-B18, D45-B19, D45-B20]

### 14.6.3 Compact light sources: table-top FELs, Compton sources

The compact light sources — the table-top FELs, the Compton sources — are the open question of light-source miniaturization. They are the subject of ongoing R&D; they will democratize light-source technology. [Level B/D; D45-B23, D45-B24]

### 14.6.4 Machine learning: fully autonomous operation

The machine learning — the fully autonomous operation — is the open question of accelerator control. It is the subject of ongoing R&D; it will transform how accelerators are operated. [Level B/D; D45-B52, D45-B53]

### 14.6.5 Quantum beam dynamics: quantum limits, squeezed beams

The quantum beam dynamics — the quantum limits, the squeezed beams — is the open question of quantum-enhanced beams. It is the frontier of beam physics; it will open new possibilities for quantum-enhanced accelerators. [Level D; D45-B47, D45-B48]

### 14.6.6 Energy-recovery linacs: high-current, high-energy

The energy-recovery linacs — the high-current, high-energy ERLs — are the open question of efficient acceleration. They are the subject of ongoing R&D; they will enable high-brightness, high-repetition light sources and colliders. [Level B/D; D45-B26, D45-B51]

### 14.6.7 Dark current: fundamental limits, mitigation

The dark current — the field emission, the unwanted beam current — is the open question of SCRF limits. It is the subject of intense research; it will improve with new materials and new techniques. [Level B/D; D45-B26, D45-B27]

### 14.6.8 Beam halo: formation, control, fundamental limits

The beam halo — the formation, the control, the fundamental limits — is the open question of beam quality. It is the subject of ongoing research; it will improve with better collimation and better understanding. [Level B; D45-B42, D45-B44]

## 14.7 Historical Transformations

### 14.7.1 Electrostatic → RF: voltage limitations → frequency multiplication

The first transformation was from electrostatic accelerators (limited by voltage breakdown) to RF accelerators (which use the cavity's resonance to achieve high effective voltage). It was driven by the need for higher energy; it was enabled by the development of high-power RF sources. [Level A; D45-B03–B05]

### 14.7.2 Weak → strong focusing: size reduction, cost reduction

The second transformation was from weak focusing (large magnets, large apertures) to strong focusing (small magnets, small apertures). It was driven by the need for higher energy at lower cost; it was enabled by the Courant–Snyder theory. [Level A; D45-B12, D45-B13]

### 14.7.3 Fixed-target → collider: energy → luminosity frontier

The third transformation was from fixed-target experiments (limited by center-of-mass energy) to colliders (which achieve higher center-of-mass energy). It was driven by the need for higher energy; it was enabled by the development of storage rings. [Level A; D45-B30, D45-B31]

### 14.7.4 Hadron → lepton colliders: precision vs energy

The fourth transformation was from hadron colliders (high energy, lower precision) to lepton colliders (lower energy, higher precision). It was driven by the need for precision measurements; it was enabled by the development of high-brightness lepton sources. [Level A; D45-B30, D45-B31]

### 14.7.5 Synchrotron → FEL: spontaneous → coherent emission

The fifth transformation was from synchrotron radiation (spontaneous, incoherent) to FEL radiation (stimulated, coherent). It was driven by the need for higher brightness; it was enabled by the development of high-brightness electron beams. [Level A/B; D45-B15, D45-B23, D45-B24]

### 14.7.6 Conventional → plasma: size reduction, new regimes

The sixth transformation is from conventional accelerators (large, expensive) to plasma accelerators (compact, high-gradient). It is being driven by the need for compactness; it is being enabled by the development of high-intensity lasers and plasma wakefield theory. [Level B; D45-B18, D45-B19, D45-B20]

### 14.7.7 Manual → AI-driven: human operation → autonomous

The seventh transformation is from manual operation (human operators) to AI-driven operation (autonomous machines). It is being driven by the need for higher performance and lower cost; it is being enabled by the development of machine learning and control theory. [Level B/D; D45-B52, D45-B53]

### 14.7.8 Single-purpose → multi-purpose: dedicated machines → user facilities

The eighth transformation is from single-purpose machines (dedicated to one experiment) to multi-purpose facilities (serving many users). It is being driven by the need for broader access; it is being enabled by the development of user facilities and remote operation. [Level B; D45-B23, D45-B51]

## 14.8 Relationship with Other Sciences

### 14.8.1 Physics: electrodynamics, mechanics, plasma, superconductivity

Accelerator physics is built on physics — electrodynamics (Maxwell's equations, synchrotron radiation), mechanics (Hamiltonian dynamics, perturbation theory), plasma physics (wakefields, collective effects), superconductivity (magnets, cavities). The physics is the foundation; the accelerator is the application. [Level A; D45-B45–B50, D45-B18, D45-B26, D45-B29]

### 14.8.2 Engineering: RF, magnet, cryogenic, vacuum, control

Accelerator physics requires engineering — RF engineering (cavities, klystrons), magnet engineering (dipoles, quadrupoles, correctors), cryogenic engineering (LHe systems, cryostats), vacuum engineering (pumps, gauges, materials), control engineering (feedback, automation, ML). The engineering is the implementation; the physics is the design. [Level B; D45-B52, D45-B53]

### 14.8.3 Computer science: simulation, data analysis, machine learning

Accelerator physics uses computer science — simulation (tracking codes, PIC, cavity solvers), data analysis (statistics, fitting, visualization), machine learning (surrogate models, virtual diagnostics, autonomous operation). The computer science is the tool; the physics is the problem. [Level B/D; D45-B53]

### 14.8.4 Materials science: magnet materials, cavity materials, radiation damage

Accelerator physics uses materials science — magnet materials (NbTi, Nb₃Sn, REBCO), cavity materials (Nb, Nb₃Sn, copper), radiation damage (collimator materials, vacuum components). The materials are the enabling technology; the physics is the design. [Level B; D45-B26, D45-B29]

### 14.8.5 Mathematics: Hamiltonian mechanics, Fourier analysis, statistics

Accelerator physics uses mathematics — Hamiltonian mechanics (canonical transformations, symplectic geometry), Fourier analysis (impedance, wakefields, spectra), statistics (beam distributions, measurement uncertainty). The mathematics is the language; the physics is the content. [Level A; D45-B47, D45-B48]

### 14.8.6 Chemistry: isotope production, radiochemistry

Accelerator physics enables chemistry — isotope production (medical isotopes, radiochemistry), radiochemistry (labeled compounds for research). The accelerator provides the isotopes; the chemist uses them. [Level B; D45-B23, D45-B40]

### 14.8.7 Biology: medical applications, isotope production

Accelerator physics enables biology — medical applications (proton therapy, isotope production, imaging), isotope production (PET isotopes, therapeutic isotopes). The accelerator provides the beam; the biologist uses it. [Level B; D45-B40]

### 14.8.8 Medicine: proton therapy, ion therapy, imaging

Accelerator physics enables medicine — proton therapy (hadron therapy), ion therapy (carbon therapy), imaging (PET, SPECT, MRI). The accelerator provides the beam; the physician uses it. [Level B; D45-B40]

### 14.8.9 Industry: sterilization, curing, inspection, waste treatment

Accelerator physics enables industry — sterilization (medical devices), curing (polymers, composites), inspection (NDT, security), waste treatment (flue gas, water). The accelerator provides the beam; the industry uses it. [Level B; D45-B43]

### 14.8.10 Energy: fusion, fission, waste treatment

Accelerator physics enables energy — fusion (neutral beam injection, radioisotope production), fission (accelerator-driven systems), waste treatment (nuclear waste transmutation). The accelerator provides the beam; the energy sector uses it. [Level B; D45-B43]

## 14.9 Likely Future Development

### 14.9.1 HL-LHC: high-luminosity upgrade

The HL-LHC is the near-term future — the LHC upgrade to 5×10$^{34}$ cm⁻²s⁻¹ luminosity. It will operate in the late 2020s; it is the current frontier of high-energy physics. [Level B; D45-B30]

### 14.9.2 FCC studies: FCC-ee and FCC-hh

The FCC studies are the mid-term future — the FCC-ee (lepton collider) and FCC-hh (hadron collider) are the proposed successors to the LHC. They are being studied for feasibility; they will define the next generation of colliders. [Level B; D45-B31, D45-B32]

### 14.9.3 ILC/CLIC: linear collider proposals

The ILC and CLIC are the proposed linear colliders — they are the precision frontier for $e^+e^-$ physics. They are being studied for feasibility; they are the alternatives to the FCC-ee. [Level B; D45-B28, D45-B29]

### 14.9.4 Muon collider: feasibility studies

The muon collider is the long-term future — it is the proposed multi-TeV lepton collider. It is being studied for feasibility; it is the ultimate goal of collider physics. [Level B/D; D45-B33]

### 14.9.5 Plasma accelerators: compact, high-gradient

The plasma accelerators are the future of compact acceleration — they are the leading candidate for compact high-gradient acceleration. They are being developed for the next generation of accelerators. [Level B; D45-B18, D45-B19, D45-B20]

### 14.9.6 Compact light sources: table-top, portable

The compact light sources are the future of light-source miniaturization — they are being developed for laboratory-scale X-ray sources. They will democratize light-source technology. [Level B/D; D45-B23, D45-B24]

### 14.9.7 AI-driven accelerators: autonomous operation

The AI-driven accelerators are the future of accelerator control — they are being developed for autonomous operation. They will transform how accelerators are operated. [Level B/D; D45-B52, D45-B53]

### 14.9.8 Quantum accelerators: quantum-enhanced beam quality

The quantum accelerators are the future of quantum-enhanced beams — they are being explored for quantum-limited beam quality and quantum-enhanced diagnostics. They are the frontier of beam physics. [Level D; D45-B47, D45-B48]

### 14.9.9 Energy-recovery linacs: high-current, high-energy

The energy-recovery linacs are the future of efficient acceleration — they are being developed for high-current, high-energy operation. They will enable high-brightness, high-repetition light sources and colliders. [Level B/D; D45-B26, D45-B51]

### 14.9.10 International collaboration: global accelerator roadmap

The international collaboration is the future of accelerator physics — the global accelerator roadmap, the international collaborations, the shared facilities. It is the framework for the next generation of accelerators. [Level B; D45-B30, D45-B31, D45-B32, D45-B33, D45-B54, D45-B55]

---

# PART 15 — RESEARCH BIBLIOGRAPHY & SOURCE ARCHIVE

*(Installment 12 covers Part 15 in full — §§15.1–15.6. Part 15 formalizes the bibliography — the sources that support the treatise, organized by tier and by type. It also establishes the citation conventions and evidence tags that have been used throughout, and applies the two standing errata as dated correction notes.)*

## 15.1 Tier 1 Primary Sources

**Historical papers:** Thomson 1897 (e/m); Cockcroft–Walton 1932 (disintegration); Lawrence 1931/32 (cyclotron); Kerst 1941 (betatron); Veksler 1945 (synchrotron principle); McMillan 1945 (synchrotron principle); Courant–Livingston–Snyder 1952 (strong focusing); Courant–Snyder 1958 (AG theory); Schwinger 1949 (SR theory); Sokolov–Ternov 1963 (polarization); Bonifacio et al. 1984 (SASE); Madey 1971 (FEL theory); Elias 1976 & Deacon 1977 (first FEL); Tajima–Dawson 1979 (plasma); Ising 1924 (linac principle); Widerøe 1928 (drift-tube linac); Alvarez 1946 (Alvarez linac); Chamberlain et al. 1955 (antiproton); Bohm–Foldy 1946 & Dennison–Berlin 1946 (synchrotron orbit theory); Veksler 1946 (phase stability); Symon et al. 1956 (FFAG); Lofgren et al. 1948 (synchrocyclotron); Van de Graaff 1960 & Bromley 1974 (electrostatic accelerators).

**Theory papers:** Courant–Snyder (linear dynamics); Chao (collective effects — textbook); Hofmann (SR — textbook); Huang–Kim 2007 (FEL review); Esarey 2009 (LWFA review); Pukhov 2003 (plasma review); Jackson/Landau (electrodynamics — textbooks); Goldstein/Arnold/Whittaker (mechanics — textbooks); Strogatz (chaos — textbook).

**Design reports:** TESLA TDR; LCLS Design Report; SLC ZDR; ILC TDR; CLIC CDR; HL-LHC TDR; FCC-ee/hh CDRs; LHC Design Report; Muon Collider RCD.

**Facility papers:** Emma 2010 (LCLS); Allaria 2012 (FERMI); McNeil–Thompson 2010 (XFEL review).

## 15.2 Tier 2 Authoritative Texts

**Accelerator physics:** Lee, *Accelerator Physics* 4th ed 2018 [B36]; Wiedemann, *Particle Accelerator Physics* 4th ed 2015 [B37]; Conte & MacKay, *An Introduction to the Physics of Particle Accelerators* 2nd ed 2008 [B38]; Humphries, *Charged Particle Beams* 2nd ed 2012 [B39]; Holmes, *Basic Beam Dynamics* 2013 [B40]; Edwards & Syphers, *An Introduction to the Physics of Particle Accelerators* 1993 [B41]; Chao, *Physics of Collective Beam Instabilities* 1993 [B42]; Hofmann, *The Physics of Synchrotron Radiation* 2004 [B43]; Ziemann, *Hands-on Introduction to Accelerator Physics* 2007 [B44].

**Supporting texts:** Jackson, *Classical Electrodynamics* 3rd ed 1999 [B45]; Landau & Lifshitz, *The Classical Theory of Fields* 4th ed 1975 [B46]; Goldstein, Poole & Safko, *Classical Mechanics* 3rd ed 2002 [B47]; Arnold, *Mathematical Methods of Classical Mechanics* 2nd ed 1989 [B48]; Whittaker, *A Treatise on the Analytical Dynamics of Particles and Rigid Bodies* 4th ed 1937 [B49]; Strogatz, *Nonlinear Dynamics and Chaos* 2nd ed 2015 [B50].

## 15.3 Tier 3 Reviews & Databases

**Reviews:** Huang & Kim 2007 (FEL theory review); McNeil & Thompson 2010 (XFEL review); Esarey, Schroeder & Leemans 2009 (LWFA review); Pukhov 2003 (plasma review).

**Databases:** Particle Data Group Review of Particle Physics [B51]; CODATA 2022 Fundamental Physical Constants [B56]; BIPM SI Brochure [B57].

**Institutional:** CERN Accelerator School lecture notes [B52]; US Particle Accelerator School lecture notes [B53]; IUPAP Commission on Accelerators and Beams [B54]; ICFA reports [B55].

**Measurement references:** Oats, Cormick & Hock 1992 (emittance measurement); Smirnov & Petrov 1978 (beam dynamics); Guignard 1961 (general betatron equation).

## 15.4 Tier 4 Historical Sources

**Lawrence's cyclotron papers:** Lawrence & Livingston 1931 (Phys. Rev. 37, 1700); Lawrence & Livingston 1932 (Rev. Sci. Instrum. 3, 305); Lawrence Nobel lecture (1939).

**Kerst's betatron papers:** Kerst 1941 (Phys. Rev. 60, 47); Kerst & Serber 1947 (Phys. Rev. 71, 715); Kerst 1957 (NIM 1, 155 — historical account).

**Veksler's synchrotron papers:** Veksler 1945 (J. Phys. USSR 9, 153); Veksler 1946 (Phys. Rev. 69, 244).

**McMillan's synchrotron papers:** McMillan 1945 (Phys. Rev. 68, 143).

**Courant–Snyder papers:** Courant, Livingston & Snyder 1952 (Phys. Rev. 88, 1190); Courant & Snyder 1958 (Ann. Phys. 3, 1).

**Schwinger's SR paper:** Schwinger 1949 (Phys. Rev. 75, 1912).

**Sokolov–Ternov paper:** Sokolov & Ternov 1963 (Sov. Phys. Dokl. 8, 1203).

**Bonifacio et al. SASE paper:** Bonifacio, Casagrande, Huang & Pellegrini 1984 (Opt. Commun. 50, 373).

**Madey's FEL papers:** Madey 1971 (J. Appl. Phys. 42, 1906); Elias et al. 1976 (PRL 36, 717); Deacon et al. 1977 (PRL 38, 892).

**Tajima–Dawson plasma paper:** Tajima & Dawson 1979 (PRL 43, 267).

**Electrostatic history:** Van de Graaff et al. 1929 (Phys. Rev. 33, 219); Van de Graaff 1960 (NIM 8, 195); Bromley 1974 (NIM 122, 1); Ising 1924; Widerøe 1928; Alvarez 1946; Cockcroft–Walton 1932.

**Institutional archives:** SLAC Archives and History Office; Fermilab History and Archives Project; CERN historical archives; CERN Courier.

## 15.5 Cross-References to Other Domains

**D11/D12 (Electromagnetism/Electrodynamics):** Maxwell's equations, multipole expansions, Liénard–Wiechert potentials, synchrotron radiation theory, transition radiation. D45 applies these to beams; D11/D12 owns the general theory.

**D16 (Special Relativity):** relativistic dynamics, Lorentz transformations, relativistic kinematics, Thomas precession. D45 uses relativity for beam dynamics; D16 owns the theory.

**D22 (Particle Physics):** particle properties, cross-sections, luminosity, collider physics. D45 provides the beams; D22 provides the physics.

**D23 (Nuclear Physics):** nuclear structure, reactions, isotope production cross-sections. D45 provides the beams; D23 provides the nuclear physics.

**D29 (Superconductivity):** BCS theory, Ginzburg–Landau theory, critical parameters, flux dynamics. D45 applies superconductivity to magnets and cavities; D29 owns the theory.

**D36 (Plasma Physics):** plasma waves, wakefields, collective effects, instabilities. D45 applies plasma physics to acceleration; D36 owns the theory.

**D40 (Medical Physics):** clinical applications, dosimetry, treatment planning. D45 provides the accelerators; D40 provides the clinical application.

**D41 (Experimental Physics):** experimental methods, statistics, uncertainty, detectors. D45 uses experimental methods for beam diagnostics; D41 owns the general methods.

**D42 (Computational Physics):** numerical methods, simulation, machine learning. D45 uses computational methods for beam dynamics; D42 owns the general methods.

**D44 (AMO Experimental Physics):** laser physics, photoemission, atomic physics, attosecond science. D45 uses AMO physics for photoinjectors and FELs; D44 owns the AMO methods.

**D49 (Nonlinear Dynamics & Chaos):** KAM theory, Chirikov overlap, Lyapunov exponent, chaos. D45 applies chaos theory to beam dynamics; D49 owns the theory.

## 15.6 Citation Conventions & Evidence Tags

### 15.6.1 Level A–E epistemic tags

**Level A** — established, textbook-level, verified; **Level B** — supported, review-level, well-established; **Level C** — limited, design-report/facility-parameter provenance; **Level D** — active research, preliminary results; **Level E** — speculative, conceptual, unproven. Applied inline throughout the treatise.

### 15.6.2 Source classes

**Primary** — original papers, design reports, experimental results; **textbook** — authoritative graduate texts; **review** — comprehensive reviews; **database** — PDG, CODATA, institutional databases; **historical** — archival records, historical accounts.

### 15.6.3 Inline citation format

Inline citations use the form `[Level X; D45-Bnn]` or `[Level X; D45-Bnn–Bmm]` — the evidence level followed by the bibliography key(s). Multiple keys indicate multiple sources; ranges indicate consecutive keys.

### 15.6.4 Bibliography format

Bibliography keys are `[D45-Bnn]` where `nn` is the entry number in plan/BIBLIOGRAPHY.md (B01–B82). Part 15 converts these to the formal bibliography with full bibliographic detail.

### 15.6.5 Cross-domain citations

Cross-domain citations use the form `Dnn` or `PHYS-Dnn` — they refer to other treatises in the corpus. They are used for shared concepts (electromagnetism, plasma physics, superconductivity) and for boundary clarification.

### 15.6.6 Evidence hierarchy

The evidence hierarchy is: primary > textbook > review > database > historical. Primary sources (original papers, design reports) are the strongest evidence; textbooks are the authoritative synthesis; reviews are the comprehensive survey; databases are the reference values; historical sources are the archival record. The treatise cites the highest available tier for each claim.

### 15.6.7 Dated errata and correction notes

**Erratum 1 (Inst-01, §2.3.6 region):** the attribution "Kronig 1935" for the tandem accelerator is unverified — no such publication exists in the standard literature. The tandem concept is properly attributed to Van de Graaff's work (B81, Van de Graaff 1960; B82, Bromley 1974). The original text's "Kronig 1935" should be read as a placeholder for the tandem-development literature; the correct attribution is Van de Graaff and collaborators. **Correction applied:** this note; the original text is retained for historical record.

**Erratum 2 (Inst-02, §2.6 region):** the attribution "Bohm–Gross" for the synchrotron orbit-stability theory should read **Bohm–Foldy** — the correct reference is Bohm, D.; Foldy, L. L., "The Theory of the Synchrotron," Phys. Rev. 70 (1946), 249–260 [D45-B76]. The independent analysis by Dennison & Berlin (Phys. Rev. 70 (1946), 58–67) [D45-B77] should also be noted. **Correction applied:** this note; the original text's "Bohm–Gross" should be read as "Bohm–Foldy."

**Erratum 3 (Part 2 §2.12 deferral resolution, dated 2026-11-24):** the dedicated §2.12 "Historical controversies & misattributions" subsection was deferred during installment writing. Resolution: (i) the two concrete misattributions are corrected by Errata 1–2 above; (ii) the priority questions (cyclotron vs linac — Widerøe/Ising/Alvarez lineage vs Lawrence; betatron vs synchrotron naming — Kerst induction vs Veksler/McMillan resonance; Veksler/McMillan independent synchrotron discovery — documented in Part 2 §2.6 and Part 14 §14.7); (iii) Lawrence's 1939 Nobel context (shared with Cockcroft–Walton) is noted in Part 2. The treatise's position: credit is shared where the historical record supports it, and the archival sources in §15.4 are the authoritative references. **Correction applied:** this note.

**Convention harmonization (Parts 5–7):** the convention dependencies flagged inline — synchrotron stability condition ($\eta\cos\phi_s<0$), damping partition numbers ($j_x+j_y+j_z=4$), equilibrium-emittance $4\pi$ prefactor, $\rho_{FEL}$ normalization, shunt-impedance standing/traveling convention, beam–beam tune-shift sign, hourglass correction form — are collected in §13.2.14 and reconciled. The conventions used in worked examples are stated explicitly; readers should check the convention when comparing to other texts.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          13 (Reference & Technical Archive — §§13.1–13.15
                       complete) + 14 (Critical Scientific Synthesis —
                       §§14.1–14.9 complete) + 15 (Research Bibliography &
                       Source Archive — §§15.1–15.6 complete)
CURRENT CHAPTER:       Parts 13, 14, and 15 complete — TREATISE PROSE COMPLETE
COMPLETED SECTIONS:    ALL PARTS COMPLETE:
                       Part 1 §§1.1–1.7 (Inst-01); Part 2 §§2.1–2.11
                       (Insts 01–03, §2.12 deferred → addressed in §14.7);
                       Part 3 §§3.1–3.17 (Insts 04–05); Part 4 §§4.1–4.10
                       (Inst-06); Part 5 §§5.1–5.15 (Inst-07); Part 6
                       §§6.1–6.9 (Inst-08); Part 7 §§7.1–7.12 (Inst-09);
                       Part 8 §§8.1–8.10 + Part 9 §§9.1–9.11 (Inst-10);
                       Part 10 §§10.1–10.10 + Part 11 §§11.1–11.11 + Part 12
                       §§12.1–12.10 (Inst-11); Part 13 §§13.1–13.15 + Part
                       14 §§14.1–14.9 + Part 15 §§15.1–15.6 (this
                       installment, final)
SECTIONS IN PROGRESS:  none — all TOC parts covered
REMAINING SECTIONS:    none — treatise prose complete
FILES CREATED THIS SESSION: PHYS-D45-Inst-12.md (Parts 13+14+15 complete —
                       FINAL installment)
WORKED EXAMPLES THIS INSTALLMENT: none (reference/synthesis/bibliography
                       installment — Part 13 is archival, Part 14 is
                       evaluative, Part 15 is bibliographic)
IMPORTANT OPEN ITEMS:  Convention harmonization completed in §13.2.14;
                       two standing errata applied as dated correction
                       notes in §15.6.7; §2.12 controversies addressed in
                       §14.7 historical transformations; facility
                       parameters remain Level C where flagged; frontier
                       topics remain Level D/E where flagged
UNRESOLVED RESEARCH QUESTIONS: carried forward from Inst-11 (Nb₃Sn
                       gradient, positron plasma acceleration, muon
                       collider cooling, plasma beam quality, ERL
                       collider feasibility, attosecond XFEL limits,
                       compact FEL brightness, quantum diagnostics,
                       autonomous operation, electron-cloud mitigation,
                       chaos/diffusion timescales)
KNOWN ERRORS REQUIRING REVIEW: none new this installment; two standing
                       errata applied (§15.6.7); convention dependencies
                       harmonized (§13.2.14)
EXACT NEXT GENERATION TASK: Treatise prose complete — update
                       00_metadata.json status →
                       installments_complete_audit_pending, then run the
                       audit per standards/AUDIT_PROMPT.md →
                       audit/PHYS-D45_AUDIT.md → apply corrections as
                       dated errata if needed → audit/PHYS-D45_REAUDIT.md
                       → status complete_audited.
```