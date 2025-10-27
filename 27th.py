# q_learning_gridworld.py
import random

def q_learning(grid_size=5, start=(0,0), goal=(4,4), obstacles=set(), episodes=500, alpha=0.5, gamma=0.9, eps=0.1):
    Q = {}
    actions = [(-1,0),(1,0),(0,-1),(0,1)]
    def valid(s):
        r,c = s
        if not (0<=r<grid_size and 0<=c<grid_size): return False
        if s in obstacles: return False
        return True
    def step(s,a):
        nr, nc = s[0]+a[0], s[1]+a[1]
        ns = (nr,nc) if valid((nr,nc)) else s
        reward = 100 if ns==goal else -1
        return ns, reward
    for r in range(grid_size):
        for c in range(grid_size):
            Q[(r,c)] = {a:0.0 for a in actions}
    for _ in range(episodes):
        s = start
        while s != goal:
            if random.random() < eps:
                a = random.choice(actions)
            else:
                a = max(Q[s], key=Q[s].get)
            ns, rwd = step(s,a)
            Q[s][a] += alpha * (rwd + gamma * max(Q[ns].values()) - Q[s][a])
            s = ns
    return Q

if __name__ == "__main__":
    Q = q_learning()
    # Print Q for start
    start = (0,0)
    print("Q-values at start:", Q[start])
