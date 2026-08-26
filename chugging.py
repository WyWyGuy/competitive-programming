n = int(input())

ali_0, ali_add = map(int, input().split())
bob_0, bob_add = map(int, input().split())

def fact(x, iters):
    if iters <= 1:
        return 0
    else:
        return fact(x, iters-1) + ((iters-1) * x)

ali = (ali_0*n) + fact(ali_add, n)
bob = (bob_0*n) + fact(bob_add, n)

if ali > bob:
    print("Bob")
elif ali < bob:
    print("Alice")
else:
    print("=")