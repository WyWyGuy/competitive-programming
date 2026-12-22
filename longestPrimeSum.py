n, k = map(int, input().split())
count = 0
done = False

is_prime = [True]*(n+1)

for i in range(2, n+1):
    if done:
        break
    if is_prime[i]:
        is_prime[i] = False
        count += 1
        if count == k:
            print(i)
            break
    for j in range(i, n+1, i):
        if is_prime[j]:
            count += 1
            is_prime[j] = False
        if count == k:
            print(j)
            done = True
            break