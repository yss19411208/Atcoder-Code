from collections import deque


class MaxFlow:
    def __init__(self, n):
        self.n = n
        self.g = [[] for _ in range(n)]

    def add_edge(self, u, v, cap):
        fwd = [v, cap, None]
        bwd = [u, 0, fwd]
        fwd[2] = bwd
        self.g[u].append(fwd)
        self.g[v].append(bwd)

    def _bfs(self, s, t):
        self.level = [-1] * self.n
        self.level[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for u, cap, _ in self.g[v]:
                if cap and self.level[u] < 0:
                    self.level[u] = self.level[v] + 1
                    q.append(u)
        return self.level[t] >= 0

    def _dfs(self, s, t, up):
        g = self.g
        level = self.level
        it = self.it
        stack = [s]
        path = []
        while stack:
            v = stack[-1]
            if v == t:
                f = up
                for e in path:
                    if e[1] < f:
                        f = e[1]
                for e in path:
                    e[1] -= f
                    e[2][1] += f
                return f
            while it[v] < len(g[v]):
                e = g[v][it[v]]
                if e[1] and level[v] + 1 == level[e[0]]:
                    stack.append(e[0])
                    path.append(e)
                    break
                it[v] += 1
            else:
                stack.pop()
                if path:
                    path.pop()
                    it[stack[-1]] += 1
        return 0

    def flow(self, s, t, limit=1 << 60):
        res = 0
        while res < limit and self._bfs(s, t):
            self.it = [0] * self.n
            while res < limit:
                f = self._dfs(s, t, limit - res)
                if not f:
                    break
                res += f
        return res

    def min_cut(self, s):
        seen = [False] * self.n
        seen[s] = True
        q = deque([s])
        while q:
            v = q.popleft()
            for u, cap, _ in self.g[v]:
                if cap and not seen[u]:
                    seen[u] = True
                    q.append(u)
        return seen

# ===== 最大流（Dinic 法） =====
# s から t へ流せる最大の量を求める。最小カット・二部マッチングにも使える
# mf = MaxFlow(n)
# mf.add_edge(u, v, cap)       容量 cap の有向辺 u -> v（無向なら逆向きも追加）
# mf.flow(s, t)                最大流量（= 最小カットの容量）
# mf.min_cut(s)                flow の後に呼ぶ。s 側に残る頂点なら True
# 二部マッチング: 始点 -> 左側(容量1) -> 右側(容量1) -> 終点(容量1) として flow
# 計算量は O(V^2 E) だが実際はかなり速い
