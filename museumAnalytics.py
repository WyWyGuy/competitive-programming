n = int(input())
dinos = []
for i in range(n):
    inp = input()
    mynos = inp.split(",")
    mynos = [item.strip() for item in mynos]
    dinos.extend(mynos)

uniques = set(dinos)
max = 0
beloved = ""
for dino in uniques:
    temp = dinos.count(dino)
    if temp > max:
        max = temp
        beloved = dino

print(beloved)
print(max)