file = open("input.txt","r")

lines=[]

for line in file:
    lines.append(line.strip())

seed=lines[0].split(" ")[-1]
print(f"seed: {seed}")
start=int(lines[1].split(" ")[-1])
print(f"start: {start}")
length=int(lines[2].split(" ")[-1])
print(f"length: {length}")


code=seed

l=len(code)

n=0
p=1
while l<(start+length):
    print(f"step: {n+1}")
    segement=code[n:p]
    print(segement)
    code+=segement[::-1]
    print(code)
    print(len(code))
    l=len(code)
    n+=1
    p=(2*n+1)

print(code)
password=code[(start-1):(start-1)+length]
print(f"output: {password}")
