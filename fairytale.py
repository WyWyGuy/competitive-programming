n = int(input())
for _ in range(n):
    strings = [0, 0, 0, 0]
    length = int(input())
    notes = list(map(int, input().split()))
    for note in notes:
        if note <= 10:
            strings[0] = 1
        elif note <= 20:
            strings[1] = 1
        elif note <= 30:
            strings[2] = 1
        elif note <= 40:
            strings[3] = 1
    print(sum(strings))