n, T = map(int, input().split())
potions = []
for i in range(n):
    potions.append(int(input()))
potions.sort()
potions.reverse()

doable = True

for i in range(len(potions)):
    if potions[i] <= (len(potions) - i - 1)*T:
        print("NO")
        doable = False
        break
        
if doable:
    print("YES")