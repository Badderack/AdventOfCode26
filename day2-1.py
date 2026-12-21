with open("day2in.txt") as f:
    prog = f.read()
key = "roygbv"


def getnum(s:str):
    return key.find(s)

def getmovlen(pos,inst):
    a = (getnum(inst)-(pos%len(key)))%len(key)
    return a if a != 0 else len(key)

dist = 0
for inst in prog:
    dist += getmovlen(dist,inst)
print(dist)