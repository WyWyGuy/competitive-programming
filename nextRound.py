n, k = map(int, input().split())
points = list(map(int, input().split()))
score_to_beat = points[k-1]
count = 0
for i in range(n):
    if points[i] >= score_to_beat and points[i] > 0:
        count += 1
print(count)