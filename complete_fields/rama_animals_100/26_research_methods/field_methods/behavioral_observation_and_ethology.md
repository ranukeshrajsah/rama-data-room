---
title: Behavioural Observation and Ethology Methods
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: behavioural-observation-ethology
document_type: methodology
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/behavioral_observation_and_ethology.md
---

# Behavioural Observation and Ethology Methods

Ethology — the scientific study of animal behaviour — depends on systematic observation that converts behaviour into quantifiable data. The core challenge is that behaviour is continuous, contextual, and often subtle; methods must define what is being measured, under what conditions, and with what sampling effort, so that patterns can be compared across individuals, groups, and studies.

## Defining the research question

Behavioural questions fall into several types: descriptive (what does the animal do?), comparative (how does behaviour vary across species, populations, or contexts?), causal (what triggers or maintains the behaviour?), and functional (what is the behaviour for?). Each requires different methods. A question about "what proportion of time do individuals spend feeding?" needs scan sampling; a question about "what sequence of movements leads to prey capture?" needs continuous or focal recording.

## Sampling methods

### Ad libitum sampling

The observer records whatever behaviour is most salient or convenient. Ad libitum sampling is useful for discovering the behavioural repertoire and for rare events, but it is biased toward conspicuous, long-lasting, or easily seen behaviours and cannot estimate time budgets. It should be used for hypothesis generation, not quantitative inference.

### Focal-animal sampling

One individual is followed continuously for a defined period, and all its behaviours are recorded. Focal sampling is the standard for detailed behavioural sequences, social interactions, and individual differences. It requires that the focal animal be observable for the entire focal period; lost observation time must be recorded.

### Instantaneous (scan) sampling

At predetermined intervals (e.g., every 30 seconds), the observer records the behaviour of each individual in a group at that instant. Scan sampling is efficient for group-level activity budgets and social networks, but it can miss brief events and requires that all individuals be scannable simultaneously (or scanned in rapid rotation with the rotation order randomised).

### Behaviour sampling

The observer records every occurrence of a predefined behaviour regardless of which individual performs it. Useful for rare but important events (aggression, mating, alarm calls) and for events that are too brief for scan sampling.

### All-occurrences sampling

A hybrid: all occurrences of specific behaviours are recorded for all individuals, while background behaviours use scan or focal sampling. Used when both rare events and activity budgets are needed.

## Recording behaviour

### Ethograms

An ethogram is a catalogue of the behaviours of a species or study population, each defined by observable criteria (posture, movement, context). A good ethogram is exhaustive enough to cover the behavioural repertoire but specific enough that independent observers can apply it consistently. Ethograms should be developed during pilot observation and refined as new behaviours are discovered.

### Continuous vs. interval recording

Continuous recording captures every behaviour with onset and offset times, enabling sequence analysis and duration measurement. Interval recording samples at fixed time points (like scan sampling but for focal animals). Continuous recording is more demanding but necessary for studying rapid sequences, latency, and temporal patterns.

### Sequence and transition analysis

Behaviours often occur in sequences (e.g., approach → display → chase → retreat). Markov-chain or sequence-analysis methods quantify transition probabilities between behaviours, revealing stereotyped patterns that may indicate underlying mechanisms (e.g., fixed action patterns, motivational states).

### Latency and duration measures

Latency (time from stimulus to response) and duration (how long a behaviour lasts) are fundamental measures. They require precise timing and clear operational definitions of onset and offset.

## Observer effects and bias

Observers can alter animal behaviour through presence, smell, noise, or clothing. Habituation — animals becoming used to the observer — reduces but does not eliminate this effect. Key practices:

- Minimize disturbance: use blinds, remote cameras, or habituation periods.
- Rotate observers to avoid individual bias.
- Quantify inter-observer reliability (e.g., Cohen's kappa for categorical agreement, intraclass correlation for continuous measures).
- Record observer identity with each observation.
- Use remote methods (camera traps, audio recorders) when direct presence is disruptive.

## Remote and automated observation

Camera traps, audio recorders, drone footage, and wearable sensors (accelerometers, GPS) extend observation beyond human presence. These methods generate large datasets that require automated or semi-automated analysis — see `27_computational_zoology/machine_learning/behavior_recognition_and_video.md`.

## Experimental manipulation of behaviour

Behavioural experiments test causal hypotheses by manipulating stimuli or environments:

- **Choice tests**: presenting animals with options (food types, habitats, mates, objects) to measure preference.
- **Playback experiments**: broadcasting recorded sounds (alarm calls, mating calls, heterospecific vocalizations) to test responses.
- **Model presentations**: using dummies, decoys, or robotic models to isolate specific visual or behavioural cues.
- **Food deprivation or provisioning**: manipulating resource availability to test foraging decisions and territoriality (with ethical constraints).
- **Social manipulations**: temporary removal or addition of individuals to test dominance, cooperation, or parental care (requires careful ethics review).

All manipulations must be justified ethically, minimize harm, and include controls.

## Cognitive testing methods

For questions about learning, memory, problem-solving, and cognition, standardized tests include:

- **Operant conditioning**: lever pressing, key pecking, nose poking for rewards; measures learning rate, discrimination, reversal learning.
- **Spatial memory tasks**: radial arm mazes, T-mazes, cache-recovery tasks (e.g., Clark's nutcracker, scrub jays).
- **Tool-use tests**: presenting problems requiring tool modification or selection (e.g., corvids, primates, octopuses).
- **Mirror self-recognition**: the mark test, controversial and taxonomically limited.
- **Social cognition**: theory-of-mind tasks, imitation, teaching, deception studies.

Cognitive claims must be calibrated: performance on a task does not prove a specific cognitive mechanism, and absence of evidence for a capability is not evidence of absence.

## Comparative and evolutionary approaches

Comparative methods treat species as data points to test hypotheses about evolution: phylogenetic comparative methods account for shared ancestry when correlating traits across species; behavioural phylogenies reconstruct the evolutionary history of behavioural traits; convergent evolution studies compare unrelated species facing similar ecological challenges.

## Data management and analysis

Behavioural data are often multivariate, temporal, and non-independent. Standard analyses include generalized linear mixed models (GLMMs) for activity budgets, survival analysis for durations, Markov models for sequences, and network analysis for social structure. Reproducibility requires sharing ethograms, raw data, and analysis code.

## Common pitfalls

- Using ad libitum data for quantitative claims.
- Ignoring observer effects or failing to quantify inter-observer reliability.
- Confusing correlation with causation in observational data.
- Over-interpreting single observations as species-typical behaviour.
- Anthropomorphizing cognition or emotion without evidence.
- Failing to record context (time, weather, social composition) that may explain behaviour.

## References

- Altmann, J. (1974). Observational study of behavior: sampling methods. *Behaviour*, 49(3–4), 227–267.
- Martin, P., & Bateson, P. (2007). *Measuring Behaviour: An Introductory Guide* (3rd ed.). Cambridge University Press.
- Lehner, P. N. (1996). *Handbook of Ethological Methods* (2nd ed.). Cambridge University Press.
- Tomasello, M., & Call, J. (1997). *Primate Cognition*. Oxford University Press.
- Shettleworth, S. J. (2010). *Cognition, Evolution, and Behavior* (2nd ed.). Oxford University Press.
