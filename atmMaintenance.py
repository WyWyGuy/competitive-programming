people, money = input().split()
people = int(people)
money = int(money)

requests = list(map(int, input().split()))

results = []

for i in range(people):
    if requests[i] <= money:
        results.append(1)
        money -= requests[i]
    else:
        results.append(0)

print("".join(map(str, results)))
