from itertools import groupby


def run_length(s):
    return [(k, len(list(g))) for k, g in groupby(s)]


def run_length_decode(pairs):
    res = []
    for k, c in pairs:
        res.extend([k] * c)
    return res

# ===== ランレングス圧縮 =====
# 同じ値が連続する部分を (値, 個数) にまとめる  O(N)
# run_length("aaabccdd")       -> [("a", 3), ("b", 1), ("c", 2), ("d", 2)]
# run_length_decode(pairs)     元の列（リスト）に戻す。文字列なら "".join(...)
# 例: ABC 019 B - 高橋くんと文字列圧縮
