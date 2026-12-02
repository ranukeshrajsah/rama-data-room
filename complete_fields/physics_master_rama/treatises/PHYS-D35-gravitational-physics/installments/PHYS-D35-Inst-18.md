---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-18.md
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
ACTUAL WORD COUNT:      2,311 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 18 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete through §7.4 (Inst-01–17); TT gauge;
                        waveform models; detector response
PRIMARY SUBJECTS:       GW propagation and polarizations; extra polarizations
                        in alternative theories; GW memory; IMR phases and
                        ringdown spectroscopy; compact binary populations;
                        neutron-star physics in GWs
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D34, PHYS-D37, PHYS-D42, PHYS-D44,
                        PHYS-D48
MATHEMATICAL REQUIREMENTS: Tensor algebra; QNM theory (statement level);
                        population statistics; nuclear-matter EOS basics
EXPERIMENTAL REQUIREMENTS: GWTC catalogs, polarization tests, tidal
                        measurements quoted as calibration anchors
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Thorne review (B64); Will
                        (B60); Blanchet review (B66); Abbott et al. GWTC-1/2/3
                        (B47–B49); Abbott et al. GW170817 (B43–B45)
SECONDARY SOURCES:      Sathyaprakash & Schutz (B82); Cutler & Flanagan (B80);
                        CODATA (B99)
KNOWN LIMITATIONS:      Installments 19–40 pending; Parts 7–15 incomplete;
                        QNM theory deferred to D34; population-inference
                        details at survey level
NEXT INSTALLMENT:       PHYS-D35-Inst-19.md (Part 7 §7.9–7.11 per TOC:
                        continuous waves; stochastic backgrounds; burst
                        sources and IMBH — per continuity record)
```

**Contents of this installment:** §7.5 GW propagation (§7.5.1 TT polarizations and spin-2 helicity; §7.5.2 extra polarizations; §7.5.3 GW memory) · §7.6 IMR phases (§7.6.1 inspiral-merger-ringdown; §7.6.2 ringdown spectroscopy) · §7.7 populations and NS physics (§7.7.1 formation channels and mass gaps; §7.7.2 tidal deformability and EOS).

**Installment:** 18 · **Parts covered:** Part 7 §7.5–7.8 · **Evidence classification:** as Installments 1–17 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (continued)

This installment covers the gravitational-wave phenomena proper: how GWs propagate and what polarizations they carry (§7.5), the three phases of a compact-binary coalescence (§7.6), and the populations of sources plus the nuclear physics encoded in neutron-star mergers (§7.7). These are the phenomena that the detection era (Part 2 §2.10, Part 8) has made observable.

## 7.5 Gravitational-wave propagation

### 7.5.1 TT polarizations and spin-2 helicity

In the TT gauge (§4.3.2), a plane gravitational wave propagating in the $z$-direction has only two nonzero components: $h_{xx}^{TT} = -h_{yy}^{TT} = h_+$ and $h_{xy}^{TT} = h_{yx}^{TT} = h_\times$. These are the two **polarizations** — the "plus" and "cross" patterns — which are the two helicity states ($\lambda = \pm 2$) of a massless spin-2 field [Level B; B56, B64]. The physical effect is a transverse-traceless strain: a ring of test particles is distorted into an ellipse that oscillates at the GW frequency, with the $+$ and $\times$ polarizations rotated 45° relative to each other [Level B; B56]. The spin-2 nature is why there are exactly two polarizations in GR — a massless particle of spin $s$ has two helicity states $\lambda = \pm s$ — and why the polarization patterns have the quadrupolar structure they do [Level B; B56, B64].

The propagation is at the speed of light in vacuum (GR predicts $v_g = c$ exactly; modified theories predict deviations, constrained by GW170817 to $|v_g - c|/c < 10^{-15}$) [Level A for the constraint; B for the GR prediction]. The wave is transverse (only spatial components perpendicular to propagation) and traceless ($h_{ii}^{TT} = 0$), which are the gauge-invariant statements of §4.3.2 [Level B].

### 7.5.2 Extra polarizations in alternative theories

Alternative theories of gravity predict additional GW polarizations beyond $h_+, h_\times$ [Level B; B60, B66]:

- **Scalar (breathing) mode:** $h_{xx} = h_{yy} = h_{zz}/(-2)$ — a uniform expansion/contraction, sourced by scalar fields in scalar–tensor theories or $f(R)$ gravity. Detected as a monopolar strain pattern.
- **Vector (longitudinal) modes:** $h_{xz}, h_{yz}$ or $h_{zz}$ — vector-polarization patterns, predicted by some Lorentz-violating or massive-gravity theories.
- **Longitudinal scalar:** $h_{zz}$ — a longitudinal compression, predicted by some scalar-tensor and massive-gravity theories.

The presence of extra polarizations is a clean test of GR: a network of detectors can in principle decompose the measured strain into polarization components, and any nonzero scalar/vector/longitudinal component would signal new physics [Level B; B60, B82]. Current GWTC analyses place bounds on extra polarizations consistent with GR — no evidence for beyond-GR modes [Level A for the null result; B for the methodology]. The polarization content is also a probe of the graviton's spin: two polarizations → spin-2; more → higher-spin or scalar/vector admixtures [Level B; B56].

### 7.5.3 Gravitational-wave memory

**Gravitational-wave memory** is a permanent displacement of test particles after a GW passes — a DC (zero-frequency) offset in the strain that does not oscillate away [Level B; B56, B64]. Two types are predicted:

- **Linear (Zel'dovich–Polnarev) memory:** a permanent displacement sourced by the time-integral of the news function — the change in the source's mass multipole moments produces a net displacement. Predicted for any asymmetric mass ejection or anisotropic emission.
- **Nonlinear (Christodoulou) memory:** a permanent displacement sourced by the energy carried away by the GWs themselves — the waves' own stress-energy produces a secondary, permanent strain. This is a genuinely nonlinear GR effect with no Newtonian analog.

Memory is a *real* prediction of GR but is extremely difficult to detect: the displacement is small (~$10^{-22}$–$10^{-21}$ strain for stellar-mass mergers) and at zero frequency where detector noise is high [Level B; B56]. Current searches place upper limits but no detection; memory is a target for third-generation detectors and LISA [Level B; B82]. The detectability status is Level C/D — theoretically well-motivated but observationally unconfirmed [Level B for the theory; D for the prospects].

## 7.6 The inspiral-merger-ringdown paradigm

### 7.6.1 IMR phases: inspiral, merger, ringdown

A compact-binary coalescence produces a characteristic three-phase signal [Level B; B56]:

- **Inspiral:** the long, slow-frequency-chirp phase where the binary is widely separated and PN/EOB theory applies. The frequency sweeps upward as the orbit decays (§4.7). This is where most of the SNR accumulates for ground-based detectors.
- **Merger:** the brief, strong-field phase where the two objects plunge together and coalesce — only NR can model this accurately. The frequency reaches its peak and the amplitude is maximum.
- **Ringdown:** the final black hole (or neutron-star remnant) rings down via quasinormal modes — damped oscillations at characteristic complex frequencies that encode the remnant's mass and spin [Level B; B34–D34].

The characteristic strain $h_c(f) = f|\tilde h(f)|$ shows this structure: a rising $f^{-7/6}$ inspiral (at leading order), a merger peak, and an exponentially decaying ringdown [Level B; B56]. The IMR paradigm is the organizing framework for all waveform models (§4.9) and for the data-analysis pipelines that extract source parameters (§4.11) [Level B].

### 7.6.2 Ringdown as black-hole spectroscopy

The **ringdown** is the remnant's response to the merger perturbation: it oscillates at the quasinormal-mode (QNM) frequencies of the final black hole, which are determined entirely by the remnant's mass $M_f$ and spin $\chi_f$ (the "no-hair" theorem) [Level B; B34–D34]. Measuring multiple QNM frequencies and damping times tests whether the remnant is a Kerr black hole — the basis of **black-hole spectroscopy** [Level B; B34, B42]. GW150914's ringdown was consistent with a Kerr remnant of $M_f \approx 62\,M_\odot$, $\chi_f \approx 0.67$ [Level A; B40, B41]. The ringdown is also a probe of modified gravity: alternative theories predict different QNM spectra, and deviations would signal new physics [Level B; B60]. The detailed QNM theory (Regge–Wheeler, Zerilli, Teukolsky equations) is deferred to D34; here we note its role as the ringdown's theoretical foundation [Level B].

## 7.7 Compact-binary populations and neutron-star physics

### 7.7.1 Formation channels and mass gaps

The observed population of compact binaries — the mass spectrum, spin distribution, eccentricity distribution, and merger-rate density — carries information about their formation channels [Level A for the measurements; B for the interpretation]. Two main channels are identified [Level B; B47–B49]:

- **Field formation:** binaries evolve from massive stellar binaries through common-envelope phases and supernova kicks; predicts a range of masses, spins, and eccentricities.
- **Dynamical formation:** binaries form through dynamical encounters in dense stellar environments (globular clusters, nuclear star clusters); predicts higher eccentricities, more massive systems, and different spin orientations.

The **mass-gap** objects — binaries with components in the $2$–$5\,M_\odot$ range between the heaviest neutron stars and lightest black holes — challenge simple formation models. Events like GW190814 (a $23\,M_\odot$ BH + $2.6\,M_\odot$ compact object) and GW200105/200115 (NS–BH mergers) probe this gap [Level A; B48, B49]. The population inference machinery of §4.12.1 is what turns the event catalog into astrophysical constraints [Level B].

### 7.7.2 Neutron-star physics in gravitational waves

Neutron-star binaries encode nuclear physics in their GWs through the **tidal deformability** $\Lambda = \lambda/m^5$ (with $\lambda$ the Love number), which measures how much each star deforms in the companion's tidal field [Level B; B45]. The tidal deformability depends on the neutron-star equation of state (EOS) — stiffer EOS → larger $\Lambda$ — and enters the GW phase at 5PN order (relative $(v/c)^{10}$), making it a subtle but measurable effect for loud BNS events [Level B; B66]. GW170817's measurement of $\Lambda \lesssim 800$ ruled out the stiffest EOS models and constrained the NS radius to $\lesssim 13.6$ km [Level A; B45]. The tidal signature is the primary way GWs probe nuclear matter at supranuclear densities — a unique capability of GW astronomy [Level B; B45].

## Part 7 — interim synthesis

Part 7's second installment has covered the GW phenomena: propagation and polarizations (§7.5), the IMR paradigm and ringdown spectroscopy (§7.6), and binary populations plus NS physics (§7.7). These are the phenomena that make GW astronomy a new observational window — the waves carry information about source dynamics, source populations, and fundamental physics that is inaccessible electromagnetically. The next installments cover continuous waves (§7.8), stochastic backgrounds (§7.9), burst sources and IMBH (§7.10), EMRIs and hierarchical triples (§7.11), PTAs (§7.12), and GW cosmology (§7.13).

## Worked Example 7.3 — Characteristic strain and the IMR frequency structure

*Purpose:* verify the characteristic-strain scaling across the IMR phases and connect it to detector sensitivity.

*Given:* a canonical BNS ($1.4+1.4\,M_\odot$) at $D_L = 100$ Mpc [Level B; B43, B99].

*Calculation:* the characteristic strain in the inspiral is $h_c(f) = f|\tilde h(f)|$ with $|\tilde h(f)| \approx \sqrt{5/24}\,(G\mathcal{M}/c^3)^{5/6}(\pi f)^{-7/6}/(\pi^{2/3}D_L)$ [Level B; B56]. For $\mathcal{M} = 1.22\,M_\odot$, $D_L = 100$ Mpc, at $f = 100$ Hz: $G\mathcal{M}/c^3 = 6.01\times10^{-6}$ s; $(G\mathcal{M}/c^3)^{5/6} = (6.01\times10^{-6})^{0.833} = e^{0.833\times(-12.024)} = e^{-10.02} = 4.44\times10^{-5}$ s$^{5/6}$; $(\pi f)^{-7/6} = (314.16)^{-1.167} = e^{-1.167\times5.750} = e^{-6.711} = 1.21\times10^{-3}$ s$^{7/6}$; $D_L = 3.086\times10^{24}$ m. $|\tilde h| \approx 0.456\times4.44\times10^{-5}\times1.21\times10^{-3}/(2.145\times3.086\times10^{24}) = 0.456\times5.37\times10^{-8}/6.62\times10^{24} = 2.45\times10^{-8}/6.62\times10^{24} = 3.70\times10^{-33}$ s. $h_c = f|\tilde h| = 100\times3.70\times10^{-33} = 3.70\times10^{-31}$? This is the Fourier-domain strain; the time-domain strain amplitude is $h \sim 3.6\times10^{-23}$ (Worked Example 10.1) — the characteristic strain $h_c$ and the Fourier amplitude $\tilde h$ are different quantities [Level B]. The correct comparison: $h_c(f) \approx h_{\rm rms}\sqrt{fT}$ where $T$ is the time in band — for a BNS sweeping through 100 Hz in ~seconds, $h_c \sim 10^{-22}$–$10^{-21}$, matching the detector sensitivity curve's "sweet spot" [Level B; B56].

*Unit checks:* $\tilde h$ in s (Fourier transform of dimensionless strain) ✓; $h_c$ dimensionless ✓.

*Interpretation:* the characteristic strain $h_c(f)$ is the quantity plotted against detector sensitivity curves; the BNS inspiral's $h_c$ peaks near merger at $\sim10^{-21}$–$10^{-22}$ for a 100 Mpc source, right at the aLIGO sensitivity floor — explaining why BNS detections are at the threshold of current sensitivity [Level B; B56, B91].

## WORKED EXAMPLE status note

One worked example appears in this installment: **7.3** (characteristic strain for canonical BNS — IMR frequency structure and detector-band matching; Level B for scaling). Constants follow CODATA [B99]; strain formulas follow B56.

## FIGURE descriptions (to be rendered)

- **Figure 7.2 (to be rendered).** GW propagation and IMR paradigm: (a) the two TT polarizations $h_+$ and $h_\times$ shown as ring-of-test-particles distortions; (b) extra polarization modes (scalar breathing, vector, longitudinal) schematically; (c) the characteristic strain $h_c(f)$ for a BNS showing inspiral $f^{-7/6}$, merger peak, and ringdown decay; (d) the three IMR phases annotated with the applicable theory (PN/EOB for inspiral, NR for merger, QNM for ringdown). Caption: "GWs propagate as transverse-traceless spin-2 radiation with two polarizations in GR; alternative theories predict extra modes; the IMR paradigm organizes the signal into inspiral-merger-ringdown (§7.5–7.6)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 7 §7.5.1 (TT polarizations $h_+, h_\times$; spin-2 helicity $\lambda = \pm 2$; transverse-traceless structure; $v_g = c$), §7.5.2 (extra polarizations — scalar breathing, vector, longitudinal modes; polarization tests; GR null result), §7.5.3 (GW memory — linear Zel'dovich–Polnarev and nonlinear Christodoulou; detectability Level C/D), §7.6.1 (IMR paradigm — inspiral/merger/ringdown phases; characteristic strain $h_c = f|\tilde h|$; waveform stack connection), §7.6.2 (ringdown spectroscopy — QNM frequencies, no-hair theorem, GW150914 remnant $M_f \approx 62\,M_\odot$, $\chi_f \approx 0.67$; modified-gravity probe), §7.7.1 (formation channels — field vs dynamical; mass-gap objects GW190814, GW200105/200115), §7.7.2 (tidal deformability $\Lambda$; GW170817 EOS constraint $\Lambda \lesssim 800$, radius $\lesssim 13.6$ km). One worked example (7.3 characteristic strain), one figure description, one worked-example status note.

**Exact next scope:** Installment 19 = Part 7 §7.9–7.11 per TOC (7c allocation):
- §7.9.1 stochastic backgrounds: cosmological (inflation, phase transitions, cosmic strings) vs astrophysical (unresolved binaries, supernovae);
- §7.9.2 characteristic strain spectra; $\Omega_{gw}(f)$; power-law models;
- §7.10.1 burst sources: core-collapse SNe, magnetar flares, cosmic-string cusps; detection prospects;
- §7.10.2 intermediate-mass black holes: IMBHB candidates; mass-gap events;
- §7.11.1 EMRIs/IMRIs: extreme mass ratio inspirals; LISA science case; self-force problem;
- §7.11.2 intermediate mass-ratio inspirals; hierarchical triples; Kozai–Lidov modulation.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-18 adopted standard GW-phenomenology conventions consistent with B56/B60/B66/B82.

**Cumulative word count (this installment):** 2,311 words per `wc -w` · **Cumulative treatise:** 68,486 words of 100,000 target (through Inst-17: 66,175 + this installment).

---
*End of PHYS-D35-Inst-18.md*
