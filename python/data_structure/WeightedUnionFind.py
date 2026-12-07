class WeightedUnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.sz = [1] * n
        self.weight = [0] * n

    def find(self, x):
        path = []
        while self.parent[x] != x:
            path.append(x)
            x = self.parent[x]
        for v in reversed(path):
            p = self.parent[v]
            if p != x:
                self.weight[v] += self.weight[p]
            self.parent[v] = x
        return x

    def potential(self, x):
        self.find(x)
        return self.weight[x]

    def union(self, x, y, w):
        rx = self.find(x)
        ry = self.find(y)
        w += self.weight[x] - self.weight[y]
        if rx == ry:
            return w == 0
        if self.sz[rx] < self.sz[ry]:
            rx, ry, w = ry, rx, -w
        self.parent[ry] = rx
        self.weight[ry] = w
        self.sz[rx] += self.sz[ry]
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def diff(self, x, y):
        return self.potential(y) - self.potential(x)

    def size(self, x):
        return self.sz[self.find(x)]

# ===== 重み付き Union-Find（ポテンシャル付き） =====
# 「y は x より w 大きい」という情報を積み重ね、矛盾の判定や差の取得を行う
# uf = WeightedUnionFind(n)
# uf.union(x, y, w)        weight(y) - weight(x) = w を追加。既存の情報と矛盾したら False
# uf.same(x, y)            同じグループなら True
# uf.diff(x, y)            weight(y) - weight(x)（same(x, y) のときだけ意味がある）
# uf.size(x)               x を含むグループの要素数
# 計算量はほぼ O(1)。例: ABC 087 D - People on a Line
