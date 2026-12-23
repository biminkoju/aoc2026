import re

pattern = re.compile(
    r"acc = (?:(?:acc \+ (-?\d+))|(-?\d+) - acc)"
    r"(?: if acc ([<>]) (-?\d+))?"
)


def merge(intervals):
    intervals.sort()
    merged = []

    for lo, hi in intervals:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))

    return merged


def keep_below(intervals, limit):
    return [(lo, min(hi, limit - 1)) for lo, hi in intervals if lo < limit]


def keep_at_least(intervals, limit):
    return [(max(lo, limit), hi) for lo, hi in intervals if hi >= limit]


instructions = []

with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue

        match = pattern.fullmatch(line)
        if not match:
            raise ValueError(f"Invalid instruction: {line}")

        add_value, subtract_from, operator, limit = match.groups()

        if add_value is not None:
            instructions.append(
                ("add", int(add_value), operator, int(limit) if limit else None)
            )
        else:
            instructions.append(
                ("reflect", int(subtract_from), operator, int(limit) if limit else None)
            )

possible = [(2026, 2026)]

for kind, value, operator, limit in reversed(instructions):
    previous = []

    for out_lo, out_hi in possible:
        if kind == "add":
            inputs = [(out_lo - value, out_hi - value)]
        else:
            inputs = [(value - out_hi, value - out_lo)]

        if operator == "<":
            previous.extend(keep_below(inputs, limit))

            previous.extend(keep_at_least([(out_lo, out_hi)], limit))

        elif operator == ">":
            previous.extend(keep_at_least(inputs, limit + 1))
            previous.extend(keep_below([(out_lo, out_hi)], limit + 1))

        else:
            previous.extend(inputs)

    possible = merge(previous)

print(sum(hi - lo + 1 for lo, hi in possible))
