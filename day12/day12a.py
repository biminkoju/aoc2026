import sys
import heapq

INF = float("inf")
TOP, RIGHT, BOTTOM, LEFT = 0, 1, 2, 3
NEIGHBOUR = {
    TOP: (-1, 0, BOTTOM),
    RIGHT: (0, 1, LEFT),
    BOTTOM: (1, 0, TOP),
    LEFT: (0, -1, RIGHT),
}
MOVES = ((1, 0), (-1, 0), (0, 1), (0, -1))


class Info:
    def __init__(self, size, off, M):
        self.size = size
        self.off = off
        self.M = M


def is_header(line):
    return line.startswith('Room "') and line.endswith(":")


def parse_rooms(text):
    rooms = {}
    lines = [line.strip() for line in text.splitlines()]
    i = 0
    while i < len(lines):
        if is_header(lines[i]):
            name = lines[i].split('"')[1]
            i += 1
            groups, cur = [], []
            while i < len(lines) and not is_header(lines[i]) and len(groups) < 2:
                if lines[i]:
                    cur.append(lines[i])
                elif cur:
                    groups.append(cur)
                    cur = []
                i += 1
            if cur and len(groups) < 2:
                groups.append(cur)
            if len(groups) == 2:
                rooms[name] = {"rec": groups[0], "mun": groups[1]}
        else:
            i += 1
    return rooms


def dijkstra_grid(grid, src):
    n = len(grid)
    dist = {src: 0}
    heap = [(0, src)]
    while heap:
        d, (y, x) = heapq.heappop(heap)
        if d > dist[(y, x)]:
            continue
        for dy, dx in MOVES:
            ny, nx = y + dy, x + dx
            if 0 <= ny < n and 0 <= nx < n and grid[ny][nx] == ".":
                nd = d + 1
                if nd < dist.get((ny, nx), INF):
                    dist[(ny, nx)] = nd
                    heapq.heappush(heap, (nd, (ny, nx)))
    return dist


def door_cell(side, off, n):
    if side == TOP:
        return (0, off[TOP])
    if side == RIGHT:
        return (off[RIGHT], n - 1)
    if side == BOTTOM:
        return (n - 1, off[BOTTOM])
    return (off[LEFT], 0)


def mundane_info(mun):
    n = len(mun)
    off = [0] * 4
    off[TOP] = mun[0].index(".")
    off[BOTTOM] = mun[n - 1].index(".")
    off[LEFT] = next(y for y in range(n) if mun[y][0] == ".")
    off[RIGHT] = next(y for y in range(n) if mun[y][n - 1] == ".")

    M = [[INF] * 4 for _ in range(4)]
    for a in range(4):
        src = door_cell(a, off, n)
        dist = dijkstra_grid(mun, src)
        for b in range(4):
            M[a][b] = dist.get(door_cell(b, off, n), INF)
    return Info(n, off, M)


def middle_child(side, mid, n):
    if side == TOP:
        return (0, mid)
    if side == RIGHT:
        return (mid, n - 1)
    if side == BOTTOM:
        return (n - 1, mid)
    return (mid, 0)


def block_dijkstra(src, kids, n):
    dist = {}
    heap = [(0, src)]
    while heap:
        d, (r, c, s) = heapq.heappop(heap)
        if (r, c, s) in dist:
            continue
        dist[(r, c, s)] = d
        child = kids[r][c]
        for t in range(4):
            if t != s and child.M[s][t] < INF:
                heapq.heappush(heap, (d + child.M[s][t], (r, c, t)))
        dr, dc, opp = NEIGHBOUR[s]
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n and child.off[s] == kids[nr][nc].off[opp]:
            heapq.heappush(heap, (d + 1, (nr, nc, opp)))
    return dist


def block_info(rooms, memo, name, k):
    key = (name, k)
    if key in memo:
        return memo[key]
    if k == 0:
        info = mundane_info(rooms[name]["mun"])
    else:
        tmpl = rooms[name]["rec"]
        n = len(tmpl)
        kids = [
            [block_info(rooms, memo, tmpl[r][c], k - 1) for c in range(n)]
            for r in range(n)
        ]
        child_size = kids[0][0].size
        mid = n // 2
        size = n * child_size

        off = [0] * 4
        for s in range(4):
            r, c = middle_child(s, mid, n)
            off[s] = mid * child_size + kids[r][c].off[s]

        M = [[INF] * 4 for _ in range(4)]
        for a in range(4):
            ra, ca = middle_child(a, mid, n)
            dist = block_dijkstra((ra, ca, a), kids, n)
            for b in range(4):
                rb, cb = middle_child(b, mid, n)
                M[a][b] = dist.get((rb, cb, b), INF)
        info = Info(size, off, M)

    memo[key] = info
    return info


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    expansions = int(sys.argv[2]) if len(sys.argv) > 2 else 8

    with open(path, encoding="utf-8") as f:
        rooms = parse_rooms(f.read())

    memo = {}
    info = block_info(rooms, memo, "T", expansions + 1)
    print(info.M[LEFT][RIGHT])


if __name__ == "__main__":
    main()
