from collections import deque


def tree_diameter(g):
    def far(s):
        dist = [-1] * len(g)
        prev = [-1] * len(g)
        dist[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for u in g[v]:
                if dist[u] == -1:
                    dist[u] = dist[v] + 1
                    prev[u] = v
                    q.append(u)
        t = max(range(len(g)), key=lambda v: dist[v])
        return t, dist[t], prev

    a = far(0)[0]
    b, d, prev = far(a)
    path = [b]
    while path[-1] != a:
        path.append(prev[path[-1]])
    return d, path

# ===== 木の直径 =====
# 木の中で最も遠い 2 頂点間の距離（辺の本数）とその経路を求める  O(N)
# g[a].append(b); g[b].append(a)
# d, path = tree_diameter(g)    d = 直径, path = 直径の端から端までの頂点列
# BFS を 2 回: 適当な頂点から最も遠い頂点 a、a から最も遠い頂点 b を取ると a-b が直径
