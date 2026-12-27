# Refutation: a 5-agent instance with lists of length 4

## The statement refuted

> Every stable-roommates instance with incomplete lists in which every preference list has length at most 7 has a matching in which no agent is in more than one blocking pair.

This is the value half of the conjecture in open direction 2 of the conclusion of Glitzner and Manlove, "A Minimax Perspective on Almost-Stable Matchings", arXiv:2601.14195v2: "the optimal value of the problem under this restriction is at most 1" for maximum list length d ≤ 7. It is **false**, already for lists of length 4.

Definitions used (Definitions 2.1, 2.3, 2.4 of the paper). Acceptability is symmetric. A matching is any set of pairwise disjoint acceptable pairs; agents may be unmatched, and the empty set is a matching. For a matching M, a pair {a, b} of mutually acceptable agents not in M is a blocking pair when a is unmatched or prefers b to her partner, and b is unmatched or prefers a to her partner. The value of M is the largest number of blocking pairs that contain one agent. The least value of an instance is the minimum of the value over all its matchings. The statement says the least value is at most 1 whenever all lists have length at most 7.

## The instance

Five agents a1, ..., a5. Everybody is acceptable to everybody, so every list has length 4 and acceptability is symmetric. Lists, best first:

| agent | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| a1 | a2 | a3 | a4 | a5 |
| a2 | a3 | a4 | a5 | a1 |
| a3 | a4 | a5 | a1 | a2 |
| a4 | a5 | a1 | a2 | a3 |
| a5 | a1 | a2 | a3 | a4 |

With indices read modulo 5, agent a_i ranks a_{i+k} in position k, for k = 1, 2, 3, 4. The same instance in the input format is the page `instance.json`.

## Theorem 1

Every matching of this instance leaves some agent in at least two blocking pairs. The least value is exactly 2.

**Proof.** Let M be any matching. Five is odd, so some agent u is unmatched. Name the other four agents by their offset from u: u+1, u+2, u+3, u+4 (indices modulo 5). Agent u+j has u in position 5−j of her list, because u = (u+j) + (5−j).

*Step 1: {u, u+4} is a blocking pair.* Agent u+4 has u in position 1, and u+4 is not matched to u, so u+4 is unmatched or prefers u to her partner. Agent u is unmatched.

*Step 2: a second blocking pair contains u.* Agent u+3 has u+4 in position 1 and u in position 2.

- If u+3 is not matched to u+4, then u+3 is unmatched or has a partner in position 3 or 4, so {u, u+3} is a blocking pair.
- If u+3 is matched to u+4, look at u+2, whose list is u+3, u+4, u, u+1. Her only possible partner is u+1, her last choice, so u+2 is unmatched or matched to her last choice, and {u, u+2} is a blocking pair.

In both cases u is in at least two blocking pairs, so M has value at least 2.

The matching {a2-a4, a3-a5} has exactly two blocking pairs, a1-a4 and a1-a5 (row 8 of the enumeration), so the least value is exactly 2. ∎

The proof does not use a computer. The enumeration below checks it independently, matching by matching.

## Theorem 2 (the general pattern)

For odd n ≥ 3 let C_n be the instance with agents 0, 1, ..., n−1 (integers modulo n) in which agent i ranks agent i+k in position k, for k = 1, ..., n−1. All lists are complete, of length n−1. The instance above is C_5.

**The least value of C_n is exactly (n−1)/2.**

**Proof, lower bound.** Let M be a matching with m pairs; m ≤ (n−1)/2. Since n is odd, some agent u is unmatched. Every other agent is u+j for exactly one j in {1, ..., n−1}, her offset.

(a) If v ≠ u is unmatched, then {u, v} is a blocking pair, both being unmatched and mutually acceptable.

(b) If {v, w} is in M, with v = u+j, w = u+j' and j' < j, then {u, v} is a blocking pair. Indeed u = v + (n−j), so v has u in position n−j. And w = v + (n−j+j') with 1 ≤ n−j+j' ≤ n−1, so v has w in position n−j+j', which is larger than n−j. So v prefers u to her partner, and u is unmatched.

By (a) and (b), u is in at least m + (n−1−2m) = n−1−m ≥ (n−1)/2 blocking pairs.

**Proof, upper bound.** Take M* = {{1,2}, {3,4}, ..., {n−2, n−1}}, leaving agent 0 unmatched. Each odd agent 2t−1 is matched to 2t, her first choice, so she is in no blocking pair. Every blocking pair therefore lies inside the set {0, 2, 4, ..., n−1}, which has (n+1)/2 members, so no agent is in more than (n−1)/2 blocking pairs. ∎

**Consequences.**

1. C_5 has lists of length 4 and least value 2 (Theorem 1). C_7 has lists of length 6 and least value 3. So with lists of length at most 7 the least value is not only sometimes 2: it can be 3.
2. Theorem 6.2 of the paper shows that every instance with lists of length at most d has a matching of value at most ⌈d/2⌉. For every even d, C_{d+1} has lists of length exactly d and least value d/2. So that bound is attained for every even d: it cannot be improved.
3. Write f(d) for the largest least value among instances whose lists have length at most d. Then ⌊d/2⌋ ≤ f(d) ≤ ⌈d/2⌉ for all d ≥ 1 (lower bound: C_d for odd d ≥ 3 and C_{d+1} for even d; for d = 1 the bound is 0). Hence f(2) = 1, f(4) = 2, f(6) = 3, and f(d) = d/2 for every even d.

## Exhaustive enumeration

The program `enumerate_matchings.py` (standard-library Python 3) enumerates all matchings of an instance, including partial ones and the empty one, counts the blocking pairs at every agent, and prints the number of matchings and the least value. It counts the matchings a second time by testing every subset of the acceptable pairs. Its full output is the page `enumeration-output.md`.

| instance | agents | list length | matchings | least value |
|---|---|---|---|---|
| `instance.json` (C_5, the counterexample) | 5 | 4 | 26 | **2** |
| `control_stable.json` (has the stable matching {a1-a6, a2-a4, a3-a5}) | 6 | 5 | 76 | 0 |
| `control_cyclic3.json` (C_3, no stable matching) | 3 | 2 | 4 | 1 |
| `control_one_swap.json` (C_5 with a3 and a4 swapped on a1's list) | 5 | 4 | 26 | 1 |
| `cyclic7.json` (C_7) | 7 | 6 | 232 | 3 |

The counts 4, 26, 76 and 232 are the numbers of matchings of the complete graphs on 3, 5, 6 and 7 vertices. The control with a stable matching contains C_5: it adds a sixth agent a6 who is a1's first choice and whose first choice is a1. The program reports 0 on it, 1 on the two other controls, and 2 on the counterexample, so it does not report 2 by default. The one-swap control shows the program reacts to a change of a single list.

Run the following commands in the repository root.

```
python3 enumerate_matchings.py --list instance.json
python3 enumerate_matchings.py control_stable.json control_cyclic3.json control_one_swap.json cyclic7.json
```

Pages: `enumerate_matchings.py`, `instance.json`, `control_stable.json`, `control_cyclic3.json`, `control_one_swap.json`, `cyclic7.json`. Expected decisive output line for the counterexample:

```
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 2
```

## What is settled and what is not

| maximum list length d | is the least value at most 1 for every instance? | why |
|---|---|---|
| 1 | yes (it is 0) | the acceptable pairs are disjoint; matching them all is stable |
| 2 | yes | Theorem 6.2 of the paper: ⌈2/2⌉ = 1 |
| 3 | see `answer.md` | not decided by Theorems 1 and 2; the paper's bound gives at most 2 |
| 4, 5, 6, 7 and every larger d | **no** | C_5 has lists of length 4 and least value 2 |

For odd d ≥ 3, whether some instance with lists of length at most d has least value ⌈d/2⌉ is not settled here (see `answer.md` for what the searches of this run found).
