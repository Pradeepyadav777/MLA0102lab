# sudoku_solver.py

def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None

def valid(grid, r, c, val):
    if any(grid[r][i] == val for i in range(9)): return False
    if any(grid[i][c] == val for i in range(9)): return False
    br, bc = 3*(r//3), 3*(c//3)
    for i in range(br, br+3):
        for j in range(bc, bc+3):
            if grid[i][j] == val: return False
    return True

def solve(grid):
    empty = find_empty(grid)
    if not empty:
        return True
    r,c = empty
    for val in range(1,10):
        if valid(grid, r, c, val):
            grid[r][c] = val
            if solve(grid): return True
            grid[r][c] = 0
    return False

if __name__ == "__main__":
    puzzle = [
        [5,3,0,0,7,0,0,0,0],
        [6,0,0,1,9,5,0,0,0],
        [0,9,8,0,0,0,0,6,0],
        [8,0,0,0,6,0,0,0,3],
        [4,0,0,8,0,3,0,0,1],
        [7,0,0,0,2,0,0,0,6],
        [0,6,0,0,0,0,2,8,0],
        [0,0,0,4,1,9,0,0,5],
        [0,0,0,0,8,0,0,7,9]
    ]
    if solve(puzzle):
        for row in puzzle:
            print(row)
    else:
        print("No solution.")
