# missionaries_cannibals.py
from collections import deque

def solve():
    start = (3,3,0)  # (M_left, C_left, boat_side) boat_side:0=left,1=right
    goal = (0,0,1)
    moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]
    q = deque([start])
    parent = {start: None}
    action = {start: None}

    while q:
        s = q.popleft()
        if s == goal:
            path = []
            cur = s
            while cur:
                path.append((cur, action[cur]))
                cur = parent[cur]
            return list(reversed(path))
        m, c, boat = s
        for dm, dc in moves:
            if boat == 0:
                nm, nc, nboat = m - dm, c - dc, 1
            else:
                nm, nc, nboat = m + dm, c + dc, 0
            if not (0 <= nm <= 3 and 0 <= nc <= 3):
                continue
            leftM, leftC = nm, nc
            rightM, rightC = 3-leftM, 3-leftC
            if (leftM > 0 and leftC > leftM) or (rightM > 0 and rightC > rightM):
                continue
            ns = (nm, nc, nboat)
            if ns not in parent:
                parent[ns] = s
                action[ns] = f"Move {dm}M {dc}C {'->' if boat==0 else '<-'}"
                q.append(ns)
    return None

if __name__ == "__main__":
    sol = solve()
    if sol:
        for state, act in sol:
            print(state, act)
    else:
        print("No solution found.")
