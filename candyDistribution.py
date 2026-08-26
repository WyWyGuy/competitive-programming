def euclid_extended(a, b):
    if a < b:
        return euclid_extended(b, a)
    if b == 0:
        return [1, 0, a]
    else:
        x, y, z = euclid_extended(b, a%b)
        return [y, x-(a//b)*y, z]

cases = int(input())
for i in range(cases):
    [K, C] = list(map(int, input().split()))
    x, y, z = euclid_extended(K, C)
    if z != 1:
        print("IMPOSSIBLE")
    else:
        while y < 0:
            y += K
        if y <= 10**9:
            print(y)
        else:
            print("IMPOSSIBLE")