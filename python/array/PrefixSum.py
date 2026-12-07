class PrefixSum:
    def __init__(self, a):
        self.s = [0] * (len(a) + 1)
        for i, x in enumerate(a):
            self.s[i + 1] = self.s[i] + x

    def sum(self, l, r):
        return self.s[r] - self.s[l]


class PrefixSum2D:
    def __init__(self, grid):
        h = len(grid)
        w = len(grid[0]) if h else 0
        self.s = [[0] * (w + 1) for _ in range(h + 1)]
        for i in range(h):
            si = self.s[i]
            si1 = self.s[i + 1]
            gi = grid[i]
            for j in range(w):
                si1[j + 1] = si1[j] + si[j + 1] - si[j] + gi[j]

    def sum(self, y1, x1, y2, x2):
        s = self.s
        return s[y2][x2] - s[y1][x2] - s[y2][x1] + s[y1][x1]

# ===== 累積和（1 次元・2 次元） =====
# 前計算 O(N) / O(HW) で、区間・長方形の和を O(1) で求める。区間は [l, r)
# ps = PrefixSum(a)
# ps.sum(l, r)                 a[l] + ... + a[r-1]
# ps.s                         累積和の配列そのもの（ps.s[i] = a[0] + ... + a[i-1]）
# ps2 = PrefixSum2D(grid)      grid は数値の 2 次元リスト
# ps2.sum(y1, x1, y2, x2)      y1 <= y < y2, x1 <= x < x2 の長方形の和
# 1 次元だけなら list(itertools.accumulate(a, initial=0)) でも同じ配列が作れる
# 例: ABC 084 D - 2017-like Number
