N = 8

def print_solution(board):
    for row in board:
        print(" ".join("Q" if col else "." for col in row))
    print()

def is_safe(board, row, col):
    for i in range(row):
        if board[i][col]: return False
        if col - (row - i) >= 0 and board[i][col - (row - i)]: return False
        if col + (row - i) < N and board[i][col + (row - i)]: return False
    return True

def solve_n_queens(board, row=0):
    if row == N:
        print_solution(board)
        return True
    for col in range(N):
        if is_safe(board, row, col):
            board[row][col] = True
            solve_n_queens(board, row + 1)
            board[row][col] = False
    return False

board = [[False] * N for _ in range(N)]
solve_n_queens(board)
