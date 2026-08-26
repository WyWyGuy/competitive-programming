grid = []
nums = [i for i in range(1, 10)]

valid = True

for i in range(9):
    line = list(map(int, input().split(" ")))
    grid.append(line)

for i in range(9):
    row = grid[i].copy()
    row.sort()
    if row != nums:
        valid = False

for i in range(9):
    col = []
    for j in range(9):
        col.append(grid[j][i])
    col.sort()
    if col != nums:
        valid = False

for x in range(3):
    for y in range(3):
        box = []
        for x_i in range(x*3, x*3+3):
            for y_i in range(y*3, y*3+3):
                box.append(grid[x_i][y_i])
        box.sort()
        if box != nums:
            valid = False

if valid == True:
    print("VALID")
else:
    print("INVALID!")