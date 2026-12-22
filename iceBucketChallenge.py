from collections import deque

r, c, d = map(int, input().split())
r_start, c_start = map(int, input().split())
r_start -= 1
c_start -= 1
grid = []
for i in range(r):
    grid.append(list(map(int, input().split())))

output = []
for i in range(r):
    output.append([0]*c)

height = grid[r_start][c_start]

queue = deque()
queue.append([r_start, c_start, d])

iters = 0

while len(queue) > 0:
    current = queue.popleft()
    iters += 1
    currRow = current[0]
    currCol = current[1]
    currWat = current[2]
    if output[currRow][currCol] >= currWat:
        continue
    output[currRow][currCol] = currWat
    if currRow >= 1 and grid[currRow-1][currCol] <= grid[currRow][currCol] and currWat > 1:
        if grid[currRow][currCol] == grid[currRow-1][currCol]:
            queue.append([currRow-1, currCol, currWat-1])
        else:
            queue.append([currRow-1, currCol, d])
    if currRow < r-1 and grid[currRow+1][currCol] <= grid[currRow][currCol] and currWat > 1:
        if grid[currRow][currCol] == grid[currRow+1][currCol]:
            queue.append([currRow+1, currCol, currWat-1])
        else:
            queue.append([currRow+1, currCol, d])
    if currCol >= 1 and grid[currRow][currCol-1] <= grid[currRow][currCol] and currWat > 1:
        if grid[currRow][currCol] == grid[currRow][currCol-1]:
            queue.append([currRow, currCol-1, currWat-1])
        else:
            queue.append([currRow, currCol-1, d])
    if currCol < c-1 and grid[currRow][currCol+1] <= grid[currRow][currCol] and currWat > 1:
        if grid[currRow][currCol] == grid[currRow][currCol+1]:
            queue.append([currRow, currCol+1, currWat-1])
        else:
            queue.append([currRow, currCol+1, d])
        
for i in range(len(grid)):
    print(*output[i])

# print(iters)