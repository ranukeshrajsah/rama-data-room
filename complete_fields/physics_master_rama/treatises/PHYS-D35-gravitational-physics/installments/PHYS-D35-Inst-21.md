---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-21.md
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
ACTUAL WORD COUNT:      2,368 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 21 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 complete (Inst-01–20); experimental methods
                        at survey level; metrology basics
PRIMARY SUBJECTS:       G measurements and torsion balances; equivalence-
                        principle tests (WEP/SEP); light deflection and
                        Shapiro delay measurements; GP-B and LAGEOS;
                        lunar laser ranging and solar-system ephemerides
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D41, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Experimental error analysis; PPN parameter
                        estimation; timing residuals
EXPERIMENTAL REQUIREMENTS: Cavendish-type experiments, torsion balances,
                        radar ranging, lunar laser ranging, space missions
PRIMARY SOURCES:        Cavendish (B3); Eötvös series (B4); Pound & Rebka
                        (B11); Shapiro (B12, B13); Bertotti et al. Cassini
                        (B14); Everitt et al. GP-B (B15); Ciufolini & Pavlis
                        (B16); Williams et al. LLR (B17); Touboul et al.
                        MICROSCOPE (B22); CODATA (B99)
SECONDARY SOURCES:      Will (B60); Poisson & Will (B59); Hofmann-Wellenhof &
                        Moritz (B106)
KNOWN LIMITATIONS:      Installments 22–40 pending; Parts 8–15 incomplete;
                        some historical measurements carry systematic-error
                        debates (flagged inline)
NEXT INSTALLMENT:       PHYS-D35-Inst-22.md (Part 8 §8.6–8.8 per TOC:
                        binary pulsars; PTAs; resonant bars — per continuity
                        record)
```

**Contents of this installment:** §8.1 G measurements (§8.1.1 Cavendish and modern G; §8.1.2 torsion balances Eötvös→Eöt–Wash→MICROSCOPE) · §8.2 equivalence tests (§8.2.1 WEP bounds; §8.2.2 SEP/Nordtvedt via LLR) · §8.3 light tests (§8.3.1 deflection: Eddington 1919, VLBI, Gaia; §8.3.2 Shapiro: Cassini, pulsar timing) · §8.4 gyroscope tests (§8.4.1 GP-B; §8.4.2 LAGEOS/LARES) · §8.5 lunar/solar-system tests (§8.5.1 LLR; §8.5.2 ephemerides).

**Installment:** 21 · **Parts covered:** Part 8 §8.1–8.5 · **Evidence classification:** as Installments 1–20 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

Part 8 catalogs the experiments that have tested gravitational physics — the measurements that turned theory into established fact. This installment covers the classical weak-field tests: G measurements, equivalence-principle tests, light deflection and Shapiro delay, gyroscope precession (GP-B, LAGEOS), and lunar laser ranging.

## 8.1 Measuring G and the equivalence principle

### 8.1.1 The Cavendish experiment and modern G determinations

The Cavendish torsion-balance experiment (1798) [B3] measured Earth's density by observing the twist of a suspended bar with lead masses — the first quantitative measurement of $G$ (or equivalently $G\rho_\oplus$). The method: two small masses on a horizontal bar are attracted toward two large masses; the twist angle $\theta$ measures the torque $\tau = \kappa\theta$ against the torsion constant $\kappa$; combining with the geometry gives $G$ [Level A; B3]. Modern G measurements use refined torsion balances, beam balances, and atom interferometry, achieving relative uncertainties of $10^{-5}$–$10^{-4}$ — but with a persistent ~10⁻⁴ scatter among different experiments that remains an unresolved metrological puzzle [Level A for the measurements; D for the interpretation — see §9.6]. The CODATA 2022 value $G = 6.67430(15)\times10^{-11}$ m³kg⁻¹s⁻² has relative uncertainty $2.2\times10^{-5}$, dominated by the inter-experiment scatter rather than any single measurement's precision [Level A; B99].

### 8.1.2 Torsion balances: Eötvös → Eöt–Wash → MICROSCOPE

The torsion balance is the workhorse of precision gravity: Eötvös's 1885–1922 series [B4] measured the equivalence of inertial and gravitational mass to $\eta \sim 10^{-9}$; the modern Eöt–Wash experiment improved this to $\eta \sim 10^{-13}$; and the MICROSCOPE space mission [B22] achieved $\eta \sim 10^{-15}$ — the current best WEP bound [Level A; B22]. The sensitivity evolution spans six orders of magnitude over 140 years, driven by vibration isolation, temperature control, and (for MICROSCOPE) the space environment [Level B; B60]. The torsion balance measures the *differential* acceleration of two test masses of different composition in the Earth's gravitational field — a direct test of whether gravity couples universally to all forms of energy [Level B; B4, B22].

## 8.2 Equivalence-principle tests

### 8.2.1 WEP bounds: MICROSCOPE and atom interferometry

The **Weak Equivalence Principle (WEP)** — the universality of free fall, $\eta = (a_1 - a_2)/g = 0$ for different materials — is tested by torsion balances (MICROSCOPE: $\eta = [-1.5 \pm 2.6]\times10^{-15}$ for Ti and Pt alloys [B22]) and by atom interferometry (which measures the free-fall acceleration of different atomic species with comparable precision) [Level A; B22]. The WEP is the foundation of GR's geometric interpretation: if all masses fall identically, gravity is spacetime curvature, not a force [Level B; B59]. Any WEP violation would signal new physics — scalar fields, modified gravity, or quantum-gravity effects [Level B; B60].

### 8.2.2 SEP tests: Nordtvedt effect via lunar laser ranging

The **Strong Equivalence Principle (SEP)** extends WEP to bodies with significant gravitational self-energy: the Nordtvedt effect predicts that the Earth and Moon, having different self-energies ($\sim 4\times10^{-10}$ vs $\sim 10^{-11}$ fractional), would fall toward the Sun at slightly different rates if SEP is violated [Level B; B20]. Lunar laser ranging (LLR) measures the Earth–Moon distance to ~1 mm precision and has bounded the Nordtvedt parameter $\eta_N$ to $\lesssim 10^{-4}$–$10^{-3}$, consistent with GR ($\eta_N = 0$) [Level A; B17]. The LLR test is the cleanest SEP test because the Earth–Moon system has the largest self-energy contrast available in the solar system [Level B; B20, B17].

## 8.3 Light deflection and Shapiro delay

### 8.3.1 Light deflection: Eddington 1919 to Gaia

The **deflection of light** by gravity was the first experimental confirmation of GR: Einstein predicted 1.75″ at the solar limb (1911: 0.83″, half the correct value due to missing space-curvature term); Eddington's 1919 eclipse expeditions measured ~1.6″–1.9″ [Level A; B10]. Modern measurements use very-long-baseline interferometry (VLBI) of quasars near the Sun, achieving $\sim10^{-4}$ precision on $\gamma$ [Level A; B60], and Gaia astrometry measures stellar deflection across the sky [Level A]. The deflection is $\alpha = (1+\gamma)/2\times4GM/c^2R$; GR ($\gamma = 1$) gives 1.75″ at the limb [Level B; B60].

### 8.3.2 Shapiro delay: Cassini 2003 and pulsar timing

The **Shapiro time delay** (§7.3) is measured by radar ranging to planets and spacecraft. The Cassini solar-conjunction experiment (2002–2003) measured the delay to ~1 part in $10^5$, giving the tightest $\gamma$ bound $|\gamma - 1| < 2.3\times10^{-5}$ [Level A; B14]. Binary pulsars also exhibit Shapiro delay in their pulse arrival times — the "Shapiro delay" in PSR B1913+16 and other relativistic binaries constrains the companion mass and tests GR through the orbital dynamics [Level A; B23, B25]. The Shapiro delay is the cleanest $\gamma$ test because it depends only on the PPN parameter $\gamma$, not on the body's internal structure [Level B; B60].

## 8.4 Gyroscope tests: GP-B and LAGEOS

### 8.4.1 Gravity Probe B: geodetic and frame-dragging precession

**Gravity Probe B** (2004–2011) [B15] measured the precession of four ultra-precise gyroscopes in polar orbit around Earth. The predicted effects: geodetic precession ~6606 mas/yr (the gyroscope's spin axis precesses due to the curvature of spacetime around Earth) and frame-dragging ~39 mas/yr (the Lense–Thirring effect of Earth's rotation). GP-B confirmed the geodetic effect to ~0.3% and frame dragging to ~19% — the latter limited by systematic errors (the "classical torque" from patch charges on the gyroscope surfaces) [Level A; B15]. GP-B was the most precise test of GR's gyroscope physics but also a lesson in systematic-error control [Level B; B15].

### 8.4.2 LAGEOS and LARES: Lense–Thirring nodal precession

The **LAGEOS** satellites (1976, 1992) and **LARES** (2012) measure the Lense–Thirring nodal precession of their orbital planes — ~31 mas/yr for LAGEOS — using laser ranging to track the node to ~1 cm/year precision [Level A; B16]. Ciufolini & Pavlis (2004) reported confirmation at ~5–10% using LAGEOS I+II; later analyses with LARES improved this [Level A; B16]. The LAGEOS/LARES tests complement GP-B: they measure the frame-dragging effect on *orbital* angular momentum rather than spin, providing an independent confirmation [Level B; B16, B60].

## 8.5 Lunar laser ranging and solar-system ephemerides

### 8.5.1 Lunar laser ranging: Earth–Moon dynamics

**Lunar laser ranging (LLR)** measures the Earth–Moon distance to ~1 mm precision by timing laser pulses reflected from Apollo retroreflectors [Level A; B17]. LLR tests GR through: (i) the Nordtvedt effect (SEP violation would polarize the lunar orbit); (ii) the geodetic precession of the lunar orbit; (iii) the equivalence of gravitational and inertial mass for the Earth–Moon system; (iv) the time variation of $G$ ($\dot G/G < 10^{-12}$/yr) [Level A; B17]. The LLR data span 50+ years and provide some of the tightest solar-system tests of GR [Level B; B17, B60].

### 8.5.2 Solar-system ephemerides as gravity tests

The planetary ephemerides — INPOP, EPM, DE — fit the orbits of all major bodies to radar, optical, and spacecraft data, and the residuals test GR's predictions for perihelion advances, light deflection, and Shapiro delays across the solar system [Level A; B60]. The ephemerides constrain the PPN parameters $\beta$ and $\gamma$ to ~$10^{-4}$–$10^{-5}$ and test for preferred-frame effects, anomalous accelerations (the "Pioneer anomaly" was resolved as thermal recoil), and time variation of $G$ [Level B; B60]. The ephemerides are the backbone of solar-system navigation and the most comprehensive test of GR's weak-field predictions [Level B; B60].

## Part 8 — interim synthesis

Part 8's first installment has covered the classical experimental tests: G measurements (Cavendish → modern CODATA), equivalence-principle tests (Eötvös → MICROSCOPE), light deflection (Eddington → VLBI/Gaia), Shapiro delay (Cassini, pulsar timing), gyroscope precession (GP-B, LAGEOS/LARES), and lunar/solar-system tests (LLR, ephemerides). These experiments established GR as the correct theory of gravity in the weak-field regime and provide the precision benchmarks against which alternative theories are constrained. The next installments cover binary pulsars (§8.6), PTAs (§8.7), resonant bars (§8.8), ground interferometers (§8.9–8.11), catalogs and tests-of-GR (§8.12–8.13), and future detectors (§8.14).

## Worked Example 8.1 — MICROSCOPE equivalence-principle bound

*Purpose:* verify the WEP test methodology and the $\eta$ bound.

*Given:* MICROSCOPE measured the differential acceleration of Ti and Pt test masses in orbit around Earth [Level A; B22].

*Calculation:* the Eötvös parameter $\eta = 2(a_{\rm Ti} - a_{\rm Pt})/(a_{\rm Ti} + a_{\rm Pt})$; MICROSCOPE found $\eta = [-1.5 \pm 2.6]\times10^{-15}$, consistent with zero [Level A; B22]. The experiment's sensitivity: the test masses are in free fall inside a drag-free satellite; the differential acceleration is measured by capacitive sensors to ~$10^{-15}$ m/s² precision over the mission duration [Level B; B22]. The bound $|\eta| < 4\times10^{-15}$ (95% CL) is the current best WEP constraint [Level A; B22].

*Unit checks:* $\eta$ dimensionless ✓; differential acceleration in m/s² ✓.

*Interpretation:* MICROSCOPE improved the Eötvös bound by a factor ~100 over ground-based torsion balances, demonstrating that space-based equivalence tests can reach $\eta \sim 10^{-15}$ — the level needed to test certain scalar-tensor and quantum-gravity predictions [Level A; B22]. The result is consistent with GR and places tight constraints on alternative theories [Level B; B60].

## Worked Example 8.2 — Cassini Shapiro delay and the γ bound

*Purpose:* verify the Shapiro-delay measurement and its translation to the PPN parameter $\gamma$.

*Given:* Cassini's 2002 solar-conjunction experiment measured the frequency shift of the spacecraft's radio signal as it passed behind the Sun [Level A; B14].

*Calculation:* the Shapiro delay is $\Delta t = \frac{(1+\gamma)GM_\odot}{c^3}\ln(4r_1r_2/b^2)$; the measured frequency shift $\Delta\nu/\nu = (1+\gamma)GM_\odot/c^2\times(\text{geometry})$ constrains $\gamma$ directly [Level B; B60]. Cassini measured the delay to ~1 part in $10^5$, giving $|\gamma - 1| < 2.3\times10^{-5}$ — the tightest current bound on a PPN parameter [Level A; B14]. The experiment's precision came from the dual-frequency (S and X band) radio link that cancelled plasma dispersion, and the spacecraft's stable orbit that provided a clean geometry [Level B; B14].

*Unit checks:* $\Delta t$ in s ✓; $\gamma$ dimensionless ✓.

*Interpretation:* the Cassini bound is the cleanest test of the PPN parameter $\gamma$ — it measures the curvature of space produced by mass directly, with no dependence on the body's internal structure or dynamics [Level A; B14, B60]. It is consistent with GR ($\gamma = 1$) and rules out many alternative theories that predict $\gamma \neq 1$ [Level B; B60].

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **8.1** (MICROSCOPE WEP bound → $|\eta| < 4\times10^{-15}$; Level A) and **8.2** (Cassini Shapiro delay → $|\gamma - 1| < 2.3\times10^{-5}$; Level A). Experimental parameters follow B14, B22; PPN formalism follows B60.

## FIGURE descriptions (to be rendered)

- **Figure 8.1 (to be rendered).** Classical experimental tests: (a) torsion-balance equivalence-principle experiment schematic; (b) Shapiro delay geometry — radar signal passing the Sun with excess path length; (c) GP-B gyroscope precession — geodetic and frame-dragging components; (d) LLR retroreflector array on the Moon with laser ranging geometry. Caption: "The classical tests — equivalence, light deflection, Shapiro delay, gyroscope precession, and lunar ranging — established GR as the correct weak-field theory (§8.1–8.5)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 8 §8.1.1 (Cavendish 1798; modern G measurements; CODATA 2022 value and scatter), §8.1.2 (torsion balances Eötvös→Eöt–Wash→MICROSCOPE; sensitivity evolution), §8.2.1 (WEP bounds — MICROSCOPE $\eta < 4\times10^{-15}$; atom interferometry), §8.2.2 (SEP/Nordtvedt via LLR — $\eta_N \lesssim 10^{-4}$–$10^{-3}$), §8.3.1 (light deflection — Eddington 1919, VLBI, Gaia; $\alpha = 1.75″$ at limb), §8.3.2 (Shapiro delay — Cassini $|\gamma - 1| < 2.3\times10^{-5}$; pulsar timing Shapiro), §8.4.1 (GP-B — geodetic 6606 mas/yr, frame-dragging 39 mas/yr; systematic errors), §8.4.2 (LAGEOS/LARES — nodal precession ~31 mas/yr; Ciufolini), §8.5.1 (LLR — Earth–Moon distance ~1 mm; Nordtvedt, geodetic, $\dot G$ tests), §8.5.2 (ephemerides — INPOP/EPM/DE; PPN bounds; Pioneer anomaly resolved). Two worked examples (8.1 MICROSCOPE; 8.2 Cassini), one figure description, one worked-example status note.

**Exact next scope:** Installment 22 = Part 8 §8.6–8.8 per TOC (8b allocation):
- §8.6.1 binary pulsar timing: B1913+16 decay; B1534+12; J0737−3039A/B;
- §8.6.2 PSR J1738+0333 dipole bound; PSR J1909−3744 timing noise;
- §8.7.1 PTA programs: NANOGrav, EPTA, InPTA, PPTA, IPTA; data releases;
- §8.7.2 PTA noise: red noise, DM variations, Solar-wind systematics;
- §8.8.1 resonant bars: Weber history; AURIGA/NAUTILUS/EXPLORER; sensitivity vs LIGO.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-21 adopted standard experimental conventions consistent with B14/B17/B22/B60.

**Cumulative word count (this installment):** 2,368 words per `wc -w` · **Cumulative treatise:** 75,037 words of 100,000 target (through Inst-20: 72,669 + this installment).

---
*End of PHYS-D35-Inst-21.md*
