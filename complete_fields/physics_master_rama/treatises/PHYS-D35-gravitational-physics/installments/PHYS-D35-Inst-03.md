---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
domain_title: Gravitational Physics and Gravitational Waves
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "4,018 (this installment per `wc -w`)"
completion_status: "IN PROGRESS — Installment 3 of 40 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–2 §§1.1–2.2; Newtonian mechanics; Kepler's laws"
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE:           Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      4,018 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–2 §§1.1–2.2; Newtonian mechanics; Kepler's laws
                        stated inline; no field theory required yet
PRIMARY SUBJECTS:       Cavendish experiment and G determinations; 19th-century
                        orbital anomalies (Mercury perihelion, Neptune/Uranus);
                        equivalence-principle program (Eötvös); Einstein 1907–1911;
                        Nordström theory; Einstein field equations Nov 1915;
                        Hilbert priority; first gravitational-wave calculation;
                        Einstein–Rosen 1937/38 debate
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D33, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Elementary algebra, trigonometry, arcsecond/radian
                        conversion; derivation sketches only
EXPERIMENTAL REQUIREMENTS: Torsion-balance principle (described, not built)
PRIMARY SOURCES:        Cavendish 1798; Eötvös series; Einstein 1907, 1911, 1915,
                        1916; Nordström 1913; Einstein & Rosen 1937;
                        Dyson–Eddington–Davidson 1920 (foreshadowed)
SECONDARY SOURCES:      MTW; Poisson & Will; Will; Maggiore; Harris (history);
                        Thorne in Hawking–Israel 300 Years of Gravitation
KNOWN LIMITATIONS:      Installments 4–40 pending; Parts 2–15 incomplete; early
                        GR (1916–18 radiation papers, 1919 eclipse) deferred to
                        Installment 4; field equations stated without derivation
                        (→ D17)
NEXT INSTALLMENT:       PHYS-D35-Inst-04.md (Part 2 §2.6–2.8: early solar-system
                        tests 1919–1960s; Dicke program; Brans–Dicke; Nordtvedt;
                        binary pulsars; Weber bars; interferometer proposals)
```

**Installment:** 03 · **Parts covered:** Part 2 §§2.3–2.5 (Cavendish → 19th-century anomalies → equivalence principle → Nordström/Einstein/Hilbert) · **Evidence classification:** as Installments 1–2 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect; **D** model-dependent or partial-evidence; **E** speculative. Historical claims cite primary/secondary scholarship; routine textbook material carries no tag.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

## 2.3 From the Principia to precision: Cavendish and the nineteenth-century anomalies

By the close of the eighteenth century Newtonian gravitation was a successful *law* but an unmeasured *constant*: Newton's $F = GMm/r^2$ contained the product $GM$ — accessible through orbital data — while the universal constant $G$ itself, and hence the absolute masses of planets and the Earth, remained unknown. Two independent developments in the nineteenth century transformed gravity from a qualitative paradigm into a precision science: the laboratory determination of $G$ (§2.3.1), and the discovery of small but stubborn anomalies in the solar system's most sensitive clock — Mercury's orbit (§2.3.2).

### 2.3.1 Cavendish (1798) and the determination of G

**The experiment.** Henry Cavendish's "Experiments to determine the density of the Earth" (*Phil. Trans. R. Soc.* 88, 1798, 469–526) [D35-B03] reported what is now called the Cavendish experiment: a torsion balance in which a light horizontal beam carried two small lead spheres near two large lead masses, and the gravitational attraction between them twisted the suspending wire by an angle measurable to a few arcseconds. Cavendish reported not a value of $G$ — the constant did not yet exist as a named quantity — but the mean density of the Earth, which he gave as about 5.48 times the density of water, with what he described as a plausible range of roughly 5.1 to 5.9 [D35-B03; Level A for the reported result, Level C for the exact range as quoted in modern retellings]. Combined with the known surface gravity $g$ and Earth's radius, the density fixes the absolute mass of the Earth and hence $G$ — Worked Example 3.1 carries this conversion.

**The lineage of G measurements.** Cavendish's torsion-balance method defined a measurement tradition that ran for two centuries: Friedrich Bessel's pendulum-deflection method (1841) gave an independent determination; Charles Boys and Marie Cornu (1890s) improved the torsion balance with quartz fibers and optical readout; Paul Heyl and coworkers (1940s–1950s) revived the pendulum technique at the National Bureau of Standards. Modern determinations use torsion balances, beam balances, and atom-interferometric free-fall methods at the $10^{-5}$–$10^{-4}$ relative-precision level [D35-B99; Level A].

**A caution on precision.** Unlike most CODATA constants, $G$ remains comparatively poorly determined: the CODATA 2022 recommended value $G = 6.67430(15)\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ carries a relative standard uncertainty near $2\times10^{-5}$, and the CODATA adjustment notes that independent measurements show scatter larger than their stated uncertainties [D35-B99; Level A for the value, Level C for the metrological interpretation]. The practical consequence is small — $GM_\odot$ and $GM_\oplus$, the products that enter orbital theory, are known to ~$10^{-10}$ through ranging data — but the epistemic point stands: the *absolute* scale of mass is the least precisely known fundamental constant, unlike any other pillar of physics.

### 2.3.2 The nineteenth-century anomalies

**Neptune: the anomaly that validated perturbation theory.** Uranus's orbit showed residuals of arcminute scale against tables computed without the outer planet. John Couch Adams (Cambridge) and Urbain Le Verrier (Paris) independently attacked the inverse problem: given Uranus's perturbations, what mass and orbit for an unseen body would reproduce them? Le Verrier's prediction — position, mass, and orbital elements published August 31, 1846 — was tested by Johann Galle at the Berlin Observatory on the night of September 23–24, 1846, within about a degree of the predicted position, and Neptune was found within days [D35-B65; Level A historical]. Neptune's mass was later fixed at roughly $17.1\,M_\oplus$, and its effect on Uranus confirmed the inverse-square law at ~30 AU — the first test of gravity at a scale three orders of magnitude beyond the Moon's orbit [Level B].

**Mercury: the anomaly that refused to yield.** While Neptune vindicated perturbation theory, Mercury exposed its limits. The observed longitude of Mercury's perihelion advances faster than Newtonian mechanics predicts. The total observed advance is about $5600''$ per century; the Newtonian contribution from the other planets accounts for roughly $5557''$ per century, leaving a residual of order $40''$–$43''$ per century that no combination of planetary masses, solar oblateness (later constrained), or an intra-Mercurial planet could explain [D35-B65; Level A for the observation, Level C for exact apportionment].

Care is required with the historical numbers: nineteenth-century estimates of the residual were not a single fixed value. Le Verrier's analyses in the 1850s gave values near $38''$–$38.5''$ per century depending on the data treated; Simon Newcomb's late-century reductions placed it near $43''$ per century; intermediate workers obtained values scattered across roughly $38''$–$43''$ per century, the spread reflecting differences in assumed planetary ephemerides and in the treatment of Earth's precession [D35-B65; Level C — the range $38''$–$43''$/cy is the correct statement, not any single value]. Le Verrier himself proposed Vulcan, a hypothetical planet interior to Mercury's orbit, to supply the missing precession — a hypothesis that occupied observers (and produced several claimed, never-confirmed detections) until Einstein's 1915 field equations accounted for the anomaly exactly, without new matter [D35-B65, D35-B08; Level A historical].

The conceptual importance of Mercury's anomaly is disproportionate to its size: $43''$ per century is an advance of about $0.1''$ per orbit, a relative effect of order $10^{-7}$ in the orbital phase — yet it was the first *precise, persistent, and unexplained* deviation of Newtonian gravity from observation. It sat unresolved for sixty years, and it is the anomaly that pointed directly at general relativity's one post-Newtonian correction.

**Worked Example 3.1 — from Earth's density to G.** *Purpose:* reproduce Cavendish's published quantity and convert it to the modern constant; demonstrates the anachronism-then-accuracy of the 1798 measurement.

*Given:* Cavendish's mean Earth density $\rho_E \approx 5.48\ \mathrm{g\,cm^{-3}} = 5.48\times10^{3}\ \mathrm{kg\,m^{-3}}$ [D35-B03]; mean Earth radius $R_E = 6.371\times10^{6}\ \mathrm{m}$; surface gravity $g = 9.80665\ \mathrm{m\,s^{-2}}$ (exact, defined).

*Relationships:* for a spherically symmetric Earth, $g = GM_E/R_E^2$ and $M_E = \tfrac{4}{3}\pi R_E^3\rho_E$; eliminating $M_E$ gives $G = 3g/(4\pi R_E\rho_E)$.

*Calculation:* $G = 3(9.80665)/(4\pi \times 6.371\times10^{6} \times 5.48\times10^{3})$. Numerator $= 29.42\ \mathrm{m\,s^{-2}}$; denominator: $4\pi R_E\rho_E = 4\pi(6.371\times10^{6}\ \mathrm{m})(5.48\times10^{3}\ \mathrm{kg\,m^{-3}}) = 4.388\times10^{11}\ \mathrm{kg\,m^{-2}}$. So $G \approx 29.42/4.388\times10^{11} = 6.71\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. Unit check: $\mathrm{m\,s^{-2}}/(\mathrm{kg\,m^{-2}}) = \mathrm{m^3\,kg^{-1}\,s^{-2}}$ ✓ — the dimensional signature of Newton's constant.

*Interpretation:* $6.71\times10^{-11}$ vs CODATA $6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ [D35-B99] — agreement to ~$0.5\%$, entirely within the uncertainty of Cavendish's density estimate and of the 1798 Earth's-radius data. This is the sense in which Cavendish measured $G$: he measured Earth's density; $G$ is the same number expressed in modern units (Level C — the conversion uses modern $R_E$, $g$, and treats Earth's density as uniform, an approximation accurate at the percent level). The unit check embedded above ($\mathrm{m\,s^{-2}}/(\mathrm{kg\,m^{-2}}) = \mathrm{m^3\,kg^{-1}\,s^{-2}}$ ✓) is the dimensional signature of Newton's constant.

**Worked Example 3.2 — Mercury's perihelion in orbit units.** *Purpose:* convert the arcsecond-per-century anomaly into a per-orbit advance and compare with the general-relativistic prediction $\Delta\omega = 6\pi GM_\odot/[a(1-e^2)c^2]$ per orbit (§5.5.1).

*Given:* Mercury semi-major axis $a = 5.7909\times10^{10}\ \mathrm{m}$, eccentricity $e = 0.20563$; sidereal period $T = 87.969\ \mathrm{d}$; solar mass parameter $GM_\odot = 1.3271244\times10^{20}\ \mathrm{m^3\,s^{-2}}$; $c = 2.99792458\times10^{8}\ \mathrm{m\,s^{-1}}$ [D35-B99].

*Calculation:* orbits per century $= 36525/87.969 \approx 415.2$. GR advance per orbit: $\Delta\omega = 6\pi(1.3271244\times10^{20})/[(5.7909\times10^{10})(1-0.20563^2)(8.9876\times10^{16})]$. Denominator: $a(1-e^2) = 5.7909\times10^{10} \times 0.95773 = 5.546\times10^{10}\ \mathrm{m}$; times $c^2$ gives $4.985\times10^{27}\ \mathrm{m^3\,s^{-2}}$. Numerator $6\pi GM_\odot = 2.503\times10^{21}\ \mathrm{m^3\,s^{-2}}$. Ratio $= 5.02\times10^{-7}\ \mathrm{rad}$; in arcseconds $\times 206265 = 0.1036''$ per orbit. Per century: $0.1036'' \times 415.2 \approx 43.0''$ per century.

*Interpretation:* the GR prediction matches the modern residual value (~$43''$/cy) to within the uncertainty of the planetary-mass model (Level B; the formula is a 1PN result derived in Part 5 — here it is used only as the historical endpoint of the anomaly). The same quantity expressed per orbit is only $0.104''$ — one part in ~$5\times10^{6}$ of the orbit's circumference in angle — which is why the anomaly took six decades of careful positional astronomy to establish and why its explanation required a relativistic theory, not a planetary hypothesis [Level A for the anomaly's reality, B for the GR match].

**Figure 2.2 (to be rendered).** Schematic of Mercury's perihelion precession: a highly eccentric orbit ($e \approx 0.21$) around the Sun at a focus, with the perihelion direction advancing by a small angle each orbit; the accumulated shift of $\sim 43''$ per century is shown as a slowly rotating apsidal line, with an inset noting the shift is exaggerated by roughly $10^{7}$ for visibility. Second panel: the observed-vs-Newtonian perihelion longitude as a function of epoch (schematic), showing the linear residual. Caption: "The Mercury perihelion anomaly: Newtonian mechanics accounts for ~$5557''$/cy of the observed ~$5600''$/cy advance; the residual $\sim 38''$–$43''$/cy (nineteenth-century estimates; modern value $43.11''$/cy) was unexplained until Einstein's November 1915 field equations produced exactly this advance as a one-post-Newtonian effect — the first empirical confirmation of general relativity."

**Figure 2.3 (to be rendered).** Schematic of the Cavendish torsion balance: a horizontal light beam suspended by a fine wire, with two small lead spheres at its ends near two large stationary lead masses; gravitational attraction produces a torque twisting the wire through a small angle read by a mirror-and-scale optical lever. Caption: "Cavendish 1798: attraction between laboratory lead masses twists a torsion fiber; the measured twist, combined with the wire's torsion constant calibrated by oscillation period, yields the mean density of the Earth — equivalently, the first quantitative determination of Newton's gravitational constant $G$."

---

## 2.4 The equivalence principle and the road to relativity

The second anomaly was not astronomical but conceptual: Newton's theory contained three distinct masses — inertial mass $m_i$ in $F = m_i a$, passive gravitational mass $m_p$ in $F = GMm_p/r^2$, and active gravitational mass $m_a$ in the field a body produces — with no stated reason they should be equal. The experimental program to test that equality, and the theoretical program to explain it, occupy the half-century before general relativity.

### 2.4.1 The Eötvös torsion-balance program

The decisive experimental instrument was the torsion balance, which Cavendish had used to measure *attraction between laboratory masses*; Roland Eötvös and collaborators turned it into a test of *the universality of free fall* by comparing the gravitational acceleration of different materials. Eötvös's first precision experiments date to 1885 (Budapest); the definitive series — Eötvös, Pekár, and Fekete — ran through 1922, comparing substances as different as platinum, copper, wood, and various salts on torsion fibers, with sensitivity quoted in the parameter $\eta$, the fractional difference in gravitational-to-inertial mass ratios [D35-B04; Level A historical].

The 1922 result established $|\eta| \lesssim 10^{-9}$-level agreement between materials — no detectable violation — and became the experimental foundation of the equivalence principle. The lineage continues today: later torsion balances (Eöt–Wash group) extended the bound, and the MICROSCOPE space mission reached the $10^{-15}$ level for titanium–platinum alloys [D35-B22; Level A]. The Eötvös program is thus the longest-running precision experiment in gravitational physics, a point whose significance becomes clear in Part 8, where equivalence tests bound entire classes of alternative theories.

Two conceptual currents fed the theory side. First, **Mach's principle** — the idea, associated with Ernst Mach's *Die Mechanik in ihrer Entwicklung* (1883), that inertial frames are determined by the distribution of matter — influenced Einstein from 1912 onward and would later motivate Brans–Dicke theory (§2.7.1) [D35-B58; Level B historical]. Second, Newtonian analysis already contained the seed of what became the **Nordtvedt effect**: if gravitational energy itself sources gravity anomalously, extended bodies (Earth, Moon) can violate the equality of inertial and gravitational mass at a level proportional to their self-binding energy. Nordtvedt's systematic formulation is a 1968 result (§2.7.2), but the precursor idea was live in the equivalence debates of the period [D35-B20; Level B].

### 2.4.2 Einstein 1907–1911: the equivalence principle as foundation

**The 1907 review article.** In "Über das Relativitätsprinzip und die aus demselben gezogenen Folgerungen" (*Jahrbuch der Radioaktivität und Elektronik* 4, 1907, 411–462), Einstein — then a technical expert at the Bern patent office — published what he later called his "happiest thought": a person in free fall does not feel their own weight, so locally, gravity is indistinguishable from acceleration. The article is the conceptual birth certificate of general relativity: it stated the equivalence principle in embryo, predicted the gravitational redshift of spectral lines, and derived a first estimate that light should be deflected by a gravitational field, though only at order-of-magnitude accuracy [D35-B65; Level A historical]. It also contained a wrong assumption — that the speed of light in a gravitational field is unaffected by gravity — whose correction in 1911 produced the famous factor-of-two error (§2.4.2 below). The 1907 paper is thus simultaneously the most important and one of the most instructive failed derivations in the history of physics: the principle was right; the implementation was not yet possible without the field equations.

**The 1911 light-bending prediction.** In "Über den Einfluß der Schwerkraft auf die Ausbreitung des Lichtes" (*Ann. Phys.* 35, 1911, 898–908) [D35-B05], working in Prague, Einstein computed starlight deflection using a scalar theory of gravity in which only the time-time component of the metric is perturbed. His result: a ray passing at the solar limb is bent through $\alpha_{\rm 1911} = 2GM_\odot/(c^2R_\odot) \approx 0.83''$ (his published value, using the data of his day) [D35-B05; Level A]. Einstein immediately recognized this as eclipse-testable and urged astronomers to try. The prediction was half the correct general-relativistic value, $\alpha_{\rm GR} = 4GM_\odot/(c^2R_\odot) \approx 1.75''$, because the 1911 theory included only gravitational time dilation (the $g_{00}$ term) and missed the spatial curvature (the $g_{ij}$ terms) the field equations would supply. The missing factor of two is the quantitative signature of spacetime curvature beyond a scalar potential — precisely the content general relativity added in November 1915 [D35-B06, D35-B08; Level B].

**The Nordström rival.** While Einstein struggled toward a tensor theory, Gunnar Nordström built a complete, self-consistent *scalar* theory of gravitation — "Zur Theorie der Gravitation vom Standpunkt des Relativitätsprinzips" (*Ann. Phys.* 42, 1913, 533–554), with subsequent papers in 1913–14 [D35-B09]. Nordström's theory treats gravity as a scalar field sourcing a conformally flat metric, $g_{\mu\nu} = (1+\Phi/2c^2)^2\,\eta_{\mu\nu}$-type structure, and it is Lorentz-covariant, energy-conserving, and — decisively — it predicts exactly the $0.83''$ light bending of Einstein's 1911 calculation and *no* additional perihelion advance beyond Newtonian perturbation theory. By late 1915 Nordström's theory was Einstein's principal competitor: it was simpler, already published, and consistent with all the weak-field data then available. The contest was settled not by aesthetics but by the two anomalies: Mercury's perihelion and the correct factor of two in light bending — both of which required the nonlinear tensor structure that Nordström's scalar field could not produce [D35-B09, D35-B65; Level A historical]. The episode is a model case for how physics adjudicates between theories: the victor was decided by which theory could absorb the anomalies, not by which was more elegant.

---

## 2.5 The birth of general relativity and the first gravitational-wave calculation

### 2.5.1 November 1915: field equations, Hilbert, and the 1916 foundations

**The four November papers.** Einstein presented his field equations to the Prussian Academy in a sequence of four communications in November 1915 [D35-B08; Level A historical]. The November 4 paper attempted an equation that failed to reproduce the correct perihelion advance; the November 11 paper introduced the Ricci tensor as the gravitational field operator but still missed the perihelion by a factor related to an incorrect trace term; the November 18 paper presented essentially the correct equation, $R_{\mu\nu} = -\kappa(T_{\mu\nu} - \tfrac{1}{2}g_{\mu\nu}T)$ in modern notation; and the November 25 paper gave the final covariant form, now written

$$G_{\mu\nu} \equiv R_{\mu\nu} - \tfrac{1}{2}Rg_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu},$$

(the sign convention depends on metric signature — see Part 5 §5.4.1 for the fixed convention). Einstein immediately applied the equations to Mercury and obtained the anomalous advance of $43''$ per century — the first derivation of a previously unexplained observation from a new fundamental theory [D35-B08; Level A]. This is the unique event in physics where a theory's confirmation and its rival's elimination were computed in the same week: Nordström's scalar theory, presented to the same Academy in November 1915, could not produce the perihelion advance, and Einstein's tensor equations could [D35-B65].

**The Hilbert priority question.** The derivation of the field equations is not solely Einstein's. David Hilbert submitted a paper deriving gravitational field equations from a variational principle on November 20, 1915 — five days before Einstein's final communication appeared in print — published December 20 in the *Göttinger Nachrichten* [D35-B65; Level A historical]. Hilbert used the same Ricci-tensor structure Einstein had presented on November 18. The priority dispute — did Hilbert obtain the equations independently or from Einstein's lectures? — has been examined by historians, who generally conclude Hilbert had Einstein's November 18 equations before completing his variational formulation: Einstein supplied the physics, Hilbert the mathematical machinery and the variational principle that became the standard route to the equations [D35-B65; Level C on the precise sequence of private communications]. The dispute was conducted with unusual civility — Hilbert publicly acknowledged Einstein's priority for the physical theory — and remains a canonical case study in the sociology of discovery.

**The 1916 foundations paper.** Einstein's "Die Grundlage der allgemeinen Relativitätstheorie" (*Ann. Phys.* 49, 1916, 769–822) [D35-B06] is the general relativity of record: it defines the metric, the affine connection, the curvature tensors, the field equations, the geodesic equation, and the Newtonian limit — the complete kinematic and dynamical framework. The paper also contains the famous "hole argument" and the resolution of the coordinate-dependence problem that had troubled Einstein since 1913. Everything in Part 5's field-equation layer descends from this paper; its content is stated here at the level needed for the historical narrative and treated at full mathematical depth in Part 5 (with D17 owning the geometric foundations per the boundary ruling of §1.4) [D35-B06, D35-B58].

### 2.5.2 Gravitational waves: the 1916 quadrupole paper and the 1937–38 debate

**The first radiation calculation.** The same year, Einstein published "Näherungsweise Integration der Feldgleichungen der Gravitation" (*Sitzungsber. Preuss. Akad. Wiss.*, 1916, 688–701) [D35-B07] — the first calculation of gravitational-wave energy loss in the weak-field limit. Working to lowest order in the field strength, Einstein found that a binary system loses energy through gravitational radiation, and that the leading-order term is a *quadrupole* process: the mass monopole and dipole terms vanish identically (the monopole by mass conservation, the dipole by momentum conservation and the equivalence of inertial and gravitational mass). The radiated power scales as $L \sim (G/c^5)\,\langle \dddot{Q}_{ij}\dddot{Q}^{ij}\rangle$-type expressions — the quadrupole formula whose modern form is developed in Part 4 §4.8 — and Einstein used it to show that a binary would inspiral on a calculable timescale [D35-B07; Level A for the paper's existence and content, Level B for the formula's modern correctness]. Einstein's 1918 follow-up paper ("Über Gravitationswellen," *Sitzungsber.* 1918, 154–167) gave the corrected quadrupole formula with the proper factor — the 1916 paper's numerical coefficient was later found to need revision — and it is the 1918 version that enters the standard literature [D35-B64; Level B historical].

**The 1937–38 controversy.** For two decades the reality of gravitational waves was debated even by their originator. In 1936 Einstein, with Nathan Rosen, argued that plane gravitational waves might be coordinate artifacts — submitted to *Physical Review*, rejected on grounds of errors, and published as "On gravitational waves" (*J. Franklin Inst.* 43, 1937, 43–54) [D35-B33]. The argument — that coordinates could be chosen making the wave locally flat — was technically correct but physically misleading: it confused gauge freedom with physical reality. The resolution came in 1938, when Einstein with Infeld and Rosen constructed explicit plane-wave solutions that could not be transformed away, and Hoffmann (1937) showed the perihelion advance and light deflection emerging from the full field equations [D35-B33, D35-B65; Level A historical]. The episode is a cautionary tale about the difference between *coordinate* and *physical* degrees of freedom — the same distinction that later defines the transverse-traceless gauge of the modern theory (Part 3 §3.6).

The 1915–18 sequence — field equations, Mercury's advance, the quadrupole formula, and the eventual acceptance of gravitational waves as physical — established the conceptual skeleton of the entire modern theory. What remained was to test it. The 1919 eclipse expedition testing the light-bending prediction, and the half-century of alternative theories and precision experiments that followed, are the subject of Installment 04.

---

## WORKED EXAMPLE status note

Two worked examples appear above: 3.1 (Cavendish density → G conversion, with unit check) and 3.2 (Mercury perihelion anomaly: arcseconds/century → arcseconds/orbit → GR prediction comparison). Both use only CODATA constants [D35-B99] and the parameters stated inline; no results are imported from later installments.

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 2 §2.3.1 (Cavendish 1798 experiment, density-of-Earth result, G-determination lineage Bessel/Cornu–Boys/Heyl, CODATA 2022 G value and its comparatively large uncertainty), §2.3.2 (Neptune/Uranus perturbations and Le Verrier/Adams/Galle 1846; Mercury perihelion anomaly with the correct 19th-century range ~38″–43″/cy; Vulcan hypothesis), §2.4.1 (Eötvös torsion-balance program 1885–1922, η ~ 10⁻⁹; Mach's principle; Nordtvedt-effect precursor flagged to §2.7.2), §2.4.2 (Einstein 1907 equivalence review and gravitational redshift; Einstein 1911 light-bending 0.83″ and its factor-of-two error; Nordström scalar theory as rival), §2.5.1 (Einstein's four November 1915 papers; field equations; Mercury application; Hilbert priority dispute; 1916 foundations paper), §2.5.2 (Einstein 1916 quadrupole paper; 1918 correction; Einstein–Rosen 1937/38 wave debate; Hoffmann). Two worked examples (3.1, 3.2), two figure descriptions (2.2, 2.3).

**Exact next scope:** Installment 04 = Part 2 §2.6–2.8:
- §2.6.1 Early solar-system tests: Eddington/Dyson–Eddington–Davidson 1919–1920 eclipse deflection; modern VLBI precision; Pound–Rebka 1960 gravitational redshift;
- §2.6.2 Shapiro delay 1964 proposal and radar tests (1968–1971); GP-B 2011; Cassini γ constraint 2003;
- §2.7.1 1960s alternatives: Dicke's Princeton program (Eöt–Wash torsion balances, rotating-frame experiments, Mach influence); Brans–Dicke 1961 scalar–tensor;
- §2.7.2 Nordtvedt 1968 effect; Will & Nordtvedt 1972 PPN formalism; the parameterized test program;
- §2.8.1 Hulse–Taylor 1974/75 binary pulsar; orbital decay and the 1993 Nobel Prize; Taylor–Weisberg ongoing tests;
- §2.8.2 Double pulsar J0737−3039A/B; PSR J1738+0333 dipole bound; PSR J1909−3744;
- §2.9.1–2.9.2 Weber bars and the interferometer proposals/construction era (per TOC, this installment may split at §2.9 depending on length).

**Open flags for next installment:** the 1919 eclipse result's systematic-error debate (Dyson–Eddington–Davidson 1920 vs modern reanalyses — flag Level C on exact precision claims); Nordtvedt parameter sign conventions differ between Will and Damour–Esposito-Farèse (declare convention when PPN introduced); binary-pulsar orbital-decay agreement percentages must be quoted with their epoch (1979 vs 2000s precisions differ by an order of magnitude).

**Cumulative word count (this installment):** 4,018 words per `wc -w` · **Cumulative treatise:** 10,763 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018).

---
*End of PHYS-D35-Inst-03.md*
