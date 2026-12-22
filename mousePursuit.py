n = int(input())

cheese = 0
glory = 0
items = []

for i in range(n):
    command, s, c, g = input().split()
    command = str(command)
    s = int(s)
    c = int(c)
    g = int(g)
    items.append([command, s, c, g])

k = int(input())

for item in items:
    if item[1] < k:
        if item[0] == "CAUGHT":
            cheese += item[2]
            glory += item[3]
        else:
            cheese -= item[2]
            glory -= item[3]

print(str(cheese) + " " + str(glory))