rows, cols = map(int, input().split())
grid = []
for i in range(rows):
    row = list(map(int, input().split()))
    grid.append(row)

length, width = map(int, input().split())
building = []
for i in range(length):
    building.append(list(input()))

# print(grid)
# print(building)

print()

for i in range(len(building)):
    print("".join(building[i]))

print()

for j in reversed(building):
    print("".join(j[::-1]))