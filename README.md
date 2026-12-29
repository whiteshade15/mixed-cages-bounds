# Two upper bounds for mixed cages with two edges per vertex

Author: Cyrus White (whiteshade15). 25 December 2026.

**How this was made.** The constructions, the proofs and the program were produced with Claude (Anthropic), an AI system. The proofs were re-read by a second AI session. No human expert has reviewed them yet. Corrections are welcome: please open an issue.

## Setting

A mixed graph has edges and arcs, no loops, and at most one edge or arc between two vertices. It is an (r,z,g)-graph if every vertex has r edges, z outgoing arcs and z incoming arcs, and the shortest cycle (arcs followed in their direction) has length g. Let n(r,z,g) be the smallest order of such a graph.

For r = 2, the best general upper bounds I found in the literature are due to G. Exoo [1]:

- Theorem 5: n(2,z,g) ≤ g² for z ≤ g.
- Theorem 6: n(2,z,g) ≤ g² − g for g even and z ≤ g/2; n(2,z,g) ≤ g² − 1 for g odd and z ≤ (g+1)/2.
- Theorem 7: n(2,2,g) ≤ ⌈g/2⌉·⌊3g/2⌋, which is (3g² + 2g − 1)/4 for g odd.

The constructions below build on his: cycles of edges, joined cyclically by arcs.

## Theorem A

**For k ≥ 2 and g = 2k+1, n(2,2,g) ≤ 3k² + 3k + 1 = (3g² + 1)/4.**

*Graph.* Vertices Z_n with n = 3k²+3k+1; edges x — x+1; arcs x → x+3k+1 and x → x+3k+2.

*Proof.* Take a cycle with m arcs, t of them of the second type, and e edges whose signed sum is i, so |i| ≤ e and 0 ≤ t ≤ m. Then (3k+1)m + t + i ≡ 0 (mod n). Suppose m + e ≤ 2k.

If m = 0, the cycle is the n-cycle of edges, and n > 2k. Contradiction.

If m ≥ 1, put j = t + i. Then −(2k−m) ≤ j ≤ m + (2k−m) = 2k. The sum S = (3k+1)m + j satisfies S ≥ (3k+1)m − 2k + m ≥ k+2 > 0 and S ≤ (3k+1)2k + 2k = 6k²+4k < 2n. So S = n = (3k+1)k + (2k+1), that is, j = 2k+1 − (3k+1)(m−k).

- If m ≤ k, then j ≥ 2k+1 > 2k. Contradiction.
- If m = k+1+u with u ≥ 0, then j = −k − (3k+1)u, but j ≥ m − 2k = −k+1+u. Contradiction.

So every cycle has length at least 2k+1. The argument uses only that vertices are distinct and that an edge is not immediately retraced, so it also excludes 2-cycles. Finally (3k+1)(k+1) − k = n, so k+1 arcs of the first type and k edges give a closed walk of length 2k+1. It contains a cycle, which must have length 2k+1. ∎

## Theorem B

**Let g ≥ 4, M ≥ 2, k ≥ 1 and s = ⌊M/2⌋, with Mk ≥ g and 2(g−s) ≥ g. For 1 ≤ z ≤ k, n(2,z,g) ≤ (g−s)·M·k.**

*Graph.* Put p = g−s and q = Mk. Vertices (i,j) with 0 ≤ i < p and j in Z_q. Edges (i,j) — (i,j+1). For 0 ≤ t < z, arcs (i,j) → (i+1, j+tM) when i < p−1, and (p−1,j) → (0, j+tM+s).

*Proof.* The degrees are clear, since the z translations are distinct. A cycle without arcs has length q ≥ g. Otherwise the number of arcs is a positive multiple of p, because each arc moves to the next layer and edges stay in their layer. If it is at least 2p, the length is at least 2p ≥ g. If it is p, the arcs move the second coordinate by s modulo M in total. The signed sum i of the edges then satisfies i ≡ −s (mod M), so |i| ≥ min(s, M−s) = s. There are at least s edges, and the length is at least p + s = g. Equality holds with t = 0 throughout and s edges. ∎

**Corollary.** If 2z divides g, then n(2,z,g) ≤ (1 − 1/(2z))g² (take k = z and M = g/z). For z = 2 this is Exoo's constant 3/4. For every fixed z ≥ 3 the constant is below 1.

## Values

"Formula" is the best of Exoo's three theorems. "Lower bound" is from the computer tables of De la Cruz and Pizaña [2]. In those tables, and in Exoo's, I found no explicit graph for these parameters.

| (r,z,g) | Formula [1] | Lower bound [2] | Here |
|---|---|---|---|
| (2,2,7) | 40 | 33 | **37** (A) |
| (2,2,9) | 65 | 51 | **61** (A) |
| (2,2,11) | 96 | not in the tables | **91** (A) |
| (2,2,13) | 133 | not in the tables | **127** (A) |
| (2,3,9) | 80 | 49 | **72** (B, M=3, k=3) |
| (2,3,11) | 120 | not in the tables | **108** (B, M=4, k=3) |
| (2,3,12) | 132 | not in the tables | **120** (B, M=4, k=3) |
| (2,3,13) | 168 | not in the tables | **165** (B, M=5, k=3) |
| (2,3,14) | 182 | not in the tables | **180** (B, M=5, k=3) |
| (2,3,15) | 224 | not in the tables | **195** (B, M=5, k=3) |
| (2,4,15) | 224 | not in the tables | **208** (B, M=4, k=4) |
| (2,5,15) | 224 | not in the tables | **210** (B, M=3, k=5) |
| (2,3,24) | 552 | not in the tables | **480** (B, M=8, k=3) |

Not new: n(2,2,5) = 19 was known, and Theorem A recovers it. None of the new values is claimed to be optimal.

## Check

`python3 verify.py` (standard library only) builds the graphs of both theorems, including every row of the table. For each one it checks the order, the degrees, the absence of multiple edges and 2-cycles, and the exact girth by breadth-first search.

## Girth 4

A separate note, [GIRTH4.md](GIRTH4.md), gives an exact value: n(2z−3, z, 4) = 8z − 6 for every z ≥ 3. It is a short consequence of results in [2] and [6] and a parity remark; the lower bound relies on [2], an arXiv preprint. Its program is `verify_girth4.py`.

## Prior work

I looked for these two bounds in the literature and in web searches, and did not find them. I read the theorems of [1] and [3], the tables of [2], the full text of [4] and [6], and about three quarters of [7]. For [5], I relied on the summary in [2]. Pointers to earlier results are welcome.

1. G. Exoo, *On Mixed Cages*, Discrete Math. Theor. Comput. Sci. 25:2 (2023), [arXiv:2207.05904](https://arxiv.org/abs/2207.05904).
2. C. De la Cruz, M. Pizaña, *New mixed cages, bounds and computational results*, [arXiv:2610.14110](https://arxiv.org/abs/2610.14110) (2026).
3. G. Araujo-Pardo, C. De la Cruz, D. González-Moreno, *Mixed cages: monotonicity, connectivity and upper bounds*, Discrete Math. 345 (2022) 112792, [arXiv:2009.13709](https://arxiv.org/abs/2009.13709).
4. G. Araujo-Pardo, L. M. Mendoza-Cadena, *A note on mixed cages of girth 5*, [arXiv:2503.17152](https://arxiv.org/abs/2503.17152); *On mixed cages of girth 6*, [arXiv:2401.14768](https://arxiv.org/abs/2401.14768); *New upper bounds on the order of mixed cages of girth 6*, [arXiv:2506.20003](https://arxiv.org/abs/2506.20003).
5. G. Araujo-Pardo, C. Hernández-Cruz, J. J. Montellano-Ballesteros, *Mixed cages*, Graphs Combin. 35 (2019) 989–999, [arXiv:1702.07255](https://arxiv.org/abs/1702.07255).
6. T. B. Jajcayová, R. Jajcay, *Totally regular mixed graphs constructed from the CD(n,q) graphs of Lazebnik, Ustimenko and Woldar*, Art Discrete Appl. Math. 8 (2025) #P3.03, [doi:10.26493/2590-9770.1758.c16](https://doi.org/10.26493/2590-9770.1758.c16).
7. T. B. Jajcayová, R. Jajcay, G. Kiss, I. Porupsánszki, *Extremal totally regular mixed graphs and partially oriented incidence graphs of projective and biaffine planes*, Ann. Comb. (2025), [doi:10.1007/s00026-025-00788-5](https://doi.org/10.1007/s00026-025-00788-5).
