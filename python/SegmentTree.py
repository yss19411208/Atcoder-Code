class SegmentTree:
    def __init__(self, array):
        if len(array) == 0: raise ValueError("配列を空にできません")
        self.n = len(array); m = 4 * self.n
        self.tree = [0] * m; self.tree_max = [0] * m; self.tree_min = [0] * m
        self.lazy_mul = [1] * m; self.lazy_add = [0] * m
        self.build(1, 0, self.n - 1, array)

    def build(self, node, start, end, array):
        if start == end:
            self.tree[node] = self.tree_max[node] = self.tree_min[node] = array[start]; return
        mid = (start + end) // 2
        self.build(node * 2, start, mid, array); self.build(node * 2 + 1, mid + 1, end, array)
        self.pull(node)

    def pull(self, node):
        l = node * 2; r = l + 1
        self.tree[node] = self.tree[l] + self.tree[r]
        self.tree_max[node] = max(self.tree_max[l], self.tree_max[r])
        self.tree_min[node] = min(self.tree_min[l], self.tree_min[r])

    def apply(self, node, length, a, b):
        mx = self.tree_max[node]; mn = self.tree_min[node]
        self.tree[node] = self.tree[node] * a + length * b
        if a >= 0: self.tree_max[node] = mx * a + b; self.tree_min[node] = mn * a + b
        else: self.tree_max[node] = mn * a + b; self.tree_min[node] = mx * a + b
        self.lazy_mul[node] *= a; self.lazy_add[node] = self.lazy_add[node] * a + b

    def push(self, node, start, end):
        if start == end: return
        mul = self.lazy_mul[node]; add = self.lazy_add[node]
        if mul == 1 and add == 0: return
        mid = (start + end) // 2
        self.apply(node * 2, mid - start + 1, mul, add); self.apply(node * 2 + 1, end - mid, mul, add)
        self.lazy_mul[node] = 1; self.lazy_add[node] = 0

    def range_update(self, node, start, end, left, right, a, b):
        if right < start or end < left: return
        if left <= start and end <= right: self.apply(node, end - start + 1, a, b); return
        self.push(node, start, end); mid = (start + end) // 2
        self.range_update(node * 2, start, mid, left, right, a, b)
        self.range_update(node * 2 + 1, mid + 1, end, left, right, a, b)
        self.pull(node)

    def query_sum(self, node, start, end, left, right):
        if right < start or end < left: return 0
        if left <= start and end <= right: return self.tree[node]
        self.push(node, start, end); mid = (start + end) // 2
        return self.query_sum(node * 2, start, mid, left, right) + self.query_sum(node * 2 + 1, mid + 1, end, left, right)

    def query_max(self, node, start, end, left, right):
        if right < start or end < left: return float("-inf")
        if left <= start and end <= right: return self.tree_max[node]
        self.push(node, start, end); mid = (start + end) // 2
        return max(self.query_max(node * 2, start, mid, left, right), self.query_max(node * 2 + 1, mid + 1, end, left, right))

    def range_add(self, left, right, value): self._check_range(left, right); self.range_update(1, 0, self.n - 1, left, right, 1, value)
    def range_sub(self, left, right, value): self._check_range(left, right); self.range_update(1, 0, self.n - 1, left, right, 1, -value)
    def range_mul(self, left, right, value): self._check_range(left, right); self.range_update(1, 0, self.n - 1, left, right, value, 0)
    def range_affine(self, left, right, a, b): self._check_range(left, right); self.range_update(1, 0, self.n - 1, left, right, a, b)
    def get_sum(self, left, right): self._check_range(left, right); return self.query_sum(1, 0, self.n - 1, left, right)
    def get_max(self, left, right): self._check_range(left, right); return self.query_max(1, 0, self.n - 1, left, right)
    def get_value(self, index): self._check_index(index); return self.get_sum(index, index)
    def set_value(self, index, value): self._check_index(index); self.range_update(1, 0, self.n - 1, index, index, 0, value)
    def get_all_sum(self): return self.tree[1]
    def get_all_max(self): return self.tree_max[1]

    def _check_index(self, index):
        if not 0 <= index < self.n: raise IndexError("インデックスが範囲外です")

    def _check_range(self, left, right):
        if not (0 <= left <= right < self.n): raise IndexError("範囲が不正です")

# ===== 使い方 (添字は0始まり、区間は両端含む [left, right]) =====
# st = SegmentTree(a)            配列aから構築           O(N)
# st.range_add(l, r, v)          区間 [l,r] に v を加算   O(log N)
# st.range_sub(l, r, v)          区間 [l,r] から v を減算 O(log N)
# st.range_mul(l, r, v)          区間 [l,r] に v を乗算   O(log N)  (負でもOK)
# st.range_affine(l, r, a, b)    区間 [l,r] を x -> a*x+b に更新 O(log N)
# st.set_value(i, v)             a[i] を v に変更        O(log N)
# st.get_sum(l, r)               区間 [l,r] の合計       O(log N)
# st.get_max(l, r)               区間 [l,r] の最大値     O(log N)
# st.get_value(i)                a[i] を取得             O(log N)
# st.get_all_sum() / st.get_all_max()   全体の合計 / 最大値  O(1)
