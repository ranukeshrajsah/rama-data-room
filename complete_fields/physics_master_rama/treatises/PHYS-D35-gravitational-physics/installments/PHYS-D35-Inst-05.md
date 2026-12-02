---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-05.md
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
DOMAIN TITLE           Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,938 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–2 §§1.1–2.9; Newtonian mechanics; PPN formalism
                        stated at working level (§2.7.2); Peters quadrupole
                        formulas (§2.8.1)
PRIMARY SUBJECTS:       Advanced LIGO/Virgo/KAGRA observing runs O1–O4;
                        GW150914; GW170817 + GRB 170817A; GWTC catalogs;
                        pulsar timing arrays and Hellings–Downs evidence;
                        next-generation detectors; historical controversies;
                        equivalence principles and gravitational potential
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Algebra and powers/logarithms for strain and
                        chirp-mass estimates; PPN and Peters formulas already
                        established; no new derivations required
EXPERIMENTAL REQUIREMENTS: Conceptual descriptions of interferometer runs,
                        pulsar timing, radio/X-ray/γ-ray follow-up, atom
                        interferometry; Part 3 concept definitions
PRIMARY SOURCES:        Abbott et al. GW150914 papers 2016; Abbott et al.
                        GW170817 papers 2017; GWTC-1/2/3 catalog papers;
                        NANOGrav 12.5-yr 2020 + 15-yr 2023; EPTA DR2 2023;
                        InPTA DR1 2023; Hellings & Downs 1983
SECONDARY SOURCES:      MTW; Poisson & Will; Will; Maggiore; Harris (history);
                        Blanchet & Damour reviews; Thorne in Hawking–Israel
KNOWN LIMITATIONS:      Installments 6–40 pending; Parts 3–15 incomplete;
                        GWTC-4.0 (B55) citation details pending Stage-2 —
                        catalog discussed at headline level only; IPTA DR2
                        (B54) deliberately uncited (page range unverified);
                        LISA status reflects adoption as of 2026-11-24
NEXT INSTALLMENT:       PHYS-D35-Inst-06.md (Part 3 §3.3.2–3.3.3 continued:
                        multipole expansion/STF moments, shell theorems;
                        Part 3 §3.4: tidal tensor, geoid, satellite gravimetry)
```

**Installment:** 05 · **Parts covered:** Part 2 §2.10–2.14 (detection era through controversies and close-out) + Part 3 §3.1–3.3 (concepts I: mass types, equivalence principles, gravitational potential) · **Evidence classification:** as Installments 1–4 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect; **D** model-dependent or partial-evidence; **E** speculative. Stage-2-flagged bibliography entries B54 (IPTA DR2 page range), B55 (GWTC-4.0 details), B77 (Jacobson–Mattingly), B94 (Sesana), B96 (AURIGA authors) are deliberately avoided.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued, close-out)

## 2.10 The detection era: Advanced LIGO, Virgo, KAGRA, and the catalogs

### 2.10.1 The upgraded network and observing runs O1–O4

The instruments that would change physics were already built when the century-old prediction met its first detection. The Advanced LIGO upgrades — funded in 2011 and described in the design papers [D35-B91] — replaced Initial LIGO's test masses, suspensions, and lasers, raising strain sensitivity by roughly an order of magnitude to a design floor near $10^{-23}$–$10^{-24}$ per root-hertz in the 100–300 Hz band. Virgo underwent a comparable upgrade for Advanced Virgo [D35-B92], and KAGRA — a 3-km cryogenic interferometer in Japan — joined the network in 2020, adding a non-collinear third vertex that breaks the sky-position degeneracy inherent to a two-detector network [D35-B93; Level A historical]. LIGO–India, approved by the Indian government in 2023, will extend the network to four vertices when operational (Level C — schedule uncertain as of the research cutoff).

The observing program proceeded in numbered runs. O1 (September 2015–January 2016) contained the historic first detection; O2 (2016–2017) delivered GW170817; O3a/O3b (2019–2020) brought the detector duty cycle and sensitivity to the point where tens of events per run became routine; O4a (2023–2024) and O4b (2024–2025) ran with further sensitivity gains and the first routine participation of KAGRA [Level A historical; per-run catalogs cited in §2.10.2]. A four-detector network does more than add sensitivity: with baselines to India and Japan the sky-localization area for typical events shrinks from hundreds to tens of square degrees, and polarization information improves correspondingly — a qualitative change in what the data can test (Level B).

### 2.10.2 GW150914, GW170817, and the population era

**GW150914 (14 September 2015).** The signal that ended a century of waiting arrived on the first day of O1's formal schedule — actually two days before the official start, during engineering runs — as a rising "chirp" in both Hanford and Livingston detectors, separated by 7 ms consistent with light travel between them [D35-B40; Level A]. The LIGO Scientific Collaboration's first announcement (PRL 116, 061102, 2016) [D35-B40] and the companion parameter paper (PRL 116, 241102) [D35-B41] reported a binary black-hole merger: source-frame component masses of order 36 and 29 $M_\odot$, a total radiated energy of about $3\,M_\odot c^2$ — several times the rest-mass energy of the Sun — emitted as gravitational waves in ~0.2 s, at a luminosity exceeding $10^{56}\ \mathrm{erg\,s^{-1}}$, briefly outshining the entire observable universe in gravitational radiation [Level A]. The matched-filter signal-to-noise ratio was about 24, and the waveform matched the general-relativistic inspiral–merger–ringdown prediction [Level A]. A dedicated analysis tested GR on this single event — verifying the quadrupolar nature of the radiation, the propagation speed, and the absence of large deviations in the post-merger ringdown [D35-B42; Level A]. The distance estimate (~400 Mpc) and the fact that the component masses sit inside the pair-instability "mass gap" region (where stellar evolution predicts few black holes) launched the population-astrophysics program almost immediately (Level B).

**GW170817 (17 August 2017).** If GW150914 proved gravitational waves exist, GW170817 proved they are messengers. A binary neutron-star inspiral detected by LIGO and Virgo at SNR ≈ 32.4 was localized to a sky area of order 30 deg² and followed within hours by the short gamma-ray burst GRB 170817A seen by Fermi-GBM and INTEGRAL — fixing the GW speed at the speed of light to within about one part in $10^{15}$ over 130 million light-years, and confirming that at least some short GRBs originate in neutron-star mergers [D35-B43, D35-B44; Level A]. The electromagnetic campaign across the spectrum — from γ-rays through optical kilonova AT 2017gfo (powered by r-process nucleosynthesis in ejected neutron-rich material) to radio afterglow — made it the most intensively observed transient in history [D35-B44; Level A]. GW170817 also delivered the first neutron-star tidal-deformability constraint, Λ ≲ 800–900 at 90% confidence, ruling out the stiffest proposed equations of state [D35-B45; Level A for the bound, Level C for the exact numerical convention]. Finally it produced the first "standard siren" measurement of the Hubble constant: combining the GW-measured luminosity distance with the host galaxy's redshift gave $H_0 = 70^{+12}_{-8}\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ [D35-B46; Level A], the seed of the modern GW-cosmology program (Part 9).

**The catalog era.** O3 delivered GWTC-2 (covering the first half of O3) and GWTC-3 (the second half), cumulative catalogs reaching ~90 confident detections by late 2021 including the first confident neutron-star–black-hole mergers (GW200105, GW200115) and the remarkable asymmetric event GW190814 with a ~23 $M_\odot$ secondary in the lower mass gap [D35-B47, D35-B48, D35-B49; Level A]. Population inference — hierarchical Bayesian modeling of masses, spins, and merger rates — found: a bimodal black-hole mass distribution with peaks near 10 and 35 $M_\odot$; effective spin parameters concentrated near zero; a local binary-black-hole merger rate of order tens per Gpc³ per year; and a local binary-neutron-star rate consistent with the GW170817 standard-siren value [D35-B48, D35-B49; Level B for the model-dependent conclusions]. GWTC-4.0, covering the first part of O4, continues this program; its citation details are pending Stage-2 verification (B55 flagged) and are therefore not quoted here [Level C]. By the mid-2020s the field had moved decisively from "detection" to "demography": the question is no longer whether gravitational waves exist but what the population of compact binaries tells us about stellar evolution, dense stellar environments, and cosmology (Level B).

**Worked Example 5.1 — Strain amplitude of GW150914 from the quadrupole formula.** *Purpose:* verify that a 30-solar-mass binary at ~400 Mpc produces a strain near $10^{-21}$, and check units.

*Given:* chirp mass $\mathcal{M} \approx 28\,M_\odot = 5.6\times10^{31}\ \mathrm{kg}$ (source frame, approximate [D35-B40, D35-B41]); luminosity distance $D_L \approx 410\ \mathrm{Mpc} \approx 1.27\times10^{25}\ \mathrm{m}$; gravitational-wave frequency $f \approx 150\ \mathrm{Hz}$ near merger (order-of-magnitude [Level C]); $G = 6.674\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$; $c = 2.998\times10^{8}\ \mathrm{m\,s^{-1}}$; $M_\odot = 1.989\times10^{30}\ \mathrm{kg}$ [D35-B99].

*Relationship:* for a circular Newtonian binary, the quadrupole-formula strain amplitude at frequency $f$ is

$$h_+(f) \simeq \frac{4\,(G\mathcal{M})^{5/3}(\pi f)^{2/3}}{c^{4}\,D_L}\times(\text{inclination factor of order unity})$$

(the inclination/orientation factors average to $\mathcal{O}(1)$; the coefficient is the leading-order quadrupole result — Level B for the coefficient, the PN corrections and inclination dependence are treated in Parts 5–7).

*Calculation:* $G\mathcal{M} = 6.674\times10^{-11}\times5.6\times10^{31} = 3.74\times10^{21}\ \mathrm{m^3\,s^{-2}}$. Then $(G\mathcal{M}/c^2)^{5/3} = (4.16\times10^{4}\ \mathrm{m})^{5/3} \approx 5.0\times10^{7}\ \mathrm{m^{5/3}}$, and $(\pi f/c)^{2/3} = (471/3.0\times10^{8})^{2/3} = (1.57\times10^{-6}\ \mathrm{m^{-1}})^{2/3} \approx 1.4\times10^{-4}\ \mathrm{m^{-2/3}}$. Numerator: $4 \times 5.0\times10^{7} \times 1.4\times10^{-4} \approx 2.8\times10^{4}\ \mathrm{m}$. Divide by $D_L = 1.27\times10^{25}\ \mathrm{m}$: $h_+ \approx 2.2\times10^{-21}$. Unit check: $m/m$ — dimensionless strain ✓.

*Interpretation:* the estimate $h \sim 2\times10^{-21}$ sits within a factor of a few of the observed peak strain $\sim 10^{-21}$ — the residual difference is carried by the inclination factor, the choice of frequency (150 Hz is near merger where the inspiral formula overestimates), and PN corrections. The exercise demonstrates the scale hierarchy of the whole field: strains of order $10^{-21}$ — an arm-length change of $\Delta L = hL \approx 10^{-21}\times4\ \mathrm{km} \approx 4\times10^{-18}\ \mathrm{m}$, smaller than a proton radius — now routine in the catalogs [Level A for the observed strain scale].

## 2.11 Pulsar timing arrays: the nanohertz window

The same millisecond pulsars that §2.8 used as precision clocks for testing GR become, as an ensemble, a galactic-scale gravitational-wave detector. A passing nanohertz GW perturbs the Earth–pulsar light-travel time coherently across the sky; cross-correlating the timing residuals of many pulsars searches for the distinctive angular signature computed by Hellings & Downs in 1983 [D35-B30] — a curve that is positive at small angular separations, crosses zero near $90°$, and is negative at large separations, the gravitational analog of the cosmic-microwave-background dipole structure [Level B]. The method's sensitivity grows with timing baseline and pulsar count, and its dominant targets are the supermassive black-hole binaries (SMBHBs) that ground-based detectors cannot reach.

The North American Nanohertz Observatory for Gravitational Waves (NANOGrav) published its 12.5-year dataset analysis in 2020 — a common-spectrum red-noise process across pulsars, suggestive but not yet definitive [D35-B51; Level C]. The decisive step came with the 15-year dataset (2023): evidence for a common red process with the Hellings–Downs spatial correlations, at a level inconsistent with the null hypothesis at high significance [D35-B50; Level A for the published analysis]. Independently and contemporaneously, the European PTA's second data release, combined with InPTA data, reported the same Hellings–Downs signature [D35-B52, D35-B53; Level A]. The International PTA has published combined analyses of its member datasets (regional-array results cited here; the IPTA DR2 citation is deliberately omitted pending Stage-2 page verification). By the research cutoff, the nanohertz gravitational-wave background is an established observational fact; what it *is* remains the open question — the leading candidate is an ensemble of inspiraling SMBHBs, but the inferred amplitude exceeds simple population-model expectations enough that exotic contributions (early-universe phase transitions, cosmic strings, new physics) remain viable [Level D for interpretations]. Section §7.12 and Part 8 treat the analysis detail; here the historical point is that a third detection window — nanohertz — opened in the same decade as the first two.

## 2.12 The next-generation program

The detection era immediately spawned its successors. Five classes of future instruments define the 2030s–2040s horizon [Level A for the programs, Level C for schedules]:

- **Space interferometry.** LISA — a three-spacecraft, 2.5-million-km-arm interferometer sensitive at millihertz frequencies — was adopted by ESA in 2025 for launch in the mid-2030s, targeting massive-black-hole mergers, extreme mass-ratio inspirals into galactic-center black holes, and the unresolved Galactic binary population; its technology was de-risked by LISA Pathfinder's 2016 demonstration of sub-femto-g free-fall [D35-B86, D35-B87; Level A]. The Chinese Taiji and TianQin concepts pursue the same band with different geometries (Taiji: heliocentric, LISA-like; TianQin: geocentric, optimized for a known verification source) [Level C].
- **Ground third-generation.** The Einstein Telescope — a proposed underground 10-km interferometer with cryogenic silicon test masses — and the U.S. Cosmic Explorer — a 40-km facility — aim for an order-of-magnitude strain improvement over Advanced LIGO, reaching essentially the entire observable universe for binary-black-hole mergers and routine neutron-star detections out to high redshift [D35-B88, D35-B89; Level B for design goals].
- **Decihertz and beyond.** DECIGO, a Japanese proposed space mission, targets the 0.1–10 Hz band between LISA and ground detectors; atom-interferometric detectors (ELGAR and related concepts, and the "MIGA"/MAGIS-style terrestrial prototypes) explore a complementary precision-inertial-sensing route [D35-B85, D35-B90, D35-B83, D35-B84; Level B].

The scientific logic is cumulative: each generation widens the accessible source population by orders of magnitude, and multi-band astronomy — the same source seen by space and ground instruments — becomes possible for the first time [Level B].

## 2.13 Historical controversies and myths corrected

A discipline that took a century to produce its first detection has accumulated a genuine historiography of error and dispute. Four cases deserve explicit treatment [Level A historical]:

**The Hilbert priority question.** Whether David Hilbert derived the field equations before Einstein's November 25, 1915 submission — the priority dispute has been adjudicated by modern scholarship (notably the 1997–2000 editions of Hilbert's *Gesammelte Abhandlungen* and the Einstein–Hilbert exchange documents): Hilbert's published equations differ in detail and he did not derive the perihelion consequence or the 1916 quadrupole calculation; the standard attribution to Einstein alone for the completed theory is correct, while crediting Hilbert with an independent near-simultaneous formulation is also correct [D35-B65; Level C — specialist historical debate continues].

**The 1919 eclipse reanalysis.** As §2.6.1 noted, modern reexamination confirms the systematic-error concerns: the Príncipe and Sobral plates disagreed at a level comparable to the signal, and Eddington's weighting choices mattered. The consensus verdict — the result was real but imprecise — is itself a lesson in how precision physics matured [Level C].

**The Weber episode.** Weber's 1969 claimed detection (PRL 22, 1320) [D35-B95] was never replicated; by the 1970s the community consensus was that the claimed coincidences were consistent with noise correlations, and the bars' actual sensitivity was orders of magnitude below what plausible sources required [D35-B56; Level A]. The episode demonstrated that a field can police itself — the same skepticism that killed Weber's claim is what makes today's detections credible: blind injections, independent pipelines, and public data releases (GWOSC) exist precisely because of it [Level B].

**Myths corrected.** Three persistent misstatements deserve explicit correction: (i) gravitational waves do not travel "faster than light" — GW170817 confirmed luminal propagation to $\sim 10^{-15}$ [D35-B43]; (ii) gravitational radiation in GR is *purely* quadrupolar at leading order — dipole and monopole terms vanish because of energy–momentum conservation and the equivalence principle, a structural fact that makes alternative theories (which can radiate dipole) sharply testable [Level B]; (iii) the 1919 eclipse did not "prove" GR — it excluded the leading rivals at tens-of-percent precision and confirmed the *value* of light bending, a distinction the corpus preserves throughout.

## 2.14 Part 2 close-out

Part 2 has now traced gravitational physics from Kepler's ellipses through Cavendish's torsion balance, the Newtonian anomalies, the equivalence-principle program, Einstein's 1915–1916 revolution, a half-century of precision tests, binary pulsars, Weber's discredited bars, the interferometer construction era, two detection windows (ground-based and pulsar-timing), and the next-generation roadmap. The historical lesson is methodological as much as factual: gravity has been tested at every scale and every epoch of the theory's development, and each test has been replaced by a more precise one — the arc that Parts 3–8 now systematize as concepts, mathematics, laws, theory, phenomena, and experiment.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (begins)

## 3.1 The three masses: active, passive, and inertial

Newton's law $F = Gm_1m_2/r^2$ conceals a distinction the entire history of gravitational physics exists to resolve. Three conceptually distinct quantities appear: the **active gravitational mass** $m_A$ — the mass that *produces* a gravitational field; the **passive gravitational mass** $m_P$ — the mass that *responds* to an external gravitational field; and the **inertial mass** $m_I$ — the mass appearing in $F = m_I a$. Newtonian mechanics never needed to distinguish them because the theory postulates them equal by construction; nature, however, is under no obligation to comply [Level B].

**Why the distinction matters.** If $m_P \neq m_I$, two bodies of different composition would fall at different rates in the same gravitational field — a composition-dependent acceleration measurable by torsion balance, which is precisely what the Eötvös program (§2.4.1) tested for a century, reaching $\eta = (m_P - m_I)/m \,\big/\,(m_{P,\text{ref}}-m_{I,\text{ref}})/m_{\text{ref}} \sim 10^{-9}$–$10^{-13}$ [D35-B4, D35-B17, D35-B22; Level A]. The modern space-based test, MICROSCOPE (2017–), pushed the Earth-orbital equivalent to the $10^{-15}$ level [D35-B22; Level A]. If $m_A \neq m_P$, gravitational self-energy would not source gravity symmetrically — the seed of the Nordtvedt effect (§2.7.2) and a violation of the Strong Equivalence Principle [Level B].

**Gravity's uniqueness among interactions.** No other known interaction shares this structure: electromagnetism has positive and negative charges; the strong and weak forces distinguish flavors and generations; only gravity couples universally to energy–momentum with a single sign. This universality is not an aesthetic choice — it is what makes the equivalence principle possible, and therefore what makes gravity a *geometric* rather than a *force* phenomenon in the mature theory [Level B]. The deeper "why" remains open: whether the universality is exact or merely precise is itself the experimental question Parts 3 and 8 address.

## 3.2 The equivalence principles: WEP, EEP, SEP

The equivalence principles are the conceptual skeleton on which general relativity stands — and, as §2.7 showed, the fulcrum on which every alternative theory is tested.

**WEP — Weak Equivalence Principle.** In a gravitational field, the trajectory of a freely falling test body is independent of its composition and internal structure; equivalently, inertial and passive gravitational masses are equal. This is the statement the Eötvös–MICROSCOPE experiments test directly [Level A experimental basis; Level B as principle].

**EEP — Einstein Equivalence Principle.** Three conditions together: (i) WEP holds; (ii) Local Lorentz Invariance — the outcome of any local non-gravitational experiment is independent of the observer's velocity; (iii) Local Position Invariance — the outcome is independent of where and when it is performed. EEP implies that gravity is locally indistinguishable from acceleration, that all non-gravitational physics takes its special-relativistic form in freely falling frames, and that gravitational redshift is universal [Level B]. Its consequences are tested by clock comparisons (Pound–Rebka §2.6.1, GPS timing), Lorentz-invariance tests in matter-sector experiments, and the universality of free fall [Level A for the tests].

**SEP — Strong Equivalence Principle.** The EEP extended to *gravitational* experiments themselves: self-gravitating bodies fall identically (including their own binding energy), gravitational energy gravitates the same way as other forms, and local gravitational physics is independent of position. SEP is what GR satisfies exactly and what Brans–Dicke and scalar–tensor theories violate through the Nordtvedt effect and dipole radiation; lunar laser ranging (§2.7.2) is its cleanest direct test [D35-B20, D35-B17; Level A]. The hierarchy WEP ⊂ EEP ⊂ SEP is the single most useful classification in the field: every alternative theory is characterized by which level it violates and by how much [Level B].

## 3.3 The gravitational potential and field

### 3.3.1 Potential, field, and Poisson's equation

In Newtonian gravity the field derives from a scalar potential $\Phi$ with $\mathbf{g} = -\nabla\Phi$, sourced by mass density through Poisson's equation

$$\nabla^2\Phi = 4\pi G\rho, \qquad \Phi(\mathbf{r}) = -G\int\frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d^3r'$$

with $\Phi \to 0$ at infinity. The potential formalism makes gravity a conservative field: work done against it is path-independent, orbital energy is conserved in static fields, and multipole expansions become straightforward [Level B; standard treatment B56, B59, B61]. The Newtonian potential is the $c\to\infty$, $v\ll c$ limit of the general-relativistic metric — the bridge Part 5 makes precise.

### 3.3.2 Multipole structure and the road to §3.3.3

Because $1/|\mathbf{r}-\mathbf{r}'|$ admits a multipole expansion in Legendre/STF tensors, the exterior potential of any mass distribution separates into a spherical part plus deformation terms — the mathematical reason "shape" and "rotation" enter celestial mechanics at all. Mass moments ($M_{ij}, M_{ijk},\ldots$) describe the static mass distribution; current moments describe internal mass currents and are the Newtonian seed of the gravitomagnetic sector that frame dragging (§7.2.2) makes relativistic [Level B]. The systematic STF treatment is deferred to Part 4 §4.4 and §3.3.3 continues the shell theorems and boundary conditions in the next installment.

**Worked Example 5.2 — surface gravity of a uniform sphere.** *Purpose:* recover $g = GM/R^2$ from Poisson's equation and check units.

*Given:* uniform sphere, mass $M$, radius $R$, density $\rho = 3M/(4\pi R^3)$; evaluate at $r = R$ [Level B textbook].

*Calculation:* spherical symmetry gives $\Phi(r) = -GM/r$ for $r \ge R$; then $g = |d\Phi/dr| = GM/r^2$, so $g(R) = GM/R^2$. With $M = 5.97\times10^{24}\ \mathrm{kg}$, $R = 6.371\times10^{6}\ \mathrm{m}$: $g = 6.674\times10^{-11}\times5.97\times10^{24}/(6.371\times10^{6})^2 = 3.99\times10^{14}/4.06\times10^{13} \approx 9.82\ \mathrm{m\,s^{-2}}$ ✓. Unit check: $G M/R^2 = (\mathrm{m^3\,kg^{-1}\,s^{-2}}\cdot\mathrm{kg})/\mathrm{m^2} = \mathrm{m\,s^{-2}}$ ✓. This is the same $g$ used in Worked Example 4.1 — the Newtonian floor beneath every relativistic correction in this corpus [Level A].

---

## WORKED EXAMPLE status note

Two worked examples appear above: **5.1** (quadrupole strain estimate for GW150914, with unit check and interpretation against observed $\sim10^{-21}$ strain) and **5.2** (Newtonian surface gravity from Poisson's equation). Both use only CODATA/solar constants [D35-B99]; the strain coefficient in 5.1 is flagged Level B as the leading-order quadrupole result. Example numbering is installment-local as in Installment 4.

## FIGURE descriptions (to be rendered)

- **Figure 2.6 (to be rendered).** Strain-sensitivity landscape: characteristic strain $h_c(f)$ vs frequency $f$ (log–log), showing the three detection bands — pulsar-timing arrays at $10^{-9}$–$10^{-7}$ Hz (Hellings–Downs-limited), space interferometers (LISA, Taiji/TianQin, DECIGO) at $10^{-4}$–$10^{-1}$ Hz, and ground interferometers (aLIGO/ET/CE) at $10$–$10^{3}$ Hz — with representative source curves for SMBHBs, EMRIs, stellar-mass binaries, and the nanohertz background. Caption: "The three gravitational-wave windows: each frequency band corresponds to a distinct source population and detector technology, and their overlap in sensitivity defines the multi-band astronomy program."
- **Figure 2.7 (to be rendered).** Hellings–Downs angular correlation curve: normalized correlation coefficient vs pulsar-pair angular separation $\zeta$, the 1983 prediction for an isotropic stochastic GW background, overlaid with the 15-yr NANOGrav/EPTA/InPTA binned measurements. Caption: "The Hellings–Downs signature: an isotropic gravitational-wave background imprints a characteristic quadrupolar angular correlation on pulsar timing residuals — positive at small separations, zero near 90°, negative beyond — distinguishing it from any uncorrelated noise process. The 2023 detections matched this curve [D35-B30, D35-B50, D35-B52, D35-B53]."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 2 §2.10.1 (Advanced LIGO/Virgo/KAGRA upgrades; O1–O4 runs; LIGO–India), §2.10.2 (GW150914 + tests-of-GR; GW170817 + GRB 170817A + standard siren; GWTC-1/2/3 populations; GWTC-4.0 flagged), §2.11.1 (PTA method; Hellings–Downs; NANOGrav 12.5/15-yr; EPTA/InPTA 2023; IPTA mention without flagged citation), §2.12.1 (LISA adopted 2025 + Pathfinder; Taiji/TianQin; ET/CE; DECIGO/atom interferometers), §2.13.1 (Hilbert priority; eclipse reanalysis; Weber recap; three myths corrected), §2.14 (Part 2 close-out); Part 3 §3.1.1 (active/passive/inertial mass + MICROSCOPE), §3.1.2 (gravity's uniqueness), §3.2.1 (WEP/EEP/SEP hierarchy + tests), §3.3.1 (Φ, g, Poisson), §3.3.2 (multipole intro). Two worked examples (5.1 strain estimate; 5.2 surface gravity), two figure descriptions.

**Exact next scope:** Installment 06 = Part 3 §3.3.2–3.4:
- §3.3.2 continued (STF multipole moments formal statement) + §3.3.3 (shell theorems, superposition, boundary conditions);
- §3.4.1 tidal tensor ∂²Φ/∂xⁱ∂xʲ + Newtonian geodesic deviation;
- §3.4.2 geoid, gravity anomalies, satellite gravimetry concepts (GRACE/GOCE results level);
- then §3.5.1 post-Newtonian parameter ε = GM/(c²r) ~ v²/c² if word budget allows.

**Open flags for next installment:** none new. Stage-2 flags still pending: B54 (IPTA DR2 pages), B55 (GWTC-4.0 citation details), B77 (Jacobson–Mattingly art. no.), B94 (Sesana title/pages), B96 (AURIGA authors) — all avoided again in this installment. GRACE/GOCE have no dedicated bibliography keys; cite at textbook level (B56/B59/B61) or flag Level C.

**Cumulative word count (this installment):** 3,938 words per `wc -w` · **Cumulative treatise:** 18,882 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018 + Inst-04: 4,181 + Inst-05: 3,938).

---
*End of PHYS-D35-Inst-05.md*
