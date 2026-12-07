import random
from itertools import combinations, product

from helper import load

ks = load("dp/Knapsack.py")
lis_mod = load("dp/LIS.py")
lcs_mod = load("dp/LCS.py")
tsp = load("dp/BitDP.py").tsp
digit_count = load("dp/DigitDP.py").digit_sum_multiple_count
bs = load("search/BinarySearch.py")
bbf = load("search/BitBruteForce.py")
ts = load("search/TernarySearch.py")
tp = load("search/TwoPointers.py")
pf = load("array/PrefixSum.py")
im = load("array/Imos.py")
compress = load("array/CoordinateCompress.py").compress
inversion_count = load("array/InversionCount.py").inversion_count
z_algorithm = load("strings/ZAlgorithm.py").z_algorithm
kmp = load("strings/KMP.py")
RollingHash = load("strings/RollingHash.py").RollingHash
man = load("strings/Manacher.py")
rl = load("strings/RunLength.py")
interval_scheduling = load("misc/IntervalScheduling.py").interval_scheduling
Doubling = load("misc/Doubling.py").Doubling


def test_knapsack():
    rng = random.Random(1)
    for _ in range(100):
        items = [(rng.randint(1, 8), rng.randint(0, 20)) for _ in range(rng.randint(0, 8))]
        cap = rng.randint(0, 25)
        best = 0
        for mask in range(1 << len(items)):
            w = sum(items[i][0] for i in range(len(items)) if mask >> i & 1)
            v = sum(items[i][1] for i in range(len(items)) if mask >> i & 1)
            if w <= cap:
                best = max(best, v)
        assert ks.knapsack_01(items, cap) == best
        assert ks.knapsack_by_value(items, cap) == best
        dp = [0] * (cap + 1)
        for c in range(cap + 1):
            for w, v in items:
                if w <= c:
                    dp[c] = max(dp[c], dp[c - w] + v)
        assert ks.knapsack_unbounded(items, cap) == dp[cap]


def test_lis_lcs():
    rng = random.Random(2)
    for _ in range(200):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 9))]
        best_s = best_w = 0
        for k in range(len(a) + 1):
            for c in combinations(a, k):
                if all(x < y for x, y in zip(c, c[1:])):
                    best_s = max(best_s, k)
                if all(x <= y for x, y in zip(c, c[1:])):
                    best_w = max(best_w, k)
        assert lis_mod.lis_length(a) == best_s
        assert lis_mod.lis_length(a, strict=False) == best_w
        seq = lis_mod.lis(a)
        assert len(seq) == best_s and all(x < y for x, y in zip(seq, seq[1:]))
        it = iter(a)
        assert all(x in it for x in seq)
        b = [rng.randint(0, 6) for _ in range(rng.randint(0, 9))]
        common = lcs_mod.lcs(a, b)
        it1, it2 = iter(a), iter(b)
        assert all(x in it1 for x in common) and all(x in it2 for x in common)
        best = max((k for k in range(len(a) + 1) for c in combinations(a, k) if (lambda t: all(x in t for x in c))(iter(b))), default=0)
        assert len(common) == best
    assert lcs_mod.edit_distance("kitten", "sitting") == 3
    assert lcs_mod.edit_distance("", "abc") == 3


def test_tsp():
    rng = random.Random(3)
    for _ in range(30):
        n = rng.randint(1, 6)
        d = [[0 if i == j else rng.randint(1, 20) for j in range(n)] for i in range(n)]
        from itertools import permutations
        best_cycle = min(sum(d[p[i]][p[i + 1]] for i in range(n - 1)) + d[p[-1]][0] for p in permutations(range(n)) if p[0] == 0)
        best_path = min(sum(d[p[i]][p[i + 1]] for i in range(n - 1)) for p in permutations(range(n)) if p[0] == 0)
        assert tsp(d) == best_cycle
        assert tsp(d, 0, False) == best_path


def test_digit_dp():
    for n in range(0, 600):
        for d in (1, 3, 7):
            assert digit_count(n, d) == sum(sum(map(int, str(x))) % d == 0 for x in range(n + 1))


def test_binary_and_ternary_search():
    for n in range(0, 2000):
        r = bs.binary_search(10**6, -1, lambda x: x * x >= n)
        assert r * r >= n and (r == 0 or (r - 1) ** 2 < n)
    assert bs.binary_search(0, 100, lambda x: 3 * x <= 50) == 16
    x = bs.binary_search_float(10.0, 0.0, lambda x: x * x >= 2)
    assert abs(x - 2 ** 0.5) < 1e-9
    assert abs(ts.ternary_search(lambda x: (x - 3.3) ** 2, -100, 100) - 3.3) < 1e-6
    for c in range(-20, 21):
        assert ts.ternary_search_int(lambda x: (x - c) ** 2, -30, 30) == c


def test_bit_brute_force():
    a = [3, 1, 4]
    subs = list(bbf.all_subsets(a))
    assert len(subs) == 8 and sorted(map(sum, subs)) == sorted(bbf.subset_sums(a))
    assert sorted(bbf.submasks(0b1011)) == [0, 1, 2, 3, 8, 9, 10, 11]
    assert list(bbf.submasks(0)) == [0]


def test_two_pointers():
    rng = random.Random(4)
    for _ in range(200):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 12))]
        k = rng.randint(-1, 20)
        subs = [sum(a[l:r]) for l in range(len(a)) for r in range(l + 1, len(a) + 1)]
        lens = [r - l for l in range(len(a)) for r in range(l + 1, len(a) + 1) if sum(a[l:r]) <= k]
        assert tp.longest_subarray_sum_at_most(a, k) == max(lens, default=0)
        assert tp.count_subarrays_sum_at_most(a, k) == sum(s <= k for s in subs)
        assert tp.count_subarrays_sum_at_least(a, k) == sum(s >= k for s in subs)


def test_prefix_sum_and_imos():
    rng = random.Random(5)
    for _ in range(50):
        h, w = rng.randint(1, 8), rng.randint(1, 8)
        grid = [[rng.randint(-5, 5) for _ in range(w)] for _ in range(h)]
        ps = pf.PrefixSum(grid[0])
        ps2 = pf.PrefixSum2D(grid)
        i2 = im.Imos2D(h, w)
        i1 = im.Imos(w)
        expect2 = [[0] * w for _ in range(h)]
        expect1 = [0] * w
        for _ in range(10):
            y1 = rng.randint(0, h)
            y2 = rng.randint(y1, h)
            x1 = rng.randint(0, w)
            x2 = rng.randint(x1, w)
            v = rng.randint(-3, 3)
            assert ps.sum(x1, x2) == sum(grid[0][x1:x2])
            assert ps2.sum(y1, x1, y2, x2) == sum(sum(row[x1:x2]) for row in grid[y1:y2])
            i2.add(y1, x1, y2, x2, v)
            i1.add(x1, x2, v)
            for y in range(y1, y2):
                for x in range(x1, x2):
                    expect2[y][x] += v
            for x in range(x1, x2):
                expect1[x] += v
        assert i2.build() == expect2
        assert i1.build() == expect1


def test_compress_and_inversion():
    b, vals = compress([100, 5, 100, 30])
    assert b == [2, 0, 2, 1] and vals == [5, 30, 100]
    rng = random.Random(6)
    for _ in range(100):
        a = [rng.randint(0, 10) for _ in range(rng.randint(0, 20))]
        assert inversion_count(a) == sum(a[i] > a[j] for i in range(len(a)) for j in range(i + 1, len(a)))


def test_strings():
    rng = random.Random(7)
    for _ in range(300):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 15)))
        z = z_algorithm(s)
        for i in range(len(s)):
            k = 0
            while i + k < len(s) and s[k] == s[i + k]:
                k += 1
            assert z[i] == k
        p = "".join(rng.choice("ab") for _ in range(rng.randint(1, 3)))
        assert kmp.find_all(s, p) == [i for i in range(len(s) - len(p) + 1) if s[i:i + len(p)] == p]
        pi = kmp.prefix_function(s)
        for i in range(len(s)):
            t = s[:i + 1]
            assert pi[i] == max(k for k in range(i + 1) if t[:k] == t[len(t) - k:])
        rh = RollingHash(s)
        for _ in range(10):
            l1 = rng.randint(0, len(s))
            r1 = rng.randint(l1, len(s))
            l2 = rng.randint(0, len(s) - (r1 - l1))
            r2 = l2 + (r1 - l1)
            assert (rh.get(l1, r1) == rh.get(l2, r2)) == (s[l1:r1] == s[l2:r2])
        t = "".join(rng.choice("ab") for _ in range(rng.randint(0, 15)))
        rt = RollingHash(t)
        i, j = rng.randint(0, len(s)), rng.randint(0, len(t))
        k = 0
        while i + k < len(s) and j + k < len(t) and s[i + k] == t[j + k]:
            k += 1
        assert rh.lcp(i, rt, j) == k
        pal = man.longest_palindrome(s)
        best = max((r - l for l in range(len(s) + 1) for r in range(l, len(s) + 1) if s[l:r] == s[l:r][::-1]), default=0)
        assert len(pal) == best and pal == pal[::-1] and pal in s
        rad = man.manacher(s)
        for c in range(len(s)):
            r = 0
            while c - r >= 0 and c + r < len(s) and s[c - r] == s[c + r]:
                r += 1
            assert rad[c] == r
        enc = rl.run_length(s)
        assert "".join(rl.run_length_decode(enc)) == s
        assert all(enc[i][0] != enc[i + 1][0] for i in range(len(enc) - 1))


def test_interval_scheduling():
    rng = random.Random(8)
    for _ in range(100):
        iv = []
        for _ in range(rng.randint(0, 8)):
            l = rng.randint(0, 10)
            iv.append((l, l + rng.randint(1, 5)))
        best = 0
        for mask in range(1 << len(iv)):
            ch = sorted(iv[i] for i in range(len(iv)) if mask >> i & 1)
            if all(ch[i][1] <= ch[i + 1][0] for i in range(len(ch) - 1)):
                best = max(best, len(ch))
        assert len(interval_scheduling(iv)) == best


def test_doubling():
    rng = random.Random(9)
    for _ in range(50):
        n = rng.randint(1, 10)
        nxt = [rng.randrange(n) for _ in range(n)]
        db = Doubling(nxt, 200)
        for _ in range(20):
            v, k = rng.randrange(n), rng.randint(0, 200)
            u = v
            for _ in range(k):
                u = nxt[u]
            assert db.jump(v, k) == u
