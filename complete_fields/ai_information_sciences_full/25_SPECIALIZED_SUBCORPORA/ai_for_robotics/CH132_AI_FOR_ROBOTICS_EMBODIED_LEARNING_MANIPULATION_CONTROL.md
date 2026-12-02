---
domain_id: AIIS-25-132
title: AI for Robotics — Embodied Learning, Manipulation, Navigation and Robot Foundation Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [AI for robotics, embodied AI, robot learning, manipulation, vision-language-action models, imitation learning, reinforcement learning robotics, humanoid robots]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/ai_for_robotics/CH132_AI_FOR_ROBOTICS_EMBODIED_LEARNING_MANIPULATION_CONTROL.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Robotics — Embodied Learning, Manipulation, Navigation and Robot Foundation Models

## Abstract

AI for robotics applies machine learning to enable robots to perceive, reason, plan and act in physical environments — the domain of *embodied intelligence*. The field has been transformed by three converging trends: (1) *learning-based control* replacing hand-engineered pipelines with data-driven policies (imitation learning, reinforcement learning, diffusion policies); (2) *vision-language-action* (VLA) models that ground language instructions in robot actions (RT-2, OpenVLA, π0); and (3) *foundation models for robotics* — large pretrained models enabling general-purpose robot control. Landmark systems include OpenAI's Dactyl (dexterous manipulation, 2018–2020), Google DeepMind's RT-1/RT-2 (vision-language-action models), Physical Intelligence's π0 (generalist robot policy), Tesla Optimus and Figure humanoid robots, and Mobile ALOHA (low-cost mobile manipulation). The evidence base is [ESTABLISHED] for narrow, well-defined robotic tasks (pick-and-place, locomotion, warehouse automation) and for learning-based methods outperforming classical approaches in specific settings; it is [EMERGING] for general-purpose robot foundation models and humanoid robots performing diverse tasks; and claims of human-level robotic generality are [CONTESTED] — current systems excel at specific tasks but struggle with novel situations, long-horizon planning and robust real-world deployment. Open problems include sim-to-real transfer, sample efficiency, generalization to novel objects/tasks, safe human-robot interaction, and the path toward general-purpose embodied AI.

## Keywords

AI for robotics, embodied AI, robot learning, manipulation, vision-language-action, imitation learning, reinforcement learning, humanoid robots, robot foundation models

## 1. Motivation and the Embodiment Thesis

Robotics is the ultimate test of AI: physical interaction requires perception, reasoning, planning and action in real-world environments with noise, uncertainty and physical constraints [ESTABLISHED]. The *embodiment thesis* argues that intelligence is fundamentally shaped by physical interaction — an agent that acts in the world develops different (and arguably deeper) understanding than one that only processes data [CONTESTED]. Robotics provides a proving ground for AI capabilities: perception (vision, touch, proprioception), decision-making under uncertainty, sequential planning, motor control, and human-robot interaction [ESTABLISHED].

The field has evolved from *classical robotics* (model-based control, hand-engineered perception/planning) to *learning-based robotics* (data-driven policies, end-to-end learning) and now to *robot foundation models* (large pretrained models enabling general-purpose control) [HISTORICAL]. The stakes are high — robots that work in homes, hospitals, warehouses and factories could transform labor, but failures can cause physical harm [ESTABLISHED].

## 2. Robot Learning Paradigms

Modern robot learning uses several paradigms [ESTABLISHED]. *Imitation learning* (behavioral cloning): learning policies from expert demonstrations — teleoperation, human video, or kinesthetic teaching [ESTABLISHED]. *Reinforcement learning*: learning policies through trial-and-error reward maximization — successful for locomotion, manipulation, and game-playing but sample-inefficient in physical robots [ESTABLISHED]. *Diffusion policies*: modeling action distributions as diffusion processes — achieving state-of-the-art manipulation performance (Chi et al., 2023) [ESTABLISHED]. *Inverse reinforcement learning*: inferring reward functions from demonstrations [ESTABLISHED]. *World models*: learning predictive models of environment dynamics for planning and imagination (Dreamer, Genie) [EMERGING].

*Sample efficiency* is the central challenge: physical robots are expensive, slow and potentially dangerous — collecting training data is costly compared to digital domains [ESTABLISHED]. Solutions include *simulation* (training in simulated environments then transferring — sim2real), *teleoperation* (human demonstrations), *self-supervised learning* (learning from unlabeled experience), and *pretrained models* (leveraging internet-scale data) [ESTABLISHED]. *Sim-to-real transfer* — bridging the gap between simulation and reality — remains a key challenge despite domain randomization and system identification advances [CONTESTED].

## 3. Vision-Language-Action Models and Robot Foundation Models

The breakthrough of the 2020s is *vision-language-action* (VLA) models — large models that take visual observations and language instructions as input and output robot actions [ESTABLISHED]. *RT-1* (Brohan et al., 2023) demonstrated that a transformer trained on diverse robot data could perform many manipulation tasks; *RT-2* (Brohan et al., 2023) extended this by co-fine-tuning on internet-scale vision-language data and robot data, enabling semantic reasoning and generalization to novel objects/instructions [ESTABLISHED]. *OpenVLA* (Kim et al., 2024) provides an open-source VLA model; *π0* (Physical Intelligence, 2024) is a generalist robot policy handling diverse tasks across embodiments [ESTABLISHED].

VLA models leverage *transfer learning* from vision-language pretraining: the model already "knows" what objects are, what instructions mean, and how they relate — enabling generalization to novel objects and tasks without robot-specific training [ESTABLISHED]. This is the *robot foundation model* paradigm: large pretrained models fine-tuned for robot control [EMERGING]. Challenges include: *action representation* (how to output continuous motor commands), *real-time inference* (latency requirements), *safety* (ensuring actions don't cause harm), and *evaluation* (measuring generalization vs. memorization) [ESTABLISHED].

## 4. Manipulation and Dexterous Control

Manipulation — grasping, moving, and manipulating objects — is a core robotic capability [ESTABLISHED]. Classical approaches used analytical grasp planning and motion planning; learning-based approaches train policies from demonstrations or RL [ESTABLISHED]. *Parallel grippers* handle simple pick-and-place; *multi-fingered hands* enable dexterous manipulation (in-hand manipulation, tool use) but are harder to control [ESTABLISHED]. *Diffusion policies* (Chi et al., 2023) model action distributions for robust manipulation under uncertainty [ESTABLISHED]. *Dexterous hands*: OpenAI's Dactyl (Andrychowicz et al., 2020) demonstrated RL-trained manipulation of a Shadow Hand solving a Rubik's cube — a landmark in dexterous control [ESTABLISHED]. *Tactile sensing* — touch feedback — is increasingly important for manipulation, enabling grip adjustment and object property inference [EMERGING].

Challenges include: *deformable objects* (cloth, rope, food), *transparent/reflective objects*, *cluttered environments*, *precision requirements*, and *tool use* (using objects to manipulate other objects) [ESTABLISHED]. *Long-horizon manipulation* — multi-step tasks requiring planning and memory — remains difficult [EMERGING].

## 5. Navigation and Mobile Robotics

Navigation — moving through environments to reach goals — is well-developed for structured settings but challenging in unstructured environments [ESTABLISHED]. *Classical navigation*: SLAM (simultaneous localization and mapping), path planning (A*, RRT), obstacle avoidance — mature for warehouses, offices, homes [ESTABLISHED]. *Learning-based navigation*: end-to-end policies learning from experience — visual navigation, semantic navigation ("go to the kitchen"), vision-language navigation (VLN) [ESTABLISHED]. *Legged robots*: quadrupeds (Spot, ANYmal) and humanoids navigate complex terrain using learned locomotion policies [ESTABLISHED]. *Drones*: autonomous flight, inspection, delivery — increasingly capable but facing regulatory constraints [ESTABLISHED].

*Vision-language navigation* (VLN) — following natural language instructions through environments — is an active research area combining language understanding with spatial reasoning [ESTABLISHED]. *Social navigation* — navigating among humans safely and naturally — is critical for service robots [ESTABLISHED]. *Sim-to-real for navigation* — transferring navigation policies from simulation to real robots — is more tractable than manipulation but still challenging [ESTABLISHED].

## 6. Humanoid Robots and General-Purpose Embodiment

Humanoid robots — machines with human-like form — represent the most ambitious goal of robotics [EMERGING]. *Tesla Optimus*, *Figure AI*, *Agility Robotics*, *Boston Dynamics Atlas*, *Unitree* — companies developing humanoid robots for manufacturing, logistics, and eventually homes [EMERGING]. Humanoids offer advantages: human environments are designed for human form; humanoid hands enable tool use; humanoid locomotion handles stairs, ladders, uneven terrain [ESTABLISHED]. Challenges include: *mechanical complexity* (hundreds of actuators, sensors), *control difficulty* (balancing, whole-body coordination), *cost* (currently $100K+), and *reliability* (MTBF requirements for commercial deployment) [ESTABLISHED].

Recent demonstrations show humanoids performing impressive tasks — walking, dancing, basic manipulation — but reliable, safe, general-purpose humanoid operation remains years away [CONTESTED]. The *embodiment advantage* — whether humanoid form is necessary or merely convenient — is debated [CONTESTED]. *Humanoid foundation models* — VLA models trained on humanoid data — are emerging [EMERGING].

## 7. Simulation, Digital Twins and Sim-to-Real

Simulation is essential for robot learning — providing scalable, safe, cheap training data [ESTABLISHED]. *Robot simulators*: MuJoCo, Isaac Sim, Gazebo, PyBullet, Habitat, AI2-THOR — physics-accurate simulation for training and testing [ESTABLISHED]. *Domain randomization*: varying simulation parameters (textures, lighting, dynamics) to improve real-world transfer [ESTABLISHED]. *Digital twins*: virtual replicas of specific robots or environments for testing and optimization [EMERGING]. *Sim-to-real gap*: the performance drop when transferring from simulation to reality — caused by physics inaccuracies, sensor noise, and environmental differences [ESTABLISHED]. Mitigations include domain randomization, system identification (calibrating simulation to real robot), real-world fine-tuning, and robust policy learning [ESTABLISHED].

*World models* — learned simulators predicting environment dynamics — offer an alternative to physics simulation: Dreamer learns world models for imagination-based planning; Genie generates interactive environments from video [EMERGING]. The *sim-to-real* problem remains a key bottleneck for deploying learned robot policies at scale [CONTESTED].

## 8. Human-Robot Interaction and Collaboration

Robots increasingly interact with humans — requiring safe, natural, intuitive collaboration [ESTABLISHED]. *Physical HRI*: robots working alongside humans — collaborative robots (cobots) in manufacturing, service robots in homes/hospitals [ESTABLISHED]. *Social HRI*: robots understanding social cues — gaze, gesture, speech, emotion — for natural interaction [ESTABLISHED]. *Shared autonomy*: humans and robots sharing control — e.g., teleoperation with AI assistance, collaborative manipulation [ESTABLISHED]. *Safety*: ensuring robots don't harm humans — via collision avoidance, force limiting, safe motion planning, and compliance control [ESTABLISHED].

Challenges include: *trust* (humans trusting robots appropriately), *predictability* (robots behaving understandably), *intent communication* (robots signaling what they're about to do), and *failure handling* (graceful degradation when things go wrong) [ESTABLISHED]. *LLM-enabled HRI* — robots understanding natural language instructions and explaining their actions — is emerging (Chapter 128; AIIS-25-128) [EMERGING].

## 9. Applications and Deployment Evidence

Robot learning is deployed across industries [ESTABLISHED]. *Manufacturing*: robotic arms for assembly, welding, painting — increasingly using learning for flexible manufacturing; Amazon Robotics, Tesla factories [ESTABLISHED]. *Logistics*: warehouse robots (Kiva/Amazon), autonomous forklifts, delivery robots [ESTABLISHED]. *Healthcare*: surgical robots (da Vinci), rehabilitation robots, hospital logistics [ESTABLISHED]. *Agriculture*: autonomous tractors, harvesting robots, drone crop monitoring [ESTABLISHED]. *Retail*: inventory robots, checkout-free stores (Amazon Go) [ESTABLISHED]. *Homes*: robot vacuums (Roomba), lawn mowers, companionship robots — limited but growing [ESTABLISHED]. *Exploration*: planetary rovers, search-and-rescue robots, underwater robots [ESTABLISHED].

The most successful deployments are *structured* environments (warehouses, factories) with limited variability; *unstructured* environments (homes, offices) remain challenging [ESTABLISHED]. Learning-based methods are increasingly deployed but often combined with classical methods for reliability [ESTABLISHED].

## 10. Evaluation and Benchmarks

Robot learning evaluation is challenging because success depends on physical execution, not just output prediction [ESTABLISHED]. *Simulation benchmarks*: RLBench, ManiSkill, Habitat, AI2-THOR — standardized tasks in simulation [ESTABLISHED]. *Real-world benchmarks*: Real-World RL, real robot evaluation suites — testing on physical hardware [ESTABLISHED]. *Task success rate*: percentage of trials achieving the goal — the primary metric [ESTABLISHED]. *Generalization*: performance on novel objects, scenes, instructions — testing beyond training distribution [ESTABLISHED]. *Efficiency*: sample efficiency (data required), energy consumption, execution time [ESTABLISHED]. *Safety*: collision rates, force limits, failure modes [ESTABLISHED].

*Sim-to-real evaluation* — measuring simulation-trained policies on real robots — is essential but expensive [ESTABLISHED]. *Long-horizon evaluation* — multi-step tasks requiring sustained performance — is harder than single-step benchmarks [EMERGING]. *Human evaluation* — user satisfaction, trust, perceived safety — captures dimensions automated metrics miss [CONTESTED].

## 11. Limitations and Open Problems

Robot learning faces fundamental limitations [ESTABLISHED]. *Sample efficiency*: physical data collection is expensive; sim-to-real transfer is imperfect [ESTABLISHED]. *Generalization*: policies trained on specific objects/tasks fail on novel ones; VLA models improve but don't solve generalization [CONTESTED]. *Reliability*: robots fail unpredictably; long-horizon tasks compound errors [ESTABLISHED]. *Safety*: ensuring safe operation around humans and in unstructured environments is hard [ESTABLISHED]. *Hardware*: robots are expensive, fragile, and require maintenance — limiting deployment scale [ESTABLISHED]. *Evaluation*: real-world testing is expensive and slow; simulation doesn't capture all real-world complexity [CONTESTED].

Open problems [EMERGING]: general-purpose robot foundation models; sample-efficient learning; robust sim-to-real transfer; safe human-robot collaboration; long-horizon planning and memory; dexterous manipulation of deformable objects; and the path toward truly general-purpose embodied AI.

## 12. Algorithmic Details

*Vision-Language-Action models* typically combine: (1) a vision encoder (e.g., ViT, SigLIP) processing camera images into visual tokens; (2) a language model backbone (e.g., Llama, PaLM) processing instruction text; (3) an action decoder mapping the combined representation to robot actions — either as discrete tokens (RT-2) or continuous values (π0 uses flow matching for action generation) [ESTABLISHED]. RT-2's key innovation was co-fine-tuning on web-scale vision-language data and robot data, enabling semantic generalization — the model "knows" what a "cup" is from internet data and can manipulate novel cups [ESTABLISHED].

*Diffusion policies* model the action distribution $p(a|o)$ as a diffusion process: forward process adds noise to actions; reverse process denoises conditioned on observation $o$ — enabling multimodal action distributions and robust handling of uncertainty [ESTABLISHED]. The loss is $\mathbb{E}_{t,\epsilon}\|\epsilon - \epsilon_\theta(a_t, o, t)\|^2$ where $a_t$ is the noised action at timestep $t$ [ESTABLISHED].

*Imitation learning* minimizes the divergence between expert and learned action distributions: $\mathcal{L} = \mathbb{E}_{(o,a)\sim D}[-\log \pi_\theta(a|o)]$ for behavioral cloning, or DAgger-style iterative data collection for distribution matching [ESTABLISHED]. *RL for robotics* uses PPO, SAC, or TD3 with reward functions — sample-inefficient in physical robots but effective in simulation [ESTABLISHED].

## 13. Robot Hardware and Platforms

Robot hardware spans diverse morphologies [ESTABLISHED]. *Manipulators*: industrial arms (KUKA, FANUC, ABB), collaborative arms (Universal Robots, Franka), mobile manipulators (Stretch, Hello Robot) [ESTABLISHED]. *Mobile platforms*: wheeled robots (Clearpath, Husky), quadrupeds (Spot, ANYmal, Unitree Go2), humanoids (Atlas, Optimus, Figure, Unitree G1/H1) [ESTABLISHED]. *Drones*: quadcopters for inspection, delivery, agriculture [ESTABLISHED]. *End-effectors*: parallel grippers, multi-fingered hands (Shadow Hand, Allegro, LEAP), vacuum/gripper hybrids, soft grippers [ESTABLISHED]. *Sensors*: RGB cameras, depth sensors (RealSense, ZED), lidar, tactile sensors, force/torque sensors, IMUs, microphones [ESTABLISHED].

Hardware capabilities vary enormously — from $10K consumer robots (Roomba, Reachy) to $100K+ industrial/humanoid systems — affecting which learning approaches are practical [ESTABLISHED]. *Low-cost platforms* (Mobile ALOHA at ~$20K, LeRobot at ~$2K) are democratizing robot learning research [ESTABLISHED]. *Open hardware* (LeRobot, Robotis, Unitree) enables academic access [ESTABLISHED].

## 14. Data and Learning Infrastructure

Robot learning depends on data infrastructure [ESTABLISHED]. *Teleoperation*: human operators control robots to collect demonstrations — scalable but requires skilled operators and hardware [ESTABLISHED]. *Ego-centric video*: human activity videos (Ego4D, Something-Something) provide large-scale manipulation data — though transferring from human to robot is non-trivial [ESTABLISHED]. *Simulation data*: physics simulators generate unlimited training data — but sim-to-real gap limits transfer [ESTABLISHED]. *Real-world datasets*: Open X-Embodiment (RT-X, 2023) aggregates data from 22 robot embodiments — a landmark dataset for cross-embodiment learning [ESTABLISHED]. *Fleet learning*: collecting data from deployed robot fleets — improving models through aggregated experience [EMERGING].

The data challenge is unique to robotics: physical interaction data is expensive, slow to collect, and hard to scale — unlike internet text/images [ESTABLISHED]. *Data efficiency* — learning from limited demonstrations — is a key research focus [ESTABLISHED]. *Pretraining* on diverse robot data then *fine-tuning* on specific tasks is the emerging paradigm (RT-X, OpenVLA) [EMERGING].

## 15. Safety and Reliability Engineering

Robot safety is critical — physical robots can cause real harm [ESTABLISHED]. *Functional safety*: ISO 10218, ISO/TS 15066 standards for industrial robots; safety-rated monitored stops, speed limits, workspace restrictions [ESTABLISHED]. *Human-robot collaboration*: power and force limiting, collision detection, safe motion planning — enabling close human-robot work [ESTABLISHED]. *Learning-based safety*: uncertainty estimation, out-of-distribution detection, safe reinforcement learning — ensuring learned policies don't take dangerous actions [EMERGING]. *Fail-safe mechanisms*: emergency stops, watchdog timers, redundant sensors — hardware-level safety independent of AI [ESTABLISHED]. *Verification*: formal methods for verifying robot control policies — emerging research area [EMERGING].

*Reliability* for commercial deployment requires MTBF (mean time between failures) measured in thousands of hours — current learning-based robots fall short [CONTESTED]. *Graceful degradation* — robots that fail safely when uncertain — is a key research area [EMERGING]. The safety challenge is that learning-based systems are less predictable than classical controllers — requiring new assurance approaches [CONTESTED].

## 16. Historical Development and Comparative Positioning

Robot learning has evolved through distinct phases [HISTORICAL]. *Classical robotics* (1980s–2000s): model-based control, hand-engineered perception/planning — reliable but brittle. *Reinforcement learning* (1990s–2010s): RL for locomotion, manipulation — sample-inefficient but flexible. *Deep learning era* (2010s): CNNs for vision, deep RL for control — breakthroughs in Atari, Go, and robotic grasping. *Imitation learning* (2010s–present): learning from demonstrations — practical for manipulation. *Foundation models* (2020s–present): RT-1/RT-2, OpenVLA, π0 — large pretrained models for general-purpose control [HISTORICAL].

Comparatively, robotics is the most *embodied* AI domain — intelligence must connect to physical action, not just data processing [ESTABLISHED]. The field is converging toward *generalist* robots — single systems handling diverse tasks across environments — analogous to foundation models in language/vision [EMERGING].

## 17. Robot Foundation Models and the Generalist Vision

The emerging paradigm is *robot foundation models* — large pretrained models that can control diverse robots across diverse tasks with minimal fine-tuning [EMERGING]. RT-X (Open X-Embodiment, 2023) trained on data from 22 robot embodiments, demonstrating cross-embodiment transfer; π0 (Physical Intelligence, 2024) is a generalist policy handling diverse manipulation tasks; Gemini Robotics (Google, 2025) integrates VLM reasoning with robot control [EMERGING]. These models leverage *transfer learning* from both internet-scale vision-language data and aggregated robot data — the robot equivalent of LLM pretraining [EMERGING].

The *generalist* vision — a single robot model handling any task in any environment — mirrors the foundation model revolution in language and vision [EMERGING]. Challenges include: *action space diversity* (different robots have different actuators), *embodiment gap* (transferring between morphologies), *real-time constraints* (low-latency inference required), and *safety* (generalist systems have broader failure modes) [ESTABLISHED]. Whether robot foundation models will achieve the generality of LLMs — or whether embodiment makes generalization fundamentally harder — is an open [CONTESTED] question. The field is at an inflection point analogous to early LLM development [HYPOTHESIS].

## 18. Relation to Other Corpus Areas

AI for Robotics intersects Robotics and Embodied Intelligence (Division 11, Chapters 56–60), Agentic AI (Chapter 128; AIIS-25-128 — LLM-controlled robots), Multimodal AI (Chapter 129; AIIS-25-129 — vision-language models), Scientific AI (Chapter 126; AIIS-25-126 — automated labs), Edge AI (Chapter 125; AIIS-25-125 — embedded inference), and Trustworthy AI (Chapter 123; AIIS-25-123 — safety). It is the physical embodiment of AI.

## 19. Synthesis and Implications for Practice

For practitioners, robot learning is most valuable in structured, repetitive environments — warehouses, factories, laboratories — where variability is bounded and failure costs are manageable [ESTABLISHED]. Teams should start with simulation for policy development, validate extensively in controlled real-world settings, and deploy with human oversight for high-stakes tasks [ESTABLISHED]. Sim-to-real transfer requires domain randomization, system identification, and real-world fine-tuning — budget for this engineering effort [ESTABLISHED].

For researchers, the frontier is generalization — policies that handle novel objects, environments, and instructions — and sample efficiency, since physical data collection remains the bottleneck [EMERGING]. VLA models and robot foundation models offer the most promising path to general-purpose robotics, but reliability and safety at scale remain unproven [CONTESTED].

The deepest implication is societal: robots that work alongside humans could transform labor, but the transition requires careful governance — ensuring benefits are shared, safety is prioritized, and human dignity is preserved [CONTESTED].

## Conclusion / Synthesis

AI for robotics is transforming from narrow, task-specific systems to general-purpose embodied intelligence. Its [ESTABLISHED] achievements — learning-based manipulation, navigation, warehouse automation — demonstrate that robots can perform useful work in structured environments. Its [EMERGING] frontier — vision-language-action models, humanoid robots, robot foundation models — promises broader generalization and capability. Its [CONTESTED] question is how far current approaches can scale to human-level robotic generality — and whether the embodiment thesis holds that physical interaction is necessary for true intelligence. For the corpus, AI for robotics represents the frontier of embodied AI and the ultimate test of intelligent systems.

## Cross-References

- Chapter 56 (Robotics Foundations; AIIS-11-056) — kinematics, dynamics, control
- Chapter 57 (Intelligent Robotics; AIIS-11-057) — perception-action, learning
- Chapter 58 (Embodied Intelligence; AIIS-11-058) — embodied cognition
- Chapter 60 (Simulation and Sim2Real; AIIS-11-060) — simulation for robot learning
- Chapter 128 (Agentic AI; AIIS-25-128) — LLM-controlled robots
- Chapter 129 (Multimodal AI; AIIS-25-129) — vision-language models
- Chapter 125 (Edge AI; AIIS-25-125) — embedded robotic inference

## References / Further Reading

- Brohan, A. et al. (2023). "RT-1: Robotics transformer for real-world control at scale." RSS 2023.
- Brohan, A. et al. (2023). "RT-2: Vision-language-action models transfer web knowledge to robotic control." arXiv:2307.15818.
- Kim, M. J. et al. (2024). "OpenVLA: An open-source vision-language-action model." arXiv:2406.09246.
- Black, K. et al. (2024). "π0: A vision-language-action flow model for general robot control." arXiv:2410.24164.
- Chi, C. et al. (2023). "Diffusion policy: Visuomotor policy learning via action diffusion." RSS 2023.
- Andrychowicz, M. et al. (2020). "Learning dexterous in-hand manipulation." IJRR 39(1), 3–20.
- Ahn, M. et al. (2022). "Do as I can, not as I say: Grounding language in robotic affordances." CoRL 2022.
- Zhao, T. Z. et al. (2024). "Mobile ALOHA: Learning bimanual mobile manipulation with low-cost whole-body teleoperation." arXiv:2401.02117.
- Tobin, J. et al. (2017). "Domain randomization for transferring deep neural networks from simulation to the real world." IROS 2017.
- Levine, S. et al. (2016). "End-to-end training of deep visuomotor policies." JMLR 17(39), 1–40.
- Kalashnikov, D. et al. (2018). "Scalable deep reinforcement learning for vision-based robotic manipulation." CoRL 2018.
- James, S. et al. (2020). "RLBench: The robot learning benchmark & learning environment." IEEE RA-L.
- Ha, S. et al. (2023). "UMI on Legs: Making manipulation policies mobile with manipulation-centric whole-body controllers." arXiv:2302.10454.
- Driess, D. et al. (2023). "PaLM-E: An embodied multimodal language model." ICML 2023.
- O'Neill, A. et al. (2024). "Open X-Embodiment: Robotic learning datasets and RT-X models." arXiv:2310.08864.
