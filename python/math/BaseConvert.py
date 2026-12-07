def to_base(n, b):
    if n == 0:
        return [0]
    digits = []
    while n:
        n, r = divmod(n, b)
        digits.append(r)
    return digits[::-1]


def from_base(digits, b):
    res = 0
    for d in digits:
        res = res * b + d
    return res

# ===== N 進数変換 =====
# to_base(n, b)            非負整数 n を b 進数の各桁のリスト（上の桁から）に変換  例: to_base(10, 2) -> [1, 0, 1, 0]
# from_base(digits, b)     桁のリストを整数に戻す
# 文字列にするなら "".join(map(str, to_base(n, b)))（b <= 10 のとき）
# 2 / 8 / 16 進数は bin(n), oct(n), hex(n)、戻すときは int(s, b) でもよい
