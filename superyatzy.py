n, can_flip = map(int, input().split())
counts = [0, 0, 0, 0, 0, 0]
for _ in range(n):
    counts[int(input())-1] += 1

if max(counts) + can_flip >= n:
    print("Ja")
else:
    print("Nej")