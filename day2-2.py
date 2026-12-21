import collections
key = "roygbv"
def getnum(s:str):
    return key.find(s)

def getmovlen(pos,inst):
    a = (inst-(pos%len(key)))%len(key)
    return a if a != 0 else len(key)
def getbestinorder(pos):
    return map(lambda a: a%len(key),list(range(len(key),pos%len(key),-1))+list(range(pos%len(key),0,-1)))

def getbestramaining(pos,available):
    bestorder = getbestinorder(pos)
    for n in bestorder:
        if available.get(n,0) != 0:
            return n

with open("day2in.txt") as f:
    prog = f.read()

available_choices = dict(collections.Counter(map(getnum, prog)))
pos = 0
a = getbestramaining(pos,available_choices)
print(a)
print(available_choices)
while a != None:
    pos += getmovlen(pos,a)
    available_choices[a]-=1
    print(available_choices)
    print(pos)
    a = getbestramaining(pos,available_choices)
print(pos)