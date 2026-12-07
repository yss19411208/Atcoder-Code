def prime_factorize(n):
    res = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            res.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        res.append((n, 1))
    return res


def divisors(n):
    small = []
    large = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
        i += 1
    return small + large[::-1]


def euler_phi(n):
    res = n
    for p, _ in prime_factorize(n):
        res = res // p * (p - 1)
    return res

# ===== 素因数分解・約数列挙・オイラーの φ 関数 =====
# 1 つの整数を試し割りで調べる  O(√N)（N <= 10^12 程度まで）
# prime_factorize(n)       [(素数, 指数), ...]   例: 360 -> [(2, 3), (3, 2), (5, 1)]
# divisors(n)              約数を昇順に並べたリスト
# euler_phi(n)             1..n のうち n と互いに素な数の個数
# 約数の個数は prime_factorize の (指数 + 1) の積で求められる
# たくさんの数を分解するなら Sieve.py、10^18 級なら PollardRho.py
