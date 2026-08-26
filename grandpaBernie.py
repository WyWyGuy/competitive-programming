n = int(input())

trips = dict()

for i in range(n):
    place, year = input().split()
    place = str(place)
    year = int(year)
    trips.setdefault(place, [])
    trips[place].append(year)

for each in trips.values():
    each.sort()

q = int(input())

for i in range(q):
    place, idx = input().split()
    print(trips[place][int(idx) - 1])