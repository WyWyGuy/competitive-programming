import math

while True:
    try:
        integers = list(map(int, input().split()))
        print(math.lcm(*integers))
    except:
        break