def bellman_ford(n, edges, s):
    INF = float("inf")
    dist = [INF] * n
    dist[s] = 0
    for _ in range(n - 1):
        updated = False
        for u, v, c in edges:
            if dist[u] != INF and dist[u] + c < dist[v]:
                dist[v] = dist[u] + c
                updated = True
        if not updated:
            return dist
    for _ in range(n):
        updated = False
        for u, v, c in edges:
            if dist[u] != INF and dist[u] + c < dist[v]:
                dist[v] = -INF
                updated = True
        if not updated:
            break
    return dist

# ===== ベルマンフォード法（負の辺がある最短経路・負閉路検出） =====
# 負の重みの辺があっても最短距離を求められる  O(VE)
# edges = [(u, v, cost), ...]    有向辺 u -> v（無向なら両向きを入れる）
# dist = bellman_ford(n, edges, s)
#   dist[v] == float("inf")      到達できない
#   dist[v] == -float("inf")     負閉路を通っていくらでも小さくできる
# 例: ABC 061 D - Score Attack（重みを -1 倍して最長路にする）
