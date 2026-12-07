def digit_sum_multiple_count(n, d, mod=10**9 + 7):
    digits = list(map(int, str(n)))
    tight = 0
    loose = [0] * d
    for x in digits:
        nxt = [0] * d
        for r in range(d):
            c = loose[r]
            if c:
                for k in range(10):
                    nxt[(r + k) % d] = (nxt[(r + k) % d] + c) % mod
        for k in range(x):
            nxt[(tight + k) % d] = (nxt[(tight + k) % d] + 1) % mod
        tight = (tight + x) % d
        loose = nxt
    return (loose[0] + (tight == 0)) % mod

# ===== 桁 DP（N 以下の数え上げ） =====
# 0 以上 n 以下の整数のうち「各桁の和が d の倍数」のものの個数を mod で返す  O(桁数 * d * 10)
# digit_sum_multiple_count(n, d)          0 も 1 個として数える（1 以上なら答えから 1 引く）
# 他の条件に変えるときの考え方:
#   tight  … ここまで n と同じ桁を選んできた状態（1 通りだけ）
#   loose  … すでに n より小さいと確定した状態。次の桁は 0〜9 を自由に選べる
#   tight から次の桁に x 未満を選ぶと loose に移り、x を選ぶと tight のまま
# 例: EDPC S - Digit Sum
