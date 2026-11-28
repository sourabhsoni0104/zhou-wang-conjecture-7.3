# Exploration scripts (dead ends kept for the record)

These scripts are not needed for the proof. They document approaches that were tried and
found not to work, so that the reasoning in the main README can be checked.

| script | idea tried | outcome |
|---|---|---|
| `primitive.py N 3121` | Mimic Cerbai's proof for 221: remove all flat steps (`aa` → `a`). Flat steps can be inserted after any repeated entry or after position 1 without creating 3121, so `B_N(3121)` = primitive core + free insertions. | Correct, and it reproduces the counts, but the primitive cores are counted by 1, 0, 1, 2, 5, 16, 56, 221, 959, 4537, 23189, … These are not Stirling numbers, so there is no term-by-term match with Cerbai's formula. |
| `tree3121.py`, `check_tree.py` | Zhou's generating tree (`Add(x, l)` appends one entry). It gives a clean two-label rule for the 3121-avoiders: `M(o) → M(o), M(1), L(1..o)` and `L(o) → L(o), M(o+1), L(1..o)`. | The child rule is correct (`check_tree.py`: 0 mismatches), but the class is not closed under taking the parent. `Rom` merges two letters and can create a 3121. The tree therefore produces only the Catalan numbers, 42 ≠ 44 at length 6. |
| `bij.py` | The natural bijection: classical hat map inverse, then Zhou's `η`. | Does not send `Â_n(221)` to `B̂_{n+1}(3121)` (13 of 14 at n = 4). |
| `compare_stats.py`, `segstats.py` | Look for a statistic with the same distribution on both sides (maximum, number of copies of the maximum, number of 1's, last entry, number of segments). | No matching statistic found; the maximum is already distributed differently at n = 4. |

The approach that worked is to **delete all copies of the maximum letter**. By Lemma 7 and Proposition 10 of
the proof, the remaining word avoids 121, and every ascent bottom of it is a letter that
occurs exactly once. The runs of the maximum contribute a factor `t(1-t)^{-(d+1)}`. The
remaining words have a clean exponential generating function in the alphabet size, and a
formal Borel–Laplace change of variables finishes the proof (see `../../proof/proof.pdf`).
