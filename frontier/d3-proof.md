D3-PROOF: PARTIAL

# Length-3 lists: every agent in at most one blocking pair — partial proof

Status (first version, 02:58 UTC): the statement is PROVED for the class of instances named in Theorem 1 below, and reduced
to an explicit finite choice problem (Lemma 2). It is NOT proved in general; the two unproved configurations are named under
`GAP:`. No counterexample is known.

## Statement (target)

Let I be a stable-roommates instance with incomplete lists, symmetric acceptability, and every list of length at most 3.
Then I has a matching M (perfect or not) such that every agent is in at most one blocking pair of M. Call such M *good*.

## Definitions and the theorem used

Blocking pair of M: an acceptable pair {a,b} not in M with (a unmatched or a prefers b to M(a)) and (b unmatched or b prefers a to M(b)).

**Tan's theorem** (J. J. M. Tan, *A necessary and sufficient condition for the existence of a complete stable matching*,
J. Algorithms 12 (1991) 154-178; incomplete lists: J. J. M. Tan, *Stable matchings and stable partitions*, Int. J. Comput.
Math. 39 (1991) 11-20, reference [42] of the paper). Every SRI instance has a *reduced stable partition*: a permutation P of
the agents, every cycle of which is a fixed point, a transposition, or a cycle of odd length >= 3, such that, writing
succ(a) = P(a), pred(a) = P^{-1}(a):
- (SP1) if a is not a fixed point then {a, succ(a)} is acceptable, and if a is on an odd cycle a prefers succ(a) to pred(a);
- (SP2) for every acceptable pair {a,b} that is not of the form {c, succ(c)}: a is not a fixed point and prefers pred(a) to b,
  or b is not a fixed point and prefers pred(b) to a.
(For a fixed point a, pred(a) = a, and an agent never prefers itself to an acceptable agent; that is the reading of (SP2) above.)

Notation, fixed from here on: P is a reduced stable partition of I; S = fixed points, T = agents on transpositions,
O = agents on odd cycles. *P-edges* are the pairs {c, succ(c)}; all other acceptable pairs are *extra edges*. An endpoint a
of an extra edge {a,b} is *low* on it if a is not in S and a prefers pred(a) to b; otherwise *high*. By (SP2):

- (L) every extra edge has a low endpoint; no extra edge joins two fixed points; a neighbour of a fixed point is low on
  that edge.

Because lists have length <= 3 and an agent of O has two P-edges, **every agent x of O has at most one extra edge**; its other
endpoint, if any, is written e(x). (For an odd cycle of length >= 5, e(x) may lie on the same cycle.) A transposition
agent has at most two extra edges, a fixed point at most three.

## Lemma A (reformulation)

M is good iff the set F of blocking pairs of M is a matching of the acceptability graph; and I has a good matching iff
there is a set F of pairwise disjoint acceptable pairs such that I - F (delete those pairs from both lists) has a stable matching.

Proof. First claim: restatement. If M is good, M is stable in I - F with F its blocking set (M and F are disjoint, and
deleting pairs creates no blocking pair). Conversely if M is stable in I - F, every blocking pair of M in I lies in F
(a blocking pair of M in I that survives in I - F would block there, as M is a matching of I - F), and F is a matching. QED

## The matchings M_D + N_D

A *deletion set* D contains exactly one agent of each odd cycle. For a cycle (a_0 = x, a_1, ..., a_2k), a_{i+1} = succ(a_i),
with x in D:
- M_D contains {a_1,a_2}, {a_3,a_4}, ..., {a_{2k-1}, a_2k} for each odd cycle, and every transposition. So every agent of
  (O \ D) u T is matched to its succ or its pred; succ(x) is matched to its own succ; pred(x) is matched to its own pred.
- N_D contains (i) every extra edge with both endpoints in D, and (ii) for every fixed point s with at least one neighbour
  in D, the pair {s, x_s}, x_s = the neighbour in D that s likes best.
N_D is a matching on D u S (each x in D has at most one extra edge; each s gets one pair in (ii) and none in (i); by (L)
there are no S-S edges), and D u S is exactly the set of agents unmatched by M_D. Put M = M_D u N_D.

## Lemma 1 (blocking pairs of M = M_D u N_D)

The blocking pairs of M are exactly:
- (B1) the P-edges {pred(x), x}, x in D, such that x is unmatched in M or x prefers pred(x) to M(x);
- (B2) the extra edges {x, y} such that x is in D, x is unmatched in M, x is low on {x,y}, y is in (O \ D) u T, and y prefers x to M(y).

Proof. *P-edges.* Transpositions are in M. On an odd cycle as above the P-edges outside M are {a_2i, a_{2i+1}} (1 <= i <= k-1),
{a_0, a_1} and {a_2k, a_0}. In the first two kinds the second-named agent a_{2i+1} (resp. a_1) is matched to its succ, which
it prefers to its pred (SP1), the first-named agent; so the pair does not block. For {a_2k, a_0} = {pred(x), x}: pred(x) is
matched to its own pred and prefers succ(pred(x)) = x (SP1); so the pair blocks iff x is unmatched or prefers pred(x) to M(x).
*Extra edges.* Let {a,b} be an extra edge outside M that blocks, and let a be a low endpoint (L). If a is in (O \ D) u T then
M(a) is succ(a) or pred(a), and a prefers both to b (a prefers succ(a) to pred(a) or they coincide, and pred(a) to b): no
block. Hence a is in D (a is not in S because it is low). The only extra edge at a is {a,b}, which is not in M, and N_D
consists of extra edges, so a is unmatched. If b were in D, {a,b} would be in N_D. If b is in S, then b has a neighbour in D,
so b is matched by (ii) to x_b, x_b != a, and b prefers x_b to a: no block. So b is in (O \ D) u T, and the pair blocks iff
b prefers a to M(b). Conversely every pair as in (B2) blocks (x unmatched). QED

## Lemma 2 (exact criterion inside the family)

Call x in D *admissible for D* if it is NOT the case that: x has an extra edge {x,y}, x is low on it, y is in (O \ D) u T,
and y prefers x to M_D(y). Then M = M_D u N_D is good iff every x in D is admissible for D.

Proof. If x in D is not admissible, x is unmatched (its only extra edge goes to y, which is not in D u S), so {pred(x),x}
blocks (B1) and {x,y} blocks (B2): x is in two blocking pairs. Conversely suppose all of D is admissible; then no pair of
type (B2) exists (in (B2), M(y) = M_D(y)), so the blocking pairs are P-edges {pred(x), x}, x in D. Two of them lie on
different odd cycles, hence are disjoint. QED

## Classification of cycle agents

For x in O say x is
- FREE if x has no extra edge, or x is high on its extra edge, or e(x) is a fixed point, or e(x) is low on {x, e(x)};
- otherwise x is low on {x,y}, y = e(x) is high on it, y not in S, and x is
  - DEAD if y is in T (then y prefers x to its partner);
  - FORCE(y) if y is in O and y prefers x to succ(y);
  - PARITY(y) if y is in O and y ranks succ(y) above x above pred(y).

Lemma 3. (a) A FREE agent is admissible for every D containing it. (b) A DEAD agent is admissible for no D.
(c) A FORCE(y) agent is admissible for D iff y is in D. (d) A PARITY(y) agent is admissible for D iff y is in D or
M_D(y) = succ(y) (i.e. y is at odd distance after the deleted agent of its cycle, following succ).
(e) If x is FORCE(y) or PARITY(y) then y is FREE.

Proof. (a) no extra edge / x high: the definition of non-admissible fails. e(x) in S: fails. e(x) = y low and y in
(O \ D) u T: M_D(y) is succ(y) or pred(y), both preferred by y to x. (b) y in T is high: prefers x to pred(y) = M_D(y).
(c) y in O \ D prefers x to both succ(y) and pred(y). (d) y in O \ D prefers x to M_D(y) iff M_D(y) = pred(y).
(e) y is high on its only extra edge. QED

## Theorem 1 (settled class)

If there is a deletion set D all of whose members are admissible for D, then I has a good matching, namely M_D u N_D, and
its blocking pairs are P-edges {pred(x), x}, x in D. In particular the statement holds for every instance having a reduced
stable partition in which **every odd cycle contains a FREE agent**, i.e. an agent x that has degree 2, or ranks its
non-cycle neighbour above its cycle predecessor, or whose non-cycle neighbour is a fixed point, or whose non-cycle neighbour
ranks x below that neighbour's own predecessor (partner, for a transposition).

Proof. Lemma 2 and Lemma 3(a). QED

This contains: all solvable instances (no odd cycle; M is then a stable matching), all instances with lists of length <= 2
(every cycle agent has degree 2), and the root's "only top triangles" class.

## GAP: what is not proved

GAP 1 (coordination). Odd cycles with no FREE agent whose agents are FORCE/PARITY towards agents y of other cycles: the
required y's (one per such cycle) must be chosen compatibly (at most one deleted agent per cycle inside this family).
GAP 2 (DEAD). Odd cycles all of whose agents x are low on an extra edge to a transposition agent y that prefers x to its
partner: no member of the family M_D u N_D is good; a good matching, if any, must break transpositions (match x to y and
re-house y's partner), which starts an alternating chain that this page does not control.

A length-3 counterexample, if one exists, must have a stable partition with an odd cycle without FREE agent.

## Computational tests

Exploratory search (program not included): random instances with max degree 3, n = 6..12; for each a
stable partition is computed, the family M_D u N_D is searched, and the ground truth is taken from full enumeration.
Results will be entered here.
