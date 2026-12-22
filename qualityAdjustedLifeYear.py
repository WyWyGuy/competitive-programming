n = int(input())
sum = 0
for _ in range(n):
    a, b = map(float, input().split())
    sum += a*b

print(sum)