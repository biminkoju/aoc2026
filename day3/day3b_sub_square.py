file = open("input.txt", "r")

grid = []

for line in file:
    grid.append(line.strip())

rows, cols = len(grid), len(grid[0])
total = 0

for r in range(rows):
    for c in range(cols):
        for n in range(2, min(rows - r, cols - c) + 1):
            top = [grid[r][c + i] for i in range(n - 1)]
            right = [grid[r + i][c + n - 1] for i in range(n - 1)]
            bottom = [grid[r + n - 1][c + n - 1 - i] for i in range(n - 1)]
            left = [grid[r + n - 1 - i][c] for i in range(n - 1)]

            for d in range(n - 1):
                if top[d] == right[d] == bottom[d] == left[d] == "#":
                    total += 1

print(total)
