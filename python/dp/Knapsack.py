def knapsack_01(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        for c in range(cap, w - 1, -1):
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v
    return dp[cap]


def knapsack_unbounded(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        for c in range(w, cap + 1):
            if dp[c - w] + v > dp[c]:
                dp[c] = dp[c - w] + v
    return dp[cap]


def knapsack_by_value(items, cap):
    total = sum(v for _, v in items)
    INF = 1 << 60
    dp = [INF] * (total + 1)
    dp[0] = 0
    for w, v in items:
        for s in range(total, v - 1, -1):
            if dp[s - v] + w < dp[s]:
                dp[s] = dp[s - v] + w
    return max(s for s in range(total + 1) if dp[s] <= cap)

# ===== ナップサック DP =====
# items = [(重さ, 価値), ...]、cap = 重さの上限。返り値は価値の合計の最大値
# knapsack_01(items, cap)          各品物 1 個まで            O(N * cap)
# knapsack_unbounded(items, cap)   各品物いくつでも            O(N * cap)
# knapsack_by_value(items, cap)    cap が巨大で価値の合計が小さいとき  O(N * 価値の合計)
# 例: EDPC D - Knapsack 1 / EDPC E - Knapsack 2
# 2 次元の dp[i][w] で書く方法: dp[i+1][w] = max(dp[i][w], dp[i][w - weight[i]] + value[i])
