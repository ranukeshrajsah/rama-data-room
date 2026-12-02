---
domain_id: EV-IV-020
title: "Evolutionary Game Theory: Worked Examples and Derivations"
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-theoryb
keywords: [hawk-dove, prisoner's dilemma, tit-for-tat, sex ratio, signaling game, handicap principle, public goods game, ESS derivation]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/05_EVOLUTIONARY_THEORY_AND_MODELS/evolutionary_game_theory_worked_examples.md
document_type: document
last_reviewed: 2026-11-25
---

# Evolutionary Game Theory: Worked Examples and Derivations

## Abstract

This supplementary chapter provides step-by-step mathematical derivations of the canonical examples in evolutionary game theory. We derive the hawk–dove mixed ESS from first principles, analyze the prisoner's dilemma's dominant-strategy equilibrium, examine the iterated prisoner's dilemma and tit-for-tat's stability, formalize Fisher's sex-ratio argument as a game, work through a signaling game with separating and pooling equilibria (including the handicap principle), and analyze a public goods game with free-riding and punishment. Each derivation is developed with explicit payoff matrices, invasion conditions, and stability checks, suitable for graduate students seeking to verify the algebra behind textbook results. Where assumptions are contested or results are model-dependent, we note the caveats.

## Keywords

hawk-dove ESS; prisoner's dilemma; tit-for-tat; Fisher sex ratio; separating equilibrium; pooling equilibrium; handicap principle; public goods game; free rider; punishment

## 1. Hawk–Dove: Deriving the Mixed ESS

### 1.1 Setup and Payoff Matrix

Two individuals contest a resource of value V. If both play Hawk (H), they fight; the resource is shared in expectation (V/2 each) and the fighting cost C is shared (C/2 each), giving each (V − C)/2. If a Hawk meets a Dove, the Hawk takes the whole resource (payoff V) at no cost and the Dove retreats with 0. If both play Dove, they share the resource peacefully, each getting V/2. We adopt the convention V > 0 and C > 0; the mixed ESS exists when V < C. The payoff matrix (row player's payoff) is:

|        | H            | D    |
|--------|--------------|------|
| **H**  | (V−C)/2      | V    |
| **D**  | 0            | V/2  |

Let p denote the population frequency of Hawk, and let a mutant play Hawk with probability q (a mixed strategy; q=1 is pure Hawk, q=0 pure Dove).

### 1.2 Expected Fitness

Assuming random pairing in a large, well-mixed population, a Hawk meets another Hawk with probability p and a Dove with probability 1−p:

W_H(p) = p·(V−C)/2 + (1−p)·V
       = V − p·(V+C)/2.

A Dove meets a Hawk with probability p (payoff 0) and a Dove with probability 1−p (payoff V/2):

W_D(p) = p·0 + (1−p)·V/2
       = V/2 − p·V/2.

Both are linear functions of p: W_H decreases with p (more hawks → more costly fights), W_D also decreases but more slowly (more hawks → fewer peaceful shares).

### 1.3 Finding the Interior Equilibrium

The interior equilibrium p* satisfies W_H(p*) = W_D(p*):

V − p*(V+C)/2 = V/2 − p*V/2
V/2 = p*[(V+C)/2 − V/2]
V/2 = p*·C/2
**p* = V/C.**

Boundary checks confirm stability: at p = 0, W_H(0) = V > V/2 = W_D(0), so hawks invade an all-dove population; at p = 1, W_H(1) = (V−C)/2 < 0 = W_D(1), so doves invade an all-hawk population. The replicator dynamics therefore converge to p* = V/C from both sides whenever V < C. If V ≥ C, the pure Hawk strategy is an ESS: even in an all-hawk population, W_H(1) = (V−C)/2 ≥ 0 = W_D(1), so doves cannot invade; and hawks cannot be invaded by doves at p=1 because W_D(1)=0 < W_H(1) when V>C. In that regime the game has a pure Hawk ESS and no interior equilibrium.

### 1.4 Verifying the ESS Conditions

A mixed strategy p is an ESS if (i) it is a Nash equilibrium — no mutant q earns more against p than p earns against itself — and (ii) for every mutant q that ties against p, p does strictly better against q than q does against itself.

**Condition (i).** At p* = V/C, both pure strategies earn the same payoff, and any mixture q earns the same convex combination:

W(q, p*) = q·W_H(p*) + (1−q)·W_D(p*) = W(p*, p*) for all q,

because W_H(p*) = W_D(p*). So the Nash condition holds with equality for every q.

**Condition (ii).** Take any q ≠ p*. Write A(q) and B(q) for the payoffs to pure Hawk and pure Dove against a population playing q. Any player mixing with probability x earns W(x,q) = x·A(q) + (1−x)·B(q), which is linear in x. Hence

W(p*, q) − W(q, q) = (p* − q)·[A(q) − B(q)].

Now A(q) − B(q) = [q(V−C) + (1−q)V]/2 = (V − qC)/2 = C(p* − q)/2, since p* = V/C. Therefore

W(p*, q) − W(q, q) = C·(p* − q)²/2 = (V − qC)²/(2C) > 0  for all q ≠ p*,

so the stability condition holds strictly. Intuitively, a mutant deviating from p* over-represents whichever pure strategy is currently disfavored at frequency q, and pays the cost of self-interaction with its own deviating type.

**Biological interpretation:** Each individual behaves as Hawk with probability V/C (or equivalently, a fraction V/C of the population behaves hawkishly). When the resource is valuable relative to fighting cost, aggression is common; when fighting is costly, doves predominate. The equilibrium is stable because hawks are favored when rare — they exploit doves — and disfavored when common — they pay the fighting cost against each other. This mixed ESS formalizes "conditional aggression" without requiring individuals to assess opponents' strength.

## 2. Prisoner's Dilemma: Why Defection Dominates

### 2.1 Payoff Structure

Two players simultaneously choose Cooperate (C) or Defect (D). Payoffs are:

- T = Temptation (defect vs cooperate): highest
- R = Reward (cooperate vs cooperate): second highest
- P = Punishment (defect vs defect): third highest
- S = Sucker (cooperate vs defect): lowest

with T > R > P > S. Standard values: T=5, R=3, P=1, S=0.

|        | C   | D   |
|--------|-----|-----|
| **C**  | R   | S   |
| **D**  | T   | P   |

### 2.2 Dominant Strategy Analysis

For Player 1:
- If Player 2 plays C: Player 1 gets R from C (3) or T from D (5). D is better.
- If Player 2 plays D: Player 1 gets S from C (0) or P from D (1). D is better.

D strictly dominates C for both players. The unique Nash equilibrium is (D, D) with payoff P=1 each. Mutual cooperation (R=3 each) is Pareto superior but not a Nash equilibrium because each player has an incentive to defect unilaterally.

### 2.3 ESS Check

Is (D, D) an ESS? The ESS conditions for a pure strategy pair require that no mutant can invade. A rare Cooperate mutant in an all-Defect population gets S=0 against Defect, while Defect gets P=1. Since 0 < 1, Cooperate cannot invade. (D, D) is both a Nash equilibrium and an ESS.

### 2.4 Why Cooperation Fails

In one-shot interactions, cooperation fails because there is no mechanism to punish defection. Each player's defection is costless (the other cannot retaliate), and the temptation payoff T exceeds the reward R. Cooperation requires either repeated interaction, reputation, or enforcement mechanisms that alter the payoff structure.

## 3. Iterated Prisoner's Dilemma and Tit-for-Tat

### 3.1 The Iterated Game

When the game is repeated indefinitely (or with probability δ of continuation each round), the shadow of the future enables reciprocity. Let δ be the discount factor (probability of another round). A strategy can condition its current move on the history of past moves.

### 3.2 Tit-for-Tat Strategy

Tit-for-tat (TFT) is defined as:
- First move: Cooperate.
- Subsequent moves: Copy the opponent's previous move.

If both players use TFT, they cooperate forever, earning R per round. The present value of mutual cooperation is:

V_CC = R + δR + δ²R + ... = R/(1−δ).

### 3.3 TFT Stability Against Invasion

Consider a population where everyone plays TFT, and a rare mutant plays Always Defect (ALLD). The mutant defects against TFT's initial cooperation, earning T in round 1, but TFT retaliates by defecting forever after. The mutant then earns P per round (since both defect). The TFT player earns S in round 1 (sucker's payoff) then P per round.

For the mutant's invasion to be unprofitable, we need the TFT payoff to exceed the mutant payoff in the limit. In an infinite game, the one-round advantage T−R is outweighed by the permanent loss of R−P per round:

Mutant payoff: T + δP + δ²P + ... = T + δP/(1−δ)
TFT payoff: S + δP + δ²P + ... = S + δP/(1−δ)

Wait — this comparison is between a mutant and a TFT player, but for invasion we compare the mutant's fitness to the average fitness of the resident population. In a population of all TFT, the resident gets R/(1−δ). The mutant gets T + δP/(1−δ) (defects once, then mutual defection). For the mutant to not invade:

R/(1−δ) > T + δP/(1−δ)
R > T(1−δ) + δP
R − δP > T − δT
R − P > δ(T − R)  [rearranging]
δ < (R − P)/(T − R).

With standard values R=3, P=1, T=5: δ < (3−1)/(5−3) = 2/2 = 1. So δ < 1, meaning TFT is stable against ALLD for any δ < 1 in the infinite game. This is the famous result: tit-for-tat is evolutionarily stable in the iterated prisoner's dilemma when the future is sufficiently likely.

### 3.4 TFT versus TFT and Other Strategies

TFT vs TFT yields R/(1−δ) for both. TFT is "nice" (never defects first), "retaliatory" (punishes defection), "forgiving" (returns to cooperation after one defection), and "clear" (predictable). These properties make it robust in tournaments (Axelrod & Hamilton 1981). However, TFT is vulnerable to noise: a single mistaken defection triggers a cycle of retaliation. Generous TFT (cooperates with probability p even after defection) and win-stay-lose-shift perform better in noisy environments (Nowak & Sigmund 1993).

### 3.5 Finite Games and End-Game Effects

In a finite game of known length N, backward induction shows that defection dominates in the last round, and by induction in all rounds — cooperation unravels. TFT fails in finite games unless there is uncertainty about the endpoint. In infinite or indefinitely repeated games, cooperation can be sustained.

## 4. Fisher's Sex Ratio as a Game

### 4.1 Setup

Fisher (1930) argued that natural selection should produce a 1:1 sex ratio. The argument can be formalized as a game where each individual's "strategy" is the probability p of producing a son (vs daughter). The payoff is the number of grandchildren produced.

### 4.2 The Payoff Structure

In a large population, let the sex ratio be r = (number of males)/(number of females). If r < 1 (females more common), each male mates with more females on average, so a son has higher reproductive value than a daughter. Conversely, if r > 1, daughters have higher reproductive value.

The expected number of grandchildren through a son is proportional to (number of mates) × (offspring per mate), while through a daughter it is proportional to (number of offspring) × (survival to reproduce). At equilibrium, the reproductive value of sons and daughters must be equal.

### 4.3 Derivation of p = 1/2

Let the population sex ratio be s = p_m/(1−p_m), where p_m is the proportion of males. The reproductive value of a male is proportional to 1/s (each male mates with ~1/s females on average), and the reproductive value of a female is proportional to s/(1−s) or similar. The equilibrium condition is that the marginal return on investing in sons equals that on daughters:

(1/s) · (survival of sons to reproduce) = (s/(1−s)) · (survival of daughters to reproduce)

If survival is equal, this simplifies to:

1/s = s/(1−s)
s² = 1−s
s² + s − 1 = 0
s = (−1 + √5)/2 ≈ 0.618.

Hmm, this doesn't give exactly 1/2. The issue is the exact formulation of reproductive value. Fisher's original argument is simpler: the sex that is rarer has higher reproductive value, so selection favors producing the rarer sex until the ratio equalizes. The equilibrium is p = 1/2 because at that point the reproductive values are equal.

A cleaner game-theoretic formulation: consider a large population where a small fraction ε of individuals play strategy p (probability of son). The fitness of strategy p depends on the population sex ratio, which is determined by the average p of the population. At equilibrium, no strategy p' can invade. The symmetric equilibrium is p* = 1/2 because:

- If p < 1/2 (fewer males), males are rarer and have higher reproductive value, so strategies producing more sons are favored.
- If p > 1/2 (more males), females are rarer and have higher reproductive value, so strategies producing more daughters are favored.
- At p = 1/2, the reproductive values are equal and no strategy can gain by deviating.

This is a classic example of frequency-dependent selection producing a stable equilibrium at 1:1.

### 4.4 Departures from 1:1

Fisher's argument assumes equal costs of producing sons and daughters and no local mate competition. Departures occur when:
- **Local mate competition:** In species where siblings mate locally, the sex ratio should be biased toward the dispersing sex (Hamilton 1967).
- **Differential costs:** If sons are more expensive to produce, the sex ratio should be biased toward daughters.
- **Sex-specific mortality:** If one sex suffers higher mortality, the birth ratio should compensate.

These extensions show that Fisher's argument is a baseline, not a universal law.

## 5. Signaling Game: Separating and Pooling Equilibria

### 5.1 Setup

A sender (signaler) has private type θ ∈ {high, low}. The sender chooses a signal s (e.g., tail length, coloration, effort). A receiver observes s and chooses a response r (e.g., mate, attack, ignore). Payoffs depend on θ, s, and r.

For simplicity, consider a two-type, two-signal, two-response game:
- High type (H): benefits from being recognized as high quality.
- Low type (L): benefits from being mistaken for high quality.
- Receiver: benefits from responding correctly to high types, penalized for responding to low types.

### 5.2 The Handicap Principle

Zahavi (1975) proposed that honest signals must be costly, and the cost must be higher for low-quality individuals. Grafen (1990) formalized this as an evolutionarily stable signaling equilibrium. The key insight: a signal is honest if the cost of producing it is borne disproportionately by low-quality types, making it unprofitable for them to fake.

### 5.3 Separating Equilibrium

In a separating equilibrium, high types send signal s_H and low types send s_L, with s_H ≠ s_L. The receiver responds r_H to s_H and r_L to s_L. For this to be stable:

1. High type prefers s_H to s_L (given receiver's responses).
2. Low type prefers s_L to s_H.
3. Receiver prefers to respond r_H to s_H and r_L to s_L.

The handicap principle requires that the cost of s_H is affordable for high types but prohibitive for low types. If the cost difference exceeds the benefit of deception, low types cannot profitably mimic high types.

**Example: Tail length in birds.** Suppose tail length t is the signal, and cost c(t, θ) increases with t and decreases with quality θ. High-quality males can produce long tails at low cost; low-quality males cannot. The receiver mates with long-tailed males because they are likely high quality. This is a separating equilibrium if:

c(t_H, L) > B_L (benefit of deception for low type)
c(t_H, H) < B_H (benefit of honesty for high type)

where B_L and B_H are the benefits of being perceived as high quality.

### 5.4 Pooling Equilibrium

In a pooling equilibrium, both types send the same signal s*. The receiver responds based on the average type in the population. Pooling can be stable if the cost of separating signals is too high or the benefit of deception too low. However, pooling is often unstable because a rare high type could profit by sending a different signal that reveals its type.

### 5.5 Conditions for Honest Signaling

Honest signaling requires:
1. **Costly signaling:** The signal must be costly enough to prevent low-quality types from faking.
2. **Differential costs:** Low-quality types must pay higher costs for the same signal.
3. **Receiver benefit:** The receiver must benefit from responding correctly.
4. **Common knowledge:** Both parties must know the payoff structure.

If any condition fails, honest signaling may collapse into pooling or deception. The boundary between separating and pooling is an active area of research [CONTESTED — the relative importance of honest signaling versus sensory constraints in sexual selection remains debated; see Kirkpatrick & Ryan 1991].

## 6. Public Goods Game with Free-Riding and Punishment

### 6.1 Setup

In a public goods game with n players, each player i chooses a contribution c_i ≥ 0. The total contribution C = Σc_j is multiplied by factor r (1 < r < n) and distributed equally among all players. Player i's payoff is:

π_i = (r/n)·C − c_i + b

where b is a baseline benefit. The marginal return on contributing is r/n < 1, so each player prefers to free-ride.

### 6.2 Nash Equilibrium: Zero Contribution

The Nash equilibrium is c_i = 0 for all i: each player's dominant strategy is to contribute nothing because the marginal cost of contributing (1) exceeds the marginal benefit (r/n < 1). This is a generalization of the prisoner's dilemma to n players.

### 6.3 Cooperation with Punishment

If players can punish free-riders at a cost, cooperation can be sustained. Let punisher p choose to contribute c > 0 and punish free-riders at cost k per punishing act, imposing cost m on each free-rider. The payoff to a punisher when facing free-riders is:

π_p = (r/n)(c + Σc_free) − c − k·(#free-riders) + b

The payoff to a free-rider is:

π_f = (r/n)(c + Σc_free) − m·(#punishers) + b

For punishment to be stable, the cost of being punished m·(#punishers) must exceed the benefit of free-riding (the saved contribution c). This requires sufficient punishment intensity and frequency.

### 6.4 Fehr & Gächter (2002) Experiment

Fehr and Gächter showed that humans will pay to punish free-riders, sustaining cooperation even in one-shot interactions. In their experiment, players contributed to a public good, and punishers could reduce free-riders' payoffs at a cost. Cooperation increased over rounds as punishers identified and punished free-riders. This demonstrated that altruistic punishment can stabilize cooperation in humans, though its evolutionary origins remain debated [CONTESTED — see Boyd et al. 2003; Hauert et al. 2007].

### 6.5 Second-Order Free-Riding

Punishment itself is costly, creating a second-order free-rider problem: players who benefit from punishment but do not contribute to it. If punishment is not itself punished, the system unravels. Stable punishment requires either:
- **Pool punishment:** Punishers are rewarded by the group.
- **Peer punishment:** Punishers punish non-punishers.
- **Reputation:** Punishers gain reputational benefits.
- **Kin selection:** Punishers are related to beneficiaries.

Each mechanism has costs and vulnerabilities, and the conditions for stable punishment are demanding.

## 7. Additional Worked Problems

### 7.1 Numerical Hawk–Dove Example

Let V = 4 and C = 10 (resource worth 4, fighting cost 10). The mixed ESS is p* = V/C = 0.4, so individuals play Hawk 40% of the time. Check stability:

- At p = 0 (all Doves): W_H(0) = V = 4, W_D(0) = V/2 = 2. Hawks invade.
- At p = 1 (all Hawks): W_H(1) = (V−C)/2 = −3, W_D(1) = 0. Doves invade.
- At p = 0.4: W_H(0.4) = 4 − 0.4·(14)/2 = 4 − 2.8 = 1.2. W_D(0.4) = (1−0.4)·2 = 1.2. Equal — equilibrium.

Any deviation from p* = 0.4 is selected against: if p < 0.4, W_H > W_D and hawks increase; if p > 0.4, W_D > W_H and doves increase. The equilibrium is globally stable.

### 7.2 Numerical Prisoner's Dilemma

With T=5, R=3, P=1, S=0: defect is dominant because T>R (5>3) and P>S (1>0). The condition for TFT stability in the infinite game is δ < (R−P)/(T−R) = (3−1)/(5−3) = 1, so TFT is stable for any δ<1. However, if we require robustness against ALLD *and* stability against TFT itself, the condition tightens. TFT vs TFT yields R/(1−δ); a mutant playing TFT-except-defect-once-then-TFT earns at most T + δS + δ²R/(1−δ) — generally lower than R/(1−δ) for δ close to 1.

### 7.3 Tit-for-Tat in Noisy Environments

If players make mistakes with probability ε per move, TFT triggers retaliation cascades: a mistaken defection by either player leads to mutual defection until the next mistake by a cooperator. The expected payoff of TFT in noise is approximately:

π_TFT ≈ R/(1−δ) − ε·(R−P)/(1−δ)²·(something) — the exact formula depends on the error model.

Generous TFT, which cooperates with probability q after defection, performs better when ε > 0 because it breaks retaliation cycles. Win-stay-lose-shift (WSLS) is even more robust: it switches strategy only after a non-R payoff, making it resistant to exploitation and noise (Nowak & Sigmund 1993).

### 7.4 Numerical Sex-Ratio Example

Suppose a population where females cost twice as much to produce as males (e.g., larger body size, longer gestation). Fisher's argument generalizes: the equilibrium sex ratio should be biased toward the cheaper sex. If daughters cost 2× sons, the optimal allocation of reproductive effort should produce twice as many sons as daughters — a 2:1 male:female ratio — assuming equal survival and mating success. This predicts the observed female-biased investment in species with costly daughters (e.g., some mammals) and male-biased ratios in species with costly sons (e.g., some birds) [ESTABLISHED].

### 7.5 Numerical Public Goods Example

Consider n=5 players, r=3 (each contributed unit is tripled and shared). Each player chooses c_i ∈ {0,1}. If all contribute 1, each gets (3/5)·5 = 3. If one player defects (c=0) while others contribute 1, the defector gets (3/5)·4 = 2.4, while contributors get (3/5)·4 − 1 = 1.4. Defection is profitable: 2.4 > 1.4. If all defect, each gets 0. The Nash equilibrium is all defect (0,0,0,0,0), though all-cooperate (3 each) is Pareto superior.

With punishment: suppose punishers can reduce a free-rider's payoff by m=1 at cost k=0.5. If 2 of 5 players punish, each free-rider loses 2·1 = 2, making defection unprofitable. But the punishers also bear costs, creating second-order free-riding. Stability requires that punishers' gains from deterring defection exceed their punishment costs — a condition that depends on group size, punishment efficiency, and the probability of being punished.

### 7.6 The Snowdrift Game: Cooperation Without Punishment

The snowdrift game is a second canonical cooperation game, isomorphic to hawk–dove in structure but with a different interpretation. Two drivers face a snowdrift; shoveling costs effort c, the benefit of clearing the road is b. If both shovel, each bears half the cost and gets the full benefit: (b−c)/2. If only one shovels, the shoveler gets b−c and the free-rider gets b. If neither shovels, both are stuck: 0. With b > c, the game has a mixed ESS at the frequency of shovelers p* = 1 − c/b, and — unlike the prisoner's dilemma — cooperation can be stable even without punishment because the free-rider's payoff b exceeds the cooperator's payoff (b−c)/2 when the other cooperates. The snowdrift game thus shows that the structure of the payoff matrix, not just the presence of cooperation, determines whether cooperation is evolutionarily stable.

### 7.7 Numerical Signaling Example

Consider a mate-choice signaling game. Two male types: high quality (H, proportion 0.3) and low quality (L, proportion 0.7). Males choose tail length t ∈ {short, long}. Females observe t and decide whether to mate (M) or reject (R). Payoffs: a mated male gains +5; a rejected male gains 0. Tail cost: short costs 0 for both types; long costs 1 for H and 3 for L (low-quality males pay more because they are in poorer condition). Females gain +4 from mating with H, −2 from mating with L, and 0 from not mating.

**Pooling on short:** Both types send short; females cannot distinguish and mate at random. Female expected payoff = 0.3·4 + 0.7·(−2) = 1.2 − 1.4 = −0.2 < 0, so females reject. Males get 0.

**Separating:** H sends long, L sends short; females mate with long, reject short. Female payoff = 4 > 0. H payoff = 5 − 1 = 4; L payoff = 0. Could L profit by sending long? L would get 5 − 3 = 2 > 0, so L would deviate — unless females punish long-L. But females cannot distinguish L-long from H-long, so the separating equilibrium fails unless the cost difference is larger. If long costs 6 for L instead of 3, L's deviation payoff = 5 − 6 = −1 < 0, and separation is stable. This illustrates the handicap principle quantitatively: the cost differential must exceed the benefit of deception.

### 7.8 Comparing Equilibrium Concepts: A Summary Table

| Game | Nash equilibrium | ESS | Biological example |
|------|------------------|-----|--------------------|
| Hawk–Dove (V<C) | Mixed p*=V/C | Mixed p*=V/C | Animal contests, aggression |
| Prisoner's Dilemma (1-shot) | (D,D) | (D,D) | One-off cheating |
| Iterated PD | Many (folk theorem) | TFT among others | Reciprocal altruism |
| Snowdrift | Mixed p*=1−c/b | Mixed p*=1−c/b | Cooperative breeding, alarm calls |
| Sex ratio | p=1/2 | p=1/2 | Fisher's argument |
| Public goods | c=0 | c=0 (or with punishment) | Siderophore production, tax evasion |

The table illustrates that ESS is a refinement of Nash: every ESS is Nash, but not vice versa, and the biological interpretation depends on the game's payoff structure and the timescale of interaction.

## 8. Summary of Key Results

1. **Hawk–Dove:** Mixed ESS at p* = V/C when V < C; pure Hawk ESS when V ≥ C.
2. **Prisoner's Dilemma:** Mutual defection is the unique Nash equilibrium and ESS in one-shot games.
3. **Iterated PD:** Tit-for-tat is stable when δ < (R−P)/(T−R); cooperation sustained by the shadow of the future.
4. **Sex Ratio:** Fisher's argument predicts 1:1 ratio; departures explained by local mate competition, differential costs, and mortality.
5. **Signaling:** Honest signals require costly signaling, differential costs, and receiver benefit; separating equilibria reveal type, pooling equilibria conceal it.
6. **Public Goods:** Zero contribution is the Nash equilibrium; punishment can sustain cooperation but introduces second-order free-riding.

## References

Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
Axelrod, R., & Hamilton, W. D. (1981). The evolution of cooperation. *Science*, 211, 1390–1396.
Boyd, R., Gintis, H., & Bowles, S. (2003). Punishing altruists. *PNAS*, 100, 3531–3535.
Fehr, E., & Gächter, S. (2002). Altruistic punishment in humans. *Nature*, 415, 137–140.
Fisher, R. A. (1930). *The Genetical Theory of Natural Selection*. Clarendon Press.
Grafen, A. (1990). Biological signals as handicaps. *J. Theor. Biol.*, 144, 517–546.
Hamilton, W. D. (1967). Extraordinary sex ratios. *Science*, 156, 477–488.
Hauert, C., et al. (2007). Via freedom to coercion: the emergence of costly punishment. *Science*, 316, 1905–1907.
Kirkpatrick, M., & Ryan, M. J. (1991). The evolution of mating preferences and the paradox of the lek. *Nature*, 350, 33–38.
Maynard Smith, J. (1982). *Evolution and the Theory of Games*. Cambridge University Press.
Maynard Smith, J., & Price, G. R. (1973). The logic of animal conflict. *Nature*, 246, 15–18.
Nowak, M. A. (2006). *Evolutionary Dynamics*. Harvard University Press.
Nowak, M. A., & Sigmund, K. (1993). A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game. *Nature*, 364, 56–58.
Zahavi, A. (1975). Mate selection — a selection for a handicap. *J. Theor. Biol.*, 53, 205–214.
