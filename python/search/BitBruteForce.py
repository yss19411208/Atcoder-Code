def all_subsets(a):
    n = len(a)
    for mask in range(1 << n):
        yield [a[i] for i in range(n) if mask >> i & 1]


def subset_sums(a):
    sums = [0]
    for x in a:
        sums += [s + x for s in sums]
    return sums


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask

# ===== ビット全探索・部分集合の列挙 =====
# N 個から「選ぶ / 選ばない」を全通り試す  O(2^N)、N <= 20 程度まで
# for chosen in all_subsets(a): ...      選んだ要素のリストを 2^N 通り列挙
# subset_sums(a)                         全部分集合の和のリスト（長さ 2^N）
#   半分全列挙: 前半と後半の subset_sums を作り、片方をソートして bisect で組み合わせる（N <= 40）
# for sub in submasks(mask): ...         mask の部分集合をすべて列挙（全 mask で合計 O(3^N)）
# 生のビット演算で書くなら: for mask in range(1 << n): if mask >> i & 1: ...
# 順列全探索は itertools.permutations(range(n))（N <= 8〜10 程度まで）
