import random
from math import gcd

from helper import load

UnionFind = load("data_structure/UnionFind.py").UnionFind
WeightedUnionFind = load("data_structure/WeightedUnionFind.py").WeightedUnionFind
BIT = load("data_structure/BIT.py").BIT
SegTree = load("data_structure/SegTree.py").SegTree
LazySegTree = load("data_structure/LazySegTree.py").LazySegTree
SegmentTree = load("data_structure/SegmentTree.py").SegmentTree
SparseTable = load("data_structure/SparseTable.py").SparseTable
SortedMultiset = load("data_structure/SortedMultiset.py").SortedMultiset


def test_union_find():
    rng = random.Random(1)
    for _ in range(50):
        n = rng.randint(1, 30)
        uf = UnionFind(n)
        label = list(range(n))
        for _ in range(40):
            a, b = rng.randrange(n), rng.randrange(n)
            merged = label[a] != label[b]
            assert uf.union(a, b) == merged
            old = label[b]
            label = [label[a] if x == old else x for x in label]
            c, d = rng.randrange(n), rng.randrange(n)
            assert uf.same(c, d) == (label[c] == label[d])
            assert uf.size(c) == label.count(label[c])
            assert uf.group_count == len(set(label))
        assert sorted(map(sorted, uf.groups())) == sorted(sorted(i for i in range(n) if label[i] == g) for g in set(label))


def test_weighted_union_find():
    rng = random.Random(2)
    for _ in range(50):
        n = rng.randint(1, 20)
        pos = [rng.randint(-50, 50) for _ in range(n)]
        uf = WeightedUnionFind(n)
        for _ in range(40):
            a, b = rng.randrange(n), rng.randrange(n)
            assert uf.union(a, b, pos[b] - pos[a])
            if uf.same(a, b):
                assert not uf.union(a, b, pos[b] - pos[a] + 1)
            c, d = rng.randrange(n), rng.randrange(n)
            if uf.same(c, d):
                assert uf.diff(c, d) == pos[d] - pos[c]


def test_bit():
    rng = random.Random(3)
    for _ in range(50):
        n = rng.randint(1, 40)
        a = [rng.randint(0, 9) for _ in range(n)]
        bit = BIT(a) if rng.random() < 0.5 else BIT(n)
        if bit.sum(n) == 0 and any(a):
            for i, x in enumerate(a):
                bit.add(i, x)
        for _ in range(30):
            i = rng.randrange(n)
            x = rng.randint(0, 9)
            a[i] += x
            bit.add(i, x)
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            assert bit.range_sum(l, r) == sum(a[l:r])
            assert bit.get(i) == a[i]
            w = rng.randint(1, sum(a) + 1)
            acc = 0
            expect = n
            for k in range(n):
                acc += a[k]
                if acc >= w:
                    expect = k
                    break
            assert bit.lower_bound(w) == expect
        assert bit.to_list() == a


def test_segtree():
    rng = random.Random(4)
    ops = [
        (lambda x, y: x + y, 0, lambda v: sum(v)),
        (min, 1 << 60, lambda v: min(v, default=1 << 60)),
        (max, -(1 << 60), lambda v: max(v, default=-(1 << 60))),
        (gcd, 0, lambda v: __import__("functools").reduce(gcd, v, 0)),
    ]
    for _ in range(40):
        n = rng.randint(0, 33)
        op, e, naive = rng.choice(ops)
        lo = 0 if op is gcd else -20
        a = [rng.randint(lo, 20) for _ in range(n)]
        st = SegTree(op, e, a)
        for _ in range(40):
            if n:
                i = rng.randrange(n)
                a[i] = rng.randint(lo, 20)
                st[i] = a[i]
                assert st.get(i) == a[i] == st[i]
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            assert st.prod(l, r) == naive(a[l:r])
            assert st.all_prod() == naive(a)
        assert st.to_list() == a and len(st) == n


def test_segtree_presets_and_binary_search():
    rng = random.Random(5)
    for _ in range(40):
        n = rng.randint(1, 30)
        a = [rng.randint(0, 10) for _ in range(n)]
        assert SegTree.range_min(a).prod(0, n) == min(a)
        assert SegTree.range_max(a).prod(0, n) == max(a)
        st = SegTree.range_sum(a)
        for _ in range(20):
            limit = rng.randint(0, 60)
            l = rng.randint(0, n)
            r = l
            while r < n and sum(a[l:r + 1]) <= limit:
                r += 1
            assert st.max_right(l, lambda s: s <= limit) == r
            r = rng.randint(0, n)
            l = r
            while l > 0 and sum(a[l - 1:r]) <= limit:
                l -= 1
            assert st.min_left(r, lambda s: s <= limit) == l


def test_lazy_segtree():
    rng = random.Random(6)
    for _ in range(40):
        n = rng.randint(1, 33)
        a = [rng.randint(-20, 20) for _ in range(n)]
        kind = rng.randrange(4)
        st = [LazySegTree.range_add_min, LazySegTree.range_add_max, LazySegTree.range_set_min, LazySegTree.range_set_max][kind](a)
        agg = min if kind % 2 == 0 else max
        for _ in range(60):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            x = rng.randint(-10, 10)
            st.apply(l, r, x)
            for i in range(l, r):
                a[i] = a[i] + x if kind < 2 else x
            l = rng.randint(0, n - 1)
            r = rng.randint(l + 1, n)
            assert st.prod(l, r) == agg(a[l:r])
            if rng.random() < 0.2:
                i = rng.randrange(n)
                a[i] = rng.randint(-20, 20)
                st[i] = a[i]
            assert st[rng.randrange(n)] is not None
        assert st.to_list() == a


def test_lazy_segtree_range_set_sum():
    rng = random.Random(7)
    n = 25
    a = [rng.randint(0, 9) for _ in range(n)]
    st = LazySegTree(lambda x, y: (x[0] + y[0], x[1] + y[1]), (0, 0),
                     lambda f, x: x if f is None else (f * x[1], x[1]),
                     lambda f, g: g if f is None else f, None, [(v, 1) for v in a])
    for _ in range(200):
        l = rng.randint(0, n)
        r = rng.randint(l, n)
        x = rng.randint(0, 9)
        st.apply(l, r, x)
        a[l:r] = [x] * (r - l)
        l = rng.randint(0, n)
        r = rng.randint(l, n)
        assert st.prod(l, r)[0] == sum(a[l:r])
    assert [v for v, _ in st.to_list()] == a


def test_segment_tree_inclusive():
    rng = random.Random(8)
    for _ in range(40):
        n = rng.randint(1, 30)
        a = [rng.randint(-10, 10) for _ in range(n)]
        st = SegmentTree(a)
        for _ in range(50):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            kind = rng.randrange(6)
            v = rng.randint(-3, 3)
            if kind == 0:
                st.range_add(l, r, v)
                f = lambda x: x + v
            elif kind == 1:
                st.range_sub(l, r, v)
                f = lambda x: x - v
            elif kind == 2:
                st.range_mul(l, r, v)
                f = lambda x: x * v
            elif kind == 3:
                st.range_set(l, r, v)
                f = lambda x: v
            elif kind == 4:
                st.range_affine(l, r, 2, v)
                f = lambda x: 2 * x + v
            else:
                st[l] = v
                f = None
                a[l] = v
            if f:
                for i in range(l, r + 1):
                    a[i] = f(a[i])
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            assert st.get_sum(l, r) == sum(a[l:r + 1])
            assert st.get_min(l, r) == min(a[l:r + 1])
            assert st.get_max(l, r) == max(a[l:r + 1])
            assert st[l] == a[l]
            assert st.get_all_sum() == sum(a) and st.get_all_min() == min(a) and st.get_all_max() == max(a)
        assert st.to_list() == a and len(st) == n


def test_segment_tree_mod():
    rng = random.Random(9)
    mod = 998244353
    n = 20
    a = [rng.randrange(mod) for _ in range(n)]
    st = SegmentTree(a, mod)
    for _ in range(200):
        l = rng.randrange(n)
        r = rng.randint(l, n - 1)
        b, c = rng.randrange(mod), rng.randrange(mod)
        st.range_affine(l, r, b, c)
        for i in range(l, r + 1):
            a[i] = (a[i] * b + c) % mod
        l = rng.randrange(n)
        r = rng.randint(l, n - 1)
        assert st.get_sum(l, r) == sum(a[l:r + 1]) % mod
    assert st.to_list() == a
    assert SegmentTree(5).to_list() == [0] * 5


def test_sparse_table():
    rng = random.Random(10)
    for _ in range(40):
        n = rng.randint(1, 40)
        a = [rng.randint(-50, 50) for _ in range(n)]
        mn = SparseTable(a)
        mx = SparseTable(a, max)
        for _ in range(30):
            l = rng.randrange(n)
            r = rng.randint(l + 1, n)
            assert mn.prod(l, r) == min(a[l:r])
            assert mx.prod(l, r) == max(a[l:r])


def test_sorted_multiset():
    rng = random.Random(11)
    for trial in range(30):
        init = [rng.randint(0, 50) for _ in range(rng.randint(0, 300))]
        s = SortedMultiset(init)
        ref = sorted(init)
        for _ in range(1500):
            x = rng.randint(-5, 55)
            t = rng.randrange(4)
            if t == 0:
                s.add(x)
                ref.append(x)
                ref.sort()
            elif t == 1:
                assert s.discard(x) == (x in ref)
                if x in ref:
                    ref.remove(x)
            elif t == 2 and ref:
                i = rng.randrange(-len(ref), len(ref))
                assert s[i] == ref[i]
                if rng.random() < 0.3:
                    assert s.pop(i) == ref.pop(i)
            assert len(s) == len(ref)
            assert (x in s) == (x in ref)
            assert s.count(x) == ref.count(x)
            assert s.index(x) == sum(v < x for v in ref)
            assert s.index_right(x) == sum(v <= x for v in ref)
            assert s.lt(x) == max((v for v in ref if v < x), default=None)
            assert s.le(x) == max((v for v in ref if v <= x), default=None)
            assert s.gt(x) == min((v for v in ref if v > x), default=None)
            assert s.ge(x) == min((v for v in ref if v >= x), default=None)
        assert list(s) == ref
