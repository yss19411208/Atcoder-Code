def compress(a):
    vals = sorted(set(a))
    idx = {v: i for i, v in enumerate(vals)}
    return [idx[x] for x in a], vals

# ===== 座標圧縮 =====
# 値の大小関係だけを保って 0, 1, 2, ... に置き換える  O(N log N)
# b, vals = compress(a)        b[i] = a[i] が小さい方から何番目か（0 始まり）, vals[b[i]] == a[i]
# 例: a = [100, 5, 100, 30] -> b = [2, 0, 2, 1], vals = [5, 30, 100]
# 値が 10^9 まであって配列の添字に使えないとき（BIT・いもす法など）に使う
