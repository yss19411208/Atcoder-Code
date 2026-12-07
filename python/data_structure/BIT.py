class BIT:
    def __init__(self, n_or_list):
        if isinstance(n_or_list, int):
            self.n = n_or_list
            self.tree = [0] * (self.n + 1)
        else:
            self.n = len(n_or_list)
            self.tree = [0] + list(n_or_list)
            for i in range(1, self.n + 1):
                j = i + (i & -i)
                if j <= self.n:
                    self.tree[j] += self.tree[i]

    def add(self, i, x):
        i += 1
        while i <= self.n:
            self.tree[i] += x
            i += i & -i

    def sum(self, r):
        s = 0
        while r > 0:
            s += self.tree[r]
            r -= r & -r
        return s

    def range_sum(self, l, r):
        return self.sum(r) - self.sum(l)

    def get(self, i):
        return self.sum(i + 1) - self.sum(i)

    def to_list(self):
        return [self.get(i) for i in range(self.n)]

    def lower_bound(self, w):
        if w <= 0:
            return 0
        x = 0
        k = 1 << self.n.bit_length()
        while k:
            if x + k <= self.n and self.tree[x + k] < w:
                w -= self.tree[x + k]
                x += k
            k >>= 1
        return x

# ===== BIT（Fenwick Tree） =====
# 1 点加算と区間和を O(log N) で行う。添字は 0 始まり、区間は [l, r)
# bit = BIT(n) / BIT(a)    長さ n の 0 配列 / 配列 a から O(N) で構築
# bit.add(i, x)            a[i] += x
# bit.sum(r)               a[0] + ... + a[r-1]
# bit.range_sum(l, r)      a[l] + ... + a[r-1]
# bit.get(i)               a[i]
# bit.to_list()            加算したあとの配列全体を取り出す  O(N log N)
# bit.lower_bound(w)       a[0] + ... + a[i] >= w となる最小の i（全要素が 0 以上のとき）。無ければ n
# 個数を数える BIT にすると lower_bound(k) で「k 番目に小さい値」が取れる
