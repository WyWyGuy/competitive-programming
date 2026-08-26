diameter = float(input())
width = float(input())
knights = int(input())
pi = 3.14159

circumference = pi*diameter

if width*knights <= circumference:
    print("YES")
else:
    print("NO")