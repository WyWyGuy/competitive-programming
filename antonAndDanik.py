n = int(input())
games = str(input())
anton = games.count("A")
danik = games.count("D")
if anton == danik:
    print("Friendship")
elif anton > danik:
    print("Anton")
else:
    print("Danik")