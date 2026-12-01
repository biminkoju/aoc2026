id_counts={}

file=open("input.txt","r")

for line in file:
    id_counts[line.strip()]=id_counts.get(line.strip(),0)+1

sorted_id=dict(sorted(id_counts.items(),key=lambda item: item[1],reverse=False))

print(sorted_id)

a=int(list(sorted_id)[0])
b=int(list(sorted_id)[1])
c=int(list(sorted_id)[2])
print(a,b,c)
out=a*b*c
print(out)
