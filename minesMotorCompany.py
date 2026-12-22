n = int(input())
sum = 0
station = input()
x = station[0]
y = station[1]
for _ in range(n-1):
    newStation = input()
    newX = newStation[0]
    newY = newStation[1]
    sum += abs(ord(newY) - ord(y))
    sum += abs(ord(newX) - ord(x))
    x = newX
    y = newY
print(sum)