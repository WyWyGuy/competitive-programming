distance = int(input())
steps = int(distance / 5)
if distance % 5 != 0:
    steps += 1
print(int(steps))