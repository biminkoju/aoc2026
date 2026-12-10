file=open("input.txt","r")

total = 0

for line in file:

    s = line.strip()
    if not s:
        continue

    n = len(s)
    for p in range(1, n + 1):
        colors = [set() for _ in range(p)]
        for i, color in enumerate(s):
            if color != "?":
                colors[i % p].add(color)

        if all(len(group) <= 1 for group in colors):
            total += p
            break

print(total)
