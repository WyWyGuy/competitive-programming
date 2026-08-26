y = int(input())
while True:
    if y == 0:
        break
    lines = []
    for i in range(y):
        line = list(str(input()))
        lines.append(line)
    x = max(len(line) for line in lines)
    for i in range(len(lines)):
        while len(lines[i]) < x:
            lines[i].append(" ")

    new_lines = []
    for i in range(x):
        new_line = []
        for j in range(y):
            old_char = lines[j][i]
            if old_char == "-":
                new_line.append("|")
            elif old_char == "|":
                new_line.append("-")
            else:
                new_line.append(old_char)
        new_lines.append(new_line)

    for line in new_lines:
        line.reverse()
        print(("".join(line)).rstrip())

    y = int(input())
    if y != 0:
        print()
