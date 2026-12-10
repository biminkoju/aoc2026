from collections import defaultdict, deque
from fractions import Fraction

info = []

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            info.append(line.strip().split())
rules = []

for words in info:
    if words[2] == "at":
        x, y = map(int, words[-1].split(","))
        rules.append(("at", words[0], x, y))
    elif words[3] == "from":
        dx, dy = map(int, words[2].split(","))
        rules.append(("from", words[0], words[-1], dx, dy))
    elif words[2] == "between":
        rules.append(("between", words[0], words[3], words[-1]))

for x in rules:
    print(x)

graph = defaultdict(set)

for rule in rules:
    if rule[0] == "at":
        graph[rule[1]]
    elif rule[0] == "from":
        _, name, source, dx, dy = rule
        graph[name].add(source)
        graph[source].add(name)
    elif rule[0] == "between":
        _, name, a, b = rule
        nodes = {name, a, b}
        for u in nodes:
            graph[u].update(nodes - {u})

target = "X"

component = set()
queue = deque([target])

while queue:
    name = queue.popleft()
    if name in component:
        continue
    component.add(name)

    for neighbour in graph[name]:
        if neighbour not in component:
            queue.append(neighbour)

print("Connected locations:", len(component))

names = sorted(component)
index = {name: i for i, name in enumerate(names)}

equations = []

for rule in rules:
    kind = rule[0]
    coeff = defaultdict(int)

    if rule[1] not in component:
        continue
    if kind == "at":
        _, name, x, y = rule
        coeff[index[name]] += 1
        equations.append((dict(coeff), x, y))
    elif kind == "from":
        _, name, source, dx, dy = rule
        coeff[index[name]] += 1
        coeff[index[source]] -= 1
        equations.append((dict(coeff), dx, dy))
    elif kind == "between":
        _, name, a, b = rule
        coeff[index[name]] += 2
        coeff[index[a]] -= 1
        coeff[index[b]] -= 1
        equations.append((dict(coeff), 0, 0))

for eqn in equations:
    print(eqn)

pivots = {}

for coefficients, bx, by in equations:
    row = {col: Fraction(value) for col, value in coefficients.items() if value != 0}
    rhs = [Fraction(bx), Fraction(by)]

    while True:
        existing = next((col for col in row if col in pivots),None)

        if existing is not None:
            base_row, base_rhs = pivots[existing]
            factor = row[existing]
            
            for col, value in base_row.items():

                new_value = (row.get(col, Fraction(0))- factor * value)

                if new_value:
                    row[col] = new_value
                else:
                    row.pop(col, None)

            for i in range(2):
                rhs[i] -= factor * base_rhs[i]

            continue

        if not row:
            if rhs != [0, 0]:
                raise ValueError("Inconsistent equations")
            
            break

        pivot = min(row)
        factor = row[pivot]

        row = {col: value / factor for col, value in row.items()}

        rhs = [value / factor for value in rhs]

        for old_col in list(pivots):
            old_row, old_rhs = pivots[old_col]
            factor = old_row.get(pivot, Fraction(0))

            if not factor:
                continue

            for col, value in row.items():
                new_value = (old_row.get(col, Fraction(0))-(factor*value))

                if new_value:
                    old_row[col] = new_value
                else:
                    old_row.pop(col, None)

            for i in range(2):
                old_rhs[i] -= factor * rhs[i]

        pivots[pivot] = (row, rhs)

        break

x_index = index[target]

if x_index not in pivots:
    raise ValueError("X is not uniquely determined")

x_row, x_rhs = pivots[x_index]

free_variables = [
    col for col in x_row
    if col not in pivots
]

if free_variables:
    raise ValueError("X is not uniquely determined")

x, y = x_rhs

def fmt(value):
    if value.denominator == 1:
        return str(value.numerator)
    return str(value)


print("\nPart Two")
print(f"X: {fmt(x)},{fmt(y)}")

