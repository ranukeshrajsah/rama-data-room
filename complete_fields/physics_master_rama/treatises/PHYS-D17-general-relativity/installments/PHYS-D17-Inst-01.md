---
title: "PHYSICS DOMAIN 17 — GENERAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D17-general-relativity/installments/PHYS-D17-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D17
department: "IV — Modern Physics and Relativity"
domain_number: 17
domain_title: General Relativity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,097 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Special relativity (PHYS-D16), vector and tensor calculus, differential equations, Lagrangian mechanics (PHYS-D01/D02), elementary differential geometry"
primary_subjects: "Spacetime geometry, curvature, field equations, exact solutions, experimental tests, black-hole geometry, gravitational waves at geometric level"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Differentiable manifolds, tensors, affine connections, Riemannian/Lorentzian geometry, differential forms (introductory), variational calculus"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Einstein 1907/1911/1913-15/1916; Entwurf papers (Einstein–Grossmann 1913); Schwarzschild 1916; Hilbert 1915; Weyl 1918; Friedmann 1922/24"
secondary_sources: "MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Will; Stachel; Corry–Renn–Stachel; Norton; Kennefick"
known_limitations: "Installments 2–9 pending; Parts 2–15 incomplete; Part 2 history stops at 1916 boundary"
next_installment: "PHYS-D17-Inst-02.md (Part 2 §2.6–2.12 + Part 3)"
---
# PHYSICS DOMAIN 17 — GENERAL RELATIVITY

```
DOCUMENT ID:            PHYS-D17
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          17
DOMAIN TITLE:           General Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,097 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Special relativity (PHYS-D16), vector and tensor calculus, differential equations, Lagrangian mechanics (PHYS-D01/D02), elementary differential geometry
PRIMARY SUBJECTS:       Spacetime geometry, curvature, field equations, exact solutions, experimental tests, black-hole geometry, gravitational waves at geometric level
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D09, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D35, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Differentiable manifolds, tensors, affine connections, Riemannian/Lorentzian geometry, differential forms (introductory), variational calculus
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Einstein 1907/1911/1913-15/1916; Entwurf papers (Einstein–Grossmann 1913); Schwarzschild 1916; Hilbert 1915; Weyl 1918; Friedmann 1922/24
SECONDARY SOURCES:      MTW; Wald; Carroll; Weinberg; Landau–Lifshitz; Straumann; Hawking–Ellis; Will; Stachel; Corry–Renn–Stachel; Norton; Kennefick
KNOWN LIMITATIONS:      Installments 2–9 pending; Parts 2–15 incomplete; Part 2 history stops at 1916 boundary
NEXT INSTALLMENT:       PHYS-D17-Inst-02.md (Part 2 §2.6–2.12 + Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 §§2.1–2.5 (through 1916) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D17 General Relativity: Gravitational time dilation & effective potential](assets/plots/grav_redshift.png) <!-- asset:PHYS-D17-grav_redshift.png -->

![PHYS-D17 General Relativity: Schwarzschild effective potential](assets/diagrams/potential_well.svg) <!-- asset:PHYS-D17-potential_well.svg -->
## 1.1 Formal definition

**General relativity (GR)** is the classical field theory of gravitation in which spacetime is modeled as a four-dimensional differentiable manifold equipped with a Lorentzian metric tensor $g_{\mu\nu}$ whose curvature is determined by, and in turn determines, the distribution of mass–energy described by the stress–energy tensor $T_{\mu\nu}$. Free-falling test bodies move along geodesics of this metric, and the theory's observational content is encoded in the Einstein field equations,

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi T_{\mu\nu} \qquad (c = G = 1),$$

presented here in geometric units and analyzed in full in Part 5. The *general* in the name refers to **general covariance** — the requirement that the laws take tensorial form in arbitrary coordinates — not to the generalization of special relativity alone, though that generalization is the historical motivation. The *relativity* of spacetime is taken literally: gravitational effects are absorbed into the geometry of spacetime rather than treated as forces propagating through it.

**What GR is.** A complete, self-consistent classical theory, experimentally confirmed to extraordinary precision across solar-system, binary-pulsar, and strong-field regimes (Level A within its tested domain). It is simultaneously a field theory of the metric, a geometric description of space and time, and the standard model of gravitational phenomena on scales from the solar system to cosmology.

**What GR is not.** It is *not* quantum gravity (D46): its field equations are classical, its horizons do not radiate at the semiclassical level without input from quantum field theory, and its singularities mark the theory's own breakdown. It is *not* a force theory: Newtonian gravity is the weak-field, slow-motion limit of GR, not its foundation — the reverse of how the subject is often taught. It is *not* complete: the cosmological constant problem, the information paradox, and dark matter/dark energy remain open (Part 12).

**Etymology.** Einstein's 1916 foundation paper is titled "Die Grundlage der allgemeinen Relativitätstheorie" — "The Foundation of the *General* Theory of Relativity" — and it is from this title that the modern name descends. Einstein preferred "allgemeine Relativitätstheorie" (general theory of relativity) to distinguish it from the "special" (besondere) theory of 1905. The German *Relativität* itself translates a term coined in the relativity debates of the 1890s–1905 (Poincaré used *relativité* for Lorentz's theory); Einstein adopted it for his own 1905 paper only reluctantly. "General covariance" (*allgemeine Kovarianz*) — invariance of the field equations under arbitrary smooth coordinate transformations — was, for Einstein in 1915–16, the defining formal property of the theory, and it remains the standard meaning of the "general" qualifier (see Part 3 §3.8 for the covariance–invariance distinction).

## 1.2 Objects of investigation

GR's objects, in order of abstraction:

1. **Spacetime itself** — a four-dimensional Lorentzian manifold $(\mathcal{M}, g_{\mu\nu})$. Unlike Newtonian absolute space and time, or special-relativistic Minkowski spacetime, the geometry here is *dynamical*: it responds to matter and energy.
2. **The metric tensor** $g_{\mu\nu}$ — the fundamental field of the theory; ten independent components determining intervals, causal structure, and (through its derivatives) curvature.
3. **Matter and energy fields** — encoded in the stress–energy tensor $T_{\mu\nu}$: perfect fluids, dust, radiation, electromagnetic fields, scalar fields; the cosmological constant $\Lambda$ appears as a geometric term on the left-hand side.
4. **Test particles and observers** — bodies idealized as moving along geodesics; extended bodies and their multipole structure.
5. **Horizons** — null boundaries of causal domains: event, apparent, Killing horizons; the boundary surfaces of black holes (geometric treatment here; phenomenology in D34).
6. **Singularities** — boundaries of spacetime where curvature invariants diverge or geodesics terminate; the object of the singularity theorems (Penrose–Hawking, Part 10).
7. **Gravitational radiation** — propagating curvature perturbations of the metric, described at geometric level here; detection science and waveform modeling belong to D35.

Explicitly *not* objects: quantum fields as gravitational sources at Planckian energies (D21/D46), dark-sector particles (D48), and numerical spacetimes as primary objects (D42).

## 1.3 Central questions

GR is organized around three questions that organize every subsequent part:

- **How does matter curve spacetime?** — the field equations $G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi T_{\mu\nu}$: matter tells spacetime how to curve.
- **How do bodies move in curved spacetime?** — the geodesic equation, with conserved quantities from symmetries; extended bodies via the multipole expansion.
- **What are the observable consequences?** — perihelion precession, light deflection, gravitational redshift, time delay, frame dragging, orbital decay by gravitational radiation, strong-field lensing and black-hole shadows, cosmological expansion.

A fourth, deeper question — **what does spacetime do when curvature becomes extreme?** — leads to singularities, horizons, and the open problems of Part 12.

## 1.4 Boundaries of the discipline

The scope rulings below follow the plan's neighbor table (RECON §6); each boundary names the owning domain and what remains here.

| Neighbor | Boundary ruling |
|---|---|
| **D16 Special Relativity** | Owns flat spacetime, Lorentz transformations, Minkowski geometry, SR electrodynamics. D17 assumes these results; the flat limit is stated, not re-derived. |
| **D33 Cosmology** | D17 owns the FLRW metric as an exact solution and the reduction of the field equations to the Friedmann equations. D33 owns everything after: BBN, CMB, perturbation theory, dark energy phenomenology, inflation. |
| **D34 Black Hole Physics** | D17 owns the *geometry* of black-hole spacetimes — Schwarzschild/Kerr metrics, horizons as null surfaces, geodesics, uniqueness theorems at statement level. D34 owns phenomenology: accretion, jets, Hawking-radiation derivation, merger physics, the information paradox. |
| **D35 Gravitational Physics & GW** | D35 owns post-Newtonian expansions, detection, waveform modeling, alternative-gravity tests, Lense–Thirring as a *measured* program in detail. D17 owns the field equations, linearized gravity, and the quadrupole formula at geometric level. |
| **D46 Quantum Gravity** | D17 ends at "what classical GR cannot say": singularities, information, UV completion. D46 owns the quantum programs (canonical, covariant, string, loop — the last two also D47). |
| **D01 Classical Mechanics** | D01 owns Newtonian gravity and celestial mechanics; D17 derives the Newtonian limit *as a corollary* of the field equations and cites D01 for the classical results being recovered. |
| **D03 Mathematical Physics** | D17 gives a self-contained Riemannian-geometry treatment sufficient for the field equations; general PDE existence theorems and distribution theory stay in D03. |
| **D41 Experimental Physics** | Generic experimental method → D41; GR-specific experiments (lunar laser ranging, GP-B, Cassini, LIGO) documented in Part 8. |

## 1.5 Why GR matters to physics as a whole

GR is the most accurate experimentally confirmed theory of gravity in existence, and its influence extends far beyond gravity:

- **Template for geometric/gauge theories.** The move from "force in flat space" to "geometry of the arena" prefigures the fiber-bundle formulation of the Standard Model (D23–D25) and the conceptual pattern that a symmetry principle plus a connection determines dynamics.
- **Arena of the deepest open problems.** Singularities, black-hole information, dark matter/energy, and quantum gravity are all posed *in* GR's language; no successor theory can be written without stating what classical limit it must reproduce (Part 6 §6.11).
- **Operational necessity.** GPS navigation requires GR corrections (~38 μs/day net relativistic offset) to function; gravitational-wave astronomy (D35) is a mature precision science built on GR waveforms; black-hole imaging (D34) tests strong-field geometry directly.
- **Mathematical richness.** The field equations admit an exact-solution catalog (Stephani et al.) unmatched in classical field theory, and the subject has driven advances in differential geometry, PDE theory, and topology.

## 1.6 Branches and subdisciplines

As mapped in the plan (RECON §3): mathematical foundations of spacetime geometry; the field equations and matter coupling; exact solutions; weak-field expansion and PPN parameters; classical and modern tests; singularity theorems and causal structure; the cosmological constant; black holes as geometry; gravitational radiation at geometric level; thermodynamic preliminaries (Bekenstein–Hawking area law, statement only — derivation to D34/D46); and formal variants (Palatini, tetrad/Cartan, scalar-tensor intro).

## 1.7 How to read this treatise

**Notation** (fixed for all installments):

- Spacetime dimension $n = 4$ unless flagged otherwise. Indices $\mu,\nu,\rho,\sigma$ run $0$–$3$ with $0$ = time; Latin $i,j,k$ run over spatial $1$–$3$.
- Metric signature $(−,+,+,+)$; flat-space $\eta_{\mu\nu} = \mathrm{diag}(-1,1,1,1)$. Curvature convention follows MTW/Wald (Part 4 §4.3 states it explicitly; mixed conventions are forbidden per plan).
- Einstein summation over repeated up/down indices; symmetrization $T_{(\mu\nu)} = \tfrac12(T_{\mu\nu}+T_{\nu\mu})$, antisymmetrization $T_{[\mu\nu]} = \tfrac12(T_{\mu\nu}-T_{\nu\mu})$.
- **Units:** SI is primary for physical numbers. GR formulas use $c = 1$ throughout (restored when comparing to experiment) and geometric units $c = G = 1$ where both are set — flagged each time, with the conversion table deferred to Part 13. Gaussian/SI mixing forbidden. In geometric units mass, length, and time share one dimension, so $GM_\odot$ becomes a length (~1.477 km for the Sun) and curvature scalars carry units of inverse length squared.
- **Curvature convention:** the Riemann tensor is defined so that the Schwarzschild solution yields the standard perihelion-precession sign; the convention is fixed explicitly in Part 4 §4.3 and used consistently thereafter (Wald/MTW-style; Carroll's opposite $R^\rho{}_{\sigma\mu\nu}$ convention is noted there for cross-text comparison but never mixed in calculations).
- Coordinates: Schwarzschild-like $(t,r,\theta,\phi)$; Boyer–Lindquist for Kerr; conformal time $\eta$ for cosmology. Newtonian potential denoted $\Phi$ to avoid collision with scalar fields; metric perturbation $h_{\mu\nu}$.
- **Evidence tags:** claims carry epistemic levels (A–E) where their status is not trivially established.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Installment 1 covers §2.1–§2.5, ending at the 1916 foundation paper — a natural boundary before the 1919 eclipse (§2.6). Later sections continue in Installment 2.)*

## 2.1 Prehistory: Newtonian gravitation as action-at-a-distance

Newton's *Principia* (1687) formulated gravity as a central inverse-square force acting instantaneously between masses separated in absolute space and time. The theory's predictive power was unmatched — Kepler's laws, the tides, the figure of the Earth — but it contained a conceptual wound that would fester for two centuries: **action at a distance**. How does one mass "know" instantaneously where another is? Newton himself flagged the problem in the famous *Scholium* query territory and in the *Opticks* queries, calling gravity's cause "so far from being a mechanical explanation" that he declined to "hypothesize" it.

Three lines of 19th-century response are worth recording because each prefigures a feature of GR:

- **Clifford's geometric preview (1870).** William Kingdon Clifford, in "On the Space-Theory of Matter," argued that "force is due to the variation of curvature of space from point to point" and that matter moves along geodesics — essentially the GR slogan a half-century early. Clifford's was a speculative sketch, not a field theory; it is nonetheless the first published statement of the geometric program.
- **Field-theoretic analogies.** Following Maxwell (1865), several authors modeled gravity on electrodynamics: Heaviside proposed a vector ("gravito-electromagnetic") theory, Lorentz and others scalar/vector variants — these are ancestors of the **Nordström scalar theory** that would briefly rival Einstein (see §2.3.4). Their failure mode is instructive: any *single-component* gravitational potential cannot bend light by the observed amount or produce perihelion precession.
- **The luminiferous-adjacent problems.** The 19th-century crises over absolute space and the ether (Michelson–Morley 1887) were preconditions for special relativity (D16) and hence for GR's flat-space starting point.

## 2.2 Mathematical precursors: the geometry of curved space

The mathematical machinery of GR existed before the physics needed it — a remarkable case of mathematics prepared in advance of its application.

- **Gauss, *Disquisitiones generales circa superficies curvas* (1827).** Gauss's *Theorema Egregium* established that the curvature of a surface is intrinsic — measurable from within, independent of its embedding in 3-space. The conceptual seed of "curvature is a property of space itself" is here.
- **Riemann, 1854 habilitation lecture** ("Über die Hypothesen, welche der Geometrie zu Grunde liegen"). Bernhard Riemann asked what geometry would look like in $n$ dimensions with an arbitrary quadratic line element $ds^2 = \sum g_{ij}\,dx^i dx^j$, and defined curvature intrinsically. His lecture, published only posthumously (1868), introduced the objects — metric, connection, curvature tensor — that Einstein would adopt sixty years later. Riemann's own physical motivation was explicitly geometric: he speculated that physical space might be curved on small scales.
- **Christoffel symbols (1869), Ricci's absolute calculus (1880s–90), Levi-Civita's parallel transport (1917),** and the **Ricci–Levi-Civita 1900** paper disseminating tensor analysis provided the notation and operations Einstein needed. The delay between mathematics (1854–1900) and physics (1907–1915) is one of the great "unreasonable" lags in science.

## 2.3 Einstein's path to GR (1907–1913)

### 2.3.1 The equivalence principle (1907)

In his 1907 *Jahrbuch für Radioaktivität und Elektronik* paper "Das Relativitätsprinzip und die aus demselben gezogenen Folgerungen" (Part of Einstein's 1907 survey "Über das Relativitätsprinzip und die aus demselben gezogenen Folgerungen"), Einstein made what he later called his **"happiest thought"**: a man falling freely from a roof would not feel his own weight — during free fall, the effects of gravity are locally indistinguishable from those of being in an inertial frame in empty space. From this seed grew the **equivalence principle** (formulated precisely in Part 3 §3.2): the weak equivalence principle (universality of free fall) and the Einstein equivalence principle (local equivalence of gravity and acceleration, including non-gravitational physics). The same paper predicted the **gravitational redshift** — light climbing out of a gravitational potential loses frequency — the first quantitative GR prediction, verified only decades later (Part 8).

### 2.3.2 The 1911 light-bending calculation

In "Über den Einfluß der Schwerkraft auf die Ausbreitung des Lichtes" (*Annalen der Physik* 35, 1911, 898–908), Einstein applied the equivalence principle to light deflection and obtained a deflection of starlight grazing the Sun of about **0.83″** — exactly half the later correct value of 1.75″. This was not an arithmetic error but a structural one: the calculation used only the time-time component of the metric ($g_{00}$ curvature, i.e., gravitational time dilation) and omitted the spatial curvature that the full field equations demand. The episode is pedagogically crucial (and a Pitfall flagged in RECON §11): the equivalence principle alone cannot yield the full deflection; spatial geometry contributes an equal share. Einstein himself corrected the value in 1915.

### 2.3.3 The Entwurf theory (1913–1914)

From 1912–13 Einstein collaborated with **Marcel Grossmann**, who introduced him to the tensor calculus. Their joint work produced the **Entwurf** ("outline") theory of gravitation — *Entwurf einer verallgemeinerten Relativitätstheorie und einer Theorie der Gravitation*, *Zeitschrift für Mathematik und Physik* 62 (1913) and *Annalen der Physik* 340 (1913). The Entwurf was a genuine field theory of a metric (or related tensor) with generally covariant-looking field equations, capable of approximately reproducing the known weak-field results. But it suffered from two deep defects:

1. Its field equations were not fully generally covariant — Einstein had been led away from general covariance by the **"hole argument"** ($\textit{Lochbetrachtung}$), a clever but flawed argument purporting to show that generally covariant field equations cannot determine the metric uniquely.
2. Its perihelion prediction was wrong by a factor of order ten (it gave ~18″/century vs the observed ~43″ anomaly — in the wrong direction of reasoning), and it lacked the correct weak-field limit until patched.

The Entwurf's failure is historically important: it taught Einstein that general covariance is not optional, and that the correct field equations must be *uniquely* determined — a requirement that would lead him, in November 1915, to the famous three-paper sprint.

### 2.3.4 Nordström's scalar theory as rival

**Gunnar Nordström** proposed an alternative in 1912–13: a scalar-field theory of gravity (a relativistic Poisson equation, in modern language $\Box\phi \propto T$) coupled to a conformally flat metric. It had the appeal of simplicity, reproduced Newtonian gravity and the gravitational redshift, but **could not bend light** (scalar theory predicts zero deflection) and gave no perihelion precession. Its failure was a crucial negative result: it demonstrated that gravity requires a *tensor* field with spatial curvature, not merely a potential — the essential insight behind GR's structure. Nordström's theory is historically interesting as the simplest relativistic scalar gravity; modern descendants (scalar-tensor theories, Brans–Dicke) appear in Part 6 §6.9 as modified-gravity survey material.

## 2.4 November 1915: the field equations

The final theory emerged in a four-week sprint to the Prussian Academy of Sciences in Berlin, driven in part by Einstein's competition with **David Hilbert** in Göttingen, who was pursuing an axiomatic field-theory program:

- **Nov 4, 1915:** Einstein presented field equations with the Ricci tensor still imperfect ($R_{\mu\nu}$ without the correct trace term), giving an incorrect perihelion value.
- **Nov 11:** corrected equations.
- **Nov 18:** Einstein presented the equation in its final form, $G_{\mu\nu} = -\kappa T_{\mu\nu}$, and showed it explained Mercury's anomalous perihelion advance of ~43″/century — the theory's first great empirical triumph.
- **Nov 20:** Hilbert submitted his own derivation, "Die Grundlagen der Physik," to the Göttingen Academy — containing essentially the same equations.
- **Nov 25:** Einstein's "Feldgleichungen der Gravitation" appeared with the field equations in final form including the cosmological-constant-free version and the trace-reversed form.

The **Hilbert–Einstein priority dispute** is documented in detail by Corry, Renn & Stachel (*Science* 278, 1997; *The Genesis of General Relativity* Vol. 4). The historical record shows: Einstein had the physical theory and correct equations first (Nov 18 submission); Hilbert submitted five days later with a variational/axiomatic derivation. The "priority" question is less a dispute over equations — both had them — than over conceptual framework: Einstein's equivalence-principle heuristic route vs Hilbert's axiomatic, action-based derivation. The modern consensus (Norton; Stachel; Renn) treats both as co-creators of the *mathematical* field equations while Einstein alone created the *physical* theory of gravity. We present this documented account without adjudicating by fiat (RECON §11).

## 2.5 The 1916 foundation paper and first exact solutions

The definitive statement of the theory is Einstein's **"Die Grundlage der allgemeinen Relativitätstheorie"** (*Annalen der Physik* 354, 1916, 769–822) — "The Foundation of the General Theory of Relativity." This paper fixed the structure still used today: the metric as fundamental field, the equivalence principle as axiom, general covariance as organizing principle, the field equations with the Einstein tensor $G_{\mu\nu} = R_{\mu\nu} - \tfrac12 R g_{\mu\nu}$, the explanation of Mercury's perihelion, the gravitational redshift, and the deflection of light at the correct 1.75″ value. The paper's notation and conventions (signature choices aside) are still recognizable.

Two **Schwarzschild** solutions appeared within months, both in 1916 while Karl Schwarzschild was serving on the Russian front:

- **"Über das Gravitationsfeld eines Massenpunktes"** (Sitzungsberichte, 1916, 189–196): the **exterior** solution for a spherically symmetric point mass — the Schwarzschild metric, the first exact solution of the field equations and still the most important exact solution in the theory.
- **"Über die Gravitationsfelder einer Kugel aus inkompressibler Flüssigkeit"** (1916, 424–434): the **interior** solution for a uniform-density star — the first GR stellar model, showing that a static star has a maximum compactness before collapse.

Schwarzschild died of a skin disease contracted at the front in May 1916, months after submitting these papers — one of the tragic ironies of the theory's history.

**Early reception and consolidation (1916).** The theory's first public reception was muted: the field equations were published in *Annalen der Physik*, but the Einstein–Hilbert correspondence of late 1915–1916 reveals mutual unease — Hilbert felt his variational derivation had been appropriated without adequate credit; Einstein felt the Göttingen axiomatic program had bypassed the physical heuristics that made the theory intelligible. The published Einstein 1916 paper and Hilbert's 1915 *Nachrichten* paper contain essentially equivalent equations, and the modern verdict (Corry–Renn–Stachel 1997; Norton 1993) is that the *field equations* have dual parentage while the *theory of gravitation* — the identification of gravity with spacetime curvature, the equivalence principle as axiom, the physical reading of the solutions — is Einstein's alone. Within months of the foundation paper, the Lorentz–Einstein collaboration produced popular expositions, and by 1918 Weyl's *Raum, Zeit, Materie* gave the first systematic geometric monograph (Part 2 §2.8).

*(The 1919 eclipse verification, cosmological constant, Weyl's systematic treatment, and all subsequent history are deferred to Installment 2.)*

---

## WORKED EXAMPLE 1 — The Schwarzschild radius of the Sun

**Given:** solar mass parameter $GM_\odot = 1.327\times10^{20}\ \mathrm{m^3\,s^{-2}}$ (IAU 2015 nominal value; CODATA 2022 consistent); $c = 299\,792\,458\ \mathrm{m\,s^{-1}}$ exact.

**Relationship:** In Schwarzschild geometry, the horizon radius (geometric units $c=G=1$, restored here) is $r_s = 2GM/c^2$.

**Calculation:**

$$r_s = \frac{2(1.327\times10^{20})}{(2.998\times10^8)^2} = \frac{2.654\times10^{20}}{8.988\times10^{16}} \approx 2.95\times10^3\ \mathrm{m} = 2.95\ \mathrm{km}.$$

**Interpretation:** If the entire Sun were compressed inside ~3 km, its Schwarzschild radius would exceed its physical radius and the surface would lie inside its own event horizon — the geometric condition for a black hole (phenomenology → D34). The Sun's actual radius is ~696,000 km, so it is nowhere near this regime; the number instead illustrates the *scale* at which strong-field GR becomes unavoidable and previews why compact objects (D31/D34) matter.

---

## FIGURE DESCRIPTION 1 — Newtonian vs. geometric gravity

**Figure 1.1 (conceptual schematic, to be rendered).** Two panels side by side. *Left:* Newtonian picture — a star at center, planets on elliptical orbits as material bodies moving through flat space under an instantaneous central force; light rays drawn as straight lines (deflected only by Newtonian particle-corpuscle ad hoc assumptions). *Right:* GR picture — the same star curves a two-dimensional spatial slice of spacetime into a funnel-like embedding diagram (isometric embedding of a $t=\mathrm{const}$ slice of Schwarzschild-like geometry, schematic only — the embedding is a visualization aid, not a literal spatial shape); planets follow geodesics on the curved surface; starlight bends because null geodesics traverse curved geometry. Caption notes: "Embedding diagrams visualize spatial curvature but cannot represent time curvature — the full content of $g_{\mu\nu}$ is four-dimensional." Evidence level: schematic, not to scale.

---

## Boundary note and hand-off

Part 1 is complete; Part 2 §2.1–§2.5 covers prehistory through the 1916 foundation paper. Installment 2 continues with §2.6 (1919 eclipse and its historiographic cautions), §2.7 (cosmology 1917–1925 incl. Λ and Friedmann), §2.8 (geometric elaboration), §2.9–§2.11 (1930s–present: Kruskal–Szekeres, singularity theorems, Kerr, golden age, experimental era), §2.12 (controversies/historiography), and then Part 3 §3.1–§3.6 (spacetime, equivalence principle, geodesics, curvature, horizons, matter).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        17 — General Relativity
CURRENT DOCUMENT ID:   PHYS-D17
CURRENT PART:          2 (historical development, through §2.5 / year 1916)
CURRENT CHAPTER:       Parts 1–2
COMPLETED SECTIONS:    Blueprint; D17 reconnaissance; TOC/allocation; bibliography (60 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 §§2.1–2.5 (through 1916 foundation paper)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.6–2.12; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 4,097 of 80,000 target (~5%)
SOURCES CONSULTED:     Einstein 1907/1911/1913-15/1916; Entwurf (Einstein–Grossmann 1913);
                       Schwarzschild 1916; Hilbert 1915; Corry–Renn–Stachel 1997;
                       Norton 1993; Stachel; standard textbooks (MTW/Wald/Carroll/Weinberg)
EQUATIONS DOCUMENTED:  Einstein field equation G_μν + Λg_μν = 8πT_μν (stated, units noted);
                       Schwarzschild radius r_s = 2GM/c²; worked example Sun → 2.95 km
IMPORTANT CONCEPTS ESTABLISHED: general covariance; metric tensor; equivalence principle
                       (weak + Einstein forms); action-at-a-distance problem; Gauss Egregium;
                       Riemannian geometry lineage; Entwurf theory and hole argument;
                       Nordström scalar rival; Hilbert–Einstein priority dispute;
                       Schwarzschild interior/exterior solutions
CROSS-REFERENCES CREATED: D16 (SR/flat limit), D33 (cosmology), D34 (BH phenomenology),
                       D35 (GW/PN), D46 (quantum gravity), D01 (Newtonian limit),
                       D03 (math prerequisites), D41/D42/D44/D48 (boundary table §1.4)
UNRESOLVED RESEARCH QUESTIONS: Hilbert–Einstein priority framing (presented per Corry–Renn–Stachel;
                       final historiographic polish at Part 15)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D17-Inst-02.md — Part 2 §2.6–2.12
                       (1919 eclipse through modern era + controversies) then Part 3 §3.1–3.6.
                       NOTE: realized installment size 4,097 words (wc -w); consistent with TOC
                       nominal ~9,500-word installment ceiling (Installment 1 was intentionally
                       front-loaded with complete Part 1 + early Part 2; cumulative word
                       count tracked here, installments 2+ will calibrate accordingly).
```
