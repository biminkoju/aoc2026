
file = open("input.txt", "r")

coord_map = {}
info = []

for line in file:
    info += [line.strip().split()]

file.close()

visiting = set()


def get_coord(name, skip_rule=None):

    if skip_rule is None and name in coord_map:
        return coord_map[name]

    if name in visiting:
        raise ValueError("Circular dependency: " + name)

    visiting.add(name)

    try:
        for words in info:

            if words[0] != name or words is skip_rule:
                continue

            try:

                # Absolute coordinates
                if words[2] == "at":
                    result = [
                        int(t) for t in words[-1].split(",")
                    ]

                # Relative coordinates
                elif words[3] == "from":

                    trans = [
                        int(t) for t in words[2].split(",")
                    ]

                    try:
                        source = get_coord(words[-1])

                        result = [
                            source[0] + trans[0],
                            source[1] + trans[1]
                        ]

                    except (KeyError, ValueError):

                        # Look for another location with
                        # the same reference and displacement.

                        result = None

                        for other in info:

                            if (
                                other[0] != name
                                and len(other) > 3
                                and other[3] == "from"
                                and other[2] == words[2]
                                and other[-1] == words[-1]
                            ):
                                try:
                                    result = get_coord(
                                        other[0],
                                        skip_rule=other
                                    )
                                    break

                                except (KeyError, ValueError):
                                    continue

                        if result is None:
                            continue

                # Midpoint coordinates
                elif words[2] == "between":

                    a = get_coord(words[3])
                    b = get_coord(words[-1])

                    result = [
                        (a[0] + b[0]) // 2,
                        (a[1] + b[1]) // 2
                    ]

                else:
                    continue

                if skip_rule is None:
                    coord_map[name] = result

                return result

            except (KeyError, ValueError):
                continue

        raise KeyError("Cannot resolve: " + name)

    finally:
        visiting.remove(name)


print("SHOVEL:", get_coord("SHOVEL"))
print("QTVQCJ:", get_coord("QTVQCJ"))
print("X:", get_coord("X"))

