file = open("input.txt","r")
# r o y g b v
start="r"

distance_map = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

distance=0

for line in file:
    
    remaining = list(line.strip())
    result = []
    current = start

    while remaining:
        nxt = max(remaining, key=lambda c: distance_map[current][c])
        result.append(nxt)
        remaining.remove(nxt)
        current = nxt
    
    result_string="".join(result)
    
    print(result_string)
    
    for char in result_string:
        print(f"next:{char} distance:{distance_map[start][char]}")
        distance+=distance_map[start][char]
        start=char

    print(distance)
    
    distance=0
    start="r"

file.close()
