
from collections import defaultdict
from fractions import Fraction

info = []

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            info.append(line.strip().split())


# Store all definitions for each location.
rules = defaultdict(list)

# Locations with identical relative-coordinate rules.
from_groups = defaultdict(list)


for words in info:

    if words[2] == "at":

        x, y = map(int, words[-1].split(","))

        rules[words[0]].append(
            ("at", x, y)
        )

    elif words[3] == "from":

        dx, dy = map(int, words[2].split(","))

        source = words[-1]
        name = words[0]

        rules[name].append(
            ("from", source, dx, dy)
        )

        from_groups[(source, dx, dy)].append(name)

    elif words[2] == "between":

        rules[words[0]].append(
            ("between", words[3], words[-1])
        )


# Infer equivalent locations.
# Same source + same displacement = same coordinates.

for group in from_groups.values():

    for name in group:
        for other in group:

            if name != other:
                rules[name].append(
                    ("same", other)
                )


# Recursive coordinate evaluator.

coord_map = {}
visiting = set()


class Unresolved(Exception):
    pass


def coord(name):

    # Return cached coordinates.
    if name in coord_map:
        return coord_map[name]

    # Detect circular dependencies.
    if name in visiting:
        raise Unresolved(name)

    visiting.add(name)

    try:

        # Try every available definition.
        for rule in rules[name]:

            try:

                kind = rule[0]

                # Absolute coordinates.
                if kind == "at":

                    _, x, y = rule

                    result = (
                        Fraction(x),
                        Fraction(y)
                    )

                # Relative coordinates.
                elif kind == "from":

                    _, source, dx, dy = rule

                    x, y = coord(source)

                    result = (
                        x + dx,
                        y + dy
                    )

                # Midpoint.
                elif kind == "between":

                    _, a, b = rule

                    x1, y1 = coord(a)
                    x2, y2 = coord(b)

                    result = (
                        (x1 + x2) / 2,
                        (y1 + y2) / 2
                    )

                # Inferred equality.
                elif kind == "same":

                    _, other = rule

                    result = coord(other)

                else:
                    continue

                coord_map[name] = result

                return result

            except Unresolved:
                # This definition cannot be evaluated yet.
                # Try another definition.
                continue

        raise Unresolved(name)

    finally:
        visiting.remove(name)


def display(name):

    x, y = coord(name)

    def fmt(value):
        if value.denominator == 1:
            return str(value.numerator)
        return str(value)

    print(f"{name}: {fmt(x)},{fmt(y)}")


display("SHOVEL")
display("X")

