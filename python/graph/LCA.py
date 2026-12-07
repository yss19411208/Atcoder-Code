class LCA:
    def __init__(self, g, root=0):
        n = len(g)
        self.depth = [0] * n
        parent = [-1] * n
        order = [root]
        seen = [False] * n
        seen[root] = True
        for v in order:
            for u in g[v]:
                if not seen[u]:
                    seen[u] = True
                    parent[u] = v
                    self.depth[u] = self.depth[v] + 1
                    order.append(u)
        self.log = max(1, n.bit_length())
        self.up = [[p if p != -1 else root for p in parent]]
        for _ in range(self.log - 1):
            prev = self.up[-1]
            self.up.append([prev[prev[v]] for v in range(n)])

    def lca(self, u, v):
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        diff = self.depth[u] - self.depth[v]
        k = 0
        while diff:
            if diff & 1:
                u = self.up[k][u]
            diff >>= 1
            k += 1
        if u == v:
            return u
        for k in range(self.log - 1, -1, -1):
            if self.up[k][u] != self.up[k][v]:
                u = self.up[k][u]
                v = self.up[k][v]
        return self.up[0][u]

    def dist(self, u, v):
        return self.depth[u] + self.depth[v] - 2 * self.depth[self.lca(u, v)]

# ===== LCA（最小共通祖先・ダブリング） =====
# 木の 2 頂点の共通の祖先のうち最も深いものを O(log N) で求める（構築 O(N log N)）
# g[a].append(b); g[b].append(a)
# lca = LCA(g, root=0)
# lca.lca(u, v)            u と v の最小共通祖先
# lca.dist(u, v)           u と v の距離（辺の本数）
# lca.depth[v]             根からの深さ
# 例: ABC 014 D - 閉路（追加した辺でできる閉路の長さ = dist(u, v) + 1）
