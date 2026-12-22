length = int(input())
stones = list(str(input()))
cur = stones[0]
removals = 0
for i in range(1, length):
    if stones[i] == cur:
        removals += 1
    cur = stones[i]

print(removals)