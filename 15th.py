# nqueens_hillclimb.py
import random

def cost(state):
    n = len(state)
    attacks = 0
    for i in range(n):
        for j in range(i+1, n):
            if state[i] == state[j] or abs(state[i]-state[j]) == abs(i-j):
                attacks += 1
    return attacks

def best_neighbor(state):
    n = len(state)
    curr = cost(state)
    best = curr
    best_state = state
    for col in range(n):
        for row in range(n):
            if row == state[col]: continue
            ns = state[:]; ns[col] = row
            c = cost(ns)
            if c < best:
                best, best_state = c, ns
    return best_state, best

def solve(N, restarts=50):
    best_overall = None
    best_cost = float('inf')
    for _ in range(restarts):
        state = [random.randrange(N) for _ in range(N)]
        while True:
            ns, nc = best_neighbor(state)
            if nc < cost(state):
                state = ns
            else:
                break
        c = cost(state)
        if c < best_cost:
            best_cost, best_overall = c, state
            if c == 0:
                break
    return best_overall, best_cost

if __name__ == "__main__":
    N = 8
    state, c = solve(N, restarts=100)
    print("Final cost:", c)
    print("Board:")
    for r in range(N):
        line = ""
        for col in range(N):
            line += "Q " if state[col]==r else ". "
        print(line)
