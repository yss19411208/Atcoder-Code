def interval_scheduling(intervals):
    chosen = []
    last = None
    for l, r in sorted(intervals, key=lambda x: x[1]):
        if last is None or last <= l:
            chosen.append((l, r))
            last = r
    return chosen

# ===== 区間スケジューリング（貪欲法） =====
# 重ならないように選べる区間の最大個数を求める  O(N log N)
# intervals = [(l, r), ...]        半開区間 [l, r)（端点が接するのは OK）
# chosen = interval_scheduling(intervals)     選んだ区間のリスト。個数は len(chosen)
# 終わる時刻が早い順に、選べるものを貪欲に選ぶのが最適
# 閉区間 [l, r] で端点の共有も禁止なら、r + 1 を渡すか last <= l を last < l に変える
# 例: ABC 103 D - Islands War（区間の右端で切る、と考えると同じ形）
