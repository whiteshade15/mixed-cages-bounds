"""Build the (2z-3, z, 4)-graphs of order 8z-6 and check them. Standard library only."""
from collections import deque


def graph(r, z):
    m = r + 2 * z                       # x_i is vertex i, y_i is vertex m + i
    edges = [(i, m + (i + a) % m) for i in range(m) for a in range(r)]
    arcs = [(i, m + (i + a) % m) for i in range(m) for a in range(r, r + z)]
    arcs += [(m + (i + a) % m, i) for i in range(m) for a in range(r + z, r + 2 * z)]
    return 2 * m, edges, arcs


def check(n, edges, arcs, r, z, g):
    """Assert: simple, (r,z)-regular, girth exactly g."""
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
    assert set(deg) == {r} and set(out) == {z} and set(inn) == {z}
    girth = None                        # min of 1 + dist(b, a) over steps a -> b
    for a in range(n):
        for b, is_edge in nbr[a]:
            dist, queue = {b: 0}, deque([b])
            while queue and a not in dist:
                x = queue.popleft()
                for y, _ in nbr[x]:
                    if is_edge and {x, y} == {a, b}:
                        continue        # do not go back along the same edge
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        queue.append(y)
            if a in dist and (girth is None or dist[a] + 1 < girth):
                girth = dist[a] + 1
    assert girth == g, girth


if __name__ == "__main__":
    for z in range(3, 13):
        r = 2 * z - 3
        n, edges, arcs = graph(r, z)
        assert n == 8 * z - 6
        check(n, edges, arcs, r, z, 4)
        print("(%d,%d,4)-graph of order %d: ok" % (r, z, n))
