# knights_tour.py

def knights_tour(N, start=(0,0)):
    board = [[-1]*N for _ in range(N)]
    moves = [(2,1),(1,2),(-1,2),(-2,1),(-2,-1),(-1,-2),(1,-2),(2,-1)]
    board[start[0]][start[1]] = 0

    def valid(r,c):
        return 0<=r<N and 0<=c<N and board[r][c]==-1

    def backtrack(r,c,step):
        if step == N*N-1:
            return True
        for dr,dc in moves:
            nr, nc = r+dr, c+dc
            if valid(nr,nc):
                board[nr][nc] = step+1
                if backtrack(nr,nc,step+1):
                    return True
                board[nr][nc] = -1
        return False

    if backtrack(start[0], start[1], 0):
        return board
    return None

if __name__ == "__main__":
    N = 5
    tour = knights_tour(N, (0,0))
    if tour:
        for row in tour:
            print(' '.join(f"{v:2}" for v in row))
    else:
        print("No tour found.")
