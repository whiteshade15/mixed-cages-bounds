# An exact value for mixed cages of girth 4

Author: Cyrus White (whiteshade15). 29 December 2026.

**How this was made.** The observation, the proof and the program were produced with Claude (Anthropic), an AI system. The proof was re-read by separate AI sessions. No human expert has reviewed it yet. Corrections are welcome: please open an issue.

Definitions are those of the [README](README.md): n(r,z,g) is the smallest order of a mixed graph of girth g in which every vertex has r edges, z outgoing arcs and z incoming arcs.

## Statement

**Proposition. For every z ≥ 3, n(2z−3, z, 4) = 8z − 6.**

This is a short consequence of two known results and a parity remark. The two known results are:

- **Upper bound** (Jajcayová and Jajcay [1] for r ≥ 2; De la Cruz and Pizaña [2, Theorem 2.2], with an explicit construction, for all r ≥ 1): n(r,z,4) ≤ 2r + 4z for r, z ≥ 1.
- **Lower bound** (De la Cruz and Pizaña [2, Theorem 6.3]): n(r,z,4) ≥ 3r + 2z + 2 for 1 ≤ r ≤ 2z − 2 and (r,z) ≠ (1,2).

The same theorem of [2] gives n(r,z,4) = 2r + 4z for all r ≥ 2z − 2. The proposition adds the next diagonal, r = 2z − 3.

## Proof

*Parity.* The edges of an (r,z,4)-graph of order n form an r-regular graph, so rn is even. If r is odd, n is even.

*Lower bound.* Let r = 2z − 3 with z ≥ 3. Then 3 ≤ r ≤ 2z − 2, so [2, Theorem 6.3] gives n ≥ 3(2z−3) + 2z + 2 = 8z − 7. This number is odd. Since r is odd, n is even, so n ≥ 8z − 6.

*Upper bound.* 2r + 4z = 2(2z−3) + 4z = 8z − 6. For completeness, here is the graph of [2]. Put m = r + 2z = 4z − 3. The vertices are x_i and y_i for i in Z_m. For each i, and with indices modulo m:

- edges x_i — y_{i+a} for 0 ≤ a < r;
- arcs x_i → y_{i+a} for r ≤ a < r + z;
- arcs y_{i+a} → x_i for r + z ≤ a < r + 2z.

Each pair (x_i, y_j) is joined exactly once, so there are no 2-cycles and the degrees are as required. The graph is bipartite, so it has no cycle of length 3. Since r ≥ 3, the edges x_0 — y_1 — x_1 — y_2 — x_0 form a 4-cycle. So the girth is 4 and the order is 2m = 8z − 6. ∎

**Remark.** The parity step applies to every odd r. For odd r ≤ 2z − 3 with (r,z) ≠ (1,2), the bound 3r + 2z + 2 is odd, so n(r,z,4) ≥ 3r + 2z + 3. The excluded case is a real exception: n(1,2,4) = 8 [2], while 3r + 2z + 3 = 10.

## Values

The two middle columns are the lower bounds of [2]: its computer results (Table 4) and its Theorem 6.3. The upper bound 2r + 4z equals the last column.

| (r,z) | Table 4 of [2] | Theorem 6.3 of [2] | n(r,z,4) |
|---|---|---|---|
| (3,3) | 18, exact | ≥ 17 | 18 (already in [2]) |
| (5,4) | ≥ 24 | ≥ 25 | **26** |
| (7,5) | ≥ 32 | ≥ 33 | **34** |
| (9,6) | ≥ 38 | ≥ 41 | **42** |
| (11,7) | ≥ 44 | ≥ 49 | **50** |

## What was checked

`python3 verify_girth4.py` (standard library only) builds the graph above for 3 ≤ z ≤ 12. It checks the order, the degrees, the absence of multiple edges and 2-cycles, and the exact girth. The program checks the upper bound only. The lower bound rests on Theorem 6.3 of [2], an arXiv preprint. An AI session re-read its proof line by line for r = 2z − 3 and found no gap.

## Prior work

The authors of [2] note that n(3,3,4) = 18 attains 2r + 4z although their theorem does not cover it. I did not find the statement for general z in [1], in [2], in the other papers listed in the README, or in web searches made on 25 December 2026. Since it follows in a few lines from [2], others may have noticed it. Pointers are welcome.

1. T. B. Jajcayová, R. Jajcay, *Totally regular mixed graphs constructed from the CD(n,q) graphs of Lazebnik, Ustimenko and Woldar*, Art Discrete Appl. Math. 8 (2025) #P3.03, [doi:10.26493/2590-9770.1758.c16](https://doi.org/10.26493/2590-9770.1758.c16).
2. C. De la Cruz, M. Pizaña, *New mixed cages, bounds and computational results*, [arXiv:2610.14110](https://arxiv.org/abs/2610.14110) (2026).
