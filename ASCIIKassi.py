num = int(input())
specialLine = ["+"]
for i in range(num):
    specialLine.append("-")
specialLine.append("+")

midLine = ["|"]
for j in range(num):
    midLine.append(" ")
midLine.append("|")

print("".join(specialLine))
for i in range(num):
    print("".join(midLine))
print("".join(specialLine))