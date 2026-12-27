VERDICT: REFUTED

**Statement settled.** "Every stable-roommates instance with incomplete lists in which every preference list has length at most 7 has a matching in which no agent is in more than one blocking pair." This is false.

**Counterexample.** Five agents a1, ..., a5, all mutually acceptable, where a_i ranks a_{i+1} first, a_{i+2} second, a_{i+3} third and a_{i+4} last (indices modulo 5). Every list has length 4. Every one of its 26 matchings, partial and empty ones included, leaves some agent in at least two blocking pairs; the least value is exactly 2.

**Why.** Some agent u is unmatched because 5 is odd. Agent u+4 ranks u first, so {u, u+4} blocks. Agent u+3 ranks u second, behind u+4, so {u, u+3} blocks unless u+3 is matched to u+4; in that case u+2 can only be matched to her last choice u+1, and {u, u+2} blocks. So u is in two blocking pairs. The full argument is in `proof.md` (Theorem 1).

**Evidence, each re-runnable from these pages.**

- `proof.md`: the instance, a complete proof by hand, and the general theorem below.
- `instance.json`: the instance in the input format.
- `enumerate_matchings.py` and `enumeration-output.md`: exhaustive enumeration of all 26 matchings, least value found 2; the same program reports 0 on a control instance that has a stable matching (`control_stable.json`), and 1 on two further controls.
- The question and definitions come from [the paper](https://arxiv.org/abs/2601.14195v2).

**More than was asked.** For every odd n, the cyclic instance on n agents (agent i ranks i+1, i+2, ..., i+n−1 in that order) has least value exactly (n−1)/2 (`proof.md`, Theorem 2). Consequences:

- With lists of length at most 7 the least value can be 3 (seven agents, lists of length 6).
- The paper's upper bound ⌈d/2⌉ (its Theorem 6.2) is attained for every even d, so it cannot be improved.
- "Least value at most 1 for every instance with lists of length at most d" holds for d ≤ 2 (the paper) and fails for every d ≥ 4.

**Not settled.**

- **List length 3.** Whether every instance with all lists of length at most 3 has a matching with no agent in more than one blocking pair is unknown. The paper's bound gives at most two. The partial argument in `frontier/d3-proof.md` lists two remaining gaps.
- **Odd d in general.** For odd d ≥ 3 the largest possible least value is either (d−1)/2 or (d+1)/2; which one is unknown (for d = 7: 3 or 4).

ANSWER: SETTLED
