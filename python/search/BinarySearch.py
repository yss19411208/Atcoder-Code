def binary_search(ok, ng, is_ok):
    while abs(ok - ng) > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    return ok


def binary_search_float(ok, ng, is_ok, iterations=100):
    for _ in range(iterations):
        mid = (ok + ng) / 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    return ok

# ===== 二分探索（答えで二分探索・めぐる式） =====
# 「x で条件を満たすか」が単調なとき、境界を O(log(範囲)) 回の判定で求める
# binary_search(ok, ng, is_ok)
#   ok = 条件を必ず満たす値、ng = 必ず満たさない値（範囲の外側でよい）。満たす側の端を返す
#   最小値を求める: binary_search(10**18, 0, lambda x: x * x >= n)      → √n 以上の最小整数
#   最大値を求める: binary_search(0, 10**18, lambda x: cost(x) <= k)   → 条件を満たす最大の x
# binary_search_float(ok, ng, is_ok)     実数版（100 回で十分な精度）
# ソート済み配列の中を探すなら bisect: bisect_left(a, x) = x 以上の最初の位置, bisect_right(a, x) = x より大きい最初の位置
# 例: ABC 146 C - Buy an Integer
