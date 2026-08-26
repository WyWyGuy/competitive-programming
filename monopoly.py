hotels = int(input())
distances = list(map(int, input().split()))
probability = float(0)
probabilities = [1/36, 2/36, 3/36, 4/36, 5/36, 6/36, 5/36, 4/36, 3/36, 2/36, 1/36]

for i in range(len(distances)):
    probability += probabilities[distances[i]-2]

print(probability)
