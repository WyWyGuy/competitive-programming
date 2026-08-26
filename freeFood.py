events = int(input())
days = set()
for i in range(events):
    start, end = map(int, input().split())
    j = end
    while j >= start:
        days.add(j)
        j -= 1

print(len(days))
