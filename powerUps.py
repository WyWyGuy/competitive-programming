import math
import numpy as np

n, k = map(int, input().split())

def adder(n):
    count = 0
    for i in range(1, n+1):
        count += i
    return count

if k == 0:
    print(1)
elif k == 1:
    print(n)
else:
    # print(math.comb(n, k) + adder(n) - n)
    # print(math.perm(n, k))
    #total = 0
    #for i in range(k):
    #    for j in range(n):
    #        total += (n - i)**(j+1) - ((n - i)**j)
    #print(total)
    # print(math.comb(n, k) + (n*(k-1)))
    # print(math.comb(n, k) + n)
    # print(int(n**k * k / n))
    # print(int(math.factorial(n)/(math.factorial(k-1)*(math.factorial(n-k)))))
    # print(int(math.comb(n, k)*k))
    # print(int(math.factorial(n)/math.factorial(n-k)))
    # print(int(math.comb(n, k)*math.factorial(k)))




# print(math.comb(n, k) + n)

# print(math.factorial(n + 1))

# print(math.factorial(n))
# print(math.factorial(k-1))
# print(math.factorial(n-k))

# print(math.comb(n, k))