n, m = map(int, input().split())

city = []

for _ in range(n):
    row = list(map(int, input().split()))
    city.append(row)

best = float('inf')
bestRow = -1
bestCol = -1

def dist(startX, startY, endX, endY):
    return abs(startX - endX) + abs(startY - endY)

def calculateCost(row, col):
    cost = 0
    for k in range(len(city)):
        for l in range(len(city[k])):
            cost += dist(k, l, row, col) * city[k][l]
    return cost

for i in range(len(city)):
    for j in range(len(city[i])):
        attempt = calculateCost(i, j)
        if attempt < best:
            best = attempt
            bestRow = i
            bestCol = j

print(best)
# print(bestRow, bestCol)