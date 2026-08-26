x, y, z = map(int, input().split())

grade = x*.25 + y*.25 + z*.5

if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("D")
else:
    print("F")