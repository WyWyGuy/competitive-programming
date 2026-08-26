rows, cols = map(int, input().split())
grid = [["" for _ in range(cols)] for _ in range(rows)]
for i in range(rows):
    line = str(input())
    for j in range(cols):
        grid[i][j] = line[j]
steps = 0
location = [0, 0]
visited = set()
visited.add(tuple(location))
while True:
    if location[0] < 0 or location[1] < 0 or location[0] >= rows or location[1] >= cols:
        print("Out")
        steps = -1
        break
    instruction = grid[location[0]][location[1]]
    if instruction == "N":
        location[0] -= 1
    elif instruction == "S":
        location[0] += 1
    elif instruction == "W":
        location[1] -= 1
    elif instruction == "E":
        location[1] += 1
    elif instruction == "T":
        break
    if tuple(location) in visited:
        print("Lost")
        steps = -1
        break
    else:
        visited.add(tuple(location))
        steps += 1

if steps >= 0:
    print(steps)