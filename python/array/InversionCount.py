def inversion_count(a):
    vals = sorted(set(a))
    idx = {v: i + 1 for i, v in enumerate(vals)}
    n = len(vals)
    tree = [0] * (n + 1)
    res = 0
    for k, x in enumerate(a):
        i = idx[x]
        s = 0
        j = i
        while j > 0:
            s += tree[j]
            j -= j & -j
        res += k - s
        while i <= n:
            tree[i] += 1
            i += i & -i
    return res

# ===== 転倒数 =====
# i < j かつ a[i] > a[j] となる組の個数を O(N log N) で求める（中で座標圧縮 + BIT）
# inversion_count(a)
# 隣同士の交換で a をソートするのに必要な最小回数と等しい
# 例: ABC 190 F - Shift and Inversions
