days = set()

n = int(input())

for _ in range(n):
    a, b = map(int, input().split())
    for i in range(a, b + 1):
        days.add(i)

print(len(days))