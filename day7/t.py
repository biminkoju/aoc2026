
import sys
from collections import defaultdict
from fractions import Fraction

sys.setrecursionlimit(10000)


# ================================================
# 1. READ INPUT
# ================================================

info = []

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            info.append(line.strip().split())


# ================================================
# 2. STORE RELATIONSHIPS
# ================================================

rules = defaultdict(list)
from_groups = defaultdict(set)


for words in info:

    # A is at 123,456
    if words[2] == "at":

        x, y = map(int, words[-1].split(","))

        rules[words[0]].append(
            ("at", x, y)
        )

    # B is +17,-161 from A
    elif words[3] == "from":

        name = words[0]
        source = words[-1]

        dx, dy = map(int, words[2].split(","))

        # Forward relationship
        rules[name].append(
            ("from", source, dx, dy)
        )

        # Reverse relationship
        rules[source].append(
            ("reverse_from", name, dx, dy)
        )

        # Keep track of equivalent locations
        from_groups[(source, dx, dy)].add(name)

    # C is between A and B
    elif words[2] == "between":

        name = words[0]
        a = words[3]
        b = words[-1]

        # Calculate midpoint
        rules[name].append(
            ("between", a, b)
        )

        # Calculate first endpoint
        rules[a].append(
            ("endpoint", name, b)
        )

        # Calculate second endpoint
        rules[b].append(
            ("endpoint", name, a)
        )


# ================================================
# 3. INFER EQUIVALENT LOCATIONS
# ================================================

for group in from_groups.values():

    for name in group:

        for other in group:

            if name != other:

                rules[name].append(
                    ("same", other)
                )


# ================================================
# 4. RECURSIVE COORDINATE FUNCTION
# ================================================

coord_map = {}
visiting = set()


class Unresolved(Exception):
    pass


def coord(name):

    # Already calculated
    if name in coord_map:
        return coord_map[name]

    # Circular dependency in current branch
    if name in visiting:
        raise Unresolved(name)

    if name not in rules:
        raise Unresolved(name)

    visiting.add(name)

    try:

        candidates = []

        # Try every possible way to calculate
        # this location.

        for rule in rules[name]:

            kind = rule[0]

            try:

                # --------------------------------
                # Absolute coordinates
                # --------------------------------

                if kind == "at":

                    _, x, y = rule

                    result = (
                        Fraction(x),
                        Fraction(y)
                    )

                # --------------------------------
                # Forward relative coordinates
                # --------------------------------

                elif kind == "from":

                    _, source, dx, dy = rule

                    x, y = coord(source)

                    result = (
                        x + dx,
                        y + dy
                    )

                # --------------------------------
                # Reverse relative coordinates
                # --------------------------------

                elif kind == "reverse_from":

                    _, target, dx, dy = rule

                    x, y = coord(target)

                    result = (
                        x - dx,
                        y - dy
                    )

                # --------------------------------
                # Midpoint
                # --------------------------------

                elif kind == "between":

                    _, a, b = rule

                    x1, y1 = coord(a)
                    x2, y2 = coord(b)

                    result = (
                        (x1 + x2) / 2,
                        (y1 + y2) / 2
                    )

                # --------------------------------
                # Reverse midpoint
                # --------------------------------

                elif kind == "endpoint":

                    _, midpoint, other = rule

                    x1, y1 = coord(midpoint)
                    x2, y2 = coord(other)

                    result = (
                        2 * x1 - x2,
                        2 * y1 - y2
                    )

                # --------------------------------
                # Equivalent locations
                # --------------------------------

                elif kind == "same":

                    _, other = rule

                    result = coord(other)

                else:
                    continue

                candidates.append(result)

            except Unresolved:
                # This relationship cannot currently
                # calculate the requested location.
                # Try the next relationship.
                continue

        # ----------------------------------------
        # No successful calculation
        # ----------------------------------------

        if not candidates:
            raise Unresolved(name)

        # ----------------------------------------
        # Check that available calculations agree
        # ----------------------------------------

        result = candidates[0]

        for candidate in candidates[1:]:

            if candidate != result:
                raise ValueError(
                    f"Conflicting coordinates for {name}: "
                    f"{result} and {candidate}"
                )

        # Cache the result
        coord_map[name] = result

        return result

    finally:
        visiting.remove(name)


# ================================================
# 5. DISPLAY RESULTS
# ================================================

def display(name):

    x, y = coord(name)

    def fmt(value):

        if value.denominator == 1:
            return str(value.numerator)

        return str(value)

    print(f"{name}: {fmt(x)},{fmt(y)}")


display("SHOVEL")
display("X")

