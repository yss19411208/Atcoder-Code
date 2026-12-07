class LazySegTree:
    @classmethod
    def range_add_min(cls, a, inf=1 << 60):
        return cls(min, inf, lambda f, x: f + x, lambda f, g: f + g, 0, a)

    @classmethod
    def range_add_max(cls, a, inf=1 << 60):
        return cls(max, -inf, lambda f, x: f + x, lambda f, g: f + g, 0, a)

    @classmethod
    def range_set_min(cls, a, inf=1 << 60):
        return cls(min, inf, lambda f, x: x if f is None else f, lambda f, g: g if f is None else f, None, a)

    @classmethod
    def range_set_max(cls, a, inf=1 << 60):
        return cls(max, -inf, lambda f, x: x if f is None else f, lambda f, g: g if f is None else f, None, a)

    def __init__(self, op, e, mapping, composition, id_, n_or_list):
        v = [e] * n_or_list if isinstance(n_or_list, int) else list(n_or_list)
        self.op = op
        self.e = e
        self.mapping = mapping
        self.composition = composition
        self.id = id_
        self.n = len(v)
        self.log = max(0, (self.n - 1).bit_length())
        self.size = 1 << self.log
        self.d = [e] * (2 * self.size)
        self.lz = [id_] * self.size
        self.d[self.size:self.size + self.n] = v
        for i in range(self.size - 1, 0, -1):
            self._update(i)

    def _update(self, k):
        self.d[k] = self.op(self.d[2 * k], self.d[2 * k + 1])

    def _all_apply(self, k, f):
        self.d[k] = self.mapping(f, self.d[k])
        if k < self.size:
            self.lz[k] = self.composition(f, self.lz[k])

    def _push(self, k):
        self._all_apply(2 * k, self.lz[k])
        self._all_apply(2 * k + 1, self.lz[k])
        self.lz[k] = self.id

    def set(self, p, x):
        p += self.size
        for i in range(self.log, 0, -1):
            self._push(p >> i)
        self.d[p] = x
        for i in range(1, self.log + 1):
            self._update(p >> i)

    def get(self, p):
        p += self.size
        for i in range(self.log, 0, -1):
            self._push(p >> i)
        return self.d[p]

    def prod(self, l, r):
        if l == r:
            return self.e
        l += self.size
        r += self.size
        for i in range(self.log, 0, -1):
            if (l >> i) << i != l:
                self._push(l >> i)
            if (r >> i) << i != r:
                self._push((r - 1) >> i)
        sml = self.e
        smr = self.e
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
        for k in range(1, self.size):
            self._push(k)
        return self.d[self.size:self.size + self.n]

    def __len__(self):
        return self.n

    def __getitem__(self, p):
        return self.get(p)

    def __setitem__(self, p, x):
        self.set(p, x)

    def apply(self, l, r, f):
        if l == r:
            return
        l += self.size
        r += self.size
        for i in range(self.log, 0, -1):
            if (l >> i) << i != l:
                self._push(l >> i)
            if (r >> i) << i != r:
                self._push((r - 1) >> i)
        l2, r2 = l, r
        while l < r:
            if l & 1:
                self._all_apply(l, f)
                l += 1
            if r & 1:
                r -= 1
                self._all_apply(r, f)
            l >>= 1
            r >>= 1
        l, r = l2, r2
        for i in range(1, self.log + 1):
            if (l >> i) << i != l:
                self._update(l >> i)
            if (r >> i) << i != r:
                self._update((r - 1) >> i)

# ===== 遅延セグメント木（汎用・区間更新 / 区間取得） =====
# 添字は 0 始まり、区間は [l, r)。5 つの部品を渡して使う
#   op(x, y)            区間をまとめる演算        e     op の単位元
#   mapping(f, x)       値 x に作用 f を適用      id_   何もしない作用
#   composition(f, g)   g の後に f を適用した作用
# よく使う形はそのまま作れる（区間和が欲しいときは SegmentTree.py が簡単）
#   st = LazySegTree.range_add_min(a)   区間加算・区間最小   st.apply(l, r, 足す値)
#   st = LazySegTree.range_add_max(a)   区間加算・区間最大
#   st = LazySegTree.range_set_min(a)   区間代入・区間最小   st.apply(l, r, 代入する値)
#   st = LazySegTree.range_set_max(a)   区間代入・区間最大
# 自分で作る: st = LazySegTree(op, e, mapping, composition, id_, a)
# st.apply(l, r, f)        a[l..r-1] に作用 f を適用      O(log N)
# st.prod(l, r)            op(a[l], ..., a[r-1])          O(log N)
# st.set(i, x) / st.get(i) / st[i] / st.all_prod()
# st.to_list()             操作したあとの配列全体を取り出す  O(N)
# 例: 区間代入・区間和（値は (和, 長さ) のタプルで持つ）
#   LazySegTree(lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
#               lambda f, x: x if f is None else (f * x[1], x[1]),
#               lambda f, g: g if f is None else f, None, [(v, 1) for v in a])
