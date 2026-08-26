in1 = 1
in2 = 1
problems = []
while True:
    in1, in2 = list(map(int, input().split()))
    if in1 == 0 and in2 == 0:
        break
    problems.append([in1, in2])

for problem in problems:
    x = problem[0]
    y = problem[1]
    xy = x*y
    xStr = str(x)
    yStr = str(y)
    xyStr = str(xy)
    bread = ["+"]
    for i in range(len(xStr)):
        bread.extend(["-", "-", "-", "-"])
    bread.extend(["-", "-", "-", "+"])
    print("".join(bread))

    xLine = ["|", " ", " "]
    for i in range(len(xStr)):
        xLine.extend([" ", xStr[i], " ", " "])
    xLine.extend([" ", "|"])
    print("".join(xLine))

    breakLine = ["|", " "]
    for i in range(len(xStr)):
        breakLine.extend(["+", "-", "-", "-"])
    breakLine.extend(["+", " ", "|"])

    for j in range(len(yStr)):

        print("".join(breakLine))

        topLine = ["|"]
        leftNums = len(xyStr) - len(xStr)
        leftSlashes = leftNums - 1
        goBack = len(yStr) - j
        if goBack <= leftSlashes:
            topLine.append("/")
        else:
            topLine.append(" ")
        for i in range(len(xStr)):
            topLine.append("|")
            p1 = xStr[i]
            p2 = yStr[j]
            p1p2 = int(p1)*int(p2)
            p1p2Str = str(p1p2)
            if len(p1p2Str) > 1:
                topLine.append(p1p2Str[0])
            else:
                topLine.append("0")
            topLine.extend([" ", "/"])
        topLine.extend(["|", " ", "|"])
        print("".join(topLine))

        midLine = ["|", " "]
        for i in range(len(xStr)):
            midLine.extend(["|", " ", "/", " "])
        midLine.extend(["|", yStr[j], "|"])
        print("".join(midLine))

        botLine = ["|"]
        leftNums = len(xyStr) - len(xStr)
        goBack = len(yStr) - j
        if goBack <= leftNums:
            botLine.append(xyStr[-1*(goBack + len(xStr))])
        else:
            botLine.append(" ")
        for i in range(len(xStr)):
            botLine.extend(["|", "/", " "])
            p1 = xStr[i]
            p2 = yStr[j]
            p1p2 = int(p1)*int(p2)
            p1p2Str = str(p1p2)
            botLine.append(p1p2Str[-1])
        botLine.extend(["|", " ", "|"])
        print("".join(botLine))

    print("".join(breakLine))

    lowLine = ["|"]
    if len(xyStr) > len(xStr):
        lowLine.append("/")
    else:
        lowLine.append(" ")
    goBack = len(xStr)
    for i in range(len(xStr)):
        lowLine.extend([" ", xyStr[-1*(goBack - i)], " ", (" " if (goBack - i == 1) else "/")])
    lowLine.extend([" ", " ", "|"])
    print("".join(lowLine))

    print("".join(bread))