def tree_order(g, root=0):
    n = len(g)
    parent = [-1] * n
    depth = [0] * n
    order = [root]
    seen = [False] * n
    seen[root] = True
    for v in order:
        for u in g[v]:
            if not seen[u]:
                seen[u] = True
                parent[u] = v
                depth[u] = depth[v] + 1
                order.append(u)
    return order, parent, depth

# ===== 木の走査順（再帰なしの木 DP 用） =====
# 根から近い順（BFS 順）の頂点列・親・深さを求める  O(N)
# g[a].append(b); g[b].append(a)              木の隣接リスト
# order, parent, depth = tree_order(g, root)   parent[root] = -1
# 葉から根へ（部分木のサイズなど）:
#   size = [1] * n
#   for v in reversed(order):
#       if parent[v] != -1: size[parent[v]] += size[v]
# 根から葉へ（根からの距離など）: for v in order: ...
# Python の再帰は遅く深さ制限もあるので、木 DP はこの形で書くのがおすすめ
