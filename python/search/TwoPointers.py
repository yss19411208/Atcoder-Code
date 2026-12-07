def longest_subarray_sum_at_most(a, k):
    best = 0
    total = 0
    l = 0
    for r, x in enumerate(a):
        total += x
        while l <= r and total > k:
            total -= a[l]
            l += 1
        best = max(best, r - l + 1)
    return best


def count_subarrays_sum_at_most(a, k):
    cnt = 0
    total = 0
    l = 0
    for r, x in enumerate(a):
        total += x
        while l <= r and total > k:
            total -= a[l]
            l += 1
        cnt += r - l + 1
    return cnt


def count_subarrays_sum_at_least(a, k):
    n = len(a)
    if k <= 0:
        return n * (n + 1) // 2
    return n * (n + 1) // 2 - count_subarrays_sum_at_most(a, k - 1)

# ===== しゃくとり法（Two Pointers） =====
# 右端 r を 1 つずつ伸ばし、条件を破ったら左端 l を縮める。O(N)。a の要素は 0 以上の整数
# longest_subarray_sum_at_most(a, k)     和が k 以下の連続部分列の最大長
# count_subarrays_sum_at_most(a, k)      和が k 以下の連続部分列の個数
# count_subarrays_sum_at_least(a, k)     和が k 以上の連続部分列の個数（ABC 130 D - Enough Array）
# 自作するときの型:
#   for r in range(n): 状態に a[r] を入れる → while 条件を破る: 状態から a[l] を出して l += 1 → 答えを更新
# 例: ABC 038 C - 単調増加
