n = int(input())

clubs = dict()

for i in range(n):
    club, money = input().split()
    money = money[1:]
    clubs.setdefault(club, float(0.00))
    clubs[club] += float(money)
    count = str(round(clubs[club], 2))
    dotIdx = count.index(".")
    remaining = len(count[dotIdx + 1:])
    final = count + "0"*(2-remaining)
    print(f"{club} ${final}")