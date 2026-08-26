r, c = map(int, input().split())

rowClues = []
colClues = []

for i in range(r):
    rowClues.append(int(input()))

for i in range(c):
    colClues.append(int(input()))

solutions = 0

matrix = []
for row in range(r):
    matrix.append([])
    for col in range(c):
        matrix[row].append(0)

print(matrix)

print(solutions)