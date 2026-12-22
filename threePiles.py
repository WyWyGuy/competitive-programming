n = int(input())
for _ in range(n):
    a, b, c = map(int, input().split())
    if (a+1 == b == c-1):
        print("YES")
    elif (a+1 == b-1 == c):
        print("YES")
    elif (a == b+1 == c-1):
        print("YES")
    elif (a-1 == b+1 == c):
        print("YES")
    elif(a-1 == b == c+1):
        print("YES")
    elif (a == b-1 == c):
        print("YES")
    else:
        print("NO")