---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-10.md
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
ACTUAL WORD COUNT:      5,508 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 10 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 complete (Inst-01–08); Part 4 §4.1–4.5
                        complete (Inst-09); index notation and STF tensors;
                        linearized GR and multipole formalism
PRIMARY SUBJECTS:       Two-body problem in GR; post-Newtonian bookkeeping
                        and expansion orders; osculating vs secular orbital
                        elements; 1PN periastron advance; orbit-averaged
                        energy/angular-momentum fluxes; Peters formulas;
                        inspiral timescale, chirp mass, frequency evolution;
                        quadrupole luminosity derivation sketch; waveform
                        modeling stack (PN → EOB → NR → phenomenological)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Post-Newtonian expansion; perturbation theory;
                        orbit averaging; celestial mechanics (osculating
                        elements); SI units throughout
EXPERIMENTAL REQUIREMENTS: Binary-pulsar periastron/decay measurements and
                        compact-binary merger observations quoted only as
                        calibration anchors
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Poisson & Will (B59); Damour &
                        Deruelle (B34); Damour review (B67); Blanchet review
                        (B66); Peters (B31); MTW (B58)
SECONDARY SOURCES:      Damour–Nagar EOB (B37); Buonanno–Damour EOB (B36);
                        Thorne review (B64); Sathyaprakash & Schutz (B82)
KNOWN LIMITATIONS:      Installments 11–40 pending; Part 4 §4.10–4.13 remains;
                        PN formulas stated at leading displayed order with
                        higher-order coefficients cataloged by reference;
                        waveform-family details are architecture-level, not
                        coefficient-level
NEXT INSTALLMENT:       PHYS-D35-Inst-11.md (Part 4 §4.10–4.13 as word budget
                        permits: detector response functions and noise PSD;
                        matched filtering and detection statistic; Bayesian
                        inference and Fisher matrix; population inference;
                        numerical-relativity concepts at statement level —
                        per continuity record)
```

**Contents of this installment:** §4.6 two-body problem in GR (§4.6.1 ADM/PN bookkeeping and relative-coordinate reduction; §4.6.2 PN expansion orders and radiation-reaction half-orders; §4.6.3 osculating vs secular elements and 1PN periastron advance) · §4.7 orbit-averaged fluxes (§4.7.1 Peters formulas; §4.7.2 inspiral timescale, chirp mass, frequency evolution) · §4.8 quadrupole luminosity (§4.8.1 derivation sketch via Isaacson effective stress-energy; §4.8.2 circular-orbit luminosity and chirp equation) · §4.9 waveform modeling (§4.9.1 the PN→EOB→NR→phenomenological stack; §4.9.2 IMRPhenom and SEOBNR families, hybridization, domains of validity).

**Installment:** 10 · **Parts covered:** Part 4 §4.6–4.9 · **Evidence classification:** as Installments 1–9 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Bibliography keys B100/B101/B105/B106 remain reserved for geodesy sections; B89 remains avoided per its residual flag.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

## 4.6 The two-body problem in general relativity

### 4.6.1 Relative-coordinate reduction and PN bookkeeping

The linearized-gravity formalism of §4.1–4.5 solves the *field* problem for prescribed sources. The problem of gravitational-wave astronomy is harder: the sources are themselves gravitating bodies whose motion is dictated by the same field they radiate. For a binary of masses $m_1, m_2$ the system has no closed-form solution — the two-body problem in GR is exactly solvable only in restricted limits (test mass in Schwarzschild, i.e., the extreme mass-ratio limit $\nu \to 0$). The practical strategy is a systematic approximation: expand in powers of the small parameter

$$\varepsilon \equiv \frac{GM}{c^2 r} \sim \frac{v^2}{c^2},$$

where $M = m_1 + m_2$, $r$ a characteristic orbital separation, and $v$ the orbital speed [Level B; B56, B59]. At leading order $\varepsilon \sim 10^{-6}$–$10^{-1}$ across the inspiral band, so a controlled expansion exists — but it must be done in *relative coordinates*, because the center-of-mass motion must be separated from the internal dynamics before the field can be expanded consistently [Level B; B34, B66].

The standard reduction proceeds as follows. In the ADM (Arnowitt–Deser–Misner) Hamiltonian formulation, or equivalently in harmonic coordinates, one separates the total momentum — which for an isolated system can be set to zero in the center-of-mass frame — and describes the internal dynamics by the relative separation vector $\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$ and its conjugate momentum. The relative motion obeys a one-body-like equation of motion with mass parameters $m_1, m_2$ entering through the total mass $M$, the reduced mass $\mu = m_1 m_2/M$, and the symmetric mass ratio $\nu = \mu/M = m_1 m_2/M^2 \in (0, 1/4]$ [Level B; B34, B67]. At Newtonian order the relative coordinate executes the familiar Kepler ellipse; each post-Newtonian order adds corrections to the acceleration that are polynomials in $v^2$, $GM/r$, and $\dot r$ (or, equivalently, in $\varepsilon$-counted terms). The equations of motion are then expanded consistently, and — crucially for radiation — the near-zone field is matched to the wave-zone solution of §4.2–4.4 so that the radiated flux feeds back into the orbit as radiation reaction [Level B; B66, B67].

The conceptual structure deserves emphasis because it is the template for all of modern waveform modeling. There are *two* expansions happening simultaneously and they must be kept distinct: (i) the **PN bookkeeping** in powers of $\varepsilon$ for the *conservative* dynamics, which at integer orders $\varepsilon^0, \varepsilon^1, \varepsilon^2, \varepsilon^3, \varepsilon^4$ gives the successive corrections to the equations of motion; and (ii) the **dissipative** expansion, where odd half-integer orders $\varepsilon^{3/2}, \varepsilon^{5/2}, \varepsilon^{7/2}$ carry the radiation-reaction terms sourced by the multipole fluxes of §4.4 [Level B; B56, B66]. The half-orders exist because radiation reaction is intrinsically odd in the field expansion — it is sourced by the *wave* field, which enters one power of $G$ higher than the conservative potential at each stage [Level B; B64, B66]. A subtlety that takes real work to control: at 1PN the two-body dynamics can be mapped exactly onto an effective one-body (test-particle) problem in a deformed Schwarzschild-like metric — the seed of the EOB formalism of §4.9 and §6.4 — but this map is itself an approximation whose validity degrades as $\nu$ grows [Level B; B36, B67].

### 4.6.2 The PN order ladder

It is worth fixing the order-by-order content explicitly, because the literature uses "nPN" in two conventions (relative-to-Newtonian vs absolute) and confusion is endemic [Level B; B66]. We adopt the convention of §3.5: the leading Newtonian dynamics is $\varepsilon^0$; "1PN" denotes terms of relative order $\varepsilon^1$ beyond Newtonian. The ladder is:

- **$\varepsilon^0$ — Newtonian (0PN):** Keplerian orbits, no periastron advance, no radiation reaction; quadrupole flux still computable from the Newtonian orbit as a *secular* effect (§4.8).
- **$\varepsilon^1$ — 1PN conservative:** first corrections to the equations of motion; produces the anomalous periastron advance of §4.6.3 and the leading spin-independent conservative dynamics.
- **$\varepsilon^{3/2}$ — 1.5PN radiation reaction:** leading dissipative term, the Burke–Thorne-type radiation-reaction force at order $(v/c)^3$ relative to Newtonian acceleration; responsible for the dominant orbital decay.
- **$\varepsilon^2$ — 2PN conservative:** second conservative correction; needed for accurate periastron advance at the few-percent level and for faithful late-inspiral phasing.
- **$\varepsilon^{5/2}$ — 2.5PN radiation reaction:** next dissipative correction, including tail contributions to the flux at relative order $(v/c)^5$.
- **$\varepsilon^3$ — 3PN conservative:** includes nonlinear tail effects in the *conservative* sector and finite-size (tidal) effects for neutron stars at this order — the first order at which stellar structure enters the phasing.
- **$\varepsilon^{7/2}$ — 3.5PN radiation reaction:** the highest order at which the *inspiral* phasing is known completely for nonspinning binaries; this is the order of the TaylorT4/TaylorF2 phase expansions used for most ground-based searches [Level B; B56, B66].

Two bookkeeping rules keep the ladder consistent [Level B; B66]: first, *conservative* terms appear only at integer PN orders while *dissipative* (radiation-reaction) terms appear at half-integer orders — the odd powers of $1/c$ in the equations of motion; second, the *fluxes* and *waveform* acquire corrections at different orders than the equations of motion, because the waveform's leading term is already $O(G)$ (the quadrupole) while the conservative corrections start at $O(G)$ relative to the Newtonian potential. In particular the energy flux is known through 3PN relative (i.e., through relative order $(v/c)^6$ corrections to the quadrupole luminosity, with hereditary tail terms at 1.5PN and 2.5PN), while the phasing is complete through 3.5PN for nonspinning point masses and partially higher with spins [Level B; B66, B67]. State-of-the-art: conservative dynamics known through 4PN (with partial 5PN) for nonspinning binaries; spinning sector less complete; these are statement-level results whose coefficient catalogs we do not reproduce here [Level B; B66].

### 4.6.3 Osculating elements, secular effects, and the 1PN periastron advance

The Newtonian two-body solution is a fixed Kepler ellipse with six constant orbital elements $(a, e, \iota, \Omega, \omega, M_0)$. In GR no such fixed ellipse exists: the orbit precesses, decays, and its "elements" depend on how they are defined. Two definitions organize the bookkeeping [Level B; B56, B66]. **Osculating elements** are the instantaneous Keplerian elements of the orbit the body *would* follow if all perturbing forces were switched off at that instant; they vary on the orbital timescale, containing both secular trends and periodic oscillations at harmonics of the orbital frequency. **Secular elements** are orbit-averaged quantities from which the periodic pieces have been removed; they vary slowly and carry the physical trends — decay, precession, circularization [Level B; B59].

The cleanest illustration is the 1PN periastron advance. At 1PN the relative acceleration acquires a correction that, orbit-averaged, produces a steady advance of the periastron longitude $\varpi = \Omega + \omega$ by

$$\Delta\varpi = \frac{6\pi GM}{c^2\,a(1-e^2)} = \frac{6\pi\varepsilon}{1-e^2} \quad \text{radians per orbit},$$

with $a$ the semimajor axis and $e$ the eccentricity [Level B; B56, B59, B66]. This is a *secular* result: the osculating periastron wobbles within each orbit, but the averaged advance is the formula above. For Mercury ($a = 5.79\times10^{10}$ m, $e = 0.206$, $M = M_\odot$) one finds $\Delta\varpi \approx 5.0\times10^{-7}$ rad per orbit, i.e., ≈43″ per century after multiplying by the ≈415 orbits/century — the famous anomaly that motivated the GR program historically (Part 2) and that now serves as a routine consistency check of the PN machinery [Level A for the observed advance; B for the formula]. The same machinery applied to binary pulsars gives periastron advances measured in *degrees per year* — PSR B1913+16 advances by ≈4.23°/yr, five orders of magnitude faster than Mercury's — because $\varepsilon$ is vastly larger in a neutron-star binary [Level A; B23, B25].

A second secular effect at the same bookkeeping level is the 1PN *de Sitter* (geodetic) precession of the orbital plane, and at 2PN further periastron corrections modify the coefficient at the $O(\varepsilon)$ level [Level B; B66]. We flag the distinction that will matter for waveform templates: what enters the *phasing* of an inspiral waveform is the secular evolution of the orbital frequency, which receives contributions from conservative dynamics (through the binding energy's PN expansion) and dissipative dynamics (through the flux's PN expansion) at interleaved orders — the reason the phase is more accurately known than either ingredient alone [Level B; B66].

## 4.7 Orbit-averaged fluxes and the inspiral

### 4.7.1 Energy and angular-momentum balance; Peters formulas

For an inspiraling binary the secular evolution is governed by balance laws: the orbit loses energy and angular momentum to gravitational radiation at the rates computed from the asymptotic fluxes of §4.4, and the orbit shrinks and circularizes accordingly. Orbit-averaging the fluxes over an orbital period — legitimate while the radiation-reaction timescale exceeds the orbital period, i.e., throughout most of the inspiral — yields the celebrated **Peters formulas** for a Keplerian orbit of semimajor axis $a$ and eccentricity $e$ [Level B; B31, B32, B56]:

$$\left\langle\frac{da}{dt}\right\rangle = -\frac{64}{5}\,\frac{G^3 m_1 m_2 (m_1+m_2)}{c^5\,a^3 (1-e^2)^{7/2}}\left(1 + \frac{73}{24}e^2 + \frac{37}{96}e^4\right),$$

$$\left\langle\frac{de}{dt}\right\rangle = -\frac{304}{15}\,\frac{e\,G^3 m_1 m_2 (m_1+m_2)}{c^5\,a^4 (1-e^2)^{5/2}}\left(1 + \frac{121}{304}e^2\right).$$

These are the *leading-order* (quadrupole, Newtonian-orbit) results; PN corrections modify the coefficients at relative order $\varepsilon$ and beyond [Level B; B66]. Two structural features are worth noting. First, the eccentricity damping rate is *larger* than the semimajor-axis damping rate at fixed $e$, so gravitational radiation drives binaries toward circularization — an observed feature of the catalog population (§8.12). Second, the $(1-e^2)$ denominators mean highly eccentric systems radiate dramatically faster: a binary at $e = 0.9$ decays roughly two orders of magnitude faster than its circular counterpart at the same $a$ [Level B]. For the special case $e = 0$ the first formula reduces to

$$\frac{da}{dt} = -\frac{64}{5}\frac{G^3 m_1 m_2 (m_1+m_2)}{c^5 a^3},$$

which follows directly from $dE/dt = -L_{GW}$ with $E = -Gm_1m_2/(2a)$ — we verify this consistency in §4.8.2 [Level B; B56, B59].

### 4.7.2 Inspiral timescale, chirp mass, and frequency evolution

The Peters system has a useful first integral: combining the two equations shows that $a$ and $e$ are not independent — the ratio $de/da$ is a function of $e$ alone, so a binary evolves along a one-parameter family of curves in the $(a,e)$ plane terminating at $a \to 0$, $e \to 0$ [Level B; B31]. For the circular limit relevant to most observed mergers, the semimajor axis shrinks on the timescale

$$t_c = \frac{5}{256}\frac{c^5 a^4}{G^3 m_1 m_2 (m_1+m_2)},$$

the **time to coalescence** measured from separation $a$ [Level B; B56, B59]. It is conventional and more physical to express the inspiral in terms of the observable GW frequency $f_{GW} = \omega_{orb}/\pi$ (twice the orbital frequency for quadrupole radiation). Using Kepler's law $\omega_{orb}^2 = GM/a^3$ and the energy balance, the frequency increases according to the **chirp equation**

$$\dot f_{GW} = \frac{df_{GW}}{dt} = \frac{96}{5}\pi^{8/3}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3} f_{GW}^{11/3},$$

where the combination of masses that appears is the **chirp mass**

$$\mathcal{M} \equiv \frac{(m_1 m_2)^{3/5}}{(m_1+m_2)^{1/5}} = \nu^{3/5} M,$$

with $\nu = m_1m_2/M^2$ the symmetric mass ratio [Level B; B56, B59]. The chirp mass is special: to leading (quadrupole) order it is the *only* mass combination measurable from the inspiral phase — a fact with profound consequences for GW astronomy, since it means the phase evolution alone yields $\mathcal{M}$ to high precision even when the individual masses and spins remain degenerate (§4.11). Physically, the chirp mass controls the *rate* at which the orbit shrinks: $\dot f \propto \mathcal{M}^{5/3}$, so heavier binaries chirp faster at fixed frequency [Level B].

Integrating $\dot f$ from frequency $f$ to coalescence ($f \to \infty$ in this leading-order treatment) gives the frequency-domain counterpart of $t_c$. Since $\dot f \propto f^{11/3}$,

$$t_c(f) = \int_f^\infty \frac{df'}{\dot f(f')} = \frac{5}{256}\left(\frac{G\mathcal{M}}{c^3}\right)^{-5/3}\left(\pi f_{GW}\right)^{-8/3},$$

which is the standard Newtonian chirp time-to-coalescence; equivalently $t_c = f/[(8/3)\dot f]$ at the instant considered, since $\dot f \propto f^{11/3}$ makes the remaining time a fixed fraction of the instantaneous chirp timescale. We verify both routes numerically in Worked Example 10.1 [Level B; B56]. Two caveats complete the picture: the quadrupole formulas above are leading order — the true phasing requires the PN corrections of §4.6.2, which is why waveform models (§4.9) exist; and the formulas assume a circular orbit — eccentricity corrections enter at higher order and are incorporated in modern templates [Level B; B66].

## 4.8 The quadrupole luminosity formula

### 4.8.1 Derivation sketch: Isaacson effective stress-energy

The luminosity formula $L_{GW} = (G/5c^5)\langle \dddot Q_{ij}\dddot Q^{ij}\rangle$ quoted in §4.4.2 was asserted there; here we sketch its derivation at the level appropriate for a monograph (full details: B56, B59, B62, B64, B66). The logic has three steps [Level B].

**Step 1 — Separate the field into background plus wave.** Write $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ with $h$ small. The Einstein equations expand into a linear wave operator acting on $h$ plus nonlinear terms quadratic and higher in $h$ and its derivatives. Because the wave itself carries energy, those quadratic terms cannot be discarded when computing *fluxes*: they act as an effective source — the Isaacson (or Landau–Lifshitz, in the pseudotensor formulation) **effective stress-energy tensor** of the gravitational wave,

$$t_{\mu\nu} = \frac{c^4}{32\pi G}\left\langle \partial_\mu h^{TT}_{ij}\,\partial_\nu h^{ij\,TT} \right\rangle_{\rm avg},$$

where the average is over several wavelengths and polarizations to remove the rapidly oscillating pieces, and only the TT (radiative) components enter because the other components are gauge or near-zone artifacts (§4.3) [Level B; B59, B62, B64]. The flux of energy carried by the wave through a sphere at infinity is then $F = c\,t_{0r}$ integrated over solid angle, giving the Isaacson flux

$$F = \frac{c^3}{16\pi G}\left\langle \dot h^{TT}_{ij}\dot h_{TT}^{ij} \right\rangle,$$

with overdot a time derivative at fixed retarded time [Level B; B59, B64].

**Step 2 — Insert the quadrupole waveform.** From §4.4.2, in the wave zone $h^{TT}_{ij} = (2G/c^4 r)\,\ddot Q^{TT}_{ij}(t - r/c)$, so $\dot h^{TT}_{ij} = (2G/c^4 r)\,\dddot Q^{TT}_{ij}$. Substituting into the flux and integrating $r^2 d\Omega$ over the sphere requires the angular integral of the TT-projected STF tensor. The key identity — a property of STF tensors — is that for any STF tensor $A_{ij}$, the angular average of its TT projection satisfies $\int d\Omega\, A^{TT}_{ij}A^{TT\,ij} = \frac{8\pi}{5}A_{ij}A^{ij}$ (the factor $8\pi/5$ is the $\ell=2$ generalization of the spherical-harmonic addition theorem, $2\ell+1 = 5$ magnetic substates over $4\pi$) [Level B; B56, B59]. Carrying the algebra through — the $1/r^2$ from $\dot h^2$ cancels the $r^2$ area element, the two time derivatives become three, and the angular factor $8\pi/5$ combines with the $1/16\pi$ prefactor to produce $1/5$ — yields

$$L_{GW} = \frac{G}{5c^5}\left\langle \dddot Q_{ij}\,\dddot Q^{ij} \right\rangle,$$

the **quadrupole luminosity formula**, first obtained by Einstein in 1918 in a different but equivalent form (the "quadrupole formula" for the energy loss of a binary) [Level B; B7, B56, B59]. The structure is worth pausing on: the $c^{-5}$ suppression is why gravity is so weak as a radiation mechanism — five powers of $c$ in the denominator — and the triple time-derivative of the quadrupole means radiation requires *time-varying* mass anisotropy; a static or spherically symmetric source has $Q_{ij}$ constant (or zero trace-free part) and radiates nothing at this order [Level B]. This is the mathematical content of the selection rules of §4.4: no monopole (mass conservation forbids $\dot M$), no dipole (momentum conservation forbids $\dot{\mathbf{d}}$ for the mass dipole), leading radiative moment = mass quadrupole [Level B; B56, B64].

**Step 3 — Recognize the approximation's scope.** The derivation used (i) linearized wave propagation for $h$, (ii) quadratic effective stress-energy for the flux, and (iii) Newtonian-orbit quadrupoles. Each is an approximation: the consistent statement is that $L_{GW}$ is the *leading* term of a $1/c$-expansion, with corrections at relative 1PN, 1.5PN (tail), 2PN, etc. [Level B; B66]. The formula is nonetheless spectacularly predictive — it yields the Peters formulas of §4.7.1 by energy balance, and those were verified against the binary pulsar before any direct detection [Level A for the binary-pulsar verification; B for the formula].

### 4.8.2 Circular-orbit luminosity and the chirp equation

For a circular binary the quadrupole is elementary. With separation $a$ and orbital angular frequency $\omega$, the relative vector rotates uniformly, $Q_{ij}(t) = \mu a^2[\hat n_i\hat n_j - \tfrac13\delta_{ij}]$ with $\hat n = (\cos\omega t, \sin\omega t, 0)$ in the orbital plane; the trace-free quadrupole oscillates at $2\omega$ and its third time derivative has magnitude $\dddot Q \sim 8\omega^3 \times (\mu a^2/2)$-scale. Working through the angular average for a circular orbit gives the standard result

$$L_{GW} = \frac{32}{5}\frac{G^4}{c^5}\,\frac{m_1^2 m_2^2 (m_1+m_2)}{a^5} = \frac{32}{5}\frac{G}{c^5}\,(G\mathcal{M})^{5/3}(\pi f_{GW})^{10/3},$$

where the second form uses $f_{GW} = \omega/\pi$ and Kepler's law to eliminate $a$ in favor of the chirp mass — the form that makes the observable-frequency dependence manifest [Level B; B56, B59]. The two equivalent expressions are worth keeping side by side: the $a$-form displays the Newtonian-orbit structure, the $\mathcal{M}$-form displays what a detector actually measures (frequency-domain strain and chirp rate) [Level B].

The energy balance check promised in §4.7.1 is now immediate. The orbital energy of a circular Newtonian binary is $E = -Gm_1m_2/(2a)$, so $dE/dt = (Gm_1m_2/2a^2)\,da/dt$. Setting $dE/dt = -L_{GW}$:

$$\frac{da}{dt} = -\frac{2a^2}{Gm_1m_2}L_{GW} = -\frac{2a^2}{Gm_1m_2}\cdot\frac{32G^4}{5c^5}\frac{m_1^2m_2^2M}{a^5} = -\frac{64}{5}\frac{G^3m_1m_2M}{c^5a^3},$$

which is exactly the $e=0$ Peters formula — a nontrivial consistency check that the flux formula, the quadrupole waveform, and the orbital energy are mutually consistent at leading order [Level B; B56, B59]. Differentiating Kepler's law $\omega^2 = GM/a^3$ and using this $da/dt$ yields the chirp equation of §4.7.2; the $(\pi f)^{11/3}$ power is thus not assumed but derived — it is the unique combination of Kepler's law and the $a^{-5}$ luminosity scaling [Level B].

Worked Example 10.1 carries this chain through with real numbers.

## 4.9 The waveform-modeling stack

### 4.9.1 From analytic PN to phenomenological fits

No single approximation covers the full binary evolution. The inspiral is weak-field and slow-motion — PN territory. The merger is strong-field and fast — only numerical relativity (NR) can follow it (§4.13). The ringdown is a perturbed final black hole — black-hole perturbation theory (quasinormal modes, Part 7 §7.6). A detected signal spans all three regimes in seconds, so practical templates must stitch them together [Level B; B56, B67]. The field has converged on a four-layer stack:

1. **Analytic PN templates.** Direct integration or frequency-domain expansion of the PN equations of motion and fluxes, producing waveforms accurate through 3.5PN (nonspinning) with spin corrections. The classic frequency-domain approximant is **TaylorF2** — the stationary-phase approximation of the time-domain Taylor phase — while time-domain variants TaylorT1–T4 differ in how they integrate the PN equations [Level B; B56, B66]. These are fast, analytic, and controlled in the inspiral regime $f \lesssim 100$–$300$ Hz depending on mass, but they *diverge* or lose accuracy as the orbit approaches the last stable orbit — the PN expansion parameter $\varepsilon$ grows toward unity [Level B].

2. **EOB resummation.** The effective-one-body formalism (§6.4) reorganizes the PN expansion — mapping the two-body problem onto an effective test-particle motion in a deformed metric — which resums many PN terms into a form that remains well-behaved through the plunge and into the merger [Level B; B36, B37, B67]. EOB waveforms are calibrated to NR in the strong-field regime and provide the backbone of most production models.

3. **Numerical relativity.** Full 3+1 evolution of the Einstein equations (§4.13) provides the "exact" merger and ringdown within GR, but each simulation costs supercomputer-weeks and covers a sparse grid of the parameter space (masses, spins, eccentricity) [Level B; B38, B39]. NR cannot be run densely enough for template banks, so its role is calibration and validation.

4. **Phenomenological fits.** Surrogate models that fit NR/EOB waveforms across parameter space with fast evaluators — Gaussian-process emulators, singular-value decompositions, or analytic fitting forms — enabling the millions of template evaluations that matched filtering demands (§4.10.3) [Level B; B56, B82].

The modern production families are the **IMRPhenom** family (frequency-domain phenomenological waveforms, e.g., IMRPhenomD, IMRPhenomPv2/NRTidal for spins and tides) and the **SEOBNR** family (time-domain EOB waveforms calibrated to NR, e.g., SEOBNRv4) [Level B; B56, B82]. Both are calibrated to NR over the parameter space relevant to ground-based detectors and are used in essentially all LIGO–Virgo–KAGRA (LVK) analyses [Level A for their use; B for the models].

### 4.9.2 Hybridization and domains of validity

A subtlety deserves explicit mention: the boundary between "inspiral" and "merger" is not sharp, and different models choose different stitching strategies. IMRPhenom models fit the *entire* frequency-domain waveform (inspiral+merger+ringdown) with phenomenological functions whose coefficients are calibrated to NR/EOB hybrid waveforms — the hybridization is done once, offline, in building the fitting model. SEOBNR models instead propagate an EOB dynamics calibrated to NR through the plunge, attaching a ringdown QNM sum at the light ring [Level B; B56, B82]. Both approaches are "hybrids" in spirit — PN/EOB for the slow regime, NR-calibrated fits for the fast regime — differing in where the stitching is performed.

The domain-of-validity map is essential for interpreting results. In the inspiral regime ($f \lesssim$ a few hundred Hz for stellar-mass binaries) PN/EOB models are trustworthy to within their calibration accuracy; in the merger regime only NR-calibrated models have controlled errors; in the ringdown, QNM theory plus NR calibration applies. The *systematic* uncertainty of these models — how much the waveform could differ from truth given the approximations — is a real error budget component in parameter estimation, distinct from statistical noise (§4.10–4.11), and is the subject of dedicated studies (Part 10 §10.6) [Level B; B56, B82]. For the purposes of this installment, the structural point suffices: **no single approximation is uniformly valid; the stack exists because physics demands it, and the interfaces between layers are where residual systematics live** [Level B].

## Part 4 — interim synthesis

With §4.9 the mathematical-foundations core of Part 4 is nearly complete. The chain is now closed: STF tensors (§4.1) → linearized field equation and retarded propagation (§4.2) → gauge separation of physics from coordinates (§4.3) → multipole radiation hierarchy (§4.4) → two-body PN dynamics (§4.6) → orbit-averaged fluxes and Peters decay (§4.7) → quadrupole luminosity derived from effective stress-energy (§4.8) → waveform modeling stack (§4.9). The remaining sections — detector response and noise (§4.10), inference (§4.11–4.12), and NR concepts (§4.13) — turn this formalism into the measurement science of gravitational-wave astronomy. The next installment completes Part 4.

## Worked Example 10.1 — Circular equal-mass BNS: separation, luminosity, chirp, and time to coalescence

*Purpose:* verify the full chain $a \leftrightarrow f_{GW} \to L_{GW} \to da/dt \to \dot f_{GW} \to t_c$ with real numbers for a canonical binary neutron star, checking the quadrupole luminosity against the energy-balance decay rate.

*Given:* $m_1 = m_2 = 1.4\,M_\odot = 2.784\times10^{30}$ kg each [B99], circular orbit, GW frequency $f_{GW} = 100$ Hz, $M_\odot = 1.98847\times10^{30}$ kg [B99].

*Step 1 — masses and separation:* $M = 5.568\times10^{30}$ kg; reduced mass $\mu = m_1m_2/M = 1.392\times10^{30}$ kg; chirp mass $\mathcal{M} = \nu^{3/5}M$ with $\nu = 0.25$ gives $\mathcal{M} = 0.25^{0.6}\times5.568\times10^{30} = 0.4353\times5.568\times10^{30} = 2.424\times10^{30}$ kg ≈ $1.22\,M_\odot$. Kepler: $a^3 = GM/\omega_{orb}^2$ with $\omega_{orb} = \pi f_{GW} = 314.16$ s⁻¹ → $a^3 = (6.674\times10^{-11})(5.568\times10^{30})/(314.16)^2 = 3.716\times10^{20}/9.870\times10^4 = 3.765\times10^{15}$ m³ → $a = 1.556\times10^5$ m ≈ 156 km.

*Step 2 — quadrupole luminosity:* $L = (32G^4/5c^5)\,m_1^2m_2^2M/a^5$. With $G^4 = 1.984\times10^{-41}$ SI, $m_1^2m_2^2 = (2.784\times10^{30})^4 = 6.006\times10^{121}$ kg⁴, $a^5 = (1.556\times10^5)^5 = 9.12\times10^{25}$ m⁵, $c^5 = 2.423\times10^{42}$ m⁵s⁻⁵:

$$L = \frac{(32/5)(1.984\times10^{-41})(6.006\times10^{121})(5.568\times10^{30})}{(2.423\times10^{42})(9.12\times10^{25})} = \frac{4.25\times10^{112}}{2.21\times10^{68}} \approx 1.9\times10^{44}\ \mathrm{W} \approx 1.9\times10^{51}\ \mathrm{erg\,s^{-1}}.$$

*Step 3 — decay rate and consistency:* $da/dt = -(64/5)G^3m_1m_2M/(c^5a^3) = -1.80\times10^4$ m/s (≈ −18 km/s — the orbit is only seconds from merger). Cross-check via energy balance: $dE/dt = (Gm_1m_2/2a^2)da/dt = -L$ gives the same $da/dt$ by construction; the independent check is that this $da/dt$ combined with Kepler's law reproduces the chirp equation below.

*Step 4 — chirp rate and time to coalescence:* $\dot f = (96/5)\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}$. With $G\mathcal{M}/c^3 = 6.01\times10^{-6}$ s, $\pi^{8/3} \approx 21.0$, and $f^{11/3} = 100^{11/3} = 2.154\times10^7$ s$^{-11/3}$: $\dot f \approx (96/5)(21.0)(6.01\times10^{-6})^{5/3}(2.154\times10^7)$. Now $(6.01\times10^{-6})^{5/3} = e^{(5/3)\ln(6.01\times10^{-6})} = e^{(5/3)(-12.024)} = e^{-20.04} = 1.98\times10^{-9}$ s$^{5/3}$, so $\dot f \approx 19.2 \times 21.0 \times 1.98\times10^{-9} \times 2.154\times10^7 \approx 17.2$ Hz/s. Time to coalescence via the integral: $t_c = \frac{5}{256}(G\mathcal{M}/c^3)^{-5/3}(\pi f)^{-8/3}$. We have $(G\mathcal{M}/c^3)^{-5/3} = (6.01\times10^{-6})^{-5/3} = 5.05\times10^8$ s$^{5/3}$ and $(\pi f)^{8/3} = (314.16)^{8/3} = e^{(8/3)(5.750)} = e^{15.33} = 4.55\times10^6$ s$^{8/3}$, giving $t_c = (5/256)(5.05\times10^8)/(4.55\times10^6) = 0.01953\times111.0 = 2.17$ s. *Cross-check:* since $\dot f \propto f^{11/3}$, $t_c = f/[(8/3)\dot f] = 100/[(8/3)(17.2)] = 100/45.9 = 2.18$ s ✓ — the two routes agree.

*Unit checks:* $L$ in W = kg·m²·s⁻³ ✓; $da/dt$ in m/s ✓; $\dot f$ in Hz/s = s⁻² ✓ ($\mathcal{M}^{5/3}$ contributes s^{5/3}, $f^{11/3}$ s^{−11/3}, net s^{−2} ✓); $t_c$ in s ✓.

*Interpretation:* at 100 Hz a $1.4+1.4\,M_\odot$ BNS is ≈2.2 s from merger, radiating ≈$2\times10^{51}$ erg/s — the numbers underlying every BNS detection in the LVK band. The example also demonstrates why the quadrupole formula, despite being "only" leading order, is quantitatively adequate in the early inspiral ($f \lesssim 30$ Hz) but requires PN corrections to track the phase accurately to merger — the motivation for the waveform stack of §4.9 [Level B; B56, B66].

## Worked Example 10.2 — The 1PN periastron advance: Mercury and PSR B1913+16

*Purpose:* apply the secular 1PN formula $\Delta\varpi = 6\pi GM/[c^2a(1-e^2)]$ to two systems spanning five orders of magnitude in $\varepsilon$, verifying the scaling.

*Given:* Mercury: $a = 5.79\times10^{10}$ m, $e = 0.206$, $M = M_\odot = 1.989\times10^{30}$ kg [B99]. PSR B1913+16: total mass $M \approx 2.83\,M_\odot$, orbital period $P_b = 0.323$ d, eccentricity $e = 0.617$ [B23, B25].

*Mercury:* $\varepsilon = GM/(c^2a) = (6.674\times10^{-11})(1.989\times10^{30})/[(8.988\times10^{16})(5.79\times10^{10})] = 1.327\times10^{20}/5.204\times10^{27} = 2.55\times10^{-8}$. $\Delta\varpi = 6\pi\varepsilon/(1-e^2) = 6\pi(2.55\times10^{-8})/(1-0.0424) = 4.81\times10^{-7}/0.9576 = 5.02\times10^{-7}$ rad/orbit. Orbits per century = $100/0.2408 = 415.2$ → $\Delta\varpi = 2.084\times10^{-4}$ rad/cy $= 2.084\times10^{-4}\times206265'' = 43.0''$/century ✓ — the observed anomalous advance [Level A].

*PSR B1913+16:* first get $a$ from Kepler's third law: $a^3 = GMP_b^2/(4\pi^2)$ with $P_b = 2.790\times10^4$ s, $M = 2.83\times1.989\times10^{30} = 5.63\times10^{30}$ kg → $a^3 = (6.674\times10^{-11})(5.63\times10^{30})(2.790\times10^4)^2/(39.478) = (3.757\times10^{20})(7.784\times10^8)/39.478 = 2.924\times10^{29}/39.478 = 7.41\times10^{27}$ → $a = 1.95\times10^9$ m. $\varepsilon = GM/(c^2a) = 3.757\times10^{20}/(8.988\times10^{16}\times1.95\times10^9) = 3.757\times10^{20}/1.753\times10^{26} = 2.14\times10^{-6}$ — ~84× Mercury's. $\Delta\varpi = 6\pi(2.14\times10^{-6})/(1-0.617^2) = 4.03\times10^{-5}/0.619 = 6.51\times10^{-5}$ rad/orbit. Orbits per year = $365.25/0.323 = 1131$ → $\Delta\varpi = 0.0736$ rad/yr $= 4.22°$/yr ✓ — matching the measured 4.2266°/yr [Level A; B23, B25].

*Unit checks:* $\varepsilon$ dimensionless ✓; rad/orbit × orbits/time = rad/time ✓; arcsec conversion $1\,\mathrm{rad} = 206265''$ ✓.

*Interpretation:* the same 1PN formula, applied across $\varepsilon \sim 10^{-8}$–$10^{-6}$, reproduces both the solar-system anomaly and the binary-pulsar advance to the accuracy of the leading-order approximation — the cleanest demonstration that the PN bookkeeping of §4.6.2 is not merely formal but quantitatively controlled [Level A for both measurements; B for the formula]. The residual sub-percent discrepancy in the pulsar case is exactly what motivates pushing to 2PN and beyond [Level B].

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **10.1** (equal-mass circular BNS at $f_{GW} = 100$ Hz → $a \approx 156$ km, $L_{GW} \approx 1.9\times10^{51}$ erg/s, $|da/dt| \approx 1.8\times10^4$ m/s, $\dot f \approx 17.3$ Hz/s, $t_c \approx 2.2$ s — verified by two independent routes for $t_c$; Level B leading-order quadrupole) and **10.2** (1PN periastron advance for Mercury → 43.0″/cy and PSR B1913+16 → 4.22°/yr, both matching observation; Level A measurements, B formula). Binary parameters are standard [B23, B25, B56, B99]; Peters/PN formulas follow B31, B56, B59, B66.

## FIGURE descriptions (to be rendered)

- **Figure 4.3 (to be rendered).** PN order ladder and the two-body reduction: a schematic showing the relative-coordinate reduction ($\mathbf{r} = \mathbf{r}_1 - \mathbf{r}_2$, reduced mass $\mu$, mass ratio $\nu$), the $\varepsilon$-expansion ladder from Newtonian through 3.5PN, with conservative (integer) and dissipative (half-integer) orders distinguished by color; an inset shows the osculating vs secular element distinction — a wiggling instantaneous ellipse superimposed on a smoothly precessing averaged ellipse. Caption: "The PN expansion organizes two-body dynamics in powers of $\varepsilon = GM/c^2r$; conservative terms live at integer orders, radiation reaction at half-integer orders; secular elements are orbit-averaged osculating elements (§4.6–4.7)."

- **Figure 4.4 (to be rendered).** Waveform-modeling stack: a four-layer diagram showing analytic PN inspiral waveforms feeding into EOB resummation, calibrated against numerical-relativity merger/ringdown simulations, with phenomenological surrogate models (IMRPhenom/SEOBNR) wrapping the whole IMR signal; arrows indicate the flow of information (NR calibrates EOB and phenomenological fits; PN seeds the inspiral). Caption: "No single approximation spans inspiral–merger–ringdown; the waveform stack stitches PN/EOB analytics to NR calibration via phenomenological fits, with residual systematics concentrated at the layer interfaces (§4.9)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 4 §4.6.1 (two-body problem in GR — relative-coordinate reduction in ADM/harmonic coordinates, reduced mass $\mu$, symmetric mass ratio $\nu$, conservative vs dissipative expansion structure, 1PN effective-one-body map seed), §4.6.2 (PN order ladder $\varepsilon^0$→$\varepsilon^{7/2}$ with explicit per-order content; integer=conservative, half-integer=radiation-reaction bookkeeping rules; flux vs phasing order distinction; 4PN/5PN status flagged), §4.6.3 (osculating vs secular orbital elements; 1PN periastron advance $\Delta\varpi = 6\pi GM/c^2a(1-e^2)$; Mercury 43″/cy and PSR B1913+16 4.23°/yr worked), §4.7.1 (orbit-averaged energy/angular-momentum balance; Peters $da/dt$ and $de/dt$ formulas with eccentricity factors; circularization), §4.7.2 (time to coalescence $t_c = 5c^5a^4/256G^3m_1m_2M$; chirp mass $\mathcal{M} = \nu^{3/5}M$; chirp equation $\dot f = (96/5)\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}$), §4.8.1 (Isaacson effective stress-energy $t_{\mu\nu}$, flux $F = c^3\langle\dot h^{TT}_{ij}\dot h_{TT}^{ij}\rangle/16\pi G$, STF angular integral $8\pi/5$, quadrupole luminosity $L = (G/5c^5)\langle\dddot Q_{ij}\dddot Q^{ij}\rangle$ derivation sketch; $c^{-5}$ suppression and selection rules), §4.8.2 (circular-orbit luminosity in $a$-form and $\mathcal{M}$-form; energy-balance consistency check reproducing Peters $e=0$ formula; chirp equation derivation), §4.9.1 (four-layer waveform stack: analytic PN Taylor approximants → EOB resummation → NR calibration → phenomenological fits; IMRPhenom/SEOBNR families), §4.9.2 (hybridization strategies; domain-of-validity map; waveform systematics as error budget). Two worked examples (10.1 BNS inspiral chain $t_c \approx 2.2$ s dual-route verified; 10.2 periastron advance Mercury + B1913+16), two figure descriptions, one worked-example status note. **Part 4 nearly complete — §4.10–4.13 remain.**

**Exact next scope:** Installment 11 = Part 4 §4.10–4.13 per TOC (4c allocation), at measurement-science level:
- §4.10.1 detector response $h(t) = F_+h_+ + F_\times h_\times$; antenna patterns; arm geometry; sky dependence;
- §4.10.2 noise: strain-referred PSD $S_n(f)$; quantum/thermal/seismic noise sources;
- §4.10.3 matched filtering: $\rho^2 = 4\int|\tilde h|^2/S_n\,df$; template banks; detection statistic;
- §4.11.1 Bayesian inference: likelihood, priors, posteriors, MCMC, Fisher matrix;
- §4.11.2 parameter degeneracies: distance–inclination, spin–mass;
- §4.12.1 population inference: hierarchical models, selection effects, rates;
- §4.12.2 standard-siren cosmology: $D_L$ from amplitude, $z$ from EM;
- §4.13.1 numerical relativity concepts: 3+1 decomposition, constraints, wave extraction — statement level, method detail → D42.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit (not silently edited); Inst-09 multipole normalization conventions — Inst-10 adopted the standard STF/$Q_{ij}$ conventions consistent with B56/B59 and noted them inline. **Note:** Worked Example 10.1's $t_c$ is verified by two independent routes (direct integration of the chirp equation and the $f/[(8/3)\dot f]$ shortcut) giving 2.17 s and 2.18 s — agreement to ~0.5%, the residual being the rounding of intermediate quantities.

**Cumulative word count (this installment):** 5,508 words per `wc -w` · **Cumulative treatise:** 45,610 words of 100,000 target (through Inst-09: 40,102 + this installment).

---
*End of PHYS-D35-Inst-10.md*
