---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-17.md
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
ACTUAL WORD COUNT:      2,612 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 17 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 complete (Inst-01–16); GR weak-field
                        effects; celestial mechanics; solid-Earth geophysics basics
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D34, PHYS-D37, PHYS-D42, PHYS-D44,
                        PHYS-D48
MATHEMATICAL REQUIREMENTS: Celestial mechanics; perturbation theory; tensor
                        algebra; geodesy conventions
EXPERIMENTAL REQUIREMENTS: Tidal measurements, LLR, radar ranging, GP-B,
                        Pound–Rebka quoted as calibration anchors
PRIMARY SOURCES:        Poisson & Will (B59); Maggiore Vol. 1 (B56); Will
                        (B60); Shapiro (B12, B13); Pound & Rebka (B11);
                        Everitt et al. (B15); Ciufolini & Pavlis (B16)
SECONDARY SOURCES:      MTW (B58); Hofmann-Wellenhof & Moritz (B106);
                        Williams et al. (B17); CODATA (B99)
KNOWN LIMITATIONS:      Installments 18–40 pending; Parts 7–15 incomplete;
                        tidal-disruption-event physics deferred to D34;
                        solid-Earth tide detail at survey level
NEXT INSTALLMENT:       PHYS-D35-Inst-18.md (Part 7 §7.5–7.8 per TOC:
                        GW propagation/polarization/memory; IMR phases and
                        ringdown spectroscopy; binary populations and NS
                        physics — per continuity record)
```

**Contents of this installment:** §7.1 tides (§7.1.1 tidal forces, Roche limits, tidal heating; §7.1.2 tidal disruption events, Earth tides, solid Earth tides) · §7.2 orbital precession (§7.2.1 perihelion/periastron advance, secular vs periodic; §7.2.2 Lense–Thirring and frame dragging) · §7.3 Shapiro delay (§7.3.1 geometry, formula, radar ranging) · §7.4 gravitational redshift (§7.4.1 redshift, Pound–Rebka, clock comparisons).

**Installment:** 17 · **Parts covered:** Part 7 §7.1–7.4 · **Evidence classification:** as Installments 1–16 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS

Part 7 catalogs the observable phenomena of gravitational physics — the physical consequences of the theories and frameworks of Parts 1–6. This installment covers the classical weak-field phenomena: tides, orbital precession, Shapiro delay, and gravitational redshift. These are the "everyday" relativistic effects that were tested before gravitational waves were detected, and they remain the precision frontier for testing GR in the solar system and binary pulsars.

## 7.1 Tidal forces

### 7.1.1 Tidal forces, Roche limits, and tidal heating

**Tidal forces** are the differential gravitational acceleration across an extended body — the tidal tensor $T_{ij} = \partial_i\partial_j\Phi$ of §5.2.2 acting on the body's finite extent [Level B; B59]. The physical consequences span an enormous range:

- **Ocean tides:** the Moon's tidal acceleration (~2 $\mu$m/s² across Earth, Worked Example 5.2) drives the semidiurnal tide; the Sun contributes ~half the lunar amplitude, and the spring/neap cycle is the beat between them [Level A; B59].
- **Solid Earth tides:** the Earth's crust deforms by ~30 cm under the lunar tidal potential, measured by strain meters and GPS; the effect is periodic and well-modeled [Level A; B106].
- **Roche limits:** a self-gravitating body of density $\rho$ orbiting a primary of mass $M$ and radius $R$ is tidally disrupted inside the **Roche limit** $d_R \approx R(2\rho/\rho_M)^{1/3}$ (for a rigid body) or $d_R \approx 2.44R(\rho/\rho_M)^{1/3}$ (for a fluid body in synchronous rotation) — the distance where tidal forces exceed self-gravity [Level B; B59]. This is the mechanism behind Saturn's rings (inside the Roche limit, material cannot accrete) and tidal disruption events (TDEs) of stars by supermassive black holes (Part 7 §7.1.2, D34) [Level B].
- **Tidal heating:** tidal flexing dissipates orbital energy as heat — the mechanism powering Io's volcanism (Jupiter's tides flex Io by ~100 m, dissipating ~$10^{14}$ W) and possibly maintaining subsurface oceans on icy moons [Level A for Io; B for the mechanism].

The tidal tensor is also what a gravitational-wave detector measures: the TT strain produces exactly this kind of differential acceleration between test masses (§3.4.1, §4.3.2) [Level B; B56].

### 7.1.2 Tidal disruption events and Earth tides

**Tidal disruption events (TDEs)** occur when a star passes within the Roche limit of a supermassive black hole and is torn apart by tidal forces; the debris forms an accretion disk that produces a luminous flare [Level A for the observations; B for the mechanism — detailed physics → D34]. TDEs are now routinely observed by wide-field surveys (ZTF, ASAS-SN) and are a probe of black-hole demographics and strong-field gravity [Level A; B31–D34 cross-ref].

**Earth tides** deserve special mention because they are the best-measured tidal phenomenon: the solid Earth tide raises the crust by ~30 cm semidiurnally, the ocean tide by ~1 m (open ocean) to ~15 m (Bay of Fundy), and the pole tide moves the rotation axis by ~1 cm. These are measured to mm precision by GPS, VLBI, and gravimeters, and they test the tidal Love numbers and Earth's internal structure [Level A; B106]. The tidal potential is expanded in spherical harmonics with the dominant $\ell = 2$ term; the Love numbers $k_2, h_2, l_2$ describe the Earth's elastic and anelastic response [Level B; B106].

## 7.2 Orbital precession

### 7.2.1 Perihelion/periastron advance: secular vs periodic terms

The **periastron advance** — the steady rotation of the orbit's closest-approach point — is the cleanest 1PN effect (§4.6.3, §5.5.1). For Mercury it is 43″/century; for binary pulsars it is degrees per year [Level A; B23, B25]. The advance has two components: **secular** (orbit-averaged, cumulative) and **periodic** (oscillating within each orbit). The secular term is the formula $\Delta\varpi = 6\pi GM/[c^2a(1-e^2)]$; the periodic terms are smaller and depend on the perturbing potential's structure [Level B; B56, B66].

Other precessions in the same family: the **de Sitter (geodetic) precession** of a gyroscope's spin axis in orbit around a mass — measured by GP-B to ~0.3% [B15]; the **Lense–Thirring precession** of a gyroscope due to the central body's rotation — also measured by GP-B [B15]; and the **nodal precession** of an orbital plane due to the central body's oblateness ($J_2$) or frame dragging [Level B; B59, B60]. For LAGEOS satellites, the Lense–Thirring nodal precession is ~31 mas/yr, measured by Ciufolini & Pavlis to ~5–10% [Level A; B16].

### 7.2.2 Lense–Thirring precession and frame dragging

**Lense–Thirring (frame-dragging) precession** is the dragging of inertial frames by a rotating mass — a purely relativistic effect with no Newtonian analog [Level B; B58, B60]. A gyroscope orbiting a rotating body experiences a precession

$$\boldsymbol{\Omega}_{LT} = \frac{G}{c^2r^3}\left[\frac{3(\mathbf{r}\cdot\mathbf{J})\mathbf{r}}{r^2} - \mathbf{J}\right],$$

where $\mathbf{J}$ is the central body's angular momentum [Level B; B60]. For GP-B in polar orbit around Earth, the predicted frame-dragging drift is ~39 mas/yr (milliarcseconds per year), and the geodetic drift is ~6606 mas/yr — both measured by GP-B with the geodetic effect confirmed to ~0.3% and frame dragging to ~19% (the latter limited by systematic errors) [Level A; B15]. For LAGEOS, the nodal precession is ~31 mas/yr, confirmed by Ciufolini & Pavlis to ~5–10% [Level A; B16]. Frame dragging is the gravitomagnetic effect of §4.5.1 made observable — the "gravitomagnetic field" $\mathbf{B}_g$ of GEM has a real physical manifestation here [Level B; B56, B59].

## 7.3 Shapiro time delay

### 7.3.1 Geometry, formula, and radar ranging

The **Shapiro time delay** is the extra light-travel time for a signal passing near a massive body — a consequence of both the curvature of space and the gravitational time dilation [Level B; B12, B59]. For a signal traveling from point 1 to point 2 passing a mass $M$ at impact parameter $b$, the excess delay is

$$\Delta t = \frac{2GM}{c^3}\ln\left(\frac{4r_1r_2}{b^2}\right),$$

where $r_1, r_2$ are the distances from the mass to the endpoints [Level B; B12, B59]. For a signal grazing the Sun ($b = R_\odot$) and traveling between Earth and a superior planet, the delay is ~200 $\mu$s — large enough to measure with radar [Level A; B13]. Shapiro proposed the test in 1964 [B12]; the first measurements by Shapiro et al. in 1968 used Mercury and Venus radar echoes to confirm the delay and constrain $\gamma$ [Level A; B13].

The delay is a direct probe of the PPN parameter $\gamma$: the general formula is $\Delta t = \frac{(1+\gamma)GM}{c^3}\ln(4r_1r_2/b^2)$, so measuring the delay measures $\gamma$ [Level B; B60]. The Cassini spacecraft's 2002 solar-conjunction experiment measured the delay to ~1 part in $10^5$, giving the tightest $\gamma$ bound $|\gamma - 1| < 2.3\times10^{-5}$ [Level A; B14]. Shapiro delay is also measured in binary pulsars — the "Shapiro delay" in the pulse arrival times of PSR B1913+16 and other relativistic binaries constrains the companion mass and tests GR [Level A; B23, B25].

## 7.4 Gravitational redshift

### 7.4.1 Gravitational redshift, Pound–Rebka, and clock comparisons

The **gravitational redshift** is the change in photon frequency (or clock rate) with gravitational potential: $\nu_{\rm obs} = \nu_{\rm emit}(1 + \Delta\Phi/c^2)$, where $\Delta\Phi$ is the potential difference [Level B; B59]. For a photon climbing out of a gravitational well, it is redshifted (loses energy); for a clock at higher potential, it runs faster [Level B]. The effect is a direct consequence of the equivalence principle and the curvature of time [Level B; B59].

The first terrestrial measurement was **Pound–Rebka** (1960) [B11]: gamma rays emitted at the bottom of Harvard's Jefferson tower were absorbed at the top, and the fractional frequency shift $\Delta\nu/\nu = gH/c^2 = 2.455\times10^{-15}$ for $H = 22.5$ m was measured by the Doppler tuning needed to restore resonance — confirming gravitational redshift to ~10% [Level A; B11]. Modern versions use atomic clocks and optical cavities to measure redshift at the $10^{-18}$ level [Level A; B22].

Gravitational redshift is measured in several regimes: (i) terrestrial — Pound–Rebka and modern atomic-clock tests; (ii) solar-system — the redshift of spectral lines from the Sun and white dwarfs; (iii) binary pulsars — the gravitational redshift of the pulsar's orbit contributes to the pulse timing; (iv) cosmological — the redshift of distant galaxies is a mixture of Doppler, gravitational, and cosmological expansion [Level B; B59, B60]. The **gravitational redshift** is also the mechanism behind the **gravitational time delay** and the **transverse Doppler** effect's relativistic corrections in GPS satellites — the clocks on GPS satellites run faster by ~38 $\mu$s/day due to the weaker gravitational potential at orbital altitude, a correction that must be applied for GPS to work [Level A; B60].

## Part 7 — interim synthesis

Part 7's first installment has covered the classical weak-field phenomena: tides (differential gravity, Roche limits, tidal heating, Earth tides), orbital precession (periastron advance, de Sitter, Lense–Thirring, nodal), Shapiro delay (gravitational time delay, radar ranging, $\gamma$ tests), and gravitational redshift (Pound–Rebka, clock comparisons, GPS corrections). These are the phenomena that were tested before GWs were detected and that remain the precision frontier for solar-system and binary-pulsar tests. The next installments cover the gravitational-wave phenomena: propagation and polarization (§7.5), IMR phases and ringdown (§7.6), binary populations and NS physics (§7.7), continuous waves (§7.8), and beyond.

## Worked Example 7.1 — Shapiro delay for a superior-planet conjunction

*Purpose:* verify the Shapiro delay formula and its magnitude for a realistic radar-ranging geometry.

*Given:* a radar signal from Earth to Mars at superior conjunction (Mars on the far side of the Sun), passing at impact parameter $b = R_\odot = 6.96\times10^8$ m; Earth–Mars distance $r_1 + r_2 \approx 2.5$ AU $= 3.74\times10^{11}$ m [Level B; B12, B13].

*Calculation:* $\Delta t = \frac{2GM_\odot}{c^3}\ln(4r_1r_2/b^2)$. $2GM_\odot/c^3 = 2(1.327\times10^{20})/(2.694\times10^{25}) = 9.85\times10^{-6}$ s. $r_1 \approx r_2 \approx 1.25$ AU $= 1.87\times10^{11}$ m; $4r_1r_2/b^2 = 4(1.87\times10^{11})^2/(6.96\times10^8)^2 = 4(3.50\times10^{22})/(4.84\times10^{17}) = 2.89\times10^5$. $\ln(2.89\times10^5) = 12.57$. $\Delta t = 9.85\times10^{-6}\times12.57 = 1.24\times10^{-4}$ s ≈ 124 $\mu$s [Level B].

*Unit checks:* $GM/c^3$ in s ✓; $\ln$ dimensionless ✓; $\Delta t$ in s ✓.

*Interpretation:* ~124 $\mu$s is the excess light-travel time for a signal grazing the Sun — large enough to measure with radar ranging to ~10 $\mu$s precision, which is how Shapiro's 1968 tests and the Cassini 2003 experiment achieved their $\gamma$ constraints [Level A; B13, B14]. The delay scales logarithmically with distance and inversely with impact parameter, so superior conjunctions (minimum $b$) give the largest signal [Level B].

## Worked Example 7.2 — GPS gravitational redshift correction

*Purpose:* verify the gravitational redshift magnitude for GPS satellites and its operational necessity.

*Given:* GPS satellites orbit at altitude $h \approx 20{,}200$ km, radius $r \approx 26{,}560$ km from Earth's center; Earth's mass $M_\oplus = 5.972\times10^{24}$ kg [B99].

*Calculation:* the fractional frequency shift between a clock at Earth's surface ($r_\oplus = 6.371\times10^6$ m) and one at satellite altitude ($r_{sat} = 2.656\times10^7$ m) is $\Delta\nu/\nu = \Delta\Phi/c^2 = GM_\oplus(1/r_\oplus - 1/r_{sat})/c^2$. $GM_\oplus = 3.986\times10^{14}$ m³/s². $1/r_\oplus - 1/r_{sat} = 1.569\times10^{-7} - 3.765\times10^{-8} = 1.193\times10^{-7}$ m⁻¹. $\Delta\Phi = 3.986\times10^{14}\times1.193\times10^{-7} = 4.755\times10^7$ m²/s². $\Delta\nu/\nu = 4.755\times10^7/(8.988\times10^{16}) = 5.29\times10^{-10}$. Over one day ($86400$ s), the clock gains $5.29\times10^{-10}\times86400 = 4.57\times10^{-5}$ s ≈ 45.7 $\mu$s/day [Level B].

*Unit checks:* $\Delta\Phi$ in m²/s² ✓; $/c^2$ dimensionless ✓; $\times$ time → s ✓.

*Interpretation:* the gravitational redshift makes GPS satellite clocks run ~45.7 $\mu$s/day faster than ground clocks; the special-relativistic transverse Doppler (slower orbital motion) subtracts ~7.2 $\mu$s/day, giving the net ~38.6 $\mu$s/day correction that must be applied — without it, GPS positions would drift ~10 km/day [Level A; B60]. This is the largest everyday application of gravitational redshift.

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **7.1** (Shapiro delay for Earth–Mars superior conjunction → ~124 $\mu$s; Level B formula, A for measurements) and **7.2** (GPS gravitational redshift → ~45.7 $\mu$s/day gravitational + ~7.2 $\mu$s/day SR = ~38.6 $\mu$s/day net; Level B calculation, A for operational necessity). Constants follow CODATA [B99]; formulas follow B12, B13, B59, B60.

## FIGURE descriptions (to be rendered)

- **Figure 7.1 (to be rendered).** Classical relativistic phenomena: four panels — (a) tidal forces across Earth from the Moon showing the stretching/squeezing pattern; (b) orbital precession showing the periapsis advance and Lense–Thirring frame dragging; (c) Shapiro delay geometry showing a radar signal bending around the Sun with the excess path length; (d) gravitational redshift showing a photon climbing out of a gravitational well losing energy. Caption: "The classical weak-field phenomena — tides, precession, Shapiro delay, and redshift — are the precision tests of GR that predate GW detection (§7.1–7.4)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 7 §7.1.1 (tidal forces — differential acceleration, ocean/solid-Earth tides, Roche limits $d_R \approx 2.44R(\rho/\rho_M)^{1/3}$, tidal heating Io), §7.1.2 (TDEs intro → D34; Earth tides ~30 cm solid, Love numbers), §7.2.1 (perihelion/periastron advance — secular vs periodic terms; de Sitter precession; nodal precession; LAGEOS), §7.2.2 (Lense–Thirring — frame dragging formula, GP-B 39 mas/yr vs 6606 mas/yr geodetic, LAGEOS 31 mas/yr), §7.3.1 (Shapiro delay — formula $\Delta t = (2GM/c^3)\ln(4r_1r_2/b^2)$, superior conjunctions, Cassini $\gamma$ bound, binary-pulsar Shapiro), §7.4.1 (gravitational redshift — Pound–Rebka 1960, atomic clocks, GPS ~38.6 $\mu$s/day correction, cosmological redshift). Two worked examples (7.1 Shapiro delay ~124 $\mu$s; 7.2 GPS redshift ~38.6 $\mu$s/day), one figure description, one worked-example status note. **Part 7 opened.**

**Exact next scope:** Installment 18 = Part 7 §7.5–7.8 per TOC (7b allocation):
- §7.5.1 GW propagation: TT polarization; + and × patterns; spin-2 helicity;
- §7.5.2 extra polarizations in alternative theories; polarization tests;
- §7.5.3 GW memory: displacement & spin memory; detectability status;
- §7.6.1 IMR phases: inspiral (PN), merger (NR), ringdown (QNM → D34); characteristic strain;
- §7.6.2 ringdown as BH spectroscopy (test application; QNM theory → D34);
- §7.7.1 compact binary populations: field vs dynamical channels; mass-gap objects;
- §7.7.2 NS physics in GWs: tidal deformability $\Lambda$, EOS constraints.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-17 adopted standard celestial-mechanics conventions consistent with B56/B59/B60/B106.

**Cumulative word count (this installment):** 2,612 words per `wc -w` · **Cumulative treatise:** 66,175 words of 100,000 target (through Inst-16: 63,563 + this installment).

---
*End of PHYS-D35-Inst-17.md*
