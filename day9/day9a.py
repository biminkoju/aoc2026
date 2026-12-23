import sys
from collections import deque

PRINT = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}

SHAPES = {
    "|": frozenset("UD"),
    "-": frozenset("LR"),
    "F": frozenset("DR"),
    "7": frozenset("DL"),
    "L": frozenset("UR"),
    "J": frozenset("UL"),
}
SHAPE_TO_CHAR = {v: k for k, v in SHAPES.items()}

EMPTY = frozenset()
OUTSIDE = {EMPTY}


def solve(grid):
    h, w = len(grid), len(grid[0])

    cands = [[None] * w for _ in range(h)]
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == "#":
                cands[r][c] = {EMPTY}
            elif ch == ".":
                cands[r][c] = set(SHAPES.values())
            else:
                cands[r][c] = {SHAPES[ch]}

    def cand_at(r, c):
        if 0 <= r < h and 0 <= c < w:
            return cands[r][c]
        return OUTSIDE

    queue = deque((r, c) for r in range(h) for c in range(w) if grid[r][c] == ".")
    queued = set(queue)

    while queue:
        r, c = queue.popleft()
        queued.discard((r, c))

        neighbour_sets = {d: cand_at(r + dr, c + dc) for d, (dr, dc) in DIRS.items()}

        new_cands = set()
        for shape in cands[r][c]:
            ok = True
            for d, nset in neighbour_sets.items():
                back = OPP[d]
                can_connect = any(back in t for t in nset)
                must_connect = all(back in t for t in nset)
                if d in shape:
                    if not can_connect:
                        ok = False
                        break
                elif must_connect:
                    ok = False
                    break
            if ok:
                new_cands.add(shape)

        if new_cands != cands[r][c]:
            cands[r][c] = new_cands
            for d, (dr, dc) in DIRS.items():
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < h
                    and 0 <= nc < w
                    and grid[nr][nc] == "."
                    and (nr, nc) not in queued
                ):
                    queue.append((nr, nc))
                    queued.add((nr, nc))

    total = 0
    for r in range(h):
        for c in range(w):
            if len(cands[r][c]) == 1:
                shape = next(iter(cands[r][c]))
                if shape == EMPTY:
                    continue  # obstruction
                ch = SHAPE_TO_CHAR[shape]
                factor = 1 + r + 1000 * c
                total += PRINT[ch] * factor
    return total


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            lines = f.read().splitlines()
    else:
        lines = sys.stdin.read().splitlines()

    grid = [line.strip() for line in lines if line.strip()]
    print(solve(grid))


if __name__ == "__main__":
    main()
