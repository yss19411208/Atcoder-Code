import sys
import string
from collections import deque, Counter, defaultdict
from itertools import accumulate, permutations, combinations, product, groupby
from functools import cache, cmp_to_key, reduce
from math import *
from bisect import *
from heapq import *
import numpy as np

sys.setrecursionlimit(10**6)
input = lambda: sys.stdin.readline().rstrip()
INF = 1 << 60
MOD = 998244353

# ===== 提出用テンプレート（よく使う import と高速入力） =====
# 提出ファイルの先頭にそのまま貼る。ライブラリ本体は各フォルダから必要なものだけ下に貼る
# deque               両端キュー（BFS など）            Counter      要素ごとの個数
# defaultdict         初期値付き辞書
# accumulate          累積和  list(accumulate(a, initial=0))
# permutations        順列全探索  combinations  組み合わせ全列挙  product  直積・ビット全探索の代わり
# groupby             ランレングス圧縮
# cache               メモ化再帰  @cache を関数の上に付ける
# cmp_to_key          独自比較でソート  reduce  畳み込み
# math                gcd / lcm / isqrt / comb / perm / factorial / sqrt / pi など
# bisect              二分探索  bisect_left(a, x) は x 以上の最初の位置
# heapq               優先度付きキュー（最小値）  heappush / heappop / heapify
# numpy               行列計算・大量の数値計算
# string              string.ascii_lowercase など
# input()             sys.stdin.readline を使った高速入力（末尾の改行は除去済み）
# INF = 1 << 60       大きな値の番兵（int なので float('inf') より速い）
# MOD = 998244353     よく使う素数 mod（問題によっては 10**9 + 7）
# 読み込み例  N = int(input())  /  A = list(map(int, input().split()))  /  S = input()
