import re

pattern = re.compile(
    r"acc = (?:(?:acc \+ (-?\d+))|(-?\d+) - acc)"
    r"(?: if acc ([<>]) (-?\d+))?"
)

acc = 2026

with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        match = pattern.fullmatch(line)
        if not match:
            raise ValueError(f"Invalid instruction: {line}")

        add_value, subtract_from, operator, limit = match.groups()

        if operator:
            limit = int(limit)
            if (operator == "<" and acc >= limit) or (operator == ">" and acc <= limit):
                continue

        if add_value is not None:
            acc += int(add_value)
        else:
            acc = int(subtract_from) - acc

print(acc)
