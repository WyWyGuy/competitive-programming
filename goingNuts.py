n = int(input())
squirrels = 0
while n > 0:
    # print("n", n)
    curr = 0
    while (2**(curr+1)) <= n:
        # print('c', curr)
        curr += 1
    squirrels += 1
    n -= 2**curr
print(squirrels)