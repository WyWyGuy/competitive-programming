rows, cols = map(int, input().split())

land = [[] for _ in range(rows)]

wells = []

for i in range(rows):
    row = input()
    for j in range(cols):
        land[i].append(row[j])
        if land[i][j] == "W":
            wells.append([i, j])

contaminated = 0
for well in wells:
    up = [well[0] - 1, well[1]]
    left = [well[0], well[1] - 1]
    right = [well[0], well[1] + 1]
    down = [well[0] + 1, well[1]]
    directions = [up, down, left, right]
    # print(directions)
    for direction in directions:
        if direction[0] >= 0 and direction[0] < rows and direction[1] >= 0 and direction[1] < cols:
            thingThere = land[direction[0]][direction[1]]
            if thingThere == "O":
                contaminated += 1
                break

print(contaminated)
