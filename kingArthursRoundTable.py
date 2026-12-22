pi = 3.14159
diameter = float(input())
needed = float(input())
knights = int(input())

circumference = 2*pi*(diameter/2)
if circumference >= knights * needed:
    print("YES")
else:
    print("NO")