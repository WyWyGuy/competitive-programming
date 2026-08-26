n = int(input())
repetitions = []
weights = []
for i in range(n):
    x, y, z = map(int, input().split())
    repetitions.append(x*y)
    weights.append(z)
repetitions.sort()
weights.sort()

max_weight = 0
for i in range(len(repetitions)):
    max_weight += repetitions[i]*weights[i]
print(max_weight)