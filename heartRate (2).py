n = int(input())
for i in range(n):
    beats, seconds = input().split()
    beats = int(beats)
    seconds = float(seconds)
    print(f"{(max(beats-1, 0))/seconds*60} {beats/seconds*60} {(beats+1)/seconds*60}")