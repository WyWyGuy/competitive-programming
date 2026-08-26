from itertools import combinations

n = int(input())

ingreds = []
for i in range(n):
    sour, bitter = map(int, input().split())
    ingreds.append((sour, bitter))

combos = set()

for i in range(1, n+1):
    iterator = combinations(ingreds, i)
    while True:
        try:
            combos.add(next(iterator))
        except:
            break

min = float('inf')
for combo in combos:
    sour = 1
    bitter = 0
    for ingred in combo:
        sour *= ingred[0]
        bitter += ingred[1]
        diff = abs(sour - bitter)
        if diff < min:
            min = diff

print(min)