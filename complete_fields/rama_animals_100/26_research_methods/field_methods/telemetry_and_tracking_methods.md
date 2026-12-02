---
title: Telemetry and Tracking Methods for Animal Movement
corpus_id: animals
domain: 26_research_methods
subdomain: field_methods
topic: telemetry-tracking
document_type: methodology
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/26_research_methods/field_methods/telemetry_and_tracking_methods.md
---

# Telemetry and Tracking Methods for Animal Movement

Telemetry is the remote measurement and transmission of biological data from animals. It allows researchers to follow individuals continuously or intermittently without recapture, record physiological parameters in the field, and reconstruct movement paths at resolutions impossible by direct observation. The method has transformed movement ecology, conservation, and behavioural research.

## Radio telemetry

Radio telemetry uses very high frequency (VHF, ~30–300 MHz) transmitters implanted or attached to animals; receivers detect the signal strength and direction. VHF is simple, cheap, and works in dense habitat, but requires an observer to triangulate positions manually, typically yielding a handful of locations per day. It is still used for small mammals, reptiles, and birds in forested terrain.

## Very high frequency (VHF) satellite and GPS telemetry

- **ARGOS satellite telemetry**: transmitters send signals to polar-orbiting satellites; locations are estimated from Doppler shifts. Accuracy is typically several hundred metres to kilometres, adequate for large-ranging species (whales, albatrosses, sea turtles) but too coarse for fine-scale habitat use.
- **GPS telemetry**: on-board GPS receivers record positions (often ±5–10 m) and transmit via satellite (ARGOS, Iridium) or GSM/cellular networks, or store data for later retrieval (GPS loggers). Modern GPS tags weigh a few grams and can record high-frequency fixes, dive profiles, and acceleration data.
- **Fastloc GPS**: fixes position only when the animal surfaces, extending battery life for marine animals.

## Accelerometers, gyroscopes, and magnetometers

Accelerometers measure acceleration along one to three axes, typically at 1–400 Hz. They record body posture, movement intensity, and — with machine-learning classification — specific behaviours (feeding, resting, flight, prey capture). When combined with GPS or VHF positions, they provide a full picture of where and what an animal is doing. Magnetometers add heading; gyroscopes add rotation.

## Pressure and depth sensors

Time-depth recorders (TDRs) and pressure sensors record diving behaviour in marine animals. They measure depth, dive duration, bottom time, and ascent/descent rates, enabling estimates of foraging effort, prey pursuit, and physiological limits. Modern archival tags also record temperature, light level (for geolocation), and accelerometry.

## Acoustic telemetry

Acoustic tags emit coded ultrasonic or audible pulses detected by an array of underwater receivers (hydrophones). The detection times and receiver locations allow reconstruction of 3D or 2D movement paths in aquatic environments. Vemco VR2/VR3 systems are standard for fish, sharks, marine mammals, and sea turtles. Passive acoustic monitoring (listening stations) records the sounds animals produce — calls, clicks, songs — and is used for whales, bats, and frogs.

## Stable isotope and geolocation analysis

Light-level geolocation uses archival tags that record ambient light to estimate latitude and longitude from day length and timing; it is less accurate than GPS but works for small seabirds and turtles where GPS is too heavy. Stable isotope ratios (δ13C, δ15N, δ2H, δ18O) in tissues record diet, trophic level, and geographic origin over different time scales depending on the tissue turnover rate.

## Tag attachment methods

- **Implantation**: surgical or syringe implantation of transmitters in body cavity or under skin; standard for fish, small mammals, and some birds. Requires anaesthesia and aseptic technique.
- **External attachment**: glue, harness, collar, fin clamp, or tag on the shell/feathers. Less invasive but can affect hydrodynamics, thermoregulation, or social behaviour.
- **Harnesses**: for birds and mammals, must be sized to allow growth and natural movement; poorly fitted harnesses cause injury.
- **Ecosystem tags**: tags that also record environmental data (temperature, depth, light) to contextualize movement.

## Ethical and welfare considerations

All telemetry requires permits and ethical approval. Key welfare issues:

- **Tag mass and drag**: tags should not exceed ~3–5% of body mass (convention varies; some guidelines suggest less); drag from external tags can increase energy expenditure by measurable amounts in flying and swimming animals.
- **Attachment duration**: tags should be programmed to detach or be recoverable before battery depletion causes long-term encumbrance.
- **Surgical implantation**: requires training, aseptic conditions, and appropriate anaesthesia; infection risk must be minimized.
- **Stress of capture**: the capture event often causes more stress than the tag itself; handling time should be minimized.
- **Data security**: for endangered species, location data must be protected to prevent poaching.

## Data processing and analysis

Raw telemetry data require substantial processing: filtering impossible locations (teleportation errors), interpolating gaps, classifying behavioural states from accelerometry, and extracting movement metrics (step length, turning angle, home-range size, migration timing). Home-range estimators include minimum convex polygon (MCP), kernel density, and Brownian bridge movement models. State-space models (e.g., hidden Markov models) are increasingly used to infer behavioural states and account for location error.

## Applications

- **Conservation**: identifying critical habitat, migration corridors, bycatch hotspots, and human–wildlife conflict zones.
- **Behaviour**: studying foraging, social structure, parental care, and responses to disturbance.
- **Physiology**: linking movement to energy expenditure, diving limits, and thermoregulation.
- **Management**: bycatch mitigation, protected-area design, and harvest quotas.

## Common pitfalls

- Over-interpreting short tracks as representative of annual patterns.
- Ignoring tag-induced bias (drag, mass, behaviour change).
- Treating GPS locations as exact without accounting for error.
- Comparing tracks across tag types with different accuracies.
- Failing to account for duty cycling (tags that record intermittently).
- Not reporting tag mass, attachment method, and duty cycle in publications.

## References

- Cooke, S. J., Hinch, S. G., Wikelski, M., Andrews, R. D., Kuparinen, A., & Farrell, A. P. (2004). Biotelemetry: a mechanistic approach to ecology. *Marine Ecology Progress Series*, 268, 299–300.
- Kays, R., Crofoot, M. C., Jin, L., & Wikelski, M. (2015). Terrestrial animal tracking as an eye on life and planet. *Science*, 348(6240), aaa2478.
- Nathan, R., et al. (2008). A movement ecology paradigm for unifying organismal movement research. *Proceedings of the National Academy of Sciences*, 105(49), 19052–19059.
- Hussey, N. E., et al. (2015). Aquatic animal telemetry: a panoramic window into the underwater world. *Science*, 348(6240), aaa2471.
- Hebblewhite, M., & Haydon, D. T. (2010). Matching tools to objectives in movement-based studies. *Journal of Animal Ecology*, 79(3), 626–636.
