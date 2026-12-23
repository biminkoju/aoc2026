import heapq
import itertools
from collections import deque

import numpy as np
from scipy.optimize import linear_sum_assignment

PASSABLE = {".", "@", "S"}
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]
INF = float("inf")
BIG_COST = 10**9


def parse_regions(text):
    blocks = text.strip().split("\n\n")
    return [[line for line in block.splitlines() if line.strip()] for block in blocks]


def make_passable(grid):
    rows, cols = len(grid), len(grid[0])

    def passable(r, c):
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] in PASSABLE

    return passable


def find_tiles(grid):
    robots, shelters = [], []
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "@":
                robots.append((r, c))
            elif ch == "S":
                shelters.append((r, c))
    return sorted(robots), sorted(shelters)


def multi_source_bfs(passable, sources):
    dist = {s: 0 for s in sources}
    queue = deque(sources)
    while queue:
        r, c = queue.popleft()
        for dr, dc in MOVES:
            q = (r + dr, c + dc)
            if passable(*q) and q not in dist:
                dist[q] = dist[(r, c)] + 1
                queue.append(q)
    return dist


def bidir_astar(fwd_starts, bwd_starts, fwd_nbrs, bwd_nbrs, h_fwd, h_bwd):
    gf, gb = {}, {}
    pf, pb = [], []

    for s in fwd_starts:
        gf[s] = 0
        heapq.heappush(pf, (h_fwd(s), 0, s))
    for s in bwd_starts:
        gb[s] = 0
        heapq.heappush(pb, (h_bwd(s), 0, s))

    mu = INF
    for s in gf:
        if s in gb:
            mu = min(mu, gf[s] + gb[s])
    while pf and pb and max(pf[0][0], pb[0][0]) < mu:
        if len(pf) <= len(pb):
            _, g, u = heapq.heappop(pf)
            if g > gf[u]:
                continue
            for v in fwd_nbrs(u):
                ng = g + 1
                if ng < gf.get(v, INF):
                    gf[v] = ng
                    heapq.heappush(pf, (ng + h_fwd(v), ng, v))
                    if v in gb:
                        mu = min(mu, ng + gb[v])
        else:
            _, g, u = heapq.heappop(pb)
            if g > gb[u]:
                continue
            for v in bwd_nbrs(u):
                ng = g + 1
                if ng < gb.get(v, INF):
                    gb[v] = ng
                    heapq.heappush(pb, (ng + h_bwd(v), ng, v))
                    if v in gf:
                        mu = min(mu, ng + gf[v])

    return int(mu) if mu < INF else -1


def shortest_path(passable, start, goal):
    def nbrs(p):
        for dr, dc in MOVES:
            q = (p[0] + dr, p[1] + dc)
            if passable(*q):
                yield q

    def h_to_goal(p):
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    def h_from_start(p):
        return abs(p[0] - start[0]) + abs(p[1] - start[1])

    return bidir_astar([start], [goal], nbrs, nbrs, h_to_goal, h_from_start)


def solve_part1(grid):
    passable = make_passable(grid)
    robots, shelters = find_tiles(grid)

    if len(robots) > len(shelters):
        raise ValueError("More robots than shelters")

    cost = np.full((len(robots), len(shelters)), BIG_COST, dtype=np.int64)
    for i, robot in enumerate(robots):
        for j, shelter in enumerate(shelters):
            d = shortest_path(passable, robot, shelter)
            if d >= 0:
                cost[i, j] = d

    rows, cols = linear_sum_assignment(cost)
    total = int(cost[rows, cols].sum())
    if total >= BIG_COST:
        raise ValueError("No valid assignment for this region")
    return total


def solve_part2(grid):
    passable = make_passable(grid)
    robots, shelters = find_tiles(grid)
    start = tuple(robots)
    n = len(start)

    if all(p in set(shelters) for p in start):
        return 0

    shelter_dist = multi_source_bfs(passable, shelters)
    start_dist = multi_source_bfs(passable, robots)

    def step(state, d):
        dr, dc = d
        occupied = set(state)
        claimed = set()
        new_positions = []
        for r, c in state:
            target = (r + dr, c + dc)
            if passable(*target) and target not in occupied and target not in claimed:
                new_positions.append(target)
                claimed.add(target)
            else:
                new_positions.append((r, c))
                claimed.add((r, c))
        return tuple(sorted(new_positions))

    def fwd_nbrs(state):
        seen = set()
        for d in MOVES:
            s = step(state, d)
            if s not in seen:
                seen.add(s)
                yield s

    def bwd_nbrs(state):
        seen = set()
        for d in MOVES:
            dr, dc = d
            options = []
            for r, c in state:
                opts = [(r, c)]
                prev = (r - dr, c - dc)
                if passable(*prev):
                    opts.append(prev)
                options.append(opts)
            for combo in itertools.product(*options):
                if len(set(combo)) != n:
                    continue
                prev_state = tuple(sorted(combo))
                if prev_state not in seen and step(prev_state, d) == state:
                    seen.add(prev_state)
                    yield prev_state

    def h_fwd(state):
        return max(shelter_dist.get(p, 10**6) for p in state)

    def h_bwd(state):
        return max(start_dist.get(p, 10**6) for p in state)

    goal_states = [tuple(combo) for combo in itertools.combinations(shelters, n)]

    return bidir_astar([start], goal_states, fwd_nbrs, bwd_nbrs, h_fwd, h_bwd)


def main():
    with open("input.txt") as f:
        text = f.read()

    regions = parse_regions(text)

    part1_product = 1
    part2_product = 1
    for idx, grid in enumerate(regions, start=1):
        m1 = solve_part1(grid)
        m2 = solve_part2(grid)
        print(f"Region {idx}: part1={m1}, part2={m2}")
        part1_product *= m1
        part2_product *= m2

    print(f"Part 1 product: {part1_product}")
    print(f"Part 2 product: {part2_product}")


if __name__ == "__main__":
    main()
