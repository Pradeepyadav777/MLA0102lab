# water_jug_problem.py
from collections import deque

def water_jug_problem():
    start = (0, 0)
    goal = (2, 0)
    maxA, maxB = 4, 3
    visited = set()
    queue = deque([(start, [])])

    while queue:
        (a, b), path = queue.popleft()
        if (a, b) == goal:
            for step in path + [(a, b)]:
                print(step)
            return
        if (a, b) in visited:
            continue
        visited.add((a, b))

        # Possible actions
        moves = [
            (maxA, b),  # fill 4
            (a, maxB),  # fill 3
            (0, b),     # empty 4
            (a, 0),     # empty 3
            (a - min(a, maxB - b), b + min(a, maxB - b)),  # pour 4→3
            (a + min(b, maxA - a), b - min(b, maxA - a))   # pour 3→4
        ]
        for m in moves:
            queue.append((m, path + [(a, b)]))

if __name__ == "__main__":
    print("Steps to get 2 gallons in the 4-gallon jug:")
    water_jug_problem()
