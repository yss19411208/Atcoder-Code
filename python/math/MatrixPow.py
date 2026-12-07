def mat_mul(a, b, mod):
    n = len(a)
    m = len(b[0])
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(a[i], bt[j])) % mod for j in range(m)] for i in range(n)]


def mat_pow(a, k, mod):
    n = len(a)
    res = [[int(i == j) for j in range(n)] for i in range(n)]
    while k:
        if k & 1:
            res = mat_mul(res, a, mod)
        a = mat_mul(a, a, mod)
        k >>= 1
    return res

# ===== 行列累乗（線形漸化式の高速計算） =====
# 行列の k 乗を O(n^3 log k) で求める。漸化式の第 k 項を k が 10^18 でも計算できる
# mat_mul(A, B, mod)       行列の積 A*B
# mat_pow(A, k, mod)       A^k（k = 0 なら単位行列）
# 例: フィボナッチ数 F(k)
#   mat_pow([[1, 1], [1, 0]], k, mod)[0][1]
# ベクトル v に掛けるときは mat_mul(A, [[x] for x in v], mod)
