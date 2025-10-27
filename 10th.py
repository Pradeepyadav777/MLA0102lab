# checkers_ai.py
import math

def print_board(board):
    for row in board:
        print(" ".join(row))
    print()

def evaluate(board):
    score = 0
    for r in board:
        for c in r:
            if c == 'B': score += 1
            elif c == 'W': score -= 1
    return score

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0:
        return evaluate(board), None
    moves = get_moves(board, 'B' if maximizing else 'W')
    if not moves:
        return evaluate(board), None
    best = None
    if maximizing:
        max_eval = -math.inf
        for move in moves:
            new_board = make_move(board, move)
            val, _ = minimax(new_board, depth-1, alpha, beta, False)
            if val > max_eval:
                max_eval, best = val, move
            alpha = max(alpha, val)
            if beta <= alpha:
                break
        return max_eval, best
    else:
        min_eval = math.inf
        for move in moves:
            new_board = make_move(board, move)
            val, _ = minimax(new_board, depth-1, alpha, beta, True)
            if val < min_eval:
                min_eval, best = val, move
            beta = min(beta, val)
            if beta <= alpha:
                break
        return min_eval, best

# simplified move generation
def get_moves(board, player):
    moves = []
    direction = -1 if player == 'B' else 1
    for r in range(6):
        for c in range(6):
            if board[r][c] == player:
                for dc in [-1, 1]:
                    nr, nc = r + direction, c + dc
                    if 0 <= nr < 6 and 0 <= nc < 6 and board[nr][nc] == '.':
                        moves.append(((r, c), (nr, nc)))
    return moves

def make_move(board, move):
    new_board = [row[:] for row in board]
    (r1, c1), (r2, c2) = move
    new_board[r2][c2] = new_board[r1][c1]
    new_board[r1][c1] = '.'
    return new_board

if __name__ == "__main__":
    board = [['.']*6 for _ in range(6)]
    for i in range(6):
        if i % 2 == 1:
            board[0][i] = 'B'
            board[5][i] = 'W'
    print_board(board)
    _, move = minimax(board, 3, -math.inf, math.inf, True)
    print("Best move for B:", move)
