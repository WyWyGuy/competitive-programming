year = int(input()) + 1

while True:
    if len(set(list(str(year)))) == len(list(str(year))):
        print(year)
        break
    year += 1
