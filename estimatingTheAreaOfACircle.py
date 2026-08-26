import math

while True:
    try:
        r, m, c = input().split()
        if r == 0 and m == 0 and c == 0:
            break
        r = float(r)
        m = int(m)
        c = int(c)
        squareArea = (2*r)*(2*r)
        circleArea = squareArea*(c/m)
        print(f"{math.pi*(r**2)} {circleArea}")
    except:
        break