from collections import deque
import numpy as np
from scipy.optimize import linear_sum_assignment

INF = 10**9
PASSABLE = {
    ".",
    "@",
    "S",
}


def parse_regions(text):
    blocks = text.strip().split("\n\n")
    return [[line for line in block.splitlines() if line.strip()] for block in blocks]


def bfs_distances(grid, start):
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    sr, sc = start
    dist[sr][sc] = 0
    queue = deque([(sr, sc)])

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and dist[nr][nc] == -1
                and grid[nr][nc] in PASSABLE
            ):
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


def solve_region(grid):
    robots, shelters = [], []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.append((r, c))

    if len(robots) > len(shelters):
        raise ValueError("more robots than shelters in region")
    cost = np.full((len(robots), len(shelters)), INF, dtype=np.int64)
    for i, robot in enumerate(robots):
        dist = bfs_distances(grid, robot)
        for j, (sr, sc) in enumerate(shelters):
            d = dist[sr][sc]
            if d != -1:
                cost[i, j] = d

    row_ind, col_ind = linear_sum_assignment(cost)
    total = int(cost[row_ind, col_ind].sum())
    if total >= INF:
        raise ValueError("no valid assignment exists for this region")
    return total


def main():
    with open("input.txt") as f:
        text = f.read()

    result = 1
    for idx, grid in enumerate(parse_regions(text), start=1):
        moves = solve_region(grid)
        print(f"Region {idx}: {moves} instructions")
        result *= moves

    print(f"Product: {result}")


if __name__ == "__main__":
    main()
