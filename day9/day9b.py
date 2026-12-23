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
ALL_SHAPES = frozenset(SHAPES.values())
EMPTY = frozenset()
OUTSIDE = frozenset([EMPTY])


def compatible(shape, d, nset):
    back = OPP[d]
    if d in shape:
        return any(back in t for t in nset)
    return not all(back in t for t in nset)


def propagate(cands, grid, queue):
    h, w = len(grid), len(grid[0])
    queued = set(queue)
    while queue:
        r, c = queue.popleft()
        queued.discard((r, c))
        if grid[r][c] != ".":
            continue

        nsets = {}
        for d, (dr, dc) in DIRS.items():
            nr, nc = r + dr, c + dc
            nsets[d] = cands[nr][nc] if 0 <= nr < h and 0 <= nc < w else OUTSIDE

        new = frozenset(
            s for s in cands[r][c] if all(compatible(s, d, nsets[d]) for d in DIRS)
        )
        if not new:
            return False
        if new != cands[r][c]:
            cands[r][c] = new
            for dr, dc in DIRS.values():
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < h
                    and 0 <= nc < w
                    and grid[nr][nc] == "."
                    and (nr, nc) not in queued
                ):
                    queue.append((nr, nc))
                    queued.add((nr, nc))
    return True


def closed_loops_ok(cands, grid, total):
    h, w = len(grid), len(grid[0])
    seen = set()
    for r in range(h):
        for c in range(w):
            if len(cands[r][c]) != 1 or (r, c) in seen:
                continue
            shape = next(iter(cands[r][c]))
            if shape == EMPTY:
                continue
            seen.add((r, c))
            stack = [(r, c)]
            size = 0
            closed = True
            while stack:
                cr, cc = stack.pop()
                size += 1
                cshape = next(iter(cands[cr][cc]))
                for d in cshape:
                    dr, dc = DIRS[d]
                    nr, nc = cr + dr, cc + dc
                    nset = cands[nr][nc]
                    if len(nset) != 1:
                        closed = False
                    elif (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            if closed and size != total:
                return False
    return True


def search(cands, grid, total, queue):
    if not propagate(cands, grid, queue):
        return None
    if not closed_loops_ok(cands, grid, total):
        return None

    h, w = len(grid), len(grid[0])
    best, best_len = None, 99
    for r in range(h):
        for c in range(w):
            if grid[r][c] == "." and 1 < len(cands[r][c]) < best_len:
                best, best_len = (r, c), len(cands[r][c])
    if best is None:
        return cands

    r, c = best
    for shape in cands[r][c]:
        new = [row[:] for row in cands]
        new[r][c] = frozenset([shape])
        q = deque(
            (r + dr, c + dc)
            for dr, dc in DIRS.values()
            if 0 <= r + dr < h and 0 <= c + dc < w and grid[r + dr][c + dc] == "."
        )
        result = search(new, grid, total, q)
        if result is not None:
            return result
    return None


def solve(grid):
    h, w = len(grid), len(grid[0])
    cands = [[None] * w for _ in range(h)]
    total = 0
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            if ch == "#":
                cands[r][c] = frozenset([EMPTY])
            elif ch == ".":
                cands[r][c] = ALL_SHAPES
                total += 1
            else:
                cands[r][c] = frozenset([SHAPES[ch]])
                total += 1

    queue = deque((r, c) for r in range(h) for c in range(w) if grid[r][c] == ".")
    final = search(cands, grid, total, queue)
    if final is None:
        raise ValueError("No single closed loop can be formed from this board.")

    result = 0
    for r in range(h):
        for c in range(w):
            if len(final[r][c]) == 1:
                shape = next(iter(final[r][c]))
                if shape != EMPTY:
                    factor = 1 + r + 1000 * c
                    result += PRINT[SHAPE_TO_CHAR[shape]] * factor
    return result


def main():
    sys.setrecursionlimit(100000)
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            lines = f.read().splitlines()
    else:
        lines = sys.stdin.read().splitlines()

    grid = [line.strip() for line in lines if line.strip()]
    print(solve(grid))


if __name__ == "__main__":
    main()
