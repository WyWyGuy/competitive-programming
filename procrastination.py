import heapq

def convertSeconds(given):
    hours, minutes, seconds = given.split(":")
    return (int(hours)*3600 + int(minutes)*60 + int(seconds))

n, total_time = input().split()
total_time = convertSeconds(total_time)
n = int(n)
tasks = []

for i in range(n):
    time, percentage = input().split()
    time = convertSeconds(time)
    tasks.append([time, percentage])

