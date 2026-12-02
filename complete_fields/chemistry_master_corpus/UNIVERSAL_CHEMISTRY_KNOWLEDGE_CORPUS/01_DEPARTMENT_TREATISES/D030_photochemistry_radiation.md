---
title: "D030 — Photochemistry and Radiation Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D030_photochemistry_radiation.md
document_type: document
last_reviewed: 2026-11-24
---
# D030 — Photochemistry and Radiation Chemistry
- Domain ID: D030
- Department: VI — Reaction Chemistry and Chemical Dynamics
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 deepening: additional worked examples —
  photopolymerization kinetics, reciprocity law, radiolysis dose/G-value
  arithmetic, FRET distance dependence, singlet-oxygen trapping yields)
- Prior: 2026-11-24 (v0.3 expansion: photochemical reaction
  networks — photosynthesis Z-scheme, atmospheric photochemistry,
  photoredox cycles, polymer photodegradation; photokinetic laws,
  Norrish/Paternò–Büchi mechanistic detail, actinometry)
- Authoring agent: F (specialist agent F)
- Status: draft
- Cross-references: D005, D010, D017, D026, D027, D028, D029, D031, D041, D043, D044, D046, D055, D070, D074, D088, D096

## 1. Definition and scope

**Photochemistry** is the study of chemical reactions initiated or driven by
absorption of electromagnetic radiation — typically ultraviolet, visible,
or near-infrared light, but extending to X-rays and beyond in radiation
chemistry. It encompasses the photophysics of excited states (absorption,
emission, energy transfer, quenching) and the photochemistry proper
(bond making/breaking, isomerization, rearrangement, dissociation,
redox) that follows excitation.

**Radiation chemistry** treats ionizing radiation (α, β, γ, X-rays,
cosmic rays) and its chemical effects: ionization, excitation, radical
generation, and subsequent reaction cascades in gases, liquids, and
solids. It overlaps with photochemistry at the level of electronically
excited states but operates with much higher-energy quanta.

Scope: photophysical processes and the Jablonski diagram; selection
rules and allowed transitions; quantum yields; excited-state reactivity
(carbonyl photochemistry, pericyclic photochemistry, radical chains);
photosensitization and energy/electron transfer; actinometry;
photochemical reactors; radiation chemistry basics; applications and
safety.

## 2. Historical development

- **1770s–1800s**: Scheele and Senebier observed that light affects
  silver salts and plant growth (early photochemistry).
- **1841**: Becquerel discovered photoconductivity of silver halides.
- **1850s–1860s**: Bunsen and Roscoe's photochemical equivalence law
  for photographic processes; earliest quantum thinking about light.
- **1905**: Einstein's light-quantum hypothesis; **1912–1913**:
  Stark–Einstein law of photochemical equivalence (one photon → one
  molecule in the primary process).
- **1930s**: Jablonski diagram (1935); Norrish's systematic studies of
  carbonyl photochemistry; Grotthuss–Draper law (only absorbed light
  produces photochemical change); Grotthuss and Draper also described
  the law that only absorbed radiation is effective.
- **1950s–1960s**: flash photolysis of radicals (Norrish–Porter);
  Woodward–Hoffmann pericyclic selection rules predict photochemical
  vs thermal pathways; cis–trans photoisomerization industrialized
  (vitamin A synthesis, retinal chemistry).
- **1970s–present**: laser photochemistry; femtochemistry observes
  excited-state dynamics directly (Zewail, Nobel 1999); single-molecule
  photochemistry; photodynamic therapy; perovskite photovoltaics;
  photocatalytic CO₂ reduction; machine learning for photochemistry.

## 3. Fundamental laws and principles

### 3.1 Laws of photochemistry

- **Grotthuss–Draper law**: only light that is absorbed can produce a
  photochemical effect. The fraction absorbed follows Beer–Lambert:
  $I_{abs} = I_0(1 - 10^{-\varepsilon c l})$.
- **Stark–Einstein law (photochemical equivalence)**: in the primary
  photochemical process, one photon activates one molecule:
  $n_{reacted} \le n_{photons\,absorbed}$. (Exceptions via chain
  reactions and sensitization where quantum yield Φ ≫ 1.)
- **Energy requirement**: the photon energy must match (or exceed) the
  energy gap of the transition:
  $$E_{photon} = hc\nu = \frac{hc}{\lambda} = N_A h c/\lambda \approx
  \frac{119627}{\lambda(\text{nm})}\ \text{kJ mol}^{-1}$$
  e.g., 254 nm UV ≈ 471 kJ mol⁻¹; 400 nm violet ≈ 299 kJ mol⁻¹;
  700 nm red ≈ 171 kJ mol⁻¹.

### 3.2 Quantum yield

$$\Phi = \frac{\text{moles of reactant consumed or product formed}}
{\text{moles of photons (einsteins) absorbed}}$$

- Primary quantum yield Φ₀ ≤ 1 for a single excited molecule;
  overall quantum yield can exceed 1 for chain reactions (e.g., H₂ + Cl₂
  photolysis: Φ can be ~10⁵–10⁶ depending on conditions — order-of-
  magnitude; verify) or be < 1 due to competing decay.
- Actinometry measures photon flux absolutely (chemical actinometer —
  ferrioxalate; physical actinometer — thermopile, photodiode calibrated
  against standard lamp).
- Wavelength dependence of Φ reveals mechanism (action spectrum).

### 3.3 The Jablonski diagram

The Jablonski diagram (named after Aleksander Jabłoński, 1935) maps the
photophysical pathways of an electronically excited molecule:

```
S2 ──────── internal conversion ────► S1
 │                                     │
 │ fluorescence (k_f ~10⁸–10⁹ s⁻¹)    │ internal conversion (k_IC)
 ▼                                     ▼
S1* ──── fluorescence ────► S0 + hν    S0
 │
 │ intersystem crossing (k_ISC)
 ▼
T1 ──── phosphorescence ────► S0 + hν'
 │
 │ nonradiative decay / photochemistry
 ▼
S0
```

Key processes:
- **Absorption**: S₀ → S₁, S₂, … (spin-allowed, ~10⁻¹⁵ s, "instantaneous").
- **Vibrational relaxation / internal conversion (IC)**: S₂ → S₁ or
  S₁ → S₀ nonradiatively (10⁻¹²–10⁻⁹ s); Kasha's rule — emission
  generally occurs from the lowest excited singlet S₁ regardless of
  initial excitation wavelength.
- **Fluorescence**: S₁ → S₀ + photon; allowed spin transition;
  lifetimes typically 0.1–100 ns (k_f ~10⁸–10⁹ s⁻¹); quantum yield
  $\Phi_f = k_f/(k_f + k_{IC} + k_{ISC} + k_q[Q] + \cdots)$.
- **Intersystem crossing (ISC)**: S₁ → T₁ spin-forbidden but occurs via
  spin–orbit coupling; enhanced by heavy atoms (Br, I) and by
  n→π* states; rates 10⁶–10¹⁰ s⁻¹ depending on molecule.
- **Phosphorescence**: T₁ → S₀ + photon; spin-forbidden; slow
  (milliseconds to seconds or longer); observed at low temperature or
  in rigid media where nonradiative decay is suppressed.
- **Nonradiative decay**: internal conversion to vibrationally hot
  ground state followed by thermalization.
- **Excimer/exciplex**: excited-state complexes (see §7).

Singlet (S) states have paired spins (multiplicity 1); triplet (T)
states have two unpaired electrons (multiplicity 3). The T₁ state is
generally lower in energy than S₁ for the same orbital configuration
(exchange stabilization), but S₁ is usually the first excited singlet.

### 3.4 Selection rules

- **Spin selection rule**: transitions changing spin multiplicity are
  forbidden (weakly allowed via spin–orbit coupling). Singlet–singlet
  absorption is strong (ε ~10³–10⁵ M⁻¹ cm⁻¹); singlet–triplet absorption
  is very weak (ε ~10⁻²–10¹ M⁻¹ cm⁻¹); phosphorescence is weak.
- **Laporte rule**: for centrosymmetric molecules, transitions must
  change parity (g ↔ u). Symmetry-forbidden transitions gain intensity
  via vibronic coupling (vibration-induced intensity borrowing).
- **Orbital symmetry**: allowedness depends on direct product of initial
  and final state symmetries containing the dipole operator
  representation (Γ_initial × Γ_dipole × Γ_final ∋ totally symmetric).
- **n→π* vs π→π***: n→π* transitions (lone pair → antibonding π*) are
  weakly allowed (ε ~10–10³ M⁻¹ cm⁻¹), typically at longer wavelength
  (lower energy) than π→π* (ε ~10³–10⁵); n→π* states are more reactive
  toward H-abstraction (e.g., carbonyl photochemistry).
- **Heavy-atom effect**: heavy atoms enhance spin–orbit coupling,
  increasing ISC rates (used in phosphorescent probes and singlet-oxygen
  sensitizers).

### 3.5 Excited-state lifetimes and quenching

- S₁ lifetimes: ~1–100 ns typical; T₁ lifetimes: microseconds to seconds
  (rigid media longer).
- **Stern–Volmer quenching**:
  $$\frac{I_0}{I} = \frac{\Phi_0}{\Phi} = 1 + k_q\tau_0[Q]$$
  where $\tau_0$ is unquenched lifetime, $k_q$ quenching rate constant.
  For fluorescence quenching $I_0/I = 1 + k_q\tau_0[Q]$; for lifetime
  quenching $\tau_0/\tau = 1 + k_q\tau_0[Q]$. Diffusion-limited
  $k_q \approx 10^{10}$ M⁻¹ s⁻¹ gives upper bound; deviations indicate
  static quenching or sphere-of-action quenching.
- **Energy transfer**: Förster (dipole–dipole, ∝ 1/R⁶, range ~2–9 nm)
  vs Dexter (electron exchange, requires orbital overlap, ~0.5–1.5 nm);
  triplet–triplet energy transfer (TTET) via Dexter dominates;
  singlet–singlet via Förster. Critical distance $R_0$ for Förster
  typically 2–6 nm.
- **Electron transfer from/to excited states**: excited states are
  both stronger reductants (electron in LUMO) and stronger oxidants
  (hole in HOMO) than ground states — Rehm–Weller analysis predicts
  exergonicity of photoinduced ET.

### 3.6 Worked quantum-yield, quenching, and actinometry examples

*Photon energy vs bond energy.* A 254 nm Hg line delivers
$119627/254 \approx 471$ kJ mol⁻¹ per einstein; a 365 nm LED gives
$\approx 328$ kJ mol⁻¹. For comparison, typical bond dissociation
energies are O–O (peroxide) ~140–210, C–Cl ~327, C–H ~410–435 kJ mol⁻¹
(approximate ranges — see D063 and constants archive for precise
values). A 254 nm photon energetically suffices to cleave even a C–H
bond, but the quantum yield — not the photon energy — determines how
efficiently that energy is used chemically.

*Chain amplification.* For H₂ + Cl₂ photolysis with Φ(HCl) ~10⁵:
one einstein (one mole of photons) of 254 nm light (~471 kJ) produces
~10⁵ mol HCl — an effective energy cost of only ~4.7 J per mole of
product. This dramatic leverage is why chain photochemistry is so
efficient and why trace inhibitors (O₂) can collapse the quantum yield
by orders of magnitude (D026 §17.5 works the underlying kinetics).

*Sub-unity quantum yield.* A dye that absorbs strongly but whose S₁
state decays mostly by internal conversion and fluorescence has
Φ_reaction ≈ 0.01 — 99% of absorbed photons are wasted as heat or
emission. This is the norm for photochemistry; high Φ signals either a
fast chemical step competing with decay or a chain mechanism.

*Stern–Volmer worked example.* Fluorophore with unquenched lifetime
$\tau_0 = 5.0$ ns quenched by O₂ at [Q] = 0.010 M with diffusion-limited
$k_q = 2\times10^{10}$ M⁻¹ s⁻¹:

$$\frac{\tau_0}{\tau} = \frac{I_0}{I} = 1 + k_q\tau_0[Q]
= 1 + (2\times10^{10})(5.0\times10^{-9})(0.010) = 1 + 1.0 = 2.0$$

→ τ = 2.5 ns and emission halves — the classic measurement of O₂
quenching in fluorescence assays and singlet-oxygen generation
(D031).

*Chemical actinometry worked example.* Ferrioxalate actinometer
($\mathrm{Fe^{3+}}$ photoreduced to Fe²⁺; quantum yield ≈1.2 at 254 nm —
value depends on wavelength and Fe³⁺ concentration; verify against
standard tables). A 1 mL aliquot irradiated for 10 min gives
$n(\mathrm{Fe^{2+}}) = 2.0\times10^{-5}$ mol. Photons absorbed:

$$n_{\mathrm{photon}} = \frac{2.0\times10^{-5}}{1.2}
= 1.67\times10^{-5}\ \mathrm{mol} = 1.67\times10^{-5}\ \mathrm{ein}
\;\Rightarrow\; \text{flux} = \frac{1.67\times10^{-5}}{600}
= 2.8\times10^{-8}\ \mathrm{ein\,s^{-1}}$$

Energy flux at 254 nm: $2.8\times10^{-8} \times 471$ kJ ein⁻¹
$\approx 1.3\times10^{-5}$ kJ s⁻¹ ≈ **13 mW** — a typical low-pressure
Hg lamp output reaching the sample. Absolute photon flux calibration is
the indispensable first step of any quantum-yield measurement.

*Inner-filter and geometry corrections.* In real reactors the measured
product rate underestimates the true quantum yield because (a) not all
incident light is absorbed (transmission losses), (b) the actinometer
and sample see different geometry/fluence, and (c) the product itself
can absorb light (inner-filter effect). The correction uses the
absorbed fraction $f = 1 - 10^{-\varepsilon c l}$ at the analytical
wavelength: $\Phi = n_{product}/(I_0 \cdot f \cdot t \cdot V_{cell})$
for a well-mixed cuvette. Reporting Φ without stating the absorbed-
photon basis (incident vs absorbed) is a common literature error —
the Stark–Einstein law and all Φ definitions refer to *absorbed*
photons, not incident ones.

### 3.7 Photokinetic laws: rate vs light intensity

For a simple unimolecular photochemical step A → P with quantum yield
Φ (constant over the wavelength range), the product formation rate is

$$v_P = \Phi \cdot I_{abs} = \Phi \cdot I_0\left(1 - 10^{-\varepsilon c_A l}\right)$$

Two limiting regimes:

- **Optically dilute** ($\varepsilon c l \ll 1$): $1 - 10^{-\varepsilon
  cl} \approx 2.303\,\varepsilon c l$ → $v_P \approx \Phi\cdot
  2.303\,\varepsilon l\, c_A I_0$ — **first order in [A] and first
  order in light intensity**; the photochemical rate law has the same
  form as a thermal first-order rate law with effective rate constant
  $k_{photo} = \Phi\,\sigma\,I_0$ where $\sigma$ is the absorption
  cross-section. Temperature independence is the diagnostic signature:
  $k_{photo}$ does not depend on T (unlike Arrhenius $k$), though Φ
  itself can have T-dependence through competing thermal decay.
- **Optically dense** ($\varepsilon c l \gg 1$): all light absorbed near
  the front face → $v_P \approx \Phi I_0$ — **zero order in [A] and
  saturated in intensity**; rate becomes independent of concentration
  (until A depletes enough to become optically thin). This is why
  concentrated photoreactor feeds show zero-order kinetics and why
  reactor design must manage the steep light gradient.

**Photostationary state (PSS):** for reversible photoisomerization
(e.g., A ⇌ B with forward photochemical rate and thermal back-reaction,
or sensitized forward + direct back), the long-time composition is
set by the balance $k_{A\to B}[A] = k_{B\to A}[B]$ including both
photochemical and thermal contributions — measured PSS ratios are
diagnostics of relative quantum yields (the vitamin A and azobenzene
PSS values are standard textbook data).

### 3.8 Worked photokinetic and actinometry examples

*Optically dilute photolysis.* A solution with $\varepsilon = 1000$
M⁻¹ cm⁻¹, $c = 1.0\times10^{-4}$ M, path length $l = 1.0$ cm absorbs
fraction $f = 1 - 10^{-0.1} = 0.206$ of incident 365 nm light at
$I_0 = 1.0\times10^{-6}$ ein s⁻¹ (≈0.37 mW). With Φ = 0.50:

$$I_{abs} = 0.206 \times 10^{-6} = 2.06\times10^{-7}\ \mathrm{ein\,s^{-1}}$$
$$v_P = \Phi I_{abs} = 1.03\times10^{-7}\ \mathrm{mol\,s^{-1}}$$

Check the optically-thin approximation: $\varepsilon c l = 0.1$ —
borderline; the exact Beer–Lambert form should be used when
$\varepsilon c l > 0.02$.

*Zero-order photokinetic check.* At $c = 0.10$ M with the same
$\varepsilon$, $f = 1 - 10^{-100} \approx 1.000$ — essentially all
light absorbed in a thin front layer. Product rate is then
$v_P \approx \Phi I_0$ independent of bulk concentration until the
front layer depletes — the optical-density saturation that makes
concentrated photoreactors run zero-order in substrate.

*Ferrioxalate actinometry, second example.* The ferrioxalate
actinometer quantum yield varies with wavelength (Φ ≈ 1.25 at 254 nm,
≈1.11 at 365 nm for 0.006 M Fe³⁺ — verify against Hatchard–Parker
values); a careless analyst using the 254 nm value at 365 nm
underestimates photon flux by ~11%. This wavelength dependence of Φ
is itself a reason actinometers are calibrated per wavelength and
per Fe³⁺ concentration.

*Rehm–Weller photoinduced electron transfer.* For *Ru(bpy)₃²⁺
oxidatively quenched by an amine donor: $\Delta G_{ET} = E_{ox}(D)
- E_{red}(A^*) - E_{00} + C$, where $E_{00}$ is the excited-state
energy (~2.1 eV for Ru(bpy)₃²⁺ MLCT) and the excited-state reduction
potential is $E^*(A/A^-)$ = ground-state $E(A/A^-)$ + $E_{00}$. For
an amine with $E_{ox} \approx +0.8$ V vs SCE and Ru(bpy)₃²⁺ ground-
state $E_{red} \approx -1.33$ V vs SCE: excited-state acceptor
potential ≈ −1.33 + 2.1 = +0.77 V vs SCE, making ET from the amine
($E_{ox} = +0.8$) slightly endergonic ($\Delta G_{ET} \approx +0.03$
eV) — explaining why slightly stronger donors or higher-energy
excited states are needed; the Marcus inverted-region analysis of
D027 §8.3 then predicts the rate once $\Delta G_{ET}$ is fixed.

## 4. Photochemical reactions of carbonyl compounds

### 4.1 n→π* excitation and α-cleavage (Norrish Type I)

Carbonyl n→π* excitation promotes an electron from the oxygen lone
pair to the π* orbital, weakening the C=O bond and generating
biradical character at carbon. **α-Cleavage** (Norrish Type I) breaks
the Cα–C bond adjacent to carbonyl:
$$R_1R_2C=O \xrightarrow{h\nu} R_1\dot C=O + R_2\dot C=O \quad
\text{or} \quad R_1\dot C=O + \dot R_2$$
- Acyclic ketones: cleavage of weaker C–C bond; acyl + alkyl radicals;
  can decarbonylate (R–CO• → R• + CO) if acyl radical unstable.
- Cyclic ketones: ring opening to diradicals that can recombine,
  disproportionate, or be trapped.
- Quantum yields typically 0.1–0.5 for Type I (sub-unity due to
  competing ISC/fluorescence); gas phase higher.

### 4.2 γ-Hydrogen abstraction (Norrish Type II)

For γ-hydrogens available (1,4-H shift geometry):
$$R_1R_2C=O\text{–}(CH_2)_n\text{–}CH_3 \xrightarrow{h\nu}
\text{1,4-biradical} \to \text{cyclobutanol} + \text{alkene}$$
- Requires six-membered cyclic TS geometry (H abstraction through a
  1,5-H shift arrangement — actually a six-membered ring including
  O···H···Cγ).
- 1,4-biradical intermediates partition between cyclization
  (oxetane or cyclobutanol formation) and fragmentation (alkene +
  enol/keto).
- Intramolecular — no diffusion dependence; quantum yields can be high.
- Diagnostic: deuterium substitution at γ-position gives KIE ~2–5
  confirming H-transfer in rate-determining step.

### 4.3 Other carbonyl photoreactions

- **Paternò–Büchi reaction**: [2+2] cycloaddition of carbonyl with
  alkene → oxetane; proceeds via triplet nπ* carbonyl + alkene diradical;
  stereospecific (suprafacial addition preserves alkene geometry).
- **Benzophenone/acetone photoreduction**: H-abstraction from solvents
  (i-PrOH → pinacol) — classic triplet H-donor chemistry.
- **Norrish–Yang cyclization**: remote H-abstraction in tethered
  systems → medium/large ring formation (synthetic method).
- **Photo-Fries rearrangement**: aryl ester → o/p-hydroxy aryl ketone
  via radical pair in solvent cage; non-polar solvents favor ortho
  (cage recombination), polar favor para (escape + re-addition).
- **Di-π-methane rearrangement**: 1,4-diradical → cyclopropylmethane
  skeleton in 1,4-dienes.

### 4.4 α,β-Unsaturated carbonyls

- **E/Z isomerization** about C=C in enones.
- **oxa-di-π-methane rearrangement**.
- Sensitized vs direct photolysis pathways differ.

### 4.5 Mechanistic detail: Norrish and Paternò–Büchi step-by-step

**Norrish Type I — detailed sequence.** For an acyclic ketone
R¹R²C=O:

1. $h\nu$ promotes n→π* (or π→π* then internal conversion to nπ*):
   the carbonyl π bond is weakened and the oxygen carries radical
   character — the "oxyl" excited state.
2. The Cα–C bond cleaves homolytically from this excited state:
   $$\mathrm{R^1R^2C{=}O \,^1(n\pi^*) \to R^1\dot C{=}O + R^2\dot C{=}O}$$
   or, when one side is acyl and the other alkyl, $$\to
   \mathrm{R^1\dot C{=}O + \dot R^2}$$ after decarbonylation of an
   unstable acyl radical ($\mathrm{RCO^\bullet \to R^\bullet + CO}$).
3. The radical pair either recombines in the solvent cage (cage
   effect, §6) or escapes and undergoes H-abstraction, radical
   addition, or disproportionation — the product distribution is
   therefore *both* a primary photochemistry question (step 2) and a
   secondary radical-chemistry question (step 3).
4. Quantum yield Φ(Type I) is typically 0.1–0.5 because ISC, internal
   conversion, and fluorescence compete; it rises in the gas phase
   (no cage return) and falls in H-bond-donating solvents that
   stabilize the ground state.

For cyclic ketones (cyclohexanone), Type I opens the ring to a
1,n-diradical that can close to a different ring size, disproportionate,
or be trapped — the basis of ring-contraction photochemistry used in
synthesis (e.g., the historical synthesis routes to medium-ring
ketones via Norrish ring opening of cyclic ketones).

**Norrish Type II — the 1,5-hydrogen abstraction.** Requires a
γ-hydrogen and a geometry that places it within ~2.0–2.2 Å of the
carbonyl oxygen in a six-membered cyclic transition state:

1. n→π* excitation gives the diradical character described above.
2. Intramolecular H-abstraction: the carbonyl oxygen abstracts the
   γ-H through a six-membered TS, generating a **1,4-biradical**
   (ketyl radical at oxygen end, carbon radical at the γ-carbon).
3. The biradical partitions: (a) recombination → four-membered ring
   (oxetane) or, more commonly for ketones, cleavage to an olefin +
   enol that tautomerizes to a smaller ketone — the **Norrish Type II
   fragmentation**; (b) in tethered systems with remote H, the
   **Norrish–Yang cyclization** produces medium/large rings.
4. The six-membered TS geometry makes Type II extremely
   stereospecific: only γ-hydrogens in the correct conformation
   react — deuterium labeling at γ gives KIE ~2–5 confirming H
   transfer in the rate-limiting step.

**Paternò–Büchi — the oxetane-forming [2+2].** Carbonyl + alkene →
oxetane:

1. The carbonyl is excited to its triplet nπ* state — either directly
   (weak, low Φ) or, more commonly, by a **triplet sensitizer**
   (benzophenone, acetone, thioxanthone) that transfers triplet energy
   by Dexter mechanism (§3.5). Sensitization is essential because the
   carbonyl singlet nπ* decays too fast to be intercepted
   efficiently.
2. The triplet carbonyl adds to the alkene across the C=C, forming a
   **triplet 1,4-biradical** (or zwitterionic resonance form)
   intermediate.
3. Intersystem crossing to the singlet biradical, then ring closure
   → oxetane. The addition is **suprafacial on both partners**,
   preserving alkene geometry (cis-alkene → cis-disubstituted
   oxetane) — a stereospecific photochemical cycloaddition that
   complements the thermal ketene [2+2] (D027 §6.4).
4. Regioselectivity is predicted by FMO analysis of the triplet
   state: the carbonyl triplet behaves as a diradical with
   electrophilic carbon and nucleophilic oxygen character; electron-
   rich alkenes give one regiochemistry, electron-poor another.

## 5. Pericyclic photochemistry

Photochemical excitation changes orbital occupancy, inverting the
Woodward–Hoffmann selection rules (D027 §6.4):

- **Thermal** [4+2] Diels–Alder allowed; **photochemical** [2+2]
  cycloaddition allowed (suprafacial–suprafacial on excited state).
- **Thermal** conrotatory/disrotatory rules for electrocyclic reactions
  invert upon photoexcitation: e.g., hexatriene → cyclohexadiene is
  disrotatory thermally (6π, 4n+2) but conrotatory photochemically.
- **Cycloaddition regiochemistry**: photochemical [2+2] of enones with
  alkenes gives regioisomers predicted by FMO analysis of triplet
  state.
- **Sensitized photochemistry**: triplet sensitizers (benzophenone,
  acetone, thioxanthone) transfer triplet energy to substrates,
  enabling reactions inaccessible from singlet excited states.
- **Paternò–Büchi** is the archetypal triplet photochemical cycloaddition.

## 6. Radical chain photochemistry

- **Initiation**: photolysis of weak bonds (Cl–Cl, Br–Br, peroxides,
  azo compounds) produces radicals; quantum yield of initiation ≤ 1.
- **Propagation**: radical chain cycles; each photon can initiate a
  chain producing many product molecules → Φ ≫ 1.
- **Termination**: radical recombination/disproportionation; in gas
  phase wall termination; in solution cage recombination.
- Classic example: H₂ + Cl₂ → 2HCl, Φ ~10³–10⁶ (chain length);
  inhibited by O₂ (scavenges H•).
- **Photooxidation**: radical chain autoxidation of organic substrates
  (e.g., drying oils, polymers) initiated by light; involves peroxy
  radical propagation.
- **Photopolymerization**: radical chain addition of vinyl monomers;
  photoinitiators (benzoin ethers, acylphosphine oxides) generate
  radicals upon irradiation; used in coatings, adhesives, 3D printing
  (D037).

## 7. Excited-state complexes and special phenomena

- **Excimers**: excited-state dimers (e.g., pyrene excimer) — emission
  red-shifted and structureless vs monomer; formed when one molecule
  excited, encounters ground-state partner; diagnostic of molecular
  proximity/dynamics.
- **Exciplexes**: excited-state charge-transfer complexes (e.g.,
  anthracene–dimethylaniline); emit at intermediate wavelengths.
- **Charge-transfer complexes**: ground-state donor–acceptor complexes
  with new absorption bands (CT band).
- **Upconversion**: triplet–triplet annihilation (TTA) or triplet–
  fusion converts two low-energy photons to one high-energy photon;
  applied in bioimaging, solar cells.
- **Photochromism**: reversible light-induced isomerization changing
  absorption (e.g., spiropyrans, diarylethenes, azobenzenes); used in
  optical memory, lenses, textiles.
- **Photodynamic therapy (PDT)**: photosensitizer + light + O₂ →
  singlet oxygen (¹O₂) or radicals → cell death; clinical applications
  (D033).
- **Singlet oxygen**: O₂ + sensitizer triplet → ¹O₂ (¹Δg) via energy
  transfer; ¹O₂ lifetime ~3–4 µs in water, ~30–100 µs in organic
  solvents; reacts with electron-rich substrates (ene reaction,
  [4+2] with dienes); quantified by near-IR phosphorescence at
  ~1270 nm.
- **Photokinetic factor**: absorbed-light fraction $1-10^{-\varepsilon
  cl}$ controlling photochemical rate law.
- **Optically dilute/dense**: regimes where rate is first-order or
  zero-order in substrate concentration.
- **Photostationary state (PSS)**: steady composition under continuous
  irradiation for reversible photoisomerization.
- **Triplet sensitizer**: molecule transferring triplet energy to a
  substrate (benzophenone, thioxanthone); photochemical intermediates
  are biradicals, zwitterions, and exciplexes.
- **Kok cycle**: four-electron oxidation of water at the Mn₄CaO₅
  cluster of photosystem II.
- **Z-scheme**: two-light-driven electron transport chain of
  oxygenic photosynthesis (PSII → cyt b₆f → PSI).
- **Actinic flux**: spectrally resolved photon irradiance driving
  atmospheric photochemistry.
- **PAN (peroxyacetyl nitrate)**: photochemical smog product and
  reservoir for NOx.
- **Photo-oxidation cascade**: self-accelerating polymer degradation
  network where products become chromophores.
- **Turnover number per photon**: catalytic metric for photoredox —
  mol product per mol photons absorbed, distinct from chain Φ.

## 8. Radiation chemistry

### 8.1 Ionizing radiation interactions

- α particles (He²⁺, ~4–9 MeV), β particles (electrons, ~keV–MeV),
  γ/X-rays (photons, keV–MeV), neutrons, cosmic rays.
- Energy deposition creates ionization tracks: dense for α (short
  range, ~tens of µm in water), sparse for γ/β.
- Primary processes: ionization (M → M⁺ + e⁻), excitation (M → M*),
  dissociative ionization.
- **G-value**: molecules reacted per 100 eV absorbed:
  $G = \frac{\text{molecules reacted}}{\text{energy absorbed (eV)}}\times
  100$. For water radiolysis: $G(\cdot OH) \approx 2.8$ per 100 eV,
  $G(H_2) \approx 0.45$, $G(H_2O_2) \approx 0.7$ (approximate values;
  verify against standard tables). G-values quantify radiation chemical
  yield.

### 8.2 Water radiolysis

Primary species (~10⁻¹⁶ s): e⁻_aq, ·OH, H•, H₂•⁺, H₃O⁺.
Within ~10⁻¹³ s: e⁻_aq + H₂O → ·OH + H• + OH⁻ (spur reactions).
Within ~10⁻⁷ s: radical recombination → H₂, H₂O₂, H₂O.
Net: 2H₂O → H₂ + H₂O₂ (overall radiolysis stoichiometry).
Applications: radiation sterilization, food irradiation (D077),
radiation processing of polymers (D037), nuclear chemistry (D045).

### 8.3 Radiation effects on materials

- Polymers: chain scission vs crosslinking competition; G-values for
  scission/crosslinking determine utility (e.g., PTFE scission;
  polyethylene crosslinking for wire insulation).
- Electronic materials: displacement damage in semiconductors;
  radiation hardness for space applications.
- Biological systems: DNA damage (strand breaks, base lesions) —
  radiotherapy basis (D033), radiation protection (D085).

### 8.4 Worked example: G-values in water radiolysis

Water radiolysis yields (approximate; verify against standard tables):
$G(\cdot\mathrm{OH}) \approx 2.8$, $G(\mathrm{H_2}) \approx 0.45$,
$G(\mathrm{H_2O_2}) \approx 0.7$ molecules per 100 eV absorbed.

For a dose of 10 kGy = 10⁴ J kg⁻¹ = 10 J g⁻¹ delivered to liquid water:

Energy per gram in eV: $10\ \mathrm{J} \times 6.242\times10^{18}\
\mathrm{eV\,J^{-1}} = 6.24\times10^{19}$ eV g⁻¹ → number of "100 eV
packets": $6.24\times10^{17}$ g⁻¹.

- ·OH produced: $2.8 \times 6.24\times10^{17} = 1.75\times10^{18}$
  molecules g⁻¹ = **2.9 µmol g⁻¹**.
- H₂: $0.45 \times 6.24\times10^{17} \to$ **0.47 µmol g⁻¹**.
- H₂O₂: $0.70 \times 6.24\times10^{17} \to$ **0.73 µmol g⁻¹**.

These radical and molecular yields explain both the sterilizing power
of irradiation (·OH oxidizes biomolecules indiscriminately) and the
radiolytic degradation of dissolved organics in nuclear coolant water.
G-values are defined per 100 eV because they historically made these
estimates tractable; SI treatments often quote yields per gray (Gy⁻¹)
instead.

## 9. Experimental methods and actinometry

### 9.1 Light sources

- **Low-pressure Hg lamps**: 253.7 nm (main), 184.9 nm (ozone-generating);
  germicidal/photochemical workhorse.
- **Medium/high-pressure Hg lamps**: broad UV–vis output for synthesis.
- **Xe arc lamps**: solar simulator spectrum; photoreactors.
- **Lasers**: monochromatic, pulsed (ns–fs); flash photolysis, laser
  flash photolysis, ultrafast pump–probe.
- **LEDs**: wavelength-selective, now dominant for photoredox
  catalysis and photoreactors.

### 9.2 Detection

- **Steady-state photolysis**: product analysis vs irradiation time →
  quantum yield.
- **Flash photolysis**: ns laser pulse + time-resolved UV-Vis/IR
  absorption → transient intermediate kinetics (lifetime, spectra).
- **Time-resolved emission**: fluorescence/phosphorescence lifetimes
  (TCSPC — time-correlated single photon counting; streak cameras).
- **Transient absorption**: pump–probe with femtosecond resolution →
  excited-state dynamics, conical intersections (D055).
- **EPR**: detection of triplet states and radicals (zero-field
  splitting parameters).
- **NMR**: photo-CIDNP (chemically induced dynamic nuclear polarization)
  reveals radical pair intermediates and their spin dynamics.

### 9.3 Actinometry

- **Chemical actinometers**: ferrioxalate (Fe³⁺ → Fe²⁺, Φ known vs λ),
  uranyl oxalate, KI/KIO₃, benzophenone-benzhydrol; measure photolysis
  product → photon flux.
- **Physical actinometers**: calibrated photodiodes, thermopiles;
  traceable to NIST standards.
- **Actinometric calibration** essential for absolute quantum yields.

### 9.4 Photoreactors

- Immersion wells, annular reactors, microreactors, falling-film
  reactors; photon flux distribution modeled by radiation transport
  (Monte Carlo, two-flux models); scale-up challenges (light penetration
  ~ Beer–Lambert limits; high surface-area designs).

### 9.5 Photoreactor scale-up: a worked photon-balance estimate

For a batch photoreactor of volume $V$ irradiated by a lamp of photon
flux $I_0$ (ein s⁻¹) incident on window area $A$: the average
irradiance is $I_0/A$; for an optically dense solution the useful
photons are those absorbed, but only those reaching reactive volume
count. A common engineering approximation for a well-mixed reactor:

$$\text{photon utilization} = \frac{\int_V I_{abs}(\mathbf{r})\,dV}
{I_0} \le 1$$

with losses from reflection (~4% per air–glass interface at normal
incidence, more at angle), transmission through the back face, and
absorption by non-reactive species (solvent inner filter). A practical
figure of merit is the **space–time yield** (mol product per reactor
volume per time) normalized to incident photon flux — reactors are
compared by this metric, not by lamp power alone.

Worked estimate: a 1 L reactor, $I_0 = 1.0\times10^{-3}$ ein s⁻¹
(~38 W of 365 nm photons — a high-power LED array), optically dense
solution ($f_{abs} \approx 0.8$ after reflection/transmission losses),
Φ = 0.5:

$$v_P = \Phi \times f_{abs} \times I_0 = 0.5 \times 0.8 \times
10^{-3} = 4.0\times10^{-4}\ \mathrm{mol\,s^{-1}}$$

→ ~1.44 mol h⁻¹, or 1.44 M h⁻¹ for the 1 L reactor — a respectable
photochemical productivity, but note it requires ~38 W of *useful*
photons; a thermal process needing only heat would be far cheaper per
mole unless the photochemistry offers unique selectivity (the usual
justification). This is why industrial photochemistry succeeds mainly
where light provides selectivity unavailable thermally (photoresists,
vitamin D, some fine chemicals) rather than for bulk commodities.

## 10. Structure–property relationships in photochemistry

- **Chromophore**: structural unit absorbing light; conjugated π systems
  absorb at longer λ (bathochromic shift); auxochromes (–OH, –NH₂)
  enhance absorption.
- **Substitution effects**: electron-donating groups red-shift
  absorption (bathochromic) and often increase fluorescence; heavy
  atoms enhance ISC (quenches fluorescence, enhances phosphorescence).
- **Solvent effects**: polarity shifts n→π* vs π→π* ordering; rigid
  media suppress nonradiative decay (higher Φ_f, longer τ); hydrogen
  bonding shifts n→π* blue (H-bond stabilizes lone pair).
- **Aggregation**: H-aggregates (face-to-face) blue-shift absorption,
  weak emission; J-aggregates (head-to-tail) red-shift, superradiant
  emission — exploited in organic photovoltaics and sensors.
- **Conjugation length**: longer conjugation → smaller HOMO–LUMO gap →
  red-shifted absorption (design principle for dyes, OLEDs).

## 11. Applications

- **Vision**: retinal 11-cis → all-trans photoisomerization initiates
  visual signal transduction (D031); rhodopsin photochemistry.
- **Photosynthesis**: light harvesting → charge separation in reaction
  centers; photophysics of chlorophyll; artificial photosynthesis
  research (D074).
- **Photovoltaics**: dye-sensitized solar cells (Grätzel), organic
  photovoltaics, perovskite solar cells (D070, D074).
- **Photoredox catalysis**: excited-state electron transfer enables
  synthetic transformations (MacMillan, photoredox Nobel-adjacent work);
  widely used in organic synthesis.
- **Photolithography**: photoresist chemistry for semiconductor
  fabrication; EUV lithography for advanced nodes.
- **Synthesis**: photochemical routes to strained rings, regioselective
  cycloadditions, vitamin A/D synthesis historically.
- **Sensors**: fluorescent probes, molecular beacons, FRET biosensors
  (D035, D081).
- **Environmental**: photocatalytic degradation of pollutants
  (TiO₂, g-C₃N₄), atmospheric photochemistry (D043), water treatment.
- **Medicine**: photodynamic therapy, photochemical internalization,
  UV sterilization.
- **Art conservation**: light-induced degradation of dyes/pigments;
  UV damage to materials.

## 12. Photochemical reaction networks

Photochemical networks differ from thermal networks in one decisive
way: the network is *driven* — it requires a continuous photon flux
and collapses to dark equilibrium when the light is removed. The
network ODE of D027 §9.2 acquires a source term proportional to
absorbed intensity:

$$\frac{d[S_i]}{dt} = \sum_j \nu_{ij} k_j(T)\prod_l[S_l]^{|\nu_{lj}|}
+ \sum_m \nu_{im}\,\Phi_m\,I_{abs,m}(t)$$

where the last sum runs over photochemical steps whose rates are
controlled by photon absorption, not thermal activation. This makes
photochemical networks intrinsically **open** — a key point for the
oscillator and steady-state analyses of D026 §6.7 and D027 §9.7,
since sustained photochemical steady states are impossible in closed
dark systems.

### 12.1 Photosynthesis: the Z-scheme network

Photosynthesis is the largest photochemical reaction network on Earth
and the paradigm of biological energy transduction (D031, D032):

- **Light harvesting**: antenna complexes (light-harvesting complex II
  in plants; phycobilisomes in cyanobacteria/algae) absorb photons
  and funnel excitation energy by Förster-type energy transfer to the
  reaction centers — a molecular-scale version of the antenna effect.
- **Photosystem II (PSII)**: P680 reaction center. Photoexcitation
  P680* donates an electron to pheophytin → plastoquinone (QA, QB) →
  plastoquinone pool; the oxidized P680⁺ is re-reduced by the
  **oxygen-evolving complex** (Mn₄CaO₅ cluster), which oxidizes two
  water molecules in a four-electron Kok cycle:
  $$2\,\mathrm{H_2O} \to \mathrm{O_2} + 4\mathrm{H^+} + 4\mathrm{e^-}$$
  — all oxygen in atmospheric O₂ derives from water (proven by
  ¹⁸O/H₂¹⁸O isotopic labeling, a classic mechanism proof).
- **Electron transport chain**: plastoquinone → cytochrome b₆f →
  plastocyanin → **Photosystem I** (P700) → ferredoxin →
  ferredoxin–NADP⁺ reductase → NADPH. The Z-scheme name comes from
  the two light-driven oxidation steps (P680* and P700*) connected
  by a dark electron-transport chain — the two photochemical steps
  are separated in space and time, each requiring its own photon.
- **Chemiosmotic coupling**: electron flow pumps protons across the
  thylakoid membrane; the resulting ΔpH + Δψ drives ATP synthase
  (photophosphorylation). Overall:
  $$\mathrm{CO_2 + H_2O \xrightarrow{h\nu} [CH_2O] + O_2}$$
  with quantum yields for O₂ evolution ~0.05–0.15 mol O₂ per absorbed
  photon under field conditions (theoretical max ~0.125 for the
  8–10 photons per CO₂ fixed; actual values lower due to losses —
  flag as approximate/condition-dependent).
- **Why two photosystems**: one photon (~680 nm ≈ 176 kJ ein⁻¹)
  cannot simultaneously provide the ~1.23 V needed for water oxidation
  AND reduce NADP⁺ (E°' ≈ −0.32 V) — the energy gap forces a serial
  two-photon scheme, a thermodynamic necessity revealed by the
  redox potentials.

### 12.2 Atmospheric photochemical networks

The troposphere and stratosphere are giant open photochemical
reactors whose "reactor vessel" is the atmosphere itself (D043, D044):

**Tropospheric smog network** (Los Angeles-type):

1. Morning NO emissions: NO + O₃ → NO₂ + O₂ (NO titrates ozone).
2. NO₂ photolysis: NO₂ + hν (λ < ~420 nm) → NO + O(³P)
3. O(³P) + O₂ + M → O₃ + M — ozone is *made* photochemically, not
   emitted; its afternoon peak follows the NO₂ photolysis rate.
4. VOC oxidation by OH• (itself photochemically generated via
   O(¹D) + H₂O → 2OH• from O₃ photolysis at λ < 310 nm) produces
   peroxy radicals RO₂•, which convert NO → NO₂ *without* consuming
   O₃ — this is the key branch that lets ozone accumulate:
   $$\mathrm{RO_2^\bullet + NO \to RO + NO_2}$$
5. Net result: VOC + NOx + sunlight → O₃ + PAN + aldehydes — the
   smog network explains why ozone is a *secondary* pollutant.

**Stratospheric ozone network**: the Chapman mechanism of D027 §9.5
(O₃ photolysis → O(³P) → O₃ reformation; O + O₃ → 2O₂ net loss) plus
catalytic cycles (NOx, ClOx, BrOx, HOx) that destroy ozone without
being consumed — the catalytic-network motif applied at planetary
scale. The ClOx cycle is the canonical example:

- Cl• + O₃ → ClO• + O₂; ClO• + O• → Cl• + O₂ (or ClO• + ClO• →
  Cl₂O₂ → 2Cl• + O₂ via photolysis)

One Cl atom cycles ~10⁴–10⁵ times before being sequestered as HCl or
ClONO₂ — the same chain-length logic as §17.5 applied to the
stratosphere. The Montreal Protocol's success is a triumph of network
analysis: eliminating CFCs removed the *source* term for Cl•, letting
existing ClOx decay away.

### 12.3 Photoredox catalysis cycles

Photoredox catalysis (D027 §6.10.7, D019) is a *photochemical
catalytic cycle* — one of the few cases where a photochemical step is
genuinely catalytic rather than stoichiometric:

- **Catalyst excited state**: *Cat (e.g., [Ru(bpy)₃]²⁺ or Ir(ppy)₃)
  absorbs visible light → long-lived MLCT triplet (τ ~µs–ms).
- **Quenching**: the excited catalyst transfers an electron to/from a
  substrate, generating a radical ion or neutral radical; the
  oxidized/reduced catalyst is then turned over by a sacrificial or
  co-catalytic reductant/oxidant — closing the cycle.
- **Quantum yield**: Φ is typically 0.01–1 for photoredox (no chain
  amplification — each photon drives one catalytic turnover); the
  relevant metric is *turnover number* per photon absorbed, not chain
  length. This distinguishes photoredox from photochemical chain
  reactions (§6) where Φ ≫ 1.
- **Kinetic requirement**: $k_q[Q] \gg 1/\tau_0$ — the substrate must
  be present at sufficient concentration to quench the excited state
  before it decays; this is why photoredox reactions are run at
  0.05–0.2 M substrate and why triplet lifetimes (µs) matter more
  than singlet lifetimes (ns).
- **Network view**: a photoredox reaction is a *photochemical
  initiation + thermal propagation* hybrid — the photon creates a
  radical pair, the subsequent bond-forming steps are ordinary
  thermal chemistry (D027 mechanisms). This is why photoredox
  tolerates the same substrate scope as thermal radical chemistry.

### 12.4 Polymer and material photodegradation networks

Light-induced degradation of polymers is a photochemical *network*
problem (§6 introduced the radical chain aspect; the network view
adds structure):

- **Photo-oxidation network**: initiation (chromophore absorption →
  radical) → propagation (ROO• + RH → ROOH + R•; ROOH photolyzes →
  RO• + •OH; chain branching via ROOH → RO• + •OH) → termination.
  The network is a *self-accelerating* degradation: products
  (hydroperoxides, carbonyls) are themselves chromophores that
  absorb light and initiate further degradation — an autocatalytic
  photochemical network (the "photo-oxidation cascade").
- **Chain scission vs crosslinking**: the same radical intermediates
  can either break backbone bonds (scission, embrittlement) or form
  new C–C/C–O links (crosslinking, hardening) — the product
  distribution is a branching point in the network, controlled by
  polymer structure and oxygen availability.
- **Stabilization strategies**: UV absorbers (inner-filter: compete
  for photons), HALS (hindered amine light stabilizers — radical
  scavengers that terminate chains), and antioxidant packages are
  all *network interventions*: they remove initiation sources,
  shorten chain length, or block propagation steps. This is applied
  network control — the same logic as adding inhibitors to a
  combustion mechanism.
- **Relevance**: polymer weathering, art conservation (light damage
  to dyes/pigments), and the design of photostable materials all
  reduce to managing this network.

### 12.5 Photoisomerization cascades in biology and materials

Several biological and technological systems are *sequential*
photochemical networks — photoisomerization followed by thermal dark
reactions:

- **Vision**: 11-cis-retinal → all-trans-retinal (photoisomerization,
  ~200 fs) → thermal cascades through photorhodopsin, bathorhodopsin,
  metarhodopsin II → opsin + all-trans-retinal → regeneration via
  enzymatic 11-cis-retinal recycling (the visual cycle). The initial
  photoisomerization is the only light-driven step; everything after
  is thermal protein dynamics — a clean separation of photochemical
  and thermal steps.
- **Vitamin D synthesis**: 7-dehydrocholesterol → previtamin D₃
  (UVB photolysis, ring opening) → thermal [1,7]-H shift → vitamin D₃.
  The photochemical step creates a strained secosteroid that
  thermally rearranges — light triggers, heat completes.
- **Azobenzene photoswitching**: trans ⇌ cis isomerization drives
  molecular machines, photoresponsive polymers, and optogenetic
  actuators; the PSS ratio (§3.7) and thermal relaxation rate are the
  two parameters that set device performance.
- **Spiropyran/diarylethene photochromism**: reversible ring opening/
  closing changes conjugation and color — used in optical memory,
  lenses, and security inks. Diarylethenes are fatigue-resistant
  (thousands of cycles) because the open/closed forms are both
  thermally stable; spiropyrans rely on thermal back-reaction.

### 12.6 Network motifs unique to photochemistry

Photochemical networks exhibit motifs with no thermal counterpart:

- **Photo-initiated chains**: a photochemical step creates the radical
  that a thermal chain then amplifies — H₂ + Cl₂ (§6) is the extreme
  case (Φ ~10⁵–10⁶), but the motif generalizes: any photoinitiator +
  radical chain polymerization (§6) follows the same
  initiation-by-photon / propagation-by-thermal-steps pattern. The
  network structure is a *hybrid*: one photochemical edge feeds a
  thermal chain subgraph.
- **Photoinduced electron transfer (PET) quenching networks**: in
  fluorescent sensors and photoredox catalysis, the excited state is
  quenched by ET to a donor/acceptor; the resulting radical ion pair
  either separates (free ions → subsequent chemistry) or recombines
  (geminate recombination → wasted excitation). The cage-recombination
  probability is a network-level branching factor that determines
  whether a designed PET sensor actually signals — the same
  solvent-cage physics as §6 applied to charge rather than radicals.
- **Wavelength-selective networks**: because absorption is
  wavelength-dependent, different network edges activate at different
  wavelengths — the action spectrum (§3.2) is the network's "wiring
  diagram" made measurable. This is exploited in photolithography
  (photoresist chemistry: photoacid generators release acid only at
  the exposure wavelength, triggering acid-catalyzed deprotection —
  a two-component network where the photochemical step merely
  *generates the catalyst* for a thermal amplification step, giving
  the enormous effective quantum yields needed for semiconductor
  manufacturing).
- **Dark-reaction completion**: the recurring pattern that the
  photochemical step creates a high-energy intermediate (biradical,
  radical pair, strained isomer) and *thermal* chemistry then
  determines the products — Norrish, Paternò–Büchi, vision, vitamin
  D all follow this two-stage architecture. Network models must
  therefore couple photochemical rate laws (intensity-dependent,
  T-independent per §3.7) with thermal rate laws (Arrhenius,
  intensity-independent) — a mixed-dynamics ODE system that is
  stiff precisely because the two timescales differ by orders of
  magnitude.

### 12.7 Photopolymerization kinetics: the square-root law in practice

Free-radical photopolymerization follows the same steady-state
machinery as thermal FRP (§6), with initiation rate replaced by
photon absorption: $R_i = 2\phi I_{abs}$ (two radicals per absorbed
photon at unit efficiency). The propagation rate:

$$R_p = k_p[M]\left(\frac{2\phi I_{abs}}{2k_t}\right)^{1/2}
= k_p[M]\sqrt{\frac{\phi I_{abs}}{k_t}}$$

**Worked example** (illustrative values): MMA-like monomer,
$[M] = 8.0$ M, $k_p = 500$ M⁻¹ s⁻¹, $k_t = 1.0\times10^8$ M⁻¹ s⁻¹,
$\phi = 0.5$, absorbed intensity $I_{abs} = 1.0\times10^{-6}$
einstein L⁻¹ s⁻¹:

- $[R^\bullet]_{ss} = \sqrt{\phi I_{abs}/k_t} =
  \sqrt{0.5\times10^{-6}/10^8} = \sqrt{5\times10^{-15}} =
  7.1\times10^{-8}$ M.
- $R_p = 500 \times 8.0 \times 7.1\times10^{-8} = 2.8\times10^{-4}$
  M s⁻¹ → ~1.7% of monomer converted per minute — reasonable for a
  moderately intense photoinitiated cure.

**Intensity diagnostic**: $R_p \propto I^{1/2}$ — doubling the light
intensity raises the rate only $\sqrt{2} = 1.41$×, not 2×. This
square-root law is the experimental fingerprint of a radical-chain
photopolymerization (vs. step-growth or cationic photopolymerization,
which are first-order in I). Deviations diagnose mechanism: an exponent
near 1 indicates termination dominated by primary radicals or
photoinitiator depletion; exponents above 1 signal chain branching or
intensity-dependent termination (D037 for polymerization engineering).

### 12.8 The reciprocity law (Bunsen–Roscoe) and where it fails

The Bunsen–Roscoe law states that photochemical effect depends on
**exposure** $H = I \times t$, not on intensity and time separately —
for a simple photochemical reaction $\Phi$ constant, the product
formed is $n = \Phi H/(N_A h\nu)$-type bookkeeping independent of how
the dose is delivered.

**Worked check**: suppose a photoresist requires exposure
$H_{crit} = 2.0$ J cm⁻² to reach gel point.

- At 1.0 mW cm⁻²: $t = 2.0/0.001 = 2000$ s (~33 min).
- At 10 mW cm⁻²: $t = 200$ s.
- At 0.1 mW cm⁻²: $t = 20,000$ s (~5.6 h).

The law fails at both extremes:

- **High intensity**: at very high I the excited-state population
  saturates (all molecules already excited — ground-state depletion)
  or secondary photolysis of product competes; the response becomes
  sub-linear in I and reciprocity (constant Φ) breaks down — relevant
  to laser flash photolysis vs lamp photochemistry (§9.1).
- **Low intensity / long time**: thermal (dark) reactions accumulate.
  Quantitatively, reciprocity holds only while the photochemical rate
  exceeds the dark rate: $r_{photo} = \phi I_{abs}$ vs
  $r_{dark} = k_{dark}[S]$. When $I_{abs}$ drops below
  $k_{dark}[S]/\phi$, dark chemistry contributes an increasing
  fraction of product — the exposure-response curve bends. This is why
  archival photochemistry standards specify *both* wavelength and
  minimum intensity, and why "reciprocity failure" is a named,
  measurable phenomenon in photographic and radiographic physics.

### 12.9 Radiolysis dose arithmetic: G-values to radical concentrations

Radiation chemical yield is expressed as the **G-value**: molecules
produced per 100 eV absorbed. For water radiolysis (§8.2):
$G(\mathrm{\cdot OH}) \approx 2.8$, $G(\mathrm{H_2O_2}) \approx 0.7$,
$G(\mathrm{H_2}) \approx 0.45$ per 100 eV (literature values,
approximate).

**Worked example — electron-beam sterilization dose check.** Absorbed
dose $D = 25$ kGy $= 2.5\times10^4$ J kg⁻¹. For water (ρ ≈ 1 kg L⁻¹),
energy deposited per liter = 25 J L⁻¹? — per kg: 25,000 J kg⁻¹ →
per liter ≈ 25,000 J (ρ = 1 kg/L).

- Photons per 100 eV = $100 \times 1.602\times10^{-19} = 1.602
  \times10^{-17}$ J.
- •OH yield per joule: $2.8/1.602\times10^{-17} = 1.75\times10^{17}$
  molecules J⁻¹ = $2.9\times10^{-7}$ mol J⁻¹ = **0.29 µmol J⁻¹**.
- At 25 kGy: •OH concentration if all survived $= 0.29\ \mu\mathrm{mol}
  \times 2.5\times10^4 = 7.3$ mmol L⁻¹ — millimolar radical fluxes,
  which is why radiation sterilization is effective: every biomolecule
  in the target sees thousands of radical encounters.
- H₂O₂ yield: $0.7/2.8 \times 7.3 = 1.8$ mmol L⁻¹ — persistent
  oxidative damage product, relevant to radiation chemistry of
  materials and to why irradiated aqueous systems remain reactive
  long after the beam stops (secondary chemistry outlives the
  primary radiolysis by orders of magnitude; §8.2–8.3).

### 12.10 Förster resonance energy transfer: distance as the measurable

FRET efficiency depends on donor–acceptor separation as $E =
1/(1 + (r/R_0)^6)$ — the sixth-power law that makes FRET a molecular
ruler over 2–10 nm.

**Worked example.** A well-matched pair with $R_0 = 5.2$ nm
(overlap integral, quantum yield, and refractive index folded in; §7
and D055 §photophysics for the full $R_0$ formula), κ² = 2/3:

- $r = 3.0$ nm: $E = 1/(1 + (3.0/5.2)^6) = 1/(1 + 0.037) = 0.964$
- $r = 5.0$ nm: $E = 1/(1 + (5.0/5.2)^6) = 1/(1 + 0.80) = 0.56$
- $r = 7.0$ nm: $E = 1/(1 + (7.0/5.2)^6) = 1/(1 + 6.02) = 0.14$

The transfer rate $k_{ET} = \tau_D^{-1}(R_0/r)^6$ with donor lifetime
$\tau_D = 4.0$ ns: at $r = R_0$, $k_{ET} = 2.5\times10^8$ s⁻¹ —
competition with the donor's own decay gives the observed shortened
lifetime $\tau_{DA} = \tau_D/(1 + (R_0/r)^6)$: at $r = 0.8R_0$,
$\tau_{DA} = 4.0/(1 + 3.81) = 0.83$ ns. A separation change of just
2 nm — from $r = 5.0$ to $3.0$ nm — moves E from 56% to 96%, and the
acceptor/donor fluorescence ratio shifts measurably. This extreme
distance sensitivity (sixth power) is why FRET reports protein
conformational changes, binding events, and membrane topology that are
invisible to diffraction (§7, D083 structural biology).

### 12.11 Singlet oxygen: generation yield vs trapping yield

Type-II photosensitized oxidation proceeds in two kinetically distinct
stages, and confusing their yields is a common error:

1. **Generation**: sensitizer triplet transfers energy to ground-state
   O₂ (³Σg⁻) producing singlet oxygen ¹O₂ (¹Δg): rate
   $= \Phi_\Delta \times$ (photon absorption rate). For a good
   sensitizer $\Phi_\Delta \approx 0.5$–0.9 (methylene blue ≈ 0.5,
   rose bengal ≈ 0.8 — literature values, approximate).
2. **Trapping**: ¹O₂ either reacts with substrate S
   ($k_q[\mathrm{S}]$) or decays to ground-state O₂
   ($k_d = 1/\tau_\Delta$). In H₂O, $\tau_\Delta \approx 3.5\ \mu$s →
   $k_d \approx 2.9\times10^5$ s⁻¹; in D₂O, $\tau_\Delta \approx
   30\ \mu$s → $k_d \approx 3.3\times10^4$ s⁻¹. Substrate quenching
   rate constants are typically $k_q \sim 10^8$–$10^9$ M⁻¹ s⁻¹.

**Worked example**: $[S] = 10\ \mu$M $= 10^{-5}$ M, $k_q = 5\times
10^8$ M⁻¹ s⁻¹ → $k_q[S] = 5\times10^3$ s⁻¹.

- In H₂O: trapped fraction $= 5\times10^3/(2.9\times10^5 +
  5\times10^3) = 1.7\%$ — 98% of the expensive ¹O₂ is wasted as
  heat/ground-state O₂.
- In D₂O: $5\times10^3/(3.3\times10^4 + 5\times10^3) = 13\%$.
- At $[S] = 100\ \mu$M in D₂O: $5\times10^4/(3.3\times10^4 +
  5\times10^4) = 60\%$.

Two practical consequences: (i) the *observed* oxidation quantum yield
is $\Phi_{ox} = \Phi_\Delta \times$ trapped fraction — typically
0.01–0.5, far below the generation yield, which is why singlet-oxygen
reactions are inefficient in water and why photosensitized oxidations
are run in deuterated solvents or at high substrate loading;
(ii) the solvent-isotope effect on ¹O₂ lifetime is a quantitative
probe of the mechanism — a reaction accelerated in D₂O is reporting
¹O₂ involvement (the same logic as KIEs in D026 §17.17, applied to
excited-state chemistry).

### 12.12 Actinometry in practice: the ferrioxalate actinometer

Chemical actinometry (§9.3) converts absorbed photon flux into a
measureable chemical change. The ferrioxalate actinometer is the
workhorse for UV/blue actinometry:

$$\mathrm{[Fe(C_2O_4)_3]^{3-} + h\nu \rightarrow Fe^{2+} + CO_2
+ \cdot C_2O_4^-}$$

The quantum yield for Fe²⁺ formation is well characterized and
wavelength-dependent: $\Phi \approx 1.25$ at 254 nm, ≈ 1.11 at 313 nm,
≈ 0.9 near 400 nm (literature values, approximate — always check the
tabulated spectrum for your exact conditions).

**Worked example.** Irradiate 3.0 mL of 0.006 M ferrioxalate; after
exposure, complex Fe²⁺ with 1,10-phenanthroline and measure
$A_{510} = 0.450$ in a 1.00 cm cell with $\varepsilon_{510} =
11{,}100$ M⁻¹ cm⁻¹:

- $[\mathrm{Fe^{2+}}] = 0.450/11100 = 4.05\times10^{-5}$ M →
  moles Fe²⁺ $= 4.05\times10^{-5} \times 3.0\times10^{-3} =
  1.22\times10^{-7}$ mol.
- At 366 nm, take $\Phi \approx 1.0$: photons absorbed
  $= 1.22\times10^{-7}$ einstein.
- If the exposure time was 60 s and the illuminated volume absorbed
  fraction $f = 0.80$ of incident light, incident photon flux
  $= 1.22\times10^{-7}/(0.80 \times 60) = 2.5\times10^{-9}$
  einstein s⁻¹ → incident intensity at 366 nm
  $= 2.5\times10^{-9} \times 3.27\times10^5$ J einstein⁻¹ $=
  8.2\times10^{-4}$ W — a sub-mW lamp output, easily within the
  actinometer's linear range.

The actinometer is the photon-flux *standard* against which all
quantum-yield measurements (§3.2, §3.6) are calibrated: measure
chemical change, divide by tabulated Φ, obtain einsteins absorbed —
the same "measure the product to count the photons" logic as §3.2,
made absolute by a trusted chemical dosimeter.

### 12.13 Photon bookkeeping in a photoreactor: the inner-filter correction

Only absorbed photons drive photochemistry (§3.2, Stark–Einstein). The
fraction of incident light absorbed by a solution follows the
Beer–Lambert law:

$$f_{abs} = 1 - 10^{-A}$$

**Worked example.** A photoreactor with a 1 cm path length, dye
extinction giving $A = 0.5$: $f_{abs} = 1 - 10^{-0.5} = 0.68$ — 32%
of photons pass through unabsorbed (wasted). Doubling path length to
2 cm gives $A = 1.0$ → $f_{abs} = 0.90$; at 5 cm, $A = 2.5$ →
$f_{abs} = 0.997$.

This drives photoreactor design (§9.4–9.5): (i) concentrated dye or
longer path lengths capture more photons but concentrate heat and
product gradients; (ii) at high conversion, product or intermediate
absorption (inner filter) steals photons from the reactant — the
*effective* quantum yield falls with conversion even if the intrinsic
Φ is constant; (iii) in flow photoreactors the optical path is fixed
by channel depth (~0.5–2 mm), so designers tune dye concentration to
put $A \approx 1$–2 across the channel — the sweet spot where ~90–99%
of photons are absorbed without excessive screening of the back half
of the channel. The photon balance $I_{abs} = I_0(1 - 10^{-A})$ is
the first line of every photochemical process calculation — everything
downstream (quantum yield, space–time yield, energy cost per kg
product) scales with it.

### 12.14 Worked: photolysis rate of a dilute substrate

For a photochemically reacting solute, the pseudo-first-order rate
constant follows from photon bookkeeping: each molecule absorbs photons
at rate $I_{abs}/(N_A h\nu [S])$-type flux per molecule; multiplying
by quantum yield Φ gives the reaction probability per unit time.

**Worked example** (illustrative): solution with $[S] = 1.0\times
10^{-3}$ M, absorbed intensity $I_{abs} = 1.0\times10^{-8}$
einstein L⁻¹ s⁻¹, Φ = 0.10:

- Photon absorption rate per liter: $10^{-8}$ mol photons s⁻¹ =
  $6.0\times10^{15}$ photons s⁻¹.
- Substrate molecules per liter: $10^{-3} \times 6.022\times10^{23}
  = 6.0\times10^{20}$.
- Absorptions per molecule per second: $6.0\times10^{15}/6.0
  \times10^{20} = 1.0\times10^{-5}$ s⁻¹.
- Effective first-order photolysis constant: $k_{photo} = \Phi \times
  1.0\times10^{-5} = 1.0\times10^{-6}$ s⁻¹ → half-life
  $= \ln2/10^{-6} = 6.9\times10^5$ s ≈ **8 days**.

Contrast: a thermal reaction with $E_a = 100$ kJ mol⁻¹ at 298 K has
$k \sim 10^{-10}$–$10^{-12}$ s⁻¹ (weeks–years), while at 400 K it is
$\sim10^{-4}$ s⁻¹ (hours) — photochemistry accesses reactivity that
thermal chemistry cannot reach at ambient temperature *without* heat,
but at the cost of needing photons continuously: the rate scales with
lamp power, not with an Arrhenius temperature. This intensity-vs-
temperature trade-off is the practical reason photochemistry is chosen
for temperature-sensitive substrates (D049 green chemistry,
pharmaceutical photochemistry) — and why scale-up is photon-limited,
not heat-limited (§9.5).

### 12.15 The solvent cage: geminate recombination and effective quantum yield

Photoexcitation often produces a geminate radical pair *inside the
solvent cage* (§7): the two radicals either recombine (wasting the
excitation) or diffuse apart (escape → free radicals → chemistry).
The cage-escape probability $f_{esc}$ typically lies in the range
~0.1–0.5 for small radicals in normal solvents.

**Worked example.** A photoinitiator with intrinsic dissociation
quantum yield $\Phi_{diss} = 0.60$ and cage-escape probability
$f_{esc} = 0.30$ produces *free* radicals at effective yield
$\Phi_{free} = 0.60 \times 0.30 = 0.18$ per absorbed photon — the
remaining 70% of dissociations recombine inside the cage to starting
material. Downstream, the chain-reaction quantum yield (§3.2) inherits
this penalty multiplicatively: a chain with propagation/termination
ratio giving intrinsic amplification $\nu = 10^4$ delivers only
$\Phi_{chain} \approx 0.18 \times 10^4 = 1.8\times10^3$ — still large,
but three times smaller than a cage-free estimate would predict.

This is why solvent viscosity and cage effects matter quantitatively:
higher viscosity (glycerol, polymer matrices) lowers $f_{esc}$ and
suppresses photoinitiation — exploited deliberately in photopolymer
formulations where through-cure vs surface-cure balance depends on
radical escape; and why fluorescence (no bond breaking, no cage
issue) can have Φ near unity while radical photochemistry rarely
exceeds ~0.5 (§3.6 worked examples are the same bookkeeping applied
to quenching rather than recombination).

## 13. Safety

- **UV radiation**: skin/eye damage, photokeratitis, erythema; ozone
  generation by <240 nm lamps; use shielding, interlocks, appropriate
  PPE.
- **Laser safety**: classification (Class 1–4); eye hazard from
  collimated beams; interlocked enclosures for Class 4.
- **Photochemical hazards**: some photoproducts more toxic than
  reactants (e.g., photodegradation of certain drugs → toxic
  metabolites); peroxide formation in photolyzed ether solvents.
- **Radiation safety**: ionizing sources require licensing, shielding
  (Pb, concrete), dosimetry; sealed sources; never handle unsealed
  radioactive material without authorization (D045, D093).
- **Ozone**: generated by UV <240 nm and by laser ablation; respiratory
  hazard; ventilation required.
- **Light-sensitive chemicals**: store in amber bottles, wrapped in
  foil; many reagents degrade on light exposure.

## 14. Frontier research

- **Attosecond photochemistry**: observing electron motion during
  photochemical events; conical intersection dynamics.
- **Single-molecule photochemistry**: photon antibunching, quantum
  jumps, single-photon sources.
- **Machine learning for photochemistry**: predicting excited-state
  properties, spectra, reaction outcomes.
- **Photocatalytic CO₂ reduction and N₂ fixation**: solar fuels;
  still low efficiency but rapidly improving.
- **Organic photovoltaics/perovskites**: approaching or exceeding
  commercial viability; stability challenges.
- **Quantum light–matter interfaces**: cavity-modified photochemistry
  (polariton chemistry), strong coupling effects on reaction rates —
  emerging field (preliminary/speculative for practical applications).
- **X-ray photochemistry**: site-specific chemistry at core-level
  absorption edges using XFELs.

## 15. Cross-disciplinary connections

- **D026**: excited-state decay rates and photochemical kinetics.
- **D027**: photochemical mechanisms (Norrish, pericyclic).
- **D010/D088**: spectroscopy of excited states (UV-Vis, fluorescence).
- **D031/D032**: photobiology, vision, photodynamic therapy.
- **D043**: atmospheric photochemistry (ozone, smog).
- **D055**: ultrafast spectroscopy and photophysics.
- **D070/D074**: photovoltaics, solar fuels, photocatalysis.
- **D096**: mechanochemistry vs photochemistry as stimuli.
- **D045**: radiation chemistry in nuclear context.
- **D005**: excited-state acid–base (photoacids, photobases).

## 16. Glossary (selected)

- **Chromophore**: light-absorbing structural unit.
- **Quantum yield** Φ: molecules reacted per photon absorbed.
- **Einstein (ein)**: one mole of photons.
- **Jablonski diagram**: map of photophysical pathways.
- **Singlet/triplet**: spin-paired/unpaired excited states (multiplicity 1/3).
- **Fluorescence**: spin-allowed S₁→S₀ emission (~ns).
- **Phosphorescence**: spin-forbidden T₁→S₀ emission (~ms–s).
- **ISC**: intersystem crossing S₁→T₁.
- **Kasha's rule**: emission from lowest excited state regardless of excitation wavelength.
- **Selection rules**: symmetry/spin constraints on transitions.
- **n→π*, π→π***: lone-pair→antibonding and π→π* transitions.
- **Heavy-atom effect**: enhanced ISC by heavy atoms.
- **Stern–Volmer**: quenching relation $I_0/I = 1 + k_q\tau_0[Q]$.
- **Förster/Dexter**: dipole–dipole vs exchange energy transfer.
- **Excimer/exciplex**: excited-state dimer/complex.
- **Singlet oxygen** ¹O₂: excited O₂, strong oxidant.
- **Actinometer**: device measuring photon flux.
- **G-value**: molecules per 100 eV absorbed (radiation chemistry).
- **Photoredox catalysis**: excited-state electron-transfer catalysis.
- **Norrish Type I/II**: α-cleavage vs γ-H-abstraction of carbonyls.
- **Paternò–Büchi**: photochemical [2+2] → oxetane.
- **Photochromism**: reversible light-induced color change.

## 17. Major equations summary

1. Photon energy: $E = hc/\lambda = N_Ahc/\lambda \approx 119627/\lambda_{nm}$ kJ mol⁻¹
2. Beer–Lambert absorbed fraction: $I_{abs}/I_0 = 1 - 10^{-\varepsilon cl}$
3. Quantum yield: $\Phi = n_{reacted}/n_{photons\,absorbed}$
4. Stern–Einstein: primary process, 1 photon → 1 molecule
5. Fluorescence quantum yield: $\Phi_f = k_f/(k_f+k_{IC}+k_{ISC}+k_q[Q]+\cdots)$
6. Stern–Volmer: $I_0/I = \tau_0/\tau = 1 + k_q\tau_0[Q]$
7. Kasha's rule: emission from S₁/T₁ regardless of λ_ex
8. Förster rate: $k_{ET} \propto \kappa^2\Phi_D J/R^6$; $R_0$ critical distance
9. Rehm–Weller: $\Delta G_{ET} = E_{ox}(D) - E_{red}(A) - E_{00} + C$ (approximate)
10. Norrish Type I: Cα–C bond cleavage from nπ* state
11. Norrish Type II: 1,5-H abstraction → 1,4-biradical → ring/fragment
12. G-value: $G = (\text{molecules reacted}/\text{energy absorbed in eV})\times 100$
13. Water radiolysis: 2H₂O → H₂ + H₂O₂ (overall)
14. Singlet oxygen: energy ~94 kJ mol⁻¹ above O₂ triplet ground state (¹Δg; verify value)
15. Photokinetic rate: $v_P = \Phi I_0(1-10^{-\varepsilon c l})$;
    dilute → first order in [A] and $I_0$; dense → $\Phi I_0$
16. Photostationary state: $k_{A\to B}[A]_{PSS} = k_{B\to A}[B]_{PSS}$
17. Actinometric flux: $I_0 = n_{product}/(\Phi_{act}\,t)$ in ein s⁻¹
18. Photosynthetic stoichiometry: $\mathrm{CO_2 + H_2O \to [CH_2O] +
    O_2}$; ~8–10 photons per CO₂ fixed (theoretical; actual quantum
    yield lower)
19. Photoredox quenching criterion: $k_q[Q] \gg 1/\tau_0$ for efficient
    excited-state capture

## 18. Bibliography (canonical sources)

- Turro, N. J.; Modern Molecular Photochemistry (University Science
  Books, 1991) — the standard text.
- Gilbert, J. C.; Baggott, J. E. *Essentials of Molecular Photochemistry*
  (Blackwell, 1991).
- Klärner, F. G.; Turro, N. J. reviews on organic photochemistry.
- Zewail, A. H. *Femtochemistry* and ultrafast spectroscopy reviews.
- Calvert, J. G.; Pitts, J. N. *Photochemistry* (classic).
- Wayne, C. E.; Wayne, R. P. *Light, Chemistry and the Environment*
  (atmospheric photochemistry).
- IUPAC Gold Book definitions for photochemical terms.
- Bassani, D. M. reviews on photoredox catalysis.

(Citation details to be verified by bibliography agent AC.)
