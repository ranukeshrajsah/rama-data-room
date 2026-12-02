---
title: "DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_017/treatise_part004.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 17 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 004"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 17)"
---
# DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY

## Treatise on the Electrical and Chemical Function of the Nervous System

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 17 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 004
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 17)

---


## TREATISE — PART 004: CLINICAL NEUROPHYSIOLOGY IN DEPTH, QUANTITATIVE NEUROPHYSIOLOGY, COMPARATIVE NEUROPHYSIOLOGY, NEUROPLASTICITY MECHANISMS, SYNTHESIS AND GLOSSARY

*This installment deepens Part 002's §17 into a full clinical neurophysiology chapter, adds quantitative neurophysiology (conduction velocities, refractory periods, cable properties), comparative neurophysiology across species, detailed neuroplasticity mechanisms, and the synthesis chapter with a master glossary. With this installment the domain treatise reaches its structural completion; a final deepening pass remains to reach the ~75,000-word target.*

---

### 22. CLINICAL NEUROPHYSIOLOGY IN DEPTH

#### 22.1 Electroencephalography: montage, filters and pattern library

**Montage and derivation:** the 10–20 system places 19 scalp electrodes at standardized positions (F=frontal, C=central, T=temporal, P=parietal, O=occipital; odd numbers left, even right, Z midline). Recording is differential — each channel compares two electrodes (bipolar: adjacent pairs in a chain; referential: each vs. common reference; average reference; Laplacian: each vs. local average — best for localization). Signal chain: electrode → differential amplifier (rejects common-mode noise, gain ~10,000×) → high-pass filter (0.5–1 Hz — removes drift/respiration artifact) → low-pass filter (50–70 Hz — removes EMG/mains; 50 Hz in Europe, 60 Hz in Americas — notch filter for mains) → ADC (256–512 Hz sampling; Nyquist requires ≥2× highest frequency). Typical sensitivity: 10 µV/mm paper or digital equivalent; amplitude reference: 100 µV calibration pulse.

**Artifact recognition — the first skill:** EEG is notoriously artifact-prone. Eye blink → frontal slow waves (EOG); muscle → high-frequency "crunch" over temporal/forehead; electrode pop → sharp transient; movement → electrode shift artifact; cardiac → QRS spikes (especially in pediatric or temporal referential); sweat → slow drift; 50/60 Hz → mains hum. Distinguishing artifact from cerebral signal is a trained skill — misreading artifact as epileptiform is a common diagnostic error.

**Normal variants that mimic pathology:** wicket spikes (temporal, benign), SREDA (subclinical rhythmic EEG discharges of adults — temporal theta, benign), BETS (benign epileptiform transients of sleep — temporal sharp waves in children, benign), lambda waves (occipital, photic), POSTS (posterior slow waves of youth — occipital slowing on eye closure, normal in children). Recognizing these prevents misdiagnosis.

**Pathological pattern library:**

- **Generalized spike-and-wave:** 3 Hz (absence), 4–6 Hz (juvenile myoclonic epilepsy — polyspike-wave with myoclonus), 2.5 Hz (Lennox-Gastaut — slow spike-wave <2.5 Hz with atonic seizures and cognitive impairment). All are thalamocortical loop oscillations — the EEG signature of T-type calcium channel hypersynchrony.
- **Focal epileptiform:** temporal sharp waves/spikes (mesial temporal sclerosis — hippocampal onset), frontal spikes (supplementary motor area — can be deep, normal scalp EEG), occipital spikes (Benign occipital epilepsy of childhood).
- **Status epilepticus patterns:** continuous spike-wave, periodic lateralized epileptiform discharges (PLEDs — focal, often post-stroke), generalized periodic discharges (GPDs — anoxic/metabolic), burst-suppression (deep coma/drug effect — bursts alternating with flat — characteristic of severe hypoxic injury or anesthetic).
- **Encephalopathy:** diffuse slowing (theta → delta with severity — metabolic, toxic, structural); triphasic waves (classic for hepatic encephalopathy — frontally predominant, 1.5–3 Hz, midline); FIRDA (frontal intermittent rhythmic delta — hydrocephalus); PLEDs (focal lesion).
- **Brain death:** electrocerebral inactivity — flat trace with no cerebral response to stimuli (with high gain/long time constant to exclude low-voltage activity). Confirmatory but not standalone — must meet clinical criteria first.
- **Sleep patterns:** sleep spindles, K-complexes, vertex sharp waves (N1 drowsiness — central), sawtooth waves (REM — theta with notched appearance); arousals and cyclic alternating pattern (CAP — marker of sleep instability).

**Quantitative EEG (qEEG):** spectral analysis (FFT), coherence (functional connectivity — which regions oscillate together), source localization (dipole modeling, beamforming — high-density EEG or MEG combined with MRI). Applications: presurgical epilepsy evaluation, BCI (sensorimotor rhythm — mu/beta desynchronization during attempted movement — allows locked-in patients to communicate), sleep staging automation, coma prognosis.

**Magnetoencephalography (MEG):** measures magnetic fields from neural currents — no skull distortion (unlike EEG), millisecond temporal resolution, better source localization — used in presurgical epilepsy mapping (identifies eloquent cortex before surgery).

#### 22.2 Electromyography: technique and interpretation

**Needle EMG technique:** a concentric or monopolar needle electrode (typically 25 gauge) is inserted into muscle. The EMG machine records: (1) spontaneous activity at rest — fibrillation potentials (brief biphasic discharges, 1–5 ms, denervation), positive sharp waves (similar but longer), fasciculations (spontaneous motor unit firing — visible twitch, neurogenic), myotonic discharges (waxing-waning "dive-bomber" — myotonic dystrophy, myotonia congenita), complex repetitive discharges (CRDs — chronic denervation, unstable motor units); (2) motor unit potentials (MUPs) during voluntary contraction — amplitude, duration, phases, recruitment pattern; (3) interference pattern at maximal contraction — normal = dense overlapping potentials (full recruitment); neurogenic = reduced recruitment with large-amplitude units (fewer units firing because many are dead); myopathic = early full recruitment with small low-amplitude units.

**Single-fiber EMG (SFEMG):** measures jitter — the variability in timing between two muscle fibers of the same motor unit — increased in NMJ disorders (myasthenia gravis — blocking when one fiber fails to fire; Lambert-Eaton). The most sensitive test for NMJ dysfunction.

**Surface EMG (sEMG):** electrodes on skin — used for gait analysis, prosthetics control, BCI, biofeedback — lower spatial resolution but noninvasive and functional.

**EMG interpretation matrix:**

| Finding | Neurogenic | Myopathic | NMJ | Normal |
|---|---|---|---|---|
| Rest spontaneous | fibrillations, PSWs, fasciculations | (usually none) | (none) | silence |
| MUP amplitude | large (>1 mV) | small (<500 µV) | normal | 500 µV–1 mV |
| MUP duration | long (>12 ms) | short (<6 ms) | normal | 6–12 ms |
| Recruitment | reduced | early | normal | normal |
| Interference | sparse, large | dense, small | normal | dense |

#### 22.3 Nerve conduction studies: protocol and quantitative interpretation

**Motor NCS:** surface stimulating electrodes over a peripheral nerve; recording electrodes over the muscle (CMAP — compound muscle action potential). Measure: distal latency (time from stimulus to CMAP onset at distal site), proximal latency, conduction velocity between two points, CMAP amplitude (axon count) and area (axon integrity). Normal motor conduction velocity ~50–70 m/s in arm nerves, ~40–60 m/s in leg; F-wave latency (~50–60 ms arm, ~60–80 ms leg) assesses proximal motor roots and proximal demyelination; H-reflex (tibial nerve → soleus) is the electrical analog of the stretch reflex — S1 radiculopathy shows absent/prolonged H.

**Sensory NCS:** orthodromic or antidromic stimulation → SNAP (sensory nerve action potential). Amplitude reflects sensory axon count; latency/conduction velocity reflect myelin. Sensory conduction is slower than motor (sensory axons are smaller).

**Interpretation patterns:**

- **Demyelinating neuropathy:** prolonged distal latency, slowed conduction velocity, conduction block (CMAP amplitude drops >50% across a segment — proximal > distal), temporal dispersion (CMAP widening — differential conduction within nerve). Seen in: GBS (acute), CIDP (chronic), CMT1 (uniform slowing), MS (CNS — different tests).
- **Axonal neuropathy:** normal or mildly slowed conduction velocity, reduced SNAP/CMAP amplitude (axon loss), no conduction block. Seen in: CMT2, diabetic, alcoholic, chemotherapy.
- **Mononeuropathy:** focal — carpal tunnel (median nerve at wrist — prolonged distal latency, slowed wrist-to-palm segment), cubital tunnel (ulnar at elbow), peroneal at fibular head.
- **Radiculopathy:** abnormal SNAP/EMG in specific myotomal distribution — L5 (peroneal), S1 (tibial), C6–C8 — often with normal sensory NCS (lesion proximal to dorsal root ganglion — the DRG is the boundary: sensory NCS is normal in radiculopathy because DRG is distal to the lesion).

**Repetitive nerve stimulation (RNS):** supramaximal stimulation at 3 Hz (decremental in MG) or 20–50 Hz (incremental in LEMS) — see §18.1/§17.2 of Part 002.

#### 22.4 Evoked potentials: waveform-by-waveform

**Visual evoked potential (VEP):** checkerboard reversal stimulus → occipital electrode records P100 (positive peak ~100 ms — striate cortex activation). Normal latency <100 ms (age-adjusted). Delayed P100 with preserved waveform → demyelination (optic neuritis, MS — the "silent" lesion that doesn't produce symptoms but shows on VEP); absent P100 → severe optic nerve damage. Used to diagnose optic neuritis even when MRI is equivocal, and to monitor MS progression.

**Brainstem auditory evoked potential (BAER/ABR):** click stimuli at ~11–21 Hz → vertex/mastoid electrodes record 5 waves: I (cochlear nerve, ~1.5 ms — distal auditory nerve), II (cochlear nucleus, ~2.5 ms), III (superior olive, ~3.9 ms), IV (lateral lemniscus, ~5.1 ms), V (inferior colliculus, ~5.7 ms). Interpeak latencies: I–III (pons), III–V (midbrain). Prolonged I–III → pontine lesion; prolonged III–V → midbrain; absent waves → retrocochlear (acoustic neuroma — the classic use: BAER detects cerebellopontine angle tumors before MRI). Normal hearing screening in newborns (automated ABR).

**Somatosensory evoked potential (SSEP):** peripheral nerve stimulation (median, ulnar, tibial) → cortical response: N20 (primary somatosensory cortex — discriminative touch/proprioception — dorsal column) and P37/N37 (parietal). Prolonged latencies → dorsal column demyelination (MS, cervical spondylosis, B12 deficiency). Used intraoperatively during spinal surgery — loss of SSEPs = cord ischemia/compression warning.

**Motor evoked potential (MEP):** transcranial magnetic stimulation (TMS — magnetic coil over motor cortex induces focal electric field → depolarizes corticospinal neurons) → peripheral muscle CMAP. Prolonged latency or absent response → corticospinal tract dysfunction. Used for intraoperative monitoring (spinal deformity surgery) and diagnosis of ALS (corticospinal involvement).

**Cognitive evoked potentials (research):** P300 (auditory oddball — attention/memory — delayed in dementia, schizophrenia), mismatch negativity (MMN — automatic deviance detection — reduced in schizophrenia).

#### 22.5 Intraoperative neurophysiological monitoring (IONM)

IONM translates neurophysiology into surgical safety — real-time detection of neurological injury during procedures where structures at risk cannot be directly visualized:

- **Spinal deformity surgery (scoliosis correction, spinal fusion):** SSEPs (dorsal column) + MEPs (corticospinal) monitor cord function — loss of amplitude >50% or latency prolongation >10% triggers intervention (reduce correction, check blood pressure — cord ischemia is a major cause). EMG for pedicle screw placement — nerve root stimulation before screw insertion confirms the screw isn't in the nerve root.
- **Posterior fossa surgery (acoustic neuroma, meningioma):** BAERs monitor hearing preservation; facial nerve monitoring (stimulate and record from facial muscles — prevents facial palsy — the most common complication).
- **Carotid endarterectomy/endovascular procedures:** EEG or SSEP + TCD (transcranial Doppler) monitor cerebral perfusion — shunt if severe ischemia during clamping.
- **Thyroid/parathyroid surgery:** recurrent laryngeal nerve monitoring — endotracheal tube with surface electrodes detects vocal cord stimulation — prevents permanent hoarseness.
- **Prostatectomy:** cavernous nerve stimulation → penile response monitoring — preserves erectile function.
- **Aneurysm surgery:** EEG, SSEP, MEP monitor cortical perfusion during temporary clipping.
- **Epilepsy surgery:** grid and strip electrodes (subdural — placed on cortical surface) or stereo-EEG (depth electrodes — stereotactically placed) localize the seizure focus before resection; cortical stimulation mapping identifies eloquent cortex (speech, motor) to preserve during resection — "awake craniotomy" allows real-time language mapping.

IONM is the purest example of basic neurophysiology saving lives — the same signals that diagnose disease prevent surgical injury.

#### 22.6 Autonomic function testing

Clinical assessment of the autonomic nervous system (Ch 7) uses measurable physiological responses:

- **Heart rate variability (HRV):** beat-to-beat variation — parasympathetic modulation. Reduced HRV → autonomic neuropathy, cardiac risk. Time-domain (SDNN, RMSSD) and frequency-domain (HF = parasympathetic, LF = mixed) measures.
- **Valsalva maneuver:** forced expiration against closed glottis → 4 phases: phase I (BP rise — sympathetic), phase II (BP fall — venous return ↓), phase III (BP recovery on release), phase IV (overshoot — baroreflex). Abnormal patterns → autonomic failure, POTS.
- **Tilt-table test:** passive tilt 60–70° → normally BP maintained by baroreflex (norepinephrine release); orthostatic hypotension (>20/10 mmHg drop) → autonomic failure (pure autonomic failure, MSA, diabetic autonomic neuropathy); POTS (HR rise >30 bpm without BP drop — sympathetic overactivity or hypovolemia).
- **Quantitative sudomotor axon reflex test (QSART):** iontophoresis of acetylcholine → sweat gland response — measures postganglionic sympathetic cholinergic function — small-fiber neuropathy.
- **Deep breathing test:** HR variation with respiration — reduced in autonomic neuropathy.
- **Plasma norepinephrine:** supine vs standing — failure to rise → sympathetic failure.
- **Gastric emptying study, bladder urodynamics:** GI and urogenital autonomic function.

Autonomic testing localizes the lesion (central vs peripheral, sympathetic vs parasympathetic) and quantifies severity — the ANS is testable because its effectors (heart, sweat glands, blood vessels) produce measurable responses.

---

### 23. QUANTITATIVE NEUROPHYSIOLOGY

#### 23.1 Cable properties and conduction velocity

The neuron as a cable: membrane resistance (Rm), capacitance (Cm), axial resistance (Ra). The **space constant (λ)** = distance over which a voltage signal decays to 1/e (~37%) — λ = √(Rm/Ra). Larger-diameter axons have lower axial resistance → larger λ → better passive spread. Myelination wraps the axon in high-resistance membrane → dramatically increases Rm and reduces Cm → saltatory conduction.

**Conduction velocity formula:** for unmyelinated fibers, velocity ∝ √(diameter) — doubling diameter increases velocity ~1.4×. For myelinated fibers, velocity ∝ diameter/myelin thickness — larger myelinated fibers conduct faster. Clinical NCS measures velocity directly: distance (mm) / latency (ms) = m/s.

**Refractory period:** absolute refractory period (ARP) — no second AP possible (Na channels inactivated); relative refractory period (RRP) — AP possible but requires stronger stimulus (some Na channels still inactivated, K channels still open). ARP limits max firing frequency — typical neurons fire at 100–400 Hz; ARP ~1–2 ms → max ~500–1000 Hz theoretical, but most neurons fire 10–200 Hz. Demyelination prolongs refractory period and slows conduction — explaining why demyelinated nerves fail at high frequencies (conduction block) even when they conduct slowly at low frequencies — the mechanism of Uhthoff phenomenon and exercise-induced weakness in MS.

**Temporal dispersion:** in a nerve bundle, different fibers conduct at different velocities — a synchronous stimulus produces a CMAP that broadens and decreases in amplitude proximally (temporal dispersion) — normal, but excessive dispersion suggests demyelination (differential slowing).

#### 23.2 Quantitative measures in clinical practice

- **Motor unit number estimation (MUNE):** estimates surviving motor units — useful in ALS progression (decreasing MUNE tracks denervation).
- **Motor unit recruitment analysis:** firing rate and recruitment order — quantitative EMG for ALS diagnosis (reduced recruitment, large units, fasciculations).
- **EEG spectral power:** absolute and relative power by band (delta/theta/alpha/beta/gamma) — quantitative markers of encephalopathy severity, anesthesia depth, sleep staging.
- **Evoked potential latency/amplitude:** objective, reproducible measures — the gold standard for demyelination detection (VEP P100 latency is the most sensitive test for optic neuritis).
- **Heart rate variability metrics:** SDNN (overall variability), RMSSD (parasympathetic), LF/HF ratio (sympathovagal balance — controversial interpretation).
- **Pupillometry:** pupil diameter dynamics — locus coeruleus-norepinephrine activity — pupillary unrest index (PUI) as arousal marker.
- **Plasma/CSF biomarkers:** neurofilament light chain (NfL — axonal damage marker — elevated in MS, ALS, Alzheimer's, TBI); GFAP (astrocytic activation); phosphorylated tau (Alzheimer's); Aβ42/40 ratio (amyloid pathology) — blood-based biomarkers are transforming neurological diagnosis.

#### 23.3 Computational neurophysiology

Modern neurophysiology is increasingly computational: Hodgkin-Huxley equations (1952 — the first quantitative model of AP generation — Nobel 1963), cable theory, integrate-and-fire and conductance-based neuron models, network models of thalamocortical oscillations (explaining sleep spindles, absence seizures, anesthesia), dynamic causal modeling (inferring effective connectivity from fMRI/EEG), and whole-brain connectomics (mapping the human connectome — ~86 billion neurons, ~100 trillion synapses). The computational framework is essential — the brain is a dynamical system, and understanding it requires mathematics, not just anatomy.

---

### 24. COMPARATIVE NEUROPHYSIOLOGY

#### 24.1 The evolution of neural complexity

The nervous system evolved from diffuse nerve nets (cnidarians — no brain, no cephalization) to bilateral ganglia (flatworms) to segmented ganglia chains (annelids) to the vertebrate brain (cephalization — anterior concentration of sensory and integrative neurons). Key innovations: myelination (vertebrates — faster conduction, larger body size possible), cephalization (predators need fast sensory-motor integration at the front), and corticalization (mammals — laminated cortex for complex processing).

**Invertebrate neurophysiology:** the squid giant axon (0.5–1 mm diameter — visible to naked eye — enabled Hodgkin and Huxley's Nobel-winning voltage-clamp experiments — the foundation of all modern neurophysiology); octopus nervous system (~500 million neurons — 2/3 in arms — distributed intelligence — each arm can act semi-autonomously); insect nervous system (ventral nerve cord ganglia — mushroom bodies for learning/memory — analog of hippocampus); jellyfish nerve net (no brain — decentralized rhythm generation — the simplest "nervous system" that produces coordinated behavior).

**Simple vertebrates:** lamprey (spinal CPG — the first demonstration that locomotion is generated by spinal networks, not brain commands — Grillner's work, Nobel-adjacent); Xenopus tadpole (retinal waves — spontaneous patterned activity essential for visual system development — the substrate of Hebbian plasticity); zebrafish (transparent embryo — entire nervous system visualized live — optogenetic manipulation of individual neurons); goldfish (retinal ganglion cells — first described center-surround receptive fields by Kuffler).

**Mammalian specializations:** echolocation in bats (frequency-modulated calls — Doppler processing — auditory cortex computes target velocity); electrosensory systems in platypus and weakly electric fish (active electrolocation — self-generated electric fields detect objects — amplitude and timing coding); star-nosed mole (somatosensory cortex expanded for the nose — Eimer's organs — fastest known mammalian touch); human speech (FOXP2, Broca's area, arcuate fasciculus — the most derived cortical specialization); primate vision (trichromatic color vision — three cone types — red/green discrimination — unique to Old World primates and some New World monkeys — enables fruit detection).

#### 24.2 Sleep and consciousness across species

Sleep is universal — even jellyfish and worms show sleep-like states. The two-process model generalizes: homeostatic pressure + circadian gating. But sleep architecture varies enormously:

- **Mammals/birds:** NREM/REM cycles — but proportions vary (rats ~50% REM vs humans ~20% — small animals have higher metabolic rates → more REM? The function is debated).
- **Reptiles:** no REM (or primitive REM-like states — disputed); ectotherms show "sleep" at lower body temperatures — thermoregulation interacts with sleep.
- **Cetaceans:** unihemispheric sleep — one hemisphere sleeps while the other stays awake (must surface to breathe — bottlenose dolphins alternate hemispheres — the first known example of asymmetric brain sleep).
- **Birds:** unihemispheric sleep during migration — half the brain sleeps while flying.
- **Octopus:** distributed sleep-like states — arms show local "sleep" — color change patterns during "sleep" suggest REM-like states in arms.

Consciousness correlates with brain complexity — but the neural basis remains the "hard problem." Comparative studies (cephalopods — intelligent but radically different brains — vertical lobes instead of cortex) test whether consciousness requires cortex or can emerge from different architectures.

#### 24.3 Comparative clinical neurophysiology

Animal models are essential for neurophysiology research: the squid axon (Hodgkin-Huxley), the lamprey spinal cord (CPG mechanisms), the barn owl auditory system (space map — neurons tuned to specific locations — Jeffress model of interaural time difference computation — the model for sound localization), the weakly electric fish (electrosensory reafference cancellation — how the brain distinguishes self-generated from external signals — relevant to corollary discharge in human speech and movement). The principles discovered in simple systems generalize to humans — the lamprey CPG is the conceptual ancestor of human gait rehabilitation.

---

### 25. NEUROPLASTICITY MECHANISMS IN DEPTH

#### 25.1 Synaptic plasticity: the molecular machinery

**Long-term potentiation (LTP):** persistent strengthening of synaptic transmission — the leading cellular model of learning and memory. Mechanism (Hippocampal CA1 — Bliss & Lømo 1973):

1. High-frequency stimulation (tetanic) → massive glutamate release → AMPA and NMDA receptor activation.
2. NMDA receptor is **coincidence detector** — requires both glutamate binding AND postsynaptic depolarization (to expel the Mg2+ block) — this is the molecular implementation of "cells that fire together wire together" (Hebb).
3. Ca2+ influx through NMDA → activates CaMKII (Ca2+/calmodulin-dependent kinase II — autophosphorylates and stays active — a molecular memory switch) → phosphorylates AMPA receptors (increasing conductance and inserting more AMPA receptors into the membrane) and promotes structural changes (spine enlargement).
4. Result: more AMPA receptors → larger EPSP → stronger synapse — persists for hours to weeks.

**Long-term depression (LTD):** weakening of synaptic transmission — also NMDA-dependent (low-frequency stimulation → moderate Ca2+ → phosphatases → AMPA receptor removal) — the "anti-Hebbian" complement that prevents runaway potentiation and enables forgetting/sharpening.

**Spike-timing-dependent plasticity (STDP):** the precise timing of pre- and postsynaptic spikes determines plasticity direction — presynaptic spike followed by postsynaptic spike within ~20 ms → LTP (causal — the presynaptic input contributed to the postsynaptic spike); reverse order → LTD (the postsynaptic spike was caused by something else — the synapse is uncorrelated). STDP is the physiological refinement of Hebbian learning — it implements causal inference at the synaptic level.

**Homeostatic plasticity:** neurons regulate their own excitability to maintain stable firing rates — synaptic scaling (all synapses scaled up or down to maintain target activity), intrinsic plasticity (changes in ion channel expression altering excitability), heterosynaptic plasticity (activity at one synapse affects others). Prevents runaway excitation (epilepsy) or silence (depression).

**Metaplasticity:** the plasticity of plasticity — prior activity changes the threshold for future LTP/LTD ( BCM theory — the modification threshold slides with activity history) — a mechanism for stabilizing learning and preventing saturation.

#### 25.2 Structural plasticity and systems consolidation

**Dendritic spines:** the postsynaptic sites of most excitatory synapses — actin-based protrusions that can form, enlarge, shrink, or disappear — structural correlates of synaptic strength. Learning → spine formation and enlargement (LTP); LTD → spine shrinkage/elimination.

**Axonal sprouting:** damaged neurons can sprout new collaterals — peripheral nerves regenerate robustly (Wallerian degeneration → Schwann cell bands of Büngner guide regrowth at ~1 mm/day); CNS axons regenerate poorly (inhibitory environment — Nogo, MAG, OMgp myelin inhibitors; glial scar; lack of growth-promoting factors) — but partial sprouting and remyelination occur. Constraint-induced movement therapy (CIMT) exploits this — forcing use of the affected limb drives cortical reorganization and sprouting.

**Systems consolidation:** memories initially depend on hippocampus (fast binding of distributed cortical representations) then gradually transfer to neocortex (slow replay during sleep — sharp-wave ripples in hippocampus coordinate cortical reactivation — the "replay" hypothesis of memory consolidation). Sleep deprivation impairs consolidation — SWS is critical for declarative memory, REM for procedural/emotional. The multiple trace theory refines this — some memories remain hippocampus-dependent permanently (episodic detail), others fully consolidate (semantic gist).

**Neurogenesis:** adult neurogenesis occurs in the dentate gyrus of hippocampus (humans — debated extent; robust in rodents — ~ thousands of new neurons daily) and subventricular zone (humans — minimal/nonexistent in adults). New neurons integrate into existing circuits — implicated in pattern separation (distinguishing similar memories), mood regulation (depression reduces neurogenesis; antidepressants may work partly by restoring it), and possibly the therapeutic mechanism of exercise and enriched environment. Whether human hippocampal neurogenesis is functionally significant remains contested (see unresolved questions).

**Rehabilitation and recovery:** after stroke, recovery follows a predictable trajectory — spontaneous recovery (first 3 months — resolution of edema, reperfusion of penumbra), then plateau — but rehabilitation can drive further gains through: constraint-induced therapy (forcing affected limb use — drives cortical reorganization), mirror therapy (visual feedback tricks the brain into "seeing" the paralyzed limb move — reduces learned non-use and pain), robotics and virtual reality (repetitive task-specific practice drives motor learning), transcranial direct current stimulation (tDCS — modulates cortical excitability — investigational). The principle: the brain rewires itself through use — plasticity is the substrate of recovery.

#### 25.3 Maladaptive plasticity and its clinical face

Plasticity is double-edged: it enables learning but also maladaptive change — phantom limb pain (cortical reorganization — the face area invades the hand area in S1 — the "pain" is the cortex misinterpreting input), tinnitus (maladaptive plasticity in auditory cortex after hearing loss — spontaneous activity interpreted as sound), focal dystonia (over-practice → degraded sensory maps → loss of fine motor control — "musician's dystopia"), addiction (drug-induced synaptic plasticity in reward circuits — ΔFosB accumulation — a persistent molecular memory of drug exposure), chronic pain (central sensitization — maladaptive strengthening of pain pathways), PTSD (fear memory over-consolidation — amygdala-hippocampal-prefrontal circuit dysregulation). Understanding plasticity as double-edged transforms how we think about disease — many neurological and psychiatric disorders are disorders of plasticity gone wrong.

---

### 26. SYNTHESIS: THE NEUROPHYSIOLOGY FRAMEWORK

#### 26.1 From molecule to mind

This treatise has traced neural function across scales: ion channels (mV, ms) → synapses (vesicles, receptors) → neurons (APs, integration) → circuits (reflexes, oscillations, loops) → systems (sensory, motor, autonomic, sleep) → behavior and consciousness → disease and therapy. Each level has its own principles but none is reducible to the one below — emergence is real: you cannot predict epilepsy from a single channel, or consciousness from a single neuron.

The unifying principles:

1. **The neuron is an electrochemical computer** — membrane potential as state variable, ion channels as transistors, synapses as weighted connections, plasticity as learning rule.
2. **Inhibition is as important as excitation** — the brain is ~80% inhibitory neurons; every circuit is a balance of push and pull; disease is often a loss of inhibition (epilepsy, spasticity, anxiety) or loss of excitation (Parkinson's, depression).
3. **Timing is everything** — conduction velocity, refractory period, STDP, oscillations, circadian rhythms — the nervous system is a temporal computer.
4. **The brain predicts** — predictive processing, forward models (cerebellum), corollary discharge (efference copy) — perception and action are unified in a prediction-error-minimizing system.
5. **Plasticity is the substrate of everything** — learning, memory, recovery, addiction, chronic pain — the brain rewrites itself continuously.
6. **Disease is circuit dysfunction** — epilepsy (E/I imbalance), Parkinson's (dopamine gating), stroke (excitotoxic cascade), MS (conduction block), psychiatric disorders (network dysconnectivity) — the lesion is in the computation, not just the anatomy.

#### 26.2 The future of neurophysiology

- **Connectomics:** mapping the complete human connectome (synapse-resolution — the BRAIN Initiative, Human Connectome Project) — will reveal the wiring diagram that anatomy alone cannot show.
- **Optogenetics:** light-controlled neurons (channelrhodopsin — microbial opsins expressed in specific neuron types — activated by light) — causal manipulation of defined circuits — transforming correlation into causation in neuroscience.
- **Brain-computer interfaces:** decoding neural intent (motor imagery, speech) for communication and control — locked-in patients typing with their thoughts; motor restoration after paralysis; cognitive augmentation.
- **Closed-loop neuromodulation:** adaptive DBS (sensing and stimulating in real time — adjusting to symptoms), responsive neurostimulation for epilepsy (detecting seizure onset and stimulating to abort), vagus nerve stimulation for depression.
- **Molecular neuroscience:** single-cell RNA sequencing revealing hundreds of neuronal types; CRISPR gene editing for channelopathies and neurodegenerative disease; antisense oligonucleotides (nusinersen for SMA — transforming a fatal disease).
- **Computational psychiatry:** circuit-based models of mental illness — moving beyond symptom-based diagnosis (DSM) toward mechanism-based (RDoC — Research Domain Criteria — dimensional, biology-first).
- **Consciousness science:** the hardest problem — theories (GNW, IIT, predictive processing) are testable with anesthesia, sleep, coma, and BCI studies — a scientific frontier, not just philosophy.

#### 26.3 Interdisciplinary connections

Neurophysiology connects to every other domain of medicine: cardiology (autonomic control of heart, arrhythmia mechanisms), endocrinology (neuroendocrine axes, stress response), pulmonology (respiratory control — central vs obstructive apnea), gastroenterology (enteric nervous system, gut-brain axis), immunology (neuroinflammation — microglia, BBB, cytokine effects on mood and cognition), psychiatry (neurotransmitter systems, circuit disorders), rehabilitation (plasticity-driven recovery), pain medicine (nociception, central sensitization, neuromodulation), and anesthesiology (consciousness, ion channel pharmacology). The nervous system is the integrator — it senses, decides, and acts on every other system.

---

### 27. MASTER GLOSSARY

**Aδ fiber** — thinly myelinated nociceptive fiber; fast, sharp "first pain."
**α-motor neuron** — spinal motor neuron innervating extrafusal skeletal muscle fibers; executes movement.
**β-amyloid (Aβ)** — peptide fragment accumulating as plaques in Alzheimer's disease.
**γ-motor neuron** — motor neuron innervating intrafusal muscle fibers of spindles; adjusts spindle sensitivity.
**α-synuclein** — protein aggregating as Lewy bodies in Parkinson's and related disorders.
**Action potential (AP)** — all-or-none electrical signal propagating along axons; the neuron's output.
**Adenosine** — endogenous sleep-promoting molecule accumulating during wakefulness; caffeine antagonist.
**Allodynia** — pain from normally non-painful stimuli; sign of central sensitization.
**AMPA receptor** — ionotropic glutamate receptor; mediates fast excitatory transmission; LTP target.
**Amygdala** — limbic structure central to fear, emotion, and emotional memory.
**Anesthesia** — drug-induced reversible unconsciousness; GABA_A potentiation primary mechanism.
**Aphasia** — language impairment from dominant hemisphere (usually left) lesions; Broca's (expressive) vs Wernicke's (receptive).
**Apraxia** — inability to perform learned movements despite intact motor function; parietal/frontal lesion.
**Astrocyte** — glial cell supporting neurons, regulating K+ and glutamate, forming BBB endfeet.
**Ataxia** — incoordination from cerebellar dysfunction; intention tremor, dysmetria.
**Atonia** — muscle paralysis; REM sleep feature; cataplexy is REM atonia intruding into wakefulness.
**Autonomic nervous system (ANS)** — sympathetic + parasympathetic + enteric; involuntary control.
**Axon** — neuronal process conducting APs away from the soma.
**Baroreflex** — blood pressure reflex via carotid sinus → glossopharyngeal → NTS → vagus/sympathetic.
**Basal ganglia** — subcortical nuclei selecting/gating movement via direct/indirect pathways.
**Betz cell** — large layer V pyramidal neuron in M1; origin of many CST axons.
**Blood-brain barrier (BBB)** — endothelial tight junctions + astrocyte endfeet restricting CNS entry.
**Brain death** — irreversible cessation of all brain function including brainstem; legal criterion for organ donation.
**C-fiber** — unmyelinated slow nociceptive fiber; dull burning "second pain."
**CaMKII** — Ca2+/calmodulin-dependent kinase II; molecular memory switch in LTP.
**Capsaicin** — TRPV1 agonist from chili peppers; depletes substance P; topical analgesic.
**Central pattern generator (CPG)** — spinal interneuron network generating rhythmic locomotion without descending input.
**Cerebellum** — coordination/timing/error-correction structure; forward model of movement.
**Channelopathy** — disease from ion channel gene mutation (e.g., Nav1.1 in Dravet, SCN4A in periodic paralysis).
**Cognition** — mental processes of perception, memory, reasoning, language; distributed cortical networks.
**Coma** — profound unresponsiveness from arousal system or widespread cortical failure.
**Conduction velocity** — speed of AP propagation; myelinated fibers faster (50–120 m/s) than unmyelinated (0.5–2 m/s).
**Consciousness** — subjective awareness; neural correlates under investigation (GNW, IIT theories).
**Corollary discharge/efference copy** — copy of motor command used to predict sensory consequences; distinguishes self-generated from external sensation.
**Corticospinal tract (CST)** — descending pathway from M1 to spinal cord; voluntary movement execution.
**Cortisol** — stress hormone from adrenal cortex; HPA axis endpoint.
**CSF (cerebrospinal fluid)** — clear fluid bathing brain/spinal cord; produced by choroid plexus; cushions and nourishes.
**Dendrite** — neuronal process receiving synaptic input; site of EPSP/IPSP integration.
**Dopamine** — monoamine neurotransmitter; reward, movement (SNc→striatum), motivation; Parkinson's deficit, schizophrenia excess hypothesis.
**Dorsal column** — ascending pathway for fine touch/vibration/proprioception; gracile/cuneate → medial lemniscus.
**EEG (electroencephalography)** — scalp recording of summed cortical postsynaptic potentials; measures synchrony.
**EMG (electromyography)** — recording of muscle electrical activity; needle (diagnostic) or surface (functional).
**Epilepsy** — recurrent unprovoked seizures from hypersynchronous neural discharge; E/I imbalance.
**Evoked potential** — stimulus-locked EEG response averaged over trials; VEP, BAER, SSEP, MEP.
**Excitotoxicity** — glutamate-driven neuronal death from Ca2+ overload; stroke, ALS, epilepsy mechanism.
**Extracellular matrix** — molecular scaffold surrounding neurons; perineuronal nets stabilize synapses.
**Fasciculation** — spontaneous muscle fiber contraction visible as twitch; denervation sign.
**GABA (γ-aminobutyric acid)** — primary inhibitory neurotransmitter; GABA_A (Cl− channel) and GABA_B (metabotropic).
**Glia** — non-neuronal cells (astrocytes, oligodendrocytes, microglia); support, myelinate, immune.
**Glutamate** — primary excitatory neurotransmitter; NMDA, AMPA, kainate receptors.
**Glymphatic system** — CSF-interstitial fluid exchange clearing metabolic waste preferentially during sleep.
**Golgi tendon organ** — Ib afferent at muscle-tendon junction detecting tension; inverse stretch reflex.
**Guillain-Barré syndrome (GBS)** — acute immune demyelinating polyneuropathy; ascending paralysis.
**Hebbian learning** — "cells that fire together wire together"; coincidence detection via NMDA.
**Hippocampus** — medial temporal structure for episodic memory formation; place cells; adult neurogenesis site.
**Homeostatic plasticity** — neurons regulate excitability to maintain stable firing rates.
**Hyperpolarization** — membrane potential more negative than rest; inhibitory.
**Hypothalamus** — diencephalic structure integrating autonomic, endocrine, behavioral functions.
**Inhibitory postsynaptic potential (IPSP)** — hyperpolarizing synaptic potential; reduces firing probability.
**Ion channel** — membrane protein selectively passing ions; voltage-gated (Na, K, Ca), ligand-gated (receptors).
**Kindling** — repeated subconvulsive stimulation producing spontaneous seizures; epileptogenesis model.
**Lacuna** — small cystic infarct in deep brain structures from small vessel disease.
**Lamina** — dorsal horn layer organization; substantia gelatinosa (II) = nociceptive processing.
**Lateral inhibition** — center-surround processing enhancing contrast in sensory systems.
**Locus coeruleus** — noradrenergic nucleus; arousal, attention, stress; LC-NE system.
**Long-term depression (LTD)** — persistent synaptic weakening; anti-Hebbian complement of LTP.
**Long-term potentiation (LTP)** — persistent synaptic strengthening; leading memory mechanism.
**Lower motor neuron (LMN)** — anterior horn cell or peripheral motor neuron; final common pathway to muscle.
**Magnetoencephalography (MEG)** — measures magnetic fields from neural currents; better source localization than EEG.
**Mechanoreceptor** — sensory receptor responding to mechanical deformation (touch, pressure, vibration).
**Melatonin** — pineal hormone; darkness signal; chronobiotic for circadian rhythm.
**Membrane potential** — voltage difference across cell membrane; ~−70 mV at rest in neurons.
**Metabotropic receptor** — G-protein-coupled receptor; slower, longer-lasting, modulatory effects.
**Microglia** — resident immune cells of CNS; surveil, prune synapses, respond to injury/infection.
**Multiple sclerosis (MS)** — autoimmune CNS demyelination; dissemination in time and space.
**Muscle spindle** — stretch receptor in muscle; Ia/II afferents; monosynaptic stretch reflex.
**Myelin** — lipid sheath (oligodendrocytes CNS, Schwann cells PNS) enabling saltatory conduction.
**Myopathy** — primary muscle disease; small polyphasic MUPs, early recruitment on EMG.
**Nernst equation** — equilibrium potential for an ion: E = (RT/zF) ln([out]/[in]).
**Neuromuscular junction (NMJ)** — synapse between motor neuron and muscle fiber; acetylcholine → nicotinic receptor.
**Neuron** — electrically excitable cell transmitting information via APs and synapses.
**Neuroplasticity** — nervous system's ability to change structure/function in response to experience.
**Neurotransmitter** — chemical messenger released at synapses (glutamate, GABA, dopamine, serotonin, ACh, etc.).
**Nociceptor** — free nerve ending responding to noxious stimuli; Aδ and C fibers.
**NREM sleep** — non-rapid eye movement sleep; N1–N3 stages; SWS = slow-wave sleep.
**Oligodendrocyte** — glial cell producing CNS myelin.
**Orexin/hypocretin** — hypothalamic neuropeptide stabilizing wakefulness; loss → narcolepsy.
**Parkinson's disease** — SNc dopaminergic degeneration; Lewy bodies; bradykinesia, rigidity, tremor.
**Penumbra** — salvageable brain tissue around stroke core; target of thrombolysis.
**Perineuronal net** — extracellular matrix sheath around parvalbumin interneurons; stabilizes circuits, closes critical periods.
**Phantom limb pain** — pain perceived in amputated limb; cortical reorganization mechanism.
**Polyphasic potential** — EMG motor unit potential with >4 phases; indicates chronic reinnervation or myopathy.
**Pons** — brainstem structure; respiratory centers, REM atonia, CN nuclei.
**Predatory/predictive processing** — brain as prediction machine minimizing prediction error.
**Presynaptic inhibition** — GABAergic control of sensory input at terminals; gates reflexes during movement.
**Proprioception** — sense of body position and movement; muscle spindles, Golgi organs, joint receptors.
**Purkinje cell** — cerebellar output neuron; inhibitory; integrates climbing + parallel fiber input.
**Rapid eye movement (REM) sleep** — desynchronized EEG, atonia, dreaming; memory/emotional processing.
**Refractory period** — absolute (no AP) and relative (stronger stimulus needed) after AP.
**Resting membrane potential** — ~−70 mV; maintained by K+ leak and Na+/K+ ATPase.
**Reticular activating system (RAS)** — brainstem arousal network; loss → coma.
**Renshaw cell** — inhibitory interneuron providing negative feedback to motor neurons.
**REM sleep behavior disorder (RBD)** — loss of REM atonia → acting out dreams; prodromal synucleinopathy.
**Saltatory conduction** — AP jumping between nodes of Ranvier; myelinated fibers conduct faster.
**Schwann cell** — PNS myelinating glial cell; guides regeneration after injury.
**Sensory homunculus** — distorted cortical map; hands/lips disproportionately large.
**Serotonin (5-HT)** — monoamine neurotransmitter; mood, appetite, sleep; SSRIs target reuptake.
**Sleep spindles** — 12–14 Hz bursts in N2; thalamic reticular nucleus generated; sensory gating.
**Slow-wave sleep (SWS)** — N3 deep sleep; delta waves; memory consolidation, GH release.
**Soma** — neuronal cell body containing nucleus and organelles.
**Somatosensory cortex** — postcentral gyrus; S1 processes touch/proprioception.
**Spinal cord** — CNS tract connecting brain to periphery; reflex arcs, CPGs.
**Status epilepticus** — seizure >5 min or recurrent without recovery; medical emergency.
**Substantia nigra** — midbrain dopamine nucleus; pars compacta (SNc) → striatum (movement); pars reticulata (SNr) → output.
**Summation** — spatial (multiple synapses) and temporal (repeated firing) — EPSP integration to reach threshold.
**Synapse** — junction between neurons; chemical (neurotransmitter) or electrical (gap junction).
**Synaptic plasticity** — activity-dependent change in synaptic strength; LTP/LTD mechanisms.
**T-type calcium channel** — low-voltage activated Ca channel; thalamic burst firing; absence seizures, sleep spindles.
**Thalamus** — sensory relay nucleus; gates information to cortex; sleep/wake control.
**Theta rhythm** — 4–8 Hz hippocampal/cortical rhythm; memory, navigation, drowsiness.
**Transcranial magnetic stimulation (TMS)** — magnetic coil inducing focal cortical stimulation; depression treatment, MEP testing.
**Trigeminal neuralgia** — paroxysmal facial pain from CN V compression; tic douloureux.
**Upper motor neuron (UMN)** — cortical or descending tract neuron; lesions → spasticity, hyperreflexia.
**Vagus nerve** — CN X; longest cranial nerve; parasympathetic innervation; VNS therapy.
**Voltage-gated channel** — opens/closes in response to membrane voltage; Na, K, Ca channels generate APs.
**Wallerian degeneration** — distal axon degeneration after proximal injury; Schwann cells guide regrowth.
**Working memory** — short-term maintenance of information; prefrontal cortex; limited capacity.

---

## DOMAIN 17 — STATUS UPDATE

**Installments complete:** Parts 001–004 (~19,000 words total)
**Coverage:** Domain charter; neuron electrophysiology; synaptic transmission; neural integration; glial cells; plasticity; brain organization; ANS; neuroendocrine; somatosensation; pain; vision; audition/vestibular; olfaction/gustation; multimodal integration; clinical neurophysiology (basic); motor control; sleep/consciousness; neurophysiology of disease; neuropharmacology; clinical neurophysiology (deep); quantitative neurophysiology; comparative neurophysiology; neuroplasticity mechanisms; synthesis; master glossary.

**Remaining for ~75,000-word target:** approximately 56,000 words across deepening passes — expanded case material, quantitative tables, historical episodes, full bibliography, cross-domain links, and additional chapters on integrative neurophysiology (brain networks, predictive processing, emotion, social neuroscience) per blueprint Ch. 12.

*End of Part 004.*
