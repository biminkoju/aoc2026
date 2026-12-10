import sys
from math import isqrt


def letter(seed, q):
    """Return the letter at 1-based position q in the extended string."""
    m = len(seed)
    while q > m:
        # Step n adds n letters. After step n the length is m + n(n+1)/2.
        t = q - m
        n = (isqrt(8 * t + 1) - 1) // 2
        if n * (n + 1) // 2 < t:
            n += 1
        # k is the 1-based place of q inside the letters that step n added.
        k = t - n * (n - 1) // 2
        # Step n copied positions n..2n-1 in reverse order.
        q = 2 * n - k
    return seed[q - 1]


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f]

    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(" ")[-1])
    length = int(lines[2].split(" ")[-1])

    # Part 1 uses start as it is. Part 2 adds 100000000000000.
    # Run "python solve.py 1" for part 1.
    if not (len(sys.argv) > 1 and sys.argv[1] == "1"):
        start += 100_000_000_000_000

    password = "".join(letter(seed, q) for q in range(start, start + length))
    print(f"output: {password}")


main()
