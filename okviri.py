string = list(str(input()))

line1 = []
line2 = []
line3 = []

for i in range(len(string)):
    line1.append(".")
    line1.append(".")
    if i % 3 == 2:
        line1.append("*")
    else:
        line1.append("#")
    line1.append(".")
line1.append(".")

for i in range(len(string)):
    line2.append(".")
    if i % 3 == 2:
        line2.append("*")
    else:
        line2.append("#")
    line2.append(".")
    if i % 3 == 2:
        line2.append("*")
    else:
        line2.append("#")
line2.append(".")

for i in range(len(string)):
    if i % 3 == 0:
        if i == 0:
            line3.append("#")
        else:
            line3.append("*")
    elif i % 3 == 1:
        line3.append("#")
    else:
        line3.append("*")
    line3.append(".")
    line3.append(string[i])
    line3.append(".")
if i % 3 == 0:
    line3.append("#")
elif i % 3 == 1:
    if i == len(string) - 1:
        line3.append("#")
    else:
        line3.append("*")
else:
    line3.append("*")

print("".join(line1))
print("".join(line2))
print("".join(line3))
print("".join(line2))
print("".join(line1))
