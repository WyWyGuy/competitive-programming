n = int(input())
answer = float('inf')
for _ in range(n):
    answer = min(answer, int(input()))

print(answer)