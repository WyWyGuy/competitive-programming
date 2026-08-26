n = int(input())
dinos = []
for i in range(n):
    dinos.append(input().split(" -- "))
print(dinos)
first = input()
second = input()
firstAnc = []
secondAnc = []

def gatherAncestors(theList, ancestor):
    for j in range(len(dinos)):
        if dinos[j][1] == ancestor:
            if not dinos[j][0] in theList:
                theList.append(dinos[j][0])
                gatherAncestors(theList, dinos[j][0])


for i in range(len(dinos)):
    if dinos[i][1] == first:
        firstAnc.append(dinos[i][0])
        gatherAncestors(firstAnc, dinos[i][0])
    elif dinos[i][1] == second:
        secondAnc.append(dinos[i][0])
        gatherAncestors(secondAnc, dinos[i][0])

# print(firstAnc)
# print(secondAnc)

print(list(set(firstAnc) & set(secondAnc)))