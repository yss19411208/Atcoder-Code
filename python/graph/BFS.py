from collections import deque


def bfs(g, s):
    dist = [-1] * len(g)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for u in g[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                q.append(u)
    return dist

# ===== BFS（幅優先探索・重みなし最短距離） =====
# 辺の重みがすべて 1 のグラフで、始点 s から各頂点への最短距離を求める  O(V + E)
# g = [[] for _ in range(n)]; g[a].append(b); g[b].append(a)   隣接リスト（頂点は 0 始まり）
# dist = bfs(g, s)         dist[v] = s から v への最短距離。到達できなければ -1
# 連結判定: dist[t] != -1    連結成分数: 未訪問の頂点から bfs を繰り返す（UnionFind でも可）
