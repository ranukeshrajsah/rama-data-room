---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D44
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 44
domain_title: "Atomic, Molecular and Optical Experimental Physics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~4,000 (this installment; cumulative count maintained in"
---
# PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D44
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          44
DOMAIN TITLE:           Atomic, Molecular and Optical Experimental Physics
DOCUMENT TYPE:          Treatise (installment series — FINAL)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~4,000 (this installment; cumulative count maintained in
                        00_metadata.json — wc -w)
COMPLETION STATUS:      PROSE-COMPLETE — Installment 12 of 12 (final); all 15
                        parts written; independent audit pending per
                        standards/S4 (AUDIT_PROMPT.md)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: All prior parts — Parts 1–13 complete (scope, history,
                        concepts, mathematics, equations, frameworks,
                        phenomena, apparatus, applications, advanced topics,
                        comparative analysis, open problems, reference archive)
PRIMARY SUBJECTS:       Part 14 — Critical Scientific Synthesis (§§14.1–14.6:
                        achievements, conceptual and mathematical limitations,
                        historical transformations, interdisciplinary
                        relationships, future development); Part 15 — Research
                        Bibliography & Source Archive (§§15.1–15.2: annotated
                        tiered bibliography, source-archive notes, citation
                        audit, cutoff record)
RELATED DOMAINS:        PHYS-D04, D15, D18, D19, D20, D24, D25, D26, D27, D40,
                        D41, D45 (boundary and handoff domains per Part 11)
MATHEMATICAL REQUIREMENTS: Synthesis-level arithmetic only — precision
                        improvement factors, scaling-law comparisons, and
                        uncertainty-budget interpretation
EXPERIMENTAL REQUIREMENTS: Consolidation of apparatus performance envelopes
                        documented in Parts 8–10
PRIMARY SOURCES:        [D44-B1–B53] (primary/historical), [D44-B71–B99]
                        (reviews, metrology, gap-fill)
SECONDARY SOURCES:      [D44-B54–B70] (textbooks), [D44-B88–B90] (SI standards)
KNOWN LIMITATIONS:      Carried flags unchanged: entanglement-enhanced
                        metrology Level D; quantum repeaters Level D;
                        photon-mass limits Level D; ²²⁹Th nuclear clock
                        C/D; Majorana characterization, fermionic FQH, space
                        combs, macroscopic superpositions Level D; Efimov
                        non-identical C; Mott U/J B; Bertsch ξ B/C;
                        Schawlow–Townes prefactor B; anomalous ion heating B.
                        Word count cumulative ~82k vs 75k target — over target
                        is acceptable per directive (no inflation; all words
                        substantive)
NEXT INSTALLMENT:       NONE — series complete. Next stage: independent audit
                        per standards/STANDARDS_ADDENDUM.md S4 →
                        audit/PHYS-D44_AUDIT.md
```

**Installment:** 12 (FINAL) · **Parts covered:** Parts 14–15 (§§14.1–15.2; **all 15 parts now complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

**Installment mapping note:** the original TOC installment table assigned Parts 13–15 to Inst-12. Part 13 (reference archive) was pulled forward into Installment 11 (documented deviation); this installment therefore covers Parts 14–15 only and is larger than the Part-14/15 allocation (~2,250 w) but within the ~5,000 w final-installment envelope. The reconciliation is recorded in `plan/TOC_AND_ALLOCATION.md` under ACTUAL MAPPING.

---

# PART 14 — CRITICAL SCIENTIFIC SYNTHESIS

Part 14 closes the treatise's argument. Parts 1–13 built and documented the discipline; this part evaluates what it has actually achieved, where its foundations are solid, where they are provisional, how it transformed physics itself, what it gives to and receives from neighboring sciences, and where it is likely to go. Throughout, the separation between scientific conclusion and philosophical interpretation is maintained: this treatise documents what the apparatus measures and with what uncertainty; it does not adjudicate interpretations of quantum mechanics (Level A for the boundary assignment; interpretational questions → PHYS-D25).

## 14.1 What AMO experimental physics has achieved

Three intertwined revolutions define the discipline's achievement record, each traceable to a specific apparatus class developed in Parts 6–8.

**The coherence revolution.** The maser (1954; [D44-B10]) and laser (1960; [D44-B11], [D44-B12], [D44-B13]) converted light from an incoherent superposition of atomic emitters into a phase-coherent wave whose frequency could be defined, stabilized, and compared. The consequences propagated through every subsequent advance: laser cooling required coherent, narrowband, frequency-tunable light; optical pumping (1962 review; [D44-B9]) required polarization control at the level of optical selection rules; and the frequency comb (self-referenced operation demonstrated 1999–2002; [D44-B30], [D44-B71]) converted optical frequencies into countable RF cycles, collapsing the optical-to-microwave measurement gap that had limited spectroscopy for a century (Level A; src: the cited experiments and reviews).

**The coldness revolution.** Zeeman slowing (1982; [D44-B16]), optical molasses (1985; [D44-B17]), and the magneto-optical trap (1987; [D44-B18]) demonstrated that radiation pressure could be engineered into a dissipative force colder than Doppler theory predicted — a discrepancy resolved by Sisyphus/sub-Doppler mechanisms developed in §7.3 (Level A). Within a decade this produced Bose–Einstein condensation in dilute gases (1995–1996; [D44-B19], [D44-B20], Nobel 2001), degenerate Fermi gases (1999; [D44-B21]), optical-lattice Mott insulators (2002; [D44-B22]), and the entire ultracold-matter program of Parts 7–10. The discipline did not merely observe quantum phenomena; it created systems whose Hamiltonians could be specified, tuned, and benchmarked.

**The quantum-engineering revolution.** Trapped-ion logic (first two-ion gate 1995; [D44-B25]; nine-qubit gate set at 99.9% fidelity 2018; [D44-B48]) and neutral-atom tweezer arrays (defect-free assembly 2016; [D44-B46]; Rydberg-mediated entanglement at scale; [D44-B47]) moved AMO physics from measurement to programmable quantum hardware. In parallel, optical clocks improved from the 17th-decimal comparisons of 2008 ([D44-B39]) to sub-10⁻¹⁸ fractional uncertainties across multiple species (Level A; [D44-B72], [D44-B73], [D44-B90]), and single-photon detection reached ~95% efficiency with picosecond timing ([D44-B80]). The composite achievement is quantified in Figure D44-14.1: across five decades, laser linewidth improved by ~10 orders of magnitude, clock instability by ~8, and quantum-gate fidelity crossed the error-correction threshold for one platform (Level A; src: [D44-B54]–[D44-B60], [D44-B72], [D44-B80], [D44-B88]).

What unifies these is a methodological achievement rather than any single result: AMO experimental physics became the discipline where *quantum mechanics is not assumed but operated* — every state preparation, every interferometer phase, every clock tick is a controlled instance of the theory under test (Level A; editorial assessment, consistent with §11.3).

## 14.2 Conceptual limitations: where classical intuition fails

**Where the apparatus leaves interpretation open.** The experiments of Part 7 demonstrate entanglement, interference, and measurement back-action with no classical counterpart — Bell-test violations including the 2015 loophole-free experiments ([D44-B26]–[D44-B29]) rule out local realism as a complete description. But the apparatus cannot decide *why*: the same data are consistent with every interpretation in PHYS-D25's catalog (Copenhagen, many-worlds, Bohmian, QBism, collapse models). D44's honest position is the one taken in §7.8 and §11.3 — the discipline measures correlations and bounds, and flags interpretation as out of scope (Level A for the boundary; Level D for any claim that an experiment "proves" an interpretation).

**Where quantum advantage remains theoretical at scale.** The gap between demonstrated and promised quantum advantage is itself a conceptual finding: the standard quantum limit 1/√N is beaten only by states whose entanglement decoheres on the timescale of the measurement (§12.2; Worked Example D44-12.2). Spin squeezing of 10–20 dB is demonstrated (Level B; [D44-B76]); Heisenberg-limited operation at the atom numbers and interrogation times relevant to clocks and gravitational-wave detection is not (Level D; carried flag). Similarly, macroscopic superpositions — superpositions of states differing by ~10¹⁰–10²³ in mass or action — remain unobserved; optomechanical and levitated-particle proposals are Level D ([D44-B66], [D44-B75], §12.6). The discipline's precision has exposed, rather than closed, the measurement problem's quantitative content.

**Where the quantum/classical boundary is operational, not fundamental.** Every apparatus in Part 8 has a classical description that is *excellent* — Maxwell's equations for the laser field, Newtonian mechanics for the ion's secular motion to leading order — and a quantum description that is *necessary*. The boundary is drawn by where ħ enters measurably (photon shot noise, zero-point motion, tunneling), not by where the classical model fails catastrophically. This operational character is a strength for engineering and a limitation for foundations: AMO experiments constrain interpretations through statistics and loophole closure, but they do not identify a physical collapse mechanism (Level B for the assessment; collapse-model bounds from matter-wave interferometry are Level B, proposals Level D).

## 14.3 Mathematical limitations: approximations and their domains

Every quantitative result in this treatise rests on approximations whose domains of validity are as important as the results themselves. The principal set, cataloged in Part 4–5 and flagged where relevant:

- **Two-level and rotating-wave approximations** (§5.x, §8.x): valid for detunings and couplings small vs. optical frequencies; break down in ultrastrong-coupling circuit QED and near-degenerate manifolds — flagged where used.
- **Harmonic-trap and Lamb-Dicke approximations** (§8.10, §8.12, §9.x): valid for motional amplitudes ≪ trap wavelength; anomalous heating and micromotion place real limits on ion-trap coherence — the anomalous-heating mechanism remains Level B (carried flag).
- **Contact-interaction and mean-field approximations** for ultracold gases (§7.5–§7.7): the Mott-insulator U/J ratio is Level B theory meeting Level A measurement; the Bertsch parameter ξ ≈ 0.376 sits at Level B/C (carried flag); Efimov physics for non-identical particles is Level C.
- **Schawlow–Townes laser-linewidth formula** carries an order-unity prefactor whose exact value depends on cavity geometry and is Level B (§3.x, carried flag) — the formula's scaling is Level A, its prefactor is not.
- **Bad-cavity / resolved-sideband** hierarchies in cavity QED and optomechanics: where the approximations fail, the apparatus description requires the full Jaynes–Cummings or optomechanical Hamiltonians — documented as boundaries, not failures.

The meta-level point (Level A as editorial assessment): AMO experimental physics is unusual in that its mathematical limitations are usually *identifiable in the apparatus itself* — a miscalibrated magnetic field gradient or a thermal photon population violates a stated approximation in a measurable way, rather than hiding inside a formalism. This is why the uncertainty budgets of Part 13 are the discipline's true deliverable: the approximation is never invisible, only quantified (consistent with D04's metrological framing; [D44-B88]).

## 14.4 Historical transformations: from spectroscopy to quantum engineering

The treatise's Part-2 narrative compresses into four transformations, each reordering what the discipline *is*:

1. **Spectroscopy era (1880s–1930s):** interference spectroscopy, molecular beams, and magnetic resonance (Franck–Hertz 1914 [D44-B1]; Stern–Gerlach 1922 [D44-B2]; Rabi 1936/1939 [D44-B3], [D44-B4]; Ramsey 1950 [D44-B5]). Physics measured nature with ever-narrower rulers; quantum mechanics explained what the rulers found.
2. **Maser–laser era (1954–1970s):** the ammonia maser and optical laser converted spectroscopy from measurement to *source* — a coherent oscillator could now interrogate, not just observe ([D44-B10]–[D44-B13]).
3. **Laser-cooling era (1978–1997):** radiation pressure became a tool for state preparation — cooling, trapping, and interferometry created quantum systems on demand ([D44-B14]–[D44-B21]). The 2001 Nobel Prize to Chu, Cohen-Tannoudji, and Phillips ([D44-B91]) marks the era's institutional recognition.
4. **Quantum-engineering era (1998–present):** frequency combs ([D44-B30]), optical clocks ([D44-B38], [D44-B39], [D44-B72]), programmable atomic arrays ([D44-B46], [D44-B47]), and entangled-network demonstrations ([D44-B49], [D44-B51], [D44-B52]) completed the shift from *observing* quantum mechanics to *building* with it. The 2022 Nobel Prize to Aspect, Clauser, and Zeilinger ([D44-B91]) and the 2018/2021 prizes in adjacent quantum technology ([D44-B91], [D44-B99] for 2024–2025 laureate verification) bracket this era's recognition.

The transformation's net effect (Level A; editorial): the object of study changed from "the atom/molecule/photon" to "the controlled quantum system and the measurement performed on it." D44's apparatus inventory (Part 13.6) is the physical residue of that change.

## 14.5 Relationship with other sciences

AMO experimental physics is the corpus's most interface-dense domain; Part 11 mapped its internal boundaries, and the external relationships complete the picture.

- **Chemistry:** ultracold molecules and state-resolved reaction dynamics let chemistry's central questions (which bonds break, which channels open) be asked with quantum-state control rather than ensemble averaging — photoassociation, Feshbach resonances, and STIRAP transfer ([D44-B23], [D44-B24]) are Level A apparatus feeding Level B chemical physics (boundary → PHYS-D39).
- **Materials science:** optical lattices and tweezer arrays are programmable lattices of artificial atoms; the Fermi–Hubbard and spin models they emulate are the same Hamiltonians governing real correlated materials — the simulation is faithful where the mapping holds, approximate where it does not (Level B; certification problem §12.4, [D44-B77], [D44-B78]). NV centers ([D44-B85]) and defect engineering connect AMO methods directly to materials characterization.
- **Biology and medicine:** single-molecule fluorescence, NV-center biosensing, and atom-interferometric gravimetry give biophysics and geophysics instruments with no classical analog (boundary → PHYS-D38, D37, D40); clinical translation remains at Level B for sensing, Level D for most therapeutic uses — appropriately deferred to D40.
- **Engineering and metrology:** chip-scale atomic clocks ([D44-B41]), compact frequency combs, and quantum sensors are deployed technology; the SI itself now rests partly on AMO realizations — the second is defined by Cs hyperfine ([D44-B88]), and optical clocks are secondary representations awaiting primacy ([D44-B90]). This is the deepest boundary relationship: D04 owns the definition; D44 owns the realization.
- **Quantum information:** the hardware results of §10.6–§10.9 (gate fidelities, memory efficiencies, repeater status) are the empirical inputs to D24's threshold analyses — D44's honest Level-D flags on repeaters and entanglement-enhanced metrology are precisely the data D24 needs to stay honest.

## 14.6 Future development: likely trajectories and open questions

Extrapolating from demonstrated trajectories — and flagging each projection with its actual evidence level — the field's near-term (5–15 yr) directions are:

- **Optical-clock primacy:** the most probable near-term milestone is optical-frequency standards redefined as primary or co-primary representations of the second. Blocking issues are systematic, not statistical: blackbody shifts, lattice-polarizability residuals, and Dick-effect noise (§12.1, Level B). Nuclear clocks (²²⁹Th) offer a qualitatively different systematic budget but sit at Level C/D readiness ([D44-B72]–[D44-B74], carried flag); highly charged ions are Level B demonstrated.
- **Large-scale atom interferometry:** MAGIS-100-class instruments (100-m baselines; [D44-B66], [D44-B75]) target the 0.1–10 Hz gravitational-wave band and equivalence-principle tests at η ~ 10⁻¹⁵–10⁻¹⁷ — Level B for the hardware program, Level D for the sensitivity projection (§12.3).
- **Quantum simulation and computing at scale:** neutral-atom arrays are the fastest-scaling platform; the certification problem — proving a quantum simulator's output corresponds to the target Hamiltonian — is Level D and arguably the field's deepest open methodological question (§12.4).
- **Quantum networks:** entanglement distribution, quantum memories, and repeater architecture remain Level D at network scale ([D44-B80], [D44-B81]); photon-mass limits and long-distance repeater demonstrations are active but unproven (carried flags).
- **Quantum-enhanced metrology in deployment:** squeezing-enhanced atomic sensors (10–20 dB demonstrated; [D44-B76]) and entanglement-enhanced clocks are Level D for practical gain — the √N promise is real in principle and currently blocked by decoherence and detection noise (§12.2, §12.8).
- **Space and mobile platforms:** space clocks, atom interferometers in orbit, and microgravity BEC experiments are funded and partially demonstrated at Level B; full missions (e.g., space optical clocks, large-baseline interferometers) are Level D ([D44-B43], [D44-B74], [D44-B75], §12.9).

**Figure D44-14.1 — Five decades of precision (schematic, fixed description).** A log-scale timeline (1960–2025) with four overlaid curves: (a) laser linewidth, from ~MHz (ruby laser, 1960) through kHz (stabilized HeNe) to sub-Hz (cavity-locked diode/ECDL, ~2010); (b) clock fractional instability, from ~10⁻¹⁰ (microwave standards) to ~10⁻¹⁸ (optical lattice clocks, ~2015+); (c) single-photon detector efficiency, from ~10% (early PMTs/APDs) to ~95% (SNSPD, ~2015); (d) two-qubit gate fidelity, from ~90% (early ion traps) to ~99.9% (⁹Be⁺ 2018, [D44-B48]). Vertical markers: first laser (1960), first MOT (1987), first BEC (1995), frequency comb (2000), loophole-free Bell test (2015), 10⁻¹⁸ clocks (2019 SI context). The figure makes the treatise's central claim visible: precision improved roughly linearly in log-scale per decade across every metric simultaneously — the signature of a mature experimental discipline, not of any single breakthrough. (To be rendered in the audit/production pass if figures are produced.)

The discipline's open questions are consolidated in §12 and the carried-flag list: they are overwhelmingly *engineering-deep* (push 10⁻¹⁸ to 10⁻¹⁹, prove repeater gain, certify simulators) rather than *conceptually blocked* — with the exception of macroscopic-superposition tests and collapse-model probes, where the gap between proposal and demonstration is a genuine physics gap (Level D; [D44-B66], [D44-B75]).

---

# PART 15 — RESEARCH BIBLIOGRAPHY AND SOURCE ARCHIVE

This part closes the treatise's evidentiary chain. Parts 1–14 cited sources inline by key `[D44-Bnn]`; this part consolidates the full bibliography, records the verification protocol that produced it, audits which keys were actually cited, and fixes the research cutoff. The canonical, fully annotated bibliography resides in `plan/BIBLIOGRAPHY.md` (99 entries); the treatment below is the treatise-level consolidation — it does not replace the file and introduces no citation not present there.

## 15.1 Annotated tiered bibliography

The bibliography was constructed in four tiers plus a gap-fill set during Stage-3 planning and refined by audit passes through Installment 11:

- **Tier 1 — Primary experimental and historical sources (B1–B53):** the discovery and demonstration papers that anchor every historical and foundational claim — Franck–Hertz through the modern quantum-technology demonstrations. Each carries the weight of "the experiment itself" (Level A; src: the work).
- **Tier 2 — Authoritative textbooks (B54–B70):** the standard graduate texts (Metcalf & van der Straten; Foot; Scully & Zubairy; Siegman; Diels & Rudolph; Berman; Ramsey; Scoles; plus specialized laser, quantum-optics, spectroscopy, and atomic-structure texts). These carry the "established law" source class — standard derivations the treatise assumes rather than re-derives.
- **Tier 3 — Reviews, metrology standards, and institutional sources (B71–B93):** the field's own synthesis layer — RMP reviews (frequency combs, optical clocks, atom interferometry, many-body physics, EIT, attosecond physics, quantum metrology), the SI brochure and BIPM secondary-representation list, CODATA 2022, Nobel archives, and serial reviews (AAMOP, Annual Review of Cold Atoms and Molecules). These anchor numerical constants, current best values, and facility-level claims.
- **Tier 4 — Historical reference (B94–B95):** scholarly histories (Kragh; Forman et al.) supporting interpretation-dependent historical claims where primary sources alone are ambiguous.
- **Gap-fill additions (B96–B99, verified 2026-11-24):** appended during the bibliography audit to close named-but-uncited gaps recorded in Installments 3–8 continuity records — Steck's Rb-87 data compilation (resolving an I_sat convention flag), Gordon & Ashkin's radiation-pressure theory, Okoshi et al.'s self-heterodyne linewidth paper, and the 2024–2025 Nobel verification supplement.

**Verification protocol (Level A for the protocol itself):** every entry was required to be a real, verifiable work — author(s), title, venue, year — with DOI or ISBN recorded where confidently known and omitted where not, rather than risk fabrication (directive §5, Part 15 rule). Entries were cross-checked against Nobel records (B91, B99), CODATA/BIPM publications (B88–B90), and the citing literature's own reference lists. **Citation audit (this installment):** automated key extraction across all twelve installment files confirms all 99 bibliography keys appear in the treatise text — there are no named-but-uncited keys remaining. The four gap-fill keys B96–B99 resolved the last open flags from earlier installments' continuity records.

## 15.2 Primary historical sources; authoritative textbooks; metrology standards; reviews; databases

Consolidated by function, as the archive requires:

**15.2.1 Primary historical sources (B1–B53).** The experimental spine of the field in chronological order: quantized energy loss and space quantization (B1, B2); magnetic-resonance foundations from Rabi through Ramsey (B3–B5); NMR and optical-pumping foundations (B6–B9); the maser–laser sequence (B10–B13); optical trapping prediction and demonstration (B14, B15); Zeeman slowing through the first MOT (B16–B18); BEC and Fermi-degeneracy observations (B19–B21); the Mott-insulator quantum phase transition (B22); ultracold-molecule creation and state transfer (B23, B24); trapped-ion quantum logic and reviews (B25, B35–B37); magic-wavelength lattice clocks and the 17th-decimal comparison (B38, B39); fundamental-constant drift tests (B40); chip-scale clocks (B41); atom-interferometer gravimetry and the MICROSCOPE equivalence-principle result (B42, B43); Casimir and Penning-trap mass measurements (B44, B45); tweezer-array assembly and Rydberg-array reviews (B46, B47); the high-fidelity ion-gate benchmark (B48); squeezed light, HOM interference, and time-separated/energy-time Bell tests (B49–B52); atomic magnetometry (B53). These are cited wherever the treatise asserts a historical "first" or a demonstration result.

**15.2.2 Authoritative textbooks and monographs (B54–B70).** The derivation layer: Metcalf & van der Straten [B54] and Foot [B55] for cooling/trapping and atomic structure; Scully & Zubairy [B56], Loudon [B57], and Fox [B58] for quantum-optics formalism; Siegman [B59], Koechner [B60], and Svelto [B61] for laser physics; Diels & Rudolph [B62] for ultrafast optics; Saleh & Teich [B63] for photonics/instruments; Ramsey [B64] and Scoles [B65] for molecular beams; Berman [B66] for atom interferometry; Bransden & Joachain [B67] and Bernath [B68] for atomic/molecular structure and spectra; Black [B69] for PDH stabilization; Wieman, Hall & Hänsch [B70] for comb metrology.

**15.2.3 Metrology standards, reviews, and institutional sources (B71–B93).** The constants and consensus layer: Cundiff & Ye [B71], Ludlow et al. [B72], and Derevianko & Katori [B73] for combs and clocks; COSIA [B74] for clock-based fundamental-physics tests; Cronin et al. [B75] for atom interferometry; Giovannetti et al. [B76] for quantum-metrology theory; Bloch et al. [B77] and Esslinger [B78] for many-body physics; Grimm et al. [B79] for dipole traps; Hadfield [B80] for single-photon detectors; Fleischhauer et al. [B81] for EIT; Krausz & Ivanov [B82] for attosecond physics; Ullrich et al. [B83] and Vrakking [B84] for reaction microscopy/imaging; Doherty et al. [B85] for NV centers; Gopalakrishnan et al. [B86] for ultrafast imaging; Kominis et al. [B87] for SERF magnetometry. Metrological anchors: the SI brochure [B88], CODATA 2022 [B89], and the BIPM secondary-representations list [B90]. Institutional/serial anchors: Nobel archives [B91], AAMOP [B92], Annual Review of Cold Atoms and Molecules [B93].

**15.2.4 Historical scholarship (B94–B95).** Kragh [B94] and Forman et al. [B95] — cited where the narrative depends on interpretation of contested priority or era boundaries (e.g., §2.x spectroscopy-to-laser transitions), not as primary evidence.

**15.2.5 Gap-fill and living references (B96–B99).** Steck's Rb-87 data [B96] resolves the saturation-intensity convention used throughout Part 4–5; Gordon & Ashkin [B97] supplies the primary theoretical anchor for radiation-pressure forces; Okoshi et al. [B98] anchors the self-heterodyne linewidth method of §4.12; Nobel 2024–2025 records [B99] complete the laureate timeline (2024 machine-learning physics; 2025 Josephson-junction circuit quantum mechanics — the latter relevant to superconducting-qubit technology at the D44/D24 boundary). **Living references** flagged for refresh at any revision: CODATA [B89] (triennial), BIPM lists [B88, B90] (updated), Nobel archives [B91, B99] (annual), AAMOP [B92] and Annual Review [B93] (serial), and facility/review entries whose parameters are Level B–C at use time.

**15.2.6 Source-archive closing notes.** Research cutoff: **2026-11-24**, applied uniformly; literature claims are stated as of that date. All numerical constants trace to CODATA [B89] or BIPM [B88, B90]; all apparatus performance values trace to the primary papers and reviews cited in Part 8–10 or are flagged Level B–D in the carried-flag list. Cross-domain bibliography sharing follows the Part-11 boundary map: theory-domain derivations (D15, D20, D24) are cited at working-formula level only; their full bibliographic development is the responsibility of those treatises' own Part-15 archives. With this installment, **the treatise's prose is hereby declared complete**: all 15 parts are written, all 99 bibliography keys are cited, all carried flags are recorded in each installment's SESSION CONTINUITY RECORD and in `00_metadata.json`, and the only remaining stage is the independent audit specified in `standards/STANDARDS_ADDENDUM.md` S4 → `audit/PHYS-D44_AUDIT.md`.

---

```
SESSION CONTINUITY RECORD — PHYS-D44 INSTALLMENT 12 (FINAL)

CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          ALL PARTS COMPLETE — Parts 1–15 written
CURRENT INSTALLMENT:   12 of 12 (final)
COMPLETED THIS INSTALLMENT: Part 14 §§14.1–14.6 (critical synthesis:
                       coherence/coldness/quantum-engineering revolutions
                       with demonstration anchors B10–B52; conceptual
                       limitations — interpretation boundary → D25,
                       SQL-vs-HL gap, macroscopic superpositions Level D;
                       mathematical limitations — RWA/Lamb-Dicke/contact-
                       interaction domains + carried flags Mott U/J B,
                       Bertsch ξ B/C, ST prefactor B, anomalous heating B,
                       Efimov C; four historical transformations
                       spectroscopy→maser→cooling→engineering with Nobel
                       mapping B91/B99; external relations chemistry/
                       materials/biology/engineering/metrology/QIT;
                       six future trajectories all Level B–D flagged;
                       Figure D44-14.1 five-decades-of-precision schematic)
                       and Part 15 §§15.1–15.2 (annotated tiered
                       bibliography: Tier1 B1–B53 primary/historical,
                       Tier2 B54–B70 textbooks, Tier3 B71–B93 reviews/
                       metrology/institutional, Tier4 B94–B95 history,
                       gap-fill B96–B99; verification protocol; citation
                       audit — all 99 keys confirmed cited across the 12
                       installments; living references list; cutoff
                       2026-11-24; prose-complete declaration).
STATUS:                TREATISE PROSE-COMPLETE — all 15 parts, zero pending
                       installments; cumulative actual_words recorded in
                       00_metadata.json via wc -w (78,450 through Inst-11
                       + this installment). Independent audit NOT yet run —
                       next stage per standards/S4 is AUDIT_PROMPT.md →
                       audit/PHYS-D44_AUDIT.md. corpus_index.json regen
                       per S3 remains pending (orchestrator task).
CARRIED FLAGS (unchanged, for audit awareness):
                       entanglement-enhanced metrology Level D; quantum
                       repeaters Level D; photon-mass limits Level D;
                       ²²⁹Th nuclear clock C/D; Majorana characteri-
                       zation C/D; fermionic FQH C/D; space combs D;
                       macroscopic superpositions D; analog-simulator
                       certification D; molecular eEDM/parity C/D;
                       large-scale AI systematic floors D; quantum-
                       limited measurement engineering D; fundamental-
                       constant variation C/D; Efimov non-identical C;
                       Mott U/J B; Bertsch ξ B/C; Schawlow–Townes
                       prefactor B; anomalous ion heating B.
KNOWN ERRORS REQUIRING REVIEW: none new this installment; all prior
                       carried flags remain authoritative.
EXACT NEXT GENERATION TASK: Run standards/AUDIT_PROMPT.md as an
                       independent review of PHYS-D44 (all installments +
                       plan artifacts); write audit/PHYS-D44_AUDIT.md with
                       CRITICAL/MAJOR/MODERATE/MINOR severities and
                       sections A–G; apply corrections only as new
                       installments/errata with dated correction notes —
                       never silent edits. Then update corpus_index.json
                       per S3 and mark status COMPLETE only if audit passes.
```

*(End of Installment 12. All 15 parts complete — treatise prose-complete pending independent audit.)*
