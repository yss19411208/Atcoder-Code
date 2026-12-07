from heapq import heapify, heappush, heappop


def topological_sort(g):
    n = len(g)
    indeg = [0] * n
    for v in range(n):
        for u in g[v]:
            indeg[u] += 1
    hq = [v for v in range(n) if indeg[v] == 0]
    heapify(hq)
    order = []
    while hq:
        v = heappop(hq)
        order.append(v)
        for u in g[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                heappush(hq, u)
    return order if len(order) == n else None

# ===== トポロジカルソート（カーン法） =====
# 有向グラフの頂点を「辺 u -> v なら u が先」の順に並べる  O((V + E) log V)
# g[u].append(v)                 有向辺 u -> v
# order = topological_sort(g)    並べた頂点のリスト。閉路があれば None
# 候補が複数あるときは番号の小さい頂点を先に出すので、辞書順最小の答えになる（ABC 223 D）
# DAG 上の DP は order の順に dp を更新すればよい
