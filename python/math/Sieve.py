def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i::i] = [False] * len(range(i * i, n + 1, i))
    return is_prime


def primes_upto(n):
    return [i for i, p in enumerate(sieve(n)) if p]


def smallest_prime_factor(n):
    spf = list(range(n + 1))
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def factorize_spf(x, spf):
    res = []
    while x > 1:
        p = spf[x]
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        res.append((p, e))
    return res

# ===== エラトステネスの篩（素数列挙・高速素因数分解） =====
# n 以下の素数をまとめて求める  O(N log log N)
# is_prime = sieve(n)            is_prime[i] = i が素数なら True
# ps = primes_upto(n)            n 以下の素数のリスト
# spf = smallest_prime_factor(n) spf[i] = i の最小の素因数
# factorize_spf(x, spf)          x (<= n) を [(素数, 指数), ...] に O(log x) で分解（クエリが多いとき）
# 例: ABC 084 D - 2017-like Number（篩 + 累積和）
