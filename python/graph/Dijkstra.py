from heapq import heappush, heappop


def dijkstra(g, s):
    INF = 1 << 60
    dist = [INF] * len(g)
    prev = [-1] * len(g)
    dist[s] = 0
    hq = [(0, s)]
    while hq:
        d, v = heappop(hq)
        if d > dist[v]:
            continue
        for u, c in g[v]:
            nd = d + c
            if nd < dist[u]:
                dist[u] = nd
                prev[u] = v
                heappush(hq, (nd, u))
    return dist, prev


def restore_path(prev, t):
    path = []
    while t != -1:
        path.append(t)
        t = prev[t]
    return path[::-1]

# ===== ダイクストラ法（重み付き単一始点最短経路） =====
# 辺の重みが 0 以上のグラフで、始点 s から各頂点への最短距離を求める  O((V + E) log V)
# g = [[] for _ in range(n)]; g[a].append((b, c)); g[b].append((a, c))   (行き先, コスト)
# dist, prev = dijkstra(g, s)    dist[v] = 最短距離。到達できなければ 1 << 60
# path = restore_path(prev, t)   s から t への最短経路の頂点列（dist[t] が 1 << 60 なら無効）
# 負の辺があるときは BellmanFord.py、重みが 0/1 だけなら ZeroOneBFS.py
