import heapq

n, cash = map(int, input().split())

investments = []
heapq.heapify(investments)

for i in range(n):
    cost, revenue = map(int, input().split())
    gains = revenue - cost
    if gains > 0:
        heapq.heappush(investments, [cost, gains])

total = cash

while True:
    try:
        investment = heapq.heappop(investments)
        cost = investment[0]
        gain = investment[1]
        if total >= cost:
            total += gain
    except:
        break

print(total - cash)