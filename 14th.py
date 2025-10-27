# vacuum_grid.py
from collections import deque

def bfs_to_nearest_dirty(grid, start):
    R, C = len(grid), len(grid[0])
    q = deque([(start, [])])
    seen = {start}
    while q:
        (r,c), path = q.popleft()
        if grid[r][c]:
            return path + [(r,c)]
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0<=nr<R and 0<=nc<C and (nr,nc) not in seen:
                seen.add((nr,nc))
                q.append(((nr,nc), path+[(nr,nc)]))
    return None

def clean_all(grid, start):
    cur = start
    path = []
    while any(any(row) for row in grid):
        p = bfs_to_nearest_dirty(grid, cur)
        if not p:
            break
        for pos in p:
            path.append(pos)
            cur = pos
        r,c = cur
        grid[r][c] = False
    return path

if __name__ == "__main__":
    grid = [
        [True, False, True],
        [False, True, False],
        [True, False, True]
    ]
    start = (1,1)
    steps = clean_all(grid, start)
    print("Cleaning path:", steps)
