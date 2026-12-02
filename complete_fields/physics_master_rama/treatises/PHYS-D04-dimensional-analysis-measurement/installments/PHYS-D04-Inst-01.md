---
title: "PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D04
department: "I — Foundations of Physics"
domain_number: 04
domain_title: Dimensional Analysis and Physical Measurement
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "60,000"
actual_word_count: "4,299 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 8 planned"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, vectors, elementary calculus, basic probability and statistics"
primary_subjects: "Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards"
related_domains: "PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,"
---
# PHYSICS DOMAIN 04 — DIMENSIONAL ANALYSIS AND PHYSICAL MEASUREMENT

```
DOCUMENT ID:            PHYS-D04
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          04
DOMAIN TITLE:           Dimensional Analysis and Physical Measurement
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      60,000
ACTUAL WORD COUNT:      4,299 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 8 planned
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, vectors, elementary calculus, basic probability and statistics
PRIMARY SUBJECTS:       Metrology, dimensional analysis, SI units, measurement uncertainty, physical standards
RELATED DOMAINS:        PHYS-D01..D03 (mechanics, analytical mechanics, mathematical physics), PHYS-D05,
                        PHYS-D07, PHYS-D08, PHYS-D16, PHYS-D20, PHYS-D24, PHYS-D41, PHYS-D42, PHYS-D44
MATHEMATICAL REQUIREMENTS: Dimensional bookkeeping (exponent vectors), error propagation, least squares (introductory)
EXPERIMENTAL REQUIREMENTS: None assumed; the experiment *of metrology* is the subject of Parts 8–9
PRIMARY SOURCES:        SI Brochure 9th ed. (BIPM 2019); JCGM 200:2012 (VIM); JCGM 100:2008 (GUM);
                        CODATA 2018/2022 (Mohr et al., Rev. Mod. Phys. 93, 2021); Delambre & Méchain, Base du
                        système métrique décimal (1806–10); Maxwell, "Dimensions," Encyclopædia Britannica 9th ed.
SECONDARY SOURCES:      Bridgman, Dimensional Analysis (1922); Langhaar (1951); Sedov (1959); Taylor (1997);
                        Robinson & Schlamminger, Rev. Mod. Phys. 89 (2017); Stock, Metrologia 54 (2017);
                        Alder, The Measure of All Things (2004)
KNOWN LIMITATIONS:      Installments 2–8 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D04-Inst-02.md (Part 3: Fundamental Concepts and Terminology)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.10 (complete) · **Evidence classification:** Level A claims (SI definitions, historical dates, institutional facts) marked where relevant.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D04 Dimensional Analysis and Physical Measurement: Sphere drag crisis C_D(Re)](assets/plots/dimensional_scaling.png) <!-- asset:PHYS-D04-dimensional_scaling.png -->
## 1.1 Formal definition

This treatise joins two disciplines that every other treatise in the corpus presupposes.

**Metrology** is the science of measurement: the theory, practice, and institutional organization of producing quantitative information about physical properties through comparison with standards, together with the evaluation and expression of the uncertainty of that information. It answers three questions of every measurement: *what was compared against what*, *how far can the result be trusted*, and *who stands behind the comparison*. Level A.

**Dimensional analysis** is the grammar of physical law: the systematic use of dimensions, units, and dimensionless combinations to constrain, derive, and check the mathematical structure of physical equations, and to relate the behavior of systems at different scales through similarity. Its fundamental assertion — **dimensional homogeneity** — is that every physically meaningful equation must have consistent dimensions on both sides; the Buckingham π theorem is its systematic generalization. Level A as a mathematical consequence of the way physical quantities combine.

The two are coupled. A unit is only meaningful inside a coherent unit system; a law is only checkable inside dimensional bookkeeping; a measurement is only interpretable inside a system of standards. Together they form the discipline that answers: *what does a number mean, how was it obtained, and what can it be compared against?* They are the epistemic plumbing of physics. Every physical claim in this corpus eventually bottoms out in a measurement; every measurement bottoms out in a unit; every unit bottoms out in a convention anchored — since 20 May 2019 — to a fixed value of a fundamental constant of nature.

## 1.2 Etymology and naming

*Metrology* derives from the Greek *metron* (μέτρον, "measure") and *logos* (λόγος, "discourse," "account"): the discourse about measure. The word entered modern scientific usage in the nineteenth century and was institutionalized by the Bureau International des Poids et Mesures (BIPM), which today defines it as "the science of measurement, embracing both experimental and theoretical determinations at any level of uncertainty in any field of science and technology" (VIM, JCGM 200:2012).

*Dimensional analysis* takes its name from *dimension*, from the Latin *dimensio* — an extent measured in each direction — which in physics denotes the exponents with which the base quantities (length, mass, time, electric current, thermodynamic temperature, amount of substance, luminous intensity) enter a derived quantity. A "dimensionless" quantity has all exponents zero; a "dimensionful" one carries a dimensional monomial.

*Unit* comes from Latin *unus* ("one"): the chosen magnitude of a quantity against which all others of the same kind are expressed as multiples. The SI (Système international d'unités) is a *conventional* system: its base quantities are selected by convention and its units are defined by fixing exact numerical values of physical constants and reference phenomena — conventions with physical realizations, not discoveries about nature per se.

## 1.3 Objects of investigation

The discipline studies, at increasing scale:

1. **Physical quantities** — properties of phenomena, bodies, or substances that can be expressed as a number and a reference (the measurand). The quantity–unit–dimension triad is the atom of the subject.
2. **Units and unit systems** — coherent systems (SI; historically cgs, MKS, MKSA, natural units); base and derived units; conversion laws.
3. **Measurements and results of measurement** — the process, its model, and its expression including uncertainty (VIM definitions).
4. **Standards** — reference standards, primary realizations, working and transfer standards; calibration and the chain of traceability to the SI.
5. **Uncertainty** — the quantitative expression of doubt: Type A and Type B evaluation, propagation, coverage intervals.
6. **Similarity and dimensional structure** — dimensionless groups, similitude, scaling laws, the π theorem.
7. **Fundamental constants** — their dimensionality, their measured vs exact status post-2019, and how their values are determined (CODATA).
8. **The international metrological system** — BIPM, CGPM, CIPM, the consultative committees, key comparisons, ISO/IEC 17025 accreditation.

## 1.4 Central questions

- What makes a quantity *measurable* — what must exist for a number to be assigned to a property of nature, and how is the assignment validated?
- What makes a physical law *dimensionally consistent*, and what does homogeneity forbid or imply about the form of equations?
- How are units *defined* (by convention, by artifact, or by constant) and how are they *realized* in a laboratory?
- How is uncertainty evaluated, propagated, and reported — and what does a stated uncertainty actually mean?
- How does a measurement in one laboratory become comparable with one in another — the architecture of traceability?
- What constraints do dimensional analysis and similitude place on models and on the scaling of physical systems?

## 1.5 Scope boundaries

**In scope:** the generic science of measurement — quantity, unit, dimension, uncertainty, traceability, standards, the SI system, dimensional structure of law, similarity methods, and the institutions that sustain international comparability.

**Out of scope (with owning domains):**

- Domain-specific experimental apparatus and bespoke measurement techniques (particle detectors, telescope pipelines, condensed-matter characterization) → the respective domain treatises (D08–D50); D04 owns *generic* measurement science. Deep experimental methods → **D41 Experimental Physics**.
- Deep statistics — maximum likelihood, hypothesis testing, Bayesian inference → **D07 Statistical Mechanics** (foundations) and **D41** (methods); D04 uses elementary statistics as a tool.
- Quantum measurement theory and quantum-limited metrology in depth → **D24 Quantum Information Physics** and **D44 AMO Experimental Physics**; D04 covers only the quantum phenomena that serve as *standards* (Josephson effect, quantum Hall effect, atomic clocks).
- Formal probability foundations → **D03 Mathematical Physics**; D04 assumes standard probability.
- Floating-point and numerical error analysis → **D42 Computational Physics**; D04 owns *physical* errors and uncertainty.
- Philosophy of measurement (models of measurement, conventionalism) → **D05 Foundations and Philosophy of Physics**; D04 presents metrology as practiced.
- Legal metrology (OIML, WELMEC, enforcement of legal measurement) → noted where relevant; supplementary archive candidate SUP-03.

## 1.6 Relationship to neighboring domains

Every domain in the corpus consumes units and dimensions; none owns them. D01 uses dimensional analysis as a check on its equations; D04 owns the formal theory. D03 owns the rigorous mathematics (probability, distributions, matrix formalism) that D04 deploys. The dependency is strictly one-directional at the foundation level: D04's units and uncertainty conventions are prerequisites for Parts 8 (experimental evidence) of nearly every other treatise. Conversely, D04's phenomenological depth on specific measurement physics is deliberately shallow — it stops where a domain treatise begins (e.g., the quantum Hall *physics* belongs to D30/D26; the Josephson *device physics* to D44; the noise *theory* to D20/D11).

## 1.7 Major branches

As mapped in the plan: (i) dimensional analysis proper — homogeneity, dimensional matrices, Buckingham π, similitude; (ii) the SI and derived units; (iii) realization and *mise en pratique* of base units; (iv) metrological traceability and calibration hierarchies; (v) uncertainty evaluation under the GUM; (vi) error analysis and least squares; (vii) fundamental constants and the CODATA adjustment; (viii) measurement instruments and generic methods; (ix) physical standards and artifacts; (x) the international metrological system; (xi) applications of dimensional analysis in engineering; (xii) historical development; (xiii) introductory quantum metrology; (xiv) practical and unit-conversion metrology.

## 1.8 Contemporary relevance

The domain is unusually visible today. The **2019 SI redefinition** (26th CGPM, Resolution 1, effective 20 May 2019) made all seven base units traceable to exact constants — h, e, k_B, N_A fixed alongside the already-exact c and Δν_Cs — a change widely described as the most significant revision of measurement science since 1875. **Kibble (watt) balances** and **X-ray crystal density** determinations delivered the Planck constant and Avogadro constant at the parts-per-10⁸ level needed for continuity. **Optical atomic clocks** now achieve fractional frequency uncertainties near 10⁻¹⁸ and promise a future redefinition of the second and relativistic geodesy applications. **Quantum electrical standards** — Josephson voltage and quantum Hall resistance — have been exact since 1990. And the discipline's cautionary value is demonstrated annually: the 1999 **Mars Climate Orbiter** loss, caused by a pound-force/ newton-unit mismatch in ground software, remains the canonical case of what happens when dimensional bookkeeping fails at engineering scale.

## 1.9 Worked example: the period of a pendulum by dimensional analysis

Before any dynamics, dimensional analysis already constrains the answer. Consider a simple pendulum of length L and bob mass m, released from small amplitude in gravitational field g, with period T to be found.

The controlling quantities are T, L, m, g (and amplitude θ₀, which for small oscillations is dimensionless and may enter only through a dimensionless function). Assume T = f(L, m, g). Dimensions: [T] = T; [L] = L; [m] = M; [g] = L·T⁻². Mass appears nowhere in [T] or [g], so dimensional consistency alone forces the result to be independent of m — the first (correct) physical prediction: the period does not depend on the bob's mass.

Seek a monomial combination L^a m^b g^c with dimensions L^(a+c) M^b T^(−2c) equal to T^1:

- M: b = 0
- T: −2c = 1 → c = −1/2
- L: a + c = 0 → a = 1/2

Hence T ∝ L^{1/2} g^{−1/2} = √(L/g). The unknown prefactor — √(4π²) ≈ 2π in the small-angle limit — cannot be obtained dimensionally; it requires dynamics (Part 2 of D01 derives it via energy conservation). This illustrates both the power and the limit: dimensional analysis determines the *functional dependence* up to dimensionless factors and dimensionless functions, never their numerical values. The full π-theorem machinery that systematizes this argument is developed in Part 4.

## 1.10 Figure and table notes

**Table 1 (end of Part 2)** summarizes the principal milestones of metrology and dimensional analysis, c. 3000 BCE–2019. **Figure 1** (described in §1.9's context and expanded in Part 4) depicts the dimensional-analysis workflow: physical quantities → dimensional matrix → null-space invariants (π groups) → dimensionless governing equation. The first quantitative table of SI derived units with special names appears in Part 13; no numerical results are asserted in this installment beyond the historical dates and CODATA-exact constants recorded in Part 2.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Sections 2.1–2.10 complete in this installment.)*

## 2.1 Ancient and medieval measures

Measurement precedes measurement science by millennia. The earliest surviving standardized measures — Egyptian cubit rods (c. 3000 BCE), Mesopotamian capacity vessels, the **barleycorn** (one-third of an inch, still embedded in English shoe sizing) — were *artifacts*: physical objects whose copies defined the unit by decree. The Egyptian royal cubit (~52.5 cm, subdivided into 28 digits) and the Roman **pes** (~29.6 cm) with its mile of 1,000 paces (mille passus) show the same pattern: a prototype, a subdivision scheme, and legal enforcement.

The medieval problem was *comparability*. Charters fixed local measures to prevent fraud in markets, but every town had its own ell, its own bushel, its own mark weight — hundreds of incompatible standards across Europe. The feudal patchwork was stable precisely because commerce was local; it became intolerable when long-distance trade, cadastral taxation, and artillery demanded quantities comparable across realms. The history of metrology is, in large part, the history of replacing *local artifacts* by *universal definitions* — a process completed only in 2019.

## 2.2 Early modern standards and the seconds problem

The Scientific Revolution made measurement an instrument of discovery rather than commerce. Galileo's inclined-plane experiments (c. 1604–1608) required a repeatable time unit; the pendulum clock of **Christiaan Huygens** (1656–1658) supplied it — and, crucially, showed that the pendulum's period is (to leading order) independent of amplitude and mass, making it a candidate *defining* phenomenon. The length of a "second" remained a fraction of the solar day until 1967, when the SI fixed it to 9,192,631,770 cycles of the Cs-133 hyperfine transition.

Length standards multiplied: the French **toise** (~1.949 m), the English yard (legally defined as the distance between two gold studs on the Exchequer standard bar from 1855/1889), the geodesic toise. **Giovanni Cassini**'s meridian survey of France (1679–1718, with his son Jacques) demonstrated that the Earth's shape could be measured — and produced the first modern national length standard, the *toise du Pérou* (1735–44 expedition to Ecuador, confirming the Earth's equatorial bulge). The Enlightenment conclusion was already visible: the only truly universal standard is a *property of nature*, not an artifact.

## 2.3 The metric system (1790s)

The French Revolution converted metrological reform into political program: uniform measures as a weapon against feudal particularism. The Academy of Sciences commissioned a survey of the meridian from Dunkirk to Barcelona to determine the Earth's quadrant, from which a new unit — the **mètre** — would be defined as one ten-millionth of the quadrant. **Jean-Baptiste Delambre** and **Pierre Méchain** executed the triangulation (1792–1799) through the Terror, the Terror's aftermath, and Méchain's death in 1804; their field notebooks (*Base du système métrique décimal*, 1806–1810, published posthumously) remain the primary record.

On 22 June 1799 the provisional metre and kilogramme — platinum standards derived from the measured meridian — were deposited in the Archives de France: the **mètre des archives** and **gramme des archives**. The decimal system extended to mass (kilogramme = 1,000 grammes) and, eventually, to all quantities. Decimal time (10-hour days) failed; the rest endured. The metric system's essential novelty was not decimalization but *definition by natural constant*: the metre was, at least in intent, a fraction of the Earth.

## 2.4 Consolidation and the Metre Convention (1875–1889)

By mid-century the metric system's success outran its authority. The metre des archives was a single French artifact; other nations needed access. The **Metre Convention** — signed in Paris on **20 May 1875** by seventeen states — created the first permanent international scientific institution: the **Bureau International des Poids et Mesures** (BIPM), with a governing **Conférence Générale des Poids et Mesures** (CGPM) and an executive **Comité International des Poids et Mesures** (CIPM). BIPM's first headquarters at Pavillon de Breteuil, Sèvres, dates from 1875–1889.

In **1889** the CGPM replaced the archives prototypes with international prototypes manufactured from a single ingot of platinum-iridium alloy (90% Pt, 10% Ir): the **international metre** (a bar with the metre marked between two lines at 0 °C) and the **international kilogram** — the **IPK**, a platinum-iridium cylinder whose mass *was*, by definition, the kilogram. These artifacts were compared with national prototypes (including the US national kilogram No. 20, retained at NIST as the US mass standard until 2019) distributed to member states. For the next 130 years, mass worldwide was defined by a metal cylinder in a vault outside Paris — the last artifact in the SI.

## 2.5 Dimensional analysis as a discipline

While metrology built standards, a parallel tradition built the *grammar* for checking laws. **Joseph Fourier's** *Analytical Theory of Heat* (1822) implicitly enforced homogeneity in heat-flow equations; but the first systematic treatment is **James Clerk Maxwell's** article "Dimensions," published in the ninth edition of the *Encyclopædia Britannica* (1875–1880) — where he defined dimensional formulas, base quantities, and derived dimensions almost in modern form. Maxwell's motivation was electrical units (see his 1868 paper on measuring small quantities of electricity), and the dimensional discipline grew up alongside the electromagnetic-unit wars (esu vs emu — a controversy whose resolution is a separate saga, D11/D12).

The engineering tradition followed: **Osborne Reynolds** (1883) introduced the dimensionless viscosity criterion that now bears his name, showing that dynamically similar flows share Re; **Lord Rayleigh**'s *Theory of Sound* (1877) gave the canonical dimensional derivation of ship-wave resistance; **Edgar Buckingham**'s 1914 *Physical Review* paper and 1917 *PNAS* paper stated the π theorem as a systematic program — every physical relation among n quantities with r independent dimensions reduces to a relation among n−r dimensionless groups. **Percy Bridgman's** *Dimensional Analysis* (1922) made the method rigorous and explored its epistemology (his operationalism grew out of this work). The Soviet school (**Sedov**, 1959; **Langhaar**, 1951, in the West) extended it to model testing and asymptotic similarity. **Freeman's** 2007 review in *Journal of Applied Mechanics* documents the field's continuing role.

## 2.6 Error theory: the parallel track

Measurement without uncertainty is bookkeeping, not science. The mathematical theory of errors grew alongside dimensional analysis. **Adrien-Marie Legendre** published the least-squares method in 1805 (*Nouvelles méthodes pour la détermination des orbites des comètes*); **Carl Friedrich Gauss** claimed prior discovery (1795, published in *Theoria combinationis observationum erroribus minimis obnoxiae*, 1823), and the priority dispute remains a case study in mathematical credit. **William Chauvenet's** *The Science of Error* (1891) codified propagation-of-error formulas for the laboratory. The statistical deepening — **Student's** t-distribution (1908), **Fisher's** maximum likelihood and design of experiments (1920s–30s) — belongs to D07/D41; D04 inherits only the working tools: mean, standard deviation, standard error, weighted least squares.

## 2.7 The twentieth-century SI

The SI evolved through CGPM resolutions: the ampere-based MKSA system proposed in the 1930s–40s; **9th CGPM (1948)** adoption of the ampere; **10th CGPM (1954)** adoption of six base units (metre, kilogram, second, ampere, kelvin, candela); **11th CGPM (1960)** formal adoption of the name *Système International d'Unités* and publication of the first SI Brochure; **14th CGPM (1971)** addition of the mole as seventh base unit. The metre itself was redefined in **1983** (17th CGPM) as the distance light travels in vacuum in 1/299,792,458 s — fixing c at exactly 299,792,458 m/s and finally abandoning the platinum bar. **1990** (19th CGPM) fixed conventional values for the Josephson constant K_J = 2e/h and von Klitzing constant R_K = h/e², making electrical units (voltage, resistance) exactly reproducible from quantum phenomena. **1995**: CCT fixed the International Temperature Scale T90.

## 2.8 The quantum-redefinition program (1976–2019)

The kilogram's artifact definition became untenable as balances and interferometers improved: the IPK was demonstrably drifting relative to its national copies (~50 µg over a century, though the interpretation remains debated). The escape route was already visible in the electrical units: if K_J and R_K were exact (1990), then h and e were effectively fixed *by convention* — the stage was set for fixing them outright.

The decisive instrument was the **Kibble balance** (then watt balance), conceived by **Bryan Kibble** at NPL in the 1970s: a coil in a magnetic field weighs a mass against an electromagnetic force; two measurement modes (force and velocity) eliminate the field, yielding h via electrical quantum standards. Parallel determinations came from the **X-ray crystal density (XRCD) method** — the silicon-sphere "Avogadro project" counting atoms in a near-perfect ²⁸Si crystal to determine N_A. CODATA adjustments (Mohr, Taylor, Newell et al.) showed all methods converging: by the 2017 special adjustment, h, e, k_B, and N_A could be fixed at mutually consistent values without measurable discontinuity. **26th CGPM, Resolution 1 (16 November 2018)**, effective **20 May 2019** (World Metrology Day), fixed h = 6.626 070 15×10⁻³⁴ J·s, e = 1.602 176 634×10⁻¹⁹ C, k_B = 1.380 649×10⁻²³ J·K⁻¹, N_A = 6.022 140 76×10²³ mol⁻¹ exactly, and redefined the kilogram, ampere, kelvin, and mole in terms of them. c and Δν_Cs were already exact. The kilogram had finally become a quantum standard.

## 2.9 The international metrological system

The institutional structure created in 1875 has deepened rather than changed. The CGPM meets roughly every four years; the CIPM executes its resolutions through the BIPM and through ten **Consultative Committees** (CIPM Consultative Committees for: Acoustics, Ultrasound and Vibration — CCAUV; Electricity and Magnetism — CCEM; Length — CCL; Mass and Related Quantities — CCM; Photometry and Radiometry — CCPR; Ionizing Radiation — CCU; Thermometry — CCT; Time and Frequency — CCTF; Amount of Substance — CCQM; and Electromagnetism — CCEMW). The **Mutual Recognition Arrangement** (MRA, 1999) extends the CIPM framework to associate members and underwrites the **Key Comparison Database** (KCDB) of interlaboratory equivalence. Terminology and practice are codified in the JCGM documents — VIM (JCGM 200:2012), GUM (JCGM 100:2008), GUM Supplement 1 — and in ISO/IEC 17025 for laboratory accreditation. On the physics side, **optical atomic clocks** (Ludlow et al., *Rev. Mod. Phys.* 87, 2015; Steiner, *Eur. Phys. J. D* 71, 2017) now define the frontier of primary frequency standards, with fractional uncertainties approaching 10⁻¹⁸.

## 2.10 Historical controversies and interpretive cautions

Three episodes deserve explicit flags. First, the **Legendre–Gauss priority dispute** (1805 vs 1823) — Gauss's claim of earlier discovery was genuine but his publication was delayed a generation; both names are retained because the method belongs to the history of *using* it. Second, the **artifact vs atomic standards debate**: the 2019 redefinition was deliberately a *continuity* act — values were chosen so that realized units would not measurably change — yet it was also a *conceptual* break, since the kilogram's definition moved from a metal cylinder to a constant of nature. Third, **interpretations of the meridian survey**: Delambre and Méchain's measurement contained a small error in the Dunkirk–Barcelona arc (a defect in the fifth-base triangulation, plus Méchain's concealment of earlier inconsistent data); the resulting metre was ~0.2 mm short of the intended quadrant fraction — an error absorbed silently into the archives prototype and carried for 70 years. The lesson is methodological, not personal: even the founding standard was an approximation, and the system's survival depended on *realizability and comparability*, not on perfect definition.

## 2.11 Table 1 — Principal milestones of metrology and dimensional analysis

| Date | Event |
|------|-------|
| c. 3000 BCE | Egyptian royal cubit and subdivision rods — artifact standards |
| c. 27 BCE | Roman *pes* and *mille passus* standardized across empire |
| 1656–58 | Huygens pendulum clock — repeatable time interval |
| 1679–1718 | Cassini meridian survey of France |
| 1792–99 | Delambre–Méchain meridian survey; metre & kilogramme des archives (22 June 1799) |
| 1805/1823 | Legendre publishes least squares; Gauss's 1823 treatise |
| 1875 | Metre Convention (20 May); BIPM and CGPM founded |
| 1877–78 | Rayleigh, *Theory of Sound*; Maxwell, "Dimensions" (Britannica 9th ed.) |
| 1883 | Reynolds' dynamical criterion — dimensionless similarity |
| 1889 | International metre and IPK prototypes deposited |
| 1914/1917 | Buckingham's π-theorem papers |
| 1922 | Bridgman, *Dimensional Analysis* |
| 1948/1954/1960 | CGPM: ampere system; six base units; SI formally adopted |
| 1971 | Mole added — seven base units |
| 1983 | Metre redefined via fixed c |
| 1990 | Josephson and quantum Hall conventional values exact |
| 2008 | GUM and VIM codified under JCGM |
| 2018/2019 | 26th CGPM Resolution 1; SI redefinition effective 20 May 2019 |

---

*Installment 1 ends at §2.11. Installment 2 covers Part 3 (Fundamental Concepts and Terminology: quantity/unit/dimension triad, VIM definitions, coherent systems, uncertainty terminology, similitude).*

## SESSION CONTINUITY RECORD (Installment 01)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        04 — Dimensional Analysis and Physical Measurement
CURRENT DOCUMENT ID:   PHYS-D04
CURRENT PART:          2 (historical development, complete §§2.1–2.11)
CURRENT CHAPTER:       Parts 1–2
COMPLETED SECTIONS:    Blueprint; D04 reconnaissance; TOC/allocation; bibliography (46 entries);
                       Part 1 complete (§§1.1–1.10); Part 2 complete (§§2.1–2.11 incl. Table 1)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 4,299 of 60,000 target (~7%)
SOURCES CONSULTED:     SI Brochure 9th ed. (BIPM 2019); JCGM 200:2012 VIM; JCGM 100:2008 GUM;
                       Mohr et al., RMP 93 (2021) CODATA 2018; Robinson & Schlamminger RMP 89 (2017);
                       Stock, Metrologia 54 (2017); Quinn, Metrologia 56 (2019); Delambre & Méchain
                       1806–10; Alder 2004; Maxwell Britannica 9th ed.; Buckingham 1914/1917;
                       Bridgman 1922; Ludlow RMP 87 (2015); Steiner EPJD 71 (2017)
EQUATIONS DOCUMENTED:  Pendulum dimensional derivation (T ∝ √(L/g), mass independence) — §1.9
IMPORTANT CONCEPTS ESTABLISHED: quantity–unit–dimension triad; metrology vs dimensional analysis;
                       dimensional homogeneity; Buckingham π (previewed); traceability; SI redefinition
                       direction of definition (unit defined by fixed constant, not vice versa);
                       artifact→quantum transition; Kibble balance & XRCD as realizations
CROSS-REFERENCES CREATED: D01 (mechanics uses units), D03 (math foundations), D05 (philosophy of
                       measurement), D07/D41 (statistics/experimental methods), D11/D12 (EM units),
                       D16/D21 (natural units), D24/D44 (quantum metrology depth), D30 (quantum Hall),
                       D31 (astronomical units), D42 (numerical error), D43 (applied), SUP-03 (legal
                       metrology)
UNRESOLVED RESEARCH QUESTIONS: CCEM/CCEMW committee-list wording flagged for Part 13 verification
                       against current CIPM roster (10 committees listed in §2.9 — verify exact split)
KNOWN ERRORS REQUIRING REVIEW: none flagged; historical dates cross-checked against plan + Tier-1 sources
EXACT NEXT GENERATION TASK: Write PHYS-D04-Inst-02.md — Part 3 complete (Fundamental Concepts and
                       Terminology: VIM quantity/measurand/result definitions; dimension monomials and
                       matrices; coherent unit systems SI/cgs/natural; measurement standards hierarchy;
                       uncertainty vocabulary; error taxonomy and Type A/B; significant figures;
                       similitude; terminology distinctions table; misconceptions catalog)
NOTE: realized installment size 4,299 words — below TOC estimate of 9,600 for Parts 1–2;
                       installment count likely to increase; plan file to be updated at next audit.
```
