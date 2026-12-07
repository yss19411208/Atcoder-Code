import random
from collections import Counter
from math import comb, gcd, perm

from helper import load

sv = load("math/Sieve.py")
fz = load("math/Factorize.py")
pr = load("math/PollardRho.py")
Combination = load("math/Combination.py").Combination
eg = load("math/ExtGCD.py")
mp = load("math/MatrixPow.py")
bc = load("math/BaseConvert.py")
floor_sum = load("math/FloorSum.py").floor_sum


def naive_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def test_sieve():
    for n in range(0, 60):
        assert sv.sieve(n) == [naive_prime(i) for i in range(n + 1)]
    assert sv.primes_upto(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    spf = sv.smallest_prime_factor(1000)
    for x in range(2, 1001):
        assert sv.factorize_spf(x, spf) == fz.prime_factorize(x)


def test_factorize():
    for n in range(1, 2000):
        f = fz.prime_factorize(n)
        prod = 1
        for p, e in f:
            assert naive_prime(p)
            prod *= p ** e
        assert prod == n
        assert fz.divisors(n) == [d for d in range(1, n + 1) if n % d == 0]
        assert fz.euler_phi(n) == sum(gcd(n, k) == 1 for k in range(1, n + 1))


def test_pollard_rho():
    for n in range(0, 3000):
        assert pr.is_prime(n) == naive_prime(n)
    big = [998244353, 10**9 + 7, (1 << 61) - 1, 999999999999999989]
    for p in big:
        assert pr.is_prime(p)
    assert not pr.is_prime(561) and not pr.is_prime(3215031751)
    rng = random.Random(1)
    for _ in range(30):
        n = rng.randint(1, 10**15)
        f = pr.factorize(n)
        assert all(pr.is_prime(p) for p in f)
        prod = 1
        for p in f:
            prod *= p
        assert prod == n and f == sorted(f)
    assert pr.factorize(998244353 * (10**9 + 7)) == [998244353, 10**9 + 7]
    assert Counter(pr.factorize(2**10 * 3**5)) == {2: 10, 3: 5}


def test_combination():
    mod = 998244353
    cb = Combination(50)
    for n in range(51):
        for r in range(-1, 52):
            expect = comb(n, r) % mod if 0 <= r <= n else 0
            assert cb.comb(n, r) == expect
            assert cb.perm(n, r) == (perm(n, r) % mod if 0 <= r <= n else 0)
    assert cb.homo(3, 2) == 6
    for i in range(1, 51):
        assert cb.inv(i) * i % mod == 1
    assert Combination(10, 10**9 + 7).comb(10, 3) == 120


def test_ext_gcd_and_crt():
    rng = random.Random(2)
    for _ in range(500):
        a, b = rng.randint(0, 1000), rng.randint(0, 1000)
        g, x, y = eg.ext_gcd(a, b)
        assert g == gcd(a, b) and a * x + b * y == g
        m = rng.randint(1, 100)
        inv = eg.mod_inv(a, m)
        if gcd(a, m) == 1:
            assert a * inv % m == 1 % m
        else:
            assert inv is None
    for _ in range(300):
        ms = [rng.randint(1, 30) for _ in range(rng.randint(1, 3))]
        rs = [rng.randrange(m) for m in ms]
        res = eg.crt(rs, ms)
        lcm = 1
        for m in ms:
            lcm = lcm * m // gcd(lcm, m)
        sols = [x for x in range(lcm) if all(x % m == r for r, m in zip(rs, ms))]
        if sols:
            assert res == (sols[0], lcm)
        else:
            assert res is None


def test_matrix_pow():
    fib = [0, 1]
    for _ in range(100):
        fib.append(fib[-1] + fib[-2])
    for k in range(100):
        assert mp.mat_pow([[1, 1], [1, 0]], k, 10**9 + 7)[0][1] == fib[k] % (10**9 + 7)


def test_base_convert():
    for n in range(0, 500):
        for b in range(2, 11):
            d = bc.to_base(n, b)
            assert bc.from_base(d, b) == n
            if b == 2:
                assert "".join(map(str, d)) == bin(n)[2:]


def test_floor_sum():
    rng = random.Random(3)
    for _ in range(500):
        n, m, a, b = rng.randint(0, 30), rng.randint(1, 30), rng.randint(0, 50), rng.randint(0, 50)
        assert floor_sum(n, m, a, b) == sum((a * i + b) // m for i in range(n))
