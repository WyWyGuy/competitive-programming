a, b, s = input().split()

a = int(a)
b = int(b)
s = int(s)

interval = [i for i in range(a, b + 1)]

matches = []
count = 0

for num in interval:
    asStr = str(num)
    asArr = list(asStr)
    asIntArr = [int(x) for x in asArr]
    added = sum(asIntArr)
    if added == s:
        matches.append(num)
        count += 1

print(count)
print(min(matches))