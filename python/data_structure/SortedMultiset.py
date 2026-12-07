from bisect import bisect_left, bisect_right, insort


class SortedMultiset:
    def __init__(self, a=()):
        a = sorted(a)
        self.size = len(a)
        k = max(1, int((self.size / 16) ** 0.5))
        self.a = [a[self.size * i // k:self.size * (i + 1) // k] for i in range(k)] if a else []

    def __len__(self):
        return self.size

    def __iter__(self):
        for b in self.a:
            yield from b

    def __repr__(self):
        return "SortedMultiset(" + str(list(self)) + ")"

    def __contains__(self, x):
        if not self.a:
            return False
        b = self._bucket(x)[1]
        i = bisect_left(b, x)
        return i < len(b) and b[i] == x

    def _bucket(self, x):
        for i, b in enumerate(self.a):
            if x <= b[-1]:
                return i, b
        return len(self.a) - 1, self.a[-1]

    def add(self, x):
        self.size += 1
        if not self.a:
            self.a = [[x]]
            return
        i, b = self._bucket(x)
        insort(b, x)
        if len(b) > len(self.a) * 24:
            h = len(b) >> 1
            self.a[i:i + 1] = [b[:h], b[h:]]

    def discard(self, x):
        if not self.a:
            return False
        i, b = self._bucket(x)
        j = bisect_left(b, x)
        if j == len(b) or b[j] != x:
            return False
        b.pop(j)
        self.size -= 1
        if not b:
            del self.a[i]
        return True

    def count(self, x):
        return self.index_right(x) - self.index(x)

    def index(self, x):
        res = 0
        for b in self.a:
            if b[-1] >= x:
                return res + bisect_left(b, x)
            res += len(b)
        return res

    def index_right(self, x):
        res = 0
        for b in self.a:
            if b[-1] > x:
                return res + bisect_right(b, x)
            res += len(b)
        return res

    def lt(self, x):
        for b in reversed(self.a):
            if b[0] < x:
                return b[bisect_left(b, x) - 1]
        return None

    def le(self, x):
        for b in reversed(self.a):
            if b[0] <= x:
                return b[bisect_right(b, x) - 1]
        return None

    def gt(self, x):
        for b in self.a:
            if b[-1] > x:
                return b[bisect_right(b, x)]
        return None

    def ge(self, x):
        for b in self.a:
            if b[-1] >= x:
                return b[bisect_left(b, x)]
        return None

    def _locate(self, i):
        if i < 0:
            i += self.size
        if not 0 <= i < self.size:
            raise IndexError("SortedMultiset index out of range")
        for k, b in enumerate(self.a):
            if i < len(b):
                return k, i
            i -= len(b)

    def __getitem__(self, i):
        k, j = self._locate(i)
        return self.a[k][j]

    def pop(self, i=-1):
        k, j = self._locate(i)
        b = self.a[k]
        x = b.pop(j)
        self.size -= 1
        if not b:
            del self.a[k]
        return x

# ===== SortedMultiset（順序付き多重集合） =====
# C++ の multiset の代わり。平方分割で、各操作はおよそ O(√N)（N = 2*10^5 でも十分速い）
# s = SortedMultiset(a)    配列 a から構築（省略で空）
# s.add(x)                 x を追加
# s.discard(x)             x を 1 個削除。無ければ False
# x in s / s.count(x)      含むか / 個数
# s[i] / s.pop(i)          小さい方から i 番目（負の添字も可）/ それを取り出す。s.pop() は最大値
# s.index(x)               x 未満の要素数    s.index_right(x)   x 以下の要素数
# s.lt(x) / s.le(x)        x 未満 / x 以下 の最大値（無ければ None）
# s.gt(x) / s.ge(x)        x 超過 / x 以上 の最小値（無ければ None）
# len(s) / for x in s      要素数 / 昇順に列挙
