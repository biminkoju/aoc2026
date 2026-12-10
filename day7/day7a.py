file=open("input.txt","r")

coord_map={}
info=[]

for line in file:
    info+=[line.strip().split(" ")]

keywords = [["is", "at"], ["is", "from"], ["is", "between"]]
sorted_info = []

for pair in keywords:
    for inf in info:
        words = inf if isinstance(inf, str) else inf
        if all(item in words for item in pair):
            sorted_info.append(inf)

print(sorted_info)
retries = 0
for words in sorted_info:
    try:
        if ((words[1]=="is") and words[2]=="at"):
            coord_map[words[0]]=[int(t) for t in words[-1].split(",")]

        if ((words[1]=="is") and words[3]=="from"):
            trans=[int(t) for t in words[2].split(",")]
            coord_map[words[0]]=[coord_map[words[-1]][0]+trans[0],coord_map[words[-1]][1]+trans[1]]

        if ((words[1]=="is") and words[2]=="between"):
            coord_map[words[0]]=[(coord_map[words[-1]][0]+coord_map[words[-3]][0])//2,(coord_map[words[-1]][1]+coord_map[words[-3]][1])//2]
    except KeyError:
        if retries < len(info) ** 2:
            sorted_info.append(words)
            retries += 1
print(coord_map)
print(coord_map["SHOVEL"])
