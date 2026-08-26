cost = float(input())
lawns = int(input())
area = 0
for i in range(lawns):
    x, y = map(float, input().split())
    area += x*y
print(area*cost)