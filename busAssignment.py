n = int(input())
boarded = 0
max = boarded
for i in range(n):
    off, on = map(int, input().split())
    boarded -= off
    boarded += on
    if boarded > max:
        max = boarded

print(max)
