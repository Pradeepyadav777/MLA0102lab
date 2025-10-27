def move(puzzle, direction):
    i = puzzle.index(0)
    x, y = divmod(i, 3)
    if direction == 'up' and x > 0:
        puzzle[i], puzzle[i-3] = puzzle[i-3], puzzle[i]
    elif direction == 'down' and x < 2:
        puzzle[i], puzzle[i+3] = puzzle[i+3], puzzle[i]
    elif direction == 'left' and y > 0:
        puzzle[i], puzzle[i-1] = puzzle[i-1], puzzle[i]
    elif direction == 'right' and y < 2:
        puzzle[i], puzzle[i+1] = puzzle[i+1], puzzle[i]
    return puzzle

# Initial puzzle (0 = blank)
puzzle = [1, 2, 3,
          4, 0, 6,
          7, 5, 8]

print("Start:")
print(puzzle[0:3], "\n", puzzle[3:6], "\n", puzzle[6:9])

# Example moves
for d in ['down', 'right']:
    puzzle = move(puzzle, d)
    print("\nMove:", d)
    print(puzzle[0:3], "\n", puzzle[3:6], "\n", puzzle[6:9])
