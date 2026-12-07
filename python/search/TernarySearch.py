def ternary_search(f, lo, hi, iterations=200):
    for _ in range(iterations):
        m1 = (lo * 2 + hi) / 3
        m2 = (lo + hi * 2) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    return (lo + hi) / 2


def ternary_search_int(f, lo, hi):
    while hi - lo > 2:
        m1 = (lo * 2 + hi) // 3
        m2 = (lo + hi * 2) // 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    return min(range(lo, hi + 1), key=f)

# ===== 三分探索（凸関数の最小値） =====
# 下に凸な関数 f の最小値を与える x を [lo, hi] から探す
# x = ternary_search(f, lo, hi)          実数版。最小値は f(x)
# x = ternary_search_int(f, lo, hi)      整数版（lo <= x <= hi）。O(log(hi - lo))
# 最大値を求めるときは f の符号を反転する
# 例: ABC 279 D - Freefall
