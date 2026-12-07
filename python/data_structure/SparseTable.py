class SparseTable:
    def __init__(self, a, op=min):
        self.op = op
        self.table = [list(a)]
        k = 1
        while 2 * k <= len(a):
            prev = self.table[-1]
            self.table.append([op(prev[i], prev[i + k]) for i in range(len(prev) - k)])
            k *= 2

    def prod(self, l, r):
        k = (r - l).bit_length() - 1
        t = self.table[k]
        return self.op(t[l], t[r - (1 << k)])

# ===== Sparse Table（静的な区間最小・最大） =====
# 配列が変化しないときの区間 min / max / gcd を O(1) で答える。区間は [l, r)、l < r
# sp = SparseTable(a)            区間最小（構築 O(N log N)）
# sp = SparseTable(a, max)       区間最大。gcd も可（同じ要素を 2 回使っても結果が変わらない演算のみ）
# sp.prod(l, r)                  op(a[l], ..., a[r-1])  O(1)
