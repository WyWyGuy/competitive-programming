speed = int(input())
distance = float(input())
time = float(input())

speedFeetPerSecond = speed*1.46667
willTravel = speedFeetPerSecond*time
if willTravel >= distance:
    print("MADE IT")
else:
    print("FAILED TEST")