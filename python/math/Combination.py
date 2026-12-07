class Combination:
    def __init__(self, n, mod=998244353):
        self.mod = mod
        self.fact = [1] * (n + 1)
        for i in range(1, n + 1):
            self.fact[i] = self.fact[i - 1] * i % mod
        self.inv_fact = [1] * (n + 1)
        self.inv_fact[n] = pow(self.fact[n], mod - 2, mod)
        for i in range(n, 0, -1):
            self.inv_fact[i - 1] = self.inv_fact[i] * i % mod

    def comb(self, n, r):
        if r < 0 or n < r:
            return 0
        return self.fact[n] * self.inv_fact[r] % self.mod * self.inv_fact[n - r] % self.mod

    def perm(self, n, r):
        if r < 0 or n < r:
            return 0
        return self.fact[n] * self.inv_fact[n - r] % self.mod

    def homo(self, n, r):
        if n == 0 and r == 0:
            return 1
        return self.comb(n + r - 1, r)

    def inv(self, n):
        return self.inv_fact[n] * self.fact[n - 1] % self.mod

# ===== 二項係数 nCr mod p（階乗の前計算） =====
# 前計算 O(N)、各クエリ O(1)。mod は素数であること
# cb = Combination(n)              n までの階乗を前計算（mod 998244353）
# cb = Combination(n, 10**9 + 7)   mod を変える
# cb.comb(n, r)    nCr（n 個から r 個選ぶ）
# cb.perm(n, r)    nPr（n 個から r 個選んで並べる）
# cb.homo(n, r)    nHr（n 種類から重複を許して r 個選ぶ）= (n+r-1)Cr
# cb.inv(n)        n の逆元（1 <= n）
# cb.fact[n]       n! mod p
# mod を取らない小さい値なら math.comb(n, r) でよい
