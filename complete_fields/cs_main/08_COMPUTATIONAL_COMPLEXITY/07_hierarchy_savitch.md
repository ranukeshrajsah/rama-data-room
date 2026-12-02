---
id: cc-07-hierarchy-savitch
title: "Hierarchy Theorems and Savitch's Theorem"
domain: "Computational Complexity"
subdomain: "Hierarchy and Space"
abstract: "This treatise develops the deterministic and nondeterministic time hierarchy theorems, space hierarchy theorem, and Savitch's theorem. It explains how resource bounds yield strict separations and how nondeterministic space collapses to deterministic quadratic space."
keywords: ["time hierarchy", "space hierarchy", "Savitch", "deterministic time", "nondeterministic time", "PSPACE", "NL", "resource bounds"]
agent: "agent_theory_expand"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
status: "DRAFT COMPLETE"
sources: ["Hartmanis and Stearns (1965)", "Savitch (1970)", "Sipser", "Arora and Barak"]
evidence_class: "mathematically_proven"
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/08_COMPUTATIONAL_COMPLEXITY/07_hierarchy_savitch.md
document_type: document
last_reviewed: 2026-11-25
---

# Hierarchy Theorems and Savitch's Theorem





## 1. Why hierarchies matter

Hierarchy theorems show that more resources yield strictly more computational power. They provide unconditional separations in complexity theory, unlike the famous open problem P vs NP. They also calibrate the landscape: exponential time is strictly more powerful than polynomial time, and polynomial space is strictly more powerful than logarithmic space under suitable bounds.

This treatise develops the deterministic and nondeterministic time hierarchy theorems, the space hierarchy theorem, and Savitch's theorem relating nondeterministic and deterministic space.

## 2. Deterministic time hierarchy

The deterministic time hierarchy theorem states that for time-constructible functions \(f(n)\) and \(g(n)\) with

\[
f(n)\log f(n)=o(g(n)),
\]

we have

\[
\mathrm{DTIME}(f(n))\subsetneq\mathrm{DTIME}(g(n)).
\]

The proof uses diagonalization: construct a language that simulates machines running in time \(f(n)\) and does the opposite on inputs where they accept. The extra \(\log f(n)\) factor accounts for the overhead of simulation.

Important consequences include

\[
\mathrm P\subsetneq\mathrm{EXP},
\]

because polynomial time is strictly contained in exponential time. More precisely, \(\mathrm{DTIME}(n^k)\subsetneq\mathrm{DTIME}(2^{O(n)})\) for fixed \(k\), and \(\mathrm P\subsetneq\mathrm{EXP}\).

## 3. Nondeterministic time hierarchy

The nondeterministic time hierarchy theorem states that for time-constructible \(f(n)\) and \(g(n)\) with

\[
f(n)=o(g(n)),
\]

we have

\[
\mathrm{NTIME}(f(n))\subsetneq\mathrm{NTIME}(g(n)).
\]

The proof is similar but must handle nondeterministic computation paths. It shows that more nondeterministic time strictly increases power.

Whether \(\mathrm P\neq\mathrm{NP}\) is not settled by hierarchy theorems because P and NP are defined by different machine types, not by different time bounds within the same type.

## 4. Space hierarchy theorem

The space hierarchy theorem states that for space-constructible \(f(n)\) and \(g(n)\) with

\[
f(n)=o(g(n)),
\]

we have

\[
\mathrm{DSPACE}(f(n))\subsetneq\mathrm{DSPACE}(g(n)).
\]

The proof diagonalizes over machines using \(f(n)\) space and constructs a language requiring more space. Unlike time, the space hierarchy does not need a logarithmic factor because configuration counting is different.

Consequences include strict inclusions such as

\[
\mathrm L\subsetneq\mathrm{PSPACE},
\]

and more generally \(\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2)\).

## 5. Savitch's theorem

Savitch's theorem states that nondeterministic space can be simulated deterministically with quadratic space:

\[
\mathrm{NSPACE}(S(n))\subseteq\mathrm{DSPACE}(S(n)^2)
\]

for space-constructible \(S(n)\ge\log n\). The proof uses a recursive reachability algorithm: to determine whether configuration \(C_1\) can reach \(C_2\) in \(t\) steps, check whether there is a midpoint configuration \(C_m\) such that \(C_1\) reaches \(C_m\) in \(t/2\) steps and \(C_m\) reaches \(C_2\) in \(t/2\) steps. Recursion depth is \(O(\log t)\), and each level stores \(O(S(n))\) space, giving \(O(S(n)\log t)\) space.

For polynomial space, \(\log t=O(\log n)\) or polynomial, so the total space remains polynomial. Thus \(\mathrm{PSPACE}=\mathrm{NPSPACE}\).

## 6. Immerman-Szelepcsényi theorem

The Immerman-Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n))=\mathrm{coNSPACE}(S(n)).
\]

In particular, \(\mathrm{NL}=\mathrm{coNL}\). The proof uses inductive counting to determine reachability without storing all configurations.

This contrasts with NP, where it is unknown whether NP=coNP. The difference arises because polynomial space allows counting configurations efficiently, while polynomial time does not.

## 7. Relations among classes

Hierarchy theorems give unconditional separations:

\[
\mathrm P\subsetneq\mathrm{EXP},\qquad
\mathrm{L}\subsetneq\mathrm{PSPACE},\qquad
\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2).
\]

Savitch gives collapse:

\[
\mathrm{NSPACE}(n)\subseteq\mathrm{DSPACE}(n^2),\qquad
\mathrm{PSPACE}=\mathrm{NPSPACE}.
\]

The remaining major questions—P vs NP, NP vs PSPACE, L vs NL—are not resolved by these theorems.

## 8. Practical implications

Hierarchy theorems reassure us that resource bounds matter: more time or space genuinely increases power. Savitch's theorem shows that nondeterministic space is not more powerful than deterministic space up to polynomial factors, simplifying space complexity.

These results also guide algorithm design: if a problem requires more space than available, it may still be solvable with more time; if it requires more time, it may still be solvable with more space.

## 9. Limitations

Hierarchy theorems do not separate P from NP or NP from PSPACE because those classes are defined by different machine types or resource types. They also do not give tight bounds for specific problems; they only show strict inclusions between classes.

## 10. Detailed time hierarchy theorem

The deterministic time hierarchy theorem states that for time-constructible functions \(f(n)\) and \(g(n)\) with

\[
f(n)\log f(n)=o(g(n)),
\]

we have

\[
\mathrm{DTIME}(f(n))\subsetneq\mathrm{DTIME}(g(n)).
\]

The proof uses diagonalization: construct a language that simulates machines running in time \(f(n)\) and does the opposite on inputs where they accept. The extra \(\log f(n)\) factor accounts for the overhead of simulation.

Important consequences include

\[
\mathrm P\subsetneq\mathrm{EXP},
\]

because polynomial time is strictly contained in exponential time.

## 11. Detailed nondeterministic time hierarchy

The nondeterministic time hierarchy theorem states that for time-constructible \(f(n)\) and \(g(n)\) with

\[
f(n)=o(g(n)),
\]

we have

\[
\mathrm{NTIME}(f(n))\subsetneq\mathrm{NTIME}(g(n)).
\]

The proof is similar but must handle nondeterministic computation paths. It shows that more nondeterministic time strictly increases power.

Whether \(\mathrm P\neq\mathrm{NP}\) is not settled by hierarchy theorems because P and NP are defined by different machine types, not by different time bounds within the same type.

## 12. Detailed space hierarchy theorem

The space hierarchy theorem states that for space-constructible \(f(n)\) and \(g(n)\) with

\[
f(n)=o(g(n)),
\]

we have

\[
\mathrm{DSPACE}(f(n))\subsetneq\mathrm{DSPACE}(g(n)).
\]

The proof diagonalizes over machines using \(f(n)\) space and constructs a language requiring more space. Unlike time, the space hierarchy does not need a logarithmic factor because configuration counting is different.

Consequences include strict inclusions such as

\[
\mathrm L\subsetneq\mathrm{PSPACE},
\]

and more generally \(\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2)\).

## 13. Detailed Savitch's theorem proof

Savitch's theorem states that nondeterministic space can be simulated deterministically with quadratic space:

\[
\mathrm{NSPACE}(S(n))\subseteq\mathrm{DSPACE}(S(n)^2).
\]

The proof uses a recursive reachability algorithm: to determine whether configuration \(C_1\) can reach \(C_2\) in \(t\) steps, check whether there is a midpoint configuration \(C_m\) such that \(C_1\) reaches \(C_m\) in \(t/2\) steps and \(C_m\) reaches \(C_2\) in \(t/2\) steps. Recursion depth is \(O(\log t)\), and each level stores \(O(S(n))\) space, giving \(O(S(n)\log t)\) space.

For polynomial space, \(\log t=O(\log n)\) or polynomial, so the total space remains polynomial. Thus \(\mathrm{PSPACE}=\mathrm{NPSPACE}\).

## 14. Detailed Immerman-Szelepcsényi theorem

The Immerman-Szelepcsényi theorem states that nondeterministic space classes are closed under complement:

\[
\mathrm{NSPACE}(S(n))=\mathrm{coNSPACE}(S(n)).
\]

In particular, \(\mathrm{NL}=\mathrm{coNL}\). The proof uses inductive counting to determine reachability without storing all configurations.

This contrasts with NP, where it is unknown whether NP=coNP. The difference arises because polynomial space allows counting configurations efficiently, while polynomial time does not.

## 15. Relations among classes

Hierarchy theorems give unconditional separations:

\[
\mathrm P\subsetneq\mathrm{EXP},\qquad
\mathrm{L}\subsetneq\mathrm{PSPACE},\qquad
\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2).
\]

Savitch gives collapse:

\[
\mathrm{NSPACE}(n)\subseteq\mathrm{DSPACE}(n^2),\qquad
\mathrm{PSPACE}=\mathrm{NPSPACE}.
\]

The remaining major questions—P vs NP, NP vs PSPACE, L vs NL—are not resolved by these theorems.

## 16. Practical implications

Hierarchy theorems reassure us that resource bounds matter: more time or space genuinely increases power. Savitch's theorem shows that nondeterministic space is not more powerful than deterministic space up to polynomial factors, simplifying space complexity.

These results also guide algorithm design: if a problem requires more space than available, it may still be solvable with more time; if it requires more time, it may still be solvable with more space.

## 17. Limitations

Hierarchy theorems do not separate P from NP or NP from PSPACE because those classes are defined by different machine types or resource types. They also do not give tight bounds for specific problems; they only show strict inclusions between classes.

## 10. Summary

Time and space hierarchy theorems prove that increasing resources strictly increases computational power. Savitch's theorem shows nondeterministic space collapses to deterministic quadratic space, implying PSPACE=NPSPACE. Immerman-Szelepcsényi shows nondeterministic space is closed under complement. These theorems provide unconditional separations and collapses that structure the complexity landscape.

## Appendix A: The time hierarchy theorem in detail

The deterministic time hierarchy theorem states that if \(t_1\) and \(t_2\) are time-constructible with \(t_1(n)=o(t_2(n))\), then

\[
\mathrm{DTIME}(t_1(n)) \subsetneq \mathrm{DTIME}(t_2(n)).
\]

Proof sketch: Construct a diagonalizing machine \(D\) that on input \(x\):

1. Interprets \(x\) as a description of a \(t_1\)-time machine \(M_x\).
2. Simulates \(M_x\) on \(x\) for \(t_2(|x|)\) steps.
3. If \(M_x\) halts within \(t_1(|x|)\) steps, \(D\) does the opposite (accepts iff \(M_x\) rejects, rejects iff \(M_x\) accepts); otherwise \(D\) accepts.

This ensures \(L(D)\in\mathrm{DTIME}(t_2)\) but \(L(D)\notin\mathrm{DTIME}(t_1)\). The simulation overhead is polynomial, absorbed by the \(t_2\) bound.

The nondeterministic time hierarchy requires stronger separation: if \(t_1(n)^{1+\epsilon}=o(t_2(n))\), then \(\mathrm{NTIME}(t_1)\subsetneq\mathrm{NTIME}(t_2)\). The extra factor accounts for simulating nondeterminism deterministically.

Consequences: \(\mathrm{P}\subsetneq\mathrm{EXPTIME}\), and for each \(k\), \(\mathrm{DTIME}(n^k)\subsetneq\mathrm{DTIME}(n^{k+1})\). These are unconditional separations, unlike P vs NP.

## Appendix B: The space hierarchy theorem

The space hierarchy theorem is analogous but for space:

\[
\mathrm{DSPACE}(s_1(n)) \subsetneq \mathrm{DSPACE}(s_2(n))
\]

when \(s_1(n)=o(s_2(n))\) and both are space-constructible with \(s_1(n)\ge\log n\). The proof is similar diagonalization but uses space-bounded simulation.

Nondeterministic space also has a hierarchy, but Savitch's theorem complicates it: \(\mathrm{NSPACE}(s)\subseteq\mathrm{DSPACE}(s^2)\), so nondeterministic space classes are sandwiched between deterministic ones.

The space hierarchy gives \(\mathrm{L}\subsetneq\mathrm{PSPACE}\subsetneq\mathrm{EXPSPACE}\), and similarly for nondeterministic space.

## Appendix C: Savitch's theorem proof details

Savitch's theorem: \(\mathrm{NSPACE}(s(n))\subseteq\mathrm{DSPACE}(s(n)^2)\) for \(s(n)\ge\log n\).

The proof uses a recursive reachability algorithm on configurations:

\[
\mathrm{REACH}(C_0, C_f, t):
\]

- If \(t=0\), return whether \(C_0=C_f\).
- If \(t>0\), for each possible midpoint configuration \(C_m\), check if \(\mathrm{REACH}(C_0,C_m,t/2)\) and \(\mathrm{REACH}(C_m,C_f,t/2)\) both hold.

The recursion depth is \(O(\log t)\), and each level stores one configuration of size \(O(s(n))\). Since \(t\le 2^{O(s(n))}\) for space-bounded machines, the space used is \(O(s(n)^2)\).

This gives \(\mathrm{NL}\subseteq\mathrm{L}^2\) and \(\mathrm{PSPACE}=\mathrm{NPSPACE}\) because polynomial space is closed under squaring.

## Appendix D: Immerman–Szelepcsényi theorem

The Immerman–Szelepcsényi theorem states that nondeterministic space is closed under complement:

\[
\mathrm{NSPACE}(S(n)) = \mathrm{coNSPACE}(S(n))
\]

for space-constructible \(S(n)\ge\log n\).

Proof idea: To determine if a configuration \(C\) is *not* reachable from the start configuration, count the number of reachable configurations and compare to the total number of possible configurations. If the count is less, \(C\) is unreachable. This counting can be done in \(O(S(n))\) space using inductive counting.

Consequences: \(\mathrm{NL}=\mathrm{coNL}\), contrasting with the unknown NP vs coNP. It also implies \(\mathrm{PSPACE}=\mathrm{coPSPACE}\) trivially.

This theorem was a major surprise because complement closure is rare for nondeterministic classes and provides a rare unconditional collapse result.

## Appendix E: Exercises

1. Prove the time hierarchy theorem for \(\mathrm{DTIME}(n)\subsetneq\mathrm{DTIME}(n^2)\).
2. Show that Savitch's theorem implies \(\mathrm{PSPACE}=\mathrm{NPSPACE}\).
3. Explain why the nondeterministic time hierarchy requires stronger separation than the deterministic one.
4. Prove the space hierarchy theorem for \(\mathrm{DSPACE}(n)\subsetneq\mathrm{DSPACE}(n^2)\).
5. Describe the Immerman–Szelepcsényi counting argument and identify where it uses space efficiency.
6. Give an example where Savitch's theorem gives a nontrivial simulation and explain the quadratic overhead.
7. Research one consequence of these theorems (e.g., the SL=L conjecture or the relationship between NL and L) and describe its significance.

## Appendix F: The diagonalization argument in full detail

All hierarchy theorems are instances of one meta-argument: *simulate every machine in the smaller class, and differ from each on some input*. This appendix unpacks the deterministic time hierarchy theorem step by step, because every variant (nondeterministic time, space) follows the same skeleton with resource-specific bookkeeping.

**Goal.** For time-constructible \(f(n)\) and \(g(n)\) with \(f(n+1) = o(g(n))\), show \(\mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g)\).

**Step 1 — Enumerate machines.** Fix an effective enumeration \(M_1, M_2, M_3, \dots\) of all deterministic Turing machines. On input \(x\), the diagonalizing machine \(D\) extracts \(n = |x|\) and treats \(x\) as an index \(i\) (padding handles inputs that are not valid indices).

**Step 2 — Simulate with a clock.** \(D\) simulates \(M_i\) on input \(x\) for at most \(f(n)\) steps, using a universal simulation. The simulation overhead is a constant factor (or \(O(\log n)\) with efficient universal machines) — absorbed because \(f(n+1) = o(g(n))\) leaves room. If \(M_i\) halts within \(f(n)\) steps, \(D\) does the *opposite*: accepts iff \(M_i\) rejects, rejects iff \(M_i\) accepts. If \(M_i\) does not halt within \(f(n)\) steps, \(D\) rejects (a canonical tie-break).

**Step 3 — \(D \in \mathrm{DTIME}(g)\).** The simulation runs at most \(f(n)\) steps of \(M_i\), costing \(O(f(n) \cdot c)\) steps for constant \(c\), plus \(O(f(n))\) bookkeeping for the step counter. Since \(f(n+1) = o(g(n))\), for large \(n\) this is below \(g(n)/2\), leaving room for the counter and tie-break logic within \(g(n)\). Time-constructibility of \(g\) is used to precompute/mark the bound.

**Step 4 — Diagonalization.** Suppose for contradiction some \(M_i\) decides \(L(D)\) in time \(f(n)\). Consider input \(x_i\) of length \(n_i\) encoding index \(i\). By construction \(D(x_i)\) differs from \(M_i(x_i)\): if \(M_i\) halts in \(f(n_i)\) steps, \(D\) flips the answer; if not, \(D\) rejects while \(M_i\) (running under its \(f\)-bound... careful: if \(M_i\) decides \(L(D)\) in time \(f\), it must halt within \(f(n_i)\) on \(x_i\), so the flip case applies). Either way \(M_i\) and \(D\) disagree on \(x_i\), contradicting that \(M_i\) decides \(L(D)\). Hence no \(f\)-time machine decides \(L(D)\): \(L(D) \notin \mathrm{DTIME}(f)\), while \(L(D) \in \mathrm{DTIME}(g)\).

**Why P vs NP escapes this argument.** Diagonalization separates *resource levels*, not *modes of computation*. To separate P from NP one would need to diagonalize over nondeterministic machines using a deterministic simulation — but simulating an NP machine deterministically costs exponential time, blowing past any polynomial budget. This is the relativization barrier (Baker–Gill–Solovay): there exist oracles \(A, B\) with \(\mathrm{P}^A = \mathrm{NP}^A\) and \(\mathrm{P}^B \ne \mathrm{NP}^B\), so any proof separating them must use non-relativizing techniques (algebrization, natural proofs barriers apply to circuit approaches too).

**The space variant.** The space hierarchy theorem uses the same skeleton but the simulation must reuse space: \(D\) simulates \(M_i\) using space \(f(n)\) plus a counter, and differs on the diagonal input. Because space is reusable, the counting is over tape configurations rather than time steps, and the separation condition \(f(n) = o(g(n))\) for space-constructible bounds yields \(\mathrm{DSPACE}(f) \subsetneq \mathrm{DSPACE}(g)\). Applied to \(f = n\), \(g = n^2\): \(\mathrm{DSPACE}(n) \subsetneq \mathrm{DSPACE}(n^2)\); applied across the polynomial/exponential boundary, \(\mathrm{PSPACE} \subsetneq \mathrm{EXPSPACE}\) and \(\mathrm{P} \subsetneq \mathrm{EXPTIME}\)-style separations follow.

## Appendix G: The hierarchy map — what is proven vs conjectured

It helps to separate theorems from beliefs explicitly.

**Proven strict inclusions (unconditional):**
- \(\mathrm{L} \subsetneq \mathrm{PSPACE}\), and more generally \(\mathrm{DSPACE}(s_1) \subsetneq \mathrm{DSPACE}(s_2)\) whenever \(s_1 = o(s_2)\) (space hierarchy).
- \(\mathrm{P} \subsetneq \mathrm{EXPTIME}\), \(\mathrm{NP} \subsetneq \mathrm{NEXPTIME}\), and the nondeterministic time hierarchy \(\mathrm{NTIME}(t_1) \subsetneq \mathrm{NTIME}(t_2)\) for \(t_1(n+1) = o(t_2(n))\).
- \(\mathrm{PSPACE} \subsetneq \mathrm{EXPSPACE}\); \(\mathrm{EXPTIME} \subsetneq \mathrm{2\text{-}EXPTIME}\), etc.
- Savitch collapse: \(\mathrm{NSPACE}(s) \subseteq \mathrm{DSPACE}(s^2)\); Immerman–Szelepcsényi: nondeterministic space classes are closed under complement.

**Open (believed but unproven):**
- \(\mathrm{P} \ne \mathrm{NP}\) — the central problem; implies via padding that the exponential-time analogues also separate.
- \(\mathrm{L} \stackrel{?}{=} \mathrm{NL}\) — the logspace version of P vs NP; a positive answer would give near-linear algorithms for reachability-type problems.
- \(\mathrm{NP} \ne \mathrm{coNP}\), \(\mathrm{NP} \ne \mathrm{PSPACE}\), \(\mathrm{PH}\) does not collapse.
- \(\mathrm{P} \ne \mathrm{PSPACE}\) (implied by either P≠NP-failure direction being false... precisely: P=PSPACE would imply P=NP is false only if... actually P=PSPACE implies NP⊆PSPACE=P so NP=P; hence P≠NP implies P≠PSPACE is NOT implied — if P=NP then P could still ≠ PSPACE. The correct implication: P=PSPACE ⇒ P=NP. So proving P≠PSPACE would imply P≠NP.)

**The padding technique** deserves mention as the bridge between levels: if \(L \in \mathrm{NTIME}(t(n))\), then \(L' = \{x\#^{2^{|x|}} : x \in L\} \in \mathrm{NTIME}(t'(n))\) with padded length, yielding e.g. \(\mathrm{P} = \mathrm{NP} \Rightarrow \mathrm{EXPTIME} = \mathrm{NEXPTIME}\) and \(\mathrm{L} = \mathrm{NL} \Rightarrow \mathrm{P} = \mathrm{NP}\)-style upward translations. Padding is why separating "low" classes often propagates upward, and why the exponential-time world mirrors the polynomial-time world.

## Appendix H: A concrete hierarchy computation

The hierarchy theorems are not merely existential — they can be instantiated to produce explicit separations. Consider the time hierarchy applied to \(f(n) = n\) and \(g(n) = n \log n\) (both time-constructible, \(n+1 = o(n \log n)\)): there exists a language decidable in \(O(n \log n)\) time but not in \(O(n)\) time. More dramatically, \(f(n) = n^k\) versus \(g(n) = n^{k+1}\) gives \(\mathrm{DTIME}(n^k) \subsetneq \mathrm{DTIME}(n^{k+1})\) for every fixed \(k\) — the polynomial-time classes form an infinite strict hierarchy, even though all sit inside P.

Similarly, the space hierarchy gives \(\mathrm{DSPACE}(n) \subsetneq \mathrm{DSPACE}(n^2) \subsetneq \mathrm{DSPACE}(n^3) \subsetneq \cdots\), an infinite strict chain below PSPACE, and \(\mathrm{DSPACE}(2^{O(n)}) = \mathrm{EXPSPACE}\) bounded by the exponential space hierarchy.

**Why the hierarchy is strict rather than merely different.** The diagonal language \(L(D)\) constructed in Appendix F is not just "harder" in some heuristic sense — it provably lies outside \(\mathrm{DTIME}(f)\) entirely. No algorithm, however clever, can decide it in \(f\)-time, because any candidate algorithm is itself one of the enumerated machines \(M_i\) and is beaten on input \(x_i\). This is the power of diagonalization: it converts the *set* of all \(f\)-time machines into a single explicit counterexample language.

**Connection to circuit complexity.** Hierarchy theorems have circuit analogues: the Karp–Lipton theorem states that if \(\mathrm{NP} \subseteq \mathrm{P/poly}\), then the polynomial hierarchy collapses to \(\Sigma_2^p\); conversely, proving superpolynomial circuit lower bounds for NP would separate NP from P/poly and hence (combined with Karp–Lipton) give consequences for PH. The best unconditional circuit lower bounds remain modest — parity requires exponential-size *constant-depth* circuits is false (parity is in AC0 with exponential size), but explicit functions requiring superlinear formula size and exponential-size branching programs are known via gate elimination and Nechiporuk-type counting arguments. Bridging the gap between these weak unconditional bounds and the strong bounds needed for P vs NP is one of the deepest open problems in the field.

**Fine print on constructibility.** Both hierarchy theorems require the bounds to be *time-constructible* or *space-constructible* — meaning a machine can compute the bound \(f(n)\) or \(g(n)\) within the resource being bounded. All standard functions (polynomials, exponentials, \(n \log n\), \(2^{2^n}\)) satisfy this, but pathological functions like \(f(n) = \) "the \(n\)-th digit of Chaitin's constant" do not, and the theorems can fail for non-constructible bounds. This technicality is why complexity classes are defined via asymptotic \(O(\cdot)\) notation rather than exact bounds.

## Appendix I: Exercises on the hierarchy theorems

1. Prove that \(\mathrm{DTIME}(n) \subsetneq \mathrm{DTIME}(n \log n)\) by instantiating the time hierarchy theorem, and identify the language produced by the diagonal construction.
2. Show that if \(\mathrm{P} = \mathrm{NP}\), then \(\mathrm{EXPTIME} = \mathrm{NEXPTIME}\), using padding. Conversely, does \(\mathrm{EXPTIME} = \mathrm{NEXPTIME}\) imply \(\mathrm{P} = \mathrm{NP}\)? Explain why not (hint: the implication goes through a different padded language).
3. Explain why Savitch's theorem does not imply \(\mathrm{NL} = \mathrm{L}\): what does the quadratic space overhead become when \(s(n) = \log n\)?
4. Prove that the space hierarchy theorem implies \(\mathrm{PSPACE} \subsetneq \mathrm{EXPSPACE}\): choose appropriate space bounds \(s_1(n), s_2(n)\).
5. Describe the configuration-counting argument bounding the running time of a space-\(s(n)\) machine, and use it to show why PSPACE \(\subseteq\) EXPTIME.
6. Research the Baker–Gill–Solovay theorem: construct or describe the oracles \(A\) and \(B\) separating \(\mathrm{P}\) and \(\mathrm{NP}\), and explain why this blocks relativizing proofs of \(\mathrm{P} \ne \mathrm{NP}\).
