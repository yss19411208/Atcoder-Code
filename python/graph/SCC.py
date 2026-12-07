def scc(g):
    n = len(g)
    rg = [[] for _ in range(n)]
    for v in range(n):
        for u in g[v]:
            rg[u].append(v)
    seen = [False] * n
    order = []
    for s in range(n):
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, 0)]
        while stack:
            v, i = stack.pop()
            if i < len(g[v]):
                stack.append((v, i + 1))
                u = g[v][i]
                if not seen[u]:
                    seen[u] = True
                    stack.append((u, 0))
            else:
                order.append(v)
    comp = [-1] * n
    groups = []
    for s in reversed(order):
        if comp[s] != -1:
            continue
        comp[s] = len(groups)
        group = [s]
        for v in group:
            for u in rg[v]:
                if comp[u] == -1:
                    comp[u] = len(groups)
                    group.append(u)
        groups.append(group)
    return groups, comp

# ===== 強連結成分分解（SCC） =====
# 有向グラフを「互いに行き来できる頂点のグループ」に分ける  O(V + E)
# g[u].append(v)               有向辺 u -> v
# groups, comp = scc(g)
#   groups                     強連結成分のリスト（トポロジカル順: 前の成分から後の成分へしか辺がない）
#   comp[v]                    v が属する成分の番号（groups の添字）
# 例: ABC 245 F - Endless Walk（サイズ 2 以上の成分に到達できる頂点を数える）
