n = int(input())
temps = []
for _ in range(n):
    a, b = map(int, input().split())
    temps.append([a, b])

highest = temps[0][1]
lowest = temps[0][0]
broken = False
for i in range(len(temps)):
    if temps[i][0] > highest or temps[i][1] < lowest:
        broken = True
        break
    else:
        if temps[i][0] > lowest:
            lowest = temps[i][0]
        if temps[i][1] < highest:
            highest = temps[i][1]
if broken:
    print("bad news")
else:
    print(f"{highest - lowest + 1} {lowest}")