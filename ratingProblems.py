n, k = map(int, input().split())
ks = []
for i in range(k):
    ks.append(int(input()))

current = sum(ks)
max = current
min = current
for i in range(n-k):
    max += 3
    min -= 3

print(f"{min/n} {max/n}")