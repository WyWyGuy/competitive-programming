cost = 0
for i in range(-2, 3):
    row = list(map(int, input().split()))
    if 1 in row:
        cost += abs(i)
        cost += abs(2-row.index(1))

print(cost)