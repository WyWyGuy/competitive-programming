n, t = map(int, input().split())
a, b, c, t0 = map(int, input().split())

times = dict()
times[0] = t0
for i in range(1, n):
    ti = ((a * times[i-1] + b) % c) + 1

penalty = 0
solves = 0

# Knapsack w/o replacement
for i in range(n):
    for j in range(t):
        # Fill cell

print(solves, penalty % 1000000007)
