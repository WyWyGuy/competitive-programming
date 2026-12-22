n = int(input())
greatestSpeed = 0
previousDistance = 0
previousTime = 0
for i in range(n):
    time, distance = map(int, input().split())
    speed = (distance-previousDistance)/(time-previousTime) if (time-previousTime) != 0 else 0
    if speed > greatestSpeed:
        greatestSpeed = speed
    previousDistance = distance
    previousTime = time
print(int(greatestSpeed))