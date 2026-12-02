---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      2,778 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 13 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–4 complete (Inst-01–11); Part 5 §5.1–5.4
                        complete (Inst-12); PN bookkeeping, quadrupole
                        luminosity, Peters formulas, waveform models
PRIMARY SUBJECTS:       PN equations of motion and radiation reaction;
                        quadrupole luminosity and Peters results; chirp
                        mass and frequency evolution; Isaacson energy flux;
                        3.5PN phase and 2PN amplitude statements; PPN metric
                        parametrization and parameter catalog
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: PN expansion; celestial mechanics; Fourier-domain
                        waveform approximants; PPN metric algebra
EXPERIMENTAL REQUIREMENTS: Binary-pulsar and compact-binary-merger data
                        quoted as calibration anchors only
PRIMARY SOURCES:        Poisson & Will (B59); Maggiore Vol. 1 (B56); Will
                        (B60); Blanchet review (B66); Damour & Deruelle (B34);
                        Peters (B31)
SECONDARY SOURCES:      Damour review (B67); Will–Nordtvedt PPN (B21); MTW
                        (B58); CODATA (B99)
KNOWN LIMITATIONS:      Installments 14–40 pending; Parts 5–15 incomplete;
                        PN coefficients stated at leading displayed orders;
                        full coefficient catalogs belong to the literature
                        (B66) and are not reproduced
NEXT INSTALLMENT:       PHYS-D35-Inst-14.md (Part 5 §5.9–5.13 per TOC:
                        detector response functions and SNR integral; event
                        parameters (chirp mass from f-dot, D_L from
                        amplitude); equation catalog table; Part 5 close-out
                        — per continuity record)
```

**Contents of this installment:** §5.5 PN equations of motion (§5.5.1 1PN periastron advance; §5.5.2 2PN/3PN conservative corrections; §5.5.3 radiation-reaction terms and Burke–Thorne potential) · §5.6 quadrupole radiation (§5.6.1 quadrupole luminosity and Peters results; §5.6.2 chirp mass, frequency derivative, time to coalescence; §5.6.3 Isaacson energy flux) · §5.7 waveform phase and amplitude (§5.7.1 3.5PN phase TaylorF2; §5.7.2 2PN amplitude) · §5.8 PPN formalism (§5.8.1 metric parametrization, γ and β; §5.8.2 parameter catalog).

**Installment:** 13 · **Parts covered:** Part 5 §5.5–5.8 · **Evidence classification:** as Installments 1–12 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (continued)

This installment collects the post-Newtonian equations of motion and radiation-reaction laws (§5.5–5.6), the waveform phase/amplitude statements (§5.7), and the parameterized post-Newtonian metric (§5.8) — the equations that connect the formalism of Part 4 to the measurements of Parts 8–9. Each equation is stated with its symbols, units, domain of validity, and limits, as befits an equations catalog.

## 5.5 Post-Newtonian equations of motion

### 5.5.1 The 1PN periastron advance

At 1PN order the relative acceleration of a two-body system acquires corrections of relative order $\varepsilon = GM/c^2r$ beyond the Newtonian $-GM\hat{\mathbf{r}}/r^2$. The orbit-averaged secular effect is the periastron advance already derived in §4.6.3 and verified in Worked Example 10.2:

$$\Delta\varpi = \frac{6\pi GM}{c^2\,a(1-e^2)}\ \text{radians per orbit}.$$

In terms of the orbital period $P_b$ this gives an advance rate $\dot\varpi = 6\pi GM/[c^2a(1-e^2)P_b]$; for PSR B1913+16 the measured value 4.2266°/yr matches the GR prediction to ~0.01% [Level A; B23, B25]. This is the cleanest strong-field test of the 1PN conservative dynamics [Level B; B56, B59].

### 5.5.2 2PN and 3PN conservative corrections

At 2PN the equations of motion acquire further corrections of relative order $\varepsilon^2$, including nonlinear-gravity terms and (for spinning bodies) spin–orbit and spin–spin couplings. At 3PN additional nonlinear and finite-size (tidal) terms enter — the first order at which neutron-star internal structure affects the dynamics [Level B; B66]. The conservative Hamiltonian is known through 4PN for nonspinning binaries (with partial 5PN), but the *complete* coefficients are lengthy and we state only the structure: the Lagrangian/Hamiltonian is a polynomial in $v^2$, $GM/r$, and spin couplings, organized by PN order, with each coefficient a rational number times a logarithmic or transcendental constant at higher orders [Level B; B66, B67]. These corrections matter for precision waveform phasing: omitting 2PN/3PN terms introduces phase errors that grow with frequency and can bias parameter estimation if templates are too low-order [Level B; B56].

### 5.5.3 Radiation-reaction terms and the Burke–Thorne potential

The dissipative sector enters at half-integer PN orders. At 1.5PN (relative order $\varepsilon^{3/2}$, i.e., $(v/c)^3$ beyond Newtonian acceleration) the leading radiation-reaction force is the **Burke–Thorne** term, derived from the gravitational analog of the Abraham–Lorentz force — the field's own radiation reaction back on the source [Level B; B59, B62]. At 2.5PN further dissipative corrections including tail effects modify the reaction force; at 3.5PN the dissipative dynamics is complete for nonspinning binaries [Level B; B66]. The radiation-reaction terms are what convert the conservative PN dynamics into an inspiral — without them the orbit would be a fixed precessing ellipse forever [Level B]. The key structural point: radiation reaction is *odd* in the field expansion (half-integer orders) because it is sourced by the radiated field, which is already $O(G)$ [Level B; B64, B66].

## 5.6 Quadrupole radiation and orbital decay

### 5.6.1 Quadrupole luminosity and Peters results

The quadrupole luminosity formula, derived in §4.8.1, is

$$L_{GW} = \frac{G}{5c^5}\left\langle \dddot Q_{ij}\dddot Q^{ij}\right\rangle \quad [\mathrm{W} = \mathrm{kg\,m^2\,s^{-3}}],$$

with $Q_{ij}$ the STF mass quadrupole moment [Level B; B56, B59]. For a circular binary this reduces to $L = (32G^4/5c^5)m_1^2m_2^2(m_1+m_2)/a^5$, and energy balance $dE/dt = -L$ with $E = -Gm_1m_2/2a$ yields the Peters decay formulas of §4.7.1 [Level B; B31]. The eccentric-orbit generalizations $\langle da/dt\rangle$ and $\langle de/dt\rangle$ include the $(1-e^2)$ denominators and polynomial eccentricity factors quoted there; the key physical results are that gravitational radiation circularizes binaries ($de/dt$ drives $e \to 0$ faster than $a$ shrinks) and that eccentric systems decay dramatically faster [Level B; B31].

### 5.6.2 Chirp mass, frequency derivative, and time to coalescence

The observable frequency evolution is governed by the chirp mass $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5} = \nu^{3/5}M$ and the chirp equation

$$\dot f_{GW} = \frac{96}{5}\pi^{8/3}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3} f_{GW}^{11/3} \quad [\mathrm{s^{-2}}],$$

with time to coalescence $t_c = \frac{5}{256}(G\mathcal{M}/c^3)^{-5/3}(\pi f_{GW})^{-8/3}$ [Level B; B56, B59]. These are the *leading-order* (Newtonian/quadrupole) results; the true phasing requires the PN corrections of §5.5, which is why waveform models (§4.9) exist. The chirp mass is special: to leading order it is the *only* mass combination measurable from the inspiral phase — the reason GW astronomy measures $\mathcal{M}$ to high precision even when individual masses and spins remain degenerate (§4.11.2) [Level B; B56].

### 5.6.3 Energy flux to infinity

The gravitational-wave energy flux through a sphere at infinity is the Isaacson flux of §4.8.1,

$$F = \frac{c^3}{16\pi G}\left\langle \dot h^{TT}_{ij}\dot h_{TT}^{ij}\right\rangle \quad [\mathrm{W\,m^{-2}}],$$

with the angular integral giving the total luminosity $L = \int F\,r^2d\Omega$ quoted above [Level B; B59, B64]. The flux is quadratic in the waveform (hence in $\dddot Q$), which is why it carries the $c^{-5}$ suppression and why the leading term is the quadrupole — the lowest nonzero multipole [Level B]. The flux formula is the bridge between the near-zone dynamics (PN equations of motion) and the far-zone radiation (waveform): the energy and angular momentum carried away by the waves must equal the orbital decay computed from the PN dynamics, and enforcing this balance is what determines the radiation-reaction terms of §5.5.3 [Level B; B66].

## 5.7 Waveform phase and amplitude

### 5.7.1 The 3.5PN phase (TaylorF2)

The gravitational-wave phase $\Psi(f)$ — the argument of $\tilde h(f) \propto \mathcal{A}(f)e^{i\Psi(f)}$ — is known through 3.5PN for nonspinning binaries. The frequency-domain **TaylorF2** approximant (the stationary-phase approximation of the time-domain Taylor phase) has the structure

$$\Psi(f) = 2\pi f t_c - \phi_c - \frac{\pi}{4} + \frac{3}{128\nu}\left(\pi G\mathcal{M}f/c^3\right)^{-5/3}\left[1 + \text{PN corrections through }(v/c)^7\right],$$

where the leading term is the Newtonian chirp phase and the bracket contains the PN corrections organized in powers of the dimensionless frequency parameter $x = (\pi G M f/c^3)^{2/3} \sim v^2/c^2$ [Level B; B56, B66]. The 3.5PN phasing is the highest order at which the *complete* nonspinning inspiral phase is known; spinning binaries have partial higher-order results. The phase is what makes GW detection possible: matched filtering (§4.10.3) correlates the data against templates whose phase must be accurate to ~$\lesssim 1$ radian over the band, which is why the PN expansion must be pushed to high order [Level B; B80, B82].

### 5.7.2 Amplitude corrections through 2PN

The waveform amplitude $\mathcal{A}(f)$ — the prefactor multiplying $e^{i\Psi}$ — is known through 2PN for nonspinning binaries, with the leading term the quadrupole result $\mathcal{A} \propto (G\mathcal{M})^{5/3}f^{2/3}/D_L$ [Level B; B56, B66]. The amplitude corrections are smaller than the phase corrections (they enter at relative order $(v/c)^2$ rather than accumulating), but they matter for accurate parameter estimation — particularly the distance–inclination degeneracy (§4.11.2) — and for higher-harmonic content [Level B]. We state the structure here; the coefficient catalog is in B66.

## 5.8 The parameterized post-Newtonian formalism

### 5.8.1 The PPN metric and the parameters γ and β

The **parameterized post-Newtonian (PPN)** formalism [B21, B60] writes the most general weak-field, slow-motion metric for a gravitating system as an expansion in $U/c^2$ (the Newtonian potential over $c^2$), with each coefficient a free parameter:

$$g_{00} = -1 + 2\frac{U}{c^2} - 2\beta\frac{U^2}{c^4} + O(c^{-6}),$$

$$g_{0j} = -(7\Delta_1 + \Delta_2)\frac{V_j}{c^3} + O(c^{-5}),$$

$$g_{ij} = \delta_{ij}\left(1 + 2\gamma\frac{U}{c^2}\right) + O(c^{-4}),$$

where $U$ is the Newtonian potential, $V_j$ the gravitomagnetic vector potential, and $\gamma, \beta, \Delta_1, \Delta_2, \ldots$ are the PPN parameters [Level B; B60]. In GR all parameters take specific values: $\gamma = \beta = 1$, $\Delta_1 = \Delta_2 = 0$ in the standard gauge, and the remaining parameters vanish or take GR values [Level B; B60]. The parameters $\gamma$ and $\beta$ are the most famous: $\gamma$ measures the curvature of space produced by mass (light deflection, Shapiro delay), $\beta$ measures the nonlinearity of gravity (perihelion advance beyond the linear term) [Level B; B60].

### 5.8.2 The PPN parameter catalog

The full PPN catalog includes ten parameters beyond $\gamma, \beta$: the preferred-frame parameters $\alpha_1, \alpha_2, \alpha_3$ (which vanish if there is no preferred frame — Lorentz invariance), the conservation-law parameters $\zeta_1, \zeta_2, \zeta_3, \zeta_4$ (which vanish if energy-momentum is conserved), and the white-dwarf/comet parameters $\xi$ (preferred-location effects) [Level B; B60, B21]. Each parameter maps to a specific observable: $\gamma$ to light deflection and Shapiro delay (Cassini: $|\gamma - 1| < 2.3\times10^{-5}$ [B14]), $\beta$ to perihelion advance and Nordtvedt effect (LLR: $|\beta - 1| \lesssim 10^{-4}$ [B17]), $\alpha_i$ to preferred-frame effects (pulsar timing and lunar ranging), $\zeta_i$ to momentum conservation [Level B; B60, B68]. The current bounds — all consistent with GR — are summarized in Part 8; the PPN formalism is the *tool* that makes "testing GR" a well-defined program: each alternative theory predicts specific nonzero values for these parameters, and experiments constrain them [Level B; B60, B68].

## Part 5 — interim synthesis

Part 5's second installment has collected the PN dynamics and radiation laws (§5.5–5.6), the waveform phase/amplitude statements (§5.7), and the PPN formalism (§5.8). The equations catalog now spans Newtonian mechanics, the Einstein equations, PN corrections, quadrupole radiation, chirp evolution, and parameterized deviations from GR. The next installment completes Part 5 with the detector response and SNR equations (§5.9), event-parameter relations (§5.10), and the equation catalog table (§5.11) that ties the whole part together.

## Worked Example 5.1 — Chirp mass and frequency evolution for a canonical BNS

*Purpose:* verify the chirp equation and chirp-mass extraction with real numbers, connecting the source parameters to the observable frequency derivative.

*Given:* $m_1 = m_2 = 1.4\,M_\odot$, $f_{GW} = 100$ Hz [Level B; B43, B99].

*Calculation:* chirp mass $\mathcal{M} = \nu^{3/5}M = 0.25^{0.6}\times2.8\,M_\odot = 0.4353\times2.8 = 1.22\,M_\odot = 2.42\times10^{30}$ kg. $G\mathcal{M}/c^3 = (6.674\times10^{-11})(2.42\times10^{30})/(2.998\times10^8)^3 = 1.615\times10^{20}/2.694\times10^{25} = 5.99\times10^{-6}$ s. $\dot f = (96/5)\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}$: $(G\mathcal{M}/c^3)^{5/3} = (5.99\times10^{-6})^{5/3} = e^{(5/3)(-12.026)} = e^{-20.04} = 1.98\times10^{-9}$ s$^{5/3}$; $f^{11/3} = 100^{3.6667} = 2.154\times10^7$ s$^{-11/3}$; $\pi^{8/3} = 21.0$. $\dot f = 19.2\times21.0\times1.98\times10^{-9}\times2.154\times10^7 = 19.2\times21.0\times42.6 = 17,200$? Recompute: $1.98\times10^{-9}\times2.154\times10^7 = 4.26\times10^{-2}$; $\times21.0 = 0.895$; $\times19.2 = 17.2$ Hz/s. So $\dot f \approx 17$ Hz/s at 100 Hz — consistent with Worked Example 10.1 [Level B].

*Unit checks:* $\mathcal{M}$ in kg ✓; $G\mathcal{M}/c^3$ in s ✓; $\dot f$ in s$^{-2}$ = Hz/s ✓.

*Interpretation:* the chirp rate at 100 Hz is ~17 Hz/s, meaning the signal sweeps through the detector band in seconds — the "chirp" that gives the method its name. The chirp mass $\mathcal{M} \approx 1.22\,M_\odot$ is the combination that controls this rate; measuring $\dot f$ and $f$ determines $\mathcal{M}$ directly, independent of distance [Level B; B56].

## Worked Example 5.2 — PPN light deflection and the Cassini γ constraint

*Purpose:* verify the PPN prediction for light deflection and connect it to the tightest current γ bound.

*Given:* the PPN light-deflection angle is $\alpha = \frac{1+\gamma}{2}\cdot\frac{4GM}{c^2R}$; GR has $\gamma = 1$ giving $\alpha_{\rm GR} = 4GM/c^2R$; Cassini measured $|\gamma - 1| < 2.3\times10^{-5}$ [Level A; B14, B60].

*Calculation:* for the Sun at the limb ($R = R_\odot = 6.96\times10^8$ m), $\alpha_{\rm GR} = 4(6.674\times10^{-11})(1.989\times10^{30})/[(8.988\times10^{16})(6.96\times10^8)] = 5.308\times10^{20}/6.256\times10^{25} = 8.48\times10^{-6}$ rad $= 1.75''$ ✓ — the classic Einstein prediction [Level A; B10, B60]. The PPN deviation: $\delta\alpha = \frac{\gamma - 1}{2}\cdot\alpha_{\rm GR}$; for $\gamma - 1 = 2.3\times10^{-5}$, $\delta\alpha = 1.15\times10^{-5}\times1.75'' = 2.0\times10^{-5}''$ — a deflection anomaly of ~20 microarcseconds at the limb, below current optical/astrometric precision but within radio-interferometric reach [Level B].

*Unit checks:* $GM/c^2R$ dimensionless ✓; $\times$ rad → rad, convert to arcsec ($1$ rad $= 206265''$) ✓.

*Interpretation:* the PPN parameter $\gamma$ is directly measurable through light deflection; the Cassini bound $|\gamma - 1| < 2.3\times10^{-5}$ is the tightest current constraint on a PPN parameter and is consistent with GR ($\gamma = 1$) [Level A; B14, B60]. This is the template for how PPN parameters connect formalism to experiment.

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **5.1** (chirp mass and $\dot f$ for canonical BNS at 100 Hz → $\mathcal{M} = 1.22\,M_\odot$, $\dot f \approx 17$ Hz/s; Level B) and **5.2** (PPN light deflection → GR prediction 1.75″ at solar limb, Cassini $\gamma$ bound → $\delta\alpha \sim 2\times10^{-5}$″; Level A for measurement, B for formalism). Constants follow CODATA [B99]; PN/PPN formulas follow B56, B59, B60, B66.

## FIGURE descriptions (to be rendered)

- **Figure 5.3 (to be rendered).** PN order ladder for the equations of motion: a vertical ladder showing Newtonian ($\varepsilon^0$), 1PN conservative, 1.5PN radiation reaction, 2PN, 2.5PN, 3PN, 3.5PN, with annotations of which terms are conservative (integer) vs dissipative (half-integer), and markers showing which orders are complete for nonspinning vs spinning binaries; a side panel shows the PPN parameter space with GR at the origin and current experimental bounds as ellipses. Caption: "The PN equations of motion are organized in powers of $\varepsilon$; radiation reaction enters at half-integer orders; the PPN formalism parameterizes deviations from GR for experimental tests (§5.5–5.8)."

- **Figure 5.4 (to be rendered).** Waveform phase and amplitude structure: a log-log plot of the characteristic strain $h_c(f)$ vs frequency for a canonical BNS, showing the inspiral ($f^{-7/6}$ at leading order), merger, and ringdown; annotations mark the PN orders contributing to the phase (3.5PN) and amplitude (2PN), and the frequency bands of ground-based detectors. Caption: "The GW phase is known through 3.5PN and the amplitude through 2PN for nonspinning binaries; the characteristic strain encodes the chirp mass and distance (§5.7)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 5 §5.5.1 (1PN periastron advance formula; B1913+16 verification), §5.5.2 (2PN/3PN conservative corrections — structure stated, coefficients by reference; tidal effects at 3PN; spin couplings), §5.5.3 (radiation-reaction terms; Burke–Thorne potential; 1.5PN/2.5PN/3.5PN dissipative orders; odd-half-integer bookkeeping), §5.6.1 (quadrupole luminosity formula restated with units; Peters $(a,e)$ results; circularization), §5.6.2 (chirp mass, chirp equation, $t_c$ — units and leading-order caveats), §5.6.3 (Isaacson flux $F = c^3\langle\dot h^{TT}_{ij}\dot h_{TT}^{ij}\rangle/16\pi G$; energy-balance link to radiation reaction), §5.7.1 (TaylorF2 phase structure through 3.5PN; $x = (\pi GMf/c^3)^{2/3}$ parameter; coefficient catalog by reference), §5.7.2 (2PN amplitude corrections; distance–inclination relevance), §5.8.1 (PPN metric $g_{00}, g_{0j}, g_{ij}$ with parameters $\gamma, \beta, \Delta_i$; GR values), §5.8.2 (full PPN catalog: $\alpha_1,\alpha_2,\alpha_3,\zeta_1$–$\zeta_4,\xi$; parameter-to-observable map; current bounds). Two worked examples (5.1 BNS chirp; 5.2 PPN light deflection/Cassini), two figure descriptions, one worked-example status note.

**Exact next scope:** Installment 14 = Part 5 §5.9–5.13 per TOC (5c allocation):
- §5.9.1 detector response $h(t) = F_+h_+ + F_\times h_\times$; LIGO/Virgo/KAGRA geometries;
- §5.9.2 SNR integral and detection threshold conventions;
- §5.10.1 event-parameter equations: chirp mass from $\dot f$, $D_L$ from $h$ amplitude, sky-localization degeneracies;
- §5.11.1 equation catalog table: all governing equations with symbols/units/validity/limits (feeds Part 13 index).

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-13 adopted standard PN/PPN conventions consistent with B56/B59/B60/B66.

**Cumulative word count (this installment):** 2,778 words per `wc -w` · **Cumulative treatise:** 55,511 words of 100,000 target (through Inst-12: 52,733 + this installment).

---
*End of PHYS-D35-Inst-13.md*
