def warshall_floyd(n, edges, directed=False):
    INF = 1 << 60
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for u, v, c in edges:
        if c < d[u][v]:
            d[u][v] = c
        if not directed and c < d[v][u]:
            d[v][u] = c
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            dik = di[k]
            if dik == INF:
                continue
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return d

# ===== ワーシャルフロイド法（全点対最短経路） =====
# すべての頂点の組の最短距離を O(V^3) で求める（V <= 400 程度まで）
# edges = [(u, v, cost), ...]
# d = warshall_floyd(n, edges)                  無向グラフ
# d = warshall_floyd(n, edges, directed=True)   有向グラフ
#   d[i][j] = i から j への最短距離。到達できなければ 1 << 60 以上
#   d[i][i] < 0 となる i があれば負閉路がある
# PyPy で提出すると速い。CPython なら numpy で k ごとに np.minimum(d, d[:, k, None] + d[k]) も可
