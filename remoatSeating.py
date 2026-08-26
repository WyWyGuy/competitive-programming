teamsRegistered = input()
participants = input().split()

def total(list):
    toReturn = 0
    for i in range(len(list)):
        toReturn += int(list[i])
    return toReturn

def fact(n):
    count = n
    total = n
    while count > 1:
        count -= 1
        total *= count
    return total

totalParticipants = total(participants)

print(totalParticipants)
print(fact(int(teamsRegistered)))
