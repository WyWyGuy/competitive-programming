tasks, time = map(int, input().split())

total = 0
count = 0

taskList = list(map(int, input().split()))

for i in range(len(taskList)):
    newTotal = total + taskList[i]
    if newTotal <= time:
        count += 1
        total = newTotal
    else:
        break

print(count)