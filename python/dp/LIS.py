from bisect import bisect_left, bisect_right


def lis_length(a, strict=True):
    find = bisect_left if strict else bisect_right
    dp = []
    for x in a:
        i = find(dp, x)
        if i == len(dp):
            dp.append(x)
        else:
            dp[i] = x
    return len(dp)


def lis(a, strict=True):
    find = bisect_left if strict else bisect_right
    dp = []
    idx = []
    prev = [-1] * len(a)
    for k, x in enumerate(a):
        i = find(dp, x)
        if i == len(dp):
            dp.append(x)
            idx.append(k)
        else:
            dp[i] = x
            idx[i] = k
        prev[k] = idx[i - 1] if i else -1
    res = []
    k = idx[-1] if idx else -1
    while k != -1:
        res.append(a[k])
        k = prev[k]
    return res[::-1]

# ===== 最長増加部分列（LIS） =====
# 配列から順番を保って取り出した増加列のうち最長のものを O(N log N) で求める
# lis_length(a)                長さ（狭義単調増加）
# lis_length(a, strict=False)  長さ（広義単調増加: 同じ値が続いてもよい）
# lis(a)                       実際の部分列を 1 つ返す
# 減少列は a を -1 倍するか逆順にして使う
