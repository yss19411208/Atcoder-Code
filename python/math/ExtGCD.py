def ext_gcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return a, x0, y0


def mod_inv(a, m):
    g, x, _ = ext_gcd(a % m, m)
    if g != 1:
        return None
    return x % m


def crt(rs, ms):
    r, m = 0, 1
    for ri, mi in zip(rs, ms):
        g, p, _ = ext_gcd(m, mi)
        if (ri - r) % g:
            return None
        t = (ri - r) // g * p % (mi // g)
        r += m * t
        m *= mi // g
        r %= m
    return r, m

# ===== 拡張ユークリッドの互除法・逆元・中国剰余定理 =====
# g, x, y = ext_gcd(a, b)    a*x + b*y = g = gcd(a, b) となる (x, y)  O(log)
# mod_inv(a, m)              a*x ≡ 1 (mod m) となる x。存在しなければ None（m は素数でなくてよい）
#                            m が素数なら pow(a, -1, m) や pow(a, m - 2, m) でもよい
# crt([r1, r2, ...], [m1, m2, ...])
#                            x ≡ ri (mod mi) をすべて満たす x を (x, lcm) で返す。解なしなら None
# 1 次不定方程式 a*x + b*y = c は c % g == 0 のとき (x, y) * (c // g) が解の 1 つ
