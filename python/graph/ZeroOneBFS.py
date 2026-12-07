from collections import deque


def zero_one_bfs(g, s):
    INF = 1 << 60
    dist = [INF] * len(g)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        d = dist[v]
        for u, c in g[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                if c == 0:
                    q.appendleft(u)
                else:
                    q.append(u)
    return dist

# ===== 0-1 BFS（重みが 0 か 1 の最短距離） =====
# 辺の重みが 0 か 1 だけのグラフの最短距離を O(V + E) で求める（ダイクストラより速い）
# g[v] = [(to, cost), ...]  cost は 0 か 1
# dist = zero_one_bfs(g, s)    到達できない頂点は 1 << 60
# 例: グリッドで「壁を壊すとコスト 1」の最短コスト（ABC 213 E など）
