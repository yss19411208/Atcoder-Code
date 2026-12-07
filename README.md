# Atcoder-Code

AtCoder（主に ABC）で使う Python のアルゴリズム・データ構造のライブラリです。
必要なファイルの中身をコピーして、提出コードに貼り付けて使います。

- 1 ファイル = 1 アルゴリズム。ほかのファイルに依存しないので、そのまま貼れます
- コードの中には余計なコメントを書かず、**使い方の説明は各ファイルの最後**にまとめています
- ファイルを追加して push すると、GitHub Actions が **テスト → README の一覧 → VS Code スニペット** を自動で更新します
- アルゴリズムの考え方の解説は [docs/algorithms.md](docs/algorithms.md) にあります

## 使い方

### 1. GitHub からコピーする

下の一覧からファイルを開き、Raw ボタンかコピーボタンで中身を取ってきて提出コードに貼ります。
提出コードの先頭には [python/library.py](python/library.py)（よく使う import と高速入力）を貼るのがおすすめです。

### 2. VS Code のスニペットで呼び出す

このリポジトリを clone すると、`.vscode/atcoder.code-snippets` が入っています。

- このフォルダを VS Code で開いて作業する場合: そのまま使えます
- 別のフォルダで解く場合: 一度だけ次を実行すると、どのフォルダでも使えるようになります

```powershell
python tools/install_snippets.py
```

Python ファイルの中で、一覧の「スニペット」列の名前（例: `dijkstra`、`unionfind`、`segtree`）を入力して Tab / Enter を押すと、そのファイルの中身がまるごと挿入されます。
ライブラリが増えたら `git pull` してからもう一度 `install_snippets.py` を実行してください。

## 共通の約束

| 項目 | 約束 |
| --- | --- |
| 添字 | 0 始まり |
| 区間 | 半開区間 `[l, r)`（**SegmentTree.py だけは両端を含む `[l, r]`**） |
| グラフ | 隣接リスト `g = [[] for _ in range(n)]`。重み付きは `g[a].append((b, cost))` |
| 到達不能・無限大 | `1 << 60`（BFS は `-1`、ベルマンフォードは `float("inf")`） |
| 提出 | 基本は **PyPy** が速い。numpy を使うときは CPython |

## セグメント木の選び方

どれも「最初に配列を入れる → 操作する → `to_list()` で操作後の配列を取り出す」ができます。

| やりたいこと | 使うもの | 書き方の例 |
| --- | --- | --- |
| 区間に加算・乗算・代入して、区間の和・最小・最大を見る | [SegmentTree.py](python/data_structure/SegmentTree.py)（区間は `[l, r]`） | `st = SegmentTree(a)`, `st.range_add(l, r, v)`, `st.get_sum(l, r)` |
| 上と同じで和を mod で取る | 同上 | `st = SegmentTree(a, 998244353)`, `st.range_affine(l, r, b, c)` |
| 1 点を書き換えて区間の和・最小・最大 | [SegTree.py](python/data_structure/SegTree.py) | `st = SegTree.range_min(a)`, `st[i] = x`, `st.prod(l, r)` |
| 1 点を書き換えて区間の GCD・XOR など自由な演算 | 同上 | `st = SegTree(math.gcd, 0, a)` |
| 区間に加算 / 代入して区間の最小・最大 | [LazySegTree.py](python/data_structure/LazySegTree.py) | `st = LazySegTree.range_add_min(a)`, `st.apply(l, r, v)` |
| 区間への自由な作用と自由な演算 | 同上 | `LazySegTree(op, e, mapping, composition, id_, a)` |
| 1 点に加算して区間和（最速） | [BIT.py](python/data_structure/BIT.py) | `bit = BIT(a)`, `bit.add(i, x)`, `bit.range_sum(l, r)` |

```python
st = SegmentTree([5, 3, 8, 1])
st.range_add(0, 2, 10)     # [15, 13, 18, 1]
st.range_set(3, 3, 7)      # [15, 13, 18, 7]
st.range_mul(1, 2, 2)      # [15, 26, 36, 7]
print(st.get_max(0, 3))    # 36
print(st.to_list())        # [15, 26, 36, 7]
```

## フォルダ構成

```
Atcoder-Code/
├── python/
│   ├── library.py          提出用テンプレート（import と高速入力）
│   ├── data_structure/     データ構造（Union-Find, BIT, セグ木 など）
│   ├── graph/              グラフ（BFS, ダイクストラ, LCA, 最大流 など）
│   ├── math/               数学（素数, 組み合わせ, 拡張ユークリッド など）
│   ├── dp/                 動的計画法（ナップサック, LIS, bit DP など）
│   ├── search/             探索（二分探索, ビット全探索, しゃくとり法 など）
│   ├── array/              配列・区間（累積和, いもす法, 座標圧縮 など）
│   ├── strings/            文字列（Z アルゴリズム, ローリングハッシュ など）
│   └── misc/               その他（ダブリング, 区間スケジューリング など）
├── tests/                  動作確認用のテスト（push のたびに自動実行）
├── tools/
│   ├── build.py            README の一覧とスニペットを生成
│   ├── run_tests.py        テストを実行
│   └── install_snippets.py スニペットを VS Code のユーザー設定にコピー
├── docs/algorithms.md      アルゴリズムの解説
├── .vscode/atcoder.code-snippets   自動生成されるスニペット（手で編集しない）
└── .github/workflows/update.yml    自動更新の設定
```

## ライブラリ一覧

<!-- LIBRARY-INDEX:START -->

現在 **50 個** のファイルがあります（この一覧は GitHub Actions が自動で更新します）。


### 提出用テンプレート　`python/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [library.py](python/library.py) | 提出用テンプレート（よく使う import と高速入力） | `library` |

### データ構造　`python/data_structure/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [BIT.py](python/data_structure/BIT.py) | BIT（Fenwick Tree） | `bit` |
| [LazySegTree.py](python/data_structure/LazySegTree.py) | 遅延セグメント木（汎用・区間更新 / 区間取得） | `lazysegtree` |
| [SegmentTree.py](python/data_structure/SegmentTree.py) | 遅延セグメント木（区間加算・乗算・代入・アフィン変換 / 区間和・最小・最大・配列の取り出し） | `segmenttree` |
| [SegTree.py](python/data_structure/SegTree.py) | セグメント木（汎用・1 点更新 / 区間取得） | `segtree` |
| [SortedMultiset.py](python/data_structure/SortedMultiset.py) | SortedMultiset（順序付き多重集合） | `sortedmultiset` |
| [SparseTable.py](python/data_structure/SparseTable.py) | Sparse Table（静的な区間最小・最大） | `sparsetable` |
| [UnionFind.py](python/data_structure/UnionFind.py) | Union-Find（素集合データ構造） | `unionfind` |
| [WeightedUnionFind.py](python/data_structure/WeightedUnionFind.py) | 重み付き Union-Find（ポテンシャル付き） | `weightedunionfind` |

### グラフ　`python/graph/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [BellmanFord.py](python/graph/BellmanFord.py) | ベルマンフォード法（負の辺がある最短経路・負閉路検出） | `bellmanford` |
| [BFS.py](python/graph/BFS.py) | BFS（幅優先探索・重みなし最短距離） | `bfs` |
| [Dijkstra.py](python/graph/Dijkstra.py) | ダイクストラ法（重み付き単一始点最短経路） | `dijkstra` |
| [GridBFS.py](python/graph/GridBFS.py) | グリッド BFS（迷路の最短手数） | `gridbfs` |
| [Kruskal.py](python/graph/Kruskal.py) | クラスカル法（最小全域木） | `kruskal` |
| [LCA.py](python/graph/LCA.py) | LCA（最小共通祖先・ダブリング） | `lca` |
| [MaxFlow.py](python/graph/MaxFlow.py) | 最大流（Dinic 法） | `maxflow` |
| [SCC.py](python/graph/SCC.py) | 強連結成分分解（SCC） | `scc` |
| [TopologicalSort.py](python/graph/TopologicalSort.py) | トポロジカルソート（カーン法） | `topologicalsort` |
| [TreeDiameter.py](python/graph/TreeDiameter.py) | 木の直径 | `treediameter` |
| [TreeOrder.py](python/graph/TreeOrder.py) | 木の走査順（再帰なしの木 DP 用） | `treeorder` |
| [WarshallFloyd.py](python/graph/WarshallFloyd.py) | ワーシャルフロイド法（全点対最短経路） | `warshallfloyd` |
| [ZeroOneBFS.py](python/graph/ZeroOneBFS.py) | 0-1 BFS（重みが 0 か 1 の最短距離） | `zeroonebfs` |

### 数学　`python/math/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [BaseConvert.py](python/math/BaseConvert.py) | N 進数変換 | `baseconvert` |
| [Combination.py](python/math/Combination.py) | 二項係数 nCr mod p（階乗の前計算） | `combination` |
| [ExtGCD.py](python/math/ExtGCD.py) | 拡張ユークリッドの互除法・逆元・中国剰余定理 | `extgcd` |
| [Factorize.py](python/math/Factorize.py) | 素因数分解・約数列挙・オイラーの φ 関数 | `factorize` |
| [FloorSum.py](python/math/FloorSum.py) | floor_sum（床関数の和） | `floorsum` |
| [MatrixPow.py](python/math/MatrixPow.py) | 行列累乗（線形漸化式の高速計算） | `matrixpow` |
| [PollardRho.py](python/math/PollardRho.py) | ミラーラビン素数判定・ポラード・ロー素因数分解 | `pollardrho` |
| [Sieve.py](python/math/Sieve.py) | エラトステネスの篩（素数列挙・高速素因数分解） | `sieve` |

### 動的計画法 (DP)　`python/dp/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [BitDP.py](python/dp/BitDP.py) | bit DP（巡回セールスマン問題） | `bitdp` |
| [DigitDP.py](python/dp/DigitDP.py) | 桁 DP（N 以下の数え上げ） | `digitdp` |
| [Knapsack.py](python/dp/Knapsack.py) | ナップサック DP | `knapsack` |
| [LCS.py](python/dp/LCS.py) | 最長共通部分列（LCS）・編集距離 | `lcs` |
| [LIS.py](python/dp/LIS.py) | 最長増加部分列（LIS） | `lis` |

### 探索　`python/search/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [BinarySearch.py](python/search/BinarySearch.py) | 二分探索（答えで二分探索・めぐる式） | `binarysearch` |
| [BitBruteForce.py](python/search/BitBruteForce.py) | ビット全探索・部分集合の列挙 | `bitbruteforce` |
| [TernarySearch.py](python/search/TernarySearch.py) | 三分探索（凸関数の最小値） | `ternarysearch` |
| [TwoPointers.py](python/search/TwoPointers.py) | しゃくとり法（Two Pointers） | `twopointers` |

### 配列・区間　`python/array/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [CoordinateCompress.py](python/array/CoordinateCompress.py) | 座標圧縮 | `coordinatecompress` |
| [Imos.py](python/array/Imos.py) | いもす法（区間への一括加算） | `imos` |
| [InversionCount.py](python/array/InversionCount.py) | 転倒数 | `inversioncount` |
| [PrefixSum.py](python/array/PrefixSum.py) | 累積和（1 次元・2 次元） | `prefixsum` |

### 文字列　`python/strings/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [KMP.py](python/strings/KMP.py) | KMP 法（接頭辞関数・パターン検索） | `kmp` |
| [Manacher.py](python/strings/Manacher.py) | Manacher 法（回文半径） | `manacher` |
| [RollingHash.py](python/strings/RollingHash.py) | ローリングハッシュ | `rollinghash` |
| [RunLength.py](python/strings/RunLength.py) | ランレングス圧縮 | `runlength` |
| [ZAlgorithm.py](python/strings/ZAlgorithm.py) | Z アルゴリズム | `zalgorithm` |

### その他　`python/misc/`

| ファイル | 内容 | スニペット |
| --- | --- | --- |
| [Doubling.py](python/misc/Doubling.py) | ダブリング（k 回先を高速に求める） | `doubling` |
| [IntervalScheduling.py](python/misc/IntervalScheduling.py) | 区間スケジューリング（貪欲法） | `intervalscheduling` |

<!-- LIBRARY-INDEX:END -->

## アルゴリズムを追加する方法

1. `python/<カテゴリ>/<名前>.py` を作る（新しいカテゴリはフォルダを作るだけで一覧に出ます）
2. 関数・クラスの中には余計なコメントを書かない
3. ファイルの最後に、次の形で説明を書く（この形式が無いと自動更新がエラーで止まります）

   ```python
   def solve(a):
       ...

   # ===== タイトル（README の一覧に表示される） =====
   # 何をするものか・計算量
   # solve(a)              使い方
   # 例: ABC 000 X - 問題名
   ```

4. できれば `tests/test_<カテゴリ>.py` にテストを書く（`python tools/run_tests.py` で確認）
5. commit して push する

push すると GitHub Actions が動き、テストが通れば README の一覧とスニペットが自動で更新されてコミットされます。
手元ですぐ反映したいときは `python tools/build.py` を実行してください。ファイル名（小文字）がスニペット名になるので、名前は重複しないようにします。

## アルゴリズム選択チートシート

| 問題の特徴 | 使うもの |
| --- | --- |
| N ≤ 20 くらいで全通り試したい | ビット全探索 / 順列全探索（`BitBruteForce.py`） |
| N ≤ 40 で部分集合の和 | 半分全列挙（`BitBruteForce.py` の `subset_sums`） |
| 区間の和を何度も聞かれる | 累積和（`PrefixSum.py`） |
| 区間に足す操作がたくさん → 最後に全体を見る | いもす法（`Imos.py`） |
| 「〇〇できる最小 / 最大の値」 | 答えで二分探索（`BinarySearch.py`） |
| 条件を満たす最長 / 最短の連続区間 | しゃくとり法（`TwoPointers.py`） |
| 最短経路（重みなし・グリッド） | BFS（`BFS.py` / `GridBFS.py`） |
| 最短経路（重み 0 / 1） | 0-1 BFS（`ZeroOneBFS.py`） |
| 最短経路（重み 0 以上） | ダイクストラ（`Dijkstra.py`） |
| 最短経路（負の辺あり） | ベルマンフォード（`BellmanFord.py`） |
| 全頂点間の最短経路（V ≤ 400） | ワーシャルフロイド（`WarshallFloyd.py`） |
| グループの合体・同じグループか | Union-Find（`UnionFind.py`） |
| 「A は B より x 大きい」の矛盾判定 | 重み付き Union-Find（`WeightedUnionFind.py`） |
| 全頂点を最小コストでつなぐ | クラスカル法（`Kruskal.py`） |
| 依存関係のある順番決め | トポロジカルソート（`TopologicalSort.py`） |
| 有向グラフのサイクルをまとめる | 強連結成分分解（`SCC.py`） |
| 木の 2 頂点の距離 | LCA（`LCA.py`） |
| 木 DP | 木の走査順（`TreeOrder.py`） |
| 流せる最大量・二部マッチング | 最大流（`MaxFlow.py`） |
| 値を更新しながら区間の和 / 最小 / 最大 | BIT / セグメント木（`BIT.py` / `SegTree.py`） |
| 区間に足しながら区間の和 / 最小 / 最大 | 遅延セグメント木（`LazySegTree.py` / `SegmentTree.py`） |
| 追加・削除しながら「x 以上の最小値」 | `SortedMultiset.py` |
| 部分問題の最適値 | DP（`dp/` フォルダ） |
| 素数・約数・素因数分解 | `Sieve.py` / `Factorize.py` / `PollardRho.py` |
| nCr mod p | `Combination.py` |
| k 回先（k が巨大） | ダブリング（`Doubling.py`） / 行列累乗（`MatrixPow.py`） |
| 文字列の一致判定 | ローリングハッシュ / Z アルゴリズム / KMP |

## 計算量の目安

1 秒で Python（CPython）はおよそ 10^7 回、PyPy はおよそ 10^8 回の単純な演算ができます。

| 計算量 | N の上限の目安 | 例 |
| --- | --- | --- |
| O(N!) | N ≤ 10 | 順列全探索 |
| O(2^N) | N ≤ 20 | ビット全探索 |
| O(N^3) | N ≤ 400 | ワーシャルフロイド・区間 DP |
| O(N^2) | N ≤ 3,000〜5,000 | 2 重ループ・LCS |
| O(N√N) | N ≤ 10^5 | 平方分割 |
| O(N log N) | N ≤ 2×10^5〜10^6 | ソート・ダイクストラ・セグ木 |
| O(N) | N ≤ 10^6〜10^7 | 累積和・しゃくとり法 |
| O(log N) | 制限なし | 二分探索・繰り返し二乗法 |
