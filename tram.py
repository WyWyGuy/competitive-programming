stops = int(input())

capacity = 0
current = 0

for _ in range(stops):
    exit, enter = map(int, input().split())
    current -= exit
    current += enter
    capacity = max(capacity, current)

print(capacity)