class Doubling:
    def __init__(self, nxt, max_k):
        self.log = max(1, max_k.bit_length())
        self.table = [list(nxt)]
        for _ in range(self.log - 1):
            prev = self.table[-1]
            self.table.append([prev[prev[v]] for v in range(len(nxt))])

    def jump(self, v, k):
        i = 0
        while k:
            if k & 1:
                v = self.table[i][v]
            k >>= 1
            i += 1
        return v

# ===== ダブリング（k 回先を高速に求める） =====
# 「v の次は nxt[v]」という移動を k 回したあとの位置を O(log k) で求める（構築 O(N log K)）
# db = Doubling(nxt, max_k)    max_k は jump で使う k の最大値（10**18 まで可）
# db.jump(v, k)                v から k 回移動した先
# 例: ABC 167 D - Teleporter
# 合計値なども一緒に持ちたいときは table と同じ形で sum[i][v] を作って足していく
