---
domain_id: 210
title: Prospect Theory and Decision Under Risk
department: Behavioral, Experimental & Social Economics
status: DRAFT COMPLETE
agent: behavioral-econ-researcher
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/22_BEHAVIORAL_AND_EXPERIMENTAL_ECONOMICS/210_prospect-theory-decision-under-risk.md
document_type: document
last_reviewed: 2026-11-24
---

# Prospect Theory and Decision Under Risk


## 1. Definition, scope, boundaries

Prospect theory is a descriptive model of decision-making under risk and uncertainty, developed by Daniel Kahneman and Amos Tversky (1979). It challenges expected utility theory's assumptions by introducing reference dependence (outcomes evaluated relative to a reference point), loss aversion (losses loom larger than gains), and nonlinear probability weighting.

The theory has two phases: the **editing phase** (how people frame and simplify choices) and the **evaluation phase** (how they assess outcomes relative to the reference point). It has become the dominant descriptive model of risky choice, with applications in finance (investor behavior), insurance (demand for coverage), health (medical decisions), and public policy (risk communication).

Boundaries: prospect theory is a component of behavioral economics; it overlaps with decision theory, psychology of judgment, and behavioral finance. It is distinct from expected utility theory (normative) though used to critique it.

## 2. Historical origins

- **Expected utility theory**: von Neumann-Morgenstern (1944), Savage (1954) — the normative benchmark prospect theory challenges.
- **Allais paradox** (1953): early evidence against expected utility; common ratio effect.
- **Ellsberg paradox** (1961): ambiguity aversion; uncertainty vs. risk.
- **Prospect theory** (Kahneman-Tversky 1979): the foundational paper; reference dependence, loss aversion, probability weighting.
- **Cumulative prospect theory** (Tversky-Kahneman 1992): rank-dependent version for gains and losses separately.
- **Applications**: behavioral finance (investor behavior), insurance demand, health decisions, risk communication.
- **Nobel Prize**: Kahneman (2002); prospect theory became mainstream.

## 3. Core concepts and terminology

- **Reference point**: the benchmark against which outcomes are evaluated; typically current wealth or status quo.
- **Reference dependence**: utility depends on outcome relative to reference point, not absolute wealth.
- **Loss aversion**: losses loom larger than gains; `λ ≈ 2` means losses hurt twice as much.
- **Diminishing sensitivity**: marginal utility decreases with distance from reference point; risk aversion for gains, risk seeking for losses.
- **Probability weighting**: people overweight small probabilities and underweight large ones; inverse-S curve.
- **Editing phase**: how people frame and simplify choices — coding outcomes as gains/losses, segregating probabilities, cancellation.
- **Evaluation phase**: how people assess outcomes relative to reference point.
- **Reflection effect**: risk aversion for gains, risk seeking for losses — mirror images.
- **Endowment effect**: loss aversion for possessions; WTA > WTP.
- **Status quo bias**: preference for current state; defaults powerful.

## 4. Philosophical and methodological foundations

Prospect theory is a **descriptive** model: it describes how people actually make decisions, not how they should. It challenges expected utility theory's normative assumptions (rationality, independence, expected utility maximization) with empirical evidence.

Methodologically, the field uses:
- **Lab experiments**: controlled choices under risk; certainty equivalents, willingness to pay/accept.
- **Field experiments**: real economic decisions (investment, insurance, health).
- **Natural experiments**: quasi-experimental variation in risk environments.
- **Neuroeconomics**: neural mechanisms of loss aversion, probability weighting.
- **Structural estimation**: estimate prospect theory parameters from choice data.

## 5. Mathematical and statistical foundations

- **Value function**: `v(x) = x^α` for `x ≥ 0`, `v(x) = -λ(-x)^β` for `x < 0`; `α = β ≈ 0.88` (diminishing sensitivity), `λ ≈ 2.25` (loss aversion).
- **Probability weighting**: `π(p) = p^γ / (p^γ + (1-p)^γ)^(1/γ)` with `γ ≈ 0.65`; overweight small probabilities, underweight large ones.
- **Expected prospect value**: `V = Σ π(p_i) v(x_i)`; replaces expected utility `EU = Σ p_i u(x_i)`.
- **Cumulative prospect theory**: rank-dependent weighting; `V = Σ π_i v(x_i)` where `π_i` depends on rank of outcomes.
- **Reference point dependence**: outcomes coded as gains/losses relative to reference point; utility evaluated on each segment separately.
- **Reflection effect**: risk aversion for gains (`v(x)` concave), risk seeking for losses (`v(x)` convex). 

## 6. Core principles

1. **Reference dependence matters.** Outcomes are evaluated relative to a reference point, not absolute wealth.
2. **Losses loom larger than gains.** Loss aversion creates asymmetry: `λ ≈ 2`.
3. **Diminishing sensitivity.** Marginal utility decreases with distance from reference point.
4. **Probability weighting is nonlinear.** Small probabilities overweighted, large probabilities underweighted.
5. **Risk attitudes differ for gains and losses.** Risk averse for gains, risk seeking for losses (reflection effect).
6. **Editing matters.** How choices are framed affects decisions.
7. **Endowment effect follows.** Loss aversion for possessions creates WTA > WTP.
8. **Certainty effects.** People overweight certainty; sure things preferred over gambles.
9. **Isolation effect.** People focus on distinctive features; ignore shared components.
10. **Dynamic inconsistency.** Reference points change over time; today's choices affect tomorrow's reference.

### The editing and evaluation phases

**Editing phase**: Before evaluating outcomes, people simplify choices through:
- **Coding**: outcomes framed as gains or losses relative to reference point.
- **Combination**: identical outcomes merged; probabilities summed.
- **Segregation**: sure things separated from risky components.
- **Cancellation**: common components ignored.
- **Simplification**: rounding probabilities and outcomes.
- **Dominance detection**: dominated options eliminated.

**Evaluation phase**: People assess outcomes using:
- **Value function**: `v(x)` for gains/losses relative to reference.
- **Decision weights**: `π(p)` nonlinear probability weighting.
- **Expected prospect value**: `V = Σ π(p_i) v(x_i)`.

## 7. Foundational theories

- **Expected utility theory**: von Neumann-Morgenstern, Savage — the normative benchmark.
- **Prospect theory** (Kahneman-Tversky): reference dependence, loss aversion, probability weighting.
- **Cumulative prospect theory** (Tversky-Kahneman): rank-dependent weighting for gains/losses.
- **Rank-dependent utility**: Quiggin's generalization; weighting by rank not probability.
- **Ambiguity aversion**: Ellsberg paradox; uncertainty vs. risk.
- **Behavioral finance**: investor behavior, market anomalies, bubbles.
- **Neuroeconomics**: neural mechanisms of loss aversion, probability weighting.

## 8. Advanced and contemporary developments

- **Cumulative prospect theory**: rank-dependent version; better fits data; separate weighting for gains/losses.
- **Neuroeconomics of prospect theory**: neural basis of loss aversion (amygdala, insula), probability weighting (vmPFC, striatum).
- **Applications in finance**: investor behavior, equity premium puzzle, disposition effect, momentum.
- **Health economics**: medical decision-making, vaccination, screening, treatment choices.
- **Insurance demand**: prospect theory explains low demand for insurance (probability weighting of small risks).
- **Risk communication**: how to communicate risks to the public; framing effects in risk messages.
- **Climate policy**: prospect theory applied to climate risk perception, insurance, adaptation.
- **Algorithmic decision-making**: AI systems inheriting human biases; prospect theory in machine learning.
- **Dynamic prospect theory**: learning, habit formation, changing reference points.
- **Social reference points**: fairness, envy, social comparison in reference point formation.
- **Intertemporal choice**: discounting, present bias, reference-dependent preferences over time.

### Cumulative prospect theory and beyond

Tversky and Kahneman's 1992 cumulative prospect theory improved the original by using rank-dependent weighting: outcomes are ranked, and probabilities are weighted by cumulative probabilities. This better fits data showing that people evaluate gambles by comparing outcomes to reference point. Subsequent work developed: rank-dependent utility (Quiggin), disappointment theory (Gul), and models with stochastic reference points.

## 9. Models, assumptions, frameworks

- **Prospect theory model**: reference-dependent utility with loss aversion and probability weighting.
- **Cumulative prospect theory model**: rank-dependent weighting for gains/losses separately.
- **Editing model**: how people frame and simplify choices.
- **Reference point model**: outcomes evaluated relative to benchmark.
- **Loss aversion model**: `λ > 1` creates asymmetry.
- **Probability weighting model**: `π(p)` nonlinear; overweight small, underweight large.
- **Reflection model**: risk aversion for gains, risk seeking for losses.
- **Endowment model**: loss aversion for possessions; WTA > WTP.

## 10. Formal derivations

Key derivations:

1. **Value function**: `v(x) = x^α` for `x ≥ 0`, `v(x) = -λ(-x)^β` for `x < 0`; `α = β ≈ 0.88`, `λ ≈ 2.25`; captures diminishing sensitivity and loss aversion.
2. **Probability weighting**: `π(p) = p^γ / (p^γ + (1-p)^γ)^(1/γ)` with `γ ≈ 0.65`; `π(p) > p` for small `p`, `π(p) < p` for large `p`.
3. **Expected prospect value**: `V = Σ π(p_i) v(x_i)`; replaces `EU = Σ p_i u(x_i)`; captures reference dependence and nonlinear weighting.
4. **Reflection effect**: For gains, `v(x)` concave → risk aversion; for losses, `v(x)` convex → risk seeking; mirror images around reference point.
5. **Endowment effect**: Loss aversion implies `WTA > WTP`; if endowed with good, selling feels like loss (painful); buying feels like loss too but less so.
6. **Certainty equivalent**: For gamble `G = (p, x; 1-p, y)`, CE solves `v(CE) = π(p)v(x) + π(1-p)v(y)`; loss aversion and probability weighting affect CE.

## 11. Empirical evidence

- **Prospect theory choices**: robust evidence for reference dependence, loss aversion, probability weighting across domains.
- **Loss aversion**: `λ` estimated at 1.5-2.5 across studies; robust but varies by context (gains vs. losses, goods vs. money).
- **Probability weighting**: overweighting small probabilities documented in insurance, gambling, health decisions; underweighting large probabilities.
- **Reflection effect**: risk aversion for gains, risk seeking for losses documented in lab and field.
- **Endowment effect**: WTA > WTP for mugs, pens, tickets, chocolate bars; robust but magnitude varies.
- **Disposition effect**: investors sell winners too early, hold losers too long — consistent with prospect theory.
- **Equity premium puzzle**: prospect theory explains high equity returns via loss aversion; investors require higher returns to compensate for loss aversion.
- **Insurance demand**: low demand for flood, health, crop insurance consistent with probability weighting (overweight small risks → underweight large losses? Actually overweight small probabilities leads to overestimating small risks; but loss aversion leads to under-insurance for large losses).
- **Allais paradox**: common ratio effect; people overweight certainty; consistent with probability weighting.
- **Ellsberg paradox**: ambiguity aversion; people prefer known risks to unknown risks.
- **Replication concerns**: prospect theory parameters vary across studies; context-dependent; some findings fail to replicate.

## 12. Research methods and measurement

- **Certainty equivalent method**: ask subjects to choose between sure amount and gamble; infer value function.
- **Willingness to pay/accept**: measure value of goods; endowment effect.
- **Choice experiments**: present risky choices; infer probability weighting.
- **Field experiments**: real investment, insurance, health decisions.
- **Neuroeconomics**: neural correlates of loss aversion, probability weighting.
- **Structural estimation**: estimate parameters from choice data.
- **Meta-analysis**: synthesize parameter estimates across studies.

## 13. Historical case studies

- **Kahneman-Tversky experiments**: certainty equivalents, willingness to pay, reflection effect; the foundational evidence.
- **Behavioral finance**: disposition effect (Shefrin-Statman), equity premium puzzle (Mehra-Prescott), investor behavior.
- **Insurance demand**: low demand for flood insurance (Kunreuther), health insurance, crop insurance; probability weighting explains under-insurance.
- **Health decisions**: vaccination hesitancy, screening uptake, treatment choices; loss aversion and probability weighting.
- **Climate policy**: risk perception, insurance, adaptation; prospect theory applied to long-term risks.
- **Retirement savings**: loss aversion in investment choices; myopic loss aversion (Benartzi-Thaler).
- **Gambling**: casino design exploits probability weighting; lotteries, slot machines, sports betting.
- **Consumer behavior**: framing effects in pricing, marketing, product design.
- **COVID-19**: vaccine hesitancy, risk perception, probability communication.
- **Allais paradox**: Maurice Allais's 1953 experiment; common ratio effect; early evidence against expected utility.

## 14. Contemporary applications

- **Financial regulation**: investor protection, disclosure simplification, cooling-off periods for complex products.
- **Insurance design**: framing, defaults, probability communication, product simplification.
- **Health policy**: risk communication, vaccination campaigns, screening programs, treatment choices.
- **Climate policy**: risk perception, insurance, adaptation, long-term risk communication.
- **Consumer protection**: dark patterns regulation, choice architecture, disclosure requirements.
- **AI and algorithms**: machine learning systems inheriting human biases; prospect theory in AI decision-making.
- **Public policy**: risk communication, nudge design, choice architecture.
- **Pension and retirement**: default options, escalation, simplified disclosures.
- **Tax policy**: framing, defaults, social norms in tax compliance.
- **Pandemic response**: vaccine hesitancy, risk communication, social norms.

## 15. Institutions, policies, real-world systems

Prospect theory informs: central banks (inflation expectations), financial regulators (investor protection), insurance regulators (product design), health agencies (risk communication), and consumer protection agencies (choice architecture). Institutions include: behavioral insights teams, risk communication guidelines, and disclosure requirements.

Policies include: disclosure simplification, default options, cooling-off periods, probability communication, and social norms. Real-world systems include: lab experiments, field experiments, insurance markets, financial markets, and health decision-making.

## 16. Competing schools and disagreements

- **Prospect theory vs. expected utility**: descriptive accuracy vs. normative benchmark.
- **Reference dependence**: is it a bias or rational response to context?
- **Loss aversion**: universal or context-dependent?
- **Probability weighting**: universal or culturally specific?
- **Normative vs. descriptive**: should policy aim for rational or actual behavior?
- **Debiasing vs. accommodation**: train people or design systems?
- **Aggregation**: do individual biases cancel in markets?

## 17. Limitations, criticisms, open problems

- **Prospect theory is descriptive, not normative**: it describes how people decide, not how they should; doesn't provide welfare benchmark.
- **Parameters vary across studies**: `λ`, `α`, `β`, `γ` estimates vary; context-dependent; no universal values.
- **Reference point is often assumed**: endogenous reference points underexplored; how do reference points form and change?
- **Editing phase is under-formalized**: the cognitive processes of editing are not fully modeled.
- **Individual biases may cancel in aggregate**: market-level implications unclear; efficiency may be preserved.
- **External validity**: lab findings may not generalize to field; WEIRD sample bias.
- **Long-term effects unknown**: how do reference points evolve? Dynamic prospect theory underdeveloped.
- **Cultural variation**: parameters may vary across cultures; WEIRD samples.
- **Integration with macroeconomics**: individual prospect theory doesn't easily aggregate to macro predictions.
- **Neuroeconomics integration**: neural mechanisms of parameters partially understood.
- **AI and algorithms**: machine learning systems may inherit or amplify biases.
- **Climate and long-term risk**: prospect theory applied to century-scale risks; adaptation uncertain.

## 18. Interdisciplinary connections

Prospect theory connects to: psychology (judgment and decision-making), neuroscience (neuroeconomics), economics (behavioral economics, finance), decision science, insurance, health economics, and public policy. It draws on cognitive psychology and decision theory.

## 19. Future research

- **Endogenous reference points**: how do reference points form, change, and adapt? Social comparison, aspiration, habit formation.
- **Dynamic prospect theory**: learning, habit formation, changing reference points over time.
- **Social reference points**: fairness, envy, social comparison in reference point formation.
- **Neuroeconomics of prospect theory**: neural mechanisms of loss aversion, probability weighting.
- **Cross-cultural variation**: parameters vary across cultures; WEIRD sample correction.
- **Aggregation and market implications**: how do individual biases aggregate? Market efficiency vs. anomalies.
- **AI and algorithmic prospect theory**: machine learning systems inheriting human biases.
- **Climate and long-term risk**: prospect theory applied to century-scale risks; adaptation.
- **Intertemporal choice**: discounting, present bias, reference-dependent preferences over time.
- **Disappointment theory**: Gul's model; reference points and disappointment.
- **Stochastic reference points**: probabilistic reference points; uncertainty about reference.
- **Real-world applications**: insurance, health, finance, climate — better parameter estimates.

## Extended Analysis — Prospect Theory, Cumulative Prospect Theory, and Applications

### Prospect Theory and the Value Function

Prospect theory — developed by Kahneman and Tversky (1979) — is a major alternative to expected utility theory: it argues that people evaluate outcomes relative to a reference point (not absolute wealth), that losses are weighted more heavily than gains (loss aversion), and that probabilities are distorted (overweighting small probabilities, underweighting moderate-to-large probabilities). The key elements of prospect theory are: (1) the value function — which is concave for gains (risk aversion) and convex for losses (risk seeking), with a steeper slope for losses than for gains (loss aversion); (2) the probability weighting function — which overweights small probabilities and underweights moderate-to-large probabilities; and (3) the editing phase — which involves simplifying the decision problem through mental accounting and framing. The empirical literature has found strong evidence for prospect theory: people exhibit loss aversion (losses are weighted roughly twice as heavily as gains); they exhibit probability weighting (overweighting small probabilities, underweighting moderate-to-large probabilities); and they exhibit framing effects (decisions are affected by how outcomes are framed). The modern literature has developed methods for applying prospect theory to economic decisions and for designing policies that account for prospect-theory biases.

### Cumulative Prospect Theory and Rank-Dependent Utility

Cumulative prospect theory — developed by Tversky and Kahneman (1992) — extends prospect theory to choices with multiple outcomes: it uses rank-dependent utility (where probabilities are weighted by their rank, not their magnitude) and cumulative probability weighting (where probabilities are weighted cumulatively). The key advantage of cumulative prospect theory is that it avoids the violations of stochastic dominance that arise in original prospect theory; and it provides a more flexible framework for analyzing choices with multiple outcomes. The empirical literature has found strong evidence for cumulative prospect theory: people exhibit rank-dependent preferences (preferences depend on the ranking of outcomes); they exhibit cumulative probability weighting (probabilities are weighted cumulatively); and they exhibit framing effects (decisions are affected by how outcomes are framed). The modern literature has developed methods for applying cumulative prospect theory to economic decisions and for designing policies that account for cumulative-prospect-theory biases.

### Applications of Prospect Theory

Prospect theory has been applied to a wide range of economic decisions: investment decisions (prospect theory explains why investors are risk-averse for gains and risk-seeking for losses); insurance decisions (prospect theory explains why people are willing to pay premiums to avoid small-probability losses); labor-market decisions (prospect theory explains why workers are risk-averse about wage changes); and consumption decisions (prospect theory explains why people are willing to pay more for products that are framed as gains rather than losses). The empirical literature has found that prospect theory provides a better explanation for many economic decisions than expected utility theory: it explains why people exhibit loss aversion, probability weighting, and framing effects; and it provides a more realistic model of economic decision-making. The modern literature has developed methods for applying prospect theory to economic decisions and for designing policies that account for prospect-theory biases.

### The Future of Prospect Theory and Decision-Making Under Risk

The future of prospect theory and decision-making under risk is uncertain: prospect theory may continue to evolve (through cumulative prospect theory, rank-dependent utility, and other extensions); or it may be replaced by new theories (through neuroeconomics, computational models, and machine learning). The key challenges are: (1) integration (integrating prospect theory with other theories of decision-making); (2) application (applying prospect theory to new domains of economic decision-making); (3) policy (using prospect theory to design policies that account for decision-making biases); and (4) measurement (measuring prospect-theory parameters in different contexts). The modern literature has developed methods for analyzing the future of prospect theory using scenario analysis and for designing policies that account for prospect-theory biases.
## 20. Synthesis

Prospect theory is the dominant descriptive model of decision-making under risk and uncertainty. Built on Kahneman-Tversky's 1979 paper, it introduces reference dependence (outcomes evaluated relative to a benchmark), loss aversion (losses loom larger than gains), and nonlinear probability weighting (small probabilities overweighted, large underweighted). Its central insight is that people do not evaluate outcomes in absolute terms: they care about gains and losses relative to a reference point, losses hurt more than gains feel good, and they distort probabilities. The theory has transformed economics — explaining investor behavior, insurance demand, health decisions, and market anomalies — and has become essential for policy design (risk communication, choice architecture). The field's deepest debates — descriptive vs. normative, universality of parameters, aggregation — remain unresolved but are essential for understanding how people actually make risky decisions. Prospect theory remains the foundation of behavioral economics and the most influential descriptive model in decision science.
