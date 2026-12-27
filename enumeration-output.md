# Output of the exhaustive enumeration

Program: `enumerate_matchings.py`. Python 3.12.14, no third-party packages. Both blocks below are the program's unedited standard output.

## The counterexample: all 26 matchings of `instance.json`

Result: 26 matchings, least value 2. Each row gives one matching, its blocking pairs, its value, and the agents that attain the value.

```
$ python3 enumerate_matchings.py --list instance.json
instance file: instance.json
number of agents: 5
maximum list length: 4
acceptability symmetric: yes (validated)
  matching   1: {}  blocking pairs: {a1-a2, a1-a3, a1-a4, a1-a5, a2-a3, a2-a4, a2-a5, a3-a4, a3-a5, a4-a5}  value 4 (at a1,a2,a3,a4,a5)
  matching   2: {a4-a5}  blocking pairs: {a1-a2, a1-a3, a1-a5, a2-a3, a2-a5, a3-a5}  value 3 (at a1,a2,a3,a5)
  matching   3: {a3-a4}  blocking pairs: {a1-a2, a1-a4, a1-a5, a2-a4, a2-a5, a4-a5}  value 3 (at a1,a2,a4,a5)
  matching   4: {a3-a5}  blocking pairs: {a1-a2, a1-a4, a1-a5, a2-a4, a2-a5, a3-a4}  value 3 (at a1,a2,a4)
  matching   5: {a2-a3}  blocking pairs: {a1-a3, a1-a4, a1-a5, a3-a4, a3-a5, a4-a5}  value 3 (at a1,a3,a4,a5)
  matching   6: {a2-a3, a4-a5}  blocking pairs: {a1-a3, a1-a5, a3-a5}  value 2 (at a1,a3,a5)
  matching   7: {a2-a4}  blocking pairs: {a1-a3, a1-a4, a1-a5, a2-a3, a3-a5, a4-a5}  value 3 (at a1,a3,a5)
  matching   8: {a2-a4, a3-a5}  blocking pairs: {a1-a4, a1-a5}  value 2 (at a1)
  matching   9: {a2-a5}  blocking pairs: {a1-a3, a1-a4, a1-a5, a2-a3, a2-a4, a3-a4}  value 3 (at a1,a3,a4)
  matching  10: {a2-a5, a3-a4}  blocking pairs: {a1-a4, a1-a5, a2-a4}  value 2 (at a1,a4)
  matching  11: {a1-a2}  blocking pairs: {a2-a3, a2-a4, a2-a5, a3-a4, a3-a5, a4-a5}  value 3 (at a2,a3,a4,a5)
  matching  12: {a1-a2, a4-a5}  blocking pairs: {a2-a3, a2-a5, a3-a5}  value 2 (at a2,a3,a5)
  matching  13: {a1-a2, a3-a4}  blocking pairs: {a2-a4, a2-a5, a4-a5}  value 2 (at a2,a4,a5)
  matching  14: {a1-a2, a3-a5}  blocking pairs: {a2-a4, a2-a5, a3-a4}  value 2 (at a2,a4)
  matching  15: {a1-a3}  blocking pairs: {a1-a2, a2-a4, a2-a5, a3-a4, a3-a5, a4-a5}  value 3 (at a2,a4,a5)
  matching  16: {a1-a3, a4-a5}  blocking pairs: {a1-a2, a2-a5, a3-a5}  value 2 (at a2,a5)
  matching  17: {a1-a3, a2-a4}  blocking pairs: {a3-a5, a4-a5}  value 2 (at a5)
  matching  18: {a1-a3, a2-a5}  blocking pairs: {a2-a4, a3-a4}  value 2 (at a4)
  matching  19: {a1-a4}  blocking pairs: {a1-a2, a1-a3, a2-a3, a2-a5, a3-a5, a4-a5}  value 3 (at a2,a3,a5)
  matching  20: {a1-a4, a3-a5}  blocking pairs: {a1-a2, a2-a5}  value 2 (at a2)
  matching  21: {a1-a4, a2-a3}  blocking pairs: {a1-a3, a3-a5, a4-a5}  value 2 (at a3,a5)
  matching  22: {a1-a4, a2-a5}  blocking pairs: {a1-a3, a2-a3}  value 2 (at a3)
  matching  23: {a1-a5}  blocking pairs: {a1-a2, a1-a3, a1-a4, a2-a3, a2-a4, a3-a4}  value 3 (at a1,a2,a3,a4)
  matching  24: {a1-a5, a3-a4}  blocking pairs: {a1-a2, a1-a4, a2-a4}  value 2 (at a1,a2,a4)
  matching  25: {a1-a5, a2-a3}  blocking pairs: {a1-a3, a1-a4, a3-a4}  value 2 (at a1,a3,a4)
  matching  26: {a1-a5, a2-a4}  blocking pairs: {a1-a3, a1-a4, a2-a3}  value 2 (at a1,a3)
number of matchings enumerated (all matchings, including partial and empty): 26
independent count over all subsets of acceptable pairs: 26 (agrees)
histogram {value: number of matchings}: {2: 15, 3: 10, 4: 1}
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 2
a matching attaining it: {a2-a3, a4-a5}
every matching leaves some agent in at least two blocking pairs: YES

```

## Controls

`control_stable.json` has a stable matching and the program reports least value 0. `control_cyclic3.json` (three agents, cyclic lists, no stable matching) gives 1. `control_one_swap.json` (the counterexample with two neighbouring entries of one list swapped) gives 1. `cyclic7.json` (seven agents, lists of length 6) gives 3.

```
$ python3 enumerate_matchings.py control_stable.json control_cyclic3.json control_one_swap.json cyclic7.json
instance file: control_stable.json
number of agents: 6
maximum list length: 5
acceptability symmetric: yes (validated)
number of matchings enumerated (all matchings, including partial and empty): 76
independent count over all subsets of acceptable pairs: 76 (agrees)
histogram {value: number of matchings}: {0: 1, 1: 2, 2: 15, 3: 22, 4: 31, 5: 5}
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 0
a matching attaining it: {a1-a6, a2-a4, a3-a5}
every matching leaves some agent in at least two blocking pairs: NO

instance file: control_cyclic3.json
number of agents: 3
maximum list length: 2
acceptability symmetric: yes (validated)
number of matchings enumerated (all matchings, including partial and empty): 4
independent count over all subsets of acceptable pairs: 4 (agrees)
histogram {value: number of matchings}: {1: 3, 2: 1}
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 1
a matching attaining it: {a2-a3}
every matching leaves some agent in at least two blocking pairs: NO

instance file: control_one_swap.json
number of agents: 5
maximum list length: 4
acceptability symmetric: yes (validated)
number of matchings enumerated (all matchings, including partial and empty): 26
independent count over all subsets of acceptable pairs: 26 (agrees)
histogram {value: number of matchings}: {1: 1, 2: 13, 3: 10, 4: 2}
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 1
a matching attaining it: {a1-a4, a2-a5}
every matching leaves some agent in at least two blocking pairs: NO

instance file: cyclic7.json
number of agents: 7
maximum list length: 6
acceptability symmetric: yes (validated)
number of matchings enumerated (all matchings, including partial and empty): 232
independent count over all subsets of acceptable pairs: 232 (agrees)
histogram {value: number of matchings}: {3: 105, 4: 105, 5: 21, 6: 1}
LEAST VALUE over all matchings of the largest number of blocking pairs containing one agent: 3
a matching attaining it: {a2-a3, a4-a5, a6-a7}
every matching leaves some agent in at least two blocking pairs: YES

```
