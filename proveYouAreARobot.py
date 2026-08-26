import math

n, m = map(int, input().split())

primes = dict()
primes[1] = 0

# for k in range(2, 10**9 + 1):
#     if k in primes:
#         continue
#     else:
#         primes[k] = 1
#         mult = 2
#         while True:
#             print(k*mult)
#             if k*mult <= 10**9:
#                 primes[k*mult] = 0
#                 mult += 1
#             else:
#                 break

def is_prime(x):
    if x <= 1:
        return 0
    if x == 2:
        return 1
    if x % 2 == 0:
        return 0
    for i in range(3, int(math.sqrt(x)) + 1, 2):
        if x % i == 0:
            return 0
    return 1

for i in range(n):
    nums = list(map(int, input().split()))
    to_print = []
    for j in range(m):
        to_print.append(str(is_prime(nums[j])))
    print("".join(to_print))
