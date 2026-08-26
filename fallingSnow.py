rows, cols = map(int, input().split())
snows = [0 for _ in range(cols)]
for i in range(rows):
    given = str(input())
    for j in range(len(given)):
        snows[j] = snows[j] + 1 if given[j] == "S" else snows[j]

for i in range(rows):
    row = ["S" if i >= rows - snows[j] else "." for j in range(cols)]
    print("".join(row))
