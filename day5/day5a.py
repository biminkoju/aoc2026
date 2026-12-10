import math
from itertools import product

def append(x,y):
    z=str(x)+str(y)
    if(len(z)>4):
        return str(x)
    else:
        return str(z)

def mult(x,y):
    z=int(x)*int(y)
    z=str(z)
    if(len(z)>4):
        return str(x)
    else:
        return str(z)


def divide(x,y):
    z=int(x)/int(y)
    return int(math.floor(z))

def replace(x,y,z):
    r=""
    for a in str(x):
        if str(y)==a:
            r+=str(z)
        else:
            r+=a
    return r

def octal(x):
    z=str(oct(int(x)))[2:]
    if(len(z)>4):
        return str(x)
    else:
        return str(z)

def bksp(x):
    r=str(x)[:-1]
    return r if r!="" else "0" 

file = open("input.txt","r")

commands=[]

for line in file:
    lines=line.strip().split(" ")
    print(lines)
    commands=list(product(lines,repeat=3))

for c in commands:
    print(c)
def run_sequence(cmds, start_val="0"):
    current = str(start_val)
    
    for cmd in cmds:
        # Remove outer '[' and ']'
        token = cmd.strip("[]")
        
        if token == "oct":
            current = octal(current)
        elif token == "bksp":
            current = bksp(current)
        elif token.startswith("*"):
            current = str(mult(current, token[1:]))
        elif token.startswith("/"):
            current = str(divide(current, token[1:]))
        elif "->" in token:
            old, new = token.split("->")
            current = replace(current, old, new)
        else:
            current = append(current, token)
            
    return current

print("hahahah")
nums={}
for command in commands:
    cc="".join(command)
    nums[int(run_sequence(command))]=cc

s=0
for n in nums:
    print(f"{n}: {nums[n]}")
    s+=int(n)

print(s)
