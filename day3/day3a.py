def count_squares(grid, allow_rotated):
    rows = len(grid)
    cols = len(grid[0])
    trees = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "#"
    }
    squares = set()

    for r, c in trees:
        for dr in range(-(rows - 1), rows):
            for dc in range(-(cols - 1), cols):
                if dr == 0 and dc == 0:
                    continue

                # Part 1 allows only horizontal or vertical sides.
                if not allow_rotated and dr != 0 and dc != 0:
                    continue

                # The second side is perpendicular to the first.
                vr, vc = dc, -dr

                corners = (
                    (r, c),
                    (r + dr, c + dc),
                    (r + dr + vr, c + dc + vc),
                    (r + vr, c + vc),
                )

                if all(point in trees for point in corners):
                    # The same square can be found from different corners.
                    squares.add(tuple(sorted(corners)))

    return len(squares)


with open("input.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

print("Part 1:", count_squares(grid, allow_rotated=False))
print("Part 2:", count_squares(grid, allow_rotated=True))

