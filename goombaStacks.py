rooms = int(input())

total_goombas = 0
possible = True

for i in range(rooms):
    goombas, needed = map(int, input().split())
    total_goombas += goombas
    if total_goombas >= needed:
        pass
    else:
        print("impossible")
        possible = False
        break

if possible:
    print("possible")