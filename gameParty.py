groups = int(input())
peeps = list(map(int, input().split()))
people = 1
for peep in peeps:
    people += peep
print(people % 3)