n = int(input())

days = []
lastDay = 0

def fact(x, iters):
    if iters <= 0:
        return 0
    else:
        return fact(x, iters-1) + (iters*x)

for i in range(n):
    today = 0
    for j in range(i+1):
        today += fact(j, i)
    lastDay = today
    days.append(today)

print(lastDay)
print(sum(days))