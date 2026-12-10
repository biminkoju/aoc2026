
from collections import deque


def append(x, y):
    z = str(y) if x == 0 else str(x) + str(y)

    if len(z) > 4:
        return x
    else:
        return int(z)


def mult(x, y):
    z = int(x) * int(y)

    if len(str(z)) > 4:
        return x
    else:
        return z


def divide(x, y):
    return x // y


def replace(x, y, z):
    r = ""

    for a in str(x):
        if str(y) == a:
            r += str(z)
        else:
            r += a

    return int(r)


def octal(x):
    z = str(oct(int(x)))[2:]

    if len(z) > 4:
        return x
    else:
        return int(z)


def bksp(x):
    r = str(x)[:-1]
    return int(r) if r != "" else 0


# Apply one button press
def run_button(current, cmd):

    token = cmd.strip("[]")

    if token == "oct":
        result = octal(current)

    elif token == "bksp":
        result = bksp(current)

    elif token.startswith("*"):
        result = mult(current, int(token[1:]))

    elif token.startswith("/"):
        result = divide(current, int(token[1:]))

    elif "->" in token:
        old, new = token.split("->")
        result = replace(current, old, new)

    else:
        result = append(current, token)

    # A value above 9999 means the button has no effect.
    if result > 9999:
        return current

    return result


# Read buttons from input
with open("input.txt", "r") as file:
    buttons = file.read().split()


# BFS: Find every reachable screen value
visited = {0}
queue = deque([0])

while queue:

    current = queue.popleft()

    for button in buttons:

        next_value = run_button(current, button)

        if next_value not in visited:

            visited.add(next_value)
            queue.append(next_value)


# Calculate the sum of all distinct reachable values
answer = sum(visited)

print("Reachable numbers:", len(visited))
print("Sum:", answer)

