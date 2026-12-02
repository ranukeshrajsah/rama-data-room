---
title: "PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D13-electronics/installments/PHYS-D13-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D13
department: "III — Electromagnetism and Optics"
domain_number: 13
domain_title: Electronics and Circuit Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,040 (this installment, wc -w; cumulative in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 9 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Complex numbers and phasors; ODEs and Laplace transforms;"
---
# PHYSICS DOMAIN 13 — ELECTRONICS AND CIRCUIT PHYSICS

```
DOCUMENT ID:            PHYS-D13
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          13
DOMAIN TITLE:           Electronics and Circuit Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,040 (this installment, wc -w; cumulative in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Complex numbers and phasors; ODEs and Laplace transforms;
                        Fourier analysis; probability/statistics of noise; Poisson
                        equation in 1-D; Fermi–Dirac and Boltzmann statistics;
                        basic semiconductor band theory (Part 3 established)
PRIMARY SUBJECTS:       Circuit laws and theorems; constitutive relations; semiconductor
                        transport equations; device models (diode, MOSFET, BJT); noise
                        equations; transmission-line equations; sampling/quantization;
                        lumped/distributed/network/feedback/scaling frameworks
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D04, PHYS-D11, PHYS-D12, PHYS-D15,
                        PHYS-D20, PHYS-D24, PHYS-D26, PHYS-D27, PHYS-D30, PHYS-D36,
                        PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: PDEs (Poisson, continuity); complex analysis; matrices
                        (ABCD, state-space); probability theory; distribution theory
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Kirchhoff 1845/1847; Johnson & Nyquist 1928; Nyquist sampling
                        1928; Shannon 1948; Shockley 1950; Sah 1964; Esaki 1957
SECONDARY SOURCES:      Chua–Desoer–Kuhn; Hayt; Dorf–Svoboda; Horowitz–Hill;
                        Sedra–Smith; Sze–Ng; Pierret; Taur–Ning; Tsividis;
                        Lundstrom; Pozar; Collin; Oppenheim–Schafer; Proakis;
                        Mead–Conway; Rabaey; IRDS (full list: BIBLIOGRAPHY.md)
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 7–15 incomplete; device
                        phenomenology deferred to Part 7; Dennard 1974 primary paper
                        absent from BIBLIOGRAPHY (carried flag — Part 15 backfill)
NEXT INSTALLMENT:       PHYS-D13-Inst-05.md (Part 7a: phenomena §§7.1–7.7)
```

**Installment:** 04 · **Parts covered:** Part 5 (Fundamental Laws, Principles & Equations, §§5.1–5.13) and Part 6 (Theoretical Frameworks & Models, §§6.1–6.9) · **Evidence classification:** Levels A–E applied inline.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*Parts 3–4 fixed the vocabulary and the mathematical machinery. Part 5 now archives the governing equations themselves — the closest thing electronics has to "fundamental laws." The critical distinction, made explicit throughout, is between **universal laws** (KCL and KVL, which descend directly from Maxwell's equations and conservation laws) and **constitutive relations** (Ohm's law, the capacitor and inductor laws, the diode equation, the MOSFET square law), which are *models* with domains of validity, not laws of nature. Every equation below is given with its symbols, SI units, assumptions, validity domain, and — where it is not universal — its status as a model. This distinction is the epistemic spine of the treatise: a circuit designer who treats Ohm's law as a law will fail at the first nonlinear device.*

## Contents of Part 5

| § | Title |
|---|-------|
| 5.1 | Conservation of charge → continuity equation → KCL; lumped criterion |
| 5.2 | Faraday's law → KVL; loop rule; path-independence |
| 5.3 | Constitutive relations: Ohm, capacitor, inductor, mutual inductance (models, not laws) |
| 5.4 | Maxwell boundary conditions as circuit interface |
| 5.5 | Circuit theorems: superposition, Thévenin/Norton, reciprocity, max power, substitution, compensation |
| 5.6 | Semiconductor equations: drift-diffusion, Einstein relation, Poisson |
| 5.7 | Junction law: diode equation, ideality factor, breakdown |
| 5.8 | MOS electrostatics: V_T; gradual-channel I_D equations |
| 5.9 | BJT transport: Ebers–Moll, α/β, Gummel–Poon |
| 5.10 | Noise equations: Johnson, shot, 1/f, noise figure |
| 5.11 | Transmission-line equations: Z₀, γ, Γ |
| 5.12 | Sampling theorem; quantization SNR |
| 5.13 | Equation catalog table |

## 5.1 Conservation of charge → continuity equation → KCL; lumped criterion

Charge conservation is the deepest law underlying circuit theory: ∂ρ/∂t + ∇·**J** = 0, where ρ is charge density (C/m³) and **J** current density (A/m²) [D13-B6 via D11 authority; Level A]. Integrating over a volume V bounded by surface S and applying the divergence theorem gives d/dt ∮ρ dV + ∮**J**·d**A** = 0 — the rate of charge accumulation inside equals the net current flowing in. For a node in a circuit — a region small enough that charge cannot accumulate within it at the frequencies of interest — the accumulation term vanishes and the integral statement becomes **Kirchhoff's Current Law**: Σ i_k = 0 at every node, with currents signed by direction [D13-B30, Level A]. KCL is exact within the lumped abstraction; it is not an approximation.

The **lumped approximation criterion** specifies when a physical region may be treated as a node or element: the region's linear dimension ℓ must satisfy ℓ ≪ λ = c/f (customarily ℓ < λ/10, Level B as a rule of thumb [D13-B30, D13-B37]), so that the propagation delay across the region is negligible compared with the period, and the current density must be uniform over any cross-section used to define a terminal current. When these fail — at microwave frequencies on centimeter-scale boards, or inside nanoscale devices where carrier transit matters — the integral form of charge conservation still holds but the lumped KCL does not apply directly; the field equations must be solved instead (Parts 6.1–6.2, D12). KCL's physical content is therefore conditional: it is the circuit form of a universal law, valid inside a defined approximation domain.

## 5.2 Faraday's law → KVL; loop rule; path-independence

Faraday's law, ∮**E**·d**l** = −dΦ_B/dt, relates the electric field around a closed path to the changing magnetic flux through it [D13-B6 via D11 authority; Level A]. In a lumped circuit, the electrostatic part of **E** is conservative — expressible as −∇V — so its line integral around any closed path vanishes. The only nonzero contributions come from changing magnetic flux, which in lumped elements is localized in inductors: an inductor carrying current i produces flux linkage λ = Li, and Faraday's law makes it act as an electromotive source v_L = dλ/dt = L di/dt (sign conventions set by Lenz's law, always opposing the change) [D13-B30, Level A].

Summing the potential drops around any closed loop and setting the total to zero yields **Kirchhoff's Voltage Law**: Σ v_k = 0, where each v_k is the terminal voltage of an element, with the inductor contributing its EMF as a voltage term [D13-B30, Level A]. The law's content is path-independence of electrostatic potential: because ∇×**E**_es = 0, the voltage between two nodes is a single-valued function regardless of which path connects them — this is what permits "the voltage at node A" to be a well-defined circuit variable. KVL, like KCL, is exact within lumped theory; its breakdown (distributed circuits, radiation) is the same λ/10 criterion of §5.1. Both laws are *consequences* of Maxwell's equations under the lumped reduction, not independent postulates — a fact Kirchhoff himself could not have known but which modern circuit theory (D11 → D13) makes explicit.

## 5.3 Constitutive relations: Ohm, capacitor, inductor, mutual inductance

**Constitutive relations** connect a terminal quantity pair (v, i) for a specific element. Unlike KCL/KVL, these are *models of matter and fields*, not universal laws — each has a domain of validity:

- **Ohm's law, linear form** v = Ri (or i = Gv): exact for metals at low field where carrier drift is linear in field and scattering is field-independent; approximate for semiconductors (mobility depends on field and carrier density); *fails* for diodes, transistors, and any strongly nonlinear device. Microscopic basis: i = nqAv_d with v_d = μℰ (drift velocity proportional to field) [D13-B46, Level A].
- **Ohm's law, general form** J = σℰ: the field-level statement from which v = Ri follows by integration over a uniform conductor [D13-B11 via D11; Level A].
- **Capacitor** i = C dv/dt, equivalently q = Cv: assumes a linear, nondispersive capacitance — valid when the dielectric response is instantaneous on the timescale of interest; real capacitors have series resistance and dielectric loss (modeled as parallel/series R-C) [D13-B28, Level A as model].
- **Inductor** v = L di/dt, equivalently λ = Li: assumes flux linkage proportional to current with no saturation; real magnetic cores saturate (B–H curve nonlinear) — the basis of transformer and inductor design limits [D13-B28, Level B].
- **Mutual inductance** v₁ = L₁ di₁/dt + M di₂/dt (and symmetric for coil 2): energy-consistency requires |M| ≤ √(L₁L₂) (coupling coefficient k ≤ 1), a bound derivable from requiring stored magnetic energy ≥ 0 for all current combinations [D13-B25, Level A].

The epistemic status column matters: KCL/KVL are Level A universal (within lumped theory); the relations above are Level A *as models* — universally used, but each fails outside its domain (high field, high frequency, magnetic saturation, ferroelectric/nonlinear dielectrics). Modern compact models (BSIM, PSP for MOSFETs; VBIC, HICUM for BJTs) are successive generations of refined constitutive relations, and their proliferation is the clearest evidence that no single "law" describes a real device [D13-B44, D13-B43, Level A].

## 5.4 Maxwell boundary conditions as circuit interface

At the interface between two media, Maxwell's equations impose boundary conditions that the lumped abstraction inherits. For the electric field: the **normal component of D** is discontinuous by the free surface charge, D₂⊥ − D₁⊥ = σ_free; the **tangential component of E** is continuous (E₂∥ = E₁∥) in the absence of time-varying flux through the interface [D13-B11 via D11; Level A]. For the magnetic field: **tangential H** is discontinuous by the free surface current, n×(**H**₂ − **H**₁) = **K**_free; **normal B** is continuous [Level A].

The circuit-theoretic consequences are the justification for idealization: at the surface of a good conductor at frequencies below the skin-effect regime of concern, E_tangential ≈ 0 forces the conductor's interior to be an equipotential — this is *why* a wire can be treated as a single node; the normal D jump creates the surface charge that terminates field lines on the conductor; and the tangential H jump by K_free is literally the surface current sheet that carries current along a conductor's surface at high frequency (skin effect, Part 10.3). Boundary conditions thus are the field-theoretic license for the circuit abstraction: every "terminal" is a surface where tangential E continuity and normal D discontinuity define the port's (v, i) pair. They also mark where the abstraction fails: at sharp edges (field singularities), at interfaces with comparable permittivities, and whenever displacement current across a boundary is non-negligible — conditions that reintroduce field theory into what looked like a circuit problem.

## 5.5 Circuit theorems as derived results

The theorems of circuit theory are not postulates but *derived consequences* of KCL, KVL, and linearity — provable in a few lines each, cataloged here with their derivations sketched and domains stated [D13-B25, D13-B30, Level A].

**Superposition** applies to *linear* networks only: any response equals the sum of responses to each independent source acting alone, sources of different frequencies treated separately (the basis of phasor analysis). Nonlinear elements (diodes, transistors) violate it — the reason distortion exists.

**Thévenin's theorem**: any linear one-port network containing sources and impedances is equivalent, at its terminals, to a single voltage source V_oc (the open-circuit voltage) in series with an impedance Z_th (the impedance seen looking in with all independent sources zeroed — voltage sources shorted, current sources opened). The proof constructs Z_th = v_oc/i_sc where i_sc is the short-circuit current, or by test-source injection; the affine terminal relation v = Z_th i + V_oc of §3.6 is exactly the theorem's content [D13-B25, Level A]. **Norton's theorem** is the dual: current source I_N = i_sc in parallel with Z_th = v_oc/i_sc [Level A].

**Reciprocity**: in a linear bilateral network, the transfer ratio is unchanged when source and measurement are swapped — transducer action is symmetric. It fails for nonreciprocal elements (gyroscopes, Hall-effect devices, isolators, transistors in general asymmetric use) [D13-B25, Level A as theorem / B for device exceptions].

**Maximum power transfer**: a source (V_s, Z_s) delivers maximum power to a load Z_L = Z_s* (complex conjugate); for purely resistive circuits P_max = V_s²/(4R_s) at R_L = R_s. Derivation: P = |V_s|²Re(Z_L)/|Z_s + Z_L|², maximized when Z_L = Z_s* by the arithmetic–geometric inequality [D13-B30, Level A].

**Substitution** and **compensation** theorems handle dependent sources and null measurements (Potentiometer/Wheatstone-bridge operation, Part 8.2); both are linearity corollaries [Level A].

**Worked example — Thévenin equivalent and maximum power transfer (Level A; units checked).** Circuit: a 12 V source (EMF) with internal resistance r = 2 Ω feeds a load through a node shared with a 4 Ω resistor to ground — i.e., Thevenin seen by the load is V_oc = 12·4/(2+4) = 8.0 V (voltage divider, no load current), and R_th = r∥4 Ω = (2·4)/(2+4) = 1.333 Ω. Load R_L = 1.333 Ω: I = 8.0/(1.333+1.333) = 3.0 A; P_load = I²R_L = 9.0·1.333 = 12.0 W. Check via P_max = V_oc²/(4R_th) = 64/(4·1.333) = 64/5.333 = 12.0 W ✓. Units: V²/Ω = (J/C)²/(V/A) = V·A = W ✓. At mismatch, R_L = 4 Ω: I = 8/5.333 = 1.5 A, P = 2.25·4 = 9.0 W — 75% of maximum, illustrating the flatness of the power-vs-load curve and why conjugate matching matters mainly for power-limited (RF) systems.

**Figure D13-5.1.** The Thévenin reduction: (a) the original one-port containing a source network; (b) the equivalent circuit V_th in series with Z_th, valid for *any* load connected at the port; (c) the maximum-power condition Z_L = Z_th*, where load and source resistances are equal and reactances cancel. The figure makes visible that the theorem replaces an arbitrary interior by exactly two terminal quantities — the content of "looking into" a network.

## 5.6 Semiconductor equations: drift-diffusion, Einstein relation, Poisson

Inside a semiconductor the current is carried by *two* carrier species, and the constitutive relations of §5.3 generalize to the **drift-diffusion equations** — the central equations of semiconductor device physics [D13-B47, D13-B40, Level A]:

- Electron current density: **J**_n = qμ_n n**ℰ** + qD_n ∇n
- Hole current density: **J**_p = qμ_p p**ℰ** − qD_p ∇p
- Total current: **J** = **J**_n + **J**_p

Here q = 1.602176634×10⁻¹⁹ C (exact), μ_n, μ_p are mobilities (m²/V·s), n, p carrier densities (m⁻³), D_n, D_p diffusivities (m²/s), and **ℰ** the electric field. The first term of each is **drift** (field-driven, the Ohmic mechanism of §5.3); the second is **diffusion** (density-gradient-driven, absent in metals where n is fixed by the Fermi sea but dominant in semiconductors where n varies by orders of magnitude across junctions). The minus sign for holes reflects their positive charge.

The **Einstein relation** D_n/μ_n = D_p/μ_p = k_BT/q = V_th ≈ 25.85 mV at 300 K connects diffusivity and mobility — both arise from the same underlying scattering physics, and their ratio is fixed by thermodynamics (the requirement that equilibrium — zero net current — is maintained when drift and diffusion balance) [D13-B47, Level A]. The **Poisson equation** ∇²ψ = −ρ/ε_s with ρ = q(p − n + N_D − N_A) (ionized dopants fixed) relates the electrostatic potential to the *net* charge, and the **continuity equations** ∂n/∂t = (1/q)∇·**J**_n + G_n − R_n (and dual for holes) add generation/recombination. Together — Poisson + two drift-diffusion + two continuity — form the complete classical (non-quantum, non-ballistic) description of semiconductor transport, solved numerically by device simulators (Part 6.7) and analytically under simplifying assumptions in Parts 5.7–5.9 [D13-B40, Level A].

## 5.7 Junction law: diode equation, ideality factor, breakdown

The **diode equation** (Shockley diode equation) describes current through a p–n junction under bias V applied to the depletion region [D13-B17, D13-B40, Level A]:

I = I_S (e^{qV/nk_BT} − 1) = I_S (e^{V/(nV_th)} − 1)

with saturation current I_S (A), thermal voltage V_th = k_BT/q ≈ 25.85 mV at 300 K, and **ideality factor** n (dimensionless, typically 1.0–2.0). The exponential arises from the Boltzmann statistics of minority carriers injected across the junction: forward bias lowers the barrier, injecting carriers that diffuse away and recombine; the −1 gives I ≈ −I_S under reverse bias (the tiny leakage current). I_S depends on doping, area, and temperature roughly as I_S ∝ T³e^{−E_g/k_BT} — for Si, ~10⁻¹²–10⁻¹⁴ A for a 1 mm² junction at 300 K, doubling approximately every ~10 °C [D13-B40, Level B for the T-dependence exponent].

The **ideality factor** n parameterizes departure from the ideal n = 1 derivation: n = 1 corresponds to pure diffusion current; n ≈ 2 indicates significant **recombination current** in the depletion region (the Sah–Noyce–Shockley mechanism); n > 2 signals high-injection or non-ideal effects. The general two-diode model I = I_S(e^{V/nV_th} − 1) + I_rec(e^{V/2V_th} − 1) captures both [D13-B40, Level A].

**Breakdown** at large reverse bias occurs by two mechanisms: **Zener/tunneling breakdown** (quantum tunneling across the gap, dominant below ~5–6 V in heavily doped junctions — Esaki's 1957 observation of negative differential resistance [D13-B18, Level A]) and **avalanche breakdown** (impact ionization creating carrier multiplication, dominant above ~6 V), with the multiplication factor M = 1/(1 − (V/BV)^m) commonly used; breakdown voltage BV is a design parameter, not a fundamental constant [D13-B40, Level A]. Series resistance R_s (bulk + contacts) modifies the terminal relation to I = I_S(e^{q(V−IR_s)/nkT} − 1), important at high currents [Level A]. Junction capacitance — depletion C_j = ε_sA/W(V) plus diffusion C_d = τ_F dI/dV — was defined in §3.9/§3.4 and limits switching speed [Level A].

## 5.8 MOS electrostatics: threshold voltage; gradual-channel I_D equations

The MOS capacitor electrostatics (Sah 1964 [D13-B24]; Tsividis [D13-B45]; Taur–Ning [D13-B44]) determine the **threshold voltage** at which the semiconductor surface inverts from p-type to n-type:

V_T = V_FB + 2φ_F + √(2ε_s qN_A·2φ_F)/C_ox

where V_FB is the flat-band voltage (work-function difference plus oxide charge), φ_F = (k_BT/q)ln(N_A/n_i) the Fermi potential, ε_s the semiconductor permittivity, N_A the substrate doping, and C_ox = ε_ox/t_ox the oxide capacitance per unit area [D13-B24, D13-B45, Level A]. Each term has physical content: V_FB aligns bands; 2φ_F is the surface potential at strong inversion; the square-root term is the depletion-region charge that must be supplied through the gate. V_T typically 0.2–0.7 V for modern CMOS; it is the single most important device parameter for digital design (Part 3.10, §7.20).

Above threshold, the **gradual-channel approximation** (channel potential varies slowly along the channel compared with perpendicular to the gate — valid for long channels L ≫ depletion width) yields the current equations [D13-B24, D13-B45, Level A]:

- **Linear/triode region** (V_DS < V_GS − V_T): I_D = μ_n C_ox (W/L) [(V_GS − V_T)V_DS − V_DS²/2]
- **Saturation region** (V_DS ≥ V_GS − V_T): I_D = (μ_n/2) C_ox (W/L) (V_GS − V_T)² (1 + λV_DS)

with μ_n electron mobility, W/L the aspect ratio, and λ the channel-length-modulation parameter accounting for the output conductance in saturation. The square-law saturation form — I_D ∝ (V_GS − V_T)² — is the ideal long-channel result; real devices deviate through velocity saturation (I_D ≈ W C_ox v_sat(V_GS − V_T), linear in overdrive), short-channel effects (DIBL, threshold roll-off — Part 7.15), and quantum confinement in ultra-thin bodies [D13-B44, D13-B43, Level A for square law / B for corrections]. Subthreshold conduction I_D ∝ e^{V_GS/nV_th} below V_T sets leakage and is exponentially sensitive to V_T variation — the basis of static power limits in scaling (Part 6.8).

## 5.9 BJT transport: Ebers–Moll, α/β, Gummel–Poon

The bipolar junction transistor is two coupled pn junctions (emitter–base and collector–base). The **Ebers–Moll model** (transport version) writes the terminal currents as [D13-B16, D13-B40, Level A]:

I_C = I_S (e^{qV_BE/kT} − e^{qV_BC/kT}) − (I_S/α_R)(e^{qV_BC/kT} − 1)
I_E = I_S (e^{qV_BE/kT} − e^{qV_BC/kT})/α_F − I_S(e^{qV_BC/kT} − 1)

where V_BE, V_BC are the junction biases, I_S the saturation current, and α_F, α_R the forward and reverse common-base current gains (α_F ≈ 0.98–0.999). In the **forward-active region** (V_BE forward, V_BC reverse — the normal amplifying mode), the exponential terms simplify: I_C ≈ I_S e^{qV_BE/kT} = β_F I_B with β_F = α_F/(1−α_F) the common-emitter gain, typically 50–300 for Si BJTs. The physical content: emitter injects electrons into the base; most diffuse across to the collector depletion region (α_F fraction collected); a small fraction recombines in the base, requiring base current I_B = I_C/β_F. The model's assumptions — uniform base, low injection, quasi-neutral base — define its validity domain; departures produce the **Early effect** (I_C rises with V_CB through base-width modulation) and high-injection rolloff [D13-B40, Level A].

The **Gummel–Poon model** extends Ebers–Moll with charge-control: stored base charge Q_B as the state variable, making capacitances (diffusion + junction) and transit-time effects explicit — the standard compact model for circuit simulation [D13-B40, D13-B43, Level A]. Heterojunction BJTs (III–V materials) modify I_S exponentially through the barrier height — the basis of HBT speed records [Level B; device detail Part 7.16].

## 5.10 Noise equations: Johnson, shot, 1/f, noise figure

Noise — random fluctuations superimposed on signal — has three canonical sources, each with a defining spectral density [D13-B11, D13-B12, D13-B30, Level A]:

- **Johnson–Nyquist thermal noise**: equilibrium fluctuations of carriers in any resistive element give voltage noise S_v(f) = 4k_BTR (V²/Hz, one-sided) and current noise S_i(f) = 4k_BTG for conductance G = 1/R, flat (white) in frequency up to ~THz where quantum corrections (hf ≪ k_BT fails) appear. Available noise power in bandwidth B is k_BTB — independent of resistance, the deep content of the formula [D13-B11, D13-B12, Level A].
- **Shot noise**: discrete charge carriers crossing a barrier produce Poisson statistics: S_i = 2qI (A²/Hz), again white, arising in pn junctions (both diffusion and generation-recombination components), vacuum tubes, and photodiodes. It is suppressed below the Schottky limit in quantum-coherent devices (Part 10.7) [D13-B18 via B30; Level A].
- **1/f (flicker) noise**: S_v ∝ K/f (or S_i ∝ K'/f), dominant at low frequencies in all real devices and materials; microscopic origin still debated (trapping/detrapping, mobility fluctuations) — empirical Hooge relation S_v/V² ∝ α_H/(Nf) with α_H ≈ 10⁻³–10⁻⁷ material-dependent [Level C/D for microscopic theory; Level A for the empirical law].

**Noise figure** F = SNR_in/SNR_out ≥ 1 (often expressed as noise factor NF = 10log₁₀F dB) measures degradation through a two-port; **Friis' formula** for cascaded stages F_total = F₁ + (F₂−1)/G₁ + (F₃−1)/(G₁G₂) + … shows the first stage dominates — the reason low-noise front-ends matter [D13-B30, Level A]. Shot-noise-limited amplifiers approach quantum limits (Part 10.7); thermal noise sets the k_BTB floor for all passive systems [Level A].

## 5.11 Transmission-line equations: Z₀, γ, Γ

For a uniform line with distributed series impedance z (Ω/m) and shunt admittance y (S/m) per unit length, the telegrapher's equations (Part 4.9) yield wave solutions with two defining quantities [D13-B37, D13-B38, Level A]:

- **Characteristic impedance** Z₀ = √(z/y) (Ω): the ratio of voltage to current in a single traveling wave; for a low-loss line Z₀ ≈ √(L'/C') (independent of R', G' to first order).
- **Propagation constant** γ = √(zy) = α + jβ (1/m): α the attenuation (Np/m) and β the phase constant (rad/m), with phase velocity v_p = ω/β and wavelength λ = 2π/β.
- **Reflection coefficient** at a load Z_L: Γ = (Z_L − Z₀)/(Z_L + Z₀), |Γ| ≤ 1 for passive loads; VSWR = (1+|Γ|)/(1−|Γ|) measures standing-wave severity; return loss = −20log₁₀|Γ| dB.

The input impedance of a line of length ℓ terminated in Z_L is Z_in = Z₀(Z_L + Z₀tanh γℓ)/(Z₀ + Z_L tanh γℓ), reducing to Z₀ for matched load (Z_L = Z₀, Γ = 0) and to Z₀²/Z_L for a quarter-wave section — the quarter-wave transformer and matching-stub applications of Part 7.6 [D13-B37, Level A]. These equations mark the boundary where lumped theory ends: when ℓ ≳ λ/10 the distributed description of §6.2 replaces the lumped one [Level A].

## 5.12 Sampling theorem; quantization SNR

The **Nyquist–Shannon sampling theorem** [D13-B13, D13-B51, Level A]: a signal bandlimited to f_max can be reconstructed *exactly* from samples taken at rate f_s ≥ 2f_max (the Nyquist rate), provided sampling is uniform and the reconstruction uses an ideal low-pass (sinc) interpolator. Conditions matter: "bandlimited" is an idealization (no physical signal is truly bandlimited — finite duration implies infinite bandwidth by Fourier duality), aliasing folds out-of-band energy into band (motivation for anti-alias filters), and practical reconstruction is approximate. The theorem is an information-theoretic result, not merely a circuit rule — Shannon's 1948 generalization connects sampling to channel capacity [D13-B14, Level A].

**Quantization** converts samples to N-bit codes: a uniform quantizer with step Δ over range FS has quantization noise approximately uniform on [−Δ/2, Δ/2], variance Δ²/12; for a full-scale sine wave the signal-to-quantization-noise ratio is SNR = 6.02N + 1.76 dB [D13-B51, Level A]. The 6.02 coefficient is 20log₁₀2 — each additional bit doubles resolution and adds ~6 dB. Real ADCs add thermal noise, distortion, and nonlinearity; the ideal formula is the ceiling, not the specification [Level B]. Worked example: a 1.0 V_rms full-scale sine digitized to N = 12 bits gives SNR = 6.02·12 + 1.76 = 74.0 dB — matching typical 12-bit ADC performance within ~1 dB, confirming the quantization-noise-limited regime dominates only when thermal noise is below Δ/√12 ≈ 70 µV rms for Δ = FS/2^N with FS = 2.83 V_p-p... (full calculation in Part 7.22).

## 5.13 Equation catalog table

Table D13-5.1 catalogs the principal equations of Parts 5–7 with symbols, units, and validity domains; it is the quick-reference index of the treatise's mathematical content.

| Equation | Name | Symbols (units) | Validity domain |
|---|---|---|---|
| Σi_k = 0 | KCL | i (A) | Lumped nodes, ℓ ≪ λ/10 |
| Σv_k = 0 | KVL | v (V) | Lumped loops; inductor EMF included |
| **J** = q(nμ_n + pμ_p)**ℰ** + q(D_n∇n − D_p∇p) | Drift-diffusion | J (A/m²), μ (m²/V·s), D (m²/s) | Nondegenerate semiconductor, drift-diffusion regime |
| D/μ = k_BT/q | Einstein relation | V_th (V) ≈ 25.85 mV @300K | Thermal equilibrium statistics |
| ∇²ψ = −ρ/ε_s | Poisson | ψ (V), ρ (C/m³) | Electrostatics in semiconductor |
| I = I_S(e^{V/nV_th} − 1) | Diode law | I (A), I_S (A), n (–) | pn junction, low injection |
| V_T = V_FB + 2φ_F + √(2ε_s qN_A·2φ_F)/C_ox | MOS threshold | V (V), C_ox (F/m²) | Long-channel MOS electrostatics |
| I_D = μC_ox(W/L)[(V_GS−V_T)V_DS − V_DS²/2] | MOS linear | I (A) | V_DS < V_GS−V_T, gradual channel |
| I_D = ½μC_ox(W/L)(V_GS−V_T)² | MOS saturation | I (A) | V_DS ≥ V_GS−V_T, long channel |
| I_C = β_F I_B | BJT forward-active | β (–), typical 50–300 | Ebers–Moll, low injection |
| S_v = 4k_BTR | Johnson noise | V²/Hz | Thermal equilibrium, classical limit hf ≪ k_BT |
| S_i = 2qI | Shot noise | A²/Hz | Poisson carrier statistics |
| F = SNR_in/SNR_out | Noise figure | – | Two-port, available-power convention |
| Z₀ = √(z/y) | Line impedance | Ω | Uniform transmission line |
| γ = α + jβ = √(zy) | Propagation constant | 1/m | Uniform transmission line |
| Γ = (Z_L−Z₀)/(Z_L+Z₀) | Reflection coeff. | – | Single-mode line termination |
| SNR = 6.02N + 1.76 dB | Quantization | N bits | Ideal uniform quantizer, full-scale sine |
| f_s ≥ 2f_max | Sampling theorem | Hz | Bandlimited signal, ideal reconstruction |

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS

*Part 5 cataloged the equations; Part 6 examines the *frameworks* — the structured systems of approximation, abstraction, and modeling — within which those equations are derived, applied, and extended. A framework here means a coherent set of assumptions plus the mathematical machinery they license: the lumped approximation licenses KCL/KVL; the transmission-line framework licenses wave solutions on a 1-D structure; the compact-model hierarchy licenses circuit simulation. Understanding frameworks is what separates using equations from understanding why they work — and why they fail.*

## Contents of Part 6

| § | Title |
|---|-------|
| 6.1 | Lumped-parameter approximation: derivation, validity criteria, breakdown |
| 6.2 | Distributed-parameter framework: transmission lines → waveguides |
| 6.3 | Network theory frameworks: Z/Y/ABCD/S parameters |
| 6.4 | Feedback theory framework: return ratio, margins, loop gain |
| 6.5 | Semiconductor transport frameworks: drift-diffusion, thermionic, ballistic |
| 6.6 | Device physics models hierarchy: ideal → real → compact models |
| 6.7 | Circuit simulation frameworks: MNA, companion models, Newton–Raphson, SPICE |
| 6.8 | Scaling frameworks: Dennard scaling, breakdown walls, ITRS/IRDS |
| 6.9 | Unified framing: electronics as energy-information transducer |

## 6.1 Lumped-parameter approximation: derivation, validity criteria, breakdown

The lumped framework is the deepest approximation in electronics — the reduction of Maxwell's field theory to algebraic terminal relations. Its derivation proceeds by asking when the field equations inside a region collapse to KCL/KVL [D13-B25, Level A]:

Inside a source-free region, Maxwell's equations give ∇·**D** = 0 and ∇×**H** = ∂**D**/∂t. If the region's size ℓ satisfies ℓ ≪ λ = c/f, the displacement-current term is negligible (∂**D**/∂t ~ ωεE ≪ conduction currents), ∇×**H** ≈ **J**, and ∇×**E** ≈ 0 — the electrostatic limit. Then **E** = −∇V is single-valued, currents entering a surface equal currents leaving (integral of ∇·**J** = 0), and KCL/KVL follow exactly. The voltage between two points becomes path-independent *because* ∇×**E** ≈ 0 — the same condition that makes "the voltage at a node" meaningful.

**Validity criteria** (quantitative): (i) size ℓ < λ/10 at the highest frequency of interest — at 1 GHz (λ ≈ 30 cm in free space, ~20 cm in FR4) components must be < ~2 cm; at 10 GHz, < ~2 mm; (ii) internal propagation delay τ = ℓ/v_p ≪ period T = 1/f; (iii) current uniform across terminals (no skin/proximity concentration below the skin-depth limit δ = √(2/ωμσ), which for copper is ~66 mm at 1 kHz but ~2 µm at 1 GHz — skin effect can violate criterion (iii) even when (i) holds); (iv) no significant radiation (structure small compared to λ is a poor antenna). Parasitic capacitance/inductance — the residual fields the approximation cannot eliminate — set the *accuracy* of the model even when it is valid [D13-B37, D13-B28, Level A/B for criterion values].

**Breakdown** occurs progressively: first as parasitic corrections (still lumped, but with stray L and C), then as distributed behavior (§6.2) when ℓ ~ λ/10, then as full waveguide/modal behavior (§6.2) when ℓ ~ λ. The transition is not sharp — a 5 cm trace at 1 GHz is marginally lumped; at 10 GHz it is a transmission line. This is why "lumped" is a *framework choice*, not a material property: the same physical object is a resistor at DC, a transmission line at GHz, and a waveguide or antenna at THz.

## 6.2 Distributed-parameter framework: transmission lines → waveguides

When criterion (i) fails, the framework changes: instead of terminal (v, i) pairs, the state variables become fields or per-unit-length quantities that vary along a coordinate. The **transmission-line framework** (1-D fields) replaces KVL/KCL with the telegrapher's partial differential equations — voltage and current become functions v(z, t), i(z, t) satisfying coupled PDEs whose solutions are traveling waves with Z₀, γ of §5.11 [D13-B37, Level A]. A transmission line is still "circuit-like" — it has terminal behavior describable by Z-parameters or S-parameters — but its interior is a field region; the transition from lumped to distributed is the first step up the field hierarchy of Figure D13-1.

At higher frequencies or in confined geometries, even the 1-D description fails: **waveguides** support TE/TM modes whose fields satisfy 2-D Helmholtz equations with boundary conditions at the walls (Bessel functions for circular guides, trigonometric for rectangular — statement level; derivation → D12). The modal framework quantizes the allowed field patterns: each mode has a cutoff frequency ω_c below which it cannot propagate, and only a discrete set of modes carry power — the field-theoretic origin of waveguide behavior and, ultimately, of optical fiber (D14) and integrated photonics (D15). The progression lumped → distributed → modal is the central organizing axis of high-frequency electronics, and each step is a *change of framework*, not merely a refinement: variables, state space, and solution methods all change [D13-B38, Level A].

## 6.3 Network theory frameworks: Z/Y/ABCD/S parameters

Network theory is the abstraction layer between device equations and system behavior: any linear multiport is characterized by a parameter matrix relating port variables. Six standard sets exist because different measurement contexts make different variables convenient [D13-B25, D13-B37, Level A]:

- **Impedance parameters** Z: V = ZI — natural for series connections and low-frequency measurement; requires independent current excitation.
- **Admittance parameters** Y = Z⁻¹: I = YV — natural for parallel connections; requires independent voltage excitation.
- **Hybrid h-parameters**: mixed (V₁ = h₁₁I₁ + h₁₂V₂; I₂ = h₂₁I₁ + h₂₂V₂) — the natural choice for transistor characterization, where input is current-driven and output voltage-measured.
- **Transmission ABCD parameters**: [V₁; I₁] = [A B; C D][V₂; I₂] — cascade connection is matrix multiplication; the workhorse of cascade design (amplifiers, matching networks, line sections).
- **Scattering S-parameters**: b = Sa, where a, b are traveling-wave amplitudes — the only practical characterization at microwave frequencies where direct V/I measurement is impossible (standing waves on measurement lines); S₁₁ is reflection, S₂₁ transmission. S-parameters also handle nonreciprocal and active devices uniformly.

**Figure D13-6.1.** The framework hierarchy of electronics, after Figure D13-1: fields (D11/D12) → distributed 1-D (transmission lines) → network abstraction (Z/Y/ABCD/S) → device physics (drift-diffusion, compact models) → circuit simulation (MNA/SPICE) → system (blocks, floorplan). Each arrow is a change of state variables and approximation; no level is "more correct" — each is correct within its domain and interfaces with neighbors through well-defined transformations (e.g., Z↔S conversion formulas, device I–V → Y-parameters).

The choice among frameworks is dictated by the physics: at DC and low frequency, Z/Y/h suffice; at RF, S-parameters are mandatory; for cascade design, ABCD; for transistor datasheets, h or y. The frameworks are *equivalent* for linear networks (convertible by algebra) but *practically distinct* — this is a recurring theme: mathematical equivalence does not imply practical interchangeability.

## 6.4 Feedback theory framework: return ratio, margins, loop gain

Feedback — returning a portion of output to the input — is the framework that makes stable amplifiers, oscillators, and control systems possible. The core quantities [D13-B26, Level A; control-theory proofs → D02/D49]:

- **Loop gain** T(s) = the gain around the feedback loop (product of forward and feedback-path gains, with sign). For a feedback amplifier with open-loop gain A and feedback factor β, closed-loop gain A_f = A/(1 + Aβ); the quantity Aβ = T is the loop gain.
- **Return ratio** (Bode): a generalization measuring the effect of a single element's deviation from its nominal value — more robust than loop gain for multi-loop and active-feedback circuits.
- **Stability margins**: phase margin (how far the loop phase is from −180° at unity-gain frequency) and gain margin (how far gain is from 0 dB at the phase-crossover frequency). Positive margins (typically > 45° phase, > 6–10 dB gain) ensure stability; the exact criteria are Nyquist/Bode theorems (statement level here; proofs → D02/D49).
- **Feedback effects**: negative feedback trades gain for bandwidth (gain-bandwidth product approximately constant), reduces distortion and sensitivity to parameter variation, sets input/output impedances; positive feedback enables oscillation when T = −1 (Barkhausen criterion) [Level A].

The framework's power is that stability, bandwidth, and precision become *designable* properties — properties of the loop, not accidents of components. Its limits: feedback cannot create gain from nothing (stability requires sufficient phase margin, which consumes bandwidth); it amplifies its own noise; and nonlinear feedback (limit cycles, chaos) requires describing-function or simulation methods beyond linear theory [D13-B49, Level B/D].

## 6.5 Semiconductor transport frameworks: drift-diffusion, thermionic, ballistic

Semiconductor transport has a hierarchy of frameworks ordered by how quantum and ballistic the carriers are [D13-B47, Level A]:

- **Drift-diffusion (hydrodynamic)**: the framework of §5.6 — carriers described by density n, p and drift/diffusion currents; valid when the carrier mean free path λ_mfp ≪ device dimensions (many scattering events per transit). This is the workhorse of all compact models and most device physics; it fails in short-channel devices where carriers traverse ballistically.
- **Thermionic emission**: for metal–semiconductor (Schottky) junctions and heterojunction barriers, carriers with sufficient energy surmount the barrier; current I = I_S(e^{qV/kT} − 1) with I_S ∝ T²e^{−φ_B/kT} (Richardson emission). Valid when transport to the barrier is diffusive but emission over it is the rate-limiting step [D13-B40, Level A].
- **Ballistic / quantum transport**: when device dimensions ≲ λ_mfp (~10–100 nm in Si at room temperature), carriers traverse without scattering; transport is governed by quantum transmission probabilities (Landauer formalism, T = G₀ΣT_n with conductance quantum G₀ = 2e²/h ≈ 7.75×10⁻⁵ S). This is the regime of nanowire FETs, tunnel FETs, and ultimately molecular electronics → D30. The framework hierarchy is a *physics* hierarchy: each level corresponds to a different dominant length scale (scattering length, barrier width, channel length) [D13-B47, Level A/B].

## 6.6 Device physics models hierarchy: ideal → real → compact

Device models exist in generations, each adding physics the previous omitted [D13-B40, D13-B43, Level A]:

**Diode**: ideal Shockley (§5.7) → + series resistance R_s (high-current droop) → + recombination current (n = 2 term) → + breakdown model (avalanche multiplication or Zener) → + junction/diffusion capacitances (dynamic behavior) → + temperature dependence (I_S(T), V_T(T) ≈ −2 mV/°C for Si) → compact models (SPICE diode level 1–5) adding high-injection, tunneling, and geometry effects.

**MOSFET**: square-law gradual channel (§5.8) → + channel-length modulation λ → + body effect (V_T dependence on source–body bias) → + subthreshold conduction → + velocity saturation (I_D linear in overdrive) → + short-channel effects (DIBL, threshold roll-off, velocity overshoot) → + quantum confinement (thin-body, FinFET, GAA) → compact models (BSIM4/BSIM-CMG, PSP) with hundreds of parameters extracted from measurement [D13-B44, D13-B45, Level A for ideal / B for advanced].

**BJT**: Ebers–Moll (§5.9) → + Early effect → + base resistance and high-injection → + Gummel–Poon charge control → compact models (VBIC, HICUM, Mextram) adding parasitics, self-heating, and substrate effects [D13-B40, Level A].

The hierarchy illustrates a general principle: every device model is a *truncated* physical theory, and the truncation is chosen for the operating regime of interest. The "real" device is the asymptote the hierarchy approaches but never reaches — which is why compact models must be re-validated for each new technology node [Level A].

## 6.7 Circuit simulation frameworks: MNA, companion models, Newton–Raphson, SPICE

Circuit simulation is the framework that makes nonlinear circuit analysis tractable: it converts the device's nonlinear constitutive relations into a solvable algebraic system at each time point [D13-B43, D13-B42, Level A]:

- **Modified Nodal Analysis (MNA)**: extends nodal analysis by adding branch currents for voltage sources and inductors as unknowns, producing a sparse linear system G·v = i for linear circuits — the matrix form exploited by all SPICE-class simulators.
- **Companion models**: nonlinear elements (diodes, transistors) are linearized at each operating point — each nonlinear device becomes a linear one-port (conductance g = dI/dV plus current source I_eq = I − gV) valid locally. Time-varying elements (capacitors, inductors) are replaced by their trapezoidal/Norton equivalents over each time step — converting the ODE system into a sequence of linear solves.
- **Newton–Raphson iteration**: the nonlinear system F(v) = 0 is solved iteratively by v_{n+1} = v_n − J⁻¹F(v_n), where J is the Jacobian (the conductance matrix of the companion models). Convergence requires a good initial guess and fails or oscillates for strongly nonlinear circuits, discontinuities (switching), or poor conditioning — the known limitations flagged in Part 3.
- **SPICE-class solvers**: the industry-standard implementation (Berkeley SPICE → commercial variants) combining DC operating point, transient (with companion models + LTE timestep control), AC small-signal, and noise analyses. Its accuracy is limited by model fidelity (§6.6), parasitic extraction, and numerical tolerances — simulation is a *model of a model*, and discrepancies with measurement are themselves diagnostic information [D13-B42, Level A].

## 6.8 Scaling frameworks: Dennard scaling, breakdown walls, ITRS/IRDS

**Dennard scaling** (1974 — *note: the primary paper is not in plan/BIBLIOGRAPHY.md; this is a carried flag for Part 15 backfill; the scaling relations themselves are documented in Mead–Conway [D13-B23] and Rabaey [D13-B32]*) states that if device dimensions shrink by factor κ while voltages, doping, and oxide thickness scale correspondingly, then electric fields, carrier velocities, and power density remain constant — so power per unit area stays fixed while transistor count per chip grows. The scaling relations: V_dd ∝ 1/κ, L ∝ 1/κ, t_ox ∝ 1/κ, N ∝ κ, and transit time τ ∝ 1/κ → clock frequency ∝ κ [Level A as historical framework].

**Breakdown of scaling** — the framework's failure modes are as instructive as its success [D13-B32, D13-B56, Level A]:

- **Power wall**: Dennard scaling held power *density* constant, but total chip power still grew with area and frequency; at ~100 W/cm² cooling became the limit → multicore era.
- **Leakage wall**: threshold voltage cannot scale below ~0.3–0.5 V without exponential subthreshold leakage (I_leak ∝ e^{−V_T/nV_th}); static power began dominating ~2005 → power gating, FinFET.
- **Interconnect wall**: wire resistance and capacitance do not scale as favorably as transistors; RC delay of interconnects surpassed gate delay ~2003 → repeaters, low-k dielectrics, 3-D integration.
- **Velocity saturation / short-channel**: carriers reach v_sat before fields scale up; electrostatic control degrades → FinFET (2011), GAA nanosheets (2022+).
- **Tunneling wall**: gate oxide thinning hit direct tunneling at ~1 nm → high-k dielectrics (HKMG, 2007).

The **ITRS → IRDS** (International Technology Roadmap for Semiconductors → International Roadmap for Devices and Systems) is the industry framework that tracks these limits and projects future nodes — a *roadmap*, not a law: it documents what physics permits, not what is guaranteed [D13-B56, Level B/C as predictive]. Post-Dennard era "more than Moore" — domain-specific accelerators, 3-D stacking, advanced packaging — is the current scaling framework [Level A].

## 6.9 Unified framing: electronics as energy-information transducer

The deepest framework unifying Parts 5–6 is the view of electronics as an **energy-information transducer**: every electronic function converts energy in one form to another while processing information encoded in that energy [Level B as synthesis]:

- **Amplifiers** trade DC power for signal gain (energy → amplified information-bearing energy), bounded by stability (§6.4), linearity, and noise figure (§5.10).
- **Logic gates** dissipate energy to erase/restore information-bearing states; the **Landauer limit** k_BT ln 2 ≈ 2.85×10⁻²¹ J per bit erased at 300 K is the thermodynamic floor for irreversible computation — approached only by reversible/adiabatic schemes and quantum devices → D24 [Level A as limit / D as practical relevance].
- **ADCs/DACs** transduce between analog energy and digital information; their figures of merit (SNR, ENOB, sampling rate) are the information-theoretic metrics of §5.12.
- **Power electronics** transduce energy with minimal information processing — efficiency (not gain or bandwidth) is the figure of merit, limited by switching losses and magnetic core losses (Part 7.21).
- **Memory** stores information as metastable energy states; retention vs write-energy vs speed is the fundamental trade-off (Part 7.20).

The unified framing reveals the fundamental trade-offs that govern all electronics: **gain vs stability vs bandwidth** (feedback), **speed vs power vs leakage** (scaling), **resolution vs speed vs power** (data conversion), **efficiency vs size vs cost** (power conversion). No device escapes these trade-offs — they are the physics of information processing, and understanding them as *constraints* rather than *limitations* is the mature perspective on the discipline [Level B].

---

*Installment 4 ends Parts 5 and 6 (complete through §6.9). Installment 5 begins Part 7a — Physical Phenomena & Mechanisms, lumped circuits and transmission (§§7.1–7.7), per plan/TOC_AND_ALLOCATION.md.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Applied & Engineering Physics
CURRENT DOMAIN:        13 — Electronics and Circuit Physics
CURRENT DOCUMENT ID:   PHYS-D13
CURRENT PART:          5–6 (COMPLETE — §§5.1–5.13 and §§6.1–6.9)
CURRENT CHAPTER:       Parts 1–6 complete; Parts 7–15 pending
COMPLETED SECTIONS:    Part 5 complete (§§5.1–5.13): conservation of charge →
                       continuity → KCL + lumped criterion; Faraday → KVL +
                       path-independence; constitutive relations flagged as
                       models not laws (Ohm linear/general, C, L, M with k≤1);
                       Maxwell boundary conditions as circuit interface;
                       circuit theorems (superposition, Thévenin/Norton,
                       reciprocity, max power transfer, substitution,
                       compensation) + worked Thévenin/max-power example
                       (8.0 V, 1.333 Ω, 12.0 W) + Figure D13-5.1;
                       semiconductor equations (drift-diffusion J_n/J_p,
                       Einstein relation D/μ = kT/q, Poisson, continuity);
                       diode equation + ideality factor + breakdown
                       (Zener/avalanche); MOS electrostatics V_T +
                       gradual-channel I_D (linear/saturation); BJT
                       Ebers–Moll + α/β + Gummel–Poon; noise equations
                       (4kTR, 2qI, 1/f, F, Friis); transmission-line
                       equations (Z₀, γ, Γ, VSWR); sampling theorem +
                       quantization SNR 6.02N+1.76 dB; equation catalog
                       table (Table D13-5.1, 16 equations). Part 6 complete
                       (§§6.1–6.9): lumped-parameter derivation + validity
                       criteria + breakdown; distributed framework
                       (transmission lines → waveguides); network theory
                       (Z/Y/h/ABCD/S parameters) + Figure D13-6.1;
                       feedback framework (return ratio, margins, loop gain);
                       semiconductor transport hierarchy (drift-diffusion →
                       thermionic → ballistic); device model hierarchy
                       (ideal → real → compact for diode/MOSFET/BJT);
                       circuit simulation (MNA, companion models,
                       Newton–Raphson, SPICE-class); scaling frameworks
                       (Dennard + breakdown walls + ITRS/IRDS); unified
                       energy-information transducer framing (Landauer
                       limit statement level → D24)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7a (Phenomena lumped/transmission, §§7.1–7.7,
                       ~8,000 w); Part 7b (noise + semiconductor devices,
                       §§7.8–7.16, ~8,000 w); Part 7c (analog/digital/power/
                       signals/radio/displays, §§7.17–7.24, ~8,000 w);
                       Parts 8–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~28,002 cumulative of 75,000 target (~37.3%)
                       (Inst-01 4,050 + Inst-02 7,626 + Inst-03 8,286 +
                       Inst-04 8,040 — wc -w verified)
SOURCES CONSULTED:     RECONNAISSANCE.md; TOC_AND_ALLOCATION.md; BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md §§5–7; STANDARDS_ADDENDUM.md;
                       Inst-03 continuity record; primary anchors: Kirchhoff
                       1845/1847 [B4,B5], Johnson 1928 [B11], Nyquist 1928
                       [B12,B13], Shannon 1948 [B14], Shockley et al. 1949/1950
                       [B16,B17], Esaki 1957 [B18], Kahng–Atalla 1960 [B19],
                       Sah 1964 [B24], CODATA 2022 [B57]; textbooks: Chua–Desoer-
                       Kuhn [B25], Hayt [B26], Dorf–Svoboda [B28], Agarwal–Lang
                       [B29], Horowitz–Hill [B30], Sedra–Smith [B31], Rabaey
                       [B32], Razavi [B33,B34], Pozar [B37], Collin [B38],
                       Montgomery–Dicke–Purcell [B39], Sze–Ng [B40], Pierret
                       [B41], Streetman [B42], Muller–Kamins [B43],
                       Taur–Ning [B44], Tsividis [B45], Kittel [B46],
                       Lundstrom [B47,B48], Oppenheim–Schafer [B51],
                       Proakis [B52], Mead–Conway [B23], IRDS [B56]
EQUATIONS DOCUMENTED:  continuity ∂ρ/∂t + ∇·J = 0 → KCL Σi_k = 0;
                       Faraday ∮E·dl = −dΦ/dt → KVL Σv_k = 0; lumped
                       criterion ℓ < λ/10; constitutive relations (Ohm
                       v=Ri/J=σℰ, i=Cdv/dt, v=Ldi/dt, mutual M with k≤1)
                       flagged as models; boundary conditions (D_n jump,
                       E_t continuous, H_t jump by K, B_n continuous);
                       superposition/Thévenin/Norton/reciprocity/max power/
                       substitution/compensation + worked example
                       (V_oc=8.0V, R_th=1.333Ω, P_max=12.0W); drift-diffusion
                       J_n = qμ_n nℰ + qD_n∇n, J_p = qμ_p pℰ − qD_p∇p;
                       Einstein D/μ = k_BT/q = V_th ≈ 25.85 mV; Poisson
                       ∇²ψ = −ρ/ε_s with ρ = q(p−n+N_D−N_A); continuity eqs.
                       for n,p; diode I = I_S(e^{V/nV_th}−1) + breakdown
                       mechanisms; MOS V_T formula + I_D linear/saturation;
                       BJT Ebers–Moll + β_F = α_F/(1−α_F) + Gummel–Poon;
                       noise S_v = 4k_BTR, S_i = 2qI, 1/f ∝ K/f, F = SNR ratio,
                       Friis cascade; transmission line Z₀ = √(z/y),
                       γ = √(zy) = α+jβ, Γ = (Z_L−Z₀)/(Z_L+Z₀), VSWR,
                       Z_in transmission-line formula; sampling f_s ≥ 2f_max,
                       quantization SNR = 6.02N+1.76 dB; equation catalog
                       Table D13-5.1
IMPORTANT CONCEPTS ESTABLISHED: KCL/KVL as derived (not postulated) from
                       Maxwell; constitutive relations as models with domains;
                       Maxwell boundary conditions as circuit interface;
                       circuit theorems as linearity corollaries; drift-
                       diffusion vs drift-only transport; ideality factor;
                       breakdown mechanisms; V_T derivation terms; gradual-
                       channel approximation; Ebers–Moll transport model;
                       α_F/β_F relation; noise figure/Friis; transmission-
                       line Z₀/γ/Γ; sampling theorem conditions; quantization
                       SNR; lumped approximation derivation + validity +
                       breakdown; distributed/modal framework transition;
                       Z/Y/h/ABCD/S parameter frameworks; feedback return
                       ratio + margins; transport framework hierarchy;
                       device model generation hierarchy; MNA + companion
                       models + Newton–Raphson + SPICE; Dennard scaling
                       + breakdown walls + ITRS/IRDS; energy-information
                       transducer framing + Landauer limit
CROSS-REFERENCES CREATED: D11 (Maxwell boundary conditions authority,
                       ∇×E ≈ 0 derivation), D12 (waveguide modes, Bessel,
                       separation of variables), D02/D49 (stability proofs,
                       control theory, chaos), D04 (dimensional analysis of
                       scaling), D24 (Landauer limit, quantum noise),
                       D27/D30 (band theory, ballistic transport, HBT/HEMT),
                       D42 (SPICE internals, numerical methods), D43
                       (power electronics applications), D14/D15
                       (waveguide→fiber→photonic boundary)
UNRESOLVED RESEARCH QUESTIONS: 1/f noise microscopic theory (carried,
                       Level C/D); compact-model parameter extraction
                       methodology (Level B); quantum transport beyond
                       Landauer (D30 boundary); ultimate scaling limits
                       post-GAA (Level D)
KNOWN ERRORS REQUIRING REVIEW: carried from Inst-03 — Inst-01 used
                       provisional §2.5/§2.6 numbering; TOC word estimates
                       remain optimistic (Inst-01 4,050 vs ~8,000;
                       Inst-02 ~7,626 vs ~9,000; Inst-03 ~8,286 vs ~10,500;
                       Inst-04 8,040 vs ~12,500 planned). Dennard 1974
                       primary paper confirmed absent from BIBLIOGRAPHY
                       (flagged in §6.8; Part 15 backfill required).
                       Quantization worked example in §5.12 is abbreviated
                       (full calculation deferred to §7.22 — flagged inline).
EXACT NEXT GENERATION TASK: Write PHYS-D13-Inst-05.md — Part 7a
                       (Physical Phenomena & Mechanisms: lumped circuits
                       and transmission, §§7.1–7.7, ~8,000 w), per
                       plan/TOC_AND_ALLOCATION.md. Part 7a covers
                       resistive circuits (current/voltage division,
                       mesh/nodal); energy storage (RC charging, RL
                       buildup, RLC oscillation, E↔B oscillation); AC
                       steady state (impedance of R/L/C, series/parallel
                       resonance, Q, bandwidth, power factor, complex
                       power); transient response (natural vs forced,
                       step response, Laplace poles, damping regimes,
                       impulse response); three-phase preview (balanced
                       systems, wye/delta, power → D43); transmission
                       lines (telegrapher's equations, Z₀, propagation
                       delay, reflection, standing waves, VSWR, Smith
                       chart use, quarter-wave transformer, stub
                       matching); waveguides & resonators intro (TE/TM
                       modes statement, cutoff frequency, cavity
                       resonators, Q factor).
```
