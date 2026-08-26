import math

n, q = map(int, input().split())

primes = dict()
primes[1] = 0
count = 0

for i in range(2, n+1):
    if i in primes:
        continue
    else:
        primes[i] = 1
        count += 1
        mult = 2
        while True:
            if i*mult <= n:
                primes[i*mult] = 0
                mult += 1
            else:
                break

print(count, flush=True)

for _ in range(q):
    print(primes[int(input())], flush=True)