class SegTree:
    @classmethod
    def range_sum(cls, a):
        return cls(lambda x, y: x + y, 0, a)

    @classmethod
    def range_min(cls, a, inf=1 << 60):
        return cls(min, inf, a)

    @classmethod
    def range_max(cls, a, inf=1 << 60):
        return cls(max, -inf, a)

    def __init__(self, op, e, n_or_list):
        v = [e] * n_or_list if isinstance(n_or_list, int) else list(n_or_list)
        self.op = op
        self.e = e
        self.n = len(v)
        self.size = 1 << max(0, (self.n - 1).bit_length())
        self.d = [e] * (2 * self.size)
        self.d[self.size:self.size + self.n] = v
        for i in range(self.size - 1, 0, -1):
            self.d[i] = op(self.d[2 * i], self.d[2 * i + 1])

    def set(self, p, x):
        p += self.size
        self.d[p] = x
        while p > 1:
            p >>= 1
            self.d[p] = self.op(self.d[2 * p], self.d[2 * p + 1])

    def get(self, p):
        return self.d[p + self.size]

    def prod(self, l, r):
        sml = self.e
        smr = self.e
        l += self.size
        r += self.size
        while l < r:
            if l & 1:
                sml = self.op(sml, self.d[l])
                l += 1
            if r & 1:
                r -= 1
                smr = self.op(self.d[r], smr)
            l >>= 1
            r >>= 1
        return self.op(sml, smr)

    def all_prod(self):
        return self.d[1]

    def to_list(self):
        return self.d[self.size:self.size + self.n]

    def __len__(self):
        return self.n

    def __getitem__(self, p):
        return self.d[p + self.size]

    def __setitem__(self, p, x):
        self.set(p, x)

    def max_right(self, l, f):
        if l == self.n:
            return self.n
        l += self.size
        sm = self.e
        while True:
            while l % 2 == 0:
                l >>= 1
            if not f(self.op(sm, self.d[l])):
                while l < self.size:
                    l *= 2
                    if f(self.op(sm, self.d[l])):
                        sm = self.op(sm, self.d[l])
                        l += 1
                return l - self.size
            sm = self.op(sm, self.d[l])
            l += 1
            if l & -l == l:
                return self.n

    def min_left(self, r, f):
        if r == 0:
            return 0
        r += self.size
        sm = self.e
        while True:
            r -= 1
            while r > 1 and r % 2:
                r >>= 1
            if not f(self.op(self.d[r], sm)):
                while r < self.size:
                    r = 2 * r + 1
                    if f(self.op(self.d[r], sm)):
                        sm = self.op(self.d[r], sm)
                        r -= 1
                return r + 1 - self.size
            sm = self.op(self.d[r], sm)
            if r & -r == r:
                return 0

# ===== セグメント木（汎用・1 点更新 / 区間取得） =====
# 結合法則を満たす演算 op と単位元 e を渡す。添字は 0 始まり、区間は [l, r)
# よく使う形はそのまま作れる
#   st = SegTree.range_sum(a)      区間和
#   st = SegTree.range_min(a)      区間最小
#   st = SegTree.range_max(a)      区間最大
# 自分で演算を決める: st = SegTree(op, e, a)（a の代わりに長さ n を渡すと全部 e で初期化）
#   GCD: SegTree(math.gcd, 0, a)   XOR: SegTree(lambda x, y: x ^ y, 0, a)
#   最小値とその位置: SegTree(min, (1 << 60, -1), [(v, i) for i, v in enumerate(a)])
# st.set(i, x) / st[i] = x     a[i] = x                   O(log N)
# st.get(i) / st[i]            a[i]                       O(1)
# st.to_list()             更新したあとの配列全体を取り出す  O(N)
# st.prod(l, r)            op(a[l], ..., a[r-1])          O(log N)
# st.all_prod()            全体の op                      O(1)
# st.max_right(l, f)       f(op(a[l..r-1])) が True となる最大の r（f(e) は True であること）
# st.min_left(r, f)        f(op(a[l..r-1])) が True となる最小の l
# 区間に一括で加算などをしたいときは LazySegTree.py か SegmentTree.py を使う
