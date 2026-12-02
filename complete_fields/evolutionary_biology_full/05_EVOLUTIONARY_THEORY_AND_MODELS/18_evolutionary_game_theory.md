---
domain_id: EV-IV-018
title: "Evolutionary Game Theory: Strategies, Payoffs, and Social Evolution"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-theoryb
keywords: [game theory, ESS, Nash equilibrium, hawk-dove, prisoner's dilemma, tit-for-tat, signaling, sex ratio, public goods]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/05_EVOLUTIONARY_THEORY_AND_MODELS/18_evolutionary_game_theory.md
document_type: document
last_reviewed: 2026-11-25
---

# Evolutionary Game Theory: Strategies, Payoffs, and Social Evolution

## Abstract

Evolutionary game theory extends classical game theory to populations in which strategies are heritable phenotypes whose success is determined by payoffs to fitness rather than utility. The central formal concept is the evolutionarily stable strategy (ESS), introduced by Maynard Smith and Price (1973), which generalizes the Nash equilibrium by requiring that an equilibrium strategy also resist invasion by rare mutants even when rare. Classic worked systems include the hawk–dove game, which yields a mixed ESS reflecting conditional aggression, and the prisoner's dilemma and its iterated form, which explains the stability of conditional cooperation and makes Axelrod and Hamilton's (1981) tit-for-tat paradigm famous. Applications now span sex-ratio theory (Fisher 1930), signaling games and the handicap principle (Zahavi 1975; Grafen 1990), public goods games and free-riding, microbial competitions including siderophore production and quorum-sensing games, kin-structured and spatially structured populations, and human cooperation. The chapter reviews foundations, derivations, and contemporary extensions, and flags contested points where empirical support or modeling assumptions remain debated.

## Keywords

evolutionarily stable strategy; payoff matrix; hawk–dove; prisoner's dilemma; tit-for-tat; signaling game; Fisher's sex ratio; public goods game; microbial games; spatial evolution

## 1. Introduction: Why Game Theory Enters Biology

### 1.1 From Behavior to Fitness Payoffs

Classical game theory models interacting agents maximizing expected utility or payoff, taken to reflect subjective preferences. In evolutionary biology, the "players" are strategies — heritable phenotypes, behavior patterns, or alleles — competing within populations over evolutionary time. A player's "payoff" is the contribution of the interaction to the number of offspring produced; frequency-dependent fitness is therefore the natural currency. The decisive difference from economics is that selection does not require strategic reasoning: a genotype that encodes hawkish aggression is not calculating; it simply produces more offspring when hawks are rare and fewer when hawks are common. Game theory becomes a calculus of frequency-dependent selection, not of cognition (Maynard Smith 1982).

### 1.2 The Population-as-Player Reframe

A subtle but essential move is to treat a strategy not as an individual but as a subpopulation of identical strategists. An individual adopts a pure strategy — it is a hawk or a dove — but the population is described by the frequency *p* of hawks. When a hawk meets a hawk, both may pay costs; when a hawk meets a dove, the hawk wins the contested resource; doves meeting doves share it. Payoffs therefore depend on the frequencies of strategies in the population, which are themselves changed by the payoffs: selection closes the loop. This reframe, developed by Lewontin (1961) and Price (1970, 1972), underlies all of evolutionary game theory.

### 1.3 Historical Origins

Maynard Smith and Price (1973) coined "evolutionarily stable strategy" and used the hawk–dove example to show that mixed strategies — randomizing over behaviors — can be evolutionarily stable even though no individual prefers randomness per se. The formulation was soon applied to sex ratios (Fisher 1930 had anticipated much of the mathematics), parental investment (Trivers 1972, 1974), animal contests (Maynard Smith & Parker 1976), and cooperation (Axelrod & Hamilton 1981). Reviews by Hofbauer and Sigmund (1998), Nowak (2006a), and Broom and Rychtár (2013) established the modern mathematical apparatus.

## 2. Foundations of Evolutionary Game Theory

### 2.1 Games, Strategies, and Payoffs

A game in the evolutionary sense consists of a set of players, a set of pure strategies, and a payoff function giving the fitness consequences of each strategy pair. For a symmetric two-player, two-strategy game, payoffs are summarized by a 2×2 matrix:

|               | Hawk      | Dove   |
|---------------|-----------|--------|
| **Hawk**      | (V−C)/2   | V      |
| **Dove**      | 0         | V/2    |

Here V is the value of the contested resource and C the cost of losing a fight, V > 0 and C > 0. Payoffs can be construed either as absolute fitness contributions or as relative payoffs; the ESS analysis is unaffected under broad conditions. Strategies may be pure (deterministic) or mixed (a probability distribution over pure strategies); in behavioral terms a mixed strategy corresponds to a probability of behaving as each pure type, which may arise from conditional rules such as "play hawk with probability p when resource value exceeds threshold."

### 2.2 Fitness as a Frequency-Dependent Quantity

If p is the frequency of hawks, the expected fitness of a hawk in a large, well-mixed population is

W_H(p) = p·(V−C)/2 + (1 − p)·V = V − p(V+C)/2

and that of a dove is

W_D(p) = p·0 + (1 − p)·(V/2) = V/2 − pV/2.

These are the standard assumptions of the symmetric two-player game: random pairing, no spatial or kin structure, infinite population size, and payoffs that are linear in the strategy frequencies (or equivalently, that interactions occur pairwise). W_H(p) is a decreasing linear function of p, crossing W_D at the equilibrium p*. The crossing point is where the two strategies have equal fitness; its stability determines whether it is a candidate ESS.

### 2.3 The Replicator Equation and Dynamics

Payoffs translate into dynamics through the replicator equation (Taylor & Jonker 1978), which assumes fitness-proportional growth of strategy frequencies:

ẋ_i = x_i · (W_i − W̄),

where x_i is the frequency of strategy i and W̄ = Σ_j x_j W_j is mean fitness. For the hawk–dove system the dynamics push the population toward p* from both sides (Section 3), so the equilibrium is attracting. The replicator equation is one possible dynamic; alternatives include pairwise comparison processes, imitation dynamics, and Moran or Wright–Fisher models with explicit population size and stochasticity (Hofbauer & Sigmund 1998). For ESS classification, most results are robust across reasonable dynamics, but stochastic finite populations can destabilize equilibria that are stable deterministically [EMERGING].

## 3. Evolutionarily Stable Strategies

### 3.1 Definition and Conditions

A strategy x* is an ESS if, for every alternative strategy y ≠ x*, either

(1) W(x*, x*) > W(y, x*), or
(2) W(x*, x*) = W(y, x*) and W(x*, y) > W(y, y),

where W(a, b) denotes the payoff to strategy a against strategy b. The first condition is a Nash equilibrium condition: no mutant does better against the resident strategy. The second adds the stability requirement: if the mutant ties against the resident, the resident must do better against the mutant than the mutant does against itself. Intuitively, a successful mutant cannot exploit the resident, and a neutral mutant cannot invade because it suffers in competition with its own kind.

For the symmetric 2×2 game with strategies A and B, with payoffs a = W(A,A), b = W(B,A) (mutant payoff vs resident), c = W(A,B), d = W(B,B), the conditions become: A is ESS iff a > b, or a = b and c > d. In the hawk–dove game, the mixed strategy p* = V/C of hawk plays is an ESS because it satisfies both conditions with equality in the first and strict inequality in the second (Maynard Smith & Price 1973).

### 3.2 Nash Equilibrium versus Evolutionary Stability

Every ESS is a Nash equilibrium, but the converse fails. The canonical counterexample is the hawk–dove pure-strategy equilibrium: if hawks are so common that W_H < W_D, doves invade, but if doves dominate, hawks invade — no pure equilibrium exists. In the prisoner's dilemma, mutual defection is both a Nash equilibrium and an ESS because defectors earn strictly more than cooperators in every pairing, including against each other. A Nash equilibrium that is not an ESS corresponds to a population that could be invaded by a mutant that does equally well against the resident but worse against itself — a "neutrally stable but not evolutionarily stable" state [ESTABLISHED]. The distinction matters because it encodes the requirement that the resident population's own interactions penalize the mutant.

### 3.3 Mixed ESS and Polymorphism

A mixed ESS corresponds to a stable polymorphism: the population stochastically alternates between behavioral types. In hawk–dove, the equilibrium p* = V/C (when V < C) means that each individual plays hawk with probability V/C and dove with probability 1 − V/C, or equivalently that a fraction p* of the population behaves as hawks. Both interpretations have been studied; the distinction matters for genetic implementation, since a single genotype encoding a mixed behavioral rule differs from two alleles maintained by selection [CONTESTED — the debate between "mixed strategy" as behavioral randomization versus "polymorphic population" has been central since Maynard Smith's original paper].

## 4. The Hawk–Dove Game

### 4.1 Payoff Structure and Dynamics

In the classic model, two individuals contest a resource worth V. If both are hawks, they fight; the resource is shared in expectation (V/2 each) and the fighting cost C is shared (C/2 each), giving each (V−C)/2. If a hawk meets a dove, the hawk wins the resource without cost, payoff V; the dove retreats with payoff 0. Two doves share the resource peacefully, each getting V/2. With these conventions, W_H(p) = p(V−C)/2 + (1−p)V = V − p(V+C)/2 and W_D(p) = p·0 + (1−p)V/2 = V/2 − pV/2. Setting W_H(p*) = W_D(p*) gives V/2 = p*·C/2, so the interior equilibrium is

p* = V/C, valid when V < C.

At p = 0, W_H = V > V/2 = W_D, so hawks invade doves; at p = 1, W_H = (V−C)/2 < 0 = W_D, so doves invade hawks; the dynamics converge to p*. This is the mixed ESS. If V ≥ C, the pure hawk strategy is an ESS because W_H(1) = (V−C)/2 ≥ 0 = W_D(1): doves cannot invade an all-hawk population when fighting is cheap relative to the resource.

### 4.2 Derivation of the ESS Condition

The ESS condition requires that at p*, a rare mutant strategy q (probability of hawk) cannot invade. Let A(q) and B(q) denote the payoffs to pure Hawk and pure Dove against a population playing q; any mixed mutant earns W(q, p*) = q·A(p*) + (1−q)·B(p*). At p* = V/C, A(p*) = B(p*), so every mutant ties against the resident and the Nash condition holds with equality. For the stability condition, W(p*, q) − W(q, q) = (p* − q)[A(q) − B(q)], and since A(q) − B(q) = (V − qC)/2 = C(p* − q)/2, this equals C(p* − q)²/2 > 0 for all q ≠ p*. Thus p* = V/C is an ESS precisely when V < C; the condition reduces to the requirement that fighting cost exceed resource value.

### 4.3 Biological Interpretation and Extensions

Hawk–dove formalizes conditional aggression: animals should escalate fights when the resource value is high relative to fighting cost, and display or retreat when costs dominate. Empirical support is mixed — contests often show more structure (assessment, commitment, size asymmetries) than the two-strategy model predicts [EMERGING]. Extensions include multi-strategy contests (Broom & Rychtár 2013), asymmetric games where payoffs differ by role, and sequential assessment models that explain why animals "test" opponents before committing to fights (Enquist & Leimar 1983; Reeve & Hack 1983).

## 5. Cooperation and Competition: The Prisoner's Dilemma and Iterated Games

### 5.1 The One-Shot Prisoner's Dilemma

Two players each choose Cooperate (C) or Defect (D). Payoffs are R (reward for mutual cooperation), S (sucker's payoff for cooperating against a defector), T (temptation to defect against a cooperator), and P (punishment for mutual defection), with T > R > P > S. Defection strictly dominates: D yields T against C and P against D, while C yields R against C and S against D, and T > R and P > S. Mutual defection (P, P) is the unique Nash equilibrium and an ESS — cooperation cannot evolve in one-shot interactions among unrelated individuals (Axelrod 1984; Nowak 2006a).

### 5.2 Iterated Games and the Shadow of the Future

When the game is repeated, the shadow of the future enables reciprocity: a defection can be punished later, and cooperation can be sustained if the probability of future interaction δ is sufficiently high. For the infinitely repeated prisoner's dilemma, cooperative strategies can be subgame perfect equilibria under conditions on δ and the discount rate (Fudenberg & Maskin 1986). The folk theorem implies a large set of equilibria; evolution selects among them based on invasion dynamics.

### 5.3 Tit-for-Tat and Its Successors

Axelrod and Hamilton (1981) showed, through tournaments of computer strategies, that "tit-for-tat" — cooperate on the first move, then copy the opponent's previous move — performs robustly: it is nice (never defects first), retaliatory, forgiving, and clear. Tit-for-tat wins in round-robin tournaments and resists invasion in the repeated game because it is a Nash equilibrium in the iterated context and has high average payoff against the population. However, tit-for-tat has vulnerabilities: it is exploitable by strategies that defect just before the end of a finite game, and it performs poorly in noisy environments where mistakes trigger retaliation cascades [EMERGING]. Successful variants include generous tit-for-tat (cooperate with some probability even after defection), win-stay-lose-shift (Nowak & Sigmund 1993), and Pavlov/"win-stay, lose-shift" strategies. Spatial structure and kinship can also stabilize cooperation (Section 8).

## 6. Conditional and Mixed Strategies

### 6.1 Conditional Strategies

A conditional strategy maps the state of the world — opponent's previous move, resource value, own condition, population composition — to a behavioral response. Tit-for-tat is conditional on history; hawk–dove mixed ESS can be implemented as a probabilistic rule. Conditional strategies expand the strategy space enormously and are central to signaling games, where the optimal action depends on the opponent's type, and to recognition systems ("greenbeard" genes, Dawkins 1976) where cooperation is conditioned on a heritable marker.

### 6.2 Recognition and Cue-Based Cooperation

Conditional strategies can maintain cooperation without memory of specific individuals if players can recognize cooperators. Mechanisms include kin recognition (Hamilton 1964), greenbeard effects, and image scoring (Nowak & Sigmund 1998). The challenge is that recognition cues can be faked; signaling theory (Section 7) addresses when cues are honest. Empirical examples include cooperation among cleaner fish conditioned on client identity and punishment of defectors in humans (Fehr & Gätcher 2002; Boyd & Richerson 2009) [ESTABLISHED for humans; EMERGING for non-human animals].

## 7. Signaling Games

### 7.1 Cheap Talk versus Costly Signals

A signaling game involves a sender with private information (type) and a receiver who must decide how to respond. If signals are costless, "cheap talk," they may convey information only under restrictive conditions (Crawford & Sobel 1982); if signals are costly, the handicap principle (Zahavi 1975) predicts honesty: only high-quality individuals can afford to send the signal. Grafen (1990) formalized this as an evolutionarily stable signaling equilibrium where signal cost is borne disproportionately by low-quality individuals.

### 7.2 Separating and Pooling Equilibria

In a separating equilibrium, different types send different signals, and the receiver's response reveals the type. In a pooling equilibrium, all types send the same signal, and the receiver responds to the average. The classic example is mate choice: a male bird's elaborate tail may honestly signal genetic quality if only high-quality males can bear the cost of growing and maintaining it. Separating equilibria require that the cost difference between types exceeds the benefit of deception; pooling equilibria can be stable when costs are too high or benefits too low. The boundary conditions are an active area of research [CONTESTED — the relative importance of honest signaling versus sensory/cognitive constraints in sexual selection remains debated; see Kirkpatrick & Ryan 1991].

### 7.3 Applications

Signaling games apply to alarm calls, warning coloration (aposematism), status badges, and human language. In humans, costly signaling theory explains displays of wealth, education, and religious commitment (Sosis 2003); cheap talk models explain political rhetoric and negotiation. The boundary between honest and deceptive signaling is fluid and context-dependent.

## 8. Sex-Ratio Games

### 8.1 Fisher's Argument

Fisher (1930) argued that natural selection should produce a 1:1 sex ratio because the rare sex has higher reproductive value. If males are rare, each male mates with more females on average, so a parent investing in sons gains more grandchildren; selection therefore favors whichever sex is rarer until the ratio equalizes. Formalized as a game, the "strategy" is the probability of producing a son, and the equilibrium is p = 1/2. This is one of the earliest and most successful applications of game-theoretic reasoning to evolution.

### 8.2 Extensions and Departures

Departures from 1:1 ratios occur under local mate competition, resource limitation, and sex-specific mortality. Hamilton (1967) showed that when siblings compete for mates locally, the sex ratio should shift toward the sex that disperses more — explaining female-biased ratios in some parasitoid wasps. Sex-ratio theory remains a paradigmatic case of frequency-dependent selection and a testbed for game-theoretic methods.

## 9. Public Goods Games and Free-Riding

### 9.1 The Public Goods Game

In a public goods game, each player contributes to a common pool that is multiplied and shared among all players regardless of individual contribution. The Nash equilibrium is zero contribution: each player prefers to free-ride. The prisoner's dilemma generalizes to n players, and cooperation is harder to sustain as group size grows and anonymity increases [ESTABLISHED].

### 9.2 Punishment and Reward

Fehr and Gächter (2002) showed that humans will pay to punish free-riders, sustaining cooperation even in one-shot interactions among strangers. In evolutionary terms, "altruistic punishment" can be stable if punishers gain reputational or group-level benefits, but punishment itself is costly and can be exploited by "second-order free-riders" who avoid punishing [CONTESTED — the evolutionary stability of punishment is debated; see Hauert et al. 2007; Boyd et al. 2003].

### 9.3 Biological Public Goods

Public goods games model siderophore production in bacteria (West & Buckling 2003), quorum-sensing molecules, and collective hunting or defense in animals. In microbes, cheating is rampant because relatedness is low; spatial structure and kin selection can stabilize cooperation.

## 10. Microbial Games

### 10.1 Siderophore Production as a Public Goods Game

Bacteria secrete siderophores — iron-chelating molecules — that benefit all cells in the vicinity. Producers pay a metabolic cost; non-producers (cheats) benefit without cost. In well-mixed cultures, cheats outcompete producers; in spatially structured environments or under relatedness, producers persist (Griffin, West & Buckling 2004). This is a clean experimental system for testing public goods theory.

### 10.2 Quorum Sensing and Social Cheating

Quorum-sensing bacteria coordinate gene expression via diffusible signals. Cheats that do not produce signals but respond to them can invade; the stability of cooperation depends on relatedness, spatial structure, and the cost of signal production [EMERGING]. Microbial games also include bacteriocin production, antibiotic degradation, and cross-feeding in metabolic networks.

### 10.3 Rock–Paper–Scissors Dynamics

Many microbial communities exhibit non-transitive competitive interactions — strain A outcompetes B, B outcompetes C, C outcompetes A — generating rock–paper–scissors dynamics that maintain diversity (Kerr et al. 2002). Spatial structure is essential for coexistence; in well-mixed systems, the superior competitor wins.

## 11. Games, Social Evolution, and Inclusive Fitness

### 11.1 Kin Selection and Game Theory

Hamilton's rule (rb > c) can be derived from game-theoretic reasoning: altruism is stable when the recipient's relatedness-weighted benefit exceeds the cost. Game theory provides a richer framework for social evolution by incorporating frequency dependence, conditional strategies, and multi-player interactions. Queller (1985, 1992) and Taylor & Frank (1996) extended Hamilton's rule to games with multiple strategies and classes of interaction.

### 11.2 Reciprocity and Reputation

Indirect reciprocity — cooperation based on reputation — can evolve in populations where individuals observe and remember others' behavior (Nowak & Sigmund 1998). Image scoring, standing, and costly punishment can stabilize cooperation among non-kin. The conditions are demanding: reputation must be accurate, memory sufficiently long, and the population sufficiently connected. Empirical tests in humans, cleaner fish, and primates support reputation-based cooperation in some contexts [EMERGING].

### 11.3 Multi-Level Selection and Group Games

Group-level selection can favor cooperation when groups with more cooperators outcompete groups with more defectors. Game theory has been extended to multi-level models where selection operates on both individuals and groups (Sober & Wilson 1998; Nowak et al. 2010). The relative importance of kin selection versus group selection remains debated [CONTESTED — the "levels of selection" debate is long-standing; see Kerr & Godfrey-Smith 2002].

## 12. Spatial Evolutionary Games

### 12.1 Structure as a Stabilizer

Spatial structure — individuals interacting primarily with neighbors — changes the dynamics fundamentally. In a lattice or network, cooperators can cluster, reducing exploitation by defectors and allowing cooperation to persist even in prisoner's dilemma-like games (Nowak & May 1992). Spatial patterns of cooperation and defection emerge spontaneously, including spirals and chaotic dynamics.

### 12.2 Network Structure and Degree Effects

The topology of the interaction network matters: regular lattices, small-world networks, and scale-free networks produce different outcomes. High-degree individuals (hubs) can disproportionately influence dynamics; in some models, cooperation is favored when clustered among high-degree nodes (Ohtsuki et al. 2006). The rule "bd > c" for cooperation on graphs depends on the network's structure, generalizing Hamilton's rule (Ohtsuki & Nowak 2006).

### 12.3 Empirical and Experimental Support

Spatial games have been tested experimentally in microbes (Kerr et al. 2002; Griffin et al. 2004), protists, and social insects. Human experiments with networked public goods games confirm that clustering and local interaction sustain cooperation (Grujić et al. 2010). The generality of spatial stabilization across taxa is an active research area [EMERGING].

## 13. Contemporary Frontiers and Open Problems

### 13.1 Dynamic and Stochastic Extensions

Most classic models assume deterministic, infinite populations. Stochastic finite-population models, time-varying environments, and coevolutionary feedbacks (where strategies alter the environment that selects them) are active frontiers. The interplay between evolutionary game theory and niche construction is particularly promising (Kylafis & Loreau 2013).

### 13.2 Empirical Calibration

A persistent challenge is mapping theoretical strategies to measurable phenotypes. How does a "mixed ESS" manifest genetically? Can we measure payoffs in wild populations? Recent work integrates genomic data, field experiments, and theoretical models to close this gap [EMERGING].

### 13.3 Human Cooperation at Scale

Evolutionary game theory provides the framework for understanding human cooperation in large-scale societies where kinship and repeated interaction are weak. Institutions, punishment, and norms can be modeled as strategies in a meta-game; the evolution of fairness norms, third-party punishment, and cooperation in anonymous markets are active areas (Fehr & Fischbacher 2003; Henrich et al. 2005).

### 13.4 Philosophical and Conceptual Issues

Game theory assumes that fitness payoffs are well-defined and that strategies are heritable. Relaxing these assumptions — for example, when payoffs are frequency-dependent in complex ways or when strategies are cultural rather than genetic — opens conceptual questions about the scope of the framework. The relationship between evolutionary game theory and optimality models is also nuanced: ESS is a stability concept, not an optimality criterion, and "optimal" strategies need not be evolutionarily stable.

## 14. Summary

Evolutionary game theory provides the mathematical language for frequency-dependent selection and social evolution. The ESS concept generalizes Nash equilibrium by adding a stability requirement; hawk–dove yields mixed ESS; prisoner's dilemma and its iterated form explain cooperation and defection; signaling games formalize honest and deceptive communication; Fisher's sex ratio remains paradigmatic; public goods games model free-riding; microbes offer clean experimental systems; spatial structure stabilizes cooperation; and kin selection, reciprocity, and reputation extend the framework to complex sociality. The field remains active, with ongoing work on stochasticity, empirics, and the conceptual foundations of fitness as a game-theoretic payoff.

## References

Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
Axelrod, R., & Hamilton, W. D. (1981). The evolution of cooperation. *Science*, 211, 1390–1396.
Boyd, R., Gintis, H., & Bowles, S. (2003). Punishing altruists. *PNAS*, 100, 3531–3535.
Boyd, R., & Richerson, P. J. (2009). *Culture and the Evolutionary Process*. University of Chicago Press.
Broom, M., & Rychtár, J. (2013). *Game-Theoretical Models in Biology*. CRC Press.
Crawford, V. P., & Sobel, J. (1982). Strategic information transmission. *Econometrica*, 50, 1431–1451.
Dawkins, R. (1976). The Selfish Gene. Oxford University Press.
Enquist, M., & Leimar, O. (1983). Evolution of fighting behaviour: decision rules and assessment. *J. Theor. Biol.*, 102, 387–401.
Fehr, E., & Gächter, S. (2002). Altruistic punishment in humans. *Nature*, 415, 137–140.
Fehr, E., & Fischbacher, U. (2003). The nature of human altruism. *Nature*, 425, 785–791.
Fisher, R. A. (1930). *The Genetical Theory of Natural Selection*. Clarendon Press.
Fudenberg, D., & Maskin, E. (1986). The folk theorem in repeated games with discounting or with incomplete information. *Econometrica*, 54, 533–554.
Grafen, A. (1990). Biological signals as handicaps. *J. Theor. Biol.*, 144, 517–546.
Griffin, A. S., West, S. A., & Buckling, A. (2004). Cooperation and competition in pathogenic bacteria. *Nature*, 430, 1024–1027.
Grujić, J., et al. (2010). A comparative analysis of spatial prisoner's dilemma experiments: conditional cooperation and payoff irrelevance. *Proc. R. Soc. B*, 277, 2367–2375.
Hamilton, W. D. (1964). The genetical evolution of social behaviour I. *J. Theor. Biol.*, 7, 1–16.
Hamilton, W. D. (1967). Extraordinary sex ratios. *Science*, 156, 477–488.
Hauert, C., et al. (2007). Via freedom to coercion: the emergence of costly punishment. *Science*, 316, 1905–1907.
Henrich, J., et al. (2005). "Economic man" in cross-cultural perspective. *BBS*, 28, 795–815.
Hofbauer, J., & Sigmund, K. (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.
Kerr, B., et al. (2002). Local dispersal promotes biodiversity in a real-life game of rock–paper–scissors. *Nature*, 418, 171–174.
Kerr, B., & Godfrey-Smith, P. (2002). Individualist and multilevel selection in microbial communities. *Trends Ecol. Evol.*, 17, 686–691.
Kirkpatrick, M., & Ryan, M. J. (1991). The evolution of mating preferences and the paradox of the lek. *Nature*, 350, 33–38.
Kylafis, G., & Loreau, M. (2013). Evolutionary ecology of biological markets. *Ecol. Lett.*, 16, 1243–1255.
Lewontin, R. C. (1961). Evolution and the theory of games. *J. Theor. Biol.*, 1, 382–403.
Maynard Smith, J. (1982). *Evolution and the Theory of Games*. Cambridge University Press.
Maynard Smith, J., & Parker, G. A. (1976). The logic of asymmetric contests. *Animal Behaviour*, 24, 159–175.
Maynard Smith, J., & Price, G. R. (1973). The logic of animal conflict. *Nature*, 246, 15–18.
Nowak, M. A. (2006a). *Evolutionary Dynamics*. Harvard University Press.
Nowak, M. A., et al. (2010). The arithmetic of group selection. *J. Theor. Biol.*, 265, 28–38.
Nowak, M. A., & May, R. M. (1992). Evolutionary games and spatial chaos. *Nature*, 359, 826–829.
Nowak, M. A., & Sigmund, K. (1993). A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game. *Nature*, 364, 56–58.
Nowak, M. A., & Sigmund, K. (1998). Evolution of indirect reciprocity by image scoring. *Nature*, 393, 573–577.
Ohtsuki, H., & Nowak, M. A. (2006). The replicator equation on graphs. *J. Theor. Biol.*, 243, 86–97.
Ohtsuki, H., et al. (2006). A simple rule for the evolution of cooperation on graphs. *Nature*, 441, 502–505.
Price, G. R. (1970). Selection and covariance. *Nature*, 227, 520–521.
Price, G. R. (1972). Extension of covariance selection mathematics. *Ann. Hum. Genet.*, 35, 485–490.
Queller, D. C. (1985). Kinship, reciprocity and synergism in the evolution of social behavior. *Nature*, 318, 366–367.
Queller, D. C. (1992). A general model for kin selection. *Evolution*, 46, 376–380.
Reeve, H. K., & Hack, M. A. (1983). Game theory and testing for adaptive advantages in animal aggression. *J. Anim. Ecol.*, 52, 132–134.
Sober, E., & Wilson, D. S. (1998). *Unto Others*. Harvard University Press.
Sosis, R. (2003). Why aren't we all hackers? *Hum. Nat.*, 14, 91–117.
Taylor, P. D., & Frank, S. A. (1996). How to make a kin selection model. *J. Theor. Biol.*, 180, 27–37.
Taylor, P. D., & Jonker, L. B. (1978). Evolutionary stable strategies and game dynamics. *Math. Biosci.*, 40, 145–156.
Trivers, R. L. (1971). The evolution of reciprocal altruism. *Q. Rev. Biol.*, 46, 35–57.
Trivers, R. L. (1972). Parental investment and sexual selection. In Campbell, B. (ed.), *Sexual Selection and the Descent of Man*. Aldine.
Trivers, R. L. (1974). Parent-offspring conflict. *Am. Zookoom.*, 14, 249–264.
West, S. A., & Buckling, A. (2003). Cooperation, virulence and siderophore production in bacterial parasites. *Proc. R. Soc. B*, 270, 37–44.
Zahavi, A. (1975). Mate selection — a selection for a handicap. *J. Theor. Biol.*, 53, 205–214.
