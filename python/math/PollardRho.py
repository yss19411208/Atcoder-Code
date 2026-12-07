from math import gcd
from random import randrange


def is_prime(n):
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in bases:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _find_factor(n):
    if n % 2 == 0:
        return 2
    while True:
        c = randrange(1, n)
        x = y = randrange(2, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n):
    if n == 1:
        return []
    if is_prime(n):
        return [n]
    d = _find_factor(n)
    return sorted(factorize(d) + factorize(n // d))

# ===== ミラーラビン素数判定・ポラード・ロー素因数分解 =====
# 10^18 程度の大きな数でも素数判定・素因数分解ができる
# is_prime(n)              n が素数なら True（n < 2^64 で必ず正しい）  O(log N)
# factorize(n)             素因数を重複込みで昇順に並べたリスト  例: 12 -> [2, 2, 3]
#                          期待計算量 O(N^(1/4))
# (素数, 指数) の形にするなら collections.Counter(factorize(n)).items()
