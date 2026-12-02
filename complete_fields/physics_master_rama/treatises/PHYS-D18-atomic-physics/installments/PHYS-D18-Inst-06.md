---
title: "PHYSICS DOMAIN 18 — ATOMIC PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D18-atomic-physics/installments/PHYS-D18-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D18
department: "IV — Modern Physics and Relativity"
domain_number: 18
domain_title: Atomic Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "see SESSION CONTINUITY RECORD (wc -w)"
completion_status: "IN PROGRESS — Installment 6 (of 10 planned; see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 of this treatise; QM at operator level (D20); partial-wave"
---
# PHYSICS DOMAIN 18 — ATOMIC PHYSICS

```
DOCUMENT ID:            PHYS-D18
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          18
DOMAIN TITLE:           Atomic Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD (wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 10 planned; see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise; QM at operator level (D20); partial-wave
                        scattering (Part 4); Einstein coefficients and selection rules (Part 5);
                        model hierarchy for atomic structure (Part 6)
PRIMARY SUBJECTS:       Atomic spectra phenomena: line formation, series limits,
                        photoionization, autoionization and Fano profiles, Auger decay;
                        fine and hyperfine structure as measured phenomena; isotope shifts;
                        parity nonconservation; Rydberg-atom phenomena; atomic collisions
                        (elastic, excitation/ionization, resonances, charge exchange, Penning,
                        associative ionization, resonant energy transfer); plasma–atom
                        phenomena (Saha/Boltzmann populations, opacity, broadening);
                        field-dressed atoms and avoided crossings
RELATED DOMAINS:        PHYS-D15, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D23, PHYS-D26,
                        PHYS-D31, PHYS-D32, PHYS-D36, PHYS-D39, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Partial-wave expansion; Fano resonance formalism; Boltzmann and
                        Saha statistics; Voigt/Doppler line profiles; Landau–Zener formula;
                        effective-range and quantum-defect relations (Part 4)
EXPERIMENTAL REQUIREMENTS: Spectroscopic constants verified against NIST ASD and CODATA 2022;
                        collisional cross-section phenomenology at Level B/C where precise
                        values vary with source
PRIMARY SOURCES:        Kirchhoff 1860; Balmer 1885; Rydberg 1890; Bohr 1913; Ritz 1908;
                        Ramsauer 1921; Townsend & Bailey 1921; Lamb & Retherford 1947;
                        Fano 1961-era profile theory (via [D18-B31]); CODATA 2022; NIST ASD
SECONDARY SOURCES:      Sobelman 1979; Bransden & Joachain 2003; Woodgate 1980; Corney 1977;
                        Cowan 1981; Gallagher 1994; Metcalf & van der Straten 1999;
                        Drake 1996; Varshalovich et al. 1988
KNOWN LIMITATIONS:      Installments 7–10 pending; Parts 7–15 incomplete; collisional
                        cross-section absolute values are quoted at Level B/C with source
                        dependence flagged; PNC and isotope-shift phenomenology treated at
                        introductory level (full treatment in Parts 10 and 12)
NEXT INSTALLMENT:       PHYS-D18-Inst-07.md (Part 8 Experimental Foundations; Part 9 Applications)
```

**Installment:** 06 · **Parts covered:** Part 7 (§§7.1–7.6) · **Evidence classification:** Levels A–E marked inline per STANDARDS_ADDENDUM S2; citations use keys `[D18-Bnn]` defined in `plan/BIBLIOGRAPHY.md`.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

*(Part 7 asks the question Parts 5 and 6 prepared the machinery to answer: **what does an atom actually do?** The frameworks of Part 6 — Schrödinger–Coulomb, Dirac, central-field, Hartree–Fock — are calculational devices; the phenomena of this part are what they exist to explain. A spectrum is not a formula but an event: an atom absorbs a photon of one energy and re-emits at another; a Rydberg atom the size of a virus interacts with a neighbor a micron away; an electron scatters off xenon and the cross section develops a minimum at 0.5 eV that no classical picture anticipated; an autoionizing resonance turns a smooth continuum into a doorway of interfering paths. Each phenomenon below is treated the same way Part 6 treated each theory: mechanism first, governing equations second, evidence third, and boundaries always. Figure 7.1 anchors the whole part: the hydrogen energy diagram with its series limits, continuum, and embedded autoionizing resonances is simultaneously a map of every subsection that follows.*)

## 7.1 Atomic spectra phenomena

### 7.1.1 Emission and absorption line formation; Kirchhoff's laws as mechanism

The three laws of spectroscopy enunciated by Kirchhoff in 1860 [D18-B05] were, in their day, empirical regularities of flames and sparks. Quantum mechanics converts them into statements about transition rates (Level A; src: [D18-B05], [D18-B31], [D18-B36]):

- **Emission:** a gas emits light at the frequencies of transitions between its bound levels, ν = (E_u − E_l)/h, weighted by the upper-level population and the Einstein coefficient A_{ul} (Part 5 §5.7).
- **Absorption:** the same gas absorbs at the same frequencies, with strength proportional to the lower-level population and B_{lu}; Kirchhoff's reciprocity — the absorption coefficient at line center relates to the emission coefficient through the Planck function — is precisely the Einstein B/A relation combined with detailed balance (Level A; src: [D18-B31]).
- **Continuous spectrum:** a hot opaque source (the photosphere of a star, the interior of a furnace) emits a continuous spectrum because its matter is ionized — free–free and free–bound transitions have no discrete level spacing; superimposed on it, cooler gas layers imprint absorption lines (the Fraunhofer mechanism; Level A; src: [D18-B05], [D18-B36]).

The mechanism deserves one paragraph of care, because "an atom emits a photon" hides a chain. An upper level populated by collision, recombination, or cascade decays radiatively with rate A_{ul}; in an optically thick gas the emitted photon is reabsorbed before escape, so what reaches the spectrometer is the *diffusion* of radiation through the line profile — the radiative-transfer problem of stellar atmospheres (cross-ref D32; Level A; src: [D18-B36]). In an optically thin gas the spectrum is simply a sum of lines whose intensities are proportional to population × A-value, which is why low-density sources (nebulae, hollow-cathode lamps, laser-induced plasmas) are the cleanest atomic spectrometers: each line's intensity directly reports its upper-level population (Level A; src: [D18-B31], [D18-B40]).

Two consequences of the mechanism are routinely under-appreciated. First, **line intensity is not transition strength**: a weak A-value transition can outshine a strong one if its upper level is collisionally overpopulated (the classic case is metastable levels, whose forbidden decays give them long lifetimes and large steady-state populations — §7.4.3). Second, **the same line can be emission in one region and absorption in another** within the same source — the two-layer model of a stellar atmosphere, where the photosphere continuum is absorbed by cooler chromospheric gas and re-emitted by hotter coronal gas — is the standard explanation of the solar spectrum's emission and absorption features coexisting (Level B; src: [D18-B36]).

### 7.1.2 Series limits; the continuum; photoionization cross sections

Every Rydberg series converges to a series limit: the energy at which the bound levels merge into the ionization continuum (Level A; src: [D18-B07], [D18-B08]). For hydrogen the limits are set by the Rydberg formula E_n = −hcR_M/n²: the Lyman limit (n = 1 series) at 91.18 nm, the Balmer limit (n = 2) at 364.6 nm, the Paschen limit (n = 3) at 820.4 nm, and successively Brackett (1458 nm), Pfund (2280 nm), Humphreys (3280 nm) — all the numbers follow from λ_limit = hc/I_n with I_n = hcR_M/n² and are tabulated in NIST ASD (Level A; src: [D18-B47]). The spacing between adjacent high-n lines shrinks as 1/n³, so any finite-resolution spectrometer eventually sees the series dissolve smoothly into the continuum — the spectroscopic signature of the bound–free boundary (Level A; src: [D18-B36]).

Above the limit the atom can absorb or emit *any* photon energy, because the final state is a continuum electron of arbitrary kinetic energy ε = hν − I_n. The photoionization cross section σ_ph(ν) is the bound–free analogue of the bound–bound oscillator strength: the f-sum rule of Part 5 §5.7 sums over bound *and* continuum final states, and the continuum carries the majority of the oscillator strength for deep levels (Level A; src: [D18-B31], [D18-B57]).

For hydrogenic atoms the bound-free cross section has a closed analytic form. From the 1s ground state,

σ_ph(ν) = σ_0 (ν/ν_0)^{-3} · [function of the threshold ratio],

with a finite threshold value σ_0 ≈ 6.3×10⁻¹⁸ cm² (6.3 Mb) at the 91.18-nm Lyman limit — the largest photoionization cross section of any neutral atom, and the reason hydrogen dominates the UV opacity of the interstellar medium (Level A for the threshold value; src: [D18-B47], [D18-B31]). Above threshold the cross section falls steeply — in the Kramers bound-free approximation as ν^{-3} — because the ejected electron leaves with higher kinetic energy and the overlap with the bound wavefunction drops (Level B; src: [D18-B31], [D18-B36]). From excited states the cross section *rises* toward threshold as n_eff⁴ or steeper, which is why Rydberg atoms have giant photoionization cross sections — the physical origin of the "Rydberg atom as a sensor" applications of §7.3 (Level B; src: [D18-B34]).

Two boundary cases deserve note. First, the series limit and the continuum edge are *not* sharp in real spectra: autoionizing resonances (§7.1.3) pile up just below each threshold of multi-electron atoms, and the merged-line region is precisely where the quantum-defect description of Part 6 §6.2.4 takes over — the bound states above the first ionization threshold are already continuum-embedded. Second, the photoionization cross section is energy-dependent *and* angular-dependent: the partial cross sections into different continuum partial waves have different threshold laws (Wigner laws: σ_l ∝ ε^{l+1/2} for exothermic channels), so angle-resolved photoelectron spectroscopy measures the partial-wave composition directly — a technique that made photoionization a probe of orbital angular momentum before the term "orbital" had modern meaning (Level A; src: [D18-B31], [D18-B36]).

The continuum also emits. **Recombination** — the capture of a free electron into a bound level with photon emission — produces free–bound emission that is the radiative inverse of photoionization: every bound–free absorption edge has a matching recombination continuum extending to the series limit. In ionized nebulae and H II regions the recombination lines (Hα, Hβ, He II Pickering series) are the primary coolants and the primary abundance diagnostics — the physics is identical to the absorption case with the roles of upward and downward transitions reversed (Level A; src: [D18-B36], [D18-B31]). At radio frequencies the same process produces the **radio recombination lines** — transitions between very high-n states of hydrogenic atoms in H II regions — whose widths and intensities diagnose nebular density and temperature at a level impossible for optical lines because the high-n states are enormous and easily perturbed (Level B; src: [D18-B36], [D18-B34]).

### 7.1.3 Autoionization, Fano profiles, and the Auger effect

The hydrogen atom has no autoionizing states — every bound level lies below the ionization threshold. Multi-electron atoms do, abundantly. An **autoionizing state** is a bound-like configuration of two or more electrons whose total energy exceeds the ionization threshold of the residual ion; it decays by ejecting one electron into the continuum without photon emission. The classic example is the helium configuration 2s2p ¹P°: its energy lies above the He⁺(n = 2) threshold, so it autoionizes rather than emitting a photon, with a lifetime of order 10⁻¹³–10⁻¹⁴ s and a correspondingly broad spectral feature of width Γ ~ 10⁻³–10⁻² eV (Level A; src: [D18-B31], [D18-B36]).

The decay is the atomic analogue of internal conversion in nuclear physics and Auger decay in inner-shell physics. The mechanism is purely electronic: the excited configuration has an allowed two-electron rearrangement — one electron drops into a lower orbital while the released energy ejects the other — that bypasses the radiative channel entirely. The branching is governed by the same competition as any decay: Γ_total = Γ_rad + Γ_auto, and for autoionizing states Γ_auto ≫ Γ_rad typically, so the radiative channel is a perturbation (Level B; src: [D18-B31]).

**The Fano profile.** The observable signature is not a simple Lorentzian peak but an asymmetric dispersion-like profile. U. Fano's 1961 treatment [D18-B31] showed that autoionization is an interference phenomenon: the final state reached by photoexcitation can be reached by *two* indistinguishable paths — direct excitation into the continuum, and excitation into the quasi-bound state followed by autoionization. The two amplitudes have different phases, so they interfere, and the photoionization cross section takes the form

σ(ε) = σ_bg (q + ε)² / (1 + ε²),   ε = 2(E − E_0)/Γ,

where σ_bg is the nonresonant background, E_0 and Γ the resonance position and width, and **q the Fano asymmetry parameter** — the ratio of the direct-to-resonant transition amplitudes (Level A for the formula; src: [D18-B31], [D18-B36]). The physics is worth stating precisely: q measures the *phase and magnitude* of the two pathways' coupling to the continuum, not just the resonance strength. q → 0 gives a pure window (destructive interference at line center, a "hole" in the continuum); q → ∞ gives a pure Lorentzian peak; finite q gives the asymmetric profile observed in every autoionizing spectrum from helium to the rare gases (Level A; src: [D18-B31]).

Autoionizing resonances are not merely curiosities — they are the mechanism by which the discrete spectrum of an atom *ends*. Below the first ionization threshold the spectrum is discrete; above it, the quasi-bound states embedded in the continuum are the last discrete features before the spectrum becomes purely continuous. Rydberg series converging to excited ionic thresholds (the "satellite" series) terminate in autoionizing manifolds, and the Fano q-parameters of those manifolds encode the channel couplings of the residual ion — spectroscopic data that modern multichannel quantum-defect theory uses to fit entire Rydberg regions with a handful of parameters (Level B; src: [D18-B34], [D18-B31]).

The historical discovery deserves a note because it established the interference picture. Beutler (1935) and Fano (1961) observed asymmetric profiles in the photoionization of rare gases — series of lines converging to excited-state thresholds that did not look like ordinary absorption lines but showed the characteristic Fano shape with a peak on one side and a window on the other. Fano's analysis showed that the asymmetry was not experimental artifact but quantum interference between the direct and resonant photoionization paths — the first clear experimental demonstration that a discrete state and a continuum can interfere coherently in a real atom, a result that underlies all modern resonance physics from autoionization to Feshbach resonances in ultracold gases (Level A; src: [D18-B31], [D18-B36]).

**The Auger effect** is the same physics one shell deeper. When an inner-shell vacancy is created — by photoionization, electron impact, or radioactive decay — the hole can be filled radiatively (fluorescence, an X-ray photon) or radiationlessly (Auger: a higher electron drops into the vacancy and the released energy ejects a second electron). For light elements the Auger channel dominates: the fluorescence yield ω_K is only ~0.2% for carbon, ~5% for silicon, and does not approach unity until Z ~ 50–60 (Level B; src: [D18-B31], [D18-B40]). Auger electrons have discrete energies set by the atomic level differences — the KLL Auger lines of carbon appear near 265 eV — and their measurement (Auger electron spectroscopy) is a surface-analysis technique in its own right (cross-ref D43; Level B; src: [D18-B40]). The same mechanism operates at optical energies: an excited atom can decay by ejecting an electron instead of emitting a photon — the "autoionization" of §7.1.3 is simply Auger decay viewed from the valence shell.

Figure 7.1 (described): **Hydrogen-like and multi-electron energy diagram with continuum.** Left panel: hydrogen n-manifold — bound levels labeled by n converging to the ionization limit at −hcR_M; the continuum above it shaded; series limits marked for Lyman (91.2 nm equivalent), Balmer (364.6 nm), Paschen (820.4 nm). Right panel: an autoionizing region schematic — a discrete quasi-bound level embedded in the continuum with a Fano profile drawn beside it, showing the asymmetric (q ~ 1–3) line shape, the window resonance (q → 0), and the Lorentzian limit (q → ∞). Annotation: Γ = ħ/τ sets the width; τ ~ 10⁻¹³–10⁻¹⁴ s for typical valence autoionizing states (Level A for schematic; src: [D18-B31], [D18-B36]).

## 7.2 Fine and hyperfine phenomena

### 7.2.1 Fine-structure splittings and their measurement

Fine structure is the relativistic and spin-dependent splitting of LS terms into J levels (Part 6 §6.3–6.5). Its *phenomenology* — what is actually observed — is threefold (Level A; src: [D18-B29], [D18-B36]):

1. **Resolved doublets in alkali spectra.** The sodium D-lines are the canonical example: D2 (3s ²S_{1/2} → 3p ²P_{3/2}) at 589.004 nm and D1 (→ ²P_{1/2}) at 589.592 nm, separated by 17.19 cm⁻¹ ≈ 515 GHz — a splitting resolvable by any grating spectrometer and routinely resolved in laser spectroscopy (Level A; src: [D18-B47]).
2. **Fine structure within terms of many-electron atoms.** For the carbon ground configuration 1s²2s²2p², the ³P term splits into ³P_0, ³P_1, ³P_2 by spin–orbit coupling with intervals following the Landé interval rule approximately — E(J) ≈ A·[J(J+1)]/2 — with deviations signaling intermediate coupling (Level A; src: [D18-B38]).
3. **Fine structure in hydrogenic ions.** For He⁺ and heavier one-electron ions the Dirac formula of Part 6 §6.3 applies exactly; the 2P fine splitting scales as (Zα)⁴ and reaches GHz–THz for medium-Z ions — the basis of precise tests of bound-state QED (Level A; src: [D18-B33]).

The measurement of fine structure is a microcosm of spectroscopic technique: low-resolution gratings resolve the alkali doublets; microwave spectroscopy resolves the hydrogen 2P_{3/2}–2P_{1/2} interval (10.9 GHz); laser spectroscopy and frequency combs resolve the light-atom intervals to Hz. Each decade of resolution has revealed a new layer — the Lamb shift at 10³ MHz, the proton-radius correction at 10² MHz, the nuclear-polarizability correction at 10¹ MHz — the hierarchy of Part 6 §6.6 made visible in a single spectrum (Level A; src: [D18-B21], [D18-B44]).

### 7.2.2 Hyperfine structure; nuclear moments

Hyperfine structure is the splitting of fine-structure levels by the nucleus — its spin I, magnetic dipole moment μ_I, and electric quadrupole moment Q (Part 5 §5.5.2). The observed phenomenology is organized by the coupling F = I + J and the three Hamiltonian terms of Part 5 §5.5.2: Fermi contact (s-electrons), magnetic dipole (⟨1/r³⟩), and electric quadrupole (⟨1/r³⟩ tensor) (Level A; src: [D18-B31], [D18-B36]).

The three regimes of hyperfine observation deserve separate mention because they probe different physics:

- **Ground-state hyperfine of alkali atoms.** The s-electron Fermi contact term dominates; the splitting is a single frequency. For hydrogen 1s it is 1420.405 751 768 MHz — the 21-cm line of radio astronomy and the most precisely measured hyperfine interval (Level A; src: [D18-B47]). For sodium 3s it is 1771.6 MHz — the splitting that defines the two ground hyperfine levels used in every cold-atom experiment (Level A; src: [D18-B29]). For cesium 6s it is 9192.6 MHz — the transition that *defines the SI second* since 1967 (Level A; src: [D18-B44]).
- **Excited-state hyperfine.** For p and d electrons the dipole and quadrupole terms compete; the quadrupole term breaks the Landé interval rule and produces characteristic non-uniform splittings that allow extraction of both the nuclear quadrupole moment Q and the electronic ⟨1/r³⟩ expectation value — a two-unknowns/two-measurements problem solved routinely in atomic-beam magnetic-resonance spectroscopy (Level A; src: [D18-B31]).
- **Hyperfine in Rydberg states.** For high-n states ⟨1/r³⟩ collapses and the hyperfine coupling shrinks dramatically — but the Fermi contact term survives for s-states and the quadrupole term for non-spherical states, producing GHz-scale splittings that are resolved in Rydberg microwave spectroscopy and used to measure nuclear moments of short-lived isotopes (Level B; src: [D18-B34], [D18-B47]).

The nuclear moments extracted this way are not atomic-physics curiosities — they are the input to nuclear-structure models, and their measurement in exotic isotopes (halo nuclei, r-process nuclei) is a stated goal of radioactive-beam facilities worldwide (Level B; src: [D18-B47]). The interplay between hyperfine structure and isotope shifts is worth one note: both probe nuclear structure, but through different channels — hyperfine measures the *moments* (magnetic dipole, electric quadrupole) of the nucleus, while isotope shifts measure the *charge radius* δ⟨r²⟩. A nucleus can have a large quadrupole moment but small charge-radius change between isotopes, or vice versa; the two observables together constrain nuclear models more tightly than either alone (Level B; src: [D18-B38], [D18-B47]).

### 7.2.3 Isotope shifts

Isotope shifts — the displacement of spectral lines between isotopes of the same element — have two distinct physical origins (Part 5 §5.9): the **mass shift** (recoil and reduced-mass effects, scaling as m_e/M) and the **field shift** (finite nuclear charge distribution, scaling as δ⟨r²⟩·|ψ(0)|²). Their phenomenology is richer than the sum of the two terms suggests (Level A; src: [D18-B38], [D18-B47]):

- **Optical isotope shifts** in alkali and alkaline-earth atoms are typically 0.1–10 GHz — large enough for Doppler-free laser spectroscopy to resolve isotopologues of the same element, which is how enriched samples are assayed and how nuclear charge radii are mapped across isotopic chains (Level A; src: [D18-B44], [D18-B47]).
- **The King plot** — isotope-shift ratios plotted against a reference transition — separates the mass and field contributions linearly; deviations from linearity signal either breakdown of the single-parameter field-shift model or new physics (Level A for the method; Level B for recent searches; src: [D18-B44]).
- **The deuterium–protium shift** of the 1S–2S two-photon transition is a precision benchmark: the mass shift is computed to high accuracy in few-body theory, and the residual feeds the proton-radius determination (Level D for the puzzle; src: [D18-B44]).
- **Specific mass shift** — the level-dependent part beyond the normal R_M scaling — is largest for helium and is the dominant isotope-shift contribution there, making helium isotope shifts a benchmark for few-body atomic theory (Level A; src: [D18-B33]).

The field shift deserves one physical comment: it is a *contact* effect — only s and p electrons have appreciable |ψ(0)|², so the field shift is concentrated in levels with nonzero electron density at the nucleus. This is why isotope shifts are most useful for measuring charge radii of the *ground* state: the shift of an optical transition reflects the difference in nuclear size between isotopes weighted by the s-electron density of the states involved (Level B; src: [D18-B38]).

### 7.2.4 Parity nonconservation in atoms (introductory)

The weak interaction violates parity, and atoms provide a uniquely sensitive low-energy probe. The mechanism: the neutral-current weak interaction mixes atomic states of opposite parity — dominantly S and P states — so that a nominally forbidden E1 transition acquires a weak-interaction amplitude that interferes with the electromagnetic amplitude (Level A for the existence of atomic parity violation; Level B for the S–P mixing mechanism as applied to heavy atoms; src: [D18-B38], [D18-B47]).

The observable is an asymmetry in the excitation rate of an atomic transition with respect to the helicity of circularly polarized light — the Boulder Cs 6S→7S measurement of Wood et al. (1997) measured this asymmetry to ~0.35% and extracted the weak charge Q_W, a precision test of the Standard Model at low energy (Level A for the experiment; Level B for the interpretation; src: [D18-B47], [D18-B48]). Modern experiments extend the technique to other atoms (Dy, Yb, Fr) and to parity-violating energy shifts in atoms and ions; the atomic-physics content is the accurate calculation of the S–P mixing matrix element, which requires the same many-body machinery as Part 6 (Level B; src: [D18-B38], [D18-B39]).

The significance is twofold: atomic PNC is a *low-energy* probe of physics beyond the Standard Model — competitive with high-energy colliders for certain new-physics scenarios — and it is a *theoretical* stress test, because the extracted weak charge depends on atomic-structure calculations at the percent level, so any discrepancy could be atomic physics rather than new physics (Level B; src: [D18-B38], [D18-B48]). Full treatment belongs to Part 10 (§10.5) and PHYS-D21/D22.

## 7.3 Rydberg-atom phenomena

Atoms excited to principal quantum numbers n ≳ 20 are qualitatively different objects — the **Rydberg atoms** of Gallagher's monograph [D18-B34]. Their properties follow directly from the hydrogenic scaling of Part 4 §4.4.1 and the quantum-defect framework of Part 6 §6.2.4 (Level A; src: [D18-B34]):

- **Giant size.** The mean radius scales as ⟨r⟩ ~ (a₀/2)[3n² − l(l+1)]; for n = 50 a low-l state has ⟨r⟩ ~ 200 nm — larger than many biomolecules, smaller than a virus. The atom is mostly empty space: the valence electron orbits a compact ionic core at distances where the core's field is a small perturbation (Level A; src: [D18-B34]).
- **Giant dipole moments and polarizabilities.** The static polarizability scales as α_d ~ n⁷ (in atomic units, times angular factors); for n = 50 this is ~10¹¹ a.u. — the atom is the most polarizable neutral object known, which is why Rydberg atoms are exquisitely sensitive to electric fields, blackbody radiation, and stray charges (Level A; src: [D18-B34]).
- **Long lifetimes.** Radiative lifetimes scale roughly as n³ (for low-l states, modified by blackbody-radiation-induced transitions at room temperature); n = 50 lifetimes are ~100 μs — an eternity in atomic physics, long enough for the atom to interact with many neighbors (Level A; src: [D18-B34]).
- **Strong interactions.** Two Rydberg atoms interact via dipole–dipole (or van der Waals) coupling V_dd ~ C₆/R⁶; for n ~ 60–80 the interaction shift at R ~ 5 μm is ~GHz — larger than the laser linewidth, larger than the level spacing of nearby states. This is the **Rydberg blockade**: exciting one atom shifts its neighbor out of resonance, so a laser addresses at most one atom per blockade volume — the mechanism of Rydberg quantum gates and the basis of Rydberg-atom quantum simulators (Level B; src: [D18-B34], cross-ref D44).
- **Quantum defects as spectroscopy.** The energies are not exactly hydrogenic: E = −hcR_M/(n − δ_l/π)², with δ_l depending on l and on the core — the quantum defect of Part 6 §6.2.4 measured directly as a departure from the hydrogenic series. Microwave spectroscopy of Rydberg–Rydberg transitions determines δ_l to ~10⁻⁶, and the l-dependence of δ_l maps the core's penetration — a probe of core polarizability and configuration interaction (Level A; src: [D18-B34], [D18-B47]).

The field-dressed structure of Rydberg atoms — their Stark maps, avoided crossings, and adiabatic passage — is treated in §7.6; their use as quantum bits and simulators is deferred to PHYS-D44. The atomic-physics content is that Rydberg atoms are the *hydrogenic limit made macroscopic*: the same Coulomb problem of Part 6 §6.2, scaled up until its interactions with the environment become strong enough to measure (Level B; src: [D18-B34]).

## 7.4 Atomic collision phenomena

Atomic collisions are the other half of atomic physics — the half that does not involve photons. The framework is the partial-wave expansion of Part 4 §4.3.2: the scattering amplitude f(θ) = (1/2ik)Σ(2l+1)(e^{2iδ_l}−1)P_l(cosθ), with total cross section σ = (4π/k²)Σ(2l+1)sin²δ_l (Level A; src: [D18-B32]).

### 7.4.1 Elastic scattering; glory; the Ramsauer–Townsend minimum

For electron–atom scattering at low energies, the cross section is dominated by a few partial waves, and its energy dependence is a direct map of the phase shifts δ_l(E) (Level A; src: [D18-B32]). Three phenomena organize the phenomenology:

- **Orbiting and shape resonances.** When the effective potential V_eff(r) = V(r) + ħ²l(l+1)/(2mr²) supports a quasi-bound state above the asymptotic energy, the phase shift δ_l passes through π/2 and the cross section shows a Breit–Wigner peak — the shape resonance. These are the dominant features of electron–atom excitation cross sections and the mechanism of temporary negative-ion formation (Level B; src: [D18-B32]).
- **Glory scattering.** For heavy projectiles (atoms, ions) the forward-scattering amplitude is enhanced by the glory effect — the constructive interference of trajectories passing near the potential maximum — producing a forward peak in the angular distribution that is the atomic analogue of the rainbow in optics (Level B; src: [D18-B32]).
- **The Ramsauer–Townsend minimum.** The most striking low-energy feature is a *minimum* in the total cross section at sub-eV energies for the rare gases — first measured by Ramsauer in 1921 and analyzed by Townsend and Bailey [D18-B58]. The explanation, developed by Fermi and others, is that the s-wave phase shift δ_0 passes through π at a specific energy: sin²δ_0 → 0, and the s-wave contribution to the cross section vanishes. The minimum is thus a *quantum interference* effect — the electron wave scattered by the attractive core and by the repulsive outer region cancel — and its position and depth are sensitive to the shape of the atomic potential (Level A for the phenomenon; Level B for the phase-shift interpretation; src: [D18-B58], [D18-B32]).

Levinson's theorem [D18-B59] provides the deep connection: the zero-energy phase shift δ_l(0) = n_l π, where n_l is the number of bound states with angular momentum l. The Ramsauer minimum is the observable consequence of the s-wave phase shift accumulating π as it passes through the bound-state region — the cross section "remembers" the bound states even though the scattering is elastic (Level A; src: [D18-B59], [D18-B32]).

Figure 7.2 (described): **Electron–rare-gas total cross section vs energy.** Schematic log-log plot of σ(E) for e−–Ar (or Xe): at high energy σ ~ 10⁻¹⁵ cm²; descending to a broad minimum near ~0.5 eV (the Ramsauer–Townsend minimum, marked); rising steeply at low energy toward the Wigner threshold law σ ∝ 1/v (s-wave); superimposed narrow peaks at ~10⁻²–10⁰ eV labeled "shape resonances" and "orbiting resonances"; an inset shows the s-wave phase shift δ_0(E) rising through π at the minimum energy, with Levinson's theorem annotation δ_0(0) = n_0π (Level B for schematic; src: [D18-B58], [D18-B59]).

### 7.4.2 Excitation and ionization; resonances

Inelastic collisions — excitation and ionization — have threshold behavior set by energy conservation and Wigner laws. For excitation to a state of orbital angular momentum l, σ_exc ∝ (E − E_th)^{l+1/2} near threshold; for ionization σ_ion → constant (the Wigner threshold law for a two-body final state). The energy dependence above threshold is dominated by resonances: temporary capture into quasi-bound states of the negative ion (shape resonances), orbiting resonances supported by the centrifugal barrier, and Feshbach resonances where the collision complex is bound in one channel and decays in another (Level B; src: [D18-B32]).

The cross-section energy dependence is not monotonic: it rises from threshold, peaks at resonances, falls as 1/E or faster at high energy, and shows the Ramsauer minimum at low energy. This structure is the reason electron-impact excitation cross sections are tabulated as functions of energy in databases like CHIANTI and ADAS — the rate coefficient k(T) is a Maxwellian average over a structured σ(E), and the structure matters (Level A; src: [D18-B36], [D18-B47]).

Two further points connect the collision phenomenology to the rest of the treatise. First, the resonances of §7.4.2 are the scattering analogue of the bound states of §6.2.4: a shape resonance is a quasi-bound state of the negative ion embedded in the continuum, and its position and width are determined by the same quantum-defect parameters that describe the bound Rydberg series — the bound and scattering problems are two faces of one spectral function (Level B; src: [D18-B34], [D18-B32]). Second, the detailed-balance relation of Part 5 §5.11 connects excitation and de-excitation cross sections: σ_deexc/σ_exc = (g_u/g_l) exp(ΔE/kT) in the appropriate kinematic limit — the microscopic reversibility that guarantees Boltzmann populations are the equilibrium solution of the collisional rate equations (Level A; src: [D18-B32], [D18-B36]).

### 7.4.3 Charge exchange; Penning ionization; associative ionization

Three inelastic channels dominate the collision phenomenology of excited and ionized atoms:

- **Charge exchange** (electron transfer): A⁺ + B → A + B⁺. For symmetric resonance (A = B) the cross section is large — of order the geometric atomic cross section ~10⁻¹⁶–10⁻¹⁵ cm² — and oscillates at high velocity with Stückelberg oscillations reflecting the interference of the incoming and outgoing nuclear trajectories (Level B; src: [D18-B32]). Charge exchange is the mechanism of ion–atom momentum transfer in plasmas and of charge-state equilibration in ion beams.
- **Penning ionization**: A* + B → A + B⁺ + e⁻, where A* is a metastable excited state whose internal energy exceeds the ionization potential of B. The classic example is He(2³S) + He → He⁺ + He⁺ + e⁻ — the metastable helium's 19.8 eV of internal energy ionizes the partner. Penning ionization is the mechanism of Penning ionization gauges and of metastable-atom detection (Level A; src: [D18-B32], [D18-B40]).
- **Associative ionization**: A* + B → AB⁺ + e⁻, where the collision complex autoionizes by ejecting an electron while forming a molecular ion. The mechanism requires the transient AB* complex to have enough internal energy to ionize — a window that is open only for specific metastable states and collision energies, making associative ionization a sensitive probe of excited-state chemistry (Level B; src: [D18-B32], cross-ref D19).

The common thread is that metastable states — levels whose radiative decay is forbidden or slow — act as energy reservoirs for collisional ionization. Their long lifetimes (§7.3) make them the dominant excited species in low-density plasmas, which is why metastable-mediated ionization is a leading mechanism in plasma chemistry and in the interpretation of emission spectra (Level B; src: [D18-B36]).

### 7.4.4 Resonant energy transfer

When two atoms (or an atom and a molecule) have transitions of nearly the same energy, excitation can transfer between them without photon emission — **resonant energy transfer** (RET). The mechanism is dipole–dipole coupling: the transition dipole of the donor oscillates and induces a transition in the acceptor, with coupling V_dd ~ d_D d_A / R³ and rate k_RET ~ |V_dd|²/ħ² · (spectral overlap) ∝ R^{-6} (Level A for the mechanism; Level B for the R^{-6} scaling in the dipole–dipole regime; src: [D18-B32], cross-ref D19).

The Förster radius R₀ — the distance at which the transfer rate equals the donor's radiative decay rate — is the characteristic length: for allowed atomic transitions R₀ ~ 5–20 nm; for Rydberg atoms with their giant dipoles R₀ can exceed microns, making Rydberg–Rydberg transfer the coherent mechanism of Rydberg quantum gates (Level B; src: [D18-B34], [D18-B32]). The spectral-overlap dependence — the transfer rate is proportional to the convolution of donor emission and acceptor absorption spectra — is what makes RET a spectroscopic ruler: the efficiency depends on the detuning, so RET is both a coupling mechanism and a probe of spectral overlap (Level B; src: [D18-B32]).

## 7.5 Plasma–atom phenomena

Atoms in plasmas — stellar atmospheres, gas discharges, fusion devices, the interstellar medium — are governed by the statistics of Part 5 §5.10 and the radiative transfer of §7.1.1. This section collects the phenomena where the atomic physics meets the plasma environment.

### 7.5.1 Level populations: Boltzmann and Saha

In local thermodynamic equilibrium (LTE), level populations follow the Boltzmann distribution N_i/N_j = (g_i/g_j)exp(−ΔE/kT) and ionization stages follow the Saha equation (Part 5 §5.10). The LTE criterion — collisional rates exceeding radiative rates for the levels of interest — is the operational question: LTE holds in dense photospheres and arc plasmas, fails in nebulae and coronal plasmas where the radiation field is dilute and every line is a two-level problem (Level A; src: [D18-B31], [D18-B36]).

The Saha equation's atomic-physics content is the partition functions and ionization potentials; its plasma-physics consequence is that the ionization balance is a *thermometer* — the ratio of successive ionization stages depends exponentially on T, so measuring line ratios of e.g., Fe II/Fe III determines the plasma temperature independently of density (Level A; src: [D18-B36]).

### 7.5.2 Opacity and line formation

The opacity κ_ν of a plasma is the sum over all bound–bound, bound–free, and free–free processes, weighted by level populations and stimulated-emission corrections:

κ_ν = Σ_l n_l [σ_lu(ν) − (g_l/g_u)σ_ul(ν) · (n_u/n_l)] + κ_bf + κ_ff,

where the stimulated-emission term is the negative absorption that makes the net opacity vanish in LTE at the Planck function — the microscopic origin of Kirchhoff's law (Level A; src: [D18-B31], [D18-B36]). In stellar atmospheres the opacity is dominated by H⁻ bound–free (the famous negative hydrogen ion, which exists only because the second electron is bound by electron correlation — a many-body effect that single-particle theory misses), metal lines, and the Balmer/Paschen continua (Level B; src: [D18-B36]).

Line formation in a plasma is the radiative-transfer problem of §7.1.1 with the opacity providing the coupling: the emergent intensity is I_ν = S_ν(1 − e^{−τ_ν}) for a uniform slab, where τ_ν = ∫κ_ν ds is the optical depth and S_ν the source function. Lines form where τ_ν ~ 1 — the photosphere — and their strength depends on the population of the lower level, the oscillator strength, and the velocity field (Doppler shifts from bulk motion and turbulence) (Level A; src: [D18-B36]).

### 7.5.3 Line broadening in plasmas

Plasma lines are broadened by four mechanisms, each with distinct physics:

- **Natural broadening:** Γ_nat = ΣA — the lifetime of the upper level sets a Lorentzian profile of width ~10⁻⁷–10⁻⁵ nm for allowed optical transitions (Level A; src: [D18-B31]).
- **Doppler broadening:** thermal motion produces a Gaussian profile of width Δν_D = (ν₀/c)√(8kT ln2/m) — for Hα at 5778 K this is ~25 GHz (§7.5.4); for heavy elements it is smaller by √(m_H/m) (Level A; src: [D18-B31]).
- **Pressure (collisional) broadening:** collisions interrupt the phase of the emitting dipole, producing a Lorentzian width Γ_coll = n σ v — dominant in dense plasmas and proportional to density (Level B; src: [D18-B31], [D18-B36]).
- **Stark broadening:** the plasma microfield shifts and splits levels — for hydrogen the linear Stark effect of degenerate levels dominates; for non-hydrogenic atoms the quadratic effect and ion broadening produce asymmetric profiles (Level B; src: [D18-B31], [D18-B36]).

The resulting profile is a Voigt function — the convolution of Gaussian (Doppler) and Lorentzian (natural + collisional) — and its shape is itself a diagnostic: the Gaussian core measures temperature, the Lorentzian wings measure density and microfield (Level A; src: [D18-B31], [D18-B36]).

### 7.5.4 Worked example: Hα in a 5778 K gas

Let us compute the two numbers that control the Balmer-α line's appearance in a solar-photosphere-like gas: the n = 2 population fraction and the Doppler width. All quantities SI unless noted.

**Given.** T = 5778 K (solar photosphere); Hα transition 3→2, λ₀ = 656.28 nm, ν₀ = c/λ₀ = 4.567×10¹⁴ Hz; E_2 − E_1 = 10.20 eV; degeneracies g_1 = 2, g_2 = 8 (n = 2 has 2·2² = 8 states).

**(a) Boltzmann population of n = 2 relative to n = 1.**

kT = (8.617333×10⁻⁵ eV/K)(5778 K) = 0.4979 eV.

N_2/N_1 = (g_2/g_1) exp(−ΔE/kT) = 4 exp(−10.20/0.4979) = 4 exp(−20.486) = 4 × 1.267×10⁻⁹ = 5.07×10⁻⁹.

So only ~5 parts per billion of neutral hydrogen atoms are in n = 2 at photospheric temperature. Yet Hα is one of the strongest lines in the solar spectrum — because the *lower* level of the 3→2 transition is n = 2 and the *upper* is n = 3; the relevant population ratio is N_3/N_2 = (18/8)exp(−1.89/0.4979) = 2.25 × 0.0226 = 0.0508 — one atom in twenty in n = 2 has a partner in n = 3, and the n = 2 population, though tiny in absolute terms, is still ~10¹⁵ cm⁻³ in the photosphere (Level A for the calculation; src: [D18-B31]).

**(b) Doppler FWHM of Hα.**

Δν_D = (ν₀/c) √(8k_BT ln 2 / m_H)
     = (4.567×10¹⁴ / 2.998×10⁸) √(8 × 1.381×10⁻²³ × 5778 × 0.693 / 1.673×10⁻²⁷)
     = 1.524×10⁶ × √(2.643×10⁸)
     = 1.524×10⁶ × 1.626×10⁴
     = 2.48×10¹⁰ Hz = 24.8 GHz.

In wavelength: Δλ_D = λ₀² Δν_D / c = (6.563×10⁻⁷)² × 2.48×10¹⁰ / 2.998×10⁸ = 0.0356 nm = 0.356 Å.

**Unit check.** ν₀/c = 1/λ₀ = 1.524×10⁶ m⁻¹; √(8kT ln2/m) has units √(J/kg) = m/s — the thermal speed ~16.3 km/s for hydrogen at 5778 K, reasonable for the photosphere (sound speed ~10 km/s; thermal speed √(kT/m) = 8.5 km/s, and the √(8ln2) factor gives the FWHM velocity 16.3 km/s). The result 24.8 GHz ≈ 0.83 cm⁻¹ ≈ 0.036 nm is the standard photospheric Doppler width of Hα (Level A; src: [D18-B31]).

**(c) Saha check — is hydrogen ionized?** The Saha constant at 5778 K is

S = 2(2πm_ekT/h²)^{3/2} e^{−χ/kT} ≈ 3×10⁹ cm⁻³,

so with photospheric n_e ~ 10¹³ cm⁻³ the ratio n_p n_e/n_H ~ 3×10⁻⁴ — hydrogen is overwhelmingly neutral, as observed. The Saha prediction fails quantitatively in the photosphere because LTE is only approximate there — non-LTE effects in hydrogen are famously important (Level B; src: [D18-B36]).

## 7.6 Field-dressed atoms: Zeeman/Stark maps, avoided crossings, level repulsion

The frameworks of Part 6 §6.5 treated external fields perturbatively; the *phenomena* of field-dressed atoms are richer — they are the quantum mechanics of a driven system.

**Stark maps.** For Rydberg atoms in a static electric field, the energy levels form a fan of parabolic-like curves E(F) that depend on the parabolic quantum numbers (n_1, n_2, m). The map is not a set of independent curves: wherever two curves of the same symmetry approach, they undergo **avoided crossings** — the coupling between the states produces an energy gap 2|V_12|, and the adiabatic states exchange character. The Stark map of a Rydberg atom is thus a lattice of interacting levels, and its topology — which crossings are avoided, which are real — is determined by the symmetries of the atomic Hamiltonian (Level A; src: [D18-B34], [D18-B29]).

**Landau–Zener transitions.** When the field is swept through an avoided crossing, the system can follow the adiabatic curve (remaining in the same eigenstate) or jump to the other curve (remaining in the same diabatic state). The probability of the diabatic jump is the Landau–Zener formula

P_LZ = exp(−2π|V_12|²/ħ|dΔE/dt|),

where ΔE is the diabatic energy difference and dΔE/dt its sweep rate. This single formula governs everything from Rydberg-state preparation to adiabatic rapid passage in NMR to the dynamics of atoms in time-varying fields — and its experimental verification in Rydberg atoms is a precision test of quantum mechanics at the level of a single avoided crossing (Level A; src: [D18-B34], [D18-B24]).

**Level repulsion.** The general principle — two states of the same symmetry never cross as a parameter varies; they repel — is the Wigner–von Neumann non-crossing rule. In atoms it appears in the Stark effect (hydrogen's linear Stark effect is a degenerate case where the repulsion is maximal), in the Zeeman effect at intermediate field (where fine and Zeeman structure compete), and in the dressed-state picture of laser-atom interaction (where the atom–field Hamiltonian has its own avoided crossings at the Rabi frequency) (Level A; src: [D18-B29], [D18-B34]).

**Field-dressed states as a tool.** The dressed-state picture — diagonalizing the atom + field Hamiltonian — unifies the AC Stark shift, Autler–Townes splitting, electromagnetically induced transparency, and laser cooling: all are consequences of the same level-repulsion structure. The atomic physics content is that the "atom in a laser field" is a *new quantum system* with its own eigenstates, and the spectroscopy of that system is the spectroscopy of dressed states (Level A; src: [D18-B41], cross-ref D15, D44).

For Rydberg atoms specifically, the field-dressed picture has an additional layer: the static-field Stark map already contains the full spectrum of avoided crossings, and a *time-dependent* field — a microwave or a second laser — dresses those crossings further, producing the multi-photon and Floquet structures that underlie Rydberg EIT, microwave dressing of Rydberg states, and the controlled-NOT gates of Rydberg quantum computing. The atomic physics is identical to the dressed-state formalism of §6.5.3, but the scale is different: the "levels" are Rydberg manifolds spanning GHz, the couplings are dipole–dipole interactions of μm range, and the dressed states are macroscopic enough to image directly (Level B; src: [D18-B34], cross-ref D44).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        18 — Atomic Physics
CURRENT DOCUMENT ID:   PHYS-D18
CURRENT PART:          7 (complete)
CURRENT CHAPTER:       Part 7 §§7.1–7.6 complete
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 §2.A.1–2.A.4, §2.B.1–2.B.10;
                       Part 3 §3.1–3.6; Part 4 §4.1–4.7;
                       Part 5 §5.1–5.12; Part 6 §6.1–6.7;
                       Part 7 §7.1.1–7.1.3, §7.2.1–7.2.4, §7.3, §7.4.1–7.4.4,
                       §7.5.1–7.5.4, §7.6
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 8–15 (see TOC_AND_ALLOCATION); Part 8 Experimental
                       Foundations & Part 9 Applications are next
APPROXIMATE WORD COUNT: see wc -w output; cumulative updated in metadata
SOURCES CONSULTED:     [D18-B05] Kirchhoff 1860; [D18-B06] Bunsen–Kirchhoff;
                       [D18-B07] Balmer 1885; [D18-B08] Rydberg 1890;
                       [D18-B21] Lamb–Retherford 1947; [D18-B22] Kusch 1948;
                       [D18-B24] Bloch/Purcell 1946; [D18-B25] Kastler 1950;
                       [D18-B27] Nobel records; [D18-B29] Foot 2005;
                       [D18-B31] Sobelman 1979; [D18-B32] Bransden & Joachain
                       2003; [D18-B33] Bethe & Salpeter 1957; [D18-B34]
                       Gallagher 1994; [D18-B35] Woodgate 1980;
                       [D18-B36] Herzberg 1944; [D18-B37] Corney 1977;
                       [D18-B38] Cowan 1981; [D18-B39] Lindgren & Morrison
                       1986; [D18-B40] Drake 1996; [D18-B41] Metcalf & van
                       der Straten 1999; [D18-B43] Varshalovich et al. 1988;
                       [D18-B44] Foot/Fox/Holmgren 2020; [D18-B46] CODATA
                       2022; [D18-B47] NIST ASD; [D18-B48] PDG; [D18-B49]
                       NIST Handbook; [D18-B50] Kragh 2012; [D18-B51] Jammer
                       1966; [D18-B55] Bohr Nobel lecture; [D18-B56] Ritz
                       1908; [D18-B57] TRK sum rule; [D18-B58] Ramsauer/
                       Townsend 1921; [D18-B59] Levinson 1949; [D18-B60]
                       Langer 1937; [D18-B61] Thomas–Fermi 1927; [D18-B62]
                       Pickering–Fowler 1896–97; [D18-B63] Slater 1960
EQUATIONS DOCUMENTED:  Kirchhoff's three laws as transition-rate statements;
                       series limits λ_lim = hc/I_n (91.2/364.6/820.4/1458/2280/
                       3280 nm); hydrogenic photoionization σ_ph(ν) with
                       σ_0 ≈ 6.3×10⁻¹⁸ cm² threshold and ν⁻³ scaling (Level B);
                       Fano profile σ(ε) = σ_bg(q+ε)²/(1+ε²), ε = 2(E−E₀)/Γ;
                       Auger decay as radiationless autoionization;
                       hyperfine Casimir form E_hfs = ½AK + B·[angular];
                       isotope shift ΔE = ΔE_mass + ΔE_field; PNC S–P mixing;
                       Rydberg scalings ⟨r⟩~n², α_d~n⁷, τ~n³, blockade V~C₆/R⁶;
                       partial-wave σ = (4π/k²)Σ(2l+1)sin²δ_l; Levinson
                       δ_l(0) = n_lπ; Ramsauer–Townsend minimum; Wigner
                       threshold laws; charge exchange/Penning/associative
                       ionization; Förster RET rate ∝ R⁻⁶; Saha equation;
                       opacity κ_ν with stimulated-emission correction;
                       Doppler width Δν_D = (ν₀/c)√(8kT ln2/m); Voigt profile;
                       Landau–Zener P_LZ = exp(−2π|V₁₂|²/ħ|dΔE/dt|); avoided
                       crossings and level repulsion
NEW WORKED EXAMPLE:   Hα in a 5778 K gas: Boltzmann N₂/N₁ = 5.07×10⁻⁹,
                       N₃/N₂ = 0.051; Doppler FWHM Δν_D = 24.8 GHz =
                       0.0356 nm; Saha constant ≈3×10⁹ cm⁻³ at 5778 K →
                       hydrogen neutral in photosphere (Level A calculation)
NEW FIGURES:          Figure 7.1 — hydrogen energy diagram with series
                       limits, continuum, autoionizing Fano profiles;
                       Figure 7.2 — electron–rare-gas σ(E) with Ramsauer–
                       Townsend minimum, resonances, Levinson phase shift
FLAGS/UNCERTAINTIES:  Ramsauer–Townsend minimum positions quoted
                       qualitatively (~0.5 eV for Ar) — Level B/C, exact
                       energies vary by source [D18-B58]; Auger fluorescence
                       yields ω_K approximate — Level B; Förster R₀ ranges
                       approximate — Level B; PNC weak-charge extraction
                       depends on atomic-structure calculations — Level B;
                       hydrogen photoionization ν⁻³ scaling is Kramers
                       approximation — Level B; carried flags from Inst-05
                       still open: Thomas–Fermi prefactor ~0.77 Z^{7/3}
                       Level C; Slater F_k vs Cowan F^k normalization
                       caveat
NEXT INSTALLMENT:     PHYS-D18-Inst-07.md — Part 8 Experimental
                       Foundations & Measurement (§§8.1–8.6) and Part 9
                       Applications & Technological Implementations
                       (§§9.1–9.7). Open threads to carry: spectroscopy
                       instrumentation resolution/accuracy limits; atomic-
                       beam and Ramsey methods; traps/cooling concepts;
                       frequency combs and optical clocks as atomic-
                       physics benchmarks; g−2/Lamb-shift measurements;
                       analytical spectroscopy (AA/AES, LIBS); plasma
                       diagnostics cross-ref D36/D44; astrophysical atomic
                       data cross-ref D31/D32; GPS/SI second; fusion/lighting
                       plasmas; nuclear clocks and HCI clocks preview
```
