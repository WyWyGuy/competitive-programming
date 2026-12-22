n, s = map(int, input().split())

refills = 0
current_water = s

orders = []

for i in range(n):
    given = str(input())
    water = int(given[0])
    if "L" in given:
        water += 1
    if water > current_water:
        current_water = s
        refills += 1
    current_water -= water

print(refills)