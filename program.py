import math

n, k = map(int, input().split())
ks = list(map(int, input().split()))
q = int(input())

for _ in range(q):
    total = 0
    l, r = map(int, input().split())
    for jump in ks:
        total += math.floor(r / jump) - math.floor((l - 1) / jump)
    print(total)