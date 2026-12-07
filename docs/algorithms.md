# AtCoder ABC 重要アルゴリズム解説

ABC でよく出るアルゴリズムの「考え方」をまとめたページです。実際に貼るコードは各セクションのリンク先（`python/` 以下）にあります。

難易度の目安: ⭐ 灰・茶 / ⭐⭐ 緑 / ⭐⭐⭐ 水色 / ⭐⭐⭐⭐ 青以上

## 目次

1. [全探索](#1-全探索)
2. [累積和](#2-累積和)
3. [二分探索](#3-二分探索)
4. [ソートの応用](#4-ソートの応用)
5. [グラフ探索 BFS / DFS](#5-グラフ探索-bfs--dfs)
6. [最短経路（ダイクストラ・ベルマンフォード・ワーシャルフロイド）](#6-最短経路)
7. [Union-Find](#7-union-find)
8. [動的計画法 (DP)](#8-動的計画法-dp)
9. [貪欲法](#9-貪欲法)
10. [数学](#10-数学)
11. [文字列](#11-文字列)
12. [セグメント木 / BIT](#12-セグメント木--bit)
13. [トポロジカルソート・強連結成分分解](#13-トポロジカルソート強連結成分分解)
14. [最小全域木](#14-最小全域木)
15. [しゃくとり法](#15-しゃくとり法)
16. [いもす法](#16-いもす法)
17. [木のアルゴリズム（LCA・直径・木 DP）](#17-木のアルゴリズム)
18. [ダブリング・行列累乗](#18-ダブリング行列累乗)
19. [最大流](#19-最大流)

---

## 1. 全探索

⭐ 灰〜茶 / [BitBruteForce.py](../python/search/BitBruteForce.py)

すべての候補を試す方法。まず「全部試すと何通りか」を数え、間に合うなら全探索するのが基本です。

| 種類 | 使いどころ | 計算量 |
| --- | --- | --- |
| ループ全探索 | 変数が 1〜3 個で範囲が小さい | O(N)〜O(N^3) |
| ビット全探索 | N 個を「選ぶ / 選ばない」で全列挙 | O(2^N) |
| 順列全探索 | N 個の並び順を全列挙（`itertools.permutations`） | O(N!) |
| 半分全列挙 | N ≤ 40 で部分集合の和など | O(2^(N/2) log) |

ビット全探索は `mask >> i & 1` が 1 なら「i 番目を選ぶ」と読みます。

典型問題: ABC 128 C - Switches / ABC 145 C - Average Length（順列全探索）

## 2. 累積和

⭐⭐ 茶〜緑 / [PrefixSum.py](../python/array/PrefixSum.py)

先頭からの和 `s[i] = a[0] + ... + a[i-1]` を前計算しておくと、区間 `[l, r)` の和が `s[r] - s[l]` で O(1) で求まります。`s[0] = 0` を先頭に置くのがコツです。

```
a = [3, 1, 4, 1, 5, 9, 2, 6]
s = [0, 3, 4, 8, 9, 14, 23, 25, 31]
a[2..4] の和 = s[5] - s[2] = 14 - 4 = 10   (4 + 1 + 5)
```

2 次元でも同様に、長方形の和を O(1) で求められます（包除原理で 4 つの値を足し引きする）。

典型問題: ABC 084 D - 2017-like Number / ABC 122 C - GeT AC

## 3. 二分探索

⭐⭐ 緑〜水色 / [BinarySearch.py](../python/search/BinarySearch.py)

「x で条件を満たすか」が x について単調（ある境目から先はずっと OK）なら、境目を O(log 範囲) 回の判定で見つけられます。

- ソート済み配列の中を探す: `bisect_left(a, x)`（x 以上の最初の位置）、`bisect_right(a, x)`（x より大きい最初の位置）
- 答えで二分探索: 「答えが x 以下にできるか？」の判定関数を作って境目を探す

`ok` と `ng` を持って `abs(ok - ng) > 1` の間ループする書き方（めぐる式）にすると、境界のバグが起きにくくなります。

典型問題: ABC 146 C - Buy an Integer / ABC 077 C - Snuke Festival

## 4. ソートの応用

⭐ 灰〜茶

ソートすると貪欲法や二分探索が使えるようになる場面が多いです。

```python
data.sort(key=lambda x: (x[0], -x[1]))        # 第 1 キー昇順、第 2 キー降順
words.sort(key=len)                           # 長さ順
nums.sort(key=cmp_to_key(lambda a, b: -1 if str(a) + str(b) > str(b) + str(a) else 1))  # 独自比較
```

典型問題: ABC 088 B - Card Game for Two / ABC 113 C - ID

## 5. グラフ探索 BFS / DFS

⭐⭐ 緑 / [BFS.py](../python/graph/BFS.py)・[GridBFS.py](../python/graph/GridBFS.py)・[ZeroOneBFS.py](../python/graph/ZeroOneBFS.py)

- **BFS（幅優先探索）**: キューを使い、近い頂点から順に調べる。辺の重みがすべて同じなら最短距離が求まる
- **DFS（深さ優先探索）**: 行けるところまで進んでから戻る。連結判定・経路の列挙・木の走査に使う
- **0-1 BFS**: 重み 0 の辺は deque の先頭、重み 1 の辺は末尾に入れる BFS

|  | BFS | DFS |
| --- | --- | --- |
| 最短距離 | ✅ | ❌ |
| 連結成分 | ✅ | ✅ |
| 経路の全列挙 | ❌ | ✅ |

Python の再帰 DFS は遅く、深さ制限にも引っかかりやすいので、連結判定は BFS か Union-Find、木の走査は [TreeOrder.py](../python/graph/TreeOrder.py) を使うのがおすすめです。

典型問題: ABC 007 C - 幅優先探索 / ABC 088 D - Grid Repainting / ABC 213 E - Stronger Takahashi（0-1 BFS）

## 6. 最短経路

⭐⭐⭐ 水色 / [Dijkstra.py](../python/graph/Dijkstra.py)・[BellmanFord.py](../python/graph/BellmanFord.py)・[WarshallFloyd.py](../python/graph/WarshallFloyd.py)

| アルゴリズム | 用途 | 計算量 |
| --- | --- | --- |
| ダイクストラ | 1 つの始点から、重み 0 以上 | O((V + E) log V) |
| ベルマンフォード | 1 つの始点から、負の辺あり・負閉路検出 | O(VE) |
| ワーシャルフロイド | 全頂点の組 | O(V^3) |

ダイクストラの流れ:

1. 始点の距離を 0、ほかを ∞ にする
2. ヒープから距離が最小の頂点を取り出す（すでに確定していたら飛ばす）
3. その頂点から出る辺で、より短くなる頂点の距離を更新してヒープに入れる
4. ヒープが空になるまで繰り返す

典型問題: ABC 035 D - トレジャーハント（ダイクストラ）/ ABC 061 D - Score Attack（ベルマンフォード）/ ABC 012 D - バスと避けられない運命（ワーシャルフロイド）

## 7. Union-Find

⭐⭐⭐ 水色 / [UnionFind.py](../python/data_structure/UnionFind.py)・[WeightedUnionFind.py](../python/data_structure/WeightedUnionFind.py)

グループの合体と「同じグループか？」の判定をほぼ O(1) で行うデータ構造です。各要素が親を指す木で、根が同じなら同じグループです。経路圧縮とサイズによる併合で高速になります。

重み付き Union-Find は「y は x より w 大きい」という情報を持てる拡張版で、情報の矛盾判定に使います。

典型問題: ABC 075 C - Bridge / ABC 177 D - Friends / ABC 087 D - People on a Line（重み付き）

## 8. 動的計画法 (DP)

⭐⭐⭐ 水色〜 / [Knapsack.py](../python/dp/Knapsack.py)・[LIS.py](../python/dp/LIS.py)・[LCS.py](../python/dp/LCS.py)・[BitDP.py](../python/dp/BitDP.py)・[DigitDP.py](../python/dp/DigitDP.py)

小さい部分問題の答えを表に記録し、それを使って大きい問題を解きます。「dp[i] = 〇〇まで考えたときの最適値」の **〇〇** を決めるのが一番大事です。

| 種類 | 状態 | 例 |
| --- | --- | --- |
| ナップサック | dp[重さ] = 価値の最大 | EDPC D, E |
| LIS | 長さ k の増加列の末尾の最小値 | O(N log N) |
| LCS・編集距離 | dp[i][j] = s の i 文字目・t の j 文字目まで | EDPC F |
| 区間 DP | dp[l][r] = 区間 [l, r) の最適値。長さの短い順に計算 | EDPC N - Slimes |
| bit DP | dp[集合][最後の頂点] | ABC 180 E |
| 桁 DP | dp[桁][N 以下が確定したか][条件] | EDPC S |

区間 DP の型:

```python
for length in range(2, n + 1):
    for l in range(n - length + 1):
        r = l + length
        dp[l][r] = min(dp[l][k] + dp[k][r] for k in range(l + 1, r)) + cost(l, r)
```

典型問題: [Educational DP Contest](https://atcoder.jp/contests/dp) の A〜Z が網羅的でおすすめです。

## 9. 貪欲法

⭐⭐ 茶〜緑 / [IntervalScheduling.py](../python/misc/IntervalScheduling.py)

その場その場で一番よいものを選ぶ方法です。正しいことを確かめてから使い、反例があれば DP に切り替えます。

- ソート + 貪欲: 区間スケジューリング（終わる時刻が早い順に選ぶ）
- ヒープ + 貪欲: 常に最小 / 最大のものを取り出して処理する（`heapq`）

典型問題: ABC 103 D - Islands War / ABC 137 D - Summer Vacation（ヒープ）

## 10. 数学

⭐⭐ 茶〜水色 / [math/](../python/math/)

| やりたいこと | 使うもの |
| --- | --- |
| 最大公約数・最小公倍数 | `math.gcd(a, b)`, `math.lcm(a, b)` |
| n 以下の素数を全部 | エラトステネスの篩 [Sieve.py](../python/math/Sieve.py)  O(N log log N) |
| 1 つの数の素因数分解・約数 | 試し割り [Factorize.py](../python/math/Factorize.py)  O(√N) |
| 10^18 の素数判定・素因数分解 | [PollardRho.py](../python/math/PollardRho.py) |
| a^b mod m | `pow(a, b, m)`（繰り返し二乗法） |
| nCr mod p | 階乗の前計算 [Combination.py](../python/math/Combination.py)（フェルマーの小定理で逆元） |
| ax + by = gcd、逆元、連立合同式 | [ExtGCD.py](../python/math/ExtGCD.py) |
| 線形漸化式の第 k 項 | [MatrixPow.py](../python/math/MatrixPow.py) |

**包除原理**: 「A または B」の個数 = |A| + |B| − |A ∩ B|。例えば 1〜N の 2 または 3 の倍数は `N//2 + N//3 - N//6` 個です。

典型問題: ABC 084 D（篩）/ ABC 052 C - Factors of Factorial（素因数分解）/ ABC 145 D - Knight（nCr）/ ABC 186 E - Throne（逆元・ExtGCD）

## 11. 文字列

⭐⭐ 緑〜水色 / [strings/](../python/strings/)

```python
s[::-1]            # 逆順
s[2:5]             # 部分文字列
s.count("ab")      # 出現回数（重なりなし）
s.find("ab")       # 最初の出現位置（無ければ -1）
"".join(lst)       # リストを結合
```

| アルゴリズム | できること | 計算量 |
| --- | --- | --- |
| Z アルゴリズム | 各位置からの最長共通接頭辞 | O(N) |
| KMP | パターンの全出現位置・最小周期 | O(N + M) |
| ローリングハッシュ | 部分文字列の一致判定 | 前計算 O(N)、判定 O(1) |
| Manacher | 回文半径・最長回文 | O(N) |
| ランレングス圧縮 | 連続する同じ文字をまとめる | O(N) |

典型問題: ABC 141 E - Who Says a Pun?（Z / ハッシュ）/ ABC 019 B（ランレングス）

## 12. セグメント木 / BIT

⭐⭐⭐⭐ 青以上 / [BIT.py](../python/data_structure/BIT.py)・[SegTree.py](../python/data_structure/SegTree.py)・[LazySegTree.py](../python/data_structure/LazySegTree.py)・[SegmentTree.py](../python/data_structure/SegmentTree.py)・[SparseTable.py](../python/data_structure/SparseTable.py)

| データ構造 | 更新 | 取得 | 特徴 |
| --- | --- | --- | --- |
| BIT | 1 点に加算 | 区間和 | 短くて速い。転倒数・k 番目の値 |
| セグメント木 | 1 点を変更 | 区間の op（和・min・max・gcd など） | 結合法則を満たす演算なら何でも |
| 遅延セグメント木 | 区間に作用 | 区間の op | 区間加算 + 区間 min など |
| Sparse Table | なし（静的） | 区間 min / max | 取得が O(1) |

値が大きいときは [座標圧縮](../python/array/CoordinateCompress.py) してから BIT に載せるのが定番です。

典型問題: ABC 185 F - Range Xor Query（セグ木）/ ABC 190 F - Shift and Inversions（BIT・転倒数）/ ABC 157 E - Simple String Queries

## 13. トポロジカルソート・強連結成分分解

⭐⭐⭐ 水色 / [TopologicalSort.py](../python/graph/TopologicalSort.py)・[SCC.py](../python/graph/SCC.py)

**トポロジカルソート**は、有向グラフの頂点を「辺 u → v なら u が先」の順に並べます。入次数 0 の頂点から順に取り出すカーン法を使います。全頂点を並べられなければ閉路があります。並べた順に DP をすると DAG 上の DP になります。

**強連結成分分解**は、互いに行き来できる頂点をまとめます。まとめた後のグラフは DAG になります。

典型問題: ABC 223 D - Restricted Permutation / ABC 139 E - League / ABC 245 F - Endless Walk（SCC）

## 14. 最小全域木

⭐⭐⭐ 水色 / [Kruskal.py](../python/graph/Kruskal.py)

すべての頂点を N − 1 本の辺でつなぎ、コストの合計を最小にする木です。クラスカル法は、辺をコストの小さい順に見て、Union-Find で閉路ができない辺だけを採用します。

典型問題: ABC 065 D - Built? / ABC 218 E - Destruction

## 15. しゃくとり法

⭐⭐ 緑 / [TwoPointers.py](../python/search/TwoPointers.py)

左端 l と右端 r を同じ方向にだけ動かすことで、O(N^2) の区間探索を O(N) にします。

- 区間を広げるほど条件が「悪く」なり、縮めると「良く」なる単調性があるときに使える
- 右端を 1 つ伸ばす → 条件を破っている間は左端を縮める → 答えを更新

典型問題: ABC 130 D - Enough Array / ABC 038 C - 単調増加 / ABC 098 D - Xor Sum 2

## 16. いもす法

⭐⭐ 緑 / [Imos.py](../python/array/Imos.py)

「区間 [l, r) に x を足す」を `diff[l] += x`, `diff[r] -= x` で予約しておき、最後に累積和を取ると全区間の加算結果が O(N) でまとめて求まります。2 次元では長方形の 4 隅に ±x を置きます。

典型問題: ABC 183 D - Water Heater / ABC 035 C - オセロ

## 17. 木のアルゴリズム

⭐⭐⭐ 水色 / [TreeOrder.py](../python/graph/TreeOrder.py)・[TreeDiameter.py](../python/graph/TreeDiameter.py)・[LCA.py](../python/graph/LCA.py)

- **木 DP**: 根から近い順の頂点列を作り、逆順に回すと「子 → 親」の順で計算できる（再帰なし）
- **木の直径**: 適当な頂点から最も遠い頂点 a、a から最も遠い頂点 b を取ると a-b が直径
- **LCA**: ダブリングで 2^k 個上の祖先を前計算し、2 頂点の共通祖先と距離を O(log N) で求める

典型問題: ABC 014 D - 閉路（LCA）/ ABC 220 F - Distance Sums 2（全方位木 DP）/ ABC 209 D - Collision（深さの偶奇）

## 18. ダブリング・行列累乗

⭐⭐⭐ 水色 / [Doubling.py](../python/misc/Doubling.py)・[MatrixPow.py](../python/math/MatrixPow.py)

k が 10^18 のように巨大でも、「2^i 回先」を前計算しておけば k を 2 進数で分解して O(log k) で答えられます。線形漸化式なら行列の累乗で同じことができます。

典型問題: ABC 167 D - Teleporter / ABC 241 E - Putting Candies

## 19. 最大流

⭐⭐⭐⭐ 青以上 / [MaxFlow.py](../python/graph/MaxFlow.py)

容量付きの有向グラフで、s から t へ流せる最大量を求めます（Dinic 法）。最大流 = 最小カットなので、「何本か切って分断する最小コスト」も同じ値です。二部マッチングは、始点 → 左 → 右 → 終点に容量 1 の辺を張って最大流を求めます。

典型問題: ABC 010 D - 浮気予防 / ABC 091 C - 2D Plane 2N Points（二部マッチング）
