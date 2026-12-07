def lcs(s, t):
    n = len(s)
    m = len(t)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(m):
            if s[i] == t[j]:
                dp[i + 1][j + 1] = dp[i][j] + 1
            else:
                dp[i + 1][j + 1] = max(dp[i][j + 1], dp[i + 1][j])
    res = []
    i, j = n, m
    while i and j:
        if s[i - 1] == t[j - 1]:
            res.append(s[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return res[::-1]


def edit_distance(s, t):
    m = len(t)
    prev = list(range(m + 1))
    for i in range(1, len(s) + 1):
        cur = [i] + [0] * m
        for j in range(1, m + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (s[i - 1] != t[j - 1]))
        prev = cur
    return prev[m]

# ===== 最長共通部分列（LCS）・編集距離 =====
# 2 つの列の比較 DP。どちらも O(|s| * |t|)
# lcs(s, t)                最長共通部分列を 1 つ（要素のリスト）で返す。文字列なら "".join(lcs(s, t))
# len(lcs(s, t))           その長さ
# edit_distance(s, t)      s を t にするのに必要な挿入・削除・置換の最小回数（レーベンシュタイン距離）
# 例: EDPC F - LCS
