"""Build the graphs of Theorems A and B and check them. Standard library only."""
from collections import deque


def theorem_a(k):
    n = 3 * k * k + 3 * k + 1
    edges = [(x, (x + 1) % n) for x in range(n)]
    arcs = [(x, (x + s) % n) for x in range(n) for s in (3 * k + 1, 3 * k + 2)]
    return n, edges, arcs


def theorem_b(g, M, k, z):
    s = M // 2
    p, q = g - s, M * k
    edges = [(i * q + j, i * q + (j + 1) % q) for i in range(p) for j in range(q)]
    arcs = [(i * q + j, (i + 1) % p * q + (j + t * M + (s if i == p - 1 else 0)) % q)
            for i in range(p) for j in range(q) for t in range(z)]
    return p * q, edges, arcs


def check(n, edges, arcs, z, g):
    """Assert: simple, (2,z)-regular, girth exactly g."""
    pairs = [frozenset(e) for e in edges] + [frozenset(a) for a in arcs]
    assert all(len(p) == 2 for p in pairs) and len(set(pairs)) == len(pairs)
    deg, out, inn = [0] * n, [0] * n, [0] * n
    nbr = [[] for _ in range(n)]
    for a, b in edges:
        deg[a] += 1; deg[b] += 1
        nbr[a].append((b, True)); nbr[b].append((a, True))
    for a, b in arcs:
        out[a] += 1; inn[b] += 1
        nbr[a].append((b, False))
    assert set(deg) == {2} and set(out) == {z} and set(inn) == {z}
    # girth = min over steps a->b of 1 + dist(b, a), not reusing the same edge
    girth = None
    for a in range(n):
        for b, is_edge in nbr[a]:
            dist, queue = {b: 0}, deque([b])
            while queue and a not in dist:
                x = queue.popleft()
                for y, _ in nbr[x]:
                    if is_edge and {x, y} == {a, b}:
                        continue
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        queue.append(y)
            if a in dist and (girth is None or dist[a] + 1 < girth):
                girth = dist[a] + 1
    assert girth == g, girth


TABLE_A = {7: 37, 9: 61, 11: 91, 13: 127}
TABLE_B = [(3, 9, 72, 3, 3), (3, 11, 108, 4, 3), (3, 12, 120, 4, 3), (3, 13, 165, 5, 3),
           (3, 14, 180, 5, 3), (3, 15, 195, 5, 3), (4, 15, 208, 4, 4), (5, 15, 210, 3, 5),
           (3, 24, 480, 8, 3)]

if __name__ == "__main__":
    count = 0
    for g, order in TABLE_A.items():
        n, e, a = theorem_a((g - 1) // 2)
        assert n == order
        check(n, e, a, 2, g); count += 1
    for z, g, order, M, k in TABLE_B:
        n, e, a = theorem_b(g, M, k, z)
        assert n == order
        check(n, e, a, z, g); count += 1
    print("table:", count, "graphs checked")
    for k in range(2, 11):
        check(*theorem_a(k), 2, 2 * k + 1); count += 1
    for g in range(4, 13):
        for M in range(2, g + 2):
            for k in range(1, g + 1):
                if 2 * (g - M // 2) >= g and g <= M * k <= g + M + 3:
                    for z in {1, k}:
                        check(*theorem_b(g, M, k, z), z, g); count += 1
    print("all:", count, "graphs checked, no failure")
