def kruskal(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = []
    for u, v, c in sorted(edges, key=lambda e: e[2]):
        ru = find(u)
        rv = find(v)
        if ru != rv:
            parent[ru] = rv
            total += c
            used.append((u, v, c))
            if len(used) == n - 1:
                break
    return total, used

# ===== クラスカル法（最小全域木） =====
# すべての頂点をつなぐ辺の集合のうち、コストの合計が最小のものを求める  O(E log E)
# edges = [(u, v, cost), ...]
# total, used = kruskal(n, edges)    total = 最小コスト, used = 選んだ辺
# len(used) != n - 1 ならグラフが連結でない（全域木が作れない）
# 例: ABC 065 D - Built?（x 座標順・y 座標順で隣り合う点だけを辺の候補にする）
