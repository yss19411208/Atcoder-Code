class UnionFind:
    def __init__(self, n):
        self.n = n
        self.parent = [-1] * n
        self.group_count = n

    def find(self, x):
        root = x
        while self.parent[root] >= 0:
            root = self.parent[root]
        while self.parent[x] >= 0:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        if x == y:
            return False
        if self.parent[x] > self.parent[y]:
            x, y = y, x
        self.parent[x] += self.parent[y]
        self.parent[y] = x
        self.group_count -= 1
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def size(self, x):
        return -self.parent[self.find(x)]

    def groups(self):
        res = {}
        for i in range(self.n):
            res.setdefault(self.find(i), []).append(i)
        return list(res.values())

# ===== Union-Find（素集合データ構造） =====
# グループの合体と「同じグループか」の判定をほぼ O(1) で行う。頂点は 0 始まり
# uf = UnionFind(n)        n 頂点で初期化（全部バラバラ）
# uf.union(x, y)           x と y のグループを合体。すでに同じなら False を返す
# uf.same(x, y)            同じグループなら True
# uf.find(x)               x の根（グループの代表）
# uf.size(x)               x を含むグループの要素数
# uf.group_count           グループの個数（連結成分数）
# uf.groups()              全グループをリストで返す  O(N)
# 経路圧縮 + サイズによる併合。再帰を使わないので深い木でも落ちない
