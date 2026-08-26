n = int(input())

containers = list(map(float, input().split()))
space = 0
for i in range(len(containers)):
    space += containers[i]**3

print(space**(1/3))