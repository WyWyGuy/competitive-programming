from itertools import permutations

n = int(input())

for _ in range(n):
    given = str(input().replace(" ", ""))
    perms = permutations(given)
    valid = 0
    found = set()
    earliest = [float('inf'), float('inf'), float('inf')]
    while True:
        try:
            perm = next(perms)
            day = int(str(perm[0]) + str(perm[1]))
            month = int(str(perm[2]) + str(perm[3]))
            year = int(str(perm[4]) + str(perm[5]) + str(perm[6]) + str(perm[7]))
            if year < 2000:
                continue
            if day > 31 or day < 1:
                continue
            if month > 12 or month < 1:
                continue
            if month in [4, 6, 9, 11] and day > 30:
                continue
            if month == 2:
                leap = False
                if year % 400 == 0:
                    leap = True
                if year % 100 == 0 and year % 400 != 0:
                    leap = False
                if year % 4 == 0 and year % 100 != 0:
                    leap = True
                if year % 4 != 0:
                    leap = False
                if not leap and day > 28:
                    continue
                if leap and day > 29:
                    continue

            if (day, month, year) not in found:
                valid += 1
                found.add((day, month, year))
            if year < earliest[2] or (year == earliest[2] and month < earliest[1]) or (year == earliest[2] and month == earliest[1] and day < earliest[0]):
                earliest = [day, month, year]
        except:
            break
    if valid == 0:
        print(0)
    else:
        print(f"{valid} {earliest[0]:02d} {earliest[1]:02d} {earliest[2]:04d}")