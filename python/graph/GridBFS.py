from collections import deque


def grid_bfs(grid, sy, sx, wall="#"):
    h = len(grid)
    w = len(grid[0])
    dist = [[-1] * w for _ in range(h)]
    dist[sy][sx] = 0
    q = deque([(sy, sx)])
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny = y + dy
            nx = x + dx
            if 0 <= ny < h and 0 <= nx < w and dist[ny][nx] == -1 and grid[ny][nx] != wall:
                dist[ny][nx] = dist[y][x] + 1
                q.append((ny, nx))
    return dist

# ===== グリッド BFS（迷路の最短手数） =====
# 上下左右に 1 マスずつ動けるグリッドで、(sy, sx) から各マスへの最短手数を求める  O(HW)
# grid = [input() for _ in range(H)]       文字列のリストでもリストのリストでもよい
# dist = grid_bfs(grid, sy, sx)            dist[y][x] = 最短手数。行けないマスは -1
# dist = grid_bfs(grid, sy, sx, wall="X")  壁の文字を変える
# 8 方向にしたいときはタプルに (1, 1), (1, -1), (-1, 1), (-1, -1) を足す
