def z_algorithm(s):
    n = len(s)
    if n == 0:
        return []
    z = [0] * n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l = i
            r = i + z[i]
    return z

# ===== Z アルゴリズム =====
# z[i] = s と s[i:] の最長共通接頭辞の長さ を全 i について O(N) で求める
# z = z_algorithm(s)       文字列でもリストでもよい
# パターン検索: z_algorithm(p + "$" + t) で z[i] >= len(p) となる位置に p が現れる（"$" は p, t に無い文字）
#   t 上の位置は i - len(p) - 1
# 例: ABC 141 E - Who Says a Pun?
