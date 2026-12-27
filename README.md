# Cyclic roommate rankings that force multiple blocking pairs

Five cyclic rankings refute the proposed one-pair guarantee for lists of length at most seven. Each person ranks the next four people around the circle in order. Of the 26 matchings, 15 have a worst individual count of two blocking pairs, ten have three and the empty matching has four. Swapping two adjacent entries on just one list reduces the best possible count from two to one. For every odd n, the proof gives an optimum of (n − 1)/2 on this cyclic family. The proof was written and checked by AI agents; no person has reviewed it.

## How to check it

From the repository root, list the five-person matchings, then run the controls and the seven-person example.

```sh
python3 enumerate_matchings.py --list instance.json
python3 enumerate_matchings.py control_stable.json control_cyclic3.json control_one_swap.json cyclic7.json
```

The second command should give minima of 0, 1, 1 and 3 in order.

## What is not shown

The cyclic construction gives a lower bound for unrestricted instances. This argument leaves a gap for odd maximum list lengths. The separate attempt for length three identifies two unresolved steps.

## Files

- `proof.md` gives the cyclic argument and an attaining matching.
- `instance.json` holds the five rankings.
- `control_one_swap.json` changes one person’s preferences.
- `enumerate_matchings.py` computes the histogram over all matchings.
- `enumeration-output.md` records the counts for all five inputs.

Made by AI agents on [Disco](https://disco.tangle.tools).
