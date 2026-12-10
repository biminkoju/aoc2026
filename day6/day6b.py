file = open("input.txt","r")

node_map={}


for line in file:
    [node, edges]=line.strip().split("-")
    edge_list=edges.split(",")

    node_map.setdefault(node, set()).update(edge_list)
    for edge in edge_list:
        node_map.setdefault(edge, set()).add(node)


N = round(len(node_map) ** 0.5)

corners = [node for node, neighbors in node_map.items() if len(neighbors) == 2]
start = corners[0]

grid = {(0, 0): start}
pos = {start: (0, 0)}

curr = list(node_map[start])[0]
prev = start
for c in range(1, N):
    grid[(0, c)] = curr
    pos[curr] = (0, c)
    if c < N - 1:
        nxt = [n for n in node_map[curr] if n != prev and len(node_map[n]) <= 3][0]
        prev, curr = curr, nxt

for r in range(1, N):
    for c in range(N):
        above = grid[(r - 1, c)]
        below = [n for n in node_map[above] if n not in pos][0]
        grid[(r, c)] = below
        pos[below] = (r, c)

anchors = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

(r1, c1), (r2, c2), (r3, c3) = pos["1"], pos["2"], pos["3"]
(x1, y1), (x2, y2), (x3, y3) = anchors["1"], anchors["2"], anchors["3"]

det = (r1 - r3) * (c2 - c3) - (r2 - r3) * (c1 - c3)

a = ((x1 - x3) * (c2 - c3) - (x2 - x3) * (c1 - c3)) / det
b = ((r1 - r3) * (x2 - x3) - (r2 - r3) * (x1 - x3)) / det
tx = x3 - a * r3 - b * c3

d = ((y1 - y3) * (c2 - c3) - (y2 - y3) * (c1 - c3)) / det
e = ((r1 - r3) * (y2 - y3) - (r2 - r3) * (y1 - y3)) / det
ty = y3 - d * r3 - e * c3

r_target, c_target = pos["2026"]
ans_x = round(a * r_target + b * c_target + tx)
ans_y = round(d * r_target + e * c_target + ty)

print(f"{ans_x},{ans_y}")


