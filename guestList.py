n = int(input())

guests = set()

for i in range(n):
    action, name = map(str, input().split())
    if action == "?":
        print("Jebb" if name in guests else "Neibb")
    elif action == "+":
        guests.add(name)
    elif action == "-":
        guests.remove(name)