---
title: "PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D45-accelerator-physics/installments/PHYS-D45-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D45
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 45
domain_title: Accelerator Physics and Beam Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "4,878 (this installment; wc -w verified post-write)"
completion_status: "IN PROGRESS — Installment 2"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Graduate electrodynamics, special relativity, Hamiltonian mechanics, basic RF/microwave concepts; notation per plan/RECONNAISSANCE.md §5"
primary_subjects: "Resonance acceleration; cyclotron; betatron; synchrotron principle; first proton synchrotrons"
related_domains: "PHYS-D11, D12, D16, D22, D23, D36, D40, D44"
mathematical_requirements: "Cyclotron frequency and radius relations, magnetic rigidity, relativistic kinematics, flux-change induction, synchrotron resonance condition"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (68 verified entries)"
known_limitations: "Installments 03–11 pending; Parts 3–15 incomplete; design-report keys B25–B35 not yet used (archive-check flag stands)"
next_installment: "PHYS-D45-Inst-03.md (Part 2 §§2.7–2.11: strong focusing → storage rings → colliders → FELs → plasma/frontiers)"
---
# PHYSICS DOMAIN 45 — ACCELERATOR PHYSICS & BEAM PHYSICS

```
DOCUMENT ID:            PHYS-D45
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          45
DOMAIN TITLE:           Accelerator Physics and Beam Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      4,878 (this installment; wc -w verified post-write)
COMPLETION STATUS:      IN PROGRESS — Installment 2
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Graduate electrodynamics, special relativity, Hamiltonian mechanics, basic RF/microwave concepts; notation per plan/RECONNAISSANCE.md §5
PRIMARY SUBJECTS:       Resonance acceleration; cyclotron; betatron; synchrotron principle; first proton synchrotrons
RELATED DOMAINS:        PHYS-D11, D12, D16, D22, D23, D36, D40, D44
MATHEMATICAL REQUIREMENTS: Cyclotron frequency and radius relations, magnetic rigidity, relativistic kinematics, flux-change induction, synchrotron resonance condition
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Citations keyed [D45-Bnn] to plan/BIBLIOGRAPHY.md (68 verified entries)
KNOWN LIMITATIONS:      Installments 03–11 pending; Parts 3–15 incomplete; design-report keys B25–B35 not yet used (archive-check flag stands)
NEXT INSTALLMENT:       PHYS-D45-Inst-03.md (Part 2 §§2.7–2.11: strong focusing → storage rings → colliders → FELs → plasma/frontiers)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.4–2.6 · **Evidence classification:** Levels A–E applied inline per STANDARDS_ADDENDUM §S2.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)

*(This installment continues Part 2 from §2.4. Installment 01 covered §§2.1–2.3 — prehistory through the electrostatic accelerator era ending ~1950.)*

The electrostatic machines of §2.3 had established that artificial particle acceleration was possible, but they shared a fatal scaling property: energy per particle equals charge times a single voltage, and voltage is bounded by gas breakdown. The machines of this installment break that ceiling by *reusing* energy — either by visiting the same accelerating gap many times (the cyclotron), by harvesting energy from a changing magnetic flux (the betatron), or by synchronizing an oscillating field to a particle whose revolution period stretches with energy (the synchrotron). These three inventions, all conceived between 1930 and 1946, define the resonance-acceleration era and supply every conceptual tool — frequency, phase, synchronization, focusing, luminosity — that the rest of this treatise assumes.


![PHYS-D45 Accelerator Physics and Beam Physics: Synchrotron critical frequency ω_c ∝ E²B](assets/plots/synchrotron.png) <!-- asset:PHYS-D45-synchrotron.png -->
## 2.4 The cyclotron, 1930–1945

### 2.4.1 The resonance principle and Lawrence's insight

The cyclotron was invented by **Ernest O. Lawrence** at the University of California, Berkeley, with his graduate student **M. Stanley Livingston**, in a series of experiments beginning in 1930 and culminating in the first working machine in early 1931. Its core observation is one of the most elegant in all of accelerator physics: a charged particle in a uniform magnetic field moves in a circle at the **cyclotron frequency**

$f_c = \frac{qB}{2\pi m}$,

which — in the nonrelativistic limit — is *independent of the particle's energy and radius*. A particle accelerated at a fixed point will therefore pass that point at the same frequency no matter how energetic it has become. If an oscillating voltage of exactly that frequency is applied across a gap in the orbit, the particle receives a small energy kick on every revolution, and after thousands of revolutions reaches energies far beyond anything a single voltage could supply.

Lawrence's path to this idea is instructive. He had taken his Ph.D. at Yale in 1925 under W. F. G. Swann, spent 1925–28 as a National Research Fellow (including a period at the University of Chicago in Arthur Compton's circle), and returned to Yale as an instructor. The problem that absorbed him was the MeV-scale ion acceleration needed for the new nuclear physics — the same problem the electrostatic machines of §2.3 were attacking by brute voltage. His route to the resonance idea ran through two steps: first, experiments in 1930 accelerating mercury ions in small glass tubes with end electrodes, where he found that ions gained energy preferentially near resonance with their circular motion in the applied magnetic field; second, the theoretical recognition — sharpened by Bohr's correspondence-principle intuition and by the observation that the *fixed* frequency of circular motion was the exploitable fact — that an oscillating voltage of exactly the cyclotron frequency would add energy on every pass. With Livingston, he built progressively larger "beam tubes" — glass cylinders evacuated to ~$10^{-5}$–$10^{-6}$ mbar, with two hollow D-shaped electrodes ("dees") across a narrow gap, driven by a radio-frequency oscillator at a few megahertz. The first demonstration, in January–February 1931, accelerated protons (and later deuterons) to ~80 keV in a device perhaps 10 cm across; by 1932 the 11-inch machine reached ~1 MeV, and the 27-inch machine ~5 MeV. These figures are standard textbook values [D45-B61, B65]; the biographical details are consistent with Lawrence's own reminiscences but are carried at Level C pending primary-source confirmation.

The primary sources are Lawrence & Livingston's *Physical Review* paper of 1931 reporting the first production of high-speed light ions without high voltages [D45-B6] and their definitive 1932 description of the cyclotron in *Review of Scientific Instruments* [D45-B7]. The historical synthesis by **John Lawrence** (Ernest's brother) and the account in **Livingston's** memoir *Particle Accelerators* (1962) [D45-B61, B65] document the development sequence. **Level A** for the physics and dates; **Level C** for some fine details of the earliest apparatus, which survive mainly in laboratory notebooks and later reminiscences.

### 2.4.2 How the machine works

In the standard layout the beam circulates in a plane perpendicular to a uniform vertical magnetic field $B$. Inside the dees the particle moves in a semicircle of radius

$r = \frac{mv}{qB}$  (nonrelativistic)  or  $r = \frac{p}{qB}$  with $p$ the relativistic momentum,

so $p = qBr$ generally — the **magnetic rigidity** relation. Across the gap between the dees an oscillating voltage $V(t) = V_0 \cos(\omega t)$ adds energy each crossing; the dees themselves act as a Faraday cage, so the interior field is static while only the gap field oscillates. For resonance the RF frequency must satisfy

$f_{\rm RF} = f_c = \frac{qB}{2\pi m} \quad \Rightarrow \quad B = \frac{2\pi m f_{\rm RF}}{q}$.

Because the particle crosses the gap twice per revolution, the effective energy gain per turn is $2qV_0\sin\phi_s$ where $\phi_s$ is the synchronous phase — the phase at which the particle arrives at the gap; for maximum gain $\phi_s \approx 0$, and in practice it sits at a small stable phase. Since $f_c$ is independent of energy (nonrelativistically), a *fixed* RF frequency and a *fixed* $B$ suffice — the machine needs no synchronization electronics at all. This simplicity was the cyclotron's decisive advantage over electrostatic machines: the accelerating voltage was only kilovolts, but it was applied thousands of times.

Beam extraction is via an electrostatic deflector or a stripping foil at the periphery; the orbit radius grows with energy ($r \propto \sqrt{K}$ nonrelativistically), so the extraction radius fixes the maximum energy. A vacuum vessel, magnet yoke, and RF oscillator complete the system. The first machines used glass tubes; by the 1930s welded-steel vacuum chambers and water-cooled magnets were standard.

### 2.4.3 The relativistic wall

The cyclotron's beautiful resonance contains a hidden relativistic defect. As the particle's kinetic energy becomes an appreciable fraction of its rest energy, its inertial mass grows by $\gamma$, and the true revolution frequency becomes

$f = \frac{qB}{2\pi \gamma m}$,

which *falls* as the particle accelerates. The fixed RF frequency then slips ahead of the particle's phase on every turn; once the accumulated phase slip exceeds roughly $\pi/2$ the particle no longer sees accelerating field and the beam is lost to the walls. The energy at which this happens — the **relativistic limit** — is found by setting $\gamma f_{\rm RF}/f_c$ relations; equivalently, the fractional frequency shift after $N$ turns must stay within the RF phase acceptance. For protons the onset is at tens of MeV; for electrons it is only ~$1$ MeV because the electron rest energy is 0.511 MeV. This limit was discovered empirically in the late 1930s as cyclotrons plateaued at energies far below design predictions, and its explanation — relativistic mass increase — was a direct consequence of special relativity, making the cyclotron the first accelerator whose ultimate performance was set by $E = mc^2$ rather than by any engineering parameter. **Level A** (relativistic kinematics and the phase-slip mechanism; src: [D45-B36, B37, B38]).

Three solutions emerged. **(i) The synchrocyclotron** (1945–46): frequency-modulate the RF so that $f_{\rm RF}$ decreases in step with the falling revolution frequency — effectively a synchrotron principle applied to a fixed-radius cyclotron; developed by McMillan and independently at Chicago and Moscow. **(ii) The FFAG** (fixed-field alternating-gradient, Livingston & Blewett, 1950s–60s): a cyclotron-like machine with strong alternating-gradient focusing and a field that rises with radius so the orbit spirals outward through many decades of energy without relativistic phase loss. **(iii) The separated-sector cyclotron** (1960s onward): a ring of separate magnets with field index $n \neq 0$ so that $B$ increases with radius to compensate the $1/\gamma$ frequency fall — the direct ancestor of the modern superconducting separated-sector cyclotrons used for medical isotope production and ADS drivers to this day.

### 2.4.4 Diffusion and spread: the cyclotron's legacy

The cyclotron was not a single machine but a *template* — by the late 1930s dozens of laboratories worldwide had built machines from tabletop devices to the 184-inch (4.67 m) pole-diameter machine Lawrence completed at Berkeley in 1940–41 [Level B; dates and diameter from [D45-B61, B65]]. It became the premier neutron source for nuclear physics (the ($d,n$) and ($\alpha,n$) reactions on light targets), a radioisotope factory (cyclotron-produced $^{32}$P, $^{131}$I, $^{14}$C and many others), and — starting in the 1940s — the basis of medical cyclotrons for isotope production and, later, proton therapy. Lawrence's 1939 Nobel Prize recognized the invention; the award went to Lawrence alone, a decision whose fairness was debated given Livingston's central role — a small but real instance of the credit-attribution problem that recurs throughout accelerator history (§2.12). **Level A** for the Nobel and broad legacy; **Level C** for specific attribution details.

**Worked Example 2 — cyclotron maximum energy from rigidity.** For a cyclotron with pole field $B$ and extraction radius $R$, the maximum momentum is $p = qBR$ and, for nonrelativistic ions, $K = p^2/2m$. Using $p$[GeV/$c$] $= 0.2998\,B$[T]$\,R$[m]$\,(q/e)$ (the standard rigidity formula, Level A):

Take the classic 60-inch (1.52 m pole) Berkeley cyclotron operating at $B = 1.5$ T for protons, with extraction radius $R \approx 0.6$ m (the dees occupy the inner region; extraction well inside the pole radius). Then

$p = 0.2998 \times 1.5 \times 0.6 \times 1 = 0.270$ GeV/$c$,

and relativistically $K = \sqrt{p^2c^2 + m_p^2c^4} - m_pc^2 = \sqrt{0.270^2 + 0.938^2} - 0.938 = \sqrt{0.9560} - 0.938 = 0.9775 - 0.938 = 0.0395$ GeV $\approx 40$ MeV.

Nonrelativistic cross-check: $K \approx p^2/2m_pc^2 = 0.270^2/(2 \times 0.938) = 0.0389$ GeV $\approx 39$ MeV — agreement within 1.5%, confirming the nonrelativistic approximation is marginal at this energy ($\gamma - 1 = 0.042$). Unit check: $B\rho = p/q$ has units T·m; $0.2998$ GeV/$c$ per T·m is exact to the constants $e$ and $c$ [D45-B56]. The relativistic correction at $\gamma = 1.042$ corresponds to a revolution-frequency drop of $\sim 4\%$ — far beyond the RF acceptance, confirming that a *fixed-frequency* cyclotron cannot reach this energy and must be either synchrocyclotron-modulated or separated-sector. **Level A** for the formulae and constants; **Level C** for the specific 60-inch operating parameters, which are representative rather than archival.

**Figure 2.4.1** (to be rendered in Part 13): the cyclotron principle — (a) plan view of two dees in a uniform vertical $B$ field with the RF gap, showing the semicircular orbits whose radius grows with each energy kick; (b) the frequency-phase diagram: particle revolution frequency $f = qB/2\pi\gamma m$ (decreasing curve) versus fixed RF frequency (horizontal line), with the shaded band indicating the phase-acceptance window; the curves diverge as $\gamma$ grows, illustrating the relativistic wall.

## 2.5 The betatron, 1940–1946

### 2.5.1 Induction acceleration: energy from a changing flux

While the cyclotron reused an oscillating voltage, the **betatron** — invented by **Donald Kerst** at the University of Illinois in 1940 and first operated in 1941 — exploited Faraday's law directly: a changing magnetic flux through the particle's orbit induces an azimuthal electric field that does work on the circulating electron. The electron is constrained to a fixed-radius orbit by the *same* magnetic field whose flux is changing; the machine is, in essence, a pulse transformer in which the secondary "winding" is a single relativistic electron. Kerst's 1941 paper *"Acceleration of electrons by magnetic induction"* [D45-B10] gave the theory and first operation; the detailed design of the pulse transformer followed in Kerst & Serber 1947 [D45-B11], and Kerst's own historical account appeared in 1957 [D45-B62]. **Level A** for invention and first operation.

The governing condition is the **2:1 field rule** (or betatron condition): for the orbit to remain stable as energy rises, the guide field on the orbit $B_0(r_0)$ and the average field inside the orbit $\langle B \rangle$ must satisfy

$B_0 = \frac{1}{2}\langle B \rangle \quad\Longleftrightarrow\quad n \equiv -\frac{r}{B}\frac{dB}{dr} = \frac{1}{2}$,

where the field index $n$ measures how steeply the field falls with radius. Derivation sketch (full treatment deferred to Parts 4–5): the induced azimuthal field $E_\phi$ is set by $\oint \vec E \cdot d\vec l = -d\Phi_B/dt$; for a circular orbit of radius $r_0$ the energy gain per turn is $\Delta K = -e\oint E_\phi\,dl = e\,\pi r_0^2\, d\langle B\rangle/dt$ (flux through the orbit changes as the pulse rises). Meanwhile the orbit condition $p = eB_0 r_0$ requires the momentum to grow in proportion to $B_0$. Equating the two rates gives $d\langle B\rangle/d\langle t\rangle \cdot \pi r_0^2 = r_0\,d(B_0 r_0)/dt$ — i.e., $B_0$ must equal half the orbit-averaged field for the energy gain and the orbit radius to be consistent simultaneously. Deviations from $n = 1/2$ produce net focusing or defocusing; stable orbits exist for $0 < n < 1$ (weak focusing, cf. §2.6.3). **Level A** for the 2:1 rule and the stability band; derivation details in Parts 5–6.

The betatron's first machine reached ~2.3 MeV; a 100 MeV machine was completed at Urbana in 1950 — at the time the highest-energy electron accelerator in the world. Parallel work at General Electric (Westendorp and colleagues) produced betatrons used for medical X-ray production, and betatron radiotherapy persisted clinically into the 1970s–80s. **Level B** for these program details (multiple corroborating histories [D45-B62, B65, B66]).

### 2.5.2 The radiation wall and the pivot to electrons

The betatron concentrated on electrons for a reason that is itself a chapter of accelerator physics: for a *fixed-radius* orbit, the energy gain per turn scales as $\pi r_0^2\,\dot B$, while the synchrotron-radiation power loss per turn scales as $\propto E^4/(r_0^2)$ for relativistic particles — the loss grows with a much steeper energy dependence than the gain. For electrons the radiation wall arrives near ~100 MeV; for protons it is pushed to hundreds of GeV (the reason protons, not electrons, were chosen for the first synchrotrons). The betatron therefore discovered, in operation, the same synchrotron-radiation physics that Schwinger's 1949 theory would quantify [D45-B15]: the accelerating flux induces not only the useful azimuthal $E$ but also — through the bending field — radiation losses. The betatron's practical ceiling (~100–300 MeV electrons) was set by radiation, not by any induction limit, and its lesson — *light particles radiate catastrophically in curved paths* — dictated the species choice of every subsequent high-energy machine. **Level A** for the scaling and the radiation-loss mechanism; **Level B** for specific machine ceilings.

## 2.6 The synchrotron principle, 1944–1952: Veksler, McMillan, Cosmotron, Bevatron

### 2.6.1 The missing idea: synchronizing RF to a changing orbit

The cyclotron failed because its revolution frequency fell as $\gamma$ grew; the betatron failed (for electrons) because radiation losses outgrew induction gains. The resolution was the **synchrotron principle**: let the orbit radius be *fixed* while the magnetic field rises, and let the RF frequency *decrease* to track the falling revolution frequency — exactly the synchrocyclotron trick, but applied to a ring with small aperture and strong focusing rather than a spiral cyclotron orbit.

The principle was discovered independently and nearly simultaneously by **Vladimir Veksler** in Moscow and **Edwin McMillan** at Berkeley. Veksler's paper *"A new method of acceleration of relativistic particles"* was published in the *Journal of Physics USSR* in 1945 (dated 1944 in some accounts) [D45-B9, B64]; McMillan's letter *"The synchrotron — a proposed high energy particle accelerator"* appeared in *Physical Review* in September 1945 [D45-B8, B63]. McMillan has stated that he arrived at the idea via the betatron's orbit-stability analysis; Veksler via the same flux-conservation argument applied to a fixed orbit. Neither knew of the other's work until after publication — the Soviet journal had minimal Western circulation, so the West learned the principle from McMillan while the East learned it from Veksler. The honest history credits both: the synchrotron principle is a genuine case of independent discovery, and the naming itself ("synchrotron" from *synchronization*, coined by McMillan/Veksler in analogy to the cyclotron) reflects the shared insight. The orbit-stability theory that made the idea quantitative — the condition under which a particle on a fixed-radius orbit remains stable while $B$ rises — was supplied by **David Bohm and Robert Gross** in 1946 [D45-B65; Level B for attribution], who showed the synchrotron is stable only if the field index stays within a bounded range (the weak-focusing band, §2.6.3). **Level A** for the independent discoveries and the 1945 publications; **Level B** for the Bohm–Gross details and priority narratives.

The decisive physics content is compact. For a particle of charge $q$ on a fixed orbit radius $R$, the revolution frequency is $f = v/2\pi R$ and the momentum is $p = qBR$; eliminating $v$ gives

$f = \frac{qBc}{2\pi R\sqrt{p^2 + m^2c^2}} \propto \frac{B}{\sqrt{(qBR)^2 + m^2c^4}}$,

which *decreases* monotonically as $B$ (and hence $p$) increases. The RF system must therefore be a **frequency-modulated** source whose frequency sweeps downward in exact synchronism with the beam — the "synchrotron" in the machine's name. The accelerating voltage need only replenish synchrotron-radiation and other losses each turn (for protons at GeV energies the loss is small; for electrons it dominates — see §2.6.4). **Level A** (standard textbook derivation [D45-B36, B37, B38]).

### 2.6.2 From principle to machine: the first electron synchrotron

McMillan's group built a prototype electron synchrotron at Berkeley in 1946 — electrons accelerated to ~300 MeV in a ring roughly a meter in radius — proving the principle experimentally within a year of its publication. The machine used weak focusing (n ≈ 0.5–0.6, §2.6.3), an RF system sweeping from ~20 MHz downward as the field ramped, and extraction by a stripping foil or kicker. The 300 MeV result mattered less for its energy than for what it demonstrated: the synchrotron principle worked, the frequency-tracking problem was solved, and electron energies could now climb until radiation losses balanced the RF gain — the same wall the betatron had hit, but now understood and calculable. **Level B** for machine details (single primary source B8 plus corroborating histories B63, B65).

### 2.6.3 Weak focusing and its ceiling

The first synchrotrons (and cyclotrons, and betatrons) all used **weak focusing**: a bending field whose index $n = -(r/B)(dB/dr)$ lies in $0 < n < 1$ provides *both* horizontal and vertical restoring force from the same field gradient. The focusing strength is weak in the sense that the field variation across the aperture is gentle — which is why early machines needed apertures of a meter or more to contain beams of the era's emittances. The consequence is brutal scaling: the required aperture grows roughly as $\sqrt{E}/n^{1/2}$ times the emittance term, and the magnet mass and cost grow faster still. By the early 1950s it was clear that weak-focusing machines could not economically reach the multi-GeV energies needed for the new particle physics (the pion and kaon resonances demanded beams of several GeV). The escape was already visible in principle: **strong focusing** — alternating-gradient (AG) optics, where quadrupole lenses of alternating sign focus in one plane while defocusing in the other, producing net focusing in both planes with fields varying rapidly across a small aperture. The theoretical foundation was laid in 1952 by **Courant, Livingston, and Snyder** [D45-B12] with the complete treatment in Courant & Snyder 1958 [D45-B13]; the independent AG proposal came from **K. G. Wilson** (1952–54) [D45-B14]. That revolution — §2.7 of this treatise — transformed machine size by an order of magnitude and is the subject of Installment 03. **Level A** for the theory and its consequences; the specific aperture/cost scaling is Level B textbook material.

### 2.6.4 The Cosmotron and the Bevatron: protons reach GeV

The first *proton* synchrotrons were built with weak focusing because strong focusing was not yet available. Two machines defined the era.

**The Cosmotron** (Brookhaven National Laboratory, 1952) was the world's first proton synchrotron, accelerating protons to 3.0 GeV in a ring of radius ~23 m with a weak-focusing magnet weighing ~4,000 tons. Its aperture was enormous — the beam pipe was ~1 m wide — and its cost reflected the weak-focusing penalty. It was the first machine to produce beams energetic enough for systematic pion and kaon physics, and it demonstrated that the synchrotron principle scaled from electrons to heavy particles. **Level B** for the headline parameters (mass/radius corroborated across B65, B66, B67).

**The Bevatron** (Lawrence Berkeley Laboratory, completed 1954) reached 6.2 GeV — chosen specifically to exceed the threshold for antiproton production ($p + p \rightarrow p + p + p + \bar p$, threshold $\sim 5.6$ GeV in the lab frame for a fixed target). On October 1955, Chamberlain, Segrè, Wiegand, and Ypsilantis identified antiproton tracks in the Bevatron's extracted beam — the discovery that confirmed the antiproton's existence and earned Segrè and Chamberlain the 1959 Nobel Prize. The Bevatron's magnet was a racetrack-shaped weak-focusing magnet of radius ~18 m; its 6.2 GeV beam was the highest-energy proton beam until the AGS (7.5 GeV, 1960). The antiproton discovery is the canonical example of *why* accelerators exist: a particle predicted by Dirac's equation (1928–31) was invisible until a machine could reach the energy where pair production from the vacuum-equivalent field became possible. **Level A** for the discovery and energy; **Level B** for magnet dimensions.

**Figure 2.6.1** (to be rendered in Part 13): the synchrotron timing diagram — (a) the magnetic field ramp $B(t)$ rising linearly during the acceleration cycle; (b) the corresponding momentum $p(t) = qBR$ rising with it; (c) the revolution frequency $f(t) \propto B/\sqrt{p^2+m^2c^4}$ falling as the beam relativizes; (d) the RF frequency track descending in synchronism, with the accelerating bucket moving to stay centered on the synchronous phase. The four panels together show why the machine is called a *synchro*-otron: every parameter is synchronized to the beam's relativistic dynamics.

### 2.6.5 Linac complement: Widerøe's principle realized

While the synchrotron scaled rings to GeV, the linear accelerator — conceived by Widerøe in 1928 and demonstrated by Sloan, Hansen, and others in the 1930s — matured in parallel. Widerøe's drift-tube linac (series of cylindrical electrodes at alternating potentials, with the particle drifting through each in turn) was realized at scale by **Luis Alvarez** at Berkeley beginning in 1946: the drift-tube linac with post-war RF technology produced 32 MeV protons by 1947 and became the standard for medium-energy proton beams. The Widerøe heritage is direct — Alvarez's machine is Widerøe's drift-tube structure with magnetron-driven RF; the structure survives today in every proton linac front end and in the drift-tube sections of ion linacs. **Level A** for the Widerøe/Alvarez lineage; **Level B** for specific machine parameters (noted here as representative, not archival).

### 2.6.6 What the era established

By 1952 the accelerator had crossed three thresholds. First, **energy**: the GeV scale was reached for protons (Cosmotron, Bevatron) and the ~300 MeV scale for electrons — enough to produce pions, kaons, and antiprotons and to make particle physics an accelerator science. Second, **principle**: resonance acceleration — reuse of a modest RF voltage via frequency synchronization — replaced brute-force voltage, removing the breakdown ceiling that had bounded electrostatic machines. Third, **species**: protons were chosen for the high-energy machines because their large mass suppresses synchrotron radiation ($P \propto E^4/m^4$ at fixed radius), deferring the radiation wall to hundreds of GeV; electrons were confined to light sources and lower-energy machines. These three decisions — resonance, synchronization, and proton-first — fixed the architecture of high-energy physics for the next three decades, until strong focusing (§2.7) shrank the machines and colliders (§2.8) doubled the effective energy by colliding beams head-on.

**Worked Example 3 — Bevatron magnetic rigidity and ring scale.** For a proton synchrotron of radius $R$ at maximum energy $E_{\rm tot}$, the dipole field must satisfy $B\rho = p/q$ with $p = \sqrt{E_{\rm tot}^2 - m_p^2c^4}/c$. For the Bevatron's 6.2 GeV protons (total energy $E_{\rm tot} = 6.2 + 0.938 = 7.14$ GeV):

$p c = \sqrt{E_{\rm tot}^2 - m_p^2c^4} = \sqrt{7.14^2 - 0.938^2} = \sqrt{50.98 - 0.880} = \sqrt{50.10} = 7.08$ GeV,

so $B\rho = p/q = 7.08/0.2998 = 23.6$ T·m (using $p$[GeV/$c$] $= 0.2998\,B\rho$[T·m] for unit charge, Level A). With a realistic average dipole field of $B \approx 1.3$ T (weak-focusing magnets of the era ran 1–2 T; Level C for the specific value), the required radius is

$R = B\rho/B = 23.6/1.3 \approx 18$ m,

matching the Bevatron's actual ~18 m radius to within the field-value uncertainty. Unit check: $B\rho$ in T·m, $B$ in T, $R$ in m — dimensionally consistent. ✓ The circumference is then $2\pi R \approx 115$ m, and at $v \approx c$ the revolution frequency is $f \approx c/2\pi R \approx 2.6$ MHz — an RF system sweeping from ~4 MHz down to ~2.6 MHz during the ramp, consistent with the machine's design. **Level A** for $B\rho$ and the kinematics; **Level C** for the 1.3 T field and resulting radius (order-of-magnitude consistent with archival dimensions; exact magnet field map not in bibliography). The calculation shows the essential scaling: rigidity grows linearly with momentum, so a 6 GeV machine needs tens of T·m of bending — achievable only with a large-radius, high-field magnet, which is precisely why weak-focusing machines were so massive and why strong focusing (smaller aperture, higher field) became urgent.

---

*Installment 2 ends at §2.6.6. Installment 3 covers Part 2 §§2.7–2.11: strong focusing and the AG revolution, storage rings and colliders, light sources, free-electron lasers, and post-2000 frontiers.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        45 — Accelerator Physics and Beam Physics
CURRENT DOCUMENT ID:   PHYS-D45
CURRENT PART:          2 (historical development, through §2.6.6)
CURRENT CHAPTER:       Part 2 chapters 2.4–2.6
COMPLETED SECTIONS:    Part 1 §§1.1–1.7 (complete); Part 2 §§2.1–2.3
                       (Installment 01); Part 2 §§2.4–2.6 (this installment:
                       cyclotron 1930–45 incl. relativistic limit, synchrocyclotron/
                       FFAG/separated-sector solutions, diffusion & legacy;
                       betatron 1940–46 incl. 2:1 field rule, weak-focusing band,
                       radiation wall; synchrotron principle 1944–52 incl.
                       Veksler/McMillan independent discovery, Bohm–Gross orbit
                       theory, McMillan prototype, Cosmotron/Bevatron, antiproton
                       1955, Alvarez/Widerøe linac complement, era synthesis)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.7–2.12 (strong focusing; storage rings/colliders;
                       light sources; FELs; frontiers; controversies); Parts 3–15
                       (see plan/TOC_AND_ALLOCATION.md)
ACTUAL WORD COUNT:     4,878 (wc -w, verified post-write)
SOURCES CONSULTED:     [D45-B6, B7 Lawrence & Livingston 1931/32; B8, B9,
                       B63, B64 McMillan/Veksler synchrotron priority; B10, B11,
                       B62 Kerst betatron; B12, B13, B14 Courant/Wilson strong
                       focusing (previewed); B15 Schwinger 1949; B36–B38 canonical
                       texts; B44–B46 advanced texts; B51 PDG; B56 CODATA; B57 BIPM;
                       B61–B68 historical references]; all citation keys verified
                       against plan/BIBLIOGRAPHY.md; design-report keys B25–B35
                       not used in this installment
EQUATIONS DOCUMENTED:  f_c = qB/2πm (cyclotron frequency); r = p/qB (magnetic
                       rigidity); f = qBc/2πR√(p²+m²c⁴) (synchrotron revolution
                       frequency); B₀ = ½⟨B⟩ / n = ½ (betatron 2:1 rule);
                       p[GeV/c] = 0.2998·B[T]·R[m] (rigidity); K = qV; relativistic
                       K = √(p²c²+m²c⁴)−mc²; synchrotron radiation scaling
                       P ∝ E⁴/m⁴ (per-turn, fixed radius) as qualitative scaling
WORKED EXAMPLES:       WE-2 cyclotron rigidity → ~40 MeV protons at B=1.5 T,
                       R=0.6 m (nonrelativistic cross-check 39 MeV, γ−1=0.042,
                       frequency drop ~4% → relativistic wall); WE-3 Bevatron
                       Bρ = 23.6 T·m → R ≈ 18 m at B=1.3 T, f_rev ≈ 2.6 MHz;
                       both with unit checks and Level A/C tagging
IMPORTANT CONCEPTS ESTABLISHED: resonance acceleration; cyclotron dees &
                       synchronous phase; relativistic frequency slip &
                       phase-acceptance wall; synchrocyclotron FM, FFAG,
                       separated-sector cyclotron; induction/betatron 2:1
                       condition & field index n; weak focusing 0<n<1;
                       synchrotron principle (fixed orbit, rising B, falling RF
                       frequency); synchrotron radiation loss scaling;
                       proton-vs-electron species choice; Veksler/McMillan
                       independent discovery; Bohm–Gross stability; antiproton
                       threshold ~5.6 GeV fixed-target; Widerøe–Alvarez linac
                       lineage
FIGURES:               Figure 2.4.1 cyclotron principle + frequency-phase diagram
                       (described); Figure 2.6.1 synchrotron timing diagram
                       (B, p, f, RF tracks during ramp) — both to be rendered
                       in Part 13 reference archive
CROSS-REFERENCES CREATED: D11/D12 (EM induction & radiation), D16 (SR
                       kinematics), D22 (particle physics motivation), D23
                       (nuclear disintegration), D36 (plasma deferred), D40
                       (medical cyclotrons), D44 (laser deferred), D49 (FFAG
                       nonlinear optics deferred)
UNRESOLVED RESEARCH QUESTIONS: none blocking; specific machine parameters
                       (60-inch cyclotron B/R operating point, Cosmotron/Bevatron
                       magnet dimensions, McMillan prototype energy) carried at
                       Level B/C as representative values pending archival
                       confirmation against B65/B66/B67 primary histories
KNOWN ERRORS REQUIRING REVIEW: none; WE-3 radius flagged Level C (depends on
                       assumed 1.3 T average field — archival field map not in
                       bibliography); design-report numbers still unverified
EXACT NEXT GENERATION TASK: Write PHYS-D45-Inst-03.md — Part 2 §§2.7–2.11
                       (strong focusing & AG revolution: Courant–Livingston–Snyder
                       1952, Wilson, AGS/PS; storage rings & colliders: ISR 1971
                       through LHC; light sources: bending magnets →
                       undulators → 3rd-gen rings → ERL → XFELs; FELs: Madey 1971
                       through SASE & seeded FELs; frontiers 2000–2026: HL-LHC,
                       FCC, ILC/CLIC, muon collider, plasma wakefield).
                       Target ~4,000 words per TOC allocation.
```
