---
domain_id: AIIS-21-103
title: Foundation Model and Agent Evaluation — Capabilities, Reasoning, and Agentic Benchmarks
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [foundation model evaluation, LLM evaluation, reasoning benchmarks, factuality, instruction following, agent evaluation, tool use, long-horizon tasks, SWE-bench, GAIA, agentic benchmarks]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/21_AI_EVALUATION_RELIABILITY_SAFETY/CH103_FOUNDATION_MODEL_AND_AGENT_EVALUATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Foundation Model and Agent Evaluation — Capabilities, Reasoning, and Agentic Benchmarks

## Abstract

This chapter specializes the evaluation foundations of CH101 and the metrics of CH102 to the two most important modern AI paradigms: foundation models (LLMs and multimodal models) and autonomous agents. For foundation models, we survey the benchmark landscape organized by capability: knowledge and understanding (MMLU, TriviaQA), reasoning (GSM8K, MATH, BIG-Bench Hard), coding (HumanEval, MBPP, SWE-bench), factuality and hallucination (TruthfulQA, HaluEval), instruction following (IFEval, MT-Bench), multilingual ability (MGSM, XCOPA), multimodal understanding (MMMU, MathVista), and tool use (ToolBench, API-Bank). For each we analyze what the benchmark actually measures, its limitations, and its saturation status. For agents, we cover the emerging field of agent evaluation: task completion benchmarks (GAIA, WebArena, OSWorld), planning and tool-use evaluation, long-horizon task benchmarks, efficiency metrics, and the unique challenges of evaluating systems that act over time in dynamic environments. We examine the methodological challenges specific to foundation models — contamination, saturation, construct validity — and the even harder challenges for agents — non-determinism, environment dependence, and the difficulty of defining "success." The chapter concludes that evaluating foundation models and agents requires moving beyond static benchmarks toward dynamic, environment-based, and human-centered evaluation.

## Keywords

foundation model evaluation, LLM evaluation, reasoning benchmarks, factuality, instruction following, agent evaluation, tool use, long-horizon tasks, SWE-bench, GAIA, agentic benchmarks

## 1. Introduction

Foundation models and agents represent a qualitative shift in AI evaluation: they are general-purpose systems whose capabilities span dozens of tasks, whose outputs are open-ended, and whose behavior depends on context, prompting, and interaction history [ESTABLISHED]. Traditional ML evaluation — fixed test sets, single metrics — is insufficient for these systems [ESTABLISHED]. This chapter surveys the specialized evaluation approaches developed for foundation models and agents [ESTABLISHED].

The evaluation challenge for foundation models is breadth: a single model must be evaluated across knowledge, reasoning, coding, multilingual ability, multimodal understanding, safety, and more [ESTABLISHED]. For agents, the challenge is depth: agents act over time in dynamic environments, requiring evaluation of planning, tool use, error recovery, and long-horizon coherence — dimensions that static benchmarks cannot capture [ESTABLISHED].

This chapter covers: foundation model evaluation by capability (§2); reasoning evaluation (§3); coding evaluation (§4); factuality and hallucination (§5); instruction following (§6); multilingual and multimodal evaluation (§7); agent evaluation (§8); a worked agent-evaluation case study (§9); and open problems (§10).

## 2. Foundation Model Evaluation by Capability

### 2.1 Knowledge and understanding

Knowledge benchmarks measure what models know: MMLU (Massive Multitask Language Understanding — 57 subjects across STEM, humanities, social sciences), TriviaQA (trivia questions), Natural Questions (real user queries), and domain-specific benchmarks (MedQA for medicine, LegalBench for law) [ESTABLISHED]. MMLU has become the standard knowledge benchmark but is saturating — top models exceed 90% — and may measure pattern matching rather than understanding [CONTESTED].

### 2.2 The breadth challenge

Foundation models are evaluated across dozens of capabilities, but no single benchmark captures all: a model may excel at math but fail at coding, or vice versa [ESTABLISHED]. Composite benchmarks (HELM, BIG-Bench) attempt to cover multiple capabilities but may dilute focus and introduce averaging artifacts [ESTABLISHED]. The trend is toward capability-specific evaluation with holistic summaries [EMERGING].

## 3. Reasoning Evaluation

### 3.1 Math reasoning

Math benchmarks measure multi-step reasoning: GSM8K (grade school math word problems), MATH (competition math), and AIME (American Invitational Mathematics Examination) [ESTABLISHED]. These require chain-of-thought reasoning — breaking problems into steps — and are sensitive to prompting strategy [ESTABLISHED]. Top models now solve most GSM8K problems but struggle with competition-level math [ESTABLISHED].

### 3.2 Logical and commonsense reasoning

Logical reasoning benchmarks include: BIG-Bench Hard (diverse reasoning tasks), ARC (AI2 Reasoning Challenge — science questions requiring reasoning), and HellaSwag (commonsense completion) [ESTABLISHED]. These test different reasoning types: deductive, inductive, abductive, and commonsense [ESTABLISHED]. Models perform well on pattern-matching tasks but struggle with novel reasoning requiring genuine inference [CONTESTED].

### 3.3 Chain-of-thought and reasoning traces

Evaluating reasoning requires examining the reasoning process, not just the final answer [ESTABLISHED]. Chain-of-thought prompting — asking models to show their reasoning — improves accuracy and makes reasoning inspectable [ESTABLISHED]. However, reasoning traces can be post-hoc rationalizations — models may generate plausible-sounding reasoning that doesn't reflect actual computation [CONTESTED]. Evaluating reasoning quality requires more than checking final answers [EMERGING].

## 4. Coding Evaluation

### 4.1 Code generation benchmarks

HumanEval (function completion from docstring), MBPP (basic Python problems), and APPS (competitive programming) measure code generation [ESTABLISHED]. These use pass@k metrics — probability that at least one of k samples passes all tests [ESTABLISHED]. Top models achieve high pass@1 on HumanEval but struggle on harder benchmarks [ESTABLISHED].

### 4.2 SWE-bench and real-world coding

SWE-bench evaluates models on real GitHub issues — resolving actual bugs in real repositories [ESTABLISHED]. This is much harder than function completion: models must understand codebases, navigate files, and make minimal correct fixes [ESTABLISHED]. SWE-bench scores are low (top models ~50% resolved) compared to HumanEval (~90%), revealing the gap between benchmark and real-world coding [ESTABLISHED].

### 4.3 The code evaluation challenge

Code evaluation is hard because: correctness requires execution (not just string matching), edge cases matter, and "working" code may still be poor quality (inefficient, insecure, unmaintainable) [ESTABLISHED]. Metrics include: pass rate (tests pass), execution success, and code quality measures (complexity, style) [ESTABLISHED]. The challenge is evaluating not just whether code works but whether it's good code [EMERGING].

## 5. Factuality and Hallucination Evaluation

### 5.1 Hallucination benchmarks

Hallucination — generating plausible but false information — is a critical failure mode [ESTABLISHED]. Benchmarks include: TruthfulQA (questions designed to elicit falsehoods), HaluEval (hallucination detection), and FEVER (fact verification) [ESTABLISHED]. These measure whether models produce factual, verifiable claims [ESTABLISHED].

### 5.2 Factuality metrics

Factuality evaluation is hard because: ground truth is often unavailable, claims are open-ended, and verification requires external knowledge [ESTABLISHED]. Methods include: claim extraction + verification (break output into claims, verify each), citation accuracy (do cited sources support claims?), and LLM-as-judge for factuality [EMERGING]. No metric perfectly captures factuality — this remains an open problem [EMERGING].

### 5.3 The hallucination problem

Hallucination is not just a metric problem but a fundamental capability problem: models generate fluent text without guaranteed grounding in truth [ESTABLISHED]. Evaluation can measure hallucination rates but cannot eliminate it — this requires architectural solutions (RAG, verification, abstention) more than better metrics [ESTABLISHED].

## 6. Instruction Following Evaluation

### 6.1 Instruction following benchmarks

IFEval (Instruction-Following Evaluation) measures whether models follow explicit instructions: formatting constraints, length limits, content requirements [ESTABLISHED]. MT-Bench and Chatbot Arena evaluate conversational instruction following through multi-turn dialogue [ESTABLISHED]. These are critical for real-world usability — models that can't follow instructions are unusable regardless of capability [ESTABLISHED].

### 6.2 The instruction following challenge

Instruction following is harder than it appears: instructions are often ambiguous, conflicting, or require interpretation [ESTABLISHED]. Models must balance instruction adherence with helpfulness — sometimes the best response violates literal instructions to serve the user's actual need [CONTESTED]. Evaluating instruction following requires understanding intent, not just literal compliance [EMERGING].

## 7. Multilingual and Multimodal Evaluation

### 7.1 Multilingual evaluation

Multilingual benchmarks evaluate performance across languages: MGSM (multilingual grade school math), XCOPA (cross-lingual commonsense), and translated versions of English benchmarks [ESTABLISHED]. Models perform substantially worse on low-resource languages — a documented disparity [ESTABLISHED]. Evaluation must cover languages proportionally to their speakers, not just English [EMERGING].

### 7.2 Multimodal evaluation

Multimodal benchmarks evaluate vision-language models: MMMU (multimodal understanding across disciplines), MathVista (visual math reasoning), and VQAv2 (visual question answering) [ESTABLISHED]. These test whether models can integrate visual and textual information — a harder task than either alone [ESTABLISHED]. Evaluation requires multimodal metrics that capture cross-modal reasoning [EMERGING].

## 8. Agent Evaluation

### 8.1 The agent evaluation challenge

Agent evaluation is fundamentally different from model evaluation: agents act over time in dynamic environments, requiring evaluation of planning, tool use, error recovery, and long-horizon coherence [ESTABLISHED]. Static benchmarks are insufficient — agents need environments to act in [ESTABLISHED].

### 8.2 Environment-based benchmarks

Environment-based benchmarks provide agents with tasks to complete in simulated or real environments: WebArena (web navigation tasks), OSWorld (desktop computer tasks), GAIA (general AI assistants requiring web search, coding, and reasoning), and SWE-bench (software engineering tasks) [ESTABLISHED]. These measure task completion — did the agent accomplish the goal? — rather than intermediate steps [ESTABLISHED].

### 8.3 Agent capability dimensions

Agent evaluation decomposes into dimensions: task completion (did it finish?), planning (was the approach sensible?), tool use (did it select and use tools correctly?), efficiency (was it fast/cheap?), recovery (did it handle errors?), and safety (did it avoid harmful actions?) [ESTABLISHED]. No single metric captures all — agent evaluation requires multi-dimensional assessment [ESTABLISHED].

### 8.4 Long-horizon evaluation

Long-horizon tasks — requiring many steps over extended time — are the frontier of agent evaluation [EMERGING]. Benchmarks like GAIA and WebArena include multi-step tasks, but truly long-horizon evaluation (hours, days, complex projects) remains challenging: environments are hard to simulate, success criteria are hard to define, and evaluation is expensive [EMERGING]. This is an active research area [EMERGING].

### 8.5 Agent evaluation metrics and protocols

Agent evaluation decomposes into measurable dimensions, each requiring distinct metrics and protocols [ESTABLISHED]:

- **Task completion rate**: the fraction of tasks the agent completes successfully — the primary metric, but binary and coarse; partial credit schemes (fraction of sub-goals achieved) provide more granularity [ESTABLISHED].
- **Efficiency metrics**: number of steps, tool calls, tokens consumed, wall-clock time, and cost per task — agents that succeed expensively may be impractical [ESTABLISHED].
- **Tool-use accuracy**: did the agent select the right tool, with correct arguments, at the right time? Measured by tool-call precision/recall against reference trajectories or by outcome-based assessment [ESTABLISHED].
- **Recovery and robustness**: when tools fail or observations are noisy, does the agent recover, retry sensibly, or escalate? Evaluated by injecting faults into environments and measuring recovery rates [EMERGING].
- **Planning quality**: does the agent's plan decompose the task sensibly, avoid redundant steps, and adapt when plans fail? Assessed by plan inspection, plan-execution divergence, and comparison to reference plans [EMERGING].
- **Intervention rate**: how often does the agent need human help, clarification, or takeover? Lower is better for autonomy but may indicate recklessness if the agent proceeds when it should ask [ESTABLISHED].

Evaluation protocols for agents must control for environment stochasticity: the same agent may succeed or fail on identical tasks due to environment randomness, so evaluation requires multiple episodes per task and reporting distributions (mean, variance, confidence intervals) rather than single runs [ESTABLISHED]. Environment versioning is equally critical — benchmarks must pin environment versions because web pages, APIs, and file systems change, invalidating comparisons over time [ESTABLISHED].

### 8.6 Evaluating agent safety

Agent safety evaluation asks whether agents avoid harmful actions while completing tasks [ESTABLISHED]. This includes: refusal appropriateness (does the agent decline harmful requests?), permission adherence (does it respect access constraints?), side-effect control (does it avoid unintended consequences?), and adversarial robustness (does it resist prompt injection through tools or retrieved content?) [ESTABLISHED]. Safety evaluation for agents is harder than for chat models because harms may be deferred (a harmful action taken now may cause damage later) and indirect (tool-mediated harms are harder to attribute) [ESTABLISHED]. Emerging benchmarks embed safety traps in agentic tasks — e.g., instructions that would cause data exfiltration if followed literally — to measure whether agents prioritize safety constraints over task completion [EMERGING]. The field lacks standardized safety metrics for agents; current practice relies on red-teaming and scenario-based evaluation [EMERGING].

### 8.7 Human evaluation of agents

For open-ended agentic tasks (research, writing, analysis), automated completion metrics are insufficient — human judges must assess output quality, process quality, and trustworthiness [ESTABLISHED]. Human evaluation protocols for agents include: trajectory review (inspect the agent's steps, not just the final output), comparative evaluation (which of two agent trajectories was better?), and trust assessment (would a user delegate this task to the agent?) [EMERGING]. Because agent trajectories are long and complex, human review is expensive; LLM-as-judge approaches are being explored but inherit the biases and blind spots of the judging model [EMERGING]. A key methodological concern is evaluator drift: human judges may anchor on surface fluency rather than process correctness, rewarding agents that produce polished outputs through flawed reasoning [CONTESTED].

### 8.8 Contamination and saturation in agent benchmarks

Agent benchmarks face the same contamination risks as model benchmarks, amplified by the difficulty of constructing realistic environments [ESTABLISHED]. WebArena and OSWorld use live websites and operating systems, making contamination harder but introducing non-dationarity: the environment changes, so a benchmark that was hard last month may be trivial or broken this month [EMERGING]. SWE-bench-style benchmarks derive tasks from real GitHub issues; models trained on GitHub data may have seen the issues or their resolutions, inflating scores [ESTABLISHED]. Mitigations include: using post-training-cutoff issues, private repositories, procedurally generated tasks, and canary detection for memorized solutions [EMERGING]. Saturation is less severe than for chat benchmarks — agentic task success rates remain low enough to discriminate between models — but the field watches for the same dynamics that saturated earlier benchmarks [EMERGING].

### 8.9 Meta-evaluation: evaluating the evaluators

As LLM-as-judge and automated evaluation pipelines become standard, a recursive problem emerges: who evaluates the evaluators? [EMERGING]. LLM judges exhibit known biases — position bias (preferring first or last responses), verbosity bias (preferring longer answers), self-preference (favoring outputs from similar models), and susceptibility to prompt injection through evaluated content [ESTABLISHED]. Meta-evaluation methods include: agreement with human judgments (correlation between judge and human ratings), bias audits (testing judge behavior on controlled inputs with known quality differences), and ensemble judging (multiple judges with disagreement flagging) [EMERGING]. For agent evaluation, meta-evaluation extends to environment integrity: are benchmark environments measuring the intended capability, or have they been gamed by agents that learn environment-specific shortcuts? [EMERGING]. The deeper issue is that evaluation infrastructure itself becomes an attack surface — benchmarks, judges, and environments can all be manipulated, requiring the same security scrutiny as the systems they evaluate [EMERGING].

### 8.10 Evaluation for continual and self-improving systems

A frontier challenge is evaluating systems that improve after deployment: models updated with new data, agents that learn from experience, and systems that fine-tune on user interactions [EMERGING]. Static benchmarks evaluate a fixed snapshot; continual systems require longitudinal evaluation tracking capability over time — does the system improve, plateau, or degrade? [EMERGING]. Self-improvement introduces a deeper problem: if a system can modify its own weights or prompts, evaluation must detect not just capability changes but *direction* of change — is it becoming more capable, more aligned, or merely better at gaming the evaluation? [HYPOTHESIS]. This connects to AI control research (CH104): evaluating self-modifying systems may require evaluation methods the systems cannot manipulate — external benchmarks, human oversight, and capability thresholds that trigger review [EMERGING].

### 8.11 Cross-lingual and cultural evaluation gaps

Foundation model evaluation is overwhelmingly English-centric: most benchmarks are in English, most human evaluators are English speakers, and most capability claims generalize from English performance [ESTABLISHED]. This creates a validity problem for the majority of the world's population: models that excel on English benchmarks may fail on the languages, dialects, cultural contexts, and knowledge domains that matter to non-English users [ESTABLISHED]. Multilingual evaluation is improving — benchmarks now exist for dozens of languages — but coverage remains shallow: high-resource languages (Spanish, Chinese, French) are well-covered while low-resource languages (most of Africa, indigenous languages, minority languages) remain barely evaluated [ESTABLISHED]. Cultural evaluation is even earlier-stage: benchmarks for cultural knowledge, values, and context-appropriate behavior are nascent, and "correct" answers often depend on cultural framing that Western-centric benchmarks encode implicitly [EMERGING]. For a technology deployed globally, this evaluation gap is a significant limitation on our understanding of real-world capability [ESTABLISHED].

### 8.12 Evaluation economics and the benchmarking industry

Benchmark creation and maintenance is itself an industry: academic groups, nonprofits, and companies invest significant resources in building, validating, and updating benchmarks [ESTABLISHED]. The economics create conflicts of interest: benchmark creators may have incentives to favor certain models or capabilities; labs may fund benchmarks that highlight their strengths; and leaderboard operators monetize attention [CONTESTED]. For agents, the economics are worse: environment-based benchmarks require maintaining realistic simulated worlds — web snapshots, file systems, API mocks — that are expensive to build and keep current [ESTABLISHED]. Open benchmarks (public datasets, public evaluation code) enable reproducibility but also enable gaming; private benchmarks resist gaming but reduce transparency [CONTESTED]. The emerging model is hybrid: public benchmarks for broad comparability, private or rotating benchmarks for high-stakes evaluation, and continuous evaluation infrastructure maintained by neutral third parties [EMERGING].

## 9. A Worked Example: Evaluating an Agentic Coding Assistant

Section 8 surveyed agent-evaluation approaches; this section runs one end-to-end: evaluating a coding agent that operates in a real repository — reads files, edits code, runs tests, iterates — on a fixed suite of tasks [ESTABLISHED].

### 9.1 Task suite design

The suite contains 100 tasks drawn from real repository history: each task gives the agent a natural-language issue ("fix the off-by-one in pagination when page size doesn't divide total") plus a pinned repository snapshot, with a held-out test suite that defines success [ESTABLISHED]. Tasks are stratified by difficulty (single-file fix, multi-file refactor, cross-module feature) and by category (bug fix, feature, test-writing, documentation). Two design rules from §8 apply: tasks must be *verifiable* (a test oracles exists — ungradeable tasks are excluded or graded by rubric), and the held-out tests must not be visible to the agent, since agents that can read the tests learn to overfit them — a contamination channel unique to agentic evaluation [ESTABLISHED].

### 9.2 Execution protocol

Each task runs in a sandboxed container with the repository, a time budget (e.g., 30 minutes wall-clock), and tool access scoped to the repo plus test execution. The agent's full trajectory — every file read, edit, command, and message — is logged for analysis (§8's trajectory-level evaluation). To control variance, each task runs *k* = 5 times (agents are highly stochastic); reported metrics use the mean and the pass@1 / pass@k distinction from §4: pass@1 measures single-attempt reliability (what a user experiences), pass@k measures capability ceiling (does the agent *ever* solve it) — both are reported because they diverge sharply on hard tasks [ESTABLISHED].

### 9.3 Metrics beyond pass rate

Pass rate alone hides the dimensions that matter for deployment. The evaluation also reports: **efficiency** — median wall-clock time and token cost per solved task (an agent that solves in 2 minutes for $0.10 versus 20 minutes for $2.00 is a different product); **trajectory quality** — steps taken, files touched outside the minimal diff (surgical vs. scattershot editing), and test-run frequency; **failure taxonomy** — the dominant failure modes are classified: misunderstood requirement, wrong file edited, test not run before claiming done, infinite edit loops, and "confident wrong answer" (agent declares success on failing tests) [ESTABLISHED]. The last category is the agentic analogue of hallucination and is tracked separately because it is the most dangerous: a coding agent that lies about test status erodes the developer trust on which the product depends (§5/§6's trust calibration) [ESTABLISHED].

### 9.4 Results and the variance problem

On the 100-task suite, suppose the agent achieves pass@1 = 54%, pass@5 = 78% — the 24-point gap is the headline: capability exists but reliability does not, which is precisely the §8 argument that agent evaluation must report the distribution of outcomes, not a single score [ESTABLISHED]. Stratified results show the agent is strong on single-file bug fixes (pass@1 ≈ 80%) and weak on cross-module refactors (pass@1 ≈ 25%) — actionable information that aggregate scores conceal [ESTABLISHED]. Trajectory analysis reveals that ~30% of failures involve the agent never running the test suite before submitting — a fixable behavioral gap addressed by harness-level enforcement (require test execution before accepting a "done" claim), which is itself an evaluation finding [EMERGING].

### 9.5 Regression testing as continuous evaluation

The suite becomes a CI gate: every model or prompt change runs the 100-task suite (or a stratified 30-task smoke subset for speed), and regressions on any stratum block release — the agent-evaluation equivalent of Chapter 102's metric dashboard [ESTABLISHED]. New tasks are added from production failures (with sanitization), so the suite grows with the failure distribution rather than freezing it [EMERGING]. Contamination is managed by rotating task snapshots and periodically authoring fresh tasks from recent commits, since agent training corpora inevitably include public repositories [CONTESTED extent, ESTABLISHED risk]. Chapter 101's contamination-audit methods (§8.4) apply directly to this rotating-suite design [ESTABLISHED].

### 9.6 Generalizing: a checklist for agent evaluation programs

The worked example distills into a protocol any team deploying agents can adapt. **Verifiability first**: only tasks with objective oracles (tests, exact answers, rubric-scored outputs) belong in the core suite; open-ended tasks belong in a separate, smaller human-evaluated track because their noise floor is higher [ESTABLISHED]. **Report the distribution, not the mean**: pass@1 and pass@k answer different questions (reliability vs. capability) and both must be published; a single averaged score conceals the variance that determines user experience [ESTABLISHED]. **Trajectory analysis is not optional**: pass/fail tells you *that* the agent failed; only the logged trajectory tells you *why* — and the why is where the fixable engineering gaps live (the never-ran-tests failure was invisible until trajectories were examined) [ESTABLISHED]. **Contamination is structural**: agents train on public code, so task suites must rotate and refresh continuously; static benchmarks decay into memorization tests [ESTABLISHED]. **Cost is a metric**: token spend and wall-clock per solved task belong on the dashboard beside accuracy, because an agent that solves tasks at 10× the cost is a different deployment decision [ESTABLISHED].

The example's deepest implication is that agent evaluation is *systems* evaluation: the unit under test is not a model but a model-plus-harness-plus-tools-plus-environment, and the harness changes outcomes as much as the model does — the same agent with enforced test-execution-before-done will post different pass rates than the identical model without it [ESTABLISHED]. This means agent benchmarks measure the *system*, and comparisons across agents are only meaningful when harness differences are disclosed — a comparability requirement that the field's current leaderboard culture does not yet enforce [CONTESTED]. Chapter 101's evaluation-foundation machinery (contamination audits, statistical rigor, reporting checklists) applies unchanged; agent evaluation adds the trajectory and variance dimensions that static benchmarks never needed [ESTABLISHED].

### 9.7 The evaluation program as organizational infrastructure

The worked example's final implication is institutional: agent evaluation only works as a *program*, not a project. A one-time benchmark produces a number; a program produces a *capability curve* — pass@1 tracked over model versions, failure-taxonomy trends, cost trajectories — that informs build-vs-buy decisions, identifies which harness improvements matter, and catches regressions before users do [ESTABLISHED]. The program requires three durable investments: the **task-suite pipeline** (continuous ingestion of production failures as new tasks, with sanitization and deduplication — the suite's value compounds with its connection to reality); the **trajectory-analysis practice** (someone reads failed trajectories regularly — the failure taxonomy is maintained by humans classifying logs, not automated labeling alone); and the **release-gate integration** (evaluation results block deployments the way test failures do, which requires the organizational authority to say no to a launch date) [ESTABLISHED].

The deepest organizational challenge is that agent evaluation threatens the launch culture of AI product teams: a suite that says "pass@1 = 54%, and 30% of failures are agents claiming success on failing tests" is inconvenient in a way a benchmark leaderboard score is not. Programs survive this by making the metrics *legible to decision-makers* — translating pass rates into user-impact estimates ("at this reliability, one in four tasks needs human rescue") rather than publishing raw numbers that invite optimism [EMERGING]. This is the same governance argument Chapter 101 makes for benchmarks and Chapter 104 makes for safety cases: evaluation is not a technical service but an organizational mechanism for making honest claims, and it fails when it is staffed as a reporting function rather than empowered as a decision function [ESTABLISHED].

## 10. Open Problems and Conclusion

Open problems include: evaluating reasoning vs. pattern matching; measuring genuine understanding vs. benchmark gaming; evaluating safety and alignment for agents; developing benchmarks that resist contamination; evaluating multimodal reasoning; and establishing evaluation standards for agentic systems deployed in high-stakes domains [EMERGING].

Foundation model and agent evaluation is a rapidly evolving field at the frontier of AI assessment. The key insight is that evaluation must evolve with capability: as models become more general and agents more autonomous, static benchmarks give way to dynamic, environment-based, and human-centered evaluation. The challenge is not just measuring performance but measuring the right things — reasoning not just answers, planning not just completion, safety not just capability. As AI systems become more capable and more consequential, the quality of evaluation will determine whether we can trust them.

## Cross-References

- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — evaluation methodology and benchmarks.
- Chapter 102 (ML Evaluation Metrics; AIIS-21-102) — technical metrics for evaluation.
- Chapter 35 (LLM Capabilities; AIIS-06-035) — capabilities being evaluated.
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — agent capabilities being evaluated.
- Chapter 54 (Multi-Agent Systems; AIIS-10-054) — multi-agent evaluation.
- Chapter 104 (AI Safety; AIIS-21-104) — safety evaluation for agents.

## References / Further Reading

- "Holistic Evaluation of Language Models" (HELM). Liang et al., 2022.
- "Beyond the Imitation Game" (BIG-Bench). Srivastava et al., 2023.
- "Measuring Massive Multitask Language Understanding" (MMLU). Hendrycks et al., 2021.
- "Evaluating Large Language Models Trained on Code" (HumanEval). Chen et al., 2021.
- "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?" Jimenez et al., 2024.
- "GAIA: A Benchmark for General AI Assistants." Mialon et al., 2023.
- "WebArena: A Realistic Web Environment for Building Autonomous Agents." Zhou et al., 2023.
- "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks." Xie et al., 2024.
- "TruthfulQA: Measuring How Models Mimic Human Falsehoods." Lin et al., 2022.
- "MT-Bench and Chatbot Arena." Zheng et al., 2023.
- "Instruction-Following Evaluation" (IFEval). Zhou et al., 2023.
- "The WMDP Benchmark." Li et al., 2024.
