def tsp(dist, start=0, cycle=True):
    n = len(dist)
    INF = 1 << 60
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1 << start][start] = 0
    for s in range(1 << n):
        row = dp[s]
        for v in range(n):
            d = row[v]
            if d == INF:
                continue
            dv = dist[v]
            for u in range(n):
                if s >> u & 1:
                    continue
                t = s | 1 << u
                if d + dv[u] < dp[t][u]:
                    dp[t][u] = d + dv[u]
    full = dp[(1 << n) - 1]
    if cycle:
        return min(full[v] + dist[v][start] for v in range(n))
    return min(full)

# ===== bit DP（巡回セールスマン問題） =====
# 「どの頂点を訪問済みか」を整数のビットで表す DP。O(2^N * N^2)、N <= 16 程度まで
# dist[i][j] = i から j へのコスト（行けないなら 1 << 60）
# tsp(dist)                    頂点 0 から全頂点を 1 回ずつ回って 0 に戻る最小コスト
# tsp(dist, start, False)      戻らなくてよい場合
# dp[集合][最後にいる頂点] の形は、順列全探索 O(N!) が間に合わないときの定番
# 例: ABC 180 E - Traveling Salesman among Aerial Cities
