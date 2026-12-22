import math

n, M = map(int, input().split())

opportunities = {}
payments = 0
money = 0
days = 0
max_day = 0

for _ in range(n):
    profit, cost = map(int, input().split())
    cost_incurred_date = (cost + profit - 1) // profit
    opportunities.setdefault(cost_incurred_date, [])
    opportunities[cost_incurred_date].append((profit, cost))
    max_day = max(max_day, cost_incurred_date)

while True:
    if money >= M:
        break
    if days > max_day:
        days += math.ceil((M - money) / payments)
        break

    days += 1
    money += payments
    if days in opportunities:
        ops = opportunities[days]
        for i in range(len(ops)):
            money += ops[i][0]*days - ops[i][1]
            payments += ops[i][0]

print(days)