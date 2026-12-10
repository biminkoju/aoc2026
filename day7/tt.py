

import sys
from collections import defaultdict
from fractions import Fraction

sys.setrecursionlimit(10000)


# ==================================================
# 1. READ AND PARSE INPUT
# ==================================================

info = []

with open("input.txt", "r") as file:
    for line in file:
        if line.strip():
            info.append(line.strip().split())


rules = []

for words in info:

    # A is at 123,456
    if len(words) == 4 and words[2] == "at":

        x, y = map(int, words[3].split(","))

        rules.append(("at", words[0], x, y))

    # B is +17,-161 from A
    elif len(words) == 5 and words[3] == "from":

        dx, dy = map(int, words[2].split(","))

        rules.append(("from", words[0], words[4], dx, dy))

    # C is between A and B
    elif len(words) == 6 and words[2] == "between":

        rules.append(("between", words[0], words[3], words[5]))

    else:
        raise ValueError(f"Invalid instruction: {words}")


# ==================================================
# 2. BUILD THE DEPENDENCY GRAPH
# ==================================================

graph = defaultdict(set)

for rule in rules:

    kind = rule[0]

    if kind == "at":

        _, name, x, y = rule
        graph[name]

    elif kind == "from":

        _, name, source, dx, dy = rule

        graph[name].add(source)
        graph[source].add(name)

    elif kind == "between":

        _, name, a, b = rule

        # All three locations belong to the same
        # connected component.

        nodes = {name, a, b}

        for u in nodes:
            graph[u].update(nodes - {u})


# ==================================================
# 3. RECURSIVELY DISCOVER DEPENDENCIES
# ==================================================

def collect(name, component):

    if name in component:
        return

    component.add(name)

    for neighbour in graph[name]:
        collect(neighbour, component)


# ==================================================
# 4. BUILD EQUATIONS FOR A COMPONENT
# ==================================================

def build_equations(component):

    names = sorted(component)

    index = {
        name: i for i, name in enumerate(names)
    }

    equations = []

    for rule in rules:

        kind = rule[0]
        name = rule[1]

        if name not in component:
            continue

        coeff = defaultdict(int)

        # A = (x, y)
        if kind == "at":

            _, name, x, y = rule

            coeff[index[name]] += 1

            bx, by = x, y

        # B - A = (dx, dy)
        elif kind == "from":

            _, name, source, dx, dy = rule

            coeff[index[name]] += 1
            coeff[index[source]] -= 1

            bx, by = dx, dy

        # 2C - A - B = (0, 0)
        elif kind == "between":

            _, name, a, b = rule

            coeff[index[name]] += 2
            coeff[index[a]] -= 1
            coeff[index[b]] -= 1

            bx, by = 0, 0

        row = {
            col: Fraction(value)
            for col, value in coeff.items()
            if value != 0
        }

        rhs = [
            Fraction(bx),
            Fraction(by)
        ]

        equations.append((row, rhs))

    return names, equations


# ==================================================
# 5. SPARSE GAUSS-JORDAN ELIMINATION
# ==================================================

def subtract_scaled(destination, source, factor):

    for col, value in source.items():

        new_value = (
            destination.get(col, Fraction(0))
            - factor * value
        )

        if new_value:
            destination[col] = new_value
        else:
            destination.pop(col, None)


def solve_equations(names, equations):

    pivots = {}

    # Count variable occurrences.
    # This helps select sparse pivots.

    column_frequency = defaultdict(int)

    for row, rhs in equations:
        for col in row:
            column_frequency[col] += 1

    for coefficients, original_rhs in equations:

        row = dict(coefficients)
        rhs = list(original_rhs)

        while True:

            # --------------------------------------
            # Eliminate existing pivot variables
            # --------------------------------------

            existing = next(
                (col for col in sorted(row) if col in pivots),
                None
            )

            if existing is not None:

                pivot_row, pivot_rhs = pivots[existing]

                factor = row[existing]

                subtract_scaled(row, pivot_row, factor)

                rhs[0] -= factor * pivot_rhs[0]
                rhs[1] -= factor * pivot_rhs[1]

                continue

            # --------------------------------------
            # Check for redundant or inconsistent row
            # --------------------------------------

            if not row:

                if rhs[0] != 0 or rhs[1] != 0:
                    raise ValueError(
                        "Inconsistent coordinate instructions!"
                    )

                break

            # --------------------------------------
            # Select a new pivot
            # --------------------------------------

            pivot = min(
                row,
                key=lambda col: column_frequency[col]
            )

            factor = row[pivot]

            # Normalize the pivot row.

            row = {
                col: value / factor
                for col, value in row.items()
            }

            rhs = [
                value / factor
                for value in rhs
            ]

            # --------------------------------------
            # Eliminate the new pivot from old rows
            # --------------------------------------

            for old_pivot in list(pivots):

                old_row, old_rhs = pivots[old_pivot]

                factor = old_row.get(
                    pivot,
                    Fraction(0)
                )

                if not factor:
                    continue

                subtract_scaled(old_row, row, factor)

                old_rhs[0] -= factor * rhs[0]
                old_rhs[1] -= factor * rhs[1]

            pivots[pivot] = (row, rhs)

            break

    # ==================================================
    # 6. EXTRACT UNIQUELY DETERMINED COORDINATES
    # ==================================================

    resolved = {}

    for pivot, (row, rhs) in pivots.items():

        # A variable is unique when its equation
        # does not depend on any free variable.

        free_variables = [
            col for col in row
            if col not in pivots
        ]

        if not free_variables:

            resolved[names[pivot]] = (
                rhs[0],
                rhs[1]
            )

    return resolved, pivots


# ==================================================
# 7. RECURSIVE COORDINATE FUNCTION
# ==================================================

coord_map = {}


def coord(name):

    # Return cached coordinates.

    if name in coord_map:
        return coord_map[name]

    # Discover all dependencies recursively.

    component = set()

    collect(name, component)

    # Build the mathematical system.

    names, equations = build_equations(component)

    # Solve the system.

    resolved, pivots = solve_equations(
        names,
        equations
    )

    # Cache all uniquely determined locations.

    coord_map.update(resolved)

    # Check whether the requested location is unique.

    if name not in coord_map:

        index = {
            n: i for i, n in enumerate(names)
        }

        target = index[name]

        if target not in pivots:

            raise ValueError(
                f"{name} is a free variable. "
                "Its coordinates are not uniquely determined."
            )

        row, rhs = pivots[target]

        free = [
            names[col]
            for col in row
            if col not in pivots
        ]

        raise ValueError(
            f"{name} depends on unresolved variables: {free}"
        )

    return coord_map[name]


# ==================================================
# 8. OUTPUT
# ==================================================

def fmt(value):

    if value.denominator == 1:
        return str(value.numerator)

    return str(value)


x, y = coord("X")

print("X:", fmt(x), fmt(y), sep=",")
