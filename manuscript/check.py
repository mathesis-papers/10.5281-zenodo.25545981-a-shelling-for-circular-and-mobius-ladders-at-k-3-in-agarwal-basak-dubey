"""Exhaustive ridge test for circular and Möbius ladders, 5 <= n <= 12, and the Möbius ladder at n = 4."""
from itertools import combinations


def check(n, t):
    vertices = [(i, 0) for i in range(n)] + [(i, 1) for i in reversed(range(n))]
    rank = {v: i for i, v in enumerate(vertices)}
    adj = {v: set() for v in vertices}
    for v in vertices:
        i, r = v
        for z in [(i, 1-r), ((i+1) % n, r ^ (t if i == n-1 else 0))]:
            adj[v].add(z)
            adj[z].add(v)

    def disconnected(triple):
        seen = set()
        stack = [triple[0]]
        while stack:
            v = stack.pop()
            seen.add(v)
            stack.extend((adj[v].intersection(triple)) - seen)
        return len(seen) < 3

    def key(triple):
        u, x, y = triple

        def priority(v):
            special = u == (1, 0) and v == (n-1, t)
            return (-1 if special else int(v in adj[u]), rank[v])

        return (set(triple) == adj[(0, 0)], rank[u], sorted(map(priority, [x, y])))

    triples = sorted(filter(disconnected, combinations(vertices, 3)), key=key)
    universe = (1 << (2*n)) - 1
    facets = [universe ^ sum(1 << rank[v] for v in s) for s in triples]
    if not facets or len(set(facets)) != len(facets):
        raise ValueError("Expected distinct facets")
    for j, later in enumerate(facets):
        if bin(later).count("1") != 2*n-3:
            raise ValueError("Wrong facet size")
        # Each bit marks a vertex whose deletion gives a ridge in an earlier facet.
        removals = 0
        for earlier in facets[:j]:
            difference = later & ~earlier
            if difference and not difference & (difference - 1):
                removals |= difference
        for i, earlier in enumerate(facets[:j]):
            if not removals & ~earlier:
                raise ValueError((n, t, i, j))
    return len(facets), len(facets)*(len(facets)-1)//2


if __name__ == "__main__":
    print("n t facets pairs")
    size, total = check(4, 1)
    print(4, 1, size, total)
    for n in range(5, 13):
        for t in (0, 1):
            size, count = check(n, t)
            print(n, t, size, count)
            total += count
    print("All", total, "facet pairs satisfy ridge exchange.")

