k = int(input())
myAnswers = list(input())
n = len(myAnswers)
friendsAnswers = list(input())

matches = 0
matching = []
ms = 0
ns = 0

correct = 0

for i in range(n):
    if myAnswers[i] == friendsAnswers[i]:
        matches += 1
        matching.append("M")
        ms += 1
    else:
        matching.append("N")
        ns += 1

for i in range(len(matching)):
    if k > 0 and matching[i] == "M":
        k -= 1
        correct += 1

possibles = ms + ns

while ms > 0 and possibles > 0:
    ms -= 1
    possibles -= 1

correct += (possibles - k)
'''
for i in range(len(matching)):
    if matching[i] == "N":
        correct += 1
        ns += 1
'''
print(correct)