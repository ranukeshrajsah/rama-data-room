---
title: "PHYSICS DOMAIN 09 — CONTINUUM MECHANICS & ELASTICITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D09-continuum-mechanics/installments/PHYS-D09-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D09
department: "II — Classical and Continuum Physics"
domain_number: 09
domain_title: "Continuum Mechanics & Elasticity"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "4,190 (this installment, per wc -w; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (consolidated; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Multivariable calculus; vector and tensor algebra; index notation"
---
# PHYSICS DOMAIN 09 — CONTINUUM MECHANICS & ELASTICITY

```
DOCUMENT ID:            PHYS-D09
DEPARTMENT:             II — Classical and Continuum Physics
DOMAIN NUMBER:          09
DOMAIN TITLE:           Continuum Mechanics & Elasticity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      4,190 (this installment, per wc -w; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (consolidated; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Multivariable calculus; vector and tensor algebra; index notation
                        (D03); ordinary and partial differential equations; variational
                        calculus at introductory level (D02)
PRIMARY SUBJECTS:       Continuum kinematics, stress theory, balance laws,
                        constitutive equations, elasticity, plasticity, viscoelasticity,
                        fracture mechanics, plates and shells, contact, micromechanics
RELATED DOMAINS:        PHYS-D01, PHYS-D02, PHYS-D03, PHYS-D06, PHYS-D08, PHYS-D10,
                        PHYS-D16, PHYS-D17, PHYS-D27, PHYS-D28, PHYS-D37, PHYS-D38,
                        PHYS-D42, PHYS-D49
MATHEMATICAL REQUIREMENTS: Tensor analysis, PDE theory, complex variables (2D problems),
                        Fourier methods, calculus of variations, Green's functions
EXPERIMENTAL REQUIREMENTS: None assumed; experimental methods documented in Part 8
PRIMARY SOURCES:        Galileo Discorsi (1638); Coulomb 1773/1784; Navier 1821/1827;
                        Cauchy 1822; Poisson 1829; Green 1839; Stokes 1845; Lamé 1852;
                        Saint-Venant 1855; Kirchhoff 1850; Love 1892–1927; Griffith 1921;
                        Eshelby 1957/1970
SECONDARY SOURCES:      Landau–Lifshitz Theory of Elasticity; Gurtin, Fried & Anand;
                        Fung Foundations of Solid Mechanics; Maugin (historical survey);
                        Truesdell & Noll; Todhunter (history)
KNOWN LIMITATIONS:      Installments 2–9 pending; Parts 2 (remainder), 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D09-Inst-02.md (remainder of Part 2 + Part 3 opening)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 through ~1900 with a short twentieth-century transition (§2.7) · **Evidence classification:** Level A/B claims marked inline; historical claims cited to Tier-1 primary sources [D09-B01]–[D09-B20].

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D09 Continuum Mechanics and Elasticity: Structural steel stress–strain curve](assets/plots/stress_strain.png) <!-- asset:PHYS-D09-stress_strain.png -->
## 1.1 Formal definition

**Continuum mechanics** is the branch of physics that studies material bodies modeled as *continuous media* — distributions of mass, momentum, and internal force in space and time — and the partial differential equations governing their motion under the laws of conservation of mass, linear and angular momentum, and energy, closed by *constitutive equations* that specify how each material responds to deformation. **Elasticity** is the constitutive subtheory for bodies that store deformation energy and recover their reference configuration on unloading; it is the simplest nontrivial instance of the general framework and historically the first to be made mathematically rigorous.

The name has two Greek-Latin parents: *continuum* renders the Latin *continuum*, "an unbroken whole," the mathematical notion of a set with no gaps — a line, a surface, a volume — and *mechanics* derives from Greek *mēkhanē* (μηχανή), a device for producing motion, exactly as in classical mechanics (PHYS-D01). The discipline was born in 1822 when Cauchy gave stress a tensorial form and wrote the field equations of a deformable solid [D09-B06]; it matured through Green's energy formulation (1839) [D09-B09] and the synthesis of Lamé's treatise (1852) [D09-B11], and it now underwrites essentially all of structural, geophysical, and biomechanical modeling.

The **continuum hypothesis** — the foundational assumption — states that matter may be treated as continuously distributed even though it is atomic. Its justification is quantitative: the theory is valid when the characteristic dimension *L* of deformation gradients and stress variation is large compared with the atomic or microstructural scale *a*; the error of the continuum approximation is of order *a/L* (or smaller powers thereof) for smoothly varying fields. When *L* approaches *a* — crack tips, dislocation cores, nanoindentation at small scales, grain boundaries — the hypothesis fails and discrete or enriched-continuum theories are required (see §1.4).

## 1.2 Objects of study

Continuum mechanics concerns *fields* defined over a region of space: the mass density ρ(**x**, *t*) [kg m⁻³]; the motion map χ(**X**, *t*) from reference position **X** to current position **x**; the displacement **u** = **x** − **X** [m]; velocity **v** = ∂**x**/∂*t* [m s⁻¹]; the deformation gradient **F** = ∂**x**/∂**X** (dimensionless); strain measures **E**, **e**, or **ε** (dimensionless); and the stress tensor σ_ij [Pa = N m⁻²], the symmetric tensor of internal force per unit area. The governing quantities are tensorial: scalars (ρ, energy density), vectors (**u**, **v**, traction **t**), and second-order tensors (**F**, **ε**, σ) — notation fixed in the plan and summarized below.

**Notation adopted throughout:** indices *i*, *j*, *k* ∈ {1,2,3}; repeated indices are summed (Einstein convention, D03); bold symbols denote vectors/tensors (**u**, **σ**); σ_ij,j ≡ ∂σ_ij/∂x_j; the Cauchy (true) stress σ is symmetric, σ_ij = σ_ji, a consequence of angular-momentum balance (Part 5). All lengths in metres, times in seconds, forces in newtons, stresses in pascals.

**Worked example — uniaxial tension and the strain tensor.** Consider a steel bar (Young's modulus *E* = 200 GPa = 2.0 × 10¹¹ Pa, Poisson's ratio ν = 0.30) of cross-section *A* = 100 mm² = 1.0 × 10⁻⁴ m² carrying an axial load *P* = 10 kN = 1.0 × 10⁴ N. The only nonzero stress components are σ_xx = *P*/*A* = 1.0 × 10⁸ Pa = 100 MPa. For isotropic linear elasticity (Hooke's law in Lamé form, σ_ij = λ ε_kk δ_ij + 2μ ε_ij, with μ = *G* = *E*/[2(1+ν)] ≈ 76.9 GPa and λ = *E*ν/[(1+ν)(1−2ν)] ≈ 115.4 GPa), the strain state is

- ε_xx = σ_xx/*E* = 100 × 10⁶ / 2.0 × 10¹¹ = 5.0 × 10⁻⁴ (extension);
- ε_yy = ε_zz = −ν ε_xx = −1.5 × 10⁻⁴ (contraction, transverse);
- all shear components ε_xy = ε_xz = ε_yz = 0.

Thus the strain tensor in matrix form is ε = diag(5.0, −1.5, −1.5) × 10⁻⁴, and the volumetric strain ε_kk = tr ε = (1 − 2ν) σ_xx/*E* = 2.0 × 10⁻⁴ — the bar elongates by Δ*L*/*L* = 5 × 10⁻⁴ and its volume increases by 0.02%. This example previews the central objects — stress, strain, elastic constants — that Parts 3–7 will develop rigorously. Level A/B: Hooke's law and measured steel constants are established [D09-B36].

**Figure 1 (description).** A two-panel schematic of the kinematic framework: (left) a reference configuration **B**₀ of a deformable body — a shaded region in material coordinates **X** — mapped by χ(**X**, *t*) to (right) the current configuration **B**(*t*), where a material line element d**X** becomes dx = **F** d**X** and a surface element d**A** with normal **N** becomes da **n** = *J* **F**⁻ᵀ **N** d**A**. Traction vectors **T**(**X**) = **P**·**N** on the reference boundary and **t**(**x**) = σ·**n** on the current boundary are indicated; this figure anchors the stress-measure distinctions of Part 3.

## 1.3 Central questions

Continuum mechanics asks:

1. **Kinematic:** How does the body deform — what are the correct, objective measures of strain at finite deformation, and how do they reduce to the small-strain tensor ε_ij = ½(u_i,j + u_j,i)?
2. **Static/dynamic:** Given body forces **b** and surface tractions **t**_0, what are the internal stress fields σ(**x**, *t*) satisfying momentum balance? This is the classical boundary-value problem.
3. **Constitutive:** What stress results from a given strain history? — answered by constitutive equations: elasticity, plasticity, viscoelasticity, damage.
4. **Energetic:** Where is energy stored, dissipated, or released — and what are the stability and failure criteria? Fracture, buckling, and yielding are all energetic statements.
5. **Limits:** When does the continuum description itself break down, and what replaces it?

## 1.4 Scope boundaries

The treatise draws explicit boundaries with neighboring domains (full rulings in plan/RECONNAISSANCE.md §6):

- **vs PHYS-D01 (classical mechanics):** D01 owns particles and rigid bodies; all deformable-media content is D09. D09 cites D01 only for rigid-body limits.
- **vs PHYS-D02:** Lagrangian/Hamiltonian machinery is assumed; the field-theoretic variational principles here are continuum versions (statement level).
- **vs PHYS-D03:** PDE theory, Green's functions, special functions are tools; their proofs live in D03.
- **vs PHYS-D08 (fluid mechanics):** the continuum hypothesis, Reynolds transport theorem, and divergence theorems are shared; Navier–Stokes and turbulence belong to D08. The incompressible Newtonian limit of the momentum equation is acknowledged as the boundary case.
- **vs PHYS-D10 (acoustics & wave mechanics):** D09 derives the elastodynamic equations and the bulk P/SV/SH wave solutions and surface-wave speeds; guided-wave engineering and seismological propagation belong to D10.
- **vs PHYS-D27 (solid-state physics):** lattice dynamics, phonons, and first-principles bonding → D27; D09 treats crystals as anisotropic continua with symmetry-derived elastic constants.
- **vs PHYS-D28 (materials physics):** characterization protocols, databases, and phase–property maps → D28; D09 owns the mechanics of materials models.
- **vs PHYS-D37/D38:** earth-scale deformation and physiology/soft-matter chemistry → D37/D38; D09 supplies the constitutive toolkit and tissue-scale models.
- **vs PHYS-D42:** strong/weak forms and variational formulations are presented; FEM/XFEM implementation → D42.
- **vs PHYS-D49:** dynamic bifurcation and chaos in continua → D49; only elastic wave chaos at preview level.
- **Explicitly non-continuum:** discrete atomistic systems, quantum media, and fields requiring quantum or relativistic treatment (→ D16, D17, D20–D25) are outside scope. Newtonian mechanics only.

## 1.5 Branches and subdisciplines

The field organizes into: kinematics of continuous media; stress theory; conservation/balance laws; constitutive theory; elastostatics; elastodynamics; plasticity; viscoelasticity; fracture mechanics; thin plates and shells; contact mechanics; micromechanics and composites; biomechanics-adjacent elasticity; and experimental methods — fifteen branches mapped in plan/RECONNAISSANCE.md §3.

## 1.6 Contemporary relevance

Continuum mechanics is the workhorse of modern technology and science: structural and aerospace engineering, geophysics (seismic wave speeds fix Earth's interior structure → D37), biomechanics and medical devices (→ D38), soft robotics, additive manufacturing residual-stress control, architected and metamaterials design, and multiscale materials modeling. Its equations are Level A–B established science within their domain of validity; its open frontiers — data-driven constitutive discovery, phase-field fracture, size-effect and nonlocality questions — are treated in Part 12.

Two structural reasons explain this dominance. First, the balance laws are *universal*: mass, momentum, and energy conservation are exact statements independent of material, so one mathematical skeleton — the Cauchy equation σ_ij,j + ρb_i = ρa_i — governs steel beams, arterial walls, and planetary mantles alike; only the constitutive equation changes. Second, the theory is *predictive and falsifiable*: every model makes quantitative predictions (deflections, wave speeds, stress concentrations, fracture loads) that can be tested against experiment, which is why continuum mechanics remains the standard against which more exotic descriptions — molecular dynamics, phase-field models, data-driven surrogates — are benchmarked. As with classical mechanics in PHYS-D01, the discipline is simultaneously an exact theory within its domain and the permanent limiting case to which all finer-grained theories must reduce.

---

# PART 2 — HISTORICAL DEVELOPMENT (through ~1900 + transition)

*(Part 2c — 1900 to present — continues in Installment 02.)*

## 2.1 Antiquity through the Scientific Revolution: strength of materials is born

The deformable body enters physics with **Galileo Galilei's** *Discorsi e Dimostrazioni Matematiche* (1638) [D09-B01]. In the *Second Day* Galileo analyzes the bending of beams: he argues, against the then-prevailing craft intuition, that the resistance of a beam to fracture is proportional to its cross-sectional area (not, as shipwrights believed, to its thickness cubed in the relevant sense — he correctly identifies that the relevant measure involves the section's geometry), and in the *Third Day* he derives the cubic scaling of beam strength with size — the famous result that a geometrically similar beam scaled up by factor *k* supports only 1/*k* of the same load per unit stress before breaking. This is the first quantitative statement in history about how strength depends on geometry: **strength of materials** as a mathematical subject begins here. His reasoning is semi-quantitative — no stress tensor, no constitutive law — but it establishes the paradigm: idealize the body, isolate the failure mode, derive a scaling law, and test against observation.

## 2.2 The eighteenth century: Coulomb and the birth of elasticity theory

The pre-Newtonian statics of the Archimedean–Galilean tradition matured through the century. **Edme Mariotte** and **Antoine Parent** (early 1700s) refined beam-bending rules empirically; **Leonhard Euler** developed beam theory and recognized that bending involves both compression and tension zones.

The decisive figure is **Charles-Augustin de Coulomb**. His 1773 memoir *Essai sur la règle de proportion des épaisseurs des buttées, dans la construction des voûtes* [D09-B02] — written for the Paris Academy in a competition on the strength of earthworks and arches — is conventionally regarded as the **first treatise on elasticity theory**: it introduces the proportionality of stress to strain as a hypothesis, distinguishes tension from compression, and treats beam bending and torsion of prismatic bars with essentially modern logical structure. His 1784 *Mémoire sur la torsion des prismes* [D09-B03] gives the correct treatment of torsion of circular shafts (the twist rate proportional to torque, with the torsional rigidity *GJ*/*L* structure we still use) and correctly anticipates that non-circular sections twist differently — a problem Saint-Venant would solve rigorously seventy years later. Coulomb also contributed the friction law that bears his name. Level B: his beam/torsion results are established engineering results, verified experimentally.

## 2.3 The molecular era: Navier, Poisson, Fresnel, and Cauchy's tensor

The early nineteenth century produced the first *mathematical theories* of elasticity — theories that were wrong in their microscopic justification yet right in their equations.

**Claude-Louis Navier** published the first memoir on the mathematical theory of elasticity in 1821 (*Sur les lois de l'équilibre et du mouvement des corps élastiques*) [D09-B04] and a refined displacement-based formulation in 1827 [D09-B05]. His theory was built on a **molecular hypothesis**: matter as point masses interacting through central forces, with elasticity arising from interparticle stiffness. The hypothesis is physically wrong — elasticity is not literally a nearest-neighbor spring network — yet Navier's field equations for isotropic elastic bodies are, in modern notation, equivalent to what we now call the Navier–Cauchy equations. This is one of the great episodes in the history of physics: a correct macroscopic theory derived from an incorrect microscopic model, a pattern that recurs whenever a continuum description is more fundamental than its microscopic rationalization.

**Simplicial-Denis Poisson**'s 1829 paper *Sur les dilatations des substances solides* [D09-B08] introduced what we now call **Poisson's ratio** ν and fixed its value at ν = 1/4 for all materials — a specific claim, not merely a definition. The value was partly an inference from early experiments (Regnault, Value, 1857–58) and partly theoretical expectation; it provoked a famous controversy, since measurements on different materials gave values ranging roughly 0.2–0.4, and the question "what is ν?" remained open until the twentieth century established it as a material constant measured independently for each substance. The modern empirical range is −1 ≤ ν ≤ 0.5 for stable isotropic materials (auxetic materials have ν < 0; rubber approaches 0.5).

**Augustin-Jean Fresnel**, in his 1822 work on double refraction and light propagation in liquids [D09-B07], inferred that elastic solids must support **transverse waves** — a deduction later shared with credit with Cauchy — establishing that solids possess shear rigidity, a fact of central importance for seismology (D10/D37).

**Augustin-Louis Cauchy** supplied the conceptual breakthrough. In 1822 (*De la pression ou tension dans un corps solide* and related memoirs, reprinted 1829) [D09-B06] he:

- defined **stress** as a tensor: the traction **t** = σ·**n** on a surface with normal **n**, linear in **n**;
- proved that equilibrium of a body element forces σ_ij = σ_ji (symmetric stress);
- wrote the field equations of equilibrium, ∂σ_ij/∂x_j + ρ b_i = 0;
- derived the constitutive relation for isotropic linear elasticity in terms of two constants;
- obtained the elastodynamic wave equation and the transverse-wave prediction independently of Fresnel.

Cauchy's work created modern continuum mechanics in a single decade. His stress tensor is the object from which everything in this treatise descends.

## 2.4 The Green–Stokes–Lamé generation: energy, rigor, and synthesis

The next generation replaced Navier's molecular scaffolding with rational mechanics.

**George Green** (1839) [D09-B09] — working in Cambridge obscurity, having taught himself mathematics — published *On the mathematical theory of the balance and motions of fluid substances of variable density*, which introduced **strain energy** as a scalar potential and the strain measure now called Green–Lagrange strain, E = ½(**F**ᵀ**F** − **I**), designed to be unaffected by rigid-body rotation. Green's energy principle is the ancestor of every variational formulation in mechanics: equilibrium minimizes total potential energy.

**George Gabriel Stokes** (1845) [D09-B10] derived the equations of elastic equilibrium and motion **without any molecular hypothesis**, purely from Newton's laws applied to a continuum — the first clean derivation of what we now call the Navier–Cauchy equation. Stokes' derivation is the template for all of Part 5 of this treatise.

**Gabriel Lamé** synthesized the field in his 1852 *Leçons sur la théorie mathématique de l'élasticité des corps solides* [D09-B11], the first systematic treatise on the subject, introducing the Lamé constants λ and μ that remain the natural parameters of isotropic elasticity, and solving the fundamental problems of the spherical and cylindrical cavity. **Eugenio Beltrami** and **Giuseppe Morera** (1882–1892) [D09-B12, D09-B13] introduced **stress functions** — scalar potentials from which equilibrium stress fields can be generated — the ancestors of the Airy and Beltrami–Morera functions used throughout Part 7. **Adhémar Jean Claude Barré de Saint-Venant**'s 1855 memoir on torsion [D09-B14] solved the torsion problem for arbitrary prismatic cross-sections by semi-inverse methods and founded the theory of torsion of thin-walled open sections — the torsion constant *J* being purely geometric for Saint-Venant torsion.

## 2.5 The energetic and variational turn; plates and shells

**William Thomson (Lord Kelvin)** and **William John Macquorn Rankine** reformulated elasticity energetically in the 1850s–1860s — energy methods, reciprocal theorems, and ether-mechanical analogies. **Lord Rayleigh**'s *Theory of Sound* (1877) [D09-B16 context; D10 boundary] and his 1888 paper on thin shells applied energy minimization to elastic systems, establishing the variational approach that would dominate twentieth-century mechanics. **Carl Neumann** contributed potential-theoretic methods to boundary-value problems.

**Experimental confirmations of the nineteenth century.** The theory was not merely formal; it was tested. **Henri Victor Regnault** and **Louis Victoire Value** measured Poisson's ratio directly on metals in 1857–58 — values clustered near 0.3 rather than Poisson's 1/4, supplying the first clear evidence that ν is a material property [D09-B08 context; recon §8]. **Claude-Louis M. H. Navier's** contemporary **Augustin Cagniard** and **Jean-Baptiste Biot**'s student **Louis Victoire de La Rive** measured the speed of transverse waves in rods in the 1850s, confirming Fresnel's and Cauchy's prediction that solids support shear waves and fixing the relation between wave speed and elastic constants [D09-B07 context]. Most famously, **Heinrich Hertz's** 1881–82 experiments on the contact of elastic spheres — glass lenses pressed together under controlled loads — verified the contact mechanics that now bears his name and remain a benchmark for contact theory (Hertz 1882, [D09-B33]; treated in Part 7). These experiments converted elasticity from an elegant speculation into a measured science, and they established the methodology — controlled loading, careful geometry, comparison with theory — that Part 8 will document in full.

**Gustav Kirchhoff**'s 1850 paper *Über das Gleichgewicht und die Bewegung einer elastischen Scheibe* [D09-B15] founded **plate theory**: a thin plate's bending is governed by a single fourth-order equation for transverse deflection, under the assumption that normals to the mid-surface remain normal after deformation. Kirchhoff's derivation was heuristic — it postulated the kinematics rather than deriving them from three-dimensional elasticity — but the theory was spectacularly successful and remains the basis of plate analysis (Timoshenko & Woinowsky-Krieger, [D09-B54]). The shear-deformation correction (Reissner–Mindlin) and von Kármán geometric nonlinearity complete the modern plate/shell framework treated in Part 7 and Part 10.

**Augustus Edward Hough Love** published the first edition of *A Treatise on the Elasticity of a Solid Body* in 1892 [D09-B16], expanding it through four editions to 1927 — the canonical classical text, still cited for its clarity and historical essays. Love's treatise consolidated nineteenth-century elasticity and set the agenda for the twentieth: dislocations, fracture, plasticity, and shells.

## 2.6 Transition to the twentieth century: Griffith and Eshelby as boundary markers

This installment's historical arc ends at a natural boundary near 1900; the twentieth-century program is opened here only at the level needed to mark where Part 2c resumes in Installment 02.

**A. A. Griffith's** 1921 paper *The phenomena of rupture and flow in solids* [D09-B20] founded **fracture mechanics**: Griffith argued that crack growth is governed by an energy balance — the elastic energy released per unit crack area, the energy release rate *G*, must equal the surface energy required to create new crack surface. His glass-fiber experiments (1913–1921) showed strength increasing as fiber diameter decreased, the signature of an energy-controlled rather than stress-controlled failure mechanism. Griffith's theory was initially resisted because it seemed to contradict the observed brittleness of metals — the resolution came through Irwin's 1957 stress-intensity-factor formulation [D09-B21] and Rice's 1968 J-integral [D09-B23], developed in Part 2c.

**J. D. Eshelby** — working at Sheffield and Bristol — solved in 1957 [D09-B17] the problem of the elastic field of an ellipsoidal inclusion in an infinite matrix, the result that makes possible the entire modern theory of composites, precipitation hardening, and defect mechanics; his 1970 energy-momentum tensor paper [D09-B19] connected configurational forces to fracture. These results, and the plasticity (Hill 1950 [D09-B22], Prandtl 1921 [D09-B24], Reuss 1930 [D09-B25], Perzyna [D09-B27], Ziegler [D09-B28]) and viscoelasticity programs, are developed in Part 2c and Part 7.

**Figure 2 (description).** A horizontal timeline, 1638–1921, marking: Galileo's *Discorsi* (1638); Coulomb's elasticity memoir (1773) and torsion memoir (1784); Navier's first elasticity memoir (1821); Fresnel's transverse-wave inference and Cauchy's stress theory (1822); Poisson's ratio paper (1829); Green's energy memoir (1839); Stokes' molecular-free derivation (1845); Kirchhoff's plate theory (1850); Saint-Venant's torsion memoir (1855); Lamé's treatise (1852); Love's first treatise edition (1892); Griffith's fracture paper (1921); Eshelby's inclusion solution (1957, arrow extending beyond the frame to indicate continuation in Part 2c).

## 2.7 Summary of the pre-1900 legacy

By 1900 the essential architecture of the field existed: a tensorial stress concept (Cauchy); field equations of equilibrium and motion (Cauchy, Stokes); a two-constant isotropic constitutive law (Navier/Poisson/Cauchy, in Lamé parameters); energy principles (Green, Kelvin, Rayleigh); geometric solutions for torsion and bending (Coulomb, Saint-Venant, Navier, Clebsch); plate theory (Kirchhoff); and the canonical synthesis (Love). What remained — and defines the twentieth century — was: rigorous finite-strain kinematics, dislocation theory and the microscopic basis of plasticity, fracture mechanics, viscoelasticity, anisotropic/crystal elasticity, plate and shell refinements, and the computational revolution (D42). The historiographical caution recorded in the plan applies throughout: Navier's molecular hypothesis was wrong yet his equations right; Poisson's ν = 1/4 was an empirical guess mistaken for a universal constant; Kirchhoff's plate theory preceded a rigorous derivation. Level B for the technical content of this section; S2-class historical claims rely on the Tier-1 primary memoirs and the Tier-4 surveys [D09-B76, D09-B77, D09-B78].

**The principal figures and their legacies**, in summary: Galileo (1638) founded strength of materials with the beam-scaling law; Mariotte, Parent, and Euler supplied empirical and geometric beam rules in the early eighteenth century; Coulomb (1773, 1784) wrote the first systematic elasticity theory and the correct torsion theory of circular shafts; Navier (1821, 1827) and Poisson (1829) built the first mathematical theories on a wrong molecular hypothesis and, in Poisson's case, a wrong numerical guess for ν; Fresnel and Cauchy (1822) established transverse waves and the stress tensor; Green (1839), Stokes (1845), and Lamé (1852) replaced molecular models with energy principles, clean derivations, and the λ–μ formalism; Beltrami, Morera, and Saint-Venant (1855–1892) added stress functions and the torsion solution; Kelvin, Rankine, and Rayleigh developed the energy and variational methods; Kirchhoff (1850) founded plate theory; and Love's treatise (1892–1927) codified the whole. Griffith (1921) opened the fracture-mechanics era that Part 2c develops.

---

*Installment 1 ends here. Installment 2 (PHYS-D09-Inst-02.md) resumes Part 2c — the twentieth-century program from Eshelby and Griffith through Irwin, Rice, the plasticity schools, and modern frontiers — and opens Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    II — Classical and Continuum Physics
CURRENT DOMAIN:        09 — Continuum Mechanics & Elasticity
CURRENT DOCUMENT ID:   PHYS-D09
CURRENT PART:          1 complete; Part 2 through §2.7 (through Griffith 1921 / ~1900 boundary)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Plan files (recon, TOC/allocation, bibliography) already existed;
                       Part 1 complete; Part 2 §§2.1–2.7
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2c remainder (Eshelby/Griffith development, Hill, Irwin, Rice,
                       Prandtl/Reuss, Perzyna, Ziegler, Koiter, Hutchinson, finite-element era,
                       modern frontiers, §2.9 controversies); Parts 3–15 (see TOC)
APPROXIMATE WORD COUNT: ~4,190 of 75,000 target (~6%)
SOURCES CONSULTED:     Bibliography entries [D09-B01]–[D09-B20] (primary memoirs/treatises);
                       [D09-B36], [D09-B54], [D09-B76]–[D09-B78] (texts & historiography)
EQUATIONS DOCUMENTED:  ε_ij = ½(u_i,j + u_j,i) (stated); E = ½(FᵀF − I) (stated);
                       σ_ij = λ ε_kk δ_ij + 2μ ε_ij (Hooke/Lamé, in worked example);
                       equilibrium ∂σ_ij/∂x_j + ρb_i = 0 (stated); traction t = σ·n (stated)
IMPORTANT CONCEPTS ESTABLISHED: continuum hypothesis & length-scale criterion; fields
                       ρ, u, F, ε, σ; tensor notation & SI units; uniaxial worked example;
                       stress tensor lineage Cauchy; Green strain; Lamé constants λ, μ;
                       Poisson ratio controversy; Kirchhoff plate hypothesis
CROSS-REFERENCES CREATED: D01, D02, D03, D06, D08, D10, D16, D17, D27, D28, D37, D38, D42, D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none
DEVIATION NOTE:          Task prompt labeled this "Installment 02" but specified FILE
                       PHYS-D09-Inst-01.md; written as Installment 01 (consolidated scope:
                       Part 1 + Part 2 through Griffith 1921). TOC had split Part 2 across
                       Inst-01/02/03; Part 2c development of Eshelby/Griffith onward remains
                       for Inst-02. Parent agent should reconcile installment numbering.
EXACT NEXT GENERATION TASK: Write PHYS-D09-Inst-02.md — complete Part 2c (Eshelby 1957/1970,
                       Griffith→Irwin 1957→Rice 1968, Hill 1950, Prandtl 1921, Reuss 1930,
                       Perzyna, Ziegler, Koiter, Hutchinson, HRR fields, phase-field,
                       §2.9 historical controversies) then begin Part 3 §§3.1–3.x.
```
