n = int(input())

sequence = [n]

lastAdded = n

while True:
    if lastAdded == 1:
        break
    elif lastAdded % 2 == 0:
        next = int(lastAdded/2)
        sequence.append(next)
        lastAdded = next
    else:
        next = 3*lastAdded + 1
        sequence.append(next)
        lastAdded = next

print(len(sequence))