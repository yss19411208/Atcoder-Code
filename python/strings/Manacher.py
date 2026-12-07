def manacher(s):
    n = len(s)
    rad = [0] * n
    i = j = 0
    while i < n:
        while i - j >= 0 and i + j < n and s[i - j] == s[i + j]:
            j += 1
        rad[i] = j
        k = 1
        while i - k >= 0 and k + rad[i - k] < j:
            rad[i + k] = rad[i - k]
            k += 1
        i += k
        j -= k
    return rad


def longest_palindrome(s):
    t = [None] * (2 * len(s) + 1)
    t[1::2] = s
    rad = manacher(t)
    best = max(range(len(t)), key=lambda i: rad[i])
    length = rad[best] - 1
    start = (best - length) // 2
    return s[start:start + length]

# ===== Manacher 法（回文半径） =====
# rad = manacher(s)            rad[i] = s[i] を中心とする奇数長の回文の最大半径（長さ 2*rad[i]-1）  O(N)
# longest_palindrome(s)        s に含まれる最長の回文部分文字列（偶数長も含む）  O(N)
# 偶数長も調べたいときは、文字の間に s に無い値を挟んだ列に manacher を使う（longest_palindrome の中身）
