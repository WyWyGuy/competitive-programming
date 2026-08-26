cost = int(input())

bills = [0, 0, 0, 0, 0]

while cost >= 150:
    bills[4] += 1
    cost -= 150
while cost >= 30:
    bills[3] += 1
    cost -= 30
while cost >= 15:
    bills[2] += 1
    cost -= 15
while cost >= 5:
    bills[1] += 1
    cost -= 5
while cost >= 1:
    bills[0] += 1
    cost -= 1

print(*bills)