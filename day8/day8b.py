import sys
from math import isqrt


def letter(seed, q):
    m = len(seed)
    while q > m:
        t = q - m
        n = (isqrt(8 * t + 1) - 1) // 2
        if n * (n + 1) // 2 < t:
            n += 1

        k = t - n * (n - 1) // 2
        q = 2 * n - k
    return seed[q - 1]


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f]

    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(" ")[-1])
    length = int(lines[2].split(" ")[-1])

    if not (len(sys.argv) > 1 and sys.argv[1] == "1"):
        start += 100_000_000_000_000

    password = "".join(letter(seed, q) for q in range(start, start + length))
    print(f"output: {password}")


main()
