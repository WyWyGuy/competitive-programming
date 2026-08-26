n, x, y = map(int, input().split())
for _ in range(n):
    a = int(input())
    portions = a * (y/x)
    print(round(portions))