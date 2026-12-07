import random
from itertools import permutations

from helper import load

bfs = load("graph/BFS.py").bfs
grid_bfs = load("graph/GridBFS.py").grid_bfs
zero_one_bfs = load("graph/ZeroOneBFS.py").zero_one_bfs
dij = load("graph/Dijkstra.py")
bellman_ford = load("graph/BellmanFord.py").bellman_ford
warshall_floyd = load("graph/WarshallFloyd.py").warshall_floyd
topological_sort = load("graph/TopologicalSort.py").topological_sort
kruskal = load("graph/Kruskal.py").kruskal
tree_order = load("graph/TreeOrder.py").tree_order
tree_diameter = load("graph/TreeDiameter.py").tree_diameter
LCA = load("graph/LCA.py").LCA
scc = load("graph/SCC.py").scc
MaxFlow = load("graph/MaxFlow.py").MaxFlow

INF = 1 << 60


def random_edges(rng, n, m, lo, hi):
    return [(rng.randrange(n), rng.randrange(n), rng.randint(lo, hi)) for _ in range(m)]


def floyd(n, edges, directed):
    return warshall_floyd(n, edges, directed)


def random_tree(rng, n):
    g = [[] for _ in range(n)]
    for v in range(1, n):
        p = rng.randrange(v)
        g[p].append(v)
        g[v].append(p)
    return g


def test_shortest_paths():
    rng = random.Random(1)
    for _ in range(60):
        n = rng.randint(1, 12)
        edges = random_edges(rng, n, rng.randint(0, 30), 0, 9)
        g = [[] for _ in range(n)]
        g01 = [[] for _ in range(n)]
        gu = [[] for _ in range(n)]
        for u, v, c in edges:
            g[u].append((v, c))
            g01[u].append((v, c % 2))
            gu[u].append(v)
        d = floyd(n, edges, True)
        d01 = floyd(n, [(u, v, c % 2) for u, v, c in edges], True)
        du = floyd(n, [(u, v, 1) for u, v, c in edges], True)
        s = rng.randrange(n)
        dist, prev = dij.dijkstra(g, s)
        assert dist == [x if x < INF else INF for x in d[s]]
        for t in range(n):
            if dist[t] < INF:
                path = dij.restore_path(prev, t)
                assert path[0] == s and path[-1] == t
                assert sum(min(c for w, c in g[a] if w == b) for a, b in zip(path, path[1:])) == dist[t]
        assert zero_one_bfs(g01, s) == [x if x < INF else INF for x in d01[s]]
        assert bfs(gu, s) == [x if x < INF else -1 for x in du[s]]
        bf = bellman_ford(n, edges, s)
        assert bf == [x if x < INF else float("inf") for x in d[s]]


def test_bellman_ford_negative():
    rng = random.Random(2)
    for _ in range(100):
        n = rng.randint(1, 7)
        edges = random_edges(rng, n, rng.randint(0, 12), -5, 9)
        s = rng.randrange(n)
        bf = bellman_ford(n, edges, s)
        d = floyd(n, edges, True)
        for t in range(n):
            if d[s][t] >= INF // 2:
                assert bf[t] == float("inf")
                continue
            neg = any(d[s][k] < INF // 2 and d[k][k] < 0 and d[k][t] < INF // 2 for k in range(n))
            if neg:
                assert bf[t] == -float("inf")
            else:
                assert bf[t] == d[s][t]


def test_grid_bfs():
    grid = ["..#.", ".##.", "....", "#..#"]
    d = grid_bfs(grid, 0, 0)
    assert d[0][3] == 7
    assert d[0][2] == -1
    assert d[3][2] == 5


def test_topological_sort():
    rng = random.Random(3)
    for _ in range(100):
        n = rng.randint(1, 7)
        g = [[] for _ in range(n)]
        for _ in range(rng.randint(0, 10)):
            g[rng.randrange(n)].append(rng.randrange(n))
        order = topological_sort(g)
        valid = [p for p in permutations(range(n)) if all(p.index(u) < p.index(v) for u in range(n) for v in g[u])]
        if valid:
            assert order == list(min(valid))
        else:
            assert order is None


def test_kruskal():
    rng = random.Random(4)
    for _ in range(60):
        n = rng.randint(1, 6)
        edges = random_edges(rng, n, rng.randint(0, 9), 1, 9)
        total, used = kruskal(n, edges)
        best = None
        for mask in range(1 << len(edges)):
            chosen = [edges[i] for i in range(len(edges)) if mask >> i & 1]
            if len(chosen) != n - 1:
                continue
            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    x = parent[x]
                return x

            ok = True
            for u, v, _ in chosen:
                a, b = find(u), find(v)
                if a == b:
                    ok = False
                    break
                parent[a] = b
            if ok:
                cost = sum(c for _, _, c in chosen)
                best = cost if best is None else min(best, cost)
        if best is None:
            assert len(used) != n - 1
        else:
            assert len(used) == n - 1 and total == best


def test_trees():
    rng = random.Random(5)
    for _ in range(40):
        n = rng.randint(1, 40)
        g = random_tree(rng, n)
        edges = [(u, v, 1) for u in range(n) for v in g[u]]
        d = floyd(n, edges, False)
        root = rng.randrange(n)
        order, parent, depth = tree_order(g, root)
        assert sorted(order) == list(range(n)) and order[0] == root
        assert depth == d[root]
        for v in order[1:]:
            assert d[root][parent[v]] + 1 == d[root][v]
        diam, path = tree_diameter(g)
        assert diam == max(max(row) for row in d)
        assert len(path) == diam + 1 and d[path[0]][path[-1]] == diam
        lca = LCA(g, root)
        for _ in range(30):
            u, v = rng.randrange(n), rng.randrange(n)
            assert lca.dist(u, v) == d[u][v]
            w = lca.lca(u, v)
            assert d[root][w] + d[w][u] == d[root][u] and d[root][w] + d[w][v] == d[root][v]
            assert d[w][u] + d[w][v] == d[u][v]


def test_scc():
    rng = random.Random(6)
    for _ in range(80):
        n = rng.randint(1, 10)
        g = [[] for _ in range(n)]
        edges = []
        for _ in range(rng.randint(0, 20)):
            u, v = rng.randrange(n), rng.randrange(n)
            g[u].append(v)
            edges.append((u, v, 1))
        d = floyd(n, edges, True)
        groups, comp = scc(g)
        for u in range(n):
            for v in range(n):
                same = d[u][v] < INF and d[v][u] < INF
                assert (comp[u] == comp[v]) == same
        for u in range(n):
            for v in g[u]:
                assert comp[u] <= comp[v]
        assert sorted(x for grp in groups for x in grp) == list(range(n))


def test_max_flow():
    rng = random.Random(7)
    for _ in range(80):
        n = rng.randint(2, 7)
        edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 9)) for _ in range(rng.randint(0, 14))]
        mf = MaxFlow(n)
        for u, v, c in edges:
            mf.add_edge(u, v, c)
        f = mf.flow(0, n - 1)
        best = None
        for mask in range(1 << n):
            if not mask & 1 or mask >> (n - 1) & 1:
                continue
            cut = sum(c for u, v, c in edges if mask >> u & 1 and not mask >> v & 1)
            best = cut if best is None else min(best, cut)
        assert f == best
        side = mf.min_cut(0)
        assert side[0] and not side[n - 1]
        assert sum(c for u, v, c in edges if side[u] and not side[v]) == f
