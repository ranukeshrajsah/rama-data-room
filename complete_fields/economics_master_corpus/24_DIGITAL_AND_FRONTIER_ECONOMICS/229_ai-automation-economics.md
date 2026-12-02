---
domain_id: 229
title: AI and Automation Economics
department: Digital and Frontier Economics
status: DRAFT COMPLETE
agent: econ-rewrite-agent
date: 2026-11-24
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/24_DIGITAL_AND_FRONTIER_ECONOMICS/229_ai-automation-economics.md
document_type: document
last_reviewed: 2026-11-24
---

# AI and Automation Economics

## 1. Definition, Scope, and Boundaries

AI and automation economics is the study of how artificial intelligence and automation technologies affect production, labor markets, wages, inequality, market structure, and aggregate growth. It covers: the economics of AI as a general-purpose technology (GPT); task-based models of automation (which tasks machines perform vs. which humans retain); the displacement-versus-augmentation debate; skill-biased and task-biased technological change; the wage and employment effects of robots and AI; AI's contribution to productivity and the productivity paradox; the industrial organization of AI markets (foundation models, compute, concentration); and the macroeconomic implications of AI investment (capex cycles, potential growth).

This domain connects labor economics, growth theory, industrial organization, and macroeconomics. It overlaps with digital economics (226), data economics (228), and robotics (234) but focuses specifically on AI-driven automation and its labor and macroeconomic consequences.

## 2. Historical Origins

The intellectual foundations are older than AI. Ricardo's chapter on machinery (1821) first raised the displacement question; Marx's reserve army and automation analyses followed. The task-based framework emerged from Autor, Levy, and Murnane (2003) — "the skill content of recent technological change" — which argued that computers substitute for routine cognitive and manual tasks while complementing non-routine tasks.

The modern literature began with Autor, Katz, and Krueger's skill-premium work and Acemoglu and Autor's task framework (2011). Acemoglu and Restrepo's "tasks" model (2018, 2019) provided the formal framework: automation displaces tasks from labor, new tasks created by technology raise labor demand, and the net effect depends on the balance. The 2010s brought robot-adoption studies (Graetz–Michaels 2015; Acemoglu–Restrepo 2017; Dauth et al. 2017), and the 2020s brought generative-AI exposure measurement (Felten et al. 2021 AI Occupational Exposure; Webb 2020 O*NET-based exposure; Eloundou et al. 2023 GPT exposure).

The GPT framework (David 1990; Bresnahan–Trajtenberg 1995) supplies the long-diffusion lens: general-purpose technologies require complementary innovations and organizational change before productivity effects appear — explaining the AI productivity paradox.

## 3. Core Concepts and Terminology

- **Task-based framework**: production organized into tasks; technology changes which tasks labor vs. capital performs — displacement (automation) and reinstatement (new tasks) are the key margins.
- **Routine-biased technological change (RBTC)**: automation substitutes for routine tasks (codifiable rules) while complementing non-routine tasks — the empirical regularity of 1980–2010.
- **Skill-biased technological change (SBTC)**: technology raises demand for skilled labor — the earlier framing superseded by task-based analysis.
- **Displacement effect**: automation reduces labor demand by taking over tasks previously done by workers.
- **Reinstatement effect**: new tasks created by technology raise labor demand — the offsetting margin.
- **Productivity paradox**: the gap between AI investment and measured productivity gains — Solow's 1987 quip ("you can see the computer age everywhere but in the productivity statistics") now applied to AI.
- **AI exposure measures**: task-based indices (Felten AIIOE; Webb's O*NET exposure; Eloundou et al. GPT exposure) quantifying which occupations are most exposed.
- **Skill premium**: the wage gap between skilled and unskilled labor — affected by whether AI substitutes for or complements skills.
- **Capital–labor substitution elasticity**: the elasticity of substitution between capital and labor — estimates around 0.3–1.0 depending on method.
- **Acemoglu–Restrepo task framework**: formal model where production is a CES aggregate of task inputs; automation reduces the labor share of tasks; new tasks expand it.
- **AI capex cycle**: massive investment in compute and models — a macroeconomic demand and potential-growth question.
- **General-purpose technology (GPT)**: a technology with pervasive use, strong complementarities, and long diffusion lags — AI's classification.

## 4. Philosophical/Methodological Foundations

AI economics draws on growth theory (GPT diffusion, endogenous growth), labor economics (task framework, skill premium, displacement), industrial organization (AI market structure, compute markets), and macroeconomics (capex cycles, potential growth, distributional effects). The central theoretical question: **does AI substitute for labor (displacement) or complement it (augmentation), and at what speed?**

Two competing frameworks organize the debate. The **task framework** (Acemoglu–Restrepo; Autor) models technology as changing the task allocation between labor and capital — displacement and reinstatement are separate margins whose balance determines labor demand. The **GPT framework** (David; Bresnahan–Trajtenberg) emphasizes that general-purpose technologies diffuse slowly through complementary innovation — explaining why productivity effects lag investment by decades.

Methodologically, the field faces an identification challenge: AI exposure measures are task-based predictions, not causal estimates. The gap between exposure (potential) and actual displacement (realized) depends on adoption speed, complementary investments, and institutional adjustment — making short-run forecasts unreliable.

## 5. Mathematical and Statistical Foundations

**Acemoglu–Restrepo task framework.** Production aggregates tasks via CES:

$$Y = \left[\int_0^1 \left[A_i(x_i)\right]^{\frac{\sigma-1}{\sigma}} dx_i^{\frac{\sigma}{\sigma-1}}\right]^{\frac{\sigma}{\sigma-1}}$$

where tasks $i$ are performed by labor or capital, $x_i$ is input, and $A_i$ is task-augmenting technology. Automation reallocates tasks from labor to capital (displacement); new tasks expand the task set (reinstatement). The labor share of tasks $s_L$ determines labor demand — automation reduces $s_L$, new tasks increase it.

**Autor–Levy–Murnane routine-task model.** Tasks are routine (codifiable rules) or non-routine (judgment, physical adaptability). Computers substitute for routine tasks — both cognitive (bookkeeping, clerical) and manual (repetitive assembly). The displacement is strongest for middle-skill workers whose tasks are most routine — explaining job polarization (growth at top and bottom, decline in middle).

**Skill-premium model.** With two skill types, production $Y = A K^\alpha (L_s^{\beta_s} L_u^{\beta_u})^{1-\alpha}$, the skill premium $w_s/w_u$ equals $(\beta_s/\beta_u)(L_u/L_s)$ — the neutral shifter $A$ cancels, so the premium is governed by relative supplies; a skill bias that moves the premium requires asymmetric treatment of skill types (e.g., CES aggregation or skill-biased task allocation). SBTC raises the premium under such asymmetric augmentation; RBTC can lower it if routine middle-skill labor is displaced.

**Exposure measures.** Felten et al.'s AI Occupational Exposure (AIIOE) maps AI capabilities (from arXiv/GitHub data) to O*NET task descriptions via NLP similarity, then aggregates to occupation exposure scores. Webb's measure uses patent text. Eloundou et al. estimate that ~80% of U.S. workers have ≥10% of tasks exposed to GPTs. These are *exposure* measures — potential, not realized, effects.

**CES aggregate production with automation.** Acemoglu–Restrepo (2018) use a two-factor CES: $Y = [\gamma(A_L L)^{\frac{\sigma-1}{\sigma}} + (1-\gamma)(A_K K)^{\frac{\sigma-1}{\sigma}}]^{\frac{\sigma}{\sigma-1}}$. Automation is capital-augmenting; the elasticity of substitution $\sigma$ determines whether automation raises or lowers labor share. With $\sigma<1$ (complements), automation can raise labor demand through reinstatement.

## 6. Core Principles

1. **Automation is task-based, not job-based.** Technology changes which tasks machines perform; jobs bundle tasks — displacement occurs at task level, not occupation level.
2. **Displacement and reinstatement are separate margins.** Automation reduces labor demand; new tasks created by technology raise it — net effect is ambiguous and context-dependent.
3. **Routine tasks are most exposed.** Codifiable-rule tasks (clerical, assembly, bookkeeping) face the highest substitution risk — explaining job polarization.
4. **Skill effects are two-sided.** AI can substitute for skilled labor (displacing professionals) or complement it (augmenting judgment) — the net premium effect is contested.
5. **Exposure ≠ displacement.** Task-based exposure measures predict potential, not realized effects — adoption speed, complements, and institutions mediate.
6. **GPT diffusion is slow.** General-purpose technologies require complementary innovation and organizational change — productivity effects lag investment by years or decades.
7. **AI capex is a macro phenomenon.** Massive compute investment is both a demand boom and a supply-side bet — its macroeconomic effects depend on whether it translates to productivity.
8. **Distribution matters more than aggregate.** Even if AI raises aggregate productivity, its labor-market distribution (who gains, who loses) determines political and social sustainability.

## 7. Foundational Theories

- **Acemoglu–Restrepo tasks model** (2018, 2019): formal framework — displacement and reinstatement margins; automation's effect on labor share.
- **Autor–Levy–Murnane** (2003): routine-task framework — the empirical regularity of RBTC and job polarization.
- **Autor–Katz–Krueger skill premium**: SBTC and the skill-premium literature.
- **Acemoglu–Autor task framework** (2011): the synthesis of SBTC and RBTC into task-based analysis.
- **David GPT framework** (1990): general-purpose technology diffusion — why productivity lags.
- **Bresnahan–Trajtenberg** (1995): GPT as a source of growth — complementarities and organizational change.
- **Graetz–Michaels** (2015): robot adoption and employment — the first large-scale robot-labor estimates.
- **Acemoglu–Restrepo robots** (2017): US commuting-zone evidence — robots reduce employment and wages locally.
- **Dauth et al.** (2017): German establishment-level robot adoption — task-based adjustment within firms.
- **Felten et al. AIIOE** (2021, 2023): AI exposure measurement — the empirical tool for the AI era.
- **Webb O*NET exposure** (2020): patent-based AI exposure — which occupations face which AI capabilities.
- **Eloundou et al.** (2023): GPT exposure — ~80% of workers have ≥10% task exposure.

## 8. Advanced/Contemporary Developments

- **Generative AI exposure**: the 2020s wave — ChatGPT (2022), GPT-4, Claude, Gemini — task-based exposure measures showing concentrated exposure in professional, technical, and administrative occupations.
- **AI capex boom**: massive investment in compute (NVIDIA, data centers, cloud) — a macroeconomic demand and supply-side question; whether it translates to measured productivity is the key uncertainty.
- **AI and wage effects**: early evidence (Noy–Zhang 2023 on ChatGPT writing tasks; Brynjolfsson–Li–Raymond 2023 on customer-support AI) shows productivity gains for exposed workers — augmentation, not displacement, in early adopters.
- **AI market structure**: foundation-model concentration (OpenAI, Google, Anthropic, Meta), compute economies of scale, and the "AI oligopoly" question.
- **Automation and inequality**: whether AI narrows or widens wage inequality — depends on whether it substitutes for or complements skills at different levels.
- **Robot adoption and reshoring**: automation's role in bringing production home (domain 234) — capital-labor substitution enabling domestic production.
- **AI regulation and labor**: proposed AI taxes, robot taxes, and adjustment policies — the policy response to displacement risk.
- **Productivity paradox 2.0**: the question whether AI's productivity effects will appear in aggregate statistics — the GPT framework predicts delay.

## 9. Models, Assumptions, Frameworks

### 9.1 Acemoglu–Restrepo task framework

Production aggregates a continuum of tasks $i \in [0,1]$ via CES:

$$Y = \left[\int_0^1 \left[A_i(x_i)\right]^{\frac{\sigma-1}{\sigma}} dx_i^{\frac{\sigma}{\sigma-1}}\right]^{\frac{\sigma}{\sigma-1}},$$

where $x_i$ is input to task $i$ and $A_i$ is task-specific technology. Tasks can be performed by labor ($L$) or capital/robots ($K$). Automation reallocates tasks from labor to capital (displacement); new tasks expand the set (reinstatement). The labor share of tasks $s_L$ determines labor demand. Automation reduces $s_L$; new tasks increase it. The net effect on labor demand depends on the balance — displacement can dominate (task displacement without sufficient reinstatement) or be offset (new tasks expand labor demand).

### 9.2 Routine-task polarization model

Autor–Levy–Murnane divide tasks into routine (codifiable rules — clerical, assembly, bookkeeping) and non-routine (judgment, physical adaptability, interpersonal). Computers substitute for routine tasks at both cognitive and manual levels. Workers whose tasks are most routine (middle-skill) face the greatest displacement — explaining job polarization: employment growth at top (high-skill non-routine) and bottom (low-skill non-routine service), decline in middle.

### 9.3 CES production with capital–labor substitution

$Y = [\gamma(A_K K)^{\frac{\sigma-1}{\sigma}} + (1-\gamma)(A_L L)^{\frac{\sigma-1}{\sigma}}]^{\frac{\sigma}{\sigma-1}}$. The elasticity of substitution $\sigma$ determines whether capital deepening raises or lowers labor share. With $\sigma < 1$ (imperfect substitutes), capital deepening reduces labor share; with $\sigma > 1$, it raises it. Empirical estimates of $\sigma$ range from ~0.3 (Karabarbounis–Neiman) to ~1.0 — the parameter determining automation's distributional effects.

### 9.4 Skill-premium with SBTC/RBTC

Production $Y = A K^\alpha (L_s^{\beta_s} L_u^{\beta_u})^{1-\alpha}$ with skilled ($s$) and unskilled ($u$) labor. Competitive wages equal marginal products, $w_s=\partial Y/\partial L_s$ and $w_u=\partial Y/\partial L_u$; since $Y$ is Cobb–Douglas in the two labor aggregates, $w_i=(1-\alpha)\beta_i\,Y/L_i$ and the skill premium is

$$\frac{w_s}{w_u} = \frac{\beta_s}{\beta_u}\cdot\frac{L_u}{L_s} = \frac{\beta_s}{\beta_u}\left(\frac{L_s}{L_u}\right)^{-1}.$$

The neutral shifter $A$ cancels — under this aggregation the premium is pinned by relative supplies and the $\beta$ weights. Skill-biased technical change requires asymmetric treatment of the two skill types — formally, replacing the Cobb–Douglas labor nest with a CES aggregate between skilled and unskilled labor (or skill-biased task allocation in the Acemoglu–Restrepo framework), under which the premium rises with the skill bias. RBTC can lower the premium if routine middle-skill labor is displaced faster than skilled labor is complemented.

## 10. Formal Derivations

### 10.1 Labor-share effect of automation

In the Acemoglu–Restrepo framework, let $s_L$ be the labor share of tasks. Automation reduces $s_L$ by reallocating tasks to capital; reinstatement increases it by adding new labor tasks. The change in labor demand is

$$\frac{d\log L}{d\log A_{auto}} = -\underbrace{\frac{\partial s_L}{\partial A_{auto}}}_{\text{displacement}} + \underbrace{\frac{\partial s_L}{\partial N_{tasks}}}_{\text{reinstatement}},$$

where $A_{auto}$ is automation technology and $N_{tasks}$ is the mass of new tasks. If reinstatement < displacement, labor demand falls — the formal condition for net displacement. Empirically, the balance has varied: 1980–2010 saw reinstatement roughly offset displacement (wage polarization without aggregate employment loss); AI exposure measures suggest displacement risk is rising in professional occupations.

### 10.2 Skill premium under SBTC

With $Y = A K^\alpha (L_s^{\beta_s} L_u^{\beta_u})^{1-\alpha}$ and competitive labor markets, FOCs equate wages to marginal products. Writing $H = L_s^{\beta_s}L_u^{\beta_u}$,

$$w_s = \frac{\partial Y}{\partial L_s} = (1-\alpha)\beta_s\,A K^\alpha H^{-\alpha}\,L_s^{\beta_s-1}L_u^{\beta_u} = (1-\alpha)\beta_s\,\frac{Y}{L_s}, \qquad w_u = (1-\alpha)\beta_u\,\frac{Y}{L_u},$$

so the skill premium is $w_s/w_u = (\beta_s/\beta_u)(L_u/L_s)$ — the neutral shifter $A$ cancels (see §9.4 for why a skill bias requires asymmetric aggregation). The standard result survives: the premium is decreasing in relative supply $L_s/L_u$ — explaining why the 1980–2000 premium rise was partly offset by skill-supply growth (college expansion).

### 10.3 Exposure index construction

Felten et al.'s AIIOE: for each occupation $o$ and AI capability $c$, compute similarity $s_{oc}$ between O*NET task descriptions and AI capability descriptions (via NLP embeddings). Exposure score $E_o = \sum_c s_{oc} \cdot w_c$ where $w_c$ weights capability importance. Aggregate to occupation and wage-bill exposure. The index measures *potential* exposure — the fraction of tasks an AI could perform — not realized displacement. Validation: occupations with high AIIOE show early AI-adoption patterns.

### 10.4 CES substitution and labor share

For $Y = [\gamma(A_K K)^{\rho} + (1-\gamma)(A_L L)^{\rho}]^{1/\rho}$ with $\rho = (\sigma-1)/\sigma$, the labor share is

$$s_L = (1-\gamma)\left(\frac{w}{A_L}\right)^{1-\sigma}\left[\gamma\left(\frac{r}{A_K}\right)^{1-\sigma} + (1-\gamma)\left(\frac{w}{A_L}\right)^{1-\sigma}\right]^{-1}.$$

When $\sigma<1$, capital deepening ($K\uparrow$) reduces $s_L$; when $\sigma>1$, it raises $s_L$. Empirical estimates cluster below 1 — implying automation tends to reduce labor share unless offset by reinstatement or wage growth.

## 11. Empirical Evidence

- **Job polarization (1980–2010)**: employment growth at top (high-skill) and bottom (low-skill service), decline in middle (routine) — consistent with RBTC; Autor–Dorn 2013 documented the U.S. pattern.
- **Robot adoption effects**: Graetz–Michaels (2015) found robot adoption explains ~half of U.S. manufacturing employment decline 1990–2007; Acemoglu–Restrepo (2017) found each additional robot per 1,000 workers reduces employment-population ratio by ~0.2pp and wages by ~0.4% in commuting zones.
- **German establishment evidence**: Dauth et al. (2017) found robot adoption reduces low-skill employment within firms but doesn't reduce total employment — task-based adjustment.
- **AI exposure**: Felten AIIOE, Webb, and Eloundou et al. consistently find exposure concentrated in professional, technical, and administrative occupations — higher-wage workers face more exposure than routine manual workers (inverting the RBTC pattern).
- **Early AI productivity effects**: Noy–Zhang (2023) found ChatGPT improved writing-task productivity ~40% for exposed workers; Brynjolfsson–Li–Raymond (2023) found customer-support AI raised productivity ~14% with largest gains for novices — augmentation evidence.
- **Skill premium**: the college premium rose 1980–2000 then stabilized/declined slightly — consistent with skill-supply growth offsetting SBTC.
- **Productivity paradox**: AI capex is large but measured productivity gains remain modest through 2024 — consistent with GPT diffusion lags.

## 12. Research Methods and Measurement

- **Task-based exposure indices**: NLP matching of AI capabilities to O*NET tasks — exposure, not causal effects.
- **Robot adoption data**: IFR robot statistics, firm-level adoption surveys — measuring automation intensity.
- **Natural experiments**: robot adoption timing, AI tool rollouts, trade shocks (China shock as automation catalyst).
- **Field experiments**: AI tool randomization (Noy–Zhang; Brynjolfsson et al.) — causal productivity effects.
- **Structural models**: task-framework estimation, CES production estimation.
- **Measurement challenges**: exposure vs. displacement; intangibles in productivity; AI's contribution to GDP; distributional effects within occupations.

## 13. Historical Case Studies

- **Industrial Revolution displacement fears**: the Luddite protests (1811–1816) — the first automation-labor conflict; history shows displacement was offset by new tasks over decades.
- **Agricultural mechanization**: tractors and combines displaced farm labor 1900–1960 — employment fell from ~40% to ~2% of U.S. workforce; labor moved to manufacturing and services — the canonical long-run adjustment.
- **Routine-biased change 1980–2010**: computers, ATMs, ERP systems — job polarization documented by Autor, Dorn, Hanson.
- **Industrial robots 1990–2010**: automotive and electronics automation — Graetz–Michaels evidence on employment and wage effects.
- **China shock and automation**: import competition accelerated robot adoption (Acemoglu–Restrepo 2018) — trade as an automation catalyst.
- **Generative AI 2022–present**: ChatGPT and successors — the first GPT-class technology with immediate labor-market exposure; early evidence shows augmentation for adopters.
- **AI capex boom**: NVIDIA, data centers, cloud infrastructure — the largest technology investment cycle since the dot-com era; whether it translates to productivity is the key question.

## 14. Contemporary Applications

- **Labor policy**: adjustment assistance, reskilling, portable benefits — responding to displacement risk.
- **AI regulation**: proposed AI taxes, robot taxes, and safety rules — the policy toolkit forming.
- **Education**: whether to train for AI-exposed or AI-complementary skills — the curriculum question.
- **Industrial policy**: AI investment, compute infrastructure, domestic AI capacity — national strategies.
- **Tax policy**: taxing AI/robot adoption vs. labor — the automation-tax debate.
- **Competition policy**: AI market concentration, compute access, open-source vs. proprietary models.

## 15. Institutions, Policies, Real-World Systems

- **AI labs**: OpenAI, Google DeepMind, Anthropic, Meta AI, xAI — the frontier-model developers.
- **Compute infrastructure**: NVIDIA, cloud providers (AWS, Azure, GCP), data-center operators — the physical substrate.
- **Regulators**: competition authorities (AI merger review), labor agencies (displacement monitoring), AI-specific regulators (EU AI Act).
- **International bodies**: OECD (AI policy), ITU, UN — multilateral AI governance.
- **Labor institutions**: unions, worker organizations, reskilling programs — the adjustment infrastructure.
- **Research institutions**: NBER, academic labs, AI exposure measurement projects.
- **Standards bodies**: NIST (AI standards), IEEE — technical governance.

## 16. Competing Schools and Disagreements

- **Displacement vs. augmentation**: AI as labor-replacing vs. labor-complementing — the central empirical question.
- **Exposure validity**: task-based measures predict potential, not realized effects — how reliable are they?
- **Speed of adjustment**: GPT framework predicts slow diffusion vs. AI's rapid adoption — which is right?
- **Skill premium direction**: AI could raise premium (skill complementarity) or lower it (skill substitution) — contested.
- **Inequality effects**: AI could narrow (augmenting low-skill) or widen (displacing middle-skill) inequality.
- **Productivity paradox**: will AI's productivity effects appear in statistics, or is measurement failing?
- **Robot tax**: whether taxing automation corrects a market failure or distorts efficient adoption.
- **UTOPIA vs. doomerism**: AI as broadly beneficial vs. existential risk — the extreme ends of the debate.

## 17. Limitations, Criticisms, Open Problems

- **Exposure ≠ realization**: task-based measures are predictions; adoption, complements, and institutions mediate.
- **Aggregation problems**: occupation-level measures obscure within-occupation task reallocation.
- **Dynamic effects**: short-run displacement may be offset by long-run task creation — timing matters.
- **Measurement gaps**: AI's contribution to GDP, intangibles, and distributional effects are poorly measured.
- **GPT uncertainty**: whether AI is truly general-purpose or narrow — affects diffusion predictions.
- **Institutional variation**: effects depend on labor-market institutions, education systems, and social safety nets.
- **Open problems**: AI's aggregate productivity contribution; distributional effects within occupations; the speed of task reallocation; AI's effect on market structure and competition.

## 18. Interdisciplinary Connections

- **Labor economics**: task framework, skill premium, displacement.
- **Growth theory**: GPT diffusion, endogenous growth, productivity.
- **Industrial organization**: AI market structure, compute markets, concentration.
- **Macroeconomics**: capex cycles, potential growth, distribution.
- **Computer science**: AI capabilities, exposure measurement.
- **Sociology**: work organization, inequality, technological change.
- **Political science**: AI regulation, industrial policy, labor politics.
- **Ethics**: automation's distributional justice, AI safety.

## 19. Future Research

- **AI productivity measurement**: separating AI's contribution from other factors in GDP and firm productivity.
- **Distributional effects**: within-occupation task reallocation, wage effects at different skill levels.
- **Task creation**: which new tasks AI creates and whether they absorb displaced labor.
- **AI market structure**: foundation-model competition, compute markets, open-source effects.
- **Adjustment dynamics**: speed of labor-market adjustment, reskilling effectiveness.
- **International effects**: AI's impact on developing-country labor, offshoring, reshoring.
- **Long-run growth**: whether AI raises trend growth or is a one-off capital deepening.

## 20. Synthesis

AI and automation economics is the study of how intelligent machines change production, labor markets, and growth. Its central framework — the task-based model — predicts that automation's labor-market effects depend on the balance between displacement (tasks taken by machines) and reinstatement (new tasks created). The empirical record shows routine-task polarization (1980–2010), robot-driven local employment losses, and early AI productivity gains for adopters — consistent with augmentation in the short run but with displacement risk concentrated in professional occupations.

The field's central uncertainties concern speed and scale: whether AI's diffusion follows the slow GPT pattern or its rapid adoption curve; whether exposure measures translate to realized displacement; whether the skill premium rises or falls; and whether AI capex translates to measured productivity. The early evidence — ChatGPT improving writing productivity ~40%, customer-support AI raising productivity ~14% — suggests augmentation for adopters, but aggregate effects remain uncertain. As AI capabilities advance and adoption spreads, AI economics will remain central to understanding the future of work, inequality, and growth — the defining economic question of the coming decade.
