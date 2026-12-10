file =open("input.txt","r")

forest_row=[]
forest=[]
for line in file:
    forest_row+=line.strip()
    forest.append(forest_row)
    forest_row=[]

print(len(forest[1]))
squares=0

for i in range(len(forest)):
    for j in range(len(forest[i])):
        if forest[i][j]=="#":
            for f in range(1, min(len(forest) - i, len(forest[i]) - j)):
                if (
                    forest[i][j + f] == "#"
                    and forest[i + f][j] == "#"
                    and forest[i + f][j + f] == "#"
                ):
                    squares += 1

print(squares)
    
file.close()
