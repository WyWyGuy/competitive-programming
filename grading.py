a, b, c, d, e = map(int, input().split())
scored = int(input())

if scored >= a:
    print("A")
elif scored >= b:
    print("B")
elif scored >= c:
    print("C")
elif scored >= d:
    print("D")
elif scored >= e:
    print("E")
else:
    print("F")