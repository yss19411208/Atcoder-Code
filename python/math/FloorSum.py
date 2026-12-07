def floor_sum(n, m, a, b):
    ans = 0
    while True:
        if a >= m:
            ans += (n - 1) * n // 2 * (a // m)
            a %= m
        if b >= m:
            ans += n * (b // m)
            b %= m
        y_max = a * n + b
        if y_max < m:
            return ans
        n, b, m, a = y_max // m, y_max % m, a, m

# ===== floor_sum（床関数の和） =====
# sum_{i=0}^{n-1} floor((a*i + b) / m) を O(log m) で求める
# floor_sum(n, m, a, b)    0 <= n, 1 <= m, 0 <= a, 0 <= b
# 格子点の数え上げや「(a*i + b) mod m の和」の計算に使う
#   sum (a*i + b) % m = sum (a*i + b) - m * floor_sum(n, m, a, b)
