order = list(input())
cup = 1
for move in order:
    if cup == 1:
        if move == "A":
            cup = 2
        elif move == "C":
            cup = 3
    elif cup == 2:
        if move == "A":
            cup = 1
        elif move == "B":
            cup = 3
    elif cup == 3:
        if move == "B":
            cup = 2
        elif move == "C":
            cup = 1
print(cup)