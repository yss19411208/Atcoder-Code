class Imos:
    def __init__(self, n):
        self.n = n
        self.diff = [0] * (n + 1)

    def add(self, l, r, x):
        self.diff[l] += x
        self.diff[r] -= x

    def build(self):
        res = [0] * self.n
        cur = 0
        for i in range(self.n):
            cur += self.diff[i]
            res[i] = cur
        return res


class Imos2D:
    def __init__(self, h, w):
        self.h = h
        self.w = w
        self.diff = [[0] * (w + 1) for _ in range(h + 1)]

    def add(self, y1, x1, y2, x2, v):
        self.diff[y1][x1] += v
        self.diff[y1][x2] -= v
        self.diff[y2][x1] -= v
        self.diff[y2][x2] += v

    def build(self):
        d = [row[:] for row in self.diff]
        for row in d:
            for j in range(1, self.w + 1):
                row[j] += row[j - 1]
        for i in range(1, self.h + 1):
            prev = d[i - 1]
            row = d[i]
            for j in range(self.w + 1):
                row[j] += prev[j]
        return [row[:self.w] for row in d[:self.h]]

# ===== いもす法（区間への一括加算） =====
# 区間に足す操作をたくさん行い、最後に各点の値をまとめて求める。区間は [l, r)
# im = Imos(n)
# im.add(l, r, x)              a[l..r-1] に x を足す（予約するだけ）  O(1)
# a = im.build()               足し終わった配列を作る  O(N)
# im2 = Imos2D(h, w)
# im2.add(y1, x1, y2, x2, v)   y1 <= y < y2, x1 <= x < x2 に v を足す  O(1)
# g = im2.build()              h × w の配列  O(HW)
# 例: ABC 183 D - Water Heater
