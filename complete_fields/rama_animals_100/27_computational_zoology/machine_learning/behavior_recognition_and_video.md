---
title: Automated Behaviour Recognition from Video and Sensor Data
corpus_id: animals
domain: 27_computational_zoology
subdomain: machine_learning
topic: behavior-recognition-video
document_type: methodology
biological_scale: organismal
geographic_scope: global
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_animals_100/27_computational_zoology/machine_learning/behavior_recognition_and_video.md
---

# Automated Behaviour Recognition from Video and Sensor Data

Animal behaviour is continuous, contextual, and difficult to quantify manually at scale. Automated behaviour recognition uses computer vision, machine learning, and sensor data to classify behaviours from video, audio, or wearable sensors. It enables large-scale, long-term behavioural monitoring that would be impossible with human observation alone.

## Computer vision approaches

### Pose estimation

Pose estimation identifies the positions of body parts (joints, landmarks) in images or video. Methods include:

- **DeepLabCut**: deep learning-based pose estimation trained on user-labeled frames; widely used for animals. Outputs 2D or 3D coordinates of body parts.
- **SLEAP**: similar to DeepLabCut, optimized for multi-animal tracking.
- **OpenPose**: real-time multi-person pose estimation, adapted for animals.
- **Anipose**: 3D pose estimation from multiple camera views.

Pose data enable measurement of body posture, movement kinematics, and social interactions.

### Action recognition

Action recognition classifies behaviours (e.g., feeding, grooming, locomotion, aggression) from video sequences. Methods include:

- **Two-stream networks**: separate networks for spatial (appearance) and temporal (motion) information.
- **3D CNNs**: process video volumes directly.
- **Transformers**: capture long-range temporal dependencies.
- **Pose-based classification**: use pose sequences as input to classifiers (e.g., LSTM, transformer) to recognize behaviours.

### Object detection and tracking

Object detection (e.g., YOLO, Faster R-CNN) identifies animals in images; multi-object tracking (e.g., DeepSORT, SORT) maintains identity across frames. These are prerequisites for behaviour analysis in multi-animal scenes.

## Sensor-based approaches

### Accelerometers

Accelerometers measure body acceleration at high frequency (10–400 Hz). Machine learning classifiers (random forests, neural networks, hidden Markov models) are trained on accelerometer data paired with behavioral observations to classify activities:

- **Wildlife accelerometry**: used for whales, seals, birds, terrestrial mammals.
- **Feature extraction**: time-domain (mean, variance, skewness), frequency-domain (spectral power), and wavelet features.
- **Behavior-specific signatures**: different behaviours produce distinct acceleration patterns (e.g., flapping vs. gliding in birds, prey pursuit vs. resting in fish).

### GPS and magnetometers

GPS provides location; magnetometers provide heading. Combined with accelerometry, they enable reconstruction of movement paths and behavioural states.

### Acoustic monitoring

Passive acoustic monitoring records animal vocalizations. Machine learning classifiers identify species, individuals, and behaviours (e.g., alarm calls, mating calls, feeding sounds). Used for whales, bats, birds, and frogs.

## Training data and annotation

Supervised learning requires labeled training data:

- **Manual annotation**: human observers label behaviours in video or sensor data; time-consuming but accurate.
- **Semi-automated**: active learning prioritizes uncertain samples for human labeling.
- **Weakly supervised**: video-level labels (e.g., "this video contains feeding") without frame-level annotations.
- **Self-supervised**: learn representations from unlabeled data, then fine-tune on small labeled sets.

Data augmentation (rotation, flipping, noise, temporal shifts) expands training sets and improves robustness.

## Challenges

- **Occlusion**: animals or objects obscure body parts or behaviors.
- **Pose variation**: animals appear in different orientations and postures.
- **Individual variation**: behaviour varies across individuals, ages, and contexts.
- **Class imbalance**: rare behaviours (e.g., predation events) have few training examples.
- **Domain shift**: models trained in one environment may fail in another (different lighting, camera angle, species).
- **Temporal context**: behaviours are sequences; recognizing them requires temporal modeling.
- **Ground truth quality**: human annotations may be inconsistent or subjective.

## Applications

- **Conservation**: monitoring endangered species behaviour, detecting poaching or disturbance.
- **Agriculture**: monitoring livestock behaviour (feeding, rumination, oestrus, lameness).
- **Laboratory research**: automated scoring of behavioural assays (open field, elevated plus maze, social interaction).
- **Ecology**: studying foraging, social structure, migration, and activity patterns at scale.
- **Veterinary**: detecting pain, illness, or welfare issues from behaviour changes.

## Evaluation

- **Accuracy, precision, recall, F1 score**: standard classification metrics.
- **Confusion matrix**: identifies which behaviours are confused.
- **Cohen's kappa**: agreement with human annotations.
- **Cross-validation**: assess generalization to new data.
- **Field validation**: compare automated predictions to independent human observations in the field.

## Ethical considerations

- **Animal welfare**: automated monitoring reduces human disturbance but cameras and sensors may still affect animals.
- **Data privacy**: images and videos may contain sensitive location or identity information.
- **Bias**: models may perform differently across species, populations, or environments.
- **Interpretability**: deep learning models are black boxes; understanding why a behaviour was classified requires interpretability methods.

## References

- Mathis, A., et al. (2018). DeepLabCut: markerless pose estimation of user-defined body parts with deep learning. *Nature Neuroscience*, 21(9), 1281–1289.
- Pereira, T. D., et al. (2022). SLEAP: A deep learning system for multi-animal pose tracking. *Nature Methods*, 19(4), 486–495.
- Anderson, D. J., & Perona, P. (2014). Toward a science of computational ethology. *Neuron*, 84(1), 18–31.
- Kays, R., et al. (2015). Terrestrial animal tracking as an eye on life and planet. *Science*, 348(6240), aaa2478.
- Brown, D. D., et al. (2013). Animal behavior toolkit plus. *Behavior Research Methods*, 45(4), 1015–1024.
