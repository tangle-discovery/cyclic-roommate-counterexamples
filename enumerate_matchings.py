#!/usr/bin/env python3
"""Exhaustive check of the minimax almost-stability value of a stable-roommates instance.

Usage:  python3 enumerate_matchings.py [--list] instance.json [more.json ...]

Input format: {"agents": ["a1", ...], "lists": {"a1": ["a2", ...], ...}}
with each list in order of preference, best first.

For each instance the program
  1. validates it (distinct agents, no agent on her own list, no repeats, SYMMETRIC acceptability)
     and prints the maximum list length;
  2. enumerates ALL matchings of the acceptability graph: every set of pairwise disjoint acceptable
     pairs, including the empty matching and every matching that leaves agents unmatched;
  3. cross-checks the number of matchings by a second, independent method (it tests every subset
     of the set of acceptable pairs for being a matching) when there are at most 22 acceptable pairs;
  4. for each matching counts, for every agent, the blocking pairs that contain her
     ({a,b} acceptable, not matched together, a unmatched or prefers b to her partner,
      b unmatched or prefers a to her partner);
  5. prints the number of matchings, the histogram of the value max_agent #blocking pairs,
     and the least value over all matchings.  With --list it prints every matching.
No third-party packages are used.
"""
import itertools
import json
import sys


def load(path):
    with open(path) as f:
        d = json.load(f)
    agents = d["agents"]
    lists = d["lists"]
    assert len(set(agents)) == len(agents), "agents not distinct"
    assert set(lists) == set(agents), "lists must have exactly one entry per agent"
    for a in agents:
        L = lists[a]
        assert len(set(L)) == len(L), "repeated entry in the list of %s" % a
        assert a not in L, "%s is on her own list" % a
        for b in L:
            assert b in lists, "unknown agent %s on the list of %s" % (b, a)
            assert a in lists[b], "acceptability is not symmetric: %s lists %s but not vice versa" % (a, b)
    return agents, lists


def matchings_by_recursion(agents, lists):
    """Yield every matching as a dict agent -> partner (None when unmatched)."""
    pos = {a: i for i, a in enumerate(agents)}
    n = len(agents)
    partner = {}

    def rec(i):
        while i < n and agents[i] in partner:
            i += 1
        if i == n:
            yield dict(partner)
            return
        a = agents[i]
        partner[a] = None                      # a stays unmatched
        yield from rec(i + 1)
        del partner[a]
        for b in lists[a]:                     # a is matched to a later, still free agent b
            if pos[b] > i and b not in partner:
                partner[a] = b
                partner[b] = a
                yield from rec(i + 1)
                del partner[a]
                del partner[b]

    yield from rec(0)


def count_matchings_by_subsets(agents, lists):
    """Independent count: test every subset of the acceptable pairs."""
    pos = {a: i for i, a in enumerate(agents)}
    edges = [(a, b) for a in agents for b in lists[a] if pos[a] < pos[b]]
    if len(edges) > 22:
        return None
    count = 0
    for r in range(len(edges) + 1):
        for sub in itertools.combinations(edges, r):
            used = [x for e in sub for x in e]
            if len(used) == len(set(used)):
                count += 1
    return count


def blocking_pairs(agents, lists, rank, M):
    pos = {a: i for i, a in enumerate(agents)}
    out = []
    for a in agents:
        for b in lists[a]:
            if pos[a] < pos[b] and M[a] != b:
                a_wants = M[a] is None or rank[a][b] < rank[a][M[a]]
                b_wants = M[b] is None or rank[b][a] < rank[b][M[b]]
                if a_wants and b_wants:
                    out.append((a, b))
    return out


def analyse(path, show_all):
    agents, lists = load(path)
    pos = {a: i for i, a in enumerate(agents)}
    rank = {a: {b: i for i, b in enumerate(lists[a])} for a in agents}
    print("instance file: %s" % path)
    print("number of agents: %d" % len(agents))
    print("maximum list length: %d" % max(len(lists[a]) for a in agents))
    print("acceptability symmetric: yes (validated)")
    total = 0
    least = None
    hist = {}
    best = None
    for M in matchings_by_recursion(agents, lists):
        total += 1
        bps = blocking_pairs(agents, lists, rank, M)
        cnt = {a: 0 for a in agents}
        for a, b in bps:
            cnt[a] += 1
            cnt[b] += 1
        value = max(cnt.values())
        hist[value] = hist.get(value, 0) + 1
        pairs = sorted(((a, b) for a, b in M.items() if b is not None and pos[a] < pos[b]), key=lambda e: (pos[e[0]], pos[e[1]]))
        if show_all:
            worst = [a for a in agents if cnt[a] == value]
            print("  matching %3d: {%s}  blocking pairs: {%s}  value %d (at %s)" % (
                total,
                ", ".join("%s-%s" % e for e in pairs),
                ", ".join("%s-%s" % e for e in bps),
                value,
                ",".join(worst)))
        if least is None or value < least:
            least = value
            best = pairs
    print("number of matchings enumerated (all matchings, including partial and empty): %d" % total)
    alt = count_matchings_by_subsets(agents, lists)
    if alt is None:
        print("independent count over all subsets of acceptable pairs: skipped (more than 22 pairs)")
    else:
        print("independent count over all subsets of acceptable pairs: %d (%s)" % (alt, "agrees" if alt == total else "DISAGREES"))
        assert alt == total
    print("histogram {value: number of matchings}: %s" % dict(sorted(hist.items())))
    print("LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: %d" % least)
    print("a matching attaining it: {%s}" % ", ".join("%s-%s" % e for e in best))
    print("every matching leaves some agent in at least two blocking pairs: %s" % ("YES" if least >= 2 else "NO"))
    print()
    return least


def main():
    args = sys.argv[1:]
    show_all = False
    if args and args[0] == "--list":
        show_all = True
        args = args[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    for path in args:
        analyse(path, show_all)


if __name__ == "__main__":
    main()
