from random import randrange


class RollingHash:
    MOD = (1 << 61) - 1
    BASE = randrange(10**5, (1 << 61) - 2)

    def __init__(self, s):
        mod = self.MOD
        base = self.BASE
        n = len(s)
        self.h = [0] * (n + 1)
        self.pw = [1] * (n + 1)
        for i, c in enumerate(s):
            x = ord(c) if isinstance(c, str) else c
            self.h[i + 1] = (self.h[i] * base + x) % mod
            self.pw[i + 1] = self.pw[i] * base % mod

    def get(self, l, r):
        return (self.h[r] - self.h[l] * self.pw[r - l]) % self.MOD

    def lcp(self, i, other, j):
        lo = 0
        hi = min(len(self.h) - i, len(other.h) - j)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if self.get(i, i + mid) == other.get(j, j + mid):
                lo = mid
            else:
                hi = mid
        return lo

# ===== ローリングハッシュ =====
# 部分文字列の一致判定を O(1) で行う（mod 2^61-1、基数はランダムなので撃墜されにくい）
# rh = RollingHash(s)          前計算 O(N)。s は文字列でも整数のリストでもよい
# rh.get(l, r)                 s[l:r] のハッシュ値
# rh.get(l1, r1) == rh.get(l2, r2)       部分文字列が等しいかの判定
# rh.lcp(i, rh2, j)            s[i:] と t[j:] の最長共通接頭辞の長さ  O(log N)
# 別の文字列 t と比べるときは rh2 = RollingHash(t)（基数は共通なのでそのまま比べられる）
