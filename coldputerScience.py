_ = int(input())
temps = list(map(int, input().split()))
count = 0
for i in range(len(temps)):
    if temps[i] < 0:
        count += 1

print(count)