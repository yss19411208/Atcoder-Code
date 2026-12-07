def prefix_function(s):
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        k = pi[i - 1]
        while k and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return pi


def find_all(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    res = []
    k = 0
    m = len(pattern)
    for i, c in enumerate(text):
        while k and c != pattern[k]:
            k = pi[k - 1]
        if c == pattern[k]:
            k += 1
        if k == m:
            res.append(i - m + 1)
            k = pi[k - 1]
    return res

# ===== KMP 法（接頭辞関数・パターン検索） =====
# pi = prefix_function(s)      pi[i] = s[:i+1] の「接頭辞かつ接尾辞」である真部分文字列の最大長  O(N)
# find_all(text, pattern)      text の中で pattern が現れる開始位置をすべて返す（重なりも含む） O(N + M)
# 文字列の最小周期: p = n - pi[-1]（n % p == 0 なら s は長さ p の繰り返し）
# リストのパターン検索にも使える（文字列だけなら str.find でもよい）
