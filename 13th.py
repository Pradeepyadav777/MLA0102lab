# tic_tac_toe.py
import math

def print_board(b):
    for i in range(0,9,3):
        print(' '.join(b[i:i+3]))
    print()

def winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in lines:
        if board[a] == board[b] == board[c] and board[a] != '.':
            return board[a]
    if '.' not in board:
        return 'draw'
    return None

def minimax(board, player):
    w = winner(board)
    if w == 'X': return 1, None
    if w == 'O': return -1, None
    if w == 'draw': return 0, None
    moves = [i for i, v in enumerate(board) if v=='.']
    if player == 'X':
        best_val, best_move = -math.inf, None
        for m in moves:
            b2 = board[:]; b2[m] = 'X'
            val,_ = minimax(b2, 'O')
            if val > best_val:
                best_val, best_move = val, m
        return best_val, best_move
    else:
        best_val, best_move = math.inf, None
        for m in moves:
            b2 = board[:]; b2[m] = 'O'
            val,_ = minimax(b2, 'X')
            if val < best_val:
                best_val, best_move = val, m
        return best_val, best_move

def play():
    board = ['.']*9
    human = 'O'
    ai = 'X'
    turn = 'X'
    while True:
        print_board(board)
        w = winner(board)
        if w:
            if w == 'draw':
                print("Draw.")
            else:
                print(f"{w} wins!")
            break
        if turn == human:
            move = int(input("Your move (0-8): "))
            if board[move] != '.': 
                print("Invalid move.")
                continue
            board[move] = human
            turn = ai
        else:
            _, mv = minimax(board, ai)
            print("AI moves at", mv)
            board[mv] = ai
            turn = human

if __name__ == "__main__":
    play()
