num = int(input())

bread = []
for i in range(num + 1):
    bread.append(" ")
bread.append("x")

lines = []

print("".join(bread))

for i in range(num):
    iLine = []
    for j in range(num-i):
        iLine.append(" ")
    iLine.append("/")
    for j in range(i + 1):
        if j == 0:
            iLine.append(" ")
        else:
            iLine.extend([" ", " "])
    iLine.append("\\")
    print("".join(iLine))
    lines.append(iLine)

midLine = ["x", " "]
for i in range(num):
    midLine.extend([" ", " "])
midLine.append("x")
print("".join(midLine))

lines.reverse()

for line in lines:
    line = ["~" if ch == "/" else ch for ch in line]
    line = ["/" if ch == "\\" else ch for ch in line]
    line = ["\\" if ch == "~" else ch for ch in line]
    print("".join(line))

print("".join(bread))
