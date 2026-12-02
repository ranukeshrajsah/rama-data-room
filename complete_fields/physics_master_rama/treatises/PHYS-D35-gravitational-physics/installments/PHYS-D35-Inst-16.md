---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-16.md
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
ACTUAL WORD COUNT:      2,927 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 16 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 complete through §6.4 (Inst-01–15); PPN
                        formalism; scalar-field and modified-gravity basics
PRIMARY SUBJECTS:       Phenomenological waveform models; PPN framework and
                        bounds; beyond-PN (ppE, modified dispersion); alternative
                        theories (scalar–tensor, f(R), massive gravity,
                        Lorentz-violating, MOND); screening mechanisms; model
                        hierarchy and validity map
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D37, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Field theory; scalar-tensor formalism; modified
                        gravity; effective field theory concepts
EXPERIMENTAL REQUIREMENTS: Alternative-theory constraints from GW, binary
                        pulsars, solar-system tests quoted as calibration
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Will (B60); Brans & Dicke (B18);
                        Damour–Esposito-Farèse (B35); Fujii & Maeda (B63);
                        De Felice & Tsujikawa (B69); de Rham–Gabadadze–Tolley
                        (B76); Jacobson & Mattingly (B77); Hořava (B78);
                        Milgrom & Sanders (B70); Bekenstein (B72)
SECONDARY SOURCES:      Damour review (B67); Khoury & Weltman (B71);
                        Hu & Sawicki (B74); Starobinsky (B73); Kostelecký &
                        Russell (B79); Blanchet review (B66)
KNOWN LIMITATIONS:      Installments 17–40 pending; Parts 7–15 incomplete;
                        alternative-theory bounds are order-of-magnitude
                        current values as of research cutoff; detailed model
                        catalogs deferred to cited reviews
NEXT INSTALLMENT:       PHYS-D35-Inst-17.md (Part 7 §7.1–7.4 per TOC: tides,
                        orbital precession, Shapiro delay, frame dragging —
                        per continuity record)
```

**Contents of this installment:** §6.5 phenomenological models (§6.5.1 IMRPhenom/SEOBNR/NRSurrogate families) · §6.6 PPN and beyond-PN frameworks (§6.6.1 PPN program and bounds; §6.6.2 ppE and modified dispersion) · §6.7 alternative theories (§6.7.1 scalar–tensor; §6.7.2 f(R); §6.7.3 massive gravity; §6.7.4 Lorentz-violating; §6.7.5 MOND) · §6.8 screening mechanisms (§6.8.1 comparative) · §6.9 model hierarchy (§6.9.1 validity map).

**Installment:** 16 · **Parts covered:** Part 6 §6.5–6.9 — **Part 6 complete** · **Evidence classification:** as Installments 1–15 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 6 — THEORETICAL FRAMEWORKS & MODELS (concluded)

This installment completes Part 6. The first installment (§6.1–6.4) covered the approximation frameworks within GR; this one covers the phenomenological models that operationalize them, the PPN framework that parameterizes deviations, the alternative theories that compete with GR, the screening mechanisms that let alternatives survive solar-system tests, and the model hierarchy that maps the full landscape.

## 6.5 Phenomenological waveform models

### 6.5.1 IMRPhenom, SEOBNR, and NRSurrogate families

The waveform models used in production GW analyses are **phenomenological** — they do not derive the waveform from first principles but fit it to a combination of analytic PN/EOB theory and numerical-relativity simulations [Level B; B56, B82]. Three families dominate:

- **IMRPhenom** (e.g., IMRPhenomD, IMRPhenomPv2, IMRPhenomNRTidal): frequency-domain models that fit the *entire* inspiral-merger-ringdown waveform with analytic functions whose coefficients are calibrated to NR/EOB hybrid waveforms. Fast (frequency-domain evaluation), accurate to within their calibration errors, and the workhorse of most LVK searches [Level B; B56].
- **SEOBNR** (e.g., SEOBNRv4): time-domain models that propagate an EOB dynamics calibrated to NR through the plunge, attaching a ringdown QNM sum at the light ring. More physically transparent than IMRPhenom (the dynamics is explicit) but slower to evaluate [Level B; B56, B67].
- **NRSurrogate** (e.g., NRSurrogate HHM, NRHybSur3dq8): direct interpolants/emulators of NR waveforms across parameter space using Gaussian processes or singular-value decompositions. Most accurate (they *are* NR waveforms, interpolated) but limited to the parameter-space coverage of the underlying NR simulations [Level B; B56].

All three are calibrated to NR over the parameter space relevant to ground-based detectors and are used in essentially all LVK analyses [Level A for their use; B for the models]. Their *systematic* uncertainty — how much the waveform could differ from truth given the approximations and calibration errors — is a real error budget component in parameter estimation (§10.6) [Level B].

## 6.6 PPN and beyond-PN frameworks

### 6.6.1 The PPN framework: parameterized deviations from GR

The **parameterized post-Newtonian (PPN) framework** [B21, B60] writes the most general weak-field metric with free parameters ($\gamma, \beta, \alpha_i, \zeta_i, \xi, \ldots$) and maps each to a specific observable. The current bounds — all consistent with GR — are [Level A for measurements; B for the PPN mapping]:

- $\gamma$: light deflection and Shapiro delay; Cassini gives $|\gamma - 1| < 2.3\times10^{-5}$ [B14]; GR predicts $\gamma = 1$.
- $\beta$: perihelion advance and Nordtvedt effect; lunar laser ranging gives $|\beta - 1| \lesssim 10^{-4}$ [B17]; GR predicts $\beta = 1$.
- $\alpha_1, \alpha_2, \alpha_3$: preferred-frame effects; pulsar timing and lunar ranging bound these to $\lesssim 10^{-4}$–$10^{-5}$ [B60, B68].
- $\zeta_1$–$\zeta_4$: momentum-conservation violations; bounded to $\lesssim 10^{-2}$–$10^{-3}$ [B60].

The PPN framework is the *tool* that makes "testing GR" well-defined: each alternative theory predicts specific nonzero values for these parameters, and experiments constrain them [Level B; B60, B68]. The bounds are summarized in Part 8 and Supplement C.

### 6.6.2 Beyond-PN frameworks: ppE and modified dispersion

For gravitational waves specifically, the **parametrized post-Einsteinian (ppE) framework** [B66] modifies the waveform phase and amplitude with phenomenological correction terms:

$$\Psi(f) = \Psi_{\rm GR}(f)\left[1 + \sum_i \alpha_i (\pi f)^{a_i}\right], \quad \mathcal{A}(f) = \mathcal{A}_{\rm GR}(f)\left[1 + \sum_i \beta_i (\pi f)^{b_i}\right],$$

where $\alpha_i, \beta_i$ are deformation parameters and $a_i, b_i$ are exponents that depend on the alternative theory [Level B; B66]. The ppE framework is theory-agnostic — it parameterizes *any* deviation from GR in the waveform without committing to a specific alternative — and has been used to place bounds on deviations from GR using GWTC events [Level A for the measurements; B for the framework]. A related framework is **modified dispersion relations**: if gravitons have mass or Lorentz violation, the GW propagation speed becomes frequency-dependent, $v_g(f) = c[1 - \frac12(m_gc^2/\hbar f)^2 - \ldots]$, which is constrained by multi-messenger events (GW170817 gives $|v_g - c|/c < 10^{-15}$) and by the frequency dependence of arrival times in catalogs [Level A for the bounds; B for the framework].

## 6.7 Alternative theories

### 6.7.1 Scalar–tensor theories

**Scalar–tensor theories** add a scalar field $\phi$ that couples to gravity, modifying the effective Newton constant and introducing a new degree of freedom [Level B; B18, B63]. The canonical example is **Brans–Dicke theory** [B18], with a single parameter $\omega_{BD}$ controlling the scalar's coupling; GR is recovered as $\omega_{BD} \to \infty$. Solar-system tests (Cassini) bound $\omega_{BD} > \sim 40{,}000$ [Level A; B60], and binary-pulsar tests bound it even more tightly through dipole radiation (below). **Damour–Esposito-Farèse** scalarization [B35] shows that neutron stars can spontaneously develop scalar charges in strong fields, enhancing dipole radiation — the mechanism behind the tightest scalar–tensor bounds [Level B]. The key phenomenological signature is **dipole gravitational radiation**: unlike GR (where the leading radiation is quadrupole), scalar–tensor theories allow dipole radiation sourced by the difference in scalar charges, which would dominate the orbital decay of asymmetric binaries — strongly constrained by PSR J1738+0333 (a pulsar–white-dwarf binary with extreme asymmetry) [Level A; B29].

### 6.7.2 f(R) gravity

**f(R) gravity** generalizes the Einstein–Hilbert action from $R$ to an arbitrary function $f(R)$ [Level B; B69, B73]. Metric f(R) adds a scalar degree of freedom (the "scalaron") that mediates a fifth force; Palatini f(R) treats the connection independently and has different phenomenology. The theory must satisfy two constraints: (i) it must reproduce the $1/r$ Newtonian limit and the correct post-Newtonian parameters (requiring $f_{RR} > 0$ and a massive scalaron to satisfy solar-system tests); (ii) it must be consistent with cosmological acceleration without a cosmological constant [Level B; B69, B74]. The **chameleon** and **symmetron** mechanisms [B71, B74] allow f(R) to pass solar-system tests by making the scalaron's mass environment-dependent — heavy in dense environments (screened), light in vacuum — at the cost of fine-tuning [Level B; B69]. Current constraints from cosmology, solar-system tests, and GW observations bound the viable parameter space tightly but do not eliminate all models [Level B; B69].

### 6.7.3 Massive gravity

**Massive gravity** gives the graviton a mass $m_g$, modifying the propagator and introducing a Yukawa-type correction to the Newtonian potential $\Phi \sim -(GM/r)e^{-m_g r}$ [Level B; B75, B76]. The **Fierz–Pauli** theory [B75] is the linear massive-spin-2 theory; the nonlinear **dRGT** theory [B76] is ghost-free (no Boulware–Deser instability) but faces the **Vainshtein** screening problem and cosmological tensions. Current bounds on the graviton mass come from: (i) solar-system tests (Cassini: $m_g < 10^{-23}$ eV/c² roughly); (ii) GW170817's speed constraint (if $m_g > 0$, $v_g < c$ at low frequencies — the observed near-$c$ speed bounds $m_g < \sim 10^{-22}$ eV); (iii) binary-pulsar orbital decay [Level A for the bounds; B for the theory]. Massive gravity is *not* ruled out but is tightly constrained; the surviving parameter space is small [Level B; B76].

### 6.7.4 Lorentz-violating gravity

**Lorentz-violating gravity** breaks the local Lorentz invariance that GR assumes, either spontaneously (Einstein-aether, khronometric) or explicitly (Standard-Model Extension gravity sector) [Level B; B77, B78, B79]. **Einstein-aether** [B77] adds a dynamical unit vector field that defines a preferred frame; **khronometric/Hořava gravity** [B78] adds a preferred time foliation. These theories predict modified gravitational-wave propagation (birefringence, modified dispersion) and modified PPN parameters; current bounds from binary pulsars, GW catalogs, and solar-system tests constrain the coupling constants to $\lesssim 10^{-2}$–$10^{-4}$ [Level A for the bounds; B for the theory]. Lorentz violation is *not* observed but is not fully excluded; the SME gravity-sector bounds are summarized in Supplement C [Level B; B79].

### 6.7.5 MOND

**Modified Newtonian Dynamics (MOND)** [B70] replaces dark matter at galactic scales with a modification of the gravitational force law: $\mu(a/a_0)\mathbf{a} = -\nabla\Phi$, where $a_0 \approx 1.2\times10^{-10}$ m/s² is the critical acceleration and $\mu(x) \to x$ for $x \ll 1$ (deep-MOND regime) and $\mu(x) \to 1$ for $x \gg 1$ (Newtonian regime). MOND successfully explains galaxy rotation curves without dark matter but faces challenges on cluster and cosmological scales [Level B; B70]. Its relativistic completions — **TeVeS** [B72] and others — introduce scalar and vector fields but face constraints from gravitational lensing, CMB, and structure formation [Level B]. MOND is *not* a viable dark-matter alternative on all scales but remains a useful phenomenological framework for galactic dynamics [Level B; B70, B72].

## 6.8 Screening mechanisms

### 6.8.1 Comparative screening

Alternative theories that modify gravity must pass solar-system tests, which requires **screening** — a mechanism that suppresses the modification in high-density environments while allowing it in low-density cosmological ones [Level B; B69, B71]. The four main mechanisms:

- **Chameleon** [B71]: the scalar field's mass depends on the local density — heavy in dense environments (screened), light in vacuum. Works for f(R) and scalar-tensor theories.
- **Symmetron** [B74]: the scalar field's vacuum expectation value depends on density — zero in dense environments (screened), nonzero in vacuum. Similar to chameleon but with a different potential.
- **Vainshtein** [B76]: nonlinear derivative interactions screen the scalar field near massive sources — the field's gradients become large, suppressing its effect. Works for massive gravity and some scalar-tensor theories.
- **K-mouflage** [B69]: kinetic screening via nonlinear kinetic terms — the field's kinetic energy becomes large in dense environments, suppressing its gradient.

Each mechanism has different phenomenological signatures and different fine-tuning requirements; none is clearly preferred, and all are constrained by laboratory, solar-system, and astrophysical tests [Level B; B69, B71].

## 6.9 Model hierarchy and validity map

### 6.9.1 The hierarchy of gravitational models

The frameworks and theories surveyed in Part 6 organize into a hierarchy of approximations and alternatives [Level B; B56, B60]:

**Within GR (approximation hierarchy):**
Newtonian ($\varepsilon^0$) → 1PN → 3.5PN → EOB resummation → NR (exact) → full GR.
Each level is valid in a specific regime; the boundaries are set by the small parameters $\varepsilon = GM/c^2r$ and $v/c$.

**Beyond GR (alternative-theory hierarchy):**
GR (all PPN parameters at GR values) → scalar–tensor ($\omega_{BD}$ large) → f(R) (scalaron heavy) → massive gravity ($m_g$ small) → Lorentz-violating (couplings small) → MOND (different force law entirely).
Each alternative must pass the same experimental tests; the surviving parameter space is the intersection of all constraints.

**The validity map** is the practical summary: for a given source (mass, separation, velocity, environment), which framework applies? The map is frequency-dependent for inspiraling binaries (§6.1 worked example), environment-dependent for screened theories (§6.8), and observable-dependent for PPN tests (§6.6). The model hierarchy is not a menu of equally-valid options but a nested set of approximations — GR is the unique theory consistent with all current tests, and the alternatives are constrained to small deviations from it [Level B; B56, B60].

## Part 6 — closing synthesis

Part 6 is complete. The theoretical frameworks of gravitational physics span the full landscape: Newtonian (the $c \to \infty$ limit), linearized GR (the wave-zone approximation), GEM (the flagged analogy), PN (the controlled inspiral expansion), PM (the coupling-constant expansion), EOB (the resummed strong-field bridge), NR (the exact numerical solution), phenomenological models (the operational waveform families), PPN (the parameterized deviation framework), ppE (the waveform-deformation framework), and the alternative theories (scalar–tensor, f(R), massive gravity, Lorentz-violating, MOND) with their screening mechanisms. The model hierarchy maps this landscape: GR is the unique theory consistent with all current tests, and the alternatives are constrained to small deviations. Part 7 now turns to the physical phenomena — the observable consequences of these frameworks.

## Worked Example 6.3 — Brans–Dicke dipole radiation bound from PSR J1738+0333

*Purpose:* verify the scalar–tensor dipole-radiation signature and its observational bound.

*Given:* PSR J1738+0333 is a pulsar–white-dwarf binary with extreme mass asymmetry ($m_p \approx 1.4\,M_\odot$, $m_{WD} \approx 0.18\,M_\odot$) [Level A; B29]. In scalar–tensor theories, the dipole radiation power scales as $L_{\rm dipole} \propto \alpha_p^2 \alpha_{WD}^2$ where $\alpha_i$ are the scalar charges; for weakly scalarized bodies $\alpha \sim 1/\omega_{BD}$, and the dipole term dominates over quadrupole for asymmetric systems [Level B; B35].

*Calculation:* the observed orbital decay of PSR J1738+0333 matches GR's quadrupole prediction to within ~10% (the measurement uncertainty), leaving little room for dipole radiation. The bound translates to $\omega_{BD} \gtrsim 10^4$–$10^5$ for the Damour–Esposito-Farèse class of theories — comparable to or stronger than the Cassini bound $\omega_{BD} > 40{,}000$ [Level A for the measurement; B for the translation]. The dipole signature is powerful precisely because it scales differently with mass asymmetry than the quadrupole: for a symmetric binary the dipole vanishes, but for J1738+0333's 8:1 mass ratio it would dominate if present [Level B; B29, B35].

*Unit checks:* $\alpha$ dimensionless ✓; $\omega_{BD}$ dimensionless ✓; power in W ✓.

*Interpretation:* PSR J1738+0333 is the cleanest laboratory for scalar–tensor dipole radiation; its agreement with GR strongly constrains the scalar charge difference and hence $\omega_{BD}$ and the scalarization parameter [Level A; B29]. This is the template for how binary pulsars test alternative theories beyond what solar-system experiments can reach.

## WORKED EXAMPLE status note

One worked example appears in this installment: **6.3** (Brans–Dicke dipole radiation bound from PSR J1738+0333 → $\omega_{BD} \gtrsim 10^4$–$10^5$, comparable to Cassini; Level A for measurement, B for theory translation). Binary parameters follow B29; scalar–tensor formalism follows B18, B35, B63.

## FIGURE descriptions (to be rendered)

- **Figure 6.3 (to be rendered).** Alternative-theory constraint map: a two-dimensional parameter-space plot (e.g., $\gamma$ vs $\beta$ for PPN, or $\omega_{BD}$ vs scalarization parameter for scalar–tensor) showing the GR point, the experimentally allowed region (shaded), and the predictions of specific alternative theories as points/curves; annotations mark the experiments that set each bound (Cassini, LLR, binary pulsars, GW catalogs). Caption: "Alternative theories are constrained to small deviations from GR; each experiment carves out an allowed region in parameter space, and the surviving theories occupy the intersection (§6.6–6.7)."

- **Figure 6.4 (to be rendered).** Screening mechanisms comparison: four panels showing the chameleon, symmetron, Vainshtein, and K-mouflage mechanisms — each plotting the scalar field's effective mass or coupling as a function of ambient density, showing how the modification is suppressed in dense environments (solar system, laboratory) but active in low-density cosmological ones. Caption: "Screening mechanisms allow alternative theories to pass solar-system tests while remaining relevant cosmologically; each has different fine-tuning and phenomenological signatures (§6.8)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 6 §6.5.1 (phenomenological waveform families — IMRPhenom, SEOBNR, NRSurrogate; calibration to NR; systematic uncertainty), §6.6.1 (PPN framework — parameter bounds $\gamma, \beta, \alpha_i, \zeta_i$; Will's program; parameter-to-observable map), §6.6.2 (beyond-PN — ppE waveform deformations; modified dispersion relations; GW170817 speed bound), §6.7.1 (scalar–tensor — Brans–Dicke $\omega_{BD}$, Damour–Esposito-Farèse scalarization, dipole radiation, PSR J1738+0333 bound), §6.7.2 (f(R) — metric vs Palatini, chameleon/symmetron screening, cosmological constraints), §6.7.3 (massive gravity — Fierz–Pauli, dRGT, Vainshtein, graviton-mass bounds), §6.7.4 (Lorentz-violating — Einstein-aether, khronometric, SME bounds), §6.7.5 (MOND — Milgrom's law, TeVeS, galactic-scale status), §6.8.1 (screening mechanisms — chameleon, symmetron, Vainshtein, K-mouflage comparative), §6.9.1 (model hierarchy — GR approximation ladder + alternative-theory hierarchy + validity map). One worked example (6.3 scalar–tensor dipole bound), two figure descriptions, one worked-example status note. **Part 6 complete.**

**Exact next scope:** Installment 17 = Part 7 §7.1–7.4 per TOC (7a allocation):
- §7.1.1 tidal forces: differential acceleration; Roche limits; tidal heating;
- §7.1.2 tidal disruption events (intro → D34); Earth tides; solid Earth tides;
- §7.2.1 orbital precession: perihelion/periastron advance; secular vs periodic terms;
- §7.2.2 Lense–Thirring precession & frame dragging; GP-B physics; nodal precession;
- §7.3.1 Shapiro time delay: geometry, formula, radar ranging applications;
- §7.4.1 gravitational redshift; Pound–Rebka physics; clock comparisons.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-16 adopted standard alternative-theory conventions consistent with B60/B66/B69/B76.

**Cumulative word count (this installment):** 2,927 words per `wc -w` · **Cumulative treatise:** 63,563 words of 100,000 target (through Inst-15: 60,636 + this installment).

---
*End of PHYS-D35-Inst-16.md*
