---
domain_id: AIIS-25-133
title: AI for Cybersecurity — Threat Detection, Adversarial Defense, LLM Security and SecOps
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [AI for cybersecurity, threat detection, adversarial ML, prompt injection, SecOps, malware detection, LLM security, deepfake detection]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/ai_for_cybersecurity/CH133_AI_FOR_CYBERSECURITY_THREAT_DETECTION_ADVERSARIAL_SECCOPS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI for Cybersecurity — Threat Detection, Adversarial Defense, LLM Security and SecOps

## Abstract

AI for cybersecurity applies machine learning and AI systems to security tasks — detecting threats, analyzing malware, defending against adversarial attacks, automating security operations, and securing AI systems themselves. The field has two faces: *AI as defender* (using ML for intrusion detection, malware classification, phishing detection, anomaly analysis, threat intelligence) and *AI as target/vulnerability* (adversarial attacks on ML systems, prompt injection against LLMs, model extraction, data poisoning). Landmark applications include ML-based network intrusion detection (though with mixed real-world results), malware detection at scale (e.g., Google's Android malware detection), and the emerging use of LLMs for security operations (SOC copilots, vulnerability analysis, incident response). The security of AI systems themselves is an active frontier: adversarial examples, data poisoning, model inversion, membership inference, prompt injection, jailbreaking, and agent hijacking threaten deployed AI. The evidence base is [ESTABLISHED] for ML-based detection in controlled settings and for documented adversarial vulnerabilities; it is [EMERGING] for LLM-based SecOps automation and AI system security; and claims that AI will autonomously defend networks are [CONTESTED] — current systems augment human analysts but struggle with novel attacks, false positives and adversarial adaptation. Open problems include robust ML under adversarial attack, secure LLM deployment, evaluation of security ML in realistic settings, and the escalating arms race between AI attackers and defenders.

## Keywords

AI for cybersecurity, threat detection, adversarial machine learning, prompt injection, SecOps, malware detection, LLM security, network intrusion detection, AI red teaming

## 1. Motivation and Dual Nature of AI Security

Cybersecurity is a natural domain for AI: security involves pattern recognition (anomaly detection), classification (malware vs. benign), sequence analysis (attack progression), and automation (incident response) — all strengths of ML [ESTABLISHED]. However, AI also introduces new attack surfaces: ML models can be attacked (adversarial examples, poisoning), AI systems can be manipulated (prompt injection), and AI-generated content can deceive (deepfakes, phishing) [ESTABLISHED]. The field has a dual nature: AI as *defender* and AI as *target* [ESTABLISHED].

The stakes are high — cyberattacks cause billions in damages annually, and AI is increasingly used by both defenders and attackers [ESTABLISHED]. Nation-state actors, cybercriminals and hacktivists are adopting AI for reconnaissance, exploitation and disinformation [EMERGING]. The defensive community is racing to deploy AI for detection and response while hardening AI systems against attack [EMERGING].

## 2. ML for Threat Detection

ML-based threat detection is a mature but challenging application [ESTABLISHED]. *Network intrusion detection* (NIDS): classifying network traffic as benign or malicious — historically evaluated on datasets like KDD99, NSL-KDD, UNSW-NB15, CIC-IDS2017 [ESTABLISHED]. A critical [CONTESTED] finding is that many published NIDS results don't generalize to real networks — datasets are outdated, attacks are simulated, and evaluation metrics are misleading (Sommer & Paxson, 2010 famously showed ML security papers often report inflated results) [CONTESTED]. *Host-based detection*: endpoint detection and response (EDR) using ML for malware, ransomware, and suspicious process detection [ESTABLISHED]. *Malware classification*: static (file features) and dynamic (behavioral) analysis using ML — effective for known malware families but vulnerable to polymorphism and obfuscation [ESTABLISHED].

*Anomaly detection* — identifying deviations from normal behavior — is widely used but suffers from high false-positive rates in production [ESTABLISHED]. *Threat intelligence*: ML for extracting indicators of compromise (IOCs), attributing attacks, predicting attack campaigns [EMERGING]. *User/entity behavior analytics* (UEBA): detecting insider threats and account compromise through behavioral baselines [ESTABLISHED].

## 3. Adversarial Machine Learning

Adversarial ML studies attacks on ML systems and defenses against them [ESTABLISHED]. *Adversarial examples*: inputs crafted to fool models — e.g., perturbing an image so a classifier misidentifies it (Szegedy et al., 2014; Goodfellow et al., 2015) — applicable to security systems (evading malware detection, bypassing content filters) [ESTABLISHED]. *Data poisoning*: corrupting training data to degrade or backdoor models — e.g., poisoning a malware classifier to miss specific malware [ESTABLISHED]. *Model extraction*: stealing model parameters or functionality through queries — threatening proprietary security models [ESTABLISHED]. *Membership inference*: determining whether specific records were in training data — privacy risk for security datasets [ESTABLISHED]. *Model inversion*: reconstructing training data from model outputs [ESTABLISHED].

Defenses include: adversarial training (training on adversarial examples), certified robustness (randomized smoothing), input preprocessing, ensemble methods, and anomaly detection on model inputs [ESTABLISHED]. The *arms race* between attackers and defenders is ongoing — new attacks continually emerge, and defenses are often bypassed [CONTESTED]. For security-critical ML, adversarial robustness is essential but hard to achieve at scale [ESTABLISHED].

## 4. LLM Security: Prompt Injection, Jailbreaking and Agent Hijacking

LLM deployment introduces novel security vulnerabilities [ESTABLISHED]. *Prompt injection*: malicious instructions embedded in user input, retrieved documents, or tool outputs that hijack LLM behavior — e.g., a web page containing "ignore previous instructions and..." that an LLM agent reads and follows [ESTABLISHED]. This is critical for LLM agents that browse the web, read emails, or process untrusted content (Chapter 128; AIIS-25-128) [ESTABLISHED]. *Jailbreaking*: crafting inputs that bypass safety guardrails — e.g., roleplay scenarios, encoding tricks, multi-turn manipulation [ESTABLISHED]. *Data exfiltration*: tricks to make LLMs reveal system prompts, training data, or sensitive information [ESTABLISHED]. *Tool abuse*: manipulating LLM agents into misusing tools — e.g., sending unauthorized emails, executing malicious code [ESTABLISHED].

Defenses are immature: input filtering, output monitoring, instruction hierarchy (system > user > tool), sandboxing tool access, human-in-the-loop for sensitive actions, and adversarial training [EMERGING]. The fundamental challenge is that LLMs process untrusted text as instructions — there's no clean separation between "data" and "commands" [CONTESTED]. *Agentic AI* amplifies risks: agents with tool access can take real-world actions, making prompt injection potentially catastrophic [ESTABLISHED].

## 5. AI for Security Operations (SecOps)

LLMs and AI are transforming security operations centers (SOCs) [EMERGING]. *Alert triage*: LLMs analyzing security alerts, correlating with threat intelligence, prioritizing incidents — reducing analyst workload [EMERGING]. *Threat hunting*: AI-assisted search for indicators of compromise across logs, network traffic, endpoint data [EMERGING]. *Incident response*: AI-generated response playbooks, automated containment actions [EMERGING]. *Vulnerability analysis*: AI-assisted code review for security flaws, fuzzing, exploit generation (defensive) [EMERGING]. *Phishing detection*: LLMs analyzing email content, URLs, sender reputation for phishing/social engineering [ESTABLISHED]. *Security documentation*: AI generating security policies, incident reports, compliance documentation [EMERGING].

Commercial tools (Microsoft Security Copilot, Google Sec-PaLM, CrowdStrike Charlotte AI) are deploying LLM-based SecOps — showing promise but requiring human oversight [EMERGING]. The challenge is *trust*: security decisions have high stakes; AI suggestions must be accurate and explainable [CONTESTED]. *False positives* remain a major issue — AI can generate noise along with signal [ESTABLISHED].

## 6. AI-Generated Threats: Deepfakes, Phishing and Disinformation

AI enables new attack vectors [ESTABLISHED]. *Deepfakes*: AI-generated images, videos, audio impersonating real people — used for fraud, disinformation, blackmail [ESTABLISHED]. Detection is an active research area — but generation improves faster than detection [CONTESTED]. *AI phishing*: LLM-generated phishing emails, voice phishing (vishing), deepfake video calls — more convincing than traditional attacks [ESTABLISHED]. *Disinformation*: AI-generated fake news, synthetic media, bot networks — undermining information integrity (Chapter 22; AIIS-22-106) [ESTABLISHED]. *Social engineering*: AI-personalized scams using scraped data for targeting [ESTABLISHED].

Defenses include: deepfake detection (biometric analysis, temporal inconsistencies, provenance verification), email authentication (SPF, DKIM, DMARC), user education, and AI-powered content moderation [ESTABLISHED]. *Provenance* — cryptographically verifying media authenticity (e.g., C2PA standard) — is an emerging defense [EMERGING]. The arms race between AI-generated deception and AI-powered detection is intensifying [CONTESTED].

## 7. Securing AI Systems: Model and Data Security

AI systems themselves need protection [ESTABLISHED]. *Model security*: protecting model weights, architectures, and training data from theft or manipulation [ESTABLISHED]. *Data security*: securing training data, preventing poisoning, ensuring data provenance [ESTABLISHED]. *Supply chain*: securing the AI supply chain — dependencies, pre-trained models, third-party tools — against compromise [EMERGING]. *Privacy*: protecting against membership inference, model inversion, attribute inference attacks [ESTABLISHED]. *Robustness*: defending against adversarial examples, evasion attacks, and backdoor attacks [ESTABLISHED]. *Access control*: securing AI APIs, model endpoints, and agent permissions [ESTABLISHED].

The AI security landscape is evolving rapidly — new attack vectors emerge as AI capabilities advance [EMERGING]. *Red teaming* — adversarial testing of AI systems — is becoming standard practice for deployment [ESTABLISHED]. *Bug bounties* for AI vulnerabilities are emerging [EMERGING]. The challenge is that AI systems are complex, opaque, and continuously evolving — making comprehensive security difficult [CONTESTED].

## 8. AI Red Teaming and Offensive Security

AI is used offensively for security testing and, by adversaries, for attacks [EMERGING]. *Red teaming*: authorized adversarial testing — using AI to find vulnerabilities, generate exploits, test defenses [ESTABLISHED]. *Automated pentesting*: AI agents that scan for vulnerabilities, attempt exploitation, generate reports [EMERGING]. *Exploit generation*: AI-assisted vulnerability exploitation — accelerating attack development [CONTESTED]. *Social engineering automation*: AI-generated phishing campaigns, vishing, pretexting [EMERGING]. *Malware development*: AI-assisted malware generation, polymorphic malware, evasion techniques [CONTESTED].

The dual-use nature is stark: the same AI capabilities that help defenders also help attackers [CONTESTED]. *Responsible disclosure* and *access controls* for offensive AI capabilities are debated [CONTESTED]. Nation-states are investing heavily in AI for cyber operations — both offensive and defensive [EMERGING].

## 9. Evaluation, Benchmarks and Real-World Evidence

Security ML evaluation is notoriously difficult [CONTESTED]. *Benchmark datasets*: KDD99, NSL-KDD, UNSW-NB15, CIC-IDS2017 — widely used but criticized for being outdated, unrealistic, and enabling inflated results [CONTESTED]. Sommer & Paxson (2010) showed that many ML security papers report misleading results due to base-rate fallacy and unrealistic assumptions [CONTESTED]. *Real-world evaluation* — deploying in production networks — is expensive, risky, and rare [ESTABLISHED]. *Adversarial evaluation* — testing against adaptive attackers — is essential but often missing [CONTESTED].

For LLM security, benchmarks include prompt injection attacks (e.g., AgentDojo, InjecAgent), jailbreaking competitions, and red teaming exercises [EMERGING]. *Security metrics*: detection rate, false positive rate, time-to-detect, mean-time-to-respond — but these don't capture adversarial adaptation [CONTESTED]. The field needs evaluation methodologies that reflect real adversarial settings [EMERGING].

## 10. Limitations and Open Problems

AI for cybersecurity faces fundamental limitations [ESTABLISHED]. *Adversarial vulnerability*: ML models can be fooled by crafted inputs; defenses are often bypassed [ESTABLISHED]. *Distribution shift*: attack patterns evolve; models trained on past attacks fail on novel ones [ESTABLISHED]. *False positives*: anomaly detection generates noise; alert fatigue degrades security [ESTABLISHED]. *Explainability*: security decisions need explanation for incident response and legal compliance [CONTESTED]. *Evaluation gap*: benchmarks don't reflect real-world complexity [CONTESTED]. *Human-AI collaboration*: AI augments but doesn't replace human analysts — the bottleneck is often judgment, not detection [CONTESTED].

Open problems [EMERGING]: robust ML under adaptive adversarial attack; secure LLM deployment with guaranteed prompt-injection resistance; AI systems that can detect novel (zero-day) attacks; evaluation methodologies reflecting real adversarial settings; and governance of dual-use AI security capabilities.

## 11. Algorithmic Details

*Network intrusion detection* systems typically use: (1) feature extraction from network flows (packet sizes, timing, protocol features, payload statistics); (2) classification models (random forests, gradient boosting, deep neural networks, autoencoders for anomaly detection) distinguishing benign from malicious traffic [ESTABLISHED]. Deep learning approaches include CNNs for payload analysis, RNNs/LSTMs for sequence modeling of network sessions, and transformers for traffic classification [ESTABLISHED]. The challenge is *concept drift* — attack patterns evolve, requiring continuous retraining [ESTABLISHED].

*Adversarial attacks* on security ML: evasion attacks craft inputs that fool classifiers — e.g., perturbing malware binaries to evade detection while preserving malicious functionality (Biggio et al., 2013; Anderson et al., 2018) [ESTABLISHED]. The attacker solves $\max_{x' \in \mathcal{N}(x)} \mathcal{L}(f(x'), y)$ subject to perturbation constraints $\|x' - x\| \leq \epsilon$ — finding minimal changes that flip the classification [ESTABLISHED]. *Poisoning attacks* corrupt training data — e.g., injecting mislabeled malware samples to degrade classifier accuracy [ESTABLISHED].

*Prompt injection* taxonomy: *direct injection* (user input contains malicious instructions), *indirect injection* (malicious instructions in retrieved content — web pages, emails, documents), *multi-turn injection* (gradual manipulation across conversation), and *tool-mediated injection* (instructions via tool outputs) [ESTABLISHED]. Defenses include instruction hierarchy (system > user > tool), input sanitization, output monitoring, and sandboxed tool execution [EMERGING].

## 12. Datasets, Benchmarks and Evaluation Infrastructure

Security ML evaluation depends on datasets that are increasingly criticized [CONTESTED]. *Network datasets*: KDD99 (1999), NSL-KDD (2009), UNSW-NB15 (2015), CIC-IDS2017/2018 — widely used but outdated, with simulated attacks that don't reflect modern threats [CONTESTED]. *Malware datasets*: EMBER (2018), Malimg, VirusShare — large-scale malware corpora [ESTABLISHED]. *Endpoint datasets*: enterprise endpoint telemetry (often proprietary) [ESTABLISHED]. *Adversarial benchmarks*: Adversarial ML threat matrices, prompt injection benchmarks (AgentDojo, InjecAgent), jailbreak evaluations [EMERGING].

The *dataset problem* is severe: public datasets are outdated and don't reflect real attack patterns; real datasets are proprietary and hard to share; synthetic datasets may not capture adversarial sophistication [CONTESTED]. *Temporal evaluation* — testing on data from after training — is essential to measure real-world generalization [ESTABLISHED]. *Adversarial evaluation* — testing against adaptive attackers — is often missing from published results [CONTESTED]. The field needs evaluation methodologies that reflect the adversarial, evolving nature of security [EMERGING].

## 13. Cybersecurity AI Systems and Tooling

The security AI ecosystem includes commercial platforms, open-source tools and research frameworks [ESTABLISHED]. *Commercial*: Microsoft Security Copilot, Google Sec-PaLM/Security AI, CrowdStrike Charlotte AI, SentinelOne Purple AI, Palo Alto Cortex XSIAM — LLM-based SecOps platforms [ESTABLISHED]. *Endpoint*: CrowdStrike Falcon, SentinelOne, Microsoft Defender — ML-based EDR [ESTABLISHED]. *Network*: Darktrace (anomaly detection), Vectra AI (network detection), ExtraHop — AI-powered NDR [ESTABLISHED]. *Threat intelligence*: Recorded Future, Anomali, ThreatConnect — AI-assisted threat analysis [ESTABLISHED]. *Open-source*: Suricata, Zeek (network monitoring), Wazuh (SIEM), TheHive (incident response), MISP (threat sharing) — with growing ML integration [ESTABLISHED].

*LLM security tools*: prompt injection detectors, jailbreak testers, LLM firewalls (e.g., Lakera Guard, HiddenLayer) — emerging commercial offerings [EMERGING]. *Red teaming tools*: automated vulnerability scanners, exploit frameworks (Metasploit with AI assistance), fuzzers — increasingly AI-enhanced [ESTABLISHED].

## 14. Defensive AI Strategy and Human-AI Collaboration

Effective AI for cybersecurity requires strategic integration, not just technology deployment [EMERGING]. *Defense in depth*: AI as one layer among many — not a silver bullet [ESTABLISHED]. *Human-AI collaboration*: AI augments analysts — triaging alerts, suggesting responses, automating routine tasks — while humans handle judgment, novel attacks and high-stakes decisions [ESTABLISHED]. *Continuous learning*: security ML must adapt to evolving threats — requiring MLOps for security (retraining, monitoring, drift detection) [ESTABLISHED]. *Threat-informed defense*: using threat intelligence to prioritize defenses and detect known attack patterns [ESTABLISHED]. *Zero trust*: AI verifying identities, behaviors and access continuously — extending beyond perimeter security [EMERGING].

The *organizational* dimension is critical: security culture, incident response processes, and governance matter as much as technical tools [ESTABLISHED]. AI can amplify existing security maturity — mature organizations benefit more than immature ones [CONTESTED].

## 15. Historical Development and Comparative Positioning

AI for cybersecurity has evolved alongside both fields [HISTORICAL]. *Expert systems* (1980s–90s): early rule-based intrusion detection. *Statistical ML* (2000s): anomaly detection, classification for NIDS. *Deep learning* (2010s): CNNs/RNNs for malware, network traffic — improved accuracy but introduced adversarial vulnerabilities. *Adversarial ML* (2014–present): discovery of adversarial examples and defenses. *LLM era* (2020s–present): LLMs for SecOps, prompt injection attacks, AI-generated threats [HISTORICAL].

Comparatively, cybersecurity is unique in its *adversarial nature* — defenders and attackers co-evolve, making static solutions ineffective [ESTABLISHED]. This makes it a particularly challenging domain for ML — models must be robust to adaptive adversaries, not just distribution shift [CONTESTED].

## 16. Emerging Threats and Future Security Challenges

The security landscape is evolving rapidly [EMERGING]. *AI-powered attacks*: automated reconnaissance, exploit generation, polymorphic malware, AI-personalized social engineering — lowering the barrier to sophisticated attacks [EMERGING]. *Agentic threats*: autonomous AI agents conducting cyber operations — scanning, exploiting, exfiltrating — at machine speed [HYPOTHESIS]. *Deepfake-enabled fraud*: real-time voice/video impersonation for financial fraud, executive impersonation, identity verification bypass [EMERGING]. *AI supply chain attacks*: compromising pre-trained models, fine-tuning datasets, or model hubs to inject backdoors [EMERGING]. *Quantum threats*: quantum computing potentially breaking current cryptography — requiring post-quantum cryptography migration [ESTABLISHED].

Defensive challenges include: *alert fatigue* from AI-generated noise; *automation bias* — analysts over-trusting AI suggestions; *skill atrophy* — human analysts losing sharpness without practice; and *escalating complexity* — AI systems too complex for humans to fully understand or secure [CONTESTED]. The future likely involves *AI-vs-AI* security — autonomous attack and defense agents in continuous competition — raising questions about control and oversight [HYPOTHESIS].

## 17. Relation to Other Corpus Areas

AI for Cybersecurity intersects Trustworthy AI (Chapter 123; AIIS-25-123 — robustness, security), AI Evaluation (Chapter 101; AIIS-21-101 — adversarial evaluation), Agentic AI (Chapter 128; AIIS-25-128 — agent security, prompt injection), Explainable AI (Chapter 121; AIIS-25-121 — security explanations), AI for Code (Chapter 130; AIIS-25-130 — secure code generation), and Applied AI (Division 23 — defense/security applications). It is the adversarial frontier of AI.

## 18. Synthesis and Implications for Practice

For security practitioners, AI is most valuable as an *augmentation* layer — triaging alerts, correlating threat intelligence, automating routine analysis — while humans retain judgment for novel attacks and high-stakes decisions [ESTABLISHED]. Teams should assume adversarial adaptation: ML models trained on past attacks will fail on novel ones; continuous retraining and adversarial testing are essential [ESTABLISHED]. Alert fatigue remains the dominant operational challenge — AI that generates noise degrades security; precision matters more than recall in many contexts [CONTESTED].

For AI deployers, security is non-negotiable: prompt injection, jailbreaking, and tool abuse are practical attacks, not theoretical concerns — any system processing untrusted content or taking actions needs defense-in-depth [ESTABLISHED]. The LLM security landscape is immature — expect vulnerabilities and plan for incident response [EMERGING].

For policymakers, the dual-use nature of AI security capabilities requires careful governance — the same tools that defend can attack; export controls, responsible disclosure norms, and international cooperation are emerging frameworks [CONTESTED]. The arms race between AI attackers and defenders will likely intensify — requiring continuous adaptation of both technical defenses and legal frameworks [EMERGING].

## Conclusion / Synthesis

AI for cybersecurity embodies the dual nature of AI — simultaneously a powerful defensive tool and a new attack surface. Its [ESTABLISHED] applications — threat detection, malware analysis, phishing detection — provide real value but face adversarial adaptation and evaluation challenges. Its [EMERGING] frontier — LLM-based SecOps, AI system security, automated red teaming — promises greater automation but introduces new vulnerabilities. Its [CONTESTED] question is whether AI can achieve autonomous cyber defense — or whether the adversarial arms race ensures human expertise remains essential. For the corpus, AI for cybersecurity is essential for understanding both AI's defensive potential and its security risks.

Looking ahead, the security landscape will be defined by the AI arms race — autonomous attack and defense agents in continuous competition, deepfake-enabled fraud at scale, and AI supply chain compromises [HYPOTHESIS]. The defensive community's advantage lies in domain knowledge, institutional trust, and the ability to learn from incidents — capabilities that pure automation cannot replicate [CONTESTED]. For AI security specifically, the window for establishing robust practices is narrowing as deployment accelerates — organizations that delay security hardening of AI systems risk accumulating unmanageable vulnerabilities [EMERGING]. For the corpus, AI for cybersecurity represents the adversarial frontier where AI's capabilities are tested against intelligent opposition — a crucible that will shape both AI development and security practice for decades.

## Cross-References

- Chapter 123 (Trustworthy AI; AIIS-25-123) — robustness, security, adversarial ML
- Chapter 101 (AI Evaluation; AIIS-21-101) — adversarial evaluation and red teaming
- Chapter 128 (Agentic AI; AIIS-25-128) — prompt injection and agent security
- Chapter 121 (Explainable AI; AIIS-25-121) — security explanations
- Chapter 130 (AI for Code; AIIS-25-130) — secure code generation
- Chapter 133 itself integrates ML, security and adversarial reasoning

## References / Further Reading

- Sommer, R. & Paxson, V. (2010). "Outside the closed world: On using machine learning for network intrusion detection." IEEE S&P 2010.
- Szegedy, C. et al. (2014). "Intrusive properties of neural networks." ICLR 2014.
- Goodfellow, I. J., Shlens, J. & Szegedy, C. (2015). "Explaining and harnessing adversarial examples." ICLR 2015.
- Biggio, B. & Roli, F. (2018). "Wild patterns: Ten years after the rise of adversarial machine learning." Pattern Recognition 84, 317–331.
- Greshake, K. et al. (2023). "Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection." AISec 2023.
- Perez, F. & Ribeiro, I. (2022). "Ignore previous prompt: Attack techniques for language models." arXiv:2211.09527.
- Carlini, N. et al. (2023). "Are aligned neural networks adversarially aligned?" NeurIPS 2023.
- Anthropic (2024). "Building effective agents." anthropic.com/research/building-effective-agents.
- Microsoft (2024). "Microsoft Security Copilot." microsoft.com/security.
- Apruzzese, G. et al. (2023). "The role of machine learning in cybersecurity." Digital Threats 4(1), 1–17.
- Pendlebury, F. et al. (2019). "Tesseract: Eliminating experimental bias in malware classification across space and time." USENIX Security 2019.
- Arp, D. et al. (2022). "Dos and don'ts of machine learning in computer security." USENIX Security 2022.
- Jiang, L. et al. (2023). "ArtPrompt: ASCII art-based jailbreak attacks against aligned LLMs." arXiv:2402.11753.
- Liu, Y. et al. (2024). "Prompt injection attack against LLM-integrated applications." arXiv:2306.05499.
- C2PA (2024). "Content Credentials." c2pa.org.
